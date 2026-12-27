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

from itertools import combinations,permutations
res={}; S={'lidc':('lidc_test',lambda R:np.ones(len(R),bool)),'nlst2':('nlst501',lambda R:np.ones(len(R),bool)),'nlst3':('nlst501',lambda R:(R.n_readers>=3).values)}
def boot2(p,fn,B=1000):
    u,i=np.unique(p,return_inverse=True); I=[np.where(i==k)[0] for k in range(len(u))]; g=np.random.default_rng(13); r=np.array([fn(np.concatenate([I[k] for k in g.integers(0,len(u),len(u))])) for _ in range(B)]); return np.percentile(r,[2.5,97.5],axis=0).T.tolist()
def ex(m,P):
    rc=[];ls=[];cr=[];cl=[]
    for a,b in P: x=(m[:,a]&~m[:,b]).sum(); y=(~m[:,a]&m[:,b]).sum(); rc.append(x/max(1,m[:,a].sum())); ls.append(y/max(1,(~m[:,a]).sum())); cr.append(x); cl.append(y)
    return np.array([np.mean(rc),np.mean(ls),np.mean(cr),np.mean(cl)])
for n,(s,h) in S.items():
    w=h(T[s,0][0]); p=T[s,0][0].patient.values[w]; X=[ms(s,k,1)[w] for k in (0,1,2)]; a=np.arange(w.sum()); rd=T[s,0][0].n_readers.values[w]; dm=T[s,0][0].diameter.values[w]
    res[n+'|jac_by_seed']=[float(J(x)) for x in X]
    for tag,C in (('all',list(range(8))),('no_v6',[0,2,3,4,5,6,7])):
        VP=list(combinations(range(len(C)),2)); ver=lambda i:np.mean([ex(x[i][:,C],VP) for x in X],axis=0); sd=lambda i:np.mean([ex(np.column_stack([x[i][:,j] for x in X]),list(permutations(range(3),2))) for j in C],axis=0)
        v,q=ver(a),sd(a); c=np.array(boot2(p,lambda i:np.concatenate([ver(i),sd(i),ver(i)-sd(i)]))); L=['recovered','lost','n_recovered','n_lost']
        res[f'{n}|{tag}']={'version':{k:[float(v[j]),*c[j]] for j,k in enumerate(L)},'reseed':{k:[float(q[j]),*c[4+j]] for j,k in enumerate(L)},'diff':{k:[float(v[j]-q[j]),*c[8+j]] for j,k in enumerate(L)},'jac_seed0':float(J(X[0][:,C]))}
    st=np.digitize(dm,[6,8])*10+rd; e=[]
    for i,j in combinations(range(8),2):
        z=sum((st==t).sum()*X[0][st==t,i].mean()*X[0][st==t,j].mean() for t in np.unique(st)); e.append(z/(X[0][:,i].sum()+X[0][:,j].sum()-z))
    res[n+'|jac_indep_stratified']=float(np.mean(e)); res[n+'|miss_counts_seed']=[[int(x[:,j].sum()) for j in range(8)] for x in X]
json.dump(res,open('/data/paper13_ije/src/posthoc2.json','w'),indent=1)
for k,v in res.items(): print(k,json.dumps(v if not isinstance(v,dict) else {a:({c:[round(z,3) for z in d] for c,d in b.items()} if isinstance(b,dict) else round(b,3)) for a,b in v.items()}))
