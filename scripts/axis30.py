"""Direction of visible edges, retaining proportions. The controls do not label the targets."""
import sys, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from pypdf import PdfReader
from cores30 import table,read


def edges(image, radius):
    # Horizontal contours produce a vertical derivative. Do not add a border or a baseline.
    crop=image.resize((64,max(3,round(64*image.height/image.width))),Image.Resampling.BILINEAR)
    a=np.asarray(crop.filter(ImageFilter.GaussianBlur(radius)),dtype=float)
    dy,dx=np.gradient(a)
    y2=float(np.sum(dy[1:-1,1:-1]**2))
    x2=float(np.sum(dx[1:-1,1:-1]**2))
    return y2/max(x2+y2,1e-10)


def run(paths):
    meta={r[0]:r[-1] for r in read('sources30')}
    keys=[r[0] for r in read('khitan')]
    other={'三','四','弟样'}
    control={k:r[3] for r in read('shape30') if r[3] in other|{'二'} for k in r[4].split()}
    marks={'K12.11','K12.12'}
    assert not marks.intersection(control)
    records=[]
    summary=[]
    for (ed,page,name,start),path in zip([('Y57',8,'third_frames',5),('N25',5,'frames',13)],paths,strict=True):
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==meta[ed]
        img=PdfReader(path).pages[page].images[0].image.convert('L')
        if ed=='Y57':
            img=img.transpose(Image.Transpose.ROTATE_90)
        cuts={k:img.crop(tuple(map(int,r[start:start+4]))) for k,r in zip(keys,read(name),strict=True)}
        for radius in (0.5,1.0,1.5):
            score={k:round(edges(im,radius),6) for k,im in cuts.items()}
            a=[k for k in keys if control.get(k)=='二']
            b=[k for k in keys if control.get(k) in other]
            lo=min(score[k] for k in a)
            for k in keys:
                records.append([ed,radius,k,control.get(k,'待验' if k in marks else '—'),
                                f'{score[k]:.6f}',1+sum(v>score[k] for v in score.values())])
            m=sum((score[i]>score[j])+0.5*(score[i]==score[j]) for i in a for j in b)
            summary.append([ed,radius,len(a),len(b),m,len(a)*len(b),lo,score['K12.11'],score['K12.12'],
                            sum(v>=lo for v in score.values())])
    table('orient','本 半径 位 对照 横缘占比 全碑名次',records)
    table('axis','本 半径 二数 余数 二胜计 对数 二最低 十一格 十二格 不低于下限字位',summary)
    for r in summary:print(*r)


if __name__=='__main__':
    run(sys.argv[1:])
