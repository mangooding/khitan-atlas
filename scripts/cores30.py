"""Independent retrieval of the same position across two reproductions; no reading as input."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from pypdf import PdfReader
from joint24 import DATA,read
import csv

def table(name,head,rows):
    with (DATA/(name+'30.tsv')).open('w',encoding='utf8',newline='')as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(head.split())
        out.writerows(rows)

def compare(y,n):
    k=[r[0]for r in read('khitan')]
    forms=[r[1]for r in read('khitan')]
    refs=[r[0]for r in read('review29')]
    def pieces(img,source,start):
        return [img.crop(tuple(map(int,r[start:start+4])))for r in read(source)]
    sets=[pieces(y,'third_frames',5),pieces(n,'frames',13)]
    def norm(pics,mask):
        a=np.array([np.asarray(x.resize((24,24),Image.Resampling.BILINEAR),dtype=float)[mask]for x in pics])
        a-=a.mean(axis=1,keepdims=True)
        return a/np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1e-9)
    grid=np.indices((24,24))
    core=((grid>=4)&(grid<20)).all(axis=0)
    rows=[]; tests=[]
    for name,mask in [('全框',np.ones_like(core)),('中部',core),('外圈',~core)]:
        a,b=[norm(pics,mask)for pics in sets]
        sim=np.round(a@b.T,7)
        for direction,z in [('阎找提',sim),('提找阎',sim.T)]:
            ranks=[]
            for i,line in enumerate(z):
                order=np.argsort(-line,kind='stable')
                rank=int(np.count_nonzero(line>line[i]))+1
                j=next(int(h)for h in order if h!=i)
                rows.append([k[i],int(k[i]in refs),name,direction,rank,f'{line[i]:.6f}',k[j],f'{line[j]:.6f}',int(forms[i]==forms[j])])
                ranks.append(rank)
            for label,filt in [('全碑',k),('疑框',refs)]:
                a0=[v for v,key in zip(ranks,k)if key in filt]
                tests.append([name,direction,label,len(a0),sum(r==1 for r in a0),sum(r<=5 for r in a0),max(a0)])
    table('retrieve','字位 存疑 取样 查向 本位名次 本位相关 最强他位 他位相关 他位同组',rows)
    table('portion','取样 查向 范围 格数 首位 前五 末位',tests)
    out=Image.new('RGB',(4*238,7*115),'white')
    pen=ImageDraw.Draw(out)
    for j,key in enumerate(refs):
        x,y0=(j%4)*238,(j//4)*115
        pen.text((x+5,y0),key,fill='black')
        for t,pics in enumerate(sets):
            a=pics[k.index(key)].resize((96,96),Image.Resampling.BILINEAR)
            u,v=x+5+t*106,y0+14
            out.paste(a,(u,v))
            for left,dx in [(16,1),(79,-1)]:
                for top,dy in [(16,1),(79,-1)]:
                    pen.line([(u+left+dx*6,v+top),(u+left,v+top),(u+left,v+top+dy*6)],fill='#e95831',width=2)
    out.save(DATA.parent/'assets'/'cores30.png')
    # Estimate the common translation using the OTHER cells on each line.
    # A second control excludes all flagged cells and uses only the line's clean subset.
    ya,nb=[np.stack([np.asarray(x.resize((24,24),Image.Resampling.BILINEAR),dtype=float)
                     for x in pics])for pics in sets]
    def inner(arr,u=0,v=0):
        t=arr[:,4+v:20+v,4+u:20+u].reshape(len(arr),-1)
        t=t-t.mean(1,keepdims=True)
        return t/np.maximum(np.linalg.norm(t,axis=1,keepdims=True),1e-9)
    ys=inner(ya)
    shifts=[(u,v)for v in range(-4,5)for u in range(-4,5)]
    scores=np.array([(ys*inner(nb,u,v)).sum(1)for u,v in shifts])
    raw=ys@inner(nb).T
    lines=np.array([key[:3]for key in k])
    keep=np.array([key not in refs for key in k])
    trials=[];pred={}
    for count in ('留一','去疑'):
        groups={}
        for i,key in enumerate(k):
            train=(lines==key[:3])
            if count=='去疑':train&=keep
            train[i]=False
            z=scores[:,train].mean(1)
            shift=shifts[int(z.argmax())]
            groups.setdefault(shift,[]).append(i)
            pred[i]=(int(train.sum()),float(z.max()))
        for (u,v),members in sorted(groups.items()):
            ranked=ys[members]@inner(nb,u,v).T
            for idx,i in enumerate(members):
                line=ranked[idx]
                n0,mean=pred[i]
                rank=int(np.sum(line>line[i]+1e-7))+1
                trials.append([k[i],count,n0,u,v,f'{mean:.5f}',int(np.sum(raw[i]>raw[i,i]+1e-7))+1,
                               rank,f'{raw[i,i]:.5f}',f'{line[i]:.5f}',k[int(line.argmax())]])
    table('held','字位 训练 训练数 提横 提纵 训练均值 原序 改序 原分 改分 首位',sorted(trials))
    # Compare ALL competitors after the same local search, in both directions.
    # Restrict reference to its central 16*16, search in a 24*24 target.
    pairs=[]
    for direction,src,dst in [('阎找提',ya,nb),('提找阎',nb,ya)]:
        ref=inner(src)
        best=np.full((len(k),len(k)),-2.0)
        in_place=[]
        for u,v in shifts:
            m=ref@inner(dst,u,v).T
            best=np.maximum(best,m)
            in_place.append(np.diag(m))
        shared=np.array(in_place).argmax(axis=0)
        for i,line in enumerate(best):
            u,v=shifts[int(shared[i])]
            other=int(np.argsort(-line,kind="stable")[int(line.argmax()==i)])
            rank=int((line>line[i]+1e-7).sum())+1
            pairs.append([k[i],direction,u,v,rank,f'{line[i]:.6f}',k[other],f'{line[other]:.6f}'])
        print(direction,sum(t[4]==1 and t[1]==direction for t in pairs),
              [(t[0],t[2:6])for t in pairs if t[1]==direction and
               (t[0] in refs and (t[4]>1 or t[0].startswith('K18')))])
    table('local','字位 方向 右 下 名次 本位 最强他位 他分',pairs)



if __name__=='__main__':
    y,n=map(PdfReader,sys.argv[1:])
    compare(y.pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90),
            n.pages[5].images[0].image.convert('L'))
