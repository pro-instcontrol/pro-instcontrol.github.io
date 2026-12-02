# -*- coding: utf-8 -*-
"""ABOK Unit 24 — Topic 24, Industrial Networks.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.307-325
(printed pp.313-331). Thirteen vector figures, three tables, eight
bibliography entries and two author bios are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch24a as _a
import abok_ch24b as _b
import abok_ch24c as _c

PAGES_SRC = 19
BYLINE = "Tom Phinney and Dick Caro · ISA, 2006 (2nd ed.)"
TITLE_EN = "Industrial Networks"
TITLE_VI = "Mạng công nghiệp"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> mạng công nghiệp · phân loại mạng · "
                "AS-interface · vampire tap · CAN · CAN Open · DeviceNet · SDS · "
                "ControlNet · EtherNet/IP · Foundation Fieldbus H1/HSE · trunk/spur · "
                "chân gà · an toàn nội tại · FISCO · Entity Concept · FNICO · "
                "linking device · Interbus · vòng local loop · LonWorks · LonTalk · "
                "Modbus · Modbus Plus · Modbus/TCP · RLL · Profibus-DP/PA · "
                "DP/PA coupler · Profinet · WorldFIP · publish/subscribe · profile")
    return ("<b>Key terms in this unit.</b> industrial networks · network "
            "classification · AS-interface · vampire tap · CAN · CAN Open · "
            "DeviceNet · SDS · ControlNet · EtherNet/IP · Foundation Fieldbus "
            "H1/HSE · trunk/spur · chicken foot · intrinsic safety · FISCO · "
            "Entity Concept · FNICO · linking device · Interbus · local loop · "
            "LonWorks · LonTalk · Modbus · Modbus Plus · Modbus/TCP · RLL · "
            "Profibus-DP/PA · DP/PA coupler · Profinet · WorldFIP · "
            "publish/subscribe · profile")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này là printed = PDF + 6: "
            "PDF trang 307 mang số in 313, PDF trang 325 mang số in 331; trang in 332 "
            "không có sau Chủ đề 24, và PDF trang 326 / số in 333 mở đầu Chủ đề 25 "
            "“Manufacturing Execution Systems &amp; Business Integration”. Đầu đề chạy "
            "là `INTEGRATION AND SOFTWARE – V` ở trang chẵn và `Chapter 24: Industrial "
            "Networks` ở trang lẻ; trang mở đầu không có đầu đề chạy. Mục lục in chỉ "
            "liệt kê 24.1–24.3, nhưng thân bài có 27 tiêu đề đánh số; cộng với `About "
            "the Authors` là 28 `h4` mỗi ngôn ngữ. Có đúng 16 mục nổi bật, 13 hình, ba "
            "bảng đánh số (35 hàng), tám tài liệu trong một danh sách và hai tiểu sử "
            "tác giả; không có phương trình. Giữ các chi tiết in `Hunk 1 (H1)` / `Hunk "
            "2 (H2)`, `Profibus PD/PA Coupler`, `User Datagram Protocol`, "
            "`Gerätestammdaten`, `ISO 3309- HDLC` (khoảng trắng sau dấu gạch ngang), "
            "`IEEE802.3`, `Modbus+ (Plus)`, ô đầu tiên trống ở hàng thứ hai của Bảng "
            "24-1, `Profile 1:` đến `Profile 4:`, và sự khác nhau giữa chú thích Hình "
            "24-8 `(Chicken Foot)` và Hình 24-13 không có cụm đó. Dấu &amp; trong "
            "`Standards &amp; Practices` và `Systems &amp; Business Integration` được "
            "thoát. Giữ 31,250 bps, 5 Mbps/99 nút ControlNet, 13 km/400 m/20 m cho "
            "Interbus, 4.096 I/O, 512 mô-đun, tốc độ 10/100/1000 Mbps, 19.2 kbps, "
            "tới 1 Mbps, 240 địa chỉ H1, 125 địa chỉ PA, 9–32 VDC, khoảng 9/12/30 "
            "thiết bị, ANSI/ISA-50.02, IEC 61158, IEC 61804, LonTalk ANSI/EIA 709.1, "
            "IEEE 1473-L và URL nguồn `Source: Interbus Club`. Không có ký tự CJK, "
            "không có dấu &amp; trần, không có từ cấm tiếng Tây Ban Nha và không có dấu "
            "tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF + 6: PDF p.307 carries "
        "printed p.313 and PDF p.325 carries printed p.331; printed p.332 is absent "
        "after Topic 24 and PDF p.326 / printed p.333 begins Topic 25 “Manufacturing "
        "Execution Systems &amp; Business Integration”. The running heads are "
        "`INTEGRATION AND SOFTWARE – V` on even pages and `Chapter 24: Industrial "
        "Networks` on odd pages; the opening page has no running head. The printed "
        "TOC lists only 24.1-24.3, but the body contains 27 numbered headings; with "
        "`About the Authors` this gives 28 `h4` per language. There are exactly 16 "
        "highlights, 13 figures, three numbered tables (35 rows), eight "
        "bibliography entries in one list, two author bios and no equations. Keep "
        "`Hunk 1 (H1)` / `Hunk 2 (H2)`, `Profibus PD/PA Coupler`, `User Datagram "
        "Protocol`, `Gerätestammdaten`, `ISO 3309- HDLC` with its printed space, "
        "`IEEE802.3`, `Modbus+ (Plus)`, the empty first cell in Table 24-1 row 2, "
        "`Profile 1:` through `Profile 4:`, and the difference between the Figure "
        "24-8 caption `(Chicken Foot)` and the plain Figure 24-13 caption. The "
        "ampersands in `Standards &amp; Practices` and `Systems &amp; Business "
        "Integration` are escaped. Keep 31,250 bps, ControlNet 5 Mbps and 99 nodes, "
        "Interbus 13 km / 400 m / 20 m, 4,096 I/O and 512 modules, 10/100/1000 Mbps, "
        "19.2 kbps and up to 1 Mbps, 240 H1 addresses, 125 PA addresses, 9-32 VDC, "
        "about 9/12/30 devices, ANSI/ISA-50.02, IEC 61158, IEC 61804, LonTalk "
        "ANSI/EIA 709.1, IEEE 1473-L and the `Source: Interbus Club` credit. There "
        "are no CJK characters, no bare ampersands, no Spanish guard hits and no "
        "Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("24 — " + TITLE_VI, "24 — " + TITLE_EN)]
    b.append(h3("Chủ đề 24 — Mạng công nghiệp",
                "Topic 24 — Industrial Networks"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Phân loại mạng",
        "Các tiêu chuẩn mạng công nghiệp",
        "Giao diện cảm biến/chấp hành (AS-i)",
        "Mạng khu vực điều khiển (CAN)",
        "ControlNet",
        "EtherNet/IP",
        "Foundation Fieldbus H1",
        "Foundation Fieldbus HSE",
        "Interbus",
        "LonWorks",
        "Modbus",
        "Profibus-DP",
        "Profibus-PA",
        "Profinet",
        "WorldFIP",
        "Tài liệu tham khảo",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(_c.body_vi())
    b.append(h4("Về các tác giả", "About the Authors"))
    b.append(p("<b>Tom Phinney</b> là thành viên của Phòng Thí nghiệm Công nghệ Tiên tiến "
               "Honeywell ACS tại Phoenix, tiểu bang Arizona. Ông có hơn 35 năm kinh "
               "nghiệm thiết kế phần mềm và phần cứng cho hệ thống thời gian thực, chủ "
               "yếu với vai trò kiến trúc sư và thiết kế hệ thống tại General Electric "
               "và Honeywell. Ông chuyên về truyền thông công nghiệp từ cuối thập niên "
               "1970. Là Hội viên ISA, ông đã đảm nhiệm vai trò lãnh đạo trong các hoạt "
               "động fieldbus của ISA/IEC. Năm 2002, ông nhận giải thưởng thường niên "
               "Standards &amp; Practices của ISA vì những đóng góp xuất sắc. Ông là Cố "
               "vấn Kỹ thuật Hoa Kỳ tại ANSI cho truyền thông số trong ngành đo lường và "
               "điều khiển quá trình công nghiệp (IEC/SC 65C), chủ trì ba nhóm làm việc "
               "IEC trong lĩnh vực này và tham gia các nỗ lực an ninh mạng công nghiệp "
               "SP99 và mạng không dây công nghiệp SP100 của ISA. Công việc chính hiện "
               "nay của ông tập trung vào hệ thống nhận dạng sinh học tiên tiến và an "
               "ninh mạng cho các mạng điều khiển thời gian thực công nghiệp. Ông có năm "
               "bằng sáng chế được cấp và bảy đơn đang chờ, năm ấn phẩm về truyền thông "
               "công nghiệp nhạy cảm về thời gian, và là tác giả chính hoặc biên tập "
               "viên của hơn 5.000 trang tiêu chuẩn truyền thông máy tính quốc tế."))
    b.append(p("<b>Richard “Dick” Caro</b> là giám đốc điều hành của CMC Associates, "
               "một công ty tư vấn chiến lược kinh doanh và dịch vụ chuyên nghiệp tại "
               "Acton, tiểu bang Massachusetts. Trước khi làm việc tại CMC, ông là Phó "
               "chủ tịch của ARC Advisory Group ở Dedham, Massachusetts. Ông là Chủ tịch "
               "ủy ban ISA SP50 và từng là thành viên ủy ban Tiêu chuẩn Fieldbus của IEC "
               "(International Electrotechnical Committee). Trước khi gia nhập ARC, Dick "
               "giữ chức Quản lý cấp cao tại Arthur D. Little, Inc. ở Cambridge, "
               "Massachusetts, đồng thời là một trong những người sáng lập Autech Data "
               "Systems và Giám đốc Tiếp thị tại ModComp. Trong thập niên 1970, Công ty "
               "Foxboro đã tuyển dụng Dick ở cả các vị trí phát triển và tiếp thị. Ông "
               "có bằng cử nhân và thạc sĩ kỹ thuật hóa học cùng bằng MBA."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("24 — " + TITLE_EN)]
    b.append(h3("Topic 24 — Industrial Networks"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Network Classifications",
        "Industrial Network Standards",
        "Actuator/Sensor Interface (AS-i)",
        "Control Area Network (CAN)",
        "ControlNet",
        "EtherNet/IP",
        "Foundation Fieldbus H1",
        "Foundation Fieldbus HSE",
        "Interbus",
        "LonWorks",
        "Modbus",
        "Profibus-DP",
        "Profibus-PA",
        "Profinet",
        "WorldFIP",
        "Bibliography",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(_c.body_en())
    b.append(h4("About the Authors", "About the Authors"))
    b.append(p("<b>Tom Phinney</b> is a member of the Honeywell ACS Advanced Technology "
               "Lab in Phoenix, Ariz. He has more than 35 years of experience designing "
               "software and hardware for real-time systems, primarily as an architect "
               "and system designer with General Electric and Honeywell. He has "
               "specialized in industrial communications since the late 1970s. An ISA "
               "Fellow, he has served in a leadership role in ISA/IEC fieldbus "
               "activities. In 2002 he was the recipient of ISA’s annual Standards "
               "&amp; Practices award for outstanding service. He is the U.S. Technical "
               "Advisor to ANSI for digital communications within the industrial "
               "process measurement and control industries (IEC/SC 65C), chairs three "
               "IEC working groups in that area, and is active in the ISA SP99 "
               "industrial cybersecurity and SP100 industrial wireless networking "
               "efforts. His primary work focus today is on advanced biometric "
               "identification systems and the cybersecurity of industrial real-time "
               "control networks. He has five patents awarded and seven pending, five "
               "publications in the area of industrial time-critical communications, "
               "and has been the primary author or editor of more than 5,000 pages of "
               "international computer communications standards."))
    b.append(p("<b>Richard “Dick” Caro</b> is CEO of CMC Associates, a business strategy "
               "and professional services firm in Acton, Mass. Before working at CMC, "
               "he was Vice President of ARC Advisory Group in Dedham, Mass. He is the "
               "Chairman of ISA SP50 and formerly of IEC (International "
               "Electrotechnical Committee) Fieldbus Standards Committees. Before "
               "joining ARC, Dick held the position of Senior Manager with Arthur D. "
               "Little, Inc. in Cambridge, Mass., and he was a founder of Autech Data "
               "Systems, and Director of Marketing at ModComp. In the 1970s, The "
               "Foxboro Company employed Dick in both development and marketing "
               "positions. He holds a BS and MS in chemical engineering and an MBA."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
