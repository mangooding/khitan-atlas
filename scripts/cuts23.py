"""Two-edition sensitivity to local cuts. No glyph numbers enter the alignment."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
from pathlib import Path
import csv
import sys
import numpy as np
from PIL import Image
from pypdf import PdfReader
from shape22 import norms, rank, DATA, read


def put(name, head, rows):
    with (DATA / (name+'23.tsv')).open('w', encoding='utf8', newline='') as f:
        t = csv.writer(f,delimiter='\t',lineterminator='\n')
        t.writerow(head.split())
        t.writerows(rows)


def move(img, keys, boxes, frac):
    # Minimize mean grey level in a strip. Limit search by both frame heights.
    trial = {k:list(boxes[k]) for k in keys}
    for a,b in zip(keys,keys[1:]):
        if a[:3] != b[:3]:
            continue
        l,t,r,h = boxes[a]
        ll,tt,rr,hh = boxes[b]
        left, right = max(l,ll), min(r,rr)
        w = right-left
        if w<=0:
            continue
        y = (h+tt)//2
        dist = round(min(h-t,hh-tt)*frac)
        rad = max(1,round(w*.025))
        margin = round(w*.1)
        segment = img.crop((left+margin,y-dist-rad,right-margin,y+dist+rad))
        z = np.asarray(segment,dtype=float).mean(axis=1)
        values = np.convolve(z,np.ones(2*rad),mode='valid')
        k = min(range(len(values)), key=lambda n:(values[n], abs(n-dist)))
        trial[a][3] = trial[b][1] = y + k - dist
    assert all(t<b for l,t,r,b in trial.values())
    return trial


def matrix(img, boxes, keys):
    tiles = np.array([np.asarray(img.crop(boxes[k]).resize((16,16),Image.Resampling.BILINEAR)) for k in keys],dtype=float)
    ctr = norms(tiles[:,2:14,2:14])
    out = np.full((len(keys),len(keys)),-1.)
    for y in range(5):
        for x in range(5):
            v = ctr @ norms(tiles[:,y:y+12,x:x+12]).T
            np.maximum(out,v,out=out)
    return (out+out.T)/2


def test(y,n):
    keys, labels = zip(*(r[:2]for r in read('khitan')))
    pairs = [('K08.15','K12.05',4),('K08.09','K12.15',6),('K09.15','K10.22',4),
             ('K06.14','K08.19',8),('K04.13','K08.01',5),('K09.17','K15.21',4),
             ('K04.30','K11.01',3),('K10.15','K11.01',3)]
    tests = set()
    for a,b,w in pairs:
        i,j=keys.index(a),keys.index(b)
        for s in range(w):
            tests.add((i+s,j+s,1))
        tests.add((i,j,w))
    nums = [i for i,k in enumerate(keys) if labels[i]=='G075']
    tests.update((i,j,1) for i in nums for j in nums if i<j)
    for a,b in [('K12.11','K05.27'),('K12.11','K02.09'),('K12.13','K10.14'),
                ('K12.08','K06.02'),('K12.08','K14.14'),('K12.14','K18.10'),
                ('K10.13','K06.26'),('K09.17','K10.24'),('K11.12','K12.05'),
                ('K16.16','K10.11'),('K08.18','K06.02'),('K08.18','K03.04')]:
        tests.add((keys.index(a),keys.index(b),1))
    first,results=[],[]
    for v,file,page,tab,col in [('Y57',y,9,'third_frames',5),('N25',n,6,'frames',13)]:
        img=PdfReader(file).pages[page-1].images[0].image.convert('L')
        if v=='Y57': img=img.transpose(Image.Transpose.ROTATE_90)
        old={r[0]:list(map(int,r[col:col+4])) for r in read(tab)}
        for frac in (0,.15,.25):
            boxes = move(img, keys, old, frac) if frac else old
            mat = matrix(img,boxes,keys)
            for width in sorted({w for _,_,w in tests}):
                block=rank(keys,mat,width)
                for u,w in sorted((i,j) for i,j,s in tests if s==width):
                    for i,j in [(u,w),(w,u)]:
                        a,b=keys[i],keys[j]
                        arr=block[i]
                        assert np.isfinite(arr[j])
                        results.append([v,frac,width,a,b,int(np.isfinite(arr).sum()),1+int((arr>arr[j]).sum()),
                                        '%.4f'%arr[j],keys[arr.argmax()]])
                if width!=1:continue
                for i,a in enumerate(keys):
                    arr = block[i]
                    j=int(arr.argmax())
                    same=[m for m,g in enumerate(labels) if g==labels[i] and np.isfinite(arr[m])]
                    pos=1+int((arr>max(arr[k] for k in same)).sum()) if same else '无'
                    first.append([v,frac,a,labels[i],old[a][1],old[a][3],boxes[a][1],boxes[a][3],
                                  keys[j],labels[j],pos])
    put('cuts','本 比例 字位 初号 旧顶 旧底 试顶 试底 首位 首号 同号名次',first)
    put('target','本 比例 段长 起点 比点 可比段数 名次 相关 首位',results)


if __name__=='__main__':
    test(*sys.argv[1:])
