# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 5 (PDF pp. 49-54).

Two simplified vector redrawings of delayed-coker process and advanced-control
diagrams.  Each public function returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, _arrow, _circle, _defs, _f, _fig,
                  _line, _path, _poly, _rect, _txt, svg)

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
    o.append(_txt(340, 20, esc(en), 11.0, color=INK, weight="600"))
    o.append(_txt(340, 36, esc(sub), 7.4, color=GREY))


def _foot(o, h):
    o.append(_txt(340, h - 10,
                  esc("Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"),
                  6.8, color=GREY))


def _col(x, y, w, h, label, fill="#fdfcf9", size=7.0, r=7, stroke=INK):
    """Rounded tall vessel / column with a centred one- or two-line label."""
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


def _drum(x, y, w, h, label="", fill="#fdfcf9", size=6.6):
    """Coke drum: rounded body with a conical bottom outlet."""
    cone = min(14.0, w * 0.45)
    o = [_rect(x, y, w, h - cone, fill=fill, sw=1.1),
         _poly([(x, y + h - cone), (x + w, y + h - cone), (x + w / 2.0, y + h)],
               fill=fill, sw=1.1, close=True)]
    if label:
        lines = [ln for ln in label.split("\n") if ln]
        cy = y + (h - cone) / 2.0 - (len(lines) - 1) * (size + 1.2) / 2.0 + size * 0.36
        for i, ln in enumerate(lines):
            o.append(_txt(x + w / 2.0, cy + i * (size + 1.2), esc(ln), size,
                          color=INK, weight="600"))
    return "".join(o)


def _capsule(x, y, w, h, label, fill="#fdfcf9", size=7.0):
    """Horizontal drum / accumulator with rounded ends."""
    r = h / 2.0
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
        fill=fill, sw=1.1, color=INK)]
    lines = [ln for ln in label.split("\n") if ln]
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.0) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.0), esc(ln), size,
                      color=INK, weight="600"))
    return "".join(o)


def _heater(x, y, w, h, label="", size=7.0):
    """Fired heater / furnace box with a coil symbol."""
    o = [_rect(x, y, w, h, fill="#fdfcf9", sw=1.2),
         _path("M%s,%s L%s,%s L%s,%s L%s,%s L%s,%s L%s,%s"
               % (_f(x + 12), _f(y + h * 0.55), _f(x + w * 0.30), _f(y + h * 0.40),
                  _f(x + w * 0.45), _f(y + h * 0.62), _f(x + w * 0.60), _f(y + h * 0.40),
                  _f(x + w * 0.75), _f(y + h * 0.62), _f(x + w - 12), _f(y + h * 0.47)),
               sw=1.4, color=INK)]
    if label:
        o.append(_txt(x + w / 2.0, y + 12, esc(label), size, color=INK, weight="600"))
    return "".join(o)


def _exch(cx, cy, r=10):
    """Small exchanger / pump-around cooler symbol."""
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.1)
            + _path("M%s,%s Q%s,%s %s,%s T%s,%s"
                    % (_f(cx - r + 2), _f(cy), _f(cx - r / 2), _f(cy - r * 0.55),
                       _f(cx), _f(cy), _f(cx + r - 2), _f(cy)),
                    sw=1.0, color=GREY))


def _cond(cx, cy, r=10):
    """Overhead condenser: a circle with a diagonal slash."""
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.2)
            + _line(cx - r * 0.7, cy + r * 0.7, cx + r * 0.7, cy - r * 0.7, sw=1.1))


def _valve(cx, cy, color=INK):
    return (_poly([(cx - 8, cy - 5), (cx - 8, cy + 5), (cx, cy)],
                  fill="#b8bfc6", sw=1.0, color=color, close=True)
            + _poly([(cx + 8, cy - 5), (cx + 8, cy + 5), (cx, cy)],
                    fill="#b8bfc6", sw=1.0, color=color, close=True))


def _ctl(x, y, w, h, label, hi=False, size=7.0):
    """Control-strategy block; `hi` marks a highlighted advanced loop."""
    fill = "#dbeafe" if hi else "#eef3fb"
    stroke = BLUE if hi else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.1, stroke=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.3) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.3), esc(ln), size,
                      color=INK, weight="600" if hi else ""))
    return "".join(o)


def _sig(x1, y1, x2, y2):
    return _arrow(x1, y1, x2, y2, sw=1.0, color=BLUE, dash="4 3")


# ------------------------------------------------------------------ 5.1
@_reg
def fig_f051():
    """Figure 5.1 - delayed coker process flowsheet with the fractionator."""
    w, h = 680, 480
    o = [_defs()]
    _title(o, "DELAYED COKER - PROCESS FLOWSHEET",
           "Coke drums, heater, fractionator and product strippers")

    # coke drums and their overhead vapour line
    o.append(_drum(40, 110, 44, 150, "Coke\ndrum 1"))
    o.append(_drum(120, 110, 44, 150, "Coke\ndrum 2"))
    o.append(_line(62, 110, 62, 92))
    o.append(_line(142, 110, 142, 92))
    o.append(_line(62, 92, 330, 92))
    o.append(_arrow(330, 92, 330, 120))

    # heater, feed header and switch valve
    o.append(_heater(190, 305, 95, 60, "Heater"))
    o.append(_line(190, 335, 142, 335))
    o.append(_arrow(142, 335, 142, 261))
    o.append(_line(142, 335, 95, 335))
    o.append(_valve(118, 335))
    o.append(_line(95, 335, 95, 285))
    o.append(_arrow(95, 285, 84, 285))
    o.append(_arrow(62, 260, 62, 415))
    o.append(_txt(62, 431, esc("Coke"), 7.6, color=INK, weight="600"))

    # fractionator
    o.append(_col(330, 120, 56, 250, "Fractionator", size=7.2, r=9))

    # overhead condenser and accumulator
    o.append(_line(358, 120, 358, 74))
    o.append(_line(358, 74, 460, 74))
    o.append(_cond(470, 74, 10))
    o.append(_line(480, 74, 500, 74))
    o.append(_capsule(500, 58, 96, 32, "Accumulator", size=7.4))
    o.append(_line(548, 58, 548, 44))
    o.append(_arrow(548, 44, 650, 44))
    o.append(_txt(622, 36, esc("Gas"), 7.8, color=INK, weight="600"))
    o.append(_line(548, 90, 548, 116))
    o.append(_arrow(548, 116, 650, 116))
    o.append(_txt(608, 108, esc("Naphtha"), 7.8, color=INK, weight="600"))
    o.append(_line(520, 90, 520, 140))
    o.append(_arrow(520, 140, 386, 140))
    o.append(_txt(452, 133, esc("Reflux"), 6.8, color=GREY))

    # pump-around
    o.append(_line(386, 160, 425, 160))
    o.append(_line(425, 160, 425, 178))
    o.append(_arrow(425, 178, 386, 178))
    o.append(_txt(425, 152, esc("P/A"), 7.0, color=INK, weight="600"))

    # steam stripper and LCO
    o.append(_arrow(386, 205, 470, 205))
    o.append(_col(470, 190, 34, 100, "Steam\nstripper", size=6.6, r=6))
    o.append(_arrow(620, 255, 504, 255, color=GREY))
    o.append(_txt(560, 247, esc("Steam"), 7.2, color=GREY))
    o.append(_line(504, 290, 504, 305))
    o.append(_arrow(504, 305, 650, 305))
    o.append(_txt(610, 297, esc("LCO"), 7.8, color=INK, weight="600"))

    # HCGO stripper
    o.append(_arrow(386, 335, 430, 335))
    o.append(_col(430, 320, 34, 70, "Stripper", size=6.6, r=6))
    o.append(_arrow(620, 360, 464, 360, color=GREY))
    o.append(_txt(540, 352, esc("Steam"), 7.2, color=GREY))
    o.append(_line(464, 390, 464, 405))
    o.append(_arrow(464, 405, 650, 405))
    o.append(_txt(608, 397, esc("HCGO"), 7.8, color=INK, weight="600"))

    # steam generator and condensate return
    o.append(_capsule(395, 418, 88, 30, "Steam gen.", size=7.0))
    o.append(_line(483, 433, 620, 433, color=GREY))
    o.append(_line(620, 440, 620, 255, color=GREY))
    o.append(_line(237, 365, 237, 390))
    o.append(_capsule(200, 390, 80, 30, "Condensate\ndrum", size=6.6))
    o.append(_line(280, 405, 330, 405))
    o.append(_arrow(330, 405, 330, 370))

    # fractionator bottoms to heater; fresh feed
    o.append(_line(330, 370, 330, 335))
    o.append(_arrow(330, 335, 285, 335))
    o.append(_circle(652, 455, 5, fill="#ffffff", sw=1.2))
    o.append(_arrow(647, 455, 400, 455))
    o.append(_line(400, 455, 400, 355))
    o.append(_arrow(400, 355, 386, 355))
    o.append(_txt(608, 447, esc("Feed"), 7.8, color=INK, weight="600"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified delayed coker flowsheet with coke drums, heater, "
                "fractionator, accumulator and steam strippers"))
    return _fig(
        s,
        "Hình 5.1 · Sơ đồ công nghệ lò coke chậm được đơn giản hóa: hai bình coke, lò gia nhiệt, tháp phân đoạn (fractionator), bình chứa đỉnh (accumulator), tháp hơi và bình phát hơi, với các dòng liệu, hơi, coke, khí, naphtha, LCO và HCGO. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 5.1 · Simplified process flowsheet of a delayed coker: two coke drums, the heater, the fractionator, the overhead accumulator, the steam strippers and the steam generator, with feed, steam, coke, gas, naphtha, LCO and HCGO streams. This is a simplified vector redrawing.",
        "Sơ đồ công nghệ delayed coker với hai bình coke, lò gia nhiệt, tháp phân đoạn, bình chứa đỉnh, tháp hơi và bình phát hơi cùng các dòng coke, khí, naphtha, LCO và HCGO.",
        "Delayed coker flowsheet with two coke drums, heater, fractionator, overhead accumulator, steam strippers and steam generator, showing coke, gas, naphtha, LCO and HCGO streams")


# ------------------------------------------------------------------ 5.2
@_reg
def fig_f052():
    """Figure 5.2 - delayed coker advanced-control diagram."""
    w, h = 680, 510
    o = [_defs()]
    _title(o, "DELAYED COKER - ADVANCED CONTROL",
           "Simplified redrawing of the furnace, drums, tower and control loops")

    # coke drums, water and steam injection
    o.append(_drum(45, 90, 32, 100))
    o.append(_drum(85, 90, 32, 100))
    o.append(_txt(81, 84, esc("Coke drums"), 7.0, color=INK, weight="600"))
    o.append(_arrow(28, 180, 61, 180))
    o.append(_txt(44, 172, esc("Water"), 6.8, color=INK))
    o.append(_arrow(28, 205, 101, 205))
    o.append(_txt(42, 197, esc("Steam"), 6.8, color=INK))
    o.append(_rect(70, 208, 14, 10, fill="#ffffff", sw=1.0))
    o.append(_valve(81, 213))

    # fired heater, fuel gas and drum header
    o.append(_heater(250, 205, 80, 55, "Furnace"))
    o.append(_arrow(290, 270, 290, 260))
    o.append(_txt(290, 281, esc("FG"), 7.0, color=INK, weight="600"))
    o.append(_line(250, 232, 117, 232))
    o.append(_arrow(117, 232, 117, 190))
    o.append(_line(117, 232, 61, 232))
    o.append(_arrow(61, 232, 61, 190))
    o.append(_valve(90, 232))
    o.append(_arrow(620, 215, 330, 215, color=GREY))
    o.append(_txt(520, 228, esc("Steam"), 7.0, color=GREY))

    # overhead vapour recycle to the combination tower
    o.append(_line(61, 90, 61, 62))
    o.append(_line(61, 62, 20, 62))
    o.append(_line(20, 62, 20, 440))
    o.append(_arrow(20, 440, 200, 440))

    # combination tower with pump-around loops
    o.append(_col(200, 300, 52, 170, "Combination\ntower", size=7.0, r=8))
    for yy in (357, 432):
        o.append(_line(200, yy - 7, 181, yy - 7))
        o.append(_line(200, yy + 7, 181, yy + 7))
        o.append(_line(170, yy - 7, 170, yy + 7))
        o.append(_exch(170, yy, 10))

    # overhead condenser, accumulator and products
    o.append(_line(252, 300, 252, 252))
    o.append(_line(252, 252, 311, 252))
    o.append(_cond(320, 252, 9))
    o.append(_line(329, 252, 360, 252))
    o.append(_line(360, 252, 360, 265))
    o.append(_capsule(335, 265, 80, 28, "Accumulator", size=6.6))
    o.append(_line(415, 279, 415, 255))
    o.append(_arrow(415, 255, 650, 255))
    o.append(_txt(600, 247, esc("C3/C4"), 7.6, color=INK, weight="600"))
    o.append(_line(375, 293, 375, 312))
    o.append(_arrow(375, 312, 650, 312))
    o.append(_txt(600, 304, esc("Naphtha"), 7.6, color=INK, weight="600"))

    # stripper, its feeds, steam and products
    o.append(_col(330, 355, 34, 90, "Stripper", size=6.6, r=6))
    o.append(_arrow(252, 370, 330, 370))
    o.append(_arrow(252, 400, 330, 400))
    o.append(_arrow(450, 385, 364, 385, color=GREY))
    o.append(_txt(410, 377, esc("Steam"), 7.0, color=GREY))
    o.append(_arrow(450, 430, 364, 430, color=GREY))
    o.append(_txt(410, 422, esc("Steam"), 7.0, color=GREY))
    o.append(_arrow(364, 412, 650, 412))
    o.append(_txt(610, 404, esc("LCO"), 7.6, color=INK, weight="600"))
    o.append(_line(364, 445, 364, 455))
    o.append(_arrow(364, 455, 650, 455))
    o.append(_txt(608, 447, esc("HCGO"), 7.6, color=INK, weight="600"))
    o.append(_arrow(150, 460, 200, 460))
    o.append(_txt(176, 452, esc("Feed"), 7.6, color=INK, weight="600"))

    # advanced-control strategies
    o.append(_ctl(430, 72, 112, 50, "Overhead quench\ncontrol", hi=True))
    o.append(_ctl(350, 140, 120, 46, "Furnace combustion\ncontrol", hi=True))
    o.append(_ctl(560, 150, 100, 55, "Coil steam\ninjection\ncontrol"))
    o.append(_ctl(190, 160, 108, 42, "Firing balancing\ncontrol"))
    o.append(_ctl(545, 265, 115, 40, "Pressure minimization\ncontrol", size=6.6))
    o.append(_ctl(25, 255, 120, 58, "Drum switch\nfeed-forward\ncontrols", hi=True))
    o.append(_ctl(470, 325, 120, 38, "Naphtha end point\ncontrol", size=6.8))
    o.append(_ctl(495, 365, 130, 40, "Stripper and\naccumulator\ninventory controls", size=6.6))
    o.append(_ctl(500, 415, 120, 32, "LCO 90% point\ncontrol", size=6.8))
    o.append(_ctl(470, 462, 120, 32, "Recycle ratio\nminimization", size=6.8))

    # control signals (dashed blue)
    o.append(_sig(486, 122, 75, 95))
    o.append(_sig(410, 186, 330, 210))
    o.append(_sig(610, 205, 600, 215))
    o.append(_sig(244, 202, 290, 205))
    o.append(_sig(600, 265, 415, 255))
    o.append(_sig(145, 290, 200, 320))
    o.append(_sig(530, 325, 530, 312))
    o.append(_sig(560, 365, 364, 385))
    o.append(_sig(560, 415, 500, 412))
    o.append(_sig(530, 462, 252, 462))
    o.append(_txt(30, 493, esc("Dashed blue: advanced-control signals"),
                  6.8, color=BLUE, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified advanced-control diagram of a delayed coker with "
                "coke drums, furnace, combination tower, stripper and control blocks"))
    return _fig(
        s,
        "Hình 5.2 · Sơ đồ điều khiển tiên tiến lò coke chậm được đơn giản hóa: hai bình coke với điều khiển chuyển bình, lò gia nhiệt với điều khiển cháy và cân bằng firing, tháp tổ hợp, tháp hơi và bình chứa đỉnh, cùng các khối điều khiển overhead quench, coil steam injection, pressure minimization, naphtha end point, stripper and accumulator inventory, LCO 90% point và recycle ratio minimization. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 5.2 · Simplified advanced-control diagram of a delayed coker: two coke drums with drum-switch feed-forward controls, the furnace with combustion and firing-balancing controls, the combination tower, stripper and overhead accumulator, together with overhead quench, coil steam injection, pressure minimization, naphtha end point, stripper and accumulator inventory, LCO 90% point and recycle ratio minimization controls. This is a simplified vector redrawing.",
        "Sơ đồ điều khiển tiên tiến delayed coker gồm hai bình coke, lò gia nhiệt, tháp tổ hợp, tháp hơi và các khối điều khiển đỉnh, áp suất, điểm cuối naphtha và LCO.",
        "Delayed coker advanced-control schematic with coke drums, furnace, combination tower, stripper and blocks for quench, pressure minimization, naphtha and LCO end points")
