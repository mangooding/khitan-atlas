'use strict'
const open22=new Set(twentysecond.review22.map(r=>r[0]))
const prev22=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading21')
const ref22=id=>link('proof22.'+id,id)
const to22=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method22='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentysecond.md">证据与复算</a>'
const gap22=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function group22(words){
 const index=twentysecond.ids22
 return '<div style="display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap;margin:12px 0">'+words.split(' ').map(w=>{
  const chars=w.split('-')
  return '<div style="display:grid;grid-template-columns:repeat('+Math.min(2,chars.length)+',34px)">'+chars.map((x,i)=>{
   const u=index[x],j=parseInt(u.slice(2),16)-0x18b00
   return '<a aria-label="小字 '+x+'" href="atlas/index.html#'+u+'" style="text-align:center;font:11px monospace;'+(i>0&&i===chars.length-1&&i%2===0?"grid-column:1 / -1;justify-self:center":"")+'"><i style="display:block;width:32px;height:32px;background:url(assets/small.png) '+(j%24*100/23)+'% '+(Math.floor(j/24)*100/19)+'% / 2400% 2000%"></i>'+x+'</a>'
  }).join('')+'</div>'
 }).join('')+'</div>'
}
function head22(){
 const rows=twentysecond.cases22,groups=[...new Set(rows.map(r=>r[1]))]
 const witness=twentysecond.witness22, glyphs=group22
 const ex=(title,words,body,id)=>'<div class="card"><b>'+title+'</b>'+glyphs(words)+'<p>'+body+'　'+ref22(id)+'</p></div>'
 const item=(k,title,note,id)=>'<div class="card"><b>'+title+'</b>'+strip(range(k))+'<p>'+anchors(k)+'　'+note+'　'+ref22(id)+'</p></div>'
 return '<h2>四前的一段究竟多长</h2><p>万彬　第二十二版　·　<a href="paper/xiao-xiaozhong.pdf#page=190">论文第190–200页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method22+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentysecond.suffix','四前四格')+link('twentysecond.sources','跨碑核对')+link('twentysecond.boundary','六段试读')+link('twentysecond.cases','21项校记')+link('proof22',witness.length+'条对勘')+link('frames22','28格图框')+'</div>'+
 '<h3 id="twentytwoSuffix">撤去三条内界再比</h3><p>第八行写到首妻，第十二行在“四”前又出现一段相似的字。按原框逐一比对，两本里这段都排得靠后。把四格合在一起，两个方向都排第一。若把“四”也带上，名次就降了。</p><div class="gallery cases6">'+
 item('K08.15-18','八行 · 首妻名段之后','向十二行查。按四格均值，阎刊排45，提案本排93。合取都排第一。','E01')+
 item('K12.05-08','十二行 · 四以前','反向查，原排27和56。合取也都排第一。向下多取一格就退到83和55。','E02')+
 item('K09.15-18','九行 · 用近形检验办法','十行二十二起也与本段互居第一，却有四处初号不合。仅凭相像不能拿十行来补九行悬字。','E04')+
 item('K12.10-14','十二行 · 句末落在哪里','十五格转入大妻之子郑哥。主句先在十三、十四两格找收尾，十至十二连看，词义待证。','E12')+'</div>'+
 '<h3>最相像的是哪一截</h3><p>把四格拓影等分，每次藏起一截。用其余部分对齐，再只看藏起的这一截。前三截均在前14名内。末截却只有第47、184和87、112名。这条等分线不一定落在字界。先记两处近似，末字仍分列，墓所一义待证。</p><p><a href="data/mask22.tsv">分段遮检</a>　<a href="data/whole22.tsv">合取名次</a>　<a href="data/strips22.tsv">逐格名次</a>　<a href="data/stable22.tsv">十二对近段</a>　<a href="data/nearest22.tsv">单格全表</a></p>'+
 '<h3 id="twentytwoSources">二墓一定是两座墓吗</h3><p>《耶律準》母子之后有“二”，下接“墓志铭”。照前人译意，“二”可指前文母子。'+ref22('T01')+'　《智先》的“配偶三”前有一人早逝之说，《梁国王》又从女方记出嫁。两志相参可核人名，尚不能把智先的四位移给孝忠。'+ref22('S01')+'　点击下列原字可查字谱。</p><div class="gallery cases6">'+
 ex('胡睹菫审密三十一行 · 墓志铭','133-018 052-334-361 317-245','从志、铭反查墓称。迪烈首行前一块换成251-084-205。','E06')+
 ex('迪烈三十五行 · 两处分列','251-084-205 052-334-361 251-084-140 317-245','前两块在20–21，后两块在34–35，中隔十二块。墓称随下文换尾。','E07')+
 ex('仲恭十七行 · 第十至十四块','020-161-262 060-261-051-122 076-339 219-339 161-262','060-261-051-122 依原号列出。首末两块共用161、262。萧志十一行暂比 bai-l-ha-ai，试释使留、使止。','V02')+'</div>'+
 '<p><a href="data/grave22.tsv">墓称检索的27个位置</a>　<a href="data/record22.tsv">志字九例</a>　'+link('twentyfirst','上版 · 女眷四，配偶三')+'</p>'+
 '<h3 id="twentytwoBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card"><b>'+link('twentysecond.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentytwoCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentysecond.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases22.tsv">逐项校记</a>　<a href="data/errata22.tsv">校误与存异</a>　<a href="data/small22.tsv">小字修订</a>　<a href="data/gloss22.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card22).join('')+'</div>'
}




function neighbours22(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame22(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours22(r[0])+gap22(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames21.'+r[0],'对照二十一校')+'　'+to22(r[0])+'</p>'
}

function grid22(page){
 const f=page==='frames22',rows=f?twentysecond.review22:twentysecond.witness22
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十二校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。单字检索时撤去本行，详<a href="data/nearest22.tsv">两本检索表</a>。可展开相邻字，另查旧测线。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method22+'</p>':'<h2>二十二校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness22.tsv">对勘表</a>　<a href="data/sources22.tsv">书目</a>　'+method22+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open22.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof22')+r[0]+'" data-basis="'+basis+'">'+(f?frame22(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card22(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentysecond.witness22.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref22(w[0]))
 return '<div class="card" id="case22'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to22(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more22(k){
 const f=twentysecond.review22.find(r=>r[0]===k),seg=twentysecond.reading22.find(r=>at(r[0],k))
 const cases=twentysecond.cases22.filter(r=>at(r[0],k)),refs=twentysecond.witness22.filter(r=>at(r[1],k))
 const gloss=twentysecond.gloss22.find(r=>r[0]===k)
 return '<div class="study"><h3>二十二校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames22.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentysecond.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十二校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
