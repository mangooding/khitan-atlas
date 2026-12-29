'use strict'
const open25=new Set(twentyfifth.review25.map(r=>r[0]))
const prev25=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading24')
const ref25=id=>link('proof25.'+id,id)
const to25=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method25='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentyfifth.md">证据与复算</a>'
const gap25=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

const tests25=[
 ['K03.11','K12.14','大妻前一格','前一格遮去，两刊都能据后三格找到对方。若只查前一格，从十二行回查三行，在阎刊排173，在提案本排181。','E06'],
 ['K08.15','K12.05','四前四格','分别调整内界后，前三格互查在两刊均居前二。末格独查均在二百名以外。这里给出固定界线的成绩。','E04'],
 ['K12.05','K13.24','四前与诸男孩','比较“四”前四格与何乃房的诸男孩候选。无论遮去哪一格，两本都没有把这两组排入前十。','E03'],
 ['K12.13','K11.08','收句两格','只留前格，仍很相近。只留后一格，名次骤降。不能借前格释后一格。','E09'],
 ['K12.10','K11.14','勿弟与方土','按两格检形，两本都靠前。爱氏排本分作司弟样与方土样，笔形仍有别。','E08'],
 ['K06.14','K08.19','重文对照','八字重文的前四格。即使遮一格，其余三格仍可找到对应段。','E16'],
 ['K09.24','K15.01','人名对照','郑家女夫人的前四格有旁注可查，互查名次却很靠后。检形成绩不足以否认同文。','E16']]
function compare25(choice,omit){
 const [a,b,label,desc,id]=tests25[choice], rows=twentyfifth.mask25.filter(r=>r[1]===a&&r[2]===b)
 const n=+rows[0][3],pick=rows.filter(r=>+r[4]===omit)
 const cells=k=>{
   const i=D.khitan.findIndex(r=>r[0]===k)
   return '<div class="row">'+D.khitan.slice(i,i+n).map((r,j)=>j+1===omit?'<div aria-label="已遮第'+omit+'格" style="border:1px dashed #b7896a;background:#ebe3d4;min-width:50px;display:grid;place-items:center;color:#805038">遮</div>':cell(r[0],null)).join('')+'</div>'
 }
 return '<div class="gallery cases6"><div style="min-width:0">'+link(a)+cells(a)+link(b)+cells(b)+'</div><div style="min-width:0"><b>'+label+'　'+(omit?'遮第'+omit+'格':'全取')+'</b>'+
 table('印本 名次 候选 首选',pick.map(r=>[r[0]==='Y57'?'阎刊':'提案',r[6],r[5],link(r[7])]))+'<p>'+desc+'　'+ref25(id)+'</p></div></div>'
}
function mask25(choice){
 const [a,b]=tests25[choice],n=+twentyfifth.mask25.find(r=>r[1]===a&&r[2]===b)[3]
 return '<div class="jump" style="display:flex;flex-wrap:wrap;gap:7px;margin:12px 0">'+Array.from({length:n+1},(_,i)=>'<button type="button" data-omit25="'+i+'" aria-pressed="'+(!i)+'" style="cursor:pointer;padding:7px 12px;border:1px solid #c6bba1;border-radius:4px;font:inherit;'+(!i?'background:#773526;color:white':'background:#faf7ef;color:#473728')+'">'+(i?'遮第'+i+'格':'全取')+'</button>').join('')+'</div><div id="picked25" aria-live="polite">'+compare25(choice,0)+'</div>'
}
document.addEventListener('change',e=>{if(e.target.id==='test25')document.getElementById('mask25').innerHTML=mask25(+e.target.value)})
document.addEventListener('click',e=>{
 const b=e.target.closest('[data-omit25]');if(!b)return
 for(const el of document.querySelectorAll('[data-omit25]')){
   el.setAttribute('aria-pressed',String(el===b));el.style.background=el===b?'#773526':'#faf7ef';el.style.color=el===b?'white':'#473728'
 }
 document.getElementById('picked25').innerHTML=compare25(+document.getElementById('test25').value,+b.dataset.omit25)
})
function head25(){
 const rows=twentyfifth.cases25,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref25(id)+'</p></div>'
 return '<h2>四人之中有几女</h2><p>万彬　第二十五版　·　<a href="paper/xiao-xiaozhong.pdf#page=222">论文第222–231页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method25+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentyfifth.sources','合计与分计')+link('twentyfifth.suffix','遮字复验')+link('twentyfifth.boundary','六段试读')+link('twentyfifth.cases','21项校记')+link('proof25','55条对勘')+link('frames25','28格图框')+'</div>'+
 '<h3 id="twentyfiveSources">同一个四，两份名单</h3><p>《宗教》先列二子，再列二女。《故耶律氏铭石》三男一女排在同一列。两篇均以四计子女。《萧孝忠墓志》汉盖也有儿女四，指第三夫人所生。可是志石十二行从大妻之子郑哥说起。四下的名单能从哪一房开始数？</p>'+
 '<div class="gallery cases6">'+
 ex('宗教 · 男女合计','122-254 021-247 311-151-290 368','男、女共用一次孩子。阎万章1993年已据汉志认出总数，刘凤翥等1995年摹本明注孩子。','H02')+
 ex('故耶律 · 数在次行','241-033-222-140 311-151-290 368','十八行末是孩子，十九行首为四。此前五块处还有孩子，不可跳过中间文字直接相连。','H08')+
 ex('萧令公 · 男数','122-254 311-151-290 135 133-186','二十三行，男称、孩子、带点二、长称。122的原字索引疑漏此位。','H05')+
 ex('萧令公 · 女数','021-247 311-151-290 166 373','二十四行另写女称、孩子、三、长称。两行有缺，尚不能认定出自同一房。','H04')+'</div>'+
 '<p><a href="data/triad25.tsv">清本十六处</a>　<a href="data/scope25.tsv">八录检索</a>　<a href="data/books25.tsv">三册原字串</a>　'+link('proof25.H13','汉契对勘')+'</p>'+
 '<h3 id="twentyfiveSuffix">同一段文字，遮去一格再看</h3><p>固定旧界，在查询段与所有候选段一同遮去所选位置，由上组查下组。表内为下组在其他行同长各段中的名次。两种印本均出自同一石刻。</p>'+
 '<div class="card"><label>选择两段　<select id="test25" style="max-width:100%;font:inherit;padding:6px">'+tests25.map((r,i)=>'<option value="'+i+'">'+r[2]+' · '+r[0]+' / '+r[1]+'</option>').join('')+'</select></label><div id="mask25">'+mask25(0)+'</div></div>'+
 '<p><a href="data/mask25.tsv">正反两向遮字成绩</a>　<a href="data/align25.tsv">调整内界后对照</a>　<a href="data/blind25.tsv">全碑异行检索</a>　'+link('twentyfourth.suffix','前校移线试读')+'</p>'+
 '<h3>两篇哀册都接该年六月</h3><div class="gallery cases6">'+
 ex('道宗 · 纪年紧接前词','060-254-051-122 323 122 085 081','《仁懿》前词首形换为061，中隔六块，以下仍是该年六月。两例的第二形都是254。','V12')+
 ex('仲恭 · 萧志的比音依据','060-261-051-122','此例中间用261。暂比 bai-l-ha-ai，取使留、使止为待查义。两篇哀册尚不能据以补出柩字。','E18')+'</div>'+
 '<h3 id="twentyfiveBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('twentyfifth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentyfiveCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentyfifth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases25.tsv">逐项校记</a>　<a href="data/errata25.tsv">校误与存异</a>　<a href="data/small25.tsv">小字补订</a>　<a href="data/gloss25.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card25).join('')+'</div>'
}
function neighbours25(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame25(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours25(r[0])+gap25(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames24.'+r[0],'对照二十四校')+'　'+to25(r[0])+'</p>'
}

function grid25(page){
 const f=page==='frames25',rows=f?twentyfifth.review25:twentyfifth.witness25
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['合计','嫁','胡','令公','仁懿','试线','领属','换序','宗教','许王','男称','数字','四','穴','智先','墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十五校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。将单格和带上下文的结果分列，撤去询问所在行，详<a href="data/edges25.tsv">两本检索表</a>。可展开相邻字，另查旧测线。上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method25+'</p>':'<h2>二十五校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness25.tsv">对勘表</a>　<a href="data/sources25.tsv">书目</a>　'+method25+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open25.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof25')+r[0]+'" data-basis="'+basis+'">'+(f?frame25(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card25(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentyfifth.witness25.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref25(w[0]))
 return '<div class="card" id="case25'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to25(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more25(k){
 const f=twentyfifth.review25.find(r=>r[0]===k),seg=twentyfifth.reading25.find(r=>at(r[0],k))
 const cases=twentyfifth.cases25.filter(r=>at(r[0],k)),refs=twentyfifth.witness25.filter(r=>at(r[1],k))
 const gloss=twentyfifth.gloss25.find(r=>r[0]===k)
 return '<div class="study"><h3>二十五校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames25.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentyfifth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十五校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
