"""MIGA. Common native ink, grain marks and custom wordmark."""
from pathlib import Path
from ..atlas.base import begin,box,circle,layer,ellipse,line,path,poly,op,transform,FACES
from ..edicion.mesa import clip,gloss

C='#fff1cf'
K='#411027'
Y='#ffda42'
R='#da4124'
B='#1f293a'
D='#952135'
show_signature=True
GRAINS='M0 66 Q-5 22 64 0 Q61 48 0 66Z'
SIZES={'masa':(3850,5767),'miga':(4032,3024),'higos':(2592,1936)}

def typeface(value,x,y,sz,color=K,role='heavy',tracking=-30,align='left',gap=None,angle=0):
    font,style=FACES[role]
    for i,phrase in enumerate(value.split('|')):
        op("text.create",x=x,y=y+i*(gap or sz*1.1),size=sz,color=color,
           font=font,style=style,justify=align,text=phrase,rotation=angle)
        if tracking:
            op('text.setStyle',tracking=tracking)
        op('select.none')

def grain(x,y,s,c):
    for i in range(3):
        path(transform(GRAINS,x+s*i*56,y,s),c)

def sign(x,y,c=K,s=.60):
    """Draw on the last layer only, allowing a proof with no signature."""
    if not show_signature:
        return
    layer('Firma · MIGA')
    for cmd in [
        'M0 84 L4 7 L32 7 L46 41 L60 7 L87 7 L91 84 L66 84 L65 46 L51 79 L40 79 L26 46 L24 84Z',
        'M99 7 L127 7 L127 84 L99 84Z',
        'M216 26 L192 35 C184 19 160 25 160 45 C160 63 174 70 191 61 L191 55 L177 55 L177 40 L217 40 L217 72 C193 95 134 92 134 46 C134 -4 198 -8 216 26Z',
        'M219 84 L244 7 L279 7 L305 84 L277 84 L274 69 L248 69 L245 84Z M254 52 L269 52 L261 24Z']:
        path(transform(cmd,x,y,s),c)

def photo(src,crop,x,y,w):
    iw,ih=SIZES[src]
    l,t,cw,ch=crop
    if min(l,t)<0 or min(cw,ch,w)<=0 or l+cw>iw or t+ch>ih:
        raise ValueError((src,crop))
    layer('Original incrustado · '+src)
    file=Path(__file__).resolve().parent/'fotos'/(src+'.jpg')
    op('file.place',path=str(file),link=False)
    k=w/cw
    op('object.setBounds',reference=0,x=x-l*k,y=y-t*k,width=iw*k,height=ih*k)
    op('select.none')
    box(x,y,w,ch*k,C)
    clip()
    layer('Tipos fuera de la máscara')

def note(s,x,y,sz,c=K,a='left'):
    typeface(s,x,y,sz,c,'mono',0,a)

def wide(s,x,y,sz,c=K):
    typeface(s,x,y,sz,c,'gb',-45)

def body(s,x,y,sz,c=K,gap=None):
    typeface(s,x,y,sz,c,'bold',-15,gap=gap)

def italic(s,x,y,sz,c=K):
    typeface(s,x,y,sz,c,'gi',-40)
