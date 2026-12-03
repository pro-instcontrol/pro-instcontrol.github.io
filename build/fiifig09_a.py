# -*- coding: utf-8 -*-
"""Vector figures 9.1-9.8 for FII Unit 9 (Signal Conditioning Circuits).

Figures 9.1-9.3 are the single-amplifier feedback topologies; figures 9.4-9.6
are Sallen-and-Key filters; figures 9.7-9.8 are multiple-feedback band-pass
circuits without and with positive feedback. All circuits are simplified to
clear vector topology, with the printed node names and component designators.
"""
from fiifig09_common import (
    make_registry, esc, T, _defs_for, A, _res, _cap_across, _cap_series,
    _opamp, _caption, _rect, _line, _circle, _poly, svg,
    BLUE, GREEN, GREY, INK, RED,
)

FIGS, _reg = make_registry("a")


# ------------------------------------------------------------------ helpers
def _node(x, y, r=3.2, fill=RED):
    return _circle(x, y, r, fill=fill, sw=0)


def _wire(x1, y1, x2, y2, color=INK, sw=1.3):
    return _line(x1, y1, x2, y2, sw=sw, color=color)


def _gnd(x, y):
    """Ground symbol whose connecting wire ends at (x, y)."""
    return (_line(x, y - 12, x, y, sw=1.3)
            + _line(x - 11, y, x + 11, y, sw=1.3)
            + _line(x - 7, y + 4, x + 7, y + 4, sw=1.0)
            + _line(x - 3, y + 8, x + 3, y + 8, sw=0.9))


def _src(x, y, label="Vi"):
    """Circular input source with polarity marks and a left-side label."""
    return (_circle(x, y, 22, fill="#ffffff", sw=1.3)
            + T(x - 30, y - 8, "+", 11, anchor="end")
            + T(x - 30, y + 12, "−", 11, anchor="end")
            + T(x - 44, y + 3, label, 9, anchor="end"))


def _r_h(x1, x2, y, label, lab_dy=-13):
    """Horizontal resistor between x1 and x2, with wire tails where needed."""
    o = []
    span = x2 - x1
    if span > 52:
        half = 26.0
        mid = (x1 + x2) / 2.0
        o.append(_wire(x1, y, mid - half, y))
        o.append(_res(mid, y, 0, length=52))
        o.append(_wire(mid + half, y, x2, y))
    else:
        o.append(_res((x1 + x2) / 2.0, y, 0, length=span))
    o.append(T((x1 + x2) / 2.0, y + lab_dy, label, 9))
    return "".join(o)


def _r_v(x, y1, y2, label, lab_dx=16):
    """Vertical resistor between y1 and y2, label to the right."""
    mid = (y1 + y2) / 2.0
    return (_res(x, mid, 90, length=y2 - y1)
            + T(x + lab_dx, mid + 3, label, 9, anchor="start"))


def _c_h(x1, x2, y, label, tag):
    return _cap_series(x1, y, x2, tag, label)


def _c_v(x, y1, y2, label, tag):
    return _cap_across(x, y1, y2, tag, label)


def _pins(cx, cy, scale=1.0):
    """Return (left edge, upper input y, lower input y, output x, output y)."""
    w, h = 70 * scale, 58 * scale
    return (cx - w / 2, cy - h * 0.18, cy + h * 0.22,
            cx + w / 2, cy)


def _oa(cx, cy, plus_top=True, scale=1.0):
    """Op-amp triangle with the sign arrangement taken from the printed page."""
    w, h = 70 * scale, 58 * scale
    o = [_poly([(cx - w / 2, cy - h / 2), (cx - w / 2, cy + h / 2),
                (cx + w / 2, cy)], fill="#eef3fb", sw=1.2)]
    sx = cx - w * 0.17
    if plus_top:
        o.append(T(sx, cy - h * 0.18, "+", 12))
        o.append(T(sx, cy + h * 0.22, "−", 11))
    else:
        o.append(T(sx, cy - h * 0.18, "−", 12))
        o.append(T(sx, cy + h * 0.22, "+", 11))
    return "".join(o)


def _rc_block(x, y, w=120, h=76, sub="V2 / V3"):
    return (_rect(x, y, w, h, fill="#eef3fb", sw=1.3)
            + T(x + w / 2, y + h / 2 - 4, "RC network", 9, weight="600")
            + T(x + w / 2, y + h / 2 + 12, sub, 8, color=GREY))


# ------------------------------------------------------------------- 9.1
@_reg
def fig_f0901():
    tag = "f0901"
    o = [_defs_for(tag)]
    cx, cy = 440, 170
    left, top, bot, ox, oy = _pins(cx, cy)
    yy = 150
    # source and input rail
    o.append(_src(90, 180, "Vi"))
    o.append(_wire(90, 158, 90, yy))
    o.append(A(tag, 90, yy, 150, yy, color=BLUE))
    o.append(T(120, yy - 14, "V1", 9))
    o.append(_wire(90, 202, 90, 246))
    o.append(_gnd(90, 246))
    # passive RC network
    o.append(_rc_block(150, 112))
    o.append(_wire(210, 188, 210, 246))
    o.append(_gnd(210, 246))
    # V2: RC network to output (positive feedback path)
    o.append(_wire(210, 112, 210, 80))
    o.append(A(tag, 210, 80, 540, 80, color=GREEN))
    o.append(_wire(540, 80, 540, oy))
    o.append(T(226, 70, "V2", 9, anchor="start", color=GREEN))
    # V3 feeds the non-inverting input
    o.append(_wire(270, yy, 360, yy))
    o.append(A(tag, 360, yy, left, top, color=BLUE))
    o.append(T(312, yy - 14, "V3", 9))
    o.append(_oa(cx, cy, plus_top=True))
    # gain-setting divider at the inverting input (negative feedback)
    o.append(_wire(left, bot, 405, 210))
    o.append(_node(405, 210))
    o.append(_r_v(405, 210, 256, "R1"))
    o.append(_gnd(405, 266))
    o.append(_r_h(405, 540, 210, "R2"))
    o.append(_wire(540, 210, 540, oy))
    # output
    o.append(_node(540, oy))
    o.append(_wire(540, oy, 592, oy))
    o.append(T(598, oy + 3, "Vo", 9, anchor="start"))
    o.append(T(340, 285, "RC network in the positive feedback path; R1-R2 give negative feedback", 9))
    return _caption("".join(o), 304,
                    "Hình 9.1 · Cấu trúc phản hồi dương.",
                    "Figure 9.1 · Positive feedback topology.",
                    "Mạng RC nằm trên đường phản hồi dương: V1 vào mạng, V2 được đưa ra đầu ra Vo "
                    "và V3 vào cộng trên op-amp; bộ chia R1, R2 nối đầu trừ với Vo để giữ ổn định.",
                    "The RC network lies in the positive feedback path: V1 enters the network, "
                    "V2 returns from the output Vo and V3 drives the non-inverting input; the "
                    "R1-R2 divider applies negative feedback to the inverting input")


# ------------------------------------------------------------------- 9.2
@_reg
def fig_f0902():
    tag = "f0902"
    o = [_defs_for(tag)]
    cx, cy = 440, 170
    left, top, bot, ox, oy = _pins(cx, cy)
    yy = 150
    o.append(_src(90, 180, "Vi"))
    o.append(_wire(90, 158, 90, yy))
    o.append(A(tag, 90, yy, 150, yy, color=BLUE))
    o.append(T(120, yy - 14, "V1", 9))
    o.append(_wire(90, 202, 90, 246))
    o.append(_gnd(90, 246))
    o.append(_rc_block(150, 112, sub="R1, R2, C1, C2"))
    o.append(_wire(210, 188, 210, 246))
    o.append(_gnd(210, 246))
    # V2 from output to the RC network: negative feedback path
    o.append(_wire(210, 112, 210, 80))
    o.append(A(tag, 540, 80, 210, 80, color=BLUE))
    o.append(_wire(540, 80, 540, oy))
    o.append(T(226, 70, "V2", 9, anchor="start", color=BLUE))
    # V3 to the inverting input
    o.append(_wire(270, yy, 360, yy))
    o.append(A(tag, 360, yy, left, top, color=BLUE))
    o.append(T(312, yy - 14, "V3", 9))
    o.append(_oa(cx, cy, plus_top=False))
    o.append(_wire(left, bot, 405, 226))
    o.append(_gnd(405, 226))
    o.append(_node(540, oy))
    o.append(_wire(540, oy, 592, oy))
    o.append(T(598, oy + 3, "Vo", 9, anchor="start"))
    o.append(T(340, 285, "RC network in the negative feedback path; non-inverting input grounded", 9))
    return _caption("".join(o), 304,
                    "Hình 9.2 · Cấu trúc phản hồi âm.",
                    "Figure 9.2 · Negative feedback topology.",
                    "Mạng RC nằm trên đường phản hồi âm: V2 từ đầu ra Vo quay về mạng, V3 vào đầu trừ "
                    "của op-amp và đầu cộng được nối đất.",
                    "The RC network lies in the negative feedback path: V2 returns from the output "
                    "Vo to the network, V3 drives the inverting input and the non-inverting input is "
                    "grounded")


# ------------------------------------------------------------------- 9.3
@_reg
def fig_f0903():
    tag = "f0903"
    o = [_defs_for(tag)]
    cx, cy = 440, 170
    left, top, bot, ox, oy = _pins(cx, cy)
    yy = 150
    o.append(_src(90, 180, "Vi"))
    o.append(_wire(90, 158, 90, yy))
    o.append(A(tag, 90, yy, 150, yy, color=BLUE))
    o.append(T(120, yy - 14, "V1", 9))
    o.append(_wire(90, 202, 90, 246))
    o.append(_gnd(90, 246))
    o.append(_rc_block(150, 112))
    o.append(_wire(210, 188, 210, 246))
    o.append(_gnd(210, 246))
    o.append(_wire(210, 112, 210, 80))
    o.append(A(tag, 210, 80, 540, 80, color=GREEN))
    o.append(_wire(540, 80, 540, oy))
    o.append(T(226, 70, "V2", 9, anchor="start", color=GREEN))
    o.append(_wire(270, yy, 360, yy))
    o.append(A(tag, 360, yy, left, top, color=BLUE))
    o.append(T(312, yy - 14, "V3", 9))
    o.append(_oa(cx, cy, plus_top=False))
    # the added positive feedback divider R1-R2
    o.append(_wire(left, bot, 405, 210))
    o.append(_node(405, 210))
    o.append(_r_v(405, 210, 256, "R1"))
    o.append(_gnd(405, 266))
    o.append(_r_h(405, 540, 210, "R2"))
    o.append(_wire(540, 210, 540, oy))
    o.append(_node(540, oy))
    o.append(_wire(540, oy, 592, oy))
    o.append(T(598, oy + 3, "Vo", 9, anchor="start"))
    o.append(T(340, 285, "Negative feedback plus the added positive feedback divider R1-R2", 9))
    return _caption("".join(o), 304,
                    "Hình 9.3 · Cấu trúc phản hồi hỗn hợp.",
                    "Figure 9.3 · Mixed feedback topology.",
                    "Cấu trúc phản hồi âm được bổ sung phản hồi dương: V3 vào đầu trừ, V2 từ đầu ra "
                    "quay qua mạng RC và bộ chia R1, R2 đưa một phần Vo về đầu cộng.",
                    "The negative feedback topology is enhanced with positive feedback: V3 drives "
                    "the inverting input, V2 returns through the RC network and the R1-R2 divider "
                    "feeds a fraction of Vo to the non-inverting input")


# ------------------------------------------------------------------- 9.4
@_reg
def fig_f0904():
    tag = "f0904"
    o = [_defs_for(tag)]
    cx, cy = 440, 160
    left, top, bot, ox, oy = _pins(cx, cy)
    yy = 150
    o.append(_src(90, 185, "Vi"))
    o.append(_wire(90, 163, 90, yy))
    o.append(A(tag, 90, yy, 140, yy, color=BLUE))
    o.append(_wire(90, 207, 90, 250))
    o.append(_gnd(90, 250))
    # R1 - node A - R2 - node B
    o.append(_r_h(140, 200, yy, "R1"))
    o.append(_node(200, yy))
    o.append(_r_h(200, 280, yy, "R2"))
    o.append(_node(280, yy))
    o.append(A(tag, 280, yy, left, top, color=BLUE))
    # C1 from node A to output
    o.append(_wire(200, yy, 200, 80))
    o.append(_wire(200, 80, 280, 80))
    o.append(_c_h(280, 420, 80, "C1", tag))
    o.append(_wire(420, 80, 540, 80))
    o.append(_wire(540, 80, 540, oy))
    # C2 from node B to ground
    o.append(_c_v(280, yy, 246, "C2", tag))
    o.append(_gnd(280, 246))
    o.append(_oa(cx, cy, plus_top=True))
    # gain divider at the inverting input
    o.append(_wire(left, bot, 405, 215))
    o.append(_node(405, 215))
    o.append(_r_v(405, 215, 260, "R3"))
    o.append(_gnd(405, 270))
    o.append(_r_h(405, 540, 215, "R4"))
    o.append(_wire(540, 215, 540, oy))
    o.append(_node(540, oy))
    o.append(_wire(540, oy, 592, oy))
    o.append(T(598, oy + 3, "Vo", 9, anchor="start"))
    o.append(T(340, 292, "Two resistors and two capacitors with the op-amp as a voltage follower", 9))
    return _caption("".join(o), 312,
                    "Hình 9.4 · Bộ lọc thông thấp Sallen-and-Key.",
                    "Figure 9.4 · Sallen-and-Key low-pass filter.",
                    "Đầu vào Vi qua R1, R2 tới đầu cộng; C2 nối nút giữa hai điện trở với đất, "
                    "C1 nối nút đó với đầu ra Vo; bộ chia R3, R4 đặt trên đầu trừ.",
                    "Input Vi passes through R1 and R2 to the non-inverting input; C2 connects the "
                    "junction of the resistors to ground and C1 feeds that junction from the output "
                    "Vo; the R3-R4 divider sets the gain at the inverting input")


# ------------------------------------------------------------------- 9.5
@_reg
def fig_f0905():
    tag = "f0905"
    o = [_defs_for(tag)]
    cx, cy = 440, 160
    left, top, bot, ox, oy = _pins(cx, cy)
    yy = 150
    o.append(_src(90, 185, "Vi"))
    o.append(_wire(90, 163, 90, yy))
    o.append(A(tag, 90, yy, 140, yy, color=BLUE))
    o.append(_wire(90, 207, 90, 250))
    o.append(_gnd(90, 250))
    # two series capacitors
    o.append(_c_h(140, 200, yy, "C1", tag))
    o.append(_node(200, yy))
    o.append(_c_h(200, 280, yy, "C2", tag))
    o.append(_node(280, yy))
    o.append(A(tag, 280, yy, left, top, color=BLUE))
    # R1 from the C1-C2 junction back to the output
    o.append(_wire(200, yy, 200, 80))
    o.append(_wire(200, 80, 260, 80))
    o.append(_r_h(260, 420, 80, "R1"))
    o.append(_wire(420, 80, 540, 80))
    o.append(_wire(540, 80, 540, oy))
    # R2 from the second capacitor node to ground
    o.append(_r_v(280, yy, 246, "R2"))
    o.append(_gnd(280, 246))
    o.append(_oa(cx, cy, plus_top=True))
    o.append(_wire(left, bot, 405, 215))
    o.append(_node(405, 215))
    o.append(_r_v(405, 215, 260, "R3"))
    o.append(_gnd(405, 270))
    o.append(_r_h(405, 540, 215, "R4"))
    o.append(_wire(540, 215, 540, oy))
    o.append(_node(540, oy))
    o.append(_wire(540, oy, 592, oy))
    o.append(T(598, oy + 3, "Vo", 9, anchor="start"))
    o.append(T(340, 292, "Dual topology of the low-pass filter: capacitors in series, resistors to ground", 9))
    return _caption("".join(o), 312,
                    "Hình 9.5 · Bộ lọc thông cao Sallen-and-Key.",
                    "Figure 9.5 · Sallen-and-Key high-pass filter.",
                    "Đầu vào Vi qua C1, C2 tới đầu cộng; R1 nối nút giữa hai tụ với đầu ra Vo và "
                    "R2 nối nút sau C2 với đất; bộ chia R3, R4 đặt trên đầu trừ.",
                    "Input Vi passes through C1 and C2 to the non-inverting input; R1 feeds the "
                    "capacitor junction from the output Vo and R2 connects the second capacitor node "
                    "to ground; the R3-R4 divider sets the gain at the inverting input")


# ------------------------------------------------------------------- 9.6
@_reg
def fig_f0906():
    tag = "f0906"
    o = [_defs_for(tag)]
    cx, cy = 440, 160
    left, top, bot, ox, oy = _pins(cx, cy)
    yy = 150
    o.append(_src(90, 185, "Vi"))
    o.append(_wire(90, 163, 90, yy))
    o.append(A(tag, 90, yy, 140, yy, color=BLUE))
    o.append(_wire(90, 207, 90, 250))
    o.append(_gnd(90, 250))
    o.append(_r_h(140, 200, yy, "R1"))
    o.append(_node(200, yy))
    # C1 to ground and C2 in the signal path
    o.append(_c_v(200, yy, 246, "C1", tag))
    o.append(_gnd(200, 246))
    o.append(_c_h(200, 300, yy, "C2", tag))
    o.append(_node(300, yy))
    o.append(_r_v(300, yy, 246, "R3"))
    o.append(_gnd(300, 246))
    # R2 from node A to output
    o.append(_wire(200, yy, 200, 80))
    o.append(_wire(200, 80, 260, 80))
    o.append(_r_h(260, 420, 80, "R2"))
    o.append(_wire(420, 80, 540, 80))
    o.append(_wire(540, 80, 540, oy))
    o.append(A(tag, 300, yy, left, top, color=BLUE))
    o.append(_oa(cx, cy, plus_top=True))
    o.append(_wire(left, bot, 405, 215))
    o.append(_node(405, 215))
    o.append(_r_v(405, 215, 260, "R4"))
    o.append(_gnd(405, 270))
    o.append(_r_h(405, 540, 215, "R5"))
    o.append(_wire(540, 215, 540, oy))
    o.append(_node(540, oy))
    o.append(_wire(540, oy, 592, oy))
    o.append(T(598, oy + 3, "Vo", 9, anchor="start"))
    o.append(T(340, 292, "R1-C1 give the low-frequency path; C2-R2 form the feedback path", 9))
    return _caption("".join(o), 312,
                    "Hình 9.6 · Bộ lọc thông dải Sallen-and-Key.",
                    "Figure 9.6 · Sallen-and-Key band-pass filter.",
                    "Vi qua R1 tới nút A; C1 từ nút A xuống đất, C2 dẫn tới nút B có R3 xuống đất, "
                    "R2 đưa đầu ra Vo về nút A; bộ chia R4, R5 đặt trên đầu trừ.",
                    "Vi reaches node A through R1; C1 shunts node A to ground, C2 leads to node B "
                    "with R3 to ground and R2 returns Vo to node A; the R4-R5 divider sets the gain "
                    "at the inverting input")


# ------------------------------------------------------------------- 9.7
@_reg
def fig_f0907():
    tag = "f0907"
    o = [_defs_for(tag)]
    cx, cy = 440, 160
    left, top, bot, ox, oy = _pins(cx, cy)
    yy = 150
    o.append(_src(90, 185, "Vi"))
    o.append(_wire(90, 163, 90, yy))
    o.append(A(tag, 90, yy, 140, yy, color=BLUE))
    o.append(_wire(90, 207, 90, 250))
    o.append(_gnd(90, 250))
    o.append(_r_h(140, 200, yy, "R1"))
    o.append(_node(200, yy))
    # C1 into the inverting input
    o.append(_c_h(200, 320, yy, "C1", tag))
    o.append(_node(320, yy))
    o.append(A(tag, 320, yy, left, top, color=BLUE))
    # C2 from node A to output
    o.append(_wire(200, yy, 200, 70))
    o.append(_wire(200, 70, 260, 70))
    o.append(_c_h(260, 420, 70, "C2", tag))
    o.append(_wire(420, 70, 540, 70))
    o.append(_wire(540, 70, 540, oy))
    # R2 from the input node of the op-amp to output
    o.append(_wire(320, yy, 320, 108))
    o.append(_wire(320, 108, 370, 108))
    o.append(_r_h(370, 460, 108, "R2"))
    o.append(_wire(460, 108, 540, 108))
    o.append(_oa(cx, cy, plus_top=False))
    o.append(_wire(left, bot, 405, 226))
    o.append(_gnd(405, 226))
    o.append(_node(540, oy))
    o.append(_wire(540, oy, 592, oy))
    o.append(T(598, oy + 3, "Vo", 9, anchor="start"))
    o.append(T(340, 292, "Only negative feedback: C2 and R2 both return from Vo to the input node", 9))
    return _caption("".join(o), 312,
                    "Hình 9.7 · Mạch lọc thông dải phản hồi nhiều.",
                    "Figure 9.7 · Multiple feedback band-pass filter circuit.",
                    "Vi qua R1 tới nút A; C1 dẫn tới đầu trừ của op-amp, C2 và R2 tạo hai đường phản hồi "
                    "từ đầu ra Vo về các nút đầu vào; đầu cộng được nối đất.",
                    "Vi reaches node A through R1; C1 leads to the inverting input while C2 and R2 "
                    "provide two feedback paths from the output Vo to the input nodes; the "
                    "non-inverting input is grounded")


# ------------------------------------------------------------------- 9.8
@_reg
def fig_f0908():
    tag = "f0908"
    o = [_defs_for(tag)]
    cx, cy = 440, 160
    left, top, bot, ox, oy = _pins(cx, cy)
    yy = 150
    o.append(_src(90, 185, "Vi"))
    o.append(_wire(90, 163, 90, yy))
    o.append(A(tag, 90, yy, 140, yy, color=BLUE))
    o.append(_wire(90, 207, 90, 250))
    o.append(_gnd(90, 250))
    o.append(_r_h(140, 200, yy, "R1"))
    o.append(_node(200, yy))
    # C1 into the inverting input
    o.append(_c_h(200, 320, yy, "C1", tag))
    o.append(_node(320, yy))
    o.append(A(tag, 320, yy, left, top, color=BLUE))
    # C2: positive feedback from output to node A
    o.append(_wire(200, yy, 200, 70))
    o.append(_wire(200, 70, 260, 70))
    o.append(_c_h(260, 420, 70, "C2", tag))
    o.append(_wire(420, 70, 540, 70))
    o.append(_wire(540, 70, 540, oy))
    # R2: negative feedback from output to the input node
    o.append(_wire(320, yy, 320, 108))
    o.append(_wire(320, 108, 370, 108))
    o.append(_r_h(370, 460, 108, "R2"))
    o.append(_wire(460, 108, 540, 108))
    o.append(_oa(cx, cy, plus_top=False))
    # RA-RB divider (drawn as R3-R4) adds positive feedback
    o.append(_wire(left, bot, 405, 215))
    o.append(_node(405, 215))
    o.append(_r_v(405, 215, 260, "R3"))
    o.append(_gnd(405, 270))
    o.append(_r_h(405, 540, 215, "R4"))
    o.append(_wire(540, 215, 540, oy))
    o.append(_node(540, oy))
    o.append(_wire(540, oy, 592, oy))
    o.append(T(598, oy + 3, "Vo", 9, anchor="start"))
    o.append(T(340, 292, "Multiple negative feedback plus the R3-R4 (RA-RB) positive feedback divider", 9))
    return _caption("".join(o), 312,
                    "Hình 9.8 · Bộ lọc thông dải phản hồi âm có phản hồi dương.",
                    "Figure 9.8 · A negative feedback band-pass filter with positive feedback.",
                    "Mạch lọc thông dải phản hồi nhiều được thêm phản hồi dương: C1 và R2 tạo đường "
                    "phản hồi âm, C2 và bộ chia R3, R4 (RA, RB) đưa tín hiệu từ đầu ra Vo về đầu vào.",
                    "The multiple-feedback band-pass circuit gains a positive feedback path: C1 and "
                    "R2 form the negative feedback, while C2 and the R3-R4 (RA-RB) divider return "
                    "output Vo to the input")
