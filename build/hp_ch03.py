# -*- coding: utf-8 -*-
"""Unit 3 — Process applications B: batch reactor production to blending.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 21-30. Six printed
process diagrams are simplified vector redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch03a as _a
import hp_ch03b as _b

PAGES_SRC = 10
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications B: batch reactor production to blending"
TITLE_VI = "Ứng dụng quy trình B: sản xuất lò phản ứng mẻ đến pha trộn"

_SECTIONS = (_a, _b)


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> lò phản ứng mẻ · bisphenol A · quản lý pha trộn · "
                "pha trộn · tối ưu lệnh pha trộn · điều khiển đa biến · mô hình động · "
                "thời gian thu hồi vốn · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> batch reactor · bisphenol A · blend management · "
            "blending · blend order optimization · multivariable control · dynamic model · "
            "payback · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này nhóm "
                "các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang 21–30. Bốn "
                "mục in cùng mang tiêu đề ‘Blending’ được giữ riêng, không gộp lại. Sáu sơ đồ quy "
                "trình in được vẽ lại dạng vector đơn giản hóa; nhãn trong sơ đồ được rút gọn để dễ "
                "đọc. Các lỗi OCR ghép âm và gãy dòng được nối lại; thanh điều hướng web và banner "
                "nhà tài trợ được ghi chú thay vì dịch. Một số lỗi chính tả của bản gốc được giữ "
                "nguyên ở bản Anh kèm ghi chú.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups applications "
            "in the printed process-index alphabetical order, covering PDF pp. 21-30. Four printed "
            "entries share the heading ‘Blending’ and are kept separate rather than merged. Six "
            "printed process diagrams are simplified vector redrawings; their internal labels are "
            "shortened for legibility. OCR ligature and line-break splits are rejoined; web "
            "navigation strips and sponsor artwork are noted rather than translated. A few printed "
            "typos are retained in the English text with notes.")


def body_vi():
    b = [h2("3 — " + TITLE_VI, "3 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("3 — " + TITLE_EN, "3 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
