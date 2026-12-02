# -*- coding: utf-8 -*-
"""ABOK Unit 29 — Topic 29, Software.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.365-374
(printed pp.373-382). Six vector figure redraws, two bibliography entries
and the author bio are reproduced in EN and VI. No tables or equations
occur in this unit.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch29a as _a
import abok_ch29b as _b
import abok_ch29c as _c

PAGES_SRC = 10
BYLINE = "Jonas Berge · ISA, 2006 (2nd ed.)"
TITLE_EN = "Software"
TITLE_VI = "Phần mềm"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> kiến trúc phần mềm mở · "
                "client-server · COM / DCOM · OPC-DA / HDA / A&amp;E / DX / "
                "XML-DA / UA · DDE · SQL · ODBC · OLE_DB · ADO · VBA · "
                "ActiveX · OLE · CAPEX / OPEX · DMZ · thin client · soft key "
                "/ hard key · OPC marshalling · migration · redundancy · "
                "RAID · UPS · 21CFR11 · chữ ký điện tử · FOUNDATION™ Fieldbus")
    return ("<b>Key terms in this unit.</b> open software architecture · "
            "client-server · COM / DCOM · OPC-DA / HDA / A&amp;E / DX / "
            "XML-DA / UA · DDE · SQL · ODBC · OLE_DB · ADO · VBA · ActiveX · "
            "OLE · CAPEX / OPEX · DMZ · thin client · soft key / hard key · "
            "OPC marshalling · migration · redundancy · RAID · UPS · "
            "21CFR11 · electronic signature · FOUNDATION™ Fieldbus")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này vẫn là "
            "printed = PDF + 8: PDF trang 365 mang số in 373, PDF trang 374 "
            "mang số in 382; PDF trang 375 / số in 383 mở đầu Chủ đề 30 "
            "“Custom Software” của Dick Caro. Không có trang nào bị thiếu "
            "trong phạm vi 365–374. Đầu đề chạy là `373` ở trang mở đầu, "
            "`INTEGRATION AND SOFTWARE – V` ở các trang chẵn và `Chapter "
            "29: Software` ở các trang lẻ. Mục lục in chỉ có các mục ở cấp "
            "chương, nhưng thân bài có 35 tiêu đề đánh số 29.1–29.9 kể cả "
            "các mục con; cộng với `About the Author` thì mỗi ngôn ngữ có 36 "
            "`h4`. Có bảy mục nổi bật, sáu hình (bốn ảnh chụp phần mềm và "
            "hai sơ đồ được vẽ lại dạng vector), không có bảng, không có "
            "phương trình và không có chú thích cuối trang. Hai tài liệu "
            "nằm trong một danh sách; một tiểu sử tác giả. Giữ `OLE_DB` với "
            "dấu gạch dưới, `OPC-A&amp;E`, `OPC-XML-DA`, `OPC-Data eXchange "
            "(DX)`, `OPC-Unified Architecture (UA)`, `Open DataBase "
            "Connectivity`, `OLE for DataBase`, `De-Militarized Zone (DMZ)`, "
            "`21CFR11`, `FOUNDATION™ Fieldbus`, `fault-tolerant servers` ở "
            "29.2.4 nhưng `fault tolerant server` ở 29.8.1, cụm `“thin "
            "clients”`, `PLC+HMI`, `OPC “software backplane”` và cách viết "
            "thường `marketing society` cùng hai giải thưởng trong tiểu sử "
            "của đơn vị này. Giữ nguyên credit ảnh `Screenshot: ICONICS "
            "Modbus OPC server`, `Screenshot: SMAR SYSTEM302`, `Courtesy "
            "ExperTune` (không có dấu hai chấm) và `Screenshot: GE Fanuc "
            "iFix`. Mọi dấu &amp; đều được thoát, gồm `Benefits, Savings "
            "&amp; Doubts`. Không có ký tự CJK, không có dấu &amp; trần, "
            "không có từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt "
            "lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here remains printed = PDF + 8: "
        "PDF p.365 carries printed p.373 and PDF p.374 carries printed "
        "p.382; PDF p.375 / printed p.383 begins Topic 30 “Custom Software” "
        "by Dick Caro. No page is missing inside 365-374. The running heads "
        "are `373` on the opening page, `INTEGRATION AND SOFTWARE – V` on "
        "even pages and `Chapter 29: Software` on odd pages. The printed TOC "
        "lists only chapter-level entries, but the body contains 35 numbered "
        "headings 29.1-29.9 including subsections; with `About the Author` "
        "this gives 36 `h4` per language. There are seven highlights, six "
        "figures (four software screenshots and two diagrams redrawn as "
        "vectors), no tables, no equations and no footnotes; two references "
        "appear in one list and there is one author bio. Keep `OLE_DB` with "
        "its underscore, `OPC-A&amp;E`, `OPC-XML-DA`, `OPC-Data eXchange "
        "(DX)`, `OPC-Unified Architecture (UA)`, `Open DataBase "
        "Connectivity`, `OLE for DataBase`, `De-Militarized Zone (DMZ)`, "
        "`21CFR11`, `FOUNDATION™ Fieldbus`, `fault-tolerant servers` in "
        "29.2.4 versus `fault tolerant server` in 29.8.1, `“thin clients”`, "
        "`PLC+HMI`, `OPC “software backplane”`, and the lowercase `marketing "
        "society` and award wording in this unit's author bio. Keep the "
        "credits `Screenshot: ICONICS Modbus OPC server`, `Screenshot: SMAR "
        "SYSTEM302`, `Courtesy ExperTune` (no colon) and `Screenshot: GE "
        "Fanuc iFix`. Every ampersand is escaped, including `Benefits, "
        "Savings &amp; Doubts`. There are no CJK characters, no bare "
        "ampersands, no Spanish guard hits and no Vietnamese leakage into "
        "the English prose."
    )


def body_vi():
    b = [h2("29 — " + TITLE_VI, "29 — " + TITLE_EN)]
    b.append(h3("Chủ đề 29 — Phần mềm", "Topic 29 — Software"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Lợi ích, tiết kiệm và hoài nghi",
        "Thiết lập",
        "Cấu hình",
        "Tích hợp và di chuyển hệ thống",
        "Khắc phục sự cố",
        "Vận hành và ứng dụng",
        "Tính sẵn sàng và tuân thủ",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Jonas Berge</b> được giáo dục tại Thụy Điển. Ông là Tổng "
               "giám đốc tại trụ sở khu vực Châu Á – Thái Bình Dương của "
               "Smar ở Singapore và đã làm việc trong phát triển và ứng "
               "dụng lĩnh vực thiết bị đo từ năm 1987. Là một trong những "
               "người kiến tạo Fieldbus, ông đã đóng góp quan trọng vào "
               "việc phát triển đặc tả Foundation Fieldbus và cũng tham gia "
               "phát triển các sản phẩm và hệ thống Fieldbus của Smar. Ông "
               "là Hội viên cao cấp của ISA, Phó Chủ tịch Hội Tiếp thị "
               "Fieldbus Foundation tại Singapore và là một trong những "
               "người sáng lập Hội Người dùng Cuối Fieldbus Foundation tại "
               "Singapore. Ông là tác giả của các sách Fieldbuses for Process "
               "Control: Engineering, Operation and Maintenance và Software "
               "for Automation: Architecture, Integration, and Security. Ông "
               "nhận giải thưởng ISA năm 1999 về thành tích tài liệu hóa "
               "xuất sắc và giải Raymond D. Molloy năm 2001."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("29 — " + TITLE_EN)]
    b.append(h3("Topic 29 — Software"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Benefits, Savings &amp; Doubts",
        "Setup",
        "Configuration",
        "System Integration &amp; Migration",
        "Troubleshooting",
        "Operation &amp; Applications",
        "Availability &amp; Compliance",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Jonas Berge</b> was educated in Sweden. He is General "
               "Manager at Smar’s Asia-Pacific headquarters in Singapore "
               "and has been working with development and application in the "
               "field of instrumentation since 1987. One of the architects "
               "of Fieldbus, he has been instrumental in the development of "
               "the Foundation Fieldbus specification and also participated "
               "in development of Smar’s Fieldbus products and system. He "
               "is a Senior Member of ISA, VP of the Fieldbus Foundation "
               "marketing society in Singapore, and co-founder of the "
               "Fieldbus Foundation End-User Council in Singapore. He is "
               "the author of the books Fieldbuses for Process Control: "
               "Engineering, Operation and Maintenance and Software for "
               "Automation: Architecture, Integration, and Security. He "
               "received the 1999 ISA award for excellence in documentation "
               "and the 2001 Raymond D. Molloy award."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
