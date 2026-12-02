# -*- coding: utf-8 -*-
"""ABOK Unit 22 - Topic 22, Safe Use and Application of Electrical Apparatus.

Final prose module: sections 22.3.3, 22.4, 22.4.1 and 22.5. The shell supplies
the h2/h3, topic highlights, sections 22.1-22.3.2, the author bio and the
source note. Figures 22-2 and 22-3 come from abokfig22; Tables 22-2, 22-3 and
22-4 come from abok_tbl221. There are four h4 headings, two figures, three
tables and five grouped reference lists (20 items) in each language body.
"""
from abok_common import h4, p, ul, refs, fig
import abokfig22 as F
import abok_tbl221 as T

REFS_ISA_VI = [
    "ANSI/ISA-12.01.01-1999 - Định nghĩa và thông tin liên quan đến thiết bị "
    "đo điện dùng trong các vị trí nguy hiểm (được phân loại).",
    "ISA-TR12.2-1995 - Đánh giá hệ thống an toàn nội tại bằng khái niệm thực "
    "thể (entity concept).",
    "ISA-RP12.2.02-1996 - Khuyến nghị về chuẩn bị, nội dung và tổ chức sơ đồ "
    "điều khiển an toàn nội tại.",
    "ANSI/ISA-TR12.24.01-1998 (IEC 60079-10 Mod) - Thực hành đề xuất về phân "
    "loại vị trí cho các lắp đặt điện được phân loại là Class I, Zone 0, "
    "Zone 1 hoặc Zone 2.",
]

REFS_IEC_VI = [
    "IEC 60079-10 - Thiết bị điện dùng trong bầu khí quyển nổ khí - Phần 10: "
    "Phân loại khu vực nguy hiểm.",
    "IEC 60079-17 - Thiết bị điện dùng trong bầu khí quyển nổ khí - Phần 17: "
    "Kiểm tra và bảo trì lắp đặt điện tại khu vực nguy hiểm (không phải mỏ).",
    "IEC 61285 - Điều khiển quá trình công nghiệp - An toàn của nhà phân tích.",
    "IEC 61779-6 - Thiết bị điện để phát hiện và đo lường khí dễ cháy - "
    "Phần 6: Hướng dẫn lựa chọn, lắp đặt, sử dụng và bảo trì thiết bị phát "
    "hiện và đo lường khí dễ cháy.",
]

REFS_NFPA_VI = [
    "NFPA 70 National Electrical Code®",
    "NFPA 70B Recommended Practice for Electrical Equipment Maintenance",
    "NFPA 70E Standard for Electrical Safety in the Workplace",
    "NFPA 496 Standard for Purged and Pressurized Enclosures for Electrical "
    "Equipment",
    "NFPA 497 Recommended Practice for the Classification of Flammable "
    "Liquids, Gases, or Vapors and of Hazardous (Classified) Locations for "
    "Electrical Installations in Chemical Process Areas",
    "NFPA 499 Recommended Practice for the Classification of Combustible "
    "Dusts and of Hazardous (Classified) Locations for Electrical "
    "Installations in Chemical Process Areas",
]

REFS_WEB_VI = [
    "www.isa.org",
    "www.iec.ch",
    "www.nfpa.org",
]

REFS_BOOKS_VI = [
    "Electrical Instruments in Hazardous Locations, do ISA xuất bản.",
    "Schram, P.J. and M. W. Earley. Electrical Installations in Hazardous "
    "Locations. NFPA, 1998.",
    "McMillan, Alan. Electrical Installations in Hazardous Areas. "
    "Butterworth-Heinemann, 1998.",
]

REFS_ISA_EN = [
    "ANSI/ISA-12.01.01-1999 - Definitions and Information Pertaining to "
    "Electrical Instruments in Hazardous (Classified) Locations",
    "ISA-TR12.2-1995 - Intrinsically Safe System Assessment Using the Entity "
    "Concept",
    "ISA-RP12.2.02-1996 - Recommendations for the Preparation, Content, and "
    "Organization of Intrinsic Safety Control Drawings",
    "ANSI/ISA-TR12.24.01-1998 (IEC 60079-10 Mod) - Recommended Practice for "
    "Classification of Locations for Electrical Installations Classified as "
    "Class I, Zone 0, Zone 1, or Zone 2",
]

REFS_IEC_EN = [
    "IEC 60079-10 Electrical apparatus for explosive gas atmospheres - "
    "Part 10: Classification of hazardous areas",
    "IEC 60079-17 Electrical apparatus for explosive gas atmospheres - "
    "Part 17: Inspection and maintenance of electrical installations in "
    "hazardous areas (other than mines)",
    "IEC 61285 Industrial-process control - Safety of analyser houses",
    "IEC 61779-6 Electrical apparatus for the detection and measurement of "
    "flammable gases - Part 6: Guide for the selection, installation, use and "
    "maintenance of apparatus for the detection and measurement of "
    "flammable gases",
]

REFS_NFPA_EN =[
    "NFPA 70 National Electrical Code®",
    "NFPA 70B Recommended Practice for Electrical Equipment Maintenance",
    "NFPA 70E Standard for Electrical Safety in the Workplace",
    "NFPA 496 Standard for Purged and Pressurized Enclosures for Electrical "
    "Equipment",
    "NFPA 497 Recommended Practice for the Classification of Flammable "
    "Liquids, Gases, or Vapors and of Hazardous (Classified) Locations for "
    "Electrical Installations in Chemical Process Areas",
    "NFPA 499 Recommended Practice for the Classification of Combustible "
    "Dusts and of Hazardous (Classified) Locations for Electrical "
    "Installations in Chemical Process Areas",
]

REFS_WEB_EN = [
    "www.isa.org",
    "www.iec.ch",
    "www.nfpa.org",
]

REFS_BOOKS_EN = [
    "Electrical Instruments in Hazardous Locations, published by ISA.",
    "Schram, P.J. and M. W. Earley. Electrical Installations in Hazardous "
    "Locations. NFPA, 1998.",
    "McMillan, Alan. Electrical Installations in Hazardous Areas. "
    "Butterworth-Heinemann, 1998.",
]


def body_vi():
    b = []

    b.append(h4("22.3.3 Lựa chọn thiết bị", "22.3.3 Selection of Apparatus"))
    b.append(p("Sau khi phân loại của một địa điểm đã được xác lập, thường là "
               "trong giai đoạn thiết kế nhà máy, ta có thể lựa chọn thiết bị "
               "điện an toàn để sử dụng tại địa điểm đó."))
    b.append(p("Hình 22-1 cho thấy các loại bảo vệ chống cháy khí và hơi thường "
               "dùng cùng phạm vi áp dụng của chúng. Ex d, Ex p, v.v. là các "
               "ký hiệu của Ủy ban Kỹ thuật Điện Quốc tế (IEC) cho loại bảo vệ "
               "đó; chúng cũng được công nhận trong NEC (ký hiệu AEx) và Bộ "
               "luật Điện Canada (ký hiệu Ex hoặc EEx) để ghi nhãn thiết bị "
               "dùng trong các vùng khác nhau."))
    b.append(p("Bảng 22-2 mô tả khái niệm bảo vệ, các đặc tính cấu tạo nổi bật "
               "của từng Loại bảo vệ, và những khía cạnh sử dụng an toàn riêng "
               "của từng loại. Để bảo đảm sử dụng an toàn bất kỳ Loại bảo vệ "
               "nào, người dùng phải lắp đặt theo hướng dẫn đi kèm thiết "
               "bị—đặc biệt về bảo vệ khỏi môi trường, va đập, rung động và, "
               "khi có quy định, tiếp địa và liên kết. Người dùng phải kiểm "
               "tra việc lắp đặt đủ thường xuyên để bảo đảm tính nguyên vẹn "
               "của vỏ và tính liên tục của tiếp địa và liên kết không bị "
               "suy giảm do tai nạn hay tác động của môi trường."))
    b.append(T.protection_concept("vi"))
    b.append(p("Tất cả kỹ thuật bảo vệ được nhắc đến trong Hình 22-1 và Bảng "
               "22-2, trừ an toàn nội tại và kết cấu Type n hoặc Division 2 "
               "giới hạn năng lượng, đều hướng theo thiết bị (device "
               "oriented). Về nguyên tắc, người dùng mua thiết bị, mở hộp và "
               "lắp đặt theo hướng dẫn lắp đặt cùng quy chuẩn lắp đặt áp "
               "dụng—NEC hoặc CEC ở Bắc Mỹ. An toàn nội tại và thiết kế giới "
               "hạn năng lượng cho các ứng dụng Div. 2/Zone 2 thì hướng theo "
               "hệ thống (system oriented). Hình 22-2 minh họa một hệ thống "
               "an toàn nội tại. Thảo luận về hệ thống giới hạn năng lượng cho "
               "Division 2/Zone 2 sẽ dựa trên sơ đồ tương tự."))
    b.append(fig(2, F.fig_f222()))
    b.append(p("Thiết bị an toàn nội tại được cấu thành hoàn toàn từ các mạch "
               "an toàn nội tại. Có thể mô tả thiết bị bằng điện áp lớn nhất, "
               "dòng điện lớn nhất và công suất lớn nhất có thể đặt vào các "
               "cực của nó, cùng điện dung, độ tự cảm hoặc, tùy chọn, tỷ số "
               "độ tự cảm trên điện trở (L/R) nhìn vào từ các cực. Hình 22-2 "
               "chỉ thể hiện một cặp cực. Có thể có nhiều cặp cực, mỗi cặp "
               "phải được đặc trưng bằng các giá trị đã nêu. Khi có hai ký "
               "hiệu, ký hiệu thứ nhất phổ biến trong các tiêu chuẩn quốc tế; "
               "ký hiệu thứ hai phổ biến ở Bắc Mỹ, dù cả hai đều được phép. "
               "Thiết bị liên kết chứa cả mạch an toàn nội tại và mạch không "
               "an toàn nội tại. Nếu các mạch không an toàn nội tại được bảo "
               "vệ bằng kỹ thuật khác, thiết bị có thể đặt tại vị trí nguy "
               "hiểm; nếu không, thiết bị phải đặt ở vị trí không phân loại."))
    b.append(p("Các thông số ở phía an toàn nội tại gồm: Ui hoặc Vmax – điện áp "
               "đặt vào an toàn tối đa; Ii hoặc Imax – dòng điện vào an toàn "
               "tối đa; Pi hoặc Pmax – công suất vào tối đa; Ci – điện dung "
               "tương đương tổng nhìn thấy tại cực vào; Li – độ tự cảm tương "
               "đương tổng nhìn thấy tại cực vào; Li/Ri – tỷ số hiệu dụng "
               "giữa độ tự cảm và điện trở tại cực vào. Ở phía thiết bị liên "
               "kết: Uo hoặc Voc – điện áp mạch hở tối đa; Io hoặc Isc – dòng "
               "ra tối đa; Po – công suất có thể cung cấp tối đa; Ca hoặc Co "
               "– điện dung tối đa được phép nối vào; La hoặc Lo – độ tự cảm "
               "tối đa được phép nối vào; La/Ra hoặc Lo/Ro – tỷ số tối đa được "
               "phép giữa độ tự cảm và điện trở trong mạch được nối. Các cực "
               "an toàn nội tại được đặc trưng bằng điện áp, dòng điện và "
               "công suất lớn nhất có thể cung cấp tại cực, cùng giá trị "
               "tối đa của điện dung, độ tự cảm và, tùy chọn, tỷ số L/R có thể "
               "nối an toàn vào các cực. Các cực không an toàn nội tại được "
               "đặc trưng bằng điện áp định mức lớn nhất có thể đặt vào "
               "chúng. Điện áp này, Um trong Hình 22-2, thường là 250V dc or "
               "rms đối với thiết bị nối vào lưới điện, nhưng có thể là 24V "
               "hoặc điện áp thấp khác đối với thiết bị khác."))
    b.append(p("Trong trường hợp trước, thiết kế dựa trên một dòng điện dự "
               "kiến tối thiểu nhất định có sẵn từ lưới điện. Trong trường hợp "
               "sau, việc đánh giá được thực hiện với giả định có mặt điện áp "
               "thấp, nhưng chứng thư hoặc sơ đồ điều khiển có thể yêu cầu "
               "điện áp 24V được cấp từ một máy biến áp bảo vệ, chế tạo theo "
               "các quy định của tiêu chuẩn. Mục đích của yêu cầu này là bảo "
               "đảm máy biến áp—vốn không thuộc thiết bị được chứng nhận—có "
               "chất lượng chế tạo sao cho xác suất sự cố làm xuất hiện điện "
               "áp cao hơn 24V tại các cực giảm xuống mức chấp nhận được. Ở "
               "các quốc gia theo mô hình IEC, thiết bị thường được chứng nhận "
               "như một thực thể (entity), không xét đến thiết kế cụ thể của "
               "thiết bị khác mà nó nối cùng trong hệ thống."))
    b.append(p("Thiết bị an toàn nội tại được xác định bằng các thông số chỉ "
               "ra trong Hình 22-2. Về nguyên tắc, dùng các thông số này để "
               "chọn thiết bị cho hệ thống rất đơn giản nếu thiết bị an toàn "
               "nội tại là thiết bị hai cực: chỉ cần bảo đảm Uo và Io bằng "
               "hoặc nhỏ hơn Ui và Ii; và Li cùng Ci bằng hoặc nhỏ hơn Lo và "
               "Co. Nếu thiết bị an toàn nội tại là thiết bị hai dây và cả "
               "hai dây đều cách ly với đất, phải lắp một thiết bị liên kết "
               "(barrier) trên mỗi dây. Ở Bắc Mỹ, hiện nhà sản xuất thiết bị "
               "an toàn nội tại hoặc thiết bị liên kết phải cung cấp “sơ đồ "
               "điều khiển” (control drawing) nêu chi tiết các cách nối được "
               "phép và mọi yêu cầu lắp đặt đặc thù của thiết bị đó. Sơ đồ "
               "điều khiển này được cơ quan chứng nhận thẩm định và xác nhận "
               "như một phần của việc kiểm tra sản phẩm."))
    b.append(p("Các tiêu chuẩn theo mô hình IEC định nghĩa hai mức bảo vệ an "
               "toàn nội tại: thiết bị mức bảo vệ ia và thiết bị mức bảo vệ "
               "ib. Thiết bị mức bảo vệ ia, phù hợp cho Zone 0, sẽ không gây "
               "cháy khi các giá trị tối đa cho phép được đặt vào các cực của "
               "nó:"))
    b.append(ul([
        "trong vận hành bình thường, với việc áp dụng các lỗi không đếm được "
        "(non-countable faults) tạo điều kiện khắc nghiệt nhất;",
        "trong vận hành bình thường, với việc áp dụng một lỗi đếm được "
        "(countable fault) và các lỗi không đếm được tạo điều kiện khắc "
        "nghiệt nhất; và",
        "trong vận hành bình thường, với việc áp dụng hai lỗi đếm được và các "
        "lỗi không đếm được tạo điều kiện khắc nghiệt nhất.",
    ]))
    b.append(p("Vận hành bình thường nghĩa là thiết bị phù hợp với quy cách "
               "thiết kế do nhà sản xuất cung cấp và được dùng trong các giới "
               "hạn điện, cơ khí và môi trường do nhà sản xuất quy định. Vận "
               "hành bình thường cũng gồm hở mạch, ngắn mạch và nối đất các "
               "dây dẫn bên ngoài tại các điểm đấu nối."))
    b.append(p("Khi đánh giá hoặc thử nghiệm cháy do tia lửa, hệ số an toàn áp "
               "dụng cho điện áp hoặc dòng điện là 1.5 trong điều kiện a và b, "
               "và 1.0 trong điều kiện c. (Các hệ số này đúng ra nên gọi là "
               "“hệ số thử nghiệm”. Độ an toàn thực sự của an toàn nội tại nằm "
               "ở việc dùng thiết bị thử nghiệm nhạy của IEC để cố gây cháy "
               "hỗn hợp dễ bắt lửa nhất của khí thử bằng hàng trăm tia lửa. "
               "Sự kết hợp điều kiện này khắc nghiệt hơn nhiều so với bất kỳ "
               "điều kiện nào có thể xảy ra trong thực tế.)"))
    b.append(p("Các tiêu chuẩn thiết kế an toàn nội tại của Bắc Mỹ tương "
               "đương với an toàn nội tại ia."))
    b.append(p("Thiết bị mức bảo vệ ib, phù hợp cho Zone 1, được đánh giá hoặc "
               "thử nghiệm trong các điều kiện a và b nêu trên, với hệ số an "
               "toàn trên điện áp hoặc dòng điện là 1.5 trong cả điều kiện a "
               "và b."))
    b.append(p("Có khả năng thiết bị mức bảo vệ ic—tương đương và thay thế cho "
               "Loại bảo vệ nL, phù hợp dùng trong Zone 2—sẽ được chuẩn hóa."))
    b.append(p("Hình 22-3 cho thấy các mạch an toàn nội tại hai dây điển "
               "hình, có nối đất và không nối đất. Hình 22-3 minh họa nguyên "
               "tắc: mỗi dây dẫn không nối đất đi vào vị trí Division 1/Zone 0 "
               "hoặc Zone 1—trong trường hợp này là nơi đặt bộ phát hoặc bộ "
               "chuyển đổi—phải được bảo vệ khỏi điện áp và dòng điện không "
               "an toàn bằng thiết bị liên kết phù hợp. Các hộp có ba cực biểu "
               "diễn các barrier, tức cụm bảo vệ được chứng nhận độc lập, đã "
               "được chứng nhận và định mức theo tiêu chuẩn quốc gia. Thiết "
               "bị không an toàn nội tại nối tới barrier chỉ cần phù hợp với "
               "vị trí lắp đặt của chúng và không được chứa điện áp cao hơn "
               "định mức Um của barrier."))
    b.append(fig(3, F.fig_f223()))
    b.append(p("Nhiều barrier là thụ động, gồm điện trở hạn dòng và diode hạn "
               "áp được cấu hình và dự phòng phù hợp để đáp ứng yêu cầu của "
               "tiêu chuẩn. Một số khác có hạn dòng hoặc hạn áp chủ động. Cả "
               "hai loại đều có thể kết hợp với mạch khác để điều chỉnh điện "
               "áp, xử lý tín hiệu, v.v. Người dùng nên làm theo khuyến nghị "
               "của nhà sản xuất thiết bị an toàn nội tại trong sơ đồ điều "
               "khiển, hoặc trao đổi với nhà cung cấp barrier về lựa chọn "
               "barrier phù hợp; họ đều có cấu hình đã được chứng minh cho "
               "nhiều thiết bị lắp tại hiện trường."))

    b.append(h4("22.4 Thiết bị dùng ở nơi có thể có bụi dễ cháy",
                "22.4 Equipment for Use in Locations Where Combustible Dust "
                "May be Present"))
    b.append(p("Bảng 22-3 minh họa các phương pháp được chấp thuận năm 2005 để "
               "dùng tại các vị trí Class II trong NEC. Việc định nghĩa Zone "
               "20, 21 và 22 trong Bộ luật Điện Canada hiện vẫn đang chờ."))
    b.append(T.class_ii_methods("vi"))
    b.append(p("Kết cấu chống cháy bụi (dust ignitionproof) được thiết kế và "
               "thử nghiệm để bảo đảm không có bụi lọt vào trong điều kiện thử "
               "xoáy, đồng thời thiết bị được chu trình hóa để tạo sụt áp hút "
               "bụi vào bên trong vỏ. Độ tăng nhiệt của bề mặt vỏ được xác "
               "định sau khi một lớp bụi dày đã tích tụ trên vỏ. Kết cấu kín "
               "bụi (dust tight) có thể được hoặc không được thử nghiệm bởi "
               "bên thứ ba. Nếu có, phép thử về cơ bản giống như trên, nhưng "
               "thiết bị chỉ được chu trình hóa một lần trong phép thử bụi."))
    b.append(p("Trong thực hành châu Âu, người dùng có trách nhiệm xác định "
               "nhiệt độ bề mặt thiết bị trong điều kiện tích tụ bụi dự kiến "
               "thấp hơn an toàn so với nhiệt độ bắt lửa của loại bụi liên "
               "quan. Tiêu chuẩn vỏ thiết bị phản ánh sự khác biệt này. Tiêu "
               "chuẩn IEC về vỏ thiết bị ban đầu đã chuẩn hóa kết cấu của cả "
               "hai thực hành. Thực hành A (Practice A) tương tự vỏ chống cháy "
               "bụi và kín bụi của Mỹ. Thực hành B (Practice B) là thực hành "
               "châu Âu, trong đó vỏ dùng "
               "cho Zone 21 được thử trong chân không để đạt mức kín bụi, tức "
               "cấp bảo vệ IP6X. Vỏ dùng cho Zone 22 được phép có một ít bụi "
               "lọt vào, nhưng không đủ làm suy giảm chức năng hoặc giảm mức "
               "an toàn. Tuy nhiên, dự kiến trong tương lai gần sẽ có sự hài "
               "hòa lớn hơn giữa các thực hành."))
    b.append(p("Các khuyến nghị do IEC thông qua năm 2004 được tóm tắt trong "
               "Bảng 22-4."))
    b.append(T.iec_recommendations("vi"))
    b.append(p("Tiếp tố D (suffix D) sau ký hiệu của Loại bảo vệ chỉ phiên bản "
               "của kỹ thuật đó dùng cho bụi, đôi khi với yêu cầu giảm nhẹ về "
               "kết cấu và thử nghiệm. Ký hiệu “t” (symbol t) chỉ Bảo vệ bằng "
               "vỏ (Protection by Enclosure), về cơ bản là kết cấu kín bụi "
               "hoặc chống cháy bụi; các tiếp tố A và B (suffixes A and B) như "
               "đã thảo luận ở trên. Nhiều khả năng "
               "tiêu chuẩn IEC và Hoa Kỳ về phân loại khu vực và lựa chọn "
               "thiết bị trong khu vực có bụi sẽ ngày càng thống nhất hơn "
               "trong những năm tới."))

    b.append(h4("22.4.1 Nhãn cho biết đặc tính của thiết bị",
                "22.4.1 The Label Tells about the Device"))
    b.append(p("Ở Bắc Mỹ, thiết bị dùng trong Division 1 hoặc 2 được ghi nhãn "
               "với Class và Group mà nó được phê duyệt. Thiết bị có thể được "
               "ghi nhãn Division 1, nhưng phải được ghi nhãn Division 2 nếu "
               "chỉ phù hợp cho Div. 2. Mã nhiệt độ, được thảo luận dưới đây, "
               "cũng được thể hiện."))
    b.append(p("Ví dụ:"))
    b.append(ul([
        "Class I, Groups A-C, Division 1 T4",
        "Class I, Groups C, D, Division 2 T6",
    ]))
    b.append(p("Ngoài ra, thiết bị được phê duyệt cho Class I, Division 1 hoặc "
               "Division 2 cũng có thể được ghi nhãn thêm bằng Class, Zone, "
               "Gas Group và mã nhiệt độ. Với các ví dụ trên, nhãn bổ sung "
               "sẽ là:"))
    b.append(ul([
        "Class I, Zone 1, IIC, T4",
        "Class I. Zone 2, IIA, T6",
    ]))
    b.append(p("Tại Hoa Kỳ, thiết bị được phê duyệt đặc biệt để dùng trong Zone "
               "0, Zone 1 hoặc Zone 2 phải được ghi nhãn với Class, Zone, "
               "AEx, ký hiệu của phương pháp bảo vệ, nhóm khí áp dụng và mã "
               "nhiệt độ."))
    b.append(ul([
        "Class I, Zone 0 AEx ia IIC, T4",
        "Class I, Zone 1 AEx m IIC, T6",
    ]))
    b.append(p("Tại Canada, nhãn Class và Zone là tùy chọn, và AEx được thay "
               "bằng Ex hoặc EEx—lần lượt là ký hiệu của thiết bị được bảo vệ "
               "chống cháy nổ phù hợp với tiêu chuẩn IEC và CENELEC. Ở các "
               "quốc gia chỉ dùng hệ thống phân loại theo zone, chỉ cần các "
               "nhãn như dưới đây:"))
    b.append(ul([
        "Ex ia IIC, T4",
        "EEx ia IIC, T4",
    ]))
    b.append(p("Nếu dùng nhiều hơn một Loại bảo vệ, tất cả ký hiệu đều được "
               "thể hiện, tức là Ex d e mb IIC, T4."))
    b.append(p("Ngoài các nhãn liên quan trực tiếp đến bảo vệ chống cháy nổ, "
               "nhãn thiết bị thường còn cung cấp thông tin bổ sung như:"))
    b.append(ul([
        "Tên và địa chỉ của nhà sản xuất.",
        "Cấp bảo vệ do vỏ thiết bị cung cấp: xếp hạng vỏ NEMA hoặc CSA ở Bắc "
        "Mỹ, hoặc mã IP tại các quốc gia theo mô hình IEC.",
        "Ký hiệu của cơ quan chứng nhận và số hiệu tài liệu phê duyệt.",
        "Các định mức về điện áp, dòng điện và công suất.",
        "Các định mức áp suất, nếu có.",
    ]))
    b.append(p("Nếu thiết bị được cơ quan phê duyệt được công nhận chứng nhận, "
               "người dùng có thể yên tâm rằng thiết bị an toàn khi được lắp "
               "đặt và sử dụng theo hướng dẫn do nhà sản xuất cung cấp. Điều "
               "kiện sử dụng và hướng dẫn lắp đặt có thể được đưa vào bằng "
               "tham chiếu trong tài liệu chứng nhận hoặc trong bản vẽ do nhà "
               "sản xuất cung cấp. Trong mọi trường hợp, điều cốt yếu là "
               "người dùng phải lắp đặt thiết bị theo quy chuẩn địa phương "
               "(local codes), vận hành trong giới hạn nguồn và tải điện đã "
               "quy định cũng như trong điều kiện nhiệt độ môi trường định "
               "mức (rated ambient conditions)."))

    b.append(h4("22.5 Để biết thêm thông tin", "22.5 For More Information"))
    b.append(p("Rất ít người dùng cần thêm chi tiết về bảo vệ chống nguy cơ "
               "cháy và điện giật được tích hợp trong thiết bị họ mua, nhưng "
               "ai muốn tìm hiểu sâu hơn có thể tham khảo tài liệu do các ủy "
               "ban tiêu chuẩn ISA-SP82, Electrical and Electronic "
               "Instrumentation, và Ủy ban Kỹ thuật IEC 66 xây dựng. ISA-SP82 "
               "đã xây dựng ANSI/ISA-82.02.01-2004 (IEC 61010-1 Mod) - Safety "
               "Requirements for Electrical Equipment for Measurement, "
               "Control, and Laboratory Use, còn nhóm IEC đã xây dựng IEC "
               "61010 - Safety Requirements for Electrical Equipment for "
               "Measurement, Control, and Laboratory Use. Tuy nhiên, hiểu "
               "biết rộng hơn về phân loại khu vực và các loại bảo vệ sẽ giúp "
               "ích cho việc sử dụng thiết bị an toàn tại các vị trí được "
               "phân loại."))
    b.append(p("Các ấn phẩm của ISA-SP12, Electrical Equipment for Hazardous "
               "Locations, gồm ANSI/ISA-60079-0 (12.00.01)-2005 - Electrical "
               "Apparatus for Use in Class I, Zones 0, 1 &amp; 2 Hazardous "
               "(Classified) Locations. Loạt tài liệu này gồm thông tin về "
               "thiết kế và sử dụng thiết bị điện tại các vị trí được phân "
               "loại, cũng như các phiên bản Hoa Kỳ của tiêu chuẩn IEC cho "
               "các Loại bảo vệ đã thảo luận ở trên."))
    b.append(p("Ấn phẩm của IEC là nền tảng của số lượng tiêu chuẩn quốc gia "
               "ngày càng lớn tại các nước thành viên IEC; phiên bản địa "
               "phương có thể mua từ cơ quan thành viên IEC của quốc gia đó."))
    b.append(p("Sau đây là danh sách các tiêu chuẩn về sử dụng và ứng dụng "
               "thiết bị điện hơn là về thiết kế:"))
    b.append(p("<b>ISA</b>"))
    b.append(refs(REFS_ISA_VI))
    b.append(p("<b>IEC</b>"))
    b.append(refs(REFS_IEC_VI))
    b.append(p("<b>National Fire Protection Association</b>"))
    b.append(refs(REFS_NFPA_VI))
    b.append(p("<b>Trang web</b>"))
    b.append(refs(REFS_WEB_VI))
    b.append(p("Nhiều nhà sản xuất cung cấp tài liệu miễn phí, thường có thể "
               "xem trên trang web của họ, để thảo luận các chủ đề của bài "
               "viết này."))
    b.append(p("Để tìm hiểu sâu về cơ sở khoa học đằng sau các loại bảo vệ, "
               "lịch sử phát triển của chúng, cũng như thiết kế, lắp đặt và "
               "kiểm tra các lắp đặt, có thể tham khảo cuốn Electrical "
               "Instruments in Hazardous Locations, do ISA xuất bản."))
    b.append(p("Để thảo luận về việc lắp đặt thiết bị, xem:"))
    b.append(p("<b>Sách</b>"))
    b.append(refs(REFS_BOOKS_VI))
    b.append(p("Lời cảm ơn: Tác giả xin trân trọng cảm ơn William G. Lawrence, "
               "P.E., Chuyên gia Kỹ thuật Cấp cao về Vị trí Nguy hiểm, FM "
               "Approvals, vì nhiều đóng góp quý báu giúp nâng cao độ chính "
               "xác của bài viết này."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("22.3.3 Selection of Apparatus"))
    b.append(p("Once the classification of a location has been established, "
               "usually during plant design, one can select electrical "
               "apparatus which is safe to use in that location."))
    b.append(p("Figure 22-1 shows the types of protection against ignition of "
               "gases and vapors in common use, and their applicability. Ex d, "
               "Ex p, etc. are the International Electrotechnical Commission "
               "(IEC) designations for that type of protection, which are also "
               "recognized in the NEC (denoted AEx) and Canadian Electrical "
               "Code (denoted Ex or EEx) for marking apparatus for use in the "
               "several zones."))
    b.append(p("Table 22-2 describes the protection concept, salient "
               "construction features of each Type of Protection, and aspects "
               "of safe use specific to that Type of Protection. To ensure "
               "safe use of any Type of Protection, the user must install per "
               "instructions that accompany the apparatus—especially with "
               "regard to protection from the environment, shock, vibration, "
               "and, where specified, grounding and bonding. The user must "
               "inspect the installation frequently enough to ensure the "
               "integrity of the enclosure, and continuity of grounding and "
               "bonding, has not become impaired by accident or environmental "
               "attack."))
    b.append(T.protection_concept("en"))
    b.append(p("All the protection techniques referred to in Figure 22-1 and "
               "Table 22-2, except intrinsic safety and energy limited Type n "
               "or Division 2 constructions, are device oriented. In "
               "principle, a user purchases the equipment, opens the box, and "
               "installs in accordance with the installation instructions and "
               "the applicable installation code—the NEC or CEC in North "
               "America. Intrinsic safety and energy limited design for Div. "
               "2/Zone 2 applications are system oriented. Figure 22-2 "
               "illustrates an intrinsically safe system. A discussion of an "
               "energy limited system for Division 2/Zone 2 would be based on "
               "a similar diagram."))
    b.append(fig(2, F.fig_f222()))
    b.append(p("Intrinsically safe apparatus is composed entirely of "
               "intrinsically safe circuits. It can be described in terms of "
               "the maximum voltage, maximum current, and maximum power which "
               "may be impressed on its terminals; and, by the effective "
               "capacitance, inductance, or optionally, inductance to "
               "resistance (L/R) ratio, which can be seen looking into the "
               "terminals. Figure 22-2 shows only a single pair of terminals. "
               "There may be multiple pairs of terminals, each of which must "
               "be characterized by the characteristic values noted. The first "
               "symbol when two are shown is common in international "
               "standards. The second is common in North America, though both "
               "are permitted. Associated apparatus contains circuits that "
               "are intrinsically safe and circuits that are not intrinsically "
               "safe. If the nonintrinsically safe circuits are protected by "
               "some other technique, the apparatus may be located in a "
               "hazardous location. Otherwise, it must be located in an "
               "unclassified location."))
    b.append(p("At the intrinsically safe terminals: Ui or Vmax – max. safe "
               "applied voltage; Ii or Imax – max. safe input current; Pi or "
               "Pmax – max. power input; Ci – total equivalent capacitance "
               "seen at input terminals; Li – total equivalent inductance seen "
               "at input terminals; Li/Ri – effective ratio of inductance to "
               "resistance at input terminals. At the associated apparatus: Uo "
               "or Voc – max. open circuit voltage; Io or Isc – max. output "
               "current; Po – max. deliverable power; Ca or Co – maximum "
               "permitted connected capacitance; La or Lo – maximum permitted "
               "connected inductance; La/Ra or Lo/Ro – maximum permitted ratio "
               "of inductance to resistance in connected circuit. The "
               "intrinsically safe terminals are characterized by the maximum "
               "voltage, maximum current, and maximum power which can be "
               "delivered at the terminals, and the maximum values of "
               "capacitance, inductance, and optionally, L/R ratio, which may "
               "be connected safely to the terminals. Nonintrinsically safe "
               "terminals are characterized by the maximum rated voltage that "
               "may be applied to them. This voltage, Um, in Figure 22-2, is "
               "usually 250V dc or rms for equipment for connection to the "
               "power line, but it could be 24V or other low voltage for other "
               "equipment."))
    b.append(p("In the former case, the design will be based on some minimum "
               "prospective current available from the power line. In the "
               "latter case, the assessment is carried out assuming presence "
               "of the low voltage, but the certificate or control drawing may "
               "demand that the 24V be supplied from a protective transformer, "
               "constructed in accordance with the provisions of the standard. "
               "The intent of this mandate is to ensure that the transformer, "
               "which is not a part of the certified apparatus, is of a quality "
               "of construction that will reduce to an acceptably low value "
               "the probability that its failure allows a voltage higher than "
               "24V to appear at the terminals. In countries following the IEC "
               "pattern, apparatus is usually certified as an entity, without "
               "regard to the specific design of the other apparatus to which "
               "it is connected in a system."))
    b.append(p("Intrinsically safe apparatus is defined by the parameters "
               "indicated in Figure 22-2. In principle, the use of these "
               "parameters to select devices to be used in a system is "
               "straightforward if the intrinsically safe device is a "
               "two-terminal device. It is only necessary to ensure that Uo "
               "and Io are equal to or less than Ui and Ii; and, that Li, and "
               "Ci, are equal to or smaller than Lo and Co. If the "
               "intrinsically safe apparatus is a two-wire device, and both "
               "wires are isolated from ground, an associated apparatus "
               "(barrier) must be installed in each wire. In North America it "
               "has now become a requirement on the manufacturer of the "
               "intrinsically safe or associated apparatus to provide a "
               "“control drawing” which provides the details of the "
               "permissible interconnections and any special installation "
               "requirements peculiar to that apparatus. This control drawing "
               "is assessed and verified by the certifying agency as part of "
               "its examination of the product."))
    b.append(p("Standards following the IEC pattern define two levels of "
               "protection of intrinsic safety: level of protection ia "
               "apparatus and level of protection ib apparatus. Level of "
               "protection ia apparatus, suitable for Zone 0, will not cause "
               "ignition when the maximum permitted values are applied to its "
               "terminals:"))
    b.append(ul([
        "in normal operation with application of those non-countable faults "
        "which give the most onerous condition;",
        "in normal operation with application of one countable fault and those "
        "non-countable faults which give the most onerous condition; and",
        "in normal operation with application of two countable faults and "
        "those non-countable faults which give the most onerous condition.",
    ]))
    b.append(p("Normal operation means that the apparatus conforms to the "
               "design specification supplied by the manufacturer, and is used "
               "within electrical, mechanical, and environmental limits "
               "specified by the manufacturer. Normal operation also includes "
               "open circuiting, shorting, and grounding of external wiring at "
               "connection facilities."))
    b.append(p("When assessing or testing for spark ignition, the safety "
               "factors to be applied to voltage or current are 1.5 in "
               "conditions a and b, and 1.0 in condition c. (These factors "
               "should properly be called “test factors.” The real safety of "
               "intrinsic safety is inherent in the use of the sensitive IEC "
               "apparatus to attempt to ignite the most easily ignitable "
               "mixture of the test gas with hundreds of sparks. This "
               "combination of conditions is many times more onerous than any "
               "likely to occur in practice.)"))
    b.append(p("North American Intrinsic Safety design standards are "
               "equivalent to ia intrinsic safety."))
    b.append(p("Level of protection ib apparatus, suitable for Zone 1, is "
               "assessed or tested under the conditions of a and b above, with "
               "a safety factor on voltage or current of 1.5 in the condition "
               "of a and b."))
    b.append(p("It is likely that Level of protection ic apparatus, equivalent "
               "to and replacing Type of Protection nL, suitable for use in "
               "Zone 2, will be standardized."))
    b.append(p("Figure 22-3 shows typical grounded and ungrounded two wire "
               "intrinsically safe circuits. Figure 22-3 illustrates the "
               "principle that every ungrounded conductor entering the "
               "Division 1/Zone 0, or 1 location in this case where the "
               "transmitter or transducer is located, must be protected "
               "against unsafe voltage and current by appropriate associated "
               "apparatus. The boxes with three terminals represent barriers, "
               "independently certified protective assemblies, certified and "
               "rated according to the national standard. Nonintrinsically "
               "safe devices connected to the barrier need only be suitable "
               "for their location, and must not contain voltages higher than "
               "the Um rating of the barrier."))
    b.append(fig(3, F.fig_f223()))
    b.append(p("Many barriers are passive, consisting of current limiting "
               "resistors and voltage limiting diodes in appropriate "
               "configuration and redundancy to meet the requirements of the "
               "standard. Others have active current or voltage limiting. Both "
               "types may be combined with other circuitry for regulating "
               "voltages, processing signals, etc. The user should follow the "
               "recommendation of the intrinsically safe apparatus manufacturer "
               "in the control drawing, or discuss the selection of appropriate "
               "barriers with the barrier vendor, all of whom have proven "
               "configurations for many field mounted devices."))

    b.append(h4("22.4 Equipment for Use in Locations Where Combustible Dust "
                "May be Present"))
    b.append(p("Table 22-3 illustrates the methods approved in 2005 for use in "
               "Class II locations in the NEC. Definition of Zones 20, 21, and "
               "22 in the Canadian Electrical Code is pending."))
    b.append(T.class_ii_methods("en"))
    b.append(p("Dust ignitionproof construction is designed and tested to "
               "ensure no entry of dust under swirling test conditions while "
               "cycling equipment to create a pressure drop to draw dust into "
               "the enclosure. Temperature rise of the enclosure surface is "
               "determined after a thick layer of dust has accumulated on the "
               "enclosure. Dust tight construction may or may not be tested by "
               "a third party. If so, the test is essentially the same, but the "
               "equipment is cycled only once during the dust test."))
    b.append(p("In European practice the user has responsibility for "
               "determining that equipment surface temperature under the "
               "expected accumulation of dust is safely below the ignition "
               "temperature of the dust involved. Equipment enclosure standards "
               "reflect this difference. The IEC standard for enclosures "
               "originally standardized constructions of both practices. "
               "Practice A is similar to American dust ignitionproof and dust "
               "tight enclosure. Practice B is European, in which enclosures "
               "for Zone 21 are tested under vacuum to be dust tight, i.e., "
               "degree of protection IP6X. Enclosures for Zone 22 are permitted "
               "to have entry of some dust, but not enough to impair function "
               "or decrease safety. However, it is expected that, in the near "
               "future, there will be greater harmonization of practice."))
    b.append(p("The recommendations adopted by IEC in 2004 are summarized in "
               "Table 22-4."))
    b.append(T.iec_recommendations("en"))
    b.append(p("The suffix D after the symbol for Type of Protection indicates "
               "the version of that technique intended for use with dusts, "
               "sometimes with reduced construction and test requirements. The "
               "symbol t refers to Protection by Enclosure, essentially "
               "dust tight or dust ignitionproof construction, and suffixes A "
               "and B are as discussed above. It is likely that IEC and U.S. "
               "standards for area classification and equipment selection in "
               "dusty areas will grow in closer agreement in the coming years."))

    b.append(h4("22.4.1 The Label Tells about the Device"))
    b.append(p("In North America, apparatus for use in Division 1 or 2 is "
               "marked with the Class and Group for which it is approved. It "
               "may be marked Division 1, but must be marked Division 2 if "
               "suitable for Div. 2 only. The temperature code, discussed "
               "below, is also shown."))
    b.append(p("Examples:"))
    b.append(ul([
        "Class I, Groups A-C, Division 1 T4",
        "Class I, Groups C, D, Division 2 T6",
    ]))
    b.append(p("In addition equipment approved for Class I, Division 1 or "
               "Division 2 may also be marked with Class, Zone, Gas Group, and "
               "temperature code. For the above examples the additional marking "
               "would be:"))
    b.append(ul([
        "Class I, Zone 1, IIC, T4",
        "Class I. Zone 2, IIA, T6",
    ]))
    b.append(p("In the United States, apparatus approved for use specifically "
               "for use in Zone 0, Zone 1, or Zone 2 shall be marked with Class, "
               "Zone, AEx, the symbol for the method of protection, the "
               "applicable gas group, and temperature code."))
    b.append(ul([
        "Class I, Zone 0 AEx ia IIC, T4",
        "Class I, Zone 1 AEx m IIC, T6",
    ]))
    b.append(p("In Canada, the Class and Zone markings are optional and AEx is "
               "replaced by Ex or EEx, which are the symbols for "
               "explosion-protected apparatus conforming to IEC and CENELEC "
               "standards, respectively. In countries using only the zone "
               "classification system only marking such as those below are "
               "required."))
    b.append(ul([
        "Ex ia IIC, T4",
        "EEx ia IIC, T4",
    ]))
    b.append(p("If more than one Type of Protection is used, all symbols are "
               "shown: i.e., Ex d e mb IIC, T4."))
    b.append(p("In addition to the markings specifically relevant to explosion "
               "protection, a label will usually also provide additional "
               "information such as:"))
    b.append(ul([
        "Name and address of manufacturer",
        "Degree of protection afforded by the enclosure, NEMA or CSA enclosure "
        "rating in North America, or the IP code in countries following IEC "
        "patterns",
        "Symbol of certifying authority and an approval document number",
        "Voltage, current and power ratings",
        "Pressure ratings, if applicable.",
    ]))
    b.append(p("If equipment is certified by a recognized approval agency, the "
               "user may be assured it is safe if it is installed and used "
               "according to the instructions supplied by the manufacturer. "
               "Conditions of use and installation instructions may be "
               "incorporated by reference in the certification documents or in "
               "drawings provided by the manufacturer. In all cases, it is "
               "essential the user install equipment in accordance with local "
               "codes, and operate it within its electrical supply and load "
               "specifications and rated ambient conditions."))

    b.append(h4("22.5 For More Information"))
    b.append(p("Few users need more detail about the fire and shock hazard "
               "protection that’s built into the equipment they buy, but those "
               "who wish to dig deeper may consult the documents produced by "
               "the standards committees ISA-SP82, Electrical and Electronic "
               "Instrumentation, and IEC Technical Committee 66. ISA-SP82 "
               "developed ANSI/ISA-82.02.01-2004 (IEC 61010-1 Mod) - Safety "
               "Requirements for Electrical Equipment for Measurement, "
               "Control, and Laboratory Use, and the IEC group produced IEC "
               "61010 - Safety Requirements for Electrical Equipment for "
               "Measurement, Control, and Laboratory Use. A broader "
               "understanding of area classification and the types of "
               "protection does, however, aid safe application of equipment in "
               "classified locations."))
    b.append(p("Publications by ISA-SP12, Electrical Equipment for Hazardous "
               "Locations, include ANSI/ISA-60079-0 (12.00.01)-2005 - Electrical "
               "Apparatus for Use in Class I, Zones 0, 1 &amp; 2 Hazardous "
               "(Classified) Locations. That series includes information about "
               "design and use of electrical apparatus for classified "
               "locations, as do the U.S. versions of the IEC standards for "
               "the Types of Protection discussed above."))
    b.append(p("IEC publications form the basis of an increasing number of "
               "national standards of IEC member countries, the local versions "
               "of which can be purchased from the national member body of "
               "IEC."))
    b.append(p("The following is a list of standards addressing use and "
               "application of electrical apparatus rather than design:"))
    b.append(p("<b>ISA</b>"))
    b.append(refs(REFS_ISA_EN))
    b.append(p("<b>IEC</b>"))
    b.append(refs(REFS_IEC_EN))
    b.append(p("<b>National Fire Protection Association</b>"))
    b.append(refs(REFS_NFPA_EN))
    b.append(p("<b>Websites</b>"))
    b.append(refs(REFS_WEB_EN))
    b.append(p("Many manufacturers provide free literature, often viewable on "
               "their Websites, which discuss the subjects of this article."))
    b.append(p("For an in-depth treatment of the science behind the types of "
               "protection and the history of their development, as well as "
               "design, installation, and inspection of installations one can "
               "consult the book Electrical Instruments in Hazardous "
               "Locations, published by ISA."))
    b.append(p("For discussion of installation of apparatus see:"))
    b.append(p("<b>Books</b>"))
    b.append(refs(REFS_BOOKS_EN))
    b.append(p("Acknowledgment: The author is indebted to William G. Lawrence, "
               "P.E., Senior Engineering Specialist, Hazardous Locations, FM "
               "Approvals, for many valuable contributions to improve the "
               "accuracy of this article."))
    return "".join(b)
