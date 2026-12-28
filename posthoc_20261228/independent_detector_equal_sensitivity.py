"""Post hoc set 5: independent MONAI 3D detector on the external set; cancer update without YOLOv6n."""
import os,sys,json,itertools,numpy as np,pandas as pd,SimpleITK as sitk
os.environ['HOME']='/data/from_z440/media/smart/Data745'; sys.path.insert(0,'/data/paper13_ar/src'); import evaluate as ev
V=["v5n","v6n","v8n","v9t","v10n","11n","12n","26n"]; BX='/data/de_tai_ct_bung/out/boxes/'; VO='/data/lung_shared/z440_data/nlst_full/volumes/'
N=pd.read_csv(ev.D+'/meta/nlst501_refs.csv',dtype={'PatientID':str}); SC=sorted(pd.read_csv(ev.D+'/meta/nlst501_scans.csv').query('ok').series); assert len(SC)==492
rd=sitk.ImageFileReader(); ref=N[N.ref].copy(); best=pd.Series(0.,index=ref.index); fp=[]; n1=0
for s in SC:
    rd.SetFileName(VO+s+'.nii.gz'); rd.ReadImageInformation(); o,p=rd.GetOrigin(),rd.GetSpacing(); assert np.allclose(rd.GetDirection(),np.eye(3).ravel(),atol=1e-3)
    q=N[N.series==s]; Q=np.c_[o[0]+q.col*p[0],o[1]+q.row*p[1],q.z_mm]; R=q.diameter.values/2; F=q.ref.values.astype(bool); B=np.array(json.load(open(BX+s+'.json'))['F'],float).reshape(-1,7)
    for b in B:
        d=np.linalg.norm(Q-b[:3],axis=1); h=(d<=R)
        if (h&F).any(): j=np.where(h&F)[0]; j=j[np.argmin(d[j])]; best[q.index[j]]=max(best[q.index[j]],b[6]); n1+=1
        elif not h.any(): fp.append(b[6])
fp=np.sort(fp)[::-1]; th=lambda f:float(fp[int(np.floor(f*492))]); print('MONAI boxes on refs',n1,'fp/scan total',len(fp)/492,'thr@1',th(1))
Y={}
for v in V:
    for k in (0,1,2):
        C,R_,n=ev.match('nlst501',v,k); R_=R_.reset_index(); b=C[C.hit>=0].groupby('hit').score.max().reindex(R_['index']).fillna(0.).values
        if (v,k)==('v5n',0): key=R_[['scan','row','col','z_mm']]; r2=ref.rename(columns={'series':'scan'}).reset_index(); m=key.merge(r2,on=['scan','row','col','z_mm'],how='left'); assert len(m)==1612 and m.n_readers.notna().all(); MB=best.loc[m['index']].values
        Y[v,k]=(b,ev.thr_at(C,n,1))
pid=m.PatientID.values; rdn=m.n_readers.values; dm=m.diameter.values

MT=(MB,th(1)); VP=list(itertools.combinations(range(8),2)); g0=np.random.default_rng(13); fpa=np.array(fp)
def pair(A,B,w):
    """masks of misses within subset w; the more sensitive detector is raised to the same number of misses."""
    a,b=A[0][w],B[0][w]; ma,mb=~(a>A[1]),~(b>B[1]); n=max(ma.sum(),mb.sum())
    def up(x,m):
        if m.sum()==n: return m,None
        o=np.sort(x)[n-1]; return x<=o,o          # n lowest scores missed (ties are score 0 only)
    (ma,ta),(mb,tb)=up(a,ma),up(b,mb); return ma,mb,tb
def fam(w):
    P={'versions':[(Y[V[a],0],Y[V[b],0]) for a,b in VP],'runs':[(Y[v,a],Y[v,b]) for v in V for a,b in ((0,1),(0,2),(1,2))],'indep':[(Y[v,0],MT) for v in V]}; R={}
    p=pid[w]; u,iv=np.unique(p,return_inverse=True); I=[np.where(iv==k)[0] for k in range(len(u))]; g=np.random.default_rng(13); IX=[np.concatenate([I[k] for k in g.integers(0,len(u),len(u))]) for _ in range(2000)]; Bk={}
    for k,L_ in P.items():
        Q=[pair(a,b,w) for a,b in L_]; A=np.column_stack([q[0] for q in Q]).astype(np.int16); B=np.column_stack([q[1] for q in Q]).astype(np.int16); S=A&B; U=A|B
        f=lambda i:np.array([(S[i].sum(0)/U[i].sum(0)).mean(),(A[i]-S[i]).sum(0).mean(),(S[i].sum(0)/np.minimum(A[i].sum(0),B[i].sum(0))).mean()]); b=np.array([f(i) for i in IX]); e=f(np.arange(len(p))); c=np.percentile(b,[2.5,97.5],axis=0); Bk[k]=b,e
        R[k]={n_:[float(e[j]),float(c[0,j]),float(c[1,j])] for j,n_ in enumerate(('jac','exchange','overlap'))}
        if k=='indep': R['fp_indep']=[float((fpa>q[2]).sum()/492) if q[2] is not None else 1. for q in Q]
    for x,y in (('versions','indep'),('runs','versions'),('runs','indep')): d=Bk[x][0][:,0]-Bk[y][0][:,0]; R[f'{x}-{y}']=[float(Bk[x][1][0]-Bk[y][1][0]),*[float(z) for z in np.percentile(d,[2.5,97.5])]]
    # unmatched overlap coefficient at 1 FP/scan
    un=lambda L_:float(np.mean([((~(a[0][w]>a[1]))&(~(b[0][w]>b[1]))).sum()/min((~(a[0][w]>a[1])).sum(),(~(b[0][w]>b[1])).sum()) for a,b in L_])); R['overlap_unmatched']={k:un(L_) for k,L_ in P.items()}; return R
O={'ge2':fam(rdn>=2),'ge3':fam(rdn>=3),'ge3_6mm':fam((rdn>=3)&(dm>=6))}; json.dump(O,open('/data/paper13_acta/src/pt6.json','w'),indent=1)
for k,v in O.items():
    print('##',k); [print('  ',a,{x:[round(z,3) for z in y] if isinstance(y,list) else round(y,3) for x,y in b.items()} if isinstance(b,dict) else [round(z,3) for z in b]) for a,b in v.items()]
