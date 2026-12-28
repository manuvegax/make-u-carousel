"""Costume archive. Keep identifying evidence attached to its historic source."""
from .mesa import begin,box,layer,text,line,photo,path

B='#132f71'
W='#fff8e7'
K='#291810'

def front():
    begin(B)
    layer('Anverso')
    photo('107023',None,295,0,785)
    layer('Lomo y pregunta')
    text('DE FRENTE',211,1286,197,W,'block',angle=-90)
    text('WORTH',55,97,47,W,'sans')
    text('1895–96',55,162,45,W,'book')
    box(295,1117,785,233,B)
    text('¿Dónde acaba',336,1203,71,W,'book')
    text('este vestido?',335,1312,112,W,'em')

def back():
    begin(W)
    layer('Reverso entero')
    photo('107023_2',None,0,0,817)
    layer('Cola y referencia')
    box(818,0,262,1350,B)
    text('POR DETRÁS',916,65,155,W,'block',angle=90)
    path('M960 1077 Q826 1258 538 1248 M597 1228 L538 1248 L587 1274',None,B,6)
    box(39,51,650,160,W)
    text('La falda se alarga|en una cola central.',61,116,57,B,'bold',gap=66)

def seam():
    begin(K)
    layer('Macrofotografía')
    photo('107023_3',None,0,0,1080)
    layer('Texto en la base')
    text('Acércate.',50,951,186,W,'em')
    text('El bordado dibuja otra V|dentro del escote.',63,1103,77,W,'book',gap=93)

def sign():
    begin(W)
    layer('Cinta de cintura')
    text('La firma',48,223,216,B,'book')
    text('va por dentro.',56,388,146,B,'em')
    photo('107023_6',None,0,488,1080)
    layer('Ficha de colección')
    text('HOUSE OF WORTH',61,1117,61,K,'sans')
    line(61,1154,1015,1154,B,2)
    text('Vestido de noche   /   1895–96',61,1232,51,K,'book')
    text('The Met   ·   35.134.2a, b',61,1291,44,B,'code')

PAGES=[front,back,seam,sign]
