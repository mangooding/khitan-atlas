"""二十二校。定位墓称前后与换尾，复核六次互首和二十八框。"""
import sys
from collections import Counter
from pathlib import Path
from shape22 import write,read


def audit():
    gs={r[0]:r[1]for r in read('khitan')}
    keys=list(gs)
    ranks={tuple(r[:2]):r for r in read('nearest22')}
    bit=[]
    for k in keys:
        a,b=(ranks[v,k] for v in ('Y57','N25'))
        if a[4]==b[4]:
            bit.append([k,gs[k],a[3],b[3],a[4],int(gs[k]==a[4])])
    write('agreed','本位 初号 阎刊近形 提案近形 所得号 等于初号',bit)
    assert len(bit)==153 and sum(t[-1] for t in bit)==70
    direct=read('direct22')
    counts=Counter((a,b) for _,_,a,b,_,flag,_ in direct if flag=='1' and a<b)
    assert counts=={(a,b):int(n) for a,b,n in read('mutual22')}
    group=[]
    for i,j in sorted(counts):
        if counts[i,j]!=6: continue
        a,b=keys.index(i),keys.index(j)
        x,y=keys[a:a+4],keys[b:b+4]
        code=''.join('1' if gs[u]==gs[v] else '0'for u,v in zip(x,y))
        group.append([i,j,' '.join(gs[u] for u in x),' '.join(gs[v] for v in y),code])
    write('stable','甲 乙 甲初号 乙初号 同位',group)
    print('六次均双向',len(group),Counter(t[-1]for t in group))


def register(root):
    from corpus12 import REVS,parse,num
    out=[]
    for w,rev in enumerate(REVS):
        for j,line in enumerate(parse(root/f'w{w}.html',rev),1):
            b=['-'.join(num(t))for t in line.split()if num(t)]
            for i,t in enumerate(b):
                if t!='052-334-361':continue
                prev=b[i-1] if i else '行首'
                after=b[i+1] if i+1<len(b) else '行末'
                out.append([f'W{w}.{j}.{i+1}',prev,t,after,
                            '墓称候选' if prev in ('251-084-205','133-018')
                            else '志曰候选' if (prev,after)==('052-334-341','247-165') else '另查'])
    write('record','位置 前块 本块 后块 比类',out)
    print('志',len(out),Counter(r[4]for r in out))


def corpus(root):
    register(root)
    from corpus12 import REVS, parse, num
    out=[]
    for w,rev in enumerate(REVS):
        for j,line in enumerate(parse(root/f'w{w}.html',rev),1):
            b=['-'.join(num(t))for t in line.split()if num(t)]
            for i,t in enumerate(b):
                if t.startswith(('251-084','133-018','053-196')) or t.split('-')[0]=='358':
                    out.append([f'W{w}.{j}.{i+1}',' '.join(b[max(0,i-2):i])or '行首',
                                t,' '.join(b[i+1:i+4]) or '行末',
                                int(0<i and b[i-1]in ('368','369')),
                                int(i+1<len(b)and b[i+1] in ('368','369'))])
    write('grave','位置 前二 本块 后三 上接四 下接四',out)
    print(len(out),Counter(r[2]for r in out),[(r[0],r[2]) for r in out if r[4] or r[5]])


if __name__=='__main__':
    audit()
    if len(sys.argv)>1:corpus(Path(sys.argv[1]))
