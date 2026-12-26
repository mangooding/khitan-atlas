"""Reconstruct a centre from *different* left and right contexts, with its line held out."""
from collections import defaultdict,Counter
from pathlib import Path
import sys
from rect10 import corp
from build import read,put
from fourth import zhun_lines
from third import verify

def examine(lines,dist,blocked=frozenset()):
    # Donors always have neighbours on both sides. Keep all eligible targets.
    a=[(k,x) for line in lines for k,x in line]
    offsets={k:i for i,(k,x) in enumerate(a)}
    left=defaultdict(list)
    right=defaultdict(list)
    windows=[]
    for line in lines:
        for i in range(dist,len(line)-dist):
            k,x=line[i]
            s=line[i-dist:i+dist+1]
            l=tuple(t for _,t in s[:dist])
            r=tuple(t for _,t in s[-dist:])
            w=k,x,l,r,{j[:3] for j,_ in s}
            if not any(j in blocked for j,_ in s):
                left[l].append(w);right[r].append(w)
            windows.append(w)
    out=[]
    for k,x,l,r,_ in windows:
        # Never accept a whole repeated string for either half of the conjecture.
        ls=[(j,y)for j,y,_,t,used in left[l]if t[0]!=r[0]and k[:3]not in used]
        rs=[(j,y)for j,y,t,_,used in right[r]if t[-1]!=l[-1]and k[:3]not in used]
        pairs=defaultdict(list)
        for i,y in ls:
            for j,z in rs:
                if y==z and abs(offsets[i]-offsets[j])>2*dist:
                    pairs[y].append((i,j))
        def result(choices):
            return '无例'if not choices else '失'if x not in choices else '中'if len(choices)==1 else '并'
        indep={y:next(((i,j)for i,j in ps if i[:3]!=j[:3]),None)for y,ps in pairs.items()}
        indep={k0:p for k0,p in indep.items()if p}
        out.append([k,' '.join(l),x,' '.join(r),len(ls),len(rs),
                    ' '.join(sorted(set(z for j,z in ls))),' '.join(sorted(set(z for j,z in rs))),
                    ' '.join(y+'='+','.join(ps[0])for y,ps in pairs.items()),result(pairs),
                    ' '.join(y+'='+','.join(p)for y,p in indep.items()),result(indep)])
    return out

def run(z):
    keep=[];totals=[]
    for name,lines in corp(read('khitan.tsv'),z):
        if name not in ('準','初号连读','分形本行','分形连读','异足连读'):continue
        for dist in (1,2):
            rows=examine(lines,dist)
            for rule,col in [('异处',-3),('异行',-1)]:
                n=Counter(t[col] for t in rows)
                totals.append([name,dist,rule,len(rows),n['中'],n['并'],n['失'],n['无例']])
            if name in ('準','分形连读'):
                keep.extend([[name,dist,*r]for r in rows])
    put('fork11.tsv','底本 单侧长度 目标 上文 录形 下文 上例数 下例数 据上推 据下推 异处候选 判 异行候选 判别',keep)
    put('score11.tsv','底本 单侧长度 限制 可试 独中 并见 落空 无例',totals)
if __name__=='__main__':
    source=Path(sys.argv[1])
    verify(source,next(r[-1]for r in read('sources9.tsv')if r[0]=='P1'))
    run(zhun_lines(source))
