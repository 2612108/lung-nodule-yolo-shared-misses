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

MD=M.all(1); C0=np.zeros(len(L),bool)
def anyc(v):
    C=pd.concat([pd.read_csv(f'{D}/cand/{v}_s0_{s}.csv') for s in ('nlst501','e2e')]); C=C[C.scan.isin(SI)]; g=G.loc[C.scan.values]; ix=C.col.values*g.sx.values; iy=C.row.values*g.sy.values
    W=np.c_[g.ox.values+g.d0.values*ix+g.d1.values*iy,g.oy.values+g.d3.values*ix+g.d4.values*iy,C.z_mm.values]; h=np.zeros(len(L),bool); S=C.scan.values
    for s,i in SI.items():
        c=np.where(S==s)[0]
        for k in i: h[k]=len(c)>0 and bool((np.linalg.norm(W[c]-P[k],axis=1)<=rad[k]).any())
    return h
for v in V: C0|=anyc(v)
z=np.digitize(L.diam_mm,[10,20,30]); R={'size':{n:[int((z==i).sum()),float(M[z==i].mean()),int(MD[z==i].sum()),float(EN[z==i].mean())] for i,n in enumerate(['<10','10-20','20-30','>=30'])},'all8_with_candidate':[int((C0&MD).sum()),int(MD.sum())]}
R['size_by_source']={s:{n:[int(((z==i)&(L.source==s)).sum()),float(M[(z==i)&(L.source==s).values].mean()) if ((z==i)&(L.source==s)).any() else None] for i,n in enumerate(['<10','10-20','20-30','>=30'])} for s in L.source.unique()}
json.dump(R,open('/data/paper13_acta/src/pt4b.json','w'),indent=1); print(json.dumps(R,indent=0))
