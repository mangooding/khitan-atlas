"""十七校。历日反算、分段次序、四个限定词串。见 data/seventeenth.md。"""
import csv
import sys
from pathlib import Path
from itertools import product
from datetime import date

DATA = Path(__file__).resolve().parents[1] / 'data'


def read(name):
    with (DATA / (name + '.tsv')).open(encoding='utf-8-sig') as f:
        return list(csv.reader(f, delimiter='\t'))[1:]


def write(name, fields, rows):
    with (DATA / (name + '17.tsv')).open('w', encoding='utf8', newline='') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)


def calendar():
    cycle = ['甲乙丙丁戊己庚辛壬癸'[i%10] + '子丑寅卯辰巳午未申酉戌亥'[i%12] for i in range(60)]
    rows = read('calendar')
    # 只给前月朔干支与本日干支。历表推算一栏不参与枚举。
    probes = [(3, '辽史卷23 大康三年二月', '壬午'), (8, '辽史卷25 大安五年十一月', '丁卯')]
    tests = []
    for idx, title, shuo in probes:
        row = rows[idx]
        for size, day in product([29, 30], range(1, 31)):
            delta = size + day - 1
            gz = cycle[(cycle.index(shuo) + delta) % 60]
            if gz == row[7] or str(day) == row[4]:
                tests.append([title, shuo, row[0], row[7], size, day, delta, gz,
                              int(row[7] == gz), int(str(day) == row[4])])
    assert len(tests) == 6
    write('checkday','前月 朔 志位 日干支 前月天数 本月日序 距朔 推得 干支合 日序合',tests)
    phases = []
    for a, b in [(0,1),(2,9),(9,3),(2,3),(3,8),(11,12)]:
        phases.append([rows[a][0], rows[b][0], int(rows[b][14])-int(rows[a][14])])
    write('interval','甲 乙 相距日数',phases)
    # 每个纪年都保留早晚两解。三年四月无日，不把朔当卒日。
    orders = []
    for a, b in product([4,5],[6,7]):
        for mode, ix in [('四至十一行',[0,1,2,3,a,b,8]),('含十六十七行',[0,1,2,3,a,b,8,9,10])]:
            dates = [date.fromisoformat(rows[i][8] if i==b else rows[i][12]) for i in ix]
            assert all(d.year != dates[5].year for d in dates if d != dates[5])
            rev = [(ix[i],ix[j]) for i,t in enumerate(dates) for j in range(i+1,len(ix)) if t>dates[j]]
            orders.append([mode,rows[a][2],rows[b][2],len(rev),' '.join(rows[x][0]+'>'+rows[y][0] for x,y in rev) or '无'])
    write('orders','范围 二年 三年 逆序对数 志次在前而时日在后',orders)


def scan(root):
    from corpus12 import parse,num,REVS
    found = []
    for w,rev in enumerate(REVS):
        for j,line in enumerate(parse(root / f'w{w}.html',rev),1):
            blocks = ['-'.join(num(t)) for t in line.split() if num(t)]
            for i,t in enumerate(blocks):
                kinds = []
                if t in ('159','159-205') and '081' in blocks[max(0,i-4):i]:
                    kinds.append('月后四块内日形')
                if t == '028-189-069-205':
                    kinds.append('郎君於')
                if t == '020-161-131':
                    kinds.append('药候选')
                if t == '319-341-140':
                    kinds.append('族系之候选')
                if t in ('189-184-222','251-084','222-261-372-262'):
                    kinds.append('妻墓对照')
                if t == '180' and blocks[i+1:i+2] == ['251-131']:
                    kinds.append('师奴候选')
                for kind in kinds:
                    found.append([f'W{w}.{j}.{i+1}',kind,' '.join(blocks[max(0,i-5):i]), t,
                                  ' '.join(blocks[i+1:i+6])])
    write('locate','位置 条件 上五块 目标 下五块',found)


if __name__ == '__main__':
    calendar()
    if len(sys.argv)>1:
        scan(Path(sys.argv[1]))
