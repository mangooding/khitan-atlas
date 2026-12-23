"""Check repeated runs against masks and test the short date against all 14-place windows."""
from itertools import combinations
from PIL import Image
import numpy as np
from build import read, put, A, key, COUNTS
rows=read('khitan.tsv')
index={r[0]:n for n,r in enumerate(rows)}
groups=[r[1] for r in rows]
line=np.array([int(r[0][1:3]) for r in rows])
img=Image.open(A/'forms.png').convert('L')
def tile(n):
    x=n%32*96
    y=n//32*96
    w,h=[int(rows[n][j+2])-int(rows[n][j]) for j in (5,6)]
    r=min(1,92/max(w,h))
    # Interior only. Discard padding and the outermost 6% on each side.
    w,h=round(.44*w*r),round(.44*h*r)
    im=img.crop((x+48-w,y+48-h,x+48+w,y+48+h))
    return 1-np.asarray(im.resize((16,16),Image.Resampling.BOX),dtype=float)/255

def normalize(t):
    x=t.reshape((len(t),-1))
    x=x-x.mean(axis=1,keepdims=True)
    return x/np.maximum(np.linalg.norm(x,axis=1,keepdims=True),1e-9)

def picture_test():
    # Average both directions, allowing a small translation; no labels in scores.
    t=np.stack([tile(i) for i in range(len(rows))])
    a=normalize(t[:,2:14,2:14])
    sim=np.full((len(t),len(t)),-2.)
    for i in range(5):
        for j in range(5):
            b=normalize(t[:,i:i+12,j:j+12])
            sim=np.maximum(sim,np.einsum('ik,jk->ij',a,b))
    sim=(sim+sim.T)/2
    out=[]
    for n,x,xe,y,ye,_ in read('runs.tsv'):
        n=int(n)
        def check(x,y):
            i=index[x]
            j=index[y]
            # All within-line windows, excluding any overlap with query.
            scores={k:np.diag(sim[i:i+n,k:k+n]).mean() for k in range(len(t)-n+1)
                    if line[k]==line[k+n-1] and abs(i-k)>=n}
            rank=1+sum(s>scores[j]+1.e-10 for s in scores.values())
            best=max(scores,key=scores.get)
            return [x,y,n,f'{scores[j]:.4f}',rank,len(scores),rows[best][0],f'{scores[best]:.4f}']
        out.extend([check(x,y),check(y,x)])
    put('visual.tsv','查询首 对读首 长度 均分 名次 窗口数 得分最高起位 最高均分',out)
    print('picture pairs',len(out)//2,'both reverse and forward rank one',
          sum(a[4]==b[4]==1 for a,b in zip(out[::2],out[1::2])))

def date_test():
    # Three disjoint, adjacent pairs inside a 14-place sequence. No semantic prefilter.
    spans=[s for s in combinations(range(13),3) if min(s[1]-s[0],s[2]-s[1])>=2]
    assert len(spans)==165
    ref=groups[index['K17.08']:index['K17.15']+1]
    out=[]
    for i,m in enumerate(COUNTS,1):
        if i==17:continue
        for j in range(1,m-12):
            n=index[key(i,j)]
            for s in spans:
                rest=[groups[n+k] for k in range(14) if k not in s and k-1 not in s]
                hits=sum(x==y for x,y in zip(rest,ref))
                out.append([hits,key(i,j),' '.join(key(i,j+k) for k in s)])
    hist=[[k,sum(r[0]==k for r in out)] for k in range(9)]
    put('date_histogram.tsv','同位形合数 方案数',hist)
    put('date_candidates.tsv','同位形合数 起位 略去双位之首',sorted(r for r in out if r[0]>=6))
    print('date',len(out)//len(spans),'x',len(spans),hist,'exact',[r for r in out if r[0]==8])

if __name__=='__main__':
    picture_test()
    date_test()
