"""Boundary and one-position deletion checks. Other graphic assignments are held fixed."""
from itertools import combinations
from collections import Counter
from build import read, put, key

def mapping():
    raw=read('a06.tsv')
    assert [sum(int(r[k]) for r in raw) for k in [3,4,5]]==[501,506,505]
    def numbers(s):
        if s=='∅':return []
        ns=list(map(int,s.split('–')))
        return list(range(ns[0],ns[-1]+1))
    for row in raw:
        L=A=0
        for block in row[9].split('，'):
            left,right=map(numbers,block.split('→'))
            assert left==list(range(L+1,L+len(left)+1))
            assert right==list(range(A+1,A+len(right)+1))
            L+=len(left)
            A+=len(right)
        assert L==int(row[3]) and A==int(row[5])
    return raw

def run():
    a06=mapping()
    cols=[[] for _ in range(18)]
    for loc,g,*_ in read('khitan.tsv'):
        cols[int(loc[1:3])-1].append(g)
    variants=[l[:] for l in cols]
    # Only the number and position of slots change. Split constituents are
    # conservatively treated as distinct except unambiguous shared forms.
    for i,j in [(5,20),(6,13),(7,24),(10,12)]:
        variants[i-1][j-1:j]=['mountain' if i<=6 else cols[10][-1],cols[3][5]]
    del variants[8][3]
    variants[9][20:22]=['mixed1','mixed2','mixed3']
    assert [len(l) for l in variants]==[int(r[5]) for r in a06]
    ref=cols[16][7:15]
    spans=[s for s in combinations(range(13),3) if min(s[1]-s[0],s[2]-s[1])>=2]
    report=[]
    for name,rows in [('刘本',cols),('按爱本调整分格',variants)]:
        for allow in [False,True]:
            lines=[[(key(i,k),g) for k,g in enumerate(col,1)] for i,col in enumerate(rows,1) if i!=17]
            if allow:lines=[sum(lines[:16],[]),lines[16]] # no jump over the excluded line
            totals=Counter()
            starts=[set() for _ in range(9)]
            tests=0
            for line in lines:
                for j in range(len(line)-13):
                    for s in spans:
                        tests+=1
                        v=[x[1] for k,x in enumerate(line[j:j+14]) if k not in s and k-1 not in s]
                        diff=[k for k in range(8) if ref[k]!=v[k]]
                        if len(diff)>1:continue
                        for k in (range(9) if not diff else diff):
                            totals[k]+=1
                            starts[k].add(line[j][0])
            for k in [8,*range(8)]:
                report.append([name,'许跨行' if allow else '不跨行','全比' if k==8 else key(17,k+8),tests,totals[k],len(starts[k]),' '.join(sorted(starts[k]))])
            assert starts[8]=={'K11.19'} and totals[8]==1
    put('sensitivity.tsv','方案 行界 忽略位置 总数 命中数 起点数 起点',report)
    print('Unique full matches:',[r[3] for r in report if r[2]=='全比'])
if __name__=='__main__':run()
