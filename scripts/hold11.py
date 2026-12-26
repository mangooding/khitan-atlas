"""Whole-monument holdouts for the ten identified triplets. A comparison set, not a corpus census."""
from collections import Counter
from build import put
examples=[
('萧','7.12','兄','B05'),('祺','15.46','兄','B05'),('北大王','17.27','兄','B01'),
('祺','9.09','坐','B05'),('祺','15.23','坐','B05'),('习涅','6.05','牛','B04'),
('习涅','18.16','牛','B04'),('昌允','8.05','尤','B02'),('昌允','9.12','尤','B02'),
('準','31.11','E33D','B03')]
def mode(seq):
    c=Counter(seq)
    return ' '.join(sorted(k for k in c if c[k]==max(c.values())))
def output(seq):
    for book,pos,letter,ref in seq:
        others=[(b,g)for b,_,g,_ in seq if b!=book]
        top=mode([g for b,g in others])
        distinct=mode([g for b,g in set(others)])
        yield [book,pos,letter,ref,len(others),sum(g==letter for b,g in others),
               len({b for b,g in others if g==letter}),top,distinct,
               '中' if top==letter else '并' if letter in top.split() else '失',
               '中' if distinct==letter else '并' if letter in distinct.split() else '失']
if __name__=='__main__':
    put('hold11.tsv','碑 午起位 第四形 对勘 余例 余同例 余同碑 按例并首 各碑每形一次 按例结果 按碑形结果',list(output(examples)))
