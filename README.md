![License](https://img.shields.io/badge/license-MIT-blue.svg)

<div align="center">

# Review-Compiler

**把一门课的历年卷 / 讲义，编译成一个可以发给同学的单文件离线题库网页。**

逐题详解 · 知识点 · **考点精讲讲义** · 公式速查（可搜索/关系树）· 同型题考频 · 多维筛选 · **自测判分**（按科目开启）· 配图自动裁切

`Python 3.8+`　`单文件产物`　`零外部请求`　`KaTeX 离线渲染`　`移动端适配`　`MIT`

> 实战产出（同一套 skill，五个科目）：线性代数 538 题 · 大学物理 276 题（108 条公式 + 120 张配图）·
> 形势与政策 128 题（3 篇范文）· Python 351 题 · C# 126 题（4 篇讲义约 4.3 万字，98 题可自测判分）。

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

</div>

---

## 它是什么

一个 **Pi skill**（也是可直接 `pi install` 的 Pi package）：给 Agent 一套可执行的标准流程 +
构建流水线，把一个科目的复习资料编译成**一个自包含 HTML 文件**——断网可用、双击即开、
微信发过去对方也能直接双击看。

不是生成器模板，也不是在线服务：产物是一个 HTML，**没有 CDN、没有服务器、没有一次网络请求**。

## 30 秒上手

```bash
# 0) 安装（二选一）
pi install git:github.com/Zefyro-N/Review-Compiler        # 推荐
# 或手动拷贝：powershell -ExecutionPolicy Bypass -File tools\install_skill.ps1

# 1) 然后在 Pi 里直接说：
#    「帮我把这门课的历年卷做成题库」
#    Agent 会读 skill，按 SOP 抽题、核答案、写详解、配图、构建、审计。

# 2) 如果你想手动跑流程
python skills/review-compiler/assets/new_subject.py "E:/Code/物理题库" \
       --title "大学物理期末题库" --subject 物理 --author "你的名字"

python skills/review-compiler/assets/build.py  "E:/Code/物理题库"      # → Release/物理题库.html
python skills/review-compiler/assets/audit.py  "E:/Code/物理题库/Release/物理题库.html"
```

## 产物长什么样

| | |
| --- | --- |
| **题库** | 卡片式列表，折叠态只出题干；点开才渲染答案与详解（懒生成，500 题也不卡） |
| **筛选** | 按「来源（哪一年哪份卷）」+「题型」两个原生下拉；不筛选时按来源分段显示 |
| **知识点** | 按**课本章节目录**组织，每个只写「是什么 → 核心结论 → 要求」，底部直达该章全部真题 |
| **公式表** | 输入关键词反查公式：公式本体 + 每个符号的含义 + 适用条件 + 所属知识点与相关题数 |
| **其他** | 同型题考频（同类出现在哪几年）、上一题/下一题、字号调节、回到顶部、深浅色跟随系统 |

真实案例：本仓库作者用它做了线性代数（538 题）、大学物理 B2（276 题，120 张原卷配图）、
Python（351 题，66 段带一键复制的代码块）、英语听力速查（125 题）。最强的那个案例
（538 题 / 36 知识点 / 85 公式）作为示例放在 `examples/线性代数/`，构建产物可直接双击体验。

## 目录

```
Review-Compiler/
├─ skills/review-compiler/          ← 可安装的 skill（本仓库主体）
│  ├─ SKILL.md                      全流程 SOP：需求 → 抽题 → 核答案 → 详解 → 配图 → 构建 → 审计 → 交付
│  ├─ assets/
│  │  ├─ build.py                   构建器：Python 数据 → 单文件 HTML
│  │  ├─ template.html              网页模板（懒渲染 / 增量列表 / 筛选 / 公式表 / 回到顶部 / 署名）
│  │  ├─ audit.py                   静态审计（外部资源、$ 配对、组件、字体、体积）
│  │  ├─ audit_in_page.js           浏览器内全量审计（逐题强制展开 + 各视图巡检）
│  │  ├─ shot.js                    CDP 截图与页面内执行（Windows 无 WSL 也能跑）
│  │  ├─ find_figs.py               配图定位（PDF 绘图指令 + 图矩形，精确引擎）
│  │  ├─ find_figs_ink.py           配图定位（墨迹法，矢量细线稿兜底）
│  │  ├─ new_subject.py             科目脚手架
│  │  ├─ schema.md                  数据契约（字段逐条 + 行内格式 + 选项坑）
│  │  ├─ checklist.md               交付前检查清单（可逐条执行）
│  │  └─ katex/dist/                精简 KaTeX 0.16.11（仅 woff2，596 KB）
│  └─ references/                   性能基线 / 内容标准 / 踩坑记录 / 线代案例
├─ examples/线性代数/               真实可跑的参照项目（数据 + 构建好的成品）
├─ tools/install_skill.ps1          手动安装到 Pi skills 目录（带备份）
├─ package.json                     Pi package 清单（pi.skills → ./skills）
├─ PROJECT.md                       架构与设计决策
└─ LICENSE / AUTHORS / CHANGELOG.md
```

## 为什么是 skill，而不是插件

Pi 的扩展点分两类：**skill**（给模型的能力说明书 + 随附脚本，模型按需读取并调用）和
**extension / 插件**（代码挂进 Agent 运行时，可以注册工具、命令、UI、生命周期钩子）。

这个项目的价值在**流程**，不在**运行时钩子**：它是「怎么把一堆 PDF 变成题库」的
一套判断标准（哪里会错、怎么核、怎么审）+ 一批 Python 脚本。运行时不需要拦截任何事件，
也不需要注册新工具。所以：

| 方案 | 结论 |
| --- | --- |
| **skill**（本项目） | ✅ 按需加载，不占常驻上下文；脚本用 Python 跑，跨平台；装错了最坏情况是"没被召唤" |
| extension / 插件 | ❌ 要写 TypeScript、接入运行时、常驻执行权限；除了一张"帮我做题库"的指令别无他用，纯增风险 |
| 纯 prompt 模板 | ❌ 装不下 600 KB 的 KaTeX 字体、构建器与审计脚本 |
| 单独一个 CLI 工具 | ❌ 会丢掉"按科目边界判断该抽哪些题、答案不对时怎么办"这类流程知识 |

**分发形式用 Pi package**，因为 package 是 skill 的官方分发单元：`pi install git:...@v1`
一条命令装好、支持版本锁定与升级；`package.json` 里 `pi.skills: ["./skills"]` 指向技能目录，
另外保留 `tools/install_skill.ps1` 给不用 Pi 的人手动拷贝。

## 三个核心设计

**1. 数据是 Python 模块，不是 JSON。**
能写注释、能用 `r"..."`（LaTeX 反斜杠不会被吃掉）、能用正则批量清洗、能分批回滚。
三个固定导出名：`QS`（题目）/ `KPS`（知识点）/ `TERMS`（公式表）。

**2. 折叠必须是「真不渲染」。**
答案 HTML 只在第一次点开时生成。否则 500 题会变成 60 万 DOM 节点、10 万公式、切视图 4 秒。
搭配「一次 30 题 + IntersectionObserver 续加载」，首屏稳定在 7k 节点量级。

**3. 答案必须自己算。**
答案卷也会错——参照案例里累计修正 12 处线代（"唯一解"实为无穷多解、特征向量抄错一列、
分块逆右上块错…）和 5 处 Python 代码缺陷。所以：数值题用精确算术复算，与答案卷冲突时
**以数学为准**，并在题解与 README 的「答案修正表」里写明依据。**绝不编造**：题干缺失、
选项没渲染、图裁不全，都如实记进「已知缺口」。

## 配图

物理/电路题几乎每题带图，而 `pdfimages` 抽不到矢量图、`pdftotext` 又会丢公式符号，
所以流水线单独解决这一段：

1. `pdftoppm -r 250` 渲染页面图（不用 `pdfimages`，矢量图会丢）；
2. `find_figs.py` 按 PDF 绘图指令（`m/l/c/re`）+ CTM 变换聚类出图框，光栅图直接用其矩形；
3. 矢量细线稿用 `find_figs_ink.py`（遮文字 → 连通域 → 吸收孤立短词）兜底；
4. **必须人工过一遍 contact sheet**：图形闭合、标注齐全、不混正文、最小边 ≥ 180 px。

这一步偷懒的代价很直观：图片"能加载"≠ 图裁得对，箭头和标注字母被切掉了肉眼才看得出。

## 署名政策

本工具**不会给使用者的产物打上作者的标签**：

| 对象 | 署名 |
| --- | --- |
| 产物顶栏徽标、页脚、`<title>`、`<meta name="author">` | **你的名字**（`config.json` 的 `author`） |
| 产物「关于本文件」页的 MIT 全文 | `Copyright (c) <年份> <你的名字>` |
| 产物 HTML 头部注释 | 一行不可见的来源说明（模板与 KaTeX 的 MIT 合规要求） |
| `author` 留空 | 显示「未署名」，顶栏徽标自动隐藏；不会替你写别人的名字 |

**你的题库，署名就是你。**

## 适用与不适用

**适用**：带公式的理工科（数学 / 物理 / 概率 / 电路 / 化学 / 信号…）、需要「逐题详解 + 考点索引」的复习场景、需要离线分发的题库。

**不适用**：需要后端 / 多账号 / 在线同步；主观题自动判分；纯背诵型无公式的资料。

**已知限制**：进度存在浏览器 `localStorage`，不随文件分发；部分手机浏览器在 `file://`
下需要手动选择"用浏览器打开"；产物体积与题量线性相关（500 题约 1.3 MB）。

## 许可与第三方

- 本仓库代码与文档：[MIT](LICENSE)，`Copyright (c) 2026 Zefyro-N`。
- 内嵌 [KaTeX](https://katex.org) v0.16.11：MIT，版权归 Khan Academy 及贡献者。
- `examples/线性代数/` 的题目整理与详解由 Zefyro-N 完成；原试卷版权归出题方，仅作个人复习整理与格式示例。

## 贡献

欢迎提 issue：尤其是**新科目适配问题**（单位、图示、化学式、代码块）与**新的踩坑**。
提交 PR 请守住三条红线：折叠不预渲染、答案必须复核、缺失不编造。

```bash
python skills/review-compiler/assets/build.py examples/线性代数      # 必须仍能构建出 538 题
python skills/review-compiler/assets/audit.py examples/线性代数/Release/线性代数题库.html
```

---

<div align="center"><sub>English: Review-Compiler turns a course's past papers into a single
self-contained offline HTML question bank — per-question solutions, chapter-aligned knowledge
points, a formula lookup table, filters, and auto-cropped figures. No CDN, no server, no
network requests. Ships as a Pi skill inside a Pi package. MIT.</sub></div>
