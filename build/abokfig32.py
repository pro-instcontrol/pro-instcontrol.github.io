# -*- coding: utf-8 -*-
"""Vector figure 32-1 for ABOK Unit 32, Checkout, System Testing, and Startup.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF p.387 / printed p.398. The printed flowchart is redrawn as clean SVG
with bilingual VI/EN node labels; no raster image is embedded. The callable
returns the standard five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, _arrow, _defs, _fig, _line,
                  _poly, _rect, _txt, svg)

AMP = chr(38) + "amp;"

FIGS = {}


def _reg(f):
    """Register a figure callable under its function name."""
    FIGS[f.__name__] = f
    return f


def esc(s):
    """Escape one SVG text/aria string without writing a bare ampersand."""
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


def T(x, y, s, size=5.4, anchor="middle", color=INK, weight=""):
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _defs_u(tag):
    d = _defs()
    for a, b in (("a6", tag + "_a6"), ("a7", tag + "_a7"),
                 ("h6", tag + "_h6"), ("h7", tag + "_h7")):
        d = d.replace('"%s"' % a, '"%s"' % b)
    return d


def label(cx, cy, vi_lines, en_lines, fs=5.2):
    """Centre VI lines above EN lines inside one flowchart node."""
    lines = [(s, INK) for s in vi_lines] + [(s, GREY) for s in en_lines]
    lh = fs + 1.15
    top = cy - (len(lines) - 1) * lh / 2.0 + fs * 0.35
    return "".join(T(cx, top + i * lh, s, fs, color=color)
                   for i, (s, color) in enumerate(lines))


def box(x, y, w, h, vi, en, fill="#eef3fb", fs=5.2, stroke=INK):
    o = [_rect(x, y, w, h, fill, 0.9, stroke=stroke)]
    o.append(label(x + w / 2.0, y + h / 2.0,
                   vi if isinstance(vi, tuple) else (vi,),
                   en if isinstance(en, tuple) else (en,), fs))
    return "".join(o)


def diamond(cx, cy, rx, ry, vi, en, fs=5.1):
    pts = ((cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy))
    return (_poly(pts, fill="#fdf3dc", sw=1.0, close=True)
            + label(cx, cy, vi, en, fs))


@_reg
def fig_f321():
    """Figure 32-1: Instrument Commissioning Flowchart."""
    tag = "f321"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    # Four lanes: information source, planning, instrument work, turnover.
    info_x, info_y, info_w, info_h = 8, 194, 92, 48
    px, pw = 118, 132
    ex, ew = 278, 144
    cx, cw = 498, 164

    o.append(box(info_x, info_y, info_w, info_h,
                 ("Thông tin có sẵn cho", "người lập kế hoạch thử nghiệm"),
                 ("Information available to", "test plan writers"),
                 fill="#f2f2f2", fs=5.0, stroke=GREY))

    # Planning lane.
    o.append(box(px, 32, pw, 46, "Tải dữ liệu ban đầu",
                 "Initial data load"))
    o.append(box(px, 104, pw, 56,
                 ("Gán yêu cầu thử nghiệm", "và quy trình loop khô"),
                 ("Assign test requirements", "and dry loop procedures"),
                 fs=5.0))
    o.append(box(px, 188, pw, 58,
                 ("Đào tạo Đội kiểm định", "dụng cụ"),
                 ("Train Instrument", "Qualification Team"), fs=5.1))
    o.append(box(px, 268, pw, 48,
                 "Gán quy trình hiệu chuẩn", "Assign calibration procedures",
                 fs=5.0))
    o.append(diamond(184, 366, 66, 40,
                     ("Quy trình hiệu chuẩn", "có tồn tại?"),
                     ("Calibration procedure", "exist?"), fs=5.0))
    o.append(box(px, 422, pw, 52,
                 ("Xây dựng quy trình", "hiệu chuẩn"),
                 ("Develop calibration", "procedures"), fs=5.1,
                 fill="#fdf3dc"))

    # Instrument-work lane.
    o.append(box(ex, 32, ew, 46, "Nhận dụng cụ",
                 "Receive instrument"))
    o.append(box(ex, 104, ew, 46, "Kiểm tra tiếp nhận",
                 "Receipt verification"))
    o.append(box(ex, 176, ew, 46, "Hiệu chuẩn trên bàn",
                 "Bench calibration"))
    o.append(box(ex, 248, ew, 46, "Kiểm tra lắp đặt",
                 "Installation verification"))
    o.append(box(ex, 320, ew, 46, "Kiểm tra loop khô",
                 "Dry loop check"))
    o.append(box(ex, 422, ew, 58,
                 ("Hiệu chuẩn tại hiện", "trường (nếu cần)"),
                 ("Field calibration", "(if required)"), fs=5.2,
                 fill="#eaf5ee"))

    # Turnover lane.
    o.append(box(cx, 176, cw, 46, "Đóng danh sách công việc tồn",
                 "Close punchlist", fill="#eaf5ee", fs=5.1))
    o.append(box(cx, 248, cw, 58,
                 ("Hợp nhất phiếu dữ liệu", "cho gói bàn giao"),
                 ("Consolidate data sheets", "for turnover packages"),
                 fill="#eaf5ee", fs=5.1))
    o.append(box(cx, 332, cw, 46, "Hoàn tất trường dữ liệu CMMS",
                 "Complete CMMS data fields", fill="#eaf5ee", fs=5.0))
    o.append(box(cx, 404, cw, 46, "Chuyển dữ liệu vào CMMS",
                 "Transfer data to CMMS", fill="#eaf5ee", fs=5.1))

    # Planning arrows and the information-source side arrow.
    o.append(_arrow(184, 78, 184, 102, sw=0.9, head=head))
    o.append(_line(118, 132, 104, 132, sw=0.9))
    o.append(_line(104, 132, 104, 218, sw=0.9))
    o.append(_arrow(104, 218, 100, 218, sw=0.9, head=head))
    o.append(_arrow(184, 160, 184, 186, sw=0.9, head=head))
    o.append(_arrow(184, 246, 184, 266, sw=0.9, head=head))
    o.append(_arrow(184, 316, 184, 324, sw=0.9, head=head))

    # Decision branches.
    o.append(T(258, 354, "Yes", 5.2, anchor="start", color=GREEN,
               weight="600"))
    o.append(_line(250, 366, 262, 366, sw=0.9, color=GREEN))
    o.append(_line(262, 366, 262, 451, sw=0.9, color=GREEN))
    o.append(_arrow(262, 451, 276, 451, sw=0.9, color=GREEN, head=head))
    o.append(T(194, 414, "No", 5.2, anchor="start", color="#b03a2e",
               weight="600"))
    o.append(_arrow(184, 406, 184, 420, sw=0.9,
                    color="#b03a2e", head=head))
    o.append(_arrow(250, 448, 276, 451, sw=0.9, head=head))

    # Train -> receipt verification, then the instrument-work sequence.
    o.append(_line(250, 217, 264, 217, sw=0.9))
    o.append(_line(264, 217, 264, 127, sw=0.9))
    o.append(_arrow(264, 127, 276, 127, sw=0.9, head=head))
    o.append(_arrow(350, 78, 350, 102, sw=0.9, head=head))
    o.append(_arrow(350, 150, 350, 174, sw=0.9, head=head))
    o.append(_arrow(350, 222, 350, 246, sw=0.9, head=head))
    o.append(_arrow(350, 294, 350, 318, sw=0.9, head=head))
    o.append(_arrow(350, 366, 350, 420, sw=0.9, head=head))

    # Field calibration -> punchlist -> CMMS turnover.
    o.append(_line(422, 451, 474, 451, sw=0.9))
    o.append(_line(474, 451, 474, 199, sw=0.9))
    o.append(_arrow(474, 199, 496, 199, sw=0.9, head=head))
    o.append(_arrow(580, 222, 580, 246, sw=0.9, head=head))
    o.append(_arrow(580, 306, 580, 330, sw=0.9, head=head))
    o.append(_arrow(580, 378, 580, 402, sw=0.9, head=head))

    o.append(T(340, 502,
               "Trình tự kiểm định dụng cụ — từ lập kế hoạch đến bàn giao dữ liệu",
               5.4, color=GREY))
    o.append(T(340, 512,
               "Instrument commissioning — from planning to data turnover",
               5.2, color=GREY))

    return _fig(
        svg(680, 520, "".join(o),
            esc("Sơ đồ kiểm định dụng cụ — Instrument commissioning flowchart")),
        "Hình 32-1: Lưu đồ kiểm định dụng cụ",
        "Figure 32-1: Instrument Commissioning Flowchart",
        "Lưu đồ bốn cột gồm nguồn thông tin lập kế hoạch, lập kế hoạch kiểm định, "
        "công việc dụng cụ và bàn giao CMMS. Tải dữ liệu ban đầu dẫn đến gán yêu cầu "
        "thử nghiệm và quy trình loop khô, đào tạo Đội kiểm định dụng cụ, gán quy trình "
        "hiệu chuẩn, rồi quyết định Calibration procedure exist. Nhánh Yes đi thẳng tới "
        "Hiệu chuẩn tại hiện trường nếu cần; nhánh No đi qua Xây dựng quy trình hiệu "
        "chuẩn. Nhận dụng cụ, Kiểm tra tiếp nhận, Hiệu chuẩn trên bàn, Kiểm tra lắp đặt "
        "và Kiểm tra loop khô cũng dẫn tới Hiệu chuẩn tại hiện trường. Từ đó đi tới "
        "Đóng danh sách công việc tồn, Hợp nhất phiếu dữ liệu cho gói bàn giao, Hoàn tất "
        "trường dữ liệu CMMS và Chuyển dữ liệu vào CMMS",
        "Four-lane flowchart with a planning information source, planning lane, "
        "instrument-work lane and CMMS turnover lane. Initial data load leads to "
        "assign test requirements and dry loop procedures, train Instrument "
        "Qualification Team, assign calibration procedures and the decision "
        "Calibration procedure exist. The Yes branch goes directly to Field "
        "calibration (if required); the No branch passes through Develop calibration "
        "procedures. Receive instrument, Receipt verification, Bench calibration, "
        "Installation verification and Dry loop check also lead to Field calibration "
        "(if required), then Close punchlist, Consolidate data sheets for turnover "
        "packages, Complete CMMS data fields and Transfer data to CMMS")
