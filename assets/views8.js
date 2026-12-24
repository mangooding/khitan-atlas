'use strict'

const open8=new Set(eighth.review8.filter(r=>r[1]!=='暂界').map(r=>r[0]))
const ref8=id=>link('proof8.'+id,id)
const sevenView8=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading7')

function family8Panel(){
 return '<div class="family8">'+['伸足','直足','点列'].map(t=>{
  const group=eighth.family8.filter(r=>r[2]===t)
  return '<div><b>'+t+'　'+group.length+' 位</b><div class="examples8">'+group.map(([k,,,,,note])=>
    '<div>'+cell(k,null)+'<small>'+link(k,k.slice(1))+(note==='子'?' · 子':'')+'</small></div>'
  ).join('')+'</div></div>'
 }).join('')+'</div>'
}
function head8(){
 const rows=eighth.cases8,groups=[...new Set(rows.map(r=>r[1]))]
 return '<h2>跨行重文里的 <i>te</i> 从何而来</h2><p>万彬　第八版　·　<a href="paper/xiao-xiaozhong.pdf#page=52">论文第52页起</a>　<a href="atlas/index.html">契丹大小字谱</a></p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames8','复核 '+eighth.review8.length+' 格')+link('proof8',eighth.witness8.length+' 条对勘')+link('eighth.cases',rows.length+' 项专题校记')+'</div>'+
 '<h3 id="eightTe">同一拟音，两种取样</h3><p>《耶律昌允墓志》首行两次写“等”，一处后接“州”，一处后接“使”。刘凤翥、王云龙把“等”的两个字分别拟作 <i>te</i>、<i>ŋ</i>。萧志的两处重文只在前一形上相近。紧随其后的是短折接横，和昌允志的光样不同。'+ref8('P01')+'</p>'+
 '<div class="focus7 sample8"><b>第四行</b>　'+anchors('K04.12-17')+strip(range('K04.12-17'))+
 '<b>第七行接第八行</b>　'+anchors('K07.30 K08.01-05')+strip(['K07.30',...range('K08.01-05')])+
 '<p>两排都看第二、三格。'+link('K04.13')+' 与 '+link('K08.01')+' 可比拟音 <i>te</i> 的一形，尚不能把两格读作“等”。</p></div>'+
 '<p>旧表 N4631 把 <i>te</i> 列在萧志样图 679 旁。新表 N5319 在昌允样图 682 旁列音，萧志样图 689 的音栏留空。旧样图的取景还越过了第四行两格之间的工作界线，连下一格的顶横也收了进去。'+ref8('P02')+'　'+ref8('P03')+'　'+link('reading.8','读第八行')+'</p>'+
 '<h3 id="eightFamily">哪些形可以试读为“子”</h3><p>初编归作 G037 的十九位，依愛新覚羅排本右下笔势及竖间点画可分三组。刘氏旁注“子”的七位全在伸足组。点列两例在同一段八字重文里，不能把亲属称谓移过去。</p>'+
 family8Panel()+
 '<p class="hint">图据阎刊，位号后“子”为刘氏原注。点图可看两本图影和左右文。'+link('K12.07')+' 虽在排本作直足，两幅图右下都有外伸。　<a href="data/family8.tsv">下载十九位分型与比较值</a></p>'+
 '<h3 id="eightSuffix">从“号”到“以诸号”</h3><p>第七行“号”后两形分别近己和之。《北大王墓志》17.27–29 也见午、己、之连写。与《耶律準墓志》较短的两组并看，能逐位核对词干和词尾。</p>'+
 '<div class="focus7 sample8"><b>萧志第七行</b>　'+anchors('K07.12-14')+strip(range('K07.11-15'))+
 '<p>中间三形试读“以诸号”。'+link('frames8.K07.13','复核己样上下两界')+'　'+link('seventh','参看七校“诸事”换尾')+'</p></div>'+
 rows7([
  ['号','午样','準 12.08','339 235','i.ri','敌鲁 14.02'],
  ['诸号','午样、己样','準 12.38–39','339 235 244','i.ri.s','详稳 36.04'],
  ['以诸号','午样、己样、之样','北大王 17.27–29、準 31.11–13','339 235 244 341','i.ri.s.er','详稳 12.03']
 ])+
 '<p class="hint">大字列形称和字位，小字按原字先后横排，图下标旧号。点击小字可查字谱。</p>'+
 '<h3>旧字表有一幅样图出自别碑</h3><p>旧1704、1705都标萧志第六行。前一幅确在 '+link('K06.17')+'，后一幅在《耶律昌允墓志》第二十一行倒数第二字。'+ref8('C14')+'　<a href="atlas/index.html#N1679">在字谱中对照</a>　<a href="data/verdicts8.tsv">53 幅样图归属表</a></p>'+
 '<h3 id="eightCases">逐项复查 · '+rows.length+' 项</h3><p>'+groups.map(g=>g+' '+rows.filter(r=>r[1]===g).length+' 项').join('　')+'　<a href="data/cases8.tsv">下载专题校记</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card8).join('')+'</div>'
}

function lane8(k){
 const lanes=(eighth.lanes8||[]).filter(r=>r[0]===k)
 const counts=lanes.map(r=>'<span>'+(r[1]==='Y57'?'阎刊':'提案图')+r[2]+'　<b>'+r[6]+'</b></span>').join('')
 return counts?'<div class="obstacles8" aria-label="上下界障碍值">'+counts+'</div>':''
}
function frame8(r){
 const [k,verdict,comparison,comment]=r
 return '<div class="bar"><b>'+link(k)+'　'+verdict+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(k,true,true)+lane8(k)+'<p>'+comparison+'</p><p>'+comment+'</p><p class="hint">'+link('frames7.'+k,'七校试切记录')+'　'+link('reading.'+Number(k.slice(1,3)),'本行连读')+'</p>'
}
function grid8(page){
 const f=page==='frames8',rows=f?eighth.review8:eighth.witness8
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['大字','小字','木牍','此样','寺样','诸号','诸事','日','排行','拟音','昌允','北大王'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>八校图框 · '+rows.length+' 格</h2><p>七校留下的 '+rows.length+' 格中，暂界 '+(rows.length-open8.size)+' 格，仍存疑 '+open8.size+' 格。另查第四行半样与右折形的共界，未计入这批旧框。两幅条图保留历次标线。红为旧边，青色虚线为四校试界，紫为六校试线，蓝色虚线为七校采用的边。图下依次列两图顶、底的障碍值。数值为零只表示能找到避开笔画的路径。</p><p><a href="data/review8.tsv">下载八校复核表</a>　<a href="data/lanes8.tsv">逐列偏移与障碍值</a>　'+link('frames7','对照七校')+'</p>':
 '<h2>八校对勘</h2><p>字位通向萧志原行。书证按印页定位，原文链接按 PDF 页序定位。　<a href="data/witness8.tsv">下载对勘表</a>　<a href="data/sources8.tsv">八校书目</a>　'+link('src','来源与版本')+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open8.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof8')+r[0]+'" data-basis="'+basis+'">'+(f?frame8(r):'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}

function card8(r){
 const positions=r[0].split(' ').flatMap(range)
 const ids=eighth.witness8.filter(w=>positions.some(k=>at(w[1],k))).map(w=>ref8(w[0]))
 return '<div class="card" id="case8'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+link('reading.'+Number(positions[0].slice(1,3)),'本行连读')+(ids.length?'　同位对勘　'+ids.join('　'):'')+'</p></div>'
}
function more8(k){
 const f=eighth.review8.find(r=>r[0]===k),seg=eighth.reading8.find(r=>at(r[0],k))
 const cases=eighth.cases8.filter(r=>at(r[0],k)),refs=eighth.witness8.filter(r=>at(r[1],k))
 const family=eighth.family8.find(r=>r[0]===k)
 return '<div class="study"><h3>八校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (family?'<p><b>'+link('eighth.family','G037 · '+family[2])+'</b>　'+family[8]+'</p><p class="hint">右伸值　阎刊 '+family[6]+'%　提案图 '+family[7]+'%</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames8.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (refs.length?'<details><summary>八校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
