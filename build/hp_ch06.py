# -*- coding: utf-8 -*-
"""Unit 6 — Process applications E: energy management to environmental monitoring.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 55-59. The printed
entries are kept separate; the three printed diagrams are simplified vector
redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch06a as _a

PAGES_SRC = 5
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications E: energy management to environmental monitoring"
TITLE_VI = "Ứng dụng quy trình E: quản lý năng lượng đến giám sát môi trường"

_SECTIONS = (_a,)


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> quản lý năng lượng · thời gian thu hồi vốn · "
                "đơn vị cấp phép · giám sát môi trường · ethylene oxide · chất điều hòa · "
                "độ chọn lọc")
    return ("<b>Key terms in this unit.</b> energy management · payback · licensor · "
            "environmental monitoring · ethylene oxide · moderator · selectivity")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "55–59. Chỉ mục in gồm Energy management, Environmental monitoring và Ethylene "
                "oxide; mục Energy management gồm bản in ở trang 55 và bản in tiếp nối ở trang "
                "56–57, với tiêu đề chạy ‘Energy management, continued’. Ba sơ đồ quy trình in "
                "(PDF trang 56, 58 và 59) được vẽ lại dạng vector đơn giản hóa; nhãn trong sơ "
                "đồ được giữ nguyên, kể cả ‘ExprotDataSystem’, ‘DispersionSimuator’ và "
                "‘BollabyMassFlow’, và được thể hiện trong các hình 1–3. Các lỗi OCR ghép âm và "
                "gãy dòng được nối lại; ký tự dùng riêng thay cho dấu đầu dòng được thay bằng "
                "dấu đầu dòng thông thường, dấu ‘Continued ▼’ được nối vào đoạn bị gãy. Lỗi "
                "chính tả ‘Gllobal utilities markets’ và cách viết ‘Plan versus Actual’/‘Plan "
                "vs. actual’ được giữ nguyên theo bản in. Thanh điều hướng web và dải nhà tài "
                "trợ ‘CLICK HERE to e-mail for more information’ được ghi chú thay vì dịch.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "55-59. The printed entries are Energy management, Environmental monitoring and "
            "Ethylene oxide; Energy management appears both on p. 55 and as the continued "
            "entry on pp. 56-57 under the running head ‘Energy management, continued’. Three "
            "printed diagrams (PDF pp. 56, 58 and 59) are simplified vector redrawings; their "
            "labels are retained as printed, including ‘ExprotDataSystem’, "
            "‘DispersionSimuator’ and ‘BollabyMassFlow’, and are represented in Figures 1-3. "
            "OCR ligature and line-break splits are rejoined; the private-use bullet glyph is "
            "shown as a regular bullet and the ‘Continued ▼’ mark is folded into the broken "
            "paragraph. The typo ‘Gllobal utilities markets’ and both spellings ‘Plan versus "
            "Actual’/‘Plan vs. actual’ are retained. Web navigation strips and the sponsor "
            "banner ‘CLICK HERE to e-mail for more information’ are noted rather than "
            "translated.")


def body_vi():
    b = [h2("6 — " + TITLE_VI, "6 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("6 — " + TITLE_EN, "6 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
