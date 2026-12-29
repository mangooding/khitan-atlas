"""在两种刊本中分别检验第十二行的两条分界，及异行同排字。"""
import sys
import csv
import numpy as np
from PIL import Image
from pypdf import PdfReader
from align25 import DATA, keys, lines, read, index, expand, raster, scores, levels


def write(name, head, rows):
    with (DATA/(name+'26.tsv')).open('w', encoding='utf8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)


def trial(ver, img, boxes):
    a,b,c = map(index, ['K12.10','K12.11','K12.12'])
    top, bot = levels(boxes)
    def one(i, upper, lower):
        l,_,r,_ = boxes[i]
        assert lower > upper
        return raster(img, (l,upper,r,lower))
    def tile(i, u=2, v=2):
        return one(i,top[i,u],bot[i,v])
    ref = np.array([tile(i) for i in range(len(keys))])
    sel = np.flatnonzero((lines[1:]==lines[:-1]) & (lines[:-1]!='K12'))
    pos = list(sel).index(index('K11.14'))
    start, end = top[b,2], bot[c,2]
    cuts = [bot[b,2]] + [start+round((end-start)*p/100) for p in range(25,86)]
    # Keep any narrow gap between boxes for the unshifted control.
    first = np.array([tile(a,2,k) for k in range(5)])
    second = np.array([one(b,top[b,k],y) for k in range(5) for y in cuts])
    third = np.array([one(c,y if j else top[c,2],end) for j,y in enumerate(cuts)])
    def compare(batch, side):
        refs = np.array([tile(i,2,k) if not side else tile(i+1,k,2)
                         for i in sel for k in range(5)])
        return scores(batch,refs).reshape(len(batch),len(sel),5)
    left, right = compare(first,0), compare(second,1)
    f,g,h = [scores(t,ref) for t in (first,second,third)]
    others = np.flatnonzero(lines!='K12')
    def rank(z,r):
        return 1+int(np.sum(z>z[r]))
    def findings(z, where):
        r = max(map(index,where.split()), key=lambda i:z[i])
        return [keys[r],f'{z[r]:.5f}',1+int(np.sum(z[others]>z[r]))]
    for k in range(5):
        for j,y in enumerate(cuts):
            m = len(cuts)*k+j
            pair = (left[k]+right[m])/2
            best = pair.max(1)
            yield [ver,k-2,bot[a,k],j+24 if j else 0,y,len(sel),
                   rank(pair[:,2],pos),rank(best,pos),keys[sel[best.argmax()]],
                   f'{best[pos]:.5f}',int(pair[pos].argmax())-2,
                   *findings(f[k],'K11.14'),*findings(f[k],'K16.05'),
                   *findings(g[m],'K11.15'),*findings(g[m],'K02.09 K05.27 K09.14'),
                   *findings(h[j],'K04.14 K04.17 K06.09 K07.11 K08.02 K08.05')]


def audit(ver, img, boxes):
    # Ask which pairs of comparable printed characters survive the cut.
    targets = sorted({k for r in read('cases25') for k in expand(r[0])} |
                     {r[0] for r in read('review25')})
    edges = {}
    for a,b,z in read('type_edges'):
        for u,v in [(a,b),(b,a)]:
            if u[:3]!=v[:3]:
                edges.setdefault(u,{})[v] = float(z)
    t,b = levels(boxes)
    def sample(i, u, v):
        l,_,r,_ = boxes[i]
        return raster(img,(l,t[i,u],r,b[i,v]))
    ref = np.array([sample(i,2,2) for i in range(len(keys))])
    for k in targets:
        i = index(k)
        pool = np.flatnonzero(lines!=lines[i])
        hyp = sorted([index(v) for v,z in edges.get(k,{}).items() if z>=.90])
        shifts = sorted({(int(t[i,u]),int(b[i,v])) for u in range(1,4) for v in range(1,4)})
        l,y,r,w = boxes[i]
        batch = np.array([raster(img,(l,top,r,bot)) for top,bot in shifts])
        arr = scores(batch,ref)
        winner = pool[arr[:,pool].argmax(1)]
        orig = shifts.index((y,w))
        keep = sum(winner==winner[orig])
        if hyp:
            base = arr[orig]
            best = max(hyp,key=lambda j:base[j])
            ranks = 1+np.sum(arr[:,pool]>arr[:,hyp].max(1)[:,None],axis=1)
            note = [keys[best],ranks[orig],min(ranks),max(ranks),sum(ranks==1)]
        else:
            note = ['—']*5
        yield [k,ver,len(shifts),keys[winner[orig]],keep,len(set(winner)),
               ' '.join(keys[v] for v in hyp) or '—',*note,
               ' '.join(keys[v] for v in winner)]



def crossing(ver,img,boxes,positions=None,only_original=False):
    from collections import deque
    def bridge(region, level, diag=False):
        on = region >= level
        h,w = on.shape
        seen = np.zeros_like(on)
        for x in np.flatnonzero(on[0]):
            if seen[0,x]:
                continue
            todo = deque([(0,x)])
            seen[0,x] = True
            while todo:
                y,u = todo.popleft()
                if y==h-1:
                    return 1
                for i,j in [(y+1,u),(y-1,u),(y,u+1),(y,u-1)] + ([(y+v,u+z) for v in (-1,1) for z in (-1,1)] if diag else []):
                    if 0<=i<h and 0<=j<w and on[i,j] and not seen[i,j]:
                        seen[i,j] = True
                        todo.append((i,j))
        return 0
    for k in positions if positions is not None else ['K12.10','K12.11','K12.12','K12.13','K12.14','K11.14',
              'K09.14','K02.09','K10.13','K10.14','K08.04','K04.16','K06.14']:
        i = index(k)
        l,t,r,h = boxes[i]
        b = boxes[i+1][3]
        a = np.asarray(img.crop((l+round((r-l)*.2),t,r-round((r-l)*.2),b)))
        for j in ([0] if only_original else [0]+list(range(25,86))):
            y = round((b-t)*j/100) if j else h-t
            half = round((b-t)*.06)
            sensitivity = []
            for pct in (4,6,8):
                step = round((b-t)*pct/100)
                sensitivity.extend(bridge(a[y-step:y+step],128,dg) for dg in (False,True))
            yield [ver,k,j,y+t,half,*[bridge(a[y-half:y+half],u) for u in (96,128,160,192)], *sensitivity]


def tail(ver,img,boxes):
    i = index('K12.13')
    l,t,r,y = boxes[i]
    u,_,w,b = boxes[i+1]
    ref = np.array([raster(img,rect) for rect in boxes])
    single = np.flatnonzero(lines!='K12')
    sel = np.flatnonzero((lines[1:]==lines[:-1]) & (lines[:-1]!='K12'))
    cuts = [y]+[t+round((b-t)*j/100) for j in range(25,86)]
    crops = [raster(img,rect) for j,f in enumerate(cuts) for rect in
             [(l,t,r,f),(u,f if j else boxes[i+1][1],w,b)]]
    arr = scores(np.array(crops),ref)
    for j,f in enumerate(cuts):
        a,c = arr[2*j:2*j+2]
        z = (a[sel]+c[sel+1])/2
        def rank(s,k):
            return 1+int(np.sum(s[single]>s[index(k)]))
        def pair(k):
            return 1+int(np.sum(z>z[list(sel).index(index(k))]))
        yield [ver,j+24 if j else 0,f,keys[single[a[single].argmax()]],
               rank(a,'K10.14'),rank(a,'K11.08'),keys[single[c[single].argmax()]],
               rank(c,'K03.11'),rank(c,'K11.09'),keys[sel[z.argmax()]],
               pair('K11.08'),pair('K10.14'),pair('K03.10'),rank(a,'K08.03'),rank(a,'K04.15'),rank(a,'K07.23')]

def run(images):
    tails = []
    rows, checks, bridges = [], [], []
    for ver,file,j,img in images:
        lookup = {r[0]:tuple(map(int,r[j:j+4])) for r in read(file)}
        boxes = [lookup[k] for k in keys]
        rows.extend(trial(ver,img,boxes))
        tails.extend(tail(ver,img,boxes))
        bridges.extend(crossing(ver,img,boxes))
        checks.extend(audit(ver,img,boxes))
    head = '本 前界步 前界行 下界百分数或原界0 下界行 参照数 原界方土名次 调界方土名次 调界最近 方土均分 方土步'
    write('bridge','本 首格 界百分数或原界0 行 半高 阈96 阈128 阈160 阈192 半高4直 半高4斜 半高6直 半高6斜 半高8直 半高8斜',bridges)
    write('tail','本 百分数或原界0 行 前格首 前对十行十四 前对十一行八 后格首 后对三行十一 后对十一行九 连查首 连对十一行八 连对十行十四 连对三行十 前对八行三 前对四行十五 前对七行廿三',tails)
    write('cuts',head+' '+' '.join(k+n for k in '方司土弟折' for n in ['位','分','名次']),rows)
    write('stability','字位 本 切法 原最近 仍居首 不同首选 爱排近形 原界最邻近形 原界名次 最前 最后 居首次数 各次最近',checks)


if __name__=='__main__':
    y,n=sys.argv[1:]
    run([('Y57','third_frames',5,PdfReader(y).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)),
         ('N25','frames',13,PdfReader(n).pages[5].images[0].image.convert('L'))])
