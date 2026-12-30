"""Concordance for the funeral clauses. Citation tokens and witnesses are kept separate."""
import sys
from collections import defaultdict
from pathlib import Path
from substitute26 import source, wiki
from parallel29 import write

starts=('244-257-080','247-349','254-349','261-019-137','020-067-15','021-067-15',
        '171-051','214-051','186-149','139-174','283-080-372','061-261','061-254',
        '060-261','060-254','244-154-261','161-366-051','260-236','260-237')
ends=('261-051-122','254-051-122','051-189-290','051-290','051-189','051-189-123')

def run(folder,files):
    corpora=[('W',list(wiki(Path(folder))))]
    for name,file in zip(('R61','S71','S72'),files,strict=True):
        corpora.append((name,list(source(name,file))))
    items=[]; matches=[]; frame=[]; facts=[]; tails=[]
    for name,raw in corpora:
        words=[(k,'-'.join(r)) for k,r in raw]
        index=defaultdict(list)
        for i,(key,b) in enumerate(words):
            index[b].append(key)
            if (b.startswith(starts) or b in ('218','368') or b.endswith(ends)):
                if name=='W':
                    def at(j):
                        if 0<=j<len(words) and words[j][0].split('.')[0]==key.split('.')[0]:
                            return words[j][1]
                        return '—'
                    frame.append([key,at(i-2),at(i-1),b,at(i+1),at(i+2)])
                for end in ends:
                    if b.endswith('-'+end):
                        items.append([name,key,b[:-1-len(end)],end,b])
        for start in ('061-261','061-254','060-261','060-254','186-149','139-174','244-154-261','161-366'):
            for suffix in ('051-122','051-123','051-189-122','051-189','051-290','051-189-290','051-189-123'):
                loc=index.get(start+'-'+suffix,[])
                matches.append([name,start,suffix,len(loc),' '.join(loc) or '—'])
        for b,loc in sorted(index.items()):
            if b.startswith(starts):
                facts.append([name,b,len(loc),' '.join(loc)])
        for e in ends:
            group=[t for t in items if t[0]==name and t[3]==e]
            roots=sorted(set(t[2] for t in group))
            tails.append([name,e,len(group),len(roots),' '.join(roots) or '—'])
    write('gate','来源 前形 末段 次 位置',matches)
    write('window','位 前二 前 本 下 下二',frame)
    write('tokens','来源 原串 次 位置',facts)
    write('finals','来源 位置 前形 末段 本',items)
    write('family','来源 末段 次 前形数 前形',tails)


if __name__=='__main__':
    run(sys.argv[1],sys.argv[2:])
