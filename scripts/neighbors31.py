"""Recover masked positions using their neighbours only. Test proposed pairs against independent controls."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from pypdf import PdfReader
from joint24 import DATA,read
import csv

def table(name,head,rows):
    with (DATA/(name+'31.tsv')).open('w',encoding='utf8',newline='')as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(head.split())
        out.writerows(rows)

from collections import Counter
from align25 import expand


def compare(y,n):
    keys=[r[0]for r in read('khitan')]
    marked={r[0] for r in read('review30')}
    focus={k for r in read('cases30') for k in expand(r[0])}
    def crops(img,name,a):
        return [img.crop(tuple(map(int,r[a:a+4]))) for r in read(name)]
    sets=[crops(y,'third_frames',5),crops(n,'frames',13)]
    # Sample the neighbours independently. Their outer fifth does not contribute.
    def vec(pics):
        m=np.array([np.asarray(im.resize((30,30),Image.Resampling.BILINEAR),dtype=float)[6:24,6:24] for im in pics]).reshape(len(keys),-1)
        m-=m.mean(1,keepdims=True)
        return m/np.maximum(np.linalg.norm(m,axis=1,keepdims=True),1e-9)
    A,B=map(vec,sets)
    cross=A@B.T
    def valid(i,t):
        return 0<=i+t<len(keys) and keys[i][:3]==keys[i+t][:3]
    def rank(row,j,inds):
        return 1+sum(row[k]>row[j]+1e-7 for k in inds)
    results=[]
    for mode,mat in [('阎找提',cross),('提找阎',cross.T)]:
        for shift in [(-1,),(1,),(-1,1)]:
            pool=[i for i in range(len(keys)) if all(valid(i,t)for t in shift)]
            for i in pool:
                row=np.zeros(len(keys))
                for t in shift:
                    row+=np.roll(mat[i+t],-t)/len(shift)
                alt=max((j for j in pool if j!=i),key=row.__getitem__)
                k=keys[i]
                results.append([mode,k, int(k in marked),int(k in focus),
                                '上下' if len(shift)==2 else ('上' if shift[0]<0 else '下'),
                                len(pool),rank(row,i,pool),f'{row[i]:.6f}',keys[alt],f'{row[alt]:.6f}'])
    table('mask','方向 位置 疑框 待考 留邻 候选 位次 分数 他位 他分',results)
    for dr in ['阎找提','提找阎']:
        best=[r for r in results if r[0]==dr and (r[4]=='上下' or r[1].endswith('.01') or not valid(keys.index(r[1]),1))]
        for sub in (best,[r for r in best if r[2]],[r for r in best if r[3]]):
            print(dr,len(sub),sum(r[6]==1 for r in sub),[(r[1],r[6])for r in sub if r[2] and r[6]!=1][:5])
    # Every contiguous pair competes, including proposals that have other neighbours.
    pairs=[]
    ids=[i for i in range(len(keys)) if valid(i,1)]
    for name,M in [('阎',A@A.T),('提',B@B.T)]:
        for start in 'K01.21 K02.23 K03.23 K06.20 K08.25 K12.13 K10.13 K10.14 K11.16 K11.17 K12.10 K12.11 K12.12 K09.17 K15.23'.split():
            i=keys.index(start)
            row=(M[i]+np.roll(M[i+1],-1))/2
            pool=[j for j in ids if abs(j-i)>1]
            top=sorted(pool,key=row.__getitem__,reverse=True)[:3]
            for j in pool:
                if j in top or keys[j] in 'K01.21 K02.23 K03.23 K06.20 K08.25 K12.13 K10.13 K10.14 K15.23 K09.17'.split():
                    pairs.append([name,start,keys[j],f'{M[i,j]:.6f}',f'{M[i+1,j+1]:.6f}',f'{row[j]:.6f}',len(pool),rank(row,j,pool)])
    table('pair','本 所问 对读 首位分 次位分 均分 候选 名次',pairs)
    print(len(results),len(pairs),[(r[0],r[2],r[-1])for r in pairs if r[1]=='K12.13'])
    order=['K01.21 K01.22 K02.23 K02.24 K03.23 K03.24','K06.20 K06.21 K08.25 K08.26 K12.13 K12.14','K12.09 K12.10 K12.11 K12.12 K12.13 K12.14','K10.13 K10.14 K10.15 K12.15 K12.16 K12.17']
    out=Image.new('L',(6*96,len(order)*182),255)
    for i,line in enumerate(order):
        for j,key in enumerate(line.split()):
            x=96*j;v=i*182
            ImageDraw.Draw(out).text((x+14,v+2),key,fill=0)
            for z,side in enumerate(sets):
                im=side[keys.index(key)]
                sc=min(91/im.width,79/im.height)
                im=im.resize((round(sc*im.width),round(sc*im.height)),Image.Resampling.BILINEAR)
                out.paste(im,(x+(96-im.width)//2,v+17+81*z+(80-im.height)//2))
    out.save(DATA.parent/'assets/pair31.png')


if __name__=='__main__':
    y,n=map(PdfReader,sys.argv[1:])
    compare(y.pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90),
            n.pages[5].images[0].image.convert('L'))
