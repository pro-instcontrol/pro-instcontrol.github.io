# -*- coding: utf-8 -*-
"""ABOK Unit 24 (Industrial Networks) - three bilingual tables.

Transcribed from work/abok_ch24_brief.md section 4 (authoritative table data).
Printed quirks are kept verbatim in both languages: the empty physical-layer
cell in row 2 of Table 24-1, the two-digit command numbers and the repeated
header pair of Table 24-2, and the colon after each Profile label in Table
24-3. Only descriptive text is translated; protocol names, standards, speeds,
4X, FIFO, Slave ID and 4X Registers stay as printed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402


# -------------------------------------------------------------- Table 24-1
HEAD_PHY_EN = ["Physical Layer", "Standard", "Speed", "Comments"]
HEAD_PHY_VI = ["Lớp vật lý", "Tiêu chuẩn", "Tốc độ", "Ghi chú"]

ROWS_PHY_EN = [
    ["Modbus", "EIA-232", "19.2 kbps", "Original serial Modbus"],
    ["", "EIA-485", "Up to 1 Mbps", "High-speed serial Modbus"],
    ["Modbus+ (Plus)", "HDLC (ISO 3309) on EIA-485", "Up to 1 Mbps",
     "Token passing multipeer bus. Proprietary protocol."],
    ["Modbus/TCP", "IEEE 802.3", "10/100/1000 Mbps", "Modbus on Ethernet"],
]

ROWS_PHY_VI = [
    ["Modbus", "EIA-232", "19.2 kbps", "Modbus nối tiếp ban đầu"],
    ["", "EIA-485", "Up to 1 Mbps", "Modbus nối tiếp tốc độ cao"],
    ["Modbus+ (Plus)", "HDLC (ISO 3309) on EIA-485", "Up to 1 Mbps",
     "Bus đa điểm truyền token. Giao thức độc quyền."],
    ["Modbus/TCP", "IEEE 802.3", "10/100/1000 Mbps", "Modbus trên Ethernet"],
]

CAP_PHY = {
    "vi": "Bảng 24-1 · Lớp vật lý Modbus",
    "en": "Table 24-1 · Modbus Physical Layers",
}


# -------------------------------------------------------------- Table 24-2
HEAD_CMD = ["Command", "Function", "Command", "Function"]

ROWS_CMD_EN = [
    ["01", "Read Coil Status", "13", "Program Controller"],
    ["02", "Read Input Status", "14", "Poll Controller"],
    ["03", "Read Holding Registers", "15", "Force Multiple Coils"],
    ["04", "Read Input Registers", "16", "Preset Multiple Registers"],
    ["05", "Force Single Coil", "17", "Report Slave ID"],
    ["06", "Preset Single Register", "18", "Reserved for Programming"],
    ["07", "Read Exception Status", "19", "Reset Communication Link"],
    ["08", "Diagnostics", "20", "Read General Reference"],
    ["09", "Reserved for Programming", "21", "Write General Reference"],
    ["10", "Poll", "22", "Mask Write 4X Registers"],
    ["11", "Fetch Communication Event Counter", "23", "Read/Write 4X Registers"],
    ["12", "Fetch Communication Event Log", "24", "Read FIFO Queue"],
]

ROWS_CMD_VI = [
    ["01", "Đọc trạng thái cuộn dây", "13", "Lập trình bộ điều khiển"],
    ["02", "Đọc trạng thái đầu vào", "14", "Thăm dò bộ điều khiển"],
    ["03", "Đọc thanh ghi lưu giữ", "15", "Buộc nhiều cuộn dây"],
    ["04", "Đọc thanh ghi đầu vào", "16", "Đặt trước nhiều thanh ghi"],
    ["05", "Buộc một cuộn dây", "17", "Báo cáo Slave ID"],
    ["06", "Đặt trước một thanh ghi", "18", "Dành cho lập trình"],
    ["07", "Đọc trạng thái ngoại lệ", "19", "Đặt lại liên kết truyền thông"],
    ["08", "Chẩn đoán", "20", "Đọc tham chiếu chung"],
    ["09", "Dành cho lập trình", "21", "Ghi tham chiếu chung"],
    ["10", "Thăm dò", "22", "Ghi theo mặt nạ 4X Registers"],
    ["11", "Lấy bộ đếm sự kiện truyền thông", "23", "Đọc/Ghi 4X Registers"],
    ["12", "Lấy nhật ký sự kiện truyền thông", "24", "Đọc hàng đợi FIFO"],
]

CAP_CMD = {
    "vi": "Bảng 24-2 · Tập lệnh Modbus",
    "en": "Table 24-2 · Modbus Command Set",
}


# -------------------------------------------------------------- Table 24-3
HEAD_PROFILE_EN = ["Profile Level", "Description"]
HEAD_PROFILE_VI = ["Cấp cấu hình", "Mô tả"]

ROWS_PROFILE_EN = [
    ["Profile 1:",
     "For devices with few configuration options, which start on receipt of a "
     "simple command (e.g., basic sensors)."],
    ["Profile 2:",
     "For configurable devices that handle small amounts of data for "
     "configuration and parameter setting (e.g., I/O, more complex sensors). "
     "Key data is of cyclic nature. The device may also handle events."],
    ["Profile 3:",
     "For devices that handle a lot of data for configuration and parameter "
     "setting (e.g., most AC or DC drives). Event handling is essential."],
    ["Profile 4:",
     "For devices with total configuration flexibility (e.g., PLCs)."],
]

ROWS_PROFILE_VI = [
    ["Profile 1:",
     "Dành cho thiết bị có ít tùy chọn cấu hình, khởi động khi nhận một lệnh "
     "đơn giản (ví dụ: cảm biến cơ bản)."],
    ["Profile 2:",
     "Dành cho thiết bị có thể cấu hình, xử lý một lượng nhỏ dữ liệu để cấu "
     "hình và đặt tham số (ví dụ: I/O, cảm biến phức tạp hơn). Dữ liệu chính "
     "có tính chu kỳ. Thiết bị cũng có thể xử lý sự kiện."],
    ["Profile 3:",
     "Dành cho thiết bị xử lý nhiều dữ liệu để cấu hình và đặt tham số "
     "(ví dụ: hầu hết bộ truyền động AC hoặc DC). Xử lý sự kiện là thiết yếu."],
    ["Profile 4:",
     "Dành cho thiết bị có tính linh hoạt cấu hình hoàn toàn (ví dụ: PLC)."],
]

CAP_PROFILE = {
    "vi": "Bảng 24-3 · Mô tả cấu hình WorldFIP",
    "en": "Table 24-3 · WorldFIP Profile Descriptions",
}


def modbus_physical_layers(lang):
    """Table 24-1: four Modbus physical layers, row 2 inherits Modbus."""
    vi = lang == "vi"
    return abok_common.table(HEAD_PHY_VI if vi else HEAD_PHY_EN,
                             ROWS_PHY_VI if vi else ROWS_PHY_EN,
                             CAP_PHY[lang])


def _command_rows(rows):
    """Expand the 12 printed pairs into 24 rows: 01-12, then 13-24."""
    return ([[r[0], r[1], "", ""] for r in rows]
            + [["", "", r[2], r[3]] for r in rows])


def modbus_commands(lang):
    """Table 24-2: 24 Modbus commands, 12 per panel, 01-12 then 13-24."""
    vi = lang == "vi"
    return abok_common.table(HEAD_CMD,
                             _command_rows(ROWS_CMD_VI if vi else ROWS_CMD_EN),
                             CAP_CMD[lang])


def worldfip_profiles(lang):
    """Table 24-3: four WorldFIP profile level descriptions."""
    vi = lang == "vi"
    return abok_common.table(HEAD_PROFILE_VI if vi else HEAD_PROFILE_EN,
                             ROWS_PROFILE_VI if vi else ROWS_PROFILE_EN,
                             CAP_PROFILE[lang])
