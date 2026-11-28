# -*- coding: utf-8 -*-
"""Chapter 22 — Radio frequency radiation and static electricity.

Unofficial bilingual study reader of Alan McMillan, *Electrical Installations
in Hazardous Areas* (Butterworth-Heinemann, 1998), printed pp. 616-649
(PDF pp. 637-670). This final unit also carries the book's printed Glossary
and Index. The chapter has four vector figures, three tables, no body
displayed equations and four references.

Prose and back matter are assembled from ten sequential source-order modules.
The shell owns the chapter h2, the two back-matter h3 headings, the four
printed references, glossary, source-quirk note and copyright.
"""
from mcmillan_common import h2, h3, note, p, refs

import mcmillan_ch22a as _a
import mcmillan_ch22b as _b
import mcmillan_ch22c as _c
import mcmillan_ch22d as _d
import mcmillan_gloss_a as _g1
import mcmillan_gloss_b as _g2
import mcmillan_idx_a as _i1
import mcmillan_idx_b as _i2
import mcmillan_idx_c as _i3

PAGES_SRC = 34
BYLINE = "Alan McMillan · Electrical Installations in Hazardous Areas (Butterworth-Heinemann, 1998)"
TITLE_EN = "Radio frequency radiation and static electricity"
TITLE_VI = "Bức xạ tần số vô tuyến và tĩnh điện"

_SECTIONS = (_a, _b, _c, _d)
_GLOSSARY = (_g1, _g2)
_INDEX = (_i1, _i2, _i3)

_REFS = [
    "HSW Act — Health and Safety at Work Act 1974.",
    "BS 5958 — Control of Undesirable Static Electricity. Part 1 (1980). General Requirements. "
    "Part 2 (1983). Code of Practice for Control of Static Electricity.",
    "BS 6651 (1986) — Code of Practice for the Protection of Structures against Lightening.",
    "BS 6656 (1986) — The Prevention of Inadvertent Ignition of Flammable Atmospheres by Radio "
    "Frequency Radiation.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của chương.</b> bức xạ tần số vô tuyến · tĩnh điện · sét · "
                "vùng dễ tổn thương · ăn-ten ngẫu nhiên · công suất chiết được · cường độ trường "
                "ngưỡng · điện trở nối đẳng thế · xe bồn · bồn chứa · thông hơi · đấu nối chống "
                "tĩnh điện · BS 5958 · BS 6651 · BS 6656 · HSW Act 1974")
    return ("<b>Key terms in Chapter 22.</b> radio frequency radiation · static electricity · "
            "lightning · vulnerable zone · inadvertent aerial · extractable power · threshold "
            "field strength · potential equalization · road tankers · storage tanks · vents · "
            "antistatic bonds · BS 5958 · BS 6651 · BS 6656 · HSW Act 1974")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Đơn vị cuối cùng này gồm 34 trang PDF (637-670; "
                "in = PDF − 21), tương ứng các trang in 616-649: Chương 22 (616-627), toàn bộ "
                "Bảng thuật ngữ của sách (628-635) và Chỉ mục (637-649). Trang 657 và các trang "
                "671-677 trống; trang 678 là bìa sau của nhà xuất bản và không được đưa vào. "
                "Chương có 4 hình vector, 3 bảng, không có phương trình trình bày riêng trong "
                "thân bài và có 4 tài liệu tham khảo. Lớp văn bản PDF xáo trộn đặc biệt nghiêm "
                "trọng ở Chỉ mục gồm hai cột; thứ tự mục và mọi số trang được đối chiếu từ ảnh "
                "render. Nhiều chi tiết in được giữ nguyên kèm ghi chú, gồm ‘to a some degree’, "
                "‘the one which was there is in the right’, ‘Lightening’ trong tài liệu 3, "
                "‘Zone Y’/‘Zone Z’, ‘288.289’, ‘2a and, 2b’, ‘starting current ration’, "
                "và thứ tự cột của chỉ mục. Không lỗi in hay số trang nào được sửa lặng lẽ.")
    return ("<b>Source quirks.</b> This final unit spans 34 PDF pages (637-670; printed = PDF − "
            "21), covering printed pp. 616-649: Chapter 22 (616-627), the book's complete "
            "Glossary (628-635) and Index (637-649). PDF page 657 and pages 671-677 are blank; "
            "page 678 is the publisher's back cover and is excluded. The chapter has four vector "
            "figures, three tables, no body displayed equations and four references. The PDF text "
            "layer is badly scrambled in the two-column Index; every entry order and page number "
            "was checked against the rendered pages. Many printed details are retained with "
            "notes, including ‘to a some degree’, ‘the one which was there is in the right’, "
            "‘Lightening’ in reference 3, ‘Zone Y’/‘Zone Z’, ‘288.289’, ‘2a and, 2b’, "
            "‘starting current ration’, and the restored two-column index order. No printed "
            "error or page number is silently corrected.")


def body_vi():
    b = [h2("22 — " + TITLE_VI, "22 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(h3("Bảng thuật ngữ", "Glossary"))
    for m in _GLOSSARY:
        b.append(m.body_vi())
    b.append(h3("Chỉ mục", "Index"))
    for m in _INDEX:
        b.append(m.body_vi())
    b.append(refs(_REFS))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 1998 Reed "
               "Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("22 — " + TITLE_EN, "22 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(h3("Glossary", "Glossary"))
    for m in _GLOSSARY:
        b.append(m.body_en())
    b.append(h3("Index", "Index"))
    for m in _INDEX:
        b.append(m.body_en())
    b.append(refs(_REFS))
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 1998 Reed Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)
