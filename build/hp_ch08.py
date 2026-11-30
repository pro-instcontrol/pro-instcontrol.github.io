# -*- coding: utf-8 -*-
"""Unit 8 — Process applications F: fractionator.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 66-82. Eight printed
process diagrams are simplified vector redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch08a as _a
import hp_ch08b as _b

PAGES_SRC = 17
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications F: fractionator"
TITLE_VI = "Ứng dụng quy trình F: tháp phân đoạn"

_SECTIONS = (_a, _b)


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> tháp phân đoạn · tháp dầu thô · hồi lưu · "
                "dòng rút bên · tháp FCCU · dầu nặng · NGL · bộ phân tích mềm · chưng cất chân không · "
                "điều khiển tiên tiến · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> fractionator · crude tower · reflux · side draw · "
            "FCCU main fractionator · heavy oil · NGL · soft analyzer · vacuum distillation · "
            "advanced control · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này nhóm "
                "các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang 66–82. Tám "
                "sơ đồ quy trình in được vẽ lại dạng vector đơn giản hóa; nhãn trong sơ đồ được rút "
                "gọn để dễ đọc. Các lỗi OCR ghép âm và gãy dòng được nối lại; thanh điều hướng web và "
                "banner nhà tài trợ được ghi chú thay vì dịch. Tiêu đề in lặp lại được giữ riêng theo "
                "từng mục, không gộp lại.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups applications "
            "in the printed process-index alphabetical order, covering PDF pp. 66-82. Eight printed "
            "process diagrams are simplified vector redrawings; internal labels are shortened for "
            "legibility. OCR ligature and line-break splits are rejoined; web navigation strips and "
            "sponsor artwork are noted rather than translated. Repeated printed headings are kept "
            "as separate entries rather than merged.")


def body_vi():
    b = [h2("8 — " + TITLE_VI, "8 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("8 — " + TITLE_EN, "8 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
