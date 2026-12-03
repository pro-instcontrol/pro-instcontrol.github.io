# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 7, figures 7.20-7.37."""
from fiifig07_common import (make_registry, esc, T, _defs_for, A, _res, _bat,
                             _coil, _cap_across, _cap_series, _opamp, _axes,
                             _caption, _rect, _line, _circle, _ellipse, _poly,
                             _path, svg, BLUE, GREEN, GREY, INK, RED)

FIGS, _reg = make_registry("b")

import math

HATCH = "url(#b_h6)"
WATER = "#eef3fb"


def _blk(x, y, w, h, label, size=9, fill="#eef3fb", color=INK):
    """Labelled rectangular block; '|' starts a new line."""
    o = [_rect(x, y, w, h, fill=fill, sw=1.2)]
    lines = label.split("|")
    for i, ln in enumerate(lines):
        yy = y + h / 2.0 + (i - (len(lines) - 1) / 2.0) * (size + 3) + size * 0.35
        o.append(T(x + w / 2.0, yy, ln, size, color=color))
    return "".join(o)


def _sum(cx, cy, r=12, sign="+"):
    return _circle(cx, cy, r, fill="#fff", sw=1.3) + T(cx, cy + 4, sign, 12)


def _cell(cx, cy, vertical=True):
    """Battery cell with a long and a short plate."""
    if vertical:
        return (_line(cx, cy - 22, cx, cy - 7)
                + _line(cx - 10, cy - 7, cx + 10, cy - 7, sw=1.7)
                + _line(cx - 5, cy + 2, cx + 5, cy + 2, sw=1.7)
                + _line(cx, cy + 2, cx, cy + 22))
    return (_line(cx - 22, cy, cx - 7, cy)
            + _line(cx - 7, cy - 10, cx - 7, cy + 10, sw=1.7)
            + _line(cx + 2, cy - 5, cx + 2, cy + 5, sw=1.7)
            + _line(cx + 2, cy, cx + 22, cy))


def _wedge(cx, cy, w=40, h=36, direction="down"):
    """Piezoelectric crystal wedge, apex towards the pipe."""
    if direction == "down":
        pts = [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2),
               (cx + w / 2 - 6, cy + h / 2), (cx - w / 2 + 6, cy + h / 2)]
    else:
        pts = [(cx - w / 2, cy + h / 2), (cx + w / 2, cy + h / 2),
               (cx + w / 2 - 6, cy - h / 2), (cx - w / 2 + 6, cy - h / 2)]
    return _poly(pts, fill="#eef3fb", sw=1.3, close=True)


# --------------------------------------------------------------- 7.20
@_reg
def fig_f0720():
    h = 340
    o = [_defs_for("b")]
    o.append(_rect(60, 280, 560, 12, fill=HATCH, sw=0.9))
    o.append(_line(60, 280, 620, 280, sw=1.6))
    # Upstream and downstream water bodies.
    o.append(_poly([(60, 120), (326, 120), (326, 280), (60, 280)],
                   fill=WATER, sw=0, close=True))
    o.append(_line(60, 120, 326, 120, sw=1.8, color=BLUE))
    o.append(_poly([(394, 250), (620, 250), (620, 280), (394, 280)],
                   fill=WATER, sw=0, close=True))
    o.append(_line(394, 250, 620, 250, sw=1.8, color=BLUE))
    # Sharp-crested rectangular weir plate and falling nappe.
    o.append(_rect(326, 180, 10, 100, fill="#fff", sw=1.5))
    o.append(_line(325, 180, 337, 180, sw=2.2))
    o.append(_path("M336 182 C360 188 380 210 394 250 L380 250 "
                   "C368 214 352 194 336 190 Z", fill=WATER, sw=1.2))
    o.append(_path("M336 182 C360 188 380 210 394 250", color=BLUE, sw=1.5))
    o.append(_path("M336 190 C352 194 368 214 380 250", color=BLUE, sw=1.2))
    # Head H above the crest.
    o.append(_line(200, 120, 200, 180, sw=0.9, dash="4 3", color=GREY))
    o.append(A("b", 226, 120, 226, 180, sw=1.2))
    o.append(_line(218, 120, 234, 120, sw=1.0))
    o.append(_line(218, 180, 234, 180, sw=1.0))
    o.append(T(244, 153, "H", 12, anchor="start"))
    # Approach and downstream velocities.
    o.append(A("b", 90, 152, 170, 152, sw=1.4))
    o.append(T(130, 144, "V1", 10))
    o.append(A("b", 490, 268, 570, 268, sw=1.4))
    o.append(T(530, 260, "V2", 10))
    # Nappe thickness.
    o.append(A("b", 414, 232, 414, 250, sw=1.1, color=BLUE))
    o.append(T(424, 246, "h", 10, anchor="start"))
    # Annotations.
    o.append(T(120, 104, "Upstream", 11))
    o.append(T(526, 234, "Downstream", 11))
    o.append(T(302, 168, "Sharp crest", 10, anchor="end"))
    o.append(A("b", 306, 170, 327, 180, sw=1.0))
    o.append(T(430, 214, "Nappe", 10, anchor="start"))
    return _caption(
        "".join(o), h,
        "Hình 7.20: Dòng chảy qua đập chắn hình chữ nhật có gờ sắc.",
        "Figure 7.20: Flow over a sharp rectangular weir.",
        "Sơ đồ dòng chảy qua đập gờ sắc hình chữ nhật: mực nước thượng lưu, đầu H so với đỉnh đập, "
        "dòng nước rơi xuống hạ lưu, chiều dày màn nước h và vận tốc V1, V2.",
        "Side view of flow over a sharp rectangular weir: upstream level, head H above the crest, "
        "the falling nappe, nappe thickness h, and velocities V1 and V2.")


# --------------------------------------------------------------- 7.21
@_reg
def fig_f0721():
    h = 340
    o = [_defs_for("b")]
    o.append(_rect(70, 280, 540, 10, fill=HATCH, sw=0.9))
    o.append(_line(70, 280, 610, 280, sw=1.6))
    # Plate with a V-shaped opening.
    plate = [(170, 70), (280, 70), (340, 205), (400, 70),
             (510, 70), (510, 280), (170, 280)]
    o.append(_poly(plate, fill="#f2f0ea", sw=1.5, close=True))
    # Upstream water and the triangular jet.
    o.append(_poly([(70, 125), (280, 125), (340, 205), (70, 280)],
                   fill=WATER, sw=0, close=True))
    o.append(_line(70, 125, 280, 125, sw=1.8, color=BLUE))
    o.append(_poly([(332, 200), (348, 200), (372, 272), (308, 272)],
                   fill=WATER, sw=1.2, close=True))
    o.append(A("b", 340, 214, 340, 266, sw=1.4, color=BLUE))
    # Head, notch angle and differential strip.
    o.append(A("b", 230, 125, 230, 205, sw=1.2))
    o.append(_line(222, 125, 238, 125, sw=1.0))
    o.append(_line(222, 205, 238, 205, sw=1.0))
    o.append(T(246, 170, "H", 12, anchor="start"))
    o.append(_line(340, 205, 306, 151, sw=0.9, dash="4 3", color=GREY))
    o.append(_line(340, 205, 374, 151, sw=0.9, dash="4 3", color=GREY))
    o.append(_path("M318 180 A30 30 0 0 1 362 180", sw=1.1, color=BLUE))
    o.append(T(340, 232, "theta", 10))
    o.append(_rect(303, 148, 74, 5, fill="#fff", sw=1.0))
    o.append(A("b", 385, 148, 385, 153, sw=1.1, color=BLUE))
    o.append(T(400, 156, "dh", 10, anchor="start"))
    o.append(T(120, 108, "Upstream", 11))
    o.append(T(540, 108, "Downstream", 11))
    o.append(T(340, 50, "V-notch weir", 11))
    o.append(T(160, 256, "Plate", 10, anchor="end"))
    return _caption(
        "".join(o), h,
        "Hình 7.21: Đập rãnh hình chữ V.",
        "Figure 7.21: V-notch weir.",
        "Mặt trước đập rãnh V có đầu H tính từ đỉnh rãnh, góc rãnh theta, phần tử nước dh và dòng tia chảy qua rãnh.",
        "Front view of a V-notch weir with head H above the vertex, notch angle theta, "
        "a differential strip dh and the issuing nappe.")


# --------------------------------------------------------------- 7.22
@_reg
def fig_f0722():
    h = 360
    cx, cy = 300, 180
    o = [_defs_for("b")]
    o.append(_circle(cx, cy, 104, fill="#fff", sw=1.5))
    o.append(_circle(cx, cy, 92, fill="none", sw=0.9, color=GREY))
    o.append(_line(180, cy, 420, cy, sw=0.9, dash="6 4", color=GREY))
    o.append(_line(cx, 60, cx, 300, sw=0.9, dash="6 4", color=GREY))
    # Ferromagnetic toothed wheel.
    for i in range(12):
        a = 2 * math.pi * i / 12.0
        pts = [(cx + 100 * math.cos(a - 0.035), cy + 100 * math.sin(a - 0.035)),
               (cx + 118 * math.cos(a - 0.022), cy + 118 * math.sin(a - 0.022)),
               (cx + 118 * math.cos(a + 0.022), cy + 118 * math.sin(a + 0.022)),
               (cx + 100 * math.cos(a + 0.035), cy + 100 * math.sin(a + 0.035))]
        o.append(_poly(pts, fill="#e9e9e9", sw=1.0, close=True))
    o.append(_circle(cx, cy, 26, fill="#fff", sw=1.3))
    o.append(_circle(cx, cy, 8, fill=HATCH, sw=1.0))
    # Rotation arrow.
    arc = [(cx + 122 * math.cos(math.radians(a)),
            cy + 122 * math.sin(math.radians(a)))
           for a in range(-70, 10, 8)]
    o.append(_poly(arc, color=BLUE, sw=1.3))
    o.append(A("b", arc[-2][0], arc[-2][1], arc[-1][0], arc[-1][1],
               sw=1.3))
    o.append(T(390, 70, "omega", 10, anchor="start"))
    # Permanent magnet, soft-iron pole and coil.
    o.append(_poly([(500, 158), (440, 170), (440, 190), (500, 202)],
                   fill="#f2f0ea", sw=1.3, close=True))
    o.append(_rect(500, 142, 28, 76, fill=HATCH, sw=1.4))
    o.append(_coil(514, 180, "b", turns=6, w=68, h=86))
    o.append(T(514, 132, "N", 11))
    o.append(T(514, 236, "S", 11))
    # Flux path through the pole gap and the wheel.
    o.append(_path("M500 150 C470 140 444 146 424 160 "
                   "M424 200 C444 214 470 220 500 210",
                   color=BLUE, sw=1.3, dash="5 4"))
    o.append(T(452, 158, "phi", 10, anchor="start", color=BLUE))
    o.append(A("b", 422, 180, 438, 180, sw=1.0))
    o.append(T(424, 172, "gap", 9, anchor="middle"))
    # Coil output leads.
    o.append(_line(514, 138, 600, 120, sw=1.2))
    o.append(_line(514, 222, 600, 240, sw=1.2))
    o.append(_circle(604, 120, 4, fill="#fff"))
    o.append(_circle(604, 240, 4, fill="#fff"))
    o.append(T(618, 180, "e", 12, anchor="start"))
    o.append(T(190, 48, "Toothed wheel", 11))
    o.append(A("b", 220, 54, 256, 94, sw=1.0))
    o.append(T(560, 48, "Coil", 11))
    o.append(A("b", 552, 54, 534, 84, sw=1.0))
    o.append(T(560, 274, "Permanent magnet", 10))
    o.append(A("b", 550, 266, 526, 222, sw=1.0))
    o.append(T(400, 274, "Soft iron pole", 10))
    o.append(A("b", 424, 266, 442, 200, sw=1.0))
    return _caption(
        "".join(o), h,
        "Hình 7.22: Máy phát tốc độ kiểu từ trở biến đổi.",
        "Figure 7.22: A variable reluctance tachogenerator.",
        "Bánh răng sắt từ quay với tốc độ góc omega gần cực nam châm vĩnh cửu; cuộn dây quấn quanh nam châm "
        "và đường từ thông phi thay đổi sinh điện áp e.",
        "A ferromagnetic toothed wheel rotating at angular speed omega past a permanent-magnet pole piece; "
        "a coil on the magnet links the varying flux phi and develops voltage e.")


# --------------------------------------------------------------- 7.23
@_reg
def fig_f0723():
    h = 320
    o = [_defs_for("b")]
    o.append(_rect(80, 110, 520, 60, fill="#fff", sw=1.6))
    o.append(_line(80, 110, 600, 110, sw=1.6))
    o.append(_line(80, 170, 600, 170, sw=1.6))
    o.append(A("b", 110, 140, 250, 140, sw=1.6))
    o.append(T(180, 132, "Flow", 10))
    # Turbine wheel.
    o.append(_circle(360, 140, 48, fill="#fff", sw=1.4))
    o.append(_circle(360, 140, 14, fill=HATCH, sw=1.2))
    for i in range(6):
        a = 2 * math.pi * i / 6.0
        x1, y1 = 360 + 16 * math.cos(a), 140 + 16 * math.sin(a)
        x2, y2 = 360 + 44 * math.cos(a + 0.35), 140 + 44 * math.sin(a + 0.35)
        o.append(_line(x1, y1, x2, y2, sw=2.2, color=BLUE))
    # Magnetic pickup above the pipe.
    o.append(_rect(338, 52, 44, 38, fill=HATCH, sw=1.3))
    o.append(_line(360, 90, 360, 96, sw=1.2))
    o.append(_rect(354, 96, 12, 14, fill="#fff", sw=1.0))
    o.append(T(360, 40, "Magnetic pickup", 10))
    o.append(_line(382, 70, 430, 70, sw=1.2))
    o.append(_line(430, 70, 430, 240, sw=1.2))
    o.append(_line(430, 240, 462, 240, sw=1.2))
    # Pulse train output.
    o.append(_poly([(462, 240), (462, 212), (482, 212), (482, 240),
                    (502, 240), (502, 212), (522, 212), (522, 240),
                    (542, 240), (542, 212), (562, 212), (562, 240),
                    (582, 240), (582, 212)],
                   color=BLUE, sw=1.5))
    o.append(T(530, 200, "Pulses", 10))
    o.append(T(360, 204, "Turbine wheel", 10))
    o.append(A("b", 360, 196, 360, 190, sw=1.0))
    return _caption(
        "".join(o), h,
        "Hình 7.23: Sơ đồ lưu lượng kế tuabin.",
        "Figure 7.23: Schematic of turbine flow meter.",
        "Lưu lượng kế tuabin gồm bánh xe có nhiều cánh đặt trong ống, bộ thu từ tính phía trên và dãy xung đầu ra "
        "có tần số tỉ lệ với lưu lượng.",
        "Schematic turbine flowmeter with a bladed wheel inside the pipe, a magnetic pickup above it "
        "and an output pulse train whose frequency follows the flow rate.")


# --------------------------------------------------------------- 7.24
@_reg
def fig_f0724():
    h = 350
    cx, cy = 280, 175
    o = [_defs_for("b")]
    o.append(T(cx, 42, "Blade assembly", 12, weight="600"))
    o.append(_circle(cx, cy, 118, fill="#fff", sw=1.5))
    o.append(_circle(cx, cy, 34, fill="#f2f0ea", sw=1.3))
    for i in range(6):
        a = 2 * math.pi * i / 6.0
        pts = [(cx + 34 * math.cos(a), cy + 34 * math.sin(a)),
               (cx + 106 * math.cos(a + 0.31), cy + 106 * math.sin(a + 0.31)),
               (cx + 106 * math.cos(a + 0.45), cy + 106 * math.sin(a + 0.45)),
               (cx + 34 * math.cos(a + 0.14), cy + 34 * math.sin(a + 0.14))]
        o.append(_poly(pts, fill="#dfe8f4", sw=1.1, close=True))
    o.append(_circle(cx, cy, 8, fill=HATCH, sw=1.0))
    # Overall diameter D.
    o.append(_line(162, 305, 398, 305, sw=1.0))
    o.append(_line(162, 293, 162, 310, sw=1.0))
    o.append(_line(398, 293, 398, 310, sw=1.0))
    o.append(A("b", 162, 305, 190, 305, sw=1.1))
    o.append(A("b", 398, 305, 370, 305, sw=1.1))
    o.append(T(280, 323, "D", 11))
    # Hub diameter, blade span, inlet angle and thickness.
    o.append(A("b", 252, 137, 308, 137, sw=1.1))
    o.append(T(280, 128, "d", 11))
    o.append(A("b", 318, 175, 384, 175, sw=1.1))
    o.append(T(351, 166, "h", 11))
    o.append(_path("M390 176 A18 18 0 0 0 386 163", sw=1.0, color=BLUE))
    o.append(T(408, 150, "alpha", 10))
    o.append(A("b", 414, 214, 402, 226, sw=1.0))
    o.append(A("b", 424, 214, 412, 226, sw=1.0))
    o.append(T(438, 234, "t", 10))
    o.append(T(100, 305, "n = 6 blades", 10, anchor="start"))
    return _caption(
        "".join(o), h,
        "Hình 7.24: Cụm cánh của lưu lượng kế tuabin.",
        "Figure 7.24: Blade assembly of a turbine flowmeter.",
        "Nhìn đầu cụm cánh tuabin với đường kính ống D, đường kính trục d, chiều dài cánh h, "
        "góc vào alpha và chiều dày trung bình t của sáu cánh.",
        "End view of the turbine blade assembly showing pipe diameter D, hub diameter d, blade span h, "
        "inlet angle alpha and average blade thickness t for six blades.")


# --------------------------------------------------------------- 7.25
@_reg
def fig_f0725():
    h = 330
    o = [_defs_for("b")]
    # Side view of lined pipe and field coils.
    o.append(_rect(70, 140, 320, 60, fill="#fff", sw=1.5))
    o.append(_rect(70, 148, 320, 44, fill=WATER, sw=1.0, stroke=BLUE))
    o.append(A("b", 100, 170, 230, 170, sw=1.6))
    o.append(T(160, 162, "Fluid flow", 10))
    o.append(_rect(190, 68, 80, 54, fill=HATCH, sw=1.4))
    o.append(_rect(190, 218, 80, 54, fill=HATCH, sw=1.4))
    o.append(T(230, 60, "N", 11))
    o.append(T(230, 288, "S", 11))
    o.append(A("b", 230, 122, 230, 146, sw=1.3, color=BLUE))
    o.append(A("b", 230, 194, 230, 218, sw=1.3, color=BLUE))
    o.append(T(248, 182, "B", 11, anchor="start", color=BLUE))
    o.append(T(92, 132, "Liner", 10, anchor="start"))
    o.append(A("b", 108, 136, 120, 150, sw=1.0))
    o.append(T(230, 306, "Field coils", 10))
    # End view with electrodes and output voltage.
    o.append(_circle(540, 170, 74, fill="#fff", sw=1.5))
    o.append(_circle(540, 170, 62, fill=WATER, sw=1.1, color=BLUE))
    for gx, gy in ((515, 145), (565, 145), (515, 195), (565, 195)):
        o.append(_line(gx - 4, gy - 4, gx + 4, gy + 4, sw=1.0, color=BLUE))
        o.append(_line(gx - 4, gy + 4, gx + 4, gy - 4, sw=1.0, color=BLUE))
    o.append(T(540, 92, "B into page", 10))
    o.append(_circle(478, 170, 5, fill=INK, sw=0))
    o.append(_circle(602, 170, 5, fill=INK, sw=0))
    o.append(_line(478, 175, 478, 248, sw=1.2))
    o.append(_line(602, 175, 602, 248, sw=1.2))
    o.append(_circle(540, 248, 16, fill="#fff", sw=1.3))
    o.append(T(540, 252, "mV", 10))
    o.append(_line(494, 248, 524, 248, sw=1.2))
    o.append(_line(556, 248, 586, 248, sw=1.2))
    o.append(T(540, 284, "Output voltage eo", 10))
    o.append(T(452, 130, "Electrode", 10, anchor="start"))
    o.append(A("b", 480, 134, 478, 164, sw=1.0))
    return _caption(
        "".join(o), h,
        "Hình 7.25: Lưu lượng kế điện từ.",
        "Figure 7.25: Electromagnetic flowmeter.",
        "Lưu lượng kế điện từ gồm ống có lớp lót cách điện, cuộn từ tạo trường B vuông góc với dòng chảy "
        "và hai điện cực đo điện áp eo.",
        "Electromagnetic flowmeter with an insulated liner, field coils producing flux density B "
        "normal to the flow and two electrodes measuring the output voltage eo.")


# --------------------------------------------------------------- 7.26
@_reg
def fig_f0726():
    h = 320
    o = [_defs_for("b")]
    o.append(T(340, 30, "Pulsed dc field and induced voltage", 11))
    # Flux-density timing plot.
    o.append(_line(90, 150, 620, 150, sw=1.3))
    o.append(_line(90, 150, 90, 55, sw=1.3))
    o.append(A("b", 600, 150, 620, 150, sw=1.1))
    o.append(A("b", 90, 75, 90, 55, sw=1.1))
    o.append(T(78, 62, "B", 11, anchor="end"))
    o.append(T(628, 154, "t", 10, anchor="start"))
    xs = [120, 170, 220, 270, 320, 370, 420, 470, 520, 570]
    pts = []
    for i in range(len(xs) - 1):
        y = 70 if i % 2 == 0 else 144
        pts.append((xs[i], y))
        pts.append((xs[i + 1], y))
    o.append(_poly(pts, color=BLUE, sw=1.8))
    for x, lab in ((170, "e1"), (220, "e2"), (270, "e3"), (320, "e4"), (370, "e5")):
        o.append(_line(x, 70, x, 150, sw=0.8, dash="3 3", color=GREY))
        o.append(T(x, 162, lab, 9))
    # Induced-voltage timing plot.
    o.append(_line(90, 285, 620, 285, sw=1.3))
    o.append(_line(90, 285, 90, 212, sw=1.3))
    o.append(A("b", 600, 285, 620, 285, sw=1.1))
    o.append(A("b", 90, 232, 90, 212, sw=1.1))
    o.append(T(78, 220, "e", 11, anchor="end"))
    o.append(T(628, 289, "t", 10, anchor="start"))
    epts = [(120, 281), (170, 281), (172, 250), (190, 279), (220, 279),
            (222, 252), (240, 281), (270, 281), (272, 250), (290, 279),
            (320, 279), (322, 252), (340, 281), (370, 281), (372, 250),
            (390, 279), (420, 279), (422, 252), (440, 281), (470, 281),
            (472, 250), (490, 279), (520, 279), (522, 252), (540, 281), (580, 281)]
    o.append(_poly(epts, color=RED, sw=1.6))
    o.append(_line(90, 294, 620, 294, sw=1.0, dash="5 4", color=GREY))
    o.append(T(520, 308, "Zero error", 10, anchor="start"))
    return _caption(
        "".join(o), h,
        "Hình 7.26: Từ thông do cuộn dẫn tạo ra và điện áp ra của lưu lượng kế điện từ.",
        "Figure 7.26: Magnetic flux produced by field coils and the output voltage of the electromagnetic flowmeter.",
        "Đồ thị thời gian của từ thông B dạng xung vuông và điện áp điện cực e với các mẫu e1 đến e5; "
        "đường đứt nét biểu thị sai số không.",
        "Timing diagram of the pulsed magnetic flux B and the electrode voltage e with samples e1 to e5; "
        "the dashed line marks the zero error.")


# --------------------------------------------------------------- 7.27
@_reg
def fig_f0727():
    h = 320
    o = [_defs_for("b")]
    o.append(_rect(70, 130, 530, 80, fill="#fff", sw=1.5))
    o.append(_rect(70, 138, 530, 64, fill=WATER, sw=0))
    o.append(_line(70, 170, 600, 170, sw=0.9, dash="6 4", color=GREY))
    o.append(A("b", 110, 170, 250, 170, sw=1.6))
    o.append(T(175, 162, "v", 11))
    o.append(T(120, 148, "Flow", 10))
    # Clamp-on transducers and acoustic path.
    o.append(_wedge(205, 92, 42, 38))
    o.append(_wedge(440, 92, 42, 38, direction="up"))
    o.append(T(205, 62, "Tx ft", 10))
    o.append(T(440, 62, "Rx fr", 10))
    o.append(A("b", 216, 112, 340, 170, sw=1.5, color=RED))
    o.append(A("b", 340, 170, 430, 112, sw=1.5, color=BLUE))
    o.append(_circle(340, 170, 6, fill=INK, sw=0))
    o.append(T(340, 258, "Reflecting particle", 10))
    o.append(A("b", 340, 248, 340, 180, sw=0.9))
    o.append(_path("M260 164 A34 34 0 0 1 286 170", sw=1.0, color=BLUE))
    o.append(_path("M394 170 A34 34 0 0 1 420 164", sw=1.0, color=BLUE))
    o.append(T(274, 154, "theta", 10))
    o.append(T(406, 154, "theta", 10))
    o.append(T(340, 300, "fr - ft = 2 v ft cos(theta) / c", 10))
    return _caption(
        "".join(o), h,
        "Hình 7.27: Lưu lượng kế siêu âm dịch Doppler.",
        "Figure 7.27: Doppler shift ultrasonic flowmeter.",
        "Bố trí kẹp ngoài ống: bộ phát tần số ft phát chùm siêu âm tới hạt phản xạ, bộ thu nhận tần số fr "
        "bị dịch, cả hai tạo góc theta với dòng chảy v.",
        "Clamp-on Doppler flowmeter: a transmitter at ft sends ultrasound to a reflecting particle and "
        "the receiver at fr collects the shifted wave, both at angle theta to the flow v.")


# --------------------------------------------------------------- 7.28
@_reg
def fig_f0728():
    h = 320
    o = [_defs_for("b")]
    o.append(_rect(70, 130, 530, 80, fill="#fff", sw=1.5))
    o.append(_rect(70, 138, 530, 64, fill=WATER, sw=0))
    o.append(_line(70, 170, 600, 170, sw=0.9, dash="6 4", color=GREY))
    o.append(A("b", 100, 170, 240, 170, sw=1.6))
    o.append(T(168, 162, "Flow", 10))
    # Opposed ultrasonic elements and two slant paths.
    o.append(_rect(126, 194, 48, 20, fill="#eef3fb", sw=1.3))
    o.append(_rect(500, 126, 48, 20, fill="#eef3fb", sw=1.3))
    o.append(T(150, 234, "Ultrasonic element", 9))
    o.append(T(524, 112, "Ultrasonic element", 9))
    o.append(A("b", 158, 194, 512, 146, sw=1.6, color=BLUE))
    o.append(A("b", 506, 156, 152, 204, sw=1.6, color=RED))
    o.append(T(330, 158, "l", 11))
    o.append(_line(430, 170, 580, 170, sw=0.9, dash="4 3", color=GREY))
    o.append(_path("M498 170 A28 28 0 0 0 476 154", sw=1.0, color=BLUE))
    o.append(T(502, 190, "theta", 10))
    o.append(T(340, 280, "Downstream tf = l / (c + v cos(theta))", 10))
    o.append(T(340, 300, "Upstream tr = l / (c - v cos(theta))", 10))
    return _caption(
        "".join(o), h,
        "Hình 7.28: Lưu lượng kế siêu âm thời gian truyền.",
        "Figure 7.28: Transit time ultrasonic flowmeter.",
        "Hai phần tử siêu âm đặt ở hai đầu ống theo đường chéo góc theta; chùm xuôi dòng và ngược dòng "
        "có thời gian truyền tf và tr khác nhau.",
        "Two ultrasonic elements at opposite ends of the pipe along a slant at angle theta; downstream and "
        "upstream bursts have different transit times tf and tr.")


# --------------------------------------------------------------- 7.29
@_reg
def fig_f0729():
    h = 340
    o = [_defs_for("b")]
    o.append(_blk(50, 60, 110, 44, "Transmitter"))
    o.append(_blk(210, 60, 110, 44, "Multiplexer"))
    o.append(_blk(380, 60, 110, 44, "Multiplexer"))
    o.append(_blk(550, 60, 100, 44, "Receiver"))
    # Pipe with two transmitting/receiving elements.
    o.append(_rect(150, 170, 400, 44, fill="#fff", sw=1.5))
    o.append(_rect(230, 162, 28, 12, fill=HATCH, sw=1.1))
    o.append(_rect(458, 162, 28, 12, fill=HATCH, sw=1.1))
    o.append(A("b", 180, 192, 420, 192, sw=1.4))
    o.append(T(300, 186, "Flow", 10))
    # Signal connections.
    o.append(A("b", 160, 82, 208, 82, sw=1.2))
    o.append(A("b", 265, 104, 265, 158, sw=1.2))
    o.append(A("b", 472, 158, 435, 104, sw=1.2))
    o.append(A("b", 490, 82, 548, 82, sw=1.2))
    o.append(A("b", 650, 104, 650, 238, sw=1.2))
    o.append(A("b", 650, 238, 468, 238, sw=1.2))
    o.append(_blk(310, 216, 150, 46, "Time difference"))
    o.append(A("b", 460, 239, 508, 239, sw=1.2))
    o.append(_blk(510, 216, 110, 46, "Velocity"))
    o.append(T(636, 239, "v", 12, anchor="start"))
    # Trigger feedback.
    o.append(_line(600, 60, 600, 40, sw=1.0, dash="5 4", color=GREY))
    o.append(_line(600, 40, 105, 40, sw=1.0, dash="5 4", color=GREY))
    o.append(A("b", 105, 40, 105, 58, sw=1.0, color=GREY))
    o.append(T(352, 32, "Trigger", 9))
    return _caption(
        "".join(o), h,
        "Hình 7.29: Hệ đo thời gian truyền.",
        "Figure 7.29: Transit time measurement system.",
        "Hệ đo gồm bộ phát, hai bộ ghép kênh, bộ thu, khối tính chênh thời gian và đầu ra vận tốc; "
        "tín hiệu kích hoạt được phản hồi từ bộ thu về bộ phát.",
        "Measurement system with a transmitter, two multiplexers, a receiver, a time-difference block "
        "and a velocity output, with a trigger fed back from receiver to transmitter.")


# --------------------------------------------------------------- 7.30
@_reg
def fig_f0730():
    h = 300
    o = [_defs_for("b")]
    o.append(_rect(70, 100, 540, 130, fill="#fff", sw=1.5))
    o.append(A("b", 110, 165, 250, 165, sw=1.6))
    o.append(T(180, 157, "Flow v", 10))
    # Fork support and sensor wire.
    o.append(_line(560, 140, 560, 190, sw=2.0))
    o.append(_line(370, 140, 560, 140, sw=2.0))
    o.append(_line(370, 190, 560, 190, sw=2.0))
    o.append(_line(366, 140, 366, 190, sw=3.2, color=RED))
    o.append(_circle(366, 140, 3.5, fill=INK, sw=0))
    o.append(_circle(366, 190, 3.5, fill=INK, sw=0))
    # Convective heat removal downstream.
    o.append(A("b", 380, 148, 440, 140, sw=1.0, color=RED))
    o.append(A("b", 380, 165, 440, 165, sw=1.0, color=RED))
    o.append(A("b", 380, 182, 440, 190, sw=1.0, color=RED))
    o.append(T(460, 206, "Convection", 10))
    # Dimensions and labels.
    o.append(A("b", 398, 140, 398, 190, sw=1.1))
    o.append(T(410, 168, "L", 11, anchor="start"))
    o.append(A("b", 358, 130, 374, 130, sw=1.0))
    o.append(T(366, 122, "d", 11))
    o.append(T(296, 166, "Hot wire", 10, anchor="end"))
    o.append(A("b", 302, 164, 362, 164, sw=1.0))
    o.append(T(520, 120, "Fork support", 10, anchor="end"))
    o.append(A("b", 520, 124, 530, 138, sw=1.0))
    o.append(T(120, 118, "Fluid", 10))
    return _caption(
        "".join(o), h,
        "Hình 7.30: Nhiệt kế dây nóng.",
        "Figure 7.30: Hot-wire anemometer.",
        "Dây kim loại mảnh giữa hai chĩa đỡ đặt trong dòng chất lưu; chiều dài L, đường kính d và các mũi tên "
        "đối lưu thoát nhiệt về phía hạ lưu.",
        "A fine wire stretched between fork prongs inside the flowing fluid, with length L, diameter d "
        "and convective heat-loss arrows downstream.")


# --------------------------------------------------------------- 7.31
@_reg
def fig_f0731():
    h = 280
    o = [_defs_for("b")]
    o.append(T(340, 36, "Incremental hot-wire model", 11))
    o.append(T(52, 124, "dI", 11, anchor="end"))
    o.append(A("b", 60, 120, 108, 120, sw=1.2))
    o.append(_blk(110, 100, 70, 40, "KI"))
    o.append(A("b", 180, 120, 226, 120, sw=1.2))
    o.append(_sum(240, 120, 12, "+"))
    o.append(T(52, 204, "dv", 11, anchor="end"))
    o.append(A("b", 60, 200, 108, 200, sw=1.2))
    o.append(_blk(110, 180, 70, 40, "Kv"))
    o.append(_line(180, 200, 210, 200, sw=1.2))
    o.append(A("b", 210, 200, 240, 135, sw=1.2))
    o.append(T(222, 178, "-", 13))
    o.append(A("b", 252, 120, 298, 120, sw=1.2))
    o.append(_blk(300, 96, 130, 48, "1 / (1 + s tau)"))
    o.append(A("b", 430, 120, 476, 120, sw=1.2))
    o.append(T(490, 124, "dRw", 11, anchor="start"))
    o.append(T(240, 92, "Summing node", 9))
    o.append(T(365, 168, "First-order lag", 9))
    return _caption(
        "".join(o), h,
        "Hình 7.31: Sơ đồ khối của nhiệt kế dây nóng.",
        "Figure 7.31: Block diagram representation of hot-wire anemometer.",
        "Sơ đồ khối tín hiệu nhỏ: dI qua khối KI và dv qua khối Kv vào nút tổng, sau đó qua khối 1/(1 + s tau) "
        "cho đầu ra dRw.",
        "Small-signal block diagram: dI through KI and dv through Kv enter a summing node, then pass "
        "through 1 / (1 + s tau) to give the output dRw.")


# --------------------------------------------------------------- 7.32
@_reg
def fig_f0732():
    h = 360
    o = [_defs_for("b")]
    T0, B0, L0, R0 = (330, 80), (330, 270), (190, 175), (470, 175)
    # Diamond bridge arms with four resistors.
    o.append(_line(T0[0], T0[1], L0[0], L0[1], sw=1.3))
    o.append(_res(260, 128, 146, length=48, amp=5))
    o.append(_line(T0[0], T0[1], R0[0], R0[1], sw=1.3))
    o.append(_res(400, 128, 34, length=48, amp=5))
    o.append(_line(B0[0], B0[1], L0[0], L0[1], sw=1.3))
    o.append(_res(260, 222, 214, length=48, amp=5))
    o.append(_line(B0[0], B0[1], R0[0], R0[1], sw=1.3))
    o.append(_res(400, 222, -34, length=48, amp=5))
    # Constant-current supply and series resistor.
    o.append(_line(330, 80, 110, 80, sw=1.3))
    o.append(_line(110, 80, 110, 153, sw=1.3))
    o.append(_cell(110, 175, vertical=True))
    o.append(_line(110, 197, 110, 270, sw=1.3))
    o.append(_line(110, 270, 330, 270, sw=1.3))
    o.append(_res(220, 80, 0, length=48, amp=5, color=BLUE))
    o.append(T(220, 64, "RS", 10))
    o.append(T(84, 175, "E", 11, anchor="end"))
    o.append(A("b", 160, 80, 192, 80, sw=1.2))
    o.append(T(176, 72, "I", 11))
    # Bridge detector.
    o.append(_line(190, 175, 310, 175, sw=1.3))
    o.append(_circle(330, 175, 20, fill="#fff", sw=1.3))
    o.append(T(330, 179, "mV", 11))
    o.append(_line(350, 175, 470, 175, sw=1.3))
    o.append(T(330, 208, "mv meter", 9))
    for x, y, lab in ((246, 108, "R1"), (414, 108, "R2"),
                      (246, 248, "R3"), (414, 248, "Rw")):
        o.append(T(x, y, lab, 10))
    o.append(T(330, 324, "Constant current bridge", 10))
    return _caption(
        "".join(o), h,
        "Hình 7.32: Sơ đồ mạch của nhiệt kế dây nóng loại dòng không đổi.",
        "Figure 7.32: Circuit diagram of constant current type hot-wire anemometer.",
        "Mạch cầu đo gồm R1, R2, R3 và dây nóng Rw, nguồn E với điện trở lớn RS giữ dòng I không đổi "
        "và đồng hồ millivolt ở đầu ra cầu.",
        "Bridge circuit with R1, R2, R3 and the hot wire Rw; source E with a large resistor RS keeps "
        "current I constant while a millivolt meter reads the bridge output.")


# --------------------------------------------------------------- 7.33
@_reg
def fig_f0733():
    h = 380
    o = [_defs_for("b")]
    T0, B0, L0, R0 = (240, 80), (240, 250), (130, 165), (350, 165)
    o.append(_line(T0[0], T0[1], L0[0], L0[1], sw=1.3))
    o.append(_res(185, 122, 143, length=44, amp=5))
    o.append(_line(T0[0], T0[1], R0[0], R0[1], sw=1.3))
    o.append(_res(295, 122, 37, length=44, amp=5))
    o.append(_line(B0[0], B0[1], L0[0], L0[1], sw=1.3))
    o.append(_res(185, 207, 217, length=44, amp=5))
    o.append(_line(B0[0], B0[1], R0[0], R0[1], sw=1.3))
    o.append(_res(295, 207, -37, length=44, amp=5))
    for x, y, lab in ((170, 100, "R"), (310, 100, "R"),
                      (168, 238, "R0"), (310, 238, "Rw")):
        o.append(T(x, y, lab, 10))
    # Amplifier chain and feedback to the bridge top node.
    o.append(_blk(430, 108, 120, 46, "Voltage amp"))
    o.append(_blk(430, 208, 120, 46, "Power amp"))
    o.append(_line(350, 165, 392, 165, sw=1.2))
    o.append(_line(392, 165, 392, 131, sw=1.2))
    o.append(A("b", 392, 131, 428, 131, sw=1.2))
    o.append(T(392, 152, "eo", 10, anchor="end"))
    o.append(_line(550, 131, 580, 131, sw=1.2))
    o.append(_line(580, 131, 580, 231, sw=1.2))
    o.append(A("b", 580, 231, 552, 231, sw=1.2))
    o.append(T(590, 181, "i", 10, anchor="start"))
    o.append(_line(430, 231, 392, 231, sw=1.2))
    o.append(_line(392, 231, 392, 80, sw=1.2))
    o.append(A("b", 392, 80, 242, 80, sw=1.2))
    o.append(T(318, 66, "2i", 10))
    # Ground return.
    o.append(_line(240, 250, 240, 280, sw=1.2))
    o.append(_line(228, 280, 252, 280, sw=1.2))
    o.append(_line(232, 286, 248, 286, sw=1.1))
    o.append(_line(236, 292, 244, 292, sw=1.0))
    o.append(T(340, 344, "Feedback keeps Rw constant", 10))
    return _caption(
        "".join(o), h,
        "Hình 7.33: Sơ đồ dòng của nhiệt kế dây nóng loại nhiệt độ không đổi.",
        "Figure 7.33: Current diagram of constant temperature type hot-wire anemometer.",
        "Mạch cầu có dây nóng Rw và điện trở chuẩn R0; điện áp lệch eo qua bộ khuếch đại điện áp và công suất "
        "đưa dòng i, 2i ngược vào cầu để giữ Rw không đổi.",
        "Bridge with hot wire Rw and reference R0; the unbalance eo drives a voltage amplifier and a power "
        "amplifier whose current i, 2i is fed back to hold Rw constant.")


# --------------------------------------------------------------- 7.34
@_reg
def fig_f0734():
    h = 320
    o = [_defs_for("b")]
    o.append(T(340, 34, "Constant-temperature feedback model", 11))
    o.append(T(52, 114, "dR", 11, anchor="end"))
    o.append(A("b", 60, 110, 176, 110, sw=1.2))
    o.append(_sum(190, 110, 12, "+"))
    o.append(T(52, 204, "dv", 11, anchor="end"))
    o.append(A("b", 60, 200, 108, 200, sw=1.2))
    o.append(_blk(110, 180, 70, 40, "Kv"))
    o.append(_line(180, 200, 210, 200, sw=1.2))
    o.append(A("b", 210, 200, 190, 125, sw=1.2))
    o.append(T(204, 170, "-", 13))
    o.append(A("b", 202, 110, 248, 110, sw=1.2))
    o.append(_blk(250, 86, 150, 48, "KA / (1+s tau)"))
    o.append(A("b", 400, 110, 448, 110, sw=1.2))
    o.append(T(462, 114, "dRw", 11, anchor="start"))
    # Resistance-to-voltage branch.
    o.append(_line(430, 110, 430, 176, sw=1.2))
    o.append(A("b", 430, 176, 430, 190, sw=1.2))
    o.append(_blk(396, 192, 68, 40, "R0"))
    o.append(A("b", 464, 212, 512, 212, sw=1.2))
    o.append(T(524, 216, "eo", 11, anchor="start"))
    # Sensor feedback branch.
    o.append(_line(470, 110, 470, 248, sw=1.2))
    o.append(_blk(396, 228, 68, 40, "KB"))
    o.append(A("b", 396, 248, 202, 248, sw=1.2))
    o.append(A("b", 202, 248, 190, 125, sw=1.2))
    o.append(T(212, 244, "-", 13))
    return _caption(
        "".join(o), h,
        "Hình 7.34: Sơ đồ khối của loại nhiệt độ không đổi.",
        "Figure 7.34: Block diagram representation of constant temperature type.",
        "Sơ đồ khối loại nhiệt độ không đổi có đầu vào dR và dv, khối KA/(1+s tau), phản hồi KB "
        "từ dRw về nút tổng và đầu ra eo qua R0.",
        "Constant-temperature block diagram with dR and dv inputs, the KA / (1+s tau) block, "
        "KB feedback from dRw to the summing node and output eo through R0.")


# --------------------------------------------------------------- 7.35
@_reg
def fig_f0735():
    h = 360
    o = [_defs_for("b")]
    o.append(_rect(70, 150, 320, 70, fill="#fff", sw=1.5))
    o.append(A("b", 100, 185, 230, 185, sw=1.5))
    o.append(T(166, 177, "v", 10))
    # 45 degree crystals and reflecting particle.
    o.append(_wedge(160, 100, 40, 36))
    o.append(_wedge(310, 100, 40, 36, direction="up"))
    o.append(T(160, 72, "Tx", 10))
    o.append(T(310, 72, "Rx", 10))
    o.append(A("b", 174, 120, 240, 185, sw=1.5, color=RED))
    o.append(A("b", 240, 185, 296, 120, sw=1.5, color=BLUE))
    o.append(_circle(240, 185, 5, fill=INK, sw=0))
    o.append(_path("M186 156 A22 22 0 0 1 202 148", sw=1.0, color=BLUE))
    o.append(T(190, 144, "45 deg", 9))
    # Signal-conditioning chain.
    o.append(_blk(420, 80, 100, 44, "RF amp"))
    o.append(_blk(550, 80, 80, 44, "Adder"))
    o.append(_blk(420, 180, 100, 44, "Demodulator"))
    o.append(_blk(550, 180, 100, 44, "Low pass filter"))
    o.append(_blk(420, 280, 100, 44, "RF OSC"))
    o.append(_line(310, 100, 400, 100, sw=1.2))
    o.append(_line(400, 100, 400, 102, sw=1.2))
    o.append(A("b", 400, 102, 418, 102, sw=1.2))
    o.append(A("b", 520, 102, 548, 102, sw=1.2))
    o.append(_line(590, 124, 590, 156, sw=1.2))
    o.append(_line(590, 156, 470, 156, sw=1.2))
    o.append(A("b", 470, 156, 470, 178, sw=1.2))
    o.append(A("b", 520, 202, 548, 202, sw=1.2))
    o.append(A("b", 650, 202, 666, 202, sw=1.2))
    o.append(T(672, 206, "fc", 10, anchor="start"))
    o.append(A("b", 520, 302, 540, 302, sw=1.2))
    o.append(_line(540, 302, 540, 124, sw=1.2))
    o.append(A("b", 540, 124, 550, 124, sw=1.2))
    # Oscillator drives the transmitter through an upper return path.
    o.append(_line(420, 302, 390, 302, sw=1.0, dash="5 4", color=GREY))
    o.append(_line(390, 302, 390, 42, sw=1.0, dash="5 4", color=GREY))
    o.append(_line(390, 42, 160, 42, sw=1.0, dash="5 4", color=GREY))
    o.append(A("b", 160, 42, 160, 80, sw=1.0, color=GREY))
    o.append(T(420, 340, "ft = 2.4 MHz", 10))
    return _caption(
        "".join(o), h,
        "Hình 7.35: Lưu lượng kế siêu âm dịch Doppler cho Bài toán 7.",
        "Figure 7.35: Doppler shift ultrasonic flowmeter for Problem 7.",
        "Sơ đồ bài toán 7: hai tinh thể 2,4 MHz đặt ở 45 độ, tín hiệu thu qua RF amp, bộ cộng, bộ giải điều chế "
        "và bộ lọc thấp, với dao động RF cấp nguồn cho bộ phát.",
        "Problem 7 arrangement: two 2.4 MHz crystals at 45 degrees, with the received signal passing "
        "through an RF amp, adder, demodulator and low-pass filter while an RF oscillator drives the transmitter.")


# --------------------------------------------------------------- 7.36
@_reg
def fig_f0736():
    h = 340
    o = [_defs_for("b")]
    o.append(_rect(70, 110, 540, 60, fill="#fff", sw=1.5))
    o.append(A("b", 100, 140, 230, 140, sw=1.5))
    o.append(T(166, 132, "Flow", 10))
    o.append(_rect(208, 130, 24, 20, fill=HATCH, sw=1.2))
    o.append(_rect(458, 130, 24, 20, fill=HATCH, sw=1.2))
    o.append(T(220, 100, "Tx", 10))
    o.append(T(470, 100, "Rx", 10))
    # Detector spacing.
    o.append(_line(220, 170, 220, 216, sw=1.0))
    o.append(_line(470, 170, 470, 216, sw=1.0))
    o.append(A("b", 220, 210, 470, 210, sw=1.1))
    o.append(T(345, 204, "L", 11))
    # Signal paths and correlator blocks.
    o.append(A("b", 220, 170, 220, 232, sw=1.2))
    o.append(T(208, 226, "x(t)", 10, anchor="end"))
    o.append(A("b", 470, 170, 470, 232, sw=1.2))
    o.append(T(482, 226, "y(t)", 10, anchor="start"))
    o.append(_blk(170, 234, 90, 44, "Time delay"))
    o.append(A("b", 260, 256, 318, 256, sw=1.2))
    o.append(_blk(320, 234, 100, 44, "Multiplier"))
    o.append(_line(470, 234, 470, 220, sw=1.2))
    o.append(_line(470, 220, 370, 220, sw=1.2))
    o.append(A("b", 370, 220, 370, 232, sw=1.2))
    o.append(A("b", 420, 256, 478, 256, sw=1.2))
    o.append(_blk(480, 234, 90, 44, "Average"))
    o.append(A("b", 570, 256, 612, 256, sw=1.2))
    o.append(T(618, 260, "V (m/s)", 10, anchor="start"))
    # Correlation peak inset.
    o.append(_line(320, 320, 460, 320, sw=1.1))
    o.append(A("b", 448, 320, 460, 320, sw=1.0))
    o.append(_line(320, 320, 320, 292, sw=1.1))
    o.append(_poly([(322, 318), (338, 316), (352, 310), (366, 298),
                    (380, 300), (394, 312), (408, 317), (440, 319)],
                   color=BLUE, sw=1.6))
    o.append(T(390, 334, "Rxy(beta)", 10))
    o.append(T(468, 324, "beta", 9, anchor="start"))
    return _caption(
        "".join(o), h,
        "Hình 7.36: Bài toán 11.",
        "Figure 7.36: Problem 11.",
        "Sơ đồ bài toán 11: hai đầu dò cách nhau L lấy tín hiệu x(t) và y(t), qua khối trễ, bộ nhân và bộ trung bình "
        "để cho hàm tương quan Rxy(beta) và vận tốc V.",
        "Problem 11 schematic: two detectors spaced L apart give x(t) and y(t), which pass through a delay, "
        "multiplier and averager to form the correlation Rxy(beta) and velocity V.")


# --------------------------------------------------------------- 7.37
@_reg
def fig_f0737():
    h = 360
    o = [_defs_for("b")]
    # U-tube walls: outer and inner contours.
    o.append(_path("M232 80 L232 220 A108 108 0 0 0 448 220 L448 80 "
                   "L432 80 L432 220 A92 92 0 0 1 248 220 L248 80 Z",
                   fill=WATER, sw=1.4))
    o.append(_line(232, 80, 248, 80, sw=1.3))
    o.append(_line(432, 80, 448, 80, sw=1.3))
    # Flow through the U.
    o.append(A("b", 240, 110, 240, 186, sw=1.5, color=BLUE))
    o.append(A("b", 300, 320, 380, 320, sw=1.5, color=BLUE))
    o.append(A("b", 440, 186, 440, 110, sw=1.5, color=BLUE))
    o.append(T(240, 62, "Flow in (V m/s)", 10))
    o.append(A("b", 240, 66, 240, 78, sw=1.0))
    # Rotation axis and angular velocity.
    o.append(_line(340, 44, 340, 336, sw=1.0, dash="6 4", color=GREY))
    o.append(A("b", 340, 64, 340, 44, sw=1.1))
    o.append(T(332, 40, "x", 11, anchor="end"))
    arc = [(340 + 62 * math.cos(math.radians(a)),
            80 + 62 * math.sin(math.radians(a)))
           for a in range(-40, 40, 8)]
    o.append(_poly(arc, color=BLUE, sw=1.3))
    o.append(A("b", arc[-2][0], arc[-2][1], arc[-1][0], arc[-1][1], sw=1.3))
    o.append(T(414, 76, "omega", 11, anchor="start"))
    # Transverse axis and limb length.
    o.append(_line(340, 300, 600, 300, sw=1.0, dash="6 4", color=GREY))
    o.append(A("b", 580, 300, 600, 300, sw=1.1))
    o.append(T(608, 304, "y", 11, anchor="start"))
    o.append(A("b", 474, 80, 474, 220, sw=1.1))
    o.append(_line(466, 80, 482, 80, sw=1.0))
    o.append(_line(466, 220, 482, 220, sw=1.0))
    o.append(T(486, 154, "l", 11, anchor="start"))
    # Corner labels.
    for x, y, lab, ax in ((222, 76, "A", "end"), (222, 234, "B", "end"),
                          (458, 234, "C", "start"), (458, 76, "D", "start")):
        o.append(T(x, y, lab, 11, anchor=ax))
    o.append(T(520, 132, "Torque", 10))
    o.append(A("b", 520, 138, 452, 168, sw=1.0))
    return _caption(
        "".join(o), h,
        "Hình 7.37: Bài toán 12.",
        "Figure 7.37: Problem 12.",
        "Sơ đồ bài toán 12: ống chữ U ABCD quay quanh trục x với tốc độ góc omega, nước chảy với vận tốc V, "
        "chiều dài nhánh l và trục y; lực trên AB và CD sinh mô-men.",
        "Problem 12 schematic: the U-tube ABCD rotates about the x axis at angular speed omega while fluid "
        "flows at velocity V; limb length l and the y axis are shown for the torque on AB and CD.")
