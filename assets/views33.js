'use strict'
const open33=new Set(thirtythird.review33.map(r=>r[0]))
const prev33=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading32')
const ref33=id=>link('proof33.'+id,id)
const to33=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method33='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/thirtythird.md">证据与复算</a>'
const gap33=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function row33(i,visible){
 const r=thirtythird.roles33[i]
 return '<b>'+r[1]+'</b><p>'+r[2]+'</p>'+
 (visible?['发令','施事或主体','受事或所指','地点','读法的限度'].map((label,j)=>'<p><b>'+label+'</b>　'+r[3+j]+'</p>').join(''):'<p>试问谁发令，谁经办，动作又落在谁身上。勾选上方复核。</p>')+
 '<p class="hint">'+r[8].split(' ').map(ref33).join('　')+'　<a href="data/roles33.tsv">全部句例</a></p>'
}
function redraw33(){
 document.getElementById('panel33').innerHTML=row33(+document.getElementById('pick33').value,document.getElementById('show33').checked)
}
document.addEventListener('change',e=>{if(['pick33','show33'].includes(e.target.id))redraw33()})
function head33(){
 const rows=thirtythird.cases33,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref33(id)+'</p></div>'
 return '<h2>敕下补“奉”，四前能补什么</h2><p>万彬　第三十三版　·　<a href="paper/xiao-xiaozhong.pdf#page=314">论文第314–326页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method33+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('thirtythird.suffix','配价与格尾')+link('thirtythird.sources','四前四格')+link('thirtythird.boundary','六段再读')+link('thirtythird.cases','21 项校记')+link('proof33','32 条对勘')+link('frames33','28 格图框')+'</div>'+
 '<p>《耶律迪烈墓志》电子录文第十一行，前四块相同，后面又同，唯独中间少了一块。先从同碑重文补入，再核卢、周附摹和凯恩转写。原录仍可逐块查阅。　'+ref33('E02')+'　<a href="data/dilie33.tsv">新旧块号</a>　<a href="data/insert33.tsv">两处供例</a></p>'+
 '<div class="gallery cases6">'+ex('十一行，电子本原次','283-257 189-122','十四、十五两块紧接。','E01')+
 ex('十一行，校补一块','283-257 017-255 189-122','敕后补奉。十一行后段和二十二行都保留此块。','E02')+
 ex('十六行，留缺','283-257 017-255','奉下189的后一形不照补122。摹形斜出，凯恩仍留方框。','E03')+'</div><p><b>回到萧志</b>　四格逐一遮住，爱氏排本能从八行找回四次。整段盖住，左右再也找不到一例可补。十一行川样与七处子样相比较，最高仅0.127。　'+ref33('E31')+'　<a href="data/forks33.tsv">十九处川样</a>　<a href="data/forecast33.tsv">先作预测</a>　<a href="data/outcome33.tsv">逐项揭验</a>　<a href="data/coverage33.tsv">五十格记录</a></p>'+
 '<h3 id="thirtythreeSuffix">动词支配什么，格尾附着在哪里</h3><p>婚配所向、墓的主人和启墓的人，须分别查验。下列十九例可先隐藏分析，另有十四条配价及领属记录。　<a href="data/valency33.tsv">配价和格尾表</a>　<a href="data/follow33.tsv">以后块验前词</a>　'+ref33('E32')+'</p>'+
 '<div class="card" id="trial33" style="max-width:740px;padding:18px;margin:16px auto;overflow-wrap:anywhere"><div style="display:flex;align-items:center;flex-wrap:wrap;gap:14px"><label style="max-width:100%">对读　<select id="pick33" style="font:inherit;max-width:100%">'+thirtythird.roles33.map((r,i)=>'<option value="'+i+'">'+(i+1)+' · '+r[0]+'</option>').join('')+'</select></label><label><input type="checkbox" id="show33" style="display:inline-block;width:auto;margin:0 4px" checked> 显示分析</label></div><hr><div id="panel33" aria-live="polite">'+row33(0,true)+'</div></div>'+
 '<details style="margin:1em 0"><summary style="cursor:pointer">展开嫁、撰、启、闭等十四条记录</summary><div class="gallery cases6">'+thirtythird.valency33.map(r=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+r[0]+'　'+r[1]+'</b><p>'+r[2]+'</p><p>'+r[3]+'。'+r[4]+'。</p><p>'+r[5]+'。'+r[6]+'。　'+ref33(r[7])+'</p></div>').join('')+'</div></details>'+
 '<h3 id="thirtythreeSources">从“四”到“大妻”</h3><div class="gallery cases6"><div class="card" style="min-width:0"><b>十一行十六至十八格</b>'+strip(range('K11.16-18'))+group24('060-261-051-122 308-261-051-122')+'<p>仲恭志与图古辞志均见261-051-122。后者有墓志作撰的对象。前者若比 bai-l-ha-ai，须另证使谁做什么。　'+ref33('E15')+'　'+ref33('E14')+'　<a href="data/tails33.tsv">八录换尾</a></p></div>'+
 '<div class="card" style="min-width:0"><b>十二行五至十五格</b>'+strip(range('K12.05-15'))+'<p>二人之后可以有孩子、排行再加子，或另隔一块。这里的四格或为受领属的名物，尚难指定为墓或孩子。十三、十四暂归上段，十五另起大妻。　'+ref33('E30')+'　'+ref33('E21')+'　'+ref33('E25')+'</p><a href="data/contrasts33.tsv">十三组比形</a></div>'+
 '<div class="card" style="min-width:0"><b>爱氏排本的两端</b><a href="assets/context33.png"><img src="assets/context33.png" alt="前两排为八行十四至十九与十二行四至九，再看下方两处大妻和十一行动词" style="display:block;margin:10px auto;max-width:100%;width:310px"></a><p>看最上两排。中四格像，上一字和下一字却都不同。　'+ref33('E16')+'　'+ref33('E18')+'　<a href="data/halves33.tsv">遮去一半</a>　<a href="data/maximal33.tsv">跨行重文</a></p></div></div>'+
 '<h3 id="thirtythreeBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('thirtythird.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="thirtythreeCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('thirtythird.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases33.tsv">逐项校记</a>　<a href="data/errata33.tsv">校误与存异</a>　<a href="data/small33.tsv">小字补订</a>　<a href="data/gloss33.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card33).join('')+'</div>'
}



function neighbours33(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame33(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours33(r[0])+gap33(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames32.'+r[0],'对照三十二校')+'　'+to33(r[0])+'</p>'
}

function grid33(page){
 const f=page==='frames33',rows=f?thirtythird.review33:thirtythird.witness33
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['二人之','敕','奉','启','闭','川样','单遮','白笔','配偶','亲属','四','墓','迪烈','掩闭','迎柩','嫁','详稳','川','夫人','领属','仲','动词','行第','205','247','369','051','261','郎君','撰','之子','长','第二','孤见','空框'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>三十三校图框复核 · 28 格</h2><p>取每道界线中部六成，比较上下三行连续白笔列。列数受图幅、纸墨影响。原分界图沿用十一校。　<a href="data/audit33.tsv">三档亮度</a>　<a href="data/cuts33.tsv">两版界线</a>　<a href="assets/cuts33.png">二十八格全图</a>　'+method33+'</p>':'<h2>三十三校对勘</h2><p>点击位号回到校本。　<a href="data/witness33.tsv">对勘表</a>　<a href="data/sources33.tsv">书目</a>　'+method33+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open33.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof33')+r[0]+'" data-basis="'+basis+'">'+(f?frame33(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card33(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=thirtythird.witness33.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref33(w[0]))
 return '<div class="card" id="case33'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to33(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more33(k){
 const f=thirtythird.review33.find(r=>r[0]===k),seg=thirtythird.reading33.find(r=>at(r[0],k))
 const cases=thirtythird.cases33.filter(r=>at(r[0],k)),refs=thirtythird.witness33.filter(r=>at(r[1],k))
 const gloss=thirtythird.gloss33.find(r=>r[0]===k)
 return '<div class="study"><h3>三十三校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames33.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('thirtythird.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>三十三校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
