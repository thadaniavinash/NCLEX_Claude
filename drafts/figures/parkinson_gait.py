"""Labels the Parkinson gait sample (awaiting the user's review; not in any rationale). In a scratch folder: python3 body.py 2 (needs numba), then this file (needs python-pptx) -> SVG and PPTX."""
import json,base64,html
from PIL import Image
W,H=1070,900; K=.56
J=json.load(open('pts.json')); im={}
def crop(n):
    i=Image.open(n+'.png'); b=i.getbbox(); i.crop(b).save(n+'_c.png',optimize=True); return b
bb={n:crop(n) for n in('normal','pd')}
off={'normal':(-22,56),'pd':(395,56)}
P=lambda n,x,y:(off[n][0]+x*K,off[n][1]+y*K)
box={n:(*P(n,bb[n][0],bb[n][1]),(bb[n][2]-bb[n][0])*K,(bb[n][3]-bb[n][1])*K) for n in bb}
NAVY='#0b2f57';RED='#b42318';G='#475467'
T=[] # text: x,y,size,weight,color,anchor,str
L=[] # line: x1,y1,x2,y2,color
def tx(x,y,s,w,c,a,t): T.append((x,y,s,w,c,a,t))
tx(30,42,27,700,NAVY,'start','Parkinson disease: how the client walks')
tx(190,82,19,700,G,'middle','Expected gait'); tx(600,82,19,700,RED,'middle','Parkinson gait')
def call(px,py,x,y,head,body,left=False):
    L.append((px,py,x+134 if left else x-8,y-5 if not left else y+18,RED)); tx(x,y,17,700,'#101828','start',head)
    for i,b in enumerate(body): tx(x,y+21+i*19,15,400,G,'start',b)
q=lambda x,y:P('pd',x,y)
call(*q(640,270),850,150,'Masked face',['Few facial expressions,','little blinking'])
call(*q(388,395),412,200,'Stooped posture',['Head and trunk','bent forward'],left=True)
call(*q(558,520),850,262,'Reduced arm swing',['Elbows bent, arms held','close to the body'])
call(*q(745,655),850,412,'Tremor at rest',['“Pill-rolling” of thumb','and fingers, often on','one side first'])
call(*q(490,920),850,540,'Bent hips and knees',['Body weight shifts','forward'])
call(*q(520,1250),850,660,'Short, shuffling steps',['Feet barely clear the','floor'])
FL=P('pd',0,1282)[1]
# step length
import re
S=[('Long step, heel lands first','normal',150,520,G),('Short step, foot stays flat','pd',335,433,RED)]
R=[]
for t,n,a,b,c in S:
    x1,x2=P(n,a,0)[0],P(n,b,0)[0]; R.append((x1,FL+16,x2,FL+16,c)); tx((x1+x2)/2 if n=='normal' else x1-28,FL+40,15,600,c,'middle' if n=='normal' else 'start',t)
tx(48,H-32,16,400,'#101828','start','Why it matters: forward-leaning posture, small steps and slow balance reactions put the client at high risk of falls.')
def svg():
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" font-family="Arial, Helvetica, sans-serif">',f'<rect width="{W}" height="{H}" fill="#fff"/>','<rect x="395" y="98" width="1" height="715" fill="#e4e7ec"/>',f'<rect x="30" y="{H-62}" width="{W-60}" height="46" rx="6" fill="#fef3f2" stroke="#fecdca"/>']
    for n in box:
        x,y,w,h=box[n]; d=base64.b64encode(open(n+'_c.png','rb').read()).decode()
        o.append(f'<ellipse cx="{x+w*.45:.0f}" cy="{FL-2:.0f}" rx="{w*.52:.0f}" ry="8" fill="#101828" opacity=".10"/><image id="figure-{n}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" xlink:href="data:image/png;base64,{d}"/>')
    for x1,y1,x2,y2,c in L: o.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{c}" stroke-width="1.5"/><circle cx="{x1:.0f}" cy="{y1:.0f}" r="4" fill="{c}"/>')
    for x1,y1,x2,y2,c in R: o.append(f'<path d="M{x1:.0f} {y1-6:.0f}v12M{x2:.0f} {y1-6:.0f}v12M{x1:.0f} {y1:.0f}H{x2:.0f}" stroke="{c}" stroke-width="2.5" fill="none"/>')
    for x,y,s,w,c,a,t in T: o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{a}">{html.escape(t)}</text>')
    open('parkinson-gait.svg','w').write('\n'.join(o)+'\n</svg>')
def pptx():
    from pptx import Presentation; from pptx.util import Emu,Pt; from pptx.dml.color import RGBColor; from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
    U=9525; e=lambda v:Emu(int(v*U)); p=Presentation(); p.slide_width=e(W); p.slide_height=e(H); s=p.slides.add_slide(p.slide_layouts[6]); col=lambda c:RGBColor.from_string(c[1:].upper())
    b=s.shapes.add_shape(1,e(30),e(H-62),e(W-60),e(46)); b.fill.solid(); b.fill.fore_color.rgb=col('#fef3f2'); b.line.color.rgb=col('#fecdca'); b.shadow.inherit=False
    for n in box: x,y,w,h=box[n]; q=s.shapes.add_picture(n+'_c.png',e(x),e(y),e(w),e(h)); q.name='Figure '+n
    for x1,y1,x2,y2,c in L+R:
        l=s.shapes.add_connector(1,e(x1),e(y1),e(x2),e(y2)); l.line.color.rgb=col(c); l.line.width=Pt(1.25); l.shadow.inherit=False
    for x,y,z,w,c,a,t in T:
        wd=len(t)*z*.62+12; x0=x if a=='start' else x-wd/2; f=s.shapes.add_textbox(e(x0),e(y-z*1.0),e(wd),e(z*1.3)).text_frame
        f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0; f.word_wrap=True; g=f.paragraphs[0]; g.alignment=PP_ALIGN.LEFT if a=='start' else PP_ALIGN.CENTER
        r=g.add_run(); r.text=t; r.font.size=Pt(z*.75); r.font.bold=w>=600; r.font.name='Arial'; r.font.color.rgb=col(c)
    p.save('parkinson-gait.pptx')
svg(); pptx()
