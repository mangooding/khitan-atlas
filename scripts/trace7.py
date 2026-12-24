"""python scripts/trace7.py <folder containing chart1.pdf ... chart5.pdf> <N5319.pdf>.
Only coordinates, numerical matches and pointers are exported. No source bitmap redistribution.
"""
from build import read, put
from pypdf import PdfReader
import pypdfium2 as pdf, numpy as np
from pathlib import Path
import re,collections,sys

def extract(f):
 out=[]
 for part in range(1,6):
  doc=pdf.PdfDocument(str(f/f'chart{part}.pdf'))
  for pn in range(len(doc)):
   pg=doc[pn];t=pg.get_textpage();s=t.get_text_range()
   if len(s)!=t.count_chars():print('chars',part,pn)
   spans=[(m[0],*t.get_charbox(m.start())[:2]) for m in re.finditer(r'\S+',s)]
   anchors=[(int(z),y)for z,x,y in spans if x<110 and re.fullmatch(r'\d{4}',z)]
   cur=[]
   for j,(num,y) in enumerate(anchors):
    row={'id':num,'part':part,'page':pn+1,'y':round(y,1),'cells':['']*7,'images':[]}
    cur.append(row)
    out.append(row)
   def select(y):
    return next((r for r in cur[::-1] if y<=r['y']+20),None)
   for z,x,y in spans:
    r=select(y)
    if not r or x<180 or x>=765 or y<35:continue
    idx=0 if x<339 else 1 if x<502 else 2 if x<570 else 3 if x<636 else 4 if x<692 else 5
    r['cells'][idx]+=z
   for o in pg.get_objects():
    if o.type!=3:continue
    l,b,r,h=o.get_bounds()
    if not (185<l<501): continue
    row=select((b+h)/2)
    if not row:continue
    im=o.get_bitmap().to_pil().convert('L')
    idx=int(l>=339)
    if im.width<5:continue
    row['images'].append([idx,im.width,im.height,round(l),round(h),np.array(im.resize((16,16)),dtype='uint8').ravel().tolist()])
   t.close();pg.close()
  doc.close()
 return out
def collect(f):
 from contrast6 import objects
 doc=pdf.PdfDocument(str(f));out=[]
 for i,j,o,near in objects(doc):
  for seq,img in enumerate(near):
   im=img.get_bitmap().to_pil().convert('L')
   out.append([i,j,seq,im.width,im.height,np.array(im.resize((16,16)),dtype='uint8').ravel().tolist()])
 return out
def match(old,new):
 import numpy as np
 import re,collections
 group=collections.defaultdict(list)
 for row in old:
  for col,w,h,x,y,a in row['images']:
   group[w,h].append((row,col,np.array(a)))
 out=[]
 for i,j,seq,w,h,b in new:
  scores=[]
  for r,col,vector in group[w,h]:
   score=np.sqrt(((vector-np.array(b,dtype=float))**2).mean())
   scores.append((round(float(score),3),r['id'],col,r['cells'][col],r['part'],r['page'],r['cells'][2],r['cells'][3],r['cells'][4],r['cells'][5]))
  scores.sort()
  out.append((i,j,seq,w,h,scores))
 return out
def hunt(old,gray,keys):
 from numpy.lib.stride_tricks import sliding_window_view
 import numpy as np
 import re
 boxes={k:list(map(int,coords)) for k,coords in keys}
 out=[]
 for r in old:
  for col,w,h,x,y,ar in r['images']:
   code=r['cells'][col]
   if 'ZHMGD020003' not in code:continue
   m=re.search('khitl_0003_0001_(\\d+)',code);row=int(m[1])if m else 0
   if row==0:continue
   cand=[k for k in boxes if int(k[1:3])==row]
   l=max(0,min(boxes[k][0]for k in cand)-24);b=max(boxes[k][2]for k in cand)+24
   t=max(0,min(boxes[k][1]for k in cand)-14);v=max(boxes[k][3]for k in cand)+14
   im=gray.crop((l,t,b,v))
   scores={}
   target=np.asarray(ar,dtype='float32').reshape((16,16));target-=target.mean()
   target/=np.linalg.norm(target)
   for s in np.arange(.36,1.05,.04):
    cw=round(im.width*16/(w*s));ch=round(im.height*16/(h*s))
    if min(cw,ch)<16:continue
    a=np.asarray(im.resize((cw,ch)),dtype='float32')
    cut=sliding_window_view(a,(16,16))
    mu=cut.mean((2,3));ss=sliding_window_view(a*a,(16,16)).sum((2,3))-256*mu**2
    corr=np.einsum('xyij,ij->xy',cut,target)/np.sqrt(np.maximum(ss,1))
    for k in cand:
     x0,y0,x1,y1=boxes[k]
     a0=max(0,round((y0-t)*ch/im.height)-8);a1=min(ch-15,round((y1-t)*ch/im.height)-8)
     c0=max(0,round(((x0+x1)/2-12-l)*cw/im.width)-8);c1=min(cw-15,round(((x0+x1)/2+12-l)*cw/im.width)-8)
     if a0>=a1 or c0>=c1:continue
     patch=corr[a0:a1,c0:c1];py,px=np.unravel_index(patch.argmax(),patch.shape)
     val=float(patch[py,px])
     if val>scores.get(k,[-2])[0]:
      scores[k]=[round(val,4),k,round(s,2),round(l+(px+c0)*im.width/cw),round(t+(py+a0)*im.height/ch),round(w*s),round(h*s)]
   out.append([r['id'],col,code,sorted(scores.values(),reverse=True)[:3]])
 return out
def allhits(old,gray,boxes,spec):
 from numpy.lib.stride_tricks import sliding_window_view
 import numpy as np
 import re
 results=[]
 for r in old:
  for col,w,h,x,y,ar in r['images']:
   if (r['id'],col) not in spec:continue
   scores=[]
   target=np.asarray(ar,dtype='float32').reshape((16,16))
   target-=target.mean();target/=np.linalg.norm(target)
   for s in np.arange(.42,.96,.05):
    cw=round(gray.width*16/(w*s));ch=round(gray.height*16/(h*s))
    arx=np.asarray(gray.resize((cw,ch)),dtype='float32')
    cut=sliding_window_view(arx,(16,16))
    def boxsum(t):
     buf=np.pad(np.cumsum(np.cumsum(t.astype('float64'),axis=1),axis=0),((1,0),(1,0)))
     return buf[16:,16:]-buf[16:,:-16]-buf[:-16,16:]+buf[:-16,:-16]
    ss=boxsum(arx*arx)-boxsum(arx)**2/256
    corr=np.einsum('xyij,ij->xy',cut,target)/np.sqrt(np.maximum(ss,1))
    for _ in range(3):
     py,px=np.unravel_index(corr.argmax(),corr.shape)
     score=round(float(corr[py,px]),4)
     xx=(px+8)*gray.width/cw;yy=(py+8)*gray.height/ch
     k=min(boxes,key=lambda k:(xx-(boxes[k][0]+boxes[k][2])/2)**2+(yy-(boxes[k][1]+boxes[k][3])/2)**2)
     scores.append([score,k,round(s,2),round(px*gray.width/cw),round(py*gray.height/ch),round(w*s),round(h*s)])
     corr[max(0,py-6):py+7,max(0,px-6):px+7]=-1
   scores.sort(reverse=True)
   results.append([r['id'],col,r['cells'][col],list({t[1]:t for t in scores[::-1]}.values())])
 for t in results:t[-1]=sorted(t[-1],reverse=True)[:3]
 return results

def samples(old,new):
 proposal=read('proposal.tsv')
 m=match(old,new)
 counts=collections.Counter(r[0] for r in m)
 pairs=[]
 for i,j,c,w,h,t in m:
  if not t or t[0][0]>3 or (len(t)>1 and t[1][0]<10):continue
  sc,oo,col,ref,part,pn,ss,gl,ink,ct=t[0]
  if counts[i]!=1 or abs(oo-i)>=50 or ct!=proposal[i-1][3]:continue
  if not (ink.isalpha() and ct.isnumeric() and len(ink)==int(ct)):continue
  if not re.fullmatch(r'ZHMGD02\d{4}-\d{6}-CHIN_khitl_\d{4}_\d{4}_\d{2}',ref):continue
  pairs.append([i,oo,part,pn,ref,ink,sc])
 put('sample7.tsv','提案序 旧序 册 册页 来源码 旧录入码 均方根差',pairs)
 print(len(pairs),'candidate pointers')

def trace(old,gray):
 keys=[(r[0],r[13:17])for r in read('frames.tsv')]
 boxes={k:list(map(int,coords))for k,coords in keys}
 orig=hunt(old,gray,keys)
 # Across-page labels checked on the next leaf.
 lines={(n,c):int(re.search(r'khitl_0003_0001_(\d+)',k)[1]) for n,c,k,t in orig}
 lines.update({(951,0):10,(1619,0):6,(1800,0):12})
 best=collections.defaultdict(dict)
 for n,c,k,t in orig+allhits(old,gray,boxes,set(lines)):
  for score,pos,scale,x,y,w,h in t:
   if score>best[n,c].get(pos,[-2])[0]:
    best[n,c][pos]=[score,pos,x,y,w,h]
 rows=[]
 for (n,c),opts in sorted(best.items()):
  o=old[n-1]
  assert o['id']==n
  line=lines[n,c]
  target=sorted(opts.values(),reverse=True)
  sc,k,x,y,w,h=target[0]
  s2,k2=target[1][:2] if len(target)>1 else ('—','—')
  flag='待查' if sc<.80 else ('行异' if int(k[1:3])!=line else '取样相合')
  rows.append([n,c+1,o['part'],o['page'],line,k,sc,k2,s2,x,y,w,h,flag])
 assert len(rows)==53
 put('trace7.tsv','旧序 侧 册 册页 录行 首位 相关 次位 次相关 左 上 宽 高 判断',rows)
 print(collections.Counter(r[-1] for r in rows))
if __name__=='__main__':
 f=Path(sys.argv[1]);new=Path(sys.argv[2])
 old=extract(f)
 assert len(old)==2218
 samples(old,collect(new))
 trace(old,PdfReader(new).pages[5].images[0].image.convert('L'))
