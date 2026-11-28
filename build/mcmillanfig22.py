# -*- coding: utf-8 -*-
"""Vector redraws of Figures 22.1-22.4 in A. McMillan, *Electrical
Installations in Hazardous Areas*, Chapter 22 "Radio frequency radiation and
static electricity".

The four drawings are simplified inline-SVG redraws of the authoritative page
renders p643, p644, p646 and p647.  Fig. 22.1 shows the seven labelled
accidental loops/aerials from BS 6656, with internal-perimeter ``p`` and
height ``h`` marks and ``Possible discontinuity`` leaders.  Fig. 22.2 is the
log-log threshold field-strength/frequency chart with the distance-labelled
I/IIA (dashed) and IIC (solid) families.  Fig. 22.3 is the straight log-log
PE/PM versus EA/ET relation, and Fig. 22.4 the extractable-power capability
curve with its resonance peak.  Printed English caption wording is retained
after the required bilingual prefix.  Every callable returns the standard
five-tuple through ``mcmillanfig22_common._fig()`` and is registered in
``FIGS`` via ``@_reg``.
"""
from mcmillanfig22_common import (INK, PAPER, T, IT, _circle, _defs, _fig,
                                  _line, _rect, _poly, _txt, esc,
                                  make_registry, svg, wire)

FIGS, _reg = make_registry()


# ------------------------------------------------------------------ helpers

def _ground(o, x0, x1, y):
    """A short run of hatched earth, as under the loop sketches."""
    o.append(_line(x0, y, x1, y, sw=1.0))
    x = x0 + 3
    while x < x1:
        o.append(_line(x, y, x - 6, y + 6, sw=0.55))
        x += 9


def _lead(o, pts):
    """Thin leader ending in a dot on the feature being labelled."""
    wire(o, pts, 0.7)
    x, y = pts[-1]
    o.append(_circle(x, y, 1.05, fill=INK, sw=0, color=INK))


def _dashrect(o, x, y, w, h):
    """Dashed rectangle standing for the internal perimeter of a loop."""
    o.append(_rect(x, y, w, h, fill="none", sw=1.0, dash="4 3"))


def _hmark(o, x, y0, y1, label="h"):
    """Vertical height dimension with end caps and an italic label."""
    o.append(_line(x, y0, x, y1, sw=0.8))
    o.append(_line(x - 3, y0, x + 3, y0, sw=0.8))
    o.append(_line(x - 3, y1, x + 3, y1, sw=0.8))
    o.append(IT(x - 5, (y0 + y1) / 2.0 + 2, label, 6.8))


def _RT(x, y, s, deg=-90, size=7.6, color=INK):
    """Rotated text, built through T() so escaping and fonts stay consistent."""
    return T(x, y, s, size, color=color).replace(
        "<text ", '<text transform="rotate(%s %s %s)" ' % (deg, x, y), 1)


def _log_grid(o, X, Y, nx, ny):
    """Ten-division log grid inside the mapped rectangle."""
    for i in range(nx * 10 + 1):
        major = (i % 10 == 0)
        o.append(_line(X(i / 10.0), Y(0), X(i / 10.0), Y(ny),
                       sw=0.75 if major else 0.4,
                       color="#bdbdbd" if major else "#dedede"))
    for j in range(ny * 10 + 1):
        major = (j % 10 == 0)
        o.append(_line(X(0), Y(j / 10.0), X(nx), Y(j / 10.0),
                       sw=0.75 if major else 0.4,
                       color="#bdbdbd" if major else "#dedede"))


# ------------------------------------------------------------------ 22.1

@_reg
def fig_f2201():
    """Seven accidental loops/aerials (a)-(g), after BS 6656."""
    w, h = 680, 420
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]

    # ---- row 1: (a) and (b) ----------------------------------------
    # (a) loop closed by two columns and two horizontal pipes
    _ground(o, 38, 230, 122)
    o.append(_rect(52, 50, 13, 72, fill=PAPER, sw=1.0))
    o.append(_rect(196, 50, 13, 72, fill=PAPER, sw=1.0))
    wire(o, [(65, 60), (196, 60)], 1.1)
    wire(o, [(65, 112), (196, 112)], 1.1)
    o.append(_rect(203, 42, 8, 18, fill=PAPER, sw=1.0))
    wire(o, [(211, 52), (228, 52)], 0.9)
    _dashrect(o, 70, 66, 120, 24)
    o.append(IT(130, 82, "p<sub>1</sub>", 6.8))
    _dashrect(o, 70, 92, 120, 18)
    o.append(IT(130, 105, "p<sub>2</sub>", 6.8))
    o.append(T(308, 82, "Possible", 6.8, anchor="end"))
    o.append(T(308, 91, "discontinuities", 6.8, anchor="end"))
    _lead(o, [(268, 84), (211, 52)])
    _lead(o, [(268, 94), (205, 112)])
    o.append(T(168, 138, "(a) Loop formed by columns and pipes", 7.0))

    # (b) loop closed by a U-shaped pipe around two columns
    _ground(o, 365, 645, 122)
    o.append(_rect(382, 66, 13, 56, fill=PAPER, sw=1.0))
    o.append(_rect(590, 66, 13, 56, fill=PAPER, sw=1.0))
    wire(o, [(388, 116), (388, 70), (393, 60), (403, 55),
             (585, 55), (595, 60), (600, 70), (600, 116)], 1.1)
    _dashrect(o, 410, 64, 170, 44)
    o.append(IT(495, 90, "p<sub>1</sub>", 6.8))
    o.append(T(640, 78, "Possible", 6.8, anchor="end"))
    o.append(T(640, 87, "discontinuity", 6.8, anchor="end"))
    _lead(o, [(600, 86), (598, 108)])
    o.append(T(505, 138, "(b) Loop formed by columns and pipes", 7.0))

    # ---- row 2: (c), (d), (e) --------------------------------------
    # (c) horizontal loop on the ground
    _ground(o, 35, 205, 238)
    wire(o, [(48, 210), (140, 188), (200, 206), (108, 228), (48, 210)], 1.1)
    o.append(_poly([(64, 211), (140, 195), (182, 207), (106, 222), (64, 211)],
                   fill="none", sw=0.9, dash="4 3"))
    o.append(IT(123, 209, "p", 6.8))
    _hmark(o, 48, 190, 210)
    o.append(T(160, 172, "Possible", 6.8))
    o.append(T(160, 181, "discontinuity", 6.8))
    _lead(o, [(156, 185), (140, 188)])
    o.append(T(122, 268, "(c) Horizontal loop", 7.0))

    # (d) tanker loading facility
    _ground(o, 240, 450, 238)
    o.append(_rect(268, 198, 116, 32, fill=PAPER, sw=1.1))
    o.append(_circle(288, 235, 6, fill=PAPER, sw=1.0))
    o.append(_circle(364, 235, 6, fill=PAPER, sw=1.0))
    wire(o, [(292, 198), (292, 172), (326, 172), (326, 194)], 1.1)
    _dashrect(o, 286, 170, 52, 26)
    o.append(IT(312, 187, "p", 6.8))
    o.append(T(345, 160, "Walk way", 6.8))
    o.append(T(450, 176, "Discontinuity", 6.8, anchor="end"))
    _lead(o, [(392, 180), (326, 173)])
    o.append(T(300, 252, "Antistatic bonds", 6.8))
    _lead(o, [(298, 248), (280, 232)])
    o.append(T(345, 268, "(d) Tanker loading facility", 7.0))

    # (e) storage tanks bridged by a pipe
    _ground(o, 470, 660, 238)
    o.append(_rect(490, 190, 54, 48, fill=PAPER, sw=1.1))
    o.append(_rect(578, 190, 54, 48, fill=PAPER, sw=1.1))
    wire(o, [(544, 202), (578, 202)], 1.0)
    _dashrect(o, 498, 196, 128, 34)
    o.append(IT(562, 216, "p", 6.8))
    o.append(T(650, 178, "Possible", 6.8, anchor="end"))
    o.append(T(650, 187, "discontinuity", 6.8, anchor="end"))
    _lead(o, [(600, 190), (630, 195)])
    o.append(T(562, 268, "(e) Storage tanks", 7.0))

    # ---- row 3: (f) and (g) ----------------------------------------
    # (f) fixed crane
    _ground(o, 35, 320, 384)
    o.append(_rect(96, 350, 58, 34, fill=PAPER, sw=1.1))
    wire(o, [(70, 292), (104, 350)], 1.2)
    wire(o, [(70, 292), (170, 350)], 1.2)
    wire(o, [(88, 318), (140, 318)], 0.8)
    wire(o, [(80, 332), (158, 332)], 0.8)
    o.append(_rect(150, 336, 28, 20, fill=PAPER, sw=1.0))
    wire(o, [(70, 292), (70, 330)], 0.9)
    o.append(_poly([(70, 292), (46, 384), (206, 384), (178, 350), (70, 292)],
                   fill="none", sw=0.9, dash="4 3"))
    o.append(IT(110, 371, "p", 6.8))
    o.append(T(44, 368, "Discontinuity", 6.8))
    _lead(o, [(50, 372), (48, 384)])
    o.append(T(172, 400, "(f) Fixed crane", 7.0))

    # (g) mobile crane
    _ground(o, 360, 660, 384)
    o.append(_rect(486, 352, 120, 24, fill=PAPER, sw=1.1))
    o.append(_circle(510, 380, 7, fill=PAPER, sw=1.0))
    o.append(_circle(578, 380, 7, fill=PAPER, sw=1.0))
    wire(o, [(492, 352), (440, 294), (452, 292), (516, 352)], 1.2)
    o.append(_poly([(440, 294), (420, 384), (590, 384), (516, 352), (440, 294)],
                   fill="none", sw=0.9, dash="4 3"))
    o.append(IT(500, 371, "p", 6.8))
    o.append(T(370, 368, "Discontinuity", 6.8))
    _lead(o, [(378, 372), (424, 384)])
    o.append(T(505, 400, "(g) Mobile crane", 7.0))

    return _fig(svg(w, h, "".join(o), esc("Figure 22.1")),
                "Hình 22.1 · Các vòng lặp vô tình điển hình (ăng-ten) (từ BS 6656). "
                "p = chu vi bên trong của vòng lặp, h = chiều cao của vòng lặp",
                "Figure 22.1 · Typical accidental loops (aerials) (from BS 6656). "
                "p = the internal perimeter of the loop, h = the height of the loop",
                "Bảy bản vẽ nhỏ (a)-(g) về các vòng lặp hoặc ăng-ten vô tình: vòng "
                "tạo bởi cột và ống, vòng nằm ngang, cơ sở nạp xe bồn, bể chứa, "
                "cẩu cố định và cẩu di động. Mỗi vòng có đường đứt nét bên trong "
                "ký hiệu p là chu vi bên trong; hình (c) có thêm ký hiệu h là chiều "
                "cao. Các mũi tên chú thích chỉ chỗ nối không liên tục có thể xảy ra",
                "Seven small drawings (a)-(g) of accidental loops or aerials: loops "
                "formed by columns and pipes, a horizontal loop, a tanker loading "
                "facility, storage tanks, a fixed crane and a mobile crane. Each "
                "loop carries a dashed internal path marked p for internal perimeter, "
                "with h marking loop height in (c). Leader lines identify possible "
                "discontinuities at pipe joints and crane bases")


# ------------------------------------------------------------------ 22.2

@_reg
def fig_f2202():
    """Threshold safe field strength/frequency, after BS 6656."""
    w, h = 680, 410
    L, Tp, R, B = 90, 40, 620, 330
    pw, ph = R - L, B - Tp
    X = lambda u: L + u / 6.0 * pw
    Y = lambda v: Tp + ph - v / 5.0 * ph
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]
    _log_grid(o, X, Y, 6, 5)
    o.append(_rect(L, Tp, pw, ph, fill="none", sw=1.0))

    for i, lab in enumerate(("10 kHz", "100 kHz", "1 MHz", "10 MHz",
                             "100 MHz", "1 GHz", "10 GHz")):
        o.append(_line(X(i), B, X(i), B + 3, sw=0.8))
        o.append(T(X(i), B + 13, lab, 6.8))
    for j, lab in enumerate(("0.1", "1.0", "10", "100", "1000", "10 000")):
        o.append(_line(L - 3, Y(j), L, Y(j), sw=0.8))
        o.append(T(L - 6, Y(j) + 2.4, lab, 6.8, anchor="end"))
    o.append(_RT(19, Tp + ph / 2.0, "Safe field strength (V/m)", -90, 7.4))
    o.append(T(L + pw / 2.0, B + 36, "Frequency", 7.6))

    # Distance-labelled families: dashed = gas group I/IIA, solid = IIC.
    for d, vd, vs in ((10, 3.95, 3.78), (25, 3.62, 3.45),
                      (50, 3.30, 3.12), (85, 2.98, 2.80)):
        for dashed, v0, vmin, vend, umin in (
                (True, vd, 0.85, 4.05, 2.0),
                (False, vs, 0.62, 3.95, 2.3)):
            pts = []
            for i in range(61):
                u = umin * i / 60.0
                pts.append((X(u), Y(v0 + (vmin - v0) * (u / umin))))
            for i in range(1, 61):
                u = umin + (6.0 - umin) * i / 60.0
                t = (u - umin) / (6.0 - umin)
                pts.append((X(u), Y(vmin + (vend - vmin) * t ** 1.3)))
            o.append(_poly(pts, fill="none", sw=1.2, color=INK,
                           dash="5 3" if dashed else ""))
            ul = 0.10
            vl = v0 + (vmin - v0) * (ul / umin)
            o.append(IT(X(ul) + 2, Y(vl) - 1.5, "P = %dm" % d, 6.8,
                        anchor="start"))

    # Printed two-line key.
    o.append(_rect(250, 52, 250, 40, fill=PAPER, sw=0.7))
    o.append(_line(258, 64, 284, 64, sw=1.2, dash="5 3"))
    o.append(T(290, 67, "Gas group I and IIA e.g., Methane", 6.8,
               anchor="start"))
    o.append(_line(258, 79, 284, 79, sw=1.2))
    o.append(T(290, 82, "Gas group IIC e.g., Hydrogen", 6.8, anchor="start"))

    o.append(T(430, 132, "Potential ignition hazard", 7.0))
    o.append(T(440, 300, "No ignition hazard", 7.0))

    return _fig(svg(w, h, "".join(o), esc("Figure 22.2")),
                "Hình 22.2 · Ngưỡng cường độ trường theo tần số (từ BS 6656). "
                "Đồ thị log-log có trục tần số từ 10 kHz đến 10 GHz và cường "
                "độ trường an toàn từ 0,1 đến 10 000 V/m; các đường nét đứt "
                "là nhóm khí I và IIA (ví dụ mê-tan), các đường nét liền là "
                "nhóm IIC (ví dụ hy-đro), với nhãn khoảng cách P = 10 m, "
                "25 m, 50 m và 85 m. Vùng phía trên các đường là nguy cơ "
                "cháy nổ tiềm ẩn, vùng phía dưới là không có nguy cơ cháy nổ",
                "Figure 22.2 · Threshold field strength/frequency (from BS 6656). "
                "A log-log chart with frequency from 10 kHz to 10 GHz and safe "
                "field strength from 0.1 to 10 000 V/m; dashed curves are gas "
                "group I and IIA e.g., Methane, solid curves gas group IIC e.g., "
                "Hydrogen, with distance labels P = 10 m, 25 m, 50 m and 85 m. "
                "The area above the curves is a potential ignition hazard and "
                "the area below is no ignition hazard",
                "Đồ thị log-log ngưỡng cường độ trường theo tần số 10 kHz tới "
                "10 GHz, cường độ trường an toàn 0,1 tới 10 000 V/m; bốn cặp "
                "đường dốc xuống rồi dốc lên mang nhãn P = 10 m, 25 m, 50 m "
                "và 85 m, nét đứt cho nhóm khí I và IIA, nét liền cho nhóm "
                "IIC. Vùng phía trên các đường ghi Potential ignition hazard, "
                "vùng phía dưới ghi No ignition hazard",
                "Log-log threshold chart from 10 kHz to 10 GHz with safe field "
                "strength 0.1 to 10 000 V/m; four descending-then-rising curve "
                "pairs labelled P = 10 m, 25 m, 50 m and 85 m, dashed for gas "
                "group I and IIA and solid for group IIC, with the potential "
                "ignition hazard zone above and the no ignition hazard zone below")


# ------------------------------------------------------------------ 22.3

@_reg
def fig_f2203():
    """Straight log-log relation between extractable power and field strength."""
    w, h = 680, 400
    L, Tp, R, B = 95, 35, 620, 315
    pw, ph = R - L, B - Tp
    X = lambda u: L + u / 3.0 * pw
    Y = lambda v: Tp + ph - v / 4.0 * ph
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]
    _log_grid(o, X, Y, 3, 4)
    o.append(_rect(L, Tp, pw, ph, fill="none", sw=1.0))

    for i, lab in enumerate(("0.01", "0.1", "1", "10")):
        o.append(_line(X(i), B, X(i), B + 3, sw=0.8))
        o.append(T(X(i), B + 13, lab, 6.8))
    for j, lab in enumerate(("0.0001", "0.001", "0.01", "0.1", "1")):
        o.append(_line(L - 3, Y(j), L, Y(j), sw=0.8))
        o.append(T(L - 6, Y(j) + 2.4, lab, 6.8, anchor="end"))

    # PE/PM rises as the square of EA/ET: v = 2u on these log axes.
    pts = [(X(u / 20.0), Y(2 * u / 20.0)) for u in range(41)]
    o.append(_poly(pts, fill="none", sw=1.7))
    for u in (0.30, 0.75, 1.15, 1.50, 1.80):
        x, y = X(u), Y(2 * u)
        o.append(_line(x - 2, y - 2, x + 2, y + 2, sw=1.0))
        o.append(_line(x - 2, y + 2, x + 2, y - 2, sw=1.0))

    # Y-axis ratio label.
    o.append(T(60, 130, "P<sub>E</sub>", 8.0))
    o.append(_line(52, 134, 70, 134, sw=0.9))
    o.append(T(60, 148, "P<sub>M</sub>", 8.0))
    # X-axis ratio label below the horizontal ticks.
    o.append(T(410, 341, "E<sub>A</sub>", 8.0))
    o.append(_line(402, 345, 420, 345, sw=0.9))
    o.append(T(410, 356, "E<sub>T</sub>", 8.0))

    o.append(T(105, 372,
               "P<sub>E</sub>/P<sub>M</sub> = Actual extractable power/"
               "extractable power at ignition threshold", 7.0, anchor="start"))
    o.append(T(105, 385,
               "E<sub>A</sub>/E<sub>T</sub> = Actual field strength/"
               "field strength at ignition threshold", 7.0, anchor="start"))

    return _fig(svg(w, h, "".join(o), esc("Figure 22.3")),
                "Hình 22.3 · Công suất có thể chiết xuất so với cường độ trường. "
                "Trên hệ trục log-log, tỉ số công suất chiết xuất thực tế trên "
                "công suất chiết xuất tại ngưỡng cháy (PE/PM) tăng theo bình "
                "phương của tỉ số cường độ trường thực tế trên cường độ trường "
                "tại ngưỡng cháy (EA/ET); đường thẳng chạy từ 0,01/0,0001 tới 1/1",
                "Figure 22.3 · Extractable power vs field strength. On log-log "
                "axes the ratio of actual extractable power to extractable power "
                "at ignition threshold (PE/PM) rises with the square of the ratio "
                "of actual field strength to field strength at ignition threshold "
                "(EA/ET); the straight line runs from 0.01/0.0001 to 1/1",
                "Đồ thị log-log có trục hoành EA/ET từ 0,01 đến 10 và trục tung "
                "PE/PM từ 0,0001 đến 1. Một đường thẳng có các dấu chéo chạy "
                "từ góc trái dưới (0,01/0,0001) tới (1/1) ở phía trên; bên "
                "dưới trục là hai định nghĩa tỉ số PE/PM và EA/ET bằng chữ",
                "Log-log plot with EA/ET on the horizontal axis from 0.01 to 10 "
                "and PE/PM on the vertical axis from 0.0001 to 1. A single "
                "cross-marked straight line rises from the lower left "
                "(0.01/0.0001) to (1/1) at the top, with the two printed ratio "
                "definitions for PE/PM and EA/ET written out below the axes")


# ------------------------------------------------------------------ 22.4

@_reg
def fig_f2204():
    """Fraction of resonant extractable power vs frequency ratio, BS 6656."""
    w, h = 680, 390
    L, Tp, R, B = 115, 40, 625, 330
    pw, ph = R - L, B - Tp
    X = lambda u: L + u / 2.0 * pw
    Y = lambda v: Tp + ph - v / 3.0 * ph
    o = [_defs(), _rect(0, 0, w, h, fill=PAPER, sw=0)]
    _log_grid(o, X, Y, 2, 3)
    o.append(_rect(L, Tp, pw, ph, fill="none", sw=1.0))

    for i, lab in enumerate(("0.1", "1.0", "10")):
        o.append(_line(X(i), B, X(i), B + 3, sw=0.8))
        o.append(T(X(i), B + 13, lab, 6.8))
    for j, lab in enumerate(("0.001", "0.01", "0.1", "1.0")):
        o.append(_line(L - 3, Y(j), L, Y(j), sw=0.8))
        o.append(T(L - 6, Y(j) + 2.4, lab, 6.8, anchor="end"))
    o.append(T(X(1), B + 26, "(Resonance)", 6.8))
    o.append(T(L + pw / 2.0, B + 42,
               "Actual frequency/resonant frequency", 7.4))
    o.append(T(108, 185, "Fraction of resonant", 7.0, anchor="end"))
    o.append(T(108, 195, "extractable power", 7.0, anchor="end"))

    # Plateau near 0.35, unity peak at resonance, then a steep log-log fall.
    pts = []
    for i in range(121):
        u = 2.0 * i / 120.0
        if u <= 0.75:
            v = 2.544 + 0.05 * (u / 0.75) ** 2
        elif u <= 1.0:
            v = 2.594 + 0.406 * ((u - 0.75) / 0.25) ** 1.5
        else:
            t = u - 1.0
            v = 3.0 - (3.36 * t - 1.01 * t * t)
        pts.append((X(u), Y(v)))
    o.append(_poly(pts, fill="none", sw=1.8))

    return _fig(svg(w, h, "".join(o), esc("Figure 22.4")),
                "Hình 22.4 · Khả năng công suất có thể chiết xuất (từ BS 6656). "
                "Trục hoành log biểu thị tỉ số tần số thực tế trên tần số cộng "
                "hưởng từ 0,1 đến 10, trục tung log biểu thị phần công suất "
                "chiết xuất được so với công suất cộng hưởng từ 0,001 đến 1; "
                "đường cong nằm ở mức khoảng 0,35 rồi tăng tới 1,0 tại cộng "
                "hưởng và giảm dốc sau đó",
                "Figure 22.4 · Extractable power capability (from BS 6656). "
                "The log x-axis is actual/resonant frequency from 0.1 to 10 and "
                "the log y-axis is the fraction of resonant extractable power "
                "from 0.001 to 1; the curve holds a plateau near 0.35, rises to "
                "1.0 at resonance and then falls steeply",
                "Đồ thị log-log có trục hoành tỉ số tần số thực tế trên tần số "
                "cộng hưởng từ 0,1 đến 10, có nhãn (Resonance) tại 1,0, và trục "
                "tung phần công suất chiết xuất được từ 0,001 đến 1. Đường cong "
                "bằng phẳng quanh 0,35, tăng tới đỉnh 1,0 tại cộng hưởng rồi "
                "giảm dốc về khoảng 0,004 ở tần số gấp mười lần",
                "Log-log plot with actual/resonant frequency from 0.1 to 10 on "
                "the horizontal axis, marked (Resonance) at 1.0, and fraction "
                "of resonant extractable power from 0.001 to 1 vertically. The "
                "curve is flat near 0.35, peaks at 1.0 at resonance and then "
                "falls steeply to about 0.004 at ten times resonance")
