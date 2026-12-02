# -*- coding: utf-8 -*-
"""Vector figures 24-1 to 24-13 for ABOK Unit 24, Industrial Networks.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 310-322 / printed pp. 316-328.  The thirteen printed drawings are
redrawn as clean SVG vector art with bilingual VI/EN labels; no raster
images are used.  Every callable returns the standard five-tuple through
``vfig._fig()``.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, PAPER, _arrow, _circle, _defs,
                  _ellipse, _fig, _line, _path, _poly, _rect, _txt, svg)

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


def BL(x, y, vi, en, fs=6.0, gap=8.0, anchor="middle", weight=""):
    """Bilingual label: VI above, EN below."""
    return (T(x, y, vi, fs, anchor=anchor)
            + T(x, y + gap, en, fs, anchor=anchor, color=GREY, weight=weight))


def _defs_u(tag):
    """vfig defs with ids namespaced so every figure has unique ids."""
    d = _defs()
    for a, b in (("a6", tag + "_a6"), ("a7", tag + "_a7"),
                 ("h6", tag + "_h6"), ("h7", tag + "_h7")):
        d = d.replace('"%s"' % a, '"%s"' % b)
    return d


def _finish(h, body, cap_vi, cap_en, aria_vi, aria_en):
    return _fig(svg(680, h, "".join(body), esc(aria_vi + " — " + aria_en)),
                cap_vi, cap_en, aria_vi, aria_en)


# ------------------------------------------------------------- primitives
def _socket(cx, cy, r=8.0, pins=5):
    """Circular M12-style socket: outer ring and small pin holes."""
    o = [_circle(cx, cy, r, fill="#ffffff", sw=1.0),
         _circle(cx, cy, r - 1.5, fill="none", sw=0.55, color="#aaaaaa")]
    for i in range(pins):
        a = -math.pi / 2.0 + i * 2.0 * math.pi / pins
        o.append(_circle(cx + (r - 3.2) * math.cos(a),
                         cy + (r - 3.2) * math.sin(a), 0.95,
                         fill=INK, sw=0))
    return "".join(o)


def _tall_module(x, y, w, h):
    """Upright 3D module with visible top and right faces and six sockets."""
    o = [_poly([(x, y), (x + w, y), (x + w + 12, y - 10), (x + 12, y - 10)],
               fill="#e2e2e2", sw=0.9, close=True),
         _poly([(x + w, y), (x + w + 12, y - 10),
                (x + w + 12, y + h - 10), (x + w, y + h)],
               fill="#cccccc", sw=0.9, close=True),
         _rect(x, y, w, h, fill="#f5f5f5", sw=1.0)]
    for cx in (x + w * 0.31, x + w * 0.69):
        for cy in (y + h * 0.19, y + h * 0.50, y + h * 0.81):
            o.append(_socket(cx, cy, 8))
    return "".join(o)


def _tilted_module(x, y, w, h, wires, colors):
    """Tilted 3D module: four sockets, left vampire clamp and right block."""
    A = (w, -16.0)
    B = (10.0, h)
    D = (12.0, -14.0)
    P = (x, y + 10)

    def pt(u, v):
        return (P[0] + u * A[0] + v * B[0], P[1] + u * A[1] + v * B[1])

    tl, tr, br, bl = pt(0, 0), pt(1, 0), pt(1, 1), pt(0, 1)
    o = [_poly([tl, tr, (tr[0] + D[0], tr[1] + D[1]),
                (tl[0] + D[0], tl[1] + D[1])],
               fill="#e4e4e4", sw=0.9, close=True),
         _poly([tr, (tr[0] + D[0], tr[1] + D[1]),
                (br[0] + D[0], br[1] + D[1]), br],
               fill="#cfcfcf", sw=0.9, close=True),
         _poly([tl, tr, br, bl], fill="#f7f7f7", sw=1.0, close=True)]
    for u in (0.34, 0.68):
        for v in (0.30, 0.70):
            cx, cy = pt(u, v)
            o.append(_socket(cx, cy, 9, pins=5))
    p1, p2 = pt(0, 0.24), pt(0, 0.76)
    o.append(_poly([(p1[0] - 44, p1[1] - 4), p1, p2, (p2[0] - 44, p2[1] + 4)],
                   fill="#d2d2d2", sw=0.9, close=True))
    q1, q2 = pt(1, 0.18), pt(1, 0.72)
    o.append(_poly([q1, (q1[0] + 40, q1[1] - 10),
                    (q2[0] + 40, q2[1] - 10), q2],
                   fill="#d2d2d2", sw=0.9, close=True))
    for i in range(wires):
        yy = p1[1] + 8 + i * 11
        o.append(_line(p1[0] - 44, yy, p1[0] - 66, yy + 2,
                       sw=2.6, color=colors[i % len(colors)]))
    return "".join(o)


def _screws(x, y, w, h, step=9):
    """Tiny terminal screws along all four edges of a junction box."""
    o = []
    for i in range(1, int(w / step)):
        sx = x + i * step
        o.append(_circle(sx, y + 3, 1.3, fill="#ffffff", sw=0.6))
        o.append(_circle(sx, y + h - 3, 1.3, fill="#ffffff", sw=0.6))
    for i in range(1, int(h / step)):
        sy = y + i * step
        o.append(_circle(x + 3, sy, 1.3, fill="#ffffff", sw=0.6))
        o.append(_circle(x + w - 3, sy, 1.3, fill="#ffffff", sw=0.6))
    return "".join(o)


def _sensor(cx, cy, color="#b5b5b5"):
    return (_circle(cx, cy, 12, fill=color, sw=0.8)
            + _circle(cx - 2, cy - 2, 7, fill="#dcdcdc", sw=0.6)
            + _rect(cx - 2, cy + 10, 4, 7, fill="#9a9a9a", sw=0.6))


def _valve(cx, cy, color="#9a9a9a"):
    return (_rect(cx - 7, cy - 18, 14, 10, fill="#bbbbbb", sw=0.7)
            + _rect(cx - 9, cy - 6, 18, 20, fill=color, sw=0.8)
            + _rect(cx - 14, cy - 9, 28, 4, fill="#777777", sw=0.7)
            + _rect(cx - 14, cy + 12, 28, 4, fill="#777777", sw=0.7)
            + _line(cx, cy + 16, cx, cy + 23, sw=1.6))


def _small_valve(cx, cy, color="#9a9a9a"):
    return (_rect(cx - 3, cy - 15, 6, 8, fill="#bbbbbb", sw=0.6)
            + _rect(cx - 5, cy - 4, 10, 18, fill=color, sw=0.7)
            + _rect(cx - 9, cy - 8, 18, 4, fill="#777777", sw=0.6)
            + _rect(cx - 8, cy + 14, 16, 3, fill="#777777", sw=0.6))


def _instrument_row(cx, cy):
    """One sensor, one flanged valve and one small valve in a fan."""
    return (_sensor(cx - 50, cy) + _valve(cx, cy + 6)
            + _small_valve(cx + 50, cy))


# ------------------------------------------------------------------ 24-1
@_reg
def fig_f241():
    """Figure 24-1: AS-interface Module, Round Cable."""
    o = [_tall_module(250, 22, 90, 150)]
    return _finish(
        190, o,
        "Hình 24-1 · Mô-đun AS-interface, cáp tròn",
        "Figure 24-1 · AS-interface Module, Round Cable",
        "Một mô-đun AS-interface đứng thẳng màu xám nhạt, dạng hộp chữ nhật ba chiều "
        "với mặt trên và mặt phải nhìn thấy, trên mặt trước có sáu ổ cắm M12 xếp thành "
        "hai cột ba hàng, mỗi ổ có vòng tròn và các lỗ chân nhỏ",
        "A single upright light-grey AS-interface module drawn as a 3D rectangular box "
        "with visible top and right faces; its front face carries six circular M12 "
        "sockets in a two-column by three-row grid, each with a ring and small pin holes")


# ------------------------------------------------------------------ 24-2
@_reg
def fig_f242():
    """Figure 24-2: AS-interface Modules, Flat Cable."""
    o = [_tilted_module(190, 50, 180, 100, 3, [INK, INK, "#bdbdbd"])]
    return _finish(
        190, o,
        "Hình 24-2 · Các mô-đun AS-interface, cáp dẹt",
        "Figure 24-2 · AS-interface Modules, Flat Cable",
        "Một mô-đun AS-interface xám nhạt nghiêng, mặt trước là hình bình hành với bốn ổ "
        "cắm M12 xếp hai hàng hai cột; khối kẹp bên trái có ba dây ngắn, hai đen một xám "
        "nhạt, khối kẹp bên phải không có dây",
        "One tilted light-grey AS-interface module with a slanted front face carrying "
        "four circular M12 sockets in a two by two grid; a clamp block on the left "
        "emits three short wires, two black and one light grey, while the right clamp "
        "block has no visible wires")


# ------------------------------------------------------------------ 24-3
@_reg
def fig_f243():
    """Figure 24-3: AS-interface Bare-wire Interface Module."""
    o = [
        _poly([(176, 150), (464, 150), (484, 170), (156, 170)],
              fill="#d3d3d3", sw=0.9, close=True),
        _rect(300, 168, 52, 10, fill="#c4c4c4", sw=0.8),
        _poly([(206, 106), (442, 106), (462, 150), (186, 150)],
              fill="#e0e0e0", sw=0.9, close=True),
        _poly([(206, 106), (442, 106), (426, 93), (222, 93)],
              fill="#eeeeee", sw=0.9, close=True),
        _poly([(240, 68), (408, 68), (426, 106), (222, 106)],
              fill="#e9e9e9", sw=0.9, close=True),
        _poly([(240, 68), (408, 68), (394, 55), (254, 55)],
              fill="#f4f4f4", sw=0.9, close=True),
        _poly([(274, 34), (374, 34), (388, 68), (260, 68)],
              fill="#f0f0f0", sw=0.9, close=True),
        _poly([(274, 34), (374, 34), (362, 22), (286, 22)],
              fill="#fafafa", sw=0.9, close=True),
    ]
    for yy in (44, 54, 62):
        for xx in (352, 362, 372):
            o.append(_rect(xx, yy, 2.6, 6, fill="#ffffff", sw=0.5))
    for yy in (78, 89, 100):
        for xx in (392, 402, 412):
            o.append(_rect(xx, yy, 2.6, 6, fill="#ffffff", sw=0.5))
    for xx in (214, 230, 246):
        o.append(_rect(xx, 136, 2.6, 7, fill="#ffffff", sw=0.5))
    return _finish(
        200, o,
        "Hình 24-3 · Mô-đun giao tiếp dây trần AS-interface",
        "Figure 24-3 · AS-interface Bare-wire Interface Module",
        "Vỏ nhựa xám nhạt dạng bậc thang gồm đế rộng có tab nhỏ phía trước và ba tầng "
        "hình thang thu dần lên trên; hai tầng trên có các khe ốc vít đứng nhỏ trên mặt "
        "trước để nối dây trần, vẽ theo phối cảnh nghiêng nhẹ",
        "A stepped light-grey plastic housing with a wide base plate and small front "
        "tab, topped by three progressively narrower trapezoidal tiers; the two upper "
        "tiers show rows of small vertical screw-terminal slots on their front faces, "
        "drawn in slight isometric perspective")


# ------------------------------------------------------------------ 24-4
@_reg
def fig_f244():
    """Figure 24-4: AS-interface Flat Cable."""
    tag = "f244"
    o = [_defs_u(tag)]
    o.append(BL(340, 12, "Đầu nối xuyên thủng", "Piercing Connectors",
                5.8, 9, weight="600"))
    o.append(_arrow(268, 30, 280, 62, sw=1.2, head=tag + "_a6"))
    o.append(_arrow(412, 30, 400, 62, sw=1.2, head=tag + "_a6"))
    o.append(_poly([(176, 66), (236, 66), (236, 72), (250, 72),
                    (250, 66), (330, 66), (330, 72), (344, 72),
                    (344, 66), (464, 66), (490, 88), (160, 88)],
                   fill="#cfcfcf", sw=0.9, close=True))
    for cx in (280, 400):
        o.append(_circle(cx, 77, 6, fill="#ffffff", sw=0.8))
        o.append(_circle(cx, 77, 3.6, fill=INK, sw=0))
    o.append(T(340, 100, "Cáp dẹt mã hóa cơ khí", 5.8, color=GREY))
    o.append(T(340, 109, "Mechanically coded flat cable", 7, weight="600"))
    o.append(_poly([(232, 132), (430, 132), (458, 148), (260, 148)],
                   fill="#dedede", sw=0.9, close=True))
    o.append(_poly([(232, 132), (260, 148), (260, 156), (232, 140)],
                   fill="#c0c0c0", sw=0.9, close=True))
    o.append(_poly([(232, 132), (430, 132), (446, 124), (248, 124)],
                   fill="#ececec", sw=0.9, close=True))
    o.append(_line(232, 138, 210, 141, sw=2.6, color=INK))
    o.append(_line(232, 145, 210, 148, sw=2.6, color="#bdbdbd"))
    return _finish(
        180, o,
        "Hình 24-4 · Cáp dẹt AS-interface",
        "Figure 24-4 · AS-interface Flat Cable",
        "Hình trên là mặt cắt dải cáp dẹt màu xám có gờ cắt ở cạnh trên biểu thị mã hóa "
        "cơ khí, hai mũi tên từ nhãn Piercing Connectors chỉ tới hai tiếp điểm xuyên "
        "thủng tròn màu đen; nhãn Mechanically coded flat cable nằm bên dưới. Hình dưới là "
        "đoạn cáp dẹt ba chiều có hai dẫn màu đen và xám nhạt thò ra ở đầu trái",
        "The upper drawing is a grey notched flat-cable strip whose stepped upper edge "
        "indicates mechanical coding; two arrows from the Piercing Connectors label "
        "point to two black circular piercing contacts, with the Mechanically coded "
        "flat cable label below. The lower drawing is a 3D perspective length of the "
        "same ribbon cable with two conductors, one black and one light grey, "
        "protruding from its left end")


# ------------------------------------------------------------------ 24-5
@_reg
def fig_f245():
    """Figure 24-5: DeviceNet Flat Cable."""
    tag = "f245"
    o = [_defs_u(tag)]
    o.append(BL(340, 12, "Đầu nối xuyên thủng", "Piercing Connectors",
                5.8, 9, weight="600"))
    for cx in (240, 300, 380, 440):
        o.append(_arrow(cx, 30, cx, 62, sw=1.2, head=tag + "_a6"))
    o.append(_poly([(180, 66), (262, 66), (262, 72), (276, 72),
                    (276, 66), (342, 66), (342, 72), (356, 72),
                    (356, 66), (416, 66), (416, 72), (430, 72),
                    (430, 66), (460, 66), (480, 88), (164, 88)],
                   fill="#cfcfcf", sw=0.9, close=True))
    for cx in (240, 300, 380, 440):
        o.append(_circle(cx, 77, 5.5, fill="#ffffff", sw=0.8))
        o.append(_circle(cx, 77, 3.2, fill=INK, sw=0))
    o.append(T(340, 100, "Cáp dẹt mã hóa cơ khí", 5.8, color=GREY))
    o.append(T(340, 109, "Mechanically coded flat cable", 7, weight="600"))
    o.append(_poly([(238, 132), (424, 132), (452, 148), (266, 148)],
                   fill="#dedede", sw=0.9, close=True))
    o.append(_poly([(238, 132), (266, 148), (266, 156), (238, 140)],
                   fill="#c0c0c0", sw=0.9, close=True))
    o.append(_poly([(238, 132), (424, 132), (440, 124), (254, 124)],
                   fill="#ececec", sw=0.9, close=True))
    for i, col in enumerate((INK, "#bdbdbd", INK, "#bdbdbd")):
        o.append(_line(238, 136 + i * 3, 214, 138 + i * 3,
                       sw=2.4, color=col))
    return _finish(
        180, o,
        "Hình 24-5 · Cáp dẹt DeviceNet",
        "Figure 24-5 · DeviceNet Flat Cable",
        "Cấu trúc hai phần giống hình 24-4 nhưng có bốn tiếp điểm xuyên thủng và bốn mũi "
        "tên từ nhãn Piercing Connectors; dải cáp dẹt màu xám có khuyết mã hóa cơ khí với "
        "nhãn Mechanically coded flat cable bên dưới, còn đoạn cáp ba chiều ở dưới có bốn "
        "dây luân phiên đen và xám nhạt thò ra ở đầu trái",
        "The same two-part construction as Figure 24-4 but with four piercing contacts "
        "and four arrows from the Piercing Connectors label; the grey notched strip "
        "carries the Mechanically coded flat cable label below, and the lower 3D ribbon "
        "has four conductors alternating black and light grey protruding from its "
        "left end")


# ------------------------------------------------------------------ 24-6
@_reg
def fig_f246():
    """Figure 24-6: DeviceNet Flat Cable Interface Module."""
    o = [_tilted_module(190, 50, 180, 100, 4,
                        [INK, "#bdbdbd", INK, "#bdbdbd"])]
    return _finish(
        190, o,
        "Hình 24-6 · Mô-đun giao tiếp cáp dẹt DeviceNet",
        "Figure 24-6 · DeviceNet Flat Cable Interface Module",
        "Mô-đun DeviceNet xám nhạt nghiêng, mặt trước hình bình hành có bốn ổ cắm M12 "
        "xếp hai hàng hai cột với các lỗ chân nhỏ; khối kẹp bên trái có bốn dây ngắn "
        "luân phiên đen và xám nhạt, khối kẹp bên phải nhô ra không có dây",
        "A tilted light-grey DeviceNet module whose slanted front face carries four "
        "circular M12 sockets in a two by two grid with small pin holes; a grey clamp "
        "block on the left emits four short wires alternating black and light grey, "
        "while another block projects from the right side without wires")


# ------------------------------------------------------------------ 24-7
@_reg
def fig_f247():
    """Figure 24-7: Fieldbus Foundation Registration Mark."""
    o = [
        _path("M298,58 C298,45 310,39 322,42 L322,70 C310,73 298,69 298,58 Z",
              fill="#777777", sw=0),
        _poly([(318, 42), (388, 33), (410, 48), (318, 53)],
              fill="#4c4c4c", sw=0, close=True),
        _rect(302, 70, 24, 20, fill="#555555", sw=0),
        _line(320, 56, 364, 56, sw=3.0, color="#888888"),
        _line(320, 64, 352, 64, sw=3.0, color="#888888"),
        _line(320, 72, 340, 72, sw=2.6, color="#888888"),
        _rect(388, 66, 26, 26, fill="#ffffff", sw=1.0),
        _path("M393,79 L400,86 L411,71", sw=2.0),
        T(418, 36, "TM", 5.5, color=GREY),
        T(356, 116, "FOUNDATION", 8, color=GREY, weight="600"),
    ]
    return _finish(
        140, o,
        "Hình 24-7 · Dấu đăng ký Fieldbus Foundation",
        "Figure 24-7 · Fieldbus Foundation Registration Mark",
        "Biểu tượng đăng ký đơn sắc gồm hình cờ xám đậm uốn cong ở bên trái với các vạch "
        "ngang xếp lớp, một ô vuông nhỏ có dấu kiểm ở góc dưới bên phải và chữ FOUNDATION "
        "màu xám ở bên dưới",
        "A monochrome registration mark: a dark-grey swept flag with a rounded arc at "
        "left and several horizontal stripes, a small square box containing a check "
        "mark at lower right, and the word FOUNDATION in grey capitals below")


# ------------------------------------------------------------------ 24-8
@_reg
def fig_f248():
    """Figure 24-8: Trunk and Spur (Chicken Foot)."""
    o = [_rect(310, 24, 60, 52, fill="#fbfbfb", sw=1.1),
         _screws(310, 24, 60, 52, 9)]
    o.append(T(436, 39, "Hộp đấu dây", 5.8, anchor="start"))
    o.append(T(436, 49, "Junction Box", 6.5, anchor="start", weight="600"))
    o.append(_line(324, 76, 180, 150, sw=1.6))
    o.append(_line(340, 76, 340, 152, sw=1.6))
    o.append(_line(356, 76, 500, 150, sw=1.6))
    o.append(_sensor(180, 166))
    o.append(_valve(340, 174))
    o.append(_small_valve(500, 166))
    return _finish(
        210, o,
        "Hình 24-8 · Thân và nhánh (chân gà)",
        "Figure 24-8 · Trunk and Spur (Chicken Foot)",
        "Ở phía trên là hộp đấu dây chữ nhật nhỏ có các ốc vít đầu dây dọc bốn cạnh, nhãn "
        "Junction Box ở bên phải; ba đường thẳng đen tỏa xuống từ cạnh dưới theo dạng chân "
        "gà tới ba thiết bị hiện trường: cảm biến tròn ở trái, van có mặt bích ở giữa và "
        "van nhỏ ở phải",
        "A small rectangular junction box with rows of terminal screws on all four "
        "edges sits at the top, labelled Junction Box at its right; three straight "
        "black lines fan downward like a chicken foot to three field instruments: a "
        "round grey sensor at lower left, a flanged valve at lower centre and a small "
        "valve or actuator at lower right")


# ------------------------------------------------------------------ 24-9
@_reg
def fig_f249():
    """Figure 24-9: H1 Fieldbus."""
    o = [
        _rect(398, 20, 56, 28, fill="#c9c9c9", sw=1.0),
        _ellipse(454, 34, 6, 14, fill="#b4b4b4", sw=0.9),
        _ellipse(398, 34, 5, 14, fill="#dadada", sw=0.9),
        T(470, 38, "Cáp nhiều lõi", 5.8, anchor="start"),
        T(470, 48, "Multicore cable", 6.5, anchor="start", weight="600"),
        _path("M402,48 C390,62 360,62 352,88", sw=1.5),
        _path("M414,48 C402,64 362,66 354,88", sw=1.5),
        _path("M426,48 C414,66 366,70 356,88", sw=1.5),
        _path("M438,48 C428,68 372,74 358,88", sw=1.5),
        _rect(344, 86, 18, 56, fill="#f2f2f2", sw=1.0),
    ]
    for sy in (92, 102, 112, 122, 132):
        o.append(_line(347, sy, 359, sy, sw=0.8, color="#888888"))
    o.append(T(330, 101, "Hộp đấu dây hiện trường", 5.8, anchor="end"))
    o.append(T(330, 111, "Field Marshalling Box", 6.3, anchor="end",
               weight="600"))
    o.append(_path("M350,142 C350,190 200,174 164,212", sw=1.5))
    o.append(_line(353, 142, 353, 214, sw=1.5))
    o.append(_path("M356,142 C356,190 506,174 530,212", sw=1.5))
    for bx in (150, 338, 518):
        o.append(_rect(bx, 212, 26, 30, fill="#fafafa", sw=1.0))
        o.append(_screws(bx, 212, 26, 30, 8))
    o.append(T(190, 221, "Hộp đấu dây", 5.8, anchor="start"))
    o.append(T(190, 231, "Junction Box", 6.3, anchor="start", weight="600"))
    for bx in (150, 338, 518):
        left, mid, right = bx + 13 - 50, bx + 13, bx + 13 + 50
        o.append(_line(bx + 6, 242, left, 292, sw=1.3))
        o.append(_line(bx + 13, 242, mid, 298, sw=1.3))
        o.append(_line(bx + 20, 242, right, 292, sw=1.3))
        o.append(_sensor(left, 306))
        o.append(_valve(mid, 312))
        o.append(_small_valve(right, 306))
    return _finish(
        360, o,
        "Hình 24-9 · Fieldbus H1",
        "Figure 24-9 · H1 Fieldbus",
        "Một thiết bị đầu cuối hình trụ ở trên có bốn đường cong dẫn vào thanh đầu dây "
        "đứng hẹp giữa hình, với nhãn Multicore cable và Field Marshalling Box; từ đó các "
        "đường dẫn tách sang ba hộp đấu dây nhỏ, mỗi hộp tỏa ba nhánh xuống một cảm biến "
        "tròn, một van mặt bích và một van nhỏ, tổng cộng chín thiết bị",
        "A grey cylindrical termination unit at the top sends four curved lines into a "
        "narrow vertical terminal strip at the centre, labelled Multicore cable and "
        "Field Marshalling Box; from there lines branch to three small junction boxes, "
        "each fanning three spurs down to a round sensor, a flanged valve and a small "
        "valve, nine instruments in all")


# ------------------------------------------------------------------ 24-10
@_reg
def fig_f2410():
    """Figure 24-10: Foundation Fieldbus Wiring."""
    o = [
        _poly([(294, 20), (390, 20), (402, 12), (306, 12)],
              fill="#e2e2e2", sw=0.9, close=True),
        _rect(294, 20, 96, 22, fill="#cfcfcf", sw=1.0),
    ]
    for i in range(7):
        o.append(_circle(303 + i * 12, 36, 2.2, fill="#555555", sw=0))
    o.append(T(402, 20, "Bộ chuyển mạch Ethernet", 5.8, anchor="start"))
    o.append(T(402, 29, "Ethernet switch", 6.5, anchor="start", weight="600"))
    o.append(_line(318, 42, 232, 120, sw=2.6))
    o.append(_line(366, 42, 450, 120, sw=2.6))
    o.append(T(448, 60, "Fieldbus HSE", 5.8, anchor="start", color=GREY))
    o.append(T(448, 70, "Foundation Fieldbus HSE", 6.3, anchor="start",
               weight="600"))
    o.append(_rect(180, 120, 100, 18, fill="#c9c9c9", sw=1.0))
    o.append(_rect(400, 120, 100, 18, fill="#c9c9c9", sw=1.0))
    o.append(T(340, 114, "Thiết bị liên kết", 5.8))
    o.append(T(340, 123, "Linking Device", 6.5, weight="600"))
    o.append(_line(230, 138, 230, 244, sw=2.2))
    o.append(_line(450, 138, 450, 244, sw=2.2))
    o.append(T(340, 178, "Fieldbus H1", 5.8, color=GREY))
    o.append(T(340, 188, "Foundation Fieldbus H1", 6.3, weight="600"))
    o.append(_sensor(230, 260))
    o.append(_line(450, 244, 520, 244, sw=2.2))
    o.append(_valve(450, 266))
    o.append(_small_valve(520, 262))
    return _finish(
        300, o,
        "Hình 24-10 · Sơ đồ đấu dây Foundation Fieldbus",
        "Figure 24-10 · Foundation Fieldbus Wiring",
        "Ở đỉnh là bộ chuyển mạch Ethernet xám có hàng cổng nhỏ, hai đường chéo đậm dẫn "
        "xuống hai thiết bị liên kết; nhãn Linking Device ở giữa và nhãn Foundation "
        "Fieldbus HSE bên phải. Mỗi thiết bị liên kết có một đoạn H1 đi xuống, đoạn trái "
        "kết thúc bằng một cảm biến tròn, đoạn phải kết thúc bằng van mặt bích và van nhỏ "
        "nối bằng nhánh ngang",
        "A grey Ethernet switch with a row of small ports at the top sends two thick "
        "diagonal lines down to two grey linking devices, with the Linking Device label "
        "between them and Foundation Fieldbus HSE beside the right path; each linking "
        "device drops to an H1 segment, the left ending in one round sensor and the "
        "right in a flanged valve and a small valve joined by a short horizontal branch")


# ------------------------------------------------------------------ 24-11
@_reg
def fig_f2411():
    """Figure 24-11: Interbus Topology."""
    tag = "f2411"
    o = [_defs_u(tag),
         _rect(70, 20, 530, 290, fill="#e8f2e8", sw=1.0),
         _path("M480,20 L600,20 L600,58", color="#b03a2e", sw=1.2)]
    o.append(_arrow(610, 72, 610, 288, sw=2.0, color=GREY, head=tag + "_a6"))
    o.append(_arrow(610, 288, 610, 72, sw=2.0, color=GREY, head=tag + "_a6"))
    o.append(T(636, 180, "13 km", 6.0))
    o.append(_arrow(112, 168, 112, 232, sw=1.8, color=GREY, head=tag + "_a6"))
    o.append(_arrow(112, 232, 112, 168, sw=1.8, color=GREY, head=tag + "_a6"))
    o.append(T(150, 250, "400 m", 6.0))

    def mod(cx, cy, w=14, h=18, vertical=True):
        o.append(_rect(cx - w / 2.0, cy - h / 2.0, w, h,
                       fill="#c2d2c2", sw=0.7))
        if vertical:
            for k in (1, 2, 3):
                o.append(_line(cx - w / 2.0 + 2, cy - h / 2.0 + k * 4,
                               cx + w / 2.0 - 2, cy - h / 2.0 + k * 4,
                               sw=0.5, color="#7d947d"))
        else:
            for k in (1, 2):
                o.append(_line(cx - w / 2.0 + k * 5, cy - h / 2.0 + 2,
                               cx - w / 2.0 + k * 5, cy + h / 2.0 - 2,
                               sw=0.5, color="#7d947d"))

    o.append(_rect(300, 38, 16, 48, fill="#b8c9b8", sw=0.8))
    for k in (1, 2, 3):
        o.append(_line(303, 38 + k * 11, 313, 38 + k * 11,
                       sw=0.6, color="#7d947d"))
    o.append(T(360, 49, "Bộ chủ", 5.8, anchor="start"))
    o.append(T(360, 59, "Master", 6.5, anchor="start", weight="600"))

    for cx, cy in ((308, 104), (308, 140), (308, 180), (308, 222)):
        mod(cx, cy)
    o.append(_line(308, 86, 308, 104, sw=1.0, color=GREEN))
    for a, b in ((104, 140), (140, 180), (180, 222)):
        o.append(_line(308, a, 308, b, sw=1.0, color=GREEN))
    o.append(_line(308, 118, 130, 118, sw=1.0, color=GREEN))
    for cx in (130, 166, 202):
        mod(cx, 118, w=16, h=16, vertical=False)
    o.append(_line(202, 118, 308, 118, sw=1.0, color=GREEN))
    o.append(_line(150, 126, 150, 198, sw=1.0, color=GREEN))
    mod(150, 158)
    mod(150, 196)
    o.append(_line(308, 150, 380, 150, sw=1.0, color=GREEN))
    mod(370, 150, w=16, h=16, vertical=False)
    mod(412, 150, w=16, h=18, vertical=True)
    o.append(_line(380, 150, 412, 150, sw=1.0, color=GREEN))
    o.append(_line(412, 150, 450, 150, sw=1.0, color=GREEN))
    o.append(_line(450, 150, 450, 172, sw=1.0, color=GREEN))
    o.append(T(400, 186, "20 m", 6.0))
    o.append(_line(308, 190, 380, 190, sw=1.0, color=GREEN))
    mod(380, 190, w=16, h=16, vertical=False)
    o.append(_line(396, 190, 500, 190, sw=1.0, color=GREEN))
    for cx in (420, 460, 500):
        mod(cx, 190, w=16, h=16, vertical=False)
    o.append(_line(308, 230, 380, 230, sw=1.0, color=GREEN))
    for cx in (380, 420, 460, 500):
        mod(cx, 230, w=14, h=14, vertical=False)
    o.append(_rect(368, 258, 18, 18, fill="#9aa89a", sw=0.7))
    o.append(_circle(397, 267, 8, fill="#9aa89a", sw=0.7))
    o.append(_rect(428, 260, 18, 14, fill="#9aa89a", sw=0.7))
    o.append(T(500, 262, "Bộ tớ", 5.8, anchor="start"))
    o.append(T(500, 272, "Slaves", 6.5, anchor="start", weight="600"))
    o.append(T(586, 300, "Source: Interbus Club", 5.5, anchor="end",
               color=GREY))
    return _finish(
        325, o,
        "Hình 24-11 · Cấu trúc Interbus",
        "Figure 24-11 · Interbus Topology",
        "Một bảng nền xanh nhạt chứa nhiều mô-đun vuông xám xanh nối bằng đường mảnh, "
        "mô-đun Master đứng ở đỉnh và trục xương sống chính giữa, các nhánh tỏa trái và "
        "phải tới cụm thiết bị Slaves; mũi tên hai đầu ngoài phải ghi 13 km, mũi tên nhỏ "
        "bên trái ghi 400 m, nhãn 20 m trên một nhánh và dòng Source: Interbus Club ở góc "
        "dưới bên phải",
        "A light-green panel holding many small grey-green square modules joined by "
        "thin green lines, a tall Master module at top centre above a central backbone, "
        "branches running left and right to a cluster of Slaves devices; a tall "
        "double-headed arrow outside the right edge reads 13 km, a smaller one at lower "
        "left reads 400 m, a branch is labelled 20 m, and Source: Interbus Club sits at "
        "bottom right inside the panel")


# ------------------------------------------------------------------ 24-12
@_reg
def fig_f2412():
    """Figure 24-12: Modbus Structure."""
    o = [
        _poly([(120, 26), (560, 26), (574, 16), (134, 16)],
              fill="#d8d8d8", sw=0.9, close=True),
        _rect(120, 26, 440, 52, fill="#c9c9c9", sw=1.0),
        _poly([(560, 26), (574, 16), (574, 68), (560, 78)],
              fill="#b9b9b9", sw=0.9, close=True),
        T(340, 44, "Lớp ứng dụng MODBUS", 5.8, color=GREY),
        T(340, 56, "MODBUS APPLICATION LAYER", 8, weight="600"),
    ]
    for cx in (195, 345, 505):
        o.append(_circle(cx, 78, 3.4, fill=INK, sw=0))
        o.append(_line(cx, 82, cx, 200, sw=1.5))
    o.append(_rect(120, 200, 150, 66, fill="#ffffff", sw=1.0))
    o.append(_rect(120, 200, 150, 28, fill="#d5d5d5", sw=1.0))
    o.append(T(195, 219, "Modbus Plus", 6.5, weight="600"))
    o.append(T(195, 252, "ANSI/EIA/TIA-485", 5.8))
    o.append(T(195, 262, "ISO 3309- HDLC", 5.8))
    o.append(_rect(270, 200, 150, 66, fill="#ffffff", sw=1.0))
    o.append(_rect(270, 200, 150, 28, fill="#d5d5d5", sw=1.0))
    o.append(T(345, 219, "Modbus ASCII/RTU", 6.5, weight="600"))
    o.append(T(345, 252, "ANSI/EIA/TIA", 5.8))
    o.append(T(345, 262, "232 or 485", 5.8))
    for yy in (104, 138, 172, 206, 246):
        h = 26 if yy != 246 else 40
        o.append(_poly([(450, yy), (570, yy), (582, yy - 8), (462, yy - 8)],
                       fill="#d8d8d8", sw=0.8, close=True))
        o.append(_rect(450, yy, 120, h, fill="#d5d5d5", sw=1.0))
        o.append(_poly([(570, yy), (582, yy - 8), (582, yy + h - 8),
                        (570, yy + h)], fill="#b9b9b9", sw=0.8, close=True))
    for yy, lab in ((116, "Modbus/TCP"), (150, "TCP"), (184, "IP"),
                    (218, "IEEE802.3")):
        o.append(T(510, yy, lab, 6.3, weight="600"))
    for yy in (130, 164, 198, 232):
        o.append(_circle(510, yy, 3.2, fill=INK, sw=0))
    o.append(T(510, 260, "Lớp vật lý Ethernet", 5.8, color=GREY))
    o.append(T(510, 270, "Ethernet Physical Layer", 6.3, weight="600"))
    return _finish(
        310, o,
        "Hình 24-12 · Cấu trúc Modbus",
        "Figure 24-12 · Modbus Structure",
        "Thanh ngang màu xám ba chiều ở trên mang nhãn MODBUS APPLICATION LAYER, ba "
        "đường đứng có chấm đen dẫn xuống: trái tới ô Modbus Plus và ANSI/EIA/TIA-485 / "
        "ISO 3309- HDLC, giữa tới Modbus ASCII/RTU và ANSI/EIA/TIA 232 or 485, phải tới "
        "chồng các ô Modbus/TCP, TCP, IP, IEEE802.3 và Ethernet Physical Layer",
        "A wide grey 3D bar across the top labelled MODBUS APPLICATION LAYER drops three "
        "vertical lines with solid dots: the left ends at a split box with Modbus Plus "
        "above ANSI/EIA/TIA-485 and ISO 3309- HDLC, the middle at Modbus ASCII/RTU above "
        "ANSI/EIA/TIA 232 or 485, and the right at a stack of Modbus/TCP, TCP, IP, "
        "IEEE802.3 and Ethernet Physical Layer boxes")


# ------------------------------------------------------------------ 24-13
@_reg
def fig_f2413():
    """Figure 24-13: Trunk and Spur."""
    o = [_rect(310, 24, 60, 52, fill="#fbfbfb", sw=1.1),
         _screws(310, 24, 60, 52, 9)]
    o.append(T(436, 39, "Hộp đấu dây", 5.8, anchor="start"))
    o.append(T(436, 49, "Junction Box", 6.5, anchor="start", weight="600"))
    o.append(_line(324, 76, 180, 150, sw=1.6))
    o.append(_line(340, 76, 340, 152, sw=1.6))
    o.append(_line(356, 76, 500, 150, sw=1.6))
    o.append(_sensor(180, 166, "#9fb6cc"))
    o.append(_valve(340, 174, "#7f9bb5"))
    o.append(_small_valve(500, 166, "#7f9bb5"))
    return _finish(
        210, o,
        "Hình 24-13 · Thân và nhánh",
        "Figure 24-13 · Trunk and Spur",
        "Hộp đấu dây chữ nhật nhỏ có ốc vít dọc bốn cạnh ở phía trên, nhãn Junction Box "
        "bên phải; ba đường thẳng đen tỏa xuống dạng thân và nhánh tới cảm biến tròn xanh "
        "xám ở trái, van mặt bích ở giữa và van nhỏ ở phải, không có nhãn chân gà",
        "A small rectangular junction box with terminal screws on all four edges at "
        "top, labelled Junction Box at its right; three straight black lines fan down "
        "in a plain trunk-and-spur layout to a round blue-grey sensor at lower left, a "
        "flanged valve at lower centre and a small valve at lower right")
