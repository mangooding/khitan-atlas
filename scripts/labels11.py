"""Compare directly adjacent printed glyphs and numeric labels in S71 and S72.
A private-use key is local to these PDFs. It is not the Unicode of a Khitan character.
"""
from collections import defaultdict,Counter
import re,sys
from pathlib import Path
import pypdfium2 as pdf
from build import put,read
from third import verify
def extract(buf):
 reg=re.compile(r'(?<![\ue000-\uf8ff])([\ue000-\uf8ff]{1,10})\s*\((\d{3}(?:-\d{3}){0,9})\)')
 for n,vol in enumerate(buf,1):
  for j,page in enumerate(vol,1):
   for m in reg.finditer(page):
    seq=m[2].split('-')
    if len(seq)==len(m[1]):
     yield n,j,['%04X'%ord(c)for c in m[1]],seq

def keypages(pairs):
    idx=defaultdict(lambda:defaultdict(set))
    for n,j,letters,nums in pairs:
        for c,no in zip(letters,nums):idx[c][no].add((n,j))
    return idx

def run(buf):
    pairs=list(extract(buf))
    key=keypages(pairs)
    out=[];issues=[];audit=[]
    for n,j,letters,nums in pairs:
        bad=[];checked=0
        for pos,(c,no)in enumerate(zip(letters,nums),1):
            # Remove the whole page from every label count before choosing the mode.
            counts=sorted([(len(p-{(n,j)}),k)for k,p in key[c].items()],reverse=True)
            best,label=counts[0];total=sum(cnt for cnt,_ in counts)
            if best<5 or best*10<9*total:continue
            checked+=1
            if label!=no:
                first=min(key[c][label]-{(n,j)})
                issues.append([len(out)+1,'S7'+str(n),j,'-'.join(nums),pos,c,no,label,best,total,'S7%d.%d'%first])
                bad.append(str(pos))
        out.append([len(out)+1,'S7'+str(n),j,' '.join(letters),'-'.join(nums),checked,' '.join(bad)or'—'])
    # Separate index of complete PUA runs. No restoring missing glyphs by numeric extrapolation.
    tails={'\ue079':'122','\ue120':'290','\ue0bc\ue07a':'189-123','\ue0bc\ue120':'189-290'}
    for n,book in enumerate(buf,1):
        for j,t in enumerate(book,1):
            for m in re.finditer(r'[\ue000-\uf8ff]+',t):
                run0=m[0]
                for core,code in (('\ue103\ue032','261-051'),('\ue0fc\ue032','254-051')):
                    if core not in run0:continue
                    root,end=run0.split(core,1)
                    if not root or end not in tails:continue
                    ids=['%04X'%ord(c)for c in root]
                    audit.append(['S7'+str(n),j,' '.join(ids),code,tails[end],' '.join('%04X'%ord(c)for c in run0)])
    put('labels11.tsv','序 书 PDF页 刊本形码 书中数字 可比位数 异位',out)
    put('flags11.tsv','序 书 PDF页 书中数字 位次 刊本形码 书号 异页主号 支持页 号页合计 他例',issues)
    put('tails11.tsv','书 PDF页 前部形码 中段 末段 全列形码',audit)

if __name__=='__main__':
    books=[]
    for i,file in enumerate(sys.argv[1:],1):
        f=Path(file)
        verify(f,next(r[-1] for r in read('sources10.tsv')if r[0]=='S7'+str(i)))
        doc=pdf.PdfDocument(f)
        books.append([u.get_textpage().get_text_range()for u in doc])
        doc.close()
    assert len(books)==2
    run(books)
