"""Compare one block to two with identical signs, keeping the two outer neighbours."""
from collections import defaultdict
from pathlib import Path
import sys
from build import put
from corpus12 import parse, num, full, REVS


def work(folder):
    examples=defaultdict(list)
    for i,rev in enumerate(REVS):
        for j,col in enumerate(parse(folder/f'w{i}.html',rev),1):
            row=[num(tok)for tok in col.split()if num(tok)]
            for k,x in enumerate(row):
                for n in (1,2):
                    if k+n>len(row):
                        continue
                    tail=row[k:k+n]
                    flat=sum(tail,())
                    if len(flat)<2 or not full(flat):
                        continue
                    def at(d):
                        return '-'.join(row[d]) if 0<=d<len(row) and full(row[d]) else '—'
                    examples[n,flat].append((i,f'W{i}.{j}.{k+1}',at(k-1),
                                             '｜'.join(map(lambda t:'-'.join(t),tail)),at(k+n)))
    joins=[]
    for (n,seq),items in sorted(examples.items()):
        if n!=1:
            continue
        for a,i,b,c,d in items:
            for e,j,f,g,h in examples.get((2,seq),()):
                if e==a:
                    continue
                sides=('前' if b==f!='—' else '')+('后' if d==h!='—' else '')
                joins.append([len(seq),i,b,c,d,j,f,g,h,sides or '—'])
    put('joins15.tsv','原字数 合处 前 合 后 分处 前另 分 后另 同邻',joins)


if __name__=='__main__':
    work(Path(sys.argv[1]))
