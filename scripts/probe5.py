"""Rerun using the three source files identified in sources.tsv. Only scores are exported."""
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageOps, ImageFilter
from pypdf import PdfReader
from build import read, put
from third import index, ids, simmatrix, verify, mapA, single, grid
from fourth import scans

def page(path, key, n):
    verify(Path(path),next(r[-1] for r in read('sources.tsv') if r[0]==key))
    im=PdfReader(path).pages[n-1].images[0].image.convert('L')
    return im if key=='N25' else im.transpose(Image.Transpose.ROTATE_90)

def types(a):
    coords={r[0]:tuple(map(int,r[2:]))for r in grid}
    def tensor(k,fixed):
        im=a.crop(coords[mapA[k][0]])
        yy=np.where((np.asarray(im)<145).sum(1)>=2)[0]
        m=im.crop((0,yy[0],im.width,yy[-1]+1))
        m.thumbnail((94,94))
        y,x=np.where(np.asarray(m)<155)
        m=m.crop((min(x),min(y),max(x)+1,max(y)+1))
        if fixed:
            canvas=Image.new('L',(104,104),255)
            canvas.paste(m,((104-m.width)//2,(104-m.height)//2))
            m=canvas
        return 1-np.asarray(m.resize((16,16),Image.Resampling.BOX),dtype=float)/255
    sim=sum(simmatrix(np.stack([tensor(k,mode) for k in single])) for mode in (True,False))/2
    full=np.full((501,501),np.nan)
    sel=[index[k] for k in single]
    full[np.ix_(sel,sel)]=sim
    return full

def diagnostic(mats):
    out=[]
    cases=[('此样',['K06.07','K07.10','K12.29','K13.25']),
           ('口下',['K11.12','K05.25','K13.07','K06.15','K16.01']),
           ('舟样',['K04.30','K10.15','K11.01','K16.18','K17.03']),
           ('广头',['K09.17','K06.25','K12.32']),
           ('寺样之前',['K04.05','K04.28','K05.25','K06.03','K10.30','K11.12','K12.02','K16.16','K16.27']),
           ('男孩',['K12.28','K13.24']),('孩子甲',['K12.30','K13.26','K15.29']),
           ('孩子乙',['K12.31','K13.27','K15.30'])]
    for label,chars in cases:
        for k,l in combinations(chars,2):
            row=[label,k,l]
            for _,m in mats:
                score=m[index[k],index[l]]
                row.append('' if np.isnan(score) else f'{score:.5f}')
            out.append(row)
    put('probe5.tsv','项目 甲 乙 阎二 阎三 提案二 爱排',out)

def sweep(ys,ns):
    results=[]
    for j,src in enumerate([ys,ns]):
        code=['Y57','N25'][j]
        boxes={r[0]:list(map(int,r[u:u+4])) for u in ([5,13][j],) for r in read(['third_frames.tsv','frames.tsv'][j])}
        last=int(next(r[-1]for r in read('cuts4.tsv')if r[:2]==[code,'K04.10']))
        lo=boxes['K04.10'][3]
        # Use the same cut for top and bottom, including the N25 3px gap at baseline.
        for cut in [None,*range(lo,last+1)]:
            if cut is not None:
                boxes['K04.10'][3]=boxes['K04.11'][1]=cut
            ims=[]
            for start in ['K04.07','K07.25']:
                for k in ids[index[start]:index[start]+11]:
                    m=ImageOps.invert(src.crop(boxes[k])).filter(ImageFilter.GaussianBlur([1.15,.4][j]))
                    m=m.point(lambda v:255 if v>[148,129][j] else 0)
                    ims.append(1-np.asarray(m.resize((16,16),Image.Resampling.BOX),dtype=float)/255)
            values=simmatrix(np.stack(ims)).diagonal(11)
            means=(values[1:]+values[:-1])/2
            results.append([code,cut or '旧框',1+int(means.argmin()),1+int((means<means[3]).sum()),*[f'{v:.5f}' for v in values]])
    put('sweep5.tsv','图源 界 最低邻对起位 第四五对名次 '+' '.join(f'序{i}'for i in range(1,12)),results)

def concordance(path):
    from fourth import zhun_lines
    import re
    z=zhun_lines(path)
    codes=['E153','E84A','E153 E84A','E84A E153','E84A E01A','E01A E3C0',
           'E846','E6FC','E244','E849','E699','E49C E699','E49C E699 E846',
           'E518 E846','E5E9 E6FC','E11E E846','E518 E846 E44D E0E4',
           'E44D E0E4 E518 E846','E075 * E0E6','E075 * * E0E6']
    out=[]
    for code in codes:
        expr=''.join(chr(int(x,16)) if x!='*' else '.' for x in code.split())
        hits=[f'Z{n:02}.{i+1:02}' for n,row in z.items() for i in range(len(row)) if re.match(expr,row[i:])]
        out.append([code,len(hits),' '.join(hits) or '—'])
    put('zhun5.tsv','刊本内码 行内次数 起位',out)

if __name__=='__main__':
    concordance(Path(sys.argv[4]))
    diagnostic(scans()+[('A06',types(page(sys.argv[1],'A06',4)))])
    sweep(page(sys.argv[2],'Y57',9),page(sys.argv[3],'N25',6))
