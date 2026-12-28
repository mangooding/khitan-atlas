"""二十一校。行内换序和两端相同的七块组。详见 data/twentyfirst.md。"""
import sys
from collections import defaultdict
from pathlib import Path
import csv

from events17 import read, DATA
from statistics import median


def save(name, fields, rows):
    with (DATA / (name + '21.tsv')).open('w', encoding='utf8', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(fields.split())
        writer.writerows(rows)


def reverse_rows():
    keys, glyphs = zip(*(r[:2] for r in read('khitan')))
    def starts(n, wrap):
        pos = defaultdict(list)
        for i in range(len(keys)-n+1):
            if wrap or keys[i][:3] == keys[i+n-1][:3]:
                pos[glyphs[i:i+n]].append(i)
        return [p for p in pos.values() if len(p) > 1]

    for wrap in (False, True):
        for m in (2,3,4):
            for a in starts(4,wrap):
                for b in starts(m,wrap):
                    for i in a:
                        for j in b:
                            if not 0 <= j-i-4 <= 12: continue
                            if not wrap and keys[i][:3] != keys[j][:3]: continue
                            for k in b:
                                if k < j+m: continue
                                for l in a:
                                    if not 0 <= l-k-m <= 12: continue
                                    if not wrap and keys[k][:3] != keys[l][:3]: continue
                                    yield ['通排' if wrap else '同行',m,keys[i],keys[j],
                                           keys[k],keys[l],j-i-4,l-k-m,
                                           ' '.join(glyphs[i:i+4]),' '.join(glyphs[j:j+m])]


def align(lines):
    # 行内取同长不相叠的两窗。首尾各两块相同，中间各块均异。
    for width in range(1,6):
        n = width+4
        for key, w in lines.items():
            for i in range(len(w)-2*n+1):
                for j in range(i+n,len(w)-n+1):
                    x,y = w[i:i+n],w[j:j+n]
                    if x[:2]!=y[:2] or x[-2:]!=y[-2:]: continue
                    if any(a==b for a,b in zip(x[2:-2],y[2:-2])): continue
                    if any('□' in a or '⊠' in a for a in x+y): continue
                    yield [key,width,i+1,j+1,' '.join(x[:2]),' '.join(x[2:-2]),
                           ' '.join(y[2:-2]),' '.join(x[-2:])]


def scan():
    save('reverse','范围 乙长 甲一 乙一 乙二 甲二 间隔一 间隔二 甲 乙',list(reverse_rows()))
    lines=defaultdict(list)
    for k,g,*_ in read('khitan'):
        lines[k[:3]].append(g)
    save('parallel','行 中长 甲起 乙起 前二 甲中 乙中 后二',list(align(lines)))
    # 只计旧裁框，绝不能作原刻笔高。
    hs={r[0]:int(r[8])-int(r[6]) for r in read('khitan')}
    test={r[0] for r in read('review20')}|{r[0]for r in read('khitan')if r[1]=='G052'}
    test.update(f'K12.{i:02d}' for i in range(1,16))
    rows=[]
    for k in sorted(test):
        h=hs[k]
        mid=median(y for x,y in hs.items() if x[:3]==k[:3] and x!=k)
        rows.append([k,h,mid,'%.2f'%(h/mid)])
    save('heights','字位 旧框高 去本格同行中位数 比值',rows)


def blocks(root):
    from corpus12 import REVS, parse, num
    lines={}
    for w,rev in enumerate(REVS):
        for j,line in enumerate(parse(root / f'w{w}.html',rev),1):
            lines[f'W{w}.{j}']=['-'.join(num(t)) for t in line.split() if num(t)]
    assert len(lines)==145 and sum(map(len,lines.values()))==4169
    save('pairs','行 中长 甲起 乙起 前二 甲中 乙中 后二',list(align(lines)))
    targets={'028-098','028-098-244-140','028-098-244','254-174-051-147','020-161-262',
             '060-261-051-122','061-261-051-122','247-236-172','139-174-311-222',
             '340-254','052-112-162','251-252-016','061-261-051-123','061-261-051-189-122'}
    hits=[[t,key,i+1,' '.join(w[max(0,i-3):i]),' '.join(w[i+1:i+4])]
          for t in sorted(targets) for key,w in lines.items() for i,x in enumerate(w) if x==t]
    save('hits','整块 行 块 左三 右三',hits)


if __name__=='__main__':
    scan()
    if len(sys.argv)>1:
        blocks(Path(sys.argv[1]))
