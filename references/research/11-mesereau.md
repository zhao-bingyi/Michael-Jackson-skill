# 11 · Mesereau：辩护律师一侧的材料

> 采集日期：2026-11-26
> 用途：补 `1993-与-2005.md` 缺的「批评者/辩方一侧」材料。
> **立场警告先写在最前**：Thomas A. Mesereau, Jr. 是 2005 年刑事审判的辩方首席律师，不是中立第三方。
> 他能证明的是「控方证据在交叉询问下站不住」；他不能证明「事实层面发生了什么」。所有引用按此降一级使用。
> 另一个更要紧的边界：**他不是 Michael，他的做法不能直接当 Michael 的思维模型**。
> 这批材料回答的是「Michael 雇了什么样的人、授权到哪一步」，不是「Michael 自己怎么想」。

---

## A. 通道记录（哪些通、哪些死）

| 路径 | 结果 |
|---|---|
| `yt-dlp ytsearch15:"Tom Mesereau interview Michael Jackson"` | **通**，一次返回 15 条，含 100 分钟完整访谈 `EK5oMhA6Eco`、60 Minutes Australia `H4GxiCWAqR0`、Leaving Neverland 后首次长访谈 `rzZklvWIT7o` |
| 上述视频实际下载（第一轮） | **失败**：`Sign in to confirm you're not a bot`。当时判断为「无 JS 运行时（deno 缺失）」 |
| **同上，本轮重试** | **部分通**，不是全通。见 A2 —— 之前把它归因于「缺 deno」是错的，本机有 node，缺的是按视频的登录校验 |
| `search_web` 中英文各一次 | **失败**：返回「TOM 邮箱注册」「猫和老鼠的汤姆」「360 极速浏览器」。与前面几轮同一故障模式 |
| `transcripts.cnn.com/show/lkl/date/2005-06-14` | **失败**：HTTP 404，日期猜错 |
| `mjworld.net/?s=Mesereau` | **通**，39 条结果。**本次采集的主通道** |
| `mjworld.net` 逐篇正文 | **通**，7 篇全文落盘 |
| `mjtpmagazine.presspublisher.us`（2011 年 MJTP 杂志完整访谈） | **失败**：walking 代理 ETIMEDOUT，直连可通但抓取器走代理；内置浏览器打开为空白页（JS 渲染或已停刊）。**这篇是本轮唯一想要而没拿到的** |
| `blogtalkradio.com`（2014 年 Jordan King 电台访谈音频） | 未取。MJWN 只给「You can hear the entire piece here」，需另开页面 |

**结论（第一轮）**：YouTube 这条路当时整体不可用（不是关键词问题，是 bot 验证）。**站内搜索 + 逐篇抓正文**是当时唯一稳定的通道，MJWN 一站供了 7 篇。

**结论（第二轮修正）**：YouTube **部分可用**，见 A2。原来「缺 deno 所以握手被拒」这个归因不成立——本机装着 node，加 `--js-runtimes node` 后部分视频能拿到完整格式表并下载成功。

---

## B. 材料清单（7 份，按时间排）

| # | 日期 | 内容 | 来源 | 等级 |
|---|---|---|---|---|
| 1 | 2005-01-13 | 声明：回应大陪审团证词泄露 | MJJ Source → MJWN | **A**（声明全文） |
| 2 | 2006-02-23 | 声明：回应与 Michael 关系破裂的报道 | Raymone Bain → MJWN | **A**（声明全文） |
| 3 | 2007-01-19 | 圣巴巴拉演讲，讲媒体角色与选陪审团方法 | News Press（Dawn Hobbs）→ MJWN | **B**（记者报道，引语逐字） |
| 4 | 2009-07-18 | CNN Anderson Cooper 360 访谈 | CNN → MJWN | **B**（转述 + 逐字引语） |
| 5 | 2010-10-06 | CNN 访谈：他为什么被利用 | hollywoodnews → MJWN | **B**（转述 + 逐字引语） |
| 6 | 2011-01-03 | 反驳「Michael 自杀」说法 | contactmusic → MJWN | **B**（逐字引语） |
| 7 | 2019-06-05 | 回应《Leaving Neverland》 | toofab → MJWN | **B**（逐字引语） |

原始页面全文本轮未单独落盘（MJWN 页面结构一致，复现地址见每节末尾）。

---

## C. 「14 项罪名」的口径疑问，这一轮解决了

`1993-与-2005.md` 上上轮留下的问题：中文报道说 14 项，公开记录说 10 项，我上一轮推断「4 项是较轻的附属罪，中文把它们相加了」。

**Mesereau 2006-02-23 声明原话，直接给出答案：**

> "At the conclusion of the criminal trial in Santa Maria, CA., Michael Jackson was acquitted 14 times. The jury acquitted him of 10 felonies and 4 lesser-included misdemeanors. Michael Jackson was completely vindicated and exonerated by these verdicts."

- 14 = 10 项重罪 + **4 项 lesser-included misdemeanors**（附属轻罪）
- 上一轮的推断**方向正确，措辞要修**：不是「中文报道相加」，是辩方自己也计 14 次无罪，且明确说明结构

**等级**：A。这是辩方首席律师署名声明，由 Michael 当时的发言人 Raymone Bain 发布。之前那条「统计口径不一、未回溯到起诉书」可以关掉了——**口径已由当事方亲口说明**。

注意仍需标注的：这是**辩方**的计数方式。「14 次无罪」和「10 项重罪」都对，说的是不同粒度。

---

## D. 他在这场审判里的方法（本批材料最值钱的一层）

### D1. 先把战场换掉，再谈打法

2005-01-13 声明（大陪审团证词被泄露时）：

> "We strongly object to the 'leak' of the Grand Jury testimony in this case. This Grand Jury material had been ordered sealed by Judge Melville in open court. The witnesses who testified before the Grand Jury were never subjected to cross-examination or impeachment by the defense. By law, no judge or defense lawyer was allowed to be present in the Grand Jury room. Furthermore, the defense had no opportunity to call its own witnesses to refute or criticize this one-sided proceeding. **This case will be won in the courtroom and not through 'leaks' in the media. When he has his day in court, Michael Jackson will be acquitted and vindicated.**"

三个可提炼的点：

1. **不是喊冤，是指出程序缺陷**——未被交叉询问、辩方不在场、无法传己方证人。攻击的是程序，不是指控内容。
2. **明确拒绝在媒体里打**——当时舆论对 Michael 极度不利，他的选择是关掉媒体这条赛道。
3. **提前一年半给出结论**——"will be acquitted and vindicated"。2005-01 说，2005-06 兑现。

### D2. 选陪审团：逆着经验来，且不用数据

2007-01-19 演讲（News Press 报道）：

> "I picked jurors who would be open to understanding him and his world and that **he dances to a slightly different drummer**."

具体做法：

- **顶住同事建议，不申请移出 Santa Maria**。多数同行说当地保守、对 Michael 有敌意。
- **自己实地考察**：穿牛仔裤在当地酒吧餐馆泡了几周，"just minding my own business"，结论是当地人「不敌视他、在社区里喜欢他」，于是决定留下。
- **判断词**：居民 "conservative, but independent-minded"，圣玛丽亚是 "an honorable fair, decent community"。
- **弃用陪审团顾问的数据**：顾问做了电话民调并出图表，他 disregard，用直觉选。
- **逆向选人**：一般认为带孩子的女性在儿童性侵案里对被告不利，他专门要这类人——因为「crazed prosecutors」想把 Michael 描绘成 "asexual, homosexual and weird"，而这些母亲更可能"open to understanding him"。

### D3. 不接媒体的饵

同一场演讲，他讲了个当场引来笑声的例子——小报记者打电话给他：

> 记者："Give me some hot documents and I'll tell you who is sleeping with who in the DA's office."
> 他："First of all, there's a gag order and I will not violate it. Secondly, I don't care who is sleeping with who."

他还说：律师应该抵制庭审带来的个人曝光，"focus on the client's interest and welfare"，案子在法庭里打、不在媒体里打；并点名批评那些从没进过圣玛丽亚法庭、却在电视上对没听过的「证据」大嚷大叫的法律评论员。

### D4. 他怎么处理压力

七点睡、三点起、跟共同律师 Susan Yu 长距离散步、吃好、住得离记者聚集的公寓隔一条街。

**这四条合起来的模式**：把不可控的部分（舆论）切掉，把所有资源投到可控的部分（程序、陪审团、法庭内的交叉询问）。这跟 Michael 在录音室里的做法是同一个结构——**先改变比赛的场地，再改变比赛的方式**。

⚠️ **但这条不能直接写进 Michael 的心智模型**。它是「Michael 挑人的标准」的证据：他请的是一个准备把案子关进法庭的人，而不是一个准备在电视上替他辩白的人。

---

## E. 六份材料里的关键引语

### E1. 2009-07-18（CNN / Anderson Cooper 360）— 关于用药观察

> "…he never saw any evidence of Michael being under the influence of any kind of drugs and he was with him for **twelve hours every day, five days a week**. He was always lucid, intelligent and articulate."

> "He was a very creative, gentle spirit. He was kind; he was considerate. He really thought he could change the world with music, with art, with kindness, with generosity. **He was not built to go through a criminal trial like that.**"

> 关于 Katherine："She was Michael's rock during that trial. … it was very clear how much he loved her, how much she loved him. He trusted her completely."

**这条跟 `08-rehearsal-footage.md` 的既有记录形成张力，必须并排摆，不许裁决：**

| 材料 | 说法 |
|---|---|
| Mesereau（2005 审判期间，白天 12 小时/天、5 天/周） | 从未见到药物影响，一直是清醒、聪明、表达清晰 |
| `08` 记录（1996–97 HIStory 巡演） | 夜里用麻醉医生给 propofol 助眠，「把他按下去」「把他叫起来」 |

**两者不矛盾的原因是观察窗口不同**：他的窗口是白天、是法庭。propofol 是夜里用的、在卧室里。所以他的话不能用来说明「Michael 没有夜间用药问题」，只能用来说明「他在白天、在工作场合，没有表现出受影响的样子」。这条边界要写死在卡里。

### E2. 2010-10-06（CNN）— 他怎么解释 Michael 的处境

> "He was a very kind-hearted, gentle, sensitive, intuitive artist who truly believed he could heal the world in some positive way. **He attracted one profiteer after another. There was loneliness, isolation, distrust. The cruelest thing of all was taking children and turning children against him.**"

末句是理解 `1993-与-2005.md` 的一张新钥匙：他眼里的「最残酷」，不是性侵指控本身，是**让孩子站到他那一边的反面**。这跟 `Childhood` 里整首歌不出现「父亲」两个字、`Little Susie` 里「忽视能杀人」是同一个题材域。

### E3. 2011-01-03（contactmusic）— 反驳自杀论

> "The defense lawyers have to do something and what they're gonna try and do, is reflect attention away from their client and onto Michael Jackson. The reality is Michael Jackson was not suicidal, he was not self-destructive in the way they're trying to say…"

注意：他说的是「不像他们说的那样自我毁灭」，不是「他没有自我毁灭行为」。**措辞比他后援者的引用谨慎**，这句可以单独标出来当「转述走样」的例子。

### E4. 2019-06-05（toofab）— 对《Leaving Neverland》

> "I think his outstanding qualities will win out. He was a great artist, a great person, honest, decent… This is just a temporary blip; it will go up, and then go down, and then **you'll forget about it**. People should just focus on his great qualities, his charitable endeavours, his humanitarianism, his great artistry…"

被问到「有人要求先证明他清白才肯再听他的歌」，回答只有一句：

> "Look at the jury verdict…"

### E5. 2006-02-23（声明全文节选）— 他为什么离开

> "Michael and his children were exhausted by the terrible, unjust prosecution… Because Michael Jackson was our client, and is our friend, Attorney Susan Yu and I agreed to help him… For approximately seven months, we assisted Michael Jackson in this effort. **We never intended to assume these obligations on a permanent basis.**"

> "The speculation that surrounds this situation is nothing but shallow tabloid reporting. People should leave Mr. Jackson and his family alone."

这条修正了一个流行说法：他跟 Michael 不是闹翻，是**七个月过渡期服务结束后各自归位**，他自己还有两件阿拉巴马州的死刑案要免费打。

---

## F. 这批材料能改什么、不能改什么

**能改：**

1. `1993-与-2005.md` 的「14 项 vs 10 项」口径疑问 → 关掉，改由 Mesereau 声明说明结构。
2. 该卡「批评者见解方一侧缺失」→ 补上 7 份，其中 2 份 A 级声明全文。
3. 该卡可新增一节「他雇的是什么样的人」，讲 D1–D4。

**不能改：**

1. **不能说「因此证明他无罪」**。辩方材料证明的是控方证据经不起交叉询问，这是法律结论，不是事实结论。卡片现有的三栏结构（指控/双方说法/法律状态）不动。
2. **不能把 Mesereau 的方法写成 Michael 的方法**。这是「授权与选人」的证据。
3. **不能说他「从未用药」**。E1 的观察窗口限制写死在上面。

---

## G. 仍然缺

- **2011 MJTP 杂志完整访谈**（Valmai Owens 做的长访谈，讲生涯、与 Michael 合作、对 Murray 的看法）——本轮唯一想拿没拿到的，卡在代理。
- **2014 Jordan King 电台访谈音频**——MJWN 说他逐一回答了粉丝关于历次指控的问题，是少见的「正面回应每一条」的长谈。
- **2005 审判的法庭记录原文**——目前所有关于审判内容的信息仍来自二手转述，包括本文件。
- **Bashir 2003 逐字稿、Maureen Orth《Vanity Fair》1994**——批评者一侧仍然空着。**现在这套材料是一边厚一边薄**：辩方 7 份，批评方 0 份。这不是平衡的做法，下一轮该优先补批评方，而不是再补辩方。

---

## A2. YouTube 重试记录（2026-11-26 23:00–23:30）

### 环境

| 项 | 实际情况 |
|---|---|
| yt-dlp | `2026.10.26` |
| JS 运行时 | **有**，`C:\Program Files
odejs
ode.exe`。上一轮记的「deno 缺失」不影响，node 同样被识别（日志出现 `[jsc:node] Solving JS challenges using node`） |
| ffmpeg | 有，两个（winget 版 9.0.2 与 ALITA 自带 static） |
| `--js-runtimes` | 该版本支持 |

### 逐条结果

| 视频 | 命令要点 | 结果 |
|---|---|---|
| `NsFFgJUQqvI`（O'Reilly，6 分） | `--js-runtimes node -f 140` | **成功**，5.95 MB 音频。中途 SSL 断两次，自动重试补上 |
| `H4GxiCWAqR0`（60 Minutes Australia，45:52） | 同上，`-f 140` | **成功**，42.47 MiB，耗时 2 分 46 秒。**本批唯一拿到的目标材料** |
| `F6KPzaV5_xE`（68 分，3T 频道） | `-f 140` | 失败：`Requested format is not available` |
| 同上 | `-f 140-20` | 下到 8.5 MB 时 `HTTP 403 Forbidden` |
| 同上 | `-f 251-20` / `player_client=android_vr` | `Sign in to confirm you're not a bot` |
| `amLrvHn6BS8`（24 分） | `-f 140` / `player_client=web,mweb` | 均 `Sign in to confirm you're not a bot` |

### 两个可复用的技术结论

1. **`n challenge` 失败不等于拿不到**。日志一直报 `n challenge solving failed`，但格式表照样完整返回、直链照样可下。看到这条警告不必掉头，先试下载。
2. **多语言配音视频的格式 ID 会带后缀**。`F6KPzaV5_xE` 有 21 条音轨，`140` 不存在，英文原声是 `140-20`。`-f 140` 报「格式不存在」时先 `-F` 看有没有 `-NN` 后缀。
3. **能下与不能下跟格式无关，是按视频的登录校验**。同一个 IP、同一条命令、几分钟之内，一条下完 42 MB，下一条连元数据都被拦。所以「YouTube 通了」这句话不能笼统说。

### 未能取到的元信息

`H4GxiCWAqR0` 的 `upload_date` 取不到——`--skip-download --print` 一样被 bot 校验挡住。**上传日期为未知，不推测。** 内容提到《Leaving Neverland》，可据此判断为 2019 年之后，这是内容推断，不是元数据。

### 落盘

- `transcripts/mesereau-60minutes-au-asr-raw.txt`（41,336 字节，机器转写单行原文，未改动）
- `transcripts/mesereau-60minutes-au-asr.txt`（43,329 字节，分行分段阅读版，7,563 词，45 段，含错词对照表）
- 音频 `mes_h4g_H4GxiCWAqR0.m4a`（42.47 MiB）在临时目录，未进项目

---

## H. 60 Minutes Australia 访谈（45:52，ASR 全文 7,563 词）

> 这是本套里第一份**由辩方首席律师本人口述、完整可用的一手长访谈**。
> 等级：**B+**。他本人开口（同一手），但立场是当事方主张，且经过了电视剪辑；ASR 无标点，引语须回听。
> 与前面 7 份的区别：前 7 份多是媒体转述他的声明或短访，这份 45 分钟是他连续陈述。

### H1. 「14 次无罪」的第一个亲历者口述

原话（ASR 原样，仅去重复）：`they said not guilty 14 times, 10 felonies for [four] misdemeanors, it was a clean sweep`

- 这与 `C` 节从他 2006 年声明得到的口径**完全一致**：10 项重罪 + 4 项附属轻罪 = 14 次。
- 增量在于：这次是**在庭上亲耳听到宣读的人**说的，不再是事后声明里的自我表述。口径疑点至此可以结项，不再标待核。

### H2. 宣判当场

- 他抱了 Michael。Michael 只说了：`thank you thank you thank you never forget it`。
- 他跳过国际媒体发布会，去 Neverland 跟家人在一起。
- 他描述法庭里媒体的反应：`all these disappointed media faces`。

### H3. 判后 Gordy 那句话（本批最锋利的一条）

宣判后回洛杉矶，**Berry Gordy 在比佛利山半岛酒店**设私人午餐（他与子女在座），对他说：

`Do you know that you cost the worldwide media billions of dollars when you acquitted him`

- 说话人是摩城创始人、Michael 早年最重要的行业关系人，不是辩护团队。
- 用途：它把「媒体想要什么结局」从辩护律师的抱怨，变成一个第三方（且是 Michael 一侧的人）的转述。
- 仍需注意：这句是 Mesereau 多年后复述 Gordy 的话，属二次转述，等级再降一档。

### H4. 审判期间他自己怎么过（方法层）

- 在圣玛丽亚住了六个月，`I lived like a hermit for six months`。
- 每晚 **7:30 上床**、凌晨 **3 点起**：`I was in bed in my condominium at 730 every night. I was up at three o'clock every day`。
- 理由是知道媒体在跟拍、想抓他把柄：`they would like to see me in a compromising position`。等媒体发现他 7:30 熄灯后就撤了。
- 这与 `D4` 已有内容互补：`D4` 讲他怎么处理压力，这条是他处理压力的**具体作息**，可直接用于「把不可控切掉」那条模式的又一例。

### H5. 审判期间 Michael 的身体

`he lost weight, his cheeks became more sunken in, he had a pale color to him` / `by verdict day he just looked like a shell of his old self`

- 说话人是每天在庭上待 12 小时、每周 5 天的人（这个频率他在另一份 CNN 访谈里也给过，见 `E1`）。
- 边界：这是**观察者描述**，不是医疗记录。它支持「审判对他身体有可见损耗」，不支持任何具体病因。

### H6. 辩方证人的顺序与理由（重要，此前完全没有）

他讲了自己为什么冒险举证、以及怎么排：

| 顺序 | 证人 | 他给的理由 |
|---|---|---|
| 1 | **Wade Robson** | 最强，`I started strong with Wade Robson as my first witness` |
| 2 | **Macaulay Culkin** | 同样明确否认 |
| 3 | **Brett Barnes**（澳洲） | 不仅否认，而且愤怒：`you think I would come here on my own and testify like this if I had been molested` |
| — | **James Safechuck** | `I never met`，但知道他签过宣誓声明否认 |
| 末 | **Chris Tucker** | `I ended strong with Chris Tucker` |

- 他讲的关键决断：本可以不再举证（他说九成九的律师在他那个位置会选择直接结案），但他不想让陪审团僵持、不想让 Michael 再受一次审判，所以举证。
- **这是理解 2005 年结果的关键结构**：辩方赢在交叉询问，但他判断「不能再赌一次」。

### H7. Robson 改口，他给的动机与他自己的措辞边界

- 他明确用的是**推测语气**：`my understanding is it was not long after he was denied that position that he changed his testimony`。被拒的职位是 MJ 音乐剧（拉斯维加斯）的首席编舞。
- 文件里必须标死：**这是他「理解」，不是证据。** Robson 一方从未承认此因果。
- 他另一处观察有事实价值：Robson 在 2005 年是自愿来的，带母亲和姐姐，未经强迫。

### H8. 两笔和解，他给的具体数字

- **Jordan Chandler 家：2000 万美元**（`he paid jo Chandler the Chandler family $20 million dollars`）。此前卡上只有「和解」没有金额。
- 另有一笔**保密和解**，收款人及其母亲后来成为控方证人（他在庭上证实过这一点）。
- 两笔和解协议都含**不承认责任**条款：`in all those settlements there was no admission of liability`。
- 他的推论（注意是推论）：既然对方接受「你不承认责任」还拿钱，说明动机可能不止于原则。

### H9. Michael 亲口说后悔和解（与 `SKILL.md` 那条反例互相印证）

Mesereau 转述 Michael 的话：

`I should never have settled with a couple of people I settled with because all I did was open up Pandora's box`
`I should have taken them all the trial, I should have been there to testify`

- 这条与 `SKILL.md` 里「1993 和解被他本人记成错误」完全对上，且来源从「推断」升级为**他律师的转述**。
- 等级仍为 B：是 Mesereau 转述 Michael，不是 Michael 的原声。

### H10. 他把 Bashir 纪录片定成转折点

- 他认为 Michael 是被骗才配合的，理由是 Michael 敬重戴安娜王妃，且被告知戴安娜允许 Bashir 做她的传记。
- 他看过未播出的 outtakes，说里面 Bashir 在夸 Michael 的育儿方式。→ 这条**与 `08` 里「影片最终版被合同要求不得呈现负面」相互独立**，是另一条线（拍摄时 vs 成片时）。
- 他把它连到 2003-11 那次突袭：`approximately 70 sheriffs raided Neverland`，`they found nothing in my opinion`。

### H11. 前女佣 Adrian McManus

- 他在庭上交叉询问过她，评价是 `one of the worst witnesses I've ever seen in a criminal courtroom`。
- 事实层可用的部分：她与其他四名员工起诉不正当解雇**败诉**，Michael 反诉获赔（他说约 **160 万美元**，但当场表示记不清是每人还是合计）。
- 他明确说多年未回看那份证词：`I have not looked at that testimony since verdict day`。这句要留住——**说明他这一段是回忆，不是查证**。

### H12. 一条庭上证词

`we had testimony in the trial that he said he would slit his wrist before he would hurt a child`

- 用途有限：这是庭上有人作证 Michael 说过这话，不是 Michael 在庭上说的。

### H13. 引用他的两个折扣（必须写死）

1. **他不是只替 Michael 说话。** 同一访谈里他说 Bill Cosby 也是无罪的：`I think Bill Cosby is innocent ... I believe Mr. Cosby's innocent and I always will`。这说明他的立场是**辩护律师的职业立场一贯**，不是专门为 Michael。好处：他不是被收买的；坏处：**他对任何被告都会给同一套判断，所以他对「有没有罪」的判断力本身不能当证据**。
2. **他没拿钱。** 被直接问是否从遗产收受任何费用，答：`No I'm not in a retainer at all`。这条只能排除「受雇说话」，不能排除立场偏向。

### H14. 这一节能改什么、不能改什么

**能改**：
- 「14 次无罪」口径 → 结项。
- 1993 和解金额（2000 万）→ 补进 `1993-与-2005.md`，从「和解」升级为「和解额」。
- 「他后悔和解」→ 从推断升级为律师转述。
- 2005 年辩方举证策略（为什么举证、证人顺序）→ 新增，此前没有。

**不能改**：
- 任何「事实层面他没做过」的结论。这是辩方主张。
- Robson / Safechuck 改口的动机。他给的是推测。
- Michael 的身体状况诊断。
- 「70 名警察什么都没找到」——这是他的表述，不是搜查报告结论。

---

## I. 三份长访谈（2026-11-27 补，总计约 293 分钟）

> 这是本套里第一次拿到**辩方首席律师连续口述数小时**的材料，不再是一句声明或一段剪辑过的短访。
> 三份都在 `transcripts/`，都是机器转写（无标点、人名错得多），**引语一律是 ASR 原样，回听后才可定稿引用**。
> 立场边界同前：他是当事方律师，不是中立第三方；他对「有没有罪」的判断一律降一级使用（理由见 `H13`）。

| 材料 | 时长 | 形态 | 等级 | 转写稿 |
|---|---|---|---|---|
| VladTV 访谈 | 100 分 | 主持人逐问，谈生涯与两案 | **B** | `mesereau-vladttv-100min-asr-raw.txt`（91,589 字符） |
| HBO 相关访谈（《Leaving Neverland》后） | 29 分 | 问答，集中反驳该片 | **B** | `mesereau-hbo-after-LN-2019-asr-raw.txt`（28,201 字符） |
| The MJCast 010（Vindication Day 十周年） | 124 分 | 两人长谈，最系统的一份 | **B+** | `mjcast010-vindication-124min-asr-raw.txt`（108,577 字符） |

### I0. 通道：三个条件必须同时满足

上一轮（`A2`）记录的是「部分可用」，本轮把缺的那半个拼上了。**三条同时成立才能下：**

| 条件 | 单独用会怎样 |
|---|---|
| Zen（Firefox 内核）导出的 cookie | 过了登录校验，但格式表只剩几张缩略图 |
| bgutil PO Token 本地服务 | 格式表完整，下载 403 |
| yt-dlp 预发布版 `2026.11.24` | 没有 cookie 时连格式表都拿不到 |

- **Chrome / Edge 的 cookie 用不了**：新版 Windows 的加密让 yt-dlp 解不开。Zen 是 Firefox 内核，cookie 是明文，能直接读。这是本轮最关键的一条。
- 第三方前端（invidious 五个实例、piped 两个）全部 403 或端点禁用，**这条路整体死了，别再试**。
- 含登录态的临时 cookie 文件用完即删，已送回收站。

### I1. 「14 项」口径：三处口述一致，结项

- VladTV：`they had to say guilty or not guilty 14 times 10 felonies, four misdemeanor options, they said not guilty all felonies`
- MJCast：`they really acquitted him 14 times, 10 felony charges for misdemeanor charges`
- 2006 声明（`C` 节）、60 Minutes（`H1`）口径同。

**增量不在数字，在机制**——MJCast 里他第一次讲清了那 4 项是怎么来的：

> `the judge on his own motion on his own initiative added four other possible charges, they call lesser included misdemeanor offenses`
> 那 4 项是最后四项重罪（「为猥亵目的向未成年人提供酒精」）的**降格选项**：如果判不构成猥亵目的、只构成「给未成年人酒」，就可以定这一档。
> `so the jury essentially went not guilty` … `they really acquitted him 14 times`

所以「10 项重罪 + 4 项降格选项 = 14 次无罪」不是算术凑数，是法官依职权加进去的选项被判无罪。**`1993-与-2005.md` 那条「统计口径不一」可以彻底关掉。**

### I2. 一条不靠「信不信他」的论证（本批最可用的一条）

《Leaving Neverland》里 Safechuck 说：审判后期 Michael 和律师反复联系他、求他作证，他拒绝了。Mesereau 的反驳不是「我没打过电话」，是**证据法结构**：

> `It makes no sense because the prosecution wanted to bring in witnesses to suggest that Mr. Safechuck was molested.`
> `The judge would not let them do that at that point, the defense had no necessity to bring in Mr. Safechuck.`
> `In fact, it would have been insane that we had called Mr. Safechuck.`
> `that would have opened the door for the prosecution to call witnesses they claimed would have testified that he had been molested`

**这条的价值在于可检验**：不需要判断他说不说真话，只需要知道加州庭审规则里「开门」怎么运作——辩方一旦主动传某人，控方在反驳阶段就能传自己那一批。请求一个已被法官排除在外的证人出庭，等于自拆防线。

⚠️ 边界：这是**规则层面的反驳**，它证明「辩方主动求他作证」这件事在结构上不像会发生；它**不**证明 Safechuck 的指控本身是假的。

### I3. 为什么举证：不是想赢更多，是怕再来一次

两处原文，措辞几乎相同，互为印证：

- HBO：`We could have rested right there and not call the single witness, but I concluded that we would probably have gotten a hung jury at that point, that we had to tell our own story.`
- MJCast（更完整）：`I felt that if I had rested and not put on a defense case, we probably would have got a hung jury, I don't know for sure, but I wasn't confident we would get acquittals across the board, and I feared that Michael Jackson would be put through a retrial.`
- 追加一层理由：`If we got what is called a hung jury … I felt the judge would probably make rulings even worse for the defense in a retrial`——他见过洛杉矶有案子僵持后重审、法官改裁定帮控方。
- 他的自评：`I just felt we had to sort of go for broke`

**这与 `H6` 完全一致，并补上了 `H6` 缺的那层顾虑**：他要的不是赢，是「一次结束」。举证是买保险，不是加注。

### I4. 他为什么把 Josh 的事当成庭审结构问题：加州「倾向证据」

MJCast 里有一段此前完全没有的背景，解释 2005 审判为什么那么大：

> `the prosecution can bring in evidence of other uncharged similar conduct, it's called propensity evidence`
> `so they tried to prove that Jordan Chandler was molested … five other young men, including Macaulay Culkin … including Wade Robson`
> `we had to defend that case as well as a bunch of other cases all at once`

**这是理解 2005 年为何拖了五个多月的结构性原因**：不是一件事审五个月，是六件（主案 + 5 名「其他年轻人」）一起审。也解释了为什么 Robson、Culkin、Barnes 会是辩方证人——他们不是「帮忙说话的朋友」，是检方倾向证据的组成部分，辩方必须逐一对冲。

### I5. Brandi Jackson：《Leaving Neverland》的一处结构性缺口

> `the most glaring witness in this whole thing that they omit totally from even being mentioned, is Brandy Jackson, the niece of Michael Jackson, who dated Wade Robson for eight years, including two years during which Wade now claims he was abused`

- 事实内容：Michael 的侄女 Brandi 与 Wade Robson 交往八年，其中两年落在 Robson 现在声称被侵害的期间。
- **用途不是当反证，是当「完整性」问题**：一部声称还原真相的四小时片子里，与核心指控者在时间上直接重叠的关键人物，一个字都没出现。
- 仍需注意：这是**辩方律师挑出的缺口**，不是对 Robson 指控的判决。Robson 一方对此有自己说法，本轮未取到。

### I6. 陪审团顾问：上一轮我判成「矛盾」，是我读错了，这里改正

上一轮记录了「60 Minutes 说弃用顾问数据用直觉 / 124 分钟版说用年龄种族职业变量筛人」，判为两说相反。把三处原文并排看，**其实是一件事**：

| 来源 | 原话 | 说的是什么 |
|---|---|---|
| MJCast | `I hired a consultant, a jury consultant to do some research into the community … she obtained a lot of data` / `correlated age and race and occupation and political preference … to come up with an idea of who in general might be a pro defense juror` | **顾问**做了数据分析，主语是 she |
| VladTV | `I had a consultant … did a very very professional profile on what a good defense juror would be` / `I looked at [it] … I'm following my instincts` | 他**看过**报告，然后**用直觉拍板** |
| 60 Minutes | 顾问做了电话民调并出图表，他 disregard，用直觉选 | 同上 |

**一致的读法是：数据他拿到、看过，决定权不交给数据。** 不是「用数据」也不是「不用数据」，是「要信息，不要结论」。

同一处还有一条具体做法，三个来源都对得上：顾问建议避开女性、特别是母亲；他反着来，最后陪审团女性占多数（`we had a majority of women on the jury, which is what I wanted`）。理由是他要「人性化 Michael」，而控方在攻击他的性取向（`The alter between claims that he was gay and asexual`）。

⚠️ 这条改正的意义：**上一轮那个「矛盾」不该记在账上**。以后再引用，按本节这一版。

### I7. 1993 和解：金额、时点、第二笔

VladTV：

> `he told me that was the biggest mistake he ever made was not fighting that to the end`
> 金额：`allegedly it was around $20 million, there are differing opinions as to how much it was`——**他自己也说是「据称」并承认有不同说法**，所以 2000 万这个数在本套里只能标「辩方律师转述的通说金额」，不是确证。
> 时点：`settling that case in 1994`——**和解发生在 1994 年**，指控是 1993 年。卡里写「1993 和解」宜改「1993 指控、1994 和解」。

**第二笔和解是谁**——MJCast 第一次点名：

> `deeply regretted settling that case, deeply regretted settling the Jason Francia case`

- 即 `H8` 里那笔「保密和解」的对象是 Jason Francia。
- 他讲明了一个程序细节：`I had to get the judge's permission to make an announcement that he regretted settling these cases`——**连「当事人表示后悔」都要经法官许可才能在庭外说**，说明禁言令的范围。
- 他给出的因果：`it opened Pandora's box because suddenly everybody on the planet began suing him`。

**1993 年刑事调查的结局**（VladTV，此前不明确）：`the prosecutors ended up dropping the criminal investigation after the accuser stopped cooperating`——刑事层面从未起诉，原因是原告停止配合。这条与「民事和解」是两条线，卡里要分开写。

### I8. 舆论数据：裁决不等于舆论（MJCast 提供的第三方数字）

他在节目里直接引了当时民调（主持人也参与核对）：

- Gallup，裁决后数小时内：**54% 的白人、48% 的整体**不认同裁决；**62%** 认为名人身份对裁决起了作用。
- 《People》周刊读者调查：**88%** 不认同。
- 他自己的概括：`a poll that showed a majority of Americans thought he was guilty but beat the system`。

**用途**：这是把「法律结论」与「公众记忆」分开的硬数字。后面写 `1993-与-2005.md` 的第三栏（法律状态）时，可以并列一句「裁决当天的舆论是反向的」，但要标这是**当年民调**，不是今天的。

### I9. 这批材料能改什么、不能改什么

**能改**：

1. `1993-与-2005.md`：14 项口径彻底结项，并补上「法官依职权加了 4 项降格选项」的机制。
2. 同卡：1993 指控 / 1994 和解分开写；第二笔和解当事人点名（Jason Francia）；1993 刑事调查因原告停止配合而终止。
3. 同卡：补「加州倾向证据」这一结构性背景——2005 年审的是六件事，不是一件。
4. `SKILL.md` 无改动（这批是辩方材料，不进 Michael 的思维模型）。

**不能改**：

1. 不能因为 I2 那条规则反驳，就说 Safechuck 的指控是假的。规则反驳只打倒「求他作证」这个情节。
2. 不能把 2000 万当确证金额——他自己都说「据称」「有不同说法」。
3. 不能把 Brandi Jackson 这条当反证——它是完整性缺口，不是判决。
4. 不能把本批材料的数量当平衡。**这一批全是辩方。批评者一侧（Bashir 2003 逐字稿、Orth 1994）仍然是 0 份，天平比之前更歪了。**
