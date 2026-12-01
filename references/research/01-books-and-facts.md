# 01 · 事实骨架与二手总述（第一批采集）

采集时间：2026-11-26 20:23–20:27
通道：系统代理 127.0.0.1:7877。curl 实测 en.wikipedia.org 200 / google.com 200。
注意：Bing、DuckDuckGo、内置 search_web 三条搜索通道此轮全部失效（返回无关中文结果或验证码），本批不走搜索引擎，走直连站点与参考文献挖掘。

## 已采来源

| 来源 | 类型 | 可信度 | 用途 |
|---|---|---|---|
| en.wikipedia.org/wiki/Michael_Jackson（全文 280,658 字符，HTML 2.85MB 已存本地） | 二级·百科 | 中高（有引注，可回溯） | 时间线骨架、数字校验、参考文献索引 |
| 同页 Artistry / Philanthropy / Legacy 三节（12,746 + 1,760 + 6,184 字符） | 二级 | 中高 | 提炼招式与心智模型的底料 |

**《Moonwalk》（1988，Doubleday）现存官方电子书版一份**（C 版）。下表 A、B 两版及其派生的全文 txt，已于 2026-11-28 按用户要求删除，记录保留供追溯：

| | A · 转录版 | B · 官方扫描 |
|---|---|---|
| 文件 | `Moonwalk A Memoir (Michael Jackson).pdf` | `Moonwalk (Jackson, Michael, 1958-2009).pdf` |
| 来源 | 1995 Graham Woodyatt 转录 / 1997 Alexander Roepcke 编辑（geocities 时代） | Internet Archive 2012 数字化，书内代码 `moonwalk00jack` |
| 结构 | 59 排版页 / 276,387 字符 | 342 扫描页 / 289,759 字符 |
| 近乎无字的页 | **2 页**（封面、第 49） | **120 页**（含中段正文） |
| 文本形态 | 连续自然句、有标点、6 章标题完整（One–Six） | 一词一行、页眉夹在句中、含 OCR 乱码 |
| 检索质量 | 高，召回即为可引段落 | 低，召回后要人工复原语序 |

**C · 官方电子书版（2026-11-28 到手，现为主用本）**

| | C · 官方电子书 |
|---|---|
| 文件 | `D:\下载\vdoc.pub_moonwalk.epub` |
| 来源 | **Harmony Books 2009 重印版**，Crown 官方电子书，`eISBN 978-0-307-77442-2`，`v3.1` |
| 结构 | 21 个 spine 文件 / **301,922 字符（归一化）** |
| 近乎无字的页 | **0** |
| 章节标题 | **有，且带真实标题**（Just Kids With a Dream / The Promised Land / Dancing Machine / Me and Q / The Moonwalk / All You Need Is Love） |
| 2009 新增 | Berry Gordy 新导言（5,139 字符）、Shaye Areheart 新后记（14,539 字符） |

落盘 `transcripts/moonwalk-1988-epub-harmony-2009-fulltext.txt`，知识库已入库（366 段）。详见 `36-moonwalk-epub-official.md`。

**三版归一化交叉核对**：转录版长句在电子书里找到 **83.8%**（1,687 / 2,014）、扫描版 **88.1%**（1,827 / 2,074），差异几乎全是弯引号与破折号写法，不是内容缺失。⚠ **不归一化时这个数只有 46.6%，会误判成版本不一致。**

**分工（2026-11-28 二次修订）**：阅读、查证、引用正文一律用 **C**（最干净、无缺页、章节标题齐全）。

> ⚠ **版本变更（2026-11-28）**：A（转录版）与 B（扫描版）的 PDF、两者派生的全文 txt、以及知识库里由这两份导入的条目，全部已删除。**带来的直接后果有两条，引用时必须照着改口**：
> 1. **「回 B 的影印页核 1988 初版原文」这条路已关闭。** C 的版权页写着 `Originally published in slightly different form`，所以从现在起，**这套材料只能证明「2009 年重印版这么写」，不能证明「1988 年初版这么写」**。凡标注「1988 自传原文」的引语，准确说法是「2009 年重印版自传原文」；要坐实 1988 初版，需要重新取得影印件。
> 2. **原先「三个独立版本共同否证某句误传」的说法降级为「单版否证」。** 已核结论（`love my father` / `my father but` 在三版皆 0 命中，`mystery man` 各 1 次）仍然成立，但现在只剩 C 一个版本可复核。

**A 的完整性交叉验证**：A 的 172 个长句中有 151 句（87.8%）能在 B 里逐字找到；缺的 21 句集中在 B 的无字页区。反向无误——A 里没有 B 之外的伪造内容。

**已结项的一处误传**：`I love my father but I don't know him` **不在自传里**，**三版**均 0 命中（2026-11-28 由官方电子书第三次独立确认）（`love my father` / `my father but` 皆 0），而 `mystery man`、`never did anything like that` 两版各命中 1 次。自传原句是「My father never did anything like that. But I still don't know him … He's still a mystery man to me」。那句流行版是 1993 年 Oprah 访谈当场说的。

未接通（不影响正文）：维基百科 API 429 限流。

## 抽到的关键事实（带日期与数字）

**ATV 版权收购（1984–1985）**
- 1981 年 McCartney 曾被报价 2000 万英镑（约 4000 万美元当时价）买该目录，他没买。
- 1984 年 Robert Holmes à Court 宣布出售 ATV Music，含近 4000 首歌的出版权，包括大部分 Beatles 作品。
- 1984-11-20 Jackson 出价 4600 万美元。
- Jackson 与 McCartney 未能联合收购；McCartney 不愿单独持有 Beatles 歌曲，自己没出价。
- 1985 年 5 月，Jackson 的代理人在花掉 100 多万美元、做完四个月尽职调查后退出谈判。
- 1985 年 6 月，Jackson 与 Branca 得知 Koppelman 和 Bandier 的 The Entertainment Company 已初步出价 5000 万美元。
- 1985 年 8 月初 Holmes à Court 主动联系 Jackson，谈判重启。Jackson 提价到 4750 万被接受——理由是他能更快交割（尽调已完成，而对手没有）。
- 附带条件：Jackson 需赴澳洲在 Channel Seven Perth Telethon 露面。
- 1985-08-10 交易完成。
- 此前他已在零星买小目录：Sly Stone 的 "Everyday People"、Len Barry 的 "1-2-3"、Dion 的 "The Wanderer" 与 "Runaround Sue"。

**版税与商业**
- 1980 年他拿到业界最高的版税：批发利润的 37%。
- 1989 年他的年收入估 1.25 亿美元；Forbes 记 1996 年 3500 万、1997 年 2000 万。
- 一生税前总收入（含身后）Forbes 2018 年 8 月报为 42 亿美元。
- 2002/2003/2007 净资产估值区间跨度极大：负 2.85 亿到正 3.5 亿。

**皮肤与外貌**
- 皮肤科医生 Arnold Klein 1983 年就观察到白癜风，同年诊断出红斑狼疮（discoid lupus），1986 年确诊白癜风。
- 他用浅色妆、可能也用处方漂白膏遮盖白斑。
- 他本人说法（1988 自传与 1993 访谈）：只做过两次鼻整形加一次下巴凹；80 年代初因改饮食求舞者体型而掉体重。
- 他的一句原话：「When people make up stories that I don't want to be who I am, it hurts me.」

**2005 审判**
- 2003-12-18 圣巴巴拉当局起诉：7 项猥亵儿童、2 项给未成年人灌酒。
- 审判 2005-01-31 在加州 Santa Maria 开始，持续到 5 月底；若定罪最高 20 年。
- 2005-06-13 全部罪名不成立。
- 2009 年公开的 FBI 档案：FBI 未发现犯罪行为的证据。

**艺术能力（Artistry 节）**
- 有绝对音准（absolute pitch）。
- 唯一一位以独唱身份在三个不同流派拿过格莱美演唱奖的歌手：Pop（Thriller）、Rock（Beat It）、R&B（Billie Jean、Don't Stop 'Til You Get Enough）。
- 录音师 Bruce Swedien 说他们的录音关键在于：两人反复尝试节奏、情感、技术上的各种差别，只为做出一个"sonic character"。
- 标志性技法：断音、连音、假声、vocal hiccup、即兴喊叫、低吼。
- James Brown 是他自称的"greatest inspiration"，小时候在电视上看他。
- 影响名单还包括 Little Richard、Jackie Wilson、Diana Ross。

**慈善**
- 1992 年成立 Heal the World Foundation，把 Dangerous 巡演的数百万收入捐进去。
- 有估计称他一生捐出超 5 亿美元（未计通胀）。
- 1984-05-14 里根给他颁奖，表彰他对戒毒戒酒慈善和"Beat It"用于反酒驾公益广告的支持。

## 与先验不一致的地方（第一条就要记）

1. **ATV 不是"一笔买卖"，是一场打了九个月的竞价，中间差点黄。** 先验只知道"4750 万买下"。实际上：他的代理人 1985 年 5 月已经退出过；是对手 5000 万的报价和 Holmes à Court 主动回头，才把交易拉回来；他赢的理由不是出价高（4750 万低于对手的 5000 万），而是**尽调已做完、能更快交割**。这个细节改变了对他的商业判断力的评价——是「用已完成的工作换成交速度」，不是「砸钱买下」。
2. **1980 年就拿到 37% 的版税率**，业界最高。先验完全不知道。这跟「控制权比钱重要」的心智模型有可能是同一件事的两面：他先要分成比例，后来要版权本身。
3. **皮肤的事有时间线**：1983 年医生就观察到白癜风，先于公众注意好几年。先验只知道「他有白癜风」，不知道这早于舆论攻击。
4. **FBI 档案在 2009 年公开，结论是没有犯罪证据**。先验完全没这条，而它对 1993/2005 的讨论很关键。
5. **他在三个流派都拿过格莱美演唱奖**，独唱歌手里唯一。先验没这条，说明我过去只把他当「流行」看，低估了他的声音广度。

## 待采（本路下一批）

- 《Moonwalk》(1988) 正文——archive.org 走不通，改试 Google Books 片段与实体书摘录。
- 《Dancing the Dream》(1992) 诗文——他极少见的非宣传性表达。
- 1993 Oprah 访谈全文转录。
- 2003 Bashir《Living with Michael Jackson》逐字稿（要原片台词，不要二手剪辑）。
- 1994 Vanity Fair（Maureen Orth）长文。
- 2005 法庭证词记录。
