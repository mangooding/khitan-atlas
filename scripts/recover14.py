"""Audit restorability of each original pair in K. Mask whole suspect runs.
G numbers are editorial sign groups, not phonological classes.
"""
from collections import defaultdict
from build import read, put
from rect10 import corp
from revisit import grouping


def run():
    text=read('khitan.tsv')
    cases=read('cases13.tsv')
    raw=next(r for key,r in corp(text,{}) if key=='初号连读')[0]
    split=next(r for key,r in corp(text,{}) if key=='分形连读')[0]
    focus={text[i][0]for row in cases for i in grouping(row[0])}
    denied=focus | {r[0]for r in read('review13.tsv')}
    assert len(focus)==44 and len(denied)==69
    positions={s:i for i,(s,_) in enumerate(raw)}
    groups=[c[0]for c in cases]+['K09.17-18','K06.01-03','K10.13-14']
    audit=[];result=[]
    for mode in ['原号','分形','禁疑','异足','隔界']:
        data=(raw if mode=='原号' else [
            (s,{'K13.36':'G098末','K03.15':'G046三'}.get(s,v)) for s,v in split])
        if mode=='异足':
            data=[(s,'G037伸足' if s=='K12.07' else v) for s,v in data]
        bars=denied if mode in ('禁疑','异足','隔界') else set()
        links=defaultdict(list)
        for (s,x),(t,y) in zip(data,data[1:]):
            if s in bars or t in bars or (mode=='隔界' and s[:3]!=t[:3]):
                continue
            links[x,y].append((s,t))
        def donors(a,b,stop):
            return [s for s,t in links.get((a,b),[]) if s[:3] not in stop and t[:3] not in stop]
        for span in groups:
            ii=grouping(span)
            window=data[ii[0]-1:ii[-1]+2]
            stop={s[:3] for s,v in window}
            if mode=='隔界' and len(stop)>1:
                continue
            for (a,x),(b,y) in zip(window,window[1:]):
                at=donors(x,y,stop)
                audit.append([mode,span,a,b,x,y,len(at),' '.join(at) or '—'])
        for target in sorted(focus):
            i=positions[target]
            (left,a),(_,truth),(right,b)=data[i-1:i+2]
            stop={left[:3],target[:3],right[:3]}
            if mode=='隔界' and len(stop)>1:
                continue
            u={v:ls for x,v in links if x==a and (ls:=donors(x,v,stop))}
            v={x:ls for x,y in links if y==b and (ls:=donors(x,y,stop))}
            # Requiring two different donor lines can only shrink this intersection.
            shared=sorted(u.keys() & v.keys())
            exact=[u.get(truth,[]),v.get(truth,[])]
            why=('双边' if all(exact) else '仅前' if exact[0] else '仅后' if exact[1] else '均缺')
            result.append([mode,target,truth,len(u),len(v),' '.join(shared)or'—',
                           ' '.join(exact[0])or'—',' '.join(exact[1])or'—',why])
    put('pair14.tsv','条件 段 前位 后位 前组 后组 例次 实见起位',audit)
    put('recover14.tsv','条件 字位 原组 前推种数 后推种数 交集 上接供例 下接供例 原组复见',result)


if __name__=='__main__':
    run()
