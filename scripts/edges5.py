"""Sensitivity of horizontal cuts. Input is the public pair of binary strips per site."""
import numpy as np
from PIL import Image
from build import A, put, read

def analyse():
    sheet=np.asarray(Image.open(A/'strips.png').convert('L'))<128
    old={r[0]:r[1] for r in read('review4.tsv')}
    trials={(r[1],1 if r[0]=='N25' else 0):(int(r[5])-int(r[3])) for r in read('cuts4.tsv')}
    boxes=[read('third_frames.tsv'),read('frames.tsv')]
    spans=[{r[0]:int(r[f+3])-int(r[f+1]) for r in ls}for f,ls in zip([5,13],boxes)]
    out=[]
    for j,(k,*marks) in enumerate(read('marks4.tsv')):
        if old[k]=='暂取':continue
        for h,s in enumerate(['Y57','N25']):
            pos=2*j+h
            x,y=128*(pos%12),192*(pos//12)
            strip=sheet[y:y+192,x:x+128]
            start,end=map(int,marks[2*h:2*h+2])
            targets=[('顶',start),('底',end)]
            if (k,h) in trials:
                targets.append(('试',end+round(trials[k,h]*(end-start)/spans[h][k])))
            for tag,line in targets:
                for l,r in [(16,112),(28,100),(40,88)]:
                    # intersecting foreground pixels on adjacent rows, not number of strokes
                    ink=strip[:,l:r]
                    cut=(ink[1:] & ink[:-1]).sum(axis=1)
                    radius=max(3,round(.10*(end-start)))
                    rng=range(max(line-radius,1),min(line+radius+1,len(strip)))
                    best=min(rng,key=lambda u:(cut[u-1],abs(u-line),u))
                    out.append([k,s,tag,r-l,line,int(cut[line-1]),radius,best-line,int(cut[best-1])])
    return out

if __name__=='__main__':
    put('edges5.tsv','字位 图源 边 中宽 线位 跨列 搜索半径 最小平移 最少跨列',analyse())
