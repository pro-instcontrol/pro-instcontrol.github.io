# -*- coding: utf-8 -*-
"""Shared data for FII Unit 13 (Optoelectronic Sensors)."""

PAGES_SRC = 14
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Optoelectronic Sensors"
TITLE_VI = "Cảm biến quang điện"

HI_EN = [
    "Principle of photoconductivity.",
    "Some applications of photodiode in measurement systems.",
    "How does light travel in optical fibre.",
    "Fibre optic switches.",
    "Intrinsic fibre optic sensors.",
    "Extrinsic fibre optic sensors.",
]
HI_VI = [
    "Nguyên lí của quang dẫn.",
    "Một số ứng dụng của diode quang trong hệ thống đo.",
    "Ánh sáng truyền đi thế nào trong sợi quang.",
    "Công tắc sợi quang.",
    "Cảm biến sợi quang nội tại.",
    "Cảm biến sợi quang ngoại tại.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "quang dẫn · diode quang · dòng quang · sợi quang · lõi · vỏ bọc · "
                "phản xạ toàn phần · suy hao · tán sắc chế độ · công tắc sợi quang · "
                "cảm biến nội tại · cảm biến ngoại tại · điều chế cường độ · "
                "điều chế pha · điều chế bước sóng</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> photoconductivity · "
            "photodiode · photocurrent · optical fibre · core · cladding · total "
            "internal reflection · attenuation · modal dispersion · fibre optic "
            "switch · intrinsic sensor · extrinsic sensor · intensity modulation · "
            "phase modulation · wavelength modulation</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 209 là trang mở đầu chương mang số 13. Chương có 15 hình, "
            "16 dòng phương trình trình bày riêng (chỉ dòng đầu của định luật Snell "
            "mang số (13.1)), 0 bảng, 0 bài toán và 0 tài liệu tham khảo. Lớp văn "
            "bản làm phẳng mọi biểu thức và nhãn hình; bản dựng khôi phục kí hiệu "
            "in từ ảnh trang. Giữ nguyên các giá trị in ‘C = 10 pF’, ‘R = 50 MΩ’, "
            "‘r = 100 Ω’, nhãn bất thường ‘Dart current’, cách viết ‘Cds "
            "(cadmium sulphide)’, tiêu đề ‘Fiber Optic Transmitter’ và đẳng thức "
            "kép ‘sin αc = sin α0 = (n1/n0) sin α1’. Tên Figure 13.6 được viết "
            "‘Cables, transmitter, and receiver’ không có dấu chấm trong nguyên "
            "bản; chú thích của bản dựng thêm dấu chấm theo quy ước. Giữ nguyên "
            "‘over distances of up to 1 m’ và các thông số ±0.02g ở ±5g, ±2% đến "
            "100g, độ phân giải 20 μm từ tám thanh công đòn đo biến dạng. Không có "
            "kí tự CJK, dấu &amp; trần hay thực thể đặt tên."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.209 is the "
        "chapter opener carrying chapter number 13. The chapter has 15 figures, "
        "16 displayed equation lines (only the first Snell-law line carries the "
        "printed number (13.1)), no tables, no problems and no references. The "
        "text layer flattens every equation and figure label; the build restores "
        "printed notation from the page images. Retained as printed: ‘C = 10 pF’, "
        "‘R = 50 MΩ’, ‘r = 100 Ω’, the odd label ‘Dart current’, ‘Cds (cadmium "
        "sulphide)’, the heading ‘Fiber Optic Transmitter’ and the double equality "
        "‘sin αc = sin α0 = (n1/n0) sin α1’. The printed Figure 13.6 caption "
        "‘Cables, transmitter, and receiver’ has no period; our caption adds one "
        "by house style. Also retained: ‘over distances of up to 1 m’ and the "
        "accuracy values ±0.02g at ±5g, ±2% up to 100g, and 20 μm resolution from "
        "eight strain-gauged cantilever beams. There are no CJK characters, bare "
        "ampersands or named entities."
    )
