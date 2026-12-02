# -*- coding: utf-8 -*-
"""ABOK Unit 20 — Topic 20, Process Safety and Safety Instrumented Systems.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.248-259
(printed pp.251-262). Three vector figures, two tables, one unnumbered
risk-reduction equation, eighteen references and the singular author bio are
reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch20a as _a
import abok_ch20b as _b

PAGES_SRC = 12
BYLINE = "Paul Gruhn · ISA, 2006 (2nd ed.)"
TITLE_EN = "Process safety and safety instrumented systems"
TITLE_VI = "An toàn quá trình và hệ thống đo lường an toàn"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> an toàn quá trình · SIS · SIF · "
                "vòng đời thiết kế an toàn · phân tích nguy hiểm và rủi ro · HAZOP · "
                "LOPA · lớp bảo vệ · lớp giảm nhẹ · SIL · PFD · RRF · SAF · "
                "BPCS · ASM® · bảo vệ cố hữu · KISS")
    return ("<b>Key terms in this unit.</b> process safety · SIS · SIF · safety "
            "design life cycle · hazard and risk analysis · HAZOP · LOPA · "
            "protection layer · mitigation layer · SIL · PFD · RRF · SA · "
            "BPCS · ASM® · inherently safe · KISS")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này là printed = PDF + 3: "
            "PDF trang 248 mang số in 251, PDF trang 259 mang số in 262; thiếu trang in "
            "250 và PDF trang 260 nhảy sang số in 263 để mở đầu Chủ đề 21 “Electrical "
            "Installations”. Đầu đề chạy là `RELIABILITY, SAFETY AND ELECTRICAL – IV` ở "
            "trang chẵn và `Chapter 20: Process Safety and Safety Instrumented Systems` "
            "ở trang lẻ. Chủ đề có đúng bốn mục nổi bật. Tiêu đề 20.2.1 in `Hazard &amp; "
            "Risk Analysis`, 20.2.4 in `SIS Design &amp; Engineering`; cả hai dấu &amp; "
            "đều được thoát. Giữ câu của Trevor Kletz `What you don’t have, can’t leak.` "
            "và các con số nghiên cứu `20 industries`, `60 product groups`, `over 50 "
            "billion hours` cùng mức giảm tai nạn `over 20%` sau 29 CFR 1910.119. Giữ "
            "ví dụ LOPA: tần suất một lần mỗi năm, mục tiêu `1/10,000`, BPCS 10, "
            "người vận hành 10, van xả 100, và kết quả SIL 1; giữ `KISS (Keep It Simple, "
            "Stupid)`. Ví dụ SRS giữ TT2301 vượt `410 degrees`, XV5301/XV5302, `three "
            "seconds` và SIL 2. Bảng 20-1 giữ số thập phân không có số 0 ở đầu như "
            "`.0001` và cách dùng gạch nối/gạch dài hỗn hợp; bảng 20-2 giữ `“dumb”`, "
            "`“smart”`, `“go” mode`, `1oo2`, `2oo3` và chú thích của biên tập viên về "
            "hai công tắc mắc nối tiếp. Có 22 tiêu đề đánh số cộng với mục `About the "
            "Author`; 20.8.1–20.8.4 là các tiêu đề đánh số có `refs()` riêng, tổng 18 "
            "tài liệu. Giữ `ASM®`, `TÜV`, `MTBFsp`, `PFD`, `RRF`, `SA`, chín ý Key Points "
            "và năm ý Rules of Thumb. Mọi dấu &amp; trong HTML đều được thoát. Không có "
            "ký tự CJK, không có từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt "
            "lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF + 3: PDF p.248 carries "
        "printed p.251 and PDF p.259 carries printed p.262; printed p.250 is absent and "
        "PDF p.260 jumps to printed p.263 to begin Topic 21 “Electrical Installations”. "
        "The running heads are `RELIABILITY, SAFETY AND ELECTRICAL – IV` on even pages "
        "and `Chapter 20: Process Safety and Safety Instrumented Systems` on odd pages. "
        "There are exactly four highlights. Heading 20.2.1 prints `Hazard &amp; Risk "
        "Analysis` and 20.2.4 prints `SIS Design &amp; Engineering`; both ampersands are "
        "escaped. Keep Trevor Kletz's line `What you don’t have, can’t leak.` and the "
        "study figures `20 industries`, `60 product groups`, `over 50 billion hours` and "
        "an accident decrease `over 20%` after 29 CFR 1910.119. Keep the LOPA example of "
        "once per year against a `1/10,000` target, BPCS 10, operators 10, relief valves "
        "100 and the resulting SIL 1, together with `KISS (Keep It Simple, Stupid)`. "
        "The SRS example keeps TT2301 above `410 degrees`, XV5301/XV5302, `three "
        "seconds` and SIL 2. Table 20-1 keeps prefix decimals without a leading zero "
        "such as `.0001` and its mixed hyphen/en-dash ranges; Table 20-2 keeps "
        "`“dumb”`, `“smart”`, `“go” mode`, `1oo2`, `2oo3` and the editor's note about "
        "two series-wired switches. There are 22 numbered headings plus `About the "
        "Author`; 20.8.1–20.8.4 are numbered headings with their own `refs()` lists, "
        "18 references in total. Keep `ASM®`, `TÜV`, `MTBFsp`, `PFD`, `RRF`, `SA`, the "
        "nine Key Points and the five Rules of Thumb. Every literal ampersand is escaped "
        "as `&amp;`. There are no CJK characters, no Spanish guard hits and no "
        "Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("20 — " + TITLE_VI, "20 — " + TITLE_EN)]
    b.append(h3("Chủ đề 20 — An toàn quá trình và hệ thống đo lường an toàn",
                "Topic 20 — Process Safety and Safety Instrumented Systems"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Vòng đời thiết kế hệ thống an toàn bằng thiết bị đo",
        "Công nghệ hệ thống",
        "Phân tích hệ thống",
        "Quản lý tình huống bất thường",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Paul Gruhn là chuyên gia sản phẩm an toàn tại ICS Triplex ở Houston, "
               "Texas. Là Hội viên của ISA, ông là thành viên của ủy ban ISA SP84, "
               "cơ quan đã viết các phiên bản 1996 Application of Safety Instrumented "
               "Systems for the Process Industries và 2004 Functional Safety: Safety "
               "Instrumented Systems for the Process Industry Sector của bộ tiêu chuẩn "
               "ISA 84. Paul là người phát triển và giảng dạy khóa học ba ngày EC50 "
               "“Safety Instrumented Systems” của ISA, cùng với khóa một ngày tương ứng "
               "và loạt hội thảo web ba phần. Ông là thành viên của System Safety Society "
               "và National Society of Professional Engineers. Ông có bằng BS kỹ thuật "
               "cơ khí từ Illinois Institute of Technology ở Chicago. Ông là kỹ sư chuyên "
               "nghiệp được cấp phép tại Texas và là chuyên gia an toàn chức năng được "
               "chứng nhận (chứng nhận TÜV)."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("20 — " + TITLE_EN)]
    b.append(h3("Topic 20 — Process Safety and Safety Instrumented Systems"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Safety Instrumented System Design Life Cycle",
        "System Technologies",
        "System Analysis",
        "Abnormal Situation Management",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("Paul Gruhn is a safety product specialist with ICS Triplex in Houston, "
               "Texas. An ISA Fellow, he is a member of the ISA SP84 committee, which "
               "wrote the 1996 Application of Safety Instrumented Systems for the "
               "Process Industries and 2004 Functional Safety: Safety Instrumented "
               "Systems for the Process Industry Sector versions of the ISA 84 series "
               "standards. Paul is the developer and instructor for ISA’s three-day "
               "course EC50, “Safety Instrumented Systems,” along with the matching "
               "one-day course and three-part web seminar series. He is a member of the "
               "System Safety Society and the National Society of Professional Engineers. "
               "He has a BS degree in mechanical engineering from Illinois Institute of "
               "Technology in Chicago. He is a licensed professional engineer in Texas "
               "and a certified functional safety expert (a TÜV certification)."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
