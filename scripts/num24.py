"""Check both neighbours of numerals and both edges of 'children' in W0-W7."""
from pathlib import Path
import re
import sys
from corpus12 import REVS,parse,num
from sequence23 import FOUR,UNITS
from joint24 import write,read


def scan(folder):
    values=UNITS|FOUR
    for r in read('small'):
        m=re.search(r'WJ-(\d+)',r[4])
        if m and re.match('^[一二三四五六七八九十百千万]',r[6]):
            values.add(m[1])
    sides=[]; children=[]; counts=[]
    for w,rev in enumerate(REVS):
        data=[]
        for j,s in enumerate(parse(folder/f'w{w}.html',rev),1):
            blocks=['-'.join(num(x)) for x in s.split() if num(x)]
            data.extend((f'W{w}.{j}.{i}',x) for i,x in enumerate(blocks,1))
        counts.append(len(data))
        def word(i):
            return data[i][1] if 0<=i<len(data) else '—'
        for i,(key,form) in enumerate(data):
            if form in values:
                sides.append([key,form,word(i-2),word(i-1),word(i+1),word(i+2)])
            if form=='311-151-290':
                skip=int(word(i+1)=='122-254')
                j=i+1+skip
                pos=data[j][0] if word(j) in values else '—'
                children.append([key,word(i-2),word(i-1),form,word(i+1),word(i+2),word(i+3),pos])
    assert sum(counts)==4169
    both={r[3] for r in sides} & {r[4] for r in sides}
    both={x for x in both if x not in values and re.fullmatch(r'[0-9.-]+',x)}
    for r in sides:
        r.extend(int(x in both) for x in r[3:5])
    write('both','数位 数形 前二 前一 后一 后二 前一亦见数后 后一亦见数前',sides)
    write('child','孩子位 前二 前一 本形 后一 后二 后三 后接或隔男称之数位',children)


if __name__=='__main__':
    scan(Path(sys.argv[1]))
