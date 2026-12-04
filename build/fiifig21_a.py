# -*- coding: utf-8 -*-
"""Vector redraws of FII Unit 21 objective-question Figures 1 through 9.

Source: *Fundamentals of Industrial Instrumentation*, Dr. Alok Barua,
Wiley India, 2011 — printed pp. 296, 297, 298, 299 and 301.  Every printed
symbol is retained; short VI/EN glosses sit on separate lines.  Each
callable returns the standard five-tuple through ``vfig._fig()``.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _circle, _fig, _line, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    """Register the callable so FII figure QA can call ``FIGS[name]()``."""
    FIGS[f.__name__] = f
    return f


# Entity assembled from its code point so the source keeps zero raw
# ampersands while every generated SVG stays XML-valid.
AMP = chr(38) + "amp;"


def esc(s):
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP)
    return s.replace(chr(1), AMP)


def T(x, y, s, size=7, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def BL(x, y, vi, en, fs=6.0, gap=8.0, anchor="middle"):
    """Bilingual label: VI above, EN below."""
    return (T(x, y, vi, fs, anchor=anchor)
            + T(x, y + gap, en, fs, anchor=anchor, color=GREY))


def _lbox(x, y, w, h, lines, fill="#eef3fb", fs=6.0, sw=1.0, stroke=INK):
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


# ---------------------------------------------------------------- drawing
def _head(x, y, dx, dy, size=5.0, color=INK):
    """Filled arrowhead whose tip is at (x, y)."""
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    b = (x - ux * size + nx * size * 0.42, y - uy * size + ny * size * 0.42)
    c = (x - ux * size - nx * size * 0.42, y - uy * size - ny * size * 0.42)
    return _poly([(x, y), b, c], fill=color, sw=0)


def _terminal(x, y, r=3.6):
    return _circle(x, y, r, fill="#ffffff", sw=1.1)


def _ground(x, y, w=12, color=INK):
    o = [_line(x, y - 9, x, y, sw=1.1, color=color)]
    for i, k in enumerate((1.0, 0.66, 0.33)):
        yy = y + i * 3.2
        o.append(_line(x - w * k / 2.0, yy, x + w * k / 2.0, yy,
                       sw=1.1, color=color))
    return "".join(o)


def _zig(x0, y0, x1, y1, teeth=6, amp=4, color=INK):
    """Zig-zag resistor between two points."""
    pts = [(x0, y0)]
    dx, dy = x1 - x0, y1 - y0
    L = max(1.0, math.hypot(dx, dy))
    for i in range(1, teeth):
        t = i / float(teeth)
        side = amp * (1 if i % 2 else -1)
        pts.append((x0 + dx * t - dy / L * side,
                    y0 + dy * t + dx / L * side))
    pts.append((x1, y1))
    return _poly(pts, sw=1.1, color=color)


def _cap(x1, y1, x2, y2, frac=0.5, gap=7, plate=13, color=INK):
    """Capacitor inserted in an arbitrary wire segment."""
    dx, dy = x2 - x1, y2 - y1
    L = max(1.0, math.hypot(dx, dy))
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    cx, cy = x1 + dx * frac, y1 + dy * frac
    p1 = (cx - ux * gap / 2.0, cy - uy * gap / 2.0)
    p2 = (cx + ux * gap / 2.0, cy + uy * gap / 2.0)
    o = [_line(x1, y1, p1[0], p1[1], sw=1.1, color=color),
         _line(p2[0], p2[1], x2, y2, sw=1.1, color=color)]
    for px, py in (p1, p2):
        o.append(_line(px - nx * plate / 2.0, py - ny * plate / 2.0,
                       px + nx * plate / 2.0, py + ny * plate / 2.0,
                       sw=1.2, color=color))
    return "".join(o)


def _opamp(x, y, w, h, color=INK):
    """Triangle with its tip at (x+w, y+h/2); input signs are separate text."""
    return _poly([(x, y), (x, y + h), (x + w, y + h / 2.0)],
                 fill="#ffffff", sw=1.3, color=color, close=True)


def _or_gate(x, y, w, h, color=INK):
    """OR outline; inputs at y+h*0.25 and y+h*0.75, output at y+h/2."""
    d = ("M %s,%s C %s,%s %s,%s %s,%s "
         "C %s,%s %s,%s %s,%s C %s,%s %s,%s %s,%s Z"
         % (x + 12, y, x + w * 0.42, y, x + w * 0.80, y + h * 0.12,
            x + w, y + h / 2.0,
            x + w * 0.80, y + h * 0.88, x + w * 0.42, y + h,
            x + 12, y + h,
            x + w * 0.28, y + h * 0.72, x + w * 0.28, y + h * 0.28,
            x + 12, y))
    return '<path d="%s" fill="#ffffff" stroke="%s" stroke-width="1.2"/>' % (d, color)


def _xor_gate(x, y, w, h, color=INK):
    return (_or_gate(x + 8, y, w - 8, h, color)
            + '<path d="M %s,%s C %s,%s %s,%s %s,%s" fill="none" '
              'stroke="%s" stroke-width="1.2"/>'
              % (x + 4, y, x + 16, y + h * 0.28, x + 16, y + h * 0.72,
                 x + 4, y + h, color))


def _and_gate(x, y, w, h, color=INK):
    d = ("M %s,%s L %s,%s C %s,%s %s,%s %s,%s "
         "C %s,%s %s,%s %s,%s L %s,%s Z"
         % (x, y, x + w * 0.44, y,
            x + w * 0.86, y, x + w, y + h * 0.22, x + w, y + h / 2.0,
            x + w, y + h * 0.78, x + w * 0.86, y + h, x + w * 0.44, y + h,
            x, y + h))
    return '<path d="%s" fill="#ffffff" stroke="%s" stroke-width="1.2"/>' % (d, color)


def _title(vi, en):
    return T(340, 26, vi + " / " + en, 7.8, weight="600")


# ------------------------------------------------------------------ 21-1
@_reg
def fig_f211():
    """Figure 1 · Q7: 2 A source in parallel with 10 Ω and load R_L."""
    o = [_title("Hình 1 · Câu hỏi 7", "Figure 1 · Question 7")]
    o.append(_line(180, 96, 500, 96, sw=1.3))
    o.append(_line(180, 216, 500, 216, sw=1.3))

    o.append(_circle(180, 156, 24, fill="#ffffff", sw=1.3))
    o.append(_line(180, 170, 180, 142, sw=1.2))
    o.append(_head(180, 139, 0, -1, size=5.4))
    o.append(T(140, 152, "2 A", 8.5, anchor="end", weight="600"))
    o.append(BL(140, 168, "Nguồn dòng", "Current source",
                fs=6.0, gap=8.0, anchor="end"))

    o.append(_line(340, 96, 340, 122, sw=1.2))
    o.append(_zig(340, 122, 340, 190, teeth=6, amp=5))
    o.append(_line(340, 190, 340, 216, sw=1.2))
    o.append(T(360, 150, "10 Ω", 8.5, anchor="start", weight="600"))
    o.append(BL(360, 166, "Điện trở", "Resistor",
                fs=6.0, gap=8.0, anchor="start"))

    o.append(_line(500, 96, 500, 122, sw=1.2))
    o.append(_zig(500, 122, 500, 190, teeth=6, amp=5))
    o.append(_line(500, 190, 500, 216, sw=1.2))
    o.append(T(520, 150, "R<sub>L</sub>", 8.5, anchor="start", weight="600"))
    o.append(BL(520, 166, "Tải", "Load",
                fs=6.0, gap=8.0, anchor="start"))

    o.append(T(340, 256, "Nguồn dòng 2 A song song với 10 Ω và tải R<sub>L</sub>", 6.4))
    o.append(T(340, 268, "2 A source in parallel with 10 Ω and load R<sub>L</sub>",
               6.4, color=GREY))
    return _finish(
        280, o,
        "Hình 1 · Câu hỏi trắc nghiệm 7.",
        "Figure 1 Objective type question 7.",
        "Sơ đồ ba nhánh song song: nguồn dòng 2 A ở nhánh trái, điện trở 10 Ω ở nhánh giữa và "
        "tải R_L ở nhánh phải, nối với nhau bằng hai thanh dẫn ngang",
        "Three parallel branches: a 2 A current source on the left branch, a 10 Ω resistor in "
        "the middle branch and a load R_L on the right branch, joined by top and bottom rails")


# ------------------------------------------------------------------ 21-2
@_reg
def fig_f212():
    """Figure 2 · Q8: AC bridge with detector D and unknown element X."""
    o = [_title("Hình 2 · Câu hỏi 8", "Figure 2 · Question 8")]

    # Source on the top branch, between the left and right bridge nodes.
    o.append(_line(230, 80, 322, 80, sw=1.3))
    o.append(_line(358, 80, 450, 80, sw=1.3))
    o.append(_circle(340, 80, 17, fill="#ffffff", sw=1.2))
    o.append(_poly([(331, 80), (335, 75), (339, 80), (343, 85), (349, 80)],
                   sw=1.0))
    o.append(_line(230, 80, 230, 180, sw=1.3))
    o.append(_line(450, 80, 450, 180, sw=1.3))
    o.append(BL(340, 45, "Nguồn xoay chiều", "AC source", fs=6.0, gap=8.0))

    T0 = (340, 120)
    L = (230, 180)
    R = (450, 180)
    B = (340, 258)

    # Top-left arm: capacitor.
    o.append(_cap(L[0], L[1], T0[0], T0[1], frac=0.52, gap=8, plate=14))
    # Top-right arm: the box labelled X.
    o.append(_line(347, 127, 370, 150, sw=1.2))
    o.append('<rect x="374" y="134" width="31" height="26" fill="#ffffff" '
             'stroke="%s" stroke-width="1.2" transform="rotate(45 389.5 147)"/>'
             % INK)
    o.append(_line(408, 162, 443, 177, sw=1.2))
    o.append(T(390, 150, "X", 8.5, weight="600"))

    # Bottom-left arm: zig-zag resistor.
    o.append(_line(L[0], L[1], 250, 192, sw=1.2))
    o.append(_zig(250, 192, 320, 240, teeth=6, amp=4))
    o.append(_line(320, 240, B[0], B[1], sw=1.2))
    # Bottom-right arm: zig-zag resistor in series with a capacitor.
    o.append(_line(B[0], B[1], 362, 244, sw=1.2))
    o.append(_zig(362, 244, 419, 206, teeth=5, amp=4))
    o.append(_cap(419, 206, R[0], R[1], frac=0.62, gap=8, plate=13))

    # Detector on the vertical diagonal.
    o.append(_line(T0[0], T0[1], 340, 170, sw=1.2))
    o.append(_circle(340, 188, 18, fill="#ffffff", sw=1.2))
    o.append(T(340, 191, "D", 8.5))
    o.append(_line(340, 206, B[0], B[1], sw=1.2))

    o.append(T(490, 140, "X", 8.0, anchor="start", weight="600"))
    o.append(BL(490, 156, "Phần tử cần xác định", "Unknown element",
                fs=6.0, gap=8.0, anchor="start"))
    o.append(T(490, 205, "D", 8.0, anchor="start", weight="600"))
    o.append(BL(490, 221, "Máy phát hiện", "Detector",
                fs=6.0, gap=8.0, anchor="start"))
    o.append(T(340, 294, "Cầu xoay chiều với đầu dò D và phần tử X", 6.4))
    o.append(T(340, 306, "AC bridge with detector D and unknown element X",
               6.4, color=GREY))
    return _finish(
        320, o,
        "Hình 2 · Câu hỏi trắc nghiệm 8.",
        "Figure 2 Objective type question 8.",
        "Cầu xoay chiều hình thoi: nguồn AC nối giữa hai đỉnh trái và phải, máy phát hiện D nối "
        "trên đường chéo đứng, các nhánh gồm tụ điện, điện trở, phần tử X và nhánh nối tiếp "
        "điện trở với tụ điện",
        "AC bridge drawn as a diamond: the source joins the left and right nodes, detector D lies "
        "on the vertical diagonal, and the arms carry a capacitor, a resistor, the element X and "
        "a resistor in series with a capacitor")


# ------------------------------------------------------------------ 21-3
@_reg
def fig_f213():
    """Figure 3 · Q12: 40 V source, 200 Ω and 300 Ω with voltmeter V."""
    o = [_title("Hình 3 · Câu hỏi 12", "Figure 3 · Question 12")]

    o.append(_line(180, 100, 265, 100, sw=1.3))
    o.append(_zig(265, 100, 365, 100, teeth=7, amp=5))
    o.append(_line(365, 100, 500, 100, sw=1.3))
    o.append(_line(180, 230, 500, 230, sw=1.3))

    # Battery on the left branch.
    o.append(_line(180, 100, 180, 155, sw=1.3))
    o.append(_line(166, 155, 194, 155, sw=1.4))
    o.append(_line(172, 167, 188, 167, sw=1.4))
    o.append(_line(180, 167, 180, 230, sw=1.3))

    # Middle vertical 300 Ω resistor with the two current arrows.
    o.append(_line(370, 100, 370, 126, sw=1.2))
    o.append(_zig(370, 126, 370, 204, teeth=6, amp=5))
    o.append(_line(370, 204, 370, 230, sw=1.2))
    o.append(_line(395, 100, 372, 100, sw=1.1))
    o.append(_head(370, 100, -1, 0, size=4.6))
    o.append(_line(395, 230, 372, 230, sw=1.1))
    o.append(_head(370, 230, -1, 0, size=4.6))

    # Voltmeter in the right branch.
    o.append(_line(500, 100, 500, 147, sw=1.2))
    o.append(_circle(500, 165, 18, fill="#ffffff", sw=1.2))
    o.append(T(500, 169, "V", 9))
    o.append(_line(500, 183, 500, 230, sw=1.2))

    o.append(T(145, 158, "40 V", 8.5, anchor="end", weight="600"))
    o.append(BL(145, 174, "Nguồn", "Source", fs=6.0, gap=8.0, anchor="end"))
    o.append(T(315, 86, "200 Ω", 8.5, weight="600"))
    o.append(BL(315, 68, "Điện trở", "Resistor", fs=6.0, gap=8.0))
    o.append(T(392, 158, "300 Ω", 8.5, anchor="start", weight="600"))
    o.append(BL(392, 174, "Điện trở", "Resistor",
                fs=6.0, gap=8.0, anchor="start"))
    o.append(T(560, 158, "V", 8.0, anchor="start", weight="600"))
    o.append(BL(560, 174, "Vôn kế", "Voltmeter",
                fs=6.0, gap=8.0, anchor="start"))

    o.append(T(340, 260, "Nguồn 40 V với 200 Ω, 300 Ω và vôn kế V", 6.4))
    o.append(T(340, 272, "40 V source with 200 Ω, 300 Ω and voltmeter V",
               6.4, color=GREY))
    return _finish(
        290, o,
        "Hình 3 · Câu hỏi trắc nghiệm 12.",
        "Figure 3 Objective type question 12.",
        "Mạch một vòng với nguồn 40 V ở nhánh trái, điện trở 200 Ω trên nhánh trên, "
        "điện trở 300 Ω ở nhánh giữa và vôn kế V ở nhánh phải; mũi tên chỉ chiều dòng qua 300 Ω",
        "Single-loop circuit with a 40 V source on the left, a 200 Ω resistor on the top branch, "
        "a 300 Ω resistor in the middle branch and a voltmeter V on the right branch; arrows "
        "show current direction through the 300 Ω resistor")


# ------------------------------------------------------------------ 21-4
@_reg
def fig_f214():
    """Figure 4 · Q13: v_i, series 1 MΩ and 1 MΩ parallel with 1 μF."""
    o = [_title("Hình 4 · Câu hỏi 13", "Figure 4 · Question 13")]

    o.append(_circle(160, 170, 22, fill="#ffffff", sw=1.2))
    o.append(_line(160, 148, 160, 100, sw=1.2))
    o.append(_line(160, 192, 160, 240, sw=1.2))
    o.append(_line(160, 240, 505, 240, sw=1.3))
    o.append(_line(160, 100, 270, 100, sw=1.2))
    o.append(_zig(270, 100, 390, 100, teeth=7, amp=5))
    o.append(_line(390, 100, 505, 100, sw=1.2))

    # Right branch: 1 MΩ in parallel with 1 μF.
    o.append(_line(505, 100, 505, 130, sw=1.2))
    o.append(_line(505, 210, 505, 240, sw=1.2))
    o.append(_line(470, 130, 540, 130, sw=1.2))
    o.append(_line(470, 210, 540, 210, sw=1.2))
    o.append(_line(480, 130, 480, 148, sw=1.2))
    o.append(_zig(480, 148, 480, 192, teeth=6, amp=4))
    o.append(_line(480, 192, 480, 210, sw=1.2))
    o.append(_cap(530, 130, 530, 210, frac=0.5, gap=8, plate=13))

    o.append(T(190, 164, "v<sub>i</sub>", 8.5, anchor="start", weight="600"))
    o.append(BL(190, 180, "Điện áp vào", "Input voltage",
                fs=6.0, gap=8.0, anchor="start"))
    o.append(T(330, 82, "1 MΩ", 8.5, weight="600"))
    o.append(BL(330, 64, "Điện trở nối tiếp", "Series resistor", fs=6.0, gap=8.0))
    o.append(T(456, 158, "1 MΩ", 8.5, anchor="end", weight="600"))
    o.append(BL(456, 174, "Điện trở", "Resistor",
                fs=6.0, gap=8.0, anchor="end"))
    o.append(T(552, 158, "1 μF", 8.5, anchor="start", weight="600"))
    o.append(BL(552, 174, "Tụ điện", "Capacitor",
                fs=6.0, gap=8.0, anchor="start"))

    o.append(T(340, 266, "Hằng số thời gian của mạch RC", 6.4))
    o.append(T(340, 278, "Time constant of the RC circuit", 6.4, color=GREY))
    return _finish(
        295, o,
        "Hình 4 · Câu hỏi trắc nghiệm 13.",
        "Figure 4 Objective type question 13.",
        "Nguồn v_i nối tiếp điện trở 1 MΩ, sau đó là nhánh song song gồm điện trở 1 MΩ và "
        "tụ điện 1 μF ở phía bên phải",
        "Source v_i in series with a 1 MΩ resistor, feeding a right-hand parallel branch of a "
        "1 MΩ resistor and a 1 μF capacitor")


# ------------------------------------------------------------------ 21-5
@_reg
def fig_f215():
    """Figure 5 · Q18: four-arm bridge with two R(1+x), two R, I and e_o."""
    o = [_title("Hình 5 · Câu hỏi 18", "Figure 5 · Question 18")]

    T0 = (340, 80)
    L = (190, 170)
    R = (490, 170)
    B = (340, 250)

    # Upper-left arm: R(1+x) inside a circle.
    o.append(_line(T0[0], T0[1], 300, 112, sw=1.2))
    o.append(_circle(266, 126, 25, fill="#ffffff", sw=1.2))
    o.append(_zig(248, 121, 284, 131, teeth=5, amp=4))
    o.append(_line(241, 140, L[0], L[1], sw=1.2))
    # Upper-right arm: plain R.
    o.append(_line(T0[0], T0[1], 378, 110, sw=1.2))
    o.append(_zig(378, 110, 470, 161, teeth=6, amp=4))
    o.append(_line(470, 161, R[0], R[1], sw=1.2))
    # Lower-left arm: plain R.
    o.append(_line(L[0], L[1], 222, 188, sw=1.2))
    o.append(_zig(222, 188, 316, 239, teeth=6, amp=4))
    o.append(_line(316, 239, B[0], B[1], sw=1.2))
    # Lower-right arm: R(1+x) inside a circle.
    o.append(_line(B[0], B[1], 378, 235, sw=1.2))
    o.append(_circle(414, 220, 25, fill="#ffffff", sw=1.2))
    o.append(_zig(396, 214, 432, 226, teeth=5, amp=4))
    o.append(_line(439, 213, R[0], R[1], sw=1.2))

    # Output terminals on the vertical diagonal.
    o.append(_line(T0[0], T0[1], 340, 128, sw=1.2))
    o.append(_terminal(340, 136))
    o.append(_terminal(340, 210))
    o.append(_line(340, 218, B[0], B[1], sw=1.2))

    # Current source on the bottom outer branch.
    o.append(_line(L[0], L[1], 190, 308, sw=1.2))
    o.append(_line(190, 308, 323, 308, sw=1.2))
    o.append(_circle(331, 308, 17, fill="#ffffff", sw=1.2))
    o.append(_circle(349, 308, 17, fill="#ffffff", sw=1.2))
    o.append(_line(357, 308, 490, 308, sw=1.2))
    o.append(_line(490, 308, R[0], R[1], sw=1.2))

    o.append(T(222, 102, "R(1+x)", 8.0, anchor="end", weight="600"))
    o.append(BL(222, 118, "Nhánh biến đổi", "Changed arm",
                fs=6.0, gap=8.0, anchor="end"))
    o.append(T(425, 112, "R", 8.5, anchor="start", weight="600"))
    o.append(BL(425, 128, "Điện trở", "Resistor",
                fs=6.0, gap=8.0, anchor="start"))
    o.append(T(252, 218, "R", 8.5, anchor="end", weight="600"))
    o.append(BL(252, 234, "Điện trở", "Resistor",
                fs=6.0, gap=8.0, anchor="end"))
    o.append(T(452, 244, "R(1+x)", 8.0, anchor="start", weight="600"))
    o.append(BL(452, 260, "Nhánh biến đổi", "Changed arm",
                fs=6.0, gap=8.0, anchor="start"))
    o.append(T(366, 165, "e<sub>o</sub>", 8.5, anchor="start", weight="600"))
    o.append(BL(366, 181, "Điện áp ra", "Output voltage",
                fs=6.0, gap=8.0, anchor="start"))
    o.append(T(340, 278, "I", 8.5, weight="600"))
    o.append(BL(340, 340, "Nguồn dòng", "Current source", fs=6.0, gap=8.0))

    o.append(T(340, 364, "Cầu bốn nhánh với dòng I và điện áp mất cân bằng e_o", 6.4))
    o.append(T(340, 376, "Four-arm bridge with current I and unbalance voltage e_o",
               6.4, color=GREY))
    return _finish(
        390, o,
        "Hình 5 · Câu hỏi trắc nghiệm 18.",
        "Figure 5 Objective type question 18.",
        "Cầu bốn nhánh: hai nhánh chứa điện trở R(1+x) trong vòng tròn, hai nhánh chứa R, "
        "nguồn dòng I ở đáy và điện áp ra e_o giữa hai cực trên đường chéo đứng",
        "Four-arm bridge: two arms carry R(1+x) resistors drawn inside circles, two carry plain "
        "R resistors, a current source I closes the bottom branch and e_o is taken between two "
        "terminals on the vertical diagonal")


# ------------------------------------------------------------------ 21-6
@_reg
def fig_f216():
    """Figure 6 · Q19: op-amp differentiator with C, R_1 and feedback R."""
    o = [_title("Hình 6 · Câu hỏi 19", "Figure 6 · Question 19")]

    # Input network: e_i node, series C with parallel R_1.
    o.append(_line(200, 130, 252, 130, sw=1.2))
    o.append(_cap(252, 130, 290, 130, frac=0.5, gap=7, plate=13))
    o.append(_line(290, 130, 360, 130, sw=1.2))
    o.append(_line(232, 130, 232, 170, sw=1.2))
    o.append(_zig(232, 170, 290, 170, teeth=5, amp=4))
    o.append(_line(290, 170, 290, 130, sw=1.2))
    o.append(_head(200, 130, 0, -1, size=5.2))
    o.append(_line(200, 130, 200, 235, sw=1.2))
    o.append(_ground(200, 245, w=12))

    # Op-amp and feedback resistor.
    o.append(_opamp(360, 108, 140, 124))
    o.append(T(378, 139, "−", 9))
    o.append(T(378, 205, "+", 9))
    o.append(_line(360, 90, 360, 130, sw=1.2))
    o.append(_zig(360, 90, 450, 90, teeth=6, amp=4))
    o.append(_line(450, 90, 450, 170, sw=1.2))
    o.append(_line(450, 170, 500, 170, sw=1.2))

    # Non-inverting input grounded.
    o.append(_line(360, 204, 330, 204, sw=1.2))
    o.append(_line(330, 204, 330, 235, sw=1.2))
    o.append(_ground(330, 245, w=12))

    # Output e_o with its ground reference.
    o.append(_line(500, 170, 566, 170, sw=1.2))
    o.append(_terminal(548, 170))
    o.append(_line(548, 170, 548, 235, sw=1.2))
    o.append(_ground(548, 245, w=12))

    o.append(T(271, 114, "C", 8.5, weight="600"))
    o.append(T(261, 190, "R<sub>1</sub>", 8.5, weight="600"))
    o.append(T(405, 78, "R", 8.5, weight="600"))
    o.append(T(165, 178, "e<sub>i</sub>", 8.5, anchor="end", weight="600"))
    o.append(BL(165, 194, "Điện áp vào", "Input",
                fs=6.0, gap=8.0, anchor="end"))
    o.append(T(580, 162, "e<sub>o</sub>", 8.5, anchor="start", weight="600"))
    o.append(BL(580, 178, "Điện áp ra", "Output",
                fs=6.0, gap=8.0, anchor="start"))
    o.append(BL(271, 150, "Tụ điện", "Capacitor", fs=6.0, gap=8.0))
    o.append(BL(261, 206, "Điện trở", "Resistor", fs=6.0, gap=8.0))
    o.append(BL(405, 106, "Hồi tiếp", "Feedback", fs=6.0, gap=8.0))

    o.append(T(340, 268, "Bộ vi phân dùng op-amp", 6.4))
    o.append(T(340, 280, "Op-amp differentiator circuit", 6.4, color=GREY))
    return _finish(
        295, o,
        "Hình 6 · Câu hỏi trắc nghiệm 19.",
        "Figure 6 Objective type question 19.",
        "Bộ khuếch đại thuật toán có tụ C nối tiếp với đầu vào âm, điện trở R_1 song song với tụ, "
        "điện trở R hồi tiếp từ đầu ra, đầu dương nối đất, đầu vào e_i và đầu ra e_o",
        "Operational amplifier with a series capacitor C at the inverting input, R_1 in parallel "
        "with it, feedback resistor R from output, grounded non-inverting input, input e_i and "
        "output e_o")


# ------------------------------------------------------------------ 21-7
@_reg
def fig_f217():
    """Figure 7 · Q22: op-amp with 10 K input and 10 K feedback resistors."""
    o = [_title("Hình 7 · Câu hỏi 22", "Figure 7 · Question 22")]

    o.append(_line(120, 180, 250, 180, sw=1.3))
    o.append(_line(250, 180, 250, 140, sw=1.2))
    o.append(_line(250, 140, 275, 140, sw=1.2))
    o.append(_zig(275, 140, 355, 140, teeth=6, amp=4))
    o.append(_line(355, 140, 380, 140, sw=1.2))

    o.append(_line(250, 180, 330, 180, sw=1.2))
    o.append(_line(330, 180, 330, 218, sw=1.2))
    o.append(_line(330, 218, 380, 218, sw=1.2))

    o.append(_opamp(380, 120, 140, 120))
    o.append(T(397, 149, "−", 9))
    o.append(T(397, 212, "+", 9))

    o.append(_line(368, 140, 368, 88, sw=1.2))
    o.append(_zig(368, 88, 460, 88, teeth=6, amp=4))
    o.append(_line(460, 88, 460, 180, sw=1.2))
    o.append(_line(460, 180, 520, 180, sw=1.2))
    o.append(_line(520, 180, 620, 180, sw=1.3))

    o.append(T(108, 176, "v<sub>i</sub>", 8.5, anchor="end", weight="600"))
    o.append(BL(108, 192, "Điện áp vào", "Input",
                fs=6.0, gap=8.0, anchor="end"))
    o.append(T(315, 128, "10 K", 8.0, weight="600"))
    o.append(BL(315, 112, "Điện trở vào", "Input resistor", fs=6.0, gap=8.0))
    o.append(T(414, 76, "10 K", 8.0, weight="600"))
    o.append(BL(414, 60, "Hồi tiếp", "Feedback", fs=6.0, gap=8.0))
    o.append(T(606, 166, "v<sub>o</sub>", 8.5, anchor="end", weight="600"))
    o.append(BL(606, 182, "Điện áp ra", "Output",
                fs=6.0, gap=8.0, anchor="end"))

    o.append(T(340, 252, "Khuếch đại có hai điện trở 10 K", 6.4))
    o.append(T(340, 264, "Amplifier with two 10 K resistors", 6.4, color=GREY))
    return _finish(
        280, o,
        "Hình 7 · Câu hỏi trắc nghiệm 22.",
        "Figure 7 Objective type question 22.",
        "Op-amp có v_i nối thẳng vào đầu dương và qua điện trở 10 K tới đầu âm; điện trở 10 K "
        "khác hồi tiếp từ đầu ra v_o về đầu âm",
        "Op-amp with v_i fed directly to the non-inverting input and through a 10 K resistor to "
        "the inverting input; a second 10 K resistor feeds v_o back to the inverting input")


# ------------------------------------------------------------------ 21-8
@_reg
def fig_f218():
    """Figure 8 · Q30: OR gate A,B->D and AND gate A,B->C."""
    o = [_title("Hình 8 · Câu hỏi 30", "Figure 8 · Question 30")]

    # Inputs A and B with their taps down to the AND gate.
    o.append(_line(150, 81, 335, 81, sw=1.2))
    o.append(_line(150, 110, 335, 110, sw=1.2))
    o.append(_line(250, 81, 250, 206, sw=1.2))
    o.append(_line(250, 206, 335, 206, sw=1.2))
    o.append(_line(290, 110, 290, 242, sw=1.2))
    o.append(_line(290, 242, 335, 242, sw=1.2))

    o.append(_or_gate(335, 66, 105, 58))
    o.append(_line(440, 95, 560, 95, sw=1.2))
    o.append(_and_gate(335, 188, 105, 72))
    o.append(_line(440, 224, 560, 224, sw=1.2))

    o.append(T(140, 85, "A", 8.5, anchor="end", weight="600"))
    o.append(T(140, 114, "B", 8.5, anchor="end", weight="600"))
    o.append(T(574, 99, "D", 8.5, anchor="start", weight="600"))
    o.append(T(574, 228, "C", 8.5, anchor="start", weight="600"))
    o.append(BL(388, 142, "Cổng HOẶC", "OR gate", fs=6.0, gap=8.0))
    o.append(BL(388, 278, "Cổng VÀ", "AND gate", fs=6.0, gap=8.0))
    o.append(BL(140, 174, "Hai đầu vào", "Two inputs",
                fs=6.0, gap=8.0, anchor="end"))

    o.append(T(340, 304, "A, B qua cổng HOẶC cho D và qua cổng VÀ cho C", 6.4))
    o.append(T(340, 316, "A, B through an OR gate to D and an AND gate to C",
               6.4, color=GREY))
    return _finish(
        330, o,
        "Hình 8 · Câu hỏi trắc nghiệm 30.",
        "Figure 8 Objective type question 30.",
        "Hai đầu vào A và B đồng thời vào cổng OR ở trên cho ra D và cổng AND ở dưới cho ra C",
        "Two inputs A and B feed the upper OR gate giving D and the lower AND gate giving C")


# ------------------------------------------------------------------ 21-9
@_reg
def fig_f219():
    """Figure 9 · Q31: XOR network with inverter, feedback and P' input."""
    o = [_title("Hình 9 · Câu hỏi 31", "Figure 9 · Question 31")]

    # First stage: XOR(A,B) and XOR(C,D).
    o.append(_line(150, 70, 268, 70, sw=1.2))
    o.append(_line(150, 110, 268, 110, sw=1.2))
    o.append(_xor_gate(268, 48, 78, 84))
    o.append(_poly([(354, 90), (400, 90), (400, 109), (430, 109)], sw=1.2))
    o.append(_line(150, 180, 268, 180, sw=1.2))
    o.append(_line(150, 220, 268, 220, sw=1.2))
    o.append(_xor_gate(268, 158, 78, 84))
    o.append(_poly([(354, 200), (430, 200), (430, 151)], sw=1.2))

    # Second stage XOR, inverter and feedback loop.
    o.append(_xor_gate(430, 88, 78, 84))
    o.append(_line(516, 130, 532, 130, sw=1.2))
    o.append(_poly([(532, 112), (532, 148), (562, 130)],
                   fill="#ffffff", sw=1.2, close=True))
    o.append(_circle(568, 130, 6, fill="#ffffff", sw=1.2))
    o.append(_line(574, 130, 620, 130, sw=1.2))
    o.append(_line(620, 130, 620, 285, sw=1.2))
    o.append(_line(620, 285, 430, 285, sw=1.2))

    # Final XOR with P' input and output P.
    o.append(_xor_gate(430, 264, 78, 84))
    o.append(_line(150, 327, 430, 327, sw=1.2))
    o.append(_line(516, 306, 600, 306, sw=1.2))

    o.append(T(140, 74, "A", 8.5, anchor="end", weight="600"))
    o.append(T(140, 114, "B", 8.5, anchor="end", weight="600"))
    o.append(T(140, 184, "C", 8.5, anchor="end", weight="600"))
    o.append(T(140, 224, "D", 8.5, anchor="end", weight="600"))
    o.append(T(140, 324, "P′", 8.5, anchor="end", weight="600"))
    o.append(T(614, 300, "P", 8.5, anchor="start", weight="600"))
    o.append(BL(305, 32, "Cổng XOR tầng 1", "First XOR pair", fs=6.0, gap=8.0))
    o.append(BL(470, 74, "Cổng XOR tầng 2", "Second XOR", fs=6.0, gap=8.0))
    o.append(T(614, 150, "NOT", 6.0, anchor="start", color=GREY))
    o.append(T(340, 352, "Mạch kiểm tra parity lẻ", 6.4))
    o.append(T(340, 364, "Odd-parity checker network", 6.4, color=GREY))
    return _finish(
        380, o,
        "Hình 9 · Câu hỏi trắc nghiệm 31.",
        "Figure 9 Objective type question 31.",
        "Hai cổng XOR đầu nhận A, B và C, D; đầu ra của chúng vào cổng XOR thứ hai rồi qua bộ "
        "đảo; tín hiệu này hồi tiếp vào cổng XOR cuối cùng cùng với P′ để cho ra P",
        "Two first-stage XOR gates take A,B and C,D; their outputs feed a second XOR and an "
        "inverter; the inverted signal is fed back into a final XOR together with P′ to give P")
