# 交付前检查清单（可逐条执行）

把 `<SKILL>` 换成 skill 目录（例如 `E:/Code/Review-Compiler/skill`），`<PROJ>` 换成科目目录。

---

## A. 内容完整性

```bash
cd <PROJ> && python "<SKILL>/assets/build.py" .
```

- [ ] 构建输出里**没有** `!!` 开头的行（缺答案 / 缺详解 / 没有题目的知识点 / 加载失败）
- [ ] 「题目 N 道（来源：…）」的分批计数与预期一致（每批 ≤30 题）
- [ ] 题型分布与原始卷一致（判断题数量最容易漏）
- [ ] 来源列表包含所有年份，没有意外的 `?`

## B. 答案正确性

- [ ] 每题都有 `ans`，且 `ans` 与 `steps` 结论一致（抽 10% 人工对读，重点看大题最后一行）
- [ ] 所有数值题都用精确算术复算过（`Fraction` / `sympy`）
- [ ] 与答案卷不一致处：**已改正 + 已注明 + 已写入 README 答案修正表**
- [ ] 无法确认的（题干本身缺公式）→ 标「此处存疑」，没有静默修改

## C. 静态审计

```bash
python "<SKILL>/assets/audit.py" "<PROJ>/Release/<slug>.html"
```

- [ ] 外部资源全部为 0（`link` / `script src` / `@import` / 非 `data:` 的 `url()`）
- [ ] `DATA` 可解析，题数 ≥ 预期，无重复 id
- [ ] 没有 `$` 落单字段
- [ ] 内嵌字体 ≥ 10
- [ ] 组件齐全（`accBody` / `IntersectionObserver` / `sig` / `foot` / MIT / SPDX）

## D. 浏览器审计

```powershell
$chrome = "C:\Program Files\Google\Chrome\Application\chrome.exe"
Start-Process $chrome -ArgumentList '--headless=new','--disable-gpu','--remote-debugging-port=9222','--user-data-dir=E:\tmp\cdp1','about:blank'
Start-Sleep 4
$env:EVALFILE="<SKILL>\assets\audit_in_page.js"
node "<SKILL>\assets\shot.js" "file:///<PROJ>/Release/<slug>.html" "E:\tmp\a.png" 1440 900
Remove-Item Env:EVALFILE
```

- [ ] `dollarLeft = 0`
- [ ] `katexErrors = 0`
- [ ] `fontsLoaded ≥ 10`
- [ ] `katexLoaded = true`
- [ ] `viewChars` 五个视图都 > 0
- [ ] `domNodes < 60000`，`firstPaintCards ≈ 30`
- [ ] `headerHeight` 手机 < 130、桌面 < 100
- [ ] `signature.header` 与 `signature.footer` 都为 true

## D2. 一键复制（有编程题时必做）

```powershell
node "<SKILL>\assets\verify_copy.js" "file:///<PROJ>/Release/<slug>.html" "<表达式文件.js>"
# 表达式示例：点 .cpy → await navigator.clipboard.readText() → 与 code.textContent 比较（先归一化 CRLF）
```

- [ ] 页面里 `.codeblk` 数量 == `.cpy` 数量
- [ ] 点击后按钮变「已复制」，剪贴板内容与代码块一致（`\r\n` → `\n` 归一化后比较）
- [ ] 题干里的代码块（代码框架）也能复制

## E. 视觉（人工 30 秒）

- [ ] 390×844：顶栏不换行、筛选行一行放得下、长公式在卡片内横向滚动而不是溢出
- [ ] 1440×900：卡片居中、宽度 ~880px、导航在右上
- [ ] 点开一张大题：答案、详解、知识点提醒、考点按钮、上一题/下一题都在
- [ ] 滚到底：自动加载下一批（不是「加载更多」按钮）
- [ ] 名词速查输入「秩/逆/特征」有结果；组卷能生成并保存分数

## F. 交付物

- [ ] `Release/<slug>.html`（单文件，双击可开，断网可用）
- [ ] `Release/README.md`：题量统计、来源清单、答案修正表、已知缺口、性能数据
- [ ] `Release/LICENSE`（MIT，`Copyright (c) <year> Zefyro-N`）+ `AUTHORS`
- [ ] 署名可见：顶栏徽标 + 页脚 + 「关于本文件」页（含 MIT 全文）
- [ ] 文件头 HTML 注释含 `SPDX-FileCopyrightText` 与 `SPDX-License-Identifier`
- [ ] 交付目录干净：没有 `_work/`、`__pycache__`、`.bak`

## G. 分享自检

- [ ] 单独发 HTML 就能用（`audit.py` 的外部资源检查已保证）
- [ ] 微信/QQ 直发会被拦 → 提示用户打 zip 或走网盘
- [ ] 收藏/成绩不随文件走（各自浏览器 localStorage）
