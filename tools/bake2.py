import os, numpy as np, cv2, math, sys
from PIL import Image; from scipy import ndimage as ndi
SRC=sys.argv[1]+'/'; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/textures/')
def load(p,s): im=cv2.imread(SRC+p,cv2.IMREAD_COLOR); return cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255
def save(p,a,q=85,sub=2): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(OUT+p,quality=q,subsampling=sub,optimize=True)
def pack(name,c,n,r): save(name+'_c.jpg',c,84); save(name+'_n.jpg',np.dstack([n[...,0],n[...,1],r]),83,0)
def fbm(n,beta,seed,lo=1,hi=1e9,an=(1,1)):
    r=np.random.default_rng(seed); f=np.fft.fftfreq(n)*n; fx,fy=np.meshgrid(f*an[0],f*an[1]); k=np.hypot(fx,fy); k[0,0]=1; a=k**(-beta/2); a[(k<lo)|(k>hi)]=0; a[0,0]=0; v=np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))*a).real; v-=v.mean(); return v/v.std()
def nrm(h,s): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s; l=np.sqrt(dx*dx+dy*dy+1); return np.dstack([-dx/l*.5+.5,dy/l*.5+.5,1/l*.5+.5])
u=lambda x:(x-x.min())/(x.max()-x.min())
def flag():
    N=1024; r=np.random.default_rng(5); yy,xx=np.mgrid[0:N,0:N].astype(np.float32); wob=fbm(N,3.0,2)*3.2+fbm(N,2.0,3,20,200)*1.3; wob2=fbm(N,3.0,4)*3.2+fbm(N,2.0,5,20,200)*1.3; X=(xx+wob)%N; Y=(yy+wob2)%N
    d=np.full((N,N),99.,np.float32); idm=np.zeros((N,N),np.int32); y=0; k=0; rows=[]; hs=np.array([118,136,104,150,124,112,146,134]); hs=np.round(hs*N/hs.sum()).astype(int); hs[-1]=N-hs[:-1].sum()
    for h in hs:
        w=[]; 
        while sum(w)<N-90: w.append(int(r.integers(130,290)))
        w=np.round(np.array(w)*N/sum(w)).astype(int); w[-1]=N-w[:-1].sum(); x=int(r.integers(0,200))
        for q in w:
            ax=np.minimum((X-x)%N,(x+q-X)%N); ins=((X-x)%N)<q; ay=np.minimum(Y-y,y+h-Y); m=ins&(Y>=y)&(Y<y+h); cr=14; dd=np.where((ax<cr)&(ay<cr),cr-np.hypot(cr-ax,cr-ay),np.minimum(ax,ay)); d[m]=dd[m]; idm[m]=k; k+=1; x+=q
        y+=h
    tint=r.uniform(.72,1.12,(k,1))*(1+r.uniform(-.05,.05,(k,3))); lift=r.uniform(-.10,.10,k); tx=r.uniform(-.0011,.0011,k); ty=r.uniform(-.0011,.0011,k); cx=ndi.center_of_mass(np.ones_like(d),idm,range(k)); cx=np.array(cx)
    c=load('rock_05_2k_jpg/rock_05_diff_2k.jpg',N); g=c.mean(2,keepdims=True); c=(g*.72+c*.28); c=(c-c.mean())*1.05+c.mean(); prof=np.clip((d-3.2)/13,0,1)**.55; h=prof*.62+lift[idm]*prof+(tx[idm]*(xx-cx[idm][...,1])+ty[idm]*(yy-cx[idm][...,0]))*prof+u(ndi.gaussian_filter(g[...,0],1.0,mode='wrap'))*.10+fbm(N,2.4,8)*.012
    crack=np.abs(fbm(N,2.6,9,3))<.022; crack&=(fbm(N,3,10)>.55); h-=ndi.gaussian_filter(crack.astype(np.float32),.9,mode='wrap')*.12; worn=ndi.gaussian_filter(u(fbm(N,3,11)),4,mode='wrap')
    col=c*tint[idm]*(.42+.62*prof)[...,None]*(.80+.34*worn)[...,None]; col*=1-.5*ndi.gaussian_filter(crack.astype(np.float32),1.1,mode='wrap')[...,None]; ro=np.clip(.80-.30*worn*prof+.12*(1-prof)+fbm(N,1.5,12)*.03,.2,1); pack('flag',col*.95,nrm(ndi.gaussian_filter(h,.8,mode='wrap'),9),ro)
def metal():
    N=512; c=load('Metal009_2K-JPG/Metal009_2K_Color.jpg',N); n=load('Metal009_2K-JPG/Metal009_2K_Normal.jpg',N); r=load('Metal009_2K-JPG/Metal009_2K_Roughness.jpg',N)[...,0]; pack('metal',c,n,r)
def fabric():
    N=1024; c=load('Fabric026_2K-JPG/Fabric026_2K_Color.jpg',N); n=load('Fabric026_2K-JPG/Fabric026_2K_Normal.jpg',N); r=load('Fabric026_2K-JPG/Fabric026_2K_Roughness.jpg',N)[...,0]; pack('fabric',c,n,r); print('fabric mean',c.mean((0,1)))
for k in sys.argv[1:]: globals()[k]()
