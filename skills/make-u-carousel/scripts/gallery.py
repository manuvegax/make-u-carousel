"""Search the writing catalogue, or use --studies for finished visual sequences."""
import argparse
import json
import unicodedata
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]/"gallery"


def fold(s):
    return "".join(x for x in unicodedata.normalize("NFD",s.casefold())
                   if not unicodedata.combining(x))


def catalog():
    return json.loads((BASE/"catalog.json").read_text(encoding="utf8"))


def studies():
    return json.loads((BASE/"studies.json").read_text(encoding="utf8"))


def find_studies(query):
    terms=fold(query).split()
    for record in studies():
        haystack=fold(" ".join(record[k] for k in ("id","niche","tags","action","layout","second")))
        if all(term in haystack for term in terms):
            yield record


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("query",nargs="?",default="")
    p.add_argument("--full",action="store_true")
    p.add_argument("--studies",action="store_true",help="Find rendered studies by topic or visual operation")
    a=p.parse_args()
    if a.studies:
        rows=list(find_studies(a.query))
        by_id={item["id"]:item for item in studies()}
        for r in rows:
            print(r["id"],r["niche"],"·",r["action"],"·",r["layout"])
            print(" ",BASE/r["image"])
            if a.full:
                other=by_id[r["cross"]]
                print("  P2 ·",r["second"])
                print("  Revisar ·",r["guard"])
                print("  Comparar con",other["niche"],"·",other["second"])
                print(" ",BASE/other["image"])
    else:
        rows=[r for r in catalog() if fold(a.query) in fold(" ".join(
              r[k] for k in ["id","niche","format","mechanism","title"]))]
        for r in rows:
            print(r["id"],r["niche"],r["format"],r["mechanism"],r["title"])
            if a.full:
                print(r["deck"])
                for title,text in r["slides"]:
                    print("  ",title,text)
    if not rows:
        print("Sin coincidencia. Diseña desde la pregunta del lector.")


if __name__=="__main__":
    main()
