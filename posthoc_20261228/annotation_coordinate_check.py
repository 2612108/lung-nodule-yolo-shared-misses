import os,sys,json,numpy as np,pandas as pd
os.environ['HOME']='/data/from_z440/media/smart/Data745'; D='/data/from_z440/media/smart/Data745/paper13/data'; E=json.load(open('/data/from_z440/home/smart/paper13/results/end_to_end.json'))
L=pd.read_csv(D+'/meta/e2e_lesions.csv',dtype={'PatientID':str}); L=L[L.label==1].reset_index(drop=True); G=pd.read_csv(D+'/meta/e2e_geom.csv').set_index('series'); T=E['ensemble']['threshold']
C=pd.concat([pd.read_csv(f'{D}/cand/ens8_s0_{s}.csv') for s in ('nlst501','e2e')]); C=C[C.scan.isin(set(L.series))&(C.score>T)]; g=G.loc[C.scan.values]
C['wx']=g.ox.values+g.d0.values*C.col.values*g.sx.values+g.d1.values*C.row.values*g.sy.values; C['wy']=g.oy.values+g.d3.values*C.col.values*g.sx.values+g.d4.values*C.row.values*g.sy.values; BY={s:q for s,q in C.groupby('scan')}
dim={}
for s in L.series.unique():
    p=f'{D}/vol_e2e/{s}.npz'; p=p if os.path.exists(p) else f'{D}/vol_nlst501/{s}.npz'
    with np.load(p) as z: dim[s]=(z['vol'].shape,float(z['z0']),z['vol'] if False else None)
def near(P,s):
    q=BY.get(s); 
    if q is None: return 999
    return float(np.sqrt((q.wx-P[0])**2+(q.wy-P[1])**2+(q.z_mm-P[2])**2).min())
rows=[]
for r in L.itertuples():
    g=G.loc[r.series]; (nr,nc,nz),z0,_=dim[r.series]; cx=2*g.ox+g.d0*g.sx*(nc-1); cy=2*g.oy+g.d4*g.sy*(nr-1); cz=2*z0+nz-1
    o=near((r.x,r.y,r.z),r.series); f={'ident':o,'flipx':near((cx-r.x,r.y,r.z),r.series),'flipy':near((r.x,cy-r.y,r.z),r.series),'flipz':near((r.x,r.y,cz-r.z),r.series),'flipxy':near((cx-r.x,cy-r.y,r.z),r.series)}
    q=BY.get(r.series); f['xy_only']=float(np.sqrt((q.wx-r.x)**2+(q.wy-r.y)**2).min()) if q is not None else 999
    rows.append(dict(src=r.source,rad=r.diam_mm/2,diam=r.diam_mm,ncand=0 if q is None else len(q),**f))
R=pd.DataFrame(rows); R['miss']=R.ident>R.rad; print(R.groupby('src').miss.agg(['mean','sum','size']))
m=R[R.miss]; print('missed lesions: share with an above-threshold candidate within the radius after a flip / ignoring z'); print(m.groupby('src').apply(lambda t:pd.Series({k:(t[k]<=t.rad).mean() for k in ('flipx','flipy','flipz','flipxy','xy_only')}|{'within_2rad':(t.ident<=2*t.rad).mean(),'nocand':(t.ncand==0).mean()}),include_groups=False).round(3))
print('hits: same flips (chance level)'); print(R[~R.miss].groupby('src').apply(lambda t:pd.Series({k:(t[k]<=t.rad).mean() for k in ('flipx','flipy','flipz','flipxy')}),include_groups=False).round(3))
print(R.groupby('src').diam.describe().round(1))
