# -*- coding: utf-8 -*-
"""ABOK Unit 38 — Appendix A, Control Equipment Structure.

Source: A Guide to the Automation Body of Knowledge, 2nd ed. (ISA, 2006),
PDF pp.499-511 (printed pp.483-495), with printed = PDF - 16. The PDF stores
Appendix A after the Index; print order puts it before the Index. Four figure
modules supply the 14 vector redraws and four writer modules cover the prose,
the three references and the Standards note. The shell supplies the title
page, 10 highlights, byline, author bio, source note, key terms and copyright.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch38a as _a
import abok_ch38b as _b
import abok_ch38c as _c
import abok_ch38d as _d

PAGES_SRC = 13
BYLINE = "Sam Herb · ISA, 2006 (2nd ed.)"
TITLE_EN = "Control Equipment Structure"
TITLE_VI = "Cấu trúc thiết bị điều khiển"

HI_EN = [
    "Definitions",
    "Single-loop Control",
    "Large Systems",
    "Central Computer Control",
    "PLC Control",
    "SCADA Systems",
    "Distributed Control",
    "Hybrid Control",
    "PC Control",
    "Control in the Field",
]

HI_VI = [
    "Định nghĩa",
    "Điều khiển vòng đơn",
    "Hệ thống quy mô lớn",
    "Điều khiển bằng máy tính trung tâm",
    "Điều khiển PLC",
    "Hệ thống SCADA",
    "Điều khiển phân tán",
    "Điều khiển hybrid",
    "Điều khiển bằng PC",
    "Điều khiển tại hiện trường",
]


def note_terms(lang):
    if lang == "vi":
        return (
            "<div class=\"note\"><b>Thuật ngữ chính của đơn vị.</b> SLC · "
            "single-loop controller · DAQ · SCADA · DAC · DCS · PLC · PAC · "
            "PC Controller · SBC · hybrid controller · CIF · fieldbus · "
            "Foundation Fieldbus · HMI · MTU · RTU · OCS · COTS · "
            "IEC 61131-3 · ANSI/ISA-50 Series · IEC 61158 Series</div>")
    return (
        "<div class=\"note\"><b>Key terms in this unit.</b> SLC · "
        "single-loop controller · DAQ · SCADA · DAC · DCS · PLC · PAC · "
        "PC Controller · SBC · hybrid controller · CIF · fieldbus · "
        "Foundation Fieldbus · HMI · MTU · RTU · OCS · COTS · "
        "IEC 61131-3 · ANSI/ISA-50 Series · IEC 61158 Series</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở phụ lục này độ lệch là "
            "printed = PDF − 16: PDF trang 499 mang số in 483 và PDF trang "
            "511 mang số in 495. Tệp PDF lưu Phụ lục A sau phần Chỉ mục, "
            "trong khi mục lục in xếp phụ lục trước Chỉ mục; chỉ dùng PDF "
            "trang 499–511. Số in 496 không có trong tệp PDF. Có 10 mục "
            "nổi bật, 15 tiêu đề `h4` gồm A.1–A.13, `Standards` và `About "
            "the Author`; không có A.14 dưới dạng tiêu đề. Có 14 hình "
            "vector (A-1 đến A-14), 0 bảng HTML, 0 phương trình, 0 chú "
            "thích cuối trang, 3 tài liệu được đánh số và 2 mục tiêu "
            "chuẩn trong một ghi chú riêng. Chú thích A-11 giữ nguyên "
            "`(From ARC Advisory Group Strategies, June 2001)`; chú thích "
            "A-14 giữ dấu ngoặc kép quanh `in the field`. Giữ các dạng "
            "viết không thống nhất `single-loop`, `Single-loop` và "
            "`Single-Loop` đúng vị trí in. Giữ `IEC 61131-3`, `ARC`, `PAC`, "
            "`SBC`, `CIF`, `HMI`, `MTU`, `RTU`, `DCS`, `PLC`, `SLC`, "
            "`SCADA`, `Fieldbus`, `Foundation Fieldbus`, `OCS`, `VME`, "
            "`PC/104`, `ANSI/ISA-50 Series, Parts 2-6`, `IEC 61158 Series, "
            "Parts 1-6`, `Vol. XII, No. 12`, `December 1999 (Special "
            "Issue)`, `BS/EE`, `Samuel M. “Sam” Herb, PE` và `Donald P. "
            "Eckman award`. Các lỗi OCR `autom￾bile`, `com￾puter`, "
            "`small￾scale`, `Honey￾well`, `sys￾tems` và `Dis￾tinguished` "
            "đã được đối chiếu với hình ảnh thành `automobile`, `computer`, "
            "`small-scale`, `Honeywell`, `systems` và `Distinguished`. Mọi "
            "dấu &amp; đều được thoát. Không có ký tự CJK, dấu &amp; trần, "
            "từ cấm tiếng Tây Ban Nha hay dấu tiếng Việt lọt vào phần "
            "tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF − 16: PDF "
        "p.499 carries printed p.483 and PDF p.511 carries printed p.495. "
        "The PDF stores Appendix A after the Index, while the printed TOC "
        "places the appendix before the Index; only PDF pp.499-511 are used. "
        "Printed p.496 is absent from the supplied file. There are 10 "
        "highlights and 15 `h4` headings: A.1-A.13, `Standards` and `About "
        "the Author`; there is no A.14 heading. There are 14 vector figures "
        "(A-1 through A-14), 0 HTML tables, 0 equations, 0 footnotes, 3 "
        "numbered references and 2 standards entries in a separate note. "
        "The A-11 caption keeps `(From ARC Advisory Group Strategies, June "
        "2001)`; the A-14 caption keeps curly quotes around `in the field`. "
        "Keep the inconsistent `single-loop`, `Single-loop` and "
        "`Single-Loop` forms where printed. Keep `IEC 61131-3`, `ARC`, "
        "`PAC`, `SBC`, `CIF`, `HMI`, `MTU`, `RTU`, `DCS`, `PLC`, `SLC`, "
        "`SCADA`, `Fieldbus`, `Foundation Fieldbus`, `OCS`, `VME`, "
        "`PC/104`, `ANSI/ISA-50 Series, Parts 2-6`, `IEC 61158 Series, "
        "Parts 1-6`, `Vol. XII, No. 12`, `December 1999 (Special Issue)`, "
        "`BS/EE`, `Samuel M. “Sam” Herb, PE` and `Donald P. Eckman award`. "
        "The OCR artifacts `autom￾bile`, `com￾puter`, `small￾scale`, "
        "`Honey￾well`, `sys￾tems` and `Dis￾tinguished` were corrected "
        "from the page images to `automobile`, `computer`, `small-scale`, "
        "`Honeywell`, `systems` and `Distinguished`. Every ampersand is "
        "escaped. There are no CJK characters, no bare ampersands, no "
        "Spanish guard hits and no Vietnamese leakage into the English "
        "prose."
    )


def body_vi():
    b = [h2("A — " + TITLE_VI, "A — " + TITLE_EN)]
    b.append(h3("Phụ lục A — Cấu trúc thiết bị điều khiển",
                "Appendix A — Control Equipment Structure"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(_d.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Samuel M. “Sam” Herb, PE</b> hiện làm việc tại Invensys "
               "Process Systems. Trong sự nghiệp của mình, ông đã làm việc "
               "với Honeywell, Leeds &amp; Northrup, Moore Process Automation "
               "và Siemens. Ông đã làm việc trong ngành tiện ích và điều "
               "khiển quy trình gần năm thập kỷ, với nhiều vai trò trong "
               "tiếp thị, phát triển kinh doanh, truyền thông tiếp thị, ứng "
               "dụng điều khiển, quản lý sản phẩm, kỹ thuật hệ thống, quản "
               "lý dự án, đánh giá sản phẩm, ấn phẩm kỹ thuật và giáo dục. "
               "Ông có bằng BS/EE của Đại học Drexel, là hội viên suốt đời "
               "cao cấp của ISA và là tác giả của nhiều bài báo tạp chí cho "
               "các ấn phẩm kỹ thuật, hội thảo và khóa học về instrumentation. "
               "Ngoài ra, ông đã tư vấn cho một số loạt băng video của ISA, "
               "viết các chương trong Practical Guide Series về Continuous "
               "Control, viết cuốn sách Understanding Distributed Processor "
               "Systems for Control và phát triển năm khóa học trực tuyến "
               "cùng các đĩa CD về hệ thống điều khiển. Ông nhận các giải "
               "thưởng ISA Eagle và Distinguished Society service cùng giải "
               "thưởng Donald P. Eckman award for education."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("A — " + TITLE_EN)]
    b.append(h3("Appendix A — Control Equipment Structure"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(_d.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Samuel M. “Sam” Herb, PE</b> is currently with Invensys "
               "Process Systems. Herb has worked with Honeywell, Leeds "
               "&amp; Northrup, Moore Process Automation, and Siemens during "
               "his career. He has worked in the utility and process controls "
               "industries for nearly five decades, with various roles in "
               "marketing, business development, marketing communications, "
               "control applications, product management, systems "
               "engineering, project management, product evaluation, "
               "technical publications, and education. Herb holds a BS/EE "
               "from Drexel University, is a senior life member of ISA, and "
               "is the author of dozens of journal articles for a variety of "
               "technical publications, seminars, and courses in "
               "instrumentation. In addition, he consulted on several ISA "
               "videotape series, authored chapters in the Practical Guide "
               "Series on Continuous Control, authored the textbook "
               "Understanding Distributed Processor Systems for Control, "
               "and developed five online courses and CDs on control systems. "
               "Herb received the ISA Eagle and Distinguished Society service "
               "awards and the Donald P. Eckman award for education."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
