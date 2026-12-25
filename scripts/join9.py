"""Draw the proposed seam in plate coordinates. No underlying facsimile is distributed."""
from pathlib import Path
import sys
import numpy as np
from analysis8 import prepare,getboxes
from build import put
from routes9 import route

def trial(imgs,bb):
    windows={'K04.13':[(4125,4143),(625,633)],'K08.01':[(3144,3158),(104,112)]}
    rows=[]
    parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 134">',
           '<title>第四行阎刊、提案，第八行阎刊、提案。红虚线为工作界，蓝线为试界。末图未通。</title>',
           '<rect width="500" height="134" fill="#faf7ee"/>']
    for j,k in enumerate(windows):
        k2=['K04.14','K08.02'][j]
        for i,(im,boxes) in enumerate(zip(imgs,bb)):
            l,t,r,b=boxes[k]
            b2=boxes[k2]
            w=r-l
            f,g=windows[k][i]
            mask=np.asarray(im.crop((l,t,r,b2[-1])))
            for dy in (.12,.20,.30):
                cut=round(w*dy)
                for th in [120-i*16,105-i*16]:
                    pixels=mask[f-t:g+1-t,cut:w-cut]<=th
                    pa=route(pixels,(g-f)//2)
                    pts=[(x+cut,y+f-t+(g-f)//2)for y,x in pa]
                    ys=[y+t for x,y in pts]
                    rows.append([k,k2,['Y57','N25'][i],b,b2[1],f,g,w-2*cut,round(100-200*dy),th,
                                 min(ys,default='—'),max(ys,default='—'),' '.join(f'{x+l},{y+t}'for x,y in pts)])
                    if dy!=.12 or th!=105-i*16:continue
                    scale=1.9 if i else 1
                    parts.append(f'<g transform="translate({125*(2*j+i)+5} 7) scale({scale})">')
                    strokes=[]
                    for y,line in enumerate(mask>th):
                        edges=np.flatnonzero(np.diff(np.r_[False,line,False]))
                        strokes.extend(f'M{a} {y+.5}h{z-a}'for a,z in edges.reshape(-1,2))
                    parts.append('<path fill="none" stroke="#353430" d="'+''.join(strokes)+'"/>')
                    for h in sorted({b,b2[1]}):
                        parts.append(f'<path stroke="#be352c" stroke-width="{1.35/scale}" stroke-dasharray="3 2" d="M0 {h-t}h{w}"/>')
                    if pts:
                        parts.append('<polyline stroke="#0079bb" fill="none" stroke-width="'+str(2.1/scale)+'" points="'+' '.join(f'{x+.5},{y+.5}'for x,y in pts)+'"/>')
                    parts.append('</g>')
    parts.append('</svg>')
    (Path(__file__).resolve().parents[1]/'assets/join9.svg').write_text('\n'.join(parts)+'\n',encoding='utf8',newline='\n')
    put('join9.tsv','上位 下位 图本 旧底 旧顶 起 讫 像素宽 名义宽百分比 阈值 最低行数 最高行数 路径',rows)

if __name__=='__main__':
    trial(prepare(*map(Path,sys.argv[1:])),getboxes())
