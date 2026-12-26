"""Test a transverse gap with a finite thickness on both sides of the path.
Keep both the local threshold and the original shared window from edge12.
The stencil is vertical so the x endpoints do not need extrapolation.
"""
from pathlib import Path
from collections import deque
import sys
from edge12 import read,put,witnesses,getboxes,both,np,ImageFilter


def across(a):
    h,w=a.shape
    remains=a.tolist()
    queue=deque((i,0) for i in range(h) if remains[i][0])
    for i,c in queue:
        remains[i][0]=False
    while queue:
        i,j=queue.popleft()
        if j==w-1:
            return True
        for y,x in ((i,j+1),(i-1,j),(i+1,j),(i,j-1)):
            if 0<=y<h and x>=0 and remains[y][x]:
                remains[y][x]=False
                queue.append((y,x))
    return False


def radius(a):
    r=-1
    while a.shape[0] and across(a):
        r+=1
        a=a[:-2]&a[1:-1]&a[2:]
    return r


def measure(imgs):
    base=read('edge12.tsv')
    out=[]
    for i,(img,boxes)in enumerate(zip(imgs,getboxes())):
        for flag,im in [('原图',img),('平滑',img.filter(ImageFilter.GaussianBlur([1.15,.4][i])))]:
            ar=np.asarray(im)
            for k,src,side,neighbor,tag,th,t4,*_ in base:
                if src!=['Y57','N25'][i] or tag!=flag:continue
                k2,l,r,z,t,b,other=both(k,int(side=='底'),boxes)
                h=round((b-t)*.32)
                lo,hi=z-h,z+h
                if other:
                    h2=round(other[1]*.32)
                    lo,hi=max(lo,other[0]-h2),min(hi,other[0]+h2)
                inc=round((r-l)*.06)
                a=ar[lo:hi+1,l+inc:r-inc]
                g=radius(a<=int(th))
                assert (g>=0)==(int(t4)<=int(th))
                wid=max(0,2*g+1)
                unit=min(b-t,other[1])if other else b-t
                out.append([k,src,side,neighbor,flag,th,unit,wid,f'{100*wid/unit:.2f}'])
    return out


if __name__=='__main__':
    put('width13.tsv','字位 版本 边 邻位 灰度 阈值 参照格高 通路厚度像素 占格高百分比',
        measure(witnesses(*map(Path,sys.argv[1:]))))
