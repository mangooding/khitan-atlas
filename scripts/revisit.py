"""Second collation. Curated inputs are register, segments, parallels and sounds.
Run after the first edition. No network, OCR, or proposed fonts required.
"""
import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps, ImageFilter
from build import A, PAPER, key, put, read
from compare import rows, index, groups, line, normalize

reg = read('register.tsv')
assert [r[0] for r in reg] == list(index)
boxes = []
frames = []
for base, r in zip(rows, reg):
    pos, lo, hi, dx, pad, *rest = r
    dx, pad = int(dx), int(pad)
    old = list(map(int, base[5:9]))
    y = [old[0]+2*(dx-pad), 2995+round(int(lo)*2605/1320),
         old[2]+2*(dx+pad), 2995+round(int(hi)*2605/1320)]
    n = list(map(int, r[5:9]))
    for b, (w,h) in zip((y,n), ((8600,6082),(1267,1425))):
        assert 0 <= b[0] < b[2] <= w and 0 <= b[1] < b[3] <= h, (pos,b)
    assert (base[4]=='复核') == bool(r[10]) == bool(r[11])
    boxes.append((y,n))
    change = '沿用' if y==old else '重划' if max(abs(a-b) for a,b in zip(old,y))>=15 else '微调'
    frames.append([pos,base[4],change,r[10],r[11],*old,*y,*n,r[9]])


def draw_pair(first, second):
    from pypdf import PdfReader
    sha = next(r[-1] for r in read('sources.tsv') if r[0]=='N25')
    for path, digest in ((first,PAPER),(second,sha)):
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
    sheet = PdfReader(first).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    later = PdfReader(second).pages[5].images[0].image.convert('L')
    assert sheet.size==(8600,6082) and later.size==(1267,1425)
    out = Image.new('1',(32*96,32*96),1)
    for s,src in enumerate((sheet,later)):
        for i, both in enumerate(boxes):
            m=ImageOps.invert(src.crop(both[s])).filter(ImageFilter.GaussianBlur((1.22,.4)[s]))
            if s:
                m=m.resize(tuple(round(z*92/max(m.size)) for z in m.size),Image.Resampling.LANCZOS)
            else:
                m.thumbnail((92,92),Image.Resampling.LANCZOS)
            n=i+s*len(rows)
            m=m.point(lambda a:255 if a>(148,129)[s] else 0,mode='1')
            out.paste(m,(96*(n%32)+(96-m.width)//2,96*(n//32)+(96-m.height)//2))
    out.save(A/'revised.png',optimize=True)


def patch(img,s,i,band=(0,1)):
    n=i+s*len(rows)
    x,y=n%32*96+48,n//32*96+48
    l,t,r,b=boxes[i][s]
    w,h=r-l,b-t
    scale=92/max(w,h)
    if s==0:
        scale=min(1,scale)
    w,h=round(.44*w*scale),round(.44*h*scale)
    m=img.crop((x-w,y-h+round(2*h*band[0]),x+w,y-h+round(2*h*band[1])))
    return 1-np.asarray(m.resize((16,16),Image.Resampling.BOX),dtype=float)/255


def simmatrix(t):
    mid=normalize(t[:,2:14,2:14])
    sims=np.full((len(t),len(t)),-2.)
    for i in range(5):
        for j in range(5):
            alt=normalize(t[:,i:i+12,j:j+12])
            sims=np.maximum(sims,np.einsum('ik,jk->ij',mid,alt))
    return (sims+sims.T)*.5


def repeat_test(img):
    # Keep the 25 preselected comparisons fixed, including all failures.
    out=[r[:] for r in read('visual.tsv')]
    for s in range(2):
        sim=simmatrix(np.stack([patch(img,s,i) for i in range(len(rows))]))
        for r in out:
            i,j,n=index[r[0]],index[r[1]],int(r[2])
            scores={k:np.diag(sim[i:i+n,k:k+n]).mean() for k in range(len(rows)-n+1)
                    if line[k]==line[k+n-1] and abs(i-k)>=n}
            rank=1+sum(z>scores[j]+1e-10 for z in scores.values())
            best=max(scores,key=scores.get)
            r.extend([f'{scores[j]:.4f}',rank,rows[best][0],f'{scores[best]:.4f}'])
    put('retest.tsv','查询首 对读首 长度 原均分 原名次 窗口数 原最佳 原最高 Y均分 Y名次 Y最佳 Y最高 N均分 N名次 N最佳 N最高',out)
    print('At #1 in both directions, original/Y/N',
          [sum(int(a[k])==int(b[k])==1 for a,b in zip(out[::2],out[1::2])) for k in (4,9,13)])
    return out


def locations(spec):
    match = re.fullmatch(r'K?(\d+)\.(\d+)(?:-(?:(?:K?(\d+))\.)?(\d+))?',spec)
    assert match, spec
    i,j,k,l=match.groups()
    a,b=index[key(i,j)],index[key(k or i,l or j)]
    assert a<=b,(spec,a,b)
    return range(a,b+1)


def grouping(spec):
    return [i for tok in spec.split() for i in locations(tok)]


def catalogue():
    seg={}
    refs=defaultdict(list)
    for claim in read('parallels.tsv'):
        for i in grouping(claim[1]):
            refs[i].append(claim[0])
    for label,span,basis,subject,source,note in read('segments.tsv'):
        rng=locations(span)
        for k,i in enumerate(rng,1):
            if rows[i][2]:
                continue
            assert i not in seg, rows[i][0]
            seg[i]=[label,rows[rng[0]][0]+'–'+rows[rng[-1]][0],f'{k}/{len(rng)}',basis,subject,source,note]
    assert set(seg)=={i for i,r in enumerate(rows) if not r[2]},[r[0] for i,r in enumerate(rows) if not r[2] and i not in seg]
    out=[]
    for i,r in enumerate(rows):
        if i not in seg:
            continue
        others=[j for j,g in enumerate(groups) if g==r[1] and i!=j]
        examples=' '.join(rows[j][0] for j in others)
        old=' '.join(rows[j][0]+'='+rows[j][2] for j in others if rows[j][2])
        # Longest non-overlapping match containing i. Ties retained, no line crossing.
        hits=[]
        for j in others:
            for a in range(min(i,j,abs(i-j)-1)+1):
                if line[i-a]!=line[i] or line[j-a]!=line[j] or groups[i-a]!=groups[j-a]:
                    break
                b=0
                while (max(i,j)+b+1<len(rows) and a+b+1<abs(i-j)
                       and line[i+b+1]==line[i] and line[j+b+1]==line[j]
                       and groups[i+b+1]==groups[j+b+1]):
                    b+=1
                hits.append((a+b+1,rows[i-a][0]+'~'+rows[j-a][0]))
        n=max((z[0] for z in hits),default=0)
        best=' '.join(z for t,z in hits if n==t and t>=2)
        out.append([r[0],r[1],*seg[i],len(others),examples,old,n,best,' '.join(refs[i]),reg[i][10]])
    put('unnoted.tsv','字位 比形组 考号 考察范围 组内位序 依据 题目 据点 校记 同组他例数 同组位置 旧注他例 最长同序位数 同序起点 本次对勘 框界',out)
    print('Basis',Counter(r[5] for r in out),'matches',Counter(r[12] for r in out),'cross',sum(bool(r[14]) for r in out))
    return out


def component_test(img):
    # Same proportional cut for all 501 forms. Never choose a cut by best score.
    targets='K05.20 K06.13 K07.24 K10.12 K16.08 K11.10 K10.21'.split()
    out=[]
    for gloss,part in [('於','下'),('日','上')]:
        proto=[i for i,r in enumerate(rows) if r[2]==gloss]
        for s in range(2):
            exemplars=[patch(img,s,i) for i in proto]
            for cut in (1/3,3/8,5/12):
                band=(cut,1) if part=='下' else (0,cut)
                test=[patch(img,s,i,band) for i in range(len(rows))]
                # Compute only the rectangular block (templates by candidates).
                a,b=np.stack(exemplars),np.stack(test)
                def match(a,b):
                    mid=normalize(a[:,2:14,2:14])
                    return np.maximum.reduce([np.einsum('ik,jk->ij',mid,normalize(b[:,i:i+12,j:j+12]))
                                              for i in range(5) for j in range(5)])
                scores=((match(a,b)+match(b,a).T)/2).mean(axis=0)
                for p in targets:
                    i=index[p]
                    rank=1+sum(z>scores[i]+1e-10 for j,z in enumerate(scores) if j not in proto)
                    out.append([p,part,gloss,('Y57','N25')[s],f'{cut:.4f}',len(proto),f'{scores[i]:.4f}',rank,len(rows)-len(proto)])
    put('parts.tsv','字位 部分 对照 图源 切点 参照数 相似均分 名次 母数',out)
    return out


def blocks():
    # All occurrences, also those not in the 25 maximal runs.
    out=[]
    for name,start,n in [('内双形','K06.15',2),('八位','K06.14',8),('左式','K03.13',2),
                         ('中式','K07.03',2),('带前形','K07.02',3),('名段','K07.05',2),
                         ('六位','K07.01',6),('夫人','K03.17',2),('女眷候选','K09.21',3),
                         ('病候选','K10.15',3),('之子','K12.20',2),('太师','K01.21',2),
                         ('再见四形','K12.28',4),('共尾双形','K12.30',2)]:
        k=index[start]
        g=groups[k:k+n]
        for i in range(len(rows)-n+1):
            if groups[i:i+n]==g and line[i]==line[i+n-1]:
                def side(j):
                    return rows[j][0]+'/'+groups[j] if 0<=j<len(rows) and line[j]==line[i] else '行界'
                out.append([name,rows[i][0],rows[i+n-1][0],' '.join(g),side(i-1),side(i+n)])
    put('contexts.tsv','比较项 起位 末位 形序 前一位 后一位',out)
    return out


def onset(img):
    # Can the penultimate shape of a pair ending in G045 be recovered visually?
    # Exclude query. Equal weights for both classes regardless of support.
    tests=[i-1 for i,g in enumerate(groups) if g=='G045' and i and line[i]==line[i-1]]
    pool=['G021','G006']
    out=[[rows[i][0],rows[i+1][0],groups[i]] for i in tests]
    for s in range(2):
        sim=simmatrix(np.stack([patch(img,s,i) for i in tests]))
        for k,i in enumerate(tests):
            scores=[np.mean([sim[k,j] for j,t in enumerate(tests) if j!=k and groups[t]==g]) for g in pool]
            out[k].extend([*(f'{m:.4f}' for m in scores),pool[np.argmax(scores)]])
    put('before045.tsv','首位 后位 原组 Y对021 Y对006 Y近组 N对021 N对006 N近组',out)
    return out


def sensitivity():
    """Change neither, either, or both disputed onsets. Freeze all other groups."""
    from build import matches, COUNTS
    out=[]
    base={tuple(r[1:5]) for r in read('runs.tsv')}
    for mask in range(4):
        v=groups.copy()
        if mask&1:
            v[index['K08.10']]='G006'
        if mask&2:
            v[index['K15.12']]='G021'
        cc=[[int(v[index[key(i,j)]][1:]) for j in range(1,n+1)] for i,n in enumerate(COUNTS,1)]
        runs={tuple(r[1:5]) for r in matches(cc)}
        def pairs(ss):
            return ' '.join(a+'-'+b[-2:]+'~'+c+'-'+d[-2:] for a,b,c,d in sorted(ss))
        def count(seq):
            return sum(col[i:i+len(seq)]==seq for col in cc for i in range(len(col)-len(seq)+1))
        out.append([v[index['K08.10']],v[index['K15.12']],len(runs),count([21,45]),count([53,21,45]),
                    count([102,53,21,45,103,104]),pairs(base-runs),pairs(runs-base)])
    put('regroup.tsv','第八行十位 第十五行十二位 最大重文对数 021接045 053接021接045 六位亲属段 去除 加入',out)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--y57',type=Path)
    parser.add_argument('--n25',type=Path)
    args=parser.parse_args()
    assert bool(args.y57)==bool(args.n25)
    if args.y57:
        draw_pair(args.y57,args.n25)
    put('frames.tsv','字位 首版标记 处理 框界 复核记 原左 原上 原右 原下 左 上 右 下 N左 N上 N右 N下 局部相关',frames)
    print(Counter((r[1],r[2],r[3]) for r in frames))
    img=Image.open(A/'revised.png').convert('L')
    retest=repeat_test(img)
    catalogue()
    component_test(img)
    blocks()
    onset(img)
    sensitivity()
    keys='frames unnoted parallels further retest parts sounds revisions contexts before045'.split()
    data={k: read(k+'.tsv') for k in keys}
    for k in ('parallels','sounds','revisions'):
        for r in data[k]:
            assert grouping(r[int(k=='parallels')])
    (A/'revisit.js').write_text('const audit='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',
                               encoding='utf8',newline='\n')


if __name__=='__main__':
    main()
