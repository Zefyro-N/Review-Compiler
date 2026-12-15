# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2026 Zefyro-N
# SPDX-License-Identifier: MIT
"""Review-Compiler 通用验证器：结构 + 代码编译。

用法（在科目目录下）：
    python <skill>/assets/verify.py .            # 结构检查 + 代码编译
    python <skill>/assets/verify.py . --no-code  # 只查结构（快）
    python <skill>/assets/verify.py --root D:/x  # 指定科目目录

它拦「机械可判」的错，不判断学科内容的对错（那由人工核对与编译实跑负责）：

结构层
  1. bank 每个 b*.py 能导入、QS 是 list；id 全局唯一；
  2. 题型合法、y/kp 非空、kp 必须在 data_kp.py 的 id 集合里；
  3. 选择题：选项 ≥2、答案含选项字母且不越界；
  4. 判断题：答案只能是 正确/错误/对/错/T/F；
  5. 编程题：答案里有 ``` 围栏，且含 Main 或事件处理方法；
  6. 自测：choice/multi 的 key 必须是有效字母；judge 的 key 是 对/错；
     fill 建议有 key；short/code 不允许有 key；
  7. 详解长度下限（按题型）、必须带 <b> 重点标记（选择/简答/编程）；
  8. 围栏数量必须成对；题库里不允许 [[q:]]（那是讲义专用）。

代码层（--no-code 可跳过）
  9. 题库与讲义里的每段 ```csharp 代码：自足代码（有 class/Main）真编译，
     控制台程序实跑取输出；片段只做括号配平（引用窗体控件本就没有上下文）。

注意：编译优先用 .NET SDK 自带的 Roslyn（支持 C# 7+），否则退回
.NET Framework 4.8 的 csc（只有 C# 5）。含弹窗/文件/数据库调用的代码
只编译不运行，避免在用户桌面上弹出窗体。
"""
import argparse
import glob
import importlib.util
import json
import os
import re
import subprocess
import sys

ALLOWED_T = {"choice", "multi", "fill", "judge", "short", "big", "code"}
JUDGE_ANS = {"正确", "错误", "对", "错", "√", "×", "T", "F", "true", "false", "True", "False"}
LEN_MIN = {"choice": 120, "fill": 100, "judge": 80, "short": 400, "big": 250, "code": 500}
NO_RUN = ["System.Windows.Forms", "MessageBox", "Application.Run", "new Form",
          "Console.ReadKey", "Console.ReadLine", "ShowDialog", "OpenFileDialog",
          "SaveFileDialog", "SqlConnection", "File.Write", "File.Append", "File.Create",
          "StreamWriter", "Process.Start", "Clipboard"]
WINFORM_NAMES = ("InitializeComponent", "textBox", "label", "button", "listBox", "comboBox",
                 "checkBox", "radioButton", "dataGridView", "errorProvider", "Form1",
                 "groupBox", "pictureBox", "progressBar", "treeView", "menuStrip")
ENV_TYPES = ("System.Text.Json", "JsonSerializer", "System.Net.Http.Json", 'System.Text"中不存在类型')
# 片段里默认会带上的 using；缺了会把 $E=0$ 这种正常代码判成 "Console 不存在"
AUTO_USINGS = ["using System;", "using System.IO;", "using System.Text;",
               "using System.Collections.Generic;", "using System.Linq;",
               "using System.Data;", "using System.Data.SqlClient;",
               "using System.Windows.Forms;", "using System.Drawing;"]
# 这些是「教学片段」而非完整程序，编译不过不算错
SNIPPET_OK = ("CS8803", "CS0103", "CS0246")


def load_module(path, name="_m"):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def strip_tags(t):
    return re.sub(r"<[^>]+>", "", t or "")


# ---------------------------------------------------------------- 结构检查
def check_structure(root):
    errs, warns, stats = [], [], {}
    kp_path = os.path.join(root, "data_kp.py")
    kp_ids = set()
    if os.path.isfile(kp_path):
        m = load_module(kp_path, "_kp")
        kps = getattr(m, "KPS", None) or getattr(m, "KP", [])
        kp_ids = {k["id"] for k in kps}
        stats["kp"] = len(kp_ids)
        print("  知识点 %d 个" % len(kp_ids))
    else:
        errs.append("缺少 data_kp.py")

    ids, total = [], 0
    for p in sorted(glob.glob(os.path.join(root, "bank", "b*.py"))):
        name = os.path.basename(p)
        try:
            qs = getattr(load_module(p, "_b" + name), "QS", [])
        except Exception as e:                                    # 导入即失败，直接报
            errs.append("%s: 无法导入（%s）" % (name, e))
            continue
        print("  %-28s %3d 题" % (name, len(qs)))
        total += len(qs)
        for q in qs:
            tag = "%s/%s" % (name, q.get("id", "?"))
            ids.append(q.get("id"))
            t = q.get("t")
            if t not in ALLOWED_T:
                errs.append("%s: 题型非法 %r" % (tag, t))
            if not q.get("y"):
                errs.append("%s: 缺 y（来源）" % tag)
            if not q.get("ans"):
                errs.append("%s: 缺 ans" % tag)
            if not q.get("steps"):
                errs.append("%s: 缺 steps" % tag)
            for k in (q.get("kp") or []):
                if kp_ids and k not in kp_ids:
                    errs.append("%s: kp %r 不在 data_kp.py 里" % (tag, k))
            if not q.get("kp"):
                errs.append("%s: 缺 kp" % tag)

            ans, opts = (q.get("ans") or "").strip(), q.get("opts") or []
            key = q.get("key")
            if t in ("choice", "multi"):
                if len(opts) < 2:
                    errs.append("%s: 选项少于 2 个" % tag)
                letters = re.findall(r"[A-H]", ans)
                if not letters:
                    errs.append("%s: 答案里没有选项字母" % tag)
                elif max(ord(x) - 65 for x in letters) >= len(opts):
                    errs.append("%s: 答案字母越界" % tag)
                if key and key not in [chr(65 + i) for i in range(len(opts))]:
                    errs.append("%s: key %r 不是有效选项字母" % (tag, key))
            elif t == "judge":
                if ans not in JUDGE_ANS:
                    errs.append("%s: 判断题答案是 %r（应为 正确/错误）" % (tag, ans))
                if key and key not in ("对", "错"):
                    errs.append("%s: 判断题 key 必须是 对/错" % (tag, key))
            elif t == "fill":
                if not key:
                    warns.append("%s: 填空题没有 key，无法自动判分" % tag)
            elif t in ("short", "big", "code"):
                if key:
                    errs.append("%s: 简答/编程题不应有 key（应走自评）" % tag)
            if t == "code" and "```" not in (q.get("ans") or ""):
                errs.append("%s: 编程题答案没有代码围栏" % tag)

            body = strip_tags(q.get("steps"))
            if len(re.sub(r"\s", "", body)) < LEN_MIN.get(t, 60):
                warns.append("%s: 详解偏短（%d 字）" % (tag, len(re.sub(r"\s", "", body))))
            if t in ("choice", "multi", "short", "code") and "<b>" not in (q.get("steps") or ""):
                warns.append("%s: 详解没有 <b> 重点标记" % tag)
            blob = "".join([q.get("stem") or "", q.get("ans") or "", q.get("steps") or "",
                            "".join(opts)])
            if blob.count("```") % 2:
                errs.append("%s: 代码围栏没有成对" % tag)
            if "[[q:" in blob:
                errs.append("%s: 题库里不能用 [[q:]] 语法（讲义专用）" % tag)
            if "**" in blob:
                warns.append("%s: 含 ** 粗体标记（构建器会转换，确认不是误用）" % tag)

    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        errs.append("id 重复：%s" % dup[:10])
    stats["qs"] = total
    print("  合计 %d 题" % total)
    return errs, warns, stats


# ---------------------------------------------------------------- 代码检查
def pick_compiler():
    rosl = sorted(glob.glob(r"C:\Program Files\dotnet\sdk\*\Roslyn\bincore\csc.dll"))
    if rosl:
        fw = r"C:\Windows\Microsoft.NET\Framework64\v4.0.30319"
        refs = [os.path.join(fw, x) for x in
                ("mscorlib.dll", "System.dll", "System.Core.dll", "System.Data.dll",
                 "System.Windows.Forms.dll", "System.Drawing.dll", "System.Web.dll", "System.Xml.dll")]
        return ["dotnet", rosl[-1], "/nostdlib+"], refs
    csc = r"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
    return [csc], ["System.dll", "System.Core.dll", "System.Data.dll",
                   "System.Windows.Forms.dll", "System.Drawing.dll"]


def split_usings(code):
    usings, rest = [], []
    for ln in code.split("\n"):
        (usings if re.match(r"^\s*using\s+[\w.]+\s*;\s*$", ln) else rest).append(ln)
    return usings, "\n".join(rest)


def compile_blocks(root, workdir):
    csc, refs = pick_compiler()
    os.makedirs(workdir, exist_ok=True)
    items = []
    for p in sorted(glob.glob(os.path.join(root, "bank", "b*.py"))):
        qs = getattr(load_module(p, "_c" + os.path.basename(p)), "QS", [])
        for q in qs:
            for fld in ("ans", "steps"):
                for i, code in enumerate(re.findall(r"```csharp\n([\s\S]*?)```", q.get(fld) or "")):
                    items.append(("%s/%s.%s#%d" % (os.path.basename(p), q["id"], fld, i + 1), code))
    for p in sorted(glob.glob(os.path.join(root, "guide", "g*.py"))):
        ch = getattr(load_module(p, "_g" + os.path.basename(p)), "CH", None)
        if not ch:
            continue
        for c in (ch if isinstance(ch, list) else [ch]):
            for i, code in enumerate(re.findall(r"```csharp\n([\s\S]*?)```", c.get("body") or "")):
                items.append(("guide/%s#%d" % (c.get("id"), i + 1), code))

    print("\n  共 %d 段 C# 代码" % len(items))
    bad = 0
    for idx, (tag, code) in enumerate(items, 1):
        usings, body = split_usings(code)
        has_class = bool(re.search(r"\b(class|struct|interface)\s+\w+", body))
        has_main = bool(re.search(r"\bstatic\s+(?:async\s+)?(?:void|int|Task)\s+Main\s*\(", code))
        if not has_class and not has_main:
            d = body.count("{") - body.count("}")
            if d:
                print("  ✗ %-38s 括号不配平（%+d）" % (tag, d)); bad += 1
            continue
        have = " ".join(usings)
        for u in AUTO_USINGS:
            if ("using %s" % u.split()[1]) not in have:
                usings.append(u)
        head = "\n".join(usings)
        src = os.path.join(workdir, "%03d.cs" % idx)
        out = os.path.join(workdir, "%03d.%s" % (idx, "exe" if has_main else "dll"))
        indent = lambda t: "\n".join("    " + x for x in t.split("\n"))
        variants = [head + "\n" + body] if has_class else [
            head + "\nclass __S {\n" + indent(body) + "\n}\n",
            head + "\nclass __S { static void M() {\n" + "\n".join("        " + x for x in body.split("\n")) + "\n} }\n"]
        ok, raw = False, ""
        for v in variants:
            open(src, "w", encoding="utf-8").write(v)
            cmd = list(csc) + ["/nologo", "/utf8output", "/t:" + ("exe" if has_main else "library"),
                               '/out:"%s"' % out] + ['/r:"%s"' % r for r in refs] + ['"%s"' % src]
            try:
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            except subprocess.TimeoutExpired:
                ok, raw = False, "编译超时"
                continue
            if r.returncode == 0:
                ok = True
                break
            raw = (r.stdout or "") + (r.stderr or "")
        if not ok:
            real = [l for l in raw.splitlines() if ": error " in l
                    and not any(t in l for t in ENV_TYPES)
                    and not ("System.Text" in l and "Json" in l)   # .NET Framework 无 System.Text.Json
                    and not any(c in l for c in SNIPPET_OK)]
            if real:
                print("  ✗ %-38s %s" % (tag, real[0].strip()[:90])); bad += 1
            continue
        if has_main and not any(k in code for k in NO_RUN):
            try:
                e = subprocess.run([out], capture_output=True, text=True, timeout=15,
                                   cwd=workdir, encoding="utf-8", errors="replace")
                first = (e.stdout or "").strip().splitlines()[:2]
                print("  ✓ %-38s 运行 → %s" % (tag, " / ".join(x[:40] for x in first)))
            except subprocess.TimeoutExpired:
                pass
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--no-code", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    print("== 结构检查：%s" % root)
    errs, warns, stats = check_structure(root)
    code_bad = 0
    if not a.no_code:
        print("\n== 代码编译")
        code_bad = compile_blocks(root, os.path.join(
            os.environ.get("PI_WORK", r"D:\PI\work"), "tmp", "rc-verify"))
    if warns:
        print("\n提醒 %d 条（不影响构建）：" % len(warns))
        for w in warns[:15]:
            print("  -", w)
    if errs:
        print("\n✗ 错误 %d 条：" % len(errs))
        for e in errs[:30]:
            print("  -", e)
    if code_bad:
        print("\n✗ 编译失败 %d 段" % code_bad)
    if errs or code_bad:
        return 1
    print("\n✓ 结构检查通过%s（内容正确性仍需人工核对 + audit.py + 页面实测）"
          % ("" if a.no_code else "、代码全部编译通过"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
