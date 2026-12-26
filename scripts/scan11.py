"""Scan printed numerical strings, retaining duplicated citations. No OCR or inferred codes."""
from pathlib import Path
import re
import sys
import pypdfium2 as pdf
from build import read, put
from third import verify

# Keep only complete, hyphenated three-digit sequences. Spaces between blocks
# are meaningful. Repair a page-internal line wrap only at an explicit hyphen.
group = re.compile(r'(?<![0-9.-])((?:[0-9]{3}-)+)((?:254|261)-(?:051|053))-(122|290|189-123|189-290)(?![0-9]|[.-][0-9])')
head = '书码 印页 PDF页 数字全串 前部 中段 尾段'


def scan(paths):
    sums = {r[0]:r[-1] for r in read('sources10.tsv')}
    for code,offset,path in zip(('S71','S72'),(-12,504),paths,strict=True):
        verify(path,sums[code])
        with pdf.PdfDocument(str(path)) as doc:
            for n,pg in enumerate(doc,1):
                t = pg.get_textpage()
                s = t.get_text_bounded()
                t.close()
                pg.close()
                s = re.sub(r'\x02\s*','',s)
                s = re.sub(r'-\s*\n\s*','-',s)
                for m in group.finditer(s):
                    front,mid,end = m.groups()
                    front = front[:-1]
                    if mid=='261-051' or front in ('060','061'):
                        yield [code,n+offset,n,m[0],front,mid,end]


if __name__=='__main__':
    put('stems11.tsv',head,list(scan(map(Path,sys.argv[1:]))))
