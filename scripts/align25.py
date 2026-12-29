"""以本志两种影印本复查连字。调用方式见 data/twentyfifth.md。"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from pypdf import PdfReader
from joint24 import DATA, read, raster, scores


def write(name, head, records):
    with (DATA / (name + '25.tsv')).open('w', encoding='utf8', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(head.split())
        writer.writerows(records)


keys = [r[0] for r in read('khitan')]
codes = [r[1] for r in read('khitan')]
lines = np.array([k[:3] for k in keys])


def index(s):
    return keys.index(s)


def expand(s):
    i = index(s[:6])
    return keys[i:i + 1 + (int(s[-2:]) - int(s[4:6]) if '-' in s else 0)]


def levels(boxes):
    # Move the inner edge by up to 1/4 of the shorter glyph. The anchors
    # (index 2) retain the published top and bottom, including any small gap.
    top = np.zeros((len(keys), 5), dtype=int)
    bottom = top.copy()
    for i, (_, t, _, b) in enumerate(boxes):
        top[i] = t
        bottom[i] = b
        if i and lines[i-1] == lines[i]:
            _, u, _, v = boxes[i-1]
            shifts = np.rint(np.arange(-2, 3) * min(b-t, v-u) / 8).astype(int)
            top[i] += shifts
            bottom[i-1] += shifts
    return top, bottom


def register(im, boxes, queries):
    top, bottom = levels(boxes)
    def tile(i, a, b):
        l, _, r, _ = boxes[i]
        return raster(im, (l, top[i, a], r, bottom[i, b]))
    fixed = np.array([tile(i, 2, 2) for i in queries])
    candidates = np.array([tile(j, a, b) for j in range(len(keys)) for a in range(5) for b in range(5)])
    return dict(zip(queries, scores(fixed, candidates).reshape(len(queries), -1, 5, 5)))


def match(mat, k, n):
    # Keep both outside edges fixed. One decision per internal boundary,
    # shared by the two glyphs. Neither reference nor query can span lines.
    i = index(k)
    selected = np.flatnonzero((lines[:len(keys)-n+1] == lines[n-1:]) &
                               (lines[:len(keys)-n+1] != lines[i]))
    cur = mat[i][selected, 2]
    parent = []
    for j in range(1, n):
        step = cur[:, :, None] + mat[i+j][selected+j]
        parent.append(np.argmax(step, axis=1))
        cur = np.max(step, axis=1)
    by_row = np.arange(len(selected))
    path = [np.full(len(selected), 2)]
    for p in reversed(parent):
        path.append(p[by_row, path[-1]])
    path = list(reversed(path + [np.full(len(selected), 2)]))
    parts = [mat[i+j][selected+j, path[j], path[j+1]] for j in range(n)]
    best = cur[:, 2] / n
    raw = np.mean([mat[i+j][selected+j, 2, 2] for j in range(n)], axis=0)
    assert np.all(best >= raw-1e-8)
    return selected, raw, best, path, parts


def run(images):
    pairs = [
        ('K08.15','K12.05',4), ('K08.16','K12.06',3), ('K08.17','K12.07',2),
        ('K08.14','K12.04',5), ('K08.15','K12.05',5),
        ('K12.07','K14.13',2), ('K08.17','K14.13',2),
        ('K12.06','K14.12',3), ('K12.06','K13.34',3),
        ('K13.34','K14.12',2), ('K13.34','K14.12',3),
        ('K12.28','K13.24',4), ('K12.30','K15.29',2),
        ('K13.26','K15.29',2), ('K08.15','K12.28',4),
        ('K12.05','K13.24',4), ('K12.07','K13.26',2),
        ('K12.07','K15.29',2), ('K08.17','K15.29',2),
        ('K08.09','K12.15',6), ('K06.14','K08.19',8),
        ('K04.13','K08.01',5), ('K04.12','K08.01',5),
        ('K12.12','K10.13',2), ('K12.13','K10.14',2),
        ('K12.10','K09.13',3), ('K12.11','K09.14',2),
        ('K11.11','K16.15',3), ('K05.06','K10.29',2),
        ('K11.23','K17.10',3), ('K11.28','K17.13',2),
        ('K10.15','K11.01',3), ('K09.24','K15.01',5),
        ('K12.10','K11.14',2), ('K12.13','K11.08',2),
        ('K12.10','K11.14',3), ('K12.12','K11.07',3),
        ('K12.09','K11.13',3), ('K12.13','K11.08',3),
        ('K12.11','K11.15',2), ('K12.05','K03.12',3),
        ('K11.16','K06.16',3), ('K06.14','K08.19',3),
        ('K09.21','K15.25',3), ('K12.06','K08.16',2),
        ('K08.15','K12.05',3), ('K08.15','K12.05',2),
        ('K12.14','K03.11',1), ('K12.14','K03.11',2),
        ('K12.14','K03.11',3), ('K12.14','K03.11',4),
        ('K12.15','K03.12',3), ('K12.13','K03.10',2),
        ('K12.13','K03.10',5), ('K12.14','K08.08',4),
        ('K12.14','K03.25',4), ('K12.14','K10.23',2),
        ('K12.10','K11.14',1), ('K12.11','K11.15',1),
        ('K12.13','K11.08',1), ('K12.14','K11.09',1),
        ('K08.18','K12.08',1), ('K12.07','K08.17',1),
        ('K12.13','K08.07',2), ('K12.13','K11.04',2)]
    assert all(a[:3]!=b[:3] for a,b,n in pairs)
    focus = list(dict.fromkeys(k for r in read('cases24') for k in expand(r[0])))
    review = [r[0] for r in read('review24')]
    wanted = {}
    for k in dict.fromkeys(focus+review):
        i = index(k)
        wanted[k] = [(k, 1, '独')]
        if i and lines[i] == lines[i-1]:
            wanted[k].append((keys[i-1],2,'连上'))
        if i+1<len(keys) and lines[i] == lines[i+1]:
            wanted[k].append((k,2,'连下'))
        if len(wanted[k])==3:
            wanted[k].append((keys[i-1],3,'上下'))
    tasks = {(k,n) for choices in wanted.values() for k,n,_ in choices}
    tasks.update((k,n) for a,b,n in pairs for k in [a,b])
    control = []
    fixed = []
    checks = []
    frames = []
    tasks.update((k,n) for n in [2,3,4] for i,k in enumerate(keys[:1-n])
                 if lines[i] == lines[i+n-1])
    for ver, file, j, img in images:
        rect = {r[0]: list(map(int, r[j:j+4])) for r in read(file)}
        boxes = [rect[k] for k in keys]
        queries = sorted({index(k)+m for k,n in tasks for m in range(n)})
        assert all(lines[index(k)] == lines[index(k)+n-1] for k,n in tasks)
        mat = register(img, boxes, queries)
        tables = {t:match(mat,*t) for t in tasks}
        for a,b in [('K08.15','K12.05'),('K03.11','K12.14'),('K12.05','K13.24'),
                    ('K12.05','K12.28'),('K12.28','K13.24'),('K06.14','K08.19'),
                    ('K12.10','K11.14'),('K12.13','K11.08'),('K09.24','K15.01')]:
            n = 2 if a in ['K12.10','K12.13'] else 4
            # Fixed cuts only. Query and candidates keep identical masks.
            for k,z in [(a,b),(b,a)]:
                for omit in [-1]+list(range(n)):
                    starts = [i for i in range(len(keys)-n+1)
                              if lines[i]==lines[i+n-1] and
                              (lines[i]!=k[:3] or (k[:3]==z[:3] and abs(i-index(k))>=n))]
                    sub = np.mean([mat[index(k)+u][np.array(starts)+u,2,2]
                                   for u in range(n) if u!=omit],axis=0)
                    u = starts.index(index(z))
                    fixed.append([ver,k,z,n,omit+1,len(starts),1+sum(sub>sub[u]),
                                  keys[starts[sub.argmax()]],f'{sub[u]:.6f}'])
        for k,n in sorted(tasks):
            if n not in [2,3,4]:
                continue
            sel, raw, best, path, parts = tables[k,n]
            r = best.argmax()
            z = keys[sel[r]]
            reverse = tables[z,n]
            back = list(reverse[0]).index(index(k))
            same = sum(codes[index(k)+u] == codes[sel[r]+u] for u in range(n))
            control.append([ver,k,n,z,1+sum(reverse[2]>reverse[2][back]),same,
                            keys[sel[raw.argmax()]], f'{best[r]:.6f}',
                            ' '.join(str(x[r]-2) for x in path[1:-1])])
        for a,b,n in pairs:
            for k,z in [(a,b),(b,a)]:
                sel, raw, best, path, parts = tables[k,n]
                u = list(sel).index(index(z))
                checks.append([ver,k,z,n,len(sel),1+sum(raw>raw[u]),1+sum(best>best[u]),
                               keys[sel[best.argmax()]],f'{best[u]:.6f}',
                               ' '.join(str(x[u]-2) for x in path[1:-1]),
                               ' '.join(f'{x[u]:.4f}' for x in parts)])
        for target, choices in wanted.items():
            for start,n,slot in choices:
                sel, raw, best, path, parts = tables[start,n]
                winning = best.argmax()
                off = index(target)-index(start)
                pos = sel[winning]+off
                frames.append([target,ver,slot,start,keys[sel[winning]],keys[pos],codes[pos],
                               f'{best[winning]:.6f}',f'{parts[off][winning]:.6f}',
                               keys[sel[raw.argmax()]+off],int(target in focus),int(target in review)])
    write('mask','本 查询 参照 长度 遮第几格或0 候选 名次 首选 参照均值',fixed)
    write('blind','本 查询 长度 首选 回查名次 同号格数 固定首选 最佳均值 内界步数',control)
    write('align','本 查询 参照 长度 候选 固定名次 调整名次 首选 参照均值 内界步数 逐格相关',checks)
    write('edges','字位 本 取法 查询起 首选起 对位 对位号 段均值 此格相关 原界对位 待释 存疑',frames)


if __name__ == '__main__':
    y,n=sys.argv[1:]
    run([('Y57','third_frames',5,PdfReader(y).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)),
         ('N25','frames',13,PdfReader(n).pages[5].images[0].image.convert('L'))])
