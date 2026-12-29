'use strict'
const open27=new Set(twentyseventh.review27.map(r=>r[0]))
const prev27=html=>html.replace(/href="#reading(?=[."])/g,'href="#reading26')
const ref27=id=>link('proof27.'+id,id)
const to27=k=>link('reading.'+Number(k.slice(1,3)),'本行连读')
const method27='<a href="https://github.com/mangooding/khitan-atlas/blob/main/data/twentyseventh.md">证据与复算</a>'
const gap27=(k)=>'<img class="plots11" width="640" height="216" style="width:100%;height:auto;aspect-ratio:640/216" src="assets/bridge11.svg#'+k+'" alt="'+k+' 双图试线">'

function row27(i,visible){
 const r=twentyseventh.harmony27[i],label=r[0].replace(/^W0\./,'胡 ').replace(/^W1\./,'南院迪烈 ').replace(/^W3\./,'宣懿 ')
 const yes=r[6]!=='—',hasX=r[1].startsWith('162-339-033-254-')
 const shown=(r[6]==='1'?r[2]+' ':'')+r[5]
 return '<b>'+label+'</b>　'+(hasX?'从孝往下读':'从和字另查')+group24(r[1])+
 (visible?(yes?'<p>'+(r[6]==='1'?'中隔又字，再见和':'紧接和字')+'，末形为 '+r[5].split('-').pop()+'</p>'+group24(shown):'<p>'+(hasX?'以下两块未见和。':'另见和，未收入上列五处。')+' 后两块如下。</p>'+group24(r[2]+' '+r[3])):'<p>把后文遮住。这里会接哪一式？</p>')+
 '<p class="hint">'+ref27(yes?'E09':'E10')+'　'+link('proof27.E11','同尾的其他词')+'　<a href="data/harmony27.tsv">逐块原号</a></p>'
}
function redraw27(){
 const el=document.getElementById('show27')
 document.getElementById('panel27').innerHTML=row27(+document.getElementById('pick27').value,el.checked)
}
document.addEventListener('change',e=>{if(['pick27','show27'].includes(e.target.id))redraw27()})
function head27(){
 const rows=twentyseventh.cases27,groups=[...new Set(rows.map(r=>r[1]))]
 const ex=(title,words,note,id)=>'<div class="card" style="min-width:0;overflow-wrap:anywhere"><b>'+title+'</b>'+group24(words)+'<p>'+note+'　'+ref27(id)+'</p></div>'
 return '<h2>“四”所数的是谁</h2><p>万彬　第二十七版　·　<a href="paper/xiao-xiaozhong.pdf#page=242">论文第242–252页</a>　<a href="atlas/index.html">契丹大小字谱</a>　'+method27+'</p>'+
 '<div class="newbar">'+link('reading','逐行校读')+link('twentyseventh.sources','女眷与人数')+link('twentyseventh.suffix','孝与和')+link('twentyseventh.boundary','六段再读')+link('twentyseventh.cases','21 项校记')+link('proof27','49 条对勘')+link('frames27','28 格图框')+'</div>'+
 '<h3 id="twentysevenSources">两位妹妹，两位妻子</h3><p>《习涅》连叙两位妹妹的婚事，再写女眷二。接着交代长幼、父母与所生子女，才知这一对是妻子。《祺》另有两段嫁辞。若只数出嫁次数，尚须防止把再嫁的一人算成两人。　'+ref27('H03')+'　'+ref27('H07')+'</p>'+
 '<div class="gallery cases6">'+ex('高氏四与南院迪烈三十','021-247 295-123 166 373','女眷三，以下起长称。高氏九行把三换作二。','S05')+ex('同列稍后','311-151-290 134 373','孩子二，数后还是同一块。只存末两块，便无从认出数的是哪种亲属。','S06')+'</div>'+
 '<h3>萧志第十二行</h3>'+strip(range('K12.05-15'))+'<p>四的两边都未见九行的女眷三形。再往下读，隔五格才到大妻。三行有两处也写大妻，前一字分别是牛样和之，此处却是巾样。第十三、十四格可能收束上句，仍须保留领属成分下接的读法。　'+ref27('E02')+'　'+ref27('E15')+'　'+link('twentysixth.suffix','上版移界试验')+'</p>'+
 '<h3>同一个妻称，为什么排成两样</h3><p>把爱氏排本与两刊拓影分开看。第三妻、大妻各选两处，中间字在七、八行下从口，在十二、十四行下有内横。点位号查看上下文。</p><div class="gallery cases6">'+
 [['第三妻 · 七行三','K07.03'],['大妻 · 八行十','K08.10'],['大妻 · 十二行十六','K12.16'],['第三妻 · 十四行四','K14.04']].map(([title,k])=>'<div class="card">'+link(k,title)+'<div class="trio"><div>'+glyph(k)+'<small>阎刊</small></div><div>'+glyph(k,true)+'<small>提案图</small></div></div>'+'</div>').join('')+'</div>'+
 '<p>两两配对，只看上部，两刊都按称谓配得最好。只看下部，两刊都照排本字形配得最好。全格结果有分歧。这也提醒我们，复原第十二行词界时宜先查“大妻”的首尾两形。　'+ref27('E17')+'　'+ref27('E18')+'　<a href="data/pairing27.tsv">三种配法</a></p>'+
 '<h3 id="twentysevenSuffix">把“孝”以后的字遮起来</h3><p>《胡睹菫审密墓志铭》五次写到孝，末作 288 或 311-144，接下来的和字都收 341。末作 311-222，和字则收 361。试读第三十六行，再看四个单独出现的例子。以下按电子本列、块编号。</p>'+
 '<div class="card" id="trial27" style="max-width:720px;padding:18px;margin:16px auto;overflow-wrap:anywhere"><div style="display:flex;align-items:center;flex-wrap:wrap;gap:14px"><label>对读　<select id="pick27" style="font:inherit;max-width:100%">'+[0,1,2,4,5,3,6,7,8].map((i,n)=>'<option value="'+i+'"'+(i===5?' selected':'')+'>'+(n<5?'连用':'另见')+' · '+twentyseventh.harmony27[i][0].replace(/^W0\./,'胡 ').replace(/^W1\./,'迪烈 ').replace(/^W3\./,'宣懿 ')+'</option>').join('')+'</select></label><label><input type="checkbox" id="show27" checked> 显示后文</label></div><hr><div id="panel27" aria-live="polite">'+row27(5,true)+'</div></div>'+
 '<h3>第十一行能否读作殡</h3><div class="gallery cases6">'+ex('《仲》十七行和四十二行','060-261-051-122 061-254-051-122','两处前两形都不同，后文各有掩闭。使留、使止只作试读。','V09')+ex('同碑两个三字以下','167 180-254-341 167 180-254-140','一在授官语境，一在到墓以前。不能越过两块径译三墓。','V13')+ex('道宗的同位异刻','218-261-288 218-261-311-144','一处改写。三组同尾也见于别词，不能只凭词尾把254和261合并。','S01')+'</div>'+
 '<h3>照抄会改姓</h3><p>上下各有两格近似，按排本九成检得十六对，其中十四对中间也相近。另有一对在妻称与家女之间换姓。合格的补字方法，须容许此处有两个不同的答案。　'+ref27('E04')+'　<a href="data/rates27.tsv">遮字结果</a>　<a href="data/surround27.tsv">逐格参照</a></p>'+
 '<h3 id="twentysevenBoundary">六段再读</h3><div class="gallery cases6">'+rows.slice(15).map(r=>'<div class="card" style="min-width:0"><b>'+link('twentyseventh.'+r[0].slice(0,6),r[2])+'</b>　'+anchors(r[0])+strip(range(r[0]))+'<p>'+r[4]+'</p></div>').join('')+'</div>'+
 '<h3 id="twentysevenCases">四处悬字、十一空框与六段未译</h3><div class="jump">'+rows.map(r=>link('twentyseventh.'+r[0].slice(0,6),r[0])).join('　')+'</div><p><a href="data/cases27.tsv">逐项校记</a>　<a href="data/errata27.tsv">校误与存异</a>　<a href="data/small27.tsv">小字补订</a>　<a href="data/gloss27.tsv">大字补证</a></p>'+
 filter7(groups,false)+'<div id="results" class="gallery cases6">'+rows.map(card27).join('')+'</div>'
}

function neighbours27(k){
 const at=D.khitan.findIndex(r=>r[0]===k)
 if(at<0)return ''
 const near=D.khitan.slice(Math.max(0,at-1),at+2).map(r=>r[0]).filter(x=>x.slice(0,3)===k.slice(0,3))
 return '<details><summary style="cursor:pointer">连看本行相邻字</summary>'+strip(near)+'</details>'
}
function frame27(r){
 return '<div class="bar"><b>'+link(r[0])+'　'+r[1]+'</b><button type="button" class="zoom6" aria-expanded="false">放大对照</button></div>'+
 band4(r[0],true,true)+neighbours27(r[0])+gap27(r[0])+'<p>'+r[2]+'</p><p>'+r[3]+'</p><p class="hint">'+link('frames26.'+r[0],'对照二十六校')+'　'+to27(r[0])+'</p>'
}

function grid27(page){
 const f=page==='frames27',rows=f?twentyseventh.review27:twentyseventh.witness27
 const groups=f?[...new Set(['存疑',...rows.map(r=>r[1])])]:[...new Set(['孝','和睦','掩闭','习涅','女眷','祺','礼仪','254','仲','方土','弟样','合计','嫁','胡','令公','仁懿','试线','领属','换序','宗教','许王','男称','数字','四','穴','智先','墓','合取','铭','第四妻','二','四格','配偶','去世','换序','仲恭','礼事','四','智先','韩','女眷','阿撒里','弟样','江','长称','年龄','别胥','陵','礼','帝后','弟样','有出','权瘗','妻称','年龄','原分','掩','主句','动词','139-174','胡','敌鲁','妻','子','启','智先','宣懿','首妻','纪日','药师奴','年','婚配','启','时','亲属','详稳','官','字表','教','汉儿','印牌','许','智先','宣懿','礼','219','迪烈','仲志','051','仲','061','261','大字','小字','祺','北','昌允','敌鲁','準','木牍','写本','换尾','封','川','印形','遮'])].filter(w=>rows.some(r=>r.slice(1,6).join(' ').includes(w)))
 const intro=f?'<h2>二十七校图框复核 · 28 格</h2><p>本校逐格对读阎刊与提案本，保留原裁幅。在两刊原界量中央白笔，随灰度与取样宽度比上、下两边，详<a href="data/border27.tsv">逐边表</a>。可展开相邻字，另查旧测线。旧图在上、下两边各试一条从左到右的通路。图上保留十一校试线。两图按十五校旧裁幅，从上下左右相连的暗点中寻找最窄通路。1 表示有直隙，大于 1 表示须绕行，横线表示仍阻。　<a href="data/band16.tsv">原表</a>　'+method27+'</p>':'<h2>二十七校对勘</h2><p>点击位号回到校本。独立字表条目另标。　<a href="data/witness27.tsv">对勘表</a>　<a href="data/sources27.tsv">书目</a>　'+method27+'</p>'
 return intro+filter7(groups,f)+'<div id="results" class="gallery">'+rows.map(r=>{
  const basis=f?(open27.has(r[0])?'存疑 ':'')+r[1]:groups.filter(w=>r.slice(1,6).join(' ').includes(w)).join(' ')
  return '<div class="card" id="'+(f?'frame':'proof27')+r[0]+'" data-basis="'+basis+'">'+(f?frame27(r):'<b>'+(r[1]==='小字字表'?'<a href="atlas/index.html">小字字表</a>':anchors(r[1]))+'</b>'+evidence(r))+'</div>'
 }).join('')+'</div>'
}
function card27(r){
 const positions=r[0].split(' ').flatMap(range)
 const refs=twentyseventh.witness27.filter(w=>w[1]!=='小字字表'&&positions.some(k=>at(w[1],k))).map(w=>ref27(w[0]))
 return '<div class="card" id="case27'+positions[0]+'" data-basis="'+r[1]+'">'+anchors(r[0])+strip(positions)+record7(r)+
 '<p class="hint">'+to27(positions[0])+(refs.length?'　同位对勘　'+refs.join('　'):'')+'</p></div>'
}
function more27(k){
 const f=twentyseventh.review27.find(r=>r[0]===k),seg=twentyseventh.reading27.find(r=>at(r[0],k))
 const cases=twentyseventh.cases27.filter(r=>at(r[0],k)),refs=twentyseventh.witness27.filter(r=>at(r[1],k))
 const gloss=twentyseventh.gloss27.find(r=>r[0]===k)
 return '<div class="study"><h3>二十七校 · '+link('reading.'+Number(k.slice(1,3)),seg?seg[0]:k)+'</h3>'+
 (seg?'<p>'+seg[2]+'</p><p class="hint">'+seg[3]+'</p>':'')+
 (gloss?'<p><b><a href="atlas/index.html#'+k+'">'+gloss[1]+'</a></b>　'+gloss[2]+'</p><p class="hint">'+gloss[4]+'　'+gloss[3]+'</p>':'')+
 cases.map(record7).join('')+(f?'<p><b>'+link('frames27.'+k,'图框 · '+f[1])+'</b>　'+f[3]+'</p>':'')+
 (['K08.17','K16.16','K13.14','K12.14'].includes(k)?'<p>'+link('twentyseventh.boundary','六段再读')+'</p>':'')+
 (refs.length?'<details><summary>二十七校对勘 · '+refs.length+' 条</summary>'+refs.map(evidence).join('')+'</details>':'')+'</div>'
}
