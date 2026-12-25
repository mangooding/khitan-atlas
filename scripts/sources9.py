"""Sweep the N4631 sample register over N5319 plates. Never substitute a peak for a reading."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from collections import Counter
from pathlib import Path
import sys,re,time
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from PIL import Image
import pypdfium2 as pdf
from build import put,read
from trace7 import extract
from third import verify

def samples(old):
    for r in old:
        for col,w,h,x,y,vec in r['images']:
            mark=r['cells'][col]
            hit=re.search('ZHMGD02([0-9]{4})',mark)
            yield (r['id'],col+1,r['part'],r['page'],int(hit[1])if hit else 0,vec)
def matrix(x):
    x=np.asarray(x,dtype=np.float32)
    x=x-x.mean(axis=1,keepdims=True)
    return x/np.maximum(.01,np.linalg.norm(x,axis=1,keepdims=True))
def sweep(im,rows,grid):
    # Compare each 8 x 8 target to every window at each scale.
    atoms=np.asarray([r[-1]for r in rows],np.float32).reshape(-1,8,2,8,2).mean((2,4))
    vals=matrix(atoms.reshape(-1,64))
    best=np.zeros((len(rows),5))
    for w,h in grid:
        x,y=round(im.width*8/w),round(im.height*8/h)
        a=np.array(im.resize((x,y)),np.float32)
        tiles=sliding_window_view(a,(8,8)).reshape(-1,64)
        for f in range(0,len(tiles),4096):
            v=matrix(tiles[f:f+4096])
            for i in range(0,len(vals),192):
                top=best[i:i+192]
                sim=vals[i:i+192]@v.T
                near=sim.argmax(1)
                s=sim[np.arange(len(top)),near]
                js=s>top[:,0]
                off=near[js]+f
                top[js,0]=s[js]
                top[js,1]=np.rint(off%(x-7)*im.width/x)
                top[js,2]=np.rint((off//(x-7))*im.height/y)
                top[js,3:]=[w,h]
    return best
def scan(old,book,folder,plates=range(6,15)):
    rows=list(samples(old))
    for page in plates:
        start=time.time()
        pg=book[page-1]
        im=next(o for o in pg.get_objects()if o.type==3).get_bitmap().to_pil().convert('L')
        out=folder/f'page{page}.npy'
        if out.exists():continue
        grid=[(w,h)for w in (32,42,55,72,93)for h in (28,37,49,64,83)if .48<w/h<2.3]
        if page in (7,11,12,14):
            grid+=[(w,h)for w in (65,85,110,142)for h in (76,100,130)if w>=h*.62 and (w>93 or h>83)]
        top=sweep(im,rows,grid)
        np.save(out,top)
        print(page,round(time.time()-start,1),sum(top[:,0]>.8),sum(top[:,0]>.9),flush=True)
def fine(im,seed,vec):
    s,x,y,w,h=seed
    ref=matrix([vec])[0]
    start=[int(n)for n in (x,y,w,h)]
    best=(-2,*start)
    for step in (4,2,1):
        x,y,w,h=best[1:]
        box=[(x+i,y+j,w+u,h+v)for i in (-step,0,step)for j in (-step,0,step)
             for u in (-2*step,0,2*step)for v in (-2*step,0,2*step)
             if x+i>=0 and y+j>=0 and x+i+w+u<=im.width and y+j+h+v<=im.height]
        if not box:continue
        scores=matrix([np.asarray(im.crop((l,t,l+b,t+c)).resize((16,16))).ravel()for l,t,b,c in box])@ref
        j=int(scores.argmax())
        best=max(best,(float(scores[j]),*box[j]))
    # Units of two in the scale search can strand an optimum between scales.
    x,y,w,h=best[1:]
    box=[(x+i,y+j,w+u,h+v) for i in (-1,0,1)for j in (-1,0,1)
             for u in (-1,0,1)for v in (-1,0,1)
             if x+i>=0 and y+j>=0 and x+i+w+u<=im.width and y+j+h+v<=im.height]
    if box:
        scores=matrix([np.asarray(im.crop((l,t,l+b,t+c)).resize((16,16))).ravel()for l,t,b,c in box])@ref
        j=int(scores.argmax())
        best=max(best,(float(scores[j]),*box[j]))
    return best
def adjust(old,book,folder):
    rows=list(samples(old))
    matches=[]
    for pn in range(6,15):
        pg=book[pn-1]
        img=next(o for o in pg.get_objects()if o.type==3).get_bitmap().to_pil().convert('L')
        ranking=np.load(folder/f'page{pn}.npy')
        for sample,seed in zip(rows,ranking,strict=True):
            if seed[0]<.79:continue
            r,x,y,w,h=fine(img,seed,sample[-1])
            matches.append([*sample[:5],pn,round(seed[0],5),round(r,5),x,y,w,h])
    return sorted(matches)
def repair(old,folder):
    # Source strings sometimes continue on the next sheet or across volumes.
    # Keep the two sample columns and use the same page anchors as trace7.
    rows={}
    for r in old:
        rows.setdefault((r['part'],r['page']),[]).append(r)
    fields={}
    for part in range(1,6):
        doc=pdf.PdfDocument(str(folder/f'chart{part}.pdf'))
        for j in range(len(doc)):
            pg=doc[j]
            rs=rows.get((part,j+1),[])
            if not rs:continue
            tx=pg.get_textpage()
            s=tx.get_text_range()
            assert len(s)==tx.count_chars()
            for m in re.finditer(r'\S+',s):
                x,y=tx.get_charbox(m.start())[:2]
                if y<75 or x<180 or x>=502:continue
                row=next((r['id'] for r in rs[::-1]if y<=r['y']+20),rs[0]['id']-1)
                if row<1:continue
                key=(row,int(x>=339)+1)
                if key not in fields:fields[key]=['',set()]
                fields[key][0]+=m[0]
                fields[key][1].add((part,j+1))
            tx.close()
            pg.close()
        doc.close()
    out=[]
    for n,c,pt,page,src,v in samples(old):
        code,pages=fields.get((n,c),['',set()])
        pages.add((pt,page))
        m=re.search('ZHMGD02([0-9]{4})',code)
        original=old[n-1]['cells'][c-1]
        out.append([n,c,pt,page,src,int(m[1])if m else 0,original,code,','.join(f'{j}.{i}'for j,i in sorted(pages))])
    return out
def pixels(folder,old):
    # Native pixels, including dimensions. Do not infer identity from thumbnails.
    import hashlib
    out={}
    for part in range(1,6):
        doc=pdf.PdfDocument(str(folder/f'chart{part}.pdf'))
        for i in range(len(doc)):
            pg=doc[i]
            obs=[o for o in pg.get_objects()if o.type==3]
            for r in old:
                if (r['part'],r['page'])!=(part,i+1):continue
                for c,w,h,x,y,_ in r['images']:
                    choices=[o for o in obs if o.get_px_size()==(w,h) and
                             (round(o.get_bounds()[0]),round(o.get_bounds()[3]))==(x,y)]
                    assert len(choices)==1,(r['id'],c)
                    im=choices[0].get_bitmap().to_pil().convert('L')
                    out[r['id'],c+1]=[w,h,hashlib.sha256(im.tobytes()).hexdigest()]
            pg.close()
        doc.close()
    return out

def aliases(old,new):
    # Keep all old labels where a first-place tie is explained by the same
    # decoded image. The next distinct picture must pass the same separation test.
    rows=list(samples(old))
    index={f'{n}.{c}':i for i,(n,c,*_)in enumerate(rows)}
    sets={}
    for group,*_ in read('twins9.tsv'):
        ix=[index[t]for t in group.split()]
        for i in ix:sets[i]=ix
    x=matrix([r[-1]for r in rows])
    y=matrix([r[-1]for r in new])
    reg=read('register9.tsv')
    out=[]
    for r,v in zip(new,y@x.T):
        i=int(v.argmax())
        if i not in sets or v[i]<.995:continue
        scores=v.copy()
        scores[sets[i]]=-1
        if scores.max()>=.98:continue
        for j in sets[i]:
            assert abs(v[j]-v[i])<.00001
            src=reg[j]
            assert src[:2]==list(map(str,rows[j][:2]))
            out.append([r[0],r[2]+1,r[1],*src[:4],src[9],f'{v[i]:.5f}',f'{scores.max():.5f}'])
    put('tied9.tsv','提案序 提案图次 提案页 旧序 旧图次 旧册 旧页 旧出处 相关 组外次相关',out)

def period(old,new,fix,pix):
    rows=list(samples(old))
    assert len(set(r[:2] for r in rows))==len(rows)
    assert len(pix)==len(rows)
    x=matrix([r[-1]for r in rows])
    y=matrix([r[-1]for r in new])
    z=y@x.T
    links=[]
    for r,v in zip(new,z):
        i,j=np.argsort(-v,kind='stable')[:2]
        if v[i]<.995 or v[j]>=.98:continue
        links.append([r[0],r[2]+1,r[1],*fix[i][:4],fix[i][7],f'{v[i]:.5f}',f'{v[j]:.5f}'])
    catalog=[];groups={}
    for n,c,pt,pn,start,code,original,literal,pages in fix:
        w,h,key=pix[n,c]
        flag='跨页'if ','in pages else '本页'
        catalog.append([n,c,pt,pn,w,h,pages,flag,code or '—',literal])
        groups.setdefault((w,h,key),[]).append((n,c,literal))
    clones=[]
    for (w,h,key),vals in groups.items():
        if len(vals)<2:continue
        clones.append([' '.join(f'{n}.{c}'for n,c,label in vals),w,h,len(set(v[2] for v in vals)),key])
    put('register9.tsv','旧号 图次 册 页 宽 高 册页 所在 来源件号 原出处记法',catalog)
    put('twins9.tsv','旧号及图次 宽 高 出处写法数 原灰度SHA256',clones)
    put('links9.tsv','提案序 提案图次 提案页 旧序 旧图次 旧册 旧页 旧出处 相关 次相关',links)

def twocolumns(vec,im):
    # Compare both candidate columns at equal scales in native-resolution pixels.
    vec=matrix([vec])[0]
    output=[]
    for left,right in [(812,842),(845,875)]:
        for w in (24,26,28,30):
            for h in (17,19,21,23):
                roi=im.crop((left-w//2,0,right+w-1-w//2,im.height))
                sh=sliding_window_view(np.asarray(roi,dtype=np.float32),(h,w))
                # The historical thumbnails are only 16x16. Rank full windows
                # by the expanded thumbnail, then reduce each peak back to 16x16.
                target=Image.fromarray(np.asarray(vec.reshape(16,16),dtype=np.float32)).resize((w,h))
                ref=matrix(np.asarray(target).reshape(1,-1))[0]
                ss=[]
                for start in range(0,len(sh),120):
                    ss.extend(matrix(sh[start:start+120].reshape(-1,w*h))@ref)
                a=np.asarray(ss).reshape(sh.shape[:2])
                v,u=np.unravel_index(a.argmax(),a.shape)
                x=int(u+left-w//2)
                cut=matrix(np.asarray(im.crop((x,v,x+w,v+h)).resize((16,16))).reshape(1,-1))
                output.append([left,right-1,w,h,x,v,f'{a[v,u]:.5f}',f'{(cut@vec)[0]:.5f}'])
    return output
def export(old,book,folder,fix,records):
    rows=list(samples(old))
    index={r[:2]:i for i,r in enumerate(rows)}
    wide=[np.load(folder/f'page{i}.npy')for i in range(6,15)]
    coverage=[]
    for j,r in enumerate(fix):
        coverage.append([*r[:2],*[f'{x[j,0]:.5f}'for x in wide]])
    put('survey9.tsv','旧号 图次 第6页 第7页 第8页 第9页 第10页 第11页 第12页 第13页 第14页',coverage)
    hits=[r[:4]+[fix[index[tuple(r[:2])]][5]or '—']+r[5:]for r in records]
    put('peaks9.tsv','旧号 图次 册 页 件号 提案图页 粗查 细查 左 上 宽 高',hits)
    p13=book[12]
    im=next(o for o in p13.get_objects()if o.type==3).get_bitmap().to_pil().convert('L')
    scores=twocolumns(rows[index[2214,1]][-1],im)
    put('qi9.tsv','横心起 横心止 宽 高 左 上 原尺度比 复缩比',scores)
    p6=book[5]
    im=next(o for o in p6.get_objects()if o.type==3).get_bitmap().to_pil().convert('L')
    appendix=[]
    for n in [565,1089]:
        j=index[n,1]
        k=rows[j]
        v,x,y,w,h=fine(im,wide[0][j],k[-1])
        appendix.append([n,x,y,w,h,f'{v:.5f}'])
    put('extra9.tsv','旧号 左 上 宽 高 相关',appendix)
    verdicts=read('verdicts8.tsv')
    for n,x,y,w,h,score in appendix:
        row=fix[index[n,1]]
        line=int(row[7].split('_')[-1])
        key,=[r[0]for r in read('frames.tsv')if int(r[13])<=x+w/2<int(r[15])and int(r[14])<=y+h/2<int(r[16])]
        assert int(key[1:3])==line
        verdicts.append([*row[:4],line,key,score,'九校跨页','同行'])
    put('verdicts9.tsv','旧号 图次 册 页 旧行 归属 相关 复核方法 判定',sorted(verdicts,key=lambda r:(int(r[0]),int(r[1]))))

if __name__=='__main__':
    import tempfile
    from trace7 import collect
    charts,proposal=map(Path,sys.argv[1:])
    ref={r[0]:r[-1]for r in read('sources8.tsv')}
    for i in range(1,6):verify(charts/f'chart{i}.pdf',ref[f'N7{i}'])
    verify(proposal,ref['N25'])
    raw=extract(charts)
    src=repair(raw,charts)
    new=collect(proposal)
    period(raw,new,src,pixels(charts,raw))
    aliases(raw,new)
    doc=pdf.PdfDocument(str(proposal))
    with tempfile.TemporaryDirectory()as name:
        tmp=Path(name)
        scan(raw,doc,tmp)
        export(raw,doc,tmp,src,adjust(raw,doc,tmp))
