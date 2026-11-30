# -*- coding: utf-8 -*-
"""Unit 14 — Process applications O: oil movement management to OSA FCCU ROC DCC.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 106-127. The printed
entries are kept in process-index order; the six diagrams and the four-row
table are simplified vector/HTML redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch14a as A
import hp_ch14b as B
import hp_ch14c as C

PAGES_SRC = 22
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications O: oil movement management to OSA FCCU ROC DCC"
TITLE_VI = "Ứng dụng quy trình O: quản lý vận chuyển dầu đến OSA FCCU ROC DCC"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> OMM · MAS · EXA-OMS · olefins · "
                "Real-Time Optimizer · MPC · VISA · ProSafe-RS · OSA")
    return ("<b>Key terms in this unit.</b> OMM · MAS · EXA-OMS · olefins · "
            "Real-Time Optimizer · MPC · VISA · ProSafe-RS · OSA")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "106–127, từ ‘Oil movement management’ đến ‘FCCU/ROC/DCC’. Mục ‘Oil movements "
                "and blending’, ‘Oils movements’, bốn mục ‘Olefins’ liên tiếp, hai mục ‘Online "
                "controller maintenance’, hai mục ‘Operational excellence’ và mục "
                "‘FCCU/ROC/DCC’ đều được giữ riêng; các tiêu đề ‘continued’ in ở cuối trang "
                "được giữ dưới dạng nhãn in đậm. Sáu sơ đồ in trên các trang 106, 108, 109, "
                "111, 115 và 123 được vẽ lại dạng vector đơn giản hóa với nhãn thiết bị rút "
                "gọn để dễ đọc; nhãn trong vùng ký tự dùng riêng của bản PDF được đọc từ trang "
                "in, không lấy từ lớp văn bản bị lỗi. Bảng bốn dòng về hệ thống phân cấp tối ưu "
                "của Honeywell trên trang 112 vốn không có số thứ tự trong bản in, nay được "
                "đặt caption ‘Bảng 14.1’ để dẫn chiếu. Cách viết trong bản in như ‘Order "
                "Movement Management’, ‘Oils movements’, dấu hai chấm sau ‘Application:’, cụm "
                "‘competitive edge over.’, ‘TÜV Rheinland’, ‘IEC61131-2 (2003)’, ‘EN 298(2004)’, "
                "‘NFPA 85’, ‘IEC 61511 (2004)’, ‘Maintanace management’, ‘Finance Data "
                "recounciliation’, ‘W‘house mgt’, ‘Visa’, ‘utilisation’, ‘FCC/HOC/DCC’, "
                "khoảng cách năm ‘1981,1982’ và ‘1992,1995, 1999’ được giữ nguyên. Thanh "
                "điều hướng web ‘home process index company index’ và banner nhà tài trợ "
                "‘CLICK HERE to e-mail for more information’ được ghi chú thay vì dịch. Mọi "
                "con số, đơn vị, tên công ty và tài liệu tham khảo được giữ nguyên trong cả "
                "hai bản.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "106-127, from ‘Oil movement management’ to ‘FCCU/ROC/DCC’. ‘Oil movements and "
            "blending’, ‘Oils movements’, the four consecutive ‘Olefins’ entries, the two "
            "‘Online controller maintenance’ entries, the two ‘Operational excellence’ "
            "entries and ‘FCCU/ROC/DCC’ are kept separate; printed ‘continued’ headings are "
            "retained as bold labels. The six diagrams on pp. 106, 108, 109, 111, 115 and "
            "123 are simplified vector redrawings with shortened equipment labels; the "
            "private-use glyph labels were read from the page images rather than the garbled "
            "text layer. The four-row Honeywell optimization-hierarchy table on p. 112 has no "
            "printed number and is captioned ‘Table 14.1’ here for reference. Printed "
            "spellings such as ‘Order Movement Management’, ‘Oils movements’, the colon in "
            "‘Application:’, the dangling ‘competitive edge over.’, ‘TÜV Rheinland’, "
            "‘IEC61131-2 (2003)’, ‘EN 298(2004)’, ‘NFPA 85’, ‘IEC 61511 (2004)’, "
            "‘Maintanace management’, ‘Finance Data recounciliation’, ‘W‘house mgt’, "
            "‘Visa’, ‘utilisation’, ‘FCC/HOC/DCC’, and the year spacing ‘1981,1982’ and "
            "‘1992,1995, 1999’ are retained. Web navigation strips (‘home process index "
            "company index’) and the sponsor banner ‘CLICK HERE to e-mail for more "
            "information’ are noted rather than translated. All figures, units, company "
            "names and reference entries are kept in both languages.")


def body_vi():
    b = [h2("14 — " + TITLE_VI, "14 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(B.body_vi())
    b.append(C.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("14 — " + TITLE_EN, "14 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(B.body_en())
    b.append(C.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
