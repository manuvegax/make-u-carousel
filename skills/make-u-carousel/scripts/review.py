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

def openings(folders,out):
    """Contact sheets in matching order, plus a low-detail structural proof."""
    if not folders or len(folders)>24:
        raise ValueError("Choose between 1 and 24 directories of numbered PNGs")
    if len(set(folder.resolve() for folder in folders))!=len(folders):
        raise ValueError("Repeated directory")
    if out.exists():
        raise FileExistsError(out)
    cols=min(4,len(folders))
    rows=math.ceil(len(folders)/cols)
    pages=[]
    seen={}
    size=None
    for i,folder in enumerate(folders):
        for j in (0,1):
            source=folder/f"{j+1:02}.png"
            im=read(source)
            if size is None:
                size=im.size
                w=320
                h=round(im.height*w/im.width)
                if not (64<=h<=800):
                    raise ValueError("Unsupported preview aspect ratio")
                bounds=(cols*(w+4)-4,rows*(h+4)-4)
                pages=[Image.new("RGB",bounds,"#e0dcd7") for _ in range(2)]
                structure=Image.new("L",(bounds[0],2*bounds[1]+12),128)
            if im.size!=size:
                raise ValueError(f"Different dimensions: {source}")
            key=hashlib.sha256(im.tobytes()).digest()
            if key in seen:
                print("Repeated pixels",seen[key],source)
            seen[key]=source
            x,y=i%cols*(w+4),i//cols*(h+4)
            thumb=im.resize((w,h),Image.Resampling.LANCZOS)
            pages[j].paste(thumb,(x,y))
            low=thumb.convert('L').resize((16,max(1,round(h/20))),Image.Resampling.BOX)
            structure.paste(low.resize((w,h),Image.Resampling.BILINEAR),
                            (x,y+j*(bounds[1]+12)))
    out.mkdir(parents=True)
    for page,name in zip(pages,("portadas","segundas")):
        page.save(out/(name+".jpg"),quality=95,subsampling=0)
    structure.save(out/"masas.png")
    print(len(folders),size,out)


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
    a=sub.add_parser("openings",help="Compare 01.png and 02.png across ordered project folders")
    a.add_argument("--out",type=Path,required=True)
    a.add_argument("folders",nargs="+",type=Path)
    sub.add_parser("local").add_argument("files",nargs=3,type=Path)
    sub.add_parser("contrast").add_argument("colors",nargs=2)
    a=p.parse_args()
    if a.mode=="sheet": sheet(a.files,a.out)
    elif a.mode=="openings": openings(a.folders,a.out)
    elif a.mode=="local": return local(a.files)
    else:
        c=ratio(*map(rgb,a.colors))
        print(c)
        return int(c<4.5)

if __name__=="__main__":
    try: sys.exit(main())
    except (OSError,ValueError) as e: sys.exit(str(e))
