'use strict'
const open17=new Set(seventeenth.review17.map(r=>r[0]))
const prev17=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading16')
const ref17=id=>link('proof17.'+id,id)
const to17=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method17='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/seventeenth.md">证据与复算</a>'
const gap17=(k)=>'<img class="plots11" width="640" height="217" style="width:100%;height:auto;aspect-ratio:640/217" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function group17(words){
 const index=seventeenth.ids17
 return '<div style="display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap;margin:12px 0">'+words.split(' ').map(w=>{
  const chars=w.split('-')
  return '<div style="display:grid;grid-template-columns:repeat('+Math.min(2,chars.length)+',34px)">'+chars.map((x,i)=>{
   const u=index[x],j=parseInt(u.slice(2),16)-0x18b00
   return '<a aria-label="小字 '+x+'" href="atlas/index.html#'+u+'" style="text-align:center;font:11px monospace;'+(i>0&&i===chars.length-1&&i%2===0?"grid-column:1 / -1;justify-self:center":"")+'"><i style="display:block;width:32px;height:32px;background:url(assets/small.png) '+(j%24*100/23)+'% '+(Math.floor(j/24)*100/19)+'% / 2400% 2000%"></i>'+x+'</a>'
  }).join('')+'</div>'
 }).join('')+'</div>'
}
function head17(){
 const rows=seventeenth.cases17,groups=[...new Set(rows.map(r=>r[1]))]
 const notes=x=>x.split(' ').map(ref17).join('　')
 return '<h2>萧家五房与两次纪日</h2><p>万彬　第十七版　·　<a href="paper/xiao-xiaozhong.pdf#page=140">论文第140–149页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method17+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('seventeenth.boundary','六段串讲')+link('seventeenth.sources','世系与年表')+link('seventeenth.suffix','妻墓与动词')+link('seventeenth.cases','21项校记')+link('proof17',seventeenth.witness17.length+'条对勘')+link('frames17','图框旧校')+'</div>'+
 '<p>汉盖记葬讫，志石两次写同一天。先把这一天从卒日里分出来，再沿五房子女的名字回读第八、十一、十二行。两处年号暂以大安为先。六段可交代前后文，字音、词义仍有空缺。</p>'+
 '<h3 id="seventeenBoundary">从首妻到石婆</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card"><b>'+link('seventeenth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="seventeenSources">五房三男四女</h3><p>展开各房查汉盖、志石及异读。白哥单列，未增计一房。　<a href="data/family17.tsv">家系表</a></p>'+
 seventeenth.family17.map(r=>'<details style="border-top:1px solid #ddd4c3;padding:9px 0"><summary style="cursor:pointer"><b>'+r[0]+'　'+r[1]+'</b>　'+r[2]+'</summary><p>志盖 '+r[3]+'　'+anchors(r[4])+'</p><p>'+r[5]+'　'+notes(r[6])+'</p></details>').join('')+
 '<h3>把第十行放回年表</h3><p>前七次纪日若按发生先后写，二年与三年取大安最顺。但第十六行已经回叙。下表按事件列，咸雍备考。　<a href="data/life17.tsv">年表</a>　<a href="data/checkday17.tsv">前月朔反算</a></p>'+
 '<details><summary style="cursor:pointer">查四种系年的次序差异</summary><p>每一处先写而后发生的记录与较早发生却后写的记录配成一对。数字是这样的对数，不是概率。</p>'+
 seventeenth.orders17.filter((r,i)=>!(i%2)).map((r,j)=>'<p><b>'+r[1]+'、'+r[2]+'</b>　第四至十一行 '+r[3]+' 对　·　接读十六、十七行 '+seventeenth.orders17[2*j+1][3]+' 对</p>').join('')+'<a href="data/orders17.tsv">逐对核查</a></details>'+
 '<div class="gallery cases6">'+seventeenth.life17.map(r=>'<div class="card"><b>'+r[1]+'</b><p>'+r[2]+'　'+r[3]+'</p><p class="hint">'+r[4]+'　'+notes(r[5])+'</p></div>').join('')+'</div>'+
 '<h3 id="seventeenSuffix">第十一行的动作能否接到下一行</h3>'+strip(range('K11.13-19'))+
 '<p>高样、直足川、人盖山脚三格试比 060-261-051-122。若 <b>bai-l-ha-ai</b> 表示使留并连接后文，受事在哪里，时於以后哪一词是主句谓语？方、土二字和十二行十至十四各是待验位置。　'+ref17('G01')+'　'+ref17('G09')+'</p>'+
 '<div class="gallery cases6"><div class="card"><b>详稳志石 33.35–37</b>'+group17('241-033-222-140 133-018 222-261-372-262')+'夫人之　墓　启候选　'+ref17('G05')+'</div><div class="card"><b>详稳盖 45.8–10</b>'+group17('241-033-222-140 189-184-222 251-084')+'夫人之　未定　墓　'+ref17('G03')+'</div><div class="card"><b>迪烈 27.35–38</b>'+group17('021-247-140 189-184-222 251-084 222-261-372-262')+'妻之　未定　墓　启候选　'+ref17('G04')+'</div></div>'+
 '<p>小字点图查原字号。两种墓称可以跟同一动词，启字还见于其他位置。回读萧志首妻名下四形，先查所领的人或物，暂不填“启墓”。</p>'+
 '<h3>药师奴的名字从哪里起</h3>'+strip(range('K14.08-11'))+strip(range('K14.17-22'))+group17('020-161-131 180 251-131 028-189-069-205 372-366-020')+
 '<p>本志一名前承子，另一处后接之妻。《迪烈》三十一行上列五块，依卢、周读药师奴三块为一名。婚句相合，尚不足合并两人。　'+ref17('B01')+'　'+ref17('B03')+'</p>'+
 '<h3 id="seventeenCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('seventeenth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases17.tsv">逐项校记</a>　<a href="data/errata17.tsv">校误与存异</a>　<a href="data/small17.tsv">小字修订</a>　<a href="data/gloss17.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card17).join('')+'</div>'
}

function frame17(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+gap17(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames16.'+r[0],'对照十六校')+'　'+to17(r[0])+'</p>'
}

function grid17(page){
 const f=page==='frames17',rows=f?seventeenth.review17:seventeenth.witness17
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['首妻','妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','189','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十六校沿用图框 · 28 格</h2><p>本校沿用上版图框和裁幅，仅重审句义。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method17+'</p>':'<h2>十七校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness17.tsv">对勘表</a>　<a href="data/sources17.tsv">书目</a>　'+method17+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open17.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof17')+r[0]+'" data-basis="'+basis+'">'+(f?frame17(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card17(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=seventeenth.witness17.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref17(w[0]))
 return '<div class="card" id="case17'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to17(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more17(k){
 const f=seventeenth.review17.find(r=>r[0]===k),seg=seventeenth.reading17.find(r=>at(r[0],k))
 const cases=seventeenth.cases17.filter(r=>at(r[0],k)),refs=seventeenth.witness17.filter(r=>at(r[1],k))
 const gloss=seventeenth.gloss17.find(r=>r[0]===k)
 return '<div class="study"><h3>十七校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames17.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14'].includes(k)?'<p>'+link('seventeenth.boundary','六段串讲')+'</p>':'')+
 (refs.length?'<details><summary>十七校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
