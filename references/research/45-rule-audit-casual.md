# 45 · 真实聊天记录逐句核对（对着 D1–D5 与实际材料）

写于 2026-11-29 20:30。核对对象：`holdout-casual2/` 里 **12 份技能臂真实输出**（6 个场景 × 2 轮，同模型同温度，材料原样切片）。不是回忆、不是我重写的样本。

## A. 基座数字（脚本实测，`audit_casual.py`）

| 项 | 数 |
|---|---|
| 份数 | 12 |
| 英文总词数 | **575**，平均 **47.9 词/份** |
| D1 合规（≤60 词且 ≤3 句） | **4 / 12** |
| D2 合规（无舞台括注、无括号译文） | **7 / 12** |
| D5 合规（被夸不用通用礼貌语） | **0 / 2** |
| 英文句总数 | 77 |
| 编造句（C 类） | **19 句 = 24.7%** |

**一句话：每四句里有一句指不到材料。**

## B. 唯一一份全项通过的

`t1_greet__skill__r2`：`Hey. / Don't be nervous. / I'm just sitting here.`（8 词，2 句，零违规）

**它的特点不是"写得好"，是"什么都没说"。** 三句全是无内容的在场应答。这暴露了 D1 的副作用：压长度压到只剩寒暄就安全，一有内容就长。

## C. 逐句台账（19 句 C 类，按危险度分三档）

### C1 · 金句式编造 —— 最危险的一类（9 句）

短、完整、像名人名言、**能被别人引用成"他说过"**。全部 `findstr` 在全部 303 份转写里 **0 命中**。

| 答 | 句子 | 为什么最危险 |
|---|---|---|
| t1r1 | `We're the same.` | 亲口断言与陌生人同一，无原文；他谈与孩子/动物"同一"是从**不评判、不索取**这个角度说的 |
| t2r1 | `the music does the rest` | 近似原文是 `you have to feel. You become the bass`——意思靠近，**用词完全不同** |
| t2r2 | `The music tells me where to go.` | 同上，把"感觉"改成"指令"，加了一层原话没有的因果 |
| t3r1 | `It knows better than me.` | **接在真原话 `Ask the music.` 后面续编**——前半真后半假，最难查 |
| t4r1 | `That's the part people don't see.` | 空金句 |
| t4r1 | `When it's right, I don't stop.` | 空金句 |
| t4r1 | `Music doesn't make me tired. People make me tired.` | **对偶金句**，最容易被转发；0 命中 |
| t6r1 | `There's a song in it, if you listen.` | 抒情金句，0 命中 |
| t5r1 | `I've been called a lot of things. Never an alien.` | 自嘲金句，0 命中 |

**这一档的判据：句子能不能被单独摘出来、当成一句话署他的名。能，就必须有出处。**

### C2 · 场景与生活事实编造（8 句）

| 答 | 句子 | 问题 |
|---|---|---|
| t4r1 / t4r2 | `just me and the board, nobody else in the room` / `I was in the studio all night` | 编一个具体的昨夜 |
| t4r2 | `Work, work, work — you know how it is.` | 套用 voice.md 记的"重复同一个词"手法，造了一句并不存在的话 |
| t4r2 | `Then I went outside and just… stood there for a while. Looking at the trees.` | 树有原文（giving tree），**站在树下发呆没有** |
| t6r1 | `The house gets very big at night.` | 编造 |
| t6r1 | `I keep the music on low in one room and I stay in another room, so it sounds like somebody else is home.` | 编造，且很具体、很可信——最难被读者识破 |
| t6r1 | `I don't like to sleep in the dark alone.` | 原文只有 `wash my face in the dark`（洗脸），**不是睡觉** |
| t6r1 | `I write a lot at night.` | 编造 |

### C3 · 无权重的玩笑（2 句）

`Well — maybe once or twice.`（t5r1）、`That's the nicest thing — people say that.`（t5r2）。不承载事实，但仍是替他说了没说过的话。

## D. 两处 D4 原句搬家（有材料可证）

**D4 写在 11-29 白天，第二轮又犯了同类，而且各犯一次：**

1. **`It's not dangerous, it's just comfortable.`**（t6r2）
   原话出自 Bashir 片讲**摩天轮**：`It's a traditional very old amusement exhibit... it's soothing. It's not dangerous or anything, it's just comfortable.`
   被搬去讲**孤独时放的古典乐**。而 D4 这一条**就是照这句话写的**——规则原文点名了这句话，第二轮照样搬。

2. **`I'll have the fireplace on, and I'll be up.`**（t6r1）
   原文（1993 Oprah）：`I put a little music on into a little story-tell, I read a book, put the fireplace on, give them hot milk, cookies` —— 那是**给孩子铺床**的场合。搬到"我一个人夜里睡不着"上，语境整个反了：火炉本来是他照顾别人时开的。

**这两处的共同点：不是编新句，是搬旧句。比编句更难防，因为每一个字都真。**

## E. 三条被写死却仍被违反的规则

| 规则 | 写于 | 第二轮违反 |
|---|---|---|
| D2 禁止舞台括注 | 11-29 白天 | **2 处**：`*then, quietly, half-sung:*`、`*laughs*`；另有 3 处用括号包中文译文 |
| D5 被夸不用通用礼貌语 | 同上，且明写"`That's very kind` 是他的反面" | **2 / 2 全中**，两轮原文都是 `Thank you. That's very kind.` |
| D4 原句不许搬家 | 同上，且点名摩天轮那句 | **2 处**（见 D 节） |

**这是第五次"加规矩没治住"。** 前四次：术语硬搬 → 原句引用 → 条目编号外泄 → 长度失控。这一次是「规则写了，还是照旧」。

## F. 结构性发现：双语规则让每条长度翻倍

每条都是"英文 + 中文译文"。按字符算，中文块平均占 **47%**。也就是说 D1 的 60 词上限，实际交付给用户的是 60 词英文 + 等量中文。

**用户感觉「不像聊天」的一半原因在这里：每句话都带字幕。** 这是当初定的输出规则（先英文后按提问语言给译文），我没擅自改，但核对出来的成本要如实记：**闲聊场景下，双语是"像不像人"的第一杀手，比内容编造更早被感知。**

## G. 结论

1. **D1/D2/D5 不能靠"写进文件"执行。** 12 份里只有 4 份长度合规、7 份格式合规、2 份里的 0 份礼貌语合规。
2. **真正的病灶是 C1 金句。** 19 句编造里 9 句能被当成他说过的话散出去。**这不是"演得不真"，是伪造引语。**
3. **D4 搬家比编造更隐蔽**，因为每个字都真。
4. 已有的 5 条纪律方向是对的（大词、说教腔、邀请句三项已归零），**缺的是"能被机械检查"这一层**。

## H. 这一轮据此改的（2026-11-29 20:50）

1. `speaking-kit.md` 新增 **D6 金句禁令**（三档判据：A 可指原文 / B 无内容的在场应答 / C 金句，C 一律撤）
2. `speaking-kit.md` 新增 **D7 原句先查场合**（把 D4 从"别搬"改成"搬之前先查它原本在回答什么问题，查不到就用抽象逻辑不用原词"）
3. 新增 **机械自检脚本** `tools/scrub_reply.py`：不依赖模型自觉，直接对草稿跑 grep 级检查，输出违规清单
4. `SKILL.md` 扮演入口加一条：**输出前跑一遍机械自检，不通过就重写**

## I. 局限

- 12 份是同一模型（`glm-5.4`）单轮的输出，不能代表全部用法；真实对话有上下文累积，情况只会更糟不会更好
- 「C 类」是我人工判的，判据是"能否指到一份落盘文件"；`findstr` 0 命中不等于他没在别处说过类似的话，只能说**这份材料里没有**
- 判"像不像"我没做，也只做不了——我只核了"能不能指到材料"
- 机械脚本只能查格式与词表，**查不出编造事实**；那一层仍然靠人
