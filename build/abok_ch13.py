# -*- coding: utf-8 -*-
"""ABOK Unit 13 — Topic 13, Advanced Process Control.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 178-193
(printed pp. 175-190). Eleven figures, thirteen numbered equations, no tables,
four references and the singular author bio are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, note, refs
import abok_ch13a as _a
import abok_ch13b as _b

PAGES_SRC = 16
BYLINE = "Gregory K. McMillan · ISA, 2006 (2nd ed.)"
TITLE_EN = "Advanced process control"
TITLE_VI = "Điều khiển tiến trình nâng cao"

REFERENCES = [
    "McMillan, Gregory K., Terrance L. Blevins, and Willy K. Wojsznis. "
    "“Advanced Control Smorgasbord.” Control, Vol. 17 No. 5 (May 2004), "
    "pp. 41 – 48.",
    "Blevins, Terrence, Gregory K. McMillan, Willy K. Wojsznis and Michael "
    "Brown. Advanced Control Unleashed – Plant Performance Management for "
    "Optimum Benefits. ISA, 2003.",
    "McMillan, Gregory K., Mark S. Sowell, and Peter W. Wojsznis. "
    "“The Next Generation Adaptive Control Takes a Leap Forward.” "
    "Chemical Processing, Vol. 67. No. 9 (September 2004).",
    "Kane, Les A. (editor). Advanced Process Control and Information Systems "
    "for the Process Industries. Gulf Publishing, 1999.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> điều khiển tiến trình nâng cao · "
                "logic mờ · điều khiển thích nghi · MPC · RTO · bộ ước lượng · "
                "hàm thuộc · fuzzification · defuzzification · center of gravity · "
                "minimum · maximum · PRBS · condition number")
    return ("<b>Key terms in this unit.</b> advanced process control · fuzzy logic · "
            "adaptive control · MPC · RTO · estimator · membership function · "
            "fuzzification · defuzzification · center of gravity · minimum · "
            "maximum · PRBS · condition number")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Sau hai trang in 163–164 bị thiếu, độ lệch "
            "thay đổi: PDF trang 178 mang số in 175, và PDF trang 194 / trang in 191 mở "
            "đầu Chủ đề 14 “Control of Batch Processes”. Đầu đề chạy là "
            "`ADVANCED CONTROL TOPICS – III` ở trang chẵn và `Chapter 13: Advanced "
            "Process Control` ở trang lẻ. Phương trình (13-2) in `CV_E` và `SD_E`, trong "
            "khi văn bản dùng `DS_E`; dấu `*` là phép nhân và các hàm `minimum` / "
            "`maximum` được viết trọn chữ. Giữ nguyên các bước tính số sau mỗi phương "
            "trình, gồm `0.1`, `0.9`, `0.4`, `0.6`, `0.6`, `0.4`, `0.1` và "
            "`0.45 * S_ΔMV`. Ma trận ở (13-11), (13-12) và (13-13) giữ nguyên từng hệ "
            "số; văn bản nêu định thức gần bằng không, hệ “stiff”, định thức `0.9` và "
            "số điều kiện trên `10,000`. Chú thích hình in với dấu hai chấm và không "
            "có dấu chấm cuối; bản dịch dùng dấu chấm giữa. Giữ nguyên `Vol. 17 No. 5` "
            "không dấu phẩy, `pp. 41 – 48`, `Vol. 67. No. 9` có dấu chấm sau 67, "
            "cách viết `Terrance` ở tài liệu 1 và `Terrence` ở tài liệu 2, cùng với "
            "`B.S.` / `M.S.` có dấu chấm trong tiểu sử (khác với `BS` / `MS` ở Chủ đề "
            "12). Các ký tự lạ trong lớp văn bản trích xuất (`'` thay cho `Δ`, ký tự "
            "điều khiển thay cho dấu trừ) là lỗi OCR; bản dịch dùng ký hiệu của trang in."
        )
    return (
        "<b>Source quirks.</b> After the missing printed pp.163–164 the offset changes: "
        "PDF p.178 carries printed p.175, and PDF p.194 / printed p.191 begins Topic 14 "
        "“Control of Batch Processes”. The running heads are `ADVANCED CONTROL TOPICS – "
        "III` on even pages and `Chapter 13: Advanced Process Control` on odd pages. "
        "Equation (13-2) prints `CV_E` and `SD_E`, while the prose uses `DS_E`; `*` is "
        "the multiplication sign and `minimum` / `maximum` are spelled out. Keep every "
        "worked substitution (0.1, 0.9, 0.4, 0.6, 0.6, 0.4, 0.1 and 0.45 * S_ΔMV). The "
        "matrices in (13-11), (13-12) and (13-13) retain their exact entries; the prose "
        "notes a nearly zero determinant, a “stiff” system, determinant 0.9 and a "
        "condition number above 10,000. Figure captions are printed with a colon and no "
        "final full stop; this reader uses a middle-dot separator. Reference 1 keeps "
        "`Vol. 17 No. 5` without a comma and `pp. 41 – 48`; reference 3 prints "
        "`Vol. 67. No. 9`; `Terrance` in reference 1 and `Terrence` in reference 2 are "
        "not harmonized; the bio uses `B.S.` / `M.S.` with periods, unlike the `BS` / "
        "`MS` of Topic 12. Strange glyphs in the extracted text (`'` for `Δ`, control "
        "characters for minus signs) are OCR artefacts; the printed symbols are "
        "reproduced here."
    )


def body_vi():
    b = [h2("13 — " + TITLE_VI, "13 — " + TITLE_EN)]
    b.append(h3("Chủ đề 13 — Điều khiển tiến trình nâng cao",
                "Topic 13 — Advanced Process Control"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(refs(REFERENCES))
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Gregory K. McMillan là cựu Senior Fellow của Solutia Inc. và là Fellow "
               "của ISA. McMillan nhận giải ISA “Kermit Fischer Environmental” cho "
               "điều khiển pH năm 1991 và giải “Engineer of the Year” của tạp chí "
               "Control cho ngành công nghiệp chế biến năm 1994. Greg được đưa vào "
               "“Process Automation Hall of Fame” của tạp chí Control năm 2001 và được "
               "vinh danh là một trong những người đổi mới có ảnh hưởng nhất của tạp "
               "chí InTech năm 2003. Ông nhận bằng B.S. từ Kansas University năm 1969 "
               "chuyên ngành Vật lý Kỹ thuật và bằng M.S. từ University of Missouri – "
               "Rolla năm 1976 chuyên ngành Kỹ thuật Điện (Lý thuyết điều khiển)."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("13 — " + TITLE_EN)]
    b.append(h3("Topic 13 — Advanced Process Control"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(refs(REFERENCES))
    b.append(h4("About the Author", "About the Author"))
    b.append(p("Gregory K. McMillan is a retired Senior Fellow from Solutia Inc. and an "
               "ISA Fellow. McMillan received the ISA “Kermit Fischer Environmental” "
               "Award for pH control in 1991 and Control magazine’s “Engineer of the "
               "Year” award for the process industry in 1994. Greg was inducted into "
               "Control magazine’s “Process Automation Hall of Fame” in 2001 and "
               "honored as one of InTech magazine’s most influential innovators in "
               "2003. He received a B.S. from Kansas University in 1969 in Engineering "
               "Physics and an M.S. from University of Missouri – Rolla in 1976 in "
               "Electrical Engineering (Control Theory)."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
