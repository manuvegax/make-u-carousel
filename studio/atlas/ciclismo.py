"""A fictional cycling story. The front wheel is the visual witness."""
from math import pi,cos,sin
from .base import begin, box, circle, layer, path, poly, line, text, ellipse, ray, transform

INK='#102030'
TEAL='#076977'
SUN='#ffdd58'
HOT='#fa4e35'
SKIN='#bf5531'
HI='#fa985d'
SHADE='#792938'
MIST='#a7e4ea'
PAPER='#fff6dc'

def wheel(x,y,r,rim,spokes=24):
    circle(x,y,r,None,INK,.097*r)
    circle(x,y,.91*r,None,rim,.098*r)
    circle(x,y,.854*r,None,INK,.022*r)
    for i in range(spokes):
        a=2*pi*i/spokes
        line(*ray(x,y,.086*r,a+(-1)**i),*ray(x,y,.86*r,a),
             INK,max(1.8,r*.009))
    circle(x,y,r*.115,INK)
    circle(x,y,r*.061,PAPER)
    circle(x,y,r*.029,INK)
    for i in (-1,0,1):
        a=-.63+i*.049
        line(*ray(x,y,.88*r,a),*ray(x,y,.94*r,a),INK,max(2,r*.024))

def bike(x,y,s,front):
    def pt(a,b):
        return (x+s*a,y+s*b)
    def tube(a,b,c,e,w,col=INK):
        line(*pt(a,b),*pt(c,e),col,w*s)
    wheel(*pt(258,947),211*s,TEAL)
    if front:
        wheel(*pt(816,947),211*s,front)
    for a,b,c,e,w in [(260,946,476,968,13),(260,946,392,700,13),
                      (363,614,476,968,24),(390,699,726,676,26),
                      (476,968,746,757,38),(711,620,816,947,21),
                      (702,619,787,604,15),(260,928,477,918,4),
                      (260,967,476,1016,4),(319,612,439,611,19)]:
        tube(a,b,c,e,w)
    for a,b,c,e,w in [(395,696,722,672,10),(481,964,741,754,19),
                      (725,657,759,774,8),(339,611,389,611,12)]:
        tube(a,b,c,e,w,PAPER)
    tube(550,903,660,812,19,HOT)
    circle(*pt(476,968),52*s,INK)
    circle(*pt(476,968),39*s,MIST)
    for a in range(5):
        tube(476,968,476+40*cos(a*2*pi/5),968+40*sin(a*2*pi/5),7)
    tube(476,968,535,1052,16)
    tube(507,1052,566,1052,12)
    path(transform('M775 607 Q857 623 811 680 Q798 693 763 692',x,y,s),
         None,INK,17*s)

def racer():
    layer('Pierna lejana')
    path('M324 582 Q347 519 441 574 L569 678 Q595 714 555 757 L437 888 L387 878 L464 734 Q351 693 324 582Z',SHADE)
    path('M426 804 L485 829 L436 900 L387 880Z',TEAL)
    path('M389 863 L363 903 L492 905 Q482 884 429 877Z',INK)
    layer('Cuadro y ruedas')
    bike(0,0,1,SUN)
    layer('Pierna y zapatilla · primer plano')
    path('M363 604 C379 568 490 584 602 710 Q629 746 605 819 L547 991 L491 984 Q487 879 522 797 L526 778 Q409 733 363 604 Z',SKIN)
    path('M517 673 Q614 697 607 772 L591 823 L569 783 L541 764Z',HI)
    path('M584 796 Q572 873 531 929 Q529 855 584 796Z',SHADE)
    path('M504 873 L580 896 L546 994 L491 984Z',PAPER)
    path('M501 893 L573 914 L567 928 L498 906Z',HOT)
    path('M492 955 L543 970 L580 1012 Q642 1022 630 1045 L529 1045 Q509 1006 475 1001Z',INK)
    path('M532 988 L562 1025 L612 1025 L569 1009 L547 978Z',PAPER)
    line(542,1046,627,1046,HOT,7)
    layer('Maillot · dorsal 41')
    path('M300 529 C323 464 459 410 542 392 Q611 380 666 456 L603 517 L538 511 L432 577 L518 655 L446 735 L320 638 Q278 603 300 529Z',INK)
    path('M298 533 C331 451 465 413 539 393 Q574 387 607 421 L567 501 L423 582Z',HOT)
    path('M306 514 Q324 456 396 437',None,INK,5)
    path('M310 511 L409 562 L467 531 L431 577 L298 548Z',PAPER)
    path('M385 445 Q458 404 525 397 L566 461 L416 527Z',PAPER)
    text('41',428,504,86,INK,'block',angle=-23)
    path('M320 596 Q343 628 474 672 L456 689 Q378 667 320 596Z',TEAL)
    layer('Brazo · agarre')
    path('M532 464 Q588 429 618 489 L626 639 Q698 631 761 596 Q797 589 812 623 L800 660 L775 648 L770 630 Q704 683 615 701 Q560 714 559 655Z',SKIN)
    path('M616 648 Q671 649 762 600 L772 615 Q699 665 617 673Z',HI)
    path('M548 531 L606 525 L564 595 Z',SHADE)
    path('M505 460 Q539 384 610 438 L637 535 L535 565Z',HOT)
    path('M528 536 L628 508 L634 528 L534 555Z',PAPER)
    path('M741 601 Q797 553 827 611 L802 647 L769 620 L753 634Z',INK)
    for i in range(3):
        line(793+i*10,598+i*6,785+i*11,610+i*7,PAPER,5)
    layer('Retrato · gafas y casco')
    path('M562 399 L622 361 L732 365 L734 437 L752 471 L727 476 L711 520 Q697 537 667 510 L625 457 L600 459Z',SKIN)
    path('M632 433 L664 462 L688 509 L659 492 L622 457 L594 448Z',SHADE)
    path('M720 449 L752 469 L727 477 L732 467Z',HI)
    path('M659 414 Q709 411 748 429 L727 458 L695 456Z',INK)
    path('M701 426 L739 431 L725 441Z',MIST)
    line(699,487,718,489,INK,4)
    ellipse(652,431,13,19,HI,angle=-20)
    path('M563 391 Q552 292 654 292 Q772 309 768 418 L689 396 L646 421 L608 393Z',INK)
    path('M563 377 Q567 284 655 289 Q729 290 762 382 Q700 328 596 383Z',PAPER)
    path('M583 350 Q621 254 735 348 Q644 301 583 350Z',TEAL)
    path('M650 393 Q718 366 772 423 L696 404Z',SUN)
    path('M648 444 L672 500 L697 454',None,INK,6)

def cover():
    begin(MIST)
    layer('Línea de llegada')
    poly([(0,711),(1080,336),(1080,1137),(0,1137)],'#ea7652')
    poly([(0,1020),(1080,451),(1080,1190),(0,1190)],PAPER)
    text('GANÓ',43,326,312,INK,'block')
    text('EL',828,144,123,INK,'block')
    text('41',798,338,214,INK,'block')
    for i in range(6):
        line(0,555+i*26,262-14*i,491+i*26,PAPER,7)
    ellipse(535,1165,477,16,INK)
    racer()
    layer('Meta')
    box(0,1190,1080,160,INK)
    text('La foto de la victoria.',54,1287,87,PAPER,'em')

def reveal():
    begin(INK)
    layer('Rueda ajena · detalle')
    circle(749,269,644,HOT)
    wheel(749,269,639,SUN,32)
    path('M758 752 L981 692 L1020 826 L799 883Z',PAPER,INK,6)
    text('12',845,853,142,INK,'block',angle=-15)
    layer('La segunda historia')
    text('El 41 ganó con la rueda',52,997,81,PAPER,'bold')
    text('del 12.',49,1141,155,SUN,'block')
    text('El 12 no llegó a la meta.',55,1268,77,PAPER,'em')

def exchange():
    begin(PAPER)
    layer('El pinchazo')
    text('A 3 km',55,240,240,INK,'block')
    text('de la meta',57,415,173,HOT,'block')
    text('el 41 pinchó. Su compañero|frenó y le dio su rueda.',63,533,67,INK,'sans',gap=80)
    layer('La bicicleta del 12')
    box(0,690,1080,660,MIST)
    bike(4,151,.94,None)
    circle(771,1041,201,None,PAPER,5)
    path('M664 961 L853 903 L901 1066 L712 1122Z',SUN,INK,5)
    text('12',747,1080,153,INK,'block',angle=-16)
    line(32,1251,1048,1251,INK,4)

def record():
    begin(INK)
    layer('Cronometraje')
    text('CLASIFICACIÓN',58,209,155,PAPER,'block')
    for i in range(18):
        for row in (0,1):
            if (i+row)%2==0:box(56+i*54,266+row*54,54,54,PAPER)
    for i,(n,result,c) in enumerate([('41','Primero',SUN),('12','Abandono',PAPER)]):
        y=645+i*294
        text(n,59,y,258,c,'block')
        text(result,1013,y-6,103,c,'em','right')
        line(62,y+44,1015,y+44,c,3)
    text('¿Dónde se anota la ayuda?',65,1209,79,MIST,'em')

def home():
    begin(HOT)
    layer('Después de la carrera')
    circle(535,760,380,SUN)
    text('El 12 volvió a pie.',60,157,111,INK,'block')
    text('El 41 lo esperaba.',60,268,103,INK,'em')
    poly([(0,763),(345,841),(1080,543),(1080,1350),(0,1350)],TEAL)
    poly([(0,595),(490,820),(1080,909),(1080,1350),(0,1350)],INK)
    path('M-22 907 C264 972 838 904 1044 850 Q1166 816 570 785 Q177 760 817 647 Q428 774 889 773 Q1354 780 882 947 L-10 1680Z',PAPER)
    layer('Los dos dorsales')
    for i,(x,y,n,col) in enumerate([(318,925,'41',HOT),(574,928,'12',SUN)]):
        ellipse(x,y+228,88,11,INK)
        for side in (-1,1):
            path(f'M{x+side*26} {y+72} l{side*19} 77 l{side*10} 70',None,INK,24)
            line(x+side*58,y+213,x+side*73,y+223,INK,15)
        path(transform('M-58 13 Q-43 -38 0 -38 Q66 -34 58 24 L45 92 L-45 92Z',x,y),col,INK,6)
        circle(x,y-63,37,INK)
        path(transform("M-44 -60 Q-40 -112 0 -112 Q38 -112 44 -60 L21 -42 L-19 -42Z",x,y),col,INK,5)
        for k in (-19,0,19):
            line(x+k*.7,y-95,x+k,y-71,INK,7)
        box(x-33,y+1,66,59,PAPER)
        text(n,x,y+51,57,INK,'block','center')
        line(x+(-1 if i==0 else 1)*49,y+5,x+(-1 if i==0 else 1)*76,y+95,INK,21)
    path('M359 935 Q437 862 536 932',None,PAPER,30)
    path('M359 935 Q437 862 536 932',None,INK,19)
    box(0,1245,1080,105,INK)
    text('Ficción de carretera',62,1316,46,PAPER,'mono')

PAGES=[cover,reveal,exchange,record,home]
