# -*- coding: utf-8 -*-
"""ABOK Unit 32 — Topic 32, Checkout, System Testing, and Startup.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.386-397
(printed pp.397-408). The offset stays printed = PDF + 11. The integration
shell supplies the topic page, six highlights, the byline, modules A and B,
the author bio, the source note and the copyright line. Module A owns
Figure 32-1 and Table 32-1; module B owns the six-item reference list.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch32a as _a
import abok_ch32b as _b

PAGES_SRC = 12
BYLINE = "Michael Cable · ISA, 2006 (2nd ed.)"
TITLE_EN = "Checkout, System Testing, and Startup"
TITLE_VI = "Kiểm tra, thử nghiệm hệ thống và chạy thử"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> kiểm định dụng cụ · "
                "kiểm tra tiếp nhận (RV) · kiểm tra lắp đặt (IV) · kiểm tra "
                "vòng · hiệu chuẩn · thử nghiệm phần mềm · thử nghiệm cấp "
                "hệ thống · thử nghiệm chấp nhận tại nhà máy (FAT) · thử "
                "nghiệm chấp nhận tại hiện trường (SAT) · thử nghiệm ướt · "
                "chỉnh vòng · sơ đồ đường ống và dụng cụ (P&amp;ID) · "
                "danh sách công việc tồn · CMMS · OSHA · an toàn điện · "
                "hệ thống áp lực · nhiệt độ cực đoan")
    return ("<b>Key terms in this unit.</b> instrumentation commissioning · "
            "receipt verification (RV) · installation verification (IV) · "
            "loop check · calibration · software testing · system level "
            "testing · Factory Acceptance Testing (FAT) · Site Acceptance "
            "Testing (SAT) · wet testing · loop tuning · piping and "
            "instrumentation drawing (P&amp;ID) · punchlist · CMMS · OSHA · "
            "electrical safety · pressurized systems · extreme temperature")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở đơn vị này độ lệch vẫn là "
            "printed = PDF + 11: PDF trang 386 mang số in 397, PDF trang "
            "397 mang số in 408; PDF trang 398 / số in 409 mở đầu Chủ đề 33 "
            "“Troubleshooting” của William L. Mostia, Jr. Không có trang nào "
            "bị thiếu trong phạm vi 386–397. Đầu đề chạy là `397` ở trang mở "
            "đầu, `DEPLOYMENT AND MAINTENANCE – VI` ở các trang chẵn và "
            "`Chapter 32: Checkout, System Testing, and Startup` ở các trang "
            "lẻ. Có sáu mục nổi bật, 17 tiêu đề đánh số 32.1–32.8 kể cả mục "
            "con; cộng với `About the Author` thì mỗi ngôn ngữ có 18 `h4`. "
            "Có một hình (Hình 32-1), một bảng (Bảng 32-1) trải trên hai "
            "trang in, không có phương trình và không có chú thích cuối "
            "trang. Sáu tài liệu nằm trong một danh sách; một tiểu sử tác "
            "giả. Giữ nguyên các lỗi và cách viết của nguyên bản: "
            "`should be testing using simulations`, `such a fingerprint`, "
            "`the loops components are communicating`, `The most efficient "
            "use of resources for is to verify`, mục `•P&amp;IDs` không có "
            "dấu cách sau dấu đầu dòng, `Taken adequate precautions`, `breech "
            "system integrity`, `Calibration procedure exist?`, "
            "`topics 32-1 and 32-2`, và `A Technicians Guide` ở tài liệu 5 "
            "khác với `A Technician Guide` ở tài liệu 1 và trong tiểu sử. "
            "Giữ `0-100°C`, `4-20 mA`, `0-150°C`, `40ºC`, `80ºC`, `0 psig`, "
            "`30 volts`, `Level 3`, `Level 4`, `MES`, `ERP`, `OSHA`, `CMMS`, "
            "`PSE-1010`, `N/A (unless alarmed)`, dấu `B, F` và chữ `valve` "
            "viết thường trong `Compressed Air Relief valve`. Mọi dấu &amp; "
            "đều được thoát, kể cả `P&amp;ID` trong thân bài. Không có ký tự "
            "CJK, không có dấu &amp; trần, không có từ cấm tiếng Tây Ban Nha "
            "và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here stays at printed = PDF + 11: "
        "PDF p.386 carries printed p.397 and PDF p.397 carries printed "
        "p.408; PDF p.398 / printed p.409 opens Topic 33 “Troubleshooting” "
        "by William L. Mostia, Jr. No page is missing inside 386-397. The "
        "running heads are `397` on the opening page, `DEPLOYMENT AND "
        "MAINTENANCE – VI` on even pages and `Chapter 32: Checkout, System "
        "Testing, and Startup` on odd pages. There are six highlights and "
        "17 numbered headings 32.1-32.8 including subsections; with `About "
        "the Author` this gives 18 `h4` per language. There is one figure "
        "(Figure 32-1), one table (Table 32-1) spread across two printed "
        "pages, no equations and no footnotes; six references appear in one "
        "list and there is one author bio. Keep the printed "
        "`should be testing using simulations`, `such a fingerprint`, "
        "`the loops components are communicating`, `The most efficient use "
        "of resources for is to verify`, the bullet `•P&amp;IDs` with no "
        "space after the bullet, `Taken adequate precautions`, `breech "
        "system integrity`, `Calibration procedure exist?`, "
        "`topics 32-1 and 32-2`, and `A Technicians Guide` in reference 5 "
        "against `A Technician Guide` in reference 1 and in the bio. Keep "
        "`0-100°C`, `4-20 mA`, `0-150°C`, `40ºC`, `80ºC`, `0 psig`, "
        "`30 volts`, `Level 3`, `Level 4`, `MES`, `ERP`, `OSHA`, `CMMS`, "
        "`PSE-1010`, `N/A (unless alarmed)`, the `B, F` spacing and the "
        "lowercase `valve` in `Compressed Air Relief valve`. Every ampersand "
        "is escaped, including `P&amp;ID` in the prose. There are no CJK "
        "characters, no bare ampersands, no Spanish guard hits and no "
        "Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("32 — " + TITLE_VI, "32 — " + TITLE_EN)]
    b.append(h3("Chủ đề 32 — Kiểm tra, thử nghiệm hệ thống và chạy thử",
                "Topic 32 — Checkout, System Testing, and Startup"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Kiểm định dụng cụ",
        "Thử nghiệm phần mềm",
        "Thử nghiệm cấp hệ thống",
        "Thử nghiệm chấp nhận tại nhà máy (FAT)",
        "Thử nghiệm chấp nhận tại hiện trường (SAT)",
        "Lưu ý về an toàn",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Mike Cable</b> là Kỹ thuật viên Hệ thống Điều khiển được "
               "chứng nhận Cấp 3 và là tác giả cuốn <i>Calibration: A "
               "Technicians Guide</i> của ISA. Mike bắt đầu sự nghiệp với "
               "tư cách Kỹ thuật viên Điện tử trong Chương trình Năng lượng "
               "Hạt nhân của Hải quân, từng giữ vai trò Người vận hành Lò "
               "phản ứng và Giám sát Ca trực trên tàu ngầm USS Los Angeles. "
               "Sau khi rời quân ngũ, Mike làm nhà thầu xác nhận trong 11 "
               "năm, nổi bật với nhiệm vụ quản lý các dự án xác nhận dụng cụ "
               "cho Eli Lilly Corporate Process Automation. Hiện ông là "
               "Quản lý Xác nhận tại Argos Therapeutics, Durham, Bắc Carolina."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("32 — " + TITLE_EN)]
    b.append(h3("Topic 32 — Checkout, System Testing, and Startup"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Instrumentation Commissioning",
        "Software Testing",
        "System Level Testing",
        "Factory Acceptance Testing (FAT)",
        "Site Acceptance Testing (SAT)",
        "Safety Considerations",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Mike Cable</b> is a Level 3 Certified Control System "
               "Technician and author of ISA’s Calibration: A Technicians "
               "Guide. Mike started his career as an Electronics Technician "
               "in the Navy Nuclear Power Program, serving as a Reactor "
               "Operator and Engineering Watch Supervisor aboard the USS "
               "Los Angeles submarine. After the military, Mike spent 11 "
               "years as a validation contractor, highlighted by an "
               "assignment managing instrument qualification projects for "
               "Eli Lilly Corporate Process Automation. He is currently the "
               "Validation Manager at Argos Therapeutics in Durham, N.C."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
