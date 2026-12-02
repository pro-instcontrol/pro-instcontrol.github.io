# -*- coding: utf-8 -*-
"""Vector figures 27-1 to 27-10 for ABOK Unit 27, Operator Interface.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 345-352 / printed pp. 352-359.  The ten printed illustrations are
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


# ------------------------------------------------------------- primitives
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


def _field(x, y, lab, val, vx, fs=5.6, vw=0):
    """A form label with an optional edit box and populated value."""
    o = [T(x, y, lab, fs, anchor="start")]
    if vw:
        o.append(_rect(vx - 4, y - 5.5, vw, 9, "#ffffff", 0.7))
    if val:
        o.append(T(vx, y, val, fs, anchor="start"))
    return "".join(o)


def _check(x, y, lab, fs=5.6):
    """Small checkbox with a label to its right."""
    return (_rect(x, y - 5, 6, 6, "#ffffff", 0.7)
            + T(x + 9, y, lab, fs, anchor="start"))


def _btn(x, y, w, lab, fs=5.6, h=12):
    """Beige push button with a centred label."""
    return (_rect(x, y, w, h, "#dedbd0", 0.8)
            + T(x + w / 2.0, y + h / 2.0 + 2, lab, fs))


def _fan(cx, cy, r):
    """Impeller symbol: ring, hub and six thick curved blades."""
    o = [_circle(cx, cy, r, fill="#d7d7d7", sw=1.0),
         _circle(cx, cy, r * 0.22, fill="#8f8f8f", sw=0.7)]
    for i in range(6):
        a = i * math.pi / 3.0
        o.append(_line(cx + 5 * math.cos(a), cy + 5 * math.sin(a),
                       cx + (r - 3) * math.cos(a + 0.35),
                       cy + (r - 3) * math.sin(a + 0.35),
                       sw=4.0, color="#9a9a9a"))
    return "".join(o)


# ------------------------------------------------------------------ 27-1
@_reg
def fig_f271():
    """Figure 27-1: Hierarchical Namespace."""
    o = [_win(40, 14, 600, 182, "OPC Browser", 6.4)]
    o.append(_rect(50, 34, 24, 22, "#3f4a55", 0.8))
    o.append(_circle(62, 45, 7, fill="#8fa5b8", sw=0.6))
    o.append(_field(150, 42, "Node Name:", "", 210, 5.8, vw=100))
    o.append(_field(150, 56, "OPC Server:", "Smar.DIOServer.0",
                    210, 5.8, vw=180))
    o.append(_btn(520, 36, 80, "OK"))
    o.append(_btn(520, 50, 80, "Cancel"))
    o.append(_btn(520, 64, 80, "Help"))
    o.append(_tabs(52, 82, ["OPC Items", "TC123 PV"], [72, 72], 5.8))
    o.append(_rect(52, 92, 278, 96, "#fbfbf5", 0.8))
    o.append(_rect(334, 92, 292, 96, "#ffffff", 0.8))
    o.append(T(191, 102, "Browse OPC items", 6.2, weight="600"))
    for i, lab in enumerate(("L1T122", "L1T123", "TIC122", "TIC123", "P101",
                             "FIC101", "AI-1", "OUT", "TC123")):
        yy = 112 + i * 8
        o.append(_rect(58, yy - 5, 6, 6, "#ffffff", 0.6))
        o.append(T(69, yy, lab, 5.8, anchor="start"))
    o.append(T(400, 102, "Name", 6.2, weight="600"))
    o.append(T(545, 102, "Value", 6.2, weight="600"))
    o.append(_rect(340, 108, 280, 12, "#3a6ea5", 0.5))
    o.append(T(400, 116, "STATUS", 5.8, color="#ffffff"))
    o.append(T(545, 116, "Good", 5.8, color="#ffffff"))
    o.append(_rect(430, 136, 150, 30, "#e8e6de", 0.6))
    o.append(T(505, 146, "use right mouse ...", 5.6, color=GREY))
    o.append(BL(340, 208, "Cây mục OPC và giá trị",
                "OPC item tree and values", 5.8, 8))
    return _finish(
        224, o,
        "Hình 27-1 · Không gian tên phân cấp (Screenshot: Wonderware InTouch)",
        "Figure 27-1 · Hierarchical Namespace (Screenshot: Wonderware InTouch)",
        "Hội thoại OPC Browser của Wonderware InTouch với thanh tiêu đề xanh, hai ô "
        "Node Name và OPC Server, các nút OK, Cancel, Help, hai tab OPC Items và TC123 PV, "
        "cây trái Browse OPC items liệt kê L1T122, L1T123, TIC122, TIC123, P101, FIC101, "
        "AI-1, OUT, TC123 và ngăn phải có cột Name, Value với dòng STATUS được tô xanh "
        "cùng chú thích use right mouse",
        "A Wonderware InTouch OPC Browser dialog with a blue title bar, Node Name and "
        "OPC Server edit fields, OK, Cancel and Help buttons, OPC Items and TC123 PV "
        "tabs, a left Browse OPC items tree listing L1T122, L1T123, TIC122, TIC123, "
        "P101, FIC101, AI-1, OUT and TC123, and a right pane with Name and Value columns "
        "where the STATUS row is highlighted blue beside a use right mouse annotation")


# ------------------------------------------------------------------ 27-2
@_reg
def fig_f272():
    """Figure 27-2: OPC Client Shows Server Error Messages."""
    o = [_rect(40, 14, 600, 140, "#d7d7d7", 1.0)]
    o.append(_line(40, 26, 640, 26, sw=0.8, color="#999999"))
    o.append(_line(60, 62, 250, 62, sw=1.2, color="#666666"))
    o.append(_line(263, 62, 387, 62, sw=1.2, color="#666666"))
    o.append(_line(400, 62, 620, 62, sw=1.2, color="#666666"))
    for cx, lab in ((250, "TC 123"), (400, "TC 122")):
        o.append(_circle(cx, 62, 13, fill="#e8e8e8", sw=1.0))
        o.append(T(cx, 65, lab, 6.0, weight="600"))
    o.append(_rect(70, 40, 130, 16, "#ffe9e7", 0.7))
    o.append(T(135, 51, "Bad Quality - OPC error", 5.6, color=RED))
    o.append(_rect(440, 40, 140, 16, "#ffe9e7", 0.7))
    o.append(T(510, 51, "Bad Quality - server", 5.6, color=RED))
    o.append(_rect(230, 82, 220, 46, "#ece9d8", 0.9))
    o.append(_rect(230, 82, 220, 12, "#0a5acd", 0.6))
    o.append(T(340, 91, "Process Variable", 6.2, color="#ffffff"))
    o.append(T(340, 106, "PV: Bad Quality", 5.6, color=RED))
    o.append(T(340, 118, "OPC: Smar.DIOServer.OTC123", 5.6))
    o.append(_rect(40, 132, 600, 22, "#cfcfcf", 0.8))
    o.append(T(50, 145, "Server: Smar.DIOServer.OTC123.PV.VALUE - Bad Quality",
               5.6, anchor="start", color=RED))
    o.append(T(630, 145, "NUM", 5.4, anchor="end"))
    o.append(BL(340, 168, "Thông báo lỗi từ máy chủ OPC",
                "Server error messages in the client", 5.8, 8))
    return _finish(
        186, o,
        "Hình 27-2 · Ứng dụng khách OPC hiển thị thông báo lỗi của máy chủ "
        "(Screenshot: SMAR SYSTEM302)",
        "Figure 27-2 · The OPC Client Shows Server Error Messages "
        "(Screenshot: SMAR SYSTEM302)",
        "Canvas mimetic màu xám của SMAR SYSTEM302 có hai bóng tròn TC 123 và TC 122 nối "
        "bằng đường ngang mỏng, mỗi bóng có hộp chữ đỏ Bad Quality bên cạnh; một hộp thoại "
        "Process Variable nằm giữa phía dưới và thanh trạng thái cuối cùng ghi tên server "
        "Smar.DIOServer.OTC123.PV.VALUE cùng dòng Bad Quality màu đỏ",
        "A grey SMAR SYSTEM302 mimic canvas with two circular instrument bubbles labelled "
        "TC 123 and TC 122 joined by thin horizontal process lines; each has a small red "
        "Bad Quality error box beside it, a Process Variable popup overlaps the lower "
        "middle, and the bottom status strip names the OPC server Smar.DIOServer.OTC123."
        "PV.VALUE with red Bad Quality text")


# ------------------------------------------------------------------ 27-3
@_reg
def fig_f273():
    """Figure 27-3: Third-Party Library of ActiveX Components."""
    o = [_win(24, 12, 632, 294, "Designer - Graphic... by SMAR", 6.2)]
    o.append(T(36, 34, "File   Edit   View   Insert   Format   Tools   Window   Help",
               5.6, anchor="start"))
    for row in (42, 58):
        for i in range(18):
            o.append(_rect(30 + i * 14, row, 11, 9, "#e8e8e8", 0.5))
    o.append(_rect(28, 74, 14, 220, "#e8e8e8", 0.6))
    for i in range(12):
        o.append(_rect(31, 78 + i * 17, 8, 10, "#cccccc", 0.4))
    o.append(_fan(150, 170, 42))
    o.append(T(48, 300, "Ready", 5.5, anchor="start"))
    o.append(T(646, 300, "100%", 5.5, anchor="end"))
    o.append(_rect(150, 70, 390, 220, "#ece9d8", 1.0))
    o.append(_rect(150, 70, 390, 14, "#0a5acd", 0.6))
    o.append(T(345, 80, "Symbol Factory Standard Control Properties",
               6.0, color="#ffffff", weight="600"))
    o.append(T(530, 80, "X", 6.0, color="#ffffff"))
    o.append(_tabs(160, 94, ["Symbol", "Animation"], [62, 70], 5.8))
    o.append(_fan(228, 145, 32))
    o.append(T(228, 190, "Preview", 5.6))
    o.append(T(162, 200, "Categories", 5.8, anchor="start", weight="600"))
    for i, lab in enumerate(("Misc. Symbols 1", "Misc. Symbols 2", "Motors",
                             "Operator Interface", "Pipes", "Process Control",
                             "Process Equipment", "Pumps", "Valves")):
        o.append(T(166, 208 + i * 8, lab, 5.5, anchor="start"))
    cols = ("#7fa8c9", "#b8c9a8", "#d2b48c", "#c9a0c9", "#a0c9c9", "#d9a0a0")
    for r in range(5):
        for c in range(6):
            gx, gy = 312 + c * 34, 102 + r * 32
            o.append(_rect(gx, gy, 30, 26, "#f4f4f4", 0.6))
            o.append(_rect(gx + 6, gy + 7, 18, 12, cols[c], 0.6))
            o.append(_circle(gx + 15, gy + 13, 4, fill="#ffffff", sw=0.5))
    o.append(_btn(340, 274, 44, "OK", 5.6))
    o.append(_btn(390, 274, 52, "Cancel", 5.6))
    o.append(_btn(448, 274, 48, "Apply", 5.6))
    o.append(_btn(502, 274, 44, "Help", 5.6))
    o.append(BL(340, 320, "Thư viện thành phần ActiveX bên thứ ba",
                "Third-party ActiveX component library", 5.8, 8))
    return _finish(
        340, o,
        "Hình 27-3 · Thư viện thành phần ActiveX của bên thứ ba "
        "(Screenshot: Software Toolbox Symbol Factory)",
        "Figure 27-3 · Third-Party Library of ActiveX Components "
        "(Screenshot: Software Toolbox Symbol Factory)",
        "Cửa sổ Designer của SMAR có thanh menu, nhiều hàng công cụ nhỏ, thanh công cụ "
        "dọc bên trái và một cánh quạt lớn trên canvas; hộp thoại giữa màn hình mang tiêu "
        "đề Symbol Factory Standard Control Properties với hai tab Symbol và Animation, "
        "bản xem trước cánh quạt, danh sách Categories gồm Misc. Symbols 1, Misc. Symbols "
        "2, Motors, Operator Interface, Pipes, Process Control, Process Equipment, Pumps, "
        "Valves, lưới biểu tượng nhiều màu bên phải và các nút OK, Cancel, Apply, Help",
        "The SMAR Designer window has a menu bar, several rows of tiny toolbar icons, a "
        "vertical drawing toolbar on the left and a large fan impeller on its canvas; a "
        "centred modal dialog titled Symbol Factory Standard Control Properties carries "
        "Symbol and Animation tabs, a fan preview, a Categories list with Misc. Symbols 1, "
        "Misc. Symbols 2, Motors, Operator Interface, Pipes, Process Control, Process "
        "Equipment, Pumps and Valves, a grid of colourful pump and valve icons at right, "
        "and OK, Cancel, Apply and Help buttons")


# ------------------------------------------------------------------ 27-4
@_reg
def fig_f274():
    """Figure 27-4: Logger Configuration."""
    o = [_win(40, 14, 600, 212, "TrendWorX32 Logger Configurator by SMAR", 6.2)]
    o.append(T(48, 34, "File   Edit   View   Tools   Help", 5.4, anchor="start"))
    for i in range(12):
        o.append(_rect(50 + i * 16, 40, 13, 10, "#e2e2e2", 0.5))
    o.append(_rect(48, 56, 200, 164, "#fbfbf5", 0.8))
    o.append(T(56, 66, "Configuration", 6.0, anchor="start", weight="600"))
    for d, lab in ((1, "OPC Data Access"), (2, "ConferenceRoom"),
                   (3, "OPCLogGroup1"), (4, "TC123.PV_VALUE")):
        yy = 78 + (d - 1) * 12
        o.append(_rect(56 + (d - 1) * 11, yy - 5, 6, 6, "#ffffff", 0.6))
        o.append(T(67 + (d - 1) * 11, yy, lab, 5.6, anchor="start"))
    o.append(_tabs(254, 66, ("Logging name", "Symbol Name", "Log Options",
                             "Deadband Options"), (78, 78, 72, 92), 5.6))
    o.append(_field(260, 84, "Logging name:", "LoggingGroup1", 336, 5.6, 150))
    o.append(_field(260, 98, "Symbol Name:", "TC123.PV_VALUE", 336, 5.6, 150))
    o.append(T(260, 114, "Data Collection Logging", 6.0,
               anchor="start", weight="600"))
    o.append(_rect(258, 120, 160, 66, "#f4f2e8", 0.7))
    o.append(_rect(422, 120, 200, 66, "#f4f2e8", 0.7))
    o.append(T(338, 130, "Start Condition", 5.8, weight="600"))
    o.append(T(522, 130, "Stop Condition", 5.8, weight="600"))
    o.append(_check(264, 142, "Continuous", 5.6))
    o.append(_field(264, 154, "No limit", "", 310, 5.6, 80))
    o.append(_field(264, 166, "Min", "0", 300, 5.6, 50))
    o.append(_field(264, 178, "Sec", "0", 300, 5.6, 50))
    o.append(_field(428, 154, "Max", "0", 466, 5.6, 50))
    o.append(_field(428, 166, "Priority", "1", 480, 5.6, 50))
    o.append(_check(264, 194, "Enable Backfill Tracking", 5.6))
    o.append(_btn(268, 202, 92, "Add New Log Group", 5.4))
    o.append(_btn(366, 202, 86, "Delete Log Group", 5.4))
    o.append(_btn(458, 202, 34, "OK", 5.4))
    o.append(_btn(498, 202, 50, "Cancel", 5.4))
    o.append(_btn(554, 202, 36, "Help", 5.4))
    o.append(_rect(40, 214, 600, 12, "#d8d8d8", 0.6))
    o.append(T(48, 223, "Ready", 5.4, anchor="start"))
    o.append(T(632, 223, "NUM", 5.4, anchor="end"))
    o.append(BL(340, 242, "Cấu hình nhật ký xu hướng",
                "Trend logger configuration", 5.8, 8))
    return _finish(
        260, o,
        "Hình 27-4 · Cấu hình bộ ghi nhật ký (Screenshot: SMAR SYSTEM302)",
        "Figure 27-4 · Logger Configuration (Screenshot: SMAR SYSTEM302)",
        "Cửa sổ TrendWorX32 Logger Configurator by SMAR có cây Configuration bên trái với "
        "OPC Data Access, ConferenceRoom, OPCLogGroup1 và TC123.PV_VALUE; bên phải là các "
        "tab Logging name, Symbol Name, Log Options, Deadband Options, ô Logging name "
        "LoggingGroup1, nhóm Data Collection Logging với Start Condition và Stop Condition "
        "gồm Continuous, No limit, Min, Sec, Max, Priority, ô Enable Backfill Tracking, "
        "các nút Add New Log Group, Delete Log Group, OK, Cancel, Help và thanh Ready / NUM",
        "The TrendWorX32 Logger Configurator by SMAR window has a Configuration tree on "
        "the left with OPC Data Access, ConferenceRoom, OPCLogGroup1 and TC123.PV_VALUE; "
        "the right pane shows Logging name, Symbol Name, Log Options and Deadband Options "
        "tabs, LoggingGroup1 as the logging name, a Data Collection Logging group with "
        "Start Condition and Stop Condition containing Continuous, No limit, Min, Sec, "
        "Max and Priority, an Enable Backfill Tracking checkbox, Add New Log Group, "
        "Delete Log Group, OK, Cancel and Help buttons, and a Ready / NUM status bar")


# ------------------------------------------------------------------ 27-5
@_reg
def fig_f275():
    """Figure 27-5: Configuration of a Pen in a Trend Client."""
    o = [_win(150, 14, 380, 200, "Edit Trend Pen", 6.4)]
    o.append(_tabs(158, 40, ("General", "Name", "Range", "Trend/Pen"),
                   (58, 52, 50, 70), 5.8))
    for i, (lab, val) in enumerate((
            ("Tag", "Logger Group TC123 PV VALUE"),
            ("Description", "TC123 PV"), ("Units", "Not Assigned"),
            ("Type", "Analog"), ("Preset Group", "Not Assigned"),
            ("Filter", "Not Assigned"), ("Width", "1"), ("Style", "Solid"),
            ("Fill", "None"), ("Line Width", "2"), ("Palette", "2"))):
        yy = 54 + i * 11
        o.append(T(158, yy, lab, 5.6, anchor="start"))
        o.append(T(206, yy, val, 5.6, anchor="start"))
    for i, lab in enumerate(("Visible", "Fill Color", "Scale",
                             "Pen Comments", "Pen Value", "Show Samples")):
        o.append(_check(360, 54 + i * 11, lab, 5.6))
    o.append(_rect(456, 116, 30, 14, "#c0392b", 0.8))
    o.append(T(471, 140, "Color", 5.6))
    o.append(_rect(352, 146, 130, 48, "#ffffff", 0.8))
    for i, lab in enumerate(("AutoScale", "Manual", "Logarithmic", "Fixed")):
        o.append(T(358, 154 + i * 10, lab, 5.5, anchor="start"))
    o.append(_btn(450, 196, 40, "OK", 5.6))
    o.append(_btn(498, 196, 52, "Cancel", 5.6))
    o.append(BL(340, 228, "Cấu hình nét vẽ trong biểu đồ xu hướng",
                "Trend pen configuration", 5.8, 8))
    return _finish(
        246, o,
        "Hình 27-5 · Cấu hình một “Pen” trong ứng dụng xu hướng "
        "(Screenshot: SMAR SYSTEM302)",
        "Figure 27-5 · Configuration of a “Pen” in a Trend Client "
        "(Screenshot: SMAR SYSTEM302)",
        "Hộp thoại Edit Trend Pen có các tab General, Name, Range, Trend/Pen; cột trái gồm "
        "Tag Logger Group TC123 PV VALUE, Description TC123 PV, Units Not Assigned, Type "
        "Analog, Preset Group và Filter Not Assigned, Width 1, Style Solid, Fill None, "
        "Line Width và Palette; cột phải có các ô Visible, Fill Color, Scale, Pen Comments, "
        "Pen Value, Show Samples, ô màu đỏ Color, danh sách thả xuống AutoScale, Manual, "
        "Logarithmic, Fixed và hai nút OK, Cancel",
        "The Edit Trend Pen dialog has General, Name, Range and Trend/Pen tabs; its left "
        "column shows Tag Logger Group TC123 PV VALUE, Description TC123 PV, Units Not "
        "Assigned, Type Analog, Preset Group and Filter Not Assigned, Width 1, Style Solid, "
        "Fill None, Line Width and Palette; the right column has Visible, Fill Color, Scale, "
        "Pen Comments, Pen Value and Show Samples checkboxes, a red Color swatch, an open "
        "drop-down with AutoScale, Manual, Logarithmic and Fixed, and OK and Cancel buttons")


# ------------------------------------------------------------------ 27-6
@_reg
def fig_f276():
    """Figure 27-6: Annotations."""
    o = [_rect(40, 12, 600, 206, "#f0f0f0", 1.0)]
    o.append(_rect(40, 12, 600, 12, "#0a5acd", 0.6))
    o.append(T(340, 21, "Trend Viewer - SMAR SYSTEM302", 6.0,
               color="#ffffff", weight="600"))
    for i in range(11):
        o.append(_rect(60 + i * 20, 28, 16, 10, "#dedbd0", 0.6))
    o.append(T(410, 36, "playback / zoom", 5.5, anchor="start", color=GREY))
    o.append(_rect(70, 42, 554, 118, "#ffffff", 0.8))
    for yy in (50, 68, 86, 104, 122, 140, 158):
        o.append(_line(70, yy, 624, yy, sw=0.5, color="#dddddd"))
    for xx in (120, 200, 280, 360, 440, 520, 600):
        o.append(_line(xx, 42, xx, 160, sw=0.5, color="#e6e6e6"))
    for lab, yy in (("100.00", 50), ("83.33", 68), ("66.67", 86),
                    ("50.00", 104), ("33.33", 122), ("16.67", 140),
                    ("0.00", 158)):
        o.append(T(66, yy + 2, lab, 5.5, anchor="end", color=GREY))
    trace = ((76, 150), (100, 148), (124, 146), (140, 60), (146, 150),
             (170, 148), (196, 145), (212, 80), (218, 148), (250, 146),
             (280, 144), (300, 100), (306, 148), (340, 146), (380, 143),
             (400, 70), (406, 146), (450, 144), (480, 142), (500, 110),
             (506, 144), (540, 142), (570, 140), (600, 138), (620, 136))
    o.append(_poly(trace, fill="none", sw=1.3, color=RED))
    o.append(_rect(230, 66, 170, 62, "#fff6c8", 0.8))
    for i, lab in enumerate(("Annotation: TC123 PV VALUE",
                             "Comment: plant start-up", "Time: 11:13:55",
                             "Date: 07/05/2004")):
        o.append(T(237, 76 + i * 8, lab, 5.5, anchor="start", color="#7a5b00"))
    for lab, xx in (("10:00:00", 120), ("11:00:00", 300), ("12:00:00", 480)):
        o.append(T(xx, 166, lab, 5.5, color=GREY))
    o.append(_rect(40, 174, 600, 44, "#ffffff", 0.8))
    o.append(T(48, 183, "Description", 5.8, anchor="start", weight="600"))
    for lab, xx in (("Tag", 90), ("Value", 300), ("Time", 450), ("Date", 560)):
        o.append(T(xx, 194, lab, 5.5, anchor="start", weight="600"))
    for lab, xx in (("TC123 PV VALUE", 90), ("100.00", 300),
                    ("11:13:55", 450), ("07/05/2004", 560)):
        o.append(T(xx, 207, lab, 5.5, anchor="start"))
    o.append(BL(340, 226, "Chú thích trên biểu đồ xu hướng",
                "Annotations on a trend chart", 5.8, 8))
    return _finish(
        240, o,
        "Hình 27-6 · Chú thích (Screenshot: SMAR SYSTEM302)",
        "Figure 27-6 · Annotations (Screenshot: SMAR SYSTEM302)",
        "Cửa sổ biểu đồ xu hướng có thanh công cụ phát lại và phóng to ở đỉnh, trục dọc "
        "ghi 100.00, 83.33, 66.67, 50.00, 33.33, 16.67, 0.00, lưới ngang và đường cong màu "
        "đỏ có nhiều đỉnh nhọn; một hộp chú thích màu vàng ghi Annotation: TC123 PV VALUE, "
        "Comment: plant start-up, Time: 11:13:55, Date: 07/05/2004, phía dưới là bảng "
        "Description với các cột Tag, Value, Time, Date và dòng TC123 PV VALUE",
        "A trend chart window with playback and zoom buttons in its top toolbar, a "
        "vertical axis labelled 100.00, 83.33, 66.67, 50.00, 33.33, 16.67 and 0.00, a "
        "horizontal grid and a red trace with sharp spikes; a yellow annotation callout "
        "reads Annotation: TC123 PV VALUE, Comment: plant start-up, Time: 11:13:55 and "
        "Date: 07/05/2004, while a Description pane below lists Tag, Value, Time and Date "
        "columns with a TC123 PV VALUE row")


# ------------------------------------------------------------------ 27-7
@_reg
def fig_f277():
    """Figure 27-7: OPC-A and E Alarm Generator."""
    o = [_win(24, 12, 632, 280,
              "Aleserver - AlarmWorX32 Server Configurator by SMAR", 6.2)]
    o.append(T(34, 34, "File   Edit   View   Go   Action   Tools   Help",
               5.6, anchor="start"))
    for i in range(14):
        o.append(_rect(34 + i * 14, 40, 11, 10, "#e2e2e2", 0.5))
    o.append(_rect(28, 54, 200, 226, "#fbfbf5", 0.8))
    o.append(_rect(232, 54, 416, 226, "#ece9d8", 0.8))
    tree = ((0, "Data Source", True), (1, "Areas", False),
            (2, "Unconnected Tags", False), (1, "Process Cell 1", False),
            (2, "Unit 1", False), (3, "TC123", False), (2, "Unit 2", False),
            (1, "Process Cell 2", False), (0, "Configurations", True),
            (1, "Default", False), (2, "A" + AMP + "E Server", False),
            (2, "TC123", False), (0, "Styles", False))
    for i, (d, lab, bold) in enumerate(tree):
        yy = 64 + i * 12
        o.append(_rect(34 + d * 11, yy - 5, 6, 6, "#ffffff", 0.6))
        o.append(T(45 + d * 11, yy, lab, 5.6, anchor="start",
                   weight="600" if bold else ""))
    o.append(T(242, 64, "Source Information", 6.0,
               anchor="start", weight="600"))
    o.append(_field(242, 78, "Tag name:", "TC-123", 300, 5.6, 64))
    o.append(_field(242, 90, "Enabled:", "1", 300, 5.6, 40))
    o.append(_field(242, 102, "OPC Server:",
                    "Smar.DIOServer.OTC123.PV.VALUE", 312, 5.6, 190))
    o.append(_field(242, 114, "Tag:", "1", 300, 5.6, 40))
    o.append(_field(242, 126, "Default disp.:", "", 312, 5.6, 120))
    o.append(_field(242, 138, "Files", "", 312, 5.6, 120))
    o.append(_field(242, 150, "Base text", "", 312, 5.6, 120))
    o.append(_rect(470, 68, 168, 92, "#ffffff", 0.7))
    o.append(T(479, 78, "Help Instructions", 5.6,
               anchor="start", weight="600"))
    for i in range(4):
        o.append(_line(476, 92 + i * 14, 630, 92 + i * 14,
                       sw=0.5, color="#dddddd"))
    o.append(_tabs(242, 174, ("Limit", "Deviation", "Rate of Change", "Digital"),
                   (50, 62, 84, 48), 5.6))
    o.append(_field(242, 190, "OPC Dword Input:", "", 330, 5.6, 180))
    for lab, xx, an in (("Limit", 242, "start"), ("Value", 300, "start"),
                        ("Message text", 352, "start"),
                        ("Severity", 478, "start"), ("Deadband", 554, "start"),
                        ("Tag", 628, "end")):
        o.append(T(xx, 204, lab, 5.6, anchor=an, weight="600"))
    for i, (lab, val) in enumerate((("LoLo", "45"), ("Lo", "55"),
                                    ("Hi", "95"), ("HiHi", "96"))):
        yy = 216 + i * 12
        o.append(T(242, yy, lab, 5.6, anchor="start"))
        o.append(T(300, yy, val, 5.6, anchor="start"))
        o.append(T(478, yy, "500", 5.6, anchor="start"))
        o.append(T(554, yy, "1", 5.6, anchor="start"))
        o.append(T(628, yy, "Tag", 5.6, anchor="end"))
    o.append(T(242, 264, "Return to normal", 5.6, anchor="start"))
    o.append(_btn(240, 268, 44, "Apply", 5.4))
    o.append(_btn(290, 268, 44, "Reset", 5.4))
    o.append(_field(344, 278, "Configuration:", "Default", 412, 5.4, 80))
    o.append(T(520, 278, "Alarm OPC Server Running", 5.4, anchor="start"))
    o.append(T(636, 284, "NUM", 5.4, anchor="end"))
    o.append(BL(340, 306, "Bộ tạo báo động OPC-A" + AMP + "E",
                "OPC-A" + AMP + "E alarm generator", 5.8, 8))
    return _finish(
        326, o,
        "Hình 27-7 · Bộ tạo báo động OPC-A" + AMP + "E "
        "(Screenshot: SMAR SYSTEM302)",
        "Figure 27-7 · OPC-A" + AMP + "E Alarm Generator "
        "(Screenshot: SMAR SYSTEM302)",
        "Cửa sổ Aleserver - AlarmWorX32 Server Configurator by SMAR có cây Data Source "
        "với Areas, Unconnected Tags, Process Cell 1, Unit 1, TC123, Unit 2, Process Cell "
        "2, cây Configurations với Default, A" + AMP + "E Server, TC123 và Styles; bên phải "
        "là Source Information gồm Tag name TC-123, Enabled 1, OPC Server "
        "Smar.DIOServer.OTC123.PV.VALUE, Help Instructions, các tab Limit, Deviation, "
        "Rate of Change, Digital và bảng giới hạn LoLo 45, Lo 55, Hi 95, HiHi 96, Severity "
        "500, Deadband 1, Return to normal cùng dòng trạng thái Alarm OPC Server Running",
        "The Aleserver - AlarmWorX32 Server Configurator by SMAR window has a Data Source "
        "tree with Areas, Unconnected Tags, Process Cell 1, Unit 1, TC123, Unit 2 and "
        "Process Cell 2, a Configurations tree with Default, A" + AMP + "E Server, TC123 "
        "and Styles; the right pane holds Source Information with Tag name TC-123, Enabled "
        "1, OPC Server Smar.DIOServer.OTC123.PV.VALUE and a Help Instructions box, Limit, "
        "Deviation, Rate of Change and Digital tabs, and a limit table with LoLo 45, Lo "
        "55, Hi 95, HiHi 96, Severity 500, Deadband 1, a Return to normal row and an "
        "Alarm OPC Server Running status line")


# ------------------------------------------------------------------ 27-8
@_reg
def fig_f278():
    """Figure 27-8: Selecting Columns for the Data Fields."""
    o = [_win(170, 14, 340, 198, "Alarm Viewer ActiveX Properties", 6.2)]
    o.append(_tabs(180, 38, ("Display", "Data", "Settings"),
                   (56, 44, 58), 5.6))
    o.append(_tabs(180, 52, ("General", "Default", "Filter", "Columns",
                             "Subscription"), (52, 52, 44, 52, 74), 5.4))
    o.append(_rect(182, 62, 138, 112, "#ffffff", 0.7))
    o.append(_rect(350, 62, 140, 112, "#ffffff", 0.7))
    o.append(T(188, 70, "Available", 5.6, anchor="start", weight="600"))
    o.append(T(356, 70, "Selected fields", 5.6, anchor="start", weight="600"))
    for i, lab in enumerate(("Ack...", "Age", "Tag", "Type", "Description",
                             "Server Name", "Group Name", "Alarm State",
                             "Time", "Priority", "Value", "Units", "Quality")):
        o.append(T(188, 79 + i * 7.5, lab, 5.5, anchor="start"))
    for i, lab in enumerate(("Ack...", "Age", "Tag", "Type", "Description")):
        o.append(T(356, 79 + i * 7.5, lab, 5.5, anchor="start"))
    for lab, yy in ((">>", 100), ("<<", 112)):
        o.append(T(335, yy, lab, 5.6))
    o.append(_poly(((335, 126), (341, 126), (338, 132)),
                   fill=INK, sw=0, close=True))
    o.append(_poly(((335, 138), (341, 138), (338, 144)),
                   fill=INK, sw=0, close=True))
    o.append(_btn(248, 194, 40, "OK", 5.6))
    o.append(_btn(296, 194, 52, "Cancel", 5.6))
    o.append(_btn(446, 194, 40, "Help", 5.6))
    o.append(BL(340, 226, "Chọn cột cho các trường dữ liệu",
                "Selecting columns for data fields", 5.8, 8))
    return _finish(
        244, o,
        "Hình 27-8 · Chọn cột cho các trường dữ liệu "
        "(Screenshot: SMAR SYSTEM302)",
        "Figure 27-8 · Selecting Columns for the Data Fields "
        "(Screenshot: SMAR SYSTEM302)",
        "Hộp thoại Alarm Viewer ActiveX Properties có các tab Display, Data, Settings và "
        "tab phụ General, Default, Filter, Columns, Subscription; giữa là hai danh sách "
        "Available và Selected fields nối bằng nút >> và << cùng mũi tên lên xuống, với "
        "các mục Ack, Age, Tag, Type, Description, Server Name, Group Name, Alarm State, "
        "Time, Priority, Value, Units, Quality và các nút OK, Cancel, Help",
        "The Alarm Viewer ActiveX Properties dialog has Display, Data and Settings tabs "
        "plus General, Default, Filter, Columns and Subscription subtabs; two side-by-side "
        "Available and Selected fields lists are joined by >> and << move buttons and "
        "up/down arrows, with entries Ack, Age, Tag, Type, Description, Server Name, Group "
        "Name, Alarm State, Time, Priority, Value, Units and Quality, and OK, Cancel and "
        "Help buttons")


# ------------------------------------------------------------------ 27-9
@_reg
def fig_f279():
    """Figure 27-9: VBA Script Accessing OPC Data."""
    o = [_win(20, 12, 640, 296, "Symbol Factory - Graphic... by SMAR", 6.2)]
    o.append(T(30, 34, "File   Edit   View   Insert   Format   Tools   Window   Help",
               5.5, anchor="start"))
    for row in (42, 56):
        for i in range(20):
            o.append(_rect(26 + i * 15, row, 12, 9, "#e2e2e2", 0.5))
    o.append(_rect(24, 70, 14, 220, "#e2e2e2", 0.6))
    o.append(_rect(180, 170, 60, 50, "#c0392b", 0.8))
    o.append(_rect(120, 70, 520, 230, "#ece9d8", 1.0))
    o.append(_rect(120, 70, 520, 14, "#0a5acd", 0.6))
    o.append(T(380, 80, "Microsoft Visual Basic - symbol_factory ActiveX [design] - "
               "[GemEditOPCData.mak - Main (Code)]", 5.5,
               color="#ffffff", weight="600"))
    o.append(T(630, 80, "X", 5.8, color="#ffffff"))
    o.append(T(128, 94, "File   Edit   View   Project   Format   Debug   Run   "
               "Tools   Add-Ins   Window   Help", 5.3, anchor="start"))
    for i in range(16):
        o.append(_rect(128 + i * 16, 100, 13, 9, "#dedbd0", 0.5))
    o.append(_rect(126, 112, 174, 182, "#ffffff", 0.7))
    o.append(T(132, 120, "Project - ControlFactory", 5.5,
               anchor="start", weight="600"))
    o.append(T(138, 132, "Form1", 5.4, anchor="start"))
    o.append(T(138, 144, "Modules", 5.4, anchor="start"))
    o.append(T(150, 156, "GemEditOPCData", 5.4, anchor="start"))
    o.append(T(132, 170, "Properties - GemEdit...", 5.5,
               anchor="start", weight="600"))
    props = (("Name", "GemEditOPCData"), ("BorderStyle", "0 - None"),
             ("Caption", "UserControl1"), ("BackColor", "8000000F"),
             ("Enabled", "True"), ("Height", "3120"), ("Index", "0"),
             ("Left", "0"), ("Locked", "False"),
             ("MousePointer", "0 - Default"), ("Top", "0"),
             ("Visible", "True"))
    for i, (k, v) in enumerate(props):
        yy = 182 + i * 9
        o.append(T(132, yy, k, 5.3, anchor="start"))
        o.append(T(194, yy, v, 5.3, anchor="start"))
    o.append(_rect(304, 112, 330, 182, "#ffffff", 0.7))
    o.append(T(312, 120, "GemEditOPCData", 5.5, anchor="start", weight="600"))
    code = (
        ("' All function related to OPC functions resides in this module ...", GREEN),
        ("' The GetOPCValue() can be used as a model ...", GREEN),
        ("' If you get an error on the following DIM statement, it is", GREEN),
        ("' because the OPC server type library is not referenced; see", GREEN),
        ("' TOOLS\\REFERENCES menu and check OPC Automation in project.", GREEN),
        ("Dim objOPCGroup As OPCGroup", BLUE),
        ("Dim objOPCItem As OPCItem", BLUE),
        ("Dim ItemId(1) To NUMBER_OF_ITEMS As String", BLUE),
        ("Dim blnResult As Variant", BLUE),
        ("Dim intServerHandle() As Long", BLUE),
        ("Dim lngClientHandles() As Long", BLUE),
        ("Dim strItemIDs() As String", BLUE),
        ("Dim Value As Variant", BLUE),
        ("' Connect to the OPC Server.", GREEN),
        ("' You can change this string to whatever OPC server is in use.", GREEN),
    )
    for i, (ln, col) in enumerate(code):
        o.append(T(310, 130 + i * 8, ln, 5.5, anchor="start", color=col))
    o.append(BL(340, 310, "Tập lệnh VBA truy cập dữ liệu OPC",
                "VBA script accessing OPC data", 5.8, 8))
    return _finish(
        330, o,
        "Hình 27-9 · Tập lệnh VBA của thành phần ActiveX bên thứ ba truy cập dữ liệu OPC "
        "(Screenshot: SMAR SYSTEM302)",
        "Figure 27-9 · VBA Script for Third-Party ActiveX Component Accesses OPC Data "
        "(Screenshot: SMAR SYSTEM302)",
        "Hai cửa sổ chồng lên nhau: phía sau là Designer của SMAR với thanh công cụ và khối "
        "đồ họa đỏ nhỏ, phía trước là Microsoft Visual Basic với cây Project - "
        "ControlFactory gồm Form1, Modules, GemEditOPCData, bảng Properties và vùng mã "
        "GemEditOPCData chứa các dòng chú thích màu xanh lá về OPC functions, GetOPCValue, "
        "TOOLS REFERENCES và các khai báo Dim objOPCGroup As OPCGroup, Dim objOPCItem As "
        "OPCItem, Dim ItemId(1) To NUMBER_OF_ITEMS As String, Dim blnResult As Variant, "
        "Dim intServerHandle() As Long, Dim lngClientHandles() As Long, Dim strItemIDs() "
        "As String, Dim Value As Variant",
        "Two overlapping windows: a SMAR Designer behind with toolbars and a small red "
        "graphic block, and a Microsoft Visual Basic editor in front with a Project - "
        "ControlFactory tree holding Form1, Modules and GemEditOPCData, a Properties "
        "grid, and a GemEditOPCData code pane whose green comments mention OPC functions, "
        "GetOPCValue and TOOLS REFERENCES above blue declarations Dim objOPCGroup As "
        "OPCGroup, Dim objOPCItem As OPCItem, Dim ItemId(1) To NUMBER_OF_ITEMS As String, "
        "Dim blnResult As Variant, Dim intServerHandle() As Long, Dim lngClientHandles() "
        "As Long, Dim strItemIDs() As String and Dim Value As Variant")


# ----------------------------------------------------------------- 27-10
@_reg
def fig_f2710():
    """Figure 27-10: Ergonomics Improve Operator Performance."""
    tag = "f2710"
    o = [_defs_u(tag)]
    o.append(_line(60, 296, 640, 296, sw=0.8, color="#aaaaaa"))
    o.append(_circle(238, 92, 15, fill="#e8e8e8", sw=1.0))
    o.append(T(238, 96, "Eye", 5.5, color=GREY))
    o.append(_path("M238,107 C226,124 220,144 224,164", sw=1.4))
    o.append(_path("M224,164 C214,182 216,198 226,208", sw=1.4))
    o.append(_line(226, 208, 292, 212, sw=1.6))
    o.append(_line(292, 212, 296, 272, sw=1.6))
    o.append(_line(296, 272, 330, 272, sw=1.6))
    o.append(_path("M232,128 C248,150 262,166 300,180", sw=1.4))
    o.append(_path("M210,142 C202,158 202,180 210,192",
                   sw=2.0, color="#777777"))
    o.append(_rect(206, 202, 66, 8, "#d8d8d8", 0.8))
    o.append(_line(238, 210, 238, 262, sw=1.2, color="#777777"))
    for ex, ey in ((200, 272), (276, 272), (238, 282), (206, 288), (270, 288)):
        o.append(_line(238, 262, ex, ey, sw=1.0, color="#777777"))
        o.append(_circle(ex, ey + 3, 3, fill="#ffffff", sw=0.8))
    o.append(_rect(292, 186, 268, 8, "#cfcfcf", 0.9))
    o.append(_rect(520, 194, 40, 102, "#e0e0e0", 0.9))
    o.append(_rect(300, 194, 10, 102, "#e0e0e0", 0.9))
    o.append(_rect(330, 180, 70, 6, "#888888", 0.7))
    o.append(_ellipse(412, 183, 8, 4, fill="#888888", sw=0.7))
    o.append(_rect(470, 170, 10, 16, "#bbbbbb", 0.7))
    o.append(_rect(432, 122, 88, 48, "#eef5fa", 0.9))
    o.append(_rect(438, 128, 76, 36, "#bcd7e8", 0.6))
    o.append(_path("M252,88 C330,60 390,76 470,122", sw=1.4, color=GREEN))
    o.append(_path("M252,88 C340,80 420,98 512,130", sw=1.4, color=RED))
    o.append(_path("M252,88 C350,96 440,118 520,148", sw=1.4, color=BLUE))
    o.append(_path("M252,88 C360,110 450,138 520,164",
                   sw=1.4, color="#7d3c98"))
    o.append(_path("M252,88 C370,124 460,150 510,178",
                   sw=1.4, color="#c2185b"))
    o.append(_circle(252, 88, 3, fill=RED, sw=0))
    o.append(BL(330, 22, "Tầm nhìn rộng và tốt nhất",
                "Best and wide vision", 5.8, 8))
    o.append(BL(520, 40, "Tầm nhìn tốt", "Good vision", 5.8, 8))
    o.append(BL(566, 66, "Điểm tham chiếu mắt", "Eye Reference", 5.8, 8))
    o.append(BL(566, 104, "Tối ưu", "Optimum", 5.8, 8))
    o.append(BL(566, 148, "Tối ưu", "Optimum", 5.8, 8))
    o.append(BL(600, 266, "Giá đỡ màn hình",
                "Monitor support", 5.5, 8))
    o.append(_arrow(646, 122, 646, 170, sw=0.9, color=GREY, head=tag + "_a6"))
    o.append(_arrow(646, 170, 646, 122, sw=0.9, color=GREY, head=tag + "_a6"))
    o.append(T(654, 150, "H1", 5.5))
    o.append(_arrow(646, 194, 646, 296, sw=0.9, color=GREY, head=tag + "_a6"))
    o.append(_arrow(646, 296, 646, 194, sw=0.9, color=GREY, head=tag + "_a6"))
    o.append(T(654, 246, "H2", 5.5))
    o.append(BL(304, 304, "Chỗ để chân", "Feet and leg rest", 5.8, 8))
    o.append(BL(430, 304, "Bàn điều chỉnh độ cao",
                "Height adjustable desk", 5.8, 8))
    return _finish(
        330, o,
        "Hình 27-10 · Công thái học nâng cao hiệu suất người vận hành "
        "(Courtesy: Evans Console)",
        "Figure 27-10 · Ergonomics Improve Operator Performance "
        "(Courtesy: Evans Console)",
        "Bản vẽ đường nét màu của Evans Console: người vận hành ngồi trên ghế bánh rẻ năm "
        "càng, tay với tới bàn phím và chuột trên mặt bàn điều chỉnh độ cao, màn hình đặt "
        "trên giá ở bên phải; từ điểm mắt tỏa các cung tầm nhìn xanh lá, đỏ, xanh dương, "
        "tím và hồng mang nhãn Best and wide vision, Good vision, Eye Reference, Optimum, "
        "cùng chú thích Feet and leg rest, Height adjustable desk và mũi tên đo chiều cao "
        "H1, H2 ở mép phải",
        "A coloured Evans Console line drawing showing an operator seated in a five-star "
        "caster chair, one arm reaching to a keyboard and mouse on a height-adjustable "
        "work surface with a monitor raised on a support at right; green, red, blue, "
        "purple and magenta sight-line arcs and reach envelopes radiate from the eye "
        "point, labelled Best and wide vision, Good vision, Eye Reference and Optimum "
        "twice, while Feet and leg rest, Height adjustable desk and a monitor support "
        "note run along the bottom and thin dimension arrows H1 and H2 mark desk and "
        "monitor heights at the right edge")
