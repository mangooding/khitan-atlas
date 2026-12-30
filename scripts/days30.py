"""Print the cited strokes in their original order. Crops are relative to the stated page widths."""
from pathlib import Path
import sys
import hashlib
from PIL import Image
import pypdfium2 as pdf
from cores30 import read,DATA

def pick(path,p,width):
    with pdf.PdfDocument(str(path)) as book:
        page=book[p-1]
        img=page.render(scale=width/page.get_width()).to_pil().convert('L')
        page.close()
    return img

def clips(liu,yuan):
    a=pick(liu,8,4000)
    b=pick(yuan,13,2520)
    def crop(x,rect,mul):
        return x.crop(tuple(round(t*mul)for t in rect))
    left=crop(a,(443,311,468,389),4000/1047)
    right=crop(b,(216,187,242,256),2520/523)
    out=Image.new('L',(left.width+right.width+20,max(left.height,right.height)),255)
    out.paste(left,(0,0))
    out.paste(right,(left.width+20,0))
    out.save(DATA.parent/'assets/days30.png')

def audit():
    from cores30 import table
    cycle=['甲乙丙丁戊己庚辛壬癸'[j%10]+'子丑寅卯辰巳午未申酉戌亥'[j%12] for j in range(60)]
    # Monthly upper bound, not an assertion that all months had 30 days.
    out=[]
    for source,month,first,day,record in [
        ('萧汉盖','大安五年十二月','丁酉',25,'辛酉'),
        ('太册','乾统十年闰八月','丁酉',25,'辛酉'),
        ('太册','乾统十年十月','丙申',5,'庚子'),
        ('太册','乾统十年十一月','乙丑',8,'壬申'),
        ('弘用释文','寿昌六年四月','丁酉',14,'庚申'),
        ('弘用附摹','寿昌六年四月','丁酉',24,'庚申'),
        ('永清契志','寿昌元年六月','乙丑',20,'甲申'),
        ('永清汉志','寿昌元年六月','乙丑',26,'庚寅')]:
        m=cycle.index(first)
        values=[cycle[(m+i)%60] for i in range(30)]
        possible=' '.join(str(i+1)for i,x in enumerate(values)if x[-1]==record[-1])
        out.append([source,month,first,day,record,values[day-1],values.index(record)+1,possible])
    table('dates','所见 月 朔 序 录日 推日 反推序 同支候选',out)

if __name__=='__main__':
    for key,file in zip(('LQ03','YL05'),sys.argv[1:],strict=True):
        entry=next(r for r in read('sources30')if r[0]==key)
        assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==entry[-1]
    clips(*sys.argv[1:])
    audit()
