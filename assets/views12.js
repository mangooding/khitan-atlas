'use strict'
const open12=new Set(twelfth.review12.map(r=>r[0]))
const prev12=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading11')
const ref12=id=>link('proof12.'+id,id)
const to12=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method12='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twelfth.md">证据与复算</a>'
const gap12=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function head12(){
 const rows=twelfth.cases12,groups=[...new Set(rows.map(r=>r[1]))]
 return '<h2>仲志第十七行的四个原字</h2><p>万彬　第十二版　·　<a href="paper/xiao-xiaozhong.pdf#page=90">论文第90–99页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method12+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames12','逐格复核')+link('proof12',twelfth.witness12.length+'条对勘')+link('twelfth.suffix','十一行动词')+link('twelfth.boundary','遮字与笔界')+link('twelfth.sources','勘误')+link('twelfth.cases','21项校记')+'</div>'+
 '<h3 id="twelveSuffix">分号查字，并号读词</h3>'+strip(range('K11.14-19'))+
 '<p><a href="atlas/index.html#U+18B4D">查060</a>　<a href="atlas/index.html#U+18B4E">查061</a>　上图为萧志第十一行第十四至十九位。第三至第五格曾试比 061-261-051-122。在《萧仲恭墓志》十七行第十一块找到了 060-261-051-122。依据吴英喆、罗氏并号，两式相合。按清格尔泰等原表分查，首件仍须记 060。　'+ref12('P01')+'　'+ref12('P04')+'　<a href="data/blocks12.tsv">首件29式71例</a></p>'+
 '<div class="groups12"><div class="group12"><b>仲 17.11</b><a href="atlas/index.html#U+18B4D" title="U+18B4D"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:21.739130% 15.789474%"></i>060</a><a href="atlas/index.html#U+18C44" title="U+18C44"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:52.173913% 68.421053%"></i>261</a><a href="atlas/index.html#U+18B42" title="U+18B42"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:78.260870% 10.526316%"></i>051</a><a href="atlas/index.html#U+18C90" title="U+18C90"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:69.565217% 84.210526%"></i>122</a></div><div class="group12"><b>道 6.16</b><a href="atlas/index.html#U+18B4D" title="U+18B4D"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:21.739130% 15.789474%"></i>060</a><a href="atlas/index.html#U+18C34" title="U+18C34"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:86.956522% 63.157895%"></i>254</a><a href="atlas/index.html#U+18B42" title="U+18B42"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:78.260870% 10.526316%"></i>051</a><a href="atlas/index.html#U+18C90" title="U+18C90"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:69.565217% 84.210526%"></i>122</a></div><div class="group12"><b>仁 13.11</b><a href="atlas/index.html#U+18B4E" title="U+18B4E"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:26.086957% 15.789474%"></i>061</a><a href="atlas/index.html#U+18C34" title="U+18C34"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:86.956522% 63.157895%"></i>254</a><a href="atlas/index.html#U+18B42" title="U+18B42"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:78.260870% 10.526316%"></i>051</a><a href="atlas/index.html#U+18C90" title="U+18C90"><i aria-hidden="true" style="background-image:url(assets/small.png);background-position:69.565217% 84.210526%"></i>122</a></div></div><p class="hint">小字按字谱字形平列，点击可查单字。旧表的060与061在这里分开。原碑分块及字序见P01–06。</p><p>《道宗哀册》写徙殡，第二原字用254。仲志旧释埋葬处另在本行第二十四、二十五块。胡睹堇志的残例上排留两空，也不能补成一字。　'+ref12('P07')+'　'+ref12('P08')+'　'+ref12('C09')+'　<a href="data/hits12.tsv">八篇检索</a></p>'+
 '<h3 id="twelveBoundary">撤去可疑供例，还能补出什么</h3><p>两侧各取两个字，先撤本行，再禁用含44个待考位或28个疑框的例子。第四行的於失去供例，第十六行的月仍补中。缩短到各取一字，待考处只剩15.24能推出候选，且与底本不合。　'+ref12('C01')+'　'+ref12('C07')+'　<a href="data/score12.tsv">全部试数</a></p>'+
 '<h3 id="twelveSources">口下示和日下示</h3><p>祺志的将军、使相，前后只有一形共用。撤回十一校两字倒序的解释。準志川与之之间另有一枚面样图字。　'+ref12('B01')+'　'+ref12('B04')+'　<a href="data/errata12.tsv">十五条校记</a>　<a href="data/small12.tsv">五十条小字增补</a></p>'+
 '<h3 id="twelveCases">四个悬置位、十一处空框与六段未译文</h3><div class="jump">'+rows.map(r=>link('twelfth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases12.tsv">下载逐项校记</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card12).join('')+'</div>'
}
function frame12(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+gap12(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames11.'+r[0],'对照十一校')+'　'+to12(r[0])+'</p>'
}

function grid12(page){
 const f=page==='frames12',rows=f?twelfth.review12:twelfth.witness12
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['仲','061','261','迪烈','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十二校图框 · 28 格</h2><p>各格复查横贯上下字间的暗路。四邻只走上下左右，八邻可走斜角。负数表示要提高多少级灰度才通。A、B沿用十一校的原图和平滑图，蓝线通过，橙线经过亮点。　<a href="data/edge12.tsv">四邻和八邻</a>　<a href="data/review12.tsv">逐格复核</a></p>':
 '<h2>十二校对勘 · '+rows.length+' 条</h2><p>点位号回到萧志。　<a href="data/witness12.tsv">对勘表</a>　<a href="data/sources12.tsv">书目</a>　'+method12+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open12.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof12')+r[0]+'" data-basis="'+basis+'">'+(f?frame12(r):'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card12(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twelfth.witness12.filter(w=>positions.some(k=>at(w[1],k))).map(w=>ref12(w[0]))
 return '<div class="card" id="case12'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to12(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more12(k){
 const f=twelfth.review12.find(r=>r[0]===k),seg=twelfth.reading12.find(r=>at(r[0],k))
 const cases=twelfth.cases12.filter(r=>at(r[0],k)),refs=twelfth.witness12.filter(r=>at(r[1],k))
 const gloss=twelfth.gloss12.find(r=>r[0]===k)
 return '<div class="study"><h3>十二校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames12.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K04.29','K16.24','K13.14'].includes(k)?'<p>'+link('twelfth.boundary','遮字与分界')+'</p>':'')+
 (refs.length?'<details><summary>十二校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
