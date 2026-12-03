# -*- coding: utf-8 -*-
"""Shared data for FII Unit 18 (Smart Sensors)."""

PAGES_SRC = 6
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Smart Sensors"
TITLE_VI = "Cảm biến thông minh"

HI_EN = [
    "What is meant by smart sensors?",
    "Difference between integrated and smart sensors.",
    "Some different fields of application of smart sensor.",
]
HI_VI = [
    "Cảm biến thông minh là gì?",
    "Sự khác nhau giữa cảm biến tích hợp và cảm biến thông minh.",
    "Một số lĩnh vực ứng dụng khác nhau của cảm biến thông minh.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "cảm biến tích hợp · cảm biến thông minh · cảm biến trí tuệ · "
                "mạch điều hòa tín hiệu · bộ tiền xử lý · bộ xử lý · "
                "chức năng logic · tự hiệu chuẩn · tự kiểm tra · BIST · "
                "đa cảm biến · truyền thông · mạng nơ-ron nhân tạo · "
                "mũi điện tử · cảm biến quang thông minh</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> integrated sensor · "
            "smart sensor · intelligent sensor · signal conditioning circuit · "
            "preprocessor · processing unit · logical function · self-calibration · "
            "self-testing · BIST · multisensing · communication · artificial neural "
            "network · electronic nose · smart optical sensor</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 261 là trang mở đầu chương mang số 18. Chương có 8 tiêu đề "
            "đánh số, 4 hình (18.1–18.4), 1 dòng phương trình trình bày riêng "
            "không mang số, 0 bảng, 0 bài toán và 0 tài liệu tham khảo. Thư mục "
            "tài liệu bắt đầu ở PDF trang 267 thuộc toàn sách, không thuộc chương "
            "này. Giữ nguyên cách viết ‘senor system’, ‘digitalised’, "
            "‘femto farads’, ‘application specific integrated circuit (ASIC)’, "
            "‘system-on-chip (SOC)’, ‘Built-in Self-Test (BIST)’, ‘device under "
            "test (DUT)’, ‘4 to 20 mA’, ‘Charge-coupled device (CCD)’, ‘Bulk "
            "CMOS’, ‘Silicon-on-insulator (SOI)’, ‘null voltage’, ‘common bus’ "
            "và ‘crisp or fuzzy data’. Phương trình được giữ dạng "
            "V<sub>ref</sub> = V<sub>0</sub>[1 + α<sub>v</sub>(T − "
            "T<sub>0</sub>)]. Không có kí tự CJK, dấu &amp; trần hay thực thể đặt tên."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.261 is the "
        "chapter opener carrying chapter number 18. The chapter has 8 numbered "
        "headings, 4 figures (18.1–18.4), 1 displayed equation line with no number, "
        "no tables, no problems and no chapter references. The bibliography "
        "beginning at PDF p.267 belongs to the whole book and is not part of this "
        "chapter. Retained: ‘senor system’, ‘digitalised’, ‘femto farads’, "
        "‘application specific integrated circuit (ASIC)’, ‘system-on-chip (SOC)’, "
        "‘Built-in Self-Test (BIST)’, ‘device under test (DUT)’, ‘4 to 20 mA’, "
        "‘Charge-coupled device (CCD)’, ‘Bulk CMOS’, ‘Silicon-on-insulator (SOI)’, "
        "‘null voltage’, ‘common bus’ and ‘crisp or fuzzy data’. The displayed "
        "equation is retained as V<sub>ref</sub> = V<sub>0</sub>[1 + "
        "α<sub>v</sub>(T − T<sub>0</sub>)]. There are no CJK characters, bare "
        "ampersands or named entities."
    )
