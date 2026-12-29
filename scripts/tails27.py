"""按同一前缀查三种末段。保留每一种写法的全部位置及相邻块。"""
from pathlib import Path
import sys
from collections import defaultdict
from substitute26 import source, wiki
from context27 import write

tails = [('288',), ('311','144'), ('311','222')]
joins = [('254',), ('261',), ('254','261')]
focal = [('060',), ('061',), ('218',), ('076',), ('340','262')]


def string(b):
    return '-'.join(b) or '—'


def run(directory,files):
    tri, individual, alt, corpus = [], [], [], []
    links = []
    corpora = [('W', list(wiki(Path(directory))))]
    corpora.extend((s, list(source(s,file))) for s,file in zip(('R61','S71','S72'),files,strict=True))
    for name,groups in corpora:
        bags = defaultdict(lambda: [[],[],[]])
        store = defaultdict(list)
        for i,(loc,b) in enumerate(groups):
            b=tuple(b)
            store[b].append(loc)
            if name=='W':
                around=[string(groups[j][1]) if 0<=j<len(groups) and groups[j][0].split('.')[0]==loc.split('.')[0] else '—'
                        for j in [i-2,i-1,i+1,i+2]]
                if b[:4]==('162','339','033','254') and b[4:] in tails or b[:3]==('251','122','162') and b[3:] in [('341',),('361',)]:
                    after=2 if around[2]=='311-174' else 1
                    is_pair=around[1] if b[0]=='251' else around[1+after]
                    if b[0]=='251' and around[1]=='311-174':
                        is_pair=around[0]
                    if b[0]=='251' and is_pair.startswith('162-339-033-254-'):
                        continue
                    same=b[0]=='162' and is_pair in ['251-122-162-341','251-122-162-361']
                    links.append([loc,string(b),*around[2:],groups[i+after][0] if same else '—',
                                  is_pair if same else '—',after-1 if same else '—'])
                if b[:1] in [('218',),('060',),('061',)] or b in [('368',),('369',),('295','123')] or (
                    b in [('373',),('374',)] and around[1] in ('134','135','166','167','368','369')):
                    corpus.append([loc,*around[:2],string(b),*around[2:]])
            for col,t in enumerate(tails):
                if b[-len(t):]!=t or len(b)<=len(t):
                    continue
                stem=b[:-len(t)]
                bags[stem][col].append(loc)
                individual.append([name,loc,string(stem),string(t),string(b)])
        for stem,cols in sorted(bags.items()):
            tri.append([name,string(stem),sum(bool(c) for c in cols),
                        *[y for c in cols for y in (len(c),' '.join(c) or '—')]])
        for lead in focal:
            for tail in tails + [('051','122'),('051','189','123'),('051','123'),('051','189','122'),('151',)]:
                cols = [store[lead+join+tail] for join in joins]
                alt.append([name,string(lead),string(tail),*[v for c in cols for v in [len(c),' '.join(c) or '—']]])
    write('harmony','起位 本块 下一 下二 和位 和形 间距',links)
    write('stems','本 前段 末段数 288次 288位置 311_144次 311_144位置 311_222次 311_222位置',tri)
    write('examples','本 位置 前段 末段 整串',individual)
    write('switch','本 开头 末段 254次 254位置 261次 261位置 连写次 连写位置',alt)
    write('context','位号 上二 上一 本块 下一 下二',corpus)


if __name__=='__main__':
    run(sys.argv[1],sys.argv[2:])
