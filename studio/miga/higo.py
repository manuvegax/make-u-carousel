"""Seasonal product. An overhead figure becomes an edible diagram."""
from .marca import begin,photo,layer,ellipse,circle,sign,box,poly,body,wide,grain,path,italic,note,typeface,C,K,Y,D,B

def cover():
    begin(Y)
    photo('higos',[0,27,2592,1854],0,0,1080)
    layer('Nombre de temporada')
    box(0,754,1080,596,Y)
    typeface('HIGO',40,1091,354,K,'heavy',-60)
    italic('sobre pan.',50,1283,157)
    sign(845,1223)

def detail():
    begin(K)
    note('EL PRIMER BOCADO',59,106,51,C)
    photo('higos',[621,492,1400,1400],0,187,766)
    layer('Detalle · posición del fruto')
    typeface('4',911,487,315,Y,'heavy',-45,'center')
    body('esquinas|con higo.',792,597,55,C,70)
    grain(801,833,.94,Y)
    typeface('1',34,1267,293,Y,'heavy',-40)
    body('arándano|en el centro.',271,1121,112,C,122)
    sign(844,57,C)

def toast():
    begin(C)
    layer('Despiece vertical del desayuno')
    typeface('De abajo',56,197,148,K,'gb',-40)
    italic('arriba.',310,356,168,D)
    for dy,col in [(48,K),(0,'#c06228'),(-18,'#e29d52')]:
        path(f'M76 {930+dy} L354 {801+dy} L688 {886+dy} L383 {1058+dy}Z',col,K,5)
    path('M117 919 L357 812 L647 884 L392 1020 Z','#ffdf99',K,3)
    path('M98 761 Q134 706 345 620 Q566 618 691 737 Q558 857 371 888 Q172 841 98 761Z','#fffcf6',K,5)
    for u,v in [(131,578),(331,508),(500,572),(340,648)]:
        path(f'M{u} {v} q35 -83 134 -61 q5 114 -134 61Z',D,K,5)
        ellipse(u+72,v-28,48,19,'#f37849',angle=-18)
        for i in range(5):circle(u+43+13*i,v-17-i*5,4,Y)
    circle(453,437,43,B)
    circle(438,422,10,C)
    for i,(msg,h) in enumerate([('Fruta',575),('Crema',784),('Pan',988)]):
        body(msg,757,h,69)
    note('TOSTADA DE TEMPORADA',57,1260,50)
    sign(838,1207)
PAGES=[cover,detail,toast]
