# -*- coding: utf-8 -*-
"""Vector figure 37-1 for ABOK Unit 37, Interpersonal Skills.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF p.459 / printed p.474. The printed diagram is redrawn as clean inline SVG:
a Communication box above a central Interpersonal Skills triangle, flanked
below by People and Leadership boxes. Printed labels stay in English; the
caption and aria text are bilingual. The callable returns the standard
five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _defs, _fig, _line, _poly, _rect, _txt, svg)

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


def T(x, y, s, size=7, anchor="middle", color=INK, weight="",
      underline=False):
    """One contiguous text node, optionally underlined for a box heading."""
    t = _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)
    if underline:
        t = t.replace("fill:", "text-decoration:underline;fill:", 1)
    return t


def panel(x, y, w, h, heading, items, size=7):
    """A labelled box with an underlined heading and four printed items."""
    o = [_rect(x, y, w, h, "#ffffff", 1.1, stroke=INK)]
    cx = x + w / 2.0
    o.append(T(cx, y + 22, heading, 8, weight="600", underline=True))
    for i, item in enumerate(items):
        o.append(T(cx, y + 42 + i * 19, item, size))
    return "".join(o)


@_reg
def fig_f3701():
    """Figure 37-1: Automation Professional Interpersonal Skill Domain."""
    tag = "f3701"
    o = [_defs().replace('"a6"', '"%s_a6"' % tag)
                  .replace('"a7"', '"%s_a7"' % tag)
                  .replace('"h6"', '"%s_h6"' % tag)
                  .replace('"h7"', '"%s_h7"' % tag)]

    # Communication box, centred above the triangle.
    o.append(panel(250, 20, 180, 110, "Communication",
                   ("Presentations", "Reports", "E-mail Etiquette",
                    "Conversations")))

    # Central upward-pointing triangle with its two printed lines.
    tri = ((340, 150), (395, 250), (285, 250))
    o.append(_poly(tri, fill="#f4f6fa", sw=1.2, close=True))
    o.append(T(340, 205, "Interpersonal", 7))
    o.append(T(340, 225, "Skills", 7))

    # People (left) and Leadership (right) boxes below the triangle.
    o.append(panel(60, 265, 170, 115, "People",
                   ("Roles & Responsibilities", "Interview Styles",
                    "Negotiations", "Conflicts")))
    o.append(panel(450, 265, 170, 132, "Leadership",
                   ("Motivation", "Meetings", "Teams", "Stakeholders",
                    "Consensus")))

    # Thin connectors linking the three boxes to the central triangle.
    o.append(_line(340, 130, 340, 148, sw=1.0, color=GREY))
    o.append(_line(287, 248, 228, 268, sw=1.0, color=GREY))
    o.append(_line(393, 248, 452, 268, sw=1.0, color=GREY))

    return _fig(
        svg(680, 420, "".join(o),
            esc("Automation Professional Interpersonal Skill Domain: "
                "Communication, People and Leadership around Interpersonal Skills")),
        "Hình 37-1: Kỹ năng giao tiếp giữa các cá nhân trong tự động hóa",
        "Figure 37-1: Automation Professional Interpersonal Skill Domain",
        "Sơ đồ gồm ba ô Communication, People và Leadership quanh một tam giác "
        "giữa có nhãn Interpersonal Skills. Ô Communication liệt kê Presentations, "
        "Reports, E-mail Etiquette và Conversations. Ô People liệt kê Roles and "
        "Responsibilities, Interview Styles, Negotiations và Conflicts. Ô Leadership "
        "liệt kê Motivation, Meetings, Teams, Stakeholders và Consensus. Tam giác ở giữa hướng "
        "lên về phía ô Communication.",
        "Diagram with three boxes, Communication, People and Leadership, arranged "
        "around a central upward-pointing triangle labelled Interpersonal Skills. "
        "The Communication box lists Presentations, Reports, E-mail Etiquette and "
        "Conversations. The People box lists Roles and Responsibilities, Interview "
        "Styles, Negotiations and Conflicts. The Leadership box lists Motivation, "
        "Meetings, Teams, Stakeholders and Consensus. The triangle points up toward the "
        "Communication box and sits between the People and Leadership boxes")
