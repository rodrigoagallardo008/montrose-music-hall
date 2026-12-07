"""Recover the studio's vector screen marks and draw a compact rule notation."""
import ctypes as c
from pathlib import Path
import xml.etree.ElementTree as ET

import pypdfium2 as pdf
import pypdfium2.raw as raw

BASE = Path(__file__).resolve().parent
OUT = BASE / 'drawings'
SOURCE = BASE / 'source' / 'screen-concept.pdf'
INK, BRICK, MUTED = '#302e2b', '#984b37', '#c5bfb7'


def element(parent, tag, **attrs):
    return ET.SubElement(parent, tag, {k.replace('_', '-'):str(v) for k,v in attrs.items()})


def line(g, x1, y1, x2, y2, color=INK, width=1.5):
    element(g,'path',d=f'M{x1} {y1}L{x2} {y2}',fill='none',stroke=color,stroke_width=width)


def arrow(g):
    line(g,215,129,263,129,INK,2)
    element(g,'path',d='M255 123l8 6-8 6',fill='none',stroke=INK,stroke_width=2)


def plate(title):
    root=ET.Element('svg',xmlns='http://www.w3.org/2000/svg',width='504',height='258',viewBox='0 0 504 258')
    ET.SubElement(root,'title').text=title
    return root


def save(root, name):
    ET.indent(root)
    ET.ElementTree(root).write(OUT / (name+'.svg'),encoding='utf-8',xml_declaration=True)


def shape_points(obj):
    matrix = obj.get_matrix()
    parts = []
    for i in range(raw.FPDFPath_CountSegments(obj.raw)):
        seg=raw.FPDFPath_GetPathSegment(obj.raw,i)
        x,y=c.c_float(),c.c_float()
        raw.FPDFPathSegment_GetPoint(seg,c.byref(x),c.byref(y))
        px,py=matrix.on_point(x.value,y.value)
        parts.append((raw.FPDFPathSegment_GetType(seg),px,792-py,bool(raw.FPDFPathSegment_GetClose(seg))))
    return parts


def to_d(parts):
    d=[]
    controls=[]
    for k,x,y,closed in parts:
        if k==raw.FPDF_SEGMENT_BEZIERTO:
            controls.append(f'{x:.2f},{y:.2f}')
            if len(controls)==3:
                d.append('C'+' '.join(controls))
                controls=[]
        else:
            d.append(f'{"M" if k==raw.FPDF_SEGMENT_MOVETO else "L"}{x:.2f},{y:.2f}')
        if closed:
            d.append('Z')
    return ''.join(d)


def sample_boxes(page):
    boxes=[]
    for obj in page.get_objects(max_depth=1):
        if obj.type!=raw.FPDF_PAGEOBJ_PATH:
            continue
        l,b,r,t=obj.get_bounds()
        if 13<r-l<20 and 3<t-b<4 and 350<l<930 and 60<b<180:
            boxes.append((l,792-t,r-l,t-b))
    return boxes


def field(g,boxes,x,y,w,ink, n=None):
    selected=boxes if n is None else boxes[:n]
    x0=min(a[0] for a in selected)
    y0=min(a[1] for a in selected)
    scale=w/(max(a[0]+a[2] for a in selected)-x0)
    group=element(g,'g',fill=ink)
    for l,t,bw,bh in selected:
        element(group,'rect',x=f'{x+(l-x0)*scale:.2f}',y=f'{y+(t-y0)*scale:.2f}',width=f'{bw*scale:.2f}',height=f'{bh*scale:.2f}')


def corner_paths(page):
    paths=[]
    for obj in page.get_objects(max_depth=1):
        if obj.type!=raw.FPDF_PAGEOBJ_PATH:
            continue
        l,b,r,t=obj.get_bounds()
        if l<273 or r>995 or b<3 or t>467:
            continue
        fill,stroke=c.c_int(),c.c_int()
        raw.FPDFPath_GetDrawMode(obj.raw,c.byref(fill),c.byref(stroke))
        paths.append((to_d(shape_points(obj)),bool(fill.value),bool(stroke.value)))
    return paths


def emit_corner(group, paths):
    # Each source path stays a separate editable object, including the panel joints.
    for path,fill,stroke in paths:
        element(group,'path',d=path,fill=INK if fill else 'none',
                stroke=INK if stroke else 'none',stroke_width='.7')


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    doc=pdf.PdfDocument(SOURCE)
    boxes=sample_boxes(doc[0])
    paths=corner_paths(doc[1])
    if len(boxes)<50 or len(paths)<1500:
        raise ValueError('Unexpected drawing version or coordinate registration')
    a=plate('Stretch a three-cell diagonal into three horizontal panels')
    arrow(a)
    unit=element(a,'g',id='three-cell-match',fill=INK)
    for i in range(3):
        element(unit,'rect',x=82+i*20,y=101+i*20,width=20,height=20)
    field(a,boxes,302,117,155,BRICK,3)
    save(a,'rule-stretch')

    a=plate('Superimpose vertically offset copies of the original panel field')
    arrow(a)
    field(a,boxes,15,113,175,INK)
    # Displacements are measured from the three registered instances on board 2.
    forms=[o.get_bounds() for o in doc[1].get_objects(max_depth=1) if o.type==raw.FPDF_PAGEOBJ_FORM]
    right=sorted((v for v in forms if v[0]>600),key=lambda v:-v[3])
    if len(right)!=3:
        raise ValueError('Expected three shifted screen instances')
    scale=194/(right[0][2]-right[0][0])
    for idx,v in enumerate(right):
        field(a,boxes,290,103+(right[0][3]-v[3])*scale,194,[MUTED,INK,BRICK][idx])
    save(a,'rule-overlay')

    a=plate('Carry the panel courses around a right-angle corner')
    arrow(a)
    # The fold diagram uses the same source field on both legs of a projected corner.
    for dx,dy in [(0,0),(0,15),(0,30)]:
        field(a,boxes,18+dx,92+dy,171,INK)
    for side,matrix,color in [('long','matrix(.71 .22 0 1 293 84)',INK),('return','matrix(.40 -.32 0 1 412.28 120.96)',BRICK)]:
        plane=element(a,'g',id=side,transform=matrix)
        for y in (0,15,30):
            field(plane,boxes,0,y,168,color)
        line(plane,0,60,168,60,color,1)
    save(a,'rule-turn')

    a=plate('Original studio axonometric showing the pattern registered to the screen')
    # Fit the original 2D vector artwork into the plate without changing perspective.
    g=element(a,'g',id='original-studio-screen',transform='matrix(.54 0 0 .54 -88 -172)')
    emit_corner(g,paths)
    save(a,'screen-axon')
    print(f'{len(boxes)} original panel marks; {len(paths)} corner paths')


if __name__=='__main__':
    main()
