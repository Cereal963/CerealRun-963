from vol import *
# left hand, palm down, thumb at +x. 1 unit = 10 cm. Forearm runs back along +z, fingers forward along -z.
lo,hi,h=[-1.05,-1.25,-2.0],[1.15,1.0,3.9],.0155
FING=[(.315,-.93,(.44,.27,.22),.098,.10),(.105,-1.0,(.48,.30,.23),.102,.02),(-.105,-.97,(.45,.28,.22),.098,-.05),(-.295,-.86,(.36,.22,.19),.086,-.13)]
CURL=(.42,.86,.62)
def chain(x,z,l,sp):
    p=np.array([x,.02,z]); a=0.; o=[p]
    for q,c in zip(l,CURL): a+=c; d=np.array([math.sin(sp)*math.cos(a),-math.sin(a),-math.cos(a)*math.cos(sp)]); p=p+d*q; o.append(p)
    return o
TH=[np.array(p) for p in((.30,-.08,-.22),(.53,-.20,-.52),(.58,-.33,-.84),(.50,-.45,-1.09))]
G=Vol(lo,hi,h); G.ell((0,-.02,-.50),(.44,.185,.56)); G.ell((.24,-.10,-.36),(.24,.20,.36),k=.10); G.ell((-.22,-.10,-.40),(.22,.18,.40),k=.10); G.tube([(0,0,-.1),(0,.01,.5),(0,.02,1.4)],[.265,.285,.36],.12)
for x,z,l,r,sp in FING:
    c=chain(x,z,l,sp); G.tube([(x*.8,-.01,-.55),c[0]],[.12,r*1.10],.06)
    for i in range(3): a,b=c[i],c[i+1]; G.tube([a,(a+b)/2,b],[r*(1.10-.04*i),r*(.93-.04*i),r*(1.02-.05*i)],.022)
G.tube(TH,[.17,.135,.118,.10],.07); base=G.F.copy()
G.F+=np.abs(G.noise(.10,3,(1.6,1,1)))*.0045+G.noise(.30,4)*.006
for x,z,l,r,sp in FING: # creases on the palm side of the joints
    c=chain(x,z,l,sp)
    for i in(1,2): G.torus(c[i],(r*1.0,.012,1),rot(sum(CURL[:i])+.4),.02,1)
x,y,z=G.ax()
def box_d(c,r,M): # signed distance to an oriented box on the whole grid
    M=np.asarray(M); X,Y,Z=x-c[0],y-c[1],z-c[2]; u=[M[0,i]*X+M[1,i]*Y+M[2,i]*Z for i in range(3)]; q=[np.abs(u[i])-r[i] for i in range(3)]; return (np.sqrt(np.maximum(q[0],0)**2+np.maximum(q[1],0)**2+np.maximum(q[2],0)**2)+np.minimum(np.maximum(q[0],np.maximum(q[1],q[2])),0)).astype(np.float32),u
S=Vol(lo,hi,h); 
def plate(c,r,M,off=.030,th=.017,flare=0.,rim=.010,k=.012):
    d,u=box_d(c,r,M); o=off+flare*(u[2]/r[2]); sh=np.abs(base-o)-th-rim*np.exp(-(np.minimum(np.abs(d),1)/.022)**2)*(d<0); a=sh; b=d; m=np.maximum(k-np.abs(a-b),0)/k; S.F=np.minimum(S.F,np.maximum(a,b)+m*m*k*.25).astype(np.float32)
for x0,z0,l,r,sp in FING:
    c=chain(x0,z0,l,sp); a=0
    for i in range(3):
        a+=CURL[i]; m=(c[i]+c[i+1])/2; M=rot(-a,-sp); n=M@np.array([0,1.,0]); nl=2 if i==0 else 1
        for q in range(nl): plate(m+n*r*.95+M@np.array([0,0,1.])*(l[i]*(.25-.5*q) if nl==2 else 0),(r*1.25,r*.95,l[i]/nl*.52),M,.030+.006*q,.015,.014)
    kn=c[0]; S.ell(kn+np.array([0,.085,.02]),(.082,.072,.10),k=.02); S.tube([kn+[0,.12,.05],kn+[0,.175,-.015]],[.03,.006],.02)
    S.ell(c[1]+np.array([0,.055,-.055]),(.074,.06,.074),k=.015)
for q in range(4): plate((0,.26,-.74+q*.215),(.42-.02*abs(q-1),.26,.135),rot(-.03),.034+.010*q,.017,.012)
for i in(1,2): m=(TH[i]+TH[i+1])/2 if i<3 else TH[i]; plate(m+[.07,.08,0],(.12,.10,.13),rot(.45,-.25,-.8),.032,.014,.012)
plate((.40,.02,-.32),(.16,.16,.17),rot(.35,-.4,-.7),.034,.015,.01)
# the cuff: overlapping flared lames with rolled rims
R=np.sqrt(((x)/1.06)**2+(y-.02)**2); cf=1e3
for a,b,r0,r1 in((-.10,.30,.300,.365),(.22,.62,.350,.430),(.54,1.62,.410,.630)):
    t=np.clip((z-a)/(b-a),0,1); rr=r0+(r1-r0)*t**1.25; d=np.maximum(np.abs(R-rr)*.93-.016,np.maximum(a-z,z-b)); rim=np.sqrt((R-(r1+.008))**2+(z-b+.012)**2)-.026; rg=np.sqrt((R-(rr+.012))**2*1.0+((z-a-(b-a)*.62))**2)-.016 if b>1 else 9.; d=np.minimum(np.minimum(d,rim),rg); cf=np.minimum(cf,d)
ridge_=np.sqrt((x)**2+(y-(.02+.41+.22*np.clip((z-.54)/1.08,0,1)**1.25))**2)-.022; cf=np.minimum(cf,np.maximum(ridge_,np.maximum(.58-z,z-1.58))); S.F=np.minimum(S.F,cf).astype(np.float32)
for i in range(9): a=i/9*6.283+.3; S.ell((math.cos(a)*.53*1.06,.02+math.sin(a)*.53,1.12),(.026,.026,.026),k=.008)
for sx in(-1,1): S.ell((sx*.35,.06,.10),(.04,.045,.045),k=.01)
n=S.noise(.55,9); S.F+=S.noise(.16,10)*.0022+np.clip(np.abs(S.noise(.42,12,(1,1,.35)))*-1+.035,0,1)*.06*np.clip(1-np.abs(S.F)/.02,0,1)+np.clip(S.noise(.11,14)-1.9,0,1)*.012
C=Vol(lo,hi,h); y0=-.02; t=np.clip((z-1.1)/2.8,0,1); rr=.43+.24*t; th=np.arctan2(x,y); w=np.sin(z*9.5+1.2*np.sin(th*2+1)+.8*np.sin(th+z*2))*.030+np.sin(z*17+2*np.sin(th*3))*.012+C.noise(.5,5,(1,1,.6))*.022; C.F=np.maximum((np.sqrt((x/1.05)**2+(y-y0)**2)-rr-w)*.8,1.05-z).astype(np.float32)
for zz,wd in((1.92,.085),(2.62,.075)):
    rs=.43+.24*(zz-1.1)/2.8+.040; b=np.maximum(np.abs(np.sqrt((x/1.05)**2+(y-y0)**2)-rs)-.026,np.abs(z-zz-.10*np.sin(th))-wd); C.F=np.minimum(C.F,b).astype(np.float32)
    C.torus((.10,y0+rs+.035,zz+.01),(.085,.018,1),rot(math.pi/2),.004); C.box((.10,y0+rs+.045,zz+.01),(.012,.014,.095),k=.004)
U=np.minimum(np.minimum(G.F,S.F),C.F); 
for V,nm,f in((G,'glove',5200),(S,'steel',15000),(C,'sleeve',4600)):
    own=V.F; V.bake(nm,f,.42)
