# -*- coding: utf-8 -*-
"""ABOK Unit 25 — Topic 25, Manufacturing Execution Systems & Business Integration.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.326-333
(printed pp.333-340). Three vector figures, two reference lists (6 + 2
entries) and the author bio are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch25a as _a
import abok_ch25b as _b

PAGES_SRC = 8
BYLINE = "Dennis Brandl · ISA, 2006 (2nd ed.)"
TITLE_EN = "Manufacturing Execution Systems &amp; Business Integration"
TITLE_VI = "Hệ thống thực thi sản xuất và tích hợp kinh doanh"
H3_EN = "Topic 25 — Manufacturing Execution Systems &amp; Business Integration"
H3_VI = "Chủ đề 25 — Hệ thống thực thi sản xuất và tích hợp kinh doanh"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> hệ thống thực thi sản xuất (MES) · "
                "tích hợp kinh doanh · ANSI/ISA-95 · Level 0–4 · quản lý vận hành "
                "sản xuất · hoạch định kinh doanh và hậu cần · cấu trúc phân cấp thiết "
                "bị · work center/work unit · lịch sản xuất · điều phối sản xuất · "
                "thực thi sản xuất · thu thập dữ liệu · theo dõi sản xuất · quản lý "
                "tài nguyên · định nghĩa sản phẩm · công thức điều khiển · BOM · "
                "phân tích hiệu suất · KPI · Kanban · JIT · cGMP · OPC · SP95")
    return ("<b>Key terms in this unit.</b> manufacturing execution system (MES) · "
            "business integration · ANSI/ISA-95 · Levels 0-4 · manufacturing "
            "operations management · business planning and logistics · equipment "
            "hierarchy · work centers/work units · production schedule · dispatching · "
            "execution management · data collection · tracking · resource management · "
            "product definition · control recipe · BOM · performance analysis · KPI · "
            "Kanban · JIT · cGMP · OPC · SP95")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này là printed = PDF + 7: "
            "PDF trang 326 mang số in 333, PDF trang 333 mang số in 340; trang in 332 "
            "không có sau Chủ đề 24, và PDF trang 334 / số in 341 mở đầu Chủ đề 26 "
            "“System and Network Security”. Đầu đề chạy là `INTEGRATION AND SOFTWARE – "
            "V` ở trang chẵn và `Chapter 25: Manufacturing Execution Systems &amp; "
            "Business Integration` ở trang lẻ; trang mở đầu không có đầu đề chạy. Mục "
            "lục in được rút gọn; danh sách 13 mục nổi bật (các mục 5–11 thụt lề dưới "
            "mục 4) xác nhận thứ tự thân bài. Thân bài có 16 tiêu đề đánh số, cộng với "
            "`About the Author` là 17 `h4` mỗi ngôn ngữ. Có ba hình, không có bảng hay "
            "phương trình, và hai danh sách tài liệu riêng: 6 mục ở 25.8 và 2 mục ở "
            "25.8.1 (mỗi danh sách bắt đầu từ 1). Giữ `Level 3-4` với dấu gạch nối, "
            "cụm `four rules` nhưng có năm điều kiện a–e, `ANSI/ISA-95.00.02-2001` ở "
            "thân bài nhưng `-2000` trong tài liệu, `Enterprise-Control` (gạch nối) ở "
            "thân bài nhưng `Enterprise/Control` (dấu xéo) trong tài liệu, "
            "`sometime referred to`, số nhiều `Kanbans`, `BR&amp;L` và `Carnegie-Mellon`. "
            "Dấu &amp; trong tiêu đề, đầu đề chạy và `BR&amp;L` đều được thoát. Giữ "
            "nguyên các khung thời gian `Months, weeks, days`; `Days, Shifts, hours, "
            "minutes, seconds`; `Hours, minutes, seconds, subseconds`, mọi tên level, "
            "chuẩn ANSI/ISA-95.00.01-2000 / -03-2005, ANSI/ISA-88.01-1995, OPC, "
            "Fieldbus, SP95, ENTERPRISE/SITE/AREA/PROCESS CELL/PRODUCTION UNIT/"
            "PRODUCTION LINE/WORK CELL/STORAGE ZONE/UNIT/STORAGE UNIT/WORK CENTERS/"
            "WORK UNITS, cùng cGMP, KPI, BOM, Kanban và JIT. Không có ký tự CJK, không "
            "có dấu &amp; trần, không có từ cấm tiếng Tây Ban Nha và không có dấu tiếng "
            "Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF + 7: PDF p.326 carries "
        "printed p.333 and PDF p.333 carries printed p.340; printed p.332 is absent "
        "after Topic 24 and PDF p.334 / printed p.341 begins Topic 26 “System and "
        "Network Security”. The running heads are `INTEGRATION AND SOFTWARE – V` on "
        "even pages and `Chapter 25: Manufacturing Execution Systems &amp; Business "
        "Integration` on odd pages; the opening page has no running head. The printed "
        "TOC is abbreviated; the 13-item highlight list (items 5-11 indented under "
        "item 4) confirms the body order. The body has 16 numbered headings; with "
        "`About the Authors` this gives 17 `h4` per language. There are three "
        "figures, no tables and no equations, plus two separate reference lists: 6 "
        "items in 25.8 and 2 in 25.8.1, each starting at 1. Keep `Level 3-4` with its "
        "hyphen, the wording `four rules` followed by five lettered conditions a-e, "
        "`ANSI/ISA-95.00.02-2001` in the body but `-2000` in the references, "
        "`Enterprise-Control` in the body but `Enterprise/Control` in the "
        "references, `sometime referred to`, the plural `Kanbans`, `BR&amp;L` and "
        "`Carnegie-Mellon`. Ampersands in the title, running head and `BR&amp;L` are "
        "escaped. Keep the verbatim time frames `Months, weeks, days`; `Days, Shifts, "
        "hours, minutes, seconds`; `Hours, minutes, seconds, subseconds`, all level "
        "names, ANSI/ISA-95.00.01-2000 / -03-2005, ANSI/ISA-88.01-1995, OPC, "
        "Fieldbus, SP95, ENTERPRISE/SITE/AREA/PROCESS CELL/PRODUCTION UNIT/"
        "PRODUCTION LINE/WORK CELL/STORAGE ZONE/UNIT/STORAGE UNIT/WORK CENTERS/"
        "WORK UNITS, and cGMP, KPI, BOM, Kanban and JIT. There are no CJK characters, "
        "no bare ampersands, no Spanish guard hits and no Vietnamese leakage into the "
        "English prose."
    )


def body_vi():
    b = [h2("25 — " + TITLE_VI, "25 — " + TITLE_EN)]
    b.append(h3(H3_VI, H3_EN))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Tích hợp MES với hoạch định kinh doanh và hậu cần",
        "Cấu trúc phân cấp thiết bị Level 3",
        "MES và quản lý vận hành sản xuất",
        "Lập lịch sản xuất chi tiết",
        "Điều phối sản xuất",
        "Quản lý thực thi sản xuất",
        "Thu thập dữ liệu sản xuất",
        "Theo dõi sản xuất",
        "Quản lý tài nguyên sản xuất",
        "Quản lý định nghĩa sản phẩm",
        "Phân tích hiệu suất sản xuất",
        "Các hoạt động sản xuất khác",
        "Ranh giới Level 3-4",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Dennis Brandl</b> là chuyên gia tư vấn chính của BR&amp;L Consulting, "
               "chuyên về các ứng dụng CNTT sản xuất, gồm tích hợp kinh doanh với sản "
               "xuất, giải pháp MES, triển khai công thức cho nhà máy nói chung và bảo "
               "mật hệ thống tự động hóa. Trong 25 năm qua ông đã tham gia thiết kế và "
               "triển khai hệ thống tự động hóa cho nhiều lĩnh vực: công nghệ sinh học, "
               "dược phẩm, nhà máy hóa chất và nhà máy lọc dầu, sản xuất thực phẩm, "
               "hàng tiêu dùng đóng gói, hệ thống dựa trên PLC và hệ thống điều khiển "
               "theo mẻ. Ông là thành viên tích cực của Ủy ban Tích hợp Hệ thống "
               "Doanh nghiệp/Kiểm soát SP95 của ISA và là biên tập viên của bộ tiêu "
               "chuẩn SP95. Ông có bằng cử nhân Vật lý và thạc sĩ về Đo lường và Điều "
               "khiển tại Đại học Carnegie-Mellon, cùng bằng thạc sĩ Khoa học Máy tính "
               "tại Đại học Tiểu bang California."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("25 — " + TITLE_EN)]
    b.append(h3(H3_EN))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "MES Integration with Business Planning and Logistics",
        "Level 3 Equipment Hierarchy",
        "MES and Production Operations Management",
        "Detailed Production Scheduling",
        "Production Dispatching",
        "Production Execution Management",
        "Production Data Collection",
        "Production Tracking",
        "Production Resource Management",
        "Product Definition Management",
        "Production Performance Analysis",
        "Other Manufacturing Activities",
        "Level 3-4 Boundary",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Dennis Brandl</b> is the chief consultant for BR&amp;L Consulting, "
               "specializing in Manufacturing IT applications, including "
               "business-to-manufacturing integration, MES solutions, general, and "
               "site recipe implementations, and automation system security. He has "
               "been involved in automation system design and implementation in a "
               "wide range of applications over the past 25 years. They have included "
               "biotech, pharmaceutical, chemical plants and oil refineries, food "
               "manufacturing, consumer packaged goods, PLC-based systems, and batch "
               "control systems. He is an active member of ISA’s SP95 Enterprise/Control "
               "System Integration Committee and is editor of the set of SP95 "
               "standards. He has a BS in Physics and an MS in Measurement and Control "
               "from Carnegie-Mellon University, and an MS in Computer Science from "
               "California State University."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
