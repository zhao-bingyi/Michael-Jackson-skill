# 27 · Gavin 对 Counts 4–5 的说法（庭审录像一手核验）

> **这一轮要回答的**：`26` J 节留下的那条 —— Gavin 本人对「弟弟看到的那两起（他睡着时）」有没有任何说法。
>
> **答案：没有。零证词。**
> 而且顺着这条查下去，发现 `26` E2 那张表（四项 = 两起他记得 + 两起弟弟看到）**结构上少了一起**：Star 在庭上描述的是**三起**目击，不是两起。
>
> **这一轮最重要的方法突破**：2005 年这场审判**有完整法庭录像**，不是只有记者转述。此前 `24`/`26`/`H` 节反复写的「加州这场审判没有公开逐字转写，等级上限 B+」，必须更正 —— 有录像，只是没有官方文字稿。

---

## A. 通道记录（这是本轮最有价值的一段）

### A1 找到庭审录像

Bing 结果页里出现了 YouTube 频道 **MJ Trial** 的视频条目：
`Michael Jackson 2005 Trial, Day 9, Part 2 | Gavin Arvizo`。

据此用 `yt-dlp --flat-playlist "ytsearch25:..."` 检索，一次返回完整链：

| 期号 | 内容 | 时长 |
|---|---|---|
| Day 7 Part 1/2 | Star Arvizo | 58:34 / 71:50 |
| Day 8 Part 1/2/3 | Star Arvizo；Part 3 为 Star & Gavin | 35:59 / 27:22 / 56:37 |
| Day 9 Part 1/2/3 | Gavin Arvizo | 66:44 / 60:17 / 48:07 |
| Day 10 Part 1/2/3/4 | Gavin Arvizo | 65:29 / 71:48 / 46:47 / 30:14 |
| Day 11 Part 1/2 | Gavin & Terry Flaa / Flaa, Klapakis, Robel | 59:37 / 65:50 |

**期号与日期的对应**（据 `26` 已核实的报道日期 + 录像内容）：
Day 9 = 2005-03-10（主问第一天），Day 10 = 03-11（主问续 + 交叉开始），Day 11 = 03-15（交叉续）。

### A2 关键：不用转写，用 YouTube 自动字幕

| 试过的路 | 结果 |
|---|---|
| `audio_transcribe`（设置里那家语音识别） | **失败**：把英文庭审录音识别成韩语音节，输出全乱码，不可用 |
| `yt-dlp --list-subs` | **成功**：有自动字幕，含 `en-orig`（English Original） |
| `yt-dlp --write-auto-subs --sub-langs "en-orig"` | **成功**，每段 2 分钟内拿完，无需 cookie、无需登录 |

**结论**：这类有字幕的长视频，**字幕优先于 ASR**，快几十倍且质量高一个档。以后遇到庭审/访谈类录像先查字幕，别再硬转写。

### A3 字幕清洗

VTT 带滚动字幕与 `<c>` 内联时间标签，直接抽文本会混进时间码。清洗三步：
1. 删 `WEBVTT`/`Kind:`/`Language:` 头
2. `re.sub(r'<[^>]*>', '', t)` 去标签
3. 去掉 `-->` 行与纯数字行，再对相邻重复行去重

清洗后每段 25,000–62,000 字符，可读、可检索。

### A4 这一轮试过但没用的路

| 路 | 结果 |
|---|---|
| ABC News (AU) 那篇「Jackson molested me twice」（Bing 显示 2005-03-11） | URL 猜错，article ID 已被复用，抓到的是昆士兰总督新闻。**未取到** |
| The Independent 2005-03-10 | 404 |
| CNN `edition.cnn.com` 2005/03/11 | 404（1,093,875 B 跳转页） |
| NYT 2005-03-11 / 03-10 的 Wayback 快照 | `archived_snapshots: {}`，无存档 |
| `Special:Export/Trial_of_Michael_Jackson` 里的 ref | 179 条 URL，**没有一条是 2005 年 3 月 9–17 日**，说明该条目的逐日引用不是这个日期格式 |

---

## B. Gavin 本人的原话（A 级·Whisper 逐字稿，秒级时间戳）

**位置**：Day 9 **Part 3**（原记 Part 1，2026-11-28 用逐字稿核出错误），主问，Sneddon 提问。逐字稿 `court-day9p3-gavin-direct-2005-03-10-captions.txt`，这句在 **@871.7–882.4 秒**。

> **Sneddon**: at any time while you were at neverland ranch did mr jackson ever touch you inappropriately
> **Gavin**: yes
> **Sneddon**: how many times
> **Gavin**: **what i saw in my memory is only twice but i mean there's like i kind of feel it was more than twice but i mean the only times that i saw in my mind that he did it was only twice**

### B1 与媒体转述的差异（必须记）

媒体（CNN、Guardian 等）一致写成：`In my memory, it was only twice, but I feel it was more than twice.`

**录音字幕的原话是 `what I saw in my memory is only twice`** —— 多了 `what I saw` 这一层。

这个差异不是文字游戏：媒体版本读起来是「记忆里只有两次」；原话是「**我在记忆里看见的只有两次**」。`saw` / `saw in my mind` 在他的证词里是贯穿用词（他后面讲第一起、第二起都用 `saw`）。引用时应给原话，不要用媒体的简化版。

**等级说明（2026-11-28 更新）**：原来标 A− 的理由是「只有 YouTube 自动字幕」。这段现已重跑 **Whisper（small）逐字稿**，带标点、大小写与秒级时间戳，原句在 `@871.7–882.4` 逐字确认，与自动字幕版用词一致。**升 A**。

但 A 在这里的准确含义是「**能回指到原片第几分第几秒，且两路转写用词一致**」，**不是「人耳已回听」**——我没有听觉。要 A+ 得有真人听那 15 秒。

---

## C. Gavin 讲的那两次，两次都是他清醒、弟弟不在场

**第一起**（原话）：

> **Sneddon**: alright tell us about the first occasion the first time
> **Gavin**: well **my brother stopped sleeping in our room with us** …
> **Sneddon**: gavin the first time he touched you where were you
> **Gavin**: we were in his room
> **Sneddon**: where were you in his room
> **Gavin**: on the bed
> **Sneddon**: was there anybody else present besides you and mr jackson
> **Gavin**: **no i think it was only us**

**第二起**（据 `26` C 节，同一场，Guardian 同日报道）：
两人在被子上面看电视、都穿睡衣，他抽回手。

### C1 这一段证明的事

- 第一起的**前提**是「弟弟不再跟他们睡一个房间」，所以两兄弟不同床。
- 法官在这段之后明确问过：「on this particular occasion had your brother star been with you and mr jackson in bed」，被辩方以 leading 反对，Sneddon 撤回。
- 也就是说：**Gavin 讲的两起，语境都是「弟弟不在场」**。

### C2 与 `26` D5 自洽

CNN 报道的「警方访谈说五次、庭上说两次」，字幕里坐实了庭上那句原话（见 B 节）。他给的解释是「感觉更多、但记得的只有两次」。

---

## D. 结构修正：Star 说的是三起，不是两起

### D1 Gavin 主问结束、Star 之前，辩方那句关键提问

**位置**：Day 8 Part 3（Star 交叉，Gavin 即将上庭前）。Mesereau 问：

> in fact **you never mentioned the third event that you've described today** to stanley katz
> **Star**: because i might have forgot about it

**「the third event that you've described today」** —— Mesereau 当场把 Star 当天的证词称作「第三起事件」，且指出他从没跟心理师 Stanley Katz 提过。

> **⚠ 补记（`34`，2026-11-27）**：`described today` 里的「today」只能指 Day 8 redirect 那段**三起确认**，**不是内容描述**。Day 8 全天没有 `futon`、没有 `asleep`，第三起的内容一句没展开。这句是 Mesereau 的庭审措辞，不能读成「Day 8 有完整叙述」。

### D2 Robel 在 Day 11 转述 2003-07-07 录像访谈

> you had a videotaped conversation with star arvizo on july 7 of 2003 … star arvizo indicated to you that he had seen **two incidents while standing on the stairwell** where he saw the defendant michael jackson molest his brother gavin
> **Sneddon**: now during the course of that conversation did star arvizo relate to you a **third incident** … **yes he did**
> **Robel**: starr told me that when he was up in michael's bedroom he was lying on what he described as a couch-type setting possibly a futon and **he was pretended like he was sleeping** and michael came up into the bedroom and crawled into bed where his brother gavin was **sleeping** and when he got into bed he scooted up next to him mr jackson did to gavin and started moving back and forth and starr observed that and he basically **pretended like he was sleeping** at that time

### D3 结构性事实（三起，不是两起）

| 起 | 场合 | 谁在睡 | 目击者 |
|---|---|---|---|
| 一 | **卧室床上**（Star 下楼拿巧克力回来，走楼梯上去看到） | **Gavin 睡着（打呼）** | Star |
| 二 | **卧室床上**（同上，两天后，门没锁） | **Gavin 睡着** | Star |
| **三** | **Star 躺在 futon 上假装睡觉** | **Gavin 在睡** | **Star（装睡）** |

> **⚠ 本表已由 `30` 修正（2026-11-27）**：前两起原写「都醒着？」，**错**。`30` 用 Day 6 Part 4 主问的一手原话推翻 —— Star 本人在主问里说弟弟两次都睡着，还给了判据：`he was asleep` / `because he was kind of snoring`。「楼梯」是路径和唯一光源，**不是场景**；两起都发生在卧室床上。等级 **A−**。第三起（futon 装睡）仍只有 Robel 转述，保持 **B+**。

> **⚠️ 来源与等级（见 `28`）**：这张表的**结论对，来源不对**。
> 「三起、两起楼梯 + 一起卧室」这一层，Day 8 的 redirect 里有 **Star 本人的确认**（`so there was two you saw on the stairs and one you saw when you were in the bedroom` → `yes`），可升 **A−**。
> 但「**躺 futon 上假装睡觉**」这个具体细节**仍然只有 Robel 在 Day 11 的转述**，保持 **B+**，不许升。
> 另有一处未消解的张力：Sneddon 在同段末尾说过「你在庭上作证的那**两起**在床上」，与「两起楼梯 + 一起卧室」的计数不完全对齐，两种读法并存，见 `28` E 节。

**「弟弟看到、哥哥睡着」这个描述，前两起完全成立**（`30` 已用 Day 6 主问一手原话证实：弟弟两次都睡着）。~~这个描述只对应第三起，不是两起~~ **——此句已由 `30` 推翻。**

~~CNN 那句 `two others that his younger brother says he witnessed while the accuser was asleep` 把三起压成了两起、又把「装睡」这一层整个抹掉。~~

**修正后的说法**：CNN 那句概括的是**主问里的那两起，准确**；第三起是 Day 8 redirect 才补进来的，CNN 没提。不能说它「抹掉装睡」——装睡的是 **Star**，不是 Gavin，而 CNN 那句话没有涉及 Star 的状态。

### D4 所以 `26` E2 那张表要改

原文：

| Counts | 场合 | 证人 |
|---|---|---|
| 2–3 | 两起，他清醒，记得细节 | Gavin 本人 |
| 4–5 | 另两起，他睡着，不知情 | 弟弟（目击） |

**问题**：弟弟目击的是**三起**（两起楼梯井 + 一起装睡），起诉书只有**两项**（Counts 4–5）。

**能确定的**：Counts 4–5 依据 Star 的目击，这一点不变。
**不能确定的**：4–5 对应 Star 三起里的**哪两起**、第三起有没有被起诉、为什么三项目击只起诉两项。

---

## E. Gavin 对 4–5 的说法：零

### E1 主问：只讲两起，两起都是他清醒

见 C 节。Sneddon 在他讲完两起之后**没有再问第三、第四起**。主问全程（Day 9 三段 + Day 10 开头）没有出现「弟弟告诉你」「你睡着时」这类提问。

### E2 交叉：辩方问了 Star，没问 Gavin 这个

Day 10–11 的交叉里，Mesereau 攻的是：
- 对老师说过「什么都没发生」
- 警方访谈五次 vs 庭上两次
- 时间线（在反驳录像之前还是之后）
- 学校记录、卡片、酒窖、监视器

**没有一处问「你弟弟说你睡着时他看见 Michael 对你做了什么，你怎么说」。**

### E3 结论

**Gavin 对 Counts 4–5 以及 Star 的第三起，在整个庭审里没有任何证词。**

这不是「他否认了」，是「没被问、也没说」。用证据法的说法：Counts 4–5 的立证**完全依赖 Star 一人**，被害人本人不是这两项的证人。

### E4 这条对 `24` E3 的影响

`24` E3 的结论「击穿弟弟 ≠ 打掉两项罪名」**仍然成立**，理由一（10 项全部无罪、裁决不给理由）不变。

但**理由二可以换一条更硬的**：不是「冗余路径」（那个已作废），而是——

> **Counts 4–5 的唯一证人是 Star；而 Star 在「卧室那起」上的说法前后有出入**（对大陪审团说 5–6 秒、3–4 秒；对心理师 Stanley Katz 没提过第三起；庭上又补出闭眼、蜷着这些细节）。

**注意**：这只说明 4–5 的证据基础薄弱，**不说明指控是假的**。两者必须分开。

> **⚠️ 2026-11-27 更正（见 `28`）**：本节初稿写的是「Star 的第三起是庭上才第一次说出的、连心理师都没提过的新增内容」。
> **「庭上才第一次说出」作废。** Day 8 的 redirect 里，Sneddon 逐条确认、Star 逐条答 yes：**初次警方访谈就说了三起，大陪审团也作证过三起**。
> Mesereau 那句 `you never mentioned the third event … to stanley katz` 的主体是**心理师一个人**，不是「所有人」；把它读成「第三起是庭上临时编的」，等于把对方律师的提问当成已证事实。
> 第三起在 2003 年就进了案卷，这一点现在有 Star 本人的确认，等级 A−。

---

## F. 顺带核到、推翻了旧记录的三条

### F1 「这场审判没有公开逐字转写」——错

有**完整法庭录像**（MJ Trial 频道，至少 Day 4–11、30–32、52、57–58 可见）。没有的是**官方文字记录**。这两件事必须分开写。

此前这些地方都按「无录像」写过，需改：
- `24` H 节「加州这场审判没有公开逐字转写」
- `26` A 节、H 节首条
- `SKILL.md` 材料清单里相关表述

### F2 Star 的第三起从没跟心理师提过

这是辩方在交叉里确立的，Star 承认，理由是 `because i might have forgot about it`。

**范围只到心理师一个人**：同一天 Sneddon 的 redirect 里，Star 确认这起在**初次警方访谈**和**大陪审团**都说过（见 `28` B 节）。所以「没跟 Katz 提过」不等于「从没说过」。

### F3 Star 在交叉里被逼出对「第二起」描述的版本差异

Mesereau 用 Stanley Katz 的记录逼问：Star 跟 Katz 说第二起是「rubbing his penis against Gavin's buttocks」，Star 否认说过。同时 Star 承认对 Katz 说的是「手放在裆部（crotch）、只是摸（feeling）」，不是「自慰」。

> **Star**: He wasn't masturbating. He was just feeling. He was just feeling him.
> **Mesereau**: Do you remember yesterday you told the jury he was masturbating him?
> **Star**: No, I said Michael was feeling my brother while he was masturbating.

这段解释很绕，且前后不一致。**只记录、不裁决**。

---

## G. 这一轮没做到的

- **没回听**。B 节那句 `what i saw in my memory` 到 A− 为止，回听该分钟（Day 9 Part 1 约 12:00 处）才能升 A。
- **没确认 4–5 对应哪两起**。需要起诉书 + Star 主问的逐段比对，本轮只拿到交叉与 Robel 转述。
- ~~**没拿到 Star 主问里描述第三起的原始段落**~~ → **已结项（`34`，2026-11-27）：不是没拿到，是庭审里没有。** Day 6 主问只问了两起，第二起之后 Sneddon 转向尿检、当天 14:30 休庭；Day 7 redirect 与交叉、Day 8 交叉都只问两起；Day 8 redirect 只有一句位置概括（`one you saw when you were in the bedroom`）。第三起唯一的内容来源是 Robel 转述 2003-07-07 录像。属结构性封闭，不再耗轮次。
- Day 4–6、12 之后的庭审录像没取（不在本轮范围）。
- 法庭录音音质差，自动字幕有错词（`arvizo`/`arvizo`、`zealous`=Zelis、`stanley cats`=Katz），引用前需回听。

---

## H. 引用规范

- **Gavin/Star 的引语只能用这版字幕，标「庭审录像自动字幕，未回听」**。不能写成「据某报报道」——这不是报道，是录音。
- 但也不能写成「逐字稿」——自动字幕不是逐字稿。
- `the third event` 那句是 Mesereau 的措辞，不是 Star 的自我描述；引用时要说明是辩方的提法。
- Star 三起的**顺序与对应关系**（哪起是哪起）目前只有 Robel 转述一种来源，标 B+。
- 不许由「Gavin 对 4–5 零证词」推出「4–5 没发生」。零证词只说明立证结构。

---

## I. 回改清单

| 文件 | 位置 | 改什么 |
|---|---|---|
| `26-gavin-arvizo.md` | E2 表 | 加修正注：弟弟目击三起、起诉两项，表作废 |
| `26-gavin-arvizo.md` | J 节 | 这条缺口结项：零证词 |
| `26-gavin-arvizo.md` | H 节首条 | 「没有公开逐字转写」→ 有录像、无官方文字稿 |
| `24-star-arvizo.md` | H 节 | 同上 |
| `SKILL.md` | 材料清单 / 边界 | 补庭审录像这一来源；删「无转写」表述 |
| `FIDELITY.md` | 更新记录 | 加记录 32 |
| `34-third-incident-no-narrative.md` | 新建 | 第三起无本人连续叙述的结构性证明 |
