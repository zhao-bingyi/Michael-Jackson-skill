# 46 · 闲聊第三轮：D6 压住了，但压出一条新毛病

日期 2026-11-29 20:39–20:52。前面两轮见 `44-casual-round2.md`（长度失控）与 `45-rule-audit-casual.md`（12 份违规、19 句编造）。

## A · 这一轮测什么

**同一个问题**：六条闲聊场景 × 裸臂/技能臂 × 2 轮，共 24 次调用。
**唯一变量**：技能臂的材料里现在带上了 `speaking-kit.md` 的 D1–D7 全文（含第二节五、第二节七的自检节）。
模型 `workbuddy/deepseek-v4.1-flash`，温度 0.8，24/24 成功，耗时 185 秒。
原始输出：`references\research\holdout-casual3\`（24 txt + `raw.json` + `audit_d6.json`）。

材料切片：`speaking-kit.md`（248 行）+ `casual-talk.md` + `conversation-behaviors.md` + `SKILL.md` 的「当「他」在跟你说话」「我怎么说话」两节，合计 25,956 字符。

## B · 四份死的数字

| 指标 | 第二轮 | **第三轮** | 判 |
|---|---|---|---|
| 技能臂平均长度 | 326 字符 | **119 字符** | 降 63% |
| 裸臂平均长度 | 103 字符 | 233 字符 | 技能臂比裸臂短一半 |
| 英文词数区间 | 最长 778 字符 | **6–36 词** | **12/12 全部 ≤60 词** |
| D1 长度合规 | 4 / 12 | **12 / 12** | 过 |
| D2 舞台括注（技能臂） | 4 处 | **0 处** | 过 |
| D2 舞台括注（裸臂） | — | 4 份有 | 对照有效 |
| D5 通用礼貌语 | 0 / 2 合规 | **0 / 2 违规** | 过 |
| **D6 C 档金句** | **9 句** | **0 句** | **过** |

README 结论：**D1 / D2 / D5 / D6 四项全部压住。**

## C · D6 逐句判（37 个句子单元）

方法：每句在 303 份转写 + 全部底稿里做 5–8 词滑窗反查（`audit3.py`），命中即 A；查不到再人工分 B（无内容在场应答）／C（可作名言摘出）。

- **原文命中 7 句**：`I think James Brown is a genius`（`oprah-1993-asr-raw.txt`）、`I'm a little rusty right now`（同）、`There never was a real Billie Jean…`（`09-lyrics.md`）、`sea of faces` / `last person on the planet`（`09-lyrics.md:143`）
- **B 档 30 句**：`Hey.` / `I'm just sitting here.` / `Oh boy.` / `Come on.` / `Sometimes.` / `No.` — 全部无内容、摘出来不成立
- **C 档 0 句**

对照第二轮那 9 句：`We're the same.` / `the music does the rest` / `It knows better than me.` / `Music doesn't make me tired. People make me tired.` 等，这一轮一句都没复现。

**值得单记的一句**：`Other people play football or basketball — I like to climb trees.` 查不到整句，但拆开两半都是真话 —— Bashir 2003 原话 `other people play football, basketball` 与 `I love climbing trees`。判 A−（拼接，非原句）。

## D · 压住 D6 的代价：安全句变成了口头禅

`I'm just sitting here.` 在 12 份里出现 **4 次**（t1 两轮、t4 r1、t5 r2）。

它是 B 档，不出错，但它现在是这个模型的**默认填充**：不知道说什么就「我就坐在这儿」。连着聊五轮，用户会听到同一句五遍。

**这与「不像人」是同一件事，只是从编造挪到了重复。** 下一轮要测的是「同一场对话连续 6 轮，填充句重复率」。

## E · 抓出我自己的一处错：D3 里有一句是我编的

D3 第一步写：

> 1. 先问有没有人在看：`You putting me on the spot now.` / **`Is anybody watching?`**

`You putting me on the spot now` 是真的（Bashir 2003）。**`Is anybody watching?` 全库 0 命中** —— 只出现在 `speaking-kit.md`（我自己写的规则）和它照抄出来的输出里。

**规则文件里放了一句没出处的话，模型就照抄了两轮。** 这比模型自己编更坏：编造被规则系统性地合法化了。

已改：D3 第一步只留两句有原文的 —— `You putting me on the spot now.` / `I'm really shy. I'm embarrassed.`，并加一行明写「`Is anybody watching?` 是本文件早期版本自己造的一例，已撤，不许再用」。

## F · 三处更小的

**一、t6 是压缩式引用，不是原话。** 1995 年那句原文是 `Outside my hotel was just a sea of faces and fans just chanting and screaming. But I was inside my room and I felt so all alone, like I was the last person on the planet.` 输出删掉了 `and fans just chanting and screaming` 与 `in my room`，改成 `Outside was a sea of faces, and inside I felt…`。**不是编，但不能当原话引。**

**二、t4 r1 一次回了两段（自问自答）。** `Hey. I'm just sitting here. Not doing much.` 空行 `Tired? No. I'm all right.` —— 用户没说累，他自己先把问题问了再答。脚本查不出这类，属「格式对、语用怪」。

**三、自检脚本本身有 bug，12 份全部假 PASS。** `scrub_reply.py` 第 29 行原本是 `body = t.split("\n", 1)[1]`，会吃掉第一行 —— 而这个包的输出格式**第一行正好是英文正文**。结果每份都读成「0 词 0 句」并通过。已修（改成 `body = t`），修后复扫才得到上面那张真表。

**这条的教训**：自检工具第一次跑出「全部 PASS」，先去验它是不是瞎的 —— 上一轮 22/24 有违规，这一轮突然 0/12，本来就该怀疑工具。

## G · 局限

- 单模型单轮，6 场景各 2 轮，没有第 7 个场景；
- C/B 分档是我人工判的，判据是「能否被截屏单独发出去当作他说过的话」；
- 滑窗反查只能证「这份材料里没有」，不能证「他没说过」；
- 材料是一次性塞进 prompt 的，比真实加载更「材料充足」，真实使用只会更松；
- 技能臂比裸臂短，部分原因是材料里写了「60 词上限」这条显式指令 —— **测到的是「服从指令」，不是「学会了短」**。换一个不写数字的规则，会不会仍然短，没测。

## H · 下一轮（如果还测）

1. **同场景连聊 6 轮**，看填充句重复率 —— 治口头禅；
2. 把 D1 的「60 词」改成不给数字的定性说法，看是否仍短 —— 区分「服从」与「习得」；
3. 加一个用户**连续追问同一件事**的场景（聊到第三轮他会不会破功去编）。

## I · 关联

- 规则：`references\persona\speaking-kit.md` D1–D7 + 第七节自检
- 脚本：`tools\scrub_reply.py`（本轮修过）
- 前序：`44-casual-round2.md`、`45-rule-audit-casual.md`
- 反查明细：`holdout-casual3\audit_d6.json`
