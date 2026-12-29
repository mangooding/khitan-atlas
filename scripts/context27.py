"""遮住整字或字组，穷举双侧相同的异处。全碑按行序连续，窗口不得重叠。"""
import numpy as np
from align25 import expand, read, keys, codes, index
import csv
from joint24 import DATA


def write(stem, header, body):
    with (DATA/(stem+'27.tsv')).open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(header.split())
        w.writerows(body)


def criteria():
    size=len(keys)
    typed=np.eye(size)
    for a,b,s in read('type_edges'):
        i,j=index(a),index(b)
        typed[i,j]=typed[j,i]=float(s)
    g=np.array(codes)
    yield '初号',g[:,None]==g[None,:]
    for z in (.80,.85,.90,.93,.95):
        yield f'排{z:.2f}',typed>=z


def evaluate():
    N=len(keys)
    focus={k for r in read('cases26') for k in expand(r[0])}
    review={r[0] for r in read('review26')}
    matches, counts, notes=[],[],[]
    for name,eq in criteria():
        for gap in range(1,5):
            for left,right in [(1,1),(2,1),(1,2),(2,2),(3,2),(2,3),(3,3)]:
                L=gap+left+right
                ii,jj=np.triu_indices(N-L+1,L)
                # Filter only on the OUTSIDE. Never inspect the hidden glyphs here.
                for off in [*range(left),*range(left+gap,L)]:
                    hit=eq[ii+off,jj+off]
                    ii,jj=ii[hit],jj[hit]
                keep=np.ones(len(ii),dtype=bool)
                calls=set()
                for a,(i,j) in enumerate(zip(ii,jj)):
                    i,j=int(i),int(j)
                    x,y=i+left,j+left
                    result=''.join('1' if eq[x+b,y+b] else '0' for b in range(gap))
                    keep[a]='0' not in result
                    calls.update([x,y])
                    for u,v in ((i,j),(j,i)):
                        hits=[keys[h] for h in range(u+left,u+left+gap)]
                        matches.append([name,gap,left,right,keys[u],keys[u+left],keys[v],keys[v+left],
                                        result, int(keys[u][:3]!=keys[u+L-1][:3]),
                                        int(keys[v][:3]!=keys[v+L-1][:3]),
                                        ' '.join(k for k in hits if k in focus|review) or '—'])
                counts.append([name,gap,left,right,len(ii),int(keep.sum()),len(calls),
                               sum(keys[a] in focus for a in calls)])
        # A second, separate search permits one-sided contexts for each queried slot.
        for k in sorted(focus|review|{'K12.09','K07.30','K12.05','K14.30','K15.28','K15.06'}):
            i=index(k)
            sides=[]
            for a,b in ((1,0),(0,1),(1,1)):
                donors=[]
                for j in range(N):
                    if abs(i-j)<1+a+b:
                        continue
                    d=0
                    while d<8 and min(i,j)>d and eq[i-1-d,j-1-d] and a:
                        d+=1
                    e=0
                    while e<8 and max(i,j)+1+e<N and eq[i+1+e,j+1+e] and b:
                        e+=1
                    if d<a or e<b or abs(i-j)<1+d+e:
                        continue
                    donors.append((d+e,keys[j],d,e,'合' if eq[i,j] else '异'))
                if not donors:
                    sides+=['0','—']
                else:
                    best=max(h[0] for h in donors)
                    sides+=[best,' '.join(f'{s}({d}+{e}){ok}'for n,s,d,e,ok in donors if n==best)]
            notes.append([name,k,int(k in focus),int(k in review),*sides])
    write('restore','准则 遮长 左 右 本起 遮起 对起 对遮起 中间核对 跨行 对跨行 待核',matches)
    write('rates','准则 遮长 左 右 无向对 中间全合 覆盖起位 其中待释',counts)
    write('surround','准则 字位 待释 存疑 紧上长 紧上参照 紧下长 紧下参照 两侧长 两侧参照',notes)


if __name__=='__main__':
    evaluate()
