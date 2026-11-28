# -*- coding: utf-8 -*-
"""Tables 19.4-19.6 of McMillan Chapter 19, transcribed from printed pp. 553,
556 and 558 (PDF pp. 574, 577, 579).

Table 19.4 has four paired condition columns; it is flattened here into a
nine-column grid (row label plus No/Yes subcolumns), with the X marks placed
exactly as inventoried in survey C section 4. Table 19.5's print-broken
"pressur-ized" is restored to a single word in the flattened caption. Printed
quirks are retained in both languages: the dangling "Notes 2, 3 and 4" row
label and the unpunctuated Note 3 in 19.4, the lowercase "alarm (Note)" and
the capital-I "Alarm and Isolate" in 19.6, and the stray comma in Note 19.6.
"""

CAPTION194_EN = "Table 19.4 Typical information on pressurization control requirements provided by enclosure manufacturer"
CAPTION194_VI = "Bảng 19.4 Thông tin điển hình về yêu cầu điều khiển cấp áp do nhà sản xuất vỏ thiết bị cung cấp"

HEAD194_EN = [
    "",
    "Minimum over-pressure exceeded (No)",
    "Minimum over-pressure exceeded (Yes)",
    "Maximum over-pressure exceeded (No)",
    "Maximum over-pressure exceeded (Yes)",
    "Purge flow exceeded (No)",
    "Purge flow exceeded (Yes)",
    "Purge time exceeded (No)",
    "Purge time exceeded (Yes)",
]
HEAD194_VI = [
    "",
    "Vượt quá áp suất dương tối thiểu (Không)",
    "Vượt quá áp suất dương tối thiểu (Có)",
    "Vượt quá áp suất dương tối đa (Không)",
    "Vượt quá áp suất dương tối đa (Có)",
    "Vượt quá lưu lượng cấp áp (Không)",
    "Vượt quá lưu lượng cấp áp (Có)",
    "Vượt quá thời gian cấp áp (Không)",
    "Vượt quá thời gian cấp áp (Có)",
]

ROWS194_EN = [
    ["Initial state before Purging commences", "X", "", "X", "", "X", "", "X", ""],
    ["Minimum conditions For purge timing to start (Notes 1 and 2)", "", "X", "X", "", "", "X", "X", ""],
    ["Minimum conditions for normal operation to start (Electrical Apparatus to be Energized) (Notes 2, 3 and 4)", "", "X", "X", "", "", "X", "", "X"],
]
ROWS194_VI = [
    ["Trạng thái ban đầu trước khi Cấp áp bắt đầu", "X", "", "X", "", "X", "", "X", ""],
    ["Điều kiện tối thiểu Để bắt đầu tính thời gian cấp áp (Ghi chú 1 và 2)", "", "X", "X", "", "", "X", "X", ""],
    ["Điều kiện tối thiểu để bắt đầu chế độ hoạt động bình thường (Thiết bị điện Được Cấp điện) (Ghi chú 2, 3 và 4)", "", "X", "X", "", "", "X", "", "X"],
]

NOTE194_EN = (
    "<b>Notes:</b><br>1 If at any time during the purge the flowrate or minimum overpressure "
    "fall below the limit specified, the purge cycle must return to its start."
    "<br>2 If at any time the maximum overpressure limit is exceeded, the purge cycle or "
    "pressurization system should return to the initial state."
    "<br>3 If when the enclosure is in normal operation the pressure or continuous flow of "
    "protective gas falls below the specified minimum the enclosure must return to its initial state"
)
NOTE194_VI = (
    "<b>Ghi chú:</b><br>1 Nếu vào bất kỳ thời điểm nào trong quá trình cấp áp, lưu lượng hoặc "
    "áp suất dương tối thiểu giảm xuống dưới giới hạn quy định, chu trình cấp áp phải quay lại từ đầu."
    "<br>2 Nếu vào bất kỳ thời điểm nào vượt quá giới hạn áp suất dương tối đa, chu trình cấp áp "
    "hoặc hệ thống cấp áp phải trở về trạng thái ban đầu."
    "<br>3 Nếu khi vỏ thiết bị đang ở chế độ hoạt động bình thường, áp suất hoặc dòng liên tục "
    "của khí bảo vệ giảm xuống dưới mức tối thiểu quy định thì vỏ thiết bị phải trở về trạng thái ban đầu"
)

CAPTION195_EN = "Table 19.5 Alarm and shut-down requirements for pressurized enclosures without internal releases"
CAPTION195_VI = "Bảng 19.5 Yêu cầu báo động và ngắt thiết bị đối với vỏ được cấp áp không có phát thải bên trong"

HEAD195_EN = [
    "Classification of area of installation",
    "Enclosure contains apparatus Suitable for use in Zone 2 without pressurization",
    "Enclosure contains apparatus not suitable for use in Zone 2 without pressurization",
]
HEAD195_VI = [
    "Phân loại vùng lắp đặt",
    "Vỏ chứa thiết bị phù hợp sử dụng ở Vùng 2 mà không cần cấp áp",
    "Vỏ chứa thiết bị không phù hợp sử dụng ở Vùng 2 mà không cần cấp áp",
]

ROWS195_EN = [
    ["Zone 1", "Alarm (Note)", "Alarm and isolation"],
    ["Zone 2", "No action", "Alarm (Note)"],
]
ROWS195_VI = [
    ["Vùng 1", "Báo động (Ghi chú)", "Báo động và cô lập"],
    ["Vùng 2", "Không có tác động", "Báo động (Ghi chú)"],
]

NOTE195_EN = "<b>Note:</b> Only valid in the short term. If situation persists then isolation will be required."
NOTE195_VI = "<b>Ghi chú:</b> Chỉ có giá trị trong thời gian ngắn. Nếu tình trạng kéo dài thì sẽ phải cô lập."

CAPTION196_EN = "Table 19.6 Alarm and shut-down requirements for enclosures with internal sources of release"
CAPTION196_VI = "Bảng 19.6 Yêu cầu báo động và ngắt thiết bị đối với vỏ có nguồn phát thải bên trong"

HEAD196_EN = [
    "Internal release description",
    "Enclosure is in Zone 1 and contains: Zone 2 Protected",
    "Enclosure is in Zone 1 and contains: Non-protected",
    "Enclosure is in Zone 2 and contains: Zone 2 Protected",
    "Enclosure is in Zone 2 and contains: Non-protected",
]
HEAD196_VI = [
    "Mô tả phát thải bên trong",
    "Vỏ ở Vùng 1 và chứa: Được bảo vệ Vùng 2",
    "Vỏ ở Vùng 1 và chứa: Không được bảo vệ",
    "Vỏ ở Vùng 2 và chứa: Được bảo vệ Vùng 2",
    "Vỏ ở Vùng 2 và chứa: Không được bảo vệ",
]

ROWS196_EN = [
    ["No normal release and limited abnormal release", "Alarm (Note)", "Alarm and isolate", "No action", "Alarm (Note)"],
    ["No normal release and unlimited abnormal release", "Alarm (Note)", "Alarm and Isolate", "No action", "Alarm (Note)"],
    ["Limited normal and abnormal release", "alarm (Note)", "Alarm and isolate", "Alarm (Note)", "Alarm and isolate"],
    ["Limited normal release and unlimited abnormal release", "Alarm (Note)", "Alarm and isolate", "Alarm (Note)", "Alarm and isolate"],
]
ROWS196_VI = [
    ["Không có phát thải thông thường và phát thải bất thường hạn chế", "Báo động (Ghi chú)", "Báo động và cô lập", "Không có tác động", "Báo động (Ghi chú)"],
    ["Không có phát thải thông thường và phát thải bất thường không hạn chế", "Báo động (Ghi chú)", "Báo động và Cô lập", "Không có tác động", "Báo động (Ghi chú)"],
    ["Có phát thải thông thường hạn chế và phát thải bất thường", "báo động (Ghi chú)", "Báo động và cô lập", "Báo động (Ghi chú)", "Báo động và cô lập"],
    ["Có phát thải thông thường hạn chế và phát thải bất thường không hạn chế", "Báo động (Ghi chú)", "Báo động và cô lập", "Báo động (Ghi chú)", "Báo động và cô lập"],
]

NOTE196_EN = (
    "<b>Note:</b> Although it is permitted to maintain the apparatus energized this is a short "
    "term relaxation only and if the pressurization is not quickly reinstated isolation is also, "
    "necessary particularly where normal releases occur"
)
NOTE196_VI = (
    "<b>Ghi chú:</b> Mặc dù được phép duy trì thiết bị ở trạng thái có điện, đây chỉ là sự nới "
    "lỏng tạm thời trong thời gian ngắn và nếu không khôi phục nhanh chóng việc cấp áp thì việc "
    "cô lập cũng, là cần thiết, đặc biệt là nơi xảy ra các lần thoát khí thông thường"
)
