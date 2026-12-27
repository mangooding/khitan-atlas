'use strict'
const open16=new Set(sixteenth.review16.map(r=>r[0]))
const prev16=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading15')
const ref16=id=>link('proof16.'+id,id)
const to16=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method16='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/sixteenth.md">证据与复算</a>'
const gap16=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function showXu16(code){
 const ids={'087':'18B6F','226':'18C19','251':'18C2D','061':'18B4E','261':'18C44','051':'18B42','098':'18B85'}
 function tile(c){
  if(c==='□')return '<span aria-label="残一形" style="width:32px;text-align:center;line-height:32px">□</span>'
  const u=ids[c],j=parseInt(u,16)-0x18B00
  return '<a aria-label="小字 '+c+'" title="'+c+'" href="atlas/index.html#U+'+u+'" style="display:block;width:32px;height:32px;background-image:url(assets/small.png);background-size:2400% 2000%;background-position:'+(j%24*100/23)+'% '+(Math.floor(j/24)*100/19)+'%"></a>'
 }
 const [first,after]=code.split(' ｜ ')
 return '<div style="display:flex;align-items:flex-start;gap:14px;margin:10px 0">'+tile(first)+'<div style="padding-left:10px;border-left:1px solid #bda284">'+after.split(' / ').map(l=>'<div style="display:flex">'+l.split('-').map(tile).join('')+'</div>').join('')+'</div></div>'
}

function head16(){
 const rows=sixteenth.cases16,groups=[...new Set(rows.map(r=>r[1]))]
 return '<h2>许王志三处“知院”与萧志动词</h2><p>万彬　第十六版　·　<a href="paper/xiao-xiaozhong.pdf#page=130">论文第130–139页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method16+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames16','逐框复核')+link('proof16',sixteenth.witness16.length+'条对勘')+link('sixteenth.suffix','校读三碑')+link('sixteenth.boundary','跨行重文')+link('sixteenth.sources','知院三例')+link('sixteenth.cases','21项校记')+'</div>'+
 '<h3 id="sixteenSuffix">四种写法，哪几种有碑文可查</h3>'+strip(range('K11.14-19'))+
 '<p>第三至五格拟比仲志 17.11 的 060-261-051-122，试读 <b>bai-l-ha-ai</b>。060与061能否通用、末字能否承两形，分别待证。</p>'+
 '<p>下图标出供检验的一种切法。点原字可查字谱。</p><div style="display:flex;gap:6px;margin:.75em 0"><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">高样</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18B4D" title="U+18B4D"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:21.739140% 15.789474%"></i>060</a></div></div><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">直足川</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18C44" title="U+18C44"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:52.173914% 68.421053%"></i>261</a></div></div><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">人盖山脚</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18B42" title="U+18B42"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:78.260870% 10.526316%"></i>051</a><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18C90" title="U+18C90"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:69.565217% 84.210526%"></i>122</a></div></div></div>'+
 '<div class="gallery cases6">'+[['061-261-051-123','敌鲁原拓有五形','原拓第二排右侧有189，四形只见于短转写。','P01'],['061-261-051-189-122','未见完整字块','胡志7.28虽有同尾，开头却作150-122。','P06'],['061-261-051-189-123','敌鲁38.17','旧释解职。后面紧接另一字块，不能径移入萧志。','P01'],['060-261-051-122','仲17.11','仲志的整块可读，萧志三字的比附仍是假设。','P10']].map(r=>'<div class="card"><b>'+r[0]+'</b><p>'+r[1]+'</p><p>'+r[2]+'　'+ref16(r[3])+'</p></div>').join('')+'</div>'+
 '<h3 id="sixteenSources">知字下的三种写法</h3><p>许王志三处都先写087。下块第一排都是226-251，以下各异。排间用斜线，块间用竖线。下图为原字示意，点字可查谱。　'+ref16('C01')+'　'+ref16('C02')+'</p>'+
 '<div class="gallery cases6">'+[['24.11–12','087 ｜ 226-251','知院，下接都统'],['25.6–7','087 ｜ 226-251 / □-098','下排左侧残损，右形见098索引'],['17.34–35','087 ｜ 226-251 / 061-261 / 051-098','前两形有独用例，后四形词界待考']].map(r=>'<div class="card"><b>许 '+r[0]+'</b>'+showXu16(r[1])+'<p>'+r[1]+'</p><p>'+r[2]+'</p></div>').join('')+'</div>'+
 '<p>“教”的四种收尾之外另有098-151。印牌司四形分两排，单看列款不能定词界。　<a href="data/coords16.tsv">图版坐标</a>　<a href="data/places16.tsv">跨块检索</a>　<a href="data/errata16.tsv">字表校记</a></p>'+
 '<p>宣懿册十九行首块有122、123两录。改从清氏十九行的123，撤去同篇后，44例原有的两处独中皆失。　'+ref16('C10')+'　<a href="data/result16.tsv">分案复算</a></p>'+
 '<h3 id="sixteenBoundary">第四行与第七行末至第八行</h3>'+strip(range('K04.12-17'))+strip([...range('K07.30-30'),...range('K08.01-05')])+
 '<p>十五校据初编异号撤下两字，今据爱排恢复五形平行，前一形另核。框内墨迹及音义分记。　'+ref16('B01')+'　'+ref16('C06')+'　<a href="data/test16.tsv">九组检验</a></p>'+
 '<h3 id="sixteenCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('sixteenth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases16.tsv">逐项校记</a>　<a href="data/small16.tsv">小字修订</a>　<a href="data/gloss16.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card16).join('')+'</div>'
}
function frame16(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+gap16(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames15.'+r[0],'对照十五校')+'　'+to16(r[0])+'</p>'
}

function grid16(page){
 const f=page==='frames16',rows=f?sixteenth.review16:sixteenth.witness16
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['字表','教','汉儿','印牌','许','智先','宣懿','礼','189','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十六校图框 · 28 格</h2><p>上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method16+'</p>':'<h2>十六校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness16.tsv">对勘表</a>　<a href="data/sources16.tsv">书目</a>　'+method16+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open16.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof16')+r[0]+'" data-basis="'+basis+'">'+(f?frame16(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card16(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=sixteenth.witness16.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref16(w[0]))
 return '<div class="card" id="case16'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to16(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more16(k){
 const f=sixteenth.review16.find(r=>r[0]===k),seg=sixteenth.reading16.find(r=>at(r[0],k))
 const cases=sixteenth.cases16.filter(r=>at(r[0],k)),refs=sixteenth.witness16.filter(r=>at(r[1],k))
 const gloss=sixteenth.gloss16.find(r=>r[0]===k)
 return '<div class="study"><h3>十六校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames16.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.16','K16.16','K13.14'].includes(k)?'<p>'+link('sixteenth.boundary','遮字与分界')+'</p>':'')+
 (refs.length?'<details><summary>十六校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
