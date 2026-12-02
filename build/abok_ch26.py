# -*- coding: utf-8 -*-
"""ABOK Unit 26 — Topic 26, System and Network Security.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.334-343
(printed pp.341-350). Twenty-seven numbered sections, six footnotes, two
references and the author bio are reproduced in EN and VI. No figures or
tables occur in this unit.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch26a as _a
import abok_ch26b as _b

PAGES_SRC = 10
BYLINE = "Robert C. Webb · ISA, 2006 (2nd ed.)"
TITLE_EN = "System and Network Security"
TITLE_VI = "An ninh hệ thống và mạng"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> an ninh hệ thống và mạng · an ninh "
                "vận hành · hệ thống tự động hóa · DCS · PLC · SCADA · BPCS · SIS · "
                "IED · chương trình an ninh · mắt xích yếu nhất · mục tiêu rủi ro · "
                "đánh giá rủi ro · phân tích khoảng cách · biện pháp đối phó · "
                "xác thực · ủy quyền · kiểm soát truy cập · tường lửa · VLAN · VPN · "
                "mã hóa · xác thực dữ liệu · phát hiện xâm nhập · nhật ký · kiểm toán "
                "· phòng thủ nhiều lớp · kỹ thuật lừa đảo · ISA SP99")
    return ("<b>Key terms in this unit.</b> system and network security · "
            "operational security · automation systems · DCS · PLC · SCADA · BPCS · "
            "SIS · IED · security program · weakest link · risk goals · risk "
            "assessment · gap analysis · countermeasures · authentication · "
            "authorization · access control · firewall · VLAN · VPN · encryption · "
            "data validation · intrusion detection · logging · audit · defense in "
            "depth · social engineering · ISA SP99")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này vẫn là printed = PDF + 7: "
            "PDF trang 334 mang số in 341, PDF trang 343 mang số in 350; không có trang "
            "nào bị thiếu trong phạm vi, và PDF trang 344 / số in 351 mở đầu Chủ đề 27 "
            "“Operator Interface”. Đầu đề chạy là `INTEGRATION AND SOFTWARE – V` ở "
            "trang chẵn và `Chapter 26: System and Network Security` ở trang lẻ; trang "
            "mở đầu không có đầu đề chạy. Mục lục in chỉ có sáu mục chính, nhưng thân "
            "bài có 27 tiêu đề đánh số; cộng với `About the Author` là 28 `h4` mỗi ngôn "
            "ngữ. Có đúng bốn mục nổi bật, sáu chú thích cuối trang đánh số 1–6, hai "
            "tài liệu trong một danh sách và một tiểu sử tác giả. Đơn vị này **không có "
            "hình, không có bảng và không có phương trình**. Dấu &amp; duy nhất nằm ở "
            "tiêu đề 26.2.8 `Finalize &amp; Implement Operational Security Measures` "
            "và đã được thoát. Giữ các lỗi in `There are several principals that "
            "should be considered`, `how they will coordination`, `and or`, và "
            "`incapable to doing what is needed`; giữ phân biệt giữa dấu gạch ngang "
            "dài trong `Weaknesses—Then Fix Them`, dấu gạch ngang ngắn trong đầu đề "
            "chạy và `Committee – Manufacturing`, cùng dấu gạch nối có khoảng trắng "
            "` - ` trong hai tài liệu và các chú thích 2/5/6. Giữ `ANSI/ISA-TR99.00.01-"
            "2004`, `ANSI/ISA-TR99.00.02-2004`, `ISA SP99`, CIDX, `www.isa.org`, tên "
            "viết tắt DCS/PLC/SCADA/BPCS/SIS/IED, `Role Based` không gạch nối, "
            "`Host-based`, `Device-to-Device`, `Post Installation`, `Physical/Token "
            "Authentication` và `Virus/Malicious Code Detection`. URL của chú thích 1 "
            "được nối lại không để khoảng trắng. Không có ký tự CJK, không có dấu &amp; "
            "trần, không có từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt lọt vào "
            "phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here remains printed = PDF + 7: PDF p.334 "
        "carries printed p.341 and PDF p.343 carries printed p.350; no page is "
        "missing inside the span, and PDF p.344 / printed p.351 begins Topic 27 "
        "“Operator Interface”. The running heads are `INTEGRATION AND SOFTWARE – V` "
        "on even pages and `Chapter 26: System and Network Security` on odd pages; "
        "the opening page has no running head. The printed TOC has only six "
        "top-level entries, but the body contains 27 numbered headings; with "
        "`About the Author` this gives 28 `h4` per language. There are exactly four "
        "highlights, six numbered footnotes, two references in one list and one "
        "author bio. **This unit has no figures, no tables and no equations.** The "
        "only ampersand is in the 26.2.8 heading `Finalize &amp; Implement "
        "Operational Security Measures` and is escaped. Keep the printed oddities "
        "`There are several principals that should be considered`, `how they will "
        "coordination`, `and or` and `incapable to doing what is needed`; keep the "
        "em dash in `Weaknesses—Then Fix Them`, the en dash in the running head and "
        "`Committee – Manufacturing`, and the spaced hyphen ` - ` in both "
        "references and footnotes 2/5/6. Keep `ANSI/ISA-TR99.00.01-2004`, "
        "`ANSI/ISA-TR99.00.02-2004`, `ISA SP99`, CIDX, `www.isa.org`, the "
        "DCS/PLC/SCADA/BPCS/SIS/IED acronyms, `Role Based` without a hyphen, "
        "`Host-based`, `Device-to-Device`, `Post Installation`, `Physical/Token "
        "Authentication` and `Virus/Malicious Code Detection`. The URL in footnote "
        "1 is rejoined without a space. There are no CJK characters, no bare "
        "ampersands, no Spanish guard hits and no Vietnamese leakage into the "
        "English prose."
    )


def body_vi():
    b = [h2("26 — " + TITLE_VI, "26 — " + TITLE_EN)]
    b.append(h3("Chủ đề 26 — An ninh hệ thống và mạng",
                "Topic 26 — System and Network Security"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Khái niệm thiết yếu",
        "Chương trình, kế hoạch và chính sách an ninh",
        "Kỹ thuật cơ bản về an ninh hệ thống và mạng",
        "Kết luận về an ninh hệ thống và mạng tự động hóa",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Robert C. “Bob” Webb</b> là chuyên gia tự động hóa với hơn 30 năm "
               "kinh nghiệm sâu rộng tại nhiều nhà máy nhiệt điện, địa nhiệt và điện "
               "hạt nhân, nơi ông thực hiện và dẫn dắt các hoạt động thiết kế, xây "
               "dựng và hỗ trợ vận hành. Kinh nghiệm kỹ thuật của ông trải từ phân tích "
               "độ ổn định vòng điều khiển và sai số đo lường đến lựa chọn van và "
               "thiết bị đo lưu lượng, đến các hệ thống SCADA được xây dựng từ truyền "
               "thông Ethernet giữa các mạng DCS và PLC khác nhau. Ông có bằng cử nhân "
               "vật lý và kỹ thuật điện tử tại Đại học Bách khoa Tiểu bang California, "
               "San Luis Obispo, và là kỹ sư điện, kỹ sư cơ khí và kỹ sư hệ thống "
               "điều khiển đã đăng ký. Ông từng là Chủ tịch Chi nhánh Bắc California "
               "của ISA, Giám đốc điều hành của ISA SP99 — Ủy ban Tiêu chuẩn An ninh "
               "Hệ thống Sản xuất và Điều khiển của ISA — và từng là Phó Chủ tịch Bộ "
               "phận Tiêu chuẩn và Thực hành của ISA."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("26 — " + TITLE_EN)]
    b.append(h3("Topic 26 — System and Network Security"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Essential Concepts",
        "Security Programs, Plans, and Policies",
        "Basic System and Network Security Techniques",
        "Conclusions on Automation System and Network Security",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Robert C. “Bob” Webb</b> is an automation expert with more than 30 "
               "years of in-depth experience in many fossil, geothermal, and nuclear "
               "power plants, where he has performed and led design, construction and "
               "operations support activities. His technical experience ranges from "
               "control loop stability and measurement error analyses to selection of "
               "valves and flow measuring equipment, to SCADA systems built from "
               "Ethernet communications among networks of disparate DCSs and PLCs. He "
               "holds BS degrees in physics and electronics engineering from "
               "California State Polytechnic University, San Luis Obispo, and is a "
               "registered electrical, mechanical, and control systems engineer. He "
               "is a past president of ISA's Northern California Section, managing "
               "director of ISA SP99, ISA's Manufacturing and Control Systems Security "
               "Standards Committee, and past vice president of ISA's Standards and "
               "Practices Department."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
