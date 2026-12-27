"""Render full / hidden native type in VectorCraft for editorial review. Never save a master."""
import argparse
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image
from artcraft import binary

def export(cli, source, target, mute):
    cmds = [{"command": c, "params": {}} for c in
            ("select.none", "select.object.textObjects", "object.hide", "select.none")]
    args = [cli, "--safe-mode", "run", "--in", str(source)]
    if mute:
        args += ["--commands", "-"]
    result = subprocess.run(args + ["--export", str(target)],
                            input=json.dumps(cmds).encode() if mute else None,
                            capture_output=True, timeout=150)
    if result.returncode or not target.exists():
        raise RuntimeError(f"{source.name} · {result.stderr[-400:]!r}")

def proof(cli, pages, out):
    if not 1 <= len(pages) <= 8:
        raise ValueError("Select between 1 and 8 documents in reading order.")
    if out.exists() or out.suffix.lower() != ".png":
        raise ValueError("Use a new PNG path.")
    if any(not f.is_file() or f.suffix.lower() != ".vectorcraft" for f in pages):
        raise ValueError("Expected saved single-page VectorCraft files.")
    sheet = Image.new("RGB", (328*len(pages), 816), "#807e7b")
    with TemporaryDirectory() as temp:
        for x, source in enumerate(pages):
            for row in (0, 1):
                target = Path(temp)/f"{x}-{row}.png"
                export(cli,source,target,row)
                with Image.open(target) as im:
                    im.thumbnail((320,400),Image.Resampling.LANCZOS)
                    sheet.paste(im,(328*x+(328-im.width)//2,408*row+(408-im.height)//2))
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open("xb") as dest:
        sheet.save(dest,format="PNG")

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("pages",type=Path,nargs="+")
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cli")
    a=p.parse_args()
    proof(binary("vectorcraft",a.cli),a.pages,a.out)
