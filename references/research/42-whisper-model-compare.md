# 42 · small 与 turbo 两版庭审逐字稿的比对

> 2026-11-29。目的：判断 `faster-whisper` 的 `small` 与 `large-v3-turbo` 两版逐字稿哪个可以当引用依据。
> 结论：**不能用任何一版单独当依据，也不能用均值判优劣**——两版优劣在同一份文件内部就会翻转。
> 本文件是比对本身的可引用底稿；过程记录见 `FIDELITY.md` 更新记录 59、60。

---

## A. 两版是怎么来的

| | small 版 | turbo 版 |
|---|---|---|
| 模型 | `faster-whisper` `small` | `deepdml/faster-whisper-large-v3-turbo-ct2` |
| 模型体积 | 约 480 MB | 约 1.5 GB（经 hf-mirror 下载） |
| 输出目录 | `D:\MJ\transcript\court-whisper\` | `D:\MJ\transcript\court-whisper-turbo\` |
| 份数 | 90（其中关键 16 天 56 份） | 56（关键 16 天全量） |
| 音频源 | `D:\MJ\audio\court\`（198 段 mp3） | 同左 |
| 设备 | GPU（RTX 4060） | 同左 |
| 实时比 | 0.027–0.054 | 0.041–0.049 |
| 耗时 | 关键 16 天约 50 分钟 + 补 29 段约 50 分钟 | 56 份约 2.5 小时 |
| 是否带时间戳 | 有，秒级 | 有，秒级 |

**两版用的是同一批音频文件**，所以差异只来自模型，不来自音源。

### A1. 音频侧的已知污染（两版共同受此影响）

- `_SUSPECT-AUDIO_{day9-p1-…}`：YouTube 孟加拉语自动配音轨，**不是英文原轨**，不计入任何成果。
- 规范名的 `day9p1` 是英文原轨，正常计入。
- 下载脚本现已内置 90 秒语种检测，非英文直接跳过并加 `_SUSPECT-` 前缀。

---

## B. 全量指标（56 段）

| 指标 | small | turbo |
|---|---|---|
| 段数合计 | 1,084 | 782（−28%） |
| 总词数 | 几乎相同 | 几乎相同 |
| 每词标点密度 | 0.206 | 0.142 |
| 核心专名命中 / 段 | 5.77 | 5.54 |
| 错拼串 / 段 | 0.98 | 0.95 |
| 词序列相似度 | — | 0.850 |

**读法：**

1. **总词数几乎相同** → turbo 没有漏内容。段数少 28% 是句子合并，不是丢失。
2. **标点密度 turbo 更低（0.142 vs 0.206）** → 与直觉相反。turbo 造句更整齐，但在问答密集处会把多个短句并在一个长句里，标点反而变少。
3. **专名命中 small 略高（5.77 vs 5.54）** → 但这个均值掩盖了方向相反的两类结果，见 C 节。
4. **词序列相似度 0.850** → 两者听的是同一段话，差异在切分和个别词。

**均值不能用来决定取舍。** 下面 C 节的段内翻转才是关键。

---

## C. 段内翻转：同一份文件里两版各胜一次

全部在 **Day 7 Part 1** 这同一份 45 分钟带子里：

| 位置 | small | turbo | 判定 |
|---|---|---|---|
| @2185–2200（Katz 相关六轮问答） | 六轮压成两行、无标点、`JC penny` | **逐轮分开、带标点、`J.C. Penney`** | **turbo 完胜** |
| @183–194（灯光来源） | 分开、有标点、`The lighting was from the stairs.` 独立成句 | **全小写、无标点、把下一句问句并进答句、187.0–188.2 有漏字空档** | **small 完胜** |
| @3186–3193（画图来源） | 分开、有标点、`for Tom` 完整 | 合并、无标点、`tom` 被切到段外 | **small 完胜** |

**同一份带子里，turbo 在中间段近乎完美，在两小时后的位置和开头却崩了。** 触发条件本轮没查清，只记录现象——不像模型能力问题，更像段内局部因素（背景噪声、多人重叠、VAD 边界）。

### C1. 跨文件的三处

| 位置 | 结果 |
|---|---|
| Day 6 Part 4 `He was asleep` / `Because he was kind of snoring` | **turbo 更准**：turbo 有 `Because`，small 丢了，且 small 把「答 → 听不清 → 重答」压成一行，结构错乱 |
| Day 9 Part 3 Gavin `what I saw in my memory is only twice` | **两版等价** |
| Day 8 床头柜那句 `It was the nightstand next to the bed.` | **两版等价** |

### C2. 人名方向相反（均值掩盖了这一点）

- **`Mesereau`：turbo 更准。** `day8p2` small 1 次 / turbo 12 次；`day22p1` 0 / 3；`day25p1` 0 / 6；`day45p2` 0 / 3。
- **`Sneddon`、`Robel`、`Davellin`：small 更准。** `Robel` 在 small 有而 turbo 为 0 的段有 8 段（`day10p1`、`day22p3`、`day28p1`、`day40p1`、`day45p3`、`day58p1`、`day59p3` 等），反向只有 1 段。

**所以「换更好的模型」不成立：换模型换的是错法，不是错少。**

---

## D. 一次自己的判断错误（写下来防再犯）

我先用 `findstr nightstand` 搜两版比对 Day 8 Part 2，small 只出两行、turbo 出两行且含 `On which side? My brother's side.`，于是判「**small 漏了这一问一答**」。

**实际 small 有**，只是那一行不含 `nightstand`，没被搜出来。切回整段就看见了。

> **教训：用关键词搜索比对两版，会系统性漏掉不含关键词的行。** 这条已进 `SKILL.md:343`。

---

## E. 引用规范（已写进 `SKILL.md:343`）

1. 引一句话必须**两版都找到、取一致处**，一致才可标 **A**。
2. 不一致 → 标 **`两版不一致`**，写清各自原文与时间戳，**回看原片再定**，不许单取一版当唯一依据。
3. 不许用关键词搜索代替整段比对。
4. **turbo 不得单独使用**。唯一不可替代处是多轮短问答（small 会把六轮压成两行无标点）。
5. 两版都有但一版无标点 → 取有标点那版。

**等级口径不变**：A = 逐字稿可回指到秒且两路用词一致；A+ = 真人回听过。**A 不等于已回听**——我没有听觉，这一层永远缺。

---

## F. 已按新规范复核的七条引语

| 引语 | 等级 | 说明 |
|---|---|---|
| `What I saw in my memory is only twice…` | **A** | Day 9 Part 3 @871.7–882.4 |
| `He was asleep.` | **A** | Day 6 Part 4 |
| `Because he was kind of snoring.` | **A** | `Because` 补自 turbo |
| `The lighting was from the stairs.` | **A** | 仅 small 可用（turbo 此处崩） |
| `It was the nightstand next to the bed.` + `My brother's side.` | **A** | Day 8 |
| `Yes, it was fresh in my memory back then.` | **A** | 引用用 small 版，Q/A 分离清楚 |
| Robel 转述 futon 段 | **B+** | 转述不升，Day 11 p2 @约 3860 |

---

## G. 局限

1. **只比了 7 处，不是 56 段逐句。** 段内退化的触发条件未查清。
2. **「两版一致」只等于两个同源模型听出同样的词，不等于听对。** 同源模型有共同盲区，这个设计测不出来。
3. **small 在 90 份逐字稿里有多少段存在同类「多轮问答压行」问题，未统计。** 这是最该补的一项——它直接影响已有 A 级引语的可靠性。
4. **没有真人回听。** A 级的上限就在这。

---

## H. 文件位置

| 内容 | 路径 |
|---|---|
| small 版逐字稿 | `D:\MJ\transcript\court-whisper\`（90 份） |
| turbo 版逐字稿 | `D:\MJ\transcript\court-whisper-turbo\`（56 份） |
| 庭审音频 | `D:\MJ\audio\court\`（198 段，4.25 GB） |
| 比对脚本 | `D:\MJ\_logs\` 与临时目录 `compare_models.py`、`probe_compare.py` |
| 过程记录 | `FIDELITY.md` 更新记录 59、60 |
| 引用规范落地处 | `SKILL.md:343` |

---

## I. 下一步（按价值）

1. **统计 small 版 90 份里有多少段存在多轮问答压行**——这决定已有 A 级引语要不要整体复查。
2. 查清 turbo 段内退化的触发条件（对比崩掉段与正常段的音频特征）。
3. 换一个非同源的模型（如 Whisper 之外的引擎）做第三路，打破「同源一致 ≠ 听对」。
