# -*- coding: utf-8 -*-
"""ABOK Unit 30 — Topic 30, Custom Software.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.375-379
(printed pp.383-387). One bilingual table, one bibliography entry and the
author bio are reproduced in EN and VI. Printed pp.388-390 are absent from
the supplied PDF. No figures or equations occur in this unit.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch30a as _a
import abok_ch30b as _b

PAGES_SRC = 5
BYLINE = "Richard “Dick” Caro · ISA, 2006 (2nd ed.)"
TITLE_EN = "Custom Software"
TITLE_VI = "Phần mềm tùy biến"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> lập trình tùy biến · "
                "đặc tả sản xuất · software design specification (SDS) · "
                "lập trình mô-đun · lập trình hướng đối tượng · Sequential "
                "Function Chart (SFC) · IEC 61131-3 · LD / FBD / IL / ST · "
                "kiểm soát phiên bản · outsourcing · peer review · "
                "Java Script · Visual Basic.net · C# (C-Sharp) · JVM · "
                "XHTML · XML/DTD · thử nghiệm phần mềm")
    return ("<b>Key terms in this unit.</b> custom programming · "
            "manufacturing specification · software design specification "
            "(SDS) · modular programming · object-oriented programming · "
            "Sequential Function Chart (SFC) · IEC 61131-3 · LD / FBD / IL "
            "/ ST · revision control · outsourcing · peer review · "
            "Java Script · Visual Basic.net · C# (C-Sharp) · JVM · XHTML · "
            "XML/DTD · software testing")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Trong phạm vi đơn vị này độ lệch "
            "là printed = PDF + 8: PDF trang 375 mang số in 383 và PDF trang "
            "379 mang số in 387. Sau đó bản PDF được cung cấp nhảy thẳng tới "
            "số in 391 ở PDF trang 380, nên <b>các trang in 388–390 không có "
            "trong nguồn</b>; PDF trang 380 / số in 391 mở đầu Chủ đề 31 "
            "“Operator Training” của Joseph A. Ruder. Đơn vị 30 tự nó kết "
            "thúc trọn vẹn ở số in 387 bằng 30.7 References và tiểu sử tác "
            "giả, không bị cắt giữa câu, nên không chèn ô MISSING PAGE. Đầu "
            "đề chạy là `383` ở trang mở đầu, `INTEGRATION AND SOFTWARE – V` "
            "ở các trang chẵn và `Chapter 30: Custom Software` ở các trang "
            "lẻ. Có năm mục nổi bật, bảy tiêu đề đánh số 30.1–30.7 nhưng "
            "không có mục con được đánh số; cộng với `About the Author` thì "
            "mỗi ngôn ngữ có 8 `h4`. Không có hình, có một bảng (Bảng 30-1), "
            "không có phương trình và không có chú thích cuối trang; một "
            "tài liệu nằm trong một danh sách; một tiểu sử tác giả. Giữ "
            "nguyên lỗi chiếu dẫn `paragraph 30.2.1` ở 30.6 dù không có mục "
            "30.2.1 trong sách, cách viết `Java Script` có dấu cách trong "
            "bảng nhưng `JavaScript` ở thân bài, `Visual Basic.net` với `n` "
            "thường trong bảng nhưng `Visual Basic.NET` ở thân bài, `C# "
            "(C-Sharp)`, `see-sharp`, `XHTML (extended HTML.)` với dấu chấm "
            "trong ngoặc, `Microsoft Window’s platforms`, `Macromedia "
            "DreamWeaver`, `Sun Microsystems`, `“outsourcing.”`, "
            "`“independent”`, `“5.25.aa”` và cách giải thích hai mươi bảy "
            "bản thử nghiệm. Tiểu sử giữ `BS ChE`, `MS ChE`, `Acton, Mass.`, "
            "`ISA SP50`, `ISA/ANSI-50.02`, `IEC 61158`, `Life-Fellow` và "
            "`Consumers Guide`. Mọi dấu &amp; đều được thoát. Không có ký tự "
            "CJK, không có dấu &amp; trần, không có từ cấm tiếng Tây Ban "
            "Nha và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> Inside this unit the offset is printed = PDF "
        "+ 8: PDF p.375 carries printed p.383 and PDF p.379 carries printed "
        "p.387. The supplied PDF then jumps straight to printed p.391 at "
        "PDF p.380, so <b>printed pp.388-390 are absent from the source</b>; "
        "PDF p.380 / printed p.391 begins Topic 31 “Operator Training” by "
        "Joseph A. Ruder. Unit 30 itself ends cleanly on printed p.387 with "
        "30.7 References and the author bio, with no mid-sentence cut-off, "
        "so no MISSING PAGE placeholder is emitted. The running heads are "
        "`383` on the opening page, `INTEGRATION AND SOFTWARE – V` on even "
        "pages and `Chapter 30: Custom Software` on odd pages. There are "
        "five highlights and seven numbered headings 30.1-30.7 with no "
        "numbered subsections; with `About the Author` this gives 8 `h4` per "
        "language. There are no figures, one table (Table 30-1), no "
        "equations and no footnotes; one reference appears in one list and "
        "there is one author bio. Keep the printed cross-reference "
        "`paragraph 30.2.1` in 30.6 even though no subsection 30.2.1 is "
        "printed, `Java Script` with a space in the table versus `JavaScript` "
        "in prose, `Visual Basic.net` with a lowercase `n` in the table "
        "versus `Visual Basic.NET` in prose, `C# (C-Sharp)`, `see-sharp`, "
        "`XHTML (extended HTML.)` with the period inside the parenthesis, "
        "`Microsoft Window’s platforms`, `Macromedia DreamWeaver`, "
        "`Sun Microsystems`, `“outsourcing.”`, `“independent”`, "
        "`“5.25.aa”` and its printed explanation as the twenty-seventh "
        "revision being tested. The bio keeps `BS ChE`, `MS ChE`, "
        "`Acton, Mass.`, `ISA SP50`, `ISA/ANSI-50.02`, `IEC 61158`, "
        "`Life-Fellow` and `Consumers Guide`. Every ampersand is escaped. "
        "There are no CJK characters, no bare ampersands, no Spanish guard "
        "hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("30 — " + TITLE_VI, "30 — " + TITLE_EN)]
    b.append(h3("Chủ đề 30 — Phần mềm tùy biến",
                "Topic 30 — Custom Software"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Đặc tả",
        "Lập trình",
        "Kiểm soát phiên bản",
        "Tìm nguồn thực hiện",
        "Thử nghiệm",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Richard “Dick” Caro</b> có bằng BS ChE từ Đại học Florida "
               "và bằng MS ChE từ Đại học Bang Louisiana. Ông là chuyên gia "
               "tư vấn độc lập làm việc cho CMC Associates ở Acton, Mass. "
               "Ông đã làm việc với các hệ thống tự động hóa trong ngành "
               "hóa chất và giấy cũng như cho Foxboro, Modcomp, Arthur D. "
               "Little và ARC Advisory Group. Ông là thành viên sáng lập "
               "ủy ban tiêu chuẩn ISA SP50 năm 1985 và đã quản lý ủy ban này "
               "cùng ủy ban tiêu chuẩn IEC Fieldbus để hoàn thành các tiêu "
               "chuẩn ISA/ANSI-50.02 và IEC 61158 từ năm 1993 đến 2000. Ông "
               "đã nhận ba giải thưởng ISA cho công tác tiêu chuẩn hóa, "
               "trong đó có Giải Tiêu chuẩn ISA năm 2000. Ông là Life-Fellow "
               "của ISA và là Chuyên gia Tự động hóa ISA được chứng nhận. "
               "Ông đã viết ba sách: Automation Network Selection, Wireless "
               "Networks for Industrial Automation và Consumers Guide to "
               "Fieldbus Network Equipment for Process Control. Caro cũng "
               "đóng góp các chương cho sách Process Software and Digital "
               "Networks, cũng như các chương khác trong cuốn Hướng dẫn về "
               "Nền tảng Tri thức Tự động hóa này."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("30 — " + TITLE_EN)]
    b.append(h3("Topic 30 — Custom Software"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Specification",
        "Programming",
        "Revision Control",
        "Sourcing",
        "Testing",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Richard “Dick” Caro</b> has a BS ChE from University of "
               "Florida and a MS ChE from Louisiana State University. He is "
               "an independent consultant working for CMC Associates in "
               "Acton, Mass. He has worked on automation systems in the "
               "chemical and paper industries as well as for Foxboro, "
               "Modcomp, Arthur D. Little, and ARC Advisory Group. He was a "
               "founding member of the ISA SP50 standards committee in 1985 "
               "and managed this committee and the IEC Fieldbus standards "
               "committee to complete the ISA/ANSI-50.02 and IEC 61158 "
               "Fieldbus standard from 1993 to 2000. He has received three "
               "ISA awards for this standards work including the 2000 ISA "
               "Standards Award. He is a Life-Fellow of the ISA and an ISA "
               "Certified Automation Professional. He has authored three "
               "books: Automation Network Selection, Wireless Networks for "
               "Industrial Automation, and Consumers Guide to Fieldbus "
               "Network Equipment for Process Control. Caro has also "
               "contributed chapters in the book Process Software and "
               "Digital Networks, as well as other chapters in this Guide "
               "to the Automation Body of Knowledge."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
