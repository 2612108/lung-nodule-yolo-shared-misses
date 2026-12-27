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

TM={}   # thresholds matched on the test set itself
for s_ in ('lidc_test','nlst501'):
    for k in (0,1,2):
        M_=[]
        for v in V: C,R,n=ev.match(s_,v,k); R=R.reset_index(); b_=C[C.hit>=0].groupby('hit').score.max().reindex(R['index']).fillna(0.).values; M_.append(~(b_>ev.thr_at(C,n,1)))
        TM[s_,k]=np.column_stack(M_)
def member(name,s_):
    Cv,_,nv=ev.match('lidc_val',name,0); C,R,n=ev.match(s_,name,0); f_=ev.froc(C,R,n); R=R.reset_index(); b_=C[C.hit>=0].groupby('hit').score.max().reindex(R['index']).fillna(0.).values; t_=ev.thr_at(Cv,nv,1); return ~(b_>t_),float(np.mean(list(f_.values()))),float((C[C.hit<0].score>t_).sum()/n)
VP=list(combinations(range(8),2)); V7=[0,2,3,4,5,6,7]; VP7=list(combinations(range(7),2))
for n,(s,h) in S.items():
    w=h(T[s,0][0]); p=T[s,0][0].patient.values[w]; a=np.arange(w.sum()); X=[ms(s,k,1)[w] for k in (0,1,2)]; Y=[TM[s,k][w] for k in (0,1,2)]; dm=T[s,0][0].diameter.values[w]; rd=T[s,0][0].n_readers.values[w]
    fnet=lambda i,Z,C,P:(lambda e:e[2]-e[3])(np.mean([ex(x[i][:,C],P) for x in Z],axis=0)); A8=list(range(8))
    f1=lambda i:np.array([fnet(i,X,A8,VP),fnet(i,X,V7,VP7)]); r=f1(a); c=boot2(p,f1); res[n+'|net']={'all':[float(r[0]),*c[0]],'no_v6':[float(r[1]),*c[1]]}
    def g(i):
        v=np.mean([ex(x[i],VP) for x in Y],axis=0); q=np.mean([ex(np.column_stack([x[i][:,j] for x in Y]),list(permutations(range(3),2))) for j in A8],axis=0); return np.concatenate([v,q,v-q])
    r=g(a); c=boot2(p,g); res[n+'|matched_fp']={k:[float(r[i]),*c[i]] for i,k in enumerate(['v_rec','v_lost','v_nrec','v_nlost','s_rec','s_lost','s_nrec','s_nlost','d_rec','d_lost','d_nrec','d_nlost'])}
    E8,cE,fE=member('ens8',s); E8=E8[w]; MR=[member(v+'m3',s) for v in V]; MM=np.column_stack([m[0][w] for m in MR]); X0=X[0]
    def l(i):
        x=X0[i]; e=E8[i]; m=MM[i]; return np.array([np.mean([(x[:,j]&~e).sum() for j in A8]),np.mean([(~x[:,j]&e).sum() for j in A8]),np.mean([(x[:,j]&~m[:,j]).sum() for j in A8]),np.mean([(~x[:,j]&m[:,j]).sum() for j in A8]),(m.sum()/8-e.sum())])
    r=l(a); c=boot2(p,l); res[n+'|ensemble']={k:[float(r[i]),*c[i]] for i,k in enumerate(['ens_rec','ens_lost','merge_rec','merge_lost','miss_merge_minus_ens'])}; res[n+'|ensemble'].update(cpm_ens=cE,fp_ens=fE,miss_ens=int(E8.sum()),cpm_merge={v:m[1] for v,m in zip(V,MR)},fp_merge={v:round(m[2],2) for v,m in zip(V,MR)},miss_merge={v:int(MM[:,j].sum()) for j,v in enumerate(V)})
    st=np.digitize(dm,[6,8])*10+rd
    def cc(i):
        x=X0[i]; z=st[i]; o=[]
        for u_,v_ in VP: q=sum((z==t).sum()*x[z==t,u_].mean()*x[z==t,v_].mean() for t in np.unique(z)); E=q/(x[:,u_].sum()+x[:,v_].sum()-q); Jj=(x[:,u_]&x[:,v_]).sum()/(x[:,u_]|x[:,v_]).sum(); o.append((Jj-E)/(1-E))
        return np.array([np.mean(o)])
    res[n+'|corrected_jaccard']=[float(cc(a)[0]),*boot2(p,cc,300)[0]]
json.dump(res,open('/data/paper13_ije/src/posthoc3.json','w'),indent=1)
for k,v in res.items(): print(k,json.dumps(v if not isinstance(v,dict) else {a:([round(z,3) for z in b] if isinstance(b,list) else b) for a,b in v.items()}))
