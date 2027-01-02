'use strict'
const open34=new Set(thirtyfourth.review34.map(r=>r[0]))
const prev34=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading33')
const ref34=id=>link('proof34.'+id,id)
const to34=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method34='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/thirtyfourth.md">证据与复算</a>'
const gap34=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function row34(i,visible){
 const r=thirtyfourth.roles34[i]
 return '<b>'+r[1]+'</b><p>'+r[2]+'</p>'+
 (visible?['发令','施事或主体','受事或所指','地点','读法的限度'].map((label,j)=>'<p><b>'+label+'</b>　'+r[3+j]+'</p>').join(''):'<p>试问谁发令，谁经办，动作又落在谁身上。勾选上方复核。</p>')+
 '<p class="hint">'+r[8].split(' ').map(ref34).join('　')+'　<a href="data/roles34.tsv">全部句例</a></p>'
}
function redraw34(){
 document.getElementById('panel34').innerHTML=row34(+document.getElementById('pick34').value,document.getElementById('show34').checked)
}
document.addEventListener('change',e=>{if(['pick34','show34'].includes(e.target.id))redraw34()})
function head34(){
 const rows=thirtyfourth.cases34,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref34(id)+'</p></div>'
 return '<h2>石婆名前，两个谷样字怎样分读</h2><p>万彬　第三十四版　·　<a href="paper/xiao-xiaozhong.pdf#page=327">论文第327–339页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method34+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('thirtyfourth.suffix','配价与格尾')+link('thirtyfourth.sources','四与使留')+link('thirtyfourth.boundary','六段再读')+link('thirtyfourth.cases','21 项校记')+link('proof34','51 条对勘')+link('frames34','28 格图框')+'</div>'+
 '<p>十五行十六至十八，原注“□之子”。参看上一行药师奴之妻，十六格试补“之”，下一格改入女称，暂读“〔苏哥〕之｜女儿石婆”。原校本留空。　'+ref34('E33')+'　'+link('K15.16','回到原格')+'　<a href="data/forecast34.tsv">十三项预测</a>　<a href="data/outcome34.tsv">逐项核验</a></p>'+
 '<div class="gallery cases6"><div class="card" style="min-width:0"><b>先看名后的三个位置</b><a href="assets/joins34.png"><img src="assets/joins34.png" alt="萧志两组与準志四类接法。每段依编号顺读" style="width:100%;margin-top:10px"></a><p>由左往右看上两排。两个谷样字，先闭底，后开脚。下一格写仁样，试释妻。换伸足，试释女儿。下两排是準志分段比形，未见三形全同。　'+ref34('E34')+'　<a href="data/chambers34.tsv">三十七格</a></p></div>'+
 '<div class="card" style="min-width:0"><b>再对原图看右脚</b><a href="assets/kin34.png"><img src="assets/kin34.png" alt="每格左为爱氏排字，中为阎刊，右为提案图" style="width:100%;margin:12px auto"></a><p>每组从左到右为爱氏排本、阎刊、提案。四处待考形中，十三行卅五格受裁边影响最大。　'+ref34('E39')+'　<a href="data/pairs34.tsv">三形限选</a>　<a href="data/hold34.tsv">异行比形</a></p>'+['K13.35','K14.13','K14.25','K15.06'].map(k=>link(k,k)).join('　')+'</div>'+
 '<div class="card" style="min-width:0"><b>读到子，先别添人</b>'+strip(range('K15.04-11'))+'<p>夫人以下试读子。汉盖明说有一房无出。玦志的无子例有分有合，萧志尚未辨出否定。　'+ref34('E42')+'　'+ref34('E43')+'</p>'+group24('311-168 289')+group24('311-168-289')+'<p><a href="data/register34.tsv">按吴本核对行、块与词号</a></p></div></div>'+
 '<h3 id="thirtyfourSuffix">动词支配什么，格尾附着在哪里</h3><p>婚配所向、墓的主人和启墓的人，须分别查验。下列二十四例可先隐藏分析，另有十八条配价及领属记录。　<a href="data/valency34.tsv">配价和格尾表</a>　<a href="data/roles34.tsv">句例表</a>　'+ref34('E46')+'</p>'+
 '<div class="card" id="trial34" style="max-width:740px;padding:18px;margin:16px auto;overflow-wrap:anywhere"><div style="display:flex;align-items:center;flex-wrap:wrap;gap:14px"><label style="max-width:100%">对读　<select id="pick34" style="font:inherit;max-width:100%">'+thirtyfourth.roles34.map((r,i)=>'<option value="'+i+'">'+(i+1)+' · '+r[0]+'</option>').join('')+'</select></label><label><input type="checkbox" id="show34" style="display:inline-block;width:auto;margin:0 4px" checked> 显示分析</label></div><hr><div id="panel34" aria-live="polite">'+row34(0,true)+'</div></div>'+
 '<details style="margin:1em 0"><summary style="cursor:pointer">展开嫁、撰、启、闭等十八条记录</summary><div class="gallery cases6">'+thirtyfourth.valency34.map(r=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+r[0]+'　'+r[1]+'</b><p>'+r[2]+'</p><p>'+r[3]+'。'+r[4]+'。</p><p>'+r[5]+'。'+r[6]+'。　'+ref34(r[7])+'</p></div>').join('')+'</div></details>'+
 '<h3 id="thirtyfourSources">从“四”到“大妻”</h3><div class="gallery cases6"><div class="card" style="min-width:0"><b>十一行十六至十八</b>'+strip(range('K11.16-18'))+group24('060-261-051-122 061-254-051-122')+'<p>仲恭志的短式可试比 bai-l-ha-ai，使止或使留。殡辞另有254。準志另有两处使撰、一处承，共用后两形。　'+ref34('E51')+'　<a href="data/after34.tsv">十三形对照</a>　'+ref34('E15')+'</p></div>'+
 '<div class="card" style="min-width:0"><b>十二行五至十五</b>'+strip(range('K12.05-15'))+'<p>四格重文的第三格是直足一组。四女、第三房四名子女、四房有出都合数。十三和十四暂归上文，十五入大妻。　'+ref34('E44')+'　'+ref34('E45')+'　<a href="data/gaps34.tsv">异碑遮字记录</a></p></div>'+
 ex('玦志卅八行二十七至二十九','247-137-272-131-179 186-149-051-122 272-189-123','依吴本合排。第二块收051-122，下一块仍有存在式。第一块末形按印字拟校179。','E46')+'</div>'+
 '<h3 id="thirtyfourBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('thirtyfourth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="thirtyfourCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('thirtyfourth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases34.tsv">逐项校记</a>　<a href="data/errata34.tsv">校误与存异</a>　<a href="data/small34.tsv">小字补订</a>　<a href="data/gloss34.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card34).join('')+'</div>'
}



function neighbours34(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame34(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours34(r[0])+gap34(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames33.'+r[0],'对照三十三校')+'　'+to34(r[0])+'</p>'
}

function grid34(page){
 const f=page==='frames34',rows=f?thirtyfourth.review34:[...thirtyfourth.witness34.slice(32),...thirtyfourth.witness34.slice(0,32)]
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['石婆','开脚','闭底','玦','準','试移','二人之','敕','奉','启','闭','川样','单遮','白笔','配偶','亲属','四','墓','迪烈','掩闭','迎柩','嫁','详稳','川','夫人','领属','仲','动词','行第','205','247','369','051','261','郎君','撰','之子','长','第二','孤见','空框'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>三十四校图框复核 · 28 格</h2><p>以提案图试移四十二道共界。全字和左右两半都较接近阎刊的试值列在各框下方。图线仍用原坐标。　<a href="data/seams34.tsv">原框及试移</a>　<a href="assets/cuts33.png">二十八格全图</a>　'+method34+'</p>':'<h2>三十四校对勘</h2><p>E33 至 E51 为本校，前列编号沿用上校。点击位号回到校本。　<a href="data/witness34.tsv">对勘表</a>　<a href="data/sources34.tsv">书目</a>　'+method34+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open34.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof34')+r[0]+'" data-basis="'+basis+'">'+(f?frame34(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card34(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=thirtyfourth.witness34.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref34(w[0]))
 return '<div class="card" id="case34'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to34(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more34(k){
 const f=thirtyfourth.review34.find(r=>r[0]===k),seg=thirtyfourth.reading34.find(r=>at(r[0],k))
 const cases=thirtyfourth.cases34.filter(r=>at(r[0],k)),refs=thirtyfourth.witness34.filter(r=>at(r[1],k))
 const gloss=thirtyfourth.gloss34.find(r=>r[0]===k)
 return '<div class="study"><h3>三十四校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames34.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('thirtyfourth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>三十四校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
