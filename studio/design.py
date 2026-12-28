"""Native ArtCraft editorial studies. Run on your own workstation. No browser or external requests."""
import argparse,json,subprocess,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"skills"/"make-u-carousel"/"scripts"))
from artcraft import binary,check_size
ops=[]
def op(command,**params):ops.append(dict(command=command,params=params))
def layer(t):
    op("select.none")
    op("layer.new",name=t)
def rect(x,y,w,h,c,a=100,r=0):
    op("shape.rectangle",x=x,y=y,width=w,height=h,rotation=r)
    op("paint.setFill",color=c)
    op("paint.setStroke",none=True)
    if a!=100:op("transparency.set",opacity=a)
    op("select.none")
def t(s,x,y,pt,color="#ffffff",style="b",align="left",gap=None):
    fonts={"b":("Arial","Bold"),"s":("Arial","Regular"),"g":("Georgia","Regular"),"i":("Georgia","Italic"),"m":("Courier New","Bold"),"h":("Arial Black","Regular")}
    family,weight=fonts[style]
    for j,line in enumerate(s.replace("km/h","km!h").split("/")):
        op("text.create",text=line.replace("km!h","km/h"),x=x,y=y+j*(gap or pt*1.10),font=family,style=weight,size=pt,color=color,justify=align)
        op("select.none")
def photo(name,crop,x,y,w,h):
    op("file.place",path=str(here/"assets"/(name+".png")),link=False)
    op("object.setBounds",reference=0,x=0,y=0)
    op("object.cropImage",rect=crop)
    op("object.setBounds",reference=0,x=x,y=y,width=w,height=h)
    op("select.none")
def start(bg):
    ops.clear()
    op("file.new",width=1080,height=1350,units="Pixels",colorMode="rgb")
    layer("Papel")
    rect(0,0,1080,1350,bg)
    layer("Imagen")
def render(name,j,size=(1080,1350)):
    folder=out/name
    folder.mkdir(exist_ok=True,parents=True)
    f=folder/f"{j:02}.vectorcraft"
    img=f.with_suffix(".png")
    if img.exists() or f.exists():raise FileExistsError(f)
    for args,data in [(["--commands","-","--export",f],json.dumps(ops).encode()),(["--in",f,"--export",img],None)]:
        r=subprocess.run([cli,"--safe-mode","run",*args],input=data,capture_output=True,timeout=130)
        if r.returncode:raise RuntimeError(r.stderr[-500:])
    check_size(img,size)
    print(name,j,flush=True)
def cena():
    ivory="#fff6dd"
    for j,(a,b,top,bottom) in enumerate([(0,1,"Pusimos la mesa para seis.","Vinimos cinco."),(1,2,"Dejé su plato en la mesa.","Y el teléfono boca abajo.")],1):
        start("#161411")
        for k,u in enumerate((a,b)):
            q=[(0,406),(417,370),(800,368),(1180,383)][u]
            w=int(q[1]*1.6)
            photo("mesa",[(1003-w)//2,q[0],w,q[1]],0,675*k,1080,675)
        rect(0,0,1080,1350,"#0f0c09",23)
        layer("Dos voces")
        t(top,540,310,60,ivory,"b","center")
        t(bottom,540,1010,68 if j==1 else 55,ivory,"i","center")
        render("cena",j)
    start("#211e16")
    photo("mesa",[2,798,998,371],0,0,1080,402)
    layer("Lo que quedó sin decir")
    t("A las dos de la mañana/escribí tres mensajes.",76,576,74,ivory,"g")
    t("Borré los tres.",76,843,109,"#f4b599","i")
    t("A las ocho llamé.",76,1205,58,ivory,"s")
    render("cena",3)
    start("#15150f")
    photo("mesa",[5,1179,992,383],0,390,1080,417)
    t("¿Queda tarta?",540,259,112,ivory,"i","center")
    t("Quedaba.",540,1015,102,ivory,"g","center")
    t("Y una silla.",540,1136,91,ivory,"g","center")
    render("cena",4)
def higo():
    dark="#401626";paper="#f6eee1";ice="#c1d4e3"
    def still(n,x,y,w,h):
        a,b=n%2*561+5,n//2*701+5
        ratio=w/h
        cw=min(551,int(691*ratio));ch=min(691,int(cw/ratio))
        photo("higo",[a+(551-cw)//2,b+(691-ch)//2,cw,ch],x,y,w,h)
    start(dark);still(0,0,0,1080,1350)
    rect(0,0,1080,1350,"#260613",18)
    layer("Titular")
    t("Un salón",65,178,118,paper,"g")
    t("color higo",61,310,141,ice,"i")
    t("MATERIA     Nº  01",67,1273,33,paper,"m")
    render("higo",1)
    start(paper);still(2,412,0,668,1008)
    t("01",64,123,48,dark,"m")
    for k,c in enumerate([dark,ice,"#af6f44"]):rect(67,263+k*207,284,188,c)
    t("El azul estaba en el plato.",62,1143,74,dark,"i")
    t("El vino, en la piel. La madera los une.",68,1246,49,dark,"s")
    render("higo",2)
    start(dark);still(1,0,0,1080,886)
    layer("Proporción")
    t("Primero, una manta.",60,1041,92,paper,"g")
    t("Prueba el azul en un detalle antes/de pintar una pared entera.",65,1152,51,ice,"s")
    render("higo",3)
    start(ice);still(3,0,0,1080,1350)
    t("Ahora mira/el sillón.",68,188,91,paper,"i")
    render("higo",4)
def mesa():
    black="#141415";red="#c53119";blue="#13288a"
    frames=[(42,12,340,407),(445,21,385,396),(852,40,380,392),(36,462,351,370),(423,479,402,343),(851,454,389,384),(42,838,321,403),(389,935,445,214),(849,835,378,412)]
    def item(k,x,y,w):
        r=frames[k]
        photo("mesa-trabajo",r,x,y,w,int(w*r[3]/r[2]))
    start("#ffffff")
    item(0,64,38,263);item(1,421,35,297);item(5,765,58,257)
    item(6,68,952,236);item(4,335,992,397);item(3,765,938,266)
    t("¿Qué cabe/en 17 minutos?",540,553,129,black,"b","center",141)
    t("Una tarea que puedas dejar a medias.",540,828,48,blue,"i","center")
    render("mesa",1)
    start("#ffffff")
    item(8,553,624,456)
    t("1",73,182,144,red)
    t("Elige algo que/puedas soltar.",69,344,111,black)
    t("Tu tren sale pronto./No abras un proyecto/que tarde media hora/en arrancar.",72,667,46,black,"s",gap=59)
    t("Ejemplo",72,1078,42,blue,"b")
    t("Prepara tres preguntas/para tu entrevista.",72,1141,45,black,"s")
    render("mesa",2)
    start("#ffffff");item(7,57,524,955)
    t("2",73,182,144,red)
    t("Escribe la primera.",69,350,94,black)
    t("¿Qué cambió ese día?",540,802,66,"#ffffff","b","center")
    t("Una pregunta concreta te deja/una entrada para mañana.",71,1112,56,black,"s")
    render("mesa",3)
    start(blue);t("3",73,182,144,"#fff4af")
    t("Deja escrita/la siguiente/acción.",62,402,149,"#ffffff","b",gap=152)
    t("«Buscar la fecha en la libreta azul»/te lleva más lejos que «seguir».",69,1000,54,"#ffffff","g")
    rect(71,1181,935,5,"#fff4af");t("CIERRA LA LIBRETA.   YA LLEGÓ EL TREN.",72,1265,35,"#fff4af","m")
    render("mesa",4)
def bosque():
    ink="#191d20";paper="#f8d8a9";red="#bb3216"
    for j in range(4):
        start(ink if j in (0,2) else paper)
        x0=561*(j%2)+4;y0=701*(j//2)+5
        if j==0:
            photo("bosque",[x0,y0,552,688],0,0,1080,884)
            t("Lo que quedó",63,1061,124,paper,"g")
            t("del fuego.",64,1217,138,paper,"i")
        elif j==1:
            t("Una semilla",66,157,117,ink,"g")
            t("con un ala.",66,281,111,red,"i")
            photo("bosque",[x0,y0,552,685],185,338,700,870)
            t("I.   EL VIENTO",540,1283,35,ink,"m","center")
        elif j==2:
            photo("bosque",[x0,y0,552,687],0,261,1080,1089)
            t("Bajo tierra, otra dirección.",540,156,67,paper,"i","center")
        else:
            photo("bosque",[x0,y0,552,687],0,0,1080,1120)
            t("Un bosque empieza aquí.",540,1263,75,ink,"g","center")
        render("bosque",j+1)
def palabras():
    k="#161619";w="#fffbec";r="#d63c20"
    start(w)
    t("BORRA",54,315,250,k,"b")
    t("un",61,574,267,k,"i")
    rect(446,483,550,16,r)
    t("ADJETIVO",62,810,181,k)
    t("Una clase de escritura/en tres objetos.",67,1136,66,k,"g")
    render("palabras",1)
    start(k);t("La habitación/estaba",61,250,128,w,"g")
    t("desordenada.",65,576,128,w,"i");rect(60,531,871,12,r,100,-6)
    t("¿Qué hay en el suelo?",67,1207,66,w,"s")
    render("palabras",2)
    start(r);t("Una maleta/abierta.",57,295,157,w,"b")
    t("Una camisa/doblada.",60,784,148,w,"g")
    t("Una llave.",62,1196,163,w,"i")
    render("palabras",3)
    start(w);t("¿Acaba de/llegar",56,285,143,k,"g")
    t("o se está/yendo?",56,735,154,r,"i")
    t("La habitación ya tiene una historia.",65,1237,50,k,"b")
    render("palabras",4)
def trayectos():
    k="#072851";w="#f8f1d8";a="#ffc533"
    for j in range(4):
        start(k if j!=3 else a)
        fg=w if j!=3 else k
        t(["Dos rutas.","La velocidad.","La espera.","Cambio de plan."][j],64,179,105,fg,"b")
        t(["¿Llegas antes por la más corta?","Ambas salen a la misma hora.","El segundo sale 15 minutos después.","Ahora conviene el trayecto corto."][j],67,265,48,fg,"s")
        layer("Escala")
        for z in range(2):
            y=514+365*z
            t(("A","B")[z],68,y,66,fg,"m")
            label=[("6 km","9 km"),("12 km/h","27 km/h"),("30 min","20 + 15 min"),("30 min","35 min")][j][z]
            t(label,992,y,84,fg,"b","right")
            if j==1:
                t(("30 minutos","20 minutos")[z],65,y+102,63,a,"i")
            else:
                total=[(6,9),(30,20),(30,35),(30,35)][j][z]
                unit=94 if j==0 else 25
                if j==2 and z==1:rect(75,y+63,15*unit,68,"#dc663d")
                offset=15 if j==2 and z==1 else 0
                rect(75+unit*offset,y+63,(total-offset)*unit,68,a if j!=3 else k)
        t(["DISTANCIA    ·    01","TIEMPO = DISTANCIA ÷ VELOCIDAD","NARANJA = ESPERA","LA HORA DE SALIDA TAMBIÉN CUENTA"][j],65,1248,39,fg,"m")
        render("trayectos",j+1)
def ventanas():
    # A five-page story built only from type and editable primitives.
    lines=["Mi abuela vivía/enfrente.","Al llegar a casa,/encendía mi luz.","Ella encendía/la suya.","Ayer me mudé.","Me mandó/una foto."]
    ink="#141329"; light="#ffda72"; paper="#fff2da"
    for j,line in enumerate(lines):
        start(["#fb805e","#965278","#4b427c","#282348","#141329"][j])
        if j<4:
            for i in range(3):
                rect(0,460+i*85,1080,98,["#fca976","#ea6963","#8d4776"][i],70-j*16)
            layer("Barrio")
            for i,h in enumerate([590,680,544,650,755,698,787,661,543]):
                x=i*126-15
                rect(x,h,127,840,"#583760")
                rect(x+23,h-36,45,38,"#583760")
                for q in range(3):
                    rect(x+14+q*38,h+30+(i%3)*44,14,24,"#e78c68" if (i+q)%3==0 else "#422d59")
            for i,(x,y) in enumerate([(-20,765),(636,590)]):
                layer(["Mi casa","Su casa"][i])
                rect(x,y,464,880,ink)
                rect(x-9,y,482,21,"#31223c")
                rect(x+293,y-107,17,108,ink)
                for dy in [34,62,86]:rect(x+247,y-dy,108,6,ink)
                for n in range(3):
                    for m in range(3):
                        a=x+55+m*132;b=y+66+n*187
                        on=(i==0 and j in (1,2) and m==2 and n==0) or (i==1 and j==2 and m==0 and n==1)
                        rect(a,b,86,128,light if on else "#342b51")
                        rect(a+38,b,8,128,ink)
                        rect(a,b+40,86,7,ink)
                        rect(a-8,b+128,102,8,"#635076")
        else:
            layer("Mensaje")
            rect(162,425,756,780,paper)
            rect(193,456,694,603,"#462f5e")
            rect(249,492,578,567,ink)
            rect(313,541,448,452,light)
            rect(521,541,36,452,ink)
            rect(313,680,448,32,ink)
            rect(276,981,528,31,"#785077")
            t("Ya llegué.",540,1160,74,ink,"i","center")
        layer("Narración")
        t(line,62,162,108 if j!=1 else 100,ink if j==0 else paper,"g")
        render("ventanas",j+1)

if __name__=="__main__":
    series={f.__name__:f for f in (cena,higo,mesa,bosque,palabras,trayectos,ventanas)}
    parser=argparse.ArgumentParser()
    parser.add_argument("series",choices=[*series,"all"])
    parser.add_argument("--out",required=True,type=Path)
    parser.add_argument("--cli")
    args=parser.parse_args()
    out=args.out.resolve()
    cli=binary("vectorcraft",args.cli)
    for f in (series.values() if args.series=="all" else [series[args.series]]):f()
