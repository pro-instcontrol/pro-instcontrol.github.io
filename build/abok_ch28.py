# -*- coding: utf-8 -*-
"""ABOK Unit 28 — Topic 28, Data Management.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.355-364
(printed pp.363-372). Ten vector figure redraws, seven bibliography entries
and the author bio are reproduced in EN and VI. No tables or equations
occur in this unit.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch28a as _a
import abok_ch28b as _b
import abok_ch28c as _c

PAGES_SRC = 10
BYLINE = "Diana C. Bouchard · ISA, 2006 (2nd ed.)"
TITLE_EN = "Data Management"
TITLE_VI = "Quản lý dữ liệu"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> cơ sở dữ liệu · bản ghi · "
                "trường dữ liệu · trường khóa · quan hệ một-một / một-nhiều / "
                "nhiều-nhiều · cơ sở dữ liệu phẳng · cơ sở dữ liệu quan hệ · "
                "chuẩn hóa (normal form) · truy vấn · SQL · báo cáo · lưu trữ "
                "và truy xuất · khai phá dữ liệu · kho dữ liệu · lấy mẫu · "
                "lọc · nén dải chết (deadband) · tệp chính / tệp giao dịch · "
                "khóa tệp và khóa bản ghi · cơ sở dữ liệu thời gian thực · "
                "chất lượng dữ liệu · tài liệu hóa dữ liệu · bảo mật dữ liệu")
    return ("<b>Key terms in this unit.</b> database · record · field · key "
            "field · one-to-one / one-to-many / many-to-many relationship · "
            "flat file · relational database · normal form · query · SQL · "
            "report · storage and retrieval · data mining · data warehouse · "
            "sampling · filtering · compression deadband · master file / "
            "transaction file · file and record locking · real-time process "
            "database · data quality · data documentation · data security")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở đơn vị này độ lệch đổi từ printed "
            "= PDF + 7 sang printed = PDF + 8: PDF trang 355 mang số in 363, "
            "PDF trang 364 mang số in 372; trang in 362 không có, và PDF trang "
            "365 / số in 373 mở đầu Chủ đề 29 “Software” của Jonas Berge. Không "
            "có trang nào bị thiếu trong phạm vi 355–364. Đầu đề chạy là `363` "
            "ở trang mở đầu, `INTEGRATION AND SOFTWARE – V` ở các trang chẵn và "
            "`Chapter 28: Data Management` ở các trang lẻ. Mục lục in chỉ có "
            "các mục ở cấp chương, nhưng thân bài có 15 tiêu đề đánh số "
            "28.1–28.15; cộng với `About the Author` thì mỗi ngôn ngữ có 16 "
            "`h4`. Có sáu mục nổi bật, mười hình (gồm cả Hình 28-9 có dạng bảng "
            "nhưng được in như một hình), không có bảng HTML, không có phương "
            "trình và không có chú thích cuối trang. Bảy tài liệu nằm trong một "
            "danh sách; một tiểu sử tác giả. Giữ nguyên cách in “Standard Query "
            "Language” cho SQL, dấu ngoặc kép kiểu cong quanh `%Coriolis` và "
            "`%Acid`, dấu `(` chưa đóng trong truy vấn, lỗi `such are Oracle` "
            "ở mục 28.11, cụm `“expiry date”`, các giá trị 10 phút / 10%, tên "
            "`Anderson`, `LeMoyne`, `Parrish`, `Williams`, bốn nhóm chất lượng "
            "dữ liệu cùng toàn bộ tiêu chí, và các chi tiết năm, tập, số và "
            "trang của bảy tài liệu. Mọi dấu &amp; đều được thoát. Không có ký "
            "tự CJK, không có dấu &amp; trần, không có từ cấm tiếng Tây Ban Nha "
            "và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here changes from printed = PDF + 7 "
        "to printed = PDF + 8: PDF p.355 carries printed p.363 and PDF p.364 "
        "carries printed p.372; printed p.362 is absent and PDF p.365 / "
        "printed p.373 opens Topic 29 “Software” by Jonas Berge. No page is "
        "missing inside 355-364. The running heads are `363` on the opening "
        "page, `INTEGRATION AND SOFTWARE – V` on even pages and `Chapter 28: "
        "Data Management` on odd pages. The printed TOC lists only "
        "chapter-level entries, but the body contains 15 numbered headings "
        "28.1-28.15; with `About the Author` this gives 16 `h4` per language. "
        "There are six highlights, ten figures (including Figure 28-9, which "
        "has a table-like body but is printed as a figure), no HTML tables, "
        "no equations and no footnotes; seven references appear in one list "
        "and there is one author bio. Keep the printed expansion “Standard "
        "Query Language” for SQL, the curly quotes around `%Coriolis` and "
        "`%Acid`, the unclosed `(` in the query, the printed `such are Oracle` "
        "in 28.11, `“expiry date”`, the 10-minute / 10% values, the names "
        "`Anderson`, `LeMoyne`, `Parrish` and `Williams`, the four data-quality "
        "categories with all their dimensions, and the year/volume/issue/page "
        "details of the seven references. Every ampersand is escaped. There "
        "are no CJK characters, no bare ampersands, no Spanish guard hits and "
        "no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("28 — " + TITLE_VI, "28 — " + TITLE_EN)]
    b.append(h3("Chủ đề 28 — Quản lý dữ liệu", "Topic 28 — Data Management"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Quan hệ dữ liệu, lưu trữ và truy xuất, các vấn đề chất lượng",
        "Cấu trúc cơ sở dữ liệu, các loại, vận hành, phần mềm và bảo trì",
        "Cơ sở thiết kế cơ sở dữ liệu",
        "Truy vấn và báo cáo",
        "Yêu cầu đặc biệt của cơ sở dữ liệu quá trình thời gian thực",
        "Tài liệu hóa và bảo mật dữ liệu",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Diana C. Bouchard</b> (Varanal Data Analysis) cung cấp dịch "
               "vụ phân tích dữ liệu thống kê theo hình thức tư vấn, cũng như "
               "viết, biên tập và dịch các tài liệu khoa học và kỹ thuật. Bà "
               "có bằng Thạc sĩ Khoa học (Khoa học Máy tính) từ Đại học McGill "
               "ở Montreal và đã làm việc 26 năm với tư cách nhà khoa học "
               "trong Nhóm Điều khiển Quá trình tại Viện Nghiên cứu Giấy và "
               "Bột giấy Canada (Paprican). Các hoạt động của bà tại Paprican "
               "gồm mô hình hóa và mô phỏng các nhà máy bột giấy kraft và "
               "giấy báo, phát triển hệ chuyên gia và phân tích dữ liệu "
               "thống kê đa biến. Trong khuôn khổ Ghế Nghiên cứu Tích hợp "
               "Quá trình tại Ecole Polytechnique, bà đã giảng dạy về mô phỏng "
               "trạng thái tĩnh và động và phân tích dữ liệu đa biến."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("28 — " + TITLE_EN)]
    b.append(h3("Topic 28 — Data Management"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Data Relationships, Storage and Retrieval, Quality Issues",
        "Database Structure, Types, Operation, Software and Maintenance",
        "Basics of Database Design",
        "Queries and Reports",
        "Special Requirements of Real-Time Process Databases",
        "Data Documentation and Security",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Diana C. Bouchard</b> (Varanal Data Analysis) offers "
               "statistical data analysis services on a consulting basis, as "
               "well as scientific and technical writing, editing and "
               "translation. She holds an M.Sc. (Computer Science) degree "
               "from McGill University in Montreal and worked for 26 years "
               "as a scientist in the Process Control Group at the Pulp and "
               "Paper Research Institute of Canada (Paprican). Her "
               "activities at Paprican included modeling and simulation of "
               "kraft and newsprint mills, expert system development, and "
               "multivariate statistical data analysis. In the context of "
               "the Process Integration Chair at Ecole Polytechnique, she "
               "has lectured on steady state and dynamic simulation and "
               "multivariate data analysis."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
