"""An original astronomy print. All hatching and registration marks are editable paths."""
from math import pi, sin
from random import Random
from .base import begin, layer, box, circle, text, ellipse, ray, path, line, points, poly, burst

D='#132345'
N='#244468'
G='#65adad'
R='#d94c35'
F='#ffa472'
P='#f8e7bf'

def dots(x,y,r,color,pitch,seed,coverage=1.0,limit=None):
    """An irregular screen inside a circular colour plate, in several vector compounds."""
    rng=Random(seed)
    marks=[]
    for j in range(-int(r/pitch),int(r/pitch)+1):
        v=j*pitch
        for i in range(-int(r/pitch),int(r/pitch)+1):
            u=(i+(j%2)/2)*pitch
            if u*u+v*v>(r-pitch*.5)**2 or (limit and not limit(u,v)):
                continue
            a=(.12+.17*(v/r+1)*.5+rng.uniform(-.04,.04))*coverage*pitch
            b=a*.73
            marks.append(f'M{x+u-a:.1f} {y+v:.1f} q{a:.1f} {-b*2:.1f} {a*2:.1f} 0 q{-a:.1f} {b*2:.1f} {-a*2:.1f} 0Z')
    for i in range(0,len(marks),250):
        path(' '.join(marks[i:i+250]),color)

def sky(seed,bottom,top=0):
    rng=Random(seed)
    stars=[]
    for j in range(188):
        x=rng.randint(0,1080)
        y=rng.randint(top,bottom)
        r=rng.choice([1,2,2,3,4])
        stars.append(f'M{x-r} {y} l{r} {-r} {r} {r} {-r} {r}Z')
    path(' '.join(stars),P)
    for i in range(7):
        burst(rng.randint(24,1048),rng.randint(top,bottom),rng.randint(8,25),4,P,.2)

def tree(x,y,h,c,seed):
    rng=Random(seed)
    profile=[(x,y-h)]
    for i in range(1,12):
        a=h*i/11
        b=a*rng.uniform(.12,.22)
        profile.extend([(x+b,y-h+a*.91),(x+.3*b,y-h+a*.82)])
    poly(profile+[(2*x-u,v) for u,v in reversed(profile[1:])],c)
    box(x-h*.02,y-h*.30,h*.04,.32*h,c)

def mountain(z,seed):
    layer('Planchas de paisaje')
    rng=Random(seed)
    for row,(color,shade,high) in enumerate([(G,P,0),(N,G,112),(D,N,232)]):
        pts=[]
        for i in range(91):
            x=i*12
            y=z+high+45*sin(i*.081+row*2.2)+23*sin(i*.17+row*3)+rng.uniform(-11,11)
            pts.append((x,y))
        poly(pts+[(1080,1372),(0,1372)],color)
        cuts=[]
        for i,(x,y) in enumerate(pts):
            t=rng.uniform(15,135)
            cuts.append(points([(x,y+6),(x-44,y+t),(x+6,y+6)]))
        path(' '.join(cuts),shade)
    for j in range(11):
        x=rng.choice([0,1080])+rng.randint(-220,220)
        tree(x,1348,rng.randint(232,491),D,19+j)

def crescent(x,y,r):
    circle(x+8,y-4,r,R)
    circle(x,y,r,P)
    dots(x,y,r,F,13,8)
    path(f'M{x} {y-r} C{x-.48*r} {y-.72*r} {x-.48*r} {y+.72*r} {x} {y+r} '
         f'C{x+.5523*r} {y+r} {x+r} {y+.5523*r} {x+r} {y} '
         f'C{x+r} {y-.5523*r} {x+.5523*r} {y-r} {x} {y-r} Z',D)
    dots(x,y,r,N,15,5,.8,lambda u,v:u>0)
    for u,v,a in ((-.73,-.22,.08),(-.62,.41,.12),(-.57,-.49,.07),(-.82,.06,.04),(-.46,.71,.04)):
        ellipse(x+r*u,y+r*v,r*a*.7,r*a,R,angle=-22)
        ellipse(x+r*u+3,y+r*v+4,r*a*.63,r*a*.84,F,angle=-22)

def cover():
    begin(D)
    layer('Cielo de tinta')
    sky(9,1026,382)
    text('¿Quién se comió',534,146,137,R,'book','center')
    text('¿Quién se comió',540,143,137,P,'book','center')
    text('la Luna?',530,363,247,P,'em','center')
    layer('Luna · reserva y trama')
    crescent(568,754,352)
    mountain(1003,14)
    layer('Pie de impresión')
    text('CUADERNO DE CIELO',540,1296,42,P,'mono','center')

def terminator():
    begin(P)
    text('Ahí es de noche.',53,158,137,D,'book')
    layer('Cuarto lunar')
    x,y,r=536,603,352
    circle(x-6,y+5,r+2,R)
    circle(x,y,r,D)
    dots(x,y,r,N,15,28,1.48)
    path(f'M{x} {y-r} A{r} {r} 0 0 0 {x} {y+r} Z',F)
    dots(x,y,r,R,13,23,1,lambda u,v:u<-4)
    for i,(u,v,a) in enumerate([(-110,-136,62),(-37,142,28),(-215,95,90),(-186,-79,20),(-85,208,36),(124,201,47),(126,-110,65),(220,71,32)]):
        c=R if u<0 else G
        ellipse(x+u,y+v,a*.78,a,c,angle=16)
        ellipse(x+u+7,y+v+8,a*.69,a*.84,F if u<0 else N,angle=16)
    layer('Noche indicada')
    path('M711 577 C919 523 989 424 921 276 M766 540 L711 577 L779 583',None,G,9)
    text('El Sol ilumina la mitad de la Luna.',49,1080,65,D,'book')
    text('A lo largo del mes vemos más o|menos de esa mitad iluminada.',56,1180,57,D,'sans',gap=72)

def demo():
    begin(D)
    layer('Experimento · luz lateral')
    text('Pruébalo con',52,156,125,P,'book')
    text('una pelota.',49,313,164,F,'em')
    poly([(204,573),(791,416),(791,867),(204,725)],F)
    rays=[]
    for i in range(13):
        rays.append(f'M196 {573+i*13} L797 {428+i*36}')
    path(' '.join(rays),None,P,4)
    circle(197,646,71,P)
    poly([(32,561),(222,462),(222,827),(32,732)],R)
    for i in range(14):
        line(50+i*12,568-i*6,50+i*12,725+i*6,F,3)
    circle(806,642,222,G)
    dots(806,642,222,D,10,4)
    path('M806 420 A222 222 0 0 0 806 864 Z',P)
    dots(806,642,222,F,11,6,1,lambda u,v:u<0)
    path('M669 467 Q865 609 692 833 M615 534 Q771 653 642 790',None,R,9)
    layer('Instrucción')
    text('Deja la lámpara y la pelota fijas.',50,1009,62,P,'sans')
    text('Camina alrededor de la pelota.',50,1097,62,P,'sans')
    text('¿Qué parte ves iluminada?',45,1249,85,F,'em')

def eclipse():
    begin(P)
    text('¿Y la sombra',52,156,142,D,'book')
    text('de la Tierra?',49,312,149,D,'em')
    layer('Alineación esquemática')
    box(0,401,1080,503,D)
    sky(121,870,430)
    circle(-61,650,238,R)
    dots(-61,650,237,F,17,32)
    poly([(480,522),(1080,600),(1080,701),(480,778)],N)
    circle(480,650,128,G,P,4)
    poly([(460,550),(393,598),(450,647),(437,686),(502,732),(558,690),(516,638),(550,592)],D)
    path('M480 522 A128 128 0 0 1 480 778Z',N)
    dots(480,650,128,D,11,2,.91)
    circle(480,650,128,None,G,5)
    circle(892,650,49,R)
    dots(892,650,48,D,9,7)
    for x,name in ((208,'Sol'),(480,'Tierra'),(888,'Luna')):
        text(name,x,854,49,P,'mono','center')
    layer('Excepción')
    text('Cuando la Luna entra en esa sombra',51,1032,57,D)
    text('vemos un eclipse lunar.',46,1150,97,D,'book')
    text('ESQUEMA SIN ESCALA',51,1280,41,D,'mono')

def final():
    begin(D)
    layer('Prueba de observación')
    sky(13,1091,300)
    text('La próxima vez',538,147,134,P,'book','center')
    text('que veas una luna fina…',540,265,91,P,'em','center')
    crescent(529,608,270)
    for i in range(-8,9):
        a=i*pi/17
        path(points([ray(529,608,270,a),ray(529,608,270,a+.079)],False),None,P,5)
    mountain(910,63)
    layer('Cierre')
    box(0,1070,1080,280,D)
    text('Completa el círculo.',540,1183,98,P,'em','center')
    text('La parte que falta sigue ahí.',540,1271,64,P,'sans','center')

PAGES=[cover,terminator,demo,eclipse,final]
