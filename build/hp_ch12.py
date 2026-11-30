# -*- coding: utf-8 -*-
"""Unit 12 — Process applications M: methanol plant to MTBE.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 100-103. The three
printed entries are kept separate; the printed methanol MVC-module diagram,
the TOPNIR NIR chart and the MTBE control schematic are simplified vector
redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch12a as A

PAGES_SRC = 4
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications M: methanol plant to MTBE"
TITLE_VI = "Ứng dụng quy trình M: nhà máy methanol đến MTBE"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> methanol · chất trung gian · "
                "MTBE · lò phản ứng · tháp phân đoạn · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> methanol · middle distillate · MTBE · "
            "reactor · fractionator · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "100–103. Ba mục in là ‘Methanol plant’ (tiếp tục trên trang 101), ‘Middle "
                "distillate pool management’ và ‘MTBE’, không mục nào có số thứ tự trong ngoặc "
                "vuông. Tiêu đề tiếp theo ‘Methanol plant, continued’ được giữ riêng dưới dạng "
                "nhãn in đậm. Sơ đồ ‘Proposed MVC modules’ trên trang 100, ảnh chụp chẩn đoán "
                "NIR TOPNIR trên trang 102 và sơ đồ điều khiển lò phản ứng/tháp phân đoạn MTBE "
                "trên trang 103 được vẽ lại dạng vector đơn giản hóa; nhãn thiết bị và danh "
                "sách biến được rút gọn để dễ đọc. Các lỗi OCR ghép âm và gãy dòng được nối "
                "lại; ký tự mũi tên vùng riêng sau ‘Continued’ và ký tự đầu dòng riêng trong "
                "phần Kinh tế được thay bằng ký hiệu thông thường. Cách viết trong bản in "
                "‘stream reformer firing rates’, ‘Purge to fuelgas’, ‘Syngas suct. press.’, "
                "‘300# steam press.’, ‘85# steam press.’, ‘S-ratio’, ‘MeOH’, "
                "‘TOPNIR’/‘Topnir Systems’, ‘GE Drives &amp; Controls’ và ‘Maximum "
                "profit=MeOH production revenue – fuel cost – others’ được giữ nguyên. Thanh "
                "điều hướng web ‘home process index company index’ và banner nhà tài trợ "
                "‘CLICK HERE to e-mail for more information’ được ghi chú thay vì dịch. Mọi "
                "con số, đơn vị và tên công ty được giữ nguyên trong cả hai bản.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "100-103. The three printed entries are ‘Methanol plant’ (continued on p. 101), "
            "‘Middle distillate pool management’ and ‘MTBE’, none with a bracketed count. "
            "The printed continued heading ‘Methanol plant, continued’ is kept as a separate "
            "bold label. The ‘Proposed MVC modules’ diagram on p. 100, the printed TOPNIR NIR "
            "diagnostics screenshot on p. 102 and the MTBE reactor/fractionator control "
            "schematic on p. 103 are simplified vector redrawings; equipment labels and "
            "variable lists are shortened for legibility. OCR ligature and line-break splits "
            "are rejoined and the private-use arrow glyph after ‘Continued’ and the private-use "
            "bullet glyph in the Economics sections are shown as regular symbols. Printed "
            "spellings ‘stream reformer firing rates’, ‘Purge to fuelgas’, ‘Syngas suct. "
            "press.’, ‘300# steam press.’, ‘85# steam press.’, ‘S-ratio’, ‘MeOH’, "
            "‘TOPNIR’/‘Topnir Systems’, ‘GE Drives &amp; Controls’ and ‘Maximum "
            "profit=MeOH production revenue – fuel cost – others’ are retained. Web navigation "
            "strips (‘home process index company index’) and the sponsor banner ‘CLICK HERE "
            "to e-mail for more information’ are noted rather than translated. All figures, "
            "units and company names are kept in both languages.")


def body_vi():
    b = [h2("12 — " + TITLE_VI, "12 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("12 — " + TITLE_EN, "12 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
