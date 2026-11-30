# -*- coding: utf-8 -*-
"""Unit 19 — Process applications W: waste incinerator load optimization.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF p. 215. This is the final
editorial unit of the handbook; the single figure is a simplified vector
redrawing of the printed allocation diagram.
"""
from hp_common import h2, note, p

import hp_ch19a as A

PAGES_SRC = 1
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications W: waste incinerator load optimization"
TITLE_VI = "Ứng dụng quy trình W: tối ưu tải lò đốt chất thải"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> Gensym/G2 · mixed integer optimizer · "
                "waste incinerator · vent flow · liquid waste flow · heat load · "
                "stack emissions · economic objective function")
    return ("<b>Key terms in this unit.</b> Gensym/G2 · mixed integer optimizer · "
            "waste incinerator · vent flow · liquid waste flow · heat load · "
            "stack emissions · economic objective function")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đây là "
                "đơn vị cuối cùng, gồm một mục duy nhất trên PDF trang 215. Hình minh họa trên "
                "trang in được vẽ lại dạng vector đơn giản hóa: ba lò đốt nối tới các đầu cuối "
                "dòng chất thải lỏng và hơi, với nhãn ‘From process units’ và ‘From waste "
                "storage’. Các hộp lò đốt vốn không có nhãn trong bản in; nhãn ‘Waste "
                "incinerator’ được thêm vào để dễ đọc. Danh sách ràng buộc in không có dấu "
                "chấm ở tám dòng đầu và chỉ có dấu chấm ở dòng cuối ‘Incinerator stack "
                "emission constraints.’; cách viết này được giữ nguyên. Cách viết ‘Gensym/G2’, "
                "‘IntellOpt’s’, ‘mixed integer optimizer’, ‘vent flowrates’, ‘one site’ và "
                "‘Intelligent Optimization Group’ được giữ nguyên. Thanh điều hướng web ‘home "
                "process index company index’ và banner nhà tài trợ ‘CLICK HERE to e-mail for "
                "more information’ được ghi chú thay vì dịch. Mọi con số, đơn vị và tên công ty "
                "được giữ nguyên trong cả hai bản.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this is the final "
            "unit and contains a single entry on PDF p. 215. The printed artwork is redrawn as "
            "a simplified vector figure: three incinerators connect to liquid and vapor waste "
            "headers with the printed labels ‘From process units’ and ‘From waste storage’. "
            "The incinerator boxes are blank in print; a ‘Waste incinerator’ label is added for "
            "legibility. The printed constraint bullets have no full stops in the first eight "
            "items, with a full stop only on ‘Incinerator stack emission constraints.’; that "
            "punctuation is retained. Printed spellings such as ‘Gensym/G2’, ‘IntellOpt’s’, "
            "‘mixed integer optimizer’, ‘vent flowrates’, ‘one site’ and ‘Intelligent "
            "Optimization Group’ are retained. Web navigation strips (‘home process index "
            "company index’) and the sponsor banner (‘CLICK HERE to e-mail for more "
            "information’) are noted rather than translated. All numbers, units and company "
            "names are kept in both languages.")


def body_vi():
    b = [h2("19 — " + TITLE_VI, "19 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("19 — " + TITLE_EN, "19 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)
