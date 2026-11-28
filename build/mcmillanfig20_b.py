# -*- coding: utf-8 -*-
"""Vector redraws of Figures 20.3-20.10 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 20 "Installation of intrinsically
safe apparatus/associated apparatus and intrinsically safe systems".

The eight drawings are simplified vector redraws of the authoritative page
renders p595, p596, p597, p599, p600, p601 and p602. Fig. 20.3 shows the
terminal construction in section and perspective with the minimum clearance
dimensions; Fig. 20.4 the crimped ferrule; Figs 20.5 and 20.6 the two terminal
types; Figs 20.7-20.10 the junction, mixed and barrier boxes. Printed English
caption wording, every artwork label and every printed Note are retained
verbatim, including "Two Independent crimping points", the singular Note of
Fig. 20.5, the barrier-device column note of Fig. 20.10 and the "box"/"bar"
mismatch in Fig. 20.9 Note 3. The inequalities of Fig. 20.3 live only in its
artwork. Every callable returns the standard five-tuple through
``mcmillanfig20_common._fig()`` and is registered in ``FIGS`` via ``@_reg``.
"""
from mcmillanfig20_common import (INK, PAPER, T, IT, _circle, _defs, _fig,
                                  _line, _poly, _rect, esc, make_registry,
                                  svg, wire)

FIGS, _reg = make_registry()


# ------------------------------------------------------------------ helpers

def _lines(o, x, y, rows, size=7.0, anchor="start", gap=9.6, **kw):
    """A stacked block of text lines with a fixed, overlap-free leading."""
    for i, row in enumerate(rows):
        o.append(T(x, y + i * gap, row, size, anchor=anchor, **kw))


def _hatch(o, x, y, w, h, step=7, color=INK):
    """Diagonal section hatching inside a rectangular region."""
    for i in range(int((w + h) / step) + 1):
        xa = x + i * step
        ax = max(x, min(x + w, xa))
        bx = max(x, min(x + w, xa - h))
        wire(o, [(ax, y), (bx, y + h)], 0.55, color)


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


def _dim(o, x1, y1, x2, y2):
    """A double-ended dimension line with short end ticks."""
    wire(o, [(x1, y1), (x2, y2)], 0.8)
    if abs(y2 - y1) < abs(x2 - x1):
        for xx, s in ((x1, 1), (x2, -1)):
            wire(o, [(xx, y1 - 3), (xx + 5 * s, y1)], 0.8)
            wire(o, [(xx, y1 + 3), (xx + 5 * s, y1)], 0.8)
    else:
        for yy, s in ((y1, 1), (y2, -1)):
            wire(o, [(x1 - 3, yy), (x1, yy + 5 * s)], 0.8)
            wire(o, [(x1 + 3, yy), (x1, yy + 5 * s)], 0.8)


def _screw(o, cx, cy, r=4.5):
    o.append(_circle(cx, cy, r, fill=PAPER, sw=1.0))
    wire(o, [(cx - r + 1, cy + 1), (cx + r - 1, cy - 1)], 0.9)


def _term(o, x, y, w=24, h=20):
    o.append(_rect(x, y, w, h, fill=PAPER, sw=1.1))
    _screw(o, x + w / 2.0, y + h / 2.0, 4.3)


def _stripes(o, x, y, w, h, step=9):
    for yy in range(y + step, y + h, step):
        wire(o, [(x, yy), (x + w, yy)], 0.6)


def _cable(o, pts, color=INK):
    wire(o, pts, 1.0, color)


# ------------------------------------------------------------------ 20.3

@_reg
def fig_f2003():
    """Figure 20.3 - terminal construction, section and perspective."""
    w, h = 680, 440
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # --- upper cross-sectional view -------------------------------------
    wire(o, [(86, 80), (86, 162)], 3.2)
    _hatch(o, 74, 80, 12, 82, 6)
    wire(o, [(566, 80), (566, 162)], 3.2)
    _hatch(o, 566, 80, 12, 82, 6)
    o.append(_rect(96, 92, 470, 8, fill=PAPER, sw=1.1))
    o.append(_rect(96, 158, 470, 6, fill=PAPER, sw=1.1))
    for tx in (140, 245, 350, 455):
        _term(o, tx, 100, 24, 20)
        for dx in (7, 17):
            wire(o, [(tx + dx, 120), (tx + dx, 142)], 0.9)
            wire(o, [(tx + dx, 142), (tx + dx - 9, 158)], 0.9)
            wire(o, [(tx + dx, 142), (tx + dx + 9, 158)], 0.9)
    wire(o, [(96, 175), (128, 175)], 0.8)
    _dim(o, 96, 175, 128, 175)
    _dim(o, 268, 175, 394, 175)
    _dim(o, 534, 175, 566, 175)

    o.append(T(96, 60, "Earthed metal", 7.0, anchor="start"))
    wire(o, [(112, 63), (86, 78)], 0.7)
    o.append(T(250, 60, "Insulation", 7.0))
    wire(o, [(250, 64), (250, 90)], 0.7)
    o.append(T(420, 60, "Metal terminal", 7.0))
    wire(o, [(420, 64), (458, 98)], 0.7)
    _lines(o, 600, 110, ["Earthed", "metal"], 7.0)
    wire(o, [(596, 114), (572, 122)], 0.7)
    o.append(IT(112, 192, "d≥3", 7.4))
    o.append(T(331, 192, "d≥6", 7.4))
    o.append(IT(550, 192, "d≥3", 7.4))

    # --- lower perspective view ----------------------------------------
    o.append(_poly([(250, 252), (470, 242), (502, 292), (282, 304)],
                   fill=PAPER, sw=1.2, close=True))
    o.append(_poly([(282, 304), (502, 292), (502, 364), (282, 378)],
                   fill=PAPER, sw=1.2, close=True))
    o.append(_poly([(250, 252), (282, 304), (282, 378), (250, 324)],
                   fill=PAPER, sw=1.2, close=True))
    for cx, cy in ((306, 272), (352, 268), (398, 264), (444, 260)):
        o.append(_circle(cx, cy, 4.2, fill=PAPER, sw=1.0))
    for i in range(5):
        wire(o, [(262 + i * 42, 248 - i * 2), (292 + i * 42, 230 - i * 2)], 0.6)
    for sx in (300, 330, 360, 390, 420, 450):
        wire(o, [(sx, 376), (sx - 6, 402)], 0.8)
        wire(o, [(sx - 6, 402), (sx - 12, 410)], 0.8)
    _hatch(o, 502, 352, 30, 26, 6)
    _dim(o, 84, 250, 84, 288)
    _dim(o, 108, 322, 146, 322)
    _dim(o, 158, 382, 196, 382)
    _dim(o, 312, 414, 398, 414)

    o.append(T(560, 248, "Insulation", 7.0, anchor="start"))
    wire(o, [(556, 252), (470, 244)], 0.7)
    _lines(o, 560, 340, ["Earthed", "metal"], 7.0)
    wire(o, [(556, 344), (516, 360)], 0.7)
    o.append(T(100, 258, "d≥6", 7.4))
    o.append(T(130, 332, "d≥3", 7.4))
    o.append(T(175, 392, "d≥3", 7.4))
    o.append(IT(355, 426, "d≥6mm", 7.4))

    return _fig(svg(w, h, "".join(o), esc("Figure 20.3")),
                "Hình 20.3 · Cấu tạo cọc đấu dây",
                "Figure 20.3 · Terminal construction",
                "Hai cách thể hiện cấu tạo cọc đấu dây. Ở hình cắt phía trên, "
                "hai thành kim loại tiếp địa đứng ở hai đầu, một thanh cách "
                "điện nằm ngang chạy qua bốn cọc đấu dây có vít, dây dẫn đi "
                "xuống từ mỗi cọc; các nhãn Earthed metal, Insulation và "
                "Metal terminal được giữ nguyên, cùng các kích thước d≥3 ở "
                "hai đầu và d≥6 ở giữa. Ở hình phối cảnh phía dưới, khối cọc "
                "đấu dây nhìn nghiêng có bốn lỗ vít trên mặt trên, các lớp "
                "cách điện và kim loại tiếp địa được gạch chéo, dây dẫn buông "
                "xuống bên dưới; các kích thước d≥6, d≥3, d≥3 và d≥6mm đặt "
                "bên trái và bên dưới, nhãn Insulation và Earthed metal ở bên "
                "phải",
                "Two views of terminal construction. In the upper section two "
                "earthed metal walls stand at the ends, a horizontal insulation "
                "bar crosses four screw terminals, and conductors drop from each "
                "terminal; the labels Earthed metal, Insulation and Metal "
                "terminal are retained with the dimensions d≥3 at each end and "
                "d≥6 in the middle. In the lower perspective the terminal block "
                "is drawn in oblique view with four screw holes on its top face, "
                "cross-hatched insulation and earthed metal, and conductors "
                "hanging below; the dimensions d≥6, d≥3, d≥3 and d≥6mm sit at "
                "the left and below, with the Insulation and Earthed metal "
                "labels at the right")


# ------------------------------------------------------------------ 20.4

@_reg
def fig_f2004():
    """Figure 20.4 - conductor crimping with ferrule and two crimps."""
    w, h = 680, 250
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]
    # Insulated conductor, stranded ends, ferrule and two crimp indentations.
    o.append(_rect(60, 112, 320, 48, fill=PAPER, sw=1.2))
    wire(o, [(60, 112), (50, 104), (56, 96), (48, 88)], 1.0)
    wire(o, [(60, 160), (50, 168), (56, 176), (48, 184)], 1.0)
    for yy in (122, 129, 136, 143, 150):
        wire(o, [(380, yy), (430, yy)], 0.7)
    o.append(_rect(430, 116, 130, 40, fill=PAPER, sw=1.2))
    o.append(_poly([(462, 116), (492, 116), (477, 136)],
                   fill=INK, sw=0, close=True))
    o.append(_poly([(498, 156), (528, 156), (513, 136)],
                   fill=INK, sw=0, close=True))
    for yy in (124, 132, 140, 148):
        wire(o, [(560, yy), (574, yy)], 0.7)
    for xx in (438, 552):
        wire(o, [(xx, 112), (xx, 160)], 0.7)

    _lines(o, 250, 86, ["Solid or stranded", "conductor"], 7.0,
           anchor="middle")
    wire(o, [(262, 100), (250, 112)], 0.7)
    _lines(o, 175, 190, ["Conductor", "insulation"], 7.0, anchor="middle")
    wire(o, [(180, 184), (200, 160)], 0.7)
    o.append(T(600, 100, "(Note 1)", 7.0, anchor="start"))
    wire(o, [(596, 104), (568, 122)], 0.7)
    _lines(o, 470, 205, ["Crimps", "(Note 2)"], 7.0, anchor="middle")
    wire(o, [(480, 199), (485, 138)], 0.7)
    _lines(o, 600, 165, ["Metal", "ferrule"], 7.0, anchor="start")
    wire(o, [(596, 169), (560, 150)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.4")),
                "Hình 20.4 · Uốn ép đầu dây dẫn. Ghi chú: (1) Dây dẫn phải "
                "nhô ra khỏi ống ép đầu dây nhưng phải được cắt ngắn sát nhất "
                "có thể với ống ép. (2) Cần hai điểm ép độc lập để đảm bảo ép "
                "chắc chắn và kết nối điện tin cậy",
                "Figure 20.4 · Conductor crimping. Notes: (1) Conductor must "
                "exit the ferrule but must be cut off as close to the ferrule "
                "as possible. (2) Two Independent crimping points are necessary "
                "to ensure reliable crimping and electrical connection",
                "Một dây dẫn đặc hoặc bện có lớp cách điện đi vào ống ép kim "
                "loại ở bên phải; các sợi dây lộ ra trước khi vào ống, ở đầu "
                "ống có hai vết ép lõm hình tam giác và dây dẫn nhô ra nhẹ qua "
                "đầu ống. Các nhãn Solid or stranded conductor, Conductor "
                "insulation, (Note 1), Crimps (Note 2) và Metal ferrule được "
                "giữ nguyên; chú thích nhấn mạnh dây phải nhô ra nhưng cắt "
                "sát ống và cần hai điểm ép độc lập",
                "A solid or stranded insulated conductor enters a metal ferrule "
                "on the right; the strands show before the ferrule, two "
                "triangular crimp indentations sit in the ferrule and the "
                "conductor projects slightly beyond its end. The labels Solid "
                "or stranded conductor, Conductor insulation, (Note 1), Crimps "
                "(Note 2) and Metal ferrule are retained; the Notes stress that "
                "the conductor must exit the ferrule but be cut off as close as "
                "possible and that two independent crimping points are needed")


# ------------------------------------------------------------------ 20.5

@_reg
def fig_f2005():
    """Figure 20.5 - typical single-conductor terminal, loose and clamped."""
    w, h = 680, 270
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    def _view(cx, tensioned):
        o.append(_rect(cx - 22, 118, 44, 92, fill=PAPER, sw=1.2))
        _hatch(o, cx - 22, 118, 44, 92, 8)
        o.append(_rect(cx - 11, 92, 22, 18, fill=PAPER, sw=1.1))
        wire(o, [(cx - 7, 101), (cx + 7, 101)], 0.9)
        for k in range(3):
            yy = 116 + k * 14
            amp = 5 if tensioned else 3
            pts = [(cx - 12 + j * 6, yy + (amp if j % 2 else -amp))
                   for j in range(5)]
            wire(o, pts, 0.9)
        o.append(_rect(cx - 16, 165, 32, 10, fill=PAPER, sw=1.0))
        _hatch(o, cx - 16, 165, 32, 10, 5)
        o.append(_circle(cx, 188, 9, fill=PAPER, sw=1.1))
        wire(o, [(cx + 6, 194), (cx + 20, 206)], 1.0)

    _view(200, False)
    _view(470, True)
    o.append(_line(335, 74, 335, 228, sw=0.9, dash="4 4"))

    _lines(o, 200, 60, ["Terminal loose", "to accept", "conductor"], 7.0,
           anchor="middle", gap=9.6)
    _lines(o, 470, 60, ["Terminal clamping", "conductor"], 7.0,
           anchor="middle", gap=9.6)
    _lines(o, 85, 108, ["Spring anti-vibration", "leaves relaxed"], 7.0)
    wire(o, [(162, 113), (180, 122)], 0.7)
    o.append(T(85, 140, "Terminal screw", 7.0, anchor="start"))
    wire(o, [(150, 140), (180, 102)], 0.7)
    o.append(T(85, 172, "Pressure plate", 7.0, anchor="start"))
    wire(o, [(150, 172), (180, 170)], 0.7)
    _lines(o, 560, 108, ["Spring anti-vibration", "leaves tensioned"], 7.0)
    wire(o, [(556, 113), (492, 122)], 0.7)
    o.append(T(560, 145, "Terminal screw", 7.0, anchor="start"))
    wire(o, [(556, 145), (480, 102)], 0.7)
    o.append(T(560, 178, "Pressure plate", 7.0, anchor="start"))
    wire(o, [(556, 178), (492, 170)], 0.7)
    o.append(T(340, 235, "Conductor (Ferrule not necessary - see Note)", 7.0))
    wire(o, [(300, 229), (208, 196)], 0.7)
    wire(o, [(380, 229), (478, 196)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.5")),
                "Hình 20.5 · Cọc đấu dây điển hình để đấu dây dẫn đơn. "
                "Ghi chú: Nếu bỏ tấm ép thì dây dẫn sẽ cần có ống ép đầu dây",
                "Figure 20.5 · Typical terminal for termination of a single "
                "conductor. Note: If the pressure plate were omitted a ferrule "
                "would be necessary on the conductor",
                "Hai hình nhìn cạnh của cùng một cọc đấu dây dẫn đơn: bên trái "
                "cọc lỏng để đưa dây vào, bên phải cọc đang kẹp dây. Mỗi cọc có "
                "vít đầu cọc, tấm ép gạch chéo và ba lá đàn chống rung; ở hình "
                "bên trái các lá được thả lỏng, bên phải được căng. Dây dẫn "
                "được vẽ như một vòng tròn dưới tấm ép. Các nhãn Terminal loose "
                "to accept conductor, Terminal clamping conductor, Spring "
                "anti-vibration leaves relaxed, Spring anti-vibration leaves "
                "tensioned, Terminal screw, Pressure plate và Conductor "
                "(Ferrule not necessary - see Note) đều được giữ nguyên",
                "Two side views of the same single-conductor terminal: at the "
                "left the terminal is loose to accept the conductor, at the "
                "right it is clamping the conductor. Each has a terminal screw, "
                "a cross-hatched pressure plate and three spring anti-vibration "
                "leaves, relaxed on the left and tensioned on the right. The "
                "conductor is drawn as a circle below the pressure plate. The "
                "labels Terminal loose to accept conductor, Terminal clamping "
                "conductor, Spring anti-vibration leaves relaxed, Spring "
                "anti-vibration leaves tensioned, Terminal screw, Pressure "
                "plate and Conductor (Ferrule not necessary - see Note) are all "
                "retained")


# ------------------------------------------------------------------ 20.6

@_reg
def fig_f2006():
    """Figure 20.6 - typical multi-conductor terminal in section."""
    w, h = 680, 300
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]
    # Terminal body and internal screw / clamp assembly.
    o.append(_rect(300, 100, 80, 190, fill=PAPER, sw=1.2))
    _hatch(o, 300, 100, 80, 190, 9)
    o.append(_rect(270, 70, 50, 30, fill=PAPER, sw=1.1))
    o.append(_rect(360, 70, 50, 30, fill=PAPER, sw=1.1))
    o.append(_poly([(290, 120), (300, 100), (300, 160), (290, 150)],
                   fill=PAPER, sw=1.0, close=True))
    o.append(_poly([(390, 120), (380, 100), (380, 160), (390, 150)],
                   fill=PAPER, sw=1.0, close=True))
    o.append(_rect(332, 54, 18, 124, fill=PAPER, sw=1.0))
    for yy in range(60, 176, 9):
        wire(o, [(332, yy), (350, yy)], 0.6)
    o.append(_rect(318, 182, 44, 9, fill=PAPER, sw=1.0))
    _hatch(o, 318, 182, 44, 9, 5)
    for cx, cy in ((326, 238), (342, 250), (358, 238)):
        o.append(_circle(cx, cy, 7, fill=PAPER, sw=1.0))
        wire(o, [(cx, cy + 7), (cx, 284)], 0.8)

    _lines(o, 200, 80, ["Top clamp", "(Note 1)"], 7.0)
    wire(o, [(258, 83), (298, 80)], 0.7)
    _lines(o, 470, 100, ["Terminal", "screw"], 7.0)
    wire(o, [(466, 104), (352, 110)], 0.7)
    _lines(o, 200, 140, ["Terminal", "wing (Note 1)"], 7.0)
    wire(o, [(275, 144), (292, 140)], 0.7)
    _lines(o, 470, 175, ["Pressure plate", "(Note 2)"], 7.0)
    wire(o, [(466, 179), (364, 186)], 0.7)
    _lines(o, 200, 250, ["Terminal", "body"], 7.0)
    wire(o, [(250, 253), (300, 246)], 0.7)
    _lines(o, 470, 235, ["Conductors", "(Note 2)"], 7.0)
    wire(o, [(466, 239), (362, 241)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.6")),
                "Hình 20.6 · Cọc đấu dây điển hình để đấu nhiều dây dẫn. "
                "Ghi chú: (1) Chống rung đạt được bằng cách cánh của cọc loe "
                "nhẹ ra cho đến khi được kẹp giữ bởi kẹp trên trong lúc siết "
                "chặt. (2) Dây dẫn nên được lắp ống ép đầu dây ngay cả khi có "
                "tấm ép",
                "Figure 20.6 · Typical terminal for multi conductor "
                "termination. Notes: (1) Vibration security is achieved by "
                "slight spreading of wings, until retained by top clamp, on "
                "tightening. (2) Conductors should be fitted with ferrules even "
                "if a pressure plate is present",
                "Mặt cắt dọc của cọc đấu dây nhiều dây: thân cọc được gạch "
                "chéo, vít cọc chạy dọc ở giữa, hai cánh ở hai bên được kẹp "
                "bởi kẹp trên, tấm ép nằm ngang phía dưới và ba dây dẫn tròn "
                "đi ra dưới cùng. Các nhãn Top clamp (Note 1), Terminal wing "
                "(Note 1), Terminal screw, Pressure plate (Note 2), Terminal "
                "body và Conductors (Note 2) được giữ nguyên; ghi chú nói đến "
                "việc loe cánh chống rung và dùng ống ép đầu dây dù có tấm ép",
                "A longitudinal section of a multi-conductor terminal: the "
                "cross-hatched body, the vertical screw in the middle, two side "
                "wings retained by the top clamp, a horizontal pressure plate "
                "below and three round conductors at the bottom. The labels Top "
                "clamp (Note 1), Terminal wing (Note 1), Terminal screw, "
                "Pressure plate (Note 2), Terminal body and Conductors (Note 2) "
                "are retained; the Notes describe the slight spreading of wings "
                "for vibration security and the use of ferrules even with a "
                "pressure plate")


# ------------------------------------------------------------------ 20.7

@_reg
def fig_f2007():
    """Figure 20.7 - junction box containing only intrinsically safe circuits."""
    w, h = 680, 430
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]
    o.append(_rect(220, 60, 250, 260, fill=PAPER, sw=1.3))
    o.append(_rect(235, 85, 220, 210, fill="none", sw=0.9, dash="5 4"))
    o.append(_rect(300, 95, 60, 150, fill=PAPER, sw=1.1))
    _stripes(o, 300, 95, 60, 150, 11)
    for i in range(9):
        yy = 106 + i * 15
        wire(o, [(240, yy), (262, yy), (278, yy + 5), (300, yy + 5)], 0.7)
        wire(o, [(360, yy + 5), (384, yy + 5), (400, yy), (450, yy)], 0.7)
    o.append(_rect(280, 255, 110, 10, fill=PAPER, sw=1.0))
    for sx in (292, 312, 332, 352, 372):
        wire(o, [(sx, 245), (sx, 255)], 0.7)
    for sx, ex in ((255, 235), (285, 265), (320, 300), (355, 335), (385, 365)):
        wire(o, [(sx, 320), (sx - 8, 350), (ex, 380), (ex - 6, 396)], 1.0)

    o.append(T(345, 48, "Terminal box", 7.0))
    wire(o, [(345, 52), (345, 58)], 0.7)
    o.append(T(130, 95, "Terminals", 7.0, anchor="start"))
    wire(o, [(190, 97), (298, 110)], 0.7)
    _lines(o, 55, 130, ["Individual wires", "to terminals", "(Note 1)"], 7.0)
    wire(o, [(140, 135), (272, 130)], 0.7)
    _lines(o, 500, 125, ["Individual wires", "to terminals", "(Note 1)"], 7.0)
    wire(o, [(496, 130), (388, 125)], 0.7)
    _lines(o, 500, 180, ["Harness or", "trunking"], 7.0)
    wire(o, [(496, 184), (456, 180)], 0.7)
    _lines(o, 500, 235, ["Insulated", "conductor", "bundles"], 7.0)
    wire(o, [(496, 239), (450, 235)], 0.7)
    _lines(o, 55, 250, ["Individual", "screens", "(Note 3)"], 7.0)
    wire(o, [(125, 255), (278, 260)], 0.7)
    _lines(o, 500, 295, ["Screen collection bar", "(Note 2)"], 7.0)
    wire(o, [(496, 299), (390, 260)], 0.7)
    _lines(o, 55, 330, ["Cables with sheaths", "removed where the",
                       "conductors enter the", "harness/trunking"], 7.0)
    wire(o, [(148, 340), (272, 322)], 0.7)
    o.append(T(345, 405, "Incoming cables (one may be a multicore)", 7.0))
    wire(o, [(300, 399), (285, 380)], 0.7)
    wire(o, [(390, 399), (350, 380)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.7")),
                "Hình 20.7 · Hộp đấu dây điển hình chỉ chứa các mạch an toàn "
                "nội tại. Ghi chú (1) Dây được bọc cách điện đến tận cọc đấu "
                "dây. (2) Khi các lớp màn chắn được nối vào hệ thống cân bằng "
                "điện thế (nối tiếp địa) tại cùng một điểm, chúng có thể được "
                "gom trên một thanh dẫn điện được cách điện với vỏ hộp. (3) Khi "
                "các lớp màn chắn riêng lẻ được nối vào hệ thống cân bằng điện "
                "thế (nối tiếp địa) tại những điểm khác nhau, chúng không được "
                "nối vào một thanh chung mà phải được bọc cách điện và dẫn qua "
                "các cọc đấu dây như những dây dẫn khác",
                "Figure 20.7 · Typical junction box containing only "
                "intrinsically safe circuits. Notes (1) The wires are insulated "
                "up to the terminal. (2) Where screens are connected to the "
                "potential equalization system (bonded) at the same point they "
                "may be collected on a conducting bar which is insulated from "
                "the enclosure. (3) Where individual screens are connected to "
                "the potential equalization system (bonded) at different points "
                "one to another, they may not be connected to a common bar but "
                "shall be sleeved with insulation and fed through terminals as "
                "other conductors",
                "Một hộp đấu dây hình chữ nhật chỉ chứa mạch an toàn nội tại. "
                "Ở giữa là dãy cọc đấu dây có vạch ngang, hai bên là các bó dây "
                "cách điện uốn cong vào cọc nằm trong đường viền nét đứt của "
                "bó giữ hoặc máng; thanh gom màn chắn nằm ngang ở phía dưới "
                "và các màn chắn riêng lẻ đi xuống thanh này. Năm cáp đi vào "
                "từ đáy hộp, vỏ cáp được lột bỏ trước khi vào bó/máng. Các nhãn "
                "Terminal box, Terminals, Individual wires to terminals (Note "
                "1) ở cả hai bên, Harness or trunking, Insulated conductor "
                "bundles, Individual screens (Note 3), Screen collection bar "
                "(Note 2), Cables with sheaths removed where the conductors "
                "enter the harness/trunking và Incoming cables (one may be a "
                "multicore) đều được giữ nguyên",
                "A rectangular junction box containing only intrinsically safe "
                "circuits. A striped terminal strip sits in the middle, insulated "
                "conductor bundles curve into it from both sides inside the "
                "dashed harness or trunking boundary, a horizontal screen "
                "collection bar lies below and individual screens drop to it. "
                "Five incoming cables enter through the bottom with their "
                "sheaths removed before the harness/trunking. The labels "
                "Terminal box, Terminals, Individual wires to terminals (Note "
                "1) on both sides, Harness or trunking, Insulated conductor "
                "bundles, Individual screens (Note 3), Screen collection bar "
                "(Note 2), Cables with sheaths removed where the conductors "
                "enter the harness/trunking and Incoming cables (one may be a "
                "multicore) are all retained")


# ------------------------------------------------------------------ 20.8

@_reg
def fig_f2008():
    """Figure 20.8 - mixed circuit box with divider."""
    w, h = 680, 400
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]
    o.append(_rect(210, 60, 260, 260, fill=PAPER, sw=1.3))
    wire(o, [(340, 62), (340, 318)], 2.6)
    o.append(_rect(232, 84, 72, 168, fill="none", sw=0.9, dash="5 4"))
    o.append(_rect(366, 84, 72, 168, fill="none", sw=0.9, dash="5 4"))
    o.append(_rect(256, 95, 30, 122, fill=PAPER, sw=1.1))
    o.append(_rect(390, 95, 30, 122, fill=PAPER, sw=1.1))
    _stripes(o, 256, 95, 30, 122, 10)
    _stripes(o, 390, 95, 30, 122, 10)
    o.append(_rect(244, 254, 62, 8, fill=PAPER, sw=1.0))
    o.append(_rect(374, 254, 62, 8, fill=PAPER, sw=1.0))
    o.append(_circle(302, 258, 3, fill=INK, sw=0))
    o.append(_circle(378, 258, 3, fill=INK, sw=0))
    for sx, ex in ((242, 226), (260, 246), (278, 264), (296, 282)):
        wire(o, [(sx, 320), (sx - 6, 350), (ex, 374), (ex - 4, 388)], 1.0)
    for sx, ex in ((402, 390), (420, 408), (438, 426)):
        wire(o, [(sx, 320), (sx, 350), (ex, 374), (ex + 4, 388)], 1.0)

    _lines(o, 300, 42, ["Terminal Box", "(Note 4)"], 7.0)
    wire(o, [(344, 46), (340, 58)], 0.7)
    _lines(o, 400, 30, ["Rigid conducting or", "insulating divider rising",
                       "to within 1.5 mm of box lid"], 7.0)
    wire(o, [(396, 44), (342, 64)], 0.7)
    _lines(o, 45, 85, ["Intrinsically safe", "circuit terminals"], 7.0)
    wire(o, [(150, 90), (254, 100)], 0.7)
    _lines(o, 45, 140, ["Conductor", "harness or", "trunking"], 7.0)
    wire(o, [(120, 148), (234, 148)], 0.7)
    _lines(o, 45, 205, ["Intrinsically safe", "circuit screen collection",
                       "bar insulated from", "enclosure"], 7.0)
    wire(o, [(160, 214), (244, 258)], 0.7)
    _lines(o, 45, 330, ["Intrinsically safe", "circuit cables",
                       "(Note 1)"], 7.0)
    wire(o, [(140, 334), (250, 322)], 0.7)
    _lines(o, 500, 90, ["Non-intrinsically", "safe circuit",
                       "terminals (Note 3)"], 7.0)
    wire(o, [(496, 100), (422, 102)], 0.7)
    _lines(o, 500, 150, ["Non-intrinsically safe", "screen connection bar",
                        "(need not necessarily", "be isolated from",
                        "enclosure)"], 7.0)
    wire(o, [(496, 170), (436, 258)], 0.7)
    _lines(o, 500, 300, ["Non-intrinsically", "safe cables",
                        "(Note 2)"], 7.0)
    wire(o, [(496, 306), (432, 322)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.8")),
                "Hình 20.8 · Hộp mạch hỗn hợp có vách ngăn. Ghi chú: (1) Các "
                "cáp này phải được dẫn vào các máng/ống cáp riêng dành cho mạch "
                "an toàn nội tại. (2) Cáp của mạch không an toàn nội tại phải "
                "được giữ riêng với cáp của mạch an toàn nội tại. (3) Việc lắp "
                "đặt cáp mạch không an toàn nội tại phải tuân theo khái niệm "
                "bảo vệ thích hợp hoặc theo thực hành công nghiệp. (4) Kết cấu "
                "hộp (trong phạm vi thích hợp với cáp mạch không an toàn nội "
                "tại) phải đáp ứng các yêu cầu công nghiệp. Khi lắp trong khu "
                "vực nguy hiểm, hộp phải thỏa mãn một khái niệm bảo vệ thích "
                "hợp (ví dụ Exd hoặc Exe) đối với các đầu đấu không an toàn nội "
                "tại",
                "Figure 20.8 · Mixed circuit box with divider. Notes: (1) "
                "These cables should be fed to dedicated intrinsically safe "
                "cable trays/ducts. (2) Non-intrinsically safe circuit cables "
                "should be kept separate from intrinsically safe circuit "
                "cables. (3) Installation of non-intrinsically safe circuit "
                "cable must comply with the protection concept appropriate or "
                "industrial practice. (4) Box construction (as far as is "
                "appropriate to non-intrinsically safe circuit cables) must "
                "comply with industrial requirements. Where it is hazardous "
                "area mounted it must satisfy a relevant protection concept "
                "(e.g., Exd or Exe) as far as non-intrinsically safe "
                "terminations are concerned",
                "Hộp đấu dây được chia làm hai ngăn bởi một vách dẫn điện hoặc "
                "cách điện cứng vươn đến cách 1.5 mm nắp hộp. Ngăn trái chứa "
                "cọc mạch an toàn nội tại, bó dây trong máng nét đứt và thanh "
                "gom màn chắn cách điện với vỏ; ngăn phải chứa cọc mạch không "
                "an toàn nội tại, máng riêng và thanh nối màn chắn không nhất "
                "thiết phải cách điện với vỏ. Cáp đi ra từ đáy mỗi ngăn. Các "
                "nhãn Terminal Box (Note 4), Rigid conducting or insulating "
                "divider rising to within 1.5 mm of box lid, Intrinsically safe "
                "circuit terminals, Conductor harness or trunking, Intrinsically "
                "safe circuit screen collection bar insulated from enclosure, "
                "Intrinsically safe circuit cables (Note 1), Non-intrinsically "
                "safe circuit terminals (Note 3), Non-intrinsically safe screen "
                "connection bar (need not necessarily be isolated from "
                "enclosure) và Non-intrinsically safe cables (Note 2) đều được "
                "giữ nguyên",
                "A terminal box split into two compartments by a rigid "
                "conducting or insulating divider rising to within 1.5 mm of the "
                "box lid. The left compartment holds intrinsically safe circuit "
                "terminals, a conductor harness in a dashed trunking boundary "
                "and a screen collection bar insulated from the enclosure; the "
                "right holds non-intrinsically safe circuit terminals, a "
                "separate harness and a screen connection bar that need not be "
                "isolated from the enclosure. Cables leave the bottom of each "
                "compartment. The labels Terminal Box (Note 4), Rigid conducting "
                "or insulating divider rising to within 1.5 mm of box lid, "
                "Intrinsically safe circuit terminals, Conductor harness or "
                "trunking, Intrinsically safe circuit screen collection bar "
                "insulated from enclosure, Intrinsically safe circuit cables "
                "(Note 1), Non-intrinsically safe circuit terminals (Note 3), "
                "Non-intrinsically safe screen connection bar (need not "
                "necessarily be isolated from enclosure) and Non-intrinsically "
                "safe cables (Note 2) are all retained")


# ------------------------------------------------------------------ 20.9

@_reg
def fig_f2009():
    """Figure 20.9 - mixed circuit box without a divider."""
    w, h = 680, 410
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]
    o.append(_rect(210, 70, 260, 250, fill=PAPER, sw=1.3))
    o.append(_rect(228, 95, 78, 185, fill="none", sw=0.9, dash="5 4"))
    o.append(_rect(374, 95, 78, 185, fill="none", sw=0.9, dash="5 4"))
    o.append(_rect(250, 100, 30, 122, fill=PAPER, sw=1.1))
    o.append(_rect(400, 100, 30, 122, fill=PAPER, sw=1.1))
    _stripes(o, 250, 100, 30, 122, 10)
    _stripes(o, 400, 100, 30, 122, 10)
    o.append(_rect(240, 258, 65, 8, fill=PAPER, sw=1.0))
    o.append(_rect(375, 258, 65, 8, fill=PAPER, sw=1.0))
    o.append(_circle(302, 262, 3, fill=INK, sw=0))
    o.append(_circle(378, 262, 3, fill=INK, sw=0))
    for sx, ex in ((240, 226), (258, 244), (276, 262), (294, 282)):
        wire(o, [(sx, 320), (sx - 6, 350), (ex, 374), (ex - 4, 388)], 1.0)
    for sx, ex in ((404, 392), (422, 410), (440, 428)):
        wire(o, [(sx, 320), (sx, 350), (ex, 374), (ex + 4, 388)], 1.0)
    _dim(o, 306, 58, 374, 58)
    wire(o, [(306, 52), (306, 66)], 0.7)
    wire(o, [(374, 52), (374, 66)], 0.7)

    o.append(T(340, 48, "50 mm minimum", 7.4))
    _lines(o, 445, 72, ["Terminal", "Box (Note 4)"], 7.0)
    wire(o, [(470, 68), (468, 70)], 0.7)
    _lines(o, 40, 90, ["Intrinsically safe", "circuit terminals"], 7.0)
    wire(o, [(150, 95), (248, 105)], 0.7)
    _lines(o, 515, 100, ["Non-intrinsically", "safe circuit",
                        "terminals (Note 4)"], 7.0)
    wire(o, [(511, 106), (432, 106)], 0.7)
    _lines(o, 40, 150, ["Intrinsically safe", "conductor trunking",
                       "or harness"], 7.0)
    wire(o, [(150, 158), (230, 150)], 0.7)
    _lines(o, 515, 160, ["Non-intrinsically", "safe circuit",
                        "conductor trunking", "or harness (Note 5)"], 7.0)
    wire(o, [(511, 168), (452, 160)], 0.7)
    _lines(o, 40, 225, ["Intrinsically safe", "circuit screen collection",
                       "bar (insulated from", "enclosure) (Note 3)"], 7.0)
    wire(o, [(160, 234), (242, 262)], 0.7)
    _lines(o, 515, 230, ["Non-intrinsically", "safe circuit screen",
                        "collection bar", "(need not necessarily",
                        "be insulated from", "enclosure) (Note 3)"], 7.0)
    wire(o, [(511, 250), (438, 262)], 0.7)
    _lines(o, 40, 335, ["Intrinsically safe", "circuit cables",
                       "(Note 1)"], 7.0)
    wire(o, [(140, 339), (250, 322)], 0.7)
    _lines(o, 515, 335, ["Non-intrinsically", "safe circuit cables",
                        "(Note 2)"], 7.0)
    wire(o, [(511, 341), (440, 322)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.9")),
                "Hình 20.9 · Hộp mạch hỗn hợp không có vách ngăn. Ghi chú: (1) "
                "Các cáp này phải được dẫn vào các máng/ống cáp riêng dành cho "
                "mạch an toàn nội tại. (2) Cáp của mạch không an toàn nội tại "
                "phải được giữ riêng với cáp của mạch an toàn nội tại. (3) Nếu "
                "thanh gom màn chắn của mạch không an toàn nội tại không được "
                "nối có chủ đích vào hệ thống cân bằng điện thế (có thể qua vỏ "
                "hộp), thì nó phải cách 50 mm thanh gom màn chắn mạch an toàn "
                "nội tại và các cọc đấu dây của mạch an toàn nội tại. (4) Hộp "
                "và các phần không an toàn nội tại phải đáp ứng yêu cầu công "
                "nghiệp nếu lắp ở khu vực không nguy hiểm, nhưng nếu lắp trong "
                "khu vực nguy hiểm thì phải thỏa mãn yêu cầu của một khái niệm "
                "bảo vệ thích hợp (ví dụ Exd hoặc Exe). (5) Dây dẫn mạch không "
                "an toàn nội tại phải nằm trong bó giữ hoặc máng, và nếu là bó "
                "thì khoảng cách với bó chứa dây dẫn an toàn nội tại tối thiểu "
                "phải theo yêu cầu của BS/EN 50020 (đề xuất tối thiểu 3 mm)",
                "Figure 20.9 · Mixed circuit box without a divider. Notes: (1) "
                "These cables should be fed to dedicated intrinsically safe "
                "cable trays/ducts. (2) Non-intrinsically safe circuit cables "
                "should be kept separate from intrinsically safe circuit "
                "cables. (3) If the non-intrinsically safe circuit screen "
                "collection bar is not deliberately connected to the potential "
                "equalization system (possibly via the enclosure) it must be "
                "50 mm from the intrinsically safe circuit screen collection "
                "box and the intrinsically safe circuit terminals. (4) Box and "
                "non-intrinsically safe parts must comply with industrial "
                "requirements if mounted in a non-hazardous area, but if "
                "hazardous area mounted must satisfy the requirements of an "
                "appropriate protection concept (e.g., Exd or Exe). (5) "
                "Non-intrinsically safe conductors must be in a restraining "
                "harness or trunk, and if a harness, then separation from a "
                "harness containing intrinsically safe conductors should be at "
                "least in accordance with the requirements of BS/EN 50020 "
                "(3 mm minimum is suggested)",
                "Hộp đấu dây hỗn hợp không có vách ngăn: hai dãy cọc và hai bó "
                "dây trong máng nét đứt nằm trong cùng một hộp, ở hai bên trái "
                "và phải, mỗi bên có thanh gom màn chắn ngang và cáp đi ra từ "
                "đáy. Ở đầu hộp có mũi tên đo ngang ghi 50 mm minimum giữa hai "
                "bó. Các nhãn Terminal Box (Note 4), Intrinsically safe circuit "
                "terminals, Intrinsically safe conductor trunking or harness, "
                "Intrinsically safe circuit screen collection bar (insulated "
                "from enclosure) (Note 3), Intrinsically safe circuit cables "
                "(Note 1), Non-intrinsically safe circuit terminals (Note 4), "
                "Non-intrinsically safe circuit conductor trunking or harness "
                "(Note 5), Non-intrinsically safe circuit screen collection bar "
                "(need not necessarily be insulated from enclosure) (Note 3) và "
                "Non-intrinsically safe circuit cables (Note 2) được giữ "
                "nguyên. Chú thích (3) in là collection box dù nhãn trong hình "
                "là collection bar, được giữ nguyên như bản in",
                "A mixed circuit box with no divider: two terminal strips and "
                "two harnesses in dashed trunking boundaries share one box, left "
                "and right, each with its own horizontal screen collection bar "
                "and cables leaving the bottom. A horizontal dimension arrow at "
                "the top reads 50 mm minimum between the two harnesses. The "
                "labels Terminal Box (Note 4), Intrinsically safe circuit "
                "terminals, Intrinsically safe conductor trunking or harness, "
                "Intrinsically safe circuit screen collection bar (insulated "
                "from enclosure) (Note 3), Intrinsically safe circuit cables "
                "(Note 1), Non-intrinsically safe circuit terminals (Note 4), "
                "Non-intrinsically safe circuit conductor trunking or harness "
                "(Note 5), Non-intrinsically safe circuit screen collection bar "
                "(need not necessarily be insulated from enclosure) (Note 3) "
                "and Non-intrinsically safe circuit cables (Note 2) are "
                "retained. Note 3 says collection box although the artwork "
                "label reads collection bar, kept as printed")


# ------------------------------------------------------------------ 20.10

@_reg
def fig_f2010():
    """Figure 20.10 - barrier box arrangement."""
    w, h = 680, 410
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]
    o.append(_rect(210, 70, 260, 250, fill=PAPER, sw=1.3))
    o.append(_rect(228, 92, 75, 182, fill="none", sw=0.9, dash="5 4"))
    o.append(_rect(377, 92, 75, 182, fill="none", sw=0.9, dash="5 4"))
    # Two barrier-device columns; the right one is drawn inverted.
    o.append(_rect(246, 105, 42, 108, fill=PAPER, sw=1.1))
    o.append(_rect(392, 105, 42, 108, fill=PAPER, sw=1.1))
    _stripes(o, 246, 105, 42, 108, 18)
    _stripes(o, 392, 105, 42, 108, 18)
    for yy in (114, 132, 150, 168, 186):
        _tip(o, 288, yy, "right")
    for yy in (126, 144, 162, 180, 198):
        _tip(o, 392, yy, "left")
    o.append(_rect(324, 132, 32, 54, fill=PAPER, sw=1.0))
    _stripes(o, 324, 132, 32, 54, 10)
    o.append(_rect(240, 250, 65, 8, fill=PAPER, sw=1.0))
    o.append(_rect(375, 250, 65, 8, fill=PAPER, sw=1.0))
    o.append(_circle(302, 254, 3, fill=INK, sw=0))
    o.append(_circle(378, 254, 3, fill=INK, sw=0))
    for sx, ex in ((250, 236), (268, 254), (286, 272)):
        wire(o, [(sx, 320), (sx - 6, 350), (ex, 374), (ex - 4, 388)], 1.0)
    for sx, ex in ((404, 392), (422, 410), (440, 428)):
        wire(o, [(sx, 320), (sx, 350), (ex, 374), (ex + 4, 388)], 1.0)

    _lines(o, 300, 42, ["Barrier box", "(Note 4)"], 7.0)
    wire(o, [(344, 46), (340, 68)], 0.7)
    _lines(o, 495, 70, ["Barrier devices", "(one column mounted",
                       "inverted to bring", "intrinsically safe",
                       "circuit terminals to", "centre of box)"], 7.0)
    wire(o, [(491, 100), (432, 110)], 0.7)
    _lines(o, 35, 150, ["Intrinsically safe", "circuit screen",
                       "collection bar", "(insulated from",
                       "enclosure) (Note 3)"], 7.0)
    wire(o, [(140, 164), (242, 254)], 0.7)
    _lines(o, 35, 225, ["Intrinsically safe", "circuit conductor",
                       "trunk/harness"], 7.0)
    wire(o, [(145, 232), (244, 220)], 0.7)
    _lines(o, 35, 335, ["Intrinsically safe", "circuit cables (Note 1)"], 7.0)
    wire(o, [(155, 338), (258, 322)], 0.7)
    _lines(o, 500, 205, ["Non-intrinsically", "safe circuit conductor",
                        "trunk/harness (Note 5)"], 7.0)
    wire(o, [(496, 212), (452, 208)], 0.7)
    _lines(o, 500, 265, ["Non-intrinsically", "safe circuit screen",
                        "collection bar", "(need not necessarily",
                        "be insulated from", "enclosure)"], 7.0)
    wire(o, [(496, 284), (438, 254)], 0.7)
    _lines(o, 500, 350, ["Non-intrinsically", "safe cables (Note 2)"], 7.0)
    wire(o, [(496, 354), (440, 322)], 0.7)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.10")),
                "Hình 20.10 · Bố trí hộp rào chắn. Ghi chú: (1) Các cáp này "
                "phải được dẫn vào một máng/ống cáp riêng dành cho mạch an toàn "
                "nội tại. (2) Cáp của mạch không an toàn nội tại phải được giữ "
                "riêng với cáp của mạch an toàn nội tại. (3) Nếu thanh gom màn "
                "chắn của mạch không an toàn nội tại không được nối có chủ "
                "đích vào hệ thống cân bằng điện thế (có thể qua vỏ hộp), thì "
                "nó phải cách ít nhất 50 mm thanh gom màn chắn mạch an toàn nội "
                "tại và các cọc đấu rào chắn của mạch an toàn nội tại. (4) Kết "
                "cấu và cách bố trí hộp phải giống như hộp đấu dây hỗn hợp "
                "không có vách ngăn (xem Hình 20.9). (5) Dây dẫn mạch không an "
                "toàn nội tại phải được xử lý như trong Hình 20.9",
                "Figure 20.10 · Barrier box arrangement. Notes: (1) These "
                "cables should be fed to a dedicated intrinsically safe cable "
                "tray/duct. (2) Non-intrinsically safe circuit cables should be "
                "kept separate from intrinsically safe circuit cables. (3) If "
                "the non-intrinsically safe circuit screen collection bar is "
                "not deliberately connected to the potential equalization "
                "system (possibly via the enclosure) it must be at least "
                "50 mm from the intrinsically safe circuit screen collection "
                "bar and the intrinsically safe circuit barrier terminals. "
                "(4) The box construction and arrangements must be the same as "
                "those for a mixed terminal box without partition (see Fig. "
                "20.9). (5) Non-intrinsically safe circuit conductors must be "
                "treated as in Fig. 20.9",
                "Hộp rào chắn có hai cột thiết bị rào chắn, cột bên phải được "
                "lắp ngược để đưa các cọc mạch an toàn nội tại vào giữa hộp; "
                "các mũi tên nhỏ chỉ chiều của cột. Ở giữa là dãy cọc rào "
                "chắn, hai bên là bó dây nét đứt, thanh gom màn chắn ngang và "
                "cáp đi ra từ đáy. Các nhãn Barrier box (Note 4), Barrier "
                "devices (one column mounted inverted to bring intrinsically "
                "safe circuit terminals to centre of box), Intrinsically safe "
                "circuit screen collection bar (insulated from enclosure) "
                "(Note 3), Intrinsically safe circuit conductor trunk/harness, "
                "Intrinsically safe circuit cables (Note 1), Non-intrinsically "
                "safe circuit conductor trunk/harness (Note 5), "
                "Non-intrinsically safe circuit screen collection bar (need not "
                "necessarily be insulated from enclosure) và Non-intrinsically "
                "safe cables (Note 2) đều được giữ nguyên",
                "A barrier box holds two columns of barrier devices, the right "
                "one mounted inverted to bring the intrinsically safe circuit "
                "terminals to the centre of the box, with small arrows showing "
                "the orientation of each column. A strip of barrier terminals "
                "sits in the middle, with dashed conductor trunks, horizontal "
                "screen collection bars and cables leaving the bottom. The "
                "labels Barrier box (Note 4), Barrier devices (one column "
                "mounted inverted to bring intrinsically safe circuit terminals "
                "to centre of box), Intrinsically safe circuit screen collection "
                "bar (insulated from enclosure) (Note 3), Intrinsically safe "
                "circuit conductor trunk/harness, Intrinsically safe circuit "
                "cables (Note 1), Non-intrinsically safe circuit conductor "
                "trunk/harness (Note 5), Non-intrinsically safe circuit screen "
                "collection bar (need not necessarily be insulated from "
                "enclosure) and Non-intrinsically safe cables (Note 2) are all "
                "retained")
