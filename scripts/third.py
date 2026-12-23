"""Third edition. Run after revisit.py. Neither network access nor a Kitan font is needed."""
import argparse
import hashlib
import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageOps
from build import A, read, put, PAPER
from revisit import index, rows, groups, grouping, simmatrix, patch

ids=list(index)
grid=read('a_grid.tsv')
mapA=defaultdict(list)
for r in grid:
    for k in r[1].split():
        mapA[k].append(r[0])
unit=[k for k in ids if len(mapA[k])==1 and len(grid[[a[0] for a in grid].index(mapA[k][0])][1].split())==1]
omit={'K17.03','K17.05'}  # empty boxes printed by A06
single=[k for k in unit if k not in omit]
assert len(grid)==505 and len(unit)==494 and len(single)==492
pos={k:i for i,k in enumerate(single)}
G=dict(zip(ids,groups))


def verify(source,digest):
    assert hashlib.sha256(source.read_bytes()).hexdigest()==digest,source


def make_edges(pdf):
    from pypdf import PdfReader
    verify(pdf,next(r[-1] for r in read('sources.tsv') if r[0]=='A06'))
    a=PdfReader(pdf).pages[3].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    assert a.size==(9930,7020)
    crops={}
    for code,_,*box in grid:
        im=a.crop(tuple(map(int,box)))
        yy=np.where((np.asarray(im)<145).sum(1)>=2)[0]
        im=im.crop((0,yy[0],im.width,yy[-1]+1))
        im.thumbnail((94,94))
        crops[code]=im

    def tensor(k,fixed):
        m=crops[mapA[k][0]]
        y,x=np.where(np.asarray(m)<155)
        m=m.crop((min(x),min(y),max(x)+1,max(y)+1))
        if fixed:
            canvas=Image.new('L',(104,104),255)
            canvas.paste(m,((104-m.width)//2,(104-m.height)//2))
            m=canvas
        return 1-np.asarray(m.resize((16,16),Image.Resampling.BOX),dtype=float)/255

    sim=sum(simmatrix(np.stack([tensor(k,mode) for k in single])) for mode in (True,False))/2
    np.fill_diagonal(sim,-1)
    # Keep every score needed by the scans, together with top matches and diagnostic pairs.
    keep={tuple(sorted((i,int(np.argmax(row))))) for i,row in enumerate(sim)}
    for x,y,n in [('K04.07','K07.25',11),('K06.14','K08.19',8),('K07.01','K14.02',6),
                  ('K06.15','K16.01',2),('K04.30','K10.15',5),('K05.01','K08.07',2),
                  ('K13.03','K18.01',4),('K09.24','K13.21',3),('K12.24','K13.19',2)]:
        for j in range(n):
            keep.add((pos[ids[index[x]+j]],pos[ids[index[y]+j]]))
    pairs=[]
    for i,j in combinations(range(len(single)),2):
        if sim[i,j]>=.799999 or (i,j) in keep:
            pairs.append([single[i],single[j],f'{sim[i,j]:.6f}'])
    put('type_edges.tsv','甲 乙 排形分',pairs)


def boundaries(src):
    shifts={k:int(z) for k,z in read('shifts.tsv')}
    opinions={k:(c,d) for k,c,d in read('review148.tsv')}
    frames=read('frames.tsv')
    out=[]
    for i,r in enumerate(frames):
        k=r[0]
        x,y,l,b=map(int,r[9:13])
        dy=shifts.get(k,0)
        db=shifts.get(ids[i+1],0) if i+1<len(ids) else 0
        assert b+db-y-dy>10
        assert not dy or ids[i-1][:3]==k[:3]
        out.append([k,*opinions.get(k,('','')),dy,db,x,y+dy,l,b+db,' '.join(mapA[k])])
    put('third_frames.tsv','字位 三核 三核记 上移量 下移量 左 上 右 下 爱录格',out)
    if src:
        from pypdf import PdfReader
        verify(src,PAPER)
        im=PdfReader(src).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
        atlas=Image.new('1',(3072,1536),1)
        for i,r in enumerate(out):
            m=ImageOps.invert(im.crop(tuple(r[5:9]))).filter(ImageFilter.GaussianBlur(1.22))
            m.thumbnail((92,92),Image.Resampling.LANCZOS)
            m=m.point(lambda a:255 if a>148 else 0,mode='1')
            atlas.paste(m,(96*(i%32)+(96-m.width)//2,96*(i//32)+(96-m.height)//2))
        atlas.save(A/'third.png',optimize=True)
    print('Recut',sum(bool(r[3] or r[4]) for r in out),Counter(r[1] for r in out))


def matrix():
    m=np.full((501,501),-1.)
    for x,y,s in read('type_edges.tsv'):
        i,j=index[x],index[y]
        m[i,j]=m[j,i]=float(s)
    return m


def runs(m):
    result=[]
    for thresh in (.80,.85,.90,.92,.94):
        for across in (False,True):
            # Consecutive matching pairs on each upper diagonal. Do not link across a
            # non-bijective mapping, an explicit square, or a change of line in strict mode.
            for lag in range(3,499):
                mask=np.diag(m,lag)>=thresh
                q=[]
                for i in np.flatnonzero(mask):
                    j=i+lag
                    same=(q and i==q[-1]+1 and (across or
                          (ids[i][:3]==ids[i-1][:3] and ids[j][:3]==ids[j-1][:3])))
                    if not same:
                        q=[]
                    q.append(i)
                    if len(q)<3 or len(q)>lag:
                        continue
                    if i+1<len(mask) and mask[i+1] and (across or
                            (ids[i][:3]==ids[i+1][:3] and ids[j][:3]==ids[j+1][:3])):
                        continue
                    u=q[0]
                    diff=sum(groups[z]!=groups[z+lag] for z in q)
                    result.append([f'{thresh:.2f}','连行' if across else '行内',len(q),ids[u],ids[i],
                                   ids[u+lag],ids[j],diff,f'{min(m[z,z+lag] for z in q):.4f}'])
    put('type_runs.tsv','门槛 范围 长度 甲首 甲末 乙首 乙末 异组位数 最低分',
        sorted(result,key=lambda r:(r[0],r[1],-r[2],r[3],r[5])))
    print(Counter((r[0],r[1]) for r in result))
    # Search all fully comparable non-overlapping pairs for 3 shared, 2 different, 6 shared.
    all_windows=[i for i in range(491) if all(ids[j] in pos for j in range(i,i+11))]
    valid=[(i,j) for i,j in combinations(all_windows,2) if j-i>=11]
    u,v=np.array(valid).T
    match=np.stack([m[u+i,v+i] for i in range(11)],axis=1)
    out=[]
    for t in (.80,.85,.90,.92,.94):
        yes=match>=t
        # Scores below the storage threshold count as mismatches; never average them.
        hits=np.all(yes[:,:3],axis=1)&~np.any(yes[:,3:5],axis=1)&np.all(yes[:,5:],axis=1)
        out.append([f'{t:.2f}',len(all_windows),len(valid),int(sum(hits)),
                    ' '.join(ids[i]+'~'+ids[j] for i,j in zip(u[hits],v[hits]))])
    put('eleven.tsv','门槛 窗口数 不重叠对数 相合对数 两起位',out)


def compare(m):
    im=Image.open(A/'revised.png').convert('L')
    src=[simmatrix(np.stack([patch(im,s,i) for i in range(501)])) for s in range(2)]
    out=[]
    for x,y,n in [('K04.07','K07.25',11),('K06.14','K08.19',8),('K07.01','K14.02',6),
                  ('K06.15','K16.01',2),('K04.30','K10.15',5),('K05.01','K08.07',2),
                  ('K13.03','K18.01',4),('K09.24','K13.21',3),('K12.24','K13.19',2)]:
        for d in range(n):
            i,j=index[x]+d,index[y]+d
            assert m[i,j]>-1
            out.append([x+'~'+y,d+1,ids[i],ids[j],groups[i],groups[j],f'{m[i,j]:.4f}',
                        *(f'{s[i,j]:.4f}' for s in src)])
    put('alignment.tsv','试段 序 甲 乙 甲组 乙组 爱录 阎刊二版 提案图',out)


def assessment(m):
    base={r[0]:r for r in read('unnoted.tsv')}
    focus={r[0]:r[1:] for r in read('focus_notes.tsv')}
    old={k for k,r in base.items() if r[5]=='待考'}
    once={k for k,r in base.items() if r[9]=='0'}
    review={r[0]:r[1] for r in read('review148.tsv')}
    assert set(focus)==old|once
    cross=defaultdict(list)
    for name in ('witness3','lexicon'):
        for r in read(name+'.tsv'):
            for i in grouping(r[1]):
                cross[ids[i]].append(r[0])
    entries=[]
    for k,note in focus.items():
        matches=[ids[t] for t in np.where(m[index[k]]>=.90)[0]]
        entries.append([k,G[k],'待考' if k in old else '', '单见' if k in once else '',
                        review.get(k,''),*note,' '.join(matches),' '.join(cross[k])])
    put('focus.tsv','字位 组 二版待考 二版单见 三核 进展 问题 据点 校语 爱录近形 第三版对勘',entries)
    print('43 / 77 / 93',[(len(t),Counter(focus[k][0] for k in t),
            sum(bool((m[index[k]]>=.9).any()) for k in t)) for t in [old,once,old|once]])
    # Every internal sequence of at least two positions within the eight, including
    # the two copies themselves and any other site. Never infer a word boundary from one hit.
    results=[]
    for q in ['K06.14','K08.19']:
        for l in range(2,9):
            for off in range(9-l):
                i=index[q]+off
                for mode in ['G','A']:
                    hits=[]
                    for j in range(502-l):
                        if ids[j][:3]!=ids[j+l-1][:3] or j<i+l and i<j+l:
                            continue
                        ok=(groups[i:i+l]==groups[j:j+l] if mode=='G' else
                            all(m[i+t,j+t]>=.9 for t in range(l)))
                        if ok:
                            hits.append(ids[j])
                    results.append([q,off+1,l,mode,ids[i],len(hits),' '.join(hits)])
    put('eight.tsv','所据串 首序 长度 判据 查询首 他例数 他例首',results)
    parts=[i for r in read('reading.tsv') for i in grouping(r[0])]
    assert parts==list(range(501))
    keys='third_frames focus witness3 sources3 lexicon reading eleven alignment'.split()
    data={s:read(s+'.tsv') for s in keys}
    (A/'critical.js').write_text('const critical='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',
                                   encoding='utf8',newline='\n')

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--a06',type=Path)
    p.add_argument('--y57',type=Path)
    args=p.parse_args()
    if args.a06:
        make_edges(args.a06)
    boundaries(args.y57)
    m=matrix()
    runs(m)
    compare(m)
    assessment(m)


if __name__=='__main__':
    main()
