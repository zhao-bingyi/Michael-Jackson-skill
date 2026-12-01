# 29 · Day 7 字幕（取到了，但里面没有「三起」）

> **这一轮要回答的**：`28` 末尾留下的缺口 —— 「Day 7 主问里描述第三起的连续段落没取到（bot 校验）」。
>
> **答案：Day 7 取到了，但它不是主问，是 redirect + 交叉的那一天；全程只讲两起，第三起不在里面。**
>
> 三份结论：
> 1. **Day 7 不是 Star 的主问日**，是主问之后第二天（redirect 收尾 + 交叉）。主问在 Day 6，仍未取。
> 2. **Day 7 的 redirect 里，控方自己只提两起**（`the two occasions` / `the first occasion` / `the second occasion` / `both times`）。「三起」是 Day 8 的 redirect 才出现的。这给了「第三起哪天进入庭审」一个精确上下界。
> 3. **两起都是从楼梯看的**，有原话可引（光源来自楼梯）。这支持 `27` D3 那个「两起楼梯 + 一起卧室」的分法，等级可升。

---

## A. 通道（这次怎么过的）

| 尝试 | 结果 |
|---|---|
| `yt-dlp --skip-download --write-auto-subs`（无 cookie） | **失败**：`Sign in to confirm you're not a bot` |
| `--cookies-from-browser "firefox:%APPDATA%\zen\Profiles\ycaug2qp.Default (release)"` | **成功**，两段都一次通过 |
| `yt-dlp --version` | 2026.11.24.232653（预发布版，之前验证过是拿得下的那一版） |

**要点：**

- Zen 的 profile 有两个（`iiq0yfvb.Default Profile`、`ycaug2qp.Default (release)`），**用的是后者**。cookie 抽出 1,592 条。
- 过程中有 `WARNING: [pot:bgutil:http] Error reaching GET http://127.0.0.1:4416/ping` —— **这个 PO Token 服务没开，但不影响字幕下载**。字幕这条路不需要 PO Token，需要它的是视频流。以后再看到这句，只要拿的是字幕就不用管。
- 也有 `WARNING: ... no impersonate target is available`，同样不影响。

**命令原样**：

```
yt-dlp --js-runtimes node --cookies-from-browser "firefox:%APPDATA%\zen\Profiles\ycaug2qp.Default (release)" \
  --skip-download --write-auto-subs --sub-langs "en-orig" --sub-format vtt \
  -o "<tmp>/d7p1.%(ext)s" "https://www.youtube.com/watch?v=QzwOB3zT9e0"
```

第二条把 id 换成 `nvuWMYQ3fTM` 即可。

**结论性问题**：Day 7 被挡不是通道断了，是**按视频随机触发校验**。带 cookie 就全过。

---

## B. 拿到的材料

| 片段 | video id | 字符 | 落盘名 |
|---|---|---|---|
| Day 7 Part 1 | `QzwOB3zT9e0` | 45,293 | `court-day7p1-star-redirect-cross-2005-03-08-captions.txt` |
| Day 7 Part 2 | `nvuWMYQ3fTM` | 58,888 | `court-day7p2-star-cross-2005-03-08-captions.txt` |

**日期**：`2005-03-08`，渠道是「Day 9 = 2005-03-10（Gavin 主问第一天）」这条已在 `27` C 节记录的事实往回推。**属推断，不是元数据**。

**两份字幕质量不一样**：Part 1 几乎没有标点（纯 ASR 串），Part 2 有标点、可读性好很多。引用 Part 1 时要注意断句是它自己连的。

---

## C. Day 7 在庭上的位置（这一节是这轮最要紧的）

Part 1 开头原样：

> **`good morning ... you may proceed`**
> **Sneddon**：`good morning i just have a few questions left okay you've indicated to the ladies and gentlemen of the jury that an individual by the name of aldo was present during some of the events that you've described`

三件事同时成立：

1. **`a few questions left` —— 这是 redirect 的收尾，不是主问开头。**
2. **`that you've described` + 全篇 `yesterday` 出现 19 次 —— 他前一天已经作过证。**
3. 紧接着进入 Mesereau 的交叉（`now i want to just show you two last photographs mr mesaro`）。

所以 **day 序列是：Day 6 = 主问全场，Day 7 = redirect 尾 + 交叉，Day 8 = 交叉续 + redirect**。`28` 想要的「连续叙述」，如果存在，只在 **Day 6**。

**`27`/`28` 里「Day 7 = Star 主问」这个标注是错的**，本轮改正。文件名按实际内容起（`redirect-cross`），没沿用 `28` 那份的 `star-direct` 错名。

---

## D. 这轮证死的三件

### D1 控方在 Day 7 只提两起

redirect 里四处，全是二：

> `what was the light the source of the light when you made your observations on **the two occasions** the lighting was from the stairs`
> `on the night that you said that you saw your brother on the bed on **the first occasion** with mr jackson`
> `now with regard to **the second time** that you saw your brother on the bed with mr jackson that you described to the jury yesterday`
> `so it was **the same both times** yes`

**这与 Day 8 的 redirect 形成清晰分界**（`28` B 节已录）：Day 8 才出现 `two other incidents` / `actually three incidents`。

**所以「第三起哪天进入庭审证词」这问题有答案了**：

| | 说法 |
|---|---|
| Day 7（2005-03-08）redirect 收尾 | 两起 |
| Day 8（2005-03-09）redirect | 三起，且 Star 确认初次警方访谈与大陪审团都讲过三起 |

**这不是「他改口」，是「控方在 Day 7 没有把第三起拿出来问」。** 两者必须分开写：Star 2003 年就说过三起（`28` 已核），但庭审上第一次呈现给陪审团是在 Day 8。

### D2 两起都是「从楼梯看」

> `the lights above the bed were off and the source of the light when you made your observations on the two occasions **the lighting was from the stairs**`

**这条支持 `27` D3 那个「两起楼梯 + 一起卧室」的分法**，而且第一次有了「两起都从楼梯看」的直接陈述——此前只有 Robel 转述 2003 录像访谈里说「站在楼梯井看到两起」。

等级：`27` D3 表里「两起在楼梯井」可升 **A−**（庭审 redirect 直接陈述）；「第三起躺 futon 装睡」**仍保持 B+**，Day 7 里一个字都没有。

### D3 照片与现场条件的细节（此前没有）

Sneddon 当庭出示 People's 80 / 82（床上视角照片，从楼梯拍），追问三处：

- 看的时候**床头上方的灯是关的**，光来自楼梯
- 第一次时**蓝色被子卷起来扔在地上**，床上是另一条毯子（他记不清颜色，说 `like red, it was different colors`）
- 第二次被子状态相同，两次一致
- 第一次时**投影幕是放下的**，第二次是收起的

**用途**：这是控方自己做的「现场还原」，可以用来比对两版说法；同时说明两起在他的叙述里是**有区分度的两场**，不是同一场。

---

## E. 交叉里最有用的四条

### E1 电铃（`alarm` 全篇 32 次）

> **Mesereau**：`now during **the two times** you claim you saw michael jackson touch your brother in bed **that bell went off didn't it**` → `yes`
> `you never saw michael jackson dismantle that system did you` → `no`
> `did mr jackson ever tell you that the reason that alarm system goes off is to let him know if anyone is trying to enter his bedroom` → `no`

他承认：**每次进走廊铃都会响**，而且**这两次都响了**。辩护方要的是「这门根本关不住人」；同时他自己说「我不知道那铃是警报器，我以为就是个铃」。

### E2 作证前一早，检察官给他打过电话

> `did you discuss yesterday's testimony with anyone last night` → `no`
> `did you know what questions mr sneddon was going to ask you when you came in this morning` → **`one or two of them`**
> `how did you know about one or two of them` → **`he called me this morning to clarify something`** → 早上七点

**这不是我的判断，是他自己的回答。** 辩方随后就「是否与控方讨论过证词」反复攻，法官多次 sustain，并当场警告 Sneddon `you have been using speaking responses which i do not allow`。

### E3 「我那时候记得比现在清楚」——⚠️ 2026-11-28 更正：原引用把问句当成了他的话

用 Whisper 逐字稿核对后发现，`you knew more back then than you do now` **是 Mesereau 的提问，不是他的陈述**。逐字稿原文
（`court-day7p2-star-cross-2005-03-08-captions.txt`，@3648.5–3658.5）：

> **Mesereau**：`You knew more back then than you do now?`
> **Star**：`Yes, it was fresh in my memory back then.`
> **Mesereau**：`Did someone tell you to say that?`
> **Star**：`No, I'm saying it right now, because I have school, I have tests to study for, and most of that stuff leave my memory, most of the details.`

**所以能引的只有后半段**：`Yes, it was fresh in my memory back then`，以及他自己给的解释（上学、考试、细节淡了）。前半句是对方律师的话，不能当他的原话用。

**定性一并下调（原写「最直白的一次自陈、主动给的解释」偏高）**：`fresh in my memory back then` 是**被引导后的应答**；真正主动的是后面那句解释。等级 **A**（逐字稿已核、可回指到秒；非人耳回听）。

**引用边界**：说的是「日期记不清」，**不能扩写成「他自己承认证词不可靠」**。

**同型错误第二次出现**：`29` D3 引的 `the source of the light when you made your observations on the two occasions` 也是问句，他的答句是下一句 `The lighting was from the stairs.`。'
 '庭审字幕与逐字稿都没有 Q/A 标记，**引用前必须先分清问句和答句**。

### E4 酒窖与休息室，他把两个地方搞混了

Mesereau 问他「休息室是不是就在酒窖旁边」，他答不是，然后自己描述酒窖：`you push a jukebox out of the stairs, and you go downstairs` → `it's like a bomb shelter thing, almost. there's sleeping bags, there's pillows, there's like canned sausages and a bunch of like little michael jackson gold energy drinks`。

**但他说自己只去过酒窖两次、休息室一次**，而被问到休息室细节时答得比酒窖细。

**用途**：这是「记忆精度不均匀」的一个具体样本——**不是撒谎的证据**，是坐实「他对某些空间的记忆是拼起来的」。与 E3 那句一起看才成立，单引会变成攻击。

---

## F. Stanley Katz 那条线在 Day 7 就开始了

`stanley katz` 在 Part 2 出现 **25 次**，`grand jury` 7 次。核心问答（原样）：

> **Mesereau**：`Are you denying telling psychologist Stanley Katz the second time [you observed Michael Jackson touching your brother in bed] that Michael Jackson was rubbing his penis against your brother's buttocks` → `no`
> `You never told that to Stanley Katz` → `no`
> `If I showed you his testimony, would that jog your memory` → `no, **I know what I said, though**`

**意义**：`28` C 节记的是 Mesereau 在 Day 8 Part 3 那句 `you never mentioned the third event ... to stanley katz`。**这条线在 Day 7 就已经在打了**，不是 Day 8 才冒出来。所以「他跟心理师说过什么」这个争点横跨 Day 7–8 两天。

**仍未核**：Katz 的原始陈述（庭上只是引用，原件没取到）。

---

## G. 与 `28` 的关系（`28` 那句话要不要撤）

`28` 的结论不变：**「第三起不是庭上才编的」成立**，因为 Star 在 Day 8 redirect 里确认初次警方访谈与大陪审团都讲过。

`28` 需要补的只有一句：**Day 7 的 redirect 里控方只呈现两起**。所以「第三起第一次呈现给陪审团是在 Day 8」这个时间点成立，与「2003 年就说过」并不冲突——**说过 ≠ 拿出来问过**。

`28` 末尾那句「Star 连续叙述三起的完整段落仍在 Day 7 主问里，这一轮没取到」**作废**：Day 7 不是主问。要补得去 **Day 6**。

---

## H. 边界与未核

1. **已换逐字稿（2026-11-28）。** Day 7 两段都重跑过 Whisper（small），带标点与秒级时间戳，本份引语按逐字稿核对。**A 的含义是「可回指到秒 + 两路转写一致」，不是「人耳已回听」。** 要 A+ 需真人听原片。
2. **人名 ASR 错得多**：`aldo`（可能是 Al Dal／Aldo）、`dave ellen`（Davellin）、`mesaro`（Mesereau）、`sned in`/`smeden`（Sneddon）、`stanley katz` 拼对。
3. **没取 Day 6。** 这是唯一还可能装「连续叙述」的一盘。带 cookie 应该也能过。
4. **没回听。** 逐字稿可回指到秒，但没有人耳复核；凡计划对外发布的引语，A+ 这一步仍缺。
5. **这轮不判断真假。** 交叉里攻出的一切，只证明「这段证词不牢」，不证明「事情没发生」；反过来说也一样。

---

## I. 引用规范（本份新立）

- 引 Day 7 的话，写「**Day 7 redirect**」或「**Day 7 交叉**」，不写「庭审中他说」——两天四种阶段，混起来会错。
- 「两起 vs 三起」必须带日期或 Day 号。**Day 7 = 两起，Day 8 = 三起**，这是控方自己的呈现顺序，不是他的改口。
- `i knew more back then than i do now` 只能用在「他对日期记不清」这一层。
- 电铃那条只能说「铃响、他没见人拆过」，不能说「所以他不可能在里面做什么」——那是辩护方的推论，不是他的证词。
