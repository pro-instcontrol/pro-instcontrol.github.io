# -*- coding: utf-8 -*-
"""Tables 18.2 and 18.3 of McMillan Chapter 18.

Transcribed from the authoritative renders of printed pp. 524 and 527 /
PDF pp. 545 and 548. Table 18.3 prints a stub header promising "Notes 1, 2,
3 and 4" but only Notes 1-3 appear; the discrepancy is preserved in both
languages with a translator note.
"""

CAPTION182_EN = (
    "Table 18.2 Minimum separation between outer edge of flameproof enclosure "
    "flamepath assembly and any external solid obstruction"
)
CAPTION182_VI = (
    "Bảng 18.2 Khoảng cách tối thiểu giữa mép ngoài của cụm đường ngọn lửa của vỏ "
    "chống cháy và mọi vật cản rắn bên ngoài"
)
HEAD182_EN = [
    "Apparatus sub-group to which the enclosure is certified",
    "Minimum distance from flamepath to external obstruction (mm)",
]
HEAD182_VI = [
    "Nhóm phụ thiết bị mà vỏ được chứng nhận",
    "Khoảng cách tối thiểu từ đường ngọn lửa đến vật cản bên ngoài (mm)",
]
ROWS182 = [["IIA", "10"], ["IIB", "30"], ["IIC", "40"]]
ROWS182_EN = ROWS182
ROWS182_VI = ROWS182
NOTE182_EN = "(from BS/EN 50018)"
NOTE182_VI = "(theo BS/EN 50018)"

CAPTION183_EN = "Table 18.3 Required thread engagement for cable and conduit entries"
CAPTION183_VI = "Bảng 18.3 Chiều dài ăn ren bắt buộc đối với đầu vào cáp và ống dẫn"
HEAD183_EN = [
    "Type of enclosure",
    "Thread engagement / Length (mm) / BS 229",
    "BS 4683",
    "BS 5501 / BS/EN 50018",
    "Thread engagement / Number of threads / BS 229",
    "BS 4683",
    "BS 5501 / BS/EN 50018",
]
HEAD183_VI = [
    "Loại vỏ",
    "Chiều dài ăn ren (mm) / BS 229",
    "BS 4683",
    "BS 5501 / BS/EN 50018",
    "Số ren ăn khít / BS 229",
    "BS 4683",
    "BS 5501 / BS/EN 50018",
]
ROWS183 = [
    ["IIA enclosures with free volume <100 cm³", "18", "8.0", "5", "N/S", "5", "5"],
    ["IIA enclosures with free volume >100 cm³", "18", "8.0", "8", "N/S", "5", "5"],
    ["IIB enclosures with free volume <100 cm³", "18", "8.0", "5", "N/S", "5", "5"],
    ["IIB enclosures with free volume >100 cm³", "18", "8.0", "8", "N/S", "5", "5"],
    ["IIC enclosures with free volume <100 cm³", "18", "9.5", "5", "N/S", "6", "5"],
    ["IIC enclosures with free volume >100 cm³", "18", "12.5", "8", "N/S", "8", "5"],
]
ROWS183_EN = ROWS183
ROWS183_VI = [
    ["Vỏ IIA có thể tích tự do <100 cm³", "18", "8.0", "5", "Không quy định", "5", "5"],
    ["Vỏ IIA có thể tích tự do >100 cm³", "18", "8.0", "8", "Không quy định", "5", "5"],
    ["Vỏ IIB có thể tích tự do <100 cm³", "18", "8.0", "5", "Không quy định", "5", "5"],
    ["Vỏ IIB có thể tích tự do >100 cm³", "18", "8.0", "8", "Không quy định", "5", "5"],
    ["Vỏ IIC có thể tích tự do <100 cm³", "18", "9.5", "5", "Không quy định", "6", "5"],
    ["Vỏ IIC có thể tích tự do >100 cm³", "18", "12.5", "8", "Không quy định", "8", "5"],
]

NOTE183_EN = (
    "(See Notes 1, 2, 3 and 4). (The thread engagement specified is the same in the case of "
    "conduit or cable entries.) <b>Notes:</b> 1 In BS 229 no number of engaged threads is "
    "specified (N/S) and the figures are valid for both taper and parallel threads. The thread "
    "lengths are also only valid for diameters up to 25 mm. 2 Again, in BS 4683, Part 2 the "
    "thread lengths and number of engaged threads was the same for both taper and parallel "
    "threads. 3 In the case of BS 5501, Part 2 and BS/EN 50018 taper threads were not included "
    "in these requirements but instead have their own requirements which are that each half of "
    "the joint must have six threads, the cone angles must be the same, the pitch of thread "
    "must not exceed 0.9 mm and the thread type must be defined. <i>The printed header promises "
    "four Notes but only three are printed; the discrepancy is retained.</i>"
)
NOTE183_VI = (
    "(Xem Ghi chú 1, 2, 3 và 4). (Chiều dài ăn ren quy định ở đây cũng áp dụng cho đầu vào ống "
    "dẫn hoặc cáp.) <b>Ghi chú:</b> 1 Trong BS 229 không quy định số ren ăn khít (N/S) và các con "
    "số này áp dụng cho cả ren côn lẫn ren song song. Chiều dài ren chỉ hợp lệ với đường kính đến "
    "25 mm. 2 Tương tự, trong BS 4683 Phần 2, chiều dài ren và số ren ăn khít như nhau cho cả ren "
    "côn và ren song song. 3 Đối với BS 5501 Phần 2 và BS/EN 50018, ren côn không nằm trong các "
    "yêu cầu này mà có yêu cầu riêng: mỗi nửa mối nối phải có sáu ren, góc côn phải bằng nhau, "
    "bước ren không vượt quá 0.9 mm và kiểu ren phải được xác định. <i>Tiêu đề bản in hứa bốn ghi "
    "chú nhưng chỉ có ba ghi chú được in; giữ nguyên sự khác biệt này.</i>"
)
