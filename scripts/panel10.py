"""Trace the observed silhouette and paths in the common bands. Keep the original boxes."""
from analysis8 import getboxes,prepare
from build import read
import sys
from pathlib import Path
import numpy as np

def draw(imgs):
    tags=read('joint10.tsv')
    controls=read('local10.tsv')
    pieces=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 530 232">','<title>欠又两位及宁样。红虚线为原界，蓝线为两种局部阈值均可通过的试界。</title>','<rect width="530" height="232" fill="#faf8f0"/>']
    for j,(first,last)in enumerate([('K18.07','K18.08'),('K13.14','K13.14')]):
        for i,(img,boxes)in enumerate(zip(imgs,getboxes())):
            tag=['Y57','N25'][i]
            u,t,r,v=boxes[first]
            l,h,w,b=boxes[last]
            r=max(r,w);l=min(l,u)
            delta=(b-t)//(2 if first!=last else 1)
            t-=round(.38*delta)
            b+=round(.38*delta)
            scale=min(124/(r-l),192/(b-t))
            ix=(2*j+i)*132+66
            off=10+(192-(b-t)*scale)/2
            pieces.append(f'<g transform="translate({ix-(r-l)*scale/2:.3f} {off:.3f}) scale({scale:.4f})">')
            mask=np.asarray(img.crop((l,t,r,b)))
            strokes=[]
            for y,line in enumerate(mask>[120,104][i]):
                edges=np.flatnonzero(np.diff(np.r_[False,line,False]))
                strokes.extend(f'M{a} {y+.5}h{z-a}'for a,z in edges.reshape(-1,2))
            pieces.append('<path fill="none" stroke="#413c37" d="'+''.join(strokes)+'"/>')
            for k,edge in [(first,0),(first,1)]+([(last,1)]if first!=last else []):
                key=[k,tag,['顶','底'][edge]]
                rad='25'if not j else '32'
                rec=next(s for s in tags if s[:3]==key and s[4:6]==[rad,'88'])
                ctr=next(s for s in controls if s[:3]==key and s[4]==rad)
                pieces.append(f'<path stroke="#ba4225" stroke-dasharray="4 2" stroke-width="{1.5/scale}" d="M0 {int(rec[6])-t}h{r-l}"/>')
                if int(ctr[-1])<0:continue
                pts=[tuple(map(int,p.split(',')))for p in rec[-1].split()]
                pieces.append(f'<polyline fill="none" stroke="#0081b1" stroke-width="{2/scale}" points="'+' '.join(f'{x-l+.5},{y-t+.5}'for x,y in pts)+'"/>')
            pieces.append(f'</g><text text-anchor="middle" font-family="sans-serif" font-size="11" x="{ix}" y="222">{first[1:]}{"–08"if not j else ""}  {tag}</text>')
    pieces.append('</svg>')
    (Path(__file__).resolve().parents[1]/'assets/joint10.svg').write_text('\n'.join(pieces)+'\n',encoding='utf8',newline='\n')
if __name__=='__main__':
    draw(prepare(*map(Path,sys.argv[1:])))
