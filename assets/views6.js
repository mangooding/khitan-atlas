'use strict'

const open6=new Set(sixth.review6.filter(r=>r[1]!=='暂界').map(r=>r[0]))
const edges6=new Map()
for(const row of sixth.seams6){
 const key=row[0]+row[2]
 if(!edges6.has(key))edges6.set(key,[])
 edges6.get(key).push(row)
}

function seamOverlay6(k,source){
 const paths=edges6.get(k+source)||[]
 return '<svg class="seams6" viewBox="0 0 128 192" aria-hidden="true">'+paths.map(r=>{
  const points=r[12].split(',').map((d,i)=>(16+i)+','+(Number(r[4])+Number(d)))
  return '<polyline points="'+points.join(' ')+'"/>'
 }).join('')+'</svg>'
}
function compare6(r){
 const s=r[3].replace(/\bN?(\d{1,4})\b/g,(_,n)=>'<a href="atlas/index.html#N'+n+'">N'+n+'</a>')
 return '<p><b>'+r[1]+'　·　'+r[2]+'</b></p><p>'+r[4]+'</p><p class="hint">'+(s?'比形含排除项　'+s+'<br>':'')+'书证　'+r[5]+'</p>'
}
function head6(){
 const seg=(t,s)=>'<p class="cap4">'+t+'　'+anchors(s)+'</p>'+strip(s.split(' ').flatMap(range))
 const suspended=['K09.17','K09.18','K11.12','K16.16']
 const cards=rs=>'<div class="gallery cases6">'+rs.map(r=>'<div class="card">'+anchors(r[0])+'　'+r[0].split(' ').flatMap(range).filter(k=>ids.has(k)).map(k=>link(k,glyph(k))).join('')+compare6(r)+'</div>').join('')+'</div>'
 const held=sixth.cases6.filter(r=>suspended.includes(r[0])),other=sixth.cases6.filter(r=>!suspended.includes(r[0]))
 return '<h2>男后、事后与方位词后的同形字</h2><p>万彬　第六版　·　<a href="paper/xiao-xiaozhong.pdf">论文全文（42页）</a>　<a href="atlas/index.html">契丹大小字谱</a></p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames6','逐框检查分界')+link('proof6',sixth.witness6.length+' 条对勘')+'<a href="data/cases6.tsv">下载六校校记</a></div>'+
 '<p>第十二、十三行各有一处“男样＋此样”，下接相同的两形。对照第十五行的短式，先把末两形单列出来，看它们能否独立表示孩子。</p>'+
 seg('郑哥支','K12.28-31')+seg('何乃支','K13.24-27')+seg('第十五行短式','K15.28-30')+
 '<p>小字《耶律宗教墓志》第二十行，男、女并列，后面只写一次孩子。回到大字，《耶律準墓志》记诸事的一段也有此样。两种环境都允许试读复数，方位词后的一例仍须单查。</p>'+
 '<h3>起点与方位</h3>'+seg('山后接西','K05.20-26')+seg('寺样、列样后接北候选','K06.04-07')+
 '<p>先核寺样与列样能否连读，再核末字管到哪里。只在一处看见其中一形，不能把两形的合注拆给它。</p>'+
 '<h3>排行与称谓</h3>'+seg('妻称前的排行','K13.08-11 K07.01-04 K14.30-33')+
 '<p>小字《宋魏国妃墓志》所列六兄弟和《永清》所列六女，可逐次对读。第五的写法在两列中都另成一式。拿排行比较字尾时，须先对齐次序，再比较亲属称谓。</p>'+
 '<h3>四处悬置</h3><p>这里集中核对前版的四个悬字。连读稿另有八段共十一个空框、七段明记未译。比形可排除部分旧说，句位可约束分段，四处都还缺少能定读的书证。</p>'+cards(held)+
 (other.length?'<h3>各处校记</h3>'+cards(other):'')+
 '<h3>图框的界限</h3><p>四十一格中，四格暂定读图范围，三十七格仍存疑。可沿空隙绕过墨迹，也可能把一字的两笔分开。'+link('frames6.K13.07','看第十三行第七格')+'。</p>'
}
function more6(k){
 const r=sixth.review6.find(v=>v[0]===k),loc=sixth.reading6.find(v=>at(v[0],k))
 const cases=sixth.cases6.filter(v=>at(v[0],k)),proof=sixth.witness6.filter(v=>at(v[1],k))
 return '<div class="study"><h3>六校 · '+link('reading.'+(+k.slice(1,3)),loc?loc[0]:k)+'</h3>'+
 (loc?'<p>'+loc[2]+'</p><p class="hint">'+loc[3]+'</p>':'')+cases.map(compare6).join('')+
 (r?'<p><b>'+link('frames6.'+k,'图框 · '+r[1])+'</b>　'+r[2]+'</p>':'')+
 (proof.length?'<details><summary>六校对勘 · '+proof.length+' 条</summary>'+proof.map(evidence).join('')+'</details>':'')+'</div>'
}
function frame6(r){
 const k=r[0],source=['Y57','N25']
 const stats=source.map(s=>s+'　'+(edges6.get(k+s)||[]).map(v=>v[3]+' '+v[6]+' → '+v[7]).join('　')).join('<br>')
 return '<div class="bar"><b>'+link(k)+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(k,true)+'<p>'+r[2]+'</p><p class="hint">'+stats+'</p>'
}
function grid6(page){
 const f=page==='frames6',rows=f?sixth.review6:sixth.witness6
 const groups=f?['存疑',...new Set(rows.map(r=>r[1]))]:['大字','小字','木牍','排行','此样','寺','列','男','諸事','诸事'].filter(w=>rows.some(r=>r.join(' ').includes(w)))
 const intro=f?'<h2>四十一格复核</h2><p>暂界 4 格，存疑 37 格。红色短线标原界，青色虚线标四校试线。紫线沿中央 96 列试走，供比较笔画归属。图下列出各边跨墨列数，从直线到曲线。数值变小也可能是从一字中间穿过。</p>'+
 '<p class="hint">左为阎刊 Y57，右为提案图 N25。　<a href="data/review6.tsv">下载复核表</a>　<a href="data/seams6.tsv">下载逐列偏移与复测值</a></p>':
 '<h2>六校对勘</h2><p>点字位回看萧志，点原文核对引书。书证依印本页码，PDF 链接按文件页序定位。　<a href="data/witness6.tsv">下载对勘表</a>　<a href="data/sources6.tsv">六校书目</a>　'+link('src','来源与版本')+'</p>'
 return intro+'<div class="bar"><div><select id="basis" aria-label="限定范围">'+['全部',...groups].map(s=>'<option>'+s+'</option>').join('')+'</select><input id="filter" type="search" aria-label="搜索" placeholder="字位、编号或关键词">'+(f?'<label class="toggle6"><input type="checkbox" id="curves6" checked>显示试切曲线</label>':'')+'</div><b id="count" aria-live="polite"></b></div>'+
 '<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open6.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.join(' ').includes(w)).join(' ')
  return '<div class="card" '+(f?'id="frame'+r[0]+'" ':'')+'data-basis="'+basis+'">'+(f?frame6(r):'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function bindFrames6(){
 const results=$('#results'),toggle=$('#curves6')
 toggle.onchange=()=>results.classList.toggle('hide6',!toggle.checked)
 toggle.onchange()
 results.onclick=e=>{
  const btn=e.target.closest('.zoom6')
  if(!btn)return
  const card=btn.closest('.card'),expanded=card.classList.toggle('wide6')
  btn.setAttribute('aria-expanded',String(expanded))
  btn.textContent=expanded?'缩回原图':'放大对照'
  card.scrollIntoView({block:'nearest'})
 }
}
