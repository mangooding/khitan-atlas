'use strict'
const D=edition, $=q=>document.querySelector(q), ids=new Map()
const pad=n=>String(n).padStart(2,'0')
const all=[...D.khitan,...D.cover_cells]
all.forEach((r,i)=>ids.set(r[0],i))
const tabs={K:'志石 · 契丹大字',H:'志盖 · 汉文',thirtyfourth:'三十四校研究',frames34:'存疑图框',proof34:'三十四校对勘',reading:'连读',thirtythird:'三十三校研究',frames33:'三十三校图框',proof33:'三十三校对勘',reading33:'三十三校连读',thirtysecond:'三十二校研究',frames32:'三十二校图框',proof32:'三十二校对勘',reading32:'三十二校连读',thirtyfirst:'三十一校研究',frames31:'三十一校图框',proof31:'三十一校对勘',reading31:'三十一校连读',thirtieth:'三十校研究',frames30:'三十校图框',proof30:'三十校对勘',reading30:'三十校连读',twentyninth:'二十九校研究',frames29:'二十九校图框',proof29:'二十九校对勘',reading29:'二十九校连读',twentyeighth:'二十八校研究',frames28:'二十八校图框',proof28:'二十八校对勘',reading28:'二十八校连读',twentyseventh:'二十七校研究',frames27:'二十七校图框',proof27:'二十七校对勘',reading27:'二十七校连读',twentysixth:'二十六校研究',frames26:'二十六校图框',proof26:'二十六校对勘',reading26:'二十六校连读',twentyfifth:'二十五校研究',frames25:'二十五校图框',proof25:'二十五校对勘',reading25:'二十五校连读',twentyfourth:'二十四校研究',frames24:'二十四校图框',proof24:'二十四校对勘',reading24:'二十四校连读',twentythird:'二十三校研究',frames23:'二十三校图框',proof23:'二十三校对勘',reading23:'二十三校连读',twentysecond:'二十二校研究',frames22:'二十二校图框',proof22:'二十二校对勘',reading22:'二十二校连读',twentyfirst:'二十一校研究',frames21:'二十一校图框',proof21:'二十一校对勘',reading21:'二十一校连读',twentieth:'二十校研究',frames20:'二十校图框',proof20:'二十校对勘',reading20:'二十校连读',nineteenth:'十九校研究',frames19:'十九校图框',proof19:'十九校对勘',reading19:'十九校连读',eighteenth:'十八校研究',frames18:'十八校图框',proof18:'十八校对勘',reading18:'十八校连读',seventeenth:'十七校研究',frames17:'十七校图框',proof17:'十七校对勘',reading17:'十七校连读',sixteenth:'十六校研究',frames16:'十六校图框',proof16:'十六校对勘',reading16:'十六校连读',fifteenth:'十五校研究',frames15:'十五校图框',proof15:'十五校对勘',reading15:'十五校连读',fourteenth:'十四校研究',frames14:'十四校图框',proof14:'十四校对勘',reading14:'十四校连读',thirteenth:'十三校研究',frames13:'十三校图框',proof13:'十三校对勘',reading13:'十三校连读',twelfth:'十二校研究',frames12:'十二校图框',proof12:'十二校对勘',reading12:'十二校连读',eleventh:'十一校研究',frames11:'十一校图框',proof11:'十一校对勘',reading11:'十一校连读',tenth:'十校研究',frames10:'复核30',proof10:'十校对勘',reading10:'十校连读',ninth:'九校研究',frames9:'复核 '+ninth.review9.length,proof9:'九校对勘',reading9:'九校连读',eighth:'八校研究',frames8:'复核 34',proof8:'八校对勘',reading8:'八校连读',seventh:'七校研究',frames7:'复核 37',proof7:'七校对勘',reading7:'七校连读',sixth:'六校研究',frames6:'复核 41',proof6:'六校对勘',reading6:'六校连读',fifth:'五校新证',frames5:'复核 45',proof5:'跨文字对勘',reading5:'五校连读',fourth:'四校',pending4:'待考 43',frames4:'复核 71',proof4:'异碑互校',third:'三校',focus3:'待考与单见',review3:'复核 148',proof3:'五志对勘',findings:'二校',unnoted:'未注 300',frames:'图框 217',parallels:'三碑互校',cases:'汉契对勘',diff:'版本与勘误',dates:'纪年',runs:'重文',src:'资料'}
const tag=l=>l.substring(0,3), seq=l=>+l.slice(4), lookup=l=>all[ids.get(l)]
const hist=l=>history.replaceState(null,'','#'+l)
function range(s){
 const [l,end]=s.split('-')
 return Array.from({length:(end?+end:seq(l))-seq(l)+1},(_,k)=>tag(l)+'.'+pad(seq(l)+k))
}
function original(l){
 const n=ids.get(l)
 return '<span role="img" aria-label="'+l+' 拓影取形" class="glyph" style="background-position:'+((n%32)*100/31)+'% '+(Math.floor(n/32)*100/22)+'%"></span>'
}
function second(l,other=false){
 if(l[0]==='H')return original(l)
 const n=ids.get(l)+(other?501:0)
 return '<span role="img" aria-label="'+l+(other?' N25':' Y57')+'" class="glyph updated" style="background-position:'+(n%32*100/31)+'% '+(Math.floor(n/32)*100/31)+'%"></span>'
}
const U=new Map(audit.unnoted.map(r=>[r[0],r]))
const at=(spec,l)=>spec.split(' ').some(z=>range(z).includes(l))
const trio=l=>'<div class="trio">'+[original(l),second(l),second(l,true)].map((img,j)=>'<div>'+img+'<small>'+['首版','阎刊新框','提案图'][j]+'</small></div>').join('')+'</div>'
const T=critical, cases3=new Map(T.focus.map(r=>[r[0],r])), ff=new Map(T.third_frames.map(r=>[r[0],r]))
const Q=fourth, notes4=new Map(Q.cases4.map(r=>[r[0],r])),rev4=new Map(Q.review4.map((r,i)=>[r[0],i]))
const isOpen=k=>open9.has(k)
function band4(k,show=false,seven=false){
 const i=rev4.get(k),r=Q.marks4[i]
 if(!r)return ''
 return '<div class="pair4">'+['阎刊','提案图'].map((name,s)=>{
  const n=i*2+s
  let ticks=[1+s*2,2+s*2].map(j=>'<i style="top:'+r[j]/1.92+'%"></i>').join('')
  const alt=Q.cuts4.find(v=>v[0]===(s?'N25':'Y57')&&(v[1]===k||v[2]===k))
  if(alt){
   const z=s?audit.frames[ids.get(k)].slice(14,17):ff.get(k).slice(6,9)
   const y=+r[1+2*s]+(alt[5]-z[0])*(r[2+2*s]-r[1+2*s])/(z[2]-z[0])
   ticks+='<i class="trial" style="top:'+y/1.92+'%"></i>'
  }
  if(show)ticks+=seamOverlay6(k,s?'N25':'Y57')
  if(seven)ticks+=mark7(k,s,r)
  return '<div><span class="strip4" role="img" aria-label="'+k+' '+name+'上下界" style="background-position:'+(n%12)*100/11+'% '+Math.floor(n/12)*100/11+'%">'+ticks+'</span>'+name+(alt?' · 试 '+alt[5]:'')+'</div>'
 }).join('')+'</div>'
}
function detail4(k){
 const r=notes4.get(k),f=Q.review4[rev4.get(k)],loc=Q.reading4.find(t=>at(t[0],k)),c=Q.witness4.filter(t=>at(t[1],k))
 return '<div class="study"><h3>四校 · '+link('reading.'+(+k.slice(1,3)),loc[0])+'</h3><p>'+loc[2]+'</p>'+
  (r?'<p><b>'+r[3]+'</b>　'+r[5]+'</p><p class="hint">'+refs3(r[4])+'</p>':'')+
  (f?band4(k)+'<p class="mini"><b>'+f[1]+'</b>　'+f[2]+'</p><p class="hint">红标旧界，青线试切。'+link('frames4','图框四校')+'</p>':'')+
  (c.length?'<details><summary>四校依据 · '+c.length+' 条</summary>'+c.map(evidence).join('')+'</details>':'')+'</div>'
}
function grid4(p){
 const F=p==='frames4',U=p==='pending4',data=F?Q.review4:U?Q.cases4:Q.witness4
 const filters=F?['暂取','试切','残缺','相连','未决']:U?['原悬置','替换段','释候','句位','形校','未定','歧分']:['準','永宁','留隐','陈哥','肯特','排行','孩子','N5319']
 const info=F?'红色短线标出三校阎刊、二校提案图的上下界。青色虚线是试切位置，数字为相应图上的纵坐标。26格暂取，仍有45格未决。':U?'前版待考43位。用“原悬置”查七位，用“替换段”查两组各两位。释候包括词组与功能，不能按字位数折算译字。':'Z 表示《耶律準》排本的私用字形次，详见凡例。留隐、萧陈哥别胥据新刊转引。另含肯特刻石、提案字表及引文校勘。'
 return '<h2>'+(F?'七十一处存疑图框':U?'四十三位逐字校记':'异碑与文献对勘')+'</h2><p>'+info+'　<a href="data/'+(F?'review4':U?'cases4':'witness4')+'.tsv">下载全表</a>　<a href="data/fourth.md">四校凡例</a></p><div class="bar"><div><select id="basis" aria-label="限定范围">'+['全部',...filters].map(s=>'<option>'+s+'</option>').join('')+'</select> <input id="filter" type="search" aria-label="查找校记" placeholder="字位、书名或关键词"></div><b id="count"></b></div><div id="results" class="gallery">'+data.map(r=>{
  const k=r[0],g=F?r[1]+(r[1]==='暂取'?'':' 未决'):U?r[3]+(r[2]==='悬置'?' 原悬置':'')+(['K04.10','K04.11','K07.28','K07.29'].includes(k)?' 替换段':''):r.slice(2,5).join(' ')
  return '<div class="card" data-basis="'+g.replaceAll('&','&amp;').replaceAll('"','&quot;')+'">'+(F?'<b>'+link(k)+'　'+ff.get(k)[1]+' → '+r[1]+'</b>'+band4(k)+'<p>'+r[2]+'</p>':U?'<b>'+link(k,glyph(k)+' '+k)+'　'+r[1]+'</b><p class="mini">'+r[6]+'　'+r[2]+' → '+r[3]+'</p><p>'+r[5]+'</p><p class="hint">'+refs3(r[4])+'</p>':'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function fourthPage(){
 const story=(s,label)=>'<p class="cap4">'+label+'　'+anchors(s)+'</p>'+strip(s.split(' ').flatMap(range))
 return '<h2>从名字倒读“诸男孩”</h2><p>万彬　第四版　·　<a href="paper/xiao-xiaozhong.pdf#page=23">论文第23页起 ↗</a></p>'+
 '<div class="newbar">'+link('reading.12','连读家系')+link('pending4','待考43位')+link('frames4','图框71处')+link('proof4','对勘42条')+'</div>'+
 '<section class="doc"><h3>一　郑哥、何乃两家的孩子</h3><p>先读每行头四位。爱氏系谱把其后各自的名字分成三组。吴英喆等所释《耶律準墓志》第四行有一串近形，释为诸男孩子。第六行改说女儿，末两形仍在。萧志前两处可按“诸男孩”试读，末一处缺少相同的前文。</p>'+
 story('K12.28-32 K13.01-07','郑哥支')+story('K13.24-33','何乃支')+story('K15.28-30','短式待考')+
 '<p>《準》排本的佗样两见，两次后面都是丙样。丙样九见，仅两处前面有佗样。不能把丙样单独释作孩子。参 W11–19、W42。</p></section>'+
 '<section class="doc"><h3>二　第三妻与第三日</h3>'+story('K07.01-06','第三妻与名字')+story('K13.08-14','第二妻与名字')+story('K14.30-33 K15.01-05','第四妻候选')+
 '<p>《準》第二十六行“第三日”的前两形也作卒样、札样，后面直接接日。故排行可以单独切出。何乃一支的半之与“第四”相似，却位于三个姓名之首。参 W14、W35。</p></section>'+
 '<section class="doc"><h3>三　西有里数，北无里数</h3>'+story('K05.18-26','西廿八里')+story('K06.04-10','在北候选')+
 '<p>永宁志两处上京之后有於、列样、北和里数。吴等另举“在北”双形，和第二排第三、四格的排本相合。此例未明出处。第六行可试读北方语，不填距离。参 W01、W22、W41。</p></section>'+
 '<section class="doc"><h3>四　十一位的中间两形</h3>'+story('K04.07-17','第四行')+story('K07.25-30 K08.01-05','第七行接第八行')+
 '<p>遮住第四、五位，另外九位能否自行把对段找出来？对每个方向遍查不重叠窗口。结果显示排本比两幅刊图整齐得多。表中为甲找乙与乙找甲的名次，首位为1。</p>'+
 table('所查 阎刊三校 提案图',Q.blind4.filter((r,i)=>i%2===0&&[0,2,6,10,12,14,16,24,32].includes(i)).map(r=>{const t=Q.blind4[Q.blind4.indexOf(r)+1];return [r[0],r[9]+' / '+t[9],r[12]+' / '+t[12]]}))+
 '<p>八位和后七位都能互相排第一。双形甲、乙指单取其中两形分别和第十六行比，两个方向都落后。保留完整串和词尾假说，双形的独立词界仍待定。</p></section>'+
 '<p class="hint"><a href="data/blind4.tsv">逐项名次</a>　<a href="data/masks4.tsv">十种遮位</a>　<a href="data/zhun4.tsv">準志检索</a>　<a href="data/fourth.md">四校凡例</a></p>'+
 Q.sources4.map(r=>'<p class="mini"><b>'+r[0]+'</b>　'+r[1]+'　'+r[2]+'　'+ext(r[8],r[3])+'　'+r[5]+'</p>').join('')
}
function glyph(l,other=false){
 if(other||l[0]!=='K')return second(l,other)
 const n=ids.get(l)
 return '<span role="img" aria-label="'+l+' 第三版" class="glyph third" style="background-position:'+(n%32*100/31)+'% '+(Math.floor(n/32)*100/15)+'%"></span>'
}
function scan3(k){
 return '<div class="trio">'+[second(k),glyph(k),second(k,true)].map((s,i)=>'<div>'+s+'<small>'+['阎刊二版','阎刊三版','提案图'][i]+'</small></div>').join('')+'</div>'
}
const refs3=s=>s.split(' ').map(z=>ids.has(z)?link(z):z).join('　')
function note3(r){
 return '<p class="mini"><b>'+r[5]+'　'+r[6]+'</b></p><p>'+r[8]+'</p><p class="hint">'+refs3(r[7])+'</p>'+(r[9]?'<p class="mini">爱录近形　'+refs3(r[9])+'</p>':'')
}
function detail3(k){
 const r=cases3.get(k),f=ff.get(k),v=T.witness3.filter(t=>at(t[1],k)),loc=T.reading.find(t=>at(t[0],k))
 let h='<div class="study"><h3>三校 · '+(f[9]||'爱录无对应格')+'</h3>'
 if(f[1]||Number(f[3])||Number(f[4]))h+=scan3(k)+'<p class="mini"><b>'+(f[1]||'邻界随调')+'</b>　'+f[2]+'</p>'
 if(r)h+='<div class="focus">'+note3(r)+'</div>'
 h+='<p class="mini">'+'<a href="data/reading.tsv">'+loc[0]+'　'+loc[1]+'</a>'+'<br>'+loc[2]+'</p>'
 if(v.length)h+='<details><summary>本次比勘 · '+v.length+' 条</summary>'+v.map(evidence).join('')+'</details>'
 for(const s of T.lexicon)if(at(s[1],k))h+='<p class="mini"><b>'+s[0]+'　'+s[3]+'</b>　'+s[4]+'。'+s[5]+'。<br>刘、王表 '+s[2]+'</p>'
 return h+'</div><hr class="sep"><b>第二版记录</b>'
}
function text3(p){
 const versions={34:thirtyfourth.reading34,33:thirtythird.reading33,32:thirtysecond.reading32,31:thirtyfirst.reading31,30:thirtieth.reading30,29:twentyninth.reading29,28:twentyeighth.reading28,27:twentyseventh.reading27,26:twentysixth.reading26,25:twentyfifth.reading25,24:twentyfourth.reading24,23:twentythird.reading23,22:twentysecond.reading22,21:twentyfirst.reading21,20:twentieth.reading20,19:nineteenth.reading19,18:eighteenth.reading18,17:seventeenth.reading17,16:sixteenth.reading16,15:fifteenth.reading15,14:fourteenth.reading14,13:thirteenth.reading13,12:twelfth.reading12,11:eleventh.reading11,10:tenth.reading10,9:ninth.reading9,8:eighth.reading8,7:seventh.reading7,6:sixth.reading6,5:V.reading5},names={34:'三十四校',33:'三十三校',32:'三十二校',31:'三十一校',30:'三十校',29:'二十九校',28:'二十八校',27:'二十七校',26:'二十六校',25:'二十五校',24:'二十四校',23:'二十三校',22:'二十二校',21:'二十一校',20:'二十校',19:'十九校',18:'十八校',17:'十七校',16:'十六校',15:'十五校',14:'十四校',13:'十三校',12:'十二校',11:'十一校',10:'十校',9:'九校',8:'八校',7:'七校',6:'六校',5:'五校'}
 const n=p==='reading'?34:Number(p.slice(7)),rows=versions[n],ver=names[n]
 const other=[34,33,32,31,30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5].filter(j=>j!==n).map(j=>link(j===34?'reading':'reading'+j,'查看'+names[j]+'连读')).join('　')
 return '<h2>十八行分段连读</h2><p>按刘本字位从上而下读，遇行末接读下一行。〔　〕内为组义候选、异说或未译说明，□ 是一处未定读位。括号外沿用旧注，原字可点击。'+ver+'分为'+rows.length+'段，段长与汉译字数无须相等。　'+other+'</p>'+
 '<p class="hint">'+Array.from({length:18},(_,i)=>'<a href="#'+p+'.'+(i+1)+'">第'+(i+1)+'行</a>').join('　')+'　<a href="data/reading'+n+'.tsv">下载连读稿</a></p>'+
 Array.from({length:18},(_,i)=>'<section class="line" id="rl'+(i+1)+'"><h3>第 '+(i+1)+' 行</h3>'+rows.filter(r=>r[0].startsWith('K'+pad(i+1)+'.')).map(([s,label,t,v])=>'<div class="rs"><div><b>'+label+'</b>　'+anchors(s)+'<p class="hint">'+v+'</p></div><div>'+strip(range(s))+'<p>'+t+'</p></div></div>').join('')+'</section>').join('')
}
function grid3(p){
 const F=p==='review3',U=p==='focus3'
 const title=F?'存疑框三校':U?'待考与单见字位':'五志对勘与转引校记'
 const info=F?'上版存疑148处。77处可暂定分界，另有残损46、连笔14、异录11。左右两版同据阎刊，提案图供对读。':U?'43处待考和77处单见重合27处，去重后逐一列出。释候指词组或语法功能有候选，句位只涉及分段，形校记录比形，歧分保留切分分歧。爱录近形按0.90检出，尚未改动刘本组号。':'V01–12以北大王、耶律祺、多罗里本志为主，V13–23核永宁郡公主志，V24–43核耶律昌允志。含异说、近形反证及引录分歧。'
 const filters=F?['可分','连笔','残损','异录','改界']:U?['待考','单见','交集','三重','释候','形校','句位','悬置','歧分']:['北大王','耶律祺','多罗里本','永宁','昌允','转引']
 const data=F?T.third_frames.filter(r=>r[1]):U?T.focus:T.witness3
 return '<h2>'+title+'</h2><p>'+info+'　<a href="data/'+(F?'third_frames':U?'focus':'witness3')+'.tsv">下载全表</a></p><div class="bar"><div><select id="basis" aria-label="限定范围">'+['全部',...filters].map(s=>'<option>'+s+'</option>').join('')+'</select> <input id="filter" type="search" aria-label="关键词" placeholder="字位、书名或关键词"></div><b id="count"></b></div><div id="results" class="gallery">'+data.map(r=>{
  const k=r[0],both=U&&r[2]&&r[3],change=F&&(Number(r[3])||Number(r[4]))
  const group=F?r[1]+(change?' 改界':''):U?r.slice(2,6).join(' ')+(both?' 交集'+(r[4]?' 三重':''):''):r.slice(2,5).join(' ')+(['V21','V22','V23','V37','V42','V43'].includes(k)?' 转引':'')
  return '<div class="card" data-basis="'+group.replaceAll('&','&amp;').replaceAll('"','&quot;')+'">'+(F?'<b>'+link(k)+'　'+r[1]+'</b>'+scan3(k)+'<p>'+r[2]+'</p><p class="hint">'+r[9]+'　上、下界变化 '+r[3]+' / '+r[4]+' 像素</p>':U?'<b>'+link(k,glyph(k)+' '+k)+'　'+r.slice(1,5).join(' ')+'</b>'+note3(r):'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function third(){
 const two=['K04.07-17','K07.25-30 K08.01-05'].map(s=>'<div class="eleven">'+s.split(' ').flatMap(range).map((k,i)=>'<div class="'+([3,4].includes(i)?'contrast':'')+'">'+cell(k,null,true)+'<small>'+k+'</small></div>').join('')+'</div>').join('')
 return '<h2>由两段重文读回家属与病卒</h2><p>万彬　第三版续考　·　<a href="paper/xiao-xiaozhong.pdf#page=16">第16页起 ↗</a></p><div class="newbar">'+link('reading','十八行连读')+link('focus3','待考与单见')+link('review3','逐框复核')+link('proof3','五志对勘')+'</div>'+
 '<h3>两段十一位，共首三形，换两形，再同六形</h3><div class="scroller">'+two+'</div><p>第二排从第7行读到第8行。着色的两位是两段相异之处，匹配据爱氏排本，上图供回看阎刊。放开行界，在81,735对不重叠窗口中只见这一对。这个格式由观察所得，不能据此宣布独立验证。</p>'+
 '<p class="hint"><a href="data/eleven.tsv">五档门槛</a>　<a href="data/alignment.tsv">逐位比较</a>　<a href="data/type_runs.tsv">行内与跨行检索</a></p>'+
 '<div class="gallery"><div class="card"><h3>排行后面可换名</h3>'+pair('K07.01-06')+pair('K13.08-14')+pair('K14.02-07')+'北大王志的第二妻、第三妻支持分段。耶律祺志的第二后另有下文。'+link('K10.23','回看另一处第二')+'。</div>'+
 '<div class="card"><h3>八位中的第二、三位</h3>'+pair('K06.14-21')+pair('K08.19-26')+pair('K16.01-03')+'两种判据下，只有这一对相邻字在两处重文之外复见。<a href="data/eight.tsv">全部子串检索</a></div>'+
 '<div class="card"><h3>卒语还是年号</h3>'+pair('K04.30-32')+pair('K05.01-02')+pair('K10.15-19')+pair('K11.01-05')+'首两排连读可与末两排比五形。爱氏排本相合，刘录第四形有别。清宁说仍存。</div>'+
 '<div class="card"><h3>时刻、地点与方位</h3>'+pair('K05.15-17')+pair('K05.18-26')+pair('K12.01-03')+'子时后的奔样有昌允、永宁例可校。地名后於与西之间还有一个连接形。时后也有另写寺样的例子。</div></div>'+
 '<h3>对音和构件核查</h3><p>下表引刘凤翥、王云龙2004年附录一。编号只在该表内通用，按名称或用法查核，未获旁证的读音不写回原注。</p>'+table('号 萧志 刘王表 对音或查核点 依据 限制',T.lexicon.map(([n,s,...r])=>[n,anchors(s),...r]))+
 '<h3>增核文献</h3>'+T.sources3.map(r=>'<div class="src"><b>'+r[0]+'</b><div>'+ext(r[8],r[3])+'　'+r[1]+'　'+r[2]+'<p class="hint">'+r[5]+'　PDF '+r[6]+'</p>'+r[7]+'</div></div>').join('')
}
function evidence(r){
 return '<p class="mini"><b>'+r[0]+'　'+r[2]+'</b></p><p>'+r[3]+'</p><p>'+r[4]+'</p><p class="hint">'+r[5]+'　'+r[6].split(/\s+/).map((u,j)=>ext(u,'原文'+(j+1))).join('　')+'</p>'
}
function extra(l){
 const r=U.get(l),f=audit.frames[ids.get(l)]
 let h='<div class="study">'+trio(l)+'<p class="hint">'+f[2]+'　'+(f[3]||'原常规框')+'　'+f[4]+'</p>'
 if(r)h+='<div class="focus"><b>'+r[2]+'　'+r[6]+'</b><p class="hint">'+r[5]+'　'+r[3]+'　组内 '+r[4]+'</p><p>'+r[8]+'</p><p class="hint">'+r[7]+'<br>'+(+r[12]>1?'最长同序 '+r[12]+' 位　'+r[13]:+r[12]?'仅单形复见':'该组在本志单见')+'</p></div>'
 for(const [s,t,old,now,v] of audit.revisions)if(at(s,l))h+='<p class="mini"><b>'+t+'</b>　'+old+'。'+now+'<br>'+v+'</p>'
 for(const [s,t,v,now,limit] of audit.sounds)if(at(s,l))h+='<p class="mini"><b>'+t+'</b>　'+now+'。'+limit+'<br>'+v+'</p>'
 const x=audit.parallels.filter(r=>at(r[1],l))
 if(x.length)h+='<details><summary>跨碑与前说 · '+x.length+' 条</summary>'+x.map(evidence).join('')+'</details>'
 return h+'</div>'
}
const anchors=s=>s.split(' ').map(t=>link(t.split('-')[0],t)).join('　')
function findings(){
 const fields=['范围 处理 前说或旧框 复核意见 依据','范围 性质 参照 拟读方向 限制']
 const data=[audit.revisions,audit.sounds].map((a,i)=>table(fields[i],a.map(([s,...r])=>[anchors(s),...r])))
 const ranks=audit.parts.filter(r=>r[1]==='下'&&r[3]==='Y57'&&r[4]==='0.3750').map(r=>{
  const p=audit.parts.filter(a=>a[0]===r[0]&&a[1]==='下').map(a=>a[7])
  return [link(r[0]),glyph(r[0]),p.slice(0,3).join(' / '),glyph(r[0],true),p.slice(3).join(' / ')]
 })
 return '<h2>重文、合写与异读</h2><p>以刘本为底本，原注与后说分开读。点击证据中的字位可回到志石。<a href="paper/xiao-xiaozhong.pdf#page=10">第二版续考 ↗</a></p><div class="gallery">'+
 '<div class="card"><h3>八位中的两位</h3>'+pair('K06.14-21')+pair('K08.19-26')+pair('K16.01-03')+'前两排的第二、三位在第十六行再见，后面换了一个形。三个例子还不足以说明这个双形的词义。</div>'+
 '<div class="card"><h3>排行、称谓与名段</h3>'+pair('K07.01-06')+pair('K14.02-07')+pair('K13.08-14')+pair('K14.30-33')+'试按两位一组读前两排。先由习涅志与本志其他亲属段检验中间的妻称。</div></div>'+
 '<h3>下部接近独写「於」的程度</h3><p>以八枚旁注於的单形作参照，余493位逐一比较。表列切点在内框高度 1/3、3/8、5/12 时的名次，越小越近。末两例为对照。</p>'+table('字位 阎刊 三种切点 提案图 三种切点',ranks)+
 '<p class="hint"><a href="data/parts.tsv">上下部全部试验</a>　<a href="data/before045.tsv">妻称首形复查</a>　<a href="data/regroup.tsv">四种改组</a>　<a href="data/contexts.tsv">各组前后邻字</a></p>'+
 '<h3>逐条校议　16 条</h3>'+data[0]+'<h3>音义及反例　12 组</h3><p>N25 冒号后列 PDF 页码，# 后为条号。提案中的拟音仍待验证。LW 编号沿用首版。</p>'+data[1]
}
function review(page){
 const isF=page==='frames',isU=page==='unnoted'
 let rows=isF?audit.frames.filter(r=>r[3]):isU?audit.unnoted:audit.parallels
 const title=isF?'逐框复核':isU?'刘本未注字位':'三碑对勘'
 const intro=isF?'左起为原框、阎刊新框、提案图取形。只评边界与残损。69 框可分，148 框存疑。两图的传拓关系未定。':isU?'300 位分属 124 条校记。所列题目针对考察范围，一个字位只显示自己在组中的位置。旧说、外比、内比、待考表示本条主要依据。':'萧志 K。耶律延宁 Y、萧袍鲁 P、耶律习涅 X 的坐标据刘本和表内所列版本。每条为一次对勘，同一碑例可能反复引用。'
 const opts=isF?['重划','微调','沿用','可分','存疑']:isU?['旧说','外比','内比','待考','独见']:['延宁','袍鲁','习涅','病','妻','官','年']
 return '<h2>'+title+'</h2><p>'+intro+'　<a href="data/'+(isF?'frames':isU?'unnoted':'parallels')+'.tsv">数据表 ↗</a></p><div class="bar"><div><select id="basis" aria-label="限定范围">'+['全部',...opts].map(s=>'<option>'+s+'</option>').join('')+'</select> <input id="filter" type="search" aria-label="筛选校记" placeholder="筛选字位或关键词"></div><b id="count"></b></div><div id="results" class="gallery">'+rows.map(r=>{
 let f=isF?r.slice(2,4).join(' '):isU?r[5]+(+r[9]===0?' 独见':''):r.slice(2,5).join(' ').replaceAll('耶律習涅','习涅')
 let h=isF?'<b>'+link(r[0])+'　'+r[2]+' · '+r[3]+'</b>'+trio(r[0])+'<p>'+r[4]+'</p>':isU?'<b>'+link(r[0],glyph(r[0])+' '+r[0])+'　'+r[1]+'　'+r[5]+'</b><h3>'+r[6]+'</h3><p class="hint">'+r[2]+' · '+r[3]+'　'+r[4]+'</p><p>'+r[8]+'</p><p class="hint">'+r[7]+'　同组另见 '+r[9]+' 次</p>':'<b>'+anchors(r[1])+'</b>'+evidence(r)
 return '<div class="card" data-basis="'+f.replaceAll('&','&amp;').replaceAll('"','&quot;')+'">'+h+'</div>'
 }).join('')+'</div>'
}
function bindFilters(p){
 const box=$('#filter')
 if(!box)return
 const results=[...document.querySelectorAll('#results .card')]
 const search=()=>{
  const q=normal(box.value.trim()),b=$('#basis').value
  let n=0
  for(const el of results){
    const keep=(!q||normal(el.textContent).includes(q))&&(b==='全部'||el.dataset.basis.includes(b))
    el.hidden=!keep
    if(keep)n++
  }
  $('#count').textContent=n+' / '+results.length
 }
 box.oninput=search
 $('#basis').onchange=search
 search()
}
function cell(l,selected,short=false){
 const r=lookup(l),h=l[0]==='H',g=h?r[3]:r[2],need=h?r[5]!=='A':isOpen(l)
 return '<button class="cell '+(need?'maybe ':'')+(l===selected?'chosen':'')+'" title="'+l+' '+(g||'未注')+'" data-id="'+l+'" aria-label="'+l+' '+(g||'未注')+'"><b>'+l.slice(-2)+'</b>'+glyph(l)+(short?'':'<i class="'+(g.length>3?'long':'')+'">'+(g||'·')+'</i>')+'</button>'
}
const link=(l,t=l)=>'<a href="#'+l+'">'+t+'</a>'
const ext=(l,t)=>'<a target="_blank" rel="noopener" href="'+l+'">'+t+' ↗</a>'
const source=(name,page,title)=>ext(D.sources.find(r=>r[0]===name)[8]+'#page='+page,title)
const strip=rr=>'<div class="row">'+rr.map(l=>cell(l,null)).join('')+'</div>'
const pair=s=>'<div class="pair"><strong>'+s.replace('-','–')+'</strong>'+strip(range(s))+'</div>'
function table(labels,rows){return '<div class="scroller"><table><thead><tr>'+labels.split(' ').map(t=>'<th>'+t+'</th>').join('')+'</tr></thead><tbody>'+rows.map(rr=>'<tr>'+rr.map(v=>'<td>'+(v||'—')+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'}
const byLoc=(l,r)=>r[1]===tag(l)&&+r[2]<=seq(l)&&+r[3]>=seq(l)
const jumps=ls=>'<div class="jump">'+ls.map(l=>link(l)).join('')+'</div>'
let orient=false,query='', side='K'
function detail(l){
 const r=lookup(l),h=l[0]==='H',sn=tag(l),xy=h?r.slice(6,10):ff.get(l).slice(5,9)
 const cp=h?D.cover_notes.find(v=>v[0]===l):null
 const v=h?D.cover.find(x=>x[0]===sn):D.a06.find(x=>x[0]===sn)
 const same=(h?D.cover_cells:D.khitan).filter(a=>a[0]!==l&&(h?a[3]===r[3]:a[1]===r[1])).map(a=>a[0])
 const label=h?'隶定　'+r[3]+'　·　'+r[5]:'刘本旁注　'+(r[2]||'未注')
 const notes=h?(cp?'<p>'+cp[7]+'</p><p class="hint">阎文摘引　'+(cp[2]||'未及')+'<br>爱氏 2006　'+cp[3]+'　吉本 2013　'+cp[4]+'</p>':'<p>'+v[5]+'</p>'):
 '<p>'+(r[3]||'')+'</p><p class="hint">'+r[1]+' · 首版框'+r[4]+(r[9]?'<br>比较形 '+r[9]+'　'+r[12]+'　'+r[11]+'<br>'+r[13]:'')+'</p><p class="hint">'+v[10]+'</p>'
 const remarks=D.claims.filter(a=>byLoc(l,a)).map(a=>'<p class="mini"><b>'+a[4]+'</b>　'+a[7]+'<br><span class="hint">'+a[5]+'</span></p>').join('')
 const cs=D.cases.map((c,i)=>c[2].split(' ').flatMap(range).includes(l)?link('cases.'+i,c[0]):'').filter(Boolean).join('　')
 return '<div class="label">'+l+'　'+(h?'汉文志盖':'契丹大字志石')+'</div><div class="hero">'+glyph(l)+'</div><h3>'+label+'</h3>'+(h?'':more34(l)+prev34(more33(l))+prev33(more32(l))+prev32(more31(l))+prev31(more30(l))+prev30(more29(l))+prev29(more28(l))+prev28(more27(l))+prev27(more26(l))+prev26(more25(l))+prev25(more24(l))+prev24(more23(l))+prev23(more22(l))+prev22(more21(l))+prev21(more20(l))+prev20(more19(l))+prev19(more18(l))+prev18(more17(l))+prev17(more16(l))+prev16(more15(l))+prev15(more14(l))+prev14(more13(l))+prev13(more12(l))+prev12(more11(l))+prev11(more10(l))+prev10(more9(l))+eightView9(more8(l))+sevenView8(more7(l))+sixView7(more6(l))+more5(l)+detail4(l)+detail3(l)+extra(l))+notes+
 (same.length?'<b class="mini">'+(h?'同字再见':'同组候选')+'</b>'+jumps(same):'')+remarks+(cs?'<p class="mini">'+cs+'</p>':'')+
 '<hr class="sep"><div class="mono">阎刊图框　'+xy.join(' · ')+'</div><div class="mini">'+source('Y57',9,'原刊图版')+'　'+(h?source('Y13',40,'吉本录文'):source('L98',+sn.slice(1)>=15?14:13,'刘本摹文'))+'</div>'
}
const map='郑鄭药藥军軍宁寧师師辽遼国國时時静靜萧蕭亲親龙龍马馬孙孫内內妇婦于於岁歲兴興节節属屬庆慶'
function normal(s){return [...s.toUpperCase()].map(c=>map.indexOf(c)>=0&&map.indexOf(c)%2===0?map[map.indexOf(c)+1]:c).join('')}
function book(l){
 const h=l[0]==='H',q=normal(query),rows=h?D.cover_cells:D.khitan,ls=[...new Set(rows.map(a=>tag(a[0])))]
 let html='<div class="bar"><div><select id="chooser" aria-label="选择行">'+ls.map(x=>'<option '+(x===tag(l)?'selected':'')+'>'+x+'</option>').join('')+'</select><button id="flip">'+(orient?'横向逐行':'直排全碑')+'</button><button id="reset">全部'+rows.length+'位</button></div><form><input id="q" placeholder="字位、旁注、姓名或比形组" aria-label="检索"><button>检索</button></form></div>'
 const hint=h?'据阎刊图版壹 · 1。逐字宽式隶定，点号标 B、C 级。行尾接读，保留刻本用字。':'据阎刊图版壹 · 2 分格，依刘本编号。201 位有旁注，余 300 位在该本无注。点击字位可见九校分段及书证。红点标仍存疑的'+open9.size+'框。'
 html+='<p class="hint">'+hint+'　点击任一字形可看位置、释注与异说。</p>'
 let rr=rows, blocks=''
 if(q){
  const hit=new Set(),cats=h?D.cover:D.claims
  if(h){
   const text=normal(rows.map(r=>r[3]).join(''))
   for(let j=text.indexOf(q);j!==-1;j=text.indexOf(q,j+1))for(let k=0;k<q.length;k++)hit.add(rows[j+k][0])
  }else if(q.length>1)for(const a of cats) if(normal(a[4]).includes(q))for(const r of rows)if(byLoc(r[0],a))hit.add(r[0])
  rr=rows.filter(r=>normal(h?[r[0],r[3],r[4]].join(' '):[r[0],r[1],r[2],r[9],...(U.get(r[0])||[]).slice(5,9),...(cases3.get(r[0])||[]).slice(5,9)].join(' ')).includes(q)||hit.has(r[0]))
 }
 for(const s of ls){
  let a=rr.filter(r=>tag(r[0])===s)
  if(!a.length)continue
  const row=a.map(r=>(orient&&r[0]==='K17.06'&&!q?'<div class="gap"></div>':'')+cell(r[0],l,orient)).join('')
  if(orient)blocks+='<div class="col"><span class="mono">'+s+'</span>'+row+'</div>'
  else blocks+='<div id="r'+s+'" class="line"><h3>'+s+'<span>'+a.length+' 位</span></h3><div class="row">'+row+'</div>'+(h?'<p class="text">'+D.cover.find(v=>v[0]===s)[1]+'</p>':'')+'</div>'
 }
 $('#screen').innerHTML=html+'<div class="book"><div class="'+(orient?'vert':'')+'">'+(blocks||'<p>本面未检得。可改查单字或切换另一面。</p>')+'</div><aside>'+detail(l)+'</aside></div>'
 $('#q').value=query
 $('#chooser').onchange=e=>{query='';go(e.target.value+'.01',true)}
 $('#flip').onclick=()=>{orient=!orient;book(l)}
 $('#reset').onclick=()=>{orient=false;query='';go(l[0]+'01.01',true)}
 $('form').onsubmit=e=>{e.preventDefault();query=$('#q').value.trim();orient=false
  const x=query.toUpperCase()
  if(ids.has(x)){query='';go(x,true)}else book(l)}
}
function studies(which){
 const list=D.cases.map((r,i)=>'<article class="card" id="c'+i+'"><span class="pill">'+r[1]+'</span>'+link('cases.'+i,'第 '+(i+1)+' 则')+'<h3>'+r[0]+'</h3>'+r[2].split(' ').map(pair).join('')+'<p>'+r[3]+'</p><div class="hint">'+r[4]+'</div></article>')
 return '<h2>两面参读</h2><p>按字位并看拓影。汉文与契丹文各有详略，行次也各自独立。'+(which!=null?link('cases','查看全部十六则'):'')+'</p><div class="'+(which!=null?'doc':'gallery')+'">'+(which!=null?list[which]:list.join(''))+'</div>'
}
function diffs(){
 return '<h2>501 位、505 格、506 字</h2><p>计数以可逐项核对的排本为限。刘本各行以 K 编号，爱氏第17行两处方框计位。第4行附录重数较正文少一格。'+source('L98',13,'刘本')+'　'+source('A06',4,'爱氏附录')+'</p>'+
 '<div class="card"><h3>六处取形　·　各组左为阎刊，右为 N5319</h3><div class="scroller"><div style="min-width:755px"><div style="display:grid;grid-template-columns:repeat(6,1fr);text-align:center">'+['K05.20','K06.13','K07.24','K10.12','K09.04','K10.21'].map(v=>link(v)).join('')+'</div><img style="display:block;width:100%;mix-blend-mode:multiply" alt="前四组山於与日於，第五组年下短横，第六组白样形上下文" src="assets/boundaries.png"></div></div><p class="hint">各取前后笔画供核分界，比例因图源而异。图版之间的传拓关系未明。<a href="data/witnesses.tsv">原图位置</a></p></div>'+
 table('行 刘本 爱氏正文 爱氏附录 刘位→爱位 复核',D.a06.map(r=>[link(r[0]+'.01',r[0]),r[3],r[4],r[5],r[9],r[10]]))+
 '<hr class="sep"><h2>引例与归属</h2>'+table('号 出处 问题 直接核据 处理',D.errata)+
 '<hr class="sep"><h2>汉文逐处校记</h2><p class="hint">摘引栏的横线表示该句未引及。末列区分 A 形迹清楚、B 需参读、C 暂存疑。</p>'+table('字位 本录 阎摘 爱氏 吉本 类别 级 判断',D.cover_notes.map(r=>[link(r[0]),...r.slice(1)]))
}
function dates(){
 return '<h2>从月朔算到日序</h2><p>每项取辽历朔日为起点。公历列按格里历规则上推。无日数者只记朔，推算的干支不回填刻文。</p>'+table('字位 拟系 朔日（儒略） 日序 儒略历 回推公历 年月日干支 说明',D.calendar.map(r=>[link(r[0].slice(0,1)==='K'?r[0].slice(0,6):'H12.01',r[0]),r[1],r[8]+' '+r[9],r[4],r[12],r[13],[r[15],r[16],r[17]].join(' '),r[19]]))+
 '<hr class="sep"><h2>逐条核读</h2>'+claims('B')+'<p>'+ext(D.calendar[0][20],'朔闰异同表')+'　<a href="data/calendar.tsv">历算数据</a></p>'
}
function claims(c){return table('起位 条目 前说 刘本复读 判断',D.claims.filter(r=>r[0][0]===c).map(r=>[link(r[1]+'.'+pad(r[2])),...r.slice(4)]))}
function runs(){
 return '<h2>重复出现的字串</h2><p>由人工比形组检出 25 对行内连续重文。表中名次沿用前两版，图形按三校框显示。双向均居首的首版有 6 对，新框 5 对，提案图 4 对，三次都通过的有 2 对。分数仅衡量黑白图形，不能直接决定读音、字义或亲属关系。</p><div class="gallery">'+D.runs.map(([n,a,b,c,d],i)=>{
 const u=audit.retest[2*i],v=audit.retest[2*i+1]
 return '<div class="card"><span class="pill">'+n+' 位</span>'+(u[9]==1&&v[9]==1&&u[13]==1&&v[13]==1?'两图双向首位':'候选')+pair(a+'-'+b.slice(4))+pair(c+'-'+d.slice(4))+'<p class="hint">首版相似度 '+u[3]+'　正向 '+u[4]+'/'+u[5]+'　反向 '+v[4]+'/'+v[5]+'<br>新框 '+u[8]+'　正反名次 '+u[9]+' / '+v[9]+'<br>提案图 '+u[12]+'　正反名次 '+u[13]+' / '+v[13]+'</p></div>'
 }).join('')+'</div>'
}
function src(){
 return '<h2>拓影与文献</h2><p>原刊图版与研究用扫描件按来源链接，不整本转载。代号后的页码为印本页或影印编页。点击书名进入所据文件。</p>'+
 [...new Map([...D.sources,...audit.further,...sixth.sources6,...seventh.sources7,...eighth.sources8,...ninth.sources9,...tenth.sources10,...eleventh.sources11,...twelfth.sources12,...thirteenth.sources13,...fourteenth.sources14,...fifteenth.sources15,...sixteenth.sources16,...seventeenth.sources17,...eighteenth.sources18,...nineteenth.sources19,...twentieth.sources20,...twentyfirst.sources21,...twentysecond.sources22,...twentythird.sources23,...twentyfourth.sources24,...twentyfifth.sources25,...twentysixth.sources26,...twentyseventh.sources27,...twentyeighth.sources28,...twentyninth.sources29,...thirtieth.sources30,...thirtyfirst.sources31,...thirtysecond.sources32,...thirtythird.sources33,...thirtyfourth.sources34].map(r=>[r[0],r])).values()].reverse().map(r=>'<div class="src"><strong>'+r[0]+'</strong><div>'+r[1]+'　'+r[2]+'　'+ext(r[8],r[3])+'<p class="hint">'+r[4]+'　·　'+r[5]+'　·　PDF '+r[6]+'</p>'+r[7]+'</div></div>').join('')+
 '<p><a href="data/sources.tsv">来源与文件校验值</a>　<a href="data/khitan.tsv">契丹文位置表</a>　<a href="data/cover_cells.tsv">汉文位置表</a></p><h2>官名、亲属与地名</h2>'+claims('A')+'<hr class="sep"><h2>异说</h2>'+claims('C')
}
function go(x,focus=false){
 const l=ids.has(x)?x:null
 const parts=x.split('.')
 if(parts[0]==='reading34')parts[0]='reading'
 if(!parts[0]||parts[0]==='home')parts[0]='thirtyfourth'
 let p=l?l[0]:Object.hasOwn(tabs,parts[0])?parts[0]:'K'
 if(p!==side){query='';orient=false}
 side=p
 const major=['K','H','thirtyfourth','frames34','proof34','reading','cases','diff','dates','runs','src']
 const tab12=k=>'<a href="#'+k+'" class="'+(p===k?'active':'')+'"'+(p===k?' aria-current="page"':'')+'>'+tabs[k]+'</a>'
 const back=Object.keys(tabs).filter(k=>!major.includes(k))
 $('#tabs').innerHTML=major.map(tab12).join('')+'<details class="old-tabs"'+(back.includes(p)?' open':'')+'><summary>历次校本</summary><div>'+back.map(tab12).join('')+'</div></details>'
 if(l||p==='K'||p==='H'){
  const active=l||p+'01.01'
  book(active)
  if(focus){
   const ch=$('.chosen')
   if(innerWidth<901)$('aside').scrollIntoView({block:'start'})
   else if(ch&&(ch.getBoundingClientRect().top<0||ch.getBoundingClientRect().bottom>innerHeight))ch.scrollIntoView({block:'center',inline:'center'})
  }
 }else{
  const j=parts.length>1?Number(parts[1]):null
  $('#screen').innerHTML=p==='cases'?studies(Number.isInteger(j)&&D.cases[j]?j:null):({diff:diffs,dates,runs,src,findings,frames:review,unnoted:review,parallels:review,reading:text3,reading5:text3,reading6:text3,reading7:text3,reading8:text3,reading9:text3,reading10:text3,reading11:text3,reading12:text3,reading13:text3,reading14:text3,reading15:text3,reading16:text3,reading17:text3,reading18:text3,reading19:text3,reading20:text3,reading21:text3,reading22:text3,reading23:text3,reading24:text3,reading25:text3,reading26:text3,reading27:text3,reading28:text3,reading29:text3,reading30:text3,reading31:text3,reading32:text3,reading33:text3,thirtyfourth:head34,frames34:grid34,proof34:grid34,thirtythird:()=>prev34(head33()),frames33:()=>prev34(grid33('frames33')),proof33:grid33,thirtysecond:()=>prev33(head32()),frames32:()=>prev33(grid32('frames32')),proof32:grid32,thirtyfirst:()=>prev32(head31()),frames31:()=>prev32(grid31('frames31')),proof31:grid31,thirtieth:()=>prev31(head30()),frames30:()=>prev31(grid30('frames30')),proof30:grid30,twentyninth:()=>prev30(head29()),frames29:()=>prev30(grid29('frames29')),proof29:grid29,twentyeighth:()=>prev29(head28()),frames28:()=>prev29(grid28('frames28')),proof28:grid28,twentyseventh:()=>prev28(head27()),frames27:()=>prev28(grid27('frames27')),proof27:grid27,twentysixth:()=>prev27(head26()),frames26:()=>prev27(grid26('frames26')),proof26:grid26,twentyfifth:()=>prev26(head25()),frames25:()=>prev26(grid25('frames25')),proof25:grid25,twentyfourth:()=>prev25(head24()),frames24:()=>prev25(grid24('frames24')),proof24:grid24,twentythird:()=>prev24(head23()),frames23:()=>prev24(grid23('frames23')),proof23:grid23,twentysecond:()=>prev23(head22()),frames22:()=>prev23(grid22('frames22')),proof22:grid22,twentyfirst:()=>prev22(head21()),frames21:()=>prev22(grid21('frames21')),proof21:grid21,twentieth:()=>prev21(head20()),frames20:()=>prev21(grid20('frames20')),proof20:grid20,nineteenth:()=>prev20(head19()),frames19:()=>prev20(grid19('frames19')),proof19:grid19,eighteenth:()=>prev19(head18()),frames18:()=>prev19(grid18('frames18')),proof18:grid18,seventeenth:()=>prev18(head17()),frames17:()=>prev18(grid17('frames17')),proof17:grid17,sixteenth:()=>prev17(head16()),frames16:()=>prev17(grid16('frames16')),proof16:grid16,fifteenth:()=>prev16(head15()),frames15:()=>prev16(grid15('frames15')),proof15:grid15,fourteenth:()=>prev15(head14()),frames14:()=>prev15(grid14('frames14')),proof14:grid14,thirteenth:()=>prev14(head13()),frames13:()=>prev14(grid13('frames13')),proof13:grid13,twelfth:()=>prev13(head12()),frames12:()=>prev13(grid12('frames12')),proof12:grid12,eleventh:()=>prev12(head11()),frames11:()=>prev12(grid11('frames11')),proof11:grid11,tenth:()=>prev11(head10()),frames10:()=>prev11(grid10('frames10')),proof10:grid10,ninth:()=>prev10(head9()),frames9:()=>prev10(grid9('frames9')),proof9:grid9,eighth:()=>eightView9(head8()),frames8:()=>eightView9(grid8("frames8")),proof8:grid8,seventh:()=>sevenView8(head7()),frames7:()=>sevenView8(grid7('frames7')),proof7:grid7,sixth:()=>sixView7(head6()),frames6:grid6,proof6:grid6,fifth:head5,frames5:grid5,proof5:grid5,fourth:fourthPage,proof4:grid4,frames4:grid4,pending4:grid4,third,review3:grid3,focus3:grid3,proof3:grid3})[p](p)
  bindFilters(p)
  if(['frames6','frames7','frames8','frames9','frames10','frames11','frames12','frames13','frames14','frames15','frames16','frames17','frames18','frames19','frames20','frames21','frames22','frames23','frames24','frames25','frames26','frames27','frames28','frames29','frames30','frames31','frames32','frames33','frames34'].includes(p))bindFrames6()
  const tail=parts.slice(1).join('.')
  const frame=['frames6','frames7','frames8','frames9','frames10','frames11','frames12','frames13','frames14','frames15','frames16','frames17','frames18','frames19','frames20','frames21','frames22','frames23','frames24','frames25','frames26','frames27','frames28','frames29','frames30','frames31','frames32','frames33','frames34'].includes(p)?document.getElementById('frame'+tail):
    p==='proof34'?document.getElementById('proof34'+tail):
    p==='thirtyfourth'?document.getElementById(({cases:'thirtyfourCases',suffix:'thirtyfourSuffix',boundary:'thirtyfourBoundary',sources:'thirtyfourSources'})[tail]||'case34'+tail):
    p==='proof33'?document.getElementById('proof33'+tail):
    p==='thirtythird'?document.getElementById(({cases:'thirtythreeCases',suffix:'thirtythreeSuffix',boundary:'thirtythreeBoundary',sources:'thirtythreeSources'})[tail]||'case33'+tail):
    p==='proof32'?document.getElementById('proof32'+tail):
    p==='thirtysecond'?document.getElementById(({cases:'thirtytwoCases',suffix:'thirtytwoSuffix',boundary:'thirtytwoBoundary',sources:'thirtytwoSources'})[tail]||'case32'+tail):
    p==='proof31'?document.getElementById('proof31'+tail):
    p==='thirtyfirst'?document.getElementById(({cases:'thirtyoneCases',suffix:'thirtyoneSuffix',boundary:'thirtyoneBoundary',sources:'thirtyoneSources'})[tail]||'case31'+tail):
    p==='proof30'?document.getElementById('proof30'+tail):
    p==='thirtieth'?document.getElementById(({cases:'thirtyCases',suffix:'thirtySuffix',boundary:'thirtyBoundary',sources:'thirtySources'})[tail]||'case30'+tail):
    p==='proof29'?document.getElementById('proof29'+tail):
    p==='twentyninth'?document.getElementById(({cases:'twentynineCases',suffix:'twentynineSuffix',boundary:'twentynineBoundary',sources:'twentynineSources'})[tail]||'case29'+tail):
    p==='proof28'?document.getElementById('proof28'+tail):
    p==='twentyeighth'?document.getElementById(({cases:'twentyeightCases',suffix:'twentyeightSuffix',boundary:'twentyeightBoundary',sources:'twentyeightSources'})[tail]||'case28'+tail):
    p==='proof27'?document.getElementById('proof27'+tail):
    p==='twentyseventh'?document.getElementById(({cases:'twentysevenCases',suffix:'twentysevenSuffix',boundary:'twentysevenBoundary',sources:'twentysevenSources'})[tail]||'case27'+tail):
    p==='proof26'?document.getElementById('proof26'+tail):
    p==='twentysixth'?document.getElementById(({cases:'twentysixCases',suffix:'twentysixSuffix',boundary:'twentysixBoundary',sources:'twentysixSources'})[tail]||'case26'+tail):
    p==='proof25'?document.getElementById('proof25'+tail):
    p==='twentyfifth'?document.getElementById(({cases:'twentyfiveCases',suffix:'twentyfiveSuffix',boundary:'twentyfiveBoundary',sources:'twentyfiveSources'})[tail]||'case25'+tail):
    p==='proof24'?document.getElementById('proof24'+tail):
    p==='twentyfourth'?document.getElementById(({cases:'twentyfourCases',suffix:'twentyfourSuffix',boundary:'twentyfourBoundary',sources:'twentyfourSources'})[tail]||'case24'+tail):
    p==='proof23'?document.getElementById('proof23'+tail):
    p==='twentythird'?document.getElementById(({cases:'twentythreeCases',suffix:'twentythreeSuffix',boundary:'twentythreeBoundary',sources:'twentythreeSources'})[tail]||'case23'+tail):
    p==='proof22'?document.getElementById('proof22'+tail):
    p==='twentysecond'?document.getElementById(({cases:'twentytwoCases',suffix:'twentytwoSuffix',boundary:'twentytwoBoundary',sources:'twentytwoSources'})[tail]||'case22'+tail):
    p==='proof21'?document.getElementById('proof21'+tail):
    p==='twentyfirst'?document.getElementById(({cases:'twentyoneCases',suffix:'twentyoneSuffix',boundary:'twentyoneBoundary',sources:'twentyoneSources'})[tail]||'case21'+tail):
    p==='proof20'?document.getElementById('proof20'+tail):
    p==='twentieth'?document.getElementById(({cases:'twentyCases',suffix:'twentySuffix',boundary:'twentyBoundary',sources:'twentySources'})[tail]||'case20'+tail):
    p==='proof19'?document.getElementById('proof19'+tail):
    p==='nineteenth'?document.getElementById(({cases:'nineteenCases',suffix:'nineteenSuffix',boundary:'nineteenBoundary',sources:'nineteenSources'})[tail]||'case19'+tail):
    p==='proof18'?document.getElementById('proof18'+tail):
    p==='eighteenth'?document.getElementById(({cases:'eighteenCases',suffix:'eighteenSuffix',boundary:'eighteenBoundary',sources:'eighteenSources'})[tail]||'case18'+tail):
    p==='proof17'?document.getElementById('proof17'+tail):
    p==='seventeenth'?document.getElementById(({cases:'seventeenCases',suffix:'seventeenSuffix',boundary:'seventeenBoundary',sources:'seventeenSources'})[tail]||'case17'+tail):
    p==='proof16'?document.getElementById('proof16'+tail):
    p==='sixteenth'?document.getElementById(({cases:'sixteenCases',suffix:'sixteenSuffix',boundary:'sixteenBoundary',sources:'sixteenSources'})[tail]||'case16'+tail):
    p==='proof15'?document.getElementById('proof15'+tail):
    p==='fifteenth'?document.getElementById(({cases:'fifteenCases',suffix:'fifteenSuffix',boundary:'fifteenBoundary',sources:'fifteenSources'})[tail]||'case15'+tail):
    p==='proof14'?document.getElementById('proof14'+tail):
    p==='fourteenth'?document.getElementById(({cases:'fourteenCases',suffix:'fourteenSuffix',boundary:'fourteenBoundary',sources:'fourteenSources'})[tail]||'case14'+tail):
    p==='proof13'?document.getElementById('proof13'+tail):
    p==='thirteenth'?document.getElementById(({cases:'thirteenCases',suffix:'thirteenSuffix',boundary:'thirteenBoundary',sources:'thirteenSources'})[tail]||'case13'+tail):
    p==='proof12'?document.getElementById('proof12'+tail):
    p==='twelfth'?document.getElementById(({cases:'twelveCases',suffix:'twelveSuffix',boundary:'twelveBoundary',sources:'twelveSources'})[tail]||'case12'+tail):
    p==='proof11'?document.getElementById('proof11'+tail):
    p==='eleventh'?document.getElementById(({cases:'elevenCases',suffix:'elevenSuffix',boundary:'elevenBoundary',sources:'elevenSources'})[tail]||'case11'+tail):
    p==='proof10'?document.getElementById('proof10'+tail):
    p==='tenth'?document.getElementById(({cases:'tenCases',suffix:'tenSuffix',boundary:'tenBoundary',sources:'tenSources'})[tail]||'case10'+tail):
    p==='proof9'?document.getElementById('proof9'+tail):
    p==='ninth'?document.getElementById(({cases:'nineCases',suffix:'nineSuffix',boundary:'nineBoundary',sources:'nineSources'})[tail]||'case9'+tail):
    p==='proof8'?document.getElementById('proof8'+tail):
    p==='eighth'?document.getElementById(({cases:'eightCases',te:'eightTe',family:'eightFamily',suffix:'eightSuffix'})[tail]||'case8'+tail):
    p==='proof7'?document.getElementById('proof7'+tail):p==='seventh'?document.getElementById(tail==='cases'?'sevenCases':'case7'+tail):null
  if(frame)frame.scrollIntoView({block:'center'})
  else if((p.startsWith('reading'))&&j>=1&&j<=18)document.getElementById('rl'+j)?.scrollIntoView()
  else if(focus)$('#tabs').scrollIntoView({block:'start'})
 }
 hist(l||(['frames6','frames7','proof7','seventh','frames8','proof8','eighth','frames9','proof9','ninth','frames10','proof10','tenth','frames11','proof11','eleventh','frames12','proof12','twelfth','frames13','proof13','thirteenth','frames14','proof14','fourteenth','frames15','proof15','fifteenth','frames16','proof16','sixteenth','frames17','proof17','seventeenth','frames18','proof18','eighteenth','frames19','proof19','nineteenth','frames20','proof20','twentieth','frames21','proof21','twentyfirst','frames22','proof22','twentysecond','frames23','proof23','twentythird','frames24','proof24','twentyfourth','frames25','proof25','twentyfifth','frames26','proof26','twentysixth','frames27','proof27','twentyseventh','frames28','proof28','twentyeighth','frames29','proof29','twentyninth','frames30','proof30','thirtieth','frames31','proof31','thirtyfirst','frames32','proof32','thirtysecond','frames33','proof33','thirtythird','frames34','proof34','thirtyfourth'].includes(p)?parts.join('.'):(p==='cases'||p.startsWith('reading'))&&parts.length>1?p+'.'+Number(parts[1]):p))
}
$('#fac').innerHTML=range('K17.06-11').map(l=>glyph(l)).join('')
document.addEventListener('click',e=>{
 const btn=e.target.closest('button[data-id]'),a=e.target.closest('a[href^="#"]')
 if(!btn&&!a)return
 e.preventDefault()
 const x=btn?btn.dataset.id:a.hash.slice(1)
 if(!btn){query='';orient=false}
 if(btn&&!btn.closest('.line,.col'))query=''
 const pos=$('.vert'),before=pos?[pos.scrollLeft,pos.scrollTop]:null
 history.pushState(null,'','#'+x);go(x,true)
 if(before&&btn&&$('.vert')){$('.vert').scrollLeft=before[0];$('.vert').scrollTop=before[1]}
})
window.onpopstate=()=>{query='';go(location.hash.slice(1),true)}
go(location.hash.slice(1),!!location.hash&&ids.has(location.hash.slice(1)))
