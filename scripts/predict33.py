"""Position prediction from unmasked neighbours across lines. No transitive merging."""
from pathlib import Path
import csv, sys
from collections import defaultdict, Counter
from pypdf import PdfReader
import numpy as np
from PIL import Image,ImageDraw
from joint24 import read, DATA
from align25 import expand

def table(name,head,rows):
    with (DATA/(name+'33.tsv')).open('w',encoding='utf8',newline='')as f:
        t=csv.writer(f,delimiter='\t',lineterminator='\n')
        t.writerow(head.split())
        t.writerows(rows)

db=read('khitan')
ids=[r[0]for r in db]
n=len(ids)
g=np.array([r[1]for r in db])
line=np.array([int(k[1:3])for k in ids])
def similarity(file):
    pic=PdfReader(file).pages[3].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    assert pic.size==(9930,7020)
    take=defaultdict(list)
    for _,item,*rect in read('a_grid'):
        for k in item.split():
            take[k].append(None if len(item.split())>1 else tuple(map(int,rect)))
    cells={}
    a=np.zeros((n,32*32))
    for i,k in enumerate(ids):
        if len(take[k])!=1 or not take[k][0] or k in {'K17.03','K17.05'}:continue
        q=pic.crop(take[k][0])
        cells[k]=q
        v,u=np.where(np.asarray(q)<155)
        m=q.crop((min(u),min(v),max(u)+1,max(v)+1))
        y=np.array(m.resize((32,32),Image.Resampling.BOX),float).ravel()
        y-=y.mean()
        a[i]=y/np.linalg.norm(y)
    assert len(cells)==492
    return a@a.T,cells

def predict(sim,cells):
    child=[i for i,r in enumerate(db) if r[1]=='G037' and r[2]=='子']
    forks=[]
    for i,r in enumerate(db):
        if r[1]!='G037':continue
        assert r[0] in cells
        valid=[j for j in child if line[j]!=line[i]]
        top=max(valid,key=lambda j:sim[i,j])
        near=[ids[j] for j in range(n) if line[i]!=line[j] and sim[i,j]>=.85]
        forks.append([r[0],r[2] or '—',len(valid),ids[top],f'{sim[i,top]:.4f}',
                      sum(sim[i,j]>=.85 for j in valid),' '.join(near) or '—'])
    table('forks','初编G037 原注 异行子例 最高例 相关 达标子例 爱85异行全部近形',forks)
    contrasts=[]
    for k,others in [('K12.10','K12.15 K13.08'),('K11.17','K12.21 K08.17 K12.07 K14.13'),
                     ('K12.14','K03.11 K08.08 K10.15'),('K15.16','K12.19 K08.13'),
                     ('K12.09','K08.19'),('K12.04','K08.14')]:
        for other in others.split():
            i=ids.index(k);j=ids.index(other)
            assert k in cells and other in cells
            contrasts.append([k,other,g[i],g[j],f'{sim[i,j]:.4f}'])
    table('contrasts','待查 对照 初号 对号 爱录相关',contrasts)
    rows=[];count=[];cases=[];pairs=[];maximal=[]
    focus={k for r in read('cases32')for k in expand(r[0])}
    assert len(focus)==44
    focus.update(expand('K12.04-09'))
    compare=[('K08.14','K12.04',6),('K08.09','K12.15',6),('K13.34','K14.12',3),
             ('K10.14','K12.13',2),('K08.16','K14.12',3),('K04.13','K08.01',5)]
    for k,h,width in compare:
        for j in range(width):
            x,y=ids.index(k)+j,ids.index(h)+j
            pairs.append([k,h,j+1,ids[x],g[x],ids[y],g[y],f'{sim[x,y]:.4f}'])
    table('compare','甲始 乙始 序 甲位 甲编 乙位 乙编 爱录相关',pairs)
    for meth in ('初编','爱80','爱85','爱90'):
        ok=(g[:,None]==g[None,:]) if meth=='初编' else sim>=int(meth[-2:])/100
        def state(i,j,base):
            if i<0 or j>=n or line[i]!=line[base[0]] or line[j]!=line[base[1]]:return '行端'
            if meth!='初编' and (ids[i] not in cells or ids[j] not in cells):return '异分'
            return '同' if ok[i,j] else '异'
        for i,j in zip(*np.where(ok & (line[:,None]<line[None,:]))):
            at=(i,j)
            prior=state(i-1,j-1,at)
            if prior=='同':continue
            w=1
            while state(i+w,j+w,at)=='同':w+=1
            if w>=3:maximal.append([meth,ids[i],ids[j],w,prior,state(i+w,j+w,at),ids[i+w-1],ids[j+w-1]])
        for width in (1,2,3,4,5,6):
            for left,right in [(2,0),(1,1),(0,2)]+([(3,0),(0,3),(4,0),(0,4)] if width==1 else []):
                # Entire cue plus gap must lie on one line. Withhold all of that line.
                ix=np.arange(left,n-width-right+1)
                same=ix[line[ix-left]==line[ix+width+right-1]]
                valid=np.array([x for x in same if all(ids[i] in cells for i in list(range(x-left,x))+list(range(x+width,x+width+right)))]if meth!='初编' else same)
                mask=(line[valid,None]!=line[valid][None,:])
                for h in list(range(-left,0))+list(range(width,width+right)):
                    mask &= ok[valid[:,None]+h,valid[None,:]+h]
                eligible=proposed=unique=hit=unanimous=mixed=0
                for z,x in enumerate(valid):
                    pred=valid[mask[z]]
                    def known(i):
                        return meth=='初编' or all(k in cells for k in ids[i:i+width])
                    assess=known(x) and all(known(y) for y in pred)
                    matches=[all(ok[x+j,y+j]for j in range(width)) for y in pred]
                    if assess:
                        eligible+=1
                        proposed+=bool(len(pred))
                        unique+=len(pred)==1
                        hit+=len(pred)==1 and matches[0]
                        unanimous+=bool(matches) and all(matches)
                        mixed+=any(matches) and not all(matches)
                    result=('无供例' if not len(pred) else '不计' if not assess else
                            '全合' if all(matches) else '部分合' if any(matches) else '不合')
                    record=[meth,width,left,right,ids[x],len(pred),
                            ' '.join(ids[y]for y in pred)or '—',
                            ' '.join('-'.join(g[y:y+width])for y in pred)or '—',
                            '-'.join(g[x:x+width]),result]
                    if width==1 and ids[x]in focus and meth in ('初编','爱85') and left+right==2:
                        cases.append(record)
                    if len(pred) or ids[x]in focus:
                        rows.append(record)
                count.append([meth,width,left,right,len(valid),eligible,proposed,unique,hit,unanimous,mixed])
    head='底本 遮长 上取 下取 目标 候选数 供例 候选号 实号 揭后'
    table('maximal','底本 甲起 乙起 连合数 上邻 下邻 甲末 乙末',maximal)
    table('predict',head,rows)
    table('test',head,cases)
    table('rate','底本 遮长 上取 下取 能查 能验 有例 独例 独例合 全合 部分合',count)
    print('counts',len(rows),len(cases),len(count),len(pairs))
    # Include the two-sided ineligible cases explicitly in the coverage table.
    coverage=[]
    for k in sorted(focus):
        i=ids.index(k)
        rec=[z for z in cases if z[4]==k]
        def val(m,l):
            r=next((v for v in rec if v[0]==m and v[2]==l),None)
            return '缺邻或异分' if r is None else r[9]+(' '+r[6] if r[5]else '')
        coverage.append([k,g[i],int(k in cells),*[val(m,l)for m in ('初编','爱85')for l in (2,1,0)]])
    table('coverage','字位 原编 爱独格 初上 初夹 初下 爱上 爱夹 爱下',coverage)
    out=Image.new('L',(620,6*104),244)
    for r,st in enumerate(['K08.14','K12.04','K12.10','K08.09','K12.15','K11.13']):
        for h in range(6):
            k=ids[ids.index(st)+h]; x=h*103; y=r*104
            ImageDraw.Draw(out).text((x+20,y),k,fill=0,font_size=15)
            if k in cells:
                block=cells[k].copy()
                block.thumbnail((98,82))
                out.paste(block,(x+(103-block.width)//2,y+19))
    out.save(DATA.parent/'assets/context33.png')

if __name__=='__main__':
    predict(*similarity(Path(sys.argv[1])))
