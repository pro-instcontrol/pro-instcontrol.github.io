# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 8, Discrete Input/Output Devices and
General Manufacturing Measurements (PDF pp. 112, 114, 116, 117).

All four printed figures are redrawn as simplified labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _ellipse, _fig, _line, _path, _poly, _rect, _txt, svg)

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
def _terminal(x, y, label, size=7.4):
    """An open terminal circle with its label to the left."""
    return (_circle(x, y, 3.6, fill="#ffffff", sw=1.1)
            + _txt(x - 7, y + 2.6, label, size, anchor="end", weight="bold"))


def _node(x, y, r=3.2):
    return _circle(x, y, r, fill=INK, sw=0)


def _resistor(x, y0, y1, n=5, amp=5.0):
    """Vertical zigzag resistor between y0 and y1."""
    pts = [(x, y0)]
    step = (y1 - y0) / float(n)
    for i in range(n):
        pts.append((x + (amp if i % 2 == 0 else -amp), y0 + step * (i + 0.5)))
    pts.append((x, y1))
    return _poly(pts, sw=1.1)


def _coil(x, y0, y1, loops=4):
    """Solenoid coil: a straight former with left-bulging windings."""
    o = [_line(x, y0, x, y1, sw=1.1)]
    dy = (y1 - y0) / float(loops)
    for i in range(loops):
        ya = y0 + i * dy
        yb = ya + dy
        o.append(_path("M%s,%s C%s,%s %s,%s %s,%s"
                       % (x, ya, x - 24, ya + dy * 0.18,
                          x - 24, yb - dy * 0.18, x, yb), sw=1.1))
    return "".join(o)


def _pnp(x, y):
    """PNP transistor: horizontal base bar at y, terminals above it."""
    o = [_line(x - 14, y, x + 14, y, sw=3.0),
         _line(x, y, x - 18, y - 18, sw=1.2),
         _line(x, y, x + 18, y - 18, sw=1.2),
         _arrow(x - 14, y - 14, x - 4, y - 4, sw=1.0, head="a7")]
    return "".join(o)


def _npn(x, y):
    """NPN transistor: vertical base at x, collector up-right, emitter down-right."""
    o = [_line(x, y - 10, x, y + 10, sw=3.0),
         _line(x, y - 6, x + 20, y - 18, sw=1.2),
         _line(x, y + 6, x + 20, y + 18, sw=1.2),
         _arrow(x + 4, y + 9, x + 16, y + 16, sw=1.0, head="a7")]
    return "".join(o)


def _solenoid_block(x, y, w=30, h=30):
    """A yellow/black miniature solenoid valve block."""
    o = [_rect(x, y, w, h, fill="#e8c130", sw=0.9, stroke="#3a3a3a"),
         _rect(x + 2, y + h - 8, w - 4, 5, fill="#2f2f2f", sw=0.4),
         _line(x + w / 2, y + 2, x + w / 2, y + h - 9, sw=0.6,
               color="#8a7420")]
    for i in range(3):
        o.append(_rect(x + 3 + i * 9, y + 4, 6, 5,
                       fill="#f6e08a", sw=0.4))
    return "".join(o)


def _board(x, y, w, h):
    """A green electronic circuit board with connector pins and traces."""
    o = [_rect(x, y, w, h, fill="#2f7d55", sw=1.0, stroke="#1d5137")]
    for i in range(4):
        yy = y + 9 + i * 12
        o.append(_line(x + 8, yy, x + w - 10, yy, sw=0.5, color="#9fd3a8"))
    for i in range(6):
        o.append(_rect(x + 10 + i * 15, y + h - 10, 7, 6,
                       fill="#d9c46a", sw=0.4))
    for i in range(3):
        o.append(_rect(x + 14 + i * 26, y + 4, 16, 12,
                       fill="#1f3b2c", sw=0.4))
    return "".join(o)


def _manifold(x, y, w, h):
    """An aluminium air manifold with port circles."""
    o = [_rect(x, y, w, h, fill="#b8bec3", sw=1.0, stroke="#6d747a")]
    for i in range(4):
        o.append(_circle(x + 14 + i * (w - 28) / 3.0, y + h / 2.0,
                         4, fill="#eef1f3", sw=0.7))
    return "".join(o)


def _tube(points, color):
    return _poly(points, fill="none", sw=2.2, color=color)


@_reg
def fig_f801():
    """Figure 8-1 · Valve Manifolds Integrated with Electronic Circuit Boards."""
    o = [_defs()]
    o.append(_txt(340, 20, "Two air-manifold / electronic-board stacks",
                  8.0, weight="bold"))

    # Left stack: board at the front, manifold and solenoid blocks behind it.
    o.append(_board(58, 150, 190, 74))
    o.append(_manifold(70, 86, 166, 40))
    for i in range(4):
        o.append(_solenoid_block(78 + i * 40, 126, 30, 25))
    # Coloured tubing leaving the manifold ports.
    o.append(_tube([(84, 86), (64, 66), (36, 66), (22, 84)], RED))
    o.append(_tube([(124, 86), (104, 62), (78, 62), (56, 78)], "#2e7d4f"))
    o.append(_tube([(164, 86), (150, 58), (124, 58), (104, 76)], "#1f5f8b"))
    o.append(_tube([(204, 86), (196, 60), (170, 60), (150, 78)], "#e08a2e"))
    o.append(_tube([(236, 86), (250, 68), (268, 68), (278, 84)], "#3a3a3a"))
    o.append(_line(244, 224, 300, 232, sw=1.6, color=RED))
    o.append(_txt(240, 246, "red wire", 6.6, color=RED, anchor="start"))

    # Right stack: a second, smaller assembly set slightly behind.
    o.append(_board(370, 162, 170, 66))
    o.append(_manifold(382, 104, 146, 36))
    for i in range(3):
        o.append(_solenoid_block(392 + i * 44, 142, 30, 22))
    o.append(_tube([(396, 104), (376, 84), (350, 84), (338, 100)], "#e08a2e"))
    o.append(_tube([(436, 104), (420, 80), (398, 80), (382, 96)], "#1f5f8b"))
    o.append(_tube([(476, 104), (466, 82), (444, 82), (428, 98)], "#2e7d4f"))
    o.append(_line(534, 228, 588, 236, sw=1.6, color=RED))
    o.append(_txt(590, 240, "red wire", 6.6, color=RED, anchor="start"))

    # Callouts for the printed photograph's visible features.
    o.append(_line(150, 106, 150, 58, sw=0.7, color=GREY))
    o.append(_txt(150, 52, "solenoid valve blocks", 7.0))
    o.append(_line(108, 150, 108, 250, sw=0.7, color=GREY))
    o.append(_txt(108, 262, "electronic circuit board", 7.0))
    o.append(_line(222, 104, 300, 74, sw=0.7, color=GREY))
    o.append(_txt(304, 70, "air manifold", 7.0, anchor="start"))
    o.append(_line(455, 142, 455, 258, sw=0.7, color=GREY))
    o.append(_txt(455, 268, "coloured tubing", 7.0))
    return _finish(300, o,
        "Hình 8-1 · Cụm manifold khí tích hợp bo mạch điện tử "
        "(nguồn: Clippard Instrument Laboratory, Inc.)",
        "Figure 8-1 · Valve manifolds integrated with electronic circuit boards "
        "(courtesy: Clippard Instrument Laboratory, Inc.)")


@_reg
def fig_f802():
    """Figure 8-2 · Open-Collector Outputs."""
    o = [_defs()]

    # ---- Upper circuit: PNP sourcing configuration ----
    o.append(_txt(600, 26, "SOURCING CONFIGURATION", 8.4, weight="bold"))
    o.append(_terminal(70, 52, "+24 V.D.C."))
    o.append(_line(74, 52, 264, 52, sw=1.2))
    o.append(_node(150, 52))
    o.append(_txt(150, 42, "EMITTER", 7.2, weight="bold"))
    o.append(_line(150, 56, 150, 64, sw=1.2))
    o.append(_resistor(150, 64, 100))
    o.append(_line(150, 100, 150, 118, sw=1.2))
    o.append(_node(150, 118))
    o.append(_txt(64, 121, "CONTROL", 7.2, anchor="end", weight="bold"))
    o.append(_line(150, 118, 250, 118, sw=1.2))
    o.append(_line(250, 118, 250, 70, sw=1.2))
    o.append(_line(250, 70, 268, 70, sw=1.2))
    o.append(_pnp(282, 70))
    o.append(_line(300, 52, 490, 52, sw=1.2))
    o.append(_line(490, 52, 490, 72, sw=1.2))
    o.append(_txt(370, 42, "COLLECTOR", 7.2, weight="bold"))
    o.append(_txt(312, 64, "BASE", 7.2, anchor="start"))
    o.append(_txt(312, 86, "PNP TRANSISTOR", 7.2, anchor="start"))
    o.append(_coil(490, 72, 120))
    o.append(_txt(505, 96, "LOAD (E.G., SOLENOID VALVE)", 7.2, anchor="start"))
    o.append(_line(490, 120, 490, 150, sw=1.2))
    o.append(_line(490, 150, 74, 150, sw=1.2))
    o.append(_terminal(70, 150, "COMMON"))

    # ---- Lower circuit: NPN sinking configuration ----
    o.append(_terminal(70, 185, "+24 V.D.C."))
    o.append(_line(74, 185, 490, 185, sw=1.2))
    o.append(_line(490, 185, 490, 205, sw=1.2))
    o.append(_coil(490, 205, 250))
    o.append(_txt(505, 228, "LOAD (E.G., SOLENOID VALVE)", 7.2, anchor="start"))
    o.append(_line(490, 250, 302, 250, sw=1.2))
    o.append(_txt(390, 242, "COLLECTOR", 7.2, weight="bold"))
    o.append(_npn(282, 268))
    o.append(_txt(312, 272, "BASE", 7.2, anchor="start"))
    o.append(_txt(312, 294, "NPN TRANSISTOR", 7.2, anchor="start"))
    o.append(_line(302, 286, 264, 286, sw=1.2))
    o.append(_line(264, 286, 150, 286, sw=1.2))
    o.append(_node(150, 286))
    o.append(_txt(150, 306, "EMITTER", 7.2, weight="bold"))
    o.append(_terminal(70, 286, "COMMON"))
    o.append(_resistor(150, 256, 280))
    o.append(_line(150, 250, 150, 256, sw=1.2))
    o.append(_line(150, 280, 150, 286, sw=1.2))
    o.append(_node(150, 250))
    o.append(_txt(64, 253, "CONTROL", 7.2, anchor="end", weight="bold"))
    o.append(_line(150, 250, 250, 250, sw=1.2))
    o.append(_line(250, 250, 250, 268, sw=1.2))
    o.append(_line(250, 268, 282, 268, sw=1.2))
    o.append(_txt(600, 334, "SINKING CONFIGURATION", 8.4, weight="bold"))
    return _finish(360, o,
        "Hình 8-2 · Ngõ ra open-collector: cấu hình nguồn và cấu hình hút",
        "Figure 8-2 · Open-collector outputs: sourcing and sinking configurations")


@_reg
def fig_f803():
    """Figure 8-3 · Triacs, Snubbers, and the Effects of Leakage."""
    o = [_defs()]

    # HOT -> triac -> load -> NEUTRAL main current path.
    o.append(_terminal(60, 196, "HOT", size=8.0))
    o.append(_line(64, 196, 205, 196, sw=1.3))
    o.append(_node(120, 196))
    o.append(_line(261, 196, 470, 196, sw=1.3))
    o.append(_line(470, 196, 470, 220, sw=1.3))
    o.append(_coil(470, 220, 270))
    o.append(_txt(490, 245, "LOAD (E.G., SOLENOID VALVE)", 7.5, anchor="start"))
    o.append(_line(470, 270, 470, 330, sw=1.3))
    o.append(_line(470, 330, 64, 330, sw=1.3))
    o.append(_terminal(60, 330, "NEUTRAL", size=8.0))

    # Triac symbol: two opposing triangles with a gate lead.
    o.append(_poly([(205, 180), (205, 212), (233, 196)],
                   fill=INK, sw=0.8, close=True))
    o.append(_poly([(261, 180), (261, 212), (233, 196)],
                   fill=INK, sw=0.8, close=True))
    o.append(_line(203, 178, 203, 214, sw=1.6))
    o.append(_line(263, 178, 263, 214, sw=1.6))
    o.append(_txt(233, 236, "TRIAC", 7.5, weight="bold"))
    o.append(_txt(110, 254, "CONTROL", 7.5, anchor="end", weight="bold"))
    o.append(_line(120, 254, 180, 254, sw=1.2))
    o.append(_line(180, 254, 180, 208, sw=1.2))
    o.append(_line(180, 208, 203, 208, sw=1.2))

    # R-C snubber network in parallel with the triac.
    o.append(_line(120, 196, 120, 130, sw=1.1))
    o.append(_line(120, 130, 160, 130, sw=1.1))
    o.append(_poly([(160, 130), (166, 124), (172, 136), (178, 124),
                    (184, 136), (190, 124), (196, 136), (202, 124),
                    (208, 130)], sw=1.1))
    o.append(_line(208, 130, 242, 130, sw=1.1))
    o.append(_line(242, 118, 242, 142, sw=1.4))
    o.append(_line(252, 118, 252, 142, sw=1.4))
    o.append(_line(252, 130, 290, 130, sw=1.1))
    o.append(_line(290, 130, 290, 196, sw=1.1))
    o.append(_node(290, 196))
    o.append(_txt(205, 160, "R-C SNUBBER NETWORK", 7.5, weight="bold"))

    # Dashed leakage path: HOT around the snubber and load back to NEUTRAL.
    o.append(_path("M120,196 L90,166 L90,90 L490,90 L490,350 L120,350 L120,330",
                   fill="none", sw=1.6, color=GREY, dash="7 6"))
    o.append(_arrow(250, 90, 300, 90, sw=1.6, color=GREY, dash="7 6"))
    o.append(_txt(360, 82, "LEAKAGE PATH", 8.5, weight="bold", color=GREY))
    return _finish(380, o,
        "Hình 8-3 · Triac, mạch hấp thụ R-C và ảnh hưởng của dòng rò",
        "Figure 8-3 · Triacs, snubbers, and the effects of leakage")


@_reg
def fig_f804():
    """Figure 8-4 · Limit Switches."""
    o = [_defs()]
    o.append(_txt(340, 20, "Three limit-switch actuator styles", 8.0,
                  weight="bold"))
    o.append(_line(30, 268, 650, 268, sw=0.8, color=GREY))

    # 1. Roller lever with orange display.
    o.append(_rect(126, 152, 50, 98, fill="#9fae9d", sw=1.1,
                   stroke="#5c665a"))
    o.append(_rect(133, 184, 36, 32, fill="#e8862a", sw=0.8,
                   stroke="#7c4a13"))
    o.append(_rect(137, 189, 28, 13, fill="#f7c98a", sw=0.5))
    o.append(_line(140, 208, 162, 208, sw=0.6, color="#7c4a13"))
    o.append(_rect(138, 224, 26, 5, fill="#e6e9e3", sw=0.5))
    o.append(_line(151, 152, 151, 104, sw=2.2, color="#7d8a7b"))
    o.append(_circle(151, 94, 12, fill="#c8d0cd", sw=1.0,
                     color="#6e7674"))
    o.append(_circle(151, 94, 4, fill="#8e9893", sw=0.6))
    o.append(_txt(150, 286, "Roller lever with orange display", 7.0))

    # 2. Top plunger with yellow actuator and side connector.
    o.append(_rect(316, 152, 50, 98, fill="#aeb6a4", sw=1.1,
                   stroke="#666e60"))
    o.append(_rect(316, 234, 50, 16, fill="#3c4340", sw=0.8))
    o.append(_ellipse(341, 104, 14, 11, fill="#e6c84a", sw=1.0,
                      color="#8a7420"))
    o.append(_ellipse(341, 98, 8, 5, fill="#f2e09a", sw=0.6))
    o.append(_line(341, 115, 341, 152, sw=2.4, color="#8d9683"))
    o.append(_rect(366, 176, 14, 20, fill="#e6c84a", sw=0.9,
                   stroke="#8a7420"))
    o.append(_ellipse(380, 186, 4, 10, fill="#f2e09a", sw=0.8))
    o.append(_circle(328, 168, 3, fill="#5c665a", sw=0.4))
    o.append(_txt(340, 286, "Top plunger with yellow actuator", 7.0))

    # 3. Long rod actuator on a small base.
    o.append(_rect(510, 224, 60, 26, fill="#b6be9f", sw=1.1,
                   stroke="#6f7761"))
    o.append(_rect(524, 236, 32, 6, fill="#969e83", sw=0.5))
    o.append(_circle(522, 224, 3, fill="#6b7360", sw=0.4))
    o.append(_circle(558, 224, 3, fill="#6b7360", sw=0.4))
    o.append(_line(540, 224, 540, 92, sw=2.4, color="#8c9276"))
    o.append(_line(537, 224, 537, 108, sw=0.6, color="#c6cbb0"))
    o.append(_rect(536, 218, 8, 8, fill="#8c9276", sw=0.4))
    o.append(_txt(540, 286, "Long rod actuator on small base", 7.0))
    return _finish(320, o,
        "Hình 8-4 · Công tắc hành trình (nguồn: Omron Electronics LLC)",
        "Figure 8-4 · Limit switches (courtesy: Omron Electronics LLC)")
