# -*- coding: utf-8 -*-
"""Shared data for FII Unit 17 (Pollution Measurement)."""

PAGES_SRC = 6
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Pollution Measurement"
TITLE_VI = "Đo ô nhiễm"

HI_EN = [
    "Principal pollutants in the atmosphere.",
    "Detection and measurement techniques.",
    "Gas detection based on optical filter.",
    "Colour code of air quality index.",
]
HI_VI = [
    "Các chất ô nhiễm chính trong khí quyển.",
    "Kỹ thuật phát hiện và đo.",
    "Phát hiện khí dựa trên bộ lọc quang học.",
    "Mã màu của chỉ số chất lượng không khí.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "ô nhiễm không khí · lấy mẫu · dây chuyền lấy mẫu · khí dung · "
                "hấp phụ · hấp thụ · đầu dò dẫn nhiệt · phát quang hóa học · "
                "sắc ký ion hóa ngọn lửa · phân xạ quang phổ huỳnh quang · "
                "chỉ số chất lượng không khí · nefelometer</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> air pollution · "
            "sample collection · sampling train · aerosol · adsorption · absorption · "
            "non-dispersive infra-red · chemiluminescence · flame ionisation detector · "
            "fluorescence spectroscopy · ozone · air quality index · Nephelometer</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 255 là trang mở đầu chương mang số 17. Chương có 12 tiêu đề "
            "đánh số, 0 hình, 4 dòng phương trình trình bày riêng không mang số, "
            "3 bảng (17.1–17.3), 0 bài toán và 0 tài liệu tham khảo. Giữ nguyên "
            "cách viết ‘photospectrometry’, ‘non-dispersive infra-red’, "
            "‘re-liberate’, ‘electro chemical analysis’, ‘self-reproducing–type’, "
            "‘co-existent’, ‘exited state’, ‘analyzer’s separate’, ‘colour’, các "
            "giá trị ‘10–70 mg/m³’, ‘120 mg/m³’, ‘0.003 to 0.03 m³/min’, "
            "‘3–15 μm’, ‘4.67 μm’, ‘253.7 nm’, ‘235 Mm⁻¹’, ‘20 km’, ‘PM 10’, "
            "‘50 μg/m³’, cùng kí hiệu NO<sub>x</sub>, NO<sub>2</sub><sup>*</sup>, "
            "CH<sup>*</sup> và e<sup>−</sup>. Bản in nêu ‘four major pollutants’ "
            "rồi lại nói ‘five pollutants’; bảng 17.3 ghi 51–100 là ‘Marginal’ "
            "trong khi đoạn văn ghi ‘moderate’. Không có kí tự CJK, dấu &amp; trần "
            "hay thực thể đặt tên."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.255 is the "
        "chapter opener carrying chapter number 17. The chapter has 12 numbered "
        "headings, no figures, 4 displayed equation lines with no numbers, three "
        "tables (17.1–17.3), no problems and no references. Retained: "
        "‘photospectrometry’, ‘non-dispersive infra-red’, ‘re-liberate’, "
        "‘electro chemical analysis’, ‘self-reproducing–type’, ‘co-existent’, "
        "‘exited state’, ‘analyzer’s separate’, ‘colour’, the values "
        "‘10–70 mg/m³’, ‘120 mg/m³’, ‘0.003 to 0.03 m³/min’, ‘3–15 μm’, "
        "‘4.67 μm’, ‘253.7 nm’, ‘235 Mm⁻¹’, ‘20 km’, ‘PM 10’, ‘50 μg/m³’, "
        "and the notation NO<sub>x</sub>, NO<sub>2</sub><sup>*</sup>, "
        "CH<sup>*</sup> and e<sup>−</sup>. The print says ‘four major "
        "pollutants’ and later ‘five pollutants’; Table 17.3 calls 51–100 "
        "‘Marginal’ while the paragraph calls it ‘moderate’. There are no CJK "
        "characters, bare ampersands or named entities."
    )
