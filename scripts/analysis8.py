"""Keep 501 initial labels, A06 subclasses and raw rubbing diagnostics separate."""
from collections import Counter
from pathlib import Path
import sys
from build import read, put
import numpy as np
from PIL import Image,ImageFilter
from pypdf import PdfReader
from third import verify
from fourth import zhun_lines

# Visual collation, A06 p.270. These are provisional subclasses of G037.
feet={
 '伸足':'K02.26 K03.07 K03.20 K12.21 K13.16 K13.35 K14.08 K14.13 K14.25 K15.06 K15.18',
 '直足':'K06.24 K08.17 K11.17 K12.07 K16.06 K17.04',
 '点列':'K06.17 K08.22'}
types={k:s for s,ks in feet.items()for k in ks.split()}
def extension(im,box,thr):
    l,t,r,b=box
    a=np.asarray(im.crop((l,t,r,b)))
    h,w=a.shape
    def q(i,j):
        y,x=np.nonzero(a[round(i*h):round(j*h)]>thr)
        if len(x)<3:return None
        return np.quantile(x,.94)/w
    stem=q(.18,.54);tail=q(.63,.94)
    if stem is None or tail is None:return '—'
    return f'{100*(tail-stem):.1f}'
def prepare(y,n):
    for path,key in [(y,'Y57'),(n,'N25')]:
        verify(path,next(r[-1]for r in read('sources.tsv')if r[0]==key))
    yy=PdfReader(y).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    nn=PdfReader(n).pages[5].images[0].image.convert('L')
    return yy.filter(ImageFilter.GaussianBlur(1.15)),nn.filter(ImageFilter.GaussianBlur(.4))
def getboxes():
    return [{r[0]:list(map(int,r[i:i+4]))for r in read(tab+'.tsv')}for tab,i in [('third_frames',5),('frames',13)]]
def pixels(img,box,s):
    crop=img.crop(tuple(box))
    a=np.asarray(crop.resize((24,24),Image.Resampling.BILINEAR),float)
    a=np.clip((a-s)/90,0,1);a-=a.mean()
    return a/max(.0001,np.linalg.norm(a))

def fit(imgs,bb):
    result=[]
    for view,(img,boxes,s) in enumerate(zip(imgs,bb,[70,60])):
        for k,k2 in [('K04.13','K04.14'),('K08.01','K08.02')]:
            l,y,r,b=boxes[k]
            l2,t,r2,b2=boxes[k2]
            top=pixels(img,boxes['K13.28'],s)
            leads=['K06.09','K07.11','K12.12']
            foot=[pixels(img,boxes[j],s)for j in leads]
            for cut in range(b-round(.20*(b2-y)),b+round(.20*(b2-y))+1):
                tx=pixels(img,(l,y,r,cut),s)
                fx=pixels(img,(l2,cut,r2,b2),s)
                head=float((top*tx).sum())
                tail=[float((f*fx).sum()) for f in foot]
                avg=(head+sum(tail)/len(tail))/2
                result.append([k,k2,['Y57','N25'][view],b,t,cut,*[f'{v:.4f}'for v in [head,*tail,avg]]])
    return result
def paired(imgs,bb):
    out=[]
    for view,(img,boxes,s)in enumerate(zip(imgs,bb,[70,60])):
        sets=[]
        for k,k2 in [('K04.13','K04.14'),('K08.01','K08.02')]:
            l,y,r,b=boxes[k];l2,t,r2,b2=boxes[k2]
            span=b2-y
            samples=[]
            for u in range(y+round(.32*span),y+round(.77*span)+1):
                samples.append((u,pixels(img,(l,y,r,u),s),pixels(img,(l2,u,r2,b2),s)))
            sets.append(samples)
        for x,up,down in sets[0]:
            for y,u,v in sets[1]:
                one,two=float((up*u).sum()),float((down*v).sum())
                out.append([['Y57','N25'][view],x,y,*[f'{a:.4f}'for a in (one,two,(one+two)/2)]])
    return out
def family(imgs,bb):
    rows=read('khitan.tsv')
    assert [r[0]for r in rows if r[1]=='G037']==sorted(types)
    out=[]
    for j,(k,g,gl,*_)in enumerate(rows):
        if k not in types:continue
        left=rows[j-1][1] if rows[j-1][0][:3]==k[:3]else '行首'
        right=rows[j+1][1] if rows[j+1][0][:3]==k[:3]else '行末'
        tx=types[k]
        if gl:note='刘录旁注子。用作校形参照。'
        elif tx=='伸足':note={
            'K13.35':'与K14.13均在G021后。顶底粘连，只作亲称候选。',
            'K14.13':'同K13.35。伸足较短，G021与子样合读女儿仍有待查。',
            'K14.25':'药师奴妻名之后，蒲速里之前。字形支持亲称。',
            'K15.06':'郑家女夫人之后。形可比子，以下句法未明。'}[k]
        elif tx=='点列':note='茶样后八位重文之一。三竖间点列，不移子义。另与準志丑奴的首形相较。'
        else:note={
            'K06.24':'接广头前形，勿由上一位近女而直译女儿。',
            'K08.17':'两刊均残，爱排右竖直下，与K12.07对举。',
            'K11.17':'上承高样，右竖直。可与準志E3CF比较，参P08。',
            'K12.07':'两图右下均有外伸，与排本直足分类抵牾。保留异议。',
            'K16.06':'下部受损，前司样。与第六行带点者分开。',
            'K17.04':'舟样之后，底部墨点与石痕相杂，未认亲称。'}[k]
        out.append([k,g,tx,left,right,gl or '—',*[extension(img,boxes[k],thr)for img,boxes,thr in zip(imgs,bb,[120,104])],note])
    return out
def masks8():
    rows=read('khitan.tsv')
    keys=[r[0]for r in rows]
    raw=[r[1]for r in rows]
    split={k:'G037'+v for k,v in types.items()}
    edit={
      'K04.12':'重首','K07.30':'重首','K04.13':'重二','K08.01':'重二',
      'K04.15':'重四','K08.03':'重四','K04.16':'重五','K08.04':'重五',
      'K08.15':'四首','K12.05':'四首','K08.18':'四末','K12.08':'四末',
      'K15.23':'山下人','K16.11':'山下短横'}
    assert all(k in keys for k in edit)
    variants={'初编':{},'分足':split,'对排':{**split,**edit}}
    out=[];cross=[]
    for name,changes in variants.items():
        series=[changes.get(k,g)for k,g in zip(keys,raw)]
        for scope in ('同行','连读'):
            for r in (1,2,3):
                buckets={}
                for i in range(r,len(keys)-r):
                    if scope=='同行'and keys[i-r][:3]!=keys[i+r][:3]:continue
                    pattern=tuple(series[i-r:i]+series[i+1:i+r+1])
                    buckets.setdefault(pattern,[]).append(i)
                for indices in buckets.values():
                    for i in indices:
                        cand=[j for j in indices if abs(i-j)>2*r]
                        if not cand:continue
                        values=[series[j]for j in cand]
                        out.append([name,scope,keys[i],r,series[i],' '.join(keys[j]for j in cand),' '.join(values),'是'if series[i]in values else '否'])
            for target in ('G100','G119'):
                for i in range(1,len(series)-1):
                    if series[i]!=target or (scope=='同行'and keys[i-1][:3]!=keys[i+1][:3]):continue
                    cross.append([name,scope,keys[i],series[i-1],target,series[i+1]])
    return {'masks8':('底本 范围 留空位置 每侧长度 当前位置 成例字位 成例形号 原形见于成例',out),
            'neighbors8':('底本 范围 字位 左邻 本形 右邻',cross)}

def concordance(source):
    z=zhun_lines(source)
    terms='E79D E49C E518 E760 E69C E699 E846 E600 E153 E552 E5E3 E3CF E5D0 E4F1 E571 E67B E332 E2DE E814 E723 E157'.split()
    out=[]
    for line,letters in z.items():
        t=[f'{ord(c):04X}'for c in letters]
        for i,c in enumerate(t):
            if c in terms:
                out.append([f'Z{line:02}.{i+1:02}',c,t[i-1]if i else '行首',t[i+1]if i+1<len(t)else '行末',t[i+2]if i+2<len(t)else '—'])
    return out
if __name__=='__main__':
    im=prepare(*map(Path,sys.argv[1:3]))
    bb=getboxes()
    tables=masks8()
    tables['family8']=('字位 初编 爱排分型 左邻 右邻 刘注 阎刊右伸 提案右伸 辨形与限制',family(im,bb))
    tables['templates8']=('首位 次位 图本 前形旧底 后形旧顶 试分界 与十三行 与六行 与七行 与十二行 合计均分',fit(im,bb))
    tables['pairs8']=('图本 第四行试界 第八行试界 上形 下形 均分',paired(im,bb))
    tables['zhun8']=('行位 大字码 前位 后位 后第二位',concordance(Path(sys.argv[3])))
    for k,(head,table)in tables.items():
        put(k+'.tsv',head,table)
        print(k,len(table))
