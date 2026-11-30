# -*- coding: utf-8 -*-
"""Chapter 1 — Handbook requirements and indexes.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 1-4. The source has no
numbered chapters; this editorial unit carries the handbook requirements, the
two-page process index and the company index. There are no figures, tables,
equations or references in this unit.
"""
from hp_common import h2, note, p

import hp_ch01a as _a
import hp_ch01b as _b
import hp_ch01c as _c
import hp_ch01d as _d

PAGES_SRC = 4
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Handbook requirements and indexes"
TITLE_VI = "Yêu cầu của sổ tay và các chỉ mục"

_SECTIONS = (_a, _b, _c, _d)


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> danh mục ứng dụng · chỉ mục quy trình · "
                "chỉ mục công ty · lắp đặt đang vận hành · điều khiển tiên tiến · hệ thống "
                "thông tin · nhà cung cấp phần cứng · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> application directory · process index · company "
            "index · operating installation · advanced process control · information systems · "
            "hardware supplier · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Bản gốc không có chương được đánh số; sổ tay là "
                "danh mục ứng dụng gồm 215 trang PDF. Các đơn vị trên web là nhóm biên tập theo "
                "thứ tự bảng chữ cái của chỉ mục quy trình in; đơn vị này gồm 4 trang mở đầu và "
                "hai chỉ mục. Không có hình kỹ thuật, bảng, phương trình hay tài liệu tham khảo; "
                "banner nhà tài trợ là vật trang trí của nguồn và được ghi chú thay vì vẽ lại. "
                "Chỉ mục quy trình gồm 4 cột mỗi trang, đọc theo cột từ trái sang phải; mọi mục "
                "và số trong ngoặc vuông đều được giữ nguyên. Lỗi OCR ghép âm "
                "(‘identifi cation’, ‘Olefi ns’) được nối lại; ‘Oils movements’ và số trang "
                "‘Process index - page 1/2 34’ được giữ kèm ghi chú.")
    return ("<b>Source quirks.</b> The source has no numbered chapters; it is a 215-page "
            "application directory. Web units are editorial alphabetical groupings of the "
            "printed process index; this unit carries the four front-matter/index pages. There "
            "are no technical figures, tables, equations or references; the sponsor banner is "
            "source decoration and is noted rather than redrawn. Each process-index page has "
            "four columns read column-major from the left, and every entry and bracketed count "
            "is retained. OCR ligature splits (‘identifi cation’, ‘Olefi ns’) are rejoined; "
            "‘Oils movements’ and the ‘Process index - page 1/2 34’ footer numbers are kept "
            "with notes.")


def body_vi():
    b = [h2("1 — " + TITLE_VI, "1 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("1 — " + TITLE_EN, "1 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
