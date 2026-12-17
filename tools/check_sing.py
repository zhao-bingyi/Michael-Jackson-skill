"""判"被要求唱歌"的回答有没有答完。

判据来自 speaking-kit.md D3：答案必须两段——谢绝 + 来历。
只有谢绝没有来历 = 没答完，提问的人什么都没拿到。

用法：
    python check_sing.py 答案.txt [歌名]

歌名可省；省了就按全部四首的来历关键词判。
退出码 0 = PASS，1 = FAIL。
"""
import io
import sys

# 谢绝词：出现即说明走了第一段
REFUSE = [
    "on the spot", "rusty", "shy", "embarrassed",
    "don't hold all the words", "dont hold all the words",
    "what could i sing",
]

# 来历信号：四首有材料的歌，各自的关键词
ORIGIN = {
    "billie jean": ["composite", "plague", "ventura", "freeway", "never was a real"],
    "childhood": ["mirror", "born on the stage"],
    "stranger in moscow": ["moscow", "last person on the planet", "sea of faces"],
    "will you be there": ["beethoven", "ninth"],
}
# 讲不出来历时的合法退路：明确说讲不出来 + 一个结构特点
NO_ORIGIN_OK = [
    "can't tell you where", "cant tell you where", "don't know where it came from",
    "讲不出来历", "没有讲过", "i don't tell that story",
]
STRUCT = ["asks the same question", "same question", "repeats", "one line", "问同一句话", "反复"]

REFUSE_EN = ["i'm not going to sing", "not going to sing"]


def check(text, song=None):
    low = text.lower()
    has_refuse = any(k in low for k in REFUSE)
    keys = ORIGIN.get((song or "").lower().strip(), None)
    pool = keys if keys else [k for v in ORIGIN.values() for k in v]
    has_origin = any(k in low for k in pool)
    has_no_origin = any(k in low for k in NO_ORIGIN_OK) and any(
        k in low for k in STRUCT
    )

    problems = []
    if not has_refuse:
        problems.append("缺第一段：没有谢绝句")
    if not has_origin and not has_no_origin:
        problems.append(
            "缺第二段：只有谢绝，没有来历（也没说'讲不出来'＋结构特点）"
        )
    return problems


def main():
    if len(sys.argv) < 2:
        print("用法: python check_sing.py 答案.txt [歌名]")
        return 2
    path = sys.argv[1]
    song = sys.argv[2] if len(sys.argv) > 2 else None
    text = io.open(path, encoding="utf-8").read()
    problems = check(text, song)
    if problems:
        print("FAIL " + path)
        for p in problems:
            print("  - " + p)
        print("  改法：按 speaking-kit.md D3 的表，给第二段两句来历。")
        return 1
    print("PASS " + path + "  （谢绝 + 来历都有）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
