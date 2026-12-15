# PROJECT · Review-Compiler

> 持久化的项目上下文：这个仓库是什么、为什么这么设计、以后改哪里。
> 面向的读者是「未来的自己 / 未来的 agent」，不是用户文档（用户文档在 `README.md`）。

## 1. 定位与边界

**是什么**：一个"编译器"——把学科复习资料编译成单文件离线题库网页；外加一套可执行的内容标准与验收脚本。

**不是**：不是题库平台（没有后端、没有账号、没有同步）；不是排版工具（不做 Word/PDF 导出）；不处理主观题自动判分。

**边界**：
- 单文件、纯前端、`file://` 可开、无网络请求。
- 数据存 `localStorage`（收藏、成绩），**不随文件分发**。
- 公式一律 KaTeX 离线渲染，字体 base64 内嵌。

## 2. 架构：数据 → 构建 → 单文件

```
config.json ─┐
bank/b*.py ──┤
data_kp.py ──┼─→ build.py ─→ template.html(+KaTeX) ─→ Release/<slug>.html
terms.py ────┤                 ↑
steps_override.json ─┘         └─ 单文件：DATA 注入 + 20 个 woff2 base64
```

**为什么用 Python 模块当数据源**（而不是 JSON/CSV）：
- 能写注释、能 `r"..."`（LaTeX 反斜杠不会被吃）、能用正则批量清洗、能一题多行排版便于 diff。
- 分 `b1..b18` 多文件 → 子代理并行产出、出错只回滚一批。

**为什么模板与构建器分离**：模板负责 UI（可单独迭代外观），构建器负责数据规范（id、`$` 修复、聚类、字体内嵌）。科目可以只覆盖 `template.html` 换肤。

**为什么有 `steps_override.json`**：批量补详解时不想重写 `b*.py`（会丢上下文、diff 噪音大）。覆盖层按 id 生效，优先级最高。

## 3. 关键设计决策（附理由）

| 决策 | 理由 / 代价 |
| --- | --- |
| 折叠卡不预生成答案 HTML | 500 题预生成 → 60 万节点、10.5k 公式、切视图 4.5s。改为 `accBody()` 懒生成，实测 6.8k 节点、0.14k 公式、70ms（见 `skills/review-compiler/references/performance-baseline.md`） |
| 列表 30 题一批 + IntersectionObserver | 一次全渲染会阻塞首屏；分页按钮打断阅读 |
| 删掉「一键展开全部」 | 相当于全库重渲（8.5s），且与懒渲染哲学冲突。改为逐题展开 + 上一题/下一题 |
| KaTeX `renderToString` 结果做 Map 缓存 | 矩阵/转置这类公式重复率极高，可省一半渲染时间 |
| 来源筛选用原生 `<select>` | 隐藏滚动条的横向 chip 条在桌面鼠标滑不动（真实踩坑），别再用 |
| 不做搜索 | 用户明确要求；用「来源/题型/知识点/名词」四个入口替代 |
| 不做自动判分 | 数学大题无法判分；改为自填分数 + 历史记录 |
| 同型题用 bigram Jaccard 0.62 聚类 | 无需人工标注就能得到「同型 N 次 / 出现年份」，用于考频统计 |
| 答案以复算为准，不以答案卷为准 | 实测答案卷会错（12 处），见 `skills/review-compiler/references/case-线性代数.md` |

## 4. 数据契约

见 `skills/review-compiler/assets/schema.md`（字段逐条）。三个模块名固定：`QS` / `KPS` / `TERMS`。

## 5. 性能基线（改模板/构建器后必须复测）

| 指标 | 基线 | 测量方式 |
| --- | --- | --- |
| 首屏 DOM 节点 | ≈ 7,000 | `audit_in_page.js` → `domNodes` |
| 首屏卡片数 | 30 | `firstPaintCards` |
| 首屏 KaTeX 渲染 | ≈ 140 | 同脚本 |
| 切视图（全部↔知识点） | < 150 ms | `performance.now()` 前后夹 |
| 点开一张卡 | < 50 ms | 同上 |
| 顶栏高度 | 桌面 90 / 手机 88 | `headerHeight` |
| 单文件体积 | ≤ 2 MB（500 题量级） | `audit.py` |

## 6. 已知取舍与坑

- 顶栏在窄屏会换成两行（品牌行 + 筛选行），高度 88px；再压就会挤掉筛选控件。
- 手机端导航是固定底栏（5 项），桌面端是顶栏内联（同一套 DOM，靠 media query 切换）。
- `file://` 下 Chrome 的 `localStorage` 在同源文件间共享，但换浏览器/换机器就没了——这是特性，不是 bug。
- 大题的「上一题/下一题」依赖 `state.arr`（当前筛选结果）；组卷视图要把 `state.arr` 指向当前卷，否则会跳回题库。
- 模板里所有文本都走 `esc()`，因此 `terms.d` 不能写 HTML；需要富文本只有 `kp.body` 与 `steps`。

## 7. 以后要改，改哪里

| 想改 | 位置 |
| --- | --- |
| 外观/配色/字号 | `skills/review-compiler/assets/template.html` 的 `:root` 与 CSS 段 |
| 卡片结构、面板内容 | `template.html` 的 `card()` / `accBody()` |
| id 规则、聚类阈值、`$` 修复 | `skills/review-compiler/assets/build.py` |
| 新增校验项 | `skills/review-compiler/assets/audit.py`（静态）/ `audit_in_page.js`（浏览器） |
| 内容标准（详解长度、结构） | `skills/review-compiler/SKILL.md` 第 5 节 + `skills/review-compiler/references/content-standard.md` |
| 换科目 | 不需要改代码，只写 `config.json` + 数据 |

## 8. 验证状态（最近一次）

- `examples/线性代数` 用通用构建器重建：538 题 / 36 知识点 / 85 名词 / 89 同型族 / 20 字体 / 1.33 MB，与原始专用构建器输出一致。
- `audit.py`：外部资源 0，`$` 无落单，无缺答案/缺详解，0 重复 id。
- 浏览器审计：`dollarLeft=0`、`katexErrors=0`、`fontsLoaded=20`、5 个视图均非空、`domNodes=6829`、`firstPaintCards=30`、`headerHeight=90`、签名两处均存在。

## 关键决策记录（1.0.5 – 1.1.1）

| 版本 | 决策 | 原因 |
| --- | --- | --- |
| 1.0.6 | 章节胶囊条 `overflow-x:auto` → `flex-wrap:wrap` | 隐藏滚动条会让窄屏上的后几个章节「凭空消失」，用户以为没做 |
| 1.0.7 | 窄屏导航从 `position:fixed` 底栏改为**流内吸顶标签条** | 部分国产浏览器把工具栏算进布局视口，fixed 元素落到可视区外，点击无响应（真机复现） |
| 1.0.8 | 公式表/知识点/讲义统一 `incRender`（滚到底再加载） | 一次性渲染上百条公式在手机上卡顿甚至白屏 |
| 1.0.9 | 增量渲染后必须显式 `tex()` 正文容器 | 重构时漏掉会导致知识点正文的 `$…$` 原样显示；教训：只查 `katex-error==0` 发现不了「压根没渲染」 |
| 1.1.0 | 自测能力（`key` + 作答区 + 进度 + 重做） | 用户要「做完能对答案」；设计成可选字段，没 `key` 自动退化为看答案 |
| 1.1.1 | 自测改为**按科目 `config.quiz` 开关、默认关闭**，作答区替代静态选项 | 全局生效属于画蛇添足；且静态选项与作答区并存会「选项显示两遍」 |

## 验证哲学

三层门禁缺一不可：**结构 → 编译 → 页面**。只做前两层会漏掉渲染问题（如公式没渲染），只做页面会漏掉语义问题（如答案键写错）。
`assets/verify.py` 把前两层合成一条命令，`audit.py` + CDP 脚本负责第三层。
