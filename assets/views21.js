'use strict'
const open21=new Set(twentyfirst.review21.map(r=>r[0]))
const prev21=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading20')
const ref21=id=>link('proof21.'+id,id)
const to21=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method21='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentyfirst.md">证据与复算</a>'
const gap21=(k)=>'<img class="plots11" width="640" height="219" style="width:100%;height:auto;aspect-ratio:640/219" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function group21(words){
 const index=twentyfirst.ids21
 return '<div style="display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap;margin:12px 0">'+words.split(' ').map(w=>{
  const chars=w.split('-')
  return '<div style="display:grid;grid-template-columns:repeat('+Math.min(2,chars.length)+',34px)">'+chars.map((x,i)=>{
   const u=index[x],j=parseInt(u.slice(2),16)-0x18b00
   return '<a aria-label="小字 '+x+'" href="atlas/index.html#'+u+'" style="text-align:center;font:11px monospace;'+(i>0&&i===chars.length-1&&i%2===0?"grid-column:1 / -1;justify-self:center":"")+'"><i style="display:block;width:32px;height:32px;background:url(assets/small.png) '+(j%24*100/23)+'% '+(Math.floor(j/24)*100/19)+'% / 2400% 2000%"></i>'+x+'</a>'
  }).join('')+'</div>'
 }).join('')+'</div>'
}
function head21(){
 const rows=twentyfirst.cases21,groups=[...new Set(rows.map(r=>r[1]))]
 const witness=twentyfirst.witness21, glyphs=group21
 const ex=(title,words,body,id)=>'<div class="card"><b>'+title+'</b>'+glyphs(words)+'<p>'+body+'　'+ref21(id)+'</p></div>'
 const item=(k,title,note,id)=>'<div class="card"><b>'+title+'</b>'+strip(range(k))+'<p>'+anchors(k)+'　'+note+'　'+ref21(id)+'</p></div>'
 return '<h2>女眷四，配偶三</h2><p>万彬　第二十一版　·　<a href="paper/xiao-xiaozhong.pdf#page=180">论文第180–189页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method21+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentyfirst.suffix','智先再读')+link('twentyfirst.sources','字序对照')+link('twentyfirst.boundary','六段试读')+link('twentyfirst.cases','21项校记')+link('proof21',witness.length+'条对勘')+link('frames21','28格图框')+'</div>'+
 '<h3 id="twentyoneSuffix">“一”后面还有“三”</h3><p>《智先》十三行先报女眷四，四后的一块，爱新觉罗乌拉熙春已注“去世”。十四行另起“配偶三”，接“大”和人名。撤回上版“娶有”试读和胡睹初婚说。两段相加正合四，何人去世、共几人，仍要另查。点击下列字形可看字谱。</p><div class="gallery cases6">'+
 ex('智先十三行 · 女眷四以下','021-247 295-123 368 139-174-311-222 026','“一”或承上，或领起胡睹。数词用同类字头示意。','B01')+
 ex('智先十四行 · 配偶三、大','251-252-016 166 373','三与大均见旁注。《高氏》亦先记三妻再从大者数起。','B07')+
 ex('仲恭十七行 · 动词前的两块','254-174-051-147 020-161-262 060-261-051-122','第十块可读礼事，或试断成依例而行。其后使留说尚不能落实为停柩。','V08')+
 ex('胡志三十六行 · 同处换数','247 029 340-254 178 247 368 340-254 178','从第七、二十七块读起，五与四互换，后面各隔一块才说人。','E01')+'</div>'+
 '<h3 id="twentyoneSources">首妻名段为何换到后面</h3><div class="gallery cases6">'+
 item('K08.15-18','首妻名下','与十二行相同的是中间两格。其后八字在六行接山於，故把处所列作待查。','E07')+
 item('K12.04-09','四字上文','试把两处代成同一个词。“妻室”难解八行的领属。“墓所”仍须确证处所和数目。','E08')+
 item('K11.14-18','方土以下','暂比 bai-l-ha-ai。仲志作060-261-051-122，另见殡例中用254。不能凭葬日补入柩字。','E04')+
 item('K12.10-14','四和大妻之间','按葬辞寻找主句谓语。从第十五格才有四个连续号与八行首妻段相合。','E11')+'</div>'+
 '<p><a href="data/reverse21.tsv">换序全表</a>　<a href="data/pairs21.tsv">胡志两段</a>　<a href="data/heights21.tsv">旧框高度</a>　<a href="data/hits21.tsv">八种录文索引</a></p>'+
 '<h3 id="twentyoneBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card"><b>'+link('twentyfirst.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentyoneCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentyfirst.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases21.tsv">逐项校记</a>　<a href="data/errata21.tsv">校误与存异</a>　<a href="data/small21.tsv">小字修订</a>　<a href="data/gloss21.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card21).join('')+'</div>'
}



function neighbours21(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame21(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours21(r[0])+gap21(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames20.'+r[0],'对照二十校')+'　'+to21(r[0])+'</p>'
}

function grid21(page){
 const f=page==='frames21',rows=f?twentyfirst.review21:twentyfirst.witness21
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十一校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。框高相对于同行其余各格的中位数，详<a href="data/heights21.tsv">测量表</a>。可展开相邻字，另查旧测线。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method21+'</p>':'<h2>二十一校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness21.tsv">对勘表</a>　<a href="data/sources21.tsv">书目</a>　'+method21+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open21.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof21')+r[0]+'" data-basis="'+basis+'">'+(f?frame21(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card21(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentyfirst.witness21.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref21(w[0]))
 return '<div class="card" id="case21'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to21(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more21(k){
 const f=twentyfirst.review21.find(r=>r[0]===k),seg=twentyfirst.reading21.find(r=>at(r[0],k))
 const cases=twentyfirst.cases21.filter(r=>at(r[0],k)),refs=twentyfirst.witness21.filter(r=>at(r[1],k))
 const gloss=twentyfirst.gloss21.find(r=>r[0]===k)
 return '<div class="study"><h3>二十一校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames21.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentyfirst.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十一校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
