# -*- coding: utf-8 -*-
"""Table 18.4 of McMillan Chapter 18 — winding insulation temperature rises.

Transcribed from the authoritative render of printed p. 530 / PDF p. 551.
The printed capitalization flip between the first temperature pair
(lowercase `rated service`, `during shut-down`) and the rise pair
(capitalised `Rated service`, `During shut-down`) is retained in EN. The
unclosed parenthesis and `eg.,` in Note 2 are also printed quirks.
"""

CAPTION184_EN = (
    "Table 18.4 Permissible maximum temperature rises for winding insulation "
    "in rotating machines"
)
CAPTION184_VI = (
    "Bảng 18.4 Độ tăng nhiệt độ tối đa cho phép của vật liệu cách điện cuộn dây "
    "trong máy quay"
)
HEAD184_EN = ["Class of insulating material", "A", "E", "B", "F", "H"]
HEAD184_VI = ["Cấp vật liệu cách điện", "A", "E", "B", "F", "H"]

ROWS184_EN = [
    ["Limiting temperature – rated service", "90 °C", "105 °C", "110 °C", "130 °C", "155 °C"],
    ["Limiting temperature – during shut-down", "160 °C", "175 °C", "185 °C", "210 °C", "235 °C"],
    ["Limiting temperature rise (40 °C ambient) – Rated service", "50 °C", "65 °C", "70 °C", "90 °C", "115 °C"],
    ["Limiting temperature rise (40 °C ambient) – During shut-down", "120 °C", "135 °C", "145 °C", "170 °C", "195 °C"],
]
ROWS184_VI = [
    ["Nhiệt độ giới hạn – chế độ định mức", "90 °C", "105 °C", "110 °C", "130 °C", "155 °C"],
    ["Nhiệt độ giới hạn – trong chu kỳ ngắt", "160 °C", "175 °C", "185 °C", "210 °C", "235 °C"],
    ["Độ tăng nhiệt giới hạn (môi trường 40 °C) – Chế độ định mức", "50 °C", "65 °C", "70 °C", "90 °C", "115 °C"],
    ["Độ tăng nhiệt giới hạn (môi trường 40 °C) – Trong chu kỳ ngắt", "120 °C", "135 °C", "145 °C", "170 °C", "195 °C"],
]

NOTE184_EN = (
    "<b>Notes:</b> 1 These winding temperatures are measured by the winding resistance method "
    "and will be higher than those which might be found using a thermometer which will not be as "
    "accurate. 2 The temperature rise figures given are based upon the motor operating at the "
    "normal maximum ambient temperature of 40°C. If the motor is used in higher ambients the "
    "temperature rise tolerable will be less (eg., for class A insulation at a maximum ambient "
    "of 60 °C the permissible temperature rise will be reduced to 30 °C during normal service "
    "and 100 °C during shut-down."
)
NOTE184_VI = (
    "<b>Ghi chú:</b> 1 Các nhiệt độ cuộn dây này được đo bằng phương pháp điện trở cuộn dây và "
    "sẽ cao hơn nhiệt độ đo bằng nhiệt kế, vốn kém chính xác hơn. 2 Các số liệu độ tăng nhiệt dựa "
    "trên động cơ làm việc ở nhiệt độ môi trường tối đa bình thường là 40°C. Nếu động cơ dùng ở "
    "môi trường nóng hơn thì độ tăng nhiệt cho phép sẽ thấp hơn (ví dụ, với cách điện cấp A ở "
    "nhiệt độ môi trường tối đa 60 °C, độ tăng nhiệt cho phép giảm còn 30 °C khi làm việc bình "
    "thường và 100 °C trong chu kỳ ngắt."
)
