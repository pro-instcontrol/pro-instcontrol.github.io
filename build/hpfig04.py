# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 4 (PDF pp. 31-48).

Eight simplified vector redrawings of process and control diagrams.  Each
public function returns the standard 5-tuple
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
    o.append(_txt(340, 20, esc(en), 10.8, color=INK, weight="600"))
    o.append(_txt(340, 36, esc(sub), 7.4, color=GREY))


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


def _col(x, y, w, h, label, fill="#fdfcf9", size=7.0, r=7, stroke=INK):
    """Rounded tall vessel / column with a centred short label."""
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


def _cyl(x, y, w, h, label, size=7.0):
    """Storage tank drawn as a cylinder."""
    o = [_rect(x, y + 7, w, h - 13, fill="#fdfcf9", sw=1.1)]
    o.append(_ellipse(x + w / 2.0, y + 7, w / 2.0, 7,
                      fill="#ffffff", sw=1.1))
    o.append(_path("M%s,%s A%s,%s 0 0 0 %s,%s"
                   % (_f(x), _f(y + h - 6), _f(w / 2.0), _f(7),
                      _f(x + w), _f(y + h - 6)),
                   sw=1.1, color=INK))
    if label:
        o.append(_txt(x + w / 2.0, y + h / 2.0 + 3, esc(label), size,
                      color=INK, weight="600"))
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


def _sig(x1, y1, x2, y2, color=BLUE, sw=1.0):
    return _arrow(x1, y1, x2, y2, sw=sw, color=color, dash="4 3")


def _furn(x, y, w, h, label="", size=6.8):
    """Heater / furnace box with a coil zigzag."""
    o = [_rect(x, y, w, h, fill="#fdfcf9", sw=1.1)]
    o.append(_poly([(x + 5, y + h * 0.66), (x + w * 0.36, y + h * 0.34),
                    (x + w * 0.64, y + h * 0.66), (x + w - 5, y + h * 0.34)],
                   sw=1.3, color=INK))
    if label:
        o.append(_txt(x + w / 2.0, y + h - 5, esc(label), size, color=GREY))
    return "".join(o)


def _coilbank(x, y, w, h, n=4):
    """Furnace outline containing hatched radiant coils."""
    o = [_rect(x, y, w, h, fill="#fdfcf9", sw=1.3)]
    gap = h / float(n + 1)
    for i in range(n):
        cy = y + gap * (i + 1)
        o.append(_poly([(x + 8, cy - 10), (x + 16, cy), (x + 24, cy - 10),
                        (x + 32, cy), (x + 40, cy - 10), (x + 48, cy),
                        (x + w - 10, cy)], sw=1.2, color=INK))
    return "".join(o)


def _foot(o, h, extra=""):
    txt = "Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"
    if extra:
        txt = extra + "   " + txt
    o.append(_txt(340, h - 10, esc(txt), 6.8, color=GREY))


# ------------------------------------------------------------------ 4.1
@_reg
def fig_f041():
    """Figure 4.1 - catalytic reformer flowsheet with Connoisseur control."""
    w, h = 680, 460
    o = [_defs()]
    _title(o, "CATALYTIC REFORMER - SIMPLIFIED FLOWSHEET",
           "Connoisseur environment: octane and WAIT, coke rate, feed and limit controls")

    # supervisory environment and its two model bubbles
    o.append(_blk(100, 52, 420, 78, "Connoisseur environment",
                  fill="#dbeafe", hi=True, size=9.0))
    for bx, lab in ((112, "Octane / WAIT"), (222, "Coke rate"),
                    (322, "Max feed"), (422, "Other limits")):
        o.append(_blk(bx, 94, 92, 28, lab, fill="#ffffff", size=7.0))
    o.append(_ellipse(568, 78, 52, 26, fill="#eef3fb", sw=1.2))
    o.append(_txt(568, 75, esc("Octane"), 7.6, color=INK, weight="600"))
    o.append(_txt(568, 85, esc("model"), 7.6, color=INK, weight="600"))
    o.append(_ellipse(568, 121, 52, 26, fill="#eef3fb", sw=1.2))
    o.append(_txt(568, 118, esc("Coke"), 7.6, color=INK, weight="600"))
    o.append(_txt(568, 128, esc("model"), 7.6, color=INK, weight="600"))
    o.append(_sig(520, 75, 516, 75))
    o.append(_sig(520, 121, 516, 121))

    for x, lab in ((145, "Reactor inlet\ntemperature"),
                   (315, "Recycle H2"), (470, "Feed ratio")):
        o.append(_sig(x, 130, x, 196))
        o.append(_txt(x + 4, 162, esc(lab.replace("\n", " ")), 6.8,
                      color=BLUE, anchor="start"))

    # three heater / reactor stages
    o.append(_arrow(20, 232, 100, 232, sw=1.6))
    o.append(_txt(50, 224, esc("Feed"), 8.0, color=INK, weight="600"))
    for i in range(3):
        fx = 100 + i * 155
        rx = 148 + i * 155
        o.append(_furn(fx, 206, 42, 52))
        o.append(_line(fx + 42, 232, rx, 232, sw=1.4))
        o.append(_col(rx, 198, 30, 92, "Rx%d" % (i + 1), size=7.4))
        if i < 2:
            o.append(_line(rx + 30, 232, fx + 155, 232, sw=1.4))

    # effluent separator, hydrogen and stabilizer product
    o.append(_line(508, 232, 560, 232, sw=1.6))
    o.append(_col(560, 194, 30, 100, "", r=8))
    o.append(_tag(548, 264, "MRA", r=12, size=6.2))
    o.append(_line(590, 210, 656, 210, sw=1.5))
    o.append(_txt(625, 202, esc("H2"), 8.0, color=INK, weight="600"))
    o.append(_line(575, 294, 575, 322, sw=1.5))
    o.append(_arrow(575, 322, 656, 322, sw=1.5))
    o.append(_txt(625, 314, esc("Stabilizer"), 7.4, color=INK,
                  weight="600"))

    _foot(o, h, "Dashed blue: model predictions and advanced-control signals")
    s = svg(w, h, "".join(o),
            esc("Catalytic reformer flowsheet with three heater-reactor stages, "
                "a separator and the Connoisseur advanced control environment"))
    return _fig(
        s,
        "Hình 4.1 · Sơ đồ dòng trình đơn giản hóa của đơn vị reformer xúc tác: liệu đi qua ba cấp lò gia nhiệt và lò phản ứng Rx1, Rx2, Rx3, sau đó vào bình tách với dòng hydro đầu ra và dòng đi đến tháp ổn định; máy phân tích MRA được thể hiện trên dòng sản phẩm. Môi trường điều khiển Connoisseur gồm các mô hình octane và coke cùng các chức năng octane và WAIT, tốc độ tạo coke, tải liệu tối đa và giới hạn khác, gửi tín hiệu đến nhiệt độ đầu lò, tuần hoàn hydro và tỷ lệ liệu. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 4.1 · Simplified catalytic reformer flowsheet: feed passes through three heater-reactor stages Rx1, Rx2 and Rx3 and then a separator with hydrogen product and a stream to the stabilizer; an MRA analyzer is shown on the product stream. The Connoisseur control environment contains octane and coke models plus octane and WAIT control, coke rate, maximum feed and other limits, sending signals on reactor inlet temperature, recycle hydrogen and feed ratio. This is a simplified vector redrawing.",
        "Sơ đồ reformer xúc tác với ba cấp lò và lò phản ứng, bình tách, dòng hydro, MRA và môi trường điều khiển Connoisseur.",
        "Catalytic reformer flowsheet with three heater-reactor stages, separator, hydrogen, MRA analyzer and Connoisseur control environment")


# ------------------------------------------------------------------ 4.2
@_reg
def fig_f042():
    """Figure 4.2 - catalytic reformer advanced control with an RON model."""
    w, h = 680, 580
    o = [_defs()]
    _title(o, "CATALYTIC REFORMER - ADVANCED CONTROL (SIMPLIFIED)",
           "RON model, octane and WAIT control with furnace, pressure and fractionator loops")

    # octane model layer
    o.append(_tag(340, 58, "RON target", r=14, size=6.4))
    o.append(_blk(275, 80, 130, 44, "RON model", fill="#dbeafe",
                  hi=True, size=8.2))
    o.append(_arrow(190, 88, 275, 88, sw=1.2, color=BLUE))
    o.append(_txt(190, 81, esc("Feed rate"), 6.8, color=BLUE))
    o.append(_arrow(190, 106, 275, 106, sw=1.2, color=GREY, dash="4 3"))
    o.append(_txt(190, 99, esc("PONA"), 6.8, color=GREY))
    o.append(_arrow(485, 106, 405, 106, sw=1.2, color=BLUE))
    o.append(_txt(486, 99, esc("Reactor temps"), 6.8, color=BLUE))
    o.append(_arrow(340, 72, 340, 80, sw=1.2, color=BLUE))

    o.append(_blk(235, 148, 140, 44, "Reformer octane\ncontrol",
                  fill="#dbeafe", hi=True, size=7.4))
    o.append(_blk(400, 148, 155, 44, "Reactor WAIT\ncontrols",
                  fill="#dbeafe", hi=True, size=7.4))
    o.append(_arrow(320, 124, 305, 148, sw=1.2, color=BLUE))
    o.append(_arrow(375, 170, 400, 170, sw=1.2, color=BLUE))
    o.append(_arrow(555, 160, 620, 160, sw=1.2, color=BLUE))
    o.append(_txt(622, 158, esc("Reactor"), 6.6, color=BLUE,
                  anchor="start"))
    o.append(_txt(622, 168, esc("temps."), 6.6, color=BLUE,
                  anchor="start"))

    # reactor train
    o.append(_arrow(20, 258, 100, 258, sw=1.6))
    o.append(_txt(50, 250, esc("Feed"), 7.8, color=INK, weight="600"))
    for i in range(3):
        fx = 100 + i * 160
        rx = 152 + i * 160
        o.append(_furn(fx, 234, 44, 48))
        o.append(_tag(fx + 22, 224, "TC", r=8, size=6.4))
        o.append(_line(fx + 44, 258, rx, 258, sw=1.4))
        o.append(_col(rx, 218, 34, 96, "Rx%d" % (i + 1), size=7.2))
        if i < 2:
            o.append(_valve(rx + 58, 258))
            o.append(_line(rx + 34, 258, fx + 160, 258, sw=1.4))
    o.append(_line(518, 258, 590, 258, sw=1.5))
    o.append(_arrow(590, 258, 590, 340, sw=1.5))
    o.append(_txt(548, 250, esc("Effluent"), 7.2, color=INK))

    # recycle and separation
    o.append(_poly([(264, 372), (264, 390), (242, 381)],
                   fill="#eef3fb", sw=1.1, color=INK, close=True))
    o.append(_txt(253, 402, esc("Recycle"), 6.8, color=GREY))
    o.append(_line(264, 372, 264, 340, sw=1.4))
    o.append(_line(264, 340, 590, 340, sw=1.4))
    o.append(_line(190, 381, 100, 381, sw=1.4))
    o.append(_line(100, 381, 100, 258, sw=1.4))
    o.append(_tank(200, 330, 56, 92, "Sep.", size=6.8))
    o.append(_tag(232, 326, "AI", r=8, size=6.4))

    # support controllers
    o.append(_blk(20, 410, 130, 44, "Pressure\nminimization", size=7.2))
    o.append(_blk(20, 470, 130, 44, "Catalyst\ndeactivation", size=7.2))
    o.append(_blk(165, 470, 120, 44, "H2 / HC ratio\ncontrol", size=7.2))
    o.append(_blk(300, 470, 150, 44, "Furnace efficiency\ncontrol", size=7.2))
    o.append(_sig(150, 432, 230, 381))
    o.append(_sig(150, 492, 200, 492))
    o.append(_sig(285, 492, 320, 480))
    o.append(_sig(450, 492, 500, 380))
    o.append(_sig(250, 260, 250, 470))

    # fractionator and quality controls
    o.append(_col(555, 350, 40, 130, "", r=8))
    o.append(_tag(575, 338, "TI", r=8, size=6.4))
    o.append(_tag(575, 492, "TI", r=8, size=6.4))
    o.append(_arrow(595, 462, 656, 462, sw=1.5))
    o.append(_txt(626, 454, esc("Stabilizer"), 7.2, color=INK))
    o.append(_blk(510, 510, 160, 46, "Fractionator product\nquality controls",
                  fill="#dbeafe", hi=True, size=7.0))
    o.append(_sig(590, 510, 575, 480))

    _foot(o, h, "Dashed blue: model and advanced-control signals")
    s = svg(w, h, "".join(o),
            esc("Catalytic reformer advanced control with an RON model, "
                "octane and WAIT controls, furnace, pressure and fractionator loops"))
    return _fig(
        s,
        "Hình 4.2 · Sơ đồ điều khiển tiên tiến đơn giản hóa của reformer xúc tác: mô hình RON nhận giá trị đặt RON, dữ liệu PONA, lưu lượng liệu và nhiệt độ lò phản ứng để điều khiển octane reformate và WAIT của các lò Rx1, Rx2, Rx3. Các vòng phụ gồm tối thiểu hóa áp suất, mất hoạt tính xúc tác, tỷ lệ hydro trên hydrocarbon, hiệu suất lò và điều khiển chất lượng sản phẩm tháp phân đoạn, với máy nén tuần hoàn và dòng đi tới tháp ổn định. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 4.2 · Simplified advanced-control diagram for a catalytic reformer: an RON model takes the RON target, PONA data, feed rate and reactor temperatures to control reformate octane and the WAIT of reactors Rx1, Rx2 and Rx3. Supporting loops cover pressure minimization, catalyst deactivation, hydrogen-to-hydrocarbon ratio, furnace efficiency and fractionator product quality, with a recycle compressor and a stream to the stabilizer. This is a simplified vector redrawing.",
        "Sơ đồ reformer với mô hình RON, điều khiển octane và WAIT, ba lò phản ứng, tuần hoàn và tháp phân đoạn.",
        "Catalytic reformer advanced control with RON model, octane and WAIT loops, three reactors, recycle and fractionator controls")


# ------------------------------------------------------------------ 4.3
@_reg
def fig_f043():
    """Figure 4.3 - catalytic reformer geometric process control layout."""
    w, h = 680, 440
    o = [_defs()]
    _title(o, "CATALYTIC REFORMER - GEOMETRIC PROCESS CONTROL (SIMPLIFIED)",
           "Four feed streams, four heater-reactor trains and the fractionation train")

    o.append(_txt(18, 82, esc("Feed"), 7.6, color=INK, weight="600",
                  anchor="start"))
    for yy in (106, 118, 130, 142):
        o.append(_arrow(20, yy, 60, yy, sw=1.3))
    o.append(_tank(60, 104, 40, 50, "", size=6.6))
    o.append(_txt(80, 100, esc("Feed drum"), 6.6, color=GREY))
    o.append(_line(100, 170, 108, 170, sw=1.4))

    for i in range(4):
        fx = 108 + i * 98
        rx = fx + 42
        o.append(_furn(fx, 152, 38, 38, "H%d" % (i + 1)))
        o.append(_line(fx + 38, 171, rx, 171, sw=1.3))
        o.append(_col(rx, 138, 26, 68, "R%d" % (i + 1), size=6.8, r=6))
        o.append(_line(rx + 26, 171, fx + 98, 171, sw=1.3))

    # main fractionator, side columns and product draws
    o.append(_col(478, 82, 46, 196, "Frac.", size=7.2))
    o.append(_arrow(501, 82, 501, 58, sw=1.4))
    o.append(_txt(528, 62, esc("Off gas"), 6.8, color=INK))
    o.append(_arrow(524, 118, 544, 118, sw=1.3))
    o.append(_arrow(524, 156, 544, 156, sw=1.3))
    o.append(_arrow(524, 194, 544, 194, sw=1.3))
    o.append(_col(544, 150, 24, 104, "", size=6.4, r=5))
    o.append(_col(586, 170, 24, 104, "", size=6.4, r=5))
    o.append(_col(628, 106, 24, 132, "", size=6.4, r=5))
    o.append(_arrow(568, 202, 586, 202, sw=1.3))
    o.append(_arrow(610, 220, 628, 220, sw=1.3))
    o.append(_arrow(652, 126, 670, 126, sw=1.2))
    o.append(_arrow(652, 148, 670, 148, sw=1.2))
    o.append(_line(501, 278, 501, 344, sw=1.4))
    o.append(_line(598, 274, 598, 344, sw=1.4))
    o.append(_arrow(598, 344, 670, 344, sw=1.4))
    o.append(_arrow(501, 344, 670, 344, sw=1.4))
    o.append(_txt(586, 336, esc("Bottoms"), 6.8, color=INK))

    o.append(_blk(20, 320, 180, 50, "Operating envelope\ngeometric model",
                  fill="#dbeafe", hi=True, size=7.4))
    o.append(_sig(200, 344, 478, 344))
    o.append(_txt(20, 388, esc("Four heater-reactor trains drive the fractionator; dashed blue:geometric model"),
                  6.8, color=BLUE, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified catalytic reformer geometric process control layout "
                "with four feed trains and a fractionation train"))
    return _fig(
        s,
        "Hình 4.3 · Sơ đồ đơn giản hóa của reformer xúc tác theo điều khiển quá trình hình học: bốn dòng liệu đi qua bốn cấp lò gia nhiệt và lò phản ứng mắc nối tiếp, sau đó vào tháp phân đoạn chính với dòng khí đầu tháp và các dòng rút cạnh; ba tháp nhỏ hơn tách tiếp các sản phẩm, còn dòng đáy đi ra ngoài. Khối mô hình hình học của bao vùng vận hành được nối tới cụm thiết bị. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 4.3 · Simplified catalytic reformer layout for geometric process control: four feed streams pass through four successive heater-reactor trains into a main fractionator with overhead and side draws; three smaller columns complete the product separation and a bottoms stream leaves the train. The operating-envelope geometric model block is linked to the equipment. This is a simplified vector redrawing.",
        "Sơ đồ reformer bốn dòng liệu, bốn cấp lò và lò phản ứng, tháp phân đoạn và mô hình hình học.",
        "Catalytic reformer geometric control layout with four feed trains, four heater-reactor stages, fractionation columns and an operating-envelope model")


# ------------------------------------------------------------------ 4.4
@_reg
def fig_f044():
    """Figure 4.4 - cogeneration plant optimization schematic."""
    w, h = 680, 450
    o = [_defs()]
    _title(o, "COGENERATION PLANT - OPTIMIZATION SCHEMATIC (SIMPLIFIED)",
           "Steam headers, gas turbines, generators and heat recovery under real-time control")

    # three boilers on a common steam header
    o.append(_line(36, 96, 644, 96, sw=2.0, color=RED))
    o.append(_txt(40, 88, esc("Steam header"), 7.2, color=RED,
                  anchor="start"))
    for x, lab in ((56, "Boiler 1"), (250, "Boiler 2"), (444, "Boiler 3")):
        o.append(_blk(x, 124, 130, 50, lab, fill=FILL, size=8.0))
        o.append(_arrow(x + 65, 124, x + 65, 100, sw=1.5, color=RED))
        o.append(_valve(x + 65, 112, color=RED, r=7))

    # two gas turbine / generator trains with heat recovery
    for y, num in ((238, "1"), (332, "2")):
        o.append(_arrow(20, y + 18, 70, y + 18, sw=1.4))
        o.append(_txt(24, y + 10, esc("Fuel"), 6.8, color=INK))
        o.append(_poly([(70, y + 4), (70, y + 32), (98, y + 18)],
                       fill="#eef3fb", sw=1.1, color=INK, close=True))
        o.append(_txt(84, y + 42, esc("GT " + num), 6.8, color=INK))
        o.append(_line(98, y + 18, 124, y + 18, sw=1.4))
        o.append(_circle(140, y + 18, 16, fill="#ffffff", sw=1.2))
        o.append(_txt(140, y + 21, esc("G" + num), 7.4, color=INK,
                      weight="600"))
        o.append(_line(156, y + 18, 196, y + 18, sw=1.4, color=GREEN))
        o.append(_txt(170, y + 10, esc("Power"), 6.6, color=GREEN))
        o.append(_blk(200, y - 8, 118, 54, "Exhaust\nheat recovery",
                      fill="#fdfcf9", size=7.0))
        o.append(_arrow(318, y + 18, 420, y + 18, sw=1.4, color=GREEN))

    # steam turbine, generator, condenser and process export
    o.append(_poly([(440, 264), (440, 316), (474, 290)],
                   fill="#eef3fb", sw=1.1, color=INK, close=True))
    o.append(_txt(454, 326, esc("Steam turbine"), 6.8, color=INK))
    o.append(_line(474, 290, 502, 290, sw=1.4))
    o.append(_circle(518, 290, 16, fill="#ffffff", sw=1.2))
    o.append(_txt(518, 293, esc("G"), 7.4, color=INK, weight="600"))
    o.append(_arrow(534, 290, 656, 290, sw=1.5, color=GREEN))
    o.append(_txt(604, 282, esc("Power"), 7.4, color=GREEN, weight="600"))
    o.append(_blk(440, 352, 120, 42, "Condenser", fill="#fdfcf9", size=7.6))
    o.append(_line(455, 316, 455, 352, sw=1.3, color=BLUE))
    o.append(_arrow(560, 373, 656, 373, sw=1.4, color=BLUE))
    o.append(_txt(608, 365, esc("Process"), 7.0, color=BLUE))

    # optimization layer
    o.append(_blk(160, 200, 160, 28, "Real-time optimization",
                  fill="#dbeafe", hi=True, size=7.4))
    o.append(_blk(150, 400, 220, 32, "MVC and real-time control",
                  fill="#dbeafe", hi=True, size=7.6))
    for bx in (121, 315, 509):
        o.append(_sig(bx, 400, bx, 174))
    o.append(_sig(370, 200, 300, 200))
    o.append(_sig(270, 200, 300, 238))
    o.append(_sig(370, 228, 440, 264))
    o.append(_txt(18, 372, esc("Dashed blue: MVC setpoints"), 6.8,
                  color=BLUE, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified cogeneration plant schematic with boilers, steam header, "
                "gas turbines, generators, heat recovery and MVC optimization"))
    return _fig(
        s,
        "Hình 4.4 · Sơ đồ đơn giản hóa của nhà máy đồng phát: ba lò hơi cấp vào thanh cái hơi chung, hai tổ tua-bin khí dẫn máy phát và có bộ thu hồi nhiệt khí thải, cùng một tua-bin hơi dẫn máy phát khác; hơi ngưng tụ đi qua thiết bị ngưng và dòng hơi cấp cho quá trình. Lớp tối ưu hóa thời gian thực và bộ điều khiển đa biến MVC đặt điểm vận hành cho lò hơi và tua-bin. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 4.4 · Simplified cogeneration plant schematic: three boilers feed a common steam header, two gas-turbine generator trains have exhaust heat recovery, and a steam turbine drives another generator; condensate passes through a condenser and steam is exported to the process. A real-time optimization layer and an MVC controller set operating points for the boilers and turbines. This is a simplified vector redrawing.",
        "Sơ đồ đồng phát với ba lò hơi, thanh cái hơi, tua-bin khí, máy phát, thu hồi nhiệt và điều khiển MVC.",
        "Cogeneration schematic with three boilers, steam header, gas turbines, generators, heat recovery and MVC optimization")


# ------------------------------------------------------------------ 4.5
@_reg
def fig_f045():
    """Figure 4.5 - cracking furnace startup and shutdown control overview."""
    w, h = 680, 500
    o = [_defs()]
    _title(o, "CRACKING FURNACE - STARTUP / SHUTDOWN CONTROL (SIMPLIFIED)",
           "Master sequencer with charge, steam, severity and outlet-temperature ramps")

    # master and ramp blocks
    o.append(_blk(40, 66, 160, 48, "Pass outlet temp.\nbalance", size=7.2))
    o.append(_blk(220, 66, 150, 48, "Total charge ramp", size=7.4))
    o.append(_blk(466, 62, 180, 56, "Master startup /\nshutdown control",
                  fill="#dbeafe", hi=True, size=8.0))
    o.append(_sig(466, 90, 370, 90))
    o.append(_sig(466, 104, 370, 104))
    o.append(_sig(220, 90, 200, 90))

    # furnace body
    o.append(_rect(292, 182, 96, 148, fill="#fdfcf9", sw=1.3))
    o.append(_poly([(302, 242), (314, 220), (326, 242), (338, 220),
                    (350, 242), (362, 220), (378, 242)], sw=1.3, color=INK))
    o.append(_txt(340, 314, esc("Furnace"), 7.2, color=GREY))

    # hydrocarbon charge and dilution steam
    o.append(_arrow(20, 216, 270, 216, sw=1.6))
    o.append(_txt(56, 207, esc("Hydrocarbon charge"), 7.2,
                  color=INK, weight="600"))
    o.append(_tag(258, 216, "SP", size=6.2))
    o.append(_tag(280, 216, "FC", size=6.4))
    o.append(_arrow(20, 294, 270, 294, sw=1.6, color=BLUE))
    o.append(_txt(56, 285, esc("Dilution steam"), 7.2,
                  color=BLUE, weight="600"))
    o.append(_tag(258, 294, "SP", size=6.2))
    o.append(_tag(280, 294, "FC", size=6.4))
    o.append(_line(292, 216, 340, 216, sw=1.4))
    o.append(_line(292, 294, 340, 294, sw=1.4, color=BLUE))

    # analysis and temperature loops
    o.append(_tag(412, 216, "AI", size=6.4))
    o.append(_line(388, 216, 402, 216, sw=1.2))
    o.append(_blk(456, 188, 174, 46, "Severity control", size=7.6))
    o.append(_arrow(421, 216, 456, 211, sw=1.2, color=BLUE))
    o.append(_tag(412, 294, "TI", size=6.4))
    o.append(_line(388, 294, 402, 294, sw=1.2))
    o.append(_blk(456, 258, 174, 46, "Outlet temp. ramp", size=7.4))
    o.append(_arrow(421, 294, 456, 281, sw=1.2, color=BLUE))
    o.append(_sig(556, 118, 556, 188))
    o.append(_sig(590, 118, 590, 258))

    # fuel and support controls
    o.append(_arrow(20, 422, 250, 422, sw=1.6, color=GREEN))
    o.append(_txt(52, 414, esc("Fuel"), 7.6, color=GREEN, weight="600"))
    o.append(_valve(200, 422, color=GREEN))
    o.append(_tag(240, 422, "FC", color=GREEN, size=6.4))
    o.append(_line(250, 422, 340, 422, sw=1.4, color=GREEN))
    o.append(_blk(32, 350, 170, 50, "Steam-to-hydrocarbon\nratio control", size=7.2))
    o.append(_blk(236, 380, 150, 42, "Combustion control", size=7.4))
    o.append(_sig(202, 400, 250, 422))
    o.append(_sig(311, 380, 340, 330))
    o.append(_txt(170, 360, esc("SP"), 6.4, color=BLUE))
    o.append(_sig(160, 350, 280, 294))

    _foot(o, h, "Dashed blue: ramp targets and setpoints from the master sequencer")
    s = svg(w, h, "".join(o),
            esc("Cracking furnace startup and shutdown control overview with "
                "master sequencer, charge and steam ramps, severity and outlet temperature loops"))
    return _fig(
        s,
        "Hình 4.5 · Sơ đồ tổng quan điều khiển khởi động và dừng lò crack: bộ điều khiển chính master lập trình bốn giai đoạn gửi giá trị đặt đến dốc tải liệu, dốc hơi, mức độ crack và dốc nhiệt độ đầu ra; liệu hydrocarbon và hơi pha loãng vào lò qua các vòng FC, còn tín hiệu AI và TI dùng cho điều khiển mức độ crack và nhiệt độ lối ra. Ở dưới là điều khiển tỷ lệ hơi trên hydrocarbon, điều khiển cháy và nhiên liệu. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 4.5 · Simplified cracking furnace startup and shutdown control overview: a master sequencer defines four phases and sends targets to the total charge ramp, steam ramp, severity and outlet-temperature ramps; hydrocarbon charge and dilution steam enter the furnace through FC loops while AI and TI signals drive severity and outlet-temperature control. Steam-to-hydrocarbon ratio, combustion control and fuel are shown below. This is a simplified vector redrawing.",
        "Sơ đồ lò crack với điều khiển khởi động, dốc tải liệu, hơi, mức độ crack, nhiệt độ lối ra và nhiên liệu.",
        "Cracking furnace startup and shutdown control with master sequencer, charge and steam ramps, severity, outlet temperature, combustion and fuel")


# ------------------------------------------------------------------ 4.6
@_reg
def fig_f046():
    """Figure 4.6 - cracking furnace SmartProcess control diagram."""
    w, h = 680, 520
    o = [_defs()]
    _title(o, "CRACKING FURNACE - SMARTPROCESS CONTROL (SIMPLIFIED)",
           "Real-time optimizer, PredictPro MPC and instrumented furnace passes")

    # optimizer and model blocks
    o.append(_blk(20, 62, 130, 44, "Real-time\noptimizer",
                  fill="#dbeafe", hi=True, size=7.6))
    o.append(_txt(156, 70, esc("SHC target"), 6.8, color=BLUE))
    o.append(_arrow(158, 76, 150, 76, sw=1.1, color=BLUE))
    o.append(_blk(20, 126, 130, 44, "Steam / HC ratio\ncontrol", size=7.0))
    o.append(_blk(20, 190, 130, 44, "Severity model", size=7.4))
    o.append(_blk(20, 254, 130, 44, "Effluent\nanalyzer", size=7.4))
    o.append(_blk(20, 330, 130, 62, "PredictPro\nMPC block",
                  fill="#dbeafe", hi=True, size=7.8))
    o.append(_blk(20, 414, 120, 40, "Feed demand", size=7.2))
    o.append(_blk(152, 414, 102, 40, "Air demand", size=7.2))

    # furnace with four instrumented passes
    o.append(_coilbank(310, 90, 92, 268, n=4))
    o.append(_txt(356, 82, esc("Furnace coils"), 7.4, color=INK,
                  weight="600"))
    for i, yy in enumerate((150, 218, 286, 344)):
        o.append(_arrow(188, yy, 292, yy, sw=1.3))
        o.append(_tag(224, yy, "FC", size=6.4))
        o.append(_valve(258, yy))
        o.append(_tag(420, yy, "TI", size=6.4))
        o.append(_arrow(402, yy, 428, yy, sw=1.2))
        o.append(_txt(448, yy + 2, esc("R%d" % (i + 1)), 7.0, color=INK,
                      weight="600", anchor="start"))
    o.append(_arrow(170, 118, 310, 118, sw=1.2, color=GREEN))
    o.append(_txt(206, 110, esc("Hydrocarbon feed"), 6.6, color=GREEN))
    o.append(_arrow(170, 386, 310, 386, sw=1.2, color=GREEN))
    o.append(_txt(210, 378, esc("Fuel"), 6.8, color=GREEN))
    o.append(_tag(292, 386, "FC", color=GREEN, size=6.4))
    o.append(_valve(330, 386, color=GREEN))

    # optimizer signals and combustion controls
    o.append(_sig(150, 84, 310, 102))
    o.append(_sig(150, 148, 200, 148))
    o.append(_sig(150, 212, 260, 212))
    o.append(_sig(150, 276, 280, 276))
    o.append(_sig(150, 360, 224, 344))
    o.append(_sig(470, 344, 510, 344))
    o.append(_blk(510, 424, 150, 46, "Combustion control", size=7.6))
    o.append(_sig(510, 424, 330, 386))
    o.append(_sig(140, 434, 170, 434))
    o.append(_txt(20, 474, esc("Dashed blue: MPC targets and analyzer feedback"),
                  6.8, color=BLUE, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Cracking furnace SmartProcess diagram with a real-time optimizer, "
                "PredictPro MPC, four instrumented passes and combustion control"))
    return _fig(
        s,
        "Hình 4.6 · Sơ đồ điều khiển lò crack theo SmartProcess được đơn giản hóa: bộ tối ưu thời gian thực và mô hình mức độ crack, bộ điều khiển dự báo PredictPro MPC nhận dữ liệu từ máy phân tích dòng ra cùng nhu cầu liệu và không khí để đặt lưu lượng và tỷ lệ hơi trên hydrocarbon cho bốn dàn cuộn lò R1 đến R4; mỗi dàn có đồng hồ lưu lượng FC, van và điểm đo nhiệt độ TI. Phần dưới là điều khiển cháy và nhiên liệu. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 4.6 · Simplified SmartProcess cracking furnace diagram: a real-time optimizer and severity model feed a PredictPro MPC controller which uses effluent analyzer data plus feed and air demand to set flows and steam-to-hydrocarbon ratio for four furnace passes R1 to R4; each pass has an FC flow element, valve and TI temperature point. Combustion control and fuel are shown at the bottom. This is a simplified vector redrawing.",
        "Sơ đồ lò crack với tối ưu thời gian thực, PredictPro MPC, bốn dàn cuộn R1 đến R4 và điều khiển cháy.",
        "Cracking furnace diagram with real-time optimizer, PredictPro MPC, four instrumented passes R1 to R4 and combustion control")


# ------------------------------------------------------------------ 4.7
@_reg
def fig_f047():
    """Figure 4.7 - cracking furnace pass balancing diagram."""
    w, h = 680, 490
    o = [_defs()]
    _title(o, "CRACKING FURNACE - PASS BALANCING (SIMPLIFIED)",
           "Four feed and steam passes, fuel header and fuzzy logic coil balancing")

    # feed header and four feed / steam branches
    o.append(_arrow(20, 166, 450, 166, sw=1.6))
    o.append(_txt(24, 156, esc("Feed"), 7.6, color=INK, weight="600"))
    o.append(_line(70, 92, 430, 92, sw=1.5, color=BLUE))
    o.append(_txt(72, 84, esc("Steam"), 7.2, color=BLUE, weight="600"))
    for x in (110, 220, 330, 430):
        o.append(_tag(x, 92, "FC", size=6.2))
        o.append(_valve(x, 116, color=BLUE, r=7))
        o.append(_line(x, 99, x, 160, sw=1.2, color=BLUE))
        o.append(_tag(x, 166, "FC", size=6.2))
        o.append(_tag(x + 44, 188, "PI", size=6.2))
        o.append(_line(x, 166, 470, 166, sw=1.3))
    o.append(_txt(452, 84, esc("header"), 6.6, color=BLUE))

    # radiant coil box with temperature and pressure points
    o.append(_coilbank(470, 118, 118, 216, n=4))
    o.append(_txt(529, 110, esc("Furnace coils"), 7.2, color=INK,
                  weight="600"))
    for yy in (152, 192, 232, 272):
        o.append(_tag(608, yy, "TI", size=6.4))
        o.append(_arrow(588, yy, 598, yy, sw=1.1))
    o.append(_tag(608, 312, "PI", size=6.4))

    # fuel header and burner valves
    o.append(_line(70, 352, 450, 352, sw=1.6, color=GREEN))
    o.append(_txt(24, 344, esc("Fuel"), 7.4, color=GREEN, weight="600"))
    for x in (110, 220, 330, 430):
        o.append(_valve(x, 352, color=GREEN, r=7))
        o.append(_tag(x, 386, "PI", color=GREEN, size=6.2))
        o.append(_line(x, 352, x, 334, sw=1.2, color=GREEN))
    o.append(_arrow(450, 352, 470, 352, sw=1.2, color=GREEN))

    # fuzzy balancing block and signals
    o.append(_blk(252, 412, 280, 50, "Fuzzy logic ethylene furnace\ncoil balancing",
                  fill="#dbeafe", hi=True, size=7.4))
    o.append(_sig(252, 436, 110, 386))
    o.append(_sig(360, 412, 330, 352))
    o.append(_sig(470, 436, 430, 386))
    o.append(_sig(608, 322, 532, 412))
    o.append(_txt(20, 404, esc("Shift feed distribution to respect pass constraints"),
                  7.0, color=INK, anchor="start"))

    _foot(o, h, "Dashed blue: balancing signals to feed and fuel valves")
    s = svg(w, h, "".join(o),
            esc("Cracking furnace pass balancing diagram with four feed and steam "
                "passes, fuel header, pressure and temperature points and fuzzy logic balancing"))
    return _fig(
        s,
        "Hình 4.7 · Sơ đồ cân bằng các dàn lò crack được đơn giản hóa: dòng liệu và hơi đi qua bốn nhánh có đồng hồ lưu lượng FC và van, mỗi nhánh có điểm đo áp suất PI trước khi vào bốn cuộn lò; đầu ra có các điểm đo nhiệt độ TI và áp suất PI. Thanh nhiên liệu cấp cho bốn van đốt. Khối cân bằng cuộn lò logic mờ dùng các tín hiệu này để dịch phân bổ liệu giữa các dàn trong khi vẫn giữ các biến trong giới hạn. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 4.7 · Simplified cracking furnace pass-balancing diagram: feed and steam pass through four branches with FC flow elements and valves, each with a PI pressure point before the four radiant coils; outlet TI temperature and PI pressure points are shown. A fuel header feeds four burner valves. A fuzzy logic coil-balancing block uses these signals to shift feed distribution among the passes while respecting constraints. This is a simplified vector redrawing.",
        "Sơ đồ cân bằng bốn dàn lò crack với FC, PI, TI, thanh nhiên liệu và khối logic mờ.",
        "Cracking furnace pass balancing with four feed and steam passes, FC, PI and TI points, fuel header and fuzzy logic balancing")


# ------------------------------------------------------------------ 4.8
@_reg
def fig_f048():
    """Figure 4.8 - crude mix quality identification with an online model."""
    w, h = 680, 470
    o = [_defs()]
    _title(o, "CRUDE MIX QUALITY IDENTIFICATION (SIMPLIFIED)",
           "Near-infrared Topnir model updates crude and product qualities online")

    # crude tank and desalter
    o.append(_cyl(50, 104, 72, 104, "Crude", size=7.2))
    o.append(_tank(208, 112, 56, 132, "Desalter", size=6.8))
    o.append(_arrow(122, 132, 208, 186, sw=1.6))
    o.append(_txt(148, 148, esc("Crude mix"), 7.2, color=INK,
                  weight="600", anchor="start"))

    # assay / model loop
    o.append(_blk(356, 62, 160, 50, "Crude TBP\nDensity", size=7.8))
    o.append(_arrow(176, 122, 356, 86, sw=1.4, color=BLUE))
    o.append(_blk(506, 148, 152, 46, "Online Topnir", fill="#dbeafe",
                  hi=True, size=8.0))
    o.append(_line(436, 87, 582, 87, sw=1.3, color=BLUE))
    o.append(_arrow(582, 87, 582, 148, sw=1.3, color=BLUE))
    o.append(_blk(336, 148, 136, 46, "Online model", fill="#dbeafe",
                  hi=True, size=7.8))
    o.append(_arrow(506, 171, 472, 171, sw=1.4, color=BLUE))
    o.append(_line(336, 171, 264, 171, sw=1.4, color=BLUE))
    o.append(_arrow(264, 171, 264, 200, sw=1.4, color=BLUE))

    # property panel
    o.append(_rect(320, 222, 338, 184, fill="#fdfcf9", sw=1.2))
    o.append(_txt(489, 240, esc("Crude and product qualities"), 7.8,
                  color=INK, weight="600"))
    rows = [
        "Gasoil: RON, MON, ASTM dist., SG",
        "Light naphtha: PONA ASTM dist., SG",
        "Heavy naphtha: PONA ASTM dist., SG",
        "Kerosene: PONA ASTM dist., SG",
        "Light and heavy gas oil: cloud pt",
        "ASTM dist., specific gravity",
    ]
    for i, row in enumerate(rows):
        o.append(_txt(330, 264 + i * 22, esc(row), 7.2, color=INK,
                      anchor="start"))
        o.append(_line(264, 262 + i * 22, 320, 262 + i * 22,
                       sw=1.0, color=BLUE, dash="4 3"))
    o.append(_txt(50, 268, esc("One stream every minute"), 7.4,
                  color=BLUE, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Crude mix quality identification with a crude tank, desalter, "
                "TBP density, online Topnir model and an assay property panel"))
    return _fig(
        s,
        "Hình 4.8 · Sơ đồ nhận dạng chất lượng hỗn hợp dầu thô được đơn giản hóa: dầu từ bình chứa vào bình tách muối desalter; dữ liệu TBP và tỷ trọng của dầu thô được đưa vào mô hình trực tuyến Topnir, sau đó mô hình cập nhật liên tục và phản hồi tới dầu vào. Bảng kết quả liệt kê các chỉ tiêu chất lượng của gasoil, naphtha nhẹ, naphtha nặng, kerosene và dầu khí nhẹ và nặng, với một dòng phân tích mỗi phút. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 4.8 · Simplified crude mix quality identification diagram: crude from a storage tank enters a desalter; crude TBP and density data feed an online Topnir model which updates continuously and feeds back to the incoming crude. The property panel lists qualities for gasoil, light and heavy naphtha, kerosene and light and heavy gas oil, with one analyzed stream every minute. This is a simplified vector redrawing.",
        "Sơ đồ nhận dạng chất lượng dầu thô với bình chứa, desalter, mô hình Topnir trực tuyến và bảng chỉ tiêu chất lượng.",
        "Crude mix quality identification with crude tank, desalter, online Topnir model and product quality property panel")
