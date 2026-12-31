"""Run python -m studio.miga manos higo --out work/miga."""
import argparse
from importlib import import_module
from pathlib import Path
from ..atlas.base import d, render

SERIES=('manos','higo','media','turno','horno','ruta')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("names",nargs="+",choices=[*SERIES,'all'])
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--cli")
    p.add_argument("--pages",nargs='+',type=int)
    p.add_argument("--blind",action="store_true",help="Export a separate version without the native signature layer")
    a=p.parse_args()
    from . import marca
    marca.show_signature=not a.blind
    if 'all' in a.names and len(a.names)!=1:
        p.error("Use all on its own.")
    names=SERIES if a.names==['all'] else a.names
    if len(names)!=len(set(names)) or (a.pages and len(names)!=1):
        p.error("Choose unique names or one series with --pages.")
    d.out=a.out.resolve()
    d.cli=d.binary('vectorcraft',a.cli)
    for name in names:
        pages=import_module('.'+name,__package__).PAGES
        if a.pages and not all(1<=i<=len(pages) for i in a.pages):
            p.error("Page outside the selected study.")
        render(name,pages,a.pages)

if __name__=='__main__':
    main()
