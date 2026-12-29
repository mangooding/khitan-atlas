'use strict'
const open24=new Set(twentyfourth.review24.map(r=>r[0]))
const prev24=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading23')
const ref24=id=>link('proof24.'+id,id)
const to24=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method24='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentyfourth.md">证据与复算</a>'
const gap24=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function group24(words){
 const index=twentyfourth.ids24
 return '<div style="display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap;margin:12px 0">'+words.split(' ').map(w=>{
  const chars=w.split('-')
  return '<div style="display:grid;grid-template-columns:repeat('+Math.min(2,chars.length)+',34px)">'+chars.map((x,i)=>{
   const u=index[x],j=parseInt(u.slice(2),16)-0x18b00
   return '<a aria-label="小字 '+x+'" href="atlas/index.html#'+u+'" style="text-align:center;font:11px monospace;'+(i>0&&i===chars.length-1&&i%2===0?"grid-column:1 / -1;justify-self:center":"")+'"><i style="display:block;width:32px;height:32px;background:url(assets/small.png) '+(j%24*100/23)+'% '+(Math.floor(j/24)*100/19)+'% / 2400% 2000%"></i>'+x+'</a>'
  }).join('')+'</div>'
 }).join('')+'</div>'
}
const trial24=twentyfourth.transfer24.filter(r=>r[0]==='K12.11')
function chart24(pct){
 const r=trial24[pct-25]
 const title='前格占 '+pct+'%'
 const svg=twentyfourth.plate24.replace('width="600" height="247"','style="display:block;width:100%;height:auto"').replace(/<path [^>]+#fb644e[^>]+>/g,'').replace('</svg>',
  '<path d="M6,'+(33+200*(+r[3]-3840)/154)+'h158 M306,'+(33+200*(+r[12]-479)/81)+'h158" stroke="#ed492b" stroke-width="2.5"/></svg>')
 const pair=(label,i)=>'<div style="flex:1;min-width:125px"><b>'+label+'</b>　下格高 '+r[i+5]+' px<br>上　'+link(r[i+1])+'　第'+r[i+2]+'<br>下　'+link(r[i+3])+'　第'+r[i+4]+'</div>'
 return svg+'<div style="display:flex;gap:8px;flex-wrap:wrap;font-size:14px;line-height:1.8">'+pair('阎刊',3)+pair('提案本',12)+'</div><p class="hint">'+title+'　'+(r[22]==='1'?'两本下格均在同号例高度范围内。':'至少一本的下格超出同号例高度范围。')+'</p>'
}
document.addEventListener('input',ev=>{
 if(ev.target.id!=='seam24')return
 document.getElementById('panel24').innerHTML=chart24(Number(ev.target.value))
 document.getElementById('pct24').textContent=ev.target.value+'%'
})
function head24(){
 const rows=twentyfourth.cases24,groups=[...new Set(rows.map(r=>r[1]))]
 const witness=twentyfourth.witness24, glyphs=group24
 const ex=(title,words,body,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+glyphs(words)+'<p>'+body+'　'+ref24(id)+'</p></div>'
 const item=(k,title,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+strip(range(k))+'<p>'+anchors(k)+'　'+note+'　'+ref24(id)+'</p></div>'
 return '<h2>四以下还有几个字</h2><p>万彬　第二十四版　·　<a href="paper/xiao-xiaozhong.pdf#page=212">论文第212–221页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method24+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentyfourth.suffix','移线试读')+link('twentyfourth.sources','同数换序')+link('twentyfourth.boundary','六段试读')+link('twentyfourth.cases','21项校记')+link('proof24',witness.length+'条对勘')+link('frames24','28格图框')+'</div>'+
 '<h3 id="twentyfourSuffix">第十二行，弟样下的一横</h3><p>第九格是四，十五格起新叙大妻之子郑哥。夹在中间的五格，可能有几个字？先把第十一、十二格合看，移动分界，检查上格像不像九行十四，下格像不像八行五。</p>'+
 '<div class="gallery cases6 trial-grid"><div class="card" style="min-width:0"><label for="seam24"><b>上格所占高度　<output id="pct24">71%</output></b>　拖动滑块，移动红线</label><input type="range" id="seam24" min="25" max="85" step="1" value="71" style="width:100%;margin:14px 0;accent-color:#a7361c"><div id="panel24">'+chart24(71)+'</div><small>青虚线为旧界中点。名次表示撤去本行后，最像的同号字在全部异行候选中的位置。数值越小，图形越接近。</small></div>'+
 '<div style="min-width:0"><h3 style="margin-top:4px">为什么不能径读作二</h3><p>上格占70%或71%，两本的上下格都能在前十位找到同号例，下格高度也在别例范围内。若去掉同号限制，下格又都先查到纪时用的“二”。　'+ref24('E03')+'　'+ref24('E04')+'</p><p>再拿六个右折样和三个有旁注的二相互检验，两个印本各有三格分到了另一组。八行五在两刊都更近二，正是十二行下格最像的右折样。　'+ref24('E17')+'</p><div class="card" style="min-width:0;overflow-wrap:anywhere"><b>八行 · 五格纪事</b>'+strip(range('K08.01-05'))+'<b>十一行 · 十二月</b>'+strip(range('K11.22-27'))+'<p><a href="data/two24.tsv">九格对照表</a>　'+link('twentyfourth.K12.10','收句试读')+'</p></div></div></div><div class="gallery cases6">'+
 item('K12.09-15','十二行 · 四与大妻之间','十至十二格先查名物。十三、十四是否合成一个谓语仍待证。','E01')+
 item('K10.12-15','十行 · 两处空框','前格占63%时两刊首取六行二十六，后格首取十二行十三。两例分处两行。','E05')+
 item('K08.15-18','八行 · 首妻所领','《萧敌鲁》的墓穴换尾只据刊本。南院迪烈二十七行的八月九日不能用来计墓。','E09')+
 item('K11.14-18','十一行 · 同尾动词','仲志060-261-051-122暂比 bai-l-ha-ai。另见连续两个动作都收 -l-ha-ai，语尾不能单独定句界。','V03')+'</div>'+
 '<p><a href="data/joint24.tsv">逐线检索</a>　<a href="data/transfer24.tsv">两刊并查</a>　<a href="data/halves24.tsv">二十八格分段</a></p>'+
 '<h3 id="twentyfourSources">四女还是儿女四人</h3><p>《耶律宗教墓志》第二十行把男、女两称合在一个孩子之前，以下分列二子二女。若从女称读起，就会把四个人都算成女儿。点击小字可核形号和释读。</p><div class="gallery cases6">'+
 ex('宗教二十行 · 一起计数','122-254 021-247 311-151-290 368','女称前尚有男称。名单以长子、次子、长女、次女分叙。','H01')+
 ex('许王十六行 · 数在前','368 068-334-254','第三十、三十一块。与二十三行互查。','S10')+
 ex('许王二十三行 · 数在后','068-334-254 368','第八、九块。换序后，字的第三形仍为254。','H06')+
 ex('南院迪烈三十三行 · 隔一块见数','311-151-290 122-254 167 133-186','孩子与三之间另有男称。检索时须看孩子前后两侧。','E07')+'</div>'+
 '<p><a href="data/child24.tsv">孩子十二例</a>　<a href="data/both24.tsv">数词前后</a>　'+link('twentythird','上版 · 从哪里开始数')+'</p>'+
 '<h3 id="twentyfourBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+link('twentyfourth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentyfourCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentyfourth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases24.tsv">逐项校记</a>　<a href="data/errata24.tsv">校误与存异</a>　<a href="data/small24.tsv">小字修订</a>　<a href="data/gloss24.tsv">大字修订</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card24).join('')+'</div>'
}






function neighbours24(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame24(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours24(r[0])+gap24(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames23.'+r[0],'对照二十三校')+'　'+to24(r[0])+'</p>'
}

function grid24(page){
 const f=page==='frames24',rows=f?twentyfourth.review24:twentyfourth.witness24
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['试线','领属','换序','宗教','许王','男称','数字','四','穴','智先','墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十四校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。各取全图、上段、下段撤去本行比形，详<a href="data/halves24.tsv">两本检索表</a>。可展开相邻字，另查旧测线。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method24+'</p>':'<h2>二十四校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness24.tsv">对勘表</a>　<a href="data/sources24.tsv">书目</a>　'+method24+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open24.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof24')+r[0]+'" data-basis="'+basis+'">'+(f?frame24(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card24(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentyfourth.witness24.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref24(w[0]))
 return '<div class="card" id="case24'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to24(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more24(k){
 const f=twentyfourth.review24.find(r=>r[0]===k),seg=twentyfourth.reading24.find(r=>at(r[0],k))
 const cases=twentyfourth.cases24.filter(r=>at(r[0],k)),refs=twentyfourth.witness24.filter(r=>at(r[1],k))
 const gloss=twentyfourth.gloss24.find(r=>r[0]===k)
 return '<div class="study"><h3>二十四校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames24.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentyfourth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十四校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
