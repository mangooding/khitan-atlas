"""Minimum number of pixels whose classification must change at a boundary.

Take 4-connected horizontal paths for the gap, 8-connected vertical paths
for the blocking strokes. A gap and its dual barrier are mutually exclusive.
Coordinates of a single witness are absolute, zero-based in the oriented
scan. These are counterfactual tests; neither scan nor frame is altered.
"""
from collections import deque
from pathlib import Path
import sys
from edge12 import np, ImageFilter, both, witnesses, read, put, getboxes
from width13 import across


def least(cost, diagonal=False):
    # Zero-one shortest path from the left edge to the right edge.
    h, w = cost.shape
    value = cost.astype(int).ravel().tolist()
    dist = [h*w+1]*(h*w)
    parent = [-1]*len(value)
    queue = deque()
    for k in range(0, len(value), w):
        dist[k] = value[k]
        (queue.append if value[k] else queue.appendleft)(k)
    seen = set()
    while queue:
        k = queue.popleft()
        if k in seen:
            continue
        seen.add(k)
        i, j = divmod(k, w)
        if j == w-1:
            pixels = []
            while k >= 0:
                if value[k]:
                    pixels.append(divmod(k, w))
                k = parent[k]
            return pixels[::-1]
        for di,dj in DIRS[:8 if diagonal else 4]:
            if not (0 <= i+di < h and 0 <= j+dj < w):
                continue
            v = k + di*w + dj
            d = dist[k] + value[v]
            if dist[v] > d:
                parent[v],dist[v] = k,d
                (queue.append if value[v] else queue.appendleft)(v)


DIRS = ((0,1),(1,0),(-1,0),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1))


def margin(dark):
    open0 = across(dark)
    cells = ([(i,j) for j,i in least(dark.T, True)]
             if open0 else least(~dark))
    assert cells
    tmp = dark.copy()
    for i,j in cells:
        tmp[i,j] = not open0
    assert across(tmp) != open0
    return (1 if open0 else -1)*len(cells), cells


def measure(images):
    out = []
    for n,(img,boxes) in enumerate(zip(images,getboxes())):
        for view,source in [('原图',img), ('平滑',img.filter(ImageFilter.GaussianBlur([1.15,.4][n])))]:
            grey = np.asarray(source)
            for key,src,edge,othername,flag,th,unit,width,_ in read('width13.tsv'):
                if src != ['Y57','N25'][n] or flag != view:
                    continue
                _,l,r,z,t,b,other = both(key,int(edge=='底'),boxes)
                h = round((b-t)*.32)
                lo,hi = z-h,z+h
                if other:
                    h2 = round(other[1]*.32)
                    lo,hi = max(lo,other[0]-h2),min(hi,other[0]+h2)
                inc = round((r-l)*.06)
                dark = grey[lo:hi+1,l+inc:r-inc] <= int(th)
                m,pixels = margin(dark)
                assert (m > 0) == (int(width) > 0)
                witness = ' '.join(f'{l+inc+j},{lo+i}' for i,j in pixels)
                out.append([key,src,edge,othername,flag,th,unit,width,m,witness])
    return out


if __name__=='__main__':
    put('cut14.tsv','字位 图本 边 邻位 灰度 阈值 格高 旧厚度 翻转数 改判点列xy',
        measure(witnesses(*map(Path,sys.argv[1:]))))
