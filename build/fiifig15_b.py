# -*- coding: utf-8 -*-
"""Vector figures 15.6-15.10 for FII Unit 15 (Dissolved Oxygen Sensors)."""
from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _circle, _poly, _path, GREY, INK,
)

FIGS, _reg = make_registry("b")


def _hatch(x1, y1, x2, y2, step=10, color=GREY):
    o = []
    y = y1
    while y <= y2:
        o.append(_line(x1, y, x2, y, sw=0.6, color=color))
        y += step
    return "".join(o)


def _cross(x1, y1, x2, y2, step=12, color=GREY):
    o = []
    y = y1
    while y <= y2:
        o.append(_line(x1, y, x2, y + 8, sw=0.6, color=color))
        o.append(_line(x1, y + 8, x2, y, sw=0.6, color=color))
        y += step
    return "".join(o)


def _lead(x1, y1, x2, y2):
    return _line(x1, y1, x2, y2, sw=0.9, color=GREY)


# ----------------------------------------------------------------- 15.6
@_reg
def fig_f1506():
    tag = "f1506"
    o = [_defs_for(tag)]
    o.append(_rect(255, 95, 170, 245, fill="#ffffff"))
    o.append(_path("M 310,95 C 310,55 350,45 390,52 C 420,58 430,72 440,82",
                   sw=1.3))
    o.append(_line(440, 82, 470, 70, sw=1.3))
    o.append(_line(470, 70, 495, 88, sw=1.3))
    o.append(_rect(285, 150, 14, 160, fill="#111111"))
    o.append(_hatch(312, 150, 385, 325, step=9))
    o.append(_rect(335, 326, 46, 10, fill="#eef3fb"))
    o.append(_line(260, 342, 420, 342, sw=2.0))
    o.append(_circle(248, 320, 10, fill="#ffffff", sw=1.1))
    o.append(_circle(432, 320, 10, fill="#ffffff", sw=1.1))
    o.append(_lead(285, 210, 185, 200))
    o.append(T(179, 204, "Anode", 8.6, anchor="end"))
    o.append(T(179, 215, "(Ag–AgCl)", 8.6, anchor="end"))
    o.append(_lead(370, 210, 470, 205))
    o.append(T(477, 209, "Electrolyte", 8.6, anchor="start"))
    o.append(_lead(432, 320, 470, 265))
    o.append(T(477, 269, "O-Ring", 8.6, anchor="start"))
    o.append(_lead(335, 331, 185, 300))
    o.append(T(179, 304, "Cathode (Pt)", 8.6, anchor="end"))
    o.append(_lead(410, 342, 470, 305))
    o.append(T(477, 309, "Membrane", 8.6, anchor="start"))
    return _caption("".join(o), 400,
                    "Hình 15.6 · Điện cực Clark.",
                    "Figure 15.6 · Clark-type electrode.",
                    "Điện cực Clark có catôt đĩa phẳng bằng platinum, anôt Ag–AgCl, chất điện giải, "
                    "vòng O-ring và màng ở đáy; cáp dẫn ra phía trên.",
                    "Clark-type electrode with a flat platinum disk cathode, Ag–AgCl anode, "
                    "electrolyte, O-rings and a bottom membrane, with a cable at the top.")


# ----------------------------------------------------------------- 15.7
@_reg
def fig_f1507():
    tag = "f1507"
    o = [_defs_for(tag)]
    o.append(_rect(270, 105, 140, 245, fill="#ffffff"))
    o.append(_line(305, 75, 305, 105, sw=1.4))
    o.append(_line(360, 75, 360, 105, sw=1.4))
    o.append(_circle(305, 72, 4, fill="#ffffff", sw=1.0))
    o.append(_circle(360, 72, 4, fill="#ffffff", sw=1.0))
    o.append(_rect(268, 320, 24, 22, fill="#f2f2f2"))
    o.append(_rect(388, 320, 24, 22, fill="#f2f2f2"))
    o.append(_rect(310, 320, 26, 22, fill="#111111"))
    o.append(_rect(350, 320, 26, 22, fill="#111111"))
    o.append(_line(270, 350, 410, 350, sw=2.0))
    o.append(_circle(340, 385, 30, fill="#ffffff", sw=1.2))
    o.append(_circle(340, 385, 20, fill="none", sw=1.0))
    o.append(_circle(340, 385, 9, fill="#111111", sw=0.8))
    o.append(_lead(410, 190, 470, 180))
    o.append(T(477, 184, "Plastic casting", 8.6, anchor="start"))
    o.append(_lead(268, 330, 200, 315))
    o.append(T(194, 319, "Plastic collar", 8.6, anchor="end"))
    o.append(_lead(410, 350, 470, 300))
    o.append(T(477, 304, "Membrane", 8.6, anchor="start"))
    o.append(_lead(310, 331, 200, 355))
    o.append(T(194, 359, "Pb anode", 8.6, anchor="end"))
    o.append(_lead(376, 331, 470, 355))
    o.append(T(477, 359, "Ag cathode", 8.6, anchor="start"))
    return _caption("".join(o), 420,
                    "Hình 15.7 · Điện cực Mancy.",
                    "Figure 15.7 · Mancy electrode.",
                    "Điện cực Mancy có vỏ nhựa, cổ nhựa, màng mỏng, anôt chì và catôt bạc; hình tròn "
                    "bên dưới là mặt nhìn từ đáy.",
                    "Mancy electrode with plastic casting and collar, a thin membrane, lead anode "
                    "and silver cathode; the lower circle shows the bottom view.")


# ----------------------------------------------------------------- 15.8
@_reg
def fig_f1508():
    tag = "f1508"
    o = [_defs_for(tag)]
    o.append(_rect(250, 90, 180, 260, fill="#ffffff"))
    o.append(_rect(285, 140, 22, 175, fill="#eef3fb"))
    o.append(_hatch(286, 145, 306, 312, step=8))
    o.append(_rect(315, 140, 46, 175, fill="#f2f2f2"))
    o.append(_cross(316, 145, 360, 310, step=10))
    o.append(_rect(375, 140, 22, 175, fill="#eef3fb"))
    o.append(_hatch(376, 145, 396, 312, step=8))
    o.append(_line(260, 350, 420, 350, sw=2.0))
    o.append(_circle(245, 135, 9, fill="#111111", sw=0.8))
    o.append(_circle(435, 135, 9, fill="#111111", sw=0.8))
    o.append(_circle(245, 335, 9, fill="#111111", sw=0.8))
    o.append(_circle(435, 335, 9, fill="#111111", sw=0.8))
    o.append(_lead(285, 230, 175, 215))
    o.append(T(169, 219, "Membrane", 8.4, anchor="end"))
    o.append(_lead(285, 180, 175, 165))
    o.append(T(169, 169, "Perforated silver", 8.0, anchor="end"))
    o.append(T(169, 179, "tubing cathode", 8.0, anchor="end"))
    o.append(_lead(338, 240, 470, 235))
    o.append(T(477, 239, "Electrolyte", 8.4, anchor="start"))
    o.append(_lead(338, 285, 470, 275))
    o.append(T(477, 279, "Porous lead anode", 8.4, anchor="start"))
    o.append(_lead(245, 335, 175, 325))
    o.append(T(169, 329, "O-Ring", 8.4, anchor="end"))
    return _caption("".join(o), 390,
                    "Hình 15.8 · Điện cực Mackereth.",
                    "Figure 15.8 · Mackereth electrode.",
                    "Điện cực Mackereth gồm ống bạc thủng làm catôt, chì xốp làm anôt, chất điện "
                    "giải, màng và các vòng O-ring.",
                    "Mackereth electrode with perforated silver tubing cathode, porous lead anode, "
                    "electrolyte, membrane and O-rings.")


# ----------------------------------------------------------------- 15.9
@_reg
def fig_f1509():
    tag = "f1509"
    o = [_defs_for(tag)]
    o.append(_rect(270, 95, 140, 280, fill="#ffffff"))
    o.append(_line(330, 75, 330, 115, sw=1.2))
    o.append(_line(330, 75, 355, 60, sw=1.2))
    o.append(_rect(300, 160, 80, 155, fill="#f5f5f5"))
    o.append(_cross(301, 165, 379, 312, step=11))
    o.append(_hatch(301, 318, 379, 345, step=7))
    for x in (305, 320, 335, 350, 365):
        o.append(_circle(x, 358, 5, fill="#ffffff", sw=0.9))
    o.append(_rect(255, 345, 18, 28, fill="#eef3fb"))
    o.append(_rect(407, 345, 18, 28, fill="#eef3fb"))
    o.append(_line(285, 372, 395, 372, sw=2.0))
    o.append(_lead(350, 80, 470, 115))
    o.append(T(477, 119, "Vent hole", 8.6, anchor="start"))
    o.append(_lead(270, 205, 185, 195))
    o.append(T(179, 199, "Glass tube", 8.6, anchor="end"))
    o.append(_lead(380, 230, 470, 220))
    o.append(T(477, 224, "Anode (lead helix)", 8.6, anchor="start"))
    o.append(_lead(380, 285, 470, 270))
    o.append(T(477, 274, "Electrolyte", 8.6, anchor="start"))
    o.append(_lead(255, 355, 185, 340))
    o.append(T(179, 344, "Silicon tubing", 8.6, anchor="end"))
    o.append(_lead(379, 330, 470, 320))
    o.append(T(477, 324, "Glass wool", 8.6, anchor="start"))
    o.append(_lead(285, 372, 185, 375))
    o.append(T(179, 379, "Membrane", 8.6, anchor="end"))
    o.append(_lead(365, 358, 470, 362))
    o.append(T(477, 366, "Cathode (spiral silver)", 8.6, anchor="start"))
    return _caption("".join(o), 420,
                    "Hình 15.9 · Điện cực Borkowski–Johnson.",
                    "Figure 15.9 · Borkowski–Johnson electrode.",
                    "Điện cực Borkowski–Johnson có ống thủy tinh, lỗ thông hơi, anôt chì dạng xoắn, "
                    "chất điện giải, len thủy tinh, catôt bạc xoắn ốc, ống silicon và màng.",
                    "Borkowski–Johnson electrode with glass tube, vent hole, lead-helix anode, "
                    "electrolyte, glass wool, spiral silver cathode, silicon tubing and membrane.")


# ----------------------------------------------------------------- 15.10
@_reg
def fig_f1510():
    tag = "f1510"
    o = [_defs_for(tag)]
    centers = (140, 340, 540)
    for cx in centers:
        o.append(_path("M %d,245 L %d,115 Q %d,88 %d,88 Q %d,88 %d,115 L %d,245 Z"
                       % (cx - 28, cx - 28, cx, cx, cx, cx + 28, cx + 28),
                       fill="#ffffff", sw=1.2))
        y0 = 115 if cx != 540 else 148
        o.append(_rect(cx - 13, y0, 26, 245 - y0, fill="#f2f2f2"))
        for y in range(y0 + 4, 243, 8):
            o.append(_line(cx - 13, y, cx + 13, y + 5, sw=0.6, color=GREY))
    o.append(_path("M 314,118 Q 340,96 366,118", sw=1.1, color=INK))
    o.append(_lead(140, 160, 85, 135))
    o.append(T(79, 139, "Cathode", 8.6, anchor="end"))
    o.append(_lead(368, 180, 425, 150))
    o.append(T(432, 154, "Glass insulation", 8.6, anchor="start"))
    o.append(_lead(366, 118, 425, 95))
    o.append(T(432, 99, "Membrane", 8.6, anchor="start"))
    for cx, lab in zip(centers, ("(a)", "(b)", "(c)")):
        o.append(T(cx, 270, lab, 9.5))
    return _caption("".join(o), 300,
                    "Hình 15.10 · Các dạng catôt vi mô: (a) trần, (b) phủ màng, (c) lõm.",
                    "Figure 15.10 · Different shapes of microcathodes: (a) bare, (b) membrane-covered, (c) recessed.",
                    "Ba dạng catôt vi mô với lớp cách điện thủy tinh: (a) catôt trần, (b) catôt phủ màng "
                    "và (c) catôt lõm bên trong lớp cách điện.",
                    "Three microcathode shapes with glass insulation: (a) bare, (b) membrane-covered "
                    "and (c) recessed inside the insulation.")
