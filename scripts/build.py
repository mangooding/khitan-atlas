"""Extract a position concordance. Raw scans stay outside the repository."""
import argparse
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
A = ROOT / 'assets'
PAPER = 'b701efc28cd8807cfaae71b0fc9f5ce0f406ec1fb421cd651c3fd99278bc6f54'
COUNTS = [25,26,28,32,27,27,30,28,29,31,32,32,36,33,30,27,15,13]
# The following guide coordinates are in a 1190 × 1320 working grid.
TOP = [1114,1046,981,917,849,787,726,658,597,533,466,402,343,271,207,140,91,43]
BOT = [1111,1050,985,925,854,781,710,638,568,505,441,379,314,248,178,115,71,51]
UNCERTAIN = {1:[1,7,8,9,13,14,25],2:[3,4,5,11,12,15,22,26],3:[20,22,23,24,25,26,27],
 4:[1,10,11,12,13,14,15,16,17,18,19,28,29,30,31,32],5:[6,7,8,17,26,27],
 6:[7,8,9,12,13,14,23,24,25],7:[9,10,11,12,13,14,15,28],8:[4,5,11,12,13,16,17,18,21,27,28],
 9:[2,10,11,16,19,23,24,25,29],10:[5,6,7,8,13,14,15,16,17,21,22,25,26,30,31],
 11:[1,2,3,4,8,9,10,12,17,18,21,25,26,30,31,32],12:[1,3,4,7,8,10,11,13,14,27,28,29,30,31,32],
 13:[1,2,3,6,7,8,11,12,13,14,18,22,26,30,31,32,34,35,36],
 14:[1,7,12,13,14,15,20,21,22,23,26,27,30,31,32,33],
 15:[1,2,7,8,16,17,22,23,24,25,26,29,30],16:list(range(4,19))+[19,24,25,27],
 17:[1,2,3,4,5,6,9,10,11,14,15],18:[1,2,4,5,6,7,8,9,10,11,12,13]}
def read(name):
    with (DATA/name).open(encoding='utf-8-sig') as f:
        return list(csv.reader(f, delimiter='\t'))[1:]

def put(name, headers, rows):
    with (DATA/name).open('w',encoding='utf8',newline='') as fp:
        w=csv.writer(fp,delimiter='\t',lineterminator='\n')
        w.writerow(headers.split())
        w.writerows(rows)

def coord(i,lo,hi):
    y=(lo+hi)/2
    x=round(TOP[i-1]+(BOT[i-1]-TOP[i-1])*(y-42)/1220)
    w=29 if i<7 else 27 if i<15 else 24
    if i in [10,11]: w=28
    if i in (7,8,9): w=30
    if i==9 and 100<y<700: x+=5
    if i==17:
        x,w=(89 if y<300 else 84 if y<588 else 81 if y<720 else 77),20
    if i==18:
        x,w=(44 if y<251 else 49 if y<510 else 52),23
    # Normalized, counterclockwise-rotated 8600 × 6082 sheet, half-open boxes.
    xx=lambda v:4403+round(v*2347/1190)
    yy=lambda v:2995+round(v*2605/1320)
    return [xx(x-w),yy(lo),xx(x+w),yy(hi)]

def masks(pdf,cells):
    from pypdf import PdfReader
    from PIL import Image, ImageOps, ImageFilter
    assert hashlib.sha256(pdf.read_bytes()).hexdigest()==PAPER, 'Use the exact 1957 scan listed in data/cover_sources.tsv'
    sheet=PdfReader(pdf).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    assert sheet.size==(8600,6082)
    out=Image.new('L',(32*96,((len(cells)+31)//32)*96),255)
    for n,(_,box) in enumerate(cells):
        # Turn the white writing of the rubbing into a black foreground.
        m=ImageOps.invert(sheet.crop(box)).filter(ImageFilter.GaussianBlur(1.22))
        m.thumbnail((92,92),Image.Resampling.LANCZOS)
        out.paste(m,(96*(n%32)+(96-m.width)//2,96*(n//32)+(96-m.height)//2))
    out.point(lambda a:255 if a>148 else 0,mode='1').save(A/'forms.png',optimize=True)

def key(i,j):
    return f'K{int(i):02}.{int(j):02}'

def matches(lines):
    # Maximal equal runs that stay within each line. Overlaps in one line are excluded.
    runs=[]
    for i,a in enumerate(lines,1):
        for k,b in enumerate(lines[i-1:],i):
            for j,x in enumerate(a):
                for m,y in enumerate(b):
                    if x!=y or (i==k and j>=m): continue
                    if j and m and a[j-1]==b[m-1]: continue
                    n=1
                    while j+n<len(a) and m+n<len(b) and a[j+n]==b[m+n]: n+=1
                    if n>=3 and (i!=k or j+n<=m):
                        runs.append([n,key(i,j+1),key(i,j+n),key(k,m+1),key(k,m+n),
                                     ' '.join(f'G{v:03}' for v in a[j:j+n])])
    return sorted(runs,key=lambda r:(-r[0],r[1],r[3]))

def main(pdf):
    src=json.loads((DATA/'segmentation.json').read_text(encoding='utf8'))
    cols=[line['classes'] for line in src]
    assert [len(s) for s in cols]==COUNTS and sum(COUNTS)==501
    gloss={}
    for i,j,e,g,note in read('gloss.tsv'):
        for t in range(int(j),int(e)+1):
            label=g if j==e else f'{g}〔{t-int(j)+1}/{int(e)-int(j)+1}〕'
            assert key(i,t) not in gloss
            gloss[key(i,t)]=(label,note)
    pua={key(i,j):(p,alt,source,k,n) for i,j,p,alt,g,source,k,n in read('pua.tsv')}
    rows=[]
    cells=[]
    groups=defaultdict(list)
    for i,line in enumerate(src,1):
        cuts=line['y']
        assert line['line']==i and len(cuts)==len(cols[i-1])+1
        for j,(lo,hi,num) in enumerate(zip(cuts,cuts[1:],cols[i-1]),1):
            if i==17 and j==6:lo=501  # the preceding gap is not a missing sign
            assert 0<lo<hi<1320
            box=coord(i,lo,hi)
            loc=key(i,j)
            group=f'G{num:03}'
            groups[group].append(loc)
            cells.append((loc,box))
            mark='复核' if j in UNCERTAIN[i] else '常规'
            rows.append([loc,group,*gloss.get(loc,('','')),mark,*box,*pua.get(loc,('','','','',''))])
    ids=set(loc for loc,_ in cells)
    assert len(ids)==501 and len(gloss)==201 and set(gloss)<=ids and set(pua)<=ids
    put('khitan.tsv','字位 比形组 刘氏旁注 旁注说明 图框 x0 y0 x1 y1 比形PUA 参照候选 字表来源 关系 比形说明',rows)
    put('groups.tsv','比形组 次数 字位',[[k,len(v),' '.join(v)] for k,v in groups.items()])
    put('runs.tsv','连续位数 甲首 甲末 乙首 乙末 组号',matches(cols))
    hh=read('cover_cells.tsv')
    for i,txt,n,*_ in read('cover.tsv'):
        assert ''.join(r[3] for r in hh if r[1]==i)==txt and len(txt)==int(n)
    assert len(hh)==230
    for l,_,_,ch,_,_,x,y,r,b,n in hh:
        cells.append((l,list(map(int,(x,y,r,b)))))
    assert len(set(l for l,_ in cells))==731
    if pdf:masks(pdf,cells)
    tables=['khitan','cover_cells','cover','cover_notes','runs','calendar','cases','sources','claims','a06','errata','visual']
    d={t:read(t+'.tsv') for t in tables if (DATA/(t+'.tsv')).is_file()}
    (A/'edition.js').write_text('const edition='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8',newline='\n')
    print('K 501 | H 230 | glossed',len(gloss),'| comparisons',len(pua),'| tentative groups',len(groups),
          '| runs',len(d['runs']),'| review',sum(r[4]=='复核' for r in rows))
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--pdf',type=Path,help='Local 1957 article, only required to regenerate the bitmap masks')
    main(ap.parse_args().pdf)
