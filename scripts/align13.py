"""Non-empty, order-preserving segmentation, conditional on the cited word pairs.
No K11 target string is used to learn the two final correspondences.
"""
from itertools import combinations, product
from collections import Counter,defaultdict
from build import read,put
from pathlib import Path
import sys
from corpus12 import REVS,parse,num,full


def parts(word,n):
    for s in combinations(range(1,len(word)),n-1):
        yield tuple(word[i:j]for i,j in zip((0,)+s,s+(len(word),)))


def codes(x):
    return '-'.join(x)


def generate():
    # Each inventory is a set of alternatives, not consecutive attestations.
    controls=[
        ('朝','E571 E703 E5B0','061-140-140 061-018-140','P1:232–233','次件两案，取首件'),
        ('人名','E571 E699 E44A','061-244-311-222','P1:233','留隐三行、查剌一行，单独不足定切点'),
        ('特邻','E552 E3CF E5E3','323-080-222','P1:222、235','只准实引字形，未把推知的261写进人名'),
        ('房承甲','E317 E124 E84A','319-341-025-339','P1:227','房配前二，E84A配339'),
        ('房承乙','E317 E124 E65C','319-341-025-189-123','P1:227','永宁十行与查剌九行，比较后件'),
        ('撰','E299 E65C','308-189-123 308-189-290 308-189-011','P1:220，S72:694','同义词候选，非逐字对译'),
        ('使撰','E299 E3CF E4F1','308-261-051-122 308-261-051-290','P1:231、236–237','保留论文所列两案，不把末形先拆开')]
    put('controls13.tsv','词例 大字私码 小字备选 来源 条件',controls)
    opts={name:[(spec,p)for spec in variants.split()for p in parts(tuple(spec.split('-')),len(big.split()))]
          for name,big,variants,_,_ in controls}
    # E65C is obtained by a contrast in the published equations on p. 227.
    temple={b[2] for (x,a),(y,b) in product(opts['房承甲'],opts['房承乙'])
            if a[0]==('319','341') and a[2]==('339',) and a[:2]==b[:2]}
    head={a[0] for _,a in opts['朝']}&{v[0]for _,v in opts['人名']}
    middle={a[1]for _,a in opts['特邻']}
    out=[]
    for way,anchor,trial,fix in [
            ('不限',False,'off',False),('撰首共用',True,'off',False),
            ('特邻同号',False,'exact',False),('特邻换件',False,'switch',False),
            ('首中并用',True,'switch',False),('再加承尾',True,'switch',True)]:
        for (w,a),(u,b) in product(opts['撰'],opts['使撰']):
            if anchor and a[0]!=b[0]:continue
            if fix and a[1]not in temple:continue
            compatible=set(middle)
            if trial=='switch' and ('080',)in middle:compatible.add(('261',))
            if trial!='off' and b[1]not in compatible:continue
            out.append([way,w,'｜'.join(map(codes,a)),u,'｜'.join(map(codes,b)),codes(b[2])])
    put('fit13.tsv','条件 撰备选 撰分法 使撰备选 使撰分法 末件',out)
    # Query after segmentation. Index every start, including unmatched alternatives.
    assessed=[]
    for mode in ('原号','并首','并首且放宽次件'):
        rows=read('blocks12.tsv')
        for h in head:
            for m in ('261','254'):
                if m=='254' and mode!='并首且放宽次件':continue
                for t in sorted({r[-1]for r in out if r[0]=='首中并用'}):
                    suffix=m+'-'+t
                    hits=[r for r in rows if (r[0]==codes(h)or (mode!='原号'and r[0]=='060'))
                          and r[1]==suffix]
                    assessed.append([mode,codes(h),m,t,sum(int(r[2])for r in hits),
                                     ' '.join(r[0]+'='+r[3]for r in hits)or '—'])
    put('predict13.tsv','检索 首件 中件 末件 例数 原号及位置',assessed)
    assert temple=={('189','123')} and middle=={('080',)} and head=={('061',)}
    assert not any(r[0]=='特邻同号' for r in out)


def inventory(folder):
    blocks=[]
    for i,rev in enumerate(REVS):
        for c,v in enumerate(parse(folder/f'w{i}.html',rev),1):
            for j,t in enumerate([num(t)for t in v.split()if num(t)],1):
                blocks.append((f'W{i}.{c}.{j}',t))
    assert len(blocks)==4169
    # Only observations with all the necessary components get into the matched table.
    groups=defaultdict(lambda:defaultdict(list))
    records=[]
    for key,t in blocks:
        if not full(t):continue
        if t[0] in ('025','308') or t[-2:] in [('051','122'),('051','290'),('051','123')]:
            records.append([key,codes(t),'首' if t[0]in('025','308')else '尾'])
        if len(t)>=3 and t[-2]=='051' and t[-1]in ('122','123','290'):
            groups[codes(t[:-2])][t[-1]].append(key)
    put('lookup13.tsv','位置 原字串 检索',records)
    put('endings13.tsv','前部 接122 接123 接290 尾数',
        [[h,*[' '.join(v.get(t,[]))or '—'for t in ('122','123','290')],len(v)]for h,v in sorted(groups.items())])


if __name__=='__main__':
    generate()
    inventory(Path(sys.argv[1]))
