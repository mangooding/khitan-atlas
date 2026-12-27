"""Masked middle with left/right clues at fixed distances. No phonetic labels."""
from collections import defaultdict,Counter
from rect10 import corp
from build import read,put
from revisit import grouping


def run():
    text=read('khitan.tsv')
    split=next(rows[0] for name,rows in corp(text,{})if name=='分形连读')
    focus={i for r in read('cases14.tsv') for i in grouping(r[0])}
    banned=focus|{i for r in read('review14.tsv') for i in grouping(r[0])}
    names=[k for k,v in split]
    assert len(banned)==69
    answers=[]
    ledger=[]
    for setting in ('原号','分形','禁疑','异足','行内'):
        forms=[g for k,g,*_ in text] if setting=='原号' else [
            {'K13.36':'G098末','K03.15':'G046三'}.get(k,g) for k,g in split]
        if setting=='异足':
            forms[names.index('K12.07')]='G037伸足'
        deny=set()if setting in ('原号','分形')else banned
        clues=defaultdict(list)
        for a in (1,2,3):
            for b in (1,2,3):
                eligible={}
                bypair=defaultdict(list)
                for i in range(a,len(forms)-b):
                    lines=set(k[:3]for k in names[i-a:i+b+1])
                    if setting=='行内' and len(lines)>1:
                        continue
                    eligible[i]=lines
                    # A donor may not use disputed positions, even in skipped slots.
                    if not deny.intersection(range(i-a,i+b+1)):
                        bypair[forms[i-a],forms[i+b]].append(i)
                for i in eligible:
                    pair=forms[i-a],forms[i+b]
                    for j in bypair[pair]:
                        if eligible[i].isdisjoint(eligible[j]):
                            clues[i].append((a,b,j))
                            if i in focus or setting=='禁疑':
                                ledger.append([setting,names[i],a,b,*pair,names[j],forms[j],forms[i]])
        for i in range(1,len(names)-1):
            if setting!='禁疑' and i not in focus:
                continue
            donors=sorted({j for _,_,j in clues[i]})
            got={forms[j] for j in donors}
            status='无例' if not got else '失' if forms[i] not in got else '中' if len(got)==1 else '并'
            answers.append([setting,names[i],'待考' if i in focus else '另疑' if i in banned else '对照',
                            forms[i],len(clues[i]),len(donors),len({names[j][:3]for j in donors}),
                            ' '.join(sorted(got))or '—',status])
    put('offset15.tsv','条件 字位 用途 初组 合数 供位数 供行数 候选 结果',answers)
    put('matches15.tsv','条件 字位 左距 右距 左组 右组 供位 供组 初组',ledger)
    for group in ['待考','对照']:
        print(group,Counter(r[-1]for r in answers if r[2]==group and r[0]=='禁疑'))
    print([r[1:]for r in answers if r[0]=='禁疑' and r[2]=='待考' and r[-1]!='无例'])


if __name__=='__main__':
    run()
