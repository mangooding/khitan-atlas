'use strict'
const open28=new Set(twentyeighth.review28.map(r=>r[0]))
const prev28=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading27')
const ref28=id=>link('proof28.'+id,id)
const to28=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method28='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentyeighth.md">证据与复算</a>'
const gap28=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

const pairs28=twentyeighth.couple28.filter(r=>r[0]==='底录'&&r[1]==='XY'&&r[5]!=='隔')
const place28=k=>k.replace(/^W0\./,'胡 ').replace(/^W1\./,'南院迪烈 ')
function row28(i,visible){
 const r=pairs28[i],expect=r[4]==='311-222'?'361':'341'
 const line=r[3]+'-'+r[4]+(r[5]==='又'?' '+r[6]:'')+' '+r[8]+(visible?'-'+r[9]:'')
 return '<b>'+place28(r[2])+' 至 '+place28(r[7])+'</b>'+group24(line)+
 '<p>上词末为 '+r[4]+(r[5]==='又'?'，隔一“又”字':'')+'。按胡志五例，下词应收 '+expect+'。</p>'+
 (visible?'<p><b style="color:'+(r[10]==='异'?'#943b26':'#225a50')+'">原录 '+r[9]+'　'+(r[10]==='异'?'与预测相反':'与预测相合')+'</b>　'+(r[10]==='异'?'再选南院二十行，同一上尾另有下文。':r[3]==='162-339-033-254'?'这一对在归纳所用的五例之内。':'词不同。相合也不能证明两词有相同的语法关系。')+'</p>':'<p>已遮去最后一形。勾选上方方框核对原录。</p>')+
 '<p class="hint">'+ref28('E01')+'　'+ref28('E02')+'　<a href="data/couple28.tsv">全部配对</a>　<a href="data/double28.tsv">换尾次数</a></p>'
}
function redraw28(){
 const el=document.getElementById('show28')
 document.getElementById('panel28').innerHTML=row28(+document.getElementById('pick28').value,el.checked)
}
document.addEventListener('change',e=>{if(['pick28','show28'].includes(e.target.id))redraw28()})
function head28(){
 const rows=twentyeighth.cases28,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref28(id)+'</p></div>'
 return '<h2>“四”以下，在哪里断句</h2><p>万彬　第二十八版　·　<a href="paper/xiao-xiaozhong.pdf#page=253">论文第253–264页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method28+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentyeighth.sources','四与大妻')+link('twentyeighth.suffix','遮住末形')+link('twentyeighth.boundary','六段再读')+link('twentyeighth.cases','21 项校记')+link('proof28','60 条对勘')+link('frames28','28 格图框')+'</div>'+
 '<h3 id="twentyeightSources">从“大妻”往前数五格</h3><p>第十二行第九格是四，第十五格起读大妻。第三房生三女一子，五房合计有四女，有子女的又恰是四房。若比胡志的“孩子三在”，须先在第十格找到“在”。　'+ref28('E12')+'　'+ref28('S09')+'</p>'+
 '<div class="gallery cases6"><div class="card" style="min-width:0"><b>萧志第十二行第九至十七格</b>'+strip(range('K12.09-17'))+'<p>乃样在第十三格。它若排第三，五形的最后一字会占去“大妻”的首字。暂将十三、十四并列于上段之末。　'+ref28('E15')+'　'+link('reading.12','看全行')+'</p></div>'+
 '<div class="card" style="min-width:0"><b>《永宁郡公主墓志铭》第二十五行</b><img src="assets/ning28.png" style="width:100%;max-width:400px;display:block;margin:10px auto" alt="上排为行中五形，下排为行末五形，乃样均在中位"><p>同一行的两处五形。孙布勒把后一处释作使掩闭，下接日月。十一格起排较像，却占去亲称首字。　'+ref28('E08')+'　'+ref28('E10')+'　<a href="data/repeat28.tsv">逐格比较</a>　<a href="data/order28.tsv">两案名次</a></p></div></div>'+
 '<h3 id="twentyeightSuffix">用“孝、和”推别的词，准不准</h3><p>《胡睹菫审密墓志铭》五次连用孝、和。孝末为 288 或 311-144，和收 341。孝末为 311-222，和收 361。八篇录文有九对符合这两类尾形且相连或只隔一个“又”字。试把最后一形遮去，再查南院八行与二十行。</p>'+
 '<div class="card" id="trial28" style="max-width:720px;padding:18px;margin:16px auto;overflow-wrap:anywhere"><div style="display:flex;align-items:center;flex-wrap:wrap;gap:14px"><label>对读　<select id="pick28" style="font:inherit;max-width:100%">'+pairs28.map((r,i)=>'<option value="'+i+'"'+(i===6?' selected':'')+'>'+(r[3]==='162-339-033-254'?'孝和':'另词')+' · '+place28(r[2])+'</option>').join('')+'</select></label><label><input type="checkbox" id="show28" style="display:inline-block;width:auto;margin:0 4px" checked> 显示末形</label></div><hr><div id="panel28" aria-live="polite">'+row28(6,true)+'</div></div>'+
 '<h3>谁病故，谁出嫁，谁办葬</h3><div class="gallery cases6">'+ex('弘用夫妻的病与故','244-257-080-341 247-349-341 244-257-080-341 247-349-361','两次病字不变。下词末形有别，死者身份可由婚事和纪年另核。','V01')+ex('同一门婚事','372-366-112-361 372-366-112-261-222','《仁先》《智先》记同一女子出嫁，前三形相同，收尾不同。','S04')+ex('第十一行十六至十八格','061-261-051-122','试比 bai-l-ha-ai，或谓使留、使止。所留何物尚无明文。查剌志另有两位奉命办葬者。','E11')+'</div>'+
 '<h3 id="twentyeightBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('twentyeighth.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentyeightCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentyeighth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases28.tsv">逐项校记</a>　<a href="data/errata28.tsv">校误与存异</a>　<a href="data/small28.tsv">小字补订</a>　<a href="data/gloss28.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card28).join('')+'</div>'
}

function neighbours28(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame28(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours28(r[0])+gap28(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames27.'+r[0],'对照二十七校')+'　'+to28(r[0])+'</p>'
}

function grid28(page){
 const f=page==='frames28',rows=f?twentyeighth.review28:twentyeighth.witness28
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['掩闭','大妻','弘用','南院','孝','和睦','习涅','女眷','祺','礼仪','254','仲','方土','弟样','合计','嫁','胡','令公','仁懿','试线','领属','换序','宗教','许王','男称','数字','四','穴','智先','墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十八校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。每边从阎刊找提案本，再反向找回。三种宽度各试三种高度，九试皆合者有三十八边，详<a href="data/edges28.tsv">逐边表</a>。可展开相邻字，另查旧测线。旧图在上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method28+'</p>':'<h2>二十八校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness28.tsv">对勘表</a>　<a href="data/sources28.tsv">书目</a>　'+method28+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open28.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof28')+r[0]+'" data-basis="'+basis+'">'+(f?frame28(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card28(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentyeighth.witness28.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref28(w[0]))
 return '<div class="card" id="case28'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to28(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more28(k){
 const f=twentyeighth.review28.find(r=>r[0]===k),seg=twentyeighth.reading28.find(r=>at(r[0],k))
 const cases=twentyeighth.cases28.filter(r=>at(r[0],k)),refs=twentyeighth.witness28.filter(r=>at(r[1],k))
 const gloss=twentyeighth.gloss28.find(r=>r[0]===k)
 return '<div class="study"><h3>二十八校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames28.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentyeighth.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十八校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
