![License](https://img.shields.io/badge/license-MIT-blue.svg)

# Review-Compiler · 学科复习题库编译流水线

> 把一个科目的复习资料（历年卷 / 讲义 / 课件 / 教材）编译成**一个单文件离线题库网页**：
> 逐题答案与详解、知识点提醒、考点跳转、同型题考频、按来源与题型筛选、滚到底自动加载、
> 名词速查、知识点详解库、随机组卷、收藏 —— 断网可用、双击即开、可以直接发给别人。

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)　
`Python 3.8+`　`单文件产物`　`零外部请求`　`KaTeX 离线渲染`

**English (short)**: Review-Compiler turns a subject's past papers / lecture notes into a
single self-contained offline HTML question bank — with per-question solutions, knowledge-point
links, frequency stats, filters, infinite scroll, term lookup and a random-exam generator.
No CDN, no server, no network requests. MIT licensed.

---

## 它长什么样

用本仓库的流水线重建 `examples/线性代数`（可直接双击 `examples/线性代数/Release/线性代数题库.html` 体验）：

| 指标 | 数值 |
| --- | --- |
| 题目 | **538**（判断 74 / 单选 147 / 填空 141 / 计算与证明 176） |
| 来源 | 23 份期末卷 + 讲义例题 + 课件题 |
| 知识点 / 名词 | 36 / 85 |
| 大题详解 | 平均 737 字，中位数 771 字 |
| 产物 | **1.33 MB**，单文件，0 外部请求，20 个字体全部内嵌 |
| 首屏 | 30 张卡、约 7k DOM 节点、切视图 < 100 ms |

## 30 秒上手

```bash
# 1) 新建一个科目（生成 config.json / bank/ / data_kp.py / terms.py）
python skill/assets/new_subject.py "E:/Code/物理题库" \
       --title "大学物理期末题库" --subject 物理 --author "你的名字"

# 2) 往 bank/b1.py 里加题（格式见 skill/assets/schema.md，示例见 examples/线性代数/bank/）
#    往 data_kp.py 写知识点，往 terms.py 写名词

# 3) 编译
python skill/assets/build.py "E:/Code/物理题库"

# 4) 审计：静态
python skill/assets/audit.py "E:/Code/物理题库/Release/物理题库.html"

# 5) 审计：浏览器（逐题强制展开渲染 + 五个视图巡检）
#    见 skill/assets/checklist.md 的 D 段，或：
#    EVALFILE=skill/assets/audit_in_page.js node skill/assets/shot.js file:///.../物理题库.html out.png 1440 900
```

产物就是 `<科目>/Release/<slug>.html`。

## 目录

```
Review-Compiler/
├─ skill/                      ← 可直接安装到 Pi 的 skill（本仓库主体）
│  ├─ SKILL.md                 全流程 SOP：需求 → 抽题 → 复核 → 详解 → 构建 → 审计 → 交付
│  ├─ assets/
│  │  ├─ build.py              通用构建器：数据 → 单文件 HTML
│  │  ├─ template.html         通用模板（懒渲染 / 增量列表 / 筛选 / 署名）
│  │  ├─ audit.py              静态审计（外部资源、DATA、$ 配对、组件、字体）
│  │  ├─ audit_in_page.js      浏览器内全量审计（逐题渲染 + 视图巡检）
│  │  ├─ shot.js               CDP 截图 + 页面内执行
│  │  ├─ new_subject.py        科目脚手架
│  │  ├─ schema.md             数据契约（字段逐条）
│  │  ├─ checklist.md          交付前检查清单（7 段，可逐条执行）
│  │  └─ katex/dist/           精简 KaTeX 0.16.11（仅 woff2，596 KB）
│  └─ references/              性能基线 / 内容标准 / 踩坑记录 / 线代案例
├─ examples/线性代数/          真实可跑的参照项目（22 个数据文件 + 构建好的成品）
├─ tools/install_skill.ps1     安装到 Pi 的 skills 目录（带备份）
├─ reference/                  与 skill/references/ 同源
├─ PROJECT.md                  架构与设计决策
└─ LICENSE / AUTHORS
```

## 三个核心设计

**1. 数据是 Python 模块，不是 JSON。**
能写注释、能用 `r"..."`（LaTeX 反斜杠不会被吃掉）、能用正则批量清洗、能分批判写便于回滚。
三个固定导出名：`QS`（题目）/ `KPS`（知识点）/ `TERMS`（名词）。

**2. 折叠必须是"真不渲染"。**
答案 HTML 只在第一次点开时生成。否则 500 题会变成 60 万 DOM 节点、10 万公式、切视图 4 秒。
搭配"一次 30 题 + IntersectionObserver 续加载"，首屏稳定在 7k 节点量级。

**3. 答案必须自己算。**
答案卷也会错——本项目的参照案例里累计修正 12 处（"唯一解"实为无穷多解、特征向量抄错一列、
分块逆右上块错……）。所以：数值题用精确算术复算，与答案卷冲突时以数学为准，并在题解与
README 的「答案修正表」里写明依据。**绝不编造**：题干缺失就记进「已知缺口」。

## 署名政策（重要）

本工具**不会给使用者的产物打上作者的标签**：

| 对象 | 署名 |
| --- | --- |
| 产物顶栏徽标、页脚、`<title>`、`<meta name="author">` | **你的名字**（`config.json` 的 `author`） |
| 产物「关于本文件」页的 MIT 全文 | `Copyright (c) <年份> <你的名字>` |
| 产物 HTML 头部注释 | 一行不可见的来源说明：`SPDX-FileCopyrightText: 2026 Zefyro-N (Review-Compiler 模板与构建器, MIT)` |
| `author` 留空 | 产物显示「未署名」，顶栏徽标自动隐藏；不会替你写别人的名字 |

之所以保留那一行不可见的工具来源说明，是因为产物内嵌了模板与 KaTeX（MIT 要求保留版权声明）；
它在 HTML 注释里，用户界面上看不到。**你的题库，署名就是你。**

## 安装为 Pi skill

```powershell
powershell -ExecutionPolicy Bypass -File tools\install_skill.ps1
# 默认装到 D:\PI\agent\pi-hermes-memory\skills\review-compiler（旧版自动备份）
```

装好后在会话里说「帮我把物理历年卷做成题库」「像上次线性代数题库那样做」即可命中。

## 适用与不适用

**适用**：理工科带公式的学科（数学 / 物理 / 概率 / 电路 / 化学 / 信号…）、需要"逐题详解 + 考点索引"的复习场景、需要离线分发的题库。

**不适用**：需要后端 / 多账号 / 在线同步；主观题自动判分；纯背诵型无公式的资料（那种用带自测的题库壳更合适）。

**已知限制**：数据存浏览器 `localStorage`（收藏、成绩不随文件分发）；`file://` 下部分手机浏览器需手动选择"用浏览器打开"；产物体积与题量线性相关（500 题约 1.3 MB）。

## 许可与第三方

- 本仓库代码与文档：[MIT](LICENSE)，`Copyright (c) 2026 Zefyro-N`。
- 内嵌 [KaTeX](https://katex.org) v0.16.11：MIT，版权归 Khan Academy 及贡献者。
- `examples/线性代数/` 的题目整理与详解由 Zefyro-N 完成；原试卷版权归出题方，仅作个人复习整理与格式示例。

## 贡献

欢迎提 issue：尤其是**新的科目适配问题**（单位、图示、化学式、代码块）与**新的踩坑**。
提交 PR 时请保持三条红线：折叠不预渲染、答案必须复核、缺失不编造。

```bash
python skill/assets/build.py examples/线性代数      # 必须仍能构建出 538 题
python skill/assets/audit.py examples/线性代数/Release/线性代数题库.html
```
