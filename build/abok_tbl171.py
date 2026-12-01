# -*- coding: utf-8 -*-
"""Table 17-1 — Example Points List for a Basic DDC Air Handling System.

Transcribed from work/abok_ch17_text.txt lines 110-162 (OCR of the printed
table), cross-checked against work/abok_ch17_survey.md. 49 printed data rows
plus a Total row, 12 flattened columns.

Flattened column order:
    Graphic Logic Location, Point Description, System, Point, Point Type,
    DO, DI, AO, AI, Virtual Point, Notes See Page # Comments, Note #.

The printed first row ("Project Number: Project Name:") is carried in the
captions; the 49 point rows and the Total row are kept intact.  Mnemonics,
point types, hardware flags, comments and note numbers are retained verbatim
in both languages; only the point descriptions are translated.  Hardware flags
follow the survey explicitly (DO 1.1/2.1/5.4/6.1, DI 9.1, AO 1.7/2.5/3.1/
4.1/5.1, AI 7.1/8.1/10.6/11.1/12.1); all other flagged rows are Virtual
Point = 1 (34 in total).
"""

HEAD_EN = [
    "Graphic Logic Location",
    "Point Description",
    "System",
    "Point",
    "Point Type",
    "DO",
    "DI",
    "AO",
    "AI",
    "Virtual Point",
    "Notes See Page # Comments",
    "Note #",
]

HEAD_VI = [
    "Vị trí Logic Đồ họa",
    "Mô tả Điểm",
    "Hệ thống",
    "Điểm",
    "Loại Điểm",
    "DO",
    "DI",
    "AO",
    "AI",
    "Điểm Ảo",
    "Ghi chú Xem Trang # Nhận xét",
    "Ghi chú #",
]

# Each row: [location, description, system, point, point_type,
#            DO, DI, AO, AI, virtual, comments, note#]
ROWS_EN = [
    ["1.1", "Supply Fan Start/Stop", "", "SF", "CR1", "1", "", "", "", "", "", ""],
    ["1.2", "Supply Fan Status", "", "SF_S", "V", "", "", "", "", "1", "", ""],
    ["1.3", "Supply Fan Program", "", "SF_PG", "PG", "", "", "", "", "1", "", ""],
    ["1.4", "Supply Fan Trendlog", "", "SF_TL", "TL", "", "", "", "", "1", "SF,SF_ASD,SAT,SAP", ""],
    ["1.5", "Supply Fan Run Hours", "", "SF_TZ", "TZ", "", "", "", "", "1", "", ""],
    ["1.6", "Weekly Schedule", "", "WS", "WS", "", "", "", "", "1", "", ""],
    ["1.7", "Supply Fan ASD", "", "SF_ASD", "DDC", "", "", "1", "", "", "", ""],
    ["2.1", "Return Fan Start/Stop", "", "RF", "CR1", "1", "", "", "", "", "", ""],
    ["2.2", "Return Fan Program", "", "RF_PG", "PG", "", "", "", "", "1", "", ""],
    ["2.3", "Return Fan Trendlog", "", "RF_TL", "TL", "", "", "", "", "1", "RF,RAT,BSP,ASD", ""],
    ["2.5", "Return Fan ASD", "", "RF_ASD", "DDC", "", "", "1", "", "", "", ""],
    ["3.1", "Mixed Air Damper", "", "MAD", "DA2", "", "", "1", "", "", "", ""],
    ["", "Mixed Air Damper Controller", "", "MAD_CO", "CO", "", "", "", "", "1", "use SAT:SAT_SP", ""],
    ["", "Mixed Air Damper Minimum", "", "MAD_MIN", "V", "", "", "", "", "1", "", ""],
    ["", "Mixed Air Damper Ramp", "", "RAMP", "V", "", "", "", "", "1", "", ""],
    ["3.2", "Mixed Air Program", "", "MAD_PG", "PG", "", "", "", "", "1", "", ""],
    ["3.3", "Mixed Air Trendlog", "", "MAD_TL", "TL", "", "", "", "", "1", "SF_S,FRZ,MAD,MAT", ""],
    ["", "Cooling Mode", "", "CLG_MODE", "V", "", "", "", "", "1", "", ""],
    ["4.1", "Cooling Coil Valve", "", "CCV", "CV3", "", "", "1", "", "", "", ""],
    ["", "Cooling Coil Controller", "", "CCV_CO", "CO", "", "", "", "", "1", "use SAT:SAT_SP", ""],
    ["4.2", "Cooling Coil Trendlog", "", "CLG_TL", "TL", "", "", "", "", "1", "CCV,SAT_SP,SAT,EC", ""],
    ["4.3", "Cooling Coil Program", "", "CCV_PG", "PG", "", "", "", "", "1", "", ""],
    ["", "Heating Mode", "", "HTG_MODE", "V", "", "", "", "", "1", "", ""],
    ["5.1", "Heating Coil Valve", "", "HCV", "CV3", "", "", "1", "", "", "", ""],
    ["", "Heating Coil Controller", "", "HCV_CO", "CO", "", "", "", "", "1", "use SAT:SP = 12", ""],
    ["5.2", "Heating Program", "", "HTG_PG", "PG", "", "", "", "", "1", "", ""],
    ["5.3", "Heating Coil Valve Trendlog", "", "HCV_TL", "TL", "", "", "", "", "1", "HCV,SAT_SP,SAT,HCP", ""],
    ["5.4", "Heating Coil Pump", "", "HCP", "CR1", "1", "", "", "", "", "", ""],
    ["5.5", "Heating Coil Pump Run Hours", "", "HCP_TZ", "TZ", "", "", "", "", "1", "", ""],
    ["6.1", "Evaporative Cooling", "", "EC", "CR1", "1", "", "", "", "", "", ""],
    ["6.2", "Evaporative Cooling Program", "", "EC_PG", "PG", "", "", "", "", "1", "", ""],
    ["6.3", "Evaporative Cooling Run Hours", "", "EC_TZ", "TZ", "", "", "", "", "1", "", ""],
    ["7.1", "Return Air Temperature", "", "RAT", "DTS2", "", "", "", "1", "", "", ""],
    ["8.1", "Mixed Air Temperature", "", "MAT", "DTS1", "", "", "", "1", "", "", ""],
    ["9.1", "Freeze Control", "", "FRZ", "FRZ", "", "1", "", "", "", "", ""],
    ["10.1", "Room Temperature Minimum", "", "RT_MIN", "V", "", "", "", "", "1", "", ""],
    ["10.2", "Room Temperature Average", "", "RT_AVG", "V", "", "", "", "", "1", "", ""],
    ["10.3", "Room Temperature Maximum", "", "RT_MAX", "V", "", "", "", "", "1", "", ""],
    ["10.4", "Room Temperature Setpoint", "", "RT_SP", "V", "", "", "", "", "1", "", ""],
    ["10.5", "Room Temperature Trendlog", "", "RT_TL", "TL", "", "", "", "", "1", "SAT,MIN,AVG,MAX", ""],
    ["10.6", "Building Pressure", "", "BSP", "DPS", "", "", "", "1", "", "", ""],
    ["10.7", "Building Pressure Setpoint", "", "BSP_SP", "V", "", "", "", "", "1", "", ""],
    ["11.1", "Supply Air Temperature", "", "SAT", "DTS2", "", "", "", "1", "", "", ""],
    ["11.2", "Supply Air Temp Setpoint", "", "SAT_SP", "V", "", "", "", "", "1", "", ""],
    ["11.3", "Supply Air Temp Program", "", "SAT_PG", "PG", "", "", "", "", "1", "", ""],
    ["12.1", "Supply Air Pressure", "", "SAP", "DPS", "", "", "", "1", "", "", ""],
    ["12.2", "Supply Air Pressure Setpoint", "", "SAP_SP", "V", "", "", "", "", "1", "", ""],
    ["12.3", "Supply Air Pressure Program", "", "SAP_PG", "PG", "", "", "", "", "1", "", ""],
    ["", "Supply Air Pressure Controller", "", "SAP_CO", "CO", "", "", "", "", "1", "use SAP:SAP_SP", ""],
    ["Total", "", "", "", "", "4", "1", "5", "5", "34", "", ""],
]

ROWS_VI = [
    ["1.1", "Khởi động/Dừng quạt cấp gió", "", "SF", "CR1", "1", "", "", "", "", "", ""],
    ["1.2", "Trạng thái quạt cấp gió", "", "SF_S", "V", "", "", "", "", "1", "", ""],
    ["1.3", "Chương trình quạt cấp gió", "", "SF_PG", "PG", "", "", "", "", "1", "", ""],
    ["1.4", "Nhật ký xu hướng quạt cấp gió", "", "SF_TL", "TL", "", "", "", "", "1", "SF,SF_ASD,SAT,SAP", ""],
    ["1.5", "Số giờ chạy quạt cấp gió", "", "SF_TZ", "TZ", "", "", "", "", "1", "", ""],
    ["1.6", "Lịch trình hàng tuần", "", "WS", "WS", "", "", "", "", "1", "", ""],
    ["1.7", "ASD quạt cấp gió", "", "SF_ASD", "DDC", "", "", "1", "", "", "", ""],
    ["2.1", "Khởi động/Dừng quạt hồi", "", "RF", "CR1", "1", "", "", "", "", "", ""],
    ["2.2", "Chương trình quạt hồi", "", "RF_PG", "PG", "", "", "", "", "1", "", ""],
    ["2.3", "Nhật ký xu hướng quạt hồi", "", "RF_TL", "TL", "", "", "", "", "1", "RF,RAT,BSP,ASD", ""],
    ["2.5", "ASD quạt hồi", "", "RF_ASD", "DDC", "", "", "1", "", "", "", ""],
    ["3.1", "Van gió trộn", "", "MAD", "DA2", "", "", "1", "", "", "", ""],
    ["", "Bộ điều khiển van gió trộn", "", "MAD_CO", "CO", "", "", "", "", "1", "use SAT:SAT_SP", ""],
    ["", "Giá trị nhỏ nhất van gió trộn", "", "MAD_MIN", "V", "", "", "", "", "1", "", ""],
    ["", "Chế độ dốc van gió trộn", "", "RAMP", "V", "", "", "", "", "1", "", ""],
    ["3.2", "Chương trình không khí trộn", "", "MAD_PG", "PG", "", "", "", "", "1", "", ""],
    ["3.3", "Nhật ký xu hướng không khí trộn", "", "MAD_TL", "TL", "", "", "", "", "1", "SF_S,FRZ,MAD,MAT", ""],
    ["", "Chế độ làm mát", "", "CLG_MODE", "V", "", "", "", "", "1", "", ""],
    ["4.1", "Van cuộn làm mát", "", "CCV", "CV3", "", "", "1", "", "", "", ""],
    ["", "Bộ điều khiển cuộn làm mát", "", "CCV_CO", "CO", "", "", "", "", "1", "use SAT:SAT_SP", ""],
    ["4.2", "Nhật ký xu hướng cuộn làm mát", "", "CLG_TL", "TL", "", "", "", "", "1", "CCV,SAT_SP,SAT,EC", ""],
    ["4.3", "Chương trình cuộn làm mát", "", "CCV_PG", "PG", "", "", "", "", "1", "", ""],
    ["", "Chế độ sưởi ấm", "", "HTG_MODE", "V", "", "", "", "", "1", "", ""],
    ["5.1", "Van cuộn sưởi ấm", "", "HCV", "CV3", "", "", "1", "", "", "", ""],
    ["", "Bộ điều khiển cuộn sưởi ấm", "", "HCV_CO", "CO", "", "", "", "", "1", "use SAT:SP = 12", ""],
    ["5.2", "Chương trình sưởi ấm", "", "HTG_PG", "PG", "", "", "", "", "1", "", ""],
    ["5.3", "Nhật ký xu hướng van cuộn sưởi ấm", "", "HCV_TL", "TL", "", "", "", "", "1", "HCV,SAT_SP,SAT,HCP", ""],
    ["5.4", "Bơm cuộn sưởi ấm", "", "HCP", "CR1", "1", "", "", "", "", "", ""],
    ["5.5", "Số giờ chạy bơm cuộn sưởi ấm", "", "HCP_TZ", "TZ", "", "", "", "", "1", "", ""],
    ["6.1", "Làm mát bay hơi", "", "EC", "CR1", "1", "", "", "", "", "", ""],
    ["6.2", "Chương trình làm mát bay hơi", "", "EC_PG", "PG", "", "", "", "", "1", "", ""],
    ["6.3", "Số giờ chạy làm mát bay hơi", "", "EC_TZ", "TZ", "", "", "", "", "1", "", ""],
    ["7.1", "Nhiệt độ không khí hồi", "", "RAT", "DTS2", "", "", "", "1", "", "", ""],
    ["8.1", "Nhiệt độ không khí trộn", "", "MAT", "DTS1", "", "", "", "1", "", "", ""],
    ["9.1", "Điều khiển chống đóng băng", "", "FRZ", "FRZ", "", "1", "", "", "", "", ""],
    ["10.1", "Nhiệt độ phòng thấp nhất", "", "RT_MIN", "V", "", "", "", "", "1", "", ""],
    ["10.2", "Nhiệt độ phòng trung bình", "", "RT_AVG", "V", "", "", "", "", "1", "", ""],
    ["10.3", "Nhiệt độ phòng cao nhất", "", "RT_MAX", "V", "", "", "", "", "1", "", ""],
    ["10.4", "Giá trị đặt nhiệt độ phòng", "", "RT_SP", "V", "", "", "", "", "1", "", ""],
    ["10.5", "Nhật ký xu hướng nhiệt độ phòng", "", "RT_TL", "TL", "", "", "", "", "1", "SAT,MIN,AVG,MAX", ""],
    ["10.6", "Áp suất tòa nhà", "", "BSP", "DPS", "", "", "", "1", "", "", ""],
    ["10.7", "Giá trị đặt áp suất tòa nhà", "", "BSP_SP", "V", "", "", "", "", "1", "", ""],
    ["11.1", "Nhiệt độ không khí cấp", "", "SAT", "DTS2", "", "", "", "1", "", "", ""],
    ["11.2", "Giá trị đặt nhiệt độ không khí cấp", "", "SAT_SP", "V", "", "", "", "", "1", "", ""],
    ["11.3", "Chương trình nhiệt độ không khí cấp", "", "SAT_PG", "PG", "", "", "", "", "1", "", ""],
    ["12.1", "Áp suất không khí cấp", "", "SAP", "DPS", "", "", "", "1", "", "", ""],
    ["12.2", "Giá trị đặt áp suất không khí cấp", "", "SAP_SP", "V", "", "", "", "", "1", "", ""],
    ["12.3", "Chương trình áp suất không khí cấp", "", "SAP_PG", "PG", "", "", "", "", "1", "", ""],
    ["", "Bộ điều khiển áp suất không khí cấp", "", "SAP_CO", "CO", "", "", "", "", "1", "use SAP:SAP_SP", ""],
    ["Total", "", "", "", "", "4", "1", "5", "5", "34", "", ""],
]

CAPTION_EN = (
    "Table 17-1 · Example Points List for a Basic DDC Air Handling System "
    "(Source: BC Buildings Corp. Reprinted with permission.)"
)

CAPTION_VI = (
    "Bảng 17-1 · Example Points List for a Basic DDC Air Handling System "
    "(Nguồn: BC Buildings Corp. Reprinted with permission.)"
)
