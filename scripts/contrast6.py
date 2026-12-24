"""Audit the two printed sources. Run with the local P1 and N5319 PDFs, in that order."""
from pathlib import Path
import collections
import hashlib
import re
import sys

import numpy as np
import pypdfium2 as pdf
from build import read, put
from fourth import zhun_lines

def outlines(fn):
 import struct
 from pypdf import PdfReader
 pg=PdfReader(fn).pages[30]
 f=next(v.get_object() for v in pg['/Resources']['/Font'].values()if 'NPINPL+Khitan_Large_Script' in v.get_object()['/BaseFont'])
 g=f['/DescendantFonts'][0].get_object()
 assert g['/CIDToGIDMap']=='/Identity'
 t=f['/ToUnicode'].get_object().get_data().decode('latin-1')
 by={u.upper():int(i,16) for i,u in re.findall(r'<([0-9a-fA-F]{4})>\s+<([0-9a-fA-F]{4})>',t)}
 data=g['/FontDescriptor']['/FontFile2'].get_object().get_data()
 num=lambda i:struct.unpack_from('>H',data,i)[0]
 tabs={data[i:i+4]:struct.unpack_from('>I',data,i+8)[0] for i in range(12,12+num(4)*16,16)}
 long=num(tabs[b'head']+50)
 def offset(i):
  return tabs[b'glyf']+(struct.unpack_from('>I',data,tabs[b'loca']+4*i)[0] if long else 2*num(tabs[b'loca']+2*i))
 return {u:data[offset(by[u]):offset(by[u]+1)] for u in ('E699','E69C')}


def examine(p1):
 lines=zhun_lines(p1)
 z={f'Z{n:02}.{i+1:02}':f'{ord(x):04X}' for n,t in lines.items() for i,x in enumerate(t)}
 k={r[0]:r[1] for r in read('khitan.tsv')}
 assert (len(z),len(set(z.values())),len(k))==(1394,408,501)
 rows=[]
 for source,table,patterns in [
  ('P1',z,['E49C','E49C E846','E699','E69C','E846','E518 E846','E518 E69C','E518 E153','E49C E153','E49C E699','E49C E69C','E49C E699 E846','E49C E699 E846 E600','E69C E600','E699 E600','E49C E157','E157','E49C E5FE E238 E157','E157 E073','E157 E073 E153','E073 E157','E073 E153','E157 E600','E153 E84A','E2E7','E2E7 E84A','E2E7 E153','E19D E518 E020 E55A E1C1 E78F E2E7']),
  ('萧',k,['G001','G001 G091','G001 G091 G162 G018','G091','G052','G052 G069','G052 G069 G068 G070','G069','G069 G068 G070','G084','G072','G053','G053 G021','G053 G021 G045','G140 G053','G179','G021 G037','G006 G037','G026 G082','G026 G082 G026','G124','G125','G145','G188'])]:
  ids=list(table);s=list(table.values())
  for p in patterns:
   target=p.split();w=len(target)
   found=[]
   for i in range(len(s)-w+1):
    if s[i:i+w]!=target:continue
    if source=='P1' and ids[i][:3]!=ids[i+w-1][:3]:continue
    found.append(i)
   for i in found or [None]:
    extra=['—','','',''] if i is None else [ids[i],ids[i+w-1],s[i-1] if i and (source!='P1' or ids[i][:3]==ids[i-1][:3]) else '',s[i+w] if i+w<len(s) and (source!='P1' or ids[i][:3]==ids[i+w][:3]) else '']
    rows.append([source,p,len(found)]+extra)
 return rows

def objects(doc):
 n=0
 for i in range(16,124):
  pg=doc[i]
  imgs=[ob for ob in pg.get_objects() if ob.type==3]
  f=sorted([ob for ob in imgs if 200<ob.get_bounds()[0]<247],key=lambda ob:-ob.get_bounds()[1])
  s=[ob for ob in imgs if 247<=ob.get_bounds()[0]<318]
  y=lambda ob:(ob.get_bounds()[1]+ob.get_bounds()[3])/2
  for j,ob in enumerate(f):
   near=[a for a in s if min(range(len(f)),key=lambda k:abs(y(f[k])-y(a)))==j]
   n+=1
   yield n,i+1,ob,near
  pg.close()


def prints(fn):
 def digest(o):
  ar=np.array(o.get_bitmap().to_pil().convert('RGB'))
  return hashlib.sha256(str(ar.shape).encode()+ar.tobytes()).hexdigest()
 doc=pdf.PdfDocument(str(fn))
 rows=[[i,j,digest(ob),' '.join(sorted(digest(a)for a in near))]for i,j,ob,near in objects(doc)]
 assert len(rows)==2209 and [r[1]for r in rows]==[int(t[2])for t in read('proposal.tsv')]
 return rows

if __name__=='__main__':
 p1,n5319=map(Path,sys.argv[1:])
 assert hashlib.sha256(p1.read_bytes()).hexdigest()==next(r[-1] for r in read('sources4.tsv')if r[0]=='P1')
 for u,b in outlines(p1).items():print(u,len(b),hashlib.sha256(b).hexdigest())
 put('contexts6.tsv','底本 检索串 总见次 起点 末点 前一形 后一形',examine(p1))
 arr=prints(n5319)
 put('print6.tsv','提案号 页 规范字栏图像哈希 取样栏对象哈希',arr)
 groups=collections.defaultdict(list)
 for i,_,h,_ in arr:groups[h].append(i)
 print('identical printed bitmaps', [g for g in groups.values() if len(g)>1])
