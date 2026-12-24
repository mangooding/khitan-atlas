"""Independent resampling at native resolution for 37 retained frames."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageOps
from pypdf import PdfReader
from build import put,read
from third import verify

def profile(ys,ns):
    ids=[r[0] for r in read('khitan.tsv')]
    calc=[]
    for k,_,_ in read('review6.tsv'):
        if k not in todo:continue
        i=ids.index(k)
        for img,label,box,levels in [(ys,'Y57',ypos[i][5:9],(120,148,176)),(ns,'N25',npos[i][13:17],(104,129,154))]:
            x,y,w,z=map(int,box)
            trim=round((w-x)*.12)
            win=max(4,round((z-y)*.14))
            for side,base in [('顶',y),('底',z)]:
                a=np.asarray(img.crop((x+trim,base-win-1,w-trim,base+win+1)))
                overlap=np.minimum(a[:-1],a[1:])
                counts=np.stack([(overlap>t).sum(axis=1) for t in levels])
                # Minimise the mean number of crossed columns over three thresholds.
                score=counts.sum(axis=0)
                cut=min(range(len(score)),key=lambda j:(score[j],abs(j-win),j))
                band=np.flatnonzero(counts[0]==0)-win
                calc.append([k,label,side,base,a.shape[1],win,cut-win,*counts[:,win],*counts[:,cut],
                             ' '.join(map(str,band)) or '—',','.join(map(str,score))])
    return calc

def generate(y,n):
    for fn,label in ((y,'Y57'),(n,'N25')):
        verify(fn,next(t[-1]for t in read('sources.tsv')if t[0]==label))
    ys=PdfReader(y).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    ns=PdfReader(n).pages[5].images[0].image.convert('L')
    return profile(ys.filter(ImageFilter.GaussianBlur(1.15)),ns.filter(ImageFilter.GaussianBlur(.4)))

todo={r[0] for r in read('review6.tsv') if r[1]!='暂界'}
ypos=read('third_frames.tsv')
npos=read('frames.tsv')
if __name__=='__main__':
    put('zones7.tsv','字位 版本 边 旧坐标 有效宽 搜索半径 最低合计偏移 旧低 旧中 旧高 新低 新中 新高 零跨列偏移 合计序列',generate(*map(Path,sys.argv[1:])))
