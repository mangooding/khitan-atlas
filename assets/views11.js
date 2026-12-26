'use strict'
const open11=new Set(eleventh.review11.map(r=>r[0]))
const prev11=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading10')
const ref11=id=>link('proof11.'+id,id)
const to11=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method11='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/eleventh.md">证据与复算</a>'
const gap11=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'
function head11(){
 const rows=eleventh.cases11,groups=[...new Set(rows.map(r=>r[1]))]
 return '<p>此为十一校原稿。短式已得异体旁证，官号倒序说已撤回。见 '+link('twelfth','十二校订正')+'。</p><h2>“以诸号”后面为什么会换字</h2><p>万彬　第十一版　·　<a href="paper/xiao-xiaozhong.pdf#page=80">论文第80页起</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method11+'</p>'+
 '<div class="newbar">'+link('reading','十八行连读')+link('frames11','逐格查试线')+link('proof11',eleventh.witness11.length+'条对勘')+link('eleventh.suffix','十一行动词')+link('eleventh.boundary','遮字与笔界')+link('eleventh.sources','勘误')+link('eleventh.cases','21项校记')+'</div>'+
 '<h3>六碑十例，只有兄样分见三碑</h3>'+strip(range('K07.10-16'))+
 '<p>萧志第七行与《北大王墓志》17.27–30相同到第四形。昌允两处却从午前两形一直相同到午后第三形，末形有交笔，另记尤样。　'+ref11('B01')+'　'+ref11('B02')+'</p>'+
 table('午己之下 例数 起位 同形碑数',[['兄样',3,'萧7.12、祺15.46、北17.27',3],['坐样',2,'祺9.09、15.23',1],['牛样',2,'习涅6.05、18.16',1],['尤样',2,'昌允8.05、9.12',1],['E33D',1,'準31.11',1]])+
 '<p>撤去整座碑，按每碑每形一次计，十次都将猜成兄。只有三次合于实见。　三字后试断，第四字不据多数补。　<a href="data/hold11.tsv">逐碑检验</a></p>'+
 '<h3>两处换字各在一端</h3>'+table('志文 头两形 中间四形 末形',[['祺20.04–10','将　景','谷午益川','巾'],['祺22.48–54','景　将','谷午益川','巾'],['北16.13–19','景　将','谷午益川','右折']])+
 '<p>祺志两处交换前两形，祺、北两处只换末形。将、景用来记形。头两形的汉注各为将军、使相，尚不能拆为单字的读音。　'+ref11('C13')+'</p>'+
 '<h3 id="elevenSuffix">第十一行疑似动词，短式尚待实证</h3>'+strip(range('K11.13-19'))+
 table('中段 接122 接189-123',[['061-254-051','敌鲁31–9','仁先志'],['061-261-051','萧志试比，未证','敌鲁38–17']])+
 '<p>高、直足川、人盖山脚可试比 <i>bai-l-ha-ai</i>。另有生、赞、兴盛三组前部可换这两种尾。吴、罗曾用免职解敌鲁长式，语境不能移到萧志。　'+ref11('P03')+'　'+ref11('P08')+'　'+ref11('C06')+'</p>'+
 '<h3 id="elevenBoundary">从两侧各借两个字</h3><p>撤去整行，禁止照搬同一句，借来的两段也须出自不同行。497处只补中两处。第四行的於，来自17.01和10.31。第十六行的月，来自7.21和4.25。　'+ref11('C01')+'　<a href="data/score11.tsv">全部试数</a></p>'+
 '<img width="640" style="width:100%;max-width:640px" src="assets/ning11.svg" alt="宁样原图和平滑图试线">'+
 '<p>第十三行第十四位。A取原值，B作平滑。提案图下界由零变成一点。只列试线。　'+link('frames11.K13.14','复核本格')+'</p>'+
 '<h3 id="elevenSources">同词复引三次，也可能沿用同一误号</h3><p>两卷中同一词末号三次列341，一次列262。查印字和转写，拟从262。自动标出的130个位置单列，逐条校记另收23项拟校、6项存异、1项补录。　'+ref11('C08')+'　<a href="data/flags11.tsv">筛查表</a>　<a href="data/errata11.tsv">校记</a></p>'+
 '<h3 id="elevenCases">四个悬置位、十一处空框与六段未译文</h3><div class="jump">'+rows.map(r=>link('eleventh.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases11.tsv">下载本轮校记</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card11).join('')+'</div>'
}
function frame11(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+gap11(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames10.'+r[0],'对照十校')+'　'+to11(r[0])+'</p>'
}

function grid11(page){
 const f=page==='frames11',rows=f?eleventh.review11:eleventh.witness11
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:['大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>十一校图框 · 28 格</h2><p>28格仍存疑。A 为原图灰度，B 为平滑。数字是上界和下界分别至少须经过的亮点数。蓝线能避开亮点，橙线不能，红点标出障碍。每图两半分别用相应界线的局部阈值显示。　<a href="data/bridge11.tsv">全部路径</a>　<a href="data/review11.tsv">逐格复核</a></p>':
 '<h2>十一校对勘 · '+rows.length+' 条</h2><p>B04、B06、C13等已有订正，请参看<a href="#twelfth.sources">十二校</a>。　<a href="data/witness11.tsv">下载对勘表</a>　<a href="data/sources11.tsv">书目</a>　'+method11+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open11.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof11')+r[0]+'" data-basis="'+basis+'">'+(f?frame11(r):'<b>'+anchors(r[1])+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card11(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=eleventh.witness11.filter(w=>positions.some(k=>at(w[1],k))).map(w=>ref11(w[0]))
 return '<div class="card" id="case11'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to11(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more11(k){
 const f=eleventh.review11.find(r=>r[0]===k),seg=eleventh.reading11.find(r=>at(r[0],k))
 const cases=eleventh.cases11.filter(r=>at(r[0],k)),refs=eleventh.witness11.filter(r=>at(r[1],k))
 const gloss=eleventh.gloss11.find(r=>r[0]===k)
 return '<div class="study"><h3>十一校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames11.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K04.29','K16.24','K13.14'].includes(k)?'<p>'+link('eleventh.boundary','遮字与分界')+'</p>':'')+
 (refs.length?'<details><summary>十一校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
