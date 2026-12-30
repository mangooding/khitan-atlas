'use strict'
const open31=new Set(thirtyfirst.review31.map(r=>r[0]))
const prev31=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading30')
const ref31=id=>link('proof31.'+id,id)
const to31=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method31='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/thirtyfirst.md">证据与复算</a>'
const gap31=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function row31(i,visible){
 const r=thirtyfirst.roles31[i]
 return '<b>'+r[1]+'</b><p>'+r[2]+'</p>'+
 (visible?['发令','施事或主体','受事或所指','地点','读法的限度'].map((label,j)=>'<p><b>'+label+'</b>　'+r[3+j]+'</p>').join(''):'<p>试问谁发令，谁经办，动作又落在谁身上。勾选上方复核。</p>')+
 '<p class="hint">'+r[8].split(' ').map(ref31).join('　')+'　<a href="data/roles31.tsv">全部句例</a></p>'
}
function redraw31(){
 document.getElementById('panel31').innerHTML=row31(+document.getElementById('pick31').value,document.getElementById('show31').checked)
}
document.addEventListener('change',e=>{if(['pick31','show31'].includes(e.target.id))redraw31()})
function head31(){
 const rows=thirtyfirst.cases31,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref31(id)+'</p></div>'
 return '<h2>四字以下，怎样分出大妻</h2><p>万彬　第三十一版　·　<a href="paper/xiao-xiaozhong.pdf#page=290">论文第290–302页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method31+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('thirtyfirst.suffix','19 组句例')+link('thirtyfirst.sources','四的三种断法')+link('thirtyfirst.boundary','六段再读')+link('thirtyfirst.cases','21 项校记')+link('proof31','61 条对勘')+link('frames31','28 格图框')+'</div>'+
 '<p>十二行第九格读四。若比《韩高十墓志》，下文或可直接列长子。若比《永清公主墓志》，须先看数词领起的是孩子还是墓。两条读法都可以拿本碑验。　'+ref31('E03')+'　'+ref31('E18')+'</p>'+
 '<div class="gallery cases6">'+ex('永清的两人之','134-140 311-151-290','将军、郡主、二人之，十行续孩子，二十三行换墓之、棺、同。前一个数字不等于孩子的数目。','V09')+
 '<div class="card" style="min-width:0"><b>两个六月，哪一年合历</b><a href="assets/year31.png"><img style="display:block;max-width:100%;width:258px;margin:12px auto" src="assets/year31.png" alt="从左至右，永清二十一、三十一行的岁次及二十一、二十三行的日序"></a><p>廿日申支只合乙亥年六月乙丑朔，汉志廿六日庚寅也相合。三十一行另注甲戌，摹本下缺。　'+ref31('V02')+'　'+ref31('V04')+'　<a href="data/cycles31.tsv">逐日校算</a></p></div>'+
 ex('南院迪烈的两种嫁辞','372-366-349-100 372-366-349-361 162-236-361','两段十一块，七处相同。嫁字末形换了，随后的第二仍收361。另有第二收341。','E04')+'</div>'+
 '<h3 id="thirtyoneSuffix">谁奉命，谁迎柩，谁受葬</h3><p>下列各例依所据文字省述。整句、句末、两引试接、汉契合考和拟读分别注明。先遮去分析，再检查哪个动词有明写的受事。</p>'+
 '<div class="card" id="trial31" style="max-width:740px;padding:18px;margin:16px auto;overflow-wrap:anywhere"><div style="display:flex;align-items:center;flex-wrap:wrap;gap:14px"><label style="max-width:100%">对读　<select id="pick31" style="font:inherit;max-width:100%">'+thirtyfirst.roles31.map((r,i)=>'<option value="'+i+'">'+(i+1)+' · '+r[0]+'</option>').join('')+'</select></label><label><input type="checkbox" id="show31" style="display:inline-block;width:auto;margin:0 4px" checked> 显示分析</label></div><hr><div id="panel31" aria-live="polite">'+row31(0,true)+'</div></div>'+
 '<h3 id="thirtyoneSources">从“四”到“大妻”</h3><div class="gallery cases6"><div class="card" style="min-width:0"><b>十一行十六至十八格</b>'+strip(range('K11.16-18'))+group24('060-261-051-122 308-261-051-122')+'<p>仲恭志与图古辞志均见261-051-122。后者有墓志作撰的对象。前者若比 bai-l-ha-ai，须另证使谁做什么。　'+ref31('E11')+'　'+ref31('E14')+'　<a href="data/tails31.tsv">六组换尾</a></p></div>'+
 '<div class="card" style="min-width:0"><b>十二行五至十五格</b>'+strip(range('K12.05-15'))+'<p>九后起列须认出长，十后断须认出在。今在十四后分段，大妻与下文郑哥连读。十三、十四随上文，未证为一个动词。　'+ref31('E18')+'</p><p><a href="data/twins31.tsv">南院两列</a>　<a href="data/second31.tsv">追查第二</a></p></div>'+
 '<div class="card" style="min-width:0"><b>若读太师，字形相合吗</b><a href="assets/pair31.png"><img src="assets/pair31.png" alt="三处太师、两组近形、四以下五格与大妻。每排上阎下提。" style="display:block;margin:10px auto;max-width:100%;width:206px"></a><p>上排三处太师。第二排末两格乃样、巾样，不能依同样长度补作太师。　'+ref31('E08')+'　<a href="data/part31.tsv">分区比较</a></p></div></div>'+
 '<h3 id="thirtyoneBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('thirtyfirst.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="thirtyoneCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('thirtyfirst.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases31.tsv">逐项校记</a>　<a href="data/errata31.tsv">校误与存异</a>　<a href="data/small31.tsv">小字补订</a>　<a href="data/gloss31.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card31).join('')+'</div>'
}



function neighbours31(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame31(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours31(r[0])+gap31(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames30.'+r[0],'对照三十校')+'　'+to31(r[0])+'</p>'
}

function grid31(page){
 const f=page==='frames31',rows=f?thirtyfirst.review31:thirtyfirst.witness31
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['岁支','二人之','第二','太师','撰','查剌','嫁','永清','李权','高十','启墓','受命','迁','安息','夫册','掩闭','大妻','弘用','南院','孝','和睦','习涅','女眷','祺','礼仪','254','仲','方土','弟样','合计','嫁','胡','令公','仁懿','试线','领属','换序','宗教','许王','男称','数字','四','穴','智先','墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>三十一校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。遮去全格，先试同行上下邻。行端只留一邻，再试两邻。<a href="data/mask31.tsv">逐位表</a>　<a href="data/ends31.tsv">跨行复验</a>　<a href="assets/cores30.png">原裁幅</a>。可展开相邻字，另查旧测线。旧图在上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method31+'</p>':'<h2>三十一校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness31.tsv">对勘表</a>　<a href="data/sources31.tsv">书目</a>　'+method31+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open31.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof31')+r[0]+'" data-basis="'+basis+'">'+(f?frame31(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card31(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=thirtyfirst.witness31.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref31(w[0]))
 return '<div class="card" id="case31'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to31(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more31(k){
 const f=thirtyfirst.review31.find(r=>r[0]===k),seg=thirtyfirst.reading31.find(r=>at(r[0],k))
 const cases=thirtyfirst.cases31.filter(r=>at(r[0],k)),refs=thirtyfirst.witness31.filter(r=>at(r[1],k))
 const gloss=thirtyfirst.gloss31.find(r=>r[0]===k)
 return '<div class="study"><h3>三十一校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames31.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('thirtyfirst.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>三十一校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
