# -*- coding: utf-8 -*-
"""ABOK Unit 33 — Topic 33, Troubleshooting.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.398-408
(printed pp.409-419). The offset stays printed = PDF + 11. Six vector
figures are split across two supplier modules; writer A owns Figures 33-1
to 33-3, writer B owns Figures 33-4 to 33-6 and the three-item reference
list. The shell supplies the topic page, highlights, byline, author bio,
source note and copyright line.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch33a as _a
import abok_ch33b as _b

PAGES_SRC = 11
BYLINE = "William L. Mostia, Jr. · ISA, 2006 (2nd ed.)"
TITLE_EN = "Troubleshooting"
TITLE_VI = "Khắc phục sự cố"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> khắc phục sự cố · "
                "khung logic/phân tích · quy trình bảy bước · xác định "
                "vấn đề · thu thập thông tin · phân tích thông tin · "
                "triệu chứng chính · triệu chứng thứ phát · đề xuất giải "
                "pháp · thử nghiệm giải pháp · sửa chữa · phương pháp "
                "thay thế · chèn lỗi · Loại bỏ để Chinh phục · Vòng tròn "
                "xe ngựa · bẫy sự cố · tư duy ngoài khuôn khổ")
    return ("<b>Key terms in this unit.</b> troubleshooting · "
            "logical/analytical framework · seven-step procedure · define "
            "the problem · collect information · analyze information · "
            "primary symptom · secondary symptom · propose a solution · "
            "test proposed solution · repair · substitution · fault "
            "insertion · Remove and Conquer · Circle the Wagons · "
            "trapping · out-of-the-box thinking")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở đơn vị này độ lệch vẫn là "
            "printed = PDF + 11: PDF trang 398 mang số in 409, PDF trang "
            "408 mang số in 419; PDF trang 409 / số in 421 mở đầu Chủ đề "
            "34 “Maintenance, Long-Term Support and System Management” "
            "của Joseph D. Patton, Jr., nằm ngoài phạm vi. Không có trang "
            "nào bị thiếu trong 398–408. Đầu đề chạy là `409` ở trang mở "
            "đầu, `DEPLOYMENT AND MAINTENANCE – VI` ở các trang chẵn và "
            "`Chapter 33: Troubleshooting` ở các trang lẻ. Có bốn mục nổi "
            "bật, 25 tiêu đề đánh số 33.1–33.7 kể cả mục con; cộng với "
            "`About the Author` thì mỗi ngôn ngữ có 26 `h4`. Có sáu hình "
            "được vẽ lại dạng vector (33-1 đến 33-6), không có bảng, "
            "phương trình hay chú thích cuối trang; ba tài liệu nằm trong "
            "một danh sách và một tiểu sử tác giả. Các nhãn in đậm trong "
            "thân bài như `Communication`, `Symptoms`, `The Manual` và "
            "`Logical Methods` được giữ làm nhãn `<b>`, không nâng thành "
            "tiêu đề. Giữ nguyên `33.3.3 STEP 3: Analyze the Information` "
            "viết hoa và `Step 6: Test The Proposed Solution` với `The` "
            "viết hoa; giữ `A troubleshooter must be able speak`, "
            "`troubleshooting actions that involved on-line systems`, "
            "`such the linear approach`, `Divide that in two`, "
            "`somewhat like akin to`, `that that has similarities`, "
            "`”out-of-the-box thinking”` với dấu ngoặc kép đảo, và "
            "`POWER TRANSMITTER WITH 100%` trong Hình 33-1. Giữ "
            "`0% / 4 mA`, `100%, 25%, 50%, 75%`, `I/O timeout`, `RS-485`, "
            "`MMS`, `DCS`, `PLC`, `EMI`, `SP84`, `SP91`, `SP12`, `30+`, "
            "`pp. 65 – 69`, `Volume IX, No. 2`, `BSEE`, `Texas A&amp;M`, "
            "`hazards &amp; risk analysis` và `Instrumentation &amp; "
            "Systems`. Mọi dấu &amp; đều được thoát. Không có ký tự CJK, "
            "không có dấu &amp; trần, không có từ cấm tiếng Tây Ban Nha "
            "và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here stays at printed = PDF + "
        "11: PDF p.398 carries printed p.409 and PDF p.408 carries "
        "printed p.419; PDF p.409 / printed p.421 opens Topic 34 "
        "“Maintenance, Long-Term Support and System Management” by "
        "Joseph D. Patton, Jr., which is outside this unit. No page is "
        "missing inside 398-408. The running heads are `409` on the "
        "opening page, `DEPLOYMENT AND MAINTENANCE – VI` on even pages "
        "and `Chapter 33: Troubleshooting` on odd pages. There are four "
        "highlights and 25 numbered headings 33.1-33.7 including "
        "subsections; with `About the Author` this gives 26 `h4` per "
        "language. Six figures are redrawn as vectors (33-1 to 33-6); "
        "there are no tables, equations or footnotes; three references "
        "appear in one list and there is one author bio. Bold run-in "
        "labels such as `Communication`, `Symptoms`, `The Manual` and "
        "`Logical Methods` stay as `<b>` labels rather than headings. "
        "Keep the uppercase `33.3.3 STEP 3: Analyze the Information`, "
        "the capitalized `Step 6: Test The Proposed Solution`, "
        "`A troubleshooter must be able speak`, `troubleshooting actions "
        "that involved on-line systems`, `such the linear approach`, "
        "`Divide that in two`, `somewhat like akin to`, "
        "`that that has similarities`, the reversed-quote "
        "`”out-of-the-box thinking”`, and `POWER TRANSMITTER WITH "
        "100%` in Figure 33-1. Keep `0% / 4 mA`, "
        "`100%, 25%, 50%, 75%`, `I/O timeout`, `RS-485`, `MMS`, `DCS`, "
        "`PLC`, `EMI`, `SP84`, `SP91`, `SP12`, `30+`, `pp. 65 – 69`, "
        "`Volume IX, No. 2`, `BSEE`, `Texas A&amp;M`, `hazards &amp; "
        "risk analysis` and `Instrumentation &amp; Systems`. Every "
        "ampersand is escaped. There are no CJK characters, no bare "
        "ampersands, no Spanish guard hits and no Vietnamese leakage "
        "into the English prose."
    )


def body_vi():
    b = [h2("33 — " + TITLE_VI, "33 — " + TITLE_EN)]
    b.append(h3("Chủ đề 33 — Khắc phục sự cố",
                "Topic 33 — Troubleshooting"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Khung khắc phục sự cố logic/phân tích",
        "Quy trình khắc phục sự cố bảy bước",
        "Hỗ trợ của nhà cung cấp: lợi ích và bẫy",
        "Các phương pháp khắc phục sự cố khác",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>William L. “Bill” Mostia</b> có hơn 30 năm kinh nghiệm "
               "trong các lĩnh vực thiết bị đo, điều khiển, an toàn và "
               "điện. Hiện ông là Tư vấn Cao cấp tại SIS-Tech Solutions, "
               "một công ty tư vấn hàng đầu chuyên phân tích nguy hiểm "
               "&amp; rủi ro, hệ thống đo lường an toàn và các công trình "
               "liên quan. Ông từng làm việc cho Amoco, Texas Eastman, "
               "Dow Chemical Co., exida, và làm tư vấn viên độc lập trong "
               "các lĩnh vực thiết bị đo, điện và an toàn. Ông tốt nghiệp "
               "Đại học Texas A&amp;M với bằng BSEE. Ông là kỹ sư chuyên "
               "nghiệp và thành viên cao cấp của ISA, thành viên tích cực "
               "của ISA và phục vụ trong nhiều ủy ban tiêu chuẩn gồm "
               "SP84, SP91 và các ủy ban SP12 khác. Ông đã công bố hơn 50 "
               "bài báo và một cuốn sách về khắc phục sự cố, đồng thời "
               "đóng góp vào một số sách về thiết bị đo và điều khiển."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("33 — " + TITLE_EN)]
    b.append(h3("Topic 33 — Troubleshooting"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Logical/Analytical Troubleshooting Framework",
        "The Seven-Step Troubleshooting Procedure",
        "Vendor Assistance: Advantages and Pitfalls",
        "Other Troubleshooting Methods",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>William L. “Bill” Mostia</b> has 30+ years of "
               "experience in instrumentation, controls, safety, and "
               "electrical areas. He is currently a Senior Consultant "
               "with SIS-Tech Solutions, a leading consulting firm "
               "specializing in hazards &amp; risk analysis, safety "
               "instrumented systems, and related engineering. He has "
               "worked for Amoco, Texas Eastman, Dow Chemical Co., "
               "exida, and as an independent consultant in instrument, "
               "electrical, and safety areas. He graduated from Texas "
               "A&amp;M University with a BSEE. He is a professional "
               "engineer and a senior member of ISA. He is an active "
               "member of ISA and serves on a number of ISA standards "
               "committees including SP84, SP91, and various SP12 "
               "committees. He has published over 50 articles and papers "
               "and a book on troubleshooting, as well as been a "
               "contributor to several books on instrumentation."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
