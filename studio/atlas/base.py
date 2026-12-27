"""Small vocabulary of native editable primitives. Geometry uses page coordinates."""
import re
from math import cos, sin, pi
from .. import design as d
from ..editorial import begin, path, circle, layer, box, op, paint

FACES = {
    'sans': ('Arial', 'Regular'), 'bold': ('Arial', 'Bold'),
    'heavy': ('Arial Black', 'Regular'), 'block': ('Impact', 'Regular'),
    'book': ('Times New Roman', 'Regular'), 'em': ('Times New Roman','Italic'),
    'mono': ('Courier New','Bold'), 'g': ('Georgia','Regular'),
    'gi': ('Georgia','Italic'), 'gb': ('Georgia','Bold'),
    'hand': ('Segoe Print','Regular'), 'code': ('Consolas','Regular'),
}

def text(s,x,y,size,c,face='sans',align='left',gap=None,angle=0):
    family,weight=FACES[face]
    for i,line in enumerate(s.split('|')):
        op("text.create",text=line,x=x,y=y+(gap or size*1.10)*i,
           font=family,style=weight,size=size,color=c,justify=align,rotation=angle)
        op("select.none")

def ellipse(x,y,rx,ry,c,stroke=None,width=1,angle=0):
    op("shape.ellipse",x=x-rx,y=y-ry,width=2*rx,height=2*ry,rotation=angle)
    paint(c,stroke,width)

def points(coords,closed=True):
    return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in coords)+(' Z' if closed else '')

def poly(coords,c,stroke=None,width=1):
    path(points(coords),c,stroke,width)

def line(x,y,u,v,c,width=2):
    path(f'M{x} {y} L{u} {v}',None,c,width)

def ray(cx,cy,r,a):
    return cx+r*cos(a),cy+r*sin(a)

def burst(x,y,r,n,c,inner=.68,angle=0):
    poly([ray(x,y,r*(inner if i%2 else 1),angle+pi*i/n) for i in range(n*2)],c)

def transform(cmd,x=0,y=0,s=1,sy=None):
    """Transform absolute coordinate pairs only, deliberately omit arcs and H / V."""
    if re.search('[^MLQCZ0-9 .,-]',cmd):
        raise ValueError(cmd)
    def shift(m):
        u,v=map(float,m.groups())
        return f'{u*s+x:.2f} {v*(sy if sy is not None else s)+y:.2f}'
    return re.sub(r'(-?[\d.]+)[ ,]+(-?[\d.]+)',shift,cmd)

def render(series,pages,chosen=()):
    for i,page in enumerate(pages,1):
        if not chosen or i in chosen:
            page()
            d.render(series,i)
