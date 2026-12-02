# -*- coding: utf-8 -*-
"""ABOK Unit 37 — Topic 37, Interpersonal Skills.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF
pp.458-467 (printed pp.473-482). Here the offset is printed = PDF + 15;
PDF p.468 / printed p.483 opens Appendix A. One figure module supplies
the vector redraw and three writer modules cover the prose and the 15
references. The shell supplies the title page, 17 highlights, byline,
author bio, source note, key terms and copyright line.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch37a as _a
import abok_ch37b as _b
import abok_ch37c as _c

PAGES_SRC = 10
BYLINE = "David Adler · ISA, 2006 (2nd ed.)"
TITLE_EN = "Interpersonal Skills"
TITLE_VI = "Kỹ năng giao tiếp giữa các cá nhân"

HI_EN = [
    "Communication",
    "Presentations",
    "Reports",
    "E-Mail Etiquette",
    "Conversations",
    "People",
    "Roles and Responsibilities",
    "Social Styles",
    "Interviews",
    "Negotiations",
    "Conflict Resolution",
    "Leadership",
    "Motivation",
    "Leading Meetings",
    "Leading Teams",
    "Working with Stakeholders",
    "Building Consensus",
]

HI_VI = [
    "Giao tiếp",
    "Thuyết trình",
    "Báo cáo",
    "Quy tắc ứng xử qua e-mail",
    "Trò chuyện",
    "Con người",
    "Vai trò và trách nhiệm",
    "Phong cách xã hội",
    "Phỏng vấn",
    "Đàm phán",
    "Giải quyết xung đột",
    "Lãnh đạo",
    "Động lực",
    "Chủ trì cuộc họp",
    "Dẫn dắt nhóm",
    "Làm việc với các bên liên quan",
    "Xây dựng sự đồng thuận",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> kỹ năng giao tiếp · "
                "thuyết trình · báo cáo · quy tắc ứng xử qua e-mail · "
                "giao tiếp · vai trò và trách nhiệm · phong cách xã hội · "
                "phỏng vấn · đàm phán · giải quyết xung đột · lãnh đạo · "
                "động lực · chủ trì cuộc họp · dẫn dắt nhóm · bên liên quan · "
                "đồng thuận · driver · expressive · amiable · analytical")
    return ("<b>Key terms in this unit.</b> interpersonal skills · "
            "communication · presentations · reports · e-mail etiquette · "
            "conversations · people · roles and responsibilities · "
            "social styles · interviews · negotiations · conflict resolution · "
            "leadership · motivation · leading meetings · leading teams · "
            "stakeholders · consensus · driver · expressive · amiable · "
            "analytical")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở đơn vị này độ lệch là "
            "printed = PDF + 15: PDF trang 458 mang số in 473, PDF trang 467 "
            "mang số in 482. PDF trang 468 / số in 483 mở đầu Phụ lục A "
            "“Control Equipment Structure”; không có trang nào thiếu trong "
            "phạm vi 458–467. Đầu đề chạy là `473` ở trang mở đầu, "
            "`WORK STRUCTURE – VII` ở các trang chẵn và "
            "`Chapter 37: Interpersonal Skills` ở các trang lẻ. Có 17 mục "
            "nổi bật và 20 tiêu đề đánh số 37.1–37.6 kể cả mục con; cộng với "
            "`About the Author` thì mỗi ngôn ngữ có 21 `h4`. Có một hình "
            "vector (37-1), không có bảng HTML, không có phương trình, không "
            "có chú thích cuối trang, 15 tài liệu được đánh số 1–15 và một "
            "tiểu sử tác giả. Mục nổi bật ghi `E-Mail Etiquette` nhưng tiểu "
            "mục ghi `37.2.3 E-mail Etiquette`; mục nổi bật ghi `Interviews` "
            "nhưng ô trong Figure 37-1 ghi `Interview Styles`, và ô "
            "`Leadership` gồm năm dòng `Motivation`, `Meetings`, `Teams`, "
            "`Stakeholders`, `Consensus`. Giữ nguyên các trích dẫn trong "
            "văn bản như `(Gruhn 2003)`, `(Ulman 1972)`, `(Patterson 2002)`, "
            "`(Boehm 1981)`, `(Smith 2005)`, `(Wilson 1999)`, `(Byham 1979)`, "
            "`(Benedict 2005)`, `(Davis 1992)`, `(Block 1996)`, "
            "`(Scholtes 2003)`, `(Strobel 2003)`, `(Lough 2001)`, "
            "`(Block 2000)`, cùng `20%`, `80%`, `25%`, `1) ... 2) ... 3) ...`, "
            "`Targeted Selection®`, `www.backdoorselling.com`, "
            "`www.ddiworld.com`, `www.brilligsys.com`, "
            "`www.wilsonlearning.com (retrieved 06/21/2005)`, "
            "`37 different times`, `Lilly’s`, `“Engineering Excellence "
            "Award”`, `Engineers’` và `Roles &amp; Responsibilities`. Các "
            "lỗi OCR `Indi\\ufffevidual`, `McGraw\\ufffeHill` và "
            "`automa\\ufffetion` đã được đối chiếu với hình ảnh thành "
            "`Individual`, `McGraw-Hill` và `automation`. Mọi dấu &amp; đều "
            "được thoát. Không có ký tự CJK, không có dấu &amp; trần, không "
            "có từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt lọt vào "
            "phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF + 15: PDF "
        "p.458 carries printed p.473 and PDF p.467 carries printed p.482. "
        "PDF p.468 / printed p.483 opens Appendix A “Control Equipment "
        "Structure”; no page is missing inside 458-467. The running heads "
        "are `473` on the opening page, `WORK STRUCTURE – VII` on even pages "
        "and `Chapter 37: Interpersonal Skills` on odd pages. There are 17 "
        "highlights and 20 numbered headings 37.1-37.6 including "
        "subsections; with `About the Author` this gives 21 `h4` per "
        "language. There is one vector figure (37-1), no HTML table, no "
        "equations, no footnotes, 15 references numbered 1-15 and one author "
        "bio. The highlight says `E-Mail Etiquette` but the subsection says "
        "`37.2.3 E-mail Etiquette`; the highlight says `Interviews` but the "
        "Figure 37-1 box says `Interview Styles`, and its `Leadership` box "
        "has five lines, `Motivation`, `Meetings`, `Teams`, `Stakeholders`, "
        "`Consensus`. Keep the in-text citations `(Gruhn 2003)`, "
        "`(Ulman 1972)`, `(Patterson 2002)`, `(Boehm 1981)`, `(Smith 2005)`, "
        "`(Wilson 1999)`, `(Byham 1979)`, `(Benedict 2005)`, `(Davis 1992)`, "
        "`(Block 1996)`, `(Scholtes 2003)`, `(Strobel 2003)`, `(Lough 2001)` "
        "and `(Block 2000)`, together with `20%`, `80%`, `25%`, "
        "`1) ... 2) ... 3) ...`, `Targeted Selection®`, "
        "`www.backdoorselling.com`, `www.ddiworld.com`, "
        "`www.brilligsys.com`, "
        "`www.wilsonlearning.com (retrieved 06/21/2005)`, "
        "`37 different times`, `Lilly’s`, `“Engineering Excellence "
        "Award”`, `Engineers’` and `Roles &amp; Responsibilities`. The OCR "
        "artifacts `Indi\\ufffevidual`, `McGraw\\ufffeHill` and "
        "`automa\\ufffetion` were corrected from the page images to "
        "`Individual`, `McGraw-Hill` and `automation`. Every ampersand is "
        "escaped. There are no CJK characters, no bare ampersands, no "
        "Spanish guard hits and no Vietnamese leakage into the English "
        "prose."
    )


def body_vi():
    b = [h2("37 — " + TITLE_VI, "37 — " + TITLE_EN)]
    b.append(h3("Chủ đề 37 — Kỹ năng giao tiếp giữa các cá nhân",
                "Topic 37 — Interpersonal Skills"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>David J. Adler</b> là Chuyên gia Tư vấn Kỹ thuật Cấp cao "
               "và trưởng nhóm Kỹ thuật Điều khiển Quá trình tại Trung tâm "
               "Kỹ thuật của Lilly. Ông đã làm việc tại Lilly 30 năm và có "
               "nhiều nhiệm vụ kỹ thuật và lãnh đạo đa dạng trong phát triển, "
               "dịch vụ kỹ thuật, dự án, quy trình và kỹ thuật tự động hóa. "
               "Ông nhận giải “Engineering Excellence Award” của Lilly năm "
               "2000 cho thành tựu suốt đời trong công nghệ kỹ thuật. Thời "
               "gian rảnh, ông tham gia Đại học Purdue và các tổ chức sinh "
               "viên địa phương tại nhà thờ. Ông nhận Giải Platinum của "
               "Society of Hispanic Professional Engineers vì những đóng "
               "góp xuất sắc cho chi hội sinh viên Purdue năm 2001."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("37 — " + TITLE_EN)]
    b.append(h3("Topic 37 — Interpersonal Skills"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>David J. Adler</b> is a Senior Engineering Consultant and "
               "Process Control Engineering group leader in Lilly’s "
               "Engineering Technical Center. He has been with Lilly for 30 "
               "years and has had a wide variety of engineering and "
               "leadership assignments in development, tech service, "
               "project, process, and automation engineering. He received "
               "Lilly’s “Engineering Excellence Award” in 2000 for his "
               "lifetime achievement in engineering technology. In his spare "
               "time, he is involved with Purdue University and local church "
               "student organizations. He received the Society of Hispanic "
               "Professional Engineers’ Platinum Award for exemplary "
               "contributions to the Purdue student chapter in 2001."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
