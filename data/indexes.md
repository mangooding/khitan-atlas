# 萧孝忠墓志的逐注索引和历日复核

## 底本和字位

据[刘凤翥《契丹大字六十年之研究》页325–326](https://www.cuhk.edu.hk/ics/journal/articles/v38p313.pdf#page=13)，按刘本行号，自各行第一字计数。字位按横排摹文从左到右读，跨印刷行续数，同一石刻行中的留白不计位。K17.05 后留白，接 K17.06。刘本注释独立于原石，汉文注字不能直接替代契丹字形。

- `gloss.tsv` 录刘本随文汉字小注。pos、end 为闭区间。未注位不列，合注仍附于整个区间。刘氏的标点和字形图未复制。手写「薨」「奚」等存疑处保留校读标记。
- `pua.tsv` 按刘本逐位查找魏安字形。它给出可比较的检索号。pua 列写四位十六进制，alternatives 列为空或以空格隔开。查阅时用指定字库。gloss 是照录底本注释的索引，合注区间里的某一个字不能自动承受整条释义。
- 形近表示已有相符的用例且刘本笔形接近。字族表示同一词位有数个比较形，选取一形供检索。比形仅表示外形可比较。参照表示借读义、语境或近似字形定位，尚待验证。诸项均由本项目比定，不能当作魏安或刘、王两位学者对本碑的编码。比形和参照两类尤其不宜用来替代摹文。

## 字形来源

- LW 加数字指[魏安转录的刘凤翥、王云龙2004年附表一](https://www.babelstone.co.uk/Khitan/LiuWang2004.html)序号，原研究为《契丹大字〈耶律昌允墓誌銘〉之研》，《燕京学报》第17辑，61–99页。这里只引可核查的字形或用例。LW53 同时收“父”“年”。LW7 列“師”“使”，没有把 K12.02 所注“時”包含在内。LW131 所列“蛇”有单字形，K05.08、K09.02、K11.21 均占一字位。
- CAL 指[魏安契丹大字历表](https://www.babelstone.co.uk/Calendar/KhitanLarge.html)公开的[脚本](https://www.babelstone.co.uk/Calendar/calendar.js)，本次用 KhitanLargeAnimals、KhitanLargeColours、KhitanLargeMonths、KhitanLargeDays、KhitanLargeYear。这里取其字形，不取它的历史阴历换算。某些部位的历表字形与刘本不同。例如历表用 E0C9 E292 两字写“蛇”，本志的单字不据此拆分。
- FONT 指[BabelStone Khitan Large Glyphs](https://www.babelstone.co.uk/Fonts/KhitanLarge.html) 1.012（2023-06-17），本次 TTF 的 SHA-256 为 `f590d04a25a8c3b48325046295df917ed29ae02df90abe6f6fb47e20b64aa548`。码位属于私用区，字体作者依遇到字形的次序收录，包含变体。各条编号与 Unicode 提案、其他字体及其他学者字表之间不存在自动换算关系。

## 历日

`calendar.tsv` 的底数来自[《宋遼金元朔閏異同表》](https://ytliu0.github.io/ChineseCalendar/LiaoJinYuan_calendars_chinese.html)，按公元年份查辽方各月初一。辽行空格承上行，13-04 表示下一年一月四日。表中取用九个月首和各自次月初一。[网站编算说明](https://ytliu0.github.io/ChineseCalendar/computation_chinese.html)交代，947–1279年间所列辽金元历日依据张培瑜《三千五百年历日天象》附表四校正五代及两宋数据。此表可与碑文独立比较，不能等同于辽代原历书。表内所引《续资治通鉴长编》各卷为宋方旁证，卷201为校记用语，未将其充作辽史直证。

`year` 是该农历年正月所在的西历年。shuo_julian 和 next_shuo_julian 为儒略历的本月、次月初一。按初一加上日序减一得到 julian，再求正午儒略日数 jdn_noon 和格里历回推日期 gregorian_proleptic。本表所涉年代格里历日期较儒略历后六日。年、月、日干支的原注和计算值分列于 attested、calc 各栏。丁酉为朔日干支，丁丑为整月干支。

以甲子为零，正午儒略日数加49对60取余为日干支序号。以[《六十干支》“干支纪月”第一法](https://ytliu0.github.io/ChineseCalendar/sexagenary_simp.html)检验常规月序，甲、己年正月建丙寅，依次推至四月己巳和十二月丁丑。此检验将汉式建寅月序作为一项假设。K05.07–08 在刘本读乙巳，K11.20–21 读己巳。二者前一字的摹形不同，汉字小注笔势也有差别。若 K05 系清宁十年甲辰，四月廿八与甲午日相合，所注月干乙却与常规月序应得的己有别。仍保留初录，尚不能据此断定误刻、误摹或误释。K10 的两套系年结果都是条件推算，尚无日干支独立约束。未释出日数者仅示月界。
