"""Prepares the V4 illustrations: removes the baked-in labels, corrects side and shape. Input = images from the PDF, output = clean PNG."""
import cv2, numpy as np, sys
import os; I=os.environ['ILLUS_IN']+'/'; O=os.environ['ILLUS']+'/'
rd=lambda n: cv2.imread(I+n)
def white(a):  # paper tint -> pure white
    f=a.astype(np.float32); m=f.min(2); k=np.clip((m-236)/12,0,1)[...,None]; return (f*(1-k)+255*k).clip(0,255).astype(np.uint8)
def save(n,a): cv2.imwrite(O+n+'.png',white(a)); print(n,a.shape)
def dark(a,boxes,t=70,grow=3,sat=60):
    m=np.zeros(a.shape[:2],np.uint8); hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV)
    d=((a.max(2)<t)).astype(np.uint8)*255
    for x0,y0,x1,y1 in boxes: m[y0:y1,x0:x1]=d[y0:y1,x0:x1]
    return cv2.dilate(m,np.ones((3,3),np.uint8),iterations=grow)
def blank(a,boxes):
    for x0,y0,x1,y1 in boxes: a[y0:y1,x0:x1]=255
def stroke(shape,lines,w):
    m=np.zeros(shape[:2],np.uint8)
    for p in lines: cv2.polylines(m,[np.array(p,np.int32)],False,255,w)
    return m
fix=lambda a,m,r=5: cv2.inpaint(a,m,r,cv2.INPAINT_TELEA)

# osteomyelitis: the words go, the leader lines stay (the editable label is placed at their end)
a=rd('i-102-004.png'); blank(a,[(60,290,473,372),(180,530,489,605),(1095,420,1400,490),(1206,640,1480,715)]); save('osteomyelitis',a)

# neuromuscular junction: words on white go; the second arrow on the right came from a receptor blocked by an antibody: taken out
a=rd('i-105-008.png'); blank(a,[(290,15,540,90),(975,15,1480,95),(1285,435,1536,478),(552,398,775,442),(613,494,757,533),(757,494,846,533)])
a[533:545,613:757]=np.where((a[533:545,613:757].max(2)<110)[...,None],255,a[533:545,613:757])
m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([(1258,650),(1312,650),(1325,730),(1328,775),(1286,808),(1240,775),(1250,730)],np.int32)],255)
m=cv2.dilate(m,np.ones((9,9),np.uint8)); src=np.roll(a,-130,axis=1); ys,xs=np.where(m>0)
a=cv2.seamlessClone(src,a,m,(int((xs.min()+xs.max())//2),int((ys.min()+ys.max())//2)),cv2.NORMAL_CLONE)
save('nmj',a)

# gout: labels off, mirrored to a right foot
a=rd('i-112-014.png'); 
blank(a,[(600,70,870,121),(1366,130,1536,220),(1410,455,1536,540),(1352,680,1536,725)])
a=cv2.flip(a,1); save('podagra',a)

# central sensitization: body, brain and cord, wave
a=rd('i-111-013.png'); blank(a,[(60,905,400,970),(490,905,950,1024),(1185,336,1300,1024),(1100,378,1536,1024),(950,420,1536,1024)]); f=np.clip((385-np.arange(1024))/60,0,1)[:,None,None]; a[:,1100:]=(a[:,1100:]*f+255*(1-f)).astype(np.uint8); save('sensitization',a)

# fractures, RA joint, sheets
save('fractures',rd('i-099-002.png')); save('ra',rd('ra-000.png'))
s=rd('i-108-009.png'); save('oa',s[0:600,60:545]); j=s[0:605,690:1215].copy(); save('hemarthrosis',j)
# septic arthritis: the blood in the joint recoloured to purulent exudate
h=cv2.cvtColor(j,cv2.COLOR_BGR2HSV).astype(np.float32); H,Sa,V=h[...,0],h[...,1],h[...,2]
sm=lambda x,a0,b0:np.clip((x-a0)/(b0-a0),0,1)**2*(3-2*np.clip((x-a0)/(b0-a0),0,1))
red=((H<9)|(H>171)).astype(np.float32); seed=((red>0)&(Sa>185)).astype(np.uint8)
seed=cv2.morphologyEx(seed,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))); seed=cv2.morphologyEx(seed,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
n,l,st,_=cv2.connectedComponentsWithStats(seed)
for i in range(1,n):
    if st[i,4]<900: seed[l==i]=0
bone=(H>9)&(H<30); seed[cv2.dilate(bone.astype(np.uint8),np.ones((3,3),np.uint8))>0]=0
w=cv2.GaussianBlur(seed.astype(np.float32),(7,7),0)[...,None]
v=cv2.GaussianBlur(V,(3,3),0)/255; lum=(.72+.5*(v-.35))[...,None]; pus=np.array([128,214,236])*lum+np.array([18,10,6])
save('septic',(j*(1-w)+pus*w).clip(0,255).astype(np.uint8))
# compression fracture: the picture showed a fracture line without wedging. The front of the body is compressed and the spine above tilts forward.
t=s[627:1254,45:560].astype(np.float32); H0,W0=t.shape[:2]; y0,y1=212,330   # fractured body
pad=90; yy,xx=np.mgrid[0:H0,0:W0].astype(np.float32); xa,xp=150.,330.; c=np.clip((xp-xx)/(xp-xa),-.35,1.45); drop=c*62   # mm of height lost in front (pixels)
h=(y1-y0)-drop; top=y0+drop; my=np.where(yy>=y1,yy,np.where(yy>=top,y0+(yy-top)*(y1-y0)/h,yy-drop))
save('vertebra',cv2.remap(t,xx,my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,255,255)).clip(0,255).astype(np.uint8)); save('vertebra_raw',t.astype(np.uint8))
s=rd('i-110-011.png'); save('cane',s[628:1235,170:475]); save('bulb',s[660:1210,755:1254])
s=rd('i-115-017.png'); save('kyphosis_as',s[516:1024,150:370]); save('foot',s[0:490,1060:1450])
s=rd('i-104-006.png'); print(s.shape); save('woman',s[478:1024,130:365])

s=rd('i-108-009.png'); save('tophus',s[627:1254,660:1215])
