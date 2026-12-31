"""四格窗三道内界与两段互遮。位置、遮法接续 shape22.py 和 mask22.py。

从仓库根目录运行 python scripts/halves33.py Y57.pdf N25.pdf。
K04.02 仅按中界选来对照。切线固定用于所有组，不能据之复原原刻词界。
"""
import csv
import sys

import numpy as np
from PIL import Image
from pypdf import PdfReader

from events17 import DATA, read
from shape22 import norms


PAIRS = [
    ('待考', 'K08.15', 'K12.05'),
    ('大妻', 'K08.09', 'K12.15'),
    ('异文对照', 'K08.15', 'K04.02'),
    ('异文对照', 'K12.05', 'K04.02'),
]
CUTS = (32, 38, 39, 40, 41)


def windows(path, page, table, first, rotate):
    raw = PdfReader(path).pages[page - 1].images[0].image.convert('L')
    if rotate:
        raw = raw.transpose(Image.Transpose.ROTATE_90)
    boxes = {r[0]: tuple(map(int, r[first:first + 4])) for r in read(table)}
    keys = [r[0] for r in read('khitan')]
    starts, heights, strips = [], [], []
    for i in range(len(keys) - 3):
        if keys[i][:3] != keys[i+3][:3]:
            continue
        group = [boxes[k] for k in keys[i:i+4]]
        outer = (min(r[0] for r in group), group[0][1], max(r[2] for r in group), group[-1][3])
        starts.append(keys[i])
        heights.append([r[3] - r[1] for r in group])
        strips.append(np.asarray(raw.crop(outer).resize((16, 64), Image.Resampling.BILINEAR)))
    assert len(starts) == 447 and np.min(heights) > 0
    return starts, np.array(heights), np.array(strips, dtype=float)


def measure(version, starts, heights, pixels, hrows, srows):
    # 一、二、三道内界的高度占比。仅算框高，保留同差同名次。
    ratios = 100 * np.cumsum(heights, axis=1)[:, :3] / heights.sum(axis=1)[:, None]
    pairs = [(kind, starts.index(a), starts.index(b))
             for kind, x, y in PAIRS for a, b in ((x, y), (y, x))]
    pools = []
    for kind, i, j in pairs:
        valid = np.array([k[:3] != starts[i][:3] for k in starts])
        assert valid[j]
        pools.append(valid)
        diffs = abs(ratios - ratios[i])
        errors = np.column_stack((diffs, diffs.sum(axis=1)))
        ranks = 1 + (errors[valid] < errors[j] - 1e-8).sum(axis=0)
        hrows.append([version, kind, starts[i], starts[j], valid.sum(),
                      *heights[i], *heights[j],
                      *(f'{p:.5f}' for p in (*ratios[i], *ratios[j])),
                      *ranks])
    # 只用未遮位置选择偏移。一个候选一套偏移，再按该偏移复核遮去的笔画。
    centre = pixels[[i for _, i, _ in pairs], 3:61, 2:14]
    for cut in CUTS:
        for label, hide in [('上', np.arange(3, 61) < cut), ('下', np.arange(3, 61) >= cut)]:
            train, test = norms(centre[:, ~hide]), norms(centre[:, hide])
            best = np.full((len(pairs), len(starts)), -2.)
            score, shift = np.empty_like(best), np.empty_like(best, dtype=int)
            for y in range(7):
                for x in range(5):
                    tile = pixels[:, y:y+58, x:x+12]
                    fit = train @ norms(tile[:, ~hide]).T
                    take = fit > best
                    score[take] = (test @ norms(tile[:, hide]).T)[take]
                    shift[take] = y*5 + x
                    best[take] = fit[take]
            for n, (kind, i, j) in enumerate(pairs):
                y, x = divmod(shift[n, j], 5)
                row = [version, kind, starts[i], starts[j], cut, label, pools[n].sum(), y-3, x-2]
                for matrix in (best, score):
                    s = np.where(pools[n], matrix[n], -np.inf)
                    row.extend([1 + (s > s[j]).sum(), f'{s[j]:.4f}', starts[s.argmax()]])
                srows.append(row)


def save(name, labels, rows):
    with (DATA / (name + '33.tsv')).open('w', encoding='utf8', newline='') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(labels.split())
        out.writerows(rows)


if __name__ == '__main__':
    y57, n25 = sys.argv[1:]
    hrows, srows = [], []
    measure('Y57', *windows(y57, 9, 'third_frames', 5, True), hrows, srows)
    measure('N25', *windows(n25, 6, 'frames', 13, False), hrows, srows)
    assert len(hrows) == 16 and len(srows) == 160
    save('heights', '本 组 本起 比起 候选 甲一 甲二 甲三 甲四 乙一 乙二 乙三 乙四 甲界一百分 甲界二百分 甲界三百分 乙界一百分 乙界二百分 乙界三百分 一界次 二界次 三界次 三差和次', hrows)
    save('halves', '本 组 本起 比起 切线 遮段 候选 纵移 横移 余段名次 余段相关 余段首选 遮段名次 遮段相关 遮段首选', srows)
    print(len(hrows), len(srows))
    for v in ('Y57', 'N25'):
        print(v, [r[-4:] for r in hrows if r[:2] == [v, '待考']])
        for cut in CUTS:
            print(cut, [int(r[12]) for r in srows if r[:2] == [v, '待考'] and r[4] == cut])
