# -*- coding: utf-8 -*-
"""ABOK Unit 39 — Index.

Source: A Guide to the Automation Body of Knowledge, 2nd ed. (ISA, 2006),
PDF pp.476-498 (printed pp.497-519), with printed = PDF + 21. The PDF stores
the Index before Appendix A, while the printed TOC places Appendix A first.
Five writer modules carry all 23 printed index pages; each printed page is
rendered as one paragraph per language, with every term and printed page link
in source order. There are no figures, tables, equations, footnotes or
references in this unit.
"""
from abok_common import h2, h3, p, note
import abok_ch39a as _a
import abok_ch39b as _b
import abok_ch39c as _c
import abok_ch39d as _d
import abok_ch39e as _e

PAGES_SRC = 23
BYLINE = "Vernon L. Trevathan, Editor · ISA, 2006 (2nd ed.)"
TITLE_EN = "Index"
TITLE_VI = "Chỉ mục"

_SECTIONS = (_a, _b, _c, _d, _e)


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của đơn vị.</b> chỉ mục · "
                "trang in · liên kết · tham chiếu chéo · từ viết tắt · tiêu chuẩn · "
                "tên thương mại · ký hiệu đã đăng ký</div>")
    return ("<div class=\"note\"><b>Key terms in this unit.</b> index · printed "
            "page · links · cross-references · acronyms · standards · trade "
            "names · registered marks</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở đơn vị cuối cùng này độ lệch là "
            "printed = PDF + 21: PDF trang 476 mang số in 497 và PDF trang 498 "
            "mang số in 519. Tệp PDF lưu Chỉ mục trước Phụ lục A, trong khi mục "
            "lục in xếp phụ lục trước Chỉ mục; chỉ dùng PDF trang 476–498. "
            "Nguyên bản in chỉ mục thành bảng hai cột `Index Term` / `Links`; "
            "bản đọc này gộp mỗi trang in thành một đoạn, giữ nguyên thứ tự "
            "mục, mục con và mọi số trang in. Không có hình, bảng HTML, "
            "phương trình, chú thích cuối trang hay danh sách tài liệu "
            "tham khảo. Các mục tiếp nối qua trang in được giữ trên đoạn của "
            "chính trang đó. Giữ nguyên lỗi in `fevelopment 404` ở trang in "
            "516. Giữ nguyên dấu gạch ngang và dấu gạch nối của khoảng trang, "
            "các tiêu chuẩn như `ANSI/ISA S50.1-1975`, `ASME/ANSI B16.34-1996`, "
            "`ISA-TR84.00.02-2002` và `IEC 61131-3`, cùng các dạng `(P&amp;ID)` "
            "và `(P&amp;IDs)`. Mọi dấu &amp; đều được thoát. Không có ký tự CJK, "
            "dấu &amp; trần, từ cấm tiếng Tây Ban Nha hay dấu tiếng Việt lọt "
            "vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset in this final unit is printed = PDF "
        "+ 21: PDF p.476 carries printed p.497 and PDF p.498 carries printed "
        "p.519. The PDF stores the Index before Appendix A, while the printed "
        "TOC places the appendix first; only PDF pp.476-498 are used. The "
        "printed index is a two-column `Index Term` / `Links` table; this "
        "reader renders each printed page as one paragraph, retaining the "
        "order of every main entry, subentry and printed page link. There are "
        "no figures, HTML tables, equations, footnotes or reference lists. "
        "Entries continuing across a printed page break stay on that page's "
        "own paragraph. The printed typo `fevelopment 404` on printed p.516 "
        "is retained. Printed dash styles for page ranges and hyphens are "
        "preserved, as are standards such as `ANSI/ISA S50.1-1975`, "
        "`ASME/ANSI B16.34-1996`, `ISA-TR84.00.02-2002` and `IEC 61131-3`, "
        "and the `(P&amp;ID)` / `(P&amp;IDs)` forms. Every ampersand is escaped. "
        "There are no CJK characters, no bare ampersands, no Spanish guard "
        "hits and no Vietnamese leakage into the English prose."
    )


def _intro(lang):
    if lang == "vi":
        return p("<i>Mỗi số sau mục từ là số trang in trong cuốn sách gốc. "
                 "Thứ tự mục từ, mục con và liên kết trang được giữ nguyên theo "
                 "từng trang in.</i>")
    return p("<i>Each number after an index term is a printed page number in "
             "the original book. Entry order, subentries and page links are "
             "retained page by page.</i>")


def body_vi():
    b = [h2("39 — " + TITLE_VI, "39 — " + TITLE_EN)]
    b.append(h3("Chỉ mục", "Index"))
    b.append(_intro("vi"))
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("39 — " + TITLE_EN, "39 — " + TITLE_EN)]
    b.append(h3("Index", "Index"))
    b.append(_intro("en"))
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
