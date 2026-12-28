"""Fictional dialogue. An illustrated question card for a medical appointment."""
from .mesa import begin,circle,ellipse,line,layer,box,path,poly,text,transform
INK='#2c193c'
CREAM='#fff5d9'
VIOLET='#c6b2fa'
AQUA='#7be8c4'
DARK='#044e50'
SKIN='#ea8860'
SHADE='#b54b3b'
OCHRE='#ffd45b'

def portrait(x=0,y=0,k=1,relaxed=False):
    def p(shape,fill=INK,border=None,w=6):
        path(transform(shape,x,y,k),fill,border,w*k)
    def oval(u,v,r,h,tone,edge=None,w=6):
        ellipse(x+u*k,y+v*k,r*k,h*k,tone,edge,w*k)
    layer('Moño y pelo')
    oval(131,623,124,121,INK)
    oval(163,575,116,109,INK)
    oval(76,691,88,78,INK)
    p('M65 589 Q104 509 175 530 M47 624 Q102 551 162 558',None,'#724a7b')
    p('M179 538 Q156 621 224 687 L258 605Z',OCHRE)
    p('M81 802 C97 555 341 461 539 571 Q611 617 617 707 Q615 822 447 984 L225 1074 Q72 1000 81 802Z')
    p('M115 822 Q130 627 352 566 M143 841 Q160 707 253 665',None,'#724a7b')
    layer('Cuello y perfil')
    p('M235 880 L455 996 L419 1140 L478 1226 L153 1157 Q245 1097 235 880Z',SKIN,INK)
    p('M257 939 Q357 1034 456 1001 L423 1123 Q315 1093 257 939Z',SHADE)
    p('M508 598 Q608 610 602 750 L630 825 Q651 847 609 850 L581 855 Q551 1024 460 1014 Q321 993 277 888 C172 907 183 762 272 809 Q312 850 315 784 Q433 766 508 598Z',SKIN,INK,8)
    p('M239 840 Q254 825 277 867 M487 713 Q523 700 554 731',None,INK,11)
    oval(446,850,46,20,'#eb674e')
    p('M487 757 Q513 755 549 786 Q504 823 487 757Z',CREAM)
    oval(526,777,12,18,INK)
    p('M477 750 Q532 763 549 786',None,INK,9)
    p('M520 881 Q542 917 565 893' if relaxed else 'M534 899 Q548 885 563 896',None,INK,9)
    layer('Gafas y pendiente')
    p('M280 798 L465 742 M569 770 Q593 749 607 789',None,DARK,12)
    oval(516,779,65,67,None,DARK,13)
    p('M615 714 Q671 751 631 806',None,DARK,12)
    oval(265,911,22,35,OCHRE,INK)
    layer('Chaqueta')
    p('M-104 1390 Q-43 1119 189 1091 L379 1192 L419 1110 Q570 1139 649 1412Z',DARK,INK,9)
    p('M158 1095 L210 1062 L375 1195 L191 1163Z M375 1195 L417 1083 L467 1128 L450 1195Z',AQUA,INK,8)
    p('M379 1197 L457 1375 M9 1245 Q62 1191 107 1194',None,AQUA,6)
    oval(451,1266,13,13,OCHRE)

def card():
    layer('Libreta y palma')
    path('M698 1289 L855 1078 L961 1022 Q1002 1047 975 1112 L908 1250 L935 1380 L661 1380Z',SKIN,INK,8)
    path('M665 1037 L953 955 L1034 1250 L750 1330Z',CREAM,INK,8)
    for i in range(6):
        line(725+35*i,1045-10*i,711+35*i,1005-10*i,INK,10)
    for i in range(3):
        line(735+12*i,1100+44*i,924+12*i,1046+44*i,VIOLET,7)
    layer('Dedos que sujetan el canto')
    path('M926 1372 Q898 1302 938 1268 Q888 1280 888 1245 Q885 1223 920 1212 Q850 1215 861 1170 Q864 1156 897 1145 Q845 1148 851 1110 Q856 1083 920 1076 L1007 1061 Q1075 1061 1070 1124 L1099 1365Z',SKIN,INK,8)
    for u,v in [(897,1145),(920,1212),(938,1268)]:
        line(u,v,u+82,v-19,INK,7)
    for u,v in [(889,1112),(900,1174),(924,1241)]:
        ellipse(u,v,19,11,'#feaf8b',angle=-12)

def cover():
    begin(VIOLET)
    portrait()
    card()
    layer('Voz de la paciente')
    path('M92 57 L971 57 Q1025 57 1025 132 L1025 375 Q1025 449 937 449 L811 449 Q858 591 705 759 Q776 621 690 449 L146 449 Q54 449 54 366 L54 138 Q54 57 92 57Z',CREAM,INK,8)
    text('En la consulta…',118,173,70,DARK,'marker')
    text('¿qué iba a|preguntar?',111,286,121,INK,'gb',gap=106)
    text('?',881,830,199,INK,'note','center')

def questions():
    begin(DARK)
    layer('Hoja pautada')
    text('Antes de la consulta',48,127,89,CREAM,'marker')
    box(73,248,942,940,INK)
    box(55,221,942,938,CREAM)
    for x in range(135,975,90):
        circle(x,259,14,INK)
        line(x,192,x,257,AQUA,17)
    for y in (470,597,811,938):
        line(95,y,965,y,VIOLET,4)
    line(184,325,184,1112,SKIN,4)
    for i,y in enumerate((407,747)):
        circle(129,y,40,OCHRE)
        text(str(i+1),129,y+24,68,INK,'marker','center')
    text('¿Para qué sirve|esta prueba?',214,440,80,INK,'hand',gap=126)
    text('¿Cuándo tendré|los resultados?',214,779,79,INK,'hand',gap=126)
    path('M235 945 Q446 912 850 949',None,SHADE,6)
    text('Anota lo que quieres saber.',110,1076,60,DARK,'marker')
    text('Lleva la lista y tenla a mano.',540,1291,58,CREAM,'sans','center')

def reply():
    begin(AQUA)
    portrait(0,245,.82,True)
    layer('Pedir otro ejemplo')
    text('¿Y si aún|tengo dudas?',57,161,142,INK,'gb',gap=148)
    path('M610 398 L990 398 Q1034 398 1034 462 L1034 1055 Q1034 1113 964 1113 L649 1113 Q612 1113 612 1056 L612 995 L484 1035 L612 904 L552 493 Q542 398 610 398Z',CREAM,INK,7)
    text('¿Podría|darme un|ejemplo?',812,644,78,INK,'marker','center',133)
    box(0,1187,1080,163,INK)
    text('Hablar con el médico',60,1266,57,CREAM,'marker')
    text('Guía de MedlinePlus',61,1321,41,AQUA,'sans')
PAGES=[cover,questions,reply]
