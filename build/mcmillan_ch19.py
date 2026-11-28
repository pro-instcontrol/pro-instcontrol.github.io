# -*- coding: utf-8 -*-
"""Chapter 19 — Installation of pressurized apparatus and other uses of the pressurization technique.

Unofficial bilingual study reader of Alan McMillan, *Electrical Installations
in Hazardous Areas* (Butterworth-Heinemann, 1998), printed pp. 538-565
(PDF pp. 559-586). The chapter contains eight printed figures, six printed
tables, three displayed equations and nine references.

Prose is assembled from four sequential source-order modules A-D. The shell
owns the chapter h2, the nine printed references, glossary, source-quirk note
and copyright.
"""
from mcmillan_common import h2, note, p, refs

import mcmillan_ch19a as _a
import mcmillan_ch19b as _b
import mcmillan_ch19c as _c
import mcmillan_ch19d as _d

PAGES_SRC = 28
BYLINE = "Alan McMillan · Electrical Installations in Hazardous Areas (Butterworth-Heinemann, 1998)"
TITLE_EN = "Installation of pressurized apparatus and other uses of the pressurization technique"
TITLE_VI = "Lắp đặt thiết bị được cấp áp và các cách sử dụng khác của kỹ thuật cấp áp"

_SECTIONS = (_a, _b, _c, _d)

_REFS = [
    "NEC — National Electrical Code (US). Chapter 5 ‘Special Occupancies’, Article 500, "
    "hazardous (Classified) Locations.",
    "CENELEC — Centre Européen de Normalisation Electrique.",
    "BS 5501 — Electrical Apparatus for Potentially Explosive Atmospheres. Part 1 (1977). "
    "General Requirements. Part 3 (1977). Pressurized Apparatus ‘p’.",
    "BS/EN 50016 (1995) — Electrical Apparatus for Potentially Explosive Atmospheres. "
    "Pressurized Apparatus ‘p’.",
    "BS 5345 — Selection, Installation and Maintenance of Electrical Apparatus for Use in "
    "Potentially Explosive Atmospheres (other than mining applications or explosive processing "
    "and manufacture). Part 1 (1989). General recommendations. Part 5 (1983). Installation and "
    "Maintenance Requirements for Electrical Apparatus Protected by Pressurization ‘p’ and by "
    "Continuous Dilution, and for Pressurized Rooms.",
    "BS/EN 60079 — Electrical Apparatus for Explosive Gas Atmospheres. Part 14 (1997) "
    "Electrical Installations in Explosive Gas Atmospheres other than mines)",
    "BS/EN 50014 (1993) — Electrical Apparatus for Potentially Explosive Atmospheres. "
    "General Requirements.",
    "RoSPA/ICI — Engineering Codes and Regulations, Electrical Installations in Flammable "
    "Atmospheres (1973). Group C (Electrical) Volume 1.5.",
    "EH 40 — Guidance note from the Health and Safety Executive. Occupational Exposure Limits. "
    "(Updated Regularly).",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của chương.</b> cấp áp (pressurization) · vỏ được cấp áp · "
                "khí bảo vệ · cấp áp tĩnh · bù rò rỉ · pha loãng liên tục · khí trơ · làm sạch "
                "trước khi cấp điện · thời gian làm sạch · áp suất dư tối thiểu 50 N/m² · "
                "bộ giám sát áp suất và lưu lượng · thiết bị ngăn tia lửa · hệ điều khiển cấp áp · "
                "vỏ nhiều khoang · nhà phân tích · khu vực pha loãng · phòng được cấp áp · "
                "BS/EN 50016 · BS/EN 60079-14 · EN 954")
    return ("<b>Key terms in Chapter 19.</b> pressurization · pressurized enclosure · protective "
            "gas · static pressurization · leakage compensation · continuous dilution · inert gas "
            "· pre-energization purge · purge time · minimum overpressure of 50 N/m² · pressure "
            "and flow monitoring devices · spark arrester · pressurization control system · "
            "multiple enclosures · analyser house · dilution area · pressurized room · "
            "BS/EN 50016 · BS/EN 60079-14 · EN 954")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Chương gồm 28 trang in (538-565; in = PDF − 21), "
                "không có trang <i>MISSING PAGE</i> nào, và gồm 8 hình (19.1-19.8), 6 bảng "
                "(19.1-19.6), 3 khối phương trình trình bày riêng cùng 9 tài liệu tham khảo. "
                "Lớp văn bản PDF bị xáo trộn, nên mọi nhãn hình, ô bảng và câu chữ in được đối "
                "chiếu từ trang render. Nhiều chi tiết in được giữ nguyên kèm ghi chú, gồm "
                "‘had it it been’, ‘limits itself, to’, ‘They are, covered in BS 5345’, "
                "‘as described Section 19.5’, ‘50N/m²’ rồi ‘50 N/m²’, ‘with an possible "
                "internal release’, ‘10 × 10⁵ N/m²’, ‘10cm’, ‘reynolds’ viết thường, "
                "‘It is not, however suitable’, ‘in principal’, ‘should be not exceed’, "
                "‘IP6X (for Zone 21) or IP5X for (Zone 22)’, ‘These are not enclosure’, "
                "‘Analyser Houses’, ‘50 V TFR+ Sockets’, ‘e.g flameproof’, nhãn ‘< 50 N/m²’ "
                "trong ba hình mâu thuẫn với yêu cầu áp suất tối thiểu của thân bài, Ghi chú 4 "
                "bị treo của Bảng 19.4, dấu âm trong ‘Européen’ ở tài liệu 2 là dấu in hợp lệ, "
                "và dấu ngoặc đơn không đóng trong tài liệu 6. Không lỗi in nào được sửa lặng lẽ.")
    return ("<b>Source quirks.</b> The chapter spans 28 printed pages (538-565; printed = PDF − "
            "21), contains no <i>MISSING PAGE</i> placeholders, and has 8 figures (19.1-19.8), "
            "6 tables (19.1-19.6), 3 displayed equation blocks and 9 references. The PDF text "
            "layer is badly garbled, so every figure label, table cell and printed sentence was "
            "checked against the page renders. Many printed details are retained with notes, "
            "including ‘had it it been’, ‘limits itself, to’, ‘They are, covered in BS 5345’, "
            "‘as described Section 19.5’, ‘50N/m²’ and later ‘50 N/m²’, ‘with an possible "
            "internal release’, ‘10 × 10⁵ N/m²’, ‘10cm’, lowercase ‘reynolds’, ‘It is not, "
            "however suitable’, ‘in principal’, ‘should be not exceed’, ‘IP6X (for Zone 21) or "
            "IP5X for (Zone 22)’, ‘These are not enclosure’, ‘Analyser Houses’, ‘50 V TFR+ "
            "Sockets’, ‘e.g flameproof’, the printed ‘< 50 N/m²’ valve-input labels in three "
            "figures against the prose minimum-pressure requirement, Table 19.4's dangling "
            "Note 4, the legitimate accent in ‘Européen’ in reference 2, and the unmatched "
            "closing parenthesis in reference 6. No printed error is silently corrected.")


def body_vi():
    b = [h2("19 — Lắp đặt thiết bị được cấp áp và các cách sử dụng khác của kỹ thuật cấp áp",
            "19 — Installation of pressurized apparatus and other uses of the pressurization technique")]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(refs(_REFS))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 1998 Reed "
               "Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("19 — Installation of pressurized apparatus and other uses of the pressurization technique",
            "19 — Installation of pressurized apparatus and other uses of the pressurization technique")]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(refs(_REFS))
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 1998 Reed Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)
