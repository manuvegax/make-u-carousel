"""Measure a local sequence. Pillow 10+. JSON to stdout. Does not infer fonts or meaning."""
from PIL import Image,ImageOps,ImageChops,ImageStat
from pathlib import Path
import re,json,argparse
def inspect(files):
    previous=None
    for p in files:
        with Image.open(p) as f:
            im=ImageOps.exif_transpose(f).convert("RGBA")
            transparent=im.getchannel("A").getextrema()[0]<255
            base=Image.new("RGB",im.size,"white")
            base.paste(im,mask=im.getchannel("A"))
            small=base.resize((120,150),Image.Resampling.LANCZOS)
            q=small.quantize(6).convert("RGB")
            colors=sorted(q.getcolors(),reverse=True)
            gray=small.convert("L")
            yield dict(file=Path(p).name,size=im.size,alpha_on_white=transparent,
                palette=[dict(hex="#%02x%02x%02x"%c,share=round(n/18000,3)) for n,c in colors],
                luma_by_third=[round(ImageStat.Stat(gray.crop((0,i*50,120,(i+1)*50))).mean[0],1) for i in range(3)],
                mean_rgb_change=None if previous is None else round(sum(ImageStat.Stat(ImageChops.difference(previous,small)).mean)/3,2))
            previous=small
def order(p):return [int(x) if x.isdigit() else x.casefold() for x in re.split(r"(\d+)",p.name)]
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("files",nargs="+",type=Path)
    a=p.parse_args()
    files=[]
    for path in a.files:
        if path.is_dir():files.extend(sorted((f for f in path.iterdir() if f.suffix.lower() in {".png",".jpg",".jpeg",".webp"}),key=order))
        else:files.append(path)
    if not files:p.error("No local images")
    print(json.dumps(list(inspect(files)),indent=2,ensure_ascii=False))
