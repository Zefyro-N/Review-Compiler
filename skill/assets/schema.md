# 数据契约（schema）

构建器只认这三个模块名：`bank/b*.py` 的 `QS`、`data_kp.py` 的 `KPS`、`terms.py` 的 `TERMS`。
全部是普通 Python 列表，**不需要数据库、不需要 JSON 中间层**——这样注释、`r""` 原始字符串、批量生成、正则清洗都能直接用。

---

## 1. 题目 `bank/b*.py`

```python
# -*- coding: utf-8 -*-
QS = [
    {
        "y": "2025-26-2",          # 来源标签：年份-学期，或 "讲义" / "课件"
        "paper": "甲A",            # 卷别；无卷别写 ""
        "t": "big",                # judge / choice / fill / big
        "n": 17,                   # 在原卷中的题号（决定默认 id 与「第 N 题」）
        "stem": r"（12 分）设 …",   # 题干，LaTeX 用 $...$
        "opts": [r"$1$", r"$2$"],  # 选项（仅 choice）；不带 A. 前缀
        "ans": r"$x=1$",           # 答案：唯一正确答案的完整表述
        "steps": r"第 1 步…<br>…**要点**：…",
        "kp": ["eigen-diag"],      # 知识点 id，第一个为主考点
    },
]
```

| 字段 | 必需 | 说明 |
| --- | --- | --- |
| `y` | ✓ | 字符串，参与筛选、分组、考频统计。讲义题用 `"讲义"`，课件题用 `"课件"` |
| `paper` | 建议 | 卷别，显示在题卡左上角 |
| `t` | ✓ | `judge` / `choice` / `fill` / `big`；显示名在 `config.json → types` |
| `n` | ✓ | 题号，整数；决定 id 与「第 N 题」 |
| `stem` | ✓ | 题干，**必须以 `r` 前缀写字符串** |
| `opts` | choice 必填 | 列表；不要写 `A.` 前缀；判断题一般不需要 |
| `ans` | ✓ | 答案；选择题写 `$B$` 或 `B`（构建器按选项文本高亮，不依赖字母） |
| `steps` | ✓ | 详解，见 SKILL 第 5 节；可为空字符串表示「暂无」，但构建器会报 `!!` |
| `kp` | ✓ | 知识点 id 列表，必须存在于 `data_kp.py`，否则构建器替换为第一个知识点 |
| `id` | 自动 | 默认 `年份-卷别-题型首字母+题号`，如 `2016-17-甲A-b4`；重复会被审计抓出 |
| `fam` | 自动 | `{count, years}`，同型题族统计，由聚类生成，不要手写 |
| `tip` | 自动 | 知识点提醒；手写则覆盖自动生成 |
| `stems` | 不用 | 历史字段，忽略 |

**id 覆盖**：如果自动 id 不好看，可以手写 `"id": "自定义-01"`，但**不要含空格与 `/`**（会进 URL 片段与 DOM id）。

### 配图（物理/电路/几何题必读）

**不要用 `pdfimages` 导图**：它只能取到光栅图，矢量图（大量物理示意图是矢量绘制）会整块丢失。

正确做法：把页面渲染成图，按坐标裁切，然后内嵌 base64：

```python
def fig(name):
    import base64, os
    with open(os.path.join(FIGDIR, name + ".png"), "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    return '<p><img src="data:image/png;base64,%s" alt="%s"></p>' % (b64, name)
```

配音用 `assets/find_figs.py` 自动定位：

```bash
python3 find_figs.py <试卷.pdf> <输出目录> --dpi 220
# 输出 figs.json（每页每张图的像素框）+ crop/pN_MM.png
```

- `build.py` 的白名单已含 `img`/`figure`/`figcaption`，`<img>` 不会被转义。
- `template.html` 已有 `.stem img{max-width:100%;height:auto}`，大图不会撑破手机屏。
- 图形内的标注（`O`、`R`、`d`、`q`）本身是文字，会被文字遮罩去掉导致图形被切碎——
  `find_figs.py` 用「吸收孤立短词」的办法补回，两个坑的细节见该文件头部注释。
- 逐张裁剪图一定要**人工过一遍**（拼成一张 contact sheet 一次性看，省时间），
  重点看：标注是否被切掉、是否带进邻行正文、是否被拆成两块。

**find_figs.py 的工作方式（别回退到旧版思路）**：
- 按 PDF **绘图指令**定位（`m/l/c/v/y/re` 路径算子），文字走 `Tj/TJ` 不产生路径 → 天然不混入正文；
- **光栅图（/Image XObject）直接取其 CTM 变换后的精确矩形**，这比任何像素聚类都准，
  而且图里本来就含全部标注，所以**不要再吸收页面文字**；
- 只有矢量簇才吸收「孤立的短单词」作为标注（判定：宽度 ≤24pt 且同一水平带内不超过 3 个词）。

**两个 PDF 坑**：
1. `/Resources` 常是**内联字典**而不是 `N 0 R` 引用，且可能挂在 `/Parent` 上要继承查找；
2. 内容流可能用 `\r` 换行，首行常带 `1 0 0 -1 0 H cm` 的纵向翻转矩阵——
   y 方向要用「与词框重叠最小」来判，别硬编码翻转。

**残余问题**：个别图里会看到文字碎片，那通常是**原 PDF 的图片本身**就带了（作者截图时截进去的），
裁剪无法去掉，也无需处理。

### 代码块（编程题必读）

字符串里用 Markdown 围栏写代码，构建器会自动变成「深色代码块 + 右上角一键复制」：

````
"ans": r"""```python
print(input()[::-1])
```"""
````

- 语言标记写 `python`（也支持 `text` 等，非 python 不高亮只转义）。
- 代码里的 `<` `>` 会先被转义成 `&lt;`/`&gt;`，**不会**被当成 HTML 或数学符号处理。
- 题干里的代码框架同样支持围栏（例如给出待补全的函数签名）。
- 不要自己在代码块里写 HTML 标签；不要再手写 `<pre>`。
- 复制按钮由模板统一渲染，不需要在数据里加任何东西。

---

## 2. 知识点 `data_kp.py`

```python
KPS = [
    {
        "id": "eigen-diag",            # 英文短横线，被题目 kp 引用
        "title": "特征值与对角化",
        "sec": "第四章 相似矩阵",       # 分组，用于「按知识点」页面分栏
        "body": "<p><b>一句话</b>：…</p><p><b>识别信号</b>：…</p>"
                "<p><b>怎么算</b>：…</p><p><b>易错</b>：…</p>",
    },
]
```

- `body` 只允许 `<p> <b> <br> <ul> <ol> <li>` 和 `$...$`；不要内联样式。
- 建议 300–900 字；同一 `sec` 下的知识点会排在一起。
- 每个知识点至少要有 1 道题引用它（构建器会报 `!! 没有题目的知识点`）。

---

## 3. 名词 `terms.py`

```python
TERMS = [
    {
        "t": "极大线性无关组",
        "a": ["极大无关组", "maximal independent set"],   # 别名/英文，参与搜索
        "kp": "max-indep",                                 # 跳转的知识点
        "d": "向量组里个数最多、且线性无关的那一部分。",      # 一句话解释（纯文本）
        "f": r"$r(\alpha_1,\dots,\alpha_s)=r$ 时取 $r$ 个无关向量",
    },
]
```

- `d` 是纯文本（可含 `$...$`），会被 `esc()` 转义后显示，因此**不要在里面写 HTML**。
- `f` 是公式块，允许 `$$...$$`。
- 缺 `terms.py` 时构建器塞一条占位并给出提示。

---

## 4. `config.json`

```json
{
  "title": "大学物理期末题库 · 逐题详解",
  "mark": "物理",
  "slug": "物理题库",
  "author": "Zefyro-N",
  "year": 2026,
  "content": "24 份期末卷 + 讲义例题 + 课件题",
  "types": {"judge": "判断题", "choice": "单选题", "fill": "填空题", "big": "计算与证明"},
  "out": "Release/物理题库.html",
  "katex": "E:/Code/Review-Compiler/skill/assets/katex/dist"
}
```

| 键 | 必需 | 说明 |
| --- | --- | --- |
| `title` | ✓ | 页面标题、`<title>`、顶栏品牌文字 |
| `slug` | ✓ | 默认输出文件名 |
| `mark` | | 左上角方块里的 1–2 个字，默认取 `title` 前两字 |
| `author` / `year` | | 署名与版权年份，默认 `Zefyro-N` / 2026 |
| `content` | | 「关于本文件」里那句来源说明 |
| `types` | | 题型显示名，可覆盖成「单项选择」「证明题」等 |
| `out` | | 输出路径（相对科目目录），默认 `Release/<slug>.html` |
| `katex` | | KaTeX dist 路径；默认用 skill 自带的 `assets/katex/dist` |
| `subtitle` | | 顶栏副标题；默认「N 题 · M 个知识点 · K 个来源」 |

---

## 5. `steps_override.json`（可选）

```json
{
  "2016-17-甲A-b4": "第 1 步（行变换）：…<br>**要点**：…"
}
```

按 id 覆盖 `steps`，用于「批量补详解时不改动原始 `b*.py`」。构建器最后一步应用，优先级最高。

---

## 6. 自定义模板（可选）

把 skill 的 `assets/template.html` 复制到科目目录改名 `template.html` 即可覆盖。模板里必须保留这些占位符：

| 占位符 | 作用 |
| --- | --- |
| `/*KATEX_CSS*/` | 内联 KaTeX 样式（含 base64 字体） |
| `/*KATEX_JS*/` | 内联 KaTeX 脚本 |
| `__DATA__` | 注入 `const DATA = {...}` |
| `__TITLE__` / `__DESC__` / `__MARK__` / `__AUTHOR__` / `__YEAR__` | meta 与品牌文字 |

模板里的 JS 会用到 `DATA.meta.*`（`title`/`subtitle`/`content`/`author`/`year`/`types`）与 `DATA.kp`、`DATA.qs`、`DATA.terms`，改模板时不要改这三个数据源的名字。
