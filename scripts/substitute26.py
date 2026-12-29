"""形号254、261的单处替换和共现。八录用整块，书中用连续字形串。"""
import sys
import re
from pathlib import Path
from collections import defaultdict
import hashlib
import pypdfium2 as pdf
from corpus12 import REVS, parse, num
from resolve26 import read, write


def index(groups, name, rows, tests, joint):
    db = defaultdict(list)
    for position, block in groups:
        db[tuple(block)].append(position)
        if '254' in block and '261' in block:
            joint.append([name, position, '-'.join(block)])
    def out(b):
        return ['-'.join(b), len(db[b]), ' '.join(db[b]) or '—']
    for b in sorted(db):
        for i, n in enumerate(b):
            if n != '254' or len(b)<2:
                continue
            changed = b[:i]+('261',)+b[i+1:]
            if changed in db:
                rows.append([name,i+1,*out(b),*out(changed)])
    for pat in ['060-X-051-122','061-X-051-122','061-X-051-123','061-X-051-189-122',
                '061-X-051-189-123','061-X-090-152','218-X-311-222','340-262-X',
                '218-254-X-151','340-262-254-X-222']:
        for n in ('254','261'):
            seq = tuple(pat.replace('X',n).split('-'))
            loose = [p for b,loc in db.items() for i in range(len(b)-len(seq)+1)
                     if b[i:i+len(seq)]==seq for p in loc]
            tests.append([name,pat,*out(seq),len(loose),' '.join(loose) or '—'])


def wiki(folder):
    for w,rev in enumerate(REVS):
        for j,col in enumerate(parse(folder / f'w{w}.html', rev),1):
            for i,b in enumerate([num(t) for t in col.split() if num(t)],1):
                yield f'W{w}.{j}.{i}',b


def source(code,file):
    entry = next(r for r in read('sources25') if r[0]==code)
    assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==entry[-1]
    with pdf.PdfDocument(str(file)) as book:
        for i in range(len(book)):
            page = book[i]
            obj = page.get_textpage()
            for s in re.findall('[\ue000-\ue180]+',obj.get_text_bounded()):
                yield str(i+1),[f'{ord(c)-0xe000+(1 if ord(c)<0xe000+210 else 2):03d}' for c in s]
            obj.close()
            page.close()


if __name__=='__main__':
    rows, tests, joint = [], [], []
    index(wiki(Path(sys.argv[1])),'W',rows,tests,joint)
    for code,file in zip(('R61','S71','S72'),sys.argv[2:],strict=True):
        index(source(code,file),code,rows,tests,joint)
    write('exchange','本 换位 甲 数甲 所在甲 乙 数乙 所在乙',rows)
    write('patterns','本 模式 形串 整段数 整段位置 含此串次数 含串位置',tests)
    write('joint','本 位置 串',joint)
