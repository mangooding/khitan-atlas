'use strict'
const open18=new Set(eighteenth.review18.map(r=>r[0]))
const prev18=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading17')
const ref18=id=>link('proof18.'+id,id)
const to18=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method18='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/eighteenth.md">证据与复算</a>'
const gap18=(k)=>'<img class="plots11" width="640" height="218" style="width:100%;height:auto;aspect-ratio:640/218" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function group18(words){
 const index=eighteenth.ids18
 return '<div style="display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap;margin:12px 0">'+words.split(' ').map(w=>{
  const chars=w.split('-')
  return '<div style="display:grid;grid-template-columns:repeat('+Math.min(2,chars.length)+',34px)">'+chars.map((x,i)=>{
   const u=index[x],j=parseInt(u.slice(2),16)-0x18b00
   return '<a aria-label="小字 '+x+'" href="atlas/index.html#'+u+'" style="text-align:center;font:11px monospace;'+(i>0&&i===chars.length-1&&i%2===0?"grid-column:1 / -1;justify-self:center":"")+'"><i style="display:block;width:32px;height:32px;background:url(assets/small.png) '+(j%24*100/23)+'% '+(Math.floor(j/24)*100/19)+'% / 2400% 2000%"></i>'+x+'</a>'
  }).join('')+'</div>'
 }).join('')+'</div>'
}
function head18(){
 const rows=eighteenth.cases18,groups=[...new Set(rows.map(r=>r[1]))]
 const witness=eighteenth.witness18, glyphs=group18
 const ex=(title,words,body,id)=>'<div class="card"><b>'+title+'</b>'+glyphs(words)+'<p>'+body+'　'+ref18(id)+'</p></div>'
 const item=(k,title,note,id)=>'<div class="card"><b>'+title+'</b>'+strip(range(k))+'<p>'+anchors(k)+'　'+note+'　'+ref18(id)+'</p></div>'
 return '<h2>“四”前后，哪一件事说完了</h2><p>万彬　第十八版　·　<a href="paper/xiao-xiaozhong.pdf#page=150">论文第150–159页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method18+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('eighteenth.suffix','寻找谓语')+link('eighteenth.sources','五房七子女')+link('eighteenth.boundary','六段再读')+link('eighteenth.cases','21项校记')+link('proof18',witness.length+'条对勘')+link('frames18','28格复核')+'</div>'+
 '<p>第十二行的下半已经讲到郑哥一家。往前读，最先遇到的难题是一个“四”。若说它数人，数的是谁？若说葬礼到妻称前才写完，哪个字讲了下葬？</p>'+
 '<div class="gallery cases6">'+item('K12.03-09','时於之后','四前的称谓检验只排除了原样重写。','E04')+item('K12.10-14','动作可能在这里','先查动作后还有礼名或结语的读法。','E21')+item('K12.15-21','名册自大妻起','之子后接郑哥，再记其妻儿。','E13')+'</div>'+
 '<h3 id="eighteenSuffix">把甫读到的名字暂时遮去</h3><p>若把“四”接给后文，勿样以下须有可数的名物。若让它收句，上文应有可供计数的对象。若在第十至十四位寻动作，末两位还可能另有所属。汉盖“葬讫”没有标出哪一种读法。　'+ref18('E17')+'</p>'+
 '<div class="gallery cases6">'+ex('迪烈 28.8–11','186-149-051-122 139-174-051-290 218 283-080-372-152','闭或赐候选　力冬起一块　礼　也','E21')+ex('宣懿 7.1–3','139-174-051-189-290 218 283-080-372-152','礼前多189。点形可查释义与异读。','E15')+ex('迪烈 37.39 · 宣懿 29.3','139-174-311-222','后文再一次用同形。续婚、安息两解都须核上下文。','E16')+'</div>'+
 '<p>《胡睹堇》在日期和掩蔽之间列妻儿，吴氏解释为参加葬礼的人。《萧敌鲁》一处写合闭后尚余两块，另一处直接转入日期。　'+ref18('G01')+'　'+ref18('G04')+'</p>'+
 '<details open><summary style="cursor:pointer"><b>回读第十一行　谁使什么留下</b></summary>'+strip(range('K11.13-19'))+glyphs('060-261-051-122 061-254-051-122')+'<p>高样、直足川、人盖山脚试比 060-261-051-122，即 bai-l-ha-ai。使留、使止取261一系。带254的殡例另列。方、土尚不能确认为受事，下一行的主句也只找到候选区。　'+ref18('E10')+'　'+ref18('E18')+'</p></details>'+
 '<h3 id="eighteenSources">五房七子女，哪一种计数有原句</h3><div class="gallery cases6">'+eighteenth.houses18.map(r=>'<div class="card"><b>第'+r[0]+'房　'+r[4]+'</b><p>'+r[1]+'　男 '+r[2]+'　女 '+r[3]+'</p>'+anchors(r[5])+'<p>'+r[6]+'</p></div>').join('')+ex('高氏 10 · 四作谓语','311-168 311-151-290 369','四之前已有子女称谓，以下列长者。','E05')+'</div>'+
 '<p>全家有女四人，有出者四房，第三房有儿女四人。汉盖第五行只在第三房点出“儿女四”。　<a href="data/sums18.tsv">逐项核算</a>　<a href="data/seats18.tsv">四前移位检验</a>　'+link('seventeenth.sources','底本世系与两次纪日')+'</p>'+
 '<details><summary style="cursor:pointer">逐列查看小字原号及前后四块</summary><p>据八份定本。列内取例，残号照存。　<a href="data/syntax18.tsv">下载41处</a></p>'+eighteenth.syntax18.map(r=>'<div style="border-top:1px solid #ddd4c3;padding:.5em;overflow-wrap:anywhere"><b>'+r[0]+'　'+r[1]+'</b>　'+r[5]+'<br>'+r[2]+'　<mark>'+r[3]+'</mark>　'+r[4]+'</div>').join('')+'</details>'+
 '<h3 id="eighteenBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card"><b>'+link('eighteenth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="eighteenCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('eighteenth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases18.tsv">逐项校记</a>　<a href="data/errata18.tsv">校误与存异</a>　<a href="data/small18.tsv">小字修订</a>　<a href="data/gloss18.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card18).join('')+'</div>'
}
function neighbours18(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame18(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours18(r[0])+gap18(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames17.'+r[0],'对照十七校')+'　'+to18(r[0])+'</p>'
}

function grid18(page){
 const f=page==='frames18',rows=f?eighteenth.review18:eighteenth.witness18
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['四','礼','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','189','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十八校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。可展开相邻字，另查旧测线。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method18+'</p>':'<h2>十八校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness18.tsv">对勘表</a>　<a href="data/sources18.tsv">书目</a>　'+method18+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open18.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof18')+r[0]+'" data-basis="'+basis+'">'+(f?frame18(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card18(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=eighteenth.witness18.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref18(w[0]))
 return '<div class="card" id="case18'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to18(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more18(k){
 const f=eighteenth.review18.find(r=>r[0]===k),seg=eighteenth.reading18.find(r=>at(r[0],k))
 const cases=eighteenth.cases18.filter(r=>at(r[0],k)),refs=eighteenth.witness18.filter(r=>at(r[1],k))
 const gloss=eighteenth.gloss18.find(r=>r[0]===k)
 return '<div class="study"><h3>十八校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames18.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('eighteenth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>十八校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
