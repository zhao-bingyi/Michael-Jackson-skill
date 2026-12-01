# 14 · 「117 分钟版」不是加长版，是 ABC 的美国播出带

> 一句话结论：**这两版不是同一部片子的一长一短，是同一个素材在两国播出时形成的两份不同成品。**
> ABC 版多了约 37 分钟它自己做的内容（演播室、整形医生、官方声明），同时**删掉了 ITV 版里的几段正片**——其中一段正好是他最直接的否认，另一段是他手把手教 moonwalk。
> 所以「117 分钟更完整」这个说法不成立，它是**换了一个配方**。

---

## A. 材料身份：两个不同的播出带

| 项 | ITV / Granada 版（`12` 用的那份） | ABC 版（本文件） |
|---|---|---|
| archive.org item | `living-with-michael-jackson_202506` | `living-with-michael-jackson` |
| 文件名 | `Living_with_MJ.mp4` | `Living with Michael Jackson.ia.mp4` |
| 大小 | 540,735,289 B | **710,351,205 B** |
| 时长实测 | **5418 s = 90:18** | **7057.024 s = 117:37** |
| 分辨率 | 640×480 | 854×480 |
| 主持人 | 无（Bashir 旁白贯穿） | **Barbara Walters 开场**，收尾 Cynthia McFadden / Charles Gibson |
| 末尾 | ITV 自己的节目预告（Brit Awards 2003、"next it's the ITV news"、周一英超集锦） | ABC 新闻预告、Kuwait troops、Good Morning America |
| 条目日期 | 2003-02-03 | **2003-02-06**（上传者用 VHS 录的原播出） |

**上传者对这份东西的原话**（item description，逐字）：

> `The ABC 20/20 special Living with Michael Jackson, in its original broadcast recorded to VHS on 2/6/2003. It lasts about 90 minutes (sans commercials), followed immediately by ABC's Primetime Thursday program which focuses on the MJ special and its aftermath. In the latter program I removed an unrelated story on Phil Spector, so it lasts about 30 minutes for a total 2 hour video.`

也就是说：**这份录像 = ABC 20/20 特别节目 + 紧接着的 Primetime Thursday，中间的 Phil Spector 案被上传者删了。** 90+30 是他给的粗略数，实测 117.6 分钟。

⚠ 上一份底稿（`12` A 节）把这两份并列成「同一 item 的两个文件」，暗示 117 分钟是「更完整的版本」。**这个读法是错的**，已在 I 节改。

---

## B. 通道与可复现

- `curl` 直下，`https://archive.org/download/living-with-michael-jackson/Living%20with%20Michael%20Jackson.ia.mp4`
- HTTP 200，710,351,205 B，**1373 秒**，平均 **517 KB/s**。
- ⚠ 上一轮同站是 12.9 MB/s（90 秒级）。**同一条路，速度差 25 倍**，不是网络坏了，是这个 item 的节点慢。下次别因为慢就换路。
- 抽音频：`ffmpeg -vn -ac 1 -ar 16000 -b:a 32k` → `bashir-living-2003-117min.mp3`，28,228,888 B。
- 转写：**80,930 字符**（90 版是 57,113 字符）。
- 落盘：`_media/bashir-living-2003-117min.mp4`、`.mp3`、`transcripts/bashir-living-2003-117min-abc-asr-raw.txt`。

### 怎么比对的两条命令（可复现）

1. **117 版里哪些不在 90 版**：把 117 版切块（40 tokens，步 20），每块算 4-gram 在 90 版里的命中率，`<0.30` 判为独有。
2. **90 版里哪些不在 117 版**：反过来做一遍。

命中率分布是两极的：**大部分块 0.7–1.0，少数块 0.0**。说明两版正片**顺序一致**，差异是整段增删，不是重排。

⚠ 这个方法的边界：只比对**有人声的对话内容**。广告、纯音乐、无人声画面在 ASR 里几乎没有文字，所以「删了什么」的清单**只覆盖有人声的段落**，不覆盖镜头层面的差异。E1 一处做了位置核实（见下），另三处只核了「ASR 层面找不到」。

---

## C. 这 117 分钟是怎么拼的

| 区间 | 内容 | 归属 |
|---|---|---|
| 0:00–2:00 | Barbara Walters 开场：宣布这是 ABC 买下的 Granada 纪录片，预告「他的脸、他的钱、他的孩子、他的性生活」 | ABC 自制 |
| 2:00–约 78:20 | ITV 正片的重剪版（顺序与 ITV 一致，但有删减，见 E 节） | Granada，ABC 重剪 |
| 约 78:20 | Barbara Walters 收尾：`Michael Jackson, speaking, what he says is his own truth. This interview does raise some interesting questions, some of which will be answered by Martin Bashir in Primetime coming up in a few seconds.` | ABC 自制 |
| 约 81:40–100:00 | **Primetime Thursday：Chris Wallace 采访 Bashir** + Michael 声明 + Granada 声明 | ABC 自制 |
| 约 100:00–117:37 | **Primetime 专题：《他的脸》**——整形外科医生逐张照片分析 + 传记作者 + 骨灰龛店那场收尾 | ABC 自制 |

**ABC 自制部分约 37 分钟，正好是总时长多出来的 27 分钟加上被删掉的正片时长。**

---

## D. Barbara Walters 开场里最该记的一句

她不评价真假，只报自己的反应：

> `As I watched, I felt first sympathy, then shock. And then finally, sadness.`

**和 Bashir 的旁白是同一种句式。**（`13` E4 已经记过：两边都用「我只报告我看到的」，句式本身不保证客观。）现在这套材料里，**三方的旁白都用了同一招**：Bashir、反驳片、Barbara Walters。

---

## E. ABC 版删掉了什么（四处）

### E1 moonwalk 动作教学整段——最重的一处

ITV 版 356 s 有完整教学，ASR 原文：

> `It's like merely pushing. just pushing. you know, using your heel. Use your heel to slide back. slide back on your heels… that is not easy. You know what? It's very hard.`

> `It's part illusion. So I slide back…`

**ABC 版在同一个位置播的是别的内容，核实过**：ABC 版 300–460 s 先是「怎么创作」（`Get out of the way of the music. Let the music write itself.`），然后 Bashir 求他教跳舞（`Can you show me how you do… teach me`），他说 `I'm really shy. I'm embarrassed.`，接着讲跳舞时的内在状态（`Not thinking, thinking is the biggest mistake a dancer could make. You have to feel. You become the bass…`），**然后直接跳到 Neverland 的介绍**（`Michael Jackson's home Neverland is a 3,000 acre ranch…`）。

**保留的是他对跳舞的内在描述，删掉的是他示范动作。**

这个剪辑选择的结果很具体：ABC 观众看到的是一个「说自己跳舞靠感觉、神态奇怪的人」，看不到那个**手把手教记者走 moonwalk、讲「这是半个幻觉」的手艺人**。

⚠ 对这套材料的直接影响：**`12` E1 引的 moonwalk 教学原话，只在 ITV 版有。** 引用时必须写明版本，不能写成「纪录片里他说」。已改。

ASR 旁证：`slide back` 在 90 版出现 3 次、ABC 版 0 次；`illusion` 1 次 → 0 次；`heel` 7 次 → 2 次。

### E2 「我绝不会做那种梦」被压掉了

ITV 版约 5027 s 有一段，ASR 原文（说话人归属不确定，见下）：

> 〔Bashir〕`just not right`
> 〔他〕`It's very right. It's very loving. That's what the world needs now. More love.`
> 〔Bashir〕`The world needs a man who's 44 sleeping〔with children〕?`
> 〔他〕`No, you're making it all wrong. Well tell me, help me, because what's wrong with sharing a love?`
> 〔Bashir〕`You don't sleep with your kids or some other kid who needs love…`
> 〔他〕**`I would never dream of〔that〕.`**

**ABC 版 4740 s 附近这一段被压成了：**

> `just not right, Michael` / `It's very right. It's very loving. That's what the world needs now. More love.` / `The world needs a man who's 44 sleeping.` / `Milk, you know, we have little cookies. It's very charming. Very sweet. Sure what the whole world should do.`

**「what's wrong with sharing a love」「I would never dream of」整段没有了。** 前面两版都有，只有 ABC 版压缩。

⚠ **说话人归属：ASR 无标点，谁说的不能逐句确定。**「I would never dream of」这一句如果确实是他说的，是这套材料里最直接的一次否认（`12` E5 里没有收），但它和前一句的归属都需要回听才能定稿。**在回听之前，不许当引语用。**

### E3 第一首单曲《Big Boy》

ITV 版 687 s 有：`played me his first single Big Boy which was released when he was just 8`。ABC 版 `big boy` 出现 0 次。

### E4 开场那段「你在笑什么」

ITV 版 59 s 起约 1.3 分钟（`why are you laughing… I like your accent`）。ABC 版找不到。

---

## F. ABC 版新增了什么（五块，按价值排）

### F1 Chris Wallace 采访 Bashir——这一轮最有价值的一块

这是 **Bashir 本人在播出后第一次长谈**，问的人是 ABC 的 Chris Wallace。八条自陈，全部逐字：

**① 播出片只用了终场访谈的 20%**

> `In the film that we've shown, it only has about 20% of the final interview in it.`

这是他自己给的量化。**这条对 `12` E5 那条「保密协议挡住追问」是一个补充**：挡住的是保密协议那一段，而剩下没播的，他自己说是 80%。

**② 他哭了两次，他亲眼看**

> `He was both angry and heartbroken and started to cry. The first time I saw him cry was when he talked about the violence of his father. The second time was when I talked to him about the allegations of sexual misconduct dating back to 1993.`

**③ Michael 让律师试图阻止播出，但法律上站不住**

> `Did Michael Jackson do anything to try to stop your broadcast?` — `Yes, he instructed some lawyers to see if they could prevent the broadcast. And, in fact, they didn't have a leg to stand on.`

**④ 他的最终判断，说得很直**

> `I think Michael Jackson is a broken, childish, underdeveloped individual.`

> `I just wish he could confront the reality of his own life and realize that he's never going to be the pop star that he once was… he should basically grow up and act and behave like an adult.`

**⑤ 他自己承认采访是一种交换**

> `There's always a kind of arrangement in these interviews. We get the story and the subject gets to make his point.`

**这句是这套材料里批评者一侧最诚实的一句。** 它承认了纪录片不是「客观记录」，是双方各取所需。

**⑥ 「有时他说的是真话，有时我不完全信」**

> `The real problem with the film is that on some occasions, he's telling the truth. And on other occasions, I'm not entirely convinced that he is.`

**注意这句的形状**：不是「他说谎」，是「我不完全信」。**和 `12` D 节记的旁白句式完全一致**（`I wasn't convinced`）。他在电视上说和片子里说，用的是同一套措辞。

**⑦ 他承认整容次数无法确证**

> `None of us will ever be able to say categorically that he's had more than the number of operations he says he's had.`（因为医疗记录受医生保密义务保护）

⚠ **这条对 `12` E3 的读法有影响**：Bashir 在片子里逼他给数字，在电视上承认自己也无法确证。**片子里的「就两次」是被剪出来让人不信的，不是被证伪的。**

**⑧ 他不认为有「台上台下两套」**

> `Is there an on stage Jackson that we saw and a different Michael Jackson when the cameras are off?` — `I don't think there is.`

**⑨ 补充：柏林那段他给的是自己的现场视角**

> `I was actually holding his son's hand as we came out of the gorilla enclosure. And I kept saying to him, it's okay, Prince. I've got your hand.`

> `the sadness, from my point of view is he didn't seem to be aware that his primary responsibility and a situation like that was to his children, not to himself.`

**⑩ 购物金额，ABC 版给了一个新数字**

> `We went shopping. And he spent $6 million in one visit in one shop.`

⚠ `12` E4 记的 ITV 版是「一张桌子 280,000、两个花瓶各 275,000」。**600 万和 28 万差两个数量级，两个说法并存，不调和**。而且这句归属不清（可能是 Chris Wallace 念的旁白），引用前要回听。**别把 600 万当定论。**

### F2 Michael 本人的公开声明——`12` 里没有的

ABC 旁白念的（`In a statement released today, Michael Jackson said`），**不是他本人录音**：

> `Martin Bashir persuaded me to trust him. Today I feel more betrayed than perhaps ever before. Everyone who knows me will know the truth, which is that my children come first in my life and that I would never harm any child.`

这是**他对播出结果的第一次公开回应**，`12`/`13` 里都没有。`13` H 节记的「Bashir 对反驳片的回应没找到」是另一件事；**Michael 这一侧的回应，这里有了。**

### F3 Granada 的官方声明——第三方说法，`13` C4 有用

> `We stand by our program. It's not surprising that a film about him, which is so open and revealing, draws some hostile reaction and comment about him. It's regrettable that Michael should feel devastated as a result of that. We were sensitive to Michael's longstanding concerns about the children's privacy and security and adopted self-imposed restrictions to protect their identities. In the film, they wear mask or veiled exactly as Michael dresses them if they are to appear in public.`

⚠ **最后一句直接对上 `13` C4「面具是谁的主意」。** 现在有三方：

| 谁 | 说面具是谁的主意 |
|---|---|
| **Debbie Rowe**（`13` C4） | `That was my request, not his.` |
| **Granada 官方**（本节） | 「他自己让他们公开露面时就是这样戴的」 |
| **播出片的呈现** | 他的控制欲 |

**三方不并置就不许写。** 这条正是 `1993-与-2005.md` 立的三栏规矩。

### F4 ABC 自制专题《他的脸》——批评方一侧的专业医学材料

这是 **`12`/`13` 完全没有的一块**：约 17 分钟，ABC 请整形外科医生逐张照片分析他的脸。

**Dr. Pamela Lipkin**（纽约鼻整形专科，从业 20 年）：

> `His skin is wider. His nose is getting thinner by every six months. His lips are getting thinner. His eyebrows are getting higher. His eyes are getting deflated every time. His cheek bones are getting bigger.`

> `it's obviously, he's trying to look Caucasian`

> `I think Michael Jackson is addicted, addicted to plastic surgery`

> `Michael Jackson has what we call an end stage nose, a crucified nose. One that's beyond the point of no return.`

> `nasal cripples, people whose noses have been done so many times that there's no nose really to breathe through`

关于白癜风：

> `It's the most unusual case of vitiligo I've ever seen. I think he's pleased〔to change〕his skin, possibly to blend in what might have been a vitiligo.`

**Dr. Stephen Hoefflin**（曾给他做手术，到 1990 年代末）：

> `He only did what Jackson asked him to do.`

> `I think he wanted a feature that bothered him to be made smaller, more sculptured.`

> `I think he's done more than I recommended in terms of the changes.`

**J. Randy Taraborrelli**（传记作者，跟了 25 年）：

> `He didn't want to be Michael Joseph Jackson. He just wanted to be something else. And he went about the business of doing that.`

⚠ **这一块必须标注边界**：它全部出自主张「他整容过度」的一方，医生的证词是电视节目选的、不是法庭采信的；`Hoefflin` 那句「他只做了 Jackson 要求的」既是帮他（不是医生自作主张）也是损他（他自己要的）。**它证明的是「2003 年的美国电视观众看到了什么」，不是「他的脸到底怎么回事」。**

### F5 脸部专题顺手挖出的一条旧素材

ABC 用了他 1979 年对 20/20 说过的话：

> `People just wouldn't let him live a normal life… they seem to me differently. They won't talk to me like they will an next door neighbor.`

⚠ 这是 **1979 年**的素材，比整件事早 24 年。ASR 转得不好，只当线索。

---

## G. 一个自证的发现：反驳片转引对方时也剪了

这一条是本轮最值得记的方法论结果。

**ABC 原播出带里**，Bashir 对 Chris Wallace 说：

> `One of the most disturbing things is the fact that a lot of disadvantaged children go to Neverland. It's a dangerous place for a vulnerable child to be. Now, I'm not saying that I saw any evidence of Michael Jackson being involved sexually with any children — quite the contrary.` **`He was very charming towards the children.`** `But what I'm saying is that children who are vulnerable should not be going into the house of a billionaire superstar where they sleep in his bed.` **`That is entirely wrong.`**

**反驳片转引这一段时**（`13` B1 记的版本）：

> `…quite the contrary. But what I am saying is that children who are vulnerable should not be going into the house of a billionaire superstar where they sleep in his bed.`

**两处被删：`He was very charming towards the children.` 和 `That is entirely wrong.`**

删掉的这一句，**恰恰是对 Michael 有利的那一句**——Bashir 亲口说他「对孩子很有魅力」。

所以这套材料现在有了一个完整的自证：

| 谁 | 剪了什么 | 对谁有利 |
|---|---|---|
| Bashir 播出片 | 剪掉「我严重烧伤过」十秒 | 对 Michael 不利 |
| Bashir 播出片 | 剪掉 moonwalk 教学（ABC 版再剪一次） | 对 Michael 不利（去掉手艺人一面） |
| **反驳片** | **剪掉 Bashir 夸他「对孩子很有魅力」** | **对 Michael 有利（让对手显得只会指控）** |
| ABC 版 | 剪掉「I would never dream of」 | 对 Michael 不利 |

**结论：任何一方在引用对方时都在剪，而且剪的方向都对自己有利。** 这条比「纪录片不客观」这种泛泛的判断有用得多——它说明**唯一能信的只有原始录音**，而原始录音现在有三份（ITV 版、ABC 版、他自家机位的未播素材）。

---

## H. 播放效果：毁形象的同时抬了销量

ABC 旁白在片尾给的数字：

> `Since Monday, when the Michael Jackson documentary was first broadcast in Britain, record stores there report a surge in sales of his albums. Some stores have even sold out.`

⚠ 这是 **ABC 在 2003-02-06 的说法**，没有给具体数字，也没有引出处。当「当时的报道口径」用，不当统计用。

**但它和 `13` 的材料并起来看很有意思**：同一部片子让他被全球讨论成「危险的人」，同时让他的唱片在英国卖到脱销。**形象与销量在 2003 年是反向走的。**

---

## I. 对已有文件的修正

| 文件 | 原来 | 现在 |
|---|---|---|
| `12-bashir-2003.md` A 节 | 把两份并列成「同一 item 的两个文件」，暗示 117 分钟是更完整的版本 | **明确是两个不同播出带**：ITV/Granada 90:18 vs ABC 117:37；后者不是加长 |
| `12-bashir-2003.md` I 节 | 「117 分钟完整播出带（已定位，未下）」 | **已下载、已转写；它不是"完整版"** |
| `12-bashir-2003.md` E1 | moonwalk 教学原话，未标版本 | **标：仅 ITV 版有，ABC 版整段删除（含位置核实）** |
| `12-bashir-2003.md` H 节 | 「117 分钟版含广告，两者取舍可能不同」 | **已核，取舍确实不同，见 E/F 节** |
| `13-bashir-outtakes-and-rebuttal.md` B1 | Bashir「台上」说法标为「反驳片转引」 | **有一手出处了（ABC 原播出带）；且发现转引时删了对我方有利的一句** |
| `13-bashir-outtakes-and-rebuttal.md` B2 | 同上 | **有一手出处**，ABC 原版末尾多一句 `that the way they're dragged around the world` |
| `13-...` H 节 | 「Bashir 对反驳片的回应，没找到一手出处，不写」 | **部分解决**：他在 ABC Primetime 上谈了播出、被访者反应、自己的判断（F1 十条）。**但对"反驳片"本身的回应仍未找到** |
| `13-...` C4 面具 | 两方（Debbie Rowe / 播出片） | **补第三方：Granada 官方声明** |
| `SKILL.md` 边界节 | 脸部只有「他否认」 | **补批评方专业医学视角那一栏（F4）** |

---

## J. 这块材料不能证明什么

1. **不能证明 ABC 版比 ITV 版「更完整」或「更客观」。** 它多的是包装和评论，少的是正片。两个都是成品，不是毛片。
2. **不能证明「I would never dream of」是他的原话。** ASR 说话人归属不清，回听前只当线索。
3. **不能拿 600 万购物当定论。** 与 ITV 版 28 万差两个数量级，归属也不清。
4. **不能拿整形医生的结论当事实认定。** 那是电视节目请的专家，不是法庭采信的证据。
5. **不能把 Bashir 的「20%」当精确数字。** 这是他自己在电视上说的估计，没有对账。
6. **广告比例没有逐段核算。** 元数据说「about 90 minutes (sans commercials)」，实测 117.6 分钟，中间差多少是广告、多少是他删的 Phil Spector，没算过。**所以「净正片时长两版差多少」这个问题，本文件不回答。**
7. **全部是 ASR，未逐句回听。** 错词对照见 `12` C 节，另需补：`Barbara Walters` → 转成 `Barbara waffles`、`Granada` → `graenada`、`Martin Bashir` → `beshier/beshhir/baser`、`Phil Spector` → `Specter`、`Cynthia McFadden` → `McFaddden/McFten`、`Culkin` → `Cook/Coken`。

---

## K. 还没拿到的

- **ITV 原播出带里的广告**：现在这份 90 分钟是纯正片还是含广告，没确认（片尾接的是 ITV 自己的节目预告，倾向纯正片，但没核）。
- **ABC Primetime 被上传者删掉的那段 Phil Spector**：与本事无关，不补。
- **Granada 声明的原始发布稿**：现在只有 ABC 旁白转述的引语。
- **Michael 声明的原始发布稿**（由谁发出、有没有全文）：同上，只有 ABC 念的一段。
- **Dr. Hoefflin 的原始访谈**：ABC 说「四年前他告诉 ABC 的 20/20」，那是 1999 年左右的节目，未找。
- **Bashir 对反驳片的正式回应**：仍无一手出处。

---

## 附：本次运行记录

- 2026-11-27，archive.org 直下 710,351,205 B（1373 s，517 KB/s）→ 抽 16 kHz 单声道 mp3 → 转写 80,930 字符 → 双向 4-gram 块级比对 → 关键段落位置核实（4 处）。
- 比对脚本：`diff117.py`（117 vs 90）、`rev117.py`（90 vs 117），在会话临时目录，逻辑已写进 B 节可复现。
