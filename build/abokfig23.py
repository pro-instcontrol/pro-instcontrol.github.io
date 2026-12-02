# -*- coding: utf-8 -*-
"""Vector figures 23-1 to 23-8 for ABOK Unit 23, Digital Communications.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 297-304 / printed pp. 303-310.  The eight printed drawings are
redrawn as clean SVG vector art with bilingual VI/EN labels; no raster
images are used.  Every callable returns the standard five-tuple through
``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, PAPER, _arrow, _circle, _defs,
                  _fig, _line, _path, _poly, _rect, _txt, svg)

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


def BL(x, y, vi, en, fs=6.0, gap=8.0, anchor="middle"):
    """Bilingual label: VI above, EN below."""
    return (T(x, y, vi, fs, anchor=anchor)
            + T(x, y + gap, en, fs, anchor=anchor, color=GREY))


def _defs_u(tag):
    """vfig defs with ids namespaced so every figure has unique ids."""
    d = _defs()
    for a, b in (("a6", tag + "_a6"), ("a7", tag + "_a7"),
                 ("h6", tag + "_h6"), ("h7", tag + "_h7")):
        d = d.replace('"%s"' % a, '"%s"' % b)
    return d


def _carrow(d, tag, sw=1.4, color=INK, dash=""):
    """A stroked Bezier path carrying the figure's own arrowhead."""
    return _path(d, sw=sw, color=color, dash=dash).replace(
        "/>", ' marker-end="url(#%s_a6)"/>' % tag, 1)


def _vtext(x, y, s, size=6, color="#ffffff"):
    """White text rotated minus ninety degrees about its own origin."""
    return T(x, y, s, size, color=color, weight="600").replace(
        "<text ", '<text transform="rotate(-90 %s %s)" ' % (x, y), 1)


def _finish(h, body, cap_vi, cap_en, aria_vi, aria_en):
    return _fig(svg(680, h, "".join(body), esc(aria_vi + " — " + aria_en)),
                cap_vi, cap_en, aria_vi, aria_en)


def _module(x, y, w=34, h=56):
    """Lavender terminal-block I/O module with three white terminal rows."""
    o = [_rect(x, y, w, h, fill="#b6b2d2", sw=1.0)]
    o.append(_rect(x + 3, y + 3, w - 6, 5, fill="#cecbe4", sw=0.6))
    for i in range(3):
        yy = y + 13 + i * 13
        o.append(_rect(x + 5, yy, w - 10, 8, fill="#f7f6f1", sw=0.6))
        for dx in (w / 2.0 - 5, w / 2.0 + 5):
            o.append(_circle(x + dx, yy + 4, 2.0, fill="#8b8b9b", sw=0.5))
    o.append(_rect(x + w / 2.0 - 3, y + h - 7, 6, 5,
                   fill="#f7f6f1", sw=0.5))
    return "".join(o)


def _hub(x, y, w=40, h=40):
    """Green industrial switch or hub with a pink top face and a dark base."""
    o = [_rect(x, y + 8, w, h - 8, fill=GREEN, sw=1.0)]
    o.append(_poly([(x + 2, y + 8), (x + 7, y), (x + w - 7, y),
                    (x + w - 2, y + 8)], fill="#e8b9d0", sw=0.8,
                   close=True))
    o.append(_rect(x - 3, y + h - 5, w + 6, 5, fill="#3f7a51", sw=0.8))
    for i in range(3):
        o.append(_rect(x + 6 + i * 10, y + 16, 6, 6,
                       fill="#dcebdc", sw=0.6))
    return "".join(o)


def _mobile(cx, top):
    """Small green mobile or robot node on two wheels."""
    o = [_rect(cx - 11, top, 22, 30, fill=GREEN,
               sw=1.0)]
    o.append(_rect(cx - 8, top + 5, 16, 12, fill="#dcebdc", sw=0.6))
    o.append(_circle(cx - 12, top + 32, 4, fill="#444444", sw=0.6))
    o.append(_circle(cx + 12, top + 32, 4, fill="#444444", sw=0.6))
    return "".join(o)


def _arc(x, y):
    """One small right-facing radio-wave arc."""
    return _path("M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f"
                 % (x, y, x + 6, y + 5, x, y + 11), sw=1.0)


# ------------------------------------------------------------------ 23-1
@_reg
def fig_f231():
    """Figure 23-1 · Network Layers."""
    tag = "f231"
    o = [_defs_u(tag)]
    o.append(T(340, 14, "Các lớp mạng / Network Layers", 8, weight="600"))

    for x, vi_user, en_user, vi_opc, en_opc, ox in (
            (70, "Lớp người dùng máy khách", "CLIENT USER LAYER",
             "Máy khách OPC", "OPC CLIENT", 86),
            (420, "Lớp người dùng máy chủ", "SERVER USER LAYER",
             "Máy chủ OPC", "OPC SERVER", 436)):
        o.append(_rect(x, 26, 190, 60, fill=PAPER, sw=1.2))
        o.append(T(x + 95, 44, vi_user, 6.3, weight="600"))
        o.append(T(x + 95, 54, en_user, 6.0, color=GREY))
        o.append(_rect(ox, 58, 100, 22, fill="#ffffff", sw=1.1))
        o.append(T(ox + 50, 67, vi_opc, 5.6, weight="600"))
        o.append(T(ox + 50, 75, en_opc, 5.5, color=GREY))

    # Four bold curved arrows between the OPC boxes and the two APPLICATION
    # boxes: two descend into each stack and two rise out of it.
    for cx, down in ((110, True), (160, False), (460, True), (510, False)):
        if down:
            o.append(_carrow("M%d,80 C%d,86 %d,92 %d,99"
                             % (cx, cx - 6, cx + 6, cx), tag, sw=2.4))
        else:
            o.append(_carrow("M%d,99 C%d,92 %d,86 %d,80"
                             % (cx, cx + 6, cx - 6, cx), tag, sw=2.4))

    layers = (
        ("Ứng dụng", "APPLICATION"),
        ("Trình bày", "PRESENTATION"),
        ("Phiên", "SESSION"),
        ("Vận chuyển", "TRANSPORT"),
        ("Mạng", "NETWORK"),
        ("Liên kết dữ liệu", "DATA LINK"),
        ("Vật lý", "PHYSICAL"),
    )
    for i, (vi, en) in enumerate(layers):
        yy = 100 + i * 22
        for x in (70, 420):
            o.append(_rect(x, yy, 190, 22, fill="#ffffff", sw=1.1))
            o.append(T(x + 95, yy + 9, vi, 5.8, weight="600"))
            o.append(T(x + 95, yy + 17, en, 5.5, color=GREY))

    o.append(_path("M332,100 C326,128 326,150 334,177 "
                   "C326,204 326,228 332,254 L348,254 "
                   "C354,228 354,204 346,177 "
                   "C354,150 354,128 348,100 Z", fill=INK, sw=0))
    o.append(_vtext(335.5, 177, "7 LỚP ISO/OSI", 5.8))
    o.append(_vtext(344.5, 177, "ISO/OSI 7-LAYERS", 5.8))

    o.append(_path("M165,254 C165,268 240,272 310,272", sw=2.6))
    o.append(_path("M515,254 C515,268 440,272 370,272", sw=2.6))
    o.append(_rect(310, 266, 60, 12, fill="#c9c9c9", sw=0.9))
    o.append(_arrow(250, 292, 430, 292, sw=1.6, head=tag + "_a6"))
    o.append(_arrow(430, 292, 250, 292, sw=1.6, head=tag + "_a6"))
    o.append(T(340, 308, "Luồng dữ liệu / DATA FLOW", 6.8, weight="600"))

    return _finish(
        322, o,
        "Hình 23-1 · Các lớp mạng",
        "Figure 23-1 · Network Layers",
        "Hai chồng giao thức song song, bên trái là người dùng máy khách với OPC client, "
        "bên phải là người dùng máy chủ với OPC server; mỗi chồng có bảy lớp từ ứng dụng, "
        "trình bày, phiên, vận chuyển, mạng, liên kết dữ liệu đến vật lý, với bốn mũi tên "
        "cong giữa OPC và ứng dụng, thanh dọc ISO/OSI giữa hai chồng, khung mạng vật lý "
        "ở dưới và mũi tên hai đầu chỉ luồng dữ liệu",
        "Two mirrored protocol stacks, client with OPC client on the left and server "
        "with OPC server on the right; each has seven layers from application, "
        "presentation, session, transport, network and data link down to physical, "
        "with four curved arrows between OPC and application, a central ISO/OSI bar, "
        "a grey physical network box below and a double-headed data flow arrow")


# ------------------------------------------------------------------ 23-2
@_reg
def fig_f232():
    """Figure 23-2 · Star Network Topology."""
    tag = "f232"
    o = [_defs_u(tag)]
    o.append(T(340, 14,
               "Cấu trúc liên kết mạng hình sao / Star Network Topology",
               8, weight="600"))
    o.append(_hub(126, 112))
    for mx, my in ((338, 34), (510, 100), (338, 166)):
        o.append(_module(mx, my))
    o.append(_path("M166,124 C240,120 300,112 352,90", sw=3.0))
    o.append(_path("M166,132 C270,128 410,138 514,140", sw=3.0))
    o.append(_path("M166,140 C240,156 300,174 352,168", sw=3.0))
    o.append(T(228, 82, "Hình sao", 6.2, color=GREY))
    o.append(T(228, 92, "STAR", 8, weight="600"))
    o.append(T(146, 174, "Bộ chuyển mạch", 6.0, weight="600"))
    o.append(T(146, 182, "Switch / hub", 5.5, color=GREY))
    o.append(T(527, 168, "Thiết bị từ xa", 5.6, color=GREY))
    o.append(T(527, 176, "Remote device", 5.5, color=GREY))
    o.append(T(355, 230, "Thiết bị từ xa", 5.6, color=GREY))
    o.append(T(355, 238, "Remote device", 5.5, color=GREY))
    o.append(T(300, 202, "Nhánh nối / Spokes", 5.5, color=GREY))

    return _finish(
        250, o,
        "Hình 23-2 · Cấu trúc liên kết mạng hình sao",
        "Figure 23-2 · Star Network Topology",
        "Một bộ chuyển mạch hoặc tập trung tâm màu xanh lục ở bên trái nối ba thiết bị "
        "từ xa ở phía trên, bên phải và phía dưới bằng ba nhánh cong đậm, không phân nhánh "
        "hay giao nhau; nhãn STAR ở bên trái của bộ chuyển mạch",
        "A green switch or hub at the left connects three remote devices above, right "
        "and below with three thick unbranched, non-crossing spokes; the STAR label "
        "sits to the left of the hub")


# ------------------------------------------------------------------ 23-3
@_reg
def fig_f233():
    """Figure 23-3 · Multidrop Network Topology."""
    tag = "f233"
    o = [_defs_u(tag)]
    o.append(T(340, 14,
               "Cấu trúc liên kết mạng đa nhánh / Multidrop Network Topology",
               8, weight="600"))
    for mx in (120, 250, 380, 510):
        o.append(_module(mx, 32, w=36, h=58))
    o.append(_line(80, 126, 600, 126, sw=3.2))
    for cx in (138, 268, 398, 528):
        o.append(_line(cx, 90, cx, 126, sw=2.6))
        o.append(_rect(cx - 4, 122, 8, 8, fill=INK, sw=0))
    o.append(T(120, 110, "Nhánh rẽ / Drops", 5.5, color=GREY))
    o.append(T(480, 110, "Cáp chính / Trunk", 5.5, color=GREY))
    o.append(T(340, 142, "Đa nhánh", 6.0, color=GREY))
    o.append(T(340, 152, "MULTIDROP", 8, weight="600"))

    return _finish(
        170, o,
        "Hình 23-3 · Cấu trúc liên kết mạng đa nhánh",
        "Figure 23-3 · Multidrop Network Topology",
        "Bốn mô-đun giống nhau xếp thành một hàng ngang, mỗi mô-đun có một nhánh rẽ đứng "
        "xuống cáp chính nằm ngang và kết thúc tại điểm nối chữ T đậm; cáp chính vượt quá "
        "hai mô-đun ngoài cùng, nhãn MULTIDROP ở giữa phía dưới cáp",
        "Four identical modules in one horizontal row, each with a short vertical drop "
        "to the thick horizontal trunk ending in a solid T-junction; the trunk extends "
        "past the outermost modules, with the MULTIDROP label centred below it")


# ------------------------------------------------------------------ 23-4
@_reg
def fig_f234():
    """Figure 23-4 · Daisy-chain Topology."""
    tag = "f234"
    o = [_defs_u(tag)]
    o.append(T(340, 14,
               "Cấu trúc liên kết chuỗi nối tiếp / Daisy-chain Topology",
               8, weight="600"))
    for mx in (120, 250, 380, 510):
        o.append(_module(mx, 32, w=36, h=58))
    o.append(_path("M70,128 C96,128 120,110 138,90", sw=3.2))
    for xa, xb in ((138, 268), (268, 398), (398, 528)):
        o.append(_path("M%d,90 C%d,148 %d,148 %d,90"
                       % (xa, xa + 16, xb - 16, xb), sw=3.2))
    o.append(T(340, 166, "Chuỗi nối tiếp", 6.0, color=GREY))
    o.append(T(340, 177, "DAISY CHAIN", 8, weight="600"))

    return _finish(
        196, o,
        "Hình 23-4 · Cấu trúc liên kết chuỗi nối tiếp",
        "Figure 23-4 · Daisy-chain Topology",
        "Bốn mô-đun giống nhau xếp hàng ngang được luồn bằng một sợi cáp đậm duy nhất: "
        "một đầu cáp hở ở bên trái vào mô-đun thứ nhất, giữa các cặp mô-đun cáp võng xuống "
        "thành ba vòng hình chữ U, không có mũi tên hay cáp chính; nhãn DAISY CHAIN ở dưới",
        "Four identical modules in a row threaded by one thick cable: a loose left end "
        "enters the first module, and between each adjacent pair the cable dips into a "
        "downward U-shaped scallop, three scallops in all, with no arrowheads or trunk "
        "and the DAISY CHAIN label below")


# ------------------------------------------------------------------ 23-5
@_reg
def fig_f235():
    """Figure 23-5 · Ring Network Topology."""
    tag = "f235"
    o = [_defs_u(tag)]
    o.append(T(340, 14,
               "Cấu trúc liên kết mạng vòng / Ring Network Topology",
               8, weight="600"))
    o.append(_hub(120, 118))
    for mx, my in ((320, 36), (500, 112), (320, 194)):
        o.append(_module(mx, my))
    o.append(_path("M160,132 C220,126 270,104 332,94 "
                   "C390,112 445,130 500,141 "
                   "C480,178 420,220 344,248 "
                   "C260,246 185,200 160,148 Z", sw=3.2))
    for d in ("M400,117 C410,119 418,122 425,125",
              "M465,165 C460,170 455,174 450,178",
              "M250,230 C240,227 232,224 225,220",
              "M205,113 C214,110 222,108 230,107"):
        o.append(_carrow(d, tag, sw=1.2))
    o.append(T(568, 50, "Vòng", 6.0, color=GREY))
    o.append(T(568, 60, "RING", 8, weight="600"))
    o.append(T(140, 180, "Bộ chuyển mạch", 5.8, weight="600"))
    o.append(T(140, 188, "Hub", 5.5, color=GREY))
    o.append(T(520, 90, "Thiết bị từ xa", 5.6, color=GREY))
    o.append(T(520, 98, "Remote device", 5.5, color=GREY))

    return _finish(
        270, o,
        "Hình 23-5 · Cấu trúc liên kết mạng vòng",
        "Figure 23-5 · Ring Network Topology",
        "Bốn nút gồm một thiết bị xanh lục và ba mô-đun được nối bởi một vòng khép kín "
        "cong thành hình thoi bo tròn đi qua cả bốn nút; các mũi tên nhỏ tại điểm nối chỉ "
        "một chiều lưu thông, nhãn RING ở góc trên bên phải",
        "Four nodes, one green device and three modules, joined by a single closed loop "
        "curved into a rounded diamond through all four nodes; small arrowheads at the "
        "junctions indicate one direction of circulation, with the RING label at upper right")


# ------------------------------------------------------------------ 23-6
@_reg
def fig_f236():
    """Figure 23-6 · Dual Redundant Counter-rotating Ring Topology."""
    tag = "f236"
    o = [_defs_u(tag)]
    o.append(T(340, 14,
               "Vòng kép dự phòng quay ngược chiều / "
               "Dual Redundant Counter-rotating Ring",
               8, weight="600"))
    o.append(_hub(120, 126))
    for mx, my in ((330, 42), (500, 118), (330, 206)):
        o.append(_module(mx, my))
    o.append(_path("M160,138 C215,130 270,104 338,78 "
                   "C395,104 450,128 505,142 "
                   "C478,185 420,222 344,244 "
                   "C258,240 185,196 160,152 Z", sw=2.4))
    o.append(_path("M163,146 C218,140 272,116 338,92 "
                   "C390,114 442,136 500,148 "
                   "C472,183 415,214 342,234 "
                   "C262,230 192,188 163,160 Z", sw=2.4))
    for d in ("M270,88 C285,82 300,78 316,74",
              "M455,118 C470,124 482,132 494,138",
              "M400,246 C385,250 370,252 356,253",
              "M205,192 C190,183 178,174 170,166"):
        o.append(_carrow(d, tag, sw=1.0))
    for d in ("M350,100 C338,104 326,108 314,114",
              "M470,158 C458,166 446,172 434,178",
              "M390,228 C402,226 414,222 424,218",
              "M215,150 C228,144 240,138 252,134"):
        o.append(_carrow(d, tag, sw=1.0))
    o.append(T(566, 40, "Vòng kép dự phòng quay ngược chiều", 5.8,
               color=GREY))
    o.append(T(566, 50, "Dual/Redundant/", 8, weight="600"))
    o.append(T(566, 60, "Counter-Rotating", 8, weight="600"))
    o.append(T(566, 70, "RING", 8, weight="600"))
    o.append(T(140, 190, "Bộ chuyển mạch", 5.8, weight="600"))
    o.append(T(140, 198, "Hub", 5.5, color=GREY))
    o.append(T(520, 96, "Thiết bị từ xa", 5.6, color=GREY))
    o.append(T(520, 104, "Remote device", 5.5, color=GREY))

    return _finish(
        270, o,
        "Hình 23-6 · Cấu trúc liên kết vòng kép dự phòng quay ngược chiều",
        "Figure 23-6 · Dual Redundant Counter-rotating Ring Topology",
        "Cùng bốn nút như hình vòng đơn nhưng được nối bằng hai vòng khép kín đồng tâm "
        "ở ngoài và ở trong; các mũi tên mảnh ngoài vòng và giữa hai vòng chỉ hai chiều "
        "đi ngược nhau, nhãn ba dòng Dual/Redundant/Counter-Rotating RING ở góc trên bên phải",
        "The same four nodes as the single ring joined by two concentric closed loops, "
        "outer and inner; thin arrows outside and between the loops show the opposite "
        "travel directions, with a three-line Dual/Redundant/Counter-Rotating RING "
        "label at upper right")


# ------------------------------------------------------------------ 23-7
@_reg
def fig_f237():
    """Figure 23-7 · Mesh Network Topology."""
    tag = "f237"
    o = [_defs_u(tag)]
    o.append(T(340, 14,
               "Cấu trúc liên kết mạng lưới / Mesh Network Topology",
               8, weight="600"))
    o.append(_hub(120, 124))
    for mx, my in ((330, 40), (500, 118), (330, 204)):
        o.append(_module(mx, my))
    for d in ("M160,130 C220,110 270,80 338,66",
              "M160,136 C260,132 400,136 505,138",
              "M160,142 C220,185 270,220 338,232",
              "M344,66 C400,90 460,112 505,130",
              "M338,72 C338,120 338,180 338,228",
              "M505,146 C470,190 410,224 344,232"):
        o.append(_path(d, sw=2.4))
    o.append(T(568, 50, "Lưới (mesh)", 6.0, color=GREY))
    o.append(T(568, 60, "MESH", 8, weight="600"))
    o.append(T(140, 186, "Bộ chuyển mạch", 5.8, weight="600"))
    o.append(T(140, 194, "Hub", 5.5, color=GREY))
    o.append(T(520, 94, "Thiết bị từ xa", 5.6, color=GREY))
    o.append(T(520, 102, "Remote device", 5.5, color=GREY))

    return _finish(
        270, o,
        "Hình 23-7 · Cấu trúc liên kết mạng lưới",
        "Figure 23-7 · Mesh Network Topology",
        "Bốn nút được nối thành đồ thị đầy đủ: mọi cặp nút đều có một liên kết đậm riêng, "
        "sáu liên kết cắt nhau gần tâm, không có mũi tên; nhãn MESH ở góc trên bên phải",
        "Four nodes joined as a complete graph: every pair has its own thick link, six "
        "links crossing near the centre with no arrowheads, and the MESH label at upper right")


# ------------------------------------------------------------------ 23-8
@_reg
def fig_f238():
    """Figure 23-8 · Wireless Mesh Network."""
    tag = "f238"
    o = [_defs_u(tag)]
    o.append(T(340, 14,
               "Cấu trúc mạng lưới không dây / Wireless Mesh Network",
               8, weight="600"))

    # Grey rack gateway with two vertical antennas.
    o.append(_rect(56, 158, 100, 30, fill="#c9c9c9", sw=1.0))
    for i in range(8):
        o.append(_line(62 + i * 11, 162, 62 + i * 11, 182,
                       sw=0.8, color="#888888"))
    o.append(_rect(124, 188, 36, 6, fill="#444444", sw=0.8))
    o.append(_line(132, 158, 132, 116, sw=2.0))
    o.append(_line(142, 158, 142, 110, sw=2.0))

    # Five remote nodes.
    o.append(_circle(270, 106, 11, fill=BLUE, sw=1.0))
    o.append(_rect(266, 117, 8, 8, fill="#9a7b3f", sw=0.8))
    o.append(_poly([(400, 58), (382, 86), (418, 86)],
                   fill="#d9a441", sw=1.0, close=True))
    o.append(_rect(390, 86, 20, 4, fill="#8a6a2f", sw=0.8))
    o.append(_circle(555, 92, 14, fill="#9ec6df", sw=1.0, color=BLUE))
    o.append(_path("M543,88 Q555,82 567,88", sw=0.8, color=BLUE))
    o.append(_path("M543,96 Q555,102 567,96", sw=0.8, color=BLUE))
    o.append(_mobile(342, 196))
    o.append(_mobile(532, 196))

    for x, y in ((196, 124), (214, 120), (232, 116),
                 (292, 86), (310, 82), (328, 78),
                 (446, 78), (466, 82), (486, 86),
                 (282, 142), (300, 152), (318, 162),
                 (372, 126), (384, 140), (396, 154),
                 (540, 124), (540, 138), (540, 152),
                 (170, 186), (206, 192), (242, 198),
                 (392, 198), (430, 204), (468, 200)):
        o.append(_arc(x, y))

    o.append(T(196, 44, "Mạng lưới không dây", 6.0, color=GREY))
    o.append(T(196, 54, "Wireless Mesh", 8, weight="600"))
    o.append(T(196, 64, "Network", 8, weight="600"))
    o.append(T(104, 208, "Cổng / Gateway", 5.5, color=GREY))
    o.append(T(270, 136, "Cảm biến / Sensor", 5.5, color=GREY))
    o.append(T(400, 98, "Ăng-ten / Antenna", 5.5, color=GREY))
    o.append(T(555, 118, "Nút / Globe node", 5.5, color=GREY))
    o.append(T(342, 240, "Thiết bị di động / Mobile", 5.5, color=GREY))
    o.append(T(532, 240, "Thiết bị di động / Mobile", 5.5, color=GREY))

    return _finish(
        260, o,
        "Hình 23-8 · Mạng lưới không dây",
        "Figure 23-8 · Wireless Mesh Network",
        "Bên trái là cổng dạng giá xám có đế tối và hai ăn-ten đứng; năm nút từ xa gồm "
        "cảm biến xanh, bộ ăn-ten tam giác vàng, nút hình cầu xanh và hai thiết bị di động "
        "xanh lục được bao quanh bằng nhiều vòng sóng vô tuyến nhỏ, không có đường nối đậm; "
        "nhãn Wireless Mesh Network ở góc trên bên trái",
        "A grey rack gateway with a dark base and two vertical antennas at the left; "
        "five remote nodes, a blue sensor, a golden triangular antenna rig, a blue globe "
        "node and two green mobile nodes, surrounded by many small radio-wave arcs with "
        "no solid links, and the Wireless Mesh Network label at upper left")
