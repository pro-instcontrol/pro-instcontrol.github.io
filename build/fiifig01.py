# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 1, Introduction.

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua
(Wiley India, 2011), PDF pp.22-25 / printed pp.2-5. Four printed diagrams
are redrawn as clean inline SVG: the process instrumentation loop, the
calibration plot, static sensitivity and hysteresis. Diagram labels stay
in English; captions and aria text are bilingual.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREY, INK, RED, _arrow, _axes, _circle, _curve,
                  _defs, _fig, _line, _poly, _rect, _txt, svg)

AMP = chr(38) + "amp;"
FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


def T(x, y, s, size=8, anchor="middle", color=INK, weight=""):
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _defs_for(tag):
    return (_defs().replace('"a6"', '"%s_a6"' % tag)
                   .replace('"a7"', '"%s_a7"' % tag)
                   .replace('"h6"', '"%s_h6"' % tag)
                   .replace('"h7"', '"%s_h7"' % tag))


def _cross(x, y, r=5):
    return (_line(x - r, y - r, x + r, y + r, sw=1.3, color=RED)
            + _line(x - r, y + r, x + r, y - r, sw=1.3, color=RED))


@_reg
def fig_f0101():
    """Figure 1.1: a typical process instrumentation system."""
    tag = "f0101"
    o = [_defs_for(tag)]
    # Horizontal process pipe and the orifice plate.
    o.append(_line(55, 305, 625, 305, sw=3.2))
    o.append(_line(55, 311, 625, 311, sw=1.0, color=GREY))
    o.append(_poly([(226, 293), (234, 293), (234, 323), (226, 323)],
                   fill="#e9e3d6", close=True))
    o.append(T(230, 345, "Orifice plate", 8))
    # Pressure taps and D/P transmitter.
    o.append(_poly([(175, 290), (175, 258), (207, 258), (207, 290)],
                   fill="none"))
    o.append(_poly([(265, 290), (265, 258), (244, 258), (244, 290)],
                   fill="none"))
    o.append(_rect(202, 245, 52, 28, fill="#eef3fb"))
    o.append(T(228, 263, "D/P", 8, weight="600"))
    o.append(T(140, 254, "Upstream", 7.5, anchor="start"))
    o.append(T(140, 266, "pressure tap", 7.5, anchor="start"))
    o.append(T(276, 254, "Downstream", 7.5, anchor="start"))
    o.append(T(276, 266, "pressure tap", 7.5, anchor="start"))
    # P/I converter and controller.
    o.append(_circle(228, 207, 19, fill="#fff"))
    o.append(T(228, 210, "P/I", 9, weight="600"))
    o.append(T(168, 201, "Pressure-to-current", 7.2, anchor="start"))
    o.append(T(168, 212, "converter", 7.2, anchor="start"))
    o.append(_arrow(228, 245, 228, 228, sw=1.2, color=BLUE))
    o.append(T(258, 238, "3–15 psi", 7.2, anchor="start", color=BLUE))
    o.append(_rect(300, 124, 104, 44, fill="#f6e6c8"))
    o.append(T(352, 151, "Controller", 9, weight="600"))
    o.append(_arrow(248, 197, 300, 151, sw=1.2, color=BLUE))
    o.append(T(268, 164, "4–20 mA", 7.2, anchor="start", color=BLUE))
    o.append(_arrow(352, 92, 352, 122, sw=1.2))
    o.append(T(352, 84, "Set point", 8))
    # I/P converter and pneumatic valve.
    o.append(_circle(500, 207, 19, fill="#fff"))
    o.append(T(500, 210, "I/P", 9, weight="600"))
    o.append(T(530, 197, "Current-to-pressure", 7.2, anchor="start"))
    o.append(T(530, 208, "converter", 7.2, anchor="start"))
    o.append(_arrow(404, 151, 481, 197, sw=1.2, color=BLUE))
    o.append(T(430, 164, "4–20 mA", 7.2, anchor="start", color=BLUE))
    o.append(_arrow(500, 226, 500, 279, sw=1.2, color=BLUE))
    o.append(T(530, 250, "3–15 psi", 7.2, anchor="start", color=BLUE))
    o.append(_rect(488, 278, 24, 16, fill="#eef3fb"))
    o.append(_poly([(476, 294), (524, 294), (514, 325), (486, 325)],
                   fill="#e9e3d6", close=True))
    o.append(T(554, 310, "Pneumatic", 7.2, anchor="start"))
    o.append(T(554, 321, "control valve", 7.2, anchor="start"))
    return _fig(
        svg(680, 380, "".join(o),
            esc("Flow control loop: orifice plate, D/P transmitter, P/I converter, "
                "controller, I/P converter and pneumatic valve")),
        "Hình 1.1: Hệ thống điều khiển và đo lường quy trình điển hình",
        "Figure 1.1: A typical process instrumentation system",
        "Sơ đồ đường ống có tấm orifice, hai điểm lấy áp suất thượng lưu và hạ lưu, "
        "bộ phát áp suất chênh lệch, bộ chuyển đổi P/I, bộ điều khiển nhận giá trị cài đặt, "
        "bộ chuyển đổi I/P và van điều khiển khí nén. Tín hiệu 3–15 psi và 4–20 mA được ghi "
        "trên các mũi tên.",
        "Pipe schematic with an orifice plate, upstream and downstream pressure taps, "
        "a differential-pressure transmitter, a P/I converter, a controller with a set "
        "point, an I/P converter and a pneumatic control valve. The 3–15 psi and 4–20 mA "
        "signals are marked on the arrows")


@_reg
def fig_f0102():
    """Figure 1.2: measured quantity, calibration points and best-fit line."""
    tag = "f0102"
    o = [_defs_for(tag)]
    x0, y0, W, H = 100, 70, 470, 280
    o.append(_axes(x0, y0, W, H, "Input", "Output",
                   xt=[(0, "0"), (1, "FS")], yt=[(0, "0"), (1, "FS")]))
    o.append(_line(x0, y0 + H, x0 + W, y0, sw=1.6, color=BLUE))
    pts = [(0.14, 0.18), (0.29, 0.33), (0.43, 0.40), (0.56, 0.59),
           (0.70, 0.65), (0.84, 0.87), (0.95, 0.92)]
    for u, v in pts:
        o.append(_cross(x0 + u * W, y0 + H - v * H, r=5))
    o.append(T(470, 378, "Calibration points (crosses) and best-fit line", 8,
               color=GREY))
    return _fig(
        svg(680, 400, "".join(o),
            esc("Calibration plot of output reading against input with crosses "
                "around a straight best-fit line")),
        "Hình 1.2: Đại lượng được đo",
        "Figure 1.2: Measured quantity",
        "Đồ thị có trục đầu vào và đầu ra, một đường thẳng chuẩn và bảy điểm đo đánh "
        "dấu chữ thập phân bố quanh đường thẳng đó.",
        "Plot with input and output axes, one straight best-fit line and seven "
        "measurement points marked with crosses around the line")


@_reg
def fig_f0103():
    """Figure 1.3: static sensitivity as the slope at a particular input."""
    tag = "f0103"
    o = [_defs_for(tag)]
    x0, y0, W, H = 100, 70, 470, 280
    o.append(_axes(x0, y0, W, H, "x", "y",
                   xt=[(0, "0"), (1, "1")], yt=[(0, "0"), (1, "1")]))
    o.append(_curve(lambda t: t * t, x0, y0, W, H, n=121,
                    xr=(0, 1), yr=(0, 1), sw=2.0, color=BLUE))
    x1 = 0.55
    y1 = x1 * x1
    slope = 2 * x1
    xa, ya = x1 - 0.18, y1 - 0.18 * slope
    xb, yb = x1 + 0.18, y1 + 0.18 * slope
    o.append(_line(x0 + xa * W, y0 + H - ya * H,
                   x0 + xb * W, y0 + H - yb * H, sw=1.4, color=RED))
    o.append(_circle(x0 + x1 * W, y0 + H - y1 * H, 3.5, fill=RED))
    o.append(_txt(x0 + 0.66 * W, y0 + 0.28 * H,
                  esc("K(x" + "\u2081" + ") = (dy/dx)|x=x" + "\u2081"),
                  9, anchor="start", color=RED))
    o.append(T(470, 378, "Tangent at x1 gives static sensitivity", 8, color=GREY))
    return _fig(
        svg(680, 400, "".join(o),
            esc("Nonlinear calibration curve with a tangent at x1 showing dy/dx")),
        "Hình 1.3: Độ nhạy tĩnh tại một giá trị đầu vào cụ thể",
        "Figure 1.3: Static sensitivity for a particular input value",
        "Đường cong hiệu chuẩn phi tuyến trong hệ trục x, y, có một tiếp tuyến đỏ tại x1. "
        "Nhãn K(x1) = (dy/dx) tại x = x1 cho biết độ dốc tiếp tuyến.",
        "Nonlinear calibration curve in x and y axes with a red tangent at x1. "
        "The label K(x1) = dy/dx at x = x1 identifies the tangent slope")


@_reg
def fig_f0104():
    """Figure 1.4: hysteresis loop of a system."""
    tag = "f0104"
    o = [_defs_for(tag)]
    x0, y0, W, H = 100, 70, 470, 280
    o.append(_axes(x0, y0, W, H, "x", "y",
                   xt=[(0, "0"), (1, "1")], yt=[(0, "0"), (1, "1")]))
    # Two branches of the hysteresis loop, computed rather than hand-drawn.
    o.append(_curve(lambda t: 0.86 * (t ** 0.55), x0, y0, W, H, n=121,
                    xr=(0, 1), yr=(0, 1), sw=2.0, color=BLUE))
    o.append(_curve(lambda t: 0.62 * (t ** 1.9), x0, y0, W, H, n=121,
                    xr=(0, 1), yr=(0, 1), sw=2.0, color=BLUE))
    x1 = 0.58
    y_up = 0.86 * (x1 ** 0.55)
    y_down = 0.62 * (x1 ** 1.9)
    o.append(_line(x0 + x1 * W, y0 + H - y_up * H,
                   x0 + x1 * W, y0 + H - y_down * H,
                   sw=1.2, color=GREY, dash="4 3"))
    o.append(_arrow(x0 + 0.26 * W, y0 + H - 0.86 * (0.26 ** 0.55) * H,
                    x0 + 0.34 * W, y0 + H - 0.86 * (0.34 ** 0.55) * H,
                    sw=1.4, color=BLUE))
    o.append(_arrow(x0 + 0.80 * W, y0 + H - 0.62 * (0.80 ** 1.9) * H,
                    x0 + 0.72 * W, y0 + H - 0.62 * (0.72 ** 1.9) * H,
                    sw=1.4, color=BLUE))
    o.append(_arrow(465, 285, 395, 285, sw=1.2, color=RED))
    o.append(T(470, 277, "Hysteresis", 8, anchor="start", color=RED))
    o.append(T(430, 378, "x = x" + "\u2081", 8, color=GREY))
    return _fig(
        svg(680, 400, "".join(o),
            esc("Hysteresis loop with separate upscale and downscale "
                "calibration branches")),
        "Hình 1.4: Độ trễ của một hệ thống",
        "Figure 1.4: Hysteresis of a system",
        "Đồ thị có hai nhánh hiệu chuẩn tăng và giảm tạo thành vòng độ trễ, có mũi tên "
        "chỉ chiều và đường thẳng đứng tại x = x1 nối hai nhánh. Nhãn Hysteresis nằm "
        "bên phải vòng.",
        "Graph with separate upscale and downscale calibration branches forming a "
        "hysteresis loop, direction arrows and a vertical line at x = x1 joining the "
        "branches. The label Hysteresis sits to the right of the loop")
