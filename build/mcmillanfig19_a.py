# -*- coding: utf-8 -*-
"""Vector redraws of Figures 19.1-19.4 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 19 "Installation of pressurized
apparatus and other uses of the pressurization technique".

The four drawings are simplified vector redraws of the authoritative page
renders p567, p568 and p570. Fig. 19.1 overlays the compressed-air and
fan-driven arrangements on one enclosure with its pressure profile; Fig. 19.2
is the rotating machine with the rotor/stator pressure profile; Fig. 19.3 is
the continuous-flow system with restrictor, barrier and purge valve; Fig. 19.4
is the dilution-area example. Printed English caption wording, the in-figure
labels and the numbered Notes of Fig. 19.3 are retained verbatim. The printed
inequality "< 50 N/m²" at the valve inputs of Figs. 19.1-19.3 is kept as
printed even though the prose requires the pressure not to fall below that
value; it is emitted as the numeric XML reference so the SVG stays valid.
Every callable returns the standard five-tuple through
``mcmillanfig19_common._fig()`` and is registered in ``FIGS`` via ``@_reg``.
"""
import math

from mcmillanfig19_common import (INK, PAPER, T, IT, _circle, _defs, _fig,
                                  _line, _path, _poly, _rect, esc,
                                  make_registry, wire)
from vfig import svg

FIGS, _reg = make_registry()


# ------------------------------------------------------------------ helpers

_LT = "\x01"


def TL(x, y, s, size=7.2, **kw):
    """T() text that keeps a printed '<' as the numeric reference '&#60;'."""
    return T(x, y, str(s).replace("<", _LT), size, **kw).replace(_LT, "&#60;")


def _dot(o, x, y, r=1.8, color=INK):
    o.append(_circle(x, y, r, fill=color, sw=0, color=color))


def _tip(o, x, y, direction="right"):
    if direction == "right":
        pts = [(x - 5, y - 3), (x - 5, y + 3), (x, y)]
    elif direction == "left":
        pts = [(x + 5, y - 3), (x + 5, y + 3), (x, y)]
    elif direction == "up":
        pts = [(x - 3, y + 5), (x + 3, y + 5), (x, y)]
    else:
        pts = [(x - 3, y - 5), (x + 3, y - 5), (x, y)]
    o.append(_poly(pts, fill=INK, sw=0, close=True))


def _fan(o, cx, cy, r=13):
    o.append(_circle(cx, cy, r, fill=PAPER, sw=1.2))
    for k in range(4):
        a0 = k * math.pi / 2.0
        a1 = a0 + 0.9
        am = (a0 + a1) / 2.0
        o.append(_path("M%.2f,%.2f Q%.2f,%.2f %.2f,%.2f" % (
            cx + 3 * math.cos(a0), cy + 3 * math.sin(a0),
            cx + (r + 5) * math.cos(am), cy + (r + 5) * math.sin(am),
            cx + (r - 3) * math.cos(a1), cy + (r - 3) * math.sin(a1)),
            fill="none", sw=1.0))
    _dot(o, cx, cy, 2.0)


def _valve(o, x, y, r=6):
    o.append(_poly([(x - r, y - r), (x - r, y + r), (x, y)],
                   fill=PAPER, sw=1.0, close=True))
    o.append(_poly([(x + r, y - r), (x + r, y + r), (x, y)],
                   fill=PAPER, sw=1.0, close=True))


def _restrictor(o, x, y):
    for dx in (-4, 1):
        o.append(_rect(x + dx, y - 8, 3, 16, fill=PAPER, sw=1.0))
    wire(o, [(x - 4, y - 8), (x + 4, y - 8)], 0.8)
    wire(o, [(x - 4, y + 8), (x + 4, y + 8)], 0.8)


def _barrier(o, x, y):
    o.append(_rect(x - 9, y - 10, 18, 20, fill=PAPER, sw=1.1))
    for dx in (-6, -2, 2, 6):
        wire(o, [(x + dx, y - 9), (x + dx, y + 9)], 0.8)


def _stator(o, x, y, w, h):
    o.append(_rect(x, y, w, h, fill=PAPER, sw=1.2))
    for xx in range(x + 3, x + w - 3, 6):
        wire(o, [(xx, y), (xx + 5, y + 5)], 0.6)
        wire(o, [(xx, y + h), (xx + 5, y + h - 5)], 0.6)


def _guide(o, x, y0, y1):
    o.append(_line(x, y0, x, y1, sw=0.9, dash="3 3", color=INK))


def _monitor(o, cx, cy, r=10, stem=None):
    o.append(_circle(cx, cy, r, fill=PAPER, sw=1.2))
    if stem is not None:
        wire(o, [(cx, cy + r), (cx, stem)], 1.0)


def _profile(o, pts, color=INK):
    wire(o, pts, 1.5, color=color)


# ------------------------------------------------------------------ 19.1

@_reg
def fig_f1901():
    """Figure 19.1 - pressurization arrangements with pressure profile."""
    w, h = 680, 350
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Compressed-air branch.
    wire(o, [(52, 86), (92, 86)], 1.3)
    _tip(o, 92, 86)
    o.append(T(70, 68, "Compressed", 7.1))
    o.append(T(70, 77, "air supply", 7.1))
    o.append(_rect(96, 79, 20, 14, fill=PAPER, sw=1.1))
    _valve(o, 106, 86, 5)
    o.append(T(110, 62, "Pressure", 7.0))
    o.append(T(110, 71, "reducer", 7.0))
    wire(o, [(140, 86), (140, 62)], 1.0)
    _valve(o, 140, 64, 5)
    _tip(o, 140, 58, "up")
    o.append(T(150, 36, "Overpressure", 7.0))
    o.append(T(150, 45, "vent (local to", 7.0))
    o.append(T(150, 54, "enclosure)", 7.0))
    wire(o, [(116, 86), (170, 86), (170, 118), (280, 118)], 1.4)

    # Fan-driven branch.
    wire(o, [(52, 150), (110, 150)], 1.3)
    _tip(o, 86, 150)
    _fan(o, 125, 150, 14)
    wire(o, [(139, 150), (170, 150), (170, 118)], 1.4)
    o.append(T(70, 168, "Air supply duct", 7.0))
    o.append(T(125, 180, "Pressurizing fan", 7.0))
    o.append(T(125, 189, "(preferably in non-", 7.0))
    o.append(T(125, 198, "hazardous area)", 7.0))
    o.append(T(215, 138, "Overpressure at", 7.0))
    o.append(T(215, 147, "fan/reducer outlet", 7.0))
    wire(o, [(206, 143), (180, 118)], 0.7)

    # Enclosure and monitoring instruments.
    o.append(_rect(280, 90, 190, 70, fill=PAPER, sw=1.3))
    o.append(T(375, 128, "Enclosure", 7.8))
    for ya in (108, 140):
        wire(o, [(300, ya), (344, ya)], 0.9)
        _tip(o, 344, ya)
    _monitor(o, 330, 72, 12, 90)
    _monitor(o, 420, 72, 12, 90)
    o.append(T(375, 32, "Pressure monitoring device", 7.2))
    o.append(T(375, 41, "(alternative positions)", 7.2))
    wire(o, [(355, 45), (335, 60)], 0.7)
    wire(o, [(395, 45), (418, 60)], 0.7)
    _monitor(o, 492, 120, 10)
    wire(o, [(470, 120), (482, 120)], 1.1)
    o.append(T(545, 110, "Flow monitoring", 7.0))
    o.append(T(545, 119, "device (purge", 7.0))
    o.append(T(545, 128, "monitor)", 7.0))
    wire(o, [(502, 118), (543, 116)], 0.7)

    # Purge outlet and post-purge closure valve.
    wire(o, [(470, 145), (620, 145)], 1.4)
    _valve(o, 545, 145, 7)
    _tip(o, 620, 145)
    o.append(T(630, 142, "Purge", 7.0))
    o.append(T(630, 151, "outlet", 7.0))
    o.append(T(545, 168, "Post-purge closure", 7.0))
    o.append(T(545, 177, "valve", 7.0))
    wire(o, [(545, 152), (545, 162)], 0.7)

    # Pressure profile against the atmospheric-pressure baseline.
    wire(o, [(48, 295), (628, 295)], 1.1)
    for x, y0, y1 in ((170, 150, 255), (280, 160, 248),
                      (470, 160, 262), (545, 145, 291)):
        _guide(o, x, y0, y1)
    _profile(o, [(48, 295), (95, 295), (120, 314), (150, 295), (170, 255),
                 (200, 272), (280, 248), (420, 256), (470, 262),
                 (500, 284), (545, 291), (628, 295)])
    for px, py in ((170, 255), (280, 248), (470, 262), (545, 291), (120, 314)):
        _dot(o, px, py, 1.8)
    o.append(T(125, 238, "Overpressure at", 7.0))
    o.append(T(125, 247, "fan/reducer outlet", 7.0))
    wire(o, [(148, 252), (170, 255)], 0.7)
    o.append(T(315, 226, "Overpressure at", 7.0))
    o.append(T(315, 235, "enclosure entry", 7.0))
    wire(o, [(300, 240), (280, 248)], 0.7)
    o.append(T(430, 226, "Overpressure at", 7.0))
    o.append(T(430, 235, "enclosure exit", 7.0))
    wire(o, [(455, 240), (470, 262)], 0.7)
    o.append(TL(558, 258, "Overpressure at valve input", 7.0, anchor="start"))
    o.append(TL(558, 267, "(< 50 N/m² in both purge", 7.0, anchor="start"))
    o.append(TL(558, 276, "and pressurization states)", 7.0, anchor="start"))
    o.append(T(330, 309, "Atmospheric pressure", 7.0))
    o.append(T(120, 326, "Pressure reduction at", 7.0))
    o.append(T(120, 335, "fan inlet (not applicable", 7.0))
    o.append(T(120, 344, "to compressed air source)", 7.0))
    wire(o, [(120, 319), (120, 314)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 19.1")),
                "Hình 19.1 · Bố trí điển hình để cấp áp có bù rò rỉ kèm biểu "
                "đồ áp suất",
                "Figure 19.1 · Typical arrangements for pressurization with "
                "leakage compensation with pressure profile",
                "Sơ đồ chồng hai cách cấp khí cho một vỏ duy nhất. Nhánh trên "
                "bên trái: nguồn khí nén đi qua bộ giảm áp và cửa xả áp "
                "quá mức đặt ngay tại vỏ. Nhánh dưới: ống dẫn khí cấp vào "
                "quạt cấp áp, tốt nhất đặt ở khu vực không nguy hiểm, rồi "
                "nhập vào ống dẫn vào vỏ. Trên vỏ có hai thiết bị giám sát "
                "áp suất ở các vị trí thay thế, phía ra có thiết bị giám sát "
                "lưu lượng (purge monitor), và đầu ra là cửa xả xả sạch sau "
                "đóng (post-purge closure valve). Bên dưới, đường biểu đồ áp "
                "suất nằm trên đường nền áp suất khí quyển: chỗ hụt áp ở cửa "
                "vào quạt (không áp dụng với nguồn khí nén), đỉnh quá áp ở "
                "đầu ra quạt hoặc bộ giảm áp, các bềnh quá áp ở cửa vào và "
                "cửa ra của vỏ, rồi giá trị thấp ở đầu van với nhãn in "
                "Overpressure at valve input (less than 50 N/m² in both purge "
                "and pressurization states); giữ nguyên dấu bất đẳng thức in "
                "là nhỏ hơn dù văn bản yêu cầu áp suất không được thấp hơn "
                "50 N/m²",
                "Schematic overlaying two supply arrangements on one "
                "enclosure. At the upper left a compressed air supply passes "
                "through a pressure reducer and an overpressure vent local to "
                "the enclosure; below, an air supply duct feeds a pressurizing "
                "fan, preferably in a non-hazardous area, and the streams "
                "join at the enclosure inlet. Two pressure monitoring devices "
                "at alternative positions sit on top of the enclosure, a flow "
                "monitoring device (purge monitor) sits on the outlet side, "
                "and the purge outlet leaves through a post-purge closure "
                "valve. Below, a pressure profile lies against an atmospheric "
                "pressure baseline: a dip for pressure reduction at fan inlet "
                "(not applicable to compressed air source), a spike for "
                "overpressure at fan/reducer outlet, plateaus for overpressure "
                "at enclosure entry and exit, and a low value at the valve "
                "input labelled Overpressure at valve input (less than "
                "50 N/m² in both purge and pressurization states); the printed "
                "less-than inequality is retained although the prose requires "
                "the pressure not to fall below 50 N/m²")


# ------------------------------------------------------------------ 19.2

@_reg
def fig_f1902():
    """Figure 19.2 - pressurization profile of a rotating electrical machine."""
    w, h = 680, 400
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Pressurized enclosure, inlet and outlet ducting.
    o.append(_rect(150, 80, 360, 100, fill=PAPER, sw=1.3))
    o.append(T(350, 26, "Pressurized", 7.2))
    o.append(T(350, 35, "enclosure", 7.2))
    wire(o, [(350, 40), (350, 78)], 0.7)
    wire(o, [(70, 122), (150, 122)], 1.4)
    _tip(o, 108, 122)
    o.append(T(95, 58, "Inlet ducting", 7.0))
    o.append(T(95, 67, "(see Fig. 19.1)", 7.0))
    wire(o, [(100, 72), (122, 116)], 0.7)
    wire(o, [(470, 80), (470, 56), (570, 56)], 1.4)
    _tip(o, 570, 56)
    o.append(T(545, 40, "Outlet ducting", 7.0))
    o.append(T(545, 49, "(see Fig. 19.1)", 7.0))
    wire(o, [(545, 54), (528, 56)], 0.7)

    # Stator, rotor, shaft, bearings and motor fan.
    _stator(o, 230, 95, 170, 26)
    o.append(T(240, 88, "Motor stator", 7.0, anchor="start"))
    wire(o, [(255, 90), (262, 95)], 0.7)
    o.append(_rect(250, 104, 130, 16, fill=PAPER, sw=1.1))
    o.append(T(360, 88, "Motor rotor", 7.0, anchor="start"))
    wire(o, [(372, 90), (360, 104)], 0.7)
    wire(o, [(100, 122), (500, 122)], 1.5)
    o.append(_rect(160, 112, 16, 20, fill=PAPER, sw=1.0))
    o.append(_rect(450, 112, 16, 20, fill=PAPER, sw=1.0))
    o.append(T(125, 100, "Motor shaft", 7.0, anchor="start"))
    wire(o, [(150, 102), (166, 114)], 0.7)
    o.append(T(475, 170, "Motor shaft", 7.0, anchor="start"))
    wire(o, [(488, 166), (464, 132)], 0.7)
    o.append(T(525, 124, "Bearing", 7.0, anchor="start"))
    wire(o, [(522, 124), (467, 122)], 0.7)
    _fan(o, 420, 122, 14)
    o.append(T(455, 150, "Motor fan", 7.0, anchor="start"))
    wire(o, [(452, 148), (430, 134)], 0.7)
    wire(o, [(350, 152), (290, 152)], 0.9)
    _tip(o, 290, 152, "left")
    wire(o, [(380, 165), (320, 165)], 0.9)
    _tip(o, 320, 165, "left")
    o.append(T(330, 176, "Air flow due to motor fan", 7.0))
    for bx, by in ((405, 100), (445, 105), (445, 140)):
        o.append(T(bx, by, "B", 7.6))

    # Pressure profile, including the dashed rotor/stator-space profile.
    wire(o, [(60, 310), (630, 310)], 1.1)
    for x, y0, y1 in ((150, 122, 272), (250, 180, 298), (430, 136, 274),
                      (480, 122, 300), (545, 145, 306)):
        _guide(o, x, y0, y1)
    _profile(o, [(60, 310), (150, 272), (250, 298), (390, 290),
                 (430, 274), (480, 300), (545, 306), (630, 310)])
    o.append(_poly([(150, 298), (250, 318), (390, 328), (430, 320),
                    (480, 302)], fill="none", sw=1.1, dash="5 4"))
    for px, py in ((150, 272), (250, 298), (430, 274), (480, 300), (545, 306)):
        _dot(o, px, py, 1.8)
    o.append(T(115, 248, "Over pressure at", 7.0))
    o.append(T(115, 257, "reducer/fan output", 7.0))
    wire(o, [(142, 262), (150, 272)], 0.7)
    o.append(T(285, 280, "Over pressure at", 7.0))
    o.append(T(285, 289, "enclosure inlet", 7.0))
    wire(o, [(272, 294), (250, 298)], 0.7)
    o.append(T(390, 272, "Pressure profile at", 7.0))
    o.append(T(390, 281, "enclosure wall", 7.0))
    wire(o, [(400, 285), (390, 290)], 0.7)
    o.append(T(520, 250, "Over pressure at", 7.0))
    o.append(T(520, 259, "motor fan outlet", 7.0))
    wire(o, [(489, 264), (430, 274)], 0.7)
    o.append(T(595, 284, "Pressure at", 7.0))
    o.append(T(595, 293, "enclosure exit", 7.0))
    wire(o, [(570, 297), (500, 304)], 0.7)
    o.append(TL(660, 322, "Over pressure at valve input", 7.0, anchor="end"))
    o.append(TL(660, 331, "(< 50 N/m² in both purge", 7.0, anchor="end"))
    o.append(TL(660, 340, "and pressurization states)", 7.0, anchor="end"))
    o.append(T(190, 325, "Atmospheric pressure", 7.0))
    o.append(T(260, 386, "Pressure profile within motor rotor/stator space", 7.0))
    wire(o, [(280, 380), (300, 325)], 0.7)
    o.append(T(420, 338, "A", 7.6))
    o.append(T(400, 360, "Under pressure at motor", 7.0))
    o.append(T(400, 369, "fan inlet", 7.0))
    wire(o, [(410, 354), (420, 340)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 19.2")),
                "Hình 19.2 · Biểu đồ áp suất cấp áp của máy điện quay. Ghi "
                "chú: Cách bố trí xả áp/cấp áp và giám sát như trong Hình 19.1",
                "Figure 19.2 · Pressurization profile of rotating electrical "
                "machine. Note: Purge/ pressurization and monitoring "
                "arrangements are as shown in Fig. 19.1",
                "Máy điện quay nằm trong vỏ được cấp áp: stator có rãnh cuộn "
                "dây, rotor nằm trong stator, trục chạy ngang qua hai vòng bi, "
                "quạt motor nằm bên phải và các mũi tên chỉ chiều dòng khí "
                "do quạt motor tạo ra. Ống dẫn vào và ống dẫn ra đều ghi "
                "see Fig. 19.1. Các ký tự B được giữ nguyên ở ba vị trí gần "
                "quạt. Bên dưới là đường biểu đồ áp suất với đường nền áp suất "
                "khí quyển, gồm quá áp ở đầu ra bộ giảm áp hoặc quạt, quá áp "
                "ở cửa vào vỏ, đường biểu diễn áp suất tại thành vỏ, quá áp "
                "ở đầu ra quạt motor, áp suất ở cửa ra vỏ và giá trị thấp ở "
                "đầu van ghi Over pressure at valve input (less than 50 N/m² "
                "in both purge and pressurization states), giữ nguyên dấu in "
                "nhỏ hơn. Một đường nét đứt biểu diễn áp suất trong khe "
                "rotor/stator, tại điểm A có nhãn Under pressure at motor fan "
                "inlet",
                "A rotating electrical machine sits in a pressurized "
                "enclosure: a slotted stator, a rotor inside it, a shaft "
                "through two bearings, a motor fan on the right and arrows "
                "for the air flow due to the motor fan. The inlet and outlet "
                "ducting are both marked see Fig. 19.1. Letter B markers are "
                "retained at three positions near the fan. Below, a pressure "
                "profile lies against an atmospheric pressure baseline, with "
                "over pressure at pressure reducer/fan output, over pressure "
                "at enclosure inlet, the pressure profile at the enclosure "
                "wall, over pressure at motor fan outlet, pressure at the "
                "enclosure exit and a low value at the valve input labelled "
                "Over pressure at valve input (less than 50 N/m² in both "
                "purge and pressurization states), keeping the printed "
                "less-than sign. A dashed line shows the pressure profile "
                "within the motor rotor/stator space, with marker A and the "
                "label Under pressure at motor fan inlet")


# ------------------------------------------------------------------ 19.3

@_reg
def fig_f1903():
    """Figure 19.3 - continuous flow of protective gas with pressure profile."""
    w, h = 680, 350
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Fan, air supply duct and enclosure.
    wire(o, [(45, 82), (86, 82)], 1.3)
    _tip(o, 86, 82)
    _fan(o, 100, 82, 14)
    wire(o, [(114, 82), (180, 82), (180, 120)], 1.4)
    o.append(T(100, 32, "Pressurizing fan", 7.0))
    o.append(T(100, 41, "(preferably in a", 7.0))
    o.append(T(100, 50, "non-hazardous area)", 7.0))
    wire(o, [(100, 55), (100, 68)], 0.7)
    o.append(T(60, 112, "Air supply duct", 7.0))
    wire(o, [(70, 106), (82, 86)], 0.7)
    o.append(_rect(180, 100, 240, 75, fill=PAPER, sw=1.3))
    o.append(T(300, 140, "Enclosure", 7.8))
    for ya in (118, 150):
        wire(o, [(210, ya), (250, ya)], 0.9)
        _tip(o, 250, ya)

    # Pressure monitors and flow monitor.
    _monitor(o, 250, 80, 11, 100)
    _monitor(o, 350, 80, 11, 100)
    o.append(T(300, 28, "Pressure monitor", 7.2))
    o.append(T(300, 37, "(alternative positions)", 7.2))
    wire(o, [(285, 42), (255, 68)], 0.7)
    wire(o, [(315, 42), (345, 68)], 0.7)
    _monitor(o, 445, 145, 10)
    wire(o, [(420, 145), (435, 145)], 1.1)
    o.append(T(480, 160, "Flow monitor", 7.0))
    wire(o, [(455, 150), (478, 158)], 0.7)

    # Outlet line with restrictor, spark barrier and purge shut-off valve.
    wire(o, [(420, 115), (620, 115)], 1.4)
    _tip(o, 620, 115)
    _restrictor(o, 470, 115)
    _barrier(o, 520, 115)
    _valve(o, 570, 115, 7)
    o.append(T(470, 98, "Flow restrictor", 7.0))
    wire(o, [(470, 103), (470, 107)], 0.7)
    o.append(T(520, 76, "Spark and particle", 7.0))
    o.append(T(520, 85, "barrier (Note 1)", 7.0))
    wire(o, [(520, 90), (520, 104)], 0.7)
    o.append(T(585, 90, "Purge shut off", 7.0))
    o.append(T(585, 99, "valve (Note 2)", 7.0))
    wire(o, [(570, 104), (570, 108)], 0.7)

    # Pressure profile, alternative purge profile and dashed guides.
    wire(o, [(45, 285), (630, 285)], 1.1)
    for x, y0, y1 in ((100, 96, 304), (180, 175, 270), (470, 125, 278),
                      (520, 125, 282), (570, 125, 290)):
        _guide(o, x, y0, y1)
    _profile(o, [(45, 285), (90, 304), (120, 285), (150, 255), (180, 270),
                 (240, 258), (400, 268), (460, 278), (510, 282),
                 (570, 290), (630, 285)])
    o.append(_poly([(180, 240), (240, 232), (400, 240), (460, 250)],
                   fill="none", sw=1.0, dash="5 4"))
    for px, py in ((90, 304), (150, 255), (240, 258), (400, 268),
                   (460, 278), (570, 290)):
        _dot(o, px, py, 1.8)
    o.append(T(300, 210, "Alternative profile during purging", 7.0))
    o.append(T(90, 316, "Under pressure at", 7.0))
    o.append(T(90, 325, "fan inlet", 7.0))
    wire(o, [(90, 310), (90, 304)], 0.7)
    o.append(T(145, 238, "Overpressure at", 7.0))
    o.append(T(145, 247, "fan delivery", 7.0))
    wire(o, [(155, 252), (150, 255)], 0.7)
    o.append(T(285, 244, "Overpressure at", 7.0))
    o.append(T(285, 253, "enclosure inlet", 7.0))
    wire(o, [(275, 258), (240, 258)], 0.7)
    o.append(T(365, 244, "Overpressure at", 7.0))
    o.append(T(365, 253, "enclosure output", 7.0))
    wire(o, [(380, 258), (400, 268)], 0.7)
    o.append(T(430, 300, "Over pressure at", 7.0, anchor="end"))
    o.append(T(430, 309, "restrictor inlet", 7.0, anchor="end"))
    wire(o, [(424, 296), (460, 278)], 0.7)
    o.append(TL(660, 300, "Overpressure at spark arrester", 7.0, anchor="end"))
    o.append(TL(660, 309, "inlet/purge valve (must be", 7.0, anchor="end"))
    o.append(TL(660, 318, "<50 N/m² in both purge and", 7.0, anchor="end"))
    o.append(TL(660, 327, "continuous flow cases)", 7.0, anchor="end"))
    wire(o, [(570, 294), (580, 296)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 19.3")),
                "Hình 19.3 · Hệ thống điển hình để cấp áp có dòng liên tục "
                "của khí bảo vệ. Ghi chú: (1) Chỉ cần thiết khi được xác "
                "định trong văn bản. (2) Đường thoát thay thế chỉ cần thiết "
                "khi lưu lượng xả lớn hơn lưu lượng liên tục",
                "Figure 19.3 · Typical system for pressurization with "
                "continuous flow of protective gas. Notes: (1) Only "
                "necessary as defined in text. (2) Alternative exit route "
                "only necessary when purge flow is greater than continuous "
                "flow",
                "Quạt cấp áp, tốt nhất đặt trong khu vực không nguy hiểm, "
                "hút khí qua ống dẫn vào vỏ. Trên vỏ có hai thiết bị giám "
                "sát áp suất ở các vị trí thay thế và một thiết bị giám sát "
                "lưu lượng. Đường ra khỏi vỏ lần lượt qua bộ hạn lưu dòng, "
                "rào cản tia lửa và hạt (Note 1) rồi tới van đóng xả (Note 2). "
                "Bên dưới là đường biểu đồ áp suất gồm hụt áp ở cửa vào quạt, "
                "quá áp ở đầu ra quạt, quá áp ở cửa vào và cửa ra vỏ, đường "
                "nét đứt là biểu đồ thay thế trong lúc xả, quá áp ở đầu vào "
                "bộ hạn lưu và giá trị thấp tại đầu vào rào cản tia lửa hoặc "
                "van xả với nhãn giữ nguyên dấu nhỏ hơn in là less than "
                "50 N/m² trong cả hai trường hợp xả và dòng liên tục, dù văn "
                "bản yêu cầu áp suất không được thấp hơn 50 N/m²",
                "A pressurizing fan, preferably in a non-hazardous area, "
                "draws air through an air supply duct into the enclosure. Two "
                "pressure monitors at alternative positions and a flow "
                "monitor sit on the enclosure. The outlet line passes through "
                "a flow restrictor, a spark and particle barrier (Note 1) and "
                "a purge shut off valve (Note 2). Below, the pressure profile "
                "shows under pressure at fan inlet, overpressure at fan "
                "delivery, overpressure at enclosure inlet and output, a "
                "dashed alternative profile during purging, over pressure at "
                "restrictor inlet and a low value at the spark arrester "
                "inlet/purge valve with the printed less-than sign at "
                "50 N/m² in both purge and continuous flow cases, retained "
                "although the prose requires the pressure not to fall below "
                "50 N/m²")


# ------------------------------------------------------------------ 19.4

@_reg
def fig_f1904():
    """Figure 19.4 - example of dilution area."""
    w, h = 680, 250
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Enclosure, air inlet and air outlet.
    o.append(_rect(200, 70, 280, 130, fill=PAPER, sw=1.3))
    o.append(T(340, 215, "Pressurized", 7.4))
    o.append(T(340, 224, "enclosure", 7.4))
    wire(o, [(600, 175), (480, 175)], 1.4)
    _tip(o, 480, 175)
    o.append(T(625, 171, "Air", 7.2, anchor="start"))
    o.append(T(625, 180, "inlet", 7.2, anchor="start"))
    wire(o, [(200, 95), (100, 95)], 1.4)
    _tip(o, 100, 95)
    o.append(T(80, 91, "Air", 7.2, anchor="end"))
    o.append(T(80, 100, "outlet", 7.2, anchor="end"))

    # Flammable material piping and the leak point.
    wire(o, [(600, 140), (350, 140)], 1.4)
    _tip(o, 350, 140)
    o.append(T(625, 132, "Flammable", 7.0, anchor="start"))
    o.append(T(625, 141, "material", 7.0, anchor="start"))
    o.append(T(625, 150, "inlet piping", 7.0, anchor="start"))
    wire(o, [(340, 140), (340, 55)], 1.4)
    _tip(o, 340, 55)
    o.append(T(340, 28, "Flammable", 7.0))
    o.append(T(340, 37, "material", 7.0))
    o.append(T(340, 46, "outlet piping", 7.0))
    o.append(_circle(340, 140, 10, fill=PAPER, sw=1.3))
    o.append(T(510, 62, "Leak of flammable", 7.0, anchor="start"))
    o.append(T(510, 71, "material", 7.0, anchor="start"))
    wire(o, [(505, 74), (350, 132)], 0.7)

    # Dilution area around the release, with airflow arrows.
    ell = [(330 + 38 * math.cos(2 * math.pi * i / 36.0),
            140 + 30 * math.sin(2 * math.pi * i / 36.0)) for i in range(36)]
    o.append(_poly(ell, fill="none", sw=1.1, dash="4 3"))
    wire(o, [(440, 185), (390, 185)], 0.9)
    _tip(o, 390, 185, "left")
    wire(o, [(410, 85), (360, 85)], 0.9)
    _tip(o, 360, 85, "left")
    o.append(T(190, 122, "Dilution area where mixture", 7.0, anchor="end"))
    o.append(T(190, 131, "is not below 25% LEL in", 7.0, anchor="end"))
    o.append(T(190, 140, "normal minimum flow", 7.0, anchor="end"))
    o.append(T(190, 149, "circumstances", 7.0, anchor="end"))
    wire(o, [(192, 135), (295, 140)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 19.4")),
                "Hình 19.4 · Ví dụ về vùng pha loãng",
                "Figure 19.4 · Example of dilution area",
                "Mặt cắt đơn giản của vỏ được cấp áp có cửa vào khí ở phía "
                "dưới bên phải và cửa ra khí ở phía trên bên trái. Ống dẫn "
                "vật liệu dễ cháy đi vào từ bên phải tới điểm rò rỉ ở giữa "
                "vỏ, và một ống dẫn dẫn vật liệu đó ra phía trên. Vùng pha "
                "loãng được vẽ bằng đường nét đứt bao quanh điểm rò rỉ, với "
                "nhãn Dilution area where mixture is not below 25% LEL in "
                "normal minimum flow circumstances. Các mũi tên bên trong vỏ "
                "cho thấy chiều của dòng khí pha loãng",
                "A simplified section of a pressurized enclosure with an air "
                "inlet at the lower right and an air outlet at the upper "
                "left. Flammable material inlet piping enters from the right "
                "to a leak point at the centre, and flammable material outlet "
                "piping carries it upward. The dilution area is drawn as a "
                "dashed outline around the release, labelled Dilution area "
                "where mixture is not below 25% LEL in normal minimum flow "
                "circumstances. Arrows inside the enclosure show the direction "
                "of the diluting airflow")
