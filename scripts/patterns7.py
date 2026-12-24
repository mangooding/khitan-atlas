"""Conservative same-line tests using the first concordance, no merges of look-alikes."""
from build import read,put
from collections import defaultdict
from itertools import combinations
def tests7():
 rows=read('khitan.tsv')
 index={k:g for k,g,*_ in rows}
 g=list(index.values());keys=list(index)
 def spans(pat):
  n=len(pat)
  return [k for i,k in enumerate(keys)if g[i:i+n]==list(pat) and k[:3]==keys[i+n-1][:3]]
 ns=defaultdict(lambda:[set(),set()])
 for i in range(1,len(g)):
  if keys[i][:3]!=keys[i-1][:3]:continue
  ns[g[i]][0].add(g[i-1]);ns[g[i-1]][1].add(g[i])
 forks=[]
 for x,y in combinations(sorted(ns),2):
  for l in sorted(ns[x][0]&ns[y][0]):
   for r in sorted(ns[x][1]&ns[y][1]):
    seq=[(l,x),(l,y),(x,r),(y,r),(l,x,r),(l,y,r)]
    forks.append([l,x,y,r,*[' '.join(spans(s)) or '—'for s in seq]])
 patterns=['G072 G037','G072 G145','G145 G052','G072 G037 G052','G184 G100','G184 G119','G184 G100 G006','G184 G119 G006','G006 G126 G127','G084 G119','G100 G125','G124 G125 G084','G026 G082 G026','G026 G188','G006 G006','G006 G037','G021 G037','G037 G088','G107 G108 G070','G052 G069','G052 G069 G068 G070','G028 G087','G101 G136','G060 G136','G040 G006']
 pos=[]
 for pat in patterns:
  hit=spans(pat.split())
  pos.append([pat,len(hit),' '.join(hit) or '—'])
 dates=[]
 for k in ('K11.19-32','K17.08-15','K09.01-12','K16.21-27','K07.18-24'):
  line,end=k.split('-');start=keys.index(line);s=rows[start:keys.index(k[:4]+end)+1]
  series=[j for j,t in enumerate(s)if t[2]in ('年','月','日','日於')]
  assert len(series)==3
  units=[s[a:b+1]for a,b in zip([0,series[0]+1,series[1]+1],series)]
  for i,u in enumerate(units):
   assert len(u)>=2
   dates.append([k,u[-1][2],u[0][0],' '.join(x[1]for x in u),''.join(x[2]for x in u),''.join(x[2]for x in u if x[2] not in set('甲乙丙丁戊己庚辛壬癸子丑寅卯辰巳午未申酉戌亥蛇'))])
 # Mask each of the 501 positions. Other occurrences must be in a single line,
 # must not overlap the withheld window and must preserve both neighbours.
 masks=[]
 for n,key in enumerate(keys):
  for radius in range(1,8):
   start=n-radius
   if start<0 or n+radius>=len(g) or keys[start][:3]!=keys[n+radius][:3]:break
   options=[j for j in range(radius,len(keys)-radius)
    if abs(j-n)>radius*2 and keys[j-radius][:3]==keys[j+radius][:3] and
    g[j-radius:j]==g[start:n] and g[j+1:j+radius+1]==g[n+1:n+radius+1]]
   if not options:break
   masks.append([key,radius,g[n],' '.join(keys[j]for j in options),' '.join(g[j]for j in options),
      '是' if g[n]in [g[j]for j in options]else '否'])
 return {'masks7':('留空位置 每侧长度 原形 成例字位 成例形号 原形见于成例',masks),'forks7':('左 甲 乙 右 左甲 左乙 甲右 乙右 左甲右 左乙右',forks),'contexts7':('同一行内序列 次数 起点',pos),'dates7':('范围 分项 起位 形列 刘注 去干支与蛇',dates)}
if __name__=='__main__':
 for name,(header,records) in tests7().items():
  put(name+'.tsv',header,records)
  print(name,len(records))
