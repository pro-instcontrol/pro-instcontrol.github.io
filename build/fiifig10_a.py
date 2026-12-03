# -*- coding: utf-8 -*-
"""Vector figures 10.1-10.9 for FII Unit 10 (Piezoelectric Sensors).

Figures 10.1-10.5 are crystal lattices, axes and the electroded transducer;
figures 10.6-10.9 are the crystal, measuring and equivalent circuits. All
printed node names, component designators and dimensions are kept legible.
"""
from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption, _res, _cap_across,
    _rect, _line, _circle, _poly, _path,
    BLUE, GREY, INK,
)

FIGS, _reg = make_registry("a")


# ------------------------------------------------------------------ helpers
def _wire(x1, y1, x2, y2, color=INK, sw=1.2):
    return _line(x1, y1, x2, y2, sw=sw, color=color)


def _dash(x1, y1, x2, y2, color=GREY, sw=1.1):
    return _line(x1, y1, x2, y2, sw=sw, dash="4 4", color=color)


def _atom(x, y, sign, label="", lx=0, ly=0, anchor="middle", r=20):
    o = [_circle(x, y, r, fill="#ffffff", sw=1.2)]
    o.append(T(x, y + 6, sign, 14))
    if label:
        o.append(T(x + lx, y + ly, label, 10, anchor=anchor))
    return "".join(o)


def _terminal(x, y):
    return _circle(x, y, 6, fill="#ffffff", sw=1.3)


def _charge_source(x, y, tag):
    """Overlapping double circle used in the printed charge-source symbol."""
    return (_circle(x, y, 25, fill="#ffffff", sw=1.2)
            + _circle(x + 7, y + 5, 17, fill="#ffffff", sw=1.2)
            + A(tag, x - 42, y + 18, x - 42, y - 18, sw=1.1, color=BLUE)
            + T(x - 56, y - 12, "q", 11, anchor="start", color=BLUE))


def _rail_pair(x1, x2, ytop, ybot):
    return (_wire(x1, ytop, x2, ytop) + _wire(x1, ybot, x2, ybot))


# ------------------------------------------------------------------- 10.1
@_reg
def fig_f1001():
    tag = "f1001"
    o = [_defs_for(tag)]
    # hexagonal arrangement of Si (positive) and O (negative) atoms
    for a, b in [((340, 70), (240, 120)), ((240, 120), (240, 180)),
                 ((240, 180), (340, 230)), ((340, 230), (440, 180)),
                 ((440, 180), (440, 120)), ((440, 120), (340, 70))]:
        o.append(_wire(a[0], a[1], b[0], b[1]))
    # crystallographic axes
    o.append(_wire(340, 230, 340, 70))
    o.append(A(tag, 340, 70, 340, 26, color=BLUE))
    o.append(T(352, 27, "x", 11, anchor="start", color=BLUE))
    o.append(_wire(170, 180, 530, 180))
    o.append(A(tag, 498, 180, 530, 180, color=BLUE))
    o.append(T(542, 184, "y", 11, anchor="start", color=BLUE))
    # atoms
    o.append(_atom(340, 70, "+", "Si", 30, -2, "start"))
    o.append(_atom(240, 120, "−", "0", -30, 4, "end"))
    o.append(_atom(440, 120, "−", "0", 30, 4, "start"))
    o.append(_atom(240, 180, "+", "Si", -30, 4, "end"))
    o.append(_atom(440, 180, "+", "Si", 30, 4, "start"))
    o.append(_atom(340, 230, "−", "0", 0, 34))
    return _caption("".join(o), 280,
                    "Hình 10.1 · Cấu trúc sắp xếp các nguyên tử của tinh thể áp điện.",
                    "Figure 10.1 · Arrangement of atoms of a piezoelectric crystal.",
                    "Mạng hình lục giác gồm các nguyên tử Si mang điện tích dương và các nguyên tử "
                    "oxy mang điện tích âm, với các trục x thẳng đứng và y nằm ngang đi qua mạng.",
                    "Hexagonal lattice of positive silicon atoms and negative oxygen atoms, with "
                    "the vertical x axis and the horizontal y axis drawn through the lattice")


# ------------------------------------------------------------------- 10.2
@_reg
def fig_f1002():
    tag = "f1002"
    o = [_defs_for(tag)]
    # electrodes A (top) and B (bottom)
    o.append(_wire(170, 96, 490, 96, sw=1.5))
    o.append(_wire(170, 262, 490, 262, sw=1.5))
    o.append(T(154, 100, "A", 11, anchor="end"))
    o.append(T(154, 266, "B", 11, anchor="end"))
    # charge signs on the two faces
    for x in (195, 245, 295, 385, 435):
        o.append(T(x, 90, "−", 12))
        o.append(T(x, 280, "+", 12))
    # applied stress and induced charge arrows
    for x in (195, 245, 295, 385, 435):
        o.append(A(tag, x, 42, x, 78, sw=1.0))
        o.append(A(tag, x, 312, x, 286, sw=1.0))
    o.append(T(455, 62, "σx", 10, anchor="start", color=BLUE))
    # longitudinal axis
    o.append(A(tag, 340, 132, 340, 42, color=BLUE))
    o.append(T(352, 38, "x", 11, anchor="start", color=BLUE))
    # lattice, drawn with dashed bonds after displacement
    pts = [(340, 132), (270, 166), (270, 206), (340, 238), (410, 206), (410, 166)]
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]:
        o.append(_dash(pts[a][0], pts[a][1], pts[b][0], pts[b][1]))
    o.append(_atom(340, 132, "+", r=18))
    o.append(_atom(270, 166, "−", r=15))
    o.append(_atom(410, 166, "−", r=15))
    o.append(_atom(270, 206, "+", r=18))
    o.append(_atom(410, 206, "+", r=18))
    o.append(_atom(340, 238, "−", r=15))
    # leads to the output terminals
    o.append(_path("M 490 96 L 490 45 L 560 45", sw=1.2))
    o.append(_path("M 470 262 L 470 300 L 560 300", sw=1.2))
    o.append(_terminal(572, 45))
    o.append(_terminal(572, 300))
    return _caption("".join(o), 330,
                    "Hình 10.2 · Sự phát triển điện tích theo hướng dọc.",
                    "Figure 10.2 · Development of charge in longitudinal direction.",
                    "Lực nén σx tác dụng dọc theo trục x làm dịch chuyển các ion trong mạng tinh thể; "
                    "điện tích âm xuất hiện ở điện cực A và điện tích dương ở điện cực B.",
                    "Compressive stress along the x axis displaces the ions of the lattice; negative "
                    "charge appears at electrode A and positive charge at electrode B")


# ------------------------------------------------------------------- 10.3
@_reg
def fig_f1003():
    tag = "f1003"
    o = [_defs_for(tag)]
    o.append(_wire(200, 92, 480, 92, sw=1.5))
    o.append(_wire(200, 232, 480, 232, sw=1.5))
    o.append(_dash(200, 92, 200, 232))
    o.append(_dash(480, 92, 480, 232))
    o.append(T(495, 86, "A", 11, anchor="start"))
    o.append(T(495, 248, "B", 11, anchor="start"))
    for x in (230, 280, 330, 380, 430):
        o.append(T(x, 80, "+", 12))
        o.append(T(x, 250, "−", 12))
    # transverse stress from both sides
    for y in (130, 160, 190):
        o.append(A(tag, 110, y, 190, y, sw=1.0))
        o.append(A(tag, 570, y, 490, y, sw=1.0))
    o.append(T(582, 150, "σy", 10, anchor="start", color=BLUE))
    pts = [(340, 112), (275, 146), (275, 196), (340, 212), (405, 196), (405, 146)]
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]:
        o.append(_dash(pts[a][0], pts[a][1], pts[b][0], pts[b][1]))
    o.append(_atom(340, 112, "+", r=18))
    o.append(_atom(275, 146, "−", r=15))
    o.append(_atom(405, 146, "−", r=15))
    o.append(_atom(275, 196, "+", r=18))
    o.append(_atom(405, 196, "+", r=18))
    o.append(_atom(340, 212, "−", r=15))
    o.append(_path("M 480 92 L 480 55 L 560 55", sw=1.2))
    o.append(_path("M 480 232 L 480 272 L 560 272", sw=1.2))
    o.append(_terminal(572, 55))
    o.append(_terminal(572, 272))
    return _caption("".join(o), 300,
                    "Hình 10.3 · Sự phát triển điện tích theo hướng ngang.",
                    "Figure 10.3 · Development of charge in transverse direction.",
                    "Ứng suất σy tác dụng ngang qua hai mặt bên của tinh thể; điện tích dương xuất hiện "
                    "trên điện cực A và điện tích âm trên điện cực B, vuông góc với hướng lực.",
                    "Stress applied laterally through the two side faces develops positive charge at "
                    "electrode A and negative charge at electrode B, perpendicular to the force")


# ------------------------------------------------------------------- 10.4
@_reg
def fig_f1004():
    tag = "f1004"
    o = [_defs_for(tag)]
    # the three mutually perpendicular axes
    o.append(A(tag, 340, 190, 470, 190, color=BLUE))
    o.append(A(tag, 340, 190, 340, 60, color=BLUE))
    o.append(A(tag, 340, 190, 240, 262, color=BLUE))
    o.append(_circle(340, 190, 3, fill=INK, sw=0))
    o.append(T(482, 194, "1", 12, anchor="start"))
    o.append(T(332, 50, "3", 12, anchor="end"))
    o.append(T(226, 274, "2", 12, anchor="end"))
    # curved shear arrows around axes 1, 2 and 3
    o.append(_path("M 410 158 C 440 150 458 175 450 205", sw=1.2))
    o.append(A(tag, 446, 199, 450, 205, sw=1.1))
    o.append(T(466, 166, "4", 12, anchor="start"))
    o.append(_path("M 258 214 C 250 235 268 250 288 244 C 300 240 304 228 300 220", sw=1.2))
    o.append(A(tag, 304, 226, 300, 220, sw=1.1))
    o.append(T(316, 246, "5", 12, anchor="start"))
    o.append(_path("M 314 118 C 312 100 330 92 348 100 C 360 106 362 120 354 130", sw=1.2))
    o.append(A(tag, 358, 124, 354, 130, sw=1.1))
    o.append(T(298, 100, "6", 12, anchor="end"))
    o.append(T(340, 288, "Directions 1-3: compression or tension; 4-6: shear", 9))
    return _caption("".join(o), 300,
                    "Hình 10.4 · Các trục biểu diễn nén, kéo và cắt.",
                    "Figure 10.4 · Axes representing compression, tension, and shear.",
                    "Hệ trục 1, 2, 3 biểu diễn các hướng nén hoặc kéo; các mũi tên cong 4, 5, 6 biểu "
                    "diễn các hướng cắt tương ứng.",
                    "Axes 1, 2 and 3 denote compression or tension directions; the curved arrows "
                    "4, 5 and 6 denote the corresponding shear directions")


# ------------------------------------------------------------------- 10.5
@_reg
def fig_f1005():
    tag = "f1005"
    o = [_defs_for(tag)]
    # perspective view of the piezoelectric slab
    o.append(_poly([(180, 120), (230, 90), (490, 90), (440, 120)],
                   fill="#f4f7fb", sw=1.3, close=True))
    o.append(_poly([(180, 120), (440, 120), (440, 200), (180, 200)],
                   fill="#ffffff", sw=1.3, close=True))
    o.append(_poly([(440, 120), (490, 90), (490, 170), (440, 200)],
                   fill="#eef3fb", sw=1.3, close=True))
    # top electrode and its leader
    o.append(_poly([(270, 112), (300, 99), (390, 99), (360, 112)],
                   fill="#dbe6f4", sw=1.2, close=True))
    o.append(A(tag, 320, 48, 320, 98, color=BLUE))
    o.append(T(332, 52, "fi", 11, anchor="start", color=BLUE))
    o.append(_wire(448, 66, 372, 101, sw=0.9))
    o.append(T(456, 62, "Electrode", 10, anchor="start"))
    # leads from the two electrodes to the output terminals
    o.append(_path("M 380 100 C 460 82 500 88 512 108 L 512 145 L 560 145", sw=1.2))
    o.append(_path("M 440 200 C 490 208 505 205 512 190 L 512 182 L 560 182", sw=1.2))
    o.append(_terminal(572, 145))
    o.append(_terminal(572, 182))
    o.append(T(590, 168, "eo", 11, anchor="start"))
    # dimensions and the reaction force
    o.append(A(tag, 230, 90, 180, 120, sw=1.0))
    o.append(A(tag, 180, 120, 230, 90, sw=1.0))
    o.append(T(198, 96, "w", 10, anchor="start"))
    o.append(A(tag, 160, 120, 160, 200, sw=1.0))
    o.append(A(tag, 160, 200, 160, 120, sw=1.0))
    o.append(T(148, 162, "t", 11, anchor="end"))
    o.append(A(tag, 180, 225, 440, 225, sw=1.0))
    o.append(A(tag, 440, 225, 180, 225, sw=1.0))
    o.append(T(310, 244, "l", 11))
    o.append(A(tag, 310, 262, 310, 230, sw=1.0))
    o.append(T(322, 258, "f", 10, anchor="start"))
    return _caption("".join(o), 280,
                    "Hình 10.5 · Sơ đồ bộ chuyển đổi áp điện với các điện cực.",
                    "Figure 10.5 · The schematic of piezoelectric transducer with electrodes.",
                    "Khối tinh thể có kích thước w, t, l được phủ hai điện cực; lực fi tác dụng lên mặt "
                    "trên và điện áp eo được lấy ở hai đầu dây ra.",
                    "A crystal slab of dimensions w, t and l carries two electrodes; force fi acts on "
                    "the upper face and the output voltage eo appears across the two leads")


# ------------------------------------------------------------------- 10.6
@_reg
def fig_f1006():
    tag = "f1006"
    o = [_defs_for(tag)]
    o.append(_rail_pair(180, 560, 60, 200))
    o.append(_wire(210, 60, 210, 105))
    o.append(_wire(210, 155, 210, 200))
    o.append(_charge_source(210, 130, tag))
    o.append(_wire(340, 60, 340, 65))
    o.append(_res(340, 130, 90, length=130))
    o.append(_wire(340, 195, 340, 200))
    o.append(T(360, 134, "Rcry", 11, anchor="start"))
    o.append(_cap_across(470, 60, 200, tag, "Ccry"))
    o.append(_terminal(570, 60))
    o.append(_terminal(570, 200))
    return _caption("".join(o), 240,
                    "Hình 10.6 · Mạch tương đương.",
                    "Figure 10.6 · Equivalent circuit.",
                    "Tinh thể áp điện được biểu diễn bằng nguồn điện tích q mắc song song với điện trở "
                    "rò Rcry và tụ điện Ccry giữa hai đầu ra.",
                    "The piezoelectric crystal is represented by a charge source q in parallel with "
                    "the leakage resistance Rcry and the crystal capacitance Ccry")


# ------------------------------------------------------------------- 10.7
@_reg
def fig_f1007():
    tag = "f1007"
    o = [_defs_for(tag)]
    o.append(_rect(120, 78, 140, 82, fill="#eef3fb", sw=1.3))
    o.append(T(190, 124, "Crystal", 11))
    o.append(_rect(400, 78, 140, 82, fill="#eef3fb", sw=1.3))
    o.append(T(470, 124, "Amplifier", 11))
    for y in (108, 138):
        o.append(_wire(260, y, 400, y))
        o.append(_wire(540, y, 600, y))
        o.append(_terminal(612, y))
    o.append(A(tag, 315, 108, 350, 108, sw=1.0, color=BLUE))
    o.append(T(330, 158, "Cable", 10))
    o.append(T(630, 130, "eo", 11, anchor="start"))
    return _caption("".join(o), 200,
                    "Hình 10.7 · Mạch đo.",
                    "Figure 10.7 · Measuring circuit.",
                    "Tinh thể nối với bộ khuếch đại qua đoạn cáp, tín hiệu ra eo được lấy ở hai đầu "
                    "của bộ khuếch đại.",
                    "The crystal is linked to the amplifier by a cable and the output signal eo is "
                    "taken from the amplifier terminals")


# ------------------------------------------------------------------- 10.8
@_reg
def fig_f1008():
    tag = "f1008"
    o = [_defs_for(tag)]
    o.append(_rail_pair(120, 570, 55, 195))
    o.append(_wire(150, 55, 150, 105))
    o.append(_wire(150, 145, 150, 195))
    o.append(_charge_source(150, 125, tag))
    o.append(_wire(240, 55, 240, 62))
    o.append(_res(240, 125, 90, length=126))
    o.append(_wire(240, 188, 240, 195))
    o.append(T(258, 128, "Rcry", 10, anchor="start"))
    o.append(_cap_across(320, 55, 195, tag, "Ccry"))
    o.append(_cap_across(400, 55, 195, tag, "Ccab"))
    o.append(_wire(480, 55, 480, 62))
    o.append(_res(480, 125, 90, length=126))
    o.append(_wire(480, 188, 480, 195))
    o.append(T(498, 128, "Ramp", 10, anchor="start"))
    o.append(_cap_across(550, 55, 195, tag, "Camp"))
    o.append(_terminal(600, 55))
    o.append(_terminal(600, 195))
    o.append(T(620, 128, "eo", 11, anchor="start"))
    return _caption("".join(o), 230,
                    "Hình 10.8 · Mạch tương đương của cảm biến áp điện.",
                    "Figure 10.8 · Equivalent circuit of a piezoelectric sensor.",
                    "Mạch đầy đủ gồm nguồn q, Rcry và Ccry của tinh thể, Ccry của cáp, và Ramp, Camp "
                    "của bộ khuếch đại, mắc song song giữa hai đầu eo.",
                    "The complete circuit combines the source q, Rcry and Ccry of the crystal, Ccab "
                    "of the cable, and Ramp and Camp of the amplifier in parallel across eo")


# ------------------------------------------------------------------- 10.9
@_reg
def fig_f1009():
    tag = "f1009"
    o = [_defs_for(tag)]
    o.append(_rail_pair(180, 550, 55, 195))
    o.append(_wire(215, 55, 215, 105))
    o.append(_wire(215, 145, 215, 195))
    o.append(_charge_source(215, 125, tag))
    o.append(_cap_across(360, 55, 195, tag, "C"))
    o.append(_wire(470, 55, 470, 62))
    o.append(_res(470, 125, 90, length=126))
    o.append(_wire(470, 188, 470, 195))
    o.append(T(488, 128, "R", 11, anchor="start"))
    o.append(_terminal(570, 55))
    o.append(_terminal(570, 195))
    return _caption("".join(o), 230,
                    "Hình 10.9 · Mạch tương đương đơn giản hóa.",
                    "Figure 10.9 · Simplified equivalent circuit.",
                    "Gộp các tụ thành C và các điện trở thành R; nguồn điện tích q được mắc song song "
                    "với C và R giữa hai đầu ra.",
                    "Combining the capacitances into C and the resistances into R, the charge source "
                    "q appears in parallel with C and R across the output terminals")
