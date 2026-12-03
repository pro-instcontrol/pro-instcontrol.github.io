# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 7, figures 7.1-7.19."""
from fiifig07_common import (make_registry, esc, T, _defs_for, A, _res, _bat,
                             _coil, _cap_across, _cap_series, _opamp, _axes,
                             _caption, _rect, _line, _circle, _ellipse, _poly,
                             _path, svg, BLUE, GREEN, GREY, INK, RED)

FIGS, _reg = make_registry("a")

import math


# ------------------------------------------------------------------ helpers
def _arc(cx, cy, r, a0, a1, step=4):
    """Points on a circular arc, angles in degrees (y grows downwards)."""
    n = max(2, int(abs(a1 - a0) / float(step)))
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / float(n))),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / float(n))))
            for i in range(n + 1)]


def _flow(tag, x1, x2, y, n=3, dy=13, color=BLUE):
    """Parallel flow arrows inside a horizontal bore."""
    o = []
    for i in range(n):
        yy = y + (i - (n - 1) / 2.0) * dy
        o.append(A(tag, x1, yy, x2, yy, sw=1.0, color=color))
    return "".join(o)


def _pipe(x0, x1, y, half, tag, wall=10):
    """Side view of a pipe: two hatched walls around an open bore."""
    return (_rect(x0, y - half - wall, x1 - x0, wall,
                  fill="url(#%s_h6)" % tag, sw=1.1)
            + _rect(x0, y + half, x1 - x0, wall,
                    fill="url(#%s_h6)" % tag, sw=1.1))


def _plate(x, y, half, w=9, hole=0.42):
    """Orifice plate in side view, with a central round opening."""
    r = half * hole
    up = half + 11 - r
    return (_rect(x - w / 2.0, y - half - 11, w, up,
                  fill="#cfd8e3", sw=1.1)
            + _rect(x - w / 2.0, y + r, w, up,
                    fill="#cfd8e3", sw=1.1))


def _uman(tag, cx, ytop, w=56, h=84, frac_l=0.38, frac_r=0.62):
    """U-tube manometer with a light-blue indicating liquid."""
    lx, rx = cx - w / 2.0, cx + w / 2.0
    yb = ytop + h
    o = [_path("M %s %s L %s %s C %s %s %s %s %s %s L %s %s"
               % (lx, ytop, lx, yb - 12, lx, yb, rx, yb, rx, yb - 12, rx, ytop),
               sw=1.3)]
    ll, lr = ytop + frac_l * h, ytop + frac_r * h
    o.append(_path("M %s %s L %s %s C %s %s %s %s %s %s L %s %s Z"
                   % (lx + 2, ll, lx + 2, yb - 12, lx + 2, yb - 1,
                      rx - 2, yb - 1, rx - 2, yb - 12, rx - 2, lr),
                   fill="#cfe3f2", sw=0))
    return "".join(o)


def _profile(x0, x1, y, rfun, color=INK, sw=1.4):
    """Upper and lower outlines of a body of revolution in side view."""
    n = 96
    top, bot = [], []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / float(n)
        r = rfun(x)
        top.append((x, y - r))
        bot.append((x, y + r))
    return _poly(top, sw=sw, color=color) + _poly(bot, sw=sw, color=color)


def _smooth(u):
    """Smooth step from 0 to 1 used for nozzle and tube profiles."""
    return 3 * u * u - 2 * u * u * u


# ------------------------------------------------------------------- 7.1
@_reg
def fig_f0701():
    tag = "f0701"
    o = [_defs_for(tag)]
    y, half = 170, 30
    o.append(_pipe(60, 620, y, half, tag))
    o.append(_plate(310, y, half))
    o.append(_flow(tag, 100, 260, y))
    o.append(T(180, 148, "Flow Q", 9))
    # impulse lines from the two taps up to the differential-pressure cell
    for x in (220, 430):
        o.append(_line(x, y - half - 10, x, 78, sw=1.2))
        o.append(_circle(x, y - half - 10, 3, fill="#ffffff", sw=1.0))
    o.append(_line(220, 78, 250, 78, sw=1.2))
    o.append(_line(430, 78, 400, 78, sw=1.2))
    o.append(_rect(250, 58, 150, 40, fill="#eef3fb", sw=1.2))
    o.append(T(325, 76, "D/P cell", 10, weight="600"))
    o.append(T(325, 90, "dP = P1 - P2", 8))
    o.append(T(196, 116, "P1", 9, anchor="end"))
    o.append(T(454, 116, "P2", 9, anchor="start"))
    o.append(A(tag, 325, 58, 325, 28, sw=1.2))
    o.append(T(325, 22, "Flow output", 8))
    o.append(T(310, 252, "Primary element: orifice plate", 9))
    # pipe diameter dimension
    o.append(_line(88, y - half - 10, 88, y + half + 10, sw=0.9, color=GREY))
    o.append(_line(82, y - half - 10, 94, y - half - 10, sw=0.9, color=GREY))
    o.append(_line(82, y + half + 10, 94, y + half + 10, sw=0.9, color=GREY))
    o.append(T(72, y + 4, "D", 9, anchor="end"))
    return _caption("".join(o), 300,
                    "Hình 7.1: Lưu lượng kế chênh áp.",
                    "Figure 7.1: A differential pressure flowmeter.",
                    "Sơ đồ đường ống có tấm chấn lưu giữa hai điểm lấy áp suất P1 và P2, "
                    "hai đường dẫn tới bộ đo chênh áp và tín hiệu đầu ra tỉ lệ với lưu lượng.",
                    "Pipe with an orifice plate between two pressure taps feeding a "
                    "differential-pressure cell whose output represents the flow rate")


# ------------------------------------------------------------------- 7.2
@_reg
def fig_f0702():
    tag = "f0702"
    o = [_defs_for(tag)]
    o.append(_axes(90, 210, 600, 55, "Pipe length", "Pressure P"))

    def pres(x):
        if x <= 280:
            return 88 + 6 * (x - 120) / 160.0
        if x <= 300:
            return 94 + 32 * (x - 280) / 20.0
        if x <= 355:
            return 126 + 42 * (x - 300) / 55.0
        if x <= 450:
            return 168 - 33 * (x - 355) / 95.0
        return 135 - 2 * (x - 450) / 130.0

    pts = []
    for i in range(161):
        x = 120 + 460 * i / 160.0
        pts.append((x, pres(x)))
    o.append(_poly(pts, sw=2.0, color=BLUE))
    o.append(_line(120, pres(580), 580, pres(580), sw=1.0,
                   dash="4 4", color=GREY))
    o.append(T(120, pres(120) - 10, "P1", 8))
    o.append(T(592, pres(580) + 3, "P2", 8, anchor="start"))
    o.append(_circle(355, pres(355), 3, fill=RED, sw=0))
    o.append(_line(355, pres(355), 392, 202, sw=0.9, color=GREY))
    o.append(T(397, 205, "Vena contracta", 8, anchor="start"))
    o.append(T(470, 154, "Permanent loss", 8, anchor="start", color=GREY))
    # pipe aligned with the pressure plot
    py, ph = 285, 26
    o.append(_pipe(100, 600, py, ph, tag))
    o.append(_plate(300, py, ph))
    o.append(_flow(tag, 120, 260, py))
    o.append(_line(300, 218, 300, py - ph - 10, sw=0.9,
                   dash="3 3", color=GREY))
    o.append(T(170, 344, "Upstream", 8))
    o.append(T(480, 344, "Downstream", 8))
    o.append(T(300, 362, "Orifice plate", 8))
    return _caption("".join(o), 380,
                    "Hình 7.2: Biến thiên áp suất dọc chiều dài ống gần tấm chấn lưu.",
                    "Figure 7.2: Variation of pressure along the pipe length near the orifice plate.",
                    "Đồ thị áp suất dọc đường ống: áp suất giảm mạnh tại tấm chấn, "
                    "xuống thấp nhất tại chỗ thắt lưu rồi phục hồi một phần, "
                    "phía dưới có tổn thất áp suất vĩnh viễn.",
                    "Pressure plot along the pipe: a sharp drop at the orifice, a minimum "
                    "at the vena contracta, partial recovery downstream and a permanent pressure loss")


# ------------------------------------------------------------------- 7.3
@_reg
def fig_f0703():
    tag = "f0703"
    o = [_defs_for(tag)]
    o.append(_axes(100, 270, 560, 60, "Flow rate Q", "dP"))

    def dp(x):
        u = (x - 100) / 440.0
        return 270 - 200 * u * u

    qmin, qmax = 230, 470
    o.append(_rect(qmin, dp(qmax), qmax - qmin, dp(qmin) - dp(qmax),
                   fill="#eef3fb", sw=0))
    for x in (qmin, qmax):
        o.append(_line(x, dp(x), x, 270, sw=1.0, dash="3 3", color=GREY))
        o.append(_line(100, dp(x), x, dp(x), sw=1.0, dash="3 3", color=GREY))
    pts = []
    for i in range(101):
        x = 100 + 440 * i / 100.0
        pts.append((x, dp(x)))
    o.append(_poly(pts, sw=2.0, color=BLUE))
    o.append(T(qmin, 286, "Qmin", 8))
    o.append(T(qmax, 286, "Qmax", 8))
    o.append(T(92, dp(qmin) + 3, "dPmin", 8, anchor="end"))
    o.append(T(92, dp(qmax) + 3, "dPmax", 8, anchor="end"))
    o.append(T(350, 186, "Useful range", 9, color=BLUE, weight="600"))
    o.append(T(330, 312, "dP = k Q^2 (square-law characteristic)", 9))
    return _caption("".join(o), 340,
                    "Hình 7.3: Dải đo hữu ích của lưu lượng kế chênh áp.",
                    "Figure 7.3: Useful range of differential pressure flowmeter.",
                    "Đồ thị chênh áp theo lưu lượng có dạng bậc hai, "
                    "vùng đo hữu ích nằm giữa Qmin và Qmax tương ứng với dPmin và dPmax.",
                    "Square-law differential-pressure characteristic with the useful "
                    "range bounded by Qmin, Qmax and the corresponding pressure differences")


# ------------------------------------------------------------------- 7.4
@_reg
def fig_f0704():
    tag = "f0704"
    o = [_defs_for(tag)]
    o.append(_axes(100, 260, 590, 60, "Flow rate Q", "Error (%)"))
    for y in (128, 160, 192):
        o.append(_line(100, y, 590, y, sw=1.0, dash="4 4", color=GREY))
    o.append(T(600, 131, "+2%", 8, anchor="start"))
    o.append(T(600, 195, "-2%", 8, anchor="start"))

    def err(x):
        return 0.6 + 7.0 * math.exp(-(x - 100) / 90.0)

    pts = []
    for i in range(121):
        x = 100 + 480 * i / 120.0
        pts.append((x, 160 - 16 * err(x)))
    o.append(_poly(pts, sw=2.0, color=RED))
    o.append(_line(250, 128, 250, 260, sw=1.0, dash="3 3", color=GREY))
    o.append(T(250, 278, "Minimum flow", 8))
    o.append(T(155, 100, "Meter error", 8, anchor="start", color=RED))
    o.append(_line(155, 104, 190, 118, sw=0.9, color=GREY))
    o.append(T(340, 306, "Relative error falls as flow increases", 9))
    return _caption("".join(o), 330,
                    "Hình 7.4: Sai số trong đo lường.",
                    "Figure 7.4: Error in measurement.",
                    "Đồ thị sai số tương đối giảm dần khi lưu lượng tăng; "
                    "đường giới hạn ±2% xác định lưu lượng nhỏ nhất đo được chính xác.",
                    "Relative error curve decreasing with flow rate, with plus or minus "
                    "two percent tolerance limits defining the minimum accurate flow")


# ------------------------------------------------------------------- 7.5
@_reg
def fig_f0705():
    tag = "f0705"
    o = [_defs_for(tag)]
    y, half = 110, 26
    o.append(_pipe(60, 620, y, half, tag))
    o.append(_plate(320, y, half))
    o.append(_flow(tag, 100, 260, y, dy=11))
    o.append(T(180, 88, "Flow Q", 9))
    # impulse lines from the taps down to the manometer limbs
    for x in (210, 440):
        o.append(_line(x, y + half + 10, x, 200, sw=1.2))
        o.append(_circle(x, y + half + 10, 3, fill="#ffffff", sw=1.0))
    o.append(_line(210, 200, 300, 200, sw=1.2))
    o.append(_line(440, 200, 360, 200, sw=1.2))
    o.append(_uman(tag, 330, 200, w=60, h=90, frac_l=0.34, frac_r=0.66))
    o.append(T(190, 172, "P1", 9, anchor="end"))
    o.append(T(460, 172, "P2", 9, anchor="start"))
    o.append(T(330, 186, "dP = P1 - P2", 9, color=BLUE))
    o.append(T(330, 312, "U-tube differential manometer", 9))
    o.append(T(330, 332, "Flow rate is derived from the measured dP", 8.5))
    return _caption("".join(o), 350,
                    "Hình 7.5: Hệ thống đo áp suất chênh lệch.",
                    "Figure 7.5: Differential pressure measurement system.",
                    "Hai điểm lấy áp suất thượng lưu và hạ lưu được dẫn tới ống chữ U "
                    "chứa chất lỏng chỉ thị; chênh mức chất lỏng cho biết chênh áp.",
                    "Upstream and downstream taps connected to a U-tube manometer whose "
                    "liquid-level difference indicates the differential pressure")


# ------------------------------------------------------------------- 7.6
@_reg
def fig_f0706():
    tag = "f0706"
    o = [_defs_for(tag)]
    for cx, kind in ((150, "con"), (340, "ecc"), (530, "seg")):
        o.append(_circle(cx, 125, 70, fill="#e9e3d6", sw=1.4))
        o.append(_circle(cx, 125, 67, sw=0.6, color=GREY))
        if kind == "con":
            o.append(_circle(cx, 125, 30, fill="#ffffff", sw=1.2))
        elif kind == "ecc":
            o.append(_circle(cx, 141, 30, fill="#ffffff", sw=1.2))
        else:
            o.append(_path("M %s 143 Q %s 250 %s 143 Z" % (cx - 46, cx, cx + 46),
                           fill="#ffffff", sw=1.2))
    o.append(A(tag, 270, 40, 410, 40, sw=1.2))
    o.append(T(340, 30, "Flow direction", 8))
    for cx, lab in ((150, "Concentric"), (340, "Eccentric"), (530, "Segmental")):
        o.append(T(cx, 222, lab, 9, weight="600"))
    o.append(T(340, 258, "White area = opening; shaded area = plate", 8.5))
    return _caption("".join(o), 280,
                    "Hình 7.6: Các tấm chấn lưu.",
                    "Figure 7.6: Orifice plates.",
                    "Ba dạng tấm chấn lưu nhìn từ mặt trước: lỗ đồng tâm, lỗ lệch tâm "
                    "và lỗ dạng cung đoạn; phần trắng là lỗ mở.",
                    "Three front views of orifice plates: concentric, eccentric and "
                    "segmental openings, with the white areas showing the flow openings")


# ------------------------------------------------------------------- 7.7
@_reg
def fig_f0707():
    tag = "f0707"
    o = [_defs_for(tag)]
    y, half = 155, 32
    o.append(_pipe(70, 610, y, half, tag))
    o.append(_plate(330, y, half, w=10))
    # raised flange around the plate
    o.append(_rect(318, y - half - 24, 24, half + 10,
                   fill="#d8dee7", sw=1.2))
    o.append(_rect(318, y + 14, 24, half + 10,
                   fill="#d8dee7", sw=1.2))
    o.append(_flow(tag, 100, 280, y, dy=12))
    # flange taps 1 in from each face
    for x in (302, 358):
        o.append(_line(x, y - half - 10, x, 76, sw=1.2))
        o.append(_circle(x, y - half - 10, 3, fill="#ffffff", sw=1.0))
    for x in (302, 318, 342, 358):
        o.append(_line(x, 84, x, 92, sw=0.8, color=GREY))
    o.append(_line(302, 88, 318, 88, sw=0.9, color=GREY))
    o.append(_line(342, 88, 358, 88, sw=0.9, color=GREY))
    o.append(T(310, 78, "1 in", 7.5))
    o.append(T(350, 78, "1 in", 7.5))
    o.append(T(240, 66, "Upstream tap", 8, anchor="end"))
    o.append(_line(244, 63, 300, 74, sw=0.9, color=GREY))
    o.append(T(420, 66, "Downstream tap", 8, anchor="start"))
    o.append(_line(416, 63, 360, 74, sw=0.9, color=GREY))
    # pipe diameter
    o.append(_line(88, y - half - 10, 88, y + half + 10, sw=0.9, color=GREY))
    o.append(T(76, y + 4, "D", 9, anchor="end"))
    o.append(T(340, 238, "Flange taps: 25 mm (1 in) from each plate face", 9))
    o.append(T(340, 256, "Flow from left to right", 8.5))
    return _caption("".join(o), 270,
                    "Hình 7.7: Tấm chấn lưu với vòi đo mặt bích.",
                    "Figure 7.7: Orifice plate with flange taps.",
                    "Tấm chấn lưu kẹp giữa hai mặt bích; hai vòi lấy áp suất "
                    "đặt cách mỗi mặt tấm 25 mm (1 inch).",
                    "Orifice plate clamped between flanges with pressure taps located "
                    "25 mm (1 in) from each plate face")


# ------------------------------------------------------------------- 7.8
@_reg
def fig_f0708():
    tag = "f0708"
    o = [_defs_for(tag)]
    y, half = 150, 30
    o.append(_pipe(60, 620, y, half, tag))
    o.append(_plate(330, y, half))
    o.append(_flow(tag, 95, 290, y, dy=12))
    # taps at D upstream and D/2 downstream
    for x in (170, 410):
        o.append(_line(x, y - half - 10, x, 78, sw=1.2))
        o.append(_circle(x, y - half - 10, 3, fill="#ffffff", sw=1.0))
    o.append(T(170, 70, "P1 tap", 8))
    o.append(T(410, 70, "P2 tap", 8))
    # dimensions below the pipe
    yd = 226
    o.append(_line(170, yd, 330, yd, sw=1.0, color=GREY))
    o.append(_line(330, yd, 410, yd, sw=1.0, color=GREY))
    for x in (170, 330, 410):
        o.append(_line(x, yd - 5, x, yd + 5, sw=0.9, color=GREY))
    o.append(T(250, yd - 6, "D", 9))
    o.append(T(370, yd - 6, "D/2", 9))
    o.append(T(340, 262, "Upstream tap at D; downstream tap at D/2", 9))
    return _caption("".join(o), 290,
                    "Hình 7.8: Tấm chấn lưu với vòi đo D và D/2.",
                    "Figure 7.8: Orifice plate with D and D/2 taps.",
                    "Vòi đo thượng lưu đặt cách tấm một đường kính ống D, "
                    "vòi hạ lưu đặt cách tấm D/2.",
                    "Upstream pressure tap located one pipe diameter D from the plate "
                    "and downstream tap located D/2 from it")


# ------------------------------------------------------------------- 7.9
@_reg
def fig_f0709():
    tag = "f0709"
    o = [_defs_for(tag)]
    y, half = 150, 32
    xplate = 300
    o.append(_pipe(60, 620, y, half, tag))
    o.append(_plate(xplate, y, half))
    o.append(_flow(tag, 90, 260, y, dy=12))
    # contracted jet downstream of the plate
    r = half * 0.42
    for f in (1.0, 0.55, 0.0, -0.55, -1.0):
        d = f * r
        o.append(_path("M %s %s C %s %s %s %s %s %s"
                       % (xplate + 5, y + d,
                          xplate + 30, y + d * 0.55,
                          xplate + 38, y + d * 0.45,
                          xplate + 62, y + d * 0.45)))
        o.append(_path("M %s %s C %s %s %s %s %s %s"
                       % (xplate + 62, y + d * 0.45,
                          xplate + 140, y + d * 0.45,
                          xplate + 160, y + d * 0.85,
                          xplate + 230, y + d * 0.85)))
    # upstream and vena-contracta taps
    for x in (200, 362):
        o.append(_line(x, y - half - 10, x, 76, sw=1.2))
        o.append(_circle(x, y - half - 10, 3, fill="#ffffff", sw=1.0))
    o.append(T(200, 68, "P1 tap", 8))
    o.append(T(362, 68, "P2 tap", 8))
    o.append(_line(362, 76, 430, 100, sw=0.9, color=GREY))
    o.append(T(436, 103, "Tap at vena contracta", 8, anchor="start"))
    o.append(T(362, 208, "Vena contracta", 8))
    o.append(_line(362, 196, 362, y + half - 2, sw=0.9, color=GREY))
    o.append(T(340, 258, "Downstream tap placed at the vena contracta", 9))
    return _caption("".join(o), 280,
                    "Hình 7.9: Tấm chấn lưu với vòi đo tại chỗ thắt lưu.",
                    "Figure 7.9: Orifice plate with vena-contracta taps.",
                    "Dòng chảy bị co lại sau tấm chấn, tạo chỗ thắt lưu; "
                    "vòi đo hạ lưu được bố trí đúng tại vị trí này.",
                    "The jet contracts after the plate to form a vena contracta, and the "
                    "downstream tap is placed at that location")


# ------------------------------------------------------------------- 7.10
@_reg
def fig_f0710():
    tag = "f0710"
    o = [_defs_for(tag)]
    y, half = 145, 34
    o.append(_pipe(60, 620, y, half, tag))

    def rfun(x):
        if x <= 220:
            return half
        if x < 330:
            return half - 20 * _smooth((x - 220) / 110.0)
        return 14

    o.append(_profile(220, 400, y, rfun, sw=1.6))
    o.append(_rect(214, y - half - 12, 8, 12, fill="#cfd8e3", sw=1.1))
    o.append(_rect(214, y + half, 8, 12, fill="#cfd8e3", sw=1.1))
    o.append(_flow(tag, 100, 195, y, dy=12))
    o.append(_flow(tag, 430, 570, y, dy=12))
    o.append(_line(180, y - half - 10, 180, 70, sw=1.2))
    o.append(_line(360, y - 14, 360, 70, sw=1.2))
    for px, py in ((180, y - half - 10), (360, y - 14)):
        o.append(_circle(px, py, 3, fill="#ffffff", sw=1.0))
    o.append(T(180, 64, "P1", 9))
    o.append(T(360, 64, "P2", 9))
    o.append(T(368, 205, "Throat", 8, anchor="start"))
    o.append(_line(364, 202, 356, 162, sw=0.9, color=GREY))
    o.append(T(340, 250, "Flow nozzle: converging inlet and cylindrical throat", 9))
    return _caption("".join(o), 270,
                    "Hình 7.10: Vòi phun đo lưu lượng.",
                    "Figure 7.10: Flow nozzle.",
                    "Vòi phun có đoạn hội tụ nhẵn dẫn tới cổ hình trụ; "
                    "áp suất được lấy ở thượng lưu và tại cổ.",
                    "Flow nozzle with a smooth converging inlet leading to a cylindrical "
                    "throat, with pressure taps upstream and at the throat")


# ------------------------------------------------------------------- 7.11
@_reg
def fig_f0711():
    tag = "f0711"
    o = [_defs_for(tag)]
    y, half = 142, 34
    o.append(_pipe(60, 620, y, half, tag))

    def rfun(x):
        if x <= 200:
            return half
        if x <= 300:
            return half - 22 * _smooth((x - 200) / 100.0)
        if x <= 350:
            return 12
        if x <= 470:
            return 12 + 18 * _smooth((x - 350) / 120.0)
        return 30

    o.append(_profile(200, 470, y, rfun, sw=1.6))
    # circumferential slot at the throat, with its pressure chamber
    o.append(_rect(322, y + 12, 20, 20, fill="#eef3fb", sw=1.1))
    o.append(_line(332, y + 32, 332, 226, sw=1.2))
    o.append(_circle(332, 226, 3, fill="#ffffff", sw=1.0))
    o.append(_flow(tag, 95, 180, y, dy=12))
    o.append(_flow(tag, 490, 580, y, dy=12))
    o.append(_line(165, y - half - 10, 165, 70, sw=1.2))
    o.append(_circle(165, y - half - 10, 3, fill="#ffffff", sw=1.0))
    o.append(T(165, 64, "P1", 9))
    o.append(T(356, 232, "Slot tap", 8, anchor="start"))
    o.append(T(240, 252, "Converging cone", 8))
    o.append(T(420, 252, "Diffuser", 8))
    o.append(T(340, 272, "Dall tube: double cone with a throat slot", 9))
    return _caption("".join(o), 290,
                    "Hình 7.11: Ống Dall.",
                    "Figure 7.11: Dall tube.",
                    "Ống Dall gồm đoạn hội tụ kép, cổ có khe hở thông áp suất "
                    "và đoạn khuếch tán ngắn.",
                    "Dall tube with a double converging cone, a slotted throat for pressure "
                    "sensing and a short diffuser")


# ------------------------------------------------------------------- 7.12
@_reg
def fig_f0712():
    tag = "f0712"
    o = [_defs_for(tag)]
    y, half = 145, 34
    o.append(_pipe(60, 620, y, half, tag))

    def rfun(x):
        if x <= 190:
            return half
        if x <= 300:
            return half - 22 * _smooth((x - 190) / 110.0)
        if x <= 360:
            return 12
        if x <= 520:
            return 12 + 16 * _smooth((x - 360) / 160.0)
        return 28

    o.append(_profile(190, 520, y, rfun, sw=1.6))
    o.append(_flow(tag, 95, 175, y, dy=12))
    o.append(_flow(tag, 540, 600, y, dy=12))
    o.append(_line(210, y - half - 10, 210, 70, sw=1.2))
    o.append(_line(330, y - 12, 330, 70, sw=1.2))
    for px, py in ((210, y - half - 10), (330, y - 12)):
        o.append(_circle(px, py, 3, fill="#ffffff", sw=1.0))
    o.append(T(210, 64, "P1", 9))
    o.append(T(330, 64, "P2", 9))
    o.append(T(245, 206, "Converging cone", 8))
    o.append(T(330, 222, "Throat", 8))
    o.append(T(445, 206, "Diverging cone", 8))
    o.append(T(340, 252, "Venturi tube: low loss through a long diffuser", 9))
    return _caption("".join(o), 270,
                    "Hình 7.12: Ống Venturi.",
                    "Figure 7.12: Venturi tube.",
                    "Ống Venturi có đoạn hội tụ ngắn, cổ hẹp và đoạn khuếch tán dài "
                    "giúp phục hồi áp suất; lấy áp suất ở đầu vào và cổ.",
                    "Venturi tube with a short converging inlet, a narrow throat and a long "
                    "diffuser for pressure recovery, tapped at inlet and throat")


# ------------------------------------------------------------------- 7.13
@_reg
def fig_f0713():
    tag = "f0713"
    o = [_defs_for(tag)]
    y, half = 150, 40
    o.append(_pipe(60, 620, y, half, tag))
    for yy, ln in ((114, 28), (132, 44), (150, 54), (168, 44), (186, 28)):
        o.append(A(tag, 95, yy, 95 + ln, yy, sw=1.0, color=GREEN))
    o.append(T(150, 96, "Velocity profile", 8, color=GREEN))
    # L-shaped pitot tube facing upstream
    o.append(_path("M 350 158 L 396 158 Q 404 158 404 150 L 404 58", sw=1.2))
    o.append(_path("M 350 166 L 388 166 Q 396 166 396 158 L 396 58", sw=1.2))
    o.append(_line(350, 158, 350, 166, sw=1.6, color=RED))
    o.append(A(tag, 350, 162, 308, 162, sw=1.0, color=RED))
    o.append(T(300, 150, "Stagnation", 8, anchor="end", color=RED))
    o.append(_line(460, y - half - 10, 460, 70, sw=1.2))
    o.append(_circle(460, y - half - 10, 3, fill="#ffffff", sw=1.0))
    o.append(T(460, 64, "Static tap", 8))
    o.append(T(340, 258, "Pitot tube: opening faces the flow to sense total pressure", 9))
    return _caption("".join(o), 290,
                    "Hình 7.13: Ống Pitot.",
                    "Figure 7.13: Pitot tube.",
                    "Ống Pitot hình chữ L đưa vào đường ống, đầu mở hướng ngược dòng "
                    "để đo áp suất dừng, còn một vòi đo áp suất tĩnh.",
                    "L-shaped pitot tube inserted in a pipe with its opening facing the "
                    "flow to sense stagnation pressure, plus a separate static tap")


# ------------------------------------------------------------------- 7.14
@_reg
def fig_f0714():
    tag = "f0714"
    o = [_defs_for(tag)]
    o.append(_axes(100, 270, 590, 70, "Velocity (m/s)", "dP (Pa)"))

    def yp(v):
        return 270 - (0.6 * v * v / 1000.0) * 190

    pts = []
    for i in range(81):
        v = i * 0.5
        pts.append((100 + 470 * v / 40.0, yp(v)))
    o.append(_poly(pts, sw=2.0, color=BLUE))
    for v in (5, 10, 15, 20, 25, 30, 35, 40):
        x = 100 + 470 * v / 40.0
        o.append(_circle(x, yp(v), 2.6, fill="#ffffff", sw=1.0, color=BLUE))
    for v in (10, 20, 30, 40):
        x = 100 + 470 * v / 40.0
        o.append(_line(x, 266, x, 270, sw=0.9))
        o.append(T(x, 284, str(v), 8))
    for p in (250, 500, 750):
        y = 270 - p / 1000.0 * 190
        o.append(_line(96, y, 100, y, sw=0.9))
        o.append(T(92, y + 3, str(p), 8, anchor="end"))
    o.append(T(350, 120, "dP = 0.6 v^2", 9, color=BLUE, anchor="start"))
    return _caption("".join(o), 330,
                    "Hình 7.14: Áp suất chênh lệch theo vận tốc không khí đo bằng ống Pitot.",
                    "Figure 7.14: Differential pressure versus velocity of air measured by a pitot tube.",
                    "Đồ thị áp suất chênh lệch tỉ lệ với bình phương vận tốc không khí, "
                    "các điểm thử nghiệm nằm trên đường cong dP = 0.6 v^2.",
                    "Plot of differential pressure against air velocity: the measured points "
                    "follow the square-law relation dP = 0.6 v squared")


# ------------------------------------------------------------------- 7.15
@_reg
def fig_f0715():
    tag = "f0715"
    o = [_defs_for(tag)]
    y, half = 120, 30
    o.append(_pipe(60, 620, y, half, tag))
    o.append(_flow(tag, 95, 250, y, dy=11))
    # pitot tube and static tap
    o.append(_path("M 300 138 L 396 138 Q 404 138 404 130 L 404 50", sw=1.2))
    o.append(_path("M 300 146 L 388 146 Q 396 146 396 138 L 396 50", sw=1.2))
    o.append(_line(300, 138, 300, 146, sw=1.6, color=RED))
    o.append(_line(240, y - half - 10, 240, 48, sw=1.2))
    o.append(_circle(240, y - half - 10, 3, fill="#ffffff", sw=1.0))
    o.append(T(240, 42, "Static P", 8))
    # impulse lines routed to the differential-pressure cell
    o.append(_line(240, 48, 140, 48, sw=1.2))
    o.append(_line(140, 48, 140, 250, sw=1.2))
    o.append(_line(140, 250, 280, 250, sw=1.2))
    o.append(_line(400, 50, 540, 50, sw=1.2))
    o.append(_line(540, 50, 540, 250, sw=1.2))
    o.append(_line(540, 250, 440, 250, sw=1.2))
    o.append(T(470, 42, "Pitot (total P)", 8, anchor="start"))
    o.append(_line(466, 46, 406, 54, sw=0.9, color=GREY))
    o.append(_rect(280, 230, 160, 60, fill="#eef3fb", sw=1.2))
    o.append(T(360, 252, "D/P cell", 10, weight="600"))
    o.append(T(360, 272, "total minus static", 8))
    o.append(A(tag, 360, 290, 360, 314, sw=1.2))
    o.append(_circle(360, 330, 16, fill="#ffffff", sw=1.2))
    o.append(_line(360, 330, 371, 319, sw=1.2, color=RED))
    o.append(T(400, 334, "Velocity", 8, anchor="start"))
    return _caption("".join(o), 360,
                    "Hình 7.15: Hệ thống đo lường dùng ống Pitot.",
                    "Figure 7.15: A pitot tube measurement system.",
                    "Ống Pitot lấy áp suất dừng và vòi tĩnh lấy áp suất tĩnh, "
                    "cả hai dẫn tới bộ đo chênh áp để suy ra vận tốc dòng.",
                    "Pitot total-pressure line and static-pressure line feeding a "
                    "differential-pressure cell that indicates the flow velocity")


# ------------------------------------------------------------------- 7.16
@_reg
def fig_f0716():
    tag = "f0716"
    o = [_defs_for(tag)]
    cx, cy = 260, 240
    ro, ri = 170, 110
    o.append(_line(100, cy - ro, cx, cy - ro, sw=1.4))
    o.append(_line(100, cy - ri, cx, cy - ri, sw=1.4))
    o.append(_poly(_arc(cx, cy, ro, -90, 0, step=4), sw=1.4))
    o.append(_poly(_arc(cx, cy, ri, -90, 0, step=4), sw=1.4))
    o.append(_line(cx + ro, cy, cx + ro, 292, sw=1.4))
    o.append(_line(cx + ri, cy, cx + ri, 292, sw=1.4))
    # taps at the outer and inner radii of the bend
    ox, oy = cx + ro * math.cos(math.radians(-45)), cy + ro * math.sin(math.radians(-45))
    ix, iy = cx + ri * math.cos(math.radians(-45)), cy + ri * math.sin(math.radians(-45))
    o.append(_line(ox, oy, ox + 30, oy - 30, sw=1.2))
    o.append(_circle(ox, oy, 3, fill="#ffffff", sw=1.0))
    o.append(_line(ix, iy, ix - 28, iy + 28, sw=1.2))
    o.append(_circle(ix, iy, 3, fill="#ffffff", sw=1.0))
    o.append(T(420, 84, "Outer tap (high P)", 8, anchor="start"))
    o.append(_line(416, 82, ox + 30, oy - 30, sw=0.9, color=GREY))
    o.append(T(180, 208, "Inner tap (low P)", 8, anchor="start"))
    o.append(_line(268, 204, ix - 28, iy + 28, sw=0.9, color=GREY))
    o.append(A(tag, 120, 100, 210, 100, sw=1.1))
    o.append(T(165, 88, "Flow", 8))
    o.append(A(tag, 400, 252, 400, 288, sw=1.1))
    o.append(T(440, 280, "Flow", 8, anchor="start"))
    o.append(T(340, 312, "Elbow meter uses the pressure difference across the bend", 8.5))
    return _caption("".join(o), 320,
                    "Hình 7.16: Lưu lượng kế dạng khuỷu ống.",
                    "Figure 7.16: Elbow meter.",
                    "Khuỷu ống có hai vòi đo ở bán kính ngoài và trong; "
                    "chênh áp do lực ly tâm tỉ lệ với lưu lượng.",
                    "Pipe elbow with taps at the outer and inner radii, where the "
                    "centrifugal pressure difference indicates the flow rate")


# ------------------------------------------------------------------- 7.17
@_reg
def fig_f0717():
    tag = "f0717"
    o = [_defs_for(tag)]
    # tapered tube, narrow at the bottom and wide at the top
    o.append(_line(290, 280, 272, 60, sw=1.6))
    o.append(_line(350, 280, 368, 60, sw=1.6))
    o.append(_line(272, 60, 368, 60, sw=1.2))
    o.append(_line(290, 280, 350, 280, sw=1.2))
    # float inside the tube
    o.append(_ellipse(320, 150, 30, 11, fill="#cfd8e3", sw=1.3))
    o.append(_line(320, 139, 320, 126, sw=1.0))
    # graduated scale
    o.append(_line(420, 60, 420, 280, sw=1.2))
    for i, lab in enumerate(("25", "20", "15", "10", "5", "0")):
        yy = 60 + 44 * i
        o.append(_line(414, yy, 420, yy, sw=1.0))
        o.append(T(430, yy + 3, lab, 8, anchor="start"))
    o.append(A(tag, 320, 330, 320, 288, sw=1.2))
    o.append(T(355, 320, "Flow", 9, anchor="start"))
    o.append(T(190, 82, "Tapered tube", 8, anchor="start"))
    o.append(_line(266, 79, 276, 92, sw=0.9, color=GREY))
    o.append(T(190, 150, "Float", 8, anchor="start"))
    o.append(_line(228, 147, 288, 150, sw=0.9, color=GREY))
    o.append(T(470, 68, "Scale", 8, anchor="start"))
    o.append(_line(466, 65, 424, 76, sw=0.9, color=GREY))
    o.append(T(320, 48, "Outlet", 8))
    return _caption("".join(o), 350,
                    "Hình 7.17: Lưu lượng kế rotameter.",
                    "Figure 7.17: A rotameter.",
                    "Ống tháp dần lên trên có phao nổi tự do; chiều cao cân bằng "
                    "của phao được đọc trên thang chia để biết lưu lượng.",
                    "Upward-tapering tube with a free float whose equilibrium height "
                    "is read against a scale to indicate flow rate")


# ------------------------------------------------------------------- 7.18
@_reg
def fig_f0718():
    tag = "f0718"
    o = [_defs_for(tag)]
    # upstream and downstream water volumes
    o.append(_rect(60, 110, 280, 120, fill="#dceaf5", sw=0))
    o.append(_rect(360, 190, 260, 40, fill="#dceaf5", sw=0))
    o.append(_line(60, 230, 620, 230, sw=1.8))
    o.append(_line(60, 110, 340, 110, sw=1.2, color=BLUE))
    o.append(_line(360, 190, 620, 190, sw=1.2, color=BLUE))
    # weir plate and the falling nappe
    o.append(_rect(336, 88, 8, 142, fill="#e9e3d6", sw=1.2))
    o.append(_line(332, 140, 348, 140, sw=1.2))
    o.append(_path("M 344 140 Q 370 142 392 190", sw=1.4, color=BLUE))
    o.append(A(tag, 120, 165, 230, 165, sw=1.0, color=BLUE))
    o.append(A(tag, 440, 212, 540, 212, sw=1.0, color=BLUE))
    # head above the crest
    o.append(_line(250, 110, 250, 140, sw=1.0, color=GREY))
    o.append(_line(244, 110, 256, 110, sw=0.9, color=GREY))
    o.append(_line(244, 140, 256, 140, sw=0.9, color=GREY))
    o.append(T(238, 128, "h", 9, anchor="end"))
    o.append(T(180, 98, "Upstream", 8))
    o.append(T(500, 178, "Downstream", 8))
    o.append(T(410, 70, "Weir plate", 8, anchor="start"))
    o.append(_line(406, 67, 342, 92, sw=0.9, color=GREY))
    o.append(T(340, 252, "Channel bed", 8))
    return _caption("".join(o), 270,
                    "Hình 7.18: Sơ đồ đập tràn.",
                    "Figure 7.18: Schematic of a weir.",
                    "Mặt cắt dọc kênh có đập chắn, mực nước thượng lưu cao hơn đỉnh đập "
                    "một độ cao h và dòng chảy tràn xuống hạ lưu.",
                    "Side view of a channel with a weir plate, an upstream head h above "
                    "the crest and water spilling into the downstream reach")


# ------------------------------------------------------------------- 7.19
@_reg
def fig_f0719():
    tag = "f0719"
    o = [_defs_for(tag)]
    # plate with a rectangular notch
    o.append(_rect(110, 70, 460, 180, fill="#e9e3d6", sw=1.4))
    o.append(_rect(230, 180, 220, 70, fill="#ffffff", sw=1.2))
    # approaching water above the crest
    o.append(_rect(232, 120, 216, 60, fill="#dceaf5", sw=0))
    o.append(_line(110, 120, 230, 120, sw=1.2, color=BLUE))
    o.append(_line(450, 120, 570, 120, sw=1.2, color=BLUE))
    o.append(_line(232, 120, 448, 120, sw=1.2, color=BLUE))
    o.append(_line(230, 180, 450, 180, sw=1.4))
    # head h above the crest
    o.append(_line(200, 120, 200, 180, sw=1.0, color=GREY))
    o.append(_line(194, 120, 206, 120, sw=0.9, color=GREY))
    o.append(_line(194, 180, 206, 180, sw=0.9, color=GREY))
    o.append(T(190, 153, "h", 9, anchor="end"))
    # notch width b
    o.append(_line(230, 268, 450, 268, sw=1.0, color=GREY))
    for x in (230, 450):
        o.append(_line(x, 262, x, 274, sw=0.9, color=GREY))
    o.append(T(340, 284, "b", 9))
    o.append(T(150, 166, "Crest", 8, anchor="start"))
    o.append(_line(192, 163, 228, 180, sw=0.9, color=GREY))
    o.append(T(500, 166, "Notch", 8, anchor="start"))
    o.append(T(340, 306, "Rectangular weir: discharge depends on width b and head h", 9))
    return _caption("".join(o), 320,
                    "Hình 7.19: Đập tràn chữ nhật.",
                    "Figure 7.19: Rectangular weir.",
                    "Đập tràn có cắt chữ nhật rộng b, mực nước phía trước cao hơn đỉnh "
                    "một độ cao h; lưu lượng chảy phụ thuộc vào b và h.",
                    "Front view of a rectangular notch of width b with a head h above "
                    "the crest; the discharge depends on both dimensions")
