# -*- coding: utf-8 -*-
"""Vector figures 28-1 to 28-10 for ABOK Unit 28, Data Management.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 355-364 / printed pp. 363-372.  The ten printed illustrations are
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


def _dots(x, y, n, step=22, w=19, h=9, fill="#e2e2e2"):
    """Row of small toolbar icons."""
    return "".join(_rect(x + i * step, y, w, h, fill, 0.5) for i in range(n))


# ------------------------------------------------------------------ 28-1
@_reg
def fig_f281():
    """Figure 28-1: Process Database Structure."""
    tag = "f281"
    o = [_defs_u(tag)]
    x0, y0 = 40, 42
    widths = (160, 120, 130, 140, 50)
    xs = [x0]
    for w in widths:
        xs.append(xs[-1] + w)
    hh, rh = 44, 18
    o.append(T(120, 15, "Trường khoá: DateTime", 6.6,
               weight="600", color=BLUE))
    o.append(T(120, 24, "Key field: DateTime", 5.6, color=GREY))
    o.append(_arrow(120, 28, 120, y0 - 2, sw=0.9, color=BLUE, head=tag + "_a6"))
    for r in range(7):
        yy = y0 if r == 0 else y0 + hh + (r - 1) * rh
        ht = hh if r == 0 else rh
        for c in range(5):
            fill = "#e8f0f8" if c == 0 else ("#ffffff" if r % 2 else "#fafafa")
            o.append(_rect(xs[c], yy, widths[c], ht, fill, 0.9))
    heads = (
        ("DateTime", "Ngày-Giờ"),
        ("Impeller Speed rpm", "Tốc độ cánh quạt, vòng/phút"),
        ("Additive Flowrate, L/min", "Lưu lượng phụ gia, L/phút"),
        ("Additive Concentration ppm", "Nồng độ phụ gia, ppm"),
    )
    for c, (en, vi) in enumerate(heads):
        cx = xs[c] + widths[c] / 2.0
        if c == 0:
            o.append(T(cx, y0 + 17, en, 7.0, weight="600"))
            o.append(T(cx, y0 + 29, vi, 5.6, color=GREY))
            o.append(T(cx, y0 + 39, "(khoá / key)", 5.0, color=BLUE))
        else:
            o.append(T(cx, y0 + 15, en, 6.2, weight="600"))
            o.append(T(cx, y0 + 27, vi, 4.9, color=GREY))
    o.append(T(xs[4] + 25, y0 + 26, "…", 8.0))
    data = (
        ("2005-05-20 02:00", "70.1", "24.0", "545", "…"),
        ("2005-05-20 03:00", "70.5", "25.5", "520", "…"),
        ("2005-05-20 04:00", "71.1", "25.8", "495", "…"),
        ("2005-05-20 05:00", "69.5", "23.9", "560", "…"),
        ("2005-05-20 06:00", "69.8", "24.2", "552", "…"),
    )
    for r, row in enumerate(data):
        yy = y0 + hh + r * rh
        for c, val in enumerate(row):
            cx = xs[c] + widths[c] / 2.0
            o.append(T(cx, yy + 13, val, 6.2,
                       weight="600" if c == 0 else ""))
    yy = y0 + hh + 5 * rh
    for c in range(5):
        o.append(T(xs[c] + widths[c] / 2.0, yy + 13, "…", 7.0))
    o.append(T(340, 213, "Cấu trúc cơ sở dữ liệu quá trình", 6.0, color=GREY))
    o.append(T(340, 223, "Process database structure", 5.6, color=GREY))
    return _finish(
        240, o,
        "Hình 28-1: Cấu trúc cơ sở dữ liệu quá trình",
        "Figure 28-1: Process Database Structure",
        "Bảng dữ liệu gồm năm cột DateTime, Impeller Speed rpm, Additive Flowrate L/min, "
        "Additive Concentration ppm và một cột dấu ba chấm; cột đầu tiên được tô xanh "
        "nhạt và có mũi tên ghi trường khoá. Năm dòng mang nhãn 2005-05-20 từ 02:00 đến "
        "06:00 với các giá trị 70.1/24.0/545, 70.5/25.5/520, 71.1/25.8/495, "
        "69.5/23.9/560 và 69.8/24.2/552, kết thúc bằng một dòng dấu ba chấm",
        "A five-column table headed DateTime, Impeller Speed rpm, Additive Flowrate "
        "L/min, Additive Concentration ppm and an ellipsis column; the first column is "
        "shaded pale blue and marked as the key field by an arrow. Five rows dated "
        "2005-05-20 from 02:00 to 06:00 carry the values 70.1/24.0/545, 70.5/25.5/520, "
        "71.1/25.8/495, 69.5/23.9/560 and 69.8/24.2/552, followed by an ellipsis row")


# ------------------------------------------------------------------ 28-2
@_reg
def fig_f282():
    """Figure 28-2: Typical Entity-Relationship Diagram."""
    tag = "f282"
    o = [_defs_u(tag)]
    attrs = (
        (130, 145, "Customer-ID", "Mã khách hàng", 200, 222, 45, 15),
        (80, 190, "Customer-name", "Tên khách hàng", 200, 222, 48, 15),
        (275, 130, "Customer-street", "Đường khách hàng", 200, 222, 50, 15),
        (300, 180, "Customer-city", "Thành phố", 200, 222, 47, 15),
        (450, 130, "Product-name", "Tên sản phẩm", 480, 222, 48, 15),
        (580, 155, "Catalog-ID", "Mã danh mục", 480, 222, 45, 15),
    )
    for cx, cy, en, vi, tx, ty, rx, ry in attrs:
        o.append(_line(cx, cy + ry - 1, tx, ty, sw=0.9, color="#777777"))
    for cx, cy, en, vi, tx, ty, rx, ry in attrs:
        o.append(_ellipse(cx, cy, rx, ry, fill="#fffbe8", sw=1.0))
        o.append(T(cx, cy - 1, en, 6.0, weight="600"))
        o.append(T(cx, cy + 8, vi, 5.0, color=GREY))
    o.append(_rect(150, 203, 100, 38, "#ffffff", 1.2))
    o.append(T(200, 219, "Customer", 7.0, weight="600"))
    o.append(T(200, 232, "Khách hàng", 5.4, color=GREY))
    o.append(_rect(430, 203, 100, 38, "#ffffff", 1.2))
    o.append(T(480, 219, "Product", 7.0, weight="600"))
    o.append(T(480, 232, "Sản phẩm", 5.4, color=GREY))
    o.append(_poly(((355, 203), (397, 222), (355, 241), (313, 222)),
                   fill="#eef3fb", sw=1.2, close=True))
    o.append(T(355, 219, "Purchaser", 6.2, weight="600"))
    o.append(T(355, 232, "Người mua", 5.0, color=GREY))
    o.append(_line(250, 222, 313, 222, sw=1.2))
    o.append(_line(397, 222, 430, 222, sw=1.2))
    o.append(_ellipse(75, 275, 16, 6, fill="#fffbe8", sw=0.9))
    o.append(T(100, 276, "Thuộc tính / Attribute", 5.4,
               anchor="start", color=GREY))
    o.append(_rect(215, 268, 26, 14, "#ffffff", 0.9))
    o.append(T(250, 276, "Thực thể / Entity", 5.4,
               anchor="start", color=GREY))
    o.append(_poly(((360, 269), (372, 275), (360, 281), (348, 275)),
                   fill="#eef3fb", sw=0.9, close=True))
    o.append(T(385, 276, "Quan hệ / Relationship", 5.4,
               anchor="start", color=GREY))
    return _finish(
        300, o,
        "Hình 28-2: Sơ đồ thực thể-quan hệ điển hình",
        "Figure 28-2: Typical Entity-Relationship Diagram",
        "Hai hình chữ nhật Customer và Product nối với nhau qua hình thoi Purchaser ở giữa. "
        "Customer có bốn hình oval thuộc tính Customer-ID, Customer-name, Customer-street, "
        "Customer-city; Product có hai hình oval Product-name và Catalog-ID. Mỗi nhãn có "
        "bản dịch tiếng Việt và một hàng chú giải gồm Attribute, Entity, Relationship",
        "Two rectangles labelled Customer and Product joined through a central Purchaser "
        "diamond. Customer carries four attribute ovals Customer-ID, Customer-name, "
        "Customer-street and Customer-city, while Product carries Product-name and "
        "Catalog-ID. Every label has a Vietnamese translation and a bottom legend names "
        "Attribute, Entity and Relationship")


def _dbtable(x, y, w, fields, keys, label_en, label_vi, cell_h=34):
    """One relational table with underlined key cells."""
    o = [T(x + w / 2.0, y - 12, label_en, 7.0, weight="600"),
         T(x + w / 2.0, y - 4, label_vi, 5.2, color=GREY)]
    n = len(fields)
    cw = w / float(n)
    for i, (en, vi) in enumerate(fields):
        cx = x + i * cw
        o.append(_rect(cx, y, cw, cell_h,
                       "#e8f0f8" if i in keys else "#ffffff", 0.9))
        o.append(T(cx + cw / 2.0, y + 14, en, 6.3,
                   weight="600" if i in keys else ""))
        o.append(T(cx + cw / 2.0, y + 24, vi, 5.0, color=GREY))
        if i in keys:
            half = len(en) * 1.7
            o.append(_line(cx + cw / 2.0 - half, y + 17,
                           cx + cw / 2.0 + half, y + 17, sw=0.7))
    return "".join(o)


# ------------------------------------------------------------------ 28-3
@_reg
def fig_f283():
    """Figure 28-3: Relational Database Structure."""
    tag = "f283"
    o = [_defs_u(tag)]
    o.append(_dbtable(
        120, 48, 440,
        (("Customer-ID", "Mã khách hàng"), ("Customer-name", "Tên khách hàng"),
         ("Customer-address", "Địa chỉ"), ("Customer-agent", "Đại lý")),
        {0}, "CUSTOMER", "Khách hàng"))
    o.append(_dbtable(
        150, 140, 390,
        (("Order-ID", "Mã đơn hàng"), ("Order-date", "Ngày đặt hàng"),
         ("Order-status", "Trạng thái"), ("Customer-ID", "Mã khách hàng")),
        {0}, "ORDER", "Đơn hàng"))
    o.append(_dbtable(
        150, 228, 320,
        (("Order-ID", "Mã đơn hàng"), ("Product-ID", "Mã sản phẩm"),
         ("Quantity", "Số lượng")),
        {0, 1}, "ORDER_LINE", "Chi tiết đơn hàng"))
    o.append(_dbtable(
        110, 312, 500,
        (("Product-ID", "Mã sản phẩm"), ("Product-description", "Mô tả"),
         ("Unit-Price", "Đơn giá"), ("In-Stock", "Tồn kho"),
         ("Product-Supplier", "Nhà cung cấp")),
        {0}, "PRODUCT", "Sản phẩm"))
    o.append(_path("M491,138 C560,112 300,100 175,84", sw=1.1))
    o.append(_arrow(190, 90, 175, 84, sw=1.1, head=tag + "_a6"))
    o.append(_path("M203,226 C160,205 160,185 199,178", sw=1.1))
    o.append(_arrow(202, 183, 199, 176, sw=1.1, head=tag + "_a6"))
    o.append(_path("M310,264 C270,286 180,290 160,310", sw=1.1))
    o.append(_arrow(166, 305, 160, 310, sw=1.1, head=tag + "_a6"))
    o.append(T(340, 362, "Gạch dưới = trường khoá", 5.8, color=GREY))
    o.append(T(340, 372, "Underlined = key field", 5.4, color=GREY))
    return _finish(
        384, o,
        "Hình 28-3: Cấu trúc cơ sở dữ liệu quan hệ",
        "Figure 28-3: Relational Database Structure",
        "Bốn bảng CUSTOMER, ORDER, ORDER_LINE và PRODUCT xếp dọc, mỗi bảng gồm các ô "
        "trường có tên tiếng Anh cùng bản dịch tiếng Việt. Các trường khoá Customer-ID, "
        "Order-ID và Product-ID được gạch dưới và tô xanh nhạt. Ba đường cong có mũi tên "
        "nối ORDER.Customer-ID lên CUSTOMER, ORDER_LINE.Order-ID lên ORDER và "
        "ORDER_LINE.Product-ID xuống PRODUCT",
        "Four stacked tables CUSTOMER, ORDER, ORDER_LINE and PRODUCT, each with field "
        "cells carrying English names and Vietnamese translations. Key fields "
        "Customer-ID, Order-ID and Product-ID are underlined and pale blue. Three curved "
        "arrows link ORDER.Customer-ID up to CUSTOMER, ORDER_LINE.Order-ID up to ORDER "
        "and ORDER_LINE.Product-ID down to PRODUCT")


# ------------------------------------------------------------------ 28-4
@_reg
def fig_f284():
    """Figure 28-4: Typical SQL Query."""
    tag = "f284"
    o = [_defs_u(tag)]
    o.append(_rect(120, 30, 440, 160, "#ffffff", 1.4))
    code = (
        (135, 55, "SELECT PRODUCT_NAME, PRODUCT_CATEGORY,"),
        (135, 71, "PRODUCT_SERVICERATING, UNIT_PRICE"),
        (250, 91, "FROM PRODUCT_FLOWMETER"),
        (250, 111, "WHERE (PRODUCT_CATEGORY LIKE \u201c%Coriolis\u201d"),
        (250, 131, "AND PRODUCT_SERVICERATING = \u201c%Acid\u201d"),
        (250, 151, "AND UNIT_PRICE < 10000;"),
    )
    for x, y, line in code:
        o.append(T(x, y, line, 7.6, anchor="start"))
    o.append(BL(340, 211, "Giữ nguyên dấu ngoặc mở và dấu ngoặc kép in",
                "Unclosed parenthesis and curly quotes retained", 5.6, 9))
    return _finish(
        236, o,
        "Hình 28-4: Truy vấn SQL điển hình",
        "Figure 28-4: Typical SQL Query",
        "Một khung viền đen chứa sáu dòng lệnh SELECT PRODUCT_NAME, PRODUCT_CATEGORY, "
        "PRODUCT_SERVICERATING, UNIT_PRICE; FROM PRODUCT_FLOWMETER; WHERE (PRODUCT_CATEGORY "
        "LIKE với %Coriolis trong dấu ngoặc kép cong; AND PRODUCT_SERVICERATING bằng %Acid "
        "trong dấu ngoặc kép cong; và AND UNIT_PRICE nhỏ hơn 10000. Dấu ngoặc mở sau WHERE "
        "được giữ nguyên như bản in",
        "A black-bordered box holding six code lines: SELECT PRODUCT_NAME, "
        "PRODUCT_CATEGORY, PRODUCT_SERVICERATING, UNIT_PRICE; FROM PRODUCT_FLOWMETER; "
        "WHERE (PRODUCT_CATEGORY LIKE with curly-quoted %Coriolis; AND "
        "PRODUCT_SERVICERATING equals curly-quoted %Acid; and AND UNIT_PRICE less than "
        "10000. The opening parenthesis after WHERE is kept as printed")


# ------------------------------------------------------------------ 28-5
@_reg
def fig_f285():
    """Figure 28-5: Report Generation Screen."""
    tag = "f285"
    o = [_defs_u(tag)]
    o.append(_win(20, 12, 640, 326, "Microsoft Access", 7.0))
    o.append(T(32, 34, "File   Edit   View   Insert   Format   Tools   Window   Help",
               5.6, anchor="start"))
    o.append(_dots(30, 42, 26))
    o.append(_dots(30, 54, 26))
    o.append(_rect(30, 66, 96, 12, "#ffffff", 0.7))
    o.append(T(36, 75, "Report", 5.6, anchor="start"))
    o.append(T(122, 75, "v", 5.6, anchor="start"))
    o.append(T(140, 75, "Báo cáo / Report", 5.4, anchor="start", color=GREY))
    o.append(_rect(40, 130, 112, 152, "#ece9d8", 1.0))
    o.append(_rect(40, 130, 112, 13, "#0a5acd", 0.6))
    o.append(T(96, 140, "Toolbox", 6.2, color="#ffffff", weight="600"))
    o.append(T(96, 151, "Hộp công cụ", 5.2, color=GREY))
    for r in range(6):
        for c in range(4):
            gx, gy = 48 + c * 26, 156 + r * 20
            o.append(_rect(gx, gy, 22, 16, "#ffffff", 0.6))
            o.append(_rect(gx + 7, gy + 5, 8, 6, "#b7b7b7", 0.5))
    o.append(_rect(160, 84, 460, 240, "#ffffff", 1.0))
    o.append(_rect(160, 84, 460, 14, "#0a5acd", 0.6))
    o.append(T(390, 94, "Report1 : Report", 6.2, color="#ffffff", weight="600"))
    o.append(T(614, 94, "X", 6.0, color="#ffffff"))
    o.append(_rect(168, 102, 444, 12, "#f0f0f0", 0.6))
    for i in range(1, 7):
        xx = 168 + i * 63
        o.append(_line(xx, 102, xx, 108, sw=0.6))
        o.append(T(xx, 111, str(i), 5.2, color=GREY))
    o.append(_rect(160, 102, 10, 214, "#f0f0f0", 0.6))
    for i in range(1, 12):
        yy = 106 + i * 18
        o.append(_line(160, yy, 166, yy, sw=0.5))
    sections = (("Page Header", "Tiêu đề trang", 120),
                ("Detail", "Chi tiết", 150),
                ("Page Footer", "Chân trang", 270))
    for en, vi, sy in sections:
        o.append(_rect(170, sy, 442, 20, "#dedbd0", 0.8))
        o.append(_rect(172, sy + 3, 8, 14, "#ffffff", 0.6))
        o.append(T(188, sy + 8, en, 5.8, anchor="start", weight="600"))
        o.append(T(188, sy + 17, vi, 5.0, anchor="start", color=GREY))
    for xx in (210, 266, 322, 378, 434, 490, 546, 602):
        o.append(_line(xx, 170, xx, 270, sw=0.4, color="#d5d5d5"))
    for yy in (182, 196, 210, 224, 238, 252, 266):
        o.append(_line(176, yy, 612, yy, sw=0.4, color="#d5d5d5"))
    o.append(_rect(168, 312, 200, 9, "#ffffff", 0.6))
    o.append(_rect(606, 106, 8, 210, "#f7f7f7", 0.6))
    return _finish(
        350, o,
        "Hình 28-5: Màn hình tạo báo cáo",
        "Figure 28-5: Report Generation Screen",
        "Màn hình Microsoft Access với thanh menu File, Edit, View, Insert, Format, Tools, "
        "Window, Help, hai hàng công cụ và hộp chọn Report. Cửa sổ thiết kế Report1 : "
        "Report có thước ngang và thước dọc, ba vùng Page Header, Detail, Page Footer kèm "
        "bản dịch tiếng Việt, lưới ô chấm và thanh cuộn. Hộp công cụ Toolbox nổi bên trái "
        "gồm lưới biểu tượng điều khiển",
        "A Microsoft Access screen with File, Edit, View, Insert, Format, Tools, Window "
        "and Help menus, two toolbars and a Report selector. The Report1 : Report design "
        "window has horizontal and vertical rulers, Page Header, Detail and Page Footer "
        "bands with Vietnamese translations, a dotted control grid and scroll bars. A "
        "floating Toolbox with a grid of control icons sits at the left")


# ------------------------------------------------------------------ 28-6
@_reg
def fig_f286():
    """Figure 28-6: How a Data Compression Deadband Works."""
    tag = "f286"
    o = [_defs_u(tag)]
    o.append(_rect(60, 34, 560, 176, "#ffffff", 1.0))
    o.append(_line(95, 148, 570, 38, sw=1.4, dash="5 4", color="#555555"))
    o.append(_line(95, 192, 570, 82, sw=1.4, dash="5 4", color="#555555"))
    o.append(_line(95, 170, 570, 60, sw=2.6, color=INK))
    for cx, cy in ((180, 160), (320, 130), (400, 113)):
        o.append(_circle(cx, cy, 5, fill="#bdbdbd", sw=0.7))
    for cx, cy in ((95, 170), (570, 60)):
        o.append(_circle(cx, cy, 5, fill=INK, sw=0.7))
    o.append(T(150, 198, "Trend established by earlier observations",
               5.8, anchor="start"))
    o.append(T(150, 207, "Xu hướng từ các quan sát trước",
               5.0, anchor="start", color=GREY))
    o.append(_arrow(148, 192, 116, 172, sw=0.9, head=tag + "_a6"))
    o.append(T(250, 44, "Compression limits -", 5.8, weight="600"))
    o.append(T(250, 53, "variation inside judged", 5.8, weight="600"))
    o.append(T(250, 62, "insignificant", 5.8, weight="600"))
    o.append(T(250, 73, "Giới hạn nén - biến động trong", 5.0, color=GREY))
    o.append(T(250, 82, "vùng được coi là không đáng kể", 5.0, color=GREY))
    o.append(_arrow(300, 86, 340, 91, sw=0.9, head=tag + "_a6"))
    o.append(_arrow(300, 86, 410, 119, sw=0.9, head=tag + "_a6"))
    o.append(_circle(450, 230, 5, fill="#bdbdbd", sw=0.7))
    o.append(T(464, 234, "Not recorded / Không được ghi", 5.8, anchor="start"))
    o.append(_circle(450, 250, 5, fill=INK, sw=0.7))
    o.append(T(464, 254, "Recorded / Được ghi", 5.8, anchor="start"))
    return _finish(
        270, o,
        "Hình 28-6: Cách hoạt động của vùng chết nén dữ liệu",
        "Figure 28-6: How a Data Compression Deadband Works",
        "Đồ thị có đường xu hướng đậm dốc lên từ trái sang phải, nằm giữa hai đường đứt "
        "nét song song là giới hạn nén. Mũi tên từ nhãn Trend established by earlier "
        "observations chỉ vào đường xu hướng và hai mũi tên từ nhãn Compression limits "
        "chỉ vào hai đường giới hạn. Ba điểm màu xám là Not recorded, hai điểm đen là "
        "Recorded; tất cả nhãn đều có bản dịch tiếng Việt",
        "A plot with a bold rising trend line from lower left to upper right, enclosed "
        "by two parallel dashed compression limits. An arrow from the Trend established "
        "by earlier observations label points to the trend and two arrows from the "
        "Compression limits label point to the dashed lines. Three grey dots are Not "
        "recorded and two black dots are Recorded; every label has a Vietnamese "
        "translation")


# ------------------------------------------------------------------ 28-7
@_reg
def fig_f287():
    """Figure 28-7: Interaction Between Transaction File and Master File."""
    tag = "f287"
    o = [_defs_u(tag)]
    tx, ty, tw = 30, 40, 320
    tws = (70, 90, 95, 65)
    txs = [tx]
    for w in tws:
        txs.append(txs[-1] + w)
    o.append(T(tx + tw / 2.0, 26, "TRANSACTION FILE", 7.0, weight="600"))
    o.append(T(tx + tw / 2.0, 35, "Tệp giao dịch", 5.2, color=GREY))
    o.append(_rect(tx, ty, tw, 22, "#d9d9d9", 1.0))
    trans = (
        ("29177", "company-29177", "agent-name-29177", "agent-phone-29177", None),
        ("30064", "company-30064", "agent-name-30064", "agent-phone-30064", "name"),
        ("30195", "company-30195", "agent-name-30195", "agent-phone-30195", "phone"),
    )
    for r, row in enumerate(trans):
        yy = ty + 22 + r * 26
        for c, val in enumerate(row[:4]):
            o.append(_rect(txs[c], yy, tws[c], 26,
                           "#e8f0f8" if c == 0 else "#ffffff", 0.9))
            o.append(T(txs[c] + tws[c] / 2.0, yy + 13, val, 5.6,
                       weight="600" if c == 0 else ""))
        if row[4] == "name":
            o.append(T(txs[2] + tws[2] / 2.0, yy + 23,
                       "(CHANGED)", 5.0, color=RED))
        elif row[4] == "phone":
            o.append(T(txs[3] + tws[3] / 2.0, yy + 23,
                       "(CHANGED)", 5.0, color=RED))
    mx, my, mw = 200, 230, 460
    mws = (70, 130, 130, 130)
    mxs = [mx]
    for w in mws:
        mxs.append(mxs[-1] + w)
    o.append(T(mx + mw / 2.0, 212, "MASTER FILE", 7.0, weight="600"))
    o.append(T(mx + mw / 2.0, 221, "Tệp chính", 5.2, color=GREY))
    o.append(_rect(mx, my, mw, 22, "#d9d9d9", 1.0))
    keys = ("28295", "29003", "29177", "29804", "30018",
            "30122", "30147", "30195", "31110")
    for r, key in enumerate(keys):
        yy = my + 22 + r * 15
        vals = (key, "company-" + key, "agent-name-" + key, "agent-phone-" + key)
        for c, val in enumerate(vals):
            o.append(_rect(mxs[c], yy, mws[c], 15,
                           "#e8f0f8" if c == 0 else "#ffffff", 0.7))
            o.append(T(mxs[c] + mws[c] / 2.0, yy + 11, val, 5.4,
                       weight="600" if c == 0 else ""))
    o.append(_path("M30,75 C10,150 90,250 200,289", sw=1.3))
    o.append(_arrow(187, 286, 200, 289, sw=1.3, head=tag + "_a6"))
    o.append(_path("M30,101 C20,170 100,270 200,311", sw=1.3))
    o.append(_arrow(187, 309, 200, 311, sw=1.3, head=tag + "_a6"))
    o.append(_path("M30,127 C30,210 110,330 200,364", sw=1.3))
    o.append(_arrow(187, 361, 200, 364, sw=1.3, head=tag + "_a6"))
    for ly in (168, 223, 295):
        o.append(_rect(35, ly, 155, 24, "#ffffff", 0))
    o.append(T(185, 178, "New agent name - replace data", 5.8, anchor="end"))
    o.append(T(185, 187, "Tên đại lý mới - thay thế dữ liệu",
               5.0, anchor="end", color=GREY))
    o.append(T(185, 233, "NEW RECORD - insert", 5.8, anchor="end"))
    o.append(T(185, 242, "Bản ghi MỚI - chèn vào",
               5.0, anchor="end", color=GREY))
    o.append(T(185, 305, "New phone number - replace data", 5.8, anchor="end"))
    o.append(T(185, 314, "Số điện thoại mới - thay thế dữ liệu",
               5.0, anchor="end", color=GREY))
    return _finish(
        400, o,
        "Hình 28-7: Tương tác giữa tệp giao dịch và tệp chính",
        "Figure 28-7: Interaction Between Transaction File and Master File",
        "Bảng TRANSACTION FILE ở góc trên bên trái có các khoá 29177, 30064 và 30195 "
        "cùng các trường company, agent-name, agent-phone; hai ô agent-name-30064 và "
        "agent-phone-30195 mang dấu (CHANGED). Bảng MASTER FILE ở dưới bên phải có chín "
        "khoá từ 28295 đến 31110. Ba đường cong nối các bản ghi giao dịch tới tệp chính "
        "với chú thích New agent name - replace data, NEW RECORD - insert và New phone "
        "number - replace data, kèm bản dịch tiếng Việt",
        "The TRANSACTION FILE table at upper left has keys 29177, 30064 and 30195 with "
        "company, agent-name and agent-phone fields; agent-name-30064 and "
        "agent-phone-30195 carry (CHANGED) markers. The MASTER FILE table at lower right "
        "has nine keys from 28295 to 31110. Three curved arrows connect transaction "
        "records to the master file, annotated New agent name - replace data, NEW RECORD "
        "- insert and New phone number - replace data, each with a Vietnamese "
        "translation")


def _sort_table(x, y, w, title_lines, title_vi, rows):
    """One small lastname / PO number sort table."""
    o = []
    for i, ln in enumerate(title_lines):
        o.append(T(x + w / 2.0, y + i * 10, ln, 6.6, weight="600"))
    ty = y + len(title_lines) * 10 + 2
    o.append(T(x + w / 2.0, ty, title_vi, 5.2, color=GREY))
    yy = ty + 9
    split = w * 0.58
    o.append(_rect(x, yy, w, 20, "#d9d9d9", 0.9))
    o.append(T(x + 8, yy + 9, "Lastname", 6.0, anchor="start", weight="600"))
    o.append(T(x + 8, yy + 17, "Họ", 5.0, anchor="start", color=GREY))
    o.append(T(x + w - 8, yy + 9, "PO Number", 6.0, anchor="end", weight="600"))
    o.append(T(x + w - 8, yy + 17, "Số PO", 5.0, anchor="end", color=GREY))
    for r, (name, po) in enumerate(rows):
        ry = yy + 20 + r * 15
        o.append(_rect(x, ry, w, 15, "#ffffff", 0.7))
        o.append(_line(x + split, ry, x + split, ry + 15,
                       sw=0.5, color="#999999"))
        o.append(T(x + 8, ry + 11, name, 5.8, anchor="start"))
        o.append(T(x + w - 8, ry + 11, po, 5.8, anchor="end"))
    return "".join(o)


# ------------------------------------------------------------------ 28-8
@_reg
def fig_f288():
    """Figure 28-8: Results of Different Sorting Operations."""
    tag = "f288"
    o = [_defs_u(tag)]
    az = (("Anderson", "38192844"), ("Anderson", "28691877"),
          ("Anderson", "31243896"), ("Harris", "31219925"),
          ("LeMoyne", "36645119"), ("LeMoyne", "30042894"),
          ("Parrish", "38456712"), ("Williams", "29943851"))
    po_in_az = (("Anderson", "28691877"), ("Anderson", "31243896"),
                ("Anderson", "38192844"), ("Harris", "31219925"),
                ("LeMoyne", "30042894"), ("LeMoyne", "36645119"),
                ("Parrish", "38456712"), ("Williams", "29943851"))
    za = (("Williams", "29943851"), ("Parrish", "38456712"),
          ("LeMoyne", "30042894"), ("LeMoyne", "36645119"),
          ("Harris", "31219925"), ("Anderson", "38192844"),
          ("Anderson", "31243896"), ("Anderson", "28691877"))
    by_po = (("Anderson", "28691877"), ("Williams", "29943851"),
             ("LeMoyne", "30042894"), ("Harris", "31219925"),
             ("Anderson", "31243896"), ("LeMoyne", "36645119"),
             ("Anderson", "38192844"), ("Parrish", "38456712"))
    o.append(_sort_table(50, 18, 270, ("A-Z Sort by Lastname",),
                         "Sắp theo họ A-Z", az))
    o.append(_sort_table(360, 14, 270,
                         ("Ascending Sort by PO Number Within",
                          "A-Z Sort by Lastname"),
                         "Số PO tăng dần trong thứ tự họ A-Z", po_in_az))
    o.append(_sort_table(50, 200, 270, ("Z-A Sort by Lastname",),
                         "Sắp theo họ Z-A", za))
    o.append(_sort_table(360, 200, 270,
                         ("Ascending Sort by Purchase Order Number",),
                         "Số PO tăng dần", by_po))
    return _finish(
        380, o,
        "Hình 28-8: Kết quả của các thao tác sắp xếp khác nhau",
        "Figure 28-8: Results of Different Sorting Operations",
        "Bốn bảng nhỏ xếp thành hai hàng hai cột, mỗi bảng có cột Lastname và PO Number "
        "cùng bản dịch tiếng Việt. Bảng trên trái sắp theo họ A-Z, trên phải sắp số PO "
        "tăng dần trong họ A-Z, dưới trái sắp theo họ Z-A và dưới phải sắp theo số PO "
        "tăng dần. Tám bản ghi gồm Anderson, Harris, LeMoyne, Parrish, Williams được sắp "
        "xếp lại theo bốn cách",
        "Four small tables in a two by two grid, each with Lastname and PO Number columns "
        "and Vietnamese translations. The upper left table sorts by lastname A-Z, upper "
        "right by ascending PO within A-Z lastname, lower left by lastname Z-A and lower "
        "right by ascending purchase order number. Eight records with the names "
        "Anderson, Harris, LeMoyne, Parrish and Williams are reordered four ways")


# ------------------------------------------------------------------ 28-9
@_reg
def fig_f289():
    """Figure 28-9: Aspects of Data Quality."""
    tag = "f289"
    o = [_defs_u(tag)]
    x, y, w = 60, 40, 560
    cw = 160
    o.append(_rect(x, y, w, 240, "#ffffff", 1.1))
    o.append(_rect(x, y, cw, 34, "#d9d9d9", 0.9))
    o.append(_rect(x + cw, y, w - cw, 34, "#d9d9d9", 0.9))
    o.append(T(x + cw / 2.0, y + 13, "Quality Category", 6.6, weight="600"))
    o.append(T(x + cw / 2.0, y + 25, "Danh mục chất lượng", 5.2, color=GREY))
    o.append(T(x + cw + (w - cw) / 2.0, y + 13,
               "Quality Dimensions", 6.6, weight="600"))
    o.append(T(x + cw + (w - cw) / 2.0, y + 25,
               "Các chiều chất lượng", 5.2, color=GREY))
    rows = (
        ("Intrinsic", "Nội tại",
         ("Accuracy, Objectivity, Believability, Reputation",),
         ("Độ chính xác, Tính khách quan, Độ tin cậy, Uy tín",), 46),
        ("Accessibility", "Khả năng truy cập",
         ("Access, Security",),
         ("Truy cập, Bảo mật",), 46),
        ("Contextual", "Theo ngữ cảnh",
         ("Relevancy, Value-Added, Timeliness,",
          "Completeness, Amount of Data"),
         ("Mức liên quan, Giá trị gia tăng, Tính kịp thời,",
          "Tính đầy đủ, Số lượng dữ liệu"), 56),
        ("Representational", "Biểu diễn",
         ("Interpretability, Ease of understanding, Concise",
          "representation, Consistent representation"),
         ("Khả năng giải thích, Dễ hiểu, Biểu diễn",
          "ngắn gọn, Biểu diễn nhất quán"), 58),
    )
    yy = y + 34
    for en, vi, enl, vil, rh in rows:
        o.append(_rect(x, yy, cw, rh, "#ffffff", 0.9))
        o.append(_rect(x + cw, yy, w - cw, rh, "#ffffff", 0.9))
        o.append(_line(x, yy + rh, x + w, yy + rh, sw=0.9))
        o.append(_line(x + cw, yy, x + cw, yy + rh, sw=0.9))
        o.append(T(x + 8, yy + rh / 2.0 - 2, en, 6.4,
                   anchor="start", weight="600"))
        o.append(T(x + 8, yy + rh / 2.0 + 9, vi, 5.2,
                   anchor="start", color=GREY))
        top = yy + (10 if len(enl) == 1 else 9)
        for i, ln in enumerate(enl):
            o.append(T(x + cw + 8, top + i * 10, ln, 5.8, anchor="start"))
        vtop = top + len(enl) * 10
        for i, ln in enumerate(vil):
            o.append(T(x + cw + 8, vtop + i * 9, ln, 5.2,
                       anchor="start", color=GREY))
        yy += rh
    return _finish(
        300, o,
        "Hình 28-9: Các khía cạnh của chất lượng dữ liệu",
        "Figure 28-9: Aspects of Data Quality",
        "Hình dạng bảng vector với hai cột Quality Category và Quality Dimensions, mỗi "
        "cột có bản dịch tiếng Việt. Bốn nhóm là Intrinsic gồm Accuracy, Objectivity, "
        "Believability, Reputation; Accessibility gồm Access, Security; Contextual gồm "
        "Relevancy, Value-Added, Timeliness, Completeness, Amount of Data; và "
        "Representational gồm Interpretability, Ease of understanding, Concise "
        "representation, Consistent representation",
        "A vector table with Quality Category and Quality Dimensions columns, each "
        "translated into Vietnamese. Four groups appear: Intrinsic with Accuracy, "
        "Objectivity, Believability, Reputation; Accessibility with Access, Security; "
        "Contextual with Relevancy, Value-Added, Timeliness, Completeness, Amount of "
        "Data; and Representational with Interpretability, Ease of understanding, "
        "Concise representation, Consistent representation")


# ----------------------------------------------------------------- 28-10
@_reg
def fig_f2810():
    """Figure 28-10: Common Problems with Process Data Quality."""
    tag = "f2810"
    o = [_defs_u(tag)]
    o.append(_rect(50, 40, 260, 110, "#ffffff", 1.0))
    left = ((60, 120), (70, 95), (80, 110), (90, 60), (100, 100),
            (110, 75), (120, 115), (130, 70), (140, 100), (150, 125),
            (160, 90))
    right = ((220, 120), (230, 80), (240, 105), (250, 55), (260, 90),
             (270, 65), (280, 100), (290, 70), (300, 110))
    o.append(_poly(left, sw=1.1))
    o.append(_poly(right, sw=1.1))
    o.append(T(180, 166, "Missing values.", 6.2, weight="600"))
    o.append(T(180, 176, "Giá trị bị thiếu", 5.2, color=GREY))
    o.append(_rect(370, 40, 260, 110, "#ffffff", 1.0))
    spikes = ((380, 128), (392, 116), (404, 124), (416, 112), (424, 50),
              (432, 118), (444, 108), (452, 56), (460, 120), (472, 114),
              (484, 124), (496, 116), (508, 122), (520, 112), (532, 120),
              (544, 114), (556, 55), (564, 122), (576, 116), (588, 124),
              (600, 114), (612, 122), (620, 118))
    o.append(_poly(spikes, sw=1.1))
    o.append(T(500, 166, "Out-of-range values (outliers).", 6.2, weight="600"))
    o.append(T(500, 176, "Giá trị ngoài phạm vi (ngoại lệ)", 5.2, color=GREY))
    o.append(_rect(50, 190, 260, 110, "#ffffff", 1.0))
    o.append(_poly(((60, 255), (120, 255), (120, 285), (150, 285),
                    (150, 255), (205, 255), (205, 225), (235, 225),
                    (235, 255), (300, 255)), sw=1.2))
    o.append(T(180, 316, "Insufficient variability.", 6.2, weight="600"))
    o.append(T(180, 326, "Biến động không đủ", 5.2, color=GREY))
    o.append(_rect(370, 190, 260, 110, "#ffffff", 1.0))
    noise = []
    for i in range(80):
        nx = 380 + i * 3.1
        ny = 245 + 42 * math.sin(i * 2.1) + 12 * math.sin(i * 5.3)
        noise.append((nx, ny))
    o.append(_poly(noise, sw=0.9))
    o.append(T(500, 316, "Excessive (noise) variability.", 6.2, weight="600"))
    o.append(T(500, 326, "Biến động quá mức (nhiễu)", 5.2, color=GREY))
    return _finish(
        340, o,
        "Hình 28-10: Các vấn đề thường gặp với chất lượng dữ liệu quá trình",
        "Figure 28-10: Common Problems with Process Data Quality",
        "Bốn đồ thị nhỏ xếp thành hai hàng hai cột, không có trục tọa độ. Đồ thị thứ nhất "
        "có hai đoạn đường gãy ngắt quãng cho thấy Missing values; thứ hai có ba đỉnh "
        "nhọn vượt xa đường cơ sở cho thấy Out-of-range values (outliers); thứ ba là "
        "đường gần như nằm ngang với một vài bậc vuông góc cho thấy Insufficient "
        "variability; thứ tư là đường răng cưa dày đặc cho thấy Excessive (noise) "
        "variability. Mỗi nhãn có bản dịch tiếng Việt",
        "Four small bordered plots in a two by two grid with no axes. The first shows two "
        "broken jagged segments for Missing values; the second has three tall spikes "
        "above a low baseline for Out-of-range values (outliers); the third is a nearly "
        "flat line with a few square steps for Insufficient variability; the fourth is a "
        "dense zigzag for Excessive (noise) variability. Each label has a Vietnamese "
        "translation")
