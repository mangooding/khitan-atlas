"""只查现框上下的笔画。沿用二十六校的白路定义，不另改原框。"""
import sys
from PIL import Image
from pypdf import PdfReader
from context27 import write, expand, index, keys, read
from resolve26 import crossing


def edges(images):
    review={r[0] for r in read('review26')}
    focus={k for r in read('cases26') for k in expand(r[0])}
    positions=sorted(focus|review)
    pairs=sorted({keys[i] for k in positions for i in (index(k)-1,index(k))
                  if 0<=i<len(keys)-1 and keys[i][:3]==keys[i+1][:3]})
    out=[]
    for ver,table,j,img in images:
        boxes={r[0]:tuple(map(int,r[j:j+4])) for r in read(table)}
        obs={r[1]:r for r in crossing(ver,img,[boxes[k] for k in keys],pairs,only_original=True)}
        for k in positions:
            i=index(k)
            for label,z in [('上',i-1),('下',i)]:
                if z<0 or z+1>=len(keys) or keys[z][:3]!=keys[z+1][:3]:
                    out.append([ver,k,int(k in review),int(k in focus),label,'行边']+['—']*6)
                    continue
                x=obs[keys[z]]
                variants=''.join(map(str,x[5:9]))
                scale=''.join(str(x[u]) for u in (9,11,13))
                diag=''.join(str(x[u]) for u in (10,12,14))
                flag='通' if variants+scale+diag=='1'*10 else '断' if variants+scale+diag=='0'*10 else '变'
                out.append([ver,k,int(k in review),int(k in focus),label,flag,keys[z],x[3],x[4],variants,scale,diag])
    write('border','本 字位 存疑 待释 边 观察 界上字 行 半高 四阈 直连三档 兼斜三档',out)


if __name__=='__main__':
    y,n=sys.argv[1:]
    edges([('Y57','third_frames',5,PdfReader(y).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)),
           ('N25','frames',13,PdfReader(n).pages[5].images[0].image.convert('L'))])
