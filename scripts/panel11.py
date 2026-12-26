"""Display the two measured margins on each scan without painting in missing strokes."""
from bridge11 import witnesses,getboxes,read,sys,Path,np
from PIL import ImageFilter
from build import A

def plot(imgs):
    rows=read('bridge11.tsv')
    keys=[k for k,s,*_ in read('review10.tsv')if s!='暂界']
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{len(keys)*216}" viewBox="0 0 640 {216*len(keys)}">',
           '<title>两图原值、平滑后的试界。蓝线避亮，橙线越亮，红点为所过亮点。</title>']
    parts.extend(f'<view id="{k}" viewBox="0 {j*216} 640 216"/>'for j,k in enumerate(keys))
    ims=[z for i,x in enumerate(imgs) for z in (x,x.filter(ImageFilter.GaussianBlur([1.15,.4][i])))]
    bb=getboxes()
    for q,k in enumerate(keys):
        start=len(parts)
        parts.append(f'<g transform="translate(0,{216*q})"><rect width="640" height="216" fill="#f8f6ed"/>')
        for ix,im in enumerate(ims):
            tag=('Y57','N25')[ix//2];state=['原图','平滑'][ix%2]
            two=[r for r in rows if r[0]==k and r[1]==tag and r[4]==state and r[5]=='32']
            x,t,w,b=bb[ix//2][k];h=b-t
            spans=[list(tuple(map(int,a.split(',')))for a in r[-1].split())for r in two]
            x=min(x,*[pairs[0][0] for pairs in spans]);w=max(w,*[pairs[-1][0]+1 for pairs in spans])
            lo=t-round(h*.42);hi=b+round(h*.42)
            scale=min(152/(w-x),172/(hi-lo))
            centre=80+160*ix
            parts.append(f'<g transform="translate({centre-(w-x)*scale/2:.2f} {3+(172-(hi-lo)*scale)/2:.2f}) scale({scale:.5f})">')
            ink=np.asarray(im.crop((x,lo,w,hi)))
            seg=[]
            for j,line in enumerate(ink):
                on=line>int(two[int(j+lo>=(t+b)/2)][8])
                for l,r in np.flatnonzero(np.diff(np.r_[False,on,False])).reshape(-1,2):
                    seg.append(f'M{l} {j+.5}h{r-l}')
            parts.append('<path stroke="#393531" d="'+''.join(seg)+'"/>')
            for row,pts in zip(two,spans):
                color='#b8591f'if int(row[9])else'#008598'
                points=' '.join(f'{l-x+.5},{r-lo+.5}' for l,r in pts)
                parts.append(f'<polyline fill="none" stroke="{color}" stroke-width="{1.8/scale:.3f}" points="{points}"/>')
                for p in row[10].split():
                    u,v=map(int,p.split(','))
                    parts.append(f'<circle cx="{u-x+.5}" cy="{v-lo+.5}" r="{2.45/scale:.3f}" fill="#ff5840"/>')
            label=tag+[' A',' B'][ix%2]+'    '+two[0][9]+' / '+two[1][9]
            parts.append(f'</g><text x="{centre}" y="191" font-size="13" text-anchor="middle" font-family="sans-serif" fill="#184d48">{label}</text>')
        parts.append(f'<text x="320" y="209" font-size="12" text-anchor="middle" font-family="sans-serif">{k}</text></g>')
        if k=='K13.14':
            one=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 216"><title>宁样分界</title>',parts[start].replace(f'translate(0,{216*q})','translate(0,0)'),*parts[start+1:],'</svg>']
            (A/'ning11.svg').write_text('\n'.join(one)+'\n',encoding='utf8',newline='\n')
    parts.append('</svg>')
    (A/'bridge11.svg').write_text('\n'.join(parts)+'\n',encoding='utf8',newline='\n')

if __name__=='__main__':plot(witnesses(*map(Path,sys.argv[1:])))
