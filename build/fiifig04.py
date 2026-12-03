# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 4, Temperature Sensors.

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua
(Wiley India, 2011), PDF pp.59-80 / printed pp.39-60. All twenty printed
figures are redrawn as clean inline SVG. Diagram labels stay in English;
captions and aria text are bilingual.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _ellipse, _fig, _line, _poly, _rect, _txt, svg)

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


def _res(cx, cy, angle, length=34, amp=5, color=INK):
    """Zigzag resistor centred on (cx, cy) at `angle` degrees."""
    a = math.radians(angle)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    pts = []
    for i in range(7):
        u = -length / 2.0 + length * i / 6.0
        off = 0 if i in (0, 6) else (amp if i % 2 else -amp)
        pts.append((cx + u * dx + off * px, cy + u * dy + off * py))
    return _poly(pts, sw=1.25, color=color)


def _bat(cx, cy, tag, label="Eₑₓ"):
    return (_line(cx - 30, cy, cx - 8, cy, sw=1.2)
            + _line(cx - 8, cy - 9, cx - 8, cy + 9, sw=1.6)
            + _line(cx + 8, cy - 6, cx + 8, cy + 6, sw=1.6)
            + _line(cx + 8, cy, cx + 30, cy, sw=1.2)
            + T(cx, cy + 26, label, 9))


def _bridge(cx, cy, r, labels, tag, centre="eₒ", nodes=False,
            detector=False, battery=True):
    """Diamond bridge. labels = [upper-left, upper-right, lower-left, lower-right]."""
    top = (cx, cy - r)
    right = (cx + r, cy)
    bottom = (cx, cy + r)
    left = (cx - r, cy)
    o = [_poly([top, right, bottom, left, top], fill="none", sw=1.2)]
    o.append(_res(cx - r * 0.5, cy - r * 0.5, 135, length=r * 0.72))
    o.append(_res(cx + r * 0.5, cy - r * 0.5, 45, length=r * 0.72))
    o.append(_res(cx - r * 0.5, cy + r * 0.5, 45, length=r * 0.72))
    o.append(_res(cx + r * 0.5, cy + r * 0.5, 135, length=r * 0.72))
    o.append(_line(cx, cy - r, cx, cy - 17, sw=1.0, color=GREY))
    o.append(_line(cx, cy + 17, cx, cy + r, sw=1.0, color=GREY))
    if detector:
        o.append(_circle(cx, cy, 14, fill="#fff"))
        o.append(T(cx, cy + 3, "D", 9))
    else:
        o.append(_circle(cx, cy, 14, fill="#fff"))
        o.append(T(cx, cy + 3, centre, 9))
    pos = [(cx - r * 0.92, cy - r * 0.78),
           (cx + r * 0.92, cy - r * 0.78),
           (cx - r * 0.92, cy + r * 0.78),
           (cx + r * 0.92, cy + r * 0.78)]
    for (x, y), lab in zip(pos, labels):
        o.append(T(x, y, lab, 8.5))
    if nodes:
        for x, y, lab in ((cx - r, cy, "a"), (cx, cy - r, "b"),
                          (cx + r, cy, "c"), (cx, cy + r, "d")):
            o.append(_circle(x, y, 3, fill=INK, sw=0))
            o.append(T(x + (10 if lab in ("a", "c") else 0),
                       y + (-9 if lab in ("b", "d") else 3), lab, 8))
    if battery:
        o.append(_line(left[0], left[1], left[0], cy + r + 38, sw=1.2))
        o.append(_line(right[0], right[1], right[0], cy + r + 38, sw=1.2))
        o.append(_bat(cx, cy + r + 38, tag))
    return "".join(o)


def _loop(cx, cy, rx, ry, labels, junction_labels, note=""):
    """Elliptic thermocouple loop with up to three junction dots."""
    o = [_ellipse(cx, cy, rx, ry, sw=1.4)]
    pts = [(cx - rx, cy), (cx + rx, cy)]
    for (x, y), lab in zip(pts, junction_labels[:2]):
        o.append(_circle(x, y, 3.6, fill=INK, sw=0))
        o.append(T(x, y - 12, lab, 8.5))
    if len(junction_labels) > 2:
        x, y = cx, cy + ry
        o.append(_circle(x, y, 3.6, fill=INK, sw=0))
        o.append(T(x, y + 14, junction_labels[2], 8.5))
    for x, y, lab in labels:
        o.append(T(x, y, lab, 8.5))
    if note:
        o.append(T(cx, cy + ry + 34, note, 8.5, color=BLUE))
    return "".join(o)


def _caption(svgbody, h, vi, en, aria_vi, aria_en):
    return _fig(svg(680, h, svgbody, esc(aria_en)), vi, en, aria_vi, aria_en)


@_reg
def fig_f0401():
    tag = "f0401"
    o = [_defs_for(tag)]
    o.append(_bridge(330, 165, 105,
                     ["Rₜ", "R₂", "R₄", "R₃"], tag, centre="eₒ"))
    o.append(A(tag, 505, 118, 430, 118, color=RED, sw=1.0))
    o.append(T(512, 115, "Thermistor", 8.5, anchor="start", color=RED))
    o.append(T(330, 45, "A Wheatstone bridge", 10, weight="bold"))
    return _caption("".join(o), 350,
                    "Hình 4.1: Cầu Wheatstone",
                    "Figure 4.1: A Wheatstone bridge",
                    "Cầu Wheatstone có một nhánh là cảm biến nhiệt độ Rₜ, nguồn Eₑₓ và điện áp ra eₒ.",
                    "Wheatstone bridge with thermistor Rₜ in one arm, source Eₑₓ and output eₒ")


@_reg
def fig_f0402():
    tag = "f0402"
    o = [_defs_for(tag)]
    o.append(_bridge(330, 165, 105,
                     ["Rₜ", "R₂", "R₄", "R₃"], tag,
                     centre="eₒ", nodes=True))
    o.append(T(480, 255, "a–b–c–d nodes", 8, color=GREY))
    return _caption("".join(o), 350,
                    "Hình 4.2: Cầu Wheatstone vẽ lại",
                    "Figure 4.2: A redrawn Wheatstone bridge",
                    "Cầu Wheatstone vẽ lại với các nút a, b, c, d và đầu ra eₒ trên đường chéo.",
                    "Redrawn Wheatstone bridge with nodes a, b, c, d and output eₒ on the diagonal")


@_reg
def fig_f0403():
    tag = "f0403"
    o = [_defs_for(tag)]
    o.append(_line(210, 70, 210, 275, sw=1.3))
    o.append(_line(450, 70, 450, 275, sw=1.3))
    o.append(_res(330, 95, 0, length=64))
    o.append(_line(210, 70, 298, 70))
    o.append(_line(362, 70, 450, 70))
    o.append(_res(330, 205, 0, length=64))
    o.append(_line(210, 240, 298, 240))
    o.append(_line(362, 240, 450, 240))
    o.append(_line(210, 70, 210, 240))
    o.append(_line(450, 70, 450, 240))
    o.append(_bat(330, 275, tag))
    o.append(_circle(330, 155, 3.5, fill=INK, sw=0))
    o.append(A(tag, 462, 155, 530, 155, color=BLUE))
    o.append(T(536, 158, "eₒ", 9, anchor="start"))
    o.append(T(330, 55, "Rₜ", 9))
    o.append(T(330, 225, "R₁", 9))
    o.append(T(330, 315, "Eₑₓ", 9))
    return _caption("".join(o), 360,
                    "Hình 4.3: Cảm biến nhiệt độ trong mạch điện thế",
                    "Figure 4.3: Thermistor in a potentiometer circuit",
                    "Mạch chia điện thế gồm cảm biến Rₜ và R₁, với điện áp ra lấy trên R₁.",
                    "Series divider with thermistor Rₜ and R₁; output eₒ taken across R₁")


@_reg
def fig_f0404():
    tag = "f0404"
    o = [_defs_for(tag)]
    # (i) series thermistor and R2 over R1
    o.append(T(112, 38, "(i) Series thermistor", 8.5, color=BLUE))
    o.append(_line(40, 60, 40, 175))
    o.append(_line(185, 60, 185, 175))
    o.append(_res(112, 78, 0, length=52))
    o.append(_res(112, 130, 0, length=52))
    o.append(_line(40, 60, 86, 60)); o.append(_line(138, 60, 185, 60))
    o.append(_line(40, 175, 185, 175))
    o.append(T(112, 62, "Rₜ", 8)); o.append(T(112, 114, "R₂", 8))
    o.append(T(112, 152, "R₁", 8)); o.append(T(112, 195, "Eₑₓ", 8))
    # (ii) parallel thermistor and R2 over R1
    o.append(T(340, 38, "(ii) Parallel thermistor", 8.5, color=BLUE))
    o.append(_line(268, 60, 268, 175))
    o.append(_line(412, 60, 412, 175))
    o.append(_res(290, 82, 0, length=38)); o.append(_res(390, 82, 0, length=38))
    o.append(_line(268, 60, 271, 60)); o.append(_line(309, 60, 371, 60))
    o.append(_line(409, 60, 412, 60))
    o.append(_line(268, 104, 412, 104))
    o.append(_res(340, 140, 0, length=52))
    o.append(_line(268, 175, 412, 175))
    o.append(T(290, 70, "Rₜ", 8)); o.append(T(390, 70, "R₂", 8))
    o.append(T(340, 160, "R₁", 8)); o.append(T(340, 195, "Eₑₓ", 8))
    # (iii) bridge
    o.append(T(560, 38, "(iii) Bridge", 8.5, color=BLUE))
    o.append(_bridge(560, 128, 62, ["Rₜ", "R₁", "R₂", "R₃"], tag, battery=False))
    o.append(_res(560, 215, 0, length=44))
    o.append(_line(498, 190, 538, 215)); o.append(_line(582, 215, 622, 190))
    o.append(_bat(560, 250, tag))
    o.append(T(560, 288, "R₄ + Eₑₓ", 8))
    return _caption("".join(o), 320,
                    "Hình 4.4: Các mạch cải thiện tính tuyến tính của cảm biến nhiệt độ",
                    "Figure 4.4: Circuits to improve linearity of thermistor",
                    "Ba mạch cải thiện tính tuyến tính: cảm biến mắc nối tiếp, mắc song song và trong cầu Wheatstone.",
                    "Three thermistor linearisation circuits: series, parallel and Wheatstone bridge arrangements")


@_reg
def fig_f0405():
    tag = "f0405"
    o = [_defs_for(tag)]
    o.append(_loop(330, 160, 155, 90,
                   [(330, 48, "Metal A"), (330, 282, "Metal B")],
                   ["t₂", "t₁"], "t₁ > t₂     t₁ − t₂ = t"))
    o.append(A(tag, 145, 160, 190, 160, color=RED, sw=1.0))
    o.append(T(130, 152, "Metal B", 8, anchor="end", color=RED))
    o.append(A(tag, 515, 160, 470, 160, color=RED, sw=1.0))
    o.append(T(530, 152, "Metal B", 8, anchor="start", color=RED))
    return _caption("".join(o), 330,
                    "Hình 4.5: Mạch nhiệt điện cơ bản",
                    "Figure 4.5: A basic thermocouple circuit",
                    "Vòng nhiệt điện gồm hai kim loại A và B với hai mối nối ở nhiệt độ t₁ và t₂.",
                    "Basic thermocouple loop of metals A and B with junctions at t₁ and t₂")


@_reg
def fig_f0406():
    tag = "f0406"
    o = [_defs_for(tag)]
    o.append(_ellipse(330, 150, 145, 75, sw=1.4))
    o.append(_circle(185, 150, 4, fill=INK, sw=0)); o.append(T(185, 136, "t₁", 9))
    o.append(_circle(475, 150, 4, fill=INK, sw=0)); o.append(T(475, 136, "t₂", 9))
    o.append(_rect(130, 128, 55, 44, fill="#eef3fb"))
    o.append(T(157, 148, "Metal C", 8))
    o.append(T(330, 58, "Metal A", 9))
    o.append(T(330, 250, "Metal B", 9))
    o.append(T(157, 205, "t₁ = t₂", 8.5, color=BLUE))
    return _caption("".join(o), 300,
                    "Hình 4.6: Định luật kim loại trung gian",
                    "Figure 4.6: Law of intermediate metals",
                    "Kim loại thứ ba C được nối vào mạch khi hai mối nối mới cùng nhiệt độ.",
                    "A third metal C inserted into the loop when the new junctions are at the same temperature")


@_reg
def fig_f0407():
    tag = "f0407"
    o = [_defs_for(tag)]
    o.append(T(330, 34, "t₁–t₂", 8.5, color=BLUE))
    o.append(_loop(330, 95, 110, 45,
                   [(330, 44, "Metal A"), (330, 145, "Metal B")],
                   ["t₁", "t₂"], "+e₁ − e₂"))
    o.append(T(205, 190, "t₂–t₃", 8.5, color=BLUE))
    o.append(_loop(205, 245, 92, 38,
                   [(205, 200, "Metal A"), (205, 295, "Metal B")],
                   ["t₂", "t₃"], "+e₂ − e₁"))
    o.append(T(480, 190, "t₁–t₃", 8.5, color=BLUE))
    o.append(_loop(480, 245, 92, 38,
                   [(480, 200, "Metal A"), (480, 295, "Metal B")],
                   ["t₁", "t₃"], "e₁ + e₂"))
    return _caption("".join(o), 350,
                    "Hình 4.7: Định luật nhiệt độ trung gian",
                    "Figure 4.7: Law of intermediate temperature",
                    "Ba vòng nhiệt điện cho thấy các emf trung gian cộng được khi cùng loại kim loại.",
                    "Three thermocouple loops showing intermediate emfs adding for the same metal pair")


@_reg
def fig_f0408():
    tag = "f0408"
    o = [_defs_for(tag)]
    o.append(_rect(225, 55, 230, 220, fill="#fbfaf7"))
    o.append(T(340, 42, "AD590", 10, weight="bold"))
    for x in (285, 395):
        for y in (110, 180):
            o.append(_rect(x - 22, y - 20, 44, 40, fill="#eef3fb"))
            o.append(T(x, y - 4, "Q", 9)); o.append(T(x, y + 12, "trans.", 6.5))
    o.append(T(235, 95, "Q₃", 8)); o.append(T(445, 95, "Q₄", 8))
    o.append(T(235, 165, "Q₂ ×8", 8)); o.append(T(445, 165, "Q₁", 8))
    o.append(_line(225, 110, 263, 110)); o.append(_line(307, 110, 373, 110))
    o.append(_line(417, 110, 455, 110))
    o.append(_line(225, 180, 263, 180)); o.append(_line(307, 180, 373, 180))
    o.append(_line(417, 180, 455, 180))
    o.append(_res(340, 250, 0, length=58))
    o.append(T(340, 228, "R = 358 Ω", 8.5))
    o.append(A(tag, 340, 285, 340, 320, color=RED))
    o.append(T(340, 335, "Vₜ", 9))
    o.append(T(80, 85, "4 V ≤ V ≤ 30 V", 8, anchor="start", color=GREEN))
    o.append(T(80, 115, "I(μA) = T(K)", 8, anchor="start", color=GREEN))
    o.append(T(80, 145, "−55°C ≤ T ≤ +150°C", 8, anchor="start", color=GREEN))
    o.append(T(80, 175, "218 K ≤ T ≤ +423 K", 8, anchor="start", color=GREEN))
    o.append(T(80, 205, "218 μA ≤ T ≤ 423 μA", 8, anchor="start", color=GREEN))
    return _caption("".join(o), 375,
                    "Hình 4.8: Cảm biến bán dẫn tại mối nối",
                    "Figure 4.8: Junction semiconductor sensor",
                    "Mạch AD590 gồm bốn transistor, điện trở 358 Ω và các giới hạn điện áp, dòng và nhiệt độ.",
                    "AD590 network with four transistors, a 358 Ω resistor and voltage, current and temperature limits")


@_reg
def fig_f0409():
    tag = "f0409"
    o = [_defs_for(tag)]
    # thermocouple loop
    o.append(_ellipse(205, 145, 110, 62, sw=1.3))
    o.append(_circle(95, 145, 4, fill=INK, sw=0)); o.append(T(95, 130, "Ref.", 8))
    o.append(_circle(315, 145, 4, fill=INK, sw=0)); o.append(T(315, 130, "Meas.", 8))
    o.append(T(120, 90, "Iron", 8)); o.append(T(290, 90, "Constantan", 8))
    # compensation block
    o.append(_rect(380, 70, 130, 150, fill="#eef3fb"))
    o.append(T(445, 92, "AD580", 9, weight="bold"))
    o.append(T(445, 112, "AD590 sensor", 8))
    o.append(_circle(445, 175, 16, fill="#fff")); o.append(T(445, 178, "Vₜ", 9))
    o.append(_line(315, 145, 380, 145)); o.append(_line(510, 145, 600, 145))
    o.append(T(600, 138, "eₒ", 9, anchor="start"))
    o.append(T(445, 245, "Nominal value 9135 Ω", 8))
    o.append(T(445, 265, "8.66 K + 1 K", 8, color=GREY))
    o.append(T(130, 245, "15°C < Tₐ < 35°C", 8, color=GREEN))
    o.append(T(130, 270, "7.5 V / 2.5 V", 8, color=GREEN))
    o.append(T(130, 295, "Rₐ = 52.3 Ω", 8, color=GREEN))
    return _caption("".join(o), 340,
                    "Hình 4.9: Bù mối nối lạnh dùng AD590",
                    "Figure 4.9: Cold junction compensation using AD590",
                    "Mạch nhiệt điện sắt–constantan được bù mối nối lạnh bằng cảm biến AD590 và điện trở chuẩn.",
                    "Iron–constantan thermocouple with cold-junction compensation by an AD590 sensor and standard resistor")


@_reg
def fig_f0410():
    tag = "f0410"
    o = [_defs_for(tag)]
    o.append(T(330, 35, "Thermopile — N measuring junctions", 10, weight="bold"))
    x0 = 90
    for i in range(5):
        x = x0 + i * 112
        o.append(_rect(x, 100, 82, 46, fill="#eef3fb"))
        o.append(T(x + 41, 118, "Metal A", 8))
        o.append(T(x + 41, 136, "Metal B", 8))
        o.append(_line(x, 146, x, 190))
        o.append(_line(x + 82, 100, x + 82, 62))
        o.append(T(x + 41, 175, str(i + 1), 8))
    o.append(_line(60, 190, 548, 190, sw=1.2))
    o.append(T(60, 207, "Measuring junction", 8, anchor="start", color=BLUE))
    o.append(T(548, 55, "Reference junction", 8, anchor="end", color=BLUE))
    o.append(A(tag, 548, 62, 620, 62, color=RED))
    o.append(T(624, 65, "Output", 8.5, anchor="start", color=RED))
    o.append(T(330, 250, "N junctions give N times the single thermocouple emf", 8.5))
    return _caption("".join(o), 290,
                    "Hình 4.10: Cầu nhiệt điện nhiều mối nối",
                    "Figure 4.10: A thermopile",
                    "Chuỗi N mối nối đo bằng nhau giữa hai đầu mối nối đo và mối nối chuẩn.",
                    "A chain of N measuring junctions between a common measuring end and a reference end")


@_reg
def fig_f0411():
    tag = "f0411"
    o = [_defs_for(tag)]
    o.append(_rect(170, 75, 340, 180, fill="#fbfaf7"))
    o.append(T(340, 60, "Sheath", 9))
    for x in (250, 430):
        o.append(_rect(x - 34, 105, 68, 42, fill="#eef3fb"))
        o.append(T(x - 16, 132, "N", 9, color=BLUE))
        o.append(T(x + 16, 132, "P", 9, color=RED))
    o.append(_line(170, 190, 510, 190, sw=1.2))
    o.append(_line(170, 205, 510, 205, sw=1.2, dash="4 3", color=GREY))
    o.append(_line(510, 190, 590, 190)); o.append(_line(510, 205, 590, 205))
    o.append(_line(590, 190, 590, 240, sw=1.5))
    o.append(_poly([(584, 240), (596, 240), (590, 254)], fill=INK, sw=0))
    o.append(T(590, 270, "Ground", 8))
    o.append(T(340, 235, "Extension shield A / Shield B", 8, color=GREY))
    return _caption("".join(o), 310,
                    "Hình 4.11: Mạch nối đất với mối nối đo nối đất tới vỏ bọc",
                    "Figure 4.11: Grounded circuit when measuring junctions are grounded to sheath",
                    "Hai cặp N–P trong vỏ bọc với dây dẫn mở rộng được che chắn và nối đất.",
                    "Two N–P pairs inside a sheath with shielded and grounded extension wires")


@_reg
def fig_f0412():
    tag = "f0412"
    o = [_defs_for(tag)]
    o.append(_rect(170, 75, 340, 180, fill="#fbfaf7"))
    o.append(T(340, 60, "Sheath", 9))
    for x in (250, 430):
        o.append(_rect(x - 34, 105, 68, 42, fill="#eef3fb"))
        o.append(T(x - 16, 132, "P", 9, color=RED))
        o.append(T(x + 16, 132, "N", 9, color=BLUE))
    o.append(_line(170, 190, 510, 190, sw=1.2))
    o.append(_line(170, 205, 510, 205, sw=1.2, dash="4 3", color=GREY))
    for x in (180, 510, 590):
        o.append(_line(x, 205, x, 240, sw=1.4))
        o.append(_poly([(x - 6, 240), (x + 6, 240), (x, 254)], fill=INK, sw=0))
    o.append(T(590, 270, "Single-point ground", 8))
    o.append(T(340, 235, "Shield A / Shield B", 8, color=GREY))
    return _caption("".join(o), 310,
                    "Hình 4.12: Mạch nối đất dùng với mối nối đo không nối đất",
                    "Figure 4.12: Grounded circuit to be used with ungrounded measuring junction",
                    "Mạch có mối nối đo không nối đất và nối đất tại một điểm duy nhất.",
                    "Circuit for an ungrounded measuring junction with a single-point ground")


@_reg
def fig_f0413():
    tag = "f0413"
    o = [_defs_for(tag)]
    o.append(_arrow(90, 275, 640, 275, sw=1.1))
    o.append(_arrow(90, 275, 90, 45, sw=1.1))
    o.append(T(640, 290, "°C", 8.5, anchor="end"))
    o.append(T(82, 42, "Rₜ/R₀", 8.5, anchor="end"))
    for v, lab in ((0.0, "200"), (0.4, "400"), (0.6, "600"),
                   (0.8, "800"), (1.0, "1000")):
        x = 90 + v * 550
        o.append(_line(x, 275, x, 280, sw=0.8))
        o.append(T(x, 294, lab, 7.5, color=GREY))
    for i in range(1, 8):
        y = 275 - i * 32
        o.append(_line(86, y, 90, y, sw=0.8))
        o.append(T(78, y + 2.5, str(i), 7.5, anchor="end", color=GREY))
    curves = [
        ("Nickel", lambda t: 1 + 5.6 * t * t, RED, ""),
        ("Copper", lambda t: 1 + 4.1 * t * t, BLUE, "5 4"),
        ("Platinum", lambda t: 1 + 2.6 * t * t, GREEN, "2 4"),
        ("Tungsten", lambda t: 1 + 1.6 * t * t, INK, "8 4"),
    ]
    for name, fn, color, dash in curves:
        pts = [(90 + 550 * i / 100.0,
                275 - min(7.0, fn(i / 100.0)) * 32) for i in range(101)]
        o.append(_poly(pts, sw=1.6, color=color, dash=dash))
        o.append(T(470 + curves.index((name, fn, color, dash)) * 0,
                   275 - min(7.0, fn(0.78)) * 32 - 10, name, 8,
                   anchor="end", color=color))
    return _caption("".join(o), 330,
                    "Hình 4.13: Đặc tính điện trở–nhiệt độ điển hình của kim loại",
                    "Figure 4.13: Typical resistance–temperature characteristics of metals",
                    "Đồ thị Rₜ/R₀ theo nhiệt độ với bốn đường nickel, copper, platinum và tungsten.",
                    "Plot of Rₜ/R₀ against temperature for nickel, copper, platinum and tungsten")


@_reg
def fig_f0414():
    tag = "f0414"
    o = [_defs_for(tag)]
    o.append(_bridge(330, 165, 105,
                     ["Rₜ", "R₁", "R₂", "R₃"], tag,
                     detector=True, centre="D"))
    o.append(T(330, 45, "Simple RTD bridge", 9, color=GREY))
    return _caption("".join(o), 350,
                    "Hình 4.14: Cầu Wheatstone đơn giản có RTD ở một nhánh",
                    "Figure 4.14: Simple Wheatstone bridge circuit with RTD in one arm",
                    "Cầu Wheatstone có RTD ở một nhánh, ba điện trở cố định và đầu dò D.",
                    "Wheatstone bridge with an RTD in one arm, three fixed resistors and detector D")


@_reg
def fig_f0415():
    tag = "f0415"
    o = [_defs_for(tag)]
    o.append(_bridge(330, 165, 105,
                     ["Rₜ", "R₁", "R₂", "R₃"], tag,
                     detector=True, centre="D"))
    o.append(_res(330, 322, 0, length=46))
    o.append(_line(225, 270, 307, 322)); o.append(_line(353, 322, 435, 270))
    o.append(T(330, 350, "R₄", 9))
    o.append(A(tag, 470, 100, 520, 100, color=BLUE))
    o.append(T(526, 103, "I₂", 9, anchor="start"))
    o.append(A(tag, 470, 230, 520, 230, color=BLUE))
    o.append(T(526, 233, "I₄", 9, anchor="start"))
    o.append(T(480, 300, "third lead to D", 8, color=GREEN))
    return _caption("".join(o), 395,
                    "Hình 4.15: RTD nối với cầu bằng ba dây",
                    "Figure 4.15: RTD is connected to the bridge by three wires",
                    "Mạch ba dây với RTD, cầu đo, dây dẫn thứ ba tới đầu dò và dòng I₂, I₄.",
                    "Three-wire RTD bridge with the third lead to the detector and currents I₂, I₄")


@_reg
def fig_f0416():
    tag = "f0416"
    o = [_defs_for(tag)]
    o.append(_bridge(330, 165, 105,
                     ["Rₚ₁", "R₃", "Rₚ₂", "R₄"], tag,
                     detector=True, centre="D"))
    o.append(_res(330, 322, 0, length=46))
    o.append(_line(225, 270, 307, 322)); o.append(_line(353, 322, 435, 270))
    o.append(T(330, 350, "Rₜ", 9))
    for x, lab in ((225, "1"), (435, "1′"), (225, "2"), (435, "2′")):
        o.append(T(x + (-8 if "′" not in lab else 8), 95, lab, 8, color=GREY))
    o.append(T(330, 65, "Switch 1–2 / 1′–2′ / 5", 8, color=GREEN))
    o.append(T(515, 165, "RP₂ sets R₃ = R₄", 8, anchor="start", color=BLUE))
    return _caption("".join(o), 395,
                    "Hình 4.16: Cầu Mueller",
                    "Figure 4.16: Mueller bridge",
                    "Cầu Mueller với RTD, công tắc đổi nhánh và các điện trở RP₁, RP₂ để triệt ảnh hưởng dây dẫn.",
                    "Mueller bridge with RTD, a switch and resistors RP₁, RP₂ for eliminating lead resistance")


@_reg
def fig_f0417():
    tag = "f0417"
    o = [_defs_for(tag)]
    o.append(_rect(215, 55, 250, 245, fill="#fbfaf7"))
    o.append(_ellipse(340, 178, 88, 105, fill="#fff", sw=1.2))
    o.append(_line(340, 73, 340, 285, sw=2.0, color=GREY))
    o.append(_line(250, 178, 430, 178, sw=2.0, color=GREY))
    for k in range(11):
        y = 92 + k * 17
        o.append(_circle(340 - 48, y, 7, fill="none", sw=1.0, color=RED))
        o.append(_circle(340 + 48, y, 7, fill="none", sw=1.0, color=RED))
    o.append(T(340, 42, "Platinum RTD element", 9, weight="bold"))
    o.append(A(tag, 500, 100, 430, 130, color=BLUE, sw=1.0))
    o.append(T(506, 96, "Mica cross form", 8, anchor="start"))
    o.append(A(tag, 500, 235, 405, 190, color=RED, sw=1.0))
    o.append(T(506, 238, "Platinum coil", 8, anchor="start", color=RED))
    o.append(A(tag, 150, 120, 255, 120, color=GREY, sw=1.0))
    o.append(T(144, 116, "Evacuated space", 8, anchor="end"))
    return _caption("".join(o), 340,
                    "Hình 4.17: Chi tiết cấu tạo của phần tử RTD platinum",
                    "Figure 4.17: Construction details of a platinum RTD element",
                    "Lõi RTD có giá mica chẻ rãnh, cuộn dây platinum và khoảng không khí chân không.",
                    "Cutaway RTD element with a notched mica cross, platinum coil and evacuated space")


@_reg
def fig_f0418():
    tag = "f0418"
    o = [_defs_for(tag)]
    o.append(_bridge(330, 165, 105,
                     ["R", "R", "2R", "2R(1+x)"], tag, centre="eₒ"))
    o.append(T(225, 50, "A", 9, color=GREEN))
    o.append(T(435, 50, "B", 9, color=GREEN))
    return _caption("".join(o), 350,
                    "Hình 4.18: Bài toán 1",
                    "Figure 4.18: Problem 1",
                    "Cầu đo có các nhánh R, R, 2R và 2R(1+x) dùng cho bài toán 1.",
                    "Bridge with arms R, R, 2R and 2R(1+x) used in Problem 1")


@_reg
def fig_f0419():
    tag = "f0419"
    o = [_defs_for(tag)]
    o.append(_line(180, 100, 330, 100)); o.append(_res(255, 100, 0, length=52))
    o.append(_line(180, 100, 180, 220)); o.append(_line(180, 220, 330, 220))
    o.append(_rect(330, 145, 56, 56, fill="#eef3fb"))
    o.append(T(358, 172, "op-amp", 7))
    o.append(_poly([(330, 145), (330, 205), (390, 175)], fill="#eef3fb", sw=1.1))
    o.append(_line(330, 100, 330, 160)); o.append(_line(330, 205, 330, 220))
    o.append(_res(390, 165, 90, length=54))
    o.append(_line(390, 220, 470, 220)); o.append(_line(470, 220, 470, 138))
    o.append(_line(390, 108, 470, 108)); o.append(_res(430, 220, 0, length=48))
    o.append(_line(470, 108, 500, 108))
    o.append(A(tag, 500, 108, 580, 108, color=RED))
    o.append(T(586, 111, "eₒ", 9, anchor="start"))
    o.append(T(255, 86, "R", 8)); o.append(T(390, 130, "R", 8))
    o.append(T(430, 245, "2R", 8)); o.append(T(390, 195, "2R(1+x)", 8))
    return _caption("".join(o), 330,
                    "Hình 4.19: Bài toán 1(c)",
                    "Figure 4.19: Problem 1(c)",
                    "Mạch khuếch đại thuật toán thay thế cầu đo trong bài toán 1(c).",
                    "Operational-amplifier circuit replacing the bridge in Problem 1(c)")


@_reg
def fig_f0420():
    tag = "f0420"
    o = [_defs_for(tag)]
    o.append(_line(70, 120, 610, 120, sw=1.3))
    for x in (70, 610):
        o.append(_circle(x, 120, 4, fill=INK, sw=0))
    o.append(T(70, 105, "A", 9)); o.append(T(610, 105, "B", 9))
    o.append(_res(175, 120, 0, length=58)); o.append(T(175, 96, "R₁", 8))
    o.append(_res(335, 120, 0, length=58)); o.append(T(335, 96, "R_G", 8))
    o.append(_res(500, 120, 0, length=58)); o.append(T(500, 96, "R₂", 8))
    o.append(_line(335, 120, 335, 210, sw=1.2, dash="4 3"))
    o.append(_rect(245, 210, 180, 44, fill="#eef3fb"))
    o.append(T(335, 228, "Galvanometer", 8))
    o.append(T(335, 238, "Iron-constantan", 7))
    o.append(_line(70, 120, 70, 60)); o.append(_line(610, 120, 610, 60))
    o.append(_bat(340, 60, tag, "1.215 V"))
    o.append(T(175, 265, "150°C", 8, color=BLUE))
    o.append(T(500, 265, "650°C", 8, color=BLUE))
    o.append(_line(175, 250, 500, 250, sw=1.0, color=BLUE))
    return _caption("".join(o), 320,
                    "Hình 4.20: Bài toán 5",
                    "Figure 4.20: Problem 5",
                    "Mạch chiết áp A–R₁–R_G–R₂–B với cặp nhiệt điện sắt–constantan và galvanometer.",
                    "Potentiometer A–R₁–R_G–R₂–B with an iron-constantan thermocouple and galvanometer")
