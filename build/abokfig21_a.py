# -*- coding: utf-8 -*-
"""Vector figures 21-1 to 21-5 for ABOK Topic 21, Electrical Installations.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 262-266.  The printed drawings are reconstructed as clean SVG vector
art with bilingual VI/EN labels; no raster images are used.  Every callable
returns the standard five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREEN, GREY, INK, _arrow, _circle, _defs, _ellipse, _fig,
                  _f, _line, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f()
    return f


# The ampersand entity is assembled from its code point so this source keeps
# zero raw ampersands while the generated SVG stays XML-valid.
AMP = chr(38) + "amp;"


def esc(s):
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP)
    return s.replace(chr(1), AMP)


def T(x, y, s, size=7, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def BL(x, y, vi, en, fs=6.0, anchor="middle", gap=8.2):
    """Bilingual label: VI on the upper line, EN on the lower line."""
    return (T(x, y, vi, fs, anchor=anchor)
            + T(x, y + gap, en, fs, anchor=anchor, color=GREY))


def _conn(points, arrow=False, sw=1.0, color=INK, dash=""):
    d = "M" + " L".join("%s %s" % (_f(x), _f(y)) for x, y in points)
    da = (' stroke-dasharray="%s"' % dash) if dash else ""
    mk = ' marker-end="url(#a6)"' if arrow else ""
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s%s/>'
            % (d, color, sw, da, mk))


def _lbox(x, y, w, h, lines, fill="#eef3fb", fs=6.0, sw=1.0, stroke=INK):
    """A labelled box; each line is already VI or EN text."""
    o = [_rect(x, y, w, h, fill=fill, sw=sw, stroke=stroke)]
    n = len(lines)
    step = fs + 1.7
    top = y + h / 2.0 - (n - 1) * step / 2.0 + fs * 0.34
    for i, ln in enumerate(lines):
        col = GREY if (n == 2 and i == 1) else INK
        o.append(T(x + w / 2.0, top + i * step, ln, fs, color=col))
    return "".join(o)


def _finish(h, body, cap_vi, cap_en, aria_vi, aria_en):
    return _fig(svg(680, h, "".join(body), esc(aria_vi + " — " + aria_en)),
                cap_vi, cap_en, aria_vi, aria_en)


def _ground(x, y, w=12, color=INK):
    """Three-bar ground symbol hanging from a vertical lead."""
    o = [_line(x, y - 9, x, y, sw=1.1, color=color)]
    for i, k in enumerate((1.0, 0.66, 0.33)):
        yy = y + i * 3.2
        o.append(_line(x - w * k / 2.0, yy, x + w * k / 2.0, yy,
                       sw=1.1, color=color))
    return "".join(o)


def _triad(cx, cy, s=7, color=INK):
    """Three ground rods bonded in a triangle."""
    pts = [(cx, cy - s), (cx - s * 0.87, cy + s * 0.55),
           (cx + s * 0.87, cy + s * 0.55)]
    o = [_poly(pts, close=True, sw=1.0, color=color)]
    for px, py in pts:
        o.append(_line(px, py, px, py + 6, sw=1.0, color=color))
        o.append(_line(px - 3, py + 6, px + 3, py + 6, sw=1.0, color=color))
    return "".join(o)


def _zig(x0, y0, x1, y1, teeth=6, amp=4, color=INK):
    """A zig-zag winding or resistor between two points."""
    pts = [(x0, y0)]
    dx, dy = x1 - x0, y1 - y0
    L = max(1.0, (dx * dx + dy * dy) ** 0.5)
    for i in range(1, teeth):
        t = i / float(teeth)
        side = amp * (1 if i % 2 else -1)
        pts.append((x0 + dx * t - dy / L * side,
                    y0 + dy * t + dx / L * side))
    pts.append((x1, y1))
    return _poly(pts, sw=1.1, color=color)


def _coil(x, y0, y1, turns=3, w=5, color=INK):
    """A short vertical inductor drawn with stacked arcs."""
    step = (y1 - y0 - 6) / float(turns)
    o = [_line(x, y0, x, y0 + 3, sw=1.1, color=color)]
    for i in range(turns):
        cy = y0 + 3 + step * (i + 0.5)
        o.append(_ellipse(x, cy, w, step * 0.45, sw=1.1, color=color))
    o.append(_line(x, y1 - 3, x, y1, sw=1.1, color=color))
    return "".join(o)


# ------------------------------------------------------------------ 21-1
@_reg
def fig_f211():
    """Figure 21-1 · Triads and Building Grounds."""
    o = [_defs()]
    o.append(T(340, 18,
               "Mạng lưới thép và tiếp địa tòa nhà / Triads and Building Grounds",
               8.6, weight="600"))

    gx = (48, 152, 256, 360, 464, 568, 632)
    gy = (66, 108, 150, 192, 222)
    for x in gx:
        o.append(_line(x, 66, x, 222, sw=1.1))
    for y in gy:
        o.append(_line(48, y, 632, y, sw=1.1))
    for x in gx:
        for y in gy:
            o.append(_circle(x, y, 2.1, fill=INK, sw=0))
    for x in (100, 204, 308, 412, 516, 600):
        for y in (88, 130, 172, 208):
            o.append(_line(x, y - 5, x, y + 5, sw=0.7, color=GREY))
    for x, y in ((48, 58), (632, 58), (48, 230), (632, 230)):
        o.append(_triad(x, y))

    o.append(BL(280, 46, "Liên kết thép kết cấu (điển hình)",
                "Structural Steel Bond (Typ)"))
    o.append(BL(590, 46, "Đến kho bồn và trống",
                "To Tank Farm and Drum"))
    o.append(_arrow(632, 80, 650, 70, sw=1.0))

    o.append(T(340, 232,
               "Hệ thống lưới thép nhà máy mẫu / Example Plant Grid System",
               6.0, color=GREY))
    o.append(BL(105, 244, "Bộ ba cọc thiết bị", "Instrument Triad"))
    o.append(BL(590, 232, "Bộ ba cọc nguồn (điển hình)",
                "Power Triad (Typ)"))

    o.append(_rect(400, 246, 240, 46, fill="#fbfaf7", sw=1.1))
    o.append(_line(500, 246, 500, 292, sw=1.0))
    o.append(_line(560, 246, 560, 292, sw=1.0))
    o.append(BL(450, 264, "Thiết bị / Đất / Khung",
                "Instrument / Earth / Frame"))
    o.append(BL(530, 264, "Trung tâm / Khung", "Center / Frame"))
    o.append(BL(608, 264, "Tủ MCC", "MCC"))
    for x, y in ((420, 300), (620, 300)):
        o.append(_triad(x, y, s=6))

    o += [T(40, 292, "Dù không có dấu nối, toàn bộ thép kết cấu", 6.0,
            anchor="start", weight="600"),
          T(40, 300, "phải được liên kết điện với nhau", 6.0,
            anchor="start", weight="600"),
          T(40, 312, "While not shown by connection dots, all", 6.0,
            anchor="start", weight="600"),
          T(40, 320, "structural steel must be bonded together", 6.0,
            anchor="start", weight="600")]
    o.append(BL(430, 316, "Liên kết thép tòa nhà (điển hình)",
                "Building Steel Bond (Typ)", anchor="start"))
    o.append(BL(610, 316, "Tiếp địa MCC (điển hình)",
                "MCC Grounds (Typ)"))

    return _finish(
        340, o,
        "Hình 21-1 · Bộ ba cọc tiếp địa và tiếp địa tòa nhà",
        "Figure 21-1 · Triads and Building Grounds",
        "Sơ đồ lưới thép kết cấu nhà máy với các dấu liên kết tại giao điểm, "
        "bốn bộ ba cọc tiếp địa ở góc, các nhánh đến kho bồn và tủ MCC, kèm "
        "ghi chú toàn bộ thép kết cấu phải được liên kết điện",
        "Plant structural steel grid with bond dots at intersections, ground-rod "
        "triads at the corners, branches to the tank farm and the MCC, and a bold "
        "note that all structural steel must be bonded together")


# ------------------------------------------------------------------ 21-2
@_reg
def fig_f212():
    """Figure 21-2 · Separately Derived System."""
    o = [_defs()]
    o.append(T(340, 18,
               "Hệ thống nguồn riêng biệt / Separately Derived System",
               8.6, weight="600"))

    o.append(_rect(60, 50, 270, 222, fill="#fbfaf7", sw=1.1))
    for x, lab in ((110, "A"), (170, "B"), (230, "C")):
        o.append(_line(x, 50, x, 78, sw=1.0))
        o.append(_circle(x, 72, 2.4, fill=INK, sw=0))
        o.append(T(x, 44, lab, 7.0, weight="600"))
    o.append(BL(72, 62, "Máy biến áp khô", "DRY TRANSFORMER",
                anchor="start"))
    o.append(BL(255, 62, "Tiếp địa thiết bị", "EQUIPMENT GROUND",
                anchor="start"))

    o.append(_ellipse(150, 100, 26, 16, fill="#e9e3d6", sw=1.0))
    o.append(_ellipse(178, 98, 24, 18, fill="#e9e3d6", sw=1.0))
    o.append(_ellipse(170, 110, 30, 12, fill="#e9e3d6", sw=1.0))
    o.append(_zig(100, 132, 170, 166, teeth=7, amp=4))
    o.append(_zig(170, 166, 240, 132, teeth=7, amp=4))
    o.append(_line(100, 132, 100, 120, sw=1.0))
    o.append(_line(240, 132, 240, 120, sw=1.0))
    o.append(_line(170, 166, 270, 166, sw=1.0))
    o.append(_line(80, 110, 80, 250, sw=1.0))
    o.append(_line(270, 110, 270, 250, sw=1.0))
    o.append(_line(305, 150, 305, 250, sw=1.0, dash="3 3"))

    o.append(BL(200, 146, "Thanh trung tính", "NEUTRAL BUS",
                anchor="start"))
    o.append(BL(72, 182, "Dao ngắt đầu tiên", "FIRST DISCONNECT",
                anchor="start"))
    o.append(_line(60, 196, 330, 196, sw=1.0, dash="4 3"))
    o.append(BL(72, 240, "Thanh tiếp địa thiết bị", "EQUIPMENT GROUND BUS",
                anchor="start"))
    o.append(BL(230, 232, "Thanh trung tính cách điện",
                "INSULATED NEUTRAL BUS", anchor="start"))

    for x in (110, 170, 230):
        o.append(_line(x, 196, x, 240, sw=1.0))
    o.append(_line(100, 246, 240, 246, sw=1.0))
    o.append(_ground(80, 264, w=11))

    o.append(_conn([(305, 172), (380, 172), (400, 150)], sw=1.1))
    for x in (400, 430, 460):
        o.append(_poly([(x, 92), (x + 15, 86), (x + 15, 206), (x, 212)],
                       fill="#eef3fb", sw=1.0, close=True))
    o.append(BL(430, 228, "Điện cực tiếp địa", "GROUNDING ELECTRODE"))

    o += [T(340, 300, "Hệ thống máy biến áp nguồn riêng biệt", 6.0),
          T(340, 308, "được tiếp địa tại máy biến áp", 6.0),
          T(340, 320, "Separately Derived Transformer System", 6.0,
            color=GREY),
          T(340, 328, "Grounded at the Transformer", 6.0, color=GREY)]

    return _finish(
        360, o,
        "Hình 21-2 · Hệ thống nguồn riêng biệt",
        "Figure 21-2 · Separately Derived System",
        "Sơ đồ máy biến áp khô với sơ cấp A/B/C, cuộn tam giác thứ cấp, "
        "thanh trung tính, thanh trung tính cách điện, thanh tiếp địa thiết bị, "
        "dao ngắt đầu tiên và điện cực tiếp địa đặt ngoài tủ",
        "Dry transformer schematic with A/B/C primaries, delta secondary, neutral "
        "bus, insulated neutral bus, equipment ground bus, first disconnect and an "
        "external grounding electrode")


# ------------------------------------------------------------------ 21-3
@_reg
def fig_f213():
    """Figure 21-3 · Ground Types."""
    o = [_defs()]
    o.append(T(340, 18, "Loại tiếp địa / Ground Types", 8.6, weight="600"))

    def delta(cx, cy, kind):
        """One delta winding with A, B, N, C terminals and a ground branch."""
        left, right = cx - 90, cx + 90
        a, b, c = cy - 50, cy - 30, cy + 38
        o.append(_line(left, a, right, a, sw=1.1))
        o.append(_zig(left, a, cx, cy, teeth=7, amp=4))
        o.append(_zig(cx, cy, right - 20, b, teeth=7, amp=4))
        o.append(_line(right - 20, b, right, b, sw=1.1))
        o.append(_line(cx, cy, right, cy, sw=1.1))
        o.append(_coil(cx, cy, c, turns=3, w=5))
        o.append(_line(cx, c, right, c, sw=1.1))
        for lab, yy in (("A", a), ("B", b), ("N", cy), ("C", c)):
            o.append(T(right + 9, yy, lab, 7.0, anchor="start", weight="600"))
        gx = cx - 40
        if kind == "solid":
            o.append(_line(gx, cy, gx, cy + 20, sw=1.1))
            o.append(_ground(gx, cy + 22, w=11))
        elif kind == "resistive":
            o.append(_line(gx, cy, gx, cy + 8, sw=1.1))
            o.append(_zig(gx, cy + 8, gx, cy + 22, teeth=5, amp=5))
            o.append(_ground(gx, cy + 24, w=11))
        else:
            o.append(_line(gx, cy, gx, cy + 8, sw=1.1))
            o.append(_coil(gx, cy + 8, cy + 22, turns=3, w=4))
            o.append(_ground(gx, cy + 24, w=11))

    delta(340, 110, "solid")
    o.append(BL(340, 176, "Nối đất trực tiếp", "Solid Ground"))

    delta(170, 255, "resistive")
    o.append(BL(170, 316, "Nối đất qua điện trở", "Resistive Ground"))

    delta(510, 255, "impedance")
    o.append(BL(510, 316, "Nối đất qua trở kháng", "Impedance Ground"))

    return _finish(
        350, o,
        "Hình 21-3 · Các loại tiếp địa",
        "Figure 21-3 · Ground Types",
        "Ba sơ đồ máy biến áp tam giác với các đầu A, B, N, C: nối đất trực tiếp, "
        "nối đất qua điện trở và nối đất qua trở kháng",
        "Three delta-transformer diagrams with A, B, N and C terminals, showing "
        "solid ground, resistive ground and impedance ground variants")


# ------------------------------------------------------------------ 21-4
@_reg
def fig_f214():
    """Figure 21-4 · Typical Cabinet Grounding."""
    o = [_defs()]
    o.append(T(340, 18,
               "Tiếp địa tủ điển hình / Typical Cabinet Grounding",
               8.6, weight="600"))

    o.append(BL(94, 46, "Tủ thiết bị 03-337", "EQUIPMENT CABINET 03-337"))
    o.append(_rect(40, 64, 108, 236, fill="#fbfaf7", sw=1.1))
    o.append(_rect(52, 74, 84, 216, fill="#ffffff", sw=0.9))
    for x in (62, 72, 82, 92, 102, 112, 122):
        o.append(_line(x, 80, x, 284, sw=0.5, color=GREY))

    o.append(_lbox(180, 72, 180, 48,
                   ["Thiết bị hoặc bản vẽ điển hình",
                    "TYPICAL EQUIPMENT OR DRAWINGS"], fs=6.0))
    o.append(_lbox(400, 72, 258, 48,
                   ["Dây nối đất nối vào tủ thiết bị",
                    "GROUND STRAP CONNECTED TO EQUIPMENT CABINET"], fs=5.8))
    o.append(_conn([(148, 92), (180, 92)], sw=1.1))
    o.append(_conn([(360, 92), (400, 92)], sw=1.1))

    o.append(BL(170, 146, "Đường về tín hiệu", "SIGNAL RETURNS",
                anchor="start"))
    o.append(BL(600, 150, "Thanh tiếp địa bắt vào tủ",
                "GROUND BUS BOLTED TO CABINET"))
    o.append(BL(600, 182, "Bắt vào thanh cái", "BOLTED TO BUS"))

    o.append(_circle(250, 222, 16, fill="#ffffff", sw=1.1))
    for x, y in ((244, 216), (256, 216), (250, 228)):
        o.append(_circle(x, y, 3, fill="#e9e3d6", sw=0.9))
    o.append(BL(250, 176, "Ổ cắm AC ba dây",
                "THREE WIRE AC POWER RECEPTACLE"))

    o.append(BL(215, 234, "Dây trắng", "WHITE WIRE", anchor="end"))
    o.append(BL(215, 262, "Dây đen", "BLACK WIRE", anchor="end"))
    o.append(BL(330, 248, "Dây xanh", "GREEN WIRE", anchor="start"))
    o.append(_conn([(266, 216), (300, 216), (300, 250), (330, 250)], sw=1.0))
    o.append(_conn([(250, 238), (250, 250), (330, 250)], sw=1.0,
                   color=GREEN))

    o.append(_rect(170, 296, 470, 8, fill="#e9e3d6", sw=1.0))
    for x in range(176, 636, 16):
        o.append(_line(x, 304, x - 6, 312, sw=0.6, color=GREY))
    o.append(BL(340, 322, "Đến mặt phẳng tiếp địa đẳng thế",
                "TO EQUIPOTENTIAL GROUND PLANE"))
    o.append(BL(340, 352,
                "Kích thước dây xanh phải bằng hoặc lớn hơn dây AC đầu vào",
                "SIZE OF GREEN WIRE CONDUCTOR TO BE SAME OR LARGER THAN AC INPUT",
                fs=5.6))

    return _finish(
        390, o,
        "Hình 21-4 · Tiếp địa tủ điển hình (Trích từ MIL HDBK 419A)",
        "Figure 21-4 · Typical Cabinet Grounding (Graphic extracted from MIL HDBK 419A)",
        "Chi tiết tiếp địa tủ thiết bị: dây nối đất, thanh cái bắt vào tủ, ổ cắm AC "
        "ba dây, dây trắng, đen, xanh, đường về tín hiệu và mặt phẳng tiếp địa đẳng thế",
        "Cabinet grounding detail showing the ground strap, ground bus bolted to the "
        "cabinet, three-wire AC receptacle, white, black and green wires, signal returns "
        "and the equipotential ground plane")


# ------------------------------------------------------------------ 21-5
@_reg
def fig_f215():
    """Figure 21-5 · Typical Ground Loop."""
    o = [_defs()]
    o.append(T(340, 18,
               "Vòng lặp tiếp địa điển hình / Typical Ground Loop",
               8.6, weight="600"))

    o.append(BL(90, 50, "Bộ phát", "TX"))
    o.append(BL(250, 50, "Hộp đấu nối trường", "FTB"))
    o.append(BL(430, 50, "Hộp đấu nối chính", "MTB"))
    o.append(BL(590, 50, "Hệ điều khiển phân tán", "DCS"))
    o.append(BL(350, 72, "Màn chắn", "Shield"))

    o.append(_circle(90, 100, 18, fill="#ffffff", sw=1.2))
    o.append(_line(76, 86, 104, 114, sw=1.0))
    o.append(_line(104, 86, 76, 114, sw=1.0))
    o.append(_rect(140, 92, 22, 16, fill="#eef3fb", sw=1.0))
    o.append(_rect(238, 92, 24, 16, fill="#eef3fb", sw=1.0))
    o.append(_rect(308, 92, 22, 16, fill="#eef3fb", sw=1.0))
    o.append(_rect(418, 92, 24, 16, fill="#eef3fb", sw=1.0))
    o.append(_rect(488, 92, 22, 16, fill="#eef3fb", sw=1.0))
    o.append(_rect(578, 84, 24, 18, fill="#eef3fb", sw=1.0))
    o.append(_rect(578, 106, 24, 18, fill="#eef3fb", sw=1.0))
    o.append(_rect(578, 128, 24, 18, fill="#eef3fb", sw=1.0))
    for x0, x1 in ((108, 140), (162, 238), (262, 308), (330, 418),
                   (442, 488), (510, 578)):
        o.append(_line(x0, 100, x1, 100, sw=1.1))
    o.append(_line(170, 88, 510, 88, sw=1.0, color=GREY))
    o.append(_line(170, 112, 510, 112, sw=1.0, color=GREY))

    o.append(_rect(240, 120, 20, 14, fill="#ffffff", sw=0.9))
    o.append(T(250, 130, "S", 6.5, weight="600"))
    o.append(_rect(420, 120, 20, 14, fill="#ffffff", sw=0.9))
    o.append(T(430, 130, "S", 6.5, weight="600"))

    o.append(BL(590, 150, "24 V một chiều", "24 VDC"))
    o.append(BL(590, 178, "Nguồn", "P/S"))

    o.append(_conn([(150, 100), (150, 118)], sw=1.1))
    o.append(_ground(150, 120, w=11))
    o.append(BL(370, 172, "Tiếp địa ngoài ý muốn của dây thoát màn chắn",
                "Inadvertent grounding of shield drainwire", fs=5.8))

    o.append(_conn([(150, 126), (170, 150), (220, 224), (250, 240)],
                   sw=1.3, dash="5 4"))
    o.append(_circle(250, 240, 13, fill="#ffffff", sw=1.1))
    o.append(T(250, 243, "Vg", 7.0, weight="600"))
    o.append(T(250, 258, "Điện áp nối đất", 5.8, color=GREY))
    o.append(_conn([(263, 240), (350, 262), (470, 266), (590, 252)],
                   sw=1.3, dash="5 4"))
    o.append(_conn([(590, 146), (590, 246)], sw=1.1))
    o.append(_ground(590, 252, w=11))

    return _finish(
        340, o,
        "Hình 21-5 · Vòng lặp tiếp địa điển hình",
        "Figure 21-5 · Typical Ground Loop",
        "Chuỗi tín hiệu TX đến FTB, MTB và DCS với màn chắn được nối tại hai đầu, "
        "nguồn 24 VDC và P/S, hai ký hiệu tiếp địa, điện áp Vg và đường về dạng "
        "đường đứt nét do tiếp địa ngoài ý muốn dây thoát màn chắn",
        "Signal chain from TX through FTB and MTB to DCS with a shield bonded at both "
        "ends, 24 VDC and P/S supplies, two ground symbols, the Vg potential and a "
        "dashed return path caused by inadvertent grounding of the shield drainwire")
