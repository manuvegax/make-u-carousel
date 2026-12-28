"""A fictional pottery shop. Front elevation, plan and quarter turn."""
from random import Random
from .mesa import begin,layer,box,text,gloss,ellipse,circle,op,grad,line,path,transform

PAPER='#fae8c7'
INK='#13332f'
ORANGE='#f28944'
SEA='#60bf9e'
EDGE='#225f50'
GLAZE=['#1d544a','#439576','#61b798','#67b294','#3e8c7b','#105b54','#21564b']
CLAY=['#8b3f2b','#d4854e','#e8ab6d','#a46238','#69331f']
DIAMETER,SPAN,SLOT,DEPTH=8,12,10,13

def sign():
    layer('ASA · tres letras dibujadas')
    for x in (23,683):
        path(transform('M0 410 L145 59 L253 59 L380 410 L247 410 L222 339 L76 339 L46 410Z',x),INK)
        path(transform('M92 297 L164 130 L213 297Z',x),ORANGE)
    path('M645 161 C601 70 441 67 467 137 C486 187 703 150 703 294 C703 431 498 449 376 382 L367 273 C441 407 627 399 603 325 C590 280 365 312 365 168 C365 41 560 24 655 82 L676 161Z',INK)

def cup(x,y,s,bg):
    def shell(c,t):
        gloss(transform(c,x,y,s),t)
    def oval(a,b,w,h,c):
        ellipse(x+s*a,y+s*b,w*s,h*s,c)
    layer('Apoyo')
    oval(364,560,346,55,'#cb713c' if bg==ORANGE else '#d1af88')
    oval(331,555,246,48,'#76361e')
    layer('Asa · luz de la izquierda')
    shell('M573 113 C700 -4 960 -8 960 196 C960 360 782 442 611 437 L583 353 C730 348 874 281 874 196 C874 77 677 155 591 215Z',
          [INK,SEA,'#8cd3ac',EDGE])
    shell('M630 157 C765 77 898 80 898 196 C898 327 712 377 623 386 L602 348 C730 348 874 281 874 196 C874 77 677 155 591 215Z',
          [EDGE,INK,EDGE])
    layer('Pie de barro sin vidriar')
    shell('M80 462 L560 462 L552 539 C541 607 88 607 80 539Z',CLAY)
    layer('Cuerpo · esmalte de cobre')
    shell('M0 0 L640 0 Q641 451 559 507 Q357 565 87 508 Q2 489 0 0Z',GLAZE)
    shell('M72 101 Q86 444 130 480 Q95 459 72 101Z',['#a7d7ad','#68b899'])
    shell('M94 109 Q108 389 130 408 Q108 334 94 109Z',['#c4e5bd','#82c5a4'])
    layer('Moteado reproducible')
    rng=Random(41)
    for j in range(78):
        v=rng.randint(95,482)
        u=rng.randint(int(28+(v/480)**3*63),int(604-(v/480)**3*61))
        r=rng.uniform(1.2,3.8)
        oval(u,v,r,r*.83,rng.choice([INK,EDGE,'#edc27d']))
    layer('Boca · borde y oclusión')
    oval(320,0,320,76,'#b8dfb4')
    shell('M14 0 C14 -84 626 -84 626 0 C626 80 14 80 14 0Z',
          [INK,'#16463b','#236652','#479670','#9ace91'])
    oval(317,46,115,5,'#72b894')

def front():
    begin(ORANGE)
    sign()
    cup(60,528,.935,ORANGE)
    layer('Pregunta')
    text('¿Cabe en tu repisa?',53,1273,98,INK,'gb')
    text('TALLER DE CERÁMICA',1005,508,43,INK,'tech',angle=90)

def measure():
    begin(PAPER)
    text('Cuenta el asa.',50,166,137,INK,'gb')
    text('El cuerpo mide 8 cm de diámetro.',53,278,57,INK,'sans')
    unit=76
    cup(70,469,unit/80,PAPER)
    layer('Cota de ancho')
    x=70+unit*SPAN
    line(70,1057,x,1057,INK,5)
    for u in [70,x]:
        line(u,1026,u,1089,INK,6)
    text('12 cm',531,1225,134,INK,'wide','center')
    text('Ancho total de la taza',533,1303,52,INK,'tech','center')

def plan(x,y,turned):
    unit=41
    box(x,y,SLOT*unit,DEPTH*unit,PAPER)
    r=DIAMETER*unit/2
    a=x+unit+r
    b=y+(DEPTH-SPAN if turned else DEPTH-DIAMETER)*unit/2+r
    u=0 if turned else 1
    v=1 if turned else 0
    length=(SPAN-DIAMETER)*unit
    cx,cy=a+u*(r+length/2-10),b+v*(r+length/2-10)
    ellipse(cx,cy,length/2+10 if u else 36,length/2+10 if v else 36,SEA)
    ellipse(cx,cy,length/2-14 if u else 16,length/2-14 if v else 16,EDGE)
    circle(a,b,r,SEA)
    circle(a,b,r-16,EDGE)
    circle(a,b,r-39,INK)
    for i in (0,SLOT):
        line(x+i*unit,y-16,x+i*unit,y+DEPTH*unit+16,ORANGE,7)

def turn():
    begin(INK)
    text('Gírala.',40,193,193,PAPER,'gb')
    text('Hueco de 10 × 13 cm',59,318,74,PAPER,'tech')
    layer('Vista desde arriba · escala común')
    plan(46,416,False)
    plan(613,416,True)
    text('Sobresale',251,1054,67,ORANGE,'bold','center')
    text('Cabe',820,1054,67,SEA,'bold','center')
    text('Antes de elegir, mide ancho y fondo.',47,1196,56,PAPER,'sans')
    text('ASA    /    MODELO FICTICIO',51,1294,42,SEA,'mono')

PAGES=[front,measure,turn]
