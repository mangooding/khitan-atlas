"""Minimal vertical extent of a four-neighbour dark path. Keep original pixels."""
from flank15 import np, ImageFilter, both, witnesses, read, put, getboxes, extents
from pathlib import Path
import sys


def reaches(b):
    return any(x==y==0 for x,y in extents(b))


def narrow(mask):
    """All shortest row intervals. A first spanning interval cannot skip a row."""
    h,w=mask.shape
    if not reaches(mask):
        return []
    # A path must touch both sides and some pixel in each column.
    starts=range(h)
    peaks=np.flatnonzero(mask[:,0]|mask[:,-1])
    low=int(np.argmax(mask,axis=0).max())
    high=int(h-1-np.argmax(mask[::-1],axis=0).max())
    def find(m,limit=False):
        out=[]
        for s in starts:
            if s>high or s+m>h:
                break
            if s+m<=low or not any(s<=z<s+m for z in peaks):
                continue
            b=mask[s:s+m]
            if b.any(axis=0).all() and reaches(b):
                out.append((int(s),int(s+m-1)))
                if limit:
                    break
        return out
    a,b=max(1,low-high+1),h
    while a<b:
        m=(a+b)//2
        if find(m,True):
            b=m
        else:
            a=m+1
    return find(b)


def run(images):
    rows=[]
    old=read('cut14.tsv')
    for name,image,boxes,radius in zip(('Y57','N25'),images,getboxes(),(1.15,.4)):
        for mode,im in [('原图',image),('平滑',image.filter(ImageFilter.GaussianBlur(radius)))]:
            ar=np.asarray(im)
            for k,s,edge,near,flag,threshold,unit,_,cost,_ in old:
                if (s,flag)!=(name,mode):
                    continue
                _,l,r,z,t,b,other=both(k,int(edge=='底'),boxes)
                h=round((b-t)*.32)
                low,high=z-h,z+h
                if other:
                    y,h2=other[0],round(other[1]*.32)
                    low,high=max(low,y-h2),min(high,y+h2)
                base=round(.06*(r-l))
                band=ar[low:high+1,l+base:r-base]<=int(threshold)
                ranges=narrow(band)
                assert bool(ranges)==(int(cost)>0)
                height=ranges[0][1]-ranges[0][0]+1 if ranges else None
                gaps=' '.join(f'{low+i-z}:{low+j-z}'for i,j in ranges)
                status=('隔' if not ranges else '直' if height==1 else '曲')
                rows.append([k,s,edge,near,flag,band.shape[1],z,low,high,height or '—',gaps or '—',status])
    put('band16.tsv','字位 图本 边 邻位 灰度 内宽 旧界 顶 底 最少行 相对起讫 通路',rows)


if __name__=='__main__':
    run(witnesses(*map(Path,sys.argv[1:])))
