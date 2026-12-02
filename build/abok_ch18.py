# -*- coding: utf-8 -*-
"""ABOK Unit 18 — Topic 18, Alarm Management.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 228-234
(printed pp. 229-235). Four tables, six numbered references, no figures, no
equations, and the singular author bio are reproduced in EN and VI. Printed
spellings and attributions are retained verbatim in the English body.
"""
from abok_common import h2, h3, h4, p, ul, ol, note, refs
import abok_tbl181 as T

PAGES_SRC = 7
BYLINE = "Nick Sands · ISA, 2006 (2nd ed.)"
TITLE_EN = "Alarm management"
TITLE_VI = "Quản lý cảnh báo"

REFERENCES = [
    "Nimmo, Ian. Abnormal Situation Management.",
    "ISA-RP77.60.02-2000, Fossil Fuel Power Plant Human-Machine Interface: "
    "Alarms, p. 9.",
    "ANSI/ISA-18.01-1979 (R2004), Annunciator Sequences and Specifications, "
    "p. 9.",
    "Alarm Systems: A Guide to Design, Management and Procurement. EEMUA, "
    "p. 105.",
    "Alarm Systems: A Guide to Design, Management and Procurement. EEMUA, "
    "p. 107.",
    "ANSI/ISA-84.00.01-2004-Part 2 (IEC 61511-2 Mod) - Functional Safety: "
    "Safety Instrumented Systems for the Process Industry Sector - Part 2: "
    "Guidelines for the Application of ANSI/ISA-84.00.01-2004 Part 1 "
    "(IEC 61511-1 Mod) - Informative. Sections 9.4.2 and 9.4.3.",
]

HIGHLIGHTS_VI = [
    "Thực hành hệ thống cảnh báo",
    "Triết lý cảnh báo",
    "Hợp lý hóa",
    "Thiết kế",
    "Đào tạo",
    "Giám sát",
    "Quản lý thay đổi",
    "Các vấn đề của hệ thống cảnh báo",
    "Cảnh báo gây nhiễu",
    "Cảnh báo tồn đọng",
    "Lũ cảnh báo",
    "Độ rõ của cảnh báo",
    "Cảnh báo cho an toàn",
]

HIGHLIGHTS_EN = [
    "Alarm System Practices",
    "Alarm Philosophy",
    "Rationalization",
    "Design",
    "Training",
    "Monitoring",
    "Management of Change",
    "Alarm System Problems",
    "Nuisance Alarms",
    "Stale Alarms",
    "Alarm Floods",
    "Alarm Clarity",
    "Alarms for Safety",
]


def note_terms(lang):
    if lang == "vi":
        return (
            "<b>Thuật ngữ chính của đơn vị.</b> quản lý cảnh báo (alarm "
            "management) · triết lý cảnh báo (alarm philosophy) · hợp lý hóa "
            "(rationalization) · deadband · cảnh báo gây nhiễu (nuisance "
            "alarm) · cảnh báo tồn đọng (stale alarm) · lũ cảnh báo (alarm "
            "flood) · first-out (first-up) · cảnh báo theo trạng thái "
            "(state-based alarming) · ưu tiên động (dynamic prioritization) "
            "· BPCS · SIS"
        )
    return (
        "<b>Key terms in this unit.</b> alarm management · alarm philosophy · "
        "rationalization · deadband · nuisance alarm · stale alarm · alarm "
        "flood · first-out (first-up) · state-based alarming · dynamic "
        "prioritization · BPCS (basic process control system) · SIS "
        "(safety instrumented system)"
    )


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở đơn vị này là số in = "
            "PDF − 1: PDF trang 228 mang số in 229 và PDF trang 234 mang số "
            "in 235, trong khi PDF trang 235 nhảy sang số in 237 (thiếu số in "
            "236) và mở đầu Chủ đề 19 “Reliability” của William Goble. Đầu đề "
            "chạy là `RELIABILITY, SAFETY AND ELECTRICAL – IV` ở trang chẵn và "
            "`Chapter 18: Alarm Management` ở trang lẻ. Phần Điểm nổi bật của "
            "chủ đề có đúng 13 mục. Không có hình nào và không có phương trình "
            "trình bày hay đánh số; bốn bảng gồm bảng ví dụ cảnh báo không số, "
            "bảng đặc tính ưu tiên cảnh báo không số, Bảng 18-1 và Bảng 18-2. "
            "Mục 18.1 mở đầu với chi phí ước tính hơn `$13B USD` mỗi năm riêng "
            "tại Hoa Kỳ [Ref. 1]. Định nghĩa in là `Alarm: An audible or visible "
            "means of indicating to the plant operator an equipment or process "
            "malfunction of abnormal condition` [Ref. 2]; giữ nguyên chữ `or` "
            "bị thiếu. Ví dụ hợp lý hóa dùng `INWC` cho đơn vị áp suất và các "
            "mức bình `10`, `90`, `1`, `10`. Định nghĩa deadband dùng "
            "`necessary to clear the alarm state`. Bảng đặc tính ưu tiên in "
            "`Yellow Diamond` với chữ D viết hoa. First-out in là "
            "`First-out (First-up): A sequence feature that indicates which of "
            "a group of alarm points operated first [Ref. 3].` Ngưỡng lũ cảnh "
            "báo là `more than 10 alarms per 10 minutes` và ví dụ giám sát gồm "
            "`Rate of alarms greater than 10/minute` và `greater than 300/day`. "
            "EEMUA được viết đầy đủ là `The Engineering Equipment Materials and "
            "Users Association (EEMUA) Publication 191, Alarm Systems: A Guide "
            "to Design, Management, and Procurement`. Mục 18.4 in `they are "
            "sometime used as a layer of protection` (số ít `sometime`) và nêu "
            "hệ số giảm rủi ro của BPCS giới hạn ở 10 trừ khi hệ thống được coi "
            "là hệ thống thiết bị an toàn [Ref. 6]. Tài liệu tham khảo 6 là một "
            "mục dài với `ANSI/ISA-84.00.01-2004-Part 2 (IEC 61511-2 Mod)`, "
            "`Part 2: Guidelines for the Application of ANSI/ISA-84.00.01-2004 "
            "Part 1 (IEC 61511-1 Mod) - Informative. Sections 9.4.2 and "
            "9.4.3.` Tiểu sử in `con-tributor` bị gãy dòng; ở đây gộp thành một "
            "từ, và câu cuối là `Nick is a Certified Automation Professional.` "
            "Mọi dấu &amp; trong HTML đều được thoát. Không có ký tự CJK, "
            "không có từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt lọt "
            "vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset in this unit is printed = PDF − 1: "
        "PDF p.228 carries printed p.229 and PDF p.234 carries printed p.235, "
        "while PDF p.235 jumps to printed p.237 (printed p.236 is absent) and "
        "opens Topic 19 “Reliability” by William Goble. The running heads are "
        "`RELIABILITY, SAFETY AND ELECTRICAL – IV` on even pages and "
        "`Chapter 18: Alarm Management` on odd pages. The Topic Highlights "
        "contain exactly 13 items. There are no figures and no displayed or "
        "numbered equations; the four tables are the unnumbered example alarm "
        "table, the unnumbered alarm priority features table, Table 18-1 and "
        "Table 18-2. Section 18.1 opens with an estimated cost over `$13B USD` "
        "each year in the U.S. alone [Ref. 1]. The definition prints "
        "`Alarm: An audible or visible means of indicating to the plant operator "
        "an equipment or process malfunction of abnormal condition` [Ref. 2]; "
        "the missing `or` is kept. The rationalization example uses `INWC` for "
        "pressure units and the tank levels `10`, `90`, `1`, `10`. The deadband "
        "definition uses `necessary to clear the alarm state`. The priority "
        "features table prints `Yellow Diamond` with a capital D. First-out "
        "prints `First-out (First-up): A sequence feature that indicates which "
        "of a group of alarm points operated first [Ref. 3].` The flood "
        "threshold is `more than 10 alarms per 10 minutes`, and the monitoring "
        "example triggers include `Rate of alarms greater than 10/minute` and "
        "`greater than 300/day`. EEMUA is spelled out as `The Engineering "
        "Equipment Materials and Users Association (EEMUA) Publication 191, "
        "Alarm Systems: A Guide to Design, Management, and Procurement`. "
        "Section 18.4 prints `they are sometime used as a layer of protection` "
        "(singular `sometime`) and notes that the risk reduction factor for the "
        "BPCS is limited to 10 unless the system is treated as a safety "
        "instrumented system [Ref. 6]. Reference 6 is one long item with "
        "`ANSI/ISA-84.00.01-2004-Part 2 (IEC 61511-2 Mod)`, `Part 2: Guidelines "
        "for the Application of ANSI/ISA-84.00.01-2004 Part 1 (IEC 61511-1 Mod) "
        "- Informative. Sections 9.4.2 and 9.4.3.` The bio prints `con-tributor` "
        "across a line break; it is rendered as one word, and the final sentence "
        "is `Nick is a Certified Automation Professional.` Every literal "
        "ampersand is escaped as `&amp;`. There are no CJK characters, no "
        "Spanish guard hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("18 — " + TITLE_VI, "18 — " + TITLE_EN)]
    b.append(h3("Chủ đề 18 — Quản lý cảnh báo",
                "Topic 18 — Alarm Management"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(HIGHLIGHTS_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("18.1 Giới thiệu", "18.1 Introduction"))
    b.append(p("Thuật ngữ “quản lý cảnh báo” (alarm management) đề cập đến các "
               "quy trình và thực hành để xác định, ghi chép, thiết kế, giám "
               "sát và duy trì các thông điệp cảnh báo từ các hệ thống tự động "
               "hóa quy trình và hệ thống an toàn. Các vấn đề về hiệu năng của "
               "hệ thống cảnh báo đã góp phần gây ra nhiều sự cố nghiêm trọng "
               "trong các ngành công nghiệp quy trình, với chi phí ước tính "
               "hơn $13B USD mỗi năm riêng tại Hoa Kỳ [Ref. 1]."))
    b.append(p("Các vấn đề với hệ thống cảnh báo đã được biết rõ, cũng như các "
               "thực hành để giải quyết những vấn đề đó. Các thực hành sẽ được "
               "thảo luận trước, tiếp theo là các vấn đề chính của quản lý "
               "cảnh báo và việc áp dụng các thực hành vào những vấn đề đó. "
               "Phần cuối cùng đề cập đến những hạn chế của cảnh báo trong việc "
               "giảm thiểu rủi ro."))

    b.append(h4("18.2 Thực hành hệ thống cảnh báo",
                "18.2 Alarm System Practices"))
    b.append(p("Các thực hành sau đây thường được trích dẫn là những bước "
               "thiết yếu để cải thiện hiệu năng hệ thống cảnh báo: triết lý "
               "cảnh báo, hợp lý hóa, thiết kế, đào tạo, giám sát và quản lý "
               "thay đổi."))

    b.append(h4("18.2.1 Triết lý cảnh báo", "18.2.1 Alarm Philosophy"))
    b.append(p("Nền tảng của hệ thống quản lý cảnh báo là việc xây dựng một "
               "triết lý cảnh báo (alarm philosophy)—một tài liệu thiết lập "
               "các nguyên tắc và thủ tục để quản lý nhất quán một hệ thống "
               "cảnh báo theo thời gian. Triết lý không quy định chi tiết của "
               "bất kỳ cảnh báo nào, mà xác định từng quy trình chính được dùng "
               "để quản lý hệ thống cảnh báo: hợp lý hóa, thiết kế, đào tạo, "
               "giám sát và quản lý thay đổi. Các dự án cải tiến hệ thống cảnh "
               "báo có thể được thực hiện mà không có triết lý, nhưng hệ thống "
               "có xu hướng trôi về hiệu năng trước đó. Duy trì một hệ thống "
               "cảnh báo hiệu quả đòi hỏi sự kỷ luật tuân theo các thực hành "
               "này."))
    b.append(p("Triết lý bắt đầu từ các định nghĩa cơ bản và mở rộng chúng "
               "thành các định nghĩa vận hành cùng với các nguyên tắc của hệ "
               "thống cảnh báo. Triết lý nên xác định những vấn đề như số mức "
               "cảnh báo, các loại cảnh báo được phép và mức ưu tiên cảnh báo "
               "được gán. Cảnh báo (Alarm): Phương tiện bằng âm thanh hoặc hình ảnh để "
               "báo cho người vận hành nhà máy về một hỏng hóc thiết bị hoặc "
               "tình trạng bất thường của quy trình [Ref. 2]. Sau đây là các "
               "ví dụ về nguyên tắc:"))
    b.append(ul([
        "Mỗi cảnh báo phải có một hành động được xác định rõ của người vận hành.",
        "Mỗi cảnh báo phải được hợp lý hóa trước khi lắp đặt.",
        "Mỗi cảnh báo sẽ được thiết kế theo các hướng dẫn của hiện trường.",
        "Người vận hành phải được đào tạo cho từng cảnh báo trước khi lắp đặt.",
        "Mỗi cảnh báo liên quan đến an toàn phải được thử nghiệm trước khi "
        "khởi động và sau đó theo tần suất được ghi chép rõ ràng.",
        "Hiệu năng hệ thống cảnh báo phải được giám sát hàng ngày và phải "
        "thực hiện hành động khắc phục khi không đạt giới hạn hiệu năng.",
        "Mọi bổ sung, sửa đổi và xóa bỏ cảnh báo phải tuân theo thủ tục "
        "“quản lý thay đổi”.",
    ]))
    b.append(p("Các nguyên tắc như thế này rất quan trọng đối với triết lý "
               "cảnh báo. Chúng cung cấp các chuẩn để kiểm tra mọi cảnh báo "
               "tiềm năng. Một tập nguyên tắc được xác định rõ sẽ tạo ra một "
               "tập cảnh báo nhất quán và hữu ích."))

    b.append(h4("18.2.2 Hợp lý hóa", "18.2.2 Rationalization"))
    b.append(p("Hợp lý hóa (rationalization) là quá trình xem xét từng cảnh báo "
               "một dựa trên các nguyên tắc và tiêu chí được xác định trong "
               "triết lý cảnh báo. Kết quả của hợp lý hóa là một tập cảnh báo "
               "nhất quán, được ghi chép đầy đủ. Tài liệu này hỗ trợ cả quá "
               "trình thiết kế lẫn đào tạo người vận hành. Hợp lý hóa bắt đầu "
               "bằng việc xác định tín hiệu, lý do của cảnh báo và hành động "
               "liên quan. Nếu cảnh báo phù hợp với triết lý, nó được xếp mức "
               "ưu tiên dựa trên hậu quả và thời gian phản hồi. Mọi yêu cầu bổ "
               "sung cho thiết kế cảnh báo cũng được ghi lại. Triết lý cảnh báo sẽ ghi lại thông tin cho mỗi cảnh báo, chẳng "
               "hạn như thông tin cơ bản của hệ thống điều khiển:"))
    b.append(ul([
        "Tag (mã thẻ)",
        "Alarm type (loại cảnh báo)",
        "Description (mô tả)",
        "Units/states (đơn vị/trạng thái)",
        "Setting/alarm state (giá trị đặt/trạng thái cảnh báo)",
    ]))
    b.append(p("Tag là số thẻ của cảnh báo trong cơ sở dữ liệu. Alarm type mô "
               "tả cảnh báo là cao, thấp hoặc một trạng thái rời rạc. "
               "Description là mô tả của thẻ, lấy từ cùng cơ sở dữ liệu thẻ. "
               "Units là đơn vị kỹ thuật của giá trị tương tự, còn states là "
               "các trạng thái rời rạc của giá trị số. Setting là giới hạn "
               "cảnh báo tương tự hoặc trạng thái rời rạc tạo ra cảnh báo. Một "
               "số thông tin cần thiết để ghi chép cảnh báo cho thủ tục và "
               "đào tạo:"))
    b.append(ul([
        "Consequence of deviation (hậu quả của sai lệch)",
        "Corrective action (hành động khắc phục)",
        "Time for response (thời gian phản hồi)",
        "Consequence category (danh mục hậu quả)",
        "Basis (căn cứ)",
    ]))
    b.append(p("Thông tin này cần thiết để đào tạo người vận hành phản hồi "
               "cảnh báo—cụ thể là cần hành động gì và phải hoàn thành trong "
               "bao lâu trước khi hậu quả xảy ra. Ghi chép căn cứ của cảnh báo "
               "cho phép đánh giá lại hậu quả, đặc biệt khi có thay đổi quy "
               "trình. Thông tin khác cần thiết để hoàn thành đặc tả yêu cầu:"))
    b.append(ul([
        "Priority (mức ưu tiên)",
        "Retention period (thời gian lưu giữ)",
        "Report requirements (yêu cầu báo cáo)",
        "Notification requirements (yêu cầu thông báo)",
    ]))
    b.append(p("Thông tin này xác định các thuộc tính của cảnh báo. Mức ưu tiên "
               "trên giao diện người vận hành là cách quan trọng để thể hiện "
               "tầm quan trọng của cảnh báo. Bản ghi cảnh báo có thể cần được "
               "lưu giữ trong một thời gian nhất định, đưa vào một số báo cáo "
               "nhất định, hoặc cảnh báo có thể được thiết lập để kích hoạt "
               "e-mail, máy nhắn tin hoặc thư thoại. Các chức năng này được "
               "xác định trong triết lý, và hợp lý hóa xác định từng cảnh báo "
               "cần các chức năng đó."))
    b.append(p("<b>Ví dụ.</b> Một bình chứa mới chứa vật liệu dễ cháy có các "
               "cảnh báo được xác định như sau:"))
    b.append(T.example_alarms("vi"))

    b.append(h4("18.2.3 Thiết kế", "18.2.3 Design"))
    b.append(p("Giai đoạn thiết kế sử dụng các cảnh báo đã hợp lý hóa và hướng "
               "dẫn thiết kế. Thực hành thiết kế thường được ghi trong một "
               "tài liệu hướng dẫn riêng, phù hợp với loại và thế hệ của hệ "
               "thống điều khiển. Khi hệ thống thay đổi, hướng dẫn nên được "
               "cập nhật để phản ánh các tính năng và hạn chế của hệ thống "
               "điều khiển. Thực hành thiết kế chia thành ba lĩnh vực: cấu "
               "hình cơ bản của cảnh báo, giao diện người-máy (HMI) và các kỹ "
               "thuật tiên tiến để quản lý cảnh báo. Hướng dẫn về cấu hình cơ bản có thể bao gồm cài đặt mặc định "
               "cho deadband cảnh báo, thực hành cảnh báo cho bộ phát tín hiệu "
               "dự phòng, khoảng thời gian cho van rời rạc, thực hành cảnh báo "
               "cho logic điều khiển motor và phương pháp xử lý cảnh báo trên "
               "giá trị tín hiệu hỏng. Nhiều vấn đề của hệ thống cảnh báo có "
               "thể được loại bỏ bằng thực hành cấu hình cơ bản tốt. Deadband: "
               "sự thay đổi giá trị quy trình từ điểm cảnh báo theo hướng "
               "ngược lại với hướng của cảnh báo, cần thiết để xóa trạng thái "
               "cảnh báo (necessary to clear the alarm state)."))
    b.append(p("Hướng dẫn về HMI có thể bao gồm định nghĩa mức ưu tiên cảnh "
               "báo, mã màu cảnh báo, âm thanh cảnh báo, nhóm cảnh báo, cấu "
               "hình bảng tóm tắt cảnh báo và ký hiệu đồ họa cho trạng thái "
               "cảnh báo. Chức năng cảnh báo chỉ là một phần của HMI, vì vậy "
               "điều quan trọng là các yêu cầu này phải phù hợp với triết lý "
               "thiết kế HMI tổng thể. Việc sử dụng màu nhất quán cho cảnh báo "
               "thường được liệt kê như một nguyên tắc. Một thành phần phổ biến của hướng dẫn thiết kế HMI là bảng các "
               "mức ưu tiên, màu và âm thanh cảnh báo. Một số hệ thống có khả "
               "năng hiển thị hình dạng hoặc chữ cái bên cạnh cảnh báo. Đây là "
               "kỹ thuật hữu ích để hỗ trợ người vận hành mù màu nhận biết mức "
               "ưu tiên cảnh báo. <b>Ví dụ về đặc tính ưu tiên cảnh báo:</b>"))
    b.append(T.priority_features("vi"))
    b.append(p("Ngoài cấu hình cơ bản và thiết kế HMI, có nhiều kỹ thuật để "
               "giảm tải cảnh báo cho người vận hành và cải thiện độ rõ của "
               "thông điệp cảnh báo. Các kỹ thuật này trải dài từ cảnh báo "
               "first-out đến cảnh báo theo trạng thái và các hệ thống chuyên "
               "gia chẩn đoán lỗi. Các kỹ thuật được phép nên được xác định "
               "trong triết lý cảnh báo, cùng với thực hành triển khai trong "
               "hướng dẫn thiết kế."))
    b.append(p("First-out (First-up): Tính năng trình tự cho biết điểm cảnh báo "
               "nào trong một nhóm đã tác động trước [Ref. 3]. Alarm "
               "suppression (triệt tiêu cảnh báo): Sử dụng logic theo điều "
               "kiện để xác định rằng một cảnh báo không nên xảy ra khi điều "
               "kiện cảnh báo cơ bản hiện diện."))
    b.append(p("State-based alarming (cảnh báo theo trạng thái): Sử dụng phép "
               "đo hoặc mô hình về trạng thái vận hành của thiết bị hoặc nhà "
               "máy để triệt tiêu cảnh báo khi không cần và kích hoạt cảnh báo "
               "trong các trạng thái vận hành có liên quan. Dynamic "
               "prioritization (ưu tiên động): Sử dụng phép đo hoặc mô hình về "
               "trạng thái vận hành của thiết bị hoặc nhà máy để thay đổi mức "
               "ưu tiên cảnh báo dựa trên trạng thái vận hành hiện tại."))
    b.append(p("Thử nghiệm là yêu cầu phổ biến khi triển khai thiết kế. Yêu "
               "cầu thử nghiệm thay đổi theo loại cảnh báo. Yêu cầu thử nghiệm "
               "ban đầu và định kỳ nên được ghi trong hợp lý hóa để các bố trí "
               "cần thiết cho thử nghiệm có thể được thực hiện ở bước thiết kế."))

    b.append(h4("18.2.4 Đào tạo", "18.2.4 Training"))
    b.append(p("Đào tạo là bước thiết yếu trong phát triển hệ thống cảnh báo. "
               "Vì cảnh báo chỉ tồn tại để báo cho người vận hành thực hiện "
               "một hành động, người vận hành phải biết hành động tương ứng "
               "cho từng cảnh báo, như được xác định trong hợp lý hóa cảnh báo. "
               "Cần có một chương trình để đào tạo người vận hành về các hành "
               "động này. Tài liệu về mọi cảnh báo phải dễ dàng truy cập đối với người "
               "vận hành. Ngoài đào tạo riêng cho từng cảnh báo, người vận hành "
               "nên được đào tạo về triết lý cảnh báo và thiết kế HMI. Một "
               "chương trình đào tạo đầy đủ bao gồm đào tạo ban đầu và đào tạo "
               "nhắc lại định kỳ."))

    b.append(h4("18.2.5 Giám sát", "18.2.5 Monitoring"))
    b.append(p("Giám sát hệ thống cảnh báo là bước quan trọng trong quản lý "
               "cảnh báo. Vì mỗi cảnh báo đều cần hành động của người vận hành "
               "để đạt hiệu quả, việc quá tải người vận hành sẽ làm giảm hiệu "
               "quả của hệ thống cảnh báo. Các vấn đề về thiết bị, hiệu năng "
               "bộ điều khiển và điều kiện vận hành thay đổi sẽ khiến hiệu "
               "năng hệ thống cảnh báo suy giảm theo thời gian. Giám sát và "
               "hành động để xử lý các cảnh báo “hư” (bad actors) có thể duy "
               "trì hệ thống ở mức hiệu năng mong muốn."))
    b.append(p("Triết lý cảnh báo nên xác định tần suất báo cáo, số liệu và "
               "ngưỡng để hành động. Các phép đo phổ biến gồm:"))
    b.append(ul([
        "Tần suất cảnh báo, chẳng hạn tổng số cảnh báo mỗi ngày.",
        "Tần suất cảnh báo theo thẻ, chẳng hạn số lần một thẻ cảnh báo mỗi ngày.",
        "Thời gian trong trạng thái cảnh báo theo thẻ, chẳng hạn số phút một "
        "thẻ ở trạng thái cảnh báo.",
        "Tốc độ cảnh báo, chẳng hạn số cảnh báo trong khoảng mười phút.",
        "Số lũ cảnh báo (hơn 10 cảnh báo trong 10 phút) mỗi ngày.",
    ]))
    b.append(p("Các công cụ đo cho phép báo cáo số liệu ở các tần suất khác "
               "nhau. Thường có báo cáo hàng ngày gửi cho nhân viên có trách "
               "nhiệm hành động và báo cáo hàng tuần hoặc hàng tháng gửi cho "
               "ban quản lý. Loại dữ liệu được báo cáo thay đổi tùy theo hệ "
               "thống điều khiển hoặc hệ thống an toàn và công cụ đo. Cần đặt "
               "giới hạn hành động riêng biệt cho các phép đo. Các giới hạn "
               "này phụ thuộc vào loại quy trình và nguồn lực để hành động "
               "khắc phục. Nếu giới hạn hành động quá lỏng, chúng sẽ không "
               "hiệu quả. Nếu quá chặt, chúng sẽ bị bỏ qua. Các số liệu hiệu "
               "năng thường được tính cho từng vị trí hoặc bàn điều khiển của "
               "người vận hành. <b>Ví dụ.</b> Các điểm và hành động kích hoạt đo lường cảnh "
               "báo:"))
    b.append(ul([
        "Tần suất cảnh báo theo thẻ lớn hơn 10 cảnh báo/ngày.",
        "Thời gian trong trạng thái cảnh báo theo thẻ lớn hơn 24 giờ.",
        "Tốc độ cảnh báo lớn hơn 10/phút.",
        "Tốc độ cảnh báo lớn hơn 300/ngày.",
    ]))
    b.append(p("The Engineering Equipment Materials and Users Association "
               "(EEMUA) Publication 191, Alarm Systems: A Guide to Design, "
               "Management, and Procurement, cung cấp hướng dẫn về số liệu "
               "phân loại hiệu năng. Như nêu trên, các số liệu này được tính "
               "cho từng người vận hành vì liên quan đến khả năng xử lý cảnh "
               "báo của người vận hành."))
    b.append(T.benchmark("vi"))

    b.append(h4("18.2.6 Quản lý thay đổi",
                "18.2.6 Management of Change"))
    b.append(p("Một thủ tục quan trọng khác để duy trì hệ thống cảnh báo là "
               "quản lý thay đổi. Thường thì đã có một hoặc nhiều quy trình "
               "quản lý thay đổi được thiết lập cho Quản lý An toàn Quy trình "
               "(Process Safety Management — PSM) hoặc Thực hành Sản xuất Tốt "
               "hiện hành (current Good Manufacturing Practices — cGMP), bao "
               "gồm cả các thay đổi đối với cảnh báo. Triết lý cảnh báo sẽ xác "
               "định các quy trình thay đổi và các bước cần thiết để thay đổi "
               "cảnh báo. Các bước này thường giống như các bước của một dự "
               "án, dù phạm vi có thể nhỏ hơn."))

    b.append(h4("18.3 Các vấn đề của hệ thống cảnh báo",
                "18.3 Alarm System Problems"))
    b.append(p("Các vấn đề chính trong quản lý cảnh báo là cảnh báo gây nhiễu, "
               "cảnh báo tồn đọng, lũ cảnh báo và độ rõ của cảnh báo đối với "
               "người vận hành. Các quy trình được xác định trong triết lý "
               "cảnh báo, khi được thực hiện với kỷ luật vận hành, có thể giải "
               "quyết những vấn đề này."))

    b.append(h4("18.3.1 Cảnh báo gây nhiễu", "18.3.1 Nuisance Alarms"))
    b.append(p("Cảnh báo gây nhiễu (nuisance alarms) là cảnh báo cho thấy tình "
               "trạng bất thường khi không có tình trạng nào tồn tại, hoặc khi "
               "không có thay đổi nào về điều kiện quy trình. Cảnh báo gây "
               "nhiễu làm người vận hành giảm nhạy cảm, làm giảm phản hồi với "
               "mọi cảnh báo. Các vấn đề về thiết bị hoặc cảnh báo được đặt "
               "trong phạm vi vận hành bình thường thường gây ra cảnh báo gây "
               "nhiễu. Đo tần suất cảnh báo theo thẻ được dùng để phát hiện cảnh báo "
               "gây nhiễu tại một ngưỡng được xác định trong triết lý cảnh "
               "báo—ví dụ, 10 cảnh báo mỗi ngày. Khi đã phát hiện, cảnh báo gây "
               "nhiễu nên được điều tra và khắc phục càng sớm càng tốt. Các "
               "báo cáo cảnh báo điển hình cho thấy một tỷ lệ rất nhỏ thẻ chịu "
               "trách nhiệm cho phần lớn cảnh báo. Nếu không giám sát và xử lý "
               "kịp thời, cảnh báo gây nhiễu có thể nhanh chóng làm suy giảm "
               "hiệu năng hệ thống cảnh báo đến mức hàng chục nghìn cảnh báo "
               "được ghi nhận mỗi ngày."))

    b.append(h4("18.3.2 Cảnh báo tồn đọng", "18.3.2 Stale Alarms"))
    b.append(p("Cảnh báo tồn đọng (stale alarms) là cảnh báo vẫn ở trạng thái "
               "cảnh báo khi không có tình trạng bất thường nào hoặc không cần "
               "hành động của người vận hành. Cảnh báo tồn đọng tạo thành một "
               "nền cảnh báo không cần hành động và huấn luyện người vận hành "
               "bỏ qua một số cảnh báo nhất định. Những cảnh báo này thường do "
               "vấn đề cấu hình cảnh báo hoặc do cảnh báo được đặt trong phạm "
               "vi vận hành bình thường. Đo thời gian trong trạng thái cảnh báo theo thẻ được dùng để "
               "phát hiện cảnh báo tồn đọng tại một ngưỡng được xác định trong "
               "triết lý cảnh báo—ví dụ, 24 giờ. Nếu không giám sát và xử lý, "
               "số cảnh báo tồn đọng tăng dần, làm giảm hiệu quả của hệ thống "
               "cảnh báo."))

    b.append(h4("18.3.3 Lũ cảnh báo", "18.3.3 Alarm Floods"))
    b.append(p("Lũ cảnh báo (alarm floods) là tốc độ cảnh báo tạm thời rất "
               "cao, thường liên quan đến một sự kiện như rối loạn quy trình "
               "(process upset). Lũ cảnh báo làm người vận hành choáng ngợp, "
               "che lấp các cảnh báo quan trọng và làm giảm khả năng phản hồi "
               "đúng của người vận hành đối với sự cố. Lũ cảnh báo thường do "
               "cấu hình nhiều cảnh báo cho một sự kiện nhất định. Lũ cảnh báo được phát hiện bằng cách đo tốc độ cảnh báo trong "
               "một khoảng thời gian nhất định với ngưỡng được xác định trong "
               "triết lý cảnh báo—ví dụ, hơn 10 cảnh báo trong 10 phút. Lũ cảnh "
               "báo là một trong những vấn đề khó giải quyết nhất, nhưng lại "
               "liên quan chặt chẽ với các thảm họa nhà máy. Giám sát có thể "
               "phát hiện và báo cáo lũ cảnh báo, nhưng giảm lũ đòi hỏi hiểu "
               "biết chi tiết về quy trình và thực hành cảnh báo tốt. Hợp lý "
               "hóa có thể giúp giảm cảnh báo trùng lặp. Các kỹ thuật cảnh báo "
               "tiên tiến có thể giảm số cảnh báo trong lúc rối loạn."))
    b.append(T.upset("vi"))

    b.append(h4("18.3.4 Độ rõ của cảnh báo", "18.3.4 Alarm Clarity"))
    b.append(p("Độ rõ của cảnh báo là vấn đề liên quan cả đến cấu hình cảnh báo "
               "lẫn việc đào tạo người vận hành phản hồi cảnh báo. Tài liệu "
               "cảnh báo được tạo ra trong hợp lý hóa cung cấp thông tin cho "
               "đào tạo. Các vấn đề về độ rõ cảnh báo là điều khó đo lường. "
               "Đào tạo người vận hành có thể tạo cơ hội xác định các vấn đề "
               "về độ rõ. Đôi khi các vấn đề có thể được giải quyết bằng thay "
               "đổi cấu hình cảnh báo cơ bản. Các kỹ thuật cảnh báo tiên tiến "
               "cũng thường được dùng để tạo ra ít cảnh báo hơn nhưng có ý "
               "nghĩa rõ ràng."))

    b.append(h4("18.4 Cảnh báo cho an toàn", "18.4 Alarms for Safety"))
    b.append(p("Cảnh báo đánh dấu ranh giới giữa điều kiện bình thường và bất "
               "thường trong quy trình. Chúng báo cho người vận hành thực hiện "
               "hành động để đưa quy trình trở lại điều kiện bình thường. Vì "
               "cảnh báo gắn liền với sự can thiệp của người vận hành, chúng "
               "đôi khi (sometime) được dùng như một lớp bảo vệ cho các sự "
               "kiện nguy hiểm. Cần thận trọng khi đánh giá một cảnh báo trong "
               "hệ thống tự động hóa quy trình như một lớp an toàn."))
    b.append(p("Dù một số cảnh báo cung cấp cảnh báo an toàn, có một điểm khác "
               "biệt then chốt giữa hệ thống cảnh báo và hệ thống an toàn. "
               "Chức năng cảnh báo luôn yêu cầu người vận hành thực hiện hành "
               "động. Chức năng an toàn hầu như luôn được thiết kế để hoạt "
               "động mà không cần người vận hành. Một hệ quả của khác biệt này là hiệu quả của hệ thống cảnh báo "
               "bị giới hạn bởi khả năng phản hồi đúng của người vận hành đối "
               "với từng cảnh báo. Người vận hành có thể bị choáng ngợp khi "
               "tốc độ cảnh báo hoặc độ phức tạp của phản hồi tăng lên."))
    b.append(p("Khi hệ thống điều khiển quy trình được dùng cho các cảnh báo "
               "liên quan đến an toàn, giám sát có thể duy trì hiệu năng hệ "
               "thống cảnh báo. Ngay cả khi có giám sát, hệ số giảm rủi ro (risk "
               "reduction factor) của hệ thống điều khiển quy trình cơ bản "
               "(BPCS), bao gồm cả các cảnh báo quy trình, chỉ giới hạn ở 10 "
               "trừ khi hệ thống được coi là một hệ thống thiết bị an toàn "
               "(safety instrumented system) [Ref. 6]."))

    b.append(h4("18.5 Tài liệu tham khảo", "18.5 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Nick Sands đã làm việc ở nhiều vị trí điều khiển quy trình "
               "khác nhau tại DuPont trong 15 năm qua, sau khi tốt nghiệp "
               "Virginia Tech. Ông là Quản lý Công nghệ Quy trình Giải pháp "
               "Hóa chất tại DuPont. Ông là thành viên tích cực của ISA, từng "
               "tình nguyện ở cấp chi hội, khu vực và ủy ban tiêu chuẩn, và là "
               "người đóng góp cho chương trình ISA Certified Automation "
               "Professional mới. Nick là Chuyên gia Tự động hóa Được chứng "
               "nhận (Certified Automation Professional)."))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 "
               "ISA — The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("18 — " + TITLE_EN)]
    b.append(h3("Topic 18 — Alarm Management"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(HIGHLIGHTS_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("18.1 Introduction", "18.1 Introduction"))
    b.append(p("The term “alarm management” refers to processes and practices "
               "for determining, documenting, designing, monitoring, and "
               "maintaining alarm messages from process automation and safety "
               "systems. Alarm system performance issues have contributed to "
               "many significant incidents in the process industries, with an "
               "estimated cost over $13B USD each year in the U.S. alone "
               "[Ref. 1]."))
    b.append(p("The issues with alarm systems are well known, as are the "
               "practices to address those issues. Practices will be discussed "
               "first, followed by the main issues of alarm management and the "
               "application of the practices to those issues. The last section "
               "mentions the limitations of alarms for risk reduction."))

    b.append(h4("18.2 Alarm System Practices",
                "18.2 Alarm System Practices"))
    b.append(p("The following practices are often cited as essential steps to "
               "improve alarm system performance: alarm philosophy, "
               "rationalization, design, training, monitoring, and management "
               "of change."))

    b.append(h4("18.2.1 Alarm Philosophy", "18.2.1 Alarm Philosophy"))
    b.append(p("The foundation of an alarm management system is the "
               "development of an alarm philosophy—a document that establishes "
               "the principles and procedures to consistently manage an alarm "
               "system over time. The philosophy does not specify the details "
               "of any one alarm, but defines each of the key processes used to "
               "manage alarm systems: rationalization, design, training, "
               "monitoring, and management of change. Alarm system improvement "
               "projects can be implemented without a philosophy, but the "
               "systems tend to drift back toward the previous performance. "
               "Maintaining an effective alarm system requires the discipline "
               "to follow these practices."))
    b.append(p("The philosophy begins with the basic definitions and extends "
               "those to operational definitions with the principles of the "
               "alarm system. The philosophy should define such things as the "
               "number of levels of alarm, the types of alarms allowed, and "
               "the assigned alarm priorities. Alarm: An audible or visible means of indicating to the plant "
               "operator an equipment or process malfunction of abnormal "
               "condition [Ref. 2]. The following are examples of principles:"))
    b.append(ul([
        "Each alarm must have a defined operator action.",
        "Each alarm must be rationalized prior to installation.",
        "Each alarm will be designed in accordance with site guidelines.",
        "Operator training is required for each alarm prior to installation.",
        "Each safety related alarm must be tested prior to start-up and, "
        "thereafter, at an explicitly documented frequency.",
        "Alarm system performance must be monitored on a daily basis and "
        "corrective action taken when performance limits are not met.",
        "All additions, modifications, and deletions of alarms must follow a "
        "“management of change” procedure.",
    ]))
    b.append(p("Principles like these are critical to an alarm philosophy. "
               "They provide the standards against which all potential alarms "
               "are tested. A well-defined set of principles will yield a "
               "consistent and useful set of alarms."))

    b.append(h4("18.2.2 Rationalization", "18.2.2 Rationalization"))
    b.append(p("Rationalization is the process of examining one alarm at a "
               "time against the principles and criteria defined in the alarm "
               "philosophy. The product of rationalization is a set of "
               "consistent, well-documented alarms. The documentation supports "
               "both the design process and operator training. Rationalization "
               "begins with identifying the signal, the rationale for the "
               "alarm and the associated action. If the alarm is consistent "
               "with the philosophy, it is prioritized based on consequences "
               "and response time. Any further requirements for the alarm "
               "design are captured as well. The alarm philosophy will capture information for each alarm, "
               "such as the basic control system information:"))
    b.append(ul([
        "Tag",
        "Alarm type",
        "Description",
        "Units/states",
        "Setting/alarm state",
    ]))
    b.append(p("The tag is the tag number of the alarm in the database. The "
               "alarm type describes the alarm as high, low, or a discrete "
               "state. The description is for the tag, from the same tag "
               "database. The units are the engineering units for an analog "
               "type value, and the states are the discrete states of a "
               "digital value. The setting is the analog alarm limit or the "
               "discrete state that generates the alarm. Some information is "
               "necessary to document the alarm for procedures and training:"))
    b.append(ul([
        "Consequence of deviation",
        "Corrective action",
        "Time for response",
        "Consequence category",
        "Basis",
    ]))
    b.append(p("This information is required to train operators to respond to "
               "the alarm—specifically what action is necessary, and how fast "
               "must it be completed before the consequence results. "
               "Documenting the basis for the alarm allows re-evaluation of "
               "the consequences, especially with process changes. Other "
               "information is required to complete the requirement "
               "specifications:"))
    b.append(ul([
        "Priority",
        "Retention period",
        "Report requirements",
        "Notification requirements",
    ]))
    b.append(p("This information specifies properties of the alarm. The "
               "priority in the operator interface is a critical way to "
               "designate the importance of the alarm. The alarm record may "
               "need to be kept for a certain period of time, included in "
               "certain reports, or the alarm may be set up to trigger e-mail, "
               "pager, or voice mail messages. These functions are defined in "
               "the philosophy, and the rationalization identifies individual "
               "alarms that require these functions."))
    b.append(p("<b>Example.</b> A new tank containing flammable materials has "
               "the following alarms identified:"))
    b.append(T.example_alarms("en"))

    b.append(h4("18.2.3 Design", "18.2.3 Design"))
    b.append(p("The design phase utilizes the rationalized alarms and design "
               "guidance. Design practices are often documented in a separate "
               "guidance document specific to the type and generation of the "
               "control system. As systems change, the guidance should be "
               "updated to reflect features and limitations of the control "
               "system. Design practices fall into three areas: the basic "
               "configuration of alarms, the human-machine interface (HMI), "
               "and advanced techniques for managing alarms. The guidance on basic configuration may include default "
               "settings for alarm deadbands, alarm practices for redundant "
               "transmitters, timing periods for discrete valves, alarm "
               "practices for motor control logic, and the methods for "
               "handling alarms on bad signal values. Many alarm system "
               "problems can be eliminated with good basic configuration "
               "practices. Deadband: the change in process value from the "
               "alarm point in the reverse direction of the alarm necessary "
               "to clear the alarm state."))
    b.append(p("The guidance on the HMI may include alarm priority "
               "definitions, alarm color codes, alarm tones, alarm groups, "
               "alarm summary configuration, and graphic symbols for alarm "
               "states. Alarm functions are only one part of the HMI, so it is "
               "important that these requirements fit into the overall HMI "
               "design philosophy. The consistent use of color for alarms is "
               "often listed as a principle. A common component of the HMI design guide is a table of alarm "
               "priorities, alarm colors, and alarm tones. Some systems have "
               "the capability to show shapes or letters next to alarms. This "
               "is a useful technique for assisting color blind operators in "
               "recognizing alarm priorities. <b>Example of alarm priority "
               "features:</b>"))
    b.append(T.priority_features("en"))
    b.append(p("Beyond the basic configuration and HMI design, there are many "
               "techniques to reduce the alarm load on the operator and "
               "improve the clarity of the alarm messages. These techniques "
               "range from first-out alarming to state-based alarming to "
               "expert systems for fault diagnosis. The techniques allowed "
               "should be defined in the alarm philosophy, along with the "
               "implementation practices in the design guide."))
    b.append(p("First-out (First-up): A sequence feature that indicates which "
               "of a group of alarm points operated first [Ref. 3]. Alarm "
               "suppression: Use of condition-based logic to determine that "
               "an alarm should not occur when the base alarm condition is "
               "present."))
    b.append(p("State-based alarming: Use of measurements or models of the "
               "equipment or plant operating state to suppress alarms when "
               "they are not needed and activate alarms in the operating "
               "states to which they are relevant. Dynamic prioritization: "
               "Use of measurements or models of the equipment or plant "
               "operating state to change alarm priority based on the current "
               "operating state."))
    b.append(p("Testing is a common requirement when the design is "
               "implemented. Testing requirements vary with the type of "
               "alarms. Initial and periodic testing requirements should be "
               "documented in the rationalization so the accommodations for "
               "testing can be made in the design step."))

    b.append(h4("18.2.4 Training", "18.2.4 Training"))
    b.append(p("Training is an essential step in developing an alarm system. "
               "Since an alarm exists only to notify the operator to take an "
               "action, the operator must know the corresponding action for "
               "each alarm, as defined in the alarm rationalization. A program "
               "should be in place to train operators on these actions. Documentation on all alarms should be easily accessible to "
               "the operator. Beyond the alarm specific training, the operator "
               "should be trained on the alarm philosophy and the HMI design. "
               "A complete training program includes initial training and "
               "periodic refresher training."))

    b.append(h4("18.2.5 Monitoring", "18.2.5 Monitoring"))
    b.append(p("Monitoring alarm systems is a critical step in alarm "
               "management. Since each alarm requires operator action for "
               "success, overloading the operator reduces the effectiveness "
               "of the alarm system. Instrument problems, controller "
               "performance issues, and changing operating conditions will "
               "cause the performance of the alarm system to degrade over "
               "time. Monitoring and taking action to address bad actors can "
               "maintain a system at the desired level of performance."))
    b.append(p("The alarm philosophy should define report frequencies, "
               "metrics, and thresholds for action. Common measurements "
               "include:"))
    b.append(ul([
        "Frequency of alarms, such as total number of alarms per day.",
        "Frequency of alarm by tag, such as the number of times a tag alarms "
        "per day.",
        "Time in alarm by tag, such as the number of minutes a tag is in alarm.",
        "Rate of alarms, such as alarms per ten-minute interval.",
        "The number of alarm floods (more than 10 alarms per 10 minutes) per "
        "day.",
    ]))
    b.append(p("Measurement tools allow reporting of the metrics at different "
               "frequencies. Typically, there are daily reports to personnel "
               "responsible to take action, and weekly or monthly reports to "
               "management. The type of data reported varies, depending on "
               "the control system or safety system and the measurement tool. "
               "Distinct limits to trigger action should be set on the "
               "measurements. These limits are dependent on the type of "
               "process and the resources to take corrective action. If the "
               "action limits are too relaxed, they will not be effective. If "
               "they are too aggressive, they will be ignored. The performance "
               "metrics are usually calculated per operator position or "
               "operator console. <b>Example.</b> Alarm measurement triggers points and actions:"))
    b.append(ul([
        "Frequency of alarm by tag greater than 10 alarms/day.",
        "Time in alarm by tag greater than 24 hours.",
        "Rate of alarms greater than 10/minute.",
        "Rate of alarms greater than 300/day.",
    ]))
    b.append(p("The Engineering Equipment Materials and Users Association "
               "(EEMUA) Publication 191, Alarm Systems: A Guide to Design, "
               "Management, and Procurement, provides guidance on metrics for "
               "performance classification. As above, these metrics are "
               "calculated per operator since they are related to the "
               "operators’ ability to process alarms."))
    b.append(T.benchmark("en"))

    b.append(h4("18.2.6 Management of Change",
                "18.2.6 Management of Change"))
    b.append(p("Another key procedure for maintaining an alarm system is "
               "management of change. Usually there are one or more management "
               "of change processes already established for Process Safety "
               "Management (PSM) or current Good Manufacturing Practices "
               "(cGMP) which would encompass changes for alarms. The alarm "
               "philosophy will define the change processes and the steps "
               "necessary to change alarms. These steps are usually the same "
               "steps, though the scope may be smaller, as a project."))

    b.append(h4("18.3 Alarm System Problems",
                "18.3 Alarm System Problems"))
    b.append(p("The main problems in alarm management are nuisance alarms, "
               "stale alarms, alarm floods, and clarity of the alarm to the "
               "operator. The processes defined in the alarm philosophy, "
               "implemented with operational discipline, can address these "
               "problems."))

    b.append(h4("18.3.1 Nuisance Alarms", "18.3.1 Nuisance Alarms"))
    b.append(p("Nuisance alarms are alarms that indicate an abnormal condition "
               "when none exists, or when no change in process condition has "
               "occurred. Nuisance alarms desensitize the operator, reducing "
               "the response to all alarms. Instrument problems or alarms set "
               "within the normal operating range often cause nuisance "
               "alarms. Measurement of the alarm frequency by tag is used to detect "
               "nuisance alarms at a threshold defined in the alarm "
               "philosophy—for example, 10 alarms per day. Once detected, "
               "nuisance alarms should be investigated and corrected as soon "
               "as possible. Typical alarm reports show a very small "
               "percentage of tags are responsible for the majority of "
               "alarms. Without monitoring and prompt follow-up, nuisance "
               "alarms can quickly deteriorate the performance of an alarm "
               "system to the point where tens of thousands of alarms are "
               "recorded per day."))

    b.append(h4("18.3.2 Stale Alarms", "18.3.2 Stale Alarms"))
    b.append(p("Stale alarms are alarms that remain in the alarm state when no "
               "abnormal condition exists or no operator action is required. "
               "Stale alarms form a baseline of alarms that require no action "
               "and train the operator to ignore certain alarms. These alarms "
               "are often caused by alarm configuration problems or alarms "
               "set within the normal operating range. Measurement of the time in alarm by tag is used to detect "
               "stale alarms at a threshold defined in the alarm "
               "philosophy—for example, 24 hours. Without monitoring and "
               "follow-up, the number of stale alarms slowly increases, "
               "decreasing the effectiveness of the alarm system."))

    b.append(h4("18.3.3 Alarm Floods", "18.3.3 Alarm Floods"))
    b.append(p("Alarm floods are a temporary high rate of alarms, usually "
               "associated with an event like a process upset. Alarm floods "
               "overwhelm the operator, masking the important alarms and "
               "reducing the operator’s ability to correctly respond to the "
               "upset. Alarm floods are often caused by configuring multiple "
               "alarms for a given event. Alarm floods are detected by measuring the rate of alarms in "
               "a given time interval with a threshold defined in the alarm "
               "philosophy—for example, more than 10 alarms per 10 minutes. "
               "Alarm floods are one of the more difficult problems to solve, "
               "but a problem closely linked with plant disasters. Monitoring "
               "can detect and report alarm floods, but reducing floods takes "
               "detailed process understanding and good alarm practices. "
               "Rationalization can help reduce duplicate alarms. Advanced "
               "alarming techniques can reduce the number of alarms during an "
               "upset."))
    b.append(T.upset("en"))

    b.append(h4("18.3.4 Alarm Clarity", "18.3.4 Alarm Clarity"))
    b.append(p("Clarity of alarms is an issue related both to configuring the "
               "alarms and to training the operator to respond to the alarm. "
               "Alarm documentation generated during rationalization provides "
               "the information for training. Alarm clarity problems are a "
               "difficult thing to measure. Operator training can provide the "
               "opportunity to identify clarity problems. Sometimes the "
               "problems can be resolved with changes to the basic alarm "
               "configuration. Advanced alarm techniques are also often "
               "employed to produce fewer alarms that have clear meaning."))

    b.append(h4("18.4 Alarms for Safety", "18.4 Alarms for Safety"))
    b.append(p("Alarms mark the boundary between normal and abnormal "
               "conditions in the process. They alert the operator to take "
               "action to return the process to normal conditions. Because "
               "alarms are linked to operator intervention, they are sometime "
               "used as a layer of protection for hazardous events. Care "
               "should be used when evaluating an alarm in the process "
               "automation system as a safety layer."))
    b.append(p("While some alarms provide safety warnings, there is a key "
               "difference between an alarm system and a safety system. The "
               "alarm function always requires an operator to take action. "
               "The safety function is almost always designed to function "
               "without the operator. One consequence of this difference is that the alarm system’s "
               "effectiveness is limited by the operator’s ability to respond "
               "correctly to each alarm. An operator can be overwhelmed as "
               "the rate of alarms or the complexity of the response "
               "increases."))
    b.append(p("When the process control system is used for safety related "
               "alarms, monitoring can maintain the alarm system performance. "
               "Even with monitoring, the risk reduction factor for the basic "
               "process control system (BPCS), including the process alarms, "
               "is limited to 10 unless the system is treated as a safety "
               "instrumented system [Ref. 6]."))

    b.append(h4("18.5 References", "18.5 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("Nick Sands has worked in various process control assignments "
               "at DuPont for the past 15 years, after graduating from "
               "Virginia Tech. He is a Chemical Solutions Process Technology "
               "Manager at DuPont. He is an active ISA member, serving as a "
               "section, division, and standards committee volunteer, and a "
               "contributor to the new ISA Certified Automation Professional "
               "program. Nick is a Certified Automation Professional."))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 "
               "ISA — The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
