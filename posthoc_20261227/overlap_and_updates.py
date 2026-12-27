"""Post hoc analyses A-E (KE_HOACH_BO_SUNG.md)."""
import os,sys,json,itertools,numpy as np,pandas as pd
os.environ['HOME']='/data/from_z440/media/smart/Data745'; sys.path.insert(0,'/data/paper13_ar/src'); import evaluate as ev
assert ev.D.endswith('Data745/paper13/data'),ev.D
V=["v5n","v6n","v8n","v9t","v10n","11n","12n","26n"]; key=["scan","row","col","z_mm"]; N=pd.read_csv(ev.D+'/meta/nlst501_refs.csv').rename(columns={'series':'scan'}); L=pd.read_csv(ev.D+'/meta/nodules.csv'); F=(1,2,4)
def table(s,seed,fs):
    out={}
    for v in V:
        Cv,_,nv=ev.match('lidc_val',v,seed); C,R,n=ev.match(s,v,seed); R=R.reset_index()
        b=C[C.hit>=0].groupby('hit').score.max().reindex(R['index']).fillna(0.).values
        for f in fs: t=ev.thr_at(Cv,nv,f); out[(v,f)]=b>t; out[(v,f,'fp')]=float((C[C.hit<0].score>t).sum()/n)
    m=R.merge((N if s=='nlst501' else L)[key+['n_readers']],on=key,how='left'); assert len(m)==len(R) and m.n_readers.notna().all(); return m,out
T={(s,k):table(s,k,F if k==0 else (1,)) for s in ('lidc_test','nlst501') for k in (0,1,2)}
def J(M):
    """M: nodules x detectors, True=missed. mean pairwise Jaccard via weighted counts"""
    return np.mean([(M[:,a]&M[:,b]).sum()/max(1,(M[:,a]|M[:,b]).sum()) for a,b in itertools.combinations(range(M.shape[1]),2)])
def boot(p,fn,B=2000):
    u,i=np.unique(p,return_inverse=True); I=[np.where(i==k)[0] for k in range(len(u))]; g=np.random.default_rng(13); r=[fn(np.concatenate([I[k] for k in g.integers(0,len(u),len(u))])) for _ in range(B)]; return [float(x) for x in np.percentile(r,[2.5,97.5])]
def ms(s,k,f): R,o=T[s,k]; return np.column_stack([~o[v,f] for v in V])
R0,o=T['nlst501',0]; chk={v:float(o[v,1].mean()) for v in V}; old={v:json.load(open(f'/data/from_z440/home/smart/paper13/results/eval_{v}_s0.json'))['nlst501']['sens_at_op'] for v in V}; assert max(abs(chk[v]-old[v]) for v in V)<1e-9,'reproduce'
res={'fp_per_scan':{f'{s}|{f}':[T[s,0][1][v,f,'fp'] for v in V] for s in ('lidc_test','nlst501') for f in F}}
S={'lidc':('lidc_test',lambda R:np.ones(len(R),bool)),'nlst2':('nlst501',lambda R:np.ones(len(R),bool)),'nlst3':('nlst501',lambda R:(R.n_readers>=3).values),'nlst3_6mm':('nlst501',lambda R:((R.n_readers>=3)&(R.diameter>=6)).values),'lidc_6mm':('lidc_test',lambda R:(R.diameter>=6).values)}
for n,(s,h) in S.items():
    R,_=T[s,0]; w=h(R); p=R.patient.values[w]
    for f in F:
        M=ms(s,0,f)[w]; q=M.mean(0); ind=np.mean([q[a]*q[b]/(q[a]+q[b]-q[a]*q[b]) for a,b in itertools.combinations(range(8),2)])
        res[f'{n}|{f}']=dict(n=int(w.sum()),scans=int(len(set(p))),jac=float(J(M)),ci=boot(p,lambda i:J(M[i])),jac_indep=float(ind),sens_mean=float(1-q.mean()),sens=[float(1-q.min()),float(1-q.max())][::-1],core=int((M.sum(1)>=6).sum()),all8=int(M.all(1).sum()),none=int((~M).all(1).sum()))
    M=ms(s,0,1)[w]
    def up(i):
        m=M[i]; return np.mean([(m[:,a]&~m[:,b]).sum()/max(1,m[:,a].sum()) for a,b in itertools.combinations(range(8),2)]),np.mean([(~m[:,a]&m[:,b]).sum()/max(1,(~m[:,a]).sum()) for a,b in itertools.combinations(range(8),2)])
    g=[((M[:,a]&~M[:,b]).sum()/M[:,a].sum(),(~M[:,a]&M[:,b]).sum()/(~M[:,a]).sum()) for a,b in itertools.combinations(range(8),2)]; a=np.arange(len(M))
    res[f'update|{n}']=dict(recovered=float(up(a)[0]),rec_ci=boot(p,lambda i:up(i)[0]),rec_range=[float(min(x[0] for x in g)),float(max(x[0] for x in g))],lost=float(up(a)[1]),lost_ci=boot(p,lambda i:up(i)[1]),lost_range=[float(min(x[1] for x in g)),float(max(x[1] for x in g))],v5_to_26=[int((M[:,0]).sum()),int((M[:,0]&~M[:,7]).sum()),int((~M[:,0]).sum()),int((~M[:,0]&M[:,7]).sum())])
for s in ('lidc_test','nlst501'):
    X=[ms(s,k,1) for k in (0,1,2)]; p=T[s,0][0].patient.values
    for k in (1,2): assert (T[s,k][0][key].values==T[s,0][0][key].values).all()
    bv=lambda i:np.mean([J(x[i]) for x in X]); bs=lambda i:np.mean([J(np.column_stack([x[i][:,j] for x in X])) for j in range(8)]); a=np.arange(len(p)); res[f'version_vs_seed|{s}']=dict(version=float(bv(a)),seed=float(bs(a)),diff=float(bv(a)-bs(a)),ci=boot(p,lambda i:bv(i)-bs(i)))
    R,_=T[s,0]; c=ms(s,0,1).sum(1)>=6; res[f'core_by|{s}']=dict(readers={int(k):[int(c[R.n_readers.values==k].sum()),int((R.n_readers.values==k).sum())] for k in sorted(R.n_readers.unique())},size={l:[int(c[z].sum()),int(z.sum())] for l,z in (('<6',(R.diameter<6).values),('6-8',((R.diameter>=6)&(R.diameter<8)).values),('>=8',(R.diameter>=8).values))},readers_size={f'{k}|{l}':[int(c[z&(R.n_readers.values==k)].sum()),int((z&(R.n_readers.values==k)).sum())] for k in (2,3,4) for l,z in (('<6',(R.diameter<6).values),('>=6',(R.diameter>=6).values))})
json.dump(res,open('/data/paper13_ar/results/posthoc_ar.json','w'),indent=1)
for k,v in res.items(): print(k,json.dumps(v,default=float)[:420])
