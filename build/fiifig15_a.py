# -*- coding: utf-8 -*-
"""Vector figures 15.1-15.5 for FII Unit 15 (Dissolved Oxygen Sensors)."""
from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _circle, _poly, _path, BLUE, GREY, INK,
)

FIGS, _reg = make_registry("a")


def _hatch(x1, y1, x2, y2, step=10, color=GREY):
    o = []
    y = y1
    while y <= y2:
        o.append(_line(x1, y, x2, y, sw=0.6, color=color))
        y += step
    return "".join(o)


def _lead(x1, y1, x2, y2):
    return _line(x1, y1, x2, y2, sw=0.9, color=GREY)


# ----------------------------------------------------------------- 15.1
@_reg
def fig_f1501():
    tag = "f1501"
    o = [_defs_for(tag)]
    # Panel (a): polarogram family.
    o.append(_rect(60, 60, 250, 190, fill="#ffffff"))
    o.append(A(tag, 60, 250, 312, 250, sw=1.1, color=INK))
    o.append(A(tag, 60, 250, 60, 66, sw=1.1, color=INK))
    o.append(T(185, 47, "Relative current output", 8.6))
    o.append(T(185, 282, "Negative bias voltage", 8.6))
    for i, lab in enumerate(("0.0", "0.2", "0.4", "0.6", "0.8")):
        x = 78 + i * 46
        o.append(_line(x, 250, x, 245, sw=0.9))
        o.append(T(x, 261, lab, 7.6))
    levels = [
        ("1.5", 228, 92), ("7", 207, 104), ("12", 184, 118),
        ("17", 153, 134), ("% Oxygen = 21", 121, 150),
    ]
    for lab, plateau, end in levels:
        o.append(_path("M 85,246 C 125,244 138,%d 170,%d L 258,%d C 274,%d 282,%d 292,%d"
                       % (plateau, plateau, plateau, plateau, end, end),
                       sw=1.35, color=INK))
        o.append(T(170, plateau - 7, lab, 7.6, anchor="end"))
    o.append(T(185, 296, "(a)", 9))
    # Panel (b): calibration curve.
    o.append(_rect(370, 60, 250, 190, fill="#ffffff"))
    o.append(A(tag, 370, 250, 622, 250, sw=1.1, color=INK))
    o.append(A(tag, 370, 250, 370, 66, sw=1.1, color=INK))
    o.append(T(494, 282, "% Oxygen", 8.6))
    o.append(T(494, 47, "Relative current output", 8.6))
    for i, lab in enumerate(("0", "5", "10", "15", "20")):
        x = 380 + i * 47
        o.append(_line(x, 250, x, 245, sw=0.9))
        o.append(T(x, 261, lab, 7.6))
    for y in (225, 197, 169, 141, 113):
        o.append(_line(380, y, 590, y, sw=0.7, dash="4 4", color=GREY))
    o.append(_line(385, 242, 600, 88, sw=1.3, color=INK))
    for x, y in ((405, 226), (452, 198), (499, 170), (546, 142), (590, 113)):
        o.append(_circle(x, y, 4, fill="#ffffff", sw=1.1))
    o.append(T(525, 225, "Bias voltage = 0.7 V", 7.8, anchor="end"))
    o.append(T(495, 296, "(b)", 9))
    return _caption("".join(o), 300,
                    "Hình 15.1 · (a) Đồ thị phân cực và (b) đường hiệu chuẩn.",
                    "Figure 15.1 · (a) Polarogram and (b) calibration curve.",
                    "Hai bảng: (a) họ đường phân cực theo điện áp phân cực âm với các mức oxy 21, 17, "
                    "12, 7 và 1.5 phần trăm; (b) đường hiệu chuẩn tuyến tính theo phần trăm oxy tại "
                    "điện áp phân cực 0.7 V.",
                    "Two panels: (a) polarogram curves versus negative bias voltage for oxygen levels "
                    "21, 17, 12, 7 and 1.5 percent; (b) a linear calibration curve versus percent "
                    "oxygen at a bias voltage of 0.7 V.")


# ----------------------------------------------------------------- 15.2
@_reg
def fig_f1502():
    tag = "f1502"
    o = [_defs_for(tag)]
    o.append(_rect(250, 130, 175, 225, fill="#ffffff"))
    o.append(_rect(268, 155, 42, 175, fill="#eef3fb"))
    o.append(_hatch(269, 160, 309, 327))
    o.append(_rect(350, 285, 16, 52, fill="#ffffff"))
    o.append(_rect(368, 155, 12, 182, fill="#f2f2f2"))
    o.append(_hatch(369, 160, 379, 335, step=8))
    o.append(_hatch(316, 190, 347, 330, step=12))
    o.append(_line(255, 340, 420, 340, sw=2.0))
    o.append(_poly([(250, 130), (238, 145), (250, 155)], fill="#ffffff", sw=1.0, close=True))
    o.append(_poly([(425, 130), (437, 145), (425, 155)], fill="#ffffff", sw=1.0, close=True))
    o.append(_line(350, 130, 350, 76, sw=1.2))
    o.append(_line(350, 76, 500, 76, sw=1.2))
    o.append(_line(422, 64, 422, 88, sw=1.8))
    o.append(_line(434, 68, 434, 84, sw=1.0))
    o.append(_circle(530, 100, 22, fill="#ffffff", sw=1.2))
    o.append(T(530, 105, "A", 11))
    o.append(_line(552, 100, 552, 150, sw=1.2))
    o.append(_line(552, 150, 380, 150, sw=1.2))
    o.append(_line(380, 150, 380, 180, sw=1.2))
    o.append(T(568, 104, "Ammeter", 9, anchor="start"))
    o.append(_lead(310, 210, 455, 198))
    o.append(T(462, 202, "Electrolyte", 9, anchor="start"))
    o.append(_lead(292, 235, 455, 229))
    o.append(T(462, 233, "Anode", 9, anchor="start"))
    o.append(_lead(374, 270, 455, 262))
    o.append(T(462, 266, "Insulation", 9, anchor="start"))
    o.append(_lead(410, 340, 455, 298))
    o.append(T(462, 302, "Membrane", 9, anchor="start"))
    o.append(_lead(358, 325, 455, 332))
    o.append(T(462, 336, "Cathode", 9, anchor="start"))
    return _caption("".join(o), 390,
                    "Hình 15.2 · Điện cực phân cực.",
                    "Figure 15.2 · Polarographic electrode.",
                    "Điện cực phân cực gồm anôt, catôt, chất điện giải, lớp cách điện và màng, nối với "
                    "nguồn và ampe kế theo sơ đồ cắt ngang.",
                    "Cross-section of a polarographic electrode with anode, cathode, electrolyte, "
                    "insulation and membrane connected to a bias source and ammeter.")


# ----------------------------------------------------------------- 15.3
@_reg
def fig_f1503():
    tag = "f1503"
    o = [_defs_for(tag)]
    o.append(_rect(250, 140, 175, 210, fill="#ffffff"))
    o.append(_rect(268, 165, 42, 160, fill="#eef3fb"))
    o.append(_hatch(269, 170, 309, 322))
    o.append(_rect(350, 288, 16, 46, fill="#ffffff"))
    o.append(_rect(368, 165, 12, 171, fill="#f2f2f2"))
    o.append(_hatch(369, 170, 379, 333, step=8))
    o.append(_hatch(316, 200, 347, 325, step=12))
    o.append(_line(255, 340, 420, 340, sw=2.0))
    o.append(_poly([(250, 140), (238, 153), (250, 164)], fill="#ffffff", sw=1.0, close=True))
    o.append(_poly([(425, 140), (437, 153), (425, 164)], fill="#ffffff", sw=1.0, close=True))
    o.append(_line(350, 140, 350, 100, sw=1.2))
    o.append(_line(350, 100, 500, 100, sw=1.2))
    o.append(_circle(530, 100, 22, fill="#ffffff", sw=1.2))
    o.append(T(530, 105, "A", 11))
    o.append(T(568, 104, "Ammeter", 9, anchor="start"))
    o.append(_line(552, 100, 552, 160, sw=1.2))
    o.append(_line(552, 160, 380, 160, sw=1.2))
    o.append(_lead(310, 215, 455, 205))
    o.append(T(462, 209, "Electrolyte", 9, anchor="start"))
    o.append(_lead(292, 240, 455, 236))
    o.append(T(462, 240, "Anode", 9, anchor="start"))
    o.append(_lead(374, 275, 455, 269))
    o.append(T(462, 273, "Insulation", 9, anchor="start"))
    o.append(_lead(410, 340, 455, 302))
    o.append(T(462, 306, "Membrane", 9, anchor="start"))
    o.append(_lead(358, 322, 455, 338))
    o.append(T(462, 342, "Cathode", 9, anchor="start"))
    return _caption("".join(o), 390,
                    "Hình 15.3 · Điện cực galvanic.",
                    "Figure 15.3 · Galvanic electrode.",
                    "Điện cực galvanic có cặp anôt và catôt tự phát điện áp, không cần nguồn ngoài; "
                    "gồm chất điện giải, lớp cách điện, màng và ampe kế.",
                    "Galvanic electrode whose anode and cathode pair generates its own voltage "
                    "without an external source, with electrolyte, insulation, membrane and "
                    "ammeter.")


# ----------------------------------------------------------------- 15.4
@_reg
def fig_f1504():
    tag = "f1504"
    o = [_defs_for(tag)]
    o.append(_rect(210, 100, 16, 155, fill="#f2f2f2"))
    for y in range(104, 255, 8):
        o.append(_line(210, y, 226, y + 6, sw=0.6, color=GREY))
    o.append(_rect(226, 100, 154, 155, fill="#ffffff"))
    o.append(_line(226, 255, 560, 255, sw=1.3))
    o.append(A(tag, 226, 255, 226, 90, sw=1.1))
    o.append(A(tag, 380, 255, 380, 90, sw=1.1))
    o.append(_line(226, 255, 380, 120, sw=1.5, color=BLUE))
    o.append(A(tag, 550, 120, 470, 120, sw=1.1))
    o.append(T(560, 124, "p₀", 9, anchor="start"))
    o.append(A(tag, 226, 255, 570, 255, sw=1.1))
    o.append(T(575, 259, "x", 9, anchor="start"))
    o.append(T(218, 86, "Cathode", 8.8))
    o.append(T(303, 86, "Membrane", 8.8))
    o.append(T(470, 86, "Liquid", 8.8))
    o.append(T(210, 274, "x = 0", 8.8))
    o.append(T(380, 274, "x = T_m", 8.8))
    o.append(T(303, 147, "Electrolyte", 8.6))
    return _caption("".join(o), 300,
                    "Hình 15.4 · Mô hình điện cực một lớp.",
                    "Figure 15.4 · One-layer electrode model.",
                    "Mô hình một lớp gồm catôt tại x = 0, màng dày T<sub>m</sub> và chất lỏng có áp suất "
                    "riêng p₀; phân bố áp suất là đường thẳng.",
                    "One-layer model with cathode at x = 0, a membrane of thickness T_m and liquid "
                    "at partial pressure p_0; the pressure profile is linear.")


# ----------------------------------------------------------------- 15.5
@_reg
def fig_f1505():
    tag = "f1505"
    o = [_defs_for(tag)]
    o.append(_rect(180, 95, 16, 185, fill="#f2f2f2"))
    for y in range(100, 280, 8):
        o.append(_line(180, y, 196, y + 6, sw=0.6, color=GREY))
    o.append(_rect(196, 95, 54, 185, fill="#ffffff"))
    o.append(_rect(250, 95, 150, 185, fill="#ffffff"))
    o.append(_rect(400, 95, 80, 185, fill="#ffffff"))
    o.append(_line(196, 280, 580, 280, sw=1.3))
    o.append(_poly([(196, 280), (250, 250), (400, 150), (480, 128), (580, 128)], sw=1.6, color=BLUE))
    o.append(_line(480, 128, 480, 280, sw=0.8, dash="4 4", color=GREY))
    o.append(A(tag, 570, 128, 490, 128, sw=1.1))
    o.append(T(580, 132, "p₀", 9, anchor="start"))
    o.append(A(tag, 196, 280, 590, 280, sw=1.1))
    o.append(T(595, 284, "x", 9, anchor="start"))
    o.append(T(222, 86, "Electrolyte", 8.6))
    o.append(T(325, 86, "Membrane", 8.6))
    o.append(T(440, 86, "Liquid", 8.6))
    o.append(T(232, 255, "P_e", 8.6))
    o.append(T(335, 172, "P_m", 8.6))
    for a, b, lab in ((196, 250, "T_e"), (250, 400, "T_m"), (400, 480, "T_L")):
        o.append(A(tag, a, 295, b, 295, sw=0.9))
        o.append(A(tag, b, 295, a, 295, sw=0.9))
        o.append(T((a + b) / 2.0, 305, lab, 8.4))
    return _caption("".join(o), 330,
                    "Hình 15.5 · Mô hình điện cực ba lớp.",
                    "Figure 15.5 · Three-layer electrode model.",
                    "Mô hình ba lớp gồm chất điện giải T<sub>e</sub>, màng T<sub>m</sub> và màng chất "
                    "lỏng T<sub>L</sub>, với đường phân bố áp suất gồm ba đoạn và p₀ ở chất lỏng.",
                    "Three-layer model with electrolyte T_e, membrane T_m and liquid film T_L, a "
                    "piecewise-linear pressure profile and p_0 in the bulk liquid.")
