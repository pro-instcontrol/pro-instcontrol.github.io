# -*- coding: utf-8 -*-
"""Vector figure for Hydrocarbon Processing Handbook, Unit 9 (PDF p. 83).

One simplified vector redrawing of the printed NIR gasoline-pool score map.
The public function returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (GREEN, GREY, INK, RED, _circle, _defs, _f, _fig,
                  _line, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


# ---------------------------------------------------------------- helpers
L, R, T, B = 86.0, 554.0, 70.0, 326.0
XT = ["-.087", ".615", "1.287", "1.980", "2.662", "3.344"]
YT = ["-0.06753", "-0.41148", "-0.89048", "-1.36949", "-1.84850", "-2.32751"]


def _gx(c):
    return L + c * (R - L) / 5.0


def _gy(r):
    return T + r * (B - T) / 5.0


def _rng(seed):
    """Small deterministic generator so the scatter is stable across runs."""
    st = [seed]

    def nxt():
        st[0] = (1103515245 * st[0] + 12345) & 0x7fffffff
        return st[0] / float(0x7fffffff)

    return nxt


def _cluster(o, cx, cy, sx, sy, n, seed, color=GREEN):
    """A dashed region boundary plus a thinned cluster of sample dots."""
    rnd = _rng(seed)
    pts = []
    for _ in range(n):
        fx = (rnd() + rnd() + rnd() - 1.5) / 1.5
        fy = (rnd() + rnd() + rnd() - 1.5) / 1.5
        pts.append((_gx(cx + fx * sx), _gy(cy + fy * sy)))
    xs = [q[0] for q in pts]
    ys = [q[1] for q in pts]
    o.append(_rect(min(xs) - 5, min(ys) - 4, max(xs) - min(xs) + 10,
                   max(ys) - min(ys) + 8, fill="none", sw=0.7,
                   dash="3 2", stroke="#9aa9b8"))
    for px, py in pts:
        o.append(_circle(px, py, 1.7, fill=color, sw=0, color=color))


# ------------------------------------------------------------------ 9.1
@_reg
def fig_f091():
    """Figure 9.1 - simplified NIR pool map (KARO vs KISO, coloured by MON)."""
    w, h = 680, 430
    o = [_defs()]
    o.append(_rect(8, 8, 664, 414, fill="#fbfaf7", sw=1.1, stroke="#b9c8d2"))
    o.append(_txt(340, 32, esc("GASOLINE POOL MANAGEMENT — NIR POOL MAP"),
                  11.2, color=INK, weight="600"))
    o.append(_txt(340, 48,
                  esc("Simplified score plot: KARO (horizontal) versus KISO (vertical)"),
                  7.4, color=GREY))

    # grid, ticks and plot frame
    for i in range(6):
        x = _gx(i)
        y = _gy(i)
        o.append(_line(x, T, x, B, sw=0.6, color="#c9d2da", dash="3 3"))
        o.append(_line(L, y, R, y, sw=0.6, color="#c9d2da", dash="3 3"))
        o.append(_line(x, B, x, B + 4, sw=0.8))
        o.append(_txt(x, B + 15, esc(XT[i]), 6.6, color=GREY))
        o.append(_line(L - 4, y, L, y, sw=0.8))
        o.append(_txt(L - 7, y + 2.4, esc(YT[i]), 6.6, color=GREY, anchor="end"))
    o.append(_rect(L, T, R - L, B - T, fill="none", sw=1.0, stroke=INK))
    o.append(_txt((L + R) / 2, B + 36, esc("KARO"), 8.2, color=INK, weight="600"))
    cy = (T + B) / 2
    o.append('<text x="26" y="%s" text-anchor="middle" '
             'style="font:8.2px Inter,Helvetica,sans-serif;fill:%s;font-weight:600" '
             'transform="rotate(-90 26 %s)">%s</text>'
             % (_f(cy), INK, _f(cy), esc("KISO")))

    # blend-stream regions: (column, row, spread-x, spread-y, dots, seed)
    specs = [
        (1.45, 2.05, 0.62, 0.55, 26, 11),   # alkylate
        (2.35, 1.60, 0.34, 0.40, 20, 23),   # reformate
        (4.30, 1.90, 0.62, 0.34, 22, 37),   # pyrolysis gasoline
        (0.78, 2.55, 0.30, 0.35, 12, 41),   # FCC
        (0.52, 3.40, 0.22, 0.28, 10, 53),   # isomerate
        (0.78, 3.92, 0.26, 0.18, 9, 67),    # HC gasoline
        (0.62, 4.42, 0.20, 0.16, 8, 71),    # benzene raffinate
        (0.32, 4.85, 0.22, 0.12, 9, 83),    # straight-run gasoline
    ]
    for cx, ry, sx, sy, n, seed in specs:
        _cluster(o, cx, ry, sx, sy, n, seed)
    o.append(_circle(_gx(0.30), _gy(4.93), 2.0, fill="#d98b2b",
                     sw=0, color="#d98b2b"))
    o.append(_circle(_gx(0.42), _gy(4.96), 2.2, fill=RED, sw=0, color=RED))

    for c, r, lab, anchor in (
            (1.45, 1.42, "Alkylate", "middle"),
            (2.35, 1.12, "Reformate", "middle"),
            (4.30, 1.42, "Pyrolysis gasoline", "middle"),
            (0.44, 2.52, "FCC", "end"),
            (0.82, 3.35, "Isomerate", "start"),
            (1.12, 3.88, "HC gasoline", "start"),
            (0.95, 4.38, "Benzene raffinate", "start"),
            (0.65, 4.80, "Straight run gasoline", "start")):
        o.append(_txt(_gx(c), _gy(r), esc(lab), 7.0, color=INK,
                      anchor=anchor, weight="600"))

    # MON colour bar (monotone legend for the plotted samples)
    cb = 568.0
    o.append('<defs><linearGradient id="mon9" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#2f4b8f"/>'
             '<stop offset="0.28" stop-color="#2e7d4f"/>'
             '<stop offset="0.62" stop-color="#d9a52b"/>'
             '<stop offset="1" stop-color="#b03a2e"/>'
             '</linearGradient></defs>')
    o.append('<rect x="%s" y="%s" width="16" height="%s" fill="url(#mon9)" '
             'stroke="%s" stroke-width="0.8"/>'
             % (_f(cb), _f(T), _f(B - T), "#9aa9b8"))
    o.append(_txt(cb + 8, T - 8, esc("MON"), 7.6, color=INK, weight="600"))
    o.append(_txt(cb + 20, T + 3, esc("93.1"), 6.8, color=GREY, anchor="start"))
    o.append(_txt(cb + 20, B + 2, esc("69.0"), 6.8, color=GREY, anchor="start"))

    o.append(_txt(340, 378,
                  esc("Dots: NIR sample spectra   ·   dashed outlines: blend-stream "
                      "regions   ·   colour: motor octane number"),
                  7.0, color=GREY))
    o.append(_txt(340, 412,
                  esc("Simplified vector redrawing — Hydrocarbon Processing, APCS 2005"),
                  6.8, color=GREY))

    s = svg(w, h, "".join(o),
            esc("Simplified NIR gasoline-pool score map with KARO and KISO axes, "
                "labelled blend-stream regions and a MON colour scale"))
    return _fig(
        s,
        "Hình 9.1 · Sơ đồ phân tán NIR đơn giản hóa của kho xăng: các mẫu được biểu diễn trong tọa độ KARO (hoành) và KISO (tung), với các vùng được gắn nhãn Alkylate, Reformate, FCC, Isomerate, HC gasoline, Benzene raffinate, Straight run gasoline và Pyrolysis gasoline; thang màu bên phải cho biết chỉ số octan động cơ (MON) từ 93,1 đến 69,0. Đây là bản vẽ lại dạng vector, đã đơn giản hóa; các chấm dữ liệu được rút gọn để dễ đọc.",
        "Figure 9.1 · Simplified NIR scatter map of the gasoline pool: sample points plotted in KARO (horizontal) and KISO (vertical) coordinates, with labelled regions for alkylate, reformate, FCC, isomerate, HC gasoline, benzene raffinate, straight-run gasoline and pyrolysis gasoline; the colour bar at right gives motor octane number (MON) from 93.1 to 69.0. This is a simplified vector redrawing; the data points are thinned for legibility.",
        "Sơ đồ phân tán KARO–KISO của kho xăng với các vùng thành phần pha trộn được gắn nhãn và thang màu MON từ 93,1 đến 69,0.",
        "Gasoline-pool KARO–KISO scatter map with labelled blend-stream regions and a MON colour scale from 93.1 to 69.0")
