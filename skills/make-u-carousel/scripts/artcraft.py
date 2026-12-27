"""Local ArtCraft CLI helper. Python 3.10+. Consumes trusted local production scripts only."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

def binary(app, explicit=None):
    if explicit:
        p=Path(explicit).resolve(strict=True)
        if not p.is_file(): raise ValueError("Expected a CLI executable")
        return str(p)
    name=app+"-cli"
    found=shutil.which(name)
    if found: return found
    if os.environ.get("LOCALAPPDATA"):
        root=Path(os.environ["LOCALAPPDATA"])/"Programs"/"ArtCraft"
        matches=list(root.glob("*/**/"+name+".exe"))
        if len(matches)==1: return str(matches[0])
        if len(matches)>1: raise ValueError("Multiple versions. Select --cli explicitly.")
    raise FileNotFoundError(name+" unavailable. Specify --cli.")

def run(*args):
    res=subprocess.run(args,capture_output=True,encoding="utf-8",errors="replace",timeout=150)
    if res.returncode:
        raise RuntimeError((res.stderr or res.stdout)[-1800:])
    return res.stdout

def check_size(path,size):
    with path.open('rb') as f: h=f.read(24)
    if h[:8]!=b'\x89PNG\r\n\x1a\n' or len(h)!=24: raise ValueError("Missing PNG header")
    actual=(int.from_bytes(h[16:20],"big"),int.from_bytes(h[20:24],"big"))
    if actual!=size: raise ValueError(f"Expected {size}, got {actual}")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=["doctor","vector","animate"])
    p.add_argument("--cli",help="Explicit executable for vector or animate")
    p.add_argument("--steps",type=Path,help="Trusted local JSON, reviewed before execution")
    p.add_argument("--source",type=Path)
    p.add_argument("--out",type=Path,help="New folder, one page per call")
    p.add_argument("--width",type=int,default=1080)
    p.add_argument("--height",type=int,default=1350)
    p.add_argument("--fps",type=int,default=30)
    a=p.parse_args()
    if a.action=="doctor":
        for app in ("vectorcraft","photocraft","designcraft","anicraft","effectcraft","filmcraft"):
            try: print(app,binary(app))
            except (ValueError,FileNotFoundError) as e: print(e)
        return
    if not a.out or min(a.width,a.height,a.fps)<1: p.error("Use --out and positive dimensions and fps")
    if not (a.source or a.steps): p.error("Supply --steps or --source")
    vector=a.action=="vector"
    exe=binary("vectorcraft" if vector else "anicraft",a.cli)
    src=a.source.resolve(strict=True) if a.source else None
    if src and src.suffix.lower() not in ((".vectorcraft",".svg",".pdf") if vector else (".anicraft",)):
        p.error("Use a native source or supported vector interchange")
    if a.steps:
        steps=json.loads(a.steps.read_text(encoding="utf-8-sig"))
        if not isinstance(steps,list) or not steps: p.error("Expected a non-empty array")
        for step in steps:
            if not isinstance(step,dict): p.error("Expected command objects")
            key="command" if vector else "cmd"
            if set(step)-{key,'params'}: p.error(f'Use only {key} and params')
            cmd=step.get(key)
            if not isinstance(cmd,str) or cmd.strip().lower().startswith(("plugin.","file.","app.","script.")):
                p.error("Use drawing/timeline commands only. File IO belongs to this helper")
    out=a.out.resolve()
    out.mkdir(parents=True,exist_ok=False)
    preview=out/"preview.png"
    if vector:
        doc=out/"page.vectorcraft"
        args=["--safe-mode","run"]
        if src: args+=["--in",src]
        else: args+=["--cmd","file.new","--params",json.dumps(dict(width=a.width,height=a.height,units="Pixels",colorMode="rgb"))]
        if a.steps: args+=["--commands",a.steps.resolve()]
        run(exe,*args,"--export",doc)
        run(exe,"--safe-mode","run","--in",doc,"--export",preview)
    else:
        doc=out/"page.anicraft"
        if not src:
            src=out/"base.anicraft"
            run(exe,"new","--out",src,"--width",str(a.width),"--height",str(a.height),"--fps",str(a.fps))
        if a.steps: run(exe,"run",src,a.steps.resolve(),"--save",doc)
        else: shutil.copyfile(src,doc)
        run(exe,"render",doc,"--out",preview,"--frame","1")
    if doc.stat().st_size==0: raise ValueError("Empty source")
    check_size(preview,(a.width,a.height))
    print(doc,preview,sep="\n")

if __name__=="__main__":
    try: main()
    except (OSError,RuntimeError,ValueError,subprocess.TimeoutExpired) as err:
        sys.exit(str(err))
