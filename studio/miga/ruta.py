"""A neighbourhood landmark and an invented route. No real address."""
from .marca import (begin,layer,box,circle,ellipse,line,poly,path,grain,note,sign,body,
                    typeface,wide,italic,C,Y,K,D,R)

def cover():
    begin(D)
    layer('Fachada · ladrillo y zócalo')
    for y in range(265,1200,113):
        line(0,y,1080,y,'#b22c37',3)
        for x in range((y//113%2)*114,1090,228):
            line(x,y,x,y+113,'#b22c37',3)
    box(0,1147,1080,203,K)
    layer('Umbral')
    path('M526 1202 L526 556 C526 263 1037 258 1037 556 V1202Z',K)
    path('M555 1198 L555 557 C555 288 1004 288 1004 557 V1198Z',Y)
    path('M611 944 L611 562 C611 350 949 350 949 562 V944Z',K)
    path('M634 895 L634 588 Q641 485 699 474 L699 824Z','#832336')
    path('M853 447 L912 511 Q930 547 926 584 L926 861 L853 912Z','#651934')
    grain(681,618,1.18,Y)
    box(551,700,68,119,K)
    circle(586,729,16,C)
    circle(586,787,16,C)
    box(562,711,45,91,D)
    box(611,985,335,145,K)
    box(627,1000,303,114,Y)
    layer('Toldo')
    for i in range(9):
        c=C if i%2==0 else R
        box(i*120,0,120,183,c)
        path(f'M{i*120} 182 v29 a60 60 0 0 0 120 0 v-29Z',c)
    layer('Rótulo de calle')
    typeface('Busca|la puerta',43,604,107,C,'gb',-52,gap=119)
    italic('amarilla.',40,868,117,Y)
    sign(690,1031,K,.56)

def direction():
    begin(C)
    layer('Plano de barrio')
    box(0,0,1080,296,K)
    body('En la fuente, a la derecha.',55,174,74,C)
    for x,y,w,h in ((0,390,314,322),(0,776,314,310),(474,390,606,260),
                     (474,912,606,188),(0,1189,314,220),(474,1178,606,225)):
        box(x,y,w,h,'#ecc79b')
    layer('Fuente y camino')
    circle(390,787,129,D)
    circle(390,787,106,C)
    circle(390,787,83,K)
    circle(390,787,62,C)
    circle(390,787,22,K)
    path('M392 1307 L392 932 Q392 860 529 792 L875 792 M814 742 L880 792 L814 846',None,D,24)
    poly([(981,700),(1043,766),(1043,880),(914,880),(914,764)],K)
    box(948,823,62,57,Y)
    typeface('PAN',978,803,43,Y,'heavy',-20,'center')
    body('Plaza',64,629,70)
    note('CALLE DEL SOL',536,582,49)
    typeface('Vienes|de aquí.',38,1009,63,K,'gb',-25,gap=68)
    note('PLANO FICTICIO',523,1296,44)
    sign(752,994,K,.67)

def tag():
    begin(Y)
    layer('Primer plano del cristal')
    path('M67 1390 L67 567 C67 -36 1013 -36 1013 567 V1390Z',K)
    grain(387,308,1.78,Y)
    line(237,713,505,469,C,6)
    line(843,713,575,469,C,6)
    layer('Cartel colgante')
    poly([(109,668),(958,589),(994,996),(145,1077)],C)
    typeface('ABIERTO',159,948,226,D,'block',-10,angle=-5)
    note('SÁBADOS DESDE LAS 8',540,1179,50,C,'center')
    sign(452,1240,Y)
PAGES=[cover,direction,tag]
