"""Index selected contexts without using an editorial sentence boundary."""
from pathlib import Path
import sys, re, hashlib, collections
import pypdfium2 as pdf
from cores30 import table, read
from substitute26 import wiki

def zhun(path):
    meta=next(row for row in read('sources29') if row[0]=='P1')
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==meta[-1]
    lines={}
    with pdf.PdfDocument(path) as doc:
        for pn in range(28,34):
            page=doc[pn-1]
            obj=page.get_textpage()
            for text in obj.get_text_bounded().splitlines():
                m=re.match(r'^\s*(\d{1,2})\.\s*[\ue000-\uf8ff]',text)
                if m:
                    n=int(m[1])
                    assert n not in lines
                    lines[n]=[]
                codes=re.findall('[\ue000-\uf8ff]',text)
                if codes and lines:
                    lines[n].extend(f'{ord(c):04X}' for c in codes)
            obj.close()
            page.close()
    assert list(lines)==list(range(1,37))
    return [(f'Z{i}.{j}',x) for i,seq in lines.items() for j,x in enumerate(seq,1)]

def rows(stream,keys):
    for i,(k,x) in enumerate(stream):
        if x not in keys: continue
        def at(j):
            return stream[j][1] if 0<=j<len(stream) and stream[j][0].split('.')[0]==k.split('.')[0] else '—'
        yield [k,x]+[at(i+t)for t in (-3,-2,-1,1,2,3)]

def work(folder,path):
    W=[(k,'-'.join(t))for k,t in wiki(Path(folder))]
    Z=zhun(path)
    col='位 本 前三 前二 前 后 后二 后三'
    small=list(rows(W,'122-254 311-151-290 021-247 368 369 133-186 311-168 134 135 167 057-220-341 186-149-051-122'.split()))
    large=list(rows(Z,'E571 E4F1 E102 E19D E020 E471 E2E9 E66F E3CF E4B5'.split()))
    table('count',col,small)
    table('order',col,large)
    funerals=list(rows(W,'283-257 □-257 210-262 028-335 057-220-341 057-220-269 283-080-372-152 218'.split()))
    table('decree',col,funerals)
    others=list(rows(W, {t for k,t in W if len(t.split('-'))==2 and t.endswith('-257')}))
    table('lost',col,others)
    # An identical following context is tested on both sides, excluding the target.
    decisions=[]
    for corpus,group in [('八篇',others),('南院',[t for t in others if t[0].startswith('W1.')])]:
        for target in group:
            support=[r for r in group if r!=target and '□' not in r[1]]
            near=[t for t in support if t[4]==target[4] or t[5]==target[5]]
            decisions.append([corpus,target[0],target[1],len(support),
                              sum(t[1]=='283-257'for t in support),len(near),
                              ' '.join(t[0]for t in near) or '—',' '.join(sorted({t[1]for t in near})) or '—'])
    table('infer','库 被遮 原列 余例 起283 贴邻 位置 所见',decisions)
    print(collections.Counter(t[1]for t in others))
    for r in decisions:
        if r[2]=='□-257':print(*r)
    print(len(others),len(decisions),len(funerals))
    # Preserve only the controls required to compare numeric syntax and verbal endings.
    spans=[]
    for root,l,r in [('Z4',5,12),('Z6',22,26),('Z11',25,28),('Z25',2,5),('Z20',10,13),
                     ('Z23',8,21),('Z36',3,10),('Z32',7,10),('Z34',21,23),
                     ('W0.27',44,47),('W0.28',15,19),('W1.33',17,20),('W0.29',10,12),
                     ('W1.27',44,46),('W1.28',1,11)]:
        src=dict(Z if root.startswith('Z')else W)
        spans.append([f'{root}.{l}',f'{root}.{r}',r-l+1,' '.join(src[f'{root}.{j}']for j in range(l,r+1))])
    table('span','起 讫 长 形序',spans)
    print(spans[:3])
if __name__=='__main__':
    work(*sys.argv[1:])
