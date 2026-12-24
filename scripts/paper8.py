"""Compare only the support of an irregular paper cut-out. Arguments: chart1.pdf N5319.pdf."""
from build import put,read
import sys
import numpy as np
from pypdf import PdfReader
import pypdfium2 as pdf
old=pdf.PdfDocument(sys.argv[1])
pg=old[3]
sample=next(o for o in pg.get_objects() if o.type==3 and o.get_px_size()==(91,73) and int(o.get_bounds()[0]+.5)==347 and int(o.get_bounds()[-1]+.5)==281)
s=sample.get_bitmap().to_pil().convert('L')
w,h=65,53
mask=(np.asarray(s.point(lambda g:255 if g<244 else 0).resize((w,h)))>249).astype(float)
t=np.array(s.resize((w,h)),dtype=float)
t=(t-np.sum(t*mask)/mask.sum())*mask
t=t/np.linalg.norm(t)
src=PdfReader(sys.argv[2]).pages[5].images[0].image.convert('L')
a=np.asarray(src,dtype=float)
# Only valid windows are retained. No wraparound.
def cor(f,b):
 return np.fft.irfft2(f*np.fft.rfft2(b,s=a.shape,axes=(0,1)).conj(),s=a.shape,axes=(0,1))[:a.shape[0]-h+1,:a.shape[1]-w+1]
f=np.fft.rfft2(a)
sc=cor(f,t)/np.sqrt(np.maximum(1,cor(np.fft.rfft2(a*a),mask)-cor(f,mask)**2/mask.sum()))
rows=read('frames.tsv')
scores=[]
for r in rows:
 x,y,u,v=map(int,r[13:17])
 l=max(0,x-w//2);b=max(0,y-h//2)
 cut=sc[b:v-h//2,l:u-w//2]
 if cut.size:
  j,i=np.unravel_index(cut.argmax(),cut.shape)
  scores.append((float(cut[j,i]),r[0],int(l+i),int(b+j)))
scores.sort(reverse=True)
print('mask',int(mask.sum()),'of',w*h,'positions',len(scores))
put('paper8.tsv','次序 中心字位 相关 左 上 宽 高',[[n,k,f'{v:.5f}',x,y,w,h]for n,(v,k,x,y)in enumerate(scores,1)])
