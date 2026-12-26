"""Find all closed 2 by 2 neighbour tables. Predictions remove the whole query window or line."""
from pathlib import Path
from build import put,read
import sys,random
from third import verify
from fourth import zhun_lines
from analysis8 import types
from collections import defaultdict,Counter
from itertools import combinations
def groups(db):
    a=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
    for line in db:
        for l,m,r in zip(line,line[1:],line[2:]):
            a[m[1]][l[1]][r[1]].append(l[0])
    return a
def corp(k,z):
    yield '準',[[('Z%02d.%02d'%(n,i+1),'%04X'%ord(x))for i,x in enumerate(t)]for n,t in sorted(z.items())]
    for name in ['初号','分形','异足']:
        edits={}if name=='初号'else {key:'G037'+v for key,v in types.items()}
        if edits:
            edits.update(dict(zip(('K07.09','K13.31','K14.27'),('G106分足','G106殳','G106交笔'))))
        if name=='异足':edits['K12.07']='G037伸足'
        for scope in ['本行','连读']:
            rows=[[ (j,edits.get(j,g))for j,g,*_ in k if j.startswith('K%02d.'%i)]for i in range(1,19)]
            yield name+scope,rows if scope=='本行' else [sum(rows,[])]
def rectangles(db):
    for mid,ls in groups(db).items():
        for l1,l2 in combinations(sorted(ls),2):
            for r1,r2 in combinations(sorted(set(ls[l1])&set(ls[l2])),2):
                yield [l1,l2,mid,r1,r2,*[' '.join(ls[l][r])for l in (l1,l2)for r in (r1,r2)]]

def allcentres(data):
    return [(key,mid,left,right)for line in data for (_,left),(key,mid),(_,right) in zip(line,line[1:],line[2:])]
def study(data,byline=False):
    triples=allcentres(data)
    ranks={k:i for i,(k,c)in enumerate(sum(data,[]))}
    series=list(ranks)
    lookup=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
    for uid,m,l,r in triples:lookup[m][l][r].append(uid)
    out=[]
    for key,mid,left,right in triples:
        def excluded(uid):
            if byline:return any(series[j][:3]==key[:3] for j in range(ranks[uid]-1,ranks[uid]+2))
            return abs(ranks[uid]-ranks[key])<=2
        # Each suggestion needs all three other cells after removal.
        choices=defaultdict(list)
        for m,sub in lookup.items():
            if left not in sub:continue
            for a,others in sub.items():
                if a==left or right not in others:continue
                for b in sorted(set(sub[left])&set(others)):
                    if b==right:continue
                    v=[[x for x in pool if not excluded(x)] for pool in (sub[left][b],others[b],others[right])]
                    if all(v):choices[m].append('/'.join(x[0]for x in v))
        out.append([key,left,mid,right,' '.join(choices),' '.join(m+'='+v[0]for m,v in choices.items()),
                    '无例'if not choices else '异形'if mid not in choices else '独中'if len(choices)==1 else '并见'])
    return out

def permute(data,reps,seed):
    # This is a conditional reference on neighbour tables, not a generator for texts.
    rng=random.Random(seed)
    ans=Counter()
    useful=[]
    for mid,ls in groups(data).items():
        edges=[(l,r)for l,rs in ls.items()for r,loc in rs.items()for _ in loc]
        if sum(n>=2 for n in Counter(l for l,r in edges).values())<2 or sum(n>=2 for n in Counter(r for l,r in edges).values())<2:continue
        useful.append((mid,[l for l,r in edges],[r for l,r in edges]))
    for _ in range(reps):
        total=0
        for mid,ll,rr in useful:
            rng.shuffle(rr)
            g=defaultdict(set)
            for l,r in zip(ll,rr):g[l].add(r)
            count=0
            for a,b in combinations([s for s in g.values() if len(s)>=2],2):
                u=len(a&b)
                count+=u*(u-1)//2
            if count:ans[mid]+=1
            total+=count
        if total:ans['任一']+=1
        ans['方阵总数']+=total
    return [(m,ans[m],reps)for m in ['任一','方阵总数']+[u[0]for u in useful]]

def run(z):
    rect=[];queries=[];sim=[];k=read('khitan.tsv')
    for code,lines in corp(k,z):
        rect.extend([[code,*m]for m in rectangles(lines)])
        if code in ('準','分形本行','分形连读'):
            for cut in (False,True):
                queries.extend([[code,'撤行'if cut else'撤窗',*r]for r in study(lines,cut)])
            sim.extend([[code,*v]for v in permute(lines,10000,202610)])
    return {'rect10':('底本 左甲 左乙 中 右甲 右乙 甲甲起位 甲乙起位 乙甲起位 乙乙起位',rect),
            'cloze10':('底本 删例 位置 左 中 右 候选 三角例位 结果',queries),
            'null10':('底本 对象 次数 试数',sim)}

if __name__=='__main__':
    path=Path(sys.argv[1])
    verify(path,next(r[-1]for r in read('sources9.tsv')if r[0]=='P1'))
    for stem,(header,rows)in run(zhun_lines(path)).items():
        put(stem+'.tsv',header,rows)
