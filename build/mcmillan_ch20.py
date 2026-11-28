# -*- coding: utf-8 -*-
"""Chapter 20 — Installation of intrinsically safe apparatus/associated apparatus and intrinsically safe systems.

Unofficial bilingual study reader of Alan McMillan, *Electrical Installations
in Hazardous Areas* (Butterworth-Heinemann, 1998), printed pp. 566-597
(PDF pp. 587-618). The chapter contains twenty-one printed figures, two
printed tables, no body displayed equations and four references.

Prose is assembled from four sequential source-order modules A-D. The shell
owns the chapter h2, the four printed references, glossary, source-quirk note
and copyright.
"""
from mcmillan_common import h2, note, p, refs

import mcmillan_ch20a as _a
import mcmillan_ch20b as _b
import mcmillan_ch20c as _c
import mcmillan_ch20d as _d

PAGES_SRC = 32
BYLINE = "Alan McMillan · Electrical Installations in Hazardous Areas (Butterworth-Heinemann, 1998)"
TITLE_EN = ("Installation of intrinsically safe apparatus/associated apparatus "
            "and intrinsically safe systems †")
TITLE_VI = "Lắp đặt thiết bị an toàn nội tại/thiết bị liên quan và hệ thống an toàn nội tại †"

_SECTIONS = (_a, _b, _c, _d)

_REFS = [
    "BS 5345 — Selection, Installation and Maintenance of Electrical Apparatus for Use in "
    "Potentially Explosive Atmospheres (other than Mining Applications or Explosive Processing "
    "or Manufacture. Part 1 (1989). General Recommendations. Part 4 (1977). Installation and "
    "Maintenance Requirements for Electrical Apparatus with Type of Protection 'i' Intrinsically "
    "Safe Apparatus and Systems.",
    "BS/EN 60079 — Electrical Apparatus for Explosive Gas Atmospheres. Part 14 (1997). "
    "Electrical Installations in Explosive Gas Atmospheres (Other Than Mines).",
    "BS/EN 50014 (1993) — Electrical Apparatus for Potentially Explosive Atmospheres. "
    "General Requirements. See also, BS/EN 50020 (1995). Electrical Apparatus for Potentially "
    "Explosive Atmospheres. Intrinsic Safety 'i'.",
    "BS 5501 — Electrical Apparatus for Potentially Explosive Atmospheres: Part 1 (1977) "
    "General Requirements; Part 7 (1977) Intrinsic Safety 'i': Part 9 (1982). Intrinsically Safe "
    "Electrical Systems 'i'.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của chương.</b> an toàn nội tại · thiết bị liên quan · hệ "
                "thống an toàn nội tại · tách biệt mạch · cáp nhiều lõi · màn chắn cáp · cảm "
                "ứng và điện dung · đầu nối · hộp nối · hộp rào · tiếp địa và liên kết đẳng thế · "
                "đường dẫn bảo vệ PE · điểm nối chính · thanh tiếp địa · vùng 0/20 · vùng 1/21 · "
                "mạch 'ia' / 'ib' · cách ly ga-lva-ních · thiết bị khuếch tán · BS/EN 50020 · "
                "BS/EN 60079-14")
    return ("<b>Key terms in Chapter 20.</b> intrinsic safety · associated apparatus · "
            "intrinsically safe system · circuit segregation · multicore cable · cable screen · "
            "inductance and capacitance · terminal · junction box · barrier box · earthing and "
            "bonding · protective conductor (PE) · main potential equalization connection · "
            "earth bar · Zone 0/20 · Zone 1/21 · 'ia' / 'ib' circuits · galvanic isolation · "
            "surge diverter · BS/EN 50020 · BS/EN 60079-14")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Chương gồm 32 trang in (566-597; in = PDF − 21), "
                "không có trang <i>MISSING PAGE</i> nào, và gồm 21 hình (20.1-20.21), 2 bảng "
                "(20.1-20.2) cùng 4 tài liệu tham khảo. Không có phương trình nào được trình bày "
                "riêng trong thân bài; biểu thức ‘(V + v)/R’ và bảng ký hiệu dòng điện bên "
                "Hình 20.12 thuộc chú thích hoặc tranh minh họa. Lớp văn bản PDF bị xáo trộn, nên "
                "mọi nhãn hình, ô bảng và câu chữ in được đối chiếu từ trang render. Nhiều chi tiết "
                "in được giữ nguyên kèm ghi chú, gồm dagger ‘†’ trong tiêu đề, ‘apparatus/associated "
                "apparatus’, ‘20.3.1’ bị OCR đọc thành ‘20.3.7’, ‘must, be insulated’, ‘rather, "
                "than’, ‘Type 9 multicore cables’, ‘374V’ đối cùng ‘375V’, ‘Two Independent "
                "crimping points’, ‘1Ω’, ‘1.5mm’/‘0.45mm’/‘0.9mm’, ‘50 N insulation test’ trên "
                "nhãn vỏ cáp của Hình 20.17, ‘collection box’ trong Ghi chú 3 của Hình 20.9 so với "
                "‘collection bar’ trong hình, ‘restraining harness or trunk’, ‘The effect of these "
                "two options are shown’, ‘it is recommended, that’, ‘must be also be treated’, "
                "‘(1993)Electrical’ và dấu chấm bất thường trong tài liệu 1. Không lỗi in nào được "
                "sửa lặng lẽ.")
    return ("<b>Source quirks.</b> The chapter spans 32 printed pages (566-597; printed = PDF − "
            "21), contains no <i>MISSING PAGE</i> placeholders, and has 21 figures (20.1-20.21), "
            "2 tables (20.1-20.2) and 4 references. There are no displayed equations in the body; "
            "the ‘(V + v)/R’ expression and the current-symbol block beside Fig. 20.12 belong to "
            "figure captions/artwork. The PDF text layer is badly garbled, so every figure label, "
            "table cell and printed sentence was checked against the page renders. Many printed "
            "details are retained with notes, including the title dagger ‘†’, ‘apparatus/associated "
            "apparatus’, printed ‘20.3.1’ misread by OCR as ‘20.3.7’, ‘must, be insulated’, "
            "‘rather, than’, ‘Type 9 multicore cables’, the ‘374V’ against ‘375V’ inconsistency, "
            "‘Two Independent crimping points’, ‘1Ω’, ‘1.5mm’/‘0.45mm’/‘0.9mm’, the printed "
            "‘500 N insulation test’ on the Fig. 20.17 outer-sheath label, Fig. 20.9 Note 3's "
            "‘collection box’ against the artwork's ‘collection bar’, ‘restraining harness or "
            "trunk’, ‘The effect of these two options are shown’, ‘it is recommended, that’, "
            "‘must be also be treated’, ‘(1993)Electrical’ and the unusual full stop in "
            "reference 1. No printed error is silently corrected.")


def body_vi():
    b = [h2("20 — Lắp đặt thiết bị an toàn nội tại/thiết bị liên quan và hệ thống an toàn nội tại †",
            "20 — Installation of intrinsically safe apparatus/associated apparatus and intrinsically safe systems †")]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(refs(_REFS))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 1998 Reed "
               "Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("20 — Installation of intrinsically safe apparatus/associated apparatus and intrinsically safe systems †",
            "20 — Installation of intrinsically safe apparatus/associated apparatus and intrinsically safe systems †")]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(refs(_REFS))
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 1998 Reed Educational and Professional Publishing Ltd.</i>"))
    return "".join(b)
