# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 17, Building Automation
(PDF pp. 218-227; printed pp. 217-226).

The three printed figures are redrawn as clean vector schematics with their
verified labels only; no axis titles, invented ticks or extra callouts are
added.  Each callable returns the standard five-tuple through vfig._fig().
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


def _dashline(x1, y1, x2, y2):
    """A thin dotted leader from a label to its curve."""
    return _line(x1, y1, x2, y2, sw=0.7, dash="2 3", color="#888888")


# ------------------------------------------------------------------ 17-1
@_reg
def fig_f1701():
    """Figure 17-1 · Automated Buildings Evolution."""
    o = [_defs()]
    o.append(_t(340, 30, "Total Automated Building Market", 10, weight="bold"))
    # Up/down market triangles printed beside the title.
    o += [_poly([(248, 24), (255, 12), (262, 24)],
                fill="#e9eef2", sw=1.0, close=True),
          _poly([(418, 12), (425, 24), (432, 12)],
                fill="#e9eef2", sw=1.0, close=True)]

    def X(year):
        return 58 + (year - 1900) / 102.0 * 592

    AXIS_Y = 470
    o.append(_line(48, AXIS_Y, 660, AXIS_Y, sw=1.2))
    for year in (1900, 1925, 1950, 1960, 1980, 1990, 1995, 2000):
        px = X(year)
        o.append(_line(px, AXIS_Y, px, AXIS_Y + 5, sw=0.9))
        o.append(_t(px, 486, str(year), 8, color="#555555"))
    # The crowded last tick is staggered onto a second row.
    o.append(_line(X(2002), AXIS_Y, X(2002), AXIS_Y + 5, sw=0.9))
    o.append(_t(X(2002), 502, "2002", 8, color="#555555"))

    # Vertical marker at 1980 with its printed label.
    o.append(_line(X(1980), 70, X(1980), AXIS_Y, sw=1.1,
                   dash="6 4", color="#666666"))
    o.append(_t(516, 88, "DDC Revolution", 8, anchor="end"))

    # Rising and falling technology curves with distinct linestyles.
    curves = [
        ([(1900, 300), (1925, 330), (1950, 370), (1960, 395),
          (1980, 430), (1990, 445), (2002, 450)], 1.6, ""),
        ([(1900, 450), (1925, 420), (1950, 350), (1960, 320),
          (1980, 360), (1990, 400), (2002, 440)], 1.4, "6 4"),
        ([(1900, 450), (1925, 448), (1950, 440), (1960, 420),
          (1980, 330), (1990, 300), (2002, 285)], 1.6, "8 3 2 3"),
        ([(1900, 445), (1925, 380), (1950, 310), (1960, 290),
          (1980, 350), (1990, 390), (2002, 425)], 1.3, "2 3"),
        ([(1900, 430), (1925, 400), (1950, 375), (1960, 345),
          (1980, 310), (1990, 330), (2002, 360)], 1.0, ""),
        ([(1900, 452), (1950, 452), (1980, 440), (1995, 380),
          (2000, 330), (2002, 315)], 1.3, "10 4"),
        ([(1900, 452), (1960, 452), (1990, 430), (1995, 390),
          (2000, 360), (2002, 345)], 1.3, "4 2"),
        ([(1900, 452), (1980, 450), (1990, 435), (1995, 415),
          (2000, 395), (2002, 385)], 1.3, "1 3"),
        ([(1900, 452), (1990, 450), (1995, 430), (2000, 400),
          (2002, 380)], 1.3, "3 2"),
        ([(1900, 452), (1995, 450), (2000, 425), (2002, 410)],
         1.3, "12 4"),
        ([(1900, 452), (2000, 448), (2002, 430)], 1.3, "5 5"),
    ]
    for points, sw, dash in curves:
        o.append(_poly([(X(y), v) for y, v in points], sw=sw, dash=dash))

    # Printed trend labels, each with a thin leader into its own curve.
    labels = [
        ("Pneumatic Controls", 80, 120, "start", 120, 124, X(1925), 330),
        ("Electronic Electric", 560, 120, "start", 600, 124, X(1980), 310),
        ("Multiplexed Electronics Head End Computers",
         350, 152, "end", 258, 156, X(1950), 310),
        ("Wireless", 440, 152, "start", 470, 156, X(1995), 430),
        ("Proprietary Protocols", 330, 184, "end", 283, 188, X(1960), 320),
        ("BACnet", 560, 184, "start", 590, 188, X(2000), 330),
        ("DDC", 490, 216, "start", 498, 220, X(1980), 330),
        ("Other Standards", 560, 216, "start", 600, 220, X(2002), 385),
        ("Web Services & IT Protocols",
         430, 248, "end", 370, 252, X(2002), 410),
        ("AutomatedBuildings.com", 560, 248, "start", 610, 252, X(2002), 430),
        ("Lon", 610, 280, "start", 617, 284, X(1995), 390),
    ]
    for text, x, y, anchor, lx, ly, tx, ty in labels:
        o.append(_dashline(lx, ly, tx, ty))
        o.append(_t(x, y, text, 8, anchor=anchor))

    return _finish(560, o,
        "Hình 17-1 · Automated Buildings Evolution",
        "Figure 17-1 · Automated Buildings Evolution")


# ------------------------------------------------------------------ 17-2
@_reg
def fig_f1702():
    """Figure 17-2 · Unique Number Provided for Each Hardware and
    Software Point."""
    o = [_defs()]
    o.append(_t(20, 26,
        "BCBC VARIABLE AIR VOLUME TYPE L (VAV:L) - GRAPHIC",
        9, anchor="start"))

    # Menu strip printed along the top of the screen capture.
    for x, w, label in ((50, 62, "MAIN MENU"), (140, 58, "PREVIOUS"),
                        (228, 54, "CHILLER"), (312, 50, "BOILER"),
                        (392, 40, "HELP")):
        o.append(_rect(x, 38, w, 17, fill="#e9eef2", sw=0.9))
        o.append(_t(x + w / 2.0, 50, label, 7))
    o.append(_line(20, 62, 660, 62, sw=0.9, color="#888888"))

    # Left: simplified VAV ductwork, fan, coil, damper and zone box.
    o += [_rect(40, 100, 260, 40, fill="#f1f4f6", sw=1.3),
          _circle(90, 120, 16, fill="#ffffff", sw=1.1),
          _circle(90, 120, 4, fill="#d9dee2", sw=0.8),
          _line(90, 106, 90, 134, sw=0.9),
          _line(76, 120, 104, 120, sw=0.9)]
    for x in (150, 160, 170, 180, 190):
        o.append(_poly([(x, 102), (x + 6, 120), (x, 138)], sw=1.0))
    o += [_rect(208, 96, 58, 48, fill="#ffffff", sw=1.2),
          _line(214, 120, 260, 108, sw=1.4),
          _poly([(266, 140), (286, 140), (296, 160), (256, 160)],
                fill="#e9eef2", sw=1.0, close=True),
          _arrow(120, 120, 142, 120, sw=1.0),
          _arrow(196, 120, 206, 120, sw=1.0),
          _rect(120, 200, 180, 130, fill="#fbfaf7", sw=1.2),
          _line(120, 250, 300, 250, sw=0.7, dash="4 3", color="#999999"),
          _rect(140, 214, 40, 26, fill="#e9eef2", sw=0.9),
          _circle(280, 226, 9, fill="#ffffff", sw=0.9),
          _line(40, 140, 40, 300, sw=1.2),
          _line(40, 300, 120, 300, sw=1.2),
          _circle(70, 300, 11, fill="#ffffff", sw=1.0),
          _line(70, 289, 70, 311, sw=0.9),
          _arrow(296, 160, 296, 196, sw=1.0)]

    # Right: the printed generic start-up logic block.
    o.append(_rect(348, 74, 306, 490, fill="#fbfaf7", sw=1.1))
    o.append(_t(360, 92, "GENERIC START UP LOGIC", 8, anchor="start",
                weight="bold"))
    lines = [
        "1.3 Supply Fan (SF_PG)",
        "IF RF ON-FOR 30 SEC THEN",
        "START SF",
        "ELSE STOP SF",
        "4.3 Cooling (CLG_PG)",
        "IF RT_AVG > RT_SP + 1.3 OR",
        "CLG_MODE = ON, CCV = CCV_CO",
        "SAT_SP = 18 - ((RT_AVG - RT_SP) * 4)",
        "IF RAT < OAT OR HTG_MODE ON THEN",
        "MAD = MAX(MAD_MIN, MAD_CO)",
    ]
    for i, line in enumerate(lines):
        o.append(_t(360, 122 + i * 20, line, 8, anchor="start"))

    return _finish(600, o,
        "Hình 17-2 · Unique Number Provided for Each Hardware and Software Point",
        "Figure 17-2 · Unique Number Provided for Each Hardware and Software Point")


# ------------------------------------------------------------------ 17-3
@_reg
def fig_f1703():
    """Figure 17-3 · Display Showing How BACnet Protocol Is Applied."""
    o = [_defs()]

    # Panel 1: database configuration dashboard.
    o.append(_rect(40, 40, 600, 130, fill="#fbfaf7", sw=1.3))
    o.append(_circle(60, 60, 10, fill="#e9eef2", sw=1.0))
    o.append(_t(60, 63, "1", 8))
    o.append(_t(78, 63, "Program the Database", 8, anchor="start"))
    o.append(_t(200, 63, "SNS Dashboard Header- Inputs", 8, anchor="start"))
    o.append(_rect(58, 80, 564, 22, fill="#26313c", sw=0.8))
    for x, w in ((70, 96), (180, 120), (320, 100), (450, 150)):
        o.append(_rect(x, 112, w, 16, fill="#e9eef2", sw=0.7))
    for y in (138, 156):
        for x in (70, 180, 320, 450):
            o.append(_line(x, y, x + 120, y, sw=0.8, color="#9aa3aa"))

    # Panel 2: Control BASIC editor.
    o.append(_rect(40, 190, 600, 130, fill="#fbfaf7", sw=1.3))
    o.append(_circle(60, 210, 10, fill="#e9eef2", sw=1.0))
    o.append(_t(60, 213, "2", 8))
    o.append(_t(78, 213, "Write Control-BASIC™ Code", 8, anchor="start"))
    o.append(_t(215, 213, "SPG/IC10 Main Mechanical- Control BASIC",
                8, anchor="start"))
    o.append(_rect(58, 228, 564, 78, fill="#ffffff", sw=0.9))
    for i, y in enumerate((240, 252, 264, 276, 288)):
        o.append(_line(66, y, 126 + (i % 3) * 46, y, sw=1.2,
                       color="#1f5f8b" if i % 2 == 0 else "#888888"))
    o.append(_line(58, 246, 622, 246, sw=0.6, dash="4 3", color="#dddddd"))

    # Panel 3: generated air-handling graphic.
    o.append(_rect(40, 340, 600, 130, fill="#fbfaf7", sw=1.3))
    o.append(_circle(60, 360, 10, fill="#e9eef2", sw=1.0))
    o.append(_t(60, 363, "3", 8))
    o.append(_t(78, 363, "Generate the Graphics", 8, anchor="start"))
    o.append(_t(215, 363, "Reliable Controls Demo Air Handling System",
                8, anchor="start"))
    o += [_rect(60, 382, 560, 72, fill="#ffffff", sw=0.9),
          _rect(80, 396, 110, 44, fill="#e9eef2", sw=1.0),
          _circle(110, 418, 14, fill="#ffffff", sw=1.0),
          _line(110, 404, 110, 432, sw=0.9),
          _line(96, 418, 124, 418, sw=0.9),
          _rect(210, 392, 160, 52, fill="#f1f4f6", sw=1.0),
          _line(220, 418, 360, 418, sw=1.1, dash="4 3"),
          _rect(390, 396, 70, 44, fill="#e9eef2", sw=1.0),
          _poly([(480, 440), (500, 396), (520, 440)],
                fill="#e9eef2", sw=1.0, close=True),
          _arrow(190, 418, 208, 418, sw=1.0),
          _arrow(370, 418, 388, 418, sw=1.0),
          _arrow(462, 418, 478, 418, sw=1.0)]

    return _finish(490, o,
        "Hình 17-3 · Display Showing How BACnet Protocol Is Applied",
        "Figure 17-3 · Display Showing How BACnet Protocol Is Applied")
