"""Backsolve the two competing dated readings without supplying the missing end of line 31."""
from itertools import product
from pathlib import Path
import sys,hashlib
from PIL import Image,ImageDraw
import pypdfium2 as pdf
from roles31 import table,DATA
from joint24 import read


def cycle(i):
    return '甲乙丙丁戊己庚辛壬癸'[i%10]+'子丑寅卯辰巳午未申酉戌亥'[i%12]


def calc():
    idx={cycle(i):i for i in range(60)}
    months=[]
    for year,anchor,sign in [(1094,'庚子',-1),(1095,'乙未',1)]:
        for length in [29,30]:
            first=idx[anchor]+length*sign
            months.append([year,'七月'if sign<0 else '五月',anchor,length,cycle(first),cycle(first+19),cycle(first+25),
                           ' '.join(str(i)for i in range(1,31) if cycle(first+i-1)[1]=='申'),
                           int(cycle(first+19)[1]=='申'),int(cycle(first+25)=='庚寅')])
    table('cycles','年 据月 朔 推用月长 六月朔 二十 廿六 月内申日候选 合廿申 合廿六庚寅',months)
    # Between the recorded May and December new moons there are seven lunations.
    seq=[]
    for m in product((29,30),repeat=7):
        if cycle(idx['乙未']+sum(m))!='癸亥':continue
        date=idx['乙未']+m[0]
        seq.append([' '.join(map(str,m)),sum(m),cycle(date),cycle(date+19),cycle(date+25)])
    table('lunations','五月至十一月各月日数 合日 六月朔 二十 廿六',seq)
    gaps=[[d,d+6,cycle(idx['丙戌']+d),cycle(idx['丙戌']+d+6)]for d in range(116,121)]
    table('elapsed','二月廿至六月廿 至六月廿六 二十 廿六',gaps)
    print(months,len(seq),sum(r[3]=='甲申'for r in seq),gaps)


def cut(file):
    meta=next(r for r in read('sources30') if r[0]=='YL05')
    assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==meta[-1]
    # Box coordinates on a 780-pixel-wide reference. Keep the marginal glosses.
    rows=[('21',13,(424,255,470,408)),('31',15,(318,339,380,501)),
          ('21',13,(424,411,470,559)),('23',13,(318,258,360,400))]
    out=Image.new('L',(748,542),255)
    with pdf.PdfDocument(file)as doc:
        for i,(line,pn,box)in enumerate(rows):
            page=doc[pn-1]
            im=page.render(scale=3120/page.get_width()).to_pil().convert('L').crop(tuple(4*a for a in box))
            im.thumbnail((178,505),Image.Resampling.LANCZOS)
            out.paste(im,(i*187+(187-im.width)//2,30))
            ImageDraw.Draw(out).text((i*187+73,2),line,0,font_size=24)
            page.close()
    out.save(DATA.parent/'assets/year31.png')


if __name__=='__main__':
    calc()
    cut(sys.argv[1])
