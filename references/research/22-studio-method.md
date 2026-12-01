# 22 · 录音室方法一手材料（Bruce Swedien / Rod Temperton / Quincy）

> 采集日期：2026-11-27
> 用途：补 `03-methods-raw.md` 最薄弱的一块——录音室里的工作方式。此前这一维只有 Quincy 两段口述与零散转引，没有工程师与词曲作者的原声。
> 全部来源为访谈原声（YouTube 音轨 + ASR 转写），非二手汇编。ASR 无标点、有错词，引用前须回听；本文件给出视频 ID 与秒级时长以便复现。

---

## A. 通道与复现

| 编号 | 视频 ID | 时长 | 内容 | 下载条件 |
|---|---|---|---|---|
| S1 | `ZIx2tg6bKnk` | 345 s | Swedien 谈 Thriller、Billie Jean、Earth Song（Top 2000 a gogo 访谈） | 直接可下 |
| S2 | `IFdhF38F3Bc` | 608 s | Swedien 在 Full Sail Live 讲录音室生涯，含 Billie Jean 91 版故事 | 直接可下 |
| S3 | `cHgj43ulJ6U` | 247 s | Swedien 在 GearFest '08 讲 Thriller 前奏的轨道表、狗 Max 的故事 | 直接可下 |
| S4 | `633Nz8Jtttc` | 345 s | Swedien 手持母带讲 Billie Jean 混音、Starlight demo、Michael 便条 | 直接可下 |
| S5 | `TK_rX4MjvA4` | 259 s | Swedien 讲 1993 年西雅图录音的麦克风与走位（音质差） | 直接可下 |
| S6 | `2YFw6nzBHFc` | 698 s | Quincy 讲 Beat It 与 Eddie Van Halen；Temperton 讲 Vincent Price 念白的写作过程 | 直接可下 |
| S7 | `iLUJuw8FJZ8` | 243 s | 同 S6 后半段，Temperton 讲 Vincent Price（短版） | 直接可下 |
| T1 | `P2yD5rrLUSU` | 3428 s | **Rod Temperton，BBC 广播，1981-10-17，Robbie Vincent Show** | **需 cookie** |

### A1. 通道结论

**本轮 YouTube 通道对大部分视频无需 cookie。** `-f 140/bestaudio` 直接下成 9 条。唯一被 bot 校验挡住的是 T1（3428 s，57 分钟长访谈），用 Zen 的 Firefox profile 导出 cookie 后一次下成：

```
yt-dlp --js-runtimes node --cookies-from-browser "firefox:C:\Users\zby\AppData\Roaming\zen\Profiles\ycaug2qp.Default (release)" -f 140/bestaudio -o "out.%(ext)s" "URL"
```

日志显示 `Extracted 1592 cookies from firefox`。注意：**Chrome / Edge 的 cookie 解不开**（新版 Windows 加密），Zen 是 Firefox 内核、cookie 明文可读。这条上一轮已记过，本轮再次验证。

**搜索引擎三路全堵**（本轮实测）：Bing 能搜但不给真实地址——所有结果链接被 `bing.com/ck/a?...` 包装且点击不跳转；DuckDuckGo 的 `html.duckduckgo.com` 与 Mojeek 直接返回「选所有含鸭子的方块」验证码；`telegraph.co.uk` 返回 402（付费墙）、`soundonsound.com` 的旧 URL 返回 410。

**唯一走通且可复用的组合是**：`yt-dlp --flat-playlist` 站内搜索拿真实视频 ID → 直接下载音轨 → `audio_transcribe` 转写。搜索本身不花 cookie，只有部分视频的下载需要。

### A2. 未取到

- `EK5oMhA6Eco` 附近那批长访谈仍受 bot 校验（上一轮已记），本轮未重试。
- Telegraph 2009-06-26《Michael Jackson: How Rod Temperton invented Thriller》——**402 付费墙**，正文未取到。该文是 Temperton 生前少有的细讲创作过程的访谈，缺口保留。
- Sound on Sound 的 Swedien 访谈——旧 URL 410，未定位到新址。
- Temperton 2016 年去世后的 Billboard / Guardian 回顾文——未取，本轮以本人原声为主，评论性回顾优先级低。

---

## B. Bruce Swedien：录音室里的六件事

Swedien 自 1977 年《The Wiz》起跟到《Invincible》，是唯一贯穿全部六张专辑的工程师。

### B1. Billie Jean 混了 91 版，最后用的是 mix 2

这是本项目至今拿到的**最强的一条关于他工作方式的证据**，而且有两处独立互证。

S2 原话（ASR，须回听）：

> "Somebody left Michael and I alone in the studio too long, so we're mixing Billie Jean … and he would say, Bruce, that's perfect, but let's try one more … so we did it and then finally we got up to mix 91 and Quincy came in the control room and said, what are you guys doing in here all this time … Quincy said to me and Michael, he said, Okay guys. Let's listen to mix two. So we played mix 2, it blew it all away … that's what went out on Billie Jean, mix 2."

S4 是另一场访谈，他手里拿着母带盒讲同一件事：

> "To get to this point I did 91 mixes. I had a pile of tapes almost to the sea lamp … this is mix two, this is the one that went out to the public."

**结论**：

1. 他不是「打磨到满意」，是**不设停手条件**——Michael 那句 `that's perfect, but let's try one more` 是这条的准确定义。
2. 停手的力量来自外部（Quincy 进门、给出裁决），不是来自他自己。
3. **91 版之后选回第 2 版，说明第 91 版并没有更好。** 这条不能读成「重复带来进步」；准确读法是「重复买的是排除，不是提升」。这修正了 M1 的表述方向——不是为了变好，是为了确认没有更好的。

### B2. 他从不在谱上看歌，全靠记忆

S1 原话：

> "Never sang his music from the printed page. When we did a vocal for all his music, it was always from memory, he had the lyrics memorized."

配合 B5（提前到场、热身一小时），构成「进入录音室之前所有准备工作已完成」这一条：**录音室只用来做决定，不用来学习。**

### B3. Earth Song 换了另一支麦克风

S1 原话：

> "His vocal approach was so different. For Earth Song that I used a different microphone on him, and for that one song—"

这条价值在于**它是技术选择而不是情绪选择**：同一副嗓子在不同歌上被当成不同的乐器对待。他本人被问「为什么」，回答落在设备上，不落在感受上。

S5 给了更具体的型号（1993 年西雅图那次）：Shure SM7 与 Shure 44（RCA 44 类铝带），并提到他站在一块未上漆的胶合板平台上。

### B4. 关灯录音，他在黑暗里进出麦克风

S5 原话：

> "I'm not afraid to record in the dark … picture this, you're looking through the glass and it's dark but a little pin spot on it, and you see the mic here, and he'll sing his line then he disappears, he's right back in front of the mic at the precise instant."

S4 也有同一场景的版本：

> "If I would be recording him in a room like this … the lights would be off, one light on him."

**这是「用身体当乐器」这一条最直接的物证**：他的走位是编排的一部分，麦克风前的距离是动态的，唱完一句会主动退出光区。工程师必须为此留出余量（S5 顺带提到他从不担心麦克风被碰坏，只担心距离）。

### B5. 提前到场、热身一小时、最长 12 小时

S1：

> "Michael Jackson never came late to a session. A true professional, a true pro. Never came late to a session."

> "Michael would spend the first hour vocalizing. He had a vocal coach, Seth Riggs, that worked with him every day, every session that we did. Michael would warm up and vocalize at least an hour."

> "How long would a session last with him? But till it was done … probably 12 hours straight."

S2 还有一句独立的：

> "Michael was the easiest guy in life in the studio. Always on time, Michael would come to a session early, he'd beat everybody to the studio."

**这条与「完美主义」的通俗印象相反**：拖延不在过程中，在过程中他是最短路径；时间耗在「决定」上（B1），不耗在「准备」上。准备在进门前已经做完（B2）。

### B6. 他会写便条，而且拼错字

S4 展示了一张 Michael 亲手写的便条（原样，含拼写错误）：

> "Bruce, last choir — look how I spell choir — the eyes should be louder"

同一段里他还展示了 Michael 画的插图。S1 也提到 Michael 给歌写便条这件事（"Bruce, make number 9 of Much Too Soon" 一类的便条，且他每张便条都签名）。

**价值**：他的修改指令是具体的、指向混音里的某一层（"the eyes should be louder"），不是「再甜一点」这类形容词。这与 `voice.md` 里「抽象落回器物」那条规则在录音室场景下同构。

---

## C. Rod Temperton：1981 年的一次广播，和 Thriller 的起点

### C1. 这份材料的稀缺性

T1 是 **1981 年 10 月 17 日** BBC 的 Robbie Vincent Show，Temperton 坐在演播室里谈了将近一小时。此时《Off the Wall》已发行两年，**Thriller 还没开始做**。所以这份材料给的是「他还没做 Thriller 时怎么想、怎么工作」，而不是三十年后的回忆——这是本项目里唯一一份时点落在事件之前的一手材料。

### C2. 三首歌是一次写完的，因为没时间见他

Temperton 的原话链条（ASR 须回听）：

1. Quincy 打电话来，要他给 Michael Jackson 和 Rufus 各写一首。他先拒绝：`I really do hate to be involved in two things at the same time`。
2. 因为是 Quincy，他才答应：`just one tune for each`。
3. 但他**从没见过 Michael 也没见过 Quincy 的面**（只在 Quincy 家里聊过一个小时），所以改变策略：

> "As there was no time to meet Michael or Quincy beforehand, I thought to myself, the best thing is to try to write at least three songs and then present him to him and say, well, you know fellows, you can take which one you want."

4. 写作时段：**凌晨三点到早上九点**，因为十点要回 Heatwave 的录音室：

> "It's all kind of written in those hours, you know, between three in the morning and nine, because I was back in the studio with Heatwave at ten."

5. 周末飞 LA，车直接拉到录音室，**两个下午录完三首**（周六下午、周日下午）。
6. 他进控制室问 Quincy 要哪首，Quincy 答：

> "What are you talking about? We'll take all three."

结果是《Rock with You》《Off the Wall》《Working Day and Night》三首进了专辑。

**这条对 M1 是反向证据**：这一次他没有重复到极致，他一次交了三个方案让对方挑。区别在哪，值得在 SKILL 里写清——**他重复的是「已经确定要做的那件事」，不重复「要不要做」这件事本身。** 提案阶段他用数量换命中率，制作用重复换确定性。

### C3. 他的写作方法：把注意力直接对准艺人

T1 原话：

> "The way I like to write is to be able to direct my attention directly at the artist and say, now what do they like and what do they need, and let's try and get together from that. … It suits me much better, actually, under pressure, because then I've got a direction to go in, I know what I've got to do and I can do it, rather than just sitting at home and writing a song."

**这是与 MJ 同一种方法的两面**：MJ 用死线换确定性（`17-rollingstone-1987.md` 已记 Bad 的 1987-06-30 死线），Temperton 用「对象的具体需求」换方向。两人都不是从自我表达出发，是从约束出发。

### C4. Thriller 的开工日期，在它开工前四个月被说出来

T1 里主持人问下一年的安排，Temperton 说：

> "Next year we start with Michael Jackson, February first, for the follow up of Off the Wall."

**1981-10-17 说的「明年 2 月 1 日」= 1982-02-01。** 这是 Thriller 制作起点的一手预告，比事后回忆硬。`06-timeline-now.md` 与 `thriller.md` 应采此日期并注明来源性质（预告，非记录）。

### C5. 「Quincy 怀疑他藏了代笔」那个传说的原始版本

T1 里主持人当面向他求证这个传闻（说他养了一箱隐形词曲作者，晚上放出来写歌）。他的回应是笑着配合，没有否认也没有承认：

> "It does tend to lock me up when I get there, and lock me in the hotel room and says okay, hit it … I don't know what they think, but I'm always trying."

**这条只能当「传闻在当时已经流传、他本人知情并以玩笑回应」，不能当事实。** 记在这里是为了防止以后在别处看到这个说法时误当成新材料。

### C6. 他最喜欢的自己写的歌不是给 MJ 的

T1：

> "Star of the Story — that's always been my favorite song of all the songs I've ever written."

理由：

> "I like songs that set up a move as well as the melody, and that's the nearest I've been able to get to it."

给 George Benson 做专辑时，Quincy 听到他正在写的东西说「这就是 Benson 的路子」，于是做了那首。**这说明他的选择标准是「旋律 + 能被动作接住」，与 MJ 的判据同源。**

---

## D. Vincent Price 的念白：一次被死线救下来的写作

### D1. 完整过程（Temperton 本人讲，S6 与 S7 两版互证）

1. 写《Thriller》时就设想结尾要有一段 talking section，但不知道怎么处理。
2. 想到用恐怖片里的名声音。Quincy 的妻子认识 Vincent Price，Quincy 提议找他，Price 答应了。
3. 原计划让 Price 随便念几句他电影里的台词。**录音前一晚 Quincy 打电话改主意**：

> "The session's at two o'clock tomorrow afternoon and I'm a bit scared because Vincent's never been in on a pop record before … perhaps you better write something for him to say, just in case we get stuck."

4. Temperton 答应了第二天早上起来写，然后**忘了**——第二天九点门铃响，是他英国的出版商来访，早就约好共进早餐，谈生意一直谈到中午。
5. **12 点 10 分** Quincy 打电话问写好没有。他挂掉电话抓纸就写。
6. 等出租车时写了一段，**出租车上又写了两整段**，共三段。
7. 到录音室，看见 Price 的车也刚到。他从后门冲进去，让秘书立刻复印，放到谱架上。
8. 最后**只用两段**。

### D2. 为什么两遍就能录完

Price 的难点不是表演，是时长必须卡在小节里（Quincy 在 S6 里的解释）：

> "You got so many bars to do this speech. You can't end it because we can't have a little instrumental filling until we get back to the main riff, so the narrator has to time it … Vincent did it in two takes."

> "You can't stretch tape. Whatever he does, that's it."

**这是本项目里最干净的一次「约束产生质量」**：不是反复打磨出好结果，是格式（固定小节数）逼出了精确。

### D3. 未发行的第二段念白

S6 的录音末尾附了原始 voiceover session 的片段，其中有 **Vincent Price 念的第二段 verse，从未发行**。ASR 转写如下（有明显错词，回听后方可引用）：

> "Darkness falls across the land / the midnight hour is close at hand / creatures crawl in search of blood / to terrorize y'alls neighborhood / and whosoever shall be found / without the soul for getting down / must stand and face the hounds of hell / and rot inside a corpse's shell / the demons squeal in sheer delight / it's you they spy, so plump, so right / for though the groove is hard to beat / yet still you stand with frozen feet / you try to run, you try to scream / but no more sun you'll ever see / for evil reaches from the crypt / to crush you in its icy grip / the foulest stenches in the air / the funk of forty thousand years / and grisly ghouls from every tomb / are closing in to seal your doom / and though you fight to stay alive / your body starts to shiver / for no mere mortal can resist / the evil of the thriller."

**这条要标清性质**：这是录音室原始素材的片段，不是正式发行文本。用它说明「写了三段只用两段」这件事成立，但**不要把这段当歌词引用**。

### D4. Thriller 原名 Starlight

S4 展示了标着 `Starlight` 的 demo 磁带，两卷：

> "These two reels here are demo tape of the title song for Thriller when it was named Starlight. That was the title of Thriller when Rod wrote it at first. It was called Starlight, and then it became Thriller."

T1 与 S6 也各自提到同一个改名（`The song the world now recognizes as Thriller was originally titled Starlight`）。

---

## E. Quincy 讲 Beat It：一次「不告诉你怎么弹」

S6 原话：

1. 需求是这么提出的：

> "I said it at the time, I need a song like My Sharona, but I mean we need to do like a black version of — you know, just a strong rock and roll thing."

2. Eddie Van Halen 是他**自己叫来的**，没先问过 Quincy：

> "I decided to call Eddie Van Halen and I didn't know him, to come play the solo on Beat It … I said, Quincy's gonna cuss me out every time, because he thought somebody stole … so I did it about three times, and then I called back finally and he was very sweet."

3. 他对 Eddie 说的话，是全套材料里最像「方法」的一句：

> "I'm not going to try and tell you what to play. The reason you hear is because what you do. So let's try three or four takes. Some of it would be over-animated, some of it would be long lines … We'll sculpt it."

**这是「先让他做自己，再剪」的方法**，与 Swedien 的「91 版再选第 2 版」、Temperton 的「写三首让他挑」是同一个结构：**扩大候选，然后筛。**

---

## F. 这一批材料改动 SKILL 的地方

| 位置 | 原表述 | 改后 | 依据 |
|---|---|---|---|
| M1「重复到不需要判断」 | 重复带来打磨 | 重复买的是**排除**，不是提升；停手靠外部裁决 | B1（91 版选回 mix 2） |
| M1 边界 | 未区分提案与制作 | **提案阶段用数量换命中率，制作阶段用重复换确定性** | C2（一次写三首） |
| M4「用身体当乐器」 | 缺物证 | 补：黑暗中走位、麦克风距离动态、胶合板平台、关灯 | B4、S5 |
| 死线机制 | 只记 Bad 的 1987 死线 | 补：Vincent Price 念白是 12:10 一通电话逼出来的三段 | D1 |
| 决策表 | 缺「怎么让人交出最好的东西」 | 新增一行：不告诉他怎么弹，录三四遍再雕 | E3 |
| 时间线 | Thriller 起点无一手日期 | 1982-02-01（1981-10-17 广播中的预告） | C4 |

---

## G. 边界与不可用

1. **全部 ASR，须回听才能定稿。** 转写无标点、人名错得厉害（`Billy Jeanan` = Billie Jean、`Edgar Elen Po` = Edgar Allan Poe、`Star of the story` 疑为 `Star of the Story`、`sea lamp` 疑为 `ceiling`）。本文件所有英文引语标注为「ASR 原样」。
2. **S1 与 S2、S6 与 S7 是同一场访谈的不同剪辑版**，不是独立来源。互证计数时按一场算。B1 的两处互证是 S2 与 S4，**是两场不同访谈**，可以算两次。
3. **Swedien 对整容的判断是他的个人看法**（`bad judgment`），且他给了归因（父亲的批评）。归因部分与 Quincy、Oprah 访谈里的说法方向一致，但仍属在场者的观察，不是他本人的解释。不得写成「他整容是因为父亲」。
4. **T1 是广播节目，中间插了四首歌与两次突发新闻**（南克罗伊登路汽车爆炸），转写里混进了大量歌词与新闻口播。引用时只取对话段。
5. **未取得**：Telegraph 2009 那篇 Temperton 访谈（402）、Sound on Sound 的 Swedien 访谈（410）、Temperton 1981 之后的其它长访谈。
6. 这批材料补的是**别人的观察与转述**，不是 MJ 自己的原话，因此**不提升一手原话占比**（仍 38%）。它提升的是方法维的可证性。
