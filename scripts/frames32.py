"""Recheck paired photographs under nine independent vertical framing choices.
Also test identification of a different occurrence, never the same coordinate.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from pypdf import PdfReader
from joint24 import DATA,read
import csv

def table(name,head,rows):
    with (DATA/(name+'32.tsv')).open('w',encoding='utf8',newline='')as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(head.split())
        out.writerows(rows)

from collections import Counter
from align25 import expand


def compare(y,n):
    keys=[r[0]for r in read('khitan')]
    marked={r[0] for r in read('review31')}
    focus={k for r in read('cases31') for k in expand(r[0])}
    def crops(img,name,a):
        return [img.crop(tuple(map(int,r[a:a+4]))) for r in read(name)]
    sets=[crops(y,'third_frames',5),crops(n,'frames',13)]
    def vec(im,u,v):
        w,h=im.size
        # Trim only inside a crop. Do not introduce the neighbouring character.
        return np.asarray(im.crop((0,round(u*h/8),w,h-round(v*h/8))).resize(
            (24,24),Image.Resampling.BILINEAR),float)[:,2:-2].ravel()
    def design(imgs,u,v):
        z=np.stack([vec(im,u,v) for im in imgs])
        z-=z.mean(axis=1,keepdims=True)
        return z/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1e-10)
    designs=[[design(s,u,v) for u,v in [(0,0),(1,0),(0,1)]]for s in sets]
    rows=[];best=[];alternate=[]
    labels=[r[1]for r in read('khitan')]
    repeats=(np.equal.outer(labels,labels)&~np.eye(len(labels),dtype=bool))
    A=np.arange(len(keys))
    for direction,(a,b)in zip(('阎找提','提找阎'),[(0,1),(1,0)]):
        trials=[];others=[]
        for u,L in enumerate(designs[a]):
            for v,R in enumerate(designs[b]):
                m=L@R.T
                pos=1+(m>np.diag(m)[:,None]+1e-7).sum(1)
                trials.append(pos)
                diag=m.diagonal().copy()
                np.fill_diagonal(m,-2)
                winner=m.argmax(1)
                rank=1+(m>np.where(repeats,m,-3).max(1)[:,None]+1e-7).sum(1)
                others.append(rank)
                for i,k in enumerate(keys):
                    rows.append([direction,k,u,v,pos[i],f'{diag[i]:.6f}',keys[winner[i]],f'{m[i,winner[i]]:.6f}'])
                    if repeats[i].any():
                        t=np.where(repeats[i],m[i],-3).argmax()
                        alternate.append([direction,k,u,v,labels[i],keys[t],int(rank[i]),keys[winner[i]]])
        T=np.stack(trials);O=np.stack(others)
        for j,k in enumerate(keys):
            best.append([direction,k,int(k in marked),int(k in focus),labels[j],int(sum(T[:,j]==1)),
                int(T[:,j].max()),int(repeats[j].sum()),int(sum(O[:,j]==1))if repeats[j].any()else '—',
                int(min(O[:,j])) if repeats[j].any()else '—'])
        for sel in [set(keys),marked,focus]:
            selrows=[x for x in best if x[0]==direction and x[1]in sel]
            print(direction,len(selrows),sum(z[5]==9 for z in selrows),sum(z[7]>0 for z in selrows),
                  sum(z[8]==9 for z in selrows),sum(z[8] not in ('—',0) for z in selrows))
        print([(z[1],z[5],z[6])for z in best if z[0]==direction and z[1]in marked and z[5]<9])
    table('trim','方向 字位 甲裁 乙裁 同位名次 同位分 近形 近形分',rows)
    table('others','方向 字位 甲裁 乙裁 原编 最靠前同编 名次 首位',alternate)
    table('frames','方向 字位 疑框 待考 原编 首位次数 最末名次 另见位数 另见居首次数 另见最佳名次',best)
    # For inspection retain each neighbour on the same line. Do not restore lost strokes.
    def rowimg(k):
        i=keys.index(k)
        cells=[j for j in (i-1,i,i+1) if 0<=j<len(keys)and keys[j][:3]==k[:3]]
        block=Image.new('L',(266,182),247)
        ImageDraw.Draw(block).text((13,3),k,fill=0,font_size=15)
        for t in [0,1]:
            for j in cells:
                im=sets[t][j].copy();im.thumbnail((82,74),Image.Resampling.LANCZOS)
                block.paste(im,(7+(j-i+1)*84+(84-im.width)//2,23+t*78+(74-im.height)//2))
        return block
    out=Image.new('L',(4*270,7*186),216)
    for j,k in enumerate(sorted(marked)):out.paste(rowimg(k),(j%4*270,j//4*186))
    out.save(DATA.parent/'assets/frames32.png')
    grid=['K08.14 K08.15 K08.16 K08.17 K08.18 K08.19','K12.04 K12.05 K12.06 K12.07 K12.08 K12.09',
          'K12.10 K12.11 K12.12 K12.13 K12.14 K12.15','K12.17 K12.18 K12.19 K12.20 K12.21 K12.22',
          'K13.12 K13.13 K13.14 K13.15 K13.16 K13.17']
    out=Image.new('L',(6*96,len(grid)*182),255)
    for i,line in enumerate(grid):
        for j,key in enumerate(line.split()):
            x=96*j;v=i*182
            ImageDraw.Draw(out).text((x+14,v+2),key,fill=0)
            for z,side in enumerate(sets):
                im=side[keys.index(key)]
                sc=min(91/im.width,79/im.height)
                im=im.resize((round(sc*im.width),round(sc*im.height)),Image.Resampling.BILINEAR)
                out.paste(im,(x+(96-im.width)//2,v+17+81*z+(80-im.height)//2))
    out.save(DATA.parent/'assets/pair32.png')


if __name__=='__main__':
    y,n=map(PdfReader,sys.argv[1:])
    compare(y.pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90),
            n.pages[5].images[0].image.convert('L'))
