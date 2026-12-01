# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 16, Environmental Monitoring
(PDF pp. 209-217; printed pp. 207-215).

The two printed line drawings are redrawn with their verified callout labels;
the three printed photographs are redrawn as clean vector schematics with no
invented labels.  Each callable returns the standard five-tuple through
vfig._fig().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (INK, _arrow, _circle, _defs, _ellipse, _fig, _line, _poly,
                  _rect, _txt, svg)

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


# ------------------------------------------------------------------ 16-1
@_reg
def fig_f1601():
    """Figure 16-1 · Typical CEMS Enclosure."""
    o = [_defs()]
    o.append(_t(340, 30, "CEMS Panel", 10, weight="bold"))

    # Cabinet shell and centre divider.
    o += [_rect(170, 50, 340, 340, fill="#fbfaf7", sw=1.6),
          _rect(175, 55, 330, 330, fill="none", sw=0.7),
          _line(340, 50, 340, 390, sw=1.2)]

    # Left column: distribution, conditioning, chiller, pumps.
    o += [_rect(182, 66, 146, 40, fill="#e9eef2"),
          _rect(190, 74, 20, 24, fill="#ffffff", sw=0.9),
          _rect(218, 74, 20, 24, fill="#ffffff", sw=0.9),
          _line(246, 86, 320, 86, sw=0.9),
          _rect(182, 146, 146, 62, fill="#e9eef2"),
          _rect(192, 156, 38, 40, fill="#ffffff", sw=0.9),
          _rect(238, 156, 38, 40, fill="#ffffff", sw=0.9),
          _rect(284, 156, 34, 40, fill="#ffffff", sw=0.9),
          _line(182, 198, 328, 198, sw=0.8, dash="4 3"),
          _rect(182, 250, 70, 42, fill="#e9eef2"),
          _poly([(190, 272), (197, 260), (204, 272), (211, 260),
                 (218, 272), (225, 260), (232, 272), (240, 260)],
                sw=1.0),
          _rect(260, 300, 68, 42, fill="#e9eef2"),
          _circle(278, 321, 10, fill="#ffffff", sw=0.9),
          _circle(310, 321, 10, fill="#ffffff", sw=0.9)]

    # Right column: PLC, HMI, recorder, three analyser shelves.
    o += [_rect(348, 66, 154, 22, fill="#e9eef2"),
          _circle(360, 77, 2.2, fill=INK, sw=0),
          _circle(370, 77, 2.2, fill="#ffffff", sw=0.8),
          _circle(380, 77, 2.2, fill="#ffffff", sw=0.8),
          _rect(348, 110, 154, 30, fill="#e9eef2"),
          _rect(356, 116, 78, 18, fill="#ffffff", sw=0.9),
          _line(356, 125, 425, 125, sw=0.8),
          _circle(474, 125, 6, fill="#ffffff", sw=0.9),
          _rect(348, 160, 154, 32, fill="#e9eef2"),
          _poly([(356, 184), (372, 184), (380, 172), (392, 184),
                 (410, 168), (428, 184), (444, 176), (460, 184),
                 (492, 184)], sw=1.0),
          _rect(348, 215, 154, 28, fill="#e9eef2"),
          _rect(348, 255, 154, 28, fill="#e9eef2"),
          _rect(348, 295, 154, 28, fill="#e9eef2")]
    for y in (225, 265, 305):
        o += [_line(360, y, 420, y, sw=2.0),
              _circle(468, y, 4, fill="#ffffff", sw=0.8),
              _circle(484, y, 4, fill="#ffffff", sw=0.8)]

    # Left-hand printed callouts, with leaders into the left column.
    for label, ly, ty in (
        ("Power Distribution Panel", 86, 82),
        ("Sample Conditioning System", 170, 166),
        ("Sample Chiller", 268, 264),
        ("Sample Pumps", 322, 318),
    ):
        o.append(_line(163, ty, 182, ty, sw=0.9))
        o.append(_t(160, ly, label, 8, anchor="end"))

    # Right-hand printed callouts, with leaders into the right column.
    for label, ly, ty in (
        ("PLC", 85, 77),
        ("Local HMI", 130, 125),
        ("Chart Recorder", 180, 175),
        ("CO Analyzer", 235, 229),
        ("NOX Analyzer", 275, 269),
        ("O2 Analyzer", 320, 309),
    ):
        o.append(_line(517, ly - 4, 502, ty, sw=0.9))
        o.append(_t(520, ly, label, 8, anchor="start"))

    return _finish(430, o,
        "Hình 16-1 · Typical CEMS Enclosure",
        "Figure 16-1 · Typical CEMS Enclosure")


# ------------------------------------------------------------------ 16-2
@_reg
def fig_f1602():
    """Figure 16-2 · Typical Class 1 Division 1 Heated Sample Probe."""
    o = [_defs()]

    # Probe tube and tapered inlet tip.
    o += [_rect(90, 138, 380, 24, fill="#e9eef2", sw=1.4),
          _line(90, 145, 470, 145, sw=0.8, color="#7d8790"),
          _line(90, 155, 470, 155, sw=0.8, color="#7d8790"),
          _poly([(90, 138), (58, 150), (90, 162)],
                fill="#d9e0e5", sw=1.2, close=True)]
    for x in (100, 108, 116):
        o.append(_line(x, 141, x, 159, sw=0.7, color="#7d8790"))

    # Heating bands along the tube and an in-line check valve.
    for x in (140, 190, 240, 290):
        o.append(_rect(x, 137, 12, 26, fill="#f3e7d3", sw=0.6))
    o += [_poly([(344, 139), (344, 161), (358, 150)],
                fill="#ffffff", sw=1.0, close=True),
          _line(358, 150, 374, 150, sw=0.9)]

    # Process flange, coupling and bolt holes.
    o += [_rect(398, 124, 26, 52, fill="#d9dee2", sw=1.3),
          _rect(430, 133, 18, 34, fill="#c9d1d6", sw=1.1)]
    for x in (405, 417):
        for y in (132, 168):
            o.append(_circle(x, y, 2.4, fill="#ffffff", sw=0.8))

    # Heated head with its heater winding and electrical conduit.
    o += [_rect(470, 105, 120, 90, fill="#f3e7d3", sw=1.4),
          _rect(480, 116, 100, 38, fill="#ffffff", sw=0.8),
          _poly([(482, 182), (494, 172), (506, 182), (518, 172),
                 (530, 182), (542, 172), (554, 182), (566, 172),
                 (578, 182)], sw=1.1, color="#b45309"),
          _poly([(530, 105), (530, 82), (642, 82)], sw=1.2),
          _line(534, 105, 534, 86, sw=0.9)]

    # Sample outlet, coupling and trailing heated line.
    o += [_rect(590, 138, 22, 24, fill="#d9dee2", sw=1.0),
          _line(612, 145, 654, 145, sw=1.2),
          _line(612, 155, 654, 155, sw=1.2),
          _rect(648, 140, 10, 20, fill="#c9d1d6", sw=0.8)]

    return _finish(280, o,
        "Hình 16-2 · Typical Class 1 Division 1 Heated Sample Probe",
        "Figure 16-2 · Typical Class 1 Division 1 Heated Sample Probe")


# ------------------------------------------------------------------ 16-3
@_reg
def fig_f1603():
    """Figure 16-3 · Schematic Diagram of a Sample Bundle."""
    o = [_defs()]

    # Concentric bundle: jacket, insulation, heater transfer, bore.
    cx, cy = 340, 215
    o += [_circle(cx, cy, 135, fill="#d8d3c8", sw=1.6),
          _circle(cx, cy, 120, fill="#efece4", sw=1.2),
          _circle(cx, cy, 100, fill="#cfd6d2", sw=1.2),
          _circle(cx, cy, 82, fill="#ffffff", sw=1.2)]

    # Two hatched sample tubes, heater capsule, sensor and blow-back port.
    o += [_circle(312, 205, 24, fill="url(#h6)", sw=1.1),
          _circle(368, 205, 24, fill="url(#h7)", sw=1.1),
          _ellipse(340, 162, 32, 8, fill="#f3e7d3", sw=1.0),
          _circle(340, 262, 9, fill="#ffffff", sw=1.0),
          _line(340, 271, 340, 282, sw=0.9),
          _circle(462, 215, 7, fill="#ffffff", sw=1.0),
          _line(469, 215, 478, 215, sw=0.9)]

    # Eight verbatim printed callouts, emitted in survey order and spaced
    # into separate bands so no two text boxes can touch.
    callouts = [
        ("Waterproof Jacket", (340, 45, "middle"),
         _line(340, 50, 340, 80, sw=0.9)),
        ("Insulation", (190, 120, "end"),
         _line(192, 116, 228, 130, sw=0.9)),
        ("Self Limiting or High Temperature Heater", (485, 120, "start"),
         _poly([(483, 116), (462, 116), (358, 158)], sw=0.9)),
        ("Blow Back Line (if required)", (485, 215, "start"),
         _line(483, 211, 470, 215, sw=0.9)),
        ("Heater Transfer Layer", (190, 165, "end"),
         _line(192, 161, 246, 178, sw=0.9)),
        ("Sample Line Typically Heavywall Teflon", (485, 165, "start"),
         _poly([(483, 161), (455, 161), (390, 196)], sw=0.9)),
        ("Temperature Sensor", (190, 215, "end"),
         _poly([(192, 211), (208, 211), (332, 258)], sw=0.9)),
        ("Calibration Gas May Be Heater or Unheated. "
         "Tube Material Typically Identical to Sample Line",
         (340, 400, "middle"), None),
    ]
    for label, (x, y, anchor), leader in callouts:
        if leader:
            o.append(leader)
        o.append(_t(x, y, label, 8, anchor=anchor))

    return _finish(440, o,
        "Hình 16-3 · Schematic Diagram of a Sample Bundle",
        "Figure 16-3 · Schematic Diagram of a Sample Bundle")


# ------------------------------------------------------------------ 16-4
@_reg
def fig_f1604():
    """Figure 16-4 · Example of Typical Multi-pollutant Analyzer."""
    o = [_defs()]

    # Rack frame and perforated mounting rails.
    o += [_rect(110, 40, 460, 280, fill="#fbfaf7", sw=1.6),
          _rect(117, 48, 8, 264, fill="#d9dee2", sw=0.8),
          _rect(555, 48, 8, 264, fill="#d9dee2", sw=0.8)]
    for y in range(58, 306, 28):
        o += [_circle(121, y, 1.8, fill="#ffffff", sw=0.7),
              _circle(559, y, 1.8, fill="#ffffff", sw=0.7)]

    # Controller with display, trend trace and controls.
    o += [_rect(136, 56, 400, 76, fill="#e9eef2", sw=1.2),
          _rect(154, 70, 190, 48, fill="#26313c", sw=0.9),
          _poly([(162, 106), (180, 106), (190, 92), (204, 106),
                 (222, 84), (240, 106), (262, 96), (282, 106),
                 (306, 88), (334, 106)], sw=1.1, color="#8fd0a8"),
          _line(162, 78, 334, 78, sw=0.7, color="#7f9aad")]
    for x in (374, 398, 422):
        o.append(_circle(x, 86, 8, fill="#ffffff", sw=1.0))
    o += [_rect(458, 76, 62, 20, fill="#ffffff", sw=0.8),
          _line(458, 86, 520, 86, sw=0.7)]

    # Three analyser modules with front-panel slots and status lamps.
    for y in (146, 216, 286):
        o.append(_rect(136, y, 400, 56 if y < 286 else 24,
                       fill="#eef2f5", sw=1.1))
        if y < 286:
            o += [_rect(154, y + 12, 120, 30, fill="#ffffff", sw=0.8),
                  _line(162, y + 22, 260, y + 22, sw=0.8),
                  _line(162, y + 32, 244, y + 32, sw=0.8)]
            for x in (300, 324, 348, 372):
                o.append(_circle(x, y + 27, 4, fill="#ffffff", sw=0.8))
            o += [_rect(400, y + 16, 60, 22, fill="#ffffff", sw=0.8),
                  _line(400, y + 27, 460, y + 27, sw=0.7)]
        else:
            for x in range(158, 510, 28):
                o.append(_line(x, y + 16, x + 18, y + 16, sw=0.9))

    return _finish(360, o,
        "Hình 16-4 · Example of Typical Multi-pollutant Analyzer",
        "Figure 16-4 · Example of Typical Multi-pollutant Analyzer")


# ------------------------------------------------------------------ 16-5
@_reg
def fig_f1605():
    """Figure 16-5 · Source Test Van at a Power Plant."""
    o = [_defs()]

    # Ground line, plant building and tapered stack with a plume.
    o += [_line(40, 300, 645, 300, sw=1.3),
          _rect(582, 232, 76, 68, fill="#eceef0", sw=1.1),
          _poly([(510, 300), (522, 70), (558, 70), (570, 300)],
                fill="#d9dee2", sw=1.3, close=True),
          _rect(516, 62, 48, 10, fill="#c9d1d6", sw=1.1),
          _circle(540, 48, 10, fill="#eef1f3", sw=0.8),
          _circle(560, 36, 14, fill="#eef1f3", sw=0.8),
          _circle(586, 24, 18, fill="#eef1f3", sw=0.8)]
    for y in (120, 180, 240):
        o.append(_line(515, y, 565, y, sw=0.7, color="#9aa3aa"))

    # Pipe rack behind the van: supports and three horizontal pipes.
    for x in (382, 422, 462):
        o.append(_line(x, 180, x, 300, sw=1.2))
    for y in (194, 210, 226):
        o += [_line(350, y, 506, y, sw=2.2, color="#9aa3aa"),
              _line(350, y + 3, 506, y + 3, sw=0.7, color="#6f7981")]

    # Source-test van: body, cab, glazing, wheels and sampling mast.
    o += [_rect(70, 205, 250, 65, fill="#f3e7d3", sw=1.4),
          _poly([(320, 225), (352, 225), (372, 245), (372, 270),
                 (320, 270)], fill="#f3e7d3", sw=1.4, close=True),
          _rect(84, 214, 58, 28, fill="#ffffff", sw=0.8),
          _rect(150, 214, 58, 28, fill="#ffffff", sw=0.8),
          _rect(216, 214, 58, 28, fill="#ffffff", sw=0.8),
          _poly([(336, 232), (352, 232), (364, 246), (364, 254),
                 (336, 254)], fill="#ffffff", sw=0.8, close=True),
          _line(70, 262, 320, 262, sw=0.9)]
    for x in (126, 310):
        o += [_circle(x, 275, 20, fill="#39434b", sw=1.0),
              _circle(x, 275, 8, fill="#ffffff", sw=0.9)]
    o += [_line(190, 205, 190, 150, sw=1.4),
          _rect(182, 138, 16, 12, fill="#ffffff", sw=0.9),
          _poly([(198, 150), (230, 150), (240, 162), (270, 162),
                 (280, 205)], sw=1.0, dash="4 3")]

    return _finish(340, o,
        "Hình 16-5 · Source Test Van at a Power Plant",
        "Figure 16-5 · Source Test Van at a Power Plant")
