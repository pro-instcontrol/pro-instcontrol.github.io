# -*- coding: utf-8 -*-
"""Shared data for FII Unit 19 (Bibliography)."""

PAGES_SRC = 2
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Bibliography"
TITLE_VI = "Thư mục tài liệu tham khảo"

INTRO_VI = (
    "<i>35 mục dưới đây tái hiện thư mục tài liệu tham khảo của nguyên bản theo "
    "đúng thứ tự. Tên sách và tên bài được giữ nguyên bằng tiếng Anh như bản in; "
    "danh sách đánh số không thay đổi, lấy từ PDF trang 267–268 / trang in "
    "247–248.</i>"
)
INTRO_EN = (
    "<i>The 35 entries below reproduce the printed bibliography in source order. "
    "Book and article titles keep the printed English wording; the numbered list "
    "is unchanged from PDF pp.267–268 / printed pp.247–248.</i>"
)


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của đơn vị.</b> "
                "thư mục tài liệu tham khảo · mục · tác giả · nhan đề · tạp chí · "
                "nhà xuất bản · ấn bản · năm · URL</div>")
    return ("<div class=\"note\"><b>Key terms in this unit.</b> bibliography · "
            "reference · entry · author · title · journal · publisher · edition · "
            "year · URL</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 267 mang tiêu đề ‘Bibliography’ và các mục 1–21; PDF trang "
            "268 có tiêu đề chạy ‘248 • BIBLIOGRAPHY’ và các mục 22–35. Đơn vị "
            "này có 35 mục tài liệu tham khảo, 0 hình, 0 phương trình, 0 bảng, "
            "0 tiêu đề đánh số, 0 bài toán và 0 ghi chú riêng. Các mục được giữ "
            "nguyên bằng tiếng Anh vì là dữ liệu thư mục gồm tên tác giả, nhan đề, "
            "tạp chí, nhà xuất bản, URL và năm; bản tiếng Việt chỉ dịch tiêu đề, "
            "lời dẫn và ghi chú. Chữ nghiêng được dùng cho nhan đề sách và bài. "
            "Lỗi OCR ‘Mesaurement’ ở mục 18 được sửa theo bản in ‘Measurement’. "
            "Mục 32 in ‘Breckenbridge’, trong khi phần văn bản chương 18 dùng "
            "‘Brekenbridge’; giữ nguyên cả hai. Giữ nguyên ‘critical component’, "
            "‘fibre and electro optics’, ‘in ed. T. K. Ghose, A. K. Fiechter, and "
            "N. Blakebrough’, ‘O2 tensions’, ‘Thomson Brooks’, ‘Kogakusha’, "
            "‘Addison-Wesley Publishing Company’, ‘R. Ohba (edited)’, ‘N. Zuech "
            "(edited)’, các URL in nguyên văn và mọi dấu &amp; được thoát. "
            "Không có kí tự CJK, dấu &amp; trần, thực thể đặt tên, từ cấm tiếng "
            "Tây Ban Nha hay dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.267 carries "
        "the ‘Bibliography’ heading and entries 1–21; PDF p.268 carries the running "
        "header ‘248 • BIBLIOGRAPHY’ and entries 22–35. The unit has 35 reference "
        "entries, no figures, equations, tables, numbered headings, problems or "
        "chapter-specific notes. Entries are retained in printed English in both "
        "views because they are bibliographic data: author names, titles, journals, "
        "publishers, URLs and years are not translated; the Vietnamese view "
        "localizes the heading, introduction and notes. Italics mark book and "
        "article titles. The OCR error ‘Mesaurement’ in entry 18 is corrected to "
        "the printed ‘Measurement’. Entry 32 prints ‘Breckenbridge’ while the "
        "Chapter 18 prose uses ‘Brekenbridge’; both spellings are retained in "
        "their own places. Retained: ‘critical component’, ‘fibre and electro "
        "optics’, ‘in ed. T. K. Ghose, A. K. Fiechter, and N. Blakebrough’, "
        "‘O2 tensions’, ‘Thomson Brooks’, ‘Kogakusha’, ‘Addison-Wesley Publishing "
        "Company’, ‘R. Ohba (edited)’, ‘N. Zuech (edited)’, the URLs exactly as "
        "printed, and every escaped ampersand. There are no CJK characters, bare "
        "ampersands, named entities, Spanish guard hits or Vietnamese leakage "
        "into the English prose."
    )
