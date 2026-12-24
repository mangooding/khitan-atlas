"""Fourth collation. No full copyrighted transcripts, PDF scans or fonts are bundled."""
import argparse
import json
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image
from build import A, put, read
from revisit import index, grouping, patch, simmatrix
from third import matrix, ids, verify

frames=read('third_frames.tsv')
disputed={r[0]:r[1] for r in frames if r[1] and r[1]!='可分'}

def ytile(sheet,i):
    x,y=i%32*96+48,i//32*96+48
    a,b,c,d=map(int,frames[i][5:9])
    scale=min(1,92/max(c-a,d-b))
    w,h=round(.44*(c-a)*scale),round(.44*(d-b)*scale)
    p=sheet.crop((x-w,y-h,x+w,y+h))
    return 1-np.asarray(p.resize((16,16),Image.Resampling.BOX),dtype=float)/255


def scans():
    first=Image.open(A/'revised.png').convert('L')
    third=Image.open(A/'third.png').convert('L')
    result=[]
    for name,fun in [('Y2',lambda i:patch(first,0,i)),('Y3',lambda i:ytile(third,i)),('N2',lambda i:patch(first,1,i))]:
        result.append((name,simmatrix(np.stack([fun(i) for i in range(501)]))))
    return result


def ranks(mats):
    # Windows run in inscription order, without wrapping back to the beginning.
    tests=[('平行全段','K04.07','K07.25','11111111111'),('平行留空','K04.07','K07.25','11100111111'),
           ('前三','K04.07','K07.25','111'),('中二','K04.10','K07.28','11'),
           ('后六','K04.12','K07.30','111111'),('八位','K06.14','K08.19','11111111'),
           ('后七','K06.15','K08.20','1111111'),('双形甲','K06.15','K16.01','11'),
           ('双形乙','K08.20','K16.01','11'),('排行第四','K13.28','K14.30','1'),
           ('北后近形','K06.07','K07.10','1'),('方位前','K05.21','K06.05','1'),
           ('两处排行','K07.01','K14.02','111111'),('妻称','K07.03','K14.04','11'),
           ('两处之末','K06.21','K08.26','1'),('子女双尾','K12.30','K15.29','11'),
           ('子女四形','K12.28','K13.24','1111'),('吴里对照','K11.12','K05.25','1')]
    result=[]
    for title,x,y,mask in tests:
        n=len(mask)
        for a,b in [(x,y),(y,x)]:
            i,j=index[a],index[b]
            js=np.array([k for k in range(502-n) if abs(k-i)>=n])
            row=[title,a,b,mask,len(js)]
            for _,m in mats:
                off=np.array([z for z,c in enumerate(mask) if c=='1'])
                target=m[i+off,j+off].mean()
                values=m[i+off,js[:,None]+off].mean(1)
                row.extend([f'{target:.4f}',1+int((values>target+1e-10).sum()),ids[js[values.argmax()]]])
            result.append(row)
    put('blind4.tsv','项目 甲 乙 取位 窗口数 阎二均值 阎二序 阎二最先 阎三均值 阎三序 阎三最先 提案均值 提案序 提案最先',result)
    return result

def strips(y,n,persist=True):
    from pypdf import PdfReader
    for pdf,k in [(y,'Y57'),(n,'N25')]:
        verify(pdf,next(r[-1] for r in read('sources.tsv') if r[0]==k))
    a=PdfReader(y).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    b=PdfReader(n).pages[5].images[0].image.convert('L')
    return samples(a,b,persist)


def samples(a,b,persist=True):
    from PIL import ImageFilter, ImageOps
    im=Image.new('1',(12*128,12*192),1)
    bounds=[]
    rows2=read('frames.tsv')
    for j,k in enumerate(disputed):
        i=index[k]
        marks=[]
        for h,(src,box) in enumerate([(a,frames[i][5:9]),(b,rows2[i][13:17])]):
            x,y,r,t=map(int,box)
            delta=round((r-x)*.37)
            u=ImageOps.invert(src.crop((x,y-delta,r,t+delta)))
            u=u.filter(ImageFilter.GaussianBlur([1.15,.4][h]))
            ratio=min(119/u.width,184/u.height)
            w,ht=round(u.width*ratio),round(u.height*ratio)
            u=u.resize((w,ht),Image.Resampling.LANCZOS).point(lambda x:255 if x>[148,129][h] else 0,mode='1')
            pos=j*2+h
            off=(192-ht)//2
            im.paste(u,(pos%12*128+(128-w)//2,pos//12*192+off))
            marks.extend([off+round(delta*ratio),off+round((t-y+delta)*ratio)])
        bounds.append([k,*marks])
    if persist:
        im.save(A/'strips.png',optimize=True)
        put('marks4.tsv','字位 阎顶 阎底 提案顶 提案底',bounds)
    return im,bounds

def masks(mats):
    out=[]
    a,b=index['K04.07'],index['K07.25']
    for name,m in mats+[('A06',matrix())]:
        row=np.array([m[a+j,b+j] for j in range(11)])
        assert (row>=0).all()
        avgs=(row[:-1]+row[1:])/2
        for i,val in enumerate(avgs):
            out.append([name,i+1,ids[a+i],ids[b+i],f'{val:.5f}',1+int((avgs<val-1e-10).sum())])
    put('masks4.tsv','图源 首序 甲起 乙起 两位均值 从低到高',out)


def zhun_lines(path):
    # Count only the typeset edition's Private Use Area positions on pp. 244–249.
    # No font, original text stream, or code-to-glyph mapping is distributed.
    import pypdfium2 as pdf
    import re
    verify(path,next(r[-1] for r in read('sources4.tsv') if r[0]=='P1'))
    lines={}
    with pdf.PdfDocument(str(path)) as doc:
        no=0
        for i in range(27,33):
            page=doc[i]
            text=page.get_textpage().get_text_range()
            for row in text.splitlines():
                cs=re.findall('[\ue000-\uf8ff]',row)
                if not cs:
                    continue
                match=re.match(r'\s*(\d+)\.',row)
                if match:
                    no+=1
                    assert no==int(match[1])
                    lines[no]=''
                if no:
                    lines[no]+=''.join(cs)
    assert len(lines)==36 and sum(map(len,lines.values()))==1394
    assert len(set(''.join(lines.values())))==408
    return lines


def zhun(path):
    import re
    lines=zhun_lines(path)
    out=[]
    keys=[('男女','男众后接孩子','E518 E846 E44D E0E4'),('男女','女众后接孩子','E5E9 E6FC E44D E0E4'),
          ('男女','佗样丙样','E44D E0E4'),('男女','佗样','E44D'),('男女','丙样','E0E4'),
          ('男女','谷样儿样','E5E9 E7B1'),('男女','谷样仁样','E5E9 E42A'),
          ('排行','伴样之样','E7C9 E600'),('排行','伴样札样','E7C9 E712'),
          ('排行','卒样之样','E559 E600'),('排行','卒样札样','E559 E712'),
          ('排行','半样之样','E612 E600'),('排行','半样札样','E612 E712'),
          ('婚嫁','左十井样','E0D3 E58A E136'),('平行','天样','E075'),('平行','百样','E0E6'),
          ('平行','天隔一位接百','E075 * E0E6'),('平行','百后末二','E073 E85C'),
          ('异读','官形','E0C2'),('异读','尺样','E658'),('异读','中音两形','E040 E658'),('异读','茶样','E098')]
    for tag,gloss,codes in keys:
        pattern=''.join(chr(int(c,16)) if c!='*' else '.' for c in codes.split())
        loc=[f'Z{no:02}.{i+1:02}' for no,s in lines.items() for i in range(len(s)) if re.match(pattern,s[i:])]
        out.append([tag,gloss,codes,len(loc),' '.join(loc)])
    put('zhun4.tsv','主题 比形 私用内码 次数 排本起位',out)


def proposals():
    # Alternative cut coordinates for two images; no silent substitution in scans().
    out=[]
    for a,yy,nn in [('K04.10',3928,518),('K07.10',3888,501),('K13.07',3526,313)]:
        i=index[a]
        for name,boxes,cut in [('Y57',[x[5:9] for x in frames],yy),
                              ('N25',[x[13:17] for x in read('frames.tsv')],nn)]:
            top,bot=boxes[i:i+2]
            assert int(top[1])<cut<int(bot[3])
            out.append([name,a,ids[i+1],top[3],bot[1],cut])
    put('cuts4.tsv','图源 上位 下位 上格旧底 下格旧顶 共用试线',out)


def publish():
    keys='witness4 sources4 review4 marks4 cuts4 reading4 cases4 masks4 zhun4 blind4'.split()
    data={k:read(k+'.tsv') for k in keys}
    assert [r[0] for r in data['review4']]==list(disputed)
    assert [i for r in data['reading4'] for i in grouping(r[0])]==list(range(501))
    (A/'fourth.js').write_text('const fourth='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',
                               encoding='utf8',newline='\n')


def main():
    cli=argparse.ArgumentParser()
    for k in ('p1','y57','n25'):
        cli.add_argument('--'+k,type=Path)
    args=cli.parse_args()
    if bool(args.y57)!=bool(args.n25):
        cli.error('provide --y57 and --n25 together to regenerate the contextual strips')
    if args.p1:
        zhun(args.p1)
    if args.y57:
        strips(args.y57,args.n25)
    proposals()
    mats=scans()
    ranks(mats)
    masks(mats)
    publish()
    print('Fourth collation',Counter(r[1] for r in read('review4.tsv')))


if __name__=='__main__':
    main()
