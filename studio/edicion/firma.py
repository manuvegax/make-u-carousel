"""A designer's portfolio. The visible edits constitute the evidence."""
from .mesa import begin,box,text,layer,photo,op,line,path,clip

K='#042230'
W='#fbf1d4'
L='#c9ef66'
D='#8fbea9'
def book(x,y,w,version):
    layer('Tapa '+str(version))
    box(x+13,y+21,w,w*1.44,K,22)
    if version==0:
        photo('285421',[95,114,2500,3600],x,y,w)
        text('HERBARIO',x+w*.5,y+w*.29,w*.157,W,'book','center')
    else:
        box(x,y,w,1.44*w,K)
        photo('285421',[316,521,2050,2050],x+w*.15,y+w*.45,w*.73)
        text('Herbario',x+w*.13,y+w*.32,w*.181,W,'book')
        text('01',x+w*.86,y+w*1.34,w*.10,W,'em','right')
    box(x+w*.018,y,w*.011,1.44*w,W,36)
    box(x+w*.048,y,w*.005,1.44*w,K,52)

def begin_case():
    begin(K)
    layer('Original de Anna Atkins')
    photo('285421',[122,107,2440,3050],0,0,1080)
    box(0,0,1080,1350,K,21)
    layer('Corte de dirección')
    box(47,742,640,563,L)
    text('Mi primer|diseño',77,868,110,K,'bold',gap=114)
    text('tapaba|la planta.',75,1121,123,K,'em',gap=132)

def contrast():
    begin(W)
    text('Separé el título',48,144,125,K,'book')
    text('de la imagen.',49,272,129,K,'em')
    book(52,408,445,0)
    book(573,408,445,1)
    layer('Alternativas')
    for x,t in ((52,'ANTES'),(573,'DESPUÉS')):
        text(t,x,1181,51,K,'mono')
    text('Misma obra. Dos pruebas de cubierta.',50,1282,52,K)

def source():
    begin(K)
    text('Conservé',49,163,143,W,'book')
    text('este gesto.',49,302,140,L,'em')
    layer('Selección')
    photo('285421',[316,521,2050,2050],50,375,710)
    layer('Nota sobre las ramas')
    path('M955 695 Q922 382 574 531 L604 479 M574 531 L632 533',None,L,5)
    box(568,743,497,198,K)
    text('La diagonal|de las hojas.',599,818,65,L,'bold',gap=75)
    text('Cianotipia de Anna Atkins',49,1216,62,W,'book')
    text('1851–54   /   The Met',50,1290,48,W,'mono')

def finish():
    begin(D)
    book(209,52,648,1)
    layer('Conclusión del proyecto')
    text('Dejé espacio para leer',540,1140,94,K,'book','center')
    text('y para mirar.',540,1265,126,K,'em','center')
PAGES=[begin_case,contrast,source,finish]
