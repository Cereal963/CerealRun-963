import sys, numpy as np, cv2, math
from PIL import Image
from scipy import ndimage as ndi
SRC=sys.argv[1]; OUT=sys.argv[2]; N=1024
rng=np.random.default_rng(7)
def load(p,s=N):
    im=cv2.imread(SRC+'/'+p,cv2.IMREAD_COLOR); return cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255
def save(p,a,q=86,sub=2):
    Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(OUT+'/'+p,quality=q,subsampling=sub,optimize=True)
def pack(name,c,n,r): # normal xy + roughness in blue
    save(name+'_c.jpg',c,85); o=np.dstack([n[...,0],n[...,1],r]); save(name+'_n.jpg',o,84,0)
def fbm(n,beta,seed,lo=1,hi=1e9,aniso=(1,1)):
    r=np.random.default_rng(seed); f=np.fft.fftfreq(n)*n; fx,fy=np.meshgrid(f*aniso[0],f*aniso[1]); k=np.hypot(fx,fy); k[0,0]=1
    a=k**(-beta/2); a[(k<lo)|(k>hi)]=0; a[0,0]=0
    v=np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))*a).real; v-=v.mean(); return v/v.std()
def nrm(h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s
    l=np.sqrt(dx*dx+dy*dy+1); return np.dstack([-dx/l*.5+.5,dy/l*.5+.5,1/l*.5+.5])
def u(x): return (x-x.min())/(x.max()-x.min())
g=lambda p,s=N: load(p,s)[...,0]
T=[('forest','forrest_ground_03_2k_jpg/forrest_ground_03_','diff','nor','rough','AO'),
   ('moss','mossy_rock_2k_jpg/mossy_rock_','diff','nor','rough','ao'),
   ('rock','rock_05_2k_jpg/rock_05_','diff','nor','rough','ao'),
   ('sandstone','sandstone_cracks_2k_jpg/sandstone_cracks_','diff','nor','rough','AO'),
   ('bark','bark_brown_02_2k_jpg/bark_brown_02_','diff','nor','rough','ao'),
   ('planks','brown_planks_04_2k_jpg/brown_planks_04_','diff','nor','rough','ao'),
   ('grass','aerial_grass_rock_2k_jpg/aerial_grass_rock_','diff','nor','rough','ao')]
for n,p,d,no,r,a in T:
    c=load(p+d+'_2k.jpg')*(g(p+a+'_2k.jpg')[...,None]**.8)
    if n=='grass': # pull the acid yellow toward damp green
        c=c@np.array([[.62,.16,.06],[.34,.80,.30],[.0,.04,.5]],np.float32)
    pack(n,c,load(p+no+'_2k.jpg'),g(p+r+'_2k.jpg'))
# ---- jungle litter: scanned floor + stamped leaves
c=load('forrest_ground_03_2k_jpg/forrest_ground_03_diff_2k.jpg')*np.array([.52,.50,.42]); h=u(c.mean(2))*.25
cb=np.pad(c,((0,0),(0,0),(0,0))); 
for i in range(900):
    s=rng.uniform(14,46); w=s*rng.uniform(.28,.45); ang=rng.uniform(0,math.pi*2); cx,cy=rng.integers(0,N,2); R=int(s)+2
    yy,xx=np.mgrid[-R:R+1,-R:R+1]; X=(xx*math.cos(ang)+yy*math.sin(ang))/s; Y=(-xx*math.sin(ang)+yy*math.cos(ang))/w
    prof=np.clip(1-X**2,0,1)**.8*(1-.25*X); m=np.clip((prof-np.abs(Y))*w/1.6,0,1); vein=np.clip(1-np.abs(Y)*w/1.5,0,1)*.35+.12*(np.abs(((X*7-np.abs(Y)*1.8)%1)-.5)<.09)
    col=np.array([[.36,.23,.10],[.45,.31,.13],[.24,.15,.08],[.23,.29,.10],[.16,.24,.08],[.50,.38,.17]][rng.integers(6)])*rng.uniform(.6,1.15)
    shade=(.78+.3*Y*rng.choice([-1,1])*.5+vein)[...,None]; iy=(yy+cy)%N; ix=(xx+cx)%N
    sh=np.clip(ndi.gaussian_filter(m,3)*.55,0,1)[...,None]; c[iy,ix]*=1-np.roll(sh,(2,2),(0,1))*(1-m[...,None])
    c[iy,ix]=c[iy,ix]*(1-m[...,None])+col*shade*m[...,None]; h[iy,ix]=np.where(m>.5,h[iy,ix].max()*.0+.35+i/900*.4+.12*(1-Y**2),h[iy,ix])
pack('litter',c,nrm(ndi.gaussian_filter(h,.8,mode='wrap'),5),np.clip(.82-.25*(h>.36)+.05*fbm(N,1,3),.3,1))
# ---- sand: wind ripples + grain
yy,xx=np.mgrid[0:N,0:N]/N; w1=fbm(N,3.4,11)*.020; w2=fbm(N,3.0,12)*.012
ph=(yy+w1+w2)*2*math.pi*22; rip=(np.sin(ph+.55*np.sin(ph)))*.5+.5; amp=u(ndi.gaussian_filter(fbm(N,3,13),6,mode='wrap'))*.75+.25
grain=fbm(N,.2,14); h=rip*amp*.9+u(fbm(N,2.6,15))*.7+grain*.012
c=np.array([.80,.585,.37])*(1+.13*(rip*amp-.4)+.045*grain+.06*fbm(N,2.4,16))[...,None]
pack('sand',c,nrm(h,5.5),np.clip(.86+.04*grain,.5,1))
# ---- regolith: rock scan greyed + craters
c=load('rock_05_2k_jpg/rock_05_diff_2k.jpg'); gl=c.mean(2,keepdims=True); c=(gl*.9+c*.1)*np.array([1.12,1.08,1.07]); h=u(ndi.gaussian_filter(gl[...,0],1,mode='wrap'))*.5+u(fbm(N,2.8,21))*1.4
for i in range(170):
    r=8+70*rng.random()**5; cx,cy=rng.integers(0,N,2); R=int(r*2); y,x=np.mgrid[-R:R+1,-R:R+1]; d=np.hypot(x,y)/r
    p=np.where(d<1,(d**2-1)*.9+.25*d**4,.25*np.exp(-((d-1)*3)**2))*r/70*np.clip((2-d)*4,0,1); iy=(y+cy)%N; ix=(x+cx)%N; h[iy,ix]+=p; c[iy,ix]*=(1+.22*np.clip(p,-1,1))[...,None]
pack('regolith',c,nrm(h,7),np.full((N,N),.93))
# ---- hull panels
h=np.ones((N,N),np.float32)*.5; c=np.ones((N,N,3),np.float32)*.42; ro=np.ones((N,N),np.float32)*.42; em=np.zeros((N,N),np.float32)
def split(x,y,w,hh,d):
    if d and (max(w,hh)>150 or rng.random()<.35) and max(w,hh)>70:
        t=rng.choice([.33,.5,.5,.67])
        if w>=hh: a=int(w*t); split(x,y,a,hh,d-1); split(x+a,y,w-a,hh,d-1)
        else: a=int(hh*t); split(x,y,w,a,d-1); split(x,y+a,w,hh-a,d-1)
        return
    v=rng.uniform(.75,1.2); lvl=rng.choice([.4,.5,.5,.6]); b=3; k=rng.random(); c[y:y+hh,x:x+w]*=v
    h[y:y+hh,x:x+w]=lvl-.45; h[y+b:y+hh-b,x+b:x+w-b]=lvl; ro[y:y+hh,x:x+w]=rng.uniform(.28,.6)
    if k<.17 and min(w,hh)>44:
        for j in range(y+12,y+hh-12,9): h[j:j+5,x+12:x+w-12]-=.28; c[j:j+5,x+12:x+w-12]*=.35
    elif k<.24 and min(w,hh)>40: c[y+b:y+hh-b,x+b:x+w-b]*=np.array([1.25,.62,.22])
    elif k<.32 and w>60: yy0=y+hh//2; em[yy0-2:yy0+3,x+14:x+w-14]=1; h[yy0-5:yy0+6,x+9:x+w-9]-=.2
    if min(w,hh)>50:
        for (ax,ay) in [(x+11,y+11),(x+w-12,y+11),(x+11,y+hh-12),(x+w-12,y+hh-12)]: cv2.circle(h,(int(ax),int(ay)),3,float(lvl+.22),-1); cv2.circle(c,(int(ax),int(ay)),3,(.25,.25,.25),-1)
for j in range(4):
    for i in range(4): split(i*256,j*256,256,256,4)
edge=np.abs(ndi.gaussian_filter(h,3,mode='wrap')-h); wear=np.clip(u(fbm(N,1.6,31))*1.5-.62,0,1)*np.clip(edge*9,0,1); grime=np.clip(fbm(N,2.2,32)*.13+fbm(N,1.8,33,aniso=(1,.12))*.08,-.35,.3)
c=c*(1+grime)[...,None]*(1-.5*np.clip(edge*3,0,1))[...,None]; c=c*(1-wear[...,None]*.8)+wear[...,None]*np.array([.62,.60,.57])*.8; ro=np.clip(ro-grime*.7+wear*-.15,.15,.9)
pack('hull',c,nrm(ndi.gaussian_filter(h,.7,mode='wrap'),2.6),ro); save('hull_e.jpg',np.clip(em+ndi.gaussian_filter(em,5)*.7,0,1),80)
# ---- water normals (two sums of directional spectrum) & noise
f=np.fft.fftfreq(512)*512; fx,fy=np.meshgrid(f,f); k=np.hypot(fx,fy); k[0,0]=1; a=k**-1.75*np.exp(-(2.2/k)**4)*np.exp(-(k/150)**2)*(.35+np.abs(fx/k*.35+fy/k*.94)**2)
hw=np.fft.ifft2(np.fft.fft2(rng.standard_normal((512,512)))*a).real; hw/=hw.std(); hw=hw+.18*hw*np.abs(hw); wn=nrm(hw,3.0); save('water_n.jpg',np.dstack([wn[...,0],wn[...,1],u(hw)]),92,0)
def worley(n,m,s):
    r=np.random.default_rng(s); p=r.random((m,2))*n; P=np.concatenate([p+[i*n,j*n] for i in(-1,0,1) for j in(-1,0,1)]); from scipy.spatial import cKDTree
    y,x=np.mgrid[0:n,0:n]; d,_=cKDTree(P).query(np.stack([x.ravel(),y.ravel()],1),k=2); return d.reshape(n,n,2)
eq=lambda v:(np.argsort(np.argsort(v.ravel())).reshape(v.shape)/v.size)
W=worley(512,220,4); W2=worley(512,900,5); save('noise.png',np.dstack([eq(fbm(512,3.2,41)),eq(fbm(512,2.3,42)),np.clip(u(W[...,1]-W[...,0])*.65+u(W2[...,1]-W2[...,0])*.35,0,1),eq(fbm(512,1.0,43))]))
# ---- foliage
SS=2
def canvas(w,h): return np.zeros((h*SS,w*SS,4),np.float32)
def poly(im,pts,col,a=1):
    p=(np.array(pts)*SS*8).astype(np.int32); cv2.fillPoly(im,[p],(*[float(x) for x in col],float(a)),cv2.LINE_AA,3)
def line(im,p,q,col,t): cv2.line(im,tuple(int(v*SS*8) for v in p),tuple(int(v*SS*8) for v in q),(*[float(x) for x in col],1.),max(1,int(t*SS)),cv2.LINE_AA,3)
def leaf(im,x,y,ang,L,W,col,vein=1.35,fold=.8,curve=.0):
    d=np.array([math.cos(ang),math.sin(ang)]); n=np.array([-d[1],d[0]]); t=np.linspace(0,1,14); pr=np.sin(np.pi*t**.75)**.85*(1-.3*t)
    mid=[np.array([x,y])+d*L*q+n*curve*L*q*q for q in t]; A=[m+n*W*p for m,p in zip(mid,pr)]; B=[m-n*W*p for m,p in zip(mid,pr)]
    poly(im,A+mid[::-1],np.array(col)*1.08); poly(im,B+mid[::-1],np.array(col)*fold)
    for i in range(len(mid)-2): line(im,mid[i],mid[i+1],np.array(col)*vein,max(.5,W*.05))
    if W>7:
        for i in range(2,12): 
            for s in(1,-1): line(im,mid[i],mid[min(i+2,13)]+n*s*W*pr[min(i+2,13)]*.92,np.array(col)*(1.2 if s>0 else .98),.5)
def fin(im,name,q=84):
    a=im[...,3:4]; rgb=im[...,:3]; av=(rgb*a).sum((0,1))/a.sum(); b=rgb*a; bl=b.copy(); w=a.copy()
    for s in(2,6,18): bl+=np.dstack([ndi.gaussian_filter(b[...,i],s) for i in range(3)])*.02*(1-a); w+=ndi.gaussian_filter(a[...,0],s)[...,None]*.02*(1-a)
    rgb=np.where(w>1e-4,bl/np.maximum(w,1e-4),av); o=np.dstack([rgb,a]); o=cv2.resize(o,(im.shape[1]//SS,im.shape[0]//SS),interpolation=cv2.INTER_AREA)
    Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save(OUT+'/'+name,quality=q,alpha_quality=88,method=6)
gr=lambda:np.array([.17,.30,.065])*rng.uniform(.65,1.4)*np.array([rng.uniform(.75,1.35),1,rng.uniform(.6,1.4)])
im=canvas(256,1024) # fern (base at the bottom)
for i in range(46):
    t=i/45; y=1000-t*975; L=118*math.sin(math.pi*min(1,(t*.93+.09))**.8)**.8+4
    for s in(-1,1):
        base=gr()*.9; a=(-math.pi/2)+s*(1.25-.35*t); tip=np.array([128+math.cos(a)*L,y+math.sin(a)*L]); 
        for j in range(15):
            q=j/14; p=np.array([128,y])*(1-q)+tip*q; l=17*(1-q)**.7+3
            for e in(-1,1): leaf(im,p[0],p[1],a+e*1.05,l,l*.27,base*(1.1 if e>0 else .85))
line(im,(128,1023),(128,30),(.24,.25,.09),3); fin(im,'fern.webp')
im=canvas(384,1024) # broad banana-like leaf, torn
L=lambda t:170*math.sin(math.pi*min(1,t*.94+.05))**.55
for s in(-1,1):
    n=74
    for i in range(n):
        t=i/n; t2=(i+1.25)/n; gap=rng.random()<.10; cc=np.array([.20,.37,.075])*(.82+.2*math.sin(i*2.1))*rng.uniform(.9,1.08)*(1.12 if s>0 else .84); y=1000-960*t; y2=1000-960*t2
        r=L(t)*(rng.uniform(.8,.97) if gap else 1); poly(im,[(192,y),(192,y2),(192+s*L(min(1,t2)),y2-46),(192+s*r,y-46+(9 if gap else 0))],cc)
        line(im,(192,y),(192+s*r,y-46),cc*1.22,.6)
line(im,(192,1023),(192,40),(.42,.50,.18),6); fin(im,'broad.webp')
im=canvas(512,1024) # palm frond
for i in range(62):
    t=i/61; y=1005-t*960; Lp=235*math.sin(math.pi*min(1,t*.86+.12))**.6
    for s in(-1,1):
        a=-math.pi/2+s*(1.18-.75*t+rng.uniform(-.07,.07)); leaf(im,256,y,a,Lp*rng.uniform(.86,1.05),6.2,np.array([.25,.34,.09])*rng.uniform(.75,1.25),curve=-s*.10)
line(im,(256,1023),(256,60),(.42,.38,.16),5); fin(im,'palm.webp')
im=canvas(1024,1024) # canopy branch cluster
def br(x,y,a,l,d):
    q=(x+math.cos(a)*l,y+math.sin(a)*l); line(im,(x,y),q,(.13,.10,.06),1.5+d*1.8)
    if d: 
        for _ in range(3): br(*q,a+rng.uniform(-.85,.85),l*rng.uniform(.6,.9),d-1)
    LV.append((x,y,q,a))
LV=[]; 
for k in range(6): br(512,560,k*math.pi/3+rng.uniform(-.3,.3),145,2)
J=[]
for x,y,q,a in LV:
    for _ in range(13): t=rng.random(); J.append((x+(q[0]-x)*t+rng.uniform(-16,16),y+(q[1]-y)*t+rng.uniform(-16,16),a+rng.uniform(-1.5,1.5)))
J=[j for j in J if 70<j[0]<950 and 70<j[1]<950]; rng.shuffle(J)
for i,(x,y,a) in enumerate(J): leaf(im,x,y,a,rng.uniform(34,66),rng.uniform(9,17),gr()*(.55+.65*i/len(J)))
fin(im,'canopy.webp',80)
im=canvas(256,1024) # hanging vine
x=128
for i in range(128): 
    y=i*8; x2=128+22*math.sin(i*.13)+10*math.sin(i*.37); line(im,(x,y),(x2,y+8),(.15,.12,.06),2.6); x=x2
    for _ in range(2): leaf(im,x,y,math.pi/2+rng.uniform(-1.6,1.6),rng.uniform(20,44),rng.uniform(6,11),gr())
fin(im,'vine.webp')
im=canvas(512,512) # dry shrub
def tw(x,y,a,l,d):
    q=(x+math.cos(a)*l,y+math.sin(a)*l); line(im,(x,y),q,np.array([.40,.30,.18])*rng.uniform(.6,1.2),.7+d*.55)
    if d: 
        for _ in range(3): tw(*q,a+rng.uniform(-.7,.7),l*rng.uniform(.62,.9),d-1)
    else: leaf(im,*q,a,rng.uniform(5,12),2,np.array([.42,.40,.20])*rng.uniform(.7,1.2))
for k in range(9): tw(256,508,-math.pi/2+(k-4)*.24,rng.uniform(70,105),4)
fin(im,'shrub.webp')
im=canvas(1024,1024) # giant water lily pad (top)
yy,xx=np.mgrid[0:1024*SS,0:1024*SS]/(512*SS)-1; r=np.hypot(xx,yy); th=np.arctan2(yy,xx); notch=np.abs(th)<.07*np.clip(r*1.5,0,1)
rad=np.abs(((th/(2*math.pi)*22+.5)%1)-.5); vein=np.exp(-(rad*r*30)**2)+.6*np.exp(-(((rad*2-.5)*r*12))**2)*(r>.45); no=cv2.resize(fbm(512,2.2,55).astype(np.float32),r.shape[::-1])
cc=np.array([.17,.33,.09])*(1+.10*no-.12*r)[...,None]+vein[...,None]*np.array([.10,.12,.03]); red=np.clip((r-.90)*14,0,1)[...,None]; cc=cc*(1-red*.7)+red*.7*np.array([.38,.13,.10])
al=((r<.985)&~notch).astype(np.float32); fin(np.dstack([cc,al]).astype(np.float32),'lily.webp')
