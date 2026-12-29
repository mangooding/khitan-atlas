"""分别在三册 PDF 中查同形连续原字。只去空白，不跨页，不还原图像。"""
import re
import sys
from pathlib import Path
import hashlib
import pypdfium2 as pdf
from align25 import read, write


def scan(files):
    tables = {r[0]:r for r in read('sources25')}
    seq = {'男':'122-254', '女':'021-247', '孩':'311-151-290', '四':'368'}
    patterns = ['男女孩四', '女男孩四', '男女孩', '女男孩', '女孩四', '孩四', '男女', '女男']
    out = []
    for src,file in zip(['R61','S71','S72'], files, strict=True):
        assert hashlib.sha256(Path(file).read_bytes()).hexdigest() == tables[src][-1], src
        with pdf.PdfDocument(str(file)) as book:
            texts = []
            for i in range(len(book)):
                page = book[i]
                text = page.get_textpage()
                texts.append(re.sub(r'\s+', '', text.get_text_bounded()))
                text.close()
                page.close()
        for name in patterns:
            codes = '-'.join(seq[x] for x in name)
            literal = ''.join(chr(0xe000+n-(1 if n < 211 else 2)) for n in map(int, codes.split('-')))
            hits = [str(i+1) for i,t in enumerate(texts) for _ in re.finditer(literal,t)]
            out.append([src,len(texts),name,codes,len(hits),' '.join(hits) or '—'])
    write('books','来源 PDF页数 模式 形串 命中 PDF页',out)


if __name__ == '__main__':
    scan(sys.argv[1:])
