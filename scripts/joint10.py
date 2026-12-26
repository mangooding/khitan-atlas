"""Measure the darkest possible transverse paths, and recheck a common gap from both adjoining positions."""
import numpy as np
from pathlib import Path
import sys
from analysis8 import getboxes,prepare
from routes9 import route
from build import put,read

def both(k,edge,boxes):
    n=int(k[-2:])+(1 if edge else -1)
    k2=k[:4]+str(n).zfill(2)
    l,t,r,b=boxes[k]
    # Restrict a shared edge to the central area of the union in x and
    # to the intersection of the two independent search bands in y.
    z=b if edge else t
    if k2 not in boxes:return k2,l,r,z,t,b,None
    u,h,v,j=boxes[k2]
    return k2,min(l,u),max(r,v),z,t,b,(h if edge else j,j-h)

def level(im,z,l,r,lo,hi,frac):
    inc=round((r-l)*(1-frac)/2)
    a=im[lo:hi+1,l+inc:r-inc]
    base=z-lo
    # A transverse path exists at this threshold, but none one level lower.
    low,high=-1,255
    while high-low>1:
        m=(low+high)//2
        if route(a<=m,base):high=m
        else:low=m
    pa=route(a<=high,base)
    return high,[(x+l+inc,y+z)for y,x in pa]
def detail(imgs,bb):
    out=[]
    for i,(img,boxes) in enumerate(zip(imgs,bb)):
        ar=np.asarray(img)
        th=[120,104][i]
        for k,s,*_ in read('review9.tsv'):
            if s=='暂界':continue
            for edge in [0,1]:
                k2,l,r,z,t,b,other=both(k,edge,boxes)
                for frac in [.20,.25,.32]:
                    h=round((b-t)*frac)
                    lo,hi=z-h,z+h
                    if other:
                        h2=round(other[1]*frac)
                        lo,hi=max(lo,other[0]-h2),min(hi,other[0]+h2)
                    for width in [.76,.88]:
                        v,pa=level(ar,z,l,r,lo,hi,width)
                        out.append([k,['Y57','N25'][i],['顶','底'][edge],k2 if other else '缘',
                                    round(frac*100),round(width*100),z,lo,hi,v,th-v,
                                    min(y for x,y in pa),max(y for x,y in pa),
                                    len([1 for x,y in pa if ar[y,x]>th]),' '.join(f'{x},{y}'for x,y in pa)])
    return out

if __name__=='__main__':
    put('joint10.tsv','位置 图本 边 邻位 高百分比 宽百分比 原界 起 讫 首通阈 余量 上端 下端 超阈点 路径',
        detail(prepare(*map(Path,sys.argv[1:])),getboxes()))
