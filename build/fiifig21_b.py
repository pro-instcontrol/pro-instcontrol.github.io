# -*- coding: utf-8 -*-
"""Vector redraws of FII Unit 21 Objective Question Figures 10 through 17.

Source: *Fundamentals of Industrial Instrumentation*, Dr. Alok Barua,
Wiley India, 2011, PDF pp. 322, 323, 329, 330 and 333.  The printed
topology and labels follow ``work/fii_ch21_survey.md``.  Every callable
returns the standard five-tuple through ``vfig._fig()``; all art is SVG
vector geometry with no raster images.  Printed symbols (R1, 10k,
r(s), 1/[s(s+3)], +V_DD, ...) are kept verbatim, with short Vietnamese
translations added on their own text lines where space permits.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _arrow, _circle, _defs, _fig, _f, _line,
                  _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f()
    return f


# Entity assembled from its code point so this source keeps zero raw
# ampersands while the generated SVG stays XML-valid.
AMP = chr(38) + "amp;"


def esc(s):
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP)
    return s.replace(chr(1), AMP)


def T(x, y, s, size=7, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def BL(x, y, vi, en, fs=6.0, gap=8.0, anchor="middle"):
    """Bilingual label: VI above, EN below, on separate lines."""
    return (T(x, y, vi, fs, anchor=anchor)
            + T(x, y + gap, en, fs, anchor=anchor, color=GREY))


def _lbox(x, y, w, h, lines, fill="#ffffff", fs=6.0, sw=1.1, stroke=INK):
    """A labelled box; each line is already VI or EN text."""
    o = [_rect(x, y, w, h, fill=fill, sw=sw, stroke=stroke)]
    n = len(lines)
    step = fs + 1.8
    top = y + h / 2.0 - (n - 1) * step / 2.0 + fs * 0.34
    for i, ln in enumerate(lines):
        col = GREY if (n == 2 and i == 1) else INK
        o.append(T(x + w / 2.0, top + i * step, ln, fs, color=col))
    return "".join(o)


def _finish(h, body, cap_vi, cap_en, aria_vi, aria_en):
    return _fig(svg(680, h, "".join(body), esc(aria_vi + " — " + aria_en)),
                cap_vi, cap_en, aria_vi, aria_en)


def _term(x, y, r=4.0):
    """An open terminal dot."""
    return _circle(x, y, r, fill="#ffffff", sw=1.2)


def _ground(x, y, w=14, color=INK):
    """Three-bar ground symbol below a vertical lead."""
    o = [_line(x, y - 8, x, y, sw=1.1, color=color)]
    for i, k in enumerate((1.0, 0.66, 0.33)):
        yy = y + i * 3.2
        o.append(_line(x - w * k / 2.0, yy, x + w * k / 2.0, yy,
                       sw=1.1, color=color))
    return "".join(o)


def _zig(x0, y0, x1, y1, teeth=6, amp=4, color=INK):
    """Zig-zag resistor between two points."""
    pts = [(x0, y0)]
    dx, dy = x1 - x0, y1 - y0
    L = max(1.0, (dx * dx + dy * dy) ** 0.5)
    for i in range(1, teeth):
        t = i / float(teeth)
        side = amp * (1 if i % 2 else -1)
        pts.append((x0 + dx * t - dy / L * side,
                    y0 + dy * t + dx / L * side))
    pts.append((x1, y1))
    return _poly(pts, sw=1.1, color=color)


def _opamp(x0, y0, x1, ymid, y1):
    """Right-pointing op-amp triangle with a vertical back edge."""
    return _poly([(x0, y0), (x0, y1), (x1, ymid)], fill="#ffffff", sw=1.3)


def _sum(x, y, r=20):
    """Summing junction circle for the block diagrams."""
    return _circle(x, y, r, fill="#ffffff", sw=1.2)


# ------------------------------------------------------------------ Fig 10
@_reg
def fig_f2110():
    """Figure 10 · Inverting amplifier, objective question 38."""
    o = [_defs()]
    o.append(T(340, 26, "Bộ khuếch đại đảo / Inverting amplifier", 8.5,
               weight="600"))

    # Op-amp body: minus pin at y=126, plus pin at y=174.
    o.append(_opamp(300, 100, 430, 150, 200))
    o.append(T(316, 130, "−", 9))
    o.append(T(316, 180, "+", 9))
    o.append(BL(365, 212, "Bộ khuếch đại", "Op-amp", fs=6.0, gap=8.0))

    # Input vi through R1 into the inverting input.
    o.append(_term(92, 126))
    o.append(_line(96, 126, 136, 126, sw=1.2))
    o.append(_zig(136, 126, 236, 126))
    o.append(_line(236, 126, 300, 126, sw=1.2))
    o.append(T(76, 130, "v<sub>i</sub>", 8, anchor="end"))
    o.append(T(186, 112, "R<sub>1</sub>", 8))

    # R2 feedback from the output node back to the inverting input.
    o.append(_line(430, 150, 500, 150, sw=1.2))
    o.append(_term(500, 150))
    o.append(_line(462, 150, 462, 74, sw=1.2))
    o.append(_zig(462, 74, 342, 74))
    o.append(_line(342, 74, 342, 126, sw=1.2))
    o.append(_line(342, 126, 300, 126, sw=1.2))
    o.append(T(402, 60, "R<sub>2</sub>", 8))
    o.append(T(518, 154, "v<sub>o</sub>", 8, anchor="start"))

    # R3 from the non-inverting input to ground.
    o.append(_line(300, 174, 250, 174, sw=1.2))
    o.append(_zig(250, 174, 250, 232, teeth=6, amp=4))
    o.append(_line(250, 232, 250, 242, sw=1.2))
    o.append(_ground(250, 250))
    o.append(T(232, 204, "R<sub>3</sub>", 8, anchor="end"))

    o.append(BL(340, 274, "R3 triệt tiêu dòng lệch đầu vào",
                "R3 cancels input offset current", fs=6.2, gap=8.0))

    return _finish(
        300, o,
        "Hình 10 · Câu hỏi trắc nghiệm 38.",
        "Figure 10 Objective type question 38.",
        "Mạch khuếch đại đảo với v_i qua R1 tới đầu vào trừ, R2 hồi tiếp từ đầu ra, "
        "R3 nối đầu vào cộng với đất và đầu ra v_o",
        "Inverting amplifier with vi through R1 to the minus input, R2 feedback from "
        "the output, R3 from the plus input to ground and output vo")


# ------------------------------------------------------------------ Fig 11
@_reg
def fig_f2111():
    """Figure 11 · Op-amp with three 10k resistors, objective question 39."""
    o = [_defs()]
    o.append(T(340, 26, "Mạch khuếch đại với điện trở 10k / 10k-resistor amplifier",
               8.5, weight="600"))

    o.append(_opamp(330, 120, 450, 170, 220))
    o.append(T(346, 142, "−", 9))
    o.append(T(346, 198, "+", 9))
    o.append(BL(392, 236, "Bộ khuếch đại", "Op-amp", fs=6.0, gap=8.0))

    # vi rises to the inverting input; the top 10k returns from the output.
    o.append(_term(88, 190))
    o.append(_line(92, 190, 250, 190, sw=1.2))
    o.append(_line(250, 190, 250, 142, sw=1.2))
    o.append(_line(250, 142, 330, 142, sw=1.2))
    o.append(T(72, 194, "v<sub>i</sub>", 8, anchor="end"))
    o.append(_line(250, 142, 250, 80, sw=1.2))
    o.append(_zig(250, 80, 490, 80))
    o.append(_line(490, 80, 490, 170, sw=1.2))
    o.append(T(370, 66, "10k", 8))

    # Output rail and terminal.
    o.append(_line(450, 170, 560, 170, sw=1.2))
    o.append(_term(560, 170))
    o.append(T(578, 174, "v<sub>o</sub>", 8, anchor="start"))

    # Non-inverting input: 10k to ground and 10k across to the output.
    o.append(_line(330, 198, 290, 198, sw=1.2))
    o.append(_zig(290, 198, 290, 250))
    o.append(_line(290, 250, 290, 258, sw=1.2))
    o.append(_ground(290, 264))
    o.append(T(272, 228, "10k", 8, anchor="end"))
    o.append(_line(290, 198, 310, 198, sw=1.2))
    o.append(_zig(310, 198, 450, 198))
    o.append(_line(450, 198, 490, 198, sw=1.2))
    o.append(T(380, 214, "10k", 8))

    o.append(BL(340, 286, "Hai điện trở 10k tạo mạng hồi tiếp",
                "Two 10k resistors form the feedback network", fs=6.0, gap=8.0))

    return _finish(
        310, o,
        "Hình 11 · Câu hỏi trắc nghiệm 39.",
        "Figure 11 Objective type question 39.",
        "Mạch op-amp có ba điện trở 10k: một hồi tiếp từ đầu ra tới đầu vào trừ, "
        "một nối đầu vào cộng tới đầu ra và một nối đầu vào cộng với đất",
        "Op-amp circuit with three 10k resistors: one from output to the minus "
        "input, one from the plus input to the output and one from the plus input "
        "to ground")


# ------------------------------------------------------------------ Fig 12
@_reg
def fig_f2112():
    """Figure 12 · Voltage follower with diode and load, objective question 40."""
    o = [_defs()]
    o.append(T(340, 26, "Bộ đệm có diode và tải / Buffered diode with load",
               8.5, weight="600"))

    o.append(_opamp(250, 110, 370, 160, 210))
    o.append(T(266, 138, "−", 9))
    o.append(T(266, 190, "+", 9))
    o.append(BL(310, 232, "Bộ đệm", "Buffer", fs=6.0, gap=8.0))

    # Unity feedback: output looped around to the inverting input.
    o.append(_line(370, 160, 430, 160, sw=1.2))
    o.append(_line(430, 160, 430, 80, sw=1.2))
    o.append(_line(430, 80, 220, 80, sw=1.2))
    o.append(_line(220, 80, 220, 138, sw=1.2))
    o.append(_line(220, 138, 250, 138, sw=1.2))

    # ei into the non-inverting input.
    o.append(_term(90, 190))
    o.append(_line(94, 190, 250, 190, sw=1.2))
    o.append(T(74, 194, "e<sub>i</sub>", 8, anchor="end"))

    # Diode from the op-amp output to eo.
    o.append(_poly([(370, 160), (398, 146), (398, 174)],
                   fill="#ffffff", sw=1.3, close=True))
    o.append(_line(412, 144, 412, 176, sw=1.3))
    o.append(_line(398, 160, 412, 160, sw=1.2))
    o.append(_line(412, 160, 500, 160, sw=1.2))
    o.append(_term(500, 160))
    o.append(T(518, 164, "e<sub>o</sub>", 8, anchor="start"))

    # RL to ground.
    o.append(_line(470, 160, 470, 190, sw=1.2))
    o.append(_zig(470, 190, 470, 240))
    o.append(_line(470, 240, 470, 248, sw=1.2))
    o.append(_ground(470, 254))
    o.append(T(492, 216, "R<sub>L</sub>", 8, anchor="start"))

    o.append(BL(340, 282, "Tải R_L nối với đất", "Load R_L to ground",
                fs=6.2, gap=8.0))

    return _finish(
        300, o,
        "Hình 12 · Câu hỏi trắc nghiệm 40.",
        "Figure 12 Objective type question 40.",
        "Op-amp nối tiếp diode tới đầu ra e_o với điện trở tải R_L nối đất, "
        "đầu vào e_i tại đầu vào cộng và hồi tiếp đơn vị tới đầu vào trừ",
        "Op-amp followed by a diode to output eo with load resistor RL to ground, "
        "input ei at the non-inverting terminal and unity feedback to the "
        "inverting terminal")


# ------------------------------------------------------------------ Fig 13
@_reg
def fig_f2113():
    """Figure 13 · Valve flow versus lift curve, objective question 76."""
    o = [_defs()]
    o.append(T(340, 26, "Đặc tính van / Valve characteristic", 8.5,
               weight="600"))

    # Axes: origin (120, 250), x to the right, y upward.
    o.append(_arrow(120, 250, 566, 250, sw=1.2))
    o.append(_arrow(120, 250, 120, 56, sw=1.2))
    o.append(T(104, 152, "% Flow", 8, anchor="end"))
    o.append(T(578, 254, "% Lift", 8, anchor="start"))

    # Concave-down flow curve from the origin to the dashed guide corner.
    pts = []
    for i in range(121):
        t = i / 120.0
        pts.append((120 + 380 * t, 250 - 180 * (2 * t - t * t)))
    o.append(_poly(pts, sw=1.7))

    # Dashed guides at the curve's upper end.
    o.append(_line(120, 70, 500, 70, sw=1.0, dash="5 4", color=GREY))
    o.append(_line(500, 70, 500, 250, sw=1.0, dash="5 4", color=GREY))

    o.append(BL(340, 284, "Lưu lượng tăng nhanh rồi bão hoà theo độ mở van",
                "Flow rises quickly then levels off with lift", fs=6.2, gap=8.0))

    return _finish(
        300, o,
        "Hình 13 · Câu hỏi trắc nghiệm 76.",
        "Figure 13 Objective type question 76.",
        "Đồ thị % Flow theo % Lift với đường cong lõm xuống và hai đường hướng dẫn "
        "gạch đứt nét tại đầu đường cong",
        "Plot of percent flow against percent lift with a concave-down curve and "
        "two dashed guide lines at the upper end of the curve")


# ------------------------------------------------------------------ Fig 14
@_reg
def fig_f2114():
    """Figure 14 · Unity-feedback loop with 1/[s(s+3)], objective question 77."""
    o = [_defs()]
    o.append(T(340, 26, "Hệ hồi tiếp bậc hai / Second-order feedback loop",
               8.5, weight="600"))

    # Summing junction and r(s) input.
    o.append(_sum(230, 150, 20))
    o.append(_arrow(120, 150, 210, 150, sw=1.2))
    o.append(T(112, 146, "r(s)", 8, anchor="end"))
    o.append(T(212, 132, "+", 8))
    o.append(T(212, 178, "−", 8))

    # Block 2.
    o.append(_lbox(310, 130, 80, 40, ["2"], fs=9))
    o.append(_arrow(250, 150, 310, 150, sw=1.2))
    o.append(_arrow(390, 150, 430, 150, sw=1.2))

    # Block 1/[s(s+3)] drawn as a stacked fraction.
    o.append(_rect(430, 112, 110, 76, fill="#ffffff", sw=1.1))
    o.append(T(485, 144, "1", 9))
    o.append(_line(458, 150, 512, 150, sw=1.0))
    o.append(T(485, 172, "s(s+3)", 8))

    # Output and unity feedback path.
    o.append(_arrow(540, 150, 610, 150, sw=1.2))
    o.append(T(618, 154, "C(s)", 8, anchor="start"))
    o.append(_line(590, 150, 590, 230, sw=1.2))
    o.append(_line(590, 230, 230, 230, sw=1.2))
    o.append(_arrow(230, 230, 230, 170, sw=1.2))

    o.append(BL(340, 274, "Hồi tiếp đơn vị / Unity feedback",
                "Unity negative feedback", fs=6.2, gap=8.0))

    return _finish(
        300, o,
        "Hình 14 · Câu hỏi trắc nghiệm 77.",
        "Figure 14 Objective type question 77.",
        "Sơ đồ khối hồi tiếp: r(s) vào tổng, qua khối 2 và khối 1/[s(s+3)] "
        "cho đầu ra C(s), hồi tiếp đơn vị âm",
        "Feedback block diagram: r(s) enters a summing point, passes through "
        "blocks 2 and 1/[s(s+3)] to output C(s), with unity negative feedback")


# ------------------------------------------------------------------ Fig 15
@_reg
def fig_f2115():
    """Figure 15 · Unity-feedback loop with 1/(s+1), objective question 79."""
    o = [_defs()]
    o.append(T(340, 26, "Hệ hồi tiếp bậc nhất / First-order feedback loop",
               8.5, weight="600"))

    o.append(_sum(230, 150, 20))
    o.append(_arrow(120, 150, 210, 150, sw=1.2))
    o.append(T(112, 146, "R(s)", 8, anchor="end"))
    o.append(T(212, 132, "+", 8))
    o.append(T(212, 178, "−", 8))

    o.append(_lbox(310, 130, 80, 40, ["2"], fs=9))
    o.append(_arrow(250, 150, 310, 150, sw=1.2))
    o.append(_arrow(390, 150, 430, 150, sw=1.2))

    o.append(_rect(430, 112, 110, 76, fill="#ffffff", sw=1.1))
    o.append(T(485, 144, "1", 9))
    o.append(_line(458, 150, 512, 150, sw=1.0))
    o.append(T(485, 172, "s+1", 8))

    o.append(_arrow(540, 150, 610, 150, sw=1.2))
    o.append(T(618, 154, "C(s)", 8, anchor="start"))
    o.append(_line(590, 150, 590, 230, sw=1.2))
    o.append(_line(590, 230, 230, 230, sw=1.2))
    o.append(_arrow(230, 230, 230, 170, sw=1.2))

    o.append(BL(340, 274, "Hồi tiếp đơn vị / Unity feedback",
                "Unity negative feedback", fs=6.2, gap=8.0))

    return _finish(
        300, o,
        "Hình 15 · Câu hỏi trắc nghiệm 79.",
        "Figure 15 Objective type question 79.",
        "Sơ đồ khối hồi tiếp: R(s) vào tổng, qua khối 2 và khối 1/(s+1) "
        "cho đầu ra C(s), hồi tiếp đơn vị âm",
        "Feedback block diagram: R(s) enters a summing point, passes through "
        "blocks 2 and 1/(s+1) to output C(s), with unity negative feedback")


# ------------------------------------------------------------------ Fig 16
@_reg
def fig_f2116():
    """Figure 16 · Square wave and biased diode clipper, objective question 83."""
    o = [_defs()]
    o.append(T(340, 24, "Sóng vuông và mạch cắt / Square wave and clipper",
               8.5, weight="600"))

    # Left panel: the +/-50 V square wave.
    o.append(T(170, 48, "Dạng sóng vào / Input waveform", 7.6, weight="600"))
    o.append(_arrow(60, 190, 300, 190, sw=1.2))
    o.append(_arrow(60, 190, 60, 72, sw=1.2))
    o.append(_poly([(70, 110), (130, 110), (130, 250), (190, 250),
                    (190, 110), (250, 110), (250, 250), (285, 250)],
                   sw=1.6))
    o.append(T(52, 114, "+50 V", 8, anchor="end"))
    o.append(T(52, 254, "−50 V", 8, anchor="end"))
    o.append(T(68, 82, "v<sub>i</sub>", 8, anchor="start"))
    o.append(T(308, 194, "t", 8, anchor="start"))
    o.append(BL(172, 288, "Sóng vuông ±50 V", "±50 V square wave",
                fs=6.2, gap=8.0))

    # Right panel: series resistor, diode and 30 V battery.
    o.append(T(505, 48, "Mạch cắt phân cực / Biased clipper", 7.6,
               weight="600"))
    o.append(_circle(400, 190, 24, fill="#ffffff", sw=1.2))
    o.append(T(400, 194, "v<sub>i</sub>", 8))
    o.append(_line(400, 166, 400, 120, sw=1.2))
    o.append(_line(400, 120, 450, 120, sw=1.2))
    o.append(_zig(450, 120, 530, 120))
    o.append(_line(530, 120, 580, 120, sw=1.2))

    # Diode pointing down onto the battery node.
    o.append(_poly([(568, 140), (592, 140), (580, 160)],
                   fill="#ffffff", sw=1.3, close=True))
    o.append(_line(564, 162, 596, 162, sw=1.3))
    o.append(_line(580, 120, 580, 140, sw=1.2))
    o.append(_line(580, 162, 580, 180, sw=1.2))

    # 30 V battery: long plate on top, short plate below.
    o.append(_line(566, 180, 594, 180, sw=1.4))
    o.append(_line(572, 190, 588, 190, sw=1.4))
    o.append(_line(580, 190, 580, 250, sw=1.2))
    o.append(_line(580, 250, 400, 250, sw=1.2))
    o.append(_line(400, 250, 400, 214, sw=1.2))
    o.append(T(606, 186, "30 V", 8, anchor="start"))

    # Output voltage measured across the diode and battery branch.
    o.append(_arrow(640, 120, 640, 190, sw=1.1))
    o.append(_arrow(640, 190, 640, 120, sw=1.1))
    o.append(T(654, 158, "v<sub>o</sub>", 8, anchor="start"))

    o.append(BL(500, 288, "Đi đầu ra sau diode", "Output after the diode",
                fs=6.2, gap=8.0))

    return _finish(
        360, o,
        "Hình 16 · Câu hỏi trắc nghiệm 83.",
        "Figure 16 Objective type question 83.",
        "Bên trái sóng vuông từ cộng 50 V tới trừ 50 V theo thời gian t; "
        "bên phải nguồn v_i qua điện trở nối tiếp, diode lý tưởng tới cọc 30 V, "
        "điện áp đầu ra v_o đo trên nhánh diode và pin",
        "Left: a square wave from plus 50 V to minus 50 V versus time t. Right: "
        "source vi through a series resistor and an ideal diode to a 30 V "
        "battery, with output vo measured across the diode and battery branch")


# ------------------------------------------------------------------ Fig 17
@_reg
def fig_f2117():
    """Figure 17 · CMOS inverter, objective question 97."""
    o = [_defs()]
    o.append(T(340, 26, "Cổng đảo CMOS / CMOS inverter", 8.5,
               weight="600"))

    # Common gate bus fed by vi.
    o.append(_term(150, 160))
    o.append(_line(154, 160, 250, 160, sw=1.2))
    o.append(_rect(250, 84, 40, 152, fill="#ffffff", sw=1.2))
    o.append(T(134, 164, "v<sub>i</sub>", 8, anchor="end"))
    o.append(BL(270, 252, "Cổng chung", "Common gate", fs=6.0, gap=8.0))

    # Upper pMOS.
    o.append(_line(290, 112, 312, 112, sw=1.2))
    o.append(_line(312, 92, 312, 132, sw=1.3))
    o.append(_line(334, 92, 334, 132, sw=1.5))
    o.append(_arrow(312, 112, 330, 112, sw=1.1))
    o.append(_line(334, 92, 380, 92, sw=1.2))
    o.append(_arrow(380, 84, 380, 48, sw=1.2))
    o.append(T(392, 56, "+V<sub>DD</sub>", 8, anchor="start"))
    o.append(_line(334, 132, 380, 132, sw=1.2))
    o.append(_line(380, 132, 380, 160, sw=1.2))

    # Lower nMOS.
    o.append(_line(290, 208, 312, 208, sw=1.2))
    o.append(_line(312, 188, 312, 228, sw=1.3))
    o.append(_line(334, 188, 334, 228, sw=1.5))
    o.append(_arrow(332, 208, 314, 208, sw=1.1))
    o.append(_line(334, 188, 380, 188, sw=1.2))
    o.append(_line(380, 188, 380, 160, sw=1.2))
    o.append(_line(334, 228, 380, 228, sw=1.2))
    o.append(_line(380, 228, 380, 240, sw=1.2))
    o.append(_ground(380, 246))

    # Joined drains lead to vo.
    o.append(_line(380, 160, 480, 160, sw=1.2))
    o.append(_term(480, 160))
    o.append(T(498, 164, "v<sub>o</sub>", 8, anchor="start"))

    o.append(BL(340, 286, "pMOS ở trên, nMOS ở dưới",
                "pMOS above, nMOS below", fs=6.2, gap=8.0))

    return _finish(
        320, o,
        "Hình 17 · Câu hỏi trắc nghiệm 97.",
        "Figure 17 Objective type question 97.",
        "Cổng đảo CMOS: đầu vào v_i nối cổng chung của pMOS trên và nMOS dưới, "
        "nguồn +V_DD ở trên, đất ở dưới, đầu ra v_o tại cực thoát chung",
        "CMOS inverter: input vi drives the common gate of an upper pMOS and a "
        "lower nMOS, with +V_DD at the top, ground at the bottom and output vo "
        "at the joined drains")


for _name, _fn in FIGS.items():
    globals()[_name] = _fn
