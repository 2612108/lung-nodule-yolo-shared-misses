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
        Y[v,k]={f:b>ev.thr_at(C,n,f) for f in (1,.5)}
MO={f:MB>th(f) for f in (1,.5)}; pid=m.PatientID.values; rdn=m.n_readers.values; dm=m.diameter.values
X=[np.column_stack([~Y[v,k][1] for v in V]) for k in (0,1,2)]; Mm=~MO[1]; VP=list(itertools.combinations(range(8),2)); j=lambda a,b:(a&b).sum()/max(1,(a|b).sum()); H=np.column_stack([Y[v,0][.5] for v in V]); HM=MO[.5]
def st(i):
    x=X[0][i]; q=Mm[i]; yy=np.mean([j(x[:,a],x[:,b]) for a,b in VP]); yr=np.mean([j(X[a][i][:,c],X[b][i][:,c]) for c in range(8) for a,b in ((0,1),(0,2),(1,2))]); my=np.mean([j(x[:,c],q) for c in range(8)]); a8=x.all(1)
    rec=np.mean([(x[:,c]&~q).sum() for c in range(8)]); los=np.mean([(~x[:,c]&q).sum() for c in range(8)]); r8=np.mean([(x[:,a]&~x[:,b]).sum() for a,b in VP]); l8=np.mean([(~x[:,a]&x[:,b]).sum() for a,b in VP]); h=H[i]; g=HM[i]
    return np.array([1-q.mean(),1-x.mean(),yy,yr,my,yy-my,yr-yy,rec,los,r8,l8,a8.sum(),(a8&~q).sum(),np.mean([(h[:,c]|g).mean() for c in range(8)]),np.mean([(h[:,a]|h[:,b]).mean() for a,b in VP]),np.mean([(h[:,c]|g).mean() for c in range(8)])-np.mean([(h[:,a]|h[:,b]).mean() for a,b in VP])])
NM=['sens_monai','sens_yolo','jac_yy','jac_runs','jac_my','yy_minus_my','runs_minus_yy','to_monai_rec','to_monai_lost','upd_rec','upd_lost','all8','all8_found_by_monai','union_yolo_monai','union_yolo_yolo','union_diff']
def run(w):
    w=np.where(w)[0]; u,iv=np.unique(pid[w],return_inverse=True); I=[w[iv==k] for k in range(len(u))]; g=np.random.default_rng(13); b=np.array([st(np.concatenate([I[k] for k in g.integers(0,len(u),len(u))])) for _ in range(2000)]); c=np.percentile(b,[2.5,97.5],axis=0); s=st(w); return {'n':len(w),**{k:[float(s[a]),float(c[0,a]),float(c[1,a])] for a,k in enumerate(NM)}}
O={'ge2':run(rdn>=2),'ge3':run(rdn>=3),'ge3_6mm':run((rdn>=3)&(dm>=6)),'thr_monai':th(1)}
s=open('/data/paper13_acta/src/pt4.py').read().split("VP=list(")[0]; exec(s); M7=M[:,[0,2,3,4,5,6,7]]; P7=list(itertools.combinations(range(7),2)); pp=L.PatientID.values
def c7(i): x=M7[i]; r=np.mean([(x[:,a]&~x[:,b]).sum() for a,b in P7]); l=np.mean([(~x[:,a]&x[:,b]).sum() for a,b in P7]); return np.array([r,l,r-l,np.mean([j(x[:,a],x[:,b]) for a,b in P7])])
u,iv=np.unique(pp,return_inverse=True); I=[np.where(iv==k)[0] for k in range(len(u))]; g=np.random.default_rng(13); b=np.array([c7(np.concatenate([I[k] for k in g.integers(0,len(u),len(u))])) for _ in range(2000)]); c=np.percentile(b,[2.5,97.5],axis=0); s=c7(np.arange(len(pp))); O['cancer_no_v6']={k:[float(s[a]),float(c[0,a]),float(c[1,a])] for a,k in enumerate(('rec','lost','net','jac'))}
json.dump(O,open('/data/paper13_acta/src/pt5.json','w'),indent=1)
for k,v in O.items(): print('##',k,{a:[round(z,3) for z in b] if isinstance(b,list) else b for a,b in v.items()} if isinstance(v,dict) else v)
