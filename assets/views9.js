'use strict'

const open9=new Set(ninth.review9.filter(r=>r[1]!=='暂界').map(r=>r[0]))
const eightView9=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading8')
const method9='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/ninth.md">复核实验与勘误</a>'
const extra9=['K04.13','K04.14','K08.01','K08.02']
const ref9=id=>link('proof9.'+id,id)
const to9=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')

function parallel9(){
 const row=(title,forms)=>'<div><b>'+title+'</b>'+forms.map((v,j)=>'<span'+(j>=4&&j<=6?' class="same9"':'')+'>'+v+'</span>').join('')+'</div>'
 const y=['伏','此','伏','此','午','己','之','牛','乃']
 const positions=range('K07.09-15')
 return '<div class="parallel9">'+row('习涅　6.01–09',y)+row('习涅　18.12–20',y)+
 row('孝忠　7.09–15',['…',...['近佚','此','右折','午','己','之','兄'].map((v,i)=>link(positions[i],v)),'…'])+
 row('萧志拓影',['',...positions.map(k=>link(k,glyph(k))),''])+'</div>'
}

function head9(){
 const rows=ninth.cases9,groups=[...new Set(rows.map(r=>r[1]))]
 const shared=ninth.witness9.filter(w=>w[2].includes('习涅')&&at(w[1],'K07.12')).map(w=>ref9(w[0]))
 const samples=ninth.verdicts9
 const subset=samples.filter(r=>['565','1089'].includes(String(r[0]))||['异行','异碑'].includes(r[8]))
 // The four sample numbers below are paired by image in data/links9.tsv.
 const proposal={334:'N345',565:'N574',1089:'N1074',1705:'N1679'}
 const pinned=rows.filter(r=>['K09.17','K09.18','K11.12','K16.16','K04.12-17','K08.01-05','K08.15-18','K11.14-18','K12.10-14','K15.21-24'].includes(r[0]))
 return '<h2>“以诸号”的前后各写了什么</h2><p>万彬　第九版　·　<a href="paper/xiao-xiaozhong.pdf#page=62">论文第62页起</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method9+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames9','复核 '+ninth.review9.length+' 格')+link('proof9',ninth.witness9.length+' 条对勘')+link('ninth.boundary','第四行共界')+link('ninth.sources','旧字表勘误')+link('ninth.cases',rows.length+' 项校记')+'</div>'+
 '<h3 id="nineSuffix">《耶律习涅墓志》两处九字重文</h3><p>习涅志第六行下接上京留守，第十八行下接云内州节度使。两处官衔之前，连“午己之”前四形、后两形都相同。萧志只合中间三形。</p>'+
 parallel9()+
 '<p class="hint">上三行用汉字标记字形，省略号表示未列的上下文。底行取自阎刊，点图可读原行。习涅志第十八行据刘氏 2008 年本，八校 '+link('proof8.B20','B20')+' 的 18.15–17 改作 18.16–18。　'+shared.join('　')+'</p>'+
 '<p>若略去 '+link('K07.11','右折形')+'，近佚、此便紧挨午、己、之。原行有这一字，下接的兄样也与习涅志的牛、乃不同。可单独比较的只有午、己、之三形，暂读“以诸号”。己样上下都与邻字相接，分笔还须另考。　'+link('frames9.K07.13','查己样两界')+'　'+link('eighth.suffix','对照“号”“诸号”')+'</p>'+
 '<h3 id="nineBoundary">半样与右折之间，哪里能分笔</h3>'+
 '<div class="focus7 sample8"><b>第四行</b>　'+anchors('K04.12-17')+strip(range('K04.12-17'))+'<b>第七行接第八行</b>　'+anchors('K07.30 K08.01-05')+strip(['K07.30',...range('K08.01-05')])+'</div>'+
 '<img src="assets/join9.svg" style="display:block;width:100%;max-width:780px" alt="第四行阎刊、提案，第八行阎刊、提案。红虚线为原界，蓝线为新试界，末图未通。">'+
 '<p class="hint">从左到右为第四行阎刊、提案，第八行阎刊、提案。红虚线是原框，蓝线是四横中间试得的空隙。工作图二值摹示，保留原框供回查。　<a href="data/join9.tsv">试界坐标</a>　<a href="data/bars9.tsv">四横逐次测量</a></p>'+
 '<p>以原框为中心，第四行上下各搜四分之一格仍然不通。合看半样与右折，四横的第二、三横之间却能通。只查中间四成宽度，两图各十五试均过，另两隙皆不通。第八行阎刊复现，提案图失败。旧679取景到试界附近，撤回收了下一格顶横的推断。半样的 <i>te</i> 仍是比音。'+link('eighth.te','查旧音出处')+'</p>'+
 '<div class="routes9">'+extra9.map(k=>'<div><b>'+link(k)+'</b>'+route9(k)+'</div>').join('')+'</div>'+legend9()+
 '<details class="check9"><summary>另列六格对照，不计入本轮复核数</summary><div class="routes9">'+[...new Set(ninth.routes9.map(r=>r[0]))].filter(k=>!extra9.includes(k)&&!ninth.review9.some(r=>r[0]===k)).map(k=>'<div><b>'+link(k)+'</b>'+route9(k)+'</div>').join('')+'</div></details>'+
 '<h3 id="nineSources">旧字表的两幅跨页图与一对重图</h3>'+
 '<p>按取样处复查，跨页的旧 565、1089 补入后，共核对萧志名下 '+samples.length+' 幅样图。其中一幅标错行，一幅出自昌允志。下表只列这四幅。　<a href="data/verdicts9.tsv">下载全部归属记录</a>　<a href="data/errata9.tsv">逐条勘误与存疑</a></p>'+
 table('旧号 册·页 旧注行 复核取样处 判定 字谱',subset.map(r=>[r[0],r[2]+'·'+r[3],r[4],ids.has(r[5])?link(r[5]):r[5],r[8],'<a href="atlas/index.html#'+proposal[r[0]]+'">'+proposal[r[0]]+'</a>']))+
 '<p>另有旧 2214 两图，分注《耶律祺墓志》十五、十六行。两行都有近形，旧表第五册第 48 页的两幅样图解为 69 × 49 灰度图后逐点相同，只能定位到十五行。　'+ref9('C03')+'　<a href="atlas/index.html#N2188">字谱 N2188</a>　'+method9+'</p>'+
 '<h3>能否由相邻两形找回所遮的一字</h3><p>分开川样和人旁近形，前后各留一位，499个可试位置有66处只得到原形。按两段重文和各自对文合并标记，增至78处。把对应段从查找范围去掉，又回到66处。　'+ref9('C06')+'　<a href="data/ablate9.tsv">逐位查例</a>　<a href="data/orientation9.tsv">封辞撤行复验</a>　<a href="data/zhun9.tsv">準志相邻字</a></p>'+
 '<h3 id="nineCases">四个悬置字位、十一处旧空框与六段未译文</h3>'+
 '<p>悬置四位仍缺独立的音义证据。六段可核到的字形、拟音和词界逐条列在下方。点击位号查看拓影，或选分类限定范围。　<a href="data/cases9.tsv">下载专题校记</a></p>'+
 '<div class="jump">'+pinned.map(r=>link('ninth.'+r[0].slice(0,6),r[0])).join('')+'</div>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card9).join('')+'</div>'
}

function legend9(){
 return '<p class="hint">三列按原框高的约 14%、20%、25% 向界线上下搜索。每组四位依次表示原条件、加宽横向范围、收紧灰度阈值、两项同时改变。1 为能沿背景从左到右连通，0 为未通。能绕过笔画只说明有空隙。　<a href="data/routes9.tsv">下载逐边记录</a>　'+method9+'</p>'
}
function route9(k){
 const rows=ninth.routes9.filter(r=>r[0]===k)
 return rows.length?'<div class="path9" aria-label="'+k+' 上下界连通试验"><span>图本与边</span><span>14%</span><span>20%</span><span>25%</span>'+
 rows.map(r=>'<span>'+(r[1]==='Y57'?'阎刊':'提案')+'·'+r[2]+'</span>'+r.slice(4,7).map(s=>'<code class="'+(s==='1111'?'pass9':s==='0000'?'block9':'')+'">'+s+'</code>').join('')).join('')+'</div>':''
}

function frame9(r){
 const [k,verdict,comparison,comment]=r
 return '<div class="bar"><b>'+link(k)+'　'+verdict+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(k,true,true)+route9(k)+'<p>'+comparison+'</p><p>'+comment+'</p><p class="hint">'+link('frames8.'+k,'八校试切记录')+'　'+to9(k)+'</p>'
}
function grid9(page){
 const f=page==='frames9',rows=f?ninth.review9:ninth.witness9
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['大字','小字','木牍','习涅','袍鲁','延宁','北大王','準','祺','诸号','诸事','此样','川样','拟音','旧表','遮'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>九校图框 · '+rows.length+' 格</h2><p>上轮存疑的 '+rows.length+' 格，本轮暂界 '+(rows.length-open9.size)+' 格，仍存疑 '+open9.size+' 格。'+link('ninth.boundary','第四行共界与第八行对照')+' 另列。图中红色为旧边，青色虚线为四校试界，紫色为六校试线，蓝色虚线为七校采用的边。</p>'+legend9()+'<p><a href="data/review9.tsv">下载本轮复核表</a>　'+link('frames8','对照八校')+'</p>':
 '<h2>九校对勘 · '+rows.length+' 条</h2><p>位号通向萧志，书证标印页，原文链接按 PDF 页序定位。　<a href="data/witness9.tsv">下载对勘表</a>　<a href="data/sources9.tsv">九校书目</a>　'+link('src','来源与版本')+'　'+method9+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open9.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof9')+r[0]+'" data-basis="'+basis+'">'+(f?frame9(r):'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card9(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=ninth.witness9.filter(w=>positions.some(k=>at(w[1],k))).map(w=>ref9(w[0]))
 return '<div class="card" id="case9'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to9(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more9(k){
 const f=ninth.review9.find(r=>r[0]===k),seg=ninth.reading9.find(r=>at(r[0],k))
 const cases=ninth.cases9.filter(r=>at(r[0],k)),refs=ninth.witness9.filter(r=>at(r[1],k))
 const gloss=ninth.gloss9.find(r=>r[0]===k)
 return '<div class="study"><h3>九校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames9.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (extra9.includes(k)?'<p>'+link('ninth.boundary','第四、八行共界比较')+'</p>':'')+
 (refs.length?'<details><summary>九校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
