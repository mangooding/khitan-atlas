"""二十校。只取底表的行位和初号。详见 data/twentieth.md。"""
import sys
from collections import Counter
from pathlib import Path
import csv

from events17 import read, DATA
from revisit import grouping


def save(name, fields, rows):
    with (DATA / (name + '20.tsv')).open('w', encoding='utf8', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(fields.split())
        writer.writerows(rows)


def scan():
    ks, gs = zip(*(r[:2] for r in read('khitan')))
    cut = ks.index('K11.06')
    def line(i): return ks[i][:3]
    def ok(i, n):
        return i >= 0 and i+n <= len(ks) and line(i) == line(i+n-1)
    def diff(i,j,n):
        return [a for a in range(n) if gs[i+a]!=gs[j+a]]
    rows=[]
    # 同行内，左右都不能再延一格。各容差下重算，保留重叠。
    for d in range(3):
        for j in range(cut,len(ks)):
            for i in range(cut):
                if not ok(i,5) or not ok(j,5) or i+5>cut or len(diff(i,j,5))>d: continue
                n=5
                while i+n<cut and ok(i,n+1) and ok(j,n+1) and len(diff(i,j,n+1))<=d:
                    n+=1
                if i>0 and j>cut and ok(i-1,n+1) and ok(j-1,n+1) and len(diff(i-1,j-1,n+1))<=d: continue
                changes=diff(i,j,n)
                rows.append([d,ks[i],ks[i+n-1],ks[j],ks[j+n-1],n,n-len(changes),
                            ' '.join(f'{k+1}:{gs[i+k]}/{gs[j+k]}' for k in changes) or '同'])
    save('match','容差 前起 前止 后起 后止 长度 同号 换位及初号',rows)
    # 针对每一格查左右邻居，遮住被问的格本身。只取同行且互不重叠的窗口。
    # 另外记录前后仅一侧近邻可以恢复的情形。
    focus={ks[i] for r in read('cases19') for i in grouping(r[0])}
    frames={r[0] for r in read('review19')}
    test=focus | frames | {ks[i] for i in grouping('K12.04-23')}
    masked=[]
    for i,k in enumerate(ks):
        if k not in test: continue
        for a,b in [(1,1),(2,2),(2,0),(0,2)]:
            if not ok(i-a,a+b+1): continue
            hits=[j for j in range(len(ks)) if abs(i-j)>a+b and ok(j-a,a+b+1)
                  and gs[i-a:i]==gs[j-a:j] and gs[i+1:i+b+1]==gs[j+1:j+b+1]]
            c=Counter(gs[j] for j in hits)
            verdict=('无例' if not hits else '多解' if len(c)>1 else
                     '同号' if gs[i] in c else '异号')
            masked.append([k,a,b,gs[i],len(hits),verdict,' '.join(f'{ks[j]}={gs[j]}' for j in hits)])
    save('mask','字位 左 右 原号 对照数 判别 复见位置及初号',masked)
    # 已知两处爱排疑同四形。全碑逐格滑动，只约束内二格或末二格。
    start=ks.index('K12.05')
    variants=[]
    for i in range(len(ks)-3):
        if not ok(i,4): continue
        m=''.join('1' if gs[i+r]==gs[start+r] else '0' for r in range(4))
        if m[1:3]!='11' and m[2:]!='11': continue
        variants.append([ks[i],ks[i+3],*gs[i:i+4],m,gs[i+4] if ok(i,5) else '行末'])
    save('variants','起 止 一 二 三 四 同位 下接',variants)
    print('match',len(rows),'mask',len(masked),'variants',len(variants))



def blocks(root):
    from corpus12 import REVS, parse, num
    out=[]
    for w,rev in enumerate(REVS):
        for j,line in enumerate(parse(root / f'w{w}.html',rev),1):
            words=['-'.join(num(t)) for t in line.split() if num(t)]
            for i,t in enumerate(words):
                lhs=words[max(0,i-3):i]
                rhs=words[i+1:i+4]
                if t in ('021-247','021-254','295-123','021-247-295-123','021-254-295-123'):
                    tag='女眷比形'
                elif t.startswith('139-174-') or t=='139-174': tag='同首'
                elif t in ('193-099','247-273','139-081','139-082'): tag='旁例'
                elif t.startswith(('060-','061-')) and ('261' in t.split('-') or '254' in t.split('-')): tag='使留比形'
                elif t.endswith('-261-051-122') or t=='261-051-122': tag='同尾'
                else: continue
                out.append([f'W{w}.{j}.{i+1}',tag,' '.join(lhs),t,' '.join(rhs)])
    save('blocks','列块 检项 左邻 本块 右邻',out)
    print(len(out),Counter(r[1] for r in out))


if __name__=='__main__':
    scan()
    if len(sys.argv)>1:
        blocks(Path(sys.argv[1]))
