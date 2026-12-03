# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 3, Strain, Load, and Torque Measurement.

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua
(Wiley India, 2011), PDF pp.39-58 / printed pp.19-38. Fourteen printed
figures, including the chapter appendix bridge, are redrawn as clean
inline SVG. Diagram labels stay in English; captions and aria text are
bilingual.
"""
import math
import os
import re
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


def _zig(cx, cy, angle, length=34, amp=5, n=6, color=INK):
    """Zigzag resistor centred on (cx, cy) at `angle` degrees."""
    a = math.radians(angle)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    pts = []
    for i in range(n + 1):
        u = -length / 2.0 + length * i / float(n)
        off = 0 if i in (0, n) else (amp if i % 2 else -amp)
        pts.append((cx + u * dx + off * px, cy + u * dy + off * py))
    return _poly(pts, sw=1.3, color=color)


def _battery(cx, cy, tag):
    return (_line(cx - 26, cy, cx - 7, cy, sw=1.2)
            + _line(cx - 7, cy - 9, cx - 7, cy + 9, sw=1.5)
            + _line(cx + 7, cy - 6, cx + 7, cy + 6, sw=1.5)
            + _line(cx + 7, cy, cx + 26, cy, sw=1.2))


def _bridge(cx, cy, r, labels, tag, color=INK, show_arrows=False):
    """Diamond bridge with four resistor labels and a centre output."""
    top = (cx, cy - r)
    right = (cx + r, cy)
    bottom = (cx, cy + r)
    left = (cx - r, cy)
    o = [_poly([top, right, bottom, left, top], fill="none", sw=1.2)]
    z = r * 0.42
    o.append(_zig(cx + z, cy - z, -45, length=r * 0.72, color=color))
    o.append(_zig(cx + z, cy + z, 45, length=r * 0.72, color=color))
    o.append(_zig(cx - z, cy + z, -45, length=r * 0.72, color=color))
    o.append(_zig(cx - z, cy - z, 45, length=r * 0.72, color=color))
    o.append(_line(cx, cy - r, cx, cy - 16, sw=1.0, color=GREY))
    o.append(_line(cx, cy + 16, cx, cy + r, sw=1.0, color=GREY))
    o.append(_circle(cx, cy, 13, fill="#fff"))
    o.append(T(cx, cy + 3, "e" + "\u2092", 9))
    for (x, y, lab) in labels:
        o.append(T(x, y, lab, 8))
    if show_arrows:
        o.append(A(tag, cx - r - 18, cy - r + 14, cx - r + 4, cy - r - 8,
                   sw=1.0, color=GREY))
        o.append(T(cx - r - 30, cy - r + 2, "I" + "\u2081", 8, color=GREY))
        o.append(A(tag, cx + r - 4, cy - r - 8, cx + r + 18, cy - r + 14,
                   sw=1.0, color=GREY))
        o.append(T(cx + r + 28, cy - r + 2, "I" + "\u2082", 8, color=GREY))
        o.append(A(tag, cx + r - 4, cy + r + 8, cx + r + 18, cy + r - 14,
                   sw=1.0, color=GREY))
        o.append(T(cx + r + 28, cy + r - 4, "I" + "\u2083", 8, color=GREY))
        o.append(A(tag, cx - r + 4, cy + r + 8, cx - r - 18, cy + r - 14,
                   sw=1.0, color=GREY))
        o.append(T(cx - r - 30, cy + r - 4, "I" + "\u2084", 8, color=GREY))
    o.append(_line(left[0], left[1], left[0], cy + r + 42, sw=1.2))
    o.append(_line(right[0], right[1], right[0], cy + r + 42, sw=1.2))
    o.append(_battery(cx, cy + r + 42, tag))
    o.append(T(cx, cy + r + 68, "E" + "\u2091\u2093", 9))
    return "".join(o)


@_reg
def fig_f0301():
    """Figure 3.1: bonded metal foil gauge."""
    tag = "f0301"
    o = [_defs_for(tag)]
    o.append(_rect(150, 60, 380, 250, fill="#fbfaf7"))
    x0, y0 = 205, 100
    for k in range(3):
        x = x0 + k * 110
        o.append(_poly([(x, y0), (x + 58, y0), (x + 58, y0 + 110),
                        (x + 20, y0 + 110), (x + 20, y0 + 32),
                        (x + 38, y0 + 32), (x + 38, y0 + 82),
                        (x + 58, y0 + 82)], sw=0))
        o.append(_rect(x, y0, 58, 110, fill="#2a2a2a", sw=0.8))
        o.append(_rect(x + 14, y0 + 12, 30, 86, fill="#fbfaf7", sw=0))
        o.append(_rect(x + 20, y0 + 96, 18, 14, fill="#2a2a2a", sw=0))
    o.append(A(tag, 570, 145, 475, 145, sw=1.0, color=GREY))
    o.append(T(576, 136, "Bonded metal foil", 8, anchor="start"))
    o.append(T(576, 152, "strain gauge", 8, anchor="start"))
    o.append(A(tag, 570, 255, 480, 255, sw=1.0, color=GREY))
    o.append(T(576, 246, "Backing material", 8, anchor="start"))
    return _fig(
        svg(680, 350, "".join(o),
            esc("Photo-etched metal foil strain gauge bonded to a backing "
                "material with thick end turns")),
        "Hình 3.1: Cảm biến biến dạng lá kim loại dán",
        "Figure 3.1: Bonded metal foil gauge",
        "Màng kim loại khắc eto thành nhiều đoạn song song đặt trên nền dán; nhãn chỉ lớp lá kim loại và vật liệu nền.",
        "Photo-etched metal foil pattern with thick end turns on a backing layer, with labels for the foil gauge and backing material")


@_reg
def fig_f0302():
    """Figure 3.2: strain gauge temperature compensation circuit."""
    tag = "f0302"
    o = [_defs_for(tag)]
    o.append(_bridge(340, 185, 105,
                     [(255, 105, "Active"), (255, 122, "gauge"),
                      (425, 105, "Fixed"), (425, 122, "resistor"),
                      (250, 245, "Dummy"), (250, 262, "gauge"),
                      (430, 245, "Fixed"), (430, 262, "resistor")], tag))
    return _fig(
        svg(680, 380, "".join(o),
            esc("Temperature-compensated bridge with one active gauge, one "
                "dummy gauge and two fixed resistors")),
        "Hình 3.2: Mạch bù nhiệt độ cho cảm biến biến dạng",
        "Figure 3.2: Strain gauge temperature compensation circuit",
        "Cầu Wheatstone có một cảm biến chủ động, một cảm biến giả không chịu ứng suất và hai điện trở cố định, với nguồn Eex và đầu ra eo.",
        "Wheatstone bridge with one active gauge, one unstressed dummy gauge and two fixed resistors, with excitation Eex and output e_o")


@_reg
def fig_f0303():
    """Figure 3.3: Wheatstone bridge used in a load cell."""
    tag = "f0303"
    o = [_defs_for(tag)]
    o.append(_bridge(340, 185, 110,
                     [(255, 105, "R" + "\u2081"), (425, 105, "R" + "\u2082"),
                      (255, 285, "R" + "\u2084"), (425, 285, "R" + "\u2083")], tag))
    return _fig(
        svg(680, 380, "".join(o),
            esc("Wheatstone bridge with resistors R1, R2, R3, R4 and "
                "excitation Eex")),
        "Hình 3.3: Cầu Wheatstone",
        "Figure 3.3: Wheatstone bridge",
        "Cầu bốn nhánh R1, R2, R3, R4 có nguồn kích thích Eex và điện áp ra eo ở giữa.",
        "Four-arm bridge with R1, R2, R3, R4, excitation Eex and centre output e_o")


@_reg
def fig_f0304():
    """Figure 3.4: column type load cell."""
    tag = "f0304"
    o = [_defs_for(tag)]
    o.append(_poly([(120, 130), (265, 100), (265, 250), (120, 285)],
                   fill="#eef3fb", close=True))
    o.append(_poly([(265, 100), (345, 135), (345, 275), (265, 250)],
                   fill="#f6e6c8", close=True))
    o.append(_poly([(120, 285), (265, 250), (345, 275), (200, 315)],
                   fill="#fbfaf7", close=True))
    for x, y in ((175, 185), (298, 175)):
        o.append(_poly([(x, y), (x + 30, y), (x + 30, y + 12),
                        (x + 8, y + 12), (x + 8, y + 30), (x + 30, y + 30),
                        (x + 30, y + 42), (x, y + 42)], sw=2.0, color=BLUE))
    o.append(T(175, 245, "Strain", 8))
    o.append(T(175, 258, "gauge 1", 8))
    o.append(T(300, 235, "Strain", 8))
    o.append(T(300, 248, "gauge 2", 8))
    o.append(A(tag, 190, 122, 190, 72, sw=1.3))
    o.append(T(190, 62, "P", 11))
    o.append(A(tag, 190, 300, 190, 340, sw=1.3))
    o.append(_bridge(500, 205, 95,
                     [(425, 140, "1 Axial"), (570, 140, "2 Transverse"),
                      (425, 275, "4 Transverse"), (570, 275, "3 Axial")], tag))
    return _fig(
        svg(680, 400, "".join(o),
            esc("Column load cell with axial and transverse gauges connected "
                "as a four-active-arm bridge")),
        "Hình 3.4: Cảm biến tải dạng cột",
        "Figure 3.4: Column type load cell",
        "Cột chịu tải P có cảm biến 1 và 3 dọc trục, cảm biến 2 và 4 ngang, tất cả bố trí trong cầu đo bốn nhánh.",
        "Column under load P with gauges 1 and 3 axial and gauges 2 and 4 transverse, all connected in a four-arm bridge")


@_reg
def fig_f0305():
    """Figure 3.5: modified bridge with extra temperature compensation."""
    tag = "f0305"
    o = [_defs_for(tag)]
    o.append(_bridge(370, 185, 100,
                     [(290, 112, "R" + "\u2081"), (450, 112, "R" + "\u2082"),
                      (290, 262, "R" + "\u2084"), (450, 262, "R" + "\u2083")], tag))
    for y, lab in ((105, "R" + "\u2093"), (175, "R" + "\u2095"),
                   (245, "R" + "\u2096")):
        o.append(_zig(155, y, 90, length=44, color=GREEN))
        o.append(T(115, y + 3, lab, 9, color=GREEN))
    o.append(_line(155, 60, 155, 83, sw=1.2))
    o.append(_line(155, 127, 155, 153, sw=1.2))
    o.append(_line(155, 197, 155, 223, sw=1.2))
    o.append(_line(155, 267, 155, 327, sw=1.2))
    o.append(_line(155, 327, 370, 327, sw=1.2))
    return _fig(
        svg(680, 400, "".join(o),
            esc("Modified Wheatstone bridge with temperature-sensitive Rx "
                "and Ry and sensitivity resistor Rz")),
        "Hình 3.5: Cầu Wheatstone cải tiến để bù nhiệt bổ sung",
        "Figure 3.5: Modified Wheatstone bridge for additional temperature compensation",
        "Cầu Wheatstone có các điện trở bổ sung Rx, Ry nhạy nhiệt và Rz không nhạy nhiệt để hiệu chỉnh hệ số nhiệt và độ nhạy.",
        "Wheatstone bridge with temperature-sensitive Rx and Ry plus non-temperature-sensitive Rz for thermal and sensitivity adjustment")


@_reg
def fig_f0306():
    """Figure 3.6: cantilever beam type load cell."""
    tag = "f0306"
    o = [_defs_for(tag)]
    o.append(_poly([(120, 110), (120, 300), (180, 280), (180, 135)],
                   fill="none", color=GREY))
    for y in range(130, 290, 18):
        o.append(_line(120, y, 178, y - 9, sw=0.8, color=GREY))
    o.append(_poly([(175, 135), (540, 165), (540, 255), (175, 285)],
                   fill="#eef3fb", close=True))
    for x, y in ((260, 190), (385, 210)):
        o.append(_poly([(x, y), (x + 52, y + 4), (x + 52, y + 14),
                        (x + 10, y + 12), (x + 10, y + 28),
                        (x + 52, y + 30), (x + 52, y + 40), (x, y + 36)],
                       sw=2.0, color=BLUE))
    o.append(T(285, 180, "1", 9))
    o.append(T(410, 200, "3", 9))
    o.append(A(tag, 520, 110, 520, 170, sw=1.4))
    o.append(T(520, 98, "P", 11))
    o.append(_line(300, 140, 490, 158, sw=0.9, color=GREY, dash="4 3"))
    o.append(A(tag, 400, 150, 300, 140, sw=1.0, color=GREY))
    o.append(A(tag, 400, 150, 490, 158, sw=1.0, color=GREY))
    o.append(T(400, 135, "x", 9))
    o.append(T(560, 215, "h", 9))
    o.append(T(360, 300, "w", 9))
    return _fig(
        svg(680, 350, "".join(o),
            esc("Cantilever beam with axial gauges 1 and 3, load P at free "
                "end and dimensions x, w and h")),
        "Hình 3.6: Cảm biến tải dạng dầm công xôn",
        "Figure 3.6: Cantilever beam type load cell",
        "Dầm công xôn có cảm biến 1 và 3 dọc trục, tải P ở đầu tự do và các kích thước x, w, h như nguyên bản.",
        "Cantilever beam with axial gauges 1 and 3, load P at the free end and printed dimensions x, w and h")


@_reg
def fig_f0307():
    """Figure 3.7: cantilever bridge (printed caption spelling kept)."""
    tag = "f0307"
    o = [_defs_for(tag)]
    o.append(_bridge(340, 185, 110,
                     [(245, 108, "Strain gauge 1"), (420, 108, "Strain gauge 2"),
                      (245, 280, "Strain gauge 4"), (420, 280, "Strain gauge 3")], tag))
    o.append(T(245, 124, "(R" + "\u2081" + ")", 7.5))
    o.append(T(420, 124, "(R" + "\u2082" + ")", 7.5))
    o.append(T(245, 296, "(R" + "\u2084" + ")", 7.5))
    o.append(T(420, 296, "(R" + "\u2083" + ")", 7.5))
    return _fig(
        svg(680, 390, "".join(o),
            esc("Bridge for cantilever load cell with four labelled strain "
                "gauges")),
        "Hình 3.7: Cầu Wheatstone của dầm công xôn",
        "Figure 3.7: Wheastone bridge",
        "Cầu đo của dầm công xôn với bốn cảm biến R1 đến R4; giữ nguyên cách viết `Wheastone` của nguyên bản.",
        "Cantilever bridge with four strain gauges R1 to R4; the printed spelling Wheastone is retained")


@_reg
def fig_f03a1():
    """Figure 3A.1: appendix balanced bridge with nodes and currents."""
    tag = "f03a1"
    o = [_defs_for(tag)]
    o.append(_bridge(340, 190, 115,
                     [(255, 112, "R" + "\u2081"), (425, 112, "R" + "\u2082"),
                      (255, 275, "R" + "\u2084"), (425, 275, "R" + "\u2083")],
                     tag, show_arrows=True))
    for x, y, lab in ((225, 190, "a"), (340, 65, "b"),
                      (455, 190, "c"), (340, 315, "d")):
        o.append(T(x, y, lab, 10, color=GREY))
    return _fig(
        svg(680, 430, "".join(o),
            esc("Appendix Wheatstone bridge with nodes a b c d, branch "
                "currents and detector output")),
        "Hình 3A.1: Cầu Wheatstone trong phụ lục",
        "Figure 3A.1: Wheatstone bridge",
        "Cầu Wheatstone trong phụ lục có các nút a, b, c, d, dòng I1 đến I4 và đầu ra eo tại đầu dò.",
        "Appendix Wheatstone bridge with nodes a, b, c, d, currents I1 to I4 and detector output e_o")


@_reg
def fig_f0308():
    """Figure 3.8: cradled shaft bearing reaction force."""
    tag = "f0308"
    o = [_defs_for(tag)]
    o.append(_rect(95, 95, 115, 62, fill="#eef3fb"))
    o.append(T(152, 130, "Absorber", 9))
    o.append(_line(210, 128, 430, 128, sw=9, color=GREY))
    o.append(_rect(390, 108, 58, 40, fill="#f6e6c8"))
    o.append(T(419, 132, "Source", 8))
    o.append(_circle(470, 128, 34, fill="#fff"))
    o.append(T(470, 132, "Cradle", 8))
    o.append(_line(470, 162, 400, 255, sw=7, color=GREY))
    o.append(A(tag, 400, 255, 400, 305, sw=1.5))
    o.append(T(400, 320, "F", 11))
    o.append(_line(405, 185, 500, 145, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(405, 270, 500, 230, sw=0.9, color=GREY, dash="4 3"))
    o.append(T(500, 205, "L", 11))
    return _fig(
        svg(680, 350, "".join(o),
            esc("Cradled shaft bearing with source, absorber, reaction force "
                "F and arm length L")),
        "Hình 3.8: Đo lực phản ứng tại gối đỡ trục",
        "Figure 3.8: Measurement of reaction force is cradled shaft bearing",
        "Trục có nguồn và bộ hấp thụ, một đầu gối được đặt trên bệ nâng; lực phản ứng F tác dụng với cánh tay đòn L.",
        "Shaft with source and absorber; one bearing is cradled with reaction force F and arm length L")


@_reg
def fig_f0309():
    """Figure 3.9: Prony brake."""
    tag = "f0309"
    o = [_defs_for(tag)]
    o.append(_line(210, 80, 210, 120, sw=1.4, color=GREY))
    for y in (85, 100, 115):
        o.append(_zig(210, y, 0, length=34, amp=5, color=GREY))
    o.append(_line(210, 120, 210, 185, sw=1.4))
    o.append(_circle(335, 205, 92, fill="#fff"))
    o.append(_circle(335, 205, 72, fill="none"))
    o.append(_circle(335, 205, 18, fill="#eef3fb"))
    o.append(T(430, 180, "Rotating brake drum", 8, anchor="start"))
    o.append(T(165, 105, "Spring balance", 8, anchor="end"))
    o.append(_rect(190, 300, 46, 34, fill="#f6e6c8"))
    o.append(T(213, 350, "Mass (m)", 8))
    return _fig(
        svg(680, 380, "".join(o),
            esc("Prony brake with spring balance, rope and rotating brake "
                "drum carrying mass m")),
        "Hình 3.9: Phanh Prony",
        "Figure 3.9: Prony brake",
        "Vòng dây quanh trống phanh quay, một đầu nối cân lò xo và đầu kia treo khối lượng m.",
        "Rope around a rotating brake drum with one end on a spring balance and the other carrying mass m")


@_reg
def fig_f0310():
    """Figure 3.10: torque cell with four strain gauges."""
    tag = "f0310"
    o = [_defs_for(tag)]
    o.append(_rect(130, 130, 420, 140, fill="#eef3fb"))
    o.append(_ellipse(130, 200, 18, 70, fill="#fff"))
    o.append(_ellipse(550, 200, 18, 70, fill="#fff"))
    for x, y, lab in ((245, 165, "1"), (245, 235, "2"),
                      (435, 165, "3"), (435, 235, "4")):
        o.append(_rect(x - 28, y - 12, 56, 24, fill="#fff"))
        o.append(_zig(x, y, 45 if lab in ("1", "3") else -45,
                      length=34, color=BLUE))
        o.append(T(x, y + 4, lab, 9))
    o.append(_line(150, 200, 530, 200, sw=0.8, color=GREY, dash="4 3"))
    o.append(T(360, 116, "45°", 8))
    o.append(T(360, 282, "45°", 8))
    o.append(A(tag, 95, 165, 122, 165, sw=1.2))
    o.append(A(tag, 585, 235, 558, 235, sw=1.2))
    o.append(T(88, 158, "T", 11))
    o.append(T(592, 250, "T", 11))
    return _fig(
        svg(680, 340, "".join(o),
            esc("Cylindrical torque shaft with four gauges on two "
                "perpendicular 45 degree helices")),
        "Hình 3.10: Cảm biến mô-men có bốn cảm biến biến dạng",
        "Figure 3.10: The torque cell with four strain gauges installed on it",
        "Trục tròn có bốn cảm biến 1 đến 4 đặt trên hai đường xoắn 45° vuông góc, chịu mô-men T.",
        "Circular shaft with gauges 1 to 4 on two perpendicular 45 degree helices under torque T")


@_reg
def fig_f0311():
    """Figure 3.11: torque-cell bridge."""
    tag = "f0311"
    o = [_defs_for(tag)]
    o.append(_bridge(340, 185, 110,
                     [(255, 108, "R" + "\u2081"), (425, 108, "R" + "\u2082"),
                      (255, 278, "R" + "\u2084"), (425, 278, "R" + "\u2083")], tag))
    return _fig(
        svg(680, 380, "".join(o),
            esc("Wheatstone bridge connecting the four torque-cell strain "
                "gauges")),
        "Hình 3.11: Cầu đo của cảm biến mô-men",
        "Figure 3.11: Strain gauges as connected in a Wheatstone bridge",
        "Bốn cảm biến biến dạng của trục được nối thành cầu Wheatstone R1 đến R4 với nguồn Eex và đầu ra eo.",
        "Four torque-shaft strain gauges connected as a Wheatstone bridge R1 to R4 with excitation Eex and output e_o")


@_reg
def fig_f0312():
    """Figure 3.12: slip-ring data transmission."""
    tag = "f0312"
    o = [_defs_for(tag)]
    o.append(_bridge(215, 165, 88,
                     [(157, 104, "1"), (270, 104, "2"),
                      (157, 230, "4"), (270, 230, "3")], tag))
    for i, (y, lab) in enumerate(((105, "e" + "\u2092"),
                                  (165, "e" + "\u2092"),
                                  (225, "E" + "\u2091\u2093"),
                                  (285, "E" + "\u2091\u2093"))):
        o.append(_line(303, y, 385, y, sw=1.2))
        o.append(_circle(405, y, 9, fill="#fff"))
        o.append(_line(414, y, 445, y, sw=1.2))
        o.append(_circle(465, y, 5, fill="#fff"))
        o.append(_line(470, y, 525, y, sw=1.2))
        o.append(T(535, y + 3, lab, 9, anchor="start"))
    o.append(T(405, 78, "1 2 3 4", 8))
    return _fig(
        svg(680, 340, "".join(o),
            esc("Slip-ring assembly with four rings carrying bridge output "
                "and excitation")),
        "Hình 3.12: Phương pháp vòng trượt",
        "Figure 3.12: Slip ring method",
        "Cầu đo quay được nối qua bốn vòng trượt và chổi than để truyền hai đầu ra eo và nguồn kích thích Eex.",
        "Rotating bridge connected through four slip rings and brushes to carry two e_o outputs and two E_ex excitation lines")


@_reg
def fig_f0313():
    """Figure 3.13: problem 1 steel bar with gauge."""
    tag = "f0313"
    o = [_defs_for(tag)]
    o.append(_poly([(190, 145), (500, 145), (500, 225), (190, 225)],
                   fill="#eef3fb", close=True))
    o.append(_poly([(500, 145), (535, 165), (535, 245), (500, 225)],
                   fill="#f6e6c8", close=True))
    for x in (285, 350):
        o.append(_poly([(x, 175), (x + 45, 175), (x + 45, 187),
                        (x + 10, 187), (x + 10, 199), (x + 45, 199),
                        (x + 45, 211), (x, 211)], sw=2.0, color=BLUE))
    o.append(A(tag, 185, 185, 110, 185, sw=1.4))
    o.append(A(tag, 535, 205, 610, 205, sw=1.4))
    return _fig(
        svg(680, 310, "".join(o),
            esc("Rectangular steel bar with a strain gauge under tensile "
                "force for Problem 1")),
        "Hình 3.13: Thanh thép trong bài toán 1",
        "Figure 3.13: Problem 1",
        "Thanh thép tiết diện chữ nhật có cảm biến biến dạng dán trên mặt, chịu lực kéo ở hai đầu.",
        "Rectangular steel bar with a bonded strain gauge under tensile force at both ends")
