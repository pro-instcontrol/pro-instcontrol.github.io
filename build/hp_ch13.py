# -*- coding: utf-8 -*-
"""Unit 13 — Process applications N: NGL plant.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 104-105. The printed
entry and its continued portion are kept separate; the printed process diagram
is a simplified vector redrawing, not a facsimile.
"""
from hp_common import h2, note, p

import hp_ch13a as A

PAGES_SRC = 2
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications N: NGL plant"
TITLE_VI = "Ứng dụng quy trình N: nhà máy NGL"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> nhà máy NGL · tháp phân đoạn · "
                "công suất · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> NGL plant · fractionator · throughput · "
            "licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "104–105. Mục in ‘NGL plant’ không có số thứ tự trong ngoặc vuông trong chỉ mục "
                "quy trình. Tiêu đề tiếp theo in trên trang 105 là ‘NGL plant, continued’, với "
                "chữ ‘continued’ in nghiêng, được giữ riêng dưới dạng nhãn in đậm thay vì gộp vào "
                "mục chính. Sơ đồ quy trình in trên trang 104 được vẽ lại dạng vector đơn giản "
                "hóa; nhãn và ký hiệu thiết bị trong sơ đồ được rút gọn để dễ đọc. Các ký tự đầu "
                "dòng thuộc vùng dùng riêng ở trang 104 và mũi tên ‘Continued’ ở cuối trang được "
                "thay bằng dấu đầu dòng và nhãn thông thường. Cụm ‘Rvp’ viết thường được giữ "
                "nguyên, cũng như câu ‘annual benefits of $1 million/yr is achievable’ với cách "
                "dùng ‘is’ của bản in, các con số 13 và 24 đơn vị, ‘Windows 2000’, ‘RISC’ và tên "
                "công ty ‘GE Energy, Optimization and Control’. Thanh điều hướng web ‘home "
                "process index company index’ và banner nhà tài trợ ‘CLICK HERE to e-mail for "
                "more information’ được ghi chú thay vì dịch.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "104-105. The printed index lists this entry as ‘NGL plant’ without a bracketed "
            "count. The printed continued heading on p. 105, ‘NGL plant, continued’ with "
            "‘continued’ in italics, is kept as a separate bold label rather than merged into "
            "the main entry. The printed process diagram on p. 104 is a simplified vector "
            "redrawing; its internal labels and instrument tags are shortened for legibility. "
            "The private-use bullet glyphs on p. 104 and the private-use ‘Continued’ arrow at "
            "the foot of the page are shown as a regular bullet and label. The lowercase "
            "spelling ‘Rvp’ is retained, as is the printed grammar ‘annual benefits of $1 "
            "million/yr is achievable’, the counts of 13 domestic and 24 international units, "
            "‘Windows 2000’, ‘RISC’ and the company name ‘GE Energy, Optimization and "
            "Control’. Web navigation strips (‘home process index company index’) and the "
            "sponsor banner ‘CLICK HERE to e-mail for more information’ are noted rather "
            "than translated.")


def body_vi():
    b = [h2("13 — " + TITLE_VI, "13 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("13 — " + TITLE_EN, "13 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
