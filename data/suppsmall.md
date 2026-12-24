# 小字谱补校记

本表依赖 [第五版小字索引](small.tsv)。保留第五版全部原栏，按第一列 Unicode 码位连接 [六校附表](suppsmall.tsv)，不能按原字序号直接拼。表中沿用的每一方案只表示该书或汇表记载，不据此断定首倡者。

## 计数

|范围|增补记录|其中旧栏空|合并后有记录|
|---|---:|---:|---:|
|拟音|247|2|311|
|单字义及有据的语法用法|31|24|102|

两项可重叠。附表共280个码位，含单列异形关系、争议和词例的记录。疑读、异读、汉语借音和功能词尾均在本条明示，不能把有记录的数量当作已破译字数。某字原有数家拟音，补其余各家的音也只计一个码位。WJ 检字转写、Kane 形似助记和词组译义均不补作单字拟音或释义。其余空格保留。女真小字候选及排版标记不按辽代音义填补。

## 对读举例

- U+18B21、U+18B22 分别是旧024、025，提案号却为033、034。白氏据《耶律于骨邻太师墓志》首行、22行的职衔对音，以前形配度、都。洪格尔、吴英喆比较后形与旧150号，试拟 ʧa。摘要中讨论的通报、主持、承接属于同音词辨析。在没有逐个词境复核前，三个动词不作该形的定义。
- U+18C70 是旧350。Kane 第77页并举旧110和旧254两种异形说，N4725R 表6只标出与旧254的联系。Qiu 第142–150页依原拓和组合论证旧110与旧350的联系，又分开旧055。这两项联系不可串用，更不能由旧254的 d 转写直接给旧110添复数义。
- U+18C46 见 Kane 2.262、3.125、3.153。单用可说事，亦可指地支亥、生肖猪。音写卫、尉时须另判。不能把小字这一音移给大字“诸事”中的某一形。
- U+18C25 等编号中的最后两位是码位的一部分。表中“旧025”只指同一条记录在清格尔泰、Kane、Wu 与 Janhunen 所用字表中相合的旧号。其他形须逐条核对，尤其是各表重号与附星号的项目。

## 书证

- [N4725R 第79页表6说明](https://www.unicode.org/L2/L2016/16113r-n4725r-khitan-small-script.pdf#page=79)。按表5对号，增收表6中未列入第五版的刘凤翥2009、清格尔泰2010及即实2012三栏。表列疑问和多音并存。Kane 栏另以“表6 Kane 栏”标出，指汇表的转录，未逐条折算为原书音值。原书、汇表字序存在差别，例如旧179的 dú 与 úd。Kane 借形助记及大写义符不收作附表拟音。
- [Daniel Kane, *The Kitan Language and Script*, 2009](https://altaica.ru/LIBRARY/khitan/Kane_The%20Kitan%20Language%20and%20Script%20%28HdO%208-19%29_2009.pdf)。二、三章原字与词条交叉核查，手工摘录义项和限制。条号不递推，旧号按主表 Kane 号对齐。印本页码加14为所引 PDF 页序。该书校验值同 [G5K](sources5.tsv)。
- [Bai Yuanming 2025, *A Study on Newly Identified Glyphs and Phonetic Values in Khitan Small Script*](https://journal.num.edu.mn/ms/article/download/10329/9007)，*Mongolian Studies* 49 (622)，64–72页。页65、68–71的正文与汇表互看，旧188正文和末表所在行不一。新见带点二十等形体不另配 Unicode 码。印本页码减63为 PDF 页序。SHA256 为 `40a2ddec01d379482daa09b08b733b2fff33d9708f5ec2447ac921372648709a`。
- [Qiu Qinglian 2025, *Differentiation of Several Glyph Forms in Khitan Small Script and Related Studies*](https://journal.num.edu.mn/ms/article/download/10335/9013)，*Mongolian Studies* 49 (622)，136–152页。印本页码减135为 PDF 页序。SHA256 为 `57a55b4271f68c54c61b4e65cd3311ea11af727050d01b95a9dd3956cd471ab9`。
- [洪格尔、吴英喆《契丹小字25号原字音义考》](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003226801)，《알타이학보》35，2025年，163–178页。DOI 10.15816/ask.2025..35.009。仅核刊物索引所载英文摘要，未据全文核各例。旧025、150号以摘要所示字形内码及表5相应原字对校。

一条有多种依据时，末列优先链接具体考释文献。N4725R 逐形页码也可由主表原文链接直接查找。

## 复算

从仓库根目录运行。无参数校验已发布附表并统计实际覆盖。重取沿用第五版小字脚本的文件摘要和分栏程序，原件不随仓库分发。脚本内另列逐条校读的书证，不能用自动提取取代这些判断。

```sh
python scripts/suppsmall.py
python scripts/suppsmall.py --n4725r local-sources/n4725r.pdf
```
