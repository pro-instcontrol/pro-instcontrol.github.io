# -*- coding: utf-8 -*-
"""Shared data for FII Unit 14 (pH and Viscosity Measurement)."""

PAGES_SRC = 10
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "pH and Viscosity Measurement"
TITLE_VI = "Đo pH và độ nhớt"

HI_EN = [
    "The constructional details of electrodes for pH probe.",
    "Absolute and kinematic viscosity.",
    "Industrial technique of measurement of viscosity.",
]
HI_VI = [
    "Chi tiết cấu tạo của các điện cực trong đầu dò pH.",
    "Độ nhớt tuyệt đối và độ nhớt động học.",
    "Kĩ thuật công nghiệp đo độ nhớt.",
]

PROBLEM_EN = [
    "In order to calculate the pH the following arrangement has been made. A pH "
    "electrode is connected through a shielded cable to a non-inverting amplifier "
    "as shown in the Figure 14.10. The input resistance of the non-inverting "
    "amplifier is given by the expression below, where A₀ is the open-loop gain "
    "and Rᵢ is the input resistance of op-amp. Find the output voltage V₀ of the "
    "circuit when a 225 mV signal is generated at the electrode.",
]
PROBLEM_VI = [
    "Để tính pH người ta bố trí mạch như sau. Một điện cực pH được nối qua cáp "
    "che chắn vào bộ khuếch đại không đảo như Hình 14.10. Trở kháng đầu vào của "
    "bộ khuếch đại không đảo được cho bởi biểu thức dưới đây, trong đó A₀ là hệ "
    "số khuếch đại hở vòng và Rᵢ là điện trở đầu vào của op-amp. Hãy tìm điện áp "
    "ra V₀ của mạch khi điện cực phát tín hiệu 225 mV.",
]

DATA_EN = [
    "Resistance of the electrode = 10⁸ Ω",
    "Resistance (leakage) of the shielded cable = 2 × 10⁸",
    "A₀ = 10⁵",
    "Rᵢ = 10⁶ Ω",
    "R_F = 2 kΩ",
    "R₁ = 1 kΩ",
]
DATA_VI = [
    "Điện trở của điện cực = 10⁸ Ω",
    "Điện trở (rò rỉ) của cáp che chắn = 2 × 10⁸",
    "A₀ = 10⁵",
    "Rᵢ = 10⁶ Ω",
    "R_F = 2 kΩ",
    "R₁ = 1 kΩ",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "pH · độ axit · độ kiềm · điện cực thủy tinh · điện cực tham chiếu calomel · "
                "đầu dò pH kết hợp · dung dịch đệm · mối nối lỏng · bù nhiệt độ · "
                "độ nhớt tuyệt đối · độ nhớt động học · ứng suất cắt · gradient vận tốc · "
                "phương pháp trục đồng tâm · phương pháp chảy mao dẫn · viscosimeter Saybolt</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> pH · acidity · alkalinity · "
            "glass electrode · calomel reference electrode · combined pH probe · buffer "
            "solution · liquid junction · temperature compensation · absolute viscosity · "
            "kinematic viscosity · shear stress · velocity gradient · rotating concentric "
            "cylinders · capillary flow · Saybolt viscosimeter</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 223 là trang mở đầu chương mang số 14. Chương có 10 hình, "
            "1 bảng với 11 dòng, 19 dòng phương trình trình bày riêng (11 dòng mang "
            "số 14.1 đến 14.11), một bài toán ở cuối chương và không có tài liệu "
            "tham khảo. Lớp văn bản làm phẳng mọi phương trình và một số nhãn hình; "
            "bản dựng khôi phục kí hiệu in từ ảnh trang. Giữ nguyên ‘R = 8314 J/kgmolK’, "
            "‘F = 9.647 × 10⁷ C/kgmol’, "
            "‘C_R = 1.0 for 1 N HCl’, ‘V₀ = −1.98 × 10⁻⁴ T in pH units’, cách viết "
            "‘dV/dy’ ở phương trình 14.5 nhưng ‘dv/dy’ ở 14.3, ‘Analog device AD 5449 "
            "op-amp’, ‘Saybolt viscosimeter’ và các kích thước ‘8.65 cm for 60 ml’, "
            "‘2.975’, ‘8.8 cm’, ‘0.9 cm’, ‘2.46 cm’. Bài toán dùng đề mục số ít "
            "‘Problem’ với một bài duy nhất. Không có kí tự CJK, dấu &amp; trần hay "
            "thực thể đặt tên."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.223 is the "
        "chapter opener carrying chapter number 14. The chapter has 10 figures, "
        "one table with 11 rows, 19 displayed equation lines (11 numbered 14.1 "
        "through 14.11), one end-of-chapter problem and no references. The text "
        "layer flattens every equation and several figure labels; the build "
        "restores printed notation from the page images. Retained as printed: "
        "‘R = 8314 J/kgmolK’, ‘F = 9.647 × 10⁷ C/kgmol’, ‘C_R = 1.0 for 1 N HCl’, "
        "‘V₀ = −1.98 × 10⁻⁴ T in pH units’, ‘dV/dy’ in Eq. 14.5 against ‘dv/dy’ in "
        "Eq. 14.3, ‘Analog device AD 5449 op-amp’, the spelling ‘Saybolt "
        "viscosimeter’, and the dimensions ‘8.65 cm for 60 ml’, ‘2.975’, ‘8.8 cm’, "
        "‘0.9 cm’ and ‘2.46 cm’. The end heading is the singular ‘Problem’ with one "
        "problem. There are no CJK characters, bare ampersands or named entities."
    )
