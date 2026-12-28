'use strict'
const open20=new Set(twentieth.review20.map(r=>r[0]))
const prev20=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading19')
const ref20=id=>link('proof20.'+id,id)
const to20=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method20='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentieth.md">证据与复算</a>'
const gap20=(k)=>'<img class="plots11" width="640" height="219" style="width:100%;height:auto;aspect-ratio:640/219" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function group20(words){
 const index=twentieth.ids20
 return '<div style="display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap;margin:12px 0">'+words.split(' ').map(w=>{
  const chars=w.split('-')
  return '<div style="display:grid;grid-template-columns:repeat('+Math.min(2,chars.length)+',34px)">'+chars.map((x,i)=>{
   const u=index[x],j=parseInt(u.slice(2),16)-0x18b00
   return '<a aria-label="小字 '+x+'" href="atlas/index.html#'+u+'" style="text-align:center;font:11px monospace;'+(i>0&&i===chars.length-1&&i%2===0?"grid-column:1 / -1;justify-self:center":"")+'"><i style="display:block;width:32px;height:32px;background:url(assets/small.png) '+(j%24*100/23)+'% '+(Math.floor(j/24)*100/19)+'% / 2400% 2000%"></i>'+x+'</a>'
  }).join('')+'</div>'
 }).join('')+'</div>'
}
function head20(){
 const rows=twentieth.cases20,groups=[...new Set(rows.map(r=>r[1]))]
 const witness=twentieth.witness20, glyphs=group20
 const ex=(title,words,body,id)=>'<div class="card"><b>'+title+'</b>'+glyphs(words)+'<p>'+body+'　'+ref20(id)+'</p></div>'
 const item=(k,title,note,id)=>'<div class="card"><b>'+title+'</b>'+strip(range(k))+'<p>'+anchors(k)+'　'+note+'　'+ref20(id)+'</p></div>'
 return '<h2>四与一之间，重读《萧孝忠墓志》</h2><p>万彬　第二十版　·　<a href="paper/xiao-xiaozhong.pdf#page=170">论文第170–179页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method20+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentieth.suffix','智先四形')+link('twentieth.sources','遮字复查')+link('twentieth.boundary','六段再读')+link('twentieth.cases','21项校记')+link('proof20',witness.length+'条对勘')+link('frames20','28格图框')+'</div>'+
 '<h3 id="twentySuffix">女眷四之后，才数到一</h3><p>《智先》十三行在“四”和“一”之间有一块，赵、包摹本未加汉注。借温睦、别胥、阿撒里等同碑字样，试编为139-174-311-222。下文列胡睹夫人与儿子阿撒里，宜先按婚配理解。萧志四下的五格仍保留葬事、婚配两读。　'+ref20('E02')+'　'+ref20('E04')+'</p>'+
 '<div class="gallery cases6">'+
 ex('智先　四与一之间','021-247 295-123 368 139-174-311-222 026','中间四形为本校试编。数字取无点字头示意。点击原字可查读法。','E01')+
 ex('智先　同碑辨认四个位置','139-051-290-341 174-123 311-082-254-289 222-220-246-222','依次取首、首、首、末。别胥第三形两书异号，本处只取首形。','E26')+
 ex('南院　女眷三，长……','021-247 295-123 166 373','迪烈两碑须分。南院志三十行在三下径接长称。','E06')+
 ex('韩太保　“四岁”与四人','247-273 021-247 311-151-290','十七行后段可能记年龄。十九校误查南院志，现撤销异录之疑。','B04')+'</div>'+
 '<h3 id="twentySources">遮住汉盖，先找首妻从哪一格开始</h3><p>容一处换号，十二行从十四起五格合四，从十五起六格合五。后一组第五格仍不同。　<a href="data/match20.tsv">前后段重文</a>　<a href="data/mask20.tsv">291次遮字</a>　<a href="data/variants20.tsv">数前四格</a>　<a href="data/blocks20.tsv">八本邻字</a></p>'+
 '<div class="gallery cases6">'+item('K08.09-14','八行　大妻、名、之','与下组比对，只有第五格异号。','E13')+
 item('K12.15-20','十二行　首妻复见','接下来是子郑哥。第三妻达里及药师奴一房另见十四行。','E11')+
 item('K12.09-15','四下的五格','若从婚娶说，第四格附近须能收束上文时日与葬事。','E20')+
 item('K11.14-19','详日前的动作','仲恭短式060-261-051-122。使留、安置、停柩须分别查受事。','E18')+'</div>'+
 '<details><summary>对照两侧，查看哪些字位有同邻例</summary><p>限行内。单一异号是对照只有一种初号，与所遮的一格不合。没有同邻例的试验详见下载表。</p>'+twentieth.mask20.filter(r=>r[5]!=="无例").map(r=>'<div style="border-top:1px solid #ddd4c3;padding:.45em;overflow-wrap:anywhere">'+link(r[0],r[0])+'　左'+r[1]+' 右'+r[2]+'　'+r[3]+'　<b>'+r[5]+'</b>　'+r[6]+'</div>').join('')+'</details>'+
 '<h3 id="twentyBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card"><b>'+link('twentieth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentyCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentieth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases20.tsv">逐项校记</a>　<a href="data/errata20.tsv">校误与存异</a>　<a href="data/small20.tsv">小字修订</a>　<a href="data/gloss20.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card20).join('')+'</div>'
}


function neighbours20(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame20(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours20(r[0])+gap20(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames19.'+r[0],'对照十九校')+'　'+to20(r[0])+'</p>'
}

function grid20(page){
 const f=page==='frames20',rows=f?twentieth.review20:twentieth.witness20
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','209','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。可展开相邻字，另查旧测线。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method20+'</p>':'<h2>二十校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness20.tsv">对勘表</a>　<a href="data/sources20.tsv">书目</a>　'+method20+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open20.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof20')+r[0]+'" data-basis="'+basis+'">'+(f?frame20(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card20(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentieth.witness20.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref20(w[0]))
 return '<div class="card" id="case20'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to20(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more20(k){
 const f=twentieth.review20.find(r=>r[0]===k),seg=twentieth.reading20.find(r=>at(r[0],k))
 const cases=twentieth.cases20.filter(r=>at(r[0],k)),refs=twentieth.witness20.filter(r=>at(r[1],k))
 const gloss=twentieth.gloss20.find(r=>r[0]===k)
 return '<div class="study"><h3>二十校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames20.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentieth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
