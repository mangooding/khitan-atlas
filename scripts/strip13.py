"""Mask entire runs and require a different donor line for each successive pair.
No image similarity is used. G numbers denote editorial groups, not sound values.
"""
from collections import defaultdict,Counter
from itertools import product
from build import put,read
from revisit import grouping
from rect10 import corp


def run():
    k=read('khitan.tsv')
    db=next(lines for tag,lines in corp(k,{})if tag=='分形连读')[0]
    pos={j:i for i,(j,_)in enumerate(db)}
    focus={k[i][0] for r in read('cases12.tsv')for i in grouping(r[0])}
    deny=focus|{r[0]for r in read('review12.tsv')}
    assert len(deny)==69
    out=[];spans=[];summary=[]
    for mode in ['逐位','分形','禁疑','分行']:
        cells=[(j,'G098末' if j=='K13.36' else 'G046三' if j=='K03.15' and mode!='逐位' else x)for j,x in db]
        no=deny if mode in ('禁疑','分行')else set()
        edges=defaultdict(lambda:defaultdict(list))
        for (a,s),(b,t) in zip(cells,cells[1:]):
            if a in no or b in no or (mode=='分行'and a[:3]!=b[:3]):continue
            edges[s][t].append((a,b))
        def options(ix):
            l,r=ix[0]-1,ix[-1]+1
            if l<0 or r>=len(db):return None
            block={j[:3]for j,_ in cells[l:r+1]}
            if len(block)>1 and mode=='分行':return None
            full=' '.join(x for j,x in cells[l+1:r]);left=cells[l][1];right=cells[r][1]
            pred={}
            def walk(at,route,examples,used):
                last=len(route)==len(ix)
                for dest,examples0 in edges.get(at,{}).items():
                    if last and dest!=right:continue
                    if not last and len(route)+1==len(ix) and right not in edges.get(dest,{}):continue
                    for a,b in examples0:
                        lines={a[:3],b[:3]}
                        if used&lines:continue
                        take=examples+[a]
                        if last:
                            pred.setdefault(' '.join(route),'+'.join(take))
                            break
                        walk(dest,route+[dest],take,used|lines)
            walk(left,[],[],block)
            result='无例'if not pred else '失' if full not in pred else '中' if len(pred)==1 else '并'
            return [left,full,right,len(pred),' / '.join(t+'='+v for t,v in pred.items()),result]
        rows=[]
        for i,(j,_)in enumerate(cells):
            hit=options([i])
            if hit is not None:rows.append([mode,j,*hit])
        out.extend(rows)
        for name,subset in [('总',rows),('疑',[r for r in rows if r[1]in focus])]:
            c=Counter(r[-1]for r in subset)
            summary.append([mode,name,len(subset),*(c[t]for t in ('中','并','失','无例'))])
        runs=read('cases12.tsv')+[['K09.17-18'],['K06.01-03'],['K10.13-14']]
        for row in runs:
            ids=grouping(row[0])
            for n in range(2,min(3,len(ids))+1):
                for i in range(len(ids)-n+1):
                    seg=ids[i:i+n]
                    item=options(seg)
                    if item:spans.append([mode,cells[seg[0]][0]+'-'+cells[seg[-1]][0][-2:],*item])
    for name,rr in [('strip13',out),('runs13',spans)]:
        put(name+'.tsv','条件 位置 前件 原录 后件 候选数 候选及各对起位 判',rr)
    put('score13.tsv','条件 范围 可试 独中 并见 落空 无例',summary)


if __name__=='__main__':
    run()
