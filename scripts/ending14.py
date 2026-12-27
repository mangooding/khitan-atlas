"""Reopen all endings after 051. Separate block boundaries and manuscript layers.
Grouped counts are observations of the numbered transcription, not lemma counts.
"""
from collections import Counter, defaultdict
from pathlib import Path
import sys
from build import put, read
from corpus12 import REVS, parse, num, full


def codes(items):
    return '-'.join(items) or '∅'


def load(folder):
    rows=[]
    for i,rev in enumerate(REVS):
        for col,s in enumerate(parse(folder/f'w{i}.html',rev),1):
            blocks=[num(t) for t in s.split() if num(t)]
            for j,word in enumerate(blocks):
                if not full(word):
                    continue
                before = codes(blocks[j-1]) if j else '界'
                after = codes(blocks[j+1]) if j+1 < len(blocks) else '界'
                k=f'W{i}.{col}.{j+1}'
                side=('盖' if col>32 else '石') if i==1 else '—'
                rows.append((k,side,word,before,after))
    assert len(rows)==4042
    return rows


def explore(rows):
    # Last 051 only, including null tails, without silently adjoining another block.
    strings=[]
    mapping=defaultdict(lambda:defaultdict(list))
    close=[]
    for k,side,w,a,b in rows:
        if w[:3] in [('295','186','149'),('311','186','149')] or w[:2] in [('186','149'),('011','261')]:
            close.append([k,side,a,codes(w),b])
        if '051' not in w[1:]:
            continue
        j=len(w)-1-w[::-1].index('051')
        h,u=codes(w[:j]),codes(w[j+1:])
        mapping[h][u].append(k)
        strings.append([k,side,a,h,u,b])
    put('inventory14.tsv','位置 面 前块 末051前 末051后 后块',strings)
    put('family14.tsv','位置 面 前块 全形 后块',close)
    put('stems14.tsv','前段 次数 后段数 后段和实例',[
        [h,sum(map(len,g.values())),len(g),' '.join(t+'='+','.join(g[t]) for t in sorted(g))]
        for h,g in sorted(mapping.items())])
    # Leave out the whole target column or inscription. Do not pool the two epitaph surfaces as separate works.
    variants=[('底表',{}),('迪24异案',{'W1.24.5':'122'})]
    results=[];summary=[]
    for version,changes in variants:
        data=[(k,a,h,changes.get(k,t),b) for k,side,a,h,t,b in strings if t!='∅']
        for name,span in [('撤列',1),('撤篇',0)]:
            for rule,match in [('同前段',(2,)),('带上块',(2,1)),('带下块',(2,4))]:
                def eligible(r):
                    return all(r[f]!='界' and (f==2 or full(r[f].split('-')))for f in match)
                def key(r):
                    return tuple(r[i] for i in match)
                idx=defaultdict(list)
                for r in data:
                    if eligible(r):
                        idx[key(r)].append(r)
                for subset in ['全','紧接261之后','授官组']:
                    count=Counter()
                    for r in data:
                        if not eligible(r):
                            continue
                        k,a,h,t,b=r
                        if subset=='紧接261之后' and h.split('-')[-1]!='261':
                            continue
                        if subset=='授官组' and h!='295-186-149':
                            continue
                        def unit(ref):
                            return ref.split('.')[:span+1]
                        other=[u for u in idx[key(r)] if unit(u[0])!=unit(k)]
                        cand=sorted({u[3] for u in other})
                        hit='无例' if not cand else '失' if t not in cand else '中' if len(cand)==1 else '并'
                        count[hit]+=1
                        if subset=='全':
                            results.append([version,name,rule,k,h,t,' '.join(cand)or'—',hit,
                                            ' '.join(u[0]+'='+u[3] for u in other)or'—'])
                    summary.append([version,name,rule,subset,sum(count.values()),
                                    *(count[x]for x in ['中','并','失','无例'])])
    put('hold14.tsv','版本 撤除 条件 目标 前段 实尾 候选 结果 供例',results)
    put('result14.tsv','版本 撤除 条件 范围 可试 独中 并见 落空 无例',summary)
    # Enumerate cross-text pairs differing by exactly one 189 after 051.
    # A match for the next two blocks must keep both block boundaries intact.
    cols=defaultdict(dict)
    for k,side,w,a,b in rows:
        key,j=k.rsplit('.',1)
        cols[key][int(j)]=w
    def follow(k):
        key,j=k.rsplit('.',1)
        return [codes(cols[key].get(int(j)+m,()))for m in (1,2)]
    pairs=[]
    for h,g in sorted(mapping.items()):
        for t in sorted(g):
            if t=='∅' or ('189-'+t) not in g:
                continue
            for a in g[t]:
                for b in g['189-'+t]:
                    if a.split('.')[0]==b.split('.')[0]:
                        continue
                    x,y=follow(a),follow(b)
                    pairs.append([h,t,a,*x,b,*y,'同' if x==y and '∅'not in x else '未合'])
    put('insert14.tsv','前段 收尾 短式 后一 后二 长式 后一另 后二另 连中',pairs)
    return mapping


if __name__=='__main__':
    explore(load(Path(sys.argv[1])))
