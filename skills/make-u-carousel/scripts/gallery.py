"""Look up narrative seeds. A seed is not a visual template or a performance result."""
import argparse,json,unicodedata
from pathlib import Path
def fold(s):return "".join(x for x in unicodedata.normalize("NFD",s.casefold()) if not unicodedata.combining(x))
def catalog():return json.loads((Path(__file__).resolve().parents[1]/"gallery/catalog.json").read_text(encoding="utf8"))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("query",nargs="?",default="")
    p.add_argument("--full",action="store_true")
    a=p.parse_args()
    rows=[r for r in catalog() if fold(a.query) in fold(" ".join(r[k] for k in ["id","niche","format","mechanism","title"]))]
    for r in rows:
        print(r["id"],r["niche"],r["format"],r["mechanism"],r["title"])
        if a.full:
            print(r["deck"])
            for title,text in r["slides"]:print("  ",title,text)
    if not rows:print("Sin coincidencia. Diseña desde la pregunta del lector.")
