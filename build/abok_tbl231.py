# -*- coding: utf-8 -*-
"""ABOK Unit 23 (Digital Communications) - two bilingual tables.

Transcribed from work/abok_ch23_brief.md section 4 (authoritative table data).
Printed quirks are kept verbatim in both languages: `5BaseT Ethernet`,
`FOUNDATION Fieldbus`, `IEEE 802.4 Token Bus`, `IEEE 802.5 Token Ring`,
`44418` and `Worldwide Web http`. Only descriptive text is translated.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402


# -------------------------------------------------------------- Table 23-1
HEAD_MASTER_EN = ["Mastering Method", "Strategy", "Example"]
HEAD_MASTER_VI = ["Phương pháp làm chủ", "Chiến lược", "Ví dụ"]

ROWS_MASTER_EN = [
    ["Master/Slave",
     "Network Master station polls all nodes and requests them to send data; "
     "node responds immediately",
     "PROFIBUS, Modbus"],
    ["Arbitration",
     "Link scheduler assigns mastership on a regular schedule",
     "FOUNDATION Fieldbus, WorldFIP"],
    ["Contention",
     "Node listens before transmit, on silence sends the data. If collisions "
     "occur, use a setback before retrying",
     "5BaseT Ethernet, DeviceNet"],
    ["Token Passing",
     "Peer nodes transmit then send token to next node. Lost tokens must be "
     "recovered.",
     "IEEE 802.4 Token Bus, IEEE 802.5 Token Ring"],
]

ROWS_MASTER_VI = [
    ["Chủ/Tớ",
     "Trạm chủ mạng thăm dò tất cả các nút và yêu cầu các nút gửi dữ liệu; "
     "nút phản hồi ngay lập tức",
     "PROFIBUS, Modbus"],
    ["Trọng tài",
     "Bộ lập lịch liên kết phân quyền chủ theo lịch trình định kỳ",
     "FOUNDATION Fieldbus, WorldFIP"],
    ["Tranh chấp",
     "Nút lắng nghe trước khi truyền, khi đường truyền im lặng thì gửi dữ "
     "liệu. Nếu xảy ra va chạm, dùng độ trễ lùi lại trước khi thử lại",
     "5BaseT Ethernet, DeviceNet"],
    ["Truyền token",
     "Các nút ngang hàng truyền xong thì chuyển token cho nút kế tiếp. Token "
     "bị mất phải được khôi phục.",
     "IEEE 802.4 Token Bus, IEEE 802.5 Token Ring"],
]

CAP_MASTER = {
    "vi": "Bảng 23-1 · Phương pháp làm chủ mạng",
    "en": "Table 23-1 · Network Mastering Methods",
}


# -------------------------------------------------------------- Table 23-2
HEAD_PORT_EN = ["Network Protocol", "Port Number"]
HEAD_PORT_VI = ["Giao thức mạng", "Số cổng"]

ROWS_PORT_EN = [
    ["Foundation Fieldbus HSE", "1089-1091 and 3622"],
    ["Modbus/TCP", "502"],
    ["EtherNet/IP", "2221-2223 and 44418"],
    ["ProfiNET", "34962-34964"],
    ["EtherCAT", "34980"],
    ["LonWorks", "2540-2541"],
    ["Worldwide Web http", "80"],
]

ROWS_PORT_VI = [
    ["Foundation Fieldbus HSE", "1089-1091 và 3622"],
    ["Modbus/TCP", "502"],
    ["EtherNet/IP", "2221-2223 và 44418"],
    ["ProfiNET", "34962-34964"],
    ["EtherCAT", "34980"],
    ["LonWorks", "2540-2541"],
    ["Worldwide Web http", "80"],
]

CAP_PORT = {
    "vi": "Bảng 23-2 · Phân bổ cổng IANA cho mạng công nghiệp",
    "en": "Table 23-2 · IANA Port Assignments for Industrial Networks",
}


def mastering_methods(lang):
    """Table 23-1: four network mastering methods, each with an example."""
    vi = lang == "vi"
    return abok_common.table(HEAD_MASTER_VI if vi else HEAD_MASTER_EN,
                             ROWS_MASTER_VI if vi else ROWS_MASTER_EN,
                             CAP_MASTER[lang])


def iana_ports(lang):
    """Table 23-2: seven IANA port assignments for industrial networks."""
    vi = lang == "vi"
    return abok_common.table(HEAD_PORT_VI if vi else HEAD_PORT_EN,
                             ROWS_PORT_VI if vi else ROWS_PORT_EN,
                             CAP_PORT[lang])
