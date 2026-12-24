"""Locate sample 1705 on nine plates. Arguments: chart4.pdf N5319.pdf."""
import sys
from build import put,read
from third import verify
from pathlib import Path
import numpy as np
import pypdfium2 as pdf

def best(src,sample,w,h):
    t=np.asarray(sample.resize((w,h)),dtype=float)
    t=t-t.mean()
    t=t/np.linalg.norm(t)
    a=np.asarray(src,dtype=float)
    def fft(x):
        return np.fft.rfft2(x,s=a.shape,axes=(0,1))
    # Valid translations only. Compare patches in the native resolution of the plate.
    def score(f,b):
        return np.fft.irfft2(f*b.conj(),s=a.shape,axes=(0,1))[:a.shape[0]-h+1,:a.shape[1]-w+1]
    f=fft(a)
    mask=fft(np.ones((h,w)))
    sc=score(f,fft(t))/np.sqrt(np.maximum(1,score(fft(a*a),mask)-score(f,mask)**2/(h*w)))
    y,x=np.unravel_index(sc.argmax(),sc.shape)
    return [f'{sc[y,x]:.5f}',int(x),int(y),w,h]

def run(old,new):
    for path,key in [(old,'N74'),(new,'N25')]:
        verify(Path(path),next(r[-1]for r in read('sources8.tsv')if r[0]==key))
    table=pdf.PdfDocument(old)
    pg=table[40]
    sample,=[o for o in pg.get_objects() if o.type==3 and o.get_px_size()==(82,77) and round(o.get_bounds()[0])==189 and round(o.get_bounds()[-1])==298]
    s=sample.get_bitmap().to_pil().convert('L')
    book=pdf.PdfDocument(new)
    out=[]
    for pn,name in enumerate('萧孝忠 耶律延宁 北大王 永宁公主 耶律昌允 突吕不郎君甲 突吕不郎君乙 耶律祺 俄藏写本'.split(),6):
        page=book[pn-1]
        src=next(o for o in page.get_objects() if o.type==3).get_bitmap().to_pil().convert('L')
        for w,h in [(48,44),(46,42),(50,46)]:
            out.append([pn,name,*best(src,s,w,h)])
    put('plates8.tsv','提案页 图 相关 左 顶 宽 高',out)
    print(len(out),'comparisons')

def verdicts():
    old=read('trace7.tsv')
    adjust={tuple(r[:2]):r for r in read('refine8.tsv')}
    out=[]
    for row in old:
        n,c,part,page,line,k,r=row[:7]
        method='七校等比'
        if (n,c)in adjust:
            new=adjust[n,c]
            k,r=new[3:5]
            method='八校分轴'
        if n=='19':
            top=read('paper8.tsv')[0]
            k,r=top[1:3];method='八校排纸边'
        if n=='1705':
            winner=max((t for t in read('plates8.tsv')if t[-2:]==['48','44']),key=lambda t:float(t[2]))
            assert winner[0]=='10'
            k,r='昌允21.30',winner[2];method='八校跨碑'
        status='异碑' if n=='1705' else ('异行' if int(k[1:3])!=int(line)else '同行')
        out.append([n,c,part,page,line,k,r,method,status])
    put('verdicts8.tsv','旧号 图次 册 页 旧行 取样处 相关 复核方法 判定',out)

if __name__=='__main__':
    run(*sys.argv[1:])
    verdicts()
