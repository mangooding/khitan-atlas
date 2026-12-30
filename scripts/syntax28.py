"""Scan complete paired endings in eight fixed transcriptions. Preserve witnesses separately."""
from collections import defaultdict
from pathlib import Path
import sys
from substitute26 import wiki
import csv
from joint24 import DATA


def write(name,header,rows):
    with (DATA / (name+'28.tsv')).open('w', encoding='utf8', newline='') as f:
        w=csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


X = (('288',),('311','144'),('311','222'))
Y = (('341',),('361',))
def show(t):
    return '-'.join(t) or '—'

def profile(b):
    if not all(s.isdigit() for s in b):
        return
    for tag,ends in [('X',X),('Y',Y)]:
        for t in ends:
            if len(b)>len(t) and b[-len(t):]==t:
                return tag,show(b[:-len(t)]),show(t)

def run(folder):
    w=list(wiki(Path(folder)))
    rows=[]
    for rev in ('底录','试校'):
        data=[(k,('251','122','162','100','341') if rev=='试校' and k=='W3.15.7' else tuple(b)) for k,b in w]
        for i,(k,b) in enumerate(data):
            first=profile(b)
            if not first:
                continue
            for j in range(i+1,min(len(data),i+3)):
                l,c=data[j]
                if l.split('.')[0]!=k.split('.')[0]:
                    continue
                second=profile(c)
                if not second:
                    continue
                gap=show(data[i+1][1]) if j==i+2 else '—'
                rule='直' if j==i+1 else '又' if gap=='311-174' else '隔'
                a,s,t=first
                z,v,u=second
                pred='—'
                if a+z=='XY':
                    pred='合' if (t=='311-222')==(u=='361') else '异'
                rows.append([rev,a+z,k,s,t,rule,gap,l,v,u,pred])
    write('couple','本 类 上位 上干 上尾 接 中间 下位 下干 下尾 胡例',rows)
    counts=[]
    for rev in ('底录','试校'):
        for pattern in ('XY','YX','XX','YY'):
            for span in ('直','直又','直又隔'):
                g=defaultdict(list)
                for v in rows:
                    if v[0]==rev and v[1]==pattern and v[5] in span:
                        g[v[3],v[8]].append(v)
                for (a,b),lst in sorted(g.items()):
                    first={r[4] for r in lst}
                    second={r[9] for r in lst}
                    counts.append([rev,pattern,span,a,b,len(lst),len(first),len(second),' '.join(v[2] for v in lst)])
    write('double','本 类 跨 上干 下干 次 上尾数 下尾数 位置',counts)
    slots=[]
    for i,(k,b) in enumerate(w):
        if b[:3] not in [('162','339','033'),('251','122','162'),('251','122','261'),('372','366','112'),('372','366','349')] and b[:2]!=('309','261'):
            continue
        def at(j):
            return show(w[j][1]) if 0<=j<len(w) and w[j][0].split('.')[0]==k.split('.')[0] else '—'
        slots.append([k,at(i-1),at(i),at(i+1),at(i+2)])
    write('expanded','位 前 本 后 下二',slots)

if __name__=='__main__':
    run(sys.argv[1])
