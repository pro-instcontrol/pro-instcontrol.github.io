# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 7 (PDF pp. 60-65).

Two simplified vector redrawings: the Yokogawa FCCU advanced-control diagram
(PDF p. 62) and the Industrial Evolution FCC catalyst-monitoring network
(PDF p. 63). Each public function returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREY, INK, _arrow, _circle, _defs, _f, _fig, _line,
                  _path, _poly, _rect, _txt, svg)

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


def _col(x, y, w, h, label, fill="#fdfcf9", size=7.0, r=9, stroke=INK):
    """Rounded tall vessel/column with a centred one- or two-line label."""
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


def _ctl(x, y, w, h, label, hi=False, size=6.7):
    """Light control-strategy block; `hi` marks a highlighted advanced loop."""
    fill = "#dbeafe" if hi else "#eef3fb"
    stroke = BLUE if hi else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.1, stroke=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.2) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.2), esc(ln), size,
                      color=INK, weight="600" if hi else ""))
    return "".join(o)


def _sig(x1, y1, x2, y2, sw=1.0):
    return _arrow(x1, y1, x2, y2, sw=sw, color=BLUE, dash="4 3")


def _dashed_box(x, y, w, h, fill="#fdfcf9", stroke="#9aa8b4"):
    return _rect(x, y, w, h, fill=fill, sw=1.0, stroke=stroke, dash="5 3")


# ------------------------------------------------------------------ 7.1
@_reg
def fig_f071():
    """Figure 7.1 - FCCU advanced control (PDF p. 62), simplified."""
    w, h = 680, 470
    o = [_defs()]
    _title(o, "FCCU ADVANCED CONTROL - SIMPLIFIED",
           "Reactor/regenerator, main fractionator and multivariable control blocks")

    # ---- process equipment
    o.append(_col(280, 80, 52, 160, "Reactor"))
    o.append(_col(160, 195, 74, 92, "Regen-\nerator", r=12, size=7.2))
    o.append(_col(455, 185, 42, 155, "Main\nfract.", size=6.6, r=7))

    # ---- process flows
    o.append(_arrow(30, 225, 160, 225, sw=1.4))
    o.append(_txt(95, 217, esc("Air"), 7.6, color=INK, weight="600"))
    o.append(_arrow(250, 160, 280, 160, sw=1.3))
    o.append(_txt(244, 152, esc("Steam"), 7.2, color=GREY, anchor="end"))
    o.append(_arrow(30, 385, 306, 385, sw=1.4))
    o.append(_txt(168, 377, esc("Fresh feeds"), 7.6, color=INK, weight="600"))
    o.append(_line(306, 385, 306, 240, sw=1.4))
    o.append(_arrow(306, 250, 306, 240, sw=1.4))
    o.append(_arrow(234, 215, 280, 180, sw=1.3))
    o.append(_txt(250, 170, esc("Catalyst"), 6.6, color=GREY))
    o.append(_arrow(294, 240, 234, 285, sw=1.3))
    o.append(_poly([(262, 256), (270, 262), (262, 268), (254, 262)],
                   fill="#b8bfc6", sw=0.9, close=True))
    o.append(_line(306, 80, 306, 60, sw=1.3))
    o.append(_line(306, 60, 476, 60, sw=1.3))
    o.append(_arrow(476, 60, 476, 185, sw=1.3))
    o.append(_txt(390, 52, esc("Reactor effluent"), 6.8, color=GREY))
    for yy, lab in ((200, "Wet gas"), (230, "Gaso."), (260, "LCO"),
                    (290, "HCO"), (320, "Decant")):
        o.append(_arrow(497, yy, 660, yy, sw=1.3))
        o.append(_txt(654, yy - 7, esc(lab), 7.0, color=INK,
                      anchor="end", weight="600"))
    o.append(_arrow(476, 340, 476, 355, sw=1.1, color=GREY))

    # ---- control blocks
    o.append(_ctl(30, 55, 104, 32, "Regen. combustion\ncontrol", hi=True))
    o.append(_ctl(150, 50, 100, 32, "Temperature\nconstraint control", hi=True))
    o.append(_ctl(355, 50, 110, 32, "Reaction severity\ncontrol", hi=True))
    o.append(_ctl(565, 85, 100, 32, "Gas compr. loading\ncontrol"))
    o.append(_ctl(30, 115, 104, 34, "Blower work\nminimization"))
    o.append(_ctl(30, 270, 104, 34, "Multi-feed ratio\ncontrol"))
    o.append(_ctl(30, 315, 104, 34, "Total air mass\nflow control"))
    o.append(_ctl(30, 420, 104, 34, "Feed rate maximization\nconstraint control", size=6.0))
    o.append(_ctl(160, 315, 110, 34, "Stripping steam\ncontrol"))
    o.append(_ctl(160, 420, 110, 34, "Preheat temperature\ncontrol", size=6.4))
    o.append(_ctl(295, 420, 120, 34, "Slide valve diff.\ncontl."))
    o.append(_ctl(420, 420, 110, 34, "Throughput ratio\ncontrol"))
    o.append(_ctl(565, 130, 100, 34, "Gasoline end point\ncontl.", size=6.5))
    o.append(_ctl(565, 172, 100, 34, "LCO 90% point\ncontl.", size=6.5))
    o.append(_ctl(565, 214, 100, 34, "LCO stripping\nstrm. contl.", size=6.5))
    o.append(_ctl(565, 256, 100, 34, "Nonlinear level\ncontrol", size=6.5))
    o.append(_ctl(565, 298, 100, 34, "Main fract. bottoms\ntemp. control", size=6.2))

    # ---- control signals (dashed blue)
    for seg in ((134, 71, 160, 210), (200, 82, 200, 195),
                (410, 82, 306, 100), (615, 101, 497, 200),
                (134, 132, 160, 240), (134, 287, 240, 300),
                (134, 332, 160, 275), (215, 332, 280, 320),
                (565, 147, 497, 230), (565, 189, 497, 260),
                (565, 231, 497, 290), (565, 273, 497, 320),
                (565, 315, 497, 338), (355, 437, 306, 380),
                (270, 437, 306, 250), (465, 437, 497, 340),
                (134, 437, 306, 385)):
        o.append(_sig(*seg))
    o.append(_txt(30, 462, esc("Dashed blue: advanced-control signals"),
                  6.6, color=BLUE, anchor="start"))
    _foot(o, h)

    s = svg(w, h, "".join(o),
            esc("Simplified FCCU advanced-control diagram with reactor, regenerator, "
                "main fractionator and multivariable control blocks"))
    return _fig(
        s,
        "Hình 7.1 · Sơ đồ điều khiển tiên tiến FCCU được đơn giản hóa: lò phản ứng và thiết bị tái sinh với điều khiển cháy, điều khiển ràng buộc nhiệt độ và điều khiển mức độ phản ứng; tháp phân đoạn chính với các sản phẩm khí ướt, xăng, LCO, HCO và decant; cùng các khối điều khiển lưu lượng không khí, hơi, tỷ lệ liệu, áp suất và tải máy nén. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 7.1 · Simplified FCCU advanced-control diagram: reactor and regenerator with combustion, temperature-constraint and reaction-severity controls; the main fractionator with wet gas, gasoline, LCO, HCO and decant products; and blocks for air, steam, feed ratio, slide-valve, throughput and gas-compressor controls. This is a simplified vector redrawing.",
        "Sơ đồ điều khiển tiên tiến FCCU gồm lò phản ứng, thiết bị tái sinh, tháp phân đoạn chính và các khối điều khiển đa biến.",
        "FCCU advanced-control schematic with reactor, regenerator, main fractionator and multivariable control blocks")


# ------------------------------------------------------------------ 7.2
@_reg
def fig_f072():
    """Figure 7.2 - FCC catalyst monitoring network (PDF p. 63), simplified."""
    w, h = 680, 330
    o = [_defs()]
    _title(o, "FCC CATALYST MONITORING - SIMPLIFIED",
           "Remote, secure sharing of refinery data with catalyst experts")

    # ---- hosted monitoring environment
    o.append(_rect(30, 55, 620, 100, fill="#eaf2fb", sw=1.1, stroke="#9aa8b4"))
    o.append(_txt(140, 78, esc("AnyWhere/AnyTime"), 9.2, color=INK, weight="600"))
    o.append(_txt(140, 94, esc("FCC catalyst monitor"), 9.2, color=INK, weight="600"))
    o.append(_dashed_box(440, 62, 195, 78))
    o.append(_txt(537, 76, esc("Authorized catalyst vendor(s)"), 7.2,
                  color=INK, weight="600"))
    o.append(_circle(510, 105, 7, fill="#fdfcf9", sw=1.0))
    o.append(_path("M%s,%s L%s,%s L%s,%s L%s,%s Z"
                   % (_f(494), _f(132), _f(498), _f(110),
                      _f(522), _f(110), _f(526), _f(132)),
                   fill="#dbeafe", sw=1.0, color=INK))
    o.append(_rect(540, 100, 72, 30, fill="#fdfcf9", sw=1.0))
    o.append(_txt(576, 112, esc("Reports"), 6.6, color=GREY))
    o.append(_txt(576, 123, esc("and alerts"), 6.6, color=GREY))

    # ---- refinery side
    o.append(_dashed_box(30, 190, 220, 100))
    o.append(_txt(140, 205, esc("Oil refinery"), 8.4, color=INK, weight="600"))
    o.append(_rect(50, 216, 180, 58, fill="#fdfcf9", sw=1.0))
    o.append(_txt(140, 230, esc("Onsite data sources:"), 7.0, color=INK, weight="600"))
    o.append(_txt(140, 244, esc("DCS, PLC, lab,"), 7.0, color=INK))
    o.append(_txt(140, 258, esc("database, etc."), 7.0, color=INK))
    o.append(_poly([(66, 282), (66, 271), (78, 271), (78, 264),
                    (90, 264), (90, 271), (102, 271), (102, 282)],
                   fill="#dbeafe", sw=0.9, color=GREY, close=True))

    # ---- secure link
    o.append(_rect(300, 226, 18, 28, fill="#dbeafe", sw=1.0))
    o.append(_rect(418, 226, 18, 28, fill="#dbeafe", sw=1.0))
    o.append(_txt(368, 222, esc("Secure VPN"), 7.4, color=INK, weight="600"))
    o.append(_txt(368, 270, esc("connection"), 7.0, color=GREY))
    o.append(_arrow(250, 240, 300, 240, sw=1.3))
    o.append(_arrow(318, 240, 418, 240, sw=1.3))
    o.append(_arrow(436, 240, 450, 240, sw=1.3))

    # ---- hosted data center
    o.append(_dashed_box(450, 180, 200, 115))
    o.append(_txt(550, 196, esc("Industrial Evolution"), 8.0,
                  color=INK, weight="600"))
    o.append(_txt(550, 209, esc("data center"), 8.0, color=INK, weight="600"))
    o.append(_rect(465, 220, 170, 62, fill="#fdfcf9", sw=1.0))
    o.append(_txt(550, 237, esc("Real-time database,"), 7.0,
                  color=INK, weight="600"))
    o.append(_txt(550, 251, esc("catalyst vendor"), 7.0, color=INK))
    o.append(_txt(550, 265, esc("application(s)"), 7.0, color=INK))
    o.append(_rect(478, 282, 16, 22, fill="#dbeafe", sw=0.9))
    o.append(_rect(500, 286, 16, 18, fill="#dbeafe", sw=0.9))
    o.append(_rect(522, 278, 16, 26, fill="#dbeafe", sw=0.9))

    # ---- collaboration paths
    o.append(_arrow(550, 180, 537, 140, sw=1.3))
    o.append(_arrow(537, 140, 450, 105, sw=1.2, color=BLUE, dash="4 3"))
    o.append(_arrow(400, 155, 140, 190, sw=1.2, color=GREY, dash="4 3"))
    o.append(_txt(330, 158, esc("AnyWhere/AnyTime access"), 6.6, color=GREY))
    o.append(_txt(30, 312, esc("Dashed lines: remote access and real-time collaboration"),
                  6.6, color=GREY, anchor="start"))
    _foot(o, h)

    s = svg(w, h, "".join(o),
            esc("Simplified FCC catalyst-monitoring network linking refinery data "
                "sources, a secure VPN and a hosted data center with catalyst experts"))
    return _fig(
        s,
        "Hình 7.2 · Mạng giám sát xúc tác FCC được đơn giản hóa: nguồn dữ liệu tại nhà máy lọc dầu (DCS, PLC, phòng thí nghiệm, cơ sở dữ liệu) kết nối qua đường VPN an toàn tới trung tâm dữ liệu của Industrial Evolution, nơi lưu cơ sở dữ liệu thời gian thực và ứng dụng của đơn vị cung cấp xúc tác; chuyên gia xúc tác được ủy quyền truy cập mọi lúc, mọi nơi để phân tích và hỗ trợ khắc phục sự cố. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 7.2 · Simplified FCC catalyst-monitoring network: refinery data sources (DCS, PLC, lab and databases) connect through a secure VPN to the Industrial Evolution data center hosting the real-time database and catalyst-vendor applications; authorized catalyst experts obtain AnyWhere/AnyTime access for analysis and troubleshooting. This is a simplified vector redrawing.",
        "Mạng giám sát xúc tác FCC gồm nguồn dữ liệu nhà máy lọc dầu, kết nối VPN an toàn, trung tâm dữ liệu và chuyên gia xúc tác được ủy quyền.",
        "FCC catalyst-monitoring schematic with refinery data sources, secure VPN, hosted data center and authorized catalyst experts")
