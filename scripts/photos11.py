"""Review queue, separate from the strict matching table. Only retain candidates for visual comparison."""
from build import read,put
from trace7 import extract
from sources9 import samples
from pathlib import Path
import sys
from third import verify
import numpy as np

def run(folder):
    for j in range(1,6):
        verify(folder/f'chart{j}.pdf',next(r[-1]for r in read('sources10.tsv')if r[0]==f'N7{j}'))
    old=extract(folder)
    v=[a for n,s,*_,a in samples(old)if n in (2034,2035)]
    assert len(v)==2 and np.array_equal(v[0],v[1])
    reg={(r[0],r[1]):r for r in read('register9.tsv')}
    head={r[0]:r for r in read('proposal.tsv')}
    rows=[];output=[]
    for r in read('screen10.tsv'):
        if r[-1]not in ('字头','图分','笔数','图分、字头','反查、次图','图分、笔数'):continue
        n,side,h,c=r[:4]
        # Review plates compared by hand. Scores locate images, not character identity.
        label='一图两号'if n in ('2010','2011')else '弱相关'if float(r[10])<.85 else '参看'
        origin=reg[h,c]
        rows.append([n,side,h,c,r[8],r[9]or'空',*r[10:14],label])
        if label=='参看':
            assert float(r[11])<.85 and float(r[13])<.85
            output.append([n,side,head[n][2],h,c,*origin[2:4],origin[-1],*r[10:14],r[-1]])
    put('photos11.tsv','提案序 图次 旧号 旧图次 新笔数 旧笔数 样图 次图 字头 反查次图 取舍',rows)
    put('add11.tsv','提案序 图次 页 旧号 旧图次 册 页次 旧出处 样图分 次图分 字头分 反查次分 十校未收原因',output)
if __name__=='__main__':run(Path(sys.argv[1]))
