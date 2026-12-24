"""复算契丹小字字谱。Python 3.11+，Pillow 13.0.0；重建另用 pypdfium2 5.13.0。
python scripts/small.py                  离线查验已发布字表与图版
python scripts/small.py --sources DIR    读下列原件重建；加 --fetch 先按摘要下载缺件

Unicode 18.0 固定码位、年龄、部次；音义不在 Unicode 数据库中，参见 UAX #60。
N4725R 表5/6以页内栏坐标重取编号、音值事实。只按表中旧号对排，不对私用码做算术转换。
N4725R 序号 472 对重文号，151、349 不单列；14、377 均保留为合形。此为字形对校，
不保证每种既有字表的归并皆同。旧号须连同作者/版本检索。关系标记不自动传递音义。
每行优先显示刘凤翥（2014）与武内（2012）两套记录；两列皆空时再查清格尔泰（2010）
等列。WJ 是 Wu & Janhunen 2010 的检索转写，单列于备注。Kane 形似助记码不当作读音。
所录书目与定位
https://www.unicode.org/reports/tr60/
https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/
https://www.unicode.org/Public/18.0.0/charts/PDF/U18B00.pdf
https://real.mtak.hu/56023/1/062.2017.70.2.5.pdf （吴英喆等 2017，页 223、225、226）
https://www.degruyterbrill.com/document/isbn/9789004212824/html （WJ，按墓志行及块号查）
Noto 字体仅作本机渲染，不嵌入或再发布字体文件。补绘仅为检索示意。图版不是拓本。
"""
import argparse
import csv
import hashlib
import json
import re
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / 'assets/small.png'
DATA = ROOT / 'data/small.tsv'
JS = ROOT / 'assets/small.js'
HEADER = '编码 字符 版本 类别 别号 拟音 释义 说明 出处 字形来源'.split()
CPS = [*range(0x18B00, 0x18CDB), 0x18CFF, 0x16FE4]
UCD = 'https://www.unicode.org/Public/18.0.0/ucd/'
PDF = 'https://www.unicode.org/L2/L2016/16113r-n4725r-khitan-small-script.pdf'
JSS = 'https://www.unicode.org/wg2/docs/n5321-UpdateJurchenSmallScript.pdf#page=2'
NOTO = 'https://raw.githubusercontent.com/google/fonts/main/ofl/notoserifkhitansmallscript/'
FONT = 'NotoSerifKhitanSmallScript-Regular.ttf'
HASHES = {
    'DerivedAge.txt':'58b04334e3a31f9612694bbc3f6bff4a302b7d424565bca9c47e30aa74f8dbac',
    'n4725r.pdf':'6e89df305c3510164413d55cfab3990f23a1e18537497d604b5e2bbbe7ecdfff',
    'NamesList.txt':'e0732f7cb47a08ee2186c83a18a91ae277126e8099b53c432b4c3e32488dac9b',
    FONT:'3e164843a3f04b9f89b533a8cb87141b0ee72661b035a4229cb6f58934d44eba',
    'OFL.txt':'58068590e3e02b923b3c8b7e94d3668aeeac58e9d7ecc05f3e5243c2ae385e55',
    'ReadMe.txt':'b0ea442f29dee90584aacd3665a6e1ce87ffc917a4d31f34e1916d2d6f7f9205',
    'Scripts.txt':'0071fd81b6aeae25f6e8bce8efec3066a6476a91b49bdb2f52dc76e817862a6a',
    'StandardizedVariants.txt':'c7ae634a7e2bb0932258548a1e81df984fbb38e30cecf4269391d6a4f94581ac',
    'unicode-license.txt':'e7a93b009565cfce55919a381437ac4db883e9da2126fa28b91d12732bc53d96',
}
URLS = {'n4725r.pdf':PDF, 'unicode-license.txt':'https://www.unicode.org/license.txt',
        FONT:NOTO+FONT, 'OFL.txt':NOTO+'OFL.txt'}


def sources(folder, fetch):
    folder.mkdir(exist_ok=True, parents=True)
    for name,sha in HASHES.items():
        file = folder / name
        if not file.exists() and fetch:
            with urllib.request.urlopen(URLS.get(name, UCD+name),timeout=120) as reply:
                raw = reply.read()
            if hashlib.sha256(raw).hexdigest() != sha:
                raise ValueError(f'{name} 上游版本变动，请先校核。')
            file.write_bytes(raw)
        if hashlib.sha256(file.read_bytes()).hexdigest() != sha:
            raise ValueError(f'{name} 摘要不符。')


def unicode_index(folder):
    def records(name):
        for line in (folder/name).read_text('utf8').splitlines():
            if ';' in line.split('#')[0]:
                field, value = line.split('#')[0].split(';')
                ends = [int(x,16) for x in field.strip().split('..')]
                yield range(ends[0],ends[-1]+1),value.strip()
    assert 'final data files for version 18.0.0' in (folder/'ReadMe.txt').read_text('utf8')
    codes = {c for r,s in records('Scripts.txt') if s=='Khitan_Small_Script' for c in r}
    assert codes==set(CPS)
    ages = {c:s for r,s in records('DerivedAge.txt') for c in codes.intersection(r)}
    for line in (folder/'StandardizedVariants.txt').read_text('utf8').splitlines():
        if ';' in line.split('#')[0]:
            assert int(line.split()[0],16) not in codes
    radicals = {}
    for line in (folder/'NamesList.txt').read_text('utf8').splitlines():
        if line.startswith('@\t\tRadical-'):
            radical = line[-2:]
        if re.match(r'^18[BC]..[\t ]',line):
            c = int(line[:5],16)
            if 0x18B01 <= c <= 0x18CD5:
                radicals[c] = radical
    assert len(radicals)==469 and len(set(radicals.values()))==20
    return ages,radicals


def extract(d):
    import bisect
    aliases, glosses = {}, {}
    for i in list(range(25,73))+list(range(78,104)):
        is5=i<73
        page=d[i]
        tp=page.get_textpage()
        cells=[]
        borders=([74,109,150,192,233,274,316,357,398,440,489,530,564,605,654,695,737,780] if is5 else [28,63,104,152,200,256,325,394,449,511,573])
        for j in range(tp.count_chars()):
            ch=tp.get_text_range(j,1)
            if ch in ('\n','\r'):continue
            l,b,r,t=tp.get_charbox(j)
            x,y=((b+t)/2,(l+r)/2) if is5 else ((l+r)/2,842-(b+t)/2)
            k=bisect.bisect_right(borders,x)-1
            if 0<=k<len(borders)-1:cells.append((ch,k,y))
        heads=[(c,y)for c,k,y in cells if k==1 and '\ue000'<=c<='\uf8ff']
        for idx,(c,y)in enumerate(heads):
            row=['']*(len(borders)-1)
            for v,k,z in cells:
                if abs(y-z)<(18 if is5 else 14.1):row[k]+=v
            row=[' '.join(t.split())for t in row]
            n=int(row[0].rstrip("*"))
            assert row[1]==c
            (aliases if is5 else glosses)[n]=row+[i+1]
    assert set(aliases)==set(glosses)==set(range(1,473))
    assert all(aliases[n][1]==glosses[n][1] for n in glosses)
    return aliases,glosses


OLD = [472] + [n for n in range(1,472) if n not in (151,349)]
POINT = {n:0x18B00+i for i,n in enumerate(OLD)}
# 表6 英文释义的中文索引，数字均为表6旧号。性别限定与语境另记。
MEANINGS = {
    1:'北、上',2:'二十',8:'白',9:'白',10:'山（Kane 兼释墓）',12:'八',13:'八',14:'在北（北此）',
    21:'百',35:'一',36:'一',38:'五',39:'五',42:'九',43:'九',54:'西',67:'记',68:'记',80:'永',
    90:'东',102:'帐',103:'月',108:'六',109:'六',128:'若干',158:'金',159:'金',167:'南',
    174:'七十（WJ）或八十（Kane）',175:'七十（WJ）',182:'撰',184:'撰',186:'撰',191:'万（Kane）',
    196:'文',218:'三',219:'三',222:'先生〔称谓〕',249:'万',250:'小',255:'夫人〔称谓〕',
    258:'首领',272:'千',296:'生',304:'十',305:'十',307:'天',308:'少、幼',333:'六十',
    334:'六十',335:'六十',346:'后',362:'酒',388:'四',389:'四',390:'区域',391:'区域',393:'大',
    415:'二',416:'二',425:'七',426:'七',427:'知（Kane）或掌管（WJ）',430:'四十',440:'五十',
    444:'日',450:'三十',458:'印',461:'八十',462:'三十',465:'福',466:'福',467:'福',468:'福',472:'重文号',
    29:'女（WJ）',402:'男、父（依语境，WJ）',309:'与位或复数词尾（吴等，依组合）',
}
NUM = [35,415,218,388,38,108,425,12,42,304]
for i in NUM:
    MEANINGS[i] += '（无点）'
    MEANINGS[i+1] += '（有点，阳性）'

# 全部是词例，不能把整词义分给每个形。方括号以原书行、块定位。
EXAMPLES = [
    ([1,309], '在北，参看合形 U+18B0E。吴等 2017 页226'),
    ([402,309], '诸男 ai.d。吴等 2017 页226'),
    ([190,436,163], '孩子们 b.hu.án。《永清》14，吴等 2017 页226'),
    ([402,309,190,436,163,389], '诸男孩四人，末字有点。《永清》14，吴等 2017 页226。又见 WJ《耶律详稳》19-10/17，WJ 已对比同碑逆序例'),
    ([190,436,163,402,309,389], '四子，孩子在前。WJ《耶律详稳》14-28/30'),
    ([219,402,309], '三父，数先。WJ《耶律详稳》3-28/29'),
    ([402,309,219,424], '三父之，数后，附属格。WJ《耶律详稳》6-15/16'),
    ([29,309,168,403,415], '二妻 mo.d p.ar TWO。WJ《萧敌鲁》12-12/14'),
    ([29,315,168,403,415], '二妻 mo.t p.ar TWO。WJ《耶律详稳》7-20/22'),
    ([29,315,190,436,163,218], '女孩三人，末数无点。WJ《耶律详稳》18-5/7'),
    ([29,190,220,35], '女孩一人 mo b.qo ONE。WJ《耶律详稳》20-16/24'),
    ([29,315,190,436,163,415], '女孩二人 mo.t b.hu.án TWO。WJ《耶律详稳》20-2/9、21-1/5'),
    ([414,247], '长子 m.o。WJ《耶律详稳》14-31/35 至 15-1'),
    ([393], '长女 GREAT，语境义。WJ《耶律详稳》18-8/10'),
    ([447,294,360], '第二，次子 ci.ur.er。WJ《萧敌鲁》24-20/21'),
    ([447,294,367], '第二，次子 ci.ur.oi，WJ 拟校末形为 er。WJ《耶律详稳》15-2/7'),
    ([323,120], '第三，三子 hur.oi₂，WJ 拟校末形为 er。WJ《耶律详稳》15-20/24'),
    ([447,294,378], '第二，次女 ci.ur.én。WJ《耶律详稳》18-18/20'),
    ([323,378], '第三，三女 hur.én。WJ《耶律详稳》18-32/34'),
    ([108,278,114,271,424], '六部之，第三形又作 18C3C。吴等 2017 页223'),
    ([108,278,317,271,424], '六部之，第三形又作 18B72。吴等 2017 页223'),
    ([454,191,360], '第七，见人名。《耶律玦》4，据吴等 2017 页225 印形，中间形与 WJ 313 有别，待核石'),
    ([454,192,360], '第七 da₂.lo.er，按 WJ 转写回查，lo 为 WJ 313。WJ《萧敌鲁》3-3/8'),
    ([109,360], '第六 SIX°.er。WJ《萧敌鲁》3-9/12'),
    ([315,23,247,94], '第五 t.od.o.ho。WJ《萧敌鲁》3-15/18'),
    ([12,309,360], '第八 EIGHT.d.er。WJ《萧敌鲁》2-25'),
    ([42,309,360], '第九 is.d.er。WJ《萧敌鲁》2-15'),
    ([305,309,360], '第十 TEN°.d.er。WJ《萧敌鲁》2-9'),
]
def item(n, radical, alias, row, inverse):
    # 表5 取 N3918、清格尔泰 2010、Kane 2009、WJ 2010。星号照存，见页74表注。
    ids = [f'N4725R-{n:03}']
    if alias[3]:
        ids.append(re.match(r'J-\d{4}',alias[3]).group())
    for k,prefix in [(6,'清2010-'),(9,'Kane-'),(13,'WJ-')]:
        if alias[k]:
            ids.append(prefix+alias[k])
    if radical:
        ids.append(f'部{radical}')
    notes = []
    # WJ 的拉丁转写中含区别同音形的序号，不能据号拟音。
    if row[6] and not re.search('[A-Z]',row[6]):
        notes.append('WJ 转写 '+row[6])
    readings = []
    for k,label in [(3,'刘凤翥14'),(8,'武内12')]:
        if row[k]:
            # 武内一栏第162号兼有英文连词，保守取音符。
            readings.append(label+' '+('y' if n==162 and k==8 else row[k]))
    if not readings:
        for k,label in [(4,'清格尔泰10'),(7,'即实12'),(2,'刘凤翥09')]:
            if row[k]:
                readings.append(label+' '+row[k])
                break
    if not readings and row[5] and not re.search('[A-Zẻỉỏảủ]',row[5]):
        readings.append('Kane09 '+row[5])
    if re.search('[ẻỉỏảủ]',row[5]):
        notes.append('Kane 形似助记 '+row[5]+'，不作音值')
    relation = row[9]
    if len(relation)==2 and relation[1] in inverse:
        other = inverse[relation[1]]
        if other in POINT:
            notes.append({'<':'无点对应形','>':'加点对应形','~':'参校异形'}[relation[0]] + f' U+{POINT[other]:X}')
    # 341 末两项跨行，按页97核读。382 的异号标点依原表页64。
    if n==341:
        notes.append('无点对应形 U+18B04，参校异形 U+18B5D')
    if n in (357,382):
        notes.append('表5 清格尔泰 437 号重复，不能仅凭此号合并两形')
    if n in (14,377):
        pair = (1,309) if n==14 else (168,89)
        notes.append('合形分析 '+' + '.join(f'U+{POINT[j]:X}' for j in pair)+'，见 N4725R 页111')
    if n in (191,192):
        notes.append('第七的中间形须对照 18BBE 与 18BBF，不能依词例改定单形音义')
    if n in (309,315,360,378):
        notes.append('序数词尾和其他用法须依词组判别')
    if POINT[n]==0x18C3E:
        notes.append('今用女真小字折足形，契丹小字用例存疑。旧序仅作对照')
    if POINT[n] in (0x18BDE,0x18CCA):
        notes.append('Unicode 参见 U+'+('18CCA' if POINT[n]==0x18BDE else '18BDE'))
    for ns,desc in EXAMPLES:
        if n in ns:
            notes.append('词例 '+' '.join(f'{POINT[j]:X}' for j in ns)+' '+desc)
    notes.append(f'N4725R 表5 页{alias[-1]}、表6 页{row[-1]}')
    return [' · '.join(ids), ' / '.join(readings), MEANINGS.get(n,''), '。'.join(notes)+'。', PDF+f'#page={row[-1]}']


def rows_for(folder):
    import pypdfium2
    ages,radicals = unicode_index(folder)
    with pypdfium2.PdfDocument(str(folder/'n4725r.pdf')) as doc:
        aliases, glosses = extract(doc)
    inverse = {r[1]:n for n,r in glosses.items()}
    assert len(inverse)==472
    rows = []
    for i,c in enumerate(CPS):
        if i<470:
            n = OLD[i]
            category = ('重文号' if not i else '契丹、女真待辨' if c==0x18C3E else '契丹小字')
            detail = item(n,radicals.get(c),aliases[n],glosses[n],inverse)
            shape = 'Noto Serif Khitan Small Script 1.000' if c!=0x18C3E else '据 N5321 表2 别绘'
        elif i<475:
            category = '暂归女真小字'
            detail = ['N5321','','','金代牌子所见，暂按女真小字收入同一编码区。不可计作辽代契丹小字用例。',JSS]
            shape = '据 N5321 表1 别绘'
        else:
            category = '缺字标记' if i==475 else '填充标记'
            info = '用于表示残缺或不可辨的单形。' if i==475 else '用于字块排布，虚框为本谱示意。'
            detail = ['' if i==475 else 'KHITAN SMALL SCRIPT FILLER','','',info,
                      'https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/']
            shape = '功能示意'
        rows.append([f'U+{c:X}',chr(c),ages[c],category,*detail,shape])
    return rows


def supplemental(c):
    # 新增字依官方部件关系和笔向用折线重绘，非提案图像裁切。坐标按 96×96。
    strokes = {
        0x18C3E: [
            [(47,11),(39,26),(25,39),(11,47)],[(46,15),(64,32),(84,44)],
            [(37,42),(34,77)],[(58,42),(61,77)],[(11,79),(84,79)]],
        0x18CD6: [
            [(29,16),(29,60),(26,73),(20,82)],[(13,35),(43,29)],[(12,57),(43,48)],
            [(55,11),(55,70),(58,78),(68,80),(77,79),(84,75)]],
        0x18CD7: [
            [(44,12),(44,82)],[(17,36),(77,29),(74,74),(71,81),(61,75)],
            [(42,33),(34,50),(24,63),(10,76)]],
        0x18CD8: [
            [(23,15),(29,32)],[(25,16),(70,13),(62,32)],[(10,39),(43,35),(76,35),(84,37)],
            [(30,51),(24,61),(11,73)],[(49,47),(52,59),(47,75),(41,82),(31,76)],
            [(66,51),(77,60),(83,69)]],
        0x18CD9: [
            [(27,18),(64,12)],[(49,24),(38,43),(29,54),(53,65),(75,80)],
            [(12,39),(42,35),(77,31)],[(60,46),(50,61),(34,74),(19,82)],
            [(20,51),(13,62)],[(72,50),(83,60)]],
        0x18CDA: [
            [(44,13),(32,57),(31,77),(46,70)],[(17,48),(70,33)],
            [(57,52),(69,59),(78,73)]],
    }
    im = Image.new('L',(384,384),255)
    pen = ImageDraw.Draw(im)
    if c==0x18CFF:
        pen.rectangle((63,63,321,321),outline=0,width=11)
    elif c==0x16FE4:
        for t in range(64,310,48):
            for a in (64,320):
                pen.line((a,t,a,min(320,t+26)),fill=96,width=10)
                pen.line((t,a,min(320,t+26),a),fill=96,width=10)
    else:
        for stroke in strokes[c]:
            pts=[(4*x,4*y) for x,y in stroke]
            pen.line(pts,fill=0,width=31,joint='curve')
            for x,y in pts:
                pen.ellipse((x-15,y-15,x+15,y+15),fill=0)
    return im.resize((96,96),Image.Resampling.LANCZOS)


def render(folder):
    sheet = Image.new('L',(24*96,20*96),255)
    face = ImageFont.truetype(str(folder/FONT),82,layout_engine=ImageFont.Layout.BASIC)
    def tile(c):
        im = Image.new('L',(116,116),255)
        l,t,_,_ = face.getbbox(chr(c))
        ImageDraw.Draw(im).text((8-l,8-t),chr(c),font=face,fill=0)
        im = im.crop(ImageOps.invert(im).getbbox())
        assert im.width<=91 and im.height<=91
        frame = Image.new('L',(96,96),255)
        frame.paste(im,((96-im.width)//2,(96-im.height)//2))
        return frame
    missing = tile(0x18CDB).tobytes()
    for i,c in enumerate(CPS):
        im = tile(c) if i<470 and c!=0x18C3E else supplemental(c)
        assert im.tobytes()!=missing,hex(c)
        sheet.paste(im,(i%24*96,i//24*96))
    return sheet


def javascript(rows):
    return 'const smallData='+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+';\n'


def audit(rows,image):
    assert len(rows)==477 and all(len(row)==len(HEADER) for row in rows)
    assert all(r[0]==f'U+{c:X}' and r[1]==chr(c) for c,r in zip(CPS,rows))
    assert all(not re.search(r'[\ue000-\uf8ff\t\r\n]',field) for row in rows for field in row)
    assert image.size==(2304,1920) and image.mode=='L'
    tiles = set()
    for j,c in enumerate(CPS):
        x,y=j%24*96,j//24*96
        im=image.crop((x,y,x+96,y+96))
        assert im.getextrema()[0]<180
        assert im.tobytes() not in tiles,hex(c)
        tiles.add(im.tobytes())
    assert 'U+18C34' in rows[14][7] and '女孩二人' in rows[29][7]
    assert '18B72' in rows[0x13C][7] and '18C3C' in rows[0x72][7]
    print('小字索引',len(rows),'独立图形',len(tiles),'有拟音栏',sum(bool(r[5])for r in rows),
          '有释义栏',sum(bool(r[6])for r in rows),'有 WJ 转写',sum('WJ 转写' in r[7]for r in rows),
          '有词例',sum('词例' in r[7]for r in rows))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--sources',type=Path)
    ap.add_argument('--fetch',action='store_true')
    args=ap.parse_args()
    if args.sources:
        folder=args.sources
        sources(folder,args.fetch)
        rows=rows_for(folder)
        sheet=render(folder)
        audit(rows,sheet)
        with DATA.open('w',encoding='utf8',newline='') as fp:
            writer=csv.writer(fp,delimiter='\t',lineterminator='\n')
            writer.writerow(HEADER)
            writer.writerows(rows)
        JS.write_text(javascript(rows),encoding='utf8',newline='\n')
        sheet.save(SHEET,optimize=True)
        for name in ('OFL.txt','unicode-license.txt'):
            lines=(folder/name).read_text(encoding='utf8').splitlines()
            DATA.with_name('small-'+name).write_text('\n'.join(x.rstrip()for x in lines)+'\n',encoding='utf8',newline='\n')
    elif args.fetch:
        ap.error('--fetch 需指定 --sources DIR')
    else:
        with DATA.open(encoding='utf8',newline='') as fp:
            header,*rows=csv.reader(fp,delimiter='\t')
        assert header==HEADER
        assert JS.read_text('utf8')==javascript(rows)
        with Image.open(SHEET) as sheet:
            audit(rows,sheet)


if __name__=='__main__':
    main()
