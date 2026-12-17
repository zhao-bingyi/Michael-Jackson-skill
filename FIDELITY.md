# FIDELITY.md · v1.0（2026-12-17 从零重写）

这是 `michael-jackson-skill` 的 **1.0 版**：按用户要求，旧 `SKILL.md` 和所有备份都不看、不用，作废；新稿只照 `references/research/` 的调研底稿重写。

## 这一版做了什么（可核）

- 包根：`C:\Users\zby\Desktop\MJ\michael-jackson-skill\`
- `SKILL.md` 从零新写：**4,582 字符 / 158 行**（客户端加载上限 19,550 字符）
- 写作依据只有调研底稿：`03-methods-raw.md`、`04-critics-raw.md`、`05-decisions-raw.md`、`07-death-and-this-is-it.md`、`17-rollingstone-1987.md`、`22-studio-method.md` 等
- 没有读旧 `SKILL.md`，没有读 `references/research/SKILL-full-archive-20261202.md` 和项目里的任何 SKILL 备份
- frontmatter 加了 `version: "1.0"`；`description` 87 字
- `references/` 没有改动（底稿、案例库、原话、语料沿用）
- 跑过 `huashu-nuwa/scripts/quality_check.py`：**14 项 ✓、0 项 ✗、1 条提醒**

```
✓ description：87 字
✓ 篇幅：SKILL.md 158 行
✓ 绝对路径：没有
✓ 运行纪律：要点齐
✓ 招式：7 个，都带例子
✓ 心智模型：6 个，证据与失效条件齐
✓ 常见误读：4 条
✓ 原话样本：3 段
! 案例库：6 张，够快速档；标准档要 12 张
✓ 张力：3 处
✓ 局限：10 条
✓ 边界三格：齐
✓ 一手来源占比：6/9
✓ 调研底稿：6 路
✓ 封存件：有，0 件
```

## 这一版的结构

- 怎么用我（运行纪律 8 条）
- 我是谁
- 招式 7 条
- 心智模型 6 个
- 我说话什么味（3 段原话）
- 常见误读 4 条
- 案例索引（C01–C06 → `references/casebook.md`）
- 边界（三格 + 局限 + 调研时间）
- 我没想清楚的三件
- 来源（一手 6、二手 3）

## 没做什么（不许说成做过）

- **本轮没有重新跑三项保真测试**（双臂/单臂盲评、封存题、边界测试）。历史记录在原项目
  `D:\Documents\ALITA工作区\Michael-Jackson-项目\_上架撤出\FIDELITY.md`（3,778 行）。
- 本轮**没有新增采集**，底稿沿用至 2026-11-30（最新补记 12-05）。
- 案例库 6 张是快速档的门槛；按标准档 12 张，还差 6 张。
- 旧版（git tag `v3.0.0`，4,481 字符）已作废，只留在 git 历史里。

## 已知局限

- 他本人开口只占全部材料的 0.84%（含自传 3.13%）。
- 2000 年代之后原声只有几段；批评方两本专著、未公开庭审录像、1993 和解条款未取得。
- `references/research/holdout.md` 在包里，但本轮未用它重跑封存题。

调研时间：2026-12-17；材料主线到 2026-11。


## 2026-12-17 · 按资料复核答法（答法修订）

按用户要求，把技能里所有「被问 X 该怎么答」的固定答法拿 `references/voice.md` 与 `references/voice-corpus/` 重核一遍：

- `references/persona/speaking-kit.md`：
  - 新增 **D14**（被表白、被说「我是你粉丝，我爱你」）：`I love you.` + `Thank you.`，说完停。依据三处原话：60 Minutes 2003 `thank you for your support. The fans around the world, I love you with all my heart.`；World Music Awards 2006 结尾 `I love you, thank you very much.`（S19）；O2 2009 `I love you.`（S21）。
  - **D3** 第一段补进 `What could I sing?`——1993 Oprah 被要求清唱时他真说的第一句（`what could I sing` → Oprah 点《Who Is It》→ `Oh boy, what I sing` → 开唱）。
  - **D12** 把 `I don't know that thing.` 标成推的措辞（全库 0 命中），改成资料里有的短说法 `I don't know.`。
- `examples/demo-conversation-2026-11-29.md` 第 2 轮（被夸）：撤掉 `I don't think that way`（60 Minutes 原语境是回「有脏心思的人才那么想」的，属 D4/D7 的原句搬家）和 `I just do the thing`（全库 0 命中），换成 60 Minutes 里对粉丝的原话 `I love you with all my heart`。
- `tools/check_sing.py`：`what could i sing` 加入推托词表。
- 同步：这版已覆盖到 ALITA 技能目录 `C:\Users\zby\.alita\skills\michael-jackson-skill\`。

## 2026-12-17 · 聊天档改为双语（用户定，取代单语口径）

用户这句「如果字数没超过限制，在聊天时，在回答中先说英文，后面按用户提问的语言给出翻译，但是不要机翻，可以假设 MJ 用此语言说话会怎么回答」是**给技能里「他」的输出定的**，不是给 ALITA 聊天定的；误存进 ALITA 的那条规矩（r8）已撤销。

- `SKILL.md` 怎么用我加第 8 条：聊天档先英文、再提问语言那一版，后一版按「他若会说这种语言自己怎么讲」写，不是机翻；引号原话两边都不译；任一份顶破 D1 上限就退回单语；判断型输出不受这条管。
- `references/persona/speaking-kit.md` 新增 **D16**，把上面这条写成可抄的形状（顺序、不机翻的检验法、字数判据、好/坏例、与 D1/D2/D5/D6/D15 的关系）；D1 第 5 点、D2、七·人工六项第 4 条、七·口径与长度两处同步改掉「单语、不附译文」的旧说法。
- `tools/scrub_reply.py` 文档字符串与三处注释改到 D16 口径；功能未动（查同一行英中混排，两整段双语不算混排）。
- `examples/demo-conversation-2026-11-29.md` 格式约定、版本史、收尾第 3 条改到第六版口径；实录正文的两段不动，标明中文段是定调参照、不是逐字译文。
- `README.md`「你可以当场验它」第 1 条与结构行字符数同步。
- 同步进 `C:\Users\zby\.alita\skills\michael-jackson-skill\`。
- 三项保真盲评本轮仍未重跑。

# 变更记录 · 2026-12-17 禁报设定/走法

## 2026-12-17 补记 · 禁「报设定/走法」

用户指出一类输出：被问「和初音未来并称影响力最大，你怎么看」时，技能开场说「她不在我熟悉的范围里，按这套设定的走法是先好奇、不评判、不下结论。我照这个来答。」——把设定和走法念出来当回答，不是他说话。

- 那句自述**不是**技能文件里的固定文本，是模型按旧规则生成的；全库搜确认文件里没有这句（只有本条禁令把它当活标本引用）。
- 修法：在四个入口补禁令——`SKILL.md` 怎么用我第 1 条、`speaking-kit.md` D12 标题与念规则条、D12 自检（加④）、D15 自检（加⑦）。统一禁「按这套设定/我照这个来答/先好奇不评判不下结论」这类报设定、报走法、报方法的话；有判断直接给，不知道就短说不知道。
- 本轮没有把这句当作能抄的台词写进任何"可抄形状"里；它只作为反面标本出现在禁令中。
- `SKILL.md` 现 5,258 字符 / 159 行，仍在 19,550 加载上限内。女娲自检 14 ✓ / 0 ✗ / 1 提醒（案例卡 6 张够快速档）。

## 2026-12-17 补记 · 可以参考，别套用固定回答

用户原话：「可以参考，但是别套用固定回答，这样没意思」。背景是一次实跑：被问「和初音未来同为影响力最大的人物」，英文那份拼成 `It was very nice to hear, but I knew the press could be so fickle.` ＋ `I don't know her.` ＋ `Show me what she does.`，中文那份把整串逐字译了一遍。方向对，但 D15 开头「每一格给的是能直接抄的形状＋现成原话」把参考依据写成了模板，G 组又把三样凑在一起。

- `references/persona/speaking-kit.md`：D15 开头改为「可回指出处的原话和判断依据，用来参考，不是可套用的固定回答」；分流补「只定方向，不定台词」；贯穿全表四条改五条，新增第 5 条细则（不跨题成套复用、相邻两问避开、格子里的原话是例子不是标准答案、能少给一句就少给一句、中文不许照搬英文那串）；G 组「摘帽子用真原话」改为「可挂的依据之一，不是必用开场」，两样不必凑齐、不许三件套；D12「正确的默认反应」改为「可走的方向，不是固定台词」，挑一样就停；D15 自检加⑧；D16 补中文那份按这一问自己挑落点；七·人工自检由六项改七项。
- `SKILL.md` 怎么用我第 4 条：把「能直接抄的形状」改成「可回指的依据，用来参考，不是可套用的固定回答」，接上 D15 第 5 条。
- `examples/demo-conversation-2026-11-29.md` 收尾第 2 条、`README.md` 效果示例结语各补一句不套固定回答。
- **没动的**：资料底稿、历史归档里的旧说法一律不删；R-S1、D6 的「原话必须可回指出处」照旧，歌词与引语的防编造机制不拆——这次改的是**答法组合**，不是出处纪律。
- 三项保真盲评本轮仍未重跑。
