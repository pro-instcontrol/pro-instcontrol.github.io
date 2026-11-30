# -*- coding: utf-8 -*-
"""Unit 7 — Process applications F: FCCU.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 60-65. Three vendor
FCCU applications, the FCCU catalyst-monitoring service and an FCCU/RCCU
application are kept in printed order; the two printed diagrams are simplified
vector redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch07a as _a

PAGES_SRC = 6
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications F: FCCU"
TITLE_VI = "Ứng dụng quy trình F: FCCU"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> FCCU · điều khiển tiên tiến · xúc tác · "
                "ống đứng · thiết bị tái sinh · điều khiển dự báo đa biến · tối ưu trực tuyến · "
                "thời gian thu hồi vốn · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> FCCU · advanced control · catalyst · riser · "
            "regenerator · multivariable predictive control · online optimization · payback · "
            "licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "60–65. Chỉ mục in ghi mục này là ‘FCCU [3]’: ba mục in cùng mang tiêu đề ‘FCCU’ "
                "được giữ riêng, không gộp lại; hai mục ‘FCCU (catalyst monitoring)’ và ‘FCCU/RCCU’ "
                "cũng được giữ riêng. Hai sơ đồ in (PDF trang 62 và 63) được vẽ lại dạng vector "
                "đơn giản hóa, không phải bản sao; nhãn trong sơ đồ được rút gọn để dễ đọc. Các lỗi "
                "OCR ghép âm và gãy dòng (‘signifi cant’, ‘con-trol’, ‘commer-cially’) được nối "
                "lại. Dấu ‘Continued’ cuối trang 63 và tiêu đề ‘FCCU (catalyst monitoring), "
                "continued’ trên trang 64 được thể hiện bằng một tiêu đề tiếp nối. Thanh điều "
                "hướng web và banner nhà tài trợ ‘CLICK HERE to e-mail for more information’ "
                "được ghi chú thay vì dịch. Các đặc điểm in riêng được giữ nguyên ở bản Anh: ‘Units "
                "(FCCUs)’ viết hoa, ‘handing the reactor/regenerator’, ‘macro- programming’, "
                "‘Commercial Installations’ viết hoa, ‘Flue gas %CO temperature’ và lỗi thiếu dấu "
                "cách trong ‘FCCUs.There’. Các con số, đơn vị và tên công ty được giữ nguyên trong "
                "cả hai bản; bản Việt dùng ‘xúc tác’, ‘ống đứng’, ‘thiết bị tái sinh’ và ‘thời gian "
                "thu hồi vốn’ cho các thuật ngữ tương ứng.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "60-65. The printed index lists this entry as ‘FCCU [3]’: three printed entries share "
            "the heading ‘FCCU’ and are kept separate rather than merged; ‘FCCU (catalyst "
            "monitoring)’ and ‘FCCU/RCCU’ are kept separate as well. The two printed diagrams "
            "(PDF pp. 62 and 63) are simplified vector redrawings, not facsimiles; their internal "
            "labels are shortened for legibility. OCR ligature and line-break splits (‘signifi "
            "cant’, ‘con-trol’, ‘commer-cially’) are rejoined. The ‘Continued’ marker at the foot "
            "of p. 63 and the printed heading ‘FCCU (catalyst monitoring), continued’ on p. 64 "
            "are represented by a continuation heading. Web navigation strips and the sponsor "
            "banner ‘CLICK HERE to e-mail for more information’ are noted rather than translated. "
            "Printed oddities are retained: the capitalization of ‘Units (FCCUs)’, ‘handing the "
            "reactor/regenerator’, ‘macro- programming’, the capitalized ‘Commercial "
            "Installations’, ‘Flue gas %CO temperature’ and the missing space in ‘FCCUs.There’. "
            "All figures, units and company names are kept in both languages; the Vietnamese text "
            "uses the established terms for catalyst, riser, regenerator and payback.")


def body_vi():
    b = [h2("7 — " + TITLE_VI, "7 — " + TITLE_EN)]
    b.append(_a.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("7 — " + TITLE_EN, "7 — " + TITLE_EN)]
    b.append(_a.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
