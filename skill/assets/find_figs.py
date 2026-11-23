#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 PDF 中精确提取「配图」区域——按绘图指令定位（物理/电路/几何题通用）

第一版用的是「文字遮罩 + 连通域」，实测在物理卷上失败：
  · 图形标注（O、R、d、q、2R）本身是文字，被遮罩挖掉 → 图被切碎、标注丢失；
  · 线稿墨迹面积远小于外框，面积阈值几乎无法设；
  · 靠「吸收邻近短词」补标注，容易把紧邻的正文行一起吞进来。

本版改为按 PDF **绘图指令**定位：
  · 文字用 Tj/TJ 绘制、不产生路径 → 天然排除，不会混入正文；
  · 路径点（m/l/c/v/y/re）按 CTM 变换到页面坐标后聚类，一个图形即使由多段独立路径
    画出也会合成一簇；
  · **光栅图（/Image XObject）直接取其 CTM 变换后的精确矩形**——这是最可靠的情形，
    图里本来就含全部标注，所以不再吸收任何页面文字；
  · 只有矢量簇才把紧邻的**孤立短词**（图形标注）并入框。

实测（2021-2022 物理甲卷，2 页）：16 张配图全部框准，标注一个不缺，无正文混入
（个别图里残留的文字碎片在原 PDF 的图片本身里，无法通过裁剪去掉）。

两个必须处理的 PDF 细节：
  1. 页面 /Resources 常是**内联字典**（`/Resources<</XObject<</IM19 19 0 R>>>>`），
     不是 `N 0 R` 引用；且可能挂在 /Parent（/Pages）上需要继承查找。
  2. 内容流可能用 `\r` 作换行（不是 `\n`），并且首行常带 `1 0 0 -1 0 H cm` 的纵向翻转矩阵
     → 必须先正确应用 CTM；y 方向用「与词框重叠最小」来判定，不要硬编码翻转。

用法：
    python3 find_figs.py <pdf> <outdir> [--dpi 220] [--gap 14] [--min-pt 16] [--pad 6]
输出：figs.json（每页每张图的像素框）+ crop/pN_MM.png
"""
import json
import os
import re
import struct
import subprocess
import sys
import zlib

WS = b" \t\r\n\f\x00"
DELIM = WS + b"/[]<>()"

PAINT = {b"S", b"s", b"f", b"F", b"f*", b"B", b"B*", b"b", b"b*"}
PATHOPS = {b"m": 2, b"l": 2, b"c": 6, b"v": 4, b"y": 4, b"re": 4}

# ------------------------------------------------------------------ PDF 基础


def load(path):
    data = open(path, "rb").read()
    objs = {}
    for m in re.finditer(rb"(\d+)\s+0\s+obj\b", data):
        end = data.find(b"endobj", m.end())
        objs[int(m.group(1))] = data[m.end():end]
    return data, objs


def stream_of(objs, num):
    o = objs.get(num, b"")
    m = re.search(rb"stream\r\n|stream\n|stream\r", o)
    if not m:
        return b""
    s = o[m.end():o.rfind(b"endstream")]
    if s.endswith(b"\r\n"):
        s = s[:-2]
    try:
        return zlib.decompress(s)
    except Exception:
        return s


def _balanced_dict(buf, start):
    """buf[start:start+2] == b'<<'，返回配平的整段 dict 字节"""
    depth, i, n = 0, start, len(buf)
    while i < n:
        if buf[i:i + 2] == b"<<":
            depth += 1
            i += 2
            continue
        if buf[i:i + 2] == b">>":
            depth -= 1
            i += 2
            if depth == 0:
                return buf[start:i]
            continue
        i += 1
    return b""


def resource_dict(objs, num):
    """取页面的 /Resources：可能是 (a) 内联 <<...>>  (b) N 0 R  (c) 从 /Parent 继承"""
    cur = num
    for _ in range(8):
        o = objs.get(cur, b"")
        m = re.search(rb"/Resources\s*", o)
        if m:
            j = m.end()
            if o[j:j + 2] == b"<<":
                return _balanced_dict(o, j)
            r = re.match(rb"(\d+)\s+0\s+R", o[j:j + 24])
            if r:
                return objs.get(int(r.group(1)), b"")
        p = re.search(rb"/Parent\s+(\d+)\s+0\s+R", o)
        if not p:
            return b""
        cur = int(p.group(1))
    return b""


def inherited(objs, num, key):
    """仅用于 /MediaBox 这类可继承的简单属性"""
    cur = num
    for _ in range(8):
        o = objs.get(cur, b"")
        m = re.search(key + rb"\s*\[([-\d.\s]+)\]", o)
        if m:
            return [float(x) for x in m.group(1).split()]
        p = re.search(rb"/Parent\s+(\d+)\s+0\s+R", o)
        if not p:
            return None
        cur = int(p.group(1))
    return None


def pdf_pages(objs):
    out = []
    for num, o in objs.items():
        if re.search(rb"/Type\s*/Page\b", o) and not re.search(rb"/Type\s*/Pages\b", o):
            out.append((num, inherited(objs, num, rb"/Resources"), inherited(objs, num, rb"/MediaBox")))
    return sorted(out)


def xobjects(objs, res):
    """res 可以是资源字典的原始字节，也可以是对象号；返回 name -> 信息元组"""
    if isinstance(res, int):
        res = objs.get(res, b"")
    if not res:
        return {}
    m = re.search(rb"/XObject\s*(<<.*?>>)\s*(?:/ExtGState|/Font|/ProcSet|>>|$)", res, re.S)
    if not m:
        m = re.search(rb"/XObject\s*(<<(?:[^<]|<[^<])*?>>)", res, re.S)
    if not m:
        return {}
    inner = m.group(1)
    out = {}
    for mm in re.finditer(rb"/(\w+)\s+(\d+)\s+0\s+R", inner):
        name, onum = mm.group(1).decode(), int(mm.group(2))
        oo = objs.get(onum, b"")
        sub = re.search(rb"/Subtype\s*/(\w+)", oo)
        sub = sub.group(1).decode() if sub else ""
        mat = re.search(rb"/Matrix\s*\[([-\d.\s]+)\]", oo)
        mtx = [float(x) for x in mat.group(1).split()] if mat else [1, 0, 0, 1, 0, 0]
        bb = re.search(rb"/BBox\s*\[([-\d.\s]+)\]", oo)
        out[name] = (onum, sub, mtx,
                     [float(x) for x in bb.group(1).split()] if bb else None,
                     None)
    return out


# ------------------------------------------------------------------ 矩阵
def mul(m, n):
    a, b, c, d, e, f = m
    A, B, C, D, E, F = n
    return [a * A + b * C, a * B + b * D, c * A + d * C, c * B + d * D,
            e * A + f * C + E, e * B + f * D + F]


def apply(m, x, y):
    a, b, c, d, e, f = m
    return (a * x + c * y + e, b * x + d * y + f)


# ------------------------------------------------------------------ 分词
def tokens(b, i=0, n=None):
    n = len(b) if n is None else n
    while i < n:
        c = b[i:i + 1]
        if c in (b" ", b"\t", b"\r", b"\n", b"\f", b"\x00") and len(c) == 1:
            i += 1
            continue
        if c == b"%":
            while i < n and b[i:i + 1] not in (b"\r", b"\n"):
                i += 1
            continue
        if c == b"(":
            depth, i = 1, i + 1
            while i < n and depth:
                ch = b[i:i + 1]
                if ch == b"\\":
                    i += 2
                    continue
                if ch == b"(":
                    depth += 1
                elif ch == b")":
                    depth -= 1
                i += 1
            yield ("str", b"")
            continue
        if c == b"<":
            if b[i + 1:i + 2] == b"<":
                depth, j = 0, i
                while j < n:
                    if b[j:j + 2] == b"<<":
                        depth += 1
                        j += 2
                        continue
                    if b[j:j + 2] == b">>":
                        depth -= 1
                        j += 2
                        if depth == 0:
                            break
                        continue
                    j += 1
                yield ("dict", None)
                i = j
                continue
            j = b.find(b">", i)
            yield ("str", b"")
            i = (j + 1) if j > 0 else n
            continue
        if c in (b"[", b"]"):
            yield ("op", c)
            i += 1
            continue
        if c == b"/":
            j = i + 1
            while j < n and b[j:j + 1] not in DELIM:
                j += 1
            yield ("name", b[i + 1:j])
            i = j
            continue
        j = i
        while j < n and b[j:j + 1] not in DELIM:
            j += 1
        tok = b[i:j]
        i = j
        if not tok:
            i += 1
            continue
        try:
            yield ("num", float(tok))
        except ValueError:
            yield ("op", tok)


# ------------------------------------------------------------------ 扫描
def scan(objs, content, ctm, depth, xs, pts, seen, img_rects=None):
    if depth > 6:
        return
    stack, cur = [], ctm
    ops = []
    path = []
    clipping = False

    def flush(painted):
        nonlocal path, clipping
        if painted and not clipping:
            pts.extend([(x, y, None) for (x, y) in path])
        path = []
        clipping = False

    for kind, val in tokens(content):
        if kind == "num":
            ops.append(val)
            continue
        if kind == "name":
            ops.append(val)
            continue
        if kind != "op":
            continue
        op = val
        if op == b"q":
            stack.append(cur)
        elif op == b"Q":
            cur = stack.pop() if stack else ctm
        elif op == b"cm" and len(ops) >= 6:
            cur = mul([float(x) for x in ops[-6:]], cur)
        elif op == b"Do" and ops:
            name = ops[-1]
            name = name.decode() if isinstance(name, bytes) else ""
            if name in xs:
                onum, sub, mtx, bb, r2 = xs[name]
                if sub == "Image":
                    gid = "img%d" % onum
                    corners = [apply(cur, u, v) for (u, v) in ((0, 0), (1, 0), (0, 1), (1, 1))]
                    for c in corners:
                        pts.append(c + (gid,))
                    if img_rects is not None:
                        xsv = [c[0] for c in corners]
                        ysv = [c[1] for c in corners]
                        img_rects[gid] = [min(xsv), min(ysv), max(xsv), max(ysv)]
                elif sub == "Form" and onum not in seen:
                    seen.add(onum)
                    base = mul(mtx, cur)
                    if bb:
                        gid = "form%d" % onum
                        for (u, v) in ((bb[0], bb[1]), (bb[2], bb[1]), (bb[0], bb[3]), (bb[2], bb[3])):
                            pts.append(apply(base, u, v) + (gid,))
                    scan(objs, stream_of(objs, onum), base, depth + 1,
                         xobjects(objs, r2) if r2 else {}, pts, seen, img_rects)
        elif op in PATHOPS:
            k = PATHOPS[op]
            if len(ops) >= k:
                v = [float(x) for x in ops[-k:]]
                if op in (b"c",):
                    pairs = [(v[0], v[1]), (v[2], v[3]), (v[4], v[5])]
                elif op in (b"v", b"y"):
                    pairs = [(v[0], v[1]), (v[2], v[3])]
                elif op == b"re":
                    x, y, w, h = v
                    pairs = [(x, y), (x + w, y), (x, y + h), (x + w, y + h)]
                else:
                    pairs = [(v[0], v[1])]
                for (x, y) in pairs:
                    path.append(apply(cur, x, y))
        elif op in (b"W", b"W*"):
            clipping = True
        elif op in PAINT:
            flush(True)
        elif op == b"n":
            flush(False)
        ops = []


# ------------------------------------------------------------------ 聚类
def cluster(points, gap):
    if not points:
        return []
    n = len(points)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    # 同一张光栅图/表单的四角先强制并簇（否则四角相距很远，会被拆成 4 个孤点）
    bygid = {}
    for idx, p in enumerate(points):
        g = p[2] if len(p) > 2 else None
        if g:
            bygid.setdefault(g, []).append(idx)
    for idxs in bygid.values():
        for k in range(1, len(idxs)):
            union(idxs[0], idxs[k])

    cell = max(gap, 1.0)
    grid = {}
    for idx, (x, y, *_rest) in enumerate(points):
        grid.setdefault((int(x // cell), int(y // cell)), []).append(idx)
    for (cx, cy), idxs in grid.items():
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                other = grid.get((cx + dx, cy + dy))
                if not other:
                    continue
                for i in idxs:
                    for j in other:
                        if i < j and abs(points[i][0] - points[j][0]) <= gap \
                                and abs(points[i][1] - points[j][1]) <= gap:
                            union(i, j)
    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    out = []
    for idxs in groups.values():
        xs = [points[i][0] for i in idxs]
        ys = [points[i][1] for i in idxs]
        gids = {points[i][2] for i in idxs if len(points[i]) > 2 and points[i][2]}
        out.append([min(xs), min(ys), max(xs), max(ys), len(idxs), gids])
    return out


# ------------------------------------------------------------------ 文字标注
WORD = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)"[^>]*>')


def words_of(pdf):
    xml = subprocess.run(["pdftotext", "-bbox-layout", pdf, "-"],
                         capture_output=True, text=True, check=True).stdout
    return [[[float(m.group(k)) for k in (1, 2, 3, 4)] for m in WORD.finditer(chunk.split("</page>")[0])]
            for chunk in xml.split("<page ")[1:]]


def in_line(w, words, gap=8.0, dy=3.0):
    """该词所在水平带上是否还有别的词（>=3 个 → 属于正文，不该并入配图）"""
    cy = (w[1] + w[3]) / 2
    same = [o for o in words if abs((o[1] + o[3]) / 2 - cy) <= dy]
    if len(same) >= 3:
        return True
    for o in same:
        if o is w:
            continue
        if abs(o[0] - w[2]) < gap or abs(w[0] - o[2]) < gap:
            return True
    return False


def attach(bbox, words, dist=9.0):
    x0, y0, x1, y1 = bbox
    nx0, ny0, nx1, ny1 = bbox
    for w in words:
        if (w[2] - w[0]) > 24:
            continue
        cx, cy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
        if not (x0 - dist <= cx <= x1 + dist and y0 - dist <= cy <= y1 + dist):
            continue
        if in_line(w, words):
            continue
        nx0, ny0 = min(nx0, w[0]), min(ny0, w[1])
        nx1, ny1 = max(nx1, w[2]), max(ny1, w[3])
    return [nx0, ny0, nx1, ny1]


# ------------------------------------------------------------------ 方向判定
def ink_ratio(png, rect):
    """裁剪区域的「墨迹占比」（越大墨越多）"""
    x, y, w, h = [max(0, int(v)) for v in rect]
    if w < 4 or h < 4:
        return 0.0
    r = subprocess.run(["convert", png, "-crop", "%dx%d+%d+%d" % (w, h, x, y), "+repage",
                        "-colorspace", "gray", "-format", "%[fx:1-mean]", "info:"],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def main():
    pdf, outdir = sys.argv[1], sys.argv[2]

    def opt(name, default):
        return float(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default

    dpi = int(opt("--dpi", 220))
    gap = opt("--gap", 14.0)
    min_pt = opt("--min-pt", 16.0)
    pad_pt = opt("--pad", 6.0)
    os.makedirs(outdir, exist_ok=True)

    _, objs = load(pdf)
    pages = pdf_pages(objs)
    resmap = {p[0]: resource_dict(objs, p[0]) for p in pages}
    wp = words_of(pdf)
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", pdf, os.path.join(outdir, "pg")], check=True)
    pngs = sorted([f for f in os.listdir(outdir) if re.fullmatch(r"pg-\d+\.png", f)],
                  key=lambda s: int(re.search(r"pg-(\d+)", s).group(1)))
    pngs = [os.path.abspath(os.path.join(outdir, f)) for f in pngs]
    scale = dpi / 72.0

    result = []
    for idx, (pnum, res, box) in enumerate(pages, 1):
        if idx > len(pngs):
            break
        png = pngs[idx - 1]
        d = open(png, "rb").read()
        pw, ph = struct.unpack(">II", d[16:24])
        page_h = box[3] - box[1] if box else ph / scale
        words = wp[idx - 1] if idx - 1 < len(wp) else []

        o = objs[pnum]
        cm = re.search(rb"/Contents\s+(\d+)\s+0\s+R", o)
        if cm:
            content = stream_of(objs, int(cm.group(1)))
        else:
            arr = re.search(rb"/Contents\s*\[(.*?)\]", o, re.S)
            nums = [int(x) for x in re.findall(rb"(\d+)\s+0\s+R", arr.group(1))] if arr else []
            content = b"\n".join(stream_of(objs, n) for n in nums)

        pts, img_rects = [], {}
        scan(objs, content, [1, 0, 0, 1, 0, 0], 0, xobjects(objs, resmap.get(pnum, b"")),
             pts, set(), img_rects)
        groups = cluster([p for p in pts], gap)

        def rect_overlap(a, b):
            dx = min(a[2], b[2]) - max(a[0], b[0])
            dy = min(a[3], b[3]) - max(a[1], b[1])
            return dx * dy if dx > 0 and dy > 0 else 0.0

        cand = []
        # ① 光栅图：矩形就是 CTM 变换后的精确范围，最可靠，直接用
        for gid, r in img_rects.items():
            if (r[2] - r[0]) < min_pt or (r[3] - r[1]) < min_pt:
                continue
            cand.append([r[0] - 1.5, r[1] - 1.5, r[2] + 1.5, r[3] + 1.5, "img"])
        # ② 矢量簇：若与某张图大幅重叠，说明是同一张图的边框/箭头，丢弃
        for (x0, y0, x1, y1, cnt, gids) in groups:
            if gids:                     # 已经由图矩形覆盖
                continue
            w, h = x1 - x0, y1 - y0
            if w < min_pt or h < min_pt:
                continue
            if w > 480 and h < 5:
                continue
            box0 = [x0, y0, x1, y1]
            skip = False
            for rr in img_rects.values():
                ov = rect_overlap(box0, rr)
                area = (x1 - x0) * (y1 - y0)
                if area > 0 and ov / area > 0.5:
                    skip = True
                    break
            if skip:
                continue
            b = attach(box0, words)
            cand.append([b[0] - pad_pt, b[1] - pad_pt, b[2] + pad_pt, b[3] + pad_pt, "vec"])

        # 判定 y 方向：把候选框放到两种假设下，与「词框」重叠更少的那一种才对
        def overlap_score(flip):
            tot = 0.0
            for c in cand:
                if flip:
                    r = (c[0], page_h - c[3], c[2], page_h - c[1])
                else:
                    r = (c[0], c[1], c[2], c[3])
                for w in words:
                    dx = min(r[2], w[2]) - max(r[0], w[0])
                    dy = min(r[3], w[3]) - max(r[1], w[1])
                    if dx > 0 and dy > 0:
                        tot += dx * dy
            return tot
        s_flip, s_noflip = overlap_score(True), overlap_score(False)
        flip_ok = s_flip < s_noflip

        figs = []
        for c in cand:
            if flip_ok:
                py0 = (page_h - c[3]) * scale
                py1 = (page_h - c[1]) * scale
            else:
                py0 = c[1] * scale
                py1 = c[3] * scale
            x0, x1 = c[0] * scale, c[2] * scale
            px0, px1 = max(0, int(x0)), min(pw, int(x1))
            py0, py1 = max(0, int(py0)), min(ph, int(py1))
            if px1 - px0 < 30 or py1 - py0 < 30:
                continue
            # 宽高都很小的图，多半是行内公式的碎片（本卷选项公式也是图片），不是配图
            if (px1 - px0) < 150 and (py1 - py0) < 150:
                continue
            figs.append({"x": px0, "y": py0, "w": px1 - px0, "h": py1 - py0, "kind": c[4]})
        figs.sort(key=lambda f: (f["y"], f["x"]))
        for k, f in enumerate(figs, 1):
            f["page"] = idx
            f["idx"] = k
            out = os.path.abspath(os.path.join(outdir, "crop", "p%d_%02d.png" % (idx, k)))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            subprocess.run(["convert", png, "-crop", "%dx%d+%d+%d" % (f["w"], f["h"], f["x"], f["y"]),
                            "+repage", out], check=True)
            f["file"] = out
        result.append({"page": idx, "png": png, "size": [pw, ph], "flip": flip_ok, "figs": figs})
        print("第 %d 页：路径点 %d → 簇 %d → 配图 %d（y 翻转=%s）"
              % (idx, len(pts), len(groups), len(figs), flip_ok))

    with open(os.path.join(outdir, "figs.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print("共 %d 张" % sum(len(p["figs"]) for p in result))


if __name__ == "__main__":
    main()
