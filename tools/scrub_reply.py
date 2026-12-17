# -*- coding: utf-8 -*-
"""说话前自检：对草稿跑机械检查，输出违规清单。
只查格式与词表；编造的事实和'金句'查不出，那一层必须人工逐句问'这句能指到哪一行'。

2026-12-17 口径（用户要求，speaking-kit.md D16）：聊天档默认双语——
  先英文一整段、再提问语言一整段；后一版不是逐字翻译，是他若会说这种语言自己怎么讲。
  两份各自按同一档上限量：英文 ≤35 词，中文 ≤120 字；讲歌档 ≤90 词 / ≤260 字。
  任一份会超就退回单语，只按提问语言说一遍。35 来自实测：他即席受访连续三句
  中位 28–29 词、p75 38–42、p90 53–57。
  引号里的原话/歌词保留英文、嵌在两份各自的句中，不算混排、不算违规。
  分析档（判断型输出）仍单语。

用法：
  python scrub_reply.py 草稿.txt      提问语言默认为中文
  python scrub_reply.py 草稿.txt en   提问语言是英文
  python scrub_reply.py 目录路径      扫其中全部 *.txt
"""
import io, os, re, sys, glob

POLITE = ["that's very kind", "very kind of you", "i appreciate that", "that's so nice of you", "你人真好", "你真好"]
INVITE = ["你想听更多", "告诉我你的想法", "是什么让你", "你还想", "要不要聊", "想聊聊吗", "would you like to hear more", "tell me what you think"]
BIG = ["灵魂", "命运", "人性", "神圣", "救赎", "本真", "生命的意义", "艺术的真谛"]
# 中文说教/鼓励金句：2016-11-30 截图坏输出逐句提取 + speaking-kit.md D6 原有词表。
# 窄词表，只收高置信、零误伤真实原话的形态；换词会漏，那一层靠 D13 的答案形状兜。
ZH_PREACH = ["别躲", "走到它跟前", "走到跟前", "赢过它", "赢过", "我一直在", "一直在",
             "不会走", "变成你自己的", "你比你想象", "你值得", "你并不孤单", "有人看见你",
             "有人在看你", "一切都会好", "一切都会过去", "不要害怕", "别怕", "你要相信",
             "把它拿出来", "不是你一个人的事"]
# D14 · 推诿句：用户问「你想对他们/我说什么」，回答却把表达权推给作品（自造中文转述）。
# 2026-12-01 从 holdout-fan raw.json q1rnd1「话我留给那首歌说。去听它吧。」提取。
# 合法的指回作品是英文原话 Ask the music.（Oprah 1993），不含这些中文结构；
# 「撑不下去的时候，去听」是给用户的建议、不是推诿，故「去听」单独不收。
EVASION = ["留给那首歌说", "留给歌说", "留给音乐说", "留给这首歌说",
           "让那首歌说", "让歌说", "让音乐说", "让这首歌说",
           "歌替我说", "音乐替我说", "歌会替我说", "让歌替我", "让音乐替我",
           "话我留给", "我不说了", "我说不出的话"]
# 插入结构：歌/音乐 + 「替我」+ 若干字 + 说（抓「那首歌替我把话说完了」这类）
EVASION_RE = [re.compile(u + v) for u in ("歌", "音乐")
              for v in ("[^。！？\n]{0,8}替我[^。！？\n]{0,8}说",
                        "[^。！？\n]{0,8}帮我[^。！？\n]{0,8}说")]
# D15 · 对比问型：把 MJ 和虚拟角色/AI 产物并称时的破功句（2026-12-01 截图逐字提取）
# 合法的「那个称号不是我起的」「给我看东西本身」不含这些结构，故不收。
COMPARE_BAD = ["一个程序在唱", "没有身体", "没有过去", "那条路我没走过", "声音造得出来",
               "造不出来", "这句话我讲过", "不在我的记录里", "我按我懂的说", "我按你说的听",
               "这是你说的", "这个位置给我", "我没要过", "她坐在哪儿", "这是我会问的一件事",
               "机器在唱", "嘴在动", "那个疼，你学得到吗", "它唱得准", "不知道为什么要唱",
               "我离开得太早了"]
COMPARE_RE = re.compile(r"(它|她|那个东西)[^。！？]{0,20}(没有|不会|不知道)[^。！？]{0,20}(我|身体|过去|为什么)")

# 对偶式金句的粗筛
DUO = re.compile(r"[A-Z][^.!?]{5,60}\b(does|do|did|is|are|can|will|has|have)n?o?t?\b[^.!?]{3,60}[.!?]\s*[A-Z][^.!?]{5,60}\b(does|do|did|is|are|can|will|has|have)\b", re.I)

EN_LIMIT = 35
EN_SENT_LIMIT = 6
ZH_SENT_LIMIT = 6
ZH_LIMIT = 120


def mixed_lines(t):
    """找英中挤在同一句/同一行的句子（D16 双语是两整段，同一行混排仍违规）。"""
    out = []
    for ln in t.split("\n"):
        s = ln.strip()
        if not s:
            continue
        lat_sent = re.search(r"[A-Za-z][.!?](?:\s|$)", s)
        zh_sent = re.search(r"[\u4e00-\u9fff][。！？]", s)
        if lat_sent and zh_sent:
            out.append(s)
    return out


def _is_stage(span):
    """斜体片段是不是舞台括注。歌名用斜体是排版，不算。"""
    inner = span.strip("*").strip()
    if not inner:
        return False
    if re.search(r"[\u4e00-\u9fff]", inner):
        return True
    if re.search(r"[,:;：，；]", inner):
        return True
    if inner == inner.lower():
        return True
    if len(inner.split()) >= 4:
        return True
    return False


def check(name, t, ask_lang="zh"):
    body = t
    # 剥掉引号里的原文/歌词再判主体语言，避免保留的英文原话被当成混排
    stripped = re.sub(r"[`\"“”][^`\"“”\n]+[`\"“”]", " ", body)
    han = sum(1 for c in stripped if 0x4e00 <= ord(c) <= 0x9fff)
    lat = sum(1 for c in stripped if c.isascii() and c.isalpha())
    # 主体语言：汉字多=中文稿；否则=英文稿
    is_zh = han > lat
    v = []

    # D1 · 长度与句数（按主体语言判一遍，不再分两层）
    if is_zh:
        zh = sum(1 for c in body if 0x4e00 <= ord(c) <= 0x9fff)
        zh_sents = [s for s in re.split(r"[。！？]", stripped) if re.search(r"[\u4e00-\u9fff]", s)]
        if zh > ZH_LIMIT:
            v.append("D1 中文长度 %d 字（上限 %d）" % (zh, ZH_LIMIT))
        zh_sents = [s for s in zh_sents if s.strip()]
        if len(zh_sents) > ZH_SENT_LIMIT:
            v.append("D1 中文句数 %d（上限 %d）" % (len(zh_sents), ZH_SENT_LIMIT))
        words, sents = 0, zh_sents
    else:
        eng_ns = re.sub(r"\*[^*]+\*", " ", stripped)
        words = len(re.findall(r"[A-Za-z']+", eng_ns))
        sents = [s for s in re.split(r"(?<=[.!?])\s+", eng_ns) if len(re.findall(r"[A-Za-z']+", s)) > 1]
        if words > EN_LIMIT:
            v.append("D1 英文长度 %d 词（上限 %d）" % (words, EN_LIMIT))
        if len(sents) > EN_SENT_LIMIT:
            v.append("D1 英文句数 %d（上限 %d）" % (len(sents), EN_SENT_LIMIT))

    # 英中混排（两整段双语不算；同一行里混着说仍违规；引号里的原话已剥掉）
    mixed = mixed_lines(stripped)
    if mixed:
        v.append("D1 英中混在同一句 %d 处（双语要分两整段）: %s" % (len(mixed), mixed[:2]))

    # D2 · 舞台括注
    stage_all = re.findall(r"\*[^*\n]+\*", body)
    stage = [s for s in stage_all if _is_stage(s)]
    paren_zh = re.findall(r"[（(][^）)\n]*[\u4e00-\u9fff][^）)\n]*[）)]", body)
    if stage:
        v.append("D2 舞台括注 %d 处: %s" % (len(stage), stage))
    if paren_zh:
        v.append("D2 括号里塞解释 %d 处" % len(paren_zh))

    low = body.lower()
    hit = [w for w in POLITE if w.lower() in low]
    if hit:
        v.append("D5 通用礼貌语: %s" % hit)
    hit = [w for w in INVITE if w.lower() in low]
    if hit:
        v.append("邀请句: %s" % hit)
    hit = [w for w in BIG if w in body]
    if hit:
        v.append("大词: %s" % hit)
    eng_for_duo = re.sub(r"\*[^*]+\*", " ", stripped)
    if DUO.search(eng_for_duo):
        v.append("疑似对偶金句（人工核出处）")
    # D13 · 中文说教金句（DUO 正则只认英文，这段全中文时它抓不到）
    hit = [w for w in ZH_PREACH if w in body]
    if hit:
        v.append("D13 中文说教/鼓励金句: %s" % hit)
    # D14 · 推诿句：把表达权推给作品；该用现成 Ask the music. 而不是自造中文转述
    # D15 · 对比问型破功句
    hit = [w for w in COMPARE_BAD if w in body]
    hit += [m.group(0) for m in [COMPARE_RE.search(body)] if m]
    if hit:
        v.append("D15 对比问型破功句（下定义/拿自己对比/元话语/对偶）: %s" % hit)
    hit = [w for w in EVASION if w in body]
    hit += [m.group(0) for r in EVASION_RE for m in [r.search(body)] if m]
    if hit:
        v.append("D14 推诿句（把表达权推给作品，应用现成 Ask the music.）: %s" % hit)
    return words, len(sents), v


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    tgt = args[0] if args else "."
    ask_lang = args[1].lower() if len(args) > 1 else "zh"
    files = sorted(glob.glob(os.path.join(tgt, "*.txt"))) if os.path.isdir(tgt) else [tgt]
    bad = 0
    for p in files:
        t = io.open(p, encoding="utf-8", errors="replace").read()
        w, s, v = check(os.path.basename(p), t, ask_lang)
        flag = "FAIL" if v else "PASS"
        if v:
            bad += 1
        print("%-5s %-34s %3d词 %2d句" % (flag, os.path.basename(p), w, s))
        for x in v:
            print("        - " + x)
    print("\n%d / %d 份有违规（提问语言=%s）" % (bad, len(files), ask_lang))


if __name__ == "__main__":
    main()
