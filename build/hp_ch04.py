# -*- coding: utf-8 -*-
"""Unit 4 — Process applications C: catalytic reformer to cogeneration plant.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 31-48. Eight printed
process diagrams are simplified vector redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch04a as _a
import hp_ch04b as _b

PAGES_SRC = 18
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications C: catalytic reformer to cogeneration plant"
TITLE_VI = "Ứng dụng quy trình C: reform xúc tác đến nhà máy đồng phát"

_SECTIONS = (_a, _b)


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> reform xúc tác · chỉ số octan · đồng phát · "
                "lò cracking · hỗn hợp dầu thô · đơn vị chưng cất thô · điều khiển dự báo đa biến · "
                "cân bằng lò · thời gian thu hồi vốn · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> catalytic reforming · octane number · cogeneration · "
            "cracking furnace · crude mix · crude unit · multivariable predictive control · "
            "pass balancing · payback · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này nhóm "
                "các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang 31–48. Tám "
                "sơ đồ quy trình in được vẽ lại dạng vector đơn giản hóa; nhãn trong sơ đồ được rút "
                "gọn để dễ đọc. Các lỗi OCR ghép âm và gãy dòng được nối lại; thanh điều hướng web và "
                "banner nhà tài trợ được ghi chú thay vì dịch. Một số lỗi chính tả và cách viết không "
                "nhất quán của bản gốc được giữ nguyên ở bản Anh kèm ghi chú.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups applications "
            "in the printed process-index alphabetical order, covering PDF pp. 31-48. Eight printed "
            "process diagrams are simplified vector redrawings; internal labels are shortened for "
            "legibility. OCR ligature and line-break splits are rejoined; web navigation strips and "
            "sponsor artwork are noted rather than translated. A few printed typos and inconsistent "
            "spellings are retained in the English text with notes.")


def body_vi():
    b = [h2("4 — " + TITLE_VI, "4 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("4 — " + TITLE_EN, "4 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
