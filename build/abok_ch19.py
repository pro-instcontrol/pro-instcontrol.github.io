# -*- coding: utf-8 -*-
"""ABOK Unit 19 — Topic 19, Reliability.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.235-247
(printed pp.237-249). Eight vector figures, four tables, 17 numbered equations
plus three unnumbered displayed equations, four references and the singular
author bio are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch19a as _a
import abok_ch19b as _b

PAGES_SRC = 13
BYLINE = "William Goble · ISA, 2006 (2nd ed.)"
TITLE_EN = "Reliability"
TITLE_VI = "Độ tin cậy"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> độ tin cậy · độ không tin cậy · "
                "khả năng sẵn sàng · độ không sẵn sàng · MTTF · MTTR · MTBF · "
                "tỷ lệ hỏng hóc λ · tỷ lệ khôi phục µ · PFD · PFDavg · PFS · "
                "RRF · MTTFD · chế độ hỏng · dự phòng · 1oo1 · 1oo2 · 2oo3")
    return ("<b>Key terms in this unit.</b> reliability · unreliability · "
            "availability · unavailability · MTTF · MTTR · MTBF · failure rate λ · "
            "restore rate µ · PFD · PFDavg · PFS · RRF · MTTFD · failure mode · "
            "redundancy · 1oo1 · 1oo2 · 2oo3")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này là printed = PDF + 2: "
            "PDF trang 235 mang số in 237, PDF trang 247 mang số in 249; PDF trang 248 "
            "nhảy sang số in 251 để mở đầu Chủ đề 20 “Process Safety and Safety "
            "Instrumented Systems” của Paul Gruhn (thiếu trang in 250). Đầu đề chạy là "
            "`RELIABILITY, SAFETY AND ELECTRICAL – IV` ở trang chẵn và `Chapter 19: "
            "Reliability` ở trang lẻ. Chủ đề có đúng tám mục nổi bật. Tiêu đề 19.2 dùng "
            "dấu gạch ngang ngắn `Successful Operation – No Repair`, còn 19.4 dùng dấu "
            "gạch dài `Successful Operation—Repairable Systems`. Giữ câu `system "
            "reliability is 0.95\"` với dấu nháy đóng nhưng không có dấu nháy mở, và giữ "
            "giai thoại MTTF `35 years` so với `300 years`. Có 17 phương trình đánh số "
            "(19-1)–(19-17) và ba phương trình không đánh số. Nguyên bản viết `e^(λt) = "
            "1 + λt` ngay sau câu `Substituting –λt for x`; đây là điểm không nhất quán "
            "của nguồn và được giữ nguyên. Giữ `one's complement`, `Dr. Julia V. "
            "Bukowski`, `impulse function` (Ref. 1), và các thuật ngữ in đậm `Fail-Safe`, "
            "`Fail-Danger`, `Annunciation`, `No Effect`, `Detected/Undetected`, `PFS/PFD` "
            "và `PFDavg` dưới dạng đoạn văn, không phải tiêu đề đánh số. Bảng 19-2 và "
            "19-3 giữ chú thích `* unpredictable - assume worst case`; bảng 19-4 giữ "
            "tên cấu trúc `1oo1`, `1oo2`, `2oo2`, `1oo1D`, `2oo3`, `2oo2D`, `1oo2D` cùng "
            "số đơn vị và số công tắc đầu ra. Tài liệu tham khảo giữ `Goble W. M. and H. "
            "Cheddie` (không có dấu chấm sau chữ cái đầu) và `R.N. Allan` (không có dấu "
            "cách). Mọi dấu &amp; trong HTML đều được thoát. Không có ký tự CJK, không có "
            "từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF + 2: PDF p.235 carries "
        "printed p.237 and PDF p.247 carries printed p.249; PDF p.248 jumps to printed "
        "p.251 to begin Topic 20 “Process Safety and Safety Instrumented Systems” by "
        "Paul Gruhn (printed p.250 is absent). The running heads are `RELIABILITY, "
        "SAFETY AND ELECTRICAL – IV` on even pages and `Chapter 19: Reliability` on odd "
        "pages. There are exactly eight highlights. Heading 19.2 uses a short dash in "
        "`Successful Operation – No Repair`, while 19.4 uses an em dash in `Successful "
        "Operation—Repairable Systems`. Keep `system reliability is 0.95\"` with its "
        "closing quote but no opening quote, and keep the MTTF anecdote of `35 years` "
        "against `300 years`. There are 17 numbered equations (19-1)–(19-17) and three "
        "unnumbered displayed equations. The source prints `e^(λt) = 1 + λt` immediately "
        "after `Substituting –λt for x`; that inconsistency is retained. Keep `one's "
        "complement`, `Dr. Julia V. Bukowski`, `impulse function` (Ref. 1), and the bold "
        "terms `Fail-Safe`, `Fail-Danger`, `Annunciation`, `No Effect`, "
        "`Detected/Undetected`, `PFS/PFD` and `PFDavg` as paragraphs rather than numbered "
        "headings. Tables 19-2 and 19-3 keep the footnote `* unpredictable - assume "
        "worst case`; Table 19-4 keeps the architecture names `1oo1`, `1oo2`, `2oo2`, "
        "`1oo1D`, `2oo3`, `2oo2D`, `1oo2D` with their unit and output-switch counts. "
        "References keep `Goble W. M. and H. Cheddie` (no period after the first initial) "
        "and `R.N. Allan` (no space). Every literal ampersand is escaped as `&amp;`. "
        "There are no CJK characters, no Spanish guard hits and no Vietnamese leakage "
        "into the English prose."
    )


def body_vi():
    b = [h2("19 — " + TITLE_VI, "19 — " + TITLE_EN)]
    b.append(h3("Chủ đề 19 — Độ tin cậy", "Topic 19 — Reliability"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Đo lường vận hành thành công — Không sửa chữa",
        "Các xấp xỉ hữu ích",
        "Đo lường vận hành thành công — Hệ thống có sửa chữa",
        "Độ không sẵn sàng trung bình với kiểm tra và thử nghiệm định kỳ",
        "Khôi phục định kỳ và thử nghiệm không hoàn hảo",
        "Chế độ hỏng của thiết bị",
        "Mô hình hóa chế độ hỏng của SIF",
        "Dự phòng",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("William M. Goble hiện là Đối tác chính của exida.com, một công ty tư "
               "vấn, đào tạo và hỗ trợ cho tự động hóa quá trình an toàn quan trọng và "
               "tính sẵn sàng cao. Ông có hơn 25 năm kinh nghiệm trong hệ thống điều "
               "khiển, làm phát triển sản phẩm, quản lý kỹ thuật, tiếp thị, đào tạo và "
               "tư vấn. Tiến sĩ Goble có bằng BSEE từ Đại học Bang Pennsylvania, bằng "
               "MSEE từ Villanova và bằng Tiến sĩ Kỹ thuật Độ tin cậy từ Đại học Công "
               "nghệ Eindhoven. Ông là kỹ sư chuyên nghiệp đã đăng ký tại Bang "
               "Pennsylvania và là Chuyên gia An toàn Chức năng được chứng nhận (CFSE). "
               "Ông là thành viên hội đồng của ISA và tác giả của nhiều cuốn sách ISA."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("19 — " + TITLE_EN)]
    b.append(h3("Topic 19 — Reliability"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Measurements of Successful Operation—No Repair",
        "Useful Approximations",
        "Measurements of Successful Operation—Repairable",
        "Average Unavailability with Periodic Inspection and Test",
        "Periodic Restoration and Imperfect Testing",
        "Equipment Failure Modes",
        "SIF Modeling of Failure Modes",
        "Redundancy",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("William M. Goble is currently Principal Partner, exida.com, a company "
               "that does consulting, training and support for safety critical and "
               "high availability process automation. He has over 25 years of "
               "experience in control systems doing product development, engineering "
               "management, marketing, training and consulting. Dr. Goble has a BSEE "
               "from the Pennsylvania State University, an MSEE from Villanova and a "
               "PhD from Eindhoven University of Technology in Reliability Engineering. "
               "He is a registered professional engineer in the State of Pennsylvania "
               "and a Certified Functional Safety Expert (CFSE). He is a fellow member "
               "of ISA and author of several ISA books."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
