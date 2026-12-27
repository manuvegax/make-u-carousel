"""Illustrative two-run kitchen. Same plan and scale for both opening tests."""
from .base import begin, box, layer, path, poly, line, text, ellipse, circle

K='#183e36'
BG='#f6f0df'
WHITE='#fffdf4'
FOG='#c7dac6'
GR='#749889'
BRICK='#b6381b'
PINK='#f69669'
EDGE='#ceb89d'
BROWN='#965132'
WOOD='#dfa577'
# cm. Two banks of 60 cm, 90 cm between, 4 modules of length 60 cm.
BANK=60
AISLE=90
EXTENSION=55
OVERLAP=2*EXTENSION-AISLE

def view(x,y,z):
    return 58+x*3.38+y*1.03,675+y*1.60-z*3.08

def plane(vertices,c,edge=K,w=2):
    poly([view(*p) for p in vertices],c,edge,w)

def slab(x,y,z,w,h,c,edge=K,t=2):
    plane([(x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z)],c,edge,t)

def front(x,y,z,w,h,c,edge=K):
    plane([(x,y,z),(x+w,y,z),(x+w,y,z+h),(x,y,z+h)],c,edge)

def side(x,y,z,w,h,c):
    plane([(x,y,z),(x,y+w,z),(x,y+w,z+h),(x,y,z+h)],c)

def island(x):
    front(x,240,0,60,89,WOOD)
    for j in range(2,60,3):
        line(*view(x+j,240,1),*view(x+j,240,88),BROWN,2)
    side(x,0,0,240,89,GR if x else BROWN)
    if x:
        for m in range(4):
            for j,h in [(5,39),(44,23),(67,20)]:
                side(x,60*m,j,60,h,FOG)
                line(*view(x,60*m+20,j+h-4),*view(x,60*m+40,j+h-4),K,4)
    front(x,240,87,60,4,EDGE)
    slab(x,0,91,60,240,WHITE)
    if not x:
        slab(7,53,91,46,56,K)
        for i in (19,42):
            for j in (68,94):
                ellipse(*view(i,j,91),26,13,None,WHITE,2)
        slab(10,158,91,38,52,WOOD,BROWN)
        for j,k in [(21,173),(34,177),(25,192)]:
            a,b=view(j,k,94)
            circle(a,b,17,BRICK,K,2)
            ellipse(a+4,b-15,10,4,K,angle=-26)
    else:
        slab(159,147,91,40,53,GR)
        slab(164,151,91,35,49,K)
        a,b=view(192,181,91)
        ellipse(a,b,12,6,EDGE)
        a,b=view(201,147,91)
        path(f'M{a} {b} v-58 q0 -23 -25 -23 h-39 q-19 0 -19 18 v16',None,K,10)
        for i in range(5):
            line(*view(163,207+i*6,91),*view(196,207+i*6,91),EDGE,3)
        for x1,r,h in [(175,24,69),(187,17,49)]:
            a,b=view(x1,68,91)
            ellipse(a+7,b+2,r+4,10,EDGE)
            box(a-r,b-h,r*2,h,WOOD)
            ellipse(a,b-h,r,r*.4,BROWN,K,2)
            path(f'M{a-r} {b-h} v{h} q{r} 14 {2*r} 0 v{-h}',None,K,2)

def drawer(x,y):
    slab(x,y,65,55,60,WOOD)
    for a in (0,59):
        front(x,y+a,65,55,18,BRICK)
    for a in (0,54):
        side(x+a,y,65,60,18,PINK)
    slab(x+3,y+5,80,49,50,WHITE)
    for j in range(4):
        line(*view(x+5,y+10+10*j,81),*view(x+47,y+10+10*j,81),BROWN,3)

def model(opened=False):
    layer('Suelo · proyección paralela')
    slab(0,0,0,210,240,FOG)
    for i in range(0,241,30):
        line(*view(0,i,0),*view(210,i,0),GR,2)
    for i in range(0,211,30):
        line(*view(i,0,0),*view(i,240,0),GR,2)
    plane([(60,0,0),(79,19,0),(79,240,0),(60,240,0)],GR,None)
    layer('Módulos · agua')
    island(150)
    if opened:
        layer('Cajones en módulos distintos')
        drawer(95,60)
        drawer(60,120)
    layer('Módulos · cocción')
    island(0)
    layer('Cota entre frentes')
    a,b=view(60,240,0)
    u,v=view(150,240,0)
    line(a,b+42,u,b+42,K,3)
    for x in (a,u):
        line(x,b+15,x,b+64,K,3)
        line(x-10,b+50,x+10,b+34,K,3)
    text('90 cm',(a+u)/2,b+109,56,K,'code','center')

def cover():
    begin(BG)
    layer('Proyecto')
    text('EN EL PLANO',51,134,116,K,'bold')
    text('CABÍA TODO.',48,298,122,K,'bold')
    box(888,46,122,251,BRICK)
    text('01',949,262,73,BG,'code','center')
    model()
    text('¿Y con los cajones abiertos?',59,1290,70,K,'sans')

def plan(stagger):
    layer('Planta · dos frentes')
    # 1 cm = 4.4 px. All edges in the same coordinate system.
    def x(n):return 78+n*4.4
    def y(n):return 443+n*4.4
    def rect(a,b,w,h,c):
        box(x(a),y(b),w*4.4,h*4.4,c)
    rect(0,0,210,120,WHITE)
    for a in (0,150):
        for b in (0,60):
            rect(a,b,60,60,FOG)
            path(f'M{x(a)} {y(b)} h264 v264 h-264Z',None,K,3)
            for i in range(12):
                u=x(a)+10+22*i
                line(u,y(b)+6,u,y(b+60)-6,GR,2)
    line(x(60),y(-12),x(150),y(-12),K,3)
    for a in (60,150):
        line(x(a),y(-16),x(a),y(124),K,3)
    text('90 cm',540,y(-16),47,K,'mono','center')
    layer('Huella de apertura')
    b=60 if stagger else 0
    for a,k in ((BANK,b),(BANK+AISLE-EXTENSION,0)):
        rect(a,k,EXTENSION,60,PINK)
        path(f'M{x(a)} {y(k)} h{4.4*EXTENSION} v264 h{-4.4*EXTENSION}Z',None,K,4)
    text('55',x(77),y(b+35),56,K,'mono','center')
    text('55',x(132),y(35),56,K,'mono','center')
    if not stagger:
        layer('Conflicto simulado')
        rect(95,0,OVERLAP,60,BRICK)
        for j in range(10):
            line(x(96),y(5+j*6),x(114),y(1+j*6),WHITE,3)
        line(540,y(60),540,y(79),BRICK,4)
        text(f'{OVERLAP} cm',540,y(96),67,BRICK,'bold','center')
    else:
        path(f'M{x(48)} {y(28)} v273 m-21 -21 l21 21 21 -21',None,K,8)
        rect(10,52,30,16,FOG)
        text('60',x(25),y(64),52,K,'mono','center')

def conflict():
    begin(BG)
    text('CHOCAN.',48,173,166,BRICK,'bold')
    text('02',1009,167,78,K,'code','right')
    text('Cada cajón sale 55 cm. El paso mide 90.',55,284,51,K)
    plan(False)
    layer('Comprobación')
    text('55 + 55 − 90 = 20 cm',540,1149,80,BRICK,'code','center')
    text('En rojo, el espacio que les falta.',540,1265,56,K,'sans','center')

def stagger():
    begin(BG)
    text('UN MÓDULO.',48,161,124,K,'bold')
    text('03',1009,160,78,K,'code','right')
    text('Movemos un cajón 60 cm a lo largo.',55,281,51,K)
    plan(True)
    layer('Lectura')
    text('Mismo pasillo.',60,1133,100,K,'bold')
    text('Otra posición.',60,1260,100,BRICK,'bold')

def final():
    begin(BG)
    text('ABRE LOS DOS',53,141,106,K,'bold')
    text('EN EL DIBUJO.',53,292,107,K,'bold')
    box(888,46,122,251,K)
    text('04',949,262,73,BG,'code','center')
    model(True)
    text('Comprueba también dónde vas a estar tú.',540,1283,50,K,'sans','center')

PAGES=[cover,conflict,stagger,final]
