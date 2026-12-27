"""python -m studio.atlas teatro --out work/edition"""
import argparse
from importlib import import_module
from pathlib import Path
from .base import d,render

SERIES=('teatro','ciclismo','album','cocina','luna','orbe')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("series",choices=[*SERIES,'all'])
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--cli")
    p.add_argument("--pages",nargs='+',type=int)
    a=p.parse_args()
    if a.series=='all' and a.pages:
        p.error('Select one study with --pages.')
    d.out=a.out.resolve()
    d.cli=d.binary('vectorcraft',a.cli)
    for name in (SERIES if a.series=='all' else [a.series]):
        pages=import_module('.'+name,__package__).PAGES
        if a.pages and not all(1<=i<=len(pages) for i in a.pages):
            p.error('Page outside the selected study.')
        render(name,pages,a.pages)
if __name__=='__main__':
    main()
