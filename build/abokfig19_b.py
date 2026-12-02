# -*- coding: utf-8 -*-
"""Vector redraws of ABOK Unit 19, Figures 19-5 through 19-8.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
Unit 19 "Reliability" by William Goble (PDF pp. 241-243).

All four curves are clean SVG vector redraws built from vfig primitives;
no raster imagery is used.  Every public function returns the standard
five-tuple ``(svg, caption_vi, caption_en, aria_vi, aria_en)`` via
``vfig._fig()``.  Figure 19-5/19-6/19-7 keep the source's 0-1 grid and
axes; 19-8 keeps the two triangular ramps, the dotted failure curves,
the upper straight approximation and the dashed average line.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREY, INK, _circle, _defs, _f, _fig, _line, _poly,
                  _rect, _txt, svg)

FIGS = {}


def _reg(f):
    """Register each figure result, as in expbfig01.py."""
    FIGS[f.__name__] = f()
    return f


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def T(x, y, s, size=8, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _rot(x, y, s, size=7.6, color=INK):
    """Rotated vertical axis title."""
    return ('<text transform="rotate(-90 %s %s)" x="%s" y="%s" '
            'text-anchor="middle" style="font:%spx Inter,Helvetica,sans-serif;'
            'fill:%s">%s</text>'
            % (_f(x), _f(y), _f(x), _f(y), size, color, esc(s)))


def _frame(x0, y0, w, h):
    """Boxed plot with the source's 0-1 horizontal grid and tick labels."""
    o = [_rect(x0, y0, w, h, fill="#ffffff", sw=1.0, stroke="#666666")]
    for i in range(11):
        v = i / 10.0
        y = y0 + h - v * h
        if 0 < i < 10:
            o.append(_line(x0, y, x0 + w, y, sw=0.55, color="#cfcfcf"))
        o.append(_line(x0 - 3, y, x0, y, sw=0.7, color="#666666"))
        lab = "0" if i == 0 else ("1" if i == 10 else "0.%d" % i)
        o.append(T(x0 - 6, y + 2.3, lab, 6.5, anchor="end", color="#555555"))
    return "".join(o)


def _titles(x0, y0, w, h):
    """Bilingual axis titles, matching the source axis wording."""
    return (T(x0 + w / 2.0, 282,
              "Khoảng thời gian hoạt động / Operating Time Interval",
              7.4, color=INK)
            + _rot(42, y0 + h / 2.0, "Xác suất / Probability", 7.6))


def _series(fn, x0, y0, w, h, n=31, color=INK, r=1.5, sw=1.2, dash=""):
    """Compute a probability curve and draw it with sampled dots."""
    pts = []
    for i in range(n):
        t = i / (n - 1.0)
        pts.append((x0 + t * w, y0 + h - fn(t) * h))
    o = [_poly(pts, sw=sw, color=color, dash=dash)]
    for px, py in pts:
        o.append(_circle(px, py, r, fill=color, sw=0))
    return "".join(o)


def _finish(h, body, vi, en, aria_vi, aria_en):
    return _fig(svg(680, h, "".join(body), esc(aria_vi)),
                vi, en, aria_vi, aria_en)


# ------------------------------------------------------------------ 19-5
@_reg
def fig_f195():
    """Figure 19-5 · Reliability Versus Availability."""
    h = 326
    o = [_defs()]
    o.append(T(340, 20,
               "Độ tin cậy so với khả năng sẵn sàng / Reliability Versus Availability",
               8.8, weight="600"))

    x0, y0, w, ht = 118, 52, 500, 196
    o.append(_frame(x0, y0, w, ht))
    o.append(_titles(x0, y0, w, ht))

    # Availability settles near 0.8; reliability decays toward zero.
    o.append(_series(lambda t: 0.79 + 0.21 * math.exp(-18 * t),
                     x0, y0, w, ht, color=INK))
    o.append(_series(lambda t: math.exp(-3.6 * t),
                     x0, y0, w, ht, color=BLUE))

    ax, ay = x0 + 0.60 * w, y0 + ht - 0.93 * ht
    o.append(T(ax, ay, "A(t)", 9, color=INK, weight="600"))
    o.append(T(ax, ay + 12, "Khả năng sẵn sàng / Availability",
               6.4, color=GREY))
    rx, ry = x0 + 0.43 * w, y0 + ht - 0.36 * ht
    o.append(T(rx, ry, "R(t)", 9, color=BLUE, weight="600"))
    o.append(T(rx, ry + 12, "Độ tin cậy / Reliability", 6.4, color=GREY))

    return _finish(
        h, o,
        "Hình 19-5 · Độ tin cậy so với khả năng sẵn sàng",
        "Figure 19-5 · Reliability Versus Availability",
        "Đồ thị xác suất theo khoảng thời gian hoạt động: A(t) giảm từ 1 rồi ổn định gần 0,8; R(t) suy giảm về 0",
        "Probability versus operating time interval: A(t) drops from 1 and levels near 0.8 while R(t) decays toward zero")


# ------------------------------------------------------------------ 19-6
@_reg
def fig_f196():
    """Figure 19-6 · Unreliability Versus Unavailability."""
    h = 326
    o = [_defs()]
    o.append(T(340, 20,
               "Độ không tin cậy so với tính không sẵn sàng / Unreliability Versus Unavailability",
               8.6, weight="600"))

    x0, y0, w, ht = 118, 52, 500, 196
    o.append(_frame(x0, y0, w, ht))
    o.append(_titles(x0, y0, w, ht))

    # Unreliability climbs toward 0.86; unavailability settles near 0.2.
    o.append(_series(lambda t: 1 - math.exp(-2.0 * t),
                     x0, y0, w, ht, color=BLUE))
    o.append(_series(lambda t: 0.21 * (1 - math.exp(-13 * t)),
                     x0, y0, w, ht, color=INK))

    fx, fy = x0 + 0.55 * w, y0 + ht - 0.56 * ht
    o.append(T(fx, fy, "F(t)", 9, color=BLUE, weight="600"))
    o.append(T(fx, fy + 12, "Độ không tin cậy / Unreliability",
               6.4, color=GREY))
    ux, uy = x0 + 0.56 * w, y0 + ht - 0.31 * ht
    o.append(T(ux, uy, "U(t)", 9, color=INK, weight="600"))
    o.append(T(ux, uy + 12, "Tính không sẵn sàng / Unavailability",
               6.4, color=GREY))

    return _finish(
        h, o,
        "Hình 19-6 · Độ không tin cậy so với tính không sẵn sàng",
        "Figure 19-6 · Unreliability Versus Unavailability",
        "Đồ thị xác suất theo khoảng thời gian hoạt động: F(t) tăng tới khoảng 0,86; U(t) tăng rồi ổn định gần 0,2",
        "Probability versus operating time interval: F(t) rises toward 0.86 while U(t) rises and levels near 0.2")


# ------------------------------------------------------------------ 19-7
@_reg
def fig_f197():
    """Figure 19-7 · Probability of Failure with Periodic Testing."""
    h = 326
    o = [_defs()]
    o.append(T(340, 20,
               "Xác suất hỏng với thử nghiệm định kỳ / Probability of Failure with Periodic Testing",
               8.6, weight="600"))

    x0, y0, w, ht = 118, 52, 500, 196

    # Constant-restore model: a rising curve that reaches steady state.
    o.append(_frame(x0, y0, w, ht))
    o.append(_titles(x0, y0, w, ht))
    o.append(_series(lambda t: 0.21 * (1 - math.exp(-14 * t)),
                     x0, y0, w, ht, n=41, color=INK))

    # Periodic restoration: eight ramps, each reset to zero at a test.
    pts = []
    for k in range(8):
        t0 = k * 0.125
        for frac, val in ((0.0, 0.0), (0.25, 0.075), (0.5, 0.14),
                          (0.75, 0.185), (1.0, 0.205)):
            pts.append((x0 + (t0 + frac * 0.125) * w,
                        y0 + ht - val * ht))
        if k < 7:
            pts.append((x0 + (t0 + 0.125) * w, y0 + ht))
    o.append(_poly(pts, sw=1.3, color=BLUE))
    for px, py in pts:
        o.append(_circle(px, py, 1.5, fill=BLUE, sw=0))

    # The two printed callouts, kept verbatim with a Vietnamese gloss.
    def _callout(x, y, cw, ch, lines, vi):
        b = [_rect(x, y, cw, ch, fill="#fbfaf7", sw=0.7, stroke="#c9c9c9")]
        for i, ln in enumerate(lines):
            b.append(T(x + 8, y + 14 + i * 12, ln, 8.0, anchor="start",
                       color=INK, weight="600" if i == 0 else ""))
        b.append(T(x + 8, y + ch - 8, vi, 6.4, anchor="start", color=GREY))
        return "".join(b)

    o.append(_callout(124, 64, 178, 76,
                      ["Unavailability", "considering periodic", "restoration"],
                      "Không sẵn sàng / phục hồi định kỳ"))
    o.append(_line(214, 140, 163, 193, sw=0.8, dash="2 3", color="#888888"))
    o.append(_callout(378, 88, 220, 82,
                      ["Unavailability calculated", "with constant restore", "rate model"],
                      "Không sẵn sàng / mô hình phục hồi không đổi"))
    o.append(_line(470, 170, 568, 195, sw=0.8, dash="2 3", color="#888888"))

    return _finish(
        h, o,
        "Hình 19-7 · Xác suất hỏng với thử nghiệm định kỳ",
        "Figure 19-7 · Probability of Failure with Periodic Testing",
        "Đồ thị xác suất hỏng: đường răng cưa phục hồi định kỳ tăng từ 0 tới khoảng 0,2 rồi đặt lại tại mỗi lần thử; đường phục hồi không đổi tăng rồi ổn định gần 0,2",
        "Failure probability plot: a periodic-restoration sawtooth rises from zero to about 0.2 and resets at each test, while the constant-restore curve rises and levels near 0.2")


# ------------------------------------------------------------------ 19-8
@_reg
def fig_f198():
    """Figure 19-8 · Average Probability of Failure Approximation."""
    h = 326
    o = [_defs()]
    o.append(T(340, 20,
               "Xấp xỉ xác suất hỏng trung bình với thử nghiệm định kỳ / Average Probability of Failure Approximation with Periodic Testing",
               8.2, weight="600"))

    x0, y0, w, ht = 180, 52, 380, 196
    xm, x1 = x0 + w / 2.0, x0 + w
    yv = lambda v: y0 + ht - v * ht

    o.append(_rect(x0, y0, w, ht, fill="#ffffff", sw=1.0, stroke="#666666"))
    for xx in (xm, x1):
        o.append(_line(xx, y0 + 2, xx, y0 + ht, sw=1.0, color="#666666"))
    o.append(_line(x0 - 3, yv(1), x0, yv(1), sw=0.7, color="#666666"))
    o.append(T(x0 - 7, yv(1) + 2.3, "1", 6.5, anchor="end", color="#555555"))
    o.append(_line(x0 - 3, yv(0), x0, yv(0), sw=0.7, color="#666666"))
    o.append(T(x0 - 7, yv(0) + 2.3, "0", 6.5, anchor="end", color="#555555"))
    o.append(_titles(x0, y0, w, ht))

    # Two straight ramps: the upper approximate PF(t) envelope.
    o.append(_poly([(x0, yv(0)), (xm, yv(0.92))], sw=1.4, color=INK))
    o.append(_poly([(xm, yv(0)), (x1, yv(0.92))], sw=1.4, color=INK))

    # Two dotted concave failure curves beneath the ramps.
    for start in (x0, xm):
        pts = []
        for i in range(16):
            u = i / 15.0
            v = 1 - math.exp(-1.84 * u)
            pts.append((start + u * (w / 2.0), yv(v)))
        o.append(_poly(pts, sw=0.9, color=BLUE))
        for px, py in pts:
            o.append(_circle(px, py, 1.6, fill=BLUE, sw=0))

    # Horizontal dashed average line.
    o.append(_line(x0, yv(0.46), x1, yv(0.46), sw=1.1, dash="5 4", color=INK))

    o.append(T(x0 + 52, 74, "Approx. PF(t)", 8.4, anchor="start",
               color=INK, weight="600"))
    o.append(T(x0 + 52, 86, "Xấp xỉ PF(t)", 6.4, anchor="start", color=GREY))
    o.append(T(xm + 10, 140, "PFavg", 8.4, anchor="start",
               color=INK, weight="600"))
    o.append(T(xm + 10, 152, "Giá trị trung bình", 6.4, anchor="start",
               color=GREY))
    o.append(T(x0 + 0.74 * w, 95, "PF(t)", 8.6, color=BLUE, weight="600"))
    o.append(T(x0 + 0.74 * w, 107, "Xác suất hỏng", 6.4, color=GREY))

    return _finish(
        h, o,
        "Hình 19-8 · Xấp xỉ xác suất hỏng trung bình với thử nghiệm định kỳ",
        "Figure 19-8 · Average Probability of Failure Approximation with Periodic Testing",
        "Đồ thị gồm hai dốc tam giác các điểm chấm, đường thẳng Approx. PF(t) ở trên, đường chấm PF(t) và đường ngang đứt nét PFavg",
        "Plot with two triangular ramps of dotted points, an upper straight Approx. PF(t) line, a dotted PF(t) curve and a horizontal dashed PFavg line")


if __name__ == "__main__":
    for name in ("fig_f195", "fig_f196", "fig_f197", "fig_f198"):
        print(name, len(FIGS[name][0]))
