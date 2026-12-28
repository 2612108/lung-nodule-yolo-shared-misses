"""Figures of the article. Numbers from result files only. TIFF 400 dpi + PNG for reading copy."""
import os,sys,json,importlib.util,numpy as np,pandas as pd; sys.argv=['x','none']
S=open('../posthoc_20261227/figures.py').read().rsplit('\nfor k in (sys.argv',1)[0]; exec(S); O='/data/paper13_acta/figures/'
plt.rcParams.update({'font.family':'Liberation Sans','mathtext.fontset':'dejavusans','font.size':9})
def save(f,n):
    f.savefig(O+n+'.png',dpi=400,bbox_inches='tight',pad_inches=.04,facecolor='white'); plt.close(f); from PIL import Image; Image.open(O+n+'.png').convert('RGB').save(O+n+'.tif',dpi=(400,400),compression='tiff_lzw'); print(n)
def f1():
    f,ax=plt.subplots(figsize=(6.9,4.3)); ax.set_xlim(0,150); ax.set_ylim(0,94); ax.axis('off')
    def box(x,y,w,h,t): ax.add_patch(Rectangle((x,y),w,h,fc='white',ec='black',lw=.8)); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=8.2,linespacing=1.25)
    def arr(a,b): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=.8,color='black',shrinkA=0,shrinkB=0,mutation_scale=8))
    box(0,78,68,14,'LIDC-IDRI: 1,018 CT scans\n121 excluded (slices thicker than 2.5 mm)'); box(78,78,72,14,'National Lung Screening Trial (NLST), public\nannotations; external: images of 492 of 501')
    box(0,55,32,14,'Training 629 scans\nValidation 89 scans'); box(36,55,32,14,'Internal test\n179 scans\n237 nodules'); box(78,55,34,14,'External test\n492 scans\n1,612 nodules'); box(116,55,34,14,'Cancer test\n633 scans\n745 cancer lesions')
    box(0,33,32,13,'Eight versions,\nthree runs each'); box(36,33,114,13,'Detection on whole volumes; one threshold per version, set to\none false positive per scan on the validation set')
    box(0,8,46,15,'Are the same nodules\nand cancers missed?'); box(52,8,46,15,'Newer version: nodules\nrecovered and lost'); box(104,8,46,15,'Retrain, merge or use an\nindependent detector')
    arr((16,78),(16,69)); arr((52,78),(52,69)); arr((95,78),(95,69)); arr((133,78),(133,69)); arr((16,55),(16,46)); arr((52,55),(52,46)); arr((95,55),(95,46)); arr((133,55),(133,46)); arr((32,39.5),(36,39.5)); arr((41,33),(41,23)); arr((75,33),(75,23)); arr((127,33),(127,23)); ax.set_ylim(7,93); save(f,'Figure_1')
def f2():
    L=pd.read_csv(D+'meta/e2e_lesions.csv').set_index('aid'); G=pd.read_csv(D+'meta/e2e_geom.csv').set_index('series')
    E=pd.read_csv(B+'lidc_test_per_nodule_miss.csv'); c=lambda d:d.iloc[(d.diameter-d.diameter.median()).abs().argsort().iloc[0]]; P=[c(E[(E.type=='solid')&(E.n_versions_missed==0)]),c(E[(E.type=='partsolid')&(E.core_miss==1)]),c(E[(E.type=='nonsolid')&(E.core_miss==1)])]; print([(r.diameter,r.n_versions_missed) for r in P])
    I=[(D+f'vol/{r.scan}.npz',r.row,r.col,r.z_mm,r.diameter,25) for r in P]
    for a in ('LESION_ID_1','LESION_ID_2','LESION_ID_3'):
        r=L.loc[a]; g=G.loc[r.series]; p=D+f'vol_e2e/{r.series}.npz'; p=p if os.path.exists(p) else D+f'vol_nlst501/{r.series}.npz'; I.append((p,(r.y-g.oy)/(g.d4*g.sy),(r.x-g.ox)/(g.d0*g.sx),r.z,r.diam_mm,45))
    f,A=plt.subplots(2,3,figsize=(6.9,4.65))
    for ax,l,(p,r,co,zm,d,hw) in zip(A.flat,'abcdef',I):
        z=np.load(p); v=z['vol']; sp=float(z['spacing']); k=int(np.clip(round(zm-float(z['z0'])),0,v.shape[2]-1)); h=int(round(hw/sp)); a=np.pad(v[:,:,k],h)[int(round(r)):int(round(r))+2*h,int(round(co)):int(round(co))+2*h]; ax.imshow(a,cmap='gray',vmin=0,vmax=255,interpolation='bicubic'); ax.axis('off')
        ax.add_patch(Circle((h,h),d/2/sp*1.2,fill=False,ec='#FFD400',lw=1.3,ls='--')); T=10/sp; ax.plot([2*h*.96-T,2*h*.96],[2*h*.95]*2,color='white',lw=2); ax.text(2*h*.965,2*h*.93,'10 mm',color='white',ha='right',va='bottom',fontsize=8,bbox=dict(fc='black',ec='none',pad=.8)); ax.text(2*h*.03,2*h*.03,l,color='white',va='top',fontsize=11,weight='bold',bbox=dict(fc='black',ec='none',pad=1.5))
    f.subplots_adjust(wspace=.03,hspace=.03); save(f,'Figure_2')
def f3():
    f,A=plt.subplots(1,3,figsize=(8.8,3.1),gridspec_kw=dict(width_ratios=[1.25,1.25,1]))
    for ax,k,l,t in zip(A,('lidc','nlst2'),'ab',('Internal test, 237 nodules','External test, 1,612 nodules')): bars(ax,k,6.6); ax.set_ylabel('Nodules (count)',fontsize=8.5); ax.set_xticks(range(4)); ax.set_xticklabels(['Newer\nversion','Same\nversion\nretrained','Three\nruns\nmerged','Eight\nversions\nmerged'],fontsize=7); ax.set_title(l,loc='left',weight='bold',fontsize=11); ax.text(.55,1.05,t,transform=ax.transAxes,ha='center',fontsize=8)
    q=json.load(open('/data/paper13_acta/src/pt6.json'))['ge2']; ax=A[2]; v=np.array([q[k]['jac'] for k in ('runs','versions','indep')]); ax.bar(range(3),v[:,0],.6,color=['white','white','.75'],hatch='',ec='black',lw=.7); [p.set_hatch(h) for p,h in zip(ax.patches,('','...',''))]; ax.errorbar(range(3),v[:,0],yerr=[v[:,0]-v[:,1],v[:,2]-v[:,0]],fmt='none',ecolor='black',lw=.8,capsize=2); [ax.text(i,x[2]+.02,f'{x[0]+1e-9:.2f}',ha='center',fontsize=7.5) for i,x in enumerate(v)]
    ax.set_xticks(range(3)); ax.set_xticklabels(['Two runs\nof one\nversion','Two\nversions','Version and\nindependent\ndetector'],fontsize=7.4); ax.set_ylim(0,1); ax.set_ylabel('Jaccard index of misses',fontsize=8.5); ax.spines[['top','right']].set_visible(False); ax.set_title('c',loc='left',weight='bold',fontsize=11); ax.text(.55,1.05,'External test, equal sensitivity',transform=ax.transAxes,ha='center',fontsize=8)
    [x.tick_params(axis='y',labelsize=7.5) for x in A]; h,l=A[0].get_legend_handles_labels(); f.legend(h,l,frameon=False,fontsize=8.5,loc='lower center',ncol=2,bbox_to_anchor=(.35,-.17)); f.subplots_adjust(wspace=.42); save(f,'Figure_3')
def f4():
    Q=json.load(open('/data/paper13_acta/src/pt4c.json')); K=['<10','10-20','20-30','>=30']; f,ax=plt.subplots(figsize=(4.4,3.1)); x=np.arange(4); m=np.array([Q[k]['miss'] for k in K])*100
    ax.bar(x,m[:,0],.6,color='#56B4E9',ec='black',lw=.7); ax.errorbar(x+.2,m[:,0],yerr=[m[:,0]-m[:,1],m[:,2]-m[:,0]],fmt='none',ecolor='black',lw=.9,capsize=3)
    for i,k in enumerate(K): b=np.array(Q[k]['by'])*100; ax.plot(i-.13+np.linspace(-.12,.12,8),b,'o',ms=3.2,mfc='white',mec='black',mew=.7)
    ax.set_xticks(x); ax.set_xticklabels([f'{n}\n(n = {Q[k]["n"]})' for n,k in zip(('<10','10 to <20','20 to <30','≥30'),K)]); ax.set_xlabel('Diameter of the cancer lesion (mm)'); ax.set_ylabel('Missed lesions (%)'); ax.set_ylim(0,75); ax.spines[['top','right']].set_visible(False); save(f,'Figure_4')
def s1():
    fig3_=fig3; f,A=plt.subplots(1,2,figsize=(6.9,3),sharey=True)
    for ax,s,l in zip(A,('lidc_test','nlst501'),'ab'):
        for v in V: r=J(f'eval_{v}_s0')[s]['froc']; ax.plot([float(k) for k in r],[100*q for q in r.values()],ls=LS[v],marker=MK[v],color=CO[v],ms=4,lw=1,label=N[v])
        ax.set_xscale('log',base=2); ax.set_xticks([.125,.25,.5,1,2,4,8]); ax.set_xticklabels(['1/8','1/4','1/2','1','2','4','8']); ax.set_ylim(0,100); ax.axvline(1,color='.45',ls=':',lw=.8); ax.spines[['top','right']].set_visible(False); ax.set_title(l,loc='left',weight='bold'); ax.set_xlabel('False Positives per Scan (count)')
    A[0].set_ylabel('Sensitivity (%)'); h,l=A[0].get_legend_handles_labels(); f.legend(h,l,ncol=4,frameon=False,fontsize=8,loc='lower center',bbox_to_anchor=(.5,-.17)); f.subplots_adjust(wspace=.08); save(f,'Figure_S1')
fig4_old=fig4
def s2():
    global save; o=save; save=lambda f,n:o(f,'Figure_S2'); fig4_old(); save=o
for k in (f1,f2,f3,f4,s1,s2): k()
