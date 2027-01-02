"""对比两种排本文字。python scripts/parallel34.py A06.pdf P1.pdf Y57.pdf N25.pdf"""
from pathlib import Path
from collections import Counter
import sys
import numpy as np
import pypdfium2 as pdf
from PIL import Image,ImageDraw
from shape34 import write,sources
from predict33 import similarity,db,ids,g,read,DATA
from orders30 import zhun
from align25 import expand

def images(path):
    rows=zhun(path)
    out={}
    pos=[]
    with pdf.PdfDocument(str(path)) as doc:
        for pn in range(28,34):
            pg=doc[pn-1]
            t=pg.get_textpage()
            left,_,_,height=pg.get_bbox()
            sc=6
            pic=pg.render(scale=sc).to_pil().convert('L')
            s=t.get_text_range(0,-1)
            for i,ch in enumerate(s):
                if not 0xe000 <= ord(ch)<0xf900: continue
                code=f'{ord(ch):04X}'
                if pn==28 and not pos and code!=rows[0][1]:continue
                pos.append(code)
                if code in out:continue
                assert t.get_text_range(i,1)==ch
                l,b,r,u=t.get_charbox(i)
                rect=tuple(round(x*sc)for x in (l-left,height-u,r-left,height-b))
                im=pic.crop(rect)
                if min(im.size)>1 and im.getextrema()[0]<155:out[code]=im
            t.close();pg.close()
    assert pos==[x for _,x in rows], (len(pos),len(rows))
    return rows,out

def vec(im,size):
    y,x=np.where(np.asarray(im)<155)
    crop=im.crop((min(x),min(y),max(x)+1,max(y)+1))
    a=np.asarray(crop.resize((size,size),Image.Resampling.BOX),float).ravel()
    a-=a.mean()
    return a/max(1e-10,np.linalg.norm(a))


def examine(a06,p1,y,n):
    rows,out=images(Path(p1))
    sim,cells=similarity(a06)
    codes=list(out)
    assert len(rows)==1394 and len(codes)==408
    loc=[r[0]for r in rows]
    word=np.array([codes.index(r[1])for r in rows])
    def atz(i):
        a,b=loc[i].split('.')
        return a[0]+a[1:].zfill(2)+'.'+b.zfill(2)
    bycode={t:[atz(j)for j,r in enumerate(rows)if r[1]==t]for t in codes}
    zrel=[]
    for i,(k,t)in enumerate(rows):
        if t in ('E7B1','E5E9','E5B0','E7DB','E3CF','E102','E0F0','E3D7','E5F9') or t=='E757' and rows[i+1][1]=='E431':
            zrel.append([atz(i),*[(rows[j][1]if 0<=j<len(rows)else '—')for j in range(i-2,i+3)]])
    write('zindex','準位 上二 上一 本 下一 下二',zrel)
    ranks=[];cues=[];full=[]
    for size in (16,24,32):
        a=np.array([vec(cells[k],size)if k in cells else np.zeros(size**2) for k in ids])
        b=np.array([vec(out[k],size)for k in codes])
        corr=a@b.T
        order=np.argsort(-corr,axis=1,kind='stable')
        for i,k in enumerate(ids):
            if k not in cells: continue
            x,y1,z=order[i,:3]
            ranks.append([size,k,codes[x],f'{corr[i,x]:.4f}',codes[y1],f'{corr[i,y1]:.4f}',codes[z],f'{corr[i,z]:.4f}',' '.join(bycode[codes[x]])])
        for span,*_ in read('cases33'):
            for wid,start in [(1,ids.index(k)) for k in expand(span)]+([(len(expand(span)),ids.index(span[:6]))]if len(expand(span))>1 else []):
                if not all(k in cells for k in ids[start:start+wid]): continue
                spanid=ids[start]+('–'+ids[start+wid-1][-2:]if wid>1 else '')
                for l,r in ((1,1),(2,0),(0,2)):
                    if start<l or start+wid+r>len(ids) or not all(k[:3]==ids[start][:3]and k in cells for k in ids[start-l:start+wid+r]):continue
                    sel=np.array([j for j in range(l,len(rows)-wid-r+1)if loc[j-l].split('.')[0]==loc[j+wid+r-1].split('.')[0]])
                    offsets=list(range(-l,0))+list(range(wid,wid+r))
                    v=np.array([corr[start+h,word[sel+h]]for h in offsets])
                    # Require both surviving neighbours. The masked forms enter only after ranking.
                    a1=v.min(axis=0)
                    pick=int(a1.argmax()); u=sel[pick]
                    test=[corr[start+h,word[u+h]]for h in range(wid)]
                    cues.append([size,spanid,l,r,atz(u),sum(a1>=a1[pick]),f'{a1[pick]:.4f}', ' '.join(codes[word[u+h]] for h in range(wid)),f'{min(test):.4f}',sum(a1>=.50),sum(a1>=.60)])
            seq=expand(span)
            if len(seq)==1: continue
            start=ids.index(seq[0]);wid=len(seq)
            if not all(k in cells for k in seq):continue
            runs=np.array([j for j in range(len(rows)-wid+1)if loc[j].split('.')[0]==loc[j+wid-1].split('.')[0]])
            scores=np.array([corr[start+h,word[runs+h]] for h in range(wid)])
            j=int(scores.min(axis=0).argmax())
            full.append([size,span,atz(runs[j]),' '.join(rows[runs[j]+h][1]for h in range(wid)), ' '.join(f'{v:.4f}'for v in scores[:,j]),f'{min(scores[:,j]):.4f}'])
    write('ranks','边长 萧位 首号 相关 次号 次值 三号 三值 首号準位',ranks)
    write('gaps','边长 试位 上取 下取 準位 同分 邻较低值 试号 揭后最低值 两邻达五成 两邻达六成',cues)
    write('runs','边长 萧段 準起 準串 相关 最低值',full)
    # Show whole cells, same evidence side by side, no resegmentation.
    src=list(sources(y,n))
    cards=['K12.20','K12.21','K14.20','K14.21','K14.22','K13.34','K13.35','K14.12','K14.13','K14.25','K15.06','K15.16','K15.17','K15.18','K13.36']
    sheet=Image.new('L',(5*202,3*114),246)
    for i,k in enumerate(cards):
        left,top=(i%5)*202,(i//5)*114
        ImageDraw.Draw(sheet).text((left+8,top+3),k,fill=0,font_size=16)
        for j,tile in enumerate([cells[k]]+[im.crop(rect[k])for tag,im,rect in src]):
            sheet.paste(tile.resize((63,77)),(left+3+j*65,top+26))
    sheet.save(DATA.parent/'assets/kin34.png')
    def panel(sets,dest):
        p=Image.new('L',(650,len(sets)*115),245)
        for r,row in enumerate(sets):
            for j,k in enumerate(row):
                im=cells[k]if k in cells else out[rows[next(h for h in range(len(rows)) if atz(h)==k)][1]]
                x,y=j*108,r*115
                ImageDraw.Draw(p).text((x+14,y+4),k,fill=0,font_size=16)
                tile=im.copy();tile.thumbnail((94,84))
                p.paste(tile,(x+(108-tile.width)//2,y+26+(84-tile.height)//2))
        p.save(DATA.parent/'assets'/dest)
    make=lambda k,n:[k[:4]+str(int(k[4:])+j).zfill(2)for j in range(n)]
    panel([make('K14.19',4)+make('K14.12',2),make('K15.15',4)+make('K13.34',2),
           make('Z21.29',4)+make('Z04.10',2),make('Z03.28',2)+make('Z07.43',2)+make('Z05.03',2)],'joins34.png')
    print(len(zrel),len(ranks),len(cues),len(full))

if __name__=='__main__':
    examine(*sys.argv[1:])
