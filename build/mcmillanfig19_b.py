# -*- coding: utf-8 -*-
"""Vector redraws of Figures 19.5-19.8 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 19 "Installation of pressurized
apparatus and other uses of the pressurization technique".

The four drawings are simplified vector redraws of the rendered pages
p578, p583 and p585. Fig. 19.5 is the pressurization control system with its
process line/vessel, cell enclosure, protective-gas exits, four PC switches,
FIC low-flow switch, alarm/trip logic, alarms, power supply and three-line
legend. Figs 19.6 and 19.7 are the one-part and two-part analyser-house plans
with every printed label and Note. Fig. 19.8 is the analyser-house electrical
installation with its sockets, switches, lights, buzzer and bulkhead. Printed
English caption wording and every printed Note are retained verbatim,
including the missing final full stop of Fig. 19.8 and the unpunctuated
"e.g flameproof" of its third Note. Every callable returns the standard
five-tuple through ``mcmillanfig19_common._fig()`` and is registered in
``FIGS`` via ``@_reg``.
"""
from mcmillanfig19_common import (INK, PAPER, T, IT, _circle, _defs, _fig,
                                  _line, _path, _poly, _rect, esc, make_registry,
                                  svg, wire)

FIGS, _reg = make_registry()


# ------------------------------------------------------------------ helpers

def _tip(o, x, y, direction, size=3.2):
    """Small filled arrowhead pointing up / down / left / right."""
    s = size
    if direction == "up":
        pts = [(x - s, y + s), (x + s, y + s), (x, y - s)]
    elif direction == "down":
        pts = [(x - s, y - s), (x + s, y - s), (x, y + s)]
    elif direction == "left":
        pts = [(x + s, y - s), (x + s, y + s), (x - s, y)]
    else:
        pts = [(x - s, y - s), (x - s, y + s), (x + s, y)]
    o.append(_poly(pts, fill=INK, sw=0, close=True))


def _valve(o, x, y, horizontal=True):
    """Bow-tie valve symbol on a horizontal or a vertical pipe."""
    if horizontal:
        a = [(x - 6, y - 5), (x - 6, y + 5), (x, y)]
        b = [(x + 6, y - 5), (x + 6, y + 5), (x, y)]
    else:
        a = [(x - 5, y - 6), (x + 5, y - 6), (x, y)]
        b = [(x - 5, y + 6), (x + 5, y + 6), (x, y)]
    o.append(_poly(a, fill=PAPER, sw=1.0, close=True))
    o.append(_poly(b, fill=PAPER, sw=1.0, close=True))


def _restrictor(o, x, y):
    """Curved exit-air flow restrictor."""
    o.append(_path("M %s,%s Q %s,%s %s,%s"
                   % (x - 6, y - 11, x + 3, y, x - 6, y + 11), sw=1.1))
    o.append(_path("M %s,%s Q %s,%s %s,%s"
                   % (x + 6, y - 11, x - 3, y, x + 6, y + 11), sw=1.1))


def _dashpoly(o, pts, sw=0.85):
    o.append(_poly(pts, fill="none", sw=sw, dash="5 4"))


def _pc(o, cx, cy, tag, side="right"):
    """Pressure-switch bubble: PC circle with a Hi / Lo tag."""
    o.append(_circle(cx, cy, 11, fill=PAPER, sw=1.1))
    o.append(T(cx, cy + 2.6, "PC", 7.0))
    tx = cx + 19 if side == "right" else cx - 19
    o.append(T(tx, cy + 2.6, tag, 7.0, anchor="end" if side == "left" else "start"))


def _fic(o, cx, cy, tag="Lo"):
    o.append(_circle(cx, cy, 12, fill=PAPER, sw=1.1))
    o.append(T(cx, cy + 2.4, "FIC", 6.8))
    o.append(T(cx + 20, cy + 2.4, tag, 7.0))


def _alarm(o, cx, cy, label1, label2, double=False, left=False):
    if double:
        o.append(_circle(cx, cy, 16, fill=PAPER, sw=0.9))
    o.append(_circle(cx, cy, 12, fill=PAPER, sw=1.1))
    o.append(T(cx, cy + 2.8, "A", 8.0))
    tx = cx - 24 if left else cx + 19
    an = "end" if left else "start"
    o.append(T(tx, cy - 2, label1, 7.0, anchor=an))
    o.append(T(tx, cy + 7, label2, 7.0, anchor=an))


def _sine_circle(o, cx, cy, r=12):
    o.append(_circle(cx, cy, r, fill=PAPER, sw=1.1))
    pts = []
    for i in range(29):
        t = i / 28.0
        pts.append((cx - r * 0.62 + t * r * 1.24,
                    cy - __import__("math").sin(t * 2 * __import__("math").pi) * r * 0.38))
    wire(o, pts, 1.0)


def _socket(o, x, y, w=13, h=13):
    """One domestic socket: a rectangular body with a rounded top."""
    d = ("M %s,%s L %s,%s A %s,%s 0 0 1 %s,%s L %s,%s Z"
         % (x - w / 2.0, y + h / 2.0, x - w / 2.0, y - h / 2.0 + 4,
            w / 2.0, 5.0, x + w / 2.0, y - h / 2.0 + 4,
            x + w / 2.0, y + h / 2.0))
    o.append(_path(d, fill=PAPER, sw=0.9))


def _lamp(o, x, y):
    d = ("M %s,%s L %s,%s A 10,10 0 0 0 %s,%s L %s,%s Z"
         % (x - 10, y - 5, x - 10, y + 5, x + 10, y + 5, x + 10, y - 5))
    o.append(_path(d, fill=PAPER, sw=1.0))


def _horn(o, x, y):
    o.append(_poly([(x - 10, y + 8), (x - 10, y - 8), (x + 1, y - 4),
                    (x + 1, y + 4)], fill=PAPER, sw=1.0, close=True))
    o.append(_path("M %s,%s A 6,6 0 0 1 %s,%s" % (x + 1, y - 4, x + 1, y + 4),
                   sw=1.0))


def _notch_wall(o, pts):
    wire(o, pts, 1.2)


# ------------------------------------------------------------------ captions

_CAP1905_EN = (
    "Figure 19.5 · Typical pressurization control system. Notes: (1) The "
    "control unit should be mounted in a non-hazardous area or suitable for "
    "potentially explosive atmospheres (e.g., flameproof). (2) All electrical "
    "switches and electrically operated valves to be suitable for hazardous "
    "areas (e.g., flameproof or intrinsically safe).")
_CAP1905_VI = (
    "Hình 19.5 · Hệ thống điều khiển cấp áp điển hình. Ghi chú: (1) Bộ điều "
    "khiển phải được lắp đặt ở khu vực không nguy hiểm hoặc phù hợp với môi "
    "trường có khả năng gây nổ (ví dụ: chống cháy nổ). (2) Tất cả công tắc "
    "điện và van điều khiển bằng điện phải phù hợp cho các khu vực nguy hiểm "
    "(ví dụ: chống cháy nổ hoặc an toàn nội tại).")

_CAP1906_EN = "Figure 19.6 · One-part analyser house"
_CAP1906_VI = "Hình 19.6 · Nhà phân tích một phần"

_CAP1907_EN = (
    "Figure 19.7 · Two-part analyser house. Notes: (1) This door must be "
    "gastight and secured closed so that normal access is not possible. (2) "
    "Wiring and sensing devices must be otherwise protected (e.g., flameproof) "
    "if they enter the dilution area. If this is the case, pressurization is "
    "not necessary in this part of the house unless personnel require access. "
    "(3) The pressure in this part of the house must always be higher by "
    "50 N/m² than that of the other part")
_CAP1907_VI = (
    "Hình 19.7 · Nhà phân tích hai phần. Ghi chú: (1) Cửa này phải kín khí và "
    "được giữ đóng chắc chắn để không thể vào một cách bình thường. (2) Dây "
    "dẫn và thiết bị cảm biến phải được bảo vệ bằng cách khác (ví dụ: chống "
    "cháy nổ) nếu chúng đi vào vùng pha loãng. Khi đó không cần cấp áp cho "
    "phần này của nhà trừ khi nhân viên cần vào. (3) Áp suất trong phần này "
    "của nhà phải luôn cao hơn 50 N/m² so với phần kia")

_CAP1908_EN = (
    "Figure 19.8 · Typical analyser house electrical installation. Notes: "
    "(1) The emergency light must remain on when pressurization fails and "
    "when main electrical supplies fail. It must be fed from a separate "
    "supply and explosion protected (e.g., flameproof). (2) Pressure and flow "
    "switches must be explosion protected (e.g., flameproof or intrinsically "
    "safe). (3) Alarm buzzer must be explosion protected (e.g flameproof or "
    "intrinsically safe)")
_CAP1908_VI = (
    "Hình 19.8 · Lắp đặt điện điển hình trong nhà phân tích. Ghi chú: (1) "
    "Đèn khẩn cấp phải tiếp tục sáng khi cấp áp bị hỏng và khi nguồn điện "
    "chính bị mất. Đèn phải được cấp từ nguồn riêng và được bảo vệ chống nổ "
    "(ví dụ: chống cháy nổ). (2) Công tắc áp suất và công tắc dòng chảy phải "
    "được bảo vệ chống nổ (ví dụ: chống cháy nổ hoặc an toàn nội tại). (3) "
    "Còi báo động phải được bảo vệ chống nổ (ví dụ chống cháy nổ hoặc an toàn "
    "nội tại)")


# ------------------------------------------------------------------ 19.5

@_reg
def fig_f1905():
    """Figure 19.5 - typical pressurization control system."""
    w, h = 680, 520
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Process line / vessel, its vertical label and the two vent arrows.
    wire(o, [(54, 210), (54, 440)], 1.3)
    for i, ch in enumerate("Process line or vessel"):
        o.append(T(41, 222 + i * 9, ch, 6.8))
    wire(o, [(54, 350), (160, 350)], 1.2)

    # Emergency valve and its label.
    _valve(o, 128, 350)
    o.append(T(70, 319, "Emergency", 7.0, anchor="start"))
    o.append(T(70, 328, "valve", 7.0, anchor="start"))
    wire(o, [(112, 330), (124, 344)], 0.7)

    # Overpressure release branch to containment.
    wire(o, [(88, 350), (88, 430)], 1.1)
    _valve(o, 88, 397, horizontal=False)
    _tip(o, 88, 440, "down")
    o.append(T(16, 452, "Overpressure release valve", 7.0, anchor="start"))
    o.append(T(16, 461, "To appropriate", 7.0, anchor="start"))
    o.append(T(16, 470, "containment system", 7.0, anchor="start"))

    # Pressurized enclosure and the internal cell box.
    o.append(_rect(120, 260, 250, 150, fill=PAPER, sw=1.2))
    o.append(_rect(160, 300, 170, 60, fill=PAPER, sw=1.1))
    o.append(T(245, 318, "Cell or similar", 7.2))
    o.append(T(245, 329, "device (source", 7.2))
    o.append(T(245, 340, "of internal release)", 7.2))

    # Protective gas inlet and its overpressure relief.
    wire(o, [(250, 448), (250, 412)], 1.2)
    _tip(o, 250, 411, "up")
    o.append(T(250, 464, "Protective gas", 7.0))
    wire(o, [(350, 410), (350, 452)], 1.1)
    _valve(o, 350, 431, horizontal=False)
    _tip(o, 350, 457, "down")
    o.append(T(378, 433, "Protective gas", 7.0, anchor="start"))
    o.append(T(378, 442, "overpressure", 7.0, anchor="start"))
    o.append(T(378, 451, "release valve", 7.0, anchor="start"))

    # Two exit routes: purge valve and flow restrictor.
    wire(o, [(220, 260), (220, 205)], 1.2)
    _valve(o, 220, 227, horizontal=False)
    _tip(o, 220, 204, "up")
    o.append(T(112, 242, "Exit air", 7.0, anchor="start"))
    o.append(T(112, 251, "purge valve", 7.0, anchor="start"))
    wire(o, [(166, 246), (214, 229)], 0.7)

    wire(o, [(280, 260), (280, 190)], 1.2)
    _restrictor(o, 280, 214)
    _tip(o, 280, 189, "up")
    o.append(T(110, 168, "Exit air flow", 7.0, anchor="start"))
    o.append(T(110, 177, "restrictor", 7.0, anchor="start"))
    wire(o, [(172, 178), (268, 208)], 0.7)

    # Protective-gas header with its two alternative PC positions.
    wire(o, [(330, 260), (330, 70)], 1.2)
    wire(o, [(330, 95), (355, 95)], 1.0)
    _pc(o, 366, 95, "Hi")
    wire(o, [(330, 133), (355, 133)], 1.0)
    _pc(o, 366, 133, "Lo")
    o.append(T(262, 58, "Protective gas", 7.0, anchor="start"))
    o.append(T(262, 67, "to vent system", 7.0, anchor="start"))
    wire(o, [(330, 108), (330, 48)], 1.1)
    _tip(o, 330, 47, "up")

    # Process-gas vent header with its two alternative PC positions.
    wire(o, [(470, 260), (470, 110)], 1.2)
    wire(o, [(470, 145), (449, 145)], 1.0)
    _pc(o, 438, 145, "Hi", side="left")
    wire(o, [(470, 183), (449, 183)], 1.0)
    _pc(o, 438, 183, "Lo", side="left")
    o.append(T(470, 38, "Process gas to", 7.0))
    o.append(T(470, 47, "vent or drain system", 7.0))
    wire(o, [(470, 110), (470, 56)], 1.1)
    _tip(o, 470, 55, "up")

    # FIC low-flow switch on the exit duct.
    wire(o, [(280, 225), (470, 225)], 1.1)
    _fic(o, 320, 225, "Lo")

    # Door / cover switch on the enclosure wall.
    o.append(_rect(360, 322, 7, 16, fill=PAPER, sw=1.0))
    o.append(_circle(364, 330, 3, fill=PAPER, sw=0.9))
    wire(o, [(367, 326), (378, 320)], 1.0)
    o.append(T(380, 310, "Door or cover", 7.0, anchor="start"))
    o.append(T(380, 319, "switch", 7.0, anchor="start"))

    # Electrical supplies entering the enclosure.
    _dashpoly(o, [(515, 394), (466, 394), (370, 394)])
    _tip(o, 371, 394, "left")
    o.append(T(392, 386, "Electrical supplies, etc.", 7.0, anchor="start"))

    # Alarm / timing / trip logic box with its (Note 1) marker.
    o.append(_rect(515, 150, 90, 180, fill=PAPER, sw=1.2))
    o.append(T(560, 141, "(Note 1)", 7.0))
    for i, s in enumerate(("Alarm", "timing", "and", "trip", "logic")):
        o.append(T(560, 180 + i * 22, s, 7.6))

    # Dashed instrument and switch signal runs into the logic box.
    _dashpoly(o, [(377, 95), (500, 95), (500, 165), (515, 165)])
    _dashpoly(o, [(377, 133), (505, 133), (505, 185), (515, 185)])
    _dashpoly(o, [(427, 145), (511, 145), (511, 205), (515, 205)])
    _dashpoly(o, [(427, 183), (512, 183), (512, 225), (515, 225)])
    _dashpoly(o, [(332, 225), (515, 225)])
    _dashpoly(o, [(128, 350), (128, 372), (490, 372), (490, 292), (515, 292)])
    _dashpoly(o, [(370, 330), (480, 330), (480, 270), (515, 270)])

    # Alarms and power supply.
    o.append(_line(605, 180, 625, 180, sw=0.9, dash="5 4"))
    _tip(o, 625, 180, "right")
    _alarm(o, 640, 180, "Local", "alarm")
    o.append(_line(605, 225, 624, 225, sw=0.9, dash="5 4"))
    _tip(o, 624, 225, "right")
    _alarm(o, 640, 225, "Main", "alarm", double=True)
    o.append(_line(611, 300, 605, 300, sw=0.9, dash="5 4"))
    _tip(o, 606, 300, "left")
    _sine_circle(o, 624, 300, 12)
    o.append(T(642, 296, "Power", 7.0, anchor="start"))
    o.append(T(642, 305, "supply", 7.0, anchor="start"))

    # Three-line legend, with the instrument identifiers italicised.
    o.append(IT(120, 486, "PC(Hi)", 7.0))
    o.append(T(140, 486, "= High pressure switch (alternative positions shown)",
               7.0, anchor="start"))
    o.append(IT(120, 497, "PC(Lo)", 7.0))
    o.append(T(140, 497, "= Low pressure switch (alternative positions shown)",
               7.0, anchor="start"))
    o.append(IT(120, 508, "FIC(Lo)", 7.0))
    o.append(T(140, 508, "= Low flow switch", 7.0, anchor="start"))

    return _fig(svg(w, h, "".join(o), esc("Figure 19.5")),
                _CAP1905_VI, _CAP1905_EN,
                "Sơ đồ hệ thống điều khiển cấp áp điển hình. Ở bên trái là "
                "đường ống hoặc bình chứa quá trình thẳng đứng, có van xả "
                "quá áp dẫn tới hệ thống chứa phù hợp và van khẩn cấp trên "
                "đường dẫn vào buồng. Buồng cấp áp chứa hộp 'Cell or similar "
                "device (source of internal release)'. Từ đỉnh buồng có hai "
                "đường ra: van xả purge và bộ hạn lưu dòng dẫn tới hệ thống "
                "thông gió khí bảo vệ; một đường dẫn khí quá trình lên trên "
                "cùng tới hệ thống thông gió hoặc thoát nước. Bốn vòng tròn "
                "PC mang nhãn Hi và Lo ở các vị trí thay thế, một vòng FIC "
                "mang nhãn Lo trên ống dẫn dòng. Công tắc cửa hoặc nắp nối "
                "bằng nét đứt tới hộp 'Alarm timing and trip logic' mang "
                "(Note 1); các nguồn điện 'Electrical supplies, etc.' và "
                "'Power supply' cũng nối vào hộp này. Hai còi báo động tròn "
                "A là Local alarm và Main alarm. Chú giải ba dòng: PC(Hi) = "
                "High pressure switch (alternative positions shown); PC(Lo) "
                "= Low pressure switch (alternative positions shown); FIC(Lo) "
                "= Low flow switch",
                "Pressurization control system schematic. A vertical process "
                "line or vessel at the left has an overpressure release valve "
                "to an appropriate containment system and an emergency valve "
                "on the feed to the enclosure. The pressurized enclosure "
                "holds a box labelled 'Cell or similar device (source of "
                "internal release)'. Two exits leave its top: an exit air "
                "purge valve and an exit air flow restrictor leading to the "
                "protective-gas vent system, while a process-gas header leads "
                "up to the vent or drain system. Four PC circles tagged Hi and "
                "Lo mark alternative switch positions and one FIC circle "
                "tagged Lo sits on the flow line. A door or cover switch, the "
                "electrical supplies and a power-supply sine-wave circle are "
                "linked by dashed lines to the alarm timing and trip logic "
                "box marked (Note 1), which drives a local alarm and a main "
                "alarm, both drawn as circled A symbols. The three-line legend "
                "reads PC(Hi) = High pressure switch (alternative positions "
                "shown), PC(Lo) = Low pressure switch (alternative positions "
                "shown) and FIC(Lo) = Low flow switch")


# ------------------------------------------------------------------ 19.6

@_reg
def fig_f1906():
    """Figure 19.6 - one-part analyser house."""
    w, h = 680, 330
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # House shell with air-inlet notch, air-outlet notch, door and exits.
    _notch_wall(o, [(110, 80), (520, 80), (520, 125), (560, 125),
                    (560, 145), (520, 145), (520, 205)])
    _notch_wall(o, [(520, 240), (520, 270), (150, 270), (150, 245),
                    (110, 245), (110, 225), (150, 225), (150, 80)])
    # Door swing and its hinge dot.
    wire(o, [(520, 205), (488, 230)], 1.1)
    o.append(_circle(520, 240, 2.0, fill=INK, sw=0))
    o.append(_path("M 520,205 A 36,36 0 0 0 488,230", sw=0.8, dash="3 3"))
    # Emergency exit aperture in the bottom wall.
    o.append(_rect(190, 270, 52, 8, fill=PAPER, sw=1.0))

    # Kerb / bench boundary and the dilution area.
    o.append(_line(150, 165, 520, 165, sw=1.0, dash="6 4"))
    o.append(_rect(210, 95, 150, 75, fill=PAPER, sw=1.0, dash="5 4"))
    o.append(_rect(225, 120, 120, 40, fill=PAPER, sw=1.1))

    # Sample piping entering through the top wall.
    for px in (255, 315):
        wire(o, [(px, 72), (px, 120)], 1.1)
        o.append(_rect(px - 4, 76, 8, 7, fill=PAPER, sw=0.9))
        _tip(o, px, 113, "down", 2.6)

    # Sample line from the left outside, with a wavy break mark.
    wire(o, [(62, 150), (210, 150), (210, 143), (225, 143)], 1.0)
    wire(o, [(62, 154), (206, 154), (206, 147)], 0.9)
    wire(o, [(58, 142), (66, 150), (58, 158)], 1.0)

    # Flow arrows at the two vents.
    wire(o, [(524, 135), (556, 135)], 1.0)
    _tip(o, 556, 135, "right", 2.8)
    wire(o, [(114, 235), (146, 235)], 1.0)
    _tip(o, 146, 235, "right", 2.8)

    # Printed labels and their leaders.
    o.append(T(280, 40, "Sample piping", 7.2))
    o.append(T(280, 49, "(all welded joints as", 7.2))
    o.append(T(280, 58, "far as possible)", 7.2))
    wire(o, [(265, 62), (257, 74)], 0.7)
    wire(o, [(310, 62), (315, 74)], 0.7)
    o.append(T(410, 104, "Dilution", 7.2, anchor="start"))
    o.append(T(410, 113, "area", 7.2, anchor="start"))
    wire(o, [(408, 110), (358, 108)], 0.7)
    o.append(T(438, 143, "Kerb or", 7.2, anchor="start"))
    o.append(T(438, 152, "bench", 7.2, anchor="start"))
    wire(o, [(436, 153), (370, 165)], 0.7)
    o.append(T(570, 131, "Air", 7.0))
    o.append(T(570, 140, "outlet", 7.0))
    o.append(T(88, 231, "Air", 7.0))
    o.append(T(88, 240, "inlet", 7.0))
    o.append(T(330, 207, "Personnel", 8.0))
    o.append(T(492, 250, "Door", 7.0, anchor="start"))
    o.append(T(216, 291, "Emergency", 7.0, anchor="start"))
    o.append(T(216, 300, "exit", 7.0, anchor="start"))

    return _fig(svg(w, h, "".join(o), esc("Figure 19.6")),
                _CAP1906_VI, _CAP1906_EN,
                "Mặt bằng nhà phân tích một phần. Vỏ nhà có cạnh trái và phải "
                "lõm để tạo cửa vào khí ở bên trái và cửa thoát khí ở bên "
                "phải, cánh cửa bản lề mở ở phía dưới bên phải và một lối "
                "thoát hiển nhỏ ở đáy bên trái. Đường nét đứt ngang ngăn "
                "vùng nhân sự bên dưới với vùng dilution bên trên; trong "
                "vùng dilution có bàn hoặc bệ kẻ ô chữ nhật và hai ống dẫn "
                "mẫu đi xuyên mái có ký hiệu mối hàn. Các nhãn in đầy đủ: "
                "Sample piping (all welded joints as far as possible), "
                "Dilution area, Kerb or bench, Air outlet, Air inlet, "
                "Personnel, Door và Emergency exit",
                "Plan of a one-part analyser house. The shell has notched left "
                "and right walls forming an air inlet and an air outlet, a "
                "hinged door near the lower right and a small emergency exit "
                "in the bottom wall. A dashed horizontal line separates the "
                "personnel zone below from the dilution area above, where a "
                "rectangular kerb or bench sits beneath two welded sample "
                "piping entries through the roof. Printed labels are Sample "
                "piping (all welded joints as far as possible), Dilution area, "
                "Kerb or bench, Air outlet, Air inlet, Personnel, Door and "
                "Emergency exit")


# ------------------------------------------------------------------ 19.7

@_reg
def fig_f1907():
    """Figure 19.7 - two-part analyser house."""
    w, h = 680, 400
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Outer shell: two air inlets on the left, two air outlets on the right,
    # a door (Note 1) above the solid wall and an unnumbered door below it.
    _notch_wall(o, [(110, 72), (560, 72), (560, 100), (600, 100),
                    (600, 120), (560, 120), (560, 170)])
    _notch_wall(o, [(560, 200), (560, 240), (600, 240), (600, 260),
                    (560, 260), (560, 300)])
    _notch_wall(o, [(560, 330), (560, 350), (150, 350), (150, 330),
                    (110, 330), (110, 310), (150, 310), (150, 140),
                    (110, 140), (110, 120), (150, 120), (150, 72)])
    # Door (Note 1) in the upper part and plain Door below.
    wire(o, [(560, 170), (528, 190)], 1.1)
    wire(o, [(560, 300), (530, 318)], 1.1)
    o.append(_circle(560, 200, 2.0, fill=INK, sw=0))
    o.append(_circle(560, 330, 2.0, fill=INK, sw=0))
    # Emergency exit in the bottom wall.
    o.append(_rect(190, 350, 56, 8, fill=PAPER, sw=1.0))

    # Solid wall between the two parts.
    wire(o, [(150, 200), (560, 200)], 1.4)
    o.append(T(190, 193, "Solid wall", 7.2, anchor="start"))

    # Cell / element enclosure in the upper part.
    o.append(_rect(250, 110, 100, 50, fill=PAPER, sw=1.2))
    for px in (275, 325):
        wire(o, [(px, 68), (px, 110)], 1.1)
        o.append(_rect(px - 4, 72, 8, 7, fill=PAPER, sw=0.9))
        _tip(o, px, 103, "down", 2.5)
    # Wiring and sensing run down through the solid wall.
    for px in (280, 320):
        wire(o, [(px, 160), (px, 235)], 1.0)
    o.append(_rect(250, 235, 100, 45, fill=PAPER, sw=1.2))

    # Air-flow arrows at the four vents.
    wire(o, [(604, 110), (566, 110)], 1.0)
    _tip(o, 567, 110, "left", 2.6)
    wire(o, [(604, 250), (566, 250)], 1.0)
    _tip(o, 567, 250, "left", 2.6)
    wire(o, [(114, 130), (146, 130)], 1.0)
    _tip(o, 146, 130, "right", 2.6)
    wire(o, [(114, 320), (146, 320)], 1.0)
    _tip(o, 146, 320, "right", 2.6)

    # Printed labels, with leaders to the relevant components.
    o.append(T(272, 28, "Sample", 7.2))
    o.append(T(272, 37, "piping", 7.2))
    wire(o, [(276, 40), (275, 68)], 0.7)
    o.append(T(104, 48, "Measuring", 7.2, anchor="start"))
    o.append(T(104, 57, "cell/elements", 7.2, anchor="start"))
    o.append(T(104, 66, "(Note 2)", 7.2, anchor="start"))
    wire(o, [(196, 62), (254, 125)], 0.7)
    o.append(T(420, 48, "Wiring to sensing/measuring", 7.2, anchor="start"))
    o.append(T(420, 57, "devices (Note 2)", 7.2, anchor="start"))
    wire(o, [(500, 60), (322, 178)], 0.7)
    o.append(T(372, 118, "Cell/element", 7.0, anchor="start"))
    o.append(T(372, 127, "enclosure", 7.0, anchor="start"))
    o.append(T(372, 136, "(Note 3)", 7.0, anchor="start"))
    o.append(T(418, 180, "Door (Note 1)", 7.0, anchor="start"))
    o.append(T(300, 295, "Measuring", 7.2))
    o.append(T(300, 304, "instruments", 7.2))
    o.append(T(300, 326, "Main enclosure", 7.2))
    o.append(T(300, 335, "(Note 3)", 7.2))
    o.append(T(612, 106, "Air", 7.0, anchor="start"))
    o.append(T(612, 115, "outlet", 7.0, anchor="start"))
    o.append(T(612, 246, "Air", 7.0, anchor="start"))
    o.append(T(612, 255, "outlet", 7.0, anchor="start"))
    o.append(T(72, 126, "Air", 7.0, anchor="start"))
    o.append(T(72, 135, "inlet", 7.0, anchor="start"))
    o.append(T(72, 316, "Air", 7.0, anchor="start"))
    o.append(T(72, 325, "inlet", 7.0, anchor="start"))
    o.append(T(568, 308, "Door", 7.0, anchor="start"))
    o.append(T(152, 368, "Emergency", 7.0, anchor="start"))
    o.append(T(152, 377, "exit", 7.0, anchor="start"))

    return _fig(svg(w, h, "".join(o), esc("Figure 19.7")),
                _CAP1907_VI, _CAP1907_EN,
                "Mặt bằng nhà phân tích hai phần với vách đặc ngăn giữa "
                "phần chứa nguồn phát và phần thiết bị chính. Phần trên có "
                "hộp Cell/element enclosure (Note 3), hai ống dẫn mẫu xuyên "
                "mái, dây dẫn tới thiết bị cảm biến (Note 2), cửa Door (Note "
                "1), một cửa thoát khí ở bên phải và một cửa vào khí ở bên "
                "trái. Vách ngang được nhãn Solid wall. Phần dưới là Main "
                "enclosure (Note 3) chứa Measuring instruments, có cửa vào "
                "khí thứ hai, cửa thoát khí thứ hai, cửa Door không đánh số "
                "và lối thoát hiển. Các nhãn in được giữ nguyên gồm Measuring "
                "cell/elements (Note 2), Sample piping, Wiring to "
                "sensing/measuring devices (Note 2), Air inlet, Air outlet, "
                "Solid wall, Measuring instruments, Door (Note 1), Door, "
                "Emergency exit và Main enclosure (Note 3)",
                "Plan of a two-part analyser house divided by a solid wall "
                "between the source-of-release part above and the main "
                "enclosure below. The upper part holds a Cell/element "
                "enclosure (Note 3) fed by two sample piping entries, wiring "
                "to sensing/measuring devices (Note 2), a Door (Note 1), an "
                "air inlet on the left and an air outlet on the right. The "
                "solid wall is labelled, and the lower Main enclosure (Note "
                "3) holds the measuring instruments with a second air inlet, "
                "a second air outlet, an unnumbered Door and an emergency "
                "exit. Printed labels retained include Measuring "
                "cell/elements (Note 2), Sample piping, Wiring to "
                "sensing/measuring devices (Note 2), Air inlet (twice), Air "
                "outlet (twice), Solid wall, Measuring instruments, Door "
                "(Note 1), Door, Emergency exit and Main enclosure (Note 3)")


# ------------------------------------------------------------------ 19.8

@_reg
def fig_f1908():
    """Figure 19.8 - typical analyser house electrical installation."""
    w, h = 680, 420
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Conductors running in from the pressurization control unit.
    for px in (166, 176, 186, 194):
        wire(o, [(px, 28), (px, 344)], 1.0)
    o.append(T(58, 18, "To pressurization", 7.2, anchor="start"))
    o.append(T(58, 27, "control unit", 7.2, anchor="start"))

    # Analyser house shell with the jagged air-inlet opening at right.
    _notch_wall(o, [(200, 60), (540, 60), (540, 145), (570, 145),
                    (588, 160), (612, 160), (612, 175), (588, 190),
                    (570, 205), (540, 205), (540, 360), (200, 360)])
    # Electrical bulkhead: two dashed vertical lines just inside the wall.
    o.append(_line(210, 62, 210, 358, sw=1.0, dash="5 4"))
    o.append(_line(220, 62, 220, 358, sw=1.0, dash="5 4"))
    wire(o, [(200, 372), (196, 372), (196, 392)], 1.0)
    o.append(_circle(196, 396, 2.0, fill=INK, sw=0))
    for i, ww in enumerate((16, 10, 5)):
        yy = 400 + i * 4
        wire(o, [(196 - ww / 2.0, yy), (196 + ww / 2.0, yy)], 0.9)
    o.append(T(148, 382, "Earth", 7.0, anchor="start"))
    o.append(T(120, 402, "Electrical", 7.0, anchor="start"))
    o.append(T(120, 411, "bulkhead", 7.0, anchor="start"))

    # Start/stop button just outside the bulkhead.
    o.append(_rect(226, 74, 22, 20, fill=PAPER, sw=1.1))
    o.append(_circle(237, 84, 5, fill=INK, sw=0))
    wire(o, [(248, 80), (272, 52)], 0.7)
    o.append(T(280, 40, "Start/stop button", 7.2, anchor="start"))
    o.append(T(280, 49, "(outside but local to house)", 7.2, anchor="start"))

    # Main lighting and emergency light.
    o.append(_rect(330, 80, 220, 12, fill=PAPER, sw=1.0))
    wire(o, [(330, 86), (270, 86), (270, 104)], 1.0)
    _lamp(o, 270, 112)
    wire(o, [(270, 104), (270, 107)], 1.0)
    o.append(T(430, 112, "Main lighting", 7.2))
    wire(o, [(282, 118), (304, 136)], 0.7)
    o.append(T(306, 140, "Emergency light (note 1)", 7.2, anchor="start"))

    # Flow switch / pressure switch assembly.
    o.append(_rect(242, 148, 22, 34, fill=PAPER, sw=1.1))
    wire(o, [(253, 148), (253, 86)], 1.0)
    wire(o, [(264, 165), (272, 165)], 1.0)
    wire(o, [(264, 165), (264, 182), (200, 182)], 1.0)
    wire(o, [(302, 158), (268, 158)], 0.7)
    o.append(T(306, 158, "Flow switch (Note 2)", 7.2, anchor="start"))
    o.append(T(306, 167, "and pressure switch", 7.2, anchor="start"))

    # Domestic consumer unit and the two socket rows.
    o.append(_rect(230, 245, 52, 48, fill=PAPER, sw=1.2))
    wire(o, [(282, 269), (300, 269)], 1.0)
    wire(o, [(300, 269), (300, 250), (312, 250)], 0.8)
    wire(o, [(256, 245), (256, 86)], 1.0)
    wire(o, [(230, 293), (230, 360)], 1.0)
    o.append(T(300, 236, "Domestic consumer unit", 7.2, anchor="start"))
    for i in range(6):
        _socket(o, 318 + i * 28, 269, 13, 14)
    wire(o, [(312, 269), (311, 269)], 1.0)
    o.append(T(385, 300, "240 V 13 A Sockets", 7.2))
    # 50 V TFR+ sockets: transformer circles then two small sockets.
    wire(o, [(256, 326), (290, 326)], 1.0)
    o.append(_circle(300, 326, 7, fill=PAPER, sw=1.0))
    o.append(_circle(314, 326, 7, fill=PAPER, sw=1.0))
    wire(o, [(321, 326), (334, 326)], 1.0)
    _socket(o, 344, 326, 12, 14)
    _socket(o, 368, 326, 12, 14)
    o.append(T(343, 351, "50 V TFR+ Sockets", 7.2))

    # Alarm buzzer below the bulkhead.
    _horn(o, 236, 344)
    wire(o, [(246, 344), (256, 344)], 1.0)
    wire(o, [(230, 344), (230, 360)], 1.0)
    wire(o, [(255, 348), (247, 345)], 0.7)
    o.append(T(262, 372, "Alarm", 7.0, anchor="start"))
    o.append(T(262, 381, "buzzer (note 3)", 7.0, anchor="start"))

    # Air inlet with optional heater, shown by the arrow in the right opening.
    wire(o, [(576, 208), (576, 158)], 1.1)
    _tip(o, 576, 156, "up", 3.0)
    o.append(T(580, 226, "Air inlet", 7.2, anchor="start"))
    o.append(T(580, 235, "with heater if", 7.2, anchor="start"))
    o.append(T(580, 244, "necessary", 7.2, anchor="start"))
    o.append(T(430, 386, "Analyser house", 7.2))

    return _fig(svg(w, h, "".join(o), esc("Figure 19.8")),
                _CAP1908_VI, _CAP1908_EN,
                "Sơ đồ lắp đặt điện điển hình trong nhà phân tích. Bên trái "
                "là vách điện với các dây dẫn từ bộ điều khiển cấp áp đi "
                "xuống tiếp đất. Trong nhà có nút Start/stop button (outside "
                "but local to house), đèn chính Main lighting, đèn khẩn cấp "
                "Emergency light (note 1), cụm Flow switch (Note 2) and "
                "pressure switch, tủ Domestic consumer unit, dãy ổ cắm "
                "240 V 13 A Sockets, dãy ổ cắm 50 V TFR+ Sockets có máy biến "
                "áp hai vòng tròn, và còi Alarm buzzer (note 3). Ở vách phải "
                "có lối vào Air inlet with heater if necessary với mũi tên "
                "hướng lên. Các chữ (note 1), (Note 2), (note 3) giữ nguyên "
                "kiểu viết hoa không nhất quán như bản in",
                "Analyser-house electrical installation drawing. Conductors "
                "from the pressurization control unit descend at the left "
                "beside an electrical bulkhead and an earth symbol. Inside "
                "the house are a Start/stop button (outside but local to "
                "house), Main lighting, an Emergency light (note 1), a Flow "
                "switch (Note 2) and pressure switch, a Domestic consumer "
                "unit, a row of 240 V 13 A Sockets, a row of 50 V TFR+ Sockets "
                "fed through two transformer circles, and an Alarm buzzer "
                "(note 3). Air inlet with heater if necessary enters through "
                "the jagged right-hand wall with an upward arrow. The "
                "inconsistent printed capitalization of (note 1), (Note 2) "
                "and (note 3) is preserved")
