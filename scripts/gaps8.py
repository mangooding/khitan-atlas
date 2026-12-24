"""Hold out complete passages. Search the rest of the stone for both flanks in order."""
from build import read,put
from revisit import grouping
def run():
    rows=read("khitan.tsv")
    keys=[r[0]for r in rows]
    cases=[r[0] for r in read('cases8.tsv')]
    cases+=['K09.17-18','K10.13-14','K06.01-03','K04.13-14','K08.01-02','K08.16-17','K16.16-17','K15.16-17']
    out=[]
    for expand in (False,True):
        parts=[]
        for key,g,*_ in rows:
            for x in (['G068','G052'] if expand and g=='G112' else [g]):
                parts.append((key,x))
        pos=[k for k,g in parts]
        seq=[g for k,g in parts]
        for case in cases:
            block=[keys[i] for i in grouping(case)]
            a=pos.index(block[0]);b=len(pos)-pos[::-1].index(block[-1])
            for left in range(1,4):
                for right in range(1,4):
                    if a<left or b+right>len(pos):continue
                    for start in range(left,len(seq)-right+1):
                        if seq[start-left:start]!=seq[a-left:a]:continue
                        for width in range(7):
                            end=start+width
                            if seq[end:end+right]!=seq[b:b+right]:continue
                            if set(pos[start-left:end+right]) & set(pos[a-left:b+right]):continue
                            out.append(['析日於' if expand else '原号',case,left,right,' '.join(seq[a-left:a]),' '.join(seq[b:b+right]),pos[start-1],pos[end],width,' '.join(seq[start:end])or '∅','是' if seq[a:b]==seq[start:end]else '否'])
    return out
if __name__=='__main__':
    put('gaps8.tsv','底本 遮段 前长 后长 前文 后文 另例前末 另例后首 间长 间文 原形全同',run())
