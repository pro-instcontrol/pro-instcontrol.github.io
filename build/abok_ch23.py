# -*- coding: utf-8 -*-
"""ABOK Unit 23 — Topic 23, Digital Communications.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp.293-306
(printed pp.299-312). Eight vector figures, two tables, three bibliography
entries and two author bios are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, note
import abok_ch23a as _a
import abok_ch23b as _b

PAGES_SRC = 14
BYLINE = "Dick Caro and Tom Phinney · ISA, 2006 (2nd ed.)"
TITLE_EN = "Digital Communications"
TITLE_VI = "Truyền thông số"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> truyền thông số · mạng · giao thức · "
                "đóng gói và phân tầng · mô hình ISO/OSI · địa chỉ nguồn/đích · "
                "quảng bá · big-endian/little-endian · parity · tổng kiểm · LRC · "
                "CRC-32/CRC-16 · FCS · ECC · làm chủ mạng · master/slave · "
                "arbitration · contention · token passing · PHY · DLL · LLC/MAC · "
                "CSMA · định tuyến · IPv4/IPv6 · TCP/UDP · cổng IANA · "
                "cấu trúc liên kết · hình sao · đa nhánh · chuỗi nối tiếp · vòng · "
                "vòng kép quay ngược chiều · lưới · mạng không dây · RFID · "
                "EPC Global · UN/EDIFACT")
    return ("<b>Key terms in this unit.</b> digital communications · networking · "
            "protocol · encapsulation and layering · ISO/OSI reference model · "
            "source/destination address · broadcast · big-endian/little-endian · "
            "parity · checksum · LRC · CRC-32/CRC-16 · FCS · ECC · mastering · "
            "master/slave · arbitration · contention · token passing · PHY · DLL · "
            "LLC/MAC · CSMA · routing · IPv4/IPv6 · TCP/UDP · IANA ports · "
            "topology · star · multidrop · daisy-chain · ring · dual "
            "counter-rotating ring · mesh · wireless networks · RFID · "
            "EPC Global · UN/EDIFACT")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này là printed = PDF + 6: "
            "PDF trang 293 mang số in 299, PDF trang 306 mang số in 312; các trang in "
            "297–298 không có sau Chủ đề 22, và PDF trang 307 / số in 313 mở đầu Chủ đề "
            "24 “Industrial Networks”. Đầu đề chạy là `INTEGRATION AND SOFTWARE – V` ở "
            "trang chẵn và `Chapter 23: Digital Communications` ở trang lẻ; trang mở đầu "
            "không có đầu đề chạy. Mục lục in chỉ liệt kê 23.1–23.6, nhưng thân bài có "
            "25 tiêu đề đánh số; cộng với `About the Authors` là 26 `h4` mỗi ngôn ngữ. "
            "Có đúng năm mục nổi bật (gồm `Bibliography`, không có `Introduction`). Tám "
            "hình, hai bảng đánh số, ba tài liệu trong một danh sách và không có phương "
            "trình. Giữ các chi tiết in `5BaseT Ethernet`, `44418` cho EtherNet/IP, "
            "`Worldwide Web http`, `Universal Datagram Protocol`, `Dynamic Host "
            "Communications Protocol`, `Wireless Protected Access`, `Ed. 1.0 b:2005`, "
            "`International Electrotechnical Committee` trong tiểu sử, và lỗi "
            "`between two IP address`; dấu &amp; trong `Standards &amp; Practices` được "
            "thoát. Giữ mã EIA-232/422/423/485, 8051/Z80/6809, NRE/COTS, USART, mức lỗi "
            "10^-8 và 10^-20, ECC hơn 25% băng thông, CRC-32/CRC-16, địa chỉ MAC 4–64 "
            "bit, IPv4 32 bit / IPv6 128 bit, dưới 15 chặng, các cổng trong Bảng 23-2, "
            "RFID 64–128 bit, phạm vi thụ động khoảng 3 m và chủ động khoảng 10 m, "
            "cùng ISA SP100, EPC Global, ISO/IEC PAS, EAN/UPC, EDI và UN/EDIFACT. Không "
            "có ký tự CJK, không có dấu &amp; trần, không có từ cấm tiếng Tây Ban Nha và "
            "không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF + 6: PDF p.293 carries "
        "printed p.299 and PDF p.306 carries printed p.312; printed pp.297-298 are "
        "absent after Topic 22 and PDF p.307 / printed p.313 begins Topic 24 "
        "“Industrial Networks”. The running heads are `INTEGRATION AND SOFTWARE – V` "
        "on even pages and `Chapter 23: Digital Communications` on odd pages; the "
        "opening page has no running head. The printed TOC lists only 23.1-23.6, but "
        "the body contains 25 numbered headings; with `About the Authors` this gives "
        "26 `h4` per language. There are exactly five highlights (including "
        "`Bibliography` and omitting `Introduction`), eight figures, two numbered "
        "tables, three bibliography entries in one list, and no equations. Keep "
        "`5BaseT Ethernet`, `44418` for EtherNet/IP, `Worldwide Web http`, "
        "`Universal Datagram Protocol`, `Dynamic Host Communications Protocol`, "
        "`Wireless Protected Access`, `Ed. 1.0 b:2005`, `International "
        "Electrotechnical Committee` in the bio, and the printed slip `between two "
        "IP address`; the ampersand in `Standards &amp; Practices` is escaped. Keep "
        "EIA-232/422/423/485, 8051/Z80/6809, NRE/COTS, USART, the 10^-8 and 10^-20 "
        "error rates, ECC above 25% of bandwidth, CRC-32/CRC-16, 4- to 64-bit MAC "
        "addresses, IPv4 32 bit and IPv6 128 bit, fewer than 15 hops, the port values "
        "in Table 23-2, 64- to 128-bit RFID tags, roughly 3 m passive and 10 m active "
        "read ranges, and ISA SP100, EPC Global, ISO/IEC PAS, EAN/UPC, EDI and "
        "UN/EDIFACT. There are no CJK characters, no bare ampersands, no Spanish "
        "guard hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("23 — " + TITLE_VI, "23 — " + TITLE_EN)]
    b.append(h3("Chủ đề 23 — Truyền thông số",
                "Topic 23 — Digital Communications"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Khái niệm giao thức",
        "Giao thức mạng",
        "Cấu trúc liên kết mạng",
        "Mạng không dây",
        "Tài liệu tham khảo",
    ]))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(_a.body_vi())
    b.append(_b.body_vi())
    b.append(h4("Về các tác giả", "About the Authors"))
    b.append(p("<b>Richard “Dick” Caro</b> là giám đốc điều hành của CMC Associates, "
               "một công ty tư vấn chiến lược kinh doanh và dịch vụ chuyên nghiệp tại "
               "Acton, tiểu bang Massachusetts. Trước khi làm việc tại CMC, ông là Phó "
               "chủ tịch của ARC Advisory Group ở Dedham, Massachusetts. Ông là Chủ tịch "
               "ủy ban ISA SP50 và từng là thành viên ủy ban Tiêu chuẩn Fieldbus của IEC "
               "(International Electrotechnical Committee). Trước khi gia nhập ARC, ông "
               "là Quản lý cấp cao tại Arthur D. Little, Inc. ở Cambridge, Massachusetts, "
               "một trong những người sáng lập Autech Data Systems và Giám đốc Tiếp thị "
               "tại ModComp. Trong thập niên 1970, Công ty Foxboro đã tuyển dụng Dick ở "
               "cả các vị trí phát triển và tiếp thị. Ông có bằng cử nhân và thạc sĩ kỹ "
               "thuật hóa học cùng bằng MBA."))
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
               "công nghiệp nhạy cảm về thời gian, và là tác giả chính hoặc biên tập viên "
               "của hơn 5.000 trang tiêu chuẩn truyền thông máy tính quốc tế."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("23 — " + TITLE_EN)]
    b.append(h3("Topic 23 — Digital Communications"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Protocol Concepts",
        "Network Protocols",
        "Network Topology",
        "Wireless Networks",
        "Bibliography",
    ]))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(_a.body_en())
    b.append(_b.body_en())
    b.append(h4("About the Authors", "About the Authors"))
    b.append(p("<b>Richard “Dick” Caro</b> is CEO of CMC Associates, a business strategy "
               "and professional services firm in Acton, Mass. Before working at CMC, "
               "he was Vice President of ARC Advisory Group in Dedham, Mass. He is the "
               "Chairman of ISA SP50 and formerly of IEC (International "
               "Electrotechnical Committee) Fieldbus Standards Committees. Before "
               "joining ARC, Dick was Senior Manager with Arthur D. Little, Inc., in "
               "Cambridge, Mass., a founder of Autech Data Systems, and Director of "
               "Marketing at ModComp. In the 1970s, The Foxboro Company employed Dick "
               "in both development and marketing positions. He holds a BS and MS in "
               "chemical engineering and an MBA."))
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
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
