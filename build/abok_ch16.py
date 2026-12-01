# -*- coding: utf-8 -*-
"""ABOK Unit 16 — Topic 16, Environmental Monitoring.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 209-217
(printed pp. 207-215). Five figures, one unnumbered equation, eight references
and the singular author bio are reproduced in EN and VI. No tables.
"""
from abok_common import h2, h3, h4, p, ul, note, refs
import abok_ch16a as _a
import abok_ch16b as _b

PAGES_SRC = 9
BYLINE = "Joe Bingham · ISA, 2006 (2nd ed.)"
TITLE_EN = "Environmental monitoring"
TITLE_VI = "Giám sát môi trường"

REFERENCES = [
    "www.EPA.gov (Environmental Protection Agency)",
    "Code of Federal Regulations 40 Part 60 (appendices)",
    "Code of Federal Regulations 40 Part 72 to 80",
    "www.AMETSOC.org (American Meteorological Society)",
    "www.bei-reno.com (Baldwin)",
    "www.Horiba.com (Horiba Instruments)",
    "www.apec-vc.or.jp (Environmental Technology Exchange)",
    "www.SCEC.com (Southern California Environmental Company)",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> giám sát môi trường · "
                "Continuous Emission Monitoring System (CEMS) · EPA · CFR · "
                "APCD · đầu dò ống khói · đường dẫn mẫu gia nhiệt · hệ thống "
                "điều hòa mẫu · hiệu chuẩn bias · DAS/RTU · HMI · máy ghi biểu "
                "đồ · RFP · Relative Accuracy Test Audit (RATA) · Bias "
                "Adjustment Factor (BAF) · QA/QC")
    return ("<b>Key terms in this unit.</b> environmental monitoring · "
            "Continuous Emission Monitoring System (CEMS) · EPA · CFR · APCD · "
            "stack probe · heated sample line · sample conditioning system · "
            "bias calibration · DAS/RTU · HMI · chart recorder · RFP · Relative "
            "Accuracy Test Audit (RATA) · Bias Adjustment Factor (BAF) · QA/QC")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch vẫn là −3: PDF trang 209 mang "
            "số in 207, các trang in 207–215 liền nhau, và PDF trang 218 mở đầu Chủ "
            "đề 17 “Building Automation”. Đầu đề chạy là `ADVANCED CONTROL TOPICS – "
            "III` ở trang chẵn và `Chapter 16: Environmental Monitoring` ở trang "
            "lẻ. Phần Điểm nổi bật của chủ đề có đúng 16 mục, trong đó Stack Probes, "
            "Sample Lines, Sample Conditioning Systems, Analyzers và Calibrations "
            "được thụt đầu dòng dưới Extractive CEMS hardware; bản dịch gộp danh "
            "sách thành một cấp nhưng giữ nguyên thứ tự. Có 16 tiêu đề đánh số "
            "16.1–16.14, bốn tiêu đề 16.4.1–16.4.4 và năm tiêu đề 16.4.4.1, "
            "16.4.4.2, 16.4.4.3, 16.4.4.4, 16.4.4.6 — nguyên bản không có "
            "16.4.4.5; giữ nguyên lỗ hổng đánh số này. Tên các mục nổi bật không "
            "khớp hoàn toàn với tên chương: `Writing a Request for Proposal` / "
            "16.9 `Writing a Request for Proposals`, `Writing a Contract` / 16.10 "
            "`Writing Contracts`, `Testing/Certification` / 16.11 "
            "`Testing/Certifications` và `Maintenance, QA/QC` / 16.12 "
            "`Maintenance, Quality Assurance/Quality Control`. Tiêu đề 16.8 in "
            "`System Design &amp; Integration`. Giữ nguyên `its affects` ở 16.3, "
            "dấu gạch ngang hỗn hợp trong danh sách ngành, `Nox/SO2/CO/ or CO2`, "
            "`NO/NOx/ NH3 (as CO2)`, `APCD's`, `HMI’s`, `measurement call` "
            "(không phải `cell`), `fuel temperature, fuel temperature` ở 16.6, "
            "`monitoring a boilers Carbon Monoxide (CO)` ở 16.8, `from you RFP` "
            "ở 16.10 và `than the parameter fails the bias test` ở 16.11. "
            "Phương trình BAF in dạng `BAF = 1 + |d| / |CEM|` với dấu gạch chéo "
            "xiên và không có số phương trình; bản dịch giữ nguyên. Chú thích "
            "16-3 in `Figure16-3:` thiếu dấu cách sau `Figure`; trang web dùng "
            "dấu chấm giữa nên ghi chú tại đây. Ba hình 16-2, 16-4 và 16-5 là ảnh "
            "chụp không có nhãn gọi; bản vẽ vector không thêm nhãn. Giữ nguyên "
            "cách viết hoa của các địa chỉ trong tài liệu tham khảo: "
            "`www.EPA.gov`, `www.AMETSOC.org`, `www.bei-reno.com`, "
            "`www.Horiba.com`, `www.apec-vc.or.jp` và `www.SCEC.com`. Tiểu sử "
            "giữ `The founder and president of AES Automation, Bingham holds...` "
            "và `ISA Certified Automation Professional Program (CAP)`. Mọi dấu "
            "&amp; trong HTML đều được thoát. Không có ký tự CJK, không có từ cấm "
            "tiếng Tây Ban Nha và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is unchanged at −3: PDF p.209 carries "
        "printed p.207, printed pp.207–215 are continuous, and PDF p.218 begins "
        "Topic 17 “Building Automation”. The running heads are `ADVANCED CONTROL "
        "TOPICS – III` on even pages and `Chapter 16: Environmental Monitoring` "
        "on odd pages. The Topic Highlights contain exactly 16 items; Stack "
        "Probes, Sample Lines, Sample Conditioning Systems, Analyzers and "
        "Calibrations are indented under Extractive CEMS hardware in print, "
        "while this reader keeps a flat list in the same order. There are 16 "
        "numbered headings 16.1–16.14, four 16.4.1–16.4.4 headings and five "
        "16.4.4.1, 16.4.4.2, 16.4.4.3, 16.4.4.4, 16.4.4.6 headings — there is "
        "no 16.4.4.5 in print and the gap is retained. Highlight names do not "
        "match the chapter headings exactly: `Writing a Request for Proposal` / "
        "16.9 `Writing a Request for Proposals`, `Writing a Contract` / 16.10 "
        "`Writing Contracts`, `Testing/Certification` / 16.11 "
        "`Testing/Certifications` and `Maintenance, QA/QC` / 16.12 "
        "`Maintenance, Quality Assurance/Quality Control`. The 16.8 heading "
        "prints `System Design &amp; Integration`. Keep `its affects` in 16.3, "
        "the mixed dashes in the industry list, `Nox/SO2/CO/ or CO2`, "
        "`NO/NOx/ NH3 (as CO2)`, `APCD's`, `HMI’s`, `measurement call` (not "
        "`cell`), the duplicated `fuel temperature, fuel temperature` in 16.6, "
        "`monitoring a boilers Carbon Monoxide (CO)` in 16.8, `from you RFP` in "
        "16.10 and `than the parameter fails the bias test` in 16.11. The BAF "
        "equation prints as `BAF = 1 + |d| / |CEM|` with an oblique slash and no "
        "equation number; the translation keeps it that way. Figure 16-3 is "
        "captioned `Figure16-3:` in print, missing the space after `Figure`; the "
        "site uses a middle dot, so the quirk is recorded here. Figures 16-2, "
        "16-4 and 16-5 are printed photographs with no callout labels, and the "
        "vector redraws add none. The reference URLs keep their mixed casing: "
        "`www.EPA.gov`, `www.AMETSOC.org`, `www.bei-reno.com`, "
        "`www.Horiba.com`, `www.apec-vc.or.jp` and `www.SCEC.com`. The bio "
        "keeps `The founder and president of AES Automation, Bingham holds...` "
        "and `ISA Certified Automation Professional Program (CAP)`. Every "
        "literal ampersand is escaped as `&amp;`. There are no CJK characters, "
        "no Spanish guard hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("16 — " + TITLE_VI, "16 — " + TITLE_EN)]
    b.append(h3("Chủ đề 16 — Giám sát môi trường",
                "Topic 16 — Environmental Monitoring"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Giới thiệu",
        "Nguồn gốc",
        "Các công ty bị ảnh hưởng",
        "Phần cứng CEMS dạng chiết xuất",
        "Đầu dò ống khói",
        "Đường dẫn mẫu",
        "Hệ thống điều hòa mẫu",
        "Máy phân tích",
        "Hiệu chuẩn",
        "Hệ thống DAS/RTU",
        "Máy ghi biểu đồ",
        "Thiết kế và tích hợp hệ thống",
        "Viết Yêu cầu Đề xuất",
        "Viết hợp đồng",
        "Thử nghiệm/Chứng nhận",
        "Bảo trì, Đảm bảo chất lượng/Kiểm soát chất lượng",
    ]))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("16.14 Tài liệu tham khảo", "16.14 References"))
    b.append(refs(REFERENCES))
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Joe Bingham đã chịu trách nhiệm lắp đặt, quản lý và thay thế "
               "nhiều hệ thống CEMS và DAS/RTU cho một số công ty trong danh "
               "sách Fortune 500. The founder and president of AES Automation, "
               "Bingham holds a patent for DAS/RTU systems — người sáng lập "
               "và chủ tịch của AES Automation, Bingham nắm giữ bằng sáng chế "
               "cho các hệ thống DAS/RTU. Ông là thành viên cao cấp của ISA, "
               "từng phục vụ trong Ban Điều hành ISA và giữ chức Phó Chủ tịch "
               "Khu vực 11. Ông cũng đóng vai trò quan trọng trong việc phát "
               "triển ISA Certified Automation Professional Program (CAP) — "
               "Chương trình Chuyên gia Tự động hóa Được chứng nhận của ISA."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("16 — " + TITLE_EN)]
    b.append(h3("Topic 16 — Environmental Monitoring"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Introduction",
        "Origins",
        "Affected Companies",
        "Extractive CEMS hardware",
        "Stack Probes",
        "Sample Lines",
        "Sample Conditioning Systems",
        "Analyzers",
        "Calibrations",
        "DAS/RTU Systems",
        "Chart Recorders",
        "System Design and Integration",
        "Writing a Request for Proposal",
        "Writing a Contract",
        "Testing/Certification",
        "Maintenance, QA/QC",
    ]))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("16.14 References", "16.14 References"))
    b.append(refs(REFERENCES))
    b.append(h4("About the Author", "About the Author"))
    b.append(p("Joe Bingham has been responsible for the installation, "
               "management, and replacement of many CEMS and DAS/RTU systems "
               "for several Fortune 500 companies. The founder and president "
               "of AES Automation, Bingham holds a patent for DAS/RTU systems. "
               "He is a senior member of ISA, having served on the ISA "
               "Executive Board and as Vice President for District 11. He has "
               "also been instrumental in the development of the ISA Certified "
               "Automation Professional Program (CAP)."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
