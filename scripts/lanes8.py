"""Raw resolution edge tests. Requires Y57.pdf and N5319.pdf, as in frames7.py."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageFilter
from build import put,read
from pypdf import PdfReader
from third import verify

# Each candidate is on the grid between neighbouring rows. The path cannot
# step through a shared foreground pixel at a corner.
def passage(fg):
    cross=fg[1:] & fg[:-1]
    h,w=cross.shape
    rad=h//2
    # A four-connected path through the background, with at most one vertical
    # step per column. Record how many columns must touch foreground.
    cost=fg[:-1].astype(int)
    def solve(strict):
        bad=cost if strict else cross.astype(int)
        step=2
        delta=np.abs(np.arange(h)-rad)
        cut=1000000*bad+delta[:,None]
        acc=cut[:,0];ops=[]
        for j in range(1,w):
            diag=np.zeros((2,h),dtype=int)
            if strict:
                diag[0,1:]=cost[:-1,j]*1000000
                diag[1,:-1]=cost[1:,j]*1000000
            else:
                diag[0,1:]=(fg[1:-1,j]&fg[1:-1,j-1])*1000000
                diag[1,:-1]=(fg[1:-1,j]&fg[1:-1,j-1])*1000000
            left=np.pad(acc,(1,1),constant_values=10**10)
            variants=np.stack((acc,left[:-2]+step+diag[0],left[2:]+step+diag[1]))
            ops.append(np.array([0,-1,1])[variants.argmin(0)])
            acc=variants.min(0)+cut[:,j]
        path=[int(acc.argmin())]
        for op in reversed(ops):path.append(int(path[-1]+op[path[-1]]))
        return int(acc.min()//1000000),[r-rad for r in path[::-1]]
    loose,path=solve(False)
    strict,q=solve(True)
    return loose,strict,q if not strict else path

def run(y,n):
    out=[]
    take=[r[0] for r in read('review7.tsv') if r[1]!='暂界']
    for k in take+['K04.13','K04.14','K08.01','K08.02','K07.11','K04.31','K04.32','K17.05']:
        for tag,img,f,idx,threshold in [('Y57',y,'third_frames.tsv',5,120),('N25',n,'frames.tsv',13,104)]:
            row=next(r for r in read(f)if r[0]==k)
            l,t,r,b=map(int,row[idx:idx+4])
            trim=round((r-l)*.12)
            rad=max(4,round(.14*(b-t)))
            for edge,base in [('顶',t),('底',b)]:
                arr=np.array(img.crop((l+trim,base-rad-1,r-trim,base+rad+1)))
                loose,strict,path=passage(arr>threshold)
                low,_,_=passage(arr>threshold-15)
                wide,_,_=passage(np.array(img.crop((l+trim//2,base-rad-1,r-trim//2,base+rad+1)))>threshold)
                out.append([k,tag,edge,base,rad,arr.shape[1],loose,strict,low,wide,min(path),max(path),','.join(map(str,path))])
    return out

def native(yfn,nfn):
    for fn,tag in ((yfn,'Y57'),(nfn,'N25')):
        verify(fn,next(r[-1]for r in read('sources.tsv')if r[0]==tag))
    y=PdfReader(yfn).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    n=PdfReader(nfn).pages[5].images[0].image.convert('L')
    return run(y.filter(ImageFilter.GaussianBlur(1.15)),n.filter(ImageFilter.GaussianBlur(.4)))

if __name__=='__main__':
    put('lanes8.tsv','字位 图本 边 旧坐标 半径 区宽 障碍 空行障碍 降阈障碍 放宽障碍 最小偏移 最大偏移 逐列偏移',native(*map(Path,sys.argv[1:])))
