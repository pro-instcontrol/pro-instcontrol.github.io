# -*- coding: utf-8 -*-
"""Vector figures 13.1-13.8 for FII Unit 13 (Optoelectronic Sensors).

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua,
Wiley India, 2011. Printed captions and labels follow the rendered pages.
All drawings are vector-only; every label is emitted through T().
"""
import math

from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _circle, _poly, _path, BLUE, GREY, INK,
)

FIGS, _reg = make_registry("a")


# ---------------------------------------------------------------- helpers
def _zig(cx, cy, angle, length=40, amp=5, color=INK):
    """Zigzag resistor centred on (cx, cy) at `angle` degrees."""
    a = math.radians(angle)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    pts = []
    for i in range(7):
        u = -length / 2.0 + length * i / 6.0
        off = 0 if i in (0, 6) else (amp if i % 2 else -amp)
        pts.append((cx + u * dx + off * px, cy + u * dy + off * py))
    return _poly(pts, sw=1.2, color=color)


def _blk(x, y, w, h, label, size=9, fill="#eef3fb"):
    """Labelled rectangular block; `label` may contain newline characters."""
    o = [_rect(x, y, w, h, fill=fill)]
    lines = label.split("\n")
    top = y + h / 2.0 - (len(lines) - 1) * size * 0.62
    for i, ln in enumerate(lines):
        o.append(T(x + w / 2.0, top + i * size * 1.25 + size * 0.36, ln, size))
    return "".join(o)


def _seven_seg(cx, cy, w=38, h=46):
    """Small seven-segment readout."""
    x0, y0 = cx - w / 2.0, cy - h / 2.0
    o = [_rect(x0, y0, w, h, fill="#ffffff")]
    xm, yt, yb = x0 + w / 2.0, y0 + h / 2.0, y0 + h - 5
    o.append(_line(x0 + 6, y0 + 5, xm + 5, y0 + 5, sw=1.3, color=BLUE))
    o.append(_line(x0 + 6, yt, xm + 5, yt, sw=1.3, color=BLUE))
    o.append(_line(x0 + 6, yb, xm + 5, yb, sw=1.3, color=BLUE))
    o.append(_line(xm - 5, y0 + 5, xm - 5, yt, sw=1.3, color=BLUE))
    o.append(_line(xm + 5, y0 + 5, xm + 5, yt, sw=1.3, color=BLUE))
    o.append(_line(xm - 5, yt, xm - 5, yb, sw=1.3, color=BLUE))
    o.append(_line(xm + 5, yt, xm + 5, yb, sw=1.3, color=BLUE))
    return "".join(o)


def _and_gate(x, y, w=44, h=36):
    """D-shaped AND gate with two inputs on the left."""
    return (_path("M %s %s L %s %s C %s %s %s %s %s %s L %s %s Z"
                  % (x, y, x + 14, y, x + 34, y, x + 34, y + h,
                     x + 14, y + h, x, y + h))
            + _line(x - 22, y + 9, x, y + 9)
            + _line(x - 22, y + h - 9, x, y + h - 9))


def _photocurve(x0, i0, isat, tau):
    """Photodiode characteristic points for the plot in Fig. 13.2."""
    pts = []
    for i in range(61):
        xv = 45.0 * i / 60.0
        v = i0 + (isat - i0) * (1.0 - math.exp(-xv / tau))
        pts.append((x0 + 9.0 * xv, 300.0 - 2.2 * v))
    return pts


# ------------------------------------------------------------------ 13.1
@_reg
def fig_f1301():
    tag = "f1301"
    o = [_defs_for(tag)]
    left, right, top, bot = 190, 470, 110, 230
    o.append(_circle(140, 170, 5, fill="#ffffff"))
    o.append(_circle(600, 170, 5, fill="#ffffff"))
    o.append(_line(140, 170, left, 170))
    for x1, y1, x2, y2 in ((left, top, right, top), (left, bot, right, bot),
                           (left, top, left, bot), (right, top, right, bot)):
        o.append(_line(x1, y1, x2, y2))
    # capacitor C on the upper branch
    o.append(_line(left, top, 318, top))
    o.append(_line(318, top - 11, 318, top + 11, sw=1.4))
    o.append(_line(342, top - 11, 342, top + 11, sw=1.4))
    o.append(_line(342, top, right, top))
    o.append(T(330, top - 20, "C", 11))
    # shunt resistor R
    o.append(_line(left, 170, 296, 170))
    o.append(_zig(330, 170, 0, length=68))
    o.append(_line(364, 170, right, 170))
    o.append(T(330, 156, "R", 11))
    # current source I_s = K L
    o.append(_line(left, bot, 305, bot))
    o.append(_circle(335, bot, 22, fill="#ffffff"))
    o.append(A(tag, 349, bot, 320, bot, sw=1.3))
    o.append(_line(357, bot, right, bot))
    o.append(T(335, bot + 37, "Iₛ = KL", 11))
    # series resistor r
    o.append(_line(right, 170, 494, 170))
    o.append(_zig(525, 170, 0, length=62))
    o.append(_line(556, 170, 600, 170))
    o.append(T(525, 148, "r", 11))
    # printed component values
    o.append(T(155, 144, "C = 10 pF", 10, anchor="end"))
    o.append(T(155, 170, "R = 50 MΩ", 10, anchor="end"))
    o.append(T(155, 196, "r = 100 Ω", 10, anchor="end"))
    return _caption("".join(o), 300,
                    "Hình 13.1 · Mạch tương đương của diode quang phân cực ngược.",
                    "Figure 13.1 · The equivalent circuit for reverse-biased photodiode.",
                    "Mạch tương đương gồm điện dung C và điện trở R song song, nguồn dòng Iₛ = KL "
                    "và điện trở nối tiếp r; các giá trị in là C = 10 pF, R = 50 MΩ, r = 100 Ω.",
                    "Equivalent circuit with capacitor C and resistor R in parallel, current "
                    "source I_s = K L and a series resistor r; printed values are C = 10 pF, "
                    "R = 50 megohm and r = 100 ohm.")


# ------------------------------------------------------------------ 13.2
@_reg
def fig_f1302():
    tag = "f1302"
    o = [_defs_for(tag)]
    x0, yb = 150, 300
    o.append(A(tag, x0, yb, 568, yb, sw=1.2, color=INK))
    o.append(A(tag, x0, yb, x0, 100, sw=1.2, color=INK))
    for xv in (10, 20, 30, 40):
        px = x0 + 9.0 * xv
        o.append(_line(px, yb, px, yb + 4, sw=0.9))
        o.append(T(px, yb + 15, str(xv), 8))
    for v in (20, 40, 60, 80):
        py = yb - 2.2 * v
        o.append(_line(x0 - 4, py, x0, py, sw=0.9))
        o.append(T(x0 - 7, py + 3, str(v), 8, anchor="end"))
    for i0, isat, tau in ((40, 75, 7.0), (18, 39, 6.0),
                          (11, 20, 5.0), (4.5, 12, 5.0)):
        o.append(_poly(_photocurve(x0, i0, isat, tau), sw=1.5, color=BLUE))
    o.append(T(104, 176, "Diode", 9))
    o.append(T(104, 190, "current", 9))
    o.append(T(104, 204, "μA", 9))
    o.append(T(350, 336, "Reverse voltage, V", 9))
    o.append(T(402, 132, "3000 foot candle", 9, anchor="start"))
    o.append(T(402, 214, "2000", 9, anchor="start"))
    o.append(T(402, 252, "1300", 9, anchor="start"))
    o.append(T(402, 274, "335", 9, anchor="start"))
    o.append(A(tag, 600, 284, 548, 273, sw=1.0, color=INK))
    o.append(T(604, 288, "Dart current", 9, anchor="start"))
    return _caption("".join(o), 360,
                    "Hình 13.2 · Đặc tính diode quang.",
                    "Figure 13.2 · Photodiode characteristics.",
                    "Đồ thị dòng diode theo điện áp ngược với bốn đường cong 3000 foot candle, "
                    "2000, 1300 và 335; nhãn Dart current được giữ nguyên theo bản in.",
                    "Diode current against reverse voltage with four curves labelled 3000 foot "
                    "candle, 2000, 1300 and 335; the printed Dart current label is retained.")


# ------------------------------------------------------------------ 13.3
@_reg
def fig_f1303():
    tag = "f1303"
    o = [_defs_for(tag)]
    # conceptual input chain
    o.append(_circle(70, 55, 24, fill="#ffffff"))
    o.append(_rect(67, 49, 7, 7, fill="#ffffff"))
    o.append(A(tag, 57, 64, 82, 49, sw=1.0))
    o.append(_blk(105, 38, 72, 34, "Light\nsource", size=8))
    o.append(_rect(205, 25, 14, 62, fill="#eef3fb"))
    o.append(_line(198, 42, 226, 42, sw=0.9))
    o.append(_line(198, 70, 226, 70, sw=0.9))
    o.append(_blk(245, 38, 92, 34, "Photodetector", size=8))
    o.append(_blk(355, 38, 90, 34, "Schmitt\ntrigger", size=8))
    o.append(_blk(465, 38, 74, 34, "Counter", size=8))
    for a, b in ((177, 203), (219, 243), (337, 353), (445, 463)):
        o.append(A(tag, a, 55, b, 55, sw=1.0))
    # three counter stages
    for cx in (145, 330, 515):
        o.append(_blk(cx - 43, 135, 86, 34, "7490", size=9))
        o.append(_blk(cx - 43, 210, 86, 34, "7475", size=9))
        o.append(_blk(cx - 43, 280, 86, 34, "7447", size=9))
        for dx in (-30, -10, 10, 30):
            o.append(_line(cx + dx, 169, cx + dx, 210, sw=0.9))
            o.append(_line(cx + dx, 244, cx + dx, 280, sw=0.9))
        o.append(A(tag, cx, 314, cx, 327, sw=1.0))
        o.append(_seven_seg(cx, 350))
    # AND gate and the one-minute clock
    o.append(_and_gate(560, 170))
    o.append(_line(620, 188, 620, 120))
    o.append(_line(145, 120, 620, 120))
    o.append(A(tag, 145, 120, 145, 134, sw=1.0))
    o.append(_line(480, 55, 480, 179))
    o.append(_line(480, 179, 560, 179, sw=1.0))
    o.append(_blk(565, 238, 70, 34, "1 min", size=9))
    for px in (580, 592, 604, 616, 628):
        o.append(_line(px, 226, px, 220, sw=0.9))
    o.append(_line(600, 238, 600, 202))
    o.append(_line(600, 202, 560, 195, sw=1.0))
    # inverter from the last latch
    o.append(_line(558, 227, 586, 227, sw=1.0))
    o.append(_poly([(586, 217), (586, 237), (604, 227)], fill="#ffffff", sw=1.0))
    o.append(_circle(607, 227, 3, fill="#ffffff", sw=1.0))
    o.append(_line(610, 227, 630, 227, sw=1.0))
    return _caption("".join(o), 400,
                    "Hình 13.3 · Sơ đồ mạch của bộ đếm vòng quay.",
                    "Figure 13.3 · Circuit schematic of a revolution counter.",
                    "Nguồn sáng và photodetector đặt đối diện qua đĩa có lỗ; tín hiệu qua Schmitt "
                    "trigger và bộ đếm, gồm ba tầng 7490, 7475, 7447 với màn hình bảy đoạn và cổng AND "
                    "có đồng hồ 1 min.",
                    "Light source and photodetector face a disc with a hole; the signal passes a "
                    "Schmitt trigger and counter with three 7490, 7475 and 7447 stages, seven-segment "
                    "displays, and an AND gate with a 1 min clock.")


# ------------------------------------------------------------------ 13.4
@_reg
def fig_f1304():
    tag = "f1304"
    o = [_defs_for(tag)]
    o.append(_rect(120, 50, 250, 38, fill="#eef3fb"))
    for cx in (185, 315):
        o.append(_circle(cx, 50, 15, fill="#ffffff"))
        o.append(_line(cx - 7, 50, cx + 7, 50, sw=0.9))
        o.append(A(tag, cx + 6, 45, cx - 6, 55, sw=0.9, color=BLUE))
        o.append(_line(cx, 66, cx, 105, dash="4 4", color=GREY))
    o.append(T(212, 40, "Roller", 9, anchor="end"))
    o.append(_line(185, 30, 185, 38, sw=0.9))
    o.append(_line(315, 30, 315, 38, sw=0.9))
    o.append(A(tag, 315, 34, 191, 34, sw=1.0, color=BLUE))
    o.append(T(250, 24, "d", 11))
    o.append(A(tag, 385, 69, 460, 69, sw=1.2, color=BLUE))
    o.append(T(422, 52, "Velocity, V", 10))
    o.append(_blk(150, 105, 70, 32, "Photodetector", size=7.5))
    o.append(_blk(280, 105, 70, 32, "Photodetector", size=7.5))
    o.append(_line(185, 137, 185, 175, sw=1.0))
    o.append(T(177, 160, "x(t)", 9, anchor="end"))
    o.append(_line(315, 137, 315, 314, sw=1.0))
    o.append(T(325, 160, "y(t)", 9, anchor="start"))
    o.append(_blk(130, 175, 110, 40, "Variable\ndelay", size=9))
    o.append(_line(240, 195, 260, 195, sw=1.0))
    o.append(_line(260, 195, 260, 295, sw=1.0))
    o.append(_blk(200, 295, 120, 38, "Correlator", size=9))
    o.append(A(tag, 260, 333, 260, 350, sw=1.0))
    o.append(T(260, 366, "RXY(t)", 10))
    # cross-correlation plot
    o.append(A(tag, 410, 300, 620, 300, sw=1.1))
    o.append(A(tag, 410, 300, 410, 118, sw=1.1))
    o.append(_path("M 415 270 L 440 270 C 465 270 480 145 505 140 "
                   "C 530 145 540 270 565 270 L 590 270", sw=1.6, color=BLUE))
    o.append(_line(505, 140, 505, 300, dash="4 4", color=GREY))
    o.append(T(470, 110, "RXY(t)", 10))
    o.append(_line(410, 312, 505, 312, sw=0.9))
    o.append(A(tag, 505, 312, 415, 312, sw=1.0, color=BLUE))
    o.append(T(457, 330, "τd", 10))
    o.append(T(625, 310, "τ", 11, anchor="start"))
    return _caption("".join(o), 380,
                    "Hình 13.4 · Sơ đồ đo vận tốc dải thép chuyển động trong lò cán nóng.",
                    "Figure 13.4 · Scheme for measurement of velocity rolling strip in hot rolling mill.",
                    "Dải thép chuyển động qua hai con lăn và hai photodetector cách nhau d; tín hiệu "
                    "x(t), y(t) qua bộ trễ biến đổi và bộ tương quan cho đồ thị RXY(t) với đỉnh tại τd.",
                    "A moving strip passes two rollers and two photodetectors separated by d; signals "
                    "x(t) and y(t) feed a variable delay and correlator giving an RXY(t) plot with a "
                    "peak at tau d.")


# ------------------------------------------------------------------ 13.5
@_reg
def fig_f1305():
    tag = "f1305"
    o = [_defs_for(tag)]
    xf, ycb, yax = 180, 175, 235
    o.append(_line(xf, 110, xf, 300))
    o.append(_line(xf, 110, 620, 110))
    o.append(_line(xf, ycb, 620, ycb))
    o.append(_line(xf, 300, 620, 300))
    o.append(_line(110, yax, 620, yax, dash="5 4", color=GREY))
    o.append(T(160, 138, "External", 9, anchor="end"))
    o.append(T(160, 152, "medium", 9, anchor="end"))
    o.append(T(160, 166, "(r.i. = n0)", 9, anchor="end"))
    o.append(_poly([(115, 285), (xf, yax)], sw=1.6, color=BLUE))
    o.append(T(150, 250, "α0", 10))
    o.append(_poly([(xf, yax), (330, ycb)], sw=1.6, color=BLUE))
    o.append(T(222, 222, "α1", 10))
    o.append(_line(330, 140, 330, 212, dash="4 4", color=GREY))
    o.append(_poly([(330, ycb), (470, 235)], sw=1.6, color=BLUE))
    o.append(T(348, 198, "β1", 10))
    o.append(_poly([(330, ycb), (470, 140)], sw=1.6, color=BLUE))
    o.append(T(350, 158, "β2", 10))
    o.append(A(tag, 485, 145, 473, 141, sw=1.0, color=INK))
    o.append(T(492, 149, "Cladding (r.i. = n2)", 9, anchor="start"))
    o.append(A(tag, 485, 236, 473, 235, sw=1.0, color=INK))
    o.append(T(492, 240, "Core (r.i. = n1)", 9, anchor="start"))
    return _caption("".join(o), 340,
                    "Hình 13.5 · Truyền ánh sáng qua sợi quang.",
                    "Figure 13.5 · Transmission of light through fibre.",
                    "Tia sáng đi từ môi trường ngoài n0 vào lõi n1, khúc xạ tại góc α0, α1 rồi "
                    "phản xạ và khúc xạ tại ranh giới vỏ bọc n2 với các góc β1, β2.",
                    "A ray enters from external medium n0 into core n1 with angles alpha 0 and "
                    "alpha 1, then reflects and refracts at the cladding n2 boundary with angles "
                    "beta 1 and beta 2.")


# ------------------------------------------------------------------ 13.6
@_reg
def fig_f1306():
    tag = "f1306"
    o = [_defs_for(tag)]
    o.append(_path("M 60 150 Q 70 136 80 150 T 100 150 T 120 150 T 140 150",
                   sw=1.4, color=BLUE))
    o.append(_blk(150, 125, 100, 50, "Transmitter", size=10))
    o.append(A(tag, 250, 150, 300, 150, sw=1.3))
    o.append(_line(300, 138, 470, 138, sw=1.5, color=BLUE))
    o.append(_line(300, 162, 470, 162, sw=1.5, color=BLUE))
    o.append(T(385, 188, "Fiber optic cable", 10))
    o.append(A(tag, 470, 150, 520, 150, sw=1.3))
    o.append(_blk(520, 125, 100, 50, "Receiver", size=10))
    o.append(_path("M 620 150 Q 630 136 640 150 T 660 150", sw=1.4, color=BLUE))
    return _caption("".join(o), 300,
                    "Hình 13.6 · Cáp, bộ phát và bộ thu.",
                    "Figure 13.6 · Cables, transmitter, and receiver.",
                    "Bộ phát phát ánh sáng vào cáp sợi quang dẫn đến bộ thu; các nhãn Transmitter, "
                    "Fiber optic cable và Receiver được giữ theo bản in.",
                    "A transmitter launches light into a fiber optic cable leading to a receiver; "
                    "the printed labels Transmitter, Fiber optic cable and Receiver are retained.")


# ------------------------------------------------------------------ 13.7
@_reg
def fig_f1307():
    tag = "f1307"
    o = [_defs_for(tag)]
    o.append(_circle(250, 160, 115, fill="url(#%s_h6)" % tag, sw=1.4))
    o.append(_circle(250, 160, 68, fill="url(#%s_h7)" % tag, sw=1.4))
    o.append(A(tag, 445, 122, 344, 111, sw=1.0, color=INK))
    o.append(T(452, 126, "Outer cladding", 10, anchor="start"))
    o.append(A(tag, 445, 207, 305, 190, sw=1.0, color=INK))
    o.append(T(452, 211, "Inner core", 10, anchor="start"))
    return _caption("".join(o), 320,
                    "Hình 13.7 · Mặt cắt ngang của cáp sợi quang.",
                    "Figure 13.7 · Cross-section of fibre optic cable.",
                    "Mặt cắt ngang gồm lõi trong được vỏ bọc bao quanh; hai mũi tên chỉ Outer cladding "
                    "và Inner core.",
                    "Cross-section showing the inner core surrounded by outer cladding; two arrows "
                    "identify the Outer cladding and Inner core.")


# ------------------------------------------------------------------ 13.8
@_reg
def fig_f1308():
    tag = "f1308"
    o = [_defs_for(tag)]
    o.append(A(tag, 110, 300, 618, 300, sw=1.2, color=INK))
    o.append(A(tag, 110, 300, 110, 88, sw=1.2, color=INK))
    o.append(_path("M 128 300 C 155 300 185 145 245 142 L 395 142 "
                   "C 445 145 470 300 525 300", sw=1.7, color=BLUE))
    o.append(_path("M 225 300 C 250 300 275 210 300 175 C 320 145 360 145 380 175 "
                   "C 405 210 430 300 455 300", sw=1.7, color=BLUE))
    o.append(_path("M 312 300 C 318 300 322 258 330 253 C 336 248 344 248 350 253 "
                   "C 358 258 362 300 368 300", sw=1.7, color=BLUE))
    o.append(T(112, 84, "Coupled power", 10, anchor="start"))
    o.append(T(610, 326, "Misalignment", 10, anchor="end"))
    o.append(A(tag, 445, 145, 404, 145, sw=1.0, color=INK))
    o.append(T(452, 149, "Fibre diameter > light beam diameter", 9, anchor="start"))
    o.append(A(tag, 445, 205, 403, 205, sw=1.0, color=INK))
    o.append(T(452, 209, "Fibre diameter = light beam diameter", 9, anchor="start"))
    o.append(A(tag, 400, 262, 368, 262, sw=1.0, color=INK))
    o.append(T(407, 266, "Fibre diameter < light beam diameter", 9, anchor="start"))
    return _caption("".join(o), 360,
                    "Hình 13.8 · Ảnh hưởng của căn chỉnh bộ phát đến công suất ánh sáng truyền qua.",
                    "Figure 13.8 · Effect of transmitter alignment on light power transmitted.",
                    "Ba đường cong công suất ghép nối theo độ lệch trục ứng với đường kính sợi lớn hơn, "
                    "bằng và nhỏ hơn đường kính chùm sáng.",
                    "Three curves of coupled power against misalignment for fibre diameter greater "
                    "than, equal to and less than the light beam diameter.")
