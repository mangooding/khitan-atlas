# 第五版　怎样核对一项读法

[五校论文第30页起](../paper/xiao-xiaozhong.pdf#page=30) · [逐位校本](https://mangooding.github.io/khitan-atlas/#fifth) · [大小字谱](https://mangooding.github.io/khitan-atlas/atlas/)

## 编号先于对读

K 是《萧孝忠墓志》的工作字位，H 是志盖字位。G 只表示首版比形组，不能由分入一组推出同音。A 是爱新觉罗乌拉熙春的排本位置。Z 只在吴英喆等所刊《耶律準墓志》附录内部计数。小字墓志用原校本行号与字块序号，一个字块可能排入若干原字。下列四种数量互有重叠，不能相加作为契丹文字种数。

|字谱分栏|编号和材料|能查到什么|
|---|---|---|
|大字 2209 条|[N5319](https://www.unicode.org/wg2/docs/n5319-KhitanLargeScriptEncoding.pdf) 第17–124页|以 N 加十进制序号定位，保留提案 FC 内码。170 条有拟音、111 条有释义摘记，2207 条有笔画数。第1083、1086条原栏空。|
|异形 1469 形|[BabelStone Khitan Large Glyphs](https://www.babelstone.co.uk/Fonts/KhitanLarge.html) 1.012|E000–E5BC 是魏安字体的私用映射。关联[刘凤翥、王云龙2004年附表一的魏安转录](https://www.babelstone.co.uk/Khitan/LiuWang2004.html)，189 条涉及231种字形。多形、复音按整条展示。|
|萧志 501 位|[分格](third_frames.tsv) · [连读](reading5.tsv)|每次出现各占一位。图取阎刊三校框，刘氏旁注另列。可由单字回到整行，按词组读法找到的位置未必有单字释义。|
|小字相关 477 码|[Unicode 18.0](https://www.unicode.org/versions/Unicode18.0.0/) · [码表](https://www.unicode.org/Public/18.0.0/charts/PDF/U18B00.pdf) · [N4725R](https://www.unicode.org/L2/L2016/16113r-n4725r-khitan-small-script.pdf)|U+18B00–U+18CDA、U+18CFF、U+16FE4。含重文号、缺字和填充标记。末增五字暂归女真小字，U+18C3E 两用待考。拟音栏309条，释义栏78条，Wu 与 Janhunen 转写244条，有词例41条，各项相交。|

N 号和 FC 号仅指提案。排本 P1 也使用 E 开头的私用号。例如本文 E846 指该排本“此样”，在字谱“异形”输入 E 号则只查魏安字体。两套 E 号不可对接。检索多个小字时按输入顺序显示。小字原字以横列展示，原碑的叠置方式仍须核原图。N4725R 旧号按表五、六核对，151 和349未另占今码，形近异号不得凭固定差值换算。

**找形**　用鼠标或手指写一个字，或在字卡点“查各库近形”。轮廓按比例缩放后居中置入24格方阵，每一着墨点寻找对面最近的着墨点。直步计3、斜步计4，往返两次各取均值后相加。由小到大显示至多80项。粗细、断笔、左右移位都可能影响结果。没有按库别设定同字阈值。笔迹不离开浏览器。图谱的找形距离与下文的刊图形分为两种不同量。

## 循着材料查证

- [四个原悬位与两对替换字](cases5.tsv)并列最接近的字表项和应当排除的近形。释候、句位、形校分指可提出的释读、所在的结构位置、字形区别。原四格仍没有足以落定的音义。[99段连读](reading5.tsv)保留所有501位，括注不是逐字译文。第四版其余校记录于 [cases4](cases4.tsv)。
- [32条对勘](witness5.tsv)前14条按大字及木牍问题编排，后18条按亲属与语法问题编排。C08 可核第六行“从”候选，C13–14 是反查诸事和异形，G01 与 G09 取同碑两处换序或换尾的例子，G11 区分校拟与原录。详见[五校书目](sources5.tsv)、[四校书目](sources4.tsv)和[三校书目](sources3.tsv)。P2 此次增核647页，LQ06增核65页。G5K 与 D09 同书。
- [19组小字原字序列](codes5.tsv)给出转写、十六进制码、相应字符、旧号和页次。一组中某一音节的读法不能直接移给大字。小字所涉 [Wu 与 Janhunen 校本](https://www.degruyterbrill.com/document/isbn/9789004212824/html) 和 [吴英喆等，2017](https://real.mtak.hu/56023/1/062.2017.70.2.5.pdf#page=10) 是既有研究。新工作是把两书具体行位同萧志逐项核对，重查不吻合的地方。
- [準志20项检索](zhun5.tsv)复用四校的36行1394个私用字符，同行内匹配，星号替代任一形。零次指指定字形号及具体次序，不排除异写。编号在排本内有效。汉注上的领属线仍须看原页，不能从文字流反推。
- [72组对照](probe5.tsv)保留指定字位对的形分，补出旧表未导出的低分。爱排按三校原算法，排本留空处不赋零。阎刊两种框共用底图，不能按两份独立证据相加。
- [移动试验](sweep5.tsv)共49行，其中两行另记原框。按试线逐一重裁两格，阎刊、提案图分别按四校取条时的模糊半径和阈值处理，整格缩到16×16，重算11对分数及10个相邻均值。最低均值在前。两幅图的试线坐标不能互换。区间端点由原界与四校试界确定。此试验只改变一个边界，未检验所有可能的版面解释。
- [45格复核](review5.tsv)对照[四校图条](../assets/strips.png)逐一记录。[量值表](edges5.tsv)每格每刊测顶、底两线的三种宽度，另测三处试界。线位从0计，取行 y−1、y 同列为黑者。附近最少跨列只在上下各十分之一格高内求，半径至少3像素。图条经过二值化，插值、石缘和白斑都影响结果。第四行优先用试界，第七行留旧界，两处共四格均属暂取。第十三行兄样只作分侧观察。原框和旧计数保留。

## 复算

从仓库根目录运行。校注表人工订定，生成网页索引不会重写这些判断。只需 Python、已发布的图条和表格，即可离线完成下列检查。

```sh
python -m pip install -r requirements.txt
python scripts/edges5.py
python scripts/small.py
python scripts/atlas.py
python scripts/check.py
```

完整重取的材料路径须换成本机文件。P1、A06、Y57、N25 的来源与校验值在上述书目及[首版书目](sources.tsv)中。小字的可下载原件列于 [small.py](../scripts/small.py)，加 --fetch 时按摘要核验。若只复算论证，无须重建字谱图版。

```sh
python scripts/probe5.py A06.pdf Y57.pdf N5319.pdf P1.pdf
python scripts/large.py --n5319 N5319.pdf --font BabelStoneKhitanLargeGlyphs.ttf --lw LiuWang2004.html
python scripts/small.py --sources local-sources --fetch
python scripts/atlas.py
python scripts/check.py
```

魏安字体文件 SHA256 为 `f590d04a25a8c3b48325046295df917ed29ae02df90abe6f6fb47e20b64aa548`，转录页为 `90205c448d0b180b51836a1b6880a802ef6c214b745ca3bc20a55e80447ab07a`。变更来源时先核对字序和版本。

## 字形及使用范围

N5319 为中国提案，孙希春执笔。中华字库、华光集团制字，吴英喆、吉如何、呼格吉勒图注释。网站按原表相应序号取排印字列制作低分辨率索引，未收入相邻拓样列，释义为检索用中文摘记。字库栏以 Andrew West 的字体排印，原字体条件见[发布页](https://www.babelstone.co.uk/Fonts/KhitanLarge.html)。小字以 Noto Serif Khitan Small Script 1.000 排印，参看 [OFL](small-OFL.txt) 与 [Unicode 数据许可](small-unicode-license.txt)。新收五形依 [N5321](https://www.unicode.org/wg2/docs/n5321-UpdateJurchenSmallScript.pdf) 另绘，标记用功能示意。字体本身不随仓库分发。第三方字形、文字资料及学者原作各依原有权利状态，不纳入本项目对原创内容的开放授权。
