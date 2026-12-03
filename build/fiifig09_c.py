# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 9, figures 9.16-9.22 (signal conditioning)."""
from fiifig09_common import (make_registry, T, _defs_for, A, _res, _cap_series,
                             _opamp, _caption, _rect, _line, _circle, _poly,
                             _path, svg, BLUE, GREEN, GREY, INK)

FIGS, _reg = make_registry("c")


# ------------------------------------------------------------------ helpers
def _gnd(x, y, color=INK):
    return (_line(x, y - 8, x, y, sw=1.1, color=color)
            + _line(x - 9, y, x + 9, y, sw=1.1, color=color)
            + _line(x - 6, y + 4, x + 6, y + 4, sw=1.0, color=color)
            + _line(x - 3, y + 8, x + 3, y + 8, sw=0.9, color=color))


def _bjt(cx, cy, tag, label=""):
    """Simplified vertical NPN: base left, collector upper right, emitter lower right."""
    o = [_line(cx, cy - 17, cx, cy + 17, sw=1.6),
         _line(cx - 20, cy, cx, cy, sw=1.2),
         _line(cx, cy - 12, cx + 17, cy - 23, sw=1.2),
         _line(cx, cy + 12, cx + 17, cy + 23, sw=1.2),
         A(tag, cx + 4, cy + 16, cx + 14, cy + 21, sw=1.0)]
    if label:
        o.append(T(cx - 24, cy - 6, label, 8, anchor="end"))
    return "".join(o)


def _mos(cx, cy, gate, tag):
    """Simplified MOS channel with gate plate above (top) or below (bottom)."""
    o = [_line(cx - 16, cy, cx + 16, cy, sw=1.8)]
    if gate == "top":
        o.append(_line(cx - 16, cy - 9, cx + 16, cy - 9, sw=1.4))
        o.append(_line(cx, cy - 9, cx, cy - 28, sw=1.2))
    else:
        o.append(_line(cx - 16, cy + 9, cx + 16, cy + 9, sw=1.4))
        o.append(_line(cx, cy + 9, cx, cy + 28, sw=1.2))
    return "".join(o)


def _switch(cx, cy, color=INK):
    """Bow-tie analog switch symbol."""
    return (_poly([(cx - 11, cy - 8), (cx + 11, cy + 8)], sw=1.3, color=color)
            + _poly([(cx - 11, cy + 8), (cx + 11, cy - 8)], sw=1.3, color=color)
            + _line(cx - 11, cy - 8, cx - 11, cy + 8, sw=1.1, color=color)
            + _line(cx + 11, cy - 8, cx + 11, cy + 8, sw=1.1, color=color))


def _trace_panel(x0, y0, x1, yt, lab, tag):
    return (_line(x0, y0, x1, y0, sw=1.2)
            + _line(x0, y0, x0, yt, sw=1.2)
            + A(tag, x1 - 16, y0, x1, y0, sw=1.0)
            + A(tag, x0, y0 - 16, x0, yt, sw=1.0)
            + T(x1 + 10, y0 + 4, "t", 9, anchor="start")
            + T(x0 - 10, yt + 16, lab, 10, anchor="end"))


# ------------------------------------------------------------------- 9.16
@_reg
def fig_f0916():
    tag = "f0916"
    o = [_defs_for(tag)]
    # input and first op-amp
    o.append(T(36, 96, "VIN", 9, anchor="end"))
    o.append(_line(46, 100, 75, 100, sw=1.2))
    o.append(_res(95, 100, 0, length=40))
    o.append(T(95, 82, "R1", 9))
    o.append(_line(115, 100, 145, 100, sw=1.2))
    o.append(_opamp(180, 110))
    o.append(_line(145, 123, 145, 150, sw=1.2))
    o.append(_gnd(145, 155))
    # A1 output down to R5 and the common Vx node
    o.append(_line(215, 110, 240, 110, sw=1.2))
    o.append(_line(240, 110, 240, 250, sw=1.2))
    o.append(_line(240, 250, 300, 250, sw=1.2))
    o.append(_res(300, 220, 90, length=52))
    o.append(T(318, 222, "R5", 9, anchor="start"))
    o.append(_line(300, 194, 300, 190, sw=1.2))
    # transistor T1 in the feedback path
    o.append(_bjt(283, 155, tag, "T1"))
    o.append(_line(300, 178, 300, 190, sw=1.2))
    o.append(_line(245, 155, 263, 155, sw=1.2))
    o.append(_gnd(245, 160))
    o.append(T(238, 174, "VBE1", 8, anchor="end"))
    o.append(_line(300, 132, 300, 60, sw=1.2))
    o.append(_line(145, 60, 300, 60, sw=1.2))
    o.append(_line(145, 60, 145, 100, sw=1.2))
    o.append(A(tag, 314, 105, 314, 128, color=BLUE))
    o.append(T(324, 118, "iC1", 8, anchor="start", color=BLUE))
    # reference branch VR - R2 - T2
    o.append(T(430, 30, "VR", 9))
    o.append(_line(430, 44, 430, 58, sw=1.2))
    o.append(_res(430, 76, 90, length=36))
    o.append(T(448, 78, "R2", 9, anchor="start"))
    o.append(_line(430, 94, 430, 127, sw=1.2))
    o.append(A(tag, 446, 102, 446, 124, color=BLUE))
    o.append(T(456, 114, "iC2", 8, anchor="start", color=BLUE))
    o.append(_bjt(413, 150, tag, "T2"))
    o.append(_line(393, 150, 378, 150, sw=1.2))
    o.append(_line(378, 150, 378, 127, sw=1.2))
    o.append(_line(378, 127, 430, 127, sw=1.2))
    o.append(_line(430, 173, 430, 190, sw=1.2))
    o.append(T(462, 162, "VBE2", 8, anchor="start"))
    # common Vx bus into the non-inverting input of A2
    o.append(_line(300, 190, 510, 190, sw=1.2, color=BLUE))
    o.append(_circle(300, 190, 3, fill=INK, sw=0))
    o.append(_circle(430, 190, 3, fill=INK, sw=0))
    o.append(T(366, 206, "Vx", 9, color=BLUE))
    o.append(_line(510, 190, 510, 143, sw=1.2))
    o.append(_line(510, 143, 525, 143, sw=1.2))
    # A2 non-inverting amplifier: R3 to ground, R4 feedback
    o.append(_opamp(560, 130))
    o.append(_line(525, 120, 490, 120, sw=1.2))
    o.append(_res(490, 145, 90, length=40))
    o.append(T(472, 147, "R3", 9, anchor="end"))
    o.append(_line(490, 165, 490, 175, sw=1.2))
    o.append(_gnd(490, 180))
    o.append(_line(525, 120, 525, 86, sw=1.2))
    o.append(_line(525, 86, 540, 86, sw=1.2))
    o.append(_res(560, 86, 0, length=40))
    o.append(T(560, 70, "R4", 9))
    o.append(_line(580, 86, 610, 86, sw=1.2))
    o.append(_line(610, 86, 610, 130, sw=1.2))
    o.append(_line(595, 130, 610, 130, sw=1.2))
    o.append(_line(595, 130, 640, 130, sw=1.2, color=BLUE))
    o.append(T(646, 134, "Vo", 9, anchor="start", color=BLUE))
    return _caption("".join(o), 280,
                    "Hình 9.16 · Bộ khuếch đại logarit.",
                    "Figure 9.16 · Logarithmic amplifier",
                    "Mạch dùng transistor T1 trong phản hồi của khuếch đại A1 và transistor "
                    "T2 lệ thuộc vào áp V_R qua R2; điện áp Vx giữa hai transistor được "
                    "khuếch đại bởi A2 với R3, R4 cho đầu ra V_o tỉ lệ logarit của V_IN.",
                    "Logarithmic amplifier with transistor T1 in the feedback of op-amp A1 "
                    "and transistor T2 biased from V_R through R2; the inter-transistor "
                    "voltage Vx is amplified by A2 with R3 and R4 to give a logarithmic "
                    "output V_o")


# ------------------------------------------------------------------- 9.17
@_reg
def fig_f0917():
    tag = "f0917"
    o = [_defs_for(tag)]
    # input network
    o.append(T(34, 116, "VIN", 9, anchor="end"))
    o.append(_line(48, 120, 62, 120, sw=1.2))
    o.append(_res(80, 120, 0, length=36))
    o.append(T(80, 102, "R4", 9))
    o.append(_line(98, 120, 230, 120, sw=1.2))
    o.append(T(120, 108, "-Vx", 9))
    o.append(_circle(160, 120, 3, fill=INK, sw=0))
    o.append(_res(120, 148, 90, length=40))
    o.append(T(138, 150, "R3", 9, anchor="start"))
    o.append(_line(120, 168, 120, 178, sw=1.2))
    o.append(_gnd(120, 183))
    # first transistor and its reference current
    o.append(_bjt(250, 120, tag, "T1"))
    o.append(T(214, 106, "T1", 8, anchor="end"))
    o.append(T(214, 132, "VBE1", 8, anchor="end"))
    o.append(T(267, 28, "VR", 9))
    o.append(_line(267, 44, 267, 54, sw=1.2))
    o.append(_res(267, 72, 90, length=36))
    o.append(T(249, 74, "R2", 9, anchor="end"))
    o.append(A(tag, 285, 70, 285, 92, color=BLUE))
    o.append(T(295, 82, "iC1", 8, anchor="start", color=BLUE))
    # lower op-amp with resistor RE in its feedback
    o.append(_line(160, 120, 160, 190, sw=1.2))
    o.append(_line(160, 190, 170, 190, sw=1.2))
    o.append(_opamp(205, 200))
    o.append(_line(170, 213, 170, 235, sw=1.2))
    o.append(_gnd(170, 240))
    o.append(_line(240, 200, 300, 200, sw=1.2))
    o.append(_res(300, 172, 90, length=44))
    o.append(T(318, 174, "RE", 9, anchor="start"))
    o.append(_line(300, 150, 300, 143, sw=1.2))
    # common emitter line shared with T2
    o.append(_line(267, 143, 421, 143, sw=1.2, color=BLUE))
    o.append(_circle(300, 143, 3, fill=INK, sw=0))
    o.append(T(446, 158, "VBE2", 8, anchor="start"))
    # second transistor in the feedback of A2
    o.append(_bjt(404, 120, tag, "T2"))
    o.append(T(390, 96, "T2", 8, anchor="end"))
    o.append(_line(384, 120, 368, 120, sw=1.2))
    o.append(_gnd(368, 125))
    o.append(_line(421, 97, 421, 110, sw=1.2))
    o.append(_line(421, 110, 505, 110, sw=1.2))
    o.append(A(tag, 437, 80, 437, 98, color=BLUE))
    o.append(T(447, 90, "iC2", 8, anchor="start", color=BLUE))
    o.append(_opamp(540, 120))
    o.append(_line(505, 110, 505, 74, sw=1.2))
    o.append(_line(505, 74, 520, 74, sw=1.2))
    o.append(_res(540, 74, 0, length=40))
    o.append(T(540, 58, "R1", 9))
    o.append(_line(560, 74, 600, 74, sw=1.2))
    o.append(_line(600, 74, 600, 120, sw=1.2))
    o.append(_line(575, 120, 600, 120, sw=1.2))
    o.append(_line(505, 133, 505, 155, sw=1.2))
    o.append(_gnd(505, 160))
    o.append(_line(575, 120, 640, 120, sw=1.2, color=BLUE))
    o.append(T(646, 124, "Vo", 9, anchor="start", color=BLUE))
    return _caption("".join(o), 270,
                    "Hình 9.17 · Bộ khuếch đại phản logarit.",
                    "Figure 9.17 · Antilog amplifier",
                    "Mạch gồm transistor T1 điều khiển bởi −Vx qua R4 và R3, dòng iC1 được "
                    "đặt bởi V_R và R2; transistor T2 nằm trong phản hồi của A2 cùng R1, "
                    "cho đầu ra V_o tỉ lệ hàm mũ của V_IN.",
                    "Antilog amplifier with transistor T1 driven by -Vx through R4 and R3 "
                    "and current iC1 set by V_R and R2; transistor T2 sits in the feedback "
                    "of A2 with R1, producing an exponential output V_o")


# ------------------------------------------------------------------- 9.18
@_reg
def fig_f0918():
    tag = "f0918"
    o = [_defs_for(tag)]
    # source VIN
    o.append(T(56, 116, "VIN", 9, anchor="end"))
    o.append(_circle(80, 120, 18, fill="#ffffff", sw=1.3))
    o.append(T(80, 114, "+", 10))
    o.append(T(80, 129, "-", 10))
    o.append(_line(80, 138, 80, 150, sw=1.2))
    o.append(_gnd(80, 155))
    o.append(_line(80, 102, 110, 102, sw=1.2))
    o.append(_line(110, 102, 110, 120, sw=1.2))
    o.append(_line(110, 120, 150, 120, sw=1.2))
    o.append(_circle(150, 120, 3, fill=INK, sw=0))
    # parallel PMOS / NMOS branches
    o.append(_line(150, 120, 150, 80, sw=1.2))
    o.append(_line(150, 80, 224, 80, sw=1.2))
    o.append(_mos(240, 80, "top", tag))
    o.append(_line(256, 80, 330, 80, sw=1.2))
    o.append(_line(330, 80, 330, 120, sw=1.2))
    o.append(_line(150, 120, 150, 160, sw=1.2))
    o.append(_line(150, 160, 224, 160, sw=1.2))
    o.append(_mos(240, 160, "bottom", tag))
    o.append(_line(256, 160, 330, 160, sw=1.2))
    o.append(_line(330, 160, 330, 120, sw=1.2))
    o.append(_circle(330, 120, 3, fill=INK, sw=0))
    # gate controls
    o.append(T(240, 40, "-VG", 9))
    o.append(T(200, 66, "T2", 8, anchor="end"))
    o.append(T(290, 66, "PMOS", 9, anchor="start"))
    o.append(T(240, 206, "+VG", 9))
    o.append(T(200, 188, "T1", 8, anchor="end"))
    o.append(T(290, 188, "NMOS", 9, anchor="start"))
    # load and output
    o.append(_line(330, 120, 460, 120, sw=1.2))
    o.append(A(tag, 400, 100, 400, 68, color=GREEN))
    o.append(_res(460, 155, 90, length=44))
    o.append(T(478, 157, "RL", 9, anchor="start"))
    o.append(_line(460, 177, 460, 188, sw=1.2))
    o.append(_gnd(460, 193))
    o.append(T(470, 116, "Vo", 9, anchor="start", color=BLUE))
    return _caption("".join(o), 230,
                    "Hình 9.18 · Cổng truyền CMOS.",
                    "Figure 9.18 · CMOS transmission gate",
                    "Nguồn VIN nối tới cổng gồm PMOS T2 và NMOS mắc song song, điều khiển "
                    "bởi −VG và +VG; đầu ra V_o đặt trên tải RL, dẫn tín hiệu hai chiều.",
                    "Source VIN feeds a parallel combination of PMOS T2 and NMOS T1 driven "
                    "by -VG and +VG; the output V_o drives load RL and the gate conducts "
                    "in both directions")


# ------------------------------------------------------------------- 9.19
@_reg
def fig_f0919():
    tag = "f0919"
    o = [_defs_for(tag)]
    o.append(T(54, 104, "VIN", 9, anchor="end"))
    o.append(_line(60, 100, 170, 100, sw=1.2))
    o.append(_line(170, 60, 170, 140, sw=1.8))
    o.append(_line(330, 60, 330, 140, sw=1.8))
    o.append(_poly([(170, 60), (330, 140)], sw=1.6))
    o.append(_poly([(170, 140), (330, 60)], sw=1.6))
    o.append(_line(330, 100, 440, 100, sw=1.2))
    o.append(T(446, 104, "Vo", 9, anchor="start"))
    o.append(_line(250, 170, 250, 100, sw=1.2, color=GREEN))
    o.append(_circle(250, 100, 3, fill=INK, sw=0))
    o.append(T(250, 186, "Vc", 9, color=GREEN))
    return _caption("".join(o), 200,
                    "Hình 9.19 · Ký hiệu cổng truyền CMOS.",
                    "Figure 9.19 · CMOS transmission gate symbol",
                    "Ký hiệu gồm hai đường thẳng đứng nối bởi hai đường chéo cắt nhau, "
                    "với VIN ở đầu trái, V_o ở đầu phải và tín hiệu điều khiển Vc từ dưới "
                    "đi vào điểm cắt.",
                    "Symbol with two vertical bars joined by crossed diagonals, VIN at "
                    "the left, V_o at the right and the control signal Vc entering the "
                    "crosspoint from below")


# ------------------------------------------------------------------- 9.20
@_reg
def fig_f0920():
    tag = "f0920"
    o = [_defs_for(tag)]
    ys = [76, 122, 168, 214]
    # four inputs and their switches
    for i, y in enumerate(ys, 1):
        o.append(T(46, y + 3, "V%d" % i, 9, anchor="end"))
        o.append(_line(54, y, 92, y, sw=1.2))
        o.append(_switch(104, y))
        o.append(_line(116, y, 150, y, sw=1.2))
        o.append(_circle(150, y, 3, fill=INK, sw=0))
    # multiplexer amplifier
    o.append(_line(150, 76, 150, 90, sw=1.2))
    o.append(_line(150, 90, 170, 90, sw=1.2))
    o.append(_opamp(205, 100))
    o.append(_line(170, 113, 170, 130, sw=1.2))
    o.append(_gnd(170, 135))
    o.append(_line(240, 100, 260, 100, sw=1.2))
    o.append(_line(260, 100, 260, 66, sw=1.2))
    o.append(_res(215, 66, 0, length=28))
    o.append(_line(170, 66, 260, 66, sw=1.2))
    o.append(_line(170, 66, 170, 90, sw=1.2))
    o.append(_line(240, 100, 280, 100, sw=1.2))
    # transmission channel with coupling capacitors
    o.append(_cap_series(280, 100, 320, tag))
    o.append(_line(320, 100, 360, 100, sw=1.2))
    o.append(_cap_series(360, 100, 400, tag))
    o.append(T(340, 138, "Transmission channel", 9))
    # demultiplexer amplifier
    o.append(_line(400, 100, 435, 90, sw=1.2))
    o.append(_opamp(470, 100))
    o.append(_line(435, 113, 435, 130, sw=1.2))
    o.append(_gnd(435, 135))
    o.append(_line(505, 100, 520, 100, sw=1.2))
    o.append(_line(520, 100, 520, 66, sw=1.2))
    o.append(_res(478, 66, 0, length=28))
    o.append(_line(435, 66, 520, 66, sw=1.2))
    o.append(_line(435, 66, 435, 90, sw=1.2))
    # output bus and switches
    o.append(_line(505, 100, 540, 100, sw=1.2))
    o.append(_line(540, 76, 540, 214, sw=1.2))
    for i, y in enumerate(ys, 1):
        o.append(_circle(540, y, 3, fill=INK, sw=0))
        o.append(_line(540, y, 568, y, sw=1.2))
        o.append(_switch(580, y))
        o.append(_line(592, y, 604, y, sw=1.2))
        o.append(T(610, y + 3, "V%d'" % i, 9, anchor="start"))
    # mod-4 counter and decoders
    o.append(T(355, 238, "fc", 9, anchor="start"))
    o.append(A(tag, 345, 228, 345, 248))
    o.append(_rect(300, 250, 90, 50, fill="#eef3fb", sw=1.3))
    o.append(T(345, 270, "Mod 4", 10, weight="600"))
    o.append(T(345, 286, "Counter", 9))
    o.append(_rect(180, 320, 90, 40, fill="#eef3fb", sw=1.3))
    o.append(T(225, 335, "2 to 4", 9, weight="600"))
    o.append(T(225, 350, "line decoder", 8))
    o.append(_rect(420, 320, 90, 40, fill="#eef3fb", sw=1.3))
    o.append(T(465, 335, "2 to 4", 9, weight="600"))
    o.append(T(465, 350, "line decoder", 8))
    o.append(_line(345, 300, 345, 340, sw=1.1))
    o.append(_line(225, 340, 465, 340, sw=1.1))
    o.append(_line(225, 340, 225, 320, sw=1.1))
    o.append(_line(465, 340, 465, 320, sw=1.1))
    # simplified control buses feeding all four switches on each side
    o.append(_line(225, 320, 225, 300, sw=1.1, color=GREY))
    o.append(_line(40, 300, 225, 300, sw=1.1, color=GREY))
    o.append(_line(40, 300, 40, 76, sw=1.1, color=GREY))
    o.append(_line(465, 320, 465, 300, sw=1.1, color=GREY))
    o.append(_line(465, 300, 600, 300, sw=1.1, color=GREY))
    o.append(_line(600, 300, 600, 76, sw=1.1, color=GREY))
    for y in ys:
        o.append(_line(40, y, 92, y, sw=1.0, color=GREY))
        o.append(_circle(40, y, 2.6, fill=GREY, sw=0))
        o.append(_line(600, y, 592, y, sw=1.0, color=GREY))
        o.append(_circle(600, y, 2.6, fill=GREY, sw=0))
    return _caption("".join(o), 380,
                    "Hình 9.20 · Bộ ghép kênh và tách kênh bốn kênh.",
                    "Figure 9.20 · Four-channel multiplexer and demultiplexer",
                    "Bốn đầu vào V1 đến V4 qua các công tắc tụp vào một kênh truyền duy "
                    "nhất, sau đó tách ra các đầu ra V1' đến V4'; bộ đếm Mod 4 xung fc "
                    "điều khiển hai bộ giải mã 2 đến 4 đồng bộ hai đầu.",
                    "Four inputs V1 to V4 pass through switches onto one transmission "
                    "channel and are separated into outputs V1' to V4'; a Mod 4 counter "
                    "clocked at fc drives two 2 to 4 line decoders at the sending and "
                    "receiving ends")


# ------------------------------------------------------------------- 9.21
@_reg
def fig_f0921():
    tag = "f0921"
    o = [_defs_for(tag)]
    o.append(_trace_panel(95, 150, 275, 60, "V1", tag))
    o.append(_poly([(102, 132), (268, 68)], sw=2.0, color=BLUE))
    o.append(_trace_panel(385, 150, 565, 60, "V2", tag))
    o.append(_line(392, 82, 558, 82, sw=2.0, color=BLUE))
    o.append(_trace_panel(95, 290, 275, 200, "V3", tag))
    o.append(_poly([(102, 212), (268, 278)], sw=2.0, color=BLUE))
    o.append(_trace_panel(385, 290, 565, 200, "V4", tag))
    o.append(_line(392, 270, 558, 270, sw=2.0, color=BLUE))
    return _caption("".join(o), 310,
                    "Hình 9.21 · Các tín hiệu đầu vào khác nhau tới bộ ghép kênh.",
                    "Figure 9.21 · Various signal input to the multiplexer",
                    "Bốn dạng tín hiệu đầu vào: V1 tăng tuyến tính, V2 không đổi ở mức "
                    "cao, V3 giảm tuyến tính và V4 không đổi ở mức thấp, theo thời gian t.",
                    "Four input waveforms: V1 rises linearly, V2 stays at a constant high "
                    "level, V3 falls linearly and V4 stays at a constant low level, each "
                    "plotted against time t")


# ------------------------------------------------------------------- 9.22
@_reg
def fig_f0922():
    tag = "f0922"
    o = [_defs_for(tag)]

    def bars(x0, y0, x1, yt, lab, heights):
        s = _trace_panel(x0, y0, x1, yt, lab, tag)
        for i, h in enumerate(heights):
            s += _rect(x0 + 18 + i * 36, y0 - h, 18, h,
                       fill="#eef3fb", sw=1.1)
        return s

    o.append(bars(90, 160, 290, 60, "V1'", [18, 34, 50, 66, 82]))
    o.append(bars(380, 160, 580, 60, "V2'", [62, 62, 62, 62, 62]))
    o.append(bars(90, 300, 290, 200, "V3'", [84, 68, 52, 36, 20]))
    o.append(bars(380, 300, 580, 200, "V4'", [22, 22, 22, 22, 22]))
    return _caption("".join(o), 320,
                    "Hình 9.22 · Tín hiệu ở đầu ra của bộ tách kênh.",
                    "Figure 9.22 · Signal at the output of the demultiplexer",
                    "Bốn dãy xung tại các đầu ra tách kênh: V1' tăng dần, V2' không đổi "
                    "ở mức cao, V3' giảm dần và V4' không đổi ở mức thấp.",
                    "Four pulse trains at the demultiplexer outputs: V1' increases in "
                    "amplitude, V2' stays at a constant high level, V3' decreases and V4' "
                    "stays at a constant low level")
