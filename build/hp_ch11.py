# -*- coding: utf-8 -*-
"""Unit 11 — Process applications L: laboratory data entry and management to LPG plant.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 94-99. The four printed
entries are kept separate; the laboratory photo and the two printed process
diagrams are simplified vector redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch11a as A

PAGES_SRC = 6
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications L: laboratory data entry and management to LPG plant"
TITLE_VI = "Ứng dụng quy trình L: nhập và quản lý dữ liệu phòng thí nghiệm đến nhà máy LPG"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> phòng thí nghiệm · alkyl benzen "
                "tuyến tính · LPG · dầu bôi trơn · máy phân tích · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> laboratory · linear alkyl benzene · LPG · "
            "lube oil · analyzer · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "94–99. Bốn mục in là ‘Laboratory data entry and management’, ‘Linear alkyl "
                "benzene’, ‘LPG plant’ và ‘Lube oil plant’, không mục nào có số thứ tự trong "
                "ngoặc vuông. Các tiêu đề tiếp theo in trên trang 95 và 98 được giữ riêng dưới "
                "dạng nhãn in đậm, không gộp vào mục chính. Ảnh thiết bị phòng thí nghiệm trên "
                "trang 94 và hai sơ đồ quy trình/điều khiển trên trang 97 và 99 được vẽ lại dạng "
                "vector đơn giản hóa; nhãn và ký hiệu thiết bị trong sơ đồ được rút gọn để dễ "
                "đọc. Các lỗi chính tả trong bản in (‘teh’ thay cho ‘the’, ‘Matrkon’ thay cho "
                "‘Matrikon’) được giữ nguyên, cũng như ‘Integrated Industrial Intelligence—MI3’, "
                "‘GMAXC™’, ‘C3/C4’, ‘C2’, ‘C5’, ‘C4%’, ‘C5+%’, dấu ‘. . .’, cụm ‘self maintaining’ "
                "không có gạch nối và cụm ‘anti-surge’ trong ngoặc kép. Thanh điều hướng web "
                "‘home process index company index’ và banner nhà tài trợ ‘CLICK HERE to e-mail "
                "for more information’ được ghi chú thay vì dịch. Mọi con số, đơn vị và tên công "
                "ty được giữ nguyên trong cả hai bản.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "94-99. The four printed entries are ‘Laboratory data entry and management’, "
            "‘Linear alkyl benzene’, ‘LPG plant’ and ‘Lube oil plant’, none with a bracketed "
            "count. The printed continued headings on pp. 95 and 98 are kept as separate bold "
            "labels rather than merged into the main entries. The laboratory-equipment photo "
            "on p. 94 and the two printed process/control diagrams on pp. 97 and 99 are "
            "simplified vector redrawings; their internal labels and instrument tags are "
            "shortened for legibility. Printed misspellings (‘teh’ for ‘the’, ‘Matrkon’ for "
            "‘Matrikon’) are retained, as are ‘Integrated Industrial Intelligence—MI3’, "
            "‘GMAXC™’, ‘C3/C4’, ‘C2’, ‘C5’, ‘C4%’, ‘C5+%’, the ‘. . .’ ellipsis, the unhyphenated "
            "‘self maintaining’ and the quoted ‘anti-surge’. Web navigation strips (‘home "
            "process index company index’) and the sponsor banner ‘CLICK HERE to e-mail for "
            "more information’ are noted rather than translated. All figures, units and "
            "company names are kept in both languages.")


def body_vi():
    b = [h2("11 — " + TITLE_VI, "11 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("11 — " + TITLE_EN, "11 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
