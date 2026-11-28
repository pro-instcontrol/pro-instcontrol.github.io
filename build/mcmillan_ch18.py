# -*- coding: utf-8 -*-
"""Chapter 18 — Installations in explosive atmospheres of gas, vapour, mist and dust.

Unofficial bilingual study reader of Alan McMillan, *Electrical Installations
in Hazardous Areas* (Butterworth-Heinemann, 1998), printed pp. 503-537
(PDF pp. 524-558). The chapter contains seventeen printed figures, four
printed tables and fourteen references, with no numbered or displayed
equations.

Prose is assembled from five sequential source-order modules A-E. The shell
owns the chapter h2, the fourteen printed references, glossary, source-quirk
note and copyright.
"""
from mcmillan_common import h2, note, p, refs

import mcmillan_ch18a as _a
import mcmillan_ch18b as _b
import mcmillan_ch18c as _c
import mcmillan_ch18d as _d
import mcmillan_ch18e as _e

PAGES_SRC = 35
BYLINE = "Alan McMillan · Electrical Installations in Hazardous Areas (Butterworth-Heinemann, 1998)"
TITLE_EN = "Installations in explosive atmospheres of gas, vapour, mist and dust"
TITLE_VI = "Lắp đặt trong khí quyển nổ chứa khí, hơi, sương mù và bụi"

_SECTIONS = (_a, _b, _c, _d, _e)

_REFS = [
    "Directive (6430/92 EN) (draft) — Proposal for a Council Directive Concerning Minimum "
    "Requirements for Improving the Safety and Health Protection for Workers in Potentially "
    "Explosive atmospheres.",
    "BS/EN 60079 (96/209563) (draft) — Electrical Apparatus for Explosive Gas Atmospheres. Part 14. "
    "Electrical Installations in Explosive Gas Atmospheres (other than mines). (1997)",
    "BS 5345 — Selection, Installation and Maintenance of Electrical Apparatus for Use in "
    "Potentially Explosive Atmospheres (other than mining applications or explosive processing or "
    "manufacture): Part 1 (1989). General Recommendations; Part 3 (1979). Installation and "
    "Maintenance Requirements for Electrical Apparatus with Type of Protection ‘d’. Flameproof "
    "Enclosure; Part 6 (1978). Installation and Maintenance Requirements for Electrical Apparatus "
    "with Type of Protection ‘e’. Increased Safety; Part 7 (1979). Installation and Maintenance "
    "Requirements for Electrical Apparatus with Type of Protection ‘n’; Part 8 (1980). "
    "Installation and Maintenance Requirements for Electrical Apparatus with Type of Protection "
    "‘s’. Special Protection.",
    "BS 6467 — Electrical Apparatus with Protection By Enclosure for Use in the Presence of "
    "Combustible Dusts. Part 2 (1988). Guide to Selection, Installation and Maintenance.",
    "BS 31 (1940) — Specification. Steel Conduit and Fittings for Electrical Wiring.",
    "BS 4568 — Specification for Steel Conduit and Fittings with Metric Threads of ISO Form for "
    "Electrical Installations: Part 1 (1970). Steel Conduit, Bends and Couplers; Part 2 (1970). "
    "Fittings Components.",
    "IEC 614 — Specification for Conduits for Electrical Installations. Part 2 (1982). Particular "
    "Specifications for Conduits, Section One, Metal Conduits; Part 5 (1992). Particular "
    "Specifications for conduits, Section 5, Flexible Conduits.",
    "BS 229 (1957) — Flameproof Enclosure of Electrical Apparatus.",
    "BS 4683 — Electrical Apparatus for Explosive Atmospheres: Part 1 (1971). Classification of "
    "Maximum Surface Temperatures; Part 2 (1971). The Construction and Testing of Flameproof "
    "Enclosures of Electrical Apparatus. Part 3 (1972). Type of Protection ‘N’; Part 4 (1973). "
    "Type of Protection ‘e’.",
    "BS 5501 — Electrical Apparatus for Potentially Explosive Atmospheres. Part 1 (1977). General "
    "Requirements. Part 5 (1977). Flameproof Enclosure ‘d’.",
    "BS/EN 50014 (1993) — Electrical Apparatus for Potentially Explosive Atmospheres. General "
    "Requirements.",
    "94/9/EC — Directive of the European Parliament and the Council on the Approximation of the "
    "Laws of Member States concerning Equipment and Protective Systems Intended for Use in "
    "Potentially Explosive Atmospheres.",
    "BS 6351 — Electric surface Heating: Part 1 (1983). Specification for Electric Surface Heating "
    "Devices; Part 2 (1983). Guide to the Design of Electric Surface Heating Systems; Part 3 "
    "(1983). Code of Practice for the Installation, Testing and Maintenance of Electric Surface "
    "Heating Systems.",
    "BS/EN 50018 (1995) — Electrical Apparatus for potentially Explosive Atmospheres. Flameproof "
    "Enclosures ‘d’.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của chương.</b> Codes of Practice · BS 5345 · BS 6467 · "
                "BS/EN 60079 · ủy ban hành động · kiểm tra trước khi lắp đặt · nối đất và liên kết "
                "đẳng thế · đường dẫn dòng sự cố · độ dốc thế · cáp bọc thép · đầu nối ép · "
                "hộp chặn · rào cát · vách ngăn · vỏ chống cháy ‘d’ · an toàn tăng cường ‘e’ · "
                "kiểu ‘N’ · bọc kín ‘m’ · an toàn nội tại ‘i’ · créo cách điện · băng keo cách "
                "điện · dây đốt nóng · hệ thống bảo vệ chống cháy")
    return ("<b>Key terms in Chapter 18.</b> Codes of Practice · BS 5345 · BS 6467 · BS/EN 60079 · "
            "legislation and enforcement · pre-installation checks · earthing and bonding · fault "
            "current return · potential gradient · armoured cable · compression gland · stopper "
            "box · sand barrier · gland plate · flameproof enclosure ‘d’ · increased safety ‘e’ · "
            "Type ‘N’ · encapsulation ‘m’ · intrinsic safety ‘i’ · extruded bedded cable · tape "
            "bedded cable · heating tapes · soil heating")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Chương gồm 35 trang in (503-537; in = PDF − 21), "
                "không có trang <i>MISSING PAGE</i> nào, và gồm 17 hình (18.1-18.17), 4 bảng "
                "(18.1-18.4) cùng 14 tài liệu tham khảo. Không có phương trình được đánh số hay "
                "phương trình trình bày riêng; các biểu thức như ‘V = Fault voltage’ là nhãn trong "
                "hình, không phải phương trình thân bài. Mọi nhãn hình, ô bảng và câu chữ in được "
                "đối chiếu từ trang render vì lớp văn bản PDF bị xáo trộn. Nhiều chi tiết in được "
                "giữ nguyên kèm ghi chú, gồm ‘4.5 cms’, ‘a the enclosure’, ‘Non-amoured’, "
                "‘equalisation’, ‘60079–14’ với dấu gạch ngang dài, ‘BS 31,⁵’, ‘IEC 614⁷’, "
                "‘BS 229⁸/⁹’, ‘BS 4683 Part 2⁹/3⁹’, ‘siezes’, ‘design maximum design gap’, "
                "‘Increased safety mill gland’, ‘Type 'N apparatus', ‘‘O' ring’, bảng 18.3 hứa "
                "bốn ghi chú nhưng chỉ in ba, ‘eg.,’ và dấu ngoặc đơn không đóng trong Ghi chú 2 "
                "của Bảng 18.4, cùng thứ tự hai cột của tài liệu tham khảo bị OCR đảo lộn. Không "
                "lỗi in nào được sửa lặng lẽ.")
    return ("<b>Source quirks.</b> The chapter spans 35 printed pages (503-537; printed = PDF − "
            "21), contains no <i>MISSING PAGE</i> placeholders, and has 17 figures (18.1-18.17), "
            "4 tables (18.1-18.4) and 14 references. There are no numbered or displayed equations; "
            "expressions such as ‘V = Fault voltage’ are artwork labels, not body equations. Every "
            "figure label, table cell and printed sentence was checked against the page renders "
            "because the PDF text layer is badly garbled. Many printed details are retained with "
            "notes, including ‘4.5 cms’, ‘a the enclosure’, ‘Non-amoured’, ‘equalisation’, the "
            "en dash in ‘60079–14’, ‘BS 31,⁵’, ‘IEC 614⁷’, ‘BS 229⁸/⁹’, ‘BS 4683 Part 2⁹/3⁹’, "
            "‘siezes’, ‘design maximum design gap’, ‘Increased safety mill gland’, "
            "‘Type 'N apparatus', ‘‘O' ring’, Table 18.3's promise of four Notes when only three "
            "are printed, ‘eg.,’ and the unclosed parenthesis in Table 18.4 Note 2, and the "
            "OCR-scrambled two-column reference pairings. No printed error is silently corrected.")


def body_vi():
    b = [h2("18 — Lắp đặt trong khí quyển nổ chứa khí, hơi, sương mù và bụi",
            "18 — Installations in explosive atmospheres of gas, vapour, mist and dust")]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(refs(_REFS))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 1998 Reed "
               "Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("18 — Installations in explosive atmospheres of gas, vapour, mist and dust",
            "18 — Installations in explosive atmospheres of gas, vapour, mist and dust")]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(refs(_REFS))
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 1998 Reed Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)
