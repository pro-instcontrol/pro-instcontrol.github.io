# -*- coding: utf-8 -*-
"""ABOK Unit 32 (Checkout, System Testing, and Startup) - Table 32-1.

Transcribed from `work/abok_ch32_brief.md`, verified against the page
renders `work/abok_p388.png` and `work/abok_p389.png`. The eight printed
columns, 27 tag rows, `w/` cross-references, `N/A (unless alarmed)` cell,
`B, F` spacing and lower-case `valve` in `Compressed Air Relief valve`
are preserved. Vietnamese rows translate descriptions and headings while
leaving tags, procedure IDs and cross-reference codes unchanged.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402

HEAD_EN = [
    "Tag#", "Description", "RV (Yes/No)", "IV (Yes/No)",
    "Loop Check (Proc#)", "Cal (Proc#)", "Vendor, Bench, Field",
    "Loop Tuning (Yes/No)",
]
HEAD_VI = [
    "Tag#", "Mô tả", "RV (Có/Không)", "IV (Có/Không)",
    "Kiểm tra loop (Proc#)", "Hiệu chuẩn (Proc#)",
    "Nhà cung cấp, trên bàn, hiện trường", "Chỉnh loop (Có/Không)",
]

ROWS_EN = [
    ["AIT-1002", "Tank 1000 Conductivity Transmitter", "Y", "Y", "AI",
     "CAL-08", "F", "N"],
    ["AIC-3453", "Purified Water RO unit pH Controller", "Y", "Y", "AI",
     "CAL-07", "F", "Y"],
    ["AY-3453", "Purified Water RO unit pH Control I/P", "Y", "Y", "AO",
     "CAL-02", "F", "w/AIC"],
    ["FT-2505", "FRX 2500 Oxygen Flow Transmitter", "Y", "Y", "AI",
     "Vendor", "V", "N"],
    ["HS-4800", "BRZ-4800 Agitator Hand-Off-Auto Switch", "N", "N", "DI",
     "N/A", "N/A", "N"],
    ["LIT-4001", "WFI Tank Level Transmitter", "Y", "Y", "AI",
     "CAL-05", "B, F", "Y"],
    ["LY-4001", "WFI Tank Level Control I/P", "Y", "Y", "AO",
     "CAL-02", "F", "w/LIT"],
    ["LCV-4001", "WFI Tank Level Control Valve", "N", "Y", "w/LY",
     "w/LY", "w/LY", "w/LY"],
    ["MIT-5108", "Tablet Coater Dew point Indicator/Transmitter", "Y", "Y",
     "AI", "CAL-12", "F", "Y"],
    ["MY-5108", "Tablet Coater DP Control Damper Actuator", "N", "Y", "AO",
     "CAL-18", "F", "w/MIT"],
    ["PI-1004", "Tank 1000 Pressure Gauge", "Y", "Y", "N/A",
     "CAL-04", "B, F", "N"],
    ["PIT-1007", "Tank 1000 Return Loop Pressure Transmitter", "Y", "Y",
     "AI", "CAL-03", "B, F", "Y"],
    ["PY-1007", "Tank 1000 Return Loop Pressure Control I/P", "Y", "Y",
     "AO", "CAL-02", "F", "w/PIT"],
    ["PCV-1007", "Tank 1000 Return Loop Pressure Control Valve", "N", "Y",
     "w/PY", "w/PY", "w/PY", "w/PIT"],
    ["PSE-1010", "Tank 1000 Rupture Disk", "N", "Y", "N/A (unless alarmed)",
     "N/A", "N/A", "N"],
    ["PSV-8111", "Compressed Air Relief valve", "N", "Y", "N/A",
     "Vendor", "V", "N"],
    ["SIC-4809", "BRX-4800 Agitator Speed", "Y", "Y", "AI",
     "CAL-20", "F", "N"],
    ["SV-3080", "Clean Steam to Bioreactor Suite Control Valve Solenoid",
     "N", "Y", "DO", "N/A", "N/A", "N"],
    ["TE-4003", "WFI Tank Temperature RTD", "Y", "Y", "w/TT",
     "w/TT", "w/TT", "w/TRC"],
    ["TT-4003", "WFI Tank Temperature Transmitter", "Y", "Y", "AI",
     "CAL-01", "B, F", "w/TRC"],
    ["TRC-4003", "WFI Tank Temperature Recorder Controller", "Y", "Y",
     "w/TT", "CAL-10", "B, F", "Y"],
    ["TY-4003", "WFI Tank Temperature Control I/P", "Y", "Y", "AO",
     "CAL-02", "F", "w/TRC"],
    ["TCV-4003", "WFI Tank Temperature Control Valve", "N", "Y", "w/TY",
     "w/TY", "w/TY", "w/TRC"],
    ["WIT-200", "Weigh/Dispense Weight Transmitter", "Y", "Y", "AI",
     "CAL-14", "F", "N"],
    ["XV-3080", "Clean Steam to Bioreactor Suite Control Valve", "N", "Y",
     "w/SV", "N/A", "N/A", "N"],
    ["ZSO-3080", "Cln Stm to Brx Suite Control Vlv Open Limit Switch",
     "N", "N", "DI", "N/A", "N/A", "N"],
    ["ZSC-3080", "Cln Stm to Brx Suite Control Vlv Closed Limit Switch",
     "N", "N", "DI", "N/A", "N/A", "N"],
]

ROWS_VI = [
    ["AIT-1002", "Bộ phát độ dẫn Bình 1000", "Y", "Y", "AI",
     "CAL-08", "F", "N"],
    ["AIC-3453", "Bộ điều khiển pH thiết bị RO nước tinh khiết", "Y", "Y",
     "AI", "CAL-07", "F", "Y"],
    ["AY-3453", "Bộ chuyển đổi I/P điều khiển pH thiết bị RO nước tinh khiết",
     "Y", "Y", "AO", "CAL-02", "F", "w/AIC"],
    ["FT-2505", "Bộ phát lưu lượng oxy FRX 2500", "Y", "Y", "AI",
     "Vendor", "V", "N"],
    ["HS-4800", "Công tắc Tay-Tắt-Tự động máy khuấy BRZ-4800", "N", "N",
     "DI", "N/A", "N/A", "N"],
    ["LIT-4001", "Bộ phát mức bình WFI", "Y", "Y", "AI",
     "CAL-05", "B, F", "Y"],
    ["LY-4001", "Bộ chuyển đổi I/P điều khiển mức bình WFI", "Y", "Y",
     "AO", "CAL-02", "F", "w/LIT"],
    ["LCV-4001", "Van điều khiển mức bình WFI", "N", "Y", "w/LY",
     "w/LY", "w/LY", "w/LY"],
    ["MIT-5108", "Chỉ thị/bộ phát điểm sương máy phủ viên", "Y", "Y",
     "AI", "CAL-12", "F", "Y"],
    ["MY-5108", "Bộ truyền động cản khí điều khiển DP máy phủ viên", "N",
     "Y", "AO", "CAL-18", "F", "w/MIT"],
    ["PI-1004", "Đồng hồ áp suất Bình 1000", "Y", "Y", "N/A",
     "CAL-04", "B, F", "N"],
    ["PIT-1007", "Bộ phát áp suất vòng hồi lưu Bình 1000", "Y", "Y",
     "AI", "CAL-03", "B, F", "Y"],
    ["PY-1007", "Bộ chuyển đổi I/P điều khiển áp suất vòng hồi lưu Bình 1000",
     "Y", "Y", "AO", "CAL-02", "F", "w/PIT"],
    ["PCV-1007", "Van điều khiển áp suất vòng hồi lưu Bình 1000", "N", "Y",
     "w/PY", "w/PY", "w/PY", "w/PIT"],
    ["PSE-1010", "Đĩa vỡ Bình 1000", "N", "Y", "N/A (unless alarmed)",
     "N/A", "N/A", "N"],
    ["PSV-8111", "Van xả áp khí nén", "N", "Y", "N/A",
     "Vendor", "V", "N"],
    ["SIC-4809", "Tốc độ máy khuấy BRX-4800", "Y", "Y", "AI",
     "CAL-20", "F", "N"],
    ["SV-3080", "Solenoid van điều khiển hơi sạch tới khu vực bioreactor",
     "N", "Y", "DO", "N/A", "N/A", "N"],
    ["TE-4003", "RTD nhiệt độ bình WFI", "Y", "Y", "w/TT",
     "w/TT", "w/TT", "w/TRC"],
    ["TT-4003", "Bộ phát nhiệt độ bình WFI", "Y", "Y", "AI",
     "CAL-01", "B, F", "w/TRC"],
    ["TRC-4003", "Bộ điều khiển ghi nhiệt độ bình WFI", "Y", "Y",
     "w/TT", "CAL-10", "B, F", "Y"],
    ["TY-4003", "Bộ chuyển đổi I/P điều khiển nhiệt độ bình WFI", "Y", "Y",
     "AO", "CAL-02", "F", "w/TRC"],
    ["TCV-4003", "Van điều khiển nhiệt độ bình WFI", "N", "Y", "w/TY",
     "w/TY", "w/TY", "w/TRC"],
    ["WIT-200", "Bộ phát trọng lượng cân/định lượng", "Y", "Y", "AI",
     "CAL-14", "F", "N"],
    ["XV-3080", "Van điều khiển hơi sạch tới khu vực bioreactor", "N", "Y",
     "w/SV", "N/A", "N/A", "N"],
    ["ZSO-3080", "Công tắc giới hạn mở van điều khiển Cln Stm tới Brx Suite",
     "N", "N", "DI", "N/A", "N/A", "N"],
    ["ZSC-3080", "Công tắc giới hạn đóng van điều khiển Cln Stm tới Brx Suite",
     "N", "N", "DI", "N/A", "N/A", "N"],
]

CAP = {
    "vi": "Bảng 32-1: Ma trận thử nghiệm kiểm định dụng cụ ví dụ",
    "en": "Table 32-1: Example Instrument Commissioning Test Matrix",
}


def commissioning_matrix(lang):
    """Table 32-1: eight columns and 27 tag rows across two printed pages."""
    vi = lang == "vi"
    return abok_common.table(HEAD_VI if vi else HEAD_EN,
                             ROWS_VI if vi else ROWS_EN,
                             CAP[lang])
