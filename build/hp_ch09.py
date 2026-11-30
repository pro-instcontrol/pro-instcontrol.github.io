# -*- coding: utf-8 -*-
"""Unit 9 — Process applications G: gasoline pool management.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF p. 83. The single printed
"Gasoline pool management" entry and its small NIR pool map are kept together;
the chart is a simplified vector redrawing, not a facsimile.
"""
from hp_common import h2, note, p

import hp_ch09a as A

PAGES_SRC = 1
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications G: gasoline pool management"
TITLE_VI = "Ứng dụng quy trình G: quản lý kho xăng"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> quang phổ hồng ngoại gần (NIR) · "
                "phòng thí nghiệm nội tuyến · kho xăng · thành phần pha trộn · "
                "chỉ số octan · tối ưu hóa theo thời gian thực · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> near infrared spectroscopy (NIR) · inline "
            "laboratory · gasoline pool · blend components · octane number · "
            "real-time optimization · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "83. Chỉ mục in ghi mục này là ‘Gasoline pool management’ (không có số thứ tự "
                "trong ngoặc vuông) và chỉ có một mục in duy nhất. Sơ đồ phân tán NIR nhỏ in trên "
                "trang 83 (KARO theo KISO, thang màu MON từ 93,1 đến 69,0) được vẽ lại dạng "
                "vector đơn giản hóa, không phải bản sao; các chấm dữ liệu được rút gọn và nhãn "
                "vùng được giữ lại để dễ đọc. Các lỗi OCR ghép âm và gãy dòng (‘commercial’ bị "
                "tách thành ‘com-mercial’) được nối lại; ký tự bullet dùng vùng riêng trong bản "
                "PDF được thay bằng dấu đầu dòng thông thường. Thanh điều hướng web (‘home "
                "process index company index’) và banner nhà tài trợ ‘CLICK HERE to e-mail for "
                "more information’ được ghi chú thay vì dịch. Các con số, đơn vị, tên hóa chất và "
                "tên công ty được giữ nguyên trong cả hai bản, kể cả cách viết ‘TOPNIR’ và "
                "‘Topnir Systems’.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF p. 83. "
            "The printed index lists this entry as ‘Gasoline pool management’ (without a "
            "bracketed count) and there is a single printed entry. The small NIR scatter map "
            "printed on p. 83 (KARO versus KISO, with a MON colour scale from 93.1 to 69.0) is a "
            "simplified vector redrawing, not a facsimile; the data points are thinned and the "
            "region labels retained for legibility. OCR ligature and line-break splits "
            "(‘commercial’ broken as ‘com-mercial’) are rejoined, and the private-use bullet "
            "glyph in the PDF is shown as a regular bullet. Web navigation strips (‘home process "
            "index company index’) and the sponsor banner ‘CLICK HERE to e-mail for more "
            "information’ are noted rather than translated. All figures, units, chemical names "
            "and company names are kept in both languages, including the printed spellings "
            "‘TOPNIR’ and ‘Topnir Systems’.")


def body_vi():
    b = [h2("9 — " + TITLE_VI, "9 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("9 — " + TITLE_EN, "9 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
