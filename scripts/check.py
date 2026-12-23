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
assert len(pdf.pages)==22 and '万彬' in pdf.metadata.title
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
print('OK | H230 K501 | 93 segments | 43+77-27 positions | 148 frames | 43 comparisons | 22 pages')
