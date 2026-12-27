'use strict'
const open19=new Set(nineteenth.review19.map(r=>r[0]))
const prev19=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading18')
const ref19=id=>link('proof19.'+id,id)
const to19=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method19='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/nineteenth.md">证据与复算</a>'
const gap19=(k)=>'<img class="plots11" width="640" height="219" style="width:100%;height:auto;aspect-ratio:640/219" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function group19(words){
 const index=nineteenth.ids19
 return '<div style="display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap;margin:12px 0">'+words.split(' ').map(w=>{
  const chars=w.split('-')
  return '<div style="display:grid;grid-template-columns:repeat('+Math.min(2,chars.length)+',34px)">'+chars.map((x,i)=>{
   const u=index[x],j=parseInt(u.slice(2),16)-0x18b00
   return '<a aria-label="小字 '+x+'" href="atlas/index.html#'+u+'" style="text-align:center;font:11px monospace;'+(i>0&&i===chars.length-1&&i%2===0?"grid-column:1 / -1;justify-self:center":"")+'"><i style="display:block;width:32px;height:32px;background:url(assets/small.png) '+(j%24*100/23)+'% '+(Math.floor(j/24)*100/19)+'% / 2400% 2000%"></i>'+x+'</a>'
  }).join('')+'</div>'
 }).join('')+'</div>'
}
function head19(){
 const rows=nineteenth.cases19,groups=[...new Set(rows.map(r=>r[1]))]
 const witness=nineteenth.witness19, glyphs=group19
 const ex=(title,words,body,id)=>'<div class="card"><b>'+title+'</b>'+glyphs(words)+'<p>'+body+'　'+ref19(id)+'</p></div>'
 const item=(k,title,note,id)=>'<div class="card"><b>'+title+'</b>'+strip(range(k))+'<p>'+anchors(k)+'　'+note+'　'+ref19(id)+'</p></div>'
 return '<h2>从永福陵回读萧志的“四”</h2><p>万彬　第十九版　·　<a href="paper/xiao-xiaozhong.pdf#page=160">论文第160–169页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method19+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('nineteenth.suffix','寻找谓语')+link('nineteenth.sources','四指谁')+link('nineteenth.boundary','六段再读')+link('nineteenth.cases','21项校记')+link('proof19',witness.length+'条对勘')+link('frames19','28格图框')+'</div>'+
 '<h3 id="nineteenSuffix">陵名之后，礼字之前</h3><p>道宗、宣懿哀册同记壬子迁座永福陵。合校迪烈志，贴礼的一块都以051接290，中间可有189。再往前一块，用字各异。'+ref19('E10')+'</p>'+
 '<div class="gallery cases6">'+
 ex('道宗　掩、闭两注所在','171-051-123 186-149-051-189-290','第六行。永福陵以下，闭候选在礼字前。','E09')+
 ex('宣懿　陵名与下一行连读','053-196-356 139-174-051-189-290','第五行末已有一块可讲葬，第六行首再见139-174。','G03')+
 ex('迪烈　两块都能换','186-149-051-122 139-174-051-290','前一块收122，后一块少189。三例都还要往下读礼、也。','G04')+
 ex('收尾也要看前项','218 283-080-372-152','后一块另见于五处叹辞。列内检出九处，紧接礼者仅两处。','G06')+'</div>'+
 '<div class="gallery cases6">'+item('K12.09-15','从四至大妻','先查第10至12位的动作。弟样下笔入下一格，分写与共笔两案并存。','E12')+
 item('K11.14-19','从方土至详日','仲恭本060-261-051-122。使留、使止是比较式的词义，不能由末三形补作停柩。','E14')+'</div>'+
 '<h3 id="nineteenSources">同是四人，换了谁</h3><p>前四房在名册中妻称末二格同号。若数有出者，第四房郑家女换成第五房苏哥。若数第三房子女，药师奴在内。若数四女，须换入石婆。　'+ref19('E01')+'　<a href="data/fours19.tsv">五种取舍</a>　<a href="data/titles19.tsv">十二处称谓比形</a></p>'+
 '<details><summary>查阅54处小字录文及两侧原号</summary><p>仅取列内邻块。宣懿第五、六行相接处另据清氏540至541页。　<a href="data/syntax19.tsv">逐列下载</a></p>'+nineteenth.syntax19.map(r=>'<div style="border-top:1px solid #ddd4c3;padding:.5em;overflow-wrap:anywhere"><b>'+r[0]+'　'+r[1]+'</b><br>'+r[2]+'　<mark>'+r[3]+'</mark>　'+r[4]+'</div>').join('')+'</details>'+
 '<h3 id="nineteenBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card"><b>'+link('nineteenth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="nineteenCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('nineteenth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases19.tsv">逐项校记</a>　<a href="data/errata19.tsv">校误与存异</a>　<a href="data/small19.tsv">小字修订</a>　<a href="data/gloss19.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card19).join('')+'</div>'
}

function neighbours19(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame19(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours19(r[0])+gap19(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames18.'+r[0],'对照十八校')+'　'+to19(r[0])+'</p>'
}

function grid19(page){
 const f=page==='frames19',rows=f?nineteenth.review19:nineteenth.witness19
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['四','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','199','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十九校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。可展开相邻字，另查旧测线。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method19+'</p>':'<h2>十九校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness19.tsv">对勘表</a>　<a href="data/sources19.tsv">书目</a>　'+method19+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open19.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof19')+r[0]+'" data-basis="'+basis+'">'+(f?frame19(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card19(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=nineteenth.witness19.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref19(w[0]))
 return '<div class="card" id="case19'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to19(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more19(k){
 const f=nineteenth.review19.find(r=>r[0]===k),seg=nineteenth.reading19.find(r=>at(r[0],k))
 const cases=nineteenth.cases19.filter(r=>at(r[0],k)),refs=nineteenth.witness19.filter(r=>at(r[1],k))
 const gloss=nineteenth.gloss19.find(r=>r[0]===k)
 return '<div class="study"><h3>十九校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames19.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('nineteenth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>十九校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
