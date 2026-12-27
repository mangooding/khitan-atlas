"""Retain each word/column break and each unassigned sign in the eight revisions."""
from pathlib import Path
from collections import Counter
from build import read,put
from corpus12 import parse,num,REVS
import hashlib,sys

TARGETS=['061-261-051-123','061-261-051-189-122']
HEADS=['060-261','061-261','061-254','244-076','244-169-188','218-261','295-186-149']
FINS=['098','098-144','098-151','122','123','189-122','189-123']
EXTRA=['226-251','087-226-251','087-082-073','162-082-073','082-073','226-251-140-262','087-226-251-061-261-051-098','226-251-061-261-051-098','261-051-098','061-261-051',
       '218-295-122-083-140-028-189-069','295-122-083-140','028-189-069','133-339-226-251']


def scan(data,root):
    rows=[]
    for i,rev in enumerate(REVS):
        cols=parse(root/f'w{i}.html',rev)
        assert hashlib.sha256('\n'.join(cols).encode()).hexdigest()==read('corpus12.tsv')[i][-1]
        stream=[]
        blocks={}
        for j,c in enumerate(cols,1):
            for k,b in enumerate([num(x)for x in c.split()if num(x)],1):
                blocks[j,k]=b
                stream.extend((z,(j,k),index)for index,z in enumerate(b,1))
        for label in data:
            want=label.split('-')
            n=len(want)
            for j in range(len(stream)-n+1):
                if stream[j][0]!=want[0] and stream[j][0] not in ('□','⊠'):
                    continue
                seq=stream[j:j+n]
                damaged=sum(z in ('□','⊠') for z,_,_ in seq)
                if damaged>1 or any(a!=b and a not in ('□','⊠') for (a,_,_),b in zip(seq,want)):
                    continue
                _,a,o=seq[0]
                _,b,e=seq[-1]
                u=list(dict.fromkeys(v for _,v,_ in seq))
                def display(v):
                    return '-'.join(blocks.get(v,['—']))
                kind=('跨列' if a[0]!=b[0] else '跨块' if a!=b else
                      '整块' if o==1 and e==len(blocks[b]) else '块内')
                rows.append([label,f'W{i}.{a[0]}.{a[1]}',o,f'W{i}.{b[0]}.{b[1]}',e,kind,
                             '一残' if damaged else '全号',display((a[0],a[1]-1)),
                             '｜'.join(display(v)for v in u),display((b[0],b[1]+1))])
    return rows


def run(root):
    data=[h+'-051-'+t for h in HEADS for t in FINS]+EXTRA
    assert len(set(data))==len(data)
    rows=scan(data,root)
    put('places16.tsv','所查 起块 起位 止块 止位 位置 读况 上一 原列 下一',rows)
    counts=Counter((r[0],r[5],r[6]) for r in rows)
    kinds='整块 块内 跨块 跨列'.split()
    put('counts16.tsv','所查 整块 块内 跨块 跨列 缺一号',[
        [label,*[counts[label,k,'全号']for k in kinds],sum(counts[label,k,'一残'] for k in kinds)]for label in data])
    for r in rows:
        if r[0] in TARGETS+EXTRA[:5] or (r[0].endswith('-098')and r[5]=='跨块'):
            print(r)
    print(len(rows))


if __name__=='__main__':
    run(Path(sys.argv[1]))
