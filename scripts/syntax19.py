"""十九校。妻称、数词、列内换尾与两篇礼辞。见 data/nineteenth.md。"""
from pathlib import Path
import sys

from events17 import read, DATA
import csv


def write(name, fields, rows):
    with (DATA / (name + '19.tsv')).open('w', encoding='utf8', newline='') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)


def positions():
    data = read('khitan')
    keys, ids = zip(*[r[:2] for r in data])
    def same(i,j):
        return 0<=i<=j<len(ids) and keys[i][:3]==keys[j][:3]
    def at(k): return keys.index(k)
    ends = ['K12.17','K13.11','K14.05','K14.33','K15.13']
    titles = []
    for i,t in enumerate(ids):
        if t!=ids[at(ends[0])]: continue
        role = str(ends.index(keys[i])+1) if keys[i] in ends else '对照'
        titles.append([keys[i],role,*[ids[j] if same(min(i,j),max(i,j)) else '界'
                                     for j in range(i-2,i+2)]])
    write('titles','末位 房次 前二 前一 本位 后一',titles)
    sons = read('houses18')
    rows=[]
    for k in range(5):
        mask=[int(j!=k) for j in range(5)]
        t=[int(ids[at(x)-1]==ids[at(ends[0])-1]) for x in ends]
        child=[int(int(r[2])+int(r[3])>0) for r in sons]
        rows.append([k+1,*mask,sum(u!=v for u,v in zip(mask,t)),sum(u!=v for u,v in zip(mask,child))])
    write('fours','去第几房 一 二 三 四 五 与同称相异数 与有出相异数',rows)
    # 全取十二行五格内的连续子串。起点不得和本窗重合，始终不跨行。
    a,b=at('K12.10'),at('K12.14')
    rows=[]
    for n in range(1,b-a+2):
        for start in range(a,b+2-n):
            pat=ids[start:start+n]
            hits=[keys[i] for i in range(len(keys)) if same(i,i+n-1) and
                  (i+n<=a or i>b) and ids[i:i+n]==pat]
            rows.append([keys[start],n,' '.join(pat),len(hits),' '.join(hits)])
    write('windows','起点 长度 逐格初号 窗外次数 起点表',rows)
    # 十一、十二并看，保留下横与上字相接及完全归并两种不同的可能。
    # 此处仅把共享部分算入弟样做一次反事实检索。未改底表。
    out=[]
    for omit in (False,True):
        slots=[i for i in range(a,b+1) if not(omit and i==a+2)]
        for i,j in zip(slots,slots[1:]):
            hits=[keys[k] for k,t in enumerate(ids[:-1])
                  if t==ids[i] and ids[k+1]==ids[j] and same(k,k+1) and (k+1<a or k>b)]
            out.append(['归并试验' if omit else '原分',keys[i],keys[j],ids[i],ids[j],len(hits),' '.join(hits)])
    write('cuts','方案 首位 次位 首号 次号 窗外次数 起点',out)
    # 同一妻称的跨代反例不应在五房分组中消失。
    assert {r[0]for r in titles if r[1]=='对照' and r[3]=='G021'}=={
        'K07.04','K08.11','K13.20','K14.22'}
    # 卷二十七庚寅朔。保留两天，不以算术裁决实际仪式的日期。
    def day(d):
        return '庚辛壬癸甲乙丙丁戊己'[(d-1)%10]+'寅卯辰巳午未申酉戌亥子丑'[(d-1)%12]
    assert [day(i)for i in (1,22,23)]==['庚寅','辛亥','壬子']


def scan(root):
    from corpus12 import parse, num, REVS
    tail='261-051-122'
    end='283-080-372-152'
    exclam=['373','334-140-144','261-315-131']
    out=[]
    for w,rev in enumerate(REVS):
        for j,line in enumerate(parse(root / f'w{w}.html',rev),1):
            s=['-'.join(num(t)) for t in line.split() if num(t)]
            for i,t in enumerate(s):
                left,right=s[max(0,i-3):i],s[i+1:i+4]
                if t==end:
                    tag='叹辞末' if left==exclam else '礼后' if left[-1:]==['218'] else '别处末块'
                elif t.startswith('139-174-') or t=='139-174':
                    tag='礼前' if right[:2]==['218',end] else '同形起首'
                elif t==tail: tag='独块三形'
                elif t.endswith('-'+tail): tag='残前形' if '□' in t else '同块三形'
                elif t.startswith('053-196-') or t=='053-196': tag='墓葬比形'
                elif t.startswith('247-196-098-'): tag='安置比形'
                elif t in ('247-273','368-205','369-144','247-236-341','247-236-361',
                           '254-236-341','254-236-361','247-236-172'): tag='四的异式待核'
                elif t=='186-149-051-122': tag='合闭或赐予'
                else: continue
                out.append([f'W{w}.{j}.{i+1}',tag,' '.join(left),t,' '.join(right)])
    # 表中不跨列填邻格。校验正文讨论的两个编号。
    # W3.6末与W3.7首相接据清氏排本540–541页。
    def cell(k):
        return next(r[3] for r in out if r[0]==k)
    assert cell('W3.6.30')=='053-196-356' and cell('W3.7.1')=='139-174-051-189-290'
    write('syntax','列块 检项 左邻 本块 右邻',out)


if __name__=='__main__':
    positions()
    if len(sys.argv)>1:
        scan(Path(sys.argv[1]))
