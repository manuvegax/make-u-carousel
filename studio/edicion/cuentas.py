"""Simple equal shares, explicitly hypothetical and without interest."""
from .mesa import begin,layer,box,line,path,circle,ellipse,poly,text,transform
K='#12443a'
P='#f8f7de'
A='#8be8ac'
Y='#ffbe39'
B='#823713'
TOTAL=240

def share(months):
    return divmod(TOTAL,months)

def coin(x,y,r):
    ellipse(x,y+12,r,r*.94,B,K,4)
    ellipse(x,y,r,r*.94,Y,K,4)
    ellipse(x,y,r*.82,r*.76,None,B,3)
    text('€',x,y+r*.41,1.26*r,B,'bold','center')

def cover():
    begin(A)
    layer('Calendario de pared')
    box(110,181,913,913,K)
    box(68,137,913,913,P)
    box(68,137,913,173,K)
    for i in range(7):
        box(143+118*i,70,33,143,Y)
    text('DICIEMBRE',527,283,66,P,'mono','center')
    text('240',105,842,574,K,'block')
    coin(879,837,159)
    text('Se paga en diciembre.',52,1199,90,K,'bold')
    text('El primer sobre es de enero.',57,1293,68,K,'sans')

def months():
    begin(K)
    text('12 meses por delante',53,133,83,P,'bold')
    layer('Reparto en doce sobres')
    for i in range(12):
        x,y=58+i%3*332,215+i//3*206
        box(x,y,300,183,A)
        poly([(x,y),(x+150,y+74),(x+300,y)],P,K,3)
        text('20 €',x+150,y+152,80,K,'bold','center')
    text('240 € ÷ 12 = 20 €',49,1168,104,P,'bold')
    text('por mes, si partes de cero.',53,1275,66,P)

def four():
    begin(P)
    text('¿Solo quedan',50,160,130,K,'bold')
    text('4 meses?',46,363,212,K,'block')
    layer('Mismo total en cuatro plazos')
    for i in range(4):
        x=49+i*249
        box(x,472,231,461,K)
        for j in range(3):
            coin(x+116,804-115*j,82)
        text('60 €',x+116,1033,75,K,'bold','center')
    text('240 € ÷ 4 = 60 €',48,1175,106,K,'bold')
    text('Mismo total. Menos tiempo.',54,1279,64,K)

def personal():
    begin(Y)
    layer('Hoja de cálculo manual')
    box(63,66,954,1210,P)
    text('Haz tu cuenta',107,219,113,K,'bold')
    for i,(q,num) in enumerate([('Factura','240 €'),('Ya reservado','80 €'),('Falta','160 €')]):
        y=415+i*181
        text(q,111,y,65,K)
        text(num,964,y,73,B,'mono','right')
        line(113,y+47,966,y+47,K,3)
    text('Si faltan cuatro meses,',112,937,66,K)
    text('160 € ÷ 4 = 40 €',109,1052,85,K,'bold')
    text('Ejemplo sin intereses ni recargos.',111,1204,45,K)
PAGES=[cover,months,four,personal]
