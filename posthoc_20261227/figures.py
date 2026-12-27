"""IJE figures of paper 13. Numbers from result files only. PNG 400 dpi, one column (8 cm) unless noted."""
import os,sys,json,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle
B='/data/from_z440/home/smart/paper13/results/'; D='/data/from_z440/media/smart/Data745/paper13/data/'; O='/data/paper13_ije/figures/'; J=lambda n:json.load(open(B+n+'.json')); PH=json.load(open('/data/paper13_ije/src/posthoc_ar.json'))
plt.rcParams.update({'font.family':'STIXGeneral','font.size':8.5,'axes.linewidth':.6,'mathtext.fontset':'stix','hatch.linewidth':.6})
V=["v5n","v6n","v8n","v9t","v10n","11n","12n","26n"]; N=dict(zip(V,['YOLOv5n','YOLOv6n','YOLOv8n','YOLOv9t','YOLOv10n','YOLO11n','YOLO12n','YOLO26n'])); MK=dict(zip(V,"osv^DPX*")); LS=dict(zip(V,['-','--',':','-.']*2)); CO=dict(zip(V,["#000000","#E69F00","#56B4E9","#009E73","#D55E00","#0072B2","#CC79A7","#8C6D31"]))
def save(f,n): f.savefig(O+n+'.png',dpi=400,bbox_inches='tight',pad_inches=.03,facecolor='white'); plt.close(f); print(n)
def fig1():
    f,ax=plt.subplots(figsize=(3.2,3.75)); ax.set_xlim(0,100); ax.set_ylim(0,118); ax.axis('off')
    def box(x,y,w,h,t): ax.add_patch(Rectangle((x,y),w,h,fc='white',ec='black',lw=.7)); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=7.8,linespacing=1.15)
    def arr(a,b): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=.7,color='black',shrinkA=0,shrinkB=0,mutation_scale=7))
    box(0,102,46,15,'LIDC-IDRI\n897 scans'); box(54,102,46,15,'NLST, external test\n492 scans')
    box(0,80,46,15,'Training 629, validation\n89, test 179 scans'); box(0,58,46,15,'Eight YOLO versions,\none training recipe')
    box(0,36,100,15,'2.5D detection on every slice, linking into\n3D candidates, threshold at 1 false positive per scan'); box(0,14,46,15,'Same nodules missed?\nJaccard, core misses'); box(54,14,46,15,'Update to newer version:\nrecovered and lost')
    arr((23,102),(23,95)); arr((23,80),(23,73)); arr((23,58),(23,51)); arr((77,102),(77,51)); arr((23,36),(23,29)); arr((77,36),(77,29)); ax.set_ylim(12,118); save(f,'Figure_1')
def fig2():
    os.environ['HOME']='/data/from_z440/media/smart/Data745'; sys.path.insert(0,'/data/paper13_ar/src'); from evaluate import match
    E=pd.read_csv(B+'lidc_test_per_nodule_miss.csv'); c=lambda d:d.iloc[(d.diameter-d.diameter.median()).abs().argsort().iloc[0]]
    P=[c(E[(E.type=='solid')&(E.n_versions_missed==0)]),c(E[(E.type=='partsolid')&(E.core_miss==1)]),c(E[(E.type=='nonsolid')&(E.core_miss==1)])]; b=J('secondary2')['best']; thr=J(f'eval_{b}_s0')['threshold_1fp_val']; C,_,_=match('lidc_test',b,0); q=C[(C.hit<0)&(C.score>thr)]; q=q.iloc[(q.score-q.score.median()).abs().argsort().iloc[0]]
    f,A=plt.subplots(2,2,figsize=(3.2,3.25)); I=[(r.scan,r.row,r.col,r.z_mm,r.diameter/2,None) for r in P]+[(q.scan,q.row,q.col,q.z_mm,None,q.r_px)]; print([ (round(r.diameter,1),r.type,r.n_versions_missed) for r in P],b)
    for ax,l,(s,r,co,zm,rad,rp) in zip(A.flat,'abcd',I):
        z=np.load(D+f'vol/{s}.npz'); v=z['vol']; sp=float(z['spacing']); k=int(round(zm-float(z['z0']))); h=int(round(25/sp)); r0=int(np.clip(round(r),h,v.shape[0]-h)); c0=int(np.clip(round(co),h,v.shape[1]-h)); ax.imshow(v[r0-h:r0+h,c0-h:c0+h,int(np.clip(k,0,v.shape[2]-1))],cmap='gray',vmin=0,vmax=255,interpolation='bicubic'); ax.axis('off')
        y,x=r-(r0-h),co-(c0-h); ax.add_patch(Circle((x,y),rad/sp*1.25,fill=False,ec='#FFD400',lw=1.1,ls='--') if rad else Rectangle((x-rp,y-rp),2*rp,2*rp,fill=False,ec='#FF5A36',lw=1.2)); L=10/sp; ax.plot([2*h-5-L,2*h-5],[2*h-6]*2,color='white',lw=1.8); ax.text(2*h-5-L/2,2*h-9,'10 mm',color='white',ha='center',va='bottom',fontsize=7.5); ax.text(3,4,f'({l})',color='white',va='top',fontsize=9,bbox=dict(fc='black',ec='none',pad=1))
    f.subplots_adjust(wspace=.03,hspace=.03); save(f,'Figure_2')
def fig3():
    f,A=plt.subplots(2,1,figsize=(3.2,4.7),sharex=True)
    for ax,s,l in zip(A,('lidc_test','nlst501'),'ab'):
        for v in V: r=J(f'eval_{v}_s0')[s]['froc']; ax.plot([float(k) for k in r],[100*x for x in r.values()],ls=LS[v],marker=MK[v],color=CO[v],ms=3.8,lw=.9,label=N[v])
        ax.set_xscale('log',base=2); ax.set_xticks([.125,.25,.5,1,2,4,8]); ax.set_xticklabels(['1/8','1/4','1/2','1','2','4','8']); ax.set_ylim(0,100); ax.set_ylabel('Sensitivity (%)'); ax.axvline(1,color='.45',ls=':',lw=.8); ax.spines[['top','right']].set_visible(False); ax.text(.02,.97,f'({l})',transform=ax.transAxes,va='top',fontsize=9.5)
    A[1].set_xlabel('False Positives per Scan (count)'); h,la=A[0].get_legend_handles_labels(); f.legend(h,la,ncol=3,frameon=False,fontsize=7.6,loc='lower center',bbox_to_anchor=(.54,-.09),columnspacing=1,handlelength=2.4); f.subplots_adjust(hspace=.08); save(f,'Figure_3')
def fig4():
    a=J('analysis_primary')['lidc_test']['jaccard']; b=J('analysis_primary')['nlst501']['jaccard']; g=lambda d,x,y:d.get(f'{x}|{y}',d.get(f'{y}|{x}')); M=np.full((8,8),np.nan)
    for i in range(8):
        for j in range(8):
            if i>j: M[i,j]=g(a,V[i],V[j])
            if i<j: M[i,j]=g(b,V[i],V[j])
    f,ax=plt.subplots(figsize=(3.2,3.1)); im=ax.imshow(np.ma.masked_invalid(M),cmap='Blues',vmin=.4,vmax=.9)
    for i in range(8):
        for j in range(8):
            if i!=j: ax.text(j,i,f'{M[i,j]:.2f}',ha='center',va='center',fontsize=7.2,color='white' if M[i,j]>.68 else 'black')
    ax.set_xticks(range(8)); ax.set_yticks(range(8)); ax.set_xticklabels([N[v] for v in V],rotation=55,ha='right',rotation_mode='anchor',fontsize=7.6); ax.set_yticklabels([N[v] for v in V],fontsize=7.6); ax.tick_params(length=0); [s.set_visible(False) for s in ax.spines.values()]; c=f.colorbar(im,ax=ax,fraction=.046,pad=.03); c.set_label('Jaccard Index (dimensionless)',fontsize=8); c.outline.set_visible(False); c.ax.tick_params(labelsize=7.5); save(f,'Figure_4')
P2=json.load(open('/data/paper13_ije/src/posthoc2.json'))
def fig5():
    K=[('lidc','LIDC-IDRI'),('nlst2','NLST,\n$\\geq$2 readers'),('nlst3','NLST,\n$\\geq$3 readers')]; f,A=plt.subplots(2,1,figsize=(3.2,3.9),sharex=True); w=.36
    for ax,k,l,yl,yt in zip(A,('recovered','lost'),'ab',('Recovered (% of Missed)','Lost (% of Found)'),(38,19)):
        for s,g,lab,h,co in ((-.5,'version','Newer version','','#56B4E9'),(.5,'reseed','Same version, trained again','////','white')):
            e=100*np.array([P2[x+'|all'][g][k] for x,_ in K]); x=np.arange(3)+s*w; ax.bar(x,e[:,0],w,color=co,hatch=h,ec='black',lw=.6,label=lab); ax.errorbar(x,e[:,0],yerr=[e[:,0]-e[:,1],e[:,2]-e[:,0]],fmt='none',ecolor='black',lw=.8,capsize=2.5)
            for a_,b_,t in zip(x,e[:,0],e[:,2]): ax.text(a_,t+.02*yt,f'{b_:.1f}',ha='center',fontsize=7.8)
        ax.set_ylim(0,yt); ax.set_ylabel(yl); ax.spines[['top','right']].set_visible(False); ax.text(.01,1.0,f'({l})',transform=ax.transAxes,va='top',fontsize=9.5)
    A[0].legend(frameon=False,fontsize=7.8,loc='upper right',bbox_to_anchor=(1.02,1.06)); A[1].set_xticks(range(3)); A[1].set_xticklabels([l for _,l in K]); A[1].set_xlabel('Test Set and Reference Rule'); f.subplots_adjust(hspace=.12); save(f,'Figure_5')
def ga():
    f=plt.figure(figsize=(6.6,2.5)); a=f.add_axes([0,0,.29,1]); a.axis('off'); a.set_xlim(0,100); a.set_ylim(0,100)
    for y,t in ((70,'Eight YOLO versions\n(YOLOv5n to YOLO26n)'),(39,'One training recipe,\nchest CT, 629 scans'),(8,'Tests: LIDC-IDRI (179)\nand NLST (492 scans)')): a.add_patch(Rectangle((4,y),90,22,fc='white',ec='black',lw=.8)); a.text(49,y+11,t,ha='center',va='center',fontsize=9)
    for y in (70,39): a.annotate('',xy=(49,y-9),xytext=(49,y),arrowprops=dict(arrowstyle='-|>',lw=.8,color='black',shrinkA=0,shrinkB=0))
    b=f.add_axes([.385,.2,.2,.6]); y=[PH['lidc|1']['jac'],PH['nlst2|1']['jac']]; z=[PH['lidc|1']['jac_indep'],PH['nlst2|1']['jac_indep']]; x=np.arange(2); b.bar(x-.19,y,.36,color='#56B4E9',ec='black',lw=.6,label='Observed'); b.bar(x+.19,z,.36,color='white',hatch='////',ec='black',lw=.6,label='If independent'); [b.text(i-.19,v+.02,f'{v:.2f}',ha='center',fontsize=8) for i,v in enumerate(y)]; [b.text(i+.19,v+.02,f'{v:.2f}',ha='center',fontsize=8) for i,v in enumerate(z)]
    b.set_xticks(x); b.set_xticklabels(['LIDC-IDRI','NLST']); b.set_ylim(0,1.12); b.set_ylabel('Jaccard Index of Misses'); b.spines[['top','right']].set_visible(False); b.legend(frameon=False,fontsize=7.6,loc='upper left',bbox_to_anchor=(-.05,1.3),ncol=1); f.text(.47,.02,'Versions miss the same nodules',ha='center',fontsize=9,weight='bold')
    c=f.add_axes([.72,.2,.26,.6]); K=['lidc','nlst2']; 
    for s,g,h,co,l in ((-.19,'version','','#56B4E9','Newer version'),(.19,'reseed','////','white','Same version, trained again')):
        v=[100*P2[q+'|all'][g]['recovered'][0] for q in K]; c.bar(x+s,v,.36,color=co,hatch=h,ec='black',lw=.6,label=l); [c.text(i+s,t+.5,f'{t:.0f}%',ha='center',fontsize=8) for i,t in enumerate(v)]
    c.set_xticks(x); c.set_xticklabels(['LIDC-IDRI','NLST']); c.set_ylim(0,31); c.set_ylabel('Missed Nodules Recovered (%)'); c.spines[['top','right']].set_visible(False); c.legend(frameon=False,fontsize=7.6,loc='upper left',bbox_to_anchor=(.0,1.3)); f.text(.83,.02,'Updating is little better than retraining',ha='center',fontsize=9,weight='bold'); save(f,'Graphical_Abstract')
for k in (sys.argv[1:] or ['fig1','fig2','fig3','fig4','fig5','ga']): globals()[k]()
