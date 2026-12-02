# -*- coding: utf-8 -*-
"""Vector figures 33-4, 33-5 and 33-6 for ABOK Unit 33, Troubleshooting.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
printed pp.415, 417 and 418. The printed line drawings are redrawn as clean
SVG. Node labels stay in printed English; captions and aria text are
bilingual. Each callable returns the standard five-tuple via ``vfig._fig()``.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _arrow, _circle, _defs, _fig, _line, _poly,
                  _rect, _txt, svg)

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


def T(x, y, s, size=8, anchor="middle", color=INK, weight=""):
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _block(x, y, w, h, fill="#eef3fb", sw=1.0):
    return _rect(x, y, w, h, fill, sw)


def _xmark(cx, cy, r=10, size=9):
    """Circled X test point with its printed X label."""
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.1)
            + T(cx, cy + size * 0.34, "X", size))


ARIA_3304_VI = (
    "Sơ đồ Chia và Chinh phục với bốn khối ở hàng trên, điểm thử X giữa khối "
    "hai và khối ba, các nhãn BAD và GOOD phía trên các mũi tên; hàng giữa gồm "
    "hai khối với một điểm X thứ hai và các nhãn GOOD, BAD; nhánh BAD đi xuống "
    "một khối cuối cùng."
)
ARIA_3304_EN = (
    "Divide and Conquer diagram with four blocks in the top row, an X test "
    "point between blocks two and three, BAD and GOOD labels above the arrows; "
    "a middle row of two blocks with a second X and GOOD, BAD labels; a "
    "downward BAD branch to one final block."
)

ARIA_3305_VI = (
    "Sơ đồ Vòng tròn xe ngựa một hộp: khối SYSTEM ở giữa trong đường viền "
    "INTERFACE BOUNDARY dạng hình chữ nhật bo góc nét đứt, với các mũi tên "
    "INPUT SIGNAL, POWER, OUTPUT SIGNAL, OPERATOR INTERFACE và GROUNDING, cùng "
    "các vòng cung đồng tâm EMI ở góc trên bên phải."
)
ARIA_3305_EN = (
    "Single-box Circle the Wagons diagram: a central SYSTEM block inside a "
    "dashed rounded INTERFACE BOUNDARY, with INPUT SIGNAL, POWER, OUTPUT SIGNAL, "
    "OPERATOR INTERFACE and GROUNDING arrows and concentric EMI arcs at the "
    "upper right."
)

ARIA_3306_VI = (
    "Sơ đồ Vòng tròn xe ngựa nhiều hộp với bốn khối, điểm X giữa hai khối ở "
    "giữa, đường viền giao diện dạng sóng nét đứt và các nhãn CONNECTIONS TO "
    "OTHER SYSTEMS, EMI, PEOPLE, POWER, CONDUCTED NOISE, SIGNAL, REFLECTED "
    "NOISE, LOAD IMPEDANCE, GROUNDING, LEAKAGE, TEMPERATURE."
)
ARIA_3306_EN = (
    "Multiple-box Circle the Wagons diagram with four blocks, an X between the "
    "two middle blocks, a wavy dashed interface boundary, and the labels "
    "CONNECTIONS TO OTHER SYSTEMS, EMI, PEOPLE, POWER, CONDUCTED NOISE, SIGNAL, "
    "REFLECTED NOISE, LOAD IMPEDANCE, GROUNDING, LEAKAGE and TEMPERATURE."
)


@_reg
def fig_f3304():
    """Figure 33-4: "Divide and Conquer" Troubleshooting Technique."""
    tag = "f3304"
    head = tag + "_a6"
    o = [_defs().replace('"a6"', '"%s"' % head)]

    # Top row: four blocks with the X test point between blocks two and three.
    for x in (30, 190, 370, 530):
        o.append(_block(x, 40, 120, 40))
    o += [_arrow(152, 60, 188, 60, sw=1.0, head=head),
          _arrow(312, 60, 329, 60, sw=1.0, head=head),
          _arrow(351, 60, 368, 60, sw=1.0, head=head),
          _arrow(492, 60, 528, 60, sw=1.0, head=head)]
    o.append(T(320, 34, "BAD", 7, color="#b03a2e", weight="600"))
    o.append(T(360, 34, "GOOD", 7, color="#2e7d4f", weight="600"))
    o.append(_xmark(340, 60))

    # Middle row: two blocks with a second X and GOOD / BAD labels.
    for x in (190, 370):
        o.append(_block(x, 140, 120, 40))
    o += [_arrow(312, 160, 329, 160, sw=1.0, head=head),
          _arrow(351, 160, 368, 160, sw=1.0, head=head)]
    o.append(T(320, 134, "GOOD", 7, color="#2e7d4f", weight="600"))
    o.append(T(360, 134, "BAD", 7, color="#b03a2e", weight="600"))
    o.append(_xmark(340, 160))

    # Downward BAD branch to the single final block.
    o.append(_arrow(340, 171, 340, 218, sw=1.0, head=head))
    o.append(T(352, 196, "BAD", 8, anchor="start", color="#b03a2e",
               weight="600"))
    o.append(_block(280, 220, 120, 40, fill="#fdf3dc"))

    return _fig(
        svg(680, 270, "".join(o),
            esc(ARIA_3304_VI + " — " + ARIA_3304_EN)),
        "Hình 33-4: Kỹ thuật “Chia và Chinh phục” (Nguồn: Control Magazine)",
        "Figure 33-4: “Divide and Conquer” Troubleshooting Technique "
        "(Courtesy of Control Magazine)",
        ARIA_3304_VI,
        ARIA_3304_EN,
    )


@_reg
def fig_f3305():
    """Figure 33-5: Circle the Wagons—Single Box Example."""
    tag = "f3305"
    head = tag + "_a6"
    o = [_defs().replace('"a6"', '"%s"' % head)]

    # Dashed rounded interface boundary around the central SYSTEM block.
    o.append('<rect x="180" y="70" width="320" height="150" rx="16" '
             'fill="none" stroke="%s" stroke-width="1.2" '
             'stroke-dasharray="6 4"/>' % INK)
    o.append(_block(270, 110, 140, 70, fill="#eef3fb", sw=1.4))
    o.append(T(340, 60, "INTERFACE BOUNDARY", 8, color=GREY, weight="600"))
    o.append(T(340, 148, "SYSTEM", 11, weight="600"))

    # Four signal/power/operator/ground connections crossing the boundary.
    o += [_arrow(60, 145, 268, 145, sw=1.1, head=head),
          _arrow(340, 45, 340, 108, sw=1.1, head=head),
          _arrow(412, 145, 620, 145, sw=1.1, head=head),
          _arrow(340, 182, 340, 240, sw=1.1, head=head),
          _arrow(290, 182, 250, 238, sw=1.1, head=head)]
    o.append(T(120, 132, "INPUT SIGNAL", 8))
    o.append(T(340, 40, "POWER", 8))
    o.append(T(560, 132, "OUTPUT SIGNAL", 8))
    o.append(T(340, 252, "OPERATOR INTERFACE", 8))
    o.append(T(250, 250, "GROUNDING", 8))

    # Concentric EMI arcs at the upper right of the boundary.
    for r in (28, 44, 60):
        o.append(_path_arc(500, 70, r))
    o.append(T(568, 44, "EMI", 8, anchor="start", color="#b03a2e",
               weight="600"))

    return _fig(
        svg(680, 290, "".join(o),
            esc(ARIA_3305_VI + " — " + ARIA_3305_EN)),
        "Hình 33-5: Ví dụ đơn lẻ Vòng tròn xe ngựa",
        "Figure 33-5: Circle the Wagons—Single Box Example",
        ARIA_3305_VI,
        ARIA_3305_EN,
    )


def _path_arc(cx, cy, r):
    """Quarter arc from (cx+r, cy) to (cx, cy-r), i.e. the upper-right quadrant."""
    return ('<path d="M%s,%s A%s,%s 0 0 0 %s,%s" fill="none" stroke="%s" '
            'stroke-width="1.0" stroke-dasharray="4 3"/>'
            % (cx + r, cy, r, r, cx, cy - r, GREY))


@_reg
def fig_f3306():
    """Figure 33-6: Circle the Wagons—Multiple Box Example."""
    tag = "f3306"
    head = tag + "_a6"
    o = [_defs().replace('"a6"', '"%s"' % head)]

    # Four boxes with an X test point between the two middle ones.
    for x in (30, 200, 370, 540):
        o.append(_block(x, 110, 120, 60))
    o += [_arrow(152, 140, 198, 140, sw=1.0, head=head),
          _arrow(322, 140, 343, 140, sw=1.0, head=head),
          _arrow(347, 140, 368, 140, sw=1.0, head=head),
          _arrow(492, 140, 538, 140, sw=1.0, head=head)]
    o.append(_xmark(345, 140))

    # Wavy dashed interface boundary crossing every interface.
    wave = []
    for i in range(65):
        x = 20 + i * 10
        wave.append((x, 100 + 3.5 * math.sin((x - 20) * math.pi / 20.0)))
    o.append(_poly(wave, fill="none", sw=1.1, color=GREY, dash="6 4"))

    # Short leaders tying the printed callouts to their boxes.
    o += [_line(150, 89, 150, 108, sw=0.8, color=GREY),
          _line(450, 89, 450, 108, sw=0.8, color=GREY),
          _line(90, 192, 90, 172, sw=0.8, color=GREY),
          _line(430, 192, 430, 172, sw=0.8, color=GREY)]

    o.append(T(110, 40, "CONNECTIONS TO OTHER SYSTEMS", 8))
    o.append(T(600, 40, "EMI", 8, color="#b03a2e", weight="600"))
    o.append(T(150, 85, "PEOPLE", 8))
    o.append(T(300, 85, "CONDUCTED NOISE", 8))
    o.append(T(450, 85, "POWER", 8))
    o.append(T(90, 200, "SIGNAL", 8))
    o.append(T(260, 200, "REFLECTED NOISE", 8))
    o.append(T(430, 200, "LOAD IMPEDANCE", 8))
    o.append(T(120, 240, "GROUNDING", 8))
    o.append(T(300, 240, "LEAKAGE", 8))
    o.append(T(480, 240, "TEMPERATURE", 8))

    # Concentric EMI arcs beside the EMI callout.
    for r in (14, 26, 38):
        o.append(_path_arc(600, 55, r))

    return _fig(
        svg(680, 270, "".join(o),
            esc(ARIA_3306_VI + " — " + ARIA_3306_EN)),
        "Hình 33-6: Ví dụ nhiều hộp Vòng tròn xe ngựa (Nguồn: Control Magazine)",
        "Figure 33-6: Circle the Wagons—Multiple Box Example "
        "(Courtesy of Control Magazine)",
        ARIA_3306_VI,
        ARIA_3306_EN,
    )
