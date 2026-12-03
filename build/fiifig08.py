# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 8 (Flapper-Nozzle System), figures 8.1-8.13."""
import math

from fiifig08_common import (make_registry, esc, T, _defs_for, A, _res, _bat,
                             _coil, _cap_across, _cap_series, _opamp, _axes,
                             _caption, _rect, _line, _circle, _ellipse, _poly,
                             _path, svg, BLUE, GREEN, GREY, INK, RED)

FIGS, _reg = make_registry("a")


# ------------------------------------------------------------------ helpers
def _dot(x, y, r=3.2, fill=RED):
    return _circle(x, y, r, fill=fill, sw=0)


def _dash(x1, y1, x2, y2, color=GREY, sw=1.0):
    return _line(x1, y1, x2, y2, sw=sw, dash="4 4", color=color)


def _curve(fn, x0, x1, yb, yt, u0=0.0, u1=1.0, n=161, color=BLUE, sw=2.0):
    """Plot fn(u) in [0,1] over a box; u=0 at bottom yb, u=1 at top yt."""
    pts = []
    for i in range(n):
        u = u0 + (u1 - u0) * i / float(n - 1)
        v = fn(u)
        x = x0 + (x1 - x0) * (u - u0) / (u1 - u0)
        y = yb + (yt - yb) * v
        pts.append((x, y))
    return _poly(pts, sw=sw, color=color)


def _tangent(x, y, slope_px, half=40, color=GREEN):
    """Short straight tangent line through (x,y) with pixel slope."""
    return _line(x - half, y - slope_px * half, x + half,
                 y + slope_px * half, sw=1.6, color=color)


# ------------------------------------------------------------------- 8.1
@_reg
def fig_f0801():
    tag = "f0801"
    o = [_defs_for(tag)]
    # supply source
    o.append(_rect(40, 66, 96, 48, fill="#eef3fb", sw=1.2))
    o.append(T(88, 84, "Supply", 9, weight="600"))
    o.append(T(88, 101, "Ps / Ts", 9))
    o.append(A(tag, 136, 90, 176, 90))
    o.append(T(156, 80, "Gs", 8, color=BLUE))
    # fixed supply restriction
    o.append(_res(198, 90, 0, length=40))
    o.append(T(198, 58, "fixed restriction", 8))
    o.append(A(tag, 220, 90, 252, 90))
    # chamber
    o.append(_rect(252, 54, 140, 72, fill="#eaf1f8", sw=1.4))
    o.append(T(322, 76, "Chamber", 10, weight="600"))
    o.append(T(322, 96, "Po / To", 9))
    # nozzle (variable load restriction)
    o.append(_line(392, 74, 432, 84, sw=1.5))
    o.append(_line(392, 106, 432, 96, sw=1.5))
    o.append(T(410, 66, "Nozzle", 8))
    o.append(T(414, 122, "Gu (variable)", 8, color=BLUE))
    o.append(A(tag, 434, 90, 478, 90, color=BLUE))
    # flapper
    o.append(_line(510, 56, 510, 132, sw=3.4))
    o.append(_circle(510, 56, 4, fill=INK, sw=0))
    o.append(T(510, 46, "Flapper", 9, weight="600"))
    # gap xi dimension
    o.append(_line(478, 142, 478, 108, sw=0.9, color=GREY))
    o.append(_line(510, 142, 510, 108, sw=0.9, color=GREY))
    o.append(A(tag, 482, 136, 506, 136, sw=1.0, color=GREY))
    o.append(A(tag, 506, 136, 482, 136, sw=1.0, color=GREY))
    o.append(T(494, 154, "xi", 9, color=GREY))
    # atmospheric vent
    o.append(A(tag, 510, 134, 510, 186, color=GREEN))
    o.append(T(510, 200, "atmosphere", 8, color=GREEN))
    o.append(T(330, 232, "Fixed supply Gs; nozzle gap xi sets variable Gu", 9))
    return _caption("".join(o), 258,
                    "Hình 8.1: Hệ thống cánh lá và vòi phun.",
                    "Figure 8.1: Flapper–nozzle system.",
                    "Nguồn cấp Ps Ts đi qua tiết lưu cố định Gs vào buồng áp suất Po To; "
                    "vòi phun có tiết lưu thay đổi Gu hướng về cánh lá cách một khoảng xi "
                    "và khí thoát ra khí quyển.",
                    "Supply Ps Ts passes a fixed restriction Gs into a chamber at Po To; "
                    "a nozzle with variable restriction Gu faces a flapper at distance xi "
                    "and vents to atmosphere")


# ------------------------------------------------------------------- 8.2
@_reg
def fig_f0802():
    tag = "f0802"
    o = [_defs_for(tag)]
    x0, x1, yb, yt = 90, 590, 224, 56
    o.append(_axes(x0, yb, x1, yt, "xi (flapper displacement)", "Po / Ps"))

    def fn(u):
        return 0.04 + 0.92 / (1.0 + math.exp(9.0 * (u - 0.45)))

    o.append(_curve(fn, 110, 570, yb, 62))
    uop = 0.45
    xop = 110 + 460 * uop
    yop = yb + (62 - yb) * fn(uop)
    o.append(_dash(xop, yop, xop, yb))
    o.append(_dash(110, yop, xop, yop))
    o.append(_dot(xop, yop))
    o.append(T(xop + 10, yop - 12, "operating point", 8,
               anchor="start", color=BLUE))
    o.append(T(118, 74, "Po / Ps near 1", 8, anchor="start", color=GREY))
    o.append(T(520, 208, "near 0", 8, anchor="start", color=GREY))
    o.append(T(340, 258, "Normalised output pressure falls as xi increases", 9))
    return _caption("".join(o), 288,
                    "Hình 8.2: Đặc tính hệ thống cánh lá và vòi phun.",
                    "Figure 8.2: Flapper–nozzle characteristics.",
                    "Đường cong đặc tính cho thấy áp suất đầu ra chuẩn hoá Po/Ps giảm dần "
                    "khi khoảng cách cánh lá xi tăng, với điểm làm việc được đánh dấu.",
                    "Characteristic curve showing normalised output pressure Po/Ps "
                    "decreasing as the flapper displacement xi increases, with the "
                    "operating point marked")


# ------------------------------------------------------------------- 8.3
@_reg
def fig_f0803():
    tag = "f0803"
    o = [_defs_for(tag)]
    x0, x1, yb, yt = 90, 590, 226, 56
    o.append(_axes(x0, yb, x1, yt, "p0", "Gs"))

    def X(u):
        return x0 + (x1 - x0) * u

    def Y(v):
        return yb + (yt - yb) * v

    uc = 0.53
    o.append(_rect(92, 60, X(uc) - 92, yb - 60, fill="#eef3fb", sw=0))
    o.append(T(224, 78, "sonic (choked)", 9, color=BLUE, weight="600"))
    o.append(T(224, 94, "Gs independent of p0", 8, color=GREY))

    def fn(u):
        if u <= uc:
            return 0.90
        return 0.90 * math.sqrt((1.0 - u) / (1.0 - uc))

    o.append(_curve(fn, x0, x1, yb, 62))
    o.append(_dash(X(uc), 60, X(uc), yb))
    o.append(T(X(uc) + 6, 74, "0.53 ps", 8, anchor="start", color=GREY))
    o.append(T(470, 78, "subsonic", 9, color=BLUE, weight="600"))
    # operating point of the load restrictor
    uop = 0.75
    xop, yop = X(uop), Y(fn(uop))
    o.append(_dash(xop, yop, xop, yb))
    o.append(_dot(xop, yop))
    o.append(T(xop + 6, yop - 10, "p0,0", 9, anchor="start"))
    du = 0.02
    slope = (fn(uop + du) - fn(uop - du)) / (2.0 * du)
    slope_px = (yt - yb) * slope / float(x1 - x0)
    o.append(_tangent(xop, yop, slope_px, half=42))
    o.append(T(xop + 48, yop + abs(slope_px) * 42 + 12,
               "Ksf (slope)", 8, anchor="start", color=GREEN))
    o.append(T(340, 262, "p0,0 is the operating point of the load side restrictor", 9))
    return _caption("".join(o), 292,
                    "Hình 8.3: Ước tính thông số từ đường cong thực nghiệm cho tiết lưu cấp nguồn.",
                    "Figure 8.3: Estimation of parameters from experimental curves for supply side restrictor. Here p0,0 is the operating point of load side restrictor.",
                    "Đường cong Gs theo p0 có vùng tới hạn (siêu âm) với lưu lượng không đổi "
                    "đến 0,53 ps, sau đó là vùng dưới âm; hệ số Ksf là độ dốc tại điểm p0,0 "
                    "của tiết lưu tải.",
                    "Supply restrictor flow Gs versus p0: a choked sonic region up to "
                    "0.53 ps followed by a subsonic region; Ksf is the slope at p0,0, "
                    "the operating point of the load restrictor")


# ------------------------------------------------------------------- 8.4
@_reg
def fig_f0804():
    tag = "f0804"
    o = [_defs_for(tag)]
    x0, x1, yb, yt = 90, 600, 232, 56
    o.append(_axes(x0, yb, x1, yt, "p0", "Gu"))

    def X(u):
        return x0 + (x1 - x0) * u

    def Y(v):
        return yb + (yt - yb) * v

    def flow(u, k):
        return (0.16 + 0.155 * k) * (0.22 + 0.78 * math.sqrt(max(0.0, 1.0 - u)))

    o.append(_dash(X(0.62), 58, X(0.62), yb))
    o.append(T(X(0.62) + 5, 246, "p0,0", 8, anchor="start"))
    for k in range(5):
        pts = [(X(u), Y(flow(u, k))) for u in [i / 120.0 for i in range(121)]]
        col = BLUE if k == 2 else GREY
        o.append(_poly(pts, sw=1.8, color=col))
        o.append(T(X(0.93) + 6, Y(flow(0.93, k)), "xi,%d" % k,
                   8, anchor="start", color=col))
    uop = 0.62
    xop, yop = X(uop), Y(flow(uop, 2))
    du = 0.02
    slope = (flow(uop + du, 2) - flow(uop - du, 2)) / (2.0 * du)
    slope_px = (yt - yb) * slope / float(x1 - x0)
    o.append(_dot(xop, yop))
    o.append(_tangent(xop, yop, slope_px, half=46))
    o.append(T(xop + 52, yop - 12, "Knp", 9, anchor="start", color=GREEN))
    o.append(T(340, 268, "Family for xi,0 to xi,4; slope at p0,0 gives Knp", 9))
    return _caption("".join(o), 298,
                    "Hình 8.4: Ước tính thông số từ đường cong thực nghiệm cho tiết lưu tải.",
                    "Figure 8.4: Estimation of parameters from experimental curves for load side restrictor.",
                    "Họ đường cong lưu lượng Gu theo p0 ứng với các khoảng cánh lá xi,0 đến xi,4; "
                    "độ dốc của đường cong tại điểm làm việc p0,0 cho hệ số Knp.",
                    "Family of load restrictor flow Gu versus p0 curves for flapper gaps "
                    "xi,0 to xi,4; the slope at the operating point p0,0 gives Knp")


# ------------------------------------------------------------------- 8.5
@_reg
def fig_f0805():
    tag = "f0805"
    o = [_defs_for(tag)]
    # left panel: Gu versus xi at p0 = p0,0
    o.append(_axes(70, 224, 320, 60, "xi", "Gu"))
    o.append(_curve(lambda u: 0.15 + 0.70 * u, 85, 310, 224, 62))
    uop = 0.45
    xop = 85 + 225 * uop
    yop = 224 + (62 - 224) * (0.15 + 0.70 * uop)
    slope_px = (62 - 224) * 0.70 / 225.0
    o.append(_dot(xop, yop))
    o.append(_tangent(xop, yop, slope_px, half=34))
    o.append(T(xop - 4, yop + 18, "Knx", 9, anchor="start", color=GREEN))
    o.append(T(196, 244, "Gu vs xi at p0 = p0,0", 8))
    # right panel: Gu versus p0 at xi = xi,0
    o.append(_axes(370, 224, 620, 60, "p0", "Gu"))

    def g(u):
        return 0.82 * (0.20 + 0.80 * math.sqrt(max(0.0, 1.0 - u)))

    o.append(_curve(g, 385, 610, 224, 62))
    uop2 = 0.62
    xop2 = 385 + 225 * uop2
    yop2 = 224 + (62 - 224) * g(uop2)
    du = 0.02
    slope = (g(uop2 + du) - g(uop2 - du)) / (2.0 * du)
    slope_px2 = (62 - 224) * slope / 225.0
    o.append(_dot(xop2, yop2))
    o.append(_tangent(xop2, yop2, slope_px2, half=34))
    o.append(T(xop2 + 40, yop2 - 12, "Knp", 9, anchor="start", color=GREEN))
    o.append(T(496, 244, "Gu vs p0 at xi = xi,0", 8))
    o.append(T(345, 272, "Analytical: Knx = dGu/dxi and Knp = dGu/dp0", 9))
    return _caption("".join(o), 300,
                    "Hình 8.5: Phương pháp phân tích để tìm Knx và Knp.",
                    "Figure 8.5: Analytical method for finding Knx and Knp.",
                    "Phương pháp phân tích lấy độ dốc của đường cong Gu theo xi tại p0,0 "
                    "để tìm Knx và độ dốc của Gu theo p0 tại xi,0 để tìm Knp.",
                    "Analytical method taking the slope of Gu versus xi at p0,0 for Knx "
                    "and the slope of Gu versus p0 at xi,0 for Knp")


# ------------------------------------------------------------------- 8.6
@_reg
def fig_f0806():
    tag = "f0806"
    o = [_defs_for(tag)]
    yt, yb = 96, 220
    # bottom rail and source
    o.append(_line(110, yb, 540, yb, sw=1.3))
    cy = (yt + yb) / 2.0
    o.append(_circle(110, cy, 22, fill="#ffffff", sw=1.4))
    o.append(T(110, cy - 6, "+", 12))
    o.append(T(110, cy + 17, "-", 12))
    o.append(T(72, cy + 3, "Vi", 9, anchor="end"))
    o.append(_line(110, yt, 110, cy - 22, sw=1.3))
    o.append(_line(110, cy + 22, 110, yb, sw=1.3))
    # top rail with fixed Ri
    o.append(_line(110, yt, 188, yt, sw=1.3))
    o.append(_res(218, yt, 0, length=54))
    o.append(T(218, 68, "Ri (fixed)", 9))
    o.append(_line(246, yt, 340, yt, sw=1.3))
    o.append(_dot(340, yt, fill=INK))
    # variable load branch Ro
    o.append(_line(340, yt, 340, 132, sw=1.3))
    o.append(_res(340, 164, 90, length=48))
    o.append(_line(340, 188, 340, yb, sw=1.3))
    o.append(A(tag, 360, 164, 378, 164, color=GREEN, sw=1.1))
    o.append(T(386, 168, "Ro (variable)", 9, anchor="start"))
    # capacitor branch in parallel with Ro
    o.append(_line(340, yt, 470, yt, sw=1.3))
    o.append(_cap_across(470, yt, yb, tag, "C"))
    o.append(T(492, 158, "Vo", 9, anchor="start", color=BLUE))
    o.append(T(325, 252, "Ri fixed supply; Ro gap set by flapper; C chamber volume", 9))
    return _caption("".join(o), 278,
                    "Hình 8.6: Mạch tương đương của hệ thống cánh lá và vòi phun.",
                    "Figure 8.6: Equivalent circuit of flapper–nozzle system.",
                    "Mạch RC tương đương với nguồn Vi, điện trở cố định Ri, điện trở thay đổi Ro "
                    "và tụ C song song với Ro; điện áp Vo trên tụ tương ứng áp suất buồng.",
                    "RC equivalent circuit with source Vi, fixed resistor Ri, variable "
                    "resistor Ro and capacitor C in parallel with Ro; Vo represents the "
                    "chamber pressure")


# ------------------------------------------------------------------- 8.7
@_reg
def fig_f0807():
    tag = "f0807"
    o = [_defs_for(tag)]
    y, half = 150, 32
    # pipe walls around the open bore
    o.append(_rect(60, y - half - 12, 540, 12,
                   fill="url(#%s_h6)" % tag, sw=1.0))
    o.append(_rect(60, y + half, 540, 12,
                   fill="url(#%s_h6)" % tag, sw=1.0))
    o.append(A(tag, 80, y, 214, y, color=BLUE))
    o.append(T(146, y - 20, "Ps", 9))
    o.append(T(330, y - 30, "Po", 9, color=BLUE))
    # supply pipe diameter D
    o.append(_line(120, y - half - 12, 120, y + half + 12,
                   sw=0.9, color=GREY))
    o.append(_line(114, y - half - 12, 126, y - half - 12,
                   sw=0.9, color=GREY))
    o.append(_line(114, y + half + 12, 126, y + half + 12,
                   sw=0.9, color=GREY))
    o.append(T(108, y + 3, "D", 9, anchor="end", color=GREY))
    # chamber bore diameter d2
    o.append(_line(300, y - half - 12, 300, y + half + 12,
                   sw=0.9, color=GREY))
    o.append(T(300, y + 68, "d2", 9, color=GREY))
    # nozzle constriction
    o.append(_poly([(380, y - half), (416, y - 11)], sw=1.6))
    o.append(_poly([(380, y + half), (416, y + 11)], sw=1.6))
    o.append(_line(416, y - 11, 416, y + 11, sw=0.9, color=GREY))
    o.append(T(416, y - 22, "d1", 9, color=GREY))
    # flapper and its gap
    o.append(_line(470, y - 46, 470, y + 46, sw=4.0))
    o.append(_circle(470, y - 46, 4, fill=INK, sw=0))
    o.append(T(470, y - 60, "flapper", 9))
    o.append(_line(416, y + 44, 416, y + 18, sw=0.9, color=GREY))
    o.append(_line(470, y + 44, 470, y + 18, sw=0.9, color=GREY))
    o.append(A(tag, 420, y + 38, 466, y + 38, sw=1.0, color=GREY))
    o.append(A(tag, 466, y + 38, 420, y + 38, sw=1.0, color=GREY))
    o.append(T(443, y + 58, "xi", 9, color=GREY))
    o.append(A(tag, 470, y + 46, 470, y + 96, color=GREEN))
    o.append(T(470, y + 110, "atmosphere", 8, color=GREEN))
    o.append(T(340, 284, "d1 nozzle bore; d2 chamber bore; D supply pipe diameter", 9))
    return _caption("".join(o), 302,
                    "Hình 8.7: Bố trí sơ đồ của hệ thống cánh lá và vòi phun.",
                    "Figure 8.7: Schematic arrangement of the flapper–nozzle system.",
                    "Mặt cắt dọc thể hiện ống cấp Ps đường kính D, buồng Po, vòi phun đường "
                    "kính d1, cánh lá cách vòi khoảng xi và lối thoát ra khí quyển.",
                    "Longitudinal section showing supply pipe Ps of diameter D, chamber "
                    "Po, nozzle bore d1, the flapper at gap xi and the atmospheric vent")


# ------------------------------------------------------------------- 8.8
@_reg
def fig_f0808():
    tag = "f0808"
    o = [_defs_for(tag)]
    x0, x1, yb, yt = 90, 590, 232, 56
    o.append(_axes(x0, yb, x1, yt, "xn", "Pn"))

    def X(u):
        return x0 + (x1 - x0) * u

    def Y(v):
        return yb + (yt - yb) * v

    def fn(u):
        return 0.02 + 0.94 / (1.0 + math.exp(16.0 * (u - 0.144)))

    def u_for_pn(p):
        return 0.144 + math.log(0.94 / (p - 0.02) - 1.0) / 16.0

    u75, u15 = u_for_pn(0.75), u_for_pn(0.15)
    o.append(_rect(X(u75), 58, X(u15) - X(u75), yb - 58,
                   fill="#eef3fb", sw=0))
    for p in (0.75, 0.15):
        o.append(_dash(x0, Y(p), X(u_for_pn(p)) + 12, Y(p)))
        o.append(T(x0 - 6, Y(p) + 3, "%.2f" % p, 8, anchor="end"))
    o.append(_curve(fn, x0, x1, yb, 58, n=241))
    o.append(_dash(X(0.144), 58, X(0.144), yb))
    o.append(_dot(X(0.144), Y(fn(0.144))))
    o.append(T(X(0.144) + 6, 74, "xn = 0.144", 8, anchor="start"))
    o.append(T((X(u75) + X(u15)) / 2.0, 90, "linear range", 9, color=BLUE))
    o.append(T(340, 262, "Normalised response Pn versus xn with marked levels", 9))
    return _caption("".join(o), 288,
                    "Hình 8.8: Đường cong đáp ứng chuẩn hoá.",
                    "Figure 8.8: The normalised response curve.",
                    "Đường cong đáp ứng chuẩn hoá Pn theo xn có vùng tuyến tính; "
                    "đánh dấu xn = 0,144 và các mức Pn = 0,75 và 0,15.",
                    "Normalised response curve Pn versus xn showing the linear range, "
                    "with xn = 0.144 and the Pn levels 0.75 and 0.15 marked")


# ------------------------------------------------------------------- 8.9
@_reg
def fig_f0809():
    tag = "f0809"
    o = [_defs_for(tag)]
    # upper bellows with p1
    o.append(_rect(70, 56, 92, 54, fill="#eef3fb", sw=1.3))
    for x in range(78, 156, 12):
        o.append(_line(x, 56, x + 6, 110, sw=0.8, color=GREY))
    o.append(T(116, 76, "Bellows 1", 9, weight="600"))
    o.append(T(116, 94, "p1, Ab1", 8))
    o.append(A(tag, 116, 38, 116, 54, color=BLUE))
    o.append(T(116, 32, "p1", 9))
    o.append(_line(162, 83, 162, 120, sw=1.6))
    o.append(_circle(162, 120, 3, fill=INK, sw=0))
    # lower bellows with p2
    o.append(_rect(70, 170, 92, 54, fill="#eef3fb", sw=1.3))
    for x in range(78, 156, 12):
        o.append(_line(x, 170, x + 6, 224, sw=0.8, color=GREY))
    o.append(T(116, 190, "Bellows 2", 9, weight="600"))
    o.append(T(116, 208, "p2, Ab2", 8))
    o.append(A(tag, 116, 152, 116, 168, color=BLUE))
    o.append(T(116, 146, "p2", 9))
    o.append(_line(162, 197, 162, 136, sw=1.6))
    o.append(_circle(162, 136, 3, fill=INK, sw=0))
    # lever and pivot
    o.append(_line(150, 128, 470, 128, sw=3.4))
    o.append(_poly([(280, 128), (266, 156), (294, 156)],
                   fill="#cfd8e3", sw=1.2, close=True))
    o.append(T(280, 170, "pivot", 8))
    # lever arms
    o.append(_line(162, 148, 280, 148, sw=0.9, color=GREY))
    o.append(_line(162, 144, 162, 152, sw=0.9, color=GREY))
    o.append(_line(280, 144, 280, 152, sw=0.9, color=GREY))
    o.append(T(221, 162, "l1", 9, color=GREY))
    o.append(_line(280, 148, 440, 148, sw=0.9, color=GREY))
    o.append(_line(440, 144, 440, 152, sw=0.9, color=GREY))
    o.append(T(360, 162, "l2", 9, color=GREY))
    # nozzle and flapper
    o.append(_poly([(410, 120), (458, 126)], sw=1.5))
    o.append(_poly([(410, 136), (458, 130)], sw=1.5))
    o.append(A(tag, 372, 128, 410, 128, color=BLUE))
    o.append(T(392, 114, "Tube A", 8))
    o.append(_line(470, 96, 470, 160, sw=4.0))
    o.append(_circle(470, 96, 4, fill=INK, sw=0))
    o.append(T(470, 88, "flapper", 8))
    o.append(A(tag, 470, 160, 470, 198, color=GREEN))
    o.append(T(482, 192, "Po", 8, anchor="start"))
    o.append(T(340, 250, "Force balance: Po = k (p1 - p2)", 10, weight="600"))
    return _caption("".join(o), 270,
                    "Hình 8.9: Bộ phát chênh áp cân bằng lực.",
                    "Figure 8.9: Force balance differential pressure transmitter.",
                    "Hai ống phồng chịu p1 và p2 tác động lên cần đòn bẩy có tay đòn l1, l2; "
                    "cánh lá tại đầu cần điều khiển vòi phun tạo áp suất ra Po.",
                    "Two bellows sensing p1 and p2 act on a lever with arms l1 and l2; "
                    "a flapper at the lever end modulates the nozzle to produce Po")


# ------------------------------------------------------------------- 8.10
@_reg
def fig_f0810():
    tag = "f0810"
    o = [_defs_for(tag)]

    def blk(x, y, w, h, label):
        return (_rect(x, y, w, h, fill="#eef3fb", sw=1.2)
                + T(x + w / 2.0, y + h / 2.0 + 3, label, 9))

    # two inputs
    o.append(A(tag, 30, 66, 58, 66, color=BLUE))
    o.append(T(28, 62, "p1", 9, anchor="end"))
    o.append(blk(60, 46, 56, 40, "Ab1"))
    o.append(A(tag, 116, 66, 156, 66, color=BLUE))
    o.append(T(136, 58, "F1", 8))
    o.append(A(tag, 30, 150, 58, 150, color=BLUE))
    o.append(T(28, 146, "p2", 9, anchor="end"))
    o.append(blk(60, 130, 56, 40, "Ab2"))
    o.append(A(tag, 116, 150, 156, 150, color=BLUE))
    o.append(T(136, 142, "F2", 8))
    # summing junction
    o.append(_line(156, 66, 170, 66, sw=1.3))
    o.append(_line(156, 150, 170, 150, sw=1.3))
    o.append(_line(170, 150, 170, 96, sw=1.3))
    o.append(_line(170, 66, 170, 84, sw=1.3))
    o.append(_circle(170, 90, 12, fill="#ffffff", sw=1.3))
    o.append(T(166, 87, "+", 10, anchor="end"))
    o.append(T(166, 98, "-", 11, anchor="end"))
    # forward chain
    o.append(A(tag, 182, 90, 200, 90))
    o.append(blk(202, 70, 64, 40, "l1 / l2"))
    o.append(A(tag, 266, 90, 282, 90))
    o.append(blk(284, 70, 60, 40, "Kb"))
    o.append(A(tag, 344, 90, 360, 90))
    o.append(blk(362, 70, 60, 40, "Kn"))
    o.append(A(tag, 422, 90, 470, 90, color=GREEN))
    o.append(T(478, 93, "Po", 9, anchor="start"))
    o.append(T(340, 142, "F1 = p1 Ab1, F2 = p2 Ab2", 9))
    o.append(T(340, 164, "Kb bellows linkage compliance; Kn flapper-nozzle gain", 9))
    return _caption("".join(o), 190,
                    "Hình 8.10: Biểu diễn dạng khối của bộ phát áp suất trong Hình 8.9.",
                    "Figure 8.10: The block diagrammatic representation of the pressure transmitter in Fig. 8.9. Here Ab1, Ab2 are areas of the bellows; Kb is bellows linkage compliance, Kn is flapper–nozzle gain.",
                    "Sơ đồ khối gồm các khối Ab1, Ab2 tạo lực F1, F2, nút cộng, tỉ lệ tay đòn "
                    "l1/l2, độ mềm Kb và hệ số khuếch đại Kn để tạo áp suất ra Po.",
                    "Block diagram with Ab1 and Ab2 producing forces F1 and F2, a summing "
                    "junction, lever ratio l1/l2, bellows compliance Kb and flapper-nozzle "
                    "gain Kn giving the output Po")


# ------------------------------------------------------------------- 8.11
@_reg
def fig_f0811():
    tag = "f0811"
    o = [_defs_for(tag)]
    # diaphragm driven by Pi
    o.append(_ellipse(210, 70, 64, 16, fill="#eef3fb", sw=1.4))
    o.append(A(tag, 210, 36, 210, 52, color=BLUE))
    o.append(T(210, 28, "Pi", 9))
    o.append(_line(210, 86, 210, 122, sw=1.8))
    o.append(T(248, 108, "flapper", 8))
    # input gauge g1
    o.append(_line(124, 44, 210, 44, sw=1.0, color=GREY))
    o.append(_circle(110, 44, 14, fill="#ffffff", sw=1.2))
    o.append(T(110, 47, "g1", 8))
    # relay body
    o.append(_rect(120, 150, 300, 120, fill="#fbfaf7", sw=1.4))
    # ball valve
    o.append(_circle(270, 210, 14, fill="#cfd8e3", sw=1.3))
    o.append(T(270, 240, "ball valve", 8))
    # ports a,b,c,d
    ports = [(152, 174, "a"), (388, 174, "b"),
             (152, 246, "c"), (388, 246, "d")]
    for px, py, lab in ports:
        o.append(_circle(px, py, 9, fill="#ffffff", sw=1.2))
        o.append(T(px, py + 3, lab, 9))
    o.append(_line(161, 174, 256, 198, sw=1.2))
    o.append(_line(284, 198, 379, 174, sw=1.2))
    o.append(_line(161, 246, 256, 222, sw=1.2))
    o.append(_line(284, 222, 379, 246, sw=1.2))
    # supply and output connections
    o.append(A(tag, 60, 174, 143, 174, color=BLUE))
    o.append(T(54, 170, "Ps", 8, anchor="end"))
    o.append(A(tag, 397, 174, 452, 174, color=GREEN))
    o.append(T(458, 170, "Po", 8, anchor="start"))
    # output gauge g2
    o.append(_circle(486, 174, 14, fill="#ffffff", sw=1.2))
    o.append(T(486, 177, "g2", 8))
    o.append(T(270, 290, "Reverse acting: higher Pi gives lower Po", 9))
    return _caption("".join(o), 308,
                    "Hình 8.11: Rơ le khí nén tác động ngược.",
                    "Figure 8.11: A reverse acting pneumatic relay.",
                    "Rơ le có màng chịu Pi điều khiển cánh lá và bi cong cầu với các cổng a, b, c, d; "
                    "đồng hồ g1, g2 chỉ áp suất vào Pi và áp suất ra Po, cấp nguồn Ps.",
                    "Relay with a diaphragm driven by Pi moving a flapper over a ball valve "
                    "with ports a, b, c and d; gauges g1 and g2 indicate Pi and Po, with supply Ps")


# ------------------------------------------------------------------- 8.12
@_reg
def fig_f0812():
    tag = "f0812"
    o = [_defs_for(tag)]
    # coil and electrical input
    o.append(_rect(56, 70, 72, 110, fill="#eef3fb", sw=1.3))
    o.append(_coil(92, 125, tag, turns=5, w=42, h=72))
    o.append(T(92, 58, "Coil", 9, weight="600"))
    o.append(A(tag, 128, 125, 168, 125, color=BLUE))
    o.append(T(148, 114, "I in", 8))
    # armature beam and pivot
    o.append(_line(168, 125, 430, 125, sw=4.0))
    o.append(_poly([(250, 125), (238, 151), (262, 151)],
                   fill="#cfd8e3", sw=1.2, close=True))
    o.append(T(250, 165, "pivot", 8))
    o.append(T(206, 112, "armature", 8))
    # flapper and nozzle
    o.append(_line(430, 100, 430, 150, sw=4.0))
    o.append(T(430, 92, "flapper", 8))
    o.append(_poly([(352, 118), (420, 122)], sw=1.5))
    o.append(_poly([(352, 132), (420, 128)], sw=1.5))
    o.append(A(tag, 312, 125, 352, 125, color=BLUE))
    o.append(T(332, 112, "Ps", 9))
    # pilot output
    o.append(A(tag, 430, 150, 430, 188, color=GREEN))
    o.append(T(442, 182, "pilot pressure", 8, anchor="start"))
    # feedback bellows
    o.append(_rect(180, 196, 80, 46, fill="#eef3fb", sw=1.3))
    for x in range(188, 254, 12):
        o.append(_line(x, 196, x + 6, 242, sw=0.8, color=GREY))
    o.append(T(220, 214, "Bellows", 9))
    o.append(T(220, 232, "feedback", 8))
    o.append(_line(220, 196, 220, 129, sw=1.0, color=GREY))
    o.append(_dash(430, 188, 262, 219))
    o.append(T(340, 270, "Traditional flapper-nozzle I/P converter", 9))
    return _caption("".join(o), 288,
                    "Hình 8.12: Thiết kế cánh lá và vòi phun truyền thống.",
                    "Figure 8.12: Traditional flapper–nozzle design.",
                    "Bộ chuyển đổi I/P có cuộn dây điều khiển thanh cánh lá quay quanh trục, "
                    "cánh lá điều tiết vòi phun cấp Ps, ống phồng phản hồi áp suất thí điểm.",
                    "I/P converter with a coil moving an armature beam about a pivot; the "
                    "flapper modulates a supply nozzle and a bellows senses pilot pressure "
                    "as feedback")


# ------------------------------------------------------------------- 8.13
@_reg
def fig_f0813():
    tag = "f0813"
    o = [_defs_for(tag)]
    # laminated piezo bender
    x0, x1 = 120, 400
    yy = 132
    layers = [("electrode", 3, GREY), ("PZT", 10, "#c7d8ee"),
              ("electrode", 3, GREY), ("PZT", 10, "#c7d8ee"),
              ("electrode", 3, GREY), ("brass", 10, "#e8d7a3")]
    for name, h, col in layers:
        o.append(_rect(x0, yy, x1 - x0, h, fill=col, sw=0.8))
        yy += h
    o.append(T(412, 139, "nickel electrode", 8, anchor="start"))
    o.append(T(412, 155, "PZT layer", 8, anchor="start"))
    o.append(T(412, 174, "brass", 8, anchor="start"))
    o.append(T(260, 120, "laminated piezo bender", 9, weight="600"))
    # dc drive
    o.append(_circle(78, 158, 18, fill="#ffffff", sw=1.3))
    o.append(T(78, 161, "V", 10))
    o.append(T(78, 130, "20-30 V dc", 8))
    o.append(_line(96, 150, x0, 135, sw=1.1, color=GREY))
    o.append(_line(96, 166, x0, 168, sw=1.1, color=GREY))
    # nozzle fed with supply air
    o.append(_rect(432, 142, 34, 20, fill="#cfd8e3", sw=1.2))
    o.append(_line(432, 148, 466, 148, sw=0.9, color=GREY))
    o.append(_line(432, 156, 466, 156, sw=0.9, color=GREY))
    o.append(A(tag, 520, 152, 470, 152, color=BLUE))
    o.append(T(520, 140, "supply air", 8, anchor="start"))
    # bender tip gap
    o.append(_line(400, 196, 400, 174, sw=0.9, color=GREY))
    o.append(_line(432, 196, 432, 164, sw=0.9, color=GREY))
    o.append(A(tag, 404, 190, 428, 190, sw=1.0, color=GREY))
    o.append(A(tag, 428, 190, 404, 190, sw=1.0, color=GREY))
    o.append(T(416, 208, "xi", 9, color=GREY))
    o.append(T(340, 234, "Voltage bends the laminate to set the nozzle gap", 9))
    return _caption("".join(o), 252,
                    "Hình 8.13: Vòi phun thanh uốn gốm áp điện.",
                    "Figure 8.13: Piezo-ceramic bender nozzle.",
                    "Thanh uốn gồm các lớp gốm áp điện PZT kẹp giữa các điện cực niken và lớp "
                    "đồng thau; điện áp một chiều 20-30 V làm thanh uốn thay đổi khe vòi phun.",
                    "Bender with PZT ceramic layers between nickel electrodes on a brass "
                    "substrate; a 20-30 V dc drive bends the laminate to change the nozzle gap")
