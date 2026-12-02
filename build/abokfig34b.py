# -*- coding: utf-8 -*-
"""Vector figures 34-3 and 34-4 for ABOK Unit 34, Maintenance, Long-Term
Support and System Management.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
printed pp.425 and 427. The two printed line drawings are redrawn as clean
SVG with their verified English node labels; the captions and aria
descriptions are bilingual. Each callable returns the standard five-tuple
through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _arrow, _circle, _defs, _fig, _line, _rect,
                  _txt, svg)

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


def rbox(cx, cy, w, h, s, fs=5.4, fill="#eef3fb", stroke=INK):
    """Rounded-free rectangular node with one verbatim English label."""
    return (_rect(cx - w / 2.0, cy - h / 2.0, w, h, fill, 0.9, stroke=stroke)
            + T(cx, cy + fs * 0.35, s, fs))


# ------------------------------------------------------------------ 34-3
@_reg
def fig_f3403():
    """Figure 34-3: The Branches of Modern Maintenance."""
    tag = "f3403"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    # Root and the three branch columns.
    o.append(rbox(340, 48, 150, 28, "Reliability-Based Maintenance",
                  fs=7.0, fill="#eef3fb"))
    for cx, lab in ((120, "Improvement"), (340, "Preventive (PM)"),
                    (560, "Corrective (CM)")):
        o.append(rbox(cx, 115, 124, 26, lab, fs=6.4, fill="#fdf3dc"))

    o.append(_line(340, 62, 340, 88, sw=0.9, color=GREY))
    o.append(_line(120, 88, 560, 88, sw=0.9, color=GREY))
    for cx in (120, 340, 560):
        o.append(_arrow(cx, 88, cx, 101, sw=0.9, color=GREY, head=head))

    left = ((170, "Modifications"), (215, "Retrofits"),
            (260, "Redesign"))
    mid = ((170, "Condition Monitor- statistical, predicted, Trend analysis"),
           (215, "On-condition- self-scheduled, machine-cued, When deficient, As required"),
           (260, "Scheduled - periodic preplanned fixed interval"))
    right = ((170, "Unscheduled Breakdown Emergency"),
             (215, "Scheduled PM results Proactive"))

    for cx, items, bw in ((120, left, 92), (340, mid, 226),
                          (560, right, 116)):
        prev = 128
        for y, lab in items:
            o.append(rbox(cx, y, bw, 24, lab, fs=5.2, fill="#fbfaf7"))
            o.append(_arrow(cx, prev, cx, y - 13, sw=0.9, color=GREY,
                            head=head))
            prev = y + 12

    # Grouping words beneath the corrective branches.
    o.append(_line(560, 227, 560, 306, sw=0.9, color=GREY))
    o.append(_line(545, 306, 575, 306, sw=0.9, color=GREY))
    o.append(_line(545, 306, 545, 320, sw=0.9, color=GREY))
    o.append(_line(575, 306, 575, 320, sw=0.9, color=GREY))
    o.append(T(560, 333, "Unscheduled", 5.6, weight="600"))
    o.append(T(560, 368, "Scheduled", 5.6, weight="600"))

    vi_aria = (
        "Sơ đồ phân nhánh bảo trì hiện đại: gốc Reliability-Based Maintenance "
        "tách thành ba cột Improvement, Preventive (PM) và Corrective (CM). "
        "Improvement gồm Modifications, Retrofits, Redesign; Preventive gồm "
        "Condition Monitor, On-condition và Scheduled; Corrective gồm "
        "Unscheduled Breakdown Emergency và Scheduled PM results Proactive. "
        "Hai nhóm Unscheduled và Scheduled được đặt bên dưới sơ đồ."
    )
    en_aria = (
        "Branch diagram of modern maintenance. The root Reliability-Based "
        "Maintenance splits into three columns: Improvement with Modifications, "
        "Retrofits and Redesign; Preventive (PM) with Condition Monitor- "
        "statistical, predicted, Trend analysis, On-condition- self-scheduled, "
        "machine-cued, When deficient, As required and Scheduled - periodic "
        "preplanned fixed interval; Corrective (CM) with Unscheduled Breakdown "
        "Emergency and Scheduled PM results Proactive. The grouping words "
        "Unscheduled and Scheduled sit below the diagram."
    )
    return _fig(
        svg(680, 400, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 34-3: Các nhánh của bảo trì hiện đại",
        "Figure 34-3: The Branches of Modern Maintenance",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 34-4
@_reg
def fig_f3404():
    """Figure 34-4: Maintenance Sequence When Tech Knows Needed Resources."""
    tag = "f3404"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    # Printed headings.
    o.append(T(30, 28, "1. Know Before You Go", 8.0, anchor="start",
               weight="600"))
    o.append(T(650, 28, "Downtime Line", 8.0, anchor="end", color=GREY,
               weight="600"))

    # The downtime line itself, running left to right.
    o.append(_line(40, 185, 640, 185, sw=1.6))
    o.append(_arrow(618, 185, 650, 185, sw=1.6, head=head))

    top = ((100, "Equipment Fails"), (230, "Failure Recognized"),
           (420, "Technician Arrives at Equipment"),
           (620, "Equipment Returned To Service"))
    bottom = ((95, "Call for Service"), (200, "Technician Dispatched"),
              (305, "Troubleshoot Diagnosis Isolation"),
              (435, "Remove Repair Replace Align Adjust Calibrate"),
              (545, "Test & Restart"),
              (630, "Cleanup WO Closed Available"))

    for cx, lab in top:
        w = 5.6 * 0.56 * len(lab) + 16
        o.append(rbox(cx, 75, w, 26, lab, fs=5.6, fill="#eef3fb"))
        o.append(_arrow(cx, 89, cx, 182, sw=0.9, color=GREY, head=head))
        o.append(_circle(cx, 185, 2.6, "#ffffff", 1.0))

    for cx, lab in bottom:
        w = 4.8 * 0.56 * len(lab) + 16
        o.append(rbox(cx, 135, w, 26, lab, fs=4.8, fill="#fdf3dc"))
        o.append(_arrow(cx, 182, cx, 149, sw=0.9, color=GREY, head=head))
        o.append(_circle(cx, 185, 2.6, "#ffffff", 1.0))

    # Time annotations placed on two rows so none collide.
    for x, lab, size in ((100, "t0", 6.0), (350, "Travel Time", 5.5),
                         (500, "Repair Time", 5.5), (630, "trestore", 6.0)):
        o.append(T(x, 215, lab, size))
    o.append(T(365, 248, "Downtime Line", 5.5, color=GREY))
    o.append(T(560, 248, "Restore Time", 5.5, color=GREY))

    vi_aria = (
        "Đường thời gian bảo trì ngang với tiêu đề 1. Know Before You Go và "
        "Downtime Line. Các mốc Equipment Fails, Failure Recognized, Technician "
        "Arrives at Equipment và Equipment Returned To Service nằm phía trên "
        "đường; Call for Service, Technician Dispatched, Troubleshoot Diagnosis "
        "Isolation, Remove Repair Replace Align Adjust Calibrate, Test " + AMP +
        " Restart "
        "và Cleanup WO Closed Available nằm phía dưới. Các nhãn thời gian gồm "
        "t0, Travel Time, trestore, Downtime Line, Repair Time và Restore Time."
    )
    en_aria = (
        "Horizontal maintenance timeline titled 1. Know Before You Go with a "
        "Downtime Line running left to right. Above the line are Equipment Fails, "
        "Failure Recognized, Technician Arrives at Equipment and Equipment "
        "Returned To Service. Below the line are Call for Service, Technician "
        "Dispatched, Troubleshoot Diagnosis Isolation, Remove Repair Replace "
        "Align Adjust Calibrate, Test " + AMP + " Restart and Cleanup WO Closed "
        "Available. "
        "Time labels are t0, Travel Time, trestore, Downtime Line, Repair Time "
        "and Restore Time."
    )
    return _fig(
        svg(680, 280, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 34-4: Trình tự bảo trì khi kỹ thuật viên biết trước tài nguyên cần có trước khi đi sửa thiết bị",
        "Figure 34-4: Maintenance Sequence When Tech Knows Needed Resources Before Going to Fix Equipment",
        vi_aria, en_aria)
