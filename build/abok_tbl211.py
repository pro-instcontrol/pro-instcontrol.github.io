# -*- coding: utf-8 -*-
"""Electrical installations (ABOK Unit 21) — three bilingual tables.

Transcribed from work/abok_ch21_survey.md (authoritative table data) and
formatted to work/abok_ch21_brief.md. Printed quirks are kept verbatim in both
languages: the `X` marks of Table 21-1, `Data/communications (See note 2)`,
`24 VDC`, `PLC`, `PWM`, the `>5nS` / `<5nS` response strings, the
`Low - Medium` spacing, the lower-case `l` in `600V length`, and every
fraction and missing `in` of Table 21-3. Only descriptive cell text is
translated.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402


# -------------------------------------------------------------- Table 21-1
HEAD_NOISE_EN = ["Cable", "Very Noisy", "Noisy", "Quiet", "Cable Shielded"]
HEAD_NOISE_VI = ["Cáp", "Rất nhiễu", "Nhiễu", "Yên tĩnh", "Cáp được che chắn"]

# Columns 2-5 are shared verbatim by both languages. The four trailing cells
# of each row are transcribed cell-for-cell from the survey table.
_NOISE_MARKS = [
    ["", "X", "", "X"],
    ["X", "", "", ""],
    ["", "X", "", "X"],
    ["X", "", "", ""],
    ["X", "", "", ""],
    ["", "X", "", ""],
    ["", "X", "", ""],
    ["", "", "X", ""],
    ["", "X", "", ""],
    ["", "X", "", ""],
    ["", "X", "", ""],
    ["X", "", "", ""],
    ["", "X", "", ""],
    ["", "X", "", ""],
    ["", "X", "", ""],
    ["", "X", "", ""],
    ["", "X", "", "X"],
    ["", "X", "", "X"],
    ["", "X", "", ""],
    ["", "X", "", ""],
    ["", "X", "", ""],
    ["", "", "X", "X"],
    ["", "", "X", "X"],
    ["", "", "X", "X"],
    ["", "", "X", "X"],
    ["", "", "X", "X"],
    ["", "", "X", "X"],
]

_CABLE_EN = [
    "Three phase between drive and filter (shielded)",
    "Three phase between drive and filter (unshielded)",
    "PWM drive/inverter – motor power (shielded)",
    "PWM drive/inverter – motor power (unshielded)",
    "External dump resistor (unshielded)",
    "External dump resistor module (metal-clad) – bus connections",
    "External dump resistor module (metal-clad) – fan connections",
    "Motor feedback",
    "Three-phase supply power",
    "Single-phase supply power",
    "Hydraulic/pneumatic solenoids (suppressed)",
    "AC motor contactors",
    "Solid-state relay output (zero crossing)",
    "PLC digital I/O",
    "Dedicated drive inputs (except registration)",
    "Limit switches",
    "Pushbuttons",
    "Proximity switches (except registration)",
    "Photo electric cell",
    "24 VDC relay contact (suppressed)",
    "Transformer indicator lamp",
    "Encoder buffer board",
    "Data/communications (See note 2)",
    "Encoder",
    "High-speed registration",
    "PLC analog I/O",
    "PLC high-speed counter input",
]

_CABLE_VI = [
    "Ba pha giữa drive và bộ lọc (che chắn)",
    "Ba pha giữa drive và bộ lọc (không che chắn)",
    "PWM drive/inverter – nguồn động cơ (che chắn)",
    "PWM drive/inverter – nguồn động cơ (không che chắn)",
    "Điện trở xả ngoài (không che chắn)",
    "Mô-đun điện trở xả ngoài (bọc kim loại) – kết nối bus",
    "Mô-đun điện trở xả ngoài (bọc kim loại) – kết nối quạt",
    "Phản hồi động cơ",
    "Nguồn cấp ba pha",
    "Nguồn cấp một pha",
    "Van điện từ thủy lực/khí nén (đã triệt nhiễu)",
    "Công tắc tơ động cơ AC",
    "Đầu ra rơ-le thể rắn (zero crossing)",
    "PLC digital I/O",
    "Đầu vào drive chuyên dụng (ngoại trừ registration)",
    "Công tắc hành trình",
    "Nút nhấn",
    "Công tắc tiệm cận (ngoại trừ registration)",
    "Tế bào quang điện",
    "Tiếp điểm rơ-le 24 VDC (đã triệt nhiễu)",
    "Đèn báo biến áp",
    "Bo mạch đệm encoder",
    "Data/communications (See note 2)",
    "Encoder",
    "Registration tốc độ cao",
    "PLC analog I/O",
    "Đầu vào bộ đếm tốc độ cao PLC",
]


def _noise_rows(labels):
    """Pair a Cable-label column with the printed X placements."""
    return [[label] + list(marks) for label, marks in zip(labels, _NOISE_MARKS)]


CAP_NOISE = {
    "vi": "Bảng 21-1 · Nguồn nhiễu",
    "en": "Table 21-1 · Noise Sources",
}


# -------------------------------------------------------------- Table 21-2
HEAD_TVSS_EN = ["Type", "Capacity", "Response Time"]
HEAD_TVSS_VI = ["Loại", "Khả năng", "Thời gian đáp ứng"]

ROWS_TVSS_EN = [
    ["Gas Tube", "High", ">5nS"],
    ["Solid State", "Low - Medium", "&lt;5nS"],
    ["MOV", "Medium", "&lt;5nS"],
]

ROWS_TVSS_VI = [
    ["Ống khí", "Cao", ">5nS"],
    ["Thể rắn", "Thấp - Trung bình", "&lt;5nS"],
    ["MOV", "Trung bình", "&lt;5nS"],
]

CAP_TVSS = {
    "vi": "Bảng 21-2 · Khả năng chung của TVSS",
    "en": "Table 21-2 · General Capacities of TVSS",
}


# -------------------------------------------------------------- Table 21-3
HEAD_FUSE_EN = ["Amperage", "250V Length", "600V length"]
HEAD_FUSE_VI = ["Cường độ dòng", "Chiều dài 250V", "Chiều dài 600V"]

# Measurements only: identical in both languages, with printed en-dash ranges,
# fraction spacing and the missing `in` on the last column of rows 2-6.
ROWS_FUSE = [
    ["0.1 – 30", "2 in", "5 in"],
    ["35 – 60", "3 in", "5.5"],
    ["70 – 100", "5 7/8 in", "7 7/8"],
    ["110 – 200", "7 1/8 in", "9 5/8"],
    ["225 – 400", "8 5/8 in", "11 5/8"],
    ["450 – 600", "10 3/8 in", "13 3/8"],
]

CAP_FUSE = {
    "vi": "Bảng 21-3 · Chiều dài từ chối của cầu chì",
    "en": "Table 21-3 · Rejection Lengths of Fuses",
}


def noise_sources(lang):
    """Table 21-1: noise sources, 27 data rows and five columns."""
    vi = lang == "vi"
    return abok_common.table(HEAD_NOISE_VI if vi else HEAD_NOISE_EN,
                             _noise_rows(_CABLE_VI if vi else _CABLE_EN),
                             CAP_NOISE[lang])


def tvss_capacities(lang):
    """Table 21-2: general capacities of TVSS, three data rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_TVSS_VI if vi else HEAD_TVSS_EN,
                             ROWS_TVSS_VI if vi else ROWS_TVSS_EN,
                             CAP_TVSS[lang])


def fuse_rejection_lengths(lang):
    """Table 21-3: rejection lengths of fuses, six data rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_FUSE_VI if vi else HEAD_FUSE_EN,
                             ROWS_FUSE,
                             CAP_FUSE[lang])
