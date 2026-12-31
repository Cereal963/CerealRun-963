# Signed-distance sculpting: smooth-blended volumes -> marching cubes -> decimate -> bake occlusion and edge wear per vertex.
import numpy as np, json, base64, time, math
from numba import njit, prange
from scipy import ndimage as ndi
from skimage import measure
from scipy.spatial import cKDTree
import fast_simplification as fs
import os
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/models/')

@njit(fastmath=True)
def _smin(a,b,k):
    if k<=0: return min(a,b)
    h=max(k-abs(a-b),0.)/k; return min(a,b)-h*h*k*.25
@njit(fastmath=True)
def _op(f,d,k,op): # 0 union, 1 subtract, 2 intersect
    if op==0: return _smin(f,d,k)
    if op==1: return -_smin(-f,d,k)
    return -_smin(-f,-d,k)
@njit(parallel=True,fastmath=True)
def _tube(F,lo,h,b,P,R,k,op):
    n=len(P)
    for i in prange(b[0],b[1]):
        x=lo[0]+i*h
        for j in range(b[2],b[3]):
            y=lo[1]+j*h
            for q in range(b[4],b[5]):
                z=lo[2]+q*h; m=1e9
                for s in range(n-1):
                    ax,ay,az=P[s,0],P[s,1],P[s,2]; bx,by,bz=P[s+1,0]-ax,P[s+1,1]-ay,P[s+1,2]-az; px,py,pz=x-ax,y-ay,z-az
                    t=(px*bx+py*by+pz*bz)/(bx*bx+by*by+bz*bz+1e-12); t=min(1.,max(0.,t)); dx,dy,dz=px-bx*t,py-by*t,pz-bz*t
                    d=math.sqrt(dx*dx+dy*dy+dz*dz)-(R[s]+(R[s+1]-R[s])*t)
                    if d<m: m=d
                F[i,j,q]=_op(F[i,j,q],m,k,op)
@njit(parallel=True,fastmath=True)
def _prim(F,lo,h,b,c,M,r,kind,rd,k,op):
    for i in prange(b[0],b[1]):
        for j in range(b[2],b[3]):
            for q in range(b[4],b[5]):
                x,y,z=lo[0]+i*h-c[0],lo[1]+j*h-c[1],lo[2]+q*h-c[2]
                u=M[0,0]*x+M[1,0]*y+M[2,0]*z; v=M[0,1]*x+M[1,1]*y+M[2,1]*z; w=M[0,2]*x+M[1,2]*y+M[2,2]*z
                if kind==0: # ellipsoid
                    a=math.sqrt((u/r[0])**2+(v/r[1])**2+(w/r[2])**2); g=math.sqrt((u/r[0]**2)**2+(v/r[1]**2)**2+(w/r[2]**2)**2)+1e-9; d=a*(a-1.)/g
                elif kind==1: # rounded box
                    e0,e1,e2=abs(u)-r[0]+rd,abs(v)-r[1]+rd,abs(w)-r[2]+rd; d=math.sqrt(max(e0,0.)**2+max(e1,0.)**2+max(e2,0.)**2)+min(max(e0,max(e1,e2)),0.)-rd
                elif kind==2: # torus in the uv plane, r=(R, r, squash)
                    d=math.sqrt((math.sqrt(u*u+v*v)-r[0])**2+(w/r[2])**2)-r[1]
                elif kind==3: # cylinder along v
                    e0,e1=math.sqrt(u*u+w*w)-r[0]+rd,abs(v)-r[1]+rd; d=math.sqrt(max(e0,0.)**2+max(e1,0.)**2)+min(max(e0,e1),0.)-rd
                else: # pointed (gothic) arch prism: opening half width r0, springing height r1, half depth r2
                    a=abs(u); R=r[0]*1.7
                    if v<r[1]: d2=max(a-r[0],-v)
                    else: d2=math.sqrt((a+R-r[0])**2+(v-r[1])**2)-R
                    d=max(d2,abs(w)-r[2])
                F[i,j,q]=_op(F[i,j,q],d,k,op)
def rot(rx=0,ry=0,rz=0):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
def spline(P,n=24,R=None):
    P=np.asarray(P,float); t=np.linspace(0,len(P)-1,n); Q=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]); o=[]
    for u in t:
        i=min(int(u),len(P)-2); f=u-i; a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]; o.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    o=np.array(o)
    if R is None: return o
    return o,np.interp(t,np.arange(len(P)),R)
class Vol:
    def __init__(s,lo,hi,h,fill=1e3):
        s.lo=np.array(lo,np.float64); s.h=h; s.n=(np.ceil((np.array(hi,float)-s.lo)/h).astype(int)+1); s.F=np.full(s.n,fill,np.float32); s.size=np.array(hi,float)-s.lo; s.t=time.time(); print('grid',s.n,round(s.F.size/1e6,1),'M')
    def ax(s): return [ (s.lo[i]+np.arange(s.n[i])*s.h).astype(np.float32).reshape([-1 if j==i else 1 for j in range(3)]) for i in range(3)]
    def _b(s,lo,hi):
        a=np.clip(np.floor((np.array(lo)-s.lo)/s.h).astype(int),0,s.n); b=np.clip(np.ceil((np.array(hi)-s.lo)/s.h).astype(int)+1,0,s.n); return np.array([a[0],b[0],a[1],b[1],a[2],b[2]])
    def tube(s,P,R,k=0.,op=0,m=None):
        P=np.asarray(P,float); R=np.broadcast_to(np.asarray(R,float),(len(P),)).astype(float).copy(); m=m if m is not None else max(k*1.2,s.h*3)+R.max()*.8; b=s._b((P-R[:,None]).min(0)-m,(P+R[:,None]).max(0)+m); _tube(s.F,s.lo,s.h,b,P,R,float(k),op); return s
    def prim(s,kind,c,r,M=None,k=0.,op=0,rd=0.,m=None):
        M=np.eye(3) if M is None else M; r=np.array(r,float); e=np.array([r[0]+r[1],r[0]+r[1],r[1]*r[2]]) if kind==2 else (np.array([r[0],r[1],r[0]]) if kind==3 else (np.array([r[0],(r[1]+r[0]*2.2),r[2]]) if kind==4 else r)); ext=np.abs(M)@e; m=m if m is not None else max(k*1.2,s.h*3)+e.max()*.35
        c=np.array(c,float); _prim(s.F,s.lo,s.h,s._b(c-ext-m,c+ext+m),c,np.asarray(M,float),r,kind,float(rd),float(k),op); return s
    def ell(s,c,r,M=None,k=0.,op=0): return s.prim(0,c,r,M,k,op)
    def box(s,c,r,M=None,k=0.,op=0,rd=0.): return s.prim(1,c,r,M,k,op,rd)
    def torus(s,c,r,M=None,k=0.,op=0): return s.prim(2,c,r,M,k,op)
    def cyl(s,c,r,M=None,k=0.,op=0,rd=0.): return s.prim(3,c,[r[0],r[1],0],M,k,op,rd)
    def gothic(s,c,r,M=None,k=0.,op=0): return s.prim(4,c,r,M,k,op)
    def noise(s,size,seed,aniso=(1,1,1)):
        r=np.random.default_rng(seed); size=np.array([size*a for a in aniso]); g=np.ceil(s.size/size).astype(int)+4; L=r.standard_normal(g).astype(np.float32); L=ndi.spline_filter(L,order=3).astype(np.float32)
        c=[((np.arange(s.n[i])*s.h)/size[i]+1.5) for i in range(3)]; # separable cubic B-spline upsample
        A=L
        for i in range(3):
            u=c[i]; j=np.floor(u).astype(int); f=(u-j).astype(np.float32); w=[(1-f)**3/6,(3*f**3-6*f**2+4)/6,(-3*f**3+3*f**2+3*f+1)/6,f**3/6]; sh=[1,1,1]; sh[i]=-1; A=sum(np.take(A,np.clip(j-1+q,0,A.shape[i]-1),axis=i)*w[q].reshape(sh) for q in range(4))
        return (A/ (A.std()+1e-6)).astype(np.float32)
    def fbm(s,size,seed,o=3,gain=.5,aniso=(1,1,1)): return sum(gain**i*s.noise(size/2.03**i,seed+i*17,aniso) for i in range(o))
    def near(s,d): return np.clip(1-np.abs(s.F)/d,0,1)
    def cut_below(s,y): s.F=np.maximum(s.F,(y-s.ax()[1])); return s
    def bake(s,name,faces,ao=None,keep=1,color=None,hard=0):
        F=s.F; F[[0,-1],:,:]=np.maximum(F[[0,-1],:,:],s.h); F[:,[0,-1],:]=np.maximum(F[:,[0,-1],:],s.h); F[:,:,[0,-1]]=np.maximum(F[:,:,[0,-1]],s.h); F=np.clip(F,-1e3,1e3)
        v,f,_,_=measure.marching_cubes(F,0.,spacing=(s.h,)*3); v=v.astype(np.float32)
        if keep: # drop crumbs
            from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
            n=len(v); e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); _,lab=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)),directed=False); cnt=np.bincount(lab); ok=cnt>max(60,cnt.max()*.004); f=f[ok[lab[f[:,0]]]]
        a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; 
        if (np.einsum('ij,ij->i',a,np.cross(b,c))).sum()<0: f=f[:,::-1]
        n0=len(f)
        for ag in (3,5,8):
            if len(f)>faces*1.05: v,f=fs.simplify(v.astype(np.float32),f.astype(np.int64),target_count=faces,agg=ag)
        used=np.unique(f); re=np.full(len(v),-1); re[used]=np.arange(len(used)); v=v[used]; f=re[f]; G=v/s.h
        S=lambda p: ndi.map_coordinates(F,p.T,order=1,mode='nearest'); e=1.0; N=np.stack([S(G+np.eye(3)[i]*e)-S(G-np.eye(3)[i]*e) for i in range(3)],1); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        ao=ao or s.size.max()*.10; gi=2.39996; nd=18; vis=np.zeros(len(v)); T=np.where(np.abs(N[:,:1])<.8,[[1,0,0]],[[0,1,0]]); T=np.cross(N,T); T/=np.linalg.norm(T,axis=1,keepdims=True); B=np.cross(N,T)
        for i in range(nd):
            z=math.sqrt((i+.5)/nd)*.97+.03; r=math.sqrt(max(0,1-z*z)); D=N*z+(T*math.cos(i*gi)+B*math.sin(i*gi))*r; m=np.ones(len(v))
            for q in (.06,.14,.3,.6,1.): d=ao*q; m=np.minimum(m,np.clip(S(G+N*1.2+D*d/s.h)/(d*.42),0,1))
            vis+=m
        vis/=nd; cv=np.clip(.5+(S(G+N*2.2)+S(G-N*2.2))/(s.h*2.2)*-1.1,0,1)
        if hard: # crisp edges: a corner only averages faces that lie nearly in its own plane
            fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); ar=np.linalg.norm(fn,axis=1); fu=fn/(ar[:,None]+1e-12); inc=[[] for _ in range(len(v))]
            for i,t3 in enumerate(f):
                for q in t3: inc[q].append(i)
            ch=math.cos(math.radians(hard)); key={}; V2=[];N2=[];vi=[];F2=np.zeros_like(f)
            for i,t3 in enumerate(f):
                for j,q in enumerate(t3):
                    I2=[w for w in inc[q] if fu[w]@fu[i]>ch]; m=(fu[I2]*ar[I2,None]).sum(0); m/=np.linalg.norm(m)+1e-12; kk=(int(q),*np.round(m*24).astype(int))
                    if kk not in key: key[kk]=len(V2); V2.append(v[q]); N2.append(m); vi.append(q)
                    F2[i,j]=key[kk]
            v=np.array(V2,np.float32); N=np.array(N2); vis=vis[vi]; cv=cv[vi]; f=F2
        v=v+s.lo; lo,hi=v.min(0),v.max(0); q=np.round((v-lo)/(hi-lo)*65535).astype(np.uint16); I=f.astype(np.uint16 if len(v)<65536 else np.uint32); b64=lambda x: base64.b64encode(x.tobytes()).decode()
        o=dict(n=len(v),m=len(f)*3,lo=[round(float(x),4) for x in lo],hi=[round(float(x),4) for x in hi],p=b64(q),q=b64(np.round(N*127).astype(np.int8)),a=b64(np.stack([np.round(vis*255),np.round(cv*255)],1).astype(np.uint8)),i=b64(I)); t=json.dumps(o,separators=(',',':')); open(OUT+name+'.json','w').write(t)
        print(name,'faces',n0,'->',len(f),'verts',len(v),'kb',len(t)//1024,'ao',round(vis.mean(),2),'box',lo.round(2),hi.round(2),'t',round(time.time()-s.t,1)); return v,f
# ---- a long-fingered hand. Local frame: wrist at origin, fingers along +y, palm faces +z, thumb on +x
def hand(vol,M,o,s=1.,curl=(.35,.4,.35,.3),spread=.16,long=1.,thumb=(.7,.5,.3),k=.10,bony=.35,nails=True,fore=None,side=1):
    M=np.asarray(M,float)*s; o=np.array(o,float); T=lambda p: o+M@(np.array(p,float)*[side,1,1])
    tb=lambda P,R,kk=k,op=0: vol.tube([T(p) for p in P],np.array(R)*s,kk*s,op)
    tb([(0,-.15,0),(0,.35,0)],[.30,.34]); tb([(-.28,.25,0),(-.36,.92,0)],[.19,.17]); tb([(-.10,.2,0),(-.13,1.02,0)],[.20,.18]); tb([(.10,.2,0),(.11,1.03,0)],[.20,.18]); tb([(.28,.25,0),(.34,.95,0)],[.19,.175])
    if fore: tb([(0,-.1,0),(0,-fore*.5,-.05),(0,-fore,-.12)],[.29,.31,.42],.2)
    for i,(x,y,l) in enumerate([(.36,.98,.86),(.12,1.06,1.0),(-.13,1.04,.95),(-.37,.94,.76)]):
        sp=(x/.36)*spread; p=np.array([x,y,0.]); a=0.; r=.135-.012*(i==3)-.008*(i==0); L=l*long
        for j,(f,c) in enumerate(zip((.42,.30,.24,.18),curl)):
            a+=c*(1+.12*math.sin(i*2.1+j)); d=np.array([math.sin(sp)*math.cos(a),math.cos(sp)*math.cos(a),math.sin(a)]); q=p+d*f*L; r2=r*.86; m=(p+q)/2
            tb([p,m,q],[r*(1+bony*.35),r*(1-bony*.35),r2*(1+bony*.30)],k*.35)
            if j==3 and nails: e=q+d*f*L*.75+np.array([0,0,.05]); tb([p+(q-p)*.55,q,e],[r*.75,r*.55,.012],.02)
            p=q; r=r2
        if bony: tb([(x*.75,.05,-.17),(x,y-.02,-.12)],[.05,.075],.09)
    p=np.array([.26,.22,.06]); a=0.; base=np.array([.80,.55,.25]); r=.17
    for j,(f,c) in enumerate(zip((.46,.36,.30),thumb)):
        a+=c; d=np.array([.72*math.cos(a*.5),.62,math.sin(a)*.8]); d/=np.linalg.norm(d); q=p+d*f*long; tb([p,(p+q)/2,q],[r*1.12,r*.88,r*.92],k*.5)
        if j==2 and nails: tb([p+(q-p)*.5,q,q+d*.2],[r*.7,r*.5,.012],.02)
        p=q; r*=.84
# ---- crisp boarded things: every board is its own chamfered box, and only the occlusion comes from the volume
def boards(name,B,h=.014,ao=.22,pad=.12):
    """B: list of (centre, half sizes, rotation or None, chamfer, longest edge of a facet)"""
    P=[];Nn=[];F=[]; ext=[]
    for c,r,M,b,sg in B:
        M=np.eye(3) if M is None else np.asarray(M,float); c=np.array(c,float); r=np.array(r,float); b=min(b,*(r*.45)); ext+= [c+np.abs(M)@r, c-np.abs(M)@r]
        def quad(pts,n,nu=1,nv=1): # pts: 4 corners in order
            o=len(P); p0,p1,p2,p3=[np.array(q,float) for q in pts]
            for j in range(nv+1):
                for i in range(nu+1): u,v=i/nu,j/nv; P.append(c+M@((p0*(1-u)+p1*u)*(1-v)+(p3*(1-u)+p2*u)*v)); Nn.append(M@n)
            flip=np.dot(np.cross(p1-p0,p3-p0),n)<0
            for j in range(nv):
                for i in range(nu):
                    a=o+j*(nu+1)+i; q=[(a,a+1,a+nu+2),(a,a+nu+2,a+nu+1)]; F.extend([(x,z,y) for x,y,z in q] if flip else q)
        for ax in range(3):
            t,w=(ax+1)%3,(ax+2)%3
            for s in(-1,1):
                n=np.zeros(3); n[ax]=s; C=[]
                for a,e in((-1,-1),(1,-1),(1,1),(-1,1)): p=np.zeros(3); p[ax]=s*r[ax]; p[t]=a*(r[t]-b); p[w]=e*(r[w]-b); C.append(p)
                quad(C,n,max(1,int(np.ceil(2*r[t]/sg))),max(1,int(np.ceil(2*r[w]/sg))))
            for st in(-1,1):
                for sw in(-1,1): # the chamfer that runs along ax
                    n=np.zeros(3); n[t]=st; n[w]=sw; n/=np.linalg.norm(n); C=[]
                    for a,q in((-1,0),(1,0),(1,1),(-1,1)): p=np.zeros(3); p[ax]=a*(r[ax]-b); p[t]=st*(r[t]-(b if q else 0)); p[w]=sw*(r[w]-(0 if q else b)); C.append(p)
                    quad(C,n,max(1,int(np.ceil(2*r[ax]/sg))),1)
        for sx in(-1,1):
            for sy in(-1,1):
                for sz in(-1,1): s=np.array([sx,sy,sz],float); o=len(P); T=[r*s-np.array([0,b,b])*s,r*s-np.array([b,0,b])*s,r*s-np.array([b,b,0])*s]; [ (P.append(c+M@q),Nn.append(M@(s/3**.5))) for q in T]; F.append((o,o+1,o+2) if sx*sy*sz>0 else (o,o+2,o+1))
    ext=np.array(ext); V=Vol(ext.min(0)-pad,ext.max(0)+pad,h)
    for c,r,M,b,sg in B: V.box(c,r,M,0)
    v=np.array(P,np.float32); N=np.array(Nn); f=np.array(F); G=(v-V.lo)/V.h; S=lambda p: ndi.map_coordinates(V.F,p.T,order=1,mode='nearest'); gi=2.39996; nd=20; vis=np.zeros(len(v)); T=np.where(np.abs(N[:,:1])<.8,[[1,0,0]],[[0,1,0]]); T=np.cross(N,T); T/=np.linalg.norm(T,axis=1,keepdims=True); Bn=np.cross(N,T)
    for i in range(nd):
        z=math.sqrt((i+.5)/nd)*.97+.03; r=math.sqrt(max(0,1-z*z)); D=N*z+(T*math.cos(i*gi)+Bn*math.sin(i*gi))*r; m=np.ones(len(v))
        for q in(.08,.18,.35,.65,1.): d=ao*q; m=np.minimum(m,np.clip(S(G+(N*1.4*V.h+D*d)/V.h)/(d*.42),0,1))
        vis+=m
    vis/=nd; g=np.random.default_rng(len(B)); own=np.zeros(len(v)); ch=(np.abs(N).max(1)<.98); cv=np.where(ch,.78,.5); buried=S(G+N*1.0)<-.2*V.h; ok=~(buried[f].all(1)); f=f[ok]; u=np.unique(f); re=np.full(len(v),-1); re[u]=np.arange(len(u)); v=v[u]; N=N[u]; vis=vis[u]; cv=cv[u]; f=re[f]
    def pack(v,N,f,vis,cv):
        lo,hi=v.min(0),v.max(0); q=np.round((v-lo)/(hi-lo)*65535).astype(np.uint16); I=f.astype(np.uint16 if len(v)<65536 else np.uint32); b64=lambda x: base64.b64encode(x.tobytes()).decode()
        return dict(n=len(v),m=len(f)*3,lo=[round(float(x),4) for x in lo],hi=[round(float(x),4) for x in hi],p=b64(q),q=b64(np.round(N*127).astype(np.int8)),a=b64(np.stack([np.round(vis*255),np.round(cv*255)],1).astype(np.uint8)),i=b64(I))
    t=json.dumps(pack(v,N,f,vis,cv),separators=(',',':')); open(OUT+name+'.json','w').write(t); tree=cKDTree(v)
    P2=[];N2=[];F2=[] # the copy for distance: plain boxes, nails left out, buried faces dropped
    for c,r,M,b,sg in B:
        M=np.eye(3) if M is None else np.asarray(M,float); c=np.array(c,float); r=np.array(r,float)
        if np.sort(r)[1]<.02: continue
        for ax in range(3):
            t1,t2=(ax+1)%3,(ax+2)%3
            for s1 in(-1,1):
                n=np.zeros(3); n[ax]=s1; ctr=[]
                for e1 in(-.6,0,.6):
                    for e2 in(-.6,0,.6): p=np.zeros(3); p[ax]=s1*r[ax]; p[t1]=e1*r[t1]; p[t2]=e2*r[t2]; ctr.append(c+M@p)
                if (S(((np.array(ctr)+(M@n)*V.h*1.5)-V.lo)/V.h)<0).all(): continue
                o=len(P2)
                for e1,e2 in((-1,-1),(1,-1),(1,1),(-1,1)): p=np.zeros(3); p[ax]=s1*r[ax]; p[t1]=e1*r[t1]; p[t2]=e2*r[t2]; P2.append(c+M@p); N2.append(M@n)
                F2+= [(o,o+1,o+2),(o,o+2,o+3)] if s1>0 else [(o,o+2,o+1),(o,o+3,o+2)]
    P2=np.array(P2,np.float32); N2=np.array(N2); _,k=tree.query(P2,k=6); json.dump(pack(P2,N2,np.array(F2),np.clip(vis[k].mean(1)*.55+.36,0,1),np.full(len(P2),.55)),open(HERE+'/far_'+name+'.json','w'))
    print(name,'boards',len(B),'faces',len(f),'verts',len(v),'kb',len(t)//1024,'ao',round(vis.mean(),2),'box',v.min(0).round(2),v.max(0).round(2),'| far',len(F2))
