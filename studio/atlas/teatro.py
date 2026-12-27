"""Voice training. Draw the two-letter title as original paths, then act it out."""
from .base import begin, box, layer, path, line, text, transform

K='#200c3e'
A='#e3fe42'
O='#ff522e'
P='#ffcedb'
W='#fff3e4'
# The N reaches over the O. Both counterforms survive the offset impression.
N='M55 736 L55 100 L209 100 L377 442 L377 100 L530 100 L530 736 L393 736 L210 367 L210 736 Z'
ROUND=('M493 420 C493 186 602 82 759 82 C948 82 1011 222 1011 411 '
       'C1011 642 912 752 747 752 C576 752 493 629 493 420 Z '
       'M677 438 C677 562 690 614 751 614 C815 614 828 553 828 407 '
       'C828 272 811 219 752 219 C694 219 677 291 677 438 Z')
COMMA='M135 97 C135 155 106 205 26 238 L6 206 Q65 168 66 144 C14 142 -9 110 2 64 C14 7 79 -3 113 30 Q135 51 135 97 Z'

def voice():
    begin(A)
    layer('Rótulo NO · profundidad')
    for i,c in [(42,K),(32,A),(24,K),(15,A)]:
        for glyph in (ROUND,N):
            path(transform(glyph,i,118+i),c,K,7)
    layer('Rótulo NO · cara')
    path(transform(ROUND,0,118),K)
    path(transform(N,0,118),K,A,8)
    layer('La coma invade la O')
    path(transform(COMMA,755,627,1.76),O,K,6)
    layer('Apertura')
    text('TALLER DE VOZ',55,94,45,K,'mono')
    text('ENSAYO   01',1012,94,45,K,'mono','right')
    line(57,127,1017,127,K,5)
    text('¿Se queda',49,1090,155,K,'em')
    text('o se va?',53,1263,181,K,'em')

def reversal():
    begin(K)
    layer('Lectura continua')
    text('SE QUEDA',64,111,44,A,'mono')
    text('No quiero',58,324,182,W,'book')
    text('irme.',58,536,227,W,'em')
    path('M68 607 C408 665 660 543 1007 612',None,A,10)
    layer('Pausa')
    box(0,673,1080,677,P)
    text('SE VA',64,781,44,K,'mono')
    text('No',56,1008,191,K,'book')
    text('quiero',387,1008,191,K,'book')
    path(transform(COMMA,299,950,.50),O)
    text('irme.',58,1233,227,K,'em')
    path('M350 1080 Q517 1078 744 1112',None,O,5)
    text('una coma',775,1194,44,K,'mono','center',angle=-6)

def script():
    begin(W)
    layer('Acotaciones')
    text('Dirección de escena',60,141,103,K,'em')
    for j,(q,a,note) in enumerate([
        ('¿Te vas?','No quiero irme.','Contesta de un tirón.'),
        ('¿Te quedas?','No, quiero irme.','Responde primero «no».|Espera un pulso. Sigue.')]):
        y=262+510*j
        line(63,y,1009,y,K,4)
        text(f'TOMA 0{j+1}',66,y+72,43,K,'mono')
        text(q,65,y+195,109,K,'book')
        text(a,65,y+306,96,K,'bold')
        text(note,69,y+392,56,K,'mono',gap=59)
    path('M62 1104 C153 1125 200 1104 223 1098 L221 1109 Q154 1128 62 1115Z',O)

def encore():
    begin(P)
    layer('Puntuación monumental')
    path(transform(COMMA,385,-145,4.6),O)
    layer('Voz del lector')
    text('TU TURNO',61,99,48,K,'mono')
    text('No quiero',48,401,207,K,'book')
    text('verte.',45,682,298,K,'em')
    layer('Petición')
    text('Dilo dos veces.',59,1068,108,K,'bold')
    text('Primero rompe una relación.|Después pide una cita.',64,1175,67,K,'book',gap=76)

PAGES=[voice,reversal,script,encore]
