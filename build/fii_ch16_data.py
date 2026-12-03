# -*- coding: utf-8 -*-
"""Shared data for FII Unit 16 (Gas Chromatography)."""

PAGES_SRC = 6
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Gas Chromatography"
TITLE_VI = "Sắc ký khí"

HI_EN = [
    "What are packed bed column and open tubular column?",
    "What are the different partition forces that are present between the solutes?",
    "Terms like partition co-efficient, retention time, selectivity factor, etc.",
    "Quantitative analysis of chromatogram.",
    "Different equipments and different operation techniques used in gas and liquid chromatography.",
    "Different detectors used in chromatography, their purpose, and their classification.",
]
HI_VI = [
    "Cột nhồi và cột mở dạng ống là gì?",
    "Những lực phân bố nào tồn tại giữa các chất tan?",
    "Các thuật ngữ như hệ số phân bố, thời gian lưu, hệ số chọn lọc, v.v.",
    "Phân tích định lượng sắc đồ.",
    "Các thiết bị và kỹ thuật vận hành khác nhau trong sắc ký khí và sắc ký lỏng.",
    "Các đầu dò khác nhau dùng trong sắc ký, mục đích và phân loại của chúng.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "sắc ký khí · cột nhồi · cột mao quản · pha động · pha tĩnh · "
                "hệ số phân bố · thời gian lưu · hệ số lưu · hệ số chọn lọc · "
                "sắc đồ · đầu dò dẫn nhiệt · đầu dò ion hóa ngọn lửa · "
                "sắc ký lỏng · hệ thống cấp dung môi</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> gas chromatography · "
            "packed bed column · open tubular column · mobile phase · stationary phase · "
            "partition co-efficient · retention time · retention factor · selectivity factor · "
            "chromatogram · thermal conductivity detector · flame ionisation detector · "
            "liquid chromatography · solvent delivery system</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 249 là trang mở đầu chương mang số 16. Chương có 12 tiêu đề "
            "đánh số, 3 hình, 4 dòng phương trình trình bày riêng không mang số, "
            "0 bảng, 0 bài toán và 0 tài liệu tham khảo. Lớp văn bản làm phẳng một "
            "số nhãn hình; bản dựng khôi phục nhãn từ ảnh trang, trong đó trang in "
            "viết ‘stationary phase’ chứ không phải ‘stationery phase’ như OCR. "
            "Giữ nguyên cách viết ‘pressurised’, ‘ionisation’, ‘co-efficient’, "
            "‘gas–solid’, ‘Gas–liquid’, ‘Diatomaceous Earth’, ‘equipments’, "
            "‘competitors products’, ‘delectability’, ‘quantisation’, các giá trị "
            "‘1.6–9.5 mm’, ‘50–150 m’, ‘0.25 mm’, ‘1 micron’, ‘1–10 μl’, "
            "‘0.5–10 ml’, ‘20 μl’, ‘20%’, cùng ký hiệu K′, t<sub>R</sub>, "
            "t<sub>M</sub> và α. Không có kí tự CJK, dấu &amp; trần hay thực thể đặt tên."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.249 is the "
        "chapter opener carrying chapter number 16. The chapter has 12 numbered "
        "headings, 3 figures, 4 displayed equation lines with no numbers, no tables, "
        "no problems and no references. The text layer flattens some figure labels; "
        "the build restores them from the page images, where the printed wording is "
        "‘stationary phase’ rather than the OCR error ‘stationery phase’. Retained: "
        "‘pressurised’, ‘ionisation’, ‘co-efficient’, ‘gas–solid’, ‘Gas–liquid’, "
        "‘Diatomaceous Earth’, ‘equipments’, ‘competitors products’, "
        "‘delectability’, ‘quantisation’, the values ‘1.6–9.5 mm’, ‘50–150 m’, "
        "‘0.25 mm’, ‘1 micron’, ‘1–10 μl’, ‘0.5–10 ml’, ‘20 μl’, ‘20%’, and "
        "the notation K′, t<sub>R</sub>, t<sub>M</sub> and α. There are no CJK "
        "characters, bare ampersands or named entities."
    )
