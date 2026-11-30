# -*- coding: utf-8 -*-
"""Unit 10 — Process applications H: heavy hydrocarbon stream identification to hydrotreating.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 84-93. The printed
entries are kept separate; the three printed diagrams are simplified vector
redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch10a as A

PAGES_SRC = 10
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications H: heavy hydrocarbon stream identification to hydrotreating"
TITLE_VI = "Ứng dụng quy trình H: nhận dạng dòng hydrocarbon nặng đến hydrotreating"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> nhận dạng dòng hydrocarbon nặng · "
                "lò hydrocracking · lò hydrotreating · sản xuất hydrogen · xúc tác · "
                "đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> heavy hydrocarbon stream identification · "
            "hydrocracker · hydrotreater · hydrogen production · catalyst · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "84–93. Chỉ mục in ghi ‘Hydrocracker/hydrotreater [2]’: hai mục in cùng tiêu đề "
                "được giữ riêng, không gộp lại. Các tiêu đề tiếp nối in ở cuối trang (‘Hydrocracker/"
                "hydrotreater, continued’ trang 88 và ‘Hydrotreating (catalyst monitoring), "
                "continued’ trang 93) được ghi chú thay vì tách thành mục mới. Ba hình in (biểu "
                "đồ phổ trang 84, sơ đồ điều khiển hydrotreating trang 91 và sơ đồ dòng dữ liệu "
                "giám sát xúc tác trang 92) được vẽ lại dạng vector đơn giản hóa; nhãn và đường "
                "tín hiệu được rút gọn để dễ đọc, bản in được dùng làm chuẩn khi OCR sai. Các lỗi "
                "OCR ghép âm và gãy dòng (‘identifi cation’, ‘provid ing’) được nối lại. Nhiều "
                "quirk in được giữ nguyên: ‘Proft Stepper’ và ‘stady-state’ (trang 85), ‘cell "
                "outlet temperatures’ cùng ‘Coil outlet temperature (COT)’ (trang 89), ‘onstream’ "
                "cùng ‘on-stream’ (trang 84), ‘MCRT/Conradson Carbon’ cùng ‘MCRT/Conradson "
                "carbon’, ‘Applications.’ số nhiều (trang 87), ‘Benefits.’ (trang 90), "
                "‘Dallas,1989’ không có dấu cách và dấu chấm kép ‘world..’ (trang 93). Ở trang "
                "91, OCR lặp lại dòng ‘Licensor. Yokogawa ...’ nhưng bản in chỉ có một dòng; bản "
                "in được dùng. Thanh điều hướng web (‘home process index company index’) và "
                "banner nhà tài trợ ‘CLICK HERE to e-mail for more information’ được ghi chú thay "
                "vì dịch. Các con số, đơn vị, tên công ty và tên sản phẩm được giữ nguyên trong "
                "cả hai bản, kể cả ‘Residir technology’ và ‘Oil &amp; Gas Journal’.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "84-93. The printed index lists ‘Hydrocracker/hydrotreater [2]’: two printed entries "
            "share that heading and are kept separate rather than merged. The continuation "
            "running heads at the foot of pages (‘Hydrocracker/hydrotreater, continued’ on p. 88 "
            "and ‘Hydrotreating (catalyst monitoring), continued’ on p. 93) are noted rather "
            "than turned into new entries. The three printed figures (the spectra chart on p. "
            "84, the hydrotreating control diagram on p. 91 and the catalyst-monitoring data-flow "
            "diagram on p. 92) are simplified vector redrawings; labels and signal lines are "
            "thinned for legibility, and the printed pages are treated as authoritative where "
            "OCR disagrees. OCR ligature and line-break splits (‘identifi cation’, ‘provid ing’) "
            "are rejoined. Many printed quirks are retained: ‘Proft Stepper’ and ‘stady-state’ "
            "(p. 85), ‘cell outlet temperatures’ alongside ‘Coil outlet temperature (COT)’ (p. "
            "89), ‘onstream’ alongside ‘on-stream’ (p. 84), ‘MCRT/Conradson Carbon’ alongside "
            "‘MCRT/Conradson carbon’, plural ‘Applications.’ (p. 87), ‘Benefits.’ (p. 90), "
            "‘Dallas,1989’ without a space and the double period in ‘world..’ (p. 93). On p. 91 "
            "the OCR duplicates the ‘Licensor. Yokogawa ...’ line while the printed page has it "
            "once; the printed page is followed. Web navigation strips (‘home process index "
            "company index’) and the sponsor banner ‘CLICK HERE to e-mail for more information’ "
            "are noted rather than translated. All figures, units, company names and product "
            "names are kept in both languages, including ‘Residir technology’ and ‘Oil &amp; Gas "
            "Journal’.")


def body_vi():
    b = [h2("10 — " + TITLE_VI, "10 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("10 — " + TITLE_EN, "10 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
