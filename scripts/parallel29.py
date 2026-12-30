"""Cross-register the surroundings with the contested edge hidden. Also scan N5319 p.9."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from pypdf import PdfReader
from align25 import read, keys, index
from joint24 import DATA
import csv


def write(file, head, rows):
    with (DATA / (file+'29.tsv')).open('w', encoding='utf8', newline='') as f:
        v=csv.writer(f, delimiter='\t', lineterminator='\n')
        v.writerow(head.split())
        v.writerows(rows)


def measure(images):
    boxes=[[tuple(map(int,row[j:j+4])) for row in read(t)] for t,j in [('third_frames',5),('frames',13)]]
    def pair(img,boxes,i):
        l,t,r,y=boxes[i]
        a,u,c,b=boxes[i+1]
        arr=np.array(img.crop((min(l,a),t,max(r,c),b)).resize((48,96),Image.Resampling.BILINEAR),dtype=float)
        return arr,round(96*((y+u)/2-t)/(b-t))
    def whiten(z):
        z=z-z.mean(axis=-1,keepdims=True)
        return z/np.maximum(1e-10,np.linalg.norm(z,axis=-1,keepdims=True))
    def match(A,B,k,w,g):
        # Two side bands in the reference. In the target, omit the same central
        # strip relative to each candidate line, with no input of the target label.
        r=np.r_[k-16:k-g,k+g:k+16]
        source=A[r,24-w:24+w].reshape(1,-1)
        dy,dx=np.mgrid[-7:8,-4:5].reshape(2,-1)
        target=B[r[None,:,None]+dy[:,None,None],np.arange(24-w,24+w)[None,None,:]+dx[:,None,None]]
        sim=(whiten(target.reshape(len(dy),-1))*whiten(source)).sum(axis=-1)
        j=sim.argmax()
        return int(dy[j]),int(dx[j]),f'{sim[j]:.5f}'
    table=[]; cache={}; changes=[]
    prior=read('frames')
    for k,flag,focus,side,yp,np_,key,old,*_ in read('edges28'):
        if key=='行端':
            table.append([k,flag,focus,side,key,yp,np_,old,'—','—','—','—'])
            continue
        if key not in cache:
            i=index(key)
            (A,y),(B,n)=[pair(a,b,i) for a,b in zip(images,boxes)]
            assert 23<=min(y,n)<=max(y,n)<=73,(key,y,n)
            prev=round(96*((int(prior[i][12])+int(prior[i+1][10]))/2-boxes[0][i][1])/(boxes[0][i+1][3]-boxes[0][i][1]))
            if prev!=y:
                assert 23<=prev<=73
                priorerr=[]
                for w0 in (12,16,20):
                    for g0 in (3,5,7):
                        first=prev+match(A,B,prev,w0,g0)[0]-n
                        second=n+match(B,A,n,w0,g0)[0]-prev
                        priorerr.append(max(abs(first),abs(second)))
            rows=[]
            for w in (12,16,20):
                for g in (3,5,7):
                    u,x,p=match(A,B,y,w,g)
                    v,z,q=match(B,A,n,w,g)
                    rows.append([key,keys[i+1],w,g,y,n,u,x,p,v,z,q,abs(y+u-n),abs(n+v-y)])
            if prev!=y:
                # Place the same change on the proposal image (control only).
                hi=boxes[1][i][1]; lo=boxes[1][i+1][3]
                line=round((boxes[1][i][-1]+boxes[1][i+1][1])/2 + (y-prev)*(lo-hi)/96)
                moved=round(96*(line-hi)/(lo-hi))
                assert 23<=moved<=73
                errs=[]
                for r in rows:
                    back=match(B,A,moved,r[2],r[3])[0]
                    errs.append(max(abs(y+r[6]-moved),abs(moved+back-y)))
                changes.append([key,keys[i+1],prior[i][12],boxes[0][i][-1],prev,y,n,
                                sum(e<=2 for e in priorerr),sum(max(r[-2:])<=2 for r in rows),
                                int(np.median(priorerr)),int(np.median([max(r[-2:]) for r in rows])),line,moved,sum(e<=2 for e in errs),int(np.median(errs))])
            cache[key]=rows
        err=[max(r[-2:]) for r in cache[key]]
        table.append([k,flag,focus,side,key,yp,np_,old,sum(v<=2 for v in err),min(err),int(np.median(err)),max(err)])
    write('prior','上 下 二原 三原 二线 三线 提线 二合 三合 二差 三差 提原改 提线改 同移合 同移差',changes)
    write('blind','字位 存疑 待释 边 上字 阎 提 旧合 遮合 最低 中位 最高',table)
    write('bands','上字 下字 半宽 半遮 阎界 提界 正纵 正横 正分 反纵 反横 反分 正差 反差',
          [r for k in sorted(cache) for r in cache[k]])


def peak(a,t,n=9):
    x=np.asarray(a,dtype=float)
    z=np.asarray(t,dtype=float)
    h,w=z.shape
    def sums(u):
        r=np.pad(u.cumsum(0).cumsum(1),((1,0),(1,0)))
        return r[h:,w:]+r[:-h,:-w]-r[h:,:-w]-r[:-h,w:]
    v=np.sqrt(np.maximum(sums(x*x)-sums(x)**2/z.size,1e-6))
    z-=z.mean()
    z=z/np.linalg.norm(z)
    b=np.fft.irfft2(np.fft.rfft2(x)*np.fft.rfft2(z,s=x.shape,axes=(0,1)).conj(),s=x.shape,axes=(0,1))
    b=b[:v.shape[0],:v.shape[1]]/v
    hits=[]
    for j in range(n):
        i,k=np.unravel_index(np.argmax(b),b.shape)
        hits.append((round(float(b[i,k]),4),int(k),int(i),w,h))
        b[max(0,i-h//2):i+h//2,max(0,k-w//2):k+w//2]=-2
    return hits

def scan(g):
    assert g.size==(1270,1316)
    terms=[('五形甲',351,590,388,763),('五形乙',351,1122,388,1295),
           ('百五升',350,764,388,861),('百五',349,763,391,829),('公主',351,417,388,487)]
    rows=[]
    for key,x,y,r,b in terms:
        for j,(score,u,v,w,h) in enumerate(peak(g,g.crop((x,y,r,b))),1):
            rows.append([key,j,u,v,u+w,v+h,score])
    write('search','样 顺 左 上 右 下 相关',rows)
    # Short quotations in native order. Same line and laterally separate examples.
    panel=Image.new('L',(4*51-6,147),255)
    for j,(x,y) in enumerate([(350,764),(351,167),(798,990),(904,556)]):
        panel.paste(g.crop((x-3,y-6,x+42,y+141)),(j*51,0))
    panel.save(DATA.parent/'assets/trio29.png')


if __name__=='__main__':
    y,n=map(PdfReader,sys.argv[1:])
    measure([y.pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90),
             n.pages[5].images[0].image.convert('L')])
    scan(n.pages[8].images[0].image.convert('L'))
