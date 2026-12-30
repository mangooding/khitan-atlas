"""Within-stone number controls. Report every score, including failed controls."""
import sys
import numpy as np
from PIL import Image,ImageDraw
from pypdf import PdfReader
from cores30 import table,read,DATA

def controls(y,n):
    keys=[r[0] for r in read('khitan')]
    groups={'四':'K05.06 K07.23 K10.29','二':'K10.06 K11.24 K17.11',
            '弟样':'K02.09 K05.27 K09.14','家女末':'K09.26 K15.03',
            '女儿首候选':'K13.34 K14.12','三':'K04.21 K07.18 K09.01 K09.04 K10.08 K10.27 K16.21'}
    compare={'K12.09':['四','三'],'K09.18':['四','三'],'K12.11':['二','弟样','三'],'K12.10':['家女末','女儿首候选'],'K12.12':['二','弟样','三']}
    for tag in ('二','弟样','四','三'):
        for k in groups[tag].split():
            compare[k]=['二','弟样','四','三']
    out=Image.new('L',(5*106,6*120),255)
    report=[]
    for f,(edition,img,boxes,at) in enumerate([('Y57',y,read('third_frames'),5),('N25',n,read('frames'),13)]):
        def get(k):
            return img.crop(tuple(map(int,boxes[keys.index(k)][at:at+4])))
        for j,k in enumerate(('K12.09 '+groups['四']+' K09.18 K12.11 '+groups['二']+' K09.14 K12.10 K12.11 K12.12 K14.12 K14.13').split()):
            patch=get(k)
            x=(j%5)*106
            top=(j//5*2+f)*120
            ImageDraw.Draw(out).text((x+3,top),k+' '+edition,fill=0)
            out.paste(patch.resize((100,round(100*patch.height/patch.width)),Image.Resampling.BILINEAR),(x+2,top+14))
        for method in ('定宽','方格'):
            def vec(k):
                g=get(k)
                h=32 if method=='方格' else round(g.height*32/g.width)
                bg=Image.new('L',(32,32),int(np.median(np.asarray(g))))
                bg.paste(g.resize((32,h),Image.Resampling.BILINEAR),(0,(32-h)//2))
                a=np.asarray(bg,dtype=float)
                a=a-a.mean()
                return a/max(float(np.linalg.norm(a)),1e-8)
            for k,targets in compare.items():
                for label in targets:
                    v=vec(k)
                    ref=[r for r in groups[label].split() if r!=k]
                    scores=[float((v*vec(r)).sum()) for r in ref]
                    report.append([edition,method,k,label,' '.join(ref),' '.join(f'{x:.4f}'for x in scores),
                                  f'{np.mean(scores):.4f}',f'{max(scores):.4f}',get(k).height,get(k).width])
    out.save(DATA.parent/'assets'/'numbers30.png')
    table('shape','本 伸缩 目标 比组 各位 逐格相关 平均 最高 高 宽',report)
    print(len(report),[(r[0],r[1],r[3],r[6])for r in report if r[2]=='K12.12'])
    print(sorted(set((r[0],r[2],r[8])for r in report if r[3]=='二')))

if __name__=='__main__':
    y,n=map(PdfReader,sys.argv[1:])
    controls(y.pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90),
             n.pages[5].images[0].image.convert('L'))
