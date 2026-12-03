# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 6, figures 6.10-6.17."""
from fiifig06_common import (make_registry, esc, T, _defs_for, A, _res, _bat,
                             _coil, _cap_across, _cap_series, _opamp, _axes,
                             _caption, _rect, _line, _circle, _ellipse, _poly,
                             _path, svg, BLUE, GREEN, GREY, INK, RED)

FIGS, _reg = make_registry("b")

HATCH = "url(#b_h6)"


@_reg
def fig_f0610():
    h = 390
    o = [_defs_for("b")]

    # Bulb B, mercury filled.
    o.append(_circle(170, 265, 42, fill=HATCH, sw=1.4))
    # Measurement capillary C, closed at top, mercury up to mark 2.
    o.append(_path("M163 226 L163 160 A7 7 0 0 1 177 160 L177 226 Z",
                   fill="#fff", sw=1.3))
    o.append(_rect(164, 188, 12, 38, fill=HATCH, sw=0, stroke="none"))
    o.append(_ellipse(170, 188, 6, 2.5, fill=HATCH, sw=0.8))
    for i in range(5):
        y = 162 + i * 12
        o.append(_line(179, y, 190, y, sw=1.0))
        o.append(T(200, y + 3, str(i), 10))
    o.append(T(146, 196, "C", 11))
    o.append(T(119, 270, "B", 11))

    # Reference capillary: narrow U-tube, right limb goes up to vacuum.
    o.append(_path("M300 170 L300 250 L340 250 L340 95 L328 95 "
                   "L328 238 L312 238 L312 170 Z", fill="#fff", sw=1.3))
    o.append(_rect(301, 238, 38, 11, fill=HATCH, sw=0, stroke="none"))
    o.append(_rect(329, 170, 10, 70, fill=HATCH, sw=0, stroke="none"))
    for i in range(5):
        y = 180 + i * 14
        o.append(_line(288, y, 299, y, sw=1.0))
    o.append(A("b", 340, 112, 340, 98, sw=1.2))
    o.append(T(352, 92, "To vacuum, p", 11, anchor="start"))

    # Diagonal mercury connection from the bulb to the reference capillary.
    o.append(_poly([(182, 294), (188, 307), (352, 252), (346, 239)],
                   fill=HATCH, sw=1.3, close=True))

    # Flexible tube from the bulb bottom to the movable reservoir.
    o.append(_rect(164, 300, 12, 40, fill=HATCH))
    o.append(_rect(170, 328, 336, 12, fill=HATCH))
    o.append(_rect(494, 189, 12, 151, fill=HATCH))
    o.append(T(212, 321, "0p", 11))
    o.append(A("b", 556, 285, 528, 285, sw=1.1))
    o.append(T(585, 289, "Flexible tube", 11, anchor="middle"))

    # Movable reservoir with open neck.
    o.append(_path("M520 120 C516 138 500 148 500 168 L500 205 L580 205 "
                   "L580 168 C580 148 564 138 560 120", fill="#fff", sw=1.3))
    o.append(_rect(501, 170, 78, 34, fill=HATCH, sw=0, stroke="none"))
    o.append(_line(500, 170, 580, 170, sw=1.2))
    o.append(T(540, 226, "Movable reservoir", 11))

    # Zero-level alignment line.
    o.append(_line(340, 170, 498, 170, sw=1.0, dash="5 4", color=GREY))

    return _caption(
        "".join(o), h,
        "Hình 6.10: Đồng hồ McLeod.",
        "Figure 6.10: McLeod gauge.",
        "Sơ đồ đồng hồ McLeod với bình chứa thủy ngân di động, bóng B, "
        "mao quản đo C có thang 0 đến 4, mao quản chuẩn, Opening 0p và kết nối chân không.",
        "Schematic McLeod gauge with movable mercury reservoir, bulb B, measuring "
        "capillary C with scale 0 to 4, reference capillary, opening 0p and vacuum connection.")


@_reg
def fig_f0611():
    h = 280
    o = [_defs_for("b")]

    o.append(_circle(340, 135, 86, fill="#fff", sw=1.5))
    o.append(_coil(340, 135, "b", turns=5, w=28, h=64, color=INK))
    # Leads from the filament to the bridge terminals.
    o.append(_line(340, 103, 340, 85, sw=1.2))
    o.append(_line(340, 85, 258, 85, sw=1.2))
    o.append(_line(340, 167, 340, 185, sw=1.2))
    o.append(_line(340, 185, 258, 185, sw=1.2))
    o.append(_circle(252, 85, 5, fill="#fff"))
    o.append(_circle(252, 185, 5, fill="#fff"))
    o.append(T(150, 132, "To bridge", 11))
    o.append(T(150, 146, "circuit", 11))

    # Two side ports to the vacuum space.
    o.append(_line(410, 110, 486, 110, sw=1.3))
    o.append(_line(424, 160, 486, 160, sw=1.3))
    o.append(T(565, 129, "To vacuum", 11))
    o.append(T(565, 143, "space", 11))

    return _caption(
        "".join(o), h,
        "Hình 6.11: Sơ đồ đồng hồ Pirani.",
        "Figure 6.11: Schematic of Pirani gauge.",
        "Sơ đồ đồng hồ Pirani: dây tóc trong vỏ chân không, hai đầu nối tới mạch cầu "
        "và hai cổng dẫn tới không gian chân không.",
        "Schematic Pirani gauge: filament inside a vacuum envelope, two leads to a "
        "bridge circuit and two ports to the vacuum space.")


@_reg
def fig_f0612():
    h = 320
    o = [_defs_for("b")]

    left, top, bottom = (230, 170), (330, 80), (330, 260)
    # Supply battery on the left branch.
    o.append(_line(170, 80, 330, 80, sw=1.3))
    o.append(_line(170, 260, 330, 260, sw=1.3))
    o.append(_line(170, 80, 170, 150, sw=1.3))
    o.append(_line(170, 160, 170, 260, sw=1.3))
    o.append(_line(156, 150, 184, 150, sw=1.6))
    o.append(_line(162, 160, 178, 160, sw=1.6))

    # Bridge arms.
    o.append(_line(230, 170, 254, 134, sw=1.3))
    o.append(_line(306, 116, 330, 80, sw=1.3))
    o.append(_line(230, 170, 254, 206, sw=1.3))
    o.append(_line(306, 224, 330, 260, sw=1.3))
    # Compensating and measuring elements.
    o.append(_ellipse(280, 125, 27, 19, fill="#fff"))
    o.append(_res(280, 125, 40, length=32, amp=4))
    o.append(_ellipse(280, 215, 27, 19, fill="#fff"))
    o.append(_res(280, 215, -40, length=32, amp=4))
    o.append(T(245, 209, "p", 11))

    # Right-hand arms and balance potentiometer.
    o.append(_line(330, 80, 352, 99, sw=1.3))
    o.append(_res(386, 118, -45, length=46, amp=5))
    o.append(_line(414, 141, 445, 145, sw=1.3))
    o.append(_line(330, 260, 352, 241, sw=1.3))
    o.append(_res(386, 222, 45, length=46, amp=5))
    o.append(_line(414, 199, 445, 195, sw=1.3))
    o.append(_res(445, 170, 90, length=48, amp=6, color=BLUE))

    # Detector D between the left vertex and the potentiometer wiper.
    o.append(_circle(330, 170, 18, fill="#fff", sw=1.4))
    o.append(T(330, 174, "D", 12))
    o.append(_line(230, 170, 312, 170, sw=1.3))
    o.append(_line(348, 170, 420, 170, sw=1.3))
    o.append(A("b", 420, 170, 438, 170, sw=1.2, color=BLUE))

    o.append(T(280, 38, "Compensating element", 10))
    o.append(T(280, 52, "(evacuated and sealed)", 10))
    o.append(A("b", 280, 58, 280, 104, sw=1.1))
    o.append(T(270, 296, "Measuring element", 10))
    o.append(A("b", 272, 285, 277, 238, sw=1.1))
    o.append(T(555, 174, "Balance potentiometer", 10))

    return _caption(
        "".join(o), h,
        "Hình 6.12: Mạch cầu đo áp suất thấp bằng đồng hồ Pirani.",
        "Figure 6.12: Bridge circuit for measurement of low pressure by Pirani gauge.",
        "Mạch cầu đo áp suất thấp gồm phần tử đo Pirani, phần tử bù đã hàn kín, "
        "biến trở cân bằng, đầu dò D và áp suất p.",
        "Bridge circuit for low-pressure measurement with Pirani measuring element, "
        "sealed compensating element, balance potentiometer, detector D and pressure p.")


@_reg
def fig_f0613():
    h = 300
    o = [_defs_for("b")]

    x0, y0, x1, yt = 140, 245, 540, 55
    o.append(_line(x0, y0, 540, y0, sw=1.3))
    o.append(A("b", 515, y0, 540, y0, sw=1.1))
    o.append(_line(x0, y0, x0, yt, sw=1.3))
    o.append(A("b", x0, 80, x0, yt, sw=1.1))
    o.append(T(552, 249, "Pressure, torr", 10, anchor="start"))
    o.append(T(120, 92, "Bridge", 10, anchor="end"))
    o.append(T(120, 106, "unbalance", 10, anchor="end"))
    o.append(T(120, 120, "current, μA", 10, anchor="end"))

    # Ticks: pressure 0..1.2 torr, current 0..220 microamp.
    sx = 400.0 / 1.2
    sy = 190.0 / 220.0
    for val in (0.5, 1):
        px = x0 + val * sx
        o.append(_line(px, y0, px, y0 + 5, sw=1.0))
        o.append(T(px, y0 + 19, str(val), 10))
    for val in (100, 200):
        py = y0 - val * sy
        o.append(_line(x0 - 5, py, x0, py, sw=1.0))
        o.append(T(x0 - 10, py + 3, str(val), 10, anchor="end"))

    pts = []
    for i in range(81):
        p = 1.2 * i / 80.0
        v = 230.0 * (1.0 - __import__("math").exp(-1.5 * p))
        pts.append((x0 + p * sx, y0 - v * sy))
    o.append(_poly(pts, color=BLUE, sw=2.0))

    return _caption(
        "".join(o), h,
        "Hình 6.13: Dòng mất cân bằng của cầu.",
        "Figure 6.13: Unbalance current of the bridge.",
        "Đồ thị dòng mất cân bằng của cầu theo áp suất, tăng nhanh rồi bão hòa; "
        "trục tung 100 và 200 μA, trục hoành 0,5 và 1 torr.",
        "Graph of bridge unbalance current versus pressure, rising then saturating; "
        "y-axis marks 100 and 200 microamp, x-axis marks 0.5 and 1 torr.")


@_reg
def fig_f0614():
    h = 400
    o = [_defs_for("b")]

    # Glass envelope with rounded bottom.
    o.append(_path("M210 100 L210 310 A40 18 0 0 1 290 310 L290 100",
                   fill="#fff", sw=1.4))
    o.append(_line(210, 100, 290, 100, sw=1.4))
    o.append(_rect(240, 72, 20, 28, fill="#fff", sw=1.4))
    o.append(T(250, 52, "pi", 11))
    o.append(A("b", 250, 58, 250, 74, sw=1.1))

    # Hot metal strip and welded thermocouple junction.
    o.append(_rect(248, 160, 8, 130, fill="#e9e9e9", sw=1.2))
    o.append(_circle(252, 212, 4, fill=INK, sw=0))
    o.append(_line(252, 212, 234, 228, sw=1.2))
    o.append(_line(252, 212, 270, 228, sw=1.2))
    o.append(_line(234, 228, 234, 330, sw=1.2))
    o.append(_line(270, 228, 270, 330, sw=1.2))
    # mV readout.
    o.append(_rect(228, 344, 48, 32, fill="#fff", sw=1.3))
    o.append(T(252, 364, "mV", 11))
    o.append(_line(234, 330, 234, 344, sw=1.2))
    o.append(_line(270, 330, 270, 344, sw=1.2))

    # Heating-current circuit: strip -> mA -> battery -> adjustable resistor.
    o.append(_line(252, 160, 252, 88, sw=1.2))
    o.append(_line(252, 88, 364, 88, sw=1.2))
    o.append(_circle(382, 88, 18, fill="#fff", sw=1.4))
    o.append(T(382, 92, "mA", 11))
    o.append(_line(400, 88, 470, 88, sw=1.2))
    o.append(_line(470, 88, 470, 145, sw=1.2))
    o.append(_line(458, 145, 482, 145, sw=1.7))
    o.append(_line(462, 153, 478, 153, sw=1.7))
    o.append(_line(470, 153, 470, 270, sw=1.2))
    o.append(_line(470, 270, 410, 270, sw=1.2))
    o.append(_res(378, 270, 0, length=46, amp=5, color=BLUE))
    o.append(_line(355, 270, 296, 270, sw=1.2))
    o.append(_line(296, 270, 296, 286, sw=1.2))
    o.append(_line(296, 286, 256, 286, sw=1.2))
    o.append(T(378, 302, "Adjust heating", 9))
    o.append(T(378, 314, "current", 9))

    o.append(T(96, 140, "Cold surface", 10))
    o.append(T(96, 154, "(glass tube)", 10))
    o.append(A("b", 156, 148, 208, 148, sw=1.1))
    o.append(T(104, 208, "Hot surface", 10))
    o.append(A("b", 160, 205, 246, 205, sw=1.1))

    return _caption(
        "".join(o), h,
        "Hình 6.14: Đồng hồ nhiệt điện.",
        "Figure 6.14: Thermocouple gauge.",
        "Đồng hồ nhiệt điện với bề mặt nóng là dải kim loại, cặp nhiệt hàn vào dải, "
        "mạch dòng đốt nóng có mA và chỉnh dòng, đầu đọc mV và áp suất pi.",
        "Thermocouple gauge with a hot metal strip and welded thermocouple, a mA "
        "heating-current circuit with adjustment, a mV readout and pressure pi.")


@_reg
def fig_f0615():
    h = 360
    o = [_defs_for("b")]

    # Glass vessel.
    o.append(_rect(230, 110, 240, 150, fill="#fff", sw=1.4))
    # Cathode (filament wedge).
    o.append(_poly([(250, 143), (328, 143), (346, 157), (328, 171), (250, 171)],
                   fill="#eef3fb", sw=1.3, close=True))
    o.append(T(286, 134, "Cathode", 10))
    # Grid / ion collector.
    o.append(_line(350, 110, 350, 260, sw=1.3, dash="5 4", color=BLUE))
    o.append(T(350, 70, "Grid or ion", 10))
    o.append(T(350, 84, "collector", 10))
    o.append(A("b", 350, 90, 350, 107, sw=1.1))
    # Plate / electron collector.
    o.append(_line(450, 135, 450, 200, sw=1.4))
    o.append(T(540, 128, "Plate or electron", 10))
    o.append(T(540, 142, "collector", 10))
    o.append(A("b", 494, 149, 455, 156, sw=1.1))

    # Filament heating circuit, 6 V with adjustable resistor.
    o.append(_line(250, 143, 130, 143, sw=1.2))
    o.append(_line(130, 143, 130, 165, sw=1.2))
    o.append(_res(130, 180, 90, length=30, amp=5, color=BLUE))
    o.append(_line(130, 195, 130, 200, sw=1.2))
    o.append(_line(130, 200, 130, 320, sw=1.2))
    o.append(_line(117, 200, 143, 200, sw=1.7))
    o.append(_line(121, 208, 139, 208, sw=1.7))
    o.append(T(154, 208, "6 V", 10))
    o.append(T(116, 104, "Set cathode", 9))
    o.append(T(116, 116, "filament", 9))
    o.append(T(116, 128, "current", 9))
    o.append(_line(250, 171, 180, 171, sw=1.2))
    o.append(_line(180, 171, 180, 320, sw=1.2))

    # Ground node and common rail.
    o.append(_line(100, 320, 180, 320, sw=1.2))
    o.append(_line(100, 320, 100, 326, sw=1.2))
    o.append(_line(90, 326, 110, 326, sw=1.2))
    o.append(_line(94, 331, 106, 331, sw=1.1))
    o.append(_line(98, 336, 102, 336, sw=1.0))

    # 20 V supply and ion-current meter.
    o.append(_line(180, 320, 250, 320, sw=1.2))
    o.append(_line(250, 310, 250, 330, sw=1.7))
    o.append(_line(260, 314, 260, 326, sw=1.7))
    o.append(T(255, 348, "20 V", 10))
    o.append(_line(260, 320, 334, 320, sw=1.2))
    o.append(_line(350, 260, 350, 274, sw=1.2))
    o.append(_circle(350, 290, 16, fill="#fff", sw=1.4))
    o.append(_line(344, 296, 354, 284, sw=1.2, color=BLUE))
    o.append(_line(350, 306, 350, 320, sw=1.2))
    o.append(T(382, 294, "i, μA", 10, anchor="start"))

    # 400 V supply and electron-current meter.
    o.append(_line(260, 320, 430, 320, sw=1.2))
    o.append(_line(430, 309, 430, 331, sw=1.7))
    o.append(_line(440, 313, 440, 327, sw=1.7))
    o.append(T(435, 348, "400 V", 10))
    o.append(_line(440, 320, 560, 320, sw=1.2))
    o.append(_line(450, 200, 560, 200, sw=1.2))
    o.append(_line(560, 200, 560, 274, sw=1.2))
    o.append(_circle(560, 290, 16, fill="#fff", sw=1.4))
    o.append(_line(554, 296, 564, 284, sw=1.2, color=BLUE))
    o.append(T(592, 294, "ie, mA", 10, anchor="start"))

    o.append(T(280, 92, "pi", 11))
    o.append(A("b", 280, 98, 280, 108, sw=1.1))

    return _caption(
        "".join(o), h,
        "Hình 6.15: Sơ đồ đồng hồ ion hóa.",
        "Figure 6.15: Schematic of ionisation gauge.",
        "Sơ đồ đồng hồ ion hóa với catốt nóng, lưới thu ion, bản thu electron, "
        "mạch đốt catốt 6 V, nguồn 20 V và 400 V, đồng hồ i μA và ie mA, áp suất pi.",
        "Schematic ionisation gauge with heated cathode, ion collector grid, electron "
        "collector plate, 6 V filament circuit, 20 V and 400 V supplies, i microamp "
        "and ie milliamp meters, and pressure pi.")


@_reg
def fig_f0616():
    h = 340
    o = [_defs_for("b")]

    # Vacuum chamber.
    o.append(_rect(200, 50, 300, 250, fill="#fbfaf7", sw=1.3))
    o.append(T(352, 40, "pi", 11))
    o.append(A("b", 352, 44, 352, 55, sw=1.1))

    # Two fixed heated plates with heater stubs.
    o.append(_rect(240, 120, 30, 130, fill=HATCH, sw=1.3))
    o.append(_rect(430, 120, 30, 130, fill=HATCH, sw=1.3))
    for x in (246, 252, 258, 264):
        o.append(_line(x, 112, x, 120, sw=1.0))
        o.append(_line(x, 250, x, 258, sw=1.0))
    for x in (436, 442, 448, 454):
        o.append(_line(x, 112, x, 120, sw=1.0))
        o.append(_line(x, 250, x, 258, sw=1.0))
    o.append(T(108, 200, "Fixed heated", 10))
    o.append(T(108, 214, "plate", 10))
    o.append(A("b", 178, 207, 238, 207, sw=1.1))
    o.append(T(556, 176, "Fixed heated", 10))
    o.append(T(556, 190, "plate", 10))
    o.append(A("b", 542, 183, 462, 183, sw=1.1))

    # Movable vane, springs and mirror.
    o.append(_rect(312, 150, 88, 80, fill=HATCH, sw=1.3))
    o.append(_res(356, 99, 90, length=48, amp=6, color=BLUE))
    o.append(_line(356, 123, 356, 150, sw=1.1))
    o.append(_res(356, 272, 90, length=44, amp=6, color=BLUE))
    o.append(_line(356, 250, 356, 294, sw=1.1))
    o.append(_rect(360, 140, 30, 9, fill="#fff", sw=1.2))
    o.append(T(414, 132, "Mirror", 10))
    o.append(A("b", 410, 138, 390, 143, sw=1.1))
    o.append(T(350, 325, "Movable vane", 10))
    o.append(A("b", 350, 313, 350, 233, sw=1.1))

    # Light source, ray and scale.
    o.append(_circle(132, 248, 13, fill="#fff", sw=1.3))
    o.append(_line(121, 240, 143, 256, sw=1.1))
    o.append(A("b", 143, 242, 362, 144, sw=1.1, color=RED))
    o.append(A("b", 362, 146, 168, 278, sw=1.1, color=RED))
    o.append(_path("M118 292 Q142 268 172 280", sw=1.3))
    for i in range(7):
        t = i / 6.0
        x = 120 + 50 * t
        y = 289 - 14 * t + 8 * t * t
        o.append(_line(x, y, x - 3, y - 5, sw=0.9))
    o.append(T(110, 316, "Scale", 10))

    # Free-path annotation.
    o.append(T(106, 116, "Less than", 10))
    o.append(T(106, 130, "mean free", 10))
    o.append(T(106, 144, "path", 10))
    o.append(A("b", 204, 136, 300, 158, sw=1.1))

    return _caption(
        "".join(o), h,
        "Hình 6.16: Sơ đồ đồng hồ Knudsen.",
        "Figure 6.16: Schematic of a Knudsen gauge.",
        "Sơ đồ đồng hồ Knudsen gồm hai bản nóng cố định, cánh di động giữ bằng lò xo, "
        "gương và tia sáng chiếu vào thang, khoảng cách nhỏ hơn quãng tự do trung bình, áp suất pi.",
        "Schematic Knudsen gauge with two fixed heated plates, a spring-restrained "
        "movable vane, mirror and light pointer to a scale, spacing less than mean "
        "free path, and pressure pi.")


@_reg
def fig_f0617():
    h = 400
    cx, cy = 340, 200
    o = [_defs_for("b")]

    o.append(_circle(cx, cy, 150, fill="#fff", sw=1.5))
    o.append(_circle(cx, cy, 135, fill="none", sw=1.3))
    o.append(_circle(cx, cy, 85, fill="none", sw=1.1, dash="4 4"))
    # Centre lines.
    o.append(_line(100, cy, 580, cy, sw=1.0, dash="6 4", color=GREY))
    o.append(_line(cx, 55, cx, 345, sw=1.0, dash="6 4", color=GREY))

    # Outer ring of circles, six positions as in the source.
    import math as _m
    for ang in (90, 30, -30, -90, -150, 150):
        a = _m.radians(ang)
        o.append(_circle(cx + 135 * _m.cos(a), cy - 135 * _m.sin(a), 12,
                         fill="#fff", sw=1.2))

    # Four strain gauges.
    for gx, gy, lab, ly in ((cx, 157, "1", 145), (cx, 215, "3", 237),
                            (228, cy, "2", 184), (452, cy, "4", 184)):
        o.append(_rect(gx - 9, gy - 6, 18, 12, fill="#fff", sw=1.2))
        o.append(T(gx, ly, lab, 11))

    # Radial dimensions.
    o.append(A("b", cx, cy, 406, 167, sw=1.2))
    o.append(T(420, 168, "rt", 11, anchor="start"))
    o.append(A("b", cx, cy, 244, 268, sw=1.2))
    o.append(T(230, 278, "rr", 11))

    return _caption(
        "".join(o), h,
        "Hình 6.17: Bài toán 1.",
        "Figure 6.17: Problem 1.",
        "Màng tròn với bốn cảm biến biến dạng: 1 và 3 gần tâm, 2 và 4 trên đường kính ngang; "
        "vòng tròn ngoài, vòng tròn đứt nét và bán kính rt, rr.",
        "Circular diaphragm with four strain gauges: 1 and 3 near the centre, 2 and 4 "
        "on the horizontal diameter; outer ring of circles, dashed inner circle and "
        "radii rt and rr.")
