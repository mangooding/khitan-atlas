"""Search eight specified revisions without inferring a sign from an erased slot."""
from pathlib import Path
from collections import Counter
import hashlib, sys, re
from build import read,put

NAMES='胡睹堇审密志 耶律迪烈志 室鲁太师志 宣懿皇后哀册 郎君行记 白塔甲 白塔乙 开城镜'.split()
REVS='987345 987346 983177 987347 979223 983188 983189 976288'.split()
WJ={r[1]:m[1] for r in read('small.tsv') if (m:=re.search(r'WJ-(\d{3})',r[4]))}
SKIP='\U00016fe4\u200b\U000e0101'
PATTERNS=['061-261-051-122','060-261-051-122','061-254-051-122',
          '061-254-261-051-122','061-261-051-189-123']
TAIL=('261','051','122')


def parse(path,rev):
    u=path.read_text(encoding='utf8')
    assert 'oldid='+rev in u or '"wgRevisionId":'+rev in u
    v=[re.sub('<[^>]*>','',s).strip()for s in
       re.findall(r'<span class="KhitanSmallVertical"[^>]*>([\s\S]+?)</span>',u)]
    assert v, path
    return v


def num(t):
    return tuple(WJ.get(c, c if c in '□⊠' else 'U+%X'%ord(c)) for c in t if c not in SKIP)


def full(b):
    return all(re.fullmatch(r'\d{3}',c) for c in b)


def run(root):
    summary,where,groups=[],[],[]
    for j,(name,rev)in enumerate(zip(NAMES,REVS)):
        cols=parse(root/f'w{j}.html',rev)
        raw='\n'.join(cols)
        words=[]
        matches=Counter()
        for m,s in enumerate(cols,1):
            blocks=[num(t)for t in s.split() if num(t)]
            col=sum(blocks,())
            for pat in PATTERNS:
                a=tuple(pat.split('-'))
                matches[pat]+=sum(col[h:h+len(a)]==a for h in range(len(col)))
            words.extend(blocks)
            for i,b in enumerate(blocks,1):
                # Include raw boundaries, don't silently attach a preceding block.
                n=next((l for l in range(len(b)-1) if b[l:l+2]==TAIL[:2]),None)
                if n is not None:
                    assert sum(b[l:l+2]==TAIL[:2]for l in range(len(b)-1))==1
                    groups.append([f'W{j}',m,i,b[:n],b[n+2:]])
                if n is not None or {'060','061'} & set(b):
                    where.append([f'W{j}',m,i,'-'.join(b),int(full(b)),
                                  '前块另列' if b==TAIL else '整尾' if b[-3:]==TAIL else ''])
        freq=Counter(sum((list(t)for t in words),[]))
        summary.append([f'W{j}',name,rev,len(cols),len(words),sum(map(full,words)),
                        freq['060'],freq['061'],sum(t[-3:]==TAIL for t in words),
                        *[sum(t==tuple(pat.split('-'))for t in words)for pat in PATTERNS],
                        sum(matches.values()),*(raw.count(c)for c in SKIP),
                        'https://wikisource.org/w/index.php?oldid='+rev,
                        hashlib.sha256(raw.encode()).hexdigest()])
    trials=[]
    for w,i,j,head,tail in groups:
        if not full(head+tail) or not head or not tail:
            continue
        donors=[(v,x,y,t)for v,x,y,h,t in groups if v!=w and h==head and full(t) and t]
        picks=sorted({t for *_,t in donors})
        why=('无例' if not picks else '失' if tail not in picks else '中' if len(picks)==1 else '并')
        trials.append([w,i,j,'-'.join(head),'-'.join(tail),' '.join('-'.join(t)for t in picks),
                       ' '.join(f'{v}.{x}.{y}='+'-'.join(t)for v,x,y,t in donors),why])
    put('corpus12.tsv','号 篇 版 列 块 全号块 060 061 末261-051-122 '+' '.join(PATTERNS)+
        ' 五式列内合计 去填充 去零宽 去变体 链接 列文SHA256',summary)
    put('hits12.tsv','号 列 块 形号 全号 位置',where)
    put('tail12.tsv','号 列 块 前部 实尾 他篇备尾 供例 结果',trials)


if __name__=='__main__':
    run(Path(sys.argv[1]))
