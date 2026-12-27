"""十五校。依WJ原字号定位字谱，保存各书不同的转写和可查行位。"""
import csv
import re
from small13 import DATA,read

RECORDS="""054|G5W|292||详稳5.4的092-054-339中形|吴、罗2019第71页作om.054.i，次页号序漏前两号。胡志25.23另见311-054。
055|W0|28.36||居261-051-189-123前|胡志17.30、18.36、21.29另接339、361、100。不能借后缀定首形的词义。
065|W6|2.3||白塔乙第二列第三块单列|据电子版定位。只录位置，不加音译。
108|W3|7.20||131-108的末形|宣懿28.26另居162-327-108-140内。
120|W0|39.11||020-149-120末形|宣懿28.21居244与249间，迪烈5.12前有空形。
126|G5W|263||与401互列为异形|第271页逆查401也指向126。记表内关系，不据此释字。
129|S82|68|deu（旧说，未定）|与453互列，旧说曾比弟称|吴、罗列诸家旧读，另指CWJ改号129.1未拟音。罗氏2016第123页试比妹，存疑。
132|W1|1.1||迪烈首列首块单列|罗氏2016第123页称未见词首。另见胡志31.6，原字与133须分。
136|W5|1.3||白塔甲136-372-097首形|第三列第四块又居067前，仍保留未释。
156|W0|16.38||胡志第十六、十七列单列|17.6复见。按固定录文保留，词义未定。
198|W2|9.7||室鲁太师志198-033首形|保留字谱原转引读音，不能据后续一形确定词义。
271|S81|69||可在p.ul之后，后接ji或hu|吴、罗列式，按原文保留数字。与272异号。
367|W1|13.29||迪烈十三、十五行单列|15.21再见，旧读另存。
401|G5W|271||字表互指126|第263页126条反查401。未释义，不能据字形比汉字取音。
406|S82|68|dus（改号310.1）|Gu25-17人名上下文中位于qo前|吴、罗明说先编号406。胡志7.14又见210-406。
438|S81|49|pen（该文449号）|汁样，须按2010年旧号检索|页下注16明记旧438转写fen。该文449不能移注旧449八十。
444|W7|2.2||开城镜229-444-140的中间形|电子本按WJ号定位。前后两形不足以推导读法。
453|G5W|272||与129互列，亲属义仅为猜测|第263页129条反查453。罗氏2016第123页设想与妹称有关，未定。
061|S81|58|bai|朝，另见使留止类候选动词首位|敌鲁38.17接261-051-189-123，勿与254式相混。
238|S72|610|sui|生，可构成生时、生父等|生父所用长式有189。卷一499页有两处印形有189而数字无。
189|S71|235|a|在，也可接在051与122或123之间|教词四式俱列。书列式不等于各有碑证。
261|S71|499|l|授号、使撰、生等动词中的中间形|生父所用238-261-051-189-123与238-302-051系列不可混作一号。"""


def rows():
    ids={m[1]:r[0]for r in read('small')if(m:=re.search(r'WJ-(\d+)',r[4]))}
    books={r[0]:r for i in (7,8,9,13,14)for r in read('sources'+str(i))}
    out=[]
    for line in RECORDS.splitlines():
        n,ref,loc,phon,use,note=line.split('|')
        _,author,year,title,edition,*_,url,digest=books[ref]
        if ref.startswith('W'):
            label=f'{title} {loc}，{edition}'
        else:
            label=f'{author} {year} 第{loc}页'
            url+='#page='+str(int(loc)+{'S71':12,'S72':-504,'S81':-46,'S82':-66,'G5W':0}[ref])
        out.append([ids[n],{'S71':'RT26','S72':'RT26','S81':'WR19','S82':'WR20'}[ref]+' '+phon if phon else '',use,note,label+'，旧'+n,url])
    assert len(out)==len({r[0] for r in out})
    return sorted(out)


if __name__=='__main__':
    out=rows()
    with (DATA/'small15.tsv').open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('编码 新增拟音 新增单字释义 备注 依据 原文URL'.split())
        w.writerows(out)
    for j in (1,2):
        prev={r[0] for r in read('small')if r[j+4]}
        prev.update(r[0] for book in ['suppsmall']+['small'+str(i)for i in range(7,15)] for r in read(book) if r[j])
        now={r[0] for r in out if r[j]}
        print(('拟音','释义及用法')[j-1],len(now),len(now-prev),len(now|prev))
