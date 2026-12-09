import sys
from PIL import Image, ImageDraw, ImageFont
P=sys.argv[1]; OUT=sys.argv[2]
L=lambda k: Image.open(f'{P}/p_{k}.png')
rows=[['ct_tooth','ct_vert','csp','rhizo','sphyrna'],['cb_ant','cb_post','pristis'],['aeto','dasy']]
GAP=70; M=50; LAB=70
f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',46)
rw=[sum(L(k).width for k in r)+GAP*(len(r)-1) for r in rows]
W=max(rw)+2*M
H=M+sum(max(L(k).height for k in r)+LAB for r in rows)+GAP*(len(rows)-1)+M
c=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(c)
y=M; n=1; order=[]
for r,w in zip(rows,rw):
    h=max(L(k).height for k in r)
    # distribute extra width evenly between panels
    extra=(W-2*M-w)/(len(r)) ; x=M+extra/2
    for k in r:
        im=L(k); px=int(x); py=y+LAB+(h-im.height)
        c.paste(im,(px,py)); d.text((px,y+5),str(n),fill=(255,255,255),font=f)
        order.append((n,k)); n+=1; x+=im.width+GAP+extra
    y+=LAB+h+GAP
c.save(f'{OUT}.tif',dpi=(300,300),compression='tiff_lzw')
c.save(f'{OUT}.png',dpi=(300,300))
print(c.size, 'width at 300 dpi = %.0f mm'%(c.width/300*25.4)); print(order)
