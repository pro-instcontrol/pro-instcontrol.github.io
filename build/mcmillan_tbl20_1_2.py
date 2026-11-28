# -*- coding: utf-8 -*-
"""Tables 20.1-20.2 of McMillan Chapter 20.

Transcribed from the authoritative renders of printed pp. 569 and 570
(PDF pp. 590 and 591), cross-checked against survey A section 4. Printed
multi-line column headers are flattened to single strings; the spanning
"Maximum permissible current ..." heading is repeated in each of the three
temperature-classification columns so that heads and rows stay column-aligned.
Printed quirks are retained in both languages: the N/A cells, the T1-T4/T5/T6
labels, the (mm)/(mm²) units and the "2.0 (note)" / "2.5 (note)" / "3.0 (note)"
multipliers. No printed error is corrected.
"""

# ---------------------------------------------------------------- Table 20.1

CAPTION201_EN = "Table 20.1 Field wiring surface temperature classification"
CAPTION201_VI = "Bảng 20.1 Phân loại nhiệt độ bề mặt của dây dẫn hiện trường"

HEAD201_EN = [
    "Conductor nominal diameter (mm)",
    "Conductor nominal cross-sectional area (mm²)",
    "Maximum permissible current in Amps for temperature classification of: T1–T4",
    "Maximum permissible current in Amps for temperature classification of: T5",
    "Maximum permissible current in Amps for temperature classification of: T6",
]
HEAD201_VI = [
    "Đường kính danh nghĩa của dẫn dây (mm)",
    "Diện tích mặt cắt ngang danh nghĩa của dẫn dây (mm²)",
    "Dòng điện tối đa cho phép tính bằng Ampe để phân loại nhiệt độ: T1–T4",
    "Dòng điện tối đa cho phép tính bằng Ampe để phân loại nhiệt độ: T5",
    "Dòng điện tối đa cho phép tính bằng Ampe để phân loại nhiệt độ: T6",
]

ROWS201_EN = [
    ["0.035", "0.000962", "N/A", "N/A", "N/A"],
    ["0.05", "0.00196", "N/A", "N/A", "N/A"],
    ["0.1", "0.00785", "2.1", "1.9", "1.7"],
    ["0.2", "0.0314", "3.7", "3.3", "3.0"],
    ["0.35", "0.0962", "6.4", "5.6", "5.0"],
    ["0.5", "0.196", "7.7", "6.9", "6.7"],
]
ROWS201_VI = [
    ["0.035", "0.000962", "Không áp dụng", "Không áp dụng", "Không áp dụng"],
    ["0.05", "0.00196", "Không áp dụng", "Không áp dụng", "Không áp dụng"],
    ["0.1", "0.00785", "2.1", "1.9", "1.7"],
    ["0.2", "0.0314", "3.7", "3.3", "3.0"],
    ["0.35", "0.0962", "6.4", "5.6", "5.0"],
    ["0.5", "0.196", "7.7", "6.9", "6.7"],
]

NOTE201_EN = (
    "<b>Notes:</b><br>"
    "1 N/A because conductors of less than 0.1 mm diameter should not be used in intrinsically safe circuits because they are not considered sufficiently robust to have the necessary integrity.<br>"
    "2 Conductors made up of several strands are only acceptable if no strand is less than 0.1 mm diameter for the same reason, even though their total equivalent cross-sectional area may exceed 0.00785 mm²."
)
NOTE201_VI = (
    "<b>Ghi chú:</b><br>"
    "1 Không áp dụng vì dẫn dây có đường kính nhỏ hơn 0.1 mm không được sử dụng trong mạch an toàn nội tại vì chúng không được coi là đủ bền chắc để có sự toàn vẹn cần thiết.<br>"
    "2 Dẫn dây gồm nhiều sợi chỉ được chấp nhận nếu không có sợi nào nhỏ hơn 0.1 mm vì lý do tương tự, ngay cả khi tổng diện tích mặt cắt ngang tương đương của chúng có thể vượt quá 0.00785 mm²."
)

# ---------------------------------------------------------------- Table 20.2

CAPTION202_EN = "Table 20.2 Effect on capacitance of interconnection of conductors in multicore cables"
CAPTION202_VI = "Bảng 20.2 Ảnh hưởng của việc nối liền các dẫn dây đến điện dung trong cáp nhiều lõi"

HEAD202_EN = [
    "Number of conductors interconnected",
    "Screen fitted/not fitted",
    "Amount by which the capacitance between any two cores should be multiplied",
]
HEAD202_VI = [
    "Số dẫn dây được nối liền với nhau",
    "Có lắp màn chắn/không lắp màn chắn",
    "Hệ số nhân điện dung giữa hai lõi bất kỳ",
]

ROWS202_EN = [
    ["None", "Not fitted", "1.0"],
    ["None", "Fitted", "2.0 (note)"],
    ["2", "Not fitted", "1.5"],
    ["2", "Fitted", "2.5 (note)"],
    ["3", "Not fitted", "2.5"],
    ["3", "Fitted", "3.0 (note)"],
]
ROWS202_VI = [
    ["Không có", "Không lắp", "1.0"],
    ["Không có", "Có lắp", "2.0 (ghi chú)"],
    ["2", "Không lắp", "1.5"],
    ["2", "Có lắp", "2.5 (ghi chú)"],
    ["3", "Không lắp", "2.5"],
    ["3", "Có lắp", "3.0 (ghi chú)"],
]

NOTE202_EN = (
    "<b>Note:</b> 1 The screen is assumed to be deliberately connected to one side of the circuit which is the normal situation."
)
NOTE202_VI = (
    "<b>Ghi chú:</b> 1 Màn chắn được giả định là được nối có chủ đích vào một phía của mạch, đó là tình huống bình thường."
)
