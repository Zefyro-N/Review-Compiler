#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Review-Compiler · 产物静态审计（不依赖浏览器）

用法：python audit.py <产物.html> [--min-questions 50]

检查项（任一不过就以非 0 退出）：
  1. 无外部资源：<link> / <script src> / @import / 非 data: 的 url()
  2. DATA 可解析，题数 ≥ 阈值，每题有 ans 与 steps
  3. 全文 $ 符号成对（行内/行间），无落单
  4. 关键 UI 组件存在：懒加载 accBody、增量列表 IntersectionObserver、签名、页脚
  5. 字体已内嵌（data:font/woff2 ≥ 10）
  6. 内嵌体积与题数合理性提示
"""
import json
import re
import sys

def main(path, min_q=50):
    html = open(path, encoding="utf-8").read()
    fail = []
    info = {}

    info["size_mb"] = round(len(html.encode()) / 1048576, 2)

    # 1) 外部资源
    ext = {
        "link": html.count("<link"),
        "script_src": len(re.findall(r"<script[^>]+src=", html)),
        "import": html.count("@import") - html.count("import("),
        "non_data_url": len([u for u in re.findall(r"url\(([^)]{0,24})", html)
                             if not u.strip().startswith("data:")]),
    }
    info["external"] = ext
    for k, v in ext.items():
        if v > 0:
            fail.append("存在外部资源 %s=%d" % (k, v))

    # 2) DATA
    m = re.search(r"const DATA = (\{.*?\});\n", html, re.S)
    if not m:
        fail.append("找不到 const DATA（构建可能失败）")
        data = {"qs": [], "kp": [], "terms": []}
    else:
        try:
            data = json.loads(m.group(1))
        except Exception as e:                                  # noqa: BLE001
            fail.append("DATA 不是合法 JSON：%s" % e)
            data = {"qs": [], "kp": [], "terms": []}

    qs = data.get("qs", [])
    info["questions"] = len(qs)
    info["kp"] = len(data.get("kp", []))
    info["terms"] = len(data.get("terms", []))
    if len(qs) < min_q:
        fail.append("题数 %d < 阈值 %d" % (len(qs), min_q))

    no_ans = [q["id"] for q in qs if not str(q.get("ans", "")).strip()]
    no_steps = [q["id"] for q in qs if not str(q.get("steps", "")).strip()]
    if no_ans:
        fail.append("缺答案：%s … 共 %d" % (no_ans[:5], len(no_ans)))
    if no_steps:
        fail.append("缺详解：%s … 共 %d" % (no_steps[:5], len(no_steps)))

    ids = [q["id"] for q in qs]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        fail.append("重复 id：%s" % list(dup)[:5])

    # 每题知识点都必须存在于 kp 表
    kid = {k["id"] for k in data.get("kp", [])}
    bad_kp = [q["id"] for q in qs if any(x not in kid for x in q.get("kp", []))]
    if bad_kp:
        fail.append("引用了不存在的知识点：%s" % bad_kp[:5])

    # 3) $ 配对（逐字段）
    def odd(s):
        return s.count("$") % 2 != 0
    odd_fields = []
    for q in qs:
        for f in ("stem", "ans", "steps", "tip"):
            if odd(str(q.get(f, ""))):
                odd_fields.append("%s.%s" % (q["id"], f))
        for i, o in enumerate(q.get("opts", [])):
            if odd(str(o)):
                odd_fields.append("%s.opts[%d]" % (q["id"], i))
    if odd_fields:
        fail.append("$ 落单：%s … 共 %d" % (odd_fields[:5], len(odd_fields)))

    # 4) UI 组件
    need = {
        "懒加载 accBody": "function accBody(",
        "增量列表": "IntersectionObserver",
        "公式缓存": "renderToString",
        "签名徽标": 'class="sig"',
        "页脚": 'id="foot"',
        "MIT 声明": "Permission is hereby granted",
        "SPDX": "SPDX-License-Identifier: MIT",
    }
    missing = [k for k, v in need.items() if v not in html]
    if missing:
        fail.append("缺少组件：%s" % missing)

    # 5) 字体
    fonts = html.count("data:font/woff2")
    info["embedded_fonts"] = fonts
    if fonts < 10:
        fail.append("内嵌字体仅 %d 个（应 ≥10，否则 ≠ ⇒ ∑ 会显示异常）" % fonts)

    # 报告
    print("== Review-Compiler 静态审计 ==")
    print("文件：%s（%.2f MB）" % (path, info["size_mb"]))
    print("题目 %d · 知识点 %d · 名词 %d · 内嵌字体 %d"
          % (info["questions"], info["kp"], info["terms"], info["embedded_fonts"]))
    print("外部资源：%s" % info["external"])
    if fail:
        print("\n未通过 %d 项：" % len(fail))
        for f in fail:
            print("  ✗ " + f)
        return 1
    print("\n✓ 全部静态检查通过（还需浏览器端审计 audit_in_page.js）")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("用法：python audit.py <产物.html> [--min-questions N]")
    mx = 50
    if "--min-questions" in sys.argv:
        mx = int(sys.argv[sys.argv.index("--min-questions") + 1])
    sys.exit(main(sys.argv[1], mx))
