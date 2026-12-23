"""《萧孝忠墓志》纪日复核。输入为独立历表所列各月初一，不从拟释日干支倒推朔。"""
from pathlib import Path
from datetime import date, timedelta

import csv
ROOT = Path(__file__).resolve().parents[1]/'data'
TABLE = 'https://ytliu0.github.io/ChineseCalendar/LiaoJinYuan_calendars_chinese.html'
BR = '子丑寅卯辰巳午未申酉戌亥'
ST = '甲乙丙丁戊己庚辛壬癸'
refs = {
    'A': ('《续资治通鉴长编》卷201校记八（宋治平元年四月）', 'https://simplelits.com/books/classical/classical-10325-续资治通鉴长编/204'),
    'B': ('《续资治通鉴长编》卷280（宋熙宁十年正月）', 'https://zh.wikisource.org/wiki/續資治通鑑長編/卷280'),
    'C': ('《续资治通鉴长编》卷281（宋熙宁十年三月）', 'https://zh.wikisource.org/zh-hant/續資治通鑑長編/卷281'),
    'D': ('《续资治通鉴长编》卷436（宋元祐四年十二月）', 'https://zh.wikisource.org/zh-hant/續資治通鑑長編/卷436'),
}
# 《宋遼金元朔閏異同表》，辽行空格承上行。仅列本志用到的月份。
# 农历岁首所在西历年、月 -> 朔日儒略历、日干支、次月朔、宋方旁证。
starts = {
    (1054,5):  ('1054-06-09','甲子','1054-07-08',''),
    (1064,4):  ('1064-04-20','丁卯','1064-05-19','A'),
    (1066,3):  ('1066-03-29','乙卯','1066-04-27',''),
    (1067,4):  ('1067-05-16','戊申','1067-06-15',''),
    (1077,1):  ('1077-01-27','壬子','1077-02-26','B'),
    (1077,3):  ('1077-03-27','辛亥','1077-04-25','C'),
    (1086,3):  ('1086-04-16','戊午','1086-05-16',''),
    (1087,4):  ('1087-05-05','壬午','1087-06-04',''),
    (1089,12): ('1090-01-04','丁酉','1090-02-03','D'),
}
# 以下所据为刘1998第325–326页随文注，汉文参H12。注中未给干支用空串。
# 所在行位、年号或拟系年、岁、月、日、注明或拟合的年/月/日干支、判断。
cases = [
    ('K04.18–28','重熙二十三年',1054,5,26,'午','','','“馬”与甲午年合。日干支仅作预测。'),
    ('K05.03–14','清宁十年（拟系）',1064,4,28,'甲辰','乙巳','甲午','年、日相合。刘注月干为乙，按月序推己，两者相异。保留原注。'),
    ('K07.16–24','大康三年',1077,1,14,'','','','“日於”一位并注。与K16相差十二日。'),
    ('K08.27–K09.12','大康三年',1077,3,26,'巳','甲辰','丙子','K09.02“蛇”与丁巳年合，月、日干支均合。'),
    ('K10.06–12','咸雍二年（假设一）',1066,3,15,'','','','此段未注年号与日干支，换算不能独断。'),
    ('K10.06–12','大安二年（假设二）',1086,3,15,'','','','本年闰二月，三月朔在四月十六日。此段未注年号与日干支。'),
    ('K10.27–31','咸雍三年（假设一）',1067,4,None,'','','','本年闰三月。只据三年四月核月界，不补日。'),
    ('K10.27–31','大安三年（假设二）',1087,4,None,'','','','只据三年四月核月界，不补日。'),
    ('K11.19–32','大安五年（参H12、K17）',1089,12,25,'己巳','丁丑','辛酉','己巳指年，丁丑指月，辛酉指日。刘注与历表相合。'),
    ('K16.19–27','大康三年',1077,1,26,'','','','同K07年、月，日数有别。'),
    ('K17.06–15','大安五年',1089,12,25,'','','','与K11、H12同一日期，短式未见干支注。'),
    ('H12（朔）','大安五年',1089,12,1,'己巳','','丁酉','十二月初一，历表13-04即次年一月四日。'),
    ('H12（葬）','大安五年',1089,12,25,'己巳','','辛酉','自丁酉朔顺数二十四日得辛酉。'),
]
def gz(n):
    return ST[n%10]+BR[n%12]
def julian_noon(d):
    a=(14-d.month)//12
    y=d.year+4800-a
    m=d.month+12*a-3
    return d.day+(153*m+2)//5+365*y+y//4-32083
def resolve():
    for locus,era,y,m,d,yg,mg,dg,remark in cases:
        s,shuo,ns,r=starts[y,m]
        # date 只用于月日运算。1054–1090没有整百年，儒略历与格里历各月天数相同。
        d0=date.fromisoformat(s)
        d1=date.fromisoformat(ns)
        days=(d1-d0).days
        assert days in (29,30)
        assert gz(julian_noon(d0)+49)==shuo
        year=gz(y-4)
        month=ST[(2*((y-4)%5)+m+1)%10]+BR[(m+1)%12]
        assert not yg or year.endswith(yg)
        if d is None:
            julian=greg=jdn=day=''
        else:
            assert 1<=d<=days
            julian=d0+timedelta(days=d-1)
            jdn=julian_noon(julian)
            greg=date.fromordinal(jdn-1721425)
            assert greg-julian==timedelta(days=6)
            day=gz(jdn+49)
            assert not dg or day==dg
        variant='月干不合' if mg and mg!=month else ('所注干支相合' if any([yg,mg,dg]) else '无干支可校')
        yield [locus,era,y,m,d,yg,mg,dg,s,shuo,ns,days,julian,greg,jdn,year,month,day,variant,remark,TABLE,*refs.get(r,('',''))]
if __name__=='__main__':
    header='locus era year month day attested_year attested_month attested_day shuo_julian shuo_ganzhi next_shuo_julian month_length julian gregorian_proleptic jdn_noon calc_year calc_month calc_day test note shuo_source parallel_record parallel_source'.split()
    records=list(resolve())
    with (ROOT/'calendar.tsv').open('w',encoding='utf-8',newline='') as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n')
        w.writerow(header)
        for rec in records:
            assert len(rec)==len(header)
            w.writerow(rec)
            print(rec[0],rec[1],rec[8],rec[9],rec[12],rec[13],*rec[15:19])
