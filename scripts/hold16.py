"""Recalculate the previous leave-inscription-out experiment under two tail readings."""
from build import put,read
from collections import Counter

def compare():
    raw=[(k,h,t) for k,_,a,h,t,b in read('inventory14.tsv') if t!='∅']
    assert ('W3.20.1','188-261','122')in raw
    logs=[]
    out=[]
    base=[r for r in read('hold14.tsv') if r[:3]==['底表','撤篇','同前段']]
    for variant in ['122','123']:
        data=[(k,h,variant if k=='W3.20.1' else t) for k,h,t in raw]
        records=[]
        for k,h,t in data:
            offered=[(d,s)for d,q,s in data if q==h and d.split('.')[0]!=k.split('.')[0]]
            hits=sorted({s for d,s in offered})
            tag='无例' if not hits else '失' if t not in hits else '并' if len(hits)>1 else '中'
            records.append([variant,k,h,t,' '.join(hits) or '—',tag,' '.join(d+'='+s for d,s in offered) or '—'])
        if variant=='122':
            assert [r[1:6]for r in records]==[r[3:8] for r in base]
        logs.extend(records)
        for group in ('全','紧接261之后'):
            cnt=Counter(r[5]for r in records if group=='全' or r[2].split('-')[-1]=='261')
            out.append([variant,group,sum(cnt.values()),*[cnt[a]for a in '中 并 失 无例'.split()]])
    put('hold16.tsv','宣懿首块尾 目标 前段 实尾 候选 结果 供例',logs)
    put('result16.tsv','宣懿首块尾 范围 可试 独中 并见 落空 无例',out)
    print(out)


if __name__=='__main__':
    compare()
