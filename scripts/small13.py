"""十三校。以印字连续串复查同一前段后接的三种字尾。"""
import re
import csv
from pathlib import Path
from small12 import BOOKS

DATA=Path(__file__).resolve().parents[1]/'data'
RECORDS="""003|S72|639||Hui17-17 中 003-iú-i 的首形|在 un₂-er 与 s-em₂-li₂-er 之间。原书此处未译，首形仍记号。
010|S71|335||Dao36 的 sh-hoii-ci 中形，Gu14、Qing2 居末|作者列五处，词义待考。这里沿用其存疑转写。
035|S72|650–651||Cha20 的 p-au 与 g-úr 之间单列|第650页印字，第651页转写只写35。与035.3分列。
038|S72|515||Dao17 中 ri₃-rí 的首形|在 h-ci-ñ 后、nas-ar 前。卷一第412页分038和038.1，后者记 ri₄。
116|S71|67||Zhuo23 的 h-116-ir-u 第二形|原书引1108年刻文，夹在 dur 与 om-úr 之间的四形块。保留原号。
117|S72|773||纪日语 117-a-sär 的首形|在 xo-mú-er 后，p-ai-ñ 前。月义在末形081，不能给首形定月份或数值。
124|S71|96||Xu24-32 的 ri₄-124 末形|前形为038.1，后接另一字块 s-om-ur-b-ñ。尚无独立读音。
143|S71|398、455||主要用于转写汉语，记 xua|作者据语料计二十见，其所用 EL 词表无例。此处记录转写用途。不要与第17至18页标作144的误排混读。
051|S71|400、500||动词形式中可接122、290或189-290|亲属语 na-ha-án-er 又可省去051。卷二第775页短式印号误，见十三校对勘。
290|S71|400、500||子女复数式末形，亦见于分词尾|并见于 na-án-er 中间。原书未能证明011 an与290 án有音值之差，重音符不宜当作实测音差。"""

# 仅供核验此版 PDF。旧字体私用码不能作跨字体原字编号。
PREFIXES = {
    '025-261':'\ue018\ue103','142-261':'\ue08d\ue103','029-041-261':'\ue01c\ue028\ue103',
    '186-149':'\ue0b9\ue094','189-312':'\ue0bc\ue136','161-366':'\ue0a0\ue16c',
    '238-261':'\ue0ec\ue103','150-098':'\ue095\ue061','119-366':'\ue076\ue16c',
    '133-186-354':'\ue084\ue0b9\ue160','308-261':'\ue132\ue103'}
ENDS = ('\ue032\ue079','\ue032\ue120','\ue032\ue0bc\ue120')


def census(volumes):
    from collections import defaultdict
    seen=defaultdict(lambda: [set(),set(),set()])
    singles=defaultdict(lambda: defaultdict(set))
    for pages,offset in zip(volumes,(-11,505)):
        for page,text in enumerate(pages,offset):
            if not 1<=page<803:
                continue
            for token in re.findall(r'[\ue000-\uf8ff]+',text):
                if len(token)>1:
                    singles[token[:-1]][token[-1]].add(page)
                for i,end in enumerate(ENDS):
                    if token.endswith(end) and len(token)>len(end):
                        seen[token[:-len(end)]][i].add(page)
    pairs={p:v for p,v in seen.items() if v[0] and (v[1] or v[2])}
    assert set(pairs)==set(PREFIXES.values()), '核对版本、PDF取字方式、断行与缺字'
    for key,p in PREFIXES.items():
        print(key,*[','.join(map(str,sorted(s))) or '—' for s in pairs[p]],sep='\t')
    tails={'\ue032':'051','\ue059':'090','\ue08f':'144','\ue096':'151','\ue0dc':'222'}
    shorter={(k,tails[c]):sorted(pages) for k,p in PREFIXES.items() for c,pages in singles[p].items()}
    assert len(shorter)==18 and sum(c=='051' for k,c in shorter)==7
    for (k,c),pages in sorted(shorter.items()):
        print(k+'-'+c,','.join(map(str,pages)),sep='\t')
    counts=[sum(bool(v[i]) for v in pairs.values()) for i in range(3)]
    assert counts==[11,4,10], counts
    print('共现前段数',counts,'三式并见',sum(all(v) for v in pairs.values()))


def verify(*paths):
    import pypdfium2 as pdf
    import hashlib
    volumes=[]
    for path,book in zip(paths,('S71','S72')):
        digest=hashlib.sha256(Path(path).read_bytes()).hexdigest()
        if digest!=next(row[-1] for row in read('sources12') if row[0]==book):
            raise ValueError('所用卷次或PDF版本有别')
        with pdf.PdfDocument(str(path)) as doc:
            pages=[]
            for pg in doc:
                text=pg.get_textpage()
                pages.append(text.get_text_bounded())
                text.close()
                pg.close()
            volumes.append(pages)
    census(volumes)


def read(name):
    with (DATA/(name+'.tsv')).open(encoding='utf8') as fp:
        return list(csv.reader(fp,delimiter='\t'))[1:]

def rows():
    index = {m[1]:r[0] for r in read('small') if (m:=re.search(r'WJ-(\d+)',r[4]))}
    out=[]
    for line in RECORDS.splitlines():
        key,ref,pp,sound,meaning,note=line.split('|')
        title,first,prefix,url=BOOKS[ref]
        page=int(re.match(r'\d+',pp)[0])-first+1
        assert page>0
        if sound:sound=prefix+' '+sound
        out.append([index[key],sound,meaning,note,f'{title} 第{pp}页，旧{key}',url+'#page='+str(page)])
    assert len(out)==len({r[0]for r in out})
    return sorted(out)

if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        if len(sys.argv)!=4 or sys.argv[1]!='--check':
            sys.exit('用法：small13.py [--check 卷一.pdf 卷二.pdf]')
        verify(*sys.argv[2:])
        sys.exit()
    arr=rows()
    with (DATA/'small13.tsv').open('w',encoding='utf8',newline='') as fp:
        w=csv.writer(fp,delimiter='\t',lineterminator='\n')
        w.writerow('编码 新增拟音 新增单字释义 备注 依据 原文URL'.split())
        w.writerows(arr)
    print('十三校条数',len(arr))
    for col in (1,2):
        original={r[0]for r in read('small')if r[col+4]}
        earlier=original|{r[0]for f in ('suppsmall','small7','small8','small9','small10','small11','small12')for r in read(f)if r[col]}
        new={r[0]for r in arr if r[col]}
        print(('拟音','字义及用法')[col-1],len(new),'填旧空栏',len(new-earlier),'合计',len(new|earlier))
