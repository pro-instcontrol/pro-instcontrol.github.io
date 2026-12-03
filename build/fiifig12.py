# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 12 (Measurement of Magnetic Field), Figs 12.1-12.5.

All drawings are vector-only redraws of the printed figures.  Shared helpers
come from ``fiifig09_common``; each figure uses its own defs tag.
"""
import math

from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _circle, _poly, _path, BLUE, GREY, INK,
)

FIGS, _reg = make_registry("a")


# ------------------------------------------------------------------- 12.1
@_reg
def fig_f1201():
    tag = "f1201"
    o = [_defs_for(tag)]

    # Vertical magnetic field H / B passing through the flat search coil.
    for x in (165, 205, 245, 285):
        o.append(A(tag, x, 264, x, 74, sw=1.3, color=BLUE))
    o.append(A(tag, 335, 92, 335, 170, sw=1.2, color=BLUE))

    # Flat multi-turn coil, seen obliquely as a stack of ellipses.
    for dy in (0, 7, 14, 21):
        cy = 144 + dy
        o.append(_path("M 150,%s A 105,38 0 1,0 360,%s A 105,38 0 1,0 150,%s"
                       % (cy, cy, cy), sw=1.2, color=INK))

    # Output wires and open terminals.
    o.append(_path("M 352,134 L 520,134 M 352,166 L 520,166",
                   sw=1.2, color=INK))
    o.append(_circle(520, 134, 4.2, fill="#fff", sw=1.3))
    o.append(_circle(520, 166, 4.2, fill="#fff", sw=1.3))
    o.append(T(546, 157, "E", 12, anchor="start"))

    # Callouts.
    o.append(A(tag, 470, 70, 332, 115, sw=1.0, color=BLUE))
    o.append(T(476, 66, "Cross-sectional area A", 9, anchor="start"))
    o.append(A(tag, 470, 250, 330, 184, sw=1.0, color=BLUE))
    o.append(T(476, 255, "Length L", 9, anchor="start"))
    o.append(T(165, 285, "H", 11))
    o.append(T(205, 285, "B", 11))
    o.append(T(285, 285, "φ", 12))

    return _caption("".join(o), 330,
                    "Hình 12.1 · Sơ đồ đo trường từ.",
                    "Figure 12.1 · Schematic of measurement of magnetic field.",
                    "Cuộn dây phẳng nhiều vòng đặt trong trường từ thẳng đứng, có các mũi "
                    "tên chỉ H và B, mũi tên thông lượng φ, chú thích diện tích tiết diện "
                    "A và chiều dài L, cùng hai cọc ra E.",
                    "A flat multi-turn coil in a vertical magnetic field with arrows for "
                    "H and B, a flux arrow phi, callouts for cross-sectional area A and "
                    "length L, and two output terminals E")


# ------------------------------------------------------------------- 12.2
@_reg
def fig_f1202():
    tag = "f1202"
    o = [_defs_for(tag)]

    a = math.radians(-20.0)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx

    # Shaft along the axis of rotation.
    x1, y1 = 340.0 - 250 * dx, 185.0 - 250 * dy
    x2, y2 = 340.0 + 250 * dx, 185.0 + 250 * dy
    o.append(_path("M %s,%s L %s,%s" % (x1, y1, x2, y2),
                   sw=1.0, color=GREY, dash="5,4"))
    for off in (-7.0, 7.0):
        o.append(_line(x1 + off * px, y1 + off * py,
                       x2 + off * px, y2 + off * py, sw=1.2, color=INK))

    # Four oblique turns of the coil on the shaft.
    for t in (-66.0, -22.0, 22.0, 66.0):
        cx, cy = 340.0 + t * dx, 185.0 + t * dy
        bl = (cx - 50 * dx + 42 * px, cy - 50 * dy + 42 * py)
        br = (cx + 50 * dx + 42 * px, cy + 50 * dy + 42 * py)
        tr = (cx + 66 * dx - 42 * px, cy + 66 * dy - 42 * py)
        tl = (cx - 34 * dx - 42 * px, cy - 34 * dy - 42 * py)
        o.append(_poly([tl, tr, br, bl], sw=1.2, close=True))

    # Rotation arrow at the near end of the shaft.
    o.append(_path("M 94,258 A 20,20 0 1,1 116,244", sw=1.2, color=BLUE))
    o.append(A(tag, 116, 244, 119, 260, sw=1.1, color=BLUE))
    o.append(T(86, 240, "ω", 12, anchor="start"))
    o.append(T(104, 302, "Axis of rotation", 9, anchor="start"))

    # Field direction and coil dimension callout.
    o.append(A(tag, 400, 238, 400, 194, sw=1.2, color=BLUE))
    o.append(T(400, 257, "H, B", 10))
    o.append(A(tag, 532, 94, 448, 122, sw=1.0, color=BLUE))
    o.append(T(538, 90, "Coil length L", 9, anchor="start"))

    return _caption("".join(o), 330,
                    "Hình 12.2 · Cuộn dây quay để đo trường từ.",
                    "Figure 12.2 · Rotating coil for measurement of magnetic field.",
                    "Cuộn dây nhiều vòng quay quanh trục nghiêng, có mũi tên quay ω, "
                    "chú thích trục quay và chiều dài cuộn L, cùng hướng trường H, B.",
                    "A multi-turn coil rotating on an inclined shaft, with a rotation "
                    "arrow omega, labels for the axis of rotation and coil length L, "
                    "and the field direction H, B")


# ------------------------------------------------------------------- 12.3
@_reg
def fig_f1203():
    tag = "f1203"
    o = [_defs_for(tag)]

    # Plane on which the Hall bar rests.
    o.append(_poly([(188, 236), (298, 300), (508, 246), (398, 182)],
                   sw=1.0, color=GREY, close=True))

    # Hall plate in perspective: top face, right face and front face.
    o.append(_poly([(250, 128), (266, 114), (354, 104), (338, 118)],
                   fill="#f4f7fb", sw=1.2, close=True))
    o.append(_poly([(338, 118), (354, 104), (354, 214), (338, 228)],
                   fill="#eef3fb", sw=1.2, close=True))
    o.append(_poly([(250, 128), (338, 118), (338, 228), (250, 238)],
                   fill="#fff", sw=1.2, close=True))

    # Thickness t of the plate.
    o.append(A(tag, 252, 124, 265, 113, sw=1.0, color=BLUE))
    o.append(T(232, 110, "t", 11, anchor="start"))

    # Supply current I entering the plate.
    o.append(A(tag, 196, 92, 258, 126, sw=1.3, color=BLUE))
    o.append(T(202, 86, "I", 12, anchor="start"))
    o.append(A(tag, 278, 150, 320, 178, sw=1.2, color=BLUE))

    # Magnetic flux density B applied across the plate.
    o.append(A(tag, 414, 206, 348, 166, sw=1.2, color=BLUE))
    o.append(T(424, 210, "B", 12, anchor="start"))

    # Hall output terminals and the vertical Hall voltage arrow.
    o.append(_path("M 354,104 L 500,104 M 338,228 L 500,240",
                   sw=1.2, color=INK))
    o.append(_circle(500, 104, 4.5, fill="#fff", sw=1.3))
    o.append(_circle(500, 240, 4.5, fill="#fff", sw=1.3))
    o.append(_line(542, 140, 542, 204, sw=1.1, color=BLUE))
    o.append(A(tag, 542, 140, 542, 110, sw=1.1, color=BLUE))
    o.append(A(tag, 542, 204, 542, 234, sw=1.1, color=BLUE))
    o.append(T(562, 178, "E_H", 12, anchor="start"))

    # Load resistor at the lower right.
    o.append(_line(500, 240, 470, 252, sw=1.2))
    o.append(_poly([(470, 252), (462, 244), (454, 260), (446, 244),
                    (438, 260), (430, 244), (422, 252), (412, 252)],
                   sw=1.2))
    o.append(_line(412, 252, 396, 252, sw=1.2))
    for k in range(3):
        o.append(_line(396 - k * 7, 258, 384 - k * 7, 269,
                       sw=0.9, color=GREY))

    return _caption("".join(o), 360,
                    "Hình 12.3 · Sơ đồ cảm biến hiệu ứng Hall.",
                    "Figure 12.3 · Schematic of Hall-effect transducer.",
                    "Tấm Hall mỏng có dòng I chạy qua, từ trường B vuông góc, chiều dày "
                    "t, điện áp Hall E_H giữa hai cọc ra và điện trở tải ở góc dưới bên phải.",
                    "A thin Hall plate carrying current I across a field B, with "
                    "thickness t, Hall voltage E_H between two output terminals and "
                    "a load resistor at the lower right")


# ------------------------------------------------------------------- 12.4
@_reg
def fig_f1204():
    tag = "f1204"
    o = [_defs_for(tag)]

    # Gapped ferrite core: outer and inner contours with facing pole pieces.
    o.append(_path("M 245,62 H 350 A 40,40 0 0 1 390,102 V 148 "
                   "M 390,198 V 258 A 40,40 0 0 1 350,298 H 245 "
                   "A 40,40 0 0 1 205,258 V 102 A 40,40 0 0 1 245,62",
                   sw=1.5, color=INK))
    o.append(_path("M 250,95 H 326 A 29,29 0 0 1 355,124 V 152 "
                   "M 355,194 V 266 A 29,29 0 0 1 326,295 H 250 "
                   "A 25,25 0 0 1 225,270 V 120 A 25,25 0 0 1 250,95",
                   sw=1.3, color=INK))
    o.append(_line(390, 148, 355, 152, sw=1.3))
    o.append(_line(390, 198, 355, 194, sw=1.3))
    o.append(A(tag, 300, 48, 300, 60, sw=1.0, color=BLUE))
    o.append(T(300, 38, "Ferrite core", 9))

    # Conductor carrying the current to be measured, threaded through the hole.
    a = math.radians(-34.0)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    x1, y1 = 140.0, 292.0
    x2, y2 = 462.0, 90.0
    for off in (-8.0, 8.0):
        o.append(_line(x1 + off * px, y1 + off * py,
                       x2 + off * px, y2 + off * py, sw=1.3))
    o.append(_circle(x1, y1, 9, fill="#fff", sw=1.3))
    o.append(_circle(x1, y1, 4, fill="#fff", sw=0.9, color=GREY))
    o.append(A(tag, 170, 274, 246, 225, sw=1.2, color=BLUE))
    o.append(T(132, 322, "Current to be measured", 9, anchor="start"))

    # Hall sensor chip in the gap and its three leads.
    o.append(_poly([(386, 160), (412, 150), (426, 172), (400, 182)],
                   fill="#eef3fb", sw=1.2, close=True))
    for sx, sy, ex, ey in ((412, 155, 506, 130),
                           (419, 164, 506, 160),
                           (426, 173, 506, 192)):
        o.append(_line(sx, sy, ex, ey, sw=1.1))
        o.append(_circle(ex, ey, 4, fill="#fff", sw=1.2))
    o.append(T(516, 132, "Output voltage", 9, anchor="start"))
    o.append(T(516, 162, "Constant current", 9, anchor="start"))

    return _caption("".join(o), 360,
                    "Hình 12.4 · Bộ chuyển đổi dòng dựa trên hiệu ứng Hall.",
                    "Figure 12.4 · Current transducer based on Hall effect.",
                    "Lõi ferit có khe hở, dây dẫn cần đo dòng luồn qua lỗ, cảm biến Hall "
                    "đặt trong khe với các chân ra điện áp và dòng không đổi.",
                    "A gapped ferrite core with the conductor whose current is measured "
                    "passing through the hole, and a Hall sensor in the gap with output "
                    "voltage and constant-current leads")


# ------------------------------------------------------------------- 12.5
@_reg
def fig_f1205():
    tag = "f1205"
    o = [_defs_for(tag)]

    # Ring body in perspective: two offset annuli joined by silhouette lines.
    for cx, cy in ((272, 158), (222, 198)):
        o.append(_path("M %s,%s A 88,82 0 1,1 %s,%s A 88,82 0 1,1 %s,%s"
                       % (cx - 88, cy, cx + 88, cy, cx - 88, cy), sw=1.3))
        o.append(_path("M %s,%s A 50,46 0 1,1 %s,%s A 50,46 0 1,1 %s,%s"
                       % (cx - 50, cy, cx + 50, cy, cx - 50, cy), sw=1.2))
    for x1, y1, x2, y2 in ((222, 116, 272, 76), (222, 280, 272, 240),
                           (134, 198, 184, 158), (172, 198, 222, 158),
                           (272, 198, 322, 158)):
        o.append(_line(x1, y1, x2, y2, sw=1.1))

    # Terminal block and its three angled pins.
    o.append(_poly([(300, 170), (356, 142), (392, 180), (336, 212)],
                   fill="#eef3fb", sw=1.2, close=True))
    for sx, sy, ex, ey in ((350, 149, 418, 82),
                           (366, 155, 440, 86),
                           (382, 161, 460, 94)):
        o.append(_line(sx, sy, ex, ey, sw=2.2))
        o.append(_circle(ex, ey, 2.6, fill="#fff", sw=0.9))
    o.append(A(tag, 196, 205, 254, 180, sw=1.0, color=BLUE))

    return _caption("".join(o), 350,
                    "Hình 12.5 · Bộ chuyển đổi dòng.",
                    "Figure 12.5 · Current transducer.",
                    "Thân vòng dẫn từ có lỗ ở giữa và khối đầu cuối với ba chân dẫn "
                    "hướng lên phía trên bên phải.",
                    "A ring-shaped transducer body with a central opening and a "
                    "terminal block carrying three angled pins")
