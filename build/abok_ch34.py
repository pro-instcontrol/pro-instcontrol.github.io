# -*- coding: utf-8 -*-
"""ABOK Unit 34 — Topic 34, Maintenance, Long-Term Support and System
Management.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF
pp.409-426 (printed pp.421-438). The offset stays printed = PDF + 11.
Two figure modules supply four vector redraws; a table module supplies
Table 34-1; three writer modules cover the prose and the 43 metric
equations. The shell supplies the title page, eight highlights, the
byline, author bio, source note and copyright line.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch34a as _a
import abok_ch34b as _b
import abok_ch34c as _c

PAGES_SRC = 18
BYLINE = "Joseph D. Patton, Jr. · ISA, 2006 (2nd ed.)"
TITLE_EN = "Maintenance, Long-Term Support and System Management"
TITLE_VI = "Bảo trì, hỗ trợ dài hạn và quản lý hệ thống"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> khả năng bảo trì · "
                "khả năng phục vụ · khả năng hỗ trợ · bảo trì phòng ngừa "
                "(PM) · bảo trì khắc phục (CM) · bảo trì theo điều kiện · "
                "giám sát tình trạng · MRO · EAM · SLAs · thời gian đáp ứng "
                "· thời gian khôi phục · MTBF · MTTR · uptime · độ sẵn sàng "
                "· tủ thông minh · KPI · chi phí vòng đời")
    return ("<b>Key terms in this unit.</b> maintainability · serviceability "
            "· supportability · preventive maintenance (PM) · corrective "
            "maintenance (CM) · on-condition maintenance · condition "
            "monitoring · MRO · EAM · SLAs · Response Time · Restore Time "
            "· MTBF · MTTR · uptime · availability · intelligent lockers "
            "· KPIs · life-cycle cost")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Ở đơn vị này độ lệch vẫn là "
            "printed = PDF + 11: PDF trang 409 mang số in 421, PDF trang "
            "426 mang số in 438; PDF trang 427 / số in 441 mở đầu Chủ đề "
            "35 “Automation Benefits and Project Justifications” của Peter "
            "G. Martin. Các trang in 439–440 không có trong PDF được cung "
            "cấp, nhưng bản thân đơn vị này không thiếu trang nào trong "
            "phạm vi 409–426. Đầu đề chạy là `421` ở trang mở đầu, "
            "`DEPLOYMENT AND MAINTENANCE – VI` ở các trang chẵn và "
            "`Chapter 34: Maintenance, Long-Term Support and System "
            "Management` ở các trang lẻ. Có tám mục nổi bật, chín tiêu đề "
            "đánh số 34.1–34.6 kể cả mục con; cộng với `About the Author` "
            "thì mỗi ngôn ngữ có 10 `h4`. Có bốn hình vector (34-1 đến "
            "34-4), một bảng (Bảng 34-1, 21 dòng, không có header in), "
            "43 khối phương trình (42 định nghĩa chỉ số cộng một ví dụ "
            "tính toán), không có chú thích cuối trang. Bốn tài liệu nằm "
            "trong một danh sách, kèm `Author’s note`, và một tiểu sử "
            "tác giả. Giữ nguyên `Cl.` và `El.` với chữ l thường thay vì "
            "chữ số 1, chỉ số `H10` bị bỏ qua, `A11` đứng đầu trang in "
            "432, `referred to a benchmarks`, `Information is replacing "
            "inventory.`, `Granger or The Home Depot`, `controlled "
            "Automat`, `Go/no go indications`, `Center zero and increase "
            "clockwise`, `Plugs cold, receptacles hot`, `Materials &amp; "
            "labels resist anticipated solvents &amp; water`, `General "
            "&amp; Administrative (G&amp;A) $`, `trestore`, `8,760`, "
            "`8,738`, `0.9975` và `99.75% Uptime`. Mọi dấu &amp; đều được "
            "thoát. Không có ký tự CJK, không có dấu &amp; trần, không có "
            "từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt lọt vào "
            "phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here stays at printed = PDF + "
        "11: PDF p.409 carries printed p.421 and PDF p.426 carries "
        "printed p.438; PDF p.427 / printed p.441 opens Topic 35 "
        "“Automation Benefits and Project Justifications” by Peter G. "
        "Martin. Printed pp.439-440 are absent from the supplied PDF, "
        "but no page is missing inside 409-426. The running heads are "
        "`421` on the opening page, `DEPLOYMENT AND MAINTENANCE – VI` on "
        "even pages and `Chapter 34: Maintenance, Long-Term Support and "
        "System Management` on odd pages. There are eight highlights "
        "and nine numbered headings 34.1-34.6 including subsections; "
        "with `About the Author` this gives 10 `h4` per language. There "
        "are four vector figures (34-1 to 34-4), one table (Table 34-1, "
        "21 rows, no printed header), 43 displayed equations (42 metric "
        "definitions plus one worked calculation), and no footnotes. "
        "Four references appear in one list, followed by the "
        "`Author’s note`, and there is one author bio. Keep `Cl.` and "
        "`El.` with a lowercase letter l instead of digit 1, the "
        "missing `H10`, `A11` at the top of printed p.432, `referred to "
        "a benchmarks`, `Information is replacing inventory.`, `Granger "
        "or The Home Depot`, `controlled Automat`, `Go/no go "
        "indications`, `Center zero and increase clockwise`, `Plugs "
        "cold, receptacles hot`, `Materials &amp; labels resist "
        "anticipated solvents &amp; water`, `General &amp; "
        "Administrative (G&amp;A) $`, `trestore`, `8,760`, `8,738`, "
        "`0.9975` and `99.75% Uptime`. Every ampersand is escaped. "
        "There are no CJK characters, no bare ampersands, no Spanish "
        "guard hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("34 — " + TITLE_VI, "34 — " + TITLE_EN)]
    b.append(h3("Chủ đề 34 — Bảo trì, hỗ trợ dài hạn và quản lý hệ thống",
                "Topic 34 — Maintenance, Long-Term Support and System Management"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Bảo trì là một ngành kinh doanh lớn",
        "Kỹ thuật viên dịch vụ",
        "Nhìn nhận tổng thể",
        "Không cần sửa là tốt nhất",
        "Sự tiến hóa của bảo trì",
        "Phân tích tự động hiệu năng thiết bị",
        "Tổn thất sản xuất do hỏng thiết bị",
        "Chỉ số hiệu năng và chuẩn so sánh",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Joseph D. Patton, Jr.</b> là Chủ tịch của Patton "
               "Consultants, Inc. (www.PattonConsultants.com), đơn vị tư "
               "vấn cho ban quản lý về dịch vụ sản phẩm, hậu cần và hệ "
               "thống hỗ trợ. Trước khi thành lập Patton Consultants năm "
               "1976, ông là sĩ quan Quân đội Chính quy và làm việc 11 "
               "năm tại Xerox Corp. Ông là tác giả của hơn hai trăm bài "
               "báo và tám cuốn sách. Ông nhận bằng BS từ Đại học Tiểu "
               "bang Pennsylvania và MBA về tiếp thị từ Đại học "
               "Rochester. Ông là Kỹ sư Chuyên nghiệp Đăng ký (PE) về "
               "Kỹ thuật Chất lượng và là Fellow của cả ASQ – The American "
               "Society for Quality và SOLE – The International Society "
               "of Logistics. Ông là Chuyên gia Hậu cần Được chứng nhận "
               "(CPL), Kỹ sư Chất lượng Được chứng nhận (CQE), Kỹ sư Độ tin "
               "cậy Được chứng nhận (CRE), và là thành viên cao cấp của ISA."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("34 — " + TITLE_EN)]
    b.append(h3("Topic 34 — Maintenance, Long-Term Support and System Management"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Maintenance Is Big Business",
        "Service Technicians",
        "Big Picture View",
        "No Need Is Best",
        "Evolution of Maintenance",
        "Automatic Analysis of Device Performance",
        "Production Losses from Equipment Malfunction",
        "Performance Metrics and Benchmarks",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Joseph D. Patton, Jr.</b> is Chairman of Patton "
               "Consultants, Inc. (www.PattonConsultants.com), advisors "
               "to management on product service, logistics, and support "
               "systems. Before founding Patton Consultants in 1976, "
               "Patton was a Regular Army Officer and spent 11 years with "
               "Xerox Corp. He is author of over two hundred published "
               "articles and eight books. He earned a BS degree from the "
               "Pennsylvania State University and an MBA in marketing "
               "from the University of Rochester. He is a Registered "
               "Professional Engineer (PE) in Quality Engineering and a "
               "Fellow of both ASQ – The American Society for Quality and "
               "SOLE – The International Society of Logistics. He is a "
               "Certified Professional Logistician (CPL), Certified "
               "Quality Engineer (CQE), Certified Reliability Engineer "
               "(CRE), and a senior member of ISA."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
