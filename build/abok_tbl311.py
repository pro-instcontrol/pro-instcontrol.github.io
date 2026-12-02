# -*- coding: utf-8 -*-
"""ABOK Unit 31 (Operator Training) - Table 31-1.

Transcribed from `work/abok_ch31_brief.md`, verified against the page
render `work/abok_p380.png`. The printed caption, credit, en-dash Startup
labels, hyphenated Shutdown labels and the space before each percent
sign are preserved.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402

HEAD_EN = ["Operating Mode", "None", "OJT", "CBT", "Scheduled CR",
           "Operating Manual"]
HEAD_VI = ["Chế độ vận hành", "Không", "OJT", "CBT", "CR theo lịch",
           "Sổ tay vận hành"]

ROWS_EN = [
    ["Normal Operation", "0.0 %", "82.1 %", "35.7 %", "28.6 %", "50.0 %"],
    ["Startup – Existing Process", "0.0 %", "53.6 %", "25.0 %", "25.0 %",
     "57.1 %"],
    ["Startup – New Process", "3.6 %", "50.0 %", "32.1 %", "67.9 %",
     "60.7 %"],
    ["Shutdown - Normal", "10.7 %", "57.1 %", "35.7 %", "14.3 %", "50.0 %"],
    ["Shutdown - Emergency", "10.7 %", "57.1 %", "32.1 %", "25.0 %",
     "50.0 %"],
    ["Product Transitions", "10.7 %", "60.7 %", "21.4 %", "21.4 %",
     "39.3 %"],
    ["Abnormal Conditions", "7.1 %", "57.1 %", "39.3 %", "25.0 %",
     "35.7 %"],
]

ROWS_VI = [
    ["Vận hành bình thường", "0.0 %", "82.1 %", "35.7 %", "28.6 %", "50.0 %"],
    ["Khởi động – Quá trình hiện có", "0.0 %", "53.6 %", "25.0 %", "25.0 %",
     "57.1 %"],
    ["Khởi động – Quá trình mới", "3.6 %", "50.0 %", "32.1 %", "67.9 %",
     "60.7 %"],
    ["Dừng máy - Bình thường", "10.7 %", "57.1 %", "35.7 %", "14.3 %",
     "50.0 %"],
    ["Dừng máy - Khẩn cấp", "10.7 %", "57.1 %", "32.1 %", "25.0 %",
     "50.0 %"],
    ["Chuyển đổi sản phẩm", "10.7 %", "60.7 %", "21.4 %", "21.4 %",
     "39.3 %"],
    ["Điều kiện bất thường", "7.1 %", "57.1 %", "39.3 %", "25.0 %",
     "35.7 %"],
]

CAP = {
    "vi": ("Bảng 31-1: (Trích từ ARC Insight # 2005 –21MPH, April 28, "
           "2005—Reprinted with Permission. Courtesy: ARC Advisory Group)"),
    "en": ("Table 31-1: (Reproduced from ARC Insight # 2005 –21MPH, "
           "April 28, 2005—Reprinted with Permission. Courtesy: ARC "
           "Advisory Group)"),
}


def training_methods(lang):
    """Table 31-1: seven printed operating modes plus the header."""
    vi = lang == "vi"
    return abok_common.table(HEAD_VI if vi else HEAD_EN,
                             ROWS_VI if vi else ROWS_EN,
                             CAP[lang])
