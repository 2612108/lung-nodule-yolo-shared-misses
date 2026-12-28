"""Post hoc set 4 (PLAN.md). CPU, existing candidates only."""
import os,sys,json,itertools,numpy as np,pandas as pd
os.environ['HOME']='/data/from_z440/media/smart/Data745'; sys.path.insert(0,'/data/paper13_ar/src'); import evaluate as ev
D=ev.D; Q='/data/from_z440/home/smart/paper13/results/'; V=["v5n","v6n","v8n","v9t","v10n","11n","12n","26n"]
L=pd.read_csv(D+'/meta/e2e_lesions.csv',dtype={'PatientID':str}); L=L[L.label==1].reset_index(drop=True); G=pd.read_csv(D+'/meta/e2e_geom.csv'); G=G[G.ok].set_index('series')
E=json.load(open(Q+'end_to_end.json')); TH={v:E['per_version'][v]['threshold'] for v in V}; TH['ens8']=E['ensemble']['threshold']
P=L[['x','y','z']].values; rad=L.diam_mm.values/2; SI=L.groupby('series').groups
def miss(v):
    C=pd.concat([pd.read_csv(f'{D}/cand/{v}_s0_{s}.csv') for s in ('nlst501','e2e')]); C=C[C.scan.isin(SI)&(C.score>TH[v])]; g=G.loc[C.scan.values]; ix=C.col.values*g.sx.values; iy=C.row.values*g.sy.values
    W=np.c_[g.ox.values+g.d0.values*ix+g.d1.values*iy,g.oy.values+g.d3.values*ix+g.d4.values*iy,C.z_mm.values]; h=np.zeros(len(L),bool); S=C.scan.values
    for s,i in SI.items():
        c=np.where(S==s)[0]
        for k in i: h[k]=len(c)>0 and bool((np.linalg.norm(W[c]-P[k],axis=1)<=rad[k]).any())
    return ~h
M=np.column_stack([miss(v) for v in V]); EN=miss('ens8'); assert abs(M[:,5].mean()-E['miss_best'])<1e-9 and abs(EN.mean()-E['miss_ens'])<1e-9,(M[:,5].mean(),EN.mean()); print('reproduced')
VP=list(itertools.combinations(range(8),2)); pid=L.PatientID.values
def st(m,e):
    J=np.mean([(m[:,a]&m[:,b]).sum()/max(1,(m[:,a]|m[:,b]).sum()) for a,b in VP]); q=m.mean(0); X=np.mean([q[a]*q[b]/(q[a]+q[b]-q[a]*q[b]) if q[a]+q[b]>0 else 0 for a,b in VP])
    r=np.mean([(m[:,a]&~m[:,b]).sum() for a,b in VP]); l=np.mean([(~m[:,a]&m[:,b]).sum() for a,b in VP]); er=np.mean([(m[:,j]&~e).sum() for j in range(8)]); el=np.mean([(~m[:,j]&e).sum() for j in range(8)])
    return np.array([J,X,m.all(1).sum(),(m.sum(1)>=6).sum(),m.mean(),r,l,r-l,er,el,er-el])
N=['jaccard','indep','all8','core6','mean_miss','upd_rec','upd_lost','upd_net','ens_rec','ens_lost','ens_net']
def run(w):
    m,e,p=M[w],EN[w],pid[w]; u,i=np.unique(p,return_inverse=True); I=[np.where(i==k)[0] for k in range(len(u))]; g=np.random.default_rng(13)
    b=np.array([st(m[x],e[x]) for x in (np.concatenate([I[k] for k in g.integers(0,len(u),len(u))]) for _ in range(2000))]); c=np.percentile(b,[2.5,97.5],axis=0); s=st(m,e)
    return dict(n=int(w.sum()),persons=len(u),**{k:[float(s[j]),float(c[0,j]),float(c[1,j])] for j,k in enumerate(N)})
R={'all':run(np.ones(len(L),bool))}; R['all']['miss_by_version']={v:float(M[:,j].mean()) for j,v in enumerate(V)}
for s in L.source.unique(): R[s]=run((L.source==s).values)
F=pd.DataFrame(M).groupby(pid).all(); R['person']=dict(n=len(F),all_missed_mean=float(F.mean().mean()),all_missed_count=[int(x) for x in F.sum()],all8=int(F.all(axis=1).sum()),ens=int(pd.Series(EN).groupby(pid).all().sum()))
a=M.all(1); R['size']={'all8':[float(x) for x in L.diam_mm[a].quantile([.5,.25,.75])],'rest':[float(x) for x in L.diam_mm[~a].quantile([.5,.25,.75])]}
K=pd.read_csv('/data/lung_shared/z440_data/nlst/clinical/nlst_prsn.csv',dtype={'pid':str},low_memory=False).drop_duplicates('pid').set_index('pid')
def demo(ids):
    k=K.reindex(ids); assert k.age.notna().all(); return dict(n=len(k),age_mean=float(k.age.mean()),age_sd=float(k.age.std()),age_range=[int(k.age.min()),int(k.age.max())],gender=k.gender.value_counts().to_dict(),cigsmok=k.cigsmok.value_counts().to_dict(),cancer=int((k.candx_days.notna()).sum()))
r5=pd.read_csv(D+'/meta/nlst501_refs.csv',dtype={'PatientID':str}); R['demo492']=demo(sorted(r5.PatientID.unique())); R['demo_cancer']=demo(sorted(set(pid)))
s=pd.read_csv(D+'/meta/nlst501_scans.csv'); R['thk492']=dict(q=[float(x) for x in s.thickness.quantile([.5,0,1,.25,.75])]); rf=r5[r5.ref]; R['nlst_ref']=dict(scans_with=int(rf.series.nunique()),d=[float(x) for x in rf.diameter.quantile([.5,.25,.75])])
nd=pd.read_csv(D+'/meta/nodules.csv'); nd=nd[(nd.split=='test')&nd.ref]; sc=pd.read_csv(D+'/meta/scans.csv'); R['lidc_test']=dict(patients=int(sc[sc.split=='test'].patient.nunique()),scans_with=int(nd.scan.nunique()),d=[float(x) for x in nd.diameter.quantile([.5,.25,.75])],pat_all={k:int(v) for k,v in sc.groupby('split').patient.nunique().items()},thk=[float(x) for x in sc.thickness.quantile([.5,0,1])])
R['overlap_cancer_492']=len(set(pid)&set(r5.PatientID)); json.dump(R,open('/data/paper13_acta/src/pt4.json','w'),indent=1,default=float)
rd=lambda v:[round(x,3) for x in v] if isinstance(v,list) and v and isinstance(v[0],float) else v
for k,v in R.items(): print('##',k,{a:rd(b) for a,b in v.items()} if isinstance(v,dict) else v)
