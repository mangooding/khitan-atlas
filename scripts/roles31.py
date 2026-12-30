"""Word boundaries, ordinal endings and attribution in eight archived transcriptions."""
import sys,csv
from pathlib import Path
from substitute26 import wiki
from joint24 import DATA


def table(name,head,rows):
    with (DATA/(name+'31.tsv')).open('w',encoding='utf8',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(head.split())
        out.writerows(rows)


def scan(folder):
    pairs=[(k,'-'.join(b)) for k,b in wiki(Path(folder))]
    pos={k:i for i,(k,b)in enumerate(pairs)}
    assert len(pos)==len(pairs)
    both=[]
    nums={'134','135','166','167','368','369'}
    child='311-151-290'
    people='020-084-131-344 334-131-172'.split()
    def get(i,j):
        if 0<=i+j<len(pairs) and pairs[i][0].split('.')[0]==pairs[i+j][0].split('.')[0]:
            return pairs[i+j]
        return ('—','—')
    bridge=[];names=[];item=[];verb=[];tails=[]
    for i,(k,t)in enumerate(pairs):
        def seq(m,n):
            return [get(i,j)[1] for j in range(m,n+1)]
        if t==child:
            item.append([k]+seq(-1,4))
        if t in nums:
            prefix='直承' if get(i,-1)[1]==child else ('隔男称' if seq(-2,-1)==[child,'122-254']else '无')
            expected={'134':'361','166':'361','135':'341','167':'341'}.get(t,'—')
            for h in range(1,21):
                key,u=get(i,h)
                if u in nums|{child,'—'}:
                    bridge.append([k,t,prefix,expected,'—','—','—','—',u]);break
                if u in ('162-236-341','162-236-361'):
                    bridge.append([k,t,prefix,expected,key,u,h,('合' if expected==u[-3:] else '异')if expected!='—' else '—','次'])
                    break
            else:
                bridge.append([k,t,prefix,expected,'—','—','—','—','到界'])
        if seq(0,1)==people or t in ('308-189-123','283-257','017-255','017-255-121-341'):
            names.append([k,' '.join(seq(-2,-1)),t,get(i,1)[0],' '.join(seq(1,5))])
        if '261-051-' in t:
            pre,ending=t.split('261-051-',1)
            left=pre.rstrip('-')
            # Test joining only where the suffix occupies its own block and
            # the resulting string is attested as a full block elsewhere.
            joined=get(i,-1)[1]+'-'+t if not left else None
            compare=' '.join(loc for loc,whole in pairs if whole==joined)
            tails.append([k,get(i,-1)[1],t,get(i,1)[1],left or '—',ending,compare or '—'])
        if t.startswith(('060-','061-','308-','011-')) or t.endswith(('-261-051-290','-261-051-122')):
            verb.append([k,*seq(-2,2)])
    for a,b,size in [('W1.30.30','W1.31.9',11),('W1.12.32','W1.30.30',5),
                     ('W1.12.33','W1.13.12',6),('W1.2.15','W3.3.32',5)]:
        for j in range(size):
            ka,x=get(pos[a],j);kb,y=get(pos[b],j)
            shared=[]
            for t,f in zip(x.split('-'),y.split('-')):
                if t!=f:break
                shared.append(t)
            both.append([a,b,j+1,ka,x,kb,y,int(x==y),'-'.join(shared)or'—'])
    table('children','所在 上 本 下一 下二 下三 下四',item)
    table('second','所在 数 前项 假定尾 所见 第二 距 判 至',bridge)
    table('scribe','所在 上二 本 下位 下五',names)
    table('tails','所在 前块 本块 后块 前段 末段 跨前块合写对照',tails)
    table('actions','所在 前二 前一 本 后一 后二',verb)
    table('twins','甲起 乙起 次 甲 甲形 乙 乙形 相同 同首',both)
    print(len(pairs),list(map(len,(item,bridge,names,verb,both))))
    print([(r[0],r[2],r[6:8])for r in bridge if r[2]!='无'or r[5]!='—'])
    print([(r[0],r[3])for r in names if r[2]==people[0]])
    assert len(pairs)==4169
    for code in ('W','W1','W3'):
        stems={r[3].rsplit('-',1)[0]for r in verb if r[0].startswith(code)and r[3].endswith('-261-051-122')}
        print(code,len(stems),[x for x in stems if any(r[3]==x+'-290' and r[0].startswith(code) for r in verb)])


if __name__=='__main__':
    scan(sys.argv[1])
