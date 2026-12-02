# -*- coding: utf-8 -*-
"""Vector figures A-9 through A-11 for ABOK Unit 38 / Appendix A.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
Appendix A "Control Equipment Structure" by Sam Herb, PDF pp.506-508.
The printed diagrams are redrawn as clean inline SVG. Printed labels stay
in English; captions and aria text are bilingual. Each callable returns the
standard five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, PAPER, _arrow, _defs, _ellipse, _fig, _line,
                  _poly, _rect, _txt, svg)

AMP = chr(38) + "amp;"
WHITE = "#ffffff"
DARK = "#1f2933"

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


def T(x, y, s, size=7, anchor="middle", color=INK, weight="", underline=False):
    """One contiguous text node, optionally underlined for a box heading."""
    t = _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)
    if underline:
        t = t.replace("fill:", "text-decoration:underline;fill:", 1)
    return t


def box(o, x, y, w, h, label, size=7.5, fill="#eef3fb", stroke=INK):
    """A small labelled block with its text vertically centred."""
    o.append(_rect(x, y, w, h, fill, 1.0, stroke=stroke))
    o.append(T(x + w / 2.0, y + h / 2.0 + size * 0.35, label, size))


def defs(tag):
    """Shared vdefs with figure-specific IDs, plus a white arrow marker."""
    o = [_defs().replace('"a6"', '"%s_a6"' % tag)
                  .replace('"a7"', '"%s_a7"' % tag)
                  .replace('"h6"', '"%s_h6"' % tag)
                  .replace('"h7"', '"%s_h7"' % tag)]
    o.append('<marker id="%s_w" markerWidth="7" markerHeight="7" '
             'refX="5.5" refY="2.5" orient="auto">'
             '<path d="M0,0 L5.5,2.5 L0,5 Z" fill="%s"/></marker>' % (tag, WHITE))
    return "".join(o)


@_reg
def fig_f3809():
    """Figure A-9: DCS Saved More Than Wires."""
    tag = "f3809"
    o = [defs(tag)]

    # ------------------------------------------------ Central view (top)
    o.append(T(40, 36, "Central", 11, anchor="start", weight="600"))
    o.append(_arrow(112, 32, 182, 32, sw=1.4, head=tag + "_a6"))
    for i, s in enumerate(("many wires", "programmed", "vulnerable")):
        yy = 70 + i * 22
        o.append(_line(44, yy - 3, 52, yy - 3, sw=1.0, color=GREY))
        o.append(T(58, yy, s, 8, anchor="start"))

    o.append(_rect(200, 18, 460, 187, PAPER, 1.1, stroke=GREY, dash="5 4"))
    o.append(T(430, 40, "CENTRAL CONTROL ROOM", 9, weight="600", underline=True))

    box(o, 225, 58, 120, 42, "COMPUTER")
    for x in (370, 465, 560):
        box(o, x, 58, 85, 42, "CONTROLLER", size=7)
    o.append(_line(212, 128, 648, 128, sw=1.5, color=GREY))
    o.append(T(430, 121, "DATA HIWAY", 7.5, weight="600"))
    for x in (285, 412, 507, 602):
        o.append(_line(x, 100, x, 128, sw=0.8, color=GREY))
    for x in (250, 470):
        box(o, x, 145, 110, 40, "CONTROLLER", size=7)
    for x in (305, 525):
        o.append(_line(x, 128, x, 145, sw=0.8, color=GREY))

    # -------------------------------------------- Distributed view (bottom)
    o.append(T(40, 252, "Distributed", 11, anchor="start", weight="600"))
    o.append(_arrow(182, 248, 112, 248, sw=1.4, head=tag + "_a6"))
    for i, s in enumerate(("data highway", "configured",
                           "less risk (functional, physical)")):
        yy = 282 + i * 22
        o.append(_line(44, yy - 3, 52, yy - 3, sw=1.0, color=GREY))
        o.append(T(58, yy, s, 8, anchor="start"))

    o.append(_rect(200, 225, 460, 195, PAPER, 1.1, stroke=GREY, dash="5 4"))
    o.append(T(430, 247, "UNIT CONTROL ROOM", 9, weight="600", underline=True))

    for x in (215, 315, 415, 515):
        box(o, x, 265, 90, 42, "CONTROLLER", size=7)
    o.append(_line(212, 335, 648, 335, sw=1.5, color=GREY))
    o.append(T(430, 328, "DATA HIWAY", 7.5, weight="600"))
    for x in (260, 360, 460, 560):
        o.append(_line(x, 307, x, 335, sw=0.8, color=GREY))
    for x in (255, 455):
        box(o, x, 350, 110, 40, "CONTROLLER", size=7)
    for x in (310, 510):
        o.append(_line(x, 335, x, 350, sw=0.8, color=GREY))

    return _fig(
        svg(680, 440, "".join(o),
            esc("Figure A-9: Central control room versus distributed control "
                "on a data hiway")),
        "Hình A-9: DCS tiết kiệm hơn cả dây dẫn",
        "Figure A-9: DCS Saved More Than Wires",
        "Sơ đồ so sánh hai cách bố trí. Bên trên là Central, gồm phòng "
        "CENTRAL CONTROL ROOM với COMPUTER, các CONTROLLER và đường DATA HIWAY, "
        "có nhãn many wires, programmed và vulnerable. Bên dưới là Distributed, "
        "gồm phòng UNIT CONTROL ROOM với các CONTROLLER nối trên data highway, "
        "có nhãn configured và less risk (functional, physical).",
        "Diagram comparing two arrangements. The upper Central view shows a "
        "CENTRAL CONTROL ROOM with a COMPUTER, several CONTROLLER blocks and a "
        "DATA HIWAY bus, annotated many wires, programmed and vulnerable. The "
        "lower Distributed view shows a UNIT CONTROL ROOM with controllers on "
        "a data highway, annotated configured and less risk (functional, physical).")


@_reg
def fig_f3810():
    """Figure A-10: Typical DCS Configuration."""
    tag = "f3810"
    o = [defs(tag)]

    box(o, 40, 55, 145, 44, "Workstation as HMI", size=7.5)
    o.append(T(112, 120, "Single database configured for all stations", 7))

    # Proprietary network: workstation at left, PC add-on at right.
    o.append(_poly([(185, 77), (200, 100), (525, 100)], sw=1.2))
    o.append(T(357, 84, "Proprietary Network, often based upon a Physical Standard",
               7.5, weight="600"))

    box(o, 545, 50, 105, 44, "PC as HMI", size=8)
    o.append(_arrow(597.5, 94, 597.5, 100, sw=1.1, head=tag + "_a6"))
    o.append(T(600, 108, "Add-on configured separately", 7))

    for x in (200, 295, 390, 485):
        box(o, x, 115, 80, 40, "Controller", size=8)
        o.append(_line(x + 40, 100, x + 40, 115, sw=0.9, color=GREY))
    o.append(T(525, 170, "Usually designed For Redundancy", 7))

    return _fig(
        svg(680, 210, "".join(o),
            esc("Figure A-10: Workstation and PC as HMI above controllers "
                "on a proprietary network")),
        "Hình A-10: Cấu hình DCS điển hình",
        "Figure A-10: Typical DCS Configuration",
        "Sơ đồ có ô Workstation as HMI ở bên trái nối vào đường Proprietary "
        "Network, often based upon a Physical Standard. Bốn ô Controller nằm "
        "dưới đường mạng này. Một ô PC as HMI ở góc trên bên phải có nhãn Add-on "
        "configured separately. Ghi chú Single database configured for all "
        "stations ở dưới trạm làm việc và Usually designed For Redundancy ở "
        "dưới các bộ điều khiển.",
        "Diagram with a Workstation as HMI box on the left feeding a line "
        "labelled Proprietary Network, often based upon a Physical Standard. "
        "Four Controller boxes hang below the network. A PC as HMI box at the "
        "upper right is labelled Add-on configured separately. Notes read "
        "Single database configured for all stations and Usually designed For "
        "Redundancy.")


@_reg
def fig_f3811():
    """Figure A-11: Hybrid Defined by Industries."""
    tag = "f3811"
    o = [defs(tag)]

    o.append(_ellipse(340, 190, 272, 172, fill="#fdfdfd", sw=1.3))

    # Supplier lists flanking the oval.
    for i, s in enumerate(("ABB", "Emerson", "Honeywell", "Invensys",
                           "Siemens", "Yokogawa")):
        o.append(T(20, 100 + i * 20, s, 8, anchor="start"))
    for i, s in enumerate(("Mitsubishi", "Omron", "Rockwell",
                           "Schneider", "Siemens")):
        o.append(T(620, 120 + i * 20, s, 8, anchor="start"))

    # Three dark industry columns inside the oval.
    cols = (
        (145, "Process Industries",
         ("Petrochemical", "Refining", "Power", "Pulp & Paper")),
        (272, "Hybrid Industries",
         ("Pharmaceutical", "Fine Chemical", "Food & Beverage",
          "Consumer Packaged Goods")),
        (399, "Discrete Industries",
         ("Automotive", "Aerospace", "Machining")),
    )
    for x, heading, items in cols:
        o.append(_rect(x, 75, 120, 230, DARK, 1.0, stroke=DARK))
        o.append(T(x + 60, 97, heading, 8, color=WHITE, weight="600"))
        for i, item in enumerate(items):
            o.append(T(x + 60, 128 + i * 20, item, 7.5, color=WHITE))

    # Crossing arrows between the industry columns.
    for x1, y1, x2, y2 in ((505, 225, 155, 225), (155, 255, 505, 255),
                           (405, 285, 275, 285), (275, 220, 395, 220)):
        o.append(_arrow(x1, y1, x2, y2, sw=1.6, color=WHITE, head=tag + "_w"))

    return _fig(
        svg(680, 390, "".join(o),
            esc("Figure A-11: Hybrid Defined by Industries, from ARC "
                "Advisory Group Strategies, June 2001")),
        "Hình A-11: Hybrid được định nghĩa theo ngành (từ ARC Advisory Group Strategies, tháng 6 năm 2001)",
        "Figure A-11: Hybrid Defined by Industries (From ARC Advisory Group Strategies, June 2001)",
        "Hình oval chứa ba cột đậm: Process Industries gồm Petrochemical, "
        "Refining, Power và Pulp and Paper; Hybrid Industries gồm Pharmaceutical, "
        "Fine Chemical, Food and Beverage và Consumer Packaged Goods; Discrete "
        "Industries gồm Automotive, Aerospace và Machining. Các mũi tên chéo "
        "giữa các cột. Bên trái liệt kê ABB, Emerson, Honeywell, Invensys, "
        "Siemens và Yokogawa. Bên phải liệt kê Mitsubishi, Omron, Rockwell, "
        "Schneider và Siemens.",
        "An oval encloses three dark columns: Process Industries with "
        "Petrochemical, Refining, Power and Pulp and Paper; Hybrid Industries "
        "with Pharmaceutical, Fine Chemical, Food and Beverage and Consumer "
        "Packaged Goods; Discrete Industries with Automotive, Aerospace and "
        "Machining. Arrows cross between the columns. The left list holds ABB, "
        "Emerson, Honeywell, Invensys, Siemens and Yokogawa; the right list "
        "holds Mitsubishi, Omron, Rockwell, Schneider and Siemens.")
