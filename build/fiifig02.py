# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 2, Dynamic Characteristics.

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua
(Wiley India, 2011), PDF pp.27-38 / printed pp.7-18. Eight printed figures
are redrawn as clean inline SVG. Diagram labels stay in English; captions
and aria text are bilingual. Curves are computed from their governing
relations where possible.
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _axes, _circle,
                  _curve, _defs, _fig, _line, _poly, _rect, _txt, svg)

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


def A(tag, x1, y1, x2, y2, sw=1.2, color=BLUE, dash=""):
    return _arrow(x1, y1, x2, y2, sw=sw, color=color, dash=dash,
                  head=tag + "_a6")


def _axes2(x0, y0, w, h, xlab, ylab, xt=(), yt=()):
    return _axes(x0, y0, w, h, xlab, ylab, xt=list(xt), yt=list(yt))


@_reg
def fig_f0201():
    """Figure 2.1: schematic of a measurement system."""
    tag = "f0201"
    o = [_defs_for(tag)]
    o.append(_rect(268, 120, 150, 62, fill="#eef3fb"))
    o.append(T(343, 150, "Measurement", 11, weight="600"))
    o.append(T(343, 166, "system", 11, weight="600"))
    o.append(A(tag, 60, 151, 266, 151, sw=1.5))
    o.append(T(82, 136, "Input quantity", 8.5, anchor="start"))
    o.append(T(116, 169, "X(t)", 10, anchor="start", color=BLUE))
    o.append(A(tag, 420, 151, 620, 151, sw=1.5))
    o.append(T(596, 136, "Output quantity", 8.5, anchor="end"))
    o.append(T(584, 169, "Y(t)", 10, anchor="end", color=BLUE))
    o.append(A(tag, 343, 48, 343, 118, sw=1.3, color=GREY))
    o.append(T(343, 38, "Initial conditions", 9))
    return _fig(
        svg(680, 230, "".join(o),
            esc("Measurement system block with input X(t), output Y(t) and "
                "initial conditions")),
        "Hình 2.1: Sơ đồ của một hệ thống đo",
        "Figure 2.1: A schematic of a measurement system",
        "Khối hệ thống đo có đầu vào X(t), đầu ra Y(t) và mũi tên điều kiện ban đầu từ phía trên.",
        "Measurement-system block with input X(t), output Y(t) and an initial-conditions arrow from above")


@_reg
def fig_f0202():
    """Figure 2.2: potentiometer as a zero-order instrument."""
    tag = "f0202"
    o = [_defs_for(tag)]
    o.append(_line(120, 70, 120, 250, sw=1.5))
    o.append(_line(120, 70, 400, 70, sw=1.5))
    o.append(_line(400, 70, 400, 110, sw=1.5))
    o.append(_line(120, 250, 400, 250, sw=1.5))
    o.append(_line(120, 130, 120, 190, sw=3.0))
    o.append(T(92, 162, "E", 12, anchor="end"))
    # Resistor zigzag and wiper.
    zx = 400
    zy = [110, 126, 142, 158, 174, 190, 206, 222, 238, 250]
    pts = [(zx + (11 if i % 2 == 0 else -11), y) for i, y in enumerate(zy)]
    o.append(_poly([(zx, 110)] + pts + [(zx, 250)], sw=1.5))
    wy = 178
    o.append(_line(zx - 11, wy, 500, wy, sw=1.4))
    o.append(_circle(zx - 11, wy, 3.0, fill=INK))
    o.append(A(tag, 180, 248, 180, 76, sw=1.2, color=GREY))
    o.append(T(172, 162, "θ" + "\u209c", 12, anchor="end", color=GREY))
    o.append(T(240, 160, "θ" + "\u209c", 11, anchor="end"))
    o.append(A(tag, 560, 250, 560, wy, sw=1.2, color=BLUE))
    o.append(T(578, 215, "e" + "\u2092", 12, anchor="start", color=BLUE))
    o.append(T(400, 282, "Figure 2.2: a potentiometer", 8, color=GREY))
    return _fig(
        svg(680, 310, "".join(o),
            esc("Potentiometer circuit with supply E, total travel theta_T, "
                "wiper position theta and output e_o")),
        "Hình 2.2: Một chiết áp",
        "Figure 2.2: A potentiometer",
        "Mạch chiết áp có nguồn E, chiều dài toàn phần θT, vị trí cần trượt θ và điện áp đầu ra eo.",
        "Potentiometer circuit with supply E, total travel theta_T, wiper position theta and output e_o")


@_reg
def fig_f0203():
    """Figure 2.3: first-order response to a step input."""
    tag = "f0203"
    o = [_defs_for(tag)]
    # Top: normalised error against t/tau.
    o.append(_axes2(90, 36, 470, 110, "t/τ", "eₘ/xₛ",
                    [(0, "0"), (0.25, "1"), (0.5, "2"), (0.75, "3"), (1, "4")],
                    [(0, "0"), (1, "1")]))
    o.append(_line(90, 146, 560, 146, sw=1.0, color=GREY, dash="3 3"))
    o.append(_curve(lambda u: math.exp(-4 * u), 90, 36, 470, 110,
                    xr=(0, 1), yr=(0, 1), sw=2.0, color=BLUE))
    o.append(_line(90 + 0.25 * 470, 36, 90 + 0.25 * 470, 146,
                   sw=0.8, color=GREY, dash="3 3"))
    o.append(_line(90, 36 + 0.37 * 110, 90 + 0.25 * 470, 36 + 0.37 * 110,
                   sw=0.8, color=GREY, dash="3 3"))
    # Bottom left: effect of tau.
    o.append(_axes2(90, 220, 230, 140, "t", "y/(Kxₛ)",
                    [(0, "0"), (1, "t")], [(0, "0"), (1, "1")]))
    o.append(_line(90, 220, 320, 220, sw=0.9, color=GREY, dash="3 3"))
    o.append(_curve(lambda u: 1 - math.exp(-u / 0.22), 90, 220, 230, 140,
                    xr=(0, 1), yr=(0, 1), sw=1.8, color=BLUE))
    o.append(_curve(lambda u: 1 - math.exp(-u / 0.75), 90, 220, 230, 140,
                    xr=(0, 1), yr=(0, 1), sw=1.8, color=RED))
    o.append(T(150, 272, "Small τ", 8, anchor="start", color=BLUE))
    o.append(T(150, 292, "Large τ", 8, anchor="start", color=RED))
    # Bottom right: effect of gain.
    o.append(_axes2(400, 220, 210, 140, "t", "y",
                    [(0, "0"), (1, "t")], [(0, "0"), (1, "1")]))
    o.append(_line(400, 220, 610, 220, sw=0.9, color=GREY, dash="3 3"))
    o.append(_curve(lambda u: 0.95 * (1 - math.exp(-u / 0.24)),
                    400, 220, 210, 140, xr=(0, 1), yr=(0, 1),
                    sw=1.8, color=BLUE))
    o.append(_curve(lambda u: 0.62 * (1 - math.exp(-u / 0.75)),
                    400, 220, 210, 140, xr=(0, 1), yr=(0, 1),
                    sw=1.8, color=RED))
    o.append(T(455, 272, "Small y", 8, anchor="start", color=BLUE))
    o.append(T(455, 292, "Large y", 8, anchor="start", color=RED))
    return _fig(
        svg(680, 400, "".join(o),
            esc("First-order step response: normalised error decays, while "
                "smaller tau or larger gain reaches the final value faster")),
        "Hình 2.3: Đáp ứng của hệ thống bậc nhất với đầu vào bước",
        "Figure 2.3: Response of a first-order system for a step input",
        "Ô trên cho thấy sai số chuẩn hóa eₘ/xₛ giảm theo t/τ. Hai ô dưới so sánh đường đáp ứng với τ nhỏ và τ lớn, rồi với số chỉ nhỏ và lớn.",
        "The upper panel shows normalised error e_m/x_s decaying with t/tau. The two lower panels compare response curves for small and large tau, then for small and large output readings")


@_reg
def fig_f0204():
    """Figure 2.4: first-order response to a ramp input."""
    tag = "f0204"
    o = [_defs_for(tag)]
    o.append(_axes2(90, 60, 500, 240, "Time (t)", "Output",
                    [(0, "0"), (1, "t")], [(0, "0"), (1, "")]))
    o.append(_curve(lambda u: 4.0 * u, 90, 60, 500, 240,
                    xr=(0, 1), yr=(0, 4), sw=1.8, color=GREY))
    o.append(_curve(lambda u: 4.0 * u - 0.9 * (1 - math.exp(-6 * u)),
                    90, 60, 500, 240, xr=(0, 1), yr=(0, 4),
                    sw=2.0, color=BLUE))
    o.append(T(470, 92, "x", 10, anchor="start", color=GREY))
    o.append(T(470, 126, "y/K", 10, anchor="start", color=BLUE))
    o.append(A(tag, 330, 119, 330, 157, sw=1.2, color=RED))
    o.append(T(326, 108, "eₘ = ẋₛτ", 8, anchor="end", color=RED))
    o.append(A(tag, 180, 182, 240, 182, sw=1.2, color=GREY))
    o.append(T(210, 198, "Steady-state time lag = τ", 8, color=GREY))
    o.append(T(400, 176, "Steady-state error", 8, anchor="start", color=RED))
    o.append(T(400, 190, "at any instant of time", 8, anchor="start", color=RED))
    return _fig(
        svg(680, 350, "".join(o),
            esc("Ramp input x and first-order output y/K separated by a "
                "steady-state error and time lag")),
        "Hình 2.4: Đáp ứng của hệ thống bậc nhất với đầu vào dốc",
        "Figure 2.4: Response of first-order system to a ramp input",
        "Đường vào x và đường ra y/K song song sau quá trình chuyển tiếp, có chú thích sai số thường gặp eₘ = ẋₛτ và độ trễ thời gian τ.",
        "Ramp input x and output y/K run parallel after the transient, with labels for steady-state error e_m and time lag tau")


@_reg
def fig_f0205():
    """Figure 2.5: first-order amplitude and phase plots."""
    tag = "f0205"
    o = [_defs_for(tag)]
    xt = [(0, "0.01"), (0.25, "0.1"), (0.5, "1"), (0.75, "10"), (1, "100")]
    o.append(_axes2(100, 34, 460, 120, "τω", "A/(Kxₛ)", xt,
                    [(0, "0"), (1, "1")]))
    o.append(_curve(lambda u: 1 / math.sqrt(1 + (10 ** (-2 + 4 * u)) ** 2),
                    100, 34, 460, 120, xr=(0, 1), yr=(0, 1),
                    sw=2.0, color=BLUE))
    o.append(T(600, 48, "0 dB", 8, anchor="start"))
    o.append(T(600, 150, "20 dB", 8, anchor="start"))
    o.append(T(345, 18, "(a)", 9))
    o.append(_axes2(100, 220, 460, 120, "τω", "Phase shift", xt,
                    [(0, "0"), (0.5, "−45°"), (1, "−90°")]))
    o.append(_curve(lambda u: 1 - (2 / math.pi) * math.atan(10 ** (-2 + 4 * u)),
                    100, 220, 460, 120, xr=(0, 1), yr=(0, 1),
                    sw=2.0, color=BLUE))
    o.append(T(345, 204, "(b)", 9))
    return _fig(
        svg(680, 390, "".join(o),
            esc("First-order frequency response: amplitude ratio falls and "
                "phase lag grows as tau omega increases")),
        "Hình 2.5: Đồ thị biên độ và pha của hệ thống bậc nhất",
        "Figure 2.5: (a) Amplitude and (b) phase plot of first-order system",
        "Đồ thị (a) biên độ A/(Kxₛ) giảm dần theo τω; đồ thị (b) độ lệch pha đi từ 0° tới −90°.",
        "Panel (a) shows amplitude ratio A/(Kx_s) falling with tau omega; panel (b) shows phase shift moving from 0 degrees to minus 90 degrees")


def _second_step(s, xi):
    if xi < 1:
        w = math.sqrt(1 - xi * xi)
        return 1 - math.exp(-xi * s) * (math.cos(w * s) + xi / w * math.sin(w * s))
    if xi == 1:
        return 1 - (1 + s) * math.exp(-s)
    r = math.sqrt(xi * xi - 1)
    a = (xi + r) / (2 * r)
    b = (xi - r) / (2 * r)
    return 1 - a * math.exp((-xi + r) * s) + b * math.exp((-xi - r) * s)


@_reg
def fig_f0206():
    """Figure 2.6: second-order step response for three damping ratios."""
    tag = "f0206"
    o = [_defs_for(tag)]
    o.append(_axes2(90, 54, 510, 250, "ωₙt", "y/(Kxₛ)",
                    [(0, "0"), (0.5, "5"), (1, "10")],
                    [(0, "0"), (0.4, "1.0"), (1, "")]))
    o.append(_line(90, 54 + 0.6 * 250, 600, 54 + 0.6 * 250,
                   sw=0.9, color=GREY, dash="4 3"))
    for xi, color in ((0.25, RED), (1.0, BLUE), (3.0, GREY)):
        o.append(_curve(lambda u, xi=xi: _second_step(10 * u, xi),
                        90, 54, 510, 250, xr=(0, 1), yr=(0, 1.25),
                        sw=1.9, color=color))
    o.append(T(150, 132, "ξ < 1", 9, anchor="start", color=RED))
    o.append(T(215, 212, "ξ = 1", 9, anchor="start", color=BLUE))
    o.append(T(330, 246, "ξ > 1", 9, anchor="start", color=GREY))
    return _fig(
        svg(680, 350, "".join(o),
            esc("Second-order step responses for underdamped, critically "
                "damped and overdamped cases")),
        "Hình 2.6: Đáp ứng bước của hệ thống bậc hai",
        "Figure 2.6: Response to a step of a second-order system",
        "Ba đường đáp ứng bước với ξ < 1 có dao động, ξ = 1 tới giá trị cuối nhanh nhất không dao động và ξ > 1 tới chậm hơn.",
        "Three step-response curves: xi below one oscillates, xi equal one reaches the final value fastest without oscillation, and xi above one rises more slowly")


@_reg
def fig_f0207():
    """Figure 2.7: second-order ramp response."""
    tag = "f0207"
    o = [_defs_for(tag)]
    o.append(_axes2(90, 54, 510, 250, "Time", "Output",
                    [(0, "0"), (1, "t")], [(0, "0"), (1, "")]))
    o.append(_curve(lambda u: 30 * u, 90, 54, 510, 250,
                    xr=(0, 1), yr=(0, 30), sw=1.8, color=GREY))
    for lag, color in ((1.0, RED), (2.0, BLUE), (20.0, GREY)):
        o.append(_curve(lambda u, lag=lag: max(0.0, 30 * u - lag
                                               + lag * math.exp(-8 * u / max(1, lag / 2))),
                        90, 54, 510, 250, xr=(0, 1), yr=(0, 30),
                        sw=1.9, color=color))
    o.append(T(510, 76, "x = ẋₛ", 9, anchor="start", color=GREY))
    o.append(A(tag, 360, 130, 360, 168, sw=1.2, color=RED))
    o.append(T(356, 120, "2ξ/ωₙ", 8, anchor="end", color=GREY))
    o.append(A(tag, 250, 194, 250, 226, sw=1.1, color=BLUE))
    o.append(T(246, 238, "Time lag", 8, anchor="end", color=GREY))
    o.append(T(470, 148, "Steady-state error = 2ξẋₛ/ωₙ", 8, anchor="start"))
    o.append(T(470, 188, "ξ = 0.5", 8, anchor="start", color=RED))
    o.append(T(470, 208, "ξ = 1", 8, anchor="start", color=BLUE))
    o.append(T(470, 228, "ξ = 10", 8, anchor="start", color=GREY))
    return _fig(
        svg(680, 350, "".join(o),
            esc("Second-order ramp responses for damping ratios 0.5, 1 and "
                "10 with steady-state lag and error")),
        "Hình 2.7: Đáp ứng dốc của các thiết bị bậc hai",
        "Figure 2.7: Ramp response of second-order instruments",
        "Đường vào tuyến tính và ba đường ra tương ứng với ξ = 0.5, 1 và 10, có chú thích sai số thường gặp 2ξẋₛ/ωₙ và độ trễ.",
        "Linear input and three output curves for xi equal 0.5, 1 and 10, with labels for steady-state error and time lag")


@_reg
def fig_f0208():
    """Figure 2.8: second-order magnitude and phase plots."""
    tag = "f0208"
    o = [_defs_for(tag)]
    xt = [(0, "0.01"), (0.25, "0.1"), (0.5, "1.0"), (1, "100")]
    o.append(_axes2(100, 34, 460, 150, "ω/ωₙ", "y/K/xₛ", xt,
                    [(0, "0"), (0.5, "1"), (1, "")]))
    o.append(_line(100, 34 + 0.5 * 150, 560, 34 + 0.5 * 150,
                   sw=0.9, color=GREY, dash="4 3"))
    for xi, color in ((0.0, INK), (0.1, BLUE), (0.7, GREEN), (2.0, RED)):
        pts = []
        for i in range(241):
            u = i / 240.0
            r = 10 ** (-2 + 4 * u)
            if xi == 0 and abs(r - 1) < 0.01:
                continue
            d = math.sqrt((1 - r * r) ** 2 + (2 * xi * r) ** 2)
            v = min(2.2, 1 / d)
            pts.append((100 + u * 460, 34 + 150 - (v / 2.2) * 150))
        o.append(_poly(pts, sw=1.7, color=color))
    for lab, color in (("ξ = 0", INK), ("ξ = 0.1", BLUE),
                       ("ξ = 0.7", GREEN), ("ξ = 2", RED)):
        o.append(T(590, 60 + {"ξ = 0": 0, "ξ = 0.1": 20,
                              "ξ = 0.7": 40, "ξ = 2": 60}[lab],
                   8, anchor="start", color=color))
    o.append(T(345, 18, "(a) Magnitude response", 9))
    o.append(_axes2(100, 245, 460, 150, "ω/ωₙ", "Phase", xt,
                    [(0, "0"), (0.5, "−90°"), (1, "−180°")]))
    for xi, color in ((0.0, INK), (0.1, BLUE), (1.0, GREEN), (3.0, RED)):
        o.append(_curve(lambda u, xi=xi: 0.5 - math.atan2(
                            2 * xi * (10 ** (-2 + 4 * u)),
                            1 - (10 ** (-2 + 4 * u)) ** 2) / math.pi,
                        100, 245, 460, 150, xr=(0, 1), yr=(0, 1),
                        sw=1.7, color=color))
    o.append(_line(100, 245 + 75, 560, 245 + 75,
                   sw=0.9, color=GREY, dash="4 3"))
    o.append(T(345, 229, "(b) Phase response", 9))
    return _fig(
        svg(680, 430, "".join(o),
            esc("Second-order magnitude and phase response for several "
                "damping ratios")),
        "Hình 2.8: Đáp ứng tần số của hệ thống bậc hai",
        "Figure 2.8: (a) and (b) Frequency response of second-order system",
        "Đồ thị (a) biên độ có đỉnh cộng hưởng khi ξ nhỏ; đồ thị (b) pha chuyển từ 0° tới −180° và đi qua −90° tại ω = ωₙ.",
        "Panel (a) magnitude shows resonance peaks for small xi; panel (b) phase moves from 0 degrees to minus 180 degrees and crosses minus 90 degrees at omega equal omega_n")

