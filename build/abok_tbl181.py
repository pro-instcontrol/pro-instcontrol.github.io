# -*- coding: utf-8 -*-
"""Alarm Management (ABOK Unit 18) — four bilingual tables.

Transcribed from work/abok_ch18_survey.md (authoritative table data) and
cross-checked against work/abok_ch18_text.txt lines 98-121, 157-160,
191-197, 200 and 234-240.  Codes, numbers, standards and units are kept
verbatim in both languages; descriptive labels and cells are rendered
idiomatically in Vietnamese.  captions follow work/abok_ch18_brief.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402


# ---------------------------------------------------------------- example
HEAD_EX_EN = ["", "Alarm 1", "Alarm 2", "Alarm 3", "Alarm 4"]
HEAD_EX_VI = ["", "Cảnh báo 1", "Cảnh báo 2", "Cảnh báo 3", "Cảnh báo 4"]

ROWS_EX_EN = [
    ["Tag", "LIG502", "LIG502", "PIG502", "PIG502"],
    ["Alarm type", "LL", "HH", "LL", "HH"],
    ["Description", "T502 Level", "T502 Level", "T502 Pressure", "T502 Pressure"],
    ["Units/states", "%", "%", "INWC", "INWC"],
    ["Setting/alarm state", "10", "90", "1", "10"],
    ["Consequence of deviation", "Cavitate pump", "Overflow tank",
     "Air intrusion", "Excess venting"],
    ["Corrective action", "Stop pump", "Close inlet valve",
     "Stop pump", "Close inlet valve"],
    ["Response time", "2 min", "2 min", "10 min", "10 min"],
    ["Consequence category", "Equipment", "Safety", "Safety", "Environmental"],
    ["Basis", "Pump cavitation at 2%", "Tank overflow at 107%",
     "Vacuum breaker setting", "Conservation vent setting"],
    ["Priority", "Low", "Emergency", "High", "High"],
    ["Retention period", "1 year", "5 years", "5 years", "5 years"],
    ["Report requirements", "Pump report", "Safety report",
     "Safety report", "Environmental report"],
    ["Notification requirements", "None", "None", "None",
     "Environmental coordinator"],
]

ROWS_EX_VI = [
    ["Tag", "LIG502", "LIG502", "PIG502", "PIG502"],
    ["Loại cảnh báo", "LL", "HH", "LL", "HH"],
    ["Mô tả", "Mức T502", "Mức T502", "Áp suất T502", "Áp suất T502"],
    ["Đơn vị/trạng thái", "%", "%", "INWC", "INWC"],
    ["Giá trị đặt/trạng thái cảnh báo", "10", "90", "1", "10"],
    ["Hậu quả của sai lệch", "Bơm chạy rỗng", "Tràn bình chứa",
     "Xâm nhập không khí", "Xả quá mức"],
    ["Hành động khắc phục", "Dừng bơm", "Đóng van đầu vào",
     "Dừng bơm", "Đóng van đầu vào"],
    ["Thời gian phản hồi", "2 min", "2 min", "10 min", "10 min"],
    ["Danh mục hậu quả", "Thiết bị", "An toàn", "An toàn", "Môi trường"],
    ["Cơ sở", "Bơm chạy rỗng ở 2%", "Bình chứa tràn ở 107%",
     "Cài đặt van phá chân không", "Cài đặt van thông hơi bảo tồn"],
    ["Mức ưu tiên", "Thấp", "Khẩn cấp", "Cao", "Cao"],
    ["Thời gian lưu trữ", "1 year", "5 years", "5 years", "5 years"],
    ["Yêu cầu báo cáo", "Báo cáo bơm", "Báo cáo an toàn",
     "Báo cáo an toàn", "Báo cáo môi trường"],
    ["Yêu cầu thông báo", "Không", "Không", "Không",
     "Điều phối viên môi trường"],
]

CAP_EX = {
    "vi": "Ví dụ · Các cảnh báo được xác định cho bình chứa mới",
    "en": "Example · Alarms identified for a new tank containing flammable materials",
}


# ---------------------------------------------------------- priority table
HEAD_PF_EN = ["Priority", "Color", "Tone", "Shape"]
HEAD_PF_VI = ["Mức ưu tiên", "Màu sắc", "Âm báo", "Hình dạng"]

ROWS_PF_EN = [
    ["Emergency", "Red", "Tone 1", "Red triangle, point up"],
    ["High", "Yellow", "Tone 2", "Yellow Diamond"],
    ["Low", "Orange", "Tone 3", "Orange triangle, point right"],
]

ROWS_PF_VI = [
    ["Khẩn cấp", "Đỏ", "Tone 1", "Red triangle, point up"],
    ["Cao", "Vàng", "Tone 2", "Yellow Diamond"],
    ["Thấp", "Cam", "Tone 3", "Orange triangle, point right"],
]

CAP_PF = {
    "vi": "Ví dụ · Đặc tính ưu tiên cảnh báo",
    "en": "Example · Alarm priority features",
}


# -------------------------------------------------------------- Table 18-1
HEAD_BM_EN = ["Long term average alarm rate in steady operation", "Acceptability"]
HEAD_BM_VI = ["Tần suất cảnh báo trung bình dài hạn trong vận hành ổn định",
              "Mức chấp nhận được"]

ROWS_BM_EN = [
    ["More than 1 per minute", "Very likely to be unacceptable"],
    ["One per 2 minutes", "Likely to be over-demanding"],
    ["One per 5 minutes", "Manageable"],
    ["Less than one per 10 minutes", "Very likely to be acceptable"],
]

ROWS_BM_VI = [
    ["Hơn 1 lần mỗi phút", "Rất có thể không chấp nhận được"],
    ["Một lần mỗi 2 phút", "Có thể đòi hỏi quá cao"],
    ["Một lần mỗi 5 phút", "Có thể quản lý được"],
    ["Ít hơn một lần mỗi 10 phút", "Rất có thể chấp nhận được"],
]

CAP_BM = {
    "vi": "Bảng 18-1 · Chuẩn đánh giá tần suất cảnh báo trung bình [Ref. 4]",
    "en": "Table 18-1 · Benchmark for Assessing Average Alarm Rates [Ref. 4]",
}


# -------------------------------------------------------------- Table 18-2
HEAD_UP_EN = ["Number of alarms displayed in 10 minutes following a major "
              "plant upset", "Acceptability"]
HEAD_UP_VI = ["Số cảnh báo hiển thị trong 10 minutes sau sự cố lớn của "
              "nhà máy", "Mức chấp nhận được"]

ROWS_UP_EN = [
    ["More than 100", "Definitely excessive and very likely to lead to the "
     "operator abandoning use of the system"],
    ["20-100", "Hard to cope with"],
    ["Under 10", "Should be manageable – but may be difficult if several "
     "of the alarms require a complex operator response"],
]

ROWS_UP_VI = [
    ["Hơn 100", "Quá mức rõ ràng và rất có thể khiến người vận hành bỏ "
     "không sử dụng hệ thống"],
    ["20-100", "Khó xử lý"],
    ["Dưới 10", "Có thể quản lý được – nhưng có thể khó nếu một số cảnh "
     "báo đòi hỏi người vận hành phản hồi phức tạp"],
]

CAP_UP = {
    "vi": "Bảng 18-2 · Hướng dẫn tần suất cảnh báo sau sự cố [Ref. 5]",
    "en": "Table 18-2 · Guidance on Alarm Rate Following an Upset [Ref. 5]",
}


def example_alarms(lang):
    """Unnumbered four-alarm example: 14 row labels x four Alarm columns."""
    vi = lang == "vi"
    return abok_common.table(HEAD_EX_VI if vi else HEAD_EX_EN,
                             ROWS_EX_VI if vi else ROWS_EX_EN,
                             CAP_EX[lang])


def priority_features(lang):
    """Unnumbered Priority / Color / Tone / Shape table: three rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_PF_VI if vi else HEAD_PF_EN,
                             ROWS_PF_VI if vi else ROWS_PF_EN,
                             CAP_PF[lang])


def benchmark(lang):
    """Table 18-1: benchmark for average alarm rates, four rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_BM_VI if vi else HEAD_BM_EN,
                             ROWS_BM_VI if vi else ROWS_BM_EN,
                             CAP_BM[lang])


def upset(lang):
    """Table 18-2: alarm rate guidance after a plant upset, three rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_UP_VI if vi else HEAD_UP_EN,
                             ROWS_UP_VI if vi else ROWS_UP_EN,
                             CAP_UP[lang])
