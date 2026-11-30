# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 2, Analytical Instrumentation (PDF pp. 29-38).

The five printed figures are product photographs or equipment views; each is
represented by a simplified functional vector retaining source labels and
credits. Every callable returns the standard five-tuple via vfig._fig().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, _circle, _defs, _ellipse, _fig,
                  _line, _path, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


def _aria(vi, en):
    return vi + " — " + en


def _arrow(x1, y1, x2, y2, sw=1.2, color=INK, dash=""):
    from vfig import _arrow as _a
    return _a(x1, y1, x2, y2, sw=sw, color=color, dash=dash)


@_reg
def fig_f201():
    """Figure 2-1 · Example of a boxed sampling system."""
    o = [_defs()]
    o.append(_rect(118, 18, 444, 284, fill="#f7f9fa", sw=1.6))
    o.append(_rect(134, 34, 412, 252, fill="#ffffff", sw=1.0))
    # Process sample inlet and fast loop.
    o.append(_arrow(40, 62, 134, 62, color=BLUE, sw=1.5))
    o.append(_txt(40, 50, "Sample in", 8.0, anchor="start", color=BLUE))
    o.append(_line(134, 62, 206, 62, sw=1.3, color=BLUE))
    o.append(_line(206, 62, 206, 96, sw=1.3, color=BLUE))
    # Two filter/regulator columns.
    for x, lab in ((206, "Filter"), (310, "Filter")):
        o.append(_rect(x - 20, 96, 40, 58, fill="#eaf1f5", sw=1.2))
        o.append(_line(x, 96, x, 154, sw=1.0, color=GREY, dash="3 3"))
        o.append(_txt(x, 128, lab, 7.4))
    o.append(_line(206, 96, 310, 96, sw=1.3, color=BLUE))
    # Fine filters and flow controllers.
    for x in (206, 310):
        o.append(_rect(x - 15, 168, 30, 38, fill="#eef3fb", sw=1.2))
        o.append(_circle(x, 187, 7, fill="#ffffff", sw=1.0))
        o.append(_txt(x, 188, "FC", 6.4))
    o.append(_line(206, 154, 206, 168, sw=1.2, color=BLUE))
    o.append(_line(310, 154, 310, 168, sw=1.2, color=BLUE))
    o.append(_txt(258, 160, "Flow controllers", 7.2, anchor="middle", color=BLUE))
    # Valves and analyzers.
    for x in (206, 310):
        o.append(_path("M%d,206 l-12,20 l24,0 Z" % x, fill="#f6e6c8", sw=1.1))
        o.append(_line(x, 226, x, 246, sw=1.2, color=BLUE))
        o.append(_rect(x - 34, 246, 68, 30, fill="#e6eef4", sw=1.2))
        o.append(_txt(x, 264, "Analyzer", 7.8))
    o.append(_txt(258, 238, "Valves", 7.2, anchor="middle"))
    # Sample returns and slow loop.
    o.append(_path("M172,276 L172,292 L508,292 L508,276", sw=1.2, color=GREEN))
    o.append(_arrow(508, 276, 560, 276, color=GREEN, sw=1.4))
    o.append(_txt(560, 266, "Sample return", 8.0, anchor="end", color=GREEN))
    o.append(_path("M134,110 L166,110 L166,244 L172,244", sw=0.9, dash="4 3", color=GREY))
    o.append(_txt(150, 208, "Fast loop", 7.0, anchor="end", color=GREY))
    o.append(_txt(340, 322, "Simplified vector — source courtesy: Technical Automation Service Corp. (TASC)",
                  7.2, color=GREY))
    return _fig(
        svg(680, 340, "".join(o), esc(_aria(
            "Hộp điều hòa mẫu có bộ lọc, bộ điều khiển lưu lượng, van và hai máy phân tích, với đường mẫu vào và mẫu hồi",
            "Boxed sample conditioning system with filters, flow controllers, valves and two analyzers, with sample inlet and return"))),
        "Hình 2-1 · Bản vẽ lại dạng vector của hộp điều hòa mẫu điển hình: mẫu quy trình đi qua bộ lọc, bộ điều khiển lưu lượng và van trước khi tới máy phân tích, rồi được hồi lưu (nguồn: Technical Automation Service Corp. [TASC]).",
        "Figure 2-1 · Vector redrawing of a typical boxed sampling system: process sample passes filters, flow controllers and valves before reaching the analyzers and is then returned (courtesy: Technical Automation Service Corp. [TASC]).",
        "Hộp điều hòa mẫu có nhãn Sample in, Filter, Flow controllers, Valves, Analyzer và Sample return",
        "Conditioning cabinet labelled Sample in, Filter, Flow controllers, Valves, Analyzer and Sample return")


@_reg
def fig_f202():
    """Figure 2-2 · Process viscometer installation."""
    o = [_defs()]
    o.append(_rect(150, 46, 380, 240, fill="#f1f5f6", sw=1.6))
    o.append(_path("M150,76 q-14,28 0,56 M530,76 q14,28 0,56", sw=1.2, color=GREY))
    # In-situ probe.
    o.append(_rect(60, 154, 124, 36, fill="#e6eef4", sw=1.2))
    o.append(_rect(184, 144, 22, 56, fill="#c9d7df", sw=1.2))
    o.append(_line(206, 172, 436, 172, sw=4.0, color=INK))
    o.append(_ellipse(436, 172, 10, 22, fill="#ffffff", sw=1.2))
    o.append(_rect(438, 140, 70, 64, fill="#eef3fb", sw=1.2))
    o.append(_txt(100, 176, "Electronics", 7.4))
    o.append(_txt(100, 188, "head", 7.4))
    # Process connection and supports.
    o.append(_line(300, 172, 300, 286, sw=1.4, color=GREY))
    o.append(_path("M276,270 h48 l-10,18 h-28 Z", fill="#f6e6c8", sw=1.1))
    o.append(_line(380, 172, 380, 106, sw=1.2, color=GREY))
    o.append(_circle(380, 106, 8, fill="#ffffff", sw=1.1))
    o.append(_txt(214, 128, "Process vessel", 8.0, anchor="start"))
    o.append(_txt(214, 142, "Minimal conditioning", 7.4, anchor="start", color=BLUE))
    o.append(_txt(214, 224, "In-situ viscometer", 8.0, anchor="start"))
    o.append(_txt(214, 238, "Process connection", 7.4, anchor="start", color=GREY))
    o.append(_txt(340, 318, "Simplified vector — source courtesy: Brookfield Engineering Labs Inc.",
                  7.2, color=GREY))
    return _fig(
        svg(680, 334, "".join(o), esc(_aria(
            "Đo độ nhớt lắp trực tiếp trong bình quy trình với đầu điện tử và kết nối tiến trình, gần như không điều hòa mẫu",
            "Process viscometer mounted directly in a vessel with its electronics head and process connection, requiring almost no sample conditioning"))),
        "Hình 2-2 · Sơ đồ đơn giản hóa máy đo độ nhớt lắp trực tiếp trong quy trình: đầu cảm biến nằm trong bình, đầu điện tử ở ngoài và chỉ cần rất ít điều hòa mẫu (nguồn: Brookfield Engineering Labs Inc.).",
        "Figure 2-2 · Simplified schematic of a process viscometer installed directly in the process: the sensor sits in the vessel, the electronics head remains outside, and very little sample conditioning is needed (courtesy: Brookfield Engineering Labs Inc.).",
        "Máy đo độ nhớt lắp ngang qua thành bình có nhãn Process vessel, In-situ viscometer và Process connection",
        "Viscometer mounted horizontally through a vessel wall with labels Process vessel, In-situ viscometer and Process connection")


@_reg
def fig_f203():
    """Figure 2-3 · An inside view of an analyzer shelter."""
    o = [_defs()]
    # Three sheltered GC cabinets with stacked sections.
    for x, w in ((124, 148), (288, 148), (452, 104)):
        o.append(_rect(x, 34, w, 250, fill="#ffffff", sw=1.3))
        o.append(_rect(x + 8, 44, w - 16, 66, fill="#e6eef4", sw=1.1))
        o.append(_rect(x + 8, 118, w - 16, 50, fill="#f6e6c8", sw=1.1))
        o.append(_rect(x + 8, 176, w - 16, 98, fill="#eaf1f5", sw=1.1))
        o.append(_rect(x + 18, 56, w - 36, 22, fill="#ffffff", sw=0.9))
        for k in range(4):
            o.append(_circle(x + 24 + k * 24, 140, 5, fill="#ffffff", sw=0.9))
        for k in range(3):
            o.append(_line(x + 24, 196 + k * 22, x + w - 24, 196 + k * 22,
                           sw=0.9, color=GREY))
    # Section callouts for the first cabinet.
    o.append(_txt(340, 60, "Microprocessor and complex electronics", 7.6, anchor="start"))
    o.append(_line(272, 72, 340, 72, sw=0.9, color=GREY))
    o.append(_txt(340, 138, "Utility gas control section", 7.6, anchor="start"))
    o.append(_line(272, 142, 340, 142, sw=0.9, color=GREY))
    o.append(_txt(340, 228, "Thermostatically controlled separation oven", 7.6, anchor="start"))
    o.append(_line(272, 222, 340, 222, sw=0.9, color=GREY))
    o.append(_txt(340, 252, "Columns · valves · detectors", 7.2, anchor="start", color=BLUE))
    o.append(_txt(340, 318, "Simplified vector — source courtesy: ABB Process Analytics",
                  7.2, color=GREY))
    return _fig(
        svg(680, 334, "".join(o), esc(_aria(
            "Bên trong nhà che máy phân tích có ba tủ khí sắc ký với phần điện tử trên, phần điều khiển khí giữa và lò tách dưới",
            "Inside an analyzer shelter with three gas chromatographs: electronics on top, utility gas control in the middle and separation ovens below"))),
        "Hình 2-3 · Bên trong nhà che máy phân tích: ba tủ GC gồm phần vi xử lý và điện tử ở trên, phần điều khiển khí tiện ích ở giữa và lò tách được điều hòa nhiệt độ chứa cột, van cùng đầu dò ở dưới (nguồn: ABB Process Analytics).",
        "Figure 2-3 · Inside an analyzer shelter: three GC cabinets with microprocessor and electronics above, utility gas control in the middle, and thermostatically controlled separation ovens holding columns, valves and detectors below (courtesy: ABB Process Analytics).",
        "Ba tủ GC với ba phần xếp chồng có nhãn Microprocessor, Utility gas control và Separation oven",
        "Three GC cabinets with stacked sections labelled Microprocessor, Utility gas control and Separation oven")


@_reg
def fig_f204():
    """Figure 2-4 · An outside view of an analyzer shelter."""
    o = [_defs()]
    o.append(_rect(96, 66, 488, 206, fill="#f2f5f6", sw=1.6))
    o.append(_path("M96,66 L140,38 L584,38 L584,66", fill="#e6eef4", sw=1.3))
    o.append(_line(140, 38, 584, 38, sw=1.2))
    # Door and HVAC unit.
    o.append(_rect(122, 110, 92, 162, fill="#ffffff", sw=1.2))
    o.append(_rect(140, 136, 56, 44, fill="#e6eef4", sw=1.0))
    o.append(_circle(200, 190, 3.2, fill=INK, sw=0.4, color=INK))
    o.append(_rect(150, 220, 48, 44, fill="#dfe5e8", sw=1.1))
    for y in (230, 240, 250):
        o.append(_line(156, y, 192, y, sw=0.8, color=GREY))
    # Canopy and conditioning cabinets.
    o.append(_path("M240,92 L564,92 L600,108 L240,108 Z", fill="#e6eef4", sw=1.2))
    for x in (256, 356, 456):
        o.append(_rect(x, 118, 80, 124, fill="#dfe5e8", sw=1.2))
        o.append(_rect(x + 10, 132, 60, 40, fill="#ffffff", sw=1.0))
        o.append(_line(x + 10, 190, x + 70, 190, sw=0.9, color=GREY))
        o.append(_circle(x + 40, 214, 10, fill="#ffffff", sw=1.0))
    o.append(_txt(174, 96, "Door", 7.8))
    o.append(_txt(174, 280, "Heating and", 7.4, anchor="middle"))
    o.append(_txt(174, 291, "ventilation unit", 7.4, anchor="middle"))
    o.append(_txt(420, 126, "Sample conditioning cabinets", 7.8, anchor="middle"))
    o.append(_txt(420, 258, "Canopy", 7.8, anchor="middle"))
    o.append(_txt(340, 316, "Simplified vector — source courtesy: Technical Automation Service Corp. (TASC)",
                  7.2, color=GREY))
    return _fig(
        svg(680, 330, "".join(o), esc(_aria(
            "Bên ngoài nhà che máy phân tích có cửa, thiết bị sưởi thông gió, mái che và các tủ điều hòa mẫu gắn trên tường",
            "Outside an analyzer shelter with a door, heating and ventilation unit, canopy and sample conditioning cabinets mounted on the wall"))),
        "Hình 2-4 · Bên ngoài nhà che máy phân tích được điều hòa môi trường: thiết bị sưởi và thông gió gần cửa, các tủ điều hòa mẫu gắn dưới mái che (nguồn: Technical Automation Service Corp. [TASC]).",
        "Figure 2-4 · Outside an environmentally controlled analyzer shelter: the heating and ventilation unit sits near the door and sample conditioning cabinets are mounted under the canopy (courtesy: Technical Automation Service Corp. [TASC]).",
        "Nhà che có nhãn Door, Heating and ventilation unit, Sample conditioning cabinets và Canopy",
        "Shelter labelled Door, Heating and ventilation unit, Sample conditioning cabinets and Canopy")


@_reg
def fig_f205():
    """Figure 2-5 · Example of a process GC oven."""
    o = [_defs()]
    o.append(_rect(268, 22, 144, 248, fill="#f2f5f6", sw=1.6))
    o.append(_rect(278, 32, 124, 228, fill="#ffffff", sw=1.0))
    # Internal columns, valves and detectors.
    for x in (308, 326, 344, 362):
        o.append(_path("M%d,70 q-10,50 0,100 q10,50 0,72" % x, sw=1.1, color=GREEN))
    o.append(_rect(292, 92, 18, 22, fill="#e6eef4", sw=1.0))
    o.append(_rect(370, 112, 18, 22, fill="#e6eef4", sw=1.0))
    o.append(_circle(340, 196, 16, fill="#eef3fb", sw=1.2))
    o.append(_circle(316, 176, 8, fill="#f6e6c8", sw=1.0))
    o.append(_rect(294, 154, 16, 26, fill="#dfe5e8", sw=1.0))
    o.append(_rect(362, 152, 16, 26, fill="#dfe5e8", sw=1.0))
    # Callouts on the left.
    o.append(_txt(30, 84, "FID Detector", 7.8, anchor="start"))
    o.append(_arrow(150, 80, 292, 100, color=INK, sw=1.0))
    o.append(_txt(30, 132, "Oven Air", 7.8, anchor="start"))
    o.append(_txt(30, 144, "Bath Heater", 7.8, anchor="start"))
    o.append(_arrow(150, 138, 292, 166, color=INK, sw=1.0))
    o.append(_txt(30, 222, "TCD Detector", 7.8, anchor="start"))
    o.append(_arrow(150, 218, 314, 176, color=INK, sw=1.0))
    # Callouts on the right.
    o.append(_txt(450, 96, "Multiple CP", 7.8, anchor="start"))
    o.append(_txt(450, 108, "Column Switching", 7.8, anchor="start"))
    o.append(_txt(450, 120, "valves", 7.8, anchor="start"))
    o.append(_arrow(446, 108, 378, 122, color=INK, sw=1.0))
    o.append(_txt(450, 196, "Multiple", 7.8, anchor="start"))
    o.append(_txt(450, 208, "Analytical", 7.8, anchor="start"))
    o.append(_txt(450, 220, "Columns", 7.8, anchor="start"))
    o.append(_arrow(446, 206, 360, 196, color=INK, sw=1.0))
    o.append(_txt(340, 310, "Simplified vector — source courtesy: ABB Process Analytics",
                  7.2, color=GREY))
    return _fig(
        svg(680, 326, "".join(o), esc(_aria(
            "Lò sắc ký khí có đầu dò FID và TCD, bộ gia nhiệt không khí, nhiều van chuyển mạch cột và nhiều cột phân tích",
            "Gas chromatograph oven with FID and TCD detectors, oven air bath heater, multiple column switching valves and multiple analytical columns"))),
        "Hình 2-5 · Lò GC được vẽ lại dạng vector với các nhãn gốc: FID Detector, Oven Air Bath Heater, TCD Detector, Multiple CP Column Switching valves và Multiple Analytical Columns (nguồn: ABB Process Analytics).",
        "Figure 2-5 · Vector redrawing of a process GC oven with the printed labels: FID Detector, Oven Air Bath Heater, TCD Detector, Multiple CP Column Switching valves and Multiple Analytical Columns (courtesy: ABB Process Analytics).",
        "Lò GC có nhãn FID Detector, Oven Air Bath Heater, TCD Detector, Multiple CP Column Switching valves và Multiple Analytical Columns",
        "GC oven labelled FID Detector, Oven Air Bath Heater, TCD Detector, Multiple CP Column Switching valves and Multiple Analytical Columns")


__all__ = ["FIGS"] + sorted(FIGS)
