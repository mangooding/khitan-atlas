"""Compare the cut of a stacked pair with attested forms elsewhere on the same stone.
Inputs as in cuts23.py. Keep the evidence for both sides of a cut separate.
"""
from pathlib import Path
import sys, csv, os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
from PIL import Image
from pypdf import PdfReader
from shape22 import read, DATA, norms


def write(name,header,rows):
    with (DATA/(name+'24.tsv')).open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def raster(img,rect):
    return np.asarray(img.crop(rect).resize((16,16),Image.Resampling.BILINEAR),dtype=float)


def scores(a,b):
    # Symmetric max across all 5x5 registrations, as in cuts23.
    m=norms(a[:,2:14,2:14])
    n=norms(b[:,2:14,2:14])
    def compare(m,b):
        result=np.full((len(m),len(b)),-1.)
        for y in range(5):
            for x in range(5):
                v=m @ norms(b[:,y:y+12,x:x+12]).T
                np.maximum(result,v,out=result)
        return result
    return (compare(m,b)+compare(n,a).T)/2


def quantify(img,ver,box,tree,rec):
    lines=np.array([k[:3] for k in keys])
    labels=np.array([r[1] for r in base])
    ref=np.array([raster(img,box[k]) for k in keys])
    # For frame review, omit six rows in sixteen of the height in turn.
    full=scores(ref,ref)
    def other(i):return np.flatnonzero(lines!=lines[i])
    selected=np.array([keys.index(k) for k in review])
    cuts=[(0,16),(0,10),(6,16)]
    def subset(y,z):
        reduced=np.array([raster(img,(l,round(t+(h-t)*y/16),r,round(t+(h-t)*z/16))) for l,t,r,h in (box[k] for k in keys)])
        return scores(reduced[selected],reduced)
    sims=[full[selected]]+[subset(*u) for u in cuts[1:]]
    for j,i in enumerate(selected):
        candidates=other(i)
        for name,mat in zip(['全','上','下'],sims):
            top=candidates[np.argmax(mat[j,candidates])]
            same=candidates[labels[candidates]==labels[i]]
            rank=1+sum(mat[j,candidates]>mat[j,same].max()) if len(same) else '—'
            rec.append([keys[i],ver,name,keys[top],labels[top],f'{mat[j,top]:.5f}',rank])
    targets=[i for i in range(len(keys)-1) if lines[i]==lines[i+1] and
             (labels[i+1]=='G060' or labels[i]=='G028' or keys[i] in ['K12.10','K12.12','K12.13','K10.13','K08.15','K12.05'])]
    for i in targets:
        k,kk=keys[i:i+2]
        l,t,r,h=box[k]
        u,v,w,b=box[kk]
        # Search by percentage, coalescing coincident rows after rounding.
        boundaries=sorted({t+round((b-t)*p/100) for p in range(25,86)} | {(h+v)//2})
        cand=other(i)
        trial=np.array([raster(img,rect) for f in boundaries for rect in [(l,t,r,f),(u,f,w,b)]])
        table=scores(trial,ref[cand])
        for j,y in enumerate(boundaries):
            for side in [0,1]:
                a=table[2*j+side]
                g=labels[i+side]
                same=np.flatnonzero(labels[cand]==g)
                x=int(np.argmax(a))
                if len(same):
                    hit=same[np.argmax(a[same])]
                    found=[keys[cand[hit]],f'{a[hit]:.5f}',1+int(sum(a>a[hit]))]
                    runner=sorted((1+int(sum(a>a[z])),keys[cand[z]]) for z in same)
                    found+=list(runner[1]) if len(runner)>1 else ['—']*2
                else: found=['—']*5
                tree.append([ver,k,kk,y,int(y==(h+v)//2),f'{(y-t)/(b-t):.4f}',b-y,
                             '上' if side==0 else '下',g,keys[cand[x]],f'{a[x]:.5f}',*found])


base=read('khitan')
keys=[r[0] for r in base]
review=[r[0] for r in read('review23')]


def candidates(rows,boxes):
    pairs=[]
    for k in dict.fromkeys(r[1]for r in rows):
        byver=[]
        for ver,box in boxes.items():
            b=[r for r in rows if r[0]==ver and r[1]==k]
            kk=b[0][2]
            heights=[box[z][3]-box[z][1] for z,g,*_ in base if z[:3]!=k[:3] and g==b[1][8]]
            if not heights or b[0][13]=='—':break
            t,h=box[k][1],box[kk][3]
            c={r[3]:r for r in b if r[7]=='上'}
            e={r[3]:r for r in b if r[7]=='下'}
            runs=[]
            for pct in range(25,86):
                y=t+round((h-t)*pct/100)
                a,d=c[y],e[y]
                runs.append([y,a[11],a[13],d[11],d[13],h-y,min(heights),max(heights),
                             int(min(heights)<=h-y<=max(heights))])
            byver.append(runs)
        if len(byver)==2:
            for pct,u,v in zip(range(25,86),*byver):
                pairs.append([k,kk,pct,*u,*v,max(int(z[i])for z in [u,v] for i in [2,4]),u[-1]*v[-1]])
    write('transfer','前格 后格 比例 阎线 阎上例 阎上名 阎下例 阎下名 阎下高 阎他例最矮 阎他例最高 阎入幅 提线 提上例 提上名 提下例 提下名 提下高 提他例最矮 提他例最高 提入幅 最大名 两本均入幅',pairs)


def plate(images,boxes):
    # A measured section through K12.11–12. Grey levels are reproduced as supplied.
    from io import BytesIO
    from base64 import b64encode
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="247" viewBox="0 0 600 247">',
         '<title>十二行十一至十二格。青虚线为原界，红线为试界，右侧两图为异行参照。</title>',
         '<rect width="600" height="247" fill="#f5f3eb"/>',
         '<g text-anchor="middle" font-family="serif" font-size="16" fill="#163937">']
    def plot(img,a,b,w,h):
        f=BytesIO()
        img.save(f,format='PNG')
        out.append(f'<image x="{a}" y="{b}" width="{w}" height="{h}" preserveAspectRatio="none" href="data:image/png;base64,{b64encode(f.getvalue()).decode()}"/>')
    for j,(v,name) in enumerate([('Y57','阎刊'),('N25','提案本')]):
        box=boxes[v]
        x=j*300
        l,t,r,h=box['K12.11']
        _,b,_,m=box['K12.12']
        old=(h+b)//2
        out.append(f'<text x="{x+85}" y="23">{name}  12.11–12</text>')
        plot(images[j].crop((l,t,r,m)),x+15,33,140,200)
        for cut,col,dash in [(old,'#5fe7db',5),(t+round((m-t)*.71),'#fb644e',0)]:
            y=33+200*(cut-t)/(m-t)
            out.append(f'<path d="M{x+6},{y:.2f}h158" stroke="{col}" stroke-width="2.2" stroke-dasharray="{dash if dash else "none"}"/>')
        for a,label,top in [('K09.14','09.14',23),('K08.05','08.05',186)]:
            l,t,r,h=box[a]
            out.append(f'<text x="{x+230}" y="{top}">{label}</text>')
            plot(images[j].crop(box[a]),x+180,top+10,100,min(115,round(100*(h-t)/(r-l))))
    out.append('</g></svg>')
    (DATA.parent/'assets'/'joint24.svg').write_text('\n'.join(out)+'\n',encoding='utf8',newline='\n')


def compare_two(img,ver,box):
    # G135 also occurs at K13.32. Do not use that unglossed name position
    # as a training example for the numeral.
    examples={k:g for k,g,gloss,*_ in base if
              (g=='G060' and k!='K12.12') or (g=='G135' and gloss=='二')}
    assert len(examples)==9
    tests=[(k,g,'原框',box[k]) for k,g in examples.items()]
    l,_,r,b=box['K12.12']
    top=box['K12.11'][1]
    for pct in (70,71,83):
        y=top+round((b-top)*pct/100)
        tests.append(('K12.12','待考',str(pct),(l,y,r,b)))
    mat=np.array([raster(img,a[3]) for a in tests])
    s=scores(mat,mat[:len(examples)])
    out=[]
    for i,(k,g,pct,_) in enumerate(tests):
        best=[]
        for code in ('G060','G135'):
            j=max((j for j,z in enumerate(examples) if examples[z]==code and z[:3]!=k[:3]),
                  key=lambda j:s[i,j])
            best.append((tests[j][0],s[i,j]))
        (a,u),(z,v)=best
        out.append([ver,k,g,pct,a,f'{u:.6f}',z,f'{v:.6f}',
                    'G060' if u>v else 'G135' if v>u else '同分'])
    return out


def go(images):
    trials=[]; rec=[]; boxes={}
    for img,(ver,file,j) in zip(images,[('Y57','third_frames',5),('N25','frames',13)],strict=True):
        box={r[0]:list(map(int,r[j:j+4]))for r in read(file)}
        boxes[ver]=box
        quantify(img,ver,box,trials,rec)
    write('two','本 位置 组 分法 右折例 右折相关 二例 二相关 近组',
          [row for img,(v,b) in zip(images,boxes.items()) for row in compare_two(img,v,b)])
    plate(images,boxes)
    candidates(trials,boxes)
    write('joint','本 前格 后格 试线 旧界 前占比 后高 部位 初号 异行首选 相关 同号最近 同号相关 同号名次 次例名次 次例',trials)
    write('halves','字位 本 取段 首选 首号 相关 同号名次',rec)


if __name__=='__main__':
    y,n=sys.argv[1:]
    go([PdfReader(y).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90),
        PdfReader(n).pages[5].images[0].image.convert('L')])
