# -*- coding: utf-8 -*-
"""Vector figures 29-1 to 29-6 for ABOK Unit 29, Software.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 365-374 / printed pp. 373-382.  The six printed illustrations are
redrawn as clean SVG vector art with bilingual VI/EN labels; no raster
images are embedded.  Every callable returns the standard five-tuple
through ``vfig._fig()``.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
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
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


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


def _win(x, y, w, h, title, fs=6.3):
    """Blue Windows title bar over a beige client area."""
    return (_rect(x, y, w, h, "#ece9d8", 1.0)
            + _rect(x, y, w, 14, "#0a5acd", 0.6)
            + T(x + w / 2.0, y + 10, title, fs, color="#ffffff", weight="600")
            + T(x + w - 8, y + 10, "X", 6.0, color="#ffffff", weight="600"))


def _tabs(x, y, labels, widths, fs=5.8):
    """Row of selected and unselected tab strips."""
    o = []
    cx = x
    for i, lab in enumerate(labels):
        w = widths[i] if widths else max(26, int(0.56 * fs * len(lab)) + 10)
        o.append(_rect(cx, y - 7, w, 12,
                       "#ffffff" if i == 0 else "#dedbd0", 0.7))
        o.append(T(cx + w / 2.0, y + 1, lab, fs,
                   weight="600" if i == 0 else ""))
        cx += w + 2
    return "".join(o)


def _check(x, y, lab, fs=5.6):
    """Small checkbox with a label to its right."""
    return (_rect(x, y - 5, 6, 6, "#ffffff", 0.7)
            + T(x + 9, y, lab, fs, anchor="start"))


def _btn(x, y, w, lab, fs=5.6, h=12):
    """Beige push button with a centred label."""
    return (_rect(x, y, w, h, "#dedbd0", 0.8)
            + T(x + w / 2.0, y + h / 2.0 + 2, lab, fs))


def _vtext(x, y, s, step=7.4, size=6.0, color=INK, weight=""):
    """Vertical strip lettering, one glyph per line (no rotation needed)."""
    return "".join(T(x, y + i * step, ch, size, color=color, weight=weight)
                   for i, ch in enumerate(s))


def _legend(y, vi, en):
    return BL(340, y, vi, en, 5.8, 10)


# ------------------------------------------------------------------ 29-1
@_reg
def fig_f291():
    tag = "f291"
    o = [_defs_u(tag)]

    # Device sources and the OPC Data Access strip.
    for y, lab, fill in ((104, "Other Bus", "#3b6fb8"),
                         (148, "Modbus", "#f2d024"),
                         (192, "Fieldbus", "#c9a2e8")):
        o.append(_rect(24, y, 52, 26, fill, 0.9))
        for i, ln in enumerate(lab.split()):
            o.append(T(50, y + 12 + i * 8, ln, 5.8, weight="600"))
    o.append(_rect(88, 100, 24, 122, "#10a89a", 0.9))
    o.append(_vtext(100, 110, "OPC Data Access", 7.4, 5.9, "#ffffff"))
    for cy in (117, 161, 205):
        o.append(_arrow(76, cy, 88, cy, sw=1.0, head=tag + "_a6"))

    # Capture and generator applications.
    for y, lab in ((104, "Event Capture"), (148, "Alarm Generator"),
                   (192, "Alarm Capture")):
        o.append(_rect(124, y, 60, 26, "#dff0c8", 0.9))
        for i, ln in enumerate(lab.split()):
            o.append(T(154, y + 12 + i * 8, ln, 5.8))
    for cy in (117, 161, 205):
        o.append(_arrow(112, cy, 124, cy, sw=1.0, head=tag + "_a6"))
        o.append(_arrow(184, cy, 196, cy, sw=1.0, head=tag + "_a6"))
    o.append(_rect(196, 100, 24, 122, "#18a0a0", 0.9))
    o.append(_vtext(208, 110, "OPC Alarm/Event", 7.4, 5.8, "#ffffff"))

    # Client viewers above the plant information store.
    o.append(_rect(310, 44, 152, 44, "#ffe966", 0.9))
    o.append(T(386, 56, "Graphics Display", 6.8, weight="600"))
    o.append(_rect(318, 62, 66, 22, "#dff0c8", 0.8))
    o.append(T(351, 76, "Alarm Summary", 5.4))
    o.append(_rect(388, 62, 66, 22, "#dff0c8", 0.8))
    o.append(T(421, 76, "Trend Chart", 5.4))
    for x, lab, fill in ((472, "Asset Viewer", "#ffe966"),
                         (540, "Report Viewer", "#f0a8c8")):
        o.append(_rect(x, 44, 60, 44, fill, 0.9))
        for i, ln in enumerate(lab.split()):
            o.append(T(x + 30, 60 + i * 8, ln, 5.8, weight="600"))
    o.append(_arrow(220, 117, 308, 74, sw=1.0, head=tag + "_a6"))
    o.append(_arrow(220, 161, 308, 208, sw=1.0, head=tag + "_a6"))

    # Plant Information container.
    o.append(_rect(300, 150, 300, 150, "#dff7f5", 1.0))
    o.append(_rect(350, 160, 90, 22, "#8fd6a8", 0.9))
    o.append(T(395, 174, "OPC Historical", 6.0, weight="600"))
    servers = ((310, 196, "#dff0c8", "Alarm Logger"),
               (378, 196, "#a8c8e8", "Trend Server"),
               (472, 196, "#ffe966", "Asset Server"),
               (540, 196, "#f0a8c8", "Report Server"))
    for x, y, fill, lab in servers:
        o.append(_rect(x, y, 60 if x != 378 else 68, 28, fill, 0.9))
        for i, ln in enumerate(lab.split()):
            o.append(T(x + (34 if x == 378 else 30), 208 + i * 8, ln, 5.6))
    o.append(_rect(310, 238, 290, 16, "#8fd6a8", 0.9))
    o.append(T(455, 249, "ADO/OLE_DB", 6.2, weight="600"))
    for cx in (339, 412, 502, 570):
        o.append(_arrow(cx, 224, cx, 238, sw=0.9, head=tag + "_a6"))
        o.append(_arrow(cx, 254, cx, 262, sw=0.9, head=tag + "_a6"))
    o.append(_rect(340, 262, 220, 22, "#f5c98a", 0.9))
    o.append(_ellipse(450, 262, 110, 5, fill="#f5c98a", sw=0.9))
    o.append(_ellipse(450, 284, 110, 5, fill="#f5c98a", sw=0.9))
    o.append(T(450, 277, "SQL", 7.0, weight="600"))
    o.append(T(450, 294, "Plant Information", 6.2, weight="600"))

    # HTML links from the servers to their viewers.
    for x in (500, 570):
        o.append(_arrow(x - 2, 88, x - 2, 196, sw=0.9, color=BLUE,
                        head=tag + "_a6"))
        o.append(_arrow(x + 2, 196, x + 2, 88, sw=0.9, color=BLUE,
                        head=tag + "_a6"))
    o.append(T(516, 140, "HTML", 5.6, anchor="start", color=BLUE))
    o.append(T(584, 140, "HTML", 5.6, anchor="start", color=BLUE))

    o.append(_legend(316, "Kiến trúc thông tin mở gồm nhiều công nghệ phần mềm",
                     "An open information architecture built from many software technologies"))
    return _finish(
        336, o,
        "Hình 29-1: Nhiều công nghệ phần mềm tạo nên kiến trúc thông tin mở",
        "Figure 29-1: Multiple Software Technologies Make Up an Open Information Architecture",
        "Ba nguồn Other Bus, Modbus và Fieldbus đi qua dải dọc OPC Data Access tới "
        "Event Capture, Alarm Generator và Alarm Capture, rồi qua dải OPC Alarm/Event "
        "đến Graphics Display gồm Alarm Summary và Trend Chart. Asset Viewer và Report "
        "Viewer nối bằng HTML với Asset Server và Report Server bên trong khung Plant "
        "Information; khung này còn có OPC Historical, Alarm Logger, Trend Server, "
        "thanh ADO/OLE_DB và hình trụ SQL",
        "Three sources Other Bus, Modbus and Fieldbus pass through a vertical OPC Data "
        "Access strip to Event Capture, Alarm Generator and Alarm Capture, then through "
        "an OPC Alarm/Event strip to a Graphics Display holding Alarm Summary and Trend "
        "Chart. Asset Viewer and Report Viewer link by HTML to Asset Server and Report "
        "Server inside the Plant Information box, which also contains OPC Historical, "
        "Alarm Logger, Trend Server, an ADO/OLE_DB bar and a SQL cylinder")


# ------------------------------------------------------------------ 29-2
@_reg
def fig_f292():
    tag = "f292"
    o = [_defs_u(tag)]
    o.append(T(340, 18, "Clients", 8.0, weight="600"))
    o.append(T(340, 28, "Ứng dụng khách", 5.2, color=GREY))

    clients = ("Engineering", "Maintenance", "Operation", "Auto Tuning",
               "Report", "Advanced Control", "Plant Information", "Batch", "SPC")
    for i, lab in enumerate(clients):
        x = 23 + i * 71
        o.append(_rect(x, 40, 66, 28, "#ffe500", 0.9))
        parts = lab.split()
        if len(parts) == 1:
            o.append(T(x + 33, 58, lab, 5.6, weight="600"))
        elif lab == "Plant Information":
            o.append(T(x + 33, 53, "Plant", 5.6, weight="600"))
            o.append(T(x + 33, 61, "Information", 5.6, weight="600"))
        else:
            o.append(T(x + 33, 53, parts[0], 5.6, weight="600"))
            o.append(T(x + 33, 61, parts[1], 5.6, weight="600"))
        o.append(_line(x + 33, 68, x + 33, 76, sw=0.8, color="#555555"))

    o.append(_rect(20, 76, 640, 20, "#2f5fd0", 0.9))
    o.append(T(340, 90, "OPC “software backplane”", 7.0,
               color="#ffffff", weight="600"))

    servers = ("Controls", "Shutdown System", "Legacy DCS", "Legacy PLC",
               "Turbines " + AMP + " Compressors", "Any Modbus",
               "Other Protocol", "Other Equipment")
    for i, lab in enumerate(servers):
        x = 15 + i * 82
        o.append(_rect(x, 104, 76, 30, "#5fd217", 0.9))
        parts = lab.split()
        if len(parts) == 1:
            o.append(T(x + 38, 122, lab, 5.6, weight="600"))
        elif lab.startswith("Turbines"):
            o.append(T(x + 38, 117, "Turbines " + AMP, 5.4, weight="600"))
            o.append(T(x + 38, 125, "Compressors", 5.4, weight="600"))
        else:
            o.append(T(x + 38, 117, parts[0], 5.6, weight="600"))
            o.append(T(x + 38, 125, parts[1], 5.6, weight="600"))
        o.append(_line(x + 38, 96, x + 38, 104, sw=0.8, color="#555555"))

    o.append(T(340, 148, "Servers", 8.0, weight="600"))
    o.append(T(340, 158, "Máy chủ", 5.2, color=GREY))
    o.append(_legend(176, "Kiến trúc phần mềm tự động hóa mở",
                     "Open process automation system software architecture"))
    return _finish(
        198, o,
        "Hình 29-2: Kiến trúc phần mềm hệ thống tự động hóa mở",
        "Figure 29-2: Open Process Automation System Software Architecture",
        "Hàng Clients gồm Engineering, Maintenance, Operation, Auto Tuning, Report, "
        "Advanced Control, Plant Information, Batch, SPC nối qua thanh màu xanh "
        "OPC “software backplane” tới hàng Servers gồm Controls, Shutdown System, "
        "Legacy DCS, Legacy PLC, Turbines " + AMP + " Compressors, Any Modbus, Other "
        "Protocol và Other Equipment",
        "A Clients row with Engineering, Maintenance, Operation, Auto Tuning, Report, "
        "Advanced Control, Plant Information, Batch and SPC connects through the blue "
        "OPC “software backplane” bar to a Servers row with Controls, Shutdown System, "
        "Legacy DCS, Legacy PLC, Turbines " + AMP + " Compressors, Any Modbus, Other "
        "Protocol and Other Equipment")


# ------------------------------------------------------------------ 29-3
@_reg
def fig_f293():
    tag = "f293"
    o = [_defs_u(tag)]
    o.append(_win(20, 12, 640, 340, "NP_modbus.mdb - Modbus OPC Configurator", 6.4))
    o.append(T(30, 36, "File   Edit   View   Go   Tools   Help", 5.4, anchor="start"))
    for row in (42, 54):
        for i in range(20):
            o.append(_rect(28 + i * 15, row, 12, 9, "#e8e8e8", 0.4))

    o.append(_rect(28, 66, 198, 262, "#fbfbf5", 0.8))
    o.append(T(34, 76, "Address Space", 6.2, anchor="start", weight="600"))
    tree = ((0, "OPC1"), (1, "Ch1"), (2, "FIC_101"), (2, "FIC_102"),
            (2, "FIC_301"), (2, "LIC_301"), (2, "GASP"), (3, "LAI_300"),
            (3, "LAI_301"), (3, "LAL_300"), (3, "LAL_301"), (3, "PIT_300"),
            (1, "RST"), (1, "SP"), (1, "X"), (0, "Tanks"), (1, "Tank1"),
            (2, "TT_100"), (2, "TT_300"), (2, "CVP"), (0, "Devices"))
    for i, (depth, lab) in enumerate(tree):
        yy = 88 + i * 10
        o.append(_rect(36 + depth * 10, yy - 4.5, 6, 6, "#ffffff", 0.5))
        o.append(T(46 + depth * 10, yy, lab, 5.4, anchor="start"))

    o.append(_rect(234, 66, 414, 262, "#ece9d8", 0.8))
    o.append(_tabs(240, 78, ("Name", "PV"), (56, 56), 5.6))
    o.append(T(242, 92, "Name:", 5.4, anchor="start"))
    o.append(_rect(286, 86, 120, 10, "#ffffff", 0.7))
    o.append(T(290, 94, "TT_300", 5.4, anchor="start"))
    o.append(T(242, 106, "Description:", 5.4, anchor="start"))
    o.append(_rect(300, 100, 120, 10, "#ffffff", 0.7))
    o.append(T(304, 108, "TT 300", 5.4, anchor="start"))
    o.append(T(420, 92, "Simulation:", 5.4, anchor="start"))
    o.append(_rect(486, 86, 110, 10, "#ffffff", 0.7))
    o.append(T(490, 94, "Not Assigned", 5.2, anchor="start"))
    o.append(_btn(600, 86, 44, "Simulate", 5.2, 10))
    o.append(T(420, 106, "Manual Value:", 5.4, anchor="start"))
    o.append(_rect(486, 100, 110, 10, "#ffffff", 0.7))
    o.append(_check(600, 106, "Value", 5.2))

    o.append(T(242, 122, "Location type:", 5.6, anchor="start", weight="600"))
    o.append(_rect(240, 128, 406, 52, "#f4f2e8", 0.7))
    o.append(_check(246, 140, "DDE / OPC Bit (w)", 5.2))
    o.append(_check(390, 140, "Vector OPC Bit (w)", 5.2))
    o.append(_check(246, 152, "Modbus Holding register (word, ∈)", 5.2))
    o.append(_check(246, 164, "DINT", 5.2))
    o.append(_check(300, 164, "INT", 5.2))
    o.append(_check(350, 164, "REAL", 5.2))
    o.append(_check(410, 164, "STRING", 5.2))

    o.append(T(242, 190, "Starting address:", 5.4, anchor="start"))
    o.append(_rect(336, 184, 40, 10, "#ffffff", 0.7))
    o.append(T(356, 192, "8", 5.4))
    o.append(T(242, 204, "Data length in bytes:", 5.4, anchor="start"))
    o.append(_rect(366, 198, 32, 10, "#ffffff", 0.7))
    o.append(T(382, 206, "10", 5.4))
    o.append(T(242, 218, "Number of elements:", 5.4, anchor="start"))
    o.append(_rect(366, 212, 32, 10, "#ffffff", 0.7))
    o.append(T(382, 220, "1", 5.4))
    o.append(_check(424, 190, "Use LCONVERSION", 5.2))
    o.append(T(424, 204, "Name:", 5.4, anchor="start"))
    o.append(_rect(470, 198, 140, 10, "#ffffff", 0.7))
    o.append(T(474, 206, "LCT10_counts", 5.2, anchor="start"))

    o.append(_rect(240, 226, 406, 28, "#f4f2e8", 0.7))
    o.append(T(246, 236, "General Name", 5.4, anchor="start", weight="600"))
    o.append(T(246, 248, "Name: LCT10_counts", 5.2, anchor="start"))
    o.append(T(242, 264, "Line Alarm:", 5.2, anchor="start"))
    o.append(_rect(300, 258, 110, 10, "#ffffff", 0.7))
    o.append(T(304, 266, "Not Assigned", 5.0, anchor="start", color=GREY))
    o.append(T(420, 264, "Digital Alarm:", 5.2, anchor="start"))
    o.append(_rect(490, 258, 110, 10, "#ffffff", 0.7))
    o.append(T(494, 266, "Not Assigned", 5.0, anchor="start", color=GREY))
    o.append(_btn(246, 298, 54, "Save", 5.4))
    o.append(_btn(306, 298, 54, "Sheet", 5.4))
    o.append(_btn(366, 298, 60, "Add New", 5.4))
    o.append(_btn(440, 298, 110, "Additional properties...", 5.0))
    o.append(_rect(28, 340, 634, 10, "#d8d8d8", 0.6))
    o.append(T(32, 347, "Ready", 5.2, anchor="start"))

    o.append(_legend(362, "Cấu hình thủ công máy chủ OPC Modbus dùng",
                     "Generic Modbus OPC server configured by hand"))
    return _finish(
        384, o,
        "Hình 29-3: Máy chủ OPC Modbus dùng cấu hình thủ công "
        "(Screenshot: ICONICS Modbus OPC server)",
        "Figure 29-3: Manually Configured Generic Modbus OPC Server "
        "(Screenshot: ICONICS Modbus OPC server)",
        "Cửa sổ ICONICS Modbus OPC Configurator có cây Address Space với OPC1, Ch1, "
        "FIC_101, FIC_102, FIC_301, LIC_301, GASP, LAI_300, LAI_301, LAL_300, LAL_301, "
        "PIT_300, RST, SP, X, Tanks, Tank1, TT_100, TT_300, CVP, Devices. Bên phải là "
        "Name TT_300, Description TT 300, Simulation Not Assigned, Location type "
        "Modbus Holding register (word, ∈) với DINT, INT, REAL, STRING, Starting address "
        "8, Data length in bytes 10, Number of elements 1, General Name LCT10_counts, "
        "Line Alarm và Digital Alarm Not Assigned cùng các nút Save, Sheet, Add New, "
        "Additional properties",
        "The ICONICS Modbus OPC Configurator window has an Address Space tree with "
        "OPC1, Ch1, FIC_101, FIC_102, FIC_301, LIC_301, GASP, LAI_300, LAI_301, LAL_300, "
        "LAL_301, PIT_300, RST, SP, X, Tanks, Tank1, TT_100, TT_300, CVP and Devices. "
        "The right pane shows Name TT_300, Description TT 300, Simulation Not Assigned, "
        "Location type Modbus Holding register (word, ∈) with DINT, INT, REAL and STRING, "
        "Starting address 8, Data length in bytes 10, Number of elements 1, General Name "
        "LCT10_counts, Line Alarm and Digital Alarm Not Assigned, and Save, Sheet, Add "
        "New and Additional properties buttons")


# ------------------------------------------------------------------ 29-4
@_reg
def fig_f294():
    tag = "f294"
    o = [_defs_u(tag)]
    o.append(_win(20, 12, 640, 292, "Untitled - SMAR OPC DataSpy", 6.4))
    o.append(T(30, 36, "File   Edit   View   Options   Help", 5.4, anchor="start"))
    for row in (42, 54):
        for i in range(18):
            o.append(_rect(28 + i * 15, row, 12, 9, "#e2e2e2", 0.4))

    o.append(_rect(28, 66, 208, 176, "#fbfbf5", 0.8))
    o.append(T(34, 76, "OPC Items", 6.2, anchor="start", weight="600"))
    tree = ((0, "My Computer"), (1, "OPC-DA Access"),
            (2, "ICONICS/Alarms" + AMP + "Events"), (2, "ICONICS/Modbus"),
            (2, "ICONICS/OPC"), (2, "OPC Alarm " + AMP + " Event"),
            (1, "Network Neighborhood"), (2, "Internet"), (2, "OPC Matrix"),
            (1, "Smar DiffServer.0"), (1, "Smar OPC Server"),
            (2, "Console Monitor"))
    for i, (depth, lab) in enumerate(tree):
        yy = 88 + i * 10
        o.append(_rect(36 + depth * 10, yy - 4.5, 6, 6, "#ffffff", 0.5))
        o.append(T(46 + depth * 10, yy, lab, 5.4, anchor="start"))

    o.append(_rect(244, 66, 404, 48, "#ffffff", 0.8))
    heads = ("Name", "Rev", "SvcRate", "Active", "InternalName",
             "Deadband (%)", "Client Handle", "Server Handle")
    widths = (72, 26, 40, 34, 62, 58, 58, 54)
    xs = [244]
    for w in widths:
        xs.append(xs[-1] + w)
    for i, h in enumerate(heads):
        o.append(T(xs[i] + widths[i] / 2.0, 76, h, 4.6, weight="600"))
        o.append(_line(xs[i], 66, xs[i], 114, sw=0.4, color="#dddddd"))
    vals = ("Group02 (100 msec)", "100", "", "Yes", "Group02",
            "0.000000", "2 (0x00000002)", "112d149c (0...")
    for i, v in enumerate(vals):
        if v:
            o.append(T(xs[i] + widths[i] / 2.0, 90, v, 4.6))
    o.append(_line(244, 82, 648, 82, sw=0.4, color="#dddddd"))

    o.append(_tabs(244, 126, ("Server status", "Instances"), (86, 72), 5.6))
    o.append(_rect(244, 134, 404, 88, "#f4f2e8", 0.7))
    left = (("Start time:", "03/29/04 13:15:48.288"),
            ("Last update time:", "03/29/04 13:15:48.288"),
            ("Server state:", "Running"), ("Version:", "3.3.1"),
            ("Vendor Info:", "Smar OPC " + AMP + " Control Server for DFI302"))
    right = (("Current time:", "03/29/04 13:15:48.980"),
             ("Group count:", "0"), ("Band width [%]:", "0"))
    for i, (lab, val) in enumerate(left):
        yy = 148 + i * 14
        o.append(T(252, yy, lab, 5.2, anchor="start"))
        o.append(T(324, yy, val, 5.2, anchor="start"))
    for i, (lab, val) in enumerate(right):
        yy = 148 + i * 14
        o.append(T(474, yy, lab, 5.2, anchor="start"))
        o.append(T(566, yy, val, 5.2, anchor="start"))
    o.append(_btn(580, 192, 56, "Refresh", 5.2, 12))

    o.append(_rect(28, 246, 620, 40, "#ffffff", 0.7))
    logs = (
        "Creating Instance of 'Smar.DIOServer.OPC' failed, OK (0x00000000), done.",
        "Call Server::SetClientSite, OK (0x00000000), done.",
        "OPCServer::AddGroup, OK (0x00000000), The operation completed successfully.",
        "OPCServer::AddItem, OK (0x00000000), The operation completed successfully.")
    for i, ln in enumerate(logs):
        o.append(T(34, 254 + i * 9, ln, 4.8, anchor="start", color="#1f4fa8"))
    o.append(_rect(28, 290, 620, 10, "#d8d8d8", 0.6))
    o.append(T(32, 297, "Ready", 5.2, anchor="start"))

    o.append(_legend(314, "Chẩn đoán máy chủ OPC bằng SMAR OPC DataSpy",
                     "OPC server diagnostics with SMAR OPC DataSpy"))
    return _finish(
        336, o,
        "Hình 29-4: Chẩn đoán máy chủ OPC (Screenshot: SMAR SYSTEM302)",
        "Figure 29-4: OPC Server Diagnostics (Screenshot: SMAR SYSTEM302)",
        "Cửa sổ Untitled - SMAR OPC DataSpy có cây OPC Items với My Computer, "
        "OPC-DA Access, ICONICS/Alarms" + AMP + "Events, ICONICS/Modbus, ICONICS/OPC, "
        "OPC Alarm " + AMP + " Event, Network Neighborhood, Internet, OPC Matrix, "
        "Smar DiffServer.0, Smar OPC Server và Console Monitor. Nhóm Group02 (100 msec) "
        "được chọn; tab Server status ghi Start time và Last update time, Server state "
        "Running, Version 3.3.1, Vendor Info Smar OPC " + AMP + " Control Server for "
        "DFI302, Current time, Group count 0, Band width 0 và nút Refresh. Phía dưới là "
        "bốn dòng nhật ký CreateInstance, SetClientSite, AddGroup, AddItem và thanh Ready",
        "The Untitled - SMAR OPC DataSpy window has an OPC Items tree with My Computer, "
        "OPC-DA Access, ICONICS/Alarms" + AMP + "Events, ICONICS/Modbus, ICONICS/OPC, "
        "OPC Alarm " + AMP + " Event, Network Neighborhood, Internet, OPC Matrix, "
        "Smar DiffServer.0, Smar OPC Server and Console Monitor. Group02 (100 msec) is "
        "selected; the Server status tab lists Start time and Last update time, Server "
        "state Running, Version 3.3.1, Vendor Info Smar OPC " + AMP + " Control Server "
        "for DFI302, Current time, Group count 0, Band width 0 and a Refresh button. Four "
        "log lines for CreateInstance, SetClientSite, AddGroup and AddItem sit above a "
        "Ready status bar")


# ------------------------------------------------------------------ 29-5
@_reg
def fig_f295():
    tag = "f295"
    o = [_defs_u(tag)]

    # Identified process model.
    o.append(_win(20, 14, 300, 152, "ExperTune Process Model", 6.2))
    o.append(T(28, 34, "Options   Help", 5.2, anchor="start"))
    o.append(T(170, 48, "Identified Process Model", 6.2, weight="600"))
    o.append(T(170, 58, "4.5e-6", 6.0, weight="600"))
    o.append(_line(128, 60, 212, 60, sw=0.8))
    o.append(T(170, 70, "1.3 s + 6.1s", 6.0, weight="600"))
    model = (("Dead time", "0.17", "seconds"),
             ("Time constant", "4.7", "seconds"))
    for i, (lab, val, unit) in enumerate(model):
        yy = 84 + i * 11
        o.append(T(28, yy, lab, 5.4, anchor="start"))
        o.append(T(112, yy, val, 5.4, anchor="start", weight="600"))
        o.append(T(148, yy, unit, 5.4, anchor="start"))
    o.append(T(28, 106, "Model type:", 5.4, anchor="start"))
    o.append(_rect(92, 100, 180, 10, "#ffffff", 0.7))
    o.append(T(96, 108, "Integrating + Delay", 5.2, anchor="start"))
    o.append(_btn(110, 114, 140, "Automatically Choose Best", 5.0, 12))
    o.append(_rect(28, 132, 284, 28, "#ffffff", 0.7))
    wave = [(34 + i * 3.5, 146 + 6 * math.sin(i * 0.9)) for i in range(80)]
    o.append(_poly(wave, sw=0.8, color=GREEN))

    # Experiment window.
    o.append(_win(330, 14, 110, 152, "ExperTune Process", 5.4))
    o.append(T(336, 34, "Options   Help", 4.8, anchor="start"))
    for i, lab in enumerate(("Amplitude", "Period", "Model type")):
        o.append(T(336, 50 + i * 12, lab, 5.0, anchor="start"))
    o.append(_rect(336, 88, 98, 62, "#ffffff", 0.7))
    for i in range(3):
        o.append(_line(336, 98 + i * 18, 434, 98 + i * 18,
                       sw=0.4, color="#dddddd"))
    o.append(_path("M340,142 C360,110 380,130 400,100 C414,84 424,104 432,92",
                   sw=1.0, color=RED))

    # Robustness plot.
    o.append(_win(450, 14, 210, 152, "ExperTune Robustness Plot", 5.8))
    o.append(T(456, 34, "Options   Help", 5.0, anchor="start"))
    o.append(T(555, 48, "Robustness Increase = 8.95%", 5.6, weight="600"))
    o.append(_rect(480, 58, 160, 86, "#ffffff", 0.7))
    o.append(_line(496, 138, 636, 138, sw=0.8))
    o.append(_line(496, 64, 496, 138, sw=0.8))
    o.append(_path("M500,66 C520,104 548,122 630,132", sw=1.2, color=RED))
    o.append(_path("M500,82 C524,112 552,126 630,134", sw=1.2, color=BLUE))
    o.append(T(486, 62, "Dead Time (s)", 5.0, anchor="start"))
    o.append(T(634, 151, "Process Gain", 5.0, anchor="end"))
    o.append(T(640, 72, "Current", 4.8, anchor="end", color=RED))
    o.append(T(640, 80, "New", 4.8, anchor="end", color=BLUE))

    # Control loop simulation with tuning panel and two trend charts.
    o.append(_win(20, 176, 640, 154,
                  "ExperTune Control Loop Simulation - Process Variable Value Response",
                  6.0))
    o.append(_rect(28, 194, 156, 128, "#f4f2e8", 0.7))
    for i, (lab, val) in enumerate((("Kc", "1.0"), ("Ti", "3.7"), ("Td", "0.7"))):
        yy = 206 + i * 10
        o.append(T(32, yy, lab, 5.2, anchor="start"))
        o.append(T(72, yy, val, 5.2, anchor="start", weight="600"))
    for i, lab in enumerate(("Load tuning", "Use derivative",
                             "Use Setpoint PV", "Fuzzy tuning", "F(T) filter")):
        o.append(_check(32, 242 + i * 10, lab, 5.0))
    o.append(_btn(32, 298, 60, "PV Grid", 5.0, 10))
    o.append(_btn(98, 298, 78, "Loop Summary", 5.0, 10))

    for y0, top, bottom, color in ((194, "44.829", "44.123", BLUE),
                                   (256, "39.586", "38.889", RED)):
        o.append(_rect(192, y0, 460, 52, "#ffffff", 0.7))
        for k in range(6):
            xx = 200 + k * 90
            o.append(_line(xx, y0 + 4, xx, y0 + 48,
                           sw=0.4, color="#dddddd"))
        o.append(T(200, y0 + 10, top, 4.8, anchor="start", color=GREY))
        o.append(T(200, y0 + 46, bottom, 4.8, anchor="start", color=GREY))
        trace = [(200 + i * 5.6, y0 + 26 + 11 * math.sin(i * 0.85)
                  + 4 * math.sin(i * 2.3)) for i in range(80)]
        o.append(_poly(trace, sw=0.8, color=color))
    o.append(T(422, 246, "Valve Travel Index +40%, Reversed Valve Action",
               5.0, color=GREY))
    o.append(T(422, 314, "Time (seconds)", 5.2, anchor="middle"))
    o.append(T(614, 240, "SP", 4.8, anchor="end", color=GREEN))
    o.append(_legend(338, "Phần mềm tự chỉnh thông số dựa trên OPC",
                     "OPC-based auto-tuning software"))
    return _finish(
        360, o,
        "Hình 29-5: Phần mềm tự chỉnh thông số dựa trên OPC (Courtesy ExperTune)",
        "Figure 29-5: OPC-Based Auto-Tuning Software (Courtesy ExperTune)",
        "Bốn cửa sổ ExperTune: Process Model ghi Identified Process Model 4.5e-6 chia "
        "cho 1.3 s + 6.1s, Dead time 0.17 seconds, Time constant 4.7 seconds, Model type "
        "Integrating + Delay và nút Automatically Choose Best; một cửa sổ thí nghiệm nhỏ "
        "với Amplitude, Period, Model type; Robustness Plot ghi Robustness Increase = "
        "8.95% với hai đường Current và New; Control Loop Simulation gồm Kc 1.0, Ti 3.7, "
        "Td 0.7, Load tuning, Use derivative, Use Setpoint PV, Fuzzy tuning, F(T) filter, "
        "PV Grid và hai biểu đồ PV, CO theo Time (seconds)",
        "Four ExperTune windows: Process Model shows Identified Process Model 4.5e-6 "
        "over 1.3 s + 6.1s, Dead time 0.17 seconds, Time constant 4.7 seconds, Model type "
        "Integrating + Delay and an Automatically Choose Best button; a small experiment "
        "window lists Amplitude, Period and Model type; Robustness Plot reads Robustness "
        "Increase = 8.95% with Current and New curves; Control Loop Simulation carries "
        "Kc 1.0, Ti 3.7, Td 0.7, Load tuning, Use derivative, Use Setpoint PV, Fuzzy "
        "tuning, F(T) filter, PV Grid and two PV and CO charts against Time (seconds)")


# ------------------------------------------------------------------ 29-6
@_reg
def fig_f296():
    tag = "f296"
    o = [_defs_u(tag)]
    o.append(_rect(180, 20, 320, 232, "#ece9d8", 1.1))
    o.append(_rect(180, 20, 320, 14, "#0a5acd", 0.6))
    o.append(T(340, 30, "Electronic Signature", 6.6,
               color="#ffffff", weight="600"))
    o.append(T(492, 30, "X", 6.0, color="#ffffff", weight="600"))

    fields = (("Tag:", "FDC32_SAMPLE_IFC1_PHARM_HSM1_START_BUTTON_F_CV"),
              ("Description:", "High Shear Mix 1 Control"),
              ("Action:", "Change value"), ("From:", "0"), ("To:", "1"))
    for i, (lab, val) in enumerate(fields):
        yy = 46 + i * 11
        o.append(T(190, yy, lab, 5.4, anchor="start", weight="600"))
        o.append(T(238, yy, val, 5.2 if i == 0 else 5.4, anchor="start"))

    # Performed By pane, fully populated.
    o.append(_rect(190, 106, 146, 112, "#e4e0d0", 0.7))
    o.append(T(195, 115, "Performed By", 5.8, anchor="start",
               color=BLUE, weight="600"))
    for i, lab in enumerate(("User Name:", "Password:")):
        yy = 127 + i * 12
        o.append(T(196, yy, lab, 5.0, anchor="start"))
        o.append(_rect(258, yy - 7, 72, 9, "#ffffff", 0.6))
    o.append(T(196, 151, "Predefined Comments:", 4.8, anchor="start"))
    o.append(_rect(258, 144, 72, 9, "#ffffff", 0.6))
    o.append(T(260, 151, "All pre-checks complete", 4.4, anchor="start"))
    o.append(T(196, 164, "Comment:", 5.0, anchor="start"))
    o.append(_rect(196, 168, 134, 26, "#ffffff", 0.6))
    o.append(T(199, 176, "All pre-checks complete", 4.8, anchor="start"))
    o.append(T(199, 185, "All pre-checks complete", 4.8, anchor="start"))
    o.append(_btn(256, 200, 36, "OK", 5.0, 11))

    # Verified By pane, left inactive.
    o.append(_rect(344, 106, 146, 112, "#e4e0d0", 0.7))
    o.append(T(349, 115, "Verified By", 5.8, anchor="start",
               color=BLUE, weight="600"))
    for i, lab in enumerate(("User Name:", "Password:")):
        yy = 127 + i * 12
        o.append(T(350, yy, lab, 5.0, anchor="start", color=GREY))
        o.append(_rect(412, yy - 7, 72, 9, "#f7f7f7", 0.6))
    o.append(T(350, 151, "Predefined Comments:", 4.8,
               anchor="start", color=GREY))
    o.append(_rect(412, 144, 72, 9, "#f7f7f7", 0.6))
    o.append(T(414, 151, "Select a comment", 4.4, anchor="start", color=GREY))
    o.append(T(350, 164, "Comment:", 5.0, anchor="start", color=GREY))
    o.append(_rect(350, 168, 134, 26, "#f7f7f7", 0.6))
    o.append(T(353, 176, "Select a comment", 4.8, anchor="start", color=GREY))
    o.append(_btn(410, 200, 36, "OK", 5.0, 11))

    o.append(_btn(220, 226, 52, "Cancel", 5.2, 12))
    o.append(_btn(292, 226, 44, "Help", 5.2, 12))
    o.append(_legend(268, "Hộp thoại chữ ký điện tử",
                     "Electronic signature dialog"))
    return _finish(
        288, o,
        "Hình 29-6: Chữ ký điện tử (Screenshot: GE Fanuc iFix)",
        "Figure 29-6: Electronic Signature (Screenshot: GE Fanuc iFix)",
        "Hộp thoại Electronic Signature của GE Fanuc iFix với Tag "
        "FDC32_SAMPLE_IFC1_PHARM_HSM1_START_BUTTON_F_CV, Description High Shear Mix 1 "
        "Control, Action Change value, From 0, To 1. Ngăn Performed By có User Name, "
        "Password, Predefined Comments All pre-checks complete và Comment cùng giá trị, "
        "ngăn Verified By còn trống gồm User Name, Password, Predefined Comments, "
        "Comment, cùng các nút OK, Cancel, Help",
        "The GE Fanuc iFix Electronic Signature dialog shows Tag "
        "FDC32_SAMPLE_IFC1_PHARM_HSM1_START_BUTTON_F_CV, Description High Shear Mix 1 "
        "Control, Action Change value, From 0 and To 1. The Performed By pane has User "
        "Name, Password, Predefined Comments All pre-checks complete and a Comment with "
        "the same value; the empty Verified By pane has User Name, Password, Predefined "
        "Comments and Comment, with OK, Cancel and Help buttons")
