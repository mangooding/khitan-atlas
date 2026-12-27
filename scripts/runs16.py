"""Rank intact runs without using phonetic, gloss or type labels in the score."""
from pathlib import Path
import sys
from itertools import permutations
from bridge11 import witnesses,getboxes,Image,ImageFilter,np,read,put
from revisit import grouping

IDS=[r[0] for r in read('khitan.tsv')]


def similarity(image,boxes,res=24):
    grids=[]
    for k in IDS:
        piece=image.crop(boxes[k]).resize((res,res),Image.Resampling.BOX)
        piece=piece.filter(ImageFilter.GaussianBlur(res/16))
        grids.append(np.asarray(piece,dtype=np.float64))
    def norm(x):
        x=x.reshape(len(IDS),-1)
        x=x-x.mean(axis=1,keepdims=True)
        return x/np.maximum(np.linalg.norm(x,axis=1,keepdims=True),1e-12)
    # Three shifts in each direction. Compare equal-sized interiors.
    X=np.asarray(grids)
    r=res//12
    center=norm(X[:,r:-r,r:-r])
    scores=np.maximum.reduce([center @ norm(X[:,r+i:res-r+i,r+j:res-r+j]).T
                              for i in (-r,0,r) for j in (-r,0,r)])
    return .5*(scores+scores.T)


def candidates(i,n):
    lines={k[:3]for k in IDS[i:i+n]}
    return [j for j in range(len(IDS)-n+1)
            if IDS[j][:3]==IDS[j+n-1][:3] and IDS[j][:3]not in lines]


def calc(images):
    mats=[similarity(im,boxes)for im,boxes in zip(images,getboxes())]
    mats.append((mats[0]+mats[1])/2)
    spans=[r[0] for r in read('cases15.tsv')]+['K04.13-17','K09.17-18','K06.01-03',
            'K10.13-14','K11.16-18','K11.15','K11.08','K15.08','K08.03','K08.04','K08.01','K04.13','K04.15','K04.16']
    out=[];align=[]
    for span in spans:
        loc=list(grouping(span));i=loc[0];n=len(loc)
        options=candidates(i,n)
        for src,m in zip(('Y57','N25','等权'),mats):
            def value(j):
                return [m[i+t,j+t] for t in range(n)]
            ordered=sorted(options,key=lambda j:-sum(value(j)))
            for rank,j in enumerate(ordered,1):
                if rank<=5 or (span in ['K04.13-17','K08.01-05','K08.01','K04.13','K11.15','K08.03','K04.15','K04.16','K08.04'] and
                               IDS[j] in ('K04.13','K08.01','K11.15','K04.15','K08.03','K04.16','K08.04')):
                    v=value(j)
                    out.append([span,src,len(options),rank,IDS[j],IDS[j+n-1],f'{sum(v)/n:.5f}',' '.join(f'{x:.5f}' for x in v)])
    a=list(grouping('K04.13-17'))
    b=list(grouping('K08.01-05'))
    for name,m in zip(('Y57','N25','等权'),mats):
        values=[(sum(m[t,u]for t,u in zip(a,x))/5,x) for x in permutations(b)]
        for pos,(score,x) in enumerate(sorted(values,key=lambda z:-z[0]),1):
            align.append([name,pos,' '.join(IDS[j]for j in x),f'{score:.5f}'])
    put('runs16.tsv','查询 图本 候选数 名次 起 讫 均值 分值',out)
    put('order16.tsv','图本 名次 八行排列 均值',align)


if __name__=='__main__':
    calc(witnesses(*map(Path,sys.argv[1:])))
