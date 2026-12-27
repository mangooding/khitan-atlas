'use strict'
const open15=new Set(fifteenth.review15.map(r=>r[0]))
const prev15=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading14')
const ref15=id=>link('proof15.'+id,id)
const to15=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method15='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/fifteenth.md">证据与复算</a>'
const gap15=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function head15(){
 const rows=fifteenth.cases15,groups=[...new Set(rows.map(r=>r[1]))]
 return '<h2>第十一行，少写的一个原字</h2><p>万彬　第十五版　·　<a href="paper/xiao-xiaozhong.pdf#page=120">论文第120–129页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method15+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames15','逐框复核')+link('proof15',fifteenth.witness15.length+'条对勘')+link('fifteenth.suffix','四种收尾')+link('fifteenth.boundary','十六行')+link('fifteenth.sources','同文分合')+link('fifteenth.cases','21项校记')+'</div>'+
 '<h3 id="fifteenSuffix">四种写法，哪几种有碑文可查</h3>'+strip(range('K11.14-19'))+
 '<p>第三至五格拟比仲志 17.11 的 060-261-051-122，试读 <b>bai-l-ha-ai</b>。首形与061能否通用、末字能否承两形，分别待证。</p>'+
 '<p>下图标出供检验的一种切法。点原字可查字谱。</p><div style="display:flex;gap:6px;margin:.75em 0"><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">高样</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18B4D" title="U+18B4D"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:21.739140% 15.789474%"></i>060</a></div></div><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">直足川</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18C44" title="U+18C44"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:52.173914% 68.421053%"></i>261</a></div></div><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">人盖山脚</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18B42" title="U+18B42"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:78.260870% 10.526316%"></i>051</a><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18C90" title="U+18C90"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:69.565217% 84.210526%"></i>122</a></div></div></div>'+
 '<div class="gallery cases6">'+[['061-261-051-123','有转写，未得独立字例','2017年引敌鲁志，转写少一形。同处字表实有189。','C01'],['061-261-051-189-122','未见完整字块','胡志7.28虽有同尾，开头却作150-122。','C02'],['061-261-051-189-123','敌鲁38.17','旧释解职。后面紧接另一字块，不能径移入萧志。','C01'],['060-261-051-122','仲17.11','仲志的整块可读，萧志三字的比附仍是假设。','C03']].map(r=>'<div class="card"><b>'+r[0]+'</b><p>'+r[1]+'</p><p>'+r[2]+'　'+ref15(r[3])+'</p></div>').join('')+'</div>'+
 '<p>罗氏字表在“教”的同一前段下列齐四格。点看 <a href="data/grid15.tsv">号码、印形和录文</a>。在许志17.35，061-261-051居六形块内，前有两形，后为098。</p>'+
 '<h3 id="fifteenSources">前后俱同，中间可以合排</h3><p>迪烈15.9起　218 ｜ 295-122-083-140 ｜ 028-189-069<br>胡志11.25起　218 ｜ 295-122 ｜ 083-140 ｜ 028-189-069</p>'+
 '<p>同样八个原字，一处三块，一处四块。218在此旁注印，葬仪语中却注礼。　'+ref15('C04')+'　'+ref15('C05')+'　<a href="data/joins15.tsv">对照26对</a>　<a href="data/errata15.tsv">字表校记</a></p>'+
 '<h3 id="fifteenBoundary">舟样在纪年以前的哪一格</h3>'+strip(range('K16.15-19'))+strip(range('K17.02-06'))+
 '<p>前免后大，两段都隔三格。十六行舟样在第三格，十七行却在第一格。若据两头相同补字，便会把舟样写两遍。　'+ref15('C10')+'　<a href="data/offset15.tsv">九种距离的遮字记录</a></p>'+
 '<h3 id="fifteenCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('fifteenth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases15.tsv">逐项校记</a>　<a href="data/small15.tsv">小字修订</a>　<a href="data/gloss15.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card15).join('')+'</div>'
}
function frame15(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+gap15(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames14.'+r[0],'对照十四校')+'　'+to15(r[0])+'</p>'
}

function grid15(page){
 const f=page==='frames15',rows=f?fifteenth.review15:fifteenth.witness15
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['字表','教','汉儿','印牌','许','智先','宣懿','礼','189','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十五校图框 · 28 格</h2><p>上、下两边各试一条从左到右的通路。图上保留十一校试线。全宽指横路可达两缘，原通指依旧裁幅才通。左缘或右缘指单收该边即可打开通路，中阻指两边各收四分之一仍不通。　<a href="data/flank15.tsv">原表</a>　'+method15+'</p>':'<h2>十五校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness15.tsv">对勘表</a>　<a href="data/sources15.tsv">书目</a>　'+method15+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open15.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof15')+r[0]+'" data-basis="'+basis+'">'+(f?frame15(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card15(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=fifteenth.witness15.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref15(w[0]))
 return '<div class="card" id="case15'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to15(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more15(k){
 const f=fifteenth.review15.find(r=>r[0]===k),seg=fifteenth.reading15.find(r=>at(r[0],k))
 const cases=fifteenth.cases15.filter(r=>at(r[0],k)),refs=fifteenth.witness15.filter(r=>at(r[1],k))
 const gloss=fifteenth.gloss15.find(r=>r[0]===k)
 return '<div class="study"><h3>十五校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames15.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.15','K16.16','K13.14'].includes(k)?'<p>'+link('fifteenth.boundary','遮字与分界')+'</p>':'')+
 (refs.length?'<details><summary>十五校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
