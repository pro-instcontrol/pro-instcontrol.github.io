# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 13, figures 13.9-13.15.

All drawings are simplified vector redraws of the printed pages. Shared
helpers come from ``fiifig09_common``; this module only draws figures.
"""
import math

from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _circle, _poly, _path, BLUE, GREY, INK,
)

FIGS, _reg = make_registry("b")


# ------------------------------------------------------------------- 13.9
@_reg
def fig_f1309():
    tag = "f1309"
    o = [_defs_for(tag)]
    y = 170
    # Two runs of fibre with a narrow break at the centre.
    o.append(_line(178, y - 4, 332, y - 4, sw=1.3))
    o.append(_line(178, y + 4, 332, y + 4, sw=1.3))
    o.append(_line(348, y - 4, 502, y - 4, sw=1.3))
    o.append(_line(348, y + 4, 502, y + 4, sw=1.3))
    o.append(A(tag, 100, y, 174, y, color=BLUE))
    o.append(T(135, y + 26, "Light in", 10))
    o.append(A(tag, 506, y, 580, y, color=BLUE))
    o.append(T(543, y + 26, "Light out", 10))
    # Shutter descending into the gap.
    o.append(A(tag, 340, 80, 340, 150, color=INK))
    o.append(_line(330, 158, 350, 158, sw=1.6, color=INK))
    return _caption("".join(o), 260,
                    "Hình 13.9 · Công tắc màn trập.",
                    "Figure 13.9 · Shutter switch.",
                    "Sợi quang nằm ngang có khe hở ở giữa; mũi tên đi xuống biểu thị "
                    "màn trập chắn đường sáng, với các nhãn Light in và Light out.",
                    "A horizontal optical fibre with a central gap; a downward arrow "
                    "marks the shutter blocking the light path, with Light in and "
                    "Light out labels")


# ------------------------------------------------------------------ 13.10
@_reg
def fig_f1310():
    tag = "f1310"
    o = [_defs_for(tag)]
    y = 150
    o.append(_line(210, y - 4, 446, y - 4, sw=1.3))
    o.append(_line(210, y + 4, 446, y + 4, sw=1.3))
    o.append(A(tag, 208, y, 126, y, color=BLUE))
    o.append(T(166, y + 26, "Light out", 10))
    # Dashed ray to the angled mirror, then the reflected ray.
    o.append(_line(446, y, 544, y, sw=1.2, color=GREY, dash="5 5"))
    o.append(_line(490, 96, 594, 200, sw=1.6))
    o.append(T(566, 108, "Mirror", 9, anchor="start"))
    o.append(A(tag, 544, y, 478, 84, color=BLUE))
    # Source below the mirror.
    o.append(_line(544, y, 544, 236, sw=1.2, color=GREY, dash="5 5"))
    o.append(_rect(530, 238, 28, 42, fill="url(#f1310_h6)", sw=1.1))
    o.append(T(544, 302, "Light source", 10))
    return _caption("".join(o), 330,
                    "Hình 13.10 · Công tắc phản xạ.",
                    "Figure 13.10 · Reflective switch.",
                    "Sợi quang dẫn tới gương nghiêng; tia phản xạ hướng lên trái và "
                    "nguồn sáng có vạch chéo nằm bên dưới, có nhãn Light out và "
                    "Light source.",
                    "A fibre leads to an angled mirror, the reflected ray turns up "
                    "and left, and a hatched light source sits below, with Light "
                    "out and Light source labels")


# ------------------------------------------------------------------ 13.11
@_reg
def fig_f1311():
    tag = "f1311"
    o = [_defs_for(tag)]
    y = 150
    o.append(_line(172, y - 4, 336, y - 4, sw=1.3))
    o.append(_line(172, y + 4, 336, y + 4, sw=1.3))
    o.append(_line(356, y - 4, 500, y - 4, sw=1.3))
    o.append(_line(356, y + 4, 500, y + 4, sw=1.3))
    o.append(A(tag, 100, y, 168, y, color=BLUE))
    o.append(T(132, y + 26, "Light in", 10))
    o.append(A(tag, 504, y, 586, y, color=BLUE))
    o.append(T(548, y + 26, "Light out", 10))
    o.append(A(tag, 346, 76, 346, 142, color=INK))
    # Dashed rays of the optical microswitch crossing into the fibre.
    for x1, x2 in ((316, 488), (346, 504), (376, 520)):
        o.append(A(tag, x1, 224, x2, 158, color=BLUE, dash="6 5", sw=1.1))
    o.append(T(420, 250, "Optical microswitch", 10))
    return _caption("".join(o), 280,
                    "Hình 13.11 · Các công tắc sợi quang.",
                    "Figure 13.11 · Fibre optic switches.",
                    "Sợi quang bị ngắt bởi một mũi tên từ trên xuống; các tia đứt "
                    "nét từ công tắc vi quang chéo tới đầu sợi, với nhãn Light in, "
                    "Light out và Optical microswitch.",
                    "A fibre is interrupted by a downward arrow while dashed rays "
                    "from an optical microswitch cross toward the fibre end, with "
                    "Light in, Light out and Optical microswitch labels")


# ------------------------------------------------------------------ 13.12
@_reg
def fig_f1312():
    tag = "f1312"
    o = [_defs_for(tag)]
    y = 182
    top = [(250, 108), (440, 108), (440, 146), (425, 130), (410, 166),
           (395, 130), (380, 166), (365, 130), (350, 166), (335, 130),
           (320, 166), (305, 130), (290, 166), (275, 130), (260, 166),
           (250, 146)]
    bot = [(250, 252), (440, 252), (440, 214), (425, 230), (410, 194),
           (395, 230), (380, 194), (365, 230), (350, 194), (335, 230),
           (320, 194), (305, 230), (290, 194), (275, 230), (260, 194),
           (250, 214)]
    o.append(_poly(top, fill="#eef3fb", sw=1.3, close=True))
    o.append(_poly(bot, fill="#eef3fb", sw=1.3, close=True))
    o.append(_line(244, y - 4, 446, y - 4, sw=1.3))
    o.append(_line(244, y + 4, 446, y + 4, sw=1.3))
    o.append(A(tag, 92, y, 240, y, color=BLUE))
    o.append(T(160, y + 28, "Light in", 10))
    o.append(A(tag, 450, y, 596, y, color=BLUE))
    o.append(T(522, y + 28, "Light out", 10))
    o.append(A(tag, 345, 64, 345, 102, color=INK))
    o.append(T(345, 50, "Applied force", 10))
    return _caption("".join(o), 300,
                    "Hình 13.12 · Cảm biến áp suất dùng nguyên lý điều chế cường độ.",
                    "Figure 13.12 · A pressure sensor using intensity modulation principle.",
                    "Sợi quang đi giữa hai hàm răng sóng; mũi tên Applied force ép "
                    "từ trên xuống làm biến dạng đường sáng, có nhãn Light in và "
                    "Light out.",
                    "An optical fibre passes between two corrugated jaws while an "
                    "Applied force arrow presses from above, with Light in and "
                    "Light out labels")


# ------------------------------------------------------------------ 13.13
@_reg
def fig_f1313():
    tag = "f1313"
    o = [_defs_for(tag)]
    y = 190
    for cx, cy in ((280, 162), (320, 218), (360, 162), (400, 218),
                   (440, 162), (480, 218), (520, 162)):
        o.append(_circle(cx, cy, 18, sw=1.1))
    pts = []
    for i in range(81):
        x = 160 + i * 5
        pts.append((x, y - 10 * math.cos((x - 280) * math.pi / 40.0)))
    o.append(_poly(pts, color=BLUE, sw=1.8))
    o.append(A(tag, 90, y, 156, y, color=BLUE))
    o.append(T(120, y + 28, "Light in", 10))
    o.append(A(tag, 566, y, 630, y, color=BLUE))
    o.append(T(598, y + 28, "Light out", 10))
    o.append(A(tag, 520, 72, 520, 128, color=INK))
    o.append(T(520, 58, "Applied force", 10))
    return _caption("".join(o), 280,
                    "Hình 13.13 · Cảm biến áp suất vi uốn cong dựa trên nguyên lý điều chế cường độ.",
                    "Figure 13.13 · A microbend pressure sensor based on intensity modulation principle.",
                    "Sợi quang uốn sóng qua các vòng xếp xen kẽ; mũi tên Applied "
                    "force tác động từ trên xuống, với nhãn Light in và Light out.",
                    "A woven fibre path threads through alternating circles while "
                    "an Applied force arrow presses from above, with Light in and "
                    "Light out labels")


# ------------------------------------------------------------------ 13.14
@_reg
def fig_f1314():
    tag = "f1314"
    o = [_defs_for(tag)]
    for cx, letter in ((170, "(a)"), (510, "(b)")):
        for dx in (-12, -4, 4, 12):
            o.append(_poly([(cx + dx, 108), (cx + dx, 238), (cx, 258)], sw=1.2))
        o.append(A(tag, cx - 8, 72, cx - 8, 104, color=BLUE))
        o.append(A(tag, cx + 8, 104, cx + 8, 72, color=BLUE))
        o.append(T(cx - 20, 66, "Light in", 9, anchor="end"))
        o.append(T(cx + 20, 66, "Light out", 9, anchor="start"))
        o.append(A(tag, cx, 238, cx - 6, 256, color=GREY, sw=1.0))
        o.append(A(tag, cx, 238, cx + 6, 256, color=GREY, sw=1.0))
        o.append(T(cx, 300, letter, 10))
    # (a) reflective boundary with hatching.
    o.append(_line(112, 274, 228, 274, sw=1.3))
    for i in range(10):
        x = 118 + i * 12
        o.append(_line(x, 274, x - 8, 282, sw=0.7, color=GREY))
    # (b) liquid container around the probe tips.
    o.append(_poly([(444, 198), (444, 280), (576, 280), (576, 198)], sw=1.3))
    o.append(_line(446, 228, 574, 228, sw=1.0, color=GREY))
    return _caption("".join(o), 330,
                    "Hình 13.14 · Cảm biến điều chế cường độ: (a) cảm biến tiếp cận; (b) cảm biến pH.",
                    "Figure 13.14 · Intensity-modulating sensors: (a) proximity sensor; (b) pH sensor.",
                    "Hai đầu dò sợi quang song song gồm (a) cảm biến tiếp cận phản "
                    "xạ tại ranh giới và (b) cảm biến pH nhúng trong dụng cụ chứa; "
                    "mỗi đầu có nhãn Light in và Light out.",
                    "Two parallel fibre probes: (a) a proximity sensor reflecting at "
                    "a boundary and (b) a pH sensor dipped in a container; each has "
                    "Light in and Light out labels")


# ------------------------------------------------------------------ 13.15
@_reg
def fig_f1315():
    tag = "f1315"
    o = [_defs_for(tag)]
    y = 170
    o.append(_rect(118, y - 9, 116, 18, fill="url(#f1315_h6)", sw=1.1))
    o.append(_rect(446, y - 9, 116, 18, fill="url(#f1315_h6)", sw=1.1))
    o.append(A(tag, 78, y, 114, y, color=BLUE))
    o.append(T(96, y + 28, "Light in", 10))
    o.append(A(tag, 566, y, 606, y, color=BLUE))
    o.append(T(586, y + 28, "Light out", 10))
    # Ray bundle through two collimating lenses.
    o.append(_line(234, y, 300, 148, sw=1.1, color=BLUE))
    o.append(_line(234, y, 300, 192, sw=1.1, color=BLUE))
    o.append(_line(300, 148, 380, 148, sw=1.1, color=BLUE))
    o.append(_line(300, 192, 380, 192, sw=1.1, color=BLUE))
    o.append(_line(380, 148, 446, y, sw=1.1, color=BLUE))
    o.append(_line(380, 192, 446, y, sw=1.1, color=BLUE))
    for cx in (300, 380):
        d = ("M %s 122 A 20 48 0 1 0 %s 218 A 20 48 0 1 0 %s 122"
             % (cx, cx, cx))
        o.append(_path(d, sw=1.3))
    # Central shutter rising into the beam.
    o.append(_rect(334, 226, 14, 76, fill=INK, sw=0))
    o.append(A(tag, 341, 332, 341, 306, color=INK))
    return _caption("".join(o), 350,
                    "Hình 13.15 · Cảm biến màn trập thay đổi.",
                    "Figure 13.15 · Variable shutter sensor.",
                    "Chùm tia từ sợi quang đi qua hai thấu kính hội tụ; màn trập "
                    "ở giữa dịch lên xuống làm đổi cường độ sáng, với nhãn Light in "
                    "và Light out.",
                    "A ray bundle from the input fibre passes through two collimating "
                    "lenses; a central shutter moves into the beam to vary the "
                    "transmitted intensity, with Light in and Light out labels")
