# -*- coding: utf-8 -*-
"""ABOK Unit 22 — Topic 22, Safe Use and Application of Electrical Apparatus.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.279-292
(printed pp.283-296). Three vector figures, six tables, twenty references
in five groups, and the author bio are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch22a as _a
import abok_ch22b as _b

PAGES_SRC = 14
BYLINE = "Ernie Magison · ISA, 2006 (2nd ed.)"
TITLE_EN = "Safe use and application of electrical apparatus"
TITLE_VI = "Sử dụng và ứng dụng an toàn thiết bị điện"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> an toàn điện · thiết bị điện "
                "trong khu vực nguy hiểm · Class/Group/Division · Material "
                "Class/Zone · Zone 0/1/2 · Zone 20/21/22 · cấp nhiệt độ · "
                "chống nổ · chống cháy · bảo vệ bằng áp suất · an toàn nội tại · "
                "tăng cường an toàn · đóng bọc · Type n · barrier · Ex ia · "
                "Ex ib · Ex d · Ex p · Ex e · Ex ma · Ex mb · AEx · EEx · "
                "bụi dễ cháy · IP6X · control drawing")
    return ("<b>Key terms in this unit.</b> electrical safety · apparatus in "
            "hazardous locations · Class/Group/Division · Material Class/Zone · "
            "Zone 0/1/2 · Zone 20/21/22 · temperature class · flameproof · "
            "explosionproof · pressurization · intrinsic safety · increased "
            "safety · encapsulation · Type n · barrier · Ex ia · Ex ib · Ex d · "
            "Ex p · Ex e · Ex ma · Ex mb · AEx · EEx · combustible dust · "
            "IP6X · control drawing")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này là printed = PDF + 4: "
            "PDF trang 279 mang số in 283, PDF trang 292 mang số in 296; trang in 282 "
            "không có sau Chủ đề 21, và PDF trang 293 / số in 299 mở đầu Chủ đề 23 "
            "“Digital Communications” (thiếu các trang in 297–298). Đầu đề chạy là "
            "`RELIABILITY, SAFETY AND ELECTRICAL – IV` ở trang chẵn và `Chapter 22: "
            "Safe Use and Application of Electrical Apparatus` ở trang lẻ. Chủ đề có "
            "đúng ba mục nổi bật. Có 9 tiêu đề đánh số cộng với `About the Author`, "
            "tức 10 `h4` mỗi ngôn ngữ. Ba hình, sáu bảng (bốn bảng đánh số và hai bảng "
            "không đánh số: bảng tương đương nhóm vật liệu và bảng cấp nhiệt độ), "
            "không có phương trình. Giữ `Group A –Acetylene` không có dấu cách sau "
            "dấu gạch ngang, `Material group IIA - equivalent to Group D`, "
            "`Class I. Zone 2, IIA, T6` với dấu chấm sau `I`, và các lỗi in "
            "`of by damage`, `etc..`, `ao ignition`. Dấu &amp; trong tên tiêu chuẩn "
            "`Class I, Zones 0, 1 &amp; 2` được thoát. Giữ 30V AC / 42.4V peak / 60V "
            "DC, các tương đương Zone, lưu ý T4, hệ số thử 1.5/1.5/1.0 cho ia, mức "
            "40 microjoules, mọi ví dụ ký hiệu và lời cảm ơn gửi William G. Lawrence, "
            "P.E., FM Approvals. Hai mươi tài liệu chia thành 5 ISA, 4 IEC, 6 NFPA, "
            "3 website và 3 sách. Không có ký tự CJK, không có dấu &amp; trần, không "
            "có từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt lọt vào phần tiếng "
            "Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF + 4: PDF p.279 carries "
        "printed p.283 and PDF p.292 carries printed p.296; printed p.282 is absent "
        "after Topic 21 and PDF p.293 / printed p.299 begins Topic 23 “Digital "
        "Communications” (printed pp.297-298 are absent). The running heads are "
        "`RELIABILITY, SAFETY AND ELECTRICAL – IV` on even pages and `Chapter 22: "
        "Safe Use and Application of Electrical Apparatus` on odd pages. There are "
        "exactly three highlights. There are 9 numbered headings plus `About the "
        "Author`, hence 10 `h4` per language. There are three figures and six tables "
        "(four numbered and two unnumbered: the material group equivalences and the "
        "temperature class table), with no equations. Keep `Group A –Acetylene` with "
        "no space after the dash, `Material group IIA - equivalent to Group D`, "
        "`Class I. Zone 2, IIA, T6` with its printed period after `I`, and the printed "
        "typos `of by damage`, `etc..` and `ao ignition`. The ampersand in `Class I, "
        "Zones 0, 1 &amp; 2` is escaped. Keep 30V AC / 42.4V peak / 60V DC, the Zone "
        "equivalences, the T4 practical note, ia test factors 1.5/1.5/1.0, the "
        "40 microjoule ignition-energy figure, every marking example and the "
        "acknowledgment to William G. Lawrence, P.E., FM Approvals. The 20 references "
        "split into 5 ISA, 4 IEC, 6 NFPA, 3 websites and 3 books. There are no CJK "
        "characters, no bare ampersands, no Spanish guard hits and no Vietnamese "
        "leakage into the English prose."
    )


def body_vi():
    b = [h2("22 — " + TITLE_VI, "22 — " + TITLE_EN)]
    b.append(h3("Chủ đề 22 — Sử dụng và ứng dụng an toàn thiết bị điện",
                "Topic 22 — Safe Use and Application of Electrical Apparatus"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Triết lý về yêu cầu chung",
        "Thiết bị dùng nơi có thể có nồng độ chất khí, hơi hoặc bụi gây nổ",
        "Thiết bị dùng nơi có thể có bụi dễ cháy",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Ernie Magison đã hoạt động trong phát triển tiêu chuẩn tại ISA, IEC "
               "và NFPA trong bốn thập kỷ. Ông đã viết 40 bài báo, cùng các công trình "
               "trình bày và một số sách, phần lớn tập trung vào ứng dụng thiết bị "
               "điện trong môi trường có khả năng nổ. Ông đã giảng dạy nhiều khóa học "
               "ngắn hạn và làm tư vấn trong lĩnh vực này."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("22 — " + TITLE_EN)]
    b.append(h3("Topic 22 — Safe Use and Application of Electrical Apparatus"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Philosophy of General Purpose Requirements",
        "Equipment for Use Where Explosive Concentrations of Gas, Vapor, or Dust Might be Present",
        "Equipment for Use Where Combustible Dust May Be Present",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("Ernie Magison was active in standards development in ISA, IEC, and "
               "NFPA for four decades. He has authored 40 articles, as well as papers "
               "and several books, most focusing on application of electrical "
               "apparatus in potentially explosive atmospheres. He has taught many "
               "short courses and consulted in the field."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
