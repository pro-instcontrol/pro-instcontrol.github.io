# -*- coding: utf-8 -*-
"""Unit 2 — Process applications A: acrylonitrile recovery to ammonia.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 5-20. Five printed
process diagrams are simplified vector redrawings, not facsimiles.
"""
from hp_common import h2, note, p

import hp_ch02a as _a
import hp_ch02b as _b

PAGES_SRC = 16
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications A: acrylonitrile recovery to ammonia"
TITLE_VI = "Ứng dụng quy trình A: thu hồi acrylonitril đến amonia"

_SECTIONS = (_a, _b)


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> điều khiển tiên tiến · điều khiển dự báo đa biến · "
                "mô hình động · tối ưu trực tuyến · lò cracking · tháp hấp thụ · alkyl hóa · "
                "xử lý bằng amin · lò reform · tổng hợp amonia · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> advanced process control · multivariable predictive control · "
            "dynamic model · online optimization · cracking furnace · absorber · alkylation · "
            "amine treating · reformer · ammonia synthesis · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này nhóm "
                "các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang 5–20. Mọi "
                "mục ứng dụng đều giữ nhãn tiểu mục in (Application, Strategy, Computer platform, "
                "Economics, Commercial installations, Licensor), số liệu, tên sản phẩm và tên công ty. "
                "Năm sơ đồ quy trình in được vẽ lại dạng vector đơn giản hóa, không phải bản sao; nhãn "
                "trên sơ đồ được giữ ngắn gọn để dễ đọc. Các lỗi OCR ghép âm (‘con-trol’, ‘simula-tion’) "
                "được nối lại; thanh điều hướng web và banner nhà tài trợ được ghi chú thay vì dịch. "
                "Một số lỗi chính tả của bản gốc (‘contractors’, ‘affects’) được giữ nguyên ở bản Anh "
                "kèm ghi chú.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups applications "
            "in the printed process-index alphabetical order, covering PDF pp. 5-20. Every application "
            "keeps its printed subsection labels (Application, Strategy, Computer platform, Economics, "
            "Commercial installations, Licensor), figures, product names and company names. The five "
            "printed process diagrams are simplified vector redrawings, not facsimiles; their internal "
            "labels are shortened for legibility. OCR ligature splits (‘con-trol’, ‘simula-tion’) are "
            "rejoined; web navigation strips and sponsor artwork are noted rather than translated. "
            "A few printed typos (‘contractors’, ‘affects’) are retained in the English text with notes.")


def body_vi():
    b = [h2("2 — " + TITLE_VI, "2 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("2 — " + TITLE_EN, "2 — " + TITLE_EN)]
    for m in _SECTIONS:
        b.append(m.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
