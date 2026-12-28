"""A finish comparison, static colour, contour and view with an extra reflection pass."""
from .mesa import begin,layer,box,line,path,ellipse,circle,op,grad,gloss,text,transform
SKIN='#d48b6d'
DEEP='#680725'
P='#ffdfd4'
K='#200817'
V='#ee1047'
WHITE='#fff9e8'
METAL=['#712544','#e4a488','#fdf6e5','#9b4b40','#ffdaba','#f7b390','#672436']
LIP='M-390 0 C-310 -5 -146 -159 -64 -119 Q0 -89 64 -119 C146 -159 310 -5 390 0 C155 17 114 39 0 33 C-110 39 -227 17 -390 0Z'
LOW='M-390 0 Q-217 -5 -92 4 Q-18 27 92 4 Q217 -5 390 0 C296 31 203 192 0 191 C-203 192 -285 43 -390 0Z'

def lips(y,reflection):
    layer('Pigmento · luz común')
    for cmd,tones in [(LOW,['#8f0526','#d7183e','#ef3155','#ba0c36']), (LIP,['#ad0934','#c9043c','#9a092d'])]:
        gloss(transform(cmd,540,y),tones,90)
    path(transform('M-390 0 Q-275 14 -161 -4 Q-79 -10 -34 8 Q0 20 31 8 Q80 -11 165 -4 Q275 12 390 0 Q245 1 152 16 Q0 46 -152 16Z',540,y),DEEP)
    if reflection:
        layer('Reflejo añadido')
        for cmd in ['M-238 54 Q-126 91 58 55 Q-74 112 -238 54Z','M64 56 Q136 56 202 35 Q171 62 64 70Z',
                    'M-185 -82 Q-133 -112 -94 -103 Q-149 -95 -185 -82Z','M82 -101 Q142 -121 223 -63 Q146 -94 82 -101Z']:
            path(transform(cmd,540,y),'#ffbac3')
        for x,h,w in [(416,65,25),(487,89,8),(640,-93,18),(601,86,17),(666,78,6)]:
            ellipse(x,y+h,w,5,WHITE,angle=-8)

def cover():
    begin(P)
    layer('Barra · pigmento satinado')
    gloss('M545 780 L545 230 C555 110 876 -4 919 94 Q958 184 958 265 L958 780 Z',
          [DEEP,'#a20a3b','#ef2353','#fb5370','#d90947','#8d062e'])
    path('M545 244 C548 150 863 -4 918 95 Q944 159 764 247 Q598 326 545 244Z','#ff4162')
    path('M559 239 Q559 163 766 96 Q580 193 559 239Z','#ffbda9')
    layer('Camisa metálica')
    for x,y,w,h in [(493,755,522,621),(448,1003,614,430)]:
        op('shape.rectangle',x=x,y=y,width=w,height=h)
        grad(METAL)
        ellipse(x+w/2,y,w/2,38,DEEP)
        ellipse(x+w/2,y-9,w/2,29,'#fcbe96')
    box(453,1082,604,268,K)
    layer('Título')
    text('¿Otro',41,221,198,K,'book')
    text('rojo?',42,439,217,DEEP,'em')
    text('Prueba|de luz',53,1194,105,K,'light',gap=103)
    text('01',983,1259,126,P,'book','right')

def compare():
    begin(SKIN)
    layer('Dos estudios')
    text('Mismo pigmento.',540,117,108,K,'book','center')
    lips(327,False)
    text('MATE',540,597,46,K,'sans','center')
    line(55,650,1025,650,K,2)
    lips(856,True)
    text('BRILLO',540,1149,46,K,'sans','center')
    text('Solo añadí el reflejo.',540,1275,91,K,'em','center')

def zoom():
    begin(K)
    layer('Ampliación de superficie')
    gloss(transform(LOW,564,90,2.95),['#820124','#d7183e','#f72546','#c30041'],90)
    path('M-80 235 Q281 360 839 229 Q168 451 -80 235Z','#ffc7c7')
    ellipse(236,281,89,16,WHITE,angle=2)
    path('M211 307 L211 743 L294 743',None,WHITE,4)
    text('Aquí cambia',322,784,107,P,'book')
    text('la lectura.',319,900,121,P,'em')
    text('Compara los dos acabados con la|misma luz, encuadre y cantidad.',55,1069,54,P,gap=68)
    text('SIMULACIÓN ILUSTRADA',52,1282,44,P,'mono')
PAGES=[cover,compare,zoom]
