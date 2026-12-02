# -*- coding: utf-8 -*-
"""ABOK Unit 34 (Maintenance, Long-Term Support and System Management) - Table 34-1.

Transcribed from `work/abok_ch34_text.txt` lines 357-380 and verified
against `work/abok_ch34_survey.md`. The table has no printed column
header, so HTML uses one header cell, `Typical Equipment Data Elements`.
The 21 data rows are kept in printed order; Vietnamese rows translate the
descriptions while retaining OEM, PM, (s), (latest plus history) and the
product/family/group/class slash grouping.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402

HEAD_EN = ["Typical Equipment Data Elements"]
HEAD_VI = ["Các phần tử dữ liệu thiết bị điển hình"]

ROWS_EN = [
    ["Equipment Identification number"],
    ["Equipment name"],
    ["Equipment product/family/group/class"],
    ["Supplier(s)"],
    ["OEM and supplier model numbers"],
    ["Geographic location"],
    ["System process location"],
    ["Criticality"],
    ["Responsible user"],
    ["Installation date"],
    ["Warranty end date"],
    ["Original comprehensive cost"],
    ["Current value"],
    ["Safety precautions"],
    ["Use per day"],
    ["Use meter reading (latest plus history)"],
    ["Calibration history and due dates"],
    ["PM interval(s)"],
    ["Last PM date and meter"],
    ["Next PM due date and meter"],
    ["PM average time, personnel, and parts"],
]

ROWS_VI = [
    ["Số nhận dạng thiết bị"],
    ["Tên thiết bị"],
    ["Sản phẩm/dòng sản phẩm/nhóm/phân loại thiết bị"],
    ["Nhà cung cấp(s)"],
    ["Số model của OEM và nhà cung cấp"],
    ["Vị trí địa lý"],
    ["Vị trí trong quy trình hệ thống"],
    ["Mức độ quan trọng"],
    ["Người dùng chịu trách nhiệm"],
    ["Ngày lắp đặt"],
    ["Ngày hết hạn bảo hành"],
    ["Chi phí toàn diện ban đầu"],
    ["Giá trị hiện tại"],
    ["Các biện pháp phòng ngừa an toàn"],
    ["Mức sử dụng mỗi ngày"],
    ["Số đọc đồng hồ sử dụng (latest plus history)"],
    ["Lịch sử hiệu chuẩn và các ngày đến hạn"],
    ["Khoảng cách PM(s)"],
    ["Ngày và số đọc đồng hồ của PM lần trước"],
    ["Ngày đến hạn và số đọc đồng hồ của PM tiếp theo"],
    ["Thời gian trung bình, nhân sự và linh kiện của PM"],
]

CAP = {
    "vi": "Bảng 34-1: Các phần tử dữ liệu thiết bị điển hình",
    "en": "Table 34-1: Typical Equipment Data Elements",
}


def equipment_data(lang):
    """Table 34-1: one header cell and 21 typical equipment data elements."""
    vi = lang == "vi"
    return abok_common.table(HEAD_VI if vi else HEAD_EN,
                             ROWS_VI if vi else ROWS_EN,
                             CAP[lang])
