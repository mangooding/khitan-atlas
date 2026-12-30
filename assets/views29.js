'use strict'
const open29=new Set(twentyninth.review29.map(r=>r[0]))
const prev29=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading28')
const ref29=id=>link('proof29.'+id,id)
const to29=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method29='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentyninth.md">证据与复算</a>'
const gap29=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function row29(i,visible){
 const r=twentyninth.roles29[i]
 return '<b>'+r[1]+'</b><p>'+r[2]+'</p>'+
 (visible?['发令','施事或主体','受事或所指','地点','读法的限度'].map((label,j)=>'<p><b>'+label+'</b>　'+r[3+j]+'</p>').join(''):'<p>试问谁发令，谁经办，动作又落在谁身上。勾选上方复核。</p>')+
 '<p class="hint">'+r[8].split(' ').map(ref29).join('　')+'　<a href="data/roles29.tsv">全部句例</a></p>'
}
function redraw29(){
 document.getElementById('panel29').innerHTML=row29(+document.getElementById('pick29').value,document.getElementById('show29').checked)
}
document.addEventListener('change',e=>{if(['pick29','show29'].includes(e.target.id))redraw29()})
function head29(){
 const rows=twentyninth.cases29,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref29(id)+'</p></div>'
 return '<h2>同一天的葬礼，两方契文怎样写</h2><p>万彬　第二十九版　·　<a href="paper/xiao-xiaozhong.pdf#page=265">论文第265–276页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method29+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentyninth.suffix','19 组句例')+link('twentyninth.sources','四的三种断法')+link('twentyninth.boundary','六段再读')+link('twentyninth.cases','21 项校记')+link('proof29','58 条对勘')+link('frames29','28 格图框')+'</div>'+
 '<p>乾统十年十一月八日，皇太叔和鲁斡与宋魏国妃同葬。夫册、妃志从日字往下数八块，都写到闭。往后再读，夫册紧接礼，妃志却多出两块。把摹本翻到左边一栏，还能读到“也”。　'+ref29('H01')+'　'+ref29('E01')+'</p>'+
 '<div class="gallery cases6">'+ex('夫册五行与妃志七行','186-149-051-189-290 186-149-051-290','两篇所记葬期相同。夫册多一形189，礼前却少两块。','H06')+
 '<div class="card" style="min-width:0"><b>礼前两块，在宣懿册再见</b><img style="display:block;max-width:100%;width:240px;margin:12px auto" src="assets/ceremony29.png" alt="上排宣懿册，下排宋魏国妃志，顺读各四块"><p>上排跨行，下排跨印栏。自左起比座或葬、安息式、礼、谓或也。末块有152、153之疑。　'+ref29('E03')+'</p></div>'+
 ex('病与故，何处换尾','244-257-080-341 247-349-341 244-257-080-341 247-349-361','弘用夫妻的病字也可读为“因病”。若从此说，就只有故字作谓语。','S06')+'</div>'+
 '<h3 id="twentynineSuffix">谁奉命，谁迎柩，谁受葬</h3><p>下列各例依所据文字省述。整句、句末、两引试接、汉契合考和拟读分别注明。先遮去分析，再检查哪个动词有明写的受事。</p>'+
 '<div class="card" id="trial29" style="max-width:740px;padding:18px;margin:16px auto;overflow-wrap:anywhere"><div style="display:flex;align-items:center;flex-wrap:wrap;gap:14px"><label style="max-width:100%">对读　<select id="pick29" style="font:inherit;max-width:100%">'+twentyninth.roles29.map((r,i)=>'<option value="'+i+'">'+(i+1)+' · '+r[0]+'</option>').join('')+'</select></label><label><input type="checkbox" id="show29" style="display:inline-block;width:auto;margin:0 4px" checked> 显示分析</label></div><hr><div id="panel29" aria-live="polite">'+row29(0,true)+'</div></div>'+
 '<h3 id="twentynineSources">“四”能不能自己收句</h3><div class="gallery cases6"><div class="card" style="min-width:0"><b>十一行十六至十八格</b>'+strip(range('K11.16-18'))+group24('061-261-051-122')+'<p>试比 bai-l-ha-ai，使留或使止。八录中末三形相同的24处有一处前两形俱缺。其余23处可辨的前段有17种，未见只用061的。　'+ref29('E07')+'　'+ref29('V11')+'</p></div>'+
 '<div class="card" style="min-width:0"><b>十二行五至十五格</b>'+strip(range('K12.05-15'))+'<p>九后断，须先找到所数的名物。十后断，要能认出相当于“在”的成分。十四后断，还须查明乃样、三点巾样是否相当于礼、谓。　'+ref29('E13')+'　'+ref29('E14')+'</p></div>'+
 '<div class="card" style="min-width:0"><b>永宁志五形之后</b><img src="assets/trio29.png" alt="永宁志四处百五升样三形及下一形" style="display:block;margin:10px auto;max-width:100%"><p>各列向下看。前三形可比招讨之。它们只跟在第一组五形后面，第二组后接日月。　'+ref29('E10')+'　'+ref29('E11')+'</p></div></div>'+
 '<h3 id="twentynineBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('twentyninth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentynineCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentyninth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases29.tsv">逐项校记</a>　<a href="data/errata29.tsv">校误与存异</a>　<a href="data/small29.tsv">小字补订</a>　<a href="data/gloss29.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card29).join('')+'</div>'
}


function neighbours29(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame29(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours29(r[0])+gap29(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames28.'+r[0],'对照二十八校')+'　'+to29(r[0])+'</p>'
}

function grid29(page){
 const f=page==='frames29',rows=f?twentyninth.review29:twentyninth.witness29
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['迁','安息','夫册','掩闭','大妻','弘用','南院','孝','和睦','习涅','女眷','祺','礼仪','254','仲','方土','弟样','合计','嫁','胡','令公','仁懿','试线','领属','换序','宗教','许王','男称','数字','四','穴','智先','墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十九校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。遮去界线附近笔画，用上下两带比对。另查<a href="data/prior29.tsv">二、三校分界差异</a>，详<a href="data/blind29.tsv">逐边表</a>。可展开相邻字，另查旧测线。旧图在上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method29+'</p>':'<h2>二十九校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness29.tsv">对勘表</a>　<a href="data/sources29.tsv">书目</a>　'+method29+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open29.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof29')+r[0]+'" data-basis="'+basis+'">'+(f?frame29(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card29(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentyninth.witness29.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref29(w[0]))
 return '<div class="card" id="case29'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to29(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more29(k){
 const f=twentyninth.review29.find(r=>r[0]===k),seg=twentyninth.reading29.find(r=>at(r[0],k))
 const cases=twentyninth.cases29.filter(r=>at(r[0],k)),refs=twentyninth.witness29.filter(r=>at(r[1],k))
 const gloss=twentyninth.gloss29.find(r=>r[0]===k)
 return '<div class="study"><h3>二十九校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames29.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentyninth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十九校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
