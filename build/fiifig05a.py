# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 5, figures 5.1-5.13."""
from fiifig05_common import (make_registry, esc, T, _defs_for, A, _res, _bat,
                             _coil, _cap_across, _cap_series, _opamp, _axes,
                             _caption, _rect, _line, _circle, _ellipse, _poly,
                             _path, svg, BLUE, GREEN, GREY, INK, RED)

FIGS, _reg = make_registry("a")

import math


# ------------------------------------------------------------------ helpers
def _sine(x0, x1, yc, amp, cycles=1.5, phase=0.0, n=140, color=INK, sw=1.5):
    pts = []
    for i in range(n + 1):
        u = i / float(n)
        pts.append((x0 + (x1 - x0) * u,
                    yc - amp * math.sin(2 * math.pi * cycles * u + phase)))
    return _poly(pts, sw=sw, color=color)


def _rectified(x0, x1, yc, amp, negative=False, cycles=3.0,
               n=180, color=INK, sw=1.5):
    pts = []
    for i in range(n + 1):
        u = i / float(n)
        v = abs(math.sin(2 * math.pi * cycles * u))
        pts.append((x0 + (x1 - x0) * u, yc + (amp if negative else -amp) * v))
    return _poly(pts, sw=sw, color=color)


def _hcoils(x, y, n=4, rx=5.5, ry=27, gap=11, color=INK):
    """Stack of vertical elliptical turns for a horizontal coil cross-section."""
    return "".join(_ellipse(x + i * gap, y, rx, ry, sw=1.1, color=color)
                   for i in range(n))


def _terminal(x, y, r=3.5):
    return _circle(x, y, r, fill="#ffffff", sw=1.1)


def _ground(x, y):
    return (_line(x, y, x, y + 9, sw=1.2)
            + _line(x - 15, y + 9, x + 15, y + 9, sw=1.3)
            + _line(x - 10, y + 14, x + 10, y + 14, sw=1.1)
            + _line(x - 5, y + 19, x + 5, y + 19, sw=1.0))


def _diode(x1, y1, x2, y2, flip=False, color=INK):
    """Small diode on the segment (x1,y1)-(x2,y2)."""
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy) or 1.0
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    if flip:
        ux, uy = -ux, -uy
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    a = (mx - ux * 8 + px * 5.5, my - uy * 8 + py * 5.5)
    b = (mx - ux * 8 - px * 5.5, my - uy * 8 - py * 5.5)
    c = (mx + ux * 5, my + uy * 5)
    q1 = (mx + ux * 7 + px * 6, my + uy * 7 + py * 6)
    q2 = (mx + ux * 7 - px * 6, my + uy * 7 - py * 6)
    return (_line(x1, y1, mx - ux * 10, my - uy * 10, sw=1.1, color=color)
            + _line(mx + ux * 10, my + uy * 10, x2, y2, sw=1.1, color=color)
            + _poly([a, b, c], fill=INK, sw=0.5, color=color, close=True)
            + _line(q1[0], q1[1], q2[0], q2[1], sw=1.5, color=color))


def _bridge(cx, cy, r, tag):
    """Four-diode full-wave bridge with a load resistor on its DC diagonal."""
    L = (cx - r, cy)
    Tp = (cx, cy - r)
    R = (cx + r, cy)
    B = (cx, cy + r)
    o = [_diode(*L, *Tp), _diode(*Tp, *R), _diode(*L, *B), _diode(*B, *R)]
    o.append(_line(L[0], L[1], cx - r + 9, cy, sw=1.1))
    o.append(_line(cx + r - 9, cy, R[0], R[1], sw=1.1))
    o.append(_res(cx, cy, 0, length=2 * r - 18))
    return "".join(o)


# ------------------------------------------------------------------- 5.1
@_reg
def fig_f0501():
    tag = "f0501"
    o = [_defs_for(tag)]
    # Movable iron core through the bobbin.
    o.append(_rect(158, 153, 364, 13, fill="#e9e3d6", sw=1.2))
    o.append(_line(158, 159.5, 522, 159.5, sw=0.8, color=GREY))
    o.append(A(tag, 143, 136, 143, 181, sw=1.1))
    o.append(A(tag, 143, 181, 143, 136, sw=1.1))
    o.append(T(188, 205, "Core", 9))
    o.append(A(tag, 205, 198, 205, 171, sw=1.0))
    # Three coil groups: left secondary, centre primary, right secondary.
    groups = [(225.0, "e₁", "+", "−", 196.0, 200.0),
              (320.0, "eₑₓ", "", "", 291.0, 295.0),
              (415.0, "e₂", "−", "+", 386.0, 390.0)]
    for x, lab, top, bot, tx, ty in groups:
        o.append(_hcoils(x, 159.5))
        o.append(_line(x + 16.5, 133, x + 16.5, 108, sw=1.1))
        o.append(_line(x + 16.5, 108, tx, 108, sw=1.1))
        o.append(_terminal(tx, 108))
        o.append(_line(x + 16.5, 186, x + 16.5, 211, sw=1.1))
        o.append(_line(x + 16.5, 211, ty, 211, sw=1.1))
        o.append(_terminal(ty, 211))
        if top:
            o.append(T(tx - 9, 106, top, 11, anchor="end"))
            o.append(T(ty + 9, 214, bot, 11, anchor="start"))
    o.append(T(170, 163, "e₁", 10, anchor="end"))
    o.append(T(266, 163, "eₑₓ", 10, anchor="end"))
    o.append(T(475, 163, "e₂", 10, anchor="start"))
    return _caption("".join(o), 250,
                    "Hình 5.1: Sơ đồ LVDT.",
                    "Figure 5.1: LVDT schematic.",
                    "Sơ đồ LVDT gồm cuộn sơ cấp giữa, hai cuộn thứ cấp hai bên và lõi sắt di động.",
                    "LVDT schematic with a centre primary, two secondary coils and a movable iron core")


# ------------------------------------------------------------------- 5.2
@_reg
def fig_f0502():
    tag = "f0502"
    o = [_defs_for(tag)]
    o.append(_line(110, 240, 110, 40, sw=1.2))
    o.append(A(tag, 110, 62, 110, 38, sw=1.1))
    for base, lab, amp, phase in ((85, "eₑₓ", 24, 0.0),
                                  (145, "e₁", 15, 0.0),
                                  (205, "e₂", 15, math.pi)):
        o.append(_line(110, base, 566, base, sw=1.1))
        o.append(A(tag, 546, base, 566, base, sw=1.0))
        o.append(T(576, base + 3, "t", 9, anchor="start"))
        o.append(_sine(114, 530, base, amp, cycles=1.5, phase=phase))
        o.append(T(98, base + 3, lab, 10, anchor="end"))
    return _caption("".join(o), 280,
                    "Hình 5.2: Điện áp sơ cấp và thứ cấp của LVDT.",
                    "Figure 5.2: Primary and secondary voltages of an LVDT.",
                    "Ba dao hình sin eₑₓ, e₁ và e₂ trên cùng một trục thời gian, e₁ và e₂ ngược pha.",
                    "Three sine waves eₑₓ, e₁ and e₂ on a common time axis with e₁ and e₂ in opposition")


# ------------------------------------------------------------------- 5.3
@_reg
def fig_f0503():
    tag = "f0503"
    o = [_defs_for(tag)]
    o.append(T(20, 100, "3 V to 15 V", 9, anchor="start"))
    o.append(T(20, 117, "50 Hz to 20 kHz", 9, anchor="start"))
    o.append(_coil(195, 165, tag, turns=5, w=26, h=62))
    o.append(_line(120, 133, 182, 133, sw=1.2))
    o.append(_line(120, 197, 182, 197, sw=1.2))
    o.append(_terminal(120, 133))
    o.append(_terminal(120, 197))
    o.append(T(98, 166, "eₑₓ", 10, anchor="end"))
    o.append(_rect(268, 95, 10, 145, fill="#e9e3d6", sw=1.2))
    o.append(A(tag, 273, 72, 273, 92, sw=1.1))
    o.append(T(273, 63, "Core", 8.5))
    o.append(_coil(375, 118, tag, turns=4, w=28, h=52))
    o.append(_coil(375, 212, tag, turns=4, w=28, h=52))
    o.append(_line(375, 92, 470, 92, sw=1.2))
    o.append(_terminal(470, 92))
    o.append(T(484, 89, "+", 12, anchor="start"))
    o.append(_line(375, 144, 420, 144, sw=1.2))
    o.append(_line(420, 144, 420, 186, sw=1.2))
    o.append(_line(375, 186, 420, 186, sw=1.2))
    o.append(_circle(420, 186, 3, fill=INK, sw=0))
    o.append(_line(375, 238, 470, 238, sw=1.2))
    o.append(_terminal(470, 238))
    o.append(T(484, 241, "−", 12, anchor="start"))
    o.append(T(520, 166, "eₒ", 11, anchor="middle"))
    return _caption("".join(o), 310,
                    "Hình 5.3: Hai cuộn thứ cấp mắc ngược pha.",
                    "Figure 5.3: Secondary windings are in opposition.",
                    "Cuộn sơ cấp được kích thích, hai cuộn thứ cấp mắc nối tiếp ngược pha cho điện áp ra eₒ.",
                    "Excited primary and two secondary windings connected in series opposition for output eₒ")


# ------------------------------------------------------------------- 5.4
@_reg
def fig_f0504():
    tag = "f0504"
    o = [_defs_for(tag)]
    o.append(_line(140, 305, 140, 40, sw=1.2))
    o.append(A(tag, 140, 62, 140, 38, sw=1.1))
    rows = ((80, "Core above null", 0.6),
            (170, "Core at null", None),
            (260, "Core below null", 0.6 + math.pi))
    for base, lab, phase in rows:
        o.append(_line(140, base, 572, base, sw=1.1))
        o.append(A(tag, 552, base, 572, base, sw=1.0))
        o.append(T(582, base + 3, "t", 9, anchor="start"))
        if phase is None:
            o.append(_line(145, base, 525, base, sw=1.5))
        else:
            o.append(_sine(145, 525, base, 22, cycles=1.4, phase=phase))
        o.append(T(430, base - 30, lab, 9))
        o.append(T(128, base + 3, "eₒ", 9, anchor="end"))
    return _caption("".join(o), 330,
                    "Hình 5.4: Điện áp thứ cấp ở các vị trí khác nhau của lõi.",
                    "Figure 5.4: The secondary voltage for different positions of the core.",
                    "Điện áp thứ cấp eₒ khi lõi ở trên điểm null, tại điểm null và ở dưới điểm null.",
                    "Secondary voltage eₒ with the core above null, at null and below null")


# ------------------------------------------------------------------- 5.5
@_reg
def fig_f0505():
    tag = "f0505"
    o = [_defs_for(tag)]
    o.append(_line(140, 180, 566, 180, sw=1.2))
    o.append(A(tag, 546, 180, 566, 180, sw=1.1))
    o.append(_line(350, 180, 350, 45, sw=1.2))
    o.append(A(tag, 350, 66, 350, 43, sw=1.1))
    o.append(_path("M 190 82 Q 200 72 210 88 L 348 176 Q 350 178 352 176 "
                   "L 490 88 Q 500 72 510 82", sw=1.8))
    o.append(T(338, 48, "|eₒ|", 10, anchor="end"))
    o.append(T(200, 202, "−x", 9))
    o.append(T(350, 201, "0", 9))
    o.append(T(500, 202, "+x", 9))
    o.append(A(tag, 350, 220, 350, 186, sw=1.0))
    o.append(T(350, 235, "Geometric null position", 9))
    return _caption("".join(o), 250,
                    "Hình 5.5: Giá trị tuyệt đối của điện áp ra theo vị trí của lõi.",
                    "Figure 5.5: Absolute value of the output voltage for different positions of the core.",
                    "Đồ thị hình chữ V của |eₒ| theo vị trí lõi với điểm null hình học tại gốc tọa độ.",
                    "V-shaped plot of absolute output voltage versus core position with geometric null at the origin")


# ------------------------------------------------------------------- 5.6
@_reg
def fig_f0506():
    tag = "f0506"
    o = [_defs_for(tag)]
    # Primary loop.
    o.append(_circle(100, 190, 22, fill="#ffffff", sw=1.2))
    o.append(T(100, 225, "eₑₓ", 10))
    o.append(_line(100, 168, 100, 90, sw=1.2))
    o.append(_line(100, 90, 175, 90, sw=1.2))
    o.append(_res(200, 90, 0, length=50))
    o.append(_line(225, 90, 270, 90, sw=1.2))
    o.append(_line(270, 90, 270, 167, sw=1.2))
    o.append(_coil(270, 190, tag, turns=3, w=20, h=46))
    o.append(_line(270, 213, 270, 250, sw=1.2))
    o.append(_line(100, 250, 270, 250, sw=1.2))
    o.append(_line(100, 250, 100, 212, sw=1.2))
    o.append(T(200, 66, "Rₚ", 10))
    o.append(T(298, 190, "Lₚ", 10, anchor="start"))
    o.append(A(tag, 150, 130, 235, 130, sw=1.0))
    o.append(T(192, 122, "iₚ", 9))
    # Upper secondary half.
    o.append(_coil(390, 118, tag, turns=3, w=20, h=38))
    o.append(_line(390, 84, 390, 99, sw=1.2))
    o.append(_line(390, 84, 440, 84, sw=1.2))
    o.append(_res(465, 84, 0, length=50))
    o.append(_line(490, 84, 560, 84, sw=1.2))
    o.append(_terminal(560, 84))
    o.append(T(465, 62, "Rₛ/2", 10))
    o.append(T(418, 118, "Lₛ/2", 9, anchor="start"))
    o.append(_circle(390, 160, 18, fill="#ffffff", sw=1.2))
    o.append(T(422, 164, "eₛ₁", 10, anchor="start"))
    o.append(_line(390, 137, 390, 142, sw=1.2))
    o.append(_line(390, 178, 390, 205, sw=1.2))
    o.append(A(tag, 315, 150, 365, 112, sw=1.0))
    o.append(T(312, 140, "M₁", 9, anchor="end"))
    # Lower secondary half.
    o.append(_circle(390, 205, 3, fill=INK, sw=0))
    o.append(_line(390, 205, 390, 221, sw=1.2))
    o.append(_coil(390, 240, tag, turns=3, w=20, h=38))
    o.append(_line(390, 259, 390, 277, sw=1.2))
    o.append(_circle(390, 295, 18, fill="#ffffff", sw=1.2))
    o.append(T(422, 299, "eₛ₂", 10, anchor="start"))
    o.append(_line(390, 313, 350, 313, sw=1.2))
    o.append(_line(350, 313, 350, 205, sw=1.2))
    o.append(_line(350, 205, 390, 205, sw=1.2))
    o.append(T(418, 240, "Lₛ/2", 9, anchor="start"))
    o.append(A(tag, 315, 175, 365, 235, sw=1.0))
    o.append(T(312, 200, "M₂", 9, anchor="end"))
    o.append(_line(390, 205, 440, 205, sw=1.2))
    o.append(_res(465, 205, 0, length=50))
    o.append(_line(490, 205, 560, 205, sw=1.2))
    o.append(_terminal(560, 205))
    o.append(T(465, 183, "Rₛ/2", 10))
    # Load and output.
    o.append(_line(560, 84, 610, 84, sw=1.2))
    o.append(_line(560, 205, 610, 205, sw=1.2))
    o.append(_line(610, 84, 610, 123, sw=1.2))
    o.append(_res(610, 148, 90, length=50))
    o.append(_line(610, 173, 610, 205, sw=1.2))
    o.append(T(588, 148, "eₒ", 10, anchor="end"))
    o.append(T(630, 148, "Rₘ", 10, anchor="start"))
    o.append(A(tag, 646, 100, 646, 128, sw=1.0))
    o.append(T(654, 102, "iₛ", 9, anchor="start"))
    return _caption("".join(o), 400,
                    "Hình 5.6: Mạch tương đương của LVDT.",
                    "Figure 5.6: Equivalent circuit of LVDT.",
                    "Mạch tương đương LVDT với cuộn sơ cấp, hai nửa cuộn thứ cấp và điện trở tải Rₘ.",
                    "LVDT equivalent circuit with primary, two secondary halves and load resistor Rₘ")


# ------------------------------------------------------------------- 5.7
@_reg
def fig_f0507():
    tag = "f0507"
    o = [_defs_for(tag)]
    o.append(_coil(175, 165, tag, turns=5, w=26, h=60))
    o.append(_line(110, 135, 162, 135, sw=1.2))
    o.append(_line(110, 195, 162, 195, sw=1.2))
    o.append(_terminal(110, 135))
    o.append(_terminal(110, 195))
    o.append(T(85, 166, "eₑₓ", 10, anchor="end"))
    o.append(_rect(250, 95, 10, 145, fill="#e9e3d6", sw=1.2))
    o.append(A(tag, 255, 72, 255, 92, sw=1.1))
    o.append(T(255, 63, "Core", 8.5))
    o.append(_coil(355, 120, tag, turns=4, w=28, h=50))
    o.append(_coil(355, 205, tag, turns=4, w=28, h=50))
    o.append(_line(355, 95, 440, 95, sw=1.2))
    o.append(_res(465, 95, 0, length=50))
    o.append(_line(490, 95, 560, 95, sw=1.2))
    o.append(_terminal(560, 95))
    o.append(T(465, 72, "R", 10))
    o.append(_line(355, 145, 560, 145, sw=1.2))
    o.append(_terminal(560, 145))
    o.append(_line(355, 180, 405, 180, sw=1.2))
    o.append(_line(405, 180, 405, 145, sw=1.2))
    o.append(_line(355, 230, 405, 230, sw=1.2))
    o.append(_line(405, 230, 405, 145, sw=1.2))
    o.append(_cap_across(510, 95, 145, tag, "C"))
    o.append(T(585, 120, "eₒ", 11, anchor="middle"))
    return _caption("".join(o), 310,
                    "Hình 5.7: Mạch trễ để bù góc pha sớm.",
                    "Figure 5.7: Lag network for compensation of leading phase angle.",
                    "Mạch trễ RC ở đầu ra của LVDT dùng để bù góc pha sớm.",
                    "RC lag network at the LVDT output used to compensate a leading phase angle")


# ------------------------------------------------------------------- 5.8
@_reg
def fig_f0508():
    tag = "f0508"
    o = [_defs_for(tag)]
    o.append(_coil(175, 165, tag, turns=5, w=26, h=60))
    o.append(_line(110, 135, 162, 135, sw=1.2))
    o.append(_line(110, 195, 162, 195, sw=1.2))
    o.append(_terminal(110, 135))
    o.append(_terminal(110, 195))
    o.append(T(85, 166, "eₑₓ", 10, anchor="end"))
    o.append(_rect(250, 95, 10, 145, fill="#e9e3d6", sw=1.2))
    o.append(A(tag, 255, 72, 255, 92, sw=1.1))
    o.append(T(255, 63, "Core", 8.5))
    o.append(_coil(355, 120, tag, turns=4, w=28, h=50))
    o.append(_coil(355, 205, tag, turns=4, w=28, h=50))
    o.append(_line(355, 95, 420, 95, sw=1.2))
    o.append(_cap_series(450, 95, 480, tag, "C"))
    o.append(_line(480, 95, 560, 95, sw=1.2))
    o.append(_terminal(560, 95))
    o.append(_line(355, 145, 560, 145, sw=1.2))
    o.append(_terminal(560, 145))
    o.append(_line(355, 180, 405, 180, sw=1.2))
    o.append(_line(405, 180, 405, 145, sw=1.2))
    o.append(_line(355, 230, 405, 230, sw=1.2))
    o.append(_line(405, 230, 405, 145, sw=1.2))
    o.append(_line(510, 95, 510, 100, sw=1.2))
    o.append(_res(510, 120, 90, length=40))
    o.append(_line(510, 140, 510, 145, sw=1.2))
    o.append(T(528, 123, "R", 10, anchor="start"))
    o.append(T(585, 120, "eₒ", 11, anchor="middle"))
    return _caption("".join(o), 310,
                    "Hình 5.8: Mạch sớm để bù góc pha trễ.",
                    "Figure 5.8: Lead network for compensation of lagging phase angle.",
                    "Mạch sớm RC ở đầu ra của LVDT dùng để bù góc pha trễ.",
                    "RC lead network at the LVDT output used to compensate a lagging phase angle")


# ------------------------------------------------------------------- 5.9
@_reg
def fig_f0509():
    tag = "f0509"
    o = [_defs_for(tag)]
    o.append(_coil(150, 200, tag, turns=6, w=26, h=76))
    o.append(_line(80, 165, 137, 165, sw=1.2))
    o.append(_line(80, 235, 137, 235, sw=1.2))
    o.append(_terminal(80, 165))
    o.append(_terminal(80, 235))
    o.append(T(55, 200, "eₑₓ", 10, anchor="end"))
    o.append(_rect(225, 105, 10, 180, fill="#e9e3d6", sw=1.2))
    o.append(A(tag, 230, 325, 230, 295, sw=1.1))
    o.append(T(245, 325, "x", 9, anchor="start"))
    o.append(_coil(315, 150, tag, turns=5, w=26, h=64))
    o.append(_coil(315, 265, tag, turns=5, w=26, h=64))
    o.append(_line(315, 118, 400, 118, sw=1.2))
    o.append(_line(400, 118, 400, 95, sw=1.2))
    o.append(_line(400, 95, 480, 95, sw=1.2))
    o.append(_line(315, 182, 390, 182, sw=1.2))
    o.append(_line(390, 182, 390, 205, sw=1.2))
    o.append(_line(390, 205, 480, 205, sw=1.2))
    o.append(_line(315, 233, 400, 233, sw=1.2))
    o.append(_line(400, 233, 400, 210, sw=1.2))
    o.append(_line(400, 210, 480, 210, sw=1.2))
    o.append(_line(315, 297, 400, 297, sw=1.2))
    o.append(_line(400, 297, 400, 320, sw=1.2))
    o.append(_line(400, 320, 480, 320, sw=1.2))
    o.append(_line(425, 150, 425, 265, sw=1.2))
    o.append(_bridge(480, 150, 55, tag))
    o.append(_bridge(480, 265, 55, tag))
    o.append(_line(535, 150, 620, 150, sw=1.2))
    o.append(_terminal(620, 150))
    o.append(_line(535, 265, 620, 265, sw=1.2))
    o.append(_terminal(620, 265))
    o.append(T(590, 208, "eₒ", 11, anchor="middle"))
    return _caption("".join(o), 400,
                    "Hình 5.9: Mạch giải điều chỉnh nhạy pha.",
                    "Figure 5.9: Circuit for phase-sensitive demodulation.",
                    "Mạch giải điều chỉnh nhạy pha dùng cầu bốn diode và hai điện trở tải cho đầu ra eₒ.",
                    "Phase-sensitive demodulator with two four-diode bridges and load resistors for output eₒ")


# ------------------------------------------------------------------ 5.10
@_reg
def fig_f0510():
    tag = "f0510"
    o = [_defs_for(tag)]
    o.append(_line(140, 305, 140, 40, sw=1.2))
    o.append(A(tag, 140, 62, 140, 38, sw=1.1))
    for base, lab, neg in ((80, "Core below null", False),
                           (170, "Core at null", None),
                           (260, "Core above null", True)):
        o.append(_line(140, base, 572, base, sw=1.1))
        o.append(A(tag, 552, base, 572, base, sw=1.0))
        o.append(T(582, base + 3, "t", 9, anchor="start"))
        if neg is None:
            o.append(_line(145, base, 525, base, sw=1.5))
        else:
            o.append(_rectified(145, 525, base, 24, negative=neg))
        o.append(T(430, base - 28, lab, 9))
        o.append(T(128, base + 3, "eₒ", 9, anchor="end"))
    return _caption("".join(o), 330,
                    "Hình 5.10: Đầu ra bộ giải điều chỉnh ở các vị trí khác nhau của lõi.",
                    "Figure 5.10: Demodulator output for different positions of the core.",
                    "Đầu ra eₒ sau giải điều chỉnh: dương, bằng không và âm theo vị trí của lõi.",
                    "Demodulator output eₒ positive, zero and negative for three core positions")


# ------------------------------------------------------------------ 5.11
@_reg
def fig_f0511():
    tag = "f0511"
    o = [_defs_for(tag)]
    o.append(_terminal(80, 55))
    o.append(_terminal(80, 150))
    o.append(_line(80, 55, 150, 55, sw=1.2))
    o.append(_res(180, 55, 0, length=60))
    o.append(_line(210, 55, 280, 55, sw=1.2))
    o.append(_cap_across(280, 55, 150, tag, "C"))
    o.append(_line(80, 150, 280, 150, sw=1.2))
    o.append(_line(280, 55, 380, 55, sw=1.2))
    o.append(_line(280, 150, 380, 150, sw=1.2))
    o.append(_terminal(380, 55))
    o.append(_terminal(380, 150))
    o.append(T(65, 110, "eₒ", 10, anchor="end"))
    o.append(T(395, 110, "e₁", 10, anchor="start"))
    o.append(T(180, 33, "R", 10))
    o.append(T(420, 72, "e₁/eₒ(s) = 1/(sCR + 1)", 11, anchor="start"))
    o.append(_line(120, 305, 120, 200, sw=1.2))
    o.append(A(tag, 120, 222, 120, 198, sw=1.1))
    o.append(_line(120, 275, 500, 275, sw=1.2))
    o.append(A(tag, 480, 275, 500, 275, sw=1.1))
    o.append(T(514, 278, "ω", 10, anchor="start"))
    o.append(T(115, 205, "|e₁/eₒ|", 9, anchor="start"))
    o.append(_line(125, 235, 300, 235, sw=1.6))
    o.append(_line(300, 235, 300, 275, sw=0.9, dash="4 3", color=GREY))
    o.append(T(300, 222, "ω = 1/τ", 9))
    o.append(_line(300, 235, 470, 305, sw=1.6))
    o.append(T(470, 293, "−20 dB/decade", 9, anchor="start"))
    return _caption("".join(o), 340,
                    "Hình 5.11: Bộ lọc thấp tần và đáp ứng tần số.",
                    "Figure 5.11: Low-pass filter and its frequency response.",
                    "Mạch lọc thấp tần RC và đáp ứng tần số với điểm gãy ω = 1/τ.",
                    "RC low-pass filter and its frequency response with corner at ω = 1/τ")


# ------------------------------------------------------------------ 5.12
@_reg
def fig_f0512():
    tag = "f0512"
    o = [_defs_for(tag)]
    o.append(_line(140, 190, 566, 190, sw=1.2))
    o.append(A(tag, 546, 190, 566, 190, sw=1.1))
    o.append(_line(350, 190, 350, 45, sw=1.2))
    o.append(A(tag, 350, 67, 350, 43, sw=1.1))
    o.append(_path("M 190 82 Q 197 65 208 78 Q 290 168 344 174 "
                   "Q 350 175 356 174 Q 410 168 492 78 Q 503 65 510 82", sw=1.8))
    o.append(T(338, 48, "|eₒ|", 10, anchor="end"))
    o.append(T(190, 211, "−x", 9))
    o.append(T(350, 209, "0", 9))
    o.append(T(510, 211, "+x", 9))
    o.append(A(tag, 452, 168, 368, 173, sw=1.0))
    o.append(T(462, 165, "Null voltage", 9, anchor="start"))
    return _caption("".join(o), 260,
                    "Hình 5.12: Điện áp null.",
                    "Figure 5.12: Null voltage.",
                    "Đường cong |eₒ| có giá trị nhỏ nhất khác zero gọi là điện áp null.",
                    "Absolute output curve with a small nonzero minimum called the null voltage")


# ------------------------------------------------------------------ 5.13
@_reg
def fig_f0513():
    tag = "f0513"
    o = [_defs_for(tag)]
    # Rectangular excitation source with three taps.
    o.append(_rect(80, 100, 110, 150, fill="#ffffff", sw=1.2))
    for y in (130, 175, 220):
        o.append(_line(190, y, 205, y, sw=1.2))
        o.append(_terminal(205, y))
    o.append(T(135, 87, "eₑₓ", 10))
    # Primary winding with centre tap.
    o.append(_line(205, 130, 270, 130, sw=1.2))
    o.append(_line(270, 130, 270, 140, sw=1.2))
    o.append(_line(270, 140, 300, 140, sw=1.2))
    o.append(_coil(300, 175, tag, turns=3, w=24, h=70))
    o.append(_line(205, 175, 250, 175, sw=1.2))
    o.append(_line(250, 175, 250, 330, sw=1.2))
    o.append(_path("M 205 220 H 240 Q 245 220 245 214 Q 245 220 250 220 "
                   "H 280 V 210 H 300", sw=1.2))
    # Core and common ground rail.
    o.append(_rect(370, 105, 10, 165, fill="#e9e3d6", sw=1.2))
    o.append(_line(375, 270, 375, 330, sw=1.2))
    o.append(_line(250, 330, 500, 330, sw=1.2))
    o.append(_ground(410, 330))
    # Secondary, series junction grounded, output between the free ends.
    o.append(_coil(440, 130, tag, turns=3, w=24, h=56))
    o.append(_coil(440, 245, tag, turns=3, w=24, h=56))
    o.append(_line(440, 102, 560, 102, sw=1.2))
    o.append(_terminal(560, 102))
    o.append(_line(440, 158, 480, 158, sw=1.2))
    o.append(_line(480, 158, 480, 330, sw=1.2))
    o.append(_line(440, 217, 560, 217, sw=1.2))
    o.append(_terminal(560, 217))
    o.append(_line(440, 273, 480, 273, sw=1.2))
    o.append(_line(480, 273, 480, 330, sw=1.2))
    o.append(T(590, 160, "eₒ", 11, anchor="middle"))
    return _caption("".join(o), 390,
                    "Hình 5.13: Mạch giảm điện áp null khi có nguồn kích thích điểm giữa.",
                    "Figure 5.13: Null voltage reduction circuit when centre-tapped primary excitation voltage source is available.",
                    "Mạch giảm điện áp null dùng nguồn kích thích có điểm giữa, giữ nguyên điểm giữa và tiếp địa chung.",
                    "Null voltage reduction circuit using a centre-tapped excitation source with common ground")
