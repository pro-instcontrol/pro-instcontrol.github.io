# -*- coding: utf-8 -*-
"""Vector redraws of ABOK Unit 21, Figures 21-6 through 21-10.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
Unit 21 "Electrical Installations" (PDF pp. 269, 271, 272, 274, 275).

The five printed figures are redrawn as clean SVG vector art with bilingual
VI/EN labels; no raster images are used.  Every public function returns the
standard five-tuple ``(svg, caption_vi, caption_en, aria_vi, aria_en)``
through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREY, INK, _arrow, _circle, _defs, _ellipse, _f,
                  _fig, _line, _path, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    """Register each figure result, as in abokfig20.py."""
    FIGS[f.__name__] = f()
    return f


# The entity is assembled from its code point so this source has no raw
# ampersand while the generated SVG stays XML-valid.
AMP = chr(38) + "amp;"


def esc(s):
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP)
    return s.replace(chr(1), AMP)


def T(x, y, s, size=7, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _two(x, y, s1, s2, size=6.2, anchor="middle", color=INK, gap=10.0,
         weight=""):
    """Two stacked label lines, each already translated."""
    return (T(x, y, s1, size, anchor=anchor, color=color, weight=weight)
            + T(x, y + gap, s2, size, anchor=anchor, color=color))


def _lbox(x, y, w, h, lines, fill="#eef3fb", fs=6.2, sw=1.0, stroke=INK):
    """A labelled flowchart box; every line is already VI or EN text."""
    o = [_rect(x, y, w, h, fill=fill, sw=sw, stroke=stroke)]
    n = len(lines)
    step = fs + 2.6
    top = y + h / 2.0 - (n - 1) * step / 2.0 + fs * 0.34
    for i, ln in enumerate(lines):
        col = GREY if (i % 2 == 1) else INK
        o.append(T(x + w / 2.0, top + i * step, ln, fs, color=col))
    return "".join(o)


def _conn(points, arrow=True, sw=1.0, color=INK, dash=""):
    d = "M" + " L".join("%s %s" % (_f(x), _f(y)) for x, y in points)
    da = (' stroke-dasharray="%s"' % dash) if dash else ""
    mk = ' marker-end="url(#a6)"' if arrow else ""
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s%s/>'
            % (d, color, sw, da, mk))


def _terminal(x, y):
    return _circle(x, y, 3.6, fill="#ffffff")


def _ground(x, y):
    return (_line(x, y - 9, x, y, sw=1.1)
            + _line(x - 9, y, x + 9, y, sw=1.1)
            + _line(x - 6, y + 3.2, x + 6, y + 3.2, sw=0.9)
            + _line(x - 3, y + 6.4, x + 3, y + 6.4, sw=0.8))


def _plus(cx, cy, r=2.4, color=INK):
    return (_line(cx - r, cy, cx + r, cy, sw=0.8, color=color)
            + _line(cx, cy - r, cx, cy + r, sw=0.8, color=color))


def _minus(cx, cy, r=2.4, color=INK):
    return _line(cx - r, cy, cx + r, cy, sw=0.8, color=color)


def _coil(cx, y0, y1, turns=4, r=6, side=1):
    """A winding drawn as a stack of bulging cubic arcs."""
    o = []
    step = (y1 - y0) / float(turns)
    for i in range(turns):
        ya = y0 + i * step
        yb = ya + step
        xb = cx + side * 2 * r
        d = "M%s %s C%s %s %s %s %s %s" % (
            _f(cx), _f(ya), _f(xb), _f(ya + step * 0.25),
            _f(xb), _f(yb - step * 0.25), _f(cx), _f(yb))
        o.append(_path(d, sw=1.1))
    return "".join(o)


def _finish(h, body, cap_vi, cap_en, aria_vi, aria_en):
    return _fig(svg(680, h, "".join(body), esc(aria_vi + " — " + aria_en)),
                cap_vi, cap_en, aria_vi, aria_en)


# ------------------------------------------------------------------ 21-6
@_reg
def fig_f216():
    """Figure 21-6 · Lightning as an ESD."""
    h = 380
    o = [_defs()]
    o.append(T(340, 18, "Sét như một ESD / Lightning as an ESD",
               8.6, weight="600"))

    # Printed callout stack, kept verbatim with a short VI gloss on line two.
    o.append(_rect(14, 42, 164, 102, fill="#fbfaf7", sw=0.7,
                   stroke="#c9c9c9"))
    for y, en, vi in (
        (54, "Typical Peak Currents: 10-50 kA", "Dòng đỉnh điển hình: 10-50 kA"),
        (76, "Maximum in 100's kA", "Tối đa đến hàng trăm kA"),
        (98, "Typical Duration: 30 - 200 us", "Thời gian điển hình: 30 - 200 us"),
        (120, "Multiple Strokes Common", "Thường có nhiều lần phóng"),
    ):
        o.append(_two(22, y, en, vi, size=6.2, anchor="start", gap=10.0))

    # Charged cloud: positive charge on top, negative charge below.
    cloud = ("M190,168 Q178,152 198,144 Q190,126 218,124 Q224,104 254,110 "
             "Q268,92 298,100 Q316,86 346,96 Q370,84 400,94 Q428,84 456,96 "
             "Q486,90 512,104 Q542,104 550,126 Q574,138 560,158 "
             "Q568,174 544,178 Q500,186 460,178 Q420,188 380,180 "
             "Q340,190 300,180 Q260,188 224,178 Q200,180 190,168 Z")
    o.append(_path(cloud, fill="#e9e9e9", sw=1.0))
    for px, py in ((212, 132), (242, 118), (272, 126), (300, 112),
                   (330, 124), (360, 112), (390, 124), (450, 126),
                   (480, 116), (510, 130), (285, 141), (345, 140),
                   (405, 141), (465, 141)):
        o.append(_plus(px, py))
    for px, py in ((210, 158), (240, 162), (270, 156), (300, 164),
                   (330, 158), (360, 166), (390, 156), (450, 158),
                   (480, 166), (510, 158), (530, 150), (260, 172),
                   (320, 172), (380, 172), (500, 174)):
        o.append(_minus(px, py))

    # Leader stroke with its short branches.
    leader = [(425, 178), (438, 192), (428, 204), (445, 218),
              (434, 230), (450, 244), (440, 256), (458, 272)]
    o.append(_poly(leader, sw=1.6, color=INK))
    for x1, y1, x2, y2 in ((438, 192, 452, 186), (445, 218, 428, 214),
                           (450, 244, 466, 238)):
        o.append(_line(x1, y1, x2, y2, sw=1.0, color=INK))
    o.append(_two(330, 200, "1500 ft (500 m)", "Khoảng 1500 ft (500 m)",
                  size=6.2, anchor="end", gap=10.0))

    # RFI arcs radiated from the stroke.
    for r in (22, 34, 46):
        o.append(_path("M%s %s Q%s %s %s %s" % (
            _f(425 - r), _f(256), _f(425 - r - 16), _f(239),
            _f(425 - r + 6), _f(222)), color=GREY, sw=0.9))
        o.append(_path("M%s %s Q%s %s %s %s" % (
            _f(455 + r), _f(256), _f(455 + r + 16), _f(239),
            _f(455 + r - 6), _f(222)), color=GREY, sw=0.9))
    o.append(_two(500, 236, "RFI", "Nhiễu RFI", size=6.2,
                  anchor="start", gap=10.0))

    # House struck by the leader, with induced positive surface charge.
    o.append(_poly([(395, 290), (445, 268), (495, 290)],
                   fill="#fbfaf7", sw=1.2, close=True))
    o.append(_rect(404, 290, 82, 34, fill="#ffffff", sw=1.1))
    o.append(_rect(436, 302, 16, 22, fill="#ffffff", sw=0.9))
    for px, py in ((416, 300), (431, 300), (466, 300), (481, 300),
                   (415, 314), (471, 314)):
        o.append(_plus(px, py, r=2.0))
    for px, py in ((420, 282), (450, 279), (470, 283)):
        o.append(_plus(px, py, r=1.8))

    # Tree and person / mast at the left of the strike.
    o.append(_line(125, 328, 125, 300, sw=1.5))
    o.extend([_ellipse(125, 292, 18, 14, fill="#eef3fb"),
              _ellipse(112, 300, 12, 10, fill="#eef3fb"),
              _ellipse(138, 300, 12, 10, fill="#eef3fb")])
    for px, py in ((118, 290), (132, 288), (124, 301)):
        o.append(_plus(px, py, r=1.8))
    o.append(_line(260, 328, 260, 268, sw=1.4))
    o.append(_line(250, 274, 270, 274, sw=1.2))
    o.append(_circle(250, 274, 2, fill=INK, sw=0))
    o.append(_circle(270, 274, 2, fill=INK, sw=0))
    o.append(_circle(238, 292, 4, fill="#ffffff"))
    o.append(_line(238, 296, 238, 311, sw=1.2))
    o.append(_line(230, 302, 246, 300, sw=1.1))
    o.append(_line(238, 311, 232, 325, sw=1.1))
    o.append(_line(238, 311, 244, 325, sw=1.1))
    for px, py in ((240, 284), (268, 282)):
        o.append(_plus(px, py, r=1.8))

    # Earth surface and its induced charge.
    o.append(_line(20, 330, 660, 330, sw=1.1))
    for i, px in enumerate(range(30, 660, 34)):
        o.append(_plus(px, 340 + (i % 2) * 8, r=2.4))

    # Height bracket and the air-breakdown annotation.
    o.append(_arrow(600, 328, 600, 182, sw=1.0))
    o.append(_arrow(600, 182, 600, 328, sw=1.0))
    o.append(_line(594, 182, 606, 182, sw=1.0))
    o.append(_line(594, 328, 606, 328, sw=1.0))
    o.append(_two(614, 248, "~ 1-3 Kilos", "~ 1-3 km", size=6.2,
                  anchor="start", gap=10.0))
    o.append(_two(660, 356, "Air Breakdown Point = 3 MV/M",
                  "Điểm phá vỡ không khí = 3 MV/M", size=6.2,
                  anchor="end", gap=10.0))
    o.append(_two(330, 360, "Lightning", "Sét", size=7.0,
                  anchor="middle", gap=10.0))

    return _finish(
        h, o,
        "Hình 21-6 · Sét như một ESD",
        "Figure 21-6 · Lightning as an ESD",
        "Đám mây tích điện với điện tích dương ở trên và âm ở dưới, tia sét đánh "
        "vào nhà có kèm vòng cung RFI, cây và người, điện tích trên mặt đất, các "
        "ghi chú dòng 10-50 kA, 30 - 200 us và điểm phá vỡ không khí 3 MV/M",
        "Charged cloud with positive charge above and negative below, a leader "
        "stroke striking a house with RFI arcs, a tree and a person, ground "
        "charge, and callouts for 10-50 kA, 30 - 200 us and the 3 MV/M air "
        "breakdown point")


# ------------------------------------------------------------------ 21-7
@_reg
def fig_f217():
    """Figure 21-7 · A Hybrid TVSS."""
    h = 300
    o = [_defs()]
    o.append(T(340, 18, "TVSS lai / A Hybrid TVSS", 8.6, weight="600"))

    # Two rails and the four terminals.
    o.append(_line(90, 92, 250, 92, sw=1.3))
    o.append(_line(390, 92, 590, 92, sw=1.3))
    o.append(_line(90, 210, 590, 210, sw=1.3))
    for tx, ty in ((90, 92), (590, 92), (90, 210), (590, 210)):
        o.append(_terminal(tx, ty))
    o.append(_circle(210, 92, 3.5, fill=INK, sw=0))
    o.append(_circle(210, 210, 3.5, fill=INK, sw=0))
    o.append(_circle(430, 92, 3.5, fill=INK, sw=0))
    o.append(_circle(430, 210, 3.5, fill=INK, sw=0))

    # Series isolation impedance in the top rail.
    o.append(_lbox(250, 64, 140, 56,
                   ["CÁCH LY TRỞ KHÁNG", "R, L, HOẶC RL",
                    "ISOLATION IMPEDANCE", "R, L, OR RL"],
                   fill="#fbfaf7", fs=6.2))

    # Gas-tube branch with the series limiting impedance beneath it.
    o.append(_line(210, 92, 210, 116, sw=1.2))
    o.append(_circle(210, 128, 12, fill="#ffffff", sw=1.2))
    o.append(_circle(210, 128, 2, fill=INK, sw=0))
    o.append(_line(210, 116, 210, 126, sw=1.0))
    o.append(_path("M207,131 Q210,134 213,131", color=GREY, sw=0.9))
    o.append(_line(210, 140, 210, 162, sw=1.2))
    o.append(_rect(204, 162, 12, 28, fill="#ffffff", sw=1.1))
    o.append(_line(210, 190, 210, 210, sw=1.2))

    # Shunt clamp: two opposed solid-state clamps to the lower rail.
    o.append(_line(430, 92, 430, 138, sw=1.2))
    o.append(_poly([(424, 138), (436, 138), (430, 148)],
                   fill="#ffffff", sw=1.0, close=True))
    o.append(_line(424, 150, 436, 150, sw=1.1))
    o.append(_line(430, 150, 430, 160, sw=1.0))
    o.append(_poly([(424, 160), (436, 160), (430, 170)],
                   fill="#ffffff", sw=1.0, close=True))
    o.append(_line(424, 172, 436, 172, sw=1.1))
    o.append(_line(430, 172, 430, 210, sw=1.2))

    # Bilingual labels, kept clear of the circuit symbols.
    o.append(_two(128, 64, "LINE INPUT", "ĐẦU VÀO ĐƯỜNG DÂY",
                  size=6.2, gap=10.0))
    o.append(_two(546, 64, "PROTECTED LINE", "ĐƯỜNG DÂY ĐƯỢC BẢO VỆ",
                  size=6.2, gap=10.0))
    o.append(_two(150, 126, "GAS TUBE", "ỐNG KHÍ",
                  size=6.2, gap=10.0))
    o.append(_two(288, 168, "LIMITING IMPEDANCE", "TRỞ KHÁNG HẠN CHẾ",
                  size=6.2, gap=10.0))
    o.append(_two(482, 148, "CLAMP", "KẸP", size=6.2, gap=10.0))
    o.append(T(340, 252, "Ức chế hai giai đoạn / Two-stage suppression",
               6.4, color=GREY))

    return _finish(
        h, o,
        "Hình 21-7 · Một TVSS lai",
        "Figure 21-7 · A Hybrid TVSS",
        "Sơ đồ TVSS lai: đầu vào đi qua trở kháng cô lập R, L hoặc RL tới đầu ra "
        "được bảo vệ; nhánh ống khí nối tiếp trở kháng hạn chế xuống đất và một "
        "kẹp song song ở phía đầu ra",
        "Hybrid TVSS schematic: line input through an isolation impedance R, L "
        "or RL to protected line, with a gas tube in series with a limiting "
        "impedance to ground and a shunt clamp at the output")


# ------------------------------------------------------------------ 21-8
@_reg
def fig_f218():
    """Figure 21-8 · Staged TVSS."""
    h = 360
    o = [_defs()]
    o.append(T(340, 18, "TVSS theo cấp / Staged TVSS", 8.6, weight="600"))

    # Four dashed stage markers with arrows at both ends.
    for mx in (40, 140, 290, 440):
        o.append(_line(mx, 48, mx, 300, sw=1.0, dash="4 4", color=INK))
        o.append(_arrow(mx, 64, mx, 48, sw=1.0))
        o.append(_arrow(mx, 284, mx, 300, sw=1.0))

    # Stage 1: distribution transformer and its spark gap to ground.
    o.append(_coil(75, 115, 185, turns=4, r=6, side=-1))
    o.append(_coil(115, 115, 185, turns=4, r=6, side=1))
    o.append(_line(95, 110, 95, 190, sw=1.4))
    o.append(_line(99, 110, 99, 190, sw=1.4))
    o.append(_line(75, 125, 60, 125, sw=1.1))
    o.append(_line(75, 175, 60, 175, sw=1.1))
    o.append(_line(60, 125, 60, 175, sw=1.1))
    o.append(_line(60, 175, 60, 193, sw=1.1))
    o.append(_circle(60, 205, 12, fill="#ffffff", sw=1.1))
    o.append(T(60, 209, "SG", 6.2))
    o.append(_line(60, 217, 60, 235, sw=1.1))
    o.append(_ground(60, 235))
    o.append(_line(115, 125, 150, 125, sw=1.1))
    o.append(_line(115, 175, 150, 175, sw=1.1))
    o.append(_two(110, 56, "Distribution", "Máy biến áp", size=6.2, gap=10.0))
    o.append(_two(110, 78, "Transformer", "phân phối", size=6.2, gap=10.0))
    o.append(_two(100, 252, "SPARK GAP SG", "KHE HỞ TIA LỬA SG",
                  size=6.2, gap=10.0))

    # Stage 2: main distribution panel with its TVSS.
    o.append(_rect(150, 115, 85, 80, fill="#ffffff", sw=1.2))
    o.append(_line(150, 125, 150, 175, sw=1.1))
    for cy in (140, 155, 170):
        o.append(_path("M198 %s C214 %s 214 %s 198 %s" % (
            _f(cy), _f(cy - 5), _f(cy + 5), _f(cy + 8)), sw=1.0))
    o.append(_rect(175, 205, 35, 35, fill="#eef3fb", sw=1.0))
    o.append(_two(192, 221, "TVSS", "Bảo vệ", size=6.2, gap=10.0))
    o.append(_two(192, 56, "Main Distribution", "Bảng phân phối",
                  size=6.2, gap=10.0))
    o.append(_two(192, 78, "Panel", "chính", size=6.2, gap=10.0))
    o.append(_line(235, 155, 305, 155, sw=1.1))
    o.append(_two(272, 172, "FEEDER", "ĐƯỜNG CẤP", size=6.2, gap=10.0))

    # Stage 3: subpanel and its TVSS.
    o.append(_rect(305, 135, 75, 60, fill="#ffffff", sw=1.2))
    for cy in (152, 166, 180):
        o.append(_path("M335 %s C349 %s 349 %s 335 %s" % (
            _f(cy), _f(cy - 5), _f(cy + 5), _f(cy + 8)), sw=1.0))
    o.append(_rect(325, 205, 35, 35, fill="#eef3fb", sw=1.0))
    o.append(_two(342, 221, "TVSS", "Bảo vệ", size=6.2, gap=10.0))
    o.append(_two(342, 100, "SUBPANEL", "BẢNG PHÂN NHÁNH",
                  size=6.2, gap=10.0))
    o.append(_line(380, 165, 455, 165, sw=1.1))
    o.append(_two(417, 182, "BRANCH CIRCUIT", "MẠCH NHÁNH",
                  size=6.2, gap=10.0))

    # Stage 4: TVSS filter / power conditioner / UPS feeding the load.
    o.append(_rect(455, 145, 60, 55, fill="#e9e3d6", sw=1.1))
    o.append(_path("M485 158 C498 158 498 168 485 168 C472 168 472 178 485 178",
                   sw=1.0))
    o.append(_two(485, 52, "TVSS Filter", "Bộ lọc TVSS,", size=6.2, gap=9.5))
    o.append(_two(485, 72, "Power Conditioner", "chỉnh điện, UPS",
                  size=6.2, gap=9.5))
    o.append(T(485, 94, "UPS", 6.2))
    o.append(_line(515, 172, 545, 172, sw=1.1))
    o.append(_rect(545, 145, 80, 55, fill="#ffffff", sw=1.2))
    o.append(_two(585, 168, "LOAD", "TẢI", size=7.0, gap=11.0))
    o.append(T(340, 330,
               "Bảo vệ phân tán qua các cấp / Staged protection at each level",
               6.4, color=GREY))

    return _finish(
        h, o,
        "Hình 21-8 · TVSS theo cấp",
        "Figure 21-8 · Staged TVSS",
        "Bốn cấp bảo vệ từ máy biến áp phân phối có khe hở tia lửa SG nối đất, "
        "bảng phân phối chính có TVSS, bảng phân nhánh có TVSS, tới mạch nhánh "
        "và bộ lọc TVSS chỉnh điện UPS cấp cho tải",
        "Four protection stages from a distribution transformer with a spark "
        "gap SG to ground, through a main distribution panel and a subpanel "
        "each with TVSS, to a branch circuit and a TVSS filter power "
        "conditioner UPS feeding the load")


# ------------------------------------------------------------------ 21-9
@_reg
def fig_f219():
    """Figure 21-9 · Offline UPS."""
    h = 320
    o = [_defs()]
    o.append(T(340, 18, "UPS ngoại tuyến / Offline UPS", 8.6, weight="600"))

    # Normal path: line in, TVSS, transfer switch, load.
    o.append(_two(95, 86, "LINE IN", "ĐẦU VÀO", size=6.2, gap=10.0))
    o.append(_line(80, 105, 145, 105, sw=1.3))
    o.append(_rect(145, 84, 50, 42, fill="#eef3fb", sw=1.1))
    o.append(_two(170, 100, "TVSS", "Chống sét", size=6.2, gap=10.0))
    o.append(_line(195, 105, 400, 105, sw=1.3))
    o.append(_terminal(400, 105))
    o.append(_line(400, 105, 416, 96, sw=1.1))
    o.append(_two(400, 70, "TRANSFER SWITCH", "CÔNG TẮC CHUYỂN",
                  size=6.2, gap=10.0))
    o.append(_line(416, 105, 560, 105, sw=1.3))
    o.append(_terminal(560, 105))
    o.append(_two(574, 100, "LOAD", "TẢI", size=6.4,
                  anchor="start", gap=10.0))

    # Battery branch: charger, inverter, battery on the DC link.
    o.append(_conn([(170, 126), (170, 200), (230, 200)],
                   arrow=False, sw=1.1))
    o.append(_lbox(230, 178, 70, 44,
                   ["BATTERY CHARGER", "BỘ SẠC ẮC QUY"],
                   fill="#ffffff", fs=6.2))
    o.append(_conn([(300, 200), (365, 200)], arrow=False, sw=1.1))
    o.append(_lbox(365, 170, 60, 44,
                   ["INVERTER", "BIẾN TẦN"],
                   fill="#ffffff", fs=6.2))
    o.append(_conn([(400, 170), (400, 105)], arrow=False, sw=1.1))
    o.append(_conn([(335, 200), (335, 252)], arrow=False, sw=1.1))
    o.append(_lbox(310, 252, 50, 44,
                   ["BATTERY", "ẮC QUY"],
                   fill="#fbfaf7", fs=6.2))
    o.append(T(340, 312, "Chuyển mạch khoảng 4 ms / Transfer about 4 ms",
               6.2, color=GREY))

    return _finish(
        h, o,
        "Hình 21-9 · UPS ngoại tuyến",
        "Figure 21-9 · Offline UPS",
        "Sơ đồ UPS ngoại tuyến: đường điện đi từ đầu vào qua TVSS và công tắc "
        "chuyển tới tải; nhánh dự phòng gồm bộ sạc ắc quy, ắc quy và biến tần "
        "nối trở lại công tắc chuyển",
        "Offline UPS block diagram: line input through TVSS and a transfer "
        "switch to the load, with a standby branch of battery charger, battery "
        "and inverter feeding back into the transfer switch")


# ----------------------------------------------------------------- 21-10
@_reg
def fig_f2110():
    """Figure 21-10 · Online UPS."""
    h = 340
    o = [_defs()]
    o.append(T(340, 18, "UPS trực tuyến / Online UPS", 8.6, weight="600"))

    # Reserve-power maintenance bypass above the main chain.
    o.append(_conn([(80, 150), (80, 70), (310, 70)],
                   arrow=False, sw=1.1))
    o.append(_two(140, 54, "RESERVE POWER", "NGUỒN DỰ PHÒNG",
                  size=6.2, gap=10.0))
    o.append(_terminal(310, 70))
    o.append(_line(310, 70, 326, 62, sw=1.1))
    o.append(_terminal(326, 70))
    o.append(_conn([(326, 70), (445, 70), (445, 150)],
                   arrow=False, sw=1.1))
    o.append(_two(320, 34, "MAINTENANCE SWITCH", "CÔNG TẮC BẢO TRÌ",
                  size=6.2, gap=10.0))

    # Main power path: line in, CB, rectifier charger, inverter, static switch,
    # output CB and load.
    o.append(_two(70, 134, "LINE IN", "ĐẦU VÀO", size=6.2, gap=10.0))
    o.append(_line(50, 150, 90, 150, sw=1.3))
    o.append(_rect(90, 138, 22, 24, fill="#ffffff", sw=1.1))
    o.append(T(101, 154, "CB", 6.2))
    o.append(_line(112, 150, 130, 150, sw=1.3))
    o.append(_lbox(130, 122, 85, 56,
                   ["RECTIFIER /", "CHỈNH LƯU /",
                    "BATTERY CHARGER", "BỘ SẠC ẮC QUY"],
                   fill="#ffffff", fs=6.2))
    o.append(_line(215, 150, 255, 150, sw=1.3))
    o.append(_lbox(255, 128, 65, 44,
                   ["INVERTER", "BIẾN TẦN"],
                   fill="#ffffff", fs=6.2))
    o.append(_line(320, 150, 380, 150, sw=1.3))
    o.append(_rect(380, 138, 40, 24, fill="#eef3fb", sw=1.1))
    o.append(T(400, 154, "SS", 6.2))
    o.append(_two(400, 118, "STATIC SWITCH", "CÔNG TẮC TĨNH",
                  size=6.2, gap=10.0))
    o.append(_line(420, 150, 465, 150, sw=1.3))
    o.append(_rect(465, 138, 22, 24, fill="#ffffff", sw=1.1))
    o.append(T(476, 154, "CB", 6.2))
    o.append(_line(487, 150, 545, 150, sw=1.3))
    o.append(_terminal(545, 150))
    o.append(_two(559, 145, "LOAD", "TẢI", size=6.4,
                  anchor="start", gap=10.0))

    # Battery on the DC link between rectifier and inverter.
    o.append(_circle(235, 150, 3, fill=INK, sw=0))
    o.append(_conn([(235, 150), (235, 225)], arrow=False, sw=1.1))
    o.append(_lbox(210, 225, 50, 44,
                   ["BATTERY", "ẮC QUY"],
                   fill="#fbfaf7", fs=6.2))
    o.append(T(340, 318,
               "Đóng cắt sub-chu kỳ, không bộ phận chuyển động / "
               "Subcycle transfer, no moving parts",
               6.2, color=GREY))

    return _finish(
        h, o,
        "Hình 21-10 · UPS trực tuyến",
        "Figure 21-10 · Online UPS",
        "Sơ đồ UPS trực tuyến: đầu vào qua CB tới bộ chỉnh lưu sạc ắc quy, biến "
        "tần, công tắc tĩnh và CB ra tới tải; ắc quy nối trên liên kết một chiều "
        "và đường vòng dự phòng có công tắc bảo trì",
        "Online UPS schematic: input through a CB to a rectifier battery "
        "charger, inverter, static switch and output CB to the load, with the "
        "battery on the DC link and a reserve-power bypass with a maintenance "
        "switch")


if __name__ == "__main__":
    for name in ("fig_f216", "fig_f217", "fig_f218", "fig_f219", "fig_f2110"):
        print(name, len(FIGS[name][0]))
