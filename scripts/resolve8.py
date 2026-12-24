"""Revisit N4631 photographs with separate horizontal and vertical scales."""
import sys, json
from pathlib import Path
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from pypdf import PdfReader
from trace7 import extract, collect
from build import put, read

def normal(a):
    a=np.asarray(a,dtype=np.float32)
    b=a-a.mean(-1,keepdims=True)
    return b/np.maximum(np.linalg.norm(b,axis=-1,keepdims=True),1e-6)
def compare(original,new,gray):
    candidates=[(int(r[0]),int(r[1])-1,int(r[4]))for r in read("trace7.tsv")]
    frames={r[0]:list(map(int,r[13:17]))for r in read('frames.tsv')}
    jpg=normal([r[-1]for r in new])
    out=[]
    for line in sorted({x[2]for x in candidates}):
        keys=[k for k in frames if int(k[1:3])==line]
        sub=[(n,c)for n,c,l in candidates if l==line]
        target=normal([next(ar for col,*_,ar in original[n-1]['images'] if col==c)for n,c in sub])
        nearest=target@jpg.T
        opts=[{}for _ in sub]
        # Same search window at each position. Score all the positions in
        # the cited line, also checking the preceding line for the Kang variant.
        if line==8:keys+=['K07.17','K16.20']
        for k in keys:
            x1,y1,x2,y2=frames[k]
            x1-=10;x2+=10;y1-=15;y2+=15
            crop=gray.crop((x1,y1,x2,y2))
            for w in [19,22,24,26,29,32,36,40]:
                for h in [19,22,25,28,31,34,38,43,49,56,64]:
                    im=np.asarray(crop.resize((w,h)),dtype='float32')
                    tiles=sliding_window_view(im,(16,16)).reshape(-1,256)
                    scores=np.einsum('ij,kj->ik',target,normal(tiles))
                    for i,idx in enumerate(scores.argmax(axis=1)):
                        val=float(scores[i,idx])
                        if val<=opts[i].get(k,[-1])[0]:continue
                        y,x=divmod(int(idx),w-15)
                        opts[i][k]=[val,k,w,h,x,y,round(x1+x*crop.width/w),round(y1+y*crop.height/h),
                                    round(x1+(x+16)*crop.width/w),round(y1+(y+16)*crop.height/h)]
        for i,(n,c)in enumerate(sub):
            a,b=sorted(opts[i].values(),reverse=True)[:2]
            nb=np.argmax(nearest[i])
            out.append([n,c+1,line,a[1],f'{a[0]:.4f}',b[1],f'{b[0]:.4f}',*a[2:],new[nb][0],f'{nearest[i,nb]:.4f}'])
    return sorted(out)
def refine(old,im):
    frames={r[0]:list(map(int,r[13:17]))for r in read('frames.tsv')}
    rows=[]
    for r,s in zip(read('trace7.tsv'),read('samples8.tsv')):
        assert r[:2]==s[:2]
        if r[-1]=='取样相合' and r[0]!='679':continue
        n,c=int(r[0]),int(r[1])-1
        ref=normal(next(a for col,*_,a in old[n-1]['images']if col==c))
        def find(k,win):
            x,y,r,b=frames[k]
            best=[-1]
            for start in win:
                l,t,w,h=map(int,start)
                for radius in (4,2,1,1):
                    candidates=sorted({(l+i,t+j,w+u,h+v)
                        for i in (-radius,0,radius)for j in (-radius,0,radius)
                        for u in (-radius*2,0,radius*2)for v in (-radius*2,0,radius*2)
                        if 13<=w+u<=104 and 13<=h+v<=100 and x<=l+i+(w+u)/2<r and y<=t+j+(h+v)/2<b})
                    if not candidates:break
                    bmap=normal(np.array([np.asarray(im.crop((xx,yy,xx+ww,yy+hh)).resize((16,16))).ravel()for xx,yy,ww,hh in candidates]))
                    sim=bmap@ref
                    idx=int(sim.argmax());l,t,w,h=candidates[idx]
                    best=max(best,[float(sim[idx]),k,l,t,w,h])
            return best
        opts=[]
        for k in sorted({s[3],s[5],r[5]}):
            if int(k[1:3])!=int(s[2])and n!=334:continue
            x,y,b,v=frames[k];w=b-x;h=v-y
            starts=[(x,y,w,h),(x+4,y-3,w-8,h+6)]
            if k==s[3]:starts.append([s[11],s[12],int(s[13])-int(s[11]),int(s[14])-int(s[12])])
            if k==r[5]:starts.append(r[9:13])
            opts.append(find(k,starts))
        opts.sort(reverse=True)
        score,k,*box=opts[0]
        rows.append([n,c+1,s[2],k,f'{score:.4f}',*box,s[15],s[16]])
    return rows
def sweep(old,im):
    # Two ambiguous labels: ignore the stated line. Rank different centres,
    # correcting for the independently variable width and height.
    frames={r[0]:list(map(int,r[13:17]))for r in read('frames.tsv')}
    trials=[(19,1),(1705,0)]
    targets=normal([next(a for col,*_,a in old[n-1]['images']if col==c)for n,c in trials])
    best=[{}for t in trials]
    for w in range(36,85,4):
        for h in range(26,75,4):
            cw=round(im.width*16/w);ch=round(im.height*16/h)
            a=np.array(im.resize((cw,ch)),dtype=np.float32)
            def sums(x):
                z=np.pad(x.astype(float).cumsum(0).cumsum(1),((1,0),(1,0)))
                return z[16:,16:]-z[16:,:-16]-z[:-16,16:]+z[:-16,:-16]
            var=np.sqrt(np.maximum(sums(a*a)-sums(a)**2/256,.01))
            cut=sliding_window_view(a,(16,16))
            images=np.einsum('xyij,kij->kxy',cut,targets.reshape(-1,16,16))/var
            for i,score in enumerate(images):
                for q in range(3):
                    v,u=np.unravel_index(score.argmax(),score.shape)
                    x=int(round(u*im.width/cw));y=int(round(v*im.height/ch))
                    key=min(frames,key=lambda k:(x+w/2-(frames[k][0]+frames[k][2])/2)**2+(y+h/2-(frames[k][1]+frames[k][3])/2)**2)
                    hit=[float(score[v,u]),key,x,y,w,h]
                    if hit>best[i].get(key,[-1]):best[i][key]=hit
                    score[max(0,v-6):v+7,max(0,u-6):u+7]=-1
    out=[]
    for (n,c),top in zip(trials,best):
        for val,k,x,y,w,h in sorted(top.values(),reverse=True)[:5]:
            out.append([n,c+1,k,f'{val:.4f}',x,y,w,h])
    return out
def run(old,new,im):
    pts=compare(old,new,im)
    put('samples8.tsv','旧序 侧 注行 首位 相关 次位 次相关 缩宽 缩高 偏左 偏上 原左 原上 原右 原下 提案邻号 样图相关',pts)
    put('refine8.tsv','旧序 侧 注行 候选 相关 左 顶 宽 高 提案邻号 样图相关',refine(old,im))
    put('sweep8.tsv','旧序 侧 最近中心 相关 左 顶 宽 高',sweep(old,im))
    print(len(pts),'samples')
if __name__=='__main__':
    n=Path(sys.argv[2])
    run(extract(Path(sys.argv[1])),collect(n),PdfReader(n).pages[5].images[0].image.convert('L'))
