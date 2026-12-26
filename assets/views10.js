'use strict'
const open10=new Set(tenth.review10.filter(r=>r[1]!=='暂界').map(r=>r[0]))
const prev10=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading9')
const ref10=id=>link('proof10.'+id,id)
const to10=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method10='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/tenth.md">证据与复算</a>'
function head10(){
 const rows=tenth.cases10,groups=[...new Set(rows.map(r=>r[1]))]
 const q=['午','己','之'],keys=range('K07.12-15')
 const four=(label,tail)=>[label,...q,tail]
 return '<h2>“以诸号”之后，另一方碑也写兄样</h2><p>万彬　第十版　·　<a href="paper/xiao-xiaozhong.pdf#page=71">论文第71页起</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method10+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames10','复核30格')+link('proof10',tenth.witness10.length+'条对勘')+link('tenth.suffix','封辞换尾')+link('tenth.boundary','第十八行')+link('tenth.sources','字表勘误')+link('tenth.cases','21项校记')+'</div>'+
 '<h3>相同的前三形与变化的第四形</h3>'+
 '<div class="compare10">'+table('所见位置 第一 第二 第三 第四',[
 four('习涅　6.05、18.16起','牛'),four('祺　9.09、15.23起','坐'),four('祺　15.46起','兄'),
 ['孝忠　7.12起',...keys.map((k,i)=>link(k,[...q,'兄'][i]))],['萧志拓影',...keys.map(k=>link(k,glyph(k)))]])+'</div>'+
 '<p>字名只记形。祺志第十五行有两种接法。同一行内第四形可换，隔碑又能接到同一形。萧志的兄样仍留在三形之后，不能单凭这个位置译作亲属。　'+ref10('B01')+'　'+link('ninth','回看九字重文')+'</p>'+
 '<h3 id="tenSuffix">两种开头，两种结尾，中间同是直足</h3>'+
 table('左字 直足＋E136 直足＋E45B',[['E4B7','3.23、3.34','10.15至15.11，共七处'],['E11E','27.18','27.37']])+
 '<p>上表为《耶律準墓志》各组三字起位。撤掉第二十七行，两种写法同时消失。撤掉第三行仍可从第二十七行查到E136与直足相接。仅据四格齐全，无法认定同词换尾。字母编号限于準志排本。　<a href="data/cloze10.tsv">遮字结果</a>　<a href="data/null10.tsv">打乱左右搭配的对照</a></p>'+
 '<h3>第十一行的动词候选</h3>'+strip(range('K11.14-18'))+
 '<p>末三字可试比 <i>bai-l-ha-ai</i>，小字举柩一词却作 <i>bai-d-ha-ai</i>。中间的原字分别是261与254。两形能否在本词互换，仍缺实例。　'+link('tenth.K11.14','查看本段')+'　'+ref10('P01')+'</p>'+
 '<h3 id="tenBoundary">同一条界，要从上下两格都能找到</h3>'+
 '<img src="assets/joint10.svg" style="display:block;width:100%;max-width:720px" alt="阎刊、提案的第十八行第七至八位与第十三行第十四位试界">'+
 '<p>左两图为第十八行欠、又两形，右两图为第十三行宁样。依次为阎刊、提案。蓝线表示两种局部阈值都通过的试界，红虚线示原界。　'+link('frames10.K18.07','对照上下格')+'　<a href="data/local10.tsv">阈值与余量</a></p>'+
 '<h3 id="tenSources">样图、印字、读音分开校</h3>'+
 '<p>旧表252与953的图分别是去样和山样。九校因图心偏上，把它们归在前一条。改按同页序号与印字，分别归入提案 <a href="atlas/index.html#N261">N261</a> 和 <a href="atlas/index.html#N948">N948</a>。　<a href="data/errata10.tsv">逐条校记</a></p>'+
 '<h3 id="tenCases">四个悬置位、十一处空框与六段未译文</h3><div class="jump">'+rows.map(r=>link('tenth.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases10.tsv">下载本轮校记</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card10).join('')+'</div>'
}
function frame10(r){
 const values=tenth.local10.filter(s=>s[0]===r[0]&&s[4]==='25')
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+table('图本 边 半格阈 整格阈 首通阈 余量',values.map(s=>[s[1],s[2],...s.slice(5)]))+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames9.'+r[0],'对照九校')+'　'+to10(r[0])+'</p>'
}
function grid10(page){
 const f=page==='frames10',rows=f?tenth.review10:tenth.witness10
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['大字','小字','祺','习涅','準','木牍','封','川','字表','拟音','遮'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十校图框 · '+rows.length+' 格</h2><p>暂圈 '+(rows.length-open10.size)+' 格，仍存疑 '+open10.size+' 格。红框供定位。取上下两格各四分之一高的交集，横向查共同宽度的88%。余量为较低的局部阈值减去首通阈值。负数表示未通。　'+link('tenth.boundary','看分界图')+'　<a href="data/review10.tsv">复核表</a></p>':
 '<h2>十校对勘 · '+rows.length+' 条</h2><p>点击位号回到萧志。　<a href="data/witness10.tsv">下载对勘表</a>　<a href="data/sources10.tsv">书目</a>　'+method10+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open10.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof10')+r[0]+'" data-basis="'+basis+'">'+(f?frame10(r):'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card10(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=tenth.witness10.filter(w=>positions.some(k=>at(w[1],k))).map(w=>ref10(w[0]))
 return '<div class="card" id="case10'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to10(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more10(k){
 const f=tenth.review10.find(r=>r[0]===k),seg=tenth.reading10.find(r=>at(r[0],k))
 const cases=tenth.cases10.filter(r=>at(r[0],k)),refs=tenth.witness10.filter(r=>at(r[1],k))
 const gloss=tenth.gloss10.find(r=>r[0]===k)
 return '<div class="study"><h3>十校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames10.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K18.07','K18.08','K13.14'].includes(k)?'<p>'+link('tenth.boundary','第十八、十三行分界')+'</p>':'')+
 (refs.length?'<details><summary>十校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
