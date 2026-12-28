"""An imaginary tasting menu derived from a seventeenth-century still life."""
from .mesa import begin,box,layer,text,photo,circle,clip,line,path
L='#e6fe6e'
K='#232715'
W='#fff6d9'

def cover():
    begin(K)
    layer('Naturaleza muerta')
    photo('436636',[52,80,2800,3500],0,0,1080)
    box(0,0,1080,1350,K,23)
    layer('Menú')
    text('EL MENÚ',54,148,123,L,'g')
    text('de un',67,254,92,W,'gi')
    text('cuadro',49,1272,265,L,'gi')
    path('M54 996 Q429 846 1021 954',None,L,4)

def taste():
    begin(L)
    layer('Ingrediente dividido')
    photo('436636',[424,423,1600,1070],0,0,716)
    photo('436636',[850,1840,1530,1180],368,801,712)
    layer('Dos acciones')
    text('La piel,',1041,202,82,K,'gi','right')
    text('a la copa.',1041,284,65,K,'g','right')
    text('El gajo,',34,1039,80,K,'gi')
    text('a la ostra.',34,1126,65,K,'g')
    text('Un limón,',46,633,142,K,'g')
    text('dos gestos.',273,753,136,K,'gi')

def dinner():
    begin(K)
    layer('Ventana de sobremesa')
    photo('436636',[1233,1340,1520,1520],196,60,690,oval=True)
    layer('Último bocado')
    text('De postre,',540,891,134,W,'book','center')
    text('las uvas.',540,1062,185,L,'em','center')
    line(69,1155,1011,1155,L,2)
    text('Menú imaginario a partir de un bodegón',540,1230,48,W,'book','center')
    text('de Jan Davidsz de Heem, hacia 1640. The Met.',540,1293,45,W,'book','center')

PAGES=[cover,taste,dinner]
