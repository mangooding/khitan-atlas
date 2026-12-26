"""Remove all disputed windows simultaneously as donors. Split Zhun at inline glyphs."""
from collections import Counter
from build import read, put
from fork11 import corp, examine, verify, zhun_lines
from revisit import grouping
from pathlib import Path
import sys


def split(lines):
    cuts = [r for r in read('inlays12.tsv') if r[3]]
    index = dict(sum(lines, []))
    edges = set()
    for _,_,_,a,x,b,y,*_ in cuts:
        if x:
            assert index['Z'+a] == x, (a,x,index['Z'+a])
        if y:
            assert index['Z'+b] == y, (b,y,index['Z'+b])
        if x and y:
            edges.add('Z'+a)
    assert len(edges) == 33
    out = []
    for line in lines:
        part = []
        for k,v in line:
            part.append((k,v))
            if k in edges:
                out.append(part)
                part = []
        if part:
            out.append(part)
    return out


def run(z):
    k = read('khitan.tsv')
    focus = {k[i][0] for r in read('cases11.tsv') for i in grouping(r[0])}
    assert len(focus) == 44
    db = dict(corp(k,z))
    expanded = [[(j, 'G098窄' if j=='K13.36' else t) for j,t in line]
                for line in db['分形连读']]
    grids = {r[0] for r in read('review11.tsv')}
    results, stats = [], []
    for name,lines,deny in [
            ('準纯码',db['準'],set()), ('準断图',split(db['準']),set()),
            ('萧单遮',db['分形连读'],set()), ('萧禁疑',db['分形连读'],focus),
            ('萧禁框',db['分形连读'],focus|grids), ('萧分形',expanded,focus|grids),
            ('萧本行',db['分形本行'],focus|grids)]:
        for d in (1,2):
            rows = examine(lines,d,deny)
            for group,rs in [('全部',rows)]+([('待考',[r for r in rows if r[0] in focus])] if name.startswith('萧') else []):
                counts = Counter(r[-1] for r in rs)
                stats.append([name,d,group,len(rs),*(counts[t] for t in ['中','并','失','无例'])])
            results += [[name,d,*r] for r in rows]
    put('mask12.tsv','底本 半窗 字位 上文 录形 下文 据上数 据下数 据上推 据下推 异处例 判 异行例 判别',results)
    put('score12.tsv','底本 半窗 范围 可试 独中 并见 落空 无例',stats)


if __name__=='__main__':
    src=Path(sys.argv[1])
    verify(src,next(r[-1]for r in read('sources9.tsv')if r[0]=='P1'))
    run(zhun_lines(src))
