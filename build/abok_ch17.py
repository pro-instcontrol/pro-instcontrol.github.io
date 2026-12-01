# -*- coding: utf-8 -*-
"""ABOK Unit 17 — Topic 17, Building Automation.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 218-227
(printed pp. 217-226). Three figures, one 49-row points table, no equations,
no numbered reference list, and the singular author bio are reproduced in EN
and VI.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch17a as _a
import abok_ch17b as _b

PAGES_SRC = 10
BYLINE = "Ken Sinclair · ISA, 2006 (2nd ed.)"
TITLE_EN = "Building automation"
TITLE_VI = "Tự động hóa tòa nhà"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> tự động hóa tòa nhà · BAS · "
                "BMS · FMS · EMS · EMCS · CCS · HVAC · điều khiển số trực tiếp "
                "(DDC) · BACnet · LonWorks · TCP/IP · oBIX · Niagara · "
                "CtrlSpecBuilder™ · Web services · Building Intelligence "
                "Quotient (BIQ)")
    return ("<b>Key terms in this unit.</b> building automation · BAS · BMS · "
            "FMS · EMS · EMCS · CCS · HVAC · Direct Digital Control (DDC) · "
            "BACnet · LonWorks · TCP/IP · oBIX · Niagara · CtrlSpecBuilder™ · "
            "Web services · Building Intelligence Quotient (BIQ)")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này thay đổi: PDF "
            "trang 218 mang số in 217, các trang in 217–226 liền nhau, và PDF "
            "trang 228 nhảy sang số in 229 (thiếu các trang in 227–228) để mở "
            "đầu Chủ đề 18 “Alarm Management” của Nick Sands. Đầu đề chạy là "
            "`ADVANCED CONTROL TOPICS – III` ở trang chẵn và `Chapter 17: "
            "Building Automation` ở trang lẻ. Phần Điểm nổi bật của chủ đề có "
            "đúng sáu mục. Mục nổi bật `History of the Evolution to Direct "
            "Digital Control (DDC)` khác tiêu đề 17.2 `History of the Evolution "
            "to Direct Digital Control or DDC`; giữ cả hai. Tiêu đề 17.1 in "
            "`Introduction &amp; Overview`. Giữ nguyên `air handing system` "
            "(không phải `handling`) ở 17.1, `Gridwise`, `oBIX ,` có dấu cách "
            "trước dấu phẩy, `It's` với dấu nháy thẳng, `CtrlSpecBuilder™`, "
            "`ASHRAE Guideline 13-2000` và `CSI MasterFormat for section 15900`. "
            "Bốn xu hướng Web services ở 17.5 dùng dấu gạch nối sau mỗi nhan "
            "đề; giữ `Information Model: The Key to Integration`, `Eric Craton`, "
            "`Dave Robin` và `Automated Logic Corp., Atlanta, Ga.` Trích đoạn "
            "17.6 mở bằng dấu nháy kép mà không đóng dấu nháy ở đoạn đầu; giữ "
            "`saviour`, `Building Operations Specialist`, `cost effective` và "
            "`re-focus`. 17.8 liệt kê đúng tám nguồn học tập với cách viết tên "
            "và địa chỉ nguyên bản, gồm `Intelligent &amp; Integrated Buildings "
            "Council` và đường dẫn CABA được nối sau khi gãy dòng. Bảng 17-1 "
            "giữ nguyên 49 dòng điểm, các mnemonic, loại điểm, cột phần cứng "
            "DO/DI/AO/AI và dòng Total `4 1 5 5 34`; chú thích nguồn của BC "
            "Buildings Corp. được giữ lại. Ba hình đều là bản vẽ lại dạng "
            "vector: Figure 17-2 giữ tiêu đề `BCBC VARIABLE AIR VOLUME TYPE L "
            "(VAV:L) - GRAPHIC`, thanh menu và một tập dòng ngôn ngữ điều "
            "khiển in đúng; Figure 17-3 giữ ba lời gọi số và tên ba bảng. "
            "Không có phương trình hay danh sách tài liệu tham khảo đánh số. "
            "Tiểu sử giữ `to insure acceptance` (không phải `ensure`) và "
            "`100+ computerized control conversions`. Mọi dấu &amp; trong HTML "
            "đều được thoát. Không có ký tự CJK, không có từ cấm tiếng Tây Ban "
            "Nha và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset changes in this unit: PDF p.218 "
        "carries printed p.217, printed pp.217–226 are continuous, and PDF "
        "p.228 jumps to printed p.229 (printed pp.227–228 are absent) to begin "
        "Topic 18 “Alarm Management” by Nick Sands. The running heads are "
        "`ADVANCED CONTROL TOPICS – III` on even pages and `Chapter 17: "
        "Building Automation` on odd pages. The Topic Highlights contain "
        "exactly six items. The highlight `History of the Evolution to Direct "
        "Digital Control (DDC)` differs from heading 17.2 `History of the "
        "Evolution to Direct Digital Control or DDC`; both are kept. Heading "
        "17.1 prints `Introduction &amp; Overview`. Keep `air handing system` "
        "(not `handling`) in 17.1, `Gridwise`, `oBIX ,` with a space before the "
        "comma, `It's` with a straight apostrophe, `CtrlSpecBuilder™`, "
        "`ASHRAE Guideline 13-2000` and `CSI MasterFormat for section 15900`. "
        "The four Web-services trends in 17.5 use a hyphen after each label; "
        "keep `Information Model: The Key to Integration`, `Eric Craton`, "
        "`Dave Robin` and `Automated Logic Corp., Atlanta, Ga.` The 17.6 "
        "excerpt opens with double quotes but does not close them in the "
        "first paragraph; keep `saviour`, `Building Operations Specialist`, "
        "`cost effective` and `re-focus`. Section 17.8 lists exactly eight "
        "learning resources with their printed names and URLs, including "
        "`Intelligent &amp; Integrated Buildings Council` and the CABA URL "
        "joined across a printed line break. Table 17-1 keeps all 49 points, "
        "the mnemonics, point types, DO/DI/AO/AI hardware columns and the "
        "`4 1 5 5 34` Total row, together with the BC Buildings Corp. credit. "
        "All three figures are vector redraws: Figure 17-2 retains "
        "`BCBC VARIABLE AIR VOLUME TYPE L (VAV:L) - GRAPHIC`, the menu bar and "
        "a set of printed control-language lines, while Figure 17-3 retains "
        "the three numbered callouts and panel titles. There are no equations "
        "and no numbered reference list. The bio keeps `to insure acceptance` "
        "(not `ensure`) and `100+ computerized control conversions`. Every "
        "literal ampersand is escaped as `&amp;`. There are no CJK characters, "
        "no Spanish guard hits and no Vietnamese leakage into the English "
        "prose."
    )


def body_vi():
    b = [h2("17 — " + TITLE_VI, "17 — " + TITLE_EN)]
    b.append(h3("Chủ đề 17 — Tự động hóa tòa nhà",
                "Topic 17 — Building Automation"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Lịch sử phát triển đến Điều khiển Số Trực tiếp (DDC)",
        "Ví dụ về Ứng dụng của DDC",
        "Sử dụng Giao thức Mở trong Tự động hóa Tòa nhà",
        "Cách Chỉ định Hệ thống Tự động hóa Tòa nhà",
        "Tương lai của Web services trong Tự động hóa Tòa nhà",
        "Hướng dẫn Vận hành Cơ sở vật chất dựa trên Web",
    ]))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Ken Sinclair là chủ sở hữu và biên tập viên của "
               "AutomatedBuildings.com, một tạp chí trực tuyến và nguồn tài "
               "nguyên Web cung cấp tin tức và kết nối Web cho ngành đang phát "
               "triển nhanh về tự động hóa và triển khai các tòa nhà thông "
               "minh, tích hợp. Ông là thành viên sáng lập và từng là chủ tịch "
               "của cả chi hội địa phương của Association of Energy Engineers "
               "(AEE) và chi hội Vancouver Island của American Society of "
               "Heating, Refrigerating and Air-Conditioning Engineers "
               "(ASHRAE). Ông đã giám sát hơn 100+ lần chuyển đổi điều khiển "
               "máy tính, làm việc chặt chẽ với người vận hành tòa nhà để insure "
               "acceptance (đảm bảo sự chấp nhận) đối với công nghệ mới này."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("17 — " + TITLE_EN)]
    b.append(h3("Topic 17 — Building Automation"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "History of the Evolution to Direct Digital Control (DDC)",
        "Example of the Application of DDC",
        "Open Protocols Use in Building Automation",
        "How to Specify Building Automation Systems",
        "Future of Web Services in Building Automation",
        "Web-Based Facilities Operations Guide",
    ]))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("Ken Sinclair is owner and editor of AutomatedBuildings.com, an "
               "online magazine and Web resource providing news and Web "
               "connection to the rapidly evolving industry that automates "
               "and implements intelligent, integrated buildings. He is a "
               "founding member and a past president of both the local chapter "
               "of Association of Energy Engineers (AEE) and the Vancouver "
               "Island Chapter of the American Society of Heating, "
               "Refrigerating and Air-Conditioning Engineers (ASHRAE). He has "
               "overseen 100+ computerized control conversions, working "
               "closely with building operators to insure acceptance of this "
               "new technology."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
