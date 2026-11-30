# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 2 (PDF pp. 5-20).

Five simplified vector redrawings of process and control diagrams.  Each
public function returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, FILL, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _f, _fig, _line, _path, _poly, _rect, _txt, svg)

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
    o.append(_txt(340, 20, esc(en), 11.2, color=INK, weight="600"))
    o.append(_txt(340, 36, esc(sub), 7.4, color=GREY))


def _column(x, y, w, h, label, fill="#fdfcf9", size=8.2, r=10, stroke=INK):
    """Rounded tall vessel/column with an optional one- or two-line label."""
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
        fill=fill, sw=1.2, color=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    if lines:
        cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.6) / 2.0 + size * 0.36
        for i, ln in enumerate(lines):
            o.append(_txt(x + w / 2.0, cy + i * (size + 1.6), esc(ln), size,
                          color=INK, weight="600"))
    return "".join(o)


def _tag(cx, cy, s, color=BLUE, r=8.5, size=7.4):
    """Small instrument/control-point bubble."""
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.2, color=color)
            + _txt(cx, cy + size * 0.36, esc(s), size, color=color,
                   weight="600"))


def _ctl(x, y, w, h, label, hi=False, size=7.6):
    """Control/strategy block; `hi` marks a highlighted advanced loop."""
    fill = "#dbeafe" if hi else "#eef3fb"
    stroke = BLUE if hi else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.2, stroke=stroke)]
    lines = label.split("\n")
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.5) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.5), esc(ln), size,
                      color=INK, weight="600" if hi else ""))
    return "".join(o)


def _sig(x1, y1, x2, y2):
    return _arrow(x1, y1, x2, y2, sw=1.2, color=BLUE, dash="5 3")


def _valve(cx, cy, color=INK):
    return (_poly([(cx - 9, cy - 6), (cx - 9, cy + 6), (cx, cy)],
                  fill="#b8bfc6", sw=1.0, color=color, close=True)
            + _poly([(cx + 9, cy - 6), (cx + 9, cy + 6), (cx, cy)],
                    fill="#b8bfc6", sw=1.0, color=color, close=True))


def _exch(cx, cy, color=INK):
    return (_circle(cx, cy, 9, fill="#ffffff", sw=1.1, color=color)
            + _line(cx - 6, cy - 6, cx + 6, cy + 6, sw=0.9, color=color)
            + _line(cx - 6, cy + 6, cx + 6, cy - 6, sw=0.9, color=color))


def _foot(o, h, extra=""):
    txt = "Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"
    if extra:
        txt = extra + "   " + txt
    o.append(_txt(340, h - 10, esc(txt), 6.8, color=GREY))


# ------------------------------------------------------------------ 2.1
@_reg
def fig_f021():
    """Figure 2.1 - acrylonitrile absorber/recovery flowsheet with GMAXC."""
    w, h = 680, 440
    o = [_defs()]
    _title(o, "ACRYLONITRILE RECOVERY - SIMPLIFIED FLOWSHEET",
           "Absorber and recovery columns with the GMAXC multivariable controller")

    o.append(_column(200, 110, 86, 190, "Absorber\ncolumn"))
    o.append(_column(418, 110, 86, 190, "Recovery\ncolumn"))

    o.append(_arrow(200, 145, 46, 145, sw=1.5))
    o.append(_txt(123, 137, esc("Absorber off gas"), 8.0,
                  color=INK, weight="600"))
    o.append(_arrow(46, 265, 200, 265, sw=1.5))
    o.append(_txt(123, 257, esc("Quench ov'hd."), 8.0,
                  color=INK, weight="600"))

    o.append(_arrow(418, 160, 286, 160, sw=1.5, color=BLUE))
    o.append(_txt(352, 152, esc("Lean water"), 8.0,
                  color=BLUE, weight="600"))
    o.append(_arrow(286, 275, 418, 275, sw=1.5, color=BLUE))
    o.append(_txt(352, 292, esc("Rich water"), 8.0,
                  color=BLUE, weight="600"))

    o.append(_arrow(656, 75, 461, 75, sw=1.5, color=BLUE))
    o.append(_txt(560, 67, esc("Demin. water"), 8.0,
                  color=BLUE, weight="600"))
    o.append(_arrow(461, 75, 461, 110, sw=1.5, color=BLUE))
    o.append(_txt(452, 96, esc("Solvent water"), 8.0, color=BLUE,
                  anchor="end"))

    o.append(_arrow(504, 150, 656, 150, sw=1.5))
    o.append(_txt(580, 142, esc("Acrylonitrile / heads feed"), 7.6,
                  color=INK, weight="600"))
    o.append(_arrow(504, 225, 656, 225, sw=1.5))
    o.append(_txt(580, 217, esc("Acrylonitrile to recovery"), 7.6,
                  color=INK, weight="600"))
    o.append(_line(461, 300, 461, 340, sw=1.5))
    o.append(_arrow(461, 340, 656, 340, sw=1.5))
    o.append(_txt(580, 332, esc("Waste water"), 8.0,
                  color=INK, weight="600"))

    o.append(_ctl(44, 336, 224, 64,
                  "GMAXC MULTIVARIABLE\nPREDICTIVE CONTROLLER",
                  hi=True, size=8.0))
    o.append(_sig(150, 336, 240, 301))
    o.append(_sig(230, 336, 453, 301))
    o.append(_txt(156, 414, esc("Dashed blue: multivariable control signals (MV / CV)"),
                  7.2, color=BLUE))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Acrylonitrile recovery flowsheet with absorber, recovery "
                "columns and a GMAXC multivariable controller"))
    return _fig(
        s,
        "Hình 2.1 · Sơ đồ dòng trình đơn giản hóa của hệ thống thu hồi acrylonitrile: tháp hấp thụ (absorber) và tháp thu hồi (recovery) với các dòng liệu, nước dung môi, nước nghèo và nước giàu, khí thải đầu tháp, sản phẩm acrylonitrile và nước thải; bộ điều khiển đa biến GMAXC được thể hiện như một khối riêng điều phối các biến thao tác và biến được điều khiển trong cả hai tháp. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 2.1 · Simplified flowsheet of the acrylonitrile recovery system: an absorber column and a recovery column with the feed, solvent water, lean and rich water, absorber off-gas, acrylonitrile product and wastewater; the GMAXC multivariable controller is shown as a separate block coordinating manipulated and controlled variables across both columns. This is a simplified vector redrawing.",
        "Sơ đồ hai tháp hấp thụ và thu hồi acrylonitrile với các dòng nước dung môi, nước nghèo, nước giàu, khí thải, sản phẩm và nước thải, kèm khối điều khiển đa biến GMAXC.",
        "Flowsheet with absorber and recovery columns, solvent water, lean and rich water, off-gas, acrylonitrile product and wastewater, plus a GMAXC multivariable controller block")


# ------------------------------------------------------------------ 2.2
@_reg
def fig_f022():
    """Figure 2.2 - alarm rationalization, prioritization and monitoring."""
    w, h = 680, 460
    o = [_defs()]
    _title(o, "ALARM MANAGEMENT - RATIONALIZATION AND PERFORMANCE",
           "From DCS alarms to operator action and closed-loop performance monitoring")

    o.append(_ctl(26, 68, 184, 50, "DCS and external\ninterfaces"))
    o.append(_ctl(26, 140, 184, 50,
                  "OPC A/E client\n(event and alarm collection)"))
    o.append(_arrow(118, 118, 118, 140, sw=1.4, color=BLUE))

    o.append(_ctl(250, 68, 180, 50, "Knowledge database"))
    o.append(_ctl(250, 140, 180, 50, "Alarm database (relational)"))
    o.append(_arrow(210, 165, 250, 165, sw=1.4, color=BLUE))
    o.append(_arrow(340, 140, 340, 118, sw=1.4, color=BLUE))

    o.append(_ctl(250, 212, 180, 68,
                  "Rationalization and\nprioritization", hi=True, size=8.0))
    o.append(_arrow(340, 190, 340, 212, sw=1.4, color=BLUE))
    o.append(_line(430, 93, 450, 93, sw=1.2, color=BLUE))
    o.append(_line(450, 93, 450, 246, sw=1.2, color=BLUE))
    o.append(_arrow(450, 246, 430, 246, sw=1.3, color=BLUE))

    o.append(_ctl(250, 300, 130, 50, "Operating modes"))
    o.append(_ctl(400, 300, 130, 50, "Alarm limits"))
    o.append(_arrow(315, 300, 315, 280, sw=1.3, color=BLUE))
    o.append(_arrow(465, 300, 465, 280, sw=1.3, color=BLUE))

    o.append(_ctl(470, 212, 184, 54, "DEA viewer / advisor"))
    o.append(_arrow(430, 246, 470, 246, sw=1.4, color=BLUE))
    o.append(_ctl(470, 288, 88, 50, "Operator"))
    o.append(_ctl(566, 288, 88, 50, "Engineers"))
    o.append(_arrow(514, 266, 514, 288, sw=1.3, color=BLUE))
    o.append(_arrow(610, 266, 610, 288, sw=1.3, color=BLUE))

    o.append(_ctl(470, 378, 184, 52,
                  "Alarm performance\nmonitoring", hi=True, size=7.8))
    o.append(_arrow(425, 270, 490, 378, sw=1.3, color=BLUE, dash="5 3"))
    o.append(_sig(562, 378, 562, 266))
    o.append(_line(470, 400, 315, 400, sw=1.2, color=BLUE, dash="5 3"))
    o.append(_arrow(315, 400, 315, 350, sw=1.2, color=BLUE, dash="5 3"))
    o.append(_txt(26, 414,
                  esc("Prioritized alarms drive operator response; metrics feed back to limits and modes."),
                  7.2, color=GREY, anchor="start"))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Alarm management flow with rationalization, prioritization, "
                "operating modes, alarm limits and performance monitoring"))
    return _fig(
        s,
        "Hình 2.2 · Sơ đồ quản lý báo động được đơn giản hóa: giao diện DCS và các nguồn ngoài đưa sự kiện và báo động qua client OPC A/E vào cơ sở dữ liệu báo động và cơ sở tri thức; quá trình hợp lý hóa và phân mức ưu tiên dùng các chế độ vận hành và giới hạn báo động để tạo danh sách báo động cho người vận hành và kỹ sư; hiệu năng báo động được giám sát rồi phản hồi lại cho giới hạn và chế độ vận hành. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 2.2 · Simplified alarm-management diagram: DCS and external interfaces feed events and alarms through an OPC A/E client into an alarm database and a knowledge database; rationalization and prioritization use operating modes and alarm limits to produce the alarm list for operators and engineers; alarm performance is monitored and fed back to the limits and operating modes. This is a simplified vector redrawing.",
        "Sơ đồ quản lý báo động với cơ sở dữ liệu báo động, hợp lý hóa và phân ưu tiên, chế độ vận hành, giới hạn báo động, người vận hành, kỹ sư và giám sát hiệu năng.",
        "Alarm-management flow with alarm database, rationalization and prioritization, operating modes, alarm limits, operator, engineers and performance monitoring")


# ------------------------------------------------------------------ 2.3
@_reg
def fig_f023():
    """Figure 2.3 - HF alkylation advanced control flowsheet."""
    w, h = 680, 550
    o = [_defs()]
    _title(o, "HF ALKYLATION - ADVANCED CONTROL (SIMPLIFIED)",
           "Reactor balancing, acid-to-hydrocarbon ratio and throughput maximization")

    o.append(_column(170, 120, 100, 70, "Reactor(s)", fill=FILL, size=8.4))
    o.append(_arrow(20, 142, 170, 142, sw=1.5))
    o.append(_txt(95, 134, esc("Olefin feed"), 8.0,
                  color=INK, weight="600"))
    o.append(_arrow(20, 172, 170, 172, sw=1.5))
    o.append(_txt(100, 164, esc("Isobutane"), 8.0,
                  color=INK, weight="600"))

    o.append(_column(330, 80, 120, 36, "Acid settler(s)",
                     fill="#eef3fb", size=8.0, r=12))
    o.append(_line(220, 120, 220, 98, sw=1.5, color=BLUE))
    o.append(_arrow(220, 98, 330, 98, sw=1.5, color=BLUE))
    o.append(_txt(275, 90, esc("Acid circulation"), 7.6,
                  color=BLUE, weight="600"))
    o.append(_line(390, 116, 390, 210, sw=1.5, color=BLUE))
    o.append(_line(390, 210, 270, 210, sw=1.5, color=BLUE))
    o.append(_arrow(270, 210, 270, 190, sw=1.5, color=BLUE))
    o.append(_txt(330, 222, esc("Acid return"), 7.4, color=BLUE))

    o.append(_column(490, 120, 60, 170, "Iso-\nstripper", size=7.8))
    o.append(_line(450, 98, 470, 98, sw=1.5, color=BLUE))
    o.append(_line(470, 98, 470, 160, sw=1.5, color=BLUE))
    o.append(_arrow(470, 160, 490, 160, sw=1.5, color=BLUE))

    o.append(_line(520, 120, 520, 70, sw=1.5))
    o.append(_arrow(520, 70, 656, 70, sw=1.5))
    o.append(_exch(590, 70))
    o.append(_txt(625, 62, esc("iC4 recycle"), 7.8,
                  color=INK, weight="600"))
    o.append(_line(520, 290, 520, 315, sw=1.5))
    o.append(_arrow(520, 315, 656, 315, sw=1.5))
    o.append(_txt(590, 307, esc("Alkylate product"), 7.8,
                  color=INK, weight="600"))

    o.append(_ctl(20, 210, 120, 48, "Reactor balancing\ncontrol",
                  hi=True, size=7.4))
    o.append(_sig(140, 226, 170, 160))
    o.append(_ctl(20, 268, 120, 48, "Acid-to-hydrocarbon\nratio control",
                  hi=True, size=7.2))
    o.append(_sig(140, 292, 300, 212))
    o.append(_ctl(566, 170, 94, 44, "Tower pressure\ncontrol", size=7.2))
    o.append(_sig(566, 192, 550, 192))
    o.append(_ctl(566, 224, 94, 44, "Isostripper\ncomposition", size=7.2))
    o.append(_sig(566, 246, 550, 246))

    o.append(_column(180, 360, 58, 120, "Deprop.", size=7.6))
    o.append(_column(460, 360, 58, 120, "HA\nstripper", size=7.4))
    o.append(_line(560, 315, 560, 330, sw=1.5, color=BLUE))
    o.append(_line(560, 330, 209, 330, sw=1.5, color=BLUE))
    o.append(_arrow(209, 330, 209, 360, sw=1.5, color=BLUE))
    o.append(_arrow(238, 450, 460, 450, sw=1.5, color=BLUE))
    o.append(_txt(349, 442, esc("Depropanizer bottoms"), 7.2, color=BLUE))
    o.append(_line(489, 480, 489, 520, sw=1.5))
    o.append(_arrow(489, 520, 656, 520, sw=1.5))
    o.append(_txt(585, 512, esc("Propane product"), 7.8,
                  color=INK, weight="600"))
    o.append(_line(489, 360, 489, 352, sw=1.4))
    o.append(_arrow(489, 352, 656, 352, sw=1.4))
    o.append(_txt(600, 344, esc("Inerts purge"), 7.4, color=INK))

    o.append(_ctl(20, 360, 120, 62,
                  "Throughput\nmaximization\ncontrol", hi=True, size=7.2))
    o.append(_sig(140, 380, 180, 342))
    o.append(_ctl(566, 390, 94, 44, "HA stripping\ncontrol", size=7.2))
    o.append(_sig(566, 412, 518, 412))
    _foot(o, h, "Solid: process streams   Dashed blue: advanced control signals")
    s = svg(w, h, "".join(o),
            esc("HF alkylation flowsheet with reactor, acid settler, "
                "isostripper and HA stripper and highlighted advanced control loops"))
    return _fig(
        s,
        "Hình 2.3 · Sơ đồ điều khiển tiên tiến đơn giản hóa cho đơn vị alkylation HF: reactor và bình lắng axit, tháp isostripper và tháp HA stripper, liệu olefin và isobutane, tuần hoàn axit, sản phẩm alkylate và propane. Các vòng điều khiển tiên tiến được làm nổi bật gồm cân bằng reactor, tỷ lệ axit trên hydrocarbon và tối đa hóa thông lượng, bên cạnh tỷ lệ isobutane trên olefin, tồn kho isobutane và điều khiển thành phần và áp suất tháp. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 2.3 · Simplified advanced-control diagram for an HF alkylation unit: reactor and acid settler, isostripper and HA stripper, olefin and isobutane feeds, acid circulation, and alkylate and propane products. Highlighted advanced-control loops include reactor balancing, acid-to-hydrocarbon ratio and throughput maximization, together with isobutane-to-olefin ratio, isobutane inventory and tower and composition controls. This is a simplified vector redrawing.",
        "Sơ đồ alkylation HF với reactor, bình lắng axit, isostripper, HA stripper, dòng liệu, tuần hoàn axit và sản phẩm, làm nổi bật các vòng điều khiển tiên tiến.",
        "HF alkylation flowsheet with reactor, acid settler, isostripper, HA stripper, feeds, acid circulation and products, highlighting advanced control loops")


# ------------------------------------------------------------------ 2.4
@_reg
def fig_f024():
    """Figure 2.4 - amine treating with contactor, regenerator and F/P/T."""
    w, h = 680, 475
    o = [_defs()]
    _title(o, "AMINE TREATING - GAS SWEETENING (SIMPLIFIED)",
           "Contactor, regenerator, lean/rich amine exchanger and F / P / T control points")

    o.append(_column(54, 205, 30, 90, "", r=8))
    o.append(_arrow(24, 250, 54, 250, sw=1.5))
    o.append(_txt(24, 242, esc("Raw gas in"), 7.8, color=INK,
                  anchor="start", weight="600"))
    o.append(_arrow(69, 295, 69, 315, sw=1.2, color=GREY))
    o.append(_line(69, 205, 69, 190, sw=1.5))
    o.append(_arrow(69, 190, 210, 190, sw=1.5))
    o.append(_txt(140, 182, esc("Feed gas"), 7.8, color=INK))
    o.append(_tag(140, 190, "T"))

    o.append(_column(210, 95, 58, 205, "Contactor", size=7.8))
    o.append(_arrow(268, 110, 656, 110, sw=1.6))
    o.append(_txt(620, 102, esc("Sales gas"), 8.0,
                  color=INK, weight="600"))
    o.append(_column(470, 90, 26, 40, "", fill="#eef3fb", size=7.6, r=6))
    o.append(_txt(483, 82, esc("Dehydration"), 7.6,
                  color=INK, weight="600"))
    o.append(_tag(380, 110, "P"))

    o.append(_column(480, 145, 58, 175, "Regenerator", size=7.2))
    o.append(_line(239, 300, 239, 350, sw=1.5, color=BLUE))
    o.append(_arrow(239, 350, 340, 350, sw=1.5, color=BLUE))
    o.append(_txt(290, 342, esc("Rich amine"), 7.6, color=BLUE))
    o.append(_rect(340, 330, 110, 40, fill=FILL, sw=1.1))
    o.append(_txt(395, 346, esc("Lean/rich amine"), 7.4,
                  color=INK, weight="600"))
    o.append(_txt(395, 358, esc("exchanger"), 7.4,
                  color=INK, weight="600"))
    o.append(_line(450, 350, 509, 350, sw=1.5, color=BLUE))
    o.append(_arrow(509, 350, 509, 320, sw=1.5, color=BLUE))

    o.append(_line(538, 300, 664, 300, sw=1.5, color=BLUE))
    o.append(_line(664, 300, 664, 70, sw=1.5, color=BLUE))
    o.append(_line(664, 70, 239, 70, sw=1.5, color=BLUE))
    o.append(_arrow(239, 70, 239, 95, sw=1.5, color=BLUE))
    o.append(_txt(410, 62, esc("Lean amine"), 7.8,
                  color=BLUE, weight="600"))
    o.append(_tag(420, 70, "F"))

    o.append(_arrow(538, 165, 656, 165, sw=1.5))
    o.append(_exch(590, 165))
    o.append(_txt(622, 157, esc("Acid gas"), 7.8,
                  color=INK, weight="600"))
    o.append(_rect(548, 268, 100, 34, fill=FILL, sw=1.1))
    o.append(_txt(598, 284, esc("Reboiler"), 7.8,
                  color=INK, weight="600"))
    o.append(_line(538, 285, 548, 285, sw=1.2, color=BLUE))
    o.append(_tag(598, 262, "T"))

    o.append(_txt(40, 396, esc("Control points"), 8.0, color=INK,
                  anchor="start", weight="600"))
    for cx, lab, desc in ((54, "T", "Temperature"),
                          (200, "P", "Pressure"),
                          (346, "F", "Flow")):
        o.append(_tag(cx, 420, lab))
        o.append(_txt(cx + 16, 423, esc(desc + " control point"), 7.4,
                      color=INK, anchor="start"))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Amine treating diagram with contactor, regenerator, "
                "lean/rich amine exchanger and F, P, T control points"))
    return _fig(
        s,
        "Hình 2.4 · Sơ đồ xử lý khí bằng amine (làm ngọt khí) được đơn giản hóa: khí thô đi qua bình tách vào tháp tiếp xúc (contactor), khí bán chạy ra khỏi đỉnh qua thiết bị sấy dehydration; amine nghèo từ tháp tái sinh (regenerator) đi qua bộ trao đổi amine nghèo và giàu rồi trở lại contactor, amine giàu đi theo chiều ngược lại. Các điểm điều khiển lưu lượng F, áp suất P và nhiệt độ T được đánh dấu trên dòng. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 2.4 · Simplified amine gas-sweetening diagram: raw gas passes through an inlet separator into the contactor, and sales gas leaves the top through dehydration; lean amine from the regenerator passes through the lean/rich amine exchanger and returns to the contactor while rich amine flows the other way. Flow F, pressure P and temperature T control points are marked on the streams. This is a simplified vector redrawing.",
        "Sơ đồ làm ngọt khí bằng amine với tháp tiếp xúc, tháp tái sinh, bộ trao đổi amine nghèo và giàu, khí thô, khí bán chạy, sấy khí và các điểm điều khiển F, P, T.",
        "Amine treating diagram with contactor, regenerator, lean/rich amine exchanger, raw gas, sales gas, dehydration and F, P, T control points")


# ------------------------------------------------------------------ 2.5
@_reg
def fig_f025():
    """Figure 2.5 - ammonia plant advanced control flowsheet."""
    w, h = 680, 515
    o = [_defs()]
    _title(o, "AMMONIA PLANT - ADVANCED CONTROL (SIMPLIFIED)",
           "Reformers, shift converters, amine unit and synthesis converter")

    for yy, lab in ((80, "Feed"), (110, "Steam"), (140, "Fuel gas")):
        o.append(_arrow(20, yy, 150, yy, sw=1.5))
        o.append(_txt(85, yy - 8, esc(lab), 7.8, color=INK, weight="600"))
        o.append(_valve(120, yy))
    o.append(_column(180, 60, 90, 100, "Primary\nreformer", fill=FILL, size=8.0))
    o.append(_arrow(270, 110, 330, 110, sw=1.5))
    o.append(_rect(330, 80, 110, 48, fill="#eef3fb", sw=1.2, stroke=INK))
    o.append(_txt(385, 106, esc("Secondary reformer"), 7.6,
                  color=INK, weight="600"))
    o.append(_arrow(385, 160, 385, 130, sw=1.5, color=GREEN))
    o.append(_txt(395, 152, esc("Air"), 7.8, color=GREEN, weight="600"))

    o.append(_poly([(440, 100), (440, 120), (462, 126), (462, 94)],
                   fill="#dfe6ee", sw=1.2, color=INK, close=True))
    o.append(_txt(451, 90, esc("Compr."), 7.2, color=INK))
    o.append(_arrow(462, 110, 656, 110, sw=1.5))
    o.append(_column(540, 96, 28, 30, "", r=5))
    o.append(_column(596, 96, 28, 30, "", r=5))
    o.append(_txt(582, 90, esc("Shift converters"), 7.8,
                  color=INK, weight="600"))

    o.append(_line(656, 110, 656, 205, sw=1.5, color=BLUE))
    o.append(_line(656, 205, 149, 205, sw=1.5, color=BLUE))
    o.append(_arrow(149, 205, 149, 230, sw=1.5, color=BLUE))
    o.append(_column(120, 230, 58, 150, "CO2 abs./\nregen.", size=7.2))
    o.append(_line(178, 250, 247, 250, sw=1.5, color=BLUE))
    o.append(_arrow(247, 250, 247, 280, sw=1.5, color=BLUE))
    o.append(_column(230, 280, 34, 70, "", r=6))
    o.append(_txt(247, 272, esc("Methanator"), 7.4,
                  color=INK, weight="600"))
    o.append(_line(247, 350, 247, 380, sw=1.5, color=BLUE))
    o.append(_arrow(247, 380, 330, 380, sw=1.5, color=BLUE))
    o.append(_column(330, 350, 36, 60, "K.O.", size=7.2, r=6))
    o.append(_arrow(366, 380, 400, 380, sw=1.5, color=BLUE))
    o.append(_rect(400, 362, 60, 36, fill="#eef3fb", sw=1.1))
    o.append(_txt(430, 384, esc("Compr."), 7.6, color=INK, weight="600"))
    o.append(_arrow(460, 380, 520, 380, sw=1.5, color=BLUE))

    o.append(_column(520, 250, 64, 180, "Converter", size=8.0))
    for yy in (280, 320, 360):
        o.append(_line(560, yy, 596, yy, sw=1.2, color=GREEN))
        o.append(_valve(584, yy, color=GREEN))
    o.append(_txt(600, 268, esc("Quench"), 7.4, color=GREEN))
    o.append(_line(552, 430, 552, 460, sw=1.5))
    o.append(_arrow(552, 460, 656, 460, sw=1.5))
    o.append(_txt(604, 452, esc("Ammonia product"), 7.8,
                  color=INK, weight="600"))
    o.append(_line(584, 440, 620, 440, sw=1.5, color=GREY))
    o.append(_line(620, 440, 620, 490, sw=1.5, color=GREY))
    o.append(_arrow(620, 490, 300, 490, sw=1.5, color=GREY))
    o.append(_valve(410, 490, color=GREY))
    o.append(_txt(500, 482, esc("Purge"), 7.6, color=GREY))

    o.append(_ctl(596, 330, 76, 50, "Converter temp.\ncontrol", size=7.0))
    o.append(_ctl(20, 168, 126, 46,
                  "Throughput\nmaximization control", hi=True, size=7.2))
    o.append(_sig(120, 168, 120, 144))
    o.append(_ctl(160, 168, 126, 46,
                  "Steam-to-\nhydrocarbon control", hi=True, size=7.2))
    o.append(_sig(220, 168, 120, 112))
    o.append(_ctl(300, 168, 126, 46, "Reformer firing\ncontrol", size=7.2))
    o.append(_sig(363, 168, 300, 142))
    o.append(_ctl(440, 168, 126, 46,
                  "Hydrogen-to-\nnitrogen control", hi=True, size=7.2))
    o.append(_sig(503, 168, 395, 162))
    o.append(_ctl(20, 230, 90, 44, "Lean amine\nflow control", size=7.0))
    o.append(_sig(90, 252, 120, 252))
    o.append(_ctl(20, 400, 110, 44, "Amine regen.\ncontrol", size=7.0))
    o.append(_sig(130, 422, 178, 380))
    o.append(_ctl(250, 440, 120, 40, "Purge and inerts\ncontrol", size=7.0))
    o.append(_sig(310, 440, 410, 488))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Ammonia plant flowsheet with primary and secondary reformers, "
                "shift converters, amine unit and synthesis converter"))
    return _fig(
        s,
        "Hình 2.5 · Sơ đồ điều khiển tiên tiến đơn giản hóa của nhà máy ammonia: reformer sơ cấp và thứ cấp, các tháp chuyển hóa shift, cụm amine loại CO₂, máy nén và tháp tổng hợp converter. Các vòng được làm nổi bật gồm điều khiển tỷ lệ hydro trên nitơ, tỷ lệ hơi trên hydrocarbon, tối đa hóa thông lượng, cân bằng nhiệt độ cuộn reformer, xả khí và loại trơ, cùng dòng ammonia sản phẩm. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 2.5 · Simplified advanced-control diagram of an ammonia plant: primary and secondary reformers, shift converters, the amine CO₂ removal unit, compressors and the synthesis converter. Highlighted loops include hydrogen-to-nitrogen ratio, steam-to-hydrocarbon ratio, throughput maximization, reformer coil temperature balancing, purge and inerts handling, and the ammonia product stream. This is a simplified vector redrawing.",
        "Sơ đồ nhà máy ammonia với reformer sơ cấp và thứ cấp, tháp shift, cụm amine, tháp tổng hợp, điều khiển H₂/N₂, hơi trên hydrocarbon, xả khí và ammonia sản phẩm.",
        "Ammonia plant flowsheet with primary and secondary reformers, shift converters, amine unit, synthesis converter, H2/N2 and steam/hydrocarbon control, purge and ammonia product")
