"""Common native primitives. Crop coordinates refer to unmodified Met originals."""
from pathlib import Path
from ..atlas.base import (begin,box,circle,ellipse,layer,line,path,poly,op,text,points,
                          burst,transform,ray,FACES)

FACES.update({'cond':('Arial','Bold Italic'), 'flourish':('Georgia','Bold Italic'),
              'light':('Segoe UI','Light'),'tech':('Bahnschrift','Regular'),
              'serif':('Cambria','Regular'),'note':('Segoe Print','Bold'),
              'wide':('Verdana','Bold'),'marker':('Trebuchet MS','Bold')})
SIZES={'107023':(1935,3328),'107023_2':(2063,3405),'107023_3':(3295,2304),
       '107023_6':(3456,1566),'436636':(2902,3800),'438100':(3412,2084),
       '764756':(2008,3037),'285421':(2779,3907)}

def photo(key,crop,x,y,w,oval=False):
    size=SIZES[key]
    left,top,cw,ch=crop or (0,0,*size)
    if min(left,top)<0 or min(cw,ch,w)<=0 or left+cw>size[0] or top+ch>size[1]:
        raise ValueError((key,crop))
    src=Path(__file__).resolve().parent/'archivo'/f'met{key}.jpg'
    if crop:
        layer('Encuadre · '+key)
    op('file.place',path=str(src),link=False)
    ratio=w/cw
    op('object.setBounds',reference=0,x=x-left*ratio,y=y-top*ratio,
       width=size[0]*ratio,height=size[1]*ratio)
    op('select.none')
    if crop:
        if oval:
            ellipse(x+w/2,y+ratio*ch/2,w/2,ratio*ch/2,'#ffffff')
        else:
            box(x,y,w,ratio*ch,'#ffffff')
        clip()
        layer('Sobreimpresión')

def grad(stops,mode='linear',angle=0,**kwargs):
    material=[dict(offset=i/(len(stops)-1),color=c) for i,c in enumerate(stops)]
    op('paint.setFill',gradient=dict(kind=mode,angle=angle,stops=material,**kwargs))
    op('paint.setStroke',none=True)
    op('select.none')

def gloss(cmd,colors,angle=0):
    op('path.create',d=cmd)
    grad(colors,angle=angle)

def clip():
    op('select.none')
    op('layer.clippingMask.toggle')
