'use strict'
const $=s=>document.querySelector(s), A=largeData, pageSize=40
const db=[], keys=new Map(), sets={all:'合查',N:'大字',B:'异形',K:'萧志',S:'小字'}
const dims={N:['proposal',40,56],B:['babel',40,37],K:['third',32,16],S:['small',24,20]}
const source={N:'N5319 · 提案字表',B:'魏安 · 私用字形',K:'萧孝忠墓志 · 字位',S:'Unicode · 小字相关码位'}
const labels={all:'分库计条，含重见、异体和标记。',N:'N 为提案序号，FC 为原表内码，均非正式大字编码。',B:'E 号仅指 BabelStone Khitan Large Glyphs 的字体内部映射。',S:'按原字检索，另列五个暂归女真小字的字符及两个标记。',K:'字形据阎刊拓影，保留重见。点击可回原行。'}
const map='國国馬马龍龙鳳凤雞鸡歲岁號号軍军禮礼寧宁壽寿習习節节時时統统於于諸诸兒儿後后東东劉刘穩稳詳详聖圣孫孙縣县轄辖萬万闕阙書书學学齊齐遼辽頭头賀贺衛卫閏闰錄录風风'
const norm=t=>[...String(t).normalize('NFKC').toLowerCase()].map(c=>map.includes(c)?map[map.indexOf(c)|1]:c).join('').replace(/[·\s-]/g,'')
function add(t,i,id,r,title,sound,meaning,meta=[],links=[]){
 const item={t,i,id,r,title,sound,meaning,links,no:db.length,hay:norm([id,title,sound,meaning,...meta,...links].join('|'))}
 db.push(item);keys.set(id,item)
}
const lw=new Map(), tied=new Map(), append=(m,k,v)=>m.set(k,[...(m.get(k)||[]),v])
for(const r of A.liuwang)for(const x of r[1].split(' '))append(lw,x,r)
for(const r of A.khitan)if(r[9])for(const x of [r[9],...r[10].split(' ').filter(Boolean)])append(tied,x,r[0])
for(const r of A.cases5)for(const x of r[3].split(' '))append(tied,'N'+x,r[0])
const phrase=id=>A.reading5.find(r=>id.slice(0,4)===r[0].slice(0,4)&&+id.slice(4)>=+r[0].slice(4,6)&&+id.slice(4)<=+r[0].slice(-2))
A.proposal.forEach((r,i)=>add('N',i,'N'+r[0],r,r[5]||r[4]||(r[3]?r[3]+' 画':r[1]),r[4],r[5],[r[1]],tied.get('N'+r[0])))
for(let i=0;i<1469;i++){
 const id=(0xe000+i).toString(16).toUpperCase(),rows=lw.get(id)||[],l=tied.get(id)||[]
 const s=rows.map(r=>r[2]).join('、'),m=rows.map(r=>r[4]||r[3]).join('、')
 add('B',i,id,rows,m||s||l[0]||'字形',s,m,[String.fromCodePoint(0xe000+i),...rows.map(r=>'LW'+r.join(' '))],l)
}
A.khitan.forEach((r,i)=>{
 const c=A.cases5.find(s=>s[0]===r[0]),p=phrase(r[0])
 add('K',i,r[0],r,r[2]||c?.[2]||p[1],'',r[2],[r[1],r[9],r[10],r[11],...p,...(c||[])],c?c[3].split(' ').map(x=>'N'+x):[r[9],...r[10].split(' ')].filter(Boolean))
})
smallData.forEach((r,i)=>{
 const ex=A.codes5.filter(t=>t[1].split(' ').includes(r[0]))
 const reading=r[5]||r[7].match(/WJ 转写 ([^。]+)/)?.[1]||''
 add('S',i,r[0],r,r[6]||reading||r[3],reading,r[6],[r[1],r[3],r[4],r[7],...ex.flatMap(t=>[t[0],t[2]])])
})
function image(z){
 const [name,n,m]=dims[z.t]
 return '<i class="g" role="img" aria-label="'+z.id+'" style="background-image:url(../assets/'+name+'.png);background-size:'+n*100+'% '+m*100+'%;background-position:'+(z.i%n)*100/(n-1)+'% '+Math.floor(z.i/n)*100/(m-1)+'%"></i>'
}
const rel=(ids,sel)=>[...new Set(ids)].filter(k=>keys.has(k)).map(id=>'<button class="rel '+(id===sel?'current':'')+'" data-to="'+id+'">'+image(keys.get(id))+id+'</button>').join('')
const para=(name,t)=>t?'<p><b>'+name+'</b>'+t+'</p>':''
const ext=(u,t)=>'<a href="'+u+'" target="_blank" rel="noopener">'+t+' ↗</a>'
const dialog=$('#entry'),input=$('#q'), limit=$('#limit'), stroke=$('#stroke')
let active='all',page=1,visible=db,focusItem=null,pattern=null,origin='',scores=null
function content(z){
 const {t,id,r,links}=z
 let h='<div class="titleRow">'+image(z)+'<div><small>'+source[t]+'</small><h2 id="entryTitle">'+id+'</h2><button data-copy="'+(t==='S'?r[1]:id)+'">'+(t==='S'?'复制原字':'复制编号')+'</button> <button data-copy="'+location.href.split('#')[0]+'#'+id+'">复制链接</button></div></div>'
 if(t==='N'){
  h+=para('字表','第 '+r[0]+' 条　'+r[1]+'　'+(r[3]?r[3]+' 画':'未列笔画'))+para('提案拟音',r[4])+para('释义摘记',r[5])
  if(!r[4]&&!r[5])h+='<p>本条提案未列拟音和释义。</p>'
  h+='<p>'+ext('https://www.unicode.org/wg2/docs/n5319-KhitanLargeScriptEncoding.pdf#page='+r[2],'核看 N5319 第 '+r[2]+' 页原表和拓样')+'</p><p class="muted">'+labels.N+'</p>'
 }else if(t==='B'){
  h+=para('魏安字库',ext('https://www.babelstone.co.uk/Fonts/KhitanLarge.html','BabelStone Khitan Large Glyphs'))+'<p>'+labels.B+'</p>'
  for(const [no,group,snd,eg,word]of r)h+='<h3>刘凤翥、王云龙 2004　附表一第 '+no+' 条</h3>'+para('同条拟音',snd)+para('例字',eg)+para('释词摘记',word)+rel(group.split(' '),id)
  h+=r.length?'<p class="muted">按原条合列，同条的多音或词组不能逐个分配。'+ext('https://www.babelstone.co.uk/Khitan/LiuWang2004.html','核对魏安转录')+'</p>':'<p>未关联到刘、王拟音表中的字形。</p>'
 }else if(t==='K'){
  const p=phrase(id),c=A.cases5.find(v=>v[0]===id)
  h+=para('原位',ext('../#'+id,'回到第 '+Number(id.slice(1,3))+' 行第 '+Number(id.slice(-2))+' 位'))+para('刘本旁注',r[2]||'未注')+para('连读位置',p[0]+'　'+p[1])+para('整段试读',p[2])+'<p class="muted">段义不逐字分配。依据见 '+p[3]+'。</p>'
  if(c)h+=para(c[2],c[4])
  h+='<h3>上下文</h3>'+rel(A.khitan.slice(Math.max(0,z.i-3),z.i+4).map(x=>x[0]),id)
  const group=A.khitan.filter(x=>x[1]===r[1]).map(x=>x[0])
  if(group.length>1)h+='<h3>同组比形　'+r[1]+'</h3>'+rel(group,id)
 }else{
  h+=para('类别',r[3]+'　Unicode '+r[2])+para('对照编号',r[4])+para('拟音',r[5])+para('释义',r[6])+para('说明',r[7].split('词例')[0])
  for(const row of A.codes5.filter(t=>t[1].split(' ').includes(id)))h+='<h3>'+row[0]+'　'+row[6]+'</h3>'+rel(row[1].split(' '),id)
  const attested=r[7].split('词例').slice(1)
  if(attested.length)h+='<h3>词例 · 按原字序横列</h3>'+attested.map(t=>{
   const ks=t.match(/^(?:\s*18[B-C][0-9A-F]{2})+/)?.[0]||''
   return '<div class="attested">'+ks.trim().split(/\s+/).map(k=>keys.has('U+'+k)?'<button title="U+'+k+'" data-to="U+'+k+'">'+image(keys.get('U+'+k))+'</button>':'').join('')+'<p>'+t.slice(ks.length)+'</p></div>'
  }).join('')
  h+=para('字形',r[9])+'<p>'+ext(r[8],'查看原表')+ext('https://www.unicode.org/Public/18.0.0/charts/PDF/U18B00.pdf','小字码表')+'</p>'
  if(r[7].includes('词例'))h+='<p>'+ext('https://real.mtak.hu/56023/1/062.2017.70.2.5.pdf','吴等 2017')+ext('https://www.degruyterbrill.com/document/isbn/9789004212824/html','Wu & Janhunen 2010')+'</p>'
  if(['U+18B0E','U+18C34'].includes(id))h+=para('异说','Kane 第125页另从“上”与复数尾解释合形。参看'+ext('../#proof5','第五版 G17'))+rel(['K06.07','K12.29','K13.25'])
 }
 if(links.length)h+='<h3>萧志与字表互参 · 含异读及排除例</h3>'+rel(links)
 h+='<h3>形近检索</h3><p class="muted">按轮廓排序，不判定同字、异体或同音。</p><button id="like">查各库近形</button>'
 return h
}
function selectItem(id){
 const item=keys.get(id);if(!item)return
 focusItem=item
 $('#card').innerHTML=content(item)
 const i=visible.indexOf(item)
 $('#prev').disabled=i<=0;$('#next').disabled=i<0||i>=visible.length-1
 if(!dialog.open)dialog.showModal()
 dialog.scrollTop=0
}
function open(id){
 if(!dialog.open)history.pushState({card:1},'','#'+id)
 else history.replaceState(history.state,'','#'+id)
 selectItem(id)
}
function dismiss(){
 if(history.state?.card)history.back()
 else{dialog.close();history.replaceState(null,'',location.pathname+location.search)}
}
function hash(){
 const id=decodeURIComponent(location.hash.slice(1)).toUpperCase()
 if(keys.has(id))selectItem(id)
 else if(dialog.open)dialog.close()
}
window.onhashchange=hash
dialog.oncancel=e=>{e.preventDefault();dismiss()}
$('#close').onclick=dismiss
$('#prev').onclick=()=>open(visible[visible.indexOf(focusItem)-1].id)
$('#next').onclick=()=>open(visible[visible.indexOf(focusItem)+1].id)
document.addEventListener('click',async e=>{
 const b=e.target.closest('button');if(!b)return
 if(b.dataset.to)open(b.dataset.to)
 if(b.dataset.copy){
  try{await navigator.clipboard.writeText(b.dataset.copy);b.textContent='已复制'}catch{prompt('复制以下内容',b.dataset.copy)}
 }
 if(b.id==='like'){
  pattern=shape(focusItem);origin=focusItem.id
  dialog.close();history.replaceState(null,'',location.pathname+location.search)
  input.value='';limit.value='';scores=null;choose('all');$('#sets').scrollIntoView()
 }
})
// Symmetric mean distance from each ink cell to the closest ink in the other mask.
const bitmap=atob(A.bits)
function descriptor(indices){
 const d=new Uint8Array(576).fill(80)
 for(const i of indices)d[i]=0
 for(let i=0;i<576;i++){
  const x=i%24
  if(x)d[i]=Math.min(d[i],d[i-1]+3)
  if(i>=24)d[i]=Math.min(d[i],d[i-24]+3,x?d[i-25]+4:80,x<23?d[i-23]+4:80)
 }
 for(let i=575;i>=0;i--){
  const x=i%24
  if(x<23)d[i]=Math.min(d[i],d[i+1]+3)
  if(i<552)d[i]=Math.min(d[i],d[i+24]+3,x?d[i+23]+4:80,x<23?d[i+25]+4:80)
 }
 return {d,indices}
}
function shape(z){
 if(!z.mask){
  const ix=[]
  for(let j=0;j<576;j++)if(bitmap.charCodeAt(72*z.no+(j>>3))&(128>>(j%8)))ix.push(j)
  z.mask=descriptor(ix)
 }
 return z.mask
}
function distance(a,b){
 let n=0,m=0
 for(const i of a.indices)n+=b.d[i]
 for(const i of b.indices)m+=a.d[i]
 return n/a.indices.length+m/b.indices.length
}
function choose(t){
 active=t
 $('#sets').innerHTML=Object.keys(sets).map(k=>'<button aria-pressed="'+(t===k)+'" class="'+(t===k?'active':'')+'" data-set="'+k+'">'+sets[k]+'<em>'+(k==='all'?db.length:db.filter(z=>z.t===k).length)+'</em></button>').join('')
 stroke.hidden=!['N','S'].includes(t)
 const ss=t==='S'
 const vals=[...new Set(db.filter(z=>z.t===t).map(z=>ss?z.r[4].match(/部(\d+)/)?.[1]:t==='N'?z.r[3]:null).filter(Boolean))].sort((a,b)=>a-b)
 stroke.innerHTML='<option value="">'+(ss?'全部部次':'全部笔画')+'</option>'+vals.map(n=>'<option value="'+n+'">'+(ss?'部 '+n:n+' 画')+'</option>').join('')
 render()
}
function render(){
 const raw=input.value.trim(),q=norm(raw),words=raw.split(/\s+/).filter(Boolean).map(norm)
 let list=db.filter(z=>(active==='all'||z.t===active)&&(!limit.value||(limit.value==='study'?z.links.length||z.t==='K':z[limit.value])))
 if(stroke.value)list=list.filter(z=>(z.t==='N'?z.r[3]:z.r[4].match(/部(\d+)/)?.[1])===stroke.value)
 const chars=[...raw].filter(x=>!/[\s\u200d]/u.test(x)).map(x=>keys.get('U+'+x.codePointAt(0).toString(16).toUpperCase()))
 if(raw&&chars.length&&chars.every(Boolean))list=chars.filter(z=>list.includes(z))
 else if(q){
  const match=keys.get(q.toUpperCase())||keys.get('U+'+q.toUpperCase())||(/^\d+$/.test(q)&&keys.get('N'+Number(q)))
  if(match)list=list.filter(z=>z===match)
  else if(/^(fc[0-9a-f]{3}|lw\d+)$/.test(q))list=list.filter(z=>z.t==='N'?norm(z.r[1])===q:z.t==='B'&&z.r.some(r=>'lw'+r[0]===q))
  else list=list.filter(z=>words.every(w=>z.hay.includes(w)))
 }
 if(pattern){
  if(!scores)scores=db.map(z=>distance(pattern,shape(z)))
  list=list.filter(z=>z.id!==origin).sort((a,b)=>scores[a.no]-scores[b.no]).slice(0,80)
 }
 visible=list;page=1;paint()
}
function paint(){
 const n=Math.ceil(visible.length/pageSize)
 $('#count').textContent=(pattern?origin+' · 近形前 ':'找到 ')+visible.length+' 条'
 $('#note').textContent=pattern?'仅供比形，未作音义认定。清除条件可退出近形检索。':labels[active]
 $('#grid').innerHTML=visible.slice((page-1)*pageSize,page*pageSize).map(z=>'<button class="tile" data-to="'+z.id+'">'+image(z)+'<b>'+z.id+'</b><span>'+z.title+'</span></button>').join('')||'<p style="grid-column:1/-1">当前条件下没有结果。可清除筛选、换用别号或手写找形。</p>'
 const jump=(m,s)=>'<button data-page="'+m+'" '+(m===page?'disabled':'')+'>'+s+'</button>'
 $('#pages').innerHTML=n<=1?'':jump(1,'首页')+jump(Math.max(1,page-1),'上页')+'<select aria-label="页次" id="page">'+Array.from({length:n},(_,i)=>'<option '+(i===page-1?'selected':'')+' value="'+(i+1)+'">'+(i+1)+' / '+n+'</option>').join('')+'</select>'+jump(Math.min(n,page+1),'下页')+jump(n,'末页')
 if($('#page'))$('#page').onchange=e=>move(+e.target.value)
}
function move(n){page=n;paint();$('.status').scrollIntoView()}
$('#pages').onclick=e=>{if(e.target.dataset.page)move(+e.target.dataset.page)}
$('#sets').onclick=e=>{const k=e.target.closest('button')?.dataset.set;if(k)choose(k)}
function search(){pattern=null;render()}
input.oninput=search;limit.onchange=stroke.onchange=render
$('#lookup').onsubmit=e=>{e.preventDefault();search()}
$('#reset').onclick=()=>{pattern=null;input.value='';limit.value='';choose('all')}
$('#examples').innerHTML='试查 '+['百','诸男','ci.ur.én','K07.29','N231','E03C','U+18C34'].map(t=>'<button>'+t+'</button>').join('')
$('#examples').onclick=e=>{if(e.target.matches('button')){pattern=null;input.value=e.target.textContent;limit.value='';choose('all')}}
$('#mark').innerHTML=['N1386','N1415','U+18C90','U+18C34'].map(id=>image(keys.get(id))).join('')
const c=$('#draw'),cx=c.getContext('2d',{willReadFrequently:true}),lines=[]
let pen=null
function repaint(){
 cx.clearRect(0,0,288,288)
 cx.lineWidth=13;cx.lineCap='round';cx.lineJoin='round'
 for(const line of lines){cx.beginPath();cx.moveTo(...line[0]);for(const pt of line)cx.lineTo(...pt);cx.stroke()}
 $('#inkNote').textContent=''
}
function writePt(e){
 const rect=c.getBoundingClientRect()
 lines.at(-1).push([(e.clientX-rect.left)*288/rect.width,(e.clientY-rect.top)*288/rect.height])
 repaint()
}
c.onpointerdown=e=>{if(pen!==null)return;pen=e.pointerId;c.setPointerCapture(pen);lines.push([]);writePt(e)}
c.onpointermove=e=>{if(e.pointerId===pen)writePt(e)}
c.onpointerup=c.onpointercancel=e=>{if(e.pointerId===pen)pen=null}
$('#sketch').onclick=e=>{$('#pad').hidden=!$('#pad').hidden;e.target.setAttribute('aria-expanded',String(!$('#pad').hidden))}
$('#undo').onclick=()=>{lines.pop();repaint()}
$('#erase').onclick=()=>{lines.length=0;repaint();pattern=null;render()}
$('#match').onclick=()=>{
 const data=cx.getImageData(0,0,288,288).data
 let l=288,t=288,r=-1,b=-1
 for(let i=0;i<288*288;i++)if(data[4*i+3]>110){const x=i%288,y=Math.floor(i/288);l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y)}
 if(r<0){$('#inkNote').textContent='请先在格中写一个字。';return}
 const counts=new Float32Array(576),w=r+1-l,h=b+1-t,s=22/Math.max(w,h)
 for(let y=t;y<=b;y++)for(let x=l;x<=r;x++)if(data[4*(288*y+x)+3]>100)counts[Math.floor((y-t+.5-h/2)*s+12)*24+Math.floor((x-l+.5-w/2)*s+12)]++
 const threshold=Math.min(.25/(s*s),.55*Math.max(...counts))
 pattern=descriptor(Array.from(counts.keys()).filter(i=>counts[i]>threshold))
 origin='手写';scores=null;input.value='';render();$('#inkNote').textContent='已比形。点选下方字形查看出处。'
}
choose('all');hash()
