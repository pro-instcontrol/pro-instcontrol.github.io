# -*- coding: utf-8 -*-
"""Vector figures for FII Unit 11 (Ultrasonic Sensors), figures 11.8-11.14.

Shared helpers come from ``fiifig09_common``; this module only draws figures.
All drawings are simplified, legible redraws of the printed page figures.
"""
import math

from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _circle, _ellipse, _poly, _path, BLUE, GREY, INK,
)

FIGS, _reg = make_registry("b")


# ------------------------------------------------------------------ helpers
def _burst(cx, base, amp, half=26, cycles=4, n=96):
    """A damped ultrasonic burst centred on ``cx``."""
    pts = []
    for i in range(n + 1):
        t = -1.0 + 2.0 * i / float(n)
        env = math.exp(-2.2 * abs(t))
        x = cx + half * t
        y = base - amp * env * math.sin(2.0 * math.pi * cycles * t)
        pts.append((x, y))
    d = "M " + " L ".join("%.2f,%.2f" % (x, y) for x, y in pts)
    return _path(d, color=INK, sw=1.3)


def _probe(cx, cy, angle, tag, w=20, h=58):
    """A tilted transducer; its active face is hatched."""
    a = math.radians(angle)
    dx, dy = math.sin(a), math.cos(a)
    px, py = math.cos(a), -math.sin(a)

    def P(s, t):
        return (cx + s * px + t * dx, cy + s * py + t * dy)

    body = [P(-w / 2.0, -h / 2.0), P(w / 2.0, -h / 2.0),
            P(w / 2.0, h / 2.0), P(-w / 2.0, h / 2.0)]
    face = [P(-w / 2.0, h / 2.0), P(w / 2.0, h / 2.0),
            P(w / 2.0, h / 2.0 - 9), P(-w / 2.0, h / 2.0 - 9)]
    return (_poly(body, fill="#fff", sw=1.2, close=True)
            + _poly(face, fill="url(#%s_h6)" % tag, sw=1.0, close=True))


def _block(x, y, w, h, lines, fill="#eef3fb", size=9):
    o = [_rect(x, y, w, h, fill, sw=1.1)]
    if len(lines) == 1:
        o.append(T(x + w / 2.0, y + h / 2.0 + 3, lines[0], size))
    else:
        top = y + h / 2.0 - (len(lines) - 1) * (size + 1) / 2.0
        for i, ln in enumerate(lines):
            o.append(T(x + w / 2.0, top + i * (size + 1) + 3, ln, size))
    return "".join(o)


# ------------------------------------------------------------------- 11.8
@_reg
def fig_f1108():
    tag = "f1108"
    o = [_defs_for(tag)]

    # Pulse generator and its pulse train.
    o.append(_block(30, 96, 100, 48, ["Pulse", "generator"], size=10))
    o.append(_line(130, 120, 140, 120, sw=1.3))
    o.append(_line(140, 120, 140, 150, sw=1.3))
    o.append(_line(140, 150, 150, 150, sw=1.3))
    o.append(_path("M 150,150 L 150,130 L 166,130 L 166,150 L 182,150 "
                   "L 182,130 L 198,130 L 198,150 L 214,150 L 214,130 "
                   "L 230,130 L 230,150", color=BLUE, sw=1.3))
    o.append(_line(230, 150, 356, 150, sw=1.3))

    # Echo amplifier branch and trigger loop to the time base.
    o.append(_block(250, 192, 92, 42, ["Echo", "amplifier"], size=9))
    o.append(_line(300, 150, 300, 192, sw=1.2))
    o.append(A(tag, 250, 213, 206, 213, color=BLUE))
    o.append(_line(206, 213, 206, 286, sw=1.2))
    o.append(_line(80, 144, 80, 322, sw=1.2))
    o.append(A(tag, 80, 322, 160, 322, color=BLUE))

    # Time base with its scope.
    o.append(_rect(160, 286, 150, 74, "#fff", sw=1.2))
    o.append(_circle(235, 318, 22, fill="#fff", sw=1.2))
    o.append(_path("M 219,322 L 227,307 L 227,329 L 235,307 L 235,329 "
                   "L 243,307 L 243,329 L 251,313", color=BLUE, sw=1.1))
    o.append(T(235, 351, "Time base", 9))

    # Crystal, media and ray paths.
    o.append(_rect(356, 132, 16, 68, "url(#%s_h6)" % tag, sw=1.2))
    o.append(T(364, 123, "Crystal", 10))
    o.append(A(tag, 364, 216, 364, 204, color=BLUE))
    o.append(T(364, 232, "Transmitter/Receiver", 9))
    o.append(_rect(372, 128, 240, 92, "#fff", sw=1.2))
    o.append(_line(492, 128, 492, 220, sw=1.1, dash="4,3"))
    o.append(T(432, 210, "Medium 1", 9))
    o.append(T(552, 210, "Medium 2", 9))
    o.append(A(tag, 374, 148, 540, 166, color=BLUE))
    o.append(A(tag, 540, 166, 610, 176, color=BLUE))
    o.append(A(tag, 540, 172, 374, 194, color=BLUE))

    return _caption("".join(o), 380,
                    "Hình 11.8 · Sơ đồ đo.",
                    "Figure 11.8 · Measurement scheme.",
                    "Máy phát xung qua bộ khuếch đại xung đến tinh thể phát và thu; "
                    "đường phản hồi qua bộ khuếch đại tiếng vang tới bộ quét thời gian; "
                    "chùm tia đi và phản xạ trong Môi trường 1 và Môi trường 2.",
                    "A pulse generator feeds a crystal through a pulse train; the echo "
                    "amplifier returns the received pulse to a time-base scope; rays "
                    "travel and reflect across Medium 1 and Medium 2")


# ------------------------------------------------------------------- 11.9
@_reg
def fig_f1109():
    tag = "f1109"
    o = [_defs_for(tag)]
    base, ytop = 190, 64

    # Axes.
    o.append(A(tag, 95, base, 616, base, color=INK, sw=1.1))
    o.append(A(tag, 95, base, 95, ytop, color=INK, sw=1.1))
    o.append(T(72, 88, "Response", 9, anchor="start"))
    o.append(T(622, 194, "Time", 9, anchor="start"))

    # Repetition interval.
    o.append(A(tag, 150, 56, 550, 56, color=BLUE, sw=1.1))
    o.append(A(tag, 550, 50, 150, 50, color=BLUE, sw=1.1))
    o.append(T(350, 43, "TR", 10))

    # Outgoing and reflected bursts.
    o.append(_burst(150, base, 44))
    o.append(_burst(300, base, 32))
    o.append(_burst(390, base, 30))
    o.append(_burst(455, base, 26))
    o.append(_burst(550, base, 44))

    # Timing callouts.
    o.append(A(tag, 150, 258, 150, 232, color=BLUE, sw=1.0))
    o.append(T(150, 272, "1st outgoing", 8))
    o.append(T(150, 283, "pulse", 8))
    o.append(A(tag, 300, 250, 300, 222, color=BLUE, sw=1.0))
    o.append(T(300, 264, "1st reflected", 8))
    o.append(T(300, 275, "pulse", 8))
    o.append(A(tag, 390, 248, 390, 221, color=BLUE, sw=1.0))
    o.append(T(390, 262, "2nd reflected", 8))
    o.append(T(390, 273, "pulse", 8))
    o.append(A(tag, 455, 250, 455, 224, color=BLUE, sw=1.0))
    o.append(T(455, 300, "3rd reflected", 8))
    o.append(T(455, 311, "pulse", 8))
    o.append(A(tag, 568, 112, 552, 140, color=BLUE, sw=1.0))
    o.append(T(574, 88, "2nd outgoing", 9, anchor="start"))
    o.append(T(574, 100, "pulse", 9, anchor="start"))

    return _caption("".join(o), 330,
                    "Hình 11.9 · Dao động phản xạ của tín hiệu siêu âm.",
                    "Figure 11.9 · The reflected wave of the ultrasonic signal.",
                    "Đồ thị đáp ứng theo thời gian với chu kỳ lặp TR: xung phát thứ nhất, "
                    "các xung phản xạ thứ nhất, thứ hai, thứ ba và xung phát thứ hai.",
                    "Response versus time with repetition interval TR: the first outgoing "
                    "pulse, the first, second and third reflected pulses, and the second "
                    "outgoing pulse")


# ------------------------------------------------------------------- 11.10
@_reg
def fig_f1110():
    tag = "f1110"
    o = [_defs_for(tag)]

    # Vessel and liquid surface.
    o.append(_rect(200, 70, 280, 230, "#fff", sw=1.3))
    o.append(_line(200, 140, 480, 140, sw=1.2, color=BLUE))
    o.append(T(220, 132, "Liquid surface", 8, anchor="start", color=BLUE))

    # Crystal at the bottom of the vessel.
    o.append(_rect(300, 300, 80, 34, "url(#%s_h6)" % tag, sw=1.2))
    o.append(T(390, 320, "Crystal", 9, anchor="start"))
    o.append(A(tag, 340, 248, 340, 238, color=BLUE))
    o.append(T(340, 356, "Transmitter/Receiver", 9))

    # Triangular ultrasonic beam with outgoing and returning rays.
    o.append(_line(300, 300, 340, 140, sw=1.2))
    o.append(_line(380, 300, 340, 140, sw=1.2))
    o.append(A(tag, 313, 264, 334, 168, color=BLUE))
    o.append(A(tag, 367, 168, 346, 264, color=BLUE))

    return _caption("".join(o), 370,
                    "Hình 11.10 · Sơ đồ kỹ thuật đo mức bằng siêu âm.",
                    "Figure 11.10 · A schematic of ultrasonic level measurement technique.",
                    "Bình chứa có mặt chất lỏng; tinh thể phát và thu đặt ở đáy phát chùm "
                    "tia hình tam giác lên mặt chất lỏng và nhận tia phản xạ.",
                    "A vessel with a liquid surface; a bottom-mounted transmitter/receiver "
                    "crystal sends a triangular beam up to the surface and receives the echo")


# ------------------------------------------------------------------- 11.11
@_reg
def fig_f1111():
    tag = "f1111"
    o = [_defs_for(tag)]

    # Crystal and the metal block.
    o.append(_rect(210, 138, 80, 48, "url(#%s_h6)" % tag, sw=1.2))
    o.append(T(198, 166, "Crystal", 9, anchor="end"))
    o.append(_line(290, 120, 610, 120, sw=1.3))
    o.append(_line(290, 220, 610, 220, sw=1.3))
    o.append(_line(290, 120, 290, 220, sw=1.3))
    o.append(_path("M 490,120 C 482,136 498,150 490,168 C 482,186 498,202 490,220",
                   color=INK, sw=1.4))
    o.append(T(450, 250, "Crack", 9, color=BLUE))
    o.append(A(tag, 484, 242, 490, 224, color=BLUE, sw=1.0))

    return _caption("".join(o), 300,
                    "Hình 11.11 · Sơ đồ kỹ thuật phát hiện vết nứt.",
                    "Figure 11.11 · A schematic of crack detection technique.",
                    "Tinh thể áp vào khối kim loại; vết nứt ngoằn ngoèo ở phía bên phải "
                    "của khối đóng vai trò là môi trường thứ hai phản xạ sóng siêu âm.",
                    "A crystal coupled to a metal block; the wavy crack at the right of "
                    "the block acts as the second medium that reflects the ultrasound")


# ------------------------------------------------------------------- 11.12
@_reg
def fig_f1112():
    tag = "f1112"
    o = [_defs_for(tag)]

    # Signal chain.
    o.append(_block(90, 60, 95, 56, ["Ultrasound", "source"]))
    o.append(_block(215, 60, 105, 56, ["Amplifier", "and detector"]))
    o.append(_block(350, 60, 95, 44, ["Audio", "amplifier"]))
    o.append(A(tag, 185, 88, 215, 88, color=BLUE))
    o.append(A(tag, 320, 88, 350, 88, color=BLUE))
    o.append(A(tag, 445, 88, 474, 88, color=BLUE))
    o.append(T(480, 72, "Audio output", 9, anchor="start"))
    o.append(_path("M 500,76 C 528,72 530,100 506,100", color=INK, sw=1.3))
    o.append(_circle(500, 88, 6, fill="#fff", sw=1.2))
    o.append(_circle(518, 96, 5, fill="#fff", sw=1.2))

    # Incident and received ultrasound.
    o.append(A(tag, 140, 116, 250, 174, color=BLUE))
    o.append(T(168, 140, "8 MHz", 9, anchor="start"))
    o.append(A(tag, 268, 174, 292, 116, color=BLUE))
    o.append(T(362, 142, "8.0 MHz ± Δf", 9))

    # Cuff, transducer and skin.
    o.append(_ellipse(330, 205, 112, 28, fill="#fff", sw=1.2))
    o.append(T(450, 192, "Cuff", 9, anchor="start"))
    o.append(_rect(280, 192, 70, 24, "url(#%s_h6)" % tag, sw=1.2))
    o.append(_line(160, 236, 558, 236, sw=1.2))
    o.append(A(tag, 500, 236, 556, 236, color=BLUE, sw=1.0))
    o.append(T(571, 240, "Skin", 9, anchor="start"))

    # Waves into and back from the brachial artery.
    o.append(A(tag, 288, 218, 244, 268, color=BLUE))
    o.append(A(tag, 246, 272, 302, 220, color=BLUE))
    o.append(T(214, 268, "8 MHz incident", 8, anchor="end"))
    o.append(T(214, 280, "ultrasonic wave", 8, anchor="end"))
    o.append(T(318, 270, "8 MHz reflected wave", 8, anchor="start"))
    o.append(_path("M 170,296 C 230,284 270,308 330,296 C 390,284 450,308 552,296",
                   color=INK, sw=1.3))
    o.append(_path("M 170,316 C 230,304 270,328 330,316 C 390,304 450,328 552,316",
                   color=INK, sw=1.3))
    o.append(T(150, 312, "Blood flow", 9, anchor="end"))
    o.append(T(566, 316, "Brachial artery", 9, anchor="start"))

    return _caption("".join(o), 350,
                    "Hình 11.12 · Xác định huyết áp bằng siêu âm.",
                    "Figure 11.12 · Ultrasonic determination of blood pressure.",
                    "Nguồn siêu âm 8 MHz qua bộ khuếch đại và tách sói tới tai nghe; "
                    "vòng bít, sóng tới 8 MHz và sóng phản xạ 8 MHz tại động mạch cánh tay.",
                    "An 8 MHz ultrasound source through an amplifier and detector to an "
                    "audio output; cuff, 8 MHz incident and reflected waves at the brachial "
                    "artery, with an 8.0 MHz ± Δf beat note")


# ------------------------------------------------------------------- 11.13
@_reg
def fig_f1113():
    tag = "f1113"
    o = [_defs_for(tag)]

    # Vessel walls.
    o.append(_line(170, 120, 585, 120, sw=1.2))
    o.append(_line(170, 255, 585, 255, sw=1.2))

    # (I) two facing, inclined transducers and the acoustic pulse.
    o.append(_probe(205, 154, 22, tag))
    o.append(_probe(285, 154, -22, tag))
    o.append(_poly([(214, 180), (276, 180), (268, 193), (222, 193)],
                   fill="url(#%s_h6)" % tag, sw=1.0, close=True))
    o.append(A(tag, 158, 220, 198, 220, color=BLUE))
    o.append(T(150, 215, "u", 10, anchor="end"))
    o.append(T(250, 238, "L", 10))
    o.append(_path("M 213,206 A 20,20 0 0 0 229,199", color=BLUE, sw=1.0))
    o.append(T(236, 208, "θ", 10))
    o.append(T(245, 292, "(I)", 10))

    # (II) two transducers on the same side; shaded beam intersection.
    o.append(_probe(345, 142, 20, tag))
    o.append(_probe(397, 142, -20, tag))
    o.append(_poly([(352, 175), (390, 175), (371, 236)],
                   fill="url(#%s_h6)" % tag, sw=1.0, close=True))
    o.append(T(371, 292, "(II)", 10))

    # (III) lens-focused beam.
    o.append(_probe(455, 134, 12, tag))
    o.append(_path("M 436,170 Q 464,182 488,170", color=INK, sw=1.3))
    o.append(_poly([(442, 178), (484, 178), (474, 234), (452, 234)],
                   fill="url(#%s_h6)" % tag, sw=1.0, close=True))
    o.append(T(465, 292, "(III)", 10))

    # (IV) tungsten-powder epoxy backing and range-gated region.
    o.append(_poly([(516, 88), (546, 100), (538, 118), (508, 106)],
                   fill="url(#%s_h7)" % tag, sw=1.1, close=True))
    o.append(_probe(528, 136, -22, tag))
    o.append(_poly([(506, 180), (534, 180), (522, 236), (500, 236)],
                   fill="url(#%s_h6)" % tag, sw=1.0, close=True))
    o.append(T(528, 292, "(IV)", 10))

    return _caption("".join(o), 330,
                    "Hình 11.13 · Các cấu hình bộ chuyển đổi siêu âm.",
                    "Figure 11.13 · Ultrasonic transducer configurations.",
                    "Bốn cấu hình (I) đến (IV) qua thành mạch: cặp đầu dò đối diện nghiêng góc θ, "
                    "giao thoa chùm tia, chùm hội tụ và vùng chọn độ sâu có lớp nền epoxy bột vonfram.",
                    "Four configurations (I) to (IV) across a vessel: facing inclined probes "
                    "at angle θ over path L, beam intersection, a focused beam, and a "
                    "range-gated region with a tungsten-powder epoxy backing")


# ------------------------------------------------------------------- 11.14
@_reg
def fig_f1114():
    tag = "f1114"
    o = [_defs_for(tag)]

    # Oscillator and crossed ultrasound beams.
    o.append(_block(55, 200, 95, 40, ["Oscillator"]))
    o.append(A(tag, 150, 220, 192, 236, color=BLUE))
    o.append(_line(200, 214, 272, 296, sw=1.2, color=GREY))
    o.append(_line(272, 214, 200, 296, sw=1.2, color=GREY))
    for x, y in ((194, 208), (266, 208), (194, 290), (266, 290)):
        o.append(_rect(x, y, 18, 12, "url(#%s_h6)" % tag, sw=1.0))
    o.append(A(tag, 192, 225, 192, 256, color=BLUE))
    o.append(T(180, 234, "u", 10, anchor="end"))
    o.append(_path("M 230,256 A 16,16 0 0 0 244,250", color=BLUE, sw=1.0))
    o.append(T(248, 258, "θ", 10))

    # Receiver chain.
    o.append(A(tag, 266, 220, 292, 170, color=BLUE))
    o.append(_block(292, 130, 88, 40, ["RF", "amplifier"]))
    o.append(_block(410, 130, 88, 40, ["Detector"]))
    o.append(_block(528, 130, 96, 40, ["Audio", "amplifier"]))
    o.append(A(tag, 380, 150, 410, 150, color=BLUE))
    o.append(A(tag, 498, 150, 528, 150, color=BLUE))
    o.append(A(tag, 560, 170, 500, 202, color=BLUE))
    o.append(T(490, 210, "Audio output", 9, anchor="end"))
    o.append(T(490, 222, "to speaker", 9, anchor="end"))
    o.append(A(tag, 576, 170, 576, 236, color=BLUE))
    o.append(_block(500, 236, 116, 42, ["Zero crossing", "detector"]))
    o.append(A(tag, 558, 278, 558, 306, color=BLUE))
    o.append(_block(500, 306, 116, 42, ["Low-pass", "filter"]))
    o.append(A(tag, 500, 327, 430, 327, color=BLUE))
    o.append(T(422, 323, "Output to", 9, anchor="end"))
    o.append(T(422, 335, "recorder", 9, anchor="end"))

    return _caption("".join(o), 370,
                    "Hình 11.14 · Lưu lượng kế máu siêu âm Doppler.",
                    "Figure 11.14 · Doppler ultrasonic blood flowmeter.",
                    "Dao động viên tới các đầu dò chéo góc θ với vận tốc dòng máu u; "
                    "chuỗi thu gồm RF amplifier, detector, audio amplifier, zero crossing "
                    "detector và low-pass filter tới loa và máy ghi.",
                    "An oscillator drives crossed transducers at angle θ to blood velocity u; "
                    "the receiver chain runs through RF amplifier, detector, audio amplifier, "
                    "zero crossing detector and low-pass filter to a speaker and recorder")
