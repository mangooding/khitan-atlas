"""Track four proposed endings without pooling spellings or book citations."""
import re
import sys
from pathlib import Path
from collections import defaultdict
from build import read, put
from corpus12 import parse, num, REVS, full

# These are font slots of S71/S72, not Unicode Khitan code points.
SLOTS={'051':0x32,'060':0x3b,'061':0x3c,'076':0x4b,'122':0x79,'123':0x7a,
       '189':0xbc,'238':0xec,'244':0xf2,'245':0xf3,'249':0xf7,'254':0xfc,
       '261':0x103,'290':0x120,'355':0x161,'139':0x8a,'174':0xad,
       '295':0x125,'186':0xb9,'149':0x94}
PREFIX='060-261 061-261 061-254 244-076 238-261 245-249-261 355-261 139-174 295-186-149'.split()
TAIL='122 123 189-122 189-123 290 189-290'.split()


def sign(s):
    return ''.join(chr(0xe000+SLOTS[v])for v in s.split('-'))


def books(paths):
    import pypdfium2 as pdf
    import hashlib
    hashes={r[0]:r[-1] for r in read('sources14.tsv')}
    for key,delta,path in zip(['S71','S72'],[-12,504],paths,strict=True):
        assert hashlib.sha256(path.read_bytes()).hexdigest()==hashes[key]
        with pdf.PdfDocument(str(path)) as doc:
            for i,page in enumerate(doc,1):
                tp=page.get_textpage()
                text=tp.get_text_bounded()
                tp.close()
                page.close()
                yield f'{key}:{i+delta}',text


def align(pages,folder):
    out=defaultdict(list)
    sets=defaultdict(lambda:defaultdict(set))
    whole=re.compile(r'(?<![0-9.-])\d{3}(?:-\d{3})+(?![0-9]|[.-][0-9])')
    seq=re.compile('[\ue000-\uf8ff]+')
    code={sign(h+'-051-'+t):(h,t) for h in PREFIX for t in TAIL}
    for loc,txt in pages:
        norm=re.sub(r'-\s*\n\s*','-',re.sub(r'\x02\s*','',txt))
        for s in whole.findall(norm):
            h,sep,t=s.rpartition('-051-')
            if sep and t in TAIL:
                out['号码',h,t].append(loc)
                sets['号码'][h].add(t)
        for s in seq.findall(txt):
            if s in code:
                h,t=code[s]
                out['印形',h,t].append(loc)
                sets['印形'][h].add(t)
    near=[]
    alt=[]
    for i,rev in enumerate(REVS):
        for j,col in enumerate(parse(folder/f'w{i}.html',rev),1):
            blocks=[num(t)for t in col.split()if num(t)]
            for n,b in enumerate(blocks):
                loc=f'W{i}.{j}.{n+1}'
                if b==('218',):
                    def at(x):
                        return '-'.join(blocks[x]) if 0<=x<len(blocks)else '界'
                    near.append([loc,at(n-1),at(n+1),at(n+2),at(n+3)])
                if not full(b):
                    continue
                h,sep,t='-'.join(b).rpartition('-051-')
                if sep and t in TAIL:
                    out['录文',h,t].append(loc)
                    sets['录文'][h].add(t)
                for first in ('060','061'):
                    for tail in TAIL:
                        v=(first,'261','051',*tail.split('-'))
                        if b[-len(v):]==v:
                            alt.append([loc,first,tail,'同块','-'.join(b)])
                        elif b[-len(v)+1:]==v[1:]:
                            alt.append([loc,first,tail,'异首','-'.join(b)])
    rows=[[h,t,*[' '.join(out.get((x,h,t),[]))or '—'for x in ['号码','印形','录文']]]
          for h in PREFIX for t in TAIL]
    put('grid15.tsv','前段 末段 书中号码 书中连排印形 八篇录文',rows)
    put('dor15.tsv','位置 前一 后一 后二 后三',near)
    put('near15.tsv','位置 比首 末段 比对 录文',alt)
    put('matrix15.tsv','材料 前段 末段种数 四格齐 逐格位置',[
        [x,h,len(tails),'齐' if set(TAIL[:4])<=tails else '缺',
         ' '.join(t+'='+','.join(out[x,h,t]) for t in TAIL if t in tails)]
        for x in ['号码','录文'] for h,tails in sorted(sets[x].items())])


if __name__=='__main__':
    a,b,folder=map(Path,sys.argv[1:])
    align(books([a,b]),folder)
