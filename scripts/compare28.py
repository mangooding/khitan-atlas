"""Read the two published images. Compare the same edge in both and audit the Yongning phrase."""
import sys
from itertools import permutations
import numpy as np
from PIL import Image
from pypdf import PdfReader
from align25 import read, codes, expand, index, keys, raster, scores
from syntax28 import write


def transfer(ims,boxes):
    focus={k for r in read('cases27') for k in expand(r[0])}
    review={r[0] for r in read('review27')}
    points=sorted(focus | review)
    prior={(s,k,a):b for s,k,_,_,a,b,*z in read('border27')}
    cache={}
    def norm(z):
        v=z.reshape(-1).astype(float)
        v-=v.mean()
        return v/max(1e-6,np.linalg.norm(v))
    def sample(v,i):
        # The two outer edges determine the scale, without using the middle edge.
        l,t,r,y=boxes[v][i]
        le,u,ri,b=boxes[v][i+1]
        return np.array(ims[v].crop((min(l,le),t,max(r,ri),b)).resize((48,96),Image.Resampling.BILINEAR)),round(96*((y+u)/2-t)/(b-t))
    def ex(i):
        if i in cache:
            return cache[i]
        (a,y),(b,n)=[sample(v,i) for v in range(2)]
        rows=[]
        for w in (12,16,20):
            for h in (8,12,16):
                z=min(y,n,96-y,96-n,h+7)-7
                def pred(A,B,k):
                    u=norm(A[k-z:k+z,24-w:24+w])
                    return max((u@norm(B[k-z+dy:k+z+dy,24-w+dx:24+w+dx]),dy,dx)
                               for dy in range(-7,8) for dx in range(-4,5))
                s,dy,dx=pred(a,b,y)
                t,rev,rx=pred(b,a,n)
                rows.append([keys[i],keys[i+1],w,h,z,y,n,dy,dx,rev,rx,round(s,5),round(t,5),abs(y+dy-n),abs(n+rev-y)])
        cache[i]=rows
        return rows
    result=[]
    for k in points:
        for step,label in [(-1,'上'),(0,'下')]:
            i=index(k)+step
            head=[k,int(k in review),int(k in focus),label,prior['Y57',k,label],prior['N25',k,label]]
            if not 0<=i<len(keys)-1 or keys[i][:3]!=keys[i+1][:3]:
                result.append(head+['行端']+['—']*5)
                continue
            a=ex(i)
            delta=[max(r[-2:]) for r in a]
            hit=sum(n<=2 for n in delta)
            result.append(head+[keys[i],hit,min(delta),int(np.median(delta)),max(delta),
                                f'{np.median([min(r[11:13]) for r in a]):.3f}'])
    write('shift','上字 下字 半宽 半高 实半高 阎界 提界 正纵 正横 反纵 反横 正分 反分 正差 反差',
          [r for i in sorted(cache) for r in cache[i]])
    write('edges','字位 存疑 待释 边 阎 提 上字 双向合 最低 中位 最高 相关',result)


# N5319 p.9 first embedded image, native pixel coordinates, half-open intervals.
cuts=[[590,625,661,695,730,763],[1122,1158,1193,1227,1261,1295]]
def formula(gong, ims, boxes):
    # Two five-position citations, no interpolation or restoration of the strokes.
    panel=Image.new('L',(5*47-4,2*44-4),255)
    for j,bounds in enumerate(cuts):
        for i in range(5):
            cell=gong.crop((348,bounds[i],391,bounds[i+1]))
            panel.paste(cell,(47*i,44*j+(40-cell.height)//2))
    from joint24 import DATA
    panel.save(DATA.parent/'assets/ning28.png')
    records=[]
    for q,bounds in enumerate(cuts):
        for m in (0,2,4):
            lo,hi=350-m,389+m
            for j in range(5):
                records.append(['甲乙'[q],m,j+1,lo,bounds[j],hi,bounds[j+1]])
    write('ning','段 边 格 左 上 右 下',records)
    out=[]
    for m in (0,2,4):
        ref=np.array([raster(gong,t[3:]) for t in records if t[1]==m])
        cross=scores(ref[:5],ref[5:])
        for i in range(5):
            out.append([m,i+1,*[f'{x:.5f}' for x in cross[i]],int(np.argmax(cross[i]))+1])
    write('repeat','边 甲 乙一 乙二 乙三 乙四 乙五 最近',out)
    rows=[]
    tests=[]
    for v,img in enumerate(ims):
        chars=np.array([raster(img,box) for box in boxes[v]])
        for m in (0,2,4):
            ref=np.array([raster(gong,t[3:]) for t in records if t[1]==m])
            grid=scores(ref,chars)
            ctrl=scores(ref[:5],ref[5:]).diagonal().mean()
            for j in range(2):
                s=grid[5*j:5*j+5]
                combined=sum(s[t,t:t+len(keys)-4] for t in range(5))/5
                for k in ['K12.08','K12.09','K12.10','K12.11','K11.08','K11.14',keys[combined.argmax()]]:
                    i=index(k)
                    rows.append([['Y57','N25'][v],m,'甲乙'[j],k,keys[i+4],*[f'{s[t,i+t]:.4f}' for t in range(5)],
                                 f'{combined[i]:.4f}',1+int((combined>combined[i]).sum()),f'{ctrl:.4f}'])
                for start in ('K12.10','K12.11'):
                    a=index(start)
                    # Keep all five glyphs. Vary order, then compare endings without the stem.
                    b=s[:,a:a+5]
                    orders=list(permutations(range(5)))
                    values=[sum(float(b[t,c]) for t,c in enumerate(o)) for o in orders]
                    order_rank=1+sum(x>values[0]+1e-7 for x in values)
                    for length in (2,3,5):
                        width=len(keys)-length+1
                        totals=sum(s[5-length+t,t:t+width] for t in range(length))/length
                        i=a+5-length
                        tests.append([['Y57','N25'][v],m,'甲乙'[j],start,keys[i],keys[a+4],length,
                                      f'{totals[i]:.4f}',1+int((totals>totals[i]).sum()),width,
                                      order_rank if length==5 else '—'])
    write('order','本 边 段 五形起 比起 比末 长 均 名次 全数 顺序名次',tests)
    write('formula','本 边 段 起 末 一 二 三 四 五 均 名次 内比',rows)


if __name__=='__main__':
    y,n=map(PdfReader,sys.argv[1:])
    ims=[y.pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90),
         n.pages[5].images[0].image.convert('L')]
    boxes=[[tuple(map(int,row[j:j+4])) for row in read(t)] for t,j in [('third_frames',5),('frames',13)]]
    transfer(ims,boxes)
    formula(n.pages[8].images[0].image.convert('L'),ims,boxes)
