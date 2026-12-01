# 21 · Gloria Allred 一侧

**采集日期**：2026-11-27
**这一份解决什么**：批评方最后一个未碰的来源。此前批评方有 Dimond（电视调查）、Orth（杂志长文）、Bashir（电视纪录片）三条线，Allred 一条完全空着。

**先说定位，因为它决定了这份材料能被用来说什么**：Allred 不是 1993 案的主代理人。她 1993 年 8 月底受托代理 Jordan Chandler，**9 月 10 日就退出，只待了大约两周**；此后接手的是 Larry Feldman。2005 年那场刑事案她也不是任何一方的代理人。

所以她在这一案里的价值不是「她知道什么」，而是：**指控方一侧如何搭媒体框架、如何把对话从事实转到程序**。她是这一侧唯一留下完整发言记录的人。

---

## A. 通道记录

| 目标 | 结果 |
|---|---|
| `search_web` 三组不同关键词 | 全部返回邓紫棋《GLORIA》、知乎读音讨论。**这条通道在本主题上彻底无效** |
| Bing（浏览器）搜 `"Gloria Allred" Michael Jackson statement` | **有效**，一次给出 1993/2002/2004/2015/2022 五个时点的标题 |
| Bing 的 `ck/a` 跳转链接 | **无效**，点击不跳转；Google 的 `goto?url=` 同样无解 |
| UPI 直链 | 403 |
| Wayback 快照（UPI） | 404 |
| Wayback CDX API | 503，两次 |
| `latimes.com/sitemap/1993/09/03/` | 404 |
| **维基条目 `action=raw` + urllib** | **最有效**。147,846 字符源码里带完整 `<ref>` URL，一次拿到全部 LA Times 归档地址 |
| **LA Times 归档页 + urllib** | **有效**。格式 `la-xpm-<YYYY-MM-DD>-me-<ID>-story.html`，正文在 `data-subscriber-content>` 之后，无付费墙 |

**下次省一步**：要报纸当期报道，先抓维基源码拿 `<ref>` 里的 URL，再直抓归档页。不要先试搜索页、CDX、站点地图。

原文五份已落 `transcripts/`：
- `latimes-1993-09-01-3-more-players-emerge-raw.txt`（6,674 B）
- `latimes-1993-09-03-allred-calls-accuser-courageous-raw.txt`（6,937 B）
- `latimes-1993-09-11-allred-says-shes-off-case-raw.txt`（3,531 B）
- `latimes-1993-09-14-new-lawyer-retained-raw.txt`（2,410 B）
- `cnn-2002-12-04-mj-to-allred-go-to-hell-raw.txt`（4,838 B）

---

## B. 受理当天只发一句话（1993-08-31，A 级）

《洛杉矶时报》1993-09-01 报道。律师 Rizzo 当天在四处接受采访、抛出「Jackson 出 35 万买父母沉默」的说法，场面很乱。她的反应是全部拒绝：

> "I represent the child in reference to the child's relationship to Michael Jackson."
> "That's the only comment I'm going to make today."

报道对她的说明是 `who has built a career on high-profile cases`——**她把高曝光当职业能力，但在受理第一天一个字的外推都不给。**

## C. 记者会：她把战场从事实挪到程序（1993-09-02，A 级）

地点 Regent Beverly Wilshire Hotel。这是她在这一案里唯一一次完整表态，也是批评方 1993 年最集中的一次框架声明。

她先定身份：受托是**双方父母共同的要求**（`retained at the request of both parents`），自称孩子的发言人。

然后四句，全是框架不是事实：

> 男孩 `courageous`，`wants to have his day in court`
> 存在 `a concerted effort to deflect attention away from what happened between Michael Jackson and the child`
> "We will not allow mudslinging or smoke screens to divert attention from the real issues in this case."
> "Do his assorted wise men and front men think that Mr. Jackson should be above the law?"

**时间点很要紧**：这个记者会在 Jackson 一方公布 8 月 17 日那盘电话录音的**第二天**。对方拿出的是一盘录音（事实材料），她回的是四条主张（程序立场）。

**这四句里没有一个事实断言。** 没有说「他做了」，没有说「有证据」，没有引任何文件。她说的是：真问题不是我们说了什么，是他是否高于法律。

## D. 退出：她拒说原因（1993-09-10/11，A 级）

> "That is correct."（确认自己已不在案）
> "I can't make any further comment, unfortunately."

报道给的结构：**这个案子的代理人一直在换。** 父亲一方 Barry K. Rothman → Richard G. Hirsch；男孩一方 Allred → Feldman。Rizzo 中途自称代表父亲，被 Hirsch 一句话否掉。

## E. 被 Weitzman 推测后，她只否认「被当沙袋」（1993-09-13，A 级）

Jackson 的律师 Howard Weitzman 给了两种推测：要么家庭想避免媒体马戏，**要么她面谈过孩子后认为孩子没说真话**。

她的回应：

> "I do not intend to stand by and allow myself to be used as a punching bag by the likes of Howard Weitzman and his ilk or by anyone else with a vested interest in this case."
> "I hope Howard Weitzman is a better lawyer than he is a mind reader."
> 关于马戏那句：`Howard and his camp have been the ringmasters.`

**这里是这份材料最该被读准的一处**：她没有回答 Weitzman 的实质问题——**她见过孩子之后是否改变了判断**。她说的是「别把我当沙袋」「你又不是我肚子里的蛔虫」「你们才是马戏班主」。三句都在回应对方的态度，没有一句在回应对方的假设。

同时她明确说了不能讲的原因：**律师-客户保密特权**。

所以「她为什么走」在公开记录里至今是空白，只有三种并存的解释：家庭要避开媒体（Weitzman 说法一）、面谈后不信（Weitzman 说法二）、她自己援引的特权（不构成解释）。**三种都不许写成结论。**

## F. 2002 年：她从律师变成施压的第三方（A 级）

2002 年 11 月柏林，他把小儿子抱到四楼阳台栏杆外。她以个人身份致信加州儿童保护服务，要求调查。

> "It's my view that any person who witnesses an act that they believe may be an act of child endangerment ... has a duty, a moral duty, to notify Children's Protective Services and ask for them to investigate."
> "That child could have been subjected to great bodily harm or even death."
> "That's a real baby. That's not a Cabbage Patch doll."

记者把这事问到正在去法院路上的他，他的回答是：

> "Ahhh, tell her to go to hell."

她对他的回应：

> "This isn't going to take the controversy down a notch -- it's only going to heat it up."

**这一条要单独标出来，因为它动了 `SKILL.md` 里的一条规则。** 表达 DNA 第 4 条此前改成「口头不接，作品里点名」。这条是例外：**他对指控者不回嘴，但对以第三方身份施压的人会直接骂，而且骂得很短。**

分界在这里：**指控他的人（把他拖进法律程序的人），他交给律师；给他加压力的旁观者（写信、开发布会、代表舆论的人），他会当场回一句粗话。** 这两种人在他的分类里不是一类。

---

## F2. 2003 年那轮调查的启动键是她（2026-11-27 补，本轮新发现）

此前本节只有她 1993 年那两周和 2002 年那次致信。CNN 2005-03-15 的庭审报道补上了第三段，警探 Terry Flaa 出庭作证：

> 「those complaints were filed with child welfare officials by Los Angeles attorney **Gloria Allred** and **Carol Lieberman**, a television psychiatrist, **neither of whom had any firsthand knowledge of abuse**.」

同一篇里 Flaa 自己的结论：

> 「Flaa said he looked into the complaints and **concluded that there was no evidence of criminal behavior by Jackson. He recommended that the case be closed.**」

调查在 2003 年 6 月被重启，触发者是 1993 案原告律师 Larry Feldman 打给 Flaa 的上司 Klapakis（同篇）。

**意义**：2003 年那轮调查的入口是她和一位电视心理医师向儿童福利部门提的投诉——两人都没有第一手了解；第一轮查完的结论是「无犯罪证据、建议结案」；重启靠的不是她，是另一位律师。

所以她的位置准确说是：**1993 年做了两周代理人；2002 年以第三方身份致信；2003 年这一轮，她是启动键，但不是掌握事实的人。** 三段要分开写，不能混成「她一直在追他」。

等级：A（庭审当日的记者记录，警探本人在庭上作证）。原文落盘 `transcripts/cnn-gavin-cross-2005-03-15-raw.txt`。

## G. 她的方法和 Dimond 是互补的两极

| | Dimond | Allred |
|---|---|---|
| 交付物 | 文件、时间点、供述矛盾 | 程序主张、道德立场 |
| 说话位置 | 记者（在场记录） | 律师（代表一方） |
| 对「他有没有做」 | 长期暗示，但守住了 `I've never said he's guilty` | **一个字不碰** |
| 武器 | 事实密度 | 正当程序 |
| 失效处 | 核心文件从未公开 | 只待了两周，且不解释离开 |

**合起来看，批评方最强的一招不是证明，是把讨论对象换掉：** 从「他做了什么」换成「他是否被特殊对待」。Allred 那四句话就是这个动作的标准写法。对这套视角来说，这是理解他一生处境的钥匙——**他一生都在用反驳事实指控的方式，回答道德和程序指控。**

## H. 边界（写死，不许越过）

1. **她不是主代理人。** 两周，1993 年 9 月 10 日退出。她的表态只覆盖 8 月底到 9 月中这半个月。
2. **她没有一条事实断言。** 上面所有引语都是立场、程序、道德主张。**不能拿她的话当证据用。**
3. **退出原因不明。** 她援引保密特权，Weitzman 的两种推测都是推测。三种解释并列，不裁决。
4. **2002 年那封信是个人身份**，不是代理任何人。
5. **她没有对 2005 年刑事案、2019 年《Leaving Neverland》的公开表态记录在本材料里**（见缺口）。所以不能用她 1993 年的框架去推她后来怎么看。

## I. 缺口（未取，写明原因）

- **2005 年、2019 年、2022 年她的表态**：TMZ 2022-11-21 那段（她称坚信他是恋童癖）只拿到标题层级，视频未转写；2019 年《Leaving Neverland》之后她的公开说法未找到文字记录。
- **1993-09-02 记者会录像**：只有报纸转述，原音未取。
- **她与 Feldman 的交接内容**：属律师间沟通，公开记录里没有。
- **2004-03-17 关于抚养权的记者会**：只见到粉丝站转述，未见当日报纸原文。

---

## J. 一句话结论

**她是批评方里唯一一个只给程序、不给事实的人，也是唯一一个在半个月内就从这个案子里退出去的人。** 她的价值不是提供证据，是示范了「把事实问题换成程序问题」这个动作怎么写；而她的退出恰好说明，这个动作在 1993 年那个具体案子里没有撑过两周。
