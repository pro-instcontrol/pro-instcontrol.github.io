# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 6, figures 6.1-6.9."""
from fiifig06_common import (make_registry, esc, T, _defs_for, A, _res, _bat,
                             _coil, _cap_across, _cap_series, _opamp, _axes,
                             _caption, _rect, _line, _circle, _ellipse, _poly,
                             _path, svg, BLUE, GREEN, GREY, INK, RED)

FIGS, _reg = make_registry("a")

import math


# ------------------------------------------------------------------ helpers
def _arc(cx, cy, r, a0, a1, step=4):
    """Points on a circular arc, angles in degrees (y grows downwards)."""
    n = max(2, int(abs(a1 - a0) / float(step)))
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / float(n))),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / float(n))))
            for i in range(n + 1)]


def _tube_arc(cx, cy, r_in, r_out, a0, a1):
    """C-shaped tube drawn as two concentric walls with capped ends."""
    outer = _arc(cx, cy, r_out, a0, a1)
    inner = _arc(cx, cy, r_in, a0, a1)
    o = [_poly(outer, sw=1.3), _poly(inner, sw=1.3)]
    for p, q in ((outer[0], inner[0]), (outer[-1], inner[-1])):
        o.append(_line(p[0], p[1], q[0], q[1], sw=1.1))
    return "".join(o)


def _gear(cx, cy, r=15, teeth=12):
    o = [_circle(cx, cy, r, fill="#ffffff", sw=1.2),
         _circle(cx, cy, 3.2, fill="#ffffff", sw=1.0)]
    for i in range(teeth):
        a = 2 * math.pi * i / teeth
        o.append(_line(cx + r * math.cos(a), cy + r * math.sin(a),
                       cx + (r + 5) * math.cos(a), cy + (r + 5) * math.sin(a),
                       sw=0.9))
    return "".join(o)


def _dial(cx, cy, r, a0, a1, ticks, labels, radius):
    """Arcuate dial with ticks and radial value labels."""
    o = [_poly(_arc(cx, cy, r, a0, a1, step=4), sw=1.0)]
    for a in ticks:
        r0 = math.radians(a)
        o.append(_line(cx + (r - 8) * math.cos(r0), cy + (r - 8) * math.sin(r0),
                       cx + (r + 6) * math.cos(r0), cy + (r + 6) * math.sin(r0),
                       sw=0.9))
    for a, lab in labels:
        r0 = math.radians(a)
        o.append(T(cx + radius * math.cos(r0), cy + radius * math.sin(r0) + 3,
                   lab, 8))
    return "".join(o)


def _bellows(cx, cy, w, h, folds=6):
    """Accordion bellows outline with a fold line at every convolution."""
    left, right = [], []
    n = folds * 10
    for i in range(n + 1):
        y = cy - h / 2.0 + h * i / float(n)
        off = (w / 2.0) * (0.72 + 0.28 * math.cos(2 * math.pi * folds * i / float(n)))
        left.append((cx - off, y))
        right.append((cx + off, y))
    o = [_poly(left, sw=1.2), _poly(right, sw=1.2)]
    for i in range(folds + 1):
        y = cy - h / 2.0 + h * i / float(folds)
        o.append(_line(cx - w * 0.36, y, cx + w * 0.36, y, sw=0.7, color=GREY))
    return "".join(o)


def _radial_hatch(cx, cy, r0, r1, a0, a1, n=40, color=BLUE, sw=1.0):
    o = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / float(n - 1))
        o.append(_line(cx + r0 * math.cos(a), cy + r0 * math.sin(a),
                       cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                       sw=sw, color=color))
    return "".join(o)


# ------------------------------------------------------------------- 6.1
@_reg
def fig_f0601():
    o = []
    o.append(T(340, 32, "Pressure transducers", 11, weight="600"))
    o.append(_line(340, 40, 340, 62, sw=1.2))
    o.append(_line(150, 62, 530, 62, sw=1.2))
    for x in (150, 340, 530):
        o.append(_line(x, 62, x, 92, sw=1.2))
    for x, lab in ((150, "Bourdon gauge"), (340, "Diaphragm"), (530, "Bellow")):
        o.append(T(x, 107, lab, 9))
    # Bourdon branch: C-type and Spiral.
    o.append(_line(150, 114, 150, 134, sw=1.1))
    o.append(_line(115, 134, 185, 134, sw=1.1))
    for x in (115, 185):
        o.append(_line(x, 134, x, 158, sw=1.1))
    o.append(T(115, 174, "C-type", 9))
    o.append(T(185, 174, "Spiral", 9))
    # Bellow branch: Differential and Absolute.
    o.append(_line(530, 114, 530, 134, sw=1.1))
    o.append(_line(495, 134, 565, 134, sw=1.1))
    for x in (495, 565):
        o.append(_line(x, 134, x, 158, sw=1.1))
    o.append(T(495, 174, "Differential", 9))
    o.append(T(565, 174, "Absolute", 9))
    # Diaphragm branch: Flat, Capsule and Corrugated.
    o.append(_line(340, 114, 340, 210, sw=1.1))
    o.append(_line(255, 210, 425, 210, sw=1.1))
    for x in (255, 340, 425):
        o.append(_line(x, 210, x, 234, sw=1.1))
    for x, lab in ((255, "Flat"), (340, "Capsule"), (425, "Corrugated")):
        o.append(T(x, 250, lab, 9))
    return _caption("".join(o), 280,
                    "Hình 6.1: Các bộ chuyển đổi áp suất.",
                    "Figure 6.1: Pressure transducers.",
                    "Sơ đồ phân loại bộ chuyển đổi áp suất thành Bourdon, màng và ống sóng với các nhánh con tương ứng.",
                    "Classification chart of pressure transducers into Bourdon, diaphragm and bellow families with their subtypes")


# ------------------------------------------------------------------- 6.2
@_reg
def fig_f0602():
    tag = "f0602"
    o = [_defs_for(tag)]
    # Movement plate and the C-shaped oval Bourdon tube.
    o.append(_poly([(300, 175), (420, 170), (455, 300), (330, 315)],
                   fill="#eef3fb", sw=1.0, close=True))
    o.append(_tube_arc(350, 215, 122, 135, 120, 15))
    o.append(_poly([(283, 332), (296, 355), (306, 355), (289, 321)], sw=1.1))
    o.append(_rect(294, 355, 12, 50, fill="#ffffff", sw=1.1))
    for y in range(366, 405, 6):
        o.append(_line(288, y, 312, y, sw=0.9, color=GREY))
    o.append(A(tag, 300, 425, 300, 407, sw=1.2))
    o.append(T(300, 440, "Applied pressure", 8))
    o.append(T(318, 372, "Stem", 8, anchor="start"))
    o.append(T(210, 378, "Fixed", 8, anchor="end"))
    o.append(T(210, 390, "open end", 8, anchor="end"))
    o.append(_line(224, 382, 288, 371, sw=0.9, color=GREY))
    # Oval cross-section inset.
    o.append(_ellipse(265, 152, 14, 9, fill="#ffffff", sw=1.2))
    o.append(_ellipse(265, 152, 8, 5, sw=0.9))
    o.append(T(60, 173, "Oval cross section", 8, anchor="start"))
    o.append(_line(150, 168, 250, 157, sw=0.9, color=GREY))
    # Pinion, hairspring and pointer.
    o.append(_gear(340, 215, 18, 12))
    o.append(_poly([(336, 215), (344, 215), (278, 128)],
                   fill=INK, sw=0.6, close=True))
    sp = []
    for i in range(90):
        a = 2 * math.pi * 2.4 * i / 89.0
        r = 2 + 0.17 * a
        sp.append((340 + r * math.cos(a), 215 + r * math.sin(a)))
    o.append(_poly(sp, sw=1.0, color=RED))
    o.append(_circle(340, 215, 2, fill=INK, sw=0))
    o.append(T(155, 203, "Hairspring", 8, anchor="end"))
    o.append(_line(160, 200, 320, 200, sw=0.9, color=GREY))
    o.append(T(155, 235, "Pinion", 8, anchor="end"))
    o.append(_line(160, 232, 318, 230, sw=0.9, color=GREY))
    # Dial scale.
    o.append(_dial(340, 215, 112, 150, 240, (152, 178, 204, 230),
                   ((230, "−1500"), (204, "−1000"), (178, "−500"), (152, "0")),
                   128))
    o.append(T(250, 295, "Dial", 8))
    # Sector, adjustable link, free end and spring.
    o.append(_poly([(438, 255), (418, 168), (372, 225)],
                   fill="#eef3fb", sw=1.2, close=True))
    for i in range(7):
        x, y = 418 + 3 * i, 168 + 14 * i
        o.append(_line(x, y, x + 6, y + 2, sw=0.8))
    o.append(_line(440, 205, 548, 205, sw=0.9, color=GREY))
    o.append(T(556, 208, "Sector", 8, anchor="start"))
    o.append(_circle(474, 249, 3, fill=INK, sw=0))
    o.append(_line(484, 248, 548, 248, sw=0.9, color=GREY))
    o.append(T(556, 251, "Free closed end", 8, anchor="start"))
    o.append(_line(468, 258, 452, 312, sw=5, color="#eef3fb"))
    o.append(_line(468, 258, 452, 312, sw=1.2))
    o.append(_circle(468, 258, 4, fill="#ffffff", sw=1.0))
    o.append(_circle(452, 312, 4, fill="#ffffff", sw=1.0))
    o.append(_line(455, 312, 548, 300, sw=0.9, color=GREY))
    o.append(T(556, 303, "Adjustable link", 8, anchor="start"))
    o.append(_poly([(348, 78), (356, 72), (364, 79), (372, 72), (380, 79),
                    (388, 72), (396, 79)], sw=1.0, color=GREY))
    o.append(_line(398, 76, 548, 100, sw=0.9, color=GREY))
    o.append(T(556, 103, "Spring", 8, anchor="start"))
    o.append(_line(430, 315, 548, 350, sw=0.9, color=GREY))
    o.append(T(556, 353, "Movement plate", 8, anchor="start"))
    return _caption("".join(o), 450,
                    "Hình 6.2: Bộ chuyển đổi ống Bourdon thông thường.",
                    "Figure 6.2: Common Bourdon tube transducer.",
                    "Ống Bourdon hình chữ C có đầu cố định nhận áp suất, đầu tự do nối cơ cấu cung, bánh răng và kim chỉ trên mặt dial.",
                    "C-shaped Bourdon tube with a fixed pressure inlet, a free end driving the sector, pinion, hairspring and dial pointer")


# ------------------------------------------------------------------- 6.3
@_reg
def fig_f0603():
    tag = "f0603"
    o = [_defs_for(tag)]
    cx, cy = 340, 190
    # Case, open to atmosphere at the top-right and at the pressure inlet.
    o.append(_poly(_arc(cx, cy, 140, 95, 350, step=4), sw=1.4, color=GREY))
    o.append(_poly(_arc(cx, cy, 140, 0, 78, step=4), sw=1.4, color=GREY))
    o.append(_line(447, 103, 466, 108, sw=1.2, color=GREY))
    # Reference tube, sealed at zero absolute pressure.
    o.append(_tube_arc(340, 180, 66, 76, 200, 340))
    for a in (200, 340):
        r0 = math.radians(a)
        o.append(_circle(340 + 76 * math.cos(r0), 180 + 76 * math.sin(r0),
                         4, fill="#ffffff", sw=1.1))
    # Sensing tube, connected to the applied pressure.
    o.append(_tube_arc(350, 200, 68, 78, 20, 160))
    o.append(_circle(340, 278, 4, fill="#ffffff", sw=1.1))
    o.append(_line(340, 278, 340, 330, sw=1.2))
    o.append(A(tag, 340, 368, 340, 334, sw=1.2))
    o.append(T(340, 385, "Applied pressure", 8))
    # Linkage to the common pointer pivot.
    o.append(_line(263, 213, 300, 188, sw=1.2))
    o.append(_line(330, 180, 432, 225, sw=1.2))
    o.append(_circle(300, 188, 3.5, fill="#ffffff", sw=1.0))
    o.append(_circle(432, 225, 3.5, fill="#ffffff", sw=1.0))
    o.append(_circle(350, 180, 4, fill="#ffffff", sw=1.1))
    o.append(_poly([(347, 180), (353, 180), (300, 105)],
                   fill=INK, sw=0.6, close=True))
    o.append(A(tag, 405, 140, 425, 132, sw=1.0, color=BLUE))
    o.append(A(tag, 390, 245, 370, 252, sw=1.0, color=BLUE))
    # Labels.
    o.append(T(340, 35, "Reference Bourdon tube sealed at zero", 8))
    o.append(T(340, 47, "absolute pressure", 8))
    o.append(_line(340, 54, 335, 104, sw=0.9, color=GREY))
    o.append(T(500, 105, "Case open to", 8, anchor="start"))
    o.append(T(500, 117, "atmospheric", 8, anchor="start"))
    o.append(T(500, 129, "pressure", 8, anchor="start"))
    o.append(_line(494, 112, 462, 100, sw=0.9, color=GREY))
    o.append(T(520, 245, "Sensing", 8, anchor="start"))
    o.append(T(520, 257, "Bourdon", 8, anchor="start"))
    o.append(T(520, 269, "tube", 8, anchor="start"))
    o.append(_line(514, 250, 440, 235, sw=0.9, color=GREY))
    return _caption("".join(o), 400,
                    "Hình 6.3: Các ống Bourdon bố trí để đo áp suất tuyệt đối.",
                    "Figure 6.3: Bourdon tubes arranged for absolute pressure measurements.",
                    "Hai ống Bourdon trong vỏ hở thông khí quyển: ống chuẩn được hàn kín ở áp suất tuyệt đối bằng không, ống sensed nối áp suất cần đo.",
                    "Two Bourdon tubes in a case open to atmosphere: a reference tube sealed at zero absolute pressure and a sensing tube linked to the applied pressure")


# ------------------------------------------------------------------- 6.4
@_reg
def fig_f0604():
    tag = "f0604"
    o = [_defs_for(tag)]
    top, bot = [], []
    for i in range(121):
        x = 160 + 3.0 * i
        u = i / 120.0
        yc = 165 - 30 * u
        th = 4 * math.pi * u
        half = 4 + 14 * abs(math.cos(th))
        top.append((x, yc - half))
        bot.append((x, yc + half))
    o.append(_poly(top, sw=1.3))
    o.append(_poly(bot, sw=1.3))
    for i in range(0, 121, 12):
        o.append(_line(top[i][0], top[i][1], bot[i][0], bot[i][1],
                       sw=0.7, color=GREY))
    o.append(_ellipse(160, 165, 8, 18, fill="#ffffff", sw=1.2))
    o.append(_poly([(520, 117), (528, 122), (528, 150), (520, 153)],
                   fill="#eef3fb", sw=1.1, close=True))
    o.append(_line(160, 165, 566, 134, sw=1.0, dash="4 4", color=GREY))
    o.append(T(570, 128, "Axis", 9, anchor="start"))
    o.append(_path("M 500 150 Q 520 165 505 185", sw=1.1, color=BLUE))
    o.append(A(tag, 497, 146, 504, 153, sw=1.0, color=BLUE))
    o.append(A(tag, 500, 182, 508, 188, sw=1.0, color=BLUE))
    o.append(T(545, 160, "Small angular", 8, anchor="start"))
    o.append(T(545, 172, "displacement", 8, anchor="start"))
    o.append(A(tag, 145, 225, 145, 185, sw=1.2))
    o.append(T(145, 240, "Applied pressure", 8))
    return _caption("".join(o), 260,
                    "Hình 6.4: Ống Bourdon xoắn dùng với phần tử điện thụ động.",
                    "Figure 6.4: Twisted Bourdon tube for use with passive electric elements.",
                    "Ống dẹt được xoắn quanh trục dọc: áp suất ở một đầu làm đầu kia quay một góc nhỏ để tác động lên phần tử điện thụ động.",
                    "A flattened tube twisted about its longitudinal axis: pressure at one end produces a small angular displacement at the other")


# ------------------------------------------------------------------- 6.5
@_reg
def fig_f0605():
    tag = "f0605"
    o = [_defs_for(tag)]
    # Housing and pressure inlet.
    o.append(_path("M 240 139 L 240 310 Q 240 322 252 322 L 428 322 "
                   "Q 440 322 440 310 L 440 139", sw=1.2))
    o.append(_rect(240, 125, 200, 14, fill="#e9e3d6", sw=1.2))
    for x in range(248, 438, 10):
        o.append(_line(x, 139, x - 8, 125, sw=0.6, color=GREY))
    o.append(_circle(300, 132, 3, fill="#ffffff", sw=1.0))
    o.append(_circle(420, 132, 3, fill="#ffffff", sw=1.0))
    o.append(_rect(330, 322, 20, 22, fill="#ffffff", sw=1.2))
    o.append(A(tag, 340, 365, 340, 347, sw=1.2))
    o.append(T(340, 380, "P", 11, weight="600"))
    # Bellows and counterbalancing spring.
    o.append(_bellows(340, 230, 130, 140, folds=7))
    o.append(_coil(340, 230, tag, turns=7, w=26, h=130))
    # Link to pointer.
    o.append(_line(300, 160, 300, 95, sw=1.2))
    o.append(_circle(300, 95, 4, fill="#ffffff", sw=1.1))
    o.append(_line(300, 95, 480, 95, sw=1.2))
    o.append(T(490, 98, "Link to pointer", 8, anchor="start"))
    o.append(_line(408, 205, 482, 205, sw=0.9, color=GREY))
    o.append(T(490, 208, "Bellows", 8, anchor="start"))
    o.append(_line(355, 250, 482, 250, sw=0.9, color=GREY))
    o.append(T(490, 253, "Spring", 8, anchor="start"))
    return _caption("".join(o), 390,
                    "Hình 6.5: Phần tử áp suất dạng ống sóng.",
                    "Figure 6.5: Bellows pressure element.",
                    "Ống sóng kim loại chịu áp suất P từ dưới lên, lò xo bên trong cân bằng lực và liên kết trên đỉnh dẫn tới kim chỉ.",
                    "Metallic bellows acted on by pressure P from below, with an internal balancing spring and a link to the pointer at the top")


# ------------------------------------------------------------------- 6.6
@_reg
def fig_f0606():
    tag = "f0606"
    o = [_defs_for(tag)]
    # Bellows, spring and case.
    o.append(_path("M 350 205 L 350 315 Q 350 335 370 335 L 510 335 "
                   "Q 530 335 530 315 L 530 205", sw=1.2))
    o.append(_line(340, 205, 365, 205, sw=1.2))
    o.append(_line(515, 205, 540, 205, sw=1.2))
    o.append(_bellows(440, 265, 110, 90, folds=5))
    o.append(_coil(440, 265, tag, turns=5, w=22, h=84))
    # Connecting link, sector and pinion.
    o.append(_line(440, 220, 440, 175, sw=1.2))
    o.append(_circle(440, 175, 3.5, fill="#ffffff", sw=1.0))
    o.append(_line(330, 175, 440, 175, sw=1.2))
    o.append(_circle(330, 175, 3.5, fill="#ffffff", sw=1.0))
    o.append(_poly([(300, 190), (270, 160), (270, 220)],
                   fill="#eef3fb", sw=1.2, close=True))
    for i in range(7):
        y = 164 + 9 * i
        o.append(_line(270, y, 264, y, sw=0.8))
    o.append(_gear(255, 190, 14, 11))
    # Pointer and scale.
    o.append(_poly([(252, 190), (258, 190), (195, 85)],
                   fill=INK, sw=0.6, close=True))
    o.append(_poly(_arc(255, 190, 115, 205, 255, step=4), sw=1.0))
    for a in (207, 219, 231, 243, 253):
        r0 = math.radians(a)
        o.append(_line(255 + 107 * math.cos(r0), 190 + 107 * math.sin(r0),
                       255 + 121 * math.cos(r0), 190 + 121 * math.sin(r0),
                       sw=0.9))
    o.append(A(tag, 440, 370, 440, 338, sw=1.2))
    o.append(T(440, 385, "Applied pressure", 8))
    # Labels.
    o.append(T(110, 100, "Pointer", 8, anchor="end"))
    o.append(_line(116, 97, 190, 88, sw=0.9, color=GREY))
    o.append(T(250, 60, "Scale", 8, anchor="start"))
    o.append(_line(248, 58, 225, 77, sw=0.9, color=GREY))
    o.append(T(335, 125, "Pinion and", 8))
    o.append(T(335, 137, "sector gauge", 8))
    o.append(_line(320, 142, 290, 162, sw=0.9, color=GREY))
    o.append(T(470, 165, "Connecting link", 8, anchor="start"))
    o.append(_line(445, 172, 462, 168, sw=0.9, color=GREY))
    o.append(T(550, 250, "Spring", 8, anchor="start"))
    o.append(_line(452, 250, 542, 250, sw=0.9, color=GREY))
    o.append(T(550, 290, "Bellows", 8, anchor="start"))
    o.append(_line(480, 290, 542, 290, sw=0.9, color=GREY))
    o.append(T(550, 330, "Case", 8, anchor="start"))
    o.append(_line(515, 330, 542, 330, sw=0.9, color=GREY))
    return _caption("".join(o), 400,
                    "Hình 6.6: Đồng hồ ống sóng thông thường.",
                    "Figure 6.6: Common bellows gauge.",
                    "Đồng hồ ống sóng có lò xo trong vỏ, áp suất tác động qua liên kết tới cung và bánh răng để quay kim trên thang đo.",
                    "Common bellows gauge with an internal spring in a case; applied pressure drives a link, sector and pinion to move the pointer over a scale")


# ------------------------------------------------------------------- 6.7
@_reg
def fig_f0607():
    tag = "f0607"
    o = [_defs_for(tag)]
    # Clamped diaphragm, undeflected and deflected profiles.
    o.append(_rect(170, 120, 10, 30, fill="url(#%s_h7)" % tag, sw=1.0))
    o.append(_rect(500, 120, 10, 30, fill="url(#%s_h7)" % tag, sw=1.0))
    o.append(_line(180, 145, 500, 145, sw=0.9, dash="4 4", color=GREY))
    o.append(_path("M 180 145 Q 340 108 500 145", sw=1.4))
    o.append(_path("M 180 151 Q 340 114 500 151", sw=1.2))
    o.append(_line(340, 95, 340, 345, sw=0.9, dash="4 4", color=GREY))
    # Radius R dimension.
    o.append(_line(200, 80, 200, 137, sw=0.9, color=GREY))
    o.append(_line(480, 80, 480, 137, sw=0.9, color=GREY))
    o.append(_line(200, 85, 480, 85, sw=1.0))
    o.append(A(tag, 212, 85, 200, 85, sw=1.0))
    o.append(A(tag, 468, 85, 480, 85, sw=1.0))
    o.append(T(340, 76, "R", 9))
    # Deflection y and thickness t.
    o.append(A(tag, 340, 145, 340, 112, sw=1.1, color=BLUE))
    o.append(T(350, 127, "y", 9, anchor="start", color=BLUE))
    o.append(_line(470, 138, 470, 145, sw=1.0))
    o.append(T(485, 147, "t", 9, anchor="start"))
    # Radial stress Sr.
    o.append(_line(180, 235, 500, 235, sw=1.1))
    o.append(_path("M 180 235 Q 340 180 500 235", sw=1.6, color=BLUE))
    o.append(T(165, 239, "Sr", 9, anchor="end", color=BLUE))
    o.append(T(168, 222, "+", 9, anchor="end"))
    o.append(T(168, 258, "−", 9, anchor="end"))
    o.append(T(515, 210, "Tension", 8, anchor="start"))
    o.append(T(515, 252, "Compression", 8, anchor="start"))
    # Tangential stress St.
    o.append(_line(180, 325, 500, 325, sw=1.1))
    o.append(_path("M 180 325 Q 340 270 500 325", sw=1.6, color=GREEN))
    o.append(T(165, 329, "St", 9, anchor="end", color=GREEN))
    o.append(T(168, 312, "+", 9, anchor="end"))
    o.append(T(168, 348, "−", 9, anchor="end"))
    o.append(T(515, 300, "Tension", 8, anchor="start"))
    o.append(T(515, 342, "Compression", 8, anchor="start"))
    return _caption("".join(o), 370,
                    "Hình 6.7: Đồng hồ màng và phân bố ứng suất.",
                    "Figure 6.7: Diaphragm gauge and its stress distribution.",
                    "Màng kim loại kẹp ở bán kính R, dày t, võng y ở tâm; hai đường cong Sr và St biểu diễn ứng suất hướng tâm và tiếp tuyến.",
                    "Clamped diaphragm of radius R and thickness t deflecting by y at the centre, with radial Sr and tangential St stress curves marked tension and compression")


# ------------------------------------------------------------------- 6.8
@_reg
def fig_f0608():
    o = []
    cx, cy = 340, 195
    o.append(_circle(cx, cy, 125, sw=1.1, dash="5 5", color=GREY))
    # Inner tangential gauge (R1 / R3) and its cue pads.
    o.append(_circle(cx, cy, 55, fill="#ffffff", sw=1.2))
    o.append(_radial_hatch(cx, cy, 25, 53, 0, 359, n=48, color=BLUE, sw=0.9))
    for a in (210, 330, 150, 30):
        r0 = math.radians(a)
        o.append(_ellipse(cx + 72 * math.cos(r0), cy + 72 * math.sin(r0),
                          11, 8, fill=INK, sw=0))
    o.append(_circle(cx, cy, 7, fill="#ffffff", sw=1.0))
    o.append(_line(cx - 11, cy, cx + 11, cy, sw=0.9))
    o.append(_line(cx, cy - 11, cx, cy + 11, sw=0.9))
    o.append(_rect(322, 180, 36, 18, fill="#ffffff", sw=0))
    o.append(T(340, 193, "R1", 10, color=BLUE, weight="600"))
    o.append(_rect(322, 255, 36, 18, fill="#ffffff", sw=0))
    o.append(T(340, 268, "R3", 10, color=BLUE, weight="600"))
    # Outer radial gauges R2 and R4.
    o.append(_radial_hatch(cx, cy, 80, 115, 205, 335, n=40, color=BLUE, sw=1.0))
    o.append(_radial_hatch(cx, cy, 80, 115, 25, 80, n=22, color=GREEN, sw=1.0))
    o.append(_line(448, 140, 492, 112, sw=0.9, color=GREY))
    o.append(T(500, 110, "R2", 9, anchor="start", color=BLUE))
    o.append(_line(440, 290, 492, 316, sw=0.9, color=GREY))
    o.append(T(500, 319, "R4", 9, anchor="start", color=GREEN))
    return _caption("".join(o), 360,
                    "Hình 6.8: Hoa thị cảm biến biến dạng bốn phần tử cho đầu dò áp suất dạng màng.",
                    "Figure 6.8: Four-element strain gauge rosette for diaphragm-type pressure transducer.",
                    "Hoa thị bốn phần tử trên màng tròn: R1 và R3 tiếp tuyến gần tâm, R2 và R4 hướng tâm gần mép, kèm bốn điểm dẫn.",
                    "Four-element rosette on a circular diaphragm: tangential gauges R1 and R3 near the centre, radial gauges R2 and R4 near the rim, with four cue pads")


# ------------------------------------------------------------------- 6.9
@_reg
def fig_f0609():
    tag = "f0609"
    o = [_defs_for(tag)]
    Tp, L, R, B = (340, 70), (220, 180), (460, 180), (340, 290)

    def arm(p, q, label, lx, ly):
        mx, my = (p[0] + q[0]) / 2.0, (p[1] + q[1]) / 2.0
        dx, dy = q[0] - p[0], q[1] - p[1]
        length = math.hypot(dx, dy)
        ux, uy = dx / length, dy / length
        o.append(_line(p[0], p[1], mx - 18 * ux, my - 18 * uy, sw=1.2))
        o.append(_line(mx + 18 * ux, my + 18 * uy, q[0], q[1], sw=1.2))
        o.append(_res(mx, my, math.degrees(math.atan2(dy, dx)),
                      length=34, amp=5))
        o.append(T(lx, ly, label, 8.5))

    arm(L, Tp, "R1 (R + ΔR)", 265, 95)
    arm(Tp, R, "R2 (R − ΔR)", 415, 95)
    arm(L, B, "R4 (R − ΔR)", 265, 265)
    arm(B, R, "R3 (R + ΔR)", 415, 265)
    # Output diagonal with its centre indicator.
    o.append(_line(340, 70, 340, 166, sw=1.2))
    o.append(_circle(340, 180, 14, fill="#ffffff", sw=1.2))
    o.append(_line(340, 194, 340, 290, sw=1.2))
    o.append(T(362, 176, "eₒ", 10, anchor="start"))
    # Excitation terminals at the bottom.
    o.append(_line(220, 180, 170, 180, sw=1.2))
    o.append(_line(170, 180, 170, 310, sw=1.2))
    o.append(_line(170, 310, 300, 310, sw=1.2))
    o.append(_circle(300, 310, 3.5, fill="#ffffff", sw=1.1))
    o.append(_line(460, 180, 510, 180, sw=1.2))
    o.append(_line(510, 180, 510, 310, sw=1.2))
    o.append(_line(510, 310, 380, 310, sw=1.2))
    o.append(_circle(380, 310, 3.5, fill="#ffffff", sw=1.1))
    o.append(T(340, 321, "eₑₓ", 10))
    return _caption("".join(o), 340,
                    "Hình 6.9: Hoa thị cảm biến biến dạng trong cầu Wheatstone.",
                    "Figure 6.9: Strain gauge rosette in a Wheatstone bridge.",
                    "Cầu Wheatstone gồm R1 và R3 tăng ΔR, R2 và R4 giảm ΔR; kích thích eₑₓ ở dưới, điện áp ra eₒ ở giữa.",
                    "Wheatstone bridge with R1 and R3 increased by ΔR, R2 and R4 decreased by ΔR, excitation eₑₓ at the bottom and output eₒ at the centre")
