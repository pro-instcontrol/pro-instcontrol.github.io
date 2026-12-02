# -*- coding: utf-8 -*-
"""Vector figures 22-1 to 22-3 for ABOK Topic 22, Safe Use and Application
of Electrical Apparatus (Ernie Magison).

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 283, 287 and 289.  The three printed drawings are redrawn as clean
SVG vector art with bilingual VI/EN labels; no raster images are used.
Every callable returns the standard five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _arrow, _circle, _defs, _fig, _f, _line, _poly,
                  _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f()
    return f


# Entity assembled from its code point so this source keeps zero raw
# ampersands while the generated SVG stays XML-valid.
AMP = chr(38) + "amp;"


def esc(s):
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP)
    return s.replace(chr(1), AMP)


def T(x, y, s, size=7, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def BL(x, y, vi, en, fs=6.0, gap=8.0, anchor="middle"):
    """Bilingual label: VI above, EN below."""
    return (T(x, y, vi, fs, anchor=anchor)
            + T(x, y + gap, en, fs, anchor=anchor, color=GREY))


def _lbox(x, y, w, h, lines, fill="#eef3fb", fs=6.0, sw=1.0, stroke=INK):
    """A labelled box; each line is already VI or EN text."""
    o = [_rect(x, y, w, h, fill=fill, sw=sw, stroke=stroke)]
    n = len(lines)
    step = fs + 1.8
    top = y + h / 2.0 - (n - 1) * step / 2.0 + fs * 0.34
    for i, ln in enumerate(lines):
        col = GREY if (n == 2 and i == 1) else INK
        o.append(T(x + w / 2.0, top + i * step, ln, fs, color=col))
    return "".join(o)


def _finish(h, body, cap_vi, cap_en, aria_vi, aria_en):
    return _fig(svg(680, h, "".join(body), esc(aria_vi + " — " + aria_en)),
                cap_vi, cap_en, aria_vi, aria_en)


def _term(x, y, r=4.2):
    """An open terminal dot."""
    return _circle(x, y, r, fill="#ffffff", sw=1.2)


def _ground(x, y, w=12, color=INK):
    """Three-bar ground symbol hanging from a vertical lead."""
    o = [_line(x, y - 9, x, y, sw=1.1, color=color)]
    for i, k in enumerate((1.0, 0.66, 0.33)):
        yy = y + i * 3.2
        o.append(_line(x - w * k / 2.0, yy, x + w * k / 2.0, yy,
                       sw=1.1, color=color))
    return "".join(o)


def _zig(x0, y0, x1, y1, teeth=6, amp=4, color=INK):
    """Zig-zag resistor between two points (a vfig polyline)."""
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


def _cell(x, y, text, fs=5.5):
    """One matrix cell entry, optionally stacked over three short lines."""
    if isinstance(text, (list, tuple)):
        n = len(text)
        top = y - (n - 1) * 4.2
        return "".join(T(x, top + i * 8.4, ln, fs, weight="600")
                       for i, ln in enumerate(text))
    return T(x, y, text, fs, weight="600")


def _hdr(x, y, vi, en, fs=5.7):
    """Two-line group header; a newline in `vi` makes a compact third line."""
    if vi == en:
        return T(x, y, vi, fs, weight="600")
    parts = vi.split("\n")
    if len(parts) == 1:
        return (T(x, y - 3.9, vi, fs, weight="600")
                + T(x, y + 3.9, en, fs - 0.2, color=GREY))
    return (T(x, y - 6.5, parts[0], fs, weight="600")
            + T(x, y, parts[1], fs, weight="600")
            + T(x, y + 6.5, en, fs - 0.2, color=GREY))


# ------------------------------------------------------------------ 22-1
@_reg
def fig_f221():
    """Figure 22-1 · Applicability of Common Types of Protection."""
    o = [_defs()]
    o.append(T(340, 16,
               "Khả năng áp dụng của các loại bảo vệ / Applicability of Common Types of Protection",
               8.0, weight="600"))

    # Eleven-column printed matrix: row label, Ex ia / Ex ib, Ex d,
    # pressurization split into isolate and alarm, Ex n, Ex ma / Ex mb,
    # Ex e and unprotected apparatus.
    xs = (16, 96, 136, 176, 236, 296, 356, 426, 486, 546, 606, 664)
    ys = (38, 64, 82, 98, 138, 178, 218, 258)
    for xx in xs:
        o.append(_line(xx, 38, xx, 258, sw=1.0))
    for yy in ys:
        o.append(_line(16, yy, 664, yy, sw=1.0))

    groups = (
        (56, "Phân loại khu vực", "Area Classification"),
        (136, "An toàn nội tại", "Intrinsic safety"),
        (206, "Chống nổ/Chống cháy", "Explosionproof/Flameproof"),
        (296, "Tạo áp (Ghi chú 2)", "Pressurization (Note 2)"),
        (391, "Bảo vệ loại N", "Type N Protection"),
        (486, "Bọc kín", "Encapsulation"),
        (576, "An toàn tăng cường", "Increased Safety"),
        (640, "Thiết bị không\nbảo vệ", "Unprotected apparatus"),
    )
    for cx, vi, en in groups:
        o.append(_hdr(cx, 51, vi, en))

    o.append(_hdr(266, 73, "Cô lập", "Isolate", fs=5.7))
    o.append(_hdr(326, 73, "Báo động", "Alarm", fs=5.7))

    for cx, code in ((116, "Ex ia"), (156, "Ex ib"), (206, "Ex d"),
                     (296, "Ex p"), (391, "Ex n"), (456, "Ex ma"),
                     (516, "Ex mb"), (576, "Ex e")):
        o.append(T(cx, 91, code, 5.8, weight="600"))

    rows = (
        (118, "Vùng 0 / Phân khu 1", "Zone 0 / Division 1",
         {116: "Yes"}),
        (158, "Vùng 1", "Zone 1",
         {116: "Yes", 156: "Yes", 206: "Yes",
          296: ["Yes", "(Note 3)"], 391: ["Ex n", "apparatus"],
          456: "Yes", 516: "Yes", 576: "Yes"}),
        (198, "Vùng 2 / Phân khu 2", "Zone 2 / Division 2",
         {116: "Yes", 156: "Yes", 206: "Yes", 296: "Yes", 391: "Yes",
          456: "Yes", 516: "Yes", 576: "Yes",
          635: ["If normally no", "ignition source,", "yes"]}),
        (238, "Không phân loại", "Unclassified",
         {116: "Yes", 156: "Yes", 206: "Yes", 296: "Yes", 391: "yes",
          456: "Yes", 516: "Yes", 576: "Yes", 635: "Yes"}),
    )
    for y, vi, en, cells in rows:
        o.append(BL(56, y - 4, vi, en, fs=5.5, gap=8.0))
        for cx, text in cells.items():
            o.append(_cell(cx, y, text))

    o.append(_line(16, 268, 664, 268, sw=0.9, color=GREY))

    notes = (
        (278,
         "Ghi chú 1 · Ở Bắc Mỹ chỉ cấu trúc chống nổ, tạo áp và an toàn nội tại được công nhận cho Class I, Division 1.",
         "Type o (ngâm dầu) và q (độn bột) là kỹ thuật Zone 1, ít dùng nên không liệt kê trong bảng.",
         "Note 1 · In North America only explosionproof, pressurized and intrinsically safe constructions are recognized for Class I, Division 1.",
         "Types o (oil immersion) and q (powder filling) are Zone 1 techniques, seldom used and not listed above."),
        (320,
         "Ghi chú 2 · “Pressurization” thay cho thuật ngữ cũ “purging”: áp suất tối thiểu bên trong vỏ là điều cần thiết.",
         "“Purging” hiện chỉ là dòng khí chủ động ban đầu để quét sạch khí tích tụ trong vỏ.",
         "Note 2 · “Pressurization” replaced the older term “purging” once a standardized minimum internal pressure was recognized as necessary.",
         "“Purging” is now only an initial deliberate flow through the enclosure to sweep out accumulated gases."),
        (362,
         "Ghi chú 3 · Type X: cắt điện thiết bị trong Division 1 khi mất áp; Type Y: chỉ báo động trong Division 1.",
         "Type Z: chỉ báo động trong Division 2; tiêu chuẩn quốc tế hiện công nhận cả cấu trúc có liên kết và báo động.",
         "Note 3 · Type X disconnects power to ignition-capable apparatus in Division 1 on loss of pressure; Type Y gives only an alarm there.",
         "Type Z gives only an alarm for Division 2 equipment; international standards now recognize interlock and alarm constructions."),
    )
    for y, vi1, vi2, en1, en2 in notes:
        o.append(T(22, y, vi1, 5.5, anchor="start"))
        o.append(T(22, y + 7, vi2, 5.5, anchor="start"))
        o.append(T(22, y + 17, en1, 5.5, anchor="start", color=GREY))
        o.append(T(22, y + 24, en2, 5.5, anchor="start", color=GREY))

    return _finish(
        420, o,
        "Hình 22-1 · Khả năng áp dụng của các loại bảo vệ thông dụng",
        "Figure 22-1 · Applicability of Common Types of Protection",
        "Ma trận áp dụng của an toàn nội tại Ex ia và Ex ib, chống nổ Ex d, tạo áp Ex p với cô lập hoặc báo động, "
        "bảo vệ loại N Ex n, bọc kín Ex ma và Ex mb, an toàn tăng cường Ex e và thiết bị không bảo vệ theo "
        "Vùng 0, Vùng 1, Vùng 2/Phân khu 2 và khu vực không phân loại, kèm ba ghi chú về công nhận NEC "
        "Class I Division 1, tạo áp so với purging và các loại X, Y, Z",
        "Matrix comparing intrinsic safety Ex ia and Ex ib, explosionproof/flameproof Ex d, pressurization "
        "with isolate or alarm and Ex p, Type N protection Ex n, encapsulation Ex ma and Ex mb, increased "
        "safety Ex e and unprotected apparatus across Zone 0, Zone 1, Zone 2/Division 2 and unclassified "
        "areas, with three notes on NEC Class I Division 1 recognition, pressurization versus purging, "
        "and Type X/Y/Z systems")


# ------------------------------------------------------------------ 22-2
@_reg
def fig_f222():
    """Figure 22-2 · Elements and Parameters of an Intrinsically Safe System."""
    o = [_defs()]
    o.append(T(340, 16,
               "Các phần tử và thông số của hệ thống an toàn nội tại / Elements and Parameters of an Intrinsically Safe System",
               8.0, weight="600"))

    o.append(BL(160, 26, "Thiết bị an toàn nội tại",
                "Intrinsically Safe Apparatus", fs=7.0, gap=8.4))
    o.append(BL(520, 26, "Thiết bị liên kết",
                "Associated Apparatus", fs=7.0, gap=8.4))

    # Left: intrinsically safe apparatus with one inner compartment.
    o.append(_rect(36, 46, 264, 76, fill="#fbfaf7", sw=1.2))
    o.append(_rect(44, 56, 150, 56, fill="#eef3fb", sw=1.0))
    o.append(BL(119, 74, "An toàn nội tại", "Intrinsically Safe", fs=6.0, gap=8.0))
    for y in (66, 100):
        o.append(_term(280, y))
        o.append(_line(285, y, 385, y, sw=1.1))

    # Right: associated apparatus split into safe / not safe sections.
    o.append(_rect(380, 46, 264, 76, fill="#fbfaf7", sw=1.2))
    o.append(_line(514, 46, 514, 122, sw=1.2))
    o.append(BL(451, 74, "An toàn nội tại", "Intrinsically Safe", fs=6.0, gap=8.0))
    o.append(BL(579, 74, "Không an toàn nội tại",
                "Not Intrinsically Safe", fs=6.0, gap=8.0))
    for y in (66, 100):
        o.append(_term(390, y))
        o.append(_term(636, y))
    o.append(T(652, 88, "Um", 6.5, anchor="start", weight="600"))

    left_params = (
        ("Ui/Vmax", "điện áp đặt vào an toàn tối đa", "max. safe applied voltage"),
        ("Ii/Imax", "dòng vào an toàn tối đa", "max. safe input current"),
        ("Pi/Pmax", "công suất vào tối đa", "max. power input"),
        ("Ci", "điện dung tương đương tổng tại cổng vào",
         "total equivalent capacitance seen at input terminals"),
        ("Li", "điện cảm tương đương tổng tại cổng vào",
         "total equivalent inductance seen at input terminals"),
        ("Li/Ri", "tỷ lệ hiệu dụng L/R tại cổng vào",
         "effective ratio of inductance to resistance at input terminals"),
    )
    right_params = (
        ("Uo/Voc", "điện áp hở mạch tối đa", "max. open circuit voltage"),
        ("Io/Isc", "dòng ra tối đa", "max. output current"),
        ("Po", "công suất phát tối đa", "max. deliverable power"),
        ("Ca/Co", "điện dung đấu nối tối đa cho phép",
         "maximum permitted connected capacitance"),
        ("La/Lo", "điện cảm đấu nối tối đa cho phép",
         "maximum permitted connected inductance"),
        ("La/Ra/Lo/Ro", "tỷ lệ L/R tối đa cho phép trong mạch đấu nối",
         "maximum permitted ratio of inductance to resistance in connected circuit"),
    )
    for cx, params in ((168, left_params), (512, right_params)):
        for i, (code, vi, en) in enumerate(params):
            y = 148 + i * 24
            o.append(T(cx, y, code + " · " + vi, 5.8))
            o.append(T(cx, y + 8, code + " · " + en, 5.8, color=GREY))

    return _finish(
        310, o,
        "Hình 22-2 · Các phần tử và thông số của hệ thống an toàn nội tại",
        "Figure 22-2 · Elements and Parameters of an Intrinsically Safe System",
        "Sơ đồ gồm thiết bị an toàn nội tại bên trái với hai cổng và các thông số đầu vào "
        "Ui/Vmax, Ii/Imax, Pi/Pmax, Ci, Li, Li/Ri; thiết bị liên kết bên phải gồm vùng an toàn nội tại "
        "và vùng không an toàn nội tại với các thông số đầu ra Uo/Voc, Io/Isc, Po, Ca/Co, La/Lo, "
        "La/Ra/Lo/Ro cùng điện áp Um tại cổng nguồn",
        "Diagram with intrinsically safe apparatus on the left, two terminals and input parameters "
        "Ui/Vmax, Ii/Imax, Pi/Pmax, Ci, Li and Li/Ri; associated apparatus on the right split into "
        "intrinsically safe and not intrinsically safe sections with output parameters Uo/Voc, "
        "Io/Isc, Po, Ca/Co, La/Lo and La/Ra/Lo/Ro, plus Um at the supply terminals")


# ------------------------------------------------------------------ 22-3
@_reg
def fig_f223():
    """Figure 22-3 · Transmitter Input and Controller Output."""
    o = [_defs()]
    o.append(T(340, 16,
               "Đầu vào bộ phát và đầu ra bộ điều khiển / Transmitter Input and Controller Output",
               8.0, weight="600"))

    # ---- top: analog output ------------------------------------------------
    o.append(T(340, 36, "ĐẦU RA TƯƠNG TỰ / ANALOG OUTPUT", 7.2, weight="600"))
    o.append(_rect(40, 48, 120, 64, fill="#eef3fb", sw=1.2))
    o.append(BL(100, 74, "Thiết bị hiện trường", "Field device", fs=6.0, gap=8.0))
    for y in (62, 98):
        o.append(_term(154, y))
        o.append(_line(154, y, 268, y, sw=1.1))

    o.append(_rect(256, 44, 120, 72, fill="#fbfaf7", sw=1.2))
    o.append(BL(316, 66, "Hàng rào", "Barrier", fs=5.8, gap=7.6))
    for x, y in ((268, 62), (268, 98), (364, 62), (364, 98)):
        o.append(_term(x, y))
    o.append(_circle(316, 84, 3.6, fill=INK, sw=0))
    o.append(_line(316, 84, 316, 112, sw=1.1))
    o.append(_ground(316, 122))
    o.append(_line(364, 62, 470, 62, sw=1.1))
    o.append(_line(364, 98, 470, 98, sw=1.1))

    o.append(_rect(470, 48, 120, 64, fill="#eef3fb", sw=1.2))
    o.append(BL(530, 74, "Bộ điều khiển", "Controller", fs=6.0, gap=8.0))
    for y in (62, 98):
        o.append(_term(480, y))
    o.append(T(606, 84, "24V", 7.2, anchor="start", weight="600"))

    o.append(BL(100, 128, "Div.1/Zone 0 hoặc 1", "Div.1/Zone 0 or 1",
                fs=6.0, gap=8.0))
    o.append(BL(544, 128, "Div.2/Zone 2 hoặc không phân loại",
                "Div.2/Zone 2 or unclassified", fs=6.0, gap=8.0))
    o.append(T(340, 156, "ĐẦU RA TƯƠNG TỰ / ANALOG OUTPUT", 6.8, color=GREY))

    # ---- bottom: 4-20 mA transmitter input ---------------------------------
    o.append(T(340, 184, "ĐẦU VÀO BỘ PHÁT 4–20 mA / 4-20 mA TRANSMITTER INPUT",
               7.2, weight="600"))
    o.append(_rect(40, 210, 120, 70, fill="#eef3fb", sw=1.2))
    o.append(BL(100, 240, "Bộ phát", "Transmitter", fs=6.2, gap=8.2))
    for y in (226, 264):
        o.append(_term(154, y))
    o.append(_line(154, 226, 268, 226, sw=1.1))
    o.append(_poly([(154, 264), (234, 264), (234, 284), (268, 284)],
                   sw=1.1))

    for by, wy, dot in ((204, 226, 240), (262, 284, 298)):
        o.append(_rect(256, by, 120, 56, fill="#fbfaf7", sw=1.2))
        o.append(BL(316, by + 16, "Hàng rào", "Barrier", fs=5.6, gap=7.2))
        o.append(_term(268, wy))
        o.append(_term(364, wy))
        o.append(_circle(316, dot, 3.4, fill=INK, sw=0))
    o.append(_line(316, 240, 316, 298, sw=1.1))

    o.append(_line(364, 226, 540, 226, sw=1.1))
    o.append(_line(364, 284, 540, 284, sw=1.1))
    o.append(_arrow(430, 284, 474, 284, sw=1.3))
    o.append(_line(540, 226, 540, 242, sw=1.1))
    o.append(_line(526, 242, 554, 242, sw=1.1))
    o.append(_line(530, 249, 550, 249, sw=1.1))
    o.append(_line(540, 249, 540, 284, sw=1.1))
    o.append(_ground(540, 296))
    o.append(T(566, 256, "V", 7.2, anchor="start", weight="600"))

    o.append(_line(430, 284, 430, 312, sw=1.1))
    o.append(_zig(430, 312, 430, 330, teeth=6, amp=4))
    o.append(T(446, 326, "250 Ohms", 6.4, anchor="start", weight="600"))
    o.append(_line(430, 330, 430, 335, sw=1.1))
    o.append(_ground(430, 344, w=10))

    o.append(BL(100, 352, "Div.1/Zone 0 hoặc 1", "Div.1/Zone 0 or 1",
                fs=6.0, gap=8.0))
    o.append(BL(556, 352, "Div.2/Zone 2 hoặc không phân loại",
                "Div.2/Zone 2 or unclassified", fs=6.0, gap=8.0))

    return _finish(
        400, o,
        "Hình 22-3 · Đầu vào bộ phát tín hiệu và đầu ra bộ điều khiển",
        "Figure 22-3 · Transmitter Input and Controller Output",
        "Mạch trên: đầu ra tương tự gồm thiết bị hiện trường trong Div.1/Zone 0 hoặc 1, hàng rào an toàn "
        "nối đất ở giữa và bộ điều khiển trong Div.2/Zone 2 hoặc khu vực không phân loại với nguồn 24V. "
        "Mạch dưới: đầu vào bộ phát 4-20 mA gồm bộ phát, hai hàng rào, nguồn V, điện trở 250 Ohms nối đất "
        "và mũi tên chỉ hướng tín hiệu",
        "Top circuit: analog output with a field device in Div.1/Zone 0 or 1, a centre-grounded safety "
        "barrier and a controller in a Div.2/Zone 2 or unclassified area with a 24V supply. Bottom "
        "circuit: 4-20 mA transmitter input with a transmitter, two barriers, a V supply, a 250 Ohms "
        "resistor to ground and an arrow showing the signal direction")
