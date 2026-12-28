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
M=np.column_stack([miss(v) for v in V]); EN=miss('ens8'); assert abs(M[:,5].mean()-E['miss_best'])<1e-9 and abs(EN.mean()-E['miss_ens'])<1e-9,(M[:,5].mean(),EN.mean()); print('reproduced'); pid=L.PatientID.values


w=(L.source=='nlstseg').values; m=M[w]; d=L.diam_mm[w].values; p=pid[w]; e=EN[w]; z=np.digitize(d,[10,20,30]); a8=m.all(1)
u,i=np.unique(p,return_inverse=True); I=[np.where(i==k)[0] for k in range(len(u))]; g=np.random.default_rng(13); IX=[np.concatenate([I[k] for k in g.integers(0,len(u),len(u))]) for _ in range(2000)]
def r(f): b=np.array([f(x) for x in IX]); b=b[np.isfinite(b)]; return [float(f(np.arange(len(p)))),*[float(q) for q in np.percentile(b,[2.5,97.5])]]
R={n:dict(n=int((z==k).sum()),miss=r(lambda x:m[x][z[x]==k].mean() if (z[x]==k).any() else np.nan),all8=int(a8[z==k].sum()),ens=float(e[z==k].mean()),by=[float(v) for v in m[z==k].mean(0)]) for k,n in enumerate(['<10','10-20','20-30','>=30'])}
R['ge30_minus_lt30']=r(lambda x:m[x][z[x]==3].mean()-m[x][z[x]<3].mean()); R['median_all8']=[float(x) for x in np.quantile(d[a8],[.5,.25,.75])]; R['median_rest']=[float(x) for x in np.quantile(d[~a8],[.5,.25,.75])]; R['persons']=len(u); R['scans']=int(L.series[w].nunique())
json.dump(R,open('/data/paper13_acta/src/pt4c.json','w'),indent=1); print(json.dumps(R))
