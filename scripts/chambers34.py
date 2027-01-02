"""Classify lower chambers of two tentative glyph numbers in Aisin Gioro's type, not in the rubbing."""
from pathlib import Path
import sys
from collections import Counter
import numpy as np
from predict33 import db, ids, g, similarity
from shape34 import write


def chambers(image, threshold):
    white = np.asarray(image) >= threshold
    h,w=white.shape
    rem=set(zip(*np.nonzero(white)))
    n=0
    while rem:
        region=[rem.pop()]
        for x,y in region:
            for z in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if z in rem:
                    rem.remove(z)
                    region.append(z)
        if len(region)<15 or any(x in (0,h-1) or y in (0,w-1) for x,y in region):
            continue
        if sum(x for x,y in region)>.4*len(region)*h:
            n+=1
    return n


def compare(file):
    sim,cells=similarity(file)
    # Inspect the vertical stroke through the lower box in 01.24 and the plain
    # lower mouth in three other cells before using the binary distinction.
    exceptions={'K01.24':'祖形','K07.03':'口底','K07.07':'口底','K08.10':'口底'}
    rows=[]
    for i,(k,num,note,*_) in enumerate(db):
        if num not in ('G006','G021'):
            continue
        count=[chambers(cells[k],t) for t in (96,128,160)]
        assert count[0] in (1,2) and len(set(count))==1
        form=exceptions.get(k,'闭底' if count[0]==2 else '开脚')
        nxt=ids[i+1]
        assert nxt[:3]==k[:3]
        # Same printed alphabet on both sides; remove all candidates in the test line.
        j=max((j for j,other in enumerate(ids) if other[:3]!=k[:3] and g[j]=='G045'),key=lambda j:sim[i+1,j])
        rows.append([k,num,note or '—',*count,form,nxt,g[i+1],ids[j],f'{sim[i+1,j]:.4f}'])
    print(Counter(r[6] for r in rows))
    write('chambers','字位 初号 刘注 白腔96 白腔128 白腔160 排本下部 下一格 下初号 下格近异行仁样 相关',rows)


if __name__=='__main__':
    compare(Path(sys.argv[1]))
