"""Measure persistent ink across present cuts, without moving the coordinates."""
import sys
from PIL import Image,ImageDraw
from pypdf import PdfReader
from predict33 import table,read,DATA,ids,line,expand
import numpy as np

def audit(y,n):
    selected=[r[0]for r in read('review32')]
    zones={}
    summary=[]
    # Consider links in the central 60% of the shared width. Repeat at three tones.
    for tag,src,rect in [('阎',y,[list(map(int,x[5:9]))for x in read('third_frames')]),
                         ('提',n,[list(map(int,x[13:17]))for x in read('frames')])]:
        for i in range(len(ids)-1):
            if line[i]!=line[i+1]:continue
            x0,y0,x1,y1=rect[i]
            a0,b0,a1,b1=rect[i+1]
            l,r=max(x0,a0),min(x1,a1)
            if abs(b0-y1)>4:
                assert ids[i]=='K17.05'
                continue
            m=(y1+b0)//2
            pad=round((r-l)/5)
            # Require the centre column to stay bright on each of three rows.
            stripe=np.asarray(src.crop((l+pad,m-1,r-pad,m+2)))
            score=[int((stripe.min(axis=0)>=v).sum())for v in (96,128,160)]
            assert stripe.shape[1]>0
            zones[tag,i]=m,score
            summary.append([tag,ids[i],ids[i+1],m,b0-y1,stripe.shape[1],*score])
    table('cuts','本 上格 下格 界线 框隔 取宽 低限 中限 高限',summary)
    # Earlier editors' segments are used for a check, never as linguistic gold.
    starts={expand(r[0])[0] for r in read('reading32')}
    grouped=[]
    for tag in ['阎','提']:
        for v in [96,128,160]:
            for place in ['内','界']:
                data=[r for r in summary if r[0]==tag and (r[2]in starts)==(place=='界')]
                col=6+[96,128,160].index(v)
                scores=[r[col]/r[5]for r in data]
                grouped.append([tag,v,place,len(scores),sum(x==0 for x in scores),
                                f'{np.median(scores):.4f}',f'{np.mean(scores):.4f}'])
    table('segment','本 亮度 位置 数 零列 中位比 均比',grouped)
    out=Image.new('L',(4*256,7*266),225)
    desc=[]
    for j,k in enumerate(selected):
        i=ids.index(k)
        card=Image.new('L',(252,262),250)
        draw=ImageDraw.Draw(card)
        draw.text((9,2),k,fill=0,font_size=16)
        row=[k]
        for u,(tag,src,rect)in enumerate([('阎',y,read('third_frames')[i][5:9]),('提',n,read('frames')[i][13:17])]):
            x0,y0,x1,y1=map(int,rect)
            cx=4+u*124
            span=round((y1-y0)*.35)
            im=src.crop((x0,y0-span,x1,y1+span))
            im.thumbnail((111,214),Image.Resampling.LANCZOS)
            m=.5*(112-im.width)+cx
            top=21+(214-im.height)//2
            card.paste(im,(int(m),top))
            for e,num in [(i-1,span),(i,span+y1-y0)]:
                bound,score=zones.get((tag,e),(None,None))
                row.append('—' if score is None else '/'.join(map(str,score)))
                if score is not None:
                    point=round(top+(bound-y0+span)*im.height/(2*span+y1-y0))
                    draw.line((cx-1,point,cx+4,point),fill=0,width=2)
                    draw.line((cx+110,point,cx+114,point),fill=0,width=2)
            draw.text((cx+6,237),' / '.join('--' if x=='—' else x.split('/')[1] for x in row[-2:]),0,font_size=13)
        desc.append(row)
        out.paste(card,((j%4)*256,(j//4)*266))
    out.save(DATA.parent/'assets/cuts33.png')
    table('audit','字位 阎上 阎下 提上 提下',desc)
    print(len(summary),len(desc))
if __name__=='__main__':
    y,n=map(PdfReader,sys.argv[1:])
    audit(y.pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90),n.pages[5].images[0].image.convert('L'))
