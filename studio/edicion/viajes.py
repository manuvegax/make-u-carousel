"""A continuous three-frame panorama and a fourth page locating the details."""
from .mesa import begin,layer,photo,text,box,line,path,circle
W='#fff5cd'
R='#8b2514'
K='#163829'
CROPS=[(90+1040*j,648,1040,1300) for j in range(3)]

def view(j):
    begin(K)
    layer('Canaletto · franja '+str(j+1))
    photo('438100',CROPS[j],0,0,1080)
    layer('Postal')
    if j==0:
        box(0,0,1080,285,W)
        text('VENEZIA',50,170,166,R,'book')
        text('Un viaje al siglo XVIII',54,244,60,K,'gi')
        box(0,1122,822,228,W)
        text('Busca una góndola|con tres personas.',54,1212,67,K,'bold',gap=76)
    if j==1:
        box(0,0,1080,285,W)
        text('Tres a bordo.',40,124,117,R,'book')
        text('Dos de pie.',263,238,117,K,'em')
        path('M272 1069 Q365 913 685 995 M272 1069 L281 1007 M272 1069 L338 1057',None,W,6)
    if j==2:
        box(0,0,1080,285,W)
        text('Sigue la orilla.',51,133,119,K,'em')
        text('¿Dónde terminan los arcos?',54,232,68,R,'book')
    box(0,1320,1080,30,R)

def end():
    begin(R)
    layer('Vista reunida')
    text('En el margen',48,150,134,W,'book')
    text('derecho.',48,286,144,W,'em')
    photo('438100',[90,648,3120,1300],0,398,1080)
    layer('Puntos de lectura')
    path('M421 773 C421 673 708 665 708 760 C708 845 421 847 421 773Z',None,W,5)
    circle(978,626,70,None,W,5)
    text('Gran Canal de Venecia',54,1029,87,W,'book')
    text('Canaletto  /  década de 1730',56,1136,58,W,'sans')
    line(56,1198,1017,1198,W,2)
    text('The Met    ·    detalle de la obra',57,1285,47,W,'code')

PAGES=[lambda:view(0),lambda:view(1),lambda:view(2),end]
