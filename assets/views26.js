'use strict'
const open26=new Set(twentysixth.review26.map(r=>r[0]))
const prev26=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading25')
const ref26=id=>link('proof26.'+id,id)
const to26=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method26='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentysixth.md">证据与复算</a>'
const gap26=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function band26(p,k){
 const rows=twentysixth.cuts26.filter(r=>+r[1]===k&&+r[3]===p)
 const ok=trial24[p-25][22]==='1',first=rows.every(r=>r[7]==='1')
 const art=twentyfourth.plate24.replace('width="600" height="247"','style="display:block;width:100%;height:auto"').replace(/<path [^>]+#fb644e[^>]+>/g,'').replace('</svg>',
  '<path d="M6,'+(33+200*(+rows[0][4]-3840)/154)+'h158 M306,'+(33+200*(+rows[1][4]-479)/81)+'h158" stroke="#ea4728" stroke-width="2.5"/></svg>')
 const row=(title,i)=>'<tr><td>'+title+'</td>'+rows.map(r=>'<td>'+r[i]+'</td>').join('')+'</tr>'
 return '<div style="display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));align-items:center"><div>'+art+
 '<p class="hint">线示十一、十二格合高的 '+p+'%。前界另移 '+k+' 步，只改变排名，不改这幅合框。</p></div>'+
 '<table style="width:100%;font-size:14px;line-height:1.8;text-align:left;font-variant-numeric:tabular-nums"><thead><tr><th>异行检形名次</th><th>阎刊</th><th>提案本</th></tr></thead><tbody>'+
 row('方土连查 · 参照原界',6)+row('方土连查 · 参照调界',7)+row('单查土样',19)+row('单查弟样 · 最佳',22)+row('下格查右折样 · 最佳',25)+
 '</tbody></table></div><p style="background:#efeadd;padding:10px 14px;margin:6px 0;color:#452e20"><b>'+(first?'方土两刊皆首':'方土未同时居首')+'　·　'+(ok?'两刊余高合例':'余高未同时合例')+'</b></p>'
}
function change26(){
 const p=+document.getElementById('cut26').value,k=+document.getElementById('shift26').value
 document.getElementById('num26').textContent=p+'%'
 document.getElementById('panel26').innerHTML=band26(p,k)
}
document.addEventListener('input',e=>{if(e.target.id==='cut26'||e.target.id==='shift26')change26()})
document.addEventListener('click',e=>{
 const b=e.target.closest('[data-cut26]');if(!b)return
 document.getElementById('cut26').value=b.dataset.cut26
 document.getElementById('shift26').value='0'
 change26()
})
function head26(){
 const rows=twentysixth.cases26,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref26(id)+'</p></div>'
 return '<h2>“四”以下，一横应当归谁</h2><p>万彬　第二十六版　·　<a href="paper/xiao-xiaozhong.pdf#page=232">论文第232–241页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method26+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentysixth.sources','祺志女眷')+link('twentysixth.suffix','移动分界')+link('twentysixth.boundary','六段再读')+link('twentysixth.cases','21项校记')+link('proof26','41条对勘')+link('frames26','28格图框')+'</div>'+
 '<h3 id="twentysixSources">两个数字之后，重见三个字</h3><p>《耶律祺墓志铭》第三十二行，“二”和“四”后各有相同的三形。刘氏在一处把“女”“眷”分注，另一处合注。萧志也有这三个字，可是前面没有紧接一个可以确定的“四”。</p>'+
 '<div class="gallery cases6">'+[['K15.21-27','石婆以后','山下分足与广头样之后，末三格可与祺志比。广头样不能照补为四。','H04'],['K09.17-23','女眷以前','第二格有贯横，与末三格还隔两格。','H05'],['K12.08-14','凡样以后','第二格见四，以下并无同样的三形。','E09']].map(([k,n,obs,id])=>'<div class="card" style="min-width:0"><b>'+n+'</b>　'+anchors(k)+strip(range(k))+'<p>'+obs+'　'+ref26(id)+'</p></div>').join('')+'</div>'+
 '<h3 id="twentysixSuffix">同一拓影，先看“土”，再看“弟”</h3><p>第十二行第十、十一格与十一行的方土样合查。沿合框移动红线，看“弟”样留下多少笔，再量下一格。305 种切法里，两本都把方土排第一的有 15 种，其中没有一种能让下一格在两刊都合乎另六例右折样的高度。</p>'+
 '<div class="card" id="trial26" style="max-width:960px;margin:14px auto;padding:16px"><div style="display:flex;flex-wrap:wrap;align-items:center;gap:10px"><label for="cut26">下界　<b id="num26">44%</b></label><input id="cut26" type="range" min="25" max="85" value="44" style="min-width:120px;flex:1;accent-color:#863728"><label>前界 <select id="shift26" style="max-width:120px;padding:6px">'+[-2,-1,0,1,2].map(k=>'<option value="'+k+'" '+(k?'':'selected')+'>'+(k?k+' 步':'原位')+'</option>').join('')+'</select></label></div>'+
 '<div class="newbar"><button data-cut26="44">44% · 近土</button><button data-cut26="71">71% · 近弟</button></div><div id="panel26" aria-live="polite">'+band26(44,0)+'</div></div>'+
 '<p class="hint">候选取异行452对。调界时给每一对参照五种内界。单字另比469格。名次只用于找近形。　<a href="data/cuts26.tsv">下载全表</a>　'+link('twentyfifth.suffix','前校遮字')+'</p>'+
 '<h3>末两格可以合读吗</h3><p>在两本按上下左右取白点都未贯通的六档里，第十三格始终最近十一行八。第十四格对十一行九最好也只排第六十一。若容许斜向连接，两本便没有共同的空隙。　'+ref26('E04')+'　'+ref26('E05')+'　<a href="data/tail26.tsv">逐档查名次</a></p>'+
 '<h3>直足川与两种收尾</h3><div class="gallery cases6">'+
 ex('同一部位的两种写法','218-254-311-222 218-261-311-222','宣懿、道宗两册相差第二形。再查288与311-144，也可配对。','E11')+
 ex('同一块内，两形连写','218-254-261-151','迪烈三十四行。两形也可相接，不能处处按一个读法合并。','V06')+
 ex('从仲志回到两篇哀册','060-261-051-122 060-254-051-122 061-254-051-122','仲17、道6、仁懿13依次相差一形。最后一式还见于仲42。使留或使止待考。','E14')+'</div>'+
 '<h3 id="twentysixBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('twentysixth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentysixCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentysixth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases26.tsv">逐项校记</a>　<a href="data/errata26.tsv">校误与存异</a>　<a href="data/small26.tsv">小字补订</a>　<a href="data/gloss26.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card26).join('')+'</div>'
}

function neighbours26(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame26(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours26(r[0])+gap26(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames25.'+r[0],'对照二十五校')+'　'+to26(r[0])+'</p>'
}

function grid26(page){
 const f=page==='frames26',rows=f?twentysixth.review26:twentysixth.witness26
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['女眷','祺','礼仪','254','仲','方土','弟样','合计','嫁','胡','令公','仁懿','试线','领属','换序','宗教','许王','男称','数字','四','穴','智先','墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十六校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。固定异行参照，逐次移动查询格的上下两界，详<a href="data/stability26.tsv">两本检索表</a>。可展开相邻字，另查旧测线。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method26+'</p>':'<h2>二十六校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness26.tsv">对勘表</a>　<a href="data/sources26.tsv">书目</a>　'+method26+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open26.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof26')+r[0]+'" data-basis="'+basis+'">'+(f?frame26(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card26(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentysixth.witness26.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref26(w[0]))
 return '<div class="card" id="case26'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to26(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more26(k){
 const f=twentysixth.review26.find(r=>r[0]===k),seg=twentysixth.reading26.find(r=>at(r[0],k))
 const cases=twentysixth.cases26.filter(r=>at(r[0],k)),refs=twentysixth.witness26.filter(r=>at(r[1],k))
 const gloss=twentysixth.gloss26.find(r=>r[0]===k)
 return '<div class="study"><h3>二十六校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames26.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentysixth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十六校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
