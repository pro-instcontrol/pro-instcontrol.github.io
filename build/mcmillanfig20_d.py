# -*- coding: utf-8 -*-
"""Vector redraws of Figures 20.17-20.21 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 20 "Installation of intrinsically
safe apparatus/associated apparatus and intrinsically safe systems".

The five drawings are simplified vector redraws of the authoritative page
renders p611, p613, p614, p615 and p616. Fig. 20.17 shows the two Type 'B'
multicore cable cross-sections; Fig. 20.18 the multiple screen connection;
Fig. 20.19 the 'ia' Zone 0/20 circuit without galvanic isolation; Fig. 20.20
the two insulated Zone 0/20 options with galvanic isolation; Fig. 20.21 the
Zone 0/20 circuit without effective insulation with surge diverters and local
steelwork bonding. Printed English caption wording, every visible artwork
label and all numbered Notes are retained verbatim, including the printed
"500 N insulation test" on the outer-sheath labels. Every callable returns
the standard five-tuple through ``mcmillanfig20_common._fig()`` and is
registered in ``FIGS`` via ``@_reg``.
"""
from mcmillanfig20_common import (INK, PAPER, T, IT, _circle, _defs, _fig,
                                  _line, _path, _poly, _rect, earth, esc,
                                  make_registry, wire)
from vfig import svg

FIGS, _reg = make_registry()


# ------------------------------------------------------------------ helpers

def _lines(o, x, y, lines, size=7.0, dy=9, anchor="middle"):
    """Emit a stack of literal-Unicode labels with one explicit fill."""
    for i, line in enumerate(lines):
        o.append(T(x, y + i * dy, line, size, anchor=anchor, color=INK))
    return o


def _lead(o, x1, y1, x2, y2):
    """Thin leader from a label to its target, with a small target dot."""
    wire(o, [(x1, y1), (x2, y2)], 0.7)
    o.append(_circle(x2, y2, 1.2, fill=INK, sw=0, color=INK))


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


def _wavy(o, x0, x1, y, sw=0.9):
    seg = []
    x = x0
    while x < x1 - 24:
        seg.append("Q%d,%d %d,%d" % (x + 6, y - 5, x + 12, y))
        seg.append("T%d,%d" % (x + 24, y))
        x += 24
    o.append(_path("M%d,%d %s" % (x0, y, " ".join(seg)),
                   fill="none", sw=sw, color=INK))


_L17_INS = ["Conductor insulation capable of withstanding",
            "500 V insulation test (≥2 mm thick if",
            "polyethylene or PVC)"]
_L17_SHEATH = ["Outer sheath capable of withstanding",
               "500 N insulation test (thickness appropriate",
               "to minimum industrial mechanical cable",
               "strength requirements)"]
_L17_SCR_A = ["Screen (≥60% coverage) (directly over",
              "core insulation or over thin insulation tape)"]
_L17_BED = ["Bedding capable of withstanding 500 V",
            "insulation test"]
_L17_SCR_B = ["Screen (≥60% coverage) over bedding"]


# ------------------------------------------------------------------ 20.17

@_reg
def fig_f2017():
    """Figure 20.17 - Type 'B' multicore cable options (a) and (b)."""
    w, h = 680, 540
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # (a) no bedding: screen lies directly over the core insulation.
    ax, ay, R = 140, 145, 84
    o.append(_circle(ax, ay, R, fill="url(#h6)", sw=1.2))
    o.append(_circle(ax, ay, 74, fill=PAPER, sw=1.3))
    for dx in (-28, 28):
        for dy in (-28, 28):
            o.append(_circle(ax + dx, ay + dy, 16, fill=PAPER, sw=1.0))
            o.append(_circle(ax + dx, ay + dy, 8.5, fill=INK, sw=0))
    _lead(o, 246, 61, 168, 117)
    _lines(o, 252, 64, ["Conductor"], 7.2, anchor="start")
    _lead(o, 246, 97, 176, 132)
    _lines(o, 252, 92, _L17_INS, 7.0, anchor="start")
    _lead(o, 246, 141, 214, 145)
    _lines(o, 252, 136, _L17_SCR_A, 7.0, anchor="start")
    _lead(o, 246, 183, 212, 186)
    _lines(o, 252, 178, _L17_SHEATH, 7.0, anchor="start")
    o.append(T(140, 245, "(a)", 8.0))

    # (b) with bedding: a bedding layer separates insulation and screen.
    bx, by = 140, 400
    o.append(_circle(bx, by, R, fill="url(#h6)", sw=1.2))
    o.append(_circle(bx, by, 74, fill=PAPER, sw=1.3))
    o.append(_circle(bx, by, 64, fill="#efe9dc", sw=1.0))
    for dx in (-26, 26):
        for dy in (-26, 26):
            o.append(_circle(bx + dx, by + dy, 15, fill=PAPER, sw=1.0))
            o.append(_circle(bx + dx, by + dy, 8, fill=INK, sw=0))
    _lead(o, 246, 314, 166, 374)
    _lines(o, 252, 318, ["Conductor"], 7.2, anchor="start")
    _lead(o, 246, 351, 176, 384)
    _lines(o, 252, 346, _L17_INS, 7.0, anchor="start")
    _lead(o, 246, 401, 204, 400)
    _lines(o, 252, 396, _L17_BED, 7.0, anchor="start")
    _lead(o, 246, 434, 214, 400)
    _lines(o, 252, 438, _L17_SCR_B, 7.0, anchor="start")
    _lead(o, 246, 475, 212, 442)
    _lines(o, 252, 470, _L17_SHEATH, 7.0, anchor="start")
    o.append(T(140, 500, "(b)", 8.0))

    return _fig(svg(w, h, "".join(o), esc("Figure 20.17")),
                "Hình 20.17 · (a) Cáp many lõi Loại 'B' không có lớp lót và "
                "màn che bao bọc, (b) Cáp many lõi Loại 'B' có lớp lót và màn "
                "che bao bọc",
                "Figure 20.17 · (a) Type 'B' multicore cable without bedding "
                "and overall screen, (b) Type 'B' multicore cable with bedding "
                "and overall screen",
                "Hai mặt cắt ngang cáp many lõi Loại 'B', mỗi mặt cắt có bốn "
                "lõi. Ở hình (a), mỗi lõi gồm dẫn thể đặt trong lớp cách điện "
                "Conductor insulation capable of withstanding 500 V insulation "
                "test (≥2 mm thick if polyethylene or PVC); màn che nằm ngay "
                "trên lớp cách điện của các lõi, ghi Screen (≥60% coverage) "
                "(directly over core insulation or over thin insulation tape), "
                "và không có lớp lót. Ở hình (b), có thêm lớp lót Bedding "
                "capable of withstanding 500 V insulation test nằm giữa cách "
                "điện và màn che, màn che ghi Screen (≥60% coverage) over "
                "bedding. Cả hai đều có vỏ ngoài ghi đúng bản in Outer sheath "
                "capable of withstanding 500 N insulation test (thickness "
                "appropriate to minimum industrial mechanical cable strength "
                "requirements). Các đường chỉ dẫn nối từng nhãn tới đúng lớp "
                "tương ứng; nhãn (a) và (b) nằm dưới mỗi mặt cắt",
                "Two cross-sections of Type 'B' multicore cable, each with "
                "four cores. In option (a) each core has a conductor inside "
                "Conductor insulation capable of withstanding 500 V insulation "
                "test (≥2 mm thick if polyethylene or PVC); the screen lies "
                "directly over the core insulation, labelled Screen (≥60% "
                "coverage) (directly over core insulation or over thin "
                "insulation tape), and there is no bedding. In option (b) a "
                "Bedding capable of withstanding 500 V insulation test layer "
                "sits between the insulation and the screen, which is labelled "
                "Screen (≥60% coverage) over bedding. Both have an outer "
                "sheath retaining the printed wording Outer sheath capable of "
                "withstanding 500 N insulation test (thickness appropriate to "
                "minimum industrial mechanical cable strength requirements). "
                "Leader lines tie every label to its own layer; the tags (a) "
                "and (b) sit below the respective cross-sections")


# ------------------------------------------------------------------ 20.18

@_reg
def fig_f2018():
    """Figure 20.18 - multiple screen connection."""
    w, h = 680, 430
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    o.append(_line(300, 22, 300, 345, sw=1.2, dash="5 4"))
    _lines(o, 150, 32, ["Non-hazardous", "area"], 7.6)
    _lines(o, 480, 32, ["Hazardous", "area"], 7.6)

    o.append(_rect(55, 150, 80, 72, fill=PAPER, sw=1.2))
    _lines(o, 95, 112, ["Associated", "apparatus"], 7.2)
    _lead(o, 95, 131, 95, 148)
    o.append(_rect(545, 150, 80, 72, fill=PAPER, sw=1.2))
    _lines(o, 585, 104, ["Intrinsically", "safe", "apparatus"], 7.2)
    _lead(o, 585, 128, 585, 148)

    wire(o, [(135, 180), (545, 180)], 1.3)
    wire(o, [(135, 208), (545, 208)], 1.3)
    o.append(_rect(238, 166, 240, 56, fill="none", sw=1.1, dash="4 3"))
    o.append(_rect(348, 156, 26, 76, fill="none", sw=1.0, dash="3 3"))
    o.append(_rect(413, 156, 26, 76, fill="none", sw=1.0, dash="3 3"))
    _tip(o, 360, 166, "up")
    _tip(o, 425, 166, "up")

    _lines(o, 250, 100, ["Cable", "screen"], 7.2)
    _lead(o, 248, 113, 244, 168)
    _lines(o, 392, 88, ["Screen connections", "to 4 mm² conductor"], 7.2)
    _lead(o, 380, 101, 360, 162)
    _lead(o, 405, 101, 425, 162)
    _lines(o, 392, 252, ["Connections to screen", "protected by additional",
                         "insulation, encapsulation", "or enclosing"], 7.0)
    _lead(o, 372, 246, 361, 233)
    _lead(o, 412, 246, 426, 233)

    o.append(_rect(248, 238, 16, 26, fill=PAPER, sw=1.1))
    o.append(_circle(256, 247, 2.2, fill=INK, sw=0, color=INK))
    wire(o, [(256, 264), (256, 296)], 1.1)
    earth(o, 256, 296)
    _lines(o, 180, 244, ["Potential", "equalisation", "bar"], 7.0)
    _lead(o, 218, 252, 248, 247)
    _lines(o, 180, 306, ["To main PE", "connection", "(switch room",
                         "earth bar)"], 7.0)
    _lead(o, 218, 312, 256, 306)
    wire(o, [(361, 232), (361, 268), (266, 268), (256, 262)], 1.3)
    _lines(o, 360, 300, ["4 mm² min. insulated", "conductor"], 7.0)
    _lead(o, 356, 294, 335, 268)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.18")),
                "Hình 20.18 · Kết nối nhiều màn che",
                "Figure 20.18 · Multiple screen connection",
                "Sơ đồ nối nhiều màn che cáp: đường biên đứt nét chia bên trái "
                "là Non-hazardous area, bên phải là Hazardous area. Associated "
                "apparatus ở bên trái nối bằng hai dẫn thể tới Intrinsically "
                "safe apparatus ở bên phải; Cable screen được vẽ bằng hình "
                "chữ nhật đứt nét bao quanh hai dẫn thể. Tại hai vị trí trong "
                "vùng nguy hiểm, màn che được nối tới Screen connections to "
                "4 mm² conductor; mỗi mối nối nằm trong khung đứt nét ghi "
                "Connections to screen protected by additional insulation, "
                "encapsulation or enclosing. Dẫn thể cách điện 4 mm² min. "
                "insulated conductor chạy từ các mối nối về Potential "
                "equalisation bar và tiếp đất, với nhãn To main PE connection "
                "(switch room earth bar). Mọi nhãn đều có đường chỉ dẫn tới "
                "đúng bộ phận",
                "Schematic of multiple screen connection: a dashed boundary "
                "divides the Non-hazardous area on the left from the Hazardous "
                "area on the right. The Associated apparatus on the left feeds "
                "two conductors to the Intrinsically safe apparatus on the "
                "right; the Cable screen is a dashed rectangle around the "
                "conductors. At two positions in the hazardous area the screen "
                "is joined to Screen connections to 4 mm² conductor, each "
                "inside a dashed enclosure labelled Connections to screen "
                "protected by additional insulation, encapsulation or "
                "enclosing. A 4 mm² min. insulated conductor runs from the "
                "connections back to the Potential equalisation bar and earth, "
                "with the label To main PE connection (switch room earth bar). "
                "Every label has a leader to its own component")


# ------------------------------------------------------------------ 20.19

@_reg
def fig_f2019():
    """Figure 20.19 - 'ia' Zone 0/20 circuit without galvanic isolation."""
    w, h = 680, 440
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    o.append(_line(235, 70, 235, 350, sw=1.2, dash="5 4"))
    _lines(o, 100, 74, ["Non-", "Hazardous", "area"], 7.2)
    o.append(T(350, 74, "Zone 1, 21, 2 or 22", 7.4))

    o.append(_rect(120, 170, 60, 74, fill=PAPER, sw=1.2))
    _lines(o, 150, 118, ["Associated apparatus",
                         "(may not have galvanic", "isolation)"], 7.0)
    _lead(o, 150, 131, 150, 168)
    wire(o, [(180, 190), (470, 190)], 1.3)
    wire(o, [(180, 215), (470, 215)], 1.3)
    o.append(_rect(452, 182, 18, 42, fill=PAPER, sw=1.2))
    _lines(o, 390, 128, ["Entry sealing", "gland"], 7.0)
    _lead(o, 430, 133, 456, 184)

    o.append(_poly([(470, 300), (470, 145), (495, 145), (495, 120),
                    (520, 120), (520, 145), (610, 145), (610, 300)],
                   fill=PAPER, sw=1.2, close=True))
    _wavy(o, 472, 608, 196, 1.0)
    o.append(_line(472, 285, 608, 285, sw=0.9, dash="4 3"))
    o.append(_rect(528, 186, 22, 18, fill=PAPER, sw=1.1))
    wire(o, [(470, 202), (528, 195)], 1.2)

    _lines(o, 300, 278, ["Individual cable", "or type a", "multicore",
                         "(Note 1)"], 7.0)
    _lead(o, 296, 273, 350, 215)
    _lines(o, 360, 350, ["Insulated and sheathed",
                         "thermocouple or resistance",
                         "thermometer (Note 2)"], 7.0)
    _lead(o, 355, 345, 539, 195)

    wire(o, [(150, 244), (150, 292)], 1.1)
    earth(o, 150, 292)
    _lines(o, 185, 304, ["Connection to potential",
                         "equalization (bonding", "connection)"], 7.0)
    _lead(o, 180, 310, 152, 300)

    o.append(T(570, 104, "Zone 0 or 20", 7.4))
    _lead(o, 570, 108, 560, 143)
    _lines(o, 575, 344, ["Zone 0 or 20", "extends to lowest fluid",
                         "or powder level"], 7.0)
    _lead(o, 570, 340, 605, 287)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.19")),
                "Hình 20.19 · Mạch 'ia' cho Vùng 0 hoặc Vùng 20 không có cách "
                "ly galvani.  Ghi chú: (1) Cáp many lõi chỉ được chứa các mạch "
                "'ia'. (2) Mạch điện bên trong vỏ bọc phải được cách điện hoàn "
                "toàn và vỏ bọc phải có tính toàn vẹn cao (ví dụ, vỏ kim loại "
                "hàn kín)",
                "Figure 20.19 · 'ia' circuit for Zone 0 or Zone 20 without "
                "galvanic isolation.  Notes: (1) Multicore may contain only "
                "'ia' circuits. (2) Electrical circuit inside sheath must be "
                "fully insulated and sheath must be high integrity (e.g., "
                "welded metal sheath)",
                "Sơ đồ mạch 'ia' không cách ly galvani: bên trái là vùng không "
                "nguy hiểm với Associated apparatus (may not have galvanic "
                "isolation) được nối đất tại Connection to potential "
                "equalization (bonding connection). Đường đứt nét là ranh giới "
                "sang Zone 1, 21, 2 or 22. Hai dẫn thể Individual cable or "
                "type a multicore (Note 1) đi qua Entry sealing gland vào "
                "bình chứa thuộc Zone 0 or 20. Đầu dò bên trong bình là "
                "Insulated and sheathed thermocouple or resistance thermometer "
                "(Note 2). Mặt chất lỏng được vẽ sóng và đường nét đứt, với "
                "nhãn Zone 0 or 20 extends to lowest fluid or powder level. "
                "Mỗi nhãn có đường chỉ dẫn tới đúng bộ phận",
                "Schematic of an 'ia' circuit without galvanic isolation: the "
                "Non-Hazardous area at the left holds the Associated apparatus "
                "(may not have galvanic isolation), earthed at Connection to "
                "potential equalization (bonding connection). A dashed line "
                "marks the boundary into Zone 1, 21, 2 or 22. Two conductors, "
                "the Individual cable or type a multicore (Note 1), pass "
                "through the Entry sealing gland into the vessel in Zone 0 or "
                "20. The probe inside is the Insulated and sheathed "
                "thermocouple or resistance thermometer (Note 2). A wavy "
                "surface and a dashed level carry the label Zone 0 or 20 "
                "extends to lowest fluid or powder level. Every label has a "
                "leader to its own component")


# ------------------------------------------------------------------ 20.20

@_reg
def fig_f2020():
    """Figure 20.20 - two insulated Zone 0/20 options with isolation."""
    w, h = 680, 620
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Upper option: bonding at the associated apparatus only.
    o.append(_line(250, 62, 250, 292, sw=1.1, dash="5 4"))
    _lines(o, 130, 72, ["Non-hazardous", "area"], 7.0)
    o.append(T(370, 72, "Zone 1, 21, 2 or 22", 7.2))
    o.append(T(600, 72, "Zone 0 or 20", 7.2))

    o.append(_rect(108, 132, 54, 58, fill=PAPER, sw=1.2))
    wire(o, [(108, 132), (162, 190)], 1.0)
    wire(o, [(60, 148), (108, 148)], 1.1)
    wire(o, [(60, 172), (108, 172)], 1.1)
    _lines(o, 130, 96, ["Associated apparatus",
                        "with galvanic isolation", "(Note 1)"], 7.0)
    _lead(o, 130, 111, 135, 130)
    wire(o, [(162, 148), (520, 148)], 1.3)
    wire(o, [(162, 172), (520, 172)], 1.3)
    _lines(o, 335, 108, ["Individual cable or", "Type A multicore",
                         "(Note 1)"], 7.0)
    _lead(o, 335, 123, 350, 148)
    o.append(_rect(520, 138, 42, 46, fill=PAPER, sw=1.2))
    _lines(o, 585, 108, ["Intrinsically safe", "apparatus",
                         "(fully insulated)"], 7.0)
    _lead(o, 578, 118, 562, 150)
    o.append(_poly([(578, 272), (578, 132), (596, 132), (596, 112),
                    (614, 112), (614, 132), (660, 132), (660, 272)],
                   fill=PAPER, sw=1.1, close=True))
    _wavy(o, 580, 658, 180, 0.9)
    o.append(_line(580, 252, 658, 252, sw=0.8, dash="4 3"))
    wire(o, [(135, 190), (135, 222)], 1.0)
    earth(o, 135, 222)
    _lines(o, 150, 232, ["Connection to potential", "equalization system",
                         "(bonding connection)", "(Note 2)"], 7.0)
    _lead(o, 145, 238, 137, 230)

    # Lower option: bonding at either end, with Note 4 at the interface.
    o.append(_line(250, 350, 250, 590, sw=1.1, dash="5 4"))
    o.append(_rect(108, 418, 54, 58, fill=PAPER, sw=1.2))
    wire(o, [(108, 418), (162, 476)], 1.0)
    wire(o, [(60, 434), (108, 434)], 1.1)
    wire(o, [(60, 458), (108, 458)], 1.1)
    _lines(o, 130, 382, ["Associated apparatus", "with galvanic",
                         "isolation"], 7.0)
    _lead(o, 130, 397, 135, 416)
    wire(o, [(162, 434), (470, 434)], 1.3)
    wire(o, [(162, 458), (470, 458)], 1.3)
    _lines(o, 330, 394, ["Individual cable or", "Type A multicore",
                         "(Note 3)"], 7.0)
    _lead(o, 330, 409, 350, 434)
    o.append(_rect(440, 418, 54, 58, fill=PAPER, sw=1.2))
    wire(o, [(440, 418), (494, 476)], 1.0)
    _lines(o, 470, 500, ["Intrinsically safe",
                         "apparatus with galvanic", "isolation"], 7.0)
    _lead(o, 470, 494, 467, 478)
    o.append(_poly([(500, 520), (500, 390), (518, 390), (518, 370),
                    (536, 370), (536, 390), (580, 390), (580, 520)],
                   fill=PAPER, sw=1.1, close=True))
    _wavy(o, 502, 578, 438, 0.9)
    o.append(_line(502, 495, 578, 495, sw=0.8, dash="4 3"))
    wire(o, [(135, 476), (135, 510)], 1.0)
    earth(o, 135, 510)
    _lines(o, 150, 520, ["Connection to potential", "equalization system",
                         "(bonding connection)"], 7.0)
    _lead(o, 145, 526, 137, 518)
    _lines(o, 350, 520, ["Connection to potential", "equalization system",
                         "(bonding connection)"], 7.0)
    _lead(o, 345, 514, 252, 460)
    o.append(T(540, 500, "(Note 4)", 7.0))
    _lead(o, 536, 496, 494, 460)
    _lines(o, 590, 548, ["Zone 0 or 20 extends", "to lowest fluid",
                         "or power level"], 7.0)
    _lead(o, 585, 544, 578, 497)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.20")),
                "Hình 20.20 · Hai phương án cho mạch cách điện trong Vùng 0 "
                "hoặc Vùng 20 có cách ly galvani.  Ghi chú: (1) Cáp many lõi "
                "chỉ được chứa các mạch 'ia'. (2) Về nguyên tắc, mạch và màn "
                "che có thể nối vào hệ thống cân bằng điện thế (liên kết "
                "bonds) ở một trong hai đầu nhưng không được nối ở cả hai. "
                "(3) Cáp many lõi chỉ được chứa các mạch 'ia' trừ khi thiết bị "
                "an toàn nội tại có cách ly duy trì an toàn nội tại với các "
                "lỗi mạch 'ib' trong cáp. (4) Việc nối màn che (và mạch nếu "
                "cần) vào hệ thống cân bằng điện thế phải thực hiện tại ranh "
                "giới Vùng 0 hoặc 20",
                "Figure 20.20 · Two options for insulated circuits in Zone 0 "
                "or Zone 20 with galvanic isolation.  Notes: (1) Multicore may "
                "contain only 'ia' circuits. (2) The circuit and screen may, "
                "in principle, be connected to the potential equalization "
                "system (bonded) at either end but not both. (3) Multicore may "
                "contain only 'ia' circuits unless intrinsically safe "
                "apparatus with isolation maintains intrinsic safety with 'ib' "
                "circuit faults in the cable. (4) Connection of screen (and "
                "circuit if necessary) to potential equalization system should "
                "be at Zone 0 or 20 interface",
                "Hai phương án xếp chồng. Phương án trên: Associated apparatus "
                "with galvanic isolation (Note 1) bên khu vực không nguy hiểm "
                "nối Individual cable or Type A multicore (Note 1) qua ranh "
                "giới Zone 1, 21, 2 or 22 tới Intrinsically safe apparatus "
                "(fully insulated) trong Zone 0 or 20; chỉ có một Connection "
                "to potential equalization system (bonding connection) (Note 2) "
                "ở đầu thiết bị liên quan. Phương án dưới: Associated apparatus "
                "with galvanic isolation nối Individual cable or Type A "
                "multicore (Note 3) tới Intrinsically safe apparatus with "
                "galvanic isolation; có hai Connection to potential "
                "equalization system (bonding connection), và (Note 4) nằm "
                "tại ranh giới Zone 0 hoặc 20. Mỗi phương án có bình chứa với "
                "mặt chất lỏng và nhãn Zone 0 or 20 extends to lowest fluid or "
                "power level",
                "Two stacked options. Upper option: the Associated apparatus "
                "with galvanic isolation (Note 1) in the non-hazardous area "
                "feeds an Individual cable or Type A multicore (Note 1) across "
                "the Zone 1, 21, 2 or 22 boundary to an Intrinsically safe "
                "apparatus (fully insulated) in Zone 0 or 20; a single "
                "Connection to potential equalization system (bonding "
                "connection) (Note 2) sits at the associated apparatus end. "
                "Lower option: an Associated apparatus with galvanic isolation "
                "feeds an Individual cable or Type A multicore (Note 3) to an "
                "Intrinsically safe apparatus with galvanic isolation; there "
                "are two Connection to potential equalization system (bonding "
                "connection) instances and a (Note 4) at the Zone 0 or 20 "
                "interface. Each option has a vessel with a liquid surface and "
                "the label Zone 0 or 20 extends to lowest fluid or power level")


# ------------------------------------------------------------------ 20.21

@_reg
def fig_f2021():
    """Figure 20.21 - surge diverters and local steelwork bonding."""
    w, h = 680, 450
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    o.append(_line(250, 70, 250, 350, sw=1.1, dash="5 4"))
    _lines(o, 130, 76, ["Non-hazardous", "area"], 7.0)
    o.append(T(370, 76, "Zone 1, 21, 2 or 22", 7.2))
    o.append(T(580, 76, "Zone 0 or 20", 7.2))

    o.append(_rect(90, 160, 60, 70, fill=PAPER, sw=1.2))
    wire(o, [(50, 180), (90, 180)], 1.1)
    wire(o, [(50, 205), (90, 205)], 1.1)
    wire(o, [(150, 180), (385, 180)], 1.3)
    wire(o, [(150, 205), (385, 205)], 1.3)
    wire(o, [(120, 230), (120, 290)], 1.0)
    earth(o, 120, 290)
    _lines(o, 170, 320, ["Connection to potential equalization",
                         "system", "(Bonding connection)"], 7.0)
    _lead(o, 165, 316, 122, 302)
    _lines(o, 300, 142, ["Individual cable or", "Type A multicore",
                         "(Note 4)"], 7.0)
    _lead(o, 300, 157, 330, 180)

    o.append(_rect(385, 160, 55, 60, fill=PAPER, sw=1.2))
    wire(o, [(385, 160), (440, 220)], 1.0)
    _lines(o, 410, 250, ["Intrinsically safe", "apparatus with",
                         "galvanic isolation"], 7.0)
    _lead(o, 410, 244, 413, 222)

    for sx in (452, 470):
        o.append(_rect(sx - 7, 174, 14, 32, fill=PAPER, sw=1.0))
        wire(o, [(sx - 7, 190), (sx + 7, 190)], 0.9)
        wire(o, [(sx, 206), (sx, 218)], 1.0)
    _lines(o, 455, 118, ["Surge diverters", "(Note 2)"], 7.0)
    _lead(o, 450, 126, 452, 172)
    _lead(o, 465, 126, 470, 172)

    o.append(_rect(490, 168, 26, 46, fill=PAPER, sw=1.1))
    _lines(o, 545, 108, ["Intrinsically safe", "apparatus", "(Note 1)"], 7.0)
    _lead(o, 530, 120, 504, 166)

    o.append(_poly([(500, 300), (500, 140), (518, 140), (518, 118),
                    (538, 118), (538, 140), (630, 140), (630, 300)],
                   fill=PAPER, sw=1.1, close=True))
    _wavy(o, 502, 628, 206, 0.9)
    o.append(_line(502, 275, 628, 275, sw=0.8, dash="4 3"))

    o.append(_circle(488, 236, 3, fill=INK, sw=0, color=INK))
    wire(o, [(470, 218), (488, 236), (500, 236)], 1.1)
    _lines(o, 440, 320, ["Connection to local steelwork", "(Note 3)"], 7.0)
    _lead(o, 470, 314, 488, 240)
    _lines(o, 575, 330, ["Zone 0 or 20 extends to lowest",
                         "level of fluid or dust."], 7.0)
    _lead(o, 570, 326, 628, 277)

    return _fig(svg(w, h, "".join(o), esc("Figure 20.21")),
                "Hình 20.21 · Mạch điển hình cho thiết bị Vùng 0 hoặc 20 không "
                "có cách điện hiệu quả và khả năng lắp đặt các thiết bị chống "
                "sét đánh.  Ghi chú: (1) Thiết bị có thể không được cách ly "
                "hiệu quả (2) Chỉ cần thiết bị chống sét đánh khi có vấn đề về "
                "điện khí quyển. Nếu lắp phải đặt càng gần cửa vào Vùng 0 hoặc "
                "20 càng tốt (3) Kết nối vào kết cấu thép tại chỗ cũng cung "
                "cấp kết nối với hệ thống PE (kết nối bonds) thông qua kết cấu "
                "thép (4) Cáp chỉ được chứa các mạch 'ia' trừ khi thiết bị an "
                "toàn nội tại duy trì cách ly với các mạch 'ib'",
                "Figure 20.21 · Typical circuit for Zone 0 or 20 apparatus "
                "without effective insulation and possible installation of "
                "surge diverters.  Notes: (1) Apparatus may not be effectively "
                "isolated (2) Surge diverters only necessary where atmospheric "
                "electricity is a problem. If fitted must be as close to Zone "
                "0 or 20 entry as possible (3) Connection to local steelwork "
                "also provides connection to PE system (bonding connection) "
                "via steelwork (4) Cable may only contain 'ia' circuits unless "
                "intrinsically safe apparatus maintains isolation with 'ib' "
                "circuits",
                "Sơ đồ mạch không có cách điện hiệu quả: đường biên đứt nét "
                "chia Non-hazardous area với Zone 1, 21, 2 or 22. Associated "
                "apparatus bên trái nối Individual cable or Type A multicore "
                "(Note 4) tới Intrinsically safe apparatus with galvanic "
                "isolation, rồi tới Intrinsically safe apparatus (Note 1) "
                "trong Zone 0 or 20. Hai Surge diverters (Note 2) được đặt "
                "ngay trước cửa vào vùng. Tại Connection to local steelwork "
                "(Note 3), dẫn thể được nối vào kết cấu thép tại chỗ. Bình "
                "chứa có mặt chất lỏng dạng sóng và nhãn Zone 0 or 20 extends "
                "to lowest level of fluid or dust. Ở bên trái là Connection to "
                "potential equalization system (Bonding connection) dẫn tới "
                "tiếp đất",
                "Schematic of a circuit without effective insulation: a dashed "
                "boundary divides the Non-hazardous area from Zone 1, 21, 2 or "
                "22. The Associated apparatus at the left feeds an Individual "
                "cable or Type A multicore (Note 4) to an Intrinsically safe "
                "apparatus with galvanic isolation and then to an "
                "Intrinsically safe apparatus (Note 1) inside Zone 0 or 20. "
                "Two Surge diverters (Note 2) sit immediately before the zone "
                "entry. At Connection to local steelwork (Note 3) a conductor "
                "bonds to the local steelwork. The vessel has a wavy liquid "
                "surface and the label Zone 0 or 20 extends to lowest level of "
                "fluid or dust. On the left a Connection to potential "
                "equalization system (Bonding connection) runs to earth")
