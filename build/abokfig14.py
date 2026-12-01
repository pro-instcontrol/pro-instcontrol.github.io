# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 14, Control of Batch Processes
(PDF pp. 197, 199, 200, 203; printed pp. 194, 196, 197, 200).

All four printed figures are redrawn as simplified labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (INK, _arrow, _defs, _fig, _line, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


def _aria(vi, en):
    return vi.replace("&amp;", "&") + " — " + en.replace("&amp;", "&")


def _finish(h, body, vi, en):
    return _fig(svg(680, h, "".join(body), esc(_aria(vi, en))), vi, en, vi, en)


# ------------------------------------------------------------------ helpers
def _t(x, y, s, size=8, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _lbox(x, y, w, h, lines, size=8, fill="#ffffff", tcolor=None, pitch=None):
    """A labelled box; lines are centred with at least 1.5x line pitch."""
    o = [_rect(x, y, w, h, fill=fill)]
    pitch = pitch or size * 1.5
    n = len(lines)
    first = y + h / 2.0 - (n - 1) * pitch / 2.0 + size * 0.35
    for i, ln in enumerate(lines):
        o.append(_t(x + w / 2.0, first + i * pitch, ln, size,
                    color=tcolor or INK))
    return "".join(o)


def _contain(x, y1, y2):
    """S88 containment link: T-bar plus open triangle at the contained end."""
    return "".join([
        _line(x, y1, x, y2 - 10),
        _line(x - 8, y2 - 10, x + 8, y2 - 10),
        _poly([(x - 5, y2 - 3), (x + 5, y2 - 3), (x, y2 - 10)],
              fill="#ffffff", sw=0.9),
        _line(x, y2 - 3, x, y2),
    ])


def _loop(x1, y1, x2, y, color=INK):
    """A small self-reference loop entering a box from the right."""
    return "".join([
        _line(x1, y1, x2, y1),
        _line(x2, y1, x2, y),
        _arrow(x2, y, x1 + 4, y, sw=1.0, color=color),
    ])


# ------------------------------------------------------------------ 14-1
@_reg
def fig_f1401():
    """Figure 14-1 · Physical and Control Activity Model."""
    o = [_defs()]
    o += [_t(160, 30, "Physical Model", 11, weight="bold"),
          _t(470, 30, "Control Activity Model", 11, weight="bold")]

    # ---- left column: the physical model hierarchy -------------------
    GREY = "#e9e9e9"
    o += [_lbox(70, 54, 150, 30, ["Enterprise"], 9, GREY),
          _lbox(70, 92, 150, 28, ["Site"], 9, GREY),
          _lbox(70, 128, 150, 28, ["Area"], 9, GREY),
          _lbox(70, 164, 150, 36, ["Process", "Cell"], 9, INK,
                tcolor="#ffffff"),
          _lbox(70, 208, 150, 32, ["Unit"], 9, GREY),
          _lbox(100, 248, 150, 36, ["Equipment", "Module"], 9),
          _lbox(130, 292, 150, 36, ["Control", "Module"], 9),
          _t(160, 350, "Final Control Elements", 8),
          _t(160, 364, "(Actuators/Sensors)", 8)]

    # ---- right column: the control activity model --------------------
    # Top management row with its over-bracket and inter-box links.
    o += [_poly([(278, 54), (278, 44), (626, 44), (626, 54)], sw=0.9),
          _line(378, 83, 386, 83),
          _line(502, 83, 510, 83),
          _lbox(278, 54, 100, 58, ["Recipe", "Management"], 8.5, GREY),
          _lbox(386, 54, 116, 58,
                ["Production", "Planning and", "Scheduling"], 8, GREY),
          _lbox(510, 54, 116, 58,
                ["Production", "Information", "Management"], 8, GREY)]

    # Recipe management drives process management.
    o += [_poly([(328, 112), (328, 130), (420, 130), (420, 146)], sw=0.9)]

    # The right-hand information bus.
    o += [_poly([(568, 112), (568, 126), (644, 126),
                 (644, 263), (508, 263)], sw=0.9),
          _line(508, 166, 644, 166),
          _line(508, 211, 644, 211)]

    # Control hierarchy.
    o += [_lbox(392, 146, 116, 40, ["Process", "Management"], 9, INK,
                tcolor="#ffffff"),
          _lbox(392, 194, 116, 34, ["Unit", "Supervision"], 8.5, GREY),
          _lbox(392, 236, 116, 54, ["Process", "Control"], 9),
          _line(450, 186, 450, 194),
          _line(450, 228, 450, 236),
          _t(330, 252, "Loop &", 7.5),
          _t(330, 267, "Device", 7.5),
          _t(330, 282, "Control (may", 7.5),
          _t(330, 297, "be manual)", 7.5),
          _line(450, 290, 450, 300),
          _t(450, 314, "Safety Protection", 8)]
    return _finish(400, o,
        "Hình 14-1 · Physical and Control Activity Model",
        "Figure 14-1 · Physical and Control Activity Model")


# ------------------------------------------------------------------ 14-2
@_reg
def fig_f1402():
    """Figure 14-2 · Equipment Entities."""
    o = [_defs()]
    o += [_lbox(270, 30, 140, 56, ["Process", "Cell"], 10),
          _lbox(270, 120, 140, 56, ["Unit"], 11),
          _lbox(355, 212, 150, 56, ["Equipment", "Module"], 10),
          _lbox(265, 300, 150, 56, ["Control", "Module"], 10)]

    # Process Cell must contain Unit.
    o += [_contain(340, 86, 120),
          _t(352, 110, "must contain", 8, anchor="start")]

    # Unit may contain Control Module (left branch).
    o += [_poly([(300, 176), (290, 176), (290, 300)], sw=0.9),
          _contain(290, 190, 300),
          _t(282, 240, "may contain", 8, anchor="end")]

    # Unit may contain Equipment Module (right branch).
    o += [_poly([(390, 176), (390, 192), (430, 192)], sw=0.9),
          _contain(430, 192, 212),
          _t(440, 198, "may contain", 8, anchor="start")]

    # Equipment Module may contain Control Module.
    o += [_poly([(430, 268), (430, 282), (370, 282)], sw=0.9),
          _contain(370, 282, 300),
          _t(382, 278, "may contain", 8, anchor="start")]

    # Self-reference loops.
    o += [_loop(505, 232, 532, 252),
          _loop(415, 318, 442, 340),
          _line(310, 356, 310, 376),
          _arrow(310, 376, 334, 376, sw=1.0),
          _line(334, 376, 334, 358)]
    return _finish(400, o,
        "Hình 14-2 · Equipment Entities",
        "Figure 14-2 · Equipment Entities")


# ------------------------------------------------------------------ 14-3
@_reg
def fig_f1403():
    """Figure 14-3 · Procedure Model."""
    o = [_defs()]
    o += [_lbox(80, 36, 120, 40, ["Procedure"], 9),
          _lbox(80, 104, 120, 48, ["Unit", "Procedure"], 9),
          _lbox(80, 170, 120, 40, ["Operation"], 9),
          _lbox(80, 238, 120, 40, ["Phase"], 9),
          _contain(140, 76, 104),
          _contain(140, 152, 170),
          _contain(140, 210, 238)]

    # Right-hand printed definitions.
    defs = [
        (52, ["Defines overall strategy for making a batch",
              "Must exist if more than one unit is needed to make a batch"]),
        (120, ["Contiguous production sequence carried to completion on one unit",
               "Only one Unit Procedure can execute on a unit at any given time"]),
        (186, ["Takes material through physical, chemical, or biological change",
               "Only one Operation can execute on a unit at any given time"]),
        (248, ["“Smallest” element of procedural control that can accomplish",
               "process-oriented tasks.  Performs unique procedural and",
               "generally independent processing functions"]),
    ]
    for y0, lines in defs:
        for i, ln in enumerate(lines):
            o.append(_t(230, y0 + 13 * i, ln, 8.5, anchor="start"))
    return _finish(330, o,
        "Hình 14-3 · Procedure Model",
        "Figure 14-3 · Procedure Model")


# ------------------------------------------------------------------ 14-4
@_reg
def fig_f1404():
    """Figure 14-4 · Recipe Procedure to Equipment Procedure Linkage."""
    o = [_defs(),
         _rect(80, 40, 210, 248, fill="#6b6b6b", sw=0.8),
         _rect(330, 40, 220, 248, fill="#000000", sw=0.8)]

    # Domain headings.
    o += [_t(90, 62, "Recipe", 8.5, anchor="start", color="#ffffff",
             weight="bold"),
          _t(90, 75, "Domain", 8.5, anchor="start", color="#ffffff",
             weight="bold"),
          _t(540, 62, "Equipment", 8.5, anchor="end", color="#ffffff",
             weight="bold"),
          _t(540, 75, "Control", 8.5, anchor="end", color="#ffffff",
             weight="bold"),
          _t(540, 88, "Domain", 8.5, anchor="end", color="#ffffff",
             weight="bold")]

    # Recipe domain hierarchy.
    o += [_lbox(150, 90, 96, 36, ["Recipe", "Procedure"], 8),
          _lbox(150, 138, 96, 36, ["Recipe Unit", "Procedure"], 8),
          _lbox(150, 186, 96, 36, ["Recipe", "Operation"], 8),
          _lbox(150, 234, 96, 36, ["Recipe", "Phase"], 8),
          _contain(198, 126, 138),
          _contain(198, 174, 186),
          _contain(198, 222, 234)]

    # Where the instructions and the control logic reside.
    o += [_t(88, 238, "Recipe", 7.5, anchor="start", color="#ffffff"),
          _t(88, 249.5, "Instructions", 7.5, anchor="start",
             color="#ffffff"),
          _t(88, 261, "reside here", 7.5, anchor="start", color="#ffffff"),
          _t(460, 232, "Equipment", 7.5, anchor="start", color="#ffffff"),
          _t(460, 243.5, "control", 7.5, anchor="start", color="#ffffff"),
          _t(460, 255, "logic", 7.5, anchor="start", color="#ffffff"),
          _t(460, 266.5, "resides", 7.5, anchor="start", color="#ffffff"),
          _t(460, 278, "here", 7.5, anchor="start", color="#ffffff")]

    # Equipment phase and the phase-level linkage.  The arrow is drawn in
    # three pieces so it stays visible on grey panel, white gap and black.
    o += [_lbox(352, 234, 104, 36, ["Equipment", "Phase"], 8),
          _line(246, 252, 290, 252, sw=1.3, color="#ffffff"),
          _line(290, 252, 330, 252, sw=1.3),
          _arrow(330, 252, 350, 252, sw=1.3, color="#ffffff"),
          _t(310, 222, "At the", 7.5, color="#111"),
          _t(310, 233.5, "Phase", 7.5, color="#111"),
          _t(310, 245, "Level", 7.5, color="#111")]
    return _finish(320, o,
        "Hình 14-4 · Recipe Procedure to Equipment Procedure Linkage",
        "Figure 14-4 · Recipe Procedure to Equipment Procedure Linkage")
