"""Cross-check table dimensions, evidence links, counts and web data in this edition."""
import csv
import json
import re
from PIL import Image
from pypdf import PdfReader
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
pdf=PdfReader(ROOT/'paper'/'xiao-xiaozhong.pdf')
assert len(pdf.pages)==42 and '万彬' in pdf.metadata.title
assert all(len(p.extract_text())>550 for p in pdf.pages)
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
assert '四种排法' in pdf.pages[12].extract_text().replace(' ','').replace('\n','')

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
assert all(k4 in ''.join(pdf.pages[n-1].extract_text().split()) for k4,n in [('诸男孩',23),('第三日',24),('在北',25),('0.346',26),('K16.01',27),('K13.07',28),('1394',29)])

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
    assert word in ''.join(pdf.pages[n].extract_text().split()),(n+1,word)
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
    assert word in ''.join(pdf.pages[i].extract_text().split()),i+1
print('OK | 42 pages | H230 K501 | 99 segments | 30 new comparisons | 41 frames | 284 paths | 4656 atlas entries')
