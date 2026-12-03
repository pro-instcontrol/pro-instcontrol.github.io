# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 5, figures 5.14-5.27."""
from fiifig05_common import (make_registry, esc, T, _defs_for, A, _res, _bat,
                             _coil, _cap_across, _cap_series, _opamp, _axes,
                             _caption, _rect, _line, _circle, _ellipse, _poly,
                             _path, svg, BLUE, GREEN, GREY, INK, RED)

FIGS, _reg = make_registry("b")

import math


# ------------------------------------------------------------------ helpers
def _terminal(x, y, r=3.6):
    return _circle(x, y, r, fill="#ffffff", sw=1.1)


def _ground(x, y):
    return (_line(x, y, x, y + 9, sw=1.2)
            + _line(x - 14, y + 9, x + 14, y + 9, sw=1.3)
            + _line(x - 9, y + 14, x + 9, y + 14, sw=1.1)
            + _line(x - 4, y + 19, x + 4, y + 19, sw=1.0))


def _hcoils(x, y, n=4, rx=5.5, ry=26, gap=11, color=INK):
    """Stack of elliptical turns for a coil seen end-on in a cross-section."""
    return "".join(_ellipse(x + i * gap, y, rx, ry, sw=1.1, color=color)
                   for i in range(n))


def _vcoils(x, y, n=3, rx=13, ry=5, gap=11, color=INK):
    """Stack of flat ellipses for a coil seen from the side."""
    return "".join(_ellipse(x, y + i * gap, rx, ry, sw=1.1, color=color)
                   for i in range(n))


def _hatch(x, y, w, h, tag, sw=1.0):
    return _rect(x, y, w, h, fill="url(#%s_h6)" % tag, sw=sw)


def _diode(x1, y1, x2, y2, flip=False, color=INK):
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


def _bridge(cx, cy, r, tag, label="R"):
    """Four-diode bridge with the load resistor on the DC diagonal."""
    L, Tp = (cx - r, cy), (cx, cy - r)
    R, B = (cx + r, cy), (cx, cy + r)
    o = [_diode(*L, *Tp), _diode(*Tp, *R), _diode(*L, *B), _diode(*B, *R)]
    o.append(_line(L[0], L[1], cx - r + 9, cy, sw=1.1))
    o.append(_line(cx + r - 9, cy, R[0], R[1], sw=1.1))
    o.append(_res(cx, cy, 0, length=2 * r - 18))
    if label:
        o.append(T(cx, cy - 14, label, 9))
    return "".join(o)


def _cap_diag(x1, y1, x2, y2, color=INK):
    """Capacitor inserted in a diagonal bridge arm."""
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy) or 1.0
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    o = [_line(x1, y1, mx - ux * 9, my - uy * 9, sw=1.2, color=color),
         _line(mx + ux * 9, my + uy * 9, x2, y2, sw=1.2, color=color)]
    for s in (-1, 1):
        cx, cy = mx + ux * 6 * s, my + uy * 6 * s
        o.append(_line(cx - px * 12, cy - py * 12,
                       cx + px * 12, cy + py * 12, sw=1.5, color=color))
    return "".join(o)


def _cap_var_series(x1, y, x2, tag, label=""):
    """Horizontal variable capacitor (diagonal arrow across the plates)."""
    xc = (x1 + x2) / 2.0
    return (_line(x1, y, xc - 8, y, sw=1.2)
            + _line(xc - 8, y - 11, xc - 8, y + 11, sw=1.4)
            + _line(xc + 8, y - 11, xc + 8, y + 11, sw=1.4)
            + _line(xc + 8, y, x2, y, sw=1.2)
            + A(tag, xc + 14, y - 16, xc - 10, y + 16, sw=1.0)
            + (T(xc, y - 22, label, 9) if label else ""))


def _dim_h(x1, x2, y, label, tag):
    return (_line(x1, y, x2, y, sw=0.9, color=GREY)
            + _line(x1, y - 6, x1, y + 6, sw=0.9, color=GREY)
            + _line(x2, y - 6, x2, y + 6, sw=0.9, color=GREY)
            + T((x1 + x2) / 2.0, y - 8, label, 10))


def _sigmoid(x0, x1, y_hi, y_lo, rising=True, n=90):
    pts = []
    for i in range(n + 1):
        u = i / float(n)
        t = 1.0 / (1.0 + math.exp(-12.0 * (u - 0.52)))
        v = t if rising else 1.0 - t
        pts.append((x0 + (x1 - x0) * u, y_lo + (y_hi - y_lo) * v))
    return _poly(pts, sw=1.7)


# ------------------------------------------------------------------ 5.14
@_reg
def fig_f0514():
    tag = "f0514"
    o = [_defs_for(tag)]
    # Excitation source box with two output terminals.
    o.append(_rect(38, 122, 112, 108, fill="#ffffff", sw=1.2))
    o.append(T(94, 112, "eₑₓ", 10))
    o.append(_terminal(150, 148))
    o.append(_terminal(150, 204))
    o.append(_line(150, 148, 394, 148, sw=1.2))
    o.append(_line(150, 204, 394, 204, sw=1.2))
    # Two potentiometers bridging the excitation rails.
    o.append(_res(238, 176, 90, length=54))
    o.append(_res(316, 176, 90, length=54))
    o.append(A(tag, 266, 166, 296, 166, sw=1.0))
    o.append(A(tag, 344, 186, 314, 186, sw=1.0))
    o.append(_line(348, 204, 348, 300, sw=1.2))
    o.append(_ground(348, 300))
    # Primary winding and movable core.
    o.append(_coil(394, 176, tag, turns=3, w=30, h=56))
    o.append(_rect(462, 138, 10, 76, fill="#e9e3d6", sw=1.2))
    o.append(_line(467, 214, 467, 250, sw=1.1))
    # Secondary windings in series, centre junction grounded.
    o.append(_coil(535, 106, tag, turns=3, w=28, h=52))
    o.append(_coil(535, 226, tag, turns=3, w=28, h=52))
    o.append(_line(549, 80, 624, 80, sw=1.2))
    o.append(_terminal(624, 80))
    o.append(_line(549, 132, 604, 132, sw=1.2))
    o.append(_line(604, 132, 604, 200, sw=1.2))
    o.append(_line(604, 200, 549, 200, sw=1.2))
    o.append(_line(604, 166, 604, 300, sw=1.2))
    o.append(_line(549, 252, 624, 252, sw=1.2))
    o.append(_terminal(624, 252))
    # Capacitor couples the excitation node to the upper output end.
    o.append(_line(330, 148, 330, 66, sw=1.2))
    o.append(_cap_series(330, 66, 590, tag, ""))
    o.append(_line(590, 66, 590, 80, sw=1.2))
    o.append(T(650, 166, "eₒ", 11))
    return _caption("".join(o), 340,
                    "Hình 5.14: Mạch giảm điện áp null khi không có nguồn điểm giữa.",
                    "Figure 5.14: Null voltage reduction circuit when centre-tapped primary voltage source is not available.",
                    "Mạch giảm điện áp null dùng tụ nối kích thích với cuộn thứ cấp và hai biến trở chỉnh null.",
                    "Null-voltage reduction circuit with a capacitor coupling excitation to the secondary and two null-adjust potentiometers")


# ------------------------------------------------------------------ 5.15
@_reg
def fig_f0515():
    tag = "f0515"
    o = [_defs_for(tag)]
    o.append(_rect(80, 92, 520, 122, fill="#ffffff", sw=1.2))
    o.append(_rect(94, 102, 492, 102, fill="#ffffff", sw=1.0))
    # Three winding sections, above and below the movable core.
    for x in (120, 272, 424):
        o.append(_hatch(x, 110, 128, 32, tag))
        o.append(_hatch(x, 164, 128, 32, tag))
    # Movable core.
    o.append(_rect(62, 148, 450, 15, fill="#e9e3d6", sw=1.2))
    o.append(_line(62, 155.5, 512, 155.5, sw=0.8, color=GREY))
    o.append(A(tag, 110, 228, 122, 165, sw=1.0))
    o.append(T(102, 238, "Movable core", 9))
    # Winding names with leader arrows.
    for x, lab in ((184, "Secondary"), (336, "Primary"), (488, "Secondary")):
        o.append(T(x, 76, lab, 9))
        o.append(A(tag, x, 82, x, 106, sw=0.9))
    # Length dimensions s, p, s.
    for x1, x2, lab in ((120, 248, "s"), (272, 400, "p"), (424, 552, "s")):
        o.append(_dim_h(x1, x2, 62, lab, tag))
    # Radial dimensions.
    o.append(A(tag, 620, 96, 620, 152, sw=1.0))
    o.append(A(tag, 620, 152, 620, 96, sw=1.0))
    o.append(T(628, 128, "rₒ", 9, anchor="start"))
    o.append(A(tag, 650, 106, 650, 152, sw=1.0))
    o.append(A(tag, 650, 152, 650, 106, sw=1.0))
    o.append(T(658, 134, "rᵢ", 9, anchor="start"))
    # Core active length.
    o.append(_line(184, 216, 184, 244, sw=0.9, color=GREY))
    o.append(_line(512, 216, 512, 244, sw=0.9, color=GREY))
    o.append(_dim_h(184, 512, 240, "Iₐ", tag))
    return _caption("".join(o), 280,
                    "Hình 5.15: Biến áp vi sai tuyến tính.",
                    "Figure 5.15: Linear variable differential transformer.",
                    "Mặt cắt LVDT gồm hai cuộn thứ cấp, một cuộn sơ cấp giữa và lõi di động, cùng các kích thước s, p, rₒ, rᵢ và Iₐ.",
                    "LVDT cross-section with two secondary windings, a central primary and a movable core, with dimensions s, p, rₒ, rᵢ and Iₐ")


# ------------------------------------------------------------------ 5.16
@_reg
def fig_f0516():
    tag = "f0516"
    o = [_defs_for(tag)]
    # (a) Nested cylinders: axial overlap changes.
    o.append(_hatch(60, 82, 190, 14, tag))
    o.append(_hatch(60, 158, 190, 14, tag))
    o.append(_line(60, 82, 60, 172, sw=1.1))
    o.append(_hatch(150, 106, 160, 12, tag))
    o.append(_hatch(150, 168, 160, 12, tag))
    o.append(_line(310, 106, 310, 180, sw=1.1))
    o.append(A(tag, 144, 143, 92, 143, sw=1.1))
    o.append(A(tag, 286, 143, 326, 143, sw=1.1))
    o.append(T(72, 74, "X", 11, anchor="start"))
    o.append(T(298, 196, "Y", 11, anchor="start"))
    o.append(T(185, 226, "(a)", 10))
    # (b) Two plates: separation changes.
    o.append(_rect(410, 96, 200, 12, fill="#ffffff", sw=1.2))
    o.append(_rect(410, 178, 200, 12, fill="#ffffff", sw=1.2))
    o.append(A(tag, 510, 114, 510, 172, sw=1.1))
    o.append(A(tag, 510, 172, 510, 114, sw=1.1))
    o.append(T(510, 226, "(b)", 10))
    return _caption("".join(o), 250,
                    "Hình 5.16: Điện dung như cảm biến dịch chuyển bằng biến đổi hình học.",
                    "Figure 5.16: Capacitance as a displacement sensor by geometrical variation.",
                    "Hai cách biến đổi hình học: (a) diện tích chồng lấp của hai hình trụ X và Y thay đổi; (b) khoảng cách giữa hai bản cực thay đổi.",
                    "Two geometrical variations: (a) the overlap area of nested cylinders X and Y changes; (b) the separation of two plates changes")


# ------------------------------------------------------------------ 5.17
@_reg
def fig_f0517():
    tag = "f0517"
    o = [_defs_for(tag)]
    # (a) Semicircular plates with a rotating dielectric vane.
    o.append(_circle(80, 170, 3, fill="#ffffff", sw=1.1))
    o.append(_line(83, 170, 108, 170, sw=1.2))
    o.append(_path("M 108 170 A 88 88 0 0 1 284 170 Z", sw=1.3))
    o.append(_path("M 124 170 A 72 72 0 0 1 268 170 Z", sw=1.1, color=GREY))
    o.append(_path("M 196 170 C 178 138 186 108 210 102 "
                   "C 236 96 252 128 240 170 Z", fill="#eef3fb", sw=1.2))
    o.append(_path("M 210 102 A 72 72 0 0 1 268 170", sw=1.0,
                   color=GREY, dash="4 3"))
    o.append(A(tag, 196, 188, 224, 220, sw=1.1))
    o.append(T(228, 226, "V", 10, anchor="start"))
    o.append(T(185, 250, "(a)", 10))
    # (b) Hollow cylinder liquid-level gauge.
    o.append(_rect(452, 74, 12, 176, fill="#ffffff", sw=1.2))
    o.append(_rect(544, 74, 12, 176, fill="#ffffff", sw=1.2))
    o.append(_line(458, 250, 550, 250, sw=1.2))
    o.append(_rect(488, 96, 32, 132, fill="#ffffff", sw=1.2))
    o.append(_rect(466, 156, 76, 92, fill="#dceaf2", sw=0.0))
    o.append(_line(466, 156, 542, 156, sw=1.0, color=BLUE))
    o.append(_terminal(458, 64))
    o.append(_terminal(550, 64))
    o.append(_line(458, 68, 458, 74, sw=1.2))
    o.append(_line(550, 68, 550, 74, sw=1.2))
    o.append(A(tag, 476, 162, 476, 238, sw=1.0))
    o.append(A(tag, 532, 162, 532, 238, sw=1.0))
    o.append(T(560, 118, "Liquid here is", 8, anchor="start"))
    o.append(T(560, 130, "the dielectric", 8, anchor="start"))
    o.append(_line(556, 124, 540, 170, sw=0.9, color=GREY))
    o.append(T(504, 250, "(b)", 10))
    return _caption("".join(o), 290,
                    "Hình 5.17: Điện dung với biến đổi điện môi.",
                    "Figure 5.17: Capacitance with dielectric variation.",
                    "Biến đổi điện môi: (a) bản điện môi bán tròn quay giữa hai bản cực; (b) chất lỏng trong hình trụ đóng vai trò điện môi.",
                    "Dielectric variation: (a) a rotating semicircular vane between semicircular plates; (b) liquid inside a cylinder acting as the dielectric")


# ------------------------------------------------------------------ 5.18
@_reg
def fig_f0518():
    tag = "f0518"
    o = [_defs_for(tag)]
    o.append(T(340, 46, "Differential output: C ± ΔC and C ∓ ΔC", 10))
    # Fixed outer cylinders X and Y.
    o.append(_hatch(100, 88, 200, 16, tag))
    o.append(_hatch(380, 88, 200, 16, tag))
    o.append(_hatch(100, 212, 200, 16, tag))
    o.append(_hatch(380, 212, 200, 16, tag))
    o.append(_line(100, 88, 100, 228, sw=1.1))
    o.append(_line(580, 88, 580, 228, sw=1.1))
    # Movable inner cylinder Z.
    o.append(_hatch(230, 124, 220, 16, tag))
    o.append(_hatch(230, 184, 220, 16, tag))
    o.append(_line(230, 124, 230, 200, sw=1.1))
    o.append(_line(450, 124, 450, 200, sw=1.1))
    o.append(A(tag, 214, 162, 158, 162, sw=1.1))
    o.append(A(tag, 466, 162, 522, 162, sw=1.1))
    o.append(T(200, 80, "X", 11))
    o.append(T(480, 80, "Y", 11))
    o.append(T(462, 176, "Z", 11))
    o.append(_line(300, 228, 300, 260, sw=1.1))
    o.append(_line(340, 200, 340, 260, sw=1.1))
    o.append(_line(460, 228, 460, 260, sw=1.1))
    for x in (300, 340, 460):
        o.append(_terminal(x, 264))
    return _caption("".join(o), 300,
                    "Hình 5.18: X, Y và Z là các hình trụ; diện tích giữa các bản cực thay đổi.",
                    "Figure 5.18: X, Y and Z are cylinders. Area between the plates varies.",
                    "X và Y là các hình trụ cố định, Z là hình trụ trong di động; diện tích chồng lấp thay đổi cho đầu ra vi sai C ± ΔC và C ∓ ΔC.",
                    "X and Y are fixed cylinders and Z is a movable inner cylinder; the overlap area varies for differential output C ± ΔC and C ∓ ΔC")


# ------------------------------------------------------------------ 5.19
@_reg
def fig_f0519():
    tag = "f0519"
    o = [_defs_for(tag)]
    o.append(_rect(180, 70, 320, 14, fill="#ffffff", sw=1.2))
    o.append(_rect(180, 250, 320, 14, fill="#ffffff", sw=1.2))
    o.append(_rect(180, 160, 320, 16, fill="#ffffff", sw=1.2))
    o.append(_line(160, 168, 520, 168, sw=0.9, dash="6 4", color=GREY))
    # Two equal gaps d.
    o.append(A(tag, 330, 152, 330, 90, sw=1.0))
    o.append(A(tag, 330, 90, 330, 152, sw=1.0))
    o.append(T(346, 124, "d", 11))
    o.append(A(tag, 330, 178, 330, 244, sw=1.0))
    o.append(A(tag, 330, 244, 330, 178, sw=1.0))
    o.append(T(346, 214, "d", 11))
    # Displacement of the middle plate.
    o.append(A(tag, 162, 150, 162, 182, sw=1.0))
    o.append(A(tag, 162, 182, 162, 150, sw=1.0))
    o.append(T(146, 172, "x", 10, anchor="end"))
    o.append(T(184, 62, "Q", 11, anchor="start"))
    o.append(T(196, 155, "M", 11))
    o.append(T(184, 282, "P", 11, anchor="start"))
    # Output labels on the right.
    o.append(A(tag, 542, 92, 542, 156, sw=1.0))
    o.append(A(tag, 542, 156, 542, 92, sw=1.0))
    o.append(T(556, 128, "C₂, V₂", 9, anchor="start"))
    o.append(A(tag, 542, 192, 542, 246, sw=1.0))
    o.append(A(tag, 542, 246, 542, 192, sw=1.0))
    o.append(T(556, 222, "C₁, V₁", 9, anchor="start"))
    return _caption("".join(o), 320,
                    "Hình 5.19: Khoảng cách giữa các bản cực thay đổi.",
                    "Figure 5.19: Distance between the plates varies.",
                    "Bản M di động giữa hai bản cố định Q và P; khoảng cách d thay đổi nên điện dung C₁, V₁ và C₂, V₂ thay đổi ngược chiều nhau.",
                    "Movable plate M between fixed plates Q and P; the distance d varies so capacitances C₁, V₁ and C₂, V₂ change in opposition")


# ------------------------------------------------------------------ 5.20
@_reg
def fig_f0520():
    tag = "f0520"
    o = [_defs_for(tag)]
    # Outer cylinder Z.
    o.append(_hatch(120, 70, 440, 16, tag))
    o.append(_hatch(120, 236, 440, 16, tag))
    o.append(_line(120, 70, 120, 252, sw=1.1))
    o.append(_line(560, 70, 560, 252, sw=1.1))
    # Fixed electrodes X and Y, movable dielectric W.
    o.append(_hatch(160, 146, 100, 22, tag))
    o.append(_hatch(420, 146, 100, 22, tag))
    o.append(_hatch(270, 106, 140, 22, tag))
    o.append(_hatch(270, 188, 140, 22, tag))
    o.append(_line(270, 128, 270, 188, sw=1.0))
    o.append(_line(410, 128, 410, 188, sw=1.0))
    o.append(A(tag, 258, 158, 198, 158, sw=1.1))
    o.append(A(tag, 422, 158, 482, 158, sw=1.1))
    o.append(T(210, 184, "X", 11))
    o.append(T(470, 184, "Y", 11))
    o.append(T(480, 100, "W", 11, anchor="start"))
    o.append(T(340, 264, "Z", 11))
    # Terminals.
    o.append(_line(210, 168, 210, 282, sw=1.1))
    o.append(_line(340, 252, 340, 282, sw=1.1))
    o.append(_line(470, 168, 470, 282, sw=1.1))
    for x in (210, 340, 470):
        o.append(_terminal(x, 286))
    return _caption("".join(o), 320,
                    "Hình 5.20: Tụ điện biến đổi với đầu ra vi sai.",
                    "Figure 5.20: Variable capacitor with differential output.",
                    "Các hình trụ X và Y cố định, hình trụ điện môi W di động bên trong hình trụ Z; chuyển động của W tạo đầu ra vi sai.",
                    "Fixed cylinders X and Y, a movable dielectric cylinder W inside cylinder Z; motion of W gives a differential output")


# ------------------------------------------------------------------ 5.21
@_reg
def fig_f0521():
    tag = "f0521"
    o = [_defs_for(tag)]
    # Excitation source.
    o.append(_circle(120, 180, 26, fill="#ffffff", sw=1.2))
    o.append(T(120, 173, "+", 11))
    o.append(T(120, 192, "−", 11))
    o.append(T(120, 232, "eₑₓ", 10))
    o.append(_line(120, 154, 120, 95, sw=1.2))
    o.append(_line(120, 95, 200, 95, sw=1.2))
    o.append(_cap_series(200, 95, 330, tag, "Cf"))
    o.append(_line(330, 95, 390, 95, sw=1.2))
    o.append(_line(390, 70, 390, 169, sw=1.2))
    o.append(_line(390, 169, 415, 169, sw=1.2))
    # Ideal op-amp.
    o.append(_opamp(450, 180, scale=1.0))
    # Variable feedback capacitor.
    o.append(_cap_var_series(390, 70, 485, tag, "Cx"))
    o.append(_line(485, 70, 485, 180, sw=1.2))
    # Non-inverting input grounded.
    o.append(_line(415, 193, 370, 193, sw=1.2))
    o.append(_line(370, 193, 370, 258, sw=1.2))
    o.append(_ground(370, 258))
    o.append(_line(120, 206, 120, 258, sw=1.2))
    o.append(_ground(120, 258))
    # Output and reference.
    o.append(_line(485, 180, 560, 180, sw=1.2))
    o.append(_terminal(560, 180))
    o.append(T(590, 184, "eₒ", 11, anchor="start"))
    o.append(_line(560, 180, 560, 258, sw=1.2))
    o.append(_ground(560, 258))
    return _caption("".join(o), 300,
                    "Hình 5.21: Tuyến tính hóa cảm biến điện dung.",
                    "Figure 5.21: Linearisation of capacitance sensor.",
                    "Mạch khuếch đại thuật toán với tụ cố định Cf ở đầu vào và tụ biến đổi Cx ở hồi tiếp, cho đầu ra eₒ tỷ lệ tuyến tính với khoảng cách.",
                    "Op-amp circuit with fixed capacitor Cf in the input and variable capacitor Cx in the feedback path for a linear output eₒ")


# ------------------------------------------------------------------ 5.22
@_reg
def fig_f0522():
    tag = "f0522"
    o = [_defs_for(tag)]
    # Body and inner chamber.
    o.append(_rect(140, 74, 400, 178, fill="#ffffff", sw=1.3))
    o.append(_rect(164, 96, 352, 134, fill="#ffffff", sw=1.1))
    # Stationary plates X and Y.
    o.append(_hatch(276, 110, 8, 100, tag))
    o.append(_hatch(396, 110, 8, 100, tag))
    # Stretched diaphragm as the movable plate.
    o.append(_path("M 340 104 C 306 138 306 182 340 216 "
                   "C 374 182 374 138 340 104 Z", fill="#eef3fb", sw=1.2))
    o.append(_line(340, 104, 340, 216, sw=1.1, color=GREY))
    o.append(T(340, 58, "Stationary plates of capacitor", 9))
    o.append(A(tag, 306, 66, 280, 116, sw=0.9))
    o.append(A(tag, 374, 66, 400, 116, sw=0.9))
    o.append(A(tag, 492, 150, 360, 156, sw=0.9))
    o.append(T(500, 122, "Stretched", 9, anchor="start"))
    o.append(T(500, 136, "stainless steel", 9, anchor="start"))
    o.append(T(500, 150, "Diaphragm", 9, anchor="start"))
    o.append(T(500, 164, "(movable plate", 9, anchor="start"))
    o.append(T(500, 178, "of capacitor)", 9, anchor="start"))
    # Pressures from both sides.
    o.append(A(tag, 96, 162, 164, 162, sw=1.1))
    o.append(A(tag, 584, 162, 516, 162, sw=1.1))
    o.append(T(92, 148, "Pressure", 9, anchor="start"))
    o.append(T(588, 148, "Pressure", 9, anchor="end"))
    # Terminals.
    o.append(_line(280, 210, 280, 284, sw=1.1))
    o.append(_line(340, 216, 340, 284, sw=1.1))
    o.append(_line(400, 210, 400, 284, sw=1.1))
    for x in (280, 340, 400):
        o.append(_terminal(x, 290))
    for x, lab in ((280, "X"), (340, "M"), (400, "Y")):
        o.append(T(x, 310, lab, 10))
    return _caption("".join(o), 330,
                    "Hình 5.22: Đầu dò áp suất tụ điện vi sai.",
                    "Figure 5.22: Differential–capacitor pressure pickup.",
                    "Hai bản cực cố định X và Y đặt hai bên màng thép không gỉ M căng; áp suất hai chiều làm màng chuyển động.",
                    "Two stationary plates X and Y on either side of a stretched stainless-steel diaphragm M; pressure on both sides deflects the diaphragm")


# ------------------------------------------------------------------ 5.23
@_reg
def fig_f0523():
    tag = "f0523"
    o = [_defs_for(tag)]
    o.append(_circle(120, 170, 26, fill="#ffffff", sw=1.2))
    o.append(_path("M 108 170 Q 114 158 120 170 Q 126 182 132 170", sw=1.3))
    o.append(_line(120, 144, 120, 70, sw=1.2))
    o.append(_line(120, 70, 420, 70, sw=1.2))
    o.append(_line(120, 196, 120, 270, sw=1.2))
    o.append(_line(120, 270, 420, 270, sw=1.2))
    o.append(T(160, 175, "2.5 kHz", 9, anchor="start"))
    # Bridge arms: resistive left, capacitive right.
    o.append(_line(280, 170, 313, 146, sw=1.2))
    o.append(_line(387, 94, 420, 70, sw=1.2))
    o.append(_line(280, 170, 313, 194, sw=1.2))
    o.append(_line(387, 246, 420, 270, sw=1.2))
    o.append(_res(350, 120, -35.5, length=90))
    o.append(_res(350, 220, 35.5, length=90))
    o.append(_cap_diag(420, 70, 560, 170))
    o.append(_cap_diag(420, 270, 560, 170))
    o.append(T(505, 100, "X", 10))
    o.append(T(505, 246, "Y", 10))
    o.append(T(578, 174, "M", 10, anchor="start"))
    # Differential output across the horizontal diagonal.
    o.append(_line(280, 170, 350, 170, sw=1.2))
    o.append(_terminal(355, 170))
    o.append(_terminal(395, 170))
    o.append(_line(400, 170, 560, 170, sw=1.2))
    o.append(T(375, 158, "eₒ", 10))
    return _caption("".join(o), 300,
                    "Hình 5.23: Mạch cầu của đầu dò áp suất vi sai.",
                    "Figure 5.23: The bridge circuit of differential pressure pickup.",
                    "Cầu đo gồm nguồn 2.5 kHz, hai nhánh điện trở và hai tụ X, Y quanh màng M; đầu ra eₒ lấy theo đường chéo.",
                    "Bridge circuit with a 2.5 kHz source, two resistive arms and two capacitors X and Y around diaphragm M, with output eₒ")


# ------------------------------------------------------------------ 5.24
@_reg
def fig_f0524():
    tag = "f0524"
    o = [_defs_for(tag)]
    # Variable capacitor with a fixed and a movable plate.
    o.append(_path("M 150 110 Q 162 150 150 190", sw=1.4))
    o.append(_path("M 172 110 Q 184 150 172 190", sw=1.4))
    o.append(A(tag, 164, 180, 164, 120, sw=1.0))
    o.append(A(tag, 164, 120, 164, 180, sw=1.0))
    o.append(T(138, 154, "d", 11, anchor="end"))
    # Series loop: capacitor, resistor R, excitation source.
    o.append(_line(150, 110, 150, 62, sw=1.2))
    o.append(_line(150, 62, 480, 62, sw=1.2))
    o.append(_line(150, 190, 150, 224, sw=1.2))
    o.append(_line(150, 224, 480, 224, sw=1.2))
    o.append(_line(480, 62, 480, 92, sw=1.2))
    o.append(_res(480, 122, 90, length=58))
    o.append(T(458, 122, "R", 10, anchor="end"))
    o.append(_line(480, 151, 480, 186, sw=1.2))
    o.append(_line(462, 190, 498, 190, sw=1.6))
    o.append(_line(468, 200, 492, 200, sw=1.6))
    o.append(_line(480, 200, 480, 224, sw=1.2))
    o.append(T(454, 201, "eₑₓ", 9, anchor="end"))
    # Output across R.
    o.append(_line(480, 62, 560, 62, sw=1.2))
    o.append(_terminal(560, 62))
    o.append(_line(480, 151, 560, 151, sw=1.2))
    o.append(_terminal(560, 151))
    o.append(T(590, 106, "eₒ", 11, anchor="start"))
    return _caption("".join(o), 260,
                    "Hình 5.24: Tụ biến đổi với diện tích bản cực cố định.",
                    "Figure 5.24: Variable capacitor with fixed plate area.",
                    "Tụ có một bản cực cố định và một bản cực di động; khoảng cách d thay đổi, điện trở R và nguồn eₑₓ mắc nối tiếp, đầu ra eₒ trên R.",
                    "Capacitor with one fixed and one movable plate; distance d varies, resistor R and source eₑₓ are in series, output eₒ across R")


# ------------------------------------------------------------------ 5.25
@_reg
def fig_f0525():
    tag = "f0525"
    o = [_defs_for(tag)]
    # Magnitude plot.
    o.append(_line(150, 170, 566, 170, sw=1.2))
    o.append(A(tag, 546, 170, 566, 170, sw=1.1))
    o.append(_line(150, 170, 150, 52, sw=1.2))
    o.append(A(tag, 150, 74, 150, 50, sw=1.1))
    o.append(T(62, 60, "Magnitude", 9, anchor="start"))
    o.append(T(158, 74, "|eₒ/dᵢ (jω)|", 9, anchor="start"))
    o.append(_line(150, 92, 470, 92, sw=1.0, dash="6 4", color=GREY))
    o.append(_sigmoid(170, 470, 92, 164, rising=True))
    o.append(_line(470, 92, 470, 170, sw=1.0, dash="6 4", color=GREY))
    o.append(T(500, 58, "dᵢ ≈ d − dₒ", 9, anchor="start"))
    o.append(T(500, 78, "dᵢ/dₒ < 0.1", 9, anchor="start"))
    o.append(T(500, 120, "Small motions", 9, anchor="start"))
    o.append(T(576, 174, "ω", 10, anchor="start"))
    # Phase plot.
    o.append(_line(150, 400, 566, 400, sw=1.2))
    o.append(A(tag, 546, 400, 566, 400, sw=1.1))
    o.append(_line(150, 400, 150, 282, sw=1.2))
    o.append(A(tag, 150, 304, 150, 280, sw=1.1))
    o.append(T(66, 292, "Phase", 9, anchor="start"))
    o.append(T(158, 304, "|eₒ/dᵢ (jω)|", 9, anchor="start"))
    o.append(T(142, 296, "+90°", 9, anchor="end"))
    o.append(T(142, 404, "0°", 9, anchor="end"))
    o.append(_sigmoid(170, 470, 396, 302, rising=True))
    o.append(_line(470, 302, 470, 400, sw=1.0, dash="6 4", color=GREY))
    o.append(A(tag, 478, 320, 506, 320, sw=1.0))
    o.append(T(512, 316, "Frequency range", 8, anchor="start"))
    o.append(T(512, 328, "for accurate", 8, anchor="start"))
    o.append(T(512, 340, "measurement", 8, anchor="start"))
    o.append(T(576, 404, "ω", 10, anchor="start"))
    return _caption("".join(o), 430,
                    "Hình 5.25: Đồ thị độ tăng và pha của micro tụ điện.",
                    "Figure 5.25: Gain and phase plot of capacitor microphone.",
                    "Đồ thị độ tăng tăng từ 0 tới giá trị ổn định và pha giảm từ +90° về 0° theo ω; vùng tần số đo chính xác nằm sau điểm gãy.",
                    "Gain rises from zero to a plateau and phase falls from +90° to 0° versus ω, with the accurate measurement frequency range beyond the corner")


# ------------------------------------------------------------------ 5.26
@_reg
def fig_f0526():
    tag = "f0526"
    o = [_defs_for(tag)]
    # Excitation loop and primary winding.
    o.append(_circle(100, 190, 26, fill="#ffffff", sw=1.2))
    o.append(_path("M 88 190 Q 94 178 100 190 Q 106 202 112 190", sw=1.3))
    o.append(T(100, 234, "eex", 10))
    o.append(_line(100, 164, 100, 118, sw=1.2))
    o.append(_line(100, 118, 190, 118, sw=1.2))
    o.append(_line(190, 118, 190, 138, sw=1.2))
    o.append(_coil(190, 170, tag, turns=5, w=18, h=64))
    o.append(_line(190, 202, 190, 260, sw=1.2))
    o.append(_line(100, 260, 190, 260, sw=1.2))
    o.append(_line(100, 260, 100, 216, sw=1.2))
    # Movable core and displacement Xi.
    o.append(_path("M 265 236 L 265 160 Q 265 144 280 144 "
                   "Q 295 144 295 160 L 295 236 Z", fill="#e9e3d6", sw=1.2))
    o.append(_line(280, 236, 280, 282, sw=1.1))
    o.append(A(tag, 250, 242, 250, 286, sw=1.0))
    o.append(A(tag, 250, 286, 250, 242, sw=1.0))
    o.append(T(236, 266, "Xi", 10, anchor="end"))
    # Two secondary windings sharing a centre tap.
    o.append(_coil(360, 170, tag, turns=5, w=18, h=64))
    o.append(_coil(360, 270, tag, turns=5, w=18, h=64))
    o.append(_line(360, 138, 360, 115, sw=1.2))
    o.append(_line(360, 115, 520, 115, sw=1.2))
    o.append(_line(360, 202, 430, 202, sw=1.2))
    o.append(_line(430, 202, 430, 238, sw=1.2))
    o.append(_line(360, 238, 430, 238, sw=1.2))
    o.append(_line(430, 202, 465, 170, sw=1.2))
    o.append(_line(430, 238, 430, 270, sw=1.2))
    o.append(_line(430, 270, 465, 270, sw=1.2))
    o.append(_line(360, 302, 360, 325, sw=1.2))
    o.append(_line(360, 325, 520, 325, sw=1.2))
    # Two diode bridges with resistor loads.
    o.append(_bridge(520, 170, 55, tag, "R"))
    o.append(_bridge(520, 270, 55, tag, "R"))
    o.append(_line(575, 170, 606, 170, sw=1.2))
    o.append(_terminal(606, 170))
    o.append(_line(575, 270, 606, 270, sw=1.2))
    o.append(_terminal(606, 270))
    o.append(T(640, 220, "eo", 11))
    return _caption("".join(o), 400,
                    "Hình 5.26: Bài toán 1.",
                    "Figure 5.26: Problem 1.",
                    "Mạch bài toán 1: nguồn eex kích thích cuộn sơ cấp, lõi dịch chuyển Xi, hai cuộn thứ cấp mỗi cuộn nối với cầu diode và điện trở R, đầu ra eo.",
                    "Problem 1 circuit: source eex drives the primary, core displacement Xi, two secondary windings each feeding a diode bridge with resistor R and output eo")


# ------------------------------------------------------------------ 5.27
@_reg
def fig_f0527():
    tag = "f0527"
    o = [_defs_for(tag)]
    # Primary loop.
    o.append(_terminal(55, 140))
    o.append(_terminal(55, 290))
    o.append(T(48, 218, "eₑₓ", 10, anchor="end"))
    o.append(_line(55, 140, 115, 140, sw=1.2))
    o.append(_res(145, 140, 0, length=60))
    o.append(T(145, 114, "Rₚ", 10))
    o.append(_line(175, 140, 210, 140, sw=1.2))
    o.append(_line(210, 140, 210, 180, sw=1.2))
    o.append(_coil(210, 215, tag, turns=4, w=18, h=70))
    o.append(T(238, 215, "Lₚ", 10, anchor="start"))
    o.append(_line(210, 250, 210, 290, sw=1.2))
    o.append(_line(55, 290, 210, 290, sw=1.2))
    # Mutual coupling indicated between primary and secondary windings.
    for yy in (186, 214, 242):
        o.append(_path("M 244 %s Q 268 %s 244 %s" % (yy, yy + 14, yy + 28),
                       sw=0.9, color=GREY))
    # Upper secondary branch.
    o.append(_coil(330, 150, tag, turns=4, w=18, h=60))
    o.append(T(356, 150, "Lₛ", 10, anchor="start"))
    o.append(_line(330, 180, 330, 193, sw=1.2))
    o.append(_circle(330, 210, 17, fill="#ffffff", sw=1.2))
    o.append(T(330, 205, "+", 10))
    o.append(T(330, 220, "−", 10))
    o.append(T(356, 210, "eₛ₁", 10, anchor="start"))
    o.append(_line(330, 120, 380, 120, sw=1.2))
    o.append(_res(408, 120, 0, length=52))
    o.append(T(408, 96, "Rₛ", 10))
    o.append(_line(434, 120, 470, 120, sw=1.2))
    o.append(_terminal(470, 120))
    o.append(_line(330, 227, 390, 227, sw=1.2))
    o.append(_line(390, 227, 390, 245, sw=1.2))
    o.append(_line(390, 245, 442, 245, sw=1.2))
    # Lower secondary branch.
    o.append(_coil(330, 290, tag, turns=4, w=18, h=60))
    o.append(T(356, 290, "Lₛ", 10, anchor="start"))
    o.append(_line(330, 320, 330, 333, sw=1.2))
    o.append(_circle(330, 350, 17, fill="#ffffff", sw=1.2))
    o.append(T(330, 345, "+", 10))
    o.append(T(330, 360, "−", 10))
    o.append(T(356, 350, "eₛ₂", 10, anchor="start"))
    o.append(_line(330, 260, 442, 260, sw=1.2))
    o.append(_line(442, 260, 442, 245, sw=1.2))
    o.append(_line(330, 367, 380, 367, sw=1.2))
    o.append(_res(408, 367, 0, length=52))
    o.append(T(408, 343, "Rₛ", 10))
    o.append(_line(434, 367, 470, 367, sw=1.2))
    o.append(_terminal(470, 367))
    o.append(T(492, 240, "eₒ", 11, anchor="start"))
    # Voltmeter Rm across the output terminals.
    o.append(_line(470, 120, 584, 120, sw=1.2))
    o.append(_line(584, 120, 584, 206, sw=1.2))
    o.append(_res(584, 240, 90, length=66))
    o.append(T(612, 240, "Rₘ", 10, anchor="start"))
    o.append(_line(584, 273, 584, 367, sw=1.2))
    o.append(_line(470, 367, 584, 367, sw=1.2))
    return _caption("".join(o), 400,
                    "Hình 5.27: Bài toán 2.",
                    "Figure 5.27: Problem 2.",
                    "Mạch tương đương LVDT của bài toán 2: cuộn sơ cấp Rₚ, Lₚ được kích thích eₑₓ; hai cuộn thứ cấp Lₛ, Rₛ với nguồn cảm ứng eₛ₁, eₛ₂; đầu ra eₒ đo bằng vôn kế Rₘ.",
                    "LVDT equivalent circuit for Problem 2: primary Rₚ, Lₚ driven by eₑₓ; two secondary branches Lₛ, Rₛ with induced sources eₛ₁ and eₛ₂; output eₒ measured by voltmeter Rₘ")
