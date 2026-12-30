'use strict'
const open30=new Set(thirtieth.review30.map(r=>r[0]))
const prev30=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading29')
const ref30=id=>link('proof30.'+id,id)
const to30=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method30='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/thirtieth.md">证据与复算</a>'
const gap30=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function row30(i,visible){
 const r=thirtieth.roles30[i]
 return '<b>'+r[1]+'</b><p>'+r[2]+'</p>'+
 (visible?['发令','施事或主体','受事或所指','地点','读法的限度'].map((label,j)=>'<p><b>'+label+'</b>　'+r[3+j]+'</p>').join(''):'<p>试问谁发令，谁经办，动作又落在谁身上。勾选上方复核。</p>')+
 '<p class="hint">'+r[8].split(' ').map(ref30).join('　')+'　<a href="data/roles30.tsv">全部句例</a></p>'
}
function redraw30(){
 document.getElementById('panel30').innerHTML=row30(+document.getElementById('pick30').value,document.getElementById('show30').checked)
}
document.addEventListener('change',e=>{if(['pick30','show30'].includes(e.target.id))redraw30()})
function head30(){
 const rows=thirtieth.cases30,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref30(id)+'</p></div>'
 return '<h2>奉命迎柩的人，在契文哪一句</h2><p>万彬　第三十版　·　<a href="paper/xiao-xiaozhong.pdf#page=277">论文第277–289页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method30+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('thirtieth.suffix','22 组句例')+link('thirtieth.sources','四的三种断法')+link('thirtieth.boundary','六段再读')+link('thirtieth.cases','21 项校记')+link('proof30','54 条对勘')+link('frames30','28 格图框')+'</div>'+
 '<p>宋魏国妃汉志记药哥、德恭奉命迎柩。契志第七行叙合葬，到第十行才写排行第四的义信。义信可与德恭相校，官衔、排行都合，唯独这一处说的是家世。　'+ref30('H01')+'　'+ref30('H02')+'</p>'+
 '<div class="gallery cases6">'+ex('南院迪烈，诏字能补吗','283-257 247-257','同一行里两种首形都能接257。另有一处官名下只见后一形。遮去其余十六处的首形试查，两处也无相同的邻字。','E05')+
 '<div class="card" style="min-width:0"><b>两处葬日，哪一处要改</b><img style="display:block;max-width:100%;width:176px;margin:12px auto" src="assets/days30.png" alt="左为弘用，右为永清。自上向下对读纪日"><p>左列从廿、四起，庚申只合廿四。右列廿日甲申，另面汉志廿六庚寅，同合乙丑朔。　'+ref30('H10')+'　'+ref30('E02')+'</p></div>'+
 ex('韩高十，第二房生了几人','311-151-290 122-254 369 021-247 134','若读男四女二，连同长妻所生四子，恰合墓主为郭三第八子。另一说读四女眷、二令公。','S06')+'</div>'+
 '<h3 id="thirtySuffix">谁奉命，谁迎柩，谁受葬</h3><p>下列各例依所据文字省述。整句、句末、两引试接、汉契合考和拟读分别注明。先遮去分析，再检查哪个动词有明写的受事。</p>'+
 '<div class="card" id="trial30" style="max-width:740px;padding:18px;margin:16px auto;overflow-wrap:anywhere"><div style="display:flex;align-items:center;flex-wrap:wrap;gap:14px"><label style="max-width:100%">对读　<select id="pick30" style="font:inherit;max-width:100%">'+thirtieth.roles30.map((r,i)=>'<option value="'+i+'">'+(i+1)+' · '+r[0]+'</option>').join('')+'</select></label><label><input type="checkbox" id="show30" style="display:inline-block;width:auto;margin:0 4px" checked> 显示分析</label></div><hr><div id="panel30" aria-live="polite">'+row30(0,true)+'</div></div>'+
 '<h3 id="thirtySources">从“於”到“大妻”</h3><div class="gallery cases6"><div class="card" style="min-width:0"><b>十一行十六至十八格</b>'+strip(range('K11.16-18'))+group24('060-261-051-122 061-254-051-122')+'<p>仲志短式与殡式的第二形不同。合读060与061，才可试比 bai-l-ha-ai。準志撰事的末两形也能与萧志相比。　'+ref30('V10')+'　'+ref30('E11')+'</p></div>'+
 '<div class="card" style="min-width:0"><b>十二行五至十五格</b>'+strip(range('K12.05-15'))+'<p>九后断，要找出所数的名物。十后断，须认出“在”。十四后断，仍待验礼与谓。第十五格起列大妻，分房从此处较清楚。　'+ref30('S01')+'　'+ref30('E17')+'</p></div>'+
 '<div class="card" style="min-width:0"><b>若读女二，二在哪一格</b><a href="assets/numbers30.png"><img src="assets/numbers30.png" alt="萧志的四、两处待考字与三处二逐格比较" style="display:block;margin:10px auto;max-width:100%;width:212px"></a><p>若女称占两格，二要移到十二格。两种刊本各试三种平滑程度，十一、十二格的横边占比都低于三处二。已知的二与其他字也有混淆。<a href="data/axis30.tsv">查对照</a>。　'+ref30('E07')+'　'+ref30('E08')+'</p></div></div>'+
 '<h3 id="thirtyBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('thirtieth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="thirtyCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('thirtieth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases30.tsv">逐项校记</a>　<a href="data/errata30.tsv">校误与存异</a>　<a href="data/small30.tsv">小字补订</a>　<a href="data/gloss30.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card30).join('')+'</div>'
}



function neighbours30(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame30(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours30(r[0])+gap30(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames29.'+r[0],'对照二十九校')+'　'+to30(r[0])+'</p>'
}

function grid30(page){
 const f=page==='frames30',rows=f?thirtieth.review30:thirtieth.witness30
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['永清','李权','高十','启墓','受命','迁','安息','夫册','掩闭','大妻','弘用','南院','孝','和睦','习涅','女眷','祺','礼仪','254','仲','方土','弟样','合计','嫁','胡','令公','仁懿','试线','领属','换序','宗教','许王','男称','数字','四','穴','智先','墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>三十校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。每格与另刊五百零一格比，取中部平移。另查<a href="assets/cores30.png">28格取样图</a>，详<a href="data/local30.tsv">位移表</a>。可展开相邻字，另查旧测线。旧图在上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method30+'</p>':'<h2>三十校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness30.tsv">对勘表</a>　<a href="data/sources30.tsv">书目</a>　'+method30+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open30.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof30')+r[0]+'" data-basis="'+basis+'">'+(f?frame30(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card30(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=thirtieth.witness30.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref30(w[0]))
 return '<div class="card" id="case30'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to30(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more30(k){
 const f=thirtieth.review30.find(r=>r[0]===k),seg=thirtieth.reading30.find(r=>at(r[0],k))
 const cases=thirtieth.cases30.filter(r=>at(r[0],k)),refs=thirtieth.witness30.filter(r=>at(r[1],k))
 const gloss=thirtieth.gloss30.find(r=>r[0]===k)
 return '<div class="study"><h3>三十校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames30.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('thirtieth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>三十校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
