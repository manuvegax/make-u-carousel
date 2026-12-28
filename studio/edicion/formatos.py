"""One botanical study in four aspect ratios plus a live type proof."""
import argparse
from pathlib import Path
from ..atlas.base import d
from .mesa import layer,box,op,photo,line,circle,text

K='#062d37'
P='#fff3d9'
A='#d6f767'
G='#a6ceca'
TITLE='Hojas en azul'
KEY='285421'


def frame(w,h,c):
    d.ops.clear()
    op("file.new",width=w,height=h,units="Pixels",colorMode="rgb")
    layer("Papel")
    box(0,0,w,h,c)


def span(value,part):
    """The CLI takes UTF-8 byte boundaries, not Python character positions."""
    if not part or value.count(part)!=1:
        raise ValueError("Expected one unambiguous range")
    start=len(value[:value.index(part)].encode("utf-8"))
    return start,start+len(part.encode("utf-8"))


def type_line(value,x,y,size,ink,tracking=0,bold=None,align='left'):
    op("text.create",text=value,x=x,y=y,size=size,font="Arial",
       style="Regular",color=ink,justify=align)
    if tracking:
        op("text.setStyle",tracking=tracking)
    if bold:
        start,end=span(value,bold)
        op("text.setRangeStyle",start=start,end=end,style="Bold")
    op("select.none")


def square():
    frame(1080,1080,K)
    photo(KEY,[660,210,1674,3348],540,0,540)
    layer("Dos columnas")
    type_line("CIANOTIPIA",63,112,44,A,115)
    line(64,168,466,168,A,4)
    type_line("Hojas",52,446,169,P,-25)
    type_line("en azul",54,602,131,P,-20,"azul")
    type_line("Anna Atkins",60,877,69,A,-12)
    type_line("1851–54",64,954,49,P)
    type_line("The Met",64,1011,42,P)


def portrait():
    frame(1080,1350,P)
    layer("Una línea de título")
    type_line(TITLE,54,187,154,K,-25,"azul")
    photo(KEY,[184,452,2310,2112],60,267,960)
    layer("Ficha al pie")
    type_line("Anna Atkins",60,1234,71,K,-10)
    type_line("1851–54",1020,1233,64,K,0,None,"right")
    type_line("CIANOTIPIA",65,1303,42,K,90)
    type_line("The Met",1018,1302,42,K,0,None,"right")


def story():
    frame(1080,1920,K)
    photo(KEY,[330,410,2280,2280],-40,-155,1160,True)
    layer("Cabecera de lectura")
    box(90,933,900,97,A)
    type_line("CIANOTIPIA",540,1001,52,K,140,None,"center")
    type_line(TITLE,540,1220,144,P,-20,"azul","center")
    type_line("Anna Atkins",540,1357,82,A,-10,None,"center")
    type_line("1851–54   /   The Met",540,1463,51,P,20,None,"center")


def landscape():
    frame(1920,1080,A)
    photo(KEY,[111,245,2096,2620],0,0,864)
    layer("Bandera a la derecha")
    type_line("CIANOTIPIA",1794,169,54,K,130,None,"right")
    line(989,234,1794,234,K,4)
    type_line("Hojas",1801,534,296,K,-35,None,"right")
    type_line("en azul",1798,790,248,K,-20,"azul","right")
    type_line("Anna Atkins",991,962,69,K,-12)
    type_line("1851–54   /   The Met",1794,962,40,K,0,None,"right")


def specimen():
    frame(1080,1350,K)
    layer("Ensayo tipográfico")
    type_line("Interletrado y peso",54,130,102,P,-30,"peso")
    type_line("Arial    /    cuerpo 142    /    mismo texto",59,207,39,G)
    for i,(tr,focus,label) in enumerate([
        (0,None,"01    Regular     ·     0"),
        (-25,None,"02    Regular     ·     −25"),
        (-25,"azul","03    Negrita en «azul»     ·     −25"),
        (0,"azul","04    Negrita en «azul»     ·     0")]):
        layer("Muestra "+str(i+1))
        y=287+245*i
        line(60,y-30,1015,y-30,G,2)
        type_line(label,59,y+31,44,A)
        type_line(TITLE,54,y+164,142,P,tr,focus)
    type_line("Interletrado expresado en milésimas de em.",60,1298,41,G)


# Each inset tuple is (left, top, right, bottom), in final pixels.
# Exercise-specific design constraints, independent of platform UI rules.
CASES=[(square,(1080,1080),(48,48,48,48)),
       (portrait,(1080,1350),(48,42,48,38)),
       (story,(1080,1920),(88,276,88,390)),
       (landscape,(1920,1080),(96,75,96,75)),
       (specimen,(1080,1350),(45,36,45,30))]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--cli")
    a=parser.parse_args()
    d.out=a.out.resolve()
    d.cli=d.binary("vectorcraft",a.cli)
    for i,(fn,size,_) in enumerate(CASES,1):
        fn()
        d.render("formatos",i,size)


if __name__=="__main__":
    main()
