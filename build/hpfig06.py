# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 6 (PDF pp. 55-59).

Three simplified vector redrawings of the printed diagrams: the Visual MESA
utility-system demo model (p. 56), the RT-ECOS software schematic (p. 58) and
the ethylene oxide reactor / recycle loop (p. 59).  Each public function
returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs, _f,
                  _line, _path, _poly, _rect, _txt, _fig, svg)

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


def _unit(x, y, w, h):
    """Small courtesy icon standing for one plant-area icon on the demo model."""
    o = [_rect(x, y, w, h, fill="#fdfcf9", sw=1.0)]
    for dx in (w * 0.28, w * 0.5, w * 0.72):
        o.append(_line(x + dx, y + 4, x + dx, y + h - 4, sw=0.8, color=GREEN))
    o.append(_line(x + 3, y + h - 6, x + w - 3, y + h - 6, sw=0.8, color=RED))
    return "".join(o)


def _junction(cx, cy, color=INK, r=3.1):
    return _circle(cx, cy, r, fill="#ffffff", sw=1.0, color=color)


def _valve(cx, cy, color=INK):
    return (_poly([(cx - 7, cy - 5), (cx - 7, cy + 5), (cx, cy)],
                  fill="#b8bfc6", sw=0.9, color=color, close=True)
            + _poly([(cx + 7, cy - 5), (cx + 7, cy + 5), (cx, cy)],
                    fill="#b8bfc6", sw=0.9, color=color, close=True))


def _ctl(x, y, w, h, label, hi=False, size=7.0):
    fill = "#dbeafe" if hi else "#eef3fb"
    stroke = BLUE if hi else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.1, stroke=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.3) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.3), esc(ln), size,
                      color=INK, weight="600" if hi else ""))
    return "".join(o)


def _cyl(cx, cy, r, label, size=7.0):
    """Database / engine cylinder: ellipse top, body, ellipse bottom."""
    o = [_path("M%s,%s L%s,%s A%s,%s 0 0 1 %s,%s L%s,%s A%s,%s 0 0 1 %s,%s Z"
               % (_f(cx - r), _f(cy - r * 1.15), _f(cx + r), _f(cy - r * 1.15),
                  _f(r), _f(r * 0.42), _f(cx - r), _f(cy - r * 1.15),
                  _f(cx - r), _f(cy + r * 1.15), _f(r), _f(r * 0.42),
                  _f(cx + r), _f(cy + r * 1.15)),
               fill="#eef3fb", sw=1.1, color=INK),
         _ellipse(cx, cy - r * 1.15, r, r * 0.42, fill="#dbeafe", sw=1.1)]
    if label:
        lines = label.split("\n")
        oy = cy - (len(lines) - 1) * (size + 1.2) / 2.0 + size * 0.36
        for i, ln in enumerate(lines):
            o.append(_txt(cx, oy + i * (size + 1.2), esc(ln), size,
                          color=INK, weight="600"))
    return "".join(o)


def _ellipse(cx, cy, rx, ry, fill="#ffffff", sw=1.0, color=INK):
    return ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" stroke="%s" '
            'stroke-width="%s"/>' % (_f(cx), _f(cy), _f(rx), _f(ry), fill, color, sw))


def _sig(x1, y1, x2, y2):
    return _arrow(x1, y1, x2, y2, sw=1.0, color=BLUE, dash="4 3")


def _col(x, y, w, h, label, fill="#fdfcf9", size=7.0, r=8):
    """Rounded reactor / column with an optional centred label."""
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
        fill=fill, sw=1.2, color=INK)]
    if label:
        o.append(_txt(x + w / 2.0, y + h / 2.0 + size * 0.36, esc(label), size,
                      color=INK, weight="600"))
    return "".join(o)


# ------------------------------------------------------------------ 6.1
@_reg
def fig_f061():
    """Figure 6.1 - Visual MESA utility demo model with its three headers."""
    w, h = 680, 430
    o = [_defs()]
    _title(o, "ENERGY MANAGEMENT - VISUAL MESA DEMO MODEL",
           "The plant: area icons, utility headers and balance points (simplified)")

    xs = [58, 138, 218, 298, 378, 458, 538, 618]
    labels = ["Boiler plant", "Cogen", "Compressor", "Alky", "Crude",
              "FCC", "CT-pumps", "6-C3"]
    for x, lab in zip(xs, labels):
        o.append(_txt(x, 70, esc(lab), 6.2, color=INK, weight="600"))
        o.append(_unit(x - 18, 78, 36, 28))

    # three printed utility headers, colour-coded as on the source page
    for y, color in ((170, RED), (246, GREEN), (320, "#8e7cc3")):
        o.append(_line(48, y, 646, y, sw=1.3, color=color))
        for x in xs:
            o.append(_junction(x, y, color=color))
            if x in (58, 218, 378, 538):
                o.append(_line(x, 106, x, y, sw=1.0, color=color))

    # steam letdown and valves on the upper header
    o.append(_line(95, 170, 95, 140, sw=1.0, color=GREY))
    o.append(_junction(95, 140, color=GREY))
    o.append(_valve(95, 156))
    o.append(_txt(132, 153, esc("600-150-LD"), 7.2, color=INK, weight="600"))
    o.append(_circle(250, 170, 9, fill="#dbeafe", sw=1.1, color=BLUE))
    o.append(_txt(250, 173, esc("40"), 7.0, color=BLUE, weight="600"))

    o.append(_txt(140, 236, esc("150-40-LD"), 7.2, color=INK, weight="600"))
    o.append(_line(160, 246, 160, 226, sw=1.0, color=GREY))
    o.append(_junction(160, 226, color=GREY))
    o.append(_valve(160, 236, color=GREY))
    o.append(_txt(160, 270, esc("8"), 7.2, color=INK, weight="600"))
    o.append(_txt(75, 200, esc("64"), 7.2, color=INK, weight="600"))

    o.append(_txt(205, 311, esc("Atm-vent"), 7.0, color=INK, weight="600"))
    o.append(_txt(430, 311, esc("Tank farm"), 7.0, color=INK, weight="600"))
    o.append(_line(458, 320, 458, 352, sw=1.0, color="#8e7cc3"))
    o.append(_rect(446, 352, 24, 20, fill="#fdfcf9", sw=1.0))
    o.append(_txt(458, 366, esc("80"), 6.8, color=INK, weight="600"))
    o.append(_txt(490, 366, esc("TK-CND"), 7.0, color=INK, weight="600"))
    o.append(_path("M458,372 C458,392 478,392 490,392", sw=1.0, color=BLUE))

    o.append(_txt(650, 166, esc("-6%"), 7.4, color=RED, anchor="start", weight="600"))
    o.append(_txt(650, 242, esc("-1%"), 7.4, color=GREEN, anchor="start", weight="600"))
    o.append(_circle(650, 320, 8, fill="#e8f5e9", sw=1.1, color=GREEN))
    o.append(_txt(650, 323, esc("5"), 7.0, color=GREEN, weight="600"))
    o.append(_txt(340, 402,
                  esc("Red, green and violet lines are the printed utility headers; "
                      "junction circles are balance points."),
                  6.9, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified Visual MESA utility demo model with boiler plant, cogen, "
                "compressor, Alky, crude, FCC, CT-pumps and 6-C3 icons connected by "
                "red, green and violet utility headers"))
    return _fig(
        s,
        "Hình 6.1 · Mô hình trình diễn tiện ích Visual MESA được vẽ lại dạng vector đơn giản hóa: các biểu tượng khu vực Boiler plant, Cogen, Compressor, Alky, Crude, FCC, CT-pumps và 6-C3 nối với ba đường ống tiện ích màu đỏ, xanh lá và tím, kèm các điểm cân bằng, van giảm áp 600-150-LD và 150-40-LD, Atm-vent, Tank farm, TK-CND cùng các giá trị 40, 64, 8, 5, -6% và -1%. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 6.1 · Simplified vector redrawing of the Visual MESA utility demo model: the area icons Boiler plant, Cogen, Compressor, Alky, Crude, FCC, CT-pumps and 6-C3 are tied to three colour-coded utility headers with balance points, letdown valves labelled 600-150-LD and 150-40-LD, Atm-vent, Tank farm and TK-CND, and the values 40, 64, 8, 5, -6% and -1%. This is a simplified vector redrawing.",
        "Mô hình tiện ích Visual MESA với tám khu vực nhà máy, ba đường ống tiện ích màu, các van giảm áp, điểm cân bằng và giá trị -6%, -1%.",
        "Simplified Visual MESA utility model with eight plant areas, three coloured headers, valves, balance points and the values 40, 64, 8, 5, -6% and -1%")


# ------------------------------------------------------------------ 6.2
@_reg
def fig_f062():
    """Figure 6.2 - RT-ECOS software modules and their interfaces."""
    w, h = 680, 470
    o = [_defs()]
    _title(o, "ENVIRONMENTAL MONITORING - RT-ECOS (SIMPLIFIED)",
           "Software modules, bridges and data interfaces of the emission control system")

    # central engine and laboratory database
    o.append(_cyl(250, 212, 20, "Lab.db", size=7.0))
    o.append(_cyl(340, 212, 30, "RT-ECOS\nControl", size=7.6))
    o.append(_arrow(270, 212, 310, 212, sw=1.4, color=BLUE))

    # left-hand tools
    o.append(_ctl(40, 100, 96, 28, "Diagnostic\ntool", size=6.8))
    o.append(_ctl(40, 178, 96, 34, "Data\nmanagement tools", size=6.8))
    o.append(_ctl(40, 258, 96, 28, "Reporting\ntools", size=6.8))
    o.append(_arrow(136, 114, 230, 196, sw=1.1, color=BLUE))
    o.append(_arrow(136, 195, 230, 212, sw=1.1, color=BLUE))
    o.append(_arrow(136, 272, 270, 320, sw=1.1, color=BLUE))

    # top links
    o.append(_ctl(270, 62, 84, 28, "ECOVIEW", hi=True, size=7.6))
    o.append(_arrow(312, 90, 330, 182, sw=1.2, color=BLUE))
    o.append(_ctl(556, 62, 60, 26, "DCS", size=7.4))
    o.append(_ctl(486, 112, 112, 26, "DCSBridgeInterface", size=6.6))
    o.append(_arrow(586, 88, 586, 112, sw=1.1, color=BLUE))
    o.append(_arrow(486, 125, 370, 200, sw=1.1, color=BLUE))

    o.append(_txt(624, 98, esc("AOIS"), 7.0, color=INK, weight="600"))
    o.append(_txt(624, 108, esc("(ENAV)"), 6.4, color=GREY))
    o.append(_cyl(624, 138, 11, "", size=6.6))
    o.append(_ctl(486, 158, 112, 26, "MeteoBridgeInterface", size=6.6))
    o.append(_arrow(616, 138, 598, 158, sw=1.0, color=BLUE))
    o.append(_arrow(486, 171, 370, 205, sw=1.0, color=BLUE))

    # right-hand reporting interfaces
    o.append(_ctl(586, 196, 78, 26, "Control\nauthorities", size=6.4))
    o.append(_ctl(486, 232, 112, 26, "ExprotDataSystem", size=6.6))
    o.append(_arrow(598, 209, 598, 232, sw=1.1, color=BLUE))
    o.append(_arrow(370, 220, 486, 245, sw=1.1, color=BLUE))
    o.append(_ctl(470, 274, 132, 26, "ReceptorBridgeInterface", size=6.4))
    o.append(_arrow(370, 232, 470, 287, sw=1.1, color=BLUE))
    o.append(_cyl(630, 292, 12, "", size=6.6))
    o.append(_txt(630, 324, esc("Receptors"), 6.4, color=INK))
    o.append(_txt(630, 333, esc("network"), 6.4, color=INK))
    o.append(_arrow(602, 287, 618, 292, sw=1.1, color=BLUE))

    # lower configuration chain
    o.append(_ctl(276, 326, 128, 28, "SystemManager", hi=True, size=7.4))
    o.append(_arrow(340, 242, 340, 326, sw=1.1, color=BLUE))
    o.append(_ctl(222, 368, 112, 26, "ConfigurationEditor", size=6.6))
    o.append(_ctl(346, 368, 112, 26, "DispersionSimuator", size=6.6))
    o.append(_arrow(306, 354, 278, 368, sw=1.1, color=BLUE))
    o.append(_arrow(374, 354, 402, 368, sw=1.1, color=BLUE))
    o.append(_ctl(282, 408, 112, 26, "BollabyMassFlow", size=6.6))
    o.append(_arrow(278, 394, 316, 408, sw=1.1, color=BLUE))
    o.append(_arrow(402, 394, 360, 408, sw=1.1, color=BLUE))
    o.append(_txt(26, 448,
                  esc("Module names, including ExprotDataSystem, DispersionSimuator and "
                      "BollabyMassFlow, are kept as printed."),
                  6.6, color=GREY, anchor="start"))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified RT-ECOS schematic with ECOVIEW, DCS and Meteo bridges, "
                "the central RT-ECOS engine and Lab.db, reporting interfaces and the "
                "SystemManager configuration chain"))
    return _fig(
        s,
        "Hình 6.2 · Sơ đồ phần mềm RT-ECOS được vẽ lại dạng vector đơn giản hóa: ECOVIEW và DCS nối qua DCSBridgeInterface và MeteoBridgeInterface tới AOIS (ENAV), lõi RT-ECOS Control và cơ sở dữ liệu Lab.db, các công cụ Diagnostic, Data management và Reporting, ExprotDataSystem cùng ReceptorBridgeInterface tới Receptors network, và chuỗi cấu hình SystemManager - ConfigurationEditor - DispersionSimuator - BollabyMassFlow. Tên mô-đun được giữ nguyên theo bản in, kể cả lỗi chính tả. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 6.2 · Simplified vector redrawing of the RT-ECOS software schematic: ECOVIEW and DCS reach the central RT-ECOS Control engine and Lab.db through DCSBridgeInterface and MeteoBridgeInterface, with AOIS (ENAV), the Diagnostic, Data management and Reporting tools, ExprotDataSystem and ReceptorBridgeInterface to the Receptors network, plus the SystemManager - ConfigurationEditor - DispersionSimuator - BollabyMassFlow configuration chain. Module names, including printed typos, are kept as printed. This is a simplified vector redrawing.",
        "Sơ đồ RT-ECOS gồm ECOVIEW, DCS, các bridge giao tiếp, lõi RT-ECOS Control, Lab.db, công cụ báo cáo và chuỗi SystemManager cấu hình phát tán.",
        "RT-ECOS schematic with ECOVIEW, DCS, bridge interfaces, the RT-ECOS Control engine, Lab.db, reporting tools and the SystemManager configuration chain")


# ------------------------------------------------------------------ 6.3
@_reg
def fig_f063():
    """Figure 6.3 - ethylene oxide reactor with feed, moderator and recycle APCs."""
    w, h = 680, 410
    o = [_defs()]
    _title(o, "ETHYLENE OXIDE - REACTOR AND RECYCLE LOOP (SIMPLIFIED)",
           "Feed APCs, mixer, reactor, recycle and EO separation (simplified)")

    # feed streams and their APC blocks
    for yy, lab in ((108, "Ethylene"), (180, "Oxygen"), (252, "Moderator")):
        o.append(_txt(24, yy - 8, esc(lab), 7.6, color=INK, weight="600"))
        o.append(_arrow(18, yy, 92, yy, sw=1.4))
        o.append(_valve(72, yy))
        o.append(_ctl(96, yy - 24, 44, 22, "APC", hi=True, size=7.2))
        o.append(_sig(118, yy - 24, 72, yy - 5))

    # mixer with ethylene and oxygen inlets
    o.append(_line(92, 108, 150, 108, sw=1.3))
    o.append(_line(150, 108, 150, 152, sw=1.3))
    o.append(_line(150, 152, 172, 152, sw=1.3))
    o.append(_line(92, 180, 150, 180, sw=1.3))
    o.append(_line(150, 180, 150, 174, sw=1.3))
    o.append(_line(150, 174, 172, 174, sw=1.3))
    o.append(_ctl(172, 146, 68, 34, "Mixer", size=8.0))

    # reactor column with its cross symbol
    o.append(_col(300, 112, 62, 156, "", r=10))
    o.append(_line(240, 163, 300, 163, sw=1.4))
    o.append(_line(92, 252, 300, 252, sw=1.4))
    o.append(_line(316, 128, 346, 252, sw=1.2, color=GREY))
    o.append(_line(346, 128, 316, 252, sw=1.2, color=GREY))
    o.append(_txt(331, 274, esc("Reactor"), 7.4, color=INK, weight="600"))

    # reactor overhead to recycle and back to the mixer
    o.append(_line(362, 128, 420, 128, sw=1.3))
    o.append(_line(420, 128, 420, 78, sw=1.3))
    o.append(_txt(404, 70, esc("Recycle"), 7.2, color=INK, weight="600"))
    o.append(_line(420, 78, 478, 78, sw=1.3))
    o.append(_valve(460, 78))
    o.append(_ctl(500, 64, 44, 24, "APC", hi=True, size=7.2))
    o.append(_sig(522, 64, 460, 73))
    o.append(_line(478, 78, 556, 78, sw=1.3))
    o.append(_line(556, 78, 556, 46, sw=1.3))
    o.append(_line(556, 46, 206, 46, sw=1.3))
    o.append(_line(206, 46, 206, 146, sw=1.3))

    # steam injection and product take-off
    o.append(_line(362, 190, 432, 190, sw=1.3))
    o.append(_rect(432, 176, 56, 28, fill="#fdfcf9", sw=1.1))
    o.append(_line(488, 190, 552, 190, sw=1.3))
    o.append(_valve(528, 190))
    o.append(_txt(552, 182, esc("Steam"), 7.2, color=INK, weight="600"))
    o.append(_arrow(552, 190, 656, 190))
    o.append(_line(362, 252, 430, 252, sw=1.3))
    o.append(_arrow(430, 252, 656, 252))
    o.append(_txt(474, 244, esc("EO separation"), 7.4, color=INK, weight="600"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified ethylene oxide flowsheet with ethylene, oxygen and moderator "
                "feeds, APC blocks, mixer, reactor, recycle loop, steam injection and "
                "EO separation"))
    return _fig(
        s,
        "Hình 6.3 · Sơ đồ ethylene oxide được vẽ lại dạng vector đơn giản hóa: ba dòng liệu ethylene, oxygen và moderator đều có APC điều chỉnh van, đi qua mixer vào lò phản ứng; dòng đỉnh được tách ra khỏi lò, đi qua van điều khiển recycle có APC rồi quay lại mixer; dòng bên có phun hơi steam, và dòng đáy đi tới EO separation. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 6.3 · Simplified vector redrawing of the ethylene oxide diagram: the ethylene, oxygen and moderator feeds each pass an APC-adjusted valve into the mixer and reactor; the overhead stream leaves through a recycle valve with its APC and returns to the mixer; a side stream takes steam injection and the bottoms stream goes to EO separation. This is a simplified vector redrawing.",
        "Sơ đồ ethylene oxide với ba dòng liệu có APC, mixer, lò phản ứng, vòng recycle, phun hơi và dòng tới EO separation.",
        "Ethylene oxide flowsheet with three APC-controlled feed valves, mixer, reactor, recycle loop, steam injection and EO separation")
