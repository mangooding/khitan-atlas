"""Cross-check table dimensions, evidence links, counts and web data in this edition."""
import csv
import json
import re
from PIL import Image
import pypdfium2 as pdfium
from build import read, A, DATA, ROOT, COUNTS

for f in DATA.glob('*.tsv'):
    with f.open(encoding='utf-8') as stream:
        arr=list(csv.reader(stream,delimiter='\t'))
        assert len({len(row) for row in arr})==1,f.name

k=read('khitan.tsv')
h=read('cover_cells.tsv')
idx={r[0] for r in k+h}
assert len(idx)==731
assert [sum(r[0].startswith('K%02d.'%n) for r in k) for n in range(1,19)]==COUNTS
assert sum(bool(r[2]) for r in k)==201 and len(read('gloss.tsv'))==192
assert len(read('groups.tsv'))==201 and sum(r[4]=='复核' for r in k)==217
assert len(read('cover_notes.tsv'))==31 and len(read('claims.tsv'))==45
assert sum(r[5]=='C' for r in h)==1
assert all(r[0] in idx for r in read('cover_notes.tsv'))
for r in read('claims.tsv'):
    assert 1<=int(r[2])<=int(r[3])<=COUNTS[int(r[1][1:])-1]
for r in read('cases.tsv'):
    for part in r[2].split():
        start,_,stop=part.partition('-')
        assert start in idx and (not stop or start[:4]+stop in idx),part
assert all(r[8].startswith('https://') and re.fullmatch('[0-9a-f]{64}',r[9]) for r in read('sources.tsv'))
for rows,st in [(k,5),(h,6)]:
    for row in rows:
        x,y,r,b=map(int,row[st:st+4])
        assert 0<=x<r<=8600 and 0<=y<b<=6082
sp=Image.open(A/'forms.png')
assert sp.size==(3072,2208)
for i in range(len(k+h)):
    x,y=i%32*96,i//32*96
    assert sp.crop((x,y,x+96,y+96)).getextrema()==(0,255),i
assert Image.open(A/'boundaries.png').size==(1392,298)
assert sum(int(r[1]) for r in read('date_histogram.tsv'))==43725
assert [r for r in read('date_candidates.tsv') if r[0]=='8']==[['8','K11.19','K11.20 K11.25 K11.30']]
assert all(r[-1]=='K11.19' and r[4]=='1' for r in read('sensitivity.tsv') if r[2]=='全比')
assert len(read('runs.tsv'))==25
v=read('visual.tsv')
assert len(v)==50 and sum(a[4]==b[4]=='1' for a,b in zip(v[::2],v[1::2]))==6
assert v[4][4]=='116' and v[9][4]=='288'
assert [r[0] for r in read('calendar.tsv') if r[18]=='月干不合']==['K05.03–14']
assert read('calendar.tsv')[-1][12:14]==['1090-01-28','1090-02-03']
data=json.loads((A/'edition.js').read_text(encoding='utf-8').split('=',1)[1].strip().removesuffix(';'))
assert all(data[t]==read(t+'.tsv') for t in data)
assert {'khitan','cover_cells','cases','a06','errata','visual','calendar','claims','sources'}<=data.keys()
# Read each page once and release its glyph resources before opening the next.
pages=[]
with pdfium.PdfDocument(str(ROOT/'paper'/'xiao-xiaozhong.pdf'))as pdf:
    assert len(pdf)==339 and '万彬' in pdf.get_metadata_value('Title')
    for page in pdf:
        layer=page.get_textpage()
        pages.append(layer.get_text_bounded())
        layer.close()
        page.close()
assert all(len(text)>550 or (i==273 and len(''.join(text.split()))>=490) for i,text in enumerate(pages,1))
# Second edition. Validate the frozen inputs and every serialized table.
from collections import Counter
from revisit import grouping, locations

review=json.loads((A/'revisit.js').read_text(encoding='utf-8').split('=',1)[1].strip().removesuffix(';'))
assert all(review[t]==read(t+'.tsv') for t in review)
assert set(review)==set('frames unnoted parallels further retest parts sounds revisions contexts before045'.split())
for tag,size in [('frames',501),('unnoted',300),('parallels',72),('further',11),
                 ('retest',50),('parts',84),('sounds',12),('revisions',16),('before045',12)]:
    assert len(review[tag])==size,tag
assert [r[0] for r in review['unnoted']]==[r[0] for r in k if not r[2]]
assert Counter(r[5] for r in review['unnoted'])=={'内比':139,'外比':34,'旧说':84,'待考':43}
assert Counter(r[3] for r in review['frames'])=={'':284,'可分':69,'存疑':148}
assert sum(r[2]=='重划' for r in review['frames'])==18
assert sum(r[2]=='微调' for r in review['frames'])==141
assert len(set(r[4] for r in review['frames'] if r[3]))==217
assert len(read('segments.tsv'))==len(set(r[2] for r in review['unnoted']))==124
assert sum(int(r[12])>=2 for r in review['unnoted'])==103
assert sum(r[12]=='0' for r in review['unnoted'])==77
assert len({r[0] for r in review['parallels']})==72
for r in review['further']:
    assert r[8].startswith('https://') and (re.fullmatch('[a-f0-9]{64}',r[9]) or r[0] in ('H16','CAL'))
for r in review['parallels']:
    assert all(u.startswith('https://') for u in r[6].split()) and r[6]
    assert grouping(r[1])
for r in review['revisions']+review['sounds']:
    assert grouping(r[0])
for r in read('segments.tsv'):
    assert locations(r[1])
    for t in re.findall(r'K\d\d\.\d\d',' '.join(r)):
        assert t in idx,t
sp2=Image.open(A/'revised.png')
assert sp2.size==(3072,3072)
for i in range(1002):
    x,y=i%32*96,i//32*96
    assert sp2.crop((x,y,x+96,y+96)).getextrema()==(0,255),i
v=review['retest']
wins=lambda n:{a[0] for a,b in zip(v[::2],v[1::2]) if a[n]==b[n]=='1'}
assert list(map(lambda n:len(wins(n)),[4,9,13]))==[6,5,4]
assert wins(9)&wins(13)=={'K06.14','K07.01'}
for src in ['Y57','N25']:
    top={r[0] for r in review['parts'] if r[1]=='下' and r[3]==src and r[4]=='0.3750' and int(r[7])<4}
    assert top=={'K06.13','K07.24','K10.12'}
assert {r[0] for r in review['before045'] if r[2]!='G130' and r[2]!=r[5] and r[2]!=r[8]}=={'K08.10','K15.12'}
assert [r[2:6] for r in read('regroup.tsv')]==[['25',n,'4','2'] for n in ['8','7','9','8']]
assert '四种排法' in ''.join(pages[12].split())

# Third edition. Keep the previous edition's sets independent of new judgements.
critical=json.loads((A/'critical.js').read_text(encoding='utf8').split('=',1)[1].strip().removesuffix(';'))
assert set(critical)==set('third_frames focus witness3 sources3 lexicon reading eleven alignment'.split())
assert all(read(t+'.tsv')==rs for t,rs in critical.items())
assert len(critical['reading'])==93
assert [i for r in critical['reading'] for i in grouping(r[0])]==list(range(501))
pending={r[0] for r in review['unnoted'] if r[5]=='待考'}
once={r[0] for r in review['unnoted'] if r[9]=='0'}
doubt={r[0] for r in review['frames'] if r[3]=='存疑'}
assert [len(t) for t in (pending,once,pending&once,pending&once&doubt,pending|once|doubt)]==[43,77,27,12,214]
focus=critical['focus']
assert len(focus)==len(pending|once)==93 and {r[0] for r in focus}==pending|once
for i,t in enumerate((pending,once,doubt),2):
    assert {r[0] for r in focus if r[i]}==t&(pending|once)
for t,counts in [(pending,[4,21,10,1,7]),(once,[12,26,15,2,22]),(pending|once,[14,36,19,2,22])]:
    assert Counter(r[5] for r in focus if r[0] in t)==dict(zip('释候 形校 句位 歧分 悬置'.split(),counts))
assert sum(bool(r[9]) for r in focus if r[3])==23
assert {r[0] for r in focus if r[2] and r[5]=='释候'}=={'K03.12','K05.21','K08.07','K08.08'}
notes=read('review148.tsv')
assert len(notes)==len(doubt)==148 and {r[0] for r in notes}==doubt
assert Counter(r[1] for r in notes)=={'可分':77,'残损':46,'连笔':14,'异录':11}
frames3=critical['third_frames']
assert [r[0] for r in frames3]==[r[0] for r in k]
assert {tuple(r[:3]) for r in frames3 if r[1]}==set(map(tuple,notes))
shifted={r[0] for r in frames3 if r[3:5]!=['0','0']}
assert len(read('shifts.tsv'))==38 and len(shifted)==67 and len(shifted&doubt)==40
assert len(critical['witness3'])==43 and len(critical['lexicon'])==22
for r in critical['witness3']+critical['lexicon']:
    assert grouping(r[1]),r[0]
for r in critical['witness3']:
    assert r[6] and all(u.startswith('https://') for u in r[6].split()),r[0]
assert len(critical['sources3'])==9
for r in critical['sources3']:
    assert r[8].startswith('https://') and re.fullmatch('[a-f0-9]{64}',r[9]),r[0]
assert Counter(r[1] for r in read('type_runs.tsv') if r[0]=='0.90')=={'行内':25,'连行':27}
assert [r[1:] for r in critical['eleven']]==[['414','81735','1','K04.07~K07.25']]*5
eight=read('eight.tsv')
assert len(eight)==112
again=[r for r in eight if 'K16.01' in r[-1]]
assert len(again)==4 and all(r[1:3]==['2','2'] for r in again)
sp3=Image.open(A/'third.png')
assert sp3.size==(3072,1536)
for i,r in enumerate(frames3):
    x,y=i%32*96,i//32*96
    box=(x,y,x+96,y+96)
    tile=sp3.crop(box)
    assert tile.getextrema()==(0,255),r[0]
    if r[0] not in shifted:
        assert tile.tobytes()==sp2.crop(box).tobytes(),r[0]

# Fourth collation. Rejoin the samples and the evidence using the previous ids.
four=json.loads((A/'fourth.js').read_text(encoding='utf8').split('=',1)[1].strip().removesuffix(';'))
assert set(four)==set('witness4 sources4 review4 marks4 cuts4 reading4 cases4 masks4 zhun4 blind4'.split())
assert all(read(t+'.tsv')==rs for t,rs in four.items())
assert len(four['reading4'])==99
assert [i for r in four['reading4'] for i in grouping(r[0])]==list(range(501))
cases4=four['cases4']
assert len(cases4)==43 and {r[0] for r in cases4}==pending
assert Counter(r[3] for r in cases4)=={'形校':17,'句位':15,'释候':6,'未定':4,'歧分':1}
assert {r[0] for r in cases4 if r[2]=='悬置'}=={r[0] for r in focus if r[2] and r[5]=='悬置'}
assert Counter(r[3] for r in cases4 if r[2]=='悬置')=={'释候':1,'句位':2,'未定':4}
orig4=[r[0] for r in frames3 if r[1] and r[1]!='可分']
for name in ['review4','marks4']:
    assert [r[0] for r in four[name]]==orig4
assert len(orig4)==71
assert Counter(r[1] for r in four['review4'])=={'暂取':26,'相连':15,'残缺':25,'试切':5}
edges=four['cuts4']
assert Counter(r[0] for r in edges)=={'Y57':3,'N25':3}
assert set(orig4)&{k4 for r in edges for k4 in r[1:3]}=={r[0] for r in four['review4'] if r[1]=='试切'}
sp4=Image.open(A/'strips.png')
assert sp4.size==(1536,2304)
for i,r in enumerate(four['marks4']):
    for j in range(2):
        high,low=map(int,r[1+2*j:3+2*j])
        assert 0<high<low<192
        n=2*i+j
        x,y=n%12*128,n//12*192
        assert sp4.crop((x,y+high,x+128,y+low)).getextrema()==(0,255)
assert [r[0] for r in four['witness4']]==[f'W{i:02}' for i in range(1,43)]
for r in four['witness4']:
    assert grouping(r[1]) and all(url.startswith('https://') for url in r[-1].split()) and r[-1]
assert len(four['sources4'])==6
for r in four['sources4']:
    assert r[8].startswith('https://') and (re.fullmatch('[a-f0-9]{64}',r[9]) or (r[0]=='P3' and not r[9]))
assert len(four['masks4'])==40
assert {r[0]:int(r[5]) for r in four['masks4'] if r[1]=='4'}=={'Y2':8,'Y3':4,'N2':7,'A06':1}
assert len(four['blind4'])==36
for r in four['blind4']:
    if r[0] in ('八位','后七','两处排行'):
        assert r[6]==r[9]==r[12]=='1'
    if r[0]=='八位':
        assert r[5]=='0.4524' and r[11]=='0.5235'
assert len(four['zhun4'])==22
for r in four['zhun4']:
    assert int(r[3])==len(r[4].split())
assert [r[3] for r in four['zhun4'][:5]]==['1','1','2','2','9']
assert [r[4] for r in four['zhun4'] if r[1]=='佗样丙样']==['Z04.07 Z06.24']
assert all(k4 in ''.join(pages[n-1].split()) for k4,n in [('诸男孩',23),('第三日',24),('在北',25),('0.346',26),('K16.01',27),('K13.07',28),('1394',29)])

from edges5 import analyse
from atlas import features
def js5(name):
    text=(A/(name+'.js')).read_text(encoding='utf8').strip()
    return json.loads(text.split('=',1)[1].rstrip(';'))
fifth=js5('fifth')
for key,arr in fifth.items():assert read(key+'.tsv')==arr,key
assert [r[0] for r in fifth['review5']]==[r[0] for r in four['review4']if r[1]!='暂取']
assert len(fifth['review5'])==45 and len(fifth['edges5'])==558
assert [[str(x) for x in r]for r in analyse()]==fifth['edges5']
assert [r[0]for r in fifth['reading5']]==[r[0] for r in four['reading4']]
assert len(fifth['cases5'])==8 and sum(r[1]=='原悬置'for r in fifth['cases5'])==4
assert len(fifth['witness5'])==32
for w in fifth['witness5']:
    assert grouping(w[1]) and all(u.startswith('https://')for u in w[-1].split())
s5=read('sweep5.tsv')
assert len(s5)==49 and not any(row[3]=='1'for row in s5)
for src,nn in [('Y57',30),('N25',17)]:
    assert len([r for r in s5 if r[0]==src and r[1]!='旧框'])==nn
assert [int(r[1])for r in read('zhun5.tsv')]==[27,16,1,0,0,2,4,3,0,1,2,2,2,1,1,1,1,0,0,1]
assert len(read('probe5.tsv'))==72
large=js5('largeData')
assert large.pop('bits')==features()
for key,arr in large.items():assert read(key+'.tsv')==arr,key
pr=large['proposal']
assert [int(r[0])for r in pr]==list(range(1,2210))
assert len(set(r[1]for r in pr))==2209
assert [sum(bool(r[j]) for r in pr)for j in (3,4,5)]==[2207,170,111]
assert pr[230][4:]==['ʧau','百'] and pr[1575][4:]==['pe','借词 · 百']
assert len(large['liuwang'])==189
for r in large['liuwang']:assert all(0xe000<=int(j,16)<=0xe5bc for j in r[1].split())
sm=read('small.tsv')
assert len(sm)==477 and sm==js5('small')
for r in fifth['codes5']:
    assert ''.join(chr(int(c[2:],16))for c in r[1].split())==r[2]
    for code,no in zip(r[1].split(),r[3].split(),strict=True):
        assert ('N4725R-'+no.zfill(3)) in next(t[4]for t in sm if t[0]==code)
for n,word in enumerate(['四个男孩','次妻','诸事','可以读','木牍','四十五格','构形回推'],29):
    assert word in ''.join(pages[n].split()),(n+1,word)
from collections import Counter
from seams6 import tests
six=js5('sixth')
for tab,arr in six.items():
    assert read(tab+'.tsv')==arr,tab
assert [r[0] for r in six['review6']]==[r[0] for r in fifth['review5'] if r[1]in ('石缘','缺笔','粘连','分侧看')]
assert Counter(r[1] for r in six['review6'])=={'暂界':4,'缺笔':10,'石缘':13,'相接':13,'分侧':1}
assert [[str(x)for x in row]for row in tests()]==six['seams6']
assert len(six['seams6'])==284
for r in six['seams6']:
    path=list(map(int,r[12].split(',')))
    assert len(path)==96 and max(map(abs,path))<=int(r[5])
    assert all(abs(a-b)<=1 for a,b in zip(path,path[1:]))
assert [i for r in six['reading6'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in six['reading6'])==11
assert sum('未译'in r[2] for r in six['reading6'])==7
assert [r[0]for r in six['cases6']if r[1]=='原悬置']==['K09.17','K09.18','K11.12','K16.16']
assert len(six['witness6'])==len(set(r[0]for r in six['witness6']))==30
for r in six['witness6']:
    assert grouping(r[1]) and r[-1] and all(u.startswith('https://')for u in r[-1].split())
for r in six['sources6']:
    assert re.fullmatch('[a-f0-9]{64}',r[-1]) and r[-2].startswith('https://')
for n,x,_ in six['links6']:
    assert 1<=int(n)<=2209 and 0xe000<=int(x,16)<=0xe5bc
assert len(six['links6'])==139
assert len(six['kane6'])==151
for j,n,page,sound in six['kane6']:
    assert 1<=int(j)<=189 and 177<=int(page)<=182 and sound
labels=idx|{'N'+r[0] for r in pr}|{f'{x:04X}'for x in range(0xe000,0xe5bd)}
assert all(r[0]in labels for r in six['gloss6'])
assert len(six['gloss6'])==len(set(r[0]for r in six['gloss6']))==170
assert sum(r[0].startswith('K') and bool(r[2]) for r in six['gloss6'])==71
assert sum(r[0].startswith('N') and bool(r[1]) and not pr[int(r[0][1:])-1][5] for r in six['gloss6'])==23
added={r[0]:r for r in six['suppsmall']}
assert len(six['suppsmall'])==len(added)==280 and added.keys()<={r[0]for r in sm}
for c,count,more in [(1,311,2),(2,102,24)]:
    assert sum(bool(r[c+4])for r in sm)+more==count
    assert sum(not r[c+4] and bool(added.get(r[0],['']*3)[c]) for r in sm)==more
ct=read('contexts6.tsv')
for query in set(r[1]for r in ct):
    matches=[r for r in ct if r[1]==query]
    assert all(int(r[2])==sum(t[3]!='—' for t in matches)for r in matches)
for query,count in [('E49C E153',2),('E49C E846',0),('E49C E5FE E238 E157',0),('E157',8),('G053 G021 G045',4),('G052 G069 G068 G070',2)]:
    assert [int(r[2])for r in ct if r[1]==query]==[count]*max(1,count)
bitmap=read('print6.tsv')
assert len(bitmap)==2209 and len({r[2]for r in bitmap})==2208
assert bitmap[237][2]==bitmap[2068][2] and bitmap[237][3]!=bitmap[2068][3]
for i,word in enumerate(['诸年','父','永清','十七日','E157','二十四列'],36):
    assert word in ''.join(pages[i].split()),i+1
from patterns7 import tests7
seven=js5('seventh')
for field,records in seven.items():
    assert read(field+'.tsv')==records,field
for field,(_,records) in tests7().items():
    assert read(field+'.tsv')==[list(map(str,r))for r in records],field
masked=read('masks7.tsv')
a1=[r for r in masked if r[1]=='1']
unique=[r for r in a1 if len(set(r[4].split()))==1]
assert (len(a1),sum(r[-1]=='是'for r in a1),len(unique),sum(r[-1]=='否'for r in unique))==(99,69,82,21)
assert Counter(r[1]for r in masked)=={'1':99,'2':20,'3':4}
assert Counter(sum(v!='—'for v in r[8:])for r in read('forks7.tsv'))=={0:46,1:36,2:24}
dt=read('dates7.tsv')
vals=[r[-1]for r in dt]
assert vals[:3]==vals[3:6]==['五年','十二月','廿五日']
assert vals[6:9]==['三年','三月','廿六日'] and vals[9:12]==['三年','正月','廿六日']
assert len(seven['reading7'])==99
assert [j for r in seven['reading7']for j in grouping(r[0])]==list(range(501))
assert Counter(r[1] for r in seven['cases7'])=={'原悬置':4,'旧空框':11,'未译段':7}
focus=[j for r in seven['cases7']for j in grouping(r[0])]
assert len(set(focus))==len(focus)==49
assert [r[0]for r in a1 if grouping(r[0])[0]in focus]==['K15.16']
empties={r[0] for r in seven['cases7']if r[1]=='旧空框'}
for old,new in zip(six['reading6'],seven['reading7']):
    assert old[0]==new[0]
    assert old[2].count('□')==new[2].count('□')==sum(k[j][0]in empties for j in grouping(new[0]))
    if old[0]=='K14.14-16':assert '蒲速里'not in new[2] and '撤回'in new[2]
    if old[0]=='K14.25-29':assert all(w in new[2]for w in ('蒲速里','蒲速斡'))
assert sum('未译'in r[2]for r in seven['reading7'])==6
assert [r[0]for r in seven['review7']]==[r[0]for r in six['review6']if r[1]!='暂界']
assert len(seven['review7'])==37
closed={r[0]for r in seven['review7'] if r[1]=='暂界'}
assert closed=={'K04.31','K04.32','K17.05'}
edges={(r[0],r[1],r[2]):r for r in seven['zones7']}
assert len(edges)==148
for r in edges.values():
    seq=list(map(int,r[-1].split(',')))
    assert len(seq)==2*int(r[5])+1 and min(seq)==sum(map(int,r[10:13]))
    assert seq[int(r[5])]==sum(map(int,r[7:10]))
    assert [str(t-int(r[5]))for t,n in enumerate(seq)if not n]==([]if r[13]=='—'else r[13].split())
for pos,side,y1,y2,which in seven['limits7']:
    for ver,y in [('Y57',y1),('N25',y2)]:
        edge=edges[pos,ver,side]
        assert str(int(y)-int(edge[3]))in edge[13].split()
    assert (pos in closed)==(which=='暂界')
assert len(seven['limits7'])==8
assert len(set(r[0]for r in seven['witness7']))==len(seven['witness7'])==44
for r in seven['witness7']:
    assert grouping(r[1]) and r[-1] and all(u.startswith('https://')for u in r[-1].split())
assert len({r[0]for r in seven['sources7']})==19
for r in seven['sources7']:
    assert re.fullmatch('[a-f0-9]{64}',r[-1]) and r[-2].startswith('https://')
assert len(seven['gloss7'])==len({r[0]for r in seven['gloss7']})==27
assert all(r[0] in labels for r in seven['gloss7'])
more7={r[0]:r for r in seven['small7']}
assert len(more7)==len(seven['small7'])==87 and more7.keys()<={r[0]for r in sm}
for col,number,subtotal,fill in [(1,334,84,23),(2,133,36,31)]:
    assert sum(bool(r[col])for r in more7.values())==subtotal
    known={r[0]for r in sm if r[col+4] or added.get(r[0],['']*3)[col]}
    newcodes={code for code,r in more7.items()if r[col]}
    assert (len(newcodes-known),len(known|newcodes))==(fill,number)
samples=seven['sample7']
assert len(samples)==len({r[0]for r in samples})==1227
for n,o,part,page,source,entry,delta in samples:
    assert abs(int(n)-int(o))<50 and len(entry)==int(pr[int(n)-1][3]) and float(delta)<=3
assert Counter(r[-1]for r in seven['trace7'])=={'取样相合':42,'行异':1,'待查':10}
positions=set()
for r in seven['trace7']:
    assert r[5] in idx
    assert r[-1]==('待查'if float(r[6])<.8 else '行异' if int(r[5][1:3])!=int(r[4])else '取样相合')
    if r[-1]=='取样相合':positions.add(r[5])
assert len(positions)==35
for j,w in enumerate(['以诸号','右下','蒲速斡','两个谷样','679','悬字','葬日','0.9482','三百三十四'],42):
    assert w in ''.join(pages[j].split()),(j+1,w)
from analysis8 import masks8,types
from gaps8 import run as gaptest
eight=js5('eighth')
for field,rows in eight.items():
    assert rows==read(field+'.tsv'),field
assert [r[0]for r in eight['reading8']]==[r[0]for r in seven['reading7']]
assert sum('未译'in r[2]for r in eight['reading8'])==6
assert sum(r[2].count('□')for r in eight['reading8'])==11
assert [r[0]for r in eight['cases8']]==[r[0]for r in seven['cases7']if r[0]!='K14.25-29']
assert Counter(r[1]for r in eight['cases8'])=={'原悬置':4,'旧空框':11,'未译段':6}
focus8={read('khitan.tsv')[i][0]for r in eight['cases8']for i in grouping(r[0])}
assert len(focus8)==44
assert [r[0]for r in eight['review8']]==[r[0]for r in seven['review7']if r[1]!='暂界']
assert len(eight['review8'])==34 and len(eight['lanes8'])==168
through=[]
for k,basis,values,note in eight['review8']:
    rows=[r for r in eight['lanes8']if r[0]==k]
    assert len(rows)==4 and len(note)>=20
    through.append(sum(r[6]=='0'for r in rows))
    assert (basis=='暂界')==all(s=='0'for r in rows for s in r[6:10])
for r in eight['lanes8']:
    path=list(map(int,r[-1].split(',')))
    assert len(path)==int(r[5]) and (min(path),max(path))==(int(r[10]),int(r[11]))
    assert all(abs(x-y)<=1 for x,y in zip(path,path[1:]))
assert Counter(through)=={4:4,3:7,2:6,1:8,0:9}
assert {r[0]for r in eight['review8'] if r[1]=='暂界'}=={'K01.13','K01.14','K01.25'}
assert len(eight['sources8'])==len(set(r[0]for r in eight['sources8']))==23
for r in eight['sources8']:
    assert len(r)==10 and re.fullmatch('[a-f0-9]{64}',r[-1]) and r[-2].startswith('https://')
assert len(eight['witness8'])==len({r[0]for r in eight['witness8']})==58
for r in eight['witness8']:
    assert len(r)==7 and r[-1].startswith('http') and all(grouping(s)for s in r[1].split()),r[:2]
assert len(eight['gloss8'])==len(set(r[0]for r in eight['gloss8']))==60
assert all(r[0]in labels and len(r)==5 for r in eight['gloss8'])
assert sum(bool(r[2])for r in eight['gloss8'])==44
assert len(eight['small8'])==len({r[0]for r in eight['small8']})==56
assert {r[0]for r in eight['small8']} <= {r[0]for r in sm}
for col,total,count,fill in [(1,349,52,15),(2,167,36,34)]:
    known={r[0]for r in sm if r[col+4]}|{r[0]for n in ['suppsmall','small7']for r in read(n+'.tsv')if r[col]}
    newcodes={r[0]for r in eight['small8']if r[col]}
    assert (len(known|newcodes),len(newcodes),len(newcodes-known))==(total,count,fill)
assert Counter(r[2]for r in eight['family8'])=={'伸足':11,'直足':6,'点列':2}
assert Counter(r[2]for r in eight['family8']if r[5]=='子')=={'伸足':7}
assert types=={r[0]:r[2]for r in eight['family8']}
for field,(_,records)in masks8().items():
    assert read(field+'.tsv')==[list(map(str,r))for r in records]
mm=read('masks8.tsv')
assert len(mm)==798
for scheme,nums in [('初编',(99,69,109,74)),('分足',(98,69,108,74)),('对排',(108,79,120,86))]:
    vals=[]
    for mode in ['同行','连读']:
        t=[r for r in mm if r[:2]==[scheme,mode]and r[3]=='1']
        vals.extend([len(t),sum(r[7]=='是'for r in t)])
    assert tuple(vals)==nums
for scheme,nums in [('初编',(2,0)),('对排',(12,10))]:
    t=[r for r in mm if r[:2]==[scheme,'连读'] and r[3]=='1' and r[2]in focus8]
    assert (len(t),sum(r[7]=='是'for r in t))==nums
    assert all(len(r[5].split())==1 for r in t if r[7]=='是')
assert read('gaps8.tsv')==[list(map(str,r))for r in gaptest()]
zzz=read('zhun8.tsv')
assert len(zzz)==246 and len(set(r[1]for r in zzz))==21
assert Counter(r[3]for r in zzz if r[1]=='E79D')['E4B7']==9
assert sum(r[1]=='E49C' and r[3]=='E600'for r in zzz)==1
assert len(read('templates8.tsv'))==150 and len(read('pairs8.tsv'))==3810
assert len(read('samples8.tsv'))==53 and len(read('refine8.tsv'))==12 and len(read('sweep8.tsv'))==10
assert len(read('paper8.tsv'))==501 and read('paper8.tsv')[0][1]=='K11.20'
for w in ('46','48','50'):
    scores=[r for r in read('plates8.tsv')if r[5]==w]
    assert len(scores)==9 and max(scores,key=lambda r:float(r[2]))[0]=='10'
assert Counter(r[-1]for r in eight['verdicts8'])=={'同行':51,'异行':1,'异碑':1}
assert len({r[5] for r in eight['verdicts8'] if r[5]in idx})==44
assert [r[:2]for r in eight['verdicts8']]==[r[:2]for r in seven['trace7']]
for i,word in enumerate(['0.9801','己巳','等州','指示词','号接封辞','伸足','直足川','补药','丁、寺','632'],51):
    assert word in ''.join(pages[i].split()),(i+1,word)
nine=js5('ninth')
for key,arr in nine.items():
    assert read(key+'.tsv')==arr,key
assert [s[0]for s in nine['reading9']]==[s[0]for s in eight['reading8']]
assert [i for s in nine['reading9']for i in grouping(s[0])]==list(range(501))
assert sum('未译'in r[2]for r in nine['reading9'])==6
assert sum(r[2].count('□')for r in nine['reading9'])==11
assert [r[:2]for r in nine['cases9']]==[r[:2]for r in eight['cases8']]
assert {read('khitan.tsv')[i][0]for r in nine['cases9']for i in grouping(r[0])}==focus8
assert [r[0]for r in nine['review9']]==[r[0]for r in eight['review8']if r[1]!='暂界']
assert [r[0]for r in nine['review9']if r[1]=='暂界']==['K14.01']
assert len(nine['routes9'])==164
assert Counter(len(r)for r in nine['routes9'])=={10:164}
assert [k for k,*_ in nine['review9']if sum(r[0]==k and r[6]=='1111'for r in nine['routes9'])==4]==['K03.26','K14.01','K18.11']
bars=read('bars9.tsv')
assert len(bars)==180
for col,values in [(9,[15,15,15,0]),(11,[15,12,15,0])]:
    assert [sum(int(r[col])for r in bars if r[:2]==[k,b]and r[4]=='2')for k in ('K04.13','K08.01')for b in ('Y57','N25')]==values
assert all(r[9]=='0'for r in bars if r[4]!='2')
join=read('join9.tsv')
assert len(join)==24
assert [r[10:12]for r in join if r[8]=='76'and r[9]in ('89','105')]==[['4135','4137'],['629','633'],['3152','3154'],['—','—']]
for r in join:
    pts=[tuple(map(int,p.split(',')))for p in r[-1].split()]
    assert all(abs(x-u)+abs(y-v)==1 for (x,y),(u,v) in zip(pts,pts[1:]))
assert len(nine['sources9'])==20
for r in nine['sources9']:
    assert len(r)==10 and re.fullmatch('[a-f0-9]{64}',r[-1]) and r[-2].startswith('https://'),r[0]
assert len(nine['witness9'])==len({r[0]for r in nine['witness9']})==56
for r in nine['witness9']:
    assert len(r)==7 and all(u.startswith('https://')for u in r[-1].split())and all(grouping(s)for s in r[1].split()),r[:2]
assert len(nine['gloss9'])==len({r[0]for r in nine['gloss9']})==35
assert all(r[0]in labels and len(r)==5 for r in nine['gloss9'])
assert sum(bool(r[2])for r in nine['gloss9'])==18
assert len(nine['small9'])==len({r[0]for r in nine['small9']})==91
assert {r[0]for r in nine['small9']} <= {r[0]for r in sm}
for col,total,fill in [(1,353,4),(2,213,46)]:
    known={r[0]for r in sm if r[col+4]}|{r[0]for n in ['suppsmall','small7','small8']for r in read(n+'.tsv')if r[col]}
    newcodes={r[0]for r in nine['small9']if r[col]}
    assert (len(known|newcodes),len(newcodes),len(newcodes-known))==(total,79,fill)
from ablate9 import mask,transfer
mask9=read('ablate9.tsv')
assert len(mask9)==8016 and mask9==[list(map(str,r))for r in mask()]
for tag,singles,gaps,doubles in [('初号',66,390,22),('分形',66,391,22),('对排',78,379,26),('异足',74,381,26)]:
    sub=[r for r in mask9 if r[0]==tag and r[2]==r[3]=='1']
    assert sum(r[6]=='同形'for r in sub)==singles and sum(r[6]=='无例'for r in sub)==gaps
    assert sum(r[8]=='同形'for r in sub)==66
    assert sum(r[0]==tag and r[2]==r[3]=='2'and r[6]=='同形'for r in mask9)==doubles
z9=read('zhun9.tsv')
assert len(z9)==101
assert sum(r[3]=='E3CF'for r in z9)==26
assert Counter(r[4]for r in z9 if r[3]=='E4B7')=={'E3CF':11}
assert sum(r[3]=='E79D'for r in z9)==18
assert sum(r[3]=='E5E3'for r in z9)==19 and all(r[4]not in ['E3CF','E7B1']for r in z9 if r[3]=='E5E3')
assert [r[0]for r in z9 if r[3:5]==['E3CF','E4F1']]==['Z11.26','Z12.23','Z25.03']
assert read('orientation9.tsv')==transfer(z9)
assert Counter(r[4]for r in transfer(z9))=={'前':7,'不判':4}
reg9=read('register9.tsv')
assert len(reg9)==2447 and len({r[0]for r in reg9})==2205 and sum(r[7]=='跨页'for r in reg9)==177
assert len({tuple(r[:2])for r in reg9})==2447 and all(r[9]for r in reg9)
assert len(nine['links9'])==1823 and len({r[0]for r in nine['links9']})==1816
assert all('N'+r[0]in labels for r in nine['links9'])
assert len(nine['tied9'])==57
entries9=nine['links9']+nine['tied9']
assert len({tuple(r[:2])for r in entries9})==1851
assert len({r[0]for r in entries9})==1843
assert len({r[0]for r in entries9}-{r[0]for r in read('sample7.tsv')})==616
assert [r[4]for r in nine['tied9']if r[0]=='2188'and r[3]=='2214']==['1','2']
errata=read('errata9.tsv')
assert len(errata)==24 and sum(r[4]=='拟校'for r in errata)==10
assert all(r[5]in {v[0]for v in nine['witness9']}for r in errata)
assert len(read('survey9.tsv'))==2447 and len(read('peaks9.tsv'))==3021
assert sum(float(r[7])>=.92 for r in read('peaks9.tsv'))==569
assert Counter(r[-1]for r in nine['verdicts9'])=={'同行':53,'异行':1,'异碑':1}
assert len({r[5] for r in nine['verdicts9'] if r[5]in idx})==46
assert {r[0]for r in nine['verdicts9']}-{r[0]for r in eight['verdicts8']}=={'565','1089'}
assert Counter(len(r[0].split())for r in read('twins9.tsv'))=={2:27,3:1}
assert {r[0]for r in read('twins9.tsv')if r[3]=='2'}=={'2034.1 2035.1','2214.1 2214.2'}
assert [max(float(r[6])for r in read('qi9.tsv')if r[0]==x)for x in ['845','812']]==[.96187,.70613]
for i,word in enumerate(['九字','E4B7','诸城','4135','直足','8016','十一处','0.962','二十九位'],61):
    assert word in ''.join(pages[i].split()),(i+1,word)
ten=js5('tenth')
for key,arr in ten.items():
    assert read(key+'.tsv')==arr,key
assert [s[0]for s in ten['reading10']]==[s[0]for s in nine['reading9']]
assert [i for s in ten['reading10']for i in grouping(s[0])]==list(range(501))
assert sum('未译'in r[2]for r in ten['reading10'])==6
assert sum(r[2].count('□')for r in ten['reading10'])==11
assert [r[:2]for r in ten['cases10']]==[r[:2]for r in nine['cases9']]
assert next(r[3]for r in ten['cases10']if r[0]=='K11.14-18')=='G146 G117｜G147 G037 G046'
assert next(r[2]for r in ten['reading10']if r[0]=='K11.14-18').startswith('〔方、土〕｜〔高、')
assert [r[0]for r in ten['review10']]==[r[0]for r in nine['review9']if r[1]!='暂界']
assert [r[0]for r in ten['review10']if r[1]=='暂界']==['K18.07','K18.08']
assert len(ten['local10'])==240
joint=read('joint10.tsv')
assert len(joint)==720
for r in joint:
    pts=[tuple(map(int,p.split(',')))for p in r[-1].split()]
    assert all(abs(x-u)+abs(y-v)==1 for (x,y),(u,v) in zip(pts,pts[1:]))
    assert all(int(r[7])<=y<=int(r[8])for x,y in pts)
    assert min(y for x,y in pts)==int(r[11])and max(y for x,y in pts)==int(r[12])
    if r[3] in {v[0]for v in ten['review10']}:
        other,=[t for t in joint if t[0]==r[3]and t[3]==r[0]and t[1]==r[1]and t[4:6]==r[4:6]]
        assert other[7:10]==r[7:10],r[:4]
for r in ten['local10']:
    assert min(int(r[5]),int(r[6]))-int(r[7])==int(r[8])
assert [r[0]for r in ten['review10']if min(int(v[-1])for v in ten['local10']if v[0]==r[0])>=0]==['K18.07','K18.08']
assert len(ten['witness10'])==len({r[0]for r in ten['witness10']})==45
for r in ten['witness10']:
    assert len(r)==7 and r[-1] and all(u.startswith('https://')for u in r[-1].split())and all(grouping(s)for s in r[1].split()),r[:2]
assert len(ten['sources10'])==24
for r in ten['sources10']:
    assert len(r)==10 and re.fullmatch('[a-f0-9]{64}',r[-1])and r[-2].startswith('https://'),r[0]
assert len(ten['gloss10'])==len({r[0]for r in ten['gloss10']})==41
assert all(r[0]in labels and len(r)==5 for r in ten['gloss10'])
assert sum(bool(r[2])for r in ten['gloss10'])==23
assert len(ten['small10'])==len({r[0]for r in ten['small10']})==81
assert {r[0]for r in ten['small10']} <= {r[0]for r in sm}
for col,total,fill,count in [(1,354,1,41),(2,273,60,60)]:
    known={r[0]for r in sm if r[col+4]}|{r[0]for n in ['suppsmall','small7','small8','small9']for r in read(n+'.tsv')if r[col]}
    newcodes={r[0]for r in ten['small10']if r[col]}
    assert (len(known|newcodes),len(newcodes),len(newcodes-known))==(total,count,fill)
rect=read('rect10.tsv')
assert len(rect)==1 and rect[0][1:6]==['E11E','E4B7','E3CF','E136','E45B']
trials=read('cloze10.tsv')
for key,cut,n,yes,no in [('準','撤窗',1322,11,4),('準','撤行',1322,9,3),('分形连读','撤窗',499,0,3),('分形连读','撤行',499,0,2)]:
    counts=Counter(r[-1]for r in trials if r[:2]==[key,cut])
    assert sum(counts.values())==n and counts['独中']==yes and counts['异形']==no
assert [int(r[2])for r in read('null10.tsv')if r[1]=='任一']==[9749,5625,5429]
assert len(read('compare10.tsv'))==1880 and sum(r[-1]=='异'for r in read('compare10.tsv'))==50
assert len(read('screen10.tsv'))==364 and len(ten['add10'])==221
assert all(float(r[8])>=.92 and float(r[9])<.85 and float(r[10])>=.70 and float(r[11])<.85 for r in ten['add10'])
assert len({r[2]for r in read('compare10.tsv')}|{r[0]for r in ten['add10']+ten['inner10']})==2068
assert len(read('nested10.tsv'))==5 and min(float(r[-1])for r in read('nested10.tsv'))>.986
assert len(read('errata10.tsv'))==15
for i,word in enumerate(['兄样','335','E136','三点巾','9749','261','多罗里本','111','1040'],70):
    assert word in ''.join(pages[i].split()),(i+1,word)

# Eleventh edition. Predictions are against transcription labels only.
xi=js5('eleventh')
for key,arr in xi.items():
    assert read(key+'.tsv')==arr,key
assert [s[0]for s in xi['reading11']]==[s[0]for s in ten['reading10']]
assert sum('未译'in r[2]for r in xi['reading11'])==6
assert sum(r[2].count('□')for r in xi['reading11'])==11
assert [r[:2]for r in xi['cases11']]==[r[:2]for r in ten['cases10']]
assert len(xi['witness11'])==len(set(r[0]for r in xi['witness11']))==54
assert all(len(r)==7 and r[-1].startswith('https://')for r in xi['witness11'])
assert len(xi['sources11'])==24
assert all(len(r)==10 and re.fullmatch('[a-f0-9]{64}',r[-1]) for r in xi['sources11'])
assert {r[0]for r in xi['review11']}=={r[0]for r in ten['review10']if r[1]!='暂界'}
paths=read('bridge11.tsv')
assert len(paths)==len({tuple(r[:6])for r in paths})==512
for r in paths:
    path=[tuple(map(int,k.split(',')))for k in r[11].split()]
    assert all(abs(a-c)+abs(b-d)==1 for (a,b),(c,d)in zip(path,path[1:]))
    assert min(int(r[6]),int(r[7]))==int(r[8])
    assert int(r[9])==len(r[10].split()) and set(r[10].split())<=set(r[11].split())
zero={k:sum(r[9]=='0'for r in paths if r[0]==k and r[4:6]==['原图','32'])for k,*_ in xi['review11']}
assert [k for k in zero if zero[k]==4]==['K13.14'] and Counter(zero.values())[3]==7
from hold11 import examples,output
assert [[str(k)for k in row]for row in output(examples)]==read('hold11.tsv')
assert Counter(r[-1] for r in read('hold11.tsv'))=={'中':3,'失':7}
ts=read('fork11.tsv')
for name,dist,n,ok,tie,miss,none in [('分形连读','1',499,13,1,34,451),('分形连读','2',497,2,0,0,495),('準','1',1322,39,9,126,1148),('準','2',1250,4,0,3,1243)]:
    selected=[r for r in ts if r[:2]==[name,dist]]
    assert len(selected)==n
    assert Counter(r[-1]for r in selected)==Counter({'中':ok,'并':tie,'失':miss,'无例':none})
    for r in selected:
        for pair in r[-2].split():
            j,k=pair.split('=')[1].split(',')
            assert len({j[:3],k[:3],r[2][:3]})==3
original11=read('khitan.tsv')
focus11={original11[i][0]for r in xi['cases11']for i in grouping(r[0])}
assert len(focus11)==44 and [r[2] for r in ts if r[0]=='分形连读'and r[2]in focus11 and r[-1]!='无例']==['K02.06','K10.14','K12.14','K15.24']
assert [r[2]for r in ts if r[:2]==['分形连读','2']and r[-1]=='中']==['K04.29','K16.24']
labels=read('labels11.tsv')
flags=read('flags11.tsv')
assert len(labels)==5718 and sum(int(r[-2])for r in labels)==13155
assert len(flags)==130 and len({r[0]for r in flags})==121
assert all(10*int(r[8])>=9*int(r[9])and int(r[8])>=5 and labels[int(r[0])-1][3].split()[int(r[4])-1]==r[5] for r in flags)
assert Counter(r[4]for r in read('errata11.tsv'))=={'拟校':23,'存异':6,'补录':1}
for tabname,cols,counts in [('stems11',(4,5,6),(13,10,3)),('tails11',(2,3,4),(12,10,2))]:
    u,m,t=cols
    rr=[r for r in read(tabname+'.tsv')if r[m]=='261-051']
    short,long=({r[u]for r in rr if r[t]==tail}for tail in ('122','189-123'))
    assert (len(short),len(long),len(short&long))==counts
    assert '061' not in short and 'E03C' not in short
assert len(xi['small11'])==84 and len(xi['gloss11'])==37
assert len({r[2]for r in read('compare10.tsv')}|{r[0]for r in ten['add10']+ten['inner10']+xi['add11']})==2118
for i,word in enumerate(['十例','撤去','官号','免职','短式','廿六','误补','木牍','亮点','印形'],79):
    assert word in ''.join(pages[i].split()),(i+1,word)
# XII. Check diplomatic readings separately from normalized search keys.
xii=js5('twelfth')
for key,arr in xii.items():
    assert read(key+'.tsv')==arr,key
for key,n in [('small',50),('gloss',31),('cases',21),('review',28),('reading',99),('witness',60),('sources',35)]:
    rows=xii[key+'12']
    assert len(rows)==len(set(r[0] for r in rows))==n,key
assert [r[0] for r in xii['review12']]==[r[0]for r in xi['review11']]
assert [i for r in xii['reading12']for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□')for r in xii['reading12'])==11
assert sum('未译' in r[2] for r in xii['reading12'])==6
assert {original11[i][0] for r in xii['cases12']for i in grouping(r[0])}==focus11
for code,span,*rest in xii['witness12']:
    assert grouping(span) and all(rest) and all(u.startswith('https://')or u.startswith('http://')for u in rest[-1].split()),code
for k in [1,2]:
    num={r[0]for r in read('small.tsv')if r[k+4]}
    num.update(r[0] for f in ['suppsmall','small7','small8','small9','small10','small11','small12']for r in read(f+'.tsv')if r[k])
    assert len(num)==[0,361,351][k]
assert Counter(r[4]for r in read('errata12.tsv'))=={'拟校':7,'存异':4,'自校':3,'抽取校正':1}
b=read('blocks12.tsv')
assert len(b)==29 and [sum(int(r[2])for r in b if r[0]==x)for x in ['060','061']]==[13,58]
assert all(len(r[3].split('、'))==int(r[2])for r in b)
assert [r[:4] for r in b if r[1]=='261-051-122']==[['060','261-051-122','1','仲17-11']]
a0,a1=({r[1]for r in b if r[0]==x and r[3]!='仲17-11'}for x in ('060','061'))
assert a0&a1=={'140','341','033-205','254-051-122'}
tot=[sum(int(r[j]) for r in read('corpus12.tsv'))for j in range(3,15)]
assert tot==[145,4169,4042,0,17,25]+[0]*6
h=read('hits12.tsv')
assert len(h)==62 and sum(r[3].endswith('261-051-122')for r in h)==25
assert [r[3]for r in h if r[:3]==['W0','12','10']]==['□-□-261-051-122']
assert Counter(r[-1]for r in read('tail12.tsv'))=={'中':2,'并':4,'失':10,'无例':27}
assert Counter(r[-1]for r in read('six12.tsv'))=={'并':3,'失':7}
assert len(read('inlays12.tsv'))==37
edges=[r for r in read('edge12.tsv')if r[0] in {u[0] for u in xii['review12']}]
assert len(edges)==224
assert Counter(r[0]for r in edges if r[-1]=='仅对角')=={'K13.07':1,'K16.16':2,'K18.04':1}
for r in edges:
    assert int(r[6])>=int(r[7]) and int(r[5])-int(r[6])==int(r[8]) and int(r[5])-int(r[7])==int(r[9])
near=read('near12.tsv')
for book,expected in [('N25',1),('Y57',6)]:
    wins=[max([r for r in near if r[:4]==[book,crop,shift,'K15.24']],key=lambda r:float(r[5]))[4]for crop in ['0','6','12']for shift in ['0','5']]
    assert wins.count('K06.25')==expected
ms=read('mask12.tsv')
for name,radius,group,*nums in read('score12.tsv'):
    subset=[r for r in ms if r[:2]==[name,radius]and(group=='全部'or r[2] in focus11)]
    assert [len(subset)]+[sum(r[-1]==u for r in subset)for u in ['中','并','失','无例']]==list(map(int,nums))
assert [r[2]for r in ms if r[:2]==['萧禁框','1']and r[2]in focus11 and r[-1]!='无例']==['K15.24']
assert [r[2]for r in ms if r[:2]==['萧禁框','2']and r[-1]=='中']==['K16.24']
for k in ('Z10.12','Z16.06'):
    assert [r[-2:]for r in ms if r[1:3]==['1',k]]==[['E2AE=Z03.16,Z09.32 E2DD=Z04.30,Z11.32','并'],['E2AE=Z03.16,Z09.32','中']]
for i,word in enumerate(['仲志','七十一','徙殡','两个空格','遮尾','口下示','面样','写本','末样','34-3'],89):
    assert word in ''.join(pages[i].split()),(i+1,word)
# Thirteenth edition. Verify the boundaries, attestations and the zero cases.
xiii=js5('thirteenth')
for name,n in [('small',10),('gloss',25),('cases',21),('review',28),('reading',99),('witness',38),('sources',26)]:
    rows=xiii[name+'13']
    assert read(name+'13.tsv')==rows and len(rows)==len({r[0] for r in rows})==n,name
assert [r[0]for r in xiii['review13']]==[r[0]for r in xii['review12']]
assert [i for r in xiii['reading13']for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□')for r in xiii['reading13'])==11
assert sum('未译'in r[2] for r in xiii['reading13'])==6
assert {original11[i][0]for r in xiii['cases13']for i in grouping(r[0])}==focus11
for code,span,*rest in xiii['witness13']:
    assert (span=='小字字表'or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://'))for u in rest[-1].split()),code
for k in [1,2]:
    num={r[0]for r in read('small.tsv')if r[k+4]}
    num.update(r[0]for f in ['suppsmall',*('small'+str(j)for j in range(7,14))]for r in read(f+'.tsv')if r[k])
    assert len(num)==[0,361,359][k]
assert Counter(r[4]for r in read('errata13.tsv'))=={'拟校':24,'存异':1}
assert all(r[5] in {w[0]for w in xiii['witness13']}for r in read('errata13.tsv'))
fit=read('fit13.tsv')
assert Counter(r[0]for r in fit)=={'不限':36,'撰首共用':12,'特邻换件':12,'首中并用':6,'再加承尾':2}
assert {r[4]for r in fit if r[0]=='首中并用'}=={'308｜261｜051-122','308｜261｜051-290'}
assert [int(r[4])for r in read('predict13.tsv')]==[0,0,1,0,1,0,5,0]
ends=read('endings13.tsv')
assert len(ends)==52 and sum(int(r[-1])>1 for r in ends)==7
assert [r[0]for r in ends if r[-1]=='3']==['295-186-149']
for mode,group,*nums in read('score13.tsv'):
    rows=[r for r in read('strip13.tsv')if r[0]==mode and (group=='总'or r[1]in focus11)]
    assert [len(rows)]+[sum(r[-1]==u for r in rows)for u in ['中','并','失','无例']]==list(map(int,nums))
runs=[r for r in read('runs13.tsv')if r[0]=='禁疑']
assert len(runs)==45 and [r[1]for r in runs if r[-1]!='无例']==['K08.15-16','K08.15-17','K06.01-03']
assert all(r[-1] in ('无例','失') for r in runs)
width=[int(r[7])for r in read('width13.tsv')if r[0]in {x[0]for x in xiii['review13']}]
assert (len(width),width.count(0),width.count(1))==(224,135,41)
assert all(x==0 or x%2 for x in width)
for i,word in enumerate(['哪一格','特邻','房承祧','承尾','图古辞','迪烈','少写','驸马','合遮','暗路'],99):
    assert word in ''.join(pages[i].split()),(i+1,word)

# Fourteenth edition. Verify position coverage, stem/ending split and donor exclusion.
xiv=js5('fourteenth')
for name,n in [('small',24),('gloss',30),('cases',21),('review',28),('reading',99),('witness',40),('sources',25)]:
    rows=xiv[name+'14']
    assert read(name+'14.tsv')==rows and len(rows)==len({r[0] for r in rows})==n,name
assert [r[0] for r in xiv['review14']]==[r[0] for r in xiii['review13']]
assert [i for r in xiv['reading14'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xiv['reading14'])==11
assert sum('未译' in r[2] for r in xiv['reading14'])==6
assert sum(len(grouping(r[0])) for r in xiv['cases14'])==44
assert {original11[i][0]for r in xiv['cases14']for i in grouping(r[0])}==focus11
proof={w[0] for w in xiv['witness14']}
for code,span,*rest in xiv['witness14']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert Counter(r[4]for r in read('errata14.tsv'))=={'拟校':6,'存异':3}
assert all(r[5] in proof for r in read('errata14.tsv'))
for k in [1,2]:
    num={r[0] for r in read('small.tsv')if r[k+4]}
    num.update(r[0] for f in ['suppsmall',*('small'+str(j) for j in range(7,15))]for r in read(f+'.tsv')if r[k])
    assert len(num)==[0,361,377][k]
inv=[r for r in read('inventory14.tsv') if r[4]!='∅']
assert (len(inv),len({r[3] for r in inv}))==(171,83)
assert Counter(r[4]for r in inv if r[3]=='295-186-149')=={'122':3,'123':2,'098':2,'290':1,'189-122':1}
assert not any(r[3] in ('060-261','061-261') for r in inv)
ins=read('insert14.tsv')
assert len(ins)==4 and [(r[2],r[5])for r in ins if r[3:5]==r[6:8]]==[('W1.28.9','W3.7.1')]
hold=read('hold14.tsv')
assert len(hold)==1964
for edition,unit,ctx,k,stem,tail,cand,hit,donors in hold:
    degree=1 if unit=='撤篇' else 2
    assert all(t.split('=')[0].split('.')[:degree]!=k.split('.')[:degree] for t in donors.split())
    assert hit==('无例' if cand=='—' else '失' if tail not in cand.split() else '中' if tail==cand else '并')
for version,unit,ctx,group,*nums in read('result14.tsv'):
    subset=[r for r in hold if r[:3]==[version,unit,ctx] and
            (group=='全' or (r[4].split('-')[-1]=='261' if group=='紧接261之后' else r[4]=='295-186-149'))]
    assert [len(subset)]+[sum(r[7]==u for r in subset)for u in ['中','并','失','无例']]==list(map(int,nums))
for mode in ('原号','分形','禁疑','异足'):
    subset=[r for r in read('recover14.tsv') if r[0]==mode]
    assert len(subset)==44 and {r[1] for r in subset}==focus11
    assert [(r[1],r[-1])for r in subset if r[-1]!='均缺']==([] if mode=='异足' else [('K08.16','仅后'),('K08.17','仅前')])
    if mode=='禁疑':
        assert {r[1]:r[5]for r in subset if r[5]!='—'}=={'K10.14':'G026','K15.16':'G026','K15.24':'G119'}
checks=[r for r in read('pair14.tsv') if r[:2]==['禁疑','K11.14-18']]
assert len(checks)==6 and all(r[6]=='0' for r in checks)
cut=read('cut14.tsv')
assert len(cut)==len({tuple(r[:3]+r[4:5]) for r in cut})==256
assert all(len(set(r[9].split()))==abs(int(r[8])) and (int(r[7])>0)==(int(r[8])>0) for r in cut)
values=[int(r[8])for r in cut if r[0]in {u[0]for u in xiv['review14']}]
assert (len(values),sum(v>0 for v in values),values.count(1),values.count(-1))==(224,89,16,13)
# Compare the pixel distances with an exhaustive search on every 3x3 pattern.
from cut14 import margin, across, np
grids=[np.array([bool(x>>j&1) for j in range(9)]).reshape(3,3) for x in range(512)]
openings=[across(g) for g in grids]
for x,grid in enumerate(grids):
    score,cells=margin(grid)
    expected=min((x^j).bit_count() for j,b in enumerate(openings) if b!=openings[x])
    assert abs(score)==expected and (score>0)==openings[x]
for i,word in enumerate(['使留止','驸马','授官语','月样','撤篇','十四例','寺样','重文','暗路','漏号'],109):
    assert word in ''.join(pages[i].split()),(i+1,word)

xv=js5('fifteenth')
for name,n in [('small',22),('gloss',32),('cases',21),('review',28),('reading',99),('witness',35),('sources',28)]:
    rows=xv[name+'15']
    assert read(name+'15.tsv')==rows and len(rows)==len({r[0] for r in rows})==n,name
assert [r[0] for r in xv['review15']]==[r[0] for r in xiv['review14']]
assert [i for r in xv['reading15'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xv['reading15'])==11
assert sum('未译' in r[2] for r in xv['reading15'])==6
assert sum(len(grouping(r[0])) for r in xv['cases15'])==44
assert {original11[i][0]for r in xv['cases15']for i in grouping(r[0])}==focus11
proof={w[0] for w in xv['witness15']}
for code,span,*rest in xv['witness15']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert Counter(r[4]for r in read('errata15.tsv'))=={'拟校':12,'存异':3}
assert all(r[5] in proof for r in read('errata15.tsv'))
for k in [1,2]:
    num={r[0] for r in read('small.tsv')if r[k+4]}
    num.update(r[0] for f in ['suppsmall',*('small'+str(j) for j in range(7,16))]for r in read(f+'.tsv')if r[k])
    assert len(num)==[0,362,395][k]

assert Counter(r[1] for r in xv['cases15'])=={'原悬置':4,'旧空框':11,'未译段':6}
assert all(token in next(r for r in xv['reading15'] if r[0]=='K08.01-05')[2] for token in ('G118','G047'))
grid15={(r[0],r[1]):r[2:] for r in read('grid15.tsv')}
assert len(grid15)==54
for first in ('060-261','061-261'):
    for last in ('123','189-122'):
        assert grid15[first,last]==['—']*3
matrix=read('matrix15.tsv')
assert Counter(r[0]for r in matrix)=={'号码':81,'录文':59}
assert [r[:2]for r in matrix if r[3]=='齐']==[['号码','244-076']]
assert 'W0.10.22' in grid15['244-076','189-122'][2]
near=read('near15.tsv')
assert len(read('dor15.tsv'))==18
assert len(near)==76 and len({r[0]for r in near})==38 and all(r[3]=='异首' for r in near)
joins=read('joins15.tsv')
assert Counter(r[-1]for r in joins)=={'—':22,'前':1,'后':2,'前后':1}
assert all(r[3]==r[7].replace('｜','-') and int(r[0])==len(r[3].split('-')) for r in joins)
r=next(r for r in joins if r[-1]=='前后')
assert (r[1],r[5],r[2],r[4])==('W1.15.10','W0.11.26','218','028-189-069')
held=[r for r in read('offset15.tsv')if r[0]=='禁疑']
assert Counter(r[-1]for r in held if r[2]=='待考')=={'无例':39,'失':5}
assert {r[1]for r in held if r[2]=='待考'}==focus11
control=[r for r in held if r[2]=='对照']
assert Counter(r[-1]for r in control)=={'无例':253,'失':96,'中':57,'并':25}
assert sum(r[-1]=='失' and len(r[7].split())==1 for r in control)==67
doubt=focus11 | {r[0] for r in xv['review15']}
assert len(doubt)==69
indices={r[0]:i for i,r in enumerate(original11)}
for flag,target,l,r,_,__,src,g,old in read('matches15.tsv'):
    if flag!='禁疑':
        continue
    def window(k):
        i=indices[k]
        return {original11[j][0] for j in range(i-int(l),i+int(r)+1)}
    assert not (window(src)&doubt)
    assert not ({x[:3]for x in window(src)}&{x[:3]for x in window(target)})
flank=read('flank15.tsv')
assert len(flank)==len({tuple(r[:5])for r in flank})==256
trial=[r for r in flank if r[0]in {z[0]for z in xv['review15']}]
assert len({(*sorted((r[0],r[3])),r[1],r[4])for r in trial})==208
assert Counter(r[-1] for r in trial)=={'全宽':83,'原通':6,'中阻':115,'左缘':14,'右缘':6}
from flank15 import spans
for g in grids:
    a,u,v=spans(g,0)
    assert (a<=1)==across(g[:,1:2]) and (a==0)==across(g)
    for i in range(3):
        assert (u<=i)==across(g[:,i:]) and (v<=i)==across(g[:,:3-i])
for i,word in enumerate(['敌鲁','许王','四格','同尾异首','重熙','印与礼','汉儿字','舟样','人旁伏样','写本'],119):
    assert word in ''.join(pages[i].split()),(i+1,word)
xvi=js5('sixteenth')
for name,n in [('small',44),('gloss',48),('cases',21),('review',28),('reading',99),('witness',51),('sources',26)]:
    rows=xvi[name+'16']
    assert read(name+'16.tsv')==rows and len(rows)==len({r[0] for r in rows})==n,name
assert [r[0] for r in xvi['review16']]==[r[0] for r in xv['review15']]
assert [i for r in xvi['reading16'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xvi['reading16'])==11
assert sum('未译' in r[2] for r in xvi['reading16'])==6
assert sum(len(grouping(r[0])) for r in xvi['cases16'])==44
assert {original11[i][0]for r in xvi['cases16']for i in grouping(r[0])}==focus11
proof={w[0] for w in xvi['witness16']}
for code,span,*rest in xvi['witness16']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert Counter(r[4]for r in read('errata16.tsv'))=={'拟校':10,'存异':1}
assert all(r[5] in proof for r in read('errata16.tsv'))
for k in [1,2]:
    num={r[0] for r in read('small.tsv')if r[k+4]}
    num.update(r[0] for f in ['suppsmall',*('small'+str(j) for j in range(7,17))]for r in read(f+'.tsv')if r[k] and not (f=='small8' and r[0]=='U+18B07'))
    assert len(num)==[0,364,413][k]

assert Counter(r[1] for r in xvi['cases16'])=={'原悬置':4,'旧空框':11,'未译段':6}

assert '爱排半样' in next(r for r in xvi['reading16'] if r[0]=='K08.01-05')[2]
assert len(read('coords16.tsv'))==16
assert {r[0]for r in read('coords16.tsv')}<=proof
assert all(len(r)==10 and r[8].startswith('http') for r in xvi['sources16'])
from band16 import narrow
for m in grids:
    ok=[(i,j) for i in range(3)for j in range(i,3)if across(m[i:j+1])]
    expected=[(i,j)for i,j in ok if j-i==min(b-a for a,b in ok)]
    assert narrow(m)==expected
bands=read('band16.tsv')
assert [r[:5]for r in bands]==[r[:5]for r in read('cut14.tsv')]
assert Counter(r[-1]for r in bands if r[0] in {z[0]for z in xvi['review16']})=={'曲':64,'直':25,'隔':135}
look={r[0]:r[1:]for r in read('counts16.tsv')}
hits=read('places16.tsv')
assert len(hits)==46 and len(look)==63
for label,numbers in look.items():
    same=[r for r in hits if r[0]==label]
    counts=[sum(r[5]==k and r[6]=='全号' for r in same)for k in ('整块','块内','跨块','跨列')]
    assert counts+[sum(r[6]=='一残'for r in same)]==list(map(int,numbers))
assert look['061-261-051-123']==look['061-261-051-189-122']==['0']*5
assert look['261-051-098']==['0','3','1','0','0']
results=read('result16.tsv')
assert [r[2:]for r in results]==[['171','15','30','57','69'],['44','2','4','10','28'],['171','13','30','59','69'],['44','0','4','12','28']]
redo=read('hold16.tsv')
assert len(redo)==342
assert {r[1]for r,s in zip(redo[:171],redo[171:])if r[1:]!=s[1:]}=={'W1.6.11','W3.20.1'}
assert len(read('test16.tsv'))==162 and len(read('order16.tsv'))==360
check=[r for r in read('recover16.tsv')if r[0]=='等权']
assert (len(check),sum(int(r[5])==1 for r in check),sum(int(r[5])<=5 for r in check))==(381,63,137)
assert all(r[6]=='1'for r in read('test16.tsv')if r[1]=='等权' and r[2]=='K09.17')
assert len({r[0]for r in read('runs16.tsv')})==35
for i,word in enumerate(['敌鲁','知院','枢密','教与换尾','印牌司','宣懿','异号','异行比形','括线','木牍'],129):
    assert word in ''.join(pages[i].split()),(i+1,word)
xvii=js5('seventeenth')
for name,n in [('small',90),('gloss',72),('cases',21),('review',28),('reading',99),('witness',43),('sources',39),('family',10),('life',10),('orders',8)]:
    rows=xvii[name+'17']
    assert read(name+'17.tsv')==rows and len(rows)==n,name
    if name!='orders':
        assert len(set(r[0] for r in rows))==n,name
assert xvii['review17']==xvi['review16']
assert [i for r in xvii['reading17'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xvii['reading17'])==11
assert sum('未译' in r[2] for r in xvii['reading17'])==6
assert sum(len(grouping(r[0])) for r in xvii['cases17'])==44
assert {original11[i][0] for r in xvii['cases17'] for i in grouping(r[0])}==focus11
proof17={w[0] for w in xvii['witness17']}
for code,span,*rest in xvii['witness17']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
for tab in ['cases17','family17','life17']:
    for r in xvii[tab]:
        assert set(r[-1].replace('、',' ').split())<=proof17,r[0]
assert all(r[5] in proof17 for r in read('errata17.tsv'))
assert len(read('errata17.tsv'))==10
assert [r[3] for r in xvii['orders17']]==list('46253604')
assert [r[4:7] for r in read('checkday17.tsv') if r[8:]==['1','1']]==[['29','26','54'],['30','25','54']]
assert [int(r[2]) for r in read('interval17.tsv')]==[3605,12,59,71,4665,24]
snips=read('locate17.tsv')
assert len(snips)==28 and sum(r[1]=='月后四块内日形' for r in snips)==10
assert [r[0] for r in snips if r[1]=='药候选']==['W1.31.24']
assert [r[0] for r in snips if r[1]=='师奴候选']==['W1.31.25']
assert [r[0] for r in snips if r[3]=='189-184-222' and r[4].startswith('251-084 222-261-372-262')]==['W1.27.36']
inv=read('inventory17.tsv')
assert len(inv)==477 and sum(r[3]=='有' for r in inv)==364
assert sum(bool(r[4]) for r in inv)==470
assert sum(r[1]=='契丹小字' and r[3]=='缺' for r in inv)==104
assert sum(r[2]=='检形' for r in inv)==50
assert xvii['ids17']['262']=='U+18C46'
assert all(len(r)==10 and r[8].startswith('http') for r in xvii['sources17'])
for i,word in enumerate(['驸马','乾宁军','石婆','壬午','逆序','药师奴','详稳','启墓','使留','串讲'],139):
    assert word in ''.join(pages[i].split()),(i+1,word)

xviii=js5('eighteenth')
for name,n in [('small',62),('gloss',111),('cases',21),('review',28),('reading',99),('witness',36),('sources',43),('houses',5),('syntax',41),('seats',10),('sums',6)]:
    rows=xviii[name+'18']
    assert read(name+'18.tsv')==rows and len(rows)==n,name
    if name!='seats':
        assert len(set(r[0] for r in rows))==n,name
assert [r[0] for r in xviii['review18']]==[r[0] for r in xvii['review17']]
assert all(s[2:]!=t[2:] for s,t in zip(xviii['review18'],xvii['review17']))
assert [i for r in xviii['reading18'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xviii['reading18'])==11
assert sum('未译' in r[2] for r in xviii['reading18'])==6
assert sum(len(grouping(r[0])) for r in xviii['cases18'])==44
assert {original11[i][0] for r in xviii['cases18'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xviii['gloss18']}
proof18={w[0] for w in xviii['witness18']}
for code,span,*rest in xviii['witness18']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof18 for r in xviii['cases18'])
assert all(r[5] in proof18 for r in read('errata18.tsv'))
assert len(read('errata18.tsv'))==8
assert [r[-1] for r in xviii['sums18']]==list('541347')
assert [r[-2] for r in xviii['seats18']]==list('0000010120')
syntax18=xviii['syntax18']
assert Counter(r[-1] for r in syntax18 if r[1]=='孩子们')=={'紧接数':8,'隔男复数候选接数':2,'其余':2}
assert [r[0] for r in syntax18 if r[-1]=='接礼也']==['W1.28.9','W3.7.1']
assert [r[0] for r in syntax18 if r[3]=='139-174-311-222']==['W1.37.39','W3.29.3']
assert sum(r[1]=='139-174' for r in syntax18)==7
assert sum(r[1]=='四' for r in syntax18)==9
inv18=read('inventory18.tsv')
assert len(inv18)==477 and sum(r[3]=='有' for r in inv18)==364
assert sum(bool(r[4]) for r in inv18)==470
assert sum(r[1]=='契丹小字' and r[3]=='缺' for r in inv18)==104
assert sum(r[2]=='检形'for r in inv18)==50
assert xviii['ids18']['280']=='U+18B98' and xviii['ids18']['290']=='U+18BA2'
assert all(len(r)==10 and r[8].startswith('http') for r in xviii['sources18'])
for i,word in enumerate(['时语','韩匡嗣','药师奴','基数','续婚','智先','乌卢本','三点巾','使留','谷样'],149):
    assert word in ''.join(pages[i].split()),(i+1,word)
xix=js5('nineteenth')
for name,n in [('small',36),('gloss',125),('cases',21),('review',28),('reading',99),('witness',40),('sources',45),('titles',12),('syntax',54),('windows',15),('cuts',7),('fours',5)]:
    rows=xix[name+'19']
    assert read(name+'19.tsv')==rows and len(rows)==n,name
    if name not in ('windows','cuts'):
        assert len(set(r[0] for r in rows))==n,name
assert [r[0] for r in xix['review19']]==[r[0] for r in xviii['review18']]
assert all(s[2:]!=t[2:] for s,t in zip(xix['review19'],xviii['review18']))
assert [i for r in xix['reading19'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xix['reading19'])==11
assert sum('未译' in r[2] for r in xix['reading19'])==6
assert sum(len(grouping(r[0])) for r in xix['cases19'])==44
assert {original11[i][0] for r in xix['cases19'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xix['gloss19']}
proof19={w[0] for w in xix['witness19']}
for code,span,*rest in xix['witness19']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof19 for r in xix['cases19'])
assert all(r[5] in proof19 for r in read('errata19.tsv'))
assert len(read('errata19.tsv'))==7
assert [r[3] for r in xix['windows19']]==list('03610'+'0'*10)
assert all(r[5]=='0' for r in xix['cuts19'])
assert [r[0] for r in xix['fours19'] if r[-1]=='0']==['4']
assert [r[0] for r in xix['fours19'] if r[-2]=='0']==['5']
assert Counter(r[3] for r in xix['titles19'])=={'G021':8,'G006':3,'G130':1}
assert Counter(r[1] for r in xix['syntax19'])=={
    '同块三形':23,'安置比形':5,'同形起首':5,'叹辞末':5,'合闭或赐予':4,'礼前':2,
    '礼后':2,'别处末块':2,'墓葬比形':2,'四的异式待核':2,'残前形':1,'独块三形':1}
assert [r[0] for r in xix['syntax19'] if r[3]=='053-196-356']==['W1.29.42','W3.6.30']
assert all(len(r)==10 and r[8].startswith('http') for r in xix['sources19'])
assert all(set(re.findall(r'[EBG][0-9]{2}',r[3]))<=proof19 for r in xix['gloss19'])
inv19=read('inventory19.tsv')
assert len(inv19)==477 and sum(bool(r[4]) for r in inv19)==470
assert sum(r[3]=='有' for r in inv19)==365
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv19)==103
assert [x[0] for x,y in zip(inv19,inv18) if x[3]!=y[3]]==[xix['ids19']['373']]
for i,word in enumerate(['名册','大妻','陈哥','白哥','庚寅','永福陵','叹辞','弟样','使留','石婆'],159):
    assert word in ''.join(pages[i].split()),(i+1,word)
xx=js5('twentieth')
for name,n in [('small',24),('gloss',128),('cases',21),('review',28),('reading',99),('witness',38),('sources',52),('mask',291),('match',31),('variants',3),('blocks',47)]:
    rows=xx[name+'20']
    assert read(name+'20.tsv')==rows and len(rows)==n,name
    if name not in ('mask','match'):
        assert len(set(r[0] for r in rows))==n,name
assert [r[0] for r in xx['review20']]==[r[0] for r in xix['review19']]
assert all(s[2:]!=t[2:] for s,t in zip(xx['review20'],xix['review19']))
assert [i for r in xx['reading20'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xx['reading20'])==11
assert sum('未译' in r[2] for r in xx['reading20'])==6
assert sum(len(grouping(r[0])) for r in xx['cases20'])==44
assert {original11[i][0] for r in xx['cases20'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xx['gloss20']}
proof20={w[0] for w in xx['witness20']}
for code,span,*rest in xx['witness20']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof20 for r in xx['cases20'])
assert all(set(re.findall(r'[EBG][0-9]{2}',r[3]))<=proof20 for r in xx['gloss20'])
assert all(r[5] in proof20 for r in read('errata20.tsv'))
assert len(read('errata20.tsv'))==7
assert all(len(r)==10 and r[8].startswith('http') for r in xx['sources20'])
assert Counter(r[0] for r in xx['match20'])=={'0':3,'1':7,'2':21}
assert [(r[3],r[6])for r in xx['match20'] if r[0]=='1' and r[3].startswith('K12')]==[('K12.14','4'),('K12.15','5')]
assert len(set(r[0] for r in xx['mask20']))==84
assert Counter(r[5] for r in xx['mask20'])=={'同号':10,'异号':19,'多解':15,'无例':247}
assert not [r for r in xx['mask20'] if r[5]=='同号' and r[0] in {z[0]for z in xx['cases20'][:15]}]
assert [r[0]for r in xx['blocks20']if r[3]=='139-174-311-222']==['W1.37.39','W3.29.3']
assert Counter(r[1]for r in xx['blocks20'])=={'同尾':25,'女眷比形':12,'同首':7,'旁例':3}
assert [r[0]for r in xx['variants20']]==['K08.15','K12.05','K14.11']
inv20=read('inventory20.tsv')
assert len(inv20)==477 and sum(bool(r[4]) for r in inv20)==470
assert sum(r[3]=='有' for r in inv20)==367
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv20)==101
assert [x[0] for x,y in zip(inv20,inv19) if x[3]!=y[3]]==['U+18BB9','U+18CCB']
for i,word in enumerate(['女眷','别胥','阿撒里','详稳','太保','初号','续婚','舟样','静江军','使留'],169):
    assert word in ''.join(pages[i].split()),(i+1,word)
xxi=js5('twentyfirst')
for name,n in [('small',28),('gloss',132),('cases',21),('review',28),('reading',99),('witness',34),('sources',53),('reverse',11),('heights',49),('pairs',1),('parallel',0),('hits',21)]:
    rows=xxi[name+'21']
    assert read(name+'21.tsv')==rows and len(rows)==n,name
    if name not in ('reverse','hits'):
        assert len(set(r[0] for r in rows))==n,name
assert [r[0] for r in xxi['review21']]==[r[0] for r in xx['review20']]
assert all(s[2:]!=t[2:] for s,t in zip(xxi['review21'],xx['review20']))
assert [i for r in xxi['reading21'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxi['reading21'])==11
assert sum('未译' in r[2] for r in xxi['reading21'])==6
assert sum(len(grouping(r[0])) for r in xxi['cases21'])==44
assert {original11[i][0] for r in xxi['cases21'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxi['gloss21']}
proof21={w[0] for w in xxi['witness21']}
for code,span,*rest in xxi['witness21']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof21 for r in xxi['cases21'])
assert all(set(re.findall(r'[EBV][0-9]{2}',r[3]))<=proof21 for r in xxi['gloss21'])
assert all(r[5] in proof21 for r in read('errata21.tsv'))
assert len(read('errata21.tsv'))==8
assert all(len(r)==10 and r[8].startswith('http') for r in xxi['sources21'])
assert [v[:4] for v in xxi['pairs21']]==[['W0.36','3','9','29']]
assert len([v for v in xxi['reverse21'] if v[0]=='同行'])==2
assert [r[3:6] for r in xxi['reverse21'] if r[0]=='同行'][1]==['K08.16','K12.06','K12.15']
assert not [r for r in xxi['reverse21'] if r[1]!='2']
assert {r[0] for r in xxi['review21']}<={r[0] for r in xxi['heights21']}
assert [r[1:] for r in xxi['heights21'] if r[0]=='K12.03']==[['111','75','1.48']]
assert all(k in xxi['ids21'] for k in ['020','161','262','060','051','261','122','426'])
assert [r[:3] for r in xxi['hits21'] if r[0]=='020-161-262']==[['020-161-262','W0.36','33']]
inv21=read('inventory21.tsv')
assert len(inv21)==477 and sum(bool(r[4])for r in inv21)==470
assert sum(r[3]=='有'for r in inv21)==369
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv21)==99
assert [x[0] for x,y in zip(inv21,inv20) if x[3]!=y[3]]==['U+18C49','U+18C7A']
for i,word in enumerate(['去世','嫁与','阿撒里','配偶三','胡睹','仲恭','依例','换序','次数','葬讫'],179):
    assert word in ''.join(pages[i].split()),(i+1,word)
xxii=js5('twentysecond')
for name,n in [('small',29),('gloss',128),('cases',21),('review',28),('reading',99),('witness',34),('sources',55),('stable',12),('rates',6),('whole',60),('grave',27),('record',9)]:
    rows=xxii[name+'22']
    assert read(name+'22.tsv')==rows and len(rows)==n,name
    if name not in ('stable','rates','whole'):
        assert len(set(r[0] for r in rows))==n,name
assert [r[0] for r in xxii['review22']]==[r[0] for r in xxi['review21']]
assert all(s[2:]!=t[2:] for s,t in zip(xxii['review22'],xxi['review21']))
assert [i for r in xxii['reading22'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxii['reading22'])==11
assert sum('未译' in r[2] for r in xxii['reading22'])==6
assert sum(len(grouping(r[0])) for r in xxii['cases22'])==44
assert {original11[i][0] for r in xxii['cases22'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxii['gloss22']}
proof22={w[0] for w in xxii['witness22']}
for code,span,*rest in xxii['witness22']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof22 for r in xxii['cases22'])
assert all(set(re.findall(r'[ETVS][0-9]{2}',r[3]))<=proof22 for r in xxii['gloss22'])
assert all(r[5] in proof22 for r in read('errata22.tsv'))
assert len(read('errata22.tsv'))==8
assert all(len(r)==10 and r[8].startswith('http') for r in xxii['sources22'])
assert len(proof22)==34
assert all(k in xxii['ids22'] for k in '133 018 052 334 361 317 245 251 084 205 140 020 161 262 060 261 051 122 076 339 219'.split())
inv22=read('inventory22.tsv')
assert len(inv22)==477 and sum(bool(r[4]) for r in inv22)==470
assert sum(r[3]=='有' for r in inv22)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv22)==98
assert [x[0] for x,y in zip(inv22,inv21) if x[3]!=y[3]]==['U+18B11']
assert all(r[-2:]==['0','0'] for r in xxii['grave22'])
assert sum(r[4]=='墓称候选' for r in xxii['record22'])==5
assert sum(r[4]=='志曰候选' for r in xxii['record22'])==2
assert [r[3:] for r in xxii['rates22'] if r[1]=='复核']==[['16','2','5','6'],['16','2','4','6']]
from collections import Counter
nearest22=read('nearest22.tsv')
assert len(nearest22)==1002
assert all(r[1][:3]!=r[3][:3] for r in nearest22)
assert Counter(r[1] for r in nearest22)==Counter({k[0]:2 for k in original11})
agreed22=read('agreed22.tsv')
assert len(agreed22)==153 and sum(r[-1]=='1' for r in agreed22)==70
direct22=read('direct22.tsv')
assert len(direct22)==2682 and set(Counter((r[0],r[1]) for r in direct22).values())=={447}
assert all(r[2][:3]!=r[3][:3] for r in direct22)
pairs22=Counter((r[2],r[3]) for r in direct22 if r[5]=='1' and r[2]<r[3])
assert len(pairs22)==145 and pairs22=={(a,b):int(n) for a,b,n in read('mutual22.tsv')}
assert {k for k,c in pairs22.items() if c==6}=={tuple(r[:2]) for r in xxii['stable22']}
assert [r[-1] for r in xxii['stable22'] if r[0]=='K08.15']==['0110']
assert sum(r[-1]=='0000' for r in xxii['stable22'])==5
assert sum(r[-1]=='1111' for r in xxii['stable22'])==3
def ranks22(rows,width):
    return [int(r[5]) for r in rows if r[1]==str(width) and set(r[2:4])=={'K08.15','K12.05'}]
assert ranks22(xxii['whole22'],4)==[1]*4
assert ranks22(xxii['whole22'],5)==[58,83,43,55]
assert len(read('strips22.tsv'))==304
assert ranks22(read('strips22.tsv'),4)==[45,27,93,56]
mask22=read('mask22.tsv')
assert len(mask22)==192 and len({tuple(r[:4]) for r in mask22})==192
for ver in ('Y57','N25'):
    assert {tuple(sorted(r[1:3])) for r in mask22 if r[0]==ver}=={k for k,c in pairs22.items() if c==6}
target22=[r for r in mask22 if {r[1],r[2]}=={'K08.15','K12.05'}]
assert len(target22)==16 and max(int(r[10]) for r in target22 if r[3]!='4')==14
assert [r[10] for r in target22 if r[3]=='4']==['47','87','184','112']
assert all(r[7]=='1' for r in target22 if r[3]=='4')
for i,word in enumerate(['四格','提案本','末一截','悬字','审密','墓称','使撰','丑女哥','令公','殡','郑哥'],189):
    assert word in ''.join(pages[i].split()),(i+1,word)

xxiii=js5('twentythird')
for name,n in [('small',58),('gloss',140),('cases',21),('review',28),('reading',99),('witness',41),('sources',56),('echo',22),('terms',70),('four',14)]:
    rows=xxiii[name+'23']
    assert read(name+'23.tsv')==rows and len(rows)==n,name
    assert len(set(r[0] for r in rows))==n,name
assert [r[0] for r in xxiii['review23']]==[r[0] for r in xxii['review22']]
assert all(s[2:]!=t[2:] for s,t in zip(xxiii['review23'],xxii['review22']))
assert [i for r in xxiii['reading23'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxiii['reading23'])==11
assert sum('未译' in r[2] for r in xxiii['reading23'])==6
assert sum(len(grouping(r[0])) for r in xxiii['cases23'])==44
assert {original11[i][0] for r in xxiii['cases23'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxiii['gloss23']}
proof23={w[0] for w in xxiii['witness23']}
for code,span,*rest in xxiii['witness23']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof23 for r in xxiii['cases23'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof23 for r in xxiii['gloss23'])
assert all(r[5] in proof23 for r in read('errata23.tsv'))
assert len(read('errata23.tsv'))==9
assert all(len(r)==10 and r[8].startswith('http') for r in xxiii['sources23'])
assert len(proof23)==41
assert all(k in xxiii['ids23'] for k in '251 084 140 222 169 149 304 207 247 112 109 162 252 016 261 372 262 186 051 122 311 151 290 167 341'.split())
inv23=read('inventory23.tsv')
assert len(inv23)==477 and sum(bool(r[4]) for r in inv23)==470
assert sum(r[3]=='有' for r in inv23)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv23)==98
assert [r[3:] for r in inv23 if r[0]=='U+18B46']==[['缺','木样，音缺']]
assert all(u[3]==v[3] for u,v in zip(inv22,inv23))
assert all(len(r)==6 and r[-1].startswith('http') for r in xxiii['small23'])
assert sum(r[4]=='拟校' for r in read('errata23.tsv'))==3
cuts23=read('cuts23.tsv')
assert len(cuts23)==3006 and len({tuple(r[:3]) for r in cuts23})==3006
assert all(r[2][:3]!=r[8][:3] and int(r[6])<int(r[7]) for r in cuts23)
assert Counter(r[2] for r in cuts23)==Counter({k[0]:6 for k in original11})
assert all(r[4:6]==r[6:8] for r in cuts23 if r[1]=='0')
targets23=read('target23.tsv')
assert len(targets23)==744 and len({tuple(r[:5]) for r in targets23})==744
assert all(r[3][:3]!=r[4][:3] and 1<=int(r[6])<=int(r[5]) for r in targets23)
def ranks23(a,b):
    return sorted(int(r[6]) for r in targets23 if r[2:5]==['1',a,b])
assert ranks23('K08.15','K12.05')==[1,1,1,2,2,2]
assert ranks23('K08.18','K12.08')==[353,400,402,404,420,425]
assert ranks23('K12.13','K10.14')==[3,3,8,9,34,37]
assert sum(r[1]=='G072' for r in xxiii['echo23'])==8
assert [r[0] for r in xxiii['echo23'] if r[1]=='G158']==['K12.14']
assert Counter(r[1] for r in xxiii['terms23'])=={'称谓类':6,'动作类':21,'墓等':27,'四类':14,'穴等':2}
assert [r[:2] for r in xxiii['four23']]==[[r[0],r[2]] for r in xxiii['terms23'] if r[1]=='四类']
assert Counter(r[1] for r in xxiii['four23'])=={'368':8,'369':1,'247-097':3,'247-273':1,'247-236-341':1}
spans23=read('span23.tsv')
assert len(spans23)==264 and len({r[0] for r in spans23})==113
assert all(len(r)==8 for r in spans23)
assert len({r[0] for r in spans23 if r[6]!='—'})==76
short23=sorted((int(r[6]),r) for r in spans23 if r[6]!='—')
assert [a for a,r in short23[:3]]==[13,15,52]
assert [r[0] for a,r in short23[:2]]==['W1.27.26','W1.27.24']
assert all(r[3:6]==['W1.27.35','W1.27.37','W1.27.38'] for a,r in short23[:2])
assert short23[1][1][-1]=='007 081 033 159-205 144-341 006 247-019-104 047-131-273 063 222-246-302 192-222 021-247-140 189-184-222 251-084 222-261-372-262'
assert short23[0][1][-1].split()==short23[1][1][-1].split()[2:]
assert all(k in xxiii['ids23'] for k in re.findall(r'\d{3}',short23[1][1][-1]))
assert '一百一十三处' in ''.join(pages[204].split())
for i,word in enumerate(['从哪里','墓之','天庆','故配偶','氏名','三女','太尉','三男','乃样','长式','郑哥'],200):
    assert word in ''.join(pages[i].split()),(i+1,word)
xxiv=js5('twentyfourth')
for name,n in [('small',50),('gloss',164),('cases',21),('review',28),('reading',99),('witness',44),('sources',61),('both',145),('child',12),('halves',168),('transfer',610)]:
    rows=xxiv[name+'24']
    assert read(name+'24.tsv')==rows and len(rows)==n,name
    assert len({tuple(r[:3] if name in ('halves','transfer') else r[:1]) for r in rows})==n,name
assert [r[0] for r in xxiv['review24']]==[r[0] for r in xxiii['review23']]
assert all(s[2:]!=t[2:] for s,t in zip(xxiv['review24'],xxiii['review23']))
assert [i for r in xxiv['reading24'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxiv['reading24'])==11
assert sum('未译' in r[2] for r in xxiv['reading24'])==6
assert sum(len(grouping(r[0])) for r in xxiv['cases24'])==44
assert {original11[i][0] for r in xxiv['cases24'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxiv['gloss24']}
proof24={w[0] for w in xxiv['witness24']}
for code,span,*rest in xxiv['witness24']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof24 for r in xxiv['cases24'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof24 for r in xxiv['gloss24'])
assert all(r[5] in proof24 for r in read('errata24.tsv'))
assert len(read('errata24.tsv'))==11
assert all(len(r)==10 and r[8].startswith('http') for r in xxiv['sources24'])
assert len(proof24)==44
assert all(k in xxiv['ids24'] for k in '122 254 021 247 311 151 290 368 068 334 167 133 186'.split())
inv24=read('inventory24.tsv')
assert len(inv24)==477 and sum(bool(r[4]) for r in inv24)==470
assert sum(r[3]=='有' for r in inv24)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv24)==98
assert [r[3:] for r in inv24 if r[0]=='U+18B46']==[['缺','木样，音缺']]
assert all(u[3]==v[3] for u,v in zip(inv23,inv24))
assert all(len(r)==6 and r[-1].startswith('http') for r in xxiv['small24'])
assert sum(r[4]=='拟校' for r in read('errata24.tsv'))==6
joint24=read('joint24.tsv')
assert len(joint24)==3206 and len({(r[0],r[1],r[3],r[7]) for r in joint24})==3206
assert all(len(r)==16 and r[1][:3]!=r[9][:3] for r in joint24)
assert all(r[0][:3]!=r[3][:3] for r in xxiv['halves24'])
assert Counter(r[0] for r in xxiv['halves24'])==Counter({r[0]:6 for r in xxiv['review24']})
assert (ROOT/'assets'/'joint24.svg').read_text(encoding='utf8')==xxiv['plate24']
assert xxiv['plate24'].count('<image ')==6
pair24=[r for r in xxiv['transfer24'] if r[0]=='K12.11']
assert [int(r[2])for r in pair24]==list(range(25,86))
assert [r[2]for r in pair24 if int(r[-2])<=10]==['70','71','83']
assert [r[2]for r in pair24 if int(r[-2])<=10 and r[-1]=='1']==['70','71']
assert pair24[46][3:9]==['3949','K09.14','9','K08.05','7','45']
assert pair24[46][12:18]==['537','K09.14','1','K08.05','3','23']
assert all(r[4]=='K06.26' and r[6]=='K12.13' and r[13]=='K06.26' and r[15]=='K12.13'
           for r in xxiv['transfer24'] if r[0]=='K10.13' and r[2]=='63')
assert len([r for r in xxiv['transfer24'] if r[0]=='K10.13' and r[2]=='63' and r[-2]=='1'])==1
two24=[r[9]for r in joint24 if r[1]=='K12.11' and r[7]=='下' and r[3]in ('3948','3949','536','537')]
assert Counter(two24)=={'K11.24':3,'K10.06':1}
assert Counter(r[0][:2]for r in xxiv['child24'])=={'W0':5,'W1':7}
assert sum(x[-1]!='—' for x in xxiv['child24'])==10
assert sum(x[-1]!='—' and x[4]=='122-254' for x in xxiv['child24'])==2
assert {r[3]for r in xxiv['both24']if r[-2]=='1'}=={r[4]for r in xxiv['both24']if r[-1]=='1'}==set('052-112-162 068-334 081 122 122-254 131-236 162-361 250-097 334-345-162-018'.split())
controls24=read('two24.tsv')
assert len(controls24)==24
for edition in ['N25','Y57']:
    samples=[r for r in controls24 if r[0]==edition and r[3]=='原框']
    assert Counter(r[2] for r in samples)=={'G060':6,'G135':3}
    assert all(r[1][:3]!=r[4][:3] and r[1][:3]!=r[6][:3] for r in samples)
    assert sum(r[2]!=r[-1] for r in samples)==3
    assert [r[-1] for r in samples if r[1]=='K08.05']==['G135']
assert 'E17' in ''.join(pages[213].split())
assert all(str(i+1)+'/339' in ''.join(s.split()) for i,s in enumerate(pages))
for i,word in enumerate(['五格','七成一','右折','乃样','四女','男称','功臣','日於','动词','郑哥'],211):
    assert word in ''.join(pages[i].split()),(i+1,word)
xxv=js5('twentyfifth')
for name,n in [('small',51),('gloss',207),('cases',21),('review',28),('reading',99),
               ('witness',55),('sources',66),('mask',164)]:
    rows=xxv[name+'25']
    assert read(name+'25.tsv') == rows and len(rows) == n,name
    assert len({tuple(r[:5] if name=='mask' else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxv['review25']]==[r[:2] for r in xxiv['review24']]
assert all(r[2]!=t[2] for r,t in zip(xxv['review25'],xxiv['review24']))
assert all(r[4]!=t[4] for r,t in zip(xxv['cases25'],xxiv['cases24']))
assert [i for r in xxv['reading25'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxv['reading25'])==11
assert sum('未译' in r[2] for r in xxv['reading25'])==6
assert {original11[i][0] for r in xxv['cases25'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxv['gloss25']}
proof25={w[0] for w in xxv['witness25']}
for code,span,*rest in xxv['witness25']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof25 for r in xxv['cases25'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof25 for r in xxv['gloss25'])
assert all(r[5] in proof25 for r in read('errata25.tsv'))
assert len(read('errata25.tsv'))==12
assert all(len(r)==10 and r[8].startswith('http') for r in xxv['sources25'])
assert all(k in xxv['ids25'] for k in '122 254 021 247 311 151 290 368 060 061 261 051 323 085 081 135 166 373'.split())
inv25=read('inventory25.tsv')
assert len(inv25)==477 and sum(bool(r[4]) for r in inv25)==470
assert sum(r[3]=='有' for r in inv25)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv25)==98
assert all(u[3]==v[3] for u,v in zip(inv24,inv25))
assert sum(bool(t[1])for t in xxv['small25'])==19
assert '仁懿16.6' in next(r[3] for r in xxv['small25'] if r[0]=='U+18BF6')
edges25=read('edges25.tsv')
assert len(edges25)==500 and len({tuple(t[:3])for t in edges25})==500
assert all(r[0][:3]!=r[5][:3] for r in edges25)
assert {t[0] for t in edges25 if t[10]=='1'}==focus11
assert sum(t[10]=='1' for t in edges25)==336
assert {t[0] for t in edges25 if t[11]=='1'}=={r[0]for r in xxv['review25']}
assert sum(t[11]=='1' for t in edges25)==184
assert len({(t[0],t[2],t[5])for t in edges25 if t[11]=='1'})==184-18
a25=read('align25.tsv')
assert len(a25)==260 and all(r[1][:3]!=r[2][:3] for r in a25)
def align25(a,b,n):
    return [int(r[6])for r in a25 if set(r[1:3])=={a,b}and int(r[3])==n]
assert align25('K08.15','K12.05',3)==[1,1,1,2]
assert align25('K08.15','K12.05',4)==[1,1,22,4]
assert align25('K03.10','K12.13',5)==[1]*4
assert align25('K03.10','K12.13',2)==[82,234,166,165]
assert align25('K12.13','K11.08',2)==[1,19,1,71]
assert [r[6]for r in xxv['mask25'] if r[1:3]==['K12.13','K11.08'] and r[4]=='1']==['79','83']
blind25=read('blind25.tsv')
assert len(blind25)==2790
for n,count,total in [('2',483,123),('3',465,104),('4',447,101)]:
    s25=[t for t in blind25 if t[2]==n]
    assert len(s25)==count*2
    both25=[a for a,b in zip(s25,s25[count:])if a[1:4]==b[1:4]]
    assert len(both25)==total
    if n=='2': assert sum(a[5]=='0' for a in both25)==75
triad25=read('triad25.tsv')
match25=read('match25.tsv')
assert len(match25)==111 and sum(int(r[1])for r in match25)==63 and sum(int(r[2])for r in match25)==64
assert {r[0]for r in match25 if r[1:]==['1']*3}=={r[0]for r in triad25}
assert Counter(r[5]for r in triad25)=={'135':2,'134':2,'166':3,'368':1,'—':8}
assert [r[0]for r in triad25 if r[5]=='368']==['故18.33']
scope25=read('scope25.tsv')
assert len(scope25)==13 and len([r for r in scope25 if r[4]=='311-151-290'])==12
query25=read('query25.tsv')
assert len(query25)==208 and sum(int(r[2])for r in query25 if r[3]=='311-151-290')==4169
assert not any(int(r[4]) for r in query25 if set(r[3].split())=={'122-254','021-247','311-151-290'})
assert [(r[0],r[-1])for r in read('birth25.tsv')]==[('W0.2.30','8'),('W0.16.25','0'),('W0.34.8','0')]
assert [r[0]for r in read('limits25.tsv')if r[-1]=='失']==['W1.24.28','W1.25.29']
assert [r[4]for r in read('books25.tsv')if r[2]=='男女孩四']==['2','0','0']
for i,word in enumerate(['宗教','王芝','分计','十六处','冬女','介与川','大妻','谓语','仁懿','迪烈'],221):
    assert word in ''.join(pages[i].split()),(i+1,word)
xxvi=js5('twentysixth')
for name,n in [('small',45),('gloss',135),('cases',21),('review',28),('reading',99),
               ('witness',41),('sources',69),('cuts',620)]:
    rows=xxvi[name+'26']
    assert read(name+'26.tsv') == rows and len(rows) == n,name
    assert len({tuple(r[:5] if name=='cuts' else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxvi['review26']]==[r[:2] for r in xxv['review25']]
assert all(r[2]!=t[2] for r,t in zip(xxvi['review26'],xxv['review25']))
assert all(r[4]!=t[4] for r,t in zip(xxvi['cases26'],xxv['cases25']))
assert [i for r in xxvi['reading26'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxvi['reading26'])==11
assert sum('未译' in r[2] for r in xxvi['reading26'])==6
assert {original11[i][0] for r in xxvi['cases26'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxvi['gloss26']}
proof26={w[0] for w in xxvi['witness26']}
for code,span,*rest in xxvi['witness26']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof26 for r in xxvi['cases26'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof26 for r in xxvi['gloss26'])
assert all(r[5] in proof26 for r in read('errata26.tsv'))
assert len(read('errata26.tsv'))==14
assert all(len(r)==10 and r[8].startswith('http') for r in xxvi['sources26'])
assert all(k in xxvi['ids26'] for k in '218 288 144 222 254 122 021 247 311 151 290 368 060 061 261 051 323 085 081 135 166 373'.split())
inv26=read('inventory26.tsv')
assert len(inv26)==477 and sum(bool(r[4]) for r in inv26)==470
assert sum(r[3]=='有' for r in inv26)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv26)==98
assert all(u[3]==v[3] for u,v in zip(inv25,inv26))
assert all(t[2] and t[3] and t[4] and t[5].startswith('http') for t in xxvi['small26'])
assert sum(bool(t[1])for t in xxvi['small26'])==20
def in_both(k, field):
    b=read('bridge26.tsv')
    return set.intersection(*[{int(r[2]) for r in b if r[0]==v and r[1]==k and int(r[2]) and r[field]=='0'}
                             for v in ['Y57','N25']])
assert in_both('K12.11',6)==set(range(42,47))
assert in_both('K12.13',6)==set(range(34,40))
assert not any(in_both(k,12) for k in ('K12.11','K12.13'))
assert len(read('bridge26.tsv'))==1612
h26={r[2] for r in read('transfer24.tsv') if r[0]=='K12.11' and r[22]=='1'}
assert h26==set(map(str,range(59,78)))
win26=set.intersection(*[{(a[1],a[3]) for a in xxvi['cuts26'] if a[0]==ver and a[3]!='0' and a[7]=='1'}
                         for ver in ['Y57','N25']])
assert len(win26)==15 and not any(p in h26 for k,p in win26)
assert all(a[7]=='1' for a in xxvi['cuts26'] if a[1]==a[3]=='0')
tail26=[r for r in read('tail26.tsv') if 34<=int(r[1])<=39]
assert len(tail26)==12 and {r[3] for r in tail26}=={'K11.08'}
assert [min(int(r[8]) for r in tail26 if r[0]==v) for v in ('Y57','N25')]==[61,96]
st26=read('stability26.tsv')
assert len(st26)==138
assert {r[0]for r in st26} == focus11|{t[0] for t in xxvi['review26']}
assert all(r[0][:3]!=r[3][:3] and len(r[12].split())==int(r[2]) for r in st26)
assert len([r for r in read('joint26.tsv') if r[0]=='W'])==8
assert len(read('patterns26.tsv'))==80
pairs26=read('exchange26.tsv')
assert [sum(r[0]==v for r in pairs26) for v in ('W','R61','S71','S72')]==[0,7,8,5]
for src,pos,a,na,la,b,nb,lb in pairs26:
    z=a.split('-')
    assert z[int(pos)-1]=='254'
    z[int(pos)-1]='261'
    assert '-'.join(z)==b and len(la.split())==int(na) and len(lb.split())==int(nb)
for i,word in enumerate(['一横','余高','白笔','乃与巾','两条认字','女眷','二人之女','礼仪','漏号','两处停顿'],231):
    assert word in ''.join(pages[i].split()),(i+1,word)
xxvii=js5('twentyseventh')
for name,n in [('small',53),('gloss',162),('cases',21),('review',28),('reading',99),
               ('witness',49),('sources',69),('harmony',9)]:
    rows=xxvii[name+'27']
    assert read(name+'27.tsv') == rows and len(rows) == n,name
    assert len({tuple(r[:5] if name=='harmony' else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxvii['review27']]==[r[:2] for r in xxvi['review26']]
assert all(r[2]!=t[2] for r,t in zip(xxvii['review27'],xxvi['review26']))
assert all(r[4]!=t[4] for r,t in zip(xxvii['cases27'],xxvi['cases26']))
assert [i for r in xxvii['reading27'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxvii['reading27'])==11
assert sum('未译' in r[2] for r in xxvii['reading27'])==6
assert {original11[i][0] for r in xxvii['cases27'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxvii['gloss27']}
proof27={w[0] for w in xxvii['witness27']}
for code,span,*rest in xxvii['witness27']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof27 for r in xxvii['cases27'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof27 for r in xxvii['gloss27'])
assert all(r[5] in proof27 for r in read('errata27.tsv'))
assert len(read('errata27.tsv'))==13
assert all(len(r)==10 and r[8].startswith('http') for r in xxvii['sources27'])
assert all(k in xxvii['ids27'] for k in '218 288 144 222 254 122 021 247 311 151 290 368 060 061 261 051 323 085 081 135 166 373'.split())
inv27=read('inventory27.tsv')
assert len(inv27)==477 and sum(bool(r[4]) for r in inv27)==470
assert sum(r[3]=='有' for r in inv27)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv27)==98
assert all(u[3]==v[3] for u,v in zip(inv26,inv27))
assert all(t[2] and t[3] and t[4] and t[5].startswith('http') for t in xxvii['small27'])
assert sum(bool(t[1])for t in xxvii['small27'])==32
results27 = read('restore27.tsv')
rates27 = read('rates27.tsv')
assert (len(results27),len(rates27)) == (4422,168)
for name,gap,left,right,n,h,starts,focuscount in rates27:
    r=[t for t in results27 if t[:4]==[name,gap,left,right]]
    assert len(r)==2*int(n) and sum('0' not in t[8] for t in r)==2*int(h)
    assert len({t[5] for t in r})==int(starts)
    assert len({t[5] for t in r}&focus11)==int(focuscount)
    if [gap,left,right]==['1','2','2'] and name=='排0.90':
        assert [n,h,focuscount]==['16','14','4']
        assert {t[5] for t in r if t[8]=='0'}=={'K07.03','K14.04','K15.01','K13.21'}
    if name.startswith('排') and [gap,left,right]==['2','3','3']:
        assert {t[5] for t in r if t[8]=='00'}=={'K04.10','K07.28'} and len(r)==2
ctx27=read('surround27.tsv')
assert len(ctx27)==450
for name in ['初号','排0.90']:
    zero={r[1] for r in ctx27 if r[0]==name and r[8]=='0'}
    assert {'K09.17','K09.18','K11.12','K16.16',*['K12.'+str(t) for t in range(10,15)]}<=zero
b27=read('border27.tsv')
assert len(b27)==276
assert {r[1]for r in b27}==focus11|{r[0] for r in xxvii['review27']}
def border27(v):
    return {(r[1],r[4]):r[5] for r in b27 if r[2]=='1' and r[0]==v}
y27,n27=border27('Y57'),border27('N25')
assert len(y27)==56 and y27.keys()==n27.keys()
assert [sum(y27[k]==n27[k]==v for k in y27) for v in ('通','断','行边')]==[19,7,10]
assert {k for k in y27 if {y27[k],n27[k]}=={'通','断'}}=={('K12.28','上')}
h27=xxvii['harmony27']
matches27=[t for t in h27 if t[-1]!='—']
assert len(matches27)==5 and sum(t[-1]=='1' for t in matches27)==1
assert {(t[1][16:],t[5][-3:]) for t in matches27}=={('288','341'),('311-144','341'),('311-222','361')}
assert all(t[5]==t[2+int(t[-1])] for t in matches27)
stems27=read('stems27.tsv')
assert [len(read(n+'27.tsv')) for n in ('stems','examples','switch','context')]==[72,242,160,63]
assert [sum(r[0]==src and r[2]=='3' for r in stems27)for src in ('W','R61','S71','S72')]==[1,0,6,6]
for name,stem,nt,*cols in stems27:
    assert sum(x!='0' for x in cols[::2])==int(nt)
    assert all((x=='0' and y=='—') or int(x)==len(y.split()) for x,y in zip(cols[::2],cols[1::2]))
wife27=read('wife27.tsv')
assert len(wife27)==23 and len(read('wives27.tsv'))==90
for tier in ['排0.80','排0.85','排0.90','排0.93','排0.95']:
    hit=[r for r in wife27 if r[0]==tier]
    assert {r[1] for r in hit}=={'K03.12','K03.26','K08.09','K12.15'}
    assert all((r[5]=='1')==(r[1]=='K12.15')for r in hit)
p27=read('pairing27.tsv')
assert len(p27)==6
assert [r[-1]for r in p27]==['同称','同称','同排','同排','同称','同排']
for ver,extent,*scores27,top27 in p27:
    assert top27==['同称','同排','交叉'][scores27.index(max(scores27))]
for i,word in enumerate(['女眷','嫁辞','三妻','两姓','名末','妻称','墓地','掩闭','归顺','孝与和','葬辞'],241):
    assert word in ''.join(pages[i].split()),(i+1,word)
xxviii=js5('twentyeighth')
for name,n in [('small',77),('gloss',120),('cases',21),('review',28),('reading',99),
               ('witness',60),('sources',74),('couple',124)]:
    rows=xxviii[name+'28']
    assert read(name+'28.tsv') == rows and len(rows) == n,name
    assert len({tuple(r if name=='couple' else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxviii['review28']]==[r[:2] for r in xxvii['review27']]
assert all(r[2]!=t[2] for r,t in zip(xxviii['review28'],xxvii['review27']))
assert all(r[4]!=t[4] for r,t in zip(xxviii['cases28'],xxvii['cases27']))
assert [i for r in xxviii['reading28'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxviii['reading28'])==11
assert sum('未译' in r[2] for r in xxviii['reading28'])==6
assert {original11[i][0] for r in xxviii['cases28'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxviii['gloss28']}
proof28={w[0] for w in xxviii['witness28']}
for code,span,*rest in xxviii['witness28']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof28 for r in xxviii['cases28'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof28 for r in xxviii['gloss28'])
assert all(r[5] in proof28 for r in read('errata28.tsv'))
assert len(read('errata28.tsv'))==14
assert all(len(r)==10 and r[8].startswith('http') for r in xxviii['sources28'])
assert all(k in xxviii['ids28'] for k in '218 288 144 222 254 122 021 247 311 151 290 368 060 061 261 051 323 085 081 135 166 373'.split())
inv28=read('inventory28.tsv')
assert len(inv28)==477 and sum(bool(r[4]) for r in inv28)==470
assert sum(r[3]=='有' for r in inv28)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv28)==98
assert all(u[3]==v[3] for u,v in zip(inv27,inv28))
assert all(t[2] and t[3] and t[4] and t[5].startswith('http') for t in xxviii['small28'])
assert sum(bool(t[1])for t in xxviii['small28'])==45
assert {r[0]for r in xxviii['sources28']} >= {x.split(':')[0] for r in xxviii['witness28'] for x in r[5].split('，')}
assert [len(read(n+'28.tsv')) for n in ('double','expanded','edges','shift','ning','repeat','formula')]==[236,42,138,828,30,15,84]
for edition in ('底录','试校'):
    unit=[r for r in xxviii['couple28'] if r[0]==edition]
    assert len(unit)==62 and sum(r[5]!='隔' for r in unit)==36
    u=[r for r in unit if r[5]!='隔' and r[1]=='XY']
    assert len(u)==9 and sum(r[3]=='162-339-033-254' and r[8]=='251-122-162' for r in u)==5
    assert [r[2] for r in u if r[10]=='异']==['W1.8.31']
    for span,n in (('直又',36),('直又隔',62)):
        rows=[r for r in read('double28.tsv') if r[0]==edition and r[2]==span]
        assert sum(int(r[5]) for r in rows)==n
        if n==62:assert len({(r[3],r[4])for r in rows})==56
        assert [r[3:5] for r in rows if min(map(int,r[6:8]))>1]==[['162-339-033-254','251-122-162']]
b28=read('edges28.tsv')
assert {r[0] for r in b28}==focus11|{r[0]for r in xxviii['review28']}
assert len({(r[0],r[3])for r in b28})==138
for r in b28:
    if r[7]=='—':assert r[6]=='行端'
    else:
        shifts=[s for s in read('shift28.tsv')if s[0]==r[6]]
        assert len(shifts)==9 and sum(max(abs(int(t))for t in s[-2:])<=2 for s in shifts)==int(r[7]),r
f28=[r for r in b28 if r[1]=='1']
assert len(f28)==56 and sum(r[7]=='9'for r in f28)==38 and sum(r[7]=='—'for r in f28)==10
assert sum(r[7]=='9'and r[4:6]==['断','断'] for r in f28)==7
assert {r[0]+r[3]for r in f28 if r[7]=='0'}=={'K08.12下','K13.35下','K16.16上','K18.04下','K18.13上'}
assert [(r[4],r[5],r[7])for r in b28 if r[0]=='K12.13']==[('断','变','9'),('通','通','9')]
for r in read('repeat28.tsv'):
    assert r[1]==r[-1] and max(map(float,r[2:7]))==float(r[int(r[1])+1])
order28=read('order28.tsv')
assert len(order28)==72 and all(int(t[9])==502-int(t[6]) for t in order28)
for size,better in (('2',6),('3',12),('5',12)):
    z={(r[0],r[1],r[2],r[3]):float(r[7]) for r in order28 if r[6]==size}
    assert len(z)==24 and sum(v>z[a,b,c,'K12.10'] for (a,b,c,k),v in z.items() if k=='K12.11')==better
assert all(65<=int(t[-1])<=118 for t in order28 if t[3]=='K12.10' and t[6]=='5')
for i,word in enumerate(['孝','南院','索引','婚事','女孩','病故','将军','公主','使动','四房','石婆','九次'],252):
    assert word in ''.join(pages[i].split()),(i+1,word)
xxix=js5('twentyninth')
for name,n in [('small',70),('gloss',159),('cases',21),('review',28),('reading',99),
               ('witness',58),('sources',78),('roles',19)]:
    rows=xxix[name+'29']
    assert read(name+'29.tsv') == rows and len(rows) == n,name
    assert len({tuple(r if name=='roles' else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxix['review29']]==[r[:2] for r in xxviii['review28']]
assert all(r[2]!=t[2] for r,t in zip(xxix['review29'],xxviii['review28']))
assert all(r[4]!=t[4] for r,t in zip(xxix['cases29'],xxviii['cases28']))
assert [i for r in xxix['reading29'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxix['reading29'])==11
assert sum('未译' in r[2] for r in xxix['reading29'])==6
assert {original11[i][0] for r in xxix['cases29'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxix['gloss29']}
proof29={w[0] for w in xxix['witness29']}
for code,span,*rest in xxix['witness29']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof29 for r in xxix['cases29'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof29 for r in xxix['gloss29'])
assert all(r[5] in proof29 for r in read('errata29.tsv'))
assert len(read('errata29.tsv'))==18
assert all(len(r)==10 and r[8].startswith('http') for r in xxix['sources29'])
assert all(k in xxix['ids29'] for k in '186 149 051 189 290 244 257 080 341 247 349 361 061 261 122'.split())
inv29=read('inventory29.tsv')
assert len(inv29)==477 and sum(bool(r[4]) for r in inv29)==470
assert sum(r[3]=='有' for r in inv29)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv29)==98
assert all(u[3]==v[3] for u,v in zip(inv28,inv29))
assert all(t[2] and t[3] and t[4] and t[5].startswith('http') for t in xxix['small29'])
assert sum(bool(t[1])for t in xxix['small29'])==40
assert {r[0]for r in xxix['sources29']} >= {x.split(':')[0] for r in xxix['witness29'] for x in r[5].split('，')}
assert all(len(r)==9 and all(r) and set(r[-1].split())<=proof29 for r in xxix['roles29'])
assert [len(read(n+'29.tsv')) for n in ('blind','bands','prior','search','tokens','window','finals','gate','family')]==[138,828,12,45,136,126,221,224,24]
blind29=read('blind29.tsv')
assert {r[0] for r in blind29}==focus11|{r[0]for r in xxix['review29']}
bands29=read('bands29.tsv')
assert len({tuple(r[:4])for r in bands29})==828
lines29={r[0]for r in bands29}
assert len(lines29)==92
for r in blind29:
    if r[4]=='行端':
        assert r[8]=='—'
        continue
    trials=[max(map(int,t[-2:])) for t in bands29 if t[0]==r[4]]
    assert len(trials)==9 and sum(i<=2 for i in trials)==int(r[8])
zeros29={r[4]for r in blind29 if r[1]=='1' and r[7:9]==['0','0']}
assert zeros29=={'K08.12','K13.35','K16.15','K18.04','K18.12'}
prev29=read('prior29.tsv')
assert all(r[7]=='9' and r[4]!=r[5] for r in prev29)
assert sum(r[8]=='0' for r in prev29)==10
assert {r[0]for r in prev29 if r[13]=='9'}>=zeros29
assert [(r[0],r[13]) for r in prev29 if r[13]!='9']==[('K15.22','5')]
assert [r[2:4] for r in read('search29.tsv') if r[0]=='百五升'][:4]==[['350','764'],['351','167'],['798','990'],['904','556']]
group29=[r for r in read('finals29.tsv') if r[0]=='W' and r[3]=='261-051-122']
assert len(group29)==24 and len({r[2]for r in group29})==18
assert [r[1]for r in group29 if '□' in r[2]]==['W0.12.10']
assert len({r[2]for r in group29 if '□' not in r[2]})==17
assert [r[1]for r in group29 if r[2]=='244-154']==['W3.16.9']
gate29=[r for r in read('gate29.tsv') if r[1:3]==['061-261','051-122']]
assert len(gate29)==4 and all(r[3]=='0' for r in gate29)
rite29=[r for r in read('window29.tsv') if r[3]=='218']
assert len(rite29)==18 and [r[0] for r in rite29 if r[4]=='283-080-372-152']==['W1.28.10','W3.7.2']
for i,word in enumerate(['迎柩','十一月','过栏','智先','因病','崩','移','二十三处','招讨','四人','九后','九合'],264):
    assert word in ''.join(pages[i].split()),(i+1,word)
xxx=js5('thirtieth')
for name,n in [('small',48),('gloss',149),('cases',21),('review',28),('reading',99),
               ('witness',54),('sources',81),('roles',22)]:
    rows=xxx[name+'30']
    assert read(name+'30.tsv') == rows and len(rows) == n,name
    assert len({tuple(r if name=='roles' else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxx['review30']]==[r[:2] for r in xxix['review29']]
assert all(r[2]!=t[2] for r,t in zip(xxx['review30'],xxix['review29']))
assert all(r[4]!=t[4] for r,t in zip(xxx['cases30'],xxix['cases29']))
assert [i for r in xxx['reading30'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxx['reading30'])==11
assert sum('未译' in r[2] for r in xxx['reading30'])==6
assert {original11[i][0] for r in xxx['cases30'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxx['gloss30']}
proof30={w[0] for w in xxx['witness30']}
for code,span,*rest in xxx['witness30']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof30 for r in xxx['cases30'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof30 for r in xxx['gloss30'])
assert all(r[5] in proof30 for r in read('errata30.tsv'))
assert len(read('errata30.tsv'))==20
assert all(len(r)==10 and r[8].startswith('http') for r in xxx['sources30'])
assert all(k in xxx['ids30'] for k in '186 149 051 189 290 244 257 080 341 247 349 361 061 261 122'.split())
inv30=read('inventory30.tsv')
assert len(inv30)==477 and sum(bool(r[4]) for r in inv30)==470
assert sum(r[3]=='有' for r in inv30)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv30)==98
assert all(u[3]==v[3] for u,v in zip(inv29,inv30))
assert all(t[2] and t[3] and t[4] and t[5].startswith('http') for t in xxx['small30'])
assert sum(bool(t[1])for t in xxx['small30'])==47
assert {r[0]for r in xxx['sources30']} >= {x.split(':')[0] for r in xxx['witness30'] for x in r[5].split('，')}
assert all(len(r)==9 and all(r) and set(r[-1].split())<=proof30 for r in xxx['roles30'])
assert [len(read(n+'30.tsv')) for n in ('retrieve','portion','local','held','shape','count','order','decree','lost','infer','span','dates')]==[3006,12,1002,1002,304,101,73,58,23,40,15,8]
loc30={(r[0],r[1]):r for r in read('local30.tsv')}
assert len(loc30)==1002
sus30={r[0]for r in xxx['review30']}
for way,first,inside in [('阎找提',495,28),('提找阎',492,25)]:
    hits={k for (k,w),r in loc30.items() if w==way and r[4]=='1'}
    assert len(hits)==first and len(hits & sus30)==inside
assert {k:loc30[k,'提找阎'][4] for k in sus30-hits}=={'K05.27':'32','K10.15':'4','K17.01':'2'}
for k,dx in [('K18.09',2),('K18.10',3),('K18.11',2),('K18.13',3)]:
    assert int(loc30[k,'阎找提'][2])==dx and int(loc30[k,'提找阎'][2])==-dx
assert [r[6:8]for r in read('held30.tsv') if r[:2]==['K18.13','去疑']]==[['32','236']]
scores30={(r[0],r[1],r[2],r[3]):float(r[6]) for r in read('shape30.tsv')}
for ed in ('Y57','N25'):
    for mode in ('定宽','方格'):
        assert scores30[ed,mode,'K12.12','二'] < scores30[ed,mode,'K12.12','三']
        assert scores30[ed,mode,'K12.09','四'] > scores30[ed,mode,'K12.09','三']
# Self-recognition of known forms is weak. Never infer a reading from the comparison alone.
assert sum(scores30[ed,m,k,'二']>scores30[ed,m,k,'三'] for ed in ('Y57','N25')
           for m in ('定宽','方格') for k in ('K10.06','K11.24','K17.11'))==2
orient30=read('orient30.tsv')
axis30=read('axis30.tsv')
assert len(orient30)==3006 and len(axis30)==6
assert len({tuple(r[:3]) for r in orient30})==3006
for ed,rad,na,nb,won,n,low,e11,e12,n_above in axis30:
    rows=[r for r in orient30 if r[:2]==[ed,rad]]
    a=[float(r[4]) for r in rows if r[3]=='二']
    b=[float(r[4]) for r in rows if r[3] in ('三','四','弟样')]
    assert len(rows)==501 and len(a)==int(na)==3 and len(b)==int(nb)==13
    assert len(a)*len(b)==int(n)==39 and min(a)==float(low)
    assert sum((i>j)+0.5*(i==j) for i in a for j in b)==float(won)
    assert [float(r[4]) for r in rows if r[3]=='待验']==[float(e11),float(e12)]
    assert max(float(e11),float(e12))<min(a)
    assert sum(float(r[4])>=min(a) for r in rows)==int(n_above)
assert [float(r[4])for r in axis30]==[26,28,28,25,27,29]
blank30=[r for r in read('infer30.tsv') if r[0]=='南院']
assert len(blank30)==17
assert {r[1] for r in blank30 if r[5]=='0'}=={'W1.16.23','W1.24.9','W1.27.46'}
assert all(r[-1]==r[2]=='283-257' and r[1] not in r[6].split() for r in blank30 if r[5]!='0')
spans30={r[0]:r[3].split()for r in read('span30.tsv')}
assert spans30['Z11.25'][:3]==spans30['Z25.2'][:3]==['E299','E3CF','E4F1']
assert spans30['Z23.8'][:7]==spans30['Z36.3'][:7]
assert spans30['W0.28.15'][1:3]==spans30['W1.33.17'][:2]
days30=read('dates30.tsv')
assert [r[:1]+r[3:7]for r in days30 if r[4]!=r[5]]==[['弘用释文','14','庚申','庚戌','24']]
assert int(days30[-1][3])-int(days30[-2][3])==6
assert [r[1]for r in xxx['small30']if r[0]==xxx['ids30']['182']]==['']
for i,word in enumerate(['迎柩','义信','庚戌','同穴','亲称','残块','仁懿','使撰','郭三','令公','女称','九后','石缘'],276):
    assert word in ''.join(pages[i].split()),(i+1,word)

xxxi=js5('thirtyfirst')
for name,n in [('small',74),('gloss',152),('cases',21),('review',28),('reading',99),
               ('witness',61),('sources',86),('roles',19)]:
    rows=xxxi[name+'31']
    assert read(name+'31.tsv') == rows and len(rows) == n,name
    assert len({tuple(r if name=='roles' else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxxi['review31']]==[r[:2] for r in xxx['review30']]
assert all(r[2]!=t[2] for r,t in zip(xxxi['review31'],xxx['review30']))
assert all(r[4]!=t[4] for r,t in zip(xxxi['cases31'],xxx['cases30']))
assert [i for r in xxxi['reading31'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxxi['reading31'])==11
assert sum('未译' in r[2] for r in xxxi['reading31'])==6
assert {original11[i][0] for r in xxxi['cases31'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxxi['gloss31']}
proof31={w[0] for w in xxxi['witness31']}
for code,span,*rest in xxxi['witness31']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof31 for r in xxxi['cases31'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof31 for r in xxxi['gloss31'])
assert all(r[5] in proof31 for r in read('errata31.tsv'))
assert len(read('errata31.tsv'))==17
assert all(len(r)==10 and r[8].startswith('http') for r in xxxi['sources31'])
assert all(k in xxxi['ids31'] for k in '186 149 051 189 290 244 257 080 341 247 349 361 061 261 122'.split())
inv31=read('inventory31.tsv')
assert len(inv31)==477 and sum(bool(r[4]) for r in inv31)==470
assert sum(r[3]=='有' for r in inv31)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv31)==98
assert all(u[3]==v[3] for u,v in zip(inv30,inv31))
assert all(t[2] and t[3] and t[4] and t[5].startswith('http') for t in xxxi['small31'])
assert sum(bool(t[1])for t in xxxi['small31'])==66
assert {r[0]for r in xxxi['sources31']} >= {x.split(':')[0] for r in xxxi['witness31'] for x in r[5].split('，')}
assert all(len(r)==9 and all(r) and set(r[-1].split())<=proof31 for r in xxxi['roles31'])
check31 = {'mask':2862,'pair':361,'part':720,'ends':136,'children':12,'second':44,
           'scribe':35,'actions':56,'twins':27,'cycles':4,'lunations':21,'elapsed':5}
for name,n in check31.items():
    assert len(read(name+'31.tsv'))==n,name
for way,top,marked in [('阎找提',491,24),('提找阎',488,25)]:
    pool={r[1]:r for r in read('mask31.tsv') if r[0]==way and r[4]!='上下'}
    pool.update({r[1]:r for r in read('mask31.tsv') if r[0]==way and r[4]=='上下'})
    assert len(pool)==501
    ok={k for k,r in pool.items() if r[6]=='1'}
    assert len(ok)==top and len(ok & {r[0] for r in xxxi['review31']})==marked
    assert focus11-ok=={'K08.01'}
assert [r[2] for r in read('ends31.tsv') if r[6]!='1']==['K16.27']
parts31=read('part31.tsv')
assert [int(r[-1]) for r in parts31 if r[0]=='中央' and r[2]=='K12.13' and r[3]=='K09.17']==[2,3]
assert [int(r[-1]) for r in parts31 if r[0]=='外沿' and r[2]=='K12.13' and r[3]=='K09.17']==[47,13]
assert [r[2] for r in read('twins31.tsv')[:11] if r[7]=='0']==['3','5','8','10']
ord31=[r for r in read('second31.tsv') if r[2]!='无']
assert len(ord31)==10 and [(r[1],r[5][-3:])for r in ord31 if r[4]!='—']==[
    ('135','341'),('135','341'),('134','361'),('166','361'),('167','341')]
assert [r[0]for r in read('second31.tsv') if r[7]=='异']==['W2.9.4']
verbs31=[r[3]for r in read('actions31.tsv')]
stem31=[x[:-4]for x in verbs31 if x.endswith('-261-051-122')]
assert len(stem31)==24 and len(set(stem31))==18
assert {x for x in stem31 if x+'-290'in verbs31}=={'011-261-051'}
assert not {'060-261-051-122','061-261-051-122'} & set(verbs31)
assert [r[3]for r in read('scribe31.tsv')if r[0]=='W1.2.17']==['W1.3.1']
assert [r[4:7]for r in read('cycles31.tsv')if r[-2]=='1']==[['乙丑','甲申','庚寅']]
assert sum(r[2]=='乙丑' for r in read('lunations31.tsv'))==15
assert [r[:2]for r in read('elapsed31.tsv') if r[2]=='甲申']==[['118','124']]
tails31=read('tails31.tsv')
assert len(tails31)==45 and sum(r[5]=='122' for r in tails31)==25
assert [(r[0],r[1],r[6]) for r in tails31 if r[4]=='—' and r[5]=='122']==[('W1.7.22','029-041','W1.23.18')]
ends_by_prefix31={}
for r in tails31:
    ends_by_prefix31.setdefault(r[4],set()).add(r[5])
assert {p for p,s in ends_by_prefix31.items() if '122' in s and len(s)>1 and p!='—'}=={'011','355','029-041','028-041','161-262','326'}
assert ends_by_prefix31['326']=={'122','290-205','069-361','189-290'}
for i,word in enumerate(['甲戌','乙丑','同穴','壬申','张袭庆','耶律固','图古辞','仲志','杨节','夫人','室鲁','太师','八行首'],289):
    assert word in ''.join(pages[i].split()),(i+1,word)

xxxii=js5('thirtysecond')
for name,n in [('small',66),('gloss',147),('cases',21),('review',28),('reading',99),
               ('witness',29),('sources',89),('roles',19)]:
    rows=xxxii[name+'32']
    assert read(name+'32.tsv') == rows and len(rows) == n,name
    assert len({tuple(r if name=='roles' else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxxii['review32']]==[r[:2] for r in xxxi['review31']]
assert all(r[2]!=t[2] for r,t in zip(xxxii['review32'],xxxi['review31']))
assert all(r[4]!=t[4] for r,t in zip(xxxii['cases32'],xxxi['cases31']))
assert [i for r in xxxii['reading32'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxxii['reading32'])==11
assert sum('未译' in r[2] for r in xxxii['reading32'])==6
assert {original11[i][0] for r in xxxii['cases32'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxxii['gloss32']}
proof32={w[0] for w in xxxii['witness32']}
for code,span,*rest in xxxii['witness32']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof32 for r in xxxii['cases32'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof32 for r in xxxii['gloss32'])
assert all(r[5] in proof32 for r in read('errata32.tsv'))
assert len(read('errata32.tsv'))==13
assert all(len(r)==10 and r[8].startswith('http') for r in xxxii['sources32'])
assert all(k in xxxii['ids32'] for k in '186 149 051 189 290 244 257 080 341 247 349 361 061 261 122'.split())
inv32=read('inventory32.tsv')
assert len(inv32)==477 and sum(bool(r[4]) for r in inv32)==470
assert sum(r[3]=='有' for r in inv32)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv32)==98
assert all(u[3]==v[3] for u,v in zip(inv31,inv32))
assert all(t[2] and t[3] and t[4] and t[5].startswith('http') for t in xxxii['small32'])
assert sum(bool(t[1])for t in xxxii['small32'])==66
assert {r[0]for r in xxxii['sources32']} >= {x.split(':')[0] for r in xxxii['witness32'] for x in r[5].split('，')}
assert all(len(r)==9 and all(r) and set(r[-1].split())<=proof32 for r in xxxii['roles32'])
stems32=read('stems32.tsv')
assert [r[0]for r in stems32 if r[3:5]==['251-084-205','052-334-361']]==['W1.1.50','W1.35.20']
assert [sum(r[3]==x for r in stems32) for x in ['368','369','368-144','369-144']]==[8,1,0,0]
sizes32={'stems':26,'kin':84,'marry':10,'titles':31,'bridge':72,'reuse':36,'rules':133,
         'frames':1002,'trim':9018,'others':6966}
for tbl,n in sizes32.items():
    assert len(read(tbl+'32.tsv'))==n,tbl
rules32=read('rules32.tsv')
for letter,counts in zip('ABCDEFGH',[(8,12,3),(5,5,3),(4,23,3),(3,8,2),(2,8,1),(4,8,3),(9,23,5),(23,12,4)]):
    assert tuple(sum(int(r[i]) for r in rules32 if r[0]==letter)for i in (-3,-2,-1))==counts
    assert all(int(r[-1])==int(r[-2])*int(r[-3])for r in rules32)
kin32={r[0]:r for r in read('kin32.tsv')}
assert sum(r[3]=='134-140' for r in kin32.values())==8
assert kin32['W1.7.43'][3:6]==['134-140','162-236-341','311-168']
assert kin32['W1.12.1'][2:6]==['247','134-140','311-151-290','135']
assert [r[7]for r in read('reuse32.tsv') if r[0]=='W1.30.37']==list('1100')
assert [i+1 for i,r in enumerate(read('reuse32.tsv')[-12:])if r[-1]=='1']==[1,2,4,6,7,9,11]
br32=read('bridge32.tsv')
assert sum(r[2:4]==['G006','G037'] for r in br32)==5
assert [r[0]for r in br32 if r[2:5]==['G072','G037','G088']]==['K12.07']
fr32=read('frames32.tsv')
for dr,total,key in [('阎找提',3,'K07.04'),('提找阎',5,'K11.17')]:
    group32=[r for r in fr32 if r[0]==dr]
    assert len(group32)==501 and sum(r[5]=='9' for r in group32)==total
    assert {r[1]for r in group32 if r[2]=='1'}=={r[0]for r in xxxii['review32']}
    assert all(r[5]!='9' for r in group32 if r[2]=='1')
    assert [r[1]for r in group32 if r[8]=='9']==[key]
    assert [r[5]for r in group32 if r[1]in {'K18.10','K18.13'}]==['0','0']
for i,word in enumerate(['排行','孙','详稳','郎君','王芝','突吕不','副部署','迎柩','仲恭','大妻','九次'],302):
    assert word in ''.join(pages[i].split()),(i+1,word)

xxxiii=js5('thirtythird')
for name,n in [('small',64),('gloss',188),('cases',21),('review',28),('reading',99),
               ('witness',32),('valency',14),('sources',89),('roles',19)]:
    rows=xxxiii[name+'33']
    assert read(name+'33.tsv') == rows and len(rows) == n,name
    assert len({tuple(r if name in ('roles','valency') else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxxiii['review33']]==[r[:2] for r in xxxii['review32']]
assert all(r[2]!=t[2] for r,t in zip(xxxiii['review33'],xxxii['review32']))
assert all(r[4]!=t[4] for r,t in zip(xxxiii['cases33'],xxxii['cases32']))
assert [i for r in xxxiii['reading33'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxxiii['reading33'])==11
assert sum('未译' in r[2] for r in xxxiii['reading33'])==6
assert {original11[i][0] for r in xxxiii['cases33'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxxiii['gloss33']}
proof33={w[0] for w in xxxiii['witness33']}
for code,span,*rest in xxxiii['witness33']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof33 for r in xxxiii['cases33'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof33 for r in xxxiii['gloss33'])
assert all(r[5] in proof33 for r in read('errata33.tsv'))
assert len(read('errata33.tsv'))==13
assert all(len(r)==10 and r[8].startswith('http') for r in xxxiii['sources33'])
assert all(k in xxxiii['ids33'] for k in '186 149 051 189 290 244 257 017 255 230 247 349 361 061 261 122'.split())
inv33=read('inventory33.tsv')
assert len(inv33)==477 and sum(bool(r[4]) for r in inv33)==470
assert sum(r[3]=='有' for r in inv33)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv33)==98
assert all(u[3]==v[3] for u,v in zip(inv32,inv33))
assert all(t[2] and t[3] and t[4] and t[5].startswith('http') for t in xxxiii['small33'])
assert sum(bool(t[1])for t in xxxiii['small33'])==61
assert {r[0]for r in xxxiii['sources33']} >= {x.split(':')[0] for r in xxxiii['witness33'] for x in r[5].split('，')}
assert all(len(r)==9 and all(r) and set(r[-1].split())<=proof33 for r in xxxiii['roles33'])
sizes33={'forecast':13,'outcome':13,'compare':25,'contrasts':13,'predict':10020,'test':277,
         'coverage':50,'rate':88,'maximal':74,'forks':19,'heights':16,'halves':160,
         'cuts':964,'segment':12,'audit':28,'insert':2,'reveal':18,'order':16,'dilie':48,
         'nouns':41,'verbs':38,'tails':104,'follow':71}
tables33={k:read(k+'33.tsv') for k in sizes33}
for k,n in sizes33.items():
    assert n==len(tables33[k]),k
for k in ['forecast','outcome','valency']:
    if k!='forecast':assert all(r[-1] in proof33 for r in read(k+'33.tsv'))
assert [r[:2] for r in tables33['forecast']]==[r[:2] for r in tables33['outcome']]
assert [r[0] for r in tables33['audit']]==[r[0] for r in xxxiii['review33']]
assert {tuple((r[0],r[1],r[-1]))for r in tables33['insert']}=={('W1.11.14','W1.11.15','017-255')}
assert tables33['dilie'][14][:3]==['W1.11.14a','W1.11.15','017-255']
assert all(r[1]=='W1.11.'+str(i) for i,r in enumerate(tables33['dilie'],1))
assert all(r[-1]=='1' for r in tables33['reveal'])
assert len({tuple(sorted([r[0],r[3]])) for r in tables33['reveal']})==9
assert sum(r[5]=='017-255' for r in tables33['order'])==7
assert sum(r[5:7]==['017-255','189-122']for r in tables33['order'])==2
assert all((len(grp:= [r for r in tables33['follow'] if r[1]==t]),sum(r[-1]=='合'for r in grp))==(a,b) for t,a,b in [('028-189-069-205',4,3),('244-175-179',3,2),('251-084',2,1),('251-084-205',2,2),('134-140',8,3),('311-151-290',12,8)])
fo33={r[0]:r for r in tables33['forks']}
assert fo33['K11.17'][4:6]==['0.1271','0']
assert [r[0] for r in tables33['forks'] if r[1]=='—' and int(r[5])>=5]==['K13.35','K14.13','K14.25','K15.06']
assert [float(r[-1])>=.85 for r in tables33['compare'][:6]]==[False,True,True,True,True,False]
assert sum(r[0]=='爱85' and int(r[3])>=4 for r in tables33['maximal'])==7
assert [r[0] for r in tables33['maximal'] if r[1:4]==['K08.15','K12.05','4']]==['爱80','爱85','爱90']
assert all(r[12]=='1' for r in tables33['halves'] if r[1]=='待考' and r[4:6]==['39','上'])
cv33={r[0]:r[3:]for r in tables33['coverage']}
assert all(not any(s.startswith('全合') for s in cv33[r[0]]) for r in xxxiii['cases33'][:15])
assert all(any(s.startswith('全合') for s in cv33['K12.0'+str(i)][3:]) for i in range(5,9))
assert all(not int(r[5])for r in tables33['predict'] if r[:2]==['爱85','4'] and r[4]=='K12.05')
for i,word in enumerate(['奉','189','追撰','郎君','墓','掩','韩高十','一格','中界','太师','女儿','贯穿','0.939'],313):
    assert word in ''.join(pages[i].split()),(i+1,word)

xxxiv=js5('thirtyfourth')
for name,n in [('small',70),('gloss',225),('cases',21),('review',28),('reading',99),
               ('witness',51),('valency',18),('sources',90),('roles',24)]:
    rows=xxxiv[name+'34']
    assert read(name+'34.tsv') == rows and len(rows) == n,name
    assert len({tuple(r if name in ('roles','valency') else r[:1]) for r in rows}) == n
assert [r[:2] for r in xxxiv['review34']]==[r[:2] for r in xxxiii['review33']]
assert all(r[2]!=t[2] for r,t in zip(xxxiv['review34'],xxxiii['review33']))
assert all(r[4]!=t[4] for r,t in zip(xxxiv['cases34'],xxxiii['cases33']))
assert [i for r in xxxiv['reading34'] for i in grouping(r[0])]==list(range(501))
assert sum(r[2].count('□') for r in xxxiv['reading34'])==11
assert sum('未译' in r[2] for r in xxxiv['reading34'])==6
assert {original11[i][0] for r in xxxiv['cases34'] for i in grouping(r[0])}==focus11
assert focus11 <= {r[0] for r in xxxiv['gloss34']}
proof34={w[0] for w in xxxiv['witness34']}
for code,span,*rest in xxxiv['witness34']:
    assert (span=='小字字表' or grouping(span)) and all(rest),code
    assert all(u.startswith(('https://','http://')) for u in rest[-1].split()),code
assert all(set(r[-1].split('、'))<=proof34 for r in xxxiv['cases34'])
assert all(set(re.findall(r'[EHVS][0-9]{2}',r[3]))<=proof34 for r in xxxiv['gloss34'])
assert all(r[5] in proof34 for r in read('errata34.tsv'))
assert len(read('errata34.tsv'))==8
assert all(len(r)==10 and r[8].startswith('http') for r in xxxiv['sources34'])
assert all(k in xxxiv['ids34'] for k in '186 149 051 189 290 244 257 017 255 230 247 349 361 061 261 122'.split())
inv34=read('inventory34.tsv')
assert len(inv34)==477 and sum(bool(r[4]) for r in inv34)==470
assert sum(r[3]=='有' for r in inv34)==370
assert sum(r[3]=='缺' and r[1]=='契丹小字' for r in inv34)==98
assert all(u[3]==v[3] for u,v in zip(inv33,inv34))
assert all(t[2] and t[3] and t[4] and t[5].startswith('http') for t in xxxiv['small34'])
assert sum(bool(t[1])for t in xxxiv['small34'])==67
assert {r[0]for r in xxxiv['sources34']} >= {x.split(':')[0] for r in xxxiv['witness34'] for x in r[5].split('，')}
assert all(len(r)==9 and all(r) and set(r[-1].split())<=proof34 for r in xxxiv['roles34'])
sizes34={'forecast':13,'outcome':13,'chambers':37,'hold':228,'shape':228,'seams':336,
         'ranks':1476,'gaps':405,'runs':18,'pairs':168,'strings':9,'register':30,'zindex':107,'after':117}
tables34={name:read(name+'34.tsv') for name in sizes34}
for name,n in sizes34.items():
    assert len(tables34[name])==n and len({len(r) for r in tables34[name]})==1,name
assert [r[:2] for r in tables34['forecast']]==[r[:2] for r in tables34['outcome']]
assert all(r[-1] in proof34 for r in tables34['outcome']+xxxiv['valency34'])
assert '□〔试补之〕' in dict((r[0],r[2])for r in xxxiv['reading34'])['K15.12-18']
assert all(r[2]==s[2] for r,s in zip(xxxiii['reading33'],xxxiv['reading34'])
           if r[0] not in {'K11.14-18','K12.04-09','K13.34-36','K14.12-13','K15.06-11','K15.12-18'})
for k,hits,whole in [('K13.35',5,2),('K14.13',6,4),('K14.25',6,4),('K15.06',6,4),('K11.17',1,2),('K12.07',2,3)]:
    assert sum(r[-1]=='子' for r in tables34['shape'] if r[1]==k and r[3]=='右')==hits
    assert sum(r[-1]=='子' for r in tables34['hold'] if r[1]==k and r[3]=='全')==whole
assert {r[0]for r in tables34['chambers'] if r[6]=='开脚' and r[8]=='G037'}=={'K15.17'}
assert sum(r[6]=='闭底' for r in tables34['chambers'])==22
assert sum(r[6]=='开脚' for r in tables34['chambers'])==11
assert [int(r[1]) for r in tables34['strings']]==[0,0,0,1,2,2,3,9,1]
assert [r[2] for r in tables34['ranks'] if r[1]=='K15.16']==['E5B0']*3
assert [r[2] for r in tables34['ranks'] if r[1]=='K15.17']==['E5F9']*3
for size in ('16','24','32'):
    group34=[r for r in tables34['pairs'] if r[:2]==[size,'川']]
    assert {r[2]for r in group34 if r[7]=='E7B1'}=={r[0]for r in tables33['forks'] if r[1]=='子' or int(r[5])>0}
    assert sum(r[7]=='E3CF'for r in group34)==8
    assert {r[2]for r in group34 if r[5]!=r[7]}==({'K02.26','K14.13','K15.06'} if size=='24' else set())
edges34=tables34['seams']
accepted34=[r for r in edges34 if r[24]=='两格左右皆升']
assert all((min(map(float,r[14:20]))>0)==(r in accepted34) for r in edges34)
assert len({tuple(r[:2]) for r in edges34})==42
assert len(accepted34)==31 and len({tuple(r[:2])for r in accepted34})==16
assert len({k for r in accepted34 for k in r[:2]}&{r[0]for r in xxxiv['review34']})==13
assert [r[5]for r in accepted34 if r[0]=='K13.35']==['-3','-2','-1']
proposals34=[r for r in tables34['gaps'] if float(r[6])>=.5]
assert len(proposals34)==27 and max(float(r[8]) for r in proposals34)==.3423
following34=tables34['after']
assert len({r[2]for r in following34})==13
assert sum(len(r[3].split())for r in following34 if r[:2]==['32','K11.18'])==26
for size in ('16','24','32'):
    opts34=[r for r in following34 if r[:2]==[size,'K11.18']]
    assert [next(r[2]for r in opts34 if r[i]=='1') for i in (-4,-3,-2,-1)]==['E4E3','E4F1','E4E3','E4F1']
    assert [r[-3]for r in following34 if r[0]==size and r[1]!='K11.18' and r[2]=='E4F1']==['8','8']
idx34={r[0]:r for r in tables34['register']}
assert {r[7]for r in idx34.values() if r[2]=='1099'}=={'544','1772','486','1833'}
assert [idx34['JU38-'+str(i)][2] for i in range(27,30)]==['1542','1099','1833']
assert idx34['JU8-45'][7]==idx34['JU38-47'][7]=='385'
assert {r[0] for r in idx34.values() if r[2]=='2097'}=={'JU36-46','JU38-47','HU26-12'}
for i,word in enumerate(['石婆','开脚','口底','右足','1315','何乃','夫人','2097','E7B1','四房','乃样','179','使留'],326):
    assert word in ''.join(pages[i].split()),(i+1,word)
print('OK | 339 pages | 501 K, 230 H | 99 segments | 51 comparisons | 24 examples | 18 valency rows | 28 frames | 4656 cards')
