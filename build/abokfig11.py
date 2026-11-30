# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 11, Motion Control
(PDF pp. 158-167; printed pp. 153-162).

All five printed figures are redrawn as simplified labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig().
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _curve,
                  _defs, _ellipse, _fig, _line, _path, _poly, _rect, _txt, svg)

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
def _t(x, y, s, size=7, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _strip(x, y0, n, w=24, sh=14, gap=6):
    """A vertical slotted strip (alternating opaque / clear slots)."""
    o = []
    for i in range(n):
        o.append(_rect(x, y0 + i * (sh + gap), w, sh,
                       fill=INK if i % 2 == 0 else "#ffffff", sw=0.8))
    return "".join(o)


def _sector(cx, cy, r_in, r_out, a0, a1, fill):
    """One filled annular sector of a rotary code disc."""
    p0 = (cx + r_out * math.cos(a0), cy + r_out * math.sin(a0))
    p1 = (cx + r_out * math.cos(a1), cy + r_out * math.sin(a1))
    p2 = (cx + r_in * math.cos(a1), cy + r_in * math.sin(a1))
    p3 = (cx + r_in * math.cos(a0), cy + r_in * math.sin(a0))
    d = ("M%.2f,%.2f A%.2f,%.2f 0 0 1 %.2f,%.2f L%.2f,%.2f "
         "A%.2f,%.2f 0 0 0 %.2f,%.2f Z"
         % (p0[0], p0[1], r_out, r_out, p1[0], p1[1],
            p2[0], p2[1], r_in, r_in, p3[0], p3[1]))
    return _path(d, fill=fill, sw=0.6, color="#ffffff")


# ------------------------------------------------------------------ 11-1
@_reg
def fig_f1101():
    """Figure 11-1 · Resolver."""
    o = [_defs()]
    # Cutaway housing.
    o += [_rect(120, 110, 450, 136, fill="#fbfaf7", sw=1.2),
          _ellipse(120, 178, 30, 68, fill="#f2f4f7", sw=1.2),
          _ellipse(570, 178, 30, 68, fill="#f2f4f7", sw=1.1)]
    # Shaft at the left.
    o += [_rect(40, 170, 92, 16, fill="#d9dde0", sw=1.1),
          _ellipse(40, 178, 8, 8, fill="#c8d0cd", sw=0.9)]
    # Two stationary stators with windings.
    for sx in (185, 455):
        o += [_ellipse(sx, 178, 26, 56, fill="#eef3fb", sw=1.1),
              _ellipse(sx, 178, 15, 42, fill="#ffffff", sw=0.9)]
        for k in range(8):
            a = 2 * math.pi * k / 8.0
            o.append(_circle(sx + 20 * math.cos(a), 178 + 44 * math.sin(a),
                             2.6, fill=INK if k % 2 == 0 else "#ffffff",
                             sw=0.6))
    # Rotating rotor winding between the stators.
    o += [_ellipse(320, 178, 108, 50, fill="#f7f4ec", sw=1.1),
          _ellipse(320, 178, 78, 40, fill="none", sw=0.8, color=GREY)]
    for k in range(9):
        x = 250 + k * 18
        o.append(_line(x, 152, x + 30, 204, sw=0.9, color="#8d9499"))
    # Brushless transformer at the right end.
    o += [_ellipse(532, 178, 28, 48, fill="#eef3fb", sw=1.1),
          _ellipse(532, 178, 14, 30, fill="#ffffff", sw=0.9)]
    for k in range(8):
        a = 2 * math.pi * k / 8.0
        o.append(_line(532 + 15 * math.cos(a), 178 + 32 * math.sin(a),
                       532 + 26 * math.cos(a), 178 + 50 * math.sin(a),
                       sw=0.9, color=BLUE))
    # Magnetic-coupling field arcs.
    for pts in ([(214, 150), (240, 134), (262, 146)],
                [(214, 206), (240, 222), (262, 210)],
                [(424, 150), (400, 134), (378, 146)],
                [(424, 206), (400, 222), (378, 210)]):
        o.append(_poly(pts, sw=1.0, color=BLUE))
    # Leaders and printed callouts.
    o += [_line(180, 96, 180, 120, sw=0.7, color=GREY),
          _line(320, 96, 320, 128, sw=0.7, color=GREY),
          _poly([(532, 130), (560, 92)], sw=0.7, color=GREY),
          _t(85, 150, "Shaft", 8.0),
          _t(180, 82, "Stator", 8.0),
          _t(320, 82, "Rotor", 8.0),
          _t(596, 68, "Brushless Transformer", 8.0, anchor="end")]
    return _finish(300, o,
        "Hình 11-1 · Bộ giải mã (Resolver)",
        "Figure 11-1 · Resolver")


# ------------------------------------------------------------------ 11-2
@_reg
def fig_f1102():
    """Figure 11-2 · Incremental Encoder."""
    o = [_defs()]
    # Light source and the through-beam.
    o += [_circle(160, 205, 14, fill="#c8d0cd", sw=1.1),
          _arrow(176, 205, 402, 205, sw=7.0, color="#c8d0cd"),
          _t(96, 172, "Light Source", 8.0)]
    # Movable disk / scale and fixed mask.
    o += [_strip(228, 96, 8), _strip(306, 112, 6)]
    # Photo-detector.
    o += [_rect(410, 188, 78, 34, fill="#b8bec3", sw=1.1),
          _t(449, 250, "Photo-detector", 8.0)]
    # Motion arrows, leaders and printed callouts.
    o += [_arrow(228, 292, 228, 262, sw=1.2, color=BLUE),
          _arrow(228, 262, 228, 292, sw=1.2, color=BLUE),
          _poly([(250, 288), (218, 268)], sw=0.8, color=GREY),
          _poly([(470, 300), (330, 220)], sw=0.8, color=GREY),
          _t(175, 318, "Movable Disk or Scale", 8.0),
          _t(492, 312, "Fixed Mask", 8.0)]
    return _finish(350, o,
        "Hình 11-2 · Bộ mã hóa tăng dần (Incremental Encoder)",
        "Figure 11-2 · Incremental Encoder")


# ------------------------------------------------------------------ 11-3
@_reg
def fig_f1103():
    """Figure 11-3 · A Three-bit Absolute Encoder Rotary Disc."""
    o = [_defs(), _rect(180, 30, 320, 320, fill="#1a3fc8", sw=1.2)]
    cx, cy = 340, 190
    # Three concentric bit tracks, eight sectors each.
    for r_in, r_out, pattern in ((100, 128, "10101010"),
                                 (66, 96, "11001100"),
                                 (34, 62, "11110000")):
        for k in range(8):
            a0 = 2 * math.pi * k / 8.0 - math.pi / 2
            a1 = 2 * math.pi * (k + 1) / 8.0 - math.pi / 2
            o.append(_sector(cx, cy, r_in, r_out, a0, a1,
                             INK if pattern[k] == "1" else "#ffffff"))
    # Hub and central hole.
    o += [_circle(cx, cy, 30, fill=INK, sw=0.8, color="#ffffff"),
          _circle(cx, cy, 16, fill="#1a3fc8", sw=1.0, color="#ffffff")]
    # Leaders and labels for the three tracks and the hole.
    o += [_poly([(405, 97), (532, 84)], sw=0.7, color="#dbe4ff"),
          _poly([(410, 149), (556, 124)], sw=0.7, color="#dbe4ff"),
          _poly([(388, 190), (532, 164)], sw=0.7, color="#dbe4ff"),
          _poly([(356, 190), (535, 204)], sw=0.7, color="#dbe4ff"),
          _t(588, 88, "Track 1 (MSB)", 7.5, anchor="end"),
          _t(588, 128, "Track 2", 7.5, anchor="end"),
          _t(588, 168, "Track 3 (LSB)", 7.5, anchor="end"),
          _t(588, 208, "Central hole", 7.5, anchor="end")]
    return _finish(380, o,
        "Hình 11-3 · Đĩa quay bộ mã hóa tuyệt đối ba bit",
        "Figure 11-3 · A Three-bit Absolute Encoder Rotary Disc")


# ------------------------------------------------------------------ 11-4
@_reg
def fig_f1104():
    """Figure 11-4 · Permanent Magnet DC Motor."""
    o = [_defs()]
    # N and S magnet blocks with the wound armature between them.
    o += [_rect(60, 80, 110, 56, fill="#eef3fb", sw=1.2),
          _rect(510, 80, 110, 56, fill="#eef3fb", sw=1.2),
          _t(115, 116, "N", 14.0, weight="bold"),
          _t(565, 116, "S", 14.0, weight="bold"),
          _poly([(165, 86), (505, 86), (485, 130), (185, 130)],
                fill="#f7f4ec", sw=1.1, close=True)]
    for k in range(11):
        x = 180 + k * 30
        o.append(_line(x, 88, x + 22, 128, sw=0.9, color="#8d9499"))
    # Shaft, segmented commutator and brushes.
    o += [_line(505, 108, 560, 108, sw=2.0),
          _circle(548, 150, 26, fill="#ffffff", sw=1.2)]
    for k in range(8):
        a = 2 * math.pi * k / 8.0
        o.append(_line(548 + 6 * math.cos(a), 150 + 6 * math.sin(a),
                       548 + 24 * math.cos(a), 150 + 24 * math.sin(a),
                       sw=0.9))
    o += [_circle(548, 150, 6, fill="#d9dde0", sw=0.9),
          _rect(512, 142, 16, 16, fill="#b8bec3", sw=0.9),
          _rect(568, 142, 16, 16, fill="#b8bec3", sw=0.9),
          _arrow(614, 178, 614, 126, sw=1.3, color=BLUE),
          _t(636, 150, "I", 11.0, weight="bold"),
          _line(520, 202, 520, 160, sw=0.7, color=GREY),
          _line(548, 200, 548, 176, sw=0.7, color=GREY),
          _t(446, 208, "Brush", 8.0),
          _t(548, 208, "Commutator", 8.0)]
    # Torque-vs-angle humps.
    o += [_arrow(105, 350, 556, 350, sw=1.1),
          _arrow(105, 350, 105, 246, sw=1.1),
          _curve(lambda t: math.sin(2.5 * math.pi * t) ** 2,
                 105, 266, 430, 84, n=241, yr=(0.0, 1.0), sw=1.8),
          _t(96, 268, "+Tmax", 9.0, anchor="end"),
          _t(566, 358, "θ", 12.0)]
    return _finish(400, o,
        "Hình 11-4 · Động cơ DC nam châm vĩnh cửu",
        "Figure 11-4 · Permanent Magnet DC Motor")


# ------------------------------------------------------------------ 11-5
@_reg
def fig_f1105():
    """Figure 11-5 · Basic Servo Block Diagram."""
    o = [_defs(),
         _t(72, 132, "Command", 8.0),
         _arrow(122, 132, 192, 132, sw=1.4),
         _circle(224, 132, 32, fill="#ffffff", sw=1.4),
         _line(200, 108, 248, 156, sw=1.0, color=GREY),
         _line(248, 108, 200, 156, sw=1.0, color=GREY),
         _t(210, 120, "+", 13.0, weight="bold"),
         _t(210, 154, "−", 13.0, weight="bold"),
         _arrow(256, 132, 300, 132, sw=1.4),
         _t(322, 132, "Error", 8.0),
         _arrow(344, 132, 390, 132, sw=1.4),
         _poly([(390, 88), (390, 176), (492, 132)],
               fill="#eef3fb", sw=1.4, close=True),
         _t(416, 136, "Amplifier", 7.0),
         _arrow(492, 132, 596, 132, sw=1.4),
         _line(596, 132, 596, 224, sw=1.2),
         _line(596, 224, 224, 224, sw=1.2),
         _arrow(224, 224, 224, 166, sw=1.2),
         _t(410, 216, "Feedback", 8.0)]
    return _finish(270, o,
        "Hình 11-5 · Sơ đồ khối servo cơ bản",
        "Figure 11-5 · Basic Servo Block Diagram")
