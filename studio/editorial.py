"""Two native VectorCraft studies. Run from the repository root."""
import argparse
from math import cos, sin, pi
from pathlib import Path
if __package__:
    from . import design as d
else:
    import design as d

op, box, layer = d.op, d.rect, d.layer

def paint(fill, stroke=None, width=1):
    op("paint.setFill", **({"color":fill} if fill else {"none":True}))
    op("paint.setStroke", **({"color":stroke} if stroke else {"none":True}))
    if stroke:
        op("stroke.set", weight=width, cap="round", join="round")
    op("select.none")

def path(data, fill=None, stroke=None, width=1):
    op("path.create", d=data)
    paint(fill,stroke,width)

def circle(x,y,r,fill,stroke=None,w=1):
    op("shape.ellipse",x=x-r,y=y-r,width=2*r,height=2*r)
    paint(fill,stroke,w)

def label(text,x,y,size,color,face='type',align='left',angle=0):
    font,style={"type":("Courier New","Bold"),"poster":("Impact","Regular"),
                "roman":("Times New Roman","Regular"),"italic":("Times New Roman","Italic"),
                "sans":("Arial","Bold")}[face]
    op("text.create",text=text,x=x,y=y,font=font,style=style,size=size,
       color=color,justify=align,rotation=angle)
    op("select.none")

def begin(bg):
    d.ops.clear()
    op("file.new",width=1080,height=1350,units="Pixels",colorMode="rgb")
    layer("Soporte")
    box(0,0,1080,1350,bg)

ink,red,ivory,blue="#111d24","#fa4b21","#fff4d6","#92c7d3"

def express(y):
    layer("Expreso · carrocería")
    def p(data,c):
        import re
        nums=iter(range(400))
        path(re.sub(r'-?\d+',lambda m:str(int(m[0])+(y if next(nums)%2 else 0)),data),c)
    p("M-1 0 L590 0 Q720 0 802 85 L1000 274 Q1065 343 927 353 L-1 353 Z",ink)
    p("M0 14 L584 14 Q663 14 713 50 L0 50 Z",ivory)
    p("M0 64 L735 64 L834 161 L0 161 Z",blue)
    p("M0 176 L853 176 L923 242 L0 242 Z",red)
    p("M0 256 L940 256 Q1027 328 915 328 L0 328 Z",ivory)
    for i in range(7):
        box(i*103,y+61,19,106,ink)
    for i in range(3):
        box(651+i*14,y+61,6,105,ink)
    box(0,y+290,695,12,ink)
    for i in range(12):
        box(720+i*11,y+278,5,32,ink)
    circle(925,y+296,16,ink)
    circle(925,y+296,9,red)
    label("EXPRESO    /    017",70,y+225,43,ivory)
    box(0,y+368,1080,12,ivory)

def station():
    begin(red)
    layer("Titular")
    label("TU TREN SALE EN",56,161,137,ink,"poster")
    label("17",35,768,737,ivory,"poster")
    label("MIN.",988,759,225,ink,"poster","left",-90)
    box(0,810,1080,540,ink)
    express(754)
    label("¿Qué puedes dejar a medias?",52,1261,68,ivory,"sans")
    d.render("anden",1)

    begin(ink)
    layer("Reloj de estación")
    for i,ch in enumerate("0843"):
        x=58+235*i+32*(i>=2)
        box(x,68,219,278,ivory)
        label(ch,x+110,314,280,ink,"poster","center")
        box(x,203,219,7,ink)
    for y in (171,242):circle(536,y,10,red)
    label("SALIDA   09:00",58,422,54,ivory)
    label("VÍA  4",1017,422,54,red,"type","right")
    layer("Lo que cabe")
    label("Una entrevista",54,638,146,ivory,"poster")
    label("entera.",54,800,186,ivory,"poster")
    path("M59 740 L608 713 M97 765 L599 730",None,red,17)
    label("Una pregunta.",54,1006,161,blue,"poster")
    label("Elige algo que puedas soltar",58,1172,62,ivory,"sans")
    label("en cuanto anuncien tu tren.",58,1248,62,ivory,"sans")
    d.render("anden",2)

    begin(red)
    layer("Billete de ida")
    box(70,65,940,1213,ivory)
    for x in range(87,1010,35):
        for y in (65,1278):circle(x,y,10,red)
    for x in (70,1010):circle(x,904,44,red)
    for x in range(113,968,32):box(x,900,17,5,ink)
    label("08:52",122,258,183,ink,"poster")
    label("VÍA",933,164,54,ink,"type","right")
    label("04",934,264,110,ink,"poster","right")
    box(120,303,840,7,ink)
    label("PRIMER BORRADOR",124,393,49,ink)
    label("¿Cómo fue?",114,534,105,ink,"sans")
    path("M113 506 L753 479",None,red,14)
    label("¿Quién fue la primera",115,680,77,ink,"sans")
    label("persona a la que",115,760,77,ink,"sans")
    label("llamaste al salir?",115,840,77,ink,"sans")
    label("QUEDAN",126,1013,46,ink)
    label("8 MIN.",118,1187,186,red,"poster")
    for i in range(42):
        box(606+i*8,983,2+(i*i%7),211,ink)
    d.render("anden",3)

    begin(blue)
    layer("Reanudación")
    label("08:59",46,290,309,ink,"poster")
    label("ÚLTIMO",1014,160,59,ink,"poster","right")
    label("AVISO",1014,231,74,ink,"poster","right")
    box(55,349,968,8,ink)
    label("Antes de subir,",52,488,106,ink,"sans")
    label("déjate una pista.",52,600,106,ink,"sans")
    label("«Mañana, preguntar",55,759,98,ink,"italic")
    label("si le contestaron».",55,866,98,ink,"italic")
    box(0,944,1080,406,ink)
    layer("Último vagón · salida")
    path("M1080 952 H700 Q560 952 494 1050 L369 1212 Q333 1271 454 1271 H1080Z",ivory)
    path("M1080 996 H598 L517 1087 H1080Z",blue)
    for x in (674,811,947):
        box(x,990,15,110,ink)
    # The passenger in the last car has boarded.
    circle(753,1030,25,ink)
    path("M706 1091 Q727 1037 765 1055 L786 1089Z",ink)
    path("M1080 1104 H510 L452 1180 H1080Z",red)
    label("017",918,1161,53,ink)
    for x,y,w in [(85,1103,368),(155,1133,267),(44,1163,344),(110,1193,174)]:
        box(x,y,w,7,blue)
    circle(461,1222,24,ink)
    circle(461,1222,14,red)
    box(0,1292,1080,12,blue)
    d.render("anden",4)

wine,rose,peach,gold,dark="#520e24","#f0a1a4","#ffe5bf","#ebad43","#240f21"

def heading(s,c):
    label(s,540,100,37,c,"type","center")

def eye():
    layer("Ojo de la cerradura")
    path("M418 732 L470 652 C258 552 344 263 540 263 C736 263 822 552 610 652 L662 732 Z",dark,gold,7)
    path("M346 498 Q541 264 734 498 Q544 716 346 498Z",peach)
    circle(540,494,105,gold,dark,7)
    for i in range(52):
        a=2*pi*i/52
        u=53+i%5*4
        path(f"M{540+u*cos(a)} {494+u*sin(a)} L{540+94*cos(a)} {494+94*sin(a)}",None,wine,3)
    circle(540,494,54,dark)
    circle(565,462,18,peach)
    path("M345 499 Q540 216 735 499 Q539 295 345 499Z",wine)
    for i in range(11):
        x=400+i*28
        y=373+(x-540)**2/180
        path(f"M{x} {y} l{(x-540)/6} -41",None,gold,6)
    for i in range(31):
        a=pi*(1.04+i*.92/30)
        r=252+(i%2)*29
        path(f"M{540+231*cos(a)} {484+231*sin(a)} L{540+r*cos(a)} {484+r*sin(a)}",None,gold,5)

def ornament(y,c):
    for i in (-1,1):
        path(f"M{540+i*35} {y} h{i*249}",None,c,3)
        circle(540+i*284,y,6,c)
    path(f"M540 {y-20} l12 20 -12 20 -12 -20 Z",c)

def lock(x,y):
    circle(x,y,48,wine)
    circle(x,y,35,peach)
    box(x-9,y+37,18,238,wine)
    for k in range(3):box(x-20,y+61+k*11,40,5,wine)
    for k in (0,1,3):box(x,y+216+k*13,45,12,wine)

def door():
    layer("Habitación 306")
    for i in range(23):
        x=i*50
        box(x,0,4,910,"#711d31")
        for j in range(7):
            y=j*138+(i%2)*69
            path(f"M{x} {y-17} l9 17 -9 17 -9 -17Z","#8e303b")
    box(0,876,1080,21,dark)
    box(0,897,1080,470,dark)
    for x,w,y,c in [(258,564,65,dark),(271,538,78,gold),(277,526,84,wine),(314,452,120,dark),(324,432,132,wine)]:
        box(x,y,w,897-y,c)
    for y,h in [(157,380),(578,286)]:
        path(f"M353 {y} h374 v{h} h-374Z",None,gold,3)
    label("306",540,376,129,gold,"roman","center")
    circle(689,557,25,gold)
    box(455,890,170,10,gold)
    path("M455 900 L625 900 L731 988 L349 988 Z",gold)

def hotel():
    begin(wine)
    heading("TALLER DE ESCRITURA",peach)
    eye()
    layer("Pregunta")
    label("¿Qué pasó",540,906,193,peach,"italic","center")
    label("en la 306?",540,1084,206,rose,"roman","center")
    ornament(1168,gold)
    label("Un misterio en dos frases.",540,1270,60,peach,"italic","center")
    d.render("hotel",1)

    begin(wine)
    door()
    layer("Primera versión")
    label("La habitación",540,1122,118,peach,"roman","center")
    label("era inquietante.",540,1262,118,rose,"italic","center")
    d.render("hotel",2)

    begin(peach)
    heading("NOTA DE LA EDITORA",wine)
    ornament(180,wine)
    layer("Corrección")
    label("inquietante",530,508,193,wine,"italic","center")
    path("M69 468 Q567 421 1006 422 L695 439 Q337 462 71 487Z","#dc4226")
    label("Tacha el adjetivo.",540,709,107,wine,"roman","center")
    label("Deja que el lector mire",540,828,81,wine,"italic","center")
    label("por debajo de la puerta.",540,920,81,wine,"italic","center")
    lock(540,1025)
    d.render("hotel",3)

    begin(wine)
    layer("Umbral · plano detalle")
    for x in range(0,1080,30):
        box(x,0,2,510,"#62132a")
    path("M83 -5 V377 H997 V-5",None,gold,6)
    path("M107 -5 V351 H973 V-5",None,"#a24848",10)
    box(0,490,1080,540,dark)
    box(0,527,1080,47,peach)
    path("M0 574 H1080 V952 H0Z",gold)
    for x in range(-100,1200,125):
        path(f"M{x} 574 L{2*x-540} 951",None,"#cb7134",3)
    layer("Sombra")
    path("M570 525 L825 525 L829 585 Q836 614 799 616 L797 639 Q790 660 747 662 L724 657 C682 698 678 713 626 719 Q416 748 308 721 C253 699 280 665 327 650 L522 600 Q553 592 570 525 Z",dark)
    path("M0 952 H1080 V990 H0Z",dark)
    layer("Segunda versión")
    box(0,983,1080,367,dark)
    label("Por debajo de la puerta",540,1092,88,peach,"roman","center")
    label("pasaba un hilo de luz.",540,1192,90,peach,"roman","center")
    label("Un zapato lo cortó.",540,1301,106,rose,"italic","center")
    d.render("hotel",4)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("name",choices=["anden","hotel","all"])
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--cli")
    args=parser.parse_args()
    d.out=args.out.resolve()
    d.cli=d.binary("vectorcraft",args.cli)
    if args.name in ("all","anden"):station()
    if args.name in ("all","hotel"):hotel()
