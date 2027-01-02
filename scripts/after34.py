"""Test possible tails of the straight-foot form against every continuation in Zhun.
python scripts/after34.py A06.pdf P1.pdf
"""
import sys
from collections import Counter
from pathlib import Path
import numpy as np
from parallel34 import images, similarity, vec
from shape34 import write
from pairs34 import pixels, distance


def compare(a06, p1):
    _, cells = similarity(a06)
    rows, out = images(Path(p1))
    triples = [(rows[i-1][1], k, rows[i+1][1]) for i, (k, ch) in enumerate(rows)
               if ch == 'E3CF' and k.split('.')[0] == rows[i+1][0].split('.')[0]]
    followers = sorted({r[2] for r in triples})
    print(len(triples), Counter(r[-1] for r in triples))
    scores = []
    for side in [16, 24, 32]:
        for k in ['K11.18', 'K08.18', 'K12.08']:
            a = cells[k]
            pa = pixels(a, side)
            distances = []
            for t in followers:
                pb = pixels(out[t], side)
                corr = float(vec(a, side) @ vec(out[t], side))
                full = distance(pa, pb)
                lower = [distance(pa[pa[:, 0] >= cut], pb[pb[:, 0] >= cut])
                         for cut in [side//2, round(.4*side), round(.6*side)]]
                distances.append((-corr, full, *lower, t))
            for vals in distances:
                t = vals[-1]
                ranks = [1+sum(v[i] < vals[i] for v in distances) for i in range(5)]
                positions = ' '.join(f'{z}({first})' for first,z,tail in triples if t == tail)
                scores.append([side,k,t,positions,f'{-vals[0]:.4f}',f'{vals[1]:.4f}',*[f'{v:.4f}' for v in vals[2:5]],*ranks])
                if t == 'E4F1' or (k == 'K11.18' and min(ranks) == 1):
                    print(k, side, t, list(map(int, ranks)))
    write('after','边长 萧位 準后字 川位及前字 相关 墨点均距 下半均距 下六成均距 下四成均距 相关序 全距序 下半序 下六成序 下四成序',scores)


if __name__ == '__main__':
    compare(*sys.argv[1:])
