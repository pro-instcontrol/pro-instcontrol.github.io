# -*- coding: utf-8 -*-
"""Tables 19.1-19.3 of McMillan Chapter 19.

Transcribed from the authoritative renders of printed pp. 541 and 543
(PDF pp. 562 and 564), cross-checked against survey A section 4.
Printed multi-line column headers are flattened to single strings; the
superscript footnote markers 1/2/3 are kept as Unicode superscripts.
The row-label column has no printed heading, so each HEAD list begins with
an empty string to keep heads and rows column-aligned. No printed error is
corrected: Table 19.3 keeps the singular "arrester" in its caption.
"""

# ---------------------------------------------------------------- Table 19.1

CAPTION191_EN = "Table 19.1 Possible utilization of pressurization with leakage compensation"
CAPTION191_VI = "Bảng 19.1 Khả năng sử dụng cấp áp với bù rò rỉ"

HEAD191_EN = [
    "",
    "No people and no flammable release",
    "People and no flammable release",
    "No people but flammable release",
    "People and flammable release",
]
HEAD191_VI = [
    "",
    "Không có người và không có chất cháy thoát ra",
    "Có người và không có chất cháy thoát ra",
    "Không có người nhưng có chất cháy thoát ra",
    "Có người và có chất cháy thoát ra",
]

ROWS191_EN = [
    ["Compressed air", "Yes", "No²", "No", "No²"],
    ["Compressed inert gas", "Yes", "No¹", "Yes", "No¹"],
    ["Fan-driven air", "Yes", "No²", "No", "No²"],
]
ROWS191_VI = [
    ["Khí nén", "Có", "Không²", "Không", "Không²"],
    ["Khí trơ nén", "Có", "Không¹", "Có", "Không¹"],
    ["Không khí do quạt dẫn", "Có", "Không²", "Không", "Không²"],
]

NOTE191_EN = (
    "<b>Notes:</b><br>"
    "1 Because of the asphyxiation risk it is not possible to utilize inert gas in respect of any enclosures into which people go.<br>"
    "2 The technique of pressurization with leakage compensation is not acceptable for enclosures into which people go."
)
NOTE191_VI = (
    "<b>Ghi chú:</b><br>"
    "1 Do nguy cơ ngạt thở, không thể sử dụng khí trơ cho bất kỳ vỏ thiết bị nào có người vào.<br>"
    "2 Kỹ thuật cấp áp với bù rò rỉ không được chấp nhận đối với các vỏ có người vào."
)

# ---------------------------------------------------------------- Table 19.2

CAPTION192_EN = "Table 19.2 Possible utilization of pressurization with continuous dilution"
CAPTION192_VI = "Bảng 19.2 Khả năng sử dụng cấp áp với pha loãng liên tục"

HEAD192_EN = [
    "",
    "No people and no flammable release",
    "People and no flammable release",
    "No people but flammable release",
    "People and flammable release",
]
HEAD192_VI = [
    "",
    "Không có người và không có chất cháy thoát ra",
    "Có người và không có chất cháy thoát ra",
    "Không có người nhưng có chất cháy thoát ra",
    "Có người và có chất cháy thoát ra",
]

ROWS192_EN = [
    ["Compressed air", "Yes", "N/R¹", "Yes/No²", "N/R¹"],
    ["Compressed inert gas", "Yes", "No³", "Yes", "No³"],
    ["Fan-driven air", "Yes", "Yes", "Yes/No²", "Yes/No²"],
]
ROWS192_VI = [
    ["Khí nén", "Có", "KDKN¹", "Có/Không²", "KDKN¹"],
    ["Khí trơ nén", "Có", "Không³", "Có", "Không³"],
    ["Không khí do quạt dẫn", "Có", "Có", "Có/Không²", "Có/Không²"],
]

NOTE192_EN = (
    "<b>Notes:</b><br>"
    "1 Compressed air is not recommended for any enclosure into which people go.<br>"
    "2 Air in any form is only permissible when the flammable release is controlled so that it can be diluted within the enclosure to below its lower explosive limit.<br>"
    "3 Inert gas is not permitted in enclosures into which people go."
)
NOTE192_VI = (
    "<b>Ghi chú:</b><br>"
    "1 Không khuyến nghị dùng khí nén cho bất kỳ vỏ thiết bị nào có người vào.<br>"
    "2 Không khí ở bất kỳ dạng nào chỉ được phép khi sự thoát chất cháy được kiểm soát sao cho có thể pha loãng bên trong vỏ đến dưới giới hạn nổ dưới.<br>"
    "3 Không được phép dùng khí trơ trong các vỏ có người vào."
)

# ---------------------------------------------------------------- Table 19.3

CAPTION193_EN = "Table 19.3 Necessity for fitment of spark arrester on purge exit"
CAPTION193_VI = "Bảng 19.3 Sự cần thiết lắp thiết bị ngăn tia lửa trên đường thải khí thổi sạch"

HEAD193_EN = [
    "",
    "Purge exhaust Location (Zone)",
    "Pressurized apparatus producing arcs or sparks in normal service",
    "Pressurized apparatus not producing arcs or sparks in normal service",
]
HEAD193_VI = [
    "",
    "Vị trí thải khí thổi sạch (Vùng)",
    "Thiết bị được cấp áp phát sinh hồ quang hoặc tia lửa trong điều kiện làm việc bình thường",
    "Thiết bị được cấp áp không phát sinh hồ quang hoặc tia lửa trong điều kiện làm việc bình thường",
]

ROWS193_EN = [
    ["Non-hazardous area", "Spark arrester not required", "Spark arrester not required"],
    ["Zone 2", "Fit spark arrester", "Spark arrester not required"],
    ["Zone 1", "Fit spark arrester", "Fit spark arrester"],
    ["Zone 0", "Not an acceptable area for purge exhaust", "Not an acceptable area for purge exhaust"],
]
ROWS193_VI = [
    ["Khu vực không nguy hiểm", "Không cần thiết bị ngăn tia lửa", "Không cần thiết bị ngăn tia lửa"],
    ["Vùng 2", "Lắp thiết bị ngăn tia lửa", "Không cần thiết bị ngăn tia lửa"],
    ["Vùng 1", "Lắp thiết bị ngăn tia lửa", "Lắp thiết bị ngăn tia lửa"],
    ["Vùng 0", "Không phải khu vực được chấp nhận để thải khí thổi sạch", "Không phải khu vực được chấp nhận để thải khí thổi sạch"],
]
