"""Restricted shape comparisons between two printed editions.
python scripts/pairs34.py A06.pdf P1.pdf
The alternatives are specified from the two family passages and the open search.
"""
import sys
from pathlib import Path
import numpy as np
from parallel34 import images, similarity, vec, write, read
from PIL import Image


def pixels(im, size):
    y, x = np.where(np.asarray(im) < 155)
    box = im.crop((min(x), min(y), max(x)+1, max(y)+1))
    return np.argwhere(np.asarray(box.resize((size, size), Image.Resampling.BOX)) < 155)


def distance(a, b):
    d = np.sqrt(((a[:, None] - b[None, :])**2).sum(axis=2))
    return (d.min(axis=1).mean() + d.min(axis=0).mean()) / 2


def compare(a06, p1):
    rows, out = images(Path(p1))
    _, cells = similarity(a06)
    codes = [r[1] for r in rows]
    series = [['E854','E6DF'], ['E6DF','E60A'], ['E5B0','E5E9','E7B1'],
              ['E5B0','E5E9'], ['E5E9','E42A'], ['E5E9','E7B1'], ['E5B0','E7B1'],
              ['E757','E431'], ['E757','E431','E7B1']]
    strings = []
    for seq in series:
        match = [rows[i][0] for i in range(len(rows)) if codes[i:i+len(seq)] == seq]
        strings.append([' '.join(seq), len(match), ' '.join(match) or '—'])
    write('strings', '準形 次数 起格含跨行', strings)
    sets = [('川', [r[0] for r in read('forks33')], 'E7B1 E3CF E846'),
            ('谷', [r[0] for r in read('chambers34')], 'E5B0 E5E9 E5F9 E600')]
    results = []
    for size in (16, 24, 32):
        for family, group, choices in sets:
            for key in group:
                a = cells[key]
                alts = choices.split()
                scores = [vec(a, size) @ vec(out[j], size) for j in alts]
                dist = [distance(pixels(a, size), pixels(out[j], size)) for j in alts]
                results.append([size, family, key, choices, ' '.join(f'{v:.4f}' for v in scores),
                                alts[int(np.argmax(scores))], ' '.join(f'{v:.4f}' for v in dist),
                                alts[int(np.argmin(dist))]])
    write('pairs', '边长 组 萧位 候选号 相关 相关首 双向均距像素 距离首', results)


if __name__ == '__main__':
    compare(*sys.argv[1:])
