"""Cultural poster, a silent brass concert staged with a drawn musician."""
from .mesa import begin,layer,box,line,path,poly,ellipse,circle,text,transform
K='#191521'
C='#fa5a33'
Y='#ffcc57'
W='#fff1d9'
V='#613860'

def horn(x,y,s):
    layer('Metal · perfil y pistones')
    def p(cmd,c):path(transform(cmd,x,y,s),c)
    p('M0 -7 L202 -7 Q350 -5 433 -104 L438 72 Q354 6 207 7 L0 7 Z',Y)
    p('M221 -2 Q373 -16 428 -66 L428 -41 Q330 -9 221 -2Z',W)
    ellipse(x+433*s,y-14*s,21*s,91*s,K,Y,7*s,angle=-2)
    path(transform('M271 5 C330 5 330 97 276 97 L113 97 C49 97 57 28 107 28 L234 28',x,y,s),None,Y,13*s)
    for i in (132,168,204):
        line(x+i*s,y-23*s,x+i*s,y+67*s,Y,21*s)
        line(x+i*s,y-21*s,x+i*s,y+56*s,K,4*s)
        line(x+(i-12)*s,y-29*s,x+(i+12)*s,y-29*s,W,6*s)

def poster():
    begin(C)
    path('M0 0 H1080 V444 L0 522Z','#b7351c')
    circle(495,589,429,'#8e394d')
    layer('Cartel tras el intérprete')
    text('SOPLO',43,384,389,W,'block')
    layer('Perfil y traje')
    path('M-10 1290 L-10 464 Q79 366 212 413 Q298 458 277 548 L317 622 L282 633 L303 661 L290 673 L306 688 L284 703 Q286 767 206 742 L171 830 L394 1021 L553 1378 L0 1378Z',K)
    path('M0 451 Q34 341 141 369 Q208 347 273 426 Q157 399 66 501Z',K)
    path('M228 494 Q290 538 277 559 L316 621 L275 624 L244 580Z',V)
    path('M179 551 Q219 533 275 547 L260 580 L210 583Z',Y)
    path('M188 554 L265 554 L249 574 L215 574Z',K)
    line(188,552,94,510,Y,7)
    ellipse(101,530,23,31,V)
    path('M43 827 L119 906 L139 1176 L-8 955Z',V)
    poly([(122,805),(203,767),(228,853),(177,990)],W)
    layer('Brazo tras el instrumento')
    path('M128 1048 Q244 915 411 1031 L547 735 L633 760 L529 1258 L254 1350 L110 1194Z',K)
    horn(297,671,1.54)
    ellipse(306,671,9,25,Y)
    path('M291 702 Q245 690 197 670 L217 697Z',V)
    layer('Mano en escorzo')
    path('M465 825 L457 694 Q437 655 477 629 L508 596 Q535 583 538 616 L537 646 L570 592 Q600 585 596 621 L577 671 L619 610 Q647 605 649 633 L604 737 Q581 817 556 830Z',K)
    path('M475 651 L510 608 L490 652 L498 753Z',V)
    path('M561 676 L580 609 L565 645Z',C)
    path('M524 743 L526 657 L535 640 L539 657Z M568 734 L582 658 L596 646Z',V)
    line(480,833,554,854,W,19)
    layer('Datos')
    text('DÚO',1019,995,124,K,'block','right')
    text('DE METALES',1019,1081,76,K,'block','right')
    text('Un diálogo|sin palabras.',1018,1196,66,K,'em','right',gap=76)

def reply():
    begin(K)
    text('¿Cómo suena',46,149,123,W,'cond')
    text('una respuesta?',44,274,119,W,'cond')
    layer('Pregunta')
    circle(153,549,116,C)
    text('A',154,614,177,K,'block','center')
    horn(288,549,1.51)
    layer('Respuesta')
    circle(923,917,116,Y)
    text('B',923,977,162,K,'block','center')
    path('M776 937 L489 937 Q213 934 121 1061 L121 777 Q227 906 501 906 L776 906Z',C)
    ellipse(122,919,35,144,K,C,9)
    path('M265 921 Q189 787 362 782 L587 782 Q688 782 679 913',None,C,21)
    for i in range(3):line(480+i*52,816,480+i*52,983,C,30)
    text('Una trompeta pregunta.',54,1171,77,Y,'book')
    text('La otra le roba el final.',55,1264,79,W,'em')

def seats():
    begin(Y)
    text('Escúchalas',42,167,136,K,'cond')
    text('por turnos.',48,302,137,K,'cond')
    layer('Público enfrentado')
    for i in range(2):
        for j in range(6):
            circle(184+j*142,430+i*532,43,K)
    box(47,528,985,318,C)
    text('A',220,787,266,K,'block','center')
    text('B',864,787,266,K,'block','center')
    path('M338 645 H732 L679 594 M739 745 H343 L397 789',None,K,17)
    text('El público, a ambos lados.',540,1111,68,K,'sans','center')
    text('SOPLO   /   CICLO FICTICIO',540,1264,51,K,'mono','center')

PAGES=[poster,reply,seats]
