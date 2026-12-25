"""Leave-one-position-out with disjoint windows and paired-passage exclusions."""
from pathlib import Path
import sys
from build import read,put
from analysis8 import types
from fourth import zhun_lines

def mask():
    db=read('khitan.tsv')
    ids=[r[0]for r in db]
    raw=[r[1]for r in db]
    split={k:'G037'+v for k,v in types.items()}
    split.update(dict(zip(('K07.09','K13.31','K14.27'),('G106分足','G106殳','G106交笔'))))
    aligned=split.copy()
    pairs=[]
    banned=[set()for _ in ids]
    for n,(a,b,w) in enumerate([('K04.12','K07.30',6),('K08.15','K12.05',4)]):
        x,y=ids.index(a),ids.index(b)
        pairs.append((x,y,w))
        for s,t in [(x,y),(y,x)]:
            for i in range(w):
                banned[s+i].update(range(t,t+w))
                if raw[s+i]!=raw[t+i]:aligned[ids[s+i]]=f'对{n+1}.{i+1}'
    out=[]
    for name,changes in [('初号',{}),('分形',split),('对排',aligned),('异足',{**aligned,'K12.07':'G037伸足'})]:
        series=[changes.get(k,g)for k,g in zip(ids,raw)]
        for left,right in [(1,1),(2,2),(2,0),(0,2)]:
            windows={}
            idx=range(left,len(ids)-right)
            for j in idx:
                key=tuple(series[j-left:j]+series[j+1:j+1+right])
                windows.setdefault(key,[]).append(j)
            for i,k in enumerate(ids):
                key=tuple(series[i-left:i]+series[i+1:i+1+right])
                candidates=[j for j in windows.get(key,[])if abs(i-j)>left+right]if i in idx else []
                kept=[j for j in candidates if not banned[i].intersection(range(j-left,j+right+1))]
                def result(c):
                    if i not in idx:return '越界'
                    if not c:return '无例'
                    values={series[j]for j in c}
                    if series[i]not in values:return '异形'
                    return '同形'if len(values)==1 else '并见'
                out.append([name,k,left,right,series[i],' '.join(ids[j]for j in candidates),result(candidates),
                            ' '.join(ids[j]for j in kept),result(kept)])
    return out

def sequence(path):
    z=zhun_lines(path)
    rows=[]
    for n,s in sorted(z.items()):
        for i,c in enumerate(s):
            if ord(c) not in (0xe4b7,0xe3cf,0xe522,0xe5e3,0xe4f1,0xe79d,0xe5fa):continue
            at=lambda j:f'{ord(s[j]):04X}'if 0<=j<len(s)else '—'
            rows.append([f'Z{n:02}.{i+1:02}',*[at(i+j)for j in range(-2,5)]])
    return rows


def transfer(z):
    # Keep a whole line out. Use only the form after E4B7 E3CF to predict
    # whether E79D is immediately before the pair or after the following form.
    # Count a prediction only for a unique direction in training.
    rows=[]
    for r in z:
        if r[3]!='E4B7' or r[4]!='E3CF':continue
        direction=('前'if r[2]=='E79D'else '')+('后'if r[6]=='E79D'else '')
        rows.append([r[0],r[5],direction or '无'])
    out=[]
    for key,tail,truth in rows:
        train=[s for s in rows if s[0][:3]!=key[:3]]
        examples=[s for s in train if s[1]==tail]
        choices={s[2]for s in examples}
        prediction=next(iter(choices))if len(choices)==1 else '不判'
        other=[r[0]for r in z if r[3]=='E3CF'and r[2]!='E4B7'and r[4]==tail]
        out.append([key,tail,truth,' '.join(s[0]for s in examples),prediction,' '.join(other)])
    return out

if __name__=='__main__':
    put('ablate9.tsv','标记 位置 前长 后长 本形 例位 结果 撤对文后例位 撤后',mask())
    z=sequence(Path(sys.argv[1]))
    put('zhun9.tsv','位置 前二 前一 本位 后一 后二 后三 后四',z)
    put('orientation9.tsv','起位 第三形 号位 同尾异行成例 撤行后预测 缺首形反例',transfer(z))
