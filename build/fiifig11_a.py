# -*- coding: utf-8 -*-
"""Vector figures 11.1-11.7 for FII Unit 11 (Ultrasonic Sensors).

Labels, component designators and caption wording follow the rendered source
pages (printed pp.173-177) of Fundamentals of Industrial Instrumentation.
All drawings are vector-only; every text node passes through T().
"""
from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _circle, _poly, _path,
    BLUE, GREY, INK,
)

FIGS, _reg = make_registry("a")


# ----------------------------------------------------------------- helpers
def _wire(x1, y1, x2, y2, color=INK, sw=1.2):
    return _line(x1, y1, x2, y2, sw=sw, color=color)


def _dash(x1, y1, x2, y2, color=GREY, sw=1.1):
    return _line(x1, y1, x2, y2, sw=sw, color=color, dash="4 4")


def _vcap(x, yc, gap=7, color=INK):
    """Capacitor in a vertical branch: two horizontal plates."""
    return (_line(x - 12, yc - gap, x + 12, yc - gap, sw=1.5, color=color)
            + _line(x - 12, yc + gap, x + 12, yc + gap, sw=1.5, color=color))


def _hcap(x, y, gap=7, color=INK):
    """Capacitor in a horizontal branch: two vertical plates."""
    return (_line(x - gap, y - 12, x - gap, y + 12, sw=1.5, color=color)
            + _line(x + gap, y - 12, x + gap, y + 12, sw=1.5, color=color))


def _zhig(cx, cy, length=34, amp=5, color=INK):
    pts = []
    for i in range(7):
        u = -length / 2.0 + length * i / 6.0
        off = 0 if i in (0, 6) else (amp if i % 2 else -amp)
        pts.append((cx + u, cy + off))
    return _poly(pts, sw=1.2, color=color)


def _vzhig(cx, cy, length=34, amp=5, color=INK):
    pts = []
    for i in range(7):
        u = -length / 2.0 + length * i / 6.0
        off = 0 if i in (0, 6) else (amp if i % 2 else -amp)
        pts.append((cx + off, cy + u))
    return _poly(pts, sw=1.2, color=color)


def _coil_h(cx, cy, turns=4, w=40, h=13, color=INK):
    """Inductor in a horizontal branch, bumps above the wire."""
    o = []
    x0 = cx - w / 2.0
    step = w / float(turns)
    for i in range(turns):
        x = x0 + i * step
        o.append(_path("M %s %s C %s %s %s %s %s %s"
                       % (x, cy, x + step * .25, cy - h,
                          x + step * .75, cy - h, x + step, cy),
                       color=color, sw=1.2))
    return "".join(o)


def _coil_v(cx, cy, turns=4, h=80, w=17, bulge=1, color=INK):
    """Inductor in a vertical branch; bulge +1 right, -1 left."""
    o = []
    y0 = cy - h / 2.0
    step = h / float(turns)
    for i in range(turns):
        y = y0 + i * step
        o.append(_path("M %s %s C %s %s %s %s %s %s"
                       % (cx, y, cx + bulge * w, y + step * .25,
                          cx + bulge * w, y + step * .75, cx, y + step),
                       color=color, sw=1.2))
    return "".join(o)


def _double(tag, x1, y1, x2, y2, color=BLUE, sw=1.1):
    """Two opposed arrowheads on one line."""
    return (A(tag, x1, y1, x2, y2, color=color, sw=sw)
            + A(tag, x2, y2, x1, y1, color=color, sw=sw))


# ------------------------------------------------------------------- 11.1
@_reg
def fig_f1101():
    tag = "f1101"
    o = [_defs_for(tag)]
    for x in (120, 400):
        o.append(_rect(x, 105, 160, 110, fill="#eef3fb", sw=1.4))
        o.append(T(x + 80, 158, "Piezoelectric", 11))
        o.append(T(x + 80, 176, "crystals", 11))
    # transmitter: voltage V applied, displacement X delivered
    o.append(_double(tag, 92, 122, 92, 198))
    o.append(T(74, 165, "V", 12, anchor="end"))
    o.append(_double(tag, 308, 122, 308, 198))
    o.append(T(326, 165, "X", 12, anchor="start"))
    # receiver: force F applied, voltage V delivered
    o.append(_double(tag, 372, 122, 372, 198))
    o.append(T(354, 165, "F", 12, anchor="end"))
    o.append(_double(tag, 588, 122, 588, 198))
    o.append(T(606, 165, "V", 12, anchor="start"))
    o.append(T(200, 248, "Transmitter", 12))
    o.append(T(480, 248, "Receiver", 12))
    return _caption("".join(o), 300,
                    "Hình 11.1 · Sơ đồ bộ phát và bộ thu siêu âm.",
                    "Figure 11.1 · A schematic of ultrasonic transmitter and receiver.",
                    "Hai khối tinh thể áp điện; bên phát có điện áp V ở trái và độ dịch chuyển X ở phải, "
                    "bên thu có lực F ở trái và điện áp V ở phải, với nhãn Transmitter và Receiver.",
                    "Two piezoelectric crystal blocks; the transmitter has voltage V on the left and "
                    "displacement X on the right, the receiver has force F on the left and voltage V "
                    "on the right, labelled Transmitter and Receiver")


# ------------------------------------------------------------------- 11.2
@_reg
def fig_f1102():
    tag = "f1102"
    o = [_defs_for(tag)]
    o.append(_dash(340, 92, 340, 336))
    # --- signal generator (electrical side)
    o.append(_circle(110, 220, 28, fill="#ffffff", sw=1.3))
    o.append(T(70, 172, "VG", 11, anchor="start"))
    o.append(_wire(110, 192, 110, 140))
    o.append(_wire(110, 140, 172, 140))
    o.append(_rect(172, 128, 60, 24, fill="#f4f7fb", sw=1.2))
    o.append(T(202, 145, "ZG", 10))
    o.append(_wire(232, 140, 278, 140))
    o.append(_wire(278, 140, 278, 206))
    o.append(_vcap(278, 213))
    o.append(_wire(278, 220, 278, 292))
    o.append(_wire(278, 292, 110, 292))
    o.append(_wire(110, 292, 110, 248))
    o.append(T(294, 219, "C", 11, anchor="start"))
    o.append(A(tag, 324, 260, 324, 168, color=BLUE))
    o.append(T(324, 157, "V", 11))
    o.append(T(165, 320, "Signal generator", 11))
    # --- mechanical side
    o.append(_circle(400, 238, 26, fill="#ffffff", sw=1.3))
    o.append(T(384, 222, "+", 12, anchor="end"))
    o.append(T(452, 244, "F = dkV", 11, anchor="start"))
    o.append(_wire(400, 212, 400, 152))
    o.append(_wire(400, 152, 432, 152))
    o.append(_coil_h(452, 152, turns=4, w=40, h=13))
    o.append(_wire(472, 152, 496, 152))
    o.append(_zhig(515, 152, length=36, amp=5))
    o.append(_wire(534, 152, 553, 152))
    o.append(_hcap(568, 152))
    o.append(_wire(576, 152, 625, 152))
    o.append(T(452, 130, "m", 11))
    o.append(T(515, 130, "ξ", 11))
    o.append(T(568, 130, "1/k", 11))
    o.append(_dash(625, 152, 625, 205))
    o.append(_rect(602, 205, 46, 62, fill="#ffffff", sw=1.2, dash="4 3"))
    o.append(T(625, 244, "ZᴹIN", 10))
    o.append(_dash(625, 267, 625, 300))
    o.append(_wire(625, 300, 400, 300))
    o.append(_wire(400, 300, 400, 264))
    return _caption("".join(o), 400,
                    "Hình 11.2 · Mạch tương đương của bộ phát.",
                    "Figure 11.2 · Equivalent circuit of a transmitter.",
                    "Bên trái là nguồn tín hiệu gồm nguồn VG, trở ZG và tụ C với điện áp V; bên phải là "
                    "phần cơ khí gồm nguồn F = dkV, khối lượng m, giảm chấn ξ, độ tuân thủ 1/k và trở "
                    "kháng vào ZᴹIN, ngăn cách bằng đường đứt nét đứng.",
                    "Left side shows a signal generator with source VG, impedance ZG and capacitor C "
                    "carrying voltage V; right side shows the mechanical circuit with source F = dkV, "
                    "mass m, damping ξ, compliance 1/k and input impedance ZᴹIN, separated by a dashed "
                    "vertical divider")


# ------------------------------------------------------------------- 11.3
@_reg
def fig_f1103():
    tag = "f1103"
    o = [_defs_for(tag)]
    # left electrical loop: source and C in parallel, transformer primary at right
    o.append(_wire(188, 140, 320, 140))
    o.append(_wire(188, 300, 320, 300))
    o.append(_circle(212, 220, 30, fill="#ffffff", sw=1.3))
    o.append(_wire(212, 140, 212, 190))
    o.append(_wire(212, 250, 212, 300))
    o.append(_wire(264, 140, 264, 207))
    o.append(_vcap(264, 214))
    o.append(_wire(264, 221, 264, 300))
    o.append(T(284, 230, "C", 11, anchor="start"))
    o.append(_wire(320, 140, 320, 184))
    o.append(_coil_v(320, 224, turns=4, h=80, w=17, bulge=1))
    o.append(_wire(320, 264, 320, 300))
    # coupled secondary and right mechanical loop
    o.append(_wire(388, 140, 388, 184))
    o.append(_coil_v(388, 224, turns=4, h=80, w=17, bulge=-1))
    o.append(_wire(388, 264, 388, 300))
    o.append(_wire(388, 140, 430, 140))
    o.append(_coil_h(452, 140, turns=4, w=44, h=13))
    o.append(_wire(474, 140, 502, 140))
    o.append(_zhig(520, 140, length=34, amp=5))
    o.append(_wire(537, 140, 560, 140))
    o.append(_hcap(570, 140))
    o.append(_wire(577, 140, 618, 140))
    o.append(_wire(618, 140, 618, 300))
    o.append(_wire(618, 300, 388, 300))
    o.append(T(452, 116, "m", 11))
    o.append(T(520, 116, "ξ", 11))
    o.append(T(570, 116, "1/k", 11))
    return _caption("".join(o), 360,
                    "Hình 11.3 · Mạch tương đương lý tưởng của bộ phát.",
                    "Figure 11.3 · The ideal equivalent circuit of the transmitter.",
                    "Nguồn mắc song song với tụ C ở vòng trái, được ghép qua biến áp sang vòng phải gồm "
                    "các phần tử nối tiếp m, ξ và 1/k.",
                    "A source in parallel with capacitor C in the left loop is transformer-coupled to "
                    "a right loop containing m, ξ and 1/k in series")


# ------------------------------------------------------------------- 11.4
@_reg
def fig_f1104():
    tag = "f1104"
    o = [_defs_for(tag)]
    for y in (214, 224, 234):
        o.append(_wire(96, y, 134, y, sw=1.4))
    o.append(_wire(172, 140, 470, 140))
    o.append(_wire(172, 300, 470, 300))
    o.append(_circle(212, 220, 28, fill="#ffffff", sw=1.3))
    o.append(_wire(212, 140, 212, 192))
    o.append(_wire(212, 248, 212, 300))
    o.append(_wire(300, 140, 300, 209))
    o.append(_vcap(300, 216))
    o.append(_wire(300, 223, 300, 300))
    o.append(T(320, 230, "C", 11, anchor="start"))
    # right branch: L1, R1, C1 in series
    o.append(_wire(440, 140, 440, 166))
    o.append(_coil_v(440, 184, turns=4, h=36, w=16, bulge=1))
    o.append(_wire(440, 202, 440, 214))
    o.append(_vzhig(440, 232, length=36, amp=5))
    o.append(_wire(440, 250, 440, 269))
    o.append(_vcap(440, 274, gap=5))
    o.append(_wire(440, 279, 440, 300))
    o.append(T(468, 184, "L1", 11, anchor="start"))
    o.append(T(468, 232, "R1", 11, anchor="start"))
    o.append(T(468, 276, "C1", 11, anchor="start"))
    return _caption("".join(o), 380,
                    "Hình 11.4 · Mạch tương đương của bộ phát với m, ξ và 1/k được phản chiếu sang phía sơ cấp.",
                    "Figure 11.4 · The equivalent circuit of transmitter with m, ξ, and 1/k reflected on the primary side.",
                    "Dấu bằng ở bên trái; nguồn và tụ C mắc song song giữa hai thanh dẫn, nhánh phải gồm "
                    "L1, R1 và C1 nối tiếp.",
                    "An equality sign at the left; a source and capacitor C in parallel between two "
                    "rails, with a right branch of L1, R1 and C1 in series")


# ------------------------------------------------------------------- 11.5
@_reg
def fig_f1105():
    tag = "f1105"
    o = [_defs_for(tag)]
    o.append(_wire(90, 270, 586, 270))
    o.append(A(tag, 566, 270, 596, 270))
    o.append(_wire(90, 270, 90, 72))
    o.append(A(tag, 90, 92, 90, 62))
    o.append(T(612, 274, "ω", 12, anchor="start"))
    o.append(T(84, 92, "|H(jω)|", 11, anchor="end"))
    o.append(_dash(360, 268, 360, 250))
    o.append(_dash(470, 268, 470, 108))
    o.append(T(360, 290, "ωn", 11))
    o.append(T(470, 290, "ωp", 11))
    o.append(_path("M 200 150 C 275 148 300 250 360 250 "
                   "C 420 250 425 105 470 105 C 505 105 522 126 542 145",
                   color=BLUE, sw=2.0))
    return _caption("".join(o), 340,
                    "Hình 11.5 · Đồ thị độ lớn của bộ phát.",
                    "Figure 11.5 · Magnitude plot of the transmitter.",
                    "Đồ thị |H(jω)| theo ω có đáy tại ωn và đỉnh tại ωp, được đánh dấu bằng hai đường "
                    "đứt nét thẳng đứng.",
                    "Plot of |H(jω)| versus ω with a minimum at ωn and a maximum at ωp, marked by two "
                    "dashed vertical lines")


# ------------------------------------------------------------------- 11.6
@_reg
def fig_f1106():
    tag = "f1106"
    o = [_defs_for(tag)]
    o.append(_wire(90, 220, 586, 220))
    o.append(A(tag, 566, 220, 596, 220))
    o.append(_wire(90, 84, 90, 352))
    o.append(A(tag, 90, 104, 90, 74))
    o.append(_dash(90, 100, 590, 100))
    o.append(_dash(90, 340, 590, 340))
    o.append(T(84, 104, "+90°", 11, anchor="end"))
    o.append(T(84, 344, "−90°", 11, anchor="end"))
    o.append(T(84, 145, "∠H(jω)", 11, anchor="end"))
    o.append(T(612, 224, "ω", 12, anchor="start"))
    o.append(_path("M 180 334 C 240 332 292 258 322 220 "
                   "C 348 180 366 124 396 124 C 426 124 450 190 472 220 "
                   "C 504 270 532 334 560 334",
                   color=BLUE, sw=2.0))
    o.append(_dash(322, 220, 322, 248))
    o.append(_dash(472, 220, 472, 248))
    o.append(T(322, 266, "ωn", 11))
    o.append(T(472, 266, "ωp", 11))
    return _caption("".join(o), 380,
                    "Hình 11.6 · Đồ thị pha của bộ phát.",
                    "Figure 11.6 · Phase plot of the transmitter.",
                    "Đồ thị ∠H(jω) theo ω tăng rồi giảm, cắt zero tại ωn và ωp, với các giới hạn +90° "
                    "và −90° được chỉ bằng đường đứt nét.",
                    "Plot of ∠H(jω) versus ω rising then falling, crossing zero at ωn and ωp, with the "
                    "+90° and −90° limits shown by dashed lines")


# ------------------------------------------------------------------- 11.7
@_reg
def fig_f1107():
    tag = "f1107"
    o = [_defs_for(tag)]
    o.append(_rect(90, 108, 72, 92, fill="url(#%s_h6)" % tag, sw=1.3))
    o.append(T(126, 98, "Crystal", 11))
    o.append(_rect(162, 88, 224, 152, fill="#ffffff", sw=1.3))
    o.append(_rect(386, 88, 224, 152, fill="#ffffff", sw=1.3))
    o.append(T(220, 114, "Z1", 12))
    o.append(T(274, 172, "Medium 1", 12))
    o.append(T(474, 114, "Z2", 12))
    o.append(T(498, 172, "Medium 2", 12))
    o.append(A(tag, 370, 112, 316, 112, color=BLUE))
    o.append(T(344, 102, "WR", 11))
    o.append(A(tag, 226, 206, 296, 206, color=BLUE))
    o.append(T(260, 196, "WI", 11))
    o.append(A(tag, 516, 126, 584, 126, color=BLUE))
    o.append(T(550, 116, "WT", 11))
    return _caption("".join(o), 320,
                    "Hình 11.7 · Sự truyền tín hiệu siêu âm giữa hai môi trường.",
                    "Figure 11.7 · Transmission of ultrasonic signal in between two media.",
                    "Tinh thể được gạch chéo ở bên trái, môi trường 1 có Z1 và môi trường 2 có Z2; mũi tên "
                    "WI hướng sang phải, WR hướng sang trái và WT hướng sang phải.",
                    "A hatched crystal at the left, medium 1 with Z1 and medium 2 with Z2; arrow WI "
                    "points right, WR points left and WT points right")
