# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 9 (Signal Conditioning Circuits), figures 9.9-9.15.

Shared helpers come from ``fiifig09_common``; this module only draws figures.
All circuits are simplified, legible redraws of the printed page figures.
"""
from fiifig09_common import (make_registry, T, _defs_for, A, _res, _cap_across,
                             _cap_series, _caption, _rect, _line, _circle,
                             _poly, INK, BLUE, GREEN, GREY)

FIGS, _reg = make_registry("b")


# ------------------------------------------------------------------ helpers
def _dot(x, y, r=3.0, fill=INK):
    return _circle(x, y, r, fill=fill, sw=0)


def _gnd(x, y):
    return (_line(x, y, x, y + 6, sw=1.2)
            + _line(x - 15, y + 6, x + 15, y + 6, sw=1.3)
            + _line(x - 10, y + 12, x + 10, y + 12, sw=1.2)
            + _line(x - 5, y + 18, x + 5, y + 18, sw=1.2))


def _vsrc(x, y, label="VIN", r=18):
    return (_circle(x, y, r, fill="#ffffff", sw=1.3)
            + T(x, y - 6, "+", 10)
            + T(x, y + 11, "−", 10)
            + _line(x, y + r, x, y + r + 13, sw=1.2)
            + _gnd(x, y + r + 13)
            + T(x - r - 8, y + 3, label, 9, anchor="end"))


def _op_up(cx, cy, plus_left=False):
    pts = [(cx - 30, cy + 26), (cx + 30, cy + 26), (cx, cy - 28)]
    lm, lp = ("+", "−") if plus_left else ("−", "+")
    return (_poly(pts, fill="#eef3fb", sw=1.3, close=True)
            + T(cx - 14, cy + 16, lm, 10)
            + T(cx + 14, cy + 16, lp, 10))


def _op_down(cx, cy, plus_left=True):
    pts = [(cx - 30, cy - 26), (cx + 30, cy - 26), (cx, cy + 28)]
    lm, lp = ("+", "−") if plus_left else ("−", "+")
    return (_poly(pts, fill="#eef3fb", sw=1.3, close=True)
            + T(cx - 14, cy - 15, lm, 10)
            + T(cx + 14, cy - 15, lp, 10))


def _op_right(cx, cy, label=""):
    pts = [(cx - 30, cy - 26), (cx - 30, cy + 26), (cx + 30, cy)]
    return (_poly(pts, fill="#eef3fb", sw=1.3, close=True)
            + T(cx - 16, cy - 10, "−", 10)
            + T(cx - 16, cy + 15, "+", 10)
            + (T(cx, cy + 40, label, 9) if label else ""))


def _rh(x1, x2, y, label="", length=30, dy=-9):
    cx = (x1 + x2) / 2.0
    half = length / 2.0
    return (_line(x1, y, cx - half, y, sw=1.25)
            + _res(cx, y, 0, length=length)
            + _line(cx + half, y, x2, y, sw=1.25)
            + (T(cx, y + dy, label, 9) if label else ""))


def _rv(x, y1, y2, label="", length=30, dx=15):
    cy = (y1 + y2) / 2.0
    half = length / 2.0
    return (_line(x, y1, x, cy - half, sw=1.25)
            + _res(x, cy, 90, length=length)
            + _line(x, cy + half, x, y2, sw=1.25)
            + (T(x + dx, cy + 3, label, 9, anchor="start") if label else ""))


def _node_no(x, y, n):
    return _circle(x, y, 9, fill="#ffffff", sw=1.0) + T(x, y + 3, str(n), 8)


def _switch(x1, x2, y, label="S"):
    return (_circle(x1, y, 3.5, fill="#ffffff", sw=1.1)
            + _circle(x2, y, 3.5, fill="#ffffff", sw=1.1)
            + _line(x1 + 3, y, x1 + 20, y, sw=1.3)
            + _line(x2 - 20, y, x2 - 3, y, sw=1.3)
            + _line(x1 + 20, y, x2 - 7, y - 15, sw=1.5)
            + T((x1 + x2) / 2.0, y - 24, label, 10))


def _filter(tag, kind):
    """Shared two-amplifier filter topology: 'lp', 'hp' or 'bp'."""
    o = []
    y = 160
    # source and input lead
    o.append(_vsrc(100, y, "VIN"))
    o.append(_line(118, y, 150, y, sw=1.25))
    # source-side element and shunt at node A
    if kind == "hp":
        o.append(_cap_series(150, y, 240, tag, "C1"))
        o.append(_rv(240, y, 225, "R1"))
        o.append(_gnd(240, 225))
    else:
        o.append(_rh(150, 240, y, "R1"))
        if kind == "bp":
            o.append(_cap_across(240, y, 225, tag, "C1"))
            o.append(_gnd(240, 225))
    # node A to node B
    if kind == "lp":
        o.append(_cap_series(240, y, 330, tag, "C1"))
    else:
        o.append(_rh(240, 330, y, "R2"))
    # node B to node C
    if kind == "lp":
        o.append(_rh(330, 420, y, "R2"))
    else:
        o.append(_cap_series(330, y, 420, tag, "C2"))
    # node C to D and D to E: R3 then R4
    o.append(_rh(420, 510, y, "R3"))
    if kind == "lp":
        o.append(_line(420, y, 420, 195, sw=1.25))
        o.append(_cap_series(420, 195, 510, tag, "C2"))
        o.append(_line(510, 195, 510, y, sw=1.25))
    o.append(_rh(510, 590, y, "R4"))
    o.append(_rh(590, 650, y, "R5"))
    o.append(_line(650, y, 660, y, sw=1.25))
    o.append(_gnd(660, y))
    # upper amplifier: output to node B, minus to node C, plus to node E
    o.append(_op_up(470, 70))
    o.append(_line(470, 42, 470, 26, sw=1.25))
    o.append(_line(330, 26, 470, 26, sw=1.25))
    o.append(_line(330, 26, 330, y, sw=1.25))
    o.append(_line(456, 96, 456, 126, sw=1.25))
    o.append(_line(420, 126, 456, 126, sw=1.25))
    o.append(_line(420, 126, 420, y, sw=1.25))
    o.append(_line(484, 96, 484, 142, sw=1.25))
    o.append(_line(484, 142, 590, 142, sw=1.25))
    o.append(_line(590, 142, 590, y, sw=1.25))
    # lower amplifier: plus to node A, minus to node C, output to node D
    o.append(_op_down(360, 250))
    o.append(_line(346, 224, 346, 190, sw=1.25))
    o.append(_line(270, 190, 346, 190, sw=1.25))
    o.append(_line(270, 190, 270, y, sw=1.25))
    o.append(_line(374, 224, 374, 212, sw=1.25))
    o.append(_line(374, 212, 435, 212, sw=1.25))
    o.append(_line(435, 212, 435, y, sw=1.25))
    o.append(_line(360, 278, 360, 300, sw=1.25))
    o.append(_line(360, 300, 510, 300, sw=1.25))
    o.append(_line(510, 300, 510, y, sw=1.25))
    o.append(T(596, 304, "Vo", 9, anchor="start", color=BLUE))
    o.append(A(tag, 128, y - 20, 148, y - 20, color=BLUE))
    return o


# ------------------------------------------------------------------- 9.9
@_reg
def fig_f0909():
    tag = "f0909"
    o = [_defs_for(tag)]
    y = 170
    # main signal chain, nodes 1 to 5
    o.append(A(tag, 72, y, 104, y, color=BLUE))
    o.append(T(64, 152, "V", 9, anchor="end"))
    o.append(T(88, 194, "IIN", 9, color=BLUE))
    o.append(A(tag, 88, 206, 88, 178, color=BLUE, sw=1.0))
    o.append(_rh(110, 210, y, "R1"))
    o.append(_rh(210, 330, y, "R2"))
    o.append(_rh(330, 450, y, "R3"))
    o.append(_cap_series(450, y, 560, tag, "C"))
    o.append(_rh(560, 640, y, "R4"))
    o.append(_line(640, y, 650, y, sw=1.25))
    o.append(_gnd(650, y))
    o.append(T(210, 152, "V1", 9))
    o.append(T(450, 152, "V2", 9))
    for nx, nn in ((114, 1), (210, 2), (344, 3), (464, 4), (574, 5)):
        o.append(_node_no(nx, 198, nn))
    # top op-amp, apex up: output to node 4, + to node 1, - to node 3
    o.append(_op_up(390, 72, plus_left=True))
    o.append(_line(390, 44, 390, 28, sw=1.25))
    o.append(_line(390, 28, 450, 28, sw=1.25))
    o.append(_line(450, 28, 450, y, sw=1.25))
    o.append(_line(376, 98, 376, 136, sw=1.25))
    o.append(_line(110, 136, 376, 136, sw=1.25))
    o.append(_line(110, 136, 110, y, sw=1.25))
    o.append(_line(404, 98, 404, 150, sw=1.25))
    o.append(_line(330, 150, 404, 150, sw=1.25))
    o.append(_line(330, 150, 330, y, sw=1.25))
    # lower op-amp, apex down: output to node 2, - to node 3, + to node 5
    o.append(_op_down(400, 268, plus_left=False))
    o.append(_line(400, 296, 400, 310, sw=1.25))
    o.append(_line(210, 310, 400, 310, sw=1.25))
    o.append(_line(210, 310, 210, y, sw=1.25))
    o.append(_line(386, 240, 386, 216, sw=1.25))
    o.append(_line(330, 216, 386, 216, sw=1.25))
    o.append(_line(330, 216, 330, y, sw=1.25))
    o.append(_line(414, 240, 414, 200, sw=1.25))
    o.append(_line(414, 200, 560, 200, sw=1.25))
    o.append(_line(560, 200, 560, y, sw=1.25))
    return _caption("".join(o), 340,
                    "Hình 9.9 · Mạch mô phỏng điện cảm.",
                    "Figure 9.9 · An inductance simulation circuit.",
                    "Mạch gồm R1, R2, R3, R4 và tụ C với hai op-amp mắc ngược chiều; "
                    "đầu vào V có dòng IIN, các nút được đánh số 1 đến 5.",
                    "Two oppositely oriented op-amps with R1, R2, R3, R4 and capacitor C; "
                    "the input V carries current IIN and nodes are numbered 1 to 5")


# ------------------------------------------------------------------- 9.10
@_reg
def fig_f0910():
    tag = "f0910"
    o = [_defs_for(tag)]
    o.extend(_filter(tag, "lp"))
    o.append(T(392, 104, "R1 = R2 = R4 = R5 = R", 9))
    return _caption("".join(o), 330,
                    "Hình 9.10 · Bộ lọc thông thấp.",
                    "Figure 9.10 · Low-pass filter.",
                    "Bộ lọc thông thấp hai op-amp với R1, C1 ở đầu vào, C2 song song R3, "
                    "R2, R4, R5 và đầu ra Vo.",
                    "Two-amplifier low-pass filter with R1 and C1 at the input, C2 "
                    "shunting R3, plus R2, R4, R5 and output Vo")


# ------------------------------------------------------------------- 9.11
@_reg
def fig_f0911():
    tag = "f0911"
    o = [_defs_for(tag)]
    o.extend(_filter(tag, "hp"))
    o.append(T(392, 104, "R2 = R3 = R4 = R5 = R", 9))
    return _caption("".join(o), 330,
                    "Hình 9.11 · Bộ lọc thông cao.",
                    "Figure 9.11 · High-pass filter.",
                    "Bộ lọc thông cao hai op-amp với C1 nối tiếp, R1 nối đất, C2 nối tiếp "
                    "trước R3 và các điện trở R2, R4, R5.",
                    "Two-amplifier high-pass filter with series C1, shunt R1, series C2 "
                    "before R3, and resistors R2, R4, R5")


# ------------------------------------------------------------------- 9.12
@_reg
def fig_f0912():
    tag = "f0912"
    o = [_defs_for(tag)]
    o.extend(_filter(tag, "bp"))
    o.append(T(392, 104, "R2 = R3 = R4 = R5 = R", 9))
    return _caption("".join(o), 330,
                    "Hình 9.12 · Bộ lọc thông dải.",
                    "Figure 9.12 · Band-pass filter.",
                    "Bộ lọc thông dải hai op-amp với R1, C1 nối đất ở đầu vào, C2 nối tiếp "
                    "trước R3 và các điện trở R2, R4, R5.",
                    "Two-amplifier band-pass filter with R1 and shunt C1 at the input, "
                    "series C2 before R3, and resistors R2, R4, R5")


# ------------------------------------------------------------------- 9.13
@_reg
def fig_f0913():
    tag = "f0913"
    o = [_defs_for(tag)]
    yr = 270
    # feedforward input rail
    o.append(_vsrc(100, yr, "VIN"))
    o.append(_line(118, yr, 560, yr, sw=1.25))
    # first amplifier: inverting input through R4, grounded plus input
    o.append(_line(170, yr, 170, 121, sw=1.25))
    o.append(_rh(170, 230, 121, "R4"))
    o.append(_op_right(260, 130, "A1"))
    o.append(_line(230, 145, 230, 185, sw=1.25))
    o.append(_gnd(230, 185))
    # feedback R1 in parallel with C1, and R3 from the third amplifier
    o.append(_line(200, 121, 200, 40, sw=1.25))
    o.append(_rh(200, 290, 40, "R1", length=34))
    o.append(_cap_series(200, 75, 290, tag, "C1"))
    o.append(_line(290, 40, 290, 130, sw=1.25))
    o.append(_line(290, 75, 290, 130, sw=1.25))
    o.append(_line(200, 40, 650, 40, sw=1.25))
    o.append(_rh(470, 650, 40, "R3"))
    # R7 to second amplifier and R6 to the input rail
    o.append(_rh(290, 350, 130, "R7"))
    o.append(_rv(350, 130, yr, "R6"))
    o.append(_line(350, 130, 390, 130, sw=1.25))
    o.append(_line(390, 130, 390, 121, sw=1.25))
    o.append(_line(390, 121, 420, 121, sw=1.25))
    o.append(_op_right(450, 130, "A2"))
    o.append(_line(420, 145, 420, 185, sw=1.25))
    o.append(_gnd(420, 185))
    o.append(_line(390, 121, 390, 90, sw=1.25))
    o.append(_rh(390, 480, 90, "R8"))
    o.append(_line(480, 90, 480, 130, sw=1.25))
    # output node Vo and feedforward R2, R5 into the third amplifier
    o.append(_line(480, 130, 480, 205, sw=1.25))
    o.append(_line(480, 205, 600, 205, sw=1.25))
    o.append(T(606, 209, "Vo", 9, anchor="start", color=BLUE))
    o.append(_rh(480, 550, 130, "R2"))
    o.append(_line(550, 130, 550, 121, sw=1.25))
    o.append(_line(550, 121, 590, 121, sw=1.25))
    o.append(_rv(550, 130, yr, "R5"))
    o.append(_op_right(620, 130, "A3"))
    o.append(_line(590, 145, 590, 185, sw=1.25))
    o.append(_gnd(590, 185))
    o.append(_line(550, 121, 550, 95, sw=1.25))
    o.append(_cap_series(550, 95, 650, tag, "C2"))
    o.append(_line(550, 95, 650, 95, sw=1.25))
    o.append(_line(650, 95, 650, 130, sw=1.25))
    o.append(A(tag, 120, yr, 160, yr, color=BLUE))
    return _caption("".join(o), 350,
                    "Hình 9.13 · Cấu trúc chuyển tiếp ba bộ khuếch đại.",
                    "Figure 9.13 · Three-amplifier feedforward structure.",
                    "Bộ lọc trạng thái biến với ba op-amp A1, A2, A3; R1 song song C1, "
                    "R3 hồi tiếp từ A3, R4, R7, R8, R2, R5, C2 và tín hiệu VIN đưa tới trước.",
                    "State-variable filter with three op-amps A1, A2, A3; R1 parallel "
                    "with C1, R3 feedback from A3, plus R4, R7, R8, R2, R5, C2 and the "
                    "feedforward input VIN")


# ------------------------------------------------------------------- 9.14
@_reg
def fig_f0914():
    tag = "f0914"
    o = [_defs_for(tag)]
    yt, yb = 90, 170
    o.append(_circle(120, yt, 4, fill="#ffffff", sw=1.2))
    o.append(_circle(560, yt, 4, fill="#ffffff", sw=1.2))
    o.append(_circle(120, yb, 4, fill="#ffffff", sw=1.2))
    o.append(_circle(560, yb, 4, fill="#ffffff", sw=1.2))
    o.append(_switch(240, 400, yt))
    o.append(_line(400, yt, 560, yt, sw=1.3))
    o.append(_line(120, yb, 560, yb, sw=1.3))
    o.append(_line(420, yt, 420, yb - 40, sw=1.3))
    o.append(_cap_across(420, yb - 40, yb, tag, "C"))
    o.append(_dot(420, yb))
    o.append(_gnd(420, yb))
    o.append(T(170, 130, "VIN", 10))
    o.append(T(510, 130, "Vo", 10, color=BLUE))
    o.append(A(tag, 150, yt - 22, 230, yt - 22, color=BLUE))
    o.append(T(340, 212, "Khi S đóng, C theo VIN; khi S mở, C giữ điện áp.", 9))
    return _caption("".join(o), 240,
                    "Hình 9.14 · Mạch lấy mẫu và giữ đơn giản.",
                    "Figure 9.14 · A simple sample-and-hold circuit.",
                    "Mạch gồm công tắc S nối VIN tới nút đầu ra, tụ C từ nút này tới đất; "
                    "Vo là điện áp trên tụ.",
                    "Switch S connects VIN to the output node, capacitor C runs from that "
                    "node to ground, and Vo is the capacitor voltage")


# ------------------------------------------------------------------- 9.15
@_reg
def fig_f0915():
    tag = "f0915"
    o = [_defs_for(tag)]
    y = 120
    # input buffer A1, voltage follower
    o.append(T(70, y + 4, "VIN", 10, anchor="end"))
    o.append(_line(70, y, 170, y, sw=1.3))
    o.append(_op_right(200, y, "A1"))
    o.append(_line(170, 111, 170, 75, sw=1.25))
    o.append(_line(170, 75, 230, 75, sw=1.25))
    o.append(_line(230, 75, 230, y, sw=1.25))
    # MOS switch with gate control
    o.append(_line(230, y, 300, y, sw=1.3))
    o.append(_line(300, y, 324, y, sw=1.3))
    o.append(_line(324, y - 9, 324, y + 9, sw=1.6))
    o.append(_line(336, y - 9, 336, y + 9, sw=1.6))
    o.append(_line(336, y, 400, y, sw=1.3))
    o.append(_line(330, 220, 330, y + 46, sw=1.25, color=GREEN))
    o.append(A(tag, 330, y + 46, 330, y + 14, color=GREEN, sw=1.2))
    o.append(T(300, y - 24, "S", 10))
    o.append(_line(120, 220, 330, 220, sw=1.25, color=GREEN))
    o.append(T(116, 224, "Gate control voltage", 9, anchor="end", color=GREEN))
    # hold capacitor and output buffer A2, also a follower
    o.append(_line(400, y, 470, y, sw=1.3))
    o.append(_cap_across(400, y, 220, tag, "C"))
    o.append(_gnd(400, 220))
    o.append(_dot(400, y))
    o.append(_op_right(500, y, "A2"))
    o.append(_line(470, 111, 470, 75, sw=1.25))
    o.append(_line(470, 75, 530, 75, sw=1.25))
    o.append(_line(530, 75, 530, y, sw=1.25))
    o.append(_line(530, y, 600, y, sw=1.3))
    o.append(T(606, y + 3, "Vo", 10, anchor="start", color=BLUE))
    o.append(A(tag, 90, y - 24, 160, y - 24, color=BLUE))
    o.append(T(360, 258, "A1 buffers the input; A2 buffers the held capacitor voltage.", 9))
    return _caption("".join(o), 280,
                    "Hình 9.15 · Hệ thống lấy mẫu và giữ thực tế.",
                    "Figure 9.15 · A practical sample-and-hold system.",
                    "Bộ đệm đầu vào A1 nạp tụ C qua công tắc điều khiển bằng điện áp cổng; "
                    "bộ đệm A2 có trở kháng đầu vào lớn giữ điện áp trên C và đưa ra Vo.",
                    "Input buffer A1 charges capacitor C through a switch driven by the "
                    "gate control voltage; high-impedance buffer A2 holds the voltage "
                    "on C and delivers Vo")
