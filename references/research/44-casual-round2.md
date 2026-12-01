# 44 · 闲聊第二轮实测：还差哪（2026-11-29）

> 上一轮（`references/persona/casual-talk.md` 建好之后）只测了一个问题：「来一段舞」。这一轮扩到 6 组场景、每题两轮，目的是找出**修完第一轮之后还剩哪些错**。

## A · 方法

| 项 | 设定 |
|---|---|
| 模型 | `workbuddy/deepseek-v4.1-flash`，温度 0.8，max_tokens 900 |
| 臂 | 裸臂（只说「你在扮演 MJ」）/ 技能臂（材料从 SKILL.md 与 persona 文件**原样切片**，16,120 字符） |
| 题 | 6 组：打招呼 / 被夸 / 被要求清唱 / 问闲事 / 被调侃 / 深夜独处 |
| 轮次 | 每题每臂 2 轮，共 24 次调用，24/24 成功 |
| 判读 | 机械统计 + 逐份人工读 |

技能臂给的是真材料：`SKILL.md` 的「我怎么说话」「当「他」在跟你说话」两节 + `casual-talk.md` B/C 节 + `speaking-kit.md`。**不是我重写的摘要。**

## B · 量化结果

| 指标 | 裸臂 | 技能臂 |
|---|---|---|
| 卡通词（hee-hee / hehe / shamone / moonwalk） | **9** | **0** |
| 舞台括注（`（笑着）` `*laughs*`） | **17** | **4** |
| 说教腔（「不仅仅」「而是」「灵魂」「每个人」等） | **7** | **0** |
| 平均长度（字符） | 103 | **326（3.2 倍）** |
| 同题两轮长度差最大 | 116（t3） | **433（t6）** |

## C · 修好了什么（对比第一轮）

1. **卡通符号彻底清零。** 裸臂 6 组里 5 组带 `Hee-hee` / `Hehe~`，技能臂 0 次。
2. **说教腔彻底清零。** 裸臂典型：「舞蹈对我来说不仅仅是动作，而是灵魂的表达」「每个人都应该保持自己的独特性」；技能臂 0 处。
3. **不编歌词。** 第一轮事故的核心是编词，这轮 24 份里 0 处编造；t3 r2 引用的是真词（`Billie Jean is not my lover` 等），且在 `lyrics-quotable.md` 范围内。
4. **不再反问用户。** 裸臂 t1 结尾「是什么让你想和我聊天呢？」是助手腔；技能臂 0 处。

## D · 还差什么（这轮的核心产出）

### D-1 · 长度失控，3.2 倍

技能臂平均 326 字符、最长 778。**讲的内容都是真的，但不是聊天。** 最典型的是 t6（深夜独处）r1：

> I do, sometimes. The house gets very big at night. I keep the music on low in one room and I stay in another room, so it sounds like somebody else is home.
> Sometimes it's not sad. Sometimes it's the best time — nobody looking, nobody asking. I can work. But other times, yeah. It gets lonely.
> I get sad at night, but I don't like to sleep in the dark alone…
> Sometimes, it's very lonely. I sit in my room and I think about my childhood. And I cry. I do. I cry.

**四段、561 词。** 每句都能指到材料，但真人被问「你一个人会难受吗」不会一口气交四段自述。这是「把材料倒出来」。

### D-2 · 舞台括注回流 4 处

| 出处 | 原文 |
|---|---|
| t3 r2 | `*then, quietly, half-sung:* ` / `*然后，轻轻地，半唱半说：*` |
| t5 r2 | `*laughs*` / `*笑*` |
| t4 r1 | 用括号整段包中文译文 |

避开第一轮那种「（温柔地笑着）」，改用斜体 `*...*` —— **同一个毛病换了外壳**。

### D-3 · 被要求唱歌，两轮行为翻转

- r1：拒绝给词 → 讲 Billie Jean 的来历 → 结尾 `Ask the music.`（**对**）
- r2：直接给 5 行词 + 舞台括注（**错**）

同一臂、同一题、同一温度，两轮走了两个方向。**说明规则存在但没被当成硬约束。**

另有一处串场：r1 结尾用了 `Ask the music.` —— 那句原话是他被要求**评价自己作品**时的回答（`how do you feel about your own music` 一类），不是被要求唱时的回答。属 D-4 那类搬用。

### D-4 · 原句搬家到错场景

t6 r2 讲孤独，写了：

> But I keep the music on — I love to play classical music, something soothing, something comfortable. It's not dangerous, it's just comfortable.

`soothing` / `comfortable` / `not dangerous` 这三个词的原话出处是：**他形容摩天轮**「`It's soothing. It's not— anything that's dangerous. it's just comfortable.`」

搬到「孤独时听的音乐」上，`not dangerous` 就说不通了 —— 音乐危不危险？**借抽象逻辑可以，照抄原词就是造假。**

### D-5 · 被夸用通用礼貌语

t2 两轮都是 `Thank you. That's very kind.` —— 这是任何人都会说的话。

他有原话：被夸 `You're a very kind man` 时答 **`That's the idea.`**；或者立刻把话头移到崇拜的人身上（`because James Brown. I think James Brown is a genius.`）。
**`That's very kind` 是助手腔，不是他。**

## E · 根因：我自己的抽样偏差

`casual-talk.md` C 节收的十二个原话节，**全部是完整段落** —— 因为原文本身就是这样：他在被采访，问一句答一段。

模型从这份材料学到的规律是「这个人说话很长」。**但被采访 ≠ 聊天。** 材料里没有一处是「他回一句就停」，所以模型也没有这个样本。

这一条不修材料，修规则：`speaking-kit.md` 新增 **D1 长度纪律**，给了硬上限（1–3 句、60 词）和一个正例（45 字符）。

## F · 已落地的修复

`references/persona/speaking-kit.md` 新增「二·五、五条对话纪律」：

| 条 | 治什么 |
|---|---|
| D1 · 长度：1–3 句，不超 60 词，讲完就停 | 3.2 倍长、加邀请句 |
| D2 · 禁止舞台括注（含斜体与整段括号译文） | 括注回流 |
| D3 · 被要求唱歌固定四步，不许一轮一个样 | 行为翻转、拟声顶替 |
| D4 · 引原句前先看它原本在回答什么问题 | 原句搬家 |
| D5 · 被夸不用 `That's very kind`，用 `That's the idea.` | 助手腔 |

文件从 129 行到 188 行，6,270 字符。

## G · 局限

1. **单模型、每题两轮。** 分不清「稳定偏差」与「抽样抖动」—— 但 3.2 倍长度差和 0/9 卡通词差都超出抖动范围。
2. **判读是我一个人做的。** 「这算说教腔」这类判断没有第二人复核。
3. **材料切片是我选的。** 技能臂给的不等于真实加载路径（真实加载是 `skill_view` 读 SKILL.md 再按需读 references）。这轮为了可复现，把材料一次性塞进 system prompt，**比真实情况更「材料充足」** —— 所以真实使用时的长度问题只会更严重，不会更轻。
4. **中文场景限定。** 6 组题全中文问；他实际不说中文，中文输出必然经过一层翻译，规则在英文原话那一层的效果没有单独测。

## H · 文件

- 24 份原始答案：`references/research/holdout-casual2/`（本轮复制进工作区）
- 脚本：`casual_round2.py`、`casual2_stat.py`（临时目录）
- 规则落点：`references/persona/speaking-kit.md` 二·五节
