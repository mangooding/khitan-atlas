'use strict'
const open13=new Set(thirteenth.review13.map(r=>r[0]))
const prev13=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading12')
const ref13=id=>link('proof13.'+id,id)
const to13=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method13='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/thirteenth.md">证据与复算</a>'
const gap13=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function head13(){
 const rows=thirteenth.cases13,groups=[...new Set(rows.map(r=>r[1]))]
 return '<h2>高、川与人盖山脚</h2><p>万彬　第十三版　·　<a href="paper/xiao-xiaozhong.pdf#page=100">论文第100–109页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method13+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames13','复核28框')+link('proof13',thirteenth.witness13.length+'条对勘')+link('thirteenth.suffix','三字如何分')+link('thirteenth.boundary','合遮两三字')+link('thirteenth.sources','校字表')+link('thirteenth.cases','21项校记')+'</div>'+
 '<h3 id="thirteenSuffix">三枚大字，四枚小字原字</h3>'+strip(range('K11.14-19'))+
 '<p>看第三至五格。《萧仲恭墓志》17.11 记作 060-261-051-122。若将高样比作 <a href="atlas/index.html#U+18B4D">060</a>（与 <a href="atlas/index.html#U+18B4E">061</a> 通），川样比作 261，余下的 051 和 122 就都落在末字。为何这样切？</p>'+
 '<p>丙案的对读如下。点原字可查字谱。</p><div style="display:flex;gap:6px;margin:.75em 0"><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">高样</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18B4D" title="U+18B4D"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:21.739130% 15.789474%"></i>060</a></div></div><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">直足川</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18C44" title="U+18C44"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:52.173913% 68.421053%"></i>261</a></div></div><div style="background:#eeeee6;flex:1;text-align:center;padding:5px 0"><b style="font-size:.9em">人盖山脚</b><div style="display:flex;justify-content:center;gap:4px;margin-top:4px"><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18B42" title="U+18B42"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:78.260870% 10.526316%"></i>051</a><a style="text-align:center;text-decoration:none;font-size:.92em;font-family:monospace" href="atlas/index.html#U+18C90" title="U+18C90"><i aria-hidden="true" style="display:block;width:40px;height:40px;background-size:2400% 2000%;background-image:url(assets/small.png);background-position:69.565217% 84.210526%"></i>122</a></div></div></div>'+
 '<div class="cases6 gallery">'+[["甲","060-261｜051｜122","首字多担一原字，与朝、人名的首形相抵。","C04"],["乙","060｜261-051｜122","川要兼取051，特邻的中间一形不支持。","C05"],["丙","060｜261｜051-122","若撰与使撰共首，又许特邻一组的换件，丙式最合。","C08"]].map(r=>'<div class="card"><b>'+r[0]+'　'+r[1]+'</b><p>'+r[2]+'　'+ref13(r[3])+'</p></div>').join('')+'</div>'+
 '<p>比音暂作 bai-l-ha-ai，疑为使留、使止一类动词的连接式。若不许080与261在指定位置替换，则无解。末尾另有051-290一案，底本仍标未译。　'+ref13('C10')+'　'+ref13('P05')+'　<a href="data/fit13.tsv">逐案检验</a>　<a href="data/endings13.tsv">同干换尾</a></p>'+
 '<h3 id="thirteenBoundary">第八行的两次误补</h3>'+strip(range('K08.14-18'))+'<p>先遮15、16两位，再多遮一位。两次都能从别行拼出唯一的一条字串，开头却从伸足川变为G021。第十一行后三字合遮无解。　'+ref13('C02')+'　<a href="data/runs13.tsv">合遮逐例</a>　<a href="data/width13.tsv">分界测量</a></p>'+
 '<h3 id="thirteenSources">查一处转写</h3><p>迪烈志第六行与第二十四行同形，凯恩一处写 ha.ar，另一处写 ha.ai。按印形拟统一，仍需原拓确认。　'+ref13('C11')+'　<a href="data/errata13.tsv">校记与存异</a>　<a href="data/small13.tsv">小字补注</a>　<a href="data/gloss13.tsv">大字补注</a></p>'+
 '<h3 id="thirteenCases">四个悬置位、十一处空框与六段未译文</h3><div class="jump">'+rows.map(r=>link('thirteenth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases13.tsv">下载逐项校记</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card13).join('')+'</div>'
}
function frame13(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+gap13(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames12.'+r[0],'对照十二校')+'　'+to13(r[0])+'</p>'
}

function grid13(page){
 const f=page==='frames13',rows=f?thirteenth.review13:thirteenth.witness13
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['字表','使撰','051','仲','061','261','迪烈','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十三校图框 · 28 格</h2><p>上、下两边各试一条从左到右的通路。所列数字为最多能容纳的奇数像素高度。图中沿用十一校所画试线，数字依十二校取窗分别实测。　<a href="data/width13.tsv">原表</a>　'+method13+'</p>':'<h2>十三校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness13.tsv">对勘表</a>　<a href="data/sources13.tsv">书目</a>　'+method13+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open13.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof13')+r[0]+'" data-basis="'+basis+'">'+(f?frame13(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card13(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=thirteenth.witness13.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref13(w[0]))
 return '<div class="card" id="case13'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to13(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more13(k){
 const f=thirteenth.review13.find(r=>r[0]===k),seg=thirteenth.reading13.find(r=>at(r[0],k))
 const cases=thirteenth.cases13.filter(r=>at(r[0],k)),refs=thirteenth.witness13.filter(r=>at(r[1],k))
 const gloss=thirteenth.gloss13.find(r=>r[0]===k)
 return '<div class="study"><h3>十三校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames13.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.15','K16.16','K13.14'].includes(k)?'<p>'+link('thirteenth.boundary','遮字与分界')+'</p>':'')+
 (refs.length?'<details><summary>十三校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
