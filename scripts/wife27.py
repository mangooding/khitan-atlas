"""同一部位在排本与两种拓影中的对应。与十二行十五起相较。"""
import sys
import numpy as np
from PIL import Image
from pypdf import PdfReader
from context27 import criteria, keys, codes, read, index, write
from align25 import scores, raster


def collate(y,n):
    i=index('K12.15')
    table=[]
    mid=['K07.03','K14.04','K08.10','K12.16']
    for name,eq in criteria():
        for j in range(1,len(keys)-3):
            if not (eq[i,j] and eq[i+2,j+2] and keys[j][:3]==keys[j+2][:3]):
                continue
            table.append([name,keys[j],keys[j-1],keys[j+1],codes[j+1],int(eq[i-1,j-1]),int(eq[i+1,j+1]),int(eq[i+3,j+3])])
            if keys[j+1] not in mid:
                mid.append(keys[j+1])
    write('wife','检形 首位 前位 中位 中号 前合 中合 后合',table)
    pairs=[]
    for ver,fn,offset,page,turn in [('Y57','third_frames',5,PdfReader(y).pages[8],True),
                                    ('N25','frames',13,PdfReader(n).pages[5],False)]:
        img=page.images[0].image.convert('L')
        if turn:
            img=img.transpose(Image.Transpose.ROTATE_90)
        boxes={r[0]:tuple(map(int,r[offset:offset+4])) for r in read(fn)}
        for label,start,end in [('全',0,16),('上',0,10),('下',6,16)]:
            arr=np.array([raster(img,(l,t+round((b-t)*start/16),r,t+round((b-t)*end/16))) for l,t,r,b in (boxes[k] for k in mid)])
            sims=scores(arr,arr)
            for x in range(len(mid)):
                for z in range(x+1,len(mid)):
                    pairs.append([ver,label,mid[x],mid[z],f'{sims[x,z]:.6f}'])
    write('wives','本 范围 甲 乙 分',pairs)
    ranks=[]
    for ver in ('Y57','N25'):
        for extent in ('全','上','下'):
            sim={frozenset([x,z]):float(v) for w,u,x,z,v in pairs if w==ver and u==extent}
            def mean(a,b,c,d):
                return (sim[frozenset([mid[a],mid[b]])]+sim[frozenset([mid[c],mid[d]])])/2
            vals=[mean(0,1,2,3),mean(0,2,1,3),mean(0,3,1,2)]
            ranks.append([ver,extent,*[f'{v:.6f}' for v in vals],['同称','同排','交叉'][int(np.argmax(vals))]])
    write('pairing','本 范围 同称 同排 交叉 首位',ranks)


if __name__=='__main__':
    collate(*sys.argv[1:])
