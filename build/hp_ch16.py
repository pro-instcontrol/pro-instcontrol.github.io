# -*- coding: utf-8 -*-
"""Unit 16 — Process applications P2: plant information entries.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 143-174. The printed
`Plant information` entries are kept in process-index order; the sixteen
figures are simplified vector redrawings of printed diagrams/screenshots, not
facsimiles or raster embeds.
"""
from hp_common import h2, note, p

import hp_ch16a as A
import hp_ch16b as B
import hp_ch16c as C
import hp_ch16d as D

PAGES_SRC = 32
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications P2: plant information entries"
TITLE_VI = "Ứng dụng quy trình P2: các mục thông tin nhà máy"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> IndustryBest · DATREC · WEB*VMI · "
                "GERA · ODM · GPC · C:Suite · RESOLUTION · ProcessNet · Exaquantum")
    return ("<b>Key terms in this unit.</b> IndustryBest · DATREC · WEB*VMI · GERA · "
            "ODM · GPC · C:Suite · RESOLUTION · ProcessNet · Exaquantum")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục ‘Plant information’, ‘Plant information integration’ và ‘Plant "
                "information management’ theo thứ tự chỉ mục quy trình in, gồm PDF trang "
                "143–174. Các tiêu đề ‘continued’ in ở cuối trang chẵn được giữ dưới dạng nhãn "
                "in đậm riêng. Mười sáu hình minh họa được vẽ lại dạng vector đơn giản hóa từ "
                "các trang in: sơ đồ, bảng điều khiển và ảnh chụp màn hình trong bản gốc được "
                "thay bằng các bảng, đường xu hướng và khối dễ đọc; nhãn trong vùng ký tự dùng "
                "riêng của PDF được đọc từ trang in. Ảnh sản phẩm có lớp phủ ‘RESOLUTION’ trên "
                "trang 169 không được vẽ lại vì không phải sơ đồ kỹ thuật; đánh số hình vẫn "
                "liên tục qua trang 173. Cách viết trong bản in như ‘IndustryBest’, ‘WEB*VMI "
                "the Inventory Management’, ‘Early fault detection &amp; diagnostics’, "
                "‘C:Suite Process Modeller (CPM)’, ‘non conformance’, ‘sollution’, ‘hihi-lolo’, "
                "‘5 –10,000’, ‘ALL plant data’, ‘ERP/SCM/CRM’, ‘ICIMS’ và lỗi chính tả ‘mystem’ "
                "trên trang 173 được giữ nguyên. Chùm tài liệu tham khảo dài trên trang 172 "
                "cũng được giữ nguyên thứ tự. Thanh điều hướng web ‘home process index company "
                "index’ và banner nhà tài trợ ‘CLICK HERE to e-mail for more information’ được "
                "ghi chú thay vì dịch. Mọi con số, đơn vị, ngày tháng, tên công ty và tên sản "
                "phẩm được giữ nguyên trong cả hai bản.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups the "
            "‘Plant information’, ‘Plant information integration’ and ‘Plant information "
            "management’ entries in printed process-index order, covering PDF pp. 143-174. "
            "Printed ‘continued’ headings on the even pages are kept as separate bold labels. "
            "Sixteen figures are simplified vector redrawings from the page images: printed "
            "diagrams, dashboards and screenshots are represented as legible boxes, trends and "
            "panels, and private-use glyph labels were read from the renders. The product "
            "photograph with a ‘RESOLUTION’ overlay on p. 169 is not redrawn because it is not "
            "a technical diagram; figure numbering stays contiguous through p. 173. Printed "
            "spellings such as ‘IndustryBest’, ‘WEB*VMI the Inventory Management’, ‘Early fault "
            "detection &amp; diagnostics’, ‘C:Suite Process Modeller (CPM)’, ‘non conformance’, "
            "‘sollution’, ‘hihi-lolo’, ‘5 –10,000’, ‘ALL plant data’, ‘ERP/SCM/CRM’, ‘ICIMS’ and "
            "the ‘mystem’ typo on p. 173 are retained, as is the long reference string on "
            "p. 172 in printed order. Web navigation strips (‘home process index company "
            "index’) and the sponsor banner ‘CLICK HERE to e-mail for more information’ are "
            "noted rather than translated. All figures, units, dates, company names and "
            "product names are kept in both languages.")


def body_vi():
    b = [h2("16 — " + TITLE_VI, "16 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(B.body_vi())
    b.append(C.body_vi())
    b.append(D.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("16 — " + TITLE_EN, "16 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(B.body_en())
    b.append(C.body_en())
    b.append(D.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
