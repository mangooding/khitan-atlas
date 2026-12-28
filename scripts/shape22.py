"""二十二校。按影印本原框检索，参数、来源与限制见 data/twentysecond.md。"""
import csv
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image
from pypdf import PdfReader
from events17 import read, DATA


def write(name, header, rows):
    with (DATA / (name+'22.tsv')).open('w',encoding='utf8',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)


def norms(tiles):
    x=tiles.reshape(len(tiles),-1)
    x=x-x.mean(axis=1,keepdims=True)
    return x/np.maximum(1e-9,np.linalg.norm(x,axis=1,keepdims=True))


def scores(file, page, rotate, table, start, keys, gs, v, whole, links):
    img=PdfReader(file).pages[page-1].images[0].image.convert('L')
    if rotate:
        img=img.transpose(Image.Transpose.ROTATE_90)
    boxes={r[0]:tuple(map(int,r[start:start+4])) for r in read(table)}
    mutual(img,boxes,keys,v,links)
    whole.extend(borders(img,boxes,keys,gs,v))
    tiles=np.array([np.asarray(img.crop(boxes[k]).resize((16,16),Image.Resampling.BILINEAR)) for k in keys],dtype=float)
    ctr=norms(tiles[:,2:14,2:14])
    out=np.full((len(tiles),len(tiles)),-1.)
    for y in range(5):
        for x in range(5):
            a=ctr @ norms(tiles[:,y:y+12,x:x+12]).T
            np.maximum(out,a,out=out)
    return (out+out.T)/2


def rank(keys, mat, n):
    idx=np.arange(len(keys)+1-n)
    valid=np.array([keys[i][:3]==keys[i+n-1][:3] for i in idx])
    # 撤去整行。相邻格没有另行移位，同组序号相加。
    block=sum(mat[s:s+len(idx),s:s+len(idx)] for s in range(n))/n
    cols=np.array([k[:3] for k in keys[:len(idx)]])
    block[(cols[:,None]==cols[None,:])|(~valid[:,None])|(~valid[None,:])]=-np.inf
    return block


def borders(img, boxes, keys, gs, v):
    # 统一截取每一整段，所有内框消失。各行首尾不相接。
    out=[]
    for w in [2,3,4,5,6,8]:
        starts=[i for i in range(len(keys)-w+1) if keys[i][:3]==keys[i+w-1][:3]]
        tiles=[]
        for i in starts:
            span=[boxes[k]for k in keys[i:i+w]]
            t,b=span[0][1],span[-1][3]
            l=min(x[0] for x in span)
            r=max(x[2] for x in span)
            tiles.append(np.asarray(img.crop((l,t,r,b)).resize((16,16*w),Image.Resampling.BILINEAR)))
        y=np.array(tiles,dtype=float)
        centre=norms(y[:,3:-3,2:14])
        ix=list(range(len(starts)))
        cut=[('K08.15','K12.05',w) for w in [2,3,4,5]] + [('K06.14','K08.19',8),('K08.09','K12.15',6),
             ('K07.01','K14.02',6),('K09.24','K15.01',5),('K04.25','K16.24',4),
             ('K09.17','K15.21',4),('K08.16','K12.06',3),('K08.17','K12.07',2),
             ('K08.16','K12.06',2),('K04.30','K11.01',3),('K10.15','K11.01',3)]
        cut=[(i,j)for a,b,n in cut if n==w for i,j in [(a,b),(b,a)]]
        queries=[starts.index(keys.index(i)) for i,_ in cut]
        best=np.full((len(queries),len(starts)),-2.)
        for dy in range(7):
            for dx in range(5):
                z=norms(y[:,dy:dy+16*w-6,dx:dx+12])
                np.maximum(best,centre[queries]@z.T,out=best)
        for (i,j),scores in zip(cut,best):
            for r in ix:
                if keys[starts[r]][:3]==i[:3]:scores[r]=-np.inf
            target=scores[starts.index(keys.index(j))]
            u=int(scores.argmax())
            out.append([v,w,i,j,int(np.isfinite(scores).sum()),1+int((scores>target).sum()),'%.4f'%target,keys[starts[u]],'%.4f'%scores[u]])
    return out


def mutual(img, boxes, keys, v, out):
    # 对外框整体的伸缩作敏感性检查。两端同时收进或各放宽 5% 的平均字高。
    for margin in (-.05,0,.05):
        starts=[i for i in range(len(keys)-3) if keys[i][:3]==keys[i+3][:3]]
        tiles=[]
        for i in starts:
            span=[boxes[k]for k in keys[i:i+4]]
            t,b=span[0][1],span[-1][3]
            pad=round((b-t)*margin/4)
            box=(min(x[0] for x in span),t-pad,max(x[2] for x in span),b+pad)
            tiles.append(np.asarray(img.crop(box).resize((16,64),Image.Resampling.BILINEAR)))
        y=np.array(tiles,dtype=float)
        centre=norms(y[:,3:-3,2:14])
        scores=np.full((len(y),len(y)),-2.)
        for dy in range(7):
            for dx in range(5):
                z=norms(y[:,dy:dy+58,dx:dx+12])
                np.maximum(scores,centre@z.T,out=scores)
        cols=np.array([keys[i][:3] for i in starts])
        scores[cols[:,None]==cols[None,:]]=-np.inf
        best=scores.argmax(axis=1)
        for i,j in enumerate(best):
            s=scores[i]; target=keys[starts[j]]
            out.append([v,margin,keys[starts[i]],target,'%.4f'%s[j],int(best[j]==i),
                        '%.4f'%(s[j]-np.partition(s,-2)[-2])])


def compare(y,n):
    keys,gs=zip(*(r[:2] for r in read('khitan')))
    assert len(keys)==501
    links=[];whole=[]
    yz=scores(y,9,True,'third_frames',5,keys,gs,'Y57',whole,links)
    nz=scores(n,6,False,'frames',13,keys,gs,'N25',whole,links)
    write('whole','本 长 本起 比起 候选 比位 相关 首起 首值',whole)
    write('direct','本 边幅 本起 异行首起 相关 互首 与次名差',links)
    ct=Counter((r[2],r[3])for r in links if r[5] and r[2]<r[3])
    write('mutual','甲 乙 六次中互首次数',[[i,j,c]for (i,j),c in sorted(ct.items())])
    frames={r[0]for r in read('review21')}
    pairs=[('K08.15','K12.05',4),('K06.14','K08.19',8),('K08.09','K12.15',6),
           ('K04.25','K16.24',4),('K07.01','K14.02',6),('K09.24','K15.01',5),
           ('K04.13','K08.01',5),('K09.17','K15.21',4),('K09.21','K15.25',3),
           ('K04.30','K11.01',3),('K10.15','K11.01',3),('K12.11','K02.09',1),
           ('K12.11','K05.27',1),('K12.13','K10.14',1),('K12.08','K06.02',1),
           ('K12.08','K14.14',1),('K11.17','K12.07',1),('K12.14','K18.10',1)]
    spans=set()
    for a,b,width in pairs:
        i,j=keys.index(a),keys.index(b)
        for offset in range(width):
            for w in (1,width) if offset==0 else (1,):
                spans.update([(i+offset,j+offset,w),(j+offset,i+offset,w)])
    for a,b in [('K08.15','K12.05'),('K12.05','K08.15')]:
        i,j=keys.index(a),keys.index(b)
        for off,width in [(0,2),(0,3),(1,2),(1,3),(2,2),(-1,5),(0,5)]:
            spans.add((i+off,j+off,width))
    out=[]; rankone=[]; stats=[]
    for v,mat in [('Y57',yz),('N25',nz)]:
        for width in sorted({w for _,_,w in spans}):
            block=rank(keys,mat,width)
            for i,j,w in sorted(spans):
                if width!=w: continue
                s=block[i]
                assert np.isfinite(s[j])
                best=int(s.argmax())
                out.append([v,w,keys[i],keys[j],int(np.isfinite(s).sum()),1+int((s>s[j]).sum()),
                            '%.4f'%s[j],keys[best],'%.4f'%s[best]])
            if width>1: continue
            for i,k in enumerate(keys):
                best=int(block[i].argmax())
                same=[j for j,g in enumerate(gs) if g==gs[i] and np.isfinite(block[i,j])]
                r=1+int((block[i]>max(block[i,j]for j in same)).sum()) if same else None
                rankone.append([v,k,gs[i],keys[best],gs[best],'%.4f'%block[i,best],len(same),r or '无'])
            for label,group in [('全志',keys),('复核',frames),('余格',set(keys)-frames)]:
                rows=[r for r in rankone if r[0]==v and r[1] in group and r[6]]
                stats.append([v,label,len(group),len(rows),*[sum(r[-1]<=m for r in rows)for m in (1,5,10)]])
    write('strips','本 长 本起 比起 候选 比位 相关 首起 首值',out)
    write('nearest','本 位置 初号 首位 首号 首值 外行同号数 首个同号位次',rankone)
    write('rates','本 组 总格 有外例 首位 前五 前十',stats)


if __name__=='__main__':
    if len(sys.argv)==3:
        compare(*sys.argv[1:])
    else:
        sys.exit('python scripts/shape22.py Y57.pdf N25.pdf')
