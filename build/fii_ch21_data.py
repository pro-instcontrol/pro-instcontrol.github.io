# -*- coding: utf-8 -*-
"""Shared data for FII Unit 21 (Objective Type Questions and Answers)."""

PAGES_SRC = 20
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Objective Type Questions and Answers"
TITLE_VI = "Câu hỏi trắc nghiệm và đáp án"

INTRO_VI = (
    "<i>Đơn vị này chứa 100 câu hỏi trắc nghiệm nguyên bản với bốn phương án "
    "A–D cùng toàn bộ đáp án, trên các trang in 295–314 (PDF trang 315–334). "
    "Mười bảy hình minh họa được vẽ lại dưới dạng vector; thứ tự câu hỏi, "
    "kí hiệu và đáp án được giữ nguyên.</i>"
)
INTRO_EN = (
    "<i>This unit reproduces the printed 100 objective questions with four "
    "options A–D and the complete answer key on printed pp.295–314 (PDF "
    "pp.315–334). Seventeen figures are redrawn as vectors; question order, "
    "notation and answers are retained.</i>"
)


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của đơn vị.</b> "
                "câu hỏi trắc nghiệm · đáp án · tỉ số cản · hằng số thời gian · "
                "bộ khuếch đại · mạch cầu · đầu dò · bộ chuyển đổi · tín hiệu "
                "đầu vào · đáp án</div>")
    return ("<div class=\"note\"><b>Key terms in this unit.</b> objective question · "
            "answer · damping ratio · time constant · amplifier · bridge circuit · "
            "transducer · converter · input signal · answer</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 315 mở đầu ‘Objective Type Questions and Answers’, PDF "
            "trang 314 là trang in 314; Phụ lục I bắt đầu ở PDF trang 315 kế "
            "tiếp. Đơn vị có 100 câu hỏi, mỗi câu bốn phương án (A)–(D), 17 hình "
            "(Figure 1–17) và một bảng đáp án duy nhất gồm 100 mục. Không có "
            "bảng, phương trình được đánh số, mục tiêu học tập hay tiêu đề phụ. "
            "Lớp văn bản PDF nhầm chữ ‘l’ thành số ‘1’: sửa `l2-bit` → `12-bit`, "
            "`+l0k` → `+10k`, `Ql00` → `Q100`, `I/(l + τs)` → `1/(1 + τs)`, "
            "`8 × l0–3` → `8 × 10−3`, `l.l` → `1.1`. Giữ nguyên `(0) 5` ở phương "
            "án (D) câu 90 dù đó là lỗi in. Giữ kí hiệu `e−2jwH(jw)`, "
            "`I = I0e−μd`, `τd`, `S = K1ε + K2ε²`, `G(s) = K/(s² + √2 s + 1)` "
            "và các thông số gốc như 2 A, 10 Ω, 40 V, 200 Ω, 300 Ω, 1 μF, "
            "±50 V, 30 V, 1350 rpm. Không có kí tự CJK, dấu &amp; trần, thực thể "
            "đặt tên, từ cấm tiếng Tây Ban Nha hay dấu tiếng Việt lọt vào phần "
            "tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.315 opens "
        "‘Objective Type Questions and Answers’ and PDF p.334 is printed p.314; "
        "Appendix I begins on the following page. The unit has 100 questions, "
        "each with four (A)–(D) options, 17 figures (Figure 1–17) and one answer "
        "key with 100 entries. There are no tables, numbered equations, learning "
        "objectives or subheadings. The PDF text layer misreads letter ‘l’ as "
        "digit ‘1’: corrected `l2-bit` → `12-bit`, `+l0k` → `+10k`, `Ql00` → "
        "`Q100`, `I/(l + τs)` → `1/(1 + τs)`, `8 × l0–3` → `8 × 10−3` and "
        "`l.l` → `1.1`. Retained the printed `(0) 5` for option (D) of Q90. "
        "Preserved `e−2jwH(jw)`, `I = I0e−μd`, `τd`, `S = K1ε + K2ε²`, "
        "`G(s) = K/(s² + √2 s + 1)` and source values such as 2 A, 10 Ω, 40 V, "
        "200 Ω, 300 Ω, 1 μF, ±50 V, 30 V and 1350 rpm. There are no CJK "
        "characters, bare ampersands, named entities, Spanish guard hits or "
        "Vietnamese leakage into the English prose."
    )
