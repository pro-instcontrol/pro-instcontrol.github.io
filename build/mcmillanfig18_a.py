# -*- coding: utf-8 -*-
"""Vector redraws of Figures 18.1-18.6 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 18 "Installations in explosive
atmospheres of gas, vapour, mist and dust".

The six drawings are simplified vector redraws of the rendered pages p529-p534.
Fig. 18.1 is the fault-current return path with generator, two lattice pylons,
local supply transformer, five outgoing conductors and a dashed earth return;
Fig. 18.2 is the sharply peaked potential gradient at an earth rod; Fig. 18.3
is the one-line plant bonding system with its A/B/C legend; Figs 18.4-18.6 are
the compression glands, the protective gland boot and the armouring-to-PE
connection. Printed English caption wording, the in-figure labels and the two
numbered Notes of Fig. 18.6 are retained verbatim, including the printed
quirk "Non-amoured". Every callable returns the standard five-tuple through
``mcmillanfig18_common._fig()`` and is registered in ``FIGS`` via ``@_reg``.
"""
import math

from mcmillanfig18_common import (INK, PAPER, T, IT, _circle, _defs, _fig,
                                  _line, _path, _poly, _rect, earth, esc,
                                  hatch, make_registry, wire, zig)
from vfig import svg

FIGS, _reg = make_registry()


# ------------------------------------------------------------------ helpers

def _dot(o, x, y, r=2.0, color=INK):
    o.append(_circle(x, y, r, fill=color, sw=0, color=color))


def _sine_circle(o, cx, cy, r):
    """Generator symbol: a sine wave inside a circle."""
    o.append(_circle(cx, cy, r, fill=PAPER, sw=1.2))
    pts = []
    for i in range(29):
        t = i / 28.0
        pts.append((cx - r * 0.64 + t * r * 1.28,
                    cy - math.sin(t * 2 * math.pi) * r * 0.42))
    wire(o, pts, 1.1)


def _pylon(o, cx, base, top):
    """Triangular lattice tower with pointed cap and three insulator squares."""
    o.append(_poly([(cx - 15, base), (cx - 3, top), (cx + 15, base)],
                   fill=PAPER, sw=1.2, close=True))
    for k in range(1, 7):
        t = k / 7.0
        y = base + (top - base) * t
        hw = 15 - 12 * t
        wire(o, [(cx - hw, y), (cx + hw, y)], 0.7)
    for k in range(6):
        t0, t1 = k / 7.0, (k + 1) / 7.0
        y0, y1 = base + (top - base) * t0, base + (top - base) * t1
        hw0, hw1 = 15 - 12 * t0, 15 - 12 * t1
        wire(o, [(cx - hw0, y0), (cx + hw1, y1)], 0.6)
    o.append(_poly([(cx - 5, top + 6), (cx, top - 5), (cx + 5, top + 6)],
                   fill=PAPER, sw=1.1, close=True))
    for y in (base - 58, base - 46, base - 34):
        o.append(_rect(cx - 3, y - 3, 6, 6, fill=PAPER, sw=0.9))


def _break(o, x, y0, y1):
    """One wavy vertical break mark; a pair is drawn at x and x + 8."""
    pts = []
    for i in range(25):
        t = i / 24.0
        pts.append((x + 3.0 * math.sin(t * 4 * math.pi), y0 + (y1 - y0) * t))
    wire(o, pts, 1.1)


def _ground(o, x0, x1, y, gap=None):
    wire(o, [(x0, y), (x1, y)], 1.0)
    x = x0 + 4
    while x < x1:
        if not (gap and gap[0] - 7 < x < gap[1] + 7):
            wire(o, [(x, y + 1), (x - 4, y + 5)], 0.6)
        x += 10


def _bolt(o, x, y):
    wire(o, [(x - 2, y - 6), (x + 2, y - 1), (x - 1, y - 1), (x + 3, y + 6)],
         1.2)


def _delta(o, top, bl, br, teeth=4):
    zig(o, top, bl, teeth, 3.0)
    zig(o, bl, br, teeth, 3.0)
    zig(o, br, top, teeth, 3.0)
    for x, y in (top, bl, br):
        _dot(o, x, y, 1.8)


def _star(o, centre, ends, teeth=3):
    for e in ends:
        zig(o, centre, e, teeth, 2.8)
    _dot(o, centre[0], centre[1], 2.1)


def _arrow_tip(o, x, y, down=True):
    s = 1 if down else -1
    o.append(_poly([(x - 2.6, y - 5 * s), (x + 2.6, y - 5 * s), (x, y + s)],
                   fill=INK, sw=0, close=True))


def _steelwork(o, x, y, h, label):
    o.append(_rect(x, y, 12, h, fill=PAPER, sw=1.0))
    hatch(o, x, y, 12, h, step=6)
    for yy, w in ((y + h + 2, 16), (y + h + 6, 11), (y + h + 10, 6)):
        wire(o, [(x + 6 - w / 2.0, yy), (x + 6 + w / 2.0, yy)], 1.0)
    cx = x + 6
    for s, yy in ((label[0], y + h + 22), (label[1], y + h + 31),
                  ("Ground", y + h + 42)):
        o.append(T(cx, yy, s, 7.0))


# ------------------------------------------------------------------ 18.1

@_reg
def fig_f1801():
    """Figure 18.1 - typical fault current return via the ground (earth)."""
    w, h = 680, 286
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    o.append(T(250, 38, "Transmission", 7.4))
    o.append(T(250, 47, "lines", 7.4))
    o.append(T(64, 82, "Generator", 7.4))
    o.append(T(64, 91, "(power station)", 7.0))
    o.append(T(458, 62, "Local supply", 7.4))
    o.append(T(458, 71, "transformer", 7.4))

    # Generator inside a dashed box.
    o.append(_rect(36, 96, 56, 56, fill=PAPER, sw=1.0, dash="4 3"))
    _sine_circle(o, 64, 122, 16)
    for y in (110, 118, 126):
        wire(o, [(88, y), (160, y - 18 if y == 110 else (y - 14 if y == 118 else y - 10))])

    # Two lattice pylons and the three conductors between them.
    _pylon(o, 160, 178, 58)
    _pylon(o, 350, 178, 58)
    for a, b, c in ((92, 110, 92), (92, 118, 104), (92, 126, 116)):
        wire(o, [(a, b), (160, c), (246, c + 5)])
        wire(o, [(258, c + 5), (350, c), (410, c)])
    for x in (246, 254, 336, 344):
        _break(o, x, 86, 124)

    _ground(o, 20, 544, 178, gap=(246, 254))
    o.append(T(160, 190, "Ground", 7.0))
    o.append(T(350, 190, "Ground", 7.0))

    # Fault at the foot of the second pylon.
    _bolt(o, 350, 150)
    o.append(T(350, 164, "F", 7.6))

    # Local supply transformer: delta, laminated core, star.
    o.append(_rect(410, 78, 96, 76, fill=PAPER, sw=1.0, dash="4 3"))
    _delta(o, (432, 100), (420, 138), (444, 138), teeth=3)
    for yy in range(90, 146, 7):
        wire(o, [(452, yy), (462, yy)], 0.8)
    wire(o, [(452, 88), (452, 148)], 1.1)
    wire(o, [(462, 88), (462, 148)], 1.1)
    _star(o, (478, 116), [(478, 94), (496, 106), (496, 128)], teeth=3)
    _bolt(o, 432, 118)
    o.append(T(432, 146, "F", 7.6))

    # Five outgoing conductors.
    for y in (94, 104, 114, 124, 134):
        wire(o, [(496, y), (552, y)])
    for s, y in (("P", 97), ("P", 107), ("P", 117), ("N", 127), ("PE", 137)):
        o.append(T(560, y, s, 7.6, anchor="start"))

    # Star point, earth rod and D marker at the ground crossing.
    wire(o, [(478, 116), (478, 178)], 1.3)
    o.append(_rect(474, 178, 8, 30, fill=INK, sw=0))
    o.append(T(478, 218, "Earth", 7.0))
    o.append(T(478, 227, "rod", 7.0))
    o.append(T(448, 188, "D", 7.6))

    # Earth mat and the dashed fault-return path with D markers.
    o.append(_rect(70, 192, 64, 10, fill=PAPER, sw=1.0))
    hatch(o, 70, 192, 64, 10, step=6)
    o.append(T(102, 214, "Earth mat", 7.0))
    o.append(_poly([(134, 197), (190, 208), (280, 208), (370, 198),
                    (440, 188), (478, 180)], fill="none", sw=2.0,
                   dash="6 5"))
    for x, y in ((96, 186), (190, 202), (280, 202), (370, 192)):
        o.append(T(x, y, "D", 7.6))

    # Plain-text legend beneath the artwork.
    o.append(T(340, 262, "F = Faults to metal framework (insulation failure)",
               7.2))
    o.append(T(340, 274, "D = Path taken by fault return current", 7.2))

    return _fig(svg(w, h, "".join(o), esc("Figure 18.1")),
                "Hình 18.1 · Đường trở về điển hình của dòng sự cố qua mặt đất "
                "(đất)",
                "Figure 18.1 · Typical fault current return via the ground "
                "(earth)",
                "Sơ đồ đường trở về của dòng sự cố: máy phát có hình sin trong "
                "vòng tròn nằm trong hộp nét đứt bên trái, ba dây dẫn chạy qua "
                "hai cột tháp lưới hình tam giác có các vết gợn sóng ngắt "
                "giữa chừng, rồi tới máy biến áp cấp điện tại chỗ gồm cuộn tam "
                "giác, lõi nhiều thanh và cuộn hình sao. Năm dây dẫn ra có "
                "nhãn P P P N PE; điểm sao nối xuống cọc tiếp đất. Mặt đất có "
                "lưới tiếp đất bên trái và đường đứt nét mang các ký hiệu D "
                "chạy về cọc. Hai ký hiệu F kèm tia sét đánh dấu sự cố chạm "
                "khung kim loại. Chú giải: F = Faults to metal framework "
                "(insulation failure); D = Path taken by fault return current",
                "A generator drawn as a sine wave inside a circle in a dashed "
                "box at the left feeds three conductors across two triangular "
                "lattice pylons interrupted by wavy break marks and into a "
                "local supply transformer with a delta winding, laminated core "
                "and star winding. Five outgoing conductors are labelled P P P "
                "N PE, and the star point drops to an earth rod. Below ground "
                "an earth mat at the left connects by a thick dashed path "
                "marked D to the earth rod. Two F markers with lightning bolts "
                "show faults to metal framework. The legend reads F = Faults "
                "to metal framework (insulation failure) and D = Path taken by "
                "fault return current")


# ------------------------------------------------------------------ 18.2

@_reg
def fig_f1802():
    """Figure 18.2 - potential gradient at an earth rod site."""
    w, h = 680, 185
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    o.append(T(340, 26, "(Earth rod 0.1 m diam. 3 m long)", 7.2))
    o.append(T(340, 44, "Earth", 7.4))
    o.append(T(340, 53, "rod", 7.4))

    # Axes and the sharply peaked curve.
    wire(o, [(180, 150), (500, 150)], 1.0)
    wire(o, [(340, 150), (340, 62)], 1.0)

    def vx(d):
        return 340.0 + d * 80.0

    def vy(v):
        return 150.0 - 88.0 * v

    def vfun(d):
        return 1.0 / (1.0 + (d / 0.13) ** 2)

    pts = []
    for i in range(241):
        d = -2.0 + 4.0 * i / 240.0
        pts.append((vx(d), vy(vfun(d))))
    wire(o, pts, 1.6)
    for d in (-0.60, -0.45, -0.30, -0.20, -0.13, 0.13, 0.20, 0.30, 0.45, 0.60):
        _dot(o, vx(d), vy(vfun(d)), 1.7)

    # Y ticks to the right of the centre line and the two-line legend.
    for v, lab, yy in ((1.0, "V", 64), (0.8, "0.8 V", 82),
                       (0.6, "0.6 V", 100), (0.4, "0.4 V", 117),
                       (0.2, "0.2 V", 135)):
        wire(o, [(348, vy(v)), (358, vy(v))], 0.9)
        o.append(T(364, yy, lab, 7.0, anchor="start"))
    o.append(T(450, 104, "V = Fault voltage", 7.2, anchor="start"))
    o.append(T(450, 114, "at earth rod", 7.2, anchor="start"))

    # Mirrored distance ticks.
    for d in (-2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0):
        x = vx(d)
        wire(o, [(x, 150), (x, 154)], 0.8)
        o.append(T(x, 166, "%.1f" % abs(d) if d else "0", 7.0))
    o.append(T(580, 158, "Distance from", 7.0))
    o.append(T(580, 168, "earth rod (m)", 7.0))

    return _fig(svg(w, h, "".join(o), esc("Figure 18.2")),
                "Hình 18.2 · Gradien thế điển hình tại vị trí cọc tiếp đất",
                "Figure 18.2 · Typical potential gradient at earth rod site",
                "Đồ thị đối xứng có đỉnh hẹp và sắc tại cọc tiếp đất ở giữa, "
                "giảm dần về đường nền ở hai phía ±2,0 m, với các chấm đo "
                "nhỏ dọc hai sườn. Phía trên ghi (Earth rod 0.1 m diam. 3 m "
                "long) và nhãn Earth / rod. Các vạch trục tung bên phải ghi "
                "V, 0.8 V, 0.6 V, 0.4 V và 0.2 V; chú giải ghi V = Fault "
                "voltage / at earth rod. Trục hoành có các vạch 2.0 1.5 1.0 "
                "0.5 0 0.5 1.0 1.5 2.0 và nhãn Distance from / earth rod (m)",
                "A symmetric, sharply and narrowly peaked curve rises at the "
                "central earth rod and decays to the baseline at plus or minus "
                "2.0 m, with small solid sample dots on both flanks. The note "
                "(Earth rod 0.1 m diam. 3 m long) is centred above, and the "
                "peak is labelled Earth / rod. Right-hand ticks read V, 0.8 V, "
                "0.6 V, 0.4 V and 0.2 V, with the legend V = Fault voltage / "
                "at earth rod. The mirrored distance ticks read 2.0 1.5 1.0 "
                "0.5 0 0.5 1.0 1.5 2.0, titled Distance from / earth rod (m)")


# ------------------------------------------------------------------ 18.3

@_reg
def fig_f1803():
    """Figure 18.3 - typical plant bonding system."""
    w, h = 680, 412
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    o.append(T(70, 46, "Site supply", 7.4))
    for x in (50, 70, 90):
        wire(o, [(x, 56), (x, 84)], 1.0)
        _arrow_tip(o, x, 84)

    # Supply transformer: site supply, delta, core, star and earth rod.
    o.append(_rect(36, 88, 180, 92, fill=PAPER, sw=1.0, dash="4 3"))
    _delta(o, (70, 104), (52, 156), (88, 156), teeth=3)
    o.append(_rect(117, 96, 6, 76, fill=INK, sw=0))
    _star(o, (170, 132), [(170, 100), (192, 114), (192, 150)], teeth=3)
    wire(o, [(170, 132), (170, 196)], 1.3)
    o.append(_rect(166, 196, 8, 18, fill=INK, sw=0))
    o.append(T(70, 196, "Supply", 7.0))
    o.append(T(70, 205, "transformer", 7.0))
    o.append(T(170, 224, "Earth", 7.0))
    o.append(T(170, 233, "rod", 7.0))

    # Five busbars with two pairs of wavy break marks.
    for y in (96, 108, 120, 132, 144):
        wire(o, [(192, y), (556, y)])
        _arrow_tip(o, 556, y)
    for x in (274, 282, 354, 362):
        _break(o, x, 92, 148)
    for s, y in (("Phase CDR", 99), ("Phase CDR", 111), ("Phase CDR", 123),
                 ("Neutral CDR", 135), ("Potential", 147),
                 ("equalisation", 156), ("CDR", 165)):
        o.append(T(564, y, s, 7.2, anchor="start"))

    # Two sets of apparatus taps into dashed conducting enclosures.
    for x, y in ((300, 96), (312, 132)):
        wire(o, [(x, y), (x, 170)])
        _dot(o, x, y, 2.0)
    o.append(_rect(282, 170, 62, 44, fill=PAPER, sw=1.0, dash="4 3"))
    for x, y in ((410, 96), (422, 120), (434, 144)):
        wire(o, [(x, y), (x, 170)])
        _dot(o, x, y, 2.0)
    o.append(_rect(398, 170, 62, 44, fill=PAPER, sw=1.0, dash="4 3"))

    o.append(T(313, 186, "Single phase", 7.0))
    o.append(T(313, 195, "apparatus", 7.0))
    o.append(T(429, 186, "3-Phase", 7.0))
    o.append(T(429, 195, "apparatus", 7.0))
    o.append(T(313, 226, "Conducting", 7.0))
    o.append(T(313, 235, "enclosure", 7.0))
    o.append(T(429, 226, "Conducting", 7.0))
    o.append(T(429, 235, "enclosure", 7.0))

    # A/B/C connection points on both enclosures.
    for ex in (344, 460):
        for yy in (180, 194, 208):
            _dot(o, ex, yy, 1.8)
            wire(o, [(ex + 2, yy), (ex + 7, yy)], 0.7)
        for lab, yy in (("A", 183), ("B", 197), ("C", 211)):
            o.append(T(ex + 10, yy, lab, 7.6, anchor="start"))

    # Local and conducting steelwork columns down to ground.
    _steelwork(o, 300, 248, 36, ("Local", "steelwork"))
    _steelwork(o, 378, 248, 36, ("Conducting", "steelwork"))
    _steelwork(o, 446, 248, 36, ("Local", "steelwork"))

    # Verbatim five-line A/B/C legend beneath the artwork.
    for s, y in (("A = Electrical supply connections", 352),
                 ("B = Connection of PE conductor to internal ‘earth’ terminal", 364),
                 ("(cable armouring may perform this function)", 376),
                 ("C = Connection of external ‘earth’ terminal to local steelwork", 388),
                 ("(normally by conductor but may be by enclosure fixing bolts)", 400)):
        o.append(T(340, y, s, 7.0))

    return _fig(svg(w, h, "".join(o), esc("Figure 18.3")),
                "Hình 18.3 · Hệ thống liên kết dẫn điện điển hình của nhà máy",
                "Figure 18.3 · Typical plant bonding system",
                "Sơ đồ một đường từ trái sang phải: nguồn công trường cấp vào "
                "máy biến áp có cuộn tam giác, lõi và cuộn sao nối cọc tiếp "
                "đất. Năm thanh dẫn ngang có hai cặp vết gợn sóng và mũi tên "
                "ở đầu phải, mang nhãn Phase CDR ba lần, Neutral CDR và "
                "Potential / equalisation / CDR. Hai nhóm thiết bị một pha và "
                "ba pha nối vào các vỏ dẫn điện nét đứt có các điểm A, B, C; "
                "bên dưới là các cột thép Local steelwork, Conducting "
                "steelwork và Local steelwork nối xuống Ground. Chú giải "
                "năm dòng định nghĩa A, B, C kèm hai câu trong ngoặc đơn",
                "A one-line plant bonding scheme reading left to right: a site "
                "supply feeds a transformer with a delta winding, core and star "
                "winding earthed at a rod. Five horizontal busbars, broken by "
                "two pairs of wavy marks and arrowed at the right, are labelled "
                "Phase CDR three times, Neutral CDR and Potential / "
                "equalisation / CDR. Single-phase and 3-phase apparatus tap into "
                "dashed conducting enclosures with A, B and C connection "
                "points; hatched Local steelwork, Conducting steelwork and "
                "Local steelwork columns descend to Ground. A five-line legend "
                "defines A, B and C with the two printed parentheticals")


def _ellipse_seal(o, cx, cy):
    """A dark annular rubber seal with a light cable core passing through."""
    o.append(_circle(cx, cy, 7, fill=INK, sw=0, color=INK))
    o.append(_circle(cx, cy, 3.2, fill=PAPER, sw=0, color=PAPER))


# ------------------------------------------------------------------ 18.4

@_reg
def fig_f1804():
    """Figure 18.4 - typical compression glands (two cross-sections)."""
    w, h = 680, 360
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # ---- upper drawing: armoured cable gland ----
    o.append(T(120, 120, "Inside of", 7.0))
    o.append(T(120, 129, "enclosure", 7.0))
    o.append(T(570, 120, "Outside of", 7.0))
    o.append(T(570, 129, "enclosure", 7.0))
    _break(o, 150, 112, 152)
    _break(o, 534, 112, 152)
    wire(o, [(156, 118), (528, 118)], 1.1)
    wire(o, [(156, 146), (528, 146)], 1.1)
    o.append(_rect(300, 110, 130, 44, fill=PAPER, sw=1.2))
    hatch(o, 300, 110, 130, 8)
    hatch(o, 300, 146, 130, 8)
    for x in (304, 312, 320, 328):
        wire(o, [(x, 110), (x, 106)], 0.9)
    o.append(_rect(418, 104, 6, 56, fill=INK, sw=0))
    for y in (120, 126, 132, 138):
        wire(o, [(306, y), (418, y)], 0.7)
    o.append(_poly([(306, 146), (316, 152), (326, 146)],
                   fill=INK, sw=0, close=True))
    o.append(_poly([(416, 146), (426, 152), (436, 146)],
                   fill=INK, sw=0, close=True))

    o.append(T(180, 96, "Cable bedding", 7.0))
    wire(o, [(200, 99), (250, 118)], 0.7)
    o.append(T(300, 70, "Thread for enclosure", 7.0))
    o.append(T(300, 79, "entry", 7.0))
    wire(o, [(312, 82), (306, 110)], 0.7)
    o.append(T(190, 168, "Inner seal", 7.0))
    o.append(T(190, 177, "on bedding", 7.0))
    o.append(T(190, 186, "(Flameproof enclosure", 7.0))
    o.append(T(190, 195, "limit)", 7.0))
    wire(o, [(206, 164), (312, 148)], 0.7)
    o.append(T(330, 180, "Armour", 7.0))
    o.append(T(330, 189, "clamp", 7.0))
    wire(o, [(334, 176), (338, 154)], 0.7)
    o.append(T(420, 166, "Cable armouring", 7.0))
    wire(o, [(420, 162), (400, 148)], 0.7)
    o.append(T(520, 170, "Outer weather", 7.0))
    o.append(T(520, 179, "seal", 7.0))
    wire(o, [(516, 166), (428, 150)], 0.7)
    o.append(IT(340, 224, "Armoured cable gland", 7.6))

    # ---- lower drawing: non-armoured cable gland ----
    o.append(T(120, 292, "Inside of", 7.0))
    o.append(T(120, 301, "enclosure", 7.0))
    o.append(T(570, 292, "Outside of", 7.0))
    o.append(T(570, 301, "enclosure", 7.0))
    _break(o, 150, 282, 316)
    _break(o, 534, 282, 316)
    wire(o, [(156, 286), (528, 286)], 1.1)
    wire(o, [(156, 306), (528, 306)], 1.1)
    o.append(_rect(302, 278, 118, 36, fill=PAPER, sw=1.2))
    hatch(o, 302, 278, 118, 7)
    hatch(o, 302, 307, 118, 7)
    o.append(_rect(420, 274, 6, 44, fill=INK, sw=0))
    _ellipse_seal(o, 334, 295)
    _ellipse_seal(o, 386, 295)

    o.append(T(180, 252, "Thread for enclosure", 7.0))
    o.append(T(180, 261, "entry", 7.0))
    wire(o, [(200, 264), (306, 278)], 0.7)
    o.append(T(330, 250, "Combined weather and inner seal", 7.0))
    o.append(T(330, 259, "(flameproof enclosure limit)", 7.0))
    wire(o, [(340, 262), (358, 280)], 0.7)
    o.append(T(200, 326, "Cable outer sheath", 7.0))
    wire(o, [(206, 322), (240, 306)], 0.7)
    o.append(IT(340, 344, "Non-amoured cable gland", 7.6))

    return _fig(svg(w, h, "".join(o), esc("Figure 18.4")),
                "Hình 18.4 · Đầu nối cáp kiểu ép điển hình",
                "Figure 18.4 · Typical compression glands",
                "Hai mặt cắt dọc của đầu nối cáp. Hình trên là đầu nối cáp "
                "giáp: dây cáp nằm ngang giữa Inside of enclosure và Outside "
                "of enclosure, thân đầu nối có ren, có lớp lót cáp, lớp giáp, "
                "kẹp giáp, vòng kín trong trên lớp lót (giới hạn vỏ chống cháy "
                "Flameproof enclosure limit) và vòng kín chống thời tiết ngoài; "
                "nhãn nghiêng Armoured cable gland. Hình dưới là đầu nối không "
                "giáp: vỏ bọc ngoài, ren vào thành vỏ và một vòng kín chung "
                "(flameproof enclosure limit) chữ thường; nhãn nghiêng "
                "Non-amoured cable gland giữ nguyên lỗi in thiếu chữ r",
                "Two longitudinal cross-sections through cable-entry glands. "
                "The upper armoured gland shows a horizontal cable between "
                "Inside of enclosure and Outside of enclosure, a threaded "
                "gland body, cable bedding, cable armouring, armour clamp, an "
                "inner seal on bedding at the Flameproof enclosure limit and "
                "an outer weather seal, with the italic sub-caption Armoured "
                "cable gland. The lower non-armoured gland shows the cable "
                "outer sheath, thread for enclosure entry and a combined "
                "weather and inner seal at the lower-case flameproof enclosure "
                "limit, with the italic sub-caption Non-amoured cable gland "
                "retaining the printed misspelling")


# ------------------------------------------------------------------ 18.5

@_reg
def fig_f1805():
    """Figure 18.5 - typical protective gland boot."""
    w, h = 680, 200
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # Cable and the tapered flexible boot.
    _break(o, 80, 88, 128)
    wire(o, [(86, 92), (410, 92)], 1.1)
    wire(o, [(86, 120), (410, 120)], 1.1)
    o.append(_poly([(150, 94), (210, 78), (410, 78), (410, 134),
                    (210, 134), (150, 118)], fill=PAPER, sw=1.8, close=True))
    wire(o, [(150, 94), (210, 78), (410, 78)], 1.8)
    wire(o, [(150, 118), (210, 134), (410, 134)], 1.8)
    for x in range(214, 410, 10):
        wire(o, [(x, 122), (x - 4, 132)], 0.6)

    # Gland with two rows of circles and a central dotted line.
    o.append(_rect(380, 70, 90, 72, fill=PAPER, sw=1.2))
    for y in (84, 104, 124):
        for x in (396, 416, 436, 456):
            o.append(_circle(x, y, 3.4, fill=PAPER, sw=0.9))
    for x in (406, 426, 446):
        wire(o, [(x, 72), (x, 140)], 0.6)

    # Wall slab and bolted flange.
    o.append(_rect(470, 50, 26, 130, fill=PAPER, sw=1.2))
    hatch(o, 470, 50, 26, 130, step=8)
    o.append(_rect(496, 90, 40, 34, fill=PAPER, sw=1.2))
    for x in (502, 510, 518, 526):
        wire(o, [(x, 94), (x, 120)], 0.9)

    o.append(T(60, 106, "Cable", 7.2))
    wire(o, [(68, 104), (86, 106)], 0.7)
    o.append(T(250, 54, "Flexible plastic", 7.0))
    o.append(T(250, 63, "boot", 7.0))
    wire(o, [(246, 66), (232, 80)], 0.7)
    o.append(T(420, 54, "Gland", 7.2))
    wire(o, [(420, 57), (420, 70)], 0.7)
    o.append(T(250, 160, "Insulating compound (grease type)", 7.0))
    o.append(T(250, 169, "filling", 7.0))
    wire(o, [(276, 156), (300, 130)], 0.7)
    o.append(T(520, 44, "Enclosure wall", 7.0))
    wire(o, [(516, 47), (486, 60)], 0.7)
    o.append(T(560, 96, "Enclosure", 7.0))
    o.append(T(560, 105, "interior", 7.0))

    return _fig(svg(w, h, "".join(o), esc("Figure 18.5")),
                "Hình 18.5 · Ốp bảo vệ đầu nối cáp điển hình",
                "Figure 18.5 · Typical protective gland boot",
                "Một dây cáp nằm ngang đi vào từ trái, được bọc bởi ống lót "
                "nhựa dẻo loe rộng dần rồi chạy song song qua thân đầu nối. "
                "Giữa ống và dây có vùng vật liệu chần dạng mỡ đánh dấu bằng "
                "vạch chấm. Thân đầu nối là hộp kim loại có hai hàng vòng tròn "
                "và đường chấm giữa, nằm ngay trước vách vỏ dày có gạch chéo; "
                "một bích bắt bulông xuyên qua vách sang phía Enclosure "
                "interior. Các nhãn gồm Cable, Flexible plastic / boot, "
                "Insulating compound (grease type) / filling, Gland, Enclosure "
                "wall và Enclosure / interior",
                "A horizontal cable enters from the left inside a tapered "
                "flexible plastic boot that narrows over the cable, flares out "
                "and then runs parallel over the gland. A dotted grease-type "
                "insulating compound filling lies between boot and cable. The "
                "gland is a rectangular metal body with two rows of small "
                "circles and a central dotted line immediately before a hatched "
                "enclosure wall; a bolted flange passes through the wall to the "
                "enclosure interior. Labels are Cable, Flexible plastic / boot, "
                "Insulating compound (grease type) / filling, Gland, Enclosure "
                "wall and Enclosure / interior")


# ------------------------------------------------------------------ 18.6

@_reg
def fig_f1806():
    """Figure 18.6 - armouring as PE connection to internal earth terminal."""
    w, h = 680, 305
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # ---- variant 1: spring/star washer and a conductor to the terminal ----
    o.append(T(170, 28, "Variant 1 — conductor to internal earth terminal", 7.0))
    o.append(_rect(150, 56, 16, 180, fill=PAPER, sw=1.1))
    hatch(o, 150, 56, 16, 180, step=8)
    _break(o, 150, 60, 100)
    _break(o, 166, 190, 232)
    o.append(_rect(90, 100, 60, 30, fill=PAPER, sw=1.2))
    hatch(o, 90, 100, 60, 8)
    hatch(o, 90, 122, 60, 8)
    for x in (94, 102, 110, 118):
        wire(o, [(x, 100), (x, 96)], 0.8)
    o.append(_rect(166, 98, 34, 34, fill=PAPER, sw=1.2))
    o.append(_rect(158, 106, 8, 18, fill=INK, sw=0))
    o.append(_rect(156, 112, 16, 6, fill=PAPER, sw=0.9))
    o.append(_rect(150, 166, 8, 26, fill=INK, sw=0))
    o.append(_rect(120, 186, 30, 6, fill=INK, sw=0))
    wire(o, [(150, 192), (194, 226)], 2.4, color=INK)
    _dot(o, 194, 226, 3.0)
    wire(o, [(194, 226), (290, 248)], 1.0, color=INK)

    o.append(T(76, 78, "Cable gland", 7.0))
    wire(o, [(92, 80), (104, 100)], 0.7)
    o.append(T(210, 96, "Gland", 7.0))
    o.append(T(210, 105, "retaining nut", 7.0))
    wire(o, [(206, 108), (190, 116)], 0.7)
    o.append(T(210, 124, "Spring or", 7.0))
    o.append(T(210, 133, "star washer (Note 1)", 7.0))
    wire(o, [(208, 136), (166, 116)], 0.7)
    o.append(T(220, 160, "Enclosure", 7.0))
    o.append(T(220, 169, "interior", 7.0))
    o.append(T(210, 186, "Earth tag", 7.0))
    wire(o, [(206, 184), (150, 178)], 0.7)
    o.append(T(235, 214, "Conductor connecting", 7.0))
    o.append(T(235, 223, "to internal earth", 7.0))
    o.append(T(235, 232, "terminal", 7.0))
    wire(o, [(228, 230), (270, 246)], 0.7)
    o.append(T(90, 224, "(Note 2)", 7.0))
    for lab, x, y in (("A", 110, 120), ("B", 142, 178), ("C", 302, 250)):
        o.append(T(x, y, lab, 7.6))

    # ---- variant 2: gland screwed in, five or more threads engaged ----
    o.append(T(510, 22, "Variant 2 — gland screwed into metal enclosure,", 7.0))
    o.append(T(510, 31, "5 or more threads engaged (Note 2)", 7.0))
    o.append(_rect(470, 56, 16, 180, fill=PAPER, sw=1.1))
    hatch(o, 470, 56, 16, 180, step=8)
    _break(o, 470, 60, 100)
    _break(o, 486, 190, 232)
    o.append(_rect(420, 100, 50, 30, fill=PAPER, sw=1.2))
    for x in (424, 432, 440, 448, 456):
        wire(o, [(x, 100), (x + 3, 130)], 0.7)
    hatch(o, 420, 122, 50, 8)
    o.append(_rect(486, 98, 34, 34, fill=PAPER, sw=1.2))
    o.append(_rect(452, 166, 8, 26, fill=INK, sw=0))
    o.append(_rect(422, 186, 30, 6, fill=INK, sw=0))
    o.append(_circle(500, 214, 3.0, fill=PAPER, sw=1.0))

    o.append(T(400, 78, "Cable gland", 7.0))
    wire(o, [(414, 80), (428, 100)], 0.7)
    o.append(T(540, 68, "Enclosure wall", 7.0))
    wire(o, [(536, 71), (486, 70)], 0.7)
    o.append(T(540, 100, "Gland retaining nut", 7.0))
    wire(o, [(536, 103), (512, 116)], 0.7)
    o.append(T(540, 150, "Enclosure", 7.0))
    o.append(T(540, 159, "interior", 7.0))
    o.append(T(400, 186, "Earth tag", 7.0))
    wire(o, [(416, 184), (456, 178)], 0.7)
    o.append(T(420, 224, "(Note 2)", 7.0))
    for lab, x, y in (("A", 440, 120), ("B", 462, 178), ("C", 512, 214)):
        o.append(T(x, y, lab, 7.6))

    # A/B/C key for the two connection sets.
    o.append(T(340, 276, "A = cable armouring at gland", 7.0))
    o.append(T(340, 287, "B = earth tag / washer connection", 7.0))
    o.append(T(340, 298, "C = internal earth terminal", 7.0))

    return _fig(svg(w, h, "".join(o), esc("Figure 18.6")),
                "Hình 18.6 · Sử dụng lớp giáp cáp làm kết nối PE tới cọc tiếp "
                "đất bên trong. Ghi chú: (1) Khi yêu cầu chống thời tiết bắt "
                "buộc phải có vòng đệm kín giữa đầu nối và thành vỏ ngoài, hoặc "
                "khi vỏ làm bằng nhựa, luôn cần vòng đệm lò xo để bù co ngót "
                "nguội và đàn hồi. (2) Khi đầu nối được vặn vào vỏ kim loại và "
                "ăn ren từ 5 ren trở lên, có thể không cần dây dẫn nối tới cọc "
                "tiếp đất bên trong",
                "Figure 18.6 · Using armouring as PE connection to internal "
                "earth terminal. Notes: (1) Where the weather sealing "
                "necessitates a sealing washer between the gland and outer "
                "enclosure wall or where the enclosure is plastic, a spring "
                "washer is always necessary to allow for resilience and cold "
                "flow. (2) Where gland is screwed into metal enclosure and 5 "
                "or more threads are engaged, the conductor connection to "
                "internal earth terminal may not be necessary",
                "Hai biến thể mặt cắt qua vách vỏ có gạch chéo cho thấy đầu nối "
                "cáp và lớp giáp cáp dùng làm dây bảo vệ PE. Biến thể 1 có "
                "vòng đệm lò xo (Spring or star washer (Note 1)), đai tiếp đất "
                "Earth tag dạng chữ L đậm và dây dẫn chạy xuống tới cọc tiếp "
                "đất bên trong; biến thể 2 có đầu nối vặn vào vỏ kim loại với "
                "năm ren trở lên, không cần dây dẫn đó. Các điểm nối A, B, C "
                "được đánh dấu trên cả hai biến thể và có chú giải ba dòng "
                "bên dưới. Các nhãn in giữ nguyên gồm Enclosure wall, Cable "
                "gland, Gland retaining nut, Enclosure interior, Earth tag, "
                "(Note 1), (Note 2) và Conductor connecting to internal earth "
                "terminal",
                "Two labelled wall-section variants show a cable gland through "
                "a hatched enclosure wall, with the cable armouring used as the "
                "PE connection. Variant 1 has a spring or star washer (Note 1), "
                "a thick L-shaped Earth tag and a conductor running down to the "
                "internal earth terminal; variant 2 has the gland screwed into "
                "the metal enclosure with five or more threads engaged, where "
                "that conductor may not be necessary. Connection points A, B "
                "and C are marked on both variants with a three-line key below. "
                "Printed labels retained include Enclosure wall, Cable gland, "
                "Gland retaining nut, Enclosure interior, Earth tag, (Note 1), "
                "(Note 2) and Conductor connecting to internal earth terminal")
