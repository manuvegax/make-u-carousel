"""Fictional jewellery concept. Original display capitals and a split metal hoop."""
from .base import op,begin,layer,box,text,ellipse,path,circle,poly,transform,line

PLUM='#300e2a'
BLOSSOM='#ffe4dc'
FOAM='#bcd8cc'
GOLD=['#704120','#ffd988','#fff9da','#c99144','#6e3812','#e0ac53',
      '#ffedaf','#fff9ec','#d39647','#824621','#ffe599','#84411d']

def shade(colors,**style):
    op('paint.setFill',gradient=dict(stops=[
        dict(offset=i/(len(colors)-1),color=c) for i,c in enumerate(colors)],**style))
    op('paint.setStroke',none=True)
    op('select.none')

def aura(a,b,x,y):
    op('shape.rectangle',x=0,y=0,width=1080,height=1350)
    shade([a,b],kind='radial',start=[x,y],end=[x+1050,y])

def gleam(x,y,s):
    path(transform('M0 -53 Q2 -3 31 0 Q2 4 0 53 Q-3 3 -31 0 Q-2 -3 0 -53Z',x,y,s),'#fffbe8')

def pearl(x,y,r):
    op('shape.ellipse',x=x-r,y=y-r,width=2*r,height=2*r)
    shade(['#fffef8','#fffaed','#eadaca','#fce5d5','#dac9cb','#b79b9e','#927a82','#73656d','#c6bcac'],
          kind='radial',start=[x,y],end=[x+r,y],focal=[x-.42*r,y-.5*r])
    ellipse(x-.38*r,y-.51*r,.21*r,.097*r,'#fffcf4',angle=-38)
    circle(x-.02*r,y-.67*r,.047*r,'#fffefc')

def hoop(x,y,r,half):
    # Each half has its own highlight. One can pass behind lettering or an ear.
    sy=-1 if half=='top' else 1
    s=('M-100 0 C-100 55 -55 100 0 100 C55 100 100 55 100 0 '
       'L90 0 C90 50 50 90 0 90 C-50 90 -90 50 -90 0Z')
    op('path.create',d=transform(s,x,y,r/100,sy*r/100))
    shade(GOLD if sy==1 else list(reversed(GOLD)),kind='linear',angle=15*sy)
    path(transform('M-99 0 C-99 55 -55 99 0 99 C55 99 99 55 99 0',
                   x,y,r/100,sy*r/100),None,'#ffe7a8',max(1,r*.006))

def clasp(x,y,r):
    # Hinge at the join of the two halves, left of the visible arc.
    u=r/100
    op('shape.rectangle',x=x-r-2*u,y=y-6*u,width=14*u,height=12*u)
    shade(GOLD,kind='linear',angle=0)
    for i in (-6,6):
        line(x-r-2*u,y+i*u,x-r+12*u,y+i*u,'#6b341d',max(1,r*.006))

def pendant(x,y,r):
    u=r/100
    ellipse(x,y+4*u,12*u,22*u,None,'#854817',5*u)
    ellipse(x+u,y+4*u,11*u,22*u,None,'#f9ce7a',3*u)
    op('shape.ellipse',x=x-16*u,y=y+19*u,width=32*u,height=11*u)
    shade(GOLD,kind='linear',angle=0)
    pearl(x,y+60*u,r*.38)

def lettering():
    # Hand-drawn hairline / slab contrast, not a substituted font.
    glyphs=[
        'M168 347 C314 347 313 759 167 759 C14 759 13 347 168 347Z '
        'M166 356 C79 356 81 750 166 750 C254 750 254 356 166 356Z',
        'M284 354 L391 354 C516 354 551 512 412 545 C522 560 452 754 545 737 '
        'L546 744 C389 806 473 555 388 555 L357 555 L357 743 L394 743 L394 751 '
        'L284 751 L284 743 L307 743 L307 362 L284 362 Z '
        'M357 362 L357 546 L383 546 C459 546 454 362 382 362 Z',
        'M532 354 L642 354 C770 354 784 510 659 540 C816 561 789 751 647 751 '
        'L532 751 L532 743 L558 743 L558 362 L532 362 Z '
        'M608 362 L608 536 L630 536 C708 536 706 362 633 362 Z '
        'M608 545 L608 743 L639 743 C721 743 726 545 639 545 Z',
        'M786 354 L993 354 L1003 451 L995 451 Q983 362 926 362 L858 362 '
        'L858 540 L887 540 Q926 540 926 475 L934 475 L934 620 L926 620 '
        'Q926 549 887 549 L858 549 L858 743 L923 743 Q991 743 1005 640 '
        'L1014 640 L1000 751 L786 751 L786 743 L808 743 L808 362 L786 362Z']
    for glyph in glyphs:
        path(glyph,BLOSSOM)

def cover():
    begin(PLUM)
    aura('#883a48',PLUM,215,917)
    layer('Arco posterior')
    hoop(552,568,378,'top')
    layer('ORBE · rotulación en curvas')
    lettering()
    layer('Arco anterior')
    hoop(552,568,378,'bottom')
    clasp(552,568,378)
    gleam(833,793,.94)
    layer('Nácar')
    pendant(552,916,330)
    layer('Línea editorial')
    text('O R B E     /     J O Y E R Í A',540,106,37,BLOSSOM,'sans','center')
    text('¿Un aro',52,1193,85,BLOSSOM,'em')
    text('o dos?',1017,1193,85,BLOSSOM,'em','right')

def pair():
    begin(FOAM)
    aura('#fff4dc',FOAM,655,477)
    text('Un mismo aro.',540,193,139,PLUM,'book','center')
    text('Abre el cierre y retira la perla.',540,294,66,PLUM,'em','center')
    layer('Dos usos · escala común')
    for i,x in enumerate((296,784)):
        hoop(x,635,209,'top')
        hoop(x,635,209,'bottom')
        clasp(x,635,209)
        gleam(x-167,534,.7)
        if i:
            pendant(x,828,194)
    text('Solo',296,1143,75,PLUM,'em','center')
    text('Con perla',784,1143,75,PLUM,'em','center')
    line(65,1207,1015,1207,PLUM,2)
    text('DOS FORMAS DE LLEVARLO',540,1282,42,PLUM,'sans','center')

def detail():
    begin(PLUM)
    aura('#71303a',PLUM,726,306)
    layer('Anilla · corte ampliado')
    hoop(212,-79,541,'bottom')
    pendant(212,423,476)
    gleam(625,237,1.5)
    layer('Lectura de detalle')
    path('M249 408 L395 521 L932 521',None,BLOSSOM,3)
    circle(249,408,8,BLOSSOM)
    text('La anilla',484,660,117,BLOSSOM,'em')
    text('pasa por el aro.|Al abrir el cierre,|puedes retirar|el colgante.',484,768,65,BLOSSOM,'book',gap=79)
    text('ORBE',49,1259,147,BLOSSOM,'book')
    text('ESTUDIO DE DISEÑO',1018,1254,39,BLOSSOM,'sans','right')

def profile():
    begin(FOAM)
    layer('Perfil · cuello y sombra')
    skin='#ba664e'
    copper='#dc8560'
    wine='#7c3937'
    hair='#230f26'
    path('M194 -5 L829 -5 Q901 124 890 295 Q883 363 977 456 Q1000 482 917 499 L903 553 L920 568 L885 591 L901 608 L878 632 Q862 655 878 708 Q874 769 680 745 L598 1101 Q800 1192 982 1351 L0 1351 L0 779 Z',copper)
    path('M376 472 Q480 668 680 745 L606 1071 L147 1224 L180 590Z',skin)
    path('M427 570 Q539 702 680 745 L661 828 Q543 795 427 570Z',wine)
    layer('Pelo recogido')
    path('M0 1144 Q323 982 384 661 L458 367 Q653 250 620 33 Q775 41 877 0 L881 -5 L-4 -5 Z',hair)
    for i in range(7):
        path(f'M{612-i*48} -30 Q{556-i*39} 216 {64-i*52} 331',None,'#69344a',4)
    path('M582 33 Q589 230 461 293 Q520 205 582 33Z',wine)
    layer('Expresión')
    path('M690 232 Q758 163 864 202 L866 215 Q767 203 690 232Z',hair)
    path('M699 312 Q791 379 886 302 Q821 381 699 312Z',hair)
    path('M801 337 Q867 326 904 285 Q887 332 801 337Z',hair)
    path('M707 305 Q794 254 868 277 Q791 284 707 305Z',wine)
    path('M869 336 Q863 389 952 464 Q904 468 875 452Z','#f3ab78')
    path('M842 483 Q863 462 907 488 Q878 482 862 495Z',wine)
    path('M794 570 Q848 537 875 553 L903 553 L920 568 Q884 597 794 570Z',PLUM)
    path('M794 570 Q866 599 890 585 L902 608 Q848 626 794 570Z',wine)
    line(850,601,872,604,BLOSSOM,4)
    layer('Lóbulo')
    path('M473 364 Q358 207 310 342 Q287 398 365 490 Q394 572 464 526 L481 494Z',copper)
    path('M345 358 Q389 303 434 415 Q396 390 396 436 L415 463 Q374 440 345 358Z',wine)
    layer('Aro visto de perfil')
    hoop(406,706,197,'top')
    path('M353 466 Q373 498 426 508 Q440 566 393 548 Q359 536 353 466Z',copper)
    circle(417,516,14,'#f7d693')
    hoop(406,706,197,'bottom')
    clasp(406,706,197)
    pendant(406,887,181)
    gleam(583,638,.7)
    layer('Escote')
    path('M0 1201 Q456 1171 625 1055 L1080 1270 L1080 1350 L0 1350Z',hair)
    text('Hoy, con perla.',47,1284,102,BLOSSOM,'em')

PAGES=[cover,pair,detail,profile]
