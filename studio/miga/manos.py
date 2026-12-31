"""Process, low-key image and an invitation to work with flour."""
from .marca import begin,layer,sign,photo,wide,italic,typeface,note,body,grain,path,line,box,C,K,Y,D

def cover():
    begin(K)
    photo('masa',[0,481,3848,4810],0,0,1080)
    wide('Antes de',53,330,205,C)
    italic('ser pan.',236,526,220,Y)
    grain(900,62,.64,Y)
    sign(60,56,C)

def pull():
    begin(C)
    photo('masa',[729,2320,1970,1800],0,0,1080)
    layer('El hilo')
    path('M919 701 Q907 847 604 892 M656 847 L604 892 L673 922',None,Y,6)
    wide('¿Ves el hilo?',54,1150,155)
    body('El reto es que no se rompa.',61,1244,54)
    sign(871,1269,K,.49)

def invite():
    begin(D)
    layer('Cartel del obrador')
    grain(63,69,.93,Y)
    typeface('Trae las|manos.',47,415,222,C,'gb',-50,gap=225)
    italic('El delantal',61,816,154,Y)
    italic('va por casa.',62,976,154,Y)
    line(61,1069,1018,1069,C,4)
    note('TALLER DE AMASADO',64,1172,56,C)
    body('Sábado a las diez.',60,1280,72,C)
    sign(837,67,C)
PAGES=[cover,pull,invite]
