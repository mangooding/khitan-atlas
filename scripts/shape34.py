"""三十四校。留出整行比较川样，逐道移动提案疑框共界。

python scripts/shape34.py Y57.pdf N25.pdf
三带与右足的选择属于探索。两图同石，原编两组只用作形态对照。
"""
import csv
import sys
from collections import Counter

import numpy as np
from PIL import Image
from pypdf import PdfReader

from events17 import DATA, read


forks = read('forks33')
children = [r[0] for r in forks if r[1] == '子']
queries = [r[0] for r in forks if r[1] != '子' and int(r[5]) > 0]
others = [r[0] for r in forks if not int(r[5])]
keys = children + queries + others
assert len(set(keys)) == 19 and len(children) == 7 and len(others) == 8


def write(stem, cols, rows):
    fields = cols.split()
    assert all(len(row) == len(fields) for row in rows)
    with (DATA / (stem + '34.tsv')).open('w', encoding='utf8', newline='') as fp:
        out = csv.writer(fp, delimiter='\t', lineterminator='\n')
        out.writerow(fields)
        out.writerows(rows)


def sources(yan, proposal):
    for tag, f, page, coords, col in [('Y57', yan, 9, 'third_frames', 5),
                                      ('N25', proposal, 6, 'frames', 13)]:
        image = PdfReader(f).pages[page-1].images[0].image.convert('L')
        if tag == 'Y57':
            image = image.transpose(Image.Transpose.ROTATE_90)
        rect = {r[0]: tuple(map(int, r[col:col+4])) for r in read(coords)}
        yield tag, image, rect


def tile(image, box):
    im = image.crop(box).resize((24, 24), Image.Resampling.BILINEAR)
    return np.asarray(im, dtype=float)


def unit(a):
    a = a.reshape((len(a), -1))
    a = a - np.mean(a, axis=1, keepdims=True)
    return a / np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-9)


def choose(gain):
    return '子' if gain > 1e-8 else '对照' if gain < -1e-8 else '平'


def samples(tag):
    # Neither sample set includes any of the four queries, even on other lines.
    for i, k in enumerate(keys):
        role = '原注子' if k in children else '待考' if k in queries else '对照'
        sets = [[j for j, h in enumerate(keys) if h in group and h[:3] != k[:3]]
                for group in (children, others)]
        yield i, [tag, k, role], sets


def marks(tag, a):
    # Offset from zero on the original (right) or mirrored (left) grid.
    for side, b in [('右', a), ('左', a[:, :, ::-1])]:
        for start in (17, 18, 19):
            top = b[:, 2:9, start:start+4].mean(axis=(1, 2))
            bottom = b[:, 15:22, start:start+4].mean(axis=(1, 2))
            diff = bottom - top
            for i, row, sets in samples(tag):
                row.extend([side, start])
                row.extend(f'{v:.4f}' for v in (top[i], bottom[i], diff[i]))
                med = [np.median(diff[group]) for group in sets]
                for group, mid in zip(sets, med):
                    row.extend([len(group), f'{mid:.4f}'])
                gain = abs(diff[i] - med[1]) - abs(diff[i] - med[0])
                yield row + [f'{sum(med)/2:.4f}', choose(gain)]


def matches(tag, a):
    for zone, lo, hi in [('全', 2, 22), ('上', 2, 12), ('下', 12, 22)]:
        base = unit(a[:, lo:hi, 2:22])
        scores = [unit(a[:, lo+dy:hi+dy, 2+dx:22+dx]) @ base.T
                  for dy in range(-2, 3) for dx in range(-2, 3)]
        peak = np.max(scores, axis=0)
        for variant, mat in [('原', base @ base.T), ('移', (peak+peak.T)/2)]:
            for i, row, sets in samples(tag):
                row.extend([zone, variant])
                means = []
                for group in sets:
                    h = group[np.argmax(mat[i, group])]
                    means.append(np.mean(mat[i, group]))
                    row.extend([len(group), keys[h], f'{mat[i,h]:.5f}', f'{means[-1]:.5f}'])
                diff = means[0] - means[1]
                yield row + [f'{diff:.5f}', choose(diff)]


def edges(src):
    (_, y, ybox), (_, n, nbox) = src
    test = {r[0] for r in read('review33')}
    ids = [r[0] for r in read('khitan')]
    for u, v in zip(ids, ids[1:]):
        if u[:3] != v[:3] or not ({u, v} & test):
            continue
        assert ybox[u][3] == ybox[v][1]
        na, nb = nbox[u], nbox[v]
        mid = (na[3] + nb[1]) // 2
        for offset in ('原', *range(-3, 4)):
            up, down = (na[3], nb[1]) if offset == '原' else (mid+offset,)*2
            row = [u, v, na[3], nb[1], nb[1]-na[3], offset, up, down]
            boxes = {u: (*na[:3], up), v: (nb[0], down, *nb[2:])}
            scores = []
            for k, box in boxes.items():
                assert box[3] > box[1]
                a = np.array([tile(y, ybox[k]), tile(n, box)])
                for p, q in [(2, 22), (2, 12), (12, 22)]:
                    a1, a2 = unit(a[:, :, p:q])
                    scores.append(a1 @ a2)
            scores = np.array(scores)
            if offset == '原':
                base = scores
            delta = scores - base
            status = ('原' if offset == '原' else '两格左右皆升' if min(delta) > 1e-8
                      else '两格升' if min(delta[0], delta[3]) > 1e-8
                      else '一升一降' if delta[0]*delta[3] < -1e-8 else '其他')
            # Recheck both shifted neighbours when a seam touches a G037 position.
            retest = ['—'] * 4
            if set(boxes) & set(keys):
                a = np.array([tile(n, boxes.get(k, nbox[k])) for k in keys])
                for j, k in enumerate((u, v)):
                    if k in keys:
                        retest[2*j] = '、'.join(r[-1] for r in marks('N25', a)
                                              if r[1] == k and r[3] == '右')
                        retest[2*j+1] = '、'.join(r[-1] for r in matches('N25', a)
                                                if r[1] == k and r[3] == '全')
            yield row + [f'{v:.5f}' for v in (*scores, *delta)] + retest + [status]


def main(y, n):
    src = list(sources(y, n))
    bands, hold = [], []
    for tag, im, rect in src:
        tiles = np.array([tile(im, rect[k]) for k in keys])
        bands.extend(marks(tag, tiles))
        hold.extend(matches(tag, tiles))
    seams = list(edges(src))
    assert len(bands) == len(hold) == 228 and len(seams) == 336
    write('shape', '本 字位 分组 侧 起列 上均 下均 下减上 子例 子中值 对照例 对照中值 中点 近组', bands)
    write('hold', '本 字位 分组 区 平移 子例 子首 子最高 子均 对照例 对照首 对照最高 对照均 均差 近组', hold)
    write('seams', '上格 下格 提原底 提原顶 原隔 移 提试底 提试顶 上全 上左 上右 下全 下左 下右 '
          '上全差 上左差 上右差 下全差 下左差 下右差 上右足三带 上全格原移 下右足三带 下全格原移 变化', seams)
    for k in queries + ['K11.17', 'K12.07']:
        print(k, '右带与整格近子次数', sum(r[1] == k and r[3] == '右' and r[-1] == '子' for r in bands),
              sum(r[1] == k and r[3] == '全' and r[-1] == '子' for r in hold))
    print(Counter(r[-1] for r in seams))


if __name__ == '__main__':
    main(*sys.argv[1:])
