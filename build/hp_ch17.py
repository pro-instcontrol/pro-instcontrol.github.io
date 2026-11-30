# -*- coding: utf-8 -*-
"""Unit 17 — Process applications P3: plant operations to production accounting.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 175-205. Printed entries
are kept in process-index order; the eight figures are simplified vector
redrawings of printed diagrams and screenshots, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch17a as A
import hp_ch17b as B
import hp_ch17c as C
import hp_ch17d as D

PAGES_SRC = 31
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications P3: plant operations to production accounting"
TITLE_VI = "Ứng dụng quy trình P3: vận hành nhà máy đến kế toán sản xuất"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> aspenONE · Business.FLEX PKS · RPMS · "
                "KPI Manager · FORWARD · MPC · S-TMS · SWS · SRU/TGTU")
    return ("<b>Key terms in this unit.</b> aspenONE · Business.FLEX PKS · RPMS · "
            "KPI Manager · FORWARD · MPC · S-TMS · SWS · SRU/TGTU")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "175–205, từ ‘Plant operations’ đến ‘Sulfur complex’. Các tiêu đề tiếp nối in "
                "trên các trang 177, 179, 185, 190, 197 và 198 được giữ dưới dạng nhãn in đậm "
                "riêng; các dấu ‘Continued’ ngắn trên trang 178, 184 và 189 chỉ là chỉ dẫn "
                "điều hướng nên không được dịch. Tám hình minh họa trên các trang 176, 182, "
                "184, 187, 191, 192, 194 và "
                "202 được vẽ lại dạng vector đơn giản hóa từ trang in; ảnh chụp Gantt của "
                "FORWARD trên trang 187 được thay bằng bảng Gantt vector dễ đọc, còn nhãn trong "
                "vùng ký tự dùng riêng của PDF được đọc từ trang in. Ba mục ‘Plant production "
                "management’ liên tiếp và hai mục ‘Plant performance management’ được giữ riêng. "
                "Cách viết trong bản in như ‘Plant optimization and information (refining)’, "
                "‘Business Hiway’ trong prose và ‘Business Hway’ trong hình, ‘Platforming—model "
                "predictive control productivity’, ‘Developer/Licensor.’, ‘HCL’, ‘MVC or DCS’, "
                "‘IntellOpt’, ‘S-TMS’, ‘thin client’, ‘Data rec’, ‘Sarbanes-Oxley’, "
                "‘strapping tables’, ‘SRU\\TGTU’, ‘H2S’, ‘SO2’, ‘Dot Products’ và danh sách "
                "khách hàng dài trên trang 202 được giữ nguyên. Thanh điều hướng web ‘home "
                "process index company index’ và banner nhà tài trợ ‘CLICK HERE to e-mail for "
                "more information’ được ghi chú thay vì dịch. Mọi con số, đơn vị, ngày tháng, "
                "tên công ty và tài liệu tham khảo được giữ nguyên trong cả hai bản.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "175-205, from ‘Plant operations’ to ‘Sulfur complex’. Printed continuation headings "
            "on pp. 177, 179, 185, 190, 197 and 198 are kept as separate bold labels; the bare "
            "‘Continued’ markers on pp. 178, 184 and 189 are omitted as navigation artifacts. "
            "The eight figures on pp. 176, 182, 184, 187, 191, 192, 194 and 202 are simplified vector "
            "redrawings from the page images; the FORWARD Gantt screenshot on p. 187 becomes a "
            "legible vector Gantt panel, and private-use glyph labels were read from the "
            "renders. Three consecutive ‘Plant production management’ entries and two ‘Plant "
            "performance management’ entries are kept separate. Printed spellings such as "
            "‘Plant optimization and information (refining)’, ‘Business Hiway’ in prose versus "
            "‘Business Hway’ in the figure, ‘Platforming—model predictive control "
            "productivity’, ‘Developer/Licensor.’, ‘HCL’, ‘MVC or DCS’, ‘IntellOpt’, ‘S-TMS’, "
            "‘thin client’, ‘Data rec’, ‘Sarbanes-Oxley’, ‘strapping tables’, ‘SRU\\TGTU’, "
            "‘H2S’, ‘SO2’, ‘Dot Products’ and the long customer list on p. 202 are retained. "
            "Web navigation strips (‘home process index company index’) and the sponsor banner "
            "‘CLICK HERE to e-mail for more information’ are noted rather than translated. "
            "All figures, units, dates, company names and reference entries are kept in both "
            "languages.")


def body_vi():
    b = [h2("17 — " + TITLE_VI, "17 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(B.body_vi())
    b.append(C.body_vi())
    b.append(D.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("17 — " + TITLE_EN, "17 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(B.body_en())
    b.append(C.body_en())
    b.append(D.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
