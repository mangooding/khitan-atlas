"""Generate offline browser indexes. Grid order must agree with atlas/app.js."""
import base64, json
import numpy as np
from PIL import Image, ImageOps
from build import read, A

def dump(name,fields,extra=None):
    obj={key:read(key+'.tsv') for key in fields.split()}
    obj.update(extra or {})
    (A/(name+'.js')).write_text('const '+name+'='+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8',newline='\n')

def features():
    bits=[]
    for name,n,cols,u in [('proposal',2209,40,80),('babel',1469,40,80),('third',501,32,96),('small',477,24,96)]:
        im=Image.open(A/(name+'.png')).convert('L')
        assert im.size==(u*cols,u*((n+cols-1)//cols))
        for i in range(n):
            x=i%cols*u;y=i//cols*u
            tile=ImageOps.invert(im.crop((x,y,x+u,y+u)))
            bbox=tile.point(lambda a:255 if a>120 else 0).getbbox()
            assert bbox,(name,i)
            tile=tile.crop(bbox)
            tile.thumbnail((22,22),Image.Resampling.LANCZOS)
            square=Image.new('L',(24,24))
            square.paste(tile,((24-tile.width)//2,(24-tile.height)//2))
            ar=np.asarray(square)
            bit=ar>min(86,int(ar.max()*.55))
            assert bit.any(),(name,i)
            bits.append(bit)
    return base64.b64encode(np.packbits(bits).tobytes()).decode('ascii')

if __name__=='__main__':
    fields34 = 'cases34 review34 reading34 sources34 witness34 small34 gloss34 roles34 valency34'
    ids34 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('thirtyfourth', fields34, {'ids34':ids34})
    fields33 = 'cases33 review33 reading33 sources33 witness33 small33 gloss33 roles33 valency33'
    ids33 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('thirtythird', fields33, {'ids33':ids33})
    fields32 = 'cases32 review32 reading32 sources32 witness32 small32 gloss32 roles32'
    ids32 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('thirtysecond', fields32, {'ids32':ids32})
    fields31 = 'cases31 review31 reading31 sources31 witness31 small31 gloss31 roles31'
    ids31 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('thirtyfirst', fields31, {'ids31':ids31})
    fields30 = 'cases30 review30 reading30 sources30 witness30 small30 gloss30 roles30'
    ids30 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('thirtieth', fields30, {'ids30':ids30})
    fields29 = 'cases29 review29 reading29 sources29 witness29 small29 gloss29 roles29'
    ids29 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentyninth', fields29, {'ids29':ids29})
    fields28 = 'cases28 review28 reading28 sources28 witness28 small28 gloss28 couple28'
    ids28 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentyeighth', fields28, {'ids28':ids28})
    fields27 = 'cases27 review27 reading27 sources27 witness27 small27 gloss27 harmony27'
    ids27 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentyseventh', fields27, {'ids27':ids27})
    fields26 = 'cases26 review26 reading26 sources26 witness26 small26 gloss26 cuts26'
    ids26 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentysixth', fields26, {'ids26':ids26})
    fields25 = 'cases25 review25 reading25 sources25 witness25 small25 gloss25 mask25'
    ids25 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentyfifth', fields25, {'ids25':ids25})
    fields24 = 'cases24 review24 reading24 sources24 witness24 small24 gloss24 both24 child24 halves24 transfer24'
    ids24 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentyfourth', fields24, {'ids24':ids24,'plate24':(A/'joint24.svg').read_text(encoding='utf8')})
    fields23 = 'cases23 review23 reading23 sources23 witness23 small23 gloss23 echo23 terms23 four23'
    ids23 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentythird', fields23, {'ids23':ids23})
    fields22 = 'cases22 review22 reading22 sources22 witness22 small22 gloss22 stable22 rates22 whole22 grave22 record22'
    ids22 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentysecond', fields22, {'ids22':ids22})
    fields21 = 'cases21 review21 reading21 sources21 witness21 small21 gloss21 reverse21 heights21 hits21 pairs21 parallel21'
    ids21 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentyfirst', fields21, {'ids21':ids21})
    fields20 = 'cases20 review20 reading20 sources20 witness20 small20 gloss20 match20 mask20 variants20 blocks20'
    ids20 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('twentieth', fields20, {'ids20':ids20})
    fields19 = 'cases19 review19 reading19 sources19 witness19 small19 gloss19 titles19 syntax19 windows19 cuts19 fours19'
    ids19 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('nineteenth', fields19, {'ids19':ids19})
    fields18 = 'cases18 review18 reading18 sources18 witness18 small18 gloss18 houses18 syntax18 seats18 sums18'
    ids18 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('eighteenth', fields18, {'ids18':ids18})
    fields17 = 'cases17 review17 reading17 sources17 witness17 small17 gloss17 family17 life17 orders17'
    ids17 = {x.split('-')[1]: r[0] for r in read('small.tsv') for x in r[4].split(' · ') if x.startswith('WJ-')}
    dump('seventeenth', fields17, {'ids17':ids17})
    dump('sixteenth','cases16 review16 reading16 sources16 witness16 small16 gloss16')
    dump('fifteenth','cases15 review15 reading15 sources15 witness15 small15 gloss15')
    dump('fourteenth','cases14 review14 reading14 sources14 witness14 small14 gloss14')
    dump('thirteenth','cases13 review13 reading13 sources13 witness13 small13 gloss13')
    dump('twelfth','cases12 review12 reading12 sources12 witness12 small12 gloss12')
    dump('eleventh','cases11 review11 reading11 sources11 witness11 small11 gloss11 add11')
    dump('tenth','cases10 review10 reading10 sources10 witness10 small10 gloss10 local10 fix10 add10 inner10')
    dump('ninth','cases9 review9 reading9 sources9 witness9 small9 gloss9 verdicts9 routes9 links9 tied9')
    dump('eighth','cases8 review8 reading8 sources8 witness8 small8 gloss8 family8 lanes8 verdicts8')
    dump('seventh','cases7 review7 reading7 witness7 sources7 small7 gloss7 zones7 sample7 trace7 limits7')
    dump('sixth','review6 cases6 reading6 witness6 sources6 seams6 suppsmall links6 kane6 gloss6')
    dump('fifth','review5 cases5 witness5 sources5 reading5 edges5 codes5')
    dump('largeData','proposal liuwang khitan reading5 cases5 codes5',{'bits':features()})
