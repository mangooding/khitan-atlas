'use strict'
const open23=new Set(twentythird.review23.map(r=>r[0]))
const prev23=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading22')
const ref23=id=>link('proof23.'+id,id)
const to23=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method23='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentythird.md">证据与复算</a>'
const gap23=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function group23(words){
 const index=twentythird.ids23
 return '<div style="display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap;margin:12px 0">'+words.split(' ').map(w=>{
  const chars=w.split('-')
  return '<div style="display:grid;grid-template-columns:repeat('+Math.min(2,chars.length)+',34px)">'+chars.map((x,i)=>{
   const u=index[x],j=parseInt(u.slice(2),16)-0x18b00
   return '<a aria-label="小字 '+x+'" href="atlas/index.html#'+u+'" style="text-align:center;font:11px monospace;'+(i>0&&i===chars.length-1&&i%2===0?"grid-column:1 / -1;justify-self:center":"")+'"><i style="display:block;width:32px;height:32px;background:url(assets/small.png) '+(j%24*100/23)+'% '+(Math.floor(j/24)*100/19)+'% / 2400% 2000%"></i>'+x+'</a>'
  }).join('')+'</div>'
 }).join('')+'</div>'
}
function head23(){
 const rows=twentythird.cases23,groups=[...new Set(rows.map(r=>r[1]))]
 const witness=twentythird.witness23, glyphs=group23
 const ex=(title,words,body,id)=>'<div class="card"><b>'+title+'</b>'+glyphs(words)+'<p>'+body+'　'+ref23(id)+'</p></div>'
 const item=(k,title,note,id)=>'<div class="card"><b>'+title+'</b>'+strip(range(k))+'<p>'+anchors(k)+'　'+note+'　'+ref23(id)+'</p></div>'
 return '<h2>从哪里开始数</h2><p>万彬　第二十三版　·　<a href="paper/xiao-xiaozhong.pdf#page=201">论文第201–211页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method23+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentythird.suffix','四前四后')+link('twentythird.sources','跨碑核对')+link('twentythird.boundary','六段试读')+link('twentythird.cases','21项校记')+link('proof23',witness.length+'条对勘')+link('frames23','28格图框')+'</div>'+
 '<h3 id="twentythreeSuffix">四能否另起一组</h3><p>八行与十二行的四格合取相似。若当作同一词组，为什么最后一格差得最远？《萧敌鲁》两处“墓之穴”提供了一种可供核验的解释。前五形相同，末形可以换。回到萧志，先看“四”以下能否自成一句，再找“四”以前有没有可数的人或物。</p><div class="gallery cases6">'+
 item('K08.15-18','八行 · 首妻名段之后','撤去本行，两本各试三次，首格查十二行第五格都在前二名。','E01')+
 item('K12.05-09','十二行 · 四与前文','八行十八格查本行第八格，六次都落在三百名以后。暂分列两形。','E16')+
 item('K12.10-14','十二行 · 谓语在哪里','十五格“大妻”另起。十三格近十行的乃样，十四格无第二个同号例。二格是否成词，仍须对证。','E02')+
 item('K11.14-18','十一行 · 使留，还是使止','仲恭志作060-261-051-122。接在后面的076-339也能跟在礼字之后。萧志暂比 bai-l-ha-ai，受事未明。','V07')+'</div>'+
 '<p><a href="data/target23.tsv">移线前后名次</a>　<a href="data/cuts23.tsv">全志逐格试裁</a>　<a href="data/echo23.tsv">重复字的上下文</a></p>'+
 '<h3 id="twentythreeSources">墓称和数词之间</h3><p>《智先》十四行的“配偶三”隔了八行才到启墓一节。要知道数的是谁，须在同一句里找到数量的归属。点击原字可查字谱。</p><div class="gallery cases6">'+
 ex('耶律迪烈二十七行 · 第二十四至三十八块','007 081 033 159-205 144-341 006 247-019-104 047-131-273 063 222-246-302 192-222 021-247-140 189-184-222 251-084 222-261-372-262','从九查到启，十三块里齐见数、妻称领属、墓和动作。多读上两块，便知是八月九日。九不能挪给墓。','E12')+
 ex('萧敌鲁三十九行 · 第九至十块','251-084-140 222-169-149','墓之穴。留意末尾的149。','V01')+
 ex('萧敌鲁四十六行 · 第七至九块','251-084-140 222-169-304 207','末尾换成304，或指在墓穴。紧接的千在吴、扬本另起一节。','V04')+
 ex('智先二十二行 · 第一至六块','222-169-304 247-112-109-162 251-252-016-140 251-084 222-261-372-262 186-149-051-122','穴於、故、配偶之、墓、启，末块另考。六块里没有独立数词。','E13')+
 ex('详稳盖四十二行 · 末三块','311-151-290 167 162-341','吴、扬试读“三子书”。若以四计人，须先在四前认出亲称。','V06')+'</div>'+
 '<p><a href="data/terms23.tsv">五类检索结果</a>　<a href="data/four23.tsv">十四处四候选</a>　<a href="data/span23.tsv">一至十与领属、墓、动词</a>　'+link('twentysecond','上版 · 四前四格')+'</p>'+
 '<h3 id="twentythreeBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card"><b>'+link('twentythird.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentythreeCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentythird.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases23.tsv">逐项校记</a>　<a href="data/errata23.tsv">校误与存异</a>　<a href="data/small23.tsv">小字修订</a>　<a href="data/gloss23.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card23).join('')+'</div>'
}





function neighbours23(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame23(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours23(r[0])+gap23(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames22.'+r[0],'对照二十二校')+'　'+to23(r[0])+'</p>'
}

function grid23(page){
 const f=page==='frames23',rows=f?twentythird.review23:twentythird.witness23
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['四','穴','智先','墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十三校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。单格按旧框与两次移线分别撤去本行，详<a href="data/cuts23.tsv">两本检索表</a>。可展开相邻字，另查旧测线。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method23+'</p>':'<h2>二十三校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness23.tsv">对勘表</a>　<a href="data/sources23.tsv">书目</a>　'+method23+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open23.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof23')+r[0]+'" data-basis="'+basis+'">'+(f?frame23(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card23(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentythird.witness23.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref23(w[0]))
 return '<div class="card" id="case23'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to23(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more23(k){
 const f=twentythird.review23.find(r=>r[0]===k),seg=twentythird.reading23.find(r=>at(r[0],k))
 const cases=twentythird.cases23.filter(r=>at(r[0],k)),refs=twentythird.witness23.filter(r=>at(r[1],k))
 const gloss=twentythird.gloss23.find(r=>r[0]===k)
 return '<div class="study"><h3>二十三校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames23.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentythird.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十三校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
