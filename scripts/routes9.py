"""Boundary diagnostics on two reproductions of the same text."""
from pathlib import Path
import sys
from collections import deque
import numpy as np
from build import put,read
from analysis8 import prepare,getboxes

def route(a,base):
    # Shortest four-connected background route. Traverse the whole band;
    # unlike lanes8, vertical steps within a column are unrestricted.
    h,w=a.shape
    order=sorted(range(h),key=lambda v:(abs(v-base),v))
    queue=deque((i,0)for i in order if a[i,0])
    seen={v:None for v in queue}
    while queue:
        v=queue.popleft()
        i,j=v
        if j==w-1:
            path=[]
            while v is not None:
                path.append((v[0]-base,v[1]))
                v=seen[v]
            return path[::-1]
        for u in [(i,j+1),(i-1,j),(i+1,j),(i,j-1)]:
            if u in seen or u[1]<0 or u[0]<0 or u[0]>=h or not a[u]:continue
            seen[u]=v
            queue.append(u)
    return []
def check(im,box,b,thr,trim,rad):
    l,t,r,z=box
    inc=round((r-l)*trim)
    a=np.asarray(im.crop((l+inc,b-rad,r-inc,b+rad+1)))
    return route(a<=thr,rad)
def assess(images,boxes):
    out=[]
    for k in [r[0]for r in read('review8.tsv')if r[1]!='暂界']+['K04.13','K04.14','K08.01','K08.02','K01.13','K01.14','K01.25','K04.31','K04.32','K17.05']:
        for tag,im,bb,thr in zip(['Y57','N25'],images,boxes,[120,104]):
            box=bb[k]
            l,t,r,z=box
            for side,b in (('顶',t),('底',z)):
                results=[];saved=[]
                for frac in (.14,.20,.25):
                    rad=max(4,round(frac*(z-t)))
                    main=check(im,box,b,thr,.12,rad)
                    if not main:results+=['0000'];continue
                    # Secondary conditions are each stricter than the base test.
                    test=[main]+[check(im,box,b,thr-j,i,rad)for i,j in [(.06,0),(.12,15),(.06,15)]]
                    results.append(''.join(str(int(bool(v)))for v in test))
                    if not saved and test[3]:saved=test[3]
                end=[min(y for y,x in saved),max(y for y,x in saved),len(saved)]if saved else ['—']*3
                out.append([k,tag,side,b,*results,*end])
    return out

if __name__=='__main__':
    out=assess(prepare(*map(Path,sys.argv[1:])),getboxes())
    put('routes9.tsv','位置 图本 边 原界 约14% 约20% 约25% 最小偏移 最大偏移 路长',out)
