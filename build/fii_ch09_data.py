# -*- coding: utf-8 -*-
"""Shared data for FII Unit 9 (Signal Conditioning Circuits)."""

PAGES_SRC = 26
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Signal Conditioning Circuits"
TITLE_VI = "Mạch điều hòa tín hiệu"

HI_EN = [
    "Design equations of active filter.",
    "Inductance simulation.",
    "Choice of capacitor in a sample-and-hold circuit.",
    "A typical application of a multiplexing and de-multiplexing.",
]
HI_VI = [
    "Phương trình thiết kế bộ lọc chủ động.",
    "Mô phỏng cuộn cảm.",
    "Lựa chọn tụ điện trong mạch lấy mẫu–giữ.",
    "Ứng dụng điển hình của ghép kênh và tách kênh.",
]

TABLE91 = (
    ("Parameter", "Element"),
    [
        ("K", "R<sub>8</sub>"),
        ("ω<sub>z</sub>", "R<sub>3</sub>"),
        ("ω<sub>p</sub>", "R<sub>2</sub>"),
        ("Q<sub>p</sub>", "R<sub>1</sub>"),
        ("Q<sub>z</sub>", "R<sub>4</sub>"),
    ],
    "Table 9.1 Required variation of resistive elements for orthogonal "
    "tuning of filter parameters",
)


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "bộ lọc chủ động · cấu trúc phản hồi dương · cấu trúc phản hồi âm · "
                "bộ lọc Sallen-and-Key · chỉnh trực giao · mô phỏng cuộn cảm · "
                "bộ lọc thông thấp / thông cao / thông dải · bộ lọc trạng thái biến · "
                "mạch lấy mẫu–giữ · bộ khuếch đại logarit · bộ khuếch đại phản logarit · "
                "cổng truyền CMOS · ghép kênh và tách kênh</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> active filter · "
            "positive feedback topology · negative feedback topology · "
            "Sallen-and-Key filter · orthogonal tuning · inductance simulation · "
            "low-pass / high-pass / band-pass filter · state variable filter · "
            "sample-and-hold circuit · logarithmic amplifier · antilog amplifier · "
            "CMOS transmission gate · multiplexing and demultiplexing</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 155 là trang mở đầu chương mang số 9. Chương có 22 hình, "
            "một bảng (9.1) và nhiều phương trình trình bày riêng. Lớp văn bản "
            "đảo thứ tự mục tiêu học tập, làm rối gần như mọi biểu thức và tách "
            "nhãn linh kiện thành từng ký tự rời rạc, nên bản dựng sắp xếp lại theo "
            "thứ tự in và khôi phục ký hiệu từ ảnh trang. Giữ nguyên cách ghi tiêu "
            "đề Hình 9.3 ‘Mixed feedback topology’ dù mục 9.2.3 mang tên ‘Enhanced "
            "Negative Feedback Topology’, chú thích Hình 9.10 và 9.11 đứng trước "
            "phần nội dung tương ứng, và caption bảng 9.1 được viết có dấu cách "
            "dù lớp văn bản ghép các từ lại. Giữ nguyên các cách viết và ký hiệu "
            "‘de-multiplexing’, ‘Sallen-and-Key’, ‘MOSFET-C’, ‘transconductance’, "
            "‘orthogonal tuning’, ‘sample-and-hold’, ‘antilog’, ωz, ωp, Qp, Qz, √b "
            "cùng mọi tên linh kiện R1–R8, C1–C4. Không có bài toán hay danh "
            "sách tài liệu tham khảo ở cuối chương. Mọi dấu &amp; đều được thoát; "
            "không có ký tự CJK, dấu &amp; trần, từ cấm tiếng Tây Ban Nha hay dấu "
            "tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.155 is the "
        "chapter opener carrying chapter number 9. The chapter has 22 figures, "
        "one table (9.1) and many displayed equations. The text layer scrambles "
        "the learning objectives, garbles almost every equation and splits circuit "
        "labels into isolated characters; the build restores printed order and "
        "notation from the page images. Fig. 9.3 keeps its printed caption ‘Mixed "
        "feedback topology’ although §9.2.3 is titled ‘Enhanced Negative Feedback "
        "Topology’; Figs 9.10 and 9.11 keep captions that precede their prose; and "
        "the Table 9.1 caption is spaced as printed even though the text layer "
        "runs its words together. Keep printed spellings and symbols such as "
        "‘de-multiplexing’, ‘Sallen-and-Key’, ‘MOSFET-C’, ‘transconductance’, "
        "‘orthogonal tuning’, ‘sample-and-hold’, ‘antilog’, ωz, ωp, Qp, Qz, √b and "
        "all R1–R8 / C1–C4 designators. There are no end-of-chapter problems or "
        "references. Every ampersand is escaped. There are no CJK characters, no "
        "bare ampersands, no Spanish guard hits and no Vietnamese leakage into "
        "the English prose."
    )
