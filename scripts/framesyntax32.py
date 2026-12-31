"""Check exact block frames, then remove the title or position and predict again.
W1 column numbers are the project's diplomatic text, not normalized book citations.
"""
import sys
from pathlib import Path
from collections import Counter
from substitute26 import wiki
from frames32 import table
from joint24 import read

def scan(folder):
    a=[(k,'-'.join(b))for k,b in wiki(Path(folder))]
    assert len(a)==4169
    words=dict(a)
    jur='134-140'
    ord2='162-236-341'
    elder='133-186'
    child='311-168'
    children='311-151-290'
    lok={'205','217','179'}
    lord='028-189-069'
    join='372-366-'
    kin=[];give=[];same=[];titles=[];rules=[]
    def get(i,h):
        j=i+h
        return a[j][1] if 0<=j<len(a) and a[i][0][:2]==a[j][0][:2] else '—'
    for i,(k,v) in enumerate(a):
        pre=[get(i,j)for j in (-2,-1)]
        post=[get(i,j)for j in (1,2,3)]
        if v in {jur,ord2,elder,child,children,child+'-339','247','162-236-361-140'}:
            kin.append([k,*pre,v,*post])
        if v.startswith(join) or (pre[1] in {'244-175-179',lord+'-205','028-339-205'}):
            give.append([k,*pre,v,*post,'是'if pre[1].split('-')[-1] in lok else '否'])
        if v.startswith(('244-175-',lord+'-')) or v in {lord,'247-246-354-144','334-131-172'}:
            titles.append([k,*pre,v,*post])
    # Check each phrase both forward and backward, at all valid starts.
    # The predictor recognises only raw forms. False positives remain in the table.
    def match(a,b):
        return all(x==y or y.endswith('*') and x.startswith(y[:-1]) for x,y in zip(a,b))
    for code,left,right in [('A',[jur],[children]),('B',['247',jur],[ord2,child]),
                             ('C',[child+'-339'],[child]),('D',['244-175-179'],[join+'*']),
                             ('E',['247-246-354-144','244-175-179'],[join+'*']),
                             ('F',[lord+'-205'],[join+'*']),('G',[ord2],[child]),
                             ('H',[child],[children])]:
        for i,(k,v)in enumerate(a):
            l=[get(i,j)for j in range(len(left))]
            r=[get(i,j)for j in range(len(left),len(left)+len(right))]
            if '—' in l+r:continue
            x=match(l,left);y=match(r,right)
            if x or y:rules.append([code,k,' '.join(left),' '.join(right),' '.join(l),' '.join(r),int(x),int(y),int(x and y)])
    # Both observations at a repeated title are retained, including the one far from the bride list.
    for first,second,w in [('W1.7.42','W1.8.10',4),('W1.8.10','W1.8.35',4),
                            ('W1.8.35','W1.10.30',4),('W1.10.30','W1.11.'+str(sum(k.startswith('W1.11.') for k in words)),4),
                            ('W1.30.37','W1.36.4',4),('W0.29.5','W1.31.26',4),
                            ('W1.30.30','W1.31.9',12)]:
        for h in range(w):
            i=list(words).index(first)+h;j=list(words).index(second)+h
            assert a[i][0][:2]==first[:2] and a[j][0][:2]==second[:2]
            same.append([first,second,h+1,*a[i],*a[j],int(a[i][1]==a[j][1])])
    # Compare the same locative in the title and the colophon. Include singletons and negatives.
    stems=[]
    for i,(k,v) in enumerate(a):
        if v in {'368','369','368-144','369-144','247-273','326','052-334-361'} or v.startswith('251-084') or '310-349' in v:
            stems.append([k,get(i,-2),get(i,-1),v,get(i,1),get(i,2),get(i,3)])
    hdr='所在 前二 前一 此块 后一 后二 后三'
    table('stems',hdr,stems)
    table('kin',hdr,kin)
    table('marry',hdr+' 前末在三形内',give)
    table('titles',hdr,titles)
    table('reuse','甲起 乙起 次 甲位 甲块 乙位 乙块 同',same)
    table('rules','式 起位 查左 查右 实左 实右 见左 见右 合',rules)
    print('kin/marry/titles/reuse/rules',list(map(len,(kin,give,titles,same,rules))))
    for k in 'ABCDEFGH':
        print(k,[sum(r[j]for r in rules if r[0]==k)for j in (-3,-2,-1)])
    # All positions having at least one of the internal labels. Order can cross a column.
    db=read('khitan')
    c=Counter(r[1]for r in db)
    output=[]
    for i,r in enumerate(db):
        if r[1]not in {'G037','G072','G006','G075','G060','G088','G158','G136','G028'}:continue
        def entry(h):
            return db[i+h][1] if 0<=i+h<len(db)else '—'
        output.append([r[0],entry(-2),entry(-1),entry(0),entry(1),entry(2),c[entry(0)],
                       sum((x[1],y[1])==(entry(-1),entry(0))for x,y in zip(db,db[1:])),
                       sum((x[1],y[1])==(entry(0),entry(1))for x,y in zip(db,db[1:]))])
    table('bridge','位置 上二 上一 此格 下一 下二 同编数 前对数 后对数',output)
    print('bridge',len(output))

if __name__=='__main__':
    scan(sys.argv[1])
