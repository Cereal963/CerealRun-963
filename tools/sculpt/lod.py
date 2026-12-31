# lighter copies of the sculpts for distance, all packed in one file
import json,base64,numpy as np,fast_simplification as fs; from scipy.spatial import cKDTree
import os
HERE=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/models/'); PACK=dict(grid={'user':700,'user:m':2300,'sentry':520},loom={'doll':900,'doll:m':3000,'grub':900,'shears':700,'moth':700,'warm':1700,'needleeye':1700},sunken={'pilgA:m':2700,'pilgB:m':2700,**dict(pilgA=760,pilgB=760,regent=9000,maw=9000,levi=4200,manta=900,turtle=1100,clam=520,isopod=720,eel=900,hook=520,moon=1300,pylon=420,coralA=460,coralB=260,coralC=380,coralD=520)},heaven=dict(arhat=2400,arhatM=2400,headA=1700,headB=1500,headC=1700,arm=360,immortal=1500,corpse=1300,roof=520,wall=560,bell=900,lantern=420,rail=200,torii=1000,paifang=5200,flysword=700,palmup=800,bead=420,isle=1300))
T=dict(mourner=4200,skull=4200,trunkA=3400,trunkB=3400,archA=3000,archB=3000,rib=900,ribB=800,vert=800,gate=7000,spireA=2600,spireB=2600,slab0=380,slab1=380,slab2=380,handReach=2800,coffin=1300,cathedral=9000,column=700,pillar=620,graveA=340,graveB=380,graveC=340,barrel=420,boat=950,stump=620,bollard=360,rope=420,axe=1500,croc=950,altar=620,handSlam=2200,wheel=1100,ray=900,anchor=900)
b=lambda s,t: np.frombuffer(base64.b64decode(s),t); e=lambda x: base64.b64encode(x.tobytes()).decode(); out={}
def light(n,t):
    o=json.load(open(D+n+'.json')); q=b(o['p'],np.uint16).reshape(-1,3); lo,hi=np.array(o['lo']),np.array(o['hi']); v=(lo+q/65535*(hi-lo)).astype(np.float32); f=b(o['i'],np.uint16 if o['n']<65536 else np.uint32).reshape(-1,3).astype(np.int64); N=b(o['q'],np.int8).reshape(-1,3); A=b(o['a'],np.uint8).reshape(-1,2)
    _,first,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1); w,g=v[first],inv[f]; g=g[(g[:,0]!=g[:,1])&(g[:,1]!=g[:,2])&(g[:,0]!=g[:,2])] # weld corners that were split for crisp shading, or it tears
    for ag in (4,6,9):
        if len(g)>t*1.08: w,g=fs.simplify(w.astype(np.float32),g.astype(np.int64),target_count=t,agg=ag)
    u=np.unique(g); r=np.full(len(w),-1); r[u]=np.arange(len(u)); w=w[u]; g=r[g]; _,i=cKDTree(v).query(w,k=4); nn=N[i].astype(float).mean(1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; aa=A[i].mean(1)
    lo,hi=w.min(0),w.max(0); return dict(n=len(w),m=len(g)*3,lo=[round(float(x),4) for x in lo],hi=[round(float(x),4) for x in hi],p=e(np.round((w-lo)/(hi-lo)*65535).astype(np.uint16)),q=e(np.round(nn*127).astype(np.int8)),a=e(np.round(aa).astype(np.uint8)),i=e(g.astype(np.uint16)))
for n,t in T.items(): out[n]=light(n,t)
import os
for k,P in PACK.items():
    P={n:t for n,t in P.items() if os.path.exists(D+n.split(':')[0]+'.json')} # 'name:x' makes one more copy, called namex
    if P: json.dump({n.replace(':',''):light(n.split(':')[0],t) for n,t in P.items()},open(D+'far_'+k+'.json','w'),separators=(',',':')); print(k,os.path.getsize(D+'far_'+k+'.json')//1024,'kb')
for n in('crate','raftbox','bridgeA','bridgeB','bridgeC'): out[n]=json.load(open(HERE+'/far_'+n+'.json'))
json.dump(out,open(D+'far.json','w'),separators=(',',':')); import os; print({k:v['m']//3 for k,v in out.items()}, os.path.getsize(D+'far.json')//1024,'kb')
