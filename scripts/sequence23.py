"""Exact adjacency and distance in the eight frozen transcriptions.
Positions indicate opportunities for comparison and never supply sentence boundaries.
"""
import sys
from pathlib import Path
from corpus12 import REVS, parse, num
from cuts23 import read, put

FOUR = {'368','369','247-097','247-236','254-236','368-205','247-236-172','247-236-341','247-236-361','254-236-341','254-236-361','247-273','369-144'}
KIN = {'021-350-140','021-247-140','241-033-222-140','251-252-016-140','192-222'}
ACT = {'222-261-372-262','186-149-051-122','186-149-051-123','186-149-051-189-123',
       '061-261-051-122','060-261-051-122','061-261-051-189-123','162-341','162-107'}
CAVE = {'222-169-149','222-169-304','222-246-304','222-246-302','220-354'}

# A broad screen, then require an overt -140 kin term, a grave and a later
# candidate predicate. A window is measured in blocks, not parsed as a clause.
UNITS=set('026 027 134 135 166 167 368 369 029 030 085 086 141 441 007 008 033 034 240 422'.split())

def windows(data):
    kin=[i for i,(_,x,t) in enumerate(data) if t=='称谓类' and x.endswith('-140')]
    tomb=[i for i,(_,_,t) in enumerate(data) if t=='墓等']
    act=[i for i,(_,_,t) in enumerate(data) if t=='动作类']
    for n,(addr,x,_) in enumerate(data):
        if x not in (UNITS|FOUR):continue
        prefix=[addr,x,data[n+1][1] if n+1<len(data) else '—']
        # Keep all shortest spans for this number, and all ties within a span.
        hits=[(a-min(k,t,n)+1,k,t,a) for k in kin for t in tomb
              for a in act if max(k,t,n)<a]
        if not hits:
            yield prefix+['—']*5
            continue
        length=min(z[0] for z in hits)
        for size,k,t,a in hits:
            if size==length:
                yield prefix+[data[j][0] for j in (k,t,a)]+[size,
                    ' '.join(z[1] for z in data[min(k,t,n):a+1]) if size<=32 else '…']

def group(x):
    if x in FOUR: return '四类'
    if x in KIN: return '称谓类'
    if x in ACT: return '动作类'
    if x in CAVE: return '穴等'
    if x.startswith(('251-084','133-018','053-196')) or x.split('-')[0]=='358':return '墓等'
    return ''

def collect(root):
    out=[]; closest=[]; spans=[]; all_count=0; columns=0
    for w,rev in enumerate(REVS):
        data=[]
        for j,s in enumerate(parse(root/f'w{w}.html',rev),1):
            columns+=1
            chunks=['-'.join(num(x))for x in s.split() if num(x)]
            data.extend([(f'W{w}.{j}.{i+1}',x,group(x)) for i,x in enumerate(chunks)])
        all_count+=len(data)
        spans.extend(windows(data))
        for i,(a,x,kind) in enumerate(data):
            if not kind:continue
            def side(lo,hi):
                return ' '.join(t for _,t,_ in data[max(0,lo):hi]) or '—'
            out.append([a,kind,x,side(i-3,i),side(i+1,i+4)])
            if kind!='四类':continue
            row=[a,x]
            for tags in [('称谓类',),('墓等','穴等'),('动作类',)]:
                hits=[j for j,r in enumerate(data)if r[2] in tags]
                if hits:
                    j=min(hits,key=lambda b:abs(i-b))
                    row.extend([data[j][0],j-i])
                else:row.extend(['—','—'])
            closest.append(row)
    assert (all_count,columns)==(4169,145)
    put('span','数位 数形 紧后 领属 墓称 动作 含端块数 卅二块内原序',spans)
    put('terms','位置 类 形号 前三 后三',out)
    put('four','位置 四形 近称谓 距称谓 近墓穴 距墓穴 近动作 距动作',closest)

def echoes():
    a=read('khitan')
    out=[]
    for i,(k,sign,*_) in enumerate(a):
        if sign not in ('G072','G075','G136','G158','G088','G028'): continue
        z=a[max(i-4,0):i+4]
        out.append([k,sign,z[0][0],z[-1][0],' '.join(x[1] for x in z)])
    put('echo','位置 初号 起 讫 初号连列',out)

if __name__=='__main__':
    echoes()
    if len(sys.argv)>1:collect(Path(sys.argv[1]))
