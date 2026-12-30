"""Retest near pairs with held-out edges, and line ends with or without the adjacent line."""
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

def compare(y,n):
    keys=[r[0] for r in read('khitan')]
    def images(img,source,col):
        return np.array([np.asarray(img.crop(tuple(map(int,r[col:col+4]))).resize((30,30),Image.Resampling.BILINEAR),dtype=float)for r in read(source)])
    def norm(arr):
        x=arr.reshape(len(keys),-1)
        x=x-x.mean(1,keepdims=True)
        return x/np.maximum(1e-10,np.linalg.norm(x,axis=1,keepdims=True))
    A,B=images(y,'third_frames',5),images(n,'frames',13)
    pts=np.indices((30,30))
    inner=((pts>=6)&(pts<24)).all(axis=0)
    results=[]
    ids=[i for i in range(len(keys)-1) if keys[i][:3]==keys[i+1][:3]]
    focus=['K01.21','K02.23','K03.23','K06.20','K08.25','K09.17','K12.13','K08.09','K12.15']
    for maskname,mask in [('中央',inner),('外沿',~inner),('全格',inner|~inner),('去上下', (pts[0]>=4)&(pts[0]<26)),('去左右',(pts[1]>=4)&(pts[1]<26))]:
        Y,N=norm(A[:,mask]),norm(B[:,mask])
        for label,arr in [('阎',Y),('提',N)]:
            M=arr@arr.T
            for a in focus:
                i=keys.index(a)
                line=(M[i]+np.roll(M[i+1],-1))/2
                pool=[j for j in ids if abs(i-j)>1]
                for j in pool:
                    if keys[j] not in focus:continue
                    results.append([maskname,label,a,keys[j],f'{line[j]:.6f}',len(pool),int(np.sum(line[pool]>line[j]+1e-7))+1])
    table('part','范围 刊本 所问 对读 均分 候选 名次',results)
    X=norm(A[:,inner])@norm(B[:,inner]).T
    edge=[]
    for name,M in [('阎找提',X),('提找阎',X.T)]:
        for i in range(1,len(keys)-1):
            if keys[i-1][:3]==keys[i+1][:3]:continue
            for kind,off in [('前后',[-1,1]),('行内二邻',[1,2] if keys[i][:3]!=keys[i-1][:3] else [-1,-2])]:
                # Require consecutive lines only for this cross-line sensitivity run, never for segmentation.
                pool=[j for j in range(len(keys)) if min(off)+j>=0 and j+max(off)<len(keys)
                      and (kind=='前后' or keys[j][:3]==keys[j+off[-1]][:3])]
                row=sum(np.roll(M[i+h],-h)for h in off)/2
                best=max((j for j in pool if j!=i),key=row.__getitem__)
                edge.append([name,kind,keys[i],keys[i+off[0]],keys[i+off[1]],len(pool),
                             int(np.sum(row[pool]>row[i]+1e-7))+1,keys[best]])
    table('ends','方向 留邻 位置 甲 乙 候选 次序 他位',edge)
    print('ends',len(edge),[r for r in edge if r[6]!=1][:5])
    for a,b in [('K12.13','K09.17'),('K09.17','K12.13'),('K08.09','K12.15'),('K06.20','K08.25'),('K12.13','K06.20')]:
        print(a,b,[r[-1] for r in results if (r[2],r[3])==(a,b)])


if __name__=='__main__':
    y,n=map(PdfReader,sys.argv[1:])
    compare(y.pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90),
            n.pages[5].images[0].image.convert('L'))
