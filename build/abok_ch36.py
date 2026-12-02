# -*- coding: utf-8 -*-
"""ABOK Unit 36 — Topic 36, Project Management and Execution.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF
pp.440-457 (printed pp.455-472). Here the offset changes to printed =
PDF + 15; PDF p.458 / printed p.473 opens Topic 37. Two figure modules
supply six vector redraws, one table module transcribes Table 36-1, and
four writer modules cover the prose, seven footnotes and five references.
The shell supplies the title page, 22 highlights, byline, author bio,
source note, key terms and copyright line.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch36a as _a
import abok_ch36b as _b
import abok_ch36c as _c
import abok_ch36d as _d

PAGES_SRC = 18
BYLINE = "Michael D. Whitt · ISA, 2006 (2nd ed.)"
TITLE_EN = "Project Management and Execution"
TITLE_VI = "Quản lý và thực thi dự án"

HI_EN = [
    "Contracts",
    "Constraints",
    "Cost-Plus (CP)",
    "Time and Material (T&amp;M)",
    "Time and Material/Not-To-Exceed (T&amp;M/NTE)",
    "Lump-Sum, or Fixed-Price",
    "Hybrid",
    "Project Life Cycle",
    "Feasibility Study",
    "Definition",
    "System Design",
    "Software Development",
    "Deployment",
    "Support",
    "Project Management Tools",
    "The Scope of Work (SOW)",
    "The Estimate",
    "The Design Schedule",
    "The Status Report",
    "Project Management Techniques",
    "Assessing Project Status",
    "Management of Change (MOC)",
]

HI_VI = [
    "Hợp đồng",
    "Ràng buộc",
    "Chi phí cộng (CP)",
    "Thời gian và vật liệu (T&amp;M)",
    "Thời gian và vật liệu/Không vượt quá (T&amp;M/NTE)",
    "Trọn gói, hoặc giá cố định",
    "Kết hợp",
    "Vòng đời dự án",
    "Nghiên cứu khả thi",
    "Xác định",
    "Thiết kế hệ thống",
    "Phát triển phần mềm",
    "Triển khai",
    "Hỗ trợ",
    "Công cụ quản lý dự án",
    "Phạm vi công việc (SOW)",
    "Ước tính",
    "Tiến độ thiết kế",
    "Báo cáo trạng thái",
    "Kỹ thuật quản lý dự án",
    "Đánh giá trạng thái dự án",
    "Quản lý thay đổi (MOC)",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> hợp đồng · ràng buộc · "
                "chi phí cộng (CP) · thời gian và vật liệu (T&amp;M) · "
                "không vượt quá (NTE) · trọn gói / giá cố định · kết hợp · "
                "vòng đời dự án · ISA-CAP · WBS · SOW · PEP · HAZOP · FAT · "
                "MOC · ước tính · tiến độ · báo cáo trạng thái · earned hours "
                "· ETC · EAC · efficiency rating · milestone")
    return ("<b>Key terms in this unit.</b> contracts · constraints · "
            "cost-plus (CP) · time and material (T&amp;M) · not-to-exceed "
            "(NTE) · lump-sum / fixed-price · hybrid · project lifecycle · "
            "ISA-CAP · WBS · SOW · PEP · HAZOP · FAT · MOC · estimate · "
            "schedule · status report · earned hours · ETC · EAC · "
            "efficiency rating · milestone")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở đơn vị này độ lệch đổi thành "
            "printed = PDF + 15: PDF trang 440 mang số in 455, PDF trang 457 "
            "mang số in 472. PDF trang 458 / số in 473 mở đầu Chủ đề 37 "
            "“Interpersonal Skills”; số in 454 không có trong PDF được cung "
            "cấp, nhưng bản thân đơn vị này không thiếu trang nào trong phạm "
            "vi 440–457. Đầu đề chạy là `455` ở trang mở đầu, "
            "`WORK STRUCTURE – VII` ở các trang chẵn và "
            "`Chapter 36: Project Management and Execution` ở các trang lẻ. "
            "Có 22 mục nổi bật và 24 tiêu đề đánh số 36.1–36.6 kể cả mục "
            "con; cộng với `About the Author` thì mỗi ngôn ngữ có 25 `h4`. "
            "Có sáu hình vector (36-1 đến 36-6), một bảng HTML (Table 36-1) "
            "gồm 18 `<tr>` — gồm cả một dòng trống cuối bảng — không có "
            "phương trình, bảy chú thích cuối trang và năm tài liệu không "
            "đánh số trong một danh sách, kèm một tiểu sử tác giả. Mục nổi "
            "bật ghi `Project Life Cycle` nhưng tiêu đề đánh số ghi "
            "`36.3 Project Lifecycle`; danh sách hợp đồng ghi “Lump Sum” "
            "hoặc “Fixed-Fee” trong khi tiêu đề ghi "
            "`36.2.5 Lump-Sum, or Fixed-Price`. Giữ nguyên `±30%`, `$10M`, "
            "`$2M/yr`, `5-year payback`, `188/250 = 75%`, `95%`, `60%`, "
            "`83%`, `128%`, `160%`, `3.13`, `1.01`, `0 / 1`, `3 / #`, "
            "`1/3`, `T&amp;M`, `T&amp;M, NTE`, `MOC`, `SOW`, `WBS`, `PEP`, "
            "`HAZOP`, `FAT`, `NA`, `na`, `Manhrs ETC`, `X`, `CADD`, `NFPA`, "
            "`NEC` và `CAP MODEL`. Mọi dấu &amp; đều được thoát. Không có ký "
            "tự CJK, không có dấu &amp; trần, không có từ cấm tiếng Tây Ban "
            "Nha và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset changes here to printed = PDF + "
        "15: PDF p.440 carries printed p.455 and PDF p.457 carries printed "
        "p.472. PDF p.458 / printed p.473 opens Topic 37 “Interpersonal "
        "Skills”; printed p.454 is absent from the supplied PDF, but no "
        "page is missing inside 440-457. The running heads are `455` on the "
        "opening page, `WORK STRUCTURE – VII` on even pages and "
        "`Chapter 36: Project Management and Execution` on odd pages. There "
        "are 22 highlights and 24 numbered headings 36.1-36.6 including "
        "subsections; with `About the Author` this gives 25 `h4` per "
        "language. There are six vector figures (36-1 to 36-6), one HTML "
        "table (Table 36-1) with 18 `<tr>` including a trailing blank row, "
        "no equations, seven footnotes and five unnumbered references in "
        "one list, followed by one author bio. The highlight says "
        "`Project Life Cycle` but the numbered section says "
        "`36.3 Project Lifecycle`; the contract bullet says “Lump Sum” or "
        "“Fixed-Fee” while the subsection says "
        "`36.2.5 Lump-Sum, or Fixed-Price`. Keep `±30%`, `$10M`, `$2M/yr`, "
        "`5-year payback`, `188/250 = 75%`, `95%`, `60%`, `83%`, `128%`, "
        "`160%`, `3.13`, `1.01`, `0 / 1`, `3 / #`, `1/3`, `T&amp;M`, "
        "`T&amp;M, NTE`, `MOC`, `SOW`, `WBS`, `PEP`, `HAZOP`, `FAT`, `NA`, "
        "`na`, `Manhrs ETC`, `X`, `CADD`, `NFPA`, `NEC` and `CAP MODEL`. "
        "Every ampersand is escaped. There are no CJK characters, no bare "
        "ampersands, no Spanish guard hits and no Vietnamese leakage into "
        "the English prose."
    )


def body_vi():
    b = [h2("36 — " + TITLE_VI, "36 — " + TITLE_EN)]
    b.append(h3("Chủ đề 36 — Quản lý và thực thi dự án",
                "Topic 36 — Project Management and Execution"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(_d.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Michael D. Whitt</b> có 15 năm kinh nghiệm với tư cách "
               "Giám sát viên Thiết kế I&amp;C tại Raytheon Engineers and "
               "Constructors; năm năm làm Quản lý Bộ phận Điều khiển Công "
               "nghiệp tại Mesa Associates, Inc., phụ trách các nhóm "
               "Thiết kế &amp; Kỹ thuật Đo lường, Tích hợp Hệ thống và Chế "
               "tạo Tủ điều khiển. Ông là tác giả cuốn Successful "
               "Instrumentation and Control Systems Design (ISA, 2004). "
               "Ông quê ở Asheville, N.C."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("36 — " + TITLE_EN)]
    b.append(h3("Topic 36 — Project Management and Execution"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(_d.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Michael D. Whitt's</b> experience includes 15-years with "
               "Raytheon Engineers and Constructors as an I&amp;C Design "
               "Supervisor; five years with Mesa Associates, Inc., as "
               "Industrial Controls Department Manager responsible for "
               "Instrumentation Engineering &amp; Design, Systems "
               "Integration, and Panel Fabrication groups. He is the author "
               "of Successful Instrumentation and Control Systems Design "
               "(ISA, 2004). He is a native of Asheville, N.C."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
