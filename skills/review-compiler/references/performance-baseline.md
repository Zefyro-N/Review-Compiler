# 性能基线与复测方法

数据来源：线性代数题库（538 题 / 176 道大题），Chrome 1440×900，`file://` 直开，无网络。
环境：Windows 11 + Chrome（headless=new），Node 侧通过 CDP 取值。

## 1. 改造前后（同一台机器、同一份数据）

| 指标 | 改造前 | 改造后 | 变化 |
| --- | --- | --- | --- |
| 首屏 DOM 节点 | 612,512 | **7,077** | −98.8% |
| 首屏 KaTeX 渲染 | 10,525 | **137** | −98.7% |
| 首屏 HTML 文本量 | 23 MB | **≈1.3 MB** | −94% |
| 全部 → 知识点 → 回全部 | 4,531 ms | **≈70 ms** | −98% |
| 点开一张卡 | 271 ms | **≈22 ms** | −92% |
| 连续展开 20 张卡 | — | 238 ms | — |
| 一键展开全部 | 8,488 ms | 功能已删除 | — |
| 顶栏常驻高度 | 154–188 px | **88–90 px** | −50% |
| 首屏可交互（DCL） | — | 302 ms | — |

## 2. 三个根因与对应改法

| 根因 | 表现 | 改法 |
| --- | --- | --- |
| 折叠是"视觉折叠"：538 题的答案 HTML 与公式在首屏就全部生成 | 61 万节点、1 万个 KaTeX | `.acc` 留空，首次点开才 `accBody()` + `tex()`，打 `data-built` |
| 每次切视图整页重建，无缓存 | 切一次 4.5 s | 列表 30 题一批 + `IntersectionObserver`；公式按串缓存 |
| 全局展开按钮把全库重渲 | 8.5 s 白屏 | 删除按钮，改为「上一题/下一题」 |

## 3. 复测步骤（改模板后必做）

```powershell
# 1) 编译
python skills/review-compiler/assets/build.py <科目目录>

# 2) 静态审计（顺带报体积与字体数）
python skills/review-compiler/assets/audit.py <科目目录>/Release/<slug>.html

# 3) 浏览器审计（跑 audit_in_page.js，会输出 domNodes / firstPaintCards / katexErrors）
"C:/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu `
  --remote-debugging-port=9222 --user-data-dir=%TEMP%/cdp1 about:blank
$env:EVALFILE="<skill>/assets/audit_in_page.js"
node "<skill>/assets/shot.js" "file:///<科目目录>/Release/<slug>.html" "$env:TEMP/a.png" 1440 900
Remove-Item Env:EVALFILE
```

## 4. 触发阈值（超过就说明回归了）

| 指标 | 红线 | 说明 |
| --- | --- | --- |
| `domNodes` | > 60,000 | 说明又开始全量渲染了 |
| `firstPaintCards` | > 60 | 说明 `PAGE` 被调大或没用增量 |
| 切视图 | > 300 ms | 说明去掉了缓存或重建了列表 |
| 点开卡片 | > 150 ms | 说明 `tex()` 没按卡片局部渲染 |
| `headerHeight` | > 130 px（手机） | 说明筛选行又换成 chip 条了 |

## 5. 已知的"看起来没用但别删"的优化

- `TXC` 公式缓存：单次收益不明显，但冷启动省 30–50% 渲染时间。
- `fix_dollar()`：会把落单 `$` 删掉。看起来像"改内容"，实际是防止一整段不渲染。
- `math_safe()`：把数学区的 `<` 换成 `\lt`。不换的话 `innerHTML` 会把 `<n` 当标签，后面整段消失——这是"公式没渲染"最常见的真因。
- `localStorage` 里的 `n`（已渲染题量）：恢复滚动位置时先补足卡片，否则滚不到原位置。
