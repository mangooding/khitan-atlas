"""十八校。查名册里的数词、葬辞的双块与萧志亲属语。见 data/eighteenth.md。"""
from pathlib import Path
import sys

from events17 import read, DATA
import csv


def write(name, fields, rows):
    with (DATA / (name + '18.tsv')).open('w', encoding='utf8', newline='') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)


def positions():
    # 只取志石初编形号，不读汉译栏。不把拟出的例子增列为标准。
    data = read('khitan')
    index = {r[0]: i for i,r in enumerate(data)}
    def series(pos, width):
        start = index[pos]
        assert data[start+width-1][0][:3] == pos[:3]
        return [r[1] for r in data[start:start+width]]
    four = series('K12.09', 1)[0]
    models = [('诸男孩','K12.28',4),('去前二形','K12.30',2),
              ('女儿候选','K13.34',2),('之子','K12.20',2),
              ('重提首妻后四形','K08.15',4)]
    seats = []
    for label,key,length in models:
        model = series(key, length)
        matches = [r[0] for i,r in enumerate(data[:-length+1])
                   if r[0][:3] == data[i+length-1][0][:3] and series(r[0],length) == model]
        for j in (0,1):
            # j = 0 贴四，j = 1 中间空出一格。
            start = data[index['K12.09']-j-length][0]
            check = series(start, length)
            seats.append([label,key,' '.join(model),' '.join(matches),j,start,
                          ' '.join(check),sum(a==b for a,b in zip(model,check)),length])
    assert [r[0] for r in data if r[1]==four] == ['K05.06','K07.23','K10.29','K12.09']
    write('seats','比较项 原位 形号 全志同串起点 距四空几格 待比起点 待比形号 同位同号 总长',seats)
    # 枚举五房各项总数，不任意选子集去凑数。
    nums = read('houses18')
    cohorts = []
    for k,func in [('房数',lambda m,f:1),('有出',lambda m,f:int(m+f>0)),
                   ('无出',lambda m,f:int(m+f==0)),('男',lambda m,f:m),
                   ('女',lambda m,f:f),('子女',lambda m,f:m+f)]:
        cells = [func(int(r[2]),int(r[3])) for r in nums]
        cohorts.append([k,*cells,sum(cells)])
    write('sums','项目 一房 二房 三房 四房 五房 合计',cohorts)


def scan(root):
    from corpus12 import parse,num,REVS
    count = {'026','027','134','135','166','167','368','369'}
    tally = []
    for w,rev in enumerate(REVS):
        for j,line in enumerate(parse(root / f'w{w}.html',rev),1):
            s = ['-'.join(num(t)) for t in line.split() if num(t)]
            for i,t in enumerate(s):
                a,b = s[max(0,i-4):i], s[i+1:i+5]
                typ = detail = ''
                if t.startswith('139-174-') or t=='139-174':
                    typ = '139-174'
                    detail = '接礼也' if b[:2]==['218','283-080-372-152'] else '其余'
                elif t=='311-151-290':
                    typ = '孩子们'
                    if b[:1] and b[0] in count:
                        detail = '紧接数'
                    elif len(b)>1 and b[0]=='122-254' and b[1] in count:
                        detail = '隔男复数候选接数'
                    else:
                        detail = '其余'
                elif t in ('368','369'):
                    typ,detail = '四','无点' if t=='368' else '有点'
                elif t=='019':
                    typ,detail = '单块019','据上下文另判'
                elif t=='222-261-372-262':
                    typ,detail = '启候选','前接墓形' if a and a[-1] in ('251-084','133-018') else '其余'
                elif t.startswith(('171-051-','214-051-','186-149-051-')):
                    typ,detail = '掩闭比形',t.split('-')[-1]
                if typ:
                    tally.append([f'W{w}.{j}.{i+1}',typ,' '.join(a),t,' '.join(b),detail])
    write('syntax','位置 检索项 前四块 本块 后四块 列内位置或末号',tally)


if __name__=='__main__':
    positions()
    if len(sys.argv)>1:
        scan(Path(sys.argv[1]))
