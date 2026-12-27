"""Parkinson disease figure, drawn from scratch in the style the user chose (clean outlines, flat colour, labels both sides; 27 Dec 2026). Sample awaiting review.\nWrites pd.svg; with a PNG of the client as argument also a PowerPoint file with editable labels."""
import math
O='#26323f';SW='#8fabc4';SWd='#6c8caa';SWl='#a9c0d4';TR='#4d5a6b';TRd='#3a4656';SK='#efc3a2';SKd='#d99f7d';HR='#c9ced3';HRd='#a4abb3';SHO='#6a4632';SHOd='#4b2f20';AC='#b42318'
LW=4
o=[]
defs=[]
def shape(id,path,fill,shade=(),shadecol=None,open_=None,sw=LW):
    """filled shape + shading clipped to it + outline on top"""
    defs.append(f'<clipPath id="c-{id}"><path d="{path}"/></clipPath>')
    o.append(f'<g id="{id}"><path d="{path}" fill="{fill}"/><g clip-path="url(#c-{id})">'+''.join(f'<path d="{s}" fill="{shadecol}"/>' for s in shade)+f'</g><path d="{open_ or path}" fill="none" stroke="{O}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/></g>')
def line(d,w=2.5,c=O): o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def finger(pts,w,c=SK):
    d='M'+' L'.join(f'{x},{y}' for x,y in pts)
    line(d,w+6); line(d,w,c)
def curve(d,w,c): line(d,w+6.5); line(d,w,c)
def hand(dx,dy,sc,rot,c=SK,cd=SKd):
    o.append(f'<g transform="translate({dx},{dy}) rotate({rot}) scale({sc})">')
    # wrist at 0,0 pointing right, thumb side up, back of the hand towards the viewer; relaxed curled fingers, thumb pad on the index finger
    for y,l,h in((25,60,17),(15,69,20),(4,74,22),(-7,75,22)):
        curve(f'M40,{y} C{l-6},{y-1} {l+7},{y+3} {l+5},{y+h*.62:.0f} C{l+4},{y+h} {l-3},{y+h+2} {l-9},{y+h}',11,c)
    p='M-16,-16 C2,-18 14,-22 28,-22 C42,-21 51,-16 55,-8 C58,4 57,20 52,30 C44,36 28,33 16,27 C6,22 -4,19 -16,18 Z'
    o.append(f'<path d="{p}" fill="{c}"/><path d="M-16,18 C10,20 30,33 52,30 C56,22 57,14 56,6 C46,22 14,12 -16,7 Z" fill="{cd}" opacity=".7"/>')
    line('M-16,18 C-4,19 6,22 16,27 C28,33 42,36 51,31',LW)
    d='M10,-10 C26,-24 48,-27 64,-18 C72,-13 78,-8 82,-1'
    curve(d,13,c); o.append(f'<path d="M-16,-14 C0,-17 10,-19 22,-19 C30,-16 34,-8 30,-2 C16,2 0,0 -16,0 Z" fill="{c}"/>')
    line('M-16,-16 C-6,-17 4,-19 14,-22',LW); line('M28,-4 C34,-8 42,-11 50,-11',2)
    line('M76,-12 C80,-10 84,-6 86,-2',1.6)
    o.append('</g>')
# ---- far side: arm, hand, leg, shoe ----
o.append('<g id="far-arm" transform="rotate(9 275,555)">')
hand(462,452,.86,16,'#e3b392','#c98f6e')
shape('far-sleeve','M352,372 C360,404 366,424 380,438 C410,450 442,462 470,470 L478,430 C452,422 428,410 412,398 C408,372 402,350 392,330 Z',SWd,open_='M380,438 C410,450 442,462 470,470 L478,430 C452,422 428,410 412,398 C408,380 404,366 398,350')
line('M461,467 L468,428',2.5)
o.append('</g>')
shape('far-shoe','M196,884 C184,902 184,924 194,938 C218,962 252,982 288,988 C304,990 312,980 304,968 C292,952 272,942 262,922 C258,912 258,904 258,900 Z',SHOd)
line('M192,930 C214,956 250,976 298,981',3)
o.append(f'<path d="M202,872 L262,892 L259,908 L196,888 Z" fill="#dfe5ea" stroke="{O}" stroke-width="{LW}" stroke-linejoin="round"/>')
shape('far-leg','M236,560 C250,640 268,700 262,752 C250,800 222,836 194,874 C212,888 244,898 268,900 C300,866 334,820 350,772 C362,716 356,650 344,570 Z',TRd)
# ---- near shoe and leg ----
shape('near-shoe','M284,934 C276,950 274,974 280,988 L424,988 C432,978 426,962 408,956 C388,950 368,944 356,926 Z',SHO,['M270,972 L440,972 L440,996 L270,996 Z'],SHOd)
line('M368,946 C364,952 362,956 356,960',2.5); line('M380,951 C376,957 374,960 369,964',2.5)
o.append(f'<path d="M284,916 L346,914 L357,930 C334,942 306,944 285,938 Z" fill="#eef2f5" stroke="{O}" stroke-width="{LW}" stroke-linejoin="round"/>')
shape('near-leg','M200,540 C206,626 254,700 282,758 C290,806 280,868 268,920 C292,933 332,932 358,922 C370,868 400,812 408,750 C406,684 388,622 356,545 Z',TR,
      ['M196,540 C204,640 250,704 288,770 C306,820 302,880 300,940 L262,940 L262,760 L190,620 Z','M330,560 C346,590 352,620 352,650 C340,620 326,600 300,586 Z'],TRd)
line('M405,742 C390,752 374,754 358,750',2.5); line('M402,766 C390,771 378,771 368,768',2.2); line('M288,770 C300,774 312,772 322,766',2.5); line('M352,572 C362,610 364,640 360,670',2.2)
line('M273,906 C300,917 332,916 361,908',2.2)
o.append('<g id="upper-body" transform="rotate(9 275,555)">')
# ---- neck ----
shape('neck','M352,176 C348,200 334,216 312,226 L330,268 L384,290 C392,268 396,250 398,232 Z',SKd)
# ---- jumper ----
torso='M322,216 C262,228 214,290 200,374 C192,432 194,500 200,560 C246,584 320,586 362,566 C366,520 378,470 390,420 C402,366 404,318 384,276 C362,268 336,246 322,216 Z'
shape('jumper',torso,SW,['M322,216 C262,228 214,290 200,374 C192,432 194,500 200,560 L320,600 C330,520 300,420 290,360 C284,310 300,262 330,236 Z','M250,480 C290,520 330,520 372,480 L362,590 L230,590 Z'],SWd)
line('M202,536 C248,558 322,560 366,542',2.5)
for x in range(212,362,11): line(f'M{x},{546+10*math.sin((x-200)/165*3.14):.0f} l1,14',1.6)
o.append(f'<path d="M320,214 C332,246 358,268 386,276 L390,290 C356,284 322,256 308,220 Z" fill="{SWl}" stroke="{O}" stroke-width="3.5" stroke-linejoin="round"/>')
# ---- near hand, near sleeve ----
hand(414,514,1.0,10)
sl='M262,300 C240,346 230,404 236,456 C240,490 262,506 292,512 C330,520 370,530 408,540 L420,494 C384,484 350,470 326,456 C326,418 344,376 346,330 C340,286 288,270 262,300 Z'
shape('near-sleeve',sl,SW,['M300,262 C250,280 226,400 236,470 C262,512 330,522 410,546 L412,526 C370,516 320,506 284,488 C258,468 254,420 262,372 C268,336 284,300 312,268 Z'],SWd,
      open_='M258,308 C240,350 230,404 236,456 C240,490 262,506 292,512 C330,520 370,530 408,540 L420,494 C384,484 350,470 326,456 C326,418 344,376 346,336')
line('M396,538 L408,491',2.5); line('M326,456 C312,452 300,452 290,456',2.5); line('M318,470 C306,470 298,472 290,478',2.2); line('M240,440 C250,448 256,450 266,450',2.2)
line('M280,272 C268,280 260,292 256,304',2.5)
# ---- head (own coordinates, origin at the ear, then tilted forward) ----
o.append('<g id="head" transform="translate(396,160) rotate(8) scale(.80)">')
head='M36,-74 C52,-60 60,-42 61,-24 C62,-17 65,-15 63,-9 C60,-4 59,0 61,5 C66,14 75,21 80,28 C82,34 77,37 69,36 C65,36 64,39 64,43 C65,46 70,47 70,51 C69,54 64,54 63,55 C65,57 69,59 68,63 C66,67 61,67 61,71 C62,76 65,80 63,87 C59,97 47,99 37,96 C20,91 4,84 -6,70 L-50,40 L-60,-40 L-10,-92 Z'
shape('face',head,SK,['M-60,-40 C-20,-30 14,-20 18,10 C20,44 26,74 48,99 L-40,110 L-70,20 Z','M62,72 C56,74 52,73 48,69 C54,69 58,68 62,68 Z'],SKd,sw=LW*1.2)
o.append(f'<path d="M31,-80 C10,-104 -34,-102 -58,-72 C-80,-44 -78,-4 -62,24 C-58,34 -52,42 -44,47 C-32,42 -22,32 -18,22 C-22,6 -18,-10 -6,-14 C2,-16 8,-12 11,-6 L12,18 C18,10 21,-2 19,-16 C22,-28 18,-38 27,-48 C35,-56 40,-68 31,-80 Z" fill="{HR}"/>')
o.append(f'<path d="M-58,-72 C-80,-44 -78,-4 -62,24 C-58,34 -52,42 -44,47 C-32,42 -22,32 -18,22 C-40,14 -54,-20 -40,-60 Z" fill="{HRd}"/>')
line('M31,-80 C10,-104 -34,-102 -58,-72 C-80,-44 -78,-4 -62,24 C-58,34 -52,42 -44,47 C-32,42 -22,32 -18,22',LW*1.2); line('M11,-6 L12,18 C18,10 21,-2 19,-16 C22,-28 18,-38 27,-48 C35,-56 40,-68 31,-80',2.6)
for d in('M-50,-60 C-34,-78 -10,-86 8,-84','M-60,-34 C-50,-54 -30,-66 -12,-68','M-60,-6 C-56,-26 -44,-40 -30,-46','M-50,22 C-52,8 -46,-8 -36,-18'): line(d,1.8,'#8d959e')
o.append(f'<path d="M-14,-4 C-12,-19 9,-18 10,-2 C10,10 3,13 1,23 C-3,31 -12,28 -12,18 C-13,10 -16,5 -14,-4 Z" fill="{SK}" stroke="{O}" stroke-width="3.6"/>'); line('M-8,0 C-6,-10 4,-9 4,0 C3,7 -3,8 -4,16',2.2)
line('M32,-17 C39,-24 50,-27 58,-24',5,'#9aa1a9')
# half-closed eye looking ahead, no expression
o.append('<g transform="rotate(-10 46,2)">')
o.append(f'<path d="M36,4 C42,-3 51,-3 56,4 C50,9 42,9 36,4 Z" fill="#fff"/><circle cx="50" cy="3" r="4" fill="#4a3b33"/>'); line('M34,4 C40,-3 51,-3 57,3',3.4); line('M38,7 C43,10 50,10 54,7',1.5,'#a56f52'); line('M36,-5 C42,-9 50,-9 56,-5',1.5,'#a56f52')
o.append('</g>')
line('M37,14 C42,17 48,17 52,14',1.6,'#b07c5e'); line('M28,-2 L22,-6',1.6,'#b07c5e'); line('M28,3 L21,4',1.6,'#b07c5e')
for y in(-46,-37,-28): line(f'M{34+(-46-y)*-.1:.0f},{y} C42,{y-3} 50,{y-2} 56,{y+2}',1.6,'#b07c5e')
line('M71,31 C69,28 66,28 64,30',2.2); line('M63,55 C58,55 53,56 48,57',2.8); line('M57,38 C51,42 46,48 44,56',1.6,'#b98563'); line('M10,40 C16,52 22,60 30,66',1.6,'#b07c5e')
o.append('</g>')
o.append('</g>')
fig=''.join(o)
# ---- tremor marks beside both hands only ----
o=[]
for d in('M556,540 q9,8 0,16 q-9,8 0,16','M572,534 q9,8 0,16 q-9,8 0,16','M440,618 q8,9 16,0 q8,-9 16,0','M446,633 q8,9 16,0 q8,-9 16,0'): line(d,3.2,'#c98a2b')
trem=''.join(o)
W,H=1120,1078; FX,FY=850,40      # the figure is mirrored: it walks to the left
P=lambda x,y:(FX-x,FY+y)
def B(x,y):
    c,q=math.cos(math.radians(9)),math.sin(math.radians(9)); x-=275; y-=555; return (275+x*c-y*q,555+x*q+y*c)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Arial, Helvetica, sans-serif"><defs>{"".join(defs)}</defs><rect width="{W}" height="{H}" fill="#fff"/>']
s.append(f'<text x="{W/2}" y="60" font-size="36" font-weight="700" fill="#0b2f57" text-anchor="middle">Parkinson disease: clinical manifestations</text>')
s.append(f'<ellipse cx="{FX-310}" cy="{FY+992}" rx="190" ry="15" fill="#d5dde4"/><g id="client" transform="translate({FX},{FY}) scale(-1,1)">{fig}{trem}</g>')
LB=[]
def lab(side,y,head,sub,px,py):
    LB.append((side,y,head,sub,px,py))
    x=30 if side=='L' else 780; a='start'
    X,Y=P(px,py); ex=(x+wd(head,sub)+10) if side=='L' else x-10
    s.append(f'<path d="M{ex:.0f},{y-8} L{X:.0f},{Y:.0f}" stroke="{O}" stroke-width="2.2" fill="none"/><circle cx="{X:.0f}" cy="{Y:.0f}" r="5.5" fill="{O}"/>')
    s.append(f'<text x="{x}" y="{y}" font-size="24" font-weight="700" fill="#101828">{head}</text>')
    for i,t in enumerate(sub): s.append(f'<text x="{x}" y="{y+27+i*23}" font-size="18.5" fill="#475467">{t}</text>')
from PIL import ImageFont
def wd(h,sub): return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',24).getlength(h)
lab('L',240,'Hypomimia (masked face)',['Reduced facial expression,','infrequent blinking'],*B(424,192))
lab('L',378,'Reduced arm swing',['Arms flexed and adducted','while walking'],*B(440,440))
lab('L',558,'Resting tremor',['“Pill-rolling” of thumb and','fingers, often one side first'],*B(494,520))
lab('L',748,'Flexed hips and knees',['Weight shifts forward'],392,735)
lab('L',933,'Shuffling gait',['Short steps, feet barely','clear the floor'],405,968)
lab('R',198,'Stooped posture',['Head and trunk flexed','forward'],*B(262,262))
lab('R',388,'Muscle rigidity',['Cogwheel resistance to','passive movement'],*B(262,420))
lab('R',588,'Bradykinesia',['Slowness in initiating','movement, turning and','rising from a chair'],232,600)
lab('R',848,'Postural instability',['Impaired balance reflexes;','freezing of gait (sudden','inability to step); falls'],206,925)
open('pd.svg','w').write('\n'.join(s)+'</svg>')

def pptx(png):
    from pptx import Presentation; from pptx.util import Emu,Pt; from pptx.dml.color import RGBColor; from pptx.enum.text import PP_ALIGN
    e=lambda v:Emu(int(v*9525)); p=Presentation(); p.slide_width=e(W); p.slide_height=e(H); s=p.slides.add_slide(p.slide_layouts[6])
    s.shapes.add_picture(png,0,0,e(W),e(H)).name='Client figure'
    def text(x,y,w,lines,al=PP_ALIGN.LEFT):
        f=s.shapes.add_textbox(e(x),e(y),e(w),e(sum(l[1] for l in lines)*1.25)).text_frame; f.word_wrap=True; f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0
        for i,(tx,z,b,c) in enumerate(lines):
            g=f.paragraphs[0] if i==0 else f.add_paragraph(); g.alignment=al; r=g.add_run(); r.text=tx; r.font.size=Pt(z*.75); r.font.bold=b; r.font.name='Arial'; r.font.color.rgb=RGBColor.from_string(c)
    text(60,24,W-120,[('Parkinson disease: clinical manifestations',36,True,'0B2F57')],PP_ALIGN.CENTER)
    for side,y,h,sub,px,py in LB:
        x=30 if side=='L' else 780; X,Y=P(px,py); ex=(x+wd(h,sub)+10) if side=='L' else x-10
        l=s.shapes.add_connector(1,e(ex),e(y-8),e(X),e(Y)); l.line.color.rgb=RGBColor.from_string('26323F'); l.line.width=Pt(1.6); l.shadow.inherit=False
        text(x,y-22,320,[(h,24,True,'101828')]+[(q,18.5,False,'475467') for q in sub])
    p.save('parkinson-manifestations.pptx')
import sys
if len(sys.argv)>1: pptx(sys.argv[1])
open('fig.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs>{"".join(defs)}</defs>'+s[2]+'</svg>')
