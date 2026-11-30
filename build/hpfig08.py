# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 8 (PDF pp. 66-82).

Eight simplified vector redrawings of fractionator process and control
diagrams.  Each public function returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, FILL, GREEN, GREY, INK, RED, _arrow, _circle,
                  _defs, _ellipse, _f, _fig, _line, _path, _poly, _rect,
                  _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


# ---------------------------------------------------------------- helpers
def _title(o, en, sub):
    o.append(_txt(340, 20, esc(en), 10.6, color=INK, weight="600"))
    o.append(_txt(340, 36, esc(sub), 7.4, color=GREY))


def _col(x, y, w, h, label, fill="#fdfcf9", size=7.0, r=7, stroke=INK):
    """Rounded tall vessel / fractionator column with a short label."""
    o = [_path(
        "M%s,%s L%s,%s A%s,%s 0 0 1 %s,%s L%s,%s A%s,%s 0 0 1 %s,%s "
        "L%s,%s A%s,%s 0 0 1 %s,%s L%s,%s A%s,%s 0 0 1 %s,%s Z"
        % (_f(x + r), _f(y), _f(x + w - r), _f(y),
           _f(r), _f(r), _f(x + w), _f(y + r),
           _f(x + w), _f(y + h - r),
           _f(r), _f(r), _f(x + w - r), _f(y + h),
           _f(x + r), _f(y + h),
           _f(r), _f(r), _f(x), _f(y + h - r),
           _f(x), _f(y + r),
           _f(r), _f(r), _f(x + r), _f(y)),
        fill=fill, sw=1.1, color=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    if lines:
        cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.4) / 2.0 + size * 0.36
        for i, ln in enumerate(lines):
            o.append(_txt(x + w / 2.0, cy + i * (size + 1.4), esc(ln), size,
                          color=INK, weight="600"))
    return "".join(o)


def _tank(x, y, w, h, label, size=7.0, fill="#fdfcf9"):
    """Small vessel with a shallow domed top."""
    o = [_path("M%s,%s Q%s,%s %s,%s L%s,%s L%s,%s Z"
               % (_f(x), _f(y + 9), _f(x + w / 2.0), _f(y - 3),
                  _f(x + w), _f(y + 9), _f(x + w), _f(y + h),
                  _f(x), _f(y + h)),
               fill=fill, sw=1.1, color=INK)]
    if label:
        o.append(_txt(x + w / 2.0, y + h - 8, esc(label), size,
                      color=INK, weight="600"))
    return "".join(o)


def _blk(x, y, w, h, label, fill="#eef3fb", hi=False, size=7.2, color=None):
    """Light-filled block with one to three short label lines."""
    stroke = BLUE if hi else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.1, stroke=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.4) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.4), esc(ln), size,
                      color=color or INK, weight="600" if hi else ""))
    return "".join(o)


def _tag(cx, cy, s, color=BLUE, r=9, size=7.0):
    """Instrument / setpoint bubble."""
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.1, color=color)
            + _txt(cx, cy + size * 0.36, esc(s), size, color=color,
                   weight="600"))


def _valve(cx, cy, color=INK, r=8):
    """Bow-tie control valve."""
    return (_poly([(cx - r, cy - 6), (cx - r, cy + 6), (cx, cy)],
                  fill="#b8bfc6", sw=1.0, color=color, close=True)
            + _poly([(cx + r, cy - 6), (cx + r, cy + 6), (cx, cy)],
                    fill="#b8bfc6", sw=1.0, color=color, close=True))


def _exch(cx, cy, color=INK, r=8):
    """Shell-and-tube exchanger / reboiler / condenser symbol."""
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.1, color=color)
            + _line(cx - r + 2, cy - r + 2, cx + r - 2, cy + r - 2,
                    sw=0.9, color=color)
            + _line(cx - r + 2, cy + r - 2, cx + r - 2, cy - r + 2,
                    sw=0.9, color=color))


def _furn(x, y, w, h, label="", size=6.8):
    """Heater / furnace box with a coil zigzag."""
    o = [_rect(x, y, w, h, fill="#fdfcf9", sw=1.1)]
    o.append(_poly([(x + 5, y + h * 0.66), (x + w * 0.36, y + h * 0.34),
                    (x + w * 0.64, y + h * 0.66), (x + w - 5, y + h * 0.34)],
                   sw=1.3, color=INK))
    if label:
        o.append(_txt(x + w / 2.0, y + h - 5, esc(label), size, color=GREY))
    return "".join(o)


def _sig(x1, y1, x2, y2, color=BLUE, sw=1.0):
    return _arrow(x1, y1, x2, y2, sw=sw, color=color, dash="4 3")


def _foot(o, h, extra=""):
    txt = "Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"
    if extra:
        txt = extra + "   " + txt
    o.append(_txt(340, h - 10, esc(txt), 6.8, color=GREY))


# ------------------------------------------------------------------ 8.1
@_reg
def fig_f081():
    """Figure 8.1 - fractionator with SmartProcess distillation optimizer."""
    w, h = 680, 470
    o = [_defs()]
    _title(o, "FRACTIONATOR - SMARTPROCESS OPTIMIZER (SIMPLIFIED)",
           "Distillation column with inferentials, reflux, steam and pressure loops")

    o.append(_col(190, 108, 70, 252, "Frac.\ncolumn", size=8.0))
    o.append(_tag(224, 200, "TI", size=6.6))

    # feed and flow measurement
    o.append(_arrow(24, 214, 190, 214, sw=1.6))
    o.append(_txt(60, 206, esc("Feed"), 8.0, color=INK, weight="600"))
    o.append(_tag(96, 214, "FT", size=6.6))
    o.append(_valve(150, 214))

    # overhead system and accumulator
    o.append(_line(225, 108, 225, 82, sw=1.5))
    o.append(_line(225, 82, 474, 82, sw=1.5))
    o.append(_tag(420, 82, "PC", size=6.4))
    o.append(_rect(474, 96, 78, 28, fill="#fdfcf9", sw=1.2))
    o.append(_txt(513, 114, esc("Accumulator"), 7.2, color=INK))
    o.append(_line(474, 110, 225, 110, sw=1.5, color=BLUE))
    o.append(_tag(340, 110, "FC", size=6.4))
    o.append(_txt(340, 101, esc("Reflux"), 7.6, color=BLUE, weight="600"))
    o.append(_arrow(552, 116, 656, 116, sw=1.6))
    o.append(_txt(604, 108, esc("Top product"), 8.0, color=INK, weight="600"))
    o.append(_tag(552, 140, "LC", size=6.4))
    o.append(_tag(620, 140, "QR", size=6.4))
    o.append(_txt(620, 158, esc("Top imp."), 7.2, color=GREY))

    # reboiler and steam
    o.append(_line(260, 360, 300, 360, sw=1.5))
    o.append(_exch(300, 360))
    o.append(_arrow(656, 388, 308, 388, sw=1.5, color=BLUE))
    o.append(_valve(390, 388, color=BLUE, r=7))
    o.append(_tag(340, 388, "FC", size=6.4))
    o.append(_txt(520, 380, esc("Steam"), 7.6, color=BLUE, weight="600"))
    o.append(_line(300, 360, 300, 388, sw=1.4, color=BLUE))

    # bottoms
    o.append(_line(225, 360, 225, 414, sw=1.5))
    o.append(_arrow(225, 414, 656, 414, sw=1.6))
    o.append(_txt(592, 406, esc("Bottom product"), 8.0, color=INK, weight="600"))
    o.append(_tag(340, 414, "LC", size=6.4))
    o.append(_tag(450, 414, "QR", size=6.4))
    o.append(_txt(450, 432, esc("Bottom imp."), 7.2, color=GREY))

    # control legend
    o.append(_txt(36, 300, esc("Variable key"), 7.6, color=INK,
                  anchor="start", weight="600"))
    for i, (lab, col) in enumerate((("Controlled", INK),
                                    ("Manipulated", BLUE),
                                    ("Disturbance", GREY))):
        yy = 318 + i * 18
        o.append(_arrow(36, yy, 66, yy, sw=1.4, color=col))
        o.append(_txt(74, yy + 2.6, esc(lab), 7.2, color=col, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Fractionator with a SmartProcess distillation optimizer, "
                "reflux accumulator, steam reboiler and quality inferentials"))
    return _fig(
        s,
        "Hình 8.1 · Sơ đồ đơn giản hóa của tháp phân đoạn với bộ tối ưu chưng cất SmartProcess: liệu đi vào tháp qua đồng hồ lưu lượng FT, dòng đỉnh qua bình chứa và dòng hồi lưu FC, sản phẩm đỉnh có các máy phân tích chất lượng QR và điểm đo PC, áp suất; đáy tháp có lò đun lại bằng hơi qua FC cùng sản phẩm đáy và các chỉ số đầu ra. Chú giải phân loại biến điều khiển, biến thao tác và nhiễu loạn. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 8.1 · Simplified fractionator with a SmartProcess distillation optimizer: feed enters through an FT flow element, overhead passes through an accumulator and an FC reflux loop, top product carries QR quality inferentials and a PC pressure point, and the bottom has a steam reboiler with an FC loop plus bottom product and quality readings. A key classifies controlled, manipulated and disturbance variables. This is a simplified vector redrawing.",
        "Tháp phân đoạn với hồi lưu, hơi đun lại, máy phân tích chất lượng đầu và đáy, cùng chú giải các loại biến.",
        "Fractionator with reflux, steam reboiler, top and bottom quality inferentials and a variable-type key")


# ------------------------------------------------------------------ 8.2
@_reg
def fig_f082():
    """Figure 8.2 - crude fractionator with crude assay and Connoisseur models."""
    w, h = 680, 420
    o = [_defs()]
    _title(o, "FRACTIONATOR (CRUDE) - ASSAY AND MODELS (SIMPLIFIED)",
           "Atmospheric tower with MRA crude characterization and Connoisseur and ROMeo models")

    o.append(_tank(54, 142, 50, 52, "Crude A", size=6.6))
    o.append(_tank(54, 224, 50, 52, "Crude B", size=6.6))
    o.append(_circle(146, 196, 11, fill="#ffffff", sw=1.2))
    o.append(_poly([(142, 190), (142, 202), (152, 196)],
                   fill="#eef3fb", sw=1.0, color=INK, close=True))
    o.append(_txt(146, 178, esc("Pump"), 6.6, color=GREY))
    o.append(_line(104, 168, 146, 168, sw=1.4))
    o.append(_line(104, 250, 146, 220, sw=1.4))
    o.append(_line(157, 196, 206, 196, sw=1.5))
    o.append(_line(206, 196, 206, 176, sw=1.5))

    o.append(_col(206, 88, 58, 256, "Atmos.\ntower", size=7.6))
    for yy, lab in ((118, "Off gas"), (162, "Naphtha"),
                    (206, "Kero"), (250, "LGO"), (294, "HGO")):
        o.append(_arrow(264, yy, 352, yy, sw=1.4))
        o.append(_txt(310, yy - 6, esc(lab), 7.0, color=INK))
    o.append(_line(235, 344, 235, 372, sw=1.4))
    o.append(_arrow(235, 372, 352, 372, sw=1.4))
    o.append(_txt(302, 364, esc("Resid."), 7.0, color=INK))

    o.append(_arrow(470, 230, 350, 230, sw=1.8, color=BLUE))
    o.append(_txt(410, 222, esc("Crude unit control"), 7.4,
                  color=BLUE, weight="600"))
    o.append(_txt(410, 240, esc("and optimization"), 7.4,
                  color=BLUE, weight="600"))

    o.append(_blk(470, 74, 186, 60,
                  "Connoisseur\nMPC modeling\nand optimization",
                  fill=FILL, size=7.6))
    o.append(_blk(470, 156, 186, 56,
                  "ROMeo\nmodeling and\noptimization",
                  fill="#eef3fb", size=7.6))
    o.append(_arrow(563, 156, 563, 136, sw=1.4, color=BLUE))
    o.append(_txt(563, 130, esc("Typical measurements"), 6.6,
                  color=BLUE))

    o.append(_blk(360, 280, 62, 30, "MRA", fill="#dbeafe",
                  hi=True, size=8.0))
    o.append(_sig(266, 300, 360, 296))
    o.append(_sig(422, 296, 470, 250))

    o.append(_rect(466, 262, 194, 118, fill="#fdfcf9", sw=1.2))
    o.append(_txt(563, 278, esc("Assay and product properties"), 7.4,
                  color=INK, weight="600"))
    for i, row in enumerate(("Boiling pt., Density", "Viscosity, Flash pt.",
                             "Pour pt., Freez pt.", "Distillation, API gravity",
                             "RON, Rvp")):
        o.append(_txt(476, 296 + i * 16, esc(row), 7.0, color=INK,
                      anchor="start"))
    o.append(_sig(470, 174, 500, 262))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Crude atmospheric fractionator with two crude tanks, MRA "
                "assay analyzer and Connoisseur and ROMeo optimization models"))
    return _fig(
        s,
        "Hình 8.2 · Sơ đồ đơn giản hóa của tháp chưng cất khí quyển dầu thô: hai bình Crude A và Crude B qua bơm cấp liệu vào tháp, các dòng sản phẩm gồm khí, naphtha, kerosene, LGO, HGO và cặn; tín hiệu điều khiển và tối ưu hóa dầu thô chỉ vào tháp. Máy phân tích MRA đặc trưng dầu thô cấp dữ liệu cho các mô hình Connoisseur và ROMeo, bảng thuộc tính liệt kê điểm sôi, tỷ trọng, độ nhớt, điểm chớp cháy, điểm đông, điểm chảy, chưng cất, API, RON và Rvp. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 8.2 · Simplified crude atmospheric fractionator: two crude tanks feed the tower through a pump and products include off gas, naphtha, kerosene, LGO, HGO and residuum, with a crude-unit control and optimization signal entering the column. An MRA analyzer characterizes the crude for Connoisseur and ROMeo models; the property panel lists boiling point, density, viscosity, flash point, pour point, freezing point, distillation, API gravity, RON and Rvp. This is a simplified vector redrawing.",
        "Tháp chưng cất dầu thô với hai bình chứa, máy phân tích MRA và các mô hình tối ưu Connoisseur và ROMeo.",
        "Crude atmospheric tower with two crude tanks, MRA analyzer and Connoisseur and ROMeo optimization models")


# ------------------------------------------------------------------ 8.3
@_reg
def fig_f083():
    """Figure 8.3 - crude tower with preheat train and Profit controller."""
    w, h = 680, 500
    o = [_defs()]
    _title(o, "FRACTIONATOR (CRUDE) - PROFIT CONTROL (SIMPLIFIED)",
           "Preheat train, furnace and crude tower with side strippers and product draws")

    # preheat train and constraints panel
    o.append(_rect(18, 62, 154, 118, fill="#fdfcf9", sw=1.2))
    o.append(_txt(95, 78, esc("Constraints"), 7.6, color=INK, weight="600"))
    for i, row in enumerate(("Naphtha 95%", "Kero 95%", "LGO 95%",
                             "HGO 95%", "Side draw P/A", "Economics")):
        o.append(_txt(26, 96 + i * 13, esc(row), 6.8, color=INK,
                      anchor="start"))
    o.append(_blk(112, 196, 106, 30, "Profit controller",
                  fill="#dbeafe", hi=True, size=7.4))

    for i, yy in enumerate((126, 148, 170)):
        o.append(_exch(96, yy, r=7))
        o.append(_line(109, yy, 180, yy, sw=1.2))
    o.append(_txt(58, 210, esc("Preheat train"), 6.8, color=GREY))
    o.append(_arrow(18, 286, 240, 286, sw=1.6))
    o.append(_txt(60, 278, esc("Crude feed"), 8.0, color=INK, weight="600"))
    o.append(_tag(150, 286, "FT", size=6.4))
    o.append(_valve(196, 286))
    o.append(_furn(240, 264, 48, 44, "Heater"))
    o.append(_arrow(18, 336, 240, 336, sw=1.4, color=GREEN))
    o.append(_txt(52, 328, esc("Fuel gas"), 7.4, color=GREEN, weight="600"))
    o.append(_tag(200, 336, "FC", color=GREEN, size=6.4))

    # main crude tower
    o.append(_col(322, 96, 56, 282, "Crude\ntower", size=7.4))
    o.append(_tag(350, 300, "TI", size=6.4))

    # overhead condenser and reflux drum
    o.append(_line(350, 96, 350, 72, sw=1.4))
    o.append(_exch(410, 72, r=7))
    o.append(_line(350, 72, 410, 72, sw=1.4))
    o.append(_txt(430, 64, esc("CW"), 6.8, color=BLUE))
    o.append(_rect(470, 84, 62, 24, fill="#fdfcf9", sw=1.1))
    o.append(_line(410, 72, 501, 72, sw=1.4))
    o.append(_line(501, 72, 501, 84, sw=1.4))
    o.append(_arrow(501, 96, 501, 118, sw=1.4, color=BLUE))
    o.append(_line(501, 118, 378, 118, sw=1.4, color=BLUE))
    o.append(_tag(440, 118, "FC", size=6.4))
    o.append(_arrow(532, 96, 656, 96, sw=1.5))
    o.append(_txt(594, 88, esc("Naphtha"), 7.6, color=INK, weight="600"))
    o.append(_tag(560, 96, "LC", size=6.4))

    # side strippers and products
    for cy, lab in ((196, "Kero"), (276, "LGO"), (340, "HGO")):
        o.append(_col(410, cy - 26, 24, 54, "", size=6.4, r=5))
        o.append(_arrow(378, cy, 410, cy, sw=1.3))
        o.append(_arrow(434, cy, 656, cy, sw=1.4))
        o.append(_txt(600, cy - 6, esc(lab), 7.4, color=INK, weight="600"))
        o.append(_tag(470, cy, "FC", size=6.2))
        o.append(_arrow(560, cy - 34, 470, cy - 34, sw=1.2, color=GREEN))
        o.append(_txt(574, cy - 40, esc("Stm."), 6.6, color=GREEN))
    o.append(_line(350, 378, 350, 408, sw=1.4))
    o.append(_arrow(350, 408, 656, 408, sw=1.6))
    o.append(_txt(600, 400, esc("Resid."), 7.6, color=INK, weight="600"))
    o.append(_tag(440, 408, "TC", size=6.4))

    o.append(_sig(218, 212, 322, 212))
    o.append(_sig(218, 286, 240, 286))
    o.append(_sig(165, 196, 322, 160))
    _foot(o, h, "Dashed blue: Profit controller targets")
    s = svg(w, h, "".join(o),
            esc("Crude fractionator with preheat train, heater, atmospheric "
                "tower, side strippers and Profit controller constraints"))
    return _fig(
        s,
        "Hình 8.3 · Sơ đồ đơn giản hóa của tháp dầu thô có dàn gia nhiệt sơ bộ, lò gia nhiệt, liệu dầu thô và khí nhiên liệu; tháp chính có bình ngưng và hồi lưu đỉnh, ba tháp rút cạnh cho kerosene, LGO và HGO với hơi cấp, còn dòng cặn đi ở đáy. Bảng giới hạn gồm điểm sôi 95 phần trăm của naphtha, kero, LGO, HGO, chênh lệch áp suất rút cạnh và kinh tế; bộ điều khiển Profit gửi giá trị đặt qua các tín hiệu đứt nét. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 8.3 · Simplified crude tower with a preheat train, heater, crude feed and fuel gas; the main column has an overhead condenser and reflux plus three side strippers for kerosene, LGO and HGO with steam, and a residuum bottoms draw. The constraint panel covers 95 percent points for naphtha, kero, LGO and HGO, side-draw pressure differences and economics, while the Profit controller sends targets over dashed signals. This is a simplified vector redrawing.",
        "Tháp dầu thô với dàn gia nhiệt, lò, bình ngưng đỉnh, ba tháp rút cạnh, cặn đáy và bộ điều khiển Profit.",
        "Crude tower with preheat train, heater, overhead condenser, three side strippers, residuum and Profit controller")


# ------------------------------------------------------------------ 8.4
@_reg
def fig_f084():
    """Figure 8.4 - FCCU main fractionator with RMPCt quality control."""
    w, h = 680, 470
    o = [_defs()]
    _title(o, "FRACTIONATOR (FCCU) - MAIN FRACTIONATOR (SIMPLIFIED)",
           "Reactor effluent, partial-pressure correction and product quality and heat-balance RMPCt")

    o.append(_blk(24, 66, 152, 34, "Partial pressure\ncorrection", size=7.0))

    o.append(_col(206, 112, 54, 248, "Main\nfrac.", size=7.6))
    o.append(_arrow(24, 296, 206, 296, sw=1.6))
    o.append(_txt(66, 288, esc("Reactor effluent"), 7.6,
                  color=INK, weight="600"))
    o.append(_tag(170, 296, "TI", size=6.2))

    # overhead and compressor
    o.append(_line(233, 112, 233, 84, sw=1.4))
    o.append(_exch(292, 84, r=7))
    o.append(_line(233, 84, 292, 84, sw=1.4))
    o.append(_rect(330, 100, 62, 24, fill="#fdfcf9", sw=1.1))
    o.append(_line(292, 84, 361, 84, sw=1.4))
    o.append(_line(361, 84, 361, 100, sw=1.4))
    o.append(_tag(300, 84, "PC", size=6.2))
    o.append(_poly([(414, 98), (414, 126), (440, 112)],
                   fill="#eef3fb", sw=1.1, color=INK, close=True))
    o.append(_line(392, 112, 414, 112, sw=1.4))
    o.append(_line(361, 112, 392, 112, sw=1.4))
    o.append(_arrow(440, 112, 520, 112, sw=1.4))
    o.append(_txt(482, 104, esc("Fuel gas"), 7.2, color=INK))
    o.append(_line(361, 124, 361, 152, sw=1.4, color=BLUE))
    o.append(_line(361, 152, 260, 152, sw=1.4, color=BLUE))
    o.append(_tag(310, 152, "FC", size=6.2))

    # side strippers, draws and product controls
    for cy, lab in ((196, "HCN"), (256, "LCO"), (316, "HCO")):
        o.append(_col(282, cy - 22, 22, 46, "", size=6.2, r=5))
        o.append(_arrow(260, cy, 282, cy, sw=1.3))
        o.append(_arrow(304, cy, 424, cy, sw=1.4))
        o.append(_txt(366, cy - 6, esc(lab), 7.4, color=INK, weight="600"))
        o.append(_tag(340, cy, "FC", size=6.2))
        o.append(_tag(404, cy, "TI", size=6.2))
        o.append(_arrow(520, cy, 556, cy, sw=1.2, color=GREEN))
        o.append(_txt(470, cy - 6, esc("Stm."), 6.6, color=GREEN))
    o.append(_line(233, 360, 233, 392, sw=1.4))
    o.append(_arrow(233, 392, 520, 392, sw=1.6))
    o.append(_txt(450, 384, esc("Slurry"), 7.6, color=INK, weight="600"))
    o.append(_tag(330, 392, "LC", size=6.2))

    o.append(_blk(556, 186, 104, 76,
                  "Product quality\nand heat balance\ncontrol RMPCt",
                  fill="#dbeafe", hi=True, size=7.0))
    o.append(_sig(556, 200, 404, 196))
    o.append(_sig(556, 232, 404, 256))
    o.append(_sig(556, 254, 424, 392))
    o.append(_sig(176, 84, 206, 132))
    o.append(_sig(608, 262, 608, 120))

    _foot(o, h, "Dashed blue: RMPCt targets and partial-pressure correction")
    s = svg(w, h, "".join(o),
            esc("FCCU main fractionator with reactor effluent, overhead "
                "compressor, side draws and product quality and heat-balance control"))
    return _fig(
        s,
        "Hình 8.4 · Sơ đồ đơn giản hóa của tháp phân đoạn chính FCCU: dòng hiệu ứng phản ứng Reactor effluent vào tháp, đầu tháp qua bình ngưng và máy nén khí nhiên liệu cùng dòng hồi lưu FC; các tháp rút cạnh cho HCN, LCO và HCO có hơi cấp và điểm đo FC, TI, đáy là dòng slurry. Khối điều khiển RMPCt về chất lượng sản phẩm và cân bằng nhiệt nhận hiệu chỉnh áp suất riêng phần, gửi giá trị đặt qua tín hiệu đứt nét. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 8.4 · Simplified FCCU main fractionator: reactor effluent enters the column, overhead passes through a condenser and compressor to fuel gas with an FC reflux loop, side strippers draw HCN, LCO and HCO with steam and FC and TI points, and slurry leaves the bottom. A RMPCt block for product quality and heat balance uses partial-pressure correction and sends targets over dashed signals. This is a simplified vector redrawing.",
        "Tháp phân đoạn chính FCCU với hiệu ứng phản ứng, máy nén đỉnh, các dòng HCN, LCO, HCO, slurry và điều khiển RMPCt.",
        "FCCU main fractionator with reactor effluent, overhead compressor, HCN, LCO, HCO, slurry and RMPCt control")


# ------------------------------------------------------------------ 8.5
@_reg
def fig_f085():
    """Figure 8.5 - heavy-oil fractionator with inferred properties."""
    w, h = 680, 480
    o = [_defs()]
    _title(o, "FRACTIONATOR (HEAVY OIL) - INFERRED PROPERTIES (SIMPLIFIED)",
           "Heavy-oil tower with crude charge, side strippers and energy optimization")

    # control blocks on the left
    o.append(_blk(20, 64, 136, 40, "Crude throughput\nmaximization", size=7.0))
    o.append(_blk(20, 122, 136, 40, "Pump around\ncontrol", size=7.0))
    o.append(_blk(20, 180, 136, 40, "Train energy\noptimization", size=7.0))
    o.append(_blk(20, 302, 136, 40, "Coil balancing\ncontrol", size=7.0))
    o.append(_blk(20, 360, 136, 40, "Combustion\ncontrol", size=7.0))

    # crude charge, exchangers and furnace
    o.append(_arrow(18, 158, 214, 158, sw=1.5))
    o.append(_txt(58, 150, esc("Crude charge"), 7.4,
                  color=INK, weight="600"))
    for cy in (146, 170):
        o.append(_exch(120, cy, r=7))
    o.append(_furn(214, 140, 40, 40, ""))
    o.append(_line(214, 158, 230, 158, sw=1.4))
    o.append(_arrow(254, 158, 302, 158, sw=1.5))
    o.append(_arrow(18, 420, 214, 420, sw=1.4, color=GREEN))
    o.append(_txt(48, 412, esc("Fuel gas"), 7.2, color=GREEN, weight="600"))
    o.append(_tag(176, 420, "FC", color=GREEN, size=6.2))
    o.append(_blk(20, 414, 136, 34, "%O2 control", size=7.2))
    o.append(_arrow(18, 398, 214, 398, sw=1.2, color=GREY))

    # main heavy-oil column
    o.append(_col(302, 94, 54, 300, "Heavy oil\nfrac.", size=7.4))
    o.append(_line(329, 94, 329, 72, sw=1.4))
    o.append(_arrow(329, 72, 470, 72, sw=1.4))
    o.append(_txt(400, 64, esc("Gas"), 7.4, color=INK))
    o.append(_tag(300, 72, "PC", size=6.2))

    # side strippers and products
    for cy, lab in ((132, "Gasoline"), (202, "Kerosene"),
                    (272, "LGO"), (342, "HGO")):
        o.append(_col(378, cy - 22, 22, 46, "", size=6.2, r=5))
        o.append(_arrow(356, cy, 378, cy, sw=1.3))
        o.append(_arrow(400, cy, 470, cy, sw=1.4))
        o.append(_txt(436, cy - 6, esc(lab), 7.4, color=INK, weight="600"))
        o.append(_tag(410, cy, "FC", size=6.2))
        o.append(_arrow(470, cy - 18, 440, cy - 18, sw=1.1, color=GREEN))
        o.append(_txt(478, cy - 14, esc("Stm."), 6.4, color=GREEN))
    o.append(_line(329, 394, 329, 420, sw=1.4))
    o.append(_arrow(329, 420, 470, 420, sw=1.5))
    o.append(_txt(408, 412, esc("Tapped crude"), 7.4, color=INK,
                  weight="600"))

    # right-side optimization blocks
    o.append(_blk(492, 96, 166, 40, "Pressure\nminimization", size=7.0))
    o.append(_blk(492, 152, 166, 58,
                  "Inferred product property\ncalculation and control",
                  fill="#dbeafe", hi=True, size=7.0))
    o.append(_blk(492, 226, 166, 40, "Pump around energy\noptimization", size=7.0))
    o.append(_blk(492, 282, 166, 40, "Stripping steam\noptimization", size=7.0))
    o.append(_blk(492, 338, 166, 40, "Outlet temperature\nor overhead control", size=7.0))
    o.append(_sig(492, 120, 356, 132))
    o.append(_sig(492, 182, 400, 202))
    o.append(_sig(492, 246, 378, 272))
    o.append(_sig(492, 302, 400, 342))
    o.append(_sig(492, 358, 356, 380))
    o.append(_sig(156, 84, 302, 120))
    o.append(_sig(156, 142, 214, 158))
    o.append(_sig(156, 200, 302, 260))
    o.append(_sig(156, 322, 234, 400))
    o.append(_sig(156, 380, 234, 420))

    _foot(o, h, "Dashed blue: optimization targets and inferred properties")
    s = svg(w, h, "".join(o),
            esc("Heavy-oil fractionator with crude charge, side strippers, "
                "inferred product properties and energy optimization"))
    return _fig(
        s,
        "Hình 8.5 · Sơ đồ đơn giản hóa của tháp phân đoạn dầu nặng: liệu dầu thô qua dàn trao đổi và lò gia nhiệt vào tháp, khí ra đỉnh, các tháp rút cạnh cho gasoline, kerosene, LGO và HGO có hơi cấp, cặn đi đáy. Các khối điều khiển gồm tối đa hóa thông lượng, điều khiển tuần hoàn bơm, tối ưu năng lượng, tính toán và điều khiển thuộc tính sản phẩm suy diễn, tối ưu hơi tách, cân bằng cuộn lò, điều khiển cháy, phần trăm oxy và điều khiển nhiệt độ đầu ra; áp suất được tối thiểu hóa. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 8.5 · Simplified heavy-oil fractionator: crude charge passes through exchangers and a heater into the tower, gas leaves the top, side strippers draw gasoline, kerosene, LGO and HGO with steam, and tapped crude leaves the bottom. Control blocks cover throughput maximization, pump-around control, energy optimization, inferred product property calculation and control, stripping-steam optimization, coil balancing, combustion, oxygen percentage and outlet temperature control, with pressure minimization. This is a simplified vector redrawing.",
        "Tháp dầu nặng với liệu đã gia nhiệt, bốn tháp rút cạnh, điều khiển thuộc tính suy diễn và tối ưu năng lượng.",
        "Heavy-oil tower with heated charge, four side strippers, inferred properties and energy optimization")


# ------------------------------------------------------------------ 8.6
@_reg
def fig_f086():
    """Figure 8.6 - light-products fractionator with advanced control modules."""
    w, h = 680, 480
    o = [_defs()]
    _title(o, "FRACTIONATOR (LIGHT PRODUCTS) - ADVANCED CONTROL (SIMPLIFIED)",
           "Constraint, multivariable, feedforward and decoupling modules on a light-products column")

    # control blocks on the left
    for i, lab in enumerate(("Constraint\ncontrol", "Multivariable\ncontrol",
                             "Feedforward\ncontrol", "Decoupling\ncontrol")):
        o.append(_blk(18, 66 + i * 56, 128, 42, lab,
                      fill="#dbeafe" if i in (0, 1) else "#eef3fb",
                      hi=i in (0, 1), size=7.2))

    # column
    o.append(_col(268, 130, 58, 226, "Light\nproducts\ncolumn", size=7.2))
    o.append(_arrow(18, 208, 268, 208, sw=1.6))
    o.append(_txt(70, 200, esc("Tower feed"), 7.8, color=INK, weight="600"))
    o.append(_valve(198, 208))
    o.append(_tag(240, 208, "FC", size=6.4))

    # overhead system
    o.append(_line(297, 130, 297, 102, sw=1.4))
    o.append(_exch(392, 102, r=8))
    o.append(_line(297, 102, 392, 102, sw=1.4))
    o.append(_rect(452, 116, 62, 24, fill="#fdfcf9", sw=1.1))
    o.append(_line(392, 102, 483, 102, sw=1.4))
    o.append(_line(483, 102, 483, 116, sw=1.4))
    o.append(_tag(310, 102, "PC", size=6.2))
    o.append(_line(483, 140, 483, 166, sw=1.4, color=BLUE))
    o.append(_line(483, 166, 326, 166, sw=1.4, color=BLUE))
    o.append(_tag(404, 166, "FC", size=6.2))
    o.append(_arrow(514, 128, 656, 128, sw=1.5))
    o.append(_txt(586, 120, esc("Distillate"), 7.8, color=INK, weight="600"))
    o.append(_tag(556, 128, "LC", size=6.2))
    o.append(_tag(630, 128, "AI", size=6.2))

    # reboiler and bottoms
    o.append(_exch(198, 354, r=8))
    o.append(_line(268, 342, 206, 342, sw=1.4))
    o.append(_line(198, 346, 198, 354, sw=1.2))
    o.append(_arrow(126, 354, 190, 354, sw=1.4, color=GREEN))
    o.append(_txt(126, 346, esc("Heat"), 7.0, color=GREEN))
    o.append(_tag(226, 354, "TC", size=6.2))
    o.append(_line(297, 356, 297, 400, sw=1.4))
    o.append(_arrow(297, 400, 656, 400, sw=1.6))
    o.append(_txt(594, 392, esc("Bottoms"), 7.8, color=INK, weight="600"))
    o.append(_tag(430, 400, "LC", size=6.2))
    o.append(_tag(510, 400, "AI", size=6.2))

    # control blocks on the right and bottom
    for i, lab in enumerate(("Internal reflux\ncontrol", "Deadtime\ncompensation",
                             "Energy\noptimization", "Inferred\nproperties control")):
        o.append(_blk(492, 178 + i * 62, 168, 46, lab, size=7.2))
    o.append(_blk(180, 412, 134, 40, "Total heat\nand control", size=7.0))
    o.append(_blk(20, 306, 128, 40, "Floating pressure\ncontrol", size=7.0))
    o.append(_blk(492, 66, 168, 44, "Pressure control", size=7.4))
    o.append(_sig(492, 88, 340, 102))
    o.append(_sig(492, 200, 340, 166))
    o.append(_sig(492, 264, 340, 260))
    o.append(_sig(492, 326, 340, 340))
    o.append(_sig(492, 388, 510, 400))
    o.append(_sig(146, 87, 268, 150))
    o.append(_sig(146, 143, 268, 194))
    o.append(_sig(146, 199, 198, 208))
    o.append(_sig(146, 255, 268, 280))
    o.append(_sig(148, 326, 268, 320))
    o.append(_sig(314, 412, 297, 400))

    _foot(o, h, "Dashed blue: advanced-control targets and inferential feedback")
    s = svg(w, h, "".join(o),
            esc("Light-products fractionator with constraint, multivariable, "
                "feedforward, decoupling and inferential control modules"))
    return _fig(
        s,
        "Hình 8.6 · Sơ đồ đơn giản hóa của tháp phân đoạn sản phẩm nhẹ: liệu tháp vào tháp, đầu tháp qua bình ngưng và bình chứa với dòng distillate có các điểm AI, LC, PC, đáy có lò đun lại và dòng bottoms. Các mô-đun điều khiển tiên tiến gồm ràng buộc, đa biến, bù trước, tách ghép nối, hồi lưu nội bộ, bù trễ, tối ưu năng lượng, thuộc tính suy diễn, tổng nhiệt, áp suất nổi và điều khiển áp suất, nối với tháp bằng tín hiệu đứt nét. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 8.6 · Simplified light-products fractionator: tower feed enters the column, overhead passes through a condenser and accumulator to distillate with AI, LC and PC points, and the bottom has a reboiler and bottoms product. Advanced modules cover constraint, multivariable, feedforward, decoupling, internal reflux, deadtime compensation, energy optimization, inferred properties, total heat, floating pressure and pressure control, linked to the column by dashed signals. This is a simplified vector redrawing.",
        "Tháp sản phẩm nhẹ với hồi lưu nội bộ, lò đun lại, AI đầu và đáy cùng các mô-đun điều khiển tiên tiến.",
        "Light-products column with internal reflux, reboiler, overhead and bottom analyzers and advanced control modules")


# ------------------------------------------------------------------ 8.7
@_reg
def fig_f087():
    """Figure 8.7 - light-products fractionator with Profit RMPCT controller."""
    w, h = 680, 450
    o = [_defs()]
    _title(o, "FRACTIONATOR (LIGHT PRODUCTS) - PROFIT CONTROLLER (SIMPLIFIED)",
           "RMPCT multivariable controller with manipulated and disturbance variables")

    o.append(_blk(24, 66, 150, 52, "Profit\ncontroller",
                  fill="#dbeafe", hi=True, size=9.0))
    o.append(_txt(36, 132, esc("MV: manipulated variable"), 6.8,
                  color=BLUE, anchor="start"))
    o.append(_txt(36, 146, esc("DV: disturbance variable"), 6.8,
                  color=GREY, anchor="start"))

    # column
    o.append(_col(300, 122, 52, 236, "Frac.", size=7.8))
    o.append(_arrow(22, 238, 300, 238, sw=1.6))
    o.append(_txt(70, 230, esc("Feed"), 7.8, color=INK, weight="600"))
    o.append(_valve(178, 238))
    o.append(_tag(130, 238, "MV", size=6.2))
    o.append(_tag(256, 238, "FT", size=6.2))

    # overhead
    o.append(_line(326, 122, 326, 90, sw=1.4))
    o.append(_exch(404, 90, r=7))
    o.append(_line(326, 90, 404, 90, sw=1.4))
    o.append(_rect(470, 106, 60, 24, fill="#fdfcf9", sw=1.1))
    o.append(_line(404, 90, 500, 90, sw=1.4))
    o.append(_line(500, 90, 500, 106, sw=1.4))
    o.append(_tag(368, 90, "MV", size=6.2))
    o.append(_line(500, 130, 500, 158, sw=1.4, color=BLUE))
    o.append(_line(500, 158, 352, 158, sw=1.4, color=BLUE))
    o.append(_tag(428, 158, "FC", size=6.2))
    o.append(_arrow(530, 118, 656, 118, sw=1.5))
    o.append(_txt(592, 110, esc("Distillate"), 7.6, color=INK, weight="600"))
    o.append(_tag(576, 118, "MV", size=6.2))
    o.append(_arrow(590, 176, 656, 176, sw=1.3))
    o.append(_txt(620, 168, esc("DV"), 6.8, color=GREY))

    # reboiler and bottoms
    o.append(_exch(226, 342, r=7))
    o.append(_line(300, 330, 233, 330, sw=1.4))
    o.append(_line(226, 335, 226, 342, sw=1.2))
    o.append(_arrow(140, 342, 219, 342, sw=1.4, color=GREEN))
    o.append(_tag(176, 342, "MV", color=GREEN, size=6.2))
    o.append(_line(326, 358, 326, 394, sw=1.4))
    o.append(_arrow(326, 394, 656, 394, sw=1.6))
    o.append(_txt(590, 386, esc("Bottoms"), 7.6, color=INK, weight="600"))
    o.append(_tag(470, 394, "MV", size=6.2))
    o.append(_arrow(470, 420, 560, 420, sw=1.2, color=GREY))
    o.append(_txt(514, 412, esc("DV"), 6.8, color=GREY))

    # dashed controller signals
    o.append(_sig(174, 118, 178, 238))
    o.append(_sig(174, 84, 368, 90))
    o.append(_sig(174, 132, 176, 342))
    o.append(_sig(174, 100, 576, 118))
    o.append(_sig(326, 268, 470, 394))
    o.append(_sig(300, 284, 130, 238, color=GREY))

    _foot(o, h, "Dashed lines: Profit controller manipulated and disturbance signals")
    s = svg(w, h, "".join(o),
            esc("Light-products fractionator with a Profit RMPCT controller, "
                "manipulated variables, disturbance variables and inferentials"))
    return _fig(
        s,
        "Hình 8.7 · Sơ đồ đơn giản hóa của tháp sản phẩm nhẹ với bộ điều khiển Profit dùng thuật toán RMPCT: liệu vào tháp qua van và đồng hồ FT, đầu tháp qua bình ngưng, bình chứa và dòng distillate, đáy có lò đun lại và dòng bottoms. Các điểm được đánh dấu MV là biến thao tác gồm liệu, hồi lưu, hơi đun và sản phẩm, còn DV là nhiễu loạn; bộ Profit nối các tín hiệu đứt nét tới từng điểm để tối ưu chất lượng và thông lượng. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 8.7 · Simplified light-products fractionator with a Profit RMPCT controller: feed enters through a valve and FT element, overhead passes through a condenser, accumulator and distillate draw, and the bottom has a reboiler and bottoms product. Points marked MV are manipulated variables covering feed, reflux, reboil and products while DV marks disturbances; the Profit block links dashed signals to each point to optimize quality and throughput. This is a simplified vector redrawing.",
        "Tháp sản phẩm nhẹ với bộ điều khiển Profit, các điểm MV và DV, hồi lưu, lò đun lại và sản phẩm.",
        "Light-products fractionator with Profit controller, MV and DV points, reflux, reboiler and products")


# ------------------------------------------------------------------ 8.8
@_reg
def fig_f088():
    """Figure 8.8 - NGL fractionation train with treating and Merox."""
    w, h = 680, 470
    o = [_defs()]
    _title(o, "FRACTIONATOR (NGL) - NGL TRAIN (SIMPLIFIED)",
           "Deethanizer, depropanizer, debutanizer and butanes splitter with treating")

    # header panels
    o.append(_rect(18, 62, 196, 92, fill="#fdfcf9", sw=1.2))
    o.append(_txt(116, 78, esc("Controlling variables"), 7.4,
                  color=INK, weight="600"))
    for i, row in enumerate(("Product composition",
                             "Pressure compensated temperature",
                             "Tower top pressures", "Feedforward properties",
                             "Other constraints")):
        o.append(_txt(26, 94 + i * 12, esc(row), 6.6, color=INK,
                      anchor="start"))
    o.append(_rect(464, 62, 196, 92, fill="#fdfcf9", sw=1.2))
    o.append(_txt(562, 78, esc("Disturbances"), 7.4,
                  color=INK, weight="600"))
    for i, row in enumerate(("Feed composition", "Tower heating medium",
                             "Temperature", "Other disturbances")):
        o.append(_txt(472, 96 + i * 13, esc(row), 6.8, color=INK,
                      anchor="start"))

    # feed and four columns
    o.append(_arrow(18, 206, 106, 206, sw=1.5))
    o.append(_txt(52, 198, esc("Feed"), 7.6, color=INK, weight="600"))
    o.append(_valve(74, 206))
    o.append(_tag(174, 206, "FT", size=6.2))
    o.append(_col(106, 158, 26, 112, "De-\neth.", size=6.4, r=5))
    o.append(_col(224, 244, 26, 116, "De-\nprop.", size=6.4, r=5))
    o.append(_col(352, 250, 26, 126, "De-\nbut.", size=6.4, r=5))
    o.append(_col(500, 208, 26, 158, "C4\nsplit", size=6.4, r=5))

    # reflux drums and reboilers
    for cx, cy in ((119, 146), (237, 232), (365, 238), (513, 196)):
        o.append(_rect(cx - 20, cy - 16, 40, 14, fill="#fdfcf9", sw=1.0))
        o.append(_line(cx, cy - 16, cx, cy - 2, sw=1.2, color=BLUE))
        o.append(_exch(cx, cy + 132, r=6))
        o.append(_tag(cx + 28, cy + 132, "TC", size=6.0))

    # treating units and Merox
    o.append(_blk(158, 278, 58, 34, "Treating\nunit", size=6.4))
    o.append(_blk(294, 344, 58, 34, "Treating\nunit", size=6.4))
    o.append(_blk(394, 402, 70, 30, "Merox", size=7.4))

    # interconnecting streams and products
    o.append(_line(132, 188, 224, 270, sw=1.3))
    o.append(_line(250, 280, 352, 286, sw=1.3))
    o.append(_line(378, 300, 500, 250, sw=1.3))
    o.append(_arrow(513, 194, 656, 194, sw=1.4))
    o.append(_txt(586, 186, esc("EP product"), 7.2, color=INK, weight="600"))
    o.append(_arrow(250, 236, 430, 236, sw=1.4))
    o.append(_txt(332, 228, esc("C3 product"), 7.2, color=INK, weight="600"))
    o.append(_arrow(526, 256, 656, 256, sw=1.4))
    o.append(_txt(586, 248, esc("iC4 product"), 7.2, color=INK, weight="600"))
    o.append(_arrow(526, 320, 656, 320, sw=1.4))
    o.append(_txt(586, 312, esc("nC4 product"), 7.2, color=INK, weight="600"))
    o.append(_arrow(378, 366, 656, 366, sw=1.4))
    o.append(_txt(548, 358, esc("C5+ product"), 7.2, color=INK, weight="600"))

    o.append(_sig(116, 166, 119, 130))
    o.append(_sig(234, 252, 237, 216))
    o.append(_sig(362, 258, 365, 222))
    o.append(_sig(510, 216, 513, 180))

    _foot(o, h, "Dashed blue: reflux and composition-control signals")
    s = svg(w, h, "".join(o),
            esc("NGL fractionation train with deethanizer, depropanizer, "
                "debutanizer, butanes splitter, treating units and Merox"))
    return _fig(
        s,
        "Hình 8.8 · Sơ đồ đơn giản hóa của dãy tháp phân đoạn NGL gồm deethanizer, depropanizer, debutanizer và tháp tách butane: liệu vào tháp đầu, mỗi tháp có bình hồi lưu và lò đun lại với điểm đo nhiệt TC, các bình xử lý treating được bố trí giữa các tháp và có cụm Merox; sản phẩm gồm EP, C3, iC4, nC4 và C5+. Bảng điều khiển liệt kê thành phần sản phẩm, nhiệt độ bù áp suất, áp suất đỉnh tháp và thuộc tính bù trước, còn bảng nhiễu loạn gồm thành phần liệu, môi trường gia nhiệt và nhiệt độ. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 8.8 · Simplified NGL fractionation train with deethanizer, depropanizer, debutanizer and butanes splitter: feed enters the first column, each tower has a reflux drum and reboiler with a TC point, treating units sit between columns and a Merox unit is shown; products are EP, C3, iC4, nC4 and C5 plus. Control panels list product composition, pressure-compensated temperature, tower top pressures and feedforward properties, with disturbances covering feed composition, heating medium and temperature. This is a simplified vector redrawing.",
        "Dãy tháp NGL với bốn tháp, bình hồi lưu, treating, Merox và các sản phẩm EP, C3, iC4, nC4, C5+.",
        "NGL train with four columns, reflux drums, treating units, Merox and EP, C3, iC4, nC4 and C5+ products")
