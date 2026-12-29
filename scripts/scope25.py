"""逐块查数，保留名词加尾和跨行位置。只读 corpus12 所列的八个修订号。"""
from pathlib import Path
import sys
from itertools import permutations
from collections import Counter, defaultdict
from corpus12 import REVS, parse, num, full
from align25 import write

M, F, C = '122-254', '021-247', '311-151-290'
numbers = '134 135 166 167 368 369'.split()
birth = '331-109 066-334-251 238-261-051-122 334-097-140 139-051-290-144 295-186-149-311-162 259-341 251-154-140 311-168'.split()


def check(folder):
    result, tests, parallels = [], [], []
    for w, rev in enumerate(REVS):
        blocks, locations = [], []
        for row, col in enumerate(parse(folder / f'w{w}.html', rev), 1):
            for j,t in enumerate([num(t) for t in col.split() if num(t)], 1):
                blocks.append('-'.join(t))
                locations.append(f'W{w}.{row}.{j}')
        def matches(seq):
            return [i for i in range(len(blocks)-len(seq)+1)
                    if all(b is None or blocks[i+j]==b for j,b in enumerate(seq))]
        def word(i):
            return blocks[i] if 0<=i<len(blocks) else '—'
        for i,t in enumerate(blocks):
            if t != C and not t.startswith(C+'-'):
                continue
            forms = {M:'男', F:'女'}
            label = '加尾' if t != C else forms.get(word(i-1),'')+'孩'+forms.get(word(i+1),'')
            j = i+1+int(word(i+1) in forms)
            number = locations[j] if t==C and word(j) in numbers else '—'
            result.append([locations[i],label,word(i-2),word(i-1),t,word(i+1),word(i+2),word(i+3),number])
        candidates = [([x],x) for x in [M,F,C]]
        candidates += [(list(a),' '.join(a)) for group in [(M,F),(M,C),(F,C),(M,F,C)]
                       for a in permutations(group)]
        candidates += [(birth,'九块原序'),(birth[:2]+[None]+birth[3:],'九块遮生'),
                       ([birth[2]],'生字一块'),(['060-261-051-122'],'仲式'),
                       (['061-261-051-122'],'拟短式'),(['061-261-051-123'],'换尾'),
                       (['061-261-051-189-122'],'插189'),
                       (['152-140','150-122'],'152-140 150-122'),
                       ([None,'152-140','150-122'],'遮前一块'),
                       (['151-324-033-261-051-122'],'迪烈长式'),
                       (['151-324-033-090-041-080'],'迪烈对照')]
        for seq,tag in candidates:
            hits = matches(seq)
            tests.append(['W'+str(w),rev,len(blocks),tag,len(hits),' '.join(locations[i] for i in hits) or '—'])
        for i in matches([birth[2]]):
            row = [word(i+j) for j in range(-2,7)]
            parallels.append([locations[i],*row,sum(x==y for k,(x,y) in enumerate(zip(row,birth)) if k!=2)])
    assert len(result) == 13 and len(tests)==8*len(candidates)
    assert Counter(x[1] for x in result) == {'男孩':1,'孩男':2,'女孩':1,'孩':8,'加尾':1}
    write('scope','位置 构造 前二 前一 本块 后一 后二 后三 后接二三四位置',result)
    write('query','篇 修订号 篇块数 模式 命中 起点',tests)
    write('birth','中心 前二 前一 生 后一 后二 后三 后四 后五 后六 遮后合位',parallels)


def predict(root):
    idx=defaultdict(list)
    n=0
    for j, rev in enumerate(REVS):
        for m,s in enumerate(parse(root/f'w{j}.html',rev),1):
            c=[num(t) for t in s.split() if num(t)]
            n+=len(c)
            for i,b in enumerate(c[:-2]):
                if len(b)==6 and all(full(t) for t in c[i:i+3]):
                    idx[(b[:3],c[i+1],c[i+2])].append((f'W{j}.{m}.{i+1}',b[3:]))
    rows=[]
    for (head,p,q),values in idx.items():
        for pos,tail in values:
            others=[(v,t) for v,t in values if v!=pos]
            rows.append([pos,*['-'.join(x) for x in [head,tail,p,q]],' '.join(v+'='+'-'.join(t) for v,t in others),('无例' if not others else '中' if tail in [t for _,t in others] else '失')])
    assert (n,len(idx),len(rows),sum(r[-1]=='失' for r in rows))==(4169,40,41,2)
    write('limits','位置 首三 末三 右一 右二 他处预测 结果',rows)


if __name__ == '__main__':
    check(Path(sys.argv[1]))
    predict(Path(sys.argv[1]))
