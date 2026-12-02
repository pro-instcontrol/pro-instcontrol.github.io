# -*- coding: utf-8 -*-
"""ABOK Unit 31 — Topic 31, Operator Training.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.380-385
(printed pp.391-396). One bilingual table, four bibliography entries and
the author bio are reproduced in EN and VI. No figures or equations
occur in this unit.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch31a as _a
import abok_ch31b as _b

PAGES_SRC = 6
BYLINE = "Joseph A. Ruder · ISA, 2006 (2nd ed.)"
TITLE_EN = "Operator Training"
TITLE_VI = "Đào tạo người vận hành"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> đào tạo người vận hành · "
                "quá trình đào tạo · quá trình học tập · OJT (đào tạo tại "
                "chỗ làm) · CBT (đào tạo bằng máy tính) · CR (đào tạo lớp "
                "học theo lịch) · động lực · củng cố · ghi nhớ · chuyển giao "
                "kiến thức · học tập của người lớn · “train the trainer” · "
                "mô phỏng động · “tie back” · “virtual plant” · đánh giá "
                "và cải tiến")
    return ("<b>Key terms in this unit.</b> operator training · training "
            "process · learning process · OJT (on-the-job training) · CBT "
            "(computer-based training) · CR (scheduled classroom training) "
            "· motivation · reinforcement · retention · transference · "
            "adult learning · “train the trainer” · dynamic simulation · "
            "“tie back” · “virtual plant” · evaluation and improvement")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở đơn vị này độ lệch đổi từ "
            "printed = PDF + 8 sang printed = PDF + 11: PDF trang 380 "
            "mang số in 391, PDF trang 385 mang số in 396; ba trang in bị "
            "thiếu ở đơn vị trước được hấp thụ ở đây. PDF trang 386 / số in "
            "397 mở đầu Chủ đề 32 “Checkout, System Testing, and Startup” "
            "của Michael Cable. Không có trang nào bị thiếu trong phạm vi "
            "380–385. Đầu đề chạy là `391` ở trang mở đầu, "
            "`DEPLOYMENT AND MAINTENANCE – VI` ở các trang chẵn và "
            "`Chapter 31: Operator Training` ở các trang lẻ. Có bốn mục "
            "nổi bật, 16 tiêu đề đánh số 31.1–31.6 kể cả mục con; cộng với "
            "`About the Author` thì mỗi ngôn ngữ có 17 `h4`. Không có hình, "
            "có một bảng (Bảng 31-1), không có phương trình và không có chú "
            "thích cuối trang. Bốn tài liệu nằm trong một danh sách; một "
            "tiểu sử tác giả. Giữ nguyên chú thích nguồn của bảng `(Reproduced "
            "from ARC Insight # 2005 –21MPH, April 28, 2005—Reprinted with "
            "Permission. Courtesy: ARC Advisory Group)`, khác với "
            "`ARC Insight #2005-21MPH` ở tài liệu 1. Giữ `OJT – On-the-Job "
            "Training`, `CBT – Computer-Based Training`, `CR – Scheduled "
            "Classroom Training`, dấu cách trước dấu `%`, gạch ngang dài ở "
            "hai dòng Startup và gạch nối ở hai dòng Shutdown. Giữ các lỗi in "
            "`Both can to be used`, `help students retained`, `hard to put "
            "hard numbers`, cùng các cụm trong dấu ngoặc kép `“train the "
            "trainer”`, `“Click and Drag”`, `“unlearning”`, `“human touch”`, "
            "`“virtual plant”`, `“tie back”`, `“what if”`, `“steady state”`. "
            "Tiểu sử giữ `Nestlé Purina PetCare`, `St. Louis, Mo.`, `E&amp;I "
            "engineer`, `Monsanto-John F. Queeney Plant`, `Fisher-Provox`, "
            "`advance control workshops` (không phải `advanced`) và "
            "`Principal Control engineer` với `engineer` viết thường. Mọi "
            "dấu &amp; đều được thoát. Không có ký tự CJK, không có dấu &amp; "
            "trần, không có từ cấm tiếng Tây Ban Nha và không có dấu tiếng "
            "Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here changes from printed = PDF + "
        "8 to printed = PDF + 11: PDF p.380 carries printed p.391 and "
        "PDF p.385 carries printed p.396; the three printed pages missing "
        "from the previous unit are absorbed here. PDF p.386 / printed "
        "p.397 opens Topic 32 “Checkout, System Testing, and Startup” by "
        "Michael Cable. No page is missing inside 380-385. The running "
        "heads are `391` on the opening page, `DEPLOYMENT AND MAINTENANCE – "
        "VI` on even pages and `Chapter 31: Operator Training` on odd "
        "pages. There are four highlights and 16 numbered headings "
        "31.1-31.6 including subsections; with `About the Author` this "
        "gives 17 `h4` per language. There are no figures, one table "
        "(Table 31-1), no equations and no footnotes; four references "
        "appear in one list and there is one author bio. Keep the table's "
        "source credit `(Reproduced from ARC Insight # 2005 –21MPH, April "
        "28, 2005—Reprinted with Permission. Courtesy: ARC Advisory "
        "Group)`, which differs from `ARC Insight #2005-21MPH` in "
        "reference 1. Keep `OJT – On-the-Job Training`, `CBT – "
        "Computer-Based Training`, `CR – Scheduled Classroom Training`, "
        "the space before each `%`, the en dashes in the two Startup rows "
        "and the hyphens in the two Shutdown rows. Keep the printed "
        "`Both can to be used`, `help students retained`, `hard to put "
        "hard numbers`, and the quoted `“train the trainer”`, `“Click and "
        "Drag”`, `“unlearning”`, `“human touch”`, `“virtual plant”`, "
        "`“tie back”`, `“what if”` and `“steady state”`. The bio keeps "
        "`Nestlé Purina PetCare`, `St. Louis, Mo.`, `E&amp;I engineer`, "
        "`Monsanto-John F. Queeney Plant`, `Fisher-Provox`, `advance "
        "control workshops` (not `advanced`) and `Principal Control "
        "engineer` with a lowercase `engineer`. Every ampersand is "
        "escaped. There are no CJK characters, no bare ampersands, no "
        "Spanish guard hits and no Vietnamese leakage into the English "
        "prose."
    )


def body_vi():
    b = [h2("31 — " + TITLE_VI, "31 — " + TITLE_EN)]
    b.append(h3("Chủ đề 31 — Đào tạo người vận hành",
                "Topic 31 — Operator Training"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Quá trình đào tạo",
        "Chuẩn bị",
        "Phong cách đào tạo",
        "Đánh giá và cải tiến",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Joseph A. Ruder</b> là Kỹ sư Điều khiển Chính tại Nestlé "
               "Purina PetCare, St. Louis, Mo. Trước đây ông là đồng chủ "
               "sở hữu một công ty tích hợp hệ thống và làm kỹ sư hệ thống "
               "cho một đại diện địa phương của Fisher Controls. Ông bắt đầu "
               "sự nghiệp với tư cách kỹ sư E&amp;I tại Nhà máy Monsanto-John "
               "F. Queeney. Ông đã làm việc rộng rãi với các hệ thống điều "
               "khiển liên tục và theo mẻ trên khắp thế giới, đồng thời "
               "thúc đẩy việc dùng mô phỏng động trong phát triển hệ thống "
               "điều khiển và đào tạo người vận hành. Ông đã viết các bài "
               "cho ISA, các Nhóm Người dùng Fisher-Provox và các hội thảo "
               "điều khiển tiên tiến tổ chức bởi Đại học Purdue. Ruder là Kỹ sư "
               "Chuyên nghiệp được đăng ký tại bang Missouri. Gần đây ông "
               "tham gia phát triển chương trình ISA Certified Automation "
               "Professional."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("31 — " + TITLE_EN)]
    b.append(h3("Topic 31 — Operator Training"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Training Process",
        "Preparation",
        "Training Styles",
        "Evaluation and Improvement",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Joseph A. Ruder</b> is a Principal Control engineer for "
               "Nestlé Purina PetCare, St. Louis, Mo. He previously was "
               "co-owner of a systems integration company and worked as a "
               "systems engineer for a local Fisher Controls representative. "
               "He began his career as an E&amp;I engineer at the "
               "Monsanto-John F. Queeney Plant. He has worked extensively "
               "with batch and continuous controls systems around the world, "
               "and has also worked to promote the use of dynamic simulations "
               "in control system development and operator training. He has "
               "written papers for ISA, Fisher-Provox User Groups, and "
               "advance control workshops held by Purdue University. Ruder "
               "is a Professional Engineer registered with the state of "
               "Missouri. He was recently involved in the development of "
               "the ISA Certified Automation Professional program."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
