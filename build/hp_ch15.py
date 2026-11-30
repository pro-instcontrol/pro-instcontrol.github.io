# -*- coding: utf-8 -*-
"""Unit 15 — Process applications P1: paraxylene plant to planning, blending and scheduling.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 128-142. The printed
entries are kept in process-index order; the six diagrams are simplified vector
redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch15a as A
import hp_ch15b as B
import hp_ch15c as C

PAGES_SRC = 15
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = ("Process applications P1: paraxylene plant to planning, blending "
            "and scheduling")
TITLE_VI = ("Ứng dụng quy trình P1: nhà máy paraxylene đến lập kế hoạch, "
            "pha trộn và điều độ")


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> điều khiển quy trình hình học · "
                "POX · MPC · CHP · Business.FLEX PKS · NL Planner · PETRO · aspenONE")
    return ("<b>Key terms in this unit.</b> Geometric Process Control · POX · MPC · "
            "CHP · Business.FLEX PKS · NL Planner · PETRO · aspenONE")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này "
                "nhóm các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang "
                "128–142, từ ‘Paraxylene plant (geometric process control)’ đến ‘Planning, "
                "blending and scheduling’. Mỗi tiêu đề ‘continued’ in ở cuối trang được giữ dưới "
                "dạng nhãn in đậm riêng. Sáu sơ đồ in trên các trang 128, 130, 134, 136, 138 và "
                "140 được vẽ lại dạng vector đơn giản hóa; nhãn trong vùng ký tự dùng riêng của "
                "bản PDF được đọc từ trang in, không lấy từ lớp văn bản bị lỗi. Bản in trang "
                "128 nói về ‘the plot below’ nhưng hình in trên trang đó là sơ đồ quy trình, "
                "không phải biểu đồ dữ liệu; cách viết đó được giữ nguyên. Hai trang 138 và 140 "
                "dùng chung một hình minh họa mô hình phi tuyến; caption phân biệt bối cảnh "
                "olefin NL Planner và lọc dầu PETRO. Cách viết trong bản in như ‘plants IP21 "
                "historian’, ‘Objective/strategy.’, ‘Developer/licensor:’, ‘can then by used’, "
                "‘4 – 8%’, ‘5 –15 percent’, ‘50 –70%’, ‘O2 /feed’, ‘1Q 2006’, ‘$0.01– "
                "0.05/barrel feed’, ‘Applications.’, ‘Application:’, ‘Licensing agent.’, "
                "‘Feedstock avails and cost’, ‘First-principles, Equation-based model’ và "
                "‘Spyro’ được giữ nguyên. Thanh điều hướng web ‘home process index company "
                "index’ và banner nhà tài trợ ‘CLICK HERE to e-mail for more information’ được "
                "ghi chú thay vì dịch. Mọi con số, đơn vị, tên công ty và tên mô-đun được giữ "
                "nguyên trong cả hai bản.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups "
            "applications in the printed process-index alphabetical order, covering PDF pp. "
            "128-142, from ‘Paraxylene plant (geometric process control)’ to ‘Planning, "
            "blending and scheduling’. Each printed ‘continued’ heading is kept as a separate "
            "bold label. The six diagrams on pp. 128, 130, 134, 136, 138 and 140 are "
            "simplified vector redrawings; the private-use glyph labels were read from the "
            "page images rather than the garbled text layer. The p. 128 prose refers to "
            "‘the plot below’, but the artwork printed there is a process schematic rather "
            "than a data plot; the wording is retained. Pp. 138 and 140 print the same "
            "generic nonlinear-model artwork; the captions distinguish the olefins NL Planner "
            "and refining PETRO contexts. Printed spellings such as ‘plants IP21 historian’, "
            "‘Objective/strategy.’, ‘Developer/licensor:’, ‘can then by used’, ‘4 – 8%’, "
            "‘5 –15 percent’, ‘50 –70%’, ‘O2 /feed’, ‘1Q 2006’, ‘$0.01– 0.05/barrel feed’, "
            "‘Applications.’, ‘Application:’, ‘Licensing agent.’, ‘Feedstock avails and "
            "cost’, ‘First-principles, Equation-based model’ and ‘Spyro’ are retained. Web "
            "navigation strips (‘home process index company index’) and the sponsor banner "
            "‘CLICK HERE to e-mail for more information’ are noted rather than translated. "
            "All figures, units, company names and module names are kept in both languages.")


def body_vi():
    b = [h2("15 — " + TITLE_VI, "15 — " + TITLE_EN)]
    b.append(A.body_vi())
    b.append(B.body_vi())
    b.append(C.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("15 — " + TITLE_EN, "15 — " + TITLE_EN)]
    b.append(A.body_en())
    b.append(B.body_en())
    b.append(C.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
