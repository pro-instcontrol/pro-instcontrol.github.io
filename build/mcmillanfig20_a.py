# -*- coding: utf-8 -*-
"""Vector redraws of Figures 20.1-20.2 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 20 "Installation of intrinsically
safe apparatus/associated apparatus and intrinsically safe systems".

Both drawings are simplified vector redraws of the authoritative page renders
p588 and p592. Fig. 20.1 shows the non-hazardous/hazardous split, the upper
associated-apparatus/junction-box route across the multicore cable to the
intrinsically safe apparatus, and the lower alternative route through a barrier
box with normal industrial apparatus on the non-intrinsically safe side.
Fig. 20.2 shows the open cable tray and the cable duct, each divided by a rigid
divider, with light-blue intrinsically safe cables on one side and
non-intrinsically safe cables on the other. Printed English caption wording,
the artwork labels and the Fig. 20.2 Note are retained verbatim (including the
printed "marking on colouring"). Every callable returns the standard five-tuple
through ``mcmillanfig20_common._fig()`` and is registered in ``FIGS`` via
``@_reg``.
"""
from mcmillanfig20_common import (INK, PAPER, T, IT, _circle, _defs, _fig,
                                  _line, _rect, esc, make_registry,
                                  svg, wire)

FIGS, _reg = make_registry()

# Light-blue sheath used on intrinsically safe circuit cables in Fig. 20.2.
LBLUE = "#7fb2dd"


# ------------------------------------------------------------------ helpers

def _lead(o, pts):
    """Thin leader line, finished with a small dot at the labelled feature."""
    wire(o, pts, 0.7)
    x, y = pts[-1]
    o.append(_circle(x, y, 1.1, fill=INK, sw=0, color=INK))


def _unit(o, x, y, s=14):
    """A small square apparatus / junction-box unit."""
    o.append(_rect(x, y, s, s, fill=PAPER, sw=1.0))


def _terminations(o, x, y, w, h, ys):
    """A terminal strip with short internal bars, inside a junction box."""
    o.append(_rect(x, y, w, h, fill=PAPER, sw=1.0))
    for yy in ys:
        wire(o, [(x + 2, yy), (x + w - 2, yy)], 0.7)


def _circ(o, x, y, r=5.1, blue=False):
    """One cable cross-section; IS cables carry the light-blue sheath."""
    o.append(_circle(x, y, r, fill=LBLUE if blue else PAPER, sw=0.9,
                     color=INK))


# ------------------------------------------------------------------ 20.1

@_reg
def fig_f2001():
    """Figure 20.1 - basic multicore intrinsically safe installation."""
    w, h = 680, 455
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # The non-hazardous / hazardous area split.
    o.append(_line(332, 46, 332, 380, sw=1.1, dash="5 5"))
    o.append(T(105, 53, "Non-hazardous", 7.6, color=INK))
    o.append(T(105, 63, "area", 7.6, color=INK))
    o.append(T(490, 53, "Hazardous", 7.6, color=INK))
    o.append(T(490, 63, "area", 7.6, color=INK))

    # Upper left: associated apparatus feeding the individual IS circuits.
    o.append(_line(47, 80, 47, 190, sw=0.9, dash="4 3"))
    for cy in (92, 120, 148, 176):
        _unit(o, 40, cy - 7)
    for cy, ty in zip((92, 120, 148, 176), (118, 130, 142, 154)):
        wire(o, [(54, cy), (108, cy), (140, ty), (228, ty)], 0.9)
    o.append(T(95, 256, "Associated", 7.0, color=INK))
    o.append(T(95, 266, "apparatus", 7.0, color=INK))
    _lead(o, [(88, 252), (53, 182)])

    # Left junction box and its terminal strip.
    o.append(_rect(188, 100, 112, 76, fill=PAPER, sw=1.2))
    _terminations(o, 228, 112, 22, 52, (118, 130, 142, 154))
    wire(o, [(250, 118), (300, 118)], 0.9)
    wire(o, [(250, 130), (300, 130)], 0.9)
    wire(o, [(250, 142), (300, 142)], 0.9)
    wire(o, [(250, 154), (300, 154)], 0.9)
    o.append(T(244, 86, "Junction", 7.2, color=INK))
    o.append(T(244, 96, "box", 7.2, color=INK))
    o.append(T(180, 196, "Individual cables or panel", 7.0, color=INK))
    o.append(T(180, 206, "wiring (intrinsically safe", 7.0, color=INK))
    o.append(T(180, 216, "circuits)", 7.0, color=INK))
    _lead(o, [(180, 191), (214, 164)])

    # Multicore cable: four cores with the two wavy sheath edges at the break.
    for ty in (118, 130, 142, 154):
        wire(o, [(300, ty), (410, ty)], 1.0)
    for bx in (350, 362):
        pts = [(bx + (2 if i % 2 else -2), 104 + i * 7)
               for i in range(37)]
        wire(o, pts, 0.9)
    o.append(T(380, 70, "Multicore", 7.4, color=INK))
    o.append(T(380, 80, "cable", 7.4, color=INK))
    _lead(o, [(372, 84), (356, 103)])
    _lead(o, [(390, 84), (364, 103)])

    # Right junction box fanning out to individual intrinsically safe apparatus.
    o.append(_rect(410, 100, 112, 76, fill=PAPER, sw=1.2))
    _terminations(o, 450, 112, 22, 52, (118, 130, 142, 154))
    for ty in (118, 130, 142, 154):
        wire(o, [(410, ty), (450, ty)], 0.9)
        wire(o, [(472, ty), (522, ty)], 0.9)
    o.append(T(466, 86, "Junction", 7.2, color=INK))
    o.append(T(466, 96, "box", 7.2, color=INK))
    for ty, cy in zip((118, 130, 142, 154), (88, 116, 144, 172)):
        wire(o, [(522, ty), (552, ty), (580, cy)], 0.9)
        _unit(o, 580, cy - 7)
    o.append(T(470, 198, "Individual", 7.0, color=INK))
    o.append(T(470, 208, "cables", 7.0, color=INK))
    _lead(o, [(482, 193), (545, 145)])
    o.append(T(585, 210, "Intrinsically", 7.0, color=INK))
    o.append(T(585, 220, "safe", 7.0, color=INK))
    o.append(T(585, 230, "apparatus", 7.0, color=INK))
    _lead(o, [(578, 204), (587, 181)])

    # Lower left: the alternative approach using a barrier box.
    o.append(T(480, 282, "Alternative non-hazardous area", 7.2, color=INK))
    o.append(T(480, 292, "approach using barrier devices", 7.2, color=INK))
    o.append(T(245, 292, "Barrier box", 7.2, color=INK))
    _lead(o, [(245, 294), (245, 302)])
    o.append(_rect(188, 300, 112, 86, fill=PAPER, sw=1.2))
    o.append(_rect(224, 316, 42, 54, fill=PAPER, sw=1.0))
    for yy in (330, 344, 358):
        wire(o, [(224, yy), (266, yy)], 0.8)
    wire(o, [(245, 316), (245, 370)], 0.8)
    for cy, ty in zip((310, 340, 370, 400), (322, 336, 350, 364)):
        wire(o, [(54, cy), (110, cy), (188, ty)], 0.9)
        _unit(o, 40, cy - 7)
    wire(o, [(266, 343), (366, 343)], 1.0)
    o.append(T(345, 388, "Barrier devices", 7.2, color=INK, anchor="start"))
    _lead(o, [(343, 384), (262, 352)])
    o.append(T(485, 396, "intrinsically safe/non-intrinsically", 7.0,
               color=INK))
    o.append(T(485, 406, "safe interface", 7.0, color=INK))
    _lead(o, [(470, 390), (358, 346)])
    o.append(T(185, 392, "Individual cables or panel", 7.0, color=INK))
    o.append(T(185, 402, "wiring (non-intrinsically", 7.0, color=INK))
    o.append(T(185, 412, "safe circuits)", 7.0, color=INK))
    _lead(o, [(185, 387), (160, 366)])
    o.append(T(75, 428, "Normal industrial", 7.0, color=INK))
    o.append(T(75, 438, "apparatus", 7.0, color=INK))
    _lead(o, [(70, 424), (50, 408)])

    return _fig(svg(w, h, "".join(o), esc("Figure 20.1")),
                "Hình 20.1 · Lắp đặt an toàn nội tại điển hình bằng cáp "
                "nhiều lõi",
                "Figure 20.1 · Basic multicore cable intrinsically safe "
                "installation",
                "Sơ đồ chia đôi bởi đường nét đứt thành vùng không nguy hiểm "
                "bên trái và vùng nguy hiểm bên phải. Ở phía trên bên trái, "
                "bốn thiết bị liên quan (Associated apparatus) nối dây tới "
                "một hộp nối (Junction box) qua các dây cáp hoặc dây đấu "
                "bảng riêng lẻ của mạch an toàn nội tại. Từ hộp nối này, bốn "
                "lõi đi ngang qua cáp nhiều lõi (Multicore cable) có hai "
                "đường bao sóng ở chỗ cắt, vượt ranh giới sang vùng nguy "
                "hiểm rồi vào một hộp nối thứ hai; hộp này tách ra bốn dây "
                "cáp riêng lẻ (Individual cables) nối tới bốn thiết bị an "
                "toàn nội tại (Intrinsically safe apparatus). Ở phía dưới "
                "bên trái là cách tiếp cận thay thế trong vùng không nguy "
                "hiểm dùng thiết bị rào (barrier devices) đặt trong hộp rào "
                "(Barrier box): bốn thiết bị công nghiệp thông thường (Normal "
                "industrial apparatus) nối vào phía không an toàn nội tại "
                "qua các dây cáp hoặc dây đấu bảng riêng lẻ của mạch không "
                "an toàn nội tại, còn một dây đi sang bên phải tạo thành giao "
                "diện an toàn nội tại/không an toàn nội tại (intrinsically "
                "safe/non-intrinsically safe interface) nối vào cáp nhiều lõi "
                "đi vào vùng nguy hiểm",
                "Schematic split by a dashed line into a non-hazardous area on "
                "the left and a hazardous area on the right. At the upper "
                "left four items of associated apparatus feed a junction box "
                "through individual cables or panel wiring of intrinsically "
                "safe circuits. Four cores then cross the multicore cable, "
                "drawn with two wavy sheath edges at the break, pass the "
                "boundary into the hazardous area and enter a second junction "
                "box, which fans out to individual cables feeding intrinsically "
                "safe apparatus. At the lower left, the alternative "
                "non-hazardous area approach uses barrier devices inside a "
                "barrier box: normal industrial apparatus connects on the "
                "non-intrinsically safe side through individual cables or "
                "panel wiring of non-intrinsically safe circuits, and one line "
                "runs right across the interface marked intrinsically safe/"
                "non-intrinsically safe interface into the multicore cable "
                "towards the hazardous area")


# ------------------------------------------------------------------ 20.2

@_reg
def fig_f2002():
    """Figure 20.2 - mixed cables in a cable tray and duct with dividers."""
    w, h = 680, 326
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Divider label above the two drawings, with leaders to both dividers.
    o.append(T(350, 42, "Rigid divider", 7.4, color=INK))
    o.append(T(350, 52, "(earthed metal", 7.4, color=INK))
    o.append(T(350, 62, "or insulating)", 7.4, color=INK))
    _lead(o, [(310, 66), (182, 126)])
    _lead(o, [(390, 66), (505, 132)])

    # Left drawing: open cable tray with a vertical rigid divider.
    wire(o, [(70, 152), (70, 140)], 1.1)
    wire(o, [(70, 152), (290, 152)], 1.3)
    wire(o, [(290, 152), (290, 140)], 1.1)
    for xx in (88, 104, 120, 136, 152, 168):
        _circ(o, xx, 146, blue=True)
        _circ(o, xx, 135, blue=True)
    for xx in (192, 208, 224, 240, 256, 272):
        _circ(o, xx, 146)
        _circ(o, xx, 135)
    o.append(_rect(178, 126, 4, 26, fill=PAPER, sw=1.0))
    o.append(T(115, 94, "Securing", 7.2, color=INK))
    o.append(T(115, 104, "straps or loom", 7.2, color=INK))
    _lead(o, [(115, 108), (128, 136)])
    o.append(T(252, 94, "Securing", 7.2, color=INK))
    o.append(T(252, 104, "straps or loom", 7.2, color=INK))
    _lead(o, [(252, 108), (238, 136)])
    o.append(T(58, 178, "Open cable", 7.2, color=INK, anchor="end"))
    o.append(T(58, 188, "tray", 7.2, color=INK, anchor="end"))
    _lead(o, [(60, 178), (71, 152)])
    o.append(T(110, 210, "Intrinsically", 7.0, color=INK))
    o.append(T(110, 220, "safe circuit", 7.0, color=INK))
    o.append(T(110, 230, "cables", 7.0, color=INK))
    o.append(T(110, 240, "(labelled or", 7.0, color=INK))
    o.append(T(110, 250, "light-blue sheathed)", 7.0, color=INK))
    _lead(o, [(110, 204), (110, 161)])
    o.append(T(240, 210, "Non-intrinsically", 7.0, color=INK))
    o.append(T(240, 220, "safe circuit", 7.0, color=INK))
    o.append(T(240, 230, "cables", 7.0, color=INK))
    o.append(T(240, 240, "(must not be", 7.0, color=INK))
    o.append(T(240, 250, "light-blue sheathed)", 7.0, color=INK))
    _lead(o, [(240, 204), (240, 161)])

    # Right drawing: cable duct with the same rigid divider.
    o.append(_rect(390, 130, 230, 58, fill=PAPER, sw=1.2))
    o.append(_rect(503, 130, 4, 58, fill=PAPER, sw=1.0))
    for xx in (402, 418, 434, 450, 466, 482):
        _circ(o, xx, 180, blue=True)
        _circ(o, xx, 169, blue=True)
    for xx in (516, 532, 548, 564, 580, 596):
        _circ(o, xx, 180)
        _circ(o, xx, 169)
    o.append(T(585, 110, "Cable duct", 7.2, color=INK))
    o.append(T(585, 120, "(Note 1)", 7.2, color=INK))
    _lead(o, [(578, 116), (560, 130)])
    o.append(T(440, 244, "Intrinsically", 7.0, color=INK))
    o.append(T(440, 254, "safe circuit", 7.0, color=INK))
    o.append(T(440, 264, "cables", 7.0, color=INK))
    o.append(T(440, 274, "(need not be", 7.0, color=INK))
    o.append(T(440, 284, "restrained or", 7.0, color=INK))
    o.append(T(440, 294, "marked)", 7.0, color=INK))
    _lead(o, [(440, 238), (450, 172)])
    o.append(T(560, 244, "Non-intrinsically", 7.0, color=INK))
    o.append(T(560, 254, "safe circuit", 7.0, color=INK))
    o.append(T(560, 264, "cables", 7.0, color=INK))
    o.append(T(560, 274, "(need not be", 7.0, color=INK))
    o.append(T(560, 284, "restrained but", 7.0, color=INK))
    o.append(T(560, 294, "must not be", 7.0, color=INK))
    o.append(T(560, 304, "blue sheathed)", 7.0, color=INK))
    _lead(o, [(560, 238), (564, 172)])

    return _fig(svg(w, h, "".join(o), esc("Figure 20.2")),
                "Hình 20.2 · Khay cáp và ống dẫn chứa cáp hỗn hợp. Ghi chú: "
                "Vì các cáp của mạch an toàn nội tại không nhất thiết được "
                "đánh dấu hoặc có vỏ bọc màu xanh nhạt, nên việc đánh dấu "
                "hoặc tô màu là cần thiết trên phần ống dẫn chứa cáp của "
                "mạch an toàn nội tại",
                "Figure 20.2 · Cable tray and ducting containing mixed "
                "cables. Note: As the intrinsically safe circuit cables are "
                "not necessarily marked or light-blue sheathed then such "
                "marking on colouring is necessary on the part of the duct "
                "containing intrinsically safe circuit cables",
                "Hai bản vẽ cạnh nhau: bên trái là khay cáp hở (Open cable "
                "tray), bên phải là ống dẫn cáp (Cable duct) dạng hộp chữ "
                "nhật. Cả hai đều có vách ngăn cứng màu trắng đặt giữa "
                "(Rigid divider, earthed metal or insulating), tách cáp "
                "thành hai nhóm. Trên khay hở, mỗi nhóm cáp được giữ bằng "
                "dây buộc hoặc bó (Securing straps or loom); nhóm bên trái "
                "là cáp mạch an toàn nội tại có nhãn hoặc vỏ màu xanh nhạt "
                "(Intrinsically safe circuit cables, labelled or light-blue "
                "sheathed), nhóm bên phải là cáp mạch không an toàn nội tại "
                "không được có vỏ xanh nhạt (Non-intrinsically safe circuit "
                "cables, must not be light-blue sheathed). Trong ống dẫn, "
                "nhóm an toàn nội tại bên trái không cần buộc hoặc đánh "
                "dấu (need not be restrained or marked), nhóm không an toàn "
                "nội tại bên phải không cần buộc nhưng không được có vỏ "
                "xanh (need not be restrained but must not be blue sheathed); "
                "ống dẫn có nhãn Cable duct và (Note 1). Cáp an toàn nội tại "
                "được tô màu xanh nhạt để phân biệt với cáp còn lại",
                "Two drawings side by side: an open cable tray on the left "
                "and a rectangular cable duct on the right. Both carry a "
                "rigid vertical divider, labelled Rigid divider (earthed metal "
                "or insulating), separating two groups of cables. On the open "
                "tray each group is held by securing straps or loom; the left "
                "group is intrinsically safe circuit cables, labelled or "
                "light-blue sheathed, and the right group is non-intrinsically "
                "safe circuit cables which must not be light-blue sheathed. "
                "In the duct the intrinsically safe circuit cables on the left "
                "need not be restrained or marked, while the non-intrinsically "
                "safe circuit cables on the right need not be restrained but "
                "must not be blue sheathed; the duct is labelled Cable duct "
                "with (Note 1). The intrinsically safe cables are filled "
                "light blue to distinguish them from the others")
