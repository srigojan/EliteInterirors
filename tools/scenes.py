"""Generates sample interior illustrations (one-point perspective line drawings) as SVG.
These are placeholders for the preview, to be replaced by real project photos."""
import math, os
W,H=1200,800; CX,CY,F,EYE=600,430,560,1.55
BG='#1A1D22'; LINE='#CDD2DA'; DIM='#5E636D'; BLUE='#3F6FD8'; FACE='#22262D'; FACE2='#2A2F37'; WARM='#E9D9B4'
def P(x,y,z): return (CX+F*x/z, CY+F*(EYE-y)/z)
def poly(pts,fill='none',stroke=LINE,sw=1.4,op=1):
    d=' '.join(f'{a:.1f},{b:.1f}' for a,b in pts)
    return f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" opacity="{op}"/>'
def line(a,b,stroke=LINE,sw=1.2,op=1):
    return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'
def quad(c,fill=FACE,stroke=LINE,sw=1.4,op=1): return poly([P(*p) for p in c],fill,stroke,sw,op)
def box(x0,x1,y0,y1,z0,z1,fill=FACE,top=FACE2,stroke=LINE):
    o=[]
    # back face not drawn; sides visible depending on x relative to 0
    if x0>0: o.append(quad([(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)],fill,stroke))
    if x1<0: o.append(quad([(x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0)],fill,stroke))
    if y1<EYE: o.append(quad([(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],top,stroke))
    o.append(quad([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],fill,stroke))
    return ''.join(o)
def room(hw,h,zb,zn=0.9):
    o=[]
    o.append(quad([(-hw,0,zb),(hw,0,zb),(hw,h,zb),(-hw,h,zb)],'#1E2228',LINE,1.6))
    for (a,b,c,d) in [((-hw,0),(hw,0),(hw,0),(-hw,0))]: pass
    for cx_,cy_ in [(-hw,0),(hw,0),(hw,h),(-hw,h)]: o.append(line(P(cx_,cy_,zb),P(cx_,cy_,zn),LINE,1.6))
    # floor boards converge
    n=12
    for i in range(1,n):
        x=-hw+2*hw*i/n; o.append(line(P(x,0,zb),P(x,0,zn),DIM,1,0.7))
    for z in [1.2,1.6,2.1,2.8,3.7]:
        if z<zb: o.append(line(P(-hw,0,z),P(hw,0,z),DIM,0.8,0.45))
    return ''.join(o)
def pendant(x,z,ytop,ydrop,r=0.18):
    a=P(x,ytop,z); b=P(x,ydrop,z); rr=F*r/z
    return line(a,b,DIM,1)+f'<ellipse cx="{b[0]:.1f}" cy="{b[1]+rr*0.25:.1f}" rx="{rr:.1f}" ry="{rr*0.35:.1f}" fill="{WARM}" opacity=".9"/>'+f'<ellipse cx="{b[0]:.1f}" cy="{b[1]+rr*0.25:.1f}" rx="{rr*3:.1f}" ry="{rr*1.4:.1f}" fill="{WARM}" opacity=".07"/>'
def svg(body,label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">'
            f'<defs><clipPath id="c"><rect width="{W}" height="{H}"/></clipPath></defs><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>{body}</g></svg>')
def reception():
    hw,h,zb=3.2,3.4,5.2; o=[room(hw,h,zb)]
    # feature wall panel with vertical slats on back wall
    for i in range(15):
        x=-1.4+i*0.2; o.append(line(P(x,0.0,zb),P(x,3.0,zb),BLUE,2,0.55))
    o.append(quad([(-0.55,1.9,zb),(0.55,1.9,zb),(0.55,2.5,zb),(-0.55,2.5,zb)],BG,LINE,1.2))
    # glass partition on left wall: mullions
    for z in [1.4,2.0,2.7,3.5,4.4]: o.append(line(P(-hw,0,z),P(-hw,h,z),LINE,1,0.6))
    o.append(line(P(-hw,2.2,0.9),P(-hw,2.2,zb),LINE,0.8,0.4))
    # window on right wall
    o.append(quad([(hw,0.9,1.6),(hw,0.9,4.6),(hw,2.8,4.6),(hw,2.8,1.6)],'#263247',LINE,1.2,0.95))
    for z in [2.35,3.1,3.85]: o.append(line(P(hw,0.9,z),P(hw,2.8,z),LINE,1,0.7))
    # reception desk
    o.append(box(-1.3,1.3,0,1.05,3.0,3.6))
    o.append(quad([(-1.3,0.25,3.0),(1.3,0.25,3.0),(1.3,0.32,3.0),(-1.3,0.32,3.0)],BLUE,BLUE,1))
    # lounge chairs
    o.append(box(1.6,2.4,0,0.45,2.0,2.7)); o.append(box(1.6,2.4,0.45,0.95,2.55,2.7))
    o.append(box(-2.6,-1.8,0,0.45,1.8,2.5)); o.append(box(-2.6,-1.8,0.45,0.95,2.35,2.5))
    for x,z in [(-0.8,3.3),(0,3.3),(0.8,3.3)]: o.append(pendant(x,z,h,2.1))
    return svg(''.join(o),'Sample illustration of an office reception')
def workspace():
    hw,h,zb=3.4,3.2,6.5; o=[room(hw,h,zb)]
    o.append(quad([(hw,0.8,1.2),(hw,0.8,6.3),(hw,2.9,6.3),(hw,2.9,1.2)],'#263247',LINE,1.2,0.95))
    for z in [1.9,2.7,3.6,4.6,5.5]: o.append(line(P(hw,0.8,z),P(hw,2.9,z),LINE,1,0.7))
    # linear ceiling lights
    for x in [-1.6,0,1.6]: o.append(poly([P(x-0.03,h,2.6),P(x+0.03,h,2.6),P(x+0.03,h,6.2),P(x-0.03,h,6.2)],WARM,WARM,1,0.75))
    # desks rows (draw back to front)
    for z in [5.4,4.2,3.0]:
        for x0 in [-2.9,-1.2,0.5]:
            o.append(box(x0,x0+1.4,0.72,0.76,z,z+0.75))
            o.append(box(x0+0.55,x0+0.85,0.76,1.1,z+0.45,z+0.5,FACE2))
            o.append(line(P(x0+0.1,0,z+0.05),P(x0+0.1,0.72,z+0.05),LINE,1)); o.append(line(P(x0+1.3,0,z+0.05),P(x0+1.3,0.72,z+0.05),LINE,1))
    # meeting pod on back wall
    o.append(quad([(-1.0,0,zb),(1.0,0,zb),(1.0,2.4,zb),(-1.0,2.4,zb)],'#2A3A55',BLUE,1.6))
    return svg(''.join(o),'Sample illustration of an open-plan office')
def villa():
    hw,h,zb=3.4,4.6,5.6; o=[room(hw,h,zb)]
    # full-height glazing on back wall
    o.append(quad([(-2.6,0.1,zb),(2.6,0.1,zb),(2.6,4.2,zb),(-2.6,4.2,zb)],'#263247',LINE,1.4))
    for x in [-1.3,0,1.3]: o.append(line(P(x,0.1,zb),P(x,4.2,zb),LINE,1.2))
    o.append(line(P(-2.6,2.9,zb),P(2.6,2.9,zb),LINE,1))
    # garden silhouette
    g=[P(-2.6,0.1,zb),P(2.6,4.2,zb)]
    o.append(f'<clipPath id="gl"><rect x="{g[0][0]:.0f}" y="{g[1][1]:.0f}" width="{g[1][0]-g[0][0]:.0f}" height="{g[0][1]-g[1][1]:.0f}"/></clipPath>')
    o.append(f'<g clip-path="url(#gl)"><path d="M{P(-2.6,0.9,zb)[0]:.0f},{P(0,0.9,zb)[1]:.0f} q60,-40 120,-10 t120,-20 t140,10 t120,-25 t120,15 L{P(2.6,0.1,zb)[0]:.0f},{P(0,0.1,zb)[1]:.0f} L{P(-2.6,0.1,zb)[0]:.0f},{P(0,0.1,zb)[1]:.0f}z" fill="#34465F" opacity=".8"/></g>')
    # rug
    o.append(quad([(-1.8,0.01,2.4),(1.8,0.01,2.4),(1.8,0.01,4.2),(-1.8,0.01,4.2)],'#2A2E35',DIM,1))
    # sofa
    o.append(box(-1.6,1.6,0,0.42,3.6,4.3)); o.append(box(-1.6,1.6,0.42,0.85,4.15,4.3))
    o.append(box(-1.8,-1.6,0,0.6,3.6,4.3)); o.append(box(1.6,1.8,0,0.6,3.6,4.3))
    # coffee table
    o.append(box(-0.7,0.7,0.3,0.38,2.7,3.2,'#3A3F48','#3A3F48'))
    # tall shelving unit on left wall
    o.append(box(-hw,-hw+0.45,0,2.6,2.0,3.2))
    for y in [0.65,1.3,1.95]: o.append(line(P(-hw+0.45,y,2.0),P(-hw,y,2.0),LINE,1))
    o.append(pendant(0,3.0,h,2.6,0.32))
    return svg(''.join(o),'Sample illustration of a villa living room')
def materials():
    o=[]; cols=[('#3B2A1E','wood'),('#D8D4CC','stone'),('#2D4B73','fabric'),('#9AA6B5','metal')]
    for i,(c,k) in enumerate(cols):
        x=i*300; o.append(f'<rect x="{x}" y="0" width="300" height="800" fill="{c}"/>')
        if k=='wood':
            for j in range(40): o.append(f'<path d="M{x},{j*22} C{x+100},{j*22+8} {x+200},{j*22-8} {x+300},{j*22+4}" stroke="#5A4230" stroke-width="2" fill="none" opacity=".6"/>')
        if k=='stone':
            for j in range(7): o.append(f'<path d="M{x},{80+j*110} C{x+80},{40+j*120} {x+160},{160+j*100} {x+300},{60+j*115}" stroke="#A9A39A" stroke-width="{1+j%3}" fill="none" opacity=".7"/>')
        if k=='fabric':
            for j in range(0,800,8): o.append(f'<line x1="{x}" y1="{j}" x2="{x+300}" y2="{j}" stroke="#243E60" stroke-width="3"/>')
        if k=='metal':
            for j in range(0,300,6): o.append(f'<line x1="{x+j}" y1="0" x2="{x+j}" y2="800" stroke="#B4BECB" stroke-width="1" opacity=".5"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" role="img" aria-label="Sample material swatches"><defs><clipPath id="c"><rect width="1200" height="800"/></clipPath></defs><g clip-path="url(#c)">{"".join(o)}</g></svg>'

def boardroom():
    hw,h,zb=3.0,3.2,6.0; o=[room(hw,h,zb)]
    o.append(quad([(-2.2,0.9,zb),(2.2,0.9,zb),(2.2,2.5,zb),(-2.2,2.5,zb)],'#263247',LINE,1.4))
    o.append(quad([(-0.15,1.3,zb),(0.15,1.3,zb),(0.15,2.1,zb),(-0.15,2.1,zb)],BLUE,BLUE,1,0.6))
    for z in [1.6,2.6,3.6,4.6]: o.append(line(P(-hw,0,z),P(-hw,h,z),LINE,1,0.5))
    # long table
    o.append(box(-0.9,0.9,0.72,0.78,2.0,5.2))
    for z in [2.0,5.15]:
        for x in [-0.85,0.85]: o.append(line(P(x,0,z),P(x,0.72,z),LINE,1))
    # chairs both sides, back to front
    for z in [4.6,3.9,3.2,2.5]:
        for x0 in [-1.55,1.05]:
            o.append(box(x0,x0+0.5,0.42,0.48,z,z+0.45,FACE2))
            xb=x0 if x0<0 else x0+0.5
            o.append(box(min(xb,xb+(0.06 if x0<0 else -0.06)),max(xb,xb+(0.06 if x0<0 else -0.06)),0.48,1.0,z,z+0.45))
    for z in [2.6,3.6,4.6]: o.append(pendant(0,z,h,2.2,0.14))
    return svg(''.join(o),'Sample illustration of a boardroom')
def kitchen():
    hw,h,zb=3.2,3.2,5.0; o=[room(hw,h,zb)]
    # tall units on back wall
    for i in range(6):
        x=-2.7+i*0.9; o.append(quad([(x,0,zb),(x+0.9,0,zb),(x+0.9,2.4,zb),(x,2.4,zb)],FACE,LINE,1.2))
        o.append(line(P(x+0.8,1.0,zb),P(x+0.8,1.4,zb),LINE,1.4))
    o.append(quad([(-2.7,0.9,zb-0.01),(2.7,0.9,zb-0.01),(2.7,0.95,zb-0.01),(-2.7,0.95,zb-0.01)],BLUE,BLUE,1,0.8))
    # window right
    o.append(quad([(hw,1.0,1.6),(hw,1.0,4.2),(hw,2.6,4.2),(hw,2.6,1.6)],'#263247',LINE,1.2))
    # island
    o.append(box(-1.4,1.4,0,0.9,2.6,3.5)); o.append(box(-1.5,1.5,0.9,0.96,2.55,3.55,'#3A3F48','#3A3F48'))
    for x in [-0.9,0,0.9]: o.append(box(x-0.18,x+0.18,0,0.75,2.15,2.4,FACE2))
    for x in [-0.8,0.8]: o.append(pendant(x,3.05,h,1.9,0.16))
    return svg(''.join(o),'Sample illustration of a premium kitchen')

out=os.path.join(os.path.dirname(__file__),'..','dist','img')
for n,fn in [('reception',reception),('workspace',workspace),('villa',villa),('materials',materials),('boardroom',boardroom),('kitchen',kitchen)]:
    open(os.path.join(out,f'sample-{n}.svg'),'w').write(fn())
print('ok')
