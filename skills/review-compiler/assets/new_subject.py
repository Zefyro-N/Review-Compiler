#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Review-Compiler · 新建科目脚手架

用法：
    python new_subject.py "E:/Code/物理题库" --title "大学物理期末题库" --subject 物理

会生成：
    <dir>/config.json          配置（标题/作者/输出）
    <dir>/bank/b1.py           题目数据（示例 1 题，照格式往里加）
    <dir>/data_kp.py           知识点（示例 1 个）
    <dir>/terms.py             名词表（示例 1 条，可删）
    <dir>/steps_override.json  详解覆盖（空对象，可删）
    <dir>/Release/             产物目录

注意：模板里的 LaTeX 花括号必须原样保留，所以这里**不用 .format()**，
      只用 __SUBJECT__ 占位符做字符串替换。
"""
import argparse
import json
import os

CONFIG = {
    "title": "__TITLE__",
    "mark": "__MARK__",
    "slug": "__SLUG__",
    "author": "__AUTHOR__",
    "year": 2026,
    "content": "来源待填：课件 / 讲义 / 历年卷",
    "types": {"judge": "判断题", "choice": "单选题", "fill": "填空题", "big": "计算与证明"},
}

BANK = r'''# -*- coding: utf-8 -*-
"""__SUBJECT__ 题目数据 · 第 1 批

字段说明（完整契约见 skills/review-compiler/assets/schema.md）：
  y      来源标签：年份（"2025-26-2"）或 "讲义" / "课件"
  paper  卷别："甲A" / "乙B" / ""（讲义题留空）
  t      题型：judge / choice / fill / big
  n      在原卷中的题号
  stem   题干（LaTeX 用 $...$；字符串前务必加 r）
  opts   选项列表（选择题才有，不要写 A. 前缀）
  ans    答案（选择题写 "$B$" 这类字母；计算题写完整结果）
  steps  详解（分步 + 中间结果 + 末尾 **要点**）
  kp     知识点 id 列表（必须在 data_kp.py 里存在）
"""

QS = [
    {
        "y": "2025-26-2", "paper": "甲A", "t": "fill", "n": 1,
        "stem": r"设 $A$ 为 $3$ 阶矩阵，$|A|=2$，则 $|2A|=$ ______。",
        "opts": [],
        "ans": r"$16$",
        "steps": r"第 1 步（用行列式性质）：$|kA|=k^n|A|$，这里 $k=2$、$n=3$。"
                 r"<br>第 2 步（代入）：$|2A|=2^3\cdot|A|=8\times2=16$。"
                 r"<br>**要点**：数乘矩阵是每个元素都乘 $k$，$n$ 阶行列式因此提 $k^n$，不是 $k$。",
        "kp": ["det-prop"]
    },
]
'''

DATA_KP = r'''# -*- coding: utf-8 -*-
"""__SUBJECT__ 知识点表 · KPS

字段：
  id     英文短 id（题目的 kp 字段引用它，改名要同步）
  title  显示名
  sec    分组（大纲章节）
  body   详解正文（HTML 片段，公式用 $...$；建议 300–900 字，
         结构：一句话结论 → 识别信号 → 怎么算 → 易错）
"""

KPS = [
    {
        "id": "det-prop",
        "title": "行列式的性质",
        "sec": "第一章 行列式",
        "body": "<p><b>一句话</b>：行列式对行做倍加不变、换行变号、提公因子出括号。</p>"
                "<p><b>识别信号</b>：题目出现 $|kA|$、$|A^T|$、$|A^{-1}|$、两行成比例。</p>"
                "<p><b>常用公式</b>：$|kA|=k^n|A|$，$|AB|=|A||B|$，$|A^{-1}|=|A|^{-1}$，$|A^*|=|A|^{n-1}$。</p>"
                "<p><b>易错</b>：把 $|kA|$ 写成 $k|A|$；换行忘变号。</p>"
    },
]
'''

TERMS = r'''# -*- coding: utf-8 -*-
"""__SUBJECT__ 名词速查 · TERMS

字段：
  t   名词（主名）
  a   别名列表（搜索时也命中）
  kp  关联知识点 id（提供「相关题目」跳转）
  d   一句话解释（纯文本，公式用 $...$）
  f   公式（可空）
"""

TERMS = [
    {
        "t": "行列式",
        "a": ["det", "determinant"],
        "kp": "det-prop",
        "d": "方阵的一个数，等于所有不同行不同列元素乘积的代数和，用来判断可逆。",
        "f": r"$|A|=\sum_{j_1\cdots j_n}(-1)^{\tau}a_{1j_1}\cdots a_{nj_n}$",
    },
]
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--title", default="复习题库")
    ap.add_argument("--subject", default="某科目")
    ap.add_argument("--mark", default=None, help="左上角方块里的 1-2 个字")
    ap.add_argument("--slug", default=None, help="输出文件名（默认取标题）")
    ap.add_argument("--author", default=None,
                    help="你的署名（写进产物顶栏/页脚/关于页）；不填则产物显示“未署名”")
    a = ap.parse_args()

    root = os.path.abspath(a.dir)
    os.makedirs(os.path.join(root, "bank"), exist_ok=True)
    os.makedirs(os.path.join(root, "Release"), exist_ok=True)

    mark = a.mark or a.subject[:2]
    slug = a.slug or a.title.replace(" ", "")
    cfg = json.loads(json.dumps(CONFIG))
    cfg["title"] = a.title
    cfg["mark"] = mark
    cfg["slug"] = slug
    cfg["author"] = a.author if a.author is not None else (os.environ.get("GIT_AUTHOR_NAME") or "")

    def w(rel, text):
        p = os.path.join(root, rel)
        if os.path.exists(p):
            print("跳过已存在：%s" % rel)
            return
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        print("创建 %s" % rel)

    w("config.json", json.dumps(cfg, ensure_ascii=False, indent=2).replace("__AUTHOR__", cfg["author"]) + "\n")
    w("bank/b1.py", BANK.replace("__SUBJECT__", a.subject))
    w("data_kp.py", DATA_KP.replace("__SUBJECT__", a.subject))
    w("terms.py", TERMS.replace("__SUBJECT__", a.subject))
    w("steps_override.json", "{}\n")

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(root, "HOWTO.txt"), "w", encoding="utf-8") as f:
        f.write(
            "构建：python \"%s\" \"%s\"\n"
            "审计：python \"%s\" \"%s\"\n"
            "浏览器审计：EVALFILE=\"%s\" node shot.js file:///<html> out.png 1440 900\n"
            % (os.path.join(here, "build.py"), root,
               os.path.join(here, "audit.py"), os.path.join(root, "Release", slug + ".html"),
               os.path.join(here, "audit_in_page.js")))

    if not cfg.get("author"):
        print("\n注意：没有填 --author，产物会显示「未署名」。")
        print("      想署名就改 config.json 的 author 字段，或重建时加 --author \"你的名字\"")
    print("\n完成。下一步：")
    print("  1) 编辑 bank/b1.py 追加题目（复制条目改字段即可）")
    print("  2) 编辑 data_kp.py 补全知识点（每章 2-4 个）")
    print("  3) python \"%s\" \"%s\"" % (os.path.join(here, "build.py"), root))


if __name__ == "__main__":
    main()
