"""Inspect ordered ArtCraft exports. No production artwork is rendered here."""
import argparse
from pathlib import Path
import hashlib
import math
import sys
from PIL import Image, ImageOps

def lum(color):
    v=[n/255 for n in color]
    return sum(k*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)
               for k,x in zip((.2126,.7152,.0722),v))

def ratio(a,b):
    lo,hi=sorted((lum(a),lum(b)))
    return (hi+.05)/(lo+.05)

def rgb(value):
    value=value.removeprefix("#")
    if len(value)!=6: raise ValueError("Use RRGGBB")
    return bytes.fromhex(value)

def read(path):
    with Image.open(path) as image:
        im=ImageOps.exif_transpose(image).convert("RGBA")
        if im.getchannel("A").getextrema()[0]!=255:
            raise ValueError(f"Use an opaque proof for review: {path}")
        return im.convert("RGB")

def sheet(paths,out):
    hashes=set()
    canvas=None
    cols=min(3,len(paths))
    for i,path in enumerate(paths):
        im=read(path)
        if canvas is None:
            size=im.size
            h=max(1,round(im.height*360/im.width))
            canvas=Image.new("RGB",(cols*360,math.ceil(len(paths)/cols)*h),"#eeeeee")
        if im.size!=size: raise ValueError(f"Different dimensions: {path}")
        key=hashlib.sha256(im.tobytes()).digest()
        if key in hashes: raise ValueError(f"Repeated pixels: {path}")
        hashes.add(key)
        canvas.paste(im.resize((360,h),Image.Resampling.LANCZOS),((i%cols)*360,(i//cols)*h))
    with out.open("xb") as f: canvas.save(f,"PNG")
    print(len(paths),size,out)

def local(paths):
    fg,bg,mask=map(read,paths)
    if fg.size!=bg.size or fg.size!=mask.size: raise ValueError("Register all images at equal size")
    worst=22
    count=fail=0
    for i in range(mask.width*mask.height):
        r,g,b=mask.getpixel((i%mask.width,i//mask.width))
        if r!=g or r!=b: raise ValueError("Expected a grayscale mask")
        if r<250: continue
        p=(i%mask.width,i//mask.width)
        c=ratio(fg.getpixel(p),bg.getpixel(p))
        if c<worst: worst,where=c,p
        count+=1
        fail+=c<4.5
    if not count: raise ValueError("No opaque text pixels")
    print(dict(minimum=worst,point=where,below_4_5=fail,pixels=count))
    return int(fail>0)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="mode",required=True)
    a=sub.add_parser("sheet")
    a.add_argument("--out",type=Path,required=True)
    a.add_argument("files",nargs="+",type=Path)
    sub.add_parser("local").add_argument("files",nargs=3,type=Path)
    sub.add_parser("contrast").add_argument("colors",nargs=2)
    a=p.parse_args()
    if a.mode=="sheet": sheet(a.files,a.out)
    elif a.mode=="local": return local(a.files)
    else:
        c=ratio(*map(rgb,a.colors))
        print(c)
        return int(c<4.5)

if __name__=="__main__":
    try: sys.exit(main())
    except (OSError,ValueError) as e: sys.exit(str(e))
