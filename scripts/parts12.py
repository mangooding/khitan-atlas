"""Six inscriptions held out in turn. Compare the two proposed shapes independently."""
from collections import Counter
import sys
from pathlib import Path
from bridge11 import witnesses, getboxes, read, put
from PIL import Image
import numpy as np


def test():
    # Sources and references in witness11.tsv B01–05, checked against inlays12.
    samples=[('萧','07.12','兄'),('祺','15.46','兄'),('北','17.27','兄'),
             ('祺','09.09','坐'),('祺','15.23','坐'),('習','06.05','牛'),
             ('習','18.16','牛'),('昌','08.05','尤'),('昌','09.12','尤'),
             ('準','31.11','E33D')]
    out=[]
    for s,k,v in samples:
        c=Counter(y for x,j,y in samples if x!=s)
        top=sorted(y for y in c if c[y]==max(c.values()))
        out.append([s,k,v,' '.join(f'{y}×{c[y]}' for y in sorted(c)),int(v in c),
                    ' '.join(top),'失' if v not in top else '并' if len(top)>1 else '中'])
    return out


def nearby(images):
    # Each score uses only one physical position in each stream. No pooling of plates.
    tests={'K15.24':('G100','G119'),'K13.36':('G098',)}
    rows=read('khitan.tsv')
    out=[]
    for name,img,bx in zip(('Y57','N25'),images,getboxes()):
        for crop in (0,6,12):
            def sample(k):
                l,t,r,b=bx[k]
                a=img.crop((l,t,r,b)).resize((80,80),Image.Resampling.BILINEAR)
                x=np.asarray(a,dtype=float)[crop:80-crop,crop:80-crop]
                return (x-x.mean())/x.std()
            def score(a,b,shift):
                # Maximum correlation on a constant centre, no wraparound.
                return max(np.mean(a[5:-5,5:-5]*b[5+i:len(b)-5+i,5+j:len(b)-5+j])/
                           np.sqrt(np.mean(a[5:-5,5:-5]**2)*
                                   np.mean(b[5+i:len(b)-5+i,5+j:len(b)-5+j]**2))
                           for i in range(-shift,shift+1) for j in range(-shift,shift+1))
            for k,forms in tests.items():
                candidates=[k]+[t for t,g,*_ in rows if g in forms and t!=k]
                pairs=[(k,c)for c in candidates[1:]]
                if k=='K13.36':
                    pairs.append(tuple(candidates[1:]))
                for shift in (0,5):
                    for a,b in pairs:
                        out.append([name,crop,shift,a,b,'%.5f'%score(sample(a),sample(b),shift)])
    return out


if __name__=='__main__':
    put('six12.tsv','留出 午起 第四形 余碑分布 有例 最高频 结果',test())
    put('near12.tsv','图本 内收 平移 甲 乙 灰度余弦',
        nearby(witnesses(*map(Path,sys.argv[1:]))))
