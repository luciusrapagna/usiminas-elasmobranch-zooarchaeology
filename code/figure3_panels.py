import sys, json, numpy as np, scipy.ndimage as nd
from PIL import Image, ImageDraw, ImageFont
D=sys.argv[1]; OUT=sys.argv[2]
figs={}; labs={}
for g in ['008','009','010']:
    im=Image.open(f'{D}/g{g}.tif').convert('RGB'); a=np.asarray(im)
    lab,n=nd.label(nd.binary_dilation(np.asarray(im.convert('L')).astype(int)>40,iterations=3))
    figs[g]=a; labs[g]=lab
def find_bar(g,x0,y0,x1,y1):
    a=figs[g][y0:y1,x0:x1]; m=(a.min(2)>200)
    l,n=nd.label(m); best=None
    for i,sl in enumerate(nd.find_objects(l)):
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if 8<=h<=22 and 40<=w<=320 and (best is None or w>best[2]-best[0]):
            best=(x0+sl[1].start,y0+sl[0].start,x0+sl[1].stop,y0+sl[0].stop)
    assert best, (g,x0,y0)
    print('bar',g,best); return best
def panel(g,ids,extra=()):
    lab=labs[g]; a=figs[g]
    mask=np.zeros(lab.shape,bool)
    for i in ids: mask|=nd.binary_fill_holes(lab==i+1)
    for (x0,y0,x1,y1) in extra: mask[y0:y1,x0:x1]=True
    ys,xs=np.nonzero(mask); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    sub=a[y0:y1,x0:x1].copy(); sub[~mask[y0:y1,x0:x1]]=0
    return Image.fromarray(sub)
P={}
P['ct_tooth']=panel('008',[9,8,21])
P['ct_vert']=panel('010',[2,24,37,55])
P['cb_ant']=panel('010',[62,73,85,109])
P['cb_post']=panel('010',[113,114,116,133])
P['csp']=panel('010',[6,19,32,45])
P['rhizo']=panel('010',[7,20,35],[find_bar('010',1500,540,1762,620)])
P['sphyrna']=panel('010',[101,98,108,107])
P['pristis']=panel('009',[10,11,22])
P['aeto']=panel('009',[30,36],[find_bar('009',1400,935,1700,984)])
P['dasy']=panel('009',[43,44,38,47],[find_bar('009',820,935,1060,984)])
for k,v in P.items(): v.save(f'{OUT}/p_{k}.png')
print({k:v.size for k,v in P.items()})
