"""How much does allowing corner-touching pixels change a proposed boundary?"""
import sys
from pathlib import Path
from heapq import heappop, heappush, heapify
from bridge11 import witnesses, both, getboxes, ImageFilter, np, read, put


def barrier(a,diagonal):
    """Minimum possible maximum grey value along a path from left to right."""
    H,W=a.shape
    data=a.tolist()
    todo=[(row[0],i,0)for i,row in enumerate(data)]
    heapify(todo)
    seen=set()
    dirs=[(1,0),(-1,0),(0,1),(0,-1)]
    if diagonal:
        dirs.extend([(1,1),(1,-1),(-1,-1),(-1,1)])
    while todo:
        t,y,x=heappop(todo)
        if x==W-1:
            return t
        if (y,x)in seen:
            continue
        seen.add((y,x))
        for i,j in dirs:
            u,v=y+i,x+j
            if 0<=u<H and 0<=v<W and (u,v)not in seen:
                heappush(todo,(max(t,data[u][v]),u,v))


def compare(images):
    out=[]
    b11=[r for r in read('bridge11.tsv')if r[5]=='32']
    for n,(img,boxes) in enumerate(zip(images,getboxes())):
        for flag,im in [('原图',img),('平滑',img.filter(ImageFilter.GaussianBlur([1.15,.4][n])))]:
            ar=np.asarray(im)
            for k,s,edge,near,f,_,aa,bb,th,cost,*_ in b11:
                if s!=['Y57','N25'][n] or f!=flag:
                    continue
                k2,l,r,z,t,b,other=both(k,int(edge=='底'),boxes)
                h=round((b-t)*.32)
                lo,hi=z-h,z+h
                if other:
                    h2=round(other[1]*.32)
                    lo,hi=max(lo,other[0]-h2),min(hi,other[0]+h2)
                inc=round((r-l)*.06)
                band=ar[lo:hi+1,l+inc:r-inc]
                u,v=barrier(band,False),barrier(band,True)
                t0=int(th)
                assert v<=u and (u<=t0)==(int(cost)==0)
                out.append([k,s,edge,near,flag,t0,u,v,t0-u,t0-v,
                            '贯通' if t0>=u else '仅对角' if t0>=v else '仍隔'])
    return out


if __name__=='__main__':
    put('edge12.tsv','位置 图本 边 邻位 灰度 取阈 四邻 八邻 四邻余量 八邻余量 通断',
        compare(witnesses(*map(Path,sys.argv[1:]))))
