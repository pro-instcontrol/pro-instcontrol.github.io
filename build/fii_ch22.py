# -*- coding: utf-8 -*-
"""FII Unit 22 — Appendix I: Tables for Orifice Meter and Venturimeter.

Bilingual EN/VI appendix: three coefficient tables and the printed flow
coefficient relation.  Source PDF pp.335–336 = printed pp.315–316.
"""
from fii_common import h2, h3, p, eq, note, table

PAGES_SRC = 2
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Appendix I: Tables for Orifice Meter and Venturimeter"
TITLE_VI = "Phụ lục I: Bảng cho đồng hồ orifice và venturi"

INTRO_VI = (
    "<i>Phụ lục này tái hiện ba bảng hệ số nguyên bản dùng cho đồng hồ "
    "orifice và venturimeter, cùng với công thức hệ số lưu lượng được in "
    "ngay dưới bảng cuối. Tất cả giá trị số và kí hiệu được giữ nguyên như "
    "trang in 315 (PDF trang 315).</i>"
)
INTRO_EN = (
    "<i>This appendix reproduces the printed three coefficient tables for "
    "orifice meters and venturimeters, together with the flow-coefficient "
    "relation printed beneath the last table. All numerical values and "
    "symbols are retained from printed p.315 (PDF p.335).</i>"
)


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của phụ lục.</b> "
                "hệ số lưu lượng · hệ số xả · đồng hồ orifice · venturimeter · "
                "số Reynolds · đường kính ống · đường kính cổ hẹp · tỉ số β · "
                "K · C<sub>d</sub></div>")
    return ("<div class=\"note\"><b>Key terms in this appendix.</b> flow "
            "coefficient · discharge coefficient · orifice meter · "
            "venturimeter · Reynolds number · pipe diameter · throat diameter · "
            "beta ratio · K · C<sub>d</sub></div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 335 là trang in 315 và chứa toàn bộ nội dung; PDF trang 336 "
            "là trang trống; Phụ lục II bắt đầu ở PDF trang 337 / trang in 317. "
            "Lớp văn bản PDF tách sai ‘Orifice’ và ‘Coefficient’ thành ‘Orifi ce’ "
            "và ‘Coeffi cient’; bản dịch dùng cách viết đúng như trên hình in. "
            "Giữ nguyên `0.05m` (không có dấu cách), các giá trị `0.9725`, "
            "`0.7630`, `0.6046` và kí hiệu `β = 0.5`. Công thức in là "
            "`K = Cd/√(1 − β⁴)` với tử số `Cd` không có chỉ số dưới. "
            "Không có hình, bảng được đánh số hay tài liệu tham khảo trong "
            "phụ lục này. Không có kí tự CJK, dấu &amp; trần, thực thể đặt tên, "
            "từ cấm tiếng Tây Ban Nha hay dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.335 is "
        "printed p.315 and carries all content; PDF p.336 is blank; Appendix "
        "II begins on PDF p.337 / printed p.317. The PDF text layer splits "
        "‘Orifice’ and ‘Coefficient’ into ‘Orifi ce’ and ‘Coeffi cient’; the "
        "correct printed spellings are used here. Retained `0.05m` with no "
        "space, values such as `0.9725`, `0.7630` and `0.6046`, and the "
        "notation `β = 0.5`. The printed relation is `K = Cd/√(1 − β⁴)` "
        "with `Cd` written without a subscript. There are no figures, "
        "numbered table labels or references in this appendix. There are no "
        "CJK characters, bare ampersands, named entities, Spanish guard hits "
        "or Vietnamese leakage into the English prose."
    )


def _tables(lang):
    if lang == "vi":
        t1title = "Bảng hệ số lưu lượng của đồng hồ orifice (ống 10 cm hoặc 0,1 m), β = 0,5"
        t2title = "Bảng hệ số xả (C<sub>d</sub>) của venturimeter"
        t3title = "Bảng hệ số lưu lượng của đồng hồ orifice (đường kính ống = 0,05m)"
        re = "Re<sub>e</sub>"
        reynolds = "Số Reynolds"
        pipe = "Đường kính ống (cm)"
        throat = "Đường kính cổ hẹp (cm)"
        flowcoef = "Hệ số lưu lượng"
    else:
        t1title = "Table for Flow Coefficient of Orifice Meter (10 cm or 0.1 m pipe), β = 0.5"
        t2title = "Table for Discharge Coefficient (C<sub>d</sub>) of Venturimeter"
        t3title = "Table for Flow Coefficient of Orifice Meter (Pipe Diameter = 0.05m)"
        re = "R<sub>e</sub>"
        reynolds = "Reynolds No."
        pipe = "Pipe Diameter (cm)"
        throat = "Throat Diameter (cm)"
        flowcoef = "Flow co-efficient"

    t1 = table(
        [re, "10<sup>4</sup>", "10<sup>5</sup>"],
        [["K", "0.6631", "0.6271"]],
        caption=t1title,
    )
    t2 = table(
        [pipe, throat, "10<sup>4</sup>", "10<sup>5</sup>", "10<sup>6</sup>"],
        [
            ["2.54", "1.27", "0.946", "0.972", "0.9725"],
            ["5.01", "2.54", "0.948", "0.975", "0.977"],
        ],
        caption=t2title,
    )
    t3 = table(
        ["β", "10<sup>4</sup>", "10<sup>5</sup>"],
        [
            ["0.1", "0.613", "0.6046"],
            ["0.2", "0.610", "0.5987"],
            ["0.3", "0.615", "0.6018"],
            ["0.4", "0.6278", "0.6104"],
            ["0.5", "0.6521", "0.6275"],
            ["0.6", "0.6945", "0.6558"],
            ["0.7", "0.7630", "0.7025"],
        ],
        caption=t3title,
    )
    return t1, t2, t3, reynolds, flowcoef


def body_vi():
    b = [h2("22 — " + TITLE_VI, "22 — " + TITLE_EN)]
    b.append(h3("Appendix I — Bảng cho đồng hồ orifice và venturi",
                "Appendix I — Tables for Orifice Meter and Venturimeter"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p(INTRO_VI))
    b.append(note_terms("vi"))
    t1, t2, t3, reynolds, flowcoef = _tables("vi")
    b.append(p("<b>Bảng hệ số lưu lượng của đồng hồ orifice</b> — ống 10 cm "
               "hoặc 0,1 m, β = 0,5"))
    b.append(t1)
    b.append(p("<b>Bảng hệ số xả của venturimeter</b> — " + reynolds))
    b.append(t2)
    b.append(p("<b>Bảng hệ số lưu lượng của đồng hồ orifice</b> — đường kính "
               "ống = 0,05m"))
    b.append(t3)
    b.append(p(flowcoef + " " + eq("K = C<sub>d</sub>/√(1 − β<sup>4</sup>)")))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("22 — " + TITLE_EN, "22 — " + TITLE_EN)]
    b.append(h3("Appendix I — Tables for Orifice Meter and Venturimeter",
                "Appendix I — Tables for Orifice Meter and Venturimeter"))
    b.append(p("<i>Author: " + BYLINE + "</i>"))
    b.append(p(INTRO_EN))
    b.append(note_terms("en"))
    t1, t2, t3, reynolds, flowcoef = _tables("en")
    b.append(p("<b>Table for Flow Coefficient of Orifice Meter</b> — "
               "10 cm or 0.1 m pipe, β = 0.5"))
    b.append(t1)
    b.append(p("<b>Table for Discharge Coefficient (C<sub>d</sub>) of "
               "Venturimeter</b> — " + reynolds))
    b.append(t2)
    b.append(p("<b>Table for Flow Coefficient of Orifice Meter</b> — "
               "Pipe Diameter = 0.05m"))
    b.append(t3)
    b.append(p(flowcoef + " " + eq("K = C<sub>d</sub>/√(1 − β<sup>4</sup>)")))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
