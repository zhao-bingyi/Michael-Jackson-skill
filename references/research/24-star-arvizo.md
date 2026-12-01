# 24 · Star Arvizo 证词与 Counts 4–5 的结构核验（2005-03-07 / 03-08）

> **这一轮要回答的问题**：起诉书把两项猥亵（Counts 4–5）建立在弟弟的目击证词上，那么「Mesereau 击穿了弟弟的证词」是否等于「打掉了这两项罪名」？
>
> **结论先说**：前半句成立（结构确实是这么搭的），后半句**不成立**。详见 E 节。这条纠正的是我自己写进案例卡和 `23` 号文件的一句话，不是别人说的。

---

## A. 通道记录

| 试过的路 | 结果 |
|---|---|
| web.archive.org（CDX 索引、快照 API） | **整站 Temporarily Offline**，页面直接显示服务不可用 |
| `mjworld.net/?s=Arvizo` 站内搜索 | 返回 29 KB，页面里 **0 个文章链接**（模板把结果吃掉了） |
| `en.wikipedia.org/wiki/Special:Export/Trial_of_Michael_Jackson` | **成功**，81 KB XML 源码，含全部 `<ref>` 原始 URL |
| `cnn.com/2005/LAW/MM/DD/jackson.trial/index.html` 批量探测 | cmd 的 `for` 把 `03/07` 当参数解析，命令没跑起来；本轮未重试 |
| theguardian.com 直连（带完整 UA） | **成功**，280 KB HTML，正文可抽 |
| telegraph.co.uk 直连（两种 UA） | **1029 字节**，付费墙/拦截页，两次均未突破 |
| eonline.com 直连 | **成功**，71 KB HTML，正文可抽 |

**这轮最省时间的做法**：维基的 `Special:Export/<条目名>` 能直接给出条目源码，`<ref>` 里带着每条事实的原始 URL 与日期。**先拿导出源码当索引，再按里面的 URL 去抓原文**，比任何搜索引擎都准——`search_web` 在这个主题上已经失效多轮。

## B. 起诉书里的原句（原件级）

从 `transcripts/mj-indictment-2004-04-21-ocr-raw.txt` 逐字抽出，两处 `James Doe` 只出现在这两个括号里：

> Count 4 ——「on or about and between February 20, 2003 and March 12, 2003 in the County of Santa Barbara, State of California (**in the first molestation witnessed by James Doe**), he did willfully, unlawfully, and lewdly commit a lewd and lascivious act upon and with the body and certain parts and members thereof of John Doe, a child under the age of fourteen years…」

> Count 5 ——「…(**in the second molestation witnessed by James Doe**), he did willfully…」

**三点从原句直接读出**：

1. Counts 4–5 的**行为对象是 John Doe（Gavin）**，不是 James Doe。弟弟是**目击者**，不是被害对象。
2. 限定语只给了序数（first / second），**没有给日期、地点、具体行为**。也就是说，这两项靠「这是第几次」来跟 Counts 2–3 区分。
3. Counts 2–10 共用同一个时间窗（2003-02-20 至 03-12），所以**时间窗不能用来区分这四项**。

**补记（2026-11-27，起诉书原页 400 dpi 重 OCR 后）**：本节开头那句「两处 `James Doe` 只出现在这两个括号里」漏记了一处。实际是**三处括号**：

| Count | 括号原文 | 400 dpi 复核 |
|---|---|---|
| Two | **无** | 两种参数各读一次，原件就是空的 |
| Three | `(the second molestation concerning which John Doe testified)` | 确认存在 |
| Four | `(in the first molestation witnessed by James Doe)` | 确认存在 |
| Five | `(in the second molestation witnessed by James Doe)` | 确认存在 |

所以不只弟弟的两次被编号，**被害人的两次也被编了序**（第二起明写，第一起由位置隐含），两对编号都从 first 重新起算。这是「同一批两次、两路立证」读法目前最硬的文书证据。详见 `25` 号 I4。

**补记三（2026-11-28，看图 + OCR 两路复核 `41` C 节）**：

1. **括号位置是「句中」，不是「段末」。** 此前记成段末。实际三处都紧贴在行为描述里——Count Three 在 `fourteen years` 之后，Count Four / Five 在 `California` 之后、`he did willfully` 之前。差别有实际意义：它不是给整项加总注，是给**行为发生的场合**加限定。
2. **Count Two 无括号：两路一致确认。** 上表「原件就是空的」这条得到独立佐证。
3. **看图在页 3 漏掉了 Count Three 那处括号**（说「COUNT THREE 也无括号」），是 OCR 补上的。规律：**段落中段的括号容易被漏，段末的不会。** 所以扫描件必须两路交叉。

## C. Star 的主问（控方，2005-03-07）

来源：The Guardian，2005-03-08，Dan Glaister 发自 Santa Maria，题《Jackson showed us net porn, says brother》。全文已落盘 `transcripts/guardian-star-arvizo-2005-03-08-raw.txt`（12,329 字符）。

他在庭上说了这些（记者转述+直接引语）：

- **「had seen Jackson sexually molesting his brother on two occasions」**——两次，与起诉书的 first / second 对上。
- 另一次：Jackson 裸体、处于兴奋状态进卧室，对两个孩子说 **`It's natural`**，随后离开。
- Jackson 问他是否自慰：**`He said everyone did it.` `You should try it, it's OK.`**
- 酒：Jackson 称之为 **"Jesus juice"**，几次看到他哥哥跟 Jackson 分喝装在软饮料罐里的酒；他哥哥**只有一个肾**（记者补的背景）。
- 杂志：卧室行李箱里放着 Barely Legal、Playboy 一类，**两次**拿给他们看。
- 电脑：一次在卧室电脑上看色情网站，问是谁的主意，答 **`Michael's`**。
- 迈阿密飞圣巴巴拉的私人飞机上，从可乐罐里喝红酒；Jackson 打「crank calls」，问对方女性生殖器的事然后挂断。
- 飞机上 **Jackson 舔了他哥哥的头顶**（`I saw Michael licking the top of my brother's head`）。
- 作证时 14 岁，事发时 11 岁。

**辩护方在开庭陈述里的对照主张**（同篇）：Jackson 在孩子留宿时**总是睡地板**。

## D. 交叉询问（2005-03-08，庭在正午前就散了）

来源：E! News，2005-03-09，Joal Ryan，题《"Barely Legal" Mix-Up at Jackson Trial》，副题 **`Brother of Jackson accuser falls apart on stand, misidentifies magazine, admits lying`**。全文已落盘 `transcripts/eonline-star-arvizo-cross-2005-03-09-raw.txt`（6,065 字符）。

被击穿的六处，按可核查程度排：

| # | 攻的是 | 具体 | 他的应对 |
|---|---|---|---|
| 1 | **杂志日期** | Mesereau 举起证物：`Michael Jackson never showed you that magazine, Barely Legal, did he?` 随后指出封面日期是 **2003 年 8 月**——比这家人永久离开 Neverland **晚五个月** | **`Well, I never said that was exactly that one.`**（改口） |
| 2 | **宣誓撒谎** | 2000 年 JCPenney 案（1998 年起诉）的宣誓陈述里，他说父母「从不吵架」、父亲「从没打过他」；而那案子的主张正是父亲虐待他们 17 年 | Mesereau：`Please tell the jury why you lied under oath.` 他：**`I don't remember. It was, like, five years ago. I don't remember nothing.`** |
| 3 | **行为描述的推移** | 对当局说「Jackson 的手在哥哥内裤**上面**」；周一庭上说「在**里面**」 | 记者写 Mesereau `intimated` 这个说法变过；未见他的正面解释 |
| 4 | **警报铃** | 通往 Jackson 卧室的走廊，每次有人进入会响电铃（他说不太响）。他说那天他上楼时**铃响了** | **周一作证时没提铃响**，周二被追问才说 |
| 5 | **酒的颜色** | 周一说是红酒，早前采访说白酒 | 归因于 **`court reporter's mistake`** |
| 6 | **Pussy.com 那段** | 笔录里记着他讲过去那个色情网站 | **`I never said that.`** `That's just a paragraph that somebody wrote.`——把责任推给圣巴巴拉警局的笔录 |

**推给别人的模式很清楚**：四处不一致里，三处被归给记录方（法庭书记员、警局），一处被归给记忆（`I don't remember`）。**没有一处被承认为「我当时说错了」。**

**两处反向材料（对他不利的、我照记）**：

- 他对 Neverland 酒窖旁休息室的记忆**反而极清楚**：睡袋、枕头、**罐装香肠**、`a bunch of, like, little Michael Jackson gold energy drinks`。而辩方开庭陈述主张他兄弟俩是自己闯进酒窖的，他否认。
- 他否认被检方辅导过（`coached`），也否认跟家人讨论过这个案子——**跟他妹妹的说法一模一样**（同篇报道并列写出这一点）。
- 当天 Sneddon 问出一句对控方有利的：Jackson 对孩子们说 **`not to tell anything that happened, "not even if they put a gun to your head."`**

**辩方当天的主证物**：一张父亲节卡片，署名 **`Love, your Blow Hole`**（Jackson 给这孩子的绰号），内容讲这家人对歌手的爱，**日期早于** 2003 年那支「反驳录像」。用途是对冲「他们是被胁迫才说好话的」这条控方叙事。

**一条没能落盘的**：Telegraph 2005-03-09 那篇《Key Jackson case witness admits lying under oath》（Catherine Elsworth）两次抓取都被付费墙挡住。维基条目转引它的关键事实与 E! 一致（承认宣誓撒谎，被辩方视为重大胜利），**本文件按 E! 直接引用，Telegraph 只作旁证记录，不引原文**。

## E. 结构核验：「击穿一人」到底等于什么

这一节是这一轮真正的产出。三层分开看，前两层成立，第三层是我自己加上去的、错的。

### E1 成立：这两项的唯一具名目击证人是弟弟

起诉书原文写着 `witnessed by James Doe`，两项各一处。这一点是原件级的，不可辩。

### E2 成立：交叉询问确实击穿了他的可信度

六处变动的共同点是**都发生在可被文件/实物核对的细节上**（杂志出版日期、宣誓陈述、警局笔录、法庭记录），而不是「你记错了」这种无法验证的争执。这是有实质分量的攻击。

### E3 不成立：「所以打掉了两项罪名」

原先给了两个理由。**理由二已经作废（见 E3″，2026-11-27 第三轮更正），现在只剩理由一。**

**理由一：10 项全部无罪，包括完全不依赖弟弟的 8 项。** 如果「击穿 Star」是 4–5 无罪的原因，那它解释不了 Counts 1、2、3、6、7–10 为什么也无罪。裁决只给结论、不给理由，所以任何人把某几项的无罪归因于某个具体攻击，都是在替陪审团补写理由。

**理由二【已作废，2026-11-27】——原文保留在此，供追溯，不得再引用。**

> ~~Gavin 自己也只说了两次。起诉书两项靠 Gavin 自己的证词（2–3），两项靠弟弟目击（4–5），而两个人各自都只说「两次」……如果这两批「两次」是同一批事件，那么 4–5 就不是两件独立的罪行，而是同一批事实的第二条立证路径——拆掉冗余路径不会让任何一项失去依据，因为 Gavin 那条还在。~~

**为什么作废**：同期报道（CNN 2005-03-16）对四项的构成给了明确说法——**Counts 2–3 是男孩清醒时记得细节的两起，Counts 4–5 是他睡着时弟弟看见的另两起**。四起不同场合，4–5 不是冗余路径。而且 Gavin 本人在庭上确实说了「两次」（Guardian 2005-03-11），`24` 原来那句「手头没有 Gavin 出庭作证的报道」也不成立了。详见 `26-gavin-arvizo.md` E 节。

**E3′ 用控告书检验（2026-11-27 补写，本节的自我更正）【⚠️ 本节主结论已被 E3″ 推翻，保留仅为追溯】**

原文这里的「检验」写的是：如果 4–5 是另一批事件，Gavin 的证词里就应该出现四次，而「材料里没有」。**这句话撤回——当时依据的材料不完整**，拿到 2003-12-18 控告书原件后完整情况是这样：

| 想验的问题 | 拿控告书验的结果 |
|---|---|
| Gavin 到底说了几次 | **验不了。** 控告书 7 项猥亵跨两个**重叠**窗口（Counts 1–5：2/7–3/10；Counts 6–7：2/20–3/10），没有一处「第几次 / 谁看到」的限定。它的计数单位是**罪名**，不是事件 |
| 「材料里没有超过两次」 | **错。** 同一被害人的计数在文书里出现过 7 项（控告书 5+2）和 4 项（起诉书 2+2） |
| 4–5 是不是第二条路径 | **控告书无法参与判断**（没有事件索引）。但它反过来证死了一件事：**两轨结构是被害人一对 + 目击者一对，完全是 2004-04 起诉书造的；2003-12 控告书里一处 `witnessed by` / `testified` 都没有** |

数字侧同时发生两件事，比 `25` D 节说的「整套重写」更具体：**2/20 那个窗口内的猥亵项 2 → 4（翻倍），猥亵总数 7 → 4（减半）。** 这不是加项，是把 7 项跨窗模糊指控换成「2 起事件 × 2 条路径」。

**~~更正后能站住的表述~~（此段已由 E3″ 推翻）**

> ~~Counts 4–5 不是「只有弟弟能证明的独立事件」——它们被钉在被害人本人作证的同一个时间窗内，并且与被害人的两次并列编号。~~

**E3″ Gavin 一侧材料到手后（2026-11-27 第三轮，最终版）**

Gavin 本人的证词取到了，五份同期报道。两件事同时定了下来：

1. **他确实在庭上说「两次」**（Guardian 2005-03-11：「had twice masturbated him to ejaculation」，并给出两起的具体描述）。本节前面那句「手头没有 Gavin 出庭作证的报道」作废。
2. **但四起不同场合，不是两批同一事件。** CNN 2005-03-16 对四项构成的概括：四项猥亵 = **男孩记得细节的两起 + 他睡着时弟弟看见的另两起**。这与他自己那句「felt like there were more」、以及对警方说的「可能五到七次」完全自洽——正因为另外两起他睡着了，他才记得不清。

所以：

- **4–5 确实是独立事件，只能靠弟弟作证，不是冗余路径。**
- 「同一批两次、两路立证」这个读法**撤回**。
- 但 E3 的总结论不变：**击穿弟弟 ≠ 打掉两项罪名**，理由只剩理由一（10 项全部无罪、裁决不给理由）。而且 `26` F 节给出了陪审团自己的说法——他们点的是整体时点和可信度，不是某一项被拆掉。
- **证据等级降到 B+**：CNN 那句是记者对控方指控结构的概括，起诉书原文只写 `witnessed by James Doe`，没有一个字说到「睡着」。

详见 `26-gavin-arvizo.md` E 节。

E3 的总结论不变：**击穿弟弟 ≠ 打掉两项罪名**。理由一（10 项全部无罪、裁决不给理由、因果无法归因）独立成立，不依赖这一层。

### E4 那么正确的说法是什么

> Mesereau 攻的不是「逐项拆」，是**把这家人的证词整体降级为不可靠**。4–5 之所以是攻击重点，不是因为打掉它最划算，而是因为它给了一个**可以被实物核对的机会**（杂志出版日期）——那一个日期，连带把「他给他们看过色情杂志」这条贯穿多项的叙事一起动摇。

换句话说：**这不是一次精准拆除，是一次示范性打击。** 示范的对象是陪审团，不是罪名清单。

## F. 这份材料不能做什么

- **不能判断他有没有做。** 这份材料只回答「控方当时主张什么」「证人怎么说的」「交叉询问攻了什么」。三个问题的答案都不涉及事实真相。
- **不能当逐字稿用。** 这两份都是记者在庭内记录的报道，含记者转述（`intimated`、`according to`）。这批材料里没见到任何影像或逐字转写来源；引用时必须写「据 Guardian / E! 现场报道」。
- **不能说「陪审团因为 X 才判无罪」。** 裁决书只有结论。任何因果归因都是二次解释。
- **不能说 Star 撒谎。** 他承认的是一次 2000 年的宣誓陈述不实（他自己的话是「不记得为什么」），以及认错了一本杂志。这两件与「他 2003 年看到的是不是真的」不构成直接矛盾。
- **共谋项（Count 1）与弟弟的证词无关**，不要混进来。

## G. 回改清单（本轮已执行）

| 文件 | 位置 | 原写法 | 改成 |
|---|---|---|---|
| `references/cases/1993-与-2005.md` | :36 | 「这就是为什么击穿弟弟一个人的证词等于打掉两项罪名」 | 拆成「结构成立 / 因果不成立」两层，指向本文件 E 节 |
| `references/research/23-indictment-2004.md` | G 节末 | 「那一击打掉的正是 Counts 4–5 这两项的证据」「为什么等于打掉两项罪名」 | 同上，并把「1998 年的宣誓陈述」改为「**2000 年**的宣誓陈述（案件 1998 年起）」（E! 原文 `2000 deposition`） |

**2026-11-27 第二次回改（用控告书检验之后）**：

| 文件 | 位置 | 原写法 | 改成 |
|---|---|---|---|
| 本文件 | B 节 | 「两处 `James Doe` 只出现在这两个括号里」 | 补记：实际三处括号，Count Three 还有一处 `John Doe` 的（400 dpi 复核） |
| 本文件 | E3 理由二 | 「两个人各自都只说『两次』」 | 补注：这个「两次」的依据是起诉书各给两项，不是证词原话 |
| 本文件 | E3 检验段 | 「Gavin 的证词里就应该出现四次。材料里没有。」 | **整段撤回**，改写为 E3′（控告书 7 项→4 项、两轨结构由大陪审团新造） |
| `references/research/25-felony-complaint-2003.md` | 新增 I 节 | — | I1–I7：控告书无事件索引、检验作废、两轨结构来源、漏记括号、三条不升级理由、致醉物差异、引用规范 |

## H. 仍然缺的

- ~~Telegraph 2005-03-09 原文（付费墙）。~~ **已取到**（2026-11-27，Wayback 恢复后通）：`transcripts/telegraph-gavin-cross-day3-2005-03-15-raw.txt`。同轮还取到 Gavin 一侧五份报道，见 `26-gavin-arvizo.md`。
- **2005-03-07 / 03-08 两天的完整庭内记录**。加州这场审判没有公开的逐字转写，手上只有记者报道；想核「他说了几句、Mesereau 怎么问的」需要法院书记官记录，非公开渠道。
- Star 的妹妹同周作证的原文（只有 E! 一句转述「她反复用年幼来解释证词疏漏」）。
- 检方对 Mesereau 交叉询问方式提出异议的记录（若有，能看出法官允许到什么程度）。
