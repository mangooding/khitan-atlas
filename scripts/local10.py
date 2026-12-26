from joint10 import both
from analysis8 import getboxes,prepare
import numpy as np
from pathlib import Path
from build import read,put
import sys

def threshold(a):
    count=np.bincount(a.ravel(),minlength=256)
    w=count.cumsum()/count.sum()
    m=(np.arange(256)*count).cumsum()/count.sum()
    return int(np.argmax((m[-1]*w-m)**2/np.maximum(w*(1-w),1e-12)))

def inspect(imgs,bb):
    js=read('joint10.tsv')
    # The two half boxes meet at their original centres, with neither candidate cut used.
    out=[]
    todo=[k for k,s,*_ in read('review9.tsv')if s!='暂界']
    for i,(img,boxes)in enumerate(zip(imgs,bb)):
        tag=['Y57','N25'][i]
        ar=np.asarray(img)
        for k in todo:
            for edge in [0,1]:
                k2,l,r,z,t,b,other=both(k,edge,boxes)
                ext=boxes[k2] if other else boxes[k]
                y0,y1=sorted([(t+b)//2,(ext[1]+ext[3])//2])if other else [t,b]
                tr=threshold(ar[y0:y1,l:r])
                tr2=threshold(ar[min(t,ext[1]):max(b,ext[3]),l:r])
                for frac in [.25,.32]:
                    v=next(row for row in js if row[:3]==[k,tag,'底' if edge else '顶']and row[4:6]==[str(round(frac*100)),'88'])
                    out.append([k,tag,v[2],v[3],v[4],tr,tr2,v[9],min(tr,tr2)-int(v[9])])
    return out

if __name__=='__main__':
    put('local10.tsv','位置 图本 边 邻位 高百分比 半格阈 整格阈 首通阈 较低阈余量',inspect(prepare(*map(Path,sys.argv[1:])),getboxes()))
