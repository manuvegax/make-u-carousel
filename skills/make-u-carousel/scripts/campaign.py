"""Compare a local run of campaigns. No network and no aesthetic or reach score."""
import argparse
import itertools
import json
import math
from pathlib import Path
import re

from PIL import Image, ImageChops
from review import read


FIELDS=("apertura","composicion","prueba","cierre")
POSITIONS=("portadas","segundas","cierres")


def validate(data):
    def filled(s):
        return isinstance(s,str) and bool(s.strip())

    if not isinstance(data,dict) or not filled(data.get("marca")):
        raise ValueError("Falta marca")
    tokens=data.get("rasgos")
    items=data.get("piezas")
    if not isinstance(tokens,dict) or not tokens or not all(
            filled(k) and filled(v) for k,v in tokens.items()):
        raise ValueError("Define los rasgos observables de marca")
    if not isinstance(items,list) or not 2<=len(items)<=30:
        raise ValueError("Selecciona de 2 a 30 carruseles")
    seen=set()
    for item in items:
        if not isinstance(item,dict):
            raise ValueError("Ficha inválida")
        key=item.get("id")
        if not filled(key) or not re.fullmatch(r"[a-zA-Z0-9_-]+",key) or key.casefold() in seen:
            raise ValueError("Identificador ausente, duplicado o inválido")
        seen.add(key.casefold())
        if type(item.get("paginas")) is not int or not 2<=item["paginas"]<=99:
            raise ValueError(f"{key} · revisa la extensión")
        if not all(filled(item.get(k)) for k in (*FIELDS,"encargo","segunda","cambia")):
            raise ValueError(f"{key} · describe el encargo, la segunda y los cambios")
        cues=item.get("evidencia")
        if not isinstance(cues,dict) or not all(
                k in tokens and filled(v) for k,v in cues.items()):
            raise ValueError(f"{key} · usa evidencias de rasgos definidos")
    return items


def normalized(text):
    return " ".join(text.casefold().split())


def compare_records(data):
    items=validate(data)
    results=[]
    for entry in items:
        if len(entry["evidencia"])<2:
            results.append(dict(revisar="poco sustento al quitar la firma",ids=[entry["id"]]))
    for a,b in itertools.combinations(items,2):
        common=[k for k in FIELDS if normalized(a[k])==normalized(b[k])]
        if len(common)>=3:
            results.append(dict(revisar="estructura reiterada",ids=[a["id"],b["id"]],campos=common))
    return results


def small_image(im):
    """Low-resolution luminance. A cue for review, not a layout classifier."""
    return tuple(im.convert("L").resize((16,20),Image.Resampling.BOX).tobytes())


def correlation(a,b):
    if len(a)!=len(b) or not a:
        raise ValueError("Muestras incompatibles")
    mean_a,mean_b=sum(a)/len(a),sum(b)/len(b)
    u=[x-mean_a for x in a]
    v=[x-mean_b for x in b]
    denom=math.sqrt(sum(x*x for x in u)*sum(y*y for y in v))
    if not denom:
        return None
    return sum(x*y for x,y in zip(u,v))/denom


def signature_delta(a,b):
    if a.size!=b.size:
        raise ValueError("Cambia el tamaño de la pareja con y sin firma")
    diff=ImageChops.difference(a,b)
    r,g,b=diff.split()
    mask=ImageChops.lighter(r,ImageChops.lighter(g,b)).point(lambda x:255 if x>5 else 0)
    return dict(caja=mask.getbbox(),pixeles=mask.histogram()[255])


def png(root,slug,i):
    resolved=(root/slug/f"{i:02}.png").resolve()
    if not resolved.is_relative_to(root.resolve()) or not resolved.is_file():
        raise ValueError(f"Falta el archivo local {slug}/{i:02}.png")
    return read(resolved)


def review(data,root,out,blind=None):
    if out.exists():
        raise FileExistsError(out)
    items=validate(data)
    alerts=compare_records(data)
    report=dict(marca=data["marca"],orden=[it["id"] for it in items],avisos=alerts,
                comparaciones=[],diferencias=[],sin_firma=blind is not None)
    sheets={}
    size=None
    cols=min(3,len(items))
    rows=math.ceil(len(items)/cols)
    signatures=[]
    for sequence,entry in enumerate(items):
        key=entry["id"]
        last=entry["paginas"]
        for number in range(1,last+1):
            full=png(root,key,number)
            if size is None:
                size=full.size
                w=336
                h=round(w*full.height/full.width)
                if not 64<=h<=780:
                    raise ValueError("Proporción fuera del rango de la hoja")
            if full.size!=size:
                raise ValueError("Separa familias de formato antes de comparar")
            view=full
            if blind is not None:
                view=png(blind,key,number)
                diff=signature_delta(full,view)
                report["diferencias"].append(dict(id=key,pagina=number,**diff))
                if not diff["pixeles"] or diff["pixeles"]>.10*size[0]*size[1]:
                    alerts.append(dict(revisar="verifica la capa retirada",ids=[key],pagina=number))
            signatures.append((key,number,small_image(view)))
            for name,idx in zip(POSITIONS,(1,2,last)):
                if idx!=number:
                    continue
                targets=[(name,full)]
                if blind is not None:
                    targets.append((name+"-sin-firma",view))
                for title,picture in targets:
                    if title not in sheets:
                        sheets[title]=Image.new("RGB",(cols*(w+5)-5,rows*(h+5)-5),"#e3dcd0")
                    thumb=picture.resize((w,h),Image.Resampling.LANCZOS)
                    sheets[title].paste(thumb,(sequence%cols*(w+5),sequence//cols*(h+5)))
    for key,num,sample in signatures:
        if max(sample)==min(sample):
            alerts.append(dict(revisar="sin variación de luz medible",ids=[key],pagina=num))
    for (a,i,u),(b,j,v) in itertools.combinations(signatures,2):
        if a==b:
            continue
        rho=correlation(u,v)
        if rho is None:
            continue
        pair=dict(ids=[a,b],paginas=[i,j],correlacion=round(rho,4))
        report["comparaciones"].append(pair)
        if abs(rho)>=.88:
            alerts.append(dict(revisar="masas similares o invertidas",**pair))
    report["comparaciones"].sort(key=lambda rec:-abs(rec["correlacion"]))
    report["pares_posibles"]=sum(a["paginas"]*b["paginas"] for a,b in itertools.combinations(items,2))
    report["pares_medidos"]=len(report["comparaciones"])
    out.mkdir(parents=True)
    for title,sheet in sheets.items():
        sheet.save(out/(title+".jpg"),quality=95,subsampling=0)
    (out/"revision.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    p.add_argument("--images",type=Path)
    p.add_argument("--blind",type=Path)
    p.add_argument("--out",type=Path)
    args=p.parse_args()
    data=json.loads(args.manifest.read_text(encoding="utf-8-sig"))
    if args.images is None and args.blind is None and args.out is None:
        findings=compare_records(data)
    elif args.images is not None and args.out is not None:
        findings=review(data,args.images,args.out,args.blind)["avisos"]
    else:
        p.error("Para revisar PNG indica --images y --out")
    print(json.dumps(findings,ensure_ascii=False,indent=2))
    print("Avisos para inspección. Comprueba el sentido, la marca y los recortes en las hojas.")


if __name__=="__main__":
    main()
