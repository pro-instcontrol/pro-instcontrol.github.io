# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 4, Control Valves (PDF pp. 59-69).

All nine printed figures are redrawn as simplified, labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig(). Printed
callouts and model lines stay in English; captions and aria labels are localized.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _fig, _line, _path, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


def _aria(vi, en):
    return vi.replace("&amp;", "&") + " — " + en.replace("&amp;", "&")


def _finish(h, body, vi, en):
    return _fig(svg(680, h, "".join(body), esc(_aria(vi, en))), vi, en, vi, en)


def _bolt(x, y):
    return (_circle(x, y, 5, fill="#ffffff", sw=1.0)
            + _line(x - 3, y - 1, x + 3, y + 1, sw=0.9)
            + _line(x - 3, y + 1, x + 3, y - 1, sw=0.9))


def _spring(x, y0, y1, half=20, step=12, color=INK):
    pts = []
    y = y0
    side = -1
    while y < y1:
        pts.append((x + side * half, y))
        side = -side
        y += step
    pts.append((x, y1))
    return _poly(pts, sw=1.5, color=color)


@_reg
def fig_f401():
    """Figure 4-1 · Segmental ball valve cross section."""
    o = [_defs()]
    o.append(_rect(80, 96, 460, 118, fill="#f7f9fa", sw=1.4))
    o.append(_rect(80, 96, 34, 118, fill="#e9edf0", sw=1.2))
    o.append(_rect(506, 96, 34, 118, fill="#e9edf0", sw=1.2))
    for y in (104, 206):
        o.append(_bolt(97, y))
        o.append(_bolt(523, y))
    o.append(_circle(330, 155, 68, fill="#e8eef4", sw=1.3))
    o.append(_path("M330,155 L398,106 L398,204 Z", fill="#ffffff", sw=1.1))
    o.append(_path("M330,155 L398,106 L398,204", sw=1.1, color=RED))
    o.append(_circle(330, 155, 17, fill="#d9e2ea", sw=1.1))
    o.append(_circle(330, 155, 8, fill="#ffffff", sw=1.0))
    o.append(_rect(452, 112, 14, 86, fill="#f6e6c8", sw=1.1))
    o.append(_arrow(110, 155, 240, 155, color=BLUE, sw=1.3))
    o.append(_arrow(420, 155, 500, 155, color=BLUE, sw=1.3))
    o.append(_txt(88, 84, "Body", 8.0, anchor="start"))
    o.append(_txt(318, 246, "Segmental ball", 8.0))
    o.append(_txt(470, 104, "V groove", 7.6, anchor="start"))
    o.append(_txt(494, 240, "Seat", 7.6, anchor="start"))
    o.append(_txt(340, 282, "Simplified vector — courtesy: Masoneilan/Dresser",
                  7.2, color=GREY))
    return _finish(300, o,
        "Hình 4-1 · Mặt cắt van bi đoạn với đoạn cầu một phần ba và rãnh chữ V "
        "(nguồn: Masoneilan/Dresser).",
        "Figure 4-1 · Segmental ball valve cross section with a one-third ball segment and "
        "V groove (courtesy: Masoneilan/Dresser).")


@_reg
def fig_f402():
    """Figure 4-2 · Butterfly valve."""
    o = [_defs()]
    o.append(_rect(100, 132, 480, 76, fill="#f7f9fa", sw=1.3))
    o.append(_rect(250, 88, 180, 164, fill="#eef3f7", sw=1.3))
    for x in (258, 422):
        o.append(_rect(x, 78, 14, 184, fill="#e4e9ed", sw=1.1))
        for y in (86, 252):
            o.append(_bolt(x + 7, y))
    o.append(_path("M330,132 C350,160 350,180 330,208 C310,180 310,160 330,132 Z",
                   fill="#d7e0e8", sw=1.2))
    o.append(_path("M330,134 C348,160 348,178 330,206", sw=1.6, color=INK))
    o.append(_circle(330, 170, 8, fill="#ffffff", sw=1.1))
    o.append(_line(330, 88, 330, 132, sw=1.2))
    o.append(_arrow(120, 170, 240, 170, color=BLUE, sw=1.3))
    o.append(_arrow(440, 170, 560, 170, color=BLUE, sw=1.3))
    o.append(_txt(340, 236, "S-shaped disc", 7.8))
    o.append(_txt(452, 118, "Push-in liner", 7.4, anchor="start"))
    o.append(_txt(340, 292, "LINE FLANGES ANCHOR PUSH-IN LINER.", 7.2, color=GREY))
    o.append(_txt(340, 306, "SOURCE: MASONEILAN/DRESSER", 7.2, color=GREY))
    return _finish(325, o,
        "Hình 4-2 · Van bướm với đĩa hình chữ S và lớp lót ép; giữ nguyên ghi chú nguồn "
        "Masoneilan/Dresser.",
        "Figure 4-2 · Butterfly valve with an S-shaped disc and push-in liner; the printed "
        "Masoneilan/Dresser source note is retained.")


@_reg
def fig_f403():
    """Figure 4-3 · Eccentric control valve."""
    o = [_defs()]
    o.append(_path("M80,88 L470,88 C510,90 540,110 560,145 L580,170 L580,220 "
                   "C540,250 500,262 470,262 L80,262 Z", fill="#f7f9fa", sw=1.4))
    o.append(_rect(96, 120, 18, 110, fill="#e4e9ed", sw=1.1))
    o.append(_rect(210, 116, 22, 118, fill="#e9edf0", sw=1.1))
    o.append(_rect(232, 138, 16, 74, fill="#f6e6c8", sw=1.1))
    o.append(_path("M248,150 C300,152 350,130 410,106 C420,102 428,110 420,120 "
                   "L330,198 C300,216 270,212 248,200 Z", fill="#e5ebf1", sw=1.3))
    o.append(_circle(432, 200, 26, fill="#dfe7ee", sw=1.2))
    o.append(_circle(432, 200, 7, fill="#ffffff", sw=1.0))
    o.append(_circle(410, 172, 5, fill="#ffffff", sw=1.0))
    o.append(_line(410, 172, 470, 152, sw=0.9))
    o.append(_line(432, 200, 492, 226, sw=0.9))
    o.append(_path("M432,232 A32,32 0 0,0 392,230", sw=1.0, color=BLUE))
    o.append(_txt(250, 106, "SEAT", 7.8))
    o.append(_txt(480, 148, "PLUG CENTERS", 7.6, anchor="start"))
    o.append(_txt(496, 230, "SHAFT CENTER", 7.6, anchor="start"))
    o.append(_txt(378, 250, "OPEN", 7.4))
    o.append(_txt(448, 250, "CLOSED", 7.4))
    o.append(_txt(400, 272, "50o", 7.6, color=BLUE))
    return _finish(295, o,
        "Hình 4-3 · Van đĩa lệch với tâm nút và tâm trục khác nhau, góc mở 50°.",
        "Figure 4-3 · Eccentric control valve with offset plug and shaft centers and a 50° "
        "opening angle.")


@_reg
def fig_f404():
    """Figure 4-4 · Post-guided control valve."""
    o = [_defs()]
    o.append(_rect(150, 222, 380, 54, fill="#f7f9fa", sw=1.3))
    o.append(_rect(266, 76, 148, 146, fill="#eef3f7", sw=1.3))
    o.append(_rect(318, 34, 44, 44, fill="#e4e9ed", sw=1.2))
    o.append(_rect(300, 148, 80, 78, fill="#ffffff", sw=1.1))
    o.append(_rect(320, 168, 40, 108, fill="#e5ebf1", sw=1.2))
    o.append(_rect(280, 228, 22, 22, fill="#f6e6c8", sw=1.1))
    o.append(_rect(378, 228, 22, 22, fill="#f6e6c8", sw=1.1))
    for y in (96, 108, 120, 132, 144):
        o.append(_line(312, y, 368, y, sw=0.9, color=GREY))
    callouts = [
        (462, 72, "PACKING FOLLOWER", 462, 68, 360, 100),
        (462, 104, "STEM", 462, 100, 340, 60),
        (462, 136, "STEM PACKING", 462, 132, 360, 128),
        (462, 168, "GUIDE BUSHING", 462, 164, 356, 182),
        (462, 200, "PLUG POST", 462, 196, 340, 206),
        (462, 232, "PLUG", 462, 228, 358, 226),
    ]
    for tx, ty, label, lx, ly, px, py in callouts:
        o.append(_txt(tx, ty, label, 7.2, anchor="start"))
        o.append(_line(lx - 4, ly - 2, px, py, sw=0.8, color=GREY))
    o.append(_txt(104, 150, "BODY", 7.6, anchor="start"))
    o.append(_line(150, 148, 268, 118, sw=0.8, color=GREY))
    o.append(_txt(86, 274, "SEAT RING", 7.6, anchor="start"))
    o.append(_line(160, 270, 282, 238, sw=0.8, color=GREY))
    return _finish(300, o,
        "Hình 4-4 · Van điều khiển dẫn hướng bằng chốt, có các nhãn gốc về thân, nắp, đệm "
        "và nút van.",
        "Figure 4-4 · Post-guided control valve with the printed labels for body, packing, "
        "guide bushing, plug post and plug.")


@_reg
def fig_f405():
    """Figure 4-5 · Cage-guided control valve."""
    o = [_defs()]
    o.append(_rect(90, 178, 500, 62, fill="#f7f9fa", sw=1.3))
    o.append(_rect(266, 68, 148, 110, fill="#eef3f7", sw=1.3))
    o.append(_rect(282, 118, 116, 122, fill="#ffffff", sw=1.2))
    o.append(_rect(316, 146, 48, 74, fill="#e5ebf1", sw=1.2))
    o.append(_rect(272, 172, 16, 66, fill="#f6e6c8", sw=1.1))
    o.append(_rect(392, 172, 16, 66, fill="#f6e6c8", sw=1.1))
    for y in (134, 154, 174, 194):
        o.append(_rect(286, y, 12, 10, fill="#dde6ed", sw=0.8))
        o.append(_rect(382, y, 12, 10, fill="#dde6ed", sw=0.8))
    o.append(_arrow(108, 208, 190, 208, color=BLUE, sw=1.2))
    o.append(_arrow(490, 208, 572, 208, color=BLUE, sw=1.2))
    o.append(_txt(78, 76, "BONNET", 7.4, anchor="start"))
    o.append(_line(146, 74, 268, 84, sw=0.8, color=GREY))
    o.append(_txt(78, 122, "BODY", 7.4, anchor="start"))
    o.append(_line(120, 120, 268, 140, sw=0.8, color=GREY))
    o.append(_txt(70, 158, "GUIDE SURFACES", 7.2, anchor="start"))
    o.append(_line(178, 156, 284, 158, sw=0.8, color=GREY))
    o.append(_txt(120, 172, "FLOW IN", 7.2, color=BLUE))
    o.append(_txt(510, 172, "FLOW OUT", 7.2, color=BLUE))
    for ty, label, py in ((72, "STEM", 46), (98, "CAGE", 126),
                          (124, "PLUG (BALANCED)", 180),
                          (150, "WINDOWS FOR CHARACTERIZATION", 154)):
        o.append(_txt(452, ty, label, 7.2, anchor="start"))
        o.append(_line(448, ty - 2, 396 if py < 140 else 388, py, sw=0.8, color=GREY))
    o.append(_txt(452, 274, "SEAT RING", 7.4, anchor="start"))
    o.append(_line(448, 270, 400, 232, sw=0.8, color=GREY))
    return _finish(300, o,
        "Hình 4-5 · Van điều khiển dẫn hướng bằng lồng, nút cân bằng và cửa sổ đặc tính "
        "lưu lượng.",
        "Figure 4-5 · Cage-guided control valve with a balanced plug and windows for "
        "characterization.")


@_reg
def fig_f406():
    """Figure 4-6 · Pressure drop and recovery through a restriction."""
    o = [_defs()]
    o.append(_line(100, 78, 250, 78, sw=1.5))
    pts = [(250, 78), (268, 80), (280, 100), (296, 168), (312, 226), (330, 250),
           (348, 240), (368, 204), (396, 172), (430, 154), (470, 148), (600, 148)]
    o.append(_poly(pts, sw=2.0, color=INK))
    o.append(_line(470, 148, 600, 148, sw=1.5))
    o.append(_line(280, 250, 400, 250, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(180, 114, 430, 114, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(180, 184, 430, 184, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(96, 78, 96, 250, sw=1.0))
    o.append(_line(92, 78, 100, 78, sw=1.0))
    o.append(_line(92, 250, 100, 250, sw=1.0))
    o.append(_line(624, 78, 624, 148, sw=1.0))
    o.append(_line(620, 78, 628, 78, sw=1.0))
    o.append(_line(620, 148, 628, 148, sw=1.0))
    o.append(_poly([(300, 114), (310, 114), (304, 122), (314, 122)], sw=0.9, color=GREY))
    o.append(_poly([(300, 184), (310, 184), (304, 192), (314, 192)], sw=0.9, color=GREY))
    o.append(_txt(180, 68, "Inlet Pressure = P1", 8.0))
    o.append(_txt(520, 138, "Outlet Pressure = P2", 8.0))
    o.append(_txt(340, 274, "Vena Contracta = Pvc", 8.0, color=BLUE))
    o.append(_txt(190, 104, "Vapor Pressure 2", 7.6))
    o.append(_txt(190, 174, "Vapor Pressure 1", 7.6))
    o.append(_txt(86, 170, "P1 − Pvc", 8.0, anchor="end"))
    o.append(_txt(634, 114, "P1 − P2", 8.0, anchor="start"))
    return _finish(300, o,
        "Hình 4-6 · Sụt áp và phục hồi áp suất khi chất lỏng đi qua tiết diện thu hẹp, "
        "với áp suất tới hạn và hai mức áp suất hơi.",
        "Figure 4-6 · Pressure drops and recovery as fluid passes through a restriction, "
        "showing the vena contracta and two vapor-pressure levels.")


@_reg
def fig_f407():
    """Figure 4-7 · Valve trim characteristics."""
    o = [_defs()]
    x0, x1, y0, y1 = 120, 520, 40, 260
    o.append(_rect(x0, y0, x1 - x0, y1 - y0, fill="#ffffff", sw=1.1))
    for i in range(11):
        x = x0 + i * 40
        y = y1 - i * 22
        o.append(_line(x, y0, x, y1, sw=0.6, color="#d8d8d8"))
        o.append(_line(x0, y, x1, y, sw=0.6, color="#d8d8d8"))
    for i in range(6):
        v = i * 20
        x = x0 + (v / 100.0) * (x1 - x0)
        y = y1 - (v / 100.0) * (y1 - y0)
        o.append(_txt(x, y1 + 14, str(v), 6.6, color=GREY))
        o.append(_txt(x0 - 8, y + 2, str(v), 6.6, anchor="end", color=GREY))
    o.append(_line(x0, y1, x1, y0, sw=1.8, color=BLUE))
    ep = []
    R = 50.0
    for i in range(101):
        t = i / 100.0
        cv = 100.0 * (R ** t - 1) / (R - 1)
        ep.append((x0 + t * (x1 - x0), y1 - (cv / 100.0) * (y1 - y0)))
    o.append(_poly(ep, sw=1.8, color=GREEN))
    o.append(_txt(320, 60, "Valve Trim Characteristics", 8.0))
    o.append(_txt(300, 122, "Linear", 7.6, color=BLUE))
    o.append(_txt(414, 216, "Equal Percentage", 7.6, color=GREEN))
    o.append(_txt(320, 292, "Percent Trim Travel", 8.0))
    o.append(_txt(96, 34, "Percent Cv", 8.0, anchor="start"))
    return _finish(310, o,
        "Hình 4-7 · Đặc tính lưu lượng của van: đường tuyến tính và đường phần trăm bằng nhau.",
        "Figure 4-7 · Valve trim characteristics: the linear and equal-percentage curves.")


@_reg
def fig_f408():
    """Figure 4-8 · Direct acting spring/diaphragm actuator."""
    o = [_defs()]
    o.append(_rect(248, 42, 184, 58, fill="#eef3f7", sw=1.4))
    o.append(_path("M248,100 C286,84 394,84 432,100", sw=1.2, color=INK))
    o.append(_line(340, 58, 340, 230, sw=1.4))
    o.append(_spring(340, 100, 204, half=22, step=13))
    o.append(_rect(276, 224, 128, 74, fill="#f7f9fa", sw=1.3))
    o.append(_rect(292, 260, 96, 24, fill="#e5ebf1", sw=1.1))
    o.append(_rect(430, 176, 52, 52, fill="#ffffff", sw=1.1))
    o.append(_circle(446, 196, 6, fill="#ffffff", sw=1.0))
    o.append(_circle(468, 196, 6, fill="#ffffff", sw=1.0))
    o.append(_arrow(482, 222, 482, 238, color=BLUE, sw=1.0))
    o.append(_txt(452, 62, "Diaphragm", 7.2, anchor="start"))
    o.append(_line(448, 60, 424, 68, sw=0.8, color=GREY))
    o.append(_txt(452, 146, "Spring", 7.2, anchor="start"))
    o.append(_line(448, 144, 362, 144, sw=0.8, color=GREY))
    o.append(_txt(452, 244, "Stem", 7.2, anchor="start"))
    o.append(_line(448, 242, 368, 210, sw=0.8, color=GREY))
    o.append(_txt(500, 190, "Limit", 7.0, anchor="start"))
    o.append(_txt(500, 202, "switch", 7.0, anchor="start"))
    o.append(_txt(340, 322, "SERIES 127 DIRECT ACTING", 7.2, color=GREY))
    return _finish(340, o,
        "Hình 4-8 · Cơ cấu chấp hành màng – lò xo tác động thuận, lò xo mở van khi mất áp "
        "khí (nguồn: Norriseal).",
        "Figure 4-8 · Direct acting spring/diaphragm actuator; the spring opens the valve on "
        "loss of air pressure (courtesy: Norriseal).")


@_reg
def fig_f409():
    """Figure 4-9 · Reverse acting spring/diaphragm actuator."""
    o = [_defs()]
    o.append(_rect(248, 42, 184, 58, fill="#eef3f7", sw=1.4))
    o.append(_path("M248,100 C286,116 394,116 432,100", sw=1.2, color=INK))
    o.append(_line(340, 58, 340, 230, sw=1.4))
    o.append(_spring(340, 100, 204, half=22, step=13, color=GREEN))
    o.append(_rect(276, 224, 128, 74, fill="#f7f9fa", sw=1.3))
    o.append(_rect(292, 260, 96, 24, fill="#e5ebf1", sw=1.1))
    o.append(_rect(430, 176, 52, 52, fill="#ffffff", sw=1.1))
    o.append(_circle(446, 196, 6, fill="#ffffff", sw=1.0))
    o.append(_circle(468, 196, 6, fill="#ffffff", sw=1.0))
    o.append(_arrow(482, 238, 482, 222, color=RED, sw=1.0))
    o.append(_txt(452, 62, "Diaphragm", 7.2, anchor="start"))
    o.append(_line(448, 60, 424, 68, sw=0.8, color=GREY))
    o.append(_txt(452, 146, "Spring", 7.2, anchor="start"))
    o.append(_line(448, 144, 362, 144, sw=0.8, color=GREY))
    o.append(_txt(452, 244, "Stem", 7.2, anchor="start"))
    o.append(_line(448, 242, 368, 210, sw=0.8, color=GREY))
    o.append(_txt(500, 190, "Limit", 7.0, anchor="start"))
    o.append(_txt(500, 202, "switch", 7.0, anchor="start"))
    o.append(_txt(340, 322, "SERIES 137 REVERSE ACTING", 7.2, color=GREY))
    return _finish(340, o,
        "Hình 4-9 · Cơ cấu chấp hành màng – lò xo tác động nghịch, lò xo đóng van khi mất "
        "áp khí (nguồn: Norriseal).",
        "Figure 4-9 · Reverse acting spring/diaphragm actuator; the spring closes the valve "
        "on loss of air pressure (courtesy: Norriseal).")


__all__ = ["FIGS"] + sorted(FIGS)
