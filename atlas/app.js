'use strict'
const $=s=>document.querySelector(s), A=largeData, pageSize=40
const db=[], keys=new Map(), sets={all:'合查',N:'大字',B:'异形',K:'萧志',S:'小字'}
const dims={N:['proposal',40,56],B:['babel',40,37],K:['third',32,16],S:['small',24,20]}
const source={N:'N5319 · 提案字表',B:'魏安 · 私用字形',K:'萧孝忠墓志 · 字位',S:'Unicode · 小字相关码位'}
const labels={all:'分库计条，含重见、异体和标记。',N:'N 为提案序号，FC 为原表内码，均非正式大字编码。',B:'E 号仅指 BabelStone Khitan Large Glyphs 的字体内部映射。',S:'按原字检索，另列五个暂归女真小字的字符及两个标记。',K:'字形据阎刊拓影，保留重见。点击可回原行。'}
const map='國国馬马龍龙鳳凤雞鸡歲岁號号軍军禮礼寧宁壽寿習习節节時时統统於于諸诸兒儿後后東东劉刘穩稳詳详聖圣孫孙縣县轄辖萬万闕阙書书學学齊齐遼辽頭头賀贺衛卫閏闰錄录風风'
const norm=t=>[...String(t).normalize('NFKC').toLowerCase()].map(c=>map.includes(c)?map[map.indexOf(c)|1]:c).join('').replace(/[·\s-]/g,'')
const lw=new Map(), tied=new Map(), append=(m,k,v)=>m.set(k,[...(m.get(k)||[]),v])
const F=typeof sixth==='undefined'?{}:sixth
const byId=rows=>new Map((rows||[]).map(r=>[r[0],r]))
const suppl=byId(F.suppsmall), cases=byId(F.cases6), oldCases=byId(A.cases5), review=byId(F.review6)
const V=typeof seventh==='undefined'?{}:seventh
const smallNow=byId(V.small7),reviewNow=byId(V.review7)
const canonical=s=>String(s).replace(/^N0+(\d+)$/,'N$1').replace(/^G(\d+)$/,(_,n)=>'G'+n.padStart(3,'0'))
const instances=new Map(),currentGloss=new Map(),topics=new Map(),traces=new Map(),samples=new Map(),oldHeads=new Map()
const sampleCodes=new Map(),sampleNos=new Map(),inputCode=v=>norm(v||'')
const W={...eighth,reading8:thirtyfourth.reading34,verdicts8:ninth.verdicts9,cases8:thirtyfourth.cases34,review8:thirtyfourth.review34}
const sNine=byId(ninth.small9),gNine=byId(ninth.gloss9),images9=new Map(),orig9=new Map()
const twins9=new Set(ninth.tied9)
const sThirtyfour=byId(thirtyfourth.small34),gThirtyfour=byId(thirtyfourth.gloss34)
const sThirtythree=byId(thirtythird.small33),gThirtythree=byId(thirtythird.gloss33)
const sThirtytwo=byId(thirtysecond.small32),gThirtytwo=byId(thirtysecond.gloss32)
const sThirtyone=byId(thirtyfirst.small31),gThirtyone=byId(thirtyfirst.gloss31)
const sThirty=byId(thirtieth.small30),gThirty=byId(thirtieth.gloss30)
const sTwentynine=byId(twentyninth.small29),gTwentynine=byId(twentyninth.gloss29)
const sTwentyeight=byId(twentyeighth.small28),gTwentyeight=byId(twentyeighth.gloss28)
const sTwentyseven=byId(twentyseventh.small27),gTwentyseven=byId(twentyseventh.gloss27)
const sTwentysix=byId(twentysixth.small26),gTwentysix=byId(twentysixth.gloss26)
const sTwentyfive=byId(twentyfifth.small25),gTwentyfive=byId(twentyfifth.gloss25)
const sTwentyfour=byId(twentyfourth.small24),gTwentyfour=byId(twentyfourth.gloss24)
const sTwentythree=byId(twentythird.small23),gTwentythree=byId(twentythird.gloss23)
const sTwentytwo=byId(twentysecond.small22),gTwentytwo=byId(twentysecond.gloss22)
const sTwentyone=byId(twentyfirst.small21),gTwentyone=byId(twentyfirst.gloss21)
const sTwenty=byId(twentieth.small20),gTwenty=byId(twentieth.gloss20)
const sNineteen=byId(nineteenth.small19),gNineteen=byId(nineteenth.gloss19)
const sEighteen=byId(eighteenth.small18),gEighteen=byId(eighteenth.gloss18)
const sSeventeen=byId(seventeenth.small17),gSeventeen=byId(seventeenth.gloss17)
const sSixteen=byId(sixteenth.small16),gSixteen=byId(sixteenth.gloss16)
const sFifteen=byId(fifteenth.small15),gFifteen=byId(fifteenth.gloss15)
const sFourteen=byId(fourteenth.small14),gFourteen=byId(fourteenth.gloss14)
const sThirteen=byId(thirteenth.small13),gThirteen=byId(thirteenth.gloss13)
const sTwelve=byId(twelfth.small12),gTwelve=byId(twelfth.gloss12)
const sEleven=byId(eleventh.small11),gEleven=byId(eleventh.gloss11),annex11=new Set(eleventh.add11)
const sTen=byId(tenth.small10),gTen=byId(tenth.gloss10)
const remap10=r=>{
 const fix=tenth.fix10.find(t=>t[0]===r[0]&&t[1]===r[1])
 if(!fix)return r
 return [fix[2],fix[3],...r.slice(2)]
}
const annex10=new Set(tenth.add10)
for(const r of [...ninth.links9.map(remap10),...ninth.tied9,...tenth.add10,...tenth.inner10,...eleventh.add11]){
 const id='N'+r[0]
 append(images9,id,r)
 append(orig9,r[3]+'.'+r[4],id)
 append(sampleNos,r[3],id)
}
const entries8=byId(W.small8.filter(r=>r[0]!=='U+18B07')),frames8=byId(W.review8),families8=byId(W.family8)
const gl8=new Map(),issues8=new Map(),comp8=new Map(),wj8=new Map()
for(const r of W.gloss8||[])append(gl8,canonical(r[0]),r)
for(const r of W.cases8||[])for(const id of positions(r[0]))append(issues8,id,r)
for(const r of smallData){
 const no=r[4].match(/WJ-(\d+)/)
 if(no)wj8.set(Number(no[1]),r[0])
}
// Every occurrence is kept, even when an initial demonstrative repeats.
const parallels8=[
 ['S01','仲志四十二行末至四十三行初','te ai te ／ sär te när te po-do','323 122 323 / 081 323 159 323 279-217','斜线为行界。卷一259页与卷二560页的复引有排形、编号之异，详八校校记。'],
 ['S03','高氏第二十一、二十四行','te i-ri-de','323 339-235-205','该号於。两行俱有235，校卷一259页所列号码。'],
 ['S04','详稳第十二行','t i-ri-s-er','247 339-235-244-341','以诸号。247在词干前独立一块，244、341在词干后。'],
 ['S06','显志第十二行','te sär-de','323 081-205','该月於。与仲志整串纪时只在时后加尾的写法相较。'],
 ['S07','小字人名 · 蒲速里','pu su û er','241-041-372-341','与宋志、智志两词前三形同，末形异。大字仅试配，另有蒲速斡之读。'],
 ['S07','宋志第十七行','pu-su-û-ul-g','241-041-372-366-334','庆。吴、罗2019年文第71页。'],
 ['S07','智志第八行','pu-su-û-ul-ci','241-041-372-366-162','兴。吴、罗2019年文第71页。']
]
for(const example of parallels8){
 const ids=[...example[3].matchAll(/\d{3}/g)].map(m=>wj8.get(Number(m[0])))
 for(const id of new Set(ids))if(id)append(comp8,id,example)
}
for(const [id,g] of A.khitan)append(instances,canonical(g),id)
for(const r of V.gloss7||[]){
 if(r[0]==='N1040')continue
 const head=canonical(r[0])
 for(const id of instances.get(head)||[head])append(currentGloss,id,r)
}
function positions(text){
 const ids=[]
 for(const m of String(text).matchAll(/(K\d\d\.)(\d\d)(?:[-–—](?:K\d\d\.)?(\d\d))?/g)){
  for(let i=+m[2];i<=+(m[3]||m[2]);i++)ids.push(m[1]+String(i).padStart(2,'0'))
 }
 return [...new Set(ids)]
}
for(const r of V.cases7||[])for(const id of positions(r[0]))append(topics,id,r)
for(const row of V.sample7||[]){
 const id='N'+Number(row[0])
 append(samples,id,row);append(oldHeads,String(Number(row[1])),id)
 append(sampleNos,String(Number(row[1])),id)
 if(row[5])append(sampleCodes,inputCode(row[5]),id)
}
const latestSamples8=new Map()
for(const row of W.verdicts8||[]){
 const [n,side,,,,k]=row
 const heads=orig9.get(n+'.'+side)||oldHeads.get(n)||[]
 if(k.startsWith('K'))append(sampleNos,n,k)
 for(const id of new Set([...heads,k]))append(latestSamples8,id,row)
}
for(const r of V.trace7||[]){
 const heads=oldHeads.get(String(Number(r[0])))||[]
 if(!W.verdicts8)append(sampleNos,String(Number(r[0])),r[5])
 for(const id of new Set([r[5],...heads]))append(traces,id,r)
}
const affairs=['U+18C46','U+18C37','U+18C34','U+18C66']
const titles=['U+18C64','U+18C23','U+18C37','U+18C66']
const newReading=id=>range(V.reading7,id)
const replaced=id=>/^K14\.(14|15|16)$/.test(id)
const trial=id=>/^K14\.2[6-9]$/.test(id)
const yqIds=['U+18C90','U+18C34'],fatherIds=['U+18C0D','U+18C34']
const yqNote='《萧大山和永清公主墓志》第14行有两处孩子字组。上段女三，下段男四。吴氏2005年与吴等2017年各引一处，不能据行号相同判为误引。男后为旧254，女后为旧247。'
const fatherNote='词表中“父”同用旧189、196、222三字。复数接旧254，与位处所格接旧205。两条是词表汇例，未能据此定位于同一碑行。'
const glosses=new Map(), pairs=new Map(), kane=new Map()
for(const r of F.gloss6||[])append(glosses,r[0],r)
for(const r of F.kane6||[])append(kane,String(r[0]),r)
for(const [n,b,desc] of F.links6||[]){
 const id='N'+Number(n)
 append(pairs,id,[b,desc]);append(pairs,b,[id,desc])
}
const caseLinks=r=>(r?.[3]||'').split(/[\s、,，]+/).filter(x=>/^N?\d+$/.test(x)).map(x=>'N'+Number(x.replace(/^N/,'')))
for(const r of A.liuwang)for(const x of r[1].split(' '))append(lw,x,r)
for(const r of A.khitan)if(r[9])for(const x of [r[9],...r[10].split(' ').filter(Boolean)])append(tied,x,r[0])
for(const r of [...oldCases.values(),...cases.values()])for(const x of caseLinks(r))append(tied,x,r[0])
for(const [id,rows] of topics)for(const r of rows)for(const x of caseLinks(r))append(tied,x,id)
const range=(rows,id)=>rows?.find(r=>id.slice(0,4)===r[0].slice(0,4)&&+id.slice(4)>=+r[0].slice(4,6)&&+id.slice(4)<=+r[0].slice(-2))
const phrase=id=>range(W.reading8,id)||newReading(id)||range(F.reading6,id)||range(A.reading5,id)||['','','','']
function add(t,i,id,r,title,sound,meaning,meta=[],links=[]){
 const s=suppl.get(id), notes=glosses.get(id)||[], pair=pairs.get(id)||[]
 const ks=t==='B'?r.flatMap(v=>kane.get(String(v[0]))||[]):[]
 const added=!!(s||notes.length||pair.length||ks.length||cases.has(id)||review.has(id))
 const extra=[...(s?.slice(1,5)||[]),...notes.flat(),...pair.flat(),...(cases.get(id)||[]),...(review.get(id)||[])]
 const sn=smallNow.get(id),gn=currentGloss.get(id)||[],tc=topics.get(id)||[],rev=reviewNow.get(id)
 const s8=entries8.get(id),n8=gl8.get(id)||[],t8=issues8.get(id)||[],v8=frames8.get(id),f8=families8.get(id)
 const s9=sNine.get(id),g9=gNine.get(id),i9=images9.get(id)||[]
 const s10=sTen.get(id),g10=gTen.get(id)
 const s11=sEleven.get(id),g11=gEleven.get(id)
 const s12=sTwelve.get(id),g12=gTwelve.get(id)
 const s13=sThirteen.get(id),g13=gThirteen.get(id)
 const s14=sFourteen.get(id),g14=gFourteen.get(id)
 const s15=sFifteen.get(id),g15=gFifteen.get(id)
 const s16=sSixteen.get(id),g16=gSixteen.get(id)
 const s34=sThirtyfour.get(id),g34=gThirtyfour.get(id)
 const thirtyfourthEdit=!!(s34||g34)
 extra.push(...(s34?.slice(1,5)||[]),...(g34||[]))
 const s33=sThirtythree.get(id),g33=gThirtythree.get(id)
 const thirtythirdEdit=!!(s33||g33)
 extra.push(...(s33?.slice(1,5)||[]),...(g33||[]))
 const s32=sThirtytwo.get(id),g32=gThirtytwo.get(id)
 const thirtysecondEdit=!!(s32||g32)
 extra.push(...(s32?.slice(1,5)||[]),...(g32||[]))















 const s31=sThirtyone.get(id),g31=gThirtyone.get(id)
 const thirtyfirstEdit=!!(s31||g31)
 extra.push(...(s31?.slice(1,5)||[]),...(g31||[]))














 const s30=sThirty.get(id),g30=gThirty.get(id)
 const thirtiethEdit=!!(s30||g30)
 extra.push(...(s30?.slice(1,5)||[]),...(g30||[]))













 const s29=sTwentynine.get(id),g29=gTwentynine.get(id)
 const twentyninthEdit=!!(s29||g29)
 extra.push(...(s29?.slice(1,5)||[]),...(g29||[]))












 const s28=sTwentyeight.get(id),g28=gTwentyeight.get(id)
 const twentyeighthEdit=!!(s28||g28)
 extra.push(...(s28?.slice(1,5)||[]),...(g28||[]))











 const s27=sTwentyseven.get(id),g27=gTwentyseven.get(id)
 const twentyseventhEdit=!!(s27||g27)
 extra.push(...(s27?.slice(1,5)||[]),...(g27||[]))










 const s26=sTwentysix.get(id),g26=gTwentysix.get(id)
 const twentysixthEdit=!!(s26||g26)
 extra.push(...(s26?.slice(1,5)||[]),...(g26||[]))









 const s25=sTwentyfive.get(id),g25=gTwentyfive.get(id)
 const twentyfifthEdit=!!(s25||g25)
 extra.push(...(s25?.slice(1,5)||[]),...(g25||[]))








 const s24=sTwentyfour.get(id),g24=gTwentyfour.get(id)
 const twentyfourthEdit=!!(s24||g24)
 extra.push(...(s24?.slice(1,5)||[]),...(g24||[]))







 const s23=sTwentythree.get(id),g23=gTwentythree.get(id)
 const twentythirdEdit=!!(s23||g23)
 extra.push(...(s23?.slice(1,5)||[]),...(g23||[]))






 const s22=sTwentytwo.get(id),g22=gTwentytwo.get(id)
 const twentysecondEdit=!!(s22||g22)
 extra.push(...(s22?.slice(1,5)||[]),...(g22||[]))





 const s21=sTwentyone.get(id),g21=gTwentyone.get(id)
 const twentyfirstEdit=!!(s21||g21)
 extra.push(...(s21?.slice(1,5)||[]),...(g21||[]))




 const s20=sTwenty.get(id),g20=gTwenty.get(id)
 const twentiethEdit=!!(s20||g20)
 extra.push(...(s20?.slice(1,5)||[]),...(g20||[]))



 const s19=sNineteen.get(id),g19=gNineteen.get(id)
 const nineteenthEdit=!!(s19||g19)
 extra.push(...(s19?.slice(1,5)||[]),...(g19||[]))


 const s18=sEighteen.get(id),g18=gEighteen.get(id)
 const eighteenthEdit=!!(s18||g18)
 extra.push(...(s18?.slice(1,5)||[]),...(g18||[]))

 const s17=sSeventeen.get(id),g17=gSeventeen.get(id)
 const seventeenthEdit=!!(s17||g17)
 extra.push(...(s17?.slice(1,5)||[]),...(g17||[]))
 const sixteenthEdit=!!(s16||g16||t8.length||v8)
 extra.push(...(s16?.slice(1,5)||[]),...(g16||[]))
 const fifteenthEdit=!!(s15||g15||t8.length||v8)
 extra.push(...(s15?.slice(1,5)||[]),...(g15||[]))
 const fourteenthEdit=!!(s14||g14||t8.length||v8)
 extra.push(...(s14?.slice(1,5)||[]),...(g14||[]))
 const thirteenthEdit=!!(s13||g13||t8.length||v8)
 extra.push(...(s13?.slice(1,5)||[]),...(g13||[]))
 const twelfthEdit=!!(s12||g12||t8.length||v8)
 extra.push(...(s12?.slice(1,5)||[]),...(g12||[]))
 const eleventhEdit=!!(s11||g11||t8.length||v8||i9.some(a=>annex11.has(a)))
 const tenthEdit=!!(s10||g10||tenth.review10.some(x=>x[0]===id)||t8.length)
 extra.push(...(s11?.slice(1,5)||[]),...(g11||[]))
 extra.push(...(s10?.slice(1,5)||[]),...(g10||[]))
 const revised=!!(s8||n8.length||f8),collated=!!(s9||g9||t8.length||v8)
 extra.push(...(s9?.slice(1,5)||[]),...(g9||[]),...i9.flat())
 for(const row of i9)extra.push('旧序'+row[3])
 if(t==='K')extra.push(...phrase(id))
 extra.push(...(s8?.slice(1,5)||[]),...n8.flat(),...t8.flat(),...(v8||[]),...(f8||[]),...(comp8.get(id)||[]).flat())
 if(f8)extra.push('分型'+f8[2],'初编'+f8[1])
 if(t==='K')extra.push(...(newReading(id)||[]))
 const trace=traces.get(id)||[],sampleRows=samples.get(id)||[]
 const updated=!!(sn||gn.length||tc.length||rev||trace.length||t==='K'&&(replaced(id)||trial(id)))
 extra.push(...(sn?.slice(1,5)||[]),...gn.flat(),...tc.flat(),...(rev||[]))
 for(const [,num,book,pg,code,entry] of sampleRows)extra.push('旧序'+num,'旧码'+entry,entry,code,'册'+book+'页'+pg)
 for(const [num,side,,,line,k,,,,,,,,status] of trace)extra.push('旧序'+num,side,line,k,status)
 if(replaced(id))extra.push('蒲速里 旧拟名撤回')
 if(trial(id))extra.push('试配')
 if(affairs.includes(id))extra.push('S01 诸事 ui-s-d-er 耶律奴墓志')
 if(titles.includes(id))extra.push('S04 诸号 诸名号 以诸号 i-ri-s-er')
 if(yqIds.includes(id))extra.push('R07 永清 女三 男四',yqNote)
 if(fatherIds.includes(id))extra.push('D63:32 a-abu-ñ-d a-abu-ñ-de',fatherNote)
 for(const [no,num,pg,word] of ks)extra.push('大字Kane'+num,'Kane'+num,word,'LW'+no)
 if(s){
  if(!r[6])title=s[2]||r[5]||s[1]||title
  sound=sound||s[1];meaning=meaning||s[2]
 }
 if(sn){
  sound=sn[1]||sound;meaning=sn[2]||meaning
  title=sn[2]||meaning||sn[1]||title
 }
 if(s8){
  sound=s8[1]||sound;meaning=s8[2]||meaning
  title=s8[2]||meaning||s8[1]||title
 }
 if(s9){
  sound=s9[1]||sound;meaning=s9[2]||meaning
  title=s9[2]||meaning||s9[1]||title
 }
 if(s10){
  sound=s10[1]||sound;meaning=s10[2]||meaning
  title=s10[2]||meaning||s10[1]||title
 }
 if(s11){
  sound=s11[1]||sound;meaning=s11[2]||meaning
  title=s11[2]||meaning||s11[1]||title
 }
 if(s12){
  sound=s12[1]||sound;meaning=s12[2]||meaning
  title=s12[2]||meaning||s12[1]||title
 }
 if(s13){
  sound=s13[1]||sound;meaning=s13[2]||meaning
  title=s13[2]||meaning||s13[1]||title
 }
 if(s14){
  sound=s14[1]||sound;meaning=s14[2]||meaning
  title=s14[2]||meaning||s14[1]||title
 }
 if(s15){
  sound=s15[1]||sound;meaning=s15[2]||meaning
  title=s15[2]||meaning||s15[1]||title
 }
 if(s16){
  sound=s16[1]||sound;meaning=s16[2]||meaning
  title=s16[2]||meaning||s16[1]||title
 }
 if(s17){
  sound=s17[1]||sound;meaning=s17[2]||meaning
  title=s17[2]||meaning||s17[1]||title
 }
 if(s18){
  sound=s18[1]||sound;meaning=s18[2]||meaning
  title=s18[2]||meaning||s18[1]||title
 }

 if(s19){
  sound=s19[1]||sound;meaning=s19[2]||meaning
  title=s19[2]||meaning||s19[1]||title
 }


 if(s20){
  sound=s20[1]||sound;meaning=s20[2]||meaning
  title=s20[2]||meaning||s20[1]||title
 }



 if(s21){
  sound=s21[1]||sound;meaning=s21[2]||meaning
  title=s21[2]||meaning||s21[1]||title
 }




 if(s22){
  sound=s22[1]||sound;meaning=s22[2]||meaning
  title=s22[2]||meaning||s22[1]||title
 }





 if(s23){
  sound=s23[1]||sound;meaning=s23[2]||meaning
  title=s23[2]||meaning||s23[1]||title
 }






 if(s24){
  sound=s24[1]||sound;meaning=s24[2]||meaning
  title=s24[2]||meaning||s24[1]||title
 }







 if(s25){
  sound=s25[1]||sound;meaning=s25[2]||meaning
  title=s25[2]||meaning||s25[1]||title
 }








 if(s26){
  sound=s26[1]||sound;meaning=meaning||s26[2]
  title=meaning||s26[2]||s26[1]||title
 }









 if(s27){
  sound=s27[1]||sound;meaning=meaning||s27[2]
  title=meaning||s27[2]||s27[1]||title
 }










 if(s28){
  sound=s28[1]||sound;meaning=meaning||s28[2]
  title=meaning||s28[2]||s28[1]||title
 }











 if(s29){
  sound=s29[1]||sound;meaning=meaning||s29[2]
  title=meaning||s29[2]||s29[1]||title
 }












 if(s30){
  sound=s30[1]||sound;meaning=meaning||s30[2]
  title=meaning||s30[2]||s30[1]||title
 }













 if(s31){
  sound=s31[1]||sound;meaning=meaning||s31[2]
  title=meaning||s31[2]||s31[1]||title
 }














 if(s32){
  sound=s32[1]||sound;meaning=id==='U+18BB7'?s32[2]:(meaning||s32[2])
  title=meaning||s32[2]||s32[1]||title
 }















 if(s33){
  sound=s33[1]||sound;meaning=s33[2]||meaning
  title=meaning||s33[2]||s33[1]||title
 }
 if(s34){
  sound=s34[1]||sound;meaning=s34[2]||meaning
  title=meaning||s34[2]||s34[1]||title
 }
 const candidate=[g34,g33,g32,g31,g30,g29,g28,g27,g26,g25,g24,g23,g22,g21,g20,g19,g18,g17,g16,g15,g14,g13,g12,g11,g10,g9,...n8,...gn,...notes].find(n=>n&&(n[1]||n[2]))
 if(!sound&&!meaning&&candidate&&t!=='K')title='候选 · '+(candidate[1]||candidate[2])
 const item={t,i,id,r,title,sound,meaning,links,added,updated,revised,collated,tenthEdit,eleventhEdit,twelfthEdit,thirteenthEdit,fourteenthEdit,fifteenthEdit,sixteenthEdit,seventeenthEdit,eighteenthEdit,nineteenthEdit,twentiethEdit,twentyfirstEdit,twentysecondEdit,twentythirdEdit,twentyfourthEdit,twentyfifthEdit,twentysixthEdit,twentyseventhEdit,twentyeighthEdit,twentyninthEdit,thirtiethEdit,thirtyfirstEdit,thirtysecondEdit,thirtythirdEdit,thirtyfourthEdit,
  find17:!!s17?.[2]?.startsWith('检形·'),
  wait17:t==='S'&&r[3]==='契丹小字'&&!(r[5]||s?.[1]||sn?.[1]||s8?.[1]||s9?.[1]||s10?.[1]||s11?.[1]||s12?.[1]||s13?.[1]||s14?.[1]||s15?.[1]||s16?.[1]||s17?.[1]||s18?.[1]||s19?.[1]||s20?.[1]||s21?.[1]||s22?.[1]||s23?.[1]||s24?.[1]||s25?.[1]||s26?.[1]||s27?.[1]||s28?.[1]||s29?.[1]||s30?.[1]||s31?.[1]||s32?.[1]||s33?.[1]||s34?.[1]),
  picture:i9.length>0,family:!!f8,parallel:comp8.has(id),
  reading:t==='S'?!!(r[5]||s?.[1]||sn?.[1]||s8?.[1]||s9?.[1]||s10?.[1]||s11?.[1]||s12?.[1]||s13?.[1]||s14?.[1]||s15?.[1]||s16?.[1]||s17?.[1]||s18?.[1]||s19?.[1]||s20?.[1]||s21?.[1]||s22?.[1]||s23?.[1]||s24?.[1]||s25?.[1]||s26?.[1]||s27?.[1]||s28?.[1]||s29?.[1]||s30?.[1]||s31?.[1]||s32?.[1]||s33?.[1]||s34?.[1]):!!sound,sampled:!!(i9.length||sampleRows.length||trace.length||latestSamples8.has(id)),pending:!!(v8&&v8[1]!=='暂界'),pending7:!!(rev&&rev[1]!=='暂界'),candidate:!!candidate,paired:!!pair.length,
  no:db.length,hay:norm([id,title,sound,meaning,...meta,...links,...extra].join('|'))}
 db.push(item);keys.set(id,item)
}
A.proposal.forEach((r,i)=>add('N',i,'N'+r[0],r,r[5]||r[4]||(r[3]?r[3]+' 画':r[1]),r[4],r[5],[r[1]],tied.get('N'+r[0])))
for(let i=0;i<1469;i++){
 const id=(0xe000+i).toString(16).toUpperCase(),rows=lw.get(id)||[],l=tied.get(id)||[]
 const s=rows.map(r=>r[2]).join('、'),m=rows.map(r=>r[4]||r[3]).join('、')
 add('B',i,id,rows,m||s||l[0]||'字形',s,m,[String.fromCodePoint(0xe000+i),...rows.map(r=>'LW'+r.join(' '))],l)
}
A.khitan.forEach((r,i)=>{
 const c=oldCases.get(r[0]),p=phrase(r[0]),v=cases.get(r[0])
 const links=[r[9],...r[10].split(' '),...caseLinks(c),...caseLinks(v),...(topics.get(r[0])||[]).flatMap(caseLinks)].filter(Boolean)
 const now=issues8.get(r[0])?.[0]||topics.get(r[0])?.[0],title=replaced(r[0])?'旧拟名撤回':trial(r[0])?'试配 · '+p[1]:r[2]||now?.[2]||p[1]||v?.[2]||c?.[2]
 add('K',i,r[0],r,title,'',r[2],[r[1],r[9],r[10],r[11],...p,...(c||[])],[...new Set(links)])
})
smallData.forEach((r,i)=>{
 const ex=A.codes5.filter(t=>t[1].split(' ').includes(r[0]))
 const reading=r[5]||r[7].match(/WJ 转写 ([^。]+)/)?.[1]||''
 add('S',i,r[0],r,r[6]||reading||r[3],reading,r[6],[r[1],r[3],r[4],r[7],...ex.flatMap(t=>[t[0],t[2]])])
})
function image(z){
 const [name,n,m]=dims[z.t]
 return '<i class="g" role="img" aria-label="'+z.id+'" style="background-image:url(../assets/'+name+'.png);background-size:'+n*100+'% '+m*100+'%;background-position:'+(z.i%n)*100/(n-1)+'% '+Math.floor(z.i/n)*100/(m-1)+'%"></i>'
}
const rel=(ids,sel)=>[...new Set(ids)].filter(k=>keys.has(k)).map(id=>'<button class="rel '+(id===sel?'current':'')+'" data-to="'+id+'">'+image(keys.get(id))+id+'</button>').join('')
const para=(name,t)=>t?'<p><b>'+name+'</b>'+t+'</p>':''
const ext=(u,t)=>'<a href="'+u+'" target="_blank" rel="noopener">'+t+' ↗</a>'
const dialog=$('#entry'),input=$('#q'), limit=$('#limit'), stroke=$('#stroke')
let active='all',page=1,visible=db,focusItem=null,pattern=null,origin='',scores=null
const esc=t=>String(t??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const panel=(heading,body)=>'<div class="supplement"><h3>'+heading+'</h3>'+body+'</div>'
const field=(name,value)=>para(name,esc(value))
const kanePage=pg=>ext('https://altaica.ru/LIBRARY/khitan/Kane_The%20Kitan%20Language%20and%20Script%20%28HdO%208-19%29_2009.pdf#page='+(Number(pg)+14),'Kane 2009 第 '+esc(pg)+' 页')
function supplement(id){
 let h=''
 const s=suppl.get(id),c=cases.get(id),v=review.get(id)
 if(s){
  const [,snd,meaning,note,cite,url]=s
  h+=panel('六校 · 小字补录',field('增补拟音',snd)+field('单字义或用法',meaning)+field('校记',note)
   +para('依据',esc(cite))+'<p>'+ext(esc(url),'查阅原文')+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/suppsmall.md','查补校凡例')+'</p>')
 }
 if(yqIds.includes(id)){
  h+=panel('R07 · 《永清》同一行的两条引文','<p>'+yqNote+'</p>'
   +para('女三',ext('https://altaica.ru/LIBRARY/khitan/Wu%20Yingzhe_A%20Study%20of%20the%20Grammatical%20Categories%20of%20Khitan%20Nominals%20%28%E5%A5%91%E4%B8%B9%E8%AF%AD%E9%9D%99%E8%AF%8D%E8%AF%AD%E6%B3%95%E8%8C%83%E7%95%B4%E7%A0%94%E7%A9%B6%29%20%28%D0%B4%D0%B8%D1%81%D1%81%D0%B5%D1%80%D1%82%D0%B0%D1%86%D0%B8%D1%8F%29%20%28%D0%BD%D0%B0%20%D0%BA%D0%B8%D1%82%D0%B0%D0%B9%D1%81%D0%BA%D0%BE%D0%BC%29_2005.pdf#page=107','吴英喆 2005 第101页'))
   +rel(['U+18B1D','U+18C3A','U+18BBD','U+18CB2','U+18BA2','U+18BD9'],id)
   +para('男四',ext('https://real.mtak.hu/56023/1/062.2017.70.2.5.pdf#page=10','吴等 2017 第226页'))
   +rel(['U+18C90','U+18C34','U+18BBD','U+18CB2','U+18BA2','U+18C83'],id)
   +'<p>'+ext('https://altaica.ru/LIBRARY/khitan/Wu%20Yingzhe_The%20State%20of%20Khitan%20Small%20Script%20Studies%20%28%E5%A5%91%E4%B8%B9%E5%B0%8F%E5%AD%97%E7%A0%94%E7%A9%B6%E5%AE%9F%E6%85%8B%29%20%28presentation%29%20%28%D0%BD%D0%B0%20%D1%8F%D0%BF%D0%BE%D0%BD%D1%81%D0%BA%D0%BE%D0%BC%29.pdf#page=26','全拓第26页')+ext('../#sixth','核对六校校记')+'</p>')
 }
 if(fatherIds.includes(id)){
  const father=['U+18BFA','U+18C02','U+18C15']
  h+=panel('D63 · “父”的两种加尾','<p>'+fatherNote+'</p>'
   +para('复数','a-abu-ñ-d')+rel([...father,'U+18C34'],id)
   +para('与位处所格','a-abu-ñ-de')+rel([...father,'U+18C0D'],id)
   +'<p>'+ext('https://real.mtak.hu/191471/1/062-article-p23.pdf#page=10','Róna-Tas、Bai 2023 第32页 a-abu-ñ 条')+'</p>')
 }
 for(const [,word,sound,cite,limit] of glosses.get(id)||[]){
  const refs=(limit.match(/N\d+/g)||[]).filter(n=>n!==id)
  h+=panel(word||sound?'六校 · 音义候选':'六校 · 图样校记',field('义或功能',word)+field('拟音',sound)+field('出处',cite)+field('限度',limit)+rel(refs))
 }
 if(c)h+=panel('六校 · '+esc(c[1]),field('证据所及',c[2])+field('比形',c[3])+field('结论',c[4])
  +field('书证',c[5])+'<p>'+ext('../#sixth','核对六校校记')+'</p>')
 if(v)h+=panel('六校 · 图框复核',field('判断',v[1])+field('依据',v[2])+'<p>'+ext('../#frames6','查看复核记录')+'</p>')
 if(pairs.has(id)){
  h+=panel('六校 · 提案与魏安字形互查','<p class="muted">仅供比形。两边的音义各依本条书证。</p>'
   +pairs.get(id).map(([k,desc])=>'<div class="pair">'+rel([k])+'<p>'+esc(desc)+'</p></div>').join(''))
 }
 return h
}
function part8(seq,id){
 return '<div class="words8">'+seq.split(' ').map(block=>{
  if(block==='/')return '<span aria-label="原文行界">／</span>'
  return '<span>'+block.split('-').map(n=>rel([wj8.get(Number(n))],id)).join('')+'</span>'
 }).join('')+'</div>'
}
function edition34(z){
 const id=z.id,s=sThirtyfour.get(id),g=gThirtyfour.get(id)
 let html=''
 if(s)html+=panel('三十四校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/thirtyfourth.md','校勘说明')+'</p>')
 if(g)html+=panel('三十四校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof34.'+(g[3].split('三十四校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查三十四校原证')+'</p>')
 if(thirtyfourth.review34.some(r=>r[0]===id))html+=panel('三十四校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames34.'+id,'查逐字复核')+'</p>')
 if(['K13.35','K14.13','K14.25','K15.06','K15.16','K15.17','K15.18'].includes(id))html+=panel('石婆与子称',ext('../#thirtyfourth','查三十四校分词')+'<img width="100%" src="../assets/joins34.png" alt="萧志与準志对读">')
 if(['K12.10','K12.11','K12.12','K12.13','K12.14'].includes(id))html+=panel('四与大妻',ext('../#thirtyfourth.sources','查四与使留')+'　'+ext('../data/seams34.tsv','两格试移'))
 return html
}
function edition33(z){
 const id=z.id,s=sThirtythree.get(id),g=gThirtythree.get(id)
 let html=''
 if(s)html+=panel('三十三校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/thirtythird.md','校勘说明')+'</p>')
 if(g)html+=panel('三十三校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof33.'+(g[3].split('三十三校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查三十三校原证')+'</p>')
 if(!thirtyfourth.review34.some(r=>r[0]===id)&&thirtythird.review33.some(r=>r[0]===id))html+=panel('三十三校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames33.'+id,'查逐字复核')+'</p>')
 if(['K12.10','K12.11','K12.12','K12.13','K12.14'].includes(id))html+=panel('四与大妻',ext('../#thirtythird.sources','查四前四格')+'　'+ext('../data/audit33.tsv','两版界线'))
 return html
}
function edition32(z){
 const id=z.id,s=sThirtytwo.get(id),g=gThirtytwo.get(id)
 let html=''
 if(s)html+=panel('三十二校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/thirtysecond.md','校勘说明')+'</p>')
 if(g)html+=panel('三十二校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof32.'+(g[3].split('三十二校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查三十二校原证')+'</p>')
 if(!thirtyfourth.review34.some(r=>r[0]===id)&&!thirtythird.review33.some(r=>r[0]===id)&&thirtysecond.review32.some(r=>r[0]===id))html+=panel('三十二校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames32.'+id,'查逐字复核')+'</p>')
 if(['K12.10','K12.11','K12.12','K12.13','K12.14'].includes(id))html+=panel('四与大妻',ext('../#thirtysecond.sources','查四的三种断法')+'　'+ext('../data/frames32.tsv','九次裁边'))
 return html
}















function edition31(z){
 const id=z.id,s=sThirtyone.get(id),g=gThirtyone.get(id)
 let html=''
 if(s)html+=panel('三十一校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/thirtyfirst.md','校勘说明')+'</p>')
 if(g)html+=panel('三十一校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof31.'+(g[3].split('三十一校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查三十一校原证')+'</p>')
 if(!thirtyfourth.review34.some(r=>r[0]===id)&&!thirtythird.review33.some(r=>r[0]===id)&&!thirtysecond.review32.some(r=>r[0]===id)&&thirtyfirst.review31.some(r=>r[0]===id))html+=panel('三十一校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames31.'+id,'查逐字复核')+'</p>')
 if(['K12.10','K12.11','K12.12','K12.13','K12.14'].includes(id))html+=panel('四与大妻',ext('../#thirtyfirst.sources','查四的三种断法')+'　'+ext('../data/mask31.tsv','邻格复核'))
 return html
}














function edition30(z){
 const id=z.id,s=sThirty.get(id),g=gThirty.get(id)
 let html=''
 if(s)html+=panel('三十校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/thirtieth.md','校勘说明')+'</p>')
 if(g)html+=panel('三十校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof30.'+(g[3].split('三十校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查三十校原证')+'</p>')
 if(!thirtyfourth.review34.some(r=>r[0]===id)&&!thirtythird.review33.some(r=>r[0]===id)&&!thirtysecond.review32.some(r=>r[0]===id)&&!thirtyfirst.review31.some(r=>r[0]===id)&&thirtieth.review30.some(r=>r[0]===id))html+=panel('三十校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames30.'+id,'查逐字复核')+'</p>')
 if(['K12.10','K12.11','K12.12','K12.13','K12.14'].includes(id))html+=panel('四与大妻',ext('../#thirtieth.sources','查四的三种断法')+'　'+ext('../data/local30.tsv','中央取形互查'))
 return html
}













function edition29(z){
 const id=z.id,s=sTwentynine.get(id),g=gTwentynine.get(id)
 let html=''
 if(s)html+=panel('二十九校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentyninth.md','校勘说明')+'</p>')
 if(g)html+=panel('二十九校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof29.'+(g[3].split('二十九校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查二十九校原证')+'</p>')
 if(!thirtyfourth.review34.some(r=>r[0]===id)&&!thirtythird.review33.some(r=>r[0]===id)&&!thirtysecond.review32.some(r=>r[0]===id)&&!thirtyfirst.review31.some(r=>r[0]===id)&&!thirtieth.review30.some(r=>r[0]===id)&&twentyninth.review29.some(r=>r[0]===id))html+=panel('二十九校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames29.'+id,'查逐字复核')+'</p>')
 if(['K12.10','K12.11','K12.12','K12.13','K12.14'].includes(id))html+=panel('四与大妻',ext('../#twentyninth.sources','查四的三种断法')+'　'+ext('../data/blind29.tsv','中央取形互查'))
 return html
}












function edition28(z){
 const id=z.id,s=sTwentyeight.get(id),g=gTwentyeight.get(id)
 let html=''
 if(s)html+=panel('二十八校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentyeighth.md','校勘说明')+'</p>')
 if(g)html+=panel('二十八校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof28.'+(g[3].split('二十八校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查二十八校原证')+'</p>')
 if(!twentyninth.review29.some(r=>r[0]===id)&&twentyeighth.review28.some(r=>r[0]===id))html+=panel('二十八校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames28.'+id,'查逐字复核')+'</p>')
 if(['K12.10','K12.11','K12.12','K12.13','K12.14'].includes(id))html+=panel('四与大妻',ext('../#twentyeighth.sources','查四的三种断法')+'　'+ext('../data/edges28.tsv','中央取形互查'))
 return html
}











function edition27(z){
 const id=z.id,s=sTwentyseven.get(id),g=gTwentyseven.get(id)
 let html=''
 if(s)html+=panel('二十七校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentyseventh.md','校勘说明')+'</p>')
 if(g)html+=panel('二十七校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof27.'+(g[3].split('二十七校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查二十七校原证')+'</p>')
 if(!twentyeighth.review28.some(r=>r[0]===id)&&twentyseventh.review27.some(r=>r[0]===id))html+=panel('二十七校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames27.'+id,'查逐字复核')+'</p>')
 if(['K12.10','K12.11','K12.12','K12.13','K12.14'].includes(id))html+=panel('四与大妻',ext('../#twentyseventh.sources','查女眷、子女与数词的次序')+'　'+ext('../data/surround27.tsv','逐位遮字'))
 return html
}










function edition26(z){
 const id=z.id,s=sTwentysix.get(id),g=gTwentysix.get(id)
 let html=''
 if(s)html+=panel('二十六校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentysixth.md','校勘说明')+'</p>')
 if(g)html+=panel('二十六校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof26.'+(g[3].split('二十六校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查二十六校原证')+'</p>')
 if(!twentyseventh.review27.some(r=>r[0]===id)&&twentysixth.review26.some(r=>r[0]===id))html+=panel('二十六校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames26.'+id,'查逐字复核')+'</p>')
 if(['K12.10','K12.11','K12.12','K12.13','K12.14'].includes(id))html+=panel('原拓分界',ext('../#twentysixth.suffix','移动红线，比较两刊的近形名次')+'　'+ext('../data/tail26.tsv','查第十三、十四格'))
 return html
}









function edition25(z){
 const id=z.id,s=sTwentyfive.get(id),g=gTwentyfive.get(id)
 let html=''
 if(s)html+=panel('二十五校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+s[5].split(/\s+/).map((u,i)=>ext(esc(u),'原页'+(i+1))).join('　')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentyfifth.md','校勘说明')+'</p>')
 if(g)html+=panel('二十五校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof25.'+(g[3].split('二十五校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查二十五校原证')+'</p>')
 if(!twentysixth.review26.some(r=>r[0]===id)&&twentyfifth.review25.some(r=>r[0]===id))html+=panel('二十五校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames25.'+id,'查逐字复核')+'</p>')
 return html
}








function edition24(z){
 const id=z.id,s=sTwentyfour.get(id),g=gTwentyfour.get(id)
 let html=''
 if(s)html+=panel('二十四校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentyfourth.md','校勘说明')+'</p>')
 if(g)html+=panel('二十四校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof24.'+(g[3].split('二十四校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查二十四校原证')+'</p>')
 if(!twentyfifth.review25.some(r=>r[0]===id)&&twentyfourth.review24.some(r=>r[0]===id))html+=panel('二十四校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames24.'+id,'查逐字复核')+'</p>')
 return html
}







function edition23(z){
 const id=z.id,s=sTwentythree.get(id),g=gTwentythree.get(id)
 let html=''
 if(s)html+=panel('二十三校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentythird.md','校勘说明')+'</p>')
 if(g)html+=panel('二十三校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof23.'+(g[3].split('二十三校').pop().match(/[EHVS]\d{2}/)||['E01'])[0],'查二十三校原证')+'</p>')
 if(!twentyfourth.review24.some(r=>r[0]===id)&&twentythird.review23.some(r=>r[0]===id))html+=panel('二十三校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames23.'+id,'查逐字复核')+'</p>')
 return html
}






function edition22(z){
 const id=z.id,s=sTwentytwo.get(id),g=gTwentytwo.get(id)
 let html=''
 if(s)html+=panel('二十二校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentysecond.md','校勘说明')+'</p>')
 if(g)html+=panel('二十二校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof22.'+(g[3].split('二十二校').pop().match(/[ETVS]\d{2}/)||['E01'])[0],'查二十二校原证')+'</p>')
 if(!twentythird.review23.some(r=>r[0]===id)&&twentysecond.review22.some(r=>r[0]===id))html+=panel('二十二校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames22.'+id,'查逐字复核')+'</p>')
 return html
}





function edition21(z){
 const id=z.id,s=sTwentyone.get(id),g=gTwentyone.get(id)
 let html=''
 if(s)html+=panel('二十一校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentyfirst.md','校勘说明')+'</p>')
 if(g)html+=panel('二十一校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof21.'+(g[3].split('二十一校').pop().match(/[BEG]\d{2}/)||['E01'])[0],'查二十一校原证')+'</p>')
 if(!twentysecond.review22.some(r=>r[0]===id)&&twentyfirst.review21.some(r=>r[0]===id))html+=panel('二十一校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames21.'+id,'查最窄通路')+'</p>')
 return html
}




function edition20(z){
 const id=z.id,s=sTwenty.get(id),g=gTwenty.get(id)
 let html=''
 if(s)html+=panel('二十校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/twentieth.md','校勘说明')+'</p>')
 if(g)html+=panel('二十校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof20.'+(g[3].split('二十校').pop().match(/[BEG]\d{2}/)||['E01'])[0],'查二十校原证')+'</p>')
 if(!twentyfirst.review21.some(r=>r[0]===id)&&twentieth.review20.some(r=>r[0]===id))html+=panel('二十校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames20.'+id,'查最窄通路')+'</p>')
 return html
}



function edition19(z){
 const id=z.id,s=sNineteen.get(id),g=gNineteen.get(id)
 let html=''
 if(s)html+=panel('十九校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/nineteenth.md','校勘说明')+'</p>')
 if(g)html+=panel('十九校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof19.'+(g[3].split('十九校').pop().match(/[BEG]\d{2}/)||['E01'])[0],'查十九校原证')+'</p>')
 if(!twentieth.review20.some(r=>r[0]===id)&&nineteenth.review19.some(r=>r[0]===id))html+=panel('十九校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames19.'+id,'查最窄通路')+'</p>')
 return html
}


function edition18(z){
 const id=z.id,s=sEighteen.get(id),g=gEighteen.get(id)
 let html=''
 if(s)html+=panel('十八校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small18.md','校勘说明')+'</p>')
 if(g)html+=panel('十八校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof18.'+(g[3].split('十八校').pop().match(/[BEG]\d{2}/)||['E01'])[0],'查十八校原证')+'</p>')
 if(!nineteenth.review19.some(r=>r[0]===id)&&eighteenth.review18.some(r=>r[0]===id))html+=panel('十八校逐格对读 · 原分界线','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames18.'+id,'查最窄通路')+'</p>')
 return html
}

function edition17(z){
 const id=z.id,s=sSeventeen.get(id),g=gSeventeen.get(id)
 let html=''
 if(s)html+=panel('十七校 · 小字原字',field('读法',s[1])+field('释义、用法或检形',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small17.md','校勘说明')+'</p>')
 if(g)html+=panel('十七校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof17.'+(g[3].split('十七校').pop().match(/[BEG]\d{2}/)||['E01'])[0],'查十七校原证')+'</p>')
 if(!eighteenth.review18.some(r=>r[0]===id)&&seventeenth.review17.some(r=>r[0]===id))html+=panel('十六校图框沿用 · 最窄通路','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames17.'+id,'查最窄通路')+'</p>')
 return html
}
function edition16(z){
 const id=z.id,s=sSixteen.get(id),g=gSixteen.get(id)
 let html=''
 if(s)html+=panel('十六校 · 小字原字',field('读法',s[1])+field('释义或用法',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small16.md','校勘说明')+'</p>')
 if(g)html+=panel('十六校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof16.'+(g[3].match(/[BPCS]\d{2}/)||['C01'])[0],'查十六校原证')+'</p>')
 if(!seventeenth.review17.some(r=>r[0]===id)&&sixteenth.review16.some(r=>r[0]===id))html+=panel('十一校试线与十六校最窄通路','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames17.'+id,'查最窄通路')+'</p>')
 return html
}
function edition15(z){
 const id=z.id,s=sFifteen.get(id),g=gFifteen.get(id)
 let html=''
 if(s)html+=panel('十五校 · 小字原字',field('读法',s[1])+field('释义或用法',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small15.md','校勘说明')+'</p>')
 if(g)html+=panel('十五校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof15.'+(g[3].match(/[BPCS]\d{2}/)||['C01'])[0],'查十五校原证')+'</p>')
 if(!sixteenth.review16.some(r=>r[0]===id)&&fifteenth.review15.some(r=>r[0]===id))html+=panel('十一校试线与十五校侧缘复核','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames17.'+id,'查侧缘复核')+'</p>')
 return html
}
function edition14(z){
 const id=z.id,s=sFourteen.get(id),g=gFourteen.get(id)
 let html=''
 if(s)html+=panel('十四校 · 小字原字',field('读法',s[1])+field('释义或用法',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small14.md','校勘说明')+'</p>')
 if(g)html+=panel('十四校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof14.'+(g[3].match(/[BPCS]\d{2}/)||['C01'])[0],'查十四校原证')+'</p>')
 if(!fifteenth.review15.some(r=>r[0]===id)&&fourteenth.review14.some(r=>r[0]===id))html+=panel('十一校试线与十四校改判点','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames17.'+id,'查侧缘复核')+'</p>')
 return html
}
function edition13(z){
 const id=z.id,s=sThirteen.get(id),g=gThirteen.get(id)
 let html=''
 if(s)html+=panel('十三校 · 小字原字',field('读法',s[1])+field('释义或用法',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small13.md','校勘说明')+'</p>')
 if(g)html+=panel('十三校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof13.'+(g[3].match(/[BPCS]\d{2}/)||['C01'])[0],'查十三校原证')+'</p>')
 if(!fourteenth.review14.some(r=>r[0]===id)&&thirteenth.review13.some(r=>r[0]===id))html+=panel('十一校试线与十三校间隙','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames17.'+id,'查间隙宽度')+'</p>')
 return html
}
function edition12(z){
 const id=z.id,s=sTwelve.get(id),g=gTwelve.get(id)
 let html=''
 if(s)html+=panel('十二校 · 小字原字',field('读法',s[1])+field('释义或用法',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small12.md','校勘说明')+'</p>')
 if(g)html+=panel('十二校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof12.'+(g[3].match(/[BPCS]\d{2}/)||['C01'])[0],'查十二校原证')+'</p>')
 if(!thirteenth.review13.some(r=>r[0]===id)&&twelfth.review12.some(r=>r[0]===id))html+=panel('十一校试线与十二校余量','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames17.'+id,'查四邻和八邻余量')+'</p>')
 return html
}
function edition11(z){
 const id=z.id,s=sEleven.get(id),g=gEleven.get(id)
 let html=''
 if(s)html+=panel('十一校 · 小字原字',field('读法',s[1])+field('释义或用法',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small11.md','校勘说明')+'</p>')
 if(g)html+=panel('十一校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof11.'+(g[3].match(/[BPCS]\d{2}/)||['C01'])[0],'查十一校原证')+'</p>')
 if(!twelfth.review12.some(r=>r[0]===id)&&eleventh.review11.some(r=>r[0]===id))html+=panel('上界与下界','<img width="100%" style="aspect-ratio:640/216" alt="两版分界图" src="../assets/bridge11.svg#'+id+'"><p>'+ext('../#frames17.'+id,'查原图和平滑图的试线')+'</p>')
 return html
}
function edition10(z){
 const id=z.id,s=sTen.get(id),g=gTen.get(id)
 let html=''
 const archived=tenth.review10.find(r=>r[0]===id)
 if(archived)html+=panel('十校 · 图框记录',field('判断',archived[1])+field('观察',archived[3])+'<p>'+ext('../#frames10.'+id,'对照十校图框')+'</p>')
 if(s)html+=panel('十校 · 小字原字',field('读法',s[1])+field('释义或用法',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small10.md','校勘说明')+'</p>')
 if(g)html+=panel('十校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('依据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof10.'+(g[3].match(/[BPCS]\d{2}/)||['C01'])[0],'查十校原证')+'</p>')
 if(['K18.07','K18.08','K13.14'].includes(id))html+=panel('局部阈值与共界','<img width="100%" alt="第十八行和第十三行试界" src="../assets/joint10.svg"><p>'+ext('../#tenth.boundary','查分笔记录')+'</p>')
 return html
}
function edition9(z){
 const id=z.id,s=sNine.get(id),g=gNine.get(id)
 let html=''
 if(s)html+=panel('九校 · 小字原字',field('读法',s[1])+field('释义或用法',s[2])+field('校记',s[3])+field('出处',s[4])+'<p>'+ext(esc(s[5]),'核对原页')+'　'+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small9.md','九校小字校勘')+'</p>')
 if(g)html+=panel('九校 · '+esc(id),field('释义或位置',g[1])+field('比音',g[2])+field('所据',g[3])+field('限度',g[4])+'<p>'+ext('../#proof9.'+(g[3].match(/[BPCS]\d{2}/)||['C01'])[0],'查对勘记录')+'</p>')
 if(['K04.13','K04.14','K08.01','K08.02','N689'].includes(id))html+=panel('第四行与第八行','<img width="100%" alt="两行四图分笔" src="../assets/join9.svg"><p>'+ext('../#ninth.boundary','查中间两横的分界')+'</p>')
 for(const r of images9.get(id)||[]){
  const [,side,page,no,part,book,pg,origin,sim]=r
  html+=panel('图样 · 提案图'+side+' 与旧序'+no+' 图'+part,field('原注',origin)+field('图像相关',sim)+(annex11.has(r)?'<p>十一校目验备查。十校未收项为'+esc(r[12])+'，印字分 '+esc(r[10])+'。仅列样图近似，读音不得移用。</p>':annex10.has(r)?'<p>十校补查。双向互指，印字分 '+esc(r[10])+'。'+esc(r[12])+'。暂列图源，读音另核。</p>':twins9.has(r)?'<p>旧表有完全相同的副图。以下逐栏列出，同一幅图只作一份证据。</p>':'<p>仅据缩图查来源，异形、释音仍分列。</p>')+'<p>'+ext('https://www.unicode.org/wg2/docs/n4631%20'+book+'of5.pdf#page='+pg,'旧表第'+book+'册第'+pg+'页')+'　'+ext('https://www.unicode.org/wg2/docs/n5319-KhitanLargeScriptEncoding.pdf#page='+page,'提案第'+page+'页')+'</p>')
 }
 return html
}
function edition8(z){
 const {id,t}=z,s=entries8.get(id),v=frames8.get(id),f=families8.get(id)
 let h=''
 if(s){
  const [,snd,meaning,note,cite,url]=s
  h+=panel('八校 · 小字原字',field('拟音或读法',snd)+field('单字义或用法',meaning)+field('校记',note)
   +field('依据',cite)+'<p>'+ext(esc(url),'核对原页')+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small8.md','查看八校凡例')+'</p>')
 }
 for(const [tag,heading,reading,seq,note] of comp8.get(id)||[]){
  h+=panel('八校 · '+esc(heading),field('旧号',seq)+part8(seq,id)+field('词组读法',reading)
   +'<p>'+esc(note)+' '+ext('../#proof8.'+tag,'对勘 '+tag)+'</p>')
 }
 for(const [no,side,book,page,line,k,rate,method,status] of latestSamples8.get(id)||[]){
  const refs=[...new Set(sampleNos.get(no)||[])].filter(n=>n!==id)
  h+=panel('九校 · 旧序 '+no+' 图'+side+' · '+status,field('原注','第'+book+'册第'+page+'页，第'+line+'行')+
    field('复核',k+'　'+method+'　相关 '+rate)+rel(refs)+
    '<p>'+ext('../data/verdicts9.tsv','55 幅样图归属表')+'</p>')
 }
 for(const [head,word,sound,cite,limit] of gl8.get(id)||[]){
  const refs=(String(limit).match(/N\d+|E[0-9A-F]{3}|K\d\d\.\d\d/g)||[]).map(canonical).filter(n=>n!==id)
  h+=panel('八校 · '+esc(head)+(word||sound?' 音义校记':' 比形记录'),field('义或功能',word)+field('拟音',sound)+field('出处',cite)+field('限度',limit)+rel(refs))
 }
 if(['K04.13','K08.01','K11.15','K13.28','N689','U+18BCF','U+18C31'].includes(id)){
  h+=panel('八校 · te 的比较范围','<p>大字旧表679拟 te。小字323、356分别见 te、te₂ 的转写，不能据此把指示词义移给形近的大字。</p>'
    +rel(['K04.13','K08.01','K11.15','K13.28','N689','U+18BCF','U+18C31'],id)
    +'<p>'+ext('../#eighth.te','查看跨行重文')+' '+ext('../#proof8.S10','核对小字')+'</p>')
 }
 if(t==='K'){
  const p=range(W.reading8,id)
  if(f){
   const same=[...families8.values()].filter(r=>r[2]===f[2]).map(r=>r[0])
   h+=panel('八校 · '+esc(f[2])+'　分型',field('初编形号',f[1])+field('左邻',f[3])+field('右邻',f[4])+field('刘注',f[5])
   +field('阎刊右伸',f[6])+field('提案右伸',f[7])+field('辨形',f[8])+'<p class="muted">分型依爱氏排本。右伸按框宽百分比计，正值表示下部较上部右伸。两图分别量取，不能据单一数值归字。</p>'+(same.length>1?'<p>同分型各位</p>'+rel(same,id):'')
   +'<p>'+ext('../data/family8.tsv','分型原表')+'</p>')
  }
  if(p)h+=panel('十七校 · '+esc(p[0])+'　'+esc(p[1]),field('整段试读',p[2])+field('书证',p[3])
   +'<p class="muted">段义不逐字分配。'+ext('../#reading.'+Number(id.slice(1,3)),'本行连读')+'</p>')
  for(const r of issues8.get(id)||[]){
   const ids=positions(r[0])
   h+=panel('十七校 · '+esc(r[1])+'　'+esc(r[0]),field('证据所及',r[2])+field('比形',r[3])+field('结论',r[4])+field('书证',r[5])
   +(ids.length>1?rel(ids,id):'')+'<p>'+ext('../#seventeenth.cases','专题校记')+'</p>')
  }
  if(v)h+=panel('十七校 · 图框复核',field('判断',v[1])+field('字形观察',v[2])+field('结论',v[3])+'<p>'+ext('../#frames17.'+id,'查看复核记录')+'</p>')
 }
 return h?'<section class="new8">'+h+'</section>':''
}
function latest(z){
 const {id,t}=z, s=smallNow.get(id),v=reviewNow.get(id)
 let h=''
 if(s){
  const [,snd,meaning,note,cite,url]=s
  h+=panel('七校 · 小字原字',field('读法或拟音',snd)+field('单字义或用法',meaning)+field('校记',note)
   +field('依据',cite)+'<p>'+ext(esc(url),'核对原页')+ext('https://github.com/mangooding/khitan-atlas/blob/main/data/small7.md','转写与校勘说明')+'</p>')
 }
 if(affairs.includes(id))h+=panel('七校 · 奴志第十六行的“诸事”',rel(affairs,id)+field('原字次序','262-244-254-341　ui-s-d-er')
  +'<p>据石、于摹录，末一原字在右下。格尾可与前两尾分开。两尾是否都表复数，尚有异说。'+ext('../#proof7.S01','查看 S01')+'</p>')
 if(titles.includes(id))h+=panel('七校 · 名号、诸名号与带格形式',rel(titles,id)+field('原字次序','339-235-244-341　i-ri-s-er')
  +'<p>前两原字为词干，第三形可表复数，第四形表格。只作整词比较。'+ext('../#proof7.S04','查看 S04')+'</p>')
 for(const [head,word,sound,cite,limit] of currentGloss.get(id)||[]){
  const refs=(String(limit).match(/N\d+|E[0-9A-F]{3}/g)||[]).map(canonical).filter(n=>n!==id)
  h+=panel('七校 · '+esc(head)+(word||sound?' 音义候选':' 比形记录'),field('义或功能',word)+field('拟音',sound)+field('出处',cite)+field('限度',limit)+rel(refs))
 }
 if(t==='K'){
  const p=newReading(id), prev=range(F.reading6,id)
  if(p)h+=panel('七校 · '+esc(p[0])+'　'+esc(p[1]),field('整段试读',p[2])+field('书证',p[3])
   +(replaced(id)?'<p class="warning">六校“蒲速里”的拟名已撤回，三字仍待考。</p>':trial(id)?'<p class="warning">这四位只作试配，仍须另证。</p>':'')
   +'<p class="muted">段义不逐字分配。'+ext('../#reading7.'+Number(id.slice(1,3)),'七校旧读')+'</p>')
  for(const r of topics.get(id)||[]){
   const ids=positions(r[0])
   h+=panel('七校 · '+esc(r[1])+'　'+esc(r[0]),field('证据所及',r[2])+field('比形',r[3])+field('结论',r[4])+field('书证',r[5])
    +(ids.length>1?rel(ids,id):'')+'<p>'+ext('../#seventh.cases','专题校记')+'</p>')
  }
  if(v)h+=panel('七校 · 图框复核',field('判断',v[1])+field('比较',v[2])+field('依据',v[3])+'<p>'+ext('../#frames7.'+id,'查看复核记录')+'</p>')
  if(p&&prev&&p[2]!==prev[2])h+='<details class="old"><summary>六校旧读'+(replaced(id)?'（已撤回）':'（供对照）')+'</summary>'+field(prev[0],prev[2])+field('旧据',prev[3])+'</details>'
 }
 const old=samples.get(id)||[], matches=traces.get(id)||[]
 if(old.length||matches.length){
  let lines='<p class="muted">旧样只供比形。相似度和旧输入码均不能证明音义相同。</p>'
  for(const [,no,book,pg,src,code,error]of old){
   lines+=field('旧序 '+no,'第 '+book+' 册第 '+pg+' 页 · '+src+' · 旧码 '+(code||'未录')+' · RMSE '+error)
  }
  for(const [no,side,book,page,line,k,rate,next,second,x,y,w,height,status]of matches){
   const refs=(t==='K'?(sampleNos.get(String(Number(no)))||[]).filter(key=>key!==id):[k])
   lines+='<div class="comparison">'+field('旧序 '+no+' · '+status,'第 '+side+' 侧 · 第 '+book+' 册第 '+page+' 页，原行 '+line)
    +field('比形',k+' 相关 '+rate+(next?'，次位 '+next+' 相关 '+second:''))
    +rel(refs,id)+'</div>'
  }
  h+=panel('七校 · 旧样对照',lines)
 }
 return h?'<section class="latest">'+h+'</section>':''
}
function content(z){
 const {t,id,r,links}=z
 let h='<div class="titleRow">'+image(z)+'<div><small>'+source[t]+'</small><h2 id="entryTitle">'+id+'</h2><button data-copy="'+(t==='S'?r[1]:id)+'">'+(t==='S'?'复制原字':'复制编号')+'</button> <button data-copy="'+location.href.split('#')[0]+'#'+id+'">复制链接</button></div></div>'
 const next=edition34(z)+edition33(z)+edition32(z)+edition31(z)+edition30(z)+edition29(z)+edition28(z)+edition27(z)+edition26(z)+edition25(z)+edition24(z)+edition23(z)+edition22(z)+edition21(z)+edition20(z)+edition19(z)+edition18(z)+edition17(z)+edition16(z)+edition15(z)+edition14(z)+edition13(z)+edition12(z)+edition11(z)+edition10(z)+edition9(z)+edition8(z),earlier=latest(z)
 h+=next
 h+=next&&earlier&&t!=='N'?'<details class="old"><summary>七校记录（供对照，改订处以三十四校为准）</summary>'+earlier+'</details>':earlier
 if(t==='N'){
  h+=para('字表','第 '+r[0]+' 条　'+r[1]+'　'+(r[3]?r[3]+' 画':'未列笔画'))+para('提案拟音',r[4])+para('释义摘记',r[5])
  if(!r[4]&&!r[5])h+='<p>本条提案未列拟音和释义。</p>'
  h+='<p>'+ext('https://www.unicode.org/wg2/docs/n5319-KhitanLargeScriptEncoding.pdf#page='+r[2],'核看 N5319 第 '+r[2]+' 页原表和拓样')+'</p><p class="muted">'+labels.N+'</p>'
 }else if(t==='B'){
  h+=para('魏安字库',ext('https://www.babelstone.co.uk/Fonts/KhitanLarge.html','BabelStone Khitan Large Glyphs'))+'<p>'+labels.B+'</p>'
  for(const [no,group,snd,eg,word]of r){
   h+='<h3>刘凤翥、王云龙 2004　附表一第 '+no+' 条</h3>'+para('同条拟音',snd)+para('例字',eg)+para('释词摘记',word)+rel(group.split(' '),id)
   for(const [,kn,pg,wordSound] of kane.get(String(no))||[]){
    h+=panel('六校 · Kane 第 '+esc(kn)+' 条',para('原书',kanePage(pg))+field('词项拟音',wordSound)
     +'<p class="muted">与刘、王第 '+esc(no)+' 条同源，不作独立旁证。整条拟音不拆配到单字。</p>')
   }
  }
  h+=r.length?'<p class="muted">按原条合列，同条的多音或词组不能逐个分配。'+ext('https://www.babelstone.co.uk/Khitan/LiuWang2004.html','核对魏安转录')+'</p>':'<p>未关联到刘、王拟音表中的字形。</p>'
 }else if(t==='K'){
  const p=phrase(id),c=oldCases.get(id)
  h+=para('原位',ext('../#'+id,'回到第 '+Number(id.slice(1,3))+' 行第 '+Number(id.slice(-2))+' 位'))+field('刘本旁注',r[2]||'未注')
  if(!newReading(id))h+=field('旧版连读',p[0]+'　'+p[1])+field('整段试读',p[2])+field('依据',p[3])
  if(c)h+=para('五校 · '+c[2],c[4])
  h+=supplement(id)
  h+='<h3>上下文</h3>'+rel(A.khitan.slice(Math.max(0,z.i-3),z.i+4).map(x=>x[0]),id)
  const group=A.khitan.filter(x=>x[1]===r[1]).map(x=>x[0])
  if(group.length>1)h+='<h3>'+(families8.has(id)?'初编同组 · 分型见八校　':'同组比形　')+r[1]+'</h3>'+rel(group,id)
 }else{
  if(smallNow.has(id)||entries8.has(id)||sNine.has(id)||sTen.has(id)||sEleven.has(id)||sTwelve.has(id)||sThirteen.has(id)||sFourteen.has(id)||sFifteen.has(id)||sSixteen.has(id)||sSeventeen.has(id)||sEighteen.has(id)||sNineteen.has(id)||sTwenty.has(id)||sTwentyone.has(id)||sTwentytwo.has(id)||sTwentythree.has(id)||sTwentyfour.has(id)||sTwentyfive.has(id)||sTwentysix.has(id)||sTwentyseven.has(id)||sTwentyeight.has(id)||sTwentynine.has(id)||sThirty.has(id)||sThirtyone.has(id)||sThirtytwo.has(id)||sThirtythree.has(id)||sThirtyfour.has(id))h+='<h3>底表著录</h3>'
  h+=para('类别',r[3]+'　Unicode '+r[2])+para('对照编号',r[4])+para('拟音',r[5])+para('释义',r[6])+para('说明',r[7].split('词例')[0])
  h+=supplement(id)
  for(const row of A.codes5.filter(t=>t[1].split(' ').includes(id)))h+='<h3>'+row[0]+'　'+row[6]+'</h3>'+rel(row[1].split(' '),id)
  const attested=r[7].split('词例').slice(1)
  if(attested.length)h+='<h3>词例 · 按原字序横列</h3>'+attested.map(t=>{
   const ks=t.match(/^(?:\s*18[B-C][0-9A-F]{2})+/)?.[0]||''
   return '<div class="attested">'+ks.trim().split(/\s+/).map(k=>keys.has('U+'+k)?'<button title="U+'+k+'" data-to="U+'+k+'">'+image(keys.get('U+'+k))+'</button>':'').join('')+'<p>'+t.slice(ks.length)+'</p></div>'
  }).join('')
  h+=para('字形',r[9])+'<p>'+ext(r[8],'查看原表')+ext('https://www.unicode.org/Public/18.0.0/charts/PDF/U18B00.pdf','小字码表')+'</p>'
  if(r[7].includes('词例'))h+='<p>'+ext('https://real.mtak.hu/56023/1/062.2017.70.2.5.pdf','吴等 2017')+ext('https://www.degruyterbrill.com/document/isbn/9789004212824/html','Wu & Janhunen 2010')+'</p>'
  if(['U+18B0E','U+18C34'].includes(id))h+=para('异说','Kane 第125页另从“上”与复数尾解释合形。参看'+ext('../#proof5','第五版 G17'))+rel(['K06.07','K12.29','K13.25'])
 }
 if(t==='N'||t==='B')h+=supplement(id)
 if(links.length)h+='<h3>萧志与字表互参 · 含异读及排除例</h3>'+rel(links)
 h+='<h3>形近检索</h3><p class="muted">按轮廓排序，不判定同字、异体或同音。</p><button id="like">查各库近形</button>'
 return h
}
function selectItem(id){
 const item=keys.get(id);if(!item)return
 focusItem=item
 $('#card').innerHTML=content(item)
 const i=visible.indexOf(item)
 $('#prev').disabled=i<=0;$('#next').disabled=i<0||i>=visible.length-1
 if(!dialog.open)dialog.showModal()
 dialog.scrollTop=0
}
function open(id){
 if(!dialog.open)history.pushState({card:1},'','#'+id)
 else history.replaceState(history.state,'','#'+id)
 selectItem(id)
}
function dismiss(){
 if(history.state?.card)history.back()
 else{dialog.close();history.replaceState(null,'',location.pathname+location.search)}
}
function hash(){
 const id=decodeURIComponent(location.hash.slice(1)).toUpperCase()
 if(keys.has(id))selectItem(id)
 else if(dialog.open)dialog.close()
}
window.onhashchange=hash
dialog.oncancel=e=>{e.preventDefault();dismiss()}
$('#close').onclick=dismiss
$('#prev').onclick=()=>open(visible[visible.indexOf(focusItem)-1].id)
$('#next').onclick=()=>open(visible[visible.indexOf(focusItem)+1].id)
document.addEventListener('click',async e=>{
 const b=e.target.closest('button');if(!b)return
 if(b.dataset.to)open(b.dataset.to)
 if(b.dataset.copy){
  try{await navigator.clipboard.writeText(b.dataset.copy);b.textContent='已复制'}catch{prompt('复制以下内容',b.dataset.copy)}
 }
 if(b.id==='like'){
  pattern=shape(focusItem);origin=focusItem.id
  dialog.close();history.replaceState(null,'',location.pathname+location.search)
  input.value='';limit.value='';scores=null;choose('all');$('#sets').scrollIntoView()
 }
})
// Symmetric mean distance from each ink cell to the closest ink in the other mask.
const bitmap=atob(A.bits)
function descriptor(indices){
 const d=new Uint8Array(576).fill(80)
 for(const i of indices)d[i]=0
 for(let i=0;i<576;i++){
  const x=i%24
  if(x)d[i]=Math.min(d[i],d[i-1]+3)
  if(i>=24)d[i]=Math.min(d[i],d[i-24]+3,x?d[i-25]+4:80,x<23?d[i-23]+4:80)
 }
 for(let i=575;i>=0;i--){
  const x=i%24
  if(x<23)d[i]=Math.min(d[i],d[i+1]+3)
  if(i<552)d[i]=Math.min(d[i],d[i+24]+3,x?d[i+23]+4:80,x<23?d[i+25]+4:80)
 }
 return {d,indices}
}
function shape(z){
 if(!z.mask){
  const ix=[]
  for(let j=0;j<576;j++)if(bitmap.charCodeAt(72*z.no+(j>>3))&(128>>(j%8)))ix.push(j)
  z.mask=descriptor(ix)
 }
 return z.mask
}
function distance(a,b){
 let n=0,m=0
 for(const i of a.indices)n+=b.d[i]
 for(const i of b.indices)m+=a.d[i]
 return n/a.indices.length+m/b.indices.length
}
function choose(t){
 active=t
 $('#sets').innerHTML=Object.keys(sets).map(k=>'<button aria-pressed="'+(t===k)+'" class="'+(t===k?'active':'')+'" data-set="'+k+'">'+sets[k]+'<em>'+(k==='all'?db.length:db.filter(z=>z.t===k).length)+'</em></button>').join('')
 stroke.hidden=!['N','S'].includes(t)
 const ss=t==='S'
 const vals=[...new Set(db.filter(z=>z.t===t).map(z=>ss?z.r[4].match(/部(\d+)/)?.[1]:t==='N'?z.r[3]:null).filter(Boolean))].sort((a,b)=>a-b)
 stroke.innerHTML='<option value="">'+(ss?'全部部次':'全部笔画')+'</option>'+vals.map(n=>'<option value="'+n+'">'+(ss?'部 '+n:n+' 画')+'</option>').join('')
 render()
}
function render(){
 const raw=input.value.trim(),q=norm(raw),words=raw.split(/\s+/).filter(Boolean).map(norm)
 let list=db.filter(z=>(active==='all'||z.t===active)&&(!limit.value||(limit.value==='study'?z.links.length||z.t==='K':z[limit.value])))
 if(stroke.value)list=list.filter(z=>(z.t==='N'?z.r[3]:z.r[4].match(/部(\d+)/)?.[1])===stroke.value)
 const chars=[...raw].filter(x=>!/[\s\u200d]/u.test(x)).map(x=>keys.get('U+'+x.codePointAt(0).toString(16).toUpperCase()))
 if(raw&&chars.length&&chars.every(Boolean))list=chars.filter(z=>list.includes(z))
 else if(q){
  const code=sampleCodes.get(q.replace(/^旧码/,'')),oldNum=q.match(/^旧序(\d+)$/),group=instances.get(canonical(q.toUpperCase()))
  const match=keys.get(canonical(q.toUpperCase()))||keys.get('U+'+q.toUpperCase())||(/^\d+$/.test(q)&&keys.get('N'+Number(q)))
  if(oldNum)list=list.filter(z=>sampleNos.get(String(+oldNum[1]))?.includes(z.id))
  else if(group)list=list.filter(z=>group.includes(z.id))
  else if(code&&(!match||q.startsWith('旧码')))list=list.filter(z=>code.includes(z.id))
  else if(match)list=list.filter(z=>z===match)
  else if(q==='r07')list=list.filter(z=>yqIds.includes(z.id)||z.t!=='S'&&z.hay.includes(q))
  else if(/^大字kane\d+$/.test(q))list=list.filter(z=>z.t==='B'&&z.r.some(r=>kane.get(String(r[0]))?.some(x=>Number(x[1])===Number(q.slice(6)))))
  else if(/^(fc[0-9a-f]{3}|lw\d+)$/.test(q))list=list.filter(z=>z.t==='N'?norm(z.r[1])===q:z.t==='B'&&z.r.some(r=>'lw'+r[0]===q))
  else list=list.filter(z=>words.every(w=>z.hay.includes(w)))
 }
 if(pattern){
  if(!scores)scores=db.map(z=>distance(pattern,shape(z)))
  list=list.filter(z=>z.id!==origin).sort((a,b)=>scores[a.no]-scores[b.no]).slice(0,80)
 }
 visible=list;page=1;paint()
}
function paint(){
 const n=Math.ceil(visible.length/pageSize)
 $('#count').textContent=(pattern?origin+' · 近形前 ':'找到 ')+visible.length+' 条'
 $('#note').textContent=pattern?'仅供比形，未作音义认定。清除条件可退出近形检索。':labels[active]
 $('#grid').innerHTML=visible.slice((page-1)*pageSize,page*pageSize).map(z=>'<button class="tile'+(z.thirtyfourthEdit?' collated':z.thirtythirdEdit?' collated':z.thirtysecondEdit?' collated':z.thirtyfirstEdit?' collated':z.thirtiethEdit?' collated':z.twentyninthEdit?' collated':z.twentyeighthEdit?' collated':z.twentyseventhEdit?' collated':z.twentysixthEdit?' collated':z.twentyfifthEdit?' collated':z.twentyfourthEdit?' collated':z.twentythirdEdit?' collated':z.twentysecondEdit?' collated':z.twentyfirstEdit?' collated':z.twentiethEdit?' collated':z.nineteenthEdit?' collated':z.eighteenthEdit?' collated':z.seventeenthEdit?' collated':z.sixteenthEdit?' collated':z.fifteenthEdit?' collated':z.fourteenthEdit?' collated':z.thirteenthEdit?' collated':z.twelfthEdit?' collated':z.eleventhEdit?' collated':z.tenthEdit?' collated':z.collated?' collated':z.revised?' revised':z.updated?' updated':z.added?' added':'')+'" data-to="'+z.id+'">'+image(z)+'<b>'+z.id+'</b><span>'+esc(z.title)+'</span></button>').join('')||'<p style="grid-column:1/-1">当前条件下没有结果。可清除筛选、换用别号或手写找形。</p>'
 const jump=(m,s)=>'<button data-page="'+m+'" '+(m===page?'disabled':'')+'>'+s+'</button>'
 $('#pages').innerHTML=n<=1?'':jump(1,'首页')+jump(Math.max(1,page-1),'上页')+'<select aria-label="页次" id="page">'+Array.from({length:n},(_,i)=>'<option '+(i===page-1?'selected':'')+' value="'+(i+1)+'">'+(i+1)+' / '+n+'</option>').join('')+'</select>'+jump(Math.min(n,page+1),'下页')+jump(n,'末页')
 if($('#page'))$('#page').onchange=e=>move(+e.target.value)
}
function move(n){page=n;paint();$('.status').scrollIntoView()}
$('#pages').onclick=e=>{if(e.target.dataset.page)move(+e.target.dataset.page)}
$('#sets').onclick=e=>{const k=e.target.closest('button')?.dataset.set;if(k)choose(k)}
function search(){pattern=null;render()}
input.oninput=search;limit.onchange=stroke.onchange=render
$('#lookup').onsubmit=e=>{e.preventDefault();search()}
$('#reset').onclick=()=>{pattern=null;input.value='';limit.value='';choose('all')}
$('#examples').innerHTML='试查 '+['旧序1705','伸足','点列','te i-ri-de','K04.13','诸事','以诸号','RT26','K14.26','K07.13','N689','E03C','大字Kane1','U+18C34',...(sampleCodes.size?['旧码'+V.sample7.find(r=>r[5])[5]]:[])].map(t=>'<button>'+t+'</button>').join('')
$('#examples').onclick=e=>{if(e.target.matches('button')){pattern=null;input.value=e.target.textContent;limit.value='';choose('all')}}
$('#mark').innerHTML=['N1386','N1415','U+18C90','U+18C34'].map(id=>image(keys.get(id))).join('')
const c=$('#draw'),cx=c.getContext('2d',{willReadFrequently:true}),lines=[]
let pen=null
function repaint(){
 cx.clearRect(0,0,288,288)
 cx.lineWidth=13;cx.lineCap='round';cx.lineJoin='round'
 for(const line of lines){cx.beginPath();cx.moveTo(...line[0]);for(const pt of line)cx.lineTo(...pt);cx.stroke()}
 $('#inkNote').textContent=''
}
function writePt(e){
 const rect=c.getBoundingClientRect()
 lines.at(-1).push([(e.clientX-rect.left)*288/rect.width,(e.clientY-rect.top)*288/rect.height])
 repaint()
}
c.onpointerdown=e=>{if(pen!==null)return;pen=e.pointerId;c.setPointerCapture(pen);lines.push([]);writePt(e)}
c.onpointermove=e=>{if(e.pointerId===pen)writePt(e)}
c.onpointerup=c.onpointercancel=e=>{if(e.pointerId===pen)pen=null}
$('#sketch').onclick=e=>{$('#pad').hidden=!$('#pad').hidden;e.target.setAttribute('aria-expanded',String(!$('#pad').hidden))}
$('#undo').onclick=()=>{lines.pop();repaint()}
$('#erase').onclick=()=>{lines.length=0;repaint();pattern=null;render()}
$('#match').onclick=()=>{
 const data=cx.getImageData(0,0,288,288).data
 let l=288,t=288,r=-1,b=-1
 for(let i=0;i<288*288;i++)if(data[4*i+3]>110){const x=i%288,y=Math.floor(i/288);l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y)}
 if(r<0){$('#inkNote').textContent='请先在格中写一个字。';return}
 const counts=new Float32Array(576),w=r+1-l,h=b+1-t,s=22/Math.max(w,h)
 for(let y=t;y<=b;y++)for(let x=l;x<=r;x++)if(data[4*(288*y+x)+3]>100)counts[Math.floor((y-t+.5-h/2)*s+12)*24+Math.floor((x-l+.5-w/2)*s+12)]++
 const threshold=Math.min(.25/(s*s),.55*Math.max(...counts))
 pattern=descriptor(Array.from(counts.keys()).filter(i=>counts[i]>threshold))
 origin='手写';scores=null;input.value='';render();$('#inkNote').textContent='已比形。点选下方字形查看出处。'
}
choose('all');hash()
