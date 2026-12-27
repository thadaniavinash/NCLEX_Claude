"""Posable human figure drawn from scratch (signed distance shapes, ray marched). Angles in degrees; x = forward, y = up, z = towards the viewer."""
import numpy as np, math, sys
from numba import njit, prange
from PIL import Image
R=math.radians
def d(a): return np.array([math.sin(R(a)),math.cos(R(a))])   # direction, degrees forward from straight up
SK,SH,TR,SO,HA=0,1,2,3,4
def build(p):
    P=[]  # mat, group, ax ay az r1 bx by bz r2 zscale k
    def rc(m,a,b,r1,r2,zs=1.0,k=.03): P.append([m,*a,r1,*b,r2,zs,k])
    v=lambda q,z:(q[0],q[1],z)
    hip=np.array([0.,p['hip']])
    s1=hip+d(p['pelvis'])*.13; s2=s1+d(p['lumbar'])*.17; s3=s2+d(p['thorax'])*.19; nk=s3+d(p['neck'])*.12
    B=0
    pe=d(p['pelvis']); lu=d(p['lumbar']); th=d(p['thorax']); f_=lambda q:np.array([q[1],-q[0]])
    # trunk: pelvis, waist, ribcage, shoulder girdle
    rc(B,v(hip+pe*.03,0),v(hip+pe*.09,0),.092,.090,1.60,.05)
    rc(B,v(s1,0),v(s2-lu*.05,0),.088,.094,1.45,.09)
    rc(B,v(s2,0),v(s3-th*.075,0),.104,.092,1.52,.09)
    rc(B,(s3[0]-.012,s3[1]-.065,-.125),(s3[0]-.012,s3[1]-.065,.125),.055,.055,1,.07)
    for z in(-1,1):
        c=s2+th*.075+f_(th)*.052; rc(B,v(c,z*.052),v(c+th*.02,z*.095),.050,.046,1,.06)     # chest
        c=s2+th*.07-f_(th)*.050; rc(B,v(c,z*.065),v(c+th*.05,z*.085),.050,.045,1,.06)       # shoulder blade
        c=hip-f_(pe)*.045-pe*.02; rc(B,v(c,z*.062),v(c-pe*.02,z*.066),.075,.070,1,.05)       # gluteal
        rc(B,v(s3-d(p['neck'])*.0,z*.045),(s3[0]-.01,s3[1]-.045,z*.13),.036,.036,1,.06)       # trapezius
    rc(B,v(s3-d(p['neck'])*.04,0),v(nk+d(p['neck'])*.02,0),.053,.047,1.0,.045)
    h=p['head']; up=d(h); fw=np.array([up[1],-up[0]]); H=lambda f,u:nk+fw*f+up*u
    rc(B,v(H(.012,.125),0),v(H(-.022,.122),0),.084,.082,.86,.03)
    rc(B,v(H(.040,.085),0),v(H(.046,.030),0),.064,.046,.98,.045)
    rc(B,v(H(.068,.003),0),v(H(.060,.008),0),.021,.024,1.2,.028)
    for z in(-1,1): rc(B,v(H(.066,.004),z*.012),v(H(-.004,.032),z*.050),.020,.024,1,.045)   # jaw line
    rc(B,v(H(.092,.092),0),v(H(.112,.058),0),.007,.0105,1.0,.016)
    for z in(-1,1): rc(B,v(H(.095,.054),z*.010),v(H(.099,.053),z*.010),.007,.007,1,.008)
    rc(B,v(H(.089,.034),-.013),v(H(.089,.034),.013),.0075,.0075,1,.010); rc(B,v(H(.087,.024),-.010),v(H(.087,.024),.010),.0080,.0080,1,.008)
    for z in(-1,1):
        rc(B,v(H(.084,.103),z*.014),v(H(.066,.106),z*.046),.0105,.010,1,.022)              # brow
        rc(B,v(H(.074,.083),z*.032),v(H(.074,.083),z*.033),.0125,.0125,1,.010)             # eye (lid)
        rc(B,v(H(.062,.060),z*.040),v(H(.030,.058),z*.054),.016,.018,1,.04)                # cheek bone
        rc(B,v(H(-.010,.096),z*.074),v(H(-.002,.060),z*.070),.0135,.008,.7,.006)            # ear
    p['a0']=len(P)
    for side,z in (('L',-1),('R',1)):
        sh=np.array([s3[0]-.008,s3[1]-.078]); a_,e=p['arm'+side]
        el=sh+np.array([math.sin(R(a_)),-math.cos(R(a_))])*.285; fd=np.array([math.sin(R(a_+e)),-math.cos(R(a_+e))]); wr=el+fd*.245; ud=(el-sh)/.285
        z0,z1,z2=z*.180,z*.215,z*p.get('wz',.215); L=lambda q,t:v(q[0],q[1]) if 0 else None
        rc(B,v(sh,z*.165),v(sh+ud*.06,z*.192),.052,.047,1,.05)
        rc(B,v(sh,z0),v(sh+ud*.15,z*.20),.044,.041,1,.03); rc(B,v(sh+ud*.15,z*.20),v(el,z1),.041,.033,1,.003)
        zm=z1+(z2-z1)*.30
        rc(B,v(el,z1),v(el+fd*.08,zm),.033,.035,1,.003); rc(B,v(el+fd*.08,zm),v(wr,z2),.035,.0215,1.0,.006)
        ha=a_+e+p.get('wrist',0); f=np.array([math.sin(R(ha)),-math.cos(R(ha))]); n=np.array([-f[1],f[0]])
        rc(B,v(wr+f*.012,z2),v(wr+f*.072,z2),.024,.031,.52,.022)
        rc(B,v(wr+f*.075-n*.018,z2),v(wr+f*.075+n*.018,z2),.017,.017,.8,.015)
        for i in range(4):
            o=(1.5-i)*.0172; ln=(.92,1.0,.96,.80)[i]; bb=wr+f*.088+n*o; c0,c1,c2=p['curl']
            q=[(bb,z2)]
            for c,le in((c0,.036),(c1,.026),(c2,.019)):
                g,zz=q[-1]; q.append((g+f*le*ln*math.cos(R(c)),zz-z*le*ln*math.sin(R(c))))
            for m in range(3): rc(B,v(*q[m]),v(*q[m+1]),(.0098,.0088,.0080)[m],(.0088,.0080,.0068)[m],1,.006 if m==0 else .003)
            if i==0: tip=q[3]
        t0=wr+f*.022+n*.016; t1=wr+f*.056+n*.036
        t2=(tip[0]+n*.012-f*.006,tip[1]) if p['pill'] else (t1+f*.030+n*.004,z2-z*.022)
        rc(B,v(t0,z2-z*.006),v(t1,z2-z*.016),.015,.0112,1,.016); rc(B,v(t1,z2-z*.016),v(*t2),.0112,.0078,1,.005)
    p['a1']=len(P)
    for side,z in(('L',-1),('R',1)):
        t_,k,ft=p['leg'+side]; zz=z*.088
        td=np.array([math.sin(R(t_)),-math.cos(R(t_))]); kn=hip+td*.42; s=t_-k; sd=np.array([math.sin(R(s)),-math.cos(R(s))]); an=kn+sd*.40
        bk=np.array([sd[1],-sd[0]]); fr=-np.array([td[1],-td[0]])
        rc(B,v(hip+td*.02,zz),v(hip+td*.20,zz*.98),.083,.070,1,.045); rc(B,v(hip+td*.20,zz*.98),v(kn-td*.0,zz*.95),.070,.048,1,.003)
        rc(B,v(kn+fr*.012,zz*.95),v(kn+fr*.012+sd*.02,zz*.95),.044,.043,1,.012)
        rc(B,v(kn,zz*.95),v(an-sd*.03,zz),.048,.030,1,.003)
        rc(B,v(kn+sd*.07+bk*.022,zz),v(kn+sd*.17+bk*.012,zz),.040,.036,1,.05)               # calf
        rc(B,v(an-sd*.03,zz),v(an,zz),.030,.032,1,.003)
        u=np.array([math.cos(R(ft)),math.sin(R(ft))]); w=np.array([-u[1],u[0]]); A=lambda f,h:an+u*f+w*h
        rc(B,v(A(-.038,-.048),zz),v(A(-.02,-.02),zz),.030,.030,1,.03)
        rc(B,v(A(.005,-.022),zz),v(A(.115,-.060),zz+z*.006),.034,.021,1.25,.03); rc(B,v(A(-.03,-.058),zz),v(A(.12,-.062),zz+z*.008),.022,.020,1.35,.03)
        for i in range(5):
            zt=zz+z*(-.026+.0145*i); fx=.122-.0040*i*(1+.25*i)*.9
            rc(B,v(A(.105-.004*i,-.066),zt),v(A(fx+.012,-.0725),zt),.0145 if i==0 else .0105,.0120 if i==0 else .0085,1,.012)
        p['ank'+side]=(an[0],an[1])
    p['sh']=[*hip,*d(p['pelvis'])]+[x for q in ('legR','legL') for x in (math.sin(R(p[q][0])),-math.cos(R(p[q][0])))]
    p['pts']=dict(hip=hip,s2=s2,s3=s3,nk=nk,face=H(.1,.07))
    return np.array(P,dtype=np.float64)
@njit(fastmath=True)
def rcone(px,py,pz,q):
    zs=q[9]; pz=pz/zs; bz=q[7]/zs; az=q[3]/zs
    bax=q[5]-q[1];bay=q[6]-q[2];baz=bz-az;l2=bax*bax+bay*bay+baz*baz+1e-9;rr=q[4]-q[8];a2=l2-rr*rr;il=1/l2
    pax=px-q[1];pay=py-q[2];paz=pz-az;y=pax*bax+pay*bay+paz*baz;z=y-l2
    cx=pax*l2-bax*y;cy=pay*l2-bay*y;cz=paz*l2-baz*y;x2=cx*cx+cy*cy+cz*cz;y2=y*y*l2;z2=z*z*l2
    k=np.sign(rr)*rr*rr*x2
    if np.sign(z)*a2*z2>k: r=math.sqrt(x2+z2)*il-q[8]
    elif np.sign(y)*a2*y2<k: r=math.sqrt(x2+y2)*il-q[4]
    else: r=(math.sqrt(x2*a2*il)+y*rr)*il-q[4]
    return r*(zs if zs<1 else 1.0)
@njit(fastmath=True)
def scene(x,y,z,P,out):
    for m in range(5): out[m]=9.0
    for i in range(P.shape[0]):
        m=int(P[i,0]); e=rcone(x,y,z,P[i]); k=P[i,10]; o=out[m]
        if o>8: out[m]=e
        else:
            h=max(k-abs(o-e),0.0)/k; out[m]=min(o,e)-h*h*k*.25
    b=0
    for m in range(1,5):
        if out[m]<out[b]: b=m
    return b
@njit(parallel=True,fastmath=True)
def render(P,W,Hh,x0,y0,s,yaw,ss,cols,sh_):
    img=np.zeros((Hh,W,4)); cy=math.cos(yaw); sy=math.sin(yaw)
    dx,dz=-sy,-cy   # ray direction (into the picture)
    L=np.array([.52,.62,.59]); 
    for j in prange(Hh):
        o=np.zeros(5)
        for i in range(W):
            u=x0+i*s; v=y0-j*s
            ox=u*cy+1.2*sy; oz=-u*sy+1.2*cy; t=0.0; hit=-1
            for _ in range(110):
                b=scene(ox+dx*t,v,oz+dz*t,P,o); e=o[b]
                if e<.0006: hit=b;break
                t+=e*.8
                if t>2.4: break
            if hit<0: continue
            X=ox+dx*t;Y=v;Z=oz+dz*t; h=.0012
            def_=0
            a=scene(X+h,Y,Z,P,o);n0=o.min();a=scene(X-h,Y,Z,P,o);n0-=o.min()
            a=scene(X,Y+h,Z,P,o);n1=o.min();a=scene(X,Y-h,Z,P,o);n1-=o.min()
            a=scene(X,Y,Z+h,P,o);n2=o.min();a=scene(X,Y,Z-h,P,o);n2-=o.min()
            l=math.sqrt(n0*n0+n1*n1+n2*n2)+1e-12;n0/=l;n1/=l;n2/=l
            ao=0.0;w=1.0
            for q in range(1,6):
                r=.018*q; scene(X+n0*r,Y+n1*r,Z+n2*r,P,o); ao+=w*(r-o.min()); w*=.75
            ao=max(0.25,1-3.2*ao)
            # light in camera space, soft shadow
            lx=L[0]*cy+L[2]*sy; lz=-L[0]*sy+L[2]*cy; ly=L[1]
            sh=1.0;tt=.02
            for _ in range(28):
                scene(X+lx*tt,Y+ly*tt,Z+lz*tt,P,o); e=o.min(); sh=min(sh,10*e/tt); tt+=max(e,.012)
                if sh<.02 or tt>.8: break
            sh=max(sh,0.0); df=max(0.0,n0*lx+n1*ly+n2*lz); f=-(n0*dx+n2*dz)
            fill=.5+.5*n1
            lum=.24*fill+.17+.74*df*(.25+.75*sh)
            rim=(1-max(f,0.0))**3
            k=1.0; tx=sh_[4] if Z>0 else sh_[6]; ty=sh_[5] if Z>0 else sh_[7]
            qx=X-sh_[0]; qy=Y-sh_[1]; al=qx*sh_[2]+qy*sh_[3]; lg=qx*tx+qy*ty
            if al<.085 and lg<.215:
                da=9.0; db=9.0
                for q in range(P.shape[0]):
                    e=rcone(X,Y,Z,P[q])
                    if sh_[8]<=q<sh_[9]: da=min(da,e)
                    else: db=min(db,e)
                if db<da: k=0.0
            for c in range(3):
                img[j,i,c]=min(1.0,((cols[0,c] if k>0 else (.36,.42,.50)[c])*lum*(.45+.55*ao)*1.08)*(1-.55*rim)+(.03*df if hit==0 else 0))
            img[j,i,3]=1
    return img
COL=np.array([[.80,.775,.745]]*5)
def draw(p,name,W=900,H=1300,scale=1.42,x0=-.52,y0=1.80,yaw=28,aa=2):
    P=build(p); s=scale/ (H/1.0)*1.3
    im=render(P,W*aa,H*aa,x0,y0,s/aa,R(yaw),0,COL,np.array([*p['sh'],p['a0'],p['a1']]))
    a=(np.dstack([np.clip(im[...,:3],0,1)**(1/1.12),im[...,3]])*255).astype('uint8')
    # premultiplied downsample
    I=Image.fromarray(a,'RGBA').convert('RGBa').resize((W,H),Image.LANCZOS).convert('RGBA'); I.save(name)
    def pt(x,y,z=0): return ((x*math.cos(R(yaw))-z*math.sin(R(yaw))-x0)/s,(y0-y)/s)
    return pt,p
NORMAL=dict(hip=.895,pelvis=3,lumbar=-2,thorax=4,neck=14,head=1,armR=(-22,12),armL=(24,20),legR=(23,3,14),legL=(-14,16,-24),pill=False,curl=(16,30,38),wz=.225)
PD=dict(hip=.862,pelvis=10,lumbar=20,thorax=42,neck=56,head=16,armR=(-6,82),armL=(-2,76),legR=(26,33,0),legL=(13,34,-4),pill=True,curl=(42,72,80),wz=.15,wrist=6)
if __name__=='__main__':
    aa=int(sys.argv[1]) if len(sys.argv)>1 else 1
    import json
    J={}
    for n,po in (('normal',NORMAL),('pd',PD)):
        pt,p=draw(dict(po),n+'.png',aa=aa); J[n]={k:pt(*v) for k,v in {**p['pts'],'ankR':(*p['ankR'],.088),'ankL':(*p['ankL'],-.088)}.items()}
    json.dump(J,open('pts.json','w'))
    m=Image.new('RGB',(1800,1300),'white')
    for i,n in enumerate(('normal.png','pd.png')): q=Image.open(n); m.paste(q,(900*i,0),q)
    m.save('both.png')
