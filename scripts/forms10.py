"""Collate printed headforms independently of the neighbouring sample photographs."""
from pathlib import Path
import hashlib,re,sys
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from PIL import Image, ImageOps, ImageFilter
import pypdfium2 as pdf
from build import put,read
from third import verify
from contrast6 import objects
from sources9 import matrix

def tile(ob):
    im=ob.get_bitmap().to_pil().convert('L')
    return np.asarray(im.resize((56,30)),dtype=np.uint8)
def decode(charts,proposal):
    def readold():
        for i in range(1,6):
            doc=pdf.PdfDocument(str(charts/f'chart{i}.pdf'))
            for page in doc:
                t=page.get_textpage()
                s=t.get_text_range()
                anchors=[(int(m[0]),t.get_charbox(m.start())[1])for m in re.finditer(r'(?<!\S)\d{4}(?!\S)',s)if t.get_charbox(m.start())[0]<110]
                # The 2-by-2 PDF object under the type is transparent.
                # Render the actual type column, not this placeholder.
                scale=5
                strip=page.render(scale=scale,crop=(150,0,page.get_width()-185,0),grayscale=True).to_pil().convert('L')
                for num,dy in anchors:
                    cy=round((page.get_height()-dy-4)*scale)
                    yield num,np.asarray(strip.crop((9,cy-55,166,cy+55)).resize((56,40)))
                t.close()
                page.close()
            doc.close()
    old=list(readold())
    assert [j for j,_ in old]==list(range(1,2219)),len(old)
    x=np.stack([v for j,v in old])
    doc=pdf.PdfDocument(str(proposal))
    y=np.stack([tile(ob)for i,p,ob,near in objects(doc)])
    doc.close()
    return x,y
def mass(arr):
    vals=[]
    for im in arr:
        ar=(255-im.astype(float))
        ar=np.where(ar<30,0.,ar)
        # Register dark-ink centroid and second moments, without rotating the form.
        if ar.sum()==0:vals.append(np.zeros(1024));continue
        def span(weights):
            u=np.arange(len(weights))+.5
            w=weights/weights.sum()
            mu=(w*u).sum();sd=max(1.,np.sqrt(((u-mu)**2*w).sum()))
            return mu-2.65*sd,mu+2.65*sd
        l,r=span(ar.sum(0));t,b=span(ar.sum(1))
        crop=Image.fromarray(ar.astype('uint8')).transform((32,32),Image.Transform.EXTENT,(l,t,r,b),resample=Image.Resampling.BILINEAR)
        vals.append(np.asarray(crop.filter(ImageFilter.GaussianBlur(1.35))).ravel())
    return matrix(vals)
from sources9 import samples
def collect10(x,y,old,new):
    s=mass(y)@mass(x).T
    pics=list(samples(old))
    m=matrix([w[-1]for w in new])@matrix([w[-1]for w in pics]).T
    conflicts={(260,2):261,(458,2):459,(947,2):948}
    base=read('links9.tsv')+read('tied9.tsv')
    # Keep the ninth edition immutable. Supply a separate correction table.
    corrections=[]
    for (key,num),value in conflicts.items():
        prev,=[r for r in base if r[:2]==[str(key),str(num)]]
        corrections.append([key,num,value,1,prev[3],prev[2]])
    put('fix10.tsv','原提案序 原图次 订提案序 订图次 旧号 提案页',corrections)
    reg=read('register9.tsv')
    assert [list(map(int,r[:2])) for r in reg]==[list(r[:2])for r in pics]
    printed=read('proposal.tsv')
    previous={int(r[0])for r in base}|set(conflicts.values())
    out=[];accepted=[]
    for j,(n,pg,sub,w,h,_) in enumerate(new):
        if n in previous:continue
        i,i2=np.argsort(-m[j],kind='stable')[:2]
        no,col=pics[i][:2]
        u,v=m[j,i],m[j,i2]
        candidate=old[no-1]['cells']
        shape=s[n-1,no-1]
        a1,b1=map(int,reg[i][4:6])
        same=printed[n-1][3]==candidate[5]and candidate[5].isdigit()
        # A resize is allowed only when both directions agree. Retain dimensions.
        reverse=m[:,i]
        runner=float(np.partition(reverse,-2)[-2])
        detail=[f'{u:.5f}',f'{v:.5f}',f'{shape:.5f}']
        detail.extend([f'{runner:.5f}','同尺寸'if (w,h)==(a1,b1)else '变比'])
        why=[reason for test,reason in [(min(w,h)<10,'小图'),(reverse.argmax()!=j or runner>=.85,'反查'),(u<.92,'图分'),(v>=.85,'次图'),(not same,'笔数'),(shape<.70,'字头')]if test]
        out.append([n,sub+1,no,col,w,h,a1,b1,printed[n-1][3],candidate[5],*detail,'、'.join(why)or'备查'])
        if not why:accepted.append([n,sub+1,pg,no,col,*reg[i][2:4],reg[i][-1],*detail])
    put('screen10.tsv','提案序 图次 旧序 旧图次 新宽 新高 旧宽 旧高 新笔数 旧笔数 样图分 次图分 字头分 反查次分 尺寸 结论',out)
    put('add10.tsv','提案序 图次 页 旧序 旧图次 旧册 旧页 原出处 样图分 次图分 字头分 反查次分 尺寸',accepted)
    # Automatic search cannot decide which sound is attributable to a particular glyph.
    records=[]
    for r in base:
        n=int(r[0]);k=int(r[3])
        fixed=conflicts.get((n,int(r[1])),n)
        a=old[k-1]['cells']
        b=printed[fixed-1]
        records.append([n,r[1],fixed,k,r[4],a[5],b[3],a[2],b[4],f'{s[fixed-1,k-1]:.5f}','同' if a[5]==b[3]else '异'])
    put('compare10.tsv','原提案序 原图次 校后提案序 旧号 旧图次 旧笔数 新笔数 旧音 新音 字头分 笔数字段',records)
def nested(charts,book):
    values=[]
    for path,j in [(charts/'chart1.pdf',67),(book,36)]:
        doc=pdf.PdfDocument(str(path))
        pg=doc[j]
        obj,=[o for o in pg.get_objects() if o.type==3 and o.level]
        bitmap=obj.get_bitmap().to_pil().convert('L')
        values.append(bitmap)
        pg.close()
        doc.close()
    a,b=values
    ar,br=np.asarray(a),np.asarray(b)
    def corr(x,y):return np.corrcoef(x.ravel(),y.ravel())[0,1]
    rows=[]
    for dy in range(2):
        for dx in range(2):
            rows.append([397,409,*a.size,*b.size,dx,dy,f'{corr(ar[dy:dy+b.height,dx:dx+b.width],br):.6f}'])
    rows.append([397,409,*a.size,*b.size,'缩16','缩16',f'{corr(np.asarray(a.resize((16,16))),np.asarray(b.resize((16,16)))):.6f}'])
    return rows

if __name__=='__main__':
    from trace7 import extract,collect
    root,book=map(Path,sys.argv[1:])
    checks={r[0]:r[-1]for r in read('sources9.tsv')}
    verify(book,checks['N25'])
    for i in range(1,6):verify(root/f'chart{i}.pdf',checks['N7'+str(i)])
    collect10(*decode(root,book),extract(root),collect(book))

    put('nested10.tsv','旧号 提案序 旧宽 旧高 新宽 新高 列偏移 行偏移 相关',nested(root,book))
