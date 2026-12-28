"""An illustrated B2B intake workflow with test orders. No fabricated app screenshots."""
from .mesa import begin,layer,poly,box,text,line,circle,path
from collections import defaultdict
K='#152120'
P='#e6e8df'
A='#ff5717'
W='#ffffff'
ORDERS=[('A-16','Lina','Norte'),('A-17','Joel','Sur'),('A-17','Joel','Sur')]

def classify(rows):
    by_id=defaultdict(set)
    for key,name,zone in rows:
        by_id[key].add((name,zone))
    return {k:'revisar' if len(v)>1 else 'único' for k,v in by_id.items()}

def carton(x,y,s,c,label):
    def pts(a):return [(x+i*s,y+j*s) for i,j in a]
    poly(pts([(0,0),(220,-95),(472,2),(252,97)]),W,K,5)
    poly(pts([(0,0),(252,97),(252,302),(0,205)]),c,K,5)
    poly(pts([(252,97),(472,2),(472,208),(252,302)]),P,K,5)
    poly(pts([(85,-36),(131,-56),(381,42),(381,109),(340,126),(340,57)]),K)
    text(label,x+17*s,y+159*s,78*s,W if c==K else K,'mono',angle=21)
    for i in range(11):
        a=x+(290+14*i)*s
        b=y+(194-6*i)*s
        line(a,b,a,b+54*s,K,(4+i%3*2)*s)

def cover():
    begin(P)
    layer('Entrada · pedidos de prueba')
    text('3 filas.',43,224,207,K,'wide')
    text('¿3 envíos?',48,378,147,K,'bold')
    layer('Bultos')
    carton(482,520,1.12,K,'A-16')
    carton(42,808,1.09,A,'A-17')
    carton(454,918,1.12,A,'A-17')
    box(0,1272,1080,78,K)
    text('OPERACIONES   /   DATOS DE PRUEBA',53,1324,40,W,'mono')

def register():
    begin(K)
    layer('Filas sin editar')
    text('Solo hay dos ID.',51,140,111,W,'bold')
    text('El pedido A-17 llegó dos veces.',55,233,57,P)
    for i,row in enumerate([('ID','CLIENTE','RUTA'),*ORDERS]):
        y=424+144*i
        if i>1:box(46,y-90,974,121,A)
        for x,t in zip([80,348,805],row):
            text(t,x,y,62 if i else 48,K if i>1 else W,'mono')
    layer('Consolidación')
    path('M82 946 V991 H993 V946 M534 991 V1063 M496 1022 L534 1063 L572 1022',None,A,9)
    text('Un solo envío',538,1174,100,W,'bold','center')
    text('para A-17.',538,1280,88,A,'mono','center')

def exception():
    begin(W)
    text('¿Y si cambia',54,156,119,K,'bold')
    text('la dirección?',48,303,121,K,'bold')
    for i,zone in enumerate(('Sur','Norte')):
        y=423+305*i
        box(50,y,978,266,P)
        text('A-17',91,y+113,101,K,'mono')
        text('Joel',98,y+199,62,K)
        text(zone,961,y+170,135,K,'block','right')
    path('M634 877 Q627 753 880 753 Q1032 748 1000 920 Q644 1014 634 877Z',None,A,9)
    text('Dos destinos para un ID.',60,1127,77,K,'bold')
    text('Pausa el envío y revisa el caso.',60,1236,63,K)

def workflow():
    begin(K)
    layer('Regla del ejercicio')
    text('Antes de imprimir',59,137,96,P,'bold')
    text('las etiquetas',55,263,120,W,'bold')
    for i,(a,b) in enumerate([('Agrupa','por ID de pedido.'),('Compara','cliente y destino.'),('Separa','las discrepancias.')]):
        y=460+238*i
        line(65,y-101,1011,y-101,P,3)
        text('0'+str(i+1),62,y+22,118,A,'block')
        text(a,248,y,92,W,'bold')
        text(b,248,y+82,64,P)
    text('Ejemplo de prueba. Conserva una copia|de todas las filas originales.',63,1195,42,P,'mono',gap=63)
PAGES=[cover,register,exception,workflow]
