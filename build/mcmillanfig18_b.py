# -*- coding: utf-8 -*-
"""Vector redraws of Figures 18.7-18.13 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 18 "Installations in explosive
atmospheres of gas, vapour, mist and dust".

The seven drawings are simplified vector redraws of the rendered pages
p535-p542. Fig. 18.7 shows the three methods of local bonding and carries the
printed Note about cleaning paint and corrosion in its caption; Fig. 18.8 is
the stopper box longitudinal section; Fig. 18.9 the compound barrier at a
cable penetration; Fig. 18.10 the sandbox separation of areas A and B;
Fig. 18.11 the gland-plate segregation; Fig. 18.12 the trench sand barrier
with its 1 m min and 2 m min dimensions; Fig. 18.13 the two mineral-insulated
cable glands with their flamepaths. Printed English caption wording, the
in-figure labels and the Note are retained verbatim. Every callable returns
the standard five-tuple through ``mcmillanfig18_common._fig()`` and is
registered in ``FIGS`` via ``@_reg``.
"""
import math

from mcmillanfig18_common import (INK, PAPER, T, IT, _circle, _defs, _fig,
                                  _line, _path, _poly, _rect, esc, hatch,
                                  make_registry, wire)
from vfig import svg

FIGS, _reg = make_registry()


# ------------------------------------------------------------------ helpers

def _dot(o, x, y, r=1.8, color=INK):
    o.append(_circle(x, y, r, fill=color, sw=0, color=color))


def _breakV(o, x, y0, y1):
    """A wavy vertical break mark across a hatched strip."""
    pts = []
    for i in range(25):
        t = i / 24.0
        pts.append((x + 3.0 * math.sin(t * 4 * math.pi), y0 + (y1 - y0) * t))
    wire(o, pts, 1.1)


def _wavyH(o, x0, x1, y):
    pts = []
    for i in range(25):
        t = i / 24.0
        pts.append((x0 + (x1 - x0) * t, y + 3.0 * math.sin(t * 4 * math.pi)))
    wire(o, pts, 1.0)


def _lead(o, pts):
    """A thin leader line from a label to the artwork."""
    wire(o, pts, 0.8)


def _slab(o, x, y, w, h, step=7):
    o.append(_rect(x, y, w, h, fill=PAPER, sw=1.1))
    hatch(o, x, y, w, h, step=step)


# ------------------------------------------------------------------ 18.7

@_reg
def fig_f1807():
    """Figure 18.7 - three methods of local bonding."""
    w, h = 680, 310
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    for x, n in ((120, "1"), (350, "2"), (575, "3")):
        o.append(T(x, 24, n, 7.6))

    # ---- method 1: welded or brazed tag on the enclosure ----
    _slab(o, 120, 70, 12, 160, step=6)
    _breakV(o, 120, 70, 96)
    _breakV(o, 132, 204, 230)
    wire(o, [(96, 150), (164, 150)], 1.2)
    o.append(_rect(116, 143, 8, 14, fill=PAPER, sw=1.0))
    o.append(_rect(136, 143, 8, 14, fill=PAPER, sw=1.0))
    o.append(_rect(110, 144, 6, 12, fill=INK, sw=0))
    wire(o, [(116, 158), (116, 236), (146, 236)], 2.4, color=INK)
    wire(o, [(146, 236), (190, 272)], 1.0, color=INK)

    o.append(T(52, 60, "Metal", 7.0))
    o.append(T(52, 69, "enclosure", 7.0))
    _lead(o, [(82, 64), (120, 80)])
    o.append(T(160, 124, "Nuts", 7.0))
    _lead(o, [(152, 121), (140, 146)])
    _lead(o, [(152, 126), (140, 156)])
    o.append(T(52, 136, "Welded or", 7.0))
    o.append(T(52, 145, "brazed", 7.0))
    _lead(o, [(82, 140), (112, 148)])
    o.append(T(56, 184, "External earth", 7.0))
    o.append(T(56, 193, "terminal", 7.0))
    _lead(o, [(92, 186), (104, 160)])
    o.append(T(110, 250, "Earth tag", 7.0))
    _lead(o, [(124, 246), (118, 230)])
    o.append(T(180, 272, "Wire to", 7.0))
    o.append(T(180, 281, "local steelwork", 7.0))
    o.append(T(180, 290, "(note)", 7.0))
    _lead(o, [(150, 268), (174, 270)])

    # ---- method 2: star washer and earth tag ----
    _slab(o, 350, 70, 12, 160, step=6)
    _breakV(o, 350, 70, 96)
    _breakV(o, 362, 204, 230)
    wire(o, [(326, 155), (390, 155)], 1.2)
    o.append(_rect(352, 148, 8, 14, fill=PAPER, sw=1.0))
    o.append(_circle(372, 155, 5, fill=PAPER, sw=1.1))
    for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
        wire(o, [(372 + 4 * math.cos(a), 155 + 4 * math.sin(a)),
                 (372 + 7 * math.cos(a), 155 + 7 * math.sin(a))], 0.8)
    wire(o, [(356, 160), (366, 180), (384, 206)], 2.2, color=INK)
    wire(o, [(384, 206), (392, 224)], 1.0, color=INK)

    o.append(T(300, 60, "Metal", 7.0))
    o.append(T(300, 69, "enclosure", 7.0))
    _lead(o, [(332, 64), (352, 80)])
    o.append(T(410, 112, "Earth tag (note)", 7.0))
    _lead(o, [(386, 110), (362, 152)])
    o.append(T(430, 140, "Star or", 7.0))
    o.append(T(430, 149, "spring washer", 7.0))
    _lead(o, [(404, 144), (376, 152)])
    o.append(T(300, 186, "External", 7.0))
    o.append(T(300, 195, "earth", 7.0))
    o.append(T(300, 204, "terminal", 7.0))
    _lead(o, [(332, 188), (340, 160)])
    o.append(T(430, 180, "Nut", 7.0))
    _lead(o, [(418, 178), (378, 162)])

    # ---- method 3: fixing bolt between local steelwork and enclosure ----
    _slab(o, 516, 70, 12, 160, step=6)
    _slab(o, 540, 70, 12, 160, step=6)
    for x in (516, 528, 540, 552):
        _breakV(o, x, 70, 96)
        _breakV(o, x, 204, 230)
    wire(o, [(500, 155), (574, 155)], 1.2)
    o.append(_rect(522, 148, 8, 14, fill=PAPER, sw=1.0))
    o.append(_circle(536, 155, 5, fill=PAPER, sw=1.1))
    o.append(_rect(560, 148, 8, 14, fill=PAPER, sw=1.0))

    o.append(T(488, 100, "Local plant", 7.0))
    o.append(T(488, 109, "steel work", 7.0))
    o.append(T(488, 118, "(note)", 7.0))
    _lead(o, [(518, 112), (518, 132)])
    o.append(T(612, 90, "Metal", 7.0))
    o.append(T(612, 99, "enclosure", 7.0))
    o.append(T(612, 108, "(Note)", 7.0))
    _lead(o, [(580, 100), (548, 112)])
    o.append(T(470, 150, "Fixing bolt", 7.0))
    _lead(o, [(498, 148), (506, 155)])
    o.append(T(612, 140, "Star or", 7.0))
    o.append(T(612, 149, "spring washer", 7.0))
    _lead(o, [(584, 146), (548, 152)])
    o.append(T(612, 180, "Nut", 7.0))
    _lead(o, [(600, 178), (568, 162)])

    return _fig(svg(w, h, "".join(o), esc("Figure 18.7")),
                "Hình 18.7 · Các phương pháp liên kết dẫn điện tại chỗ điển "
                "hình. Ghi chú: Khi thực hiện kết nối dùng bề mặt ngoài của vỏ "
                "và/hoặc kết cấu thép tại chỗ, (2 và 3) bề mặt phải được làm "
                "sạch sơn và ăn mòn trước khi nối",
                "Figure 18.7 · Typical methods of local bonding. Note: Where "
                "connection is made using enclosure outer surface and/or local "
                "steel work, (2 and 3) surfaces should be cleaned of paint and "
                "corrosion before connection is made",
                "Ba bản vẽ nhìn cạnh đánh số 1, 2 và 3. Cách 1 gồm vỏ kim loại "
                "Metal enclosure gạch chéo, bulông với Nuts, bản Welded or "
                "brazed, cọc External earth terminal, dây đậm Earth tag và "
                "dây Wire to local steelwork có ghi (note). Cách 2 gồm Metal "
                "enclosure, Earth tag (note), Star or spring washer, External "
                "earth terminal và Nut. Cách 3 gồm Local plant steel work "
                "(note) kề Metal enclosure (Note), nối bằng Fixing bolt với "
                "Star or spring washer và Nut",
                "Three side-view local-bonding sketches numbered 1, 2 and 3. "
                "Method 1 shows a hatched Metal enclosure with a horizontal "
                "bolt and Nuts, a Welded or brazed plate, an External earth "
                "terminal, a thick Earth tag strap and a Wire to local "
                "steelwork marked (note). Method 2 shows a Metal enclosure "
                "with an Earth tag (note), a Star or spring washer, an "
                "External earth terminal and a Nut. Method 3 shows Local plant "
                "steel work (note) beside a Metal enclosure (Note) joined by a "
                "Fixing bolt with a Star or spring washer and a Nut")


# ------------------------------------------------------------------ 18.8

@_reg
def fig_f1808():
    """Figure 18.8 - stopper box longitudinal section."""
    w, h = 680, 280
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Hatched enclosure wall and the threaded spigot through it.
    _slab(o, 150, 60, 22, 190, step=8)
    _breakV(o, 150, 60, 86)
    _breakV(o, 172, 234, 250)
    o.append(_rect(172, 148, 30, 20, fill=PAPER, sw=1.1))
    _slab(o, 176, 144, 10, 28, step=5)
    for x in (178, 184, 190):
        wire(o, [(x, 148), (x + 3, 168)], 0.8)

    # Stopper box with hatched top, bottom and right walls.
    o.append(_rect(186, 120, 334, 100, fill=PAPER, sw=1.2))
    hatch(o, 186, 120, 334, 12, step=7)
    hatch(o, 186, 208, 334, 12, step=7)
    hatch(o, 508, 120, 12, 100, step=7)

    # Oblique filling branch, thread ridges, plug and root packing.
    o.append(_poly([(418, 120), (470, 72), (486, 86), (434, 134)],
                   fill=PAPER, sw=1.2, close=True))
    for k in range(6):
        wire(o, [(424 + k * 8, 118 - k * 7), (436 + k * 8, 130 - k * 7)], 0.7)
    for k in range(4):
        wire(o, [(468 + k * 4, 74 + k * 4), (478 + k * 4, 84 + k * 4)], 0.8)
    o.append(_poly([(478, 68), (492, 74), (486, 88), (472, 82)],
                   fill=INK, sw=0, close=True))
    _slab(o, 426, 114, 12, 16, step=5)

    # Horizontal conduit leaving the right-hand threaded outlet.
    wire(o, [(520, 164), (620, 164)], 1.2)
    wire(o, [(520, 176), (620, 176)], 1.2)
    for x in (524, 530, 536, 542):
        wire(o, [(x, 162), (x + 3, 178)], 0.8)
    _wavyH(o, 612, 626, 170)

    o.append(T(114, 56, "Enclosure", 7.0))
    o.append(T(114, 65, "wall", 7.0))
    _lead(o, [(142, 60), (158, 74)])
    o.append(T(96, 150, "Enclosure", 7.0))
    o.append(T(96, 159, "interior", 7.0))
    _lead(o, [(130, 156), (146, 168)])
    o.append(T(98, 198, "Packing to retain", 7.0))
    o.append(T(98, 207, "compound (fitted after", 7.0))
    o.append(T(98, 216, "wires led through)", 7.0))
    _lead(o, [(140, 196), (180, 158)])
    o.append(T(248, 250, "Stopper box", 7.0))
    _lead(o, [(248, 244), (248, 220)])
    o.append(T(400, 246, "Hard or soft setting", 7.0))
    o.append(T(400, 255, "compound filling", 7.0))
    _lead(o, [(396, 240), (380, 190)])
    o.append(T(520, 36, "Compound", 7.0))
    o.append(T(520, 45, "filling point", 7.0))
    o.append(T(520, 54, "(closed by plug after filling)", 7.0))
    _lead(o, [(500, 58), (486, 76)])
    o.append(T(560, 92, "Packing to retain", 7.0))
    o.append(T(560, 101, "compound if necessary", 7.0))
    _lead(o, [(530, 98), (438, 120)])
    o.append(T(610, 196, "Gland /", 7.0))
    o.append(T(610, 205, "conduit entry", 7.0))
    _lead(o, [(600, 192), (560, 168)])

    return _fig(svg(w, h, "".join(o), esc("Figure 18.8")),
                "Hình 18.8 · Hộp ngăn chặn (stopper box)",
                "Figure 18.8 · Stopper box",
                "Mặt cắt dọc: vách vỏ gạch chéo ở bên trái ngăn Enclosure "
                "interior với hộp ngăn chặn; một chóp ren có vòng đệm Packing "
                "to retain compound (fitted after wires led through) xuyên qua "
                "vách. Hộp Stopper box có thành trên, dưới và phải gạch chéo, "
                "bên trong chứa Hard or soft setting compound filling. Nhánh "
                "ren xiên ở đỉnh được bịt bằng nút tại Compound filling point "
                "(closed by plug after filling), có Packing to retain compound "
                "if necessary ở chân nhánh. Ống dẫn ngang đi ra tại Gland / "
                "conduit entry",
                "A longitudinal cross-section: a hatched Enclosure wall at the "
                "left separates the Enclosure interior from a stopper box; a "
                "threaded spigot with Packing to retain compound (fitted after "
                "wires led through) passes through the wall. The Stopper box "
                "has hatched top, bottom and right walls with Hard or soft "
                "setting compound filling inside. An oblique threaded branch "
                "at the top is closed by a plug at the Compound filling point "
                "(closed by plug after filling), with Packing to retain "
                "compound if necessary at its root. A horizontal conduit "
                "leaves through the Gland / conduit entry")


# ------------------------------------------------------------------ 18.9

@_reg
def fig_f1809():
    """Figure 18.9 - fluid transmission prevention with compound."""
    w, h = 680, 270
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Hatched enclosure wall with wavy top and bottom breaks.
    _slab(o, 300, 48, 32, 220, step=8)
    _breakV(o, 300, 48, 76)
    _breakV(o, 332, 240, 268)

    # Cable sheath and bedding, cut back at the upper end of the gland.
    o.append(_poly([(610, 146), (450, 146), (410, 120), (350, 140), (334, 152),
                    (334, 196), (352, 206), (420, 184), (450, 204),
                    (610, 204)], fill=PAPER, sw=1.2, close=True))
    _wavyH(o, 600, 616, 175)

    # Hatched gland body with its two dark seals.
    _slab(o, 332, 140, 100, 60, step=8)
    for y in (148, 192):
        o.append(_circle(400, y, 7, fill=INK, sw=0, color=INK))
        o.append(_circle(400, y, 3, fill=PAPER, sw=0, color=PAPER))

    # Dark compound annulus around the penetration and four individual cores.
    o.append(_circle(316, 172, 24, fill=INK, sw=0, color=INK))
    o.append(_circle(316, 172, 11, fill=PAPER, sw=0, color=PAPER))
    for y in (162, 169, 176, 183):
        wire(o, [(292, y), (210, y)], 2.4, color=INK)

    o.append(T(270, 42, "Enclosure wall", 7.0))
    _lead(o, [(288, 45), (302, 62)])
    o.append(T(450, 66, "Cable sheath/bedding", 7.0))
    o.append(T(450, 75, "cut back", 7.0))
    _lead(o, [(430, 78), (422, 122)])
    o.append(T(120, 86, "Manually filled with", 7.0))
    o.append(T(120, 95, "thixotropic hard or soft", 7.0))
    o.append(T(120, 104, "setting sealing", 7.0))
    o.append(T(120, 113, "compound", 7.0))
    _lead(o, [(150, 116), (300, 160)])
    o.append(T(150, 150, "Enclosure interior", 7.0))
    _lead(o, [(190, 153), (288, 170)])
    o.append(T(140, 210, "Individual insulated", 7.0))
    o.append(T(140, 219, "conductors", 7.0))
    _lead(o, [(180, 206), (230, 180)])
    o.append(T(520, 120, "Cable sheath/bedding", 7.0))
    _lead(o, [(512, 123), (540, 150)])
    o.append(T(470, 222, "Cable gland", 7.0))
    _lead(o, [(456, 218), (390, 190)])
    o.append(T(500, 250, "Cable gland inner/weather seal", 7.0))
    _lead(o, [(500, 244), (404, 196)])

    return _fig(svg(w, h, "".join(o), esc("Figure 18.9")),
                "Hình 18.9 · Ngăn ngừa truyền chất lỏng bằng hợp chất bịt kín",
                "Figure 18.9 · Fluid transmission prevention with compound",
                "Vách vỏ gạch chéo thẳng đứng; cáp từ phía trên bên phải có "
                "đoạn vỏ và lớp lót bị cắt bặt (Cable sheath/bedding cut back), "
                "uốn xuống xuyên vách và ra bên trái dưới dạng bốn lõi "
                "Individual insulated conductors. Vùng nhẫn tối tại chỗ xuyên "
                "thành là hợp chất Manually filled with thixotropic hard or "
                "soft setting sealing compound. Phía trái là Enclosure "
                "interior; phía phải là đoạn vỏ nguyên vẹn Cable sheath/bedding "
                "đi vào thân đầu nối Cable gland, có vòng kín "
                "inner/weather seal",
                "A vertical hatched Enclosure wall; a cable from the upper "
                "right has its Cable sheath/bedding cut back, bends down "
                "through the wall and emerges at the lower left as four "
                "Individual insulated conductors. A dark compound annulus at "
                "the penetration is Manually filled with thixotropic hard or "
                "soft setting sealing compound. The left region is the "
                "Enclosure interior. On the right the intact Cable "
                "sheath/bedding enters a Cable gland with its inner/weather "
                "seal")


# ------------------------------------------------------------------ 18.10

@_reg
def fig_f1810():
    """Figure 18.10 - typical sandbox separation of areas."""
    w, h = 680, 270
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Perspective sand box: sloped walls, sand fill and dividing wall.
    wire(o, [(140, 150), (180, 230)], 3.2, color=INK)
    wire(o, [(540, 150), (500, 230)], 3.2, color=INK)
    wire(o, [(180, 230), (500, 230)], 3.2, color=INK)
    for k in range(7):
        wire(o, [(146 + k * 5, 158 + k * 10), (156 + k * 5, 150 + k * 10)], 0.6)
        wire(o, [(534 - k * 5, 158 + k * 10), (524 - k * 5, 150 + k * 10)], 0.6)
    for y in (172, 184, 196, 208, 220):
        o.append(_line(184, y, 496, y, sw=0.7, dash="4 4"))

    _slab(o, 328, 110, 22, 122, step=7)
    _breakV(o, 328, 110, 132)
    _breakV(o, 350, 110, 132)
    o.append(_rect(326, 226, 26, 8, fill=INK, sw=0))

    o.append(_path("M 100 118 C 150 120 200 190 290 214 C 320 222 360 222 "
                   "400 210 C 480 186 540 120 590 118",
                   fill="none", sw=2.2, color=INK))

    o.append(T(170, 60, "Area A", 7.4))
    o.append(T(510, 60, "Area B", 7.4))
    o.append(T(230, 100, "Cable", 7.0))
    _lead(o, [(220, 103), (200, 130)])
    o.append(T(300, 160, "Sand filling", 7.0))
    _lead(o, [(300, 164), (300, 190)])
    o.append(T(450, 90, "Impervious", 7.0))
    o.append(T(450, 99, "dividing wall", 7.0))
    _lead(o, [(410, 100), (348, 122)])
    o.append(T(100, 205, "Sand box", 7.0))
    _lead(o, [(124, 202), (162, 190)])
    o.append(T(420, 250, "Seal to wall", 7.0))
    _lead(o, [(420, 244), (350, 232)])

    return _fig(svg(w, h, "".join(o), esc("Figure 18.10")),
                "Hình 18.10 · Phân tách các vùng điển hình bằng hộp cát",
                "Figure 18.10 · Typical sandbox separation of areas",
                "Mặt cắt phối cảnh của hộp cát: một Cable vòng xuống từ Area A "
                "vào Sand filling trong Sand box rồi lên Area B, đi bên dưới "
                "Impervious dividing wall vượt lên khỏi cát. Tại chỗ vách "
                "chạm đáy hộp có Seal to wall. Các nhãn gồm Area A, Area B, "
                "Cable, Sand filling, Impervious dividing wall, Sand box và "
                "Seal to wall",
                "A perspective cross-section of a sandbox: a Cable loops down "
                "from Area A into the Sand filling inside the Sand box and up "
                "to Area B, passing below an Impervious dividing wall that "
                "rises out of the sand. A Seal to wall is shown where the "
                "dividing wall meets the box floor. Labels are Area A, Area B, "
                "Cable, Sand filling, Impervious dividing wall, Sand box and "
                "Seal to wall")


# ------------------------------------------------------------------ 18.11

@_reg
def fig_f1811():
    """Figure 18.11 - area segregation using gland plates."""
    w, h = 680, 300
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Two wall blocks with a narrow vertical slot.
    for x, y in ((250, 50), (350, 50), (250, 200), (350, 200)):
        _slab(o, x, y, 76, 90, step=8)
    for x in (250, 326, 350, 426):
        _breakV(o, x, 50, 74)
        _breakV(o, x, 266, 290)

    # Gland plate sealed into the slot, and the horizontal cable.
    _slab(o, 326, 110, 24, 130, step=7)
    wire(o, [(100, 165), (580, 165)], 1.4)
    wire(o, [(100, 177), (580, 177)], 1.4)
    _wavyH(o, 100, 114, 171)
    _wavyH(o, 566, 580, 171)

    _slab(o, 350, 148, 40, 16, step=6)
    _slab(o, 350, 180, 40, 16, step=6)
    o.append(_circle(372, 177, 5, fill=INK, sw=0, color=INK))
    o.append(_circle(372, 177, 2, fill=PAPER, sw=0, color=PAPER))

    o.append(T(140, 80, "Area A", 7.4))
    o.append(T(540, 80, "Area B", 7.4))
    o.append(T(470, 100, "Wall", 7.0))
    _lead(o, [(462, 100), (420, 90)])
    o.append(T(120, 130, "Gland plate", 7.0))
    o.append(T(120, 139, "sealed into", 7.0))
    o.append(T(120, 148, "wall", 7.0))
    _lead(o, [(152, 134), (328, 130)])
    o.append(T(450, 145, "Gland compression", 7.0))
    o.append(T(450, 154, "ring", 7.0))
    _lead(o, [(414, 150), (364, 152)])
    o.append(T(470, 190, "Cable outer", 7.0))
    o.append(T(470, 199, "sheath", 7.0))
    _lead(o, [(436, 192), (420, 172)])
    o.append(T(120, 215, "Gland inner", 7.0))
    o.append(T(120, 224, "screened into", 7.0))
    o.append(T(120, 233, "gland plate", 7.0))
    _lead(o, [(150, 220), (330, 196)])
    o.append(T(450, 230, "Sealing ring", 7.0))
    _lead(o, [(426, 226), (372, 184)])

    return _fig(svg(w, h, "".join(o), esc("Figure 18.11")),
                "Hình 18.11 · Phân vùng bằng bản đầu nối cáp",
                "Figure 18.11 · Area segregation using gland plates",
                "Mặt cắt thẳng đứng qua Wall có khe hẹp giữa: Area A bên trái, "
                "Area B bên phải. Một Gland plate sealed into wall nằm trong "
                "khe, vượt lên và xuống qua cáp. Cáp ngang đi qua cụm đầu nối "
                "với Gland compression ring phía trên, Cable outer sheath, "
                "Gland inner screened into gland plate và Sealing ring đậm "
                "bên dưới cáp",
                "A vertical section through a Wall with a narrow slot: Area A "
                "on the left, Area B on the right. A Gland plate sealed into "
                "wall spans the slot above and below the cable. The horizontal "
                "cable passes through a compression-gland assembly with a "
                "Gland compression ring above, the Cable outer sheath, the "
                "Gland inner screened into gland plate and a dark Sealing ring "
                "below the cable")


# ------------------------------------------------------------------ 18.12

@_reg
def fig_f1812():
    """Figure 18.12 - typical sand barrier in trench."""
    w, h = 680, 250
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # ---- left panel: trench cross-section ----
    wire(o, [(40, 120), (260, 120)], 1.2)
    for x in range(42, 260, 10):
        if not (98 < x < 202):
            wire(o, [(x, 121), (x - 16, 190)], 0.6)
    wire(o, [(100, 120), (100, 180), (200, 180), (200, 120)], 1.1)
    for y in (132, 146, 160, 174):
        o.append(_line(104, y, 196, y, sw=0.7, dash="4 4"))
    for x, y in ((125, 140), (155, 155), (180, 170)):
        o.append(_circle(x, y, 4, fill=INK, sw=0, color=INK))
        o.append(_circle(x, y, 1.5, fill=PAPER, sw=0, color=PAPER))

    o.append(T(150, 70, "Cables", 7.0))
    _lead(o, [(150, 74), (140, 138)])
    o.append(T(250, 105, "Ground level", 7.0))
    _lead(o, [(238, 106), (228, 120)])
    o.append(T(80, 165, "Trench", 7.0))
    _lead(o, [(94, 162), (104, 160)])
    o.append(T(150, 205, "Sand", 7.0))
    _lead(o, [(150, 199), (150, 178)])
    o.append(T(250, 200, "Ground", 7.0))
    _lead(o, [(240, 197), (230, 170)])

    # ---- right panel: longitudinal sand barrier ----
    wire(o, [(300, 180), (660, 180)], 1.2)
    for x in range(302, 660, 10):
        if not (346 < x < 594):
            wire(o, [(x, 181), (x - 16, 200)], 0.6)
    o.append(_poly([(350, 180), (390, 120), (550, 120), (590, 180)],
                   fill=PAPER, sw=1.2, close=True))
    for y in (134, 146, 158, 170):
        k = (y - 120) / 60.0
        xl, xr = 390 - 40 * k, 550 + 40 * k
        o.append(_line(xl, y, xr, y, sw=0.7, dash="4 4"))
    wire(o, [(320, 150), (620, 150)], 1.1)
    _wavyH(o, 320, 334, 150)
    _wavyH(o, 606, 620, 150)

    # Dimensions and arrowheads.
    wire(o, [(390, 100), (550, 100)], 0.9)
    for x, s in ((390, 1), (550, -1)):
        o.append(_poly([(x, 100), (x + 6 * s, 97), (x + 6 * s, 103)],
                       fill=INK, sw=0, close=True))
    wire(o, [(350, 210), (590, 210)], 0.9)
    for x, s in ((350, 1), (590, -1)):
        o.append(_poly([(x, 210), (x + 6 * s, 207), (x + 6 * s, 213)],
                       fill=INK, sw=0, close=True))
    o.append(_path("M 356 86 C 366 104 378 116 392 126",
                   fill="none", sw=1.0, color=INK))
    o.append(_poly([(392, 126), (386, 120), (394, 118)],
                   fill=INK, sw=0, close=True))

    o.append(T(330, 60, "Minimum acceptable", 7.0))
    o.append(T(330, 69, "height", 7.0))
    o.append(T(470, 92, "1 m min", 7.0))
    o.append(T(610, 60, "Possible radius", 7.0))
    o.append(T(610, 69, "due to sand fall", 7.0))
    o.append(T(640, 155, "Cable", 7.0))
    _lead(o, [(628, 152), (610, 150)])
    o.append(T(320, 165, "Trench", 7.0))
    _lead(o, [(334, 162), (350, 160)])
    o.append(T(470, 228, "2 m min", 7.0))

    return _fig(svg(w, h, "".join(o), esc("Figure 18.12")),
                "Hình 18.12 · Rào cát điển hình trong rãnh cáp",
                "Figure 18.12 · Typical sand barrier in trench",
                "Hai bản vẽ. Bên trái là mặt cắt rãnh với Cables nằm trong "
                "Sand ở Trench đào vào Ground bên dưới Ground level. Bên phải "
                "là rào cát hình thang dọc rãnh có các đường kẻ đứt nét và một "
                "Cable ngang; kích thước ghi 1 m min ở đỉnh và 2 m min ở đáy, "
                "kèm các nhãn Minimum acceptable height, Possible radius due "
                "to sand fall, Cable và Trench",
                "Two panels. The left is a trench cross-section with Cables "
                "in Sand inside a Trench cut into hatched Ground below Ground "
                "level. The right is a longitudinal trapezoidal sand barrier "
                "with dashed bedding lines and a horizontal Cable; dimension "
                "lines read 1 m min across the top and 2 m min across the "
                "bottom, with labels Minimum acceptable height, Possible "
                "radius due to sand fall, Cable and Trench")


# ------------------------------------------------------------------ 18.13

@_reg
def fig_f1813():
    """Figure 18.13 - glands for mineral insulated cables."""
    w, h = 680, 345
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    def _gland(dy, sub):
        # Hatched enclosure wall and its threaded entry.
        for x in (250, 360):
            _slab(o, x, 60 + dy, 70, 50, step=8)
        for yy in range(64 + dy, 106 + dy, 7):
            wire(o, [(320, yy), (326, yy + 3)], 0.8)
            wire(o, [(360, yy), (354, yy + 3)], 0.8)
        # Potting chamber with stipple, two conductors and narrow flamepaths.
        o.append(_rect(326, 55 + dy, 28, 50, fill=PAPER, sw=1.2))
        for yy in range(58 + dy, 104 + dy, 6):
            for xx in range(330, 355, 6):
                _dot(o, xx, yy, 0.8)
        wire(o, [(336, 24 + dy), (336, 160 + dy)], 2.6, color=INK)
        wire(o, [(344, 24 + dy), (344, 160 + dy)], 2.6, color=INK)
        o.append(_rect(332, 44 + dy, 16, 12, fill=INK, sw=0))
        wire(o, [(324, 58 + dy), (324, 102 + dy)], 0.9, color=INK)
        wire(o, [(356, 58 + dy), (356, 102 + dy)], 0.9, color=INK)
        # Encapsulant cup and the lower metal compression ring.
        o.append(_poly([(320, 105 + dy), (360, 105 + dy), (356, 122 + dy),
                        (324, 122 + dy)], fill=PAPER, sw=1.1, close=True))
        _slab(o, 316, 125 + dy, 48, 14, step=6)
        o.append(_rect(334, 125 + dy, 12, 14, fill=PAPER, sw=0))
        o.append(IT(340, 165 + dy, sub, 7.6))

    _gland(0, "General MICC gland")
    o.append(T(250, 30, "Load insulators", 7.0))
    _lead(o, [(284, 32), (332, 38)])
    o.append(T(450, 40, "Hard or soft setting", 7.0))
    o.append(T(450, 49, "potting", 7.0))
    o.append(T(450, 58, "compound", 7.0))
    _lead(o, [(414, 60), (352, 70)])
    o.append(T(150, 60, "Threaded entry (must satisfy", 7.0))
    o.append(T(150, 69, "threaded joint requirement", 7.0))
    o.append(T(150, 78, "for flameproof use)", 7.0))
    _lead(o, [(204, 80), (320, 86)])
    o.append(T(480, 92, "Enclosure wall", 7.0))
    _lead(o, [(448, 94), (412, 88)])
    o.append(T(450, 120, "Encapsulant cup", 7.0))
    _lead(o, [(418, 117), (358, 112)])
    o.append(T(450, 145, "Metal compression ring", 7.0))
    _lead(o, [(410, 142), (362, 132)])
    o.append(T(250, 145, "Cable", 7.0))
    _lead(o, [(264, 142), (336, 132)])

    _gland(160, "Increased safety mill gland")
    o.append(T(150, 186, "Lead insulators", 7.0))
    o.append(T(150, 195, "retained and satisfying", 7.0))
    o.append(T(150, 204, "increased safety material", 7.0))
    o.append(T(150, 213, "and creepage requirements", 7.0))
    _lead(o, [(202, 194), (334, 196)])
    o.append(T(450, 200, "2 part hard setting", 7.0))
    o.append(T(450, 209, "potting compound", 7.0))
    _lead(o, [(414, 204), (352, 230)])
    o.append(T(520, 226, "Threaded entry (must satisfy", 7.0))
    o.append(T(520, 235, "threaded joint requirement", 7.0))
    o.append(T(520, 244, "for flameproof use)", 7.0))
    _lead(o, [(484, 240), (430, 246)])

    return _fig(svg(w, h, "".join(o), esc("Figure 18.13")),
                "Hình 18.13 · Đầu nối cho cáp cách điện khoáng",
                "Figure 18.13 · Glands for mineral insulated cables",
                "Hai mặt cắt đầu nối xếp dọc. Hình trên General MICC gland gồm "
                "Load insulators, buồng chứa Hard or soft setting potting "
                "compound, Threaded entry (must satisfy threaded joint "
                "requirement for flameproof use), Enclosure wall, Encapsulant "
                "cup, Metal compression ring và Cable; khe hẹp giữa lõi và "
                "thành buồng là các flamepath. Hình dưới Increased safety mill "
                "gland có Lead insulators retained and satisfying increased "
                "safety material and creepage requirements, 2 part hard "
                "setting potting compound và cùng loại ren đầu vào",
                "Two vertically stacked gland cross-sections. The upper "
                "General MICC gland has Load insulators, a potting chamber "
                "filled with Hard or soft setting potting compound, a "
                "Threaded entry (must satisfy threaded joint requirement for "
                "flameproof use), an Enclosure wall, an Encapsulant cup, a "
                "Metal compression ring and a Cable; narrow flamepaths run "
                "alongside the conductors. The lower Increased safety mill "
                "gland has Lead insulators retained and satisfying increased "
                "safety material and creepage requirements, 2 part hard "
                "setting potting compound and the same threaded entry")
