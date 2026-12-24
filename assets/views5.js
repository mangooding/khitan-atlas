const V=fifth

function head5(){
 const seg=(t,c)=>'<p class="cap4">'+t+'　'+anchors(c)+'</p>'+strip(c.split(' ').flatMap(range))
 return '<h2>同一块碑，两种次序</h2><p>万彬　第五版　·　<a href="atlas/index.html">契丹大小字谱</a>　<a href="paper/xiao-xiaozhong.pdf#page=30">论文第30页起</a>　<a href="data/fifth.md">资料与凡例</a></p>'+
 '<p>小字《耶律详稳墓志》两次写四个男孩，一次先说孩子，一次先说男性。两次末尾都是带点的四。吴英喆、Janhunen 已指出两处互换。下面按校本原字序横列，用间距标词块，点击看单字。字块内的方位没有复原。</p>'+
 kss5('14.28–30',['b.hu.án','ai.d','FOUR°'])+kss5('19.15–17',['ai.d','b.hu.án','FOUR°'])+
 seg('萧志郑哥支','K12.28-31')+seg('何乃支','K13.24-27')+seg('女与孩子候选','K15.28-30')+
 '<p>两处长式可试分作“诸男｜孩子”。短式的末两形也相近，不能只凭末两形判定性别。'+link('proof5','核对 G01 至 G08')+'。</p>'+
 '<h3>排行的末字</h3>'+kss5('敌鲁 16.3　次妻前',['ci.ur.én'])+kss5('敌鲁 16.12　次子前',['ci.ur.er'])+
 seg('大字同为妻次','K13.08-11 K07.01-04 K14.30-33')+
 '<p>小字排行两次共用前两形，末形随对象而变。大字前项可换，后接妻称。两套写法有可比的切分，不能照抄读音。</p>'+
 '<h3>从某地与在某地</h3>'+seg('山后接西','K05.20-26')+seg('寺、列后接北候选','K06.04-07')+
 '<p>準志第十九行把寺样和列样合注为从，给两处起点语提供了旁证。此样一组内部有四个字位，男后两形在两幅刊图中的相似度反而最低。详见 '+link('proof5','C08、G14、G17')+'。</p>'+
 '<h3>两处平行句</h3>'+seg('甲','K04.07-17')+seg('乙','K07.25-30 K08.01-05')+
 '<p>第七行百形可与木牍点记核对。第四行的对应字缺外横。逐像素移动第四行的分界，47种切法没有一次把第四、五位排在相邻差异之首。</p>'+
 '<div class="gallery">'+V.cases5.map(r=>'<div class="card">'+link(r[0],glyph(r[0])+' '+r[0])+'　'+r[1]+' · '+r[2]+'<p>'+r[4]+'</p>'+comparisons5(r)+'</div>').join('')+'</div>'+
 '<p>'+link('frames5','四十五格复核')+'　'+link('proof5','三十二条对勘')+'　'+link('reading','全志分段连读')+'</p>'
}
function kss5(label,words){
 return '<div class="kss5">'+label+words.map(word=>{
  const r=V.codes5.find(x=>x[0]===word)
  return '<span>'+r[1].split(' ').map(k=>{
   const i=parseInt(k.slice(2),16)-0x18B00
   return '<a href="atlas/index.html#'+k+'" title="'+k+'" aria-label="'+k+'" style="background-position:'+(i%24)*100/23+'% '+Math.floor(i/24)*100/19+'%"></a>'
  }).join('')+'<small>'+word+'</small></span>'
 }).join('')+'</div>'
}
function comparisons5(r){
 return '<p class="hint">比形含排除项　'+r[3].split(' ').map(n=>'<a href="atlas/index.html#N'+n+'">N'+n+'</a>').join('　')+'　'+r[5]+'</p>'
}
function frame5(r){
 const ls=V.edges5.filter(t=>t[0]===r[0]&&t[3]==='96')
 return '<p><b>'+r[1]+'</b>　'+r[2]+'</p><p class="hint">中央96列跨线数　'+['Y57','N25'].map(s=>s+' '+ls.filter(t=>t[1]===s).map(t=>t[2]+t[5]).join('、')).join('　')+'</p>'
}
function more5(k){
 const f=V.review5.find(r=>r[0]===k),c=V.cases5.find(r=>r[0]===k),l=V.witness5.filter(r=>at(r[1],k))
 return '<div class="study"><h3><a href="atlas/index.html#'+k+'">查字谱 · '+k+' ↗</a></h3>'+
 (f?frame5(f):'')+(c?'<p><b>'+c[2]+'</b>　'+c[4]+'</p>'+comparisons5(c):'')+(l.length?'<details><summary>五校证据 · '+l.length+' 条</summary>'+l.map(evidence).join('')+'</details>':'')+'</div>'
}
function grid5(p){
 const f=p==='frames5',rs=f?V.review5:V.witness5,options=f?['试线','石缘','缺笔','粘连']:['大字与木牍','亲属与语法','详稳','敌鲁','男','寺','排行']
 return '<h2>'+(f?'四十五格再校':'大字、小字与木牍')+'</h2><p>'+(f?'红标原界，青标四校试线。中央96列中，上下相邻两行同时着黑的列数越大，直切越可能割断墨迹。墨迹包括残损、石缘和邻笔。试线只在上格底边统计。<a href="data/edges5.tsv">下载三种宽度量值</a>':'按 C、G 编号核对书证。每条列出观察和限度，所引他碑的作者与页次见 <a href="data/sources5.tsv">补充书目</a> 及 <a href="data/sources4.tsv">四校书目</a>。')+'　<a href="data/'+(f?'review5':'witness5')+'.tsv">下载校记</a></p>'+
 '<div class="bar"><div><select id="basis" aria-label="限定范围">'+['全部',...options].map(s=>'<option>'+s+'</option>').join('')+'</select> <input id="filter" type="search" aria-label="搜索" placeholder="编号、字位或关键词"></div><b id="count"></b></div><div id="results" class="gallery">'+rs.map(r=>{
 const basis=f?(['缺笔','粘连','石缘'].includes(r[1])?r[1]:'试线'):(r[0][0]==='C'?'大字与木牍':'亲属与语法')+r.slice(2,5).join(' ')
 return '<div class="card" data-basis="'+basis.replaceAll('"','&quot;')+'">'+(f?'<b>'+link(r[0])+'</b>'+band4(r[0])+frame5(r):'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
