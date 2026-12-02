# -*- coding: utf-8 -*-
"""Vector figures 19-1 to 19-4 for ABOK Topic 19, Reliability (William Goble).

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 236-240.  The four printed figures are redrawn as clean SVG vector
art with bilingual VI/EN labels; no raster images are used.  Every callable
returns the standard five-tuple through ``vfig._fig()``.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GOLD, GREEN, GREY, INK, PAPER, _arrow, _circle,
                  _curve, _defs, _f, _fig, _line, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f()
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


def T(x, y, s, size=8, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _vlabel(x, y, s, size=7.4, color=GREY):
    """Rotated ordinate title."""
    return ('<text x="%s" y="%s" text-anchor="middle" transform="rotate(-90 %s %s)" '
            'style="font:%spx Inter,Helvetica,sans-serif;fill:%s">%s</text>'
            % (_f(x), _f(y), _f(x), _f(y), size, color, esc(s)))


def _arc(x1, y1, cx, cy, x2, y2, color=INK, sw=1.5):
    """Quadratic state-transition arc with an arrowhead at the destination."""
    return ('<path d="M%s %s Q%s %s %s %s" fill="none" stroke="%s" '
            'stroke-width="%s" marker-end="url(#a6)"/>'
            % (_f(x1), _f(y1), _f(cx), _f(cy), _f(x2), _f(y2), color, sw))


def _finish(h, body, cap_vi, cap_en, aria_vi, aria_en):
    return _fig(svg(680, h, "".join(body), esc(aria_vi + " — " + aria_en)),
                cap_vi, cap_en, aria_vi, aria_en)


# ------------------------------------------------------------------ 19-1
@_reg
def fig_f191():
    """Figure 19-1 · Example Reliability Plots."""
    o = [_defs()]
    o.append(T(340, 18,
               "Độ tin cậy / Reliability — Bốn dạng đường cong suy giảm / Four decaying curves",
               9.2, color=INK, weight="600"))

    x0, y0, W, H = 140, 58, 420, 262
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        py = y0 + H - v * H
        o.append(_line(x0, py, x0 + W, py, sw=0.7, dash="2 3", color="#9a9a9a"))
        o.append(T(x0 - 7, py + 2.5, "%g" % v, 6.8, anchor="end", color=GREY))

    o.append(_arrow(x0, y0 + H, x0 + W + 18, y0 + H, sw=1.1))
    o.append(_arrow(x0, y0 + H, x0, y0 - 10, sw=1.1))
    o.append(T(x0 + 4, y0 - 16, "Probability / Xác suất", 7.8,
               anchor="start", color=GREY))
    o.append(T(x0 + W / 2.0, 344, "Time Interval / Khoảng thời gian", 8,
               color=GREY))

    e9 = math.exp(-9.0)
    e4 = math.exp(-4.0)

    def steep(t):
        return (math.exp(-9.0 * t) - e9) / (1.0 - e9)

    def medium(t):
        return (math.exp(-4.0 * t) - e4) / (1.0 - e4)

    def linear(t):
        return 1.0 - t

    def sshape(t):
        if t > 0.999:
            return 0.0
        return 1.0 / (1.0 + math.exp(12.0 * (t - 0.86)))

    for fn, color in ((steep, BLUE), (medium, INK),
                      (linear, GREEN), (sshape, GOLD)):
        o.append(_curve(fn, x0, y0, W, H, n=161, color=color, sw=1.8))

    legend = [
        (x0 + 20, 374, BLUE, "Giảm nhanh / Steep"),
        (x0 + 230, 374, INK, "Giảm trung bình / Medium"),
        (x0 + 20, 394, GREEN, "Gần tuyến tính / Near-linear"),
        (x0 + 230, 394, GOLD, "Cong chữ S / S-shaped"),
    ]
    for lx, ly, col, lab in legend:
        o.append(_line(lx, ly - 3, lx + 16, ly - 3, sw=2, color=col))
        o.append(T(lx + 22, ly, lab, 7.6, anchor="start", color=INK))

    return _finish(
        410, o,
        "Hình 19-1 · Ví dụ về các đồ thị độ tin cậy",
        "Figure 19-1 · Example Reliability Plots",
        "Bốn đường cong giảm dần từ xác suất 1 xuống 0 theo khoảng thời gian, gồm giảm nhanh, giảm trung bình, gần tuyến tính và cong chữ S",
        "Four decreasing reliability curves from probability 1 down to 0 over time, showing steep, medium, near-linear and S-shaped decays")


# ------------------------------------------------------------------ 19-2
@_reg
def fig_f192():
    """Figure 19-2 · Reliability Plot Using Constant Probability of Failure."""
    o = [_defs()]
    o.append(T(340, 14, "Xác suất thành công / Probability of Success — Xác suất hỏng không đổi",
               9.2, weight="600"))
    o.append(_rect(60, 24, 560, 308, fill=PAPER, sw=1.0))
    o.append(T(340, 42, "Xác suất thành công / Probability of Success", 9,
               weight="600"))

    x0, y0, W, H = 125, 62, 455, 214
    for i in range(11):
        v = i / 10.0
        py = y0 + H - v * H
        o.append(_line(x0, py, x0 + W, py, sw=0.6, color="#d8d8d8"))
        o.append(T(x0 - 6, py + 2.4, "%g" % v, 6.6, anchor="end", color=GREY))
    o.append(_line(x0, y0, x0, y0 + H, sw=1.0))
    o.append(_line(x0, y0 + H, x0 + W, y0 + H, sw=1.0))
    o.append(_vlabel(x0 - 34, y0 + H / 2.0, "Probability / Xác suất", 7.4))

    n = 50
    bw = W / n
    for i in range(n):
        t = i * 100.0
        bh = (0.999 ** t) * H
        o.append(_rect(x0 + i * bw + 0.8, y0 + H - bh, bw - 1.8, bh,
                       fill="#dbe4f0", sw=0.6, stroke=BLUE))

    o.append(_txt(x0 + W - 6, y0 + 13, "P(t) = 0.999<sup>t</sup>", 7.4,
                  anchor="end", color=BLUE))

    for t in (1000, 2000, 3000, 4000, 5000):
        px = x0 + t / 5000.0 * W
        o.append(_line(px, y0 + H, px, y0 + H + 3.5, sw=0.8))
        o.append(T(px, y0 + H + 14, str(t), 6.8, color=INK))
    o.append(T(x0 + W, y0 + H + 28, "Hours / Giờ", 6.8,
               anchor="end", color=GREY))
    o.append(T(x0 + W / 2.0, 322, "Time Interval / Khoảng thời gian", 7.8,
               color=GREY))

    return _finish(
        346, o,
        "Hình 19-2 · Đồ thị độ tin cậy dùng xác suất hỏng không đổi",
        "Figure 19-2 · Reliability Plot Using Constant Probability of Failure",
        "Biểu đồ cột suy giảm theo 0.999 mũ t, trục xác suất từ 0 đến 1 và các mốc thời gian 1000 đến 5000 giờ",
        "Bar chart of decaying 0.999 to the power t bars, probability axis from 0 to 1 and time marks from 1000 to 5000 hours")


# ------------------------------------------------------------------ 19-3
@_reg
def fig_f193():
    """Figure 19-3 · Reliability/Unreliability Function for a Constant Failure Rate."""
    o = [_defs()]
    o.append(T(340, 14,
               "Hàm độ tin cậy và độ không tin cậy / Reliability and Unreliability — λ = 0.001 /giờ",
               9, weight="600"))
    o.append(_rect(60, 24, 560, 308, fill=PAPER, sw=1.0))

    x0, y0, W, H = 125, 62, 455, 214
    o.append(_rect(x0, y0, W, H, fill="#f0f0f0", sw=0))
    for i in range(11):
        v = i / 10.0
        py = y0 + H - v * H
        o.append(_line(x0, py, x0 + W, py, sw=0.6, color="#cccccc"))
        o.append(T(x0 - 6, py + 2.4, "%g" % v, 6.6, anchor="end", color=GREY))
    o.append(_line(x0, y0, x0, y0 + H, sw=1.0))
    o.append(_line(x0, y0 + H, x0 + W, y0 + H, sw=1.0))
    o.append(_vlabel(x0 - 34, y0 + H / 2.0, "Probability / Xác suất", 7.4))

    n = 50
    bw = W / n
    for i in range(n):
        t = i * 100.0
        bh = math.exp(-0.001 * t) * H
        o.append(_rect(x0 + i * bw + 0.8, y0 + H - bh, bw - 1.8, bh,
                       fill="#dbe4f0", sw=0.5, stroke=BLUE))

    o.append(_curve(lambda t: 1.0 - math.exp(-0.001 * t), x0, y0, W, H,
                    n=161, xr=(0.0, 5000.0), color=BLUE, sw=2.2, dash="1 3"))
    o.append(T(x0 + 0.34 * W, y0 + 0.14 * H, "F(t)", 10.5, weight="600"))
    o.append(T(x0 + 0.36 * W, y0 + 0.80 * H, "R(t)", 10.5, weight="600"))
    o.append(T(x0 + W, y0 + H + 14, "λ = 0.001 /giờ · /hour", 6.8,
               anchor="end", color=GREY))
    o.append(T(x0 + W / 2.0, 322,
               "Operating Time Interval / Khoảng thời gian vận hành", 7.6,
               color=GREY))

    return _finish(
        346, o,
        "Hình 19-3 · Hàm độ tin cậy và độ không tin cậy với tỷ lệ hỏng không đổi",
        "Figure 19-3 · Reliability/Unreliability Function for a Constant Failure Rate",
        "Đường F(t) tăng dần và các cột R(t) giảm dần cho tỷ lệ hỏng không đổi 0.001 mỗi giờ",
        "Rising F(t) curve and falling R(t) bars for a constant failure rate of 0.001 per hour")


# ------------------------------------------------------------------ 19-4
@_reg
def fig_f194():
    """Figure 19-4 · Markov Model for Single Component and Single Failure Mode."""
    o = [_defs()]
    o.append(T(340, 18,
               "Mô hình Markov / Markov Model — Linh kiện đơn, chế độ hỏng đơn",
               9.4, weight="600"))

    okx, oky, fx, fy, r = 214, 152, 430, 152, 48
    o.append(_circle(okx, oky, r, fill="#eef3fb", sw=1.3))
    o.append(_circle(fx, fy, r, fill="#f6e6c8", sw=1.3))

    o.append(_arc(okx + 26, oky - 40, 322, 26, fx - 26, fy - 40))
    o.append(_arc(fx - 26, fy + 40, 322, 278, okx + 26, oky + 40))

    o.append(T(okx, oky + 3, "Tốt / OK", 9.4, weight="600"))
    o.append(T(fx, fy + 3, "Hỏng / Fail", 9, weight="600"))

    o.append(T(322, 42, "Tỷ lệ hỏng / Failure rate", 6.8, color=GREY))
    o.append(T(322, 60, "λ", 15, weight="600"))
    o.append(T(322, 214, "µ", 15, weight="600"))
    o.append(T(322, 250, "Tỷ lệ phục hồi / Restore rate", 6.8, color=GREY))

    o.append(T(540, 104, "Thông số / Parameters", 7.4,
               anchor="start", color=GREY))
    o.append(T(540, 132, "MTTF = 1/λ", 11, anchor="start", weight="600"))
    o.append(T(540, 150, "Thời gian đến hỏng", 6.8, anchor="start", color=GREY))
    o.append(T(540, 163, "Mean time to failure", 6.6, anchor="start", color=GREY))
    o.append(T(540, 194, "MTTR = 1/µ", 11, anchor="start", weight="600"))
    o.append(T(540, 212, "Thời gian đến phục hồi", 6.8,
               anchor="start", color=GREY))
    o.append(T(540, 225, "Mean time to repair", 6.6, anchor="start", color=GREY))

    o.append(T(340, 282, "Tỷ lệ phục hồi không đổi / Constant Restore Rate",
               8.6, weight="600"))

    return _finish(
        306, o,
        "Hình 19-4 · Mô hình Markov cho một linh kiện và một chế độ hỏng",
        "Figure 19-4 · Markov Model for Single Component and Single Failure Mode",
        "Hai vòng tròn OK và Fail nối bởi mũi tên λ ở phía trên và µ ở phía dưới, với MTTF = 1/λ và MTTR = 1/µ",
        "Two circles OK and Fail joined by an upper lambda arrow and a lower mu arrow, with MTTF = 1/lambda and MTTR = 1/mu")
