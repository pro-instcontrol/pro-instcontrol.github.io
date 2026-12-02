# -*- coding: utf-8 -*-
"""Process safety (ABOK Unit 20) — two bilingual tables.

Transcribed from work/abok_ch20_survey.md (authoritative table data) and
formatted to work/abok_ch20_brief.md. Printed codes and values are kept
verbatim in both languages: the SIL numbers, the leading-zero-less PFD
decimals, the mixed hyphen/en-dash ranges, `PLCs`, `1-PFD`, `1/PFD`, the
quoted words `“dumb”` and `“smart”`, and the `e.g., partial stroking valves`
entries. Only descriptive cells are translated. The ten printed notes that
follow Table 20-2 are handled in prose, not here.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402


# -------------------------------------------------------------- Table 20-1
HEAD_SIL_EN = [
    "Safety Integrity Level (SIL)",
    "Probability of Failure on Demand (PFD)",
    "Safety Availability (1-PFD)",
    "Risk Reduction Factor (1/PFD)",
]

HEAD_SIL_VI = [
    "Mức toàn vẹn an toàn (SIL)",
    "Xác suất hỏng khi có yêu cầu (PFD)",
    "Khả năng sẵn có an toàn (1-PFD)",
    "Hệ số giảm rủi ro (1/PFD)",
]

# Numeric/code-only cells: identical in both languages. The leading-zero-less
# decimals and the mixed hyphen/en-dash forms are reproduced as printed.
ROWS_SIL = [
    ["4", ".0001 - .00001", "99.99 – 99.999%", "10,000 – 100,000"],
    ["3", ".001 - .0001", "99.9 - 99.99%", "1,000 - 10,000"],
    ["2", ".01 - .001", "99 - 99.9%", "100 - 1,000"],
    ["1", ".1 - .01", "90 - 99%", "10 - 100"],
]

CAP_SIL = {
    "vi": "Bảng 20-1 · Mức toàn vẹn an toàn và hiệu năng hệ thống an toàn "
          "yêu cầu cho hệ thống chế độ yêu cầu thấp",
    "en": "Table 20-1 · Safety Integrity Levels and Required Safety System "
          "Performance for Low Demand Mode Systems",
}


# -------------------------------------------------------------- Table 20-2
HEAD_REC_EN = ["SIL", "Sensors", "Logic", "Final Elements"]
HEAD_REC_VI = ["SIL", "Cảm biến", "Lô-gic", "Phần tử cuối"]

ROWS_REC_EN = [
    ["1",
     "Simplex switches or transmitters",
     "Relays<br>Solid state systems<br>General purpose PLCs",
     "Simplex “dumb”"],
    ["2",
     "Redundant switches/transmitters<br>Transmitters with comparison"
     "<br>Simplex safety transmitters",
     "Relays<br>Fail-safe or fully tested solid state systems"
     "<br>Certified safety PLCs",
     "Redundant “dumb”<br>Simplex “smart” (e.g., partial stroking valves)"],
    ["3",
     "Redundant transmitters",
     "Relays<br>Fail-safe or fully tested solid state systems"
     "<br>Certified redundant safety PLCs",
     "Redundant “smart” (e.g., partial stroking valves)"],
]

ROWS_REC_VI = [
    ["1",
     "Công tắc hoặc bộ phát tín hiệu đơn",
     "Rơ-le<br>Hệ thống thể rắn<br>PLCs đa năng",
     "Đơn “dumb”"],
    ["2",
     "Công tắc/bộ phát tín hiệu dự phòng<br>Bộ phát tín hiệu có so sánh"
     "<br>Bộ phát tín hiệu an toàn đơn",
     "Rơ-le<br>Hệ thống thể rắn an toàn khi hỏng hoặc được thử nghiệm đầy đủ"
     "<br>PLCs an toàn được chứng nhận",
     "Dự phòng “dumb”<br>Đơn “smart” (ví dụ, van dịch chuyển một phần)"],
    ["3",
     "Bộ phát tín hiệu dự phòng",
     "Rơ-le<br>Hệ thống thể rắn an toàn khi hỏng hoặc được thử nghiệm đầy đủ"
     "<br>PLCs an toàn dự phòng được chứng nhận",
     "Dự phòng “smart” (ví dụ, van dịch chuyển một phần)"],
]

CAP_REC = {
    "vi": "Bảng 20-2 · Khuyến nghị hệ thống chung (xem các ghi chú kèm theo)",
    "en": "Table 20-2 · General System Recommendations (see accompanying notes)",
}


def sil(lang):
    """Table 20-1: safety integrity levels, four data rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_SIL_VI if vi else HEAD_SIL_EN,
                             ROWS_SIL,
                             CAP_SIL[lang])


def recommendations(lang):
    """Table 20-2: general system recommendations, three data rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_REC_VI if vi else HEAD_REC_EN,
                             ROWS_REC_VI if vi else ROWS_REC_EN,
                             CAP_REC[lang])
