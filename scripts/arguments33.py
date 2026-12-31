"""Look for a single omitted block in parallel formulae. Do not patch W0–W7 in place."""
import sys, re
from pathlib import Path
from collections import defaultdict
from substitute26 import wiki
from predict33 import table

def scan(folder):
    corpus=[(k,'-'.join(t))for k,t in wiki(folder)]
    assert len(corpus)==4169
    def block(i,h=0):
        a=i+h
        return corpus[a][1] if 0<=a<len(corpus) and corpus[a][0][:2]==corpus[i][0][:2] else '—'
    # Consecutive blocks, including column turns, within one inscription.
    def span(i,a,b):return tuple(block(i,h)for h in range(a,b))
    edits=[];control=[];edict=[];terms=[];verbs=[];digits=[]
    long=defaultdict(list)
    ok=lambda ts:all(re.fullmatch(r'[0-9]{3}(-[0-9]{3})*',t) for t in ts)
    endings=['051-122','051-123','051-189-122','051-189-123','051-290','051-189-290']
    noun={'311-151-290','251-084','251-084-205','251-084-140','133-018','189-184-222','052-334-361'}
    numbers={'134','135','166','167','368','369'}
    for i,(k,t)in enumerate(corpus):
        if ok(span(i,-4,2)):
            long[span(i,-4,0)+(block(i,1),)].append(i)
        if t=='283-257':
            edict.append([k,*span(i,-3,4)])
        if t in noun:
            how=('直接' if block(i,1)in numbers else '隔男称' if block(i,1)=='122-254' and block(i,2)in numbers else '其他')
            digits.append([k,*span(i,-2,3),how])
        if t.startswith(('372-366-','308-','186-149-051-','171-051-','222-261-372-','061-254-','061-261-','060-261-','295-186-149-051-')):
            verbs.append([k,*span(i,-2,3),block(i,-1).split('-')[-1]])
        if ok([t]):
            for e in endings:
                if t.endswith('-'+e):terms.append([k,t[:-len(e)-1],e,t])
    for i,(k,t)in enumerate(corpus):
        for skip in [0,1]:
            key=span(i,-4,0)+(block(i,skip),)
            for j in long.get(key,[]):
                if abs(j-i)<6:continue
                prev=' '.join(key[:-1])
                if skip==0:edits.append([corpus[i-1][0],k,prev,t,corpus[j][0],block(j)])
                else:control.append([k,prev,key[-1],corpus[j][0],block(j),t,int(t==block(j))])
    # Test a form selected before inspecting the next block. This checks block strings, not senses.
    links=[]
    targets={'028-189-069-205':'372-366','244-175-179':'372-366','251-084':'222-261-372-262',
             '251-084-205':'052-334-361','133-018':'222-261-372-262','283-257':'017-255',
             '017-255':'189-122','134-140':'311-151-290','311-151-290':'数词'}
    for i,(k,t)in enumerate(corpus):
        if t not in targets:continue
        guess=targets[t];actual=block(i,1)
        if actual=='—' or not ok([actual]):outcome='另存'
        else:
            hit=(actual in numbers if guess=='数词' else
                 actual.startswith('372-366-') if guess=='372-366' else actual==guess)
            outcome='合' if hit else '不合'
        links.append([k,t,guess,corpus[i+1][0] if actual!='—' else '—',actual,outcome])
    table('follow','位置 给定 预期后块或开头 后位 实见 核对',links)
    table('insert','前位 后位 前四 后块 供位 拟补',edits)
    table('reveal','遮位 前四 后块 供位 预测 实录 同',control)
    table('order','位置 上三 上二 上一 中 下一 下二 下三',edict)
    table('nouns','位置 上二 上一 中 下一 下二 后接二三四',digits)
    table('verbs','位置 上二 上一 中 下一 下二 上一末形',verbs)
    table('tails','位置 前段 收尾 原录',terms)
    print('insert reveal order nouns verbs tails',*map(len,[edits,control,edict,digits,verbs,terms]))
    # Record both block coordinates. Superscript a designates an insertion after the old block.
    align=[]
    for i,(k,t)in enumerate(corpus):
        if not k.startswith('W1.11.'):continue
        m=int(k.split('.')[-1])
        align.append([k,'W1.11.'+str(m+int(m>=15)),t,'原录'])
        if m==14:align.append([k+'a','W1.11.15','017-255','校补，卢周附摹及凯恩196页'])
    table('dilie','旧位或插入点 校位 原字 说明',align)
    print(len(align))

if __name__=='__main__':
    scan(Path(sys.argv[1]))
