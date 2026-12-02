# -*- coding: utf-8 -*-
"""Vector figures 25-1 to 25-3 for ABOK Unit 25, Manufacturing Execution
Systems and Business Integration.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 327-330 / printed pp. 334-337.  The three printed drawings are
redrawn as clean SVG vector art with bilingual VI/EN labels; no raster
images are used.  Every callable returns the standard five-tuple through
``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _arrow, _defs, _ellipse, _fig, _line, _path,
                  _rect, _txt, svg)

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


def _brace(x, y0, y1, side="right", sw=1.0):
    """Small curly grouping brace; side selects the bulge direction."""
    s = 1 if side == "right" else -1
    mid = (y0 + y1) / 2.0
    d = ("M%s,%s C%s,%s %s,%s %s,%s C%s,%s %s,%s %s,%s"
         % (x, y0, x + s * 9, y0 + 2, x + s * 7, mid - 12, x + s * 3, mid,
            x + s * 7, mid + 12, x + s * 9, y1 - 2, x, y1))
    return _path(d, sw=sw)


def _underbrace(cx, y, half=30, sw=0.9):
    """Shallow bracket below a hierarchy column."""
    return _path("M%s,%s Q%s,%s %s,%s"
                 % (cx - half, y, cx, y + 10, cx + half, y), sw=sw)


def _dash_ellipse(cx, cy, rx, ry, dash="3 3"):
    """Dashed ellipse outline (vfig._ellipse has no dash parameter)."""
    return ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" '
            'stroke="%s" stroke-width="1.1" stroke-dasharray="%s"/>'
            % (cx, cy, rx, ry, INK, dash))


def _poly_arrow(cy):
    """Small filled triangle on a vertical connector."""
    return _path("M%s,%s L%s,%s L%s,%s Z"
                 % (335, cy - 1, 345, cy - 1, 340, cy + 4),
                 fill=INK, sw=0)


# ------------------------------------------------------------------ 25-1
@_reg
def fig_f251():
    """Figure 25-1: Activity Hierarchy in a Manufacturing Company."""
    tag = "f251"
    o = [_defs_u(tag)]
    levels = [
        (4, "Business Planning\nand Logistics",
         "Hoạch định kinh doanh và hậu cần",
         ["4 - Establishing the basic plant schedule - production,",
          "material use, delivery, and shipping. Determining",
          "inventory levels."],
         ["4 - Thiết lập lịch sản xuất cơ bản, sử dụng vật liệu,",
          "giao hàng và vận chuyển. Xác định mức tồn kho."],
         "Months, weeks, days"),
        (3, "Manufacturing\nOperations\nManagement",
         "Quản lý vận hành sản xuất",
         ["3 - Work flow / recipe control to produce the",
          "desired end products. Maintaining records and",
          "optimizing the production process."],
         ["3 - Điều khiển luồng công việc và công thức để tạo",
          "ra sản phẩm cuối mong muốn. Duy trì hồ sơ và",
          "tối ưu hóa quy trình sản xuất."],
         "Days, Shifts, hours, minutes, seconds"),
        (2, "Automation\nand Control",
         "Tự động hóa và điều khiển",
         ["2 - Monitoring, supervisory control and",
          "automated control of the production process"],
         ["2 - Giám sát, điều khiển giám sát và điều khiển",
          "tự động quy trình sản xuất."],
         "Hours, minutes, seconds, subseconds"),
        (1, "Sensing and\nManipulating",
         "Cảm nhận và thao tác",
         ["1 - Sensing the production process,",
          "manipulating the production process"],
         ["1 - Cảm nhận quy trình sản xuất, thao tác",
          "quy trình sản xuất."],
         None),
        (0, "Physical Process",
         "Quá trình vật lý",
         ["0 - The actual production process"],
         ["0 - Quá trình sản xuất thực tế"],
         None),
    ]
    boxes = [(20, 72), (106, 86), (206, 68), (288, 62), (364, 52)]
    for (n, name, vi_name, en_lines, vi_lines, tf), (by, bh) in zip(levels, boxes):
        o.append(_rect(30, by, 620, bh, fill="#ffffff", sw=1.0, dash="2 2"))
        o.append(T(44, by + 13, "Level " + str(n), 6.4,
                   anchor="start", weight="600"))
        names = name.split("\n")
        ny = by + 32
        for ln in names:
            o.append(T(140, ny, ln, 7.6, weight="600"))
            ny += 12
        o.append(T(140, ny + 2, vi_name, 5.6, color=GREY))
        dy = by + 12
        for ln in en_lines:
            o.append(T(280, dy, ln, 5.6, anchor="start"))
            dy += 8
        dy += 1
        for ln in vi_lines:
            o.append(T(280, dy, ln, 5.4, anchor="start", color=GREY))
            dy += 8
        if tf:
            o.append(T(280, dy + 1, "Time Frame", 6.0,
                       anchor="start", weight="600"))
            o.append(T(322, dy + 1, "Khung thời gian", 5.6,
                       anchor="start", color=GREY))
            o.append(T(280, dy + 10, tf, 5.8, anchor="start"))
    for upper, lower in ((92, 106), (192, 206), (274, 288), (350, 364)):
        o.append(_arrow(250, lower - 2, 250, upper + 3,
                        sw=1.4, head=tag + "_a6"))
        o.append(_arrow(250, upper + 3, 250, lower - 2,
                        sw=1.4, head=tag + "_a6"))
    return _finish(
        430, o,
        "Hình 25-1 · Cấu trúc phân cấp hoạt động trong một công ty sản xuất",
        "Figure 25-1 · Activity Hierarchy in a Manufacturing Company",
        "Năm hộp chữ nhật xếp chồng có viền chấm, từ Level 4 đến Level 0, mỗi hộp ghi tên "
        "cấp, mô tả đánh số và khung thời gian ở bên phải; các mũi tên hai đầu thẳng đứng "
        "nằm trong khoảng giữa các hộp",
        "Five stacked dotted-outline rectangles from Level 4 down to Level 0, each with a "
        "bold level name, a large centred two-line title, a numbered description and time "
        "frame on the right; vertical double-headed arrows sit in the gaps between boxes")


# ------------------------------------------------------------------ 25-2
@_reg
def fig_f252():
    """Figure 25-2: Equipment Hierarchy for Level 3 and Level 4 Functions."""
    tag = "f252"
    o = [_defs_u(tag)]
    for x, y, w, lab, ly in ((290, 20, 100, "ENTERPRISE", 35),
                             (300, 54, 80, "SITE", 69),
                             (310, 88, 60, "AREA", 103)):
        o.append(_rect(x, y, w, 22, fill="#ffffff", sw=1.0))
        o.append(T(340, ly, lab, 7.0, weight="600"))
    for cy in (48, 82):
        o.append(_line(340, cy - 4, 340, cy + 4, sw=1.0))
        o.append(_poly_arrow(cy + 3))
    o.append(_line(340, 110, 340, 126, sw=1.0))
    o.append(_brace(410, 20, 110, side="right"))
    for i, ln in enumerate(("Level 4 activities", "typically deal with",
                            "these objects")):
        o.append(T(428, 56 + i * 9, ln, 6.0, anchor="start"))
    o.append(T(428, 88, "Level 4 - các hoạt động", 5.5,
               anchor="start", color=GREY))
    o.append(T(428, 97, "thường làm việc với các đối tượng này", 5.5,
               anchor="start", color=GREY))
    o.append(_brace(152, 126, 220, side="left"))
    for i, ln in enumerate(("Level 3 activities", "typically deal with",
                            "these objects")):
        o.append(T(140, 152 + i * 9, ln, 6.0, anchor="end"))
    o.append(T(140, 184, "Level 3 - các hoạt động", 5.5,
               anchor="end", color=GREY))
    o.append(T(140, 193, "thường làm việc với các đối tượng này", 5.5,
               anchor="end", color=GREY))
    centers = (210, 300, 390, 480)
    upper = ("PROCESS CELL", "PRODUCTION UNIT", "PRODUCTION LINE",
             "STORAGE ZONE")
    lower = ("UNIT", "UNIT", "WORK CELL", "STORAGE UNIT")
    for by, labs, ty in ((126, upper, 132), (176, lower, 182)):
        o.append(_rect(170, by, 350, 44, fill="#ffffff", sw=1.0,
                       dash="2 2"))
    for cx, lab in zip(centers, upper):
        o.append(_rect(cx - 38, 132, 76, 30, fill="#ffffff", sw=0.9))
        o.append(T(cx, 147, lab, 6.4, weight="600"))
    for cx, lab in zip(centers, lower):
        o.append(_rect(cx - 38, 182, 76, 30, fill="#ffffff", sw=0.9))
        o.append(T(cx, 197, lab, 6.4, weight="600"))
    caps = [
        (["Equipment used", "in batch", "production"],
         ["Thiết bị dùng trong", "sản xuất theo lô"]),
        (["Equipment used", "in repetitive or", "discrete production"],
         ["Thiết bị dùng trong", "sản xuất lặp lại hoặc rời rạc"]),
        (["Equipment used in", "continuous", "production"],
         ["Thiết bị dùng trong", "sản xuất liên tục"]),
        (["Equipment used", "for storage or", "movement"],
         ["Thiết bị dùng để", "lưu trữ hoặc vận chuyển"]),
    ]
    for cx, (en, vi) in zip(centers, caps):
        o.append(_underbrace(cx, 222))
        for i, ln in enumerate(en):
            o.append(T(cx, 242 + i * 8, ln, 6.0))
        for i, ln in enumerate(vi):
            o.append(T(cx, 270 + i * 8, ln, 5.5, color=GREY))
    o.append(_arrow(566, 160, 522, 150, sw=2.6, head=tag + "_a6"))
    o.append(T(610, 136, "WORK", 7.0, weight="600"))
    o.append(T(610, 145, "CENTERS", 7.0, weight="600"))
    o.append(T(610, 155, "trung tâm công việc", 5.5, color=GREY))
    o.append(_arrow(566, 216, 522, 207, sw=2.6, head=tag + "_a6"))
    o.append(T(610, 232, "WORK", 7.0, weight="600"))
    o.append(T(610, 241, "UNITS", 7.0, weight="600"))
    o.append(T(610, 251, "đơn vị công việc", 5.5, color=GREY))
    o.append(T(340, 306, "ENTERPRISE - doanh nghiệp   SITE - nhà máy   "
               "AREA - khu vực", 5.5, color=GREY))
    o.append(T(340, 316, "WORK CENTERS - trung tâm công việc   "
               "WORK UNITS - đơn vị công việc", 5.5, color=GREY))
    return _finish(
        340, o,
        "Hình 25-2 · Cấu trúc phân cấp thiết bị cho các chức năng Level 3 và Level 4",
        "Figure 25-2 · Equipment Hierarchy for Level 3 and Level 4 Functions",
        "Chuỗi dọc ENTERPRISE, SITE, AREA ở phía trên có ngoặc nhọn bên phải cho Level 4; "
        "hai dải chấm gồm bốn ô mỗi dải được ngoặc nhọn bên trái cho Level 3, bốn nhóm "
        "chú thích thiết bị bên dưới và hai mũi tên WORK CENTERS, WORK UNITS bên phải",
        "A vertical ENTERPRISE, SITE, AREA chain with a right brace for Level 4; two "
        "dotted bands of four boxes each grouped by a left brace for Level 3, four "
        "equipment captions underneath, and thick WORK CENTERS and WORK UNITS arrows "
        "at the right")


# ------------------------------------------------------------------ 25-3
@_reg
def fig_f253():
    """Figure 25-3: Manufacturing Operations Management Functions."""
    tag = "f253"
    o = [_defs_u(tag)]
    tops = [
        (100, "Product\ndefinition", "Định nghĩa sản phẩm"),
        (255, "Production\ncapability", "Năng lực sản xuất"),
        (370, "Production\nschedule", "Lịch sản xuất"),
        (500, "Production\nperformance", "Hiệu suất sản xuất"),
    ]
    for cx, en, vi in tops:
        for i, ln in enumerate(en.split("\n")):
            o.append(T(cx, 20 + i * 9, ln, 7.0, weight="600"))
        o.append(T(cx, 38, vi, 5.4, color=GREY))
    bubbles = [
        (370, 85, 54, 23, ["Detailed", "production", "scheduling"],
         "Lập lịch sản xuất chi tiết"),
        (255, 135, 58, 22, ["Production", "resource", "management"],
         "Quản lý tài nguyên sản xuất"),
        (485, 135, 52, 22, ["Production", "tracking"], "Theo dõi sản xuất"),
        (370, 190, 54, 22, ["Production", "dispatching"],
         "Điều phối sản xuất"),
        (190, 230, 60, 21, ["Product definition", "management"],
         "Quản lý định nghĩa sản phẩm"),
        (555, 190, 55, 22, ["Production", "Performance", "analysis"],
         "Phân tích hiệu suất sản xuất"),
        (480, 240, 52, 21, ["Production data", "collection"],
         "Thu thập dữ liệu sản xuất"),
        (370, 285, 60, 22, ["Production", "execution", "management"],
         "Quản lý thực thi sản xuất"),
    ]
    for cx, cy, rx, ry, lines, vi in bubbles:
        o.append(_ellipse(cx, cy, rx, ry, fill="#ffffff", sw=1.0))
        top = cy - (len(lines) - 1) * 4.5 - 1
        for i, ln in enumerate(lines):
            o.append(T(cx, top + i * 9, ln, 6.4, weight="600"))
        o.append(T(cx, top + len(lines) * 9 + 1, vi, 5.2, color=GREY))
    # Top information exchanges with business logistics systems.
    o.append(_path("M100,46 C60,110 66,175 150,210", sw=1.0))
    o.append(_arrow(141, 205, 152, 212, sw=1.0, head=tag + "_a6"))
    o.append(_arrow(255, 113, 255, 46, sw=1.0, head=tag + "_a6"))
    o.append(_arrow(370, 46, 370, 60, sw=1.0, head=tag + "_a6"))
    o.append(_arrow(500, 113, 500, 46, sw=1.0, head=tag + "_a6"))
    # Internal flows among the eight functions.
    for x1, y1, x2, y2 in (
            (275, 118, 335, 92), (295, 150, 340, 178),
            (370, 108, 370, 167), (370, 212, 370, 262),
            (515, 178, 512, 157), (480, 219, 485, 158),
            (525, 230, 540, 211), (245, 225, 316, 195),
            (230, 248, 315, 279), (440, 255, 425, 280)):
        o.append(_arrow(x1, y1, x2, y2, sw=1.0, head=tag + "_a6"))
    # Level 1-2 boundary and its four labelled links.
    o.append(_dash_ellipse(370, 348, 170, 20))
    o.append(_arrow(190, 251, 215, 330, sw=1.0, head=tag + "_a6"))
    o.append(_arrow(370, 307, 370, 327, sw=1.0, head=tag + "_a6"))
    o.append(_arrow(405, 328, 405, 307, sw=1.0, head=tag + "_a6"))
    o.append(_arrow(520, 330, 500, 261, sw=1.0, head=tag + "_a6"))
    o.append(T(120, 320, "Equipment and process", 5.6))
    o.append(T(120, 328, "specific production rules", 5.6))
    o.append(T(300, 320, "Operational commands", 5.6))
    o.append(_line(272, 323, 328, 323, sw=0.9))
    o.append(T(445, 320, "Operational responses", 5.6))
    o.append(_line(417, 323, 473, 323, sw=0.9))
    o.append(T(560, 320, "Equipment and process", 5.6))
    o.append(T(560, 328, "specific data", 5.6))
    o.append(T(370, 353, "Production Level 1-2 functions", 7.0, weight="600"))
    o.append(T(370, 363, "Chức năng sản xuất Level 1-2", 5.4, color=GREY))
    return _finish(
        380, o,
        "Hình 25-3 · Các chức năng quản lý vận hành sản xuất",
        "Figure 25-3 · Manufacturing Operations Management Functions",
        "Tám hình oval xếp thành dòng chảy với bốn nhãn đậm ở đỉnh có mũi tên trao đổi "
        "thông tin, các mũi tên bên trong nối các chức năng và hình elip đứt nét ở đáy "
        "mang nhãn Production Level 1-2 functions cùng bốn chú thích thiết bị và lệnh",
        "Eight labelled ovals in a loose flow, four bold top labels with arrows to and "
        "from business logistics systems, internal arrows linking the functions, and a "
        "dashed bottom ellipse labelled Production Level 1-2 functions with four "
        "equipment and operational flank labels")
