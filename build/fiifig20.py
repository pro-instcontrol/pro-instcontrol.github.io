# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 20 (Solutions to Problems).

Nine figures are reused from the chapter figure suppliers with their printed
captions unchanged. Figures 4.22 and 14.20 are redrawn here because the
chapter suppliers use different captions or do not provide them.
"""
from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _path, _circle, _poly, _res, GREY, INK,
)
from fiifig03 import fig_f0313
from fiifig04 import fig_f0418, fig_f0419
from fiifig05b import fig_f0526, fig_f0527
from fiifig06b import fig_f0617
from fiifig07b import fig_f0735, fig_f0736, fig_f0737

FIGS, _reg = make_registry("20")


# ----------------------------------------------------------------- 4.22
@_reg
def fig_f2004():
    tag = "f2004"
    o = [_defs_for(tag)]

    o.append(T(270, 28, "150°C", 8.5))
    o.append(T(390, 28, "650°C", 8.5))
    for i, x in enumerate(range(295, 386, 8)):
        h = 16 if i % 4 == 0 else 9
        o.append(_line(x, 38, x, 38 + h, sw=0.8))

    o.append(_rect(90, 58, 500, 122, fill="none", sw=1.0, dash="5 4", stroke=GREY))

    o.append(_line(125, 108, 555, 108, sw=1.2))
    o.append(T(112, 101, "A", 9.5, anchor="end"))
    o.append(T(568, 101, "B", 9.5, anchor="start"))
    o.append(_res(205, 108, 0, length=38))
    o.append(T(205, 92, "R1", 9))
    o.append(_res(335, 108, 0, length=38))
    o.append(T(335, 92, "RG", 9))
    o.append(_res(465, 108, 0, length=38))
    o.append(T(465, 92, "R2", 9))

    o.append(_circle(335, 205, 18, fill="#ffffff", sw=1.2))
    o.append(_line(326, 205, 344, 205, sw=1.0))
    o.append(A(tag, 335, 214, 335, 196, sw=1.0))
    o.append(T(370, 209, "Galvanometer", 8.5, anchor="start"))
    o.append(A(tag, 335, 187, 335, 125, sw=1.1))

    o.append(_path("M 125,108 L 125,250 L 270,250 L 290,276 L 310,250 L 317,250 "
                   "L 317,223", fill="none", sw=1.2))
    o.append(T(250, 295, "Iron–constantan thermocouple", 9))

    return _caption(
        "".join(o), 310,
        "Hình 4.22 · Cặp nhiệt điện sắt–constantan.",
        "Figure 4.22 · Iron–constantan thermocouple.",
        "Mạch cặp nhiệt điện sắt–constantan với ba điện trở R1, RG, R2, đồng hồ điện "
        "và thang nhiệt độ từ 150°C đến 650°C.",
        "Iron–constantan thermocouple circuit with resistors R1, RG and R2, a "
        "galvanometer and a temperature scale from 150°C to 650°C.")


# ----------------------------------------------------------------- 14.20
@_reg
def fig_f2011():
    tag = "f2011"
    o = [_defs_for(tag)]

    o.append(T(225, 62, "Shielded cable", 9))
    o.append(_line(90, 88, 360, 88, sw=1.2))
    o.append(_line(90, 100, 360, 100, sw=1.2))
    o.append(_circle(225, 94, 13, fill="#ffffff", sw=1.1))
    o.append(_line(90, 118, 90, 182, sw=1.2))
    o.append(_line(78, 118, 102, 118, sw=1.1))
    o.append(_line(80, 125, 100, 125, sw=1.0))
    o.append(_line(85, 132, 95, 132, sw=0.9))
    o.append(_line(305, 100, 305, 118, sw=1.0))
    o.append(_line(295, 118, 315, 118, sw=1.0))
    o.append(_line(297, 125, 313, 125, sw=0.9))
    o.append(_line(300, 132, 310, 132, sw=0.8))

    o.append(_circle(90, 215, 30, fill="#ffffff", sw=1.2))
    o.append(T(90, 262, "pH electrode", 9))

    o.append(_poly([(360, 55), (360, 145), (440, 100)], fill="#eef3fb", sw=1.2))
    o.append(T(378, 82, "+", 12))
    o.append(T(378, 122, "−", 12))
    o.append(_line(440, 100, 580, 100, sw=1.2))
    o.append(T(590, 103, "V0", 9, anchor="start"))

    o.append(_line(500, 100, 500, 230, sw=1.1))
    o.append(_res(500, 140, 90, length=34))
    o.append(_res(500, 198, 90, length=34))
    o.append(T(525, 140, "RF", 9, anchor="start"))
    o.append(T(525, 198, "R1", 9, anchor="start"))
    o.append(_line(488, 230, 512, 230, sw=1.1))
    o.append(_line(491, 237, 509, 237, sw=1.0))
    o.append(_line(495, 244, 505, 244, sw=0.9))
    o.append(_line(360, 122, 500, 169, sw=1.1))

    return _caption(
        "".join(o), 280,
        "Hình 14.20 · Bài toán 1.",
        "Figure 14.20 · Problem 1.",
        "Điện cực pH nối qua cáp được che chắn vào đầu vào không đảo của bộ khuếch đại "
        "với mạch hồi tiếp gồm RF và R1.",
        "A pH electrode connected through a shielded cable to a non-inverting amplifier "
        "with an RF and R1 feedback divider.")


def _fig_f2008():
    """Reuse Fig. 7.35 with the fc label moved inside the canvas."""
    svg, vi, en, aria_vi, aria_en = fig_f0735()
    svg = svg.replace('x="672" y="206"', 'x="660" y="206"', 1)
    return svg, vi, en, aria_vi, aria_en


FIGS.update({
    "fig_f2001": fig_f0313,
    "fig_f2002": fig_f0418,
    "fig_f2003": fig_f0419,
    "fig_f2005": fig_f0526,
    "fig_f2006": fig_f0527,
    "fig_f2007": fig_f0617,
    "fig_f2008": _fig_f2008,
    "fig_f2009": fig_f0736,
    "fig_f2010": fig_f0737,
})

for _name, _fn in FIGS.items():
    globals()[_name] = _fn
