import sys, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
out=sys.argv[1]
b={'anterior':[6.2,8.8,9.6,10,10.4,10.4,10.4,10.5,10.6,10.7,10.8,10.8,10.8,13.3,13.3],
'intermediate I':[6.9,7,7.3,7.6,7.9,8.2,8.3,8.3,8.5,8.8,8.8,8.8,8.9,9.1,9.3,10.2,10.2,10.2,10.5,10.5,10.5,10.6,10.7,10.7,10.7,11.4,11.4,11.5,11.5],
'intermediate II':[2.9,3.8,5.1,5.7,5.7,5.8,6.3,6.6,6.9,7.1,7.1,7.3,7.5,7.9,8,8,8,8,8.3,8.5,8.5,8.6,8.7,8.8,8.9,9.1,9.1,9.1,9.1,9.2,9.3,9.3,9.3,9.4,9.5,9.5,9.8,9.8,9.8,9.8,10.2,10.2,11.1,11.7,13.8,14.6,14.7],
'posterior':[3.8,7.1,7.5,7.5,8.1,8.3,8.3,8.4,9.1,9.4,9.6,9.9,9.9,11.3,11.4,12,12.6,12.7]}
groups=[]
for k,v in b.items(): groups.append((r"$\it{C.\ brevipinna}$"+f"\n{k}",[63.2+16.7*x for x in v],'TL',(159,170)))
groups.append((r"$\it{C.\ taurus}$",[36.786+10.753*x for x in [14.4,10.8]],'TL',(190,220)))
groups.append((r"$\it{C.\ carcharias}$"+"\n(TL from FL)",[(21+11.8*x+5.7441)/0.9442 for x in [12.6,15.3,16.2,16.6]],'TL',(350,400)))  # FL (Natanson 2002) -> TL with FL = 0.9442 TL - 5.7441 (Kohler et al. 1996)
groups.append((r"$\it{Sphyrna}$ sp."+"\n(FL)",[99.8,105.0],'FL',(None,None)))
fig,ax=plt.subplots(figsize=(7.5,4.6),dpi=600)
for i,(lab,vals,u,mat) in enumerate(groups):
    if len(vals)>=5:
        ax.boxplot(vals,positions=[i],widths=0.5,showfliers=False,medianprops=dict(color='black'),boxprops=dict(color='0.3'),whiskerprops=dict(color='0.3'),capprops=dict(color='0.3'))
    import random; random.seed(i)
    ax.scatter([i+random.uniform(-0.15,0.15) for _ in vals],vals,s=9,color='#1f5f8b',alpha=0.7,zorder=3,linewidths=0)
    ax.text(i,8,f"n = {len(vals)}",ha='center',fontsize=7)
    for m in mat:
        if m: ax.plot([i-0.35,i+0.35],[m,m],ls='--',lw=0.8,color='#b2402b')
ax.set_xticks(range(len(groups))); ax.set_xticklabels([g[0] for g in groups],fontsize=7)
ax.set_ylabel("Estimated body length (cm)",fontsize=8); ax.tick_params(axis='y',labelsize=7)
ax.set_ylim(0,420); ax.spines[['top','right']].set_visible(False)
fig.tight_layout(); fig.savefig(out+"/Figure6_body_size.png"); fig.savefig(out+"/Figure6_body_size.tiff",dpi=600,pil_kwargs={"compression":"tiff_lzw"})
