# -*- coding: utf-8 -*-
"""Vector figures A-12, A-13 and A-14 for ABOK Unit 38, Appendix A.

Printed diagram labels stay in English inside the SVG. Each figure returns
``vfig._fig(svg, vi_caption, en_caption, vi_aria, en_aria)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _arrow, _circle, _defs, _ellipse, _fig, _line,
                  _path, _rect, _txt, svg)

AMP = chr(38) + "amp;"

FIGS = {}


def _reg(f):
    """Register a figure callable under its function name."""
    FIGS[f.__name__] = f
    return f


def esc(s):
    """Escape one SVG text/aria string, emitting & exactly once as &amp;."""
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


def defs(tag):
    """Figure-specific defs so marker and pattern IDs never collide."""
    return (_defs().replace('"a6"', '"%s_a6"' % tag)
                   .replace('"a7"', '"%s_a7"' % tag)
                   .replace('"h6"', '"%s_h6"' % tag)
                   .replace('"h7"', '"%s_h7"' % tag))


def T(x, y, s, size=7, anchor="middle", color=INK, weight="", underline=False):
    """One contiguous text node."""
    t = _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)
    if underline:
        t = t.replace("fill:", "text-decoration:underline;fill:", 1)
    return t


def A(x1, y1, x2, y2, tag, sw=1.2, color=INK, dash=""):
    """Arrow that uses this figure's own marker ID."""
    return _arrow(x1, y1, x2, y2, sw=sw, color=color, dash=dash,
                  head=tag + "_a6")


def bullets(x, y, labels, gap=18, size=7):
    """Bullet list drawn with circles, so bullet glyphs are not text boxes."""
    o = []
    for i, lab in enumerate(labels):
        cy = y + i * gap
        o.append(_circle(x, cy - 3, 1.6, fill=GREY))
        o.append(T(x + 10, cy, lab, size, anchor="start"))
    return "".join(o)


def field_device(cx, cy, r, labels, gap=14):
    """A field device circle with its internal function blocks."""
    o = [_circle(cx, cy, r, fill="#e9edf2", sw=1.4)]
    y0 = cy - (len(labels) - 1) * gap / 2.0
    for i, lab in enumerate(labels):
        yy = y0 + i * gap
        o.append(_rect(cx - 23, yy - 6.5, 46, 13, "#fdfdfd", 0.8, stroke=GREY))
        sz = 7 if lab in ("AIR", "PID") else 6.5
        o.append(T(cx, yy + 2.3, lab, sz))
    return "".join(o)


@_reg
def fig_f3812():
    """Figure A-12: hybrid system architecture."""
    tag = "f3812"
    o = [defs(tag)]

    # Workstation HMI above an essentially open network bus.
    o.append(_rect(40, 20, 130, 36, "#ffffff", 1.1, stroke=INK))
    o.append(T(105, 42, "Workstation as HMI", 7, weight="600"))
    o.append(_line(40, 64, 640, 64, sw=1.2))
    o.append(A(170, 64, 640, 64, tag))
    o.append(A(170, 64, 40, 64, tag))
    o.append(T(340, 54, "Essentially Open Network Flexibility", 8, weight="600"))

    # Four distributed control boxes hanging off the bus.
    for x in (300, 370, 440, 510):
        o.append(_line(x + 29, 64, x + 29, 82, sw=1.0, color=GREY))
        o.append(_rect(x, 82, 58, 26, "#eef3fb", 1.0, stroke=INK))
        o.append(T(x + 29, 99, "Control", 7))

    # Left hand notes: the industrial-grade PC and supplier software.
    o.append(A(105, 112, 105, 58, tag))
    o.append(T(40, 124, "Industrial grade PC", 7, anchor="start"))
    o.append(T(40, 144, "Can be server for smaller system", 7, anchor="start"))
    o.append(T(40, 166, "Software from system supplier often has consistent "
                        "templates for,", 7, anchor="start"))
    o.append(bullets(52, 188, ("Screen Views", "Trends", "History", "etc.")))
    o.append(T(40, 262, "Diagnostics function as a system", 7, anchor="start"))

    # Right hand notes: one distributed strategy and one configuration.
    o.append(A(390, 112, 390, 84, tag))
    o.append(T(360, 124, "Single distributed control strategy", 7, anchor="start"))
    o.append(T(380, 144, "Single configuration", 7, anchor="start"))
    o.append(T(380, 164, "Created on any PC away from system", 7, anchor="start"))
    o.append(T(380, 184, "Use any PC as a simulator", 7, anchor="start"))

    return _fig(
        svg(680, 290, "".join(o),
            esc("Hybrid system architecture: workstation as HMI on an open "
                "network with distributed control")),
        "Hình A-12: Kiến trúc hệ thống hybrid kết hợp tính đơn giản của PLC với sự tinh vi của DCS",
        "Figure A-12: Hybrid System Architecture Blends PLC Simplicity with DCS Sophistication",
        "Sơ đồ có ô Workstation as HMI nối vào đường mạng Essentially Open Network Flexibility "
        "với bốn ô Control. Bên trái ghi Industrial grade PC, khả năng làm server, phần mềm của "
        "nhà cung cấp có mẫu tự dụng cho Screen Views, Trends, History, v.v. và chẩn đoán như "
        "một hệ thống. Bên phải ghi chiến lược điều khiển phân tán duy nhất, cấu hình duy nhất, "
        "tạo trên bất kỳ PC nào và dùng PC làm mô phỏng.",
        "Diagram with a Workstation as HMI box on an Essentially Open Network Flexibility bus "
        "above four Control boxes. Left notes describe an industrial grade PC that can be a "
        "server, supplier software with consistent templates for Screen Views, Trends, History "
        "and so on, and diagnostics functioning as a system. Right notes describe a single "
        "distributed control strategy, a single configuration, creation on any PC away from the "
        "system and using any PC as a simulator")


@_reg
def fig_f3813():
    """Figure A-13: Foundation Fieldbus itself can be the controller."""
    tag = "f3813"
    o = [defs(tag)]

    # PC as HMI on the fieldbus open network.
    o.append(_rect(40, 20, 110, 36, "#ffffff", 1.1, stroke=INK))
    o.append(T(95, 42, "PC as HMI", 7.5, weight="600"))
    o.append(_line(40, 64, 640, 64, sw=1.2))
    o.append(A(170, 64, 640, 64, tag))
    o.append(A(170, 64, 40, 64, tag))
    o.append(T(340, 54, "Fieldbus Open Network Flexibility", 8, weight="600"))

    # Field devices hanging off the bus.
    for x, w, lab in ((280, 70, "Sensors"), (360, 70, "Analyzer"),
                      (440, 70, "Valves"), (520, 70, "Motors")):
        o.append(_line(x + w / 2.0, 64, x + w / 2.0, 80, sw=1.0, color=GREY))
        o.append(_rect(x, 80, w, 28, "#eef3fb", 1.0, stroke=INK))
        o.append(T(x + w / 2.0, 97, lab, 7))
    o.append(_line(632, 64, 632, 80, sw=1.0, color=GREY))
    o.append(_rect(590, 80, 84, 28, "#eef3fb", 1.0, stroke=INK))
    o.append(T(632, 93, "Multivariable", 7))
    o.append(T(632, 105, "Controller", 7))

    # User Choice note column.
    o.append(A(95, 112, 95, 58, tag))
    o.append(T(40, 124, "User Choice;", 7.5, anchor="start"))
    o.append(T(40, 144, "Configures control database and:", 7, anchor="start"))
    o.append(bullets(52, 166, ("Screen Views", "Trends", "History", "etc.")))

    # Smart device note column.
    o.append(A(315, 112, 315, 80, tag))
    o.append(T(280, 124, "Smart Transmitters, Sensors, End Elements:", 7,
               anchor="start"))
    o.append(T(300, 144, "Multivendor within same system", 7, anchor="start"))
    o.append(T(300, 164, "Common Function Blocks", 7, anchor="start"))
    o.append(bullets(312, 184, ("configuration", "documentation",
                                "tag names & HMI “calls”",
                                "peer-to-peer links for complex strategies")))

    return _fig(
        svg(680, 270, "".join(o),
            esc("Foundation Fieldbus: PC as HMI and smart devices on an open network")),
        "Hình A-13: Bản thân Foundation Fieldbus có thể là bộ điều khiển",
        "Figure A-13: Foundation Fieldbus Itself can be the Controller",
        "Sơ đồ có ô PC as HMI trên đường Fieldbus Open Network Flexibility, nối với "
        "Sensors, Analyzer, Valves, Motors và Multivariable Controller. Cột ghi chú "
        "bên trái là User Choice; với cơ sở dữ liệu điều khiển gồm Screen Views, Trends, "
        "History, v.v. Cột bên phải nêu Smart Transmitters, Sensors, End Elements: đa "
        "nhà cung cấp trong cùng hệ thống, Common Function Blocks, cấu hình, tài liệu, "
        "tag names và HMI calls cùng liên kết peer-to-peer cho chiến lược phức tạp.",
        "Diagram with a PC as HMI box on a Fieldbus Open Network Flexibility bus "
        "connected to Sensors, Analyzer, Valves, Motors and a Multivariable Controller. "
        "The left note column describes User Choice; a control database with Screen Views, "
        "Trends, History and so on. The right note column describes smart transmitters, "
        "sensors and end elements: multivendor devices in one system, Common Function "
        "Blocks, configuration, documentation, tag names and HMI calls, plus peer-to-peer "
        "links for complex strategies")


@_reg
def fig_f3814():
    """Figure A-14: control strategy fully in the field."""
    tag = "f3814"
    o = [defs(tag)]

    # Two controllers in cascade.
    o.append(_rect(30, 24, 110, 28, "#ffffff", 1.1, stroke=INK))
    o.append(T(85, 42, "Controller", 7.5, weight="600"))
    o.append(T(220, 30, "Cascaded !", 7, weight="600"))
    o.append(A(140, 38, 300, 38, tag))
    o.append(_rect(300, 24, 110, 28, "#ffffff", 1.1, stroke=INK))
    o.append(T(355, 42, "Controller", 7.5, weight="600"))

    # Two large field devices and their oval callouts.
    blocks6 = ("AIR", "FAZ 4-8 IN", "FAZ 4-8 OUT",
               "TAS 4-8 IN", "TAS 4-8 OUT", "PID")
    o.append(field_device(150, 130, 58, blocks6))
    o.append(field_device(500, 130, 58, blocks6))
    o.append(_ellipse(150, 202, 50, 14, fill="#ffffff"))
    o.append(T(150, 205, "Flow Transmitter", 7.5))
    o.append(_ellipse(500, 202, 34, 14, fill="#ffffff"))
    o.append(T(500, 205, "Valve", 7.5))

    # Two pressure transmitters below.
    blocks3 = ("AIR", "FAZ 4-8 IN", "FAZ 4-8 OUT")
    o.append(field_device(230, 240, 34, blocks3))
    o.append(field_device(390, 240, 34, blocks3))
    o.append(_ellipse(230, 292, 54, 14, fill="#ffffff"))
    o.append(T(230, 295, "Pressure Transmitter", 7))
    o.append(_ellipse(390, 292, 54, 14, fill="#ffffff"))
    o.append(T(390, 295, "Pressure Transmitter", 7))

    # Signal paths between the controllers and the field devices.
    o.append(_line(85, 52, 85, 72, sw=1.0, color=GREY))
    o.append(_path("M85 72 L120 92", sw=1.0, color=GREY))
    o.append(_line(355, 52, 355, 64, sw=1.0, color=GREY))
    o.append(_line(355, 64, 500, 64, sw=1.0, color=GREY))
    o.append(A(500, 64, 500, 72, tag, sw=1.0, color=GREY))
    o.append(A(208, 120, 442, 120, tag, sw=1.0, color=GREY, dash="4 3"))
    o.append(_line(150, 188, 230, 206, sw=1.0, color=GREY))
    o.append(_line(500, 188, 390, 206, sw=1.0, color=GREY))

    return _fig(
        svg(680, 320, "".join(o),
            esc("Control strategy fully in the field: cascaded controllers "
                "and field devices with function blocks")),
        "Hình A-14: Chiến lược điều khiển hoàn toàn “tại hiện trường”",
        "Figure A-14: Control Strategy Fully “in the field”",
        "Sơ đồ hai ô Controller được nối kiểu Cascaded ! với Flow Transmitter và Valve "
        "có các khối bên trong AIR, FAZ 4-8 IN, FAZ 4-8 OUT, TAS 4-8 IN, TAS 4-8 OUT và "
        "PID. Phía dưới là hai Pressure Transmitter cũng chứa các khối tương tự, cho thấy "
        "chiến lược điều khiển nằm hoàn toàn tại hiện trường.",
        "Diagram with two cascaded Controller blocks linked to a Flow Transmitter and a "
        "Valve whose internal blocks are AIR, FAZ 4-8 IN, FAZ 4-8 OUT, TAS 4-8 IN, "
        "TAS 4-8 OUT and PID. Two Pressure Transmitter devices below carry similar blocks, "
        "showing a control strategy located fully in the field")
