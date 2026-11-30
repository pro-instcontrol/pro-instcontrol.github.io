# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 10, Motor and Drive Control
(PDF pp. 138-157; printed pp. 133-152).

All eighteen printed figures are redrawn as simplified labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig().
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _curve,
                  _defs, _ellipse, _fig, _line, _path, _poly, _rect, _txt,
                  svg)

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


def _stack(x, y, lines, size=7, pitch=None, anchor="middle",
           color=INK, weight=""):
    """A stack of text lines with a pitch above 1.5x the font size."""
    if pitch is None:
        pitch = size * 1.65
    return "".join(
        _t(x, y + i * pitch, ln, size, anchor, color, weight)
        for i, ln in enumerate(lines))


def _block(x, y, w, h, lines, fill="#eef3fb", size=6.4, pitch=None,
           weight=""):
    """A labelled rectangular block; text is centred inside the rectangle."""
    if pitch is None:
        pitch = size * 1.7
    o = [_rect(x, y, w, h, fill=fill, sw=1.0)]
    if len(lines) == 1:
        o.append(_t(x + w / 2.0, y + h / 2.0 + size * 0.35, lines[0],
                    size, weight=weight))
    else:
        top = y + h / 2.0 - (len(lines) - 1) * pitch / 2.0 + size * 0.35
        for i, ln in enumerate(lines):
            o.append(_t(x + w / 2.0, top + i * pitch, ln, size, weight=weight))
    return "".join(o)


def _dot(x, y, r=3.4, fill="#ffffff"):
    return _circle(x, y, r, fill=fill, sw=1.0)


# ------------------------------------------------------------------ 10-1
@_reg
def fig_f1001():
    """Figure 10-1 · Armature and Field Connections."""
    o = [_defs()]
    cx, cy = 340, 170
    o += [_circle(cx, cy, 106, fill="#fbfaf7"),
          _circle(cx, cy, 99, fill="none"),
          _circle(cx, cy, 80, fill="none"),
          _circle(cx, cy, 48, fill="#eef3fb"),
          _circle(cx, cy, 40, fill="none"),
          _circle(cx, cy, 10, fill="#ffffff")]

    # Armature conductors and the commutator/brushes.
    for i in range(16):
        a = 2 * math.pi * i / 16.0
        x, y = cx + 62 * math.cos(a), cy + 62 * math.sin(a)
        o.append(_dot(x, y, 3.2, fill=(INK if i % 2 else "#ffffff")))
        if i % 2 == 0:
            o.append(_line(x - 2, y - 2, x + 2, y + 2, sw=0.8))
            o.append(_line(x - 2, y + 2, x + 2, y - 2, sw=0.8))
    o += [_rect(cx - 56, cy - 9, 12, 18, fill="#b8bec3", sw=0.9),
          _rect(cx + 44, cy - 9, 12, 18, fill="#b8bec3", sw=0.9)]

    # Four field poles in the outer annulus.
    for a_deg in (45, 135, 225, 315):
        a = math.radians(a_deg)
        x, y = cx + 90 * math.cos(a), cy + 90 * math.sin(a)
        o.append(_rect(x - 12, y - 9, 24, 18, fill="#dfe6ee", sw=0.9))
        o.append(_dot(x, y, 3.0, fill=INK if a_deg in (45, 225) else "#ffffff"))

    # Current-flow arrows around the field and armature rings.
    for pts in ([(280, 88), (320, 72), (365, 72)],
                [(420, 90), (450, 125), (460, 165)],
                [(420, 250), (385, 273), (345, 276)],
                [(260, 250), (232, 215), (228, 175)]):
        o.append(_poly(pts, sw=1.3, color=BLUE))
        o.append(_arrow(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1],
                        sw=1.3, color=BLUE))

    # Printed labels.
    o += [_t(258, 46, "I_A", 7.4), _t(308, 46, "I_F", 7.4),
          _arrow(258, 54, 262, 86, sw=1.1, color=BLUE),
          _arrow(308, 54, 300, 90, sw=1.1, color=BLUE),
          _t(cx, 108, "N", 9.0, weight="bold"),
          _t(cx, 236, "S", 9.0, weight="bold"),
          _t(300, 302, "I_F", 7.4),
          _t(410, 302, "I_A", 7.4),
          _arrow(302, 294, 296, 266, sw=1.1, color=BLUE),
          _arrow(408, 294, 414, 266, sw=1.1, color=BLUE)]
    return _finish(340, o,
        "Hình 10-1 · Kết nối phần ứng và cuộn từ trường (Courtesy of ABB Inc.)",
        "Figure 10-1 · Armature and Field Connections (Courtesy of ABB Inc.)")


# ------------------------------------------------------------------ 10-2
@_reg
def fig_f1002():
    """Figure 10-2 · DPFG Motor (simplified equipment)."""
    o = [_defs()]
    o += [_t(340, 26, "DPFG motor and drive assembly", 8.0, weight="bold")]
    # Motor body, shaft and mounting feet.
    o += [_rect(80, 92, 220, 100, fill="#aeb6a4", sw=1.2),
          _ellipse(80, 142, 18, 50, fill="#c8d0cd", sw=1.1),
          _poly([(300, 112), (356, 112), (356, 172), (300, 172)],
                fill="#b8bec3", sw=1.0, close=True),
          _rect(356, 134, 60, 16, fill="#d9dde0", sw=1.0),
          _rect(110, 192, 44, 14, fill="#8d9683", sw=1.0),
          _rect(228, 192, 44, 14, fill="#8d9683", sw=1.0)]
    for i in range(9):
        o.append(_line(110 + i * 22, 96, 110 + i * 22, 188,
                       sw=0.8, color="#767f72"))
    # Drive enclosure with ABB nameplate and cooling louvres.
    o += [_rect(410, 82, 200, 140, fill="#c8cdd1", sw=1.2),
          _rect(424, 102, 74, 56, fill="#f2f4f5", sw=0.9),
          _rect(432, 110, 58, 22, fill="#ffffff", sw=0.7),
          _t(461, 126, "ABB", 8.0, weight="bold"),
          _stack(461, 145, ["ATTENTION", "DRIVE"], size=5.6, pitch=9)]
    for i in range(6):
        o.append(_line(520, 110 + i * 16, 592, 110 + i * 16,
                       sw=1.2, color="#8d9499"))
    # Power cable between the motor and the drive.
    o.append(_path("M356,150 C385,150 390,210 418,208", sw=2.2, color="#3a3a3a"))
    o += [_t(190, 246, "DPFG Motor", 8.0, weight="bold"),
          _t(510, 246, "Drive Enclosure", 8.0, weight="bold")]
    return _finish(280, o,
        "Hình 10-2 · Động cơ DPFG (Courtesy of ABB Inc.)",
        "Figure 10-2 · DPFG Motor (Courtesy of ABB Inc.)")


# ------------------------------------------------------------------ 10-3
@_reg
def fig_f1003():
    """Figure 10-3 · Shunt Wound DC Motor and Curve."""
    o = [_defs()]
    # Speed/torque curve at left.
    o += [_arrow(75, 250, 300, 250, sw=1.1),
          _arrow(75, 250, 75, 82, sw=1.1),
          _stack(52, 94, ["% Rated", "Torque"], size=7.0, pitch=11.5),
          _t(67, 213, "100", 6.8, anchor="end"),
          _t(288, 268, "100", 6.8),
          _t(188, 288, "% Rated Speed", 7.2),
          _line(75, 204, 236, 204, sw=0.9, color=GREY, dash="5 4"),
          _line(75, 122, 178, 122, sw=0.9, color=GREY, dash="5 4")]
    o.append(_path("M75,122 C130,120 186,146 236,204 C254,226 262,240 264,250",
                   sw=2.0))
    o.append(_arrow(200, 106, 182, 133, sw=0.9, color=GREY))
    o += [_stack(206, 56, ["Maximum", "Permissible", "Torque", "(250-300%)"],
                 size=7.0, pitch=12)]
    # Four-terminal shunt circuit at right.
    o += [_dot(370, 102), _dot(370, 128), _dot(370, 222), _dot(370, 248),
          _line(370, 102, 600, 102, sw=1.3),
          _line(374, 128, 470, 128, sw=1.3),
          _line(470, 128, 470, 145, sw=1.3),
          _line(374, 222, 470, 222, sw=1.3),
          _line(470, 205, 470, 222, sw=1.3),
          _line(370, 248, 600, 248, sw=1.3),
          _line(600, 102, 600, 248, sw=1.3),
          _circle(470, 175, 30, fill="#ffffff", sw=1.2),
          _t(470, 178, "Arm", 8.0)]
    o.append(_poly([(586, 132), (596, 140), (586, 148), (596, 156),
                    (586, 164), (596, 172), (586, 180), (596, 188),
                    (586, 196), (596, 204), (586, 212)], sw=1.5))
    o.append(_t(634, 166, "Shunt Field Winding", 7.0))
    return _finish(330, o,
        "Hình 10-3 · Động cơ DC mắc shunt và đường cong",
        "Figure 10-3 · Shunt Wound DC Motor and Curve")


# ------------------------------------------------------------------ 10-4
@_reg
def fig_f1004():
    """Figure 10-4 · Induction Motor Construction (exploded)."""
    o = [_defs()]
    # Left end bell.
    o += [_ellipse(98, 165, 28, 58, fill="#f2f4f7", sw=1.2),
          _ellipse(98, 165, 18, 46, fill="#ffffff", sw=1.0)]
    # Wiring cover and motor frame.
    o += [_poly([(160, 128), (222, 120), (246, 146), (246, 200), (160, 202)],
                fill="#dfe6ee", sw=1.1, close=True),
          _line(160, 202, 246, 214, sw=1.0),
          _line(246, 200, 292, 214, sw=1.0)]
    # Stator electromagnets.
    o += [_ring(334, 160, 26, 54) if False else
          _circle(334, 160, 54, fill="#eef3fb", sw=1.2) +
          _circle(334, 160, 27, fill="#ffffff", sw=1.1)]
    for i in range(12):
        a = 2 * math.pi * i / 12.0
        x, y = 334 + 40 * math.cos(a), 160 + 40 * math.sin(a)
        o.append(_circle(x, y, 5, fill="#c8d0cd", sw=0.7))
    # Rotor with fan blades and bearings.
    o += [_rect(430, 134, 104, 52, fill="#d9dde0", sw=1.1)]
    for i in range(7):
        o.append(_line(444 + i * 14, 138, 444 + i * 14, 182,
                       sw=0.9, color="#8d9499"))
    o += [_rect(534, 152, 14, 16, fill="#b8bec3", sw=0.9),
          _rect(564, 152, 14, 16, fill="#b8bec3", sw=0.9),
          _ellipse(606, 160, 26, 54, fill="#f2f4f7", sw=1.2),
          _ellipse(606, 160, 8, 16, fill="#ffffff", sw=0.9)]
    # Shaft and key.
    o += [_rect(398, 238, 186, 10, fill="#d9dde0", sw=1.0),
          _rect(470, 232, 34, 6, fill="#aeb6a4", sw=0.8)]
    # Printed callouts, kept in two well-separated label rows.
    o += [_t(98, 72, "End Bell", 7.0),
          _t(206, 82, "Wiring Cover", 7.0),
          _t(466, 76, "Fan Blades", 7.0),
          _t(556, 110, "Bearings On Each End", 7.0),
          _t(320, 274, "Motor Frame", 7.0),
          _t(320, 298, "Stator Electromagnets", 7.0),
          _t(484, 274, "Rotor Electromagnets", 7.0),
          _t(608, 226, "End Bell", 7.0),
          _t(490, 262, "Shaft and Key", 7.0)]
    return _finish(330, o,
        "Hình 10-4 · Cấu tạo động cơ cảm ứng",
        "Figure 10-4 · Induction Motor Construction")


# ------------------------------------------------------------------ 10-5
@_reg
def fig_f1005():
    """Figure 10-5 · Basic Two Pole Stator."""
    o = [_defs(), _t(340, 22, "A1/A2/B1/B2/C1/C2", 7.0, weight="bold")]
    positions = [(110, 66), (250, 66), (390, 66), (530, 66),
                 (180, 158), (340, 158), (500, 158)]
    for index, (cx, cy) in enumerate(positions):
        o += [_circle(cx, cy, 27, fill="#eef3fb", sw=1.1),
              _circle(cx, cy, 18, fill="#ffffff", sw=0.9),
              _t(cx, cy - 2, "N" if index % 2 == 0 else "S", 7.0,
                 weight="bold"),
              _t(cx, cy + 13, "S" if index % 2 == 0 else "N", 7.0,
                 weight="bold")]
        for k in range(6):
            a = 2 * math.pi * k / 6.0
            o.append(_line(cx + 19 * math.cos(a), cy + 19 * math.sin(a),
                           cx + 26 * math.cos(a), cy + 26 * math.sin(a),
                           sw=1.0))
        o.append(_t(cx, cy + 43, "A1/A2 B1/B2 C1/C2", 5.4))
    # Three phase sine curves below the seven stator sections.
    x0, W, y0, H = 80, 540, 280, 90

    def wave(shift):
        return lambda t: math.sin(2 * math.pi * t + shift)

    o.append(_curve(wave(0.0), x0, y0, W, H, n=181, yr=(-1.2, 1.2),
                    sw=1.5, color=INK))
    o.append(_curve(wave(-2 * math.pi / 3.0), x0, y0, W, H, n=181,
                    yr=(-1.2, 1.2), sw=1.3, color=BLUE))
    o.append(_curve(wave(-4 * math.pi / 3.0), x0, y0, W, H, n=181,
                    yr=(-1.2, 1.2), sw=1.1, color=GREY, dash="4 3"))
    o += [_line(x0, y0 + H / 2.0, x0 + W, y0 + H / 2.0, sw=0.9)]
    for k, lab in enumerate(("0", "60", "120", "180", "240", "300", "360")):
        x = x0 + k * W / 6.0
        o += [_line(x, y0 + H / 2.0, x, y0 + H / 2.0 + 4, sw=0.8),
              _t(x, y0 + H / 2.0 + 15, lab, 6.2)]
    o += [_stack(64, 291, ["A", "B", "C"], size=6.6, pitch=11),
          _t(350, 412, "Degrees of Stator Magnetic Field Rotation", 7.6)]
    return _finish(430, o,
        "Hình 10-5 · Stator hai cực cơ bản",
        "Figure 10-5 · Basic Two Pole Stator")


# ------------------------------------------------------------------ 10-6
@_reg
def fig_f1006():
    """Figure 10-6 · Totally Enclosed Fan Cooled (TEFC) AC Motor."""
    o = [_defs()]
    o += [_t(340, 26, "TEFC AC motor", 8.0, weight="bold")]
    # Finned frame, terminal box, shaft, fan cover and feet.
    o += [_rect(90, 92, 340, 116, fill="#aeb6a4", sw=1.2),
          _ellipse(90, 150, 18, 58, fill="#c8d0cd", sw=1.1)]
    for i in range(16):
        o.append(_line(112 + i * 20, 96, 112 + i * 20, 204,
                       sw=0.9, color="#767f72"))
    o += [_rect(196, 58, 84, 34, fill="#b8bec3", sw=1.1),
          _rect(206, 64, 64, 8, fill="#d9dde0", sw=0.6),
          _rect(430, 126, 62, 48, fill="#d9dde0", sw=1.1),
          _circle(492, 150, 30, fill="#eef3fb", sw=1.2),
          _circle(492, 150, 8, fill="#b8bec3", sw=0.8),
          _rect(120, 208, 50, 16, fill="#8d9683", sw=0.9),
          _rect(350, 208, 50, 16, fill="#8d9683", sw=0.9)]
    for i in range(6):
        a = math.radians(30 + i * 60)
        o.append(_line(492 + 10 * math.cos(a), 150 + 10 * math.sin(a),
                       492 + 27 * math.cos(a), 150 + 27 * math.sin(a),
                       sw=1.0))
    o += [_t(238, 48, "Terminal Box", 7.0),
          _t(492, 112, "Fan Cover", 7.0),
          _t(300, 258, "Finned TEFC Motor Frame", 7.4, weight="bold")]
    return _finish(290, o,
        "Hình 10-6 · Động cơ AC làm mát bằng quạt hoàn toàn kín (TEFC) "
        "(Courtesy of ABB Motors)",
        "Figure 10-6 · Totally Enclosed Fan Cooled (TEFC) AC Motor "
        "(Courtesy of ABB Motors)")


# ------------------------------------------------------------------ 10-7
@_reg
def fig_f1007():
    """Figure 10-7 · Comparison of NEMA Designs."""
    o = [_defs()]
    x0, y0, W, H = 80, 260, 380, 180
    o += [_arrow(x0, y0, x0 + W + 16, y0, sw=1.1),
          _arrow(x0, y0, x0, y0 - H - 12, sw=1.1),
          _t(270, 294, "% Speed", 7.6),
          _t(42, 48, "% Torque", 7.6),
          _t(550, 62, "NEMA A-E", 7.0, weight="bold")]
    for val, lab in ((100.0 / 300.0, "100"), (200.0 / 300.0, "200"),
                     (1.0, "300")):
        y = y0 - val * H
        o += [_line(x0 - 4, y, x0 + W, y, sw=0.6, color="#d8d8d8"),
              _t(x0 - 8, y + 2.4, lab, 6.6, anchor="end")]

    def design(kind):
        def f(t):
            if kind == "A":
                return 2.9 - 0.9 * t ** 6 - 3.0 * (t ** 24)
            if kind == "B":
                return 2.2 - 0.6 * t + 0.6 * (t ** 8) - 1.9 * (t ** 22)
            if kind == "C":
                return 2.35 - 0.25 * t - 1.3 * (t ** 20)
            if kind == "D":
                return 1.6 - 0.55 * t + 1.2 * (t ** 10) - 2.2 * (t ** 26)
            return 1.15 - 0.2 * t + 0.7 * (t ** 12) - 1.6 * (t ** 30)
        return lambda t: max(0.0, f(t)) / 3.0

    styles = {"A": dict(sw=1.6, dash="5 4"),
              "B": dict(sw=1.8),
              "C": dict(sw=1.3, dash="2 3"),
              "D": dict(sw=1.6, dash="10 4"),
              "E": dict(sw=1.4, dash="8 3 2 3")}
    for key in "ABCDE":
        o.append(_curve(design(key), x0, y0, W, H, n=181,
                        yr=(0.0, 1.0), **styles[key]))
    # Legend.
    for i, key in enumerate("ABCDE"):
        y = 92 + i * 26
        o += [_t(512, y, key, 7.2, weight="bold"),
              _line(528, y, 574, y, sw=styles[key]["sw"],
                    dash=styles[key].get("dash", ""))]
    return _finish(320, o,
        "Hình 10-7 · So sánh các thiết kế NEMA, nối trực tiếp "
        "(Đặc tính Tốc độ/Mô-men xoắn)",
        "Figure 10-7 · Comparison of NEMA Designs, Across the Line "
        "(Speed/Torque Characteristics)")


# ------------------------------------------------------------------ 10-8
@_reg
def fig_f1008():
    """Figure 10-8 · AC Induction Motor Construction (cutaway)."""
    o = [_defs()]
    # Motor shell, cut-away stator/rotor, shaft, fan and conduit box.
    o += [_rect(160, 108, 300, 116, fill="#c8cdd1", sw=1.2),
          _poly([(176, 120), (444, 120), (444, 212), (176, 212)],
                fill="#9fae9d", sw=1.0, close=True),
          _circle(300, 166, 62, fill="#dfe6ee", sw=1.1),
          _circle(300, 166, 38, fill="#b8bec3", sw=1.1),
          _circle(300, 166, 12, fill="#ffffff", sw=0.9),
          _rect(104, 154, 60, 24, fill="#d9dde0", sw=1.1),
          _rect(460, 128, 48, 76, fill="#eef3fb", sw=1.1),
          _rect(258, 82, 80, 26, fill="#b8bec3", sw=1.0)]
    for i in range(8):
        a = 2 * math.pi * i / 8.0
        o.append(_line(300 + 42 * math.cos(a), 166 + 42 * math.sin(a),
                       300 + 58 * math.cos(a), 166 + 58 * math.sin(a),
                       sw=1.2))
    # Leader lines and printed callouts.
    for pts in ([(136, 166), (120, 96)], [(196, 218), (140, 268)],
                [(470, 140), (520, 86)], [(340, 128), (520, 116)],
                [(336, 180), (520, 148)], [(220, 200), (520, 180)],
                [(298, 212), (520, 212)]):
        o.append(_poly(pts, sw=0.7, color=GREY))
    o += [_t(112, 66, "Shaft (with Keyway and Key)", 7.0, anchor="start"),
          _t(112, 284, "Bearings", 7.0, anchor="start"),
          _t(524, 86, "Internal Fan", 7.0, anchor="start"),
          _t(524, 118, "Stator", 7.0, anchor="start"),
          _t(524, 150, "Rotor", 7.0, anchor="start"),
          _t(524, 182, "Frame", 7.0, anchor="start"),
          _t(524, 214, "Conduit Box", 7.0, anchor="start")]
    return _finish(310, o,
        "Hình 10-8 · Cấu tạo động cơ cảm ứng AC (Courtesy of ABB Motors)",
        "Figure 10-8 · AC Induction Motor Construction (Courtesy of ABB Motors)")


# ------------------------------------------------------------------ 10-9
@_reg
def fig_f1009():
    """Figure 10-9 · Vector Motor Relationships."""
    o = [_defs()]
    # Flux-plane axes and trajectory.
    o += [_arrow(70, 282, 340, 282, sw=1.1),
          _arrow(70, 282, 70, 70, sw=1.1),
          _t(350, 286, "x", 7.4),
          _t(64, 66, "y", 7.4),
          _path("M92,86 C170,86 244,116 286,182 C302,206 310,236 314,262",
                sw=1.3, color=GREY, dash="6 4"),
          _path("M99,92 C174,94 238,126 276,188", sw=1.0, color=GREY,
                dash="3 3")]
    # Stator and rotor flux vectors.
    o += [_arrow(72, 280, 244, 160, sw=2.0),
          _arrow(72, 280, 302, 226, sw=1.6, color=BLUE),
          _t(198, 148, "ψs", 10.0, weight="bold"),
          _t(306, 240, "ψr", 10.0, weight="bold"),
          _path("M118,272 A48,48 0 0 1 148,254", sw=1.0, color=GREY),
          _t(126, 270, "γ", 8.0)]
    # Voltage-vector rosette, U1 to U6.
    vx, vy = 380, 120
    for i in range(6):
        a = math.radians(-60 * i)
        x, y = vx + 42 * math.cos(a), vy + 42 * math.sin(a)
        o.append(_arrow(vx, vy, x, y, sw=1.2, color=BLUE))
        lx, ly = vx + 62 * math.cos(a), vy + 62 * math.sin(a)
        o.append(_t(lx, ly + 2.4, "U%d" % (i + 1), 7.2, weight="bold"))
    # Equation and printed definitions.
    o += [_stack(532, 88, ["T = c (ψs x ψr)", "Where:", "T = Torque Produced",
                           "c = Constant", "ψs = Stator Flux",
                           "ψr = Rotor Flux"],
                 size=7.0, pitch=14, anchor="start")]
    return _finish(360, o,
        "Hình 10-9 · Quan hệ động cơ vectơ – Từ thông stator và rotor "
        "(Courtesy of ABB Inc.)",
        "Figure 10-9 · Vector Motor Relationships – Stator and Rotor Flux "
        "(Courtesy of ABB Inc.)")


# ------------------------------------------------------------------ 10-10
@_reg
def fig_f1010():
    """Figure 10-10 · SCR Full Wave Bridge Rectification."""
    o = [_defs()]
    # Three-phase sine input.
    for shift in (0, 2 * math.pi / 3, 4 * math.pi / 3):
        o.append(_curve(lambda t, s=shift: math.sin(2 * math.pi * t + s),
                        60, 160, 90, 44, n=121, yr=(-1.3, 1.3),
                        sw=1.1, color=BLUE))
    o += [_line(56, 182, 154, 182, sw=0.9),
          _t(105, 228, "3-Phase AC", 7.4)]
    # Six-SCR bridge.
    for row in (0, 1):
        y = 104 if row == 0 else 200
        for col in range(3):
            x = 216 + col * 62
            o += [_line(x, y - 14, x, y + 14, sw=1.0),
                  _poly([(x - 10, y + 6), (x + 10, y + 6), (x, y - 8)],
                        fill="none", sw=1.2, close=True),
                  _line(x - 12, y - 10, x + 12, y - 10, sw=1.1)]
    o += [_line(216, 90, 430, 90, sw=1.3),
          _line(216, 214, 430, 214, sw=1.3),
          _arrow(300, 90, 360, 90, sw=1.2, color=BLUE),
          _arrow(392, 214, 330, 214, sw=1.2, color=BLUE)]
    # Variable DC output waveform and motor.
    o += [_t(446, 90, "Variable DC Output", 7.0),
          _line(414, 160, 502, 160, sw=0.9)]
    for k in range(6):
        x = 420 + k * 14
        o.append(_path("M%d,160 C%d,130 %d,130 %d,160" % (x, x + 4, x + 9, x + 13),
                       sw=1.1, color=BLUE))
    o += [_circle(560, 160, 26, fill="#ffffff", sw=1.2),
          _t(560, 164, "ARM", 8.2, weight="bold"),
          _circle(560, 110, 9, fill="#eef3fb", sw=1.0),
          _t(560, 114, "M", 6.6),
          _circle(560, 210, 9, fill="#eef3fb", sw=1.0),
          _t(560, 214, "M", 6.6),
          _line(560, 119, 560, 134, sw=1.1),
          _line(560, 186, 560, 201, sw=1.1)]
    # Shunt field winding and exciter.
    o.append(_poly([(614, 116), (626, 126), (614, 136), (626, 146),
                    (614, 156), (626, 166), (614, 176), (626, 186),
                    (614, 196)], sw=1.5))
    o += [_t(626, 88, "Shunt Field", 7.0),
          _rect(256, 258, 120, 44, fill="#eef3fb", sw=1.1),
          _t(316, 284, "Field Exciter", 6.8),
          _line(376, 280, 614, 280, sw=1.1),
          _line(614, 280, 614, 196, sw=1.1),
          _line(256, 280, 216, 280, sw=1.1),
          _line(216, 280, 216, 214, sw=1.1)]
    return _finish(340, o,
        "Hình 10-10 · Chỉnh lưu cầu toàn sóng SCR",
        "Figure 10-10 · SCR Full Wave Bridge Rectification")


# ------------------------------------------------------------------ 10-11
@_reg
def fig_f1011():
    """Figure 10-11 · Digital Speed & Current Controllers and Field Exciter."""
    o = [_defs()]
    o += [_t(340, 20, "Digital Speed & Current Controllers and Field Exciter",
             7.6, weight="bold"),
          _t(340, 38, "(Armature Supply)", 7.6, weight="bold"),
          _t(600, 52, "3 - Phase Input", 6.8)]
    # Armature-supply chain.
    o += [_block(40, 66, 78, 34, ["Speed Reference"]),
          _arrow(118, 98, 130, 98, sw=1.1, color=BLUE),
          _circle(142, 98, 10, fill="#ffffff", sw=1.1),
          _t(142, 102, "×", 7.0),
          _t(142, 130, "Summing Circuit", 6.4),
          _arrow(152, 98, 184, 98, sw=1.1, color=BLUE),
          _block(186, 80, 90, 34, ["Speed Controller"]),
          _arrow(276, 97, 292, 97, sw=1.1, color=BLUE),
          _circle(300, 97, 6, fill="#ffffff", sw=1.0),
          _arrow(306, 97, 318, 97, sw=1.1, color=BLUE),
          _block(320, 80, 100, 34, ["Current Controller"]),
          _arrow(420, 97, 436, 97, sw=1.1, color=BLUE),
          _block(438, 80, 70, 34, ["Firing Unit"]),
          _arrow(508, 97, 524, 97, sw=1.1, color=BLUE),
          _rect(526, 70, 70, 54, fill="#eef3fb", sw=1.0),
          _t(561, 116, "Bridge", 6.4),
          _line(596, 70, 596, 48, sw=1.0),
          _arrow(596, 76, 596, 60, sw=1.0, color=BLUE),
          _line(596, 124, 596, 132, sw=1.1),
          _circle(596, 148, 16, fill="#ffffff", sw=1.2),
          _t(596, 152, "M", 8.0, weight="bold")]
    # Feedback chains.
    o += [_block(392, 150, 116, 34, ["Current Measuring/Scaling"]),
          _block(524, 150, 92, 34, ["EMF Measuring"]),
          _block(238, 190, 116, 34, ["Speed Measuring/Scaling"]),
          _rect(370, 202, 64, 26, fill="#f7f4ec", sw=1.0),
          _t(402, 218, "Feedback Select", 5.8),
          _circle(526, 214, 12, fill="#ffffff", sw=1.0),
          _t(526, 218, "T", 7.0),
          _arrow(596, 164, 570, 166, sw=1.0, color=BLUE),
          _arrow(526, 202, 526, 184, sw=1.0, color=BLUE),
          _arrow(402, 202, 402, 224, sw=1.0, color=BLUE),
          _arrow(382, 217, 354, 207, sw=1.0, color=BLUE),
          _arrow(238, 207, 142, 108, sw=1.0, color=BLUE),
          _arrow(154, 100, 238, 190, sw=1.0, color=BLUE, dash="4 3")]
    # Field exciter chain.
    o += [_t(340, 282, "(Field Exciter)", 7.6, weight="bold"),
          _block(40, 306, 100, 38, ["Flux/Field Reference"]),
          _block(176, 306, 110, 38, ["Field Current Regulator"]),
          _block(322, 306, 70, 38, ["Firing Unit"]),
          _block(428, 306, 90, 38, ["Bridge Rectifier"]),
          _arrow(140, 325, 172, 325, sw=1.1, color=BLUE),
          _arrow(286, 325, 318, 325, sw=1.1, color=BLUE),
          _arrow(392, 325, 424, 325, sw=1.1, color=BLUE),
          _arrow(518, 325, 548, 325, sw=1.1, color=BLUE),
          _path("M548,325 C562,325 562,298 576,298 C590,298 590,325 604,325",
                sw=1.3)]
    return _finish(370, o,
        "Hình 10-11 · Bộ điều khiển tốc độ &amp; dòng điện số và bộ kích từ",
        "Figure 10-11 · Digital Speed &amp; Current Controllers and Field Exciter")


# ------------------------------------------------------------------ 10-12
@_reg
def fig_f1012():
    """Figure 10-12 · Single, Two and Four-Quadrant Operation."""
    o = [_defs()]
    o += [_rect(200, 80, 280, 160, fill="#f2f4f7", sw=1.1),
          _rect(340, 80, 140, 80, fill="#dfe6ee", sw=1.1),
          _line(200, 160, 480, 160, sw=1.3),
          _line(340, 80, 340, 240, sw=1.3),
          _arrow(340, 78, 340, 56, sw=1.2),
          _arrow(340, 242, 340, 264, sw=1.2),
          _arrow(198, 160, 176, 160, sw=1.2),
          _arrow(482, 160, 504, 160, sw=1.2),
          _t(340, 48, "+ Torque", 7.0),
          _t(340, 280, "- Torque", 7.0),
          _t(160, 163, "- Speed", 7.0, anchor="end"),
          _t(520, 163, "+ Speed", 7.0, anchor="start")]
    o += [_stack(356, 100, ["1st Quadrant", "Motoring Forward",
                            "(Forward Torque", "Applied)"],
                 size=6.6, pitch=12, anchor="start"),
          _stack(324, 100, ["2nd Quadrant", "Reverse Direction",
                            "(Reverse Torque", "Applied - Braking)"],
                 size=6.6, pitch=12, anchor="end"),
          _stack(324, 180, ["3rd Quadrant", "Motoring Reverse",
                            "(Negative Torque", "Applied)"],
                 size=6.6, pitch=12, anchor="end"),
          _stack(356, 180, ["4th Quadrant", "Forward Direction",
                            "(Forward Torque", "Applied - Braking)"],
                 size=6.6, pitch=12, anchor="start"),
          _stack(340, 292, [
              "1st Quadrant Motoring Forward (Forward Torque Applied)",
              "2nd Quadrant Reverse Direction (Reverse Torque Applied - Braking)",
              "3rd Quadrant Motoring Reverse (Negative Torque Applied)",
              "4th Quadrant Forward Direction (Forward Torque Applied - Braking)"],
              size=5.4, pitch=10)]
    return _finish(350, o,
        "Hình 10-12 · Vận hành một, hai và bốn góc phần tư",
        "Figure 10-12 · Single, Two and Four-Quadrant Operation")


# ------------------------------------------------------------------ 10-13
@_reg
def fig_f1013():
    """Figure 10-13 · Braking Methods for DC Drives."""
    o = [_defs()]
    x0, y0, W, H = 80, 260, 400, 160
    o += [_arrow(x0, y0, x0 + W + 16, y0, sw=1.1),
          _arrow(x0, y0, x0, y0 - H - 12, sw=1.1),
          _t(45, 100, "Speed %", 7.0, anchor="end"),
          _t(280, 292, "Time (Seconds)", 7.2)]
    for val, lab in ((0.25, "25%"), (0.5, "50%"), (1.0, "100%")):
        y = y0 - val * H
        o += [_line(x0 - 4, y, x0, y, sw=0.9),
              _t(x0 - 8, y + 2.4, lab, 6.6, anchor="end")]
    decays = [(1.6, BLUE), (2.6, INK), (4.0, GREY),
              (7.0, BLUE), (11.0, GREY)]

    def make(k):
        return lambda t: max(0.0, math.exp(-k * t) * (1 - t)) / 1.05

    for k, col in decays:
        o.append(_curve(make(k), x0, y0, W, H, n=181,
                        yr=(0.0, 1.05), sw=1.7, color=col))
    for pts in ([(220, 146), (290, 124)], [(220, 205), (290, 192)],
                [(300, 240), (390, 224)], [(360, 255), (430, 244)],
                [(300, 180), (380, 165)]):
        o.append(_poly(pts, sw=0.7, color=GREY))
    o += [_t(400, 120, "Dynamic Braking", 7.0),
          _t(300, 166, "Mechanical", 7.0),
          _t(370, 196, "Regeneration", 7.0),
          _t(430, 226, "Ramp to Stop", 7.0),
          _t(500, 248, "Coast to Stop", 7.0)]
    return _finish(320, o,
        "Hình 10-13 · Phương pháp phanh cho bộ truyền DC",
        "Figure 10-13 · Braking Methods for DC Drives")


# ------------------------------------------------------------------ 10-14
@_reg
def fig_f1014():
    """Figure 10-14 · PWM Drive (VFD) Block Diagram."""
    o = [_defs()]
    o += [_t(150, 38, "Input Converter (Diode Bridge)", 7.0, weight="bold"),
          _t(330, 38, "DC Bus (Filter)", 7.0, weight="bold"),
          _t(510, 38, "Output Inverter (IGBT's)", 7.0, weight="bold")]
    # Input converter: six diodes on a three-phase bridge.
    for k in range(3):
        o.append(_line(28, 120 + k * 30, 70, 120 + k * 30, sw=1.0))
    for row in (0, 1):
        y = 96 if row == 0 else 204
        for col in range(3):
            x = 86 + col * 56
            o += [_poly([(x - 9, y - 8), (x + 9, y - 8), (x, y + 8)],
                        fill="none", sw=1.2, close=True),
                  _line(x - 12, y + 11, x + 12, y + 11, sw=1.1)]
    o += [_line(86, 96, 254, 96, sw=1.3),
          _line(86, 204, 254, 204, sw=1.3)]
    # DC bus filter with L and C.
    o += [_line(254, 96, 272, 96, sw=1.3),
          _path("M272,96 C276,84 284,84 288,96 C292,108 300,108 304,96",
                sw=1.3),
          _line(304, 96, 408, 96, sw=1.3),
          _line(254, 204, 408, 204, sw=1.3),
          _t(288, 78, "L", 7.0),
          _line(360, 120, 360, 150, sw=1.1),
          _line(348, 150, 372, 150, sw=1.4),
          _line(352, 156, 368, 156, sw=1.0),
          _line(360, 156, 360, 204, sw=1.1),
          _t(380, 156, "C", 7.0)]
    # Six IGBT pairs and the motor.
    for col in range(3):
        x = 440 + col * 56
        o += [_line(x, 96, x, 116, sw=1.1),
              _rect(x - 11, 116, 22, 26, fill="#eef3fb", sw=0.9),
              _t(x, 134, "IGBT", 5.4),
              _line(x, 142, x, 164, sw=1.1),
              _circle(x, 172, 5, fill="#ffffff", sw=0.9),
              _line(x, 177, x, 204, sw=1.1)]
        o.append(_line(x, 164, 622, 164, sw=1.0))
    o += [_circle(636, 164, 18, fill="#ffffff", sw=1.2),
          _t(636, 168, "M", 8.0, weight="bold")]
    # Three waveforms below the circuit.
    o += [_curve(lambda t: math.sin(2 * math.pi * t), 40, 300, 140, 36,
                 n=121, yr=(-1.3, 1.3), sw=1.3, color=BLUE),
          _line(40, 318, 180, 318, sw=0.7),
          _curve(lambda t: 0.75 + 0.2 * math.sin(8 * math.pi * t),
                 260, 300, 140, 36, n=181, yr=(-0.2, 1.2),
                 sw=1.3, color=BLUE),
          _line(260, 318, 400, 318, sw=0.7)]
    for k in range(10):
        h = 12 if k % 2 == 0 else -12
        x = 452 + k * 16
        o += [_line(x, 318, x, 318 - h, sw=1.1, color=BLUE)]
    o += [_line(448, 318, 620, 318, sw=0.7),
          _t(110, 356, "AC Input", 6.8),
          _t(330, 356, "Filtered DC", 6.8),
          _t(534, 356, "PWM Output", 6.8)]
    return _finish(380, o,
        "Hình 10-14 · Sơ đồ khối bộ truyền PWM (VFD) (Courtesy of ABB Inc.)",
        "Figure 10-14 · PWM Drive (VFD) Block Diagram (Courtesy of ABB Inc.)")


# ------------------------------------------------------------------ 10-15
@_reg
def fig_f1015():
    """Figure 10-15 · Frequency and Voltage Creation from PWM."""
    o = [_defs()]
    x0, W, y0 = 60, 560, 180
    o += [_line(x0, y0, x0 + W, y0, sw=1.1),
          _curve(lambda t: math.sin(2 * math.pi * t), x0, y0, W, 56,
                 n=181, yr=(-1.2, 1.2), sw=1.8)]
    # Constant-height voltage pulses, one polarity per half cycle.
    for k in range(28):
        t = (k + 0.5) / 28.0
        x = x0 + t * W
        v = math.sin(2 * math.pi * t)
        if abs(v) < 0.18:
            continue
        top = y0 - 52 if v > 0 else y0 + 52
        o.append(_rect(x - 2.2, min(y0, top), 4.4, abs(top - y0),
                       fill="#dfe6ee", sw=0.9))
    o += [_t(250, 62, "ON = Voltage Output", 7.0, weight="bold"),
          _t(360, 62, "OFF", 7.0, weight="bold"),
          _t(510, 62, "Off Time = Frequency Output", 7.0, weight="bold"),
          _arrow(250, 70, 250, 124, sw=0.9, color=GREY),
          _arrow(360, 70, 362, 124, sw=0.9, color=GREY),
          _arrow(500, 74, 476, 168, sw=0.9, color=GREY),
          _arrow(180, 274, 320, 210, sw=0.9, color=GREY),
          _t(180, 290, "Output Frequency (Hz)", 7.0),
          _arrow(520, 274, 500, 226, sw=0.9, color=GREY),
          _t(520, 290, "Switch Frequency Carrier (Hz)", 7.0)]
    return _finish(320, o,
        "Hình 10-15 · Tạo tần số và điện áp từ PWM",
        "Figure 10-15 · Frequency and Voltage Creation from PWM")


# ------------------------------------------------------------------ 10-16
@_reg
def fig_f1016():
    """Figure 10-16 · The Direct Torque Control (DTC™) Method."""
    o = [_defs()]
    o += [_t(322, 28, "DTC™", 8.0, weight="bold"),
          _t(86, 64, "Speed Reference", 6.4),
          _block(40, 74, 90, 80, ["Speed Controller", "PID"],
                 size=6.0, pitch=18),
          _arrow(130, 100, 232, 100, sw=1.1, color=BLUE),
          _t(181, 92, "Torque Reference", 6.0),
          _block(234, 78, 112, 44, ["Torque Controller"]),
          _arrow(346, 100, 402, 100, sw=1.1, color=BLUE)]
    # DTC Core boundary.
    o += [_rect(380, 50, 236, 244, fill="none", sw=1.1,
                stroke=GREY, dash="7 5"),
          _t(398, 44, "DTC Core", 6.6),
          _rect(388, 72, 124, 40, fill="#eef3fb", sw=1.0),
          _t(450, 96, "Torque and Flux Hysteresis Control", 6.0),
          _rect(518, 72, 86, 40, fill="#eef3fb", sw=1.0),
          _t(561, 96, "Optimal switching logic", 6.0),
          _arrow(512, 92, 516, 92, sw=1.1, color=BLUE),
          _rect(400, 186, 92, 50, fill="#eef3fb", sw=1.0),
          _t(446, 214, "Motor Model", 6.4),
          _t(540, 188, "Torque and Flux actual valves", 6.2, anchor="start"),
          _t(544, 220, "Switch Positions", 6.2, anchor="start"),
          _t(544, 244, "Voltage", 6.2, anchor="start"),
          _t(544, 266, "Current", 6.2, anchor="start"),
          _arrow(444, 186, 444, 136, sw=1.0, color=BLUE),
          _arrow(512, 116, 496, 132, sw=1.0, color=BLUE),
          _arrow(492, 210, 516, 210, sw=1.0, color=BLUE)]
    # Inverter, mains and the AC motor.
    o += [_rect(630, 44, 42, 24, fill="#eef3fb", sw=1.0),
          _t(651, 61, "Mains", 6.0),
          _rect(630, 84, 42, 64, fill="#eef3fb", sw=1.0),
          _t(651, 116, "Inverter", 5.8),
          _line(651, 68, 651, 84, sw=1.1),
          _circle(648, 320, 26, fill="#eef3fb", sw=1.2),
          _t(648, 324, "Ac Motor", 6.4),
          _path("M651,148 L651,200 L672,200 L672,294", sw=1.1),
          _path("M616,294 L616,200 L648,200 L648,294", sw=1.1),
          _t(196, 292, "Calculated Speed", 6.2),
          _path("M86,154 L86,290 L380,290", sw=1.0, color=BLUE, dash="5 4")]
    return _finish(370, o,
        "Hình 10-16 · Phương pháp Điều khiển Mô-men xoắn Trực tiếp (DTC™) "
        "(Courtesy of ABB, Inc.)",
        "Figure 10-16 · The Direct Torque Control (DTC™) Method "
        "(Courtesy of ABB, Inc.)")


# ------------------------------------------------------------------ 10-17
@_reg
def fig_f1017():
    """Figure 10-17 · AC Drive Dynamic Braking."""
    o = [_defs()]
    o += [_t(64, 144, "AC Input", 7.0, anchor="start"),
          _line(100, 130, 132, 130, sw=1.0),
          _line(100, 144, 132, 144, sw=1.0),
          _line(100, 158, 132, 158, sw=1.0),
          _rect(132, 108, 110, 72, fill="#eef3fb", sw=1.2),
          _poly([(187, 124), (187, 160), (169, 142)],
                fill=INK, sw=0.8, close=True),
          _line(187, 118, 187, 166, sw=1.2),
          _t(187, 196, "Diode Rectifier", 6.8),
          _t(304, 84, "Fixed DC Bus", 7.2),
          _line(242, 130, 284, 130, sw=1.3),
          _path("M284,130 C288,118 296,118 300,130 C304,142 312,142 316,130",
                sw=1.3),
          _line(316, 130, 440, 130, sw=1.3),
          _line(242, 158, 440, 158, sw=1.3),
          _t(292, 112, "L", 7.0),
          _line(376, 126, 376, 142, sw=1.1),
          _line(366, 142, 386, 142, sw=1.4),
          _line(370, 148, 382, 148, sw=1.0),
          _line(376, 148, 376, 158, sw=1.1),
          _t(394, 152, "C", 7.0),
          _rect(440, 108, 110, 72, fill="#eef3fb", sw=1.2),
          _line(466, 118, 466, 166, sw=2.4),
          _line(478, 126, 508, 140, sw=1.2),
          _line(478, 158, 508, 144, sw=1.2),
          _poly([(508, 138), (500, 141), (500, 147)], fill=INK, sw=0.6,
                close=True),
          _stack(495, 196, ["Inverter"], size=6.8),
          _line(550, 138, 584, 138, sw=1.0),
          _line(550, 152, 584, 152, sw=1.0),
          _circle(604, 145, 20, fill="#ffffff", sw=1.2),
          _t(604, 149, "M", 8.0, weight="bold"),
          # Shunt chopper branch and resistor.
          _line(330, 158, 330, 214, sw=1.2),
          _rect(272, 214, 116, 48, fill="#f7f4ec", sw=1.1),
          _t(330, 240, "Chopper Module", 6.8),
          _line(330, 262, 330, 282, sw=1.2),
          _poly([(272, 282), (388, 282), (388, 302), (272, 302)],
                fill="none", sw=1.0),
          _poly([(292, 302), (306, 288), (320, 308), (334, 288),
                 (348, 308), (362, 288), (372, 302)], sw=1.5),
          _t(330, 322, "DB Resistor", 7.0)]
    return _finish(340, o,
        "Hình 10-17 · Phanh động cho bộ truyền AC",
        "Figure 10-17 · AC Drive Dynamic Braking")


# ------------------------------------------------------------------ 10-18
@_reg
def fig_f1018():
    """Figure 10-18 · PID Control in a Pumping Application."""
    o = [_defs()]
    o += [_t(420, 42, "Water Reservoir", 7.6, weight="bold"),
          _rect(330, 54, 180, 122, fill="#eef3fb", sw=1.2),
          _path("M334,90 C350,82 366,98 382,90 C398,82 414,98 430,90 "
                "C446,82 462,98 478,90 C494,82 502,96 506,90", sw=1.0,
                color=BLUE),
          _t(420, 130, "250 Mg Capacity", 7.0),
          _t(534, 84, "120 Ft.", 7.0, anchor="start"),
          _t(534, 152, "90 Ft.", 7.0, anchor="start"),
          _line(510, 84, 528, 84, sw=0.8),
          _line(510, 152, 528, 152, sw=0.8),
          _arrow(528, 84, 528, 152, sw=0.9),
          # Ground / water mains line.
          _line(110, 274, 590, 274, sw=1.4),
          # Level sensing feedback to the drive.
          _path("M330,90 L180,90 L180,228", sw=1.1, color=BLUE),
          _arrow(180, 100, 180, 132, sw=1.0, color=BLUE),
          _t(200, 62, "Feedback to Drive (A12) (Actual Level)", 6.6,
             anchor="start"),
          _t(226, 190, "Set Point (Ai1)", 6.6, anchor="start"),
          _path("M230,198 L230,214 L262,214", sw=1.0, color=BLUE),
          _block(180, 226, 72, 48, ["AC Drive"]),
          _rect(270, 222, 42, 52, fill="#eef3fb", sw=1.1),
          _t(291, 250, "Well Pump", 6.0),
          _line(252, 250, 268, 250, sw=1.0),
          _line(291, 274, 291, 324, sw=1.2),
          # Supply and outlet piping.
          _path("M420,176 L420,262 L360,262 L360,336", sw=1.4, color=BLUE),
          _path("M462,176 L462,262 L504,262 L504,336", sw=1.4, color=BLUE),
          _arrow(416, 240, 416, 214, sw=1.0, color=BLUE),
          _arrow(466, 240, 500, 262, sw=1.0, color=BLUE),
          _t(320, 350, "Supply Water In", 6.8),
          _t(510, 350, "Supply Water Out", 6.8)]
    return _finish(380, o,
        "Hình 10-18 · Điều khiển PID trong ứng dụng bơm",
        "Figure 10-18 · PID Control in a Pumping Application")
