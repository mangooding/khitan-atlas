'use strict'
const open32=new Set(thirtysecond.review32.map(r=>r[0]))
const prev32=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading31')
const ref32=id=>link('proof32.'+id,id)
const to32=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method32='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/thirtysecond.md">证据与复算</a>'
const gap32=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function row32(i,visible){
 const r=thirtysecond.roles32[i]
 return '<b>'+r[1]+'</b><p>'+r[2]+'</p>'+
 (visible?['发令','施事或主体','受事或所指','地点','读法的限度'].map((label,j)=>'<p><b>'+label+'</b>　'+r[3+j]+'</p>').join(''):'<p>试问谁发令，谁经办，动作又落在谁身上。勾选上方复核。</p>')+
 '<p class="hint">'+r[8].split(' ').map(ref32).join('　')+'　<a href="data/roles32.tsv">全部句例</a></p>'
}
function redraw32(){
 document.getElementById('panel32').innerHTML=row32(+document.getElementById('pick32').value,document.getElementById('show32').checked)
}
document.addEventListener('change',e=>{if(['pick32','show32'].includes(e.target.id))redraw32()})
function head32(){
 const rows=thirtysecond.cases32,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref32(id)+'</p></div>'
 return '<h2>“二人之”后面接什么</h2><p>万彬　第三十二版　·　<a href="paper/xiao-xiaozhong.pdf#page=303">论文第303–313页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method32+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('thirtysecond.suffix','19 组句例')+link('thirtysecond.sources','四的三种断法')+link('thirtysecond.boundary','六段再读')+link('thirtysecond.cases','21 项校记')+link('proof32','29 条对勘')+link('frames32','28 格图框')+'</div>'+
 '<p>《永清公主墓志》以二人之领孩子，也领墓。迪烈志里，这个领属形还可以先接排行。下列三处从同样两块起读，依次见次子、长子、孩子二人。　'+ref32('E01')+'　'+ref32('E02')+'　<a href="data/kin32.tsv">亲称原列</a></p>'+
 '<div class="gallery cases6">'+ex('迪烈七末接八首','247 134-140 162-236-341 311-168','第二在上一行，子在下一行。八行另两例不跨行。','E01')+
 ex('迪烈十行','247 134-140 133-186 311-168','以长换第二。若据前两块补次子，这里就会补错。','E02')+
 ex('迪烈十一末接十二首','247 134-140 311-151-290 135','末一块才是所生孩子的数目。','E02')+'</div><p><b>详稳之后是否一定接嫁</b>　迪烈三十、三十一行两段十一块，有七块相同。三十六行重见三十行的两块名衔，接下去改用另一词。三十五行的郎君之后，墓於、志两块又同篇首。　'+ref32('E05')+'　'+ref32('E27')+'　<a href="data/stems32.tsv">墓於与数词</a>　<a href="data/reuse32.tsv">逐块对读</a>　<a href="data/rules32.tsv">八种查法</a>　<a href="data/marry32.tsv">嫁辞前后</a>　<a href="data/titles32.tsv">相同名衔</a></p>'+
 '<h3 id="thirtytwoSuffix">谁奉命，谁迎柩，谁受葬</h3><p>下列各例依所据文字省述。整句、句末、两引试接、汉契合考和拟读分别注明。先遮去分析，再检查哪个动词有明写的受事。</p>'+
 '<div class="card" id="trial32" style="max-width:740px;padding:18px;margin:16px auto;overflow-wrap:anywhere"><div style="display:flex;align-items:center;flex-wrap:wrap;gap:14px"><label style="max-width:100%">对读　<select id="pick32" style="font:inherit;max-width:100%">'+thirtysecond.roles32.map((r,i)=>'<option value="'+i+'">'+(i+1)+' · '+r[0]+'</option>').join('')+'</select></label><label><input type="checkbox" id="show32" style="display:inline-block;width:auto;margin:0 4px" checked> 显示分析</label></div><hr><div id="panel32" aria-live="polite">'+row32(0,true)+'</div></div>'+
 '<h3 id="thirtytwoSources">从“四”到“大妻”</h3><div class="gallery cases6"><div class="card" style="min-width:0"><b>十一行十六至十八格</b>'+strip(range('K11.16-18'))+group24('060-261-051-122 308-261-051-122')+'<p>仲恭志与图古辞志均见261-051-122。后者有墓志作撰的对象。前者若比 bai-l-ha-ai，须另证使谁做什么。　'+ref32('E13')+'　'+ref32('E14')+'　<a href="data/tails31.tsv">前校六组换尾</a></p></div>'+
 '<div class="card" style="min-width:0"><b>十二行五至十五格</b>'+strip(range('K12.05-15'))+'<p>九后起列须认出长，十后断须认出在。今在十四后分段，大妻与下文郑哥连读。十三、十四随上文，未证为一个动词。　'+ref32('E17')+'</p><p><a href="data/witness32.tsv">故、兀二例</a>　<a href="data/roles32.tsv">三处断读</a></p></div>'+
 '<div class="card" style="min-width:0"><b>两对重字的交点</b><a href="assets/pair32.png"><img src="assets/pair32.png" alt="八行与十二行、四下五格和两处之子，每排上阎下提" style="display:block;margin:10px auto;max-width:100%;width:230px"></a><p>第十二行第七格的上一对见于八行，下一对见于十四行。三字连用却仅此一例。　'+ref32('E15')+'　<a href="data/bridge32.tsv">前后同字</a></p></div></div>'+
 '<h3 id="thirtytwoBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('thirtysecond.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="thirtytwoCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('thirtysecond.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases32.tsv">逐项校记</a>　<a href="data/errata32.tsv">校误与存异</a>　<a href="data/small32.tsv">小字补订</a>　<a href="data/gloss32.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card32).join('')+'</div>'
}



function neighbours32(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame32(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours32(r[0])+gap32(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames31.'+r[0],'对照三十一校')+'　'+to32(r[0])+'</p>'
}

function grid32(page){
 const f=page==='frames32',rows=f?thirtysecond.review32:thirtysecond.witness32
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['二人之','副部署','亲属','四','墓','迪烈','掩闭','迎柩','嫁','详稳','川','夫人','领属','仲','动词','行第','205','247','369','051','261','郎君','撰','之子','长','第二','孤见','空框'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>三十二校图框复核 · 28 格</h2><p>阎刊与提案各取原框、上端或下端裁去八分之一，交叉复核九次。另撤同位，查另一处同编字的名次。下图试线沿用十一校。　<a href="data/frames32.tsv">逐位汇总</a>　<a href="data/trim32.tsv">九次名次</a>　<a href="data/others32.tsv">撤同位</a>　<a href="assets/frames32.png">两版连邻全图</a>　'+method32+'</p>':'<h2>三十二校对勘</h2><p>点击位号回到校本。　<a href="data/witness32.tsv">对勘表</a>　<a href="data/sources32.tsv">书目</a>　'+method32+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open32.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof32')+r[0]+'" data-basis="'+basis+'">'+(f?frame32(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card32(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=thirtysecond.witness32.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref32(w[0]))
 return '<div class="card" id="case32'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to32(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more32(k){
 const f=thirtysecond.review32.find(r=>r[0]===k),seg=thirtysecond.reading32.find(r=>at(r[0],k))
 const cases=thirtysecond.cases32.filter(r=>at(r[0],k)),refs=thirtysecond.witness32.filter(r=>at(r[1],k))
 const gloss=thirtysecond.gloss32.find(r=>r[0]===k)
 return '<div class="study"><h3>三十二校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames32.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('thirtysecond.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>三十二校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
