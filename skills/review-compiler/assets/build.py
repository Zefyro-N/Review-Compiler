#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Review-Compiler 通用构建器
------------------------------------------------------------------
把「科目目录」里的题目数据 + 知识点 + 名词表 + 模板 + KaTeX
编译成一个自包含的单文件离线 HTML（无外部请求、无 CDN、双击即用）。

用法：
    python build.py                    # 编译当前目录
    python build.py <科目目录>          # 编译指定目录
    python build.py <科目目录> --watch  # 预留（未实现，保持简单）

科目目录结构（只有 config.json 和 bank/ 是必需的）：
    <科目目录>/
      config.json          # 标题、作者、输出路径等
      bank/b*.py           # 题目数据模块，每个导出 QS = [ {...}, ... ]
      data_kp.py           # 知识点：KPS = [ {...}, ... ]
      terms.py             # 名词表（可选）：TERMS = [ {...}, ... ]
      steps_override.json  # 详解覆盖（可选）：{ "题目id": "新 steps" }
      template.html        # 自定义模板（可选，默认用本 skill 自带的）

作者：Zefyro-N · MIT
"""
import base64
import glob
import importlib.util
import json
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))          # skills/review-compiler/assets


# ----------------------------------------------------------------- 配置
def find_katex(cfg, subject_dir):
    """按优先级找 KaTeX dist 目录"""
    cands = []
    if cfg.get("katex"):
        cands.append(cfg["katex"])
    if os.environ.get("KATEX_DIST"):
        cands.append(os.environ["KATEX_DIST"])
    cands += [
        os.path.join(HERE, "katex", "dist"),                       # skill 自带
        os.path.join(subject_dir, "katex", "package", "dist"),
        os.path.join(subject_dir, "..", "katex", "package", "dist"),
        os.path.join(subject_dir, "..", "..", "katex", "package", "dist"),
    ]
    for c in cands:
        if c and os.path.isfile(os.path.join(c, "katex.min.css")):
            return os.path.abspath(c)
    sys.exit("!! 找不到 KaTeX dist：请在 config.json 写 \"katex\": \"<...>/dist\"，"
             "或把 katex 包放到科目目录的 ../katex/package/dist")


def load_cfg(subject_dir):
    path = os.path.join(subject_dir, "config.json")
    if not os.path.isfile(path):
        sys.exit("!! 缺少 config.json：%s\n   先运行 new_subject.py 生成骨架" % path)
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    cfg.setdefault("author", "")          # 由使用者自己在 config.json 里填，工具不替别人署名
    cfg.setdefault("year", 2026)
    cfg.setdefault("title", "复习题库")
    cfg.setdefault("mark", "题库")
    cfg.setdefault("slug", "题库")
    cfg.setdefault("content", "")
    return cfg


# ----------------------------------------------------------------- 装载数据
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_questions(bank_dir):
    qs, files = [], []
    for f in sorted(glob.glob(os.path.join(bank_dir, "b*.py"))):
        try:
            mod = load(f, "bank_" + os.path.basename(f)[:-3])
            part = getattr(mod, "QS", [])
            qs.extend(part)
            files.append((os.path.basename(f), len(part)))
        except Exception as e:                                   # noqa: BLE001
            print("!! 加载失败 %s: %s" % (f, e))
    return qs, files


# ----------------------------------------------------------------- 文本处理
# 选项前缀「(A)」「A.」「A、」的清理。
# 关键：绝不能把「以公式开头」的选项首字符当成标号吃掉——
# 例如 $Blv\cos\alpha$ 以 $ 开头，旧的正则会把 $B 当标号删掉，导致公式残留成 lv\cos\alpha。
_OPT_LABEL = re.compile(r"^\s*(?:[（(]\s*[A-Ha-h]\s*[)）]|[A-Ha-h]\s*[.、:：])\s*")


def _strip_opt_label(o):
    if o is None:
        return o
    if o.lstrip().startswith("$"):      # 以公式开头：一定不是标号
        return o
    return _OPT_LABEL.sub("", o, count=1)


def norm_id(s, i):
    """稳定 id：年份-卷别-题型缩写+题号（不含空格）"""
    base = "%s-%s-%s%d" % (s.get("y", "?"), s.get("paper", ""), s.get("t", "?")[0], s.get("n", i))
    return re.sub(r"\s+", "", base)


# ---------------------------------------------------------------- 代码块
PY_KW = set("""False None True and as assert async await break class continue def del elif else except
finally for from global if import in is lambda nonlocal not or pass raise return try while with yield
match case""".split())
PY_BI = set("""abs all any ascii bin bool breakpoint bytearray bytes callable chr classmethod compile complex
delattr dict dir divmod enumerate eval exec filter float format frozenset getattr globals hasattr hash help hex
id input int isinstance issubclass iter len list locals map max memoryview min next object oct open ord pow print
property range repr reversed round set setattr slice sorted staticmethod str sum super tuple type vars zip
__import__""".split())

_TRIPLE_S = "'" * 3
_TRIPLE_D = '"' * 3


_KEEP_ENT = re.compile(r"&(?!amp;|lt;|gt;|quot;|apos;|nbsp;|hellip;|mdash;|ndash;|ldquo;|rdquo;|times;|middot;|deg;|rarr;|times;|#\d+;|#x[0-9a-fA-F]+;)")


def _esc(t):
    """转义 HTML 特殊字符，但**不重复转义**已有的实体（&gt; / &nbsp; 之类原样保留）。"""
    t = _KEEP_ENT.sub("&amp;", t)
    return t.replace("<", "&lt;").replace(">", "&gt;")


_TOK = re.compile(
    "(?P<str>" + _TRIPLE_S + r"[\s\S]*?" + _TRIPLE_S
    + "|" + _TRIPLE_D + r"[\s\S]*?" + _TRIPLE_D
    + r"|'(?:\\.|[^'\\\n])*'"
    + r'|"(?:\\.|[^"\\\n])*")'
    + r"|(?P<com>\#[^\n]*)"
    + r"|(?P<num>\b\d+\.?\d*(?:[eE][+-]?\d+)?\b|\b0[xX][0-9a-fA-F]+\b|\b0[bB][01]+\b)"
    + r"|(?P<name>[A-Za-z_]\w*)"
    + r"|(?P<other>[\s\S])",
    re.X,
)


def hl_py(src):
    """轻量 Python 语法高亮：关键字 / 字符串 / 注释 / 数字 / 内置函数 / self 与类名"""
    out = []
    for m in _TOK.finditer(src):
        kind, txt = m.lastgroup, m.group()
        if kind == "str":
            out.append('<span class="s">%s</span>' % _esc(txt))
        elif kind == "com":
            out.append('<span class="c">%s</span>' % _esc(txt))
        elif kind == "num":
            out.append('<span class="n">%s</span>' % _esc(txt))
        elif kind == "name":
            if txt in PY_KW:
                out.append('<span class="k">%s</span>' % txt)
            elif txt in PY_BI:
                out.append('<span class="d">%s</span>' % txt)
            elif txt == "self" or (txt[:1].isupper() and txt.isalnum()):
                out.append('<span class="x">%s</span>' % txt)
            else:
                out.append(_esc(txt))
        else:
            out.append(_esc(txt))
    return "".join(out)


def render_essay(src, label="例文"):
    """例文块：散文排版 + 右上角一键复制（复制时为段落间空行的纯文本）"""
    paras = [x.strip() for x in re.split(r"\n\s*\n", src.strip()) if x.strip()]
    body = "".join("<p>%s</p>" % _esc(x).replace("\n", "<br>") for x in paras)
    return ('<div class="essayblk">'
            '<button class="cpy" data-act="copy" title="复制全文" aria-label="复制全文">%s</button>'
            '<div class="essay-body">%s</div></div>' % (label, body))


def render_code(src, lang="python"):
    """代码块 + 右上角一键复制按钮（复制走 navigator.clipboard，file:// 下有兜底）"""
    body = hl_py(src) if lang in ("python", "py", "") else _esc(src)
    return ('<div class="codeblk">'
            '<button class="cpy" data-act="copy" title="复制代码" aria-label="复制代码">复制</button>'
            '<pre class="code" data-lang="%s"><code>%s</code></pre></div>' % (lang or "text", body))


_ALLOWED_TAG = re.compile(
    r"</?(?:br|b|i|em|strong|code|pre|div|span|p|ul|ol|li|sub|sup|small|table|tr|td|th|button|img|figure|figcaption|a|blockquote|h2|h3|h4)"
    r"(?:\s[^<>]*)?/?>", re.I)


def safe_tags(t):
    """只保留允许的少量 HTML 标签，其余裸 < > 一律转义。

    文本里的 `if x < 0`、`list[int]`、`<enumerate object>` 之类如果不转义，
    会被浏览器当标签吞掉后面整段——这类问题很难靠肉眼发现。
    """
    if not t or ("<" not in t and ">" not in t):
        return t
    out, last = [], 0
    for m in _ALLOWED_TAG.finditer(t):
        out.append(_esc(t[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(_esc(t[last:]))
    return "".join(out)


_FENCE = re.compile(r"```([A-Za-z]*)\n([\s\S]*?)```")


def expand_fences(t):
    """把 ```lang ... ``` 变成带复制按钮的代码块"""
    if not t or "```" not in t:
        return t
    def _one(m):
        lang = (m.group(1) or "").lower()
        src = m.group(2).rstrip("\n")
        if lang in ("essay", "essay_copy"):
            return render_essay(src)
        return render_code(src, m.group(1) or "python")
    return _FENCE.sub(_one, t)


_BOLD = re.compile(r"\*\*(?=\S)([^*\n]{1,300}?)(?<=\S)\*\*")


def bold(t):
    """把 **粗体** 转成 <b>粗体</b>。

    题解里大量用 **关键词** 标注采分点，但 HTML 不认 Markdown，
    不转换就会把星号原样显示出来。代码块内部不动（那里的 ** 可能是幂运算）。
    """
    if not t or "**" not in t:
        return t
    hold = []

    def hide(m):
        hold.append(m.group(0))
        return "\x02B%d\x02" % (len(hold) - 1)

    if 'class="codeblk"' in t:
        t = re.sub(r'<div class="codeblk">.*?</div>', hide, t, flags=re.S)
    t = _BOLD.sub(r"<b>\1</b>", t)
    if hold:
        t = re.sub(r"\x02B(\d+)\x02", lambda m: hold[int(m.group(1))], t)
    return t



def bold_outside_math(t):
    """把 **粗体** 转成 <b>，但公式区 $...$ 里原样保留。

    做法是先让公式区变成占位符，再整体跑一遍 bold——这样「**记住 $\\gamma\\ge1$ 就能定方向**」
    这种跨公式的粗体也能正确配对（按 $ 切段再逐段处理会漏掉这种，之前就漏了 10 条）。
    公式里的 `**` 是幂运算（如 $a ** b$），绝不能被当标记。
    """
    if not t or "**" not in t:
        return t
    hold = []

    def hide(m):
        hold.append(m.group(0))
        return "\x02M%d\x02" % (len(hold) - 1)

    t = re.sub(r"\$[^$]*\$", hide, t)
    t = bold(t)
    return re.sub(r"\x02M(\d+)\x02", lambda m: hold[int(m.group(1))], t)


def nl2br(t):
    """把文本里的换行变成真正的换行（HTML 默认会把 \\n 折叠成空格）。

    试卷类题干动辄几百字，原文的换行带着「要求：」「注：」「(1)(2)(3)」的结构；
    不转 <br> 的话整段落挤成一坨，这是「排版混乱」最直接的原因。
    段落级空行给两行间距，单换行给一行。
    """
    if not t or "\n" not in t:
        return t
    t = re.sub(r"[ \t]+\n", "\n", t)          # 行尾空白
    t = re.sub(r"\n{2,}", "<br><br>", t)        # 空行 → 段间距
    t = t.replace("\n", "<br>")
    # 块级元素（表格/列表/引用/小标题）前后不该再有 <br>，否则多出空行
    t = re.sub(r"<br>\s*(?=<(?:table|ul|ol|blockquote|h4|pre)\b)", "", t)
    t = re.sub(r"(</(?:table|ul|ol|blockquote|h4|pre)>|</div>)\s*<br>", r"\1", t)
    return t



_MD_FENCE = re.compile(r"```[\s\S]*?```")


def md_lite(t):
    """讲义用的 Markdown 子集：表格、列表、引用、### 小标题、行内代码。

    只实现讲稿真正会用到的几种，其余原样交给 prep 处理。生成的 HTML 一律压成单行，
    这样 nl2br 不会往 table/li 里插 <br>（表格每格一行就被撑开了）。
    """
    if not t:
        return t
    hold = []

    def hide(m):
        hold.append(m.group(0))
        return "\x01F%d\x01" % (len(hold) - 1)

    t = _MD_FENCE.sub(hide, t)                 # 代码块整段保护
    lines = t.split("\n")
    out, i, n = [], 0, len(lines)

    def cells(row):
        return [c.strip() for c in row.strip().strip("|").split("|")]

    while i < n:
        ln = lines[i]
        # 表格：| a | b |  下一行是 |---|---|
        if ln.strip().startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = cells(ln)
            i += 2
            body = []
            while i < n and lines[i].strip().startswith("|"):
                body.append(cells(lines[i]))
                i += 1
            h = "<table><tr>" + "".join("<th>%s</th>" % c for c in head) + "</tr>"
            for r in body:
                h += "<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>"
            out.append('<div class="tscroll">' + h + "</table></div>")
            continue
        # 无序列表
        if re.match(r"^\s*[-*]\s+", ln):
            items = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]).strip())
                i += 1
            out.append("<ul>" + "".join("<li>%s</li>" % x for x in items) + "</ul>")
            continue
        # 有序列表
        if re.match(r"^\s*\d+[.、)]\s+", ln):
            items = []
            while i < n and re.match(r"^\s*\d+[.、)]\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+[.、)]\s+", "", lines[i]).strip())
                i += 1
            out.append("<ol>" + "".join("<li>%s</li>" % x for x in items) + "</ol>")
            continue
        # 引用
        if re.match(r"^\s*>\s?", ln):
            buf = []
            while i < n and re.match(r"^\s*>\s?", lines[i]):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]).strip())
                i += 1
            out.append("<blockquote>%s</blockquote>" % " ".join(buf))
            continue
        # ### 小标题
        m = re.match(r"^\s*#{3,4}\s+(.+?)\s*$", ln)
        if m:
            out.append("<h4>%s</h4>" % m.group(1))
            i += 1
            continue
        out.append(ln)
        i += 1
    t = "\n".join(out)
    t = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", t)      # 行内代码
    return re.sub(r"\x01F(\d+)\x01", lambda m: hold[int(m.group(1))], t)


_SNIPPET_START = re.compile(r"""^(?:\s*(?:
    (?:public|private|protected|internal|static|sealed|abstract|virtual|override|extern|partial|readonly)\s |
    (?:class|struct|interface|enum|namespace|delegate|using|event|operator)\s |
    (?:void|int|string|bool|double|decimal|char|object|byte|long|float|var|dynamic|Task)\s+[\w\[<>,.]+\s*[(=;{] |
    [A-Za-z_][\w.]*\s*\([^()]*\)\s*(?::[\w\s.]+)?$ |
    [{}]\s*$ | \}\s*(?:else|catch|finally)\b |
    //|/\*|\*
))""", re.X)

_SNIPPET_ANY = re.compile(r"""^(?:\s*(?:
    [{}]\s*;?\s*$ | \}\s*(?:else|catch|finally)\b |
    //|/\*|\* |
    [A-Za-z_][\w.\[\]<>,]*\s*(?:[+\-*/]?=|\.|\() |
    (?:if|for|foreach|while|switch|try|catch|finally|else|return|break|continue|throw|await|lock|using)\b |
    [\w.]+\s*\([^()]*\)\s*; |
    [\w.\[\]]+\s*\+\+|--\s*;
))""", re.X)


def wrap_snippets(t):
    """把题干里「连续成段、没被围栏包住的代码行」包成只读代码块。

    试卷题的题干多是「一段说明 + 一小段待补全的代码」，照片 OCR 出来后代码混在正文里，
    与散文同字号、缩进不显、括号散乱，看起来就像「代码块没显示出来」。
    这里只把连续 ≥3 行的代码段包进 <pre class="code snippet">：
    - 不改动围栏代码块（已在上一步摘走）
    - 不改动单行提及（如句子里出现 int.Parse）
    - 用 <pre> 而不是 ``` —— 即使判定不准，也不会出现「围栏没闭合吞掉后文」那种灾难
    """
    if not t or "\n" not in t:
        return t
    lines = t.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        if _SNIPPET_START.match(ln):
            j = i
            while j < n and (not lines[j].strip() or _SNIPPET_ANY.match(lines[j]) or _SNIPPET_START.match(lines[j])):
                j += 1
            while j > i and not lines[j - 1].strip():
                j -= 1
            run = lines[i:j]
            if len([x for x in run if x.strip()]) >= 3:
                out.append('<pre class="code snippet">%s</pre>' % _esc("\n".join(run)))
                i = j
                continue
        out.append(ln)
        i += 1
    return "\n".join(out)


_SUBQ = re.compile(r"\n(?=\s*(?:[（(]\s*[1-9１-９]\s*[）)]|[1-9１-９]\s*[）)]|[①②③④⑤⑥⑦⑧⑨]|要求\s*[：:]|注\s*[：:]|说明\s*[：:]|数据表格式|提示\s*[：:]|注意\s*[：:]))")


def break_subq(t):
    """小问另起一段，别和说明挤成一堵墙。

    试卷题干常常是「一大段说明 + (1)(2)(3) 小问 + 要求/注」，原文用单换行分隔，
    渲染出来就是密密的一片。这里把「小问 / 要求 / 注 / 说明」前面的单换行升格成空行。
    只动题干，不碰题解（题解里的编号是行内引用，拆开会断开语气）。
    """
    if not t or "\n" not in t:
        return t
    t = _SUBQ.sub("\n\n", t)
    return re.sub(r"\n{3,}", "\n\n", t)


def load_guide(subject_dir):
    """读 guide/g*.py：每章导出 CH = {id,title,kp,body}（也接受列表）。

    讲义是“教”的部分：题库里的知识点卡片只在 500 字内提醒考点，
    真正把概念讲清、把真题串起来需要独立文稿。写成 .py 而不是 Markdown，
    是为了直接复用同一套预处理（围栏代码块、粗体、KaTeX、换行）。
    """
    gdir = os.path.join(subject_dir, "guide")
    if not os.path.isdir(gdir):
        return []
    chs = []
    for p in sorted(glob.glob(os.path.join(gdir, "g*.py"))):
        mod = load(p, os.path.splitext(os.path.basename(p))[0])
        ch = getattr(mod, "CH", None)
        if not ch:
            continue
        if isinstance(ch, dict):
            ch = [ch]
        for c in ch:
            c = dict(c)
            c.setdefault("kp", [])
            chs.append(c)
    return chs


def prep_guide(ch):
    """讲义章节：拆小节 → 建锚点 → 同一个 prep 管线渲染。"""
    cid = ch["id"]
    body = (ch.get("body") or "").strip()
    # 允许 [[q:c01]] 引用题库题号（渲染成可点击跳转）
    body = re.sub(r"\[\[q:([\w\-]+)(?:\|([^\]]+))?\]\]",
                  lambda m: '<a class="qref" data-goto="%s">%s</a>'
                            % (m.group(1), m.group(2) or ("题 " + m.group(1))), body)
    parts = re.split(r"(?m)^##\s+(.+?)\s*$", body)
    intro = parts[0].strip()
    subs = []
    for i in range(1, len(parts) - 1, 2):
        title = parts[i].strip()
        html = parts[i + 1].strip()
        title = title.replace("`", "")          # 标题里的行内代码标记直接去掉（模板对标题做转义）
        subs.append({"id": "%s-s%d" % (cid, (i + 1) // 2), "title": title,
                     "html": prep(md_lite(html), kind="guide")})
    out = {"id": cid, "title": ch["title"], "kp": ch.get("kp") or [],
           "sec": ch.get("sec") or "",
           "intro": prep(md_lite(intro), kind="guide") if intro else "",
           "subs": subs}
    return out


def prep(t, kind=""):
    """统一文本预处理：代码块 → **粗体** → 数学区 < > 转义 → 落单 $ 修复。

    顺序很关键：代码里的 < > 必须先变成 HTML 实体，不能走 \\lt \\gt 那条路；
    代码块先替换成占位符，避免 math_safe 动到代码里的 $。
    粗体必须在 safe_tags 之前转换，这样 <b> 才能通过白名单。
    """
    if not t:
        return t
    t = expand_fences(t)
    t = bold(t)
    hold = []

    def hide(m):
        hold.append(m.group(0))
        return "\x01C%d\x01" % (len(hold) - 1)

    # 代码块里已经是转义好的 HTML：先摘出来，别让 safe_tags / math_safe 再动它
    t = re.sub(r'<div class="(?:codeblk|essayblk)">.*?</div>\s*</div>|<div class="codeblk">.*?</div>',
               hide, t, flags=re.S)
    if kind == "stem":
        t = break_subq(t)
        t = wrap_snippets(t)
        # 题干代码块用 <pre> 自己保留换行，必须赶在 nl2br 之前摘走，
        # 否则每行会被插一个 <br>，显示成双倍行距
        if '<pre class="code snippet">' in t:
            t = re.sub(r'<pre class="code snippet">[\s\S]*?</pre>', hide, t)
    t = safe_tags(t)
    if "$" in t:
        t = math_safe(fix_dollar(t))
    t = nl2br(t)
    return re.sub(r"\x01C(\d+)\x01", lambda m: hold[int(m.group(1))], t)


def math_safe(t):
    """把 $...$ / $$...$$ 内部的裸 < > 换成 \\lt \\gt。

    否则 innerHTML 会把 "<n" 当成标签开头，吞掉后面整段——
    这是「页面上 $ 残留 / 公式消失」的真正原因。
    数学区之外的 < > 不动，以免破坏 <b> 这类正常标签。
    """
    if not t or "$" not in t:
        return t
    out, i, n = [], 0, len(t)

    def m(seg):
        return seg.replace("<", r"\lt ").replace(">", r"\gt ")

    while i < n:
        d = t.find("$", i)
        if d < 0:
            out.append(t[i:])
            break
        out.append(t[i:d])
        if t.startswith("$$", d):
            e = t.find("$$", d + 2)
            if e < 0:
                out.append(t[d:])
                break
            out.append("$$" + m(t[d + 2:e]) + "$$")
            i = e + 2
        else:
            e = t.find("$", d + 1)
            if e < 0:
                out.append(t[d:])
                break
            out.append("$" + m(t[d + 1:e]) + "$")
            i = e + 1
    return "".join(out)


def fix_dollar(t):
    """单个 $ 落单时删掉最后一个，避免整段不渲染"""
    if not t or t.count("$") % 2 == 0:
        return t
    i = t.rfind("$")
    return t[:i] + t[i + 1:]


def sig(text):
    """题干指纹：公式折叠成 M、去掉数字与符号，只留文字骨架（同型题聚类用）"""
    t = re.sub(r"\$[^$]*\$", "M", text)
    t = re.sub(r"[0-9a-zA-Z\\{}_^&=+\-*/.,;:()\[\]|<>!'\"]", "", t)
    return re.sub(r"[\s　]+", "", t)


def bigrams(s):
    return set(s[i:i + 2] for i in range(len(s) - 1)) if len(s) > 1 else {s}


def cluster(qs, thresh=0.62):
    """按题干骨架做并查集聚类 → 同型题族（考频 / 出现年份）"""
    sigs = [bigrams(sig(q["stem"])) for q in qs]
    parent = list(range(len(qs)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for i in range(len(qs)):
        if not sigs[i]:
            continue
        for j in range(i + 1, len(qs)):
            if not sigs[j]:
                continue
            inter = len(sigs[i] & sigs[j])
            if inter == 0:
                continue
            if inter / len(sigs[i] | sigs[j]) >= thresh and qs[i]["t"] == qs[j]["t"]:
                union(i, j)
    groups = defaultdict(list)
    for i in range(len(qs)):
        groups[find(i)].append(i)
    return groups


# ----------------------------------------------------------------- 主流程
def build(subject_dir):
    subject_dir = os.path.abspath(subject_dir)
    cfg = load_cfg(subject_dir)
    bank_dir = os.path.join(subject_dir, "bank")
    katex = find_katex(cfg, subject_dir)

    # 详解覆盖（可选）
    steps_override = {}
    p = os.path.join(subject_dir, "steps_override.json")
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as f:
            steps_override = json.load(f)

    # 名词表（可选）
    terms, tp = [], os.path.join(subject_dir, "terms.py")
    if os.path.isfile(tp):
        terms = getattr(load(tp, "terms"), "TERMS", [])
    else:
        print("… 没有 terms.py，跳过「公式表」")
        terms = []

    qs, files = load_questions(bank_dir)
    if not qs:
        sys.exit("!! bank/ 里没有题目：每个 b*.py 需要导出 QS = [ {...} ]")

    guide = []
    raw_guide = load_guide(subject_dir)
    if raw_guide:
        guide = [prep_guide(c) for c in raw_guide]
        print("… 考点精讲 %d 章" % len(guide))

    kp_path = os.path.join(subject_dir, "data_kp.py")
    if not os.path.isfile(kp_path):
        sys.exit("!! 缺少 data_kp.py：需要导出 KPS = [ {...} ]")
    kps = load(kp_path, "data_kp").KPS
    if not kps:
        sys.exit("!! data_kp.py 的 KPS 为空")
    kid2kp = {k["id"]: k for k in kps}
    default_kp = kps[0]["id"]

    # --- 规范化 ---
    dropped, out = [], []
    for i, q in enumerate(qs):
        if not q.get("stem") or "[不清]" in q.get("stem", "") or len(q.get("stem", "")) < 4:
            dropped.append("%s-%s-%s%s" % (q.get("y"), q.get("paper"), q.get("t"), q.get("n")))
            continue
        q = dict(q)
        q["id"] = q.get("id") or norm_id(q, i)
        q.setdefault("opts", [])
        if q["opts"] and q["t"] in ("fill", "judge"):
            q["t"] = "choice"           # 给了选项就是选择题
        q["opts"] = [_strip_opt_label(o) for o in q["opts"]]
        q.setdefault("kp", [])
        q["kp"] = [k for k in q["kp"] if k in kid2kp] or [default_kp]
        q.setdefault("steps", "")
        q.setdefault("ans", "")
        q.setdefault("paper", "")
        q.setdefault("t", "choice")
        q.setdefault("n", i + 1)
        out.append(q)

    # --- 同型题聚类 ---
    fams = []
    for _, idxs in cluster(out).items():
        years = sorted(set(out[i]["y"] for i in idxs))
        for i in idxs:
            out[i]["fam"] = {"count": len(idxs), "years": years}
        if len(idxs) > 1:
            fams.append({"n": len(idxs), "years": years, "ids": [out[i]["id"] for i in idxs]})

    # --- 知识点提醒：从详解首段提一句 ---
    def clip(t, n):
        """截断到 n 字，但不切断 $...$ 公式（切一半会留下孤立的 $，审计会报错）。"""
        if len(t) <= n:
            return t
        cut = t[:n]
        if cut.count("$") % 2:                 # 正好落在公式中间
            j = t.find("$", n)                 # 往后补齐到这个公式结束
            cut = t[:j + 1] if 0 < j - n < 40 else cut[:max(0, cut.rfind("$"))]
        return cut.rstrip(" ：:，,。．、；;") + "…"

    def brief(kid):
        body = kid2kp[kid]["body"]
        m = re.search(r"<p>(.*?)</p>", body, re.S)
        t = re.sub(r"<[^>]+>", "", m.group(1) if m else body)
        t = re.sub(r"\$\$[^$]*\$\$", "", t)      # 行间公式整段去掉
        # 行内公式保留：提示里出现 $E$、$V$ 这类符号更易读（打开时会渲染成公式）
        t = re.sub(r"\s+", " ", t)
        t = re.sub(r"[：:，,。．、；;]{2,}", "：", t)
        t = t.strip(" ：:，,。．、；;")
        # 去掉知识点里的行首标签（「一句话：」「识别信号：」…），免得提醒读起来像半句话
        t = re.sub(r"^(一句话|是什么|识别信号|怎么算|易错|核心结论|核心|结论|要求)\s*[：:]\s*", "", t)
        return clip(t, 80)

    for q in out:
        for k in ("stem", "steps", "ans", "tip"):
            if isinstance(q.get(k), str):
                q[k] = prep(q[k], kind=k)
        q["opts"] = [prep(o) for o in q["opts"]]
    for q in out:
        if not q.get("tip"):
            k0 = q["kp"][0]
            q["tip"] = "<b>%s</b>：%s" % (kid2kp[k0]["title"], brief(k0))
        if q["id"] in steps_override:
            q["steps"] = steps_override[q["id"]]

    # --- KaTeX 内嵌（只保留 woff2，字体转 base64）---
    css = open(os.path.join(katex, "katex.min.css"), encoding="utf-8").read()
    js = open(os.path.join(katex, "katex.min.js"), encoding="utf-8").read()
    ar_path = os.path.join(katex, "contrib", "auto-render.min.js")
    ar = open(ar_path, encoding="utf-8").read() if os.path.isfile(ar_path) else ""

    used = []

    def font_uri(name):
        with open(os.path.join(katex, "fonts", name), "rb") as f:
            return "data:font/woff2;base64," + base64.b64encode(f.read()).decode()

    css = re.sub(r',\s*url\(fonts/[A-Za-z0-9_\-]+\.(?:woff|ttf)\)\s*format\("(?:woff|truetype)"\)', "", css)

    def repl(m):
        name = m.group(1)
        used.append(name)
        # 只替换 url(...)，不要动后面的 format("woff2")：
        # 否则会得到 format("woff2") format("woff2")，整条 src 被丢弃 →
        # 所有字体静默不加载 → ≠ / ⇒ / ∑ 变成方框或等号。
        return "url(%s)" % font_uri(name)

    css2 = re.sub(r"url\(fonts/([A-Za-z0-9_\-]+\.woff2)\)", repl, css)
    css2 = re.sub(r"url\(fonts/[A-Za-z0-9_\-]+\.(woff|ttf)\)", "local(__none__)", css2)

    for k in kps:
        k["body"] = prep(k["body"])
    for i, t in enumerate(terms):
        # id 是 rel（关联公式）的引用键；老数据没有就按序号补一个
        t.setdefault("id", "t%02d" % (i + 1))
        if t.get("f"):
            t["f"] = prep(t["f"])
        for k in ("d", "cond"):
            if t.get(k):
                t[k] = safe_tags(bold_outside_math(math_safe(fix_dollar(t[k]))))   # 数学区外才转粗体
        if t.get("model") is None:
            t["model"] = ""

    years = sorted(set(str(q["y"]) for q in out))
    data = {
        "terms": terms,
        "meta": {
            "title": cfg["title"],
            "subtitle": cfg.get("subtitle") or "%d 题 · %d 个知识点 · %d 个来源" % (len(out), len(kps), len(years)),
            "content": cfg.get("content", ""),
            "author": cfg["author"],
            "year": cfg.get("year", 2026),
            "types": cfg.get("types", {}),
            "quiz": bool(cfg.get("quiz", False)),
            "years": years,
        },
        "kp": kps,
        "guide": guide,
        # key：自测判分键（选择=字母、判断=对/错、填空=答案文本；简答/编程留空走自评）
        "qs": [{k: q[k] for k in ("id", "y", "paper", "t", "n", "stem", "opts", "ans",
                                  "steps", "kp", "tip", "fam", "tag", "key") if k in q} for q in out],
    }

    tpl_path = os.path.join(subject_dir, "template.html")
    if not os.path.isfile(tpl_path):
        tpl_path = os.path.join(HERE, "template.html")
    tpl = open(tpl_path, encoding="utf-8").read()
    desc = cfg.get("desc") or ("%s（%d 题，含答案、详解与知识点跳转）" % (cfg["title"], len(out))
                               + ("· 作者 %s" % cfg["author"] if cfg.get("author") else ""))
    author = (cfg.get("author") or "").strip()
    year = str(cfg.get("year", 2026))
    # 作者留空时，连版权行一起去掉（不替使用者署名）
    credit = ("  SPDX-FileCopyrightText: %s %s\n" % (year, author)) if author else ""
    tpl = (tpl.replace("  SPDX-FileCopyrightText: __YEAR__ __AUTHOR__\n", credit)
              .replace("__AUTHOR__", author or "未署名"))

    html = (tpl.replace("/*KATEX_CSS*/", css2)
               .replace("/*KATEX_JS*/", js + "\n" + ar)
               .replace("__TITLE__", cfg["title"])
               .replace("__MARK__", cfg.get("mark", "题库"))
               .replace("__AUTHOR__", author or "未署名")
               .replace("__YEAR__", year)
               .replace("__DESC__", desc)
               .replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":"))))

    out_path = cfg.get("out") or os.path.join(subject_dir, "Release", cfg["slug"] + ".html")
    if not os.path.isabs(out_path):
        out_path = os.path.join(subject_dir, out_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)

    # --- 构建报告 ---
    print("题目 %d 道（来源：%s）" % (len(out), ", ".join("%s=%d" % f for f in files)))
    if dropped:
        print("已剔除「题干不清」占位条目 %d 条：%s" % (len(dropped), "、".join(dropped[:20])))
    print("题型：", dict(Counter(q["t"] for q in out)))
    print("来源：", years)
    n_key = sum(1 for q in out if q.get("key"))
    if n_key:
        print("自测：%d/%d 题可自动判分（选择/判断/填空），其余按自评" % (n_key, len(out)))
    print("知识点 %d 个；名词 %d 条；同型题族 %d 个（最大一族 %d 题）"
          % (len(kps), len(terms), len(fams), max([f["n"] for f in fams] or [0])))
    if guide:
        print("考点精讲 %d 章 / %d 小节 / %d 字"
              % (len(guide), sum(len(c["subs"]) for c in guide),
                 sum(len(re.sub(r"<[^>]+>", "", c["intro"] + "".join(s["html"] for s in c["subs"])))
                     for c in guide)))
    print("内嵌字体 %d 个；输出 %.2f MB → %s" % (len(used), len(html.encode()) / 1048576, out_path))
    bad = [q["id"] for q in out if not q["steps"] or not q["ans"]]
    if bad:
        print("!! 缺详解或答案：", bad[:20], "共", len(bad))
    orphan = [k["id"] for k in kps if not any(k["id"] in q["kp"] for q in out)]
    if orphan:
        print("!! 没有题目的知识点：", orphan)
    return out_path


if __name__ == "__main__":
    target = "."
    for a in sys.argv[1:]:
        if not a.startswith("-"):
            target = a
    build(target)
