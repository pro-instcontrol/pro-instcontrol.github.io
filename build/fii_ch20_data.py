# -*- coding: utf-8 -*-
"""Shared data for FII Unit 20 (Solutions to Problems)."""

PAGES_SRC = 46
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Solutions to Problems"
TITLE_VI = "Giải bài toán"

INTRO_VI = (
    "<i>Đơn vị này chứa lời giải nguyên bản cho 32 bài toán của các chương 2, 3, "
    "4, 5, 6, 7, 12 và 14, trên các trang in 249–294 (PDF trang 269–314). Số bài "
    "toán được đánh số lại ở mỗi chương; thứ tự, kết quả và kí hiệu gốc được giữ "
    "nguyên.</i>"
)
INTRO_EN = (
    "<i>This unit reproduces the printed solutions to 32 problems from Chapters 2, "
    "3, 4, 5, 6, 7, 12 and 14 on printed pp.249–294 (PDF pp.269–314). Problem "
    "numbers restart in each chapter; source order, results and notation are "
    "retained.</i>"
)


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của đơn vị.</b> "
                "lời giải · bài toán · thiết bị bậc nhất · sai số động · hằng số "
                "thời gian · tần số tự nhiên · tỉ số cản · cảm biến biến dạng · "
                "cầu Wheatstone · cặp nhiệt điện · bộ khuếch đại không đảo · "
                "đáp án</div>")
    return ("<div class=\"note\"><b>Key terms in this unit.</b> solution · problem · "
            "first-order instrument · dynamic error · time constant · natural "
            "frequency · damping ratio · strain gauge · Wheatstone bridge · "
            "thermocouple · non-inverting amplifier · answer</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 269 mở đầu ‘Solutions to Problems’, PDF trang 314 là trang "
            "in 294; ‘Objective Type Questions and Answers’ bắt đầu ở PDF trang "
            "315 / trang in 295. Đơn vị có 8 tiêu đề chương, 32 bài toán với số "
            "bài được đánh số lại theo chương, 11 hình (3.13, 4.18, 4.19, 4.22, "
            "5.26, 5.27, 6.17, 7.35, 7.36, 7.37 và 14.20), nhiều phương trình "
            "trình bày riêng, 0 bảng và 0 tài liệu tham khảo riêng. Chữ in nghiêng "
            "trong lời giải được giữ bằng thẻ <i>&lt;i&gt;</i> khi là tên đại lượng "
            "hoặc nhấn mạnh; mọi phương trình được chuyển sang Markup toán học "
            "đơn giản của bản đọc. Giữ nguyên các giá trị như ‘100°C’, ‘5 sec’, "
            "‘τ = 1.66 sec’, ‘−89%’, ‘730 rad/sec’, ‘20 kN’, ‘120 Ω’, "
            "‘2 × 10^8 kN/m²’, ‘A0 = 10^5’, ‘Ri = 10^6 Ω’, ‘RF = 2 kΩ’, "
            "‘R1 = 1 kΩ’, ‘225 mV’, ‘10^8 Ω’ và ‘2 × 10^8 Ω’. Giữ nguyên cách "
            "viết ‘constantan’, ‘galvanometer’, ‘Doppler shift ultrasonic "
            "flowmeter’, ‘shielded cable’, ‘open-loop gain’ và dấu ‘(Answer)’. "
            "Không có kí tự CJK, dấu &amp; trần, thực thể đặt tên, từ cấm tiếng "
            "Tây Ban Nha hay dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.269 opens "
        "‘Solutions to Problems’ and PDF p.314 is printed p.294; ‘Objective Type "
        "Questions and Answers’ begins at PDF p.315 / printed p.295. The unit has "
        "8 chapter headings, 32 problems with numbers restarting by chapter, 11 "
        "figures (3.13, 4.18, 4.19, 4.22, 5.26, 5.27, 6.17, 7.35, 7.36, 7.37 and "
        "14.20), many displayed equations, no tables and no chapter-specific "
        "reference lists. Printed italics are retained through &lt;i&gt; where they "
        "mark quantities or emphasis; equations are rendered with the reader's "
        "simple math markup. Retained: ‘100°C’, ‘5 sec’, ‘τ = 1.66 sec’, ‘−89%’, "
        "‘730 rad/sec’, ‘20 kN’, ‘120 Ω’, ‘2 × 10^8 kN/m²’, ‘A0 = 10^5’, "
        "‘Ri = 10^6 Ω’, ‘RF = 2 kΩ’, ‘R1 = 1 kΩ’, ‘225 mV’, ‘10^8 Ω’, "
        "‘2 × 10^8 Ω’, ‘constantan’, ‘galvanometer’, ‘Doppler shift ultrasonic "
        "flowmeter’, ‘shielded cable’, ‘open-loop gain’ and the ‘(Answer)’ marker. "
        "There are no CJK characters, bare ampersands, named entities, Spanish "
        "guard hits or Vietnamese leakage into the English prose."
    )
