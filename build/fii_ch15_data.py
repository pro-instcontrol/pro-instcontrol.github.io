# -*- coding: utf-8 -*-
"""Shared data for FII Unit 15 (Dissolved Oxygen Sensors)."""

PAGES_SRC = 16
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Dissolved Oxygen Sensors"
TITLE_VI = "Cảm biến oxy hòa tan"

HI_EN = [
    "Working principle of dissolved oxygen sensor.",
    "Electrodes of the dissolved oxygen probe.",
    "One-layer and three-layer models of electrode.",
    "Reaction at anode and at cathode of the electrode.",
    "Different electrodes and their construction.",
    "Instrumentation.",
    "Calibration of electrodes.",
]
HI_VI = [
    "Nguyên lí hoạt động của cảm biến oxy hòa tan.",
    "Các điện cực của đầu dò oxy hòa tan.",
    "Mô hình electrode một lớp và ba lớp.",
    "Phản ứng tại anôt và catôt của điện cực.",
    "Các loại điện cực khác nhau và cấu tạo của chúng.",
    "Mạch đo và điều kiện tín hiệu.",
    "Hiệu chuẩn điện cực.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "oxy hòa tan · đầu dò phủ màng · điện cực phân cực · điện cực galvanic · "
                "đồ thị phân cực · catôt · anôt · chất điện giải · màng · độ thấm oxy · "
                "độ khuếch tán · mô hình một lớp · mô hình ba lớp · dòng dư · "
                "hiệu chuẩn theo phần trăm bão hòa · áp suất riêng · hệ số Bunsen</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> dissolved oxygen · "
            "membrane-covered probe · polarographic electrode · galvanic electrode · "
            "polarogram · cathode · anode · electrolyte · membrane · oxygen permeability · "
            "diffusivity · one-layer model · three-layer model · residual current · "
            "percentage-saturation calibration · partial pressure · Bunsen coefficient</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 233 là trang mở đầu chương mang số 15. Chương có 10 hình, "
            "31 dòng phương trình trình bày riêng (20 dòng mang số 15.1 đến 15.20), "
            "0 bảng, 0 bài toán và 0 tài liệu tham khảo. Lớp văn bản làm phẳng mọi "
            "phương trình và nhiều nhãn hình; bản dựng khôi phục kí hiệu in từ ảnh "
            "trang. Giữ nguyên kí hiệu DO<sub>2</sub>, mười một phản ứng và biểu thức "
            "hiệu chuẩn không đánh số, đẳng thức bốn dòng dưới một số (15.12), kí hiệu "
            "I<sub>S</sub> viết hoa ở (15.10), dấu ≫ trong (15.15) và (15.16), các thanh "
            "trên P và T ở (15.17)–(15.20), cách viết ‘co-efficient’, ‘one-layer’ trong "
            "nội dung nhưng ‘Single-Layer’ trong tiêu đề 15.5, cùng các giá trị in "
            "‘0.6–0.8 V’, ‘25 μm Teflon’, ‘50 μm Teflon’, ‘0.2–1 μm’, ‘15% NH<sub>4</sub>OH’, "
            "‘±0.1°C’, ‘1 × 10⁻¹¹ A’, ‘7 × 10¹⁰ Ω’, ‘72 hours’, ‘22,414(760)/(1000a)’. "
            "Không có kí tự CJK, dấu &amp; trần hay thực thể đặt tên."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.233 is the "
        "chapter opener carrying chapter number 15. The chapter has 10 figures, "
        "31 displayed equation lines (20 numbered 15.1 through 15.20), no tables, "
        "no problems and no references. The text layer flattens every equation and "
        "many figure labels; the build restores printed notation from the page "
        "images. Retained: DO<sub>2</sub> notation, eleven unnumbered reaction and "
        "calibration expressions, the four-line chain under a single number (15.12), "
        "capital I<sub>S</sub> in Eq. 15.10, the ≫ signs in Eqs. 15.15–15.16, barred P "
        "and T symbols in Eqs. 15.17–15.20, the spelling ‘co-efficient’, ‘one-layer’ "
        "in the text against ‘Single-Layer’ in the heading of 15.5, and printed values "
        "‘0.6–0.8 V’, ‘25 μm Teflon’, ‘50 μm Teflon’, ‘0.2–1 μm’, ‘15% NH<sub>4</sub>OH’, "
        "‘±0.1°C’, ‘1 × 10⁻¹¹ A’, ‘7 × 10¹⁰ Ω’, ‘72 hours’ and "
        "‘22,414(760)/(1000a)’. There are no CJK characters, bare ampersands or "
        "named entities."
    )
