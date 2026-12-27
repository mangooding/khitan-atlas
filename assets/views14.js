'use strict'
const open14=new Set(fourteenth.review14.map(r=>r[0]))
const prev14=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading13')
const ref14=id=>link('proof14.'+id,id)
const to14=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method14='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/fourteenth.md">证据与复算</a>'
const gap14=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function head14(){
 const rows=fourteenth.cases14,groups=[...new Set(rows.map(r=>r[1]))]
 return '<h2>第十一行的动词能读到哪一步</h2><p>万彬　第十四版　·　<a href="paper/xiao-xiaozhong.pdf#page=110">论文第110–119页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method14+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames14','复核28框')+link('proof14',fourteenth.witness14.length+'条对勘')+link('fourteenth.suffix','三字如何分')+link('fourteenth.boundary','复见的字对')+link('fourteenth.sources','校字表')+link('fourteenth.cases','21项校记')+'</div>'+
 '<h3 id="fourteenSuffix">从三格对四形到词义</h3>'+strip(range('K11.14-19'))+
 '<p>看第三至五格。《萧仲恭墓志》17.11 记作 060-261-051-122。若将高样比作 <a href="atlas/index.html#U+18B4D">060</a>（假定与 <a href="atlas/index.html#U+18B4E">061</a> 通），川样比作 261，余下的 051 和 122 就都落在末字。为何这样切？</p>'+
 '<p>下图标出目前较可取的切点。点原字可查字谱。</p><div style="display:flex;gap:6px;margin:.75em 0"><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">高样</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18B4D" title="U+18B4D"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:21.739140% 15.789474%"></i>060</a></div></div><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">直足川</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18C44" title="U+18C44"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:52.173914% 68.421053%"></i>261</a></div></div><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">人盖山脚</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18B42" title="U+18B42"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:78.260870% 10.526316%"></i>051</a><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18C90" title="U+18C90"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:69.565217% 84.210526%"></i>122</a></div></div></div>'+
 '<p>试读 <b>bai-l-ha-ai</b>。吴、罗把敌鲁志38.17的长式释作解除职任。即使首形相通，至仲志17.11仍须省189、换123为122。本志也许取使留、使止一义。紧邻没有明确的受事，仍留未译。　'+ref14('P06')+'　'+ref14('C10')+'</p>'+
 '<p>仲志其后两块分别作 076-339、219-339。后一块在同碑十九行“孝”前重现，或可释“其”。若只取219的宾格用法，便漏了339。　'+ref14('P02')+'　'+ref14('P03')+'</p>'+
 '<h3>“礼、也”以前，相差一个189</h3><p>迪烈28.9与宣懿哀册电子录文第七列开头（清氏原书第六行），礼字前的字块有一形之差。把后两块一并留下，差别看得更清楚。</p>'+
 '<div class="gallery cases6">'+[['迪烈志石 28.9','139-174-051-290'],['宣懿哀册 7.1','139-174-051-189-290']].map(r=>'<div class="card"><b>'+r[0]+'</b><p>'+r[1]+'<br>↓　218　礼<br>↓　283-080-372-152</p></div>').join('')+'</div>'+
 '<p>智先志22.7下接同样两块，右下却作月样。罗氏两处引文的转写与号码不等长，本文存异。三处合看，仍不能把所有189一律删去。另三对都和胡志19.12比较，下一块已经不同。　'+ref14('C08')+'　'+ref14('C12')+'　<a href="data/insert14.tsv">四对原表</a></p>'+
 '<h3 id="fourteenBoundary">唯一复见的一对，还要看川脚</h3>'+strip(range('K08.15-18'))+strip(range('K12.05-08'))+
 '<p>各看中间两格。若把12.07归入伸足，八行的“介、川”便失去唯一一对相同的邻字。　'+ref14('C04')+'　<a href="data/recover14.tsv">逐位复核</a>　<a href="data/cut14.tsv">最少改判点</a></p>'+
 '<h3 id="fourteenSources">迪烈志的第四种收尾</h3><p>把第六行与第二十七行的098一并计入，志石与盖内合见四种。若将24.5改成122，反倒和9.17互相补中。这里仍依印形留123。　'+ref14('C06')+'　<a href="data/errata14.tsv">校记与存异</a>　<a href="data/small14.tsv">小字补注</a>　<a href="data/gloss14.tsv">大字补注</a></p>'+
 '<h3 id="fourteenCases">四个悬置位、十一处空框与六段未译文</h3><div class="jump">'+rows.map(r=>link('fourteenth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases14.tsv">下载逐项校记</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card14).join('')+'</div>'
}
function frame14(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+gap14(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames13.'+r[0],'对照十三校')+'　'+to14(r[0])+'</p>'
}

function grid14(page){
 const f=page==='frames14',rows=f?fourteenth.review14:fourteenth.witness14
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['字表','智先','宣懿','礼','189','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十四校图框 · 28 格</h2><p>上、下两边各试一条从左到右的通路。图上保留十一校试线。本次计算堵断或开通当前边界最少须改变多少点的分类，正为原通、负为原阻。表中给出一组可复核坐标。　<a href="data/cut14.tsv">原表</a>　'+method14+'</p>':'<h2>十四校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness14.tsv">对勘表</a>　<a href="data/sources14.tsv">书目</a>　'+method14+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open14.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof14')+r[0]+'" data-basis="'+basis+'">'+(f?frame14(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card14(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=fourteenth.witness14.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref14(w[0]))
 return '<div class="card" id="case14'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to14(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more14(k){
 const f=fourteenth.review14.find(r=>r[0]===k),seg=fourteenth.reading14.find(r=>at(r[0],k))
 const cases=fourteenth.cases14.filter(r=>at(r[0],k)),refs=fourteenth.witness14.filter(r=>at(r[1],k))
 const gloss=fourteenth.gloss14.find(r=>r[0]===k)
 return '<div class="study"><h3>十四校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames14.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.15','K16.16','K13.14'].includes(k)?'<p>'+link('fourteenth.boundary','遮字与分界')+'</p>':'')+
 (refs.length?'<details><summary>十四校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
