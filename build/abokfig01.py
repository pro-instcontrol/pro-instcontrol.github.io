# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 1, Process Instrumentation (PDF pp. 14-28).

Every printed figure is redrawn as a simplified, labelled vector. Photographs
are represented by their functional geometry; source labels and the
Endress+Hauser credit are retained. Each callable returns the standard
five-tuple through vfig._fig().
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


@_reg
def fig_f101():
    """Figure 1-1 · Differential pressure diaphragm and sensor assembly."""
    o = [_defs()]
    o.append(_rect(246, 24, 188, 224, fill="url(#h6)", sw=1.2))
    # Process membranes and welded seams.
    for x in (240, 440):
        o.append(_path("M%d,40 q-6,10 0,20 q6,10 0,20 q-6,10 0,20 q6,10 0,20 "
                       "q-6,10 0,20 q6,10 0,20 q-6,10 0,20 q6,10 0,20"
                       % x, sw=1.4, color=GREY))
        o.append(_line(x + 2, 232, x + 2, 248, sw=1.2))
    o.append(_txt(268, 264, "Welded", 7.4, color=GREY))
    o.append(_txt(408, 264, "Welded", 7.4, color=GREY))
    # Sensor chip on the high side.
    o.append(_rect(262, 74, 18, 46, fill="#eef3fb", sw=1.1))
    o.append(_txt(271, 101, "chip", 6.6, color=INK))
    # Oil-filled channels and the secondary diaphragm.
    for y in (94, 148, 202):
        o.append(_line(280, y, 428, y, sw=1.5, color=BLUE))
        o.append(_circle(428, y, 2.4, fill=BLUE, sw=0.4, color=BLUE))
    o.append(_path("M440,70 q12,52 0,104 q-12,52 0,104", sw=1.5, color=INK))
    # Pressure arrows.
    o.append(_arrow(118, 141, 230, 141, color=INK))
    o.append(_arrow(562, 141, 452, 141, color=INK))
    o.append(_txt(118, 112, "Process pressure +", 8.0, anchor="start"))
    o.append(_txt(562, 112, "Process pressure −", 8.0, anchor="end"))
    o.append(_txt(150, 40, "Process membrane", 8.0, anchor="start"))
    o.append(_txt(530, 40, "Process membrane", 8.0, anchor="end"))
    o.append(_txt(154, 78, "Sensor chip", 8.0, anchor="start"))
    o.append(_txt(154, 226, "Substrate layer", 8.0, anchor="start"))
    o.append(_txt(526, 190, "Oil-filled channels", 8.0, anchor="end"))
    o.append(_txt(526, 238, "Overpressure", 8.0, anchor="end"))
    o.append(_txt(526, 250, "damping membrane", 8.0, anchor="end"))
    o.append(_txt(340, 292, "Simplified cross-section — source courtesy: Endress+Hauser",
                  7.2, color=GREY))
    return _fig(
        svg(680, 310, "".join(o), esc(_aria(
            "Sơ đồ cắt ngang màng cảm áp vi sai gồm màng tiếp xúc quy trình, chip cảm biến, lớp nền, kênh dầu và màng giảm quá áp",
            "Cross-section of a differential-pressure diaphragm assembly with process membranes, sensor chip, substrate, oil-filled channels and overpressure damping membrane"))),
        "Hình 1-1 · Bản vẽ lại dạng vector của cụm màng cảm áp và cảm biến vi sai: hai màng quy trình ép vào lớp nền, chip cảm biến nằm bên trong, kênh dầu dẫn tới màng giảm quá áp (nguồn: Endress+Hauser).",
        "Figure 1-1 · Vector redrawing of the differential-pressure diaphragm and sensor assembly: two process membranes bear on the substrate, the sensor chip sits inside, and oil-filled channels lead to the overpressure damping membrane (courtesy: Endress+Hauser).",
        "Cụm màng cảm áp vi sai có nhãn Process membrane, Sensor chip, Substrate layer, Oil-filled channels và Overpressure damping membrane",
        "Differential-pressure diaphragm assembly labelled Process membrane, Sensor chip, Substrate layer, Oil-filled channels and Overpressure damping membrane")


def _arrow(x1, y1, x2, y2, sw=1.2, color=INK):
    from vfig import _arrow as _a
    return _a(x1, y1, x2, y2, sw=sw, color=color)


@_reg
def fig_f102():
    """Figure 1-2 · dP transmitter with filled system and remote diaphragms."""
    o = [_defs()]
    o.append(_rect(430, 92, 150, 116, fill="#eef3fb", sw=1.2))
    o.append(_rect(480, 58, 50, 34, fill="#ffffff", sw=1.2))
    o.append(_circle(505, 74, 10, fill="#dbe7f1", sw=1.0))
    o.append(_txt(505, 126, "dP", 14, weight="600"))
    o.append(_txt(505, 146, "transmitter", 8.2, weight="600"))
    o.append(_txt(505, 180, "filled system", 7.0, color=GREY))
    # Two remote diaphragms on the left.
    for cy, lab in ((88, "high side"), (218, "low side")):
        o.append(_ellipse(170, cy, 46, 34, fill="#edf1f4", sw=1.3))
        o.append(_ellipse(170, cy, 30, 21, fill="#ffffff", sw=1.0))
        o.append(_line(170, cy - 34, 170, cy + 34, sw=0.8, color=GREY))
        o.append(_txt(170, cy + 4, "diaphragm", 7.0, color=GREY))
        o.append(_txt(80, cy - 30, lab, 8.0, anchor="start"))
    # Capillary tubes coiled between the diaphragms and the transmitter.
    for y, cy in ((104, 88), (206, 218)):
        o.append(_path("M216,%d C260,%d 270,%d 306,%d S360,%d 430,%d"
                       % (cy, cy - 38, cy + 38, y, y - 26, y),
                       sw=1.6, color=BLUE))
    o.append(_txt(322, 110, "filled capillary", 7.4, anchor="start", color=BLUE))
    o.append(_txt(322, 200, "filled capillary", 7.4, anchor="start", color=BLUE))
    o.append(_txt(340, 270, "Simplified schematic — source courtesy: Endress+Hauser",
                  7.2, color=GREY))
    return _fig(
        svg(680, 285, "".join(o), esc(_aria(
            "Bộ truyền vi sai nối với hai màng từ xa qua hai ống mao dẫn chứa chất lỏng",
            "A differential-pressure transmitter connected to two remote diaphragms by filled capillary tubes"))),
        "Hình 1-2 · Sơ đồ đơn giản hóa bộ truyền dP có hệ thống chứa đầy chất lỏng nối tới hai màng từ xa; hai ống mao dẫn thay cho ống dẫn quy trình (nguồn: Endress+Hauser).",
        "Figure 1-2 · Simplified schematic of a dP transmitter with a filled system connecting to two remote diaphragms; the capillary tubes replace process-filled tubing (courtesy: Endress+Hauser).",
        "Bộ truyền dP ở bên phải nối bằng hai ống mao dẫn tới hai màng từ xa hình tròn ở bên trái",
        "A dP transmitter on the right joined by two capillary tubes to two circular remote diaphragms on the left")


@_reg
def fig_f103():
    """Figure 1-3 · Tuning-fork level switch."""
    o = [_defs()]
    o.append(_rect(272, 24, 136, 96, fill="#eef3fb", sw=1.2))
    o.append(_rect(304, 8, 72, 16, fill="#ffffff", sw=1.1))
    o.append(_txt(340, 60, "piezoelectric", 7.8))
    o.append(_txt(340, 72, "drive / receiver", 7.8))
    o.append(_rect(310, 120, 60, 42, fill="#ffffff", sw=1.1))
    for y in (126, 134, 142, 150):
        o.append(_line(310, y, 370, y, sw=0.7, color=GREY))
    o.append(_path("M312,162 L296,246 q0,20 16,22 q14,-2 14,-22 L318,162 Z",
                   fill="#dceaf2", sw=1.2))
    o.append(_path("M368,162 L384,246 q0,20 -16,22 q-14,-2 -14,-22 L362,162 Z",
                   fill="#dceaf2", sw=1.2))
    o.append(_arrow(286, 202, 286, 172, color=BLUE))
    o.append(_arrow(394, 244, 394, 214, color=BLUE))
    o.append(_txt(170, 44, "Housing", 8.0, anchor="start"))
    o.append(_txt(170, 98, "Threaded process connection", 8.0, anchor="start"))
    o.append(_txt(170, 268, "Vibrating fork tines", 8.0, anchor="start"))
    o.append(_txt(510, 132, "Resonant frequency in air", 8.0, anchor="start"))
    o.append(_txt(510, 148, " shifts 10-20% in liquid", 8.0, anchor="start"))
    o.append(_txt(510, 236, "Solids: amplitude falls", 8.0, anchor="start"))
    o.append(_txt(340, 296, "Simplified vector — source courtesy: Endress+Hauser",
                  7.2, color=GREY))
    return _fig(
        svg(680, 310, "".join(o), esc(_aria(
            "Công tắc mức dao động dạng chĩa: thân cảm biến, ren lắp và hai chĩa dao động",
            "Tuning-fork level switch with housing, process thread and two vibrating fork tines"))),
        "Hình 1-3 · Bản vẽ lại công tắc mức chĩa dao động: thân cảm biến nối ren tiến trình và hai chĩa dao động; tần số cộng hưởng dịch 10-20% khi ngập chất lỏng (nguồn: Endress+Hauser).",
        "Figure 1-3 · Vector redrawing of the tuning-fork level switch: sensor housing, process thread and two fork tines; resonant frequency shifts 10-20% when immersed in liquid (courtesy: Endress+Hauser).",
        "Công tắc mức dạng chĩa có thân, ren lắp và hai chĩa dao động với mũi tên dao động",
        "Tuning-fork level switch with housing, process thread and two vibrating tines with motion arrows")


@_reg
def fig_f104():
    """Figure 1-4 · First fitting distorts the profile; second adds swirl."""
    o = [_defs()]
    # First elbow.
    o.append(_path("M118,238 L118,142 Q118,72 198,72 L246,72", sw=2.2))
    o.append(_path("M178,238 L178,142 Q178,132 258,132 L302,132", sw=2.2))
    o.append(_arrow(300, 102, 330, 102))
    o.append(_path("M236,54 L236,90 M252,54 L252,86 M268,54 L268,82", sw=1.0, color=BLUE))
    o.append(_txt(214, 40, "distorted profile", 7.6, anchor="start", color=BLUE))
    o.append(_txt(108, 264, "First fitting", 8.2, anchor="start"))
    # Second elbow with swirl.
    o.append(_path("M398,238 L398,142 Q398,72 478,72 L526,72", sw=2.2))
    o.append(_path("M458,238 L458,142 Q458,132 538,132 L582,132", sw=2.2))
    o.append(_path("M550,102 q14,-18 28,0 q-14,18 -28,0 Z", sw=1.2, color=GREEN))
    o.append(_arrow(570, 102, 606, 102))
    o.append(_txt(500, 40, "superimposed swirl", 7.6, anchor="start", color=GREEN))
    o.append(_txt(388, 264, "Second fitting", 8.2, anchor="start"))
    # Flow direction and caption note.
    o.append(_txt(340, 292, "Flow →  velocity profile changes after each fitting",
                  7.6, color=GREY))
    return _fig(
        svg(680, 310, "".join(o), esc(_aria(
            "Hai đoạn ống khuỷu: đoạn đầu làm méo phân bố vận tốc, đoạn thứ hai chồng thêm chuyển động xoáy",
            "Two pipe elbows: the first distorts the velocity profile and the second superimposes swirl"))),
        "Hình 1-4 · Bản vẽ lại minh họa nguồn: khúc khuỷu đầu làm méo phân bố vận tốc, khúc thứ hai chồng thêm xoáy; đây là lý do cần đoạn ống thẳng trước và sau đồng hồ lưu lượng.",
        "Figure 1-4 · Redrawing of the source illustration: the first elbow distorts the velocity profile and the second superimposes swirl, explaining the straight-pipe requirements upstream and downstream of a flowmeter.",
        "Hai đường ống khuỷu có nhãn First fitting và Second fitting với mũi tên dòng chảy và xoáy",
        "Two elbowed pipes labelled First fitting and Second fitting with flow arrows and swirl")


@_reg
def fig_f105():
    """Figure 1-5 · Typical pressure profile of an orifice."""
    o = [_defs()]
    # Pressure graph.
    x0, y0, w, h = 76, 30, 520, 112
    for i in range(6):
        y = y0 + h - i * h / 5.0
        o.append(_line(x0, y, x0 + w, y, sw=0.6, color="#d8d8d8"))
        o.append(_txt(x0 - 6, y + 2.4, str(i * 20), 6.4, anchor="end", color=GREY))
    o.append(_txt(x0 - 6, y0 - 8, "100", 6.4, anchor="end", color=GREY))
    o.append(_line(x0, y0, x0, y0 + h, sw=1.0))
    o.append(_line(x0 + w, y0, x0 + w, y0 + h, sw=1.0))
    pts = [(x0, y0 + 2), (x0 + 170, y0 + 2), (x0 + 220, y0 + 12),
           (x0 + 248, y0 + 68), (x0 + 272, y0 + 104), (x0 + 300, y0 + 110),
           (x0 + 360, y0 + 78), (x0 + 420, y0 + 48), (x0 + w, y0 + 18)]
    o.append(_poly(pts, sw=2.0, color=BLUE))
    o.append(_txt(x0 - 2, y0 - 10, "A", 8.0, anchor="middle"))
    o.append(_txt(x0 + w + 2, y0 - 10, "C", 8.0, anchor="middle"))
    o.append(_txt(x0 + 300, y0 + 126, "B", 8.0, anchor="middle"))
    o.append(_txt(x0 + w - 6, y0 - 10, "Pressure curve", 7.2, anchor="end", color=BLUE))
    # Pipe and orifice.
    o.append(_rect(64, 172, 552, 60, fill="#f8f8f8", sw=1.2))
    o.append(_path("M64,178 q-10,24 0,48 M616,178 q10,24 0,48", sw=1.2))
    o.append(_rect(336, 166, 14, 72, fill="#c9c9c9", sw=1.2))
    o.append(_rect(350, 166, 12, 72, fill="#c9c9c9", sw=1.2))
    o.append(_line(340, 148, 340, 172, sw=0.9, color=GREY))
    for yy in (186, 196, 206, 218):
        o.append(_line(86, yy, 322, yy, sw=0.6, dash="4 3", color=GREY))
        o.append(_line(372, yy, 602, yy, sw=0.6, dash="4 3", color=GREY))
    o.append(_arrow(92, 202, 150, 202, color=INK))
    o.append(_txt(112, 190, "FLOW", 7.6, anchor="middle"))
    o.append(_line(300, 138, 300, 166, sw=0.9, color=GREY))
    o.append(_txt(300, 132, "P₁", 8.0, anchor="middle"))
    o.append(_line(420, 138, 420, 166, sw=0.9, color=GREY))
    o.append(_txt(420, 132, "P₂", 8.0, anchor="middle"))
    o.append(_txt(335, 254, "Orifice plate", 7.8, anchor="start"))
    o.append(_line(340, 240, 340, 250, sw=0.8, color=GREY))
    o.append(_txt(410, 254, "Vena contracta point", 7.8, anchor="start"))
    o.append(_line(380, 240, 380, 250, sw=0.8, color=GREY))
    return _fig(
        svg(680, 276, "".join(o), esc(_aria(
            "Đồ thị áp suất điển hình qua tấm lỗ: áp suất giảm tới vena contracta rồi phục hồi không hoàn toàn",
            "Typical pressure profile across an orifice plate: pressure falls to the vena contracta and recovers only partially"))),
        "Hình 1-5 · Đồ thị áp suất điển hình của tấm lỗ: áp suất P₁ giảm mạnh tới điểm B tại vena contracta rồi hồi lên P₂ nhưng không trở lại mức A.",
        "Figure 1-5 · Typical pressure profile of an orifice: pressure P₁ falls steeply to point B at the vena contracta, then recovers to P₂ without returning to level A.",
        "Đồ thị áp suất có nhãn A, B, C, P1, P2, Orifice plate và Vena contracta point",
        "Pressure graph labelled A, B, C, P1, P2, Orifice plate and Vena contracta point")


@_reg
def fig_f106():
    """Figure 1-6 · Magnetic flowmeter principle of operation."""
    o = [_defs()]
    o.append(_ellipse(340, 178, 148, 116, fill="#f2f7f8", sw=1.4))
    o.append(_ellipse(340, 178, 104, 78, fill="#ffffff", sw=1.2))
    # Coils above and below the pipe.
    o.append(_rect(268, 52, 58, 26, fill="#dff0d8", sw=1.2))
    o.append(_rect(354, 278, 58, 26, fill="#dff0d8", sw=1.2))
    o.append(_txt(297, 70, "FIELD COILS", 7.0))
    o.append(_txt(383, 296, "MAGNETIC FIELD", 7.0))
    # Field and electric field arrows.
    for x in (270, 300, 330, 360, 390, 414):
        o.append(_arrow(x, 92, x, 138, color=BLUE, sw=0.9))
    o.append(_arrow(340, 138, 340, 92, color=INK, sw=1.1))
    o.append(_txt(340, 126, "ELECTRIC FIELD, E", 7.4, color=INK))
    o.append(_txt(340, 206, "MAGNETIC FIELD, B", 7.4, color=BLUE))
    # Electrodes and sensing leads.
    o.append(_circle(236, 178, 11, fill="#dbe7f1", sw=1.2))
    o.append(_circle(444, 178, 11, fill="#dbe7f1", sw=1.2))
    o.append(_line(236, 178, 206, 150, sw=0.9, color=GREY))
    o.append(_line(444, 178, 474, 150, sw=0.9, color=GREY))
    o.append(_txt(202, 140, "SENSING ELECTRODE", 7.2, anchor="start"))
    o.append(_txt(478, 140, "PROCESS PIPE", 7.2, anchor="end"))
    o.append(_txt(478, 152, "INNER DIAMETER, D", 7.2, anchor="end"))
    # Flow arrow.
    o.append(_arrow(140, 238, 246, 238, color=GREEN, sw=1.6))
    o.append(_txt(140, 262, "CONDUCTIVE PROCESS", 7.2, anchor="start"))
    o.append(_txt(140, 274, "FLUID FLOW, V", 7.2, anchor="start"))
    return _fig(
        svg(680, 320, "".join(o), esc(_aria(
            "Nguyên lý đồng hồ lưu lượng từ tính: chất lỏng dẫn điện chạy trong ống, cuộn dây tạo từ trường và hai điện cực cảm ứng điện áp",
            "Magnetic flowmeter principle: conductive fluid flows in a pipe, field coils create a magnetic field and two electrodes sense the induced voltage"))),
        "Hình 1-6 · Nguyên lý đồng hồ lưu lượng từ tính: chất lỏng dẫn điện chảy qua ống, cuộn dây tạo từ trường B và hai điện cực cảm nhận điện trường E tỉ lệ với vận tốc.",
        "Figure 1-6 · Magnetic flowmeter principle: conductive fluid flows through the pipe, field coils create magnetic field B and two electrodes sense electric field E proportional to velocity.",
        "Sơ đồ đồng hồ từ tính có nhãn FIELD COILS, ELECTRIC FIELD E, SENSING ELECTRODE, MAGNETIC FIELD B và dòng chất lỏng dẫn điện",
        "Magnetic flowmeter schematic labelled FIELD COILS, ELECTRIC FIELD E, SENSING ELECTRODE, MAGNETIC FIELD B and conductive fluid flow")


@_reg
def fig_f107():
    """Figure 1-7 · Two very large magnetic flowmeters."""
    o = [_defs()]
    for cx, r in ((210, 104), (464, 128)):
        o.append(_circle(cx, 166, r, fill="#f2f5f6", sw=1.5))
        o.append(_circle(cx, 166, r - 18, fill="#ffffff", sw=1.2))
        o.append(_circle(cx, 166, r - 32, fill="#e7ecee", sw=1.0))
        for k in range(12):
            import math
            a = 2 * math.pi * k / 12
            o.append(_circle(cx + (r - 9) * math.cos(a), 166 + (r - 9) * math.sin(a),
                             3.2, fill="#ffffff", sw=0.8))
    o.append(_arrow(190, 166, 250, 166, color=BLUE, sw=1.4))
    o.append(_arrow(444, 166, 504, 166, color=BLUE, sw=1.4))
    o.append(_txt(210, 304, "Smaller meter", 8.0))
    o.append(_txt(464, 304, "Very large meter", 8.0))
    o.append(_txt(340, 34, "Full-bore magnetic flowmeters — no obstruction in the pipe",
                  8.0, color=GREY))
    return _fig(
        svg(680, 322, "".join(o), esc(_aria(
            "Hai đồng hồ lưu lượng từ tính đường kính lớn nhìn từ mặt bích, bên trong không có vật cản",
            "Two large flanged magnetic flowmeters seen end-on, with an unobstructed bore"))),
        "Hình 1-7 · Bản vẽ lại hai đồng hồ lưu lượng từ tính cỡ lớn nhìn từ mặt bích: đường kính trong thông suốt, không có vật cản làm tổn hất áp suất (nguồn: Endress+Hauser).",
        "Figure 1-7 · Vector redrawing of two very large magnetic flowmeters seen end-on: the bore is unobstructed, so there is no pressure loss (courtesy: Endress+Hauser).",
        "Hai đồng hồ lưu lượng từ tính mặt bích lớn có mũi tên dòng chảy ở tâm",
        "Two large flanged magnetic flowmeters with flow arrows at their centres")


@_reg
def fig_f108():
    """Figure 1-8 · Vortex shedding phenomenon."""
    o = [_defs()]
    o.append(_line(80, 58, 610, 58, sw=1.2))
    o.append(_line(80, 262, 610, 262, sw=1.2))
    o.append(_arrow(610, 58, 610, 262, color=INK, sw=1.0))
    o.append(_arrow(610, 262, 610, 58, color=INK, sw=1.0))
    o.append(_txt(626, 160, "Meter", 7.6, anchor="start"))
    o.append(_txt(626, 172, "Bore", 7.6, anchor="start"))
    # Streamlines and bluff body.
    for dy in (-72, -48, -24, 24, 48, 72):
        o.append(_path("M92,%d C210,%d 250,%d 292,%d" % (160 + dy, 160 + dy, 160 + dy, 160 + dy),
                       sw=0.8, color=GREY))
    o.append(_poly([(224, 126), (270, 142), (270, 178), (224, 194)],
                   fill="#a8c47a", sw=1.2))
    o.append(_arrow(96, 160, 156, 160, color=INK, sw=1.4))
    o.append(_txt(96, 146, "Flow", 8.0, anchor="start"))
    o.append(_txt(100, 226, "Still fluid", 7.8, anchor="start"))
    o.append(_txt(100, 246, "Shear layer", 7.8, anchor="start"))
    o.append(_txt(336, 78, "High velocity fluid", 7.8, anchor="start"))
    # Alternating vortices.
    for cx, cy in ((318, 112), (372, 82), (434, 116), (498, 88), (560, 126)):
        o.append(_path("M%d,%d q18,-22 36,0 q-18,22 -36,0 Z" % (cx, cy),
                       sw=1.2, color=BLUE))
        o.append(_arrow(cx + 30, cy - 8, cx + 10, cy + 6, color=BLUE, sw=0.8))
    for cx, cy in ((330, 204), (394, 234), (458, 200), (522, 232)):
        o.append(_path("M%d,%d q-18,22 -36,0 q18,-22 36,0 Z" % (cx, cy),
                       sw=1.2, color=GREEN))
        o.append(_arrow(cx - 30, cy + 8, cx - 10, cy - 6, color=GREEN, sw=0.8))
    o.append(_txt(470, 172, "Alternate vortices", 7.8, anchor="start"))
    return _fig(
        svg(680, 282, "".join(o), esc(_aria(
            "Hiện tượng thoát xoáy: chất lỏng đi qua vật cản tạo các xoáy luân phiên ở hai phía",
            "Vortex shedding: fluid passing a bluff body creates alternating vortices on both sides"))),
        "Hình 1-8 · Hiện tượng thoát xoáy: dòng chảy tách qua vật cản, tạo lớp cắt và các xoáy luân phiên; tần số xoáy tỉ lệ với vận tốc dòng.",
        "Figure 1-8 · Vortex shedding: flow separates around a bluff body, forming shear layers and alternate vortices whose frequency is proportional to stream velocity.",
        "Sơ đồ vật cản màu xanh lá với các xoáy luân phiên có nhãn Flow, Still fluid, Shear layer và Meter Bore",
        "Diagram of a green bluff body with alternate vortices labelled Flow, Still fluid, Shear layer and Meter Bore")


@_reg
def fig_f109():
    """Figure 1-9 · Turbine meter."""
    o = [_defs()]
    o.append(_rect(104, 112, 472, 92, fill="#f4f6f7", sw=1.4))
    for x in (104, 576):
        o.append(_rect(x - 16, 96, 32, 124, fill="#dfe5e8", sw=1.2))
        o.append(_line(x - 10, 110, x - 10, 206, sw=0.7, color=GREY))
        o.append(_line(x + 10, 110, x + 10, 206, sw=0.7, color=GREY))
    o.append(_line(120, 158, 560, 158, sw=1.0, color=GREY))
    # Rotor: shaft and angled blades.
    o.append(_rect(272, 150, 136, 16, fill="#c9d7df", sw=1.2))
    for x in (292, 326, 360, 394):
        o.append(_poly([(x, 150), (x + 14, 120), (x + 26, 120), (x + 14, 150)],
                       fill="#dceaf2", sw=1.0))
        o.append(_poly([(x + 4, 166), (x + 18, 196), (x + 30, 196), (x + 18, 166)],
                       fill="#dceaf2", sw=1.0))
    o.append(_circle(340, 158, 9, fill="#ffffff", sw=1.2))
    o.append(_rect(332, 72, 16, 34, fill="#f6e6c8", sw=1.1))
    o.append(_line(340, 106, 340, 120, sw=1.0, color=GREY))
    o.append(_arrow(150, 158, 220, 158, color=BLUE, sw=1.4))
    o.append(_txt(150, 144, "Flow", 7.8, anchor="start"))
    o.append(_txt(340, 60, "Magnetic pickup", 7.8))
    o.append(_txt(340, 238, "Multi-bladed rotor on bearings", 7.8))
    o.append(_txt(340, 262, "Blade tips passing the pickup set rotor speed", 7.2, color=GREY))
    return _fig(
        svg(680, 280, "".join(o), esc(_aria(
            "Đồng hồ lưu lượng tua-bin: rô-to nhiều cánh trên trục trong thân ống và đầu cảm ứng từ tính bên ngoài",
            "Turbine meter with a multi-bladed rotor inside a flanged spool and a magnetic pickup outside the pipe"))),
        "Hình 1-9 · Đồng hồ tua-bin: chất lỏng quay rô-to nhiều cánh, đầu cảm ứng từ tính bên ngoài ống đếm số cánh đi qua để suy ra vận tốc quay và lưu lượng.",
        "Figure 1-9 · Turbine meter: fluid turns a multi-bladed rotor and an external magnetic pickup counts passing blade tips to infer rotor speed and flow.",
        "Đồng hồ tua-bin có mặt bích hai đầu, rô-to nhiều cánh và đầu cảm ứng từ tính",
        "Turbine meter with flanges at both ends, multi-bladed rotor and magnetic pickup")


@_reg
def fig_f110():
    """Figure 1-10 · Clamp-on ultrasonic flow meter."""
    o = [_defs()]
    o.append(_rect(258, 18, 164, 262, fill="#f2f5f6", sw=1.4))
    o.append(_rect(274, 18, 132, 262, fill="#ffffff", sw=1.0))
    o.append(_rect(238, 74, 34, 54, fill="#dbe7f1", sw=1.2))
    o.append(_rect(408, 162, 34, 54, fill="#dbe7f1", sw=1.2))
    # Zig-zag ultrasonic path.
    o.append(_path("M255,92 L340,122 L425,180 L340,214 L255,150",
                   sw=1.2, color=BLUE, dash="5 3"))
    o.append(_arrow(300, 270, 300, 226, color=GREEN, sw=1.4))
    o.append(_txt(160, 58, "Clamp-on transducers", 7.8, anchor="start"))
    o.append(_txt(160, 74, "mounted outside the pipe", 7.2, anchor="start", color=GREY))
    o.append(_txt(470, 112, "Pipe wall", 7.8, anchor="start"))
    o.append(_txt(470, 196, "No process connection", 7.8, anchor="start"))
    o.append(_txt(470, 212, "or pressure loss", 7.2, anchor="start", color=GREY))
    o.append(_txt(470, 250, "Transit-time path", 7.8, anchor="start", color=BLUE))
    o.append(_txt(300, 296, "Flow", 7.8))
    return _fig(
        svg(680, 310, "".join(o), esc(_aria(
            "Đồng hồ siêu âm kẹp ngoài ống: hai đầu phát nhận nằm ngoài thành ống và đường truyền siêu âm đi qua dòng chảy",
            "Clamp-on ultrasonic flowmeter: two transducers sit outside the pipe wall and an ultrasonic path crosses the flowing stream"))),
        "Hình 1-10 · Đồng hồ siêu âm dạng kẹp: hai đầu phát/nhận gắn ngoài thành ống, không cần cắt ống hay tiếp xúc quy trình; đường truyền thời gian đi qua dòng chảy (nguồn: Endress+Hauser).",
        "Figure 1-10 · Clamp-on ultrasonic meter: two transducers mount outside the pipe wall without a process connection; the transit-time path crosses the flowing stream (courtesy: Endress+Hauser).",
        "Ống đứng có hai đầu dò kẹp ngoài và đường truyền siêu âm dạng zíc-zắc",
        "Vertical pipe with two clamp-on transducers and a zig-zag ultrasonic path")


@_reg
def fig_f111():
    """Figure 1-11 · Coriolis meter with a single straight full-bore tube."""
    o = [_defs()]
    o.append(_rect(106, 142, 468, 44, fill="#f2f5f6", sw=1.4))
    o.append(_rect(78, 130, 28, 68, fill="#dfe5e8", sw=1.2))
    o.append(_rect(574, 130, 28, 68, fill="#dfe5e8", sw=1.2))
    o.append(_rect(318, 96, 44, 38, fill="#e6eef4", sw=1.2))
    o.append(_txt(340, 116, "drive", 7.0))
    o.append(_circle(218, 142, 8, fill="#ffffff", sw=1.1))
    o.append(_circle(462, 186, 8, fill="#ffffff", sw=1.1))
    o.append(_arrow(186, 164, 250, 164, color=BLUE, sw=1.2))
    o.append(_arrow(494, 164, 430, 164, color=BLUE, sw=1.2))
    o.append(_path("M216,128 q124,-38 248,0", sw=1.0, dash="4 3", color=GREY))
    o.append(_path("M216,200 q124,38 248,0", sw=1.0, dash="4 3", color=GREY))
    o.append(_txt(340, 74, "Twist ∝ mass flow rate", 8.0))
    o.append(_txt(340, 248, "Single straight full-bore tube", 8.0))
    o.append(_txt(218, 124, "pickup", 7.0, anchor="middle"))
    o.append(_txt(462, 218, "pickup", 7.0, anchor="middle"))
    o.append(_txt(340, 276, "Simplified vector — source courtesy: Endress+Hauser",
                  7.2, color=GREY))
    return _fig(
        svg(680, 292, "".join(o), esc(_aria(
            "Đồng hồ khối lượng Coriolis có một ống thẳng, cuộn dẫn động ở giữa và hai cảm biến đầu ống đo lệch pha do xoắn",
            "Coriolis mass flowmeter with one straight tube, a central drive coil and end pickups sensing twist as a phase difference"))),
        "Hình 1-11 · Bản vẽ lại đồng hồ Coriolis có một ống thẳng đường kính đầy: cuộn dẫn động làm ống dao động, lực Coriolis gây xoắn và hai cảm biến đầu ống đo lệch pha tỉ lệ với lưu lượng khối lượng (nguồn: Endress+Hauser).",
        "Figure 1-11 · Vector redrawing of a Coriolis meter with one straight full-bore tube: the drive coil vibrates the tube, Coriolis forces twist it and two end pickups sense a phase difference proportional to mass flow (courtesy: Endress+Hauser).",
        "Ống thẳng Coriolis có cuộn dẫn động giữa, hai đầu cảm biến và mũi tên xoắn",
        "Straight Coriolis tube with central drive coil, two pickup sensors and twist arrows")


@_reg
def fig_f112():
    """Figure 1-12 · Thermocouples."""
    o = [_defs()]
    # Upper loop: two dissimilar wires joined at two junctions.
    o.append(_path("M150,92 Q180,32 280,32 L400,32 Q508,32 530,92",
                   sw=3.2, color=BLUE))
    o.append(_path("M150,92 Q180,152 280,152 L400,152 Q508,152 530,92",
                   sw=3.2, color="#8fbf4a"))
    o.append(_circle(150, 92, 6, fill=INK, sw=0.4, color=INK))
    o.append(_circle(530, 92, 6, fill=INK, sw=0.4, color=INK))
    o.append(_arrow(390, 48, 320, 48, color=INK, sw=1.0))
    o.append(_arrow(390, 136, 460, 136, color=INK, sw=1.0))
    o.append(_txt(150, 74, "T1", 8.0))
    o.append(_txt(530, 74, "T2", 8.0))
    o.append(_txt(150, 184, "MEASURING", 7.6, anchor="middle"))
    o.append(_txt(150, 196, "JUNCTION", 7.6, anchor="middle"))
    o.append(_txt(530, 184, "REFERENCE", 7.6, anchor="middle"))
    o.append(_txt(530, 196, "JUNCTION", 7.6, anchor="middle"))
    # Lower simplified circuit.
    o.append(_poly([(96, 246), (122, 232), (122, 260)], fill="#ffffff", sw=1.2, close=True))
    o.append(_line(122, 246, 436, 246, sw=1.4))
    o.append(_line(122, 260, 436, 260, sw=1.4))
    o.append(_rect(452, 224, 118, 62, fill="#dbe7f1", sw=1.2))
    o.append(_txt(511, 258, "INSTRUMENT", 7.8))
    o.append(_txt(280, 238, "THERMOCOUPLE", 8.0))
    o.append(_txt(122, 288, "MEASURING JUNCTION", 7.6, anchor="middle"))
    o.append(_txt(470, 288, "REFERENCE JUNCTION", 7.6, anchor="middle"))
    return _fig(
        svg(680, 306, "".join(o), esc(_aria(
            "Cặp nhiệt điện gồm hai dây vật liệu khác nhau nối ở đầu đo và đầu chuẩn, nối tới thiết bị đo",
            "Thermocouples formed from two dissimilar wires joined at measuring and reference junctions and connected to an instrument"))),
        "Hình 1-12 · Cặp nhiệt điện: hai dây vật liệu khác nhau tạo hiệu điện thế giữa đầu đo T1 và đầu chuẩn T2; phần dưới là sơ đồ nối cặp nhiệt điện tới thiết bị đo.",
        "Figure 1-12 · Thermocouples: two dissimilar wires generate a potential between measuring junction T1 and reference junction T2; the lower drawing shows the thermocouple connected to an instrument.",
        "Hai sơ đồ cặp nhiệt điện có nhãn T1, T2, MEASURING JUNCTION, REFERENCE JUNCTION và INSTRUMENT",
        "Two thermocouple drawings labelled T1, T2, MEASURING JUNCTION, REFERENCE JUNCTION and INSTRUMENT")


__all__ = ["FIGS"] + sorted(FIGS)
