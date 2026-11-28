# -*- coding: utf-8 -*-
"""Vector redraws of Figures 20.11-20.16 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 20 "Installation of intrinsically
safe apparatus/associated apparatus and intrinsically safe systems".

The six drawings are simplified vector redraws of the authoritative page
renders p603, p604, p606, p607, p609 and p610.  Fig. 20.11 is the potential
equalization voltage-rise diagram with its three printed Notes; Fig. 20.12 is
the supply-transformer current-flow diagram with the printed current-symbol
definition block; Fig. 20.13 shows the preferred associated-apparatus screen
and earth-bar connections; Fig. 20.14 is the F1/R/V fault diagram; Fig. 20.15
shows the two hazardous-area bonding options with the four printed Notes; and
Fig. 20.16 is the circuit with more than one operational earth.  Printed
English caption wording, the artwork labels and all Notes are retained
verbatim (including the odd comma in "full galvanic, isolation"), with
faithful Vietnamese translations and complete localized aria text.  The
"(V + v)/R" expression and the current-symbol definitions live here in the
caption/artwork, never in a body eq() block.  Every callable returns the
standard five-tuple through ``mcmillanfig20_common._fig()`` and is registered
in ``FIGS`` via ``@_reg``.
"""
import math

from mcmillanfig20_common import (INK, PAPER, T, IT, _circle, _defs, _fig,
                                  _line, _path, _poly, _rect, earth, esc,
                                  make_registry, wire as _wire, zig)
from vfig import svg

FIGS, _reg = make_registry()


# ------------------------------------------------------------------ helpers

_LT = "\x01"


def wire(o, pts, sw=1.1, color=INK, dash=""):
    """Common wire for solid runs; dashed runs keep the same helper's style."""
    if dash:
        o.append(_poly(pts, fill="none", sw=sw, color=color, dash=dash))
    else:
        _wire(o, pts, sw, color)


def _lt(x, y, s, size=7.0, **kw):
    """T() text that keeps a printed '<' as the numeric reference '&#60;'."""
    return T(x, y, str(s).replace("<", _LT), size,
             **kw).replace(_LT, "&#60;")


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


def _barrier(o, x0, x1, y):
    """A zener/safety barrier drawn inside an apparatus box."""
    o.append(_rect(x0 - 3, y - 11, 3, 22, fill=PAPER, sw=1.0))
    o.append(_rect(x1, y - 11, 3, 22, fill=PAPER, sw=1.0))
    zig(o, (x0, y), (x1, y), teeth=4, amp=3.0)


def _fault(o, x, y, r=4.0):
    """A small earth-fault / spark circle with a lightning mark."""
    o.append(_circle(x, y, r, fill=PAPER, sw=1.2))
    wire(o, [(x - 1.5, y - 2.5), (x + 0.5, y + 0.2),
             (x - 0.8, y + 0.2), (x + 1.8, y + 2.6)], 0.9)


# ------------------------------------------------------------------ 20.11

@_reg
def fig_f2011():
    """Figure 20.11 - potential equalization voltage variation."""
    w, h = 680, 380
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Main earth reference and the PE riser with its resistance.
    wire(o, [(90, 150), (90, 300)], 1.4)
    zig(o, (90, 160), (90, 195), teeth=4, amp=4.0)
    _dot(o, 90, 235)
    earth(o, 90, 300)
    o.append(T(82, 228, "Main potential", 7.0, anchor="end", color=INK))
    o.append(T(82, 237, "equalization", 7.0, anchor="end", color=INK))
    o.append(T(82, 246, "connection", 7.0, anchor="end", color=INK))
    wire(o, [(90, 216), (90, 207)], 0.9)
    _tip(o, 90, 207, "up")
    o.append(IT(102, 212, "i", 8.4, color=INK))

    # Associated apparatus and its PE conductor (1).
    o.append(T(195, 42, "Associated apparatus", 7.4, color=INK))
    o.append(_rect(140, 58, 110, 60, fill=PAPER, sw=1.2))
    wire(o, [(140, 88), (167, 88)], 1.0)
    _barrier(o, 170, 200, 88)
    wire(o, [(203, 88), (250, 88)], 1.0)
    wire(o, [(180, 118), (180, 145), (90, 235)], 1.2)
    o.append(T(160, 160, "PE conductor (1)", 7.0, anchor="end", color=INK))

    # PE conductor with the r and v spans.
    wire(o, [(90, 235), (440, 235)], 1.3)
    o.append(T(300, 227, "PE conductor", 7.2, color=INK))
    for yy in (252, 272):
        wire(o, [(250, yy), (430, yy)], 0.9)
        wire(o, [(250, yy - 3), (250, yy + 3)], 0.9)
        wire(o, [(430, yy - 3), (430, yy + 3)], 0.9)
    o.append(IT(340, 246, "r", 8.2, color=INK))
    o.append(IT(340, 266, "v", 8.2, color=INK))

    # Cable crossing into the intrinsically safe apparatus.
    wavy = [(446 + 3.5 * math.sin(i * 0.7), 70 + i * 7.5)
            for i in range(33)]
    o.append(_poly(wavy, fill="none", sw=1.0))
    o.append(T(575, 44, "Intrinsically safe", 7.4, color=INK))
    o.append(T(575, 53, "apparatus", 7.4, color=INK))
    o.append(_rect(520, 70, 110, 60, fill=PAPER, sw=1.2))
    wire(o, [(520, 100), (547, 100)], 1.0)
    _barrier(o, 550, 580, 100)
    wire(o, [(583, 100), (630, 100)], 1.0)
    wire(o, [(560, 130), (560, 168), (470, 168)], 1.1)
    _fault(o, 470, 168, 4.0)
    o.append(T(462, 161, "(3)", 7.0, anchor="end", color=INK))
    o.append(T(478, 180, "Intrinsically safe wiring", 7.0, color=INK))
    o.append(T(478, 189, "earth (PE) fault", 7.0, color=INK))

    # Mains/earth fault on the right.
    o.append(_circle(580, 305, 16, fill=PAPER, sw=1.3))
    wire(o, [(580, 321), (580, 333)], 1.0)
    wire(o, [(573, 327), (587, 327)], 0.9)
    wire(o, [(575, 331), (585, 331)], 0.9)
    o.append(T(580, 275, "Mains/Earth (PE)", 7.2, color=INK))
    o.append(T(580, 284, "fault", 7.2, color=INK))
    wire(o, [(485, 300), (560, 305)], 1.0)
    _tip(o, 560, 305)
    o.append(IT(505, 294, "i", 8.4, color=INK))

    return _fig(svg(w, h, "".join(o), esc("Figure 20.11")),
                "Hình 20.11 · Ảnh hưởng của sự thay đổi điện áp trong hệ thống "
                "cân bằng thế. Ghi chú: (1) i = Dòng điện sự cố điện, v = Hiệu "
                "điện thế giữa điểm nối của mạch an toàn nội tại với dây dẫn "
                "PE và điểm tham chiếu đất chính do 'i' và điện trở 'r' của "
                "dây dẫn PE gây ra. (2) Điện thế của Đất (dây dẫn PE) tại điểm "
                "xảy ra sự cố đất (PE) trong dây dẫn của mạch an toàn nội tại "
                "bằng với điện thế tại điểm nối chính. (3) Dòng điện trong sự "
                "cố I/S là (V + v)/R. Dòng này có thể có khả năng gây cháy do "
                "sự cộng thêm của v",
                "Figure 20.11 · Effect of voltage variation in potential "
                "equalization system. Notes: (1) i = Electrical fault current, "
                "v = Potential difference between point of connection of "
                "intrinsically safe circuit to PE conductor and main earth "
                "reference point due to 'i' and the PE conductor resistance "
                "'r'. (2) The Earth (PE conductor) potential at the point where "
                "the earth (PE) fault occurs in the intrinsically safe circuit "
                "wiring is equal to the potential at the main connection. "
                "(3) Current in I/S fault is (V + v)/R. This may be ignition "
                "capable due to the addition of v",
                "Sơ đồ đơn giản hệ thống cân bằng thế với dây dẫn PE đứng ở "
                "bên trái nối từ thiết bị liên quan tới điểm tham chiếu đất "
                "chính, có điện trở và dòng sự cố i. Đường ngang dẫn PE có các "
                "đoạn ghi r và v. Ở giữa là cáp đi qua ranh giới tới thiết bị "
                "an toàn nội tại, với sự cố tiếp đất (3) trên dây dẫn an toàn "
                "nội tại. Bên phải là vòng tròn sự cố Mains/Earth (PE) fault "
                "có mũi tên dòng i. Các nhãn gồm Associated apparatus, "
                "Intrinsically safe apparatus, PE conductor (1), PE conductor, "
                "Main potential equalization connection và Intrinsically safe "
                "wiring earth (PE) fault",
                "Simplified potential-equalization diagram with a vertical PE "
                "conductor at the left running from the associated apparatus "
                "to the main earth reference, showing its resistance and the "
                "fault current i. The horizontal PE conductor carries spans "
                "labelled r and v. In the middle a cable crosses to the "
                "intrinsically safe apparatus, with the wiring earth (PE) "
                "fault (3). At the right is the Mains/Earth (PE) fault circle "
                "with its current arrow i. Labels include Associated "
                "apparatus, Intrinsically safe apparatus, PE conductor (1), "
                "PE conductor, Main potential equalization connection and "
                "Intrinsically safe wiring earth (PE) fault")


# ------------------------------------------------------------------ 20.12

@_reg
def fig_f2012():
    """Figure 20.12 - current flows at supply transformer."""
    w, h = 680, 470
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Three-phase supply lines.
    o.append(T(250, 60, "3φ Supply", 7.6, color=INK))
    for yy, lab in ((80, "I<sub>b</sub>"), (100, "I<sub>r</sub>"),
                    (120, "I<sub>y</sub>")):
        wire(o, [(185, yy), (430, yy)], 1.2)
        _tip(o, 430, yy)
        o.append(IT(452, yy + 3, lab, 8.0, color=INK))

    # Supply transformer and its star point.
    zig(o, (130, 85), (130, 160), teeth=5, amp=5.0)
    zig(o, (175, 85), (175, 160), teeth=5, amp=5.0)
    wire(o, [(150, 80), (150, 165)], 1.4)
    wire(o, [(155, 80), (155, 165)], 1.4)
    for xx, yy in ((130, 80), (175, 80)):
        wire(o, [(xx, yy), (xx, 100)], 0.9)
    _dot(o, 175, 170)
    o.append(T(140, 190, "Supply", 7.2, color=INK))
    o.append(T(140, 199, "transformer", 7.2, color=INK))
    wire(o, [(175, 160), (175, 170)], 1.2)
    wire(o, [(175, 170), (175, 300)], 1.4)
    o.append("<!-- I_b at transformer star point -->")
    wire(o, [(195, 170), (240, 170)], 0.9)
    _tip(o, 240, 170)
    o.append(IT(250, 173, "I<sub>b</sub>", 8.0, color=INK))

    # Ground, earth rod and the dashed return path.
    wire(o, [(130, 300), (220, 300)], 1.4)
    for xx in range(132, 221, 10):
        wire(o, [(xx, 300), (xx - 5, 305)], 0.7)
    o.append(T(110, 296, "Ground", 7.2, anchor="end", color=INK))
    o.append(IT(185, 292, "I<sub>g</sub>", 8.0, color=INK))
    wire(o, [(175, 300), (175, 400)], 1.4)
    earth(o, 175, 400)
    o.append(T(110, 380, "Earth rod", 7.2, anchor="end", color=INK))
    dashed = [(175, 330), (280, 360), (400, 380), (520, 380)]
    o.append(_poly(dashed, fill="none", sw=1.0, dash="4 3"))
    o.append(IT(300, 353, "I<sub>p</sub>", 8.0, color=INK))

    # Main potential equalization conductor and the main earth bar.
    wire(o, [(175, 200), (455, 200)], 1.3)
    o.append(T(300, 214, "Main potential equalization conductor", 7.0,
               color=INK))
    wire(o, [(390, 194), (430, 194)], 0.9)
    _tip(o, 430, 194)
    o.append(IT(438, 197, "I<sub>p</sub>", 8.0, color=INK))
    o.append(_rect(455, 150, 18, 140, fill=PAPER, sw=1.2))
    o.append(T(464, 138, "Main (switch room)", 7.0, color=INK))
    o.append(T(464, 147, "earth bar", 7.0, color=INK))
    for k, yy in enumerate((175, 195, 215, 235, 255, 275), 1):
        wire(o, [(600, yy), (478, yy)], 1.0)
        _tip(o, 478, yy, "left")
        o.append(IT(610, yy + 3, "I<sub>%d</sub>" % k, 7.6, color=INK))
    o.append(T(555, 305, "Subsidiary PE conductors from", 7.0, color=INK))
    o.append(T(555, 314, "field mounted apparatus", 7.0, color=INK))

    # Printed current-symbol definition block (artwork, not a body equation).
    defs = [
        "I<sub>p</sub> = Leakage and fault currents from field mounted equipment",
        "    = I<sub>1</sub> + I<sub>2</sub> + I<sub>3</sub> + I<sub>4</sub> + I<sub>5</sub> + I<sub>6</sub>",
        "I<sub>g</sub> = Leakage and fault ground currents from field mounted equipment",
        "I<sub>r</sub> + I<sub>y</sub> + I<sub>b</sub> = Supply currents",
        "I<sub>b</sub> = Current at transformer star point",
        "    = 0 (I<sub>r</sub> + I<sub>y</sub> + I<sub>b</sub> + I<sub>p</sub> + I<sub>g</sub> = 0)",
    ]
    for i, line in enumerate(defs):
        o.append(T(60, 395 + i * 9, line, 6.8, anchor="start", color=INK))

    return _fig(svg(w, h, "".join(o), esc("Figure 20.12")),
                "Hình 20.12 · Dòng điện chảy tại máy biến áp nguồn cấp.",
                "Figure 20.12 · Current flows at supply transformer.",
                "Sơ đồ dòng điện tại máy biến áp nguồn cấp ba pha 3φ với các "
                "mũi tên I_b, I_r, I_y. Cuộn biến áp nối tới điểm sao và dây "
                "đất xuống Ground và Earth rod, có dòng I_g. Đường dẫn cân "
                "bằng thế chính chạy tới thanh đất chính Main (switch room) "
                "earth bar với sáu dòng nhánh I_1 đến I_6 từ các thiết bị tại "
                "hiện trường; đường đứt nét mang dòng I_p. Khối định nghĩa "
                "dòng in gồm I_p, I_g, I_r + I_y + I_b và I_b kèm biểu thức "
                "= 0 (I_r + I_y + I_b + I_p + I_g = 0)",
                "Current-flow diagram at a 3φ supply transformer with arrows "
                "I_b, I_r and I_y. The windings connect to the star point and "
                "down to Ground and Earth rod carrying I_g. The main potential "
                "equalization conductor runs to the Main (switch room) earth "
                "bar with subsidiary currents I_1 to I_6 from field-mounted "
                "apparatus; a dashed path carries I_p. The printed definition "
                "block gives I_p, I_g, I_r + I_y + I_b and I_b with the "
                "expression = 0 (I_r + I_y + I_b + I_p + I_g = 0)")


# ------------------------------------------------------------------ 20.13

@_reg
def fig_f2013():
    """Figure 20.13 - typical associated apparatus earthing system."""
    w, h = 680, 470
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Associated apparatus enclosure.
    o.append(T(150, 46, "Associated apparatus", 7.6, color=INK))
    o.append(_rect(120, 55, 420, 165, fill=PAPER, sw=1.2))
    o.append(T(112, 100, "Intrinsically safe", 7.0, anchor="end", color=INK))
    o.append(T(112, 109, "circuit", 7.0, anchor="end", color=INK))
    wire(o, [(60, 115), (200, 115)], 1.2)
    wire(o, [(60, 145), (200, 145)], 1.2)
    zig(o, (200, 115), (200, 145), teeth=4, amp=4.0)
    zig(o, (330, 115), (330, 145), teeth=4, amp=4.0)
    wire(o, [(262, 105), (262, 155)], 1.0, dash="3 3")
    wire(o, [(266, 105), (266, 155)], 1.0, dash="3 3")
    wire(o, [(330, 115), (540, 115)], 1.2)
    o.append(_circle(430, 115, 3.2, fill=PAPER, sw=1.0))
    o.append(_circle(438, 115, 3.2, fill=PAPER, sw=1.0))
    o.append(T(434, 100, "Fuse", 7.0, color=INK))
    o.append(T(555, 119, "Supply", 7.2, color=INK))

    # Earth, frame and the screened connection.
    wire(o, [(200, 145), (200, 190)], 1.1)
    _dot(o, 200, 190)
    o.append(T(140, 175, "Intrinsically safe earth", 7.0,
               anchor="end", color=INK))
    wire(o, [(200, 165), (540, 165)], 1.0)
    _dot(o, 330, 165)
    _dot(o, 540, 165)
    o.append(T(552, 169, "Frame", 7.2, color=INK))
    wire(o, [(330, 145), (330, 215)], 1.2)
    wire(o, [(330, 215), (350, 215)], 1.0)
    _tip(o, 350, 215)
    o.append(T(358, 212, "Screen (Note)", 7.0, color=INK))

    # Intrinsically safe earth bar.
    o.append(_rect(150, 250, 22, 120, fill=PAPER, sw=1.2))
    _dot(o, 161, 270)
    _dot(o, 161, 350)
    for k, line in enumerate(("Intrinsically safe", "circuit earth",
                              "(potential equalization)",
                              "bar (insulated from", "general bar and local",
                              "metalwork)")):
        o.append(T(140, 270 + k * 9, line, 7.0, anchor="end", color=INK))
    wire(o, [(161, 250), (161, 190)], 1.1)

    # General earth bar.
    o.append(_rect(470, 250, 22, 120, fill=PAPER, sw=1.2))
    _dot(o, 481, 270)
    _dot(o, 481, 350)
    o.append(T(481, 225, "General earth", 7.0, color=INK))
    o.append(T(481, 234, "(potential equalization)", 7.0, color=INK))
    o.append(T(481, 243, "bar", 7.0, color=INK))
    wire(o, [(481, 250), (481, 165)], 1.1)

    # Connections to the main (switch room) earth bar.
    wire(o, [(161, 370), (161, 395), (280, 395)], 1.1)
    _tip(o, 280, 395)
    for k, line in enumerate(("To main (switch room)",
                              "earth bar (connected as close",
                              "to main supply transformer/main",
                              "bar connection part as",
                              "possible.)")):
        o.append(T(285, 402 + k * 9, line, 6.8, color=INK))
    wire(o, [(481, 370), (481, 395), (540, 395)], 1.1)
    _tip(o, 540, 395)
    o.append(T(548, 390, "To main", 6.8, color=INK))
    o.append(T(548, 399, "(switch room) earth", 6.8, color=INK))
    o.append(T(548, 408, "bar", 6.8, color=INK))

    return _fig(svg(w, h, "".join(o), esc("Figure 20.13")),
                "Hình 20.13 · Hệ thống cân bằng thế (tiếp đất) điển hình của "
                "thiết bị liên quan. Ghi chú Màn che có thể được nối thay thế "
                "vào thanh đất của mạch an toàn nội tại nhưng cách nối nêu "
                "trên được ưu tiên hơn.",
                "Figure 20.13 · Typical associated apparatus potential "
                "equalization (earthing) system. Note The screen may be "
                "connected instead to the intrinsically safe circuit earth "
                "bar but the above connection is preferred.",
                "Sơ đồ thiết bị liên quan có cuộn biến áp, cầu chì Fuse trên "
                "đường Supply và màn che Screen (Note). Mạch an toàn nội tại "
                "ở bên trái được nối đất riêng tới thanh đất an toàn nội tại "
                "cách ly với kim loại địa phương, trong khi khung Frame và "
                "màn che nối tới thanh đất chung General earth (potential "
                "equalization) bar. Cả hai thanh đều có đường dẫn tới thanh "
                "đất chính phòng đóng cắt, với ghi chú về vị trí nối gần máy "
                "biến áp nhất",
                "Diagram of the associated apparatus showing transformer "
                "windings, a Fuse on the Supply line and the Screen (Note). "
                "The intrinsically safe circuit is earthed to a separate "
                "intrinsically safe earth bar insulated from local metalwork, "
                "while the Frame and screen join the General earth "
                "(potential equalization) bar. Both bars run to the main "
                "(switch room) earth bar, with the note on connecting as close "
                "to the main supply transformer as possible")


# ------------------------------------------------------------------ 20.14

@_reg
def fig_f2014():
    """Figure 20.14 - intrinsically safe circuit earth connection."""
    w, h = 680, 400
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Supply, F1 and transformer with the screen.
    o.append(T(90, 125, "Electrical", 7.0, anchor="end", color=INK))
    o.append(T(90, 134, "supply", 7.0, anchor="end", color=INK))
    wire(o, [(60, 150), (210, 150)], 1.2)
    wire(o, [(60, 185), (210, 185)], 1.2)
    o.append(_circle(130, 150, 3.6, fill=PAPER, sw=1.0))
    wire(o, [(126, 154), (134, 146)], 1.0)
    o.append(T(130, 135, "F1", 7.4, color=INK))
    zig(o, (210, 140), (210, 190), teeth=4, amp=4.0)
    zig(o, (240, 140), (240, 190), teeth=4, amp=4.0)
    wire(o, [(222, 140), (222, 190)], 1.4)
    wire(o, [(226, 140), (226, 190)], 1.4)
    wire(o, [(210, 150), (190, 150)], 1.0)
    wire(o, [(210, 185), (190, 185)], 1.0)
    wire(o, [(210, 190), (240, 190)], 1.0)
    wire(o, [(240, 150), (258, 150)], 1.0)
    wire(o, [(258, 130), (258, 200)], 1.8)
    for yy in (136, 146, 156, 166, 176, 186):
        wire(o, [(254, yy), (262, yy - 4)], 0.7)

    # V across the screen and the limiting resistor R.
    wire(o, [(275, 150), (275, 185)], 0.9)
    _tip(o, 275, 150, "up")
    _tip(o, 275, 185, "down")
    o.append(IT(285, 170, "V", 8.6, color=INK))
    wire(o, [(258, 150), (360, 150)], 1.2)
    zig(o, (360, 150), (400, 150), teeth=4, amp=3.5)
    o.append(IT(380, 140, "R", 8.6, color=INK))
    wire(o, [(400, 150), (510, 150)], 1.2)
    wire(o, [(510, 150), (510, 200)], 1.2)
    wire(o, [(510, 200), (320, 200)], 1.2)

    # The three faults and the possible spark.
    _fault(o, 345, 150, 3.8)
    o.append(T(345, 108, "(1) Possible secondary/screen", 7.0, color=INK))
    o.append(T(345, 117, "fault", 7.0, color=INK))
    wire(o, [(345, 122), (345, 145)], 0.8)
    _fault(o, 510, 185, 3.8)
    o.append(T(555, 150, "(2) Possible field", 7.0, color=INK))
    o.append(T(555, 159, "wiring/earth fault", 7.0, color=INK))
    wire(o, [(550, 162), (514, 180)], 0.8)
    _fault(o, 320, 200, 3.8)
    o.append(T(335, 215, "Possible spark (3)", 7.0, color=INK))
    wire(o, [(345, 210), (324, 203)], 0.8)
    o.append(T(420, 188, "(Note)", 7.0, color=INK))

    # Earth-bar connections.
    wire(o, [(258, 200), (258, 240), (400, 240), (400, 270)], 1.1)
    _tip(o, 400, 270, "down")
    o.append(T(400, 290, "To intrinsically safe", 7.0, color=INK))
    o.append(T(400, 299, "circuit earth bar", 7.0, color=INK))
    wire(o, [(240, 190), (240, 270)], 1.1)
    _tip(o, 240, 270, "down")
    o.append(T(240, 290, "To general", 7.0, color=INK))
    o.append(T(240, 299, "earth bar", 7.0, color=INK))

    return _fig(svg(w, h, "".join(o), esc("Figure 20.14")),
                "Hình 20.14 · Sử dụng kết nối cân bằng thế (đất) của mạch an "
                "toàn nội tại. Ghi chú: Nếu không có kết nối này, các sự cố "
                "(1) và (2) sẽ nối tắt R và tia lửa (3) sẽ có khả năng gây "
                "cháy. Với kết nối này, sự cố (2) không có tác dụng và sự cố "
                "(1) gây đứt F1 bằng cách nối tắt cuộn thứ cấp. Do đó tia lửa "
                "không bao giờ có khả năng gây cháy",
                "Figure 20.14 · Use of intrinsically safe circuit potential "
                "equalization (earth) connection. Notes: Without this "
                "connection faults (1) and (2) would short circuit R and the "
                "spark (3) would be ignition capable. With this connection "
                "fault (2) has no effect and fault (1) causes rupture of F1 by "
                "short circuiting secondary. Thus the spark is never ignition "
                "capable",
                "Sơ đồ nguồn Electrical supply qua cầu chì F1 tới máy biến áp "
                "có màn che, điện áp V và điện trở hạn dòng R. Các sự cố (1) "
                "secondary/screen, (2) field wiring/earth và tia lửa Possible "
                "spark (3) được đánh dấu bằng vòng tròn tia lửa. Nhãn (Note) "
                "chỉ ra kết nối đất: một đường tới thanh đất mạch an toàn nội "
                "tại và một đường tới thanh đất chung",
                "Circuit diagram from the Electrical supply through F1 to a "
                "transformer with its screen, voltage V and limiting resistor "
                "R. Faults (1) secondary/screen, (2) field wiring/earth and a "
                "Possible spark (3) are marked with spark circles. A (Note) "
                "marks the earthing connections, one to the intrinsically safe "
                "circuit earth bar and one to the general earth bar")


# ------------------------------------------------------------------ 20.15

@_reg
def fig_f2015():
    """Figure 20.15 - intrinsically safe circuit bonded in hazardous area."""
    w, h = 680, 520
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # ---- upper diagram -------------------------------------------------
    wire(o, [(300, 35), (300, 220)], 1.0, dash="4 3")
    o.append(T(210, 42, "Non-hazardous", 7.0, color=INK))
    o.append(T(210, 51, "area", 7.0, color=INK))
    o.append(T(420, 42, "Hazardous", 7.0, color=INK))
    o.append(T(420, 51, "area", 7.0, color=INK))
    o.append(T(100, 80, "Certified associated", 6.8, color=INK))
    o.append(T(100, 89, "apparatus (Note 1)", 6.8, color=INK))
    o.append(_rect(60, 95, 80, 45, fill=PAPER, sw=1.2))
    wire(o, [(60, 108), (140, 108)], 1.0)
    wire(o, [(60, 128), (140, 128)], 1.0)
    wire(o, [(140, 108), (520, 108)], 1.2)
    wire(o, [(140, 128), (520, 128)], 1.2)
    wire(o, [(140, 113), (525, 113)], 0.8, dash="3 2")
    wire(o, [(140, 123), (525, 123)], 0.8, dash="3 2")
    o.append(T(330, 76, "Screened interconnecting cable", 7.0, color=INK))
    wire(o, [(330, 82), (330, 104)], 0.8)
    o.append(T(555, 100, "Cable screen cut back", 6.8, color=INK))
    o.append(T(555, 109, "and insulated (Note 2)", 6.8, color=INK))
    wire(o, [(552, 114), (528, 116)], 0.8)
    o.append(_rect(545, 100, 28, 36, fill=PAPER, sw=1.1))
    _fault(o, 559, 118, 3.0)
    wire(o, [(573, 118), (605, 118)], 1.0)
    o.append(_rect(605, 100, 55, 50, fill=PAPER, sw=1.2))
    for yy in (130, 138, 146):
        wire(o, [(610, yy), (655, yy)], 0.6)
    wire(o, [(559, 136), (559, 185), (610, 185), (610, 150)], 0.9,
         dash="3 2")
    o.append(T(610, 165, "Thermocouple", 6.8, color=INK))
    o.append(T(610, 174, "welded to local", 6.8, color=INK))
    o.append(T(610, 183, "steelwork (e.g.,", 6.8, color=INK))
    o.append(T(610, 192, "vessel)", 6.8, color=INK))
    o.append(T(430, 205, "Cable screen connected to PE system/bonded", 6.8,
               color=INK))
    o.append(T(430, 214, "local to thermocouple (in TC termination", 6.8,
               color=INK))
    o.append(T(430, 223, "chamber)", 6.8, color=INK))
    wire(o, [(470, 200), (558, 136)], 0.8)

    # ---- lower diagram -------------------------------------------------
    wire(o, [(300, 280), (300, 490)], 1.0, dash="4 3")
    o.append(T(210, 285, "Non-hazardous", 6.8, color=INK))
    o.append(T(210, 294, "area", 6.8, color=INK))
    o.append(T(420, 285, "Hazardous", 6.8, color=INK))
    o.append(T(420, 294, "area", 6.8, color=INK))
    o.append(T(105, 330, "Non-hazardous area", 6.8, color=INK))
    o.append(T(105, 339, "certified associated", 6.8, color=INK))
    o.append(T(105, 348, "apparatus (Note 3)", 6.8, color=INK))
    o.append(_rect(60, 360, 80, 45, fill=PAPER, sw=1.2))
    wire(o, [(140, 372), (430, 372)], 1.2)
    wire(o, [(140, 392), (430, 392)], 1.2)
    wire(o, [(140, 377), (430, 377)], 0.8, dash="3 2")
    wire(o, [(140, 387), (430, 387)], 0.8, dash="3 2")
    o.append(T(285, 360, "Screened interconnecting cable", 6.8, color=INK))
    o.append(T(465, 330, "Intrinsically safe", 6.8, color=INK))
    o.append(T(465, 339, "apparatus (Note 4)", 6.8, color=INK))
    o.append(_rect(430, 355, 70, 45, fill=PAPER, sw=1.2))
    wire(o, [(500, 372), (560, 372)], 1.2)
    wire(o, [(500, 392), (560, 392)], 1.2)
    wire(o, [(500, 377), (560, 377)], 0.8, dash="3 2")
    wire(o, [(500, 387), (560, 387)], 0.8, dash="3 2")
    o.append(_rect(560, 360, 26, 36, fill=PAPER, sw=1.1))
    _fault(o, 573, 379, 3.0)
    wire(o, [(586, 379), (612, 379)], 1.0)
    o.append(_rect(612, 358, 52, 42, fill=PAPER, sw=1.2))
    for yy in (385, 392, 399):
        wire(o, [(616, yy), (660, yy)], 0.6)
    for k, line in enumerate(("Intrinsically safe circuit",
                              "and screened connected to PE",
                              "conductor/bonded in non-hazardous",
                              "area")):
        o.append(T(180, 420 + k * 9, line, 6.8, color=INK))
    o.append(T(350, 420, "Cable screen cut back and", 6.8, color=INK))
    o.append(T(350, 429, "insulated (Note 2)", 6.8, color=INK))
    wire(o, [(352, 416), (438, 388)], 0.8)
    for k, line in enumerate(("Cable screen connected to PE",
                              "system/bonding local to",
                              "thermocouple (TC termination",
                              "chamber)")):
        o.append(T(520, 425 + k * 9, line, 6.8, color=INK))
    wire(o, [(520, 421), (573, 383)], 0.8)
    for k, line in enumerate(("Screened interconnecting cable",
                              "(screen not connected to",
                              "main cable screen)")):
        o.append(T(430, 475 + k * 9, line, 6.8, color=INK))
    for k, line in enumerate(("Thermocouple welded to local",
                              "steel work (e.g., vessel)")):
        o.append(T(610, 480 + k * 9, line, 6.8, color=INK))
    o.append(T(100, 375, "PE", 6.8, color=INK))

    return _fig(svg(w, h, "".join(o), esc("Figure 20.15")),
                "Hình 20.15 · Mạch an toàn nội tại được liên kết trong vùng "
                "nguy hiểm. Ghi chú: (1) Thiết bị liên quan phải cung cấp sự "
                "cách ly galvanic đầy đủ (2) Màn che cáp phải liên tục (nếu "
                "dùng hai đoạn cáp thì các màn che phải được nối với nhau) và "
                "chỉ được nối với hệ thống PE/đất tại vị trí gần nhiệt kế "
                "(3) Thiết bị liên quan không cần cung cấp sự cách ly "
                "galvanic đầy đủ (4) Thiết bị an toàn nội tại phải cung cấp "
                "sự cách ly galvanic đầy đủ",
                "Figure 20.15 · Intrinsically safe circuit bonded in the "
                "hazardous area. Notes: (1) Associated apparatus must provide "
                "full galvanic, isolation (2) Cable screen must be continuous "
                "(if two lengths of cable are used screens must be connected "
                "together) and connected to PE system/earth only local to the "
                "thermocouple (3) Associated apparatus need not provide full "
                "galvanic isolation (4) Intrinsically safe apparatus must "
                "provide full galvanic isolation",
                "Hai sơ đồ cáp nối giữa vùng không nguy hiểm và vùng nguy hiểm. "
                "Sơ đồ trên: thiết bị liên quan được chứng nhận nối bằng cáp "
                "có màn che tới nhiệt kế hàn vào kết cấu thép tại chỗ; màn che "
                "được cắt và cách điện ở đầu cáp và chỉ nối PE tại buồng đầu "
                "cuối nhiệt kế. Sơ đồ dưới: thiết bị liên quan và thiết bị an "
                "toàn nội tại đều được chứng nhận, với màn che cáp thứ hai "
                "không nối vào màn che cáp chính; màn che được nối PE/liên "
                "kết tại chỗ ở vùng không nguy hiểm và tại nhiệt kế",
                "Two cable diagrams crossing between the non-hazardous and "
                "hazardous areas. Upper: certified associated apparatus links "
                "by screened interconnecting cable to a thermocouple welded to "
                "local steelwork; the screen is cut back and insulated and "
                "connected to PE only in the thermocouple termination chamber. "
                "Lower: certified associated apparatus and intrinsically safe "
                "apparatus are linked by screened cable whose screen is not "
                "connected to the main cable screen; the circuit and screen "
                "are bonded to the PE conductor in the non-hazardous area and "
                "locally to the thermocouple")


# ------------------------------------------------------------------ 20.16

@_reg
def fig_f2016():
    """Figure 20.16 - circuit with more than one operational earth."""
    w, h = 680, 430
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Area boundary and the certified associated apparatus.
    wire(o, [(250, 35), (250, 215)], 1.0, dash="4 3")
    o.append(T(190, 45, "Non-hazardous", 7.2, color=INK))
    o.append(T(190, 54, "area", 7.2, color=INK))
    o.append(T(300, 45, "Hazardous", 7.2, color=INK))
    o.append(T(300, 54, "area", 7.2, color=INK))
    o.append(_rect(60, 90, 80, 70, fill=PAPER, sw=1.2))
    _dot(o, 78, 105)
    _dot(o, 78, 145)
    o.append(T(100, 180, "Certified associated", 6.8, color=INK))
    o.append(T(100, 189, "apparatus", 6.8, color=INK))

    # Circuit conductors and the bonding conductor.
    wire(o, [(140, 105), (500, 105)], 1.2)
    wire(o, [(140, 145), (500, 145)], 1.2)
    _tip(o, 500, 105)
    _tip(o, 500, 145)
    o.append(T(320, 92, "Circuit conductors", 7.2, color=INK))
    wire(o, [(140, 160), (520, 175)], 1.2)
    o.append(T(300, 168, "Insulated bonding conductor", 7.0, color=INK))
    o.append(T(330, 200, "Insulated bonding conductor", 7.0, color=INK))
    o.append(_lt(330, 209, "(4 mm² minimum and <100m long)", 7.0,
                 color=INK))

    # Insulated bonding system earth bar.
    o.append(_rect(205, 165, 14, 70, fill=PAPER, sw=1.2))
    _dot(o, 212, 175)
    _dot(o, 212, 225)
    o.append(T(195, 250, "Insulated bonding", 6.8, anchor="end",
               color=INK))
    o.append(T(195, 259, "system earth bar", 6.8, anchor="end",
               color=INK))
    wire(o, [(212, 235), (212, 260)], 1.1)
    _tip(o, 212, 260, "down")
    o.append(T(212, 285, "To main PE/bonding", 6.8, color=INK))
    o.append(T(212, 294, "connection", 6.8, color=INK))
    o.append(T(212, 303, "(switch room earth bar)", 6.8, color=INK))

    # Vessel, conductivity process and conducting fluid.
    o.append(_rect(520, 95, 100, 95, fill=PAPER, sw=1.2))
    wire(o, [(500, 105), (570, 105), (570, 122)], 1.1)
    _dot(o, 570, 122)
    o.append(T(610, 105, "Conductivity", 6.8, color=INK))
    o.append(T(610, 114, "process", 6.8, color=INK))
    o.append(T(570, 175, "Conducting fluid", 6.8, color=INK))
    o.append(T(570, 205, "Vessel", 7.0, color=INK))
    o.append(_rect(500, 160, 20, 20, fill=PAPER, sw=1.1))
    wire(o, [(504, 168), (516, 168)], 0.8)
    wire(o, [(504, 174), (516, 174)], 0.8)
    o.append(T(480, 250, "Increased safety", 6.8, color=INK))
    o.append(T(480, 259, "terminal", 6.8, color=INK))
    o.append(T(480, 268, "in enclosure", 6.8, color=INK))

    return _fig(svg(w, h, "".join(o), esc("Figure 20.16")),
                "Hình 20.16 · Mạch có nhiều hơn một điểm đất hoạt động",
                "Figure 20.16 · Circuit with more than one operational earth",
                "Sơ đồ mạch có hai điểm đất hoạt động. Thiết bị liên quan "
                "được chứng nhận ở vùng không nguy hiểm nối dây dẫn mạch tới "
                "bình chứa ở vùng nguy hiểm, nơi có quy trình đo độ dẫn với "
                "cầu đ an toàn tăng cường trong vỏ bọc và chất lỏng dẫn điện. "
                "Đường dẫn liên kết cách điện chạy tới thanh đất hệ thống "
                "liên kết cách điện rồi tới điểm nối PE/liên kết chính "
                "phòng đóng cắt, có nhãn 4 mm² minimum and <100m long",
                "Diagram of a circuit with two operational earths. Certified "
                "associated apparatus in the non-hazardous area runs circuit "
                "conductors to a vessel in the hazardous area, where a "
                "conductivity process uses an increased safety terminal in an "
                "enclosure and conducting fluid. An insulated bonding "
                "conductor runs to the insulated bonding system earth bar and "
                "then to the main PE/bonding connection, labelled 4 mm² "
                "minimum and <100m long")
