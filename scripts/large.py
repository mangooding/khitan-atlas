"""Build typographic indexes from N5319 and BabelStone. No rubbing column is copied."""
from pathlib import Path
from html import unescape
import csv, json, re, hashlib, argparse
from PIL import Image, ImageDraw, ImageFont, ImageOps
import pypdfium2 as pdf

root = Path(__file__).resolve().parents[1]
def output(name, keys, rows):
    with (root/'data'/f'{name}.tsv').open('w', encoding='utf8', newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(keys.split())
        w.writerows(rows)

def sprite(name, cells):
    sheet=Image.new("L",(40*80,((len(cells)+39)//40)*80),255)
    for j,cell in enumerate(cells):
        box=ImageOps.invert(cell).point(lambda v: 255 if v>80 else 0).getbbox()
        assert box, (name, j)
        cell=cell.crop(box)
        factor=min(68/cell.width,68/cell.height,1.8)
        cell=cell.resize(tuple(max(1,round(factor*i))for i in cell.size), Image.Resampling.LANCZOS)
        sheet.paste(cell,(80*(j%40)+(80-cell.width)//2,80*(j//40)+(80-cell.height)//2))
    sheet.quantize(16).save(root/'assets'/f'{name}.png',optimize=True)

aliases={1:"一",2:"二",50:"时",89:"岁",195:"正月",231:"百",521:"五",555:"大",886:"国",918:"契丹",991:"七",1170:"人、仁",1297:"全、佛",1386:"父、年",1415:"孩子",1609:"印、礼",1647:"领属附加成分",1667:"初",1714:"祖",1873:"牛",1998:"九",2145:"领属"}
def sense(n,g):
    if n in aliases:return aliases[n]
    if not g:return ''
    label="借词" if 'loan' in g.lower() else "对音"
    special={261:"都统首音",323:"拽剌之拽",793:"蛇、巳",948:"山（兼译义）",1372:"蛇、巳",1839:"人名拽剌、山名嘉鹿山",1877:"狗、戌",1885:"羊、未",2153:"猪、尉的对音"}
    return special.get(n,label+' · '+'、'.join(re.findall(r'[一-龥]+',g)))
def proposal(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='0355ec15f1399d5a896d5aa2358da69ff336c845ec11894232b6b8b9896b1bc4'
    doc=pdf.PdfDocument(str(path))
    rows=[]; cells=[]
    for i in range(16,124):
        pg=doc[i]; t=pg.get_textpage(); s=t.get_text_range()
        assert len(s)==t.count_chars()
        cuts=sorted([x.get_bounds()for x in pg.get_objects()if x.type==3 and 200<x.get_bounds()[0]<247], key=lambda box:-box[1])
        nums=list(re.finditer(r'(\d+)\s+(FC[\dA-F]{3})',s))
        assert len(cuts)==len(nums)
        centers=[sum(t.get_charbox(r.start(2))[1::2])/2 for r in nums]
        lines=[[[],[],[]] for _ in nums]
        # Long glosses frequently span three lines. The table's logical
        # order is row-major, including the first and last lines of a cell.
        for j, m in enumerate(nums):
            end=nums[j+1].start() if j+1<len(nums) else len(s)
            for r in re.finditer(r'\S+',s[m.end():end]):
                x=t.get_charbox(r.start()+m.end())[0]
                if x<310 or r[0]=='\uf0b7':continue
                lines[j][0 if x<396 else 1 if x<495 else 2].append(r[0])
        scale=6
        im=pg.render(scale=scale).to_pil().convert('L')
        for (l,b,r,h),m,(sound,gloss,strokes),c in zip(cuts,nums,lines,centers):
            assert int(m[1])==len(rows)+1
            assert abs((b+h)/2-c)<12 and ((len(strokes)==1 and strokes[0].isdigit()) or m[1] in ('1083','1086'))
            cells.append(im.crop(tuple(round(v*scale) for v in(l,pg.get_height()-h,r,pg.get_height()-b))))
            rows.append([m[1],m[2],i+1,' '.join(strokes),''.join(sound),sense(int(m[1]),' '.join(gloss))])
        t.close();pg.close()
    assert len(rows)==2209
    output('proposal','提案序号 提案内码 页 笔画 拟音 释义摘记',rows)
    sprite('proposal',cells)

lw_notes=dict(x.split('=',1)for x in """20=龍 41=猪、事另读wəi 44=ɑ类领属尾 53=父、年 62=詳穩第二音、ə类领属尾 63=冰疑读 65=大 66=契丹 67=契丹韵尾 68=哈喇第二音 69=國 72=子、女、孩子 73=五 74=i类领属尾 75=上、院首音 76=上、院第二音 81=名、號、諱 82=壽首音 83=習尼里末音、生第二音 85=封前二音 86=狗 87=羊 88=歲 97=東首音 99=清寧后词前二音 100=清寧后词末音 101=七、迪烈 102=牛 103=序、朔首音及訛里本、烏廬本起音 104=序、朔第二音及訛里本、烏廬本起音 105=序、朔第三音及訛里本起音 106=人、控骨里首声 108=九 109=馬 110=時 111=兔第二音 112=特里德首音 113=特里德第二音 114=特里德末音、仲首音 115=杷八第二音、八十五首音 116=百 119=并、寫首音 120=王家奴、慈家奴第二音 127=猴、成爲首音 128=成爲第二音 129=猴、蛇第二音 130=蛇首音 131=蛇 132=雞 133=郎君（沙里）首音 134=郎君（沙里）次音 136=詳穩首音 137=i类领属尾 141=拽剌与嘉鹿山第二音、撰末音 142=杷八首音 143=習涅次音 144=留隱次音 155=習尼里第二音 156=拽剌首音 161=祖父之祖 165=都統首音 166=都統次音 167=元、初 172=于越首音 173=于越次音 174=ɑ类领属尾 177=正月之正 183=東丹 185=海里、解里次音 186=印、禮 187=全、佛""".split())
def babel(font,source):
    ft=ImageFont.truetype(str(font),80)
    cells=[]
    for u in range(0xe000,0xe5bd):
        im=Image.new('L',(130,130),255)
        ImageDraw.Draw(im).text((65,65),chr(u),font=ft,anchor='mm',fill=0)
        cells.append(im)
    sprite('babel',cells)
    rows=[]
    for tr in source.read_text(encoding='utf8').split('<tr>')[2:]:
        cols=re.findall(r'<td[^>]*>(.*?)</td>',tr,re.S)
        def plain(x):
            return ' '.join(unescape(re.sub(r'<[^>]*>','',re.sub(r'<br[^>]*>',' / ',x))).split())
        seq=plain(cols[0]); codes=re.findall(r'/([E0-9A-F]{4})\.png',cols[1])
        assert codes
        rows.append([seq,' '.join(codes),plain(cols[2]),plain(cols[3]).replace('in the official title ','').replace('(in ','(').replace(' initial','声首').replace(' medial','介音').replace(' final','韵尾'),lw_notes.get(seq,'')])
    assert len(rows)==189
    output('liuwang','原表条次 相关字形 同条拟音 同条例字 同条释词',rows)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--n5319',type=Path)
    parser.add_argument('--font',type=Path)
    parser.add_argument('--lw',type=Path)
    opt=parser.parse_args()
    if opt.n5319:proposal(opt.n5319)
    if opt.font and opt.lw:babel(opt.font,opt.lw)
