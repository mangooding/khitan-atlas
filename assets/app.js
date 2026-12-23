'use strict'
const D=edition, $=q=>document.querySelector(q), ids=new Map()
const pad=n=>String(n).padStart(2,'0')
const all=[...D.khitan,...D.cover_cells]
all.forEach((r,i)=>ids.set(r[0],i))
const tabs={K:'志石 · 契丹大字',H:'志盖 · 汉文',cases:'对勘',diff:'版本与勘误',dates:'纪年',runs:'重文',src:'资料'}
const tag=l=>l.substring(0,3), seq=l=>+l.slice(4), lookup=l=>all[ids.get(l)]
const hist=l=>history.replaceState(null,'','#'+l)
function range(s){
 const [l,end]=s.split('-')
 return Array.from({length:(end?+end:seq(l))-seq(l)+1},(_,k)=>tag(l)+'.'+pad(seq(l)+k))
}
function glyph(l){
 const n=ids.get(l)
 return '<span role="img" aria-label="'+l+' 拓影取形" class="glyph" style="background-position:'+((n%32)*100/31)+'% '+(Math.floor(n/32)*100/22)+'%"></span>'
}
function cell(l,selected,short=false){
 const r=lookup(l),h=l[0]==='H',g=h?r[3]:r[2],need=h?r[5]!=='A':r[4]==='复核'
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
 const r=lookup(l),h=l[0]==='H',sn=tag(l),xy=r.slice(h?6:5,h?10:9)
 const cp=h?D.cover_notes.find(v=>v[0]===l):null
 const v=h?D.cover.find(x=>x[0]===sn):D.a06.find(x=>x[0]===sn)
 const same=(h?D.cover_cells:D.khitan).filter(a=>a[0]!==l&&(h?a[3]===r[3]:a[1]===r[1])).map(a=>a[0])
 const label=h?'隶定　'+r[3]+'　·　'+r[5]:'刘本旁注　'+(r[2]||'未注')
 const notes=h?(cp?'<p>'+cp[7]+'</p><p class="hint">阎文摘引　'+(cp[2]||'未及')+'<br>爱氏 2006　'+cp[3]+'　吉本 2013　'+cp[4]+'</p>':'<p>'+v[5]+'</p>'):
 '<p>'+(r[3]||'')+'</p><p class="hint">'+r[1]+' · 图框'+r[4]+(r[9]?'<br>比较形 '+r[9]+'　'+r[12]+'　'+r[11]+'<br>'+r[13]:'')+'</p><p class="hint">'+v[10]+'</p>'
 const remarks=D.claims.filter(a=>byLoc(l,a)).map(a=>'<p class="mini"><b>'+a[4]+'</b>　'+a[7]+'<br><span class="hint">'+a[5]+'</span></p>').join('')
 const cs=D.cases.map((c,i)=>c[2].split(' ').flatMap(range).includes(l)?link('cases.'+i,c[0]):'').filter(Boolean).join('　')
 return '<div class="label">'+l+'　'+(h?'汉文志盖':'契丹大字志石')+'</div><div class="hero">'+glyph(l)+'</div><h3>'+label+'</h3>'+notes+
 (same.length?'<b class="mini">'+(h?'同字再见':'同组候选')+'</b>'+jumps(same):'')+remarks+(cs?'<p class="mini">'+cs+'</p>':'')+
 '<hr class="sep"><div class="mono">图框　'+xy.join(' · ')+'</div><div class="mini">'+source('Y57',9,'原刊图版')+'　'+(h?source('Y13',40,'吉本录文'):source('L98',+sn.slice(1)>=15?14:13,'刘本摹文'))+'</div>'
}
const map='郑鄭药藥军軍宁寧师師辽遼国國时時静靜萧蕭亲親龙龍马馬孙孫内內妇婦于於岁歲兴興节節属屬庆慶'
function normal(s){return [...s.toUpperCase()].map(c=>map.indexOf(c)>=0&&map.indexOf(c)%2===0?map[map.indexOf(c)+1]:c).join('')}
function book(l){
 const h=l[0]==='H',q=normal(query),rows=h?D.cover_cells:D.khitan,ls=[...new Set(rows.map(a=>tag(a[0])))]
 let html='<div class="bar"><div><select id="chooser" aria-label="选择行">'+ls.map(x=>'<option '+(x===tag(l)?'selected':'')+'>'+x+'</option>').join('')+'</select><button id="flip">'+(orient?'横向逐行':'直排全碑')+'</button><button id="reset">全部'+rows.length+'位</button></div><form><input id="q" placeholder="字位、旁注、姓名或比形组" aria-label="检索"><button>检索</button></form></div>'
 const hint=h?'据阎刊图版壹 · 1。逐字宽式隶定，点号标 B、C 级。行尾接读，保留刻本用字。':'据阎刊图版壹 · 2 分格，依刘本编号。201 位有旁注，余 300 位在该本无注。字序右侧红点标需复核的图框。'
 html+='<p class="hint">'+hint+'　点击任一字形可看位置、释注与异说。</p>'
 let rr=rows, blocks=''
 if(q){
  const hit=new Set(),cats=h?D.cover:D.claims
  if(h){
   const text=normal(rows.map(r=>r[3]).join(''))
   for(let j=text.indexOf(q);j!==-1;j=text.indexOf(q,j+1))for(let k=0;k<q.length;k++)hit.add(rows[j+k][0])
  }else if(q.length>1)for(const a of cats) if(normal(a[4]).includes(q))for(const r of rows)if(byLoc(r[0],a))hit.add(r[0])
  rr=rows.filter(r=>normal(h?[r[0],r[3],r[4]].join(' '):[r[0],r[1],r[2],r[9]].join(' ')).includes(q)||hit.has(r[0]))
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
 return '<h2>重复出现的字串</h2><p>由人工比形组检出 25 对行内连续重文。图形复查把每个候选串与同长字串逐一比较。双向都居首的有 6 对。分数仅衡量黑白图形，不能直接决定读音、字义或亲属关系。</p><div class="gallery">'+D.runs.map(([n,a,b,c,d],i)=>{
 const u=D.visual[2*i],v=D.visual[2*i+1]
 return '<div class="card"><span class="pill">'+n+' 位</span>'+(u[4]==1&&v[4]==1?'双向首位':'候选')+pair(a+'-'+b.slice(4))+pair(c+'-'+d.slice(4))+'<p class="hint">相似度 '+u[3]+'　正向 '+u[4]+'/'+u[5]+'　反向 '+v[4]+'/'+v[5]+'</p></div>'
 }).join('')+'</div>'
}
function src(){
 return '<h2>拓影与文献</h2><p>原刊图版与研究用扫描件按来源链接，不整本转载。代号后的页码为印本页或影印编页。点击书名进入所据文件。</p>'+
 D.sources.map(r=>'<div class="src"><strong>'+r[0]+'</strong><div>'+r[1]+'　'+r[2]+'　'+ext(r[8],r[3])+'<p class="hint">'+r[4]+'　·　'+r[5]+'　·　PDF '+r[6]+'</p>'+r[7]+'</div></div>').join('')+
 '<p><a href="data/sources.tsv">来源与文件校验值</a>　<a href="data/khitan.tsv">契丹文位置表</a>　<a href="data/cover_cells.tsv">汉文位置表</a></p><h2>官名、亲属与地名</h2>'+claims('A')+'<hr class="sep"><h2>异说</h2>'+claims('C')
}
function go(x,focus=false){
 const l=ids.has(x)?x:null
 const parts=x.split('.')
 let p=l?l[0]:Object.hasOwn(tabs,parts[0])?parts[0]:'K'
 if(p!==side){query='';orient=false}
 side=p
 $('#tabs').innerHTML=Object.entries(tabs).map(([k,v])=>'<a href="#'+k+'" class="'+(p===k?'active':'')+'">'+v+'</a>').join('')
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
  $('#screen').innerHTML=p==='cases'?studies(Number.isInteger(j)&&D.cases[j]?j:null):({diff:diffs,dates,runs,src})[p]()
  if(focus)$('#tabs').scrollIntoView({block:'start'})
 }
 hist(l||((p==='cases'&&parts.length>1)?'cases.'+Number(parts[1]):p))
}
$('#fac').innerHTML=range('K17.06-11').map(glyph).join('')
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
