# -*- coding: utf-8 -*-
"""Shared data for FII Unit 11 (Ultrasonic Sensors)."""

PAGES_SRC = 10
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Ultrasonic Sensors"
TITLE_VI = "Cảm biến siêu âm"

HI_EN = [
    "The equivalent circuit of ultrasonic transmitter.",
    "The characteristics of transmitter.",
    "Why is it easy to launch ultrasonic wave in metal or liquid rather than in air?",
]
HI_VI = [
    "Mạch tương đương của bộ phát siêu âm.",
    "Đặc tính của bộ phát.",
    "Vì sao sóng siêu âm dễ truyền trong kim loại hoặc chất lỏng hơn trong không khí?",
]

TABLE111 = (
    ("Interface", "α<sub>R</sub>", "α<sub>T</sub>"),
    [
        ("Quartz/Steel", "0.27", "0.73"),
        ("Quartz/Water", "0.67", "0.33"),
        ("Quartz/Air", "1.00", "1.1 × 10<sup>−4</sup>"),
    ],
    "Table 11.1 Values of αR and αT for different interfaces",
)


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "bộ phát siêu âm · hiệu ứng áp điện thuận và nghịch · "
                "trở kháng đặc trưng · hệ số phản xạ và hệ số truyền qua · "
                "kỹ thuật phản hồi xung · cơ sở thời gian · đo mức · "
                "phát hiện vết nứt · cảm biến Doppler · lưu lượng kế máu</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> "
            "ultrasonic transmitter · direct and inverse piezoelectric effects · "
            "characteristic impedance · reflection and transmission coefficients · "
            "pulse echo technique · time base · level measurement · crack detection · "
            "Doppler sensor · blood flowmeter</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 193 là trang mở đầu chương mang số 11. Chương có 14 hình, "
            "một bảng (11.1) và 23 dòng phương trình trình bày riêng. Lớp văn bản "
            "làm phẳng chỉ số, phân số và căn, đồng thời phát ra ký tự điều khiển "
            "trong phần Doppler; bản dựng khôi phục ký hiệu in từ ảnh trang. "
            "Hình 11.12 giữ chú thích in ‘8.0 MHz ± Δf’ thay vì bản sao lỗi của "
            "lớp văn bản, và trang in 182 giữ ‘as c ≫ u’. Bảng 11.1 giữ giá trị in "
            "của Quartz/Air là 1.00 và 1.1 × 10−4 dù tổng không bằng một. Giữ ký "
            "hiệu vận tốc ẋ = u = x, nhãn trở kháng ZG và ZᴹIN, αR, αT cùng TR. "
            "Không có bài toán hay tài liệu tham khảo ở cuối chương. Mọi dấu &amp; "
            "đều được thoát; không có ký tự CJK, dấu &amp; trần hay thực thể đặt tên."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.193 is the "
        "chapter opener carrying chapter number 11. The chapter has 14 figures, "
        "one table (11.1) and 23 displayed equation lines. The text layer flattens "
        "subscripts, fractions and square roots and emits a control character in the "
        "Doppler section; the build restores printed notation from the page images. "
        "Fig. 11.12 keeps the printed annotation ‘8.0 MHz ± Δf’ against the raw-text "
        "duplicate, and p.182 keeps ‘as c ≫ u’. Table 11.1 keeps the printed "
        "Quartz/Air values 1.00 and 1.1 × 10−4 even though they do not sum to one. "
        "The velocity notation ẋ = u = x, the impedance labels ZG and ZᴹIN, αR, αT "
        "and TR are retained. No problems or references end this chapter. All "
        "ampersands are escaped; there are no CJK characters, bare ampersands, named "
        "entities or Spanish guard words."
    )
