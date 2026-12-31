"""Half a loaf. Letterforms are drawn in two optical rows and divided by a cut."""
from .marca import begin,layer,box,sign,photo,grain,note,body,typeface,wide,italic,line,C,Y,K,D,path,ellipse,circle
from ..edicion.mesa import clip

def letters(tone):
    for d in [
        'M53 612 L68 182 L219 182 L327 390 L424 182 L574 182 L591 612 L448 612 L439 401 L357 577 L294 577 L207 407 L204 612Z',
        'M621 182 L1022 182 L1022 296 L768 296 L768 342 L982 342 L982 442 L768 442 L768 499 L1023 499 L1023 612 L621 612Z',
        'M54 640 L246 640 C528 640 510 1094 246 1094 L54 1094Z M205 760 L205 971 C325 971 327 761 205 760Z',
        'M471 663 L614 663 L614 1094 L471 1094Z',
        'M630 1094 L745 640 L917 640 L1031 1094 L880 1094 L864 1009 L783 1009 L768 1094Z M795 900 L850 900 L824 760Z']:
        path(d,tone)

def cover():
    begin(D)
    layer('MEDIA · tinta marfil')
    letters(C)
    layer('MEDIA · tinta limón')
    letters(Y)
    path('M0 0 H1080 V425 L0 859Z',K)
    clip()
    layer('Cuchilla tipográfica')
    path('M0 837 L1080 403 L1080 448 L0 883Z',D)
    note('¿UNA ENTERA?',58,106,56,C)
    italic('Con media basta.',51,1273,119,C)
    sign(841,53,C)

def crumb():
    begin(Y)
    layer('Canto expuesto')
    photo('miga',[1552,712,2160,1920],0,0,1080)
    layer('Etiqueta de mostrador')
    box(0,909,1080,441,Y)
    wide('Media hogaza.',53,1092,136)
    body('Te la cortamos al pedirla.',59,1192,67)
    grain(62,1253,.65,K)
    sign(836,1244)

def split():
    begin(C)
    typeface('¿Cómo te la llevas?',51,209,96,K,'heavy',-44)
    line(57,304,1020,304,K,5)
    layer('Corte y rebanadas')
    for i,x in enumerate((115,614)):
        path(f'M{x} 435 c479 0 479 563 0 563Z','#b85829',K,9)
        path(f'M{x+7} 465 c410 0 410 499 0 499Z',Y,K,6)
        for dx,dy in [(104,211),(65,143),(231,313),(156,391),(93,467),(269,244),(78,345),(203,163)]:
            ellipse(x+dx,435+dy,14,9,'#cc803e',angle=-12)
        if i:
            for dx in (94,176,258):
                line(x+dx,378,x+dx,1040,C,16)
    body('De una pieza',80,1115,60)
    body('En rebanadas',580,1115,60)
    note('EL MISMO MEDIO PAN',62,1275,50)
    sign(838,1228)
PAGES=[cover,crumb,split]
