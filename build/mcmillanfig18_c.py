# -*- coding: utf-8 -*-
"""Vector redraws of Figures 18.14-18.17 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 18 "Installations in explosive
atmospheres of gas, vapour, mist and dust".

The four drawings are simplified vector redraws of the rendered pages p543,
p544 and p552. Fig. 18.14 is the extruded bedded cable cross-section and
Fig. 18.15 the tape bedded cable cross-section, following the verified Survey C
label sets exactly (including the printed straight-apostrophe form of the
'O' ring on Fig. 18.16). Fig. 18.16 is the longitudinal compound filled gland
with its compound seal, and Fig. 18.17 is the t_e time curve with L-shaped
axes, non-uniform log-style ticks, the single falling curve, the Note 1 and
(Note 2) in-figure annotations and both printed caption Notes verbatim.

Every callable returns the standard five-tuple through
``mcmillanfig18_common._fig()`` and is registered in ``FIGS`` via ``@_reg``.
"""
import math

from mcmillanfig18_common import (INK, PAPER, T, _circle, _defs, _fig,
                                  _line, _path, _poly, _rect, esc, hatch,
                                  make_registry, wire)
from vfig import svg

FIGS, _reg = make_registry()


# ------------------------------------------------------------------ helpers

def _ring_hatch(o, cx, cy, r_in, r_out, n=56, color=INK):
    """Short slanted strokes around a circular annulus (hatched armour)."""
    for i in range(n):
        a = 2.0 * math.pi * i / n
        x1 = cx + r_in * math.cos(a)
        y1 = cy + r_in * math.sin(a)
        x2 = cx + r_out * math.cos(a + 0.055)
        y2 = cy + r_out * math.sin(a + 0.055)
        wire(o, [(x1, y1), (x2, y2)], 0.7, color)


def _ring_pt(cx, cy, r, deg):
    """A point on a circle; deg measured counterclockwise from the right."""
    a = math.radians(deg)
    return (cx + r * math.cos(a), cy - r * math.sin(a))


def _cond(o, cx, cy, r, core):
    """A white insulated conductor with its small dark central core."""
    o.append(_circle(cx, cy, r, fill=PAPER, sw=1.0))
    o.append(_circle(cx, cy, core, fill=INK, sw=0, color=INK))


def _lead(o, pts):
    wire(o, pts, 0.8)


def _arrow_head(o, x, y, dx, dy, color=INK):
    """A small solid triangular arrowhead at (x, y), pointing along (dx, dy)."""
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    o.append(_poly([(x, y),
                    (x - ux * 8 + nx * 3.4, y - uy * 8 + ny * 3.4),
                    (x - ux * 8 - nx * 3.4, y - uy * 8 - ny * 3.4)],
                   fill=color, sw=0, close=True))


# ------------------------------------------------------------------ 18.14

@_reg
def fig_f1814():
    """Figure 18.14 - extruded bedded cable cross-section."""
    w, h = 680, 360
    cx, cy = 330, 180
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Armour: outer hatched annulus with dashed concentric lines.
    o.append(_circle(cx, cy, 126, fill=PAPER, sw=1.3))
    _ring_hatch(o, cx, cy, 117, 126, n=64)
    for r in (118, 122, 126):
        o.append(_circle(cx, cy, r, fill="none", sw=0.6, color=INK,
                         dash="3 2"))
    # Sheath and extruded bedding rings.
    o.append(_circle(cx, cy, 116, fill=PAPER, sw=1.1))
    o.append(_circle(cx, cy, 112, fill=PAPER, sw=0.8, color=INK, dash="3 2"))
    # Thick black annular solid-filler region.
    o.append(_circle(cx, cy, 106, fill=INK, sw=0))

    for x, y, r, c in ((330, 102, 27, 8), (262, 142, 27, 8),
                       (398, 142, 27, 8), (330, 180, 16, 5),
                       (270, 228, 27, 8), (390, 228, 27, 8)):
        _cond(o, x, y, r, c)

    # Five leader labels (Survey C label set).
    o.append(T(170, 60, "Armour", 7.4, anchor="end"))
    _lead(o, [(176, 62), _ring_pt(cx, cy, 121, 150)])

    o.append(T(170, 146, "Sheath", 7.4, anchor="end"))
    _lead(o, [(176, 146), (215, 160)])

    o.append(T(170, 266, "Solid fillers", 7.4, anchor="end"))
    _lead(o, [(176, 263), (250, 214)])

    o.append(T(490, 78, "Conductors", 7.4, anchor="start"))
    _lead(o, [(486, 82), (416, 120)])

    for s, y in (("Extruded", 258), ("bedding and", 268), ("fillers", 278)):
        o.append(T(490, y, s, 7.4, anchor="start"))
    _lead(o, [(486, 268), (427, 236)])

    return _fig(svg(w, h, "".join(o), esc("Figure 18.14")),
                "Hình 18.14 · Cáp bọc đùn ép",
                "Figure 18.14 · Extruded bedded cable",
                "Mặt cắt ngang hình tròn của cáp. Vòng giáp ngoài cùng được "
                "gạch chéo và có các đường tròn đồng tâm đứt nét; bên trong là "
                "vỏ bọc mỏng và vòng lớp lót đùn ép cũng đứt nét. Vùng hình "
                "nhẫn đen đặc là vật liệu lấp đầy chứa sáu dây dẫn tròn màu "
                "trắng, mỗi dây có lõi đen nhỏ ở giữa: một dây ở đỉnh, hai dây "
                "phía trên trái và phải, một dây ở chính giữa và hai dây phía "
                "dưới trái và phải. Năm nhãn chỉ dẫn bằng đường gắn là Armour "
                "ở trên trái, Sheath ở bên trái, Solid fillers ở dưới trái, "
                "Conductors ở trên phải và Extruded bedding and fillers ở dưới "
                "phải",
                "A circular cable cross-section. The outer armour ring is "
                "hatched with dashed concentric lines; inside it lie a thin "
                "sheath and a dashed extruded-bedding ring. A thick black "
                "annular solid-filler region holds six white circular "
                "conductors, each with a small dark central core: one at the "
                "top, upper-left and upper-right, one at the centre and two at "
                "the lower-left and lower-right. Five leader labels read "
                "Armour at upper left, Sheath at left, Solid fillers at lower "
                "left, Conductors at upper right and Extruded bedding and "
                "fillers at lower right")


# ------------------------------------------------------------------ 18.15

@_reg
def fig_f1815():
    """Figure 18.15 - tape bedded cable cross-section."""
    w, h = 680, 410
    cx, cy = 330, 200
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Armour and sheath.
    o.append(_circle(cx, cy, 130, fill=PAPER, sw=1.3))
    _ring_hatch(o, cx, cy, 121, 130, n=66)
    for r in (122, 126, 130):
        o.append(_circle(cx, cy, r, fill="none", sw=0.6, color=INK,
                         dash="3 2"))
    o.append(_circle(cx, cy, 120, fill=PAPER, sw=1.1))
    # Black core in which the conductors and spiral tape band are packed.
    o.append(_circle(cx, cy, 112, fill=INK, sw=0))

    # Spiral tape bedding drawn as a thick curved band behind the conductors.
    pts = []
    steps = 200
    for i in range(steps + 1):
        t = 2.6 * math.pi * i / float(steps)
        r = 18.0 + 92.0 * (t / (2.6 * math.pi))
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    wire(o, pts, 2.6, color="#c9c2b2")

    # Sixteen conductors: one centre, five inner, ten outer.
    _cond(o, cx, cy, 15, 5)
    for k in range(5):
        deg = 18 + 72 * k
        x, y = _ring_pt(cx, cy, 38, deg)
        _cond(o, x, y, 20, 6)
    for k in range(10):
        deg = 36 * k
        x, y = _ring_pt(cx, cy, 88, deg)
        _cond(o, x, y, 22, 7)

    # Only four labels (Survey C label set).
    o.append(T(150, 62, "Tape bedding", 7.4, anchor="end"))
    _lead(o, [(156, 66), (261, 142)])

    for s, y in (("Fillers: solid, hollow or", 198),
                 ("non-existent", 208)):
        o.append(T(150, y, s, 7.4, anchor="end"))
    _lead(o, [(156, 210), (267, 194)])

    o.append(T(500, 90, "Armour", 7.4, anchor="start"))
    _lead(o, [(496, 94), (426, 120)])

    o.append(T(500, 190, "Sheath", 7.4, anchor="start"))
    _lead(o, [(496, 192), (448, 200)])

    return _fig(svg(w, h, "".join(o), esc("Figure 18.15")),
                "Hình 18.15 · Cáp bọc băng quấn",
                "Figure 18.15 · Tape bedded cable",
                "Mặt cắt ngang hình tròn lớn hơn và dày đặc hơn. Vòng giáp "
                "ngoài gạch chéo và vỏ bọc bao quanh lõi đen, trong đó khoảng "
                "mười sáu dây dẫn tròn có lõi đen nhỏ được xếp chặt, ngăn cách "
                "nhau bằng một dải băng lót quấn xoắn ốc dày với các túi vật "
                "liệu lấp đầy màu đen nhỏ giữa các dây. Chỉ có bốn nhãn: Tape "
                "bedding ở trên trái chỉ vào dải xoắn ốc, Fillers: solid, "
                "hollow or non-existent ở bên trái gồm hai dòng, Armour ở trên "
                "phải và Sheath ở bên phải. Không có nhãn Conductors cũng "
                "không có nhãn Extruded bedding and fillers",
                "A larger, more crowded circular cable cross-section. A "
                "hatched outer armour ring and sheath enclose a black core in "
                "which about sixteen white conductors with small dark central "
                "cores are tightly packed, separated by a thick spiral tape "
                "bedding band with small black filler pockets between them. "
                "Four labels only: Tape bedding at upper left pointing to the "
                "spiral band, Fillers: solid, hollow or non-existent on the "
                "left over two lines, Armour at upper right and Sheath at "
                "right. There is no Conductors label and no Extruded bedding "
                "and fillers label")


# ------------------------------------------------------------------ 18.16

@_reg
def fig_f1816():
    """Figure 18.16 - typical compound filled gland with compound seal."""
    w, h = 680, 320
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Enclosure wall and stepped, screwed gland body.
    o.append(_rect(88, 96, 16, 140, fill=PAPER, sw=1.1))
    hatch(o, 88, 96, 16, 140, step=7, color="#9a9a9a")
    for x, y, bw, bh in ((104, 126, 86, 80), (190, 116, 110, 100),
                         (300, 126, 100, 80), (400, 132, 30, 68)):
        o.append(_rect(x, y, bw, bh, fill=PAPER, sw=1.1))
        for k in range(-bh, bw, 7):
            x0, y0 = x + k, y + bh
            x1, y1 = x + k + bh, y
            if x0 < x:
                y0 -= x - x0
                x0 = x
            if x1 > x + bw:
                y1 += x1 - (x + bw)
                x1 = x + bw
            if y0 > y + bh or y1 < y:
                continue
            o.append(_line(x0, y0, x1, y1, sw=0.6, color="#9a9a9a"))

    # Entry thread at left and armour clamp thread at upper right.
    for x in range(108, 186, 9):
        wire(o, [(x, 126), (x + 5, 118)], 0.9)
        wire(o, [(x, 206), (x + 5, 214)], 0.9)
    for x in range(348, 398, 9):
        wire(o, [(x, 126), (x + 5, 118)], 0.9)
        wire(o, [(x, 206), (x + 5, 214)], 0.9)

    # Metal encapsulant thimble at the upper left.
    o.append(_rect(148, 108, 48, 18, fill=PAPER, sw=1.0))
    hatch(o, 148, 108, 48, 18, step=6, color="#9a9a9a")

    # Rectangular compound filling block.
    o.append(_rect(205, 138, 80, 56, fill="#cfcabf", sw=1.0))

    # Insulated conductors running through the centre.
    for y in (156, 166, 176):
        wire(o, [(104, y), (420, y)], 1.2)
    # Tape or extruded bedding layer around the conductors.
    for y in (150, 182):
        wire(o, [(300, y), (432, y)], 0.8, color="#777777")

    # Conical compound seal at the cable mouth with its flamepaths.
    o.append(_poly([(284, 142), (326, 158), (326, 174), (284, 190)],
                   fill="#cfcabf", sw=1.0, close=True))
    _lead(o, [(284, 142), (326, 158)])
    _lead(o, [(284, 190), (326, 174)])

    # Two O rings in the gland body.
    for x, y in ((352, 130), (352, 202)):
        o.append(_circle(x, y, 3.6, fill=PAPER, sw=1.0))

    # Weatherseal collar and the blank cable with its rounded right end.
    o.append(_rect(404, 130, 28, 68, fill=PAPER, sw=1.1))
    o.append(_path("M420,120 L600,120 A46,46 0 0 1 600,212 L420,212 Z",
                   fill=PAPER, sw=1.2))
    o.append(_line(420, 166, 620, 166, sw=0.6, color="#999999"))

    # Top labels.
    for s, y in (("Metal encapsulant", 40), ("thimble", 49)):
        o.append(T(130, y, s, 7.2))
    _lead(o, [(170, 56), (196, 108)])
    for s, y in (("Enclosure entry", 78), ("thread", 87)):
        o.append(T(120, y, s, 7.2))
    _lead(o, [(150, 94), (166, 126)])
    o.append(T(290, 52, "Filling compound", 7.2))
    _lead(o, [(290, 58), (250, 136)])
    o.append(T(440, 52, "Armour clamp (if required)", 7.2))
    _lead(o, [(440, 58), (386, 116)])
    o.append(T(560, 76, "Weatherseal", 7.2))
    _lead(o, [(558, 82), (418, 126)])
    o.append(T(640, 108, "Cable", 7.2))
    _lead(o, [(636, 114), (586, 124)])

    # Bottom labels.
    for s, y in (("Flamepaths (if flameproof", 268), ("gland)", 277)):
        o.append(T(150, y, s, 7.2))
    _lead(o, [(170, 262), (286, 212)])
    o.append(T(330, 274, "Insulated conductors", 7.2))
    _lead(o, [(330, 268), (300, 184)])
    for s, y in (("Tape or extruded", 274), ("bedding", 283)):
        o.append(T(520, y, s, 7.2))
    _lead(o, [(520, 268), (424, 184)])
    o.append(T(340, 300, "'O' ring", 7.2))
    _lead(o, [(340, 294), (352, 206)])

    return _fig(svg(w, h, "".join(o), esc("Figure 18.16")),
                "Hình 18.16 · Đầu nối điển hình chứa hợp chất trám kín",
                "Figure 18.16 · Typical compound filled gland",
                "Mặt cắt dọc của đầu nối chứa hợp chất trám kín. Cáp lớn để "
                "trắng đi vào từ bên phải và kết thúc bên trái trong vỏ; thân "
                "đầu nối được gạch chéo với profile bậc thang có ren. Khối chữ "
                "nhật tô đậm ở giữa là Filling compound, còn đầu cáp có lớp "
                "trám hình nón tạo thành Flamepaths (if flameproof gland). "
                "Dây dẫn đi xuyên tâm với lớp Tape or extruded bedding mỏng "
                "bao quanh. Các vòng tròn nhỏ trong thân là 'O' ring. Mười "
                "nhãn đầy đủ là Metal encapsulant thimble, Enclosure entry "
                "thread, Filling compound, Armour clamp (if required), "
                "Weatherseal, Cable, Insulated conductors, Tape or extruded "
                "bedding, Flamepaths (if flameproof gland) và 'O' ring",
                "A longitudinal cross-section of a compound filled gland. A "
                "large blank cable enters from the right and terminates to "
                "the left inside the enclosure; the hatched gland body has a "
                "stepped, screwed profile. A shaded rectangular block in the "
                "centre is the Filling compound, and a conical compound seal "
                "at the cable mouth forms the Flamepaths (if flameproof "
                "gland). Insulated conductors run through the centre inside a "
                "thin Tape or extruded bedding layer. Small circles in the "
                "gland body are the 'O' ring. All ten labels are present: "
                "Metal encapsulant thimble, Enclosure entry thread, Filling "
                "compound, Armour clamp (if required), Weatherseal, Cable, "
                "Insulated conductors, Tape or extruded bedding, Flamepaths "
                "(if flameproof gland) and 'O' ring")


# ------------------------------------------------------------------ 18.17

@_reg
def fig_f1817():
    """Figure 18.17 - typical t_e time curve with its two printed Notes."""
    w, h = 680, 330
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # L-shaped axes with short arrowless ends.
    wire(o, [(120, 280), (120, 60)], 1.1)
    wire(o, [(120, 280), (560, 280)], 1.1)

    # Y axis: log-style, non-uniform ticks with minor ticks between.
    for yy in (88, 160, 208, 240, 270):
        wire(o, [(116, yy), (104, yy)], 0.9)
    for lab, yy in (("40", 88), ("20", 160), ("10", 208),
                    ("5", 240), ("2", 270)):
        o.append(T(98, yy + 2.4, lab, 7.0, anchor="end"))
    for yy in (108, 128, 184, 226, 254):
        wire(o, [(116, yy), (109, yy)], 0.7)
    o.append(T(62, 170, "tₑ time", 7.4))
    o.append(T(62, 182, "(Secs)", 7.4))

    # X axis: evenly spaced labelled ticks 3-10, tiny unlabeled ticks before.
    xmap = {v: 200 + (v - 3) * 50 for v in range(3, 11)}
    for v in range(3, 11):
        x = xmap[v]
        wire(o, [(x, 280), (x, 284)], 0.9)
        o.append(T(x, 294, str(v), 7.0))
    for x in (165, 178, 191):
        wire(o, [(x, 280), (x, 283)], 0.6)
    o.append(T(375, 314, "Iₐ/Iₙ", 7.6))

    # Single smooth falling curve: v = 5 + 20 exp(-0.8 (x - 3)).
    def y_of(v):
        if v >= 20:
            return 160.0 - (v - 20.0) / 20.0 * 72.0
        if v >= 10:
            return 208.0 - (v - 10.0) / 10.0 * 48.0
        return 240.0 - (v - 5.0) / 5.0 * 32.0

    pts = []
    for i in range(141):
        xv = 3.0 + 8.5 * i / 140.0
        v = 5.0 + 20.0 * math.exp(-0.8 * (xv - 3.0))
        pts.append((200.0 + (xv - 3.0) * 50.0, y_of(v)))
    wire(o, pts, 1.7)

    # Note 2 bracket from x = 3 to x = 8 with its two vertical drops.
    wire(o, [(200, 116), (450, 116)], 1.0)
    _arrow_head(o, 200, 116, -1, 0)
    _arrow_head(o, 450, 116, 1, 0)
    wire(o, [(200, 124), (200, 138)], 0.9)
    wire(o, [(450, 124), (450, 236)], 0.9)
    o.append(T(325, 108, "(Note 2)", 7.4))

    # Note 1 just above the flat tail with a short rightward leader.
    o.append(T(496, 230, "Note 1", 7.4, anchor="start"))
    wire(o, [(534, 228), (574, 228)], 0.9)

    return _fig(svg(w, h, "".join(o), esc("Figure 18.17")),
                "Hình 18.17 · Đường cong thời gian tₑ điển hình. Ghi chú: "
                "(1) Thời gian tₑ nhỏ hơn 5s không được phép. Do đó Iₐ/Iₙ >8 "
                "không được phép. (2) Phạm vi thông thường của tₑ là tỷ số "
                "Iₐ/Iₙ từ 3–8",
                "Figure 18.17 · Typical tₑ time curve. Notes: (1) tₑ times of "
                "less than 5s are not permitted. Thus Iₐ/Iₙ of >8 is not "
                "permitted. (2) Normal range of tₑ quotation is Iₐ/Iₙ ratio "
                "of 3–8",
                "Đồ thị có hai trục hình chữ L, trục tung bên trái mang nhãn "
                "tₑ time (Secs) trên hai dòng và các vạch không đều 2, 5, 10, "
                "20, 40 giây với khoảng cách 20 đến 40 lớn nhất, kèm các vạch "
                "phụ ngắn. Trục hoành mang nhãn Iₐ/Iₙ với các vạch 3 4 5 6 7 "
                "8 9 10 cách đều, trước vạch 3 có vài vạch nhỏ không nhãn và "
                "điểm gốc không ghi số. Một đường cong đen duy nhất bắt đầu "
                "tại x = 3 ở khoảng 25 giây, giảm dần lồi về x = 5, đến gối "
                "cong quanh x = 6–7 rồi nằm ngang ở khoảng 5 giây kéo dài tới "
                "x ≈ 11–12; không có điểm dữ liệu, vẽ lưới hay vùng tô. Phía "
                "trên đường cong, một giá kẹp có hai đầu mũi tên từ x = 3 đến "
                "x = 8 mang nhãn (Note 2) với hai đường thẳng đứng buông xuống "
                "giới hạn vùng tỷ số 3–8. Gần đuôi nằm ngang có nhãn Note 1 kèm "
                "đường gắn ngắn chạy sang phải. Chú giải có đầy đủ hai Ghi chú: "
                "tₑ dưới 5s không được phép, do đó Iₐ/Iₙ lớn hơn 8 không được "
                "phép, và phạm vi thông thường là tỷ số Iₐ/Iₙ từ 3–8",
                "A plot with L-shaped axes. The left vertical axis is labelled "
                "tₑ time (Secs) on two lines and carries non-uniform, "
                "log-style labelled ticks at 2, 5, 10, 20 and 40 seconds, the "
                "20-to-40 gap being the largest, with several short unlabeled "
                "minor ticks between them. The horizontal axis is labelled "
                "Iₐ/Iₙ with evenly spaced labelled ticks 3 4 5 6 7 8 9 10, a "
                "few tiny unlabeled ticks before 3 and an unlabeled origin. A "
                "single smooth unbroken black curve starts at x = 3 near 25 "
                "seconds, falls steeply and convexly past x = 5, bends at "
                "x = 6 to 7 and then runs essentially horizontal near 5 "
                "seconds out to about x = 11 to 12; there are no data points, "
                "markers, fill or gridlines. Above the curve a double-headed "
                "bracket runs from x = 3 to x = 8, labelled (Note 2), with a "
                "vertical drop at each end bounding the permitted 3 to 8 "
                "ratio range. Just above the flat tail, Note 1 has a short "
                "horizontal leader continuing rightward. The caption retains "
                "both printed Notes verbatim: tₑ times of less than 5s are "
                "not permitted, thus Iₐ/Iₙ of >8 is not permitted, and the "
                "normal range of tₑ quotation is an Iₐ/Iₙ ratio of 3–8")
