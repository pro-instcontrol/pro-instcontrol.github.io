# -*- coding: utf-8 -*-
"""Vector figures 34-1 and 34-2 for ABOK Unit 34, Maintenance, Long-Term
Support and System Management.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp.411-412 / printed pp.423-424. The two printed line drawings are
redrawn as clean SVG with their verified printed English labels; the
caption and aria descriptions are bilingual. Each callable returns the
standard five-tuple through ``vfig._fig()``.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, INK, RED, _ellipse, _fig, _line, _poly,
                  _txt, svg)

AMP = chr(38) + "amp;"

FIGS = {}


def _reg(f):
    """Register a figure callable under its function name."""
    FIGS[f.__name__] = f
    return f


def esc(s):
    """Escape one SVG text/aria string without writing a bare ampersand."""
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


def T(x, y, s, size=5.4, anchor="middle", color=INK, weight=""):
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


# ------------------------------------------------------------------ 34-1
@_reg
def fig_f3401():
    """Figure 34-1: the MRO cost iceberg."""
    o = []

    # Title, in printed blue.
    o.append(T(340, 36, "Total Cost of Ownership", 14, color=BLUE,
               weight="600"))

    # Small green wavy acquisition band just above the waterline.
    top, bot = [], []
    for i in range(25):
        x = 232 + i * (216 / 24.0)
        y = 96 + 3.0 * math.sin(i * 0.85)
        top.append((x, y))
        bot.append((x, y + 15))
    o.append(_poly(top + list(reversed(bot)), fill="#a8d5b5", color=GREEN,
                   sw=1.3, close=True))
    o.append(T(340, 82, "Acquisition Costs", 9, color=GREEN, weight="600"))

    # Large blue MRO blob with its printed red outline.
    blob = []
    for i in range(44):
        a = 2.0 * math.pi * i / 44.0
        rx = 158 + 10 * math.sin(3 * a) + 6 * math.cos(5 * a)
        ry = 94 + 8 * math.sin(4 * a) + 5 * math.cos(2 * a)
        blob.append((340 + rx * math.cos(a), 215 + ry * math.sin(a)))
    o.append(_poly(blob, fill="#8ecae6", color=RED, sw=2.0, close=True))
    o.append(T(340, 218, "Maintenance, Repair and Operations (MRO) Costs",
               10, color=RED, weight="600"))

    vi_aria = (
        "Sơ đồ tảng băng chi phí gồm ba nhãn tiếng Anh in trên hình: Total Cost "
        "of Ownership màu xanh dương ở trên cùng, dải sóng màu xanh lá nhỏ mang "
        "nhãn Acquisition Costs, và khối lớn màu xanh dương viền đỏ mang nhãn "
        "Maintenance, Repair and Operations (MRO) Costs."
    )
    en_aria = (
        "Cost-iceberg diagram with three printed English labels: Total Cost of "
        "Ownership in blue at the top, a small green wavy band labelled "
        "Acquisition Costs, and a large light-blue blob with a red outline "
        "labelled Maintenance, Repair and Operations (MRO) Costs."
    )
    return _fig(
        svg(680, 360, "".join(o), esc(vi_aria + " " + en_aria)),
        "Hình 34-1: Chi phí MRO thường lớn hơn nhiều chi phí mua sắm",
        "Figure 34-1: MRO Costs Are Usually Much Larger Than Acquisition Costs",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 34-2
@_reg
def fig_f3402():
    """Figure 34-2: the three-legged stool of support."""
    o = []

    # Blue Process platform.
    o.append(_poly([(190, 332), (490, 332), (566, 396), (114, 396)],
                   fill="#3f6fd8", color="#2a4fa0", sw=1.5, close=True))

    # Three slender legs.
    o.append(_line(255, 88, 215, 332, sw=2.4))
    o.append(_line(340, 92, 340, 332, sw=2.4))
    o.append(_line(425, 88, 465, 332, sw=2.4))

    # Lower ring tying the three legs together.
    o.append(_ellipse(340, 266, 72, 12, fill="#ffffff", sw=1.6))

    # Cyan seat.
    o.append(_ellipse(340, 72, 106, 22, fill="#22c7d6",
                      sw=2.0, color="#1597a5"))

    # Printed English labels only.
    o.append(T(168, 205, "People", 10, weight="600"))
    o.append(T(370, 205, "Parts", 10, weight="600"))
    o.append(T(515, 205, "Information", 10, weight="600"))
    o.append(T(340, 370, "Process", 13, color="#ffdf33", weight="600"))

    vi_aria = (
        "Sơ đồ ghế ba chân: mặt ghế màu xanh ngọc, ba chân mảnh mang các nhãn "
        "tiếng Anh in trên hình là People, Parts và Information, đứng trên nền "
        "tảng màu xanh dương mang nhãn Process."
    )
    en_aria = (
        "Three-legged stool diagram with a cyan seat and three slender legs "
        "carrying the printed English labels People, Parts and Information, "
        "standing on a blue platform labelled Process."
    )
    return _fig(
        svg(680, 410, "".join(o), esc(vi_aria + " " + en_aria)),
        "Hình 34-2: Ba chân trụ của hỗ trợ là Con người, Linh kiện và Thông tin",
        "Figure 34-2: The Three Legs of Support Are People, Parts, and Information",
        vi_aria, en_aria)
