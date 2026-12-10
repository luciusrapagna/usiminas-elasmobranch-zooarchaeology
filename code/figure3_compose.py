"""Figure 3: specimens numbered 1-10, views of each specimen lettered a, b, c.
Panels are packed with a fixed gap so the views of one specimen stay together."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

P = sys.argv[1]; OUT = sys.argv[2]
def L(k, maxgap=90):
    """Panel image with internal blank column runs longer than maxgap trimmed."""
    im = Image.open(f'{P}/p_{k}.png').convert('RGB')
    a = np.asarray(im)
    blank = a.max(axis=(0, 2)) < 40
    keep, run = [], 0
    for x, b in enumerate(blank):
        run = run + 1 if b else 0
        if not (b and run > maxgap):
            keep.append(x)
    return Image.fromarray(a[:, keep])
rows = [['ct_tooth', 'ct_vert', 'csp', 'rhizo', 'sphyrna'], ['cb_ant', 'cb_post', 'pristis'], ['aeto', 'dasy']]
GAP = 110; M = 60; LAB = 70; LW = 34
fN = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 48)
fL = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 36)


def views(im):
    """Bounding boxes (y0, x0, y1, x1) of the views in a panel, scale bars excluded,
    ordered column by column (left to right), top to bottom within a column."""
    a = np.asarray(im).astype(int)
    m = ndi.binary_opening(a.max(2) > 40, iterations=2)
    lab, _ = ndi.label(m)
    bb = []
    for i, sl in enumerate(ndi.find_objects(lab)):
        if (lab[sl] == i + 1).sum() < 800:
            continue
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if h < 40 and w > 3 * h:      # scale bar
            continue
        bb.append((sl[0].start, sl[1].start, sl[0].stop, sl[1].stop))
    cols = []
    for b in sorted(bb, key=lambda b: b[1]):
        for c in cols:
            if b[1] < max(x[3] for x in c) - 20:   # overlaps this column horizontally
                c.append(b); break
        else:
            cols.append([b])
    return [b for c in cols for b in sorted(c)]


# each panel gets a left strip of width LW so letters never sit on the bones
rw = [sum(L(k).width + LW for k in r) + GAP * (len(r) - 1) for r in rows]
W = max(rw) + 2 * M
H = M + sum(max(L(k).height for k in r) + LAB for r in rows) + GAP * (len(rows) - 1) + M
c = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(c)
y = M; n = 1; log = []
for r, w in zip(rows, rw):
    h = max(L(k).height for k in r)
    x = M + (W - 2 * M - w) // 2
    for k in r:
        im = L(k); px = x + LW; py = y + LAB + (h - im.height)
        c.paste(im, (px, py))
        d.text((x, y + 5), str(n), fill=(255, 255, 255), font=fN)
        vs = views(im)
        for j, (y0, x0, y1, x1) in enumerate(vs):
            d.text((px + x0 - LW, py + y0), 'abcdef'[j], fill=(255, 255, 255), font=fL)
        log.append((n, k, len(vs)))
        n += 1; x += im.width + LW + GAP
    y += LAB + h + GAP
c.save(f'{OUT}.tif', dpi=(300, 300), compression='tiff_lzw')
c.save(f'{OUT}.png', dpi=(300, 300))
print(c.size, 'width at 300 dpi = %.0f mm' % (c.width / 300 * 25.4)); print(log)
