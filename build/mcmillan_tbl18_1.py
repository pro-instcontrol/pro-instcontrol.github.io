# -*- coding: utf-8 -*-
"""Table 18.1 of McMillan Chapter 18 — choice of termination glands.

Transcribed from the authoritative render of printed p. 523 / PDF p. 544.
The printed table has one question column and eight unlabelled answer columns;
the final SOLUTION row maps them to A, B, C, C, C, D, D, D. Notes A-D are
retained verbatim in EN and translated in VI. No printed error is corrected:
the `sub-group IIC` question has no question mark.
"""

CAPTION181_EN = "Table 18.1 Choice of termination glands for cables used in flameproof enclosures"
CAPTION181_VI = (
    "Bảng 18.1 Lựa chọn đầu nối cáp dùng trong vỏ chống cháy · "
    "tám cột đáp án không có tiêu đề, hàng SOLUTION cho biết phương án A–D"
)

HEAD181_EN = ["Question"] + [""] * 8
HEAD181_VI = ["Câu hỏi"] + [""] * 8

ROWS181_EN = [
    ["Is the apparatus certified with integral entry devices?", "Yes", "No", "No", "No", "No", "No", "No", "No"],
    ["Is the cable mineral insulated?", "N/A", "Yes", "No", "No", "No", "No", "No", "No"],
    ["Is the cable extruded bedded with non-hygroscopic fillers?", "N/A", "N/A", "No", "Yes", "Yes", "Yes", "Yes", "Yes"],
    ["Does the enclosure contain an ignition source?", "N/A", "N/A", "N/A", "Yes", "Yes", "No", "Yes", "Yes"],
    ["Is the risk associated with sub-group IIC", "N/A", "N/A", "N/A", "Yes", "No", "N/A", "No", "No"],
    ["Is installation in Zone 1 (not Zone 2)?", "N/A", "N/A", "N/A", "N/A", "Yes", "N/A", "No", "Yes"],
    ["Is the enclosure free volume greater than two litres?", "N/A", "N/A", "N/A", "N/A", "Yes", "N/A", "N/A", "No"],
    ["SOLUTION", "A", "B", "C", "C", "C", "D", "D", "D"],
]

ROWS181_VI = [
    ["Thiết bị có được chứng nhận với đầu vào tích hợp không?", "Có", "Không", "Không", "Không", "Không", "Không", "Không", "Không"],
    ["Cáp có phải cáp khoáng không?", "KAD", "Có", "Không", "Không", "Không", "Không", "Không", "Không"],
    ["Cáp có phải loại bọc đùn với vật liệu độn không hút ẩm không?", "KAD", "KAD", "Không", "Có", "Có", "Có", "Có", "Có"],
    ["Vỏ có chứa nguồn gây cháy không?", "KAD", "KAD", "KAD", "Có", "Có", "Không", "Có", "Có"],
    ["Rủi ro có liên quan đến nhóm phụ IIC không", "KAD", "KAD", "KAD", "Có", "Không", "KAD", "Không", "Không"],
    ["Lắp đặt có ở Vùng 1 (không phải Vùng 2) không?", "KAD", "KAD", "KAD", "KAD", "Có", "KAD", "Không", "Có"],
    ["Thể tích tự do của vỏ có lớn hơn hai lít không?", "KAD", "KAD", "KAD", "KAD", "Có", "KAD", "KAD", "Không"],
    ["GIẢI PHÁP", "A", "B", "C", "C", "C", "D", "D", "D"],
]

NOTE181_EN = (
    "<b>Notes:</b><br>A Use the cable specified in the apparatus certification or approval "
    "as appropriate for such use and no other.<br>B Use glands for mineral insulated cable "
    "which have also been certified or approved for use with flameproof enclosures. (mineral "
    "insulated cable has solid interstices by its very construction.)<br>C Use a compound-filled "
    "stopper box (Fig. 18.8) or a certified or approved flameproof gland containing a compound "
    "seal (Fig. 18.16).<br>D Use a certified or approved flameproof compression gland "
    "(see Fig. 18.4)."
)
NOTE181_VI = (
    "<b>Ghi chú:</b><br>A Dùng đúng loại cáp được quy định trong chứng nhận hoặc phê duyệt của "
    "thiết bị cho mục đích đó, không dùng loại khác.<br>B Dùng đầu nối cho cáp khoáng cũng đã "
    "được chứng nhận hoặc phê duyệt để dùng với vỏ chống cháy. (Cáp khoáng về cấu tạo đã có các "
    "khe hở bên trong được lấp đặc.)<br>C Dùng hộp chặn đầy hợp chất (Hình 18.8) hoặc đầu nối "
    "chống cháy đã được chứng nhận/phê duyệt có lớp kín bằng hợp chất (Hình 18.16).<br>D Dùng đầu "
    "nối ép chống cháy đã được chứng nhận hoặc phê duyệt (xem Hình 18.4)."
)
