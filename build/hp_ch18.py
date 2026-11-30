# -*- coding: utf-8 -*-
"""Unit 18 — Process applications S to V: syngas generation plant to VCM.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 206-214. Printed entries
are kept in process-index order; the four figures are simplified vector
redrawings of printed diagrams, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch18a as A
import hp_ch18b as B

PAGES_SRC = 9
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications S to V: syngas generation plant to vinyl chloride monomer"
TITLE_VI = "Ứng dụng quy trình S đến V: nhà máy khí tổng hợp đến vinyl chloride monomer"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> MVC · RMPCT · Profit Controller / Profit "
                "Optimizer · GMAXC™ · MVPC · Z-Way · DSA · OSA · PlantWeb · AMS Suite · "
                "HPS/MPS/LPS · GT1/GT2 · WHB · EDC · VCM · 4CBA")
    return ("<b>Key terms in this unit.</b> MVC · RMPCT · Profit Controller / Profit "
            "Optimizer · GMAXC™ · MVPC · Z-Way · DSA · OSA · PlantWeb · AMS Suite · "
            "HPS/MPS/LPS · GT1/GT2 · WHB · EDC · VCM · 4CBA")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "206–214, từ ‘Syngas generation plant’ đến ‘Vinyl chloride monomer’; trang 215 "
                "bắt đầu đơn vị 19. Bốn hình minh họa trên các trang 206, 208, 209 và 211 được "
                "vẽ lại dạng vector đơn giản hóa từ trang in; nhãn trong vùng ký tự dùng riêng "
                "của PDF trên trang 211 được đọc từ ảnh in. Ba mục ‘Terephthalic acid’ liên tiếp "
                "và hai mục ‘Utilities’ liên tiếp được giữ riêng như bản in. Các nhãn in đậm số "
                "ít/nhiều như ‘Commercial installation.’ trên trang 206, ‘Reference.’ trên trang "
                "208, ‘Commercial installations.’ trên các trang 209/211/214, ‘Strategies.’ trên "
                "trang 211 và ‘Strategy.’ trên trang 212 được giữ nguyên. Cách viết trong bản in "
                "như ‘5 and12 months’, ‘on three terephthalic acid azeotropic dehydrators’ (không "
                "có dấu chấm), ‘15-50%’, ‘0.5Mlb/ton’, ‘Karlsruhe,1982’, ‘INTER PEC CHINA ‘91’, "
                "‘Splitter Operations,“’, ‘Z-Way’, ‘MA’, ‘NBA/PX’, ‘HAC’, ‘HPS/MPS/LPS’, "
                "‘GT1/GT2’, ‘WHB’, ‘DS’, ‘LD’, ‘4CBA’, ‘CTA’, ‘PTA’ và ‘TA’ được giữ nguyên. "
                "Thanh điều hướng web ‘home process index company index’ và banner nhà tài trợ "
                "‘CLICK HERE to e-mail for more information’ được ghi chú thay vì dịch. Mọi con "
                "số, đơn vị, ngày tháng, tên công ty và tài liệu tham khảo được giữ nguyên trong "
                "cả hai bản.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "206-214, from ‘Syngas generation plant’ to ‘Vinyl chloride monomer’; p. 215 "
            "starts unit 19. The four figures on pp. 206, 208, 209 and 211 are simplified vector "
            "redrawings from the page images; private-use glyph labels in the p. 211 diagram were "
            "read from the render. Three consecutive ‘Terephthalic acid’ entries and two "
            "consecutive ‘Utilities’ entries are kept separate as printed. Printed singular and "
            "plural labels such as ‘Commercial installation.’ on p. 206, ‘Reference.’ on p. 208, "
            "‘Commercial installations.’ on pp. 209/211/214, ‘Strategies.’ on p. 211 and "
            "‘Strategy.’ on p. 212 are retained. Printed spellings such as ‘5 and12 months’, "
            "‘on three terephthalic acid azeotropic dehydrators’ without a full stop, ‘15-50%’, "
            "‘0.5Mlb/ton’, ‘Karlsruhe,1982’, ‘INTER PEC CHINA ‘91’, ‘Splitter Operations,“’, "
            "‘Z-Way’, ‘MA’, ‘NBA/PX’, ‘HAC’, ‘HPS/MPS/LPS’, ‘GT1/GT2’, ‘WHB’, ‘DS’, ‘LD’, "
            "‘4CBA’, ‘CTA’, ‘PTA’ and ‘TA’ are retained. Web navigation strips (‘home process "
            "index company index’) and the sponsor banner (‘CLICK HERE to e-mail for more "
            "information’) are noted rather than translated. All figures, units, dates, company "
            "names and reference entries are kept in both languages.")


def body_vi():
    b = [h2("18 — " + TITLE_VI, "18 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(B.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("18 — " + TITLE_EN, "18 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(B.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)
