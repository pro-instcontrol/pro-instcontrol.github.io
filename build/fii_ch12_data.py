# -*- coding: utf-8 -*-
"""Shared data for FII Unit 12 (Measurement of Magnetic Field)."""

PAGES_SRC = 6
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Measurement of Magnetic Field"
TITLE_VI = "Đo trường từ"

HI_EN = [
    "The relations between various parameters such as magnetic field strength, "
    "flux density, the output voltage of the coil, total flux through the loop, "
    "etc. in case of magnetometer search coil.",
    "How parameters such as flux density, dimension of the crystal, its hall "
    "co-efficient, current density, hall voltage, etc. are related in the case of "
    "Hall-effect transducers and how to use it to measure current, flux density, "
    "power, etc.",
]
HI_VI = [
    "Các quan hệ giữa nhiều thông số như cường độ trường từ, mật độ thông lượng, "
    "điện áp đầu ra của cuộn dây, tổng thông lượng qua vòng dây, v.v. trong trường "
    "hợp cuộn dò từ kế.",
    "Cách các thông số như mật độ thông lượng, kích thước của tinh thể, hệ số "
    "Hall, mật độ dòng điện, điện áp Hall, v.v. liên quan với nhau trong trường hợp "
    "bộ chuyển đổi hiệu ứng Hall và cách dùng nó để đo dòng điện, mật độ thông "
    "lượng, công suất, v.v.",
]

PROBLEM_EN = [
    "A coil has 10 turns with a cross-sectional area of 10 cm². It rotates at a "
    "constant speed of 100 rpm. The output voltage is 80 mV. Calculate the "
    "magnetic field strength.",
    "A rotating coil has a nominal area of 1 cm² with 100 turns. The rotational "
    "speed is nominally 180 rpm. Calculate the voltage output when the coil is "
    "placed in a magnetic field of 1 Weber/m².",
    "A germanium crystal having dimensions of 6 × 6 mm² and thickness of 3 mm is "
    "used for the measurement of flux density, using Hall-effect transducer. When "
    "the Hall field and the Lorentz force balance each other, it is observed that "
    "the current density in the crystal is 0.3A/mm² and the Hall voltage developed "
    "is − 0.35 V. Find the value of flux density and velocity of electrons. Given: "
    "Hall co-efficient for germanium crystal = −8 × 10−3 Vm/A – Weber/m².",
]
PROBLEM_VI = [
    "Một cuộn dây có 10 vòng với diện tích mặt cắt ngang 10 cm². Nó quay với tốc "
    "độ không đổi 100 vòng/phút. Điện áp đầu ra là 80 mV. Hãy tính cường độ trường từ.",
    "Một cuộn dây quay có diện tích danh định 1 cm² với 100 vòng. Tốc độ quay danh "
    "định là 180 vòng/phút. Hãy tính điện áp đầu ra khi cuộn dây được đặt trong "
    "trường từ 1 Weber/m².",
    "Một tinh thể germanium có kích thước 6 × 6 mm² và chiều dày 3 mm được dùng để "
    "đo mật độ thông lượng bằng bộ chuyển đổi hiệu ứng Hall. Khi trường Hall và lực "
    "Lorentz cân bằng nhau, người ta quan sát thấy mật độ dòng điện trong tinh thể "
    "là 0.3A/mm² và điện áp Hall phát triển là − 0.35 V. Hãy tìm giá trị mật độ "
    "thông lượng và vận tốc của các electron. Cho biết: hệ số Hall của tinh thể "
    "germanium = −8 × 10−3 Vm/A – Weber/m².",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "cuộn dò · mật độ thông lượng · độ thấm từ · hiệu ứng Hall · "
                "thanh Hall · điện áp Hall · hệ số Hall · lõi ferit · "
                "cảm biến hở · bộ chuyển đổi dòng · nhân tương tự · "
                "cảm biến công suất · cảm biến vị trí và chuyển động</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> search coil · "
            "magnetic flux density · permeability · Hall effect · Hall bar · "
            "Hall voltage · Hall co-efficient · ferrite core · open-loop sensor · "
            "current transducer · analog multiplication · power sensing · "
            "position and motion sensing</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 203 là trang mở đầu chương mang số 12. Chương có 5 hình, "
            "6 dòng phương trình trình bày riêng, 0 bảng và 3 bài toán ở cuối "
            "chương. Lớp văn bản làm phẳng mọi biểu thức và hằng số thấm từ; bản "
            "dựng khôi phục ký hiệu in từ ảnh trang. Giữ nguyên cách in ‘4Ω × "
            "10−7 H/m’, ‘φ = A cosα B’, ‘(1/√2)NABω’, ‘E_H = K_H IB/t’, cách viết "
            "thường ‘hall co-efficient’, cùng dấu và cách ghi đơn vị của bài toán 3. "
            "Không có danh sách tài liệu tham khảo ở cuối chương. Mọi dấu &amp; "
            "đều được thoát; không có ký tự CJK, dấu &amp; trần hay thực thể đặt tên."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.203 is the "
        "chapter opener carrying chapter number 12. The chapter has five figures, "
        "six displayed equation lines, no tables and three end-of-chapter problems. "
        "The text layer flattens every equation and the permeability constant; the "
        "build restores printed notation from the page images. Printed ‘4Ω × "
        "10−7 H/m’, ‘φ = A cosα B’, ‘(1/√2)NABω’, ‘E_H = K_H IB/t’, the lowercase "
        "‘hall co-efficient’ and the sign and unit separator in problem 3 are "
        "retained. No references end this chapter. All ampersands are escaped; "
        "there are no CJK characters, bare ampersands, named entities or Spanish "
        "guard words."
    )
