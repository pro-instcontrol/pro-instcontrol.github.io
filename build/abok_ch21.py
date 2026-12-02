# -*- coding: utf-8 -*-
"""ABOK Unit 21 — Topic 21, Electrical Installations.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.260-278
(printed pp.263-281). Ten vector figures, three tables, fourteen references
in four groups, and three author bios are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch21a as _a
import abok_ch21b as _b
import abok_ch21c as _c

PAGES_SRC = 19
BYLINE = ("Victor Maggioli Sr., Graham Elvis, &amp; Lawrence (Larry) M. "
          "Thompson · ISA, 2006 (2nd ed.)")
TITLE_EN = "Electrical installations"
TITLE_VI = "Lắp đặt điện"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> tiếp địa · liên kết dẫn điện · "
                "điện cực tiếp địa · bộ ba cọc tiếp địa · mặt phẳng đẳng thế · "
                "nguồn tiếp địa độc lập · vòng lặp tiếp địa · vỏ bọc chắn · "
                "tiếp địa một điểm / nhiều điểm · nhiễu tĩnh điện · ESD · "
                "TVSS · SPD · ống khí · MOV · SAS · SCR · UPS · offline / "
                "online · NEMA · GFCI · ampacity · thiết bị chống sét")
    return ("<b>Key terms in this unit.</b> grounding · bonding · grounding "
            "electrode · grounding triad · equipotential plane · separately "
            "derived ground · ground loop · shield · single-point / "
            "multiple-point ground · electrostatic noise · ESD · TVSS · SPD · "
            "gas tube · MOV · SAS · SCR · UPS · offline / online · NEMA · "
            "GFCI · ampacity · surge suppressor")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này là printed = PDF + 3: "
            "PDF trang 260 mang số in 263, PDF trang 278 mang số in 281; trang in 282 "
            "không có và PDF trang 279 nhảy sang số in 283 để mở đầu Chủ đề 22 “Safe "
            "use and application of electrical apparatus”. Đầu đề chạy là "
            "`RELIABILITY, SAFETY AND ELECTRICAL – IV` ở trang chẵn và `Chapter 21: "
            "Electrical Installations` ở trang lẻ. Chủ đề có đúng mười hai mục nổi bật, "
            "kể cả phương châm `It depends upon the application.` Dòng tác giả in dấu "
            "`&amp;` giữa Graham Elvis và Lawrence (Larry) M. Thompson; mọi dấu "
            "&amp; trong HTML đều được thoát. Có 48 tiêu đề đánh số cộng với mục "
            "`About the Authors` và ba tiểu sử, tức 49 `h4` mỗi ngôn ngữ. Hai tiêu đề "
            "cuối cùng in nhầm thành `2.11.3.3 Circuit Breakers` và `2.11.3.4 GFCI` "
            "thay vì có tiền tố 21.; giữ nguyên lỗi in này. Không có phương trình. "
            "Mười hình gồm lưới thép nhà máy và bộ ba cọc tiếp địa, hệ thống tiếp địa "
            "độc lập, ba dạng tiếp địa rắn/điện trở/trở kháng, tủ điện theo MIL HDBK "
            "419A, vòng lặp tiếp địa TX–FTB–MTB–DCS, sét như một ESD, TVSS lai, TVSS "
            "phân tầng, UPS offline và UPS online. Ba bảng giữ các giá trị `>5nS`, "
            "`&lt;5nS`, `250V Length`, `600V length`, các phân số chiều dài cầu chì và "
            "ghi chú `Data/communications (See note 2)` dù phần ghi chú không nằm trong "
            "đoạn nguồn này. Giữ các con số 25/10/5 ohm, cọc dài và cách nhau 3 m "
            "(10 ft), lưới có ô không lớn hơn 1/20 bước sóng và tối đa bốn inch, "
            "1 MHz, 9 m (29 ft) cho 60dB (1000:1), 90 m (290 ft) cho 80dB (10000:1), "
            "500 mm (19.7 in) tại 144 MHz, 200 mm (7.9 in), `0.1500 HP`, tám chu kỳ "
            "chuyển nguồn, 4 ms, 90V/120V, NEMA Type 4/4X/6P/7/8/9/10 và GFCI "
            "4 mA/10 mA. Mười bốn tài liệu chia thành 5 ISA, 6 IEEE, 2 NFPA và 1 "
            "Other. Không có ký tự CJK, không có dấu &amp; trần và không có dấu tiếng Việt "
            "lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF + 3: PDF p.260 carries "
        "printed p.263 and PDF p.278 carries printed p.281; printed p.282 is absent "
        "and PDF p.279 jumps to printed p.283 to begin Topic 22 “Safe use and "
        "application of electrical apparatus”. The running heads are `RELIABILITY, "
        "SAFETY AND ELECTRICAL – IV` on even pages and `Chapter 21: Electrical "
        "Installations` on odd pages. There are exactly twelve highlights, including "
        "the motto `It depends upon the application.` The byline prints `&amp;` between "
        "Graham Elvis and Lawrence (Larry) M. Thompson; every literal ampersand in "
        "HTML is escaped. There are 48 numbered headings plus `About the Authors` and "
        "three bios, hence 49 `h4` per language. The last two headings print as "
        "`2.11.3.3 Circuit Breakers` and `2.11.3.4 GFCI` without the `21.` prefix; "
        "that printing error is retained. There are no equations. The ten figures "
        "cover the plant steel grid and triads, a separately derived ground, three "
        "ground types, cabinet grounding after MIL HDBK 419A, the TX–FTB–MTB–DCS "
        "ground loop, lightning as an ESD, a hybrid TVSS, staged TVSS, an offline UPS "
        "and an online UPS. The three tables keep `>5nS`, `&lt;5nS`, `250V Length`, "
        "`600V length`, the fuse rejection fractions and `Data/communications (See "
        "note 2)` even though the notes are outside this source span. Keep 25/10/5 "
        "ohms, rods at least 3 m (10 ft) long and 3 m apart, grid openings no larger "
        "than 1/20 wavelength up to four inches, 1 MHz, 9 m (29 ft) for 60dB "
        "(1000:1), 90 m (290 ft) for 80dB (10000:1), 500 mm (19.7 in) at 144 MHz, "
        "200 mm (7.9 in), `0.1500 HP`, eight-cycle transfer, 4 ms, 90V/120V, NEMA "
        "Type 4/4X/6P/7/8/9/10 and GFCI 4 mA/10 mA. The 14 references split into 5 "
        "ISA, 6 IEEE, 2 NFPA and 1 Other. There are no CJK characters, no bare "
        "ampersands and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("21 — " + TITLE_VI, "21 — " + TITLE_EN)]
    b.append(h3("Chủ đề 21 — Lắp đặt điện", "Topic 21 — Electrical Installations"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Giới thiệu",
        "Phạm vi",
        "Tiếp địa và liên kết dẫn điện",
        "Hệ thống tiếp địa",
        "Vòng lặp tiếp địa",
        "Giảm nhiễu",
        "Nhiễu tĩnh điện",
        "Thiết bị chống quá điện áp",
        "Nguồn điện",
        "Hệ thống nguồn không gián đoạn",
        "Chi tiết lắp đặt điện",
        "Phương châm lắp đặt điện: “It depends upon the application.”",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(h4("Về các tác giả", "About the Authors"))
    b.append(p("Victor J. Maggioli Sr., kỹ sư 38 năm tại DuPont và hiện là Chủ tịch "
               "Feltronics Corp., Newark, Del., đã có những đóng góp đáng kể cho ngành "
               "công nghiệp quá trình bằng cách áp dụng các kỹ thuật mới trong tiếp "
               "địa, điều hòa đường dây điện, điện tử lập trình được, sợi quang, hệ "
               "thống điều khiển cấu hình fail-to-safe và phần mềm ứng dụng biến đổi "
               "hạn chế. Là thành viên của European Workshop for Industrial Computers "
               "(EWICS), ông đồng tác giả một hướng dẫn về Use of PLCs in Process "
               "Safety Applications do EWICS phát hành. Maggioli chủ trì ủy ban tiêu "
               "chuẩn ISA 84 (SP84) và dẫn dắt một ủy ban gồm hơn 100 kỹ sư phát "
               "triển ANSI/ISA-84.00.01-1996 và ISA-TR84.00.02. Ông cũng tham gia vào "
               "quá trình phát triển tiêu chuẩn an toàn chức năng chung IEC 61508 của "
               "International Electrotechnical Commission (IEC) và được chọn dẫn "
               "dắt phát triển tiêu chuẩn ngành quá trình (tức IEC 61511) về an toàn "
               "chức năng dùng công nghệ PE, dẫn đến việc phê duyệt IEC 61511. Ông là "
               "thành viên của ISA, IEEE, AIChE và NFPA. Maggioli là hội viên cao cấp "
               "của ISA và hội viên cao cấp suốt đời của IEEE. Ông nhận Giải thưởng "
               "Xuất sắc Kỹ thuật DuPont 1996 cho đóng góp xuất chúng trong an toàn "
               "chức năng điều khiển quá trình và giải kỹ sư của năm 1987 của tạp chí "
               "CONTROL cho đóng góp vào phát triển tiêu chuẩn an toàn quá trình. Ông "
               "là đại diện kỹ thuật do ANSI bổ nhiệm về an toàn máy tính công nghiệp "
               "tại IEC."))
    b.append(p("Graham Elvis nhận bằng tốt nghiệp sau đại học về Thiết kế và Công nghệ "
               "Máy công cụ từ Viện Khoa học và Công nghệ của Đại học Manchester (UK). "
               "Ông đã làm việc cho Rockwell Automation 27 năm ở nhiều vị trí liên "
               "quan đến Công nghệ hệ thống truyền động và Tự động hóa công nghiệp. "
               "Hiện ông là thành viên cao cấp của Nhóm Thành công Khách hàng."))
    b.append(p("Lawrence (Larry) M. Thompson có nền tảng dày dặn với vai trò kỹ thuật "
               "viên, huấn luyện viên kỹ thuật và người xây dựng khóa học về điện tử, "
               "đo lường và điều khiển, cùng mạng máy tính. Ông là cựu chiến binh 20 "
               "năm của Không quân Hoa Kỳ, chuyên ngành quân sự gồm giảng dạy thiết bị "
               "mã hóa điện tử và TEMPEST. Ông duy trì giấy phép FCC Radiotelephone "
               "hạng General (trước đây là First Class) từ năm 1966. Kinh nghiệm công "
               "nghiệp của ông gồm các vị trí kỹ thuật viên, kỹ sư thử nghiệm và giám "
               "sát kỹ thuật thử nghiệm tại nhiều công ty. Ông mới nghỉ hưu khỏi vị trí "
               "Chủ nhiệm Khoa Công nghệ Phần mềm tại Texas State Technical College và "
               "hiện điều hành công ty tư vấn riêng. Ông đã làm giảng viên kiêm nhiệm "
               "cho ISA hơn 20 năm. Ông có bằng B.A.A.S. từ Tarleton State University, "
               "Texas, và là tác giả của một số sách, trong đó có Industrial Data "
               "Communications của ISA và Basic Electricity and Electronics for "
               "Control: Fundamentals and Applications."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("21 — " + TITLE_EN)]
    b.append(h3("Topic 21 — Electrical Installations"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Introduction",
        "Scope",
        "Grounding and Bonding",
        "Ground Systems",
        "Grounding Loops",
        "Noise Reduction",
        "Electrostatic Noise",
        "Surge Suppressors",
        "Power",
        "Uninterruptible Power Systems",
        "Electrical Installation Details",
        "Motto for Electrical Installation: “It depends upon the application.”",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(h4("About the Authors", "About the Authors"))
    b.append(p("Victor J. Maggioli Sr., a 38-year DuPont veteran and currently "
               "President, Feltronics Corp., Newark, Del., has made significant "
               "contributions to the process industry sector by applying new "
               "techniques in the areas of grounding, power line conditioning, "
               "programmable electronics, fiber optics, fail-to-safe configured "
               "control systems, and limited variability application software. A "
               "member of the European Workshop for Industrial Computers (EWICS), he "
               "co-authored a guideline on Use of PLCs in Process Safety Applications, "
               "which was issued by EWICS. Maggioli chaired ISA standards panel 84 "
               "(SP84) and led a committee of more than 100 engineers in the "
               "development of ANSI/ISA-84.00.01-1996, and ISA-TR84.00.02. He also "
               "participated in the International Electrotechnical Commission (IEC) "
               "development of the generic functional safety standard IEC 61508 and "
               "was selected to lead the process sector standard development (i.e., "
               "IEC 61511) for functional safety using PE technology, which resulted "
               "in approval of IEC 61511. He has been a member of ISA, IEEE, AIChE, "
               "and NFPA. Maggioli is a senior member in ISA and a life senior member "
               "in IEEE. Maggioli received the 1996 DuPont Engineering Excellence "
               "Award for outstanding contribution in the area of process control "
               "functional safety and CONTROL magazine’s 1987 engineer of the year "
               "award for his contribution in process safety standards development. "
               "He serves as an ANSI-appointed technical representative on industrial "
               "computer safety to the IEC."))
    b.append(p("Graham Elvis earned a post-graduate diploma in Machine Tool Design "
               "and Technology from the University of Manchester (UK) Institute of "
               "Science and Technology. He has worked for Rockwell Automation for 27 "
               "years in various posts involving Drive System Technology and "
               "Industrial Automation. Currently, he is a senior Customer Success "
               "Team member."))
    b.append(p("Lawrence (Larry) M. Thompson has an extensive background as a "
               "technician, technical trainer, and course developer in electronics, "
               "measurement and control, and computer networking. A 20-year veteran "
               "of the U.S. Air Force, his military specialty included instruction in "
               "electronic encryption equipment and TEMPEST. He has maintained a "
               "General (formerly First Class) FCC Radiotelephone license since 1966. "
               "His industrial experience includes positions as technician, test "
               "engineer, and test engineering supervisor for numerous companies. He "
               "recently retired as Department Chair for Software Engineering "
               "Technology at Texas State Technical College, and now runs his own "
               "consulting business. He has served as an adjunct instructor for ISA "
               "for more than 20 years. He has a B.A.A.S. from Tarleton State "
               "University, Texas, and is the author of several books including "
               "ISA’s Industrial Data Communications and Basic Electricity and "
               "Electronics for Control: Fundamentals and Applications."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
