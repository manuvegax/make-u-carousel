"""In-store clock poster, second reading by the two hands, and an inventory label."""
from math import cos,sin,pi
from .marca import begin,layer,line,sign,grain,body,wide,italic,typeface,note,box,ellipse,circle,path,C,K,Y,D

def cover():
    begin(C)
    layer('Ocho · dos aros a diferentes alturas')
    for cy,rx,ry in [(340,340,295),(879,398,377)]:
        ellipse(541,cy,rx,ry,K)
        ellipse(541,cy,rx-161,ry-152,Y)
    layer('Faja de horno')
    path('M-40 605 L1101 447 L1101 648 L-40 806Z',D)
    typeface('Recién salido.',74,749,141,C,'gb',-40,angle=-8)
    grain(873,1230,.82,D)
    note('¿A QUÉ HORA?',53,1304,49)
    sign(52,45,K,.47)

def clock(cx,cy,h,bg,fg):
    circle(cx,cy,208,bg)
    for i in range(12):
        a=i*pi/6
        line(cx+167*cos(a),cy+167*sin(a),cx+187*cos(a),cy+187*sin(a),fg,8)
    line(cx,cy,cx,cy-139,fg,17)
    a=pi*h/6-pi/2
    line(cx,cy,cx+103*cos(a),cy+103*sin(a),fg,29)
    circle(cx,cy,20,D)

def second():
    begin(K)
    note('EL SÁBADO HAY',541,135,65,C,'center')
    typeface('DOS TURNOS',538,389,199,Y,'block',-5,'center')
    layer('Relojes · mañana y tarde')
    clock(274,711,8,Y,K)
    clock(806,711,4,C,K)
    typeface('08:00',275,1095,117,C,'heavy',-48,'center')
    typeface('16:00',803,1095,117,C,'heavy',-48,'center')
    note('PAN DEL DÍA',59,1267,54,Y)
    sign(833,1218,C)

def order():
    begin(Y)
    typeface('Si vienes|a las diez,',43,239,183,K,'gb',-55,gap=190)
    italic('te lo guardo.',48,638,154,D)
    layer('Ticket troquelado')
    box(54,757,972,423,C)
    for x in (54,1026):circle(x,964,45,Y)
    note('RESERVA DE MOSTRADOR',123,871,56)
    line(119,927,952,927,K,3)
    body('Tu nombre y la hora|de recogida.',116,1023,69,K,78)
    grain(887,1239,.69,K)
    sign(62,1246)

PAGES=[cover,second,order]
