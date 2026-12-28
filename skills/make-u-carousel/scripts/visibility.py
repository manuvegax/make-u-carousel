"""Read-only text contribution test. VectorCraft native v4, one artboard.

Compare the PNG with and without one text object at a time. Does not
recognise glyphs, check wording, or certify legibility. No network access.
"""
import argparse
import json
import math
import re
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from PIL import Image, ImageChops, ImageFilter
from review import ratio
from artcraft import binary


def read_text(source, peers=None):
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
                    idx=int(node["id"])
                    if peers is not None and len(k["runs"])==1:
                        style=k["runs"][0].get("style",{})
                        size=style.get("size",0)
                        xf=k.get("xf",[])
                        if len(xf)==6 and size>0:
                            a,b,c,d=xf[:4]
                            area=abs(a*d-b*c)*size**2
                            if math.isfinite(area) and area>0:
                                key=(re.sub(r"\d","0",value),style.get("font_family"),
                                     style.get("font_style"),style.get("h_scale",100),
                                     style.get("v_scale",100))
                                peers[idx]=(key,area)
                    yield idx, value
            yield from visit(k.get("children", []))
    return list(visit(doc["layers"]))


def difference_mask(a,b):
    if a.size != b.size:
        raise ValueError("Export sizes differ")
    bands = ImageChops.difference(a.convert("RGBA"),b.convert("RGBA")).split()
    diff = bands[0]
    for channel in bands[1:]:
        diff = ImageChops.lighter(diff,channel)
    return diff.point(lambda v: 255 if v >= 5 else 0)


def contribution(a,b):
    mask = difference_mask(a,b)
    return mask.histogram()[255], mask.getbbox()


def ink_report(a,b,threshold=4.5):
    """Contrast of the rendered text contribution against the same area without it.

    Erode the visible difference by a pixel to avoid most antialiasing. This
    excludes invisible strokes and thin details. Never use as a legibility score.
    """
    mask=difference_mask(a,b)
    bbox=mask.getbbox()
    count=mask.histogram()[255]
    out=dict(pixels=count,bounds=bbox,status="review" if not count else "changed",
             edge=None,interior=0,below=None,minimum=None)
    if not bbox:
        return out
    x,y,r,t=bbox
    out["edge"]=min(x,y,a.width-r,a.height-t)
    inner=mask.crop((x-1,y-1,r+1,t+1)).filter(ImageFilter.MinFilter(3))
    interior=inner.crop((1,1,r-x+1,t-y+1))
    if not interior.getbbox():
        return out
    fg=a.crop(bbox).convert("RGB").tobytes()
    bg=b.crop(bbox).convert("RGB").tobytes()
    cache={}
    worst=100
    low=n=0
    for i,visible in enumerate(interior.tobytes()):
        if not visible:
            continue
        n+=1
        p=i*3
        key=(fg[p:p+3],bg[p:p+3])
        v=cache.get(key)
        if v is None:
            v=ratio(*key)
            if len(cache)<16384:
                cache[key]=v
        worst=min(worst,v)
        low+=v<threshold
    out.update(interior=n,below=low,minimum=round(worst,2))
    return out


def compare_peers(results, peers):
    """Compare ink density for repeated labels, allowing digit substitutions."""
    buckets={}
    for item in results:
        if item["id"] not in peers:
            continue
        key,area=peers[item["id"]]
        buckets.setdefault(key,[]).append((item,item["pixels"]/area))
    for group in buckets.values():
        if len(group)<2:
            continue
        most=max(v for _,v in group)
        if most:
            for item,v in group:
                item["peerInk"]=round(v/most,3)


def clearance(bounds, size, insets):
    """Signed distance to the nearest edge of a user-defined reading area."""
    left,top,right,bottom=insets
    w,h=size
    if min(insets)<0 or left+right>=w or top+bottom>=h:
        raise ValueError("The insets must leave a positive reading area")
    if bounds is None:
        return None
    x,y,r,b=bounds
    return min(x-left,y-top,w-right-r,h-bottom-b)


def inspect(cli, source, audit=False, threshold=4.5, insets=None):
    peers={}
    rows = read_text(source,peers if audit else None)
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
            if insets is not None:
                clearance(None, reference.size, insets)
            if contribution(reference,restored)[0]:
                raise RuntimeError("Undo did not reproduce the reference; inspect manually.")
            for idx,value in rows:
                with Image.open(Path(tmp)/f"{idx}.png") as missing:
                    if audit:
                        detail=ink_report(reference,missing,threshold)
                        if insets is not None:
                            detail["clearance"]=clearance(detail["bounds"],reference.size,insets)
                    else:
                        count,bbox=contribution(reference,missing)
                        detail=dict(pixels=count,bounds=bbox,status="review" if not count else "changed")
                results.append(dict(id=idx,text=value,**detail))
        if audit:
            compare_peers(results,peers)
        return results


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("pages",nargs="+",type=Path)
    p.add_argument("--cli")
    p.add_argument("--strict",action="store_true",help="Exit 1 on zero contribution, no text, or text outside requested insets")
    p.add_argument("--audit",action="store_true",help="Measure edge clearance and local contrast")
    p.add_argument("--threshold",type=float,default=4.5)
    p.add_argument("--insets",type=int,nargs=4,metavar=("LEFT","TOP","RIGHT","BOTTOM"),
                   help="Check a text area in export pixels. Implies --audit. Negative clearance fails --strict.")
    a=p.parse_args()
    if a.insets is not None:
        a.audit=True
        if min(a.insets)<0:
            p.error("Use non-negative insets")
    if not 1 <= a.threshold <= 21:
        p.error("Use a contrast threshold between 1 and 21.")
    cli=binary("vectorcraft",a.cli)
    review=False
    for page in a.pages:
        items=inspect(cli,page,a.audit,a.threshold,a.insets)
        review |= not items or any(i["status"]=="review" or (i.get("clearance") or 0)<0 for i in items)
        record=dict(page=page.name,objects=items)
        if a.audit:
            record["threshold"]=a.threshold
        if a.insets is not None:
            record["insets"]=a.insets
        print(json.dumps(record,ensure_ascii=False),flush=True)
    if a.strict and review:
        raise SystemExit(1)


if __name__=="__main__":
    main()
