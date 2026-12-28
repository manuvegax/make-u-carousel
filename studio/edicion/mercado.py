"""Small-sample comparison. One pictogram equals one response."""
from .mesa import begin,layer,text,circle,line,box,path
P='#efe8fc'
K='#281640'
B='#5635b6'
T='#ff705c'
W='#ffffff'
DATA=((8,10),(80,100))

def dots(a,x,y,k,r):
    yes,n=a
    for i in range(n):
        u,v=x+(i%10)*k,y+(i//10)*k
        circle(u,v,r,B if i<yes else P,B,3)
        if i<yes and k>50:circle(u,v,r*.21,P)
def claim():
    begin(B)
    layer('Cifra y pregunta')
    text('PREFIEREN LA OPCIÓN A',539,151,60,P,'mono','center')
    text('80',31,845,715,W,'block')
    text('%',798,512,269,W,'block')
    circle(901,774,112,T)
    text('?',901,833,184,K,'bold','center')
    text('¿A cuánta gente',57,1073,91,W,'bold')
    text('preguntaron?',55,1183,109,W,'bold')
    text('SONDEO SIMULADO',62,1287,43,P,'mono')

def sample():
    begin(P)
    layer('Diez personas')
    text('Diez votos.',39,308,202,K,'block')
    dots(DATA[0],88,500,100,39)
    text('8 sí',60,683,96,B,'bold')
    text('2 no',1011,683,96,K,'sans','right')
    layer('Sensibilidad')
    line(57,763,1023,763,K,4)
    text('Si una persona cambia…',54,896,75,K,'bold')
    dots((7,10),88,1034,100,39)
    circle(788,1034,47,None,'#b9282b',7)
    text('Del 80 % al 70 %.',49,1255,103,K,'bold')

def compare():
    begin(P)
    layer('Otra muestra')
    dots(DATA[1],72,140,78,26)
    text('80',1010,250,116,B,'block','right')
    text('sí',1012,315,62,K,'bold','right')
    text('20',1010,710,116,K,'block','right')
    text('no',1012,776,62,K,'bold','right')
    text('Con 100 respuestas,',48,1036,92,K,'bold')
    text('un voto que cambia de opción|mueve un punto porcentual.',56,1157,69,K,gap=79)

def reminder():
    begin(K)
    text('Antes de citar',45,171,124,W,'bold')
    text('el porcentaje',46,312,125,P,'bold')
    for i,(a,b) in enumerate([('01','¿Cuántos respondieron?'),('02','¿Cómo los eligieron?'),('03','¿Qué les preguntaron?')]):
        y=563+189*i
        circle(121,y-18,65,T)
        text(a,121,y+3,54,K,'mono','center')
        text(b,218,y,65,W,'sans')
    text('Saber cuántos participaron no basta|para saber a quién representan.',54,1170,54,P,'sans',gap=72)
PAGES=[claim,sample,compare,reminder]
