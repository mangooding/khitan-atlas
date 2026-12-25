"""Test the two central strokes separately. The search windows mark bands observed on the facsimile."""
from pathlib import Path
import sys
import numpy as np
from build import put
from analysis8 import getboxes,prepare
from routes9 import route

# Intervals identify the four successive horizontal features on each witness.
# They do not assign strokes to characters.
zones={'K04.13': [[4093,4114,4133,4150,4171],[608,618,629,639,648]],
       'K08.01': [[3114,3133,3152,3167,3186],[90,99,108,118,128]]}
def scan(imgs,bbs):
    rows=[]
    for k,windows in zones.items():
        for im,boxes,wins,label,thr in zip(imgs,bbs,windows,['Y57','N25'],[120,104]):
            l,t,r,z=boxes[k]
            w=r-l
            data=np.asarray(im)
            x=np.arange(w)
            for slope in (-.20,-.15,-.10,-.05,0):
                dx=np.rint(slope*(x-w/2)).astype(int)
                yy=np.arange(wins[0],wins[-1])
                g=data[yy[:,None]+dx,l+x]
                for cut in (thr-15,thr,thr+15):
                    score=(g[:,round(w*.30):round(w*.68)]>cut).mean(axis=1)
                    levels=[]
                    for u,v in zip(wins,wins[1:]):
                        ii=np.flatnonzero((yy>=u)&(yy<v))
                        levels.append(yy[ii[np.argmax(score[ii])]])
                    for j in (0,1,2):
                        y1,y2=levels[j:j+2]
                        b=np.flatnonzero((yy>y1)&(yy<y2))
                        if not len(b):continue
                        region=g[b]
                        mean=region[:,round(w*.30):round(w*.68)].mean(axis=1)
                        mid=yy[b[mean.argmin()]]
                        # Restrict background to the corridor between neighbouring features.
                        stat=[]
                        for margin in (.30,.20,.12):
                            margin=round(w*margin)
                            roi=region[:,margin:-margin]
                            stat.append(int(bool(route(roi<=cut,len(region)//2))))
                        rows.append([k,label,slope,cut,j+1,y1,y2,mid,round(float(mean.min()),2),*stat])
    return rows
if __name__=='__main__':
    put('bars9.tsv','起位 图本 斜率 阈值 间隔 上峰 下峰 中带谷底 中带灰度 中40 中60 中76',scan(prepare(*map(Path,sys.argv[1:])),getboxes()))
