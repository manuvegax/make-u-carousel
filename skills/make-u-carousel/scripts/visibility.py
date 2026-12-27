"""Read-only text contribution test. VectorCraft native v4, one artboard.

Compare the PNG with and without one text object at a time. Does not
recognise glyphs, check wording, or certify legibility. No network access.
"""
import argparse
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from PIL import Image, ImageChops
from artcraft import binary


def read_text(source):
    # Only read the UTF-8 header. Embedded PDF and image bytes follow it.
    with source.open("rb") as f:
        raw = f.read(32 * 1024 * 1024)
    try:
        obj, _ = json.JSONDecoder().raw_decode(raw.decode("utf-8-sig",errors="replace"))
    except (ValueError,RecursionError) as exc:
        raise ValueError("Invalid or oversized native header") from exc
    if obj.get("format") != "vectorcraft" or obj.get("version") != 4:
        raise ValueError("Expected VectorCraft format 4")
    doc = obj["document"]
    if len(doc["artboards"]) != 1:
        raise ValueError("Select a single-artboard master")

    def visit(nodes):
        for node in nodes:
            k = node["kind"]
            if k["type"] == "text":
                value = "".join(r.get("text","") for r in k.get("runs",[])).strip()
                if value:
                    yield int(node["id"]), value
            yield from visit(k.get("children", []))
    return list(visit(doc["layers"]))


def contribution(a,b):
    if a.size != b.size:
        raise ValueError("Export sizes differ")
    bands = ImageChops.difference(a.convert("RGBA"),b.convert("RGBA")).split()
    diff = bands[0]
    for channel in bands[1:]:
        diff = ImageChops.lighter(diff,channel)
    mask = diff.point(lambda v: 255 if v >= 5 else 0)
    return mask.histogram()[255], mask.getbbox()


def inspect(cli, source):
    rows = read_text(source)
    if not rows:
        return []
    with TemporaryDirectory() as tmp:
        base = Path(tmp) / "base.png"
        check = Path(tmp) / "restored.png"
        args = [str(cli),"--safe-mode","run","--in",str(source.resolve()),"--export",str(base)]
        for idx,_ in rows:
            args += ["--cmd","object.hide","--params",json.dumps({"ids":[idx]}),
                     "--export",str(Path(tmp)/f"{idx}.png"),"--cmd","edit.undo"]
        args += ["--export",str(check)]
        res = subprocess.run(args,capture_output=True,timeout=220)
        if res.returncode:
            raise RuntimeError(f"{source.name}: {res.stderr[-450:]!r}")
        results=[]
        with Image.open(base) as reference, Image.open(check) as restored:
            if contribution(reference,restored)[0]:
                raise RuntimeError("Undo did not reproduce the reference; inspect manually.")
            for idx,value in rows:
                with Image.open(Path(tmp)/f"{idx}.png") as missing:
                    count,bbox=contribution(reference,missing)
                results.append(dict(id=idx,text=value,pixels=count,bounds=bbox,
                                    status="review" if not count else "changed"))
        return results


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("pages",nargs="+",type=Path)
    p.add_argument("--cli")
    p.add_argument("--strict",action="store_true",help="Exit 1 on zero contribution or no text")
    a=p.parse_args()
    cli=binary("vectorcraft",a.cli)
    review=False
    for page in a.pages:
        items=inspect(cli,page)
        review |= not items or any(i["status"]=="review" for i in items)
        print(json.dumps(dict(page=page.name,objects=items),ensure_ascii=False),flush=True)
    if a.strict and review:
        raise SystemExit(1)


if __name__=="__main__":
    main()
