# -*- coding: utf-8 -*-
"""ABOK Unit 27 — Topic 27, Operator Interface.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.344-354
(printed pp.351-361). Ten vector redraws of printed software screenshots and
one ergonomic drawing, six references and the author bio are reproduced in
EN and VI. No tables or equations occur in this unit.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch27a as _a
import abok_ch27b as _b
import abok_ch27c as _c

PAGES_SRC = 11
BYLINE = "Jonas Berge · ISA, 2006 (2nd ed.)"
TITLE_EN = "Operator Interface"
TITLE_VI = "Giao diện người vận hành"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> giao diện người vận hành · HMI · "
                "SCADA · OPC-DA/HDA/A&amp;E/XML-DA · DDE · ActiveX · VBA · OLE_DB · "
                "ODBC · SQL · không gian tên phân cấp · dữ liệu thời gian thực · dữ liệu "
                "lịch sử · dải chết (deadband) · tổng hợp (aggregates) · nét vẽ (pen) · "
                "báo động · mức hi-hi/hi/lo/lo-lo · bão hòa báo động · báo cáo · công "
                "thái học · ánh sáng 500–1.000 lux · EEMUA · ISA-RP60")
    return ("<b>Key terms in this unit.</b> operator interface · HMI · SCADA · "
            "OPC-DA/HDA/A&amp;E/XML-DA · DDE · ActiveX · VBA · OLE_DB · ODBC · SQL · "
            "hierarchical namespace · live data · historical data · deadband · "
            "aggregates · trend pen · alarms · hi-hi/hi/lo/lo-lo · alarm flooding · "
            "reports · human engineering · 500-1,000 lux lighting · EEMUA · ISA-RP60")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này vẫn là printed = PDF + 7: "
            "PDF trang 344 mang số in 351, PDF trang 354 mang số in 361; trang in 362 "
            "không có, và PDF trang 355 / số in 363 mở đầu Chủ đề 28 “Data Management”. "
            "Không có trang nào bị thiếu trong phạm vi 344–354. Đầu đề chạy là "
            "`INTEGRATION AND SOFTWARE – V` ở trang chẵn và `Chapter 27: Operator "
            "Interface` ở trang lẻ; trang mở đầu không có đầu đề chạy. Mục lục in chỉ "
            "có các mục chính; thân bài có 40 tiêu đề đánh số, cộng với `About the "
            "Author` là 41 `h4` mỗi ngôn ngữ. Có sáu mục nổi bật, mười hình (chín ảnh "
            "chụp phần mềm được vẽ lại dạng vector và một hình công thái học), không "
            "có bảng, không có phương trình và không có chú thích cuối trang. Sáu tài "
            "liệu nằm trong một danh sách; một tiểu sử tác giả. Mọi dấu &amp; đều được "
            "thoát, gồm `Graphics, Components, &amp; Controls`, tiêu đề 27.2, "
            "`Alarm &amp; Event Data Field`, `OPC-A&amp;E` và chú thích Hình 27-7. Giữ "
            "`OLE_DB` với dấu gạch dưới, `OPC-XML-DA`, `Advanced and generic reporting`, "
            "`Distributing reports`, câu giải thích in `a luminance equal to one lumen "
            "per square meter`, tên EEMUA khác nhau giữa thân bài và tài liệu 6, "
            "`EC-MK-WP-ECC–V1.0` (gạch ngang dài) so với `EC-MK-WP-EP-1.2` (gạch nối), "
            "`Publication No.191`, `Smar's`, `16 colors`, `500-1,000 lux`, quy tắc "
            "10 báo động/10 phút, trần 10%/20% và một pre-alarm cho mỗi báo động. Giữ "
            "nguyên credit ảnh `Screenshot: Wonderware InTouch`, `Screenshot: Software "
            "Toolbox Symbol Factory`, `Screenshot: SMAR SYSTEM302` (bảy lần) và "
            "`Courtesy: Evans Console`. Không có ký tự CJK, không có dấu &amp; trần, "
            "không có từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt lọt vào phần "
            "tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here remains printed = PDF + 7: PDF p.344 "
        "carries printed p.351 and PDF p.354 carries printed p.361; printed p.362 is "
        "absent and PDF p.355 / printed p.363 begins Topic 28 “Data Management”. No "
        "page is missing inside 344-354. The running heads are `INTEGRATION AND "
        "SOFTWARE – V` on even pages and `Chapter 27: Operator Interface` on odd "
        "pages; the opening page has no running head. The printed TOC lists only "
        "chapter-level entries, but the body contains 40 numbered headings; with "
        "`About the Author` this gives 41 `h4` per language. There are six "
        "highlights, ten figures (nine software screenshots redrawn as vectors and "
        "one ergonomic drawing), no tables, no equations and no footnotes; six "
        "references appear in one list and there is one author bio. Every ampersand "
        "is escaped, including `Graphics, Components, &amp; Controls`, heading 27.2, "
        "`Alarm &amp; Event Data Field`, `OPC-A&amp;E` and the Figure 27-7 caption. "
        "Keep `OLE_DB` with its underscore, `OPC-XML-DA`, `Advanced and generic "
        "reporting`, `Distributing reports`, the printed explanation `a luminance "
        "equal to one lumen per square meter`, the different EEMUA names in the body "
        "and reference 6, `EC-MK-WP-ECC–V1.0` with an en dash versus "
        "`EC-MK-WP-EP-1.2` with hyphens, `Publication No.191`, `Smar's`, `16 colors`, "
        "`500-1,000 lux`, the 10 alarms / 10 minutes rule, the 10%/20% ceilings and "
        "one pre-alarm per alarm. Keep the screenshot credits `Screenshot: Wonderware "
        "InTouch`, `Screenshot: Software Toolbox Symbol Factory`, `Screenshot: SMAR "
        "SYSTEM302` (seven times) and `Courtesy: Evans Console`. There are no CJK "
        "characters, no bare ampersands, no Spanish guard hits and no Vietnamese "
        "leakage into the English prose."
    )


def body_vi():
    b = [h2("27 — " + TITLE_VI, "27 — " + TITLE_EN)]
    b.append(h3("Chủ đề 27 — Giao diện người vận hành",
                "Topic 27 — Operator Interface"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Đồ họa, thành phần &amp; điều khiển",
        "Xu hướng",
        "Báo động",
        "Báo cáo",
        "Kịch bản",
        "Kỹ thuật con người",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Jonas Berge</b> được giáo dục tại Thụy Điển. Ông là Tổng giám đốc tại "
               "trụ sở khu vực Châu Á – Thái Bình Dương của Smar ở Singapore và đã làm "
               "việc trong phát triển và ứng dụng lĩnh vực thiết bị đo từ năm 1987. Là "
               "một trong những người kiến tạo Fieldbus, ông đã đóng góp quan trọng vào "
               "việc phát triển đặc tả FOUNDATION Fieldbus và cũng tham gia phát triển "
               "các sản phẩm và hệ thống Fieldbus của Smar. Ông là Hội viên cao cấp của "
               "ISA, Phó Chủ tịch Hội Tiếp thị Fieldbus Foundation tại Singapore và là "
               "một trong những người sáng lập Hội Người dùng Cuối Fieldbus Foundation "
               "tại Singapore. Ông là tác giả của các sách Fieldbuses for Process "
               "Control: Engineering, Operation and Maintenance và Software for "
               "Automation: Architecture, Integration, and Security. Ông nhận Giải "
               "Thành tích Tài liệu ISA năm 1999 và Giải Raymond D. Molloy năm 2001."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("27 — " + TITLE_EN)]
    b.append(h3("Topic 27 — Operator Interface"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Graphics, Components, &amp; Controls",
        "Trend",
        "Alarms",
        "Reports",
        "Scripts",
        "Human Engineering",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Jonas Berge</b> was educated in Sweden. He is General Manager at "
               "Smar's Asia-Pacific headquarters in Singapore and has been working "
               "with development and application in the field of instrumentation "
               "since 1987. One of the architects of Fieldbus, he has been "
               "instrumental in the development of the FOUNDATION Fieldbus "
               "specification and also participated in development of Smar's Fieldbus "
               "products and system. He is a Senior Member of ISA, VP of the Fieldbus "
               "Foundation Marketing Society in Singapore, and co-founder of the "
               "Fieldbus Foundation End-User Council in Singapore. He is the author "
               "of the books Fieldbuses for Process Control: Engineering, Operation "
               "and Maintenance and Software for Automation: Architecture, "
               "Integration, and Security. He received the 1999 ISA Excellence in "
               "Documentation Award and the 2001 Raymond D. Molloy Award."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
