"""Remove one band from four-position spans, fit on the other three and
score the held-out band at the fitted offset. Coordinates belong to a
resized image. No band is assumed to delimit a letter.
"""
import sys
import numpy as np
from PIL import Image
from pypdf import PdfReader
from shape22 import read, write, norms


def holdout(path, version, page, rotate, name, first):
    raw = PdfReader(path).pages[page - 1].images[0].image.convert('L')
    if rotate:
        raw = raw.transpose(Image.Transpose.ROTATE_90)
    boxes = {r[0]: tuple(map(int, r[first:first+4])) for r in read(name)}
    keys = [r[0] for r in read('khitan')]
    starts, strips = [], []
    for i in range(len(keys)-3):
        if keys[i][:3] != keys[i+3][:3]:
            continue
        rects = [boxes[k] for k in keys[i:i+4]]
        box = (min(r[0] for r in rects), rects[0][1], max(r[2] for r in rects), rects[-1][3])
        starts.append(keys[i])
        strips.append(np.asarray(raw.crop(box).resize((16, 64), Image.Resampling.BILINEAR)))
    assert len(starts) == 447
    raw_pixels = np.array(strips, dtype=float)
    pairs = [(a, b) for x, y, *_ in read('stable22') for a,b in [(x,y),(y,x)]]
    sources = [starts.index(a) for a, _ in pairs]
    targets = [starts.index(b) for _, b in pairs]
    offset = [(y,x) for y in range(7) for x in range(5)]
    bands = np.arange(3, 61) // 16
    centre = raw_pixels[sources, 3:61, 2:14]
    for band in range(4):
        hide = bands == band
        train = norms(centre[:,~hide,:])
        test = norms(centre[:,hide,:])
        best = np.full((len(pairs),len(starts)), -2.)
        score = np.empty_like(best)
        opt = np.empty_like(best,dtype=int)
        for ix,(y,x) in enumerate(offset):
            current = raw_pixels[:,y:y+58,x:x+12]
            fit = train @ norms(current[:,~hide,:]).T
            take = fit > best
            opt[take] = ix
            score[take] = (test @ norms(current[:,hide,:]).T)[take]
            best[take] = fit[take]
        for n,(a,b) in enumerate(pairs):
            valid = np.array([k[:3] != a[:3] for k in starts])
            j = targets[n]
            assert valid[j]
            dy, dx = offset[opt[n,j]]
            stats = []
            for mat in (best,score):
                s = np.where(valid,mat[n],-np.inf)
                stats.extend([1+int((s > s[j]).sum()), '%.4f' % s[j], starts[s.argmax()]])
            yield [version,a,b,band+1,int(valid.sum()),dy-3,dx-2,*stats]


if __name__ == '__main__':
    y,n = sys.argv[1:]
    results = list(holdout(y,'Y57',9,True,'third_frames',5))
    results.extend(holdout(n,'N25',6,False,'frames',13))
    write('mask','本 本起 比起 遮段 候选 纵移 横移 余段名次 余段相关 余段首选 遮段名次 遮段相关 遮段首选',results)
