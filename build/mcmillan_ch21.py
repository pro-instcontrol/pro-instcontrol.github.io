# -*- coding: utf-8 -*-
"""Chapter 21 — Documentation, inspection, test and maintenance of explosion protected apparatus, systems and installations.

Unofficial bilingual study reader of Alan McMillan, *Electrical Installations
in Hazardous Areas* (Butterworth-Heinemann, 1998), printed pp. 598-615
(PDF pp. 619-636). The chapter contains no printed figures, no tables,
no body displayed equations and three references.

Prose is assembled from four sequential source-order modules A-D. The shell
owns the chapter h2, the three printed references, glossary, source-quirk note
and copyright.
"""
from mcmillan_common import h2, note, p, refs

import mcmillan_ch21a as _a
import mcmillan_ch21b as _b
import mcmillan_ch21c as _c
import mcmillan_ch21d as _d

PAGES_SRC = 18
BYLINE = "Alan McMillan · Electrical Installations in Hazardous Areas (Butterworth-Heinemann, 1998)"
TITLE_EN = ("Documentation, inspection, test and maintenance of explosion "
            "protected apparatus, systems and installations")
TITLE_VI = ("Lập hồ sơ, kiểm tra, thử nghiệm và bảo trì thiết bị, hệ thống "
            "và lắp đặt được bảo vệ chống nổ")

_SECTIONS = (_a, _b, _c, _d)

_REFS = [
    "BS 5345 — Selection, Installation and Maintenance of Electrical Apparatus for Use in "
    "Potentially Explosive Atmospheres (other than mining applications or explosive processing "
    "and manufacture): Part 1 (1989). General Recommendations; Part 3 (1979). Installation and "
    "Maintenance Requirements for Electrical Apparatus with Type of Protection 'd'. Flameproof "
    "Enclosure; Part 4 (1977). Installation and Maintenance Requirements for Electrical Apparatus "
    "with Type of Protection 'i'. Intrinsically Safe Apparatus and Systems; Part 5 (1983). "
    "Installation and Maintenance Requirements for Electrical Apparatus Protected by Pressurization "
    "'p' and by Continuous Dilution, and for Pressurized Rooms; Part 6 (1978). Installation and "
    "Maintenance Requirements for Electrical Apparatus with Type of Protection 'e'. Increased "
    "Safety; Part 7 (1979). Installation and Maintenance Requirements for Electrical Apparatus with "
    "Type of Protection 'N'; Part 8 (1980). Installation and Maintenance Requirements for Electrical "
    "Apparatus with Type of Protection 's'. Special Protection.",
    "BS 4641 (1986) — Method of specifying electroplated coatings of chromium for engineering "
    "purposes.",
    "BS 4758 (1986) — Method of specifying electroplated coatings of nickel for engineering "
    "purposes.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của chương.</b> hồ sơ lắp đặt · bản vẽ phân loại khu vực · "
                "chứng nhận/phê duyệt · kiểm tra ban đầu · kiểm tra định kỳ · kiểm tra trực quan · "
                "kiểm tra sau sửa chữa · kiểm tra sau thay đổi phân loại · mẫu kiểm tra · điện trở "
                "cách điện · điện dẫn · điện cực tiếp địa · đầu nối đẳng thế · thử nghiệm không "
                "phát lửa · thiết bị đo không có nguồn riêng · bảo trì · sửa chữa · thay thế trực "
                "tiếp · mạ điện · phun kim loại · keo nối · BS 5345 · BS 4641 · BS 4758")
    return ("<b>Key terms in Chapter 21.</b> installation documentation · area classification "
            "drawing · certificate/approval · initial inspection · routine inspection · visual "
            "inspection · inspection after repair · inspection after classification change · "
            "sampling · insulation resistance · conductivity · earth electrode resistance · "
            "potential equalization connection · non-incendive test equipment · non-powered test "
            "apparatus · maintenance · repair · direct replacement · electroplating · metal "
            "spraying · stitching · BS 5345 · BS 4641 · BS 4758")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Chương gồm 18 trang in (598-615; in = PDF − 21), "
                "không có trang <i>MISSING PAGE</i> nào, và không có hình, bảng hay phương trình "
                "nào được trình bày riêng trong thân bài; các danh sách kiểm tra đánh số là văn "
                "bản thường, không phải bảng. Chương có 3 tài liệu tham khảo. Lớp văn bản PDF bị "
                "xáo trộn và cũ hơn có ghi sai điểm bắt đầu của trang 619; mọi nhãn, mục và "
                "câu chữ in được đối chiếu từ 18 trang render PDF 619-636. Nhiều chi tiết in được "
                "giữ nguyên kèm ghi chú, gồm cụm lặp ‘and stopper and cable boxes’, ‘Bolts glands "
                "and stoppers’, ‘require close access be used’, ‘plus 0.05mm’, ‘is adequate’, "
                "‘eqipotential’, ‘(see Section 21.2.3)’, các số mục kiểm tra trực quan 1/10/11/12/"
                "13/15/16, ‘Earth Electrode’, ‘If this option chosen’, ‘principle among’, ‘Metal "
                "Spraying’, ‘generates’, ‘is cases’, ‘2.5 cm approximately’, ‘24 hours’, ‘IP "
                "rating’, và các chỉ số trên BS 5345/4641/4758. Không lỗi in nào được sửa lặng "
                "lẽ.")
    return ("<b>Source quirks.</b> The chapter spans 18 printed pages (598-615; printed = PDF − "
            "21), contains no <i>MISSING PAGE</i> placeholders, and has no printed figures, tables "
            "or body displayed equations; the numbered inspection lists are ordinary prose lists, "
            "not tables. There are 3 references. The PDF text layer is garbled and an older "
            "handoff note gave a stale LF anchor for PDF page 619; every label, item and printed "
            "sentence was checked against the 18 rendered PDF pages 619-636. Many printed details "
            "are retained with notes, including the duplicated ‘and stopper and cable boxes’, "
            "‘Bolts glands and stoppers’, ‘require close access be used’, ‘plus 0.05mm’, ‘is "
            "adequate’, ‘eqipotential’, ‘(see Section 21.2.3)’, visual-inspection items "
            "1/10/11/12/13/15/16, ‘Earth Electrode’, ‘If this option chosen’, ‘principle among’, "
            "‘Metal Spraying’, ‘generates’, ‘is cases’, ‘2.5 cm approximately’, ‘24 hours’, ‘IP "
            "rating’, and the superscripts on BS 5345/4641/4758. No printed error is silently "
            "corrected.")


def body_vi():
    b = [h2("21 — " + TITLE_VI, "21 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(refs(_REFS))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 1998 Reed "
               "Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("21 — " + TITLE_EN, "21 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(refs(_REFS))
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 1998 Reed Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)
