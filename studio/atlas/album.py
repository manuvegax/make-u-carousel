"""A fictional family album. Embedded images from studio/assets, shaped in VectorCraft."""
from random import Random
from .base import d, begin, path, box, circle, layer, text, transform, points, ellipse, op

P='#f3e8cb'
W='#fff8e6'
K='#211f17'
B='#1537a6'
T='#ed5024'
# Silhouettes follow the two specific objects in the supplied prop sheet.
CAM=('M7 42 Q7 12 44 12 L66 12 L66 1 L119 1 L120 12 L338 12 '
     'Q370 12 370 43 L370 224 Q370 252 345 252 L32 252 Q6 252 6 225 '
     'L6 78 L2 78 L2 58 L7 58 Z')
TAPE=('M2 132 L16 116 L27 77 L17 50 L27 34 L18 23 L69 18 L144 16 '
      'L181 22 L198 18 L216 20 L320 14 L379 7 L410 9 L401 25 '
      'L404 39 L394 69 L397 91 L387 118 L293 122 L284 125 L197 124 L101 128 L50 123 Z')

def clipping():
    op("select.none")
    op("layer.clippingMask.toggle")

def prop(which,x,y,s):
    if which=='cam':
        shape,crop=CAM,[435,494,378,260]
    else:
        shape,crop=TAPE,[400,966,414,138]
    layer('Sombra de contacto · '+which)
    for off,tone in ([(15,'#c9b894'),(9,'#ad9e84'),(4,'#6a604c')] if which=='cam' else [(4,'#ad9e84')]):
        path(transform(shape,x+off*.48,y+off,s),tone)
    layer('Recorte · '+which)
    d.photo('mesa-trabajo',crop,x,y,crop[2]*s,crop[3]*s)
    path(transform(shape,x,y,s),P)
    clipping()

def torn(x,y,w,h,seed):
    rng=Random(seed)
    a=[(x+w*i/66,y+rng.uniform(-6,6)) for i in range(67)]
    b=[(x+w*i/66,y+h+rng.uniform(-8,8)) for i in range(66,-1,-1)]
    return points(a+b)

def print_photo(crop,x,y,w,h):
    layer('Borde de copia y sombra')
    box(x-14,y-8,w+33,h+54,'#bcae90')
    box(x-19,y-19,w+38,h+55,W)
    layer('Copia · borde rasgado')
    d.photo('mesa',crop,x,y,w,h)
    path(torn(x,y+9,w,h-22,42),K)
    clipping()

def cover():
    begin(P)
    layer('Título caligráfico')
    text('¿Dónde estaba',55,185,149,K,'book')
    text('mamá?',38,474,332,B,'em')
    print_photo([243,415,710,372],55,506,970,508)
    prop('tape',699,483,.70)
    layer('Anotación sobre la copia')
    path('M524 922 C391 788 594 639 762 705 C926 774 790 1002 554 953 C443 931 404 844 485 767',None,W,7)
    path('M607 960 Q624 1086 803 1102 M607 960 L591 1009 M607 960 L648 996',None,B,7)
    text('Su silla.',471,1198,87,B,'hand',angle=-4)
    text('ÁLBUM DE FAMILIA',53,1281,39,K,'mono')

def lens():
    begin(P)
    layer('Voz del hijo')
    text('Mamá hizo',43,197,190,B,'book')
    text('todas',48,386,212,B,'em')
    text('las fotos.',541,380,133,K,'book')
    prop('cam',101,431,2.31)
    layer('Reflejo en el objetivo')
    d.photo('mesa',[353,136,309,264],388,651,276,236)
    circle(526,767,109,K)
    clipping()
    layer('Aro y reflejo')
    circle(526,767,109,None,K,9)
    ellipse(489,698,34,10,W,angle=-31)
    text('Por eso nunca salía',540,1161,82,K,'g','center')
    text('en ninguna.',540,1268,101,K,'gi','center')

def timer():
    begin(B)
    layer('Temporizador · diez segundos')
    text('10',28,684,819,P,'block')
    text('s',791,446,377,P,'em')
    layer('Papel sobre las cifras')
    path(torn(50,593,980,490,3),K)
    path(torn(42,576,980,490,5),W)
    text('Dejé la cámara en la repisa.',93,700,69,K,'book')
    text('Puse el temporizador.',93,787,69,K,'book')
    text('—Mamá, esta vez',123,930,80,B,'hand',angle=-3)
    text('siéntate conmigo.',213,1021,77,B,'hand',angle=-3)
    prop('tape',591,487,.89)
    layer('Cuenta atrás')
    text('Corrí a la mesa.',50,1267,114,P,'em')

def laughter():
    begin(P)
    layer('Última toma')
    text('A los ocho segundos',51,148,107,K,'book')
    text('ya estábamos sentados.',55,258,91,B,'em')
    print_photo([172,1176,724,391],52,365,976,527)
    prop('tape',85,299,.76)
    layer('Remate')
    text('A los diez,',50,1094,132,K,'book')
    text('ya nos reíamos.',47,1254,144,B,'em')
    path('M231 1292 Q576 1265 1004 1285 Q616 1274 242 1301Z',T)

PAGES=[cover,lens,timer,laughter]
