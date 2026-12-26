"""Count the fewest bright pixels a grey gap must cross on the two printed witnesses."""
from pathlib import Path
import sys,heapq
import numpy as np
from PIL import Image,ImageFilter
from pypdf import PdfReader
from joint10 import both
from local10 import threshold
from analysis8 import getboxes
from third import verify
from build import read,put

def witnesses(y,n):
    for path,key in [(y,'Y57'),(n,'N25')]:
        verify(path,next(r[-1] for r in read('sources.tsv') if r[0]==key))
    yield PdfReader(y).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    yield PdfReader(n).pages[5].images[0].image.convert('L')

def crossing(a,th):
    """Lexicographic minimum of crossing cost and path length; never delete a pixel."""
    H,W=a.shape
    bright=(a>th).tolist()
    pending=[(int(bright[i][0]),1,i,0,None)for i in range(H)]
    heapq.heapify(pending)
    back={}
    while pending:
        cost,n,i,j,prev=heapq.heappop(pending)
        if (i,j)in back:continue
        back[i,j]=prev
        if j+1==W:
            v=(i,j);path=[]
            while v is not None:
                path.append(v);v=back[v]
            return cost,path[::-1]
        for r,c in ((i,j+1),(i-1,j),(i+1,j),(i,j-1)):
            if 0<=r<H and c>=0 and (r,c)not in back:
                heapq.heappush(pending,(cost+int(bright[r][c]),n+1,r,c,(i,j)))

def run(imgs):
    out=[]
    focus=[k for k,s,*_ in read('review10.tsv')if s!='暂界']
    controls=['K18.07','K18.08','K04.29','K16.24']
    for i,(img,boxes)in enumerate(zip(imgs,getboxes())):
        for code,im in [('原图',img),('平滑',img.filter(ImageFilter.GaussianBlur([1.15,.4][i])))]:
            ar=np.asarray(im)
            for k in focus+controls:
                for edge in [0,1]:
                    k2,l,r,z,t,b,other=both(k,edge,boxes)
                    ext=boxes[k2] if other else boxes[k]
                    x0,x1=sorted([(t+b)//2,(ext[1]+ext[3])//2])if other else [t,b]
                    aa=threshold(ar[x0:x1,l:r])
                    ab=threshold(ar[min(t,ext[1]):max(b,ext[3]),l:r])
                    th=min(aa,ab)
                    for per in (25,32):
                        h=round((b-t)*per/100)
                        lo,hi=z-h,z+h
                        if other:
                            h2=round(other[1]*per/100)
                            lo,hi=max(lo,other[0]-h2),min(hi,other[0]+h2)
                        inc=round((r-l)*.06)
                        cost,pa=crossing(ar[lo:hi+1,l+inc:r-inc],th)
                        pts=[(l+inc+v,lo+u)for u,v in pa]
                        out.append([k,['Y57','N25'][i],['顶','底'][edge],k2 if other else '缘',code,per,aa,ab,th,cost,
                                    ' '.join(f'{x},{y}'for x,y in pts if ar[y,x]>th),' '.join(f'{x},{y}'for x,y in pts)])
    return out
if __name__=='__main__':
    put('bridge11.tsv','位置 图本 边 邻位 灰度 带宽 半格阈 整格阈 取阈 最少亮点 亮点 路径',run(witnesses(*map(Path,sys.argv[1:]))))
