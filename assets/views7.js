'use strict'

const open7=new Set(seventh.review7.filter(r=>r[1]!=='暂界').map(r=>r[0]))
const issue7='K07.12 K07.13 K07.14'.split(' ')
const ref7=id=>link('proof7.'+id,id)
const sixView7=html=>html.replaceAll('href="#reading','href="#reading6').replace('论文全文（42页）','论文全文')
const note7='萧志此处可试断为“号｜己样｜之样”，合读“以诸号”。中间一字与两邻相粘，仍需连看。'
const forms7={
  339:['18C64',356],235:['18C23',291],244:['18C37',311],341:['18C66',358],
  205:['18C0D',269],262:['18C46',326],254:['18C34',308]
}
function small7(seq){
 return '<div class="shapes7">'+seq.split(' ').map(n=>{
  const [code,i]=forms7[n]
  return '<a href="atlas/index.html#U+'+code+'" title="小字旧号 '+n+' · U+'+code+'"><i style="background-position:'+i%24*100/23+'% '+Math.floor(i/24)*100/19+'%"></i>'+n+'</a>'
 }).join('')+'</div>'
}
function rows7(rows){
 return '<div class="matrix7">'+rows.map(([word,form,pos,seq,sound,source])=>
  '<div><div><b>'+word+'</b>　'+form+'<small>'+pos+'</small></div>'+small7(seq)+'<div><b>'+sound+'</b><small>'+source+'</small></div></div>'
 ).join('')+'</div>'
}
function record7(r){
 return '<p><b>'+r[1]+'　·　'+r[2]+'</b></p>'+(r[3]?'<p class="hint">'+r[3]+'</p>':'')+'<p>'+r[4]+'</p><p class="hint">书证　'+r[5]+'</p>'
}
function card7(r){
 const positions=r[0].split(' ').flatMap(range)
 const ids=seventh.witness7.filter(w=>positions.some(k=>at(w[1],k))).map(w=>ref7(w[0]))
 return '<div class="card" id="case7'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+link('reading.'+Number(positions[0].slice(1,3)),'本行连读')+(ids.length?'　同位对勘　'+ids.join('　'):'')+'</p></div>'
}
function head7(){
 const rows=seventh.cases7
 const per=label=>rows.filter(r=>r[1]===label).length
 return '<h2>“以诸号”与“诸事”的分字</h2><p>万彬　第七版　·　<a href="paper/xiao-xiaozhong.pdf#page=43">论文第43页起</a>　<a href="atlas/index.html">契丹大小字谱</a></p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames7','复核 '+seventh.review7.length+' 格')+link('proof7',seventh.witness7.length+' 条对勘')+link('seventh.cases',rows.length+' 项专题校记')+'</div>'+
 '<h3>一处“号”，三种接法</h3><p>第七行第十二位，刘氏注“号”。随后的两字像己、之。《耶律昌允墓志》里同样的三形连写两次。《耶律準墓志》还留下了较短的写法，可以逐个比较后两字。</p>'+
 '<div class="focus7"><b>萧志第七行</b>　'+anchors('K07.12-14')+strip(range('K07.11-15'))+'<p>'+note7+' '+link('frames7.K07.13','查看原界与试线')+'</p></div>'+
 rows7([
  ['号','午样','準 12.08','339 235','i.ri','敌鲁 14.02 等 · 13 例'],
  ['诸号','午样、己样','準 12.38–39','339 235 244','i.ri.s','详稳 36.04 · 1 例'],
  ['以诸号','午样、己样、之样','準 31.11–13','339 235 244 341','i.ri.s.er','详稳 12.03 等 · 3 例'],
  ['号於','午样、寺样','準 18.03–04、21.33–34','339 235 205','i.ri.de','详稳 28.04 等 · 5 例']
 ])+
 '<p class="hint">每行先列大字排本形称，再列小字。字图下为旧号，点图可查各字。例数只计吴英喆与 Janhunen 两志词块索引第361页。横列展示原字次序，未复原上下叠置。见 '+['A09','A10','A11','A12'].map(ref7).join('、')+'。</p>'+
 '<h3>事后多出的两形</h3><p>準志十九行的“诸事”下接此样，三十行此样后面又接之样。拿小字带两重尾的写法来校，前三位可试按 <i>ui-s-d</i> 分析，末位另与 <i>er</i> 对读。</p>'+
 rows7([
  ['诸事','免样、己样、此样','準 19.20–22','262 244 254','ui-s-d','比较式 · S72 第518页'],
  ['诸事带格尾','前三形加之样','準 30.23–26','262 244 254 341','ui-s-d-er','比较式 · S72 第542页']
 ])+
 '<p>这里的己样在準志排本用 E699，前表的己样用 E69C。把两形都与小字 244 联系起来，前者靠人名和词序，后者另有直接的对应表。还不能把所有此样一律释成复数。见 '+['A03','A04','A06','A07'].map(ref7).join('、')+'。</p>'+
 '<h3>蒲速里应移到哪里</h3><p>第十四行两见药师奴。旧校将中间三形配作蒲速里，今撤回。吴英喆等所引四形与第二次药师奴后、妻名接子样处相合。吉本谱图作蒲速斡。两读同出一碑，末形暂随姓名保留。</p>'+
 '<div class="focus7"><b>旧配撤回</b>　'+anchors('K14.14-16')+strip(range('K14.12-16'))+'<b>改拟子与名字四形</b>　'+anchors('K14.25-29')+strip(range('K14.25-29'))+ref7('B08')+'　'+ref7('B09')+'　'+link('reading.14','读第十四行')+'</div>'+
 '<h3>纪日的详写与省写</h3><p>同是五年十二月廿五日，十一行撤去三对干支，余八形与十七行相同。九、十六行也都写三年廿六日，月份却不合。'+ref7('C09')+'　<a href="data/dates7.tsv">逐项核日</a></p>'+
 '<div class="focus7"><b>十一行 · 隔去干支</b>'+strip("K11.19 K11.22 K11.23 K11.24 K11.27 K11.28 K11.29 K11.32".split(" "))+'<b>十七行 · 八形相接</b>'+strip(range('K17.08-15'))+'</div>'+
 '<h3 id="sevenCases">上版留下的 '+rows.length+' 项问题</h3><p>原悬置 '+per('原悬置')+' 位，旧空框 '+per('旧空框')+' 个，未译段 '+per('未译段')+' 处。按第六版归类，点原字可查历次判读。　<a href="data/cases7.tsv">下载专题校记</a></p>'+
 filter7(['原悬置','旧空框','未译段'],false)+
 '<div id="results" class="gallery cases6">'+rows.map(card7).join('')+'</div>'
}
function more7(k){
 const f=seventh.review7.find(r=>r[0]===k),seg=seventh.reading7.find(r=>at(r[0],k))
 const cases=seventh.cases7.filter(r=>at(r[0],k)),refs=seventh.witness7.filter(r=>at(r[1],k))
 return '<div class="study"><h3>七校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (issue7.includes(k)?'<p>'+note7+' '+link('seventh','查四组换尾')+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames7.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (refs.length?'<details><summary>七校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
function filter7(groups,frames){
 return '<div class="bar"><div><select id="basis" aria-label="限定范围">'+['全部',...groups].map(t=>'<option>'+t+'</option>').join('')+'</select>'+
 '<input id="filter" type="search" aria-label="搜索" placeholder="字位、编号或关键词">'+(frames?'<label class="toggle6"><input type="checkbox" id="curves6" checked>显示六校试线</label>':'')+'</div><b id="count" aria-live="polite"></b></div>'
}
function mark7(k,s,m){
 const bb=seventh.zones7.filter(r=>r[0]===k&&r[1]===(s?'N25':'Y57'))
 return seventh.limits7.filter(r=>r[0]===k).map(row=>{
   const top=Number(m[1+s*2]),h=m[2+s*2]-top
   const y=top+(row[2+s]-bb[0][3])*h/(bb[1][3]-bb[0][3])
   return '<i class="edge7" style="border:0;border-top:2px dashed #2673dd;background:none;top:'+y/1.92+'%;z-index:5"></i>'
 }).join('')
}
function chart7(k){
 const z=seventh.zones7.filter(r=>r[0]===k)
 const badges=z.map(r=>{
   const x=seventh.limits7.find(t=>t[0]===k&&t[1]===r[2])
   const use=x?x[r[1]==='Y57'?2:3]:'未取'
   const free=r[13]==='—'?'无':r[13].split(' ').length+'条'
   return '<p class="hint">'+(r[1]==='Y57'?'阎刊':'提案')+' '+r[2]+'　旧 '+r[3]+' · 空线 '+free+' · '+use+'</p>'
 }).join('')
 return '<details><summary>七校原图坐标与横隙</summary>'+badges+'<p class="hint">按各自图高计。空线只看框宽中间约76%。<a href="data/zones7.tsv">逐行数据</a></p></details>'
}
function frame7(r){
 const [k,verdict,comparison,comment]=r
 return '<div class="bar"><b>'+link(k)+'　'+verdict+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(k,true,true)+chart7(k)+'<p>'+comparison+'</p><p>'+comment+'</p><p class="hint">'+link('frames6.'+k,'六校试切记录')+'　'+link('reading.'+Number(k.slice(1,3)),'本行连读')+'</p>'
}
function grid7(page){
 const f=page==='frames7',rows=f?seventh.review7:seventh.witness7
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['大字','小字','木牍','此样','寺样','诸号','诸事','日','排行','音'].filter(w=>rows.some(r=>r.join(' ').includes(w)))
 const intro=f?'<h2>七校图框 · '+rows.length+' 格</h2><p>六校留下的 '+rows.length+' 格中，暂界 '+(rows.length-open7.size)+' 格，仍存疑 '+open7.size+' 格。逐格比较刘氏摹本和愛新覚羅排本，沿用阎刊、提案图两幅条图。红为旧边，青色虚线为四校试界，紫为六校试线，蓝色虚线是本次采用的边。暂定外界不等于字内每一笔都已辨清。</p><p><a href="data/review7.tsv">下载七校复核表</a>　'+link('frames6','对照六校')+'</p>':
 '<h2>七校对勘</h2><p>字位通向萧志原行。书证按印页定位，原文链接按 PDF 页序定位。　<a href="data/witness7.tsv">下载对勘表</a>　<a href="data/sources7.tsv">七校书目</a>　'+link('src','来源与版本')+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open7.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof7')+r[0]+'" data-basis="'+basis+'">'+(f?frame7(r):'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
