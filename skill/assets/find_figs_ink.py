#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 PDF 页面用「墨迹法」定位配图（find_figs.py 的备选引擎）

与 find_figs.py（按绘图指令 / 光栅图矩形定位）互补：
  - find_figs.py      精确，优先用。图形是「光栅图（Image XObject）」或由少量连续路径画成时效果最好；
                      图形由成百上千条零散路径拼成时会被切碎。
  - find_figs_ink.py  鲁棒，兜底用。思路是「遮住所有文字 -> 剩下的墨迹连通域就是图」；
                      代价是图形内部的标注（O、R、d、q）本身是文字会被挖掉，
                      所以它会把紧邻的「孤立短词」吸收回来（该逻辑在本文件内）。

选择规则（实测）：
  1. 先跑 find_figs.py，数出张数 N1，对照题干里「如图」的出现次数；
  2. 若 N1 明显偏少（图形是矢量细线稿），改跑本脚本；
  3. 两份结果都拼 contact sheet 人工过一遍，选更干净的那份。

用法与 find_figs.py 相同：
    python3 find_figs_ink.py <pdf> <outdir> [--dpi 220]
"""
import json
import os
import re
import subprocess
import sys
import struct

WORD = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)"[^>]*>(.*?)</word>')
PAGE = re.compile(r'<page width="([\d.]+)" height="([\d.]+)">')
GAP = 6         # 碎块合并阈值（像素）
ABSORB = 22     # 吸收标注单词的距离（像素）
PAD = 30        # 最终裁剪留白


def png_size(path):
    d = open(path, 'rb').read()
    return struct.unpack('>II', d[16:24])


def word_boxes(pdf, page_px_w, page_px_h):
    xml = subprocess.run(['pdftotext', '-bbox-layout', pdf, '-'],
                         capture_output=True, text=True, check=True).stdout
    pages = []
    for chunk in xml.split('<page ')[1:]:
        seg = chunk.split('</page>')[0]
        m = PAGE.search('<page ' + seg + '</page>')
        if not m:
            continue
        sx = page_px_w / float(m.group(1))
        sy = page_px_h / float(m.group(2))
        boxes = []
        for mm in WORD.finditer(seg):
            x0, y0, x1, y1 = (float(mm.group(i)) for i in (1, 2, 3, 4))
            boxes.append([x0 * sx, y0 * sy, x1 * sx, y1 * sy])
        pages.append(boxes)
    return pages


def components(png, min_area):
    r = subprocess.run(
        ['convert', png, '-define', 'connected-components:verbose=true',
         '-define', 'connected-components:area-threshold=%d' % min_area,
         '-connected-components', '8', '-auto-level', 'null:'],
        capture_output=True, text=True)
    raw = (r.stdout or '') + (r.stderr or '')
    out = []
    for line in raw.split('\n'):
        m = re.match(r'\s*(\d+):\s+(\d+)x(\d+)\+(\d+)\+(\d+)\s+([\d.]+),([\d.]+)\s+(\d+)', line)
        if m and 'gray(255)' in line:          # 255 = 墨迹（negate 后）
            w, h, x, y = (int(m.group(i)) for i in (2, 3, 4, 5))
            out.append([x, y, x + w, y + h])
    return out


def near(a, b, gap):
    """两个矩形是否邻近（含重叠）"""
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    dx = max(0, max(ax0, bx0) - min(ax1, bx1))
    dy = max(0, max(ay0, by0) - min(ay1, by1))
    return dx <= gap and dy <= gap


def merge(boxes, gap=GAP):
    boxes = [list(b) for b in boxes]
    changed = True
    while changed:
        changed = False
        for i in range(len(boxes)):
            if boxes[i] is None:
                continue
            for j in range(i + 1, len(boxes)):
                if boxes[j] is None:
                    continue
                if near(boxes[i], boxes[j], gap):
                    a, b = boxes[i], boxes[j]
                    boxes[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                    boxes[j] = None
                    changed = True
        boxes = [b for b in boxes if b]
    return boxes


def in_text_line(w, words, gap=16, dy=8):
    """该词左右是否紧挨着别的词（→ 属于正文，而不是图形标注）"""
    cy = (w[1] + w[3]) / 2
    for o in words:
        if o is w:
            continue
        if abs((o[1] + o[3]) / 2 - cy) > dy:
            continue
        if abs(o[0] - w[2]) < gap or abs(w[0] - o[2]) < gap:
            return True
    return False


def absorb(box, words, dist=ABSORB):
    """把紧邻框内的「孤立短词」并入框（图形标注：O、R、d、q、E、2R…）。

    判定：宽度 <= 60px（短）且左右没有紧挨着的词（孤立 → 是标注而非正文）。
    单次、不级联，避免顺着正文一路吞并。
    """
    x0, y0, x1, y1 = box
    ex = (x0 - dist, y0 - dist, x1 + dist, y1 + dist)
    nx0, ny0, nx1, ny1 = x0, y0, x1, y1
    for w in words:
        if (w[2] - w[0]) > 60:
            continue
        cx, cy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
        if not (ex[0] <= cx <= ex[2] and ex[1] <= cy <= ex[3]):
            continue
        if in_text_line(w, words):
            continue
        nx0, ny0 = min(nx0, w[0]), min(ny0, w[1])
        nx1, ny1 = max(nx1, w[2]), max(ny1, w[3])
    return [nx0, ny0, nx1, ny1]


def main():
    pdf, outdir = sys.argv[1], sys.argv[2]
    dpi = int(sys.argv[sys.argv.index('--dpi') + 1]) if '--dpi' in sys.argv else 220
    min_area = int(sys.argv[sys.argv.index('--min-area') + 1]) if '--min-area' in sys.argv else 400
    os.makedirs(outdir, exist_ok=True)

    subprocess.run(['pdftoppm', '-r', str(dpi), '-png', pdf, os.path.join(outdir, 'pg')], check=True)
    pngs = sorted([f for f in os.listdir(outdir) if f.startswith('pg-') and f.endswith('.png')],
                  key=lambda s: int(re.search(r'pg-(\d+)', s).group(1)))
    pngs = [os.path.abspath(os.path.join(outdir, f)) for f in pngs]

    result = []
    for idx, png in enumerate(pngs, 1):
        pw, ph = png_size(png)
        wl = word_boxes(pdf, pw, ph)
        words = wl[idx - 1] if idx - 1 < len(wl) else []

        ink = os.path.join(outdir, '_ink.png')
        subprocess.run(['convert', png, '-colorspace', 'gray', '-threshold', '80%', '-negate', ink], check=True)

        draw = []
        for (x0, y0, x1, y1) in words:
            draw += ['-draw', 'rectangle %d,%d %d,%d' % (max(0, int(x0) - 4), max(0, int(y0) - 4),
                                                         int(x1) + 4, int(y1) + 4)]
        only = os.path.join(outdir, '_nontext.png')
        base = ['convert', ink, '-fill', 'black', '-stroke', 'none']
        subprocess.run(base + (draw if draw else []) + [only], check=True)

        comps = components(only, min_area)
        comps = [c for c in comps if (c[2] - c[0]) >= 40 and (c[3] - c[1]) >= 40]
        comps = merge(comps)

        figs = []
        for c in comps:
            b = absorb(c, words)
            x0, y0, x1, y1 = b
            w, h = x1 - x0, y1 - y0
            if w < 45 or h < 45:
                continue
            if w > pw * 0.9 and h > ph * 0.9:      # 整页框，跳过
                continue
            figs.append({'x': int(x0), 'y': int(y0), 'w': int(w), 'h': int(h), 'page': idx})
        figs.sort(key=lambda f: (f['y'], f['x']))

        os.makedirs(os.path.join(outdir, 'crop'), exist_ok=True)
        for k, f in enumerate(figs, 1):
            x0 = max(0, f['x'] - PAD)
            y0 = max(0, f['y'] - PAD)
            cw = min(pw - x0, f['w'] + 2 * PAD)
            ch = min(ph - y0, f['h'] + 2 * PAD)
            out = os.path.abspath(os.path.join(outdir, 'crop', 'p%d_%02d.png' % (idx, k)))
            subprocess.run(['convert', png, '-crop', '%dx%d+%d+%d' % (cw, ch, x0, y0), '+repage', out], check=True)
            f['file'] = out
            f['idx'] = k
        result.append({'page': idx, 'png': png, 'size': [pw, ph], 'figs': figs})
        print('第 %d 页：%dx%d，配图 %d 张' % (idx, pw, ph, len(figs)))

    out = os.path.join(outdir, 'figs.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    total = sum(len(p['figs']) for p in result)
    print('共 %d 张 → %s' % (total, out))


if __name__ == '__main__':
    main()
