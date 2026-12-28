"""Readability of an imaginary community poster."""
from .mesa import begin,box,text,layer,photo,line,path,poly
C='#ffdd2a'
K='#251616'
W='#fff6db'
R='#cb3915'
def wall():
    begin(W)
    layer('Fotografía de Carlo Ponti')
    photo('764756',[190,321,1680,2100],0,0,1080)
    layer('Cartel sobre el muro')
    poly([(17,480),(780,393),(823,896),(60,972)],C)
    for i,s in enumerate(('Lee esto','desde la','otra acera.')):
        text(s,64+14*i,640+i*146,141,K,'block',angle=-6)
    box(0,1253,1080,97,K)
    text('CARLO PONTI    /    HACIA 1870    /    THE MET',540,1318,36,W,'mono','center')

def sample():
    begin(C)
    layer('Jerarquía por urgencia')
    text('Comedor',43,205,210,K,'block')
    text('vecinal',43,416,246,K,'block')
    box(0,478,1080,304,K)
    text('GRATIS',534,735,292,C,'block','center')
    text('Sábado, de 13 a 15 h',54,932,79,K,'bold')
    text('Patio de la biblioteca',54,1035,77,K)
    line(54,1118,1025,1118,K,5)
    text('EJEMPLO FICTICIO',55,1210,52,K,'mono')
    text('Sin inscripción previa.',55,1291,54,K,'sans')

def lesson():
    begin(K)
    layer('Acceso a distancia')
    text('Aléjate',44,241,253,C,'block')
    text('del anuncio.',44,434,193,W,'block')
    for i,(a,b) in enumerate([('Qué','Comedor vecinal'),('Precio','Gratis'),('Cuándo','Sábado, 13 a 15 h'),('Dónde','Biblioteca, patio')]):
        y=622+i*123
        line(54,y-82,1019,y-82,W,2)
        text(a,56,y,59,C,'bold')
        text(b,1015,y,58,W,'sans','right')
    text('¿Sigues leyendo estos cuatro datos?',51,1190,54,W)
    text('Inclúyelos también en el pie.',51,1277,56,C,'bold')

PAGES=[wall,sample,lesson]
