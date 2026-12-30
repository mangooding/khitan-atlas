"""Extract two published passages in reading order for collation. No glyph redrawing."""
from pathlib import Path
import sys
import hashlib
from PIL import Image
import pypdfium2 as pdf
from joint24 import read, DATA


def render(book,number,width,crop=None):
    pg=book[number-1]
    w,h=pg.get_size()
    kw={}
    if crop:
        left,bottom,right,top=crop
        kw['crop']=(w*left/804,h*bottom/569,w*right/804,h*top/569)
    img=pg.render(scale=width/w,**kw).to_pil().convert('L')
    pg.close()
    return img


def panel(a,b,c,d):
    rects=[(a,(136,908,184,969)),(b,(705,161,754,240)),(b,(705,256,753,308)),(b,(704,313,752,373)),
           (c,(377,1152,446,1237)),(c,(379,1258,448,1376)),(c,(386,1392,435,1466)),(d,(150,144,259,273))]
    out=Image.new('L',(4*130,2*144),255)
    for i,(f,rect) in enumerate(rects):
        g=f.crop(rect)
        scale=min(106/g.width,130/g.height)
        g=g.resize((round(g.width*scale),round(g.height*scale)),Image.Resampling.LANCZOS)
        out.paste(g,(130*(i%4)+(130-g.width)//2,144*(i//4)+(144-g.height)//2))
    out.save(DATA.parent/'assets/ceremony29.png')


if __name__=='__main__':
    paths=[Path(p)for p in sys.argv[1:]]
    digest={r[0]:r[-1] for r in read('sources28')}
    for key,path in zip(('Q85','LQ03'),paths,strict=True):
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest[key], key
    with pdf.PdfDocument(str(paths[0]))as z:
        a,b=[render(z,i,940)for i in (545,546)]
    with pdf.PdfDocument(str(paths[1]))as z:
        c=render(z,6,6900,(667,57,38,218))
        c.thumbnail((650,1520))
        d=render(z,6,6900,(701,341,39,58))
        d.thumbnail((650,1520))
    panel(a,b,c,d)
