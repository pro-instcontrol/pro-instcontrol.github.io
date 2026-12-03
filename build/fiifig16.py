# -*- coding: utf-8 -*-
"""Vector figures 16.1-16.3 for FII Unit 16 (Gas Chromatography).

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua,
Wiley India, 2011. Printed labels and values follow the rendered pages
PDF pp.249-254 / printed pp.229-234. All drawings are vector-only and
every visible label is emitted through T().
"""
from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _poly, _path, GREY, INK,
)

FIGS, _reg = make_registry("16")


def _band(x, y, w, h):
    """Thin hatched band used for the mixture zones in Fig. 16.2."""
    o = [_rect(x, y, w, h, fill="#f2f2f2", sw=0.9)]
    for yy in range(y + 3, y + h, 4):
        o.append(_line(x + 2, yy, x + w - 2, yy, sw=0.5, color=GREY))
    return "".join(o)


def _tube(x, top, tip):
    """Open-topped column with a tapered lower tip."""
    return _path(
        "M %s,%s L %s,%s Q %s,%s %s,%s Q %s,%s %s,%s L %s,%s"
        % (x, top, x, tip - 34, x, tip - 22, x + 22, tip,
           x + 44, tip - 22, x + 44, tip - 34, x + 44, top),
        fill="#ffffff", sw=1.25)


# ----------------------------------------------------------------- 16.1
@_reg
def fig_f1601():
    tag = "f1601"
    o = [_defs_for(tag)]

    # Temperature-controlled chamber and carrier line.
    o.append(_rect(50, 72, 300, 198, fill="#ffffff", sw=1.3))
    o.append(_line(28, 118, 96, 118, sw=1.2))
    o.append(A(tag, 70, 118, 96, 118, sw=1.2))
    o.append(T(42, 108, "Carrier", 9))
    o.append(T(130, 250, "Thermal chamber", 9))

    # Injection port and coiled column.
    o.append(_line(160, 72, 160, 108, sw=1.2))
    o.append(A(tag, 160, 92, 160, 112, sw=1.2))
    o.append(T(160, 60, "Sample injection", 9.2))
    o.append(_path(
        "M 180,104 L 250,104 C 268,104 268,126 250,126 L 180,126 "
        "C 162,126 162,148 180,148 L 250,148 C 268,148 268,170 250,170 "
        "L 180,170 C 162,170 162,192 180,192 L 250,192 C 268,192 268,214 250,214 "
        "L 180,214",
        fill="none", sw=1.25))
    o.append(T(262, 88, "Column", 9))
    o.append(_line(250, 214, 316, 214, sw=1.2))

    # Two detector blocks inside the outlet path.
    o.append(_rect(316, 122, 16, 30, fill="#eef3fb", sw=1.2))
    o.append(_rect(316, 182, 16, 30, fill="#eef3fb", sw=1.2))
    o.append(_line(316, 137, 332, 137, sw=1.1))
    o.append(_line(316, 197, 332, 197, sw=1.1))
    o.append(_line(332, 214, 332, 197, sw=1.1))
    o.append(A(tag, 332, 137, 510, 137, sw=1.2))
    o.append(A(tag, 332, 197, 498, 197, sw=1.2))
    o.append(_line(498, 197, 498, 162, sw=1.2))
    o.append(A(tag, 498, 162, 510, 162, sw=1.2))
    o.append(T(405, 118, "Reference detector", 9, anchor="start"))
    o.append(T(405, 187, "Measuring detector", 9, anchor="start"))

    # Fraction collector branch.
    o.append(A(tag, 332, 210, 392, 240, sw=1.1, color=GREY))
    o.append(T(400, 244, "Fraction collector", 8.8, anchor="start"))

    # Bridge and recorder.
    o.append(_rect(510, 115, 100, 55, fill="#ffffff", sw=1.3))
    o.append(T(560, 147, "Bridge", 9.5))
    o.append(_line(560, 170, 560, 205, sw=1.2))
    o.append(_rect(510, 205, 100, 70, fill="#ffffff", sw=1.3))
    o.append(_path(
        "M 522,258 L 535,258 L 542,238 L 550,262 L 558,244 "
        "L 566,256 L 578,256 L 586,238 L 596,258",
        fill="none", sw=1.15))
    o.append(T(560, 287, "Recorder", 9.5))

    return _caption(
        "".join(o), 320,
        "Hình 16.1 · Sơ đồ của một máy sắc ký khí.",
        "Figure 16.1 · Schematic of a gas chromatograph.",
        "Sơ đồ máy sắc ký khí gồm khí mang, điểm tiêm mẫu, cột đặt trong buồng nhiệt, "
        "đầu dò tham chiếu, đầu dò đo, bộ thu phần, cầu đo và máy ghi với các nhãn "
        "được giữ như bản in.",
        "Schematic of a gas chromatograph showing carrier gas, sample injection, a column "
        "in a thermal chamber, reference and measuring detectors, a fraction collector, "
        "a bridge and a recorder with the printed labels retained.")


# ----------------------------------------------------------------- 16.2
@_reg
def fig_f1602():
    tag = "f1602"
    o = [_defs_for(tag)]
    xs = [95, 220, 345, 470]
    top, tip = 70, 242

    for x in xs:
        o.append(_tube(x, top, tip))

    # (a) one mixed hatched zone.
    o.append(_band(98, 82, 38, 24))
    o.append(A(tag, 66, 90, 92, 90, sw=1.1, color=GREY))
    o.append(T(62, 82, "Mixture", 9, anchor="end"))
    o.append(A(tag, 66, 132, 92, 132, sw=1.1, color=GREY))
    o.append(T(62, 124, "Column", 9, anchor="end"))

    # (b) three touching zones; (c) three separated zones; (d) widely separated.
    o.append(_band(223, 82, 38, 14))
    o.append(_band(223, 100, 38, 14))
    o.append(_band(223, 118, 38, 14))
    for lab, yy in (("x", 92), ("y", 110), ("z", 128)):
        o.append(T(275, yy, lab, 9.5, anchor="start"))

    o.append(_band(348, 80, 38, 13))
    o.append(_band(348, 102, 38, 13))
    o.append(_band(348, 124, 38, 13))
    for lab, yy in (("x", 90), ("y", 112), ("z", 134)):
        o.append(T(400, yy, lab, 9.5, anchor="start"))

    o.append(_band(473, 80, 38, 13))
    o.append(_band(473, 110, 38, 13))
    o.append(_band(473, 140, 38, 13))
    for lab, yy in (("x", 90), ("y", 120), ("z", 150)):
        o.append(T(525, yy, lab, 9.5, anchor="start"))

    for i, x in enumerate(xs):
        o.append(T(x + 22, 272, "(%s)" % "abcd"[i], 9.5))

    return _caption(
        "".join(o), 300,
        "Hình 16.2 · Sơ đồ phân tách ba hỗn hợp khí.",
        "Figure 16.2 · Schematic of separation of three mixtures of gases.",
        "Bốn cột (a) đến (d) cho thấy hỗn hợp ban đầu, ba dải x, y, z chạm nhau, "
        "sau đó tách dần, với khoảng cách lớn nhất ở cột thứ tư.",
        "Four columns (a) to (d) show the initial mixture, three touching bands x, y and z, "
        "then progressive separation with the largest gaps in the fourth panel.")


# ----------------------------------------------------------------- 16.3
@_reg
def fig_f1603():
    tag = "f1603"
    o = [_defs_for(tag)]
    o.append(A(tag, 120, 232, 600, 232, sw=1.25))
    o.append(A(tag, 120, 232, 120, 70, sw=1.25))
    o.append(_path(
        "M 140,232 L 184,232 C 196,232 201,172 220,172 "
        "C 239,172 244,232 256,232 L 354,232 C 370,232 386,120 415,120 "
        "C 444,120 460,232 476,232 L 590,232",
        fill="none", sw=1.45))

    o.append(A(tag, 136, 186, 214, 186, sw=1.15))
    o.append(T(175, 177, "tM", 9.5))
    o.append(A(tag, 136, 108, 409, 108, sw=1.15))
    o.append(T(272, 99, "tR", 9.5))

    o.append(T(110, 64, "Detector", 9, anchor="end"))
    o.append(T(110, 79, "signal", 9, anchor="end"))
    o.append(T(612, 236, "Time", 9, anchor="start"))

    return _caption(
        "".join(o), 280,
        "Hình 16.3 · Sắc đồ.",
        "Figure 16.3 · Chromatogram.",
        "Sắc đồ có hai đỉnh trên đường cơ sở; mũi tên ngắn tM tới đỉnh thứ nhất "
        "và mũi tên dài tR tới đỉnh thứ hai, với trục Detector signal và Time.",
        "Chromatogram with two peaks on a baseline; a short tM arrow reaches the first "
        "peak and a long tR arrow reaches the second peak, with Detector signal and Time axes.")
