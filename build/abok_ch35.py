# -*- coding: utf-8 -*-
"""ABOK Unit 35 — Topic 35, Automation Benefits and Project Justifications.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF
pp.427-439 (printed pp.441-453). Here the offset changes to printed =
PDF + 14; PDF p.440 / printed p.455 opens Topic 36 and printed p.454 is
absent from the supplied PDF. Two figure modules supply eight vector
redraws and three writer modules cover the prose, the three mislabelled
equations and the seven references. The shell supplies the title page,
eight highlights, the byline, author bio, source note and copyright line.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch35a as _a
import abok_ch35b as _b
import abok_ch35c as _c

PAGES_SRC = 13
BYLINE = "Peter G. Martin · ISA, 2006 (2nd ed.)"
TITLE_EN = "Automation Benefits and Project Justifications"
TITLE_VI = "Lợi ích tự động hóa và biện minh dự án"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> dự án vốn · lợi tức đầu tư "
                "(ROI) · giá trị hiện tại ròng (NPV) · tỷ suất hoàn vốn nội bộ "
                "(IRR) · chi phí vòng đời (LCC) · kinh tế vòng đời · chi phí "
                "vốn · lợi ích vòng đời · YEL · payback period · discount rate "
                "· lifecycle benefit · lifecycle cost · dynamic performance "
                "measures · kế toán chi phí thời gian thực · dòng tiền")
    return ("<b>Key terms in this unit.</b> capital projects · return on "
            "investment (ROI) · net present value (NPV) · internal rate of "
            "return (IRR) · lifecycle cost (LCC) · lifecycle economics · "
            "capital budget · lifecycle benefit · YEL · payback period · "
            "discount rate · dynamic performance measures · real-time cost "
            "accounting · cash flow")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở đơn vị này độ lệch đổi thành "
            "printed = PDF + 14: PDF trang 427 mang số in 441, PDF trang 439 "
            "mang số in 453. PDF trang 440 / số in 455 mở đầu Chủ đề 36 "
            "“Project Management and Execution” của Michael D. Whitt; số in "
            "454 không có trong PDF được cung cấp, nhưng bản thân đơn vị này "
            "không thiếu trang nào trong phạm vi 427–439. Đầu đề chạy là `441` "
            "ở trang mở đầu, `WORK STRUCTURE – VII` ở các trang chẵn và "
            "`Chapter 35: Automation Benefits and Project Justifications` ở "
            "các trang lẻ. Có tám mục nổi bật và mười tiêu đề đánh số "
            "35.1–35.7 kể cả mục con; cộng với `About the Author` thì mỗi "
            "ngôn ngữ có 11 `h4`. Có tám hình vector (35-1 đến 35-8), không "
            "có bảng HTML, ba khối phương trình bị ghi sai số là `(33-1)`, "
            "`(33-2)` và `(33-3)`, không có chú thích cuối trang. Bảy tài "
            "liệu nằm trong một danh sách, kèm một tiểu sử tác giả. Figure "
            "35-2 và Figure 35-3 trùng chú thích in. Figure 35-7 là một bảng "
            "dạng lưới nhưng được chú thích là hình, và các tỷ lệ in theo "
            "thứ tự `23.2%`, `28.5%`, `16.1%`, `9.3%`, `7.6%`, `15.3%`. Giữ "
            "nguyên `3.4:1`, `37.8%`, `less than 35%`, `Cost &amp; Effect`, "
            "`don't worry`, `Real Time Accounting`, `WORK STRUCTURE – VII` "
            "và `YEL`. Mọi dấu &amp; đều được thoát. Không có ký tự CJK, "
            "không có dấu &amp; trần, không có từ cấm tiếng Tây Ban Nha và "
            "không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset changes here to printed = PDF + "
        "14: PDF p.427 carries printed p.441 and PDF p.439 carries printed "
        "p.453. PDF p.440 / printed p.455 opens Topic 36 “Project Management "
        "and Execution” by Michael D. Whitt; printed p.454 is absent from "
        "the supplied PDF, but no page is missing inside 427-439. The "
        "running heads are `441` on the opening page, `WORK STRUCTURE – VII` "
        "on even pages and `Chapter 35: Automation Benefits and Project "
        "Justifications` on odd pages. There are eight highlights and ten "
        "numbered headings 35.1-35.7 including subsections; with `About the "
        "Author` this gives 11 `h4` per language. There are eight vector "
        "figures (35-1 to 35-8), no HTML table, three displayed equations "
        "mislabelled `(33-1)`, `(33-2)` and `(33-3)`, and no footnotes. "
        "Seven references appear in one list, followed by one author bio. "
        "Figures 35-2 and 35-3 share the same printed caption. Figure 35-7 "
        "is a grid-like table but is captioned as a figure, and its printed "
        "percentages appear in the order `23.2%`, `28.5%`, `16.1%`, `9.3%`, "
        "`7.6%`, `15.3%`. Keep `3.4:1`, `37.8%`, `less than 35%`, "
        "`Cost &amp; Effect`, `don't worry`, `Real Time Accounting`, "
        "`WORK STRUCTURE – VII` and `YEL`. Every ampersand is escaped. "
        "There are no CJK characters, no bare ampersands, no Spanish guard "
        "hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("35 — " + TITLE_VI, "35 — " + TITLE_EN)]
    b.append(h3("Chủ đề 35 — Lợi ích tự động hóa và biện minh dự án",
                "Topic 35 — Automation Benefits and Project Justifications"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Dự án vốn",
        "Lợi tức đầu tư",
        "Giá trị hiện tại ròng",
        "Tỷ suất hoàn vốn nội bộ",
        "Chi phí vòng đời",
        "Kinh tế vòng đời",
        "Rào cản thành công",
        "Kế toán chi phí thời gian thực",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Peter G. Martin, PhD</b> có hơn 30 năm kinh nghiệm và "
               "giáo dục trong ngành. Sau khi gia nhập Công ty Foxboro vào "
               "những năm 1970, ông làm việc ở nhiều vị trí trong đào tạo, "
               "kỹ thuật, lập kế hoạch sản phẩm, tiếp thị và lập kế hoạch "
               "chiến lược. Sau đó ông trở thành Phó Chủ tịch tại Automation "
               "Research Corporation trước khi quay lại Công ty Foxboro năm "
               "1996 (nay là một phần của Invensys Process Automation), nơi "
               "ông hiện giữ chức Phó Chủ tịch các Sáng kiến Chiến lược. Ông "
               "có bằng BA và MS về Toán học, bằng MA về Quản trị và Quản lý, "
               "và bằng PhD về Kỹ thuật Công nghiệp."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("35 — " + TITLE_EN)]
    b.append(h3("Topic 35 — Automation Benefits and Project Justifications"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Capital Projects",
        "Return on Investment",
        "Net Present Value",
        "Internal Rate of Return",
        "Lifecycle Costs",
        "Lifecycle Economics",
        "Barriers to Success",
        "Real-Time Cost Accounting",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Peter G. Martin, PhD</b>, has more than 30 years of "
               "industry experience and education. After joining the "
               "Foxboro Company in the 1970s, Martin worked in a variety of "
               "positions in training, engineering, product planning, "
               "marketing, and strategic planning. He later became Vice "
               "President at Automation Research Corporation before "
               "returning in 1996 to the Foxboro Company (now part of "
               "Invensys Process Automation) where he currently serves as "
               "Vice President of Strategic Initiatives. Martin has BA and "
               "MS degrees in Mathematics, an MA degree in Administration "
               "and Management, and a PhD in Industrial Engineering."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
