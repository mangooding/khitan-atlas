"""Test each horizontal gap with variable side margins. No restoration."""
import sys
from pathlib import Path
from collections import deque
from edge12 import np, ImageFilter, both, witnesses, read, put, getboxes


def extents(mask):
    """Inclusive left and right excess needed to reach a connected component."""
    h,w=mask.shape
    pixels=mask.tolist()
    for i in range(h):
        for j in range(w):
            if not pixels[i][j]:
                continue
            queue=deque([(i,j)])
            pixels[i][j]=False
            lo=hi=j
            while queue:
                a,b=queue.popleft()
                lo=min(lo,b)
                hi=max(hi,b)
                for x,y in ((a-1,b),(a+1,b),(a,b-1),(a,b+1)):
                    if 0<=x<h and 0<=y<w and pixels[x][y]:
                        pixels[x][y]=False
                        queue.append((x,y))
            yield lo,w-1-hi


def spans(mask,base):
    w=mask.shape[1]
    # Staying inside the smaller band is equivalent to clipping a path at
    # the last contact with its left edge and first subsequent right contact.
    parts=list(extents(mask))
    def best(values,cap):
        x=min(values,default=w)
        return x if x<=cap else w
    symmetric=best((max(x,y)for x,y in parts),(w-1)//2)
    left=best((x for x,y in parts if y<=base), w-base-1)
    right=best((y for x,y in parts if x<=base), w-base-1)
    return symmetric,left,right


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
                band=ar[low:high+1,l:r]<=int(threshold)
                w=r-l
                base=round(.06*w)
                mid=w//4
                a,u,v=spans(band,base)
                assert (a<=base)==(int(cost)>0)==(u<=base)==(v<=base)
                category=('全宽' if a==0 else '原通' if a<=base else
                          '中阻' if a>mid else '两可' if max(u,v)<=mid else
                          '左缘' if u<=mid else '右缘' if v<=mid else '两缘')
                rows.append([k,s,edge,near,flag,w,base,mid,*[n if n<w else '—' for n in (a,u,v)],category])
    put('flank15.tsv','字位 图本 边 邻位 灰度 横宽 旧裁 四分之一 对裁 左单裁 右单裁 判断',rows)


if __name__=='__main__':
    run(witnesses(*map(Path,sys.argv[1:])))
