import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
P=sys.argv[1]; OUT=sys.argv[2]
plt.rcParams['font.family']='Arial'
ant=[6.2,8.8,9.6,10,10.4,10.4,10.4,10.5,10.6,10.7,10.8,10.8,10.8,13.3,13.3]
post=[3.8,7.1,7.5,7.5,8.1,8.3,8.3,8.4,9.1,9.4,9.6,9.9,9.9,11.3,11.4,12,12.6,12.7]
cb=lambda v:[63.2+16.7*x for x in v]
CL=["Below or near size at maturity","Mostly at or above size at maturity","Mostly at or above size at maturity","Juveniles if "+r"$\it{S.\ zygaena}$"+" or "+r"$\it{S.\ mokarran}$"+";\nnot assessable for "+r"$\it{S.\ lewini}$"+" (Compagno, 1984)"]
rows=[
 ("ct_vert","Carcharias taurus","vertebral centrum (MNUFRJ-ZA-570)",[36.786+10.753*x for x in [14.4,10.8]],"TL",
   [("span",190,195,"maturity ♂ ","right"),("line",220,None," maturity ♀","left")]),
 ("cb_ant","Carcharhinus brevipinna","anterior centrum (MNUFRJ-ZA-567)",cb(ant),"TL",
   [("span",60,75,"birth","center"),("span",159,203,"maturity (♂ 159–203, ♀ 170–200)","center"),("line",278,None,"max. 278","center")]),
 ("cb_post","Carcharhinus brevipinna","posterior centrum (MNUFRJ-ZA-568)",cb(post),"TL",
   [("span",60,75,"birth","center"),("span",159,203,"maturity (♂ 159–203, ♀ 170–200)","center"),("line",278,None,"max. 278","center")]),
 ("sphyrna","Sphyrna sp.","vertebral centrum (MNUFRJ-ZA-572)",[99.8,105.0],"FL",[]),
]
def cls(v,mat):
    if mat is None: return ""
    j=sum(x<mat for x in v); return f"<{mat} cm: {j}/{len(v)}"
fig=plt.figure(figsize=(7.1,6.8),dpi=600)
gs=fig.add_gridspec(len(rows),2,width_ratios=[1.05,1.6],hspace=0.75,wspace=0.06,left=0.02,right=0.97,top=0.93,bottom=0.07)
ax0=None
for i,(k,sp,el,v,u,refs) in enumerate(rows):
    a=fig.add_subplot(gs[i,0]); im=Image.open(f'{P}/p_{k}.png')
    a.imshow(im); a.set_facecolor('black'); a.set_xticks([]); a.set_yticks([])
    for s in a.spines.values(): s.set_visible(False)
    a.text(-0.02,1.02,chr(65+i),transform=a.transAxes,fontsize=10,fontweight='bold',va='bottom',color='white')
    b=fig.add_subplot(gs[i,1],sharex=ax0); ax0=ax0 or b
    for kind,x0,x1,lab,ha in refs:
        if kind=='span': b.axvspan(x0,x1,color='#d9d9d9',zorder=0)
        else: b.axvline(x0,color='#b2402b',ls='--',lw=0.8,zorder=1)
        b.text((x0 if ha=='right' else x1) if kind=='span' and ha!='center' else (x0 if kind=='line' else (x0+x1)/2),1.0,lab,transform=b.get_xaxis_transform(),fontsize=6,ha=ha,va='bottom',color='0.3')
    rng=np.random.default_rng(i); yy=rng.uniform(-0.25,0.25,len(v))
    b.scatter(v,yy,s=14,color='#1f5f8b',alpha=0.8,linewidths=0,zorder=3)
    if len(v)>=5:
        b.boxplot(v,orientation="horizontal",positions=[0],widths=0.5,showfliers=False,medianprops=dict(color='black',lw=1),boxprops=dict(color='0.4'),whiskerprops=dict(color='0.4'),capprops=dict(color='0.4'),zorder=2)
    b.set_ylim(-0.6,0.6); b.set_yticks([])
    b.text(0.99,0.06,CL[i],transform=b.transAxes,fontsize=6.5,ha='right',va='bottom',style='italic' if False else 'normal',color='#1f5f8b',fontweight='bold')
    mat=159 if 'brevipinna' in sp else None
    t=rf"$\it{{{sp.split()[0]}}}$ $\it{{{sp.split()[1]}}}$" if not sp.endswith('sp.') else rf"$\it{{{sp.split()[0]}}}$ sp."
    b.set_title(f"{t}, {el}\nn = {len(v)} measured centra ({u}: {min(v):.1f}–{max(v):.1f} cm)"+(f"; {cls(v,mat)}" if mat else ""),fontsize=6.5,loc='left',pad=10)
    for s in ['top','right','left']: b.spines[s].set_visible(False)
    b.tick_params(axis='x',labelsize=7)
    if i<len(rows)-1: plt.setp(b.get_xticklabels(),visible=False)
b.set_xlim(40,330); b.set_xlabel(r"Estimated body length (cm; TL, or FL for $\it{Sphyrna}$ sp.)",fontsize=7)
from matplotlib.patches import Rectangle
xb=max(ax.get_position().x1 for ax in fig.axes if ax.get_facecolor()[:3]==(0.0,0.0,0.0))
fig.canvas.draw(); xb=max(ax.get_tightbbox().x1 for ax in fig.axes if ax.get_facecolor()[:3]==(0.0,0.0,0.0))/fig.bbox.width+0.01
fig.patches.append(Rectangle((0,0),xb,1,transform=fig.transFigure,facecolor='black',edgecolor='none',zorder=-10))
fig.savefig(OUT+'.png'); fig.savefig(OUT+'.tif',pil_kwargs={'compression':'tiff_lzw'})
print('ok')
