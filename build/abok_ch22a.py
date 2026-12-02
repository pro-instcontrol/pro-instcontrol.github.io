# -*- coding: utf-8 -*-
"""ABOK Unit 22 — Topic 22, Safe Use and Application of Electrical Apparatus.

Prose writer A: sections 22.1 through 22.3.2 in Vietnamese and English.
Figure 22-1 is inserted at the end of 22.3.2 with a lead-in sentence that
points forward to the comparison of protection types in the next section.
Tables come from abok_tbl221. The integration shell supplies the topic
highlights, sections 22.3.3-22.5, the author bio and the source note.
"""
from abok_common import h4, p, ul, fig
import abokfig22 as F
import abok_tbl221 as T


def body_vi():
    b = []

    b.append(h4("22.1 Giới thiệu", "22.1 Introduction"))
    b.append(p("Bài viết này thảo luận các cách bảo đảm thiết bị điện không "
               "gây nguy hiểm cho con người hoặc cho nhà máy. Xem một chương "
               "khác để thảo luận về An toàn Quy trình và Hệ thống an toàn "
               "thiết bị (Process Safety and Safety Instrumented Systems) — "
               "bảo vệ nhà máy trước nguy cơ thiết bị không thực hiện được "
               "chức năng của nó trong một hệ thống điều khiển hoặc trong một "
               "vòng an toàn thiết bị (safety instrumented loop - SIL)."))
    b.append(p("Những tiến bộ trong nửa thế kỷ qua đã giúp việc lựa chọn "
               "thiết bị an toàn trở nên dễ dàng hơn nhiều. Việc chuẩn hóa "
               "các yêu cầu an toàn đa dụng (general purpose) đã làm cho có "
               "thể thiết kế một sản phẩm duy nhất được chấp nhận, chỉ với "
               "những sửa đổi rất nhỏ (nếu có), ở mọi quốc gia. Việc chấp "
               "nhận rộng rãi các tiêu chuẩn chung trong chế tạo và lựa chọn "
               "thiết bị dùng ở các vị trí nguy hiểm đang tiến triển, nhưng "
               "quá trình chuyển đổi từ những thực hành quốc gia đã được "
               "chấp nhận từ lâu sang một thực hành quốc tế hoặc hài hòa "
               "khác đi đôi chút tự nhiên bị chậm lại bởi những khác biệt "
               "lịch sử về triết lý. Trọng tâm của bài viết này là các khía "
               "cạnh chung trong thiết kế và sử dụng. Những khác biệt hiện "
               "nay giữa các tiêu chuẩn, bộ luật và thực hành quốc gia sẽ "
               "được giảm bớt trong những năm tới. Để bảo đảm an toàn, người "
               "sử dụng ở bất kỳ nơi nào cũng phải lựa chọn, lắp đặt và sử "
               "dụng thiết bị phù hợp với các tiêu chuẩn và bộ luật địa "
               "phương."))
    b.append(p("Các tiêu chuẩn an toàn đa dụng đề cập đến các yêu cầu về cấu "
               "tạo nhằm bảo đảm nhân sự không bị thương do điện giật, bề "
               "mặt nóng hoặc bộ phận chuyển động — và thiết bị không trở "
               "thành nguồn gây cháy. Các yêu cầu về chế tạo thiết bị để bảo "
               "đảm nó không trở thành nguồn gây đánh lửa khí, hơi hoặc bụi "
               "dễ cháy được chồng lên các yêu cầu đa dụng đối với thiết bị "
               "dùng ở những nơi có thể có khí quyển nổ. Tại tất cả các quốc "
               "gia công nghiệp hóa, và nhiều quốc gia đang phát triển, "
               "thông lệ là mọi thiết bị điện đều phải được chứng nhận là "
               "đáp ứng các tiêu chuẩn an toàn này. Phòng thí nghiệm độc lập "
               "được yêu cầu đối với thiết bị được bảo vệ chống nổ, nhưng "
               "trong một số trường hợp, việc tuân thủ các yêu cầu đa dụng "
               "có thể do nhà sản xuất công bố, chịu sự giám sát nghiêm ngặt "
               "của bên thứ ba. Như vậy, sau khi người sử dụng đã lựa chọn "
               "được thiết bị mình muốn dùng, người đó có thể tin rằng thiết "
               "bị đáp ứng các tiêu chuẩn cấu tạo áp dụng nếu nó được chứng "
               "nhận hoặc phê duyệt. Người sử dụng có trách nhiệm lắp đặt và "
               "sử dụng thiết bị theo cách bảo đảm an toàn được thiết kế sẵn "
               "trong thiết bị không bị suy giảm trong quá trình sử dụng."))

    b.append(h4("22.2 Triết lý của các yêu cầu đa dụng",
                "22.2 Philosophy of General Purpose Requirements"))
    b.append(p("Bảo vệ chống điện giật được cung cấp bằng các quy tắc cấu tạo "
               "dựa trên nhận định rằng điện áp dưới khoảng 30V dòng xoay "
               "chiều (AC), 42.4V đỉnh, hoặc 60V dòng một chiều (DC) không "
               "gây nguy cơ điện giật chết người trong sử dụng công nghiệp "
               "hoặc gia đình thông thường, trong khi tiếp xúc với điện áp "
               "cao hơn có thể đe dọa tính mạng. Vì vậy, các quy tắc thiết kế "
               "quy định lớp cách điện, khoảng cách tối thiểu hoặc vách ngăn "
               "giữa các mạch điện áp thấp và các mạch điện áp cao hơn, để "
               "ngăn chúng tiếp xúc nhau làm cho một mạch điện áp rất thấp "
               "có thể chạm tới trở nên nguy hiểm. Cấu tạo phải bảo đảm các "
               "mạch điện áp cao hơn không thể bị chạm tới trong vận hành "
               "bình thường hoặc do phơi bày ngẫu nhiên các bộ phận có điện. "
               "Bất kỳ bộ phận kim loại hở nào cũng phải được tiếp địa hoặc "
               "được bảo vệ bằng cách khác để không bị nhiễm điện áp nguy "
               "hiểm."))
    b.append(p("Bảo vệ chống tiếp xúc với bộ phận nóng hoặc bộ phận chuyển "
               "động được thực hiện nhờ vỏ bọc, hoặc nhờ các tấm chắn và khóa "
               "liên động (guards and interlocks)."))
    b.append(p("Để ngăn thiết bị trở thành nguồn khởi phát cháy, các tiêu "
               "chuẩn cấu tạo quy định lựa chọn vật liệu cẩn thận dựa trên "
               "độ tăng nhiệt của các bộ phận, khoảng hở tối thiểu giữa các "
               "bộ phận dẫn điện để ngăn ngắn mạch, và vỏ bọc để ngăn mọi hồ "
               "quang hoặc tia lửa thoát ra khỏi thiết bị."))
    b.append(p("Hướng dẫn, cảnh báo và sơ đồ lắp đặt được các cơ quan phê "
               "duyệt bên thứ ba đánh giá như một phần của quy trình phê "
               "duyệt, bên cạnh việc đánh giá sự phù hợp với các quy tắc cấu "
               "tạo. Người sử dụng phải lắp đặt và sử dụng thiết bị theo các "
               "quy định và tài liệu này để bảo đảm an toàn."))

    b.append(h4("22.3 Thiết bị dùng ở nơi có thể có nồng độ khí, hơi hoặc "
                "bụi gây nổ",
                "22.3 Equipment for Use Where Explosive Concentrations of "
                "Gas, Vapor, or Dust Might be Present"))
    b.append(p("Thiết bị dự định dùng ở các vị trí nguy hiểm luôn được ghi "
               "nhãn về các vị trí nguy hiểm mà việc sử dụng được phép và "
               "về loại bảo vệ được tích hợp, và gần như luôn được chứng "
               "nhận bởi một cơ quan phê duyệt độc lập. Người sử dụng có thể "
               "dựa vào nhãn này khi lựa chọn thiết bị để sử dụng."))

    b.append(h4("22.3.1 Phân loại khu vực", "22.3.1 Area Classification"))
    b.append(p("Bất kỳ hệ thống phân loại khu vực nguy hiểm nào cũng xác "
               "định loại vật liệu dễ cháy có thể hiện diện và xác suất hiện "
               "diện của nó. Ở Bắc Mỹ và một số nơi khác, có hai cách gọi tên "
               "để biểu thị loại và xác suất: Class, Group và Division, cùng "
               "với cách dùng quốc tế hơn gần đây là Material Class và Zone. "
               "Một hệ thống thứ ba, được đưa vào ở Cộng đồng Châu Âu (EC), "
               "cũng đề cập đến bản chất và mức độ nguy hiểm, và cũng được "
               "áp dụng cho những nơi tồn tại nguy hiểm khác ngoài nguy cơ "
               "nổ. Class và Group hoặc Material Group xác định bản chất của "
               "vật liệu nguy hiểm có thể hiện diện. Division hoặc Zone cho "
               "biết xác suất khu vực đó có nồng độ vật liệu dễ cháy."))
    b.append(T.material_classes("vi"))
    b.append(p("Trong thực hành quốc tế, nguy hiểm trong khai thác mỏ được "
               "ký hiệu là Group I, do khả năng hiện diện đồng thời của khí "
               "mê-tan và bụi. Thiết bị dùng trong hầm mỏ được chế tạo để "
               "bảo vệ chống lại cả hai nguy hiểm trong một môi trường khắc "
               "nghiệt về thể chất và hóa học. Các cơ sở công nghiệp được "
               "ký hiệu là Group II, và các khí cùng hơi được phân loại như "
               "sau."))
    b.append(p("Mức độ nguy hiểm được thể hiện bằng ký hiệu Zone:"))
    b.append(ul([
        "Zone 0, Zone 20 – khí quyển nguy hiểm hoặc mây bụi có thể hiện diện "
        "liên tục hoặc trong một tỷ lệ lớn thời gian",
        "Zone 1, Zone 21 – khí quyển nguy hiểm hoặc mây bụi có thể hiện diện "
        "không liên tục",
        "Zone 2, Zone 22 – khí quyển nguy hiểm hoặc mây bụi chỉ hiện diện "
        "trong điều kiện bất thường, như sau khi thiết bị hoặc vật chứa bị "
        "hỏng.",
    ]))
    b.append(p("Như vậy, Class I, Division 1 bao gồm Zone 0 và Zone 1, còn "
               "Class I, Div. 2 = Zone 2. Và Class II, Division 1 bao gồm "
               "Zone 20 và Zone 21, còn Class II, Div. 2 = Zone 22."))
    b.append(T.group_equivalences("vi"))

    b.append(h4("22.3.2 Cấp nhiệt độ", "22.3.2 Temperature Class"))
    b.append(p("Thiết bị điện thường tạo ra những vùng có nhiệt độ đủ cao để "
               "đánh lửa vật liệu mà nó có thể tiếp xúc. Để cho phép người "
               "sử dụng bảo đảm thiết bị sẽ không trở thành nguồn đánh lửa "
               "do nhiệt, nhà sản xuất phải ghi rõ giá trị nhiệt độ cao nhất "
               "đạt được ở bộ phận có thể tiếp xúc với hỗn hợp nổ hoặc hỗn "
               "hợp dễ cháy."))
    b.append(p("Hiện nay, điều này thường được thực hiện bằng cách quy định "
               "một Cấp nhiệt độ (Temperature Class). Các cấp này được định "
               "nghĩa trong bảng dưới đây. Các cấp không có hậu tố được công "
               "nhận quốc tế. Các cấp có hậu tố được định nghĩa ở Bắc Mỹ, vì "
               "nhiều giới hạn nhiệt độ trung gian đã được định nghĩa trong "
               "các bộ luật hoặc tiêu chuẩn điện trước năm 1971. Trong thực "
               "tế, cấp T4 an toàn cho mọi chất trừ carbon disulphide và có "
               "thể một hoặc hai hơi khác. Nhiệt độ bề mặt tối đa của một số "
               "thiết bị dùng ở khu vực nhiều bụi có thể do tiêu chuẩn thử "
               "nghiệm quy định và có thể không được ghi trên thiết bị."))
    b.append(T.temperature_class("vi"))
    b.append(p("Phần tiếp theo so sánh các loại bảo vệ phổ biến và nơi có thể "
               "dùng từng loại; Hình 22-1 tóm tắt phạm vi áp dụng của "
               "chúng."))
    b.append(fig(1, F.fig_f221()))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("22.1 Introduction", "22.1 Introduction"))
    b.append(p("This article discusses ways to ensure electrical equipment "
               "does not endanger personnel or plant. See another chapter for "
               "a discussion of Process Safety and Safety Instrumented "
               "Systems\N{EM DASH}protecting the plant against the risk of "
               "equipment failing to perform its function in a control system "
               "or in a safety instrumented loop (SIL)."))
    b.append(p("Developments during the past half century have greatly eased "
               "the selection of safe equipment. Standardization of general "
               "purpose safety requirements has made it possible to design a "
               "single product that is acceptable with very minor "
               "modifications, if any, in all nations. Worldwide adoption of "
               "common standards progresses for constructing and selecting "
               "equipment for use in hazardous locations, but transition from "
               "long-accepted national practices to adopt a somewhat "
               "different international or harmonized practice is, of "
               "necessity, slowed by historical differences in philosophy. "
               "Emphasis in this article is on the common aspects of design "
               "and use. Present day differences in national standards, codes "
               "and practices will be reduced in coming years. To ensure "
               "safety, a user anywhere must select, install, and use "
               "equipment in accordance with local standards and codes."))
    b.append(p("General purpose safety standards address construction "
               "requirements that ensure personnel will not be injured by "
               "electrical shock, hot surfaces or moving parts\N{EM DASH}and "
               "that the equipment will not become a fire hazard. Requirements "
               "for constructing apparatus to ensure it does not become a "
               "source of ignition of flammable gases, vapors, or dusts are "
               "superimposed on the general purpose requirements in equipment "
               "to be used where potentially explosive atmospheres may be "
               "present. The practice in all industrialized countries, and in "
               "many developing countries, is that all electrical equipment "
               "must be certified as meeting these safety standards. An "
               "independent laboratory is mandated for explosion-protected "
               "apparatus but, in some cases, adherence to general purpose "
               "requirements may be claimed by the manufacturer, subject to "
               "strict oversight by a third party. Thus, once a user has "
               "selected the equipment he or she wants to use, the user can be "
               "assured it meets the applicable construction standards if it "
               "is certified or approved. It is the user\u2019s duty to "
               "install and use the equipment in a "
               "manner that ensures that safety designed into the equipment "
               "is not compromised in use."))

    b.append(h4("22.2 Philosophy of General Purpose Requirements",
                "22.2 Philosophy of General Purpose Requirements"))
    b.append(p("Protection against electrical shock is provided by "
               "construction rules that recognize voltages below about 30V "
               "alternating current (AC), 42.4V peak, or 60 volts direct "
               "current (DC) don\N{RIGHT SINGLE QUOTATION MARK}t pose danger "
               "of electrocution in normal industrial or domestic use, whereas "
               "contact with higher voltages may be life threatening. Design "
               "rules, therefore, specify insulation, minimum spacings, or "
               "partitions between low voltage circuits and higher voltage "
               "ones to prevent them from contacting each other so that an "
               "accessible extra low voltage circuit becomes hazardous. "
               "Construction must ensure higher voltage circuits cannot be "
               "touched in normal operation or by accidental exposure of live "
               "parts. Any exposed metallic parts must be grounded or "
               "otherwise protected from being energized from hazardous "
               "voltages."))
    b.append(p("Protection against contact with hot parts or moving parts is "
               "provided by the enclosure, or by guards and interlocks."))
    b.append(p("To prevent the apparatus from being the initiator of a fire, "
               "construction standards specify careful selection of materials "
               "with respect to temperature rises of parts, minimum clearances "
               "between conductive parts to prevent short circuiting, and "
               "enclosure to prevent any arcs or sparks from leaving the "
               "equipment."))
    b.append(p("Instructions, warnings, and installation diagrams are assessed "
               "by third party approval authorities, as part of the approval "
               "process, in addition to evaluating conformity to construction "
               "rules. The user must install and use apparatus in accordance "
               "with these specifications and documents to ensure safety."))

    b.append(h4("22.3 Equipment for Use Where Explosive Concentrations of "
                "Gas, Vapor, or Dust Might be Present",
                "22.3 Equipment for Use Where Explosive Concentrations of "
                "Gas, Vapor, or Dust Might be Present"))
    b.append(p("Equipment intended for use in hazardous locations is always "
               "marked for the hazardous locations in which use is permitted "
               "and the kind of protection incorporated, and it is almost "
               "always certified by an independent approval authority. The "
               "user may depend on this marking when selecting equipment for "
               "use."))

    b.append(h4("22.3.1 Area Classification", "22.3.1 Area Classification"))
    b.append(p("Any hazardous area classification system defines the kind of "
               "flammable material that could be present, and the probability "
               "that it will be present. In North America and some other "
               "locations, two nomenclatures are in use to denote type and "
               "probability: Class, Group and Division, and the more recent "
               "international usage of Material Class and Zone. A third "
               "system, introduced in the European Community (EC), also "
               "addresses the nature and degree of hazard, and is applied also "
               "to locations where hazards other than an explosion exist. "
               "Class and Group or Material Group defines the nature of the "
               "hazardous material that may be present. Division or Zone "
               "indicates the probability of the location having a flammable "
               "concentration of the material."))
    b.append(T.material_classes("en"))
    b.append(p("In international practice, mining hazards are denoted as Group "
               "I, due to potential presence of both methane and dust. "
               "Equipment for use in mines is constructed to protect against "
               "both hazards in a physically and chemically arduous "
               "environment. Industrial facilities are denoted as Group II "
               "and the gases and vapors are classified as follows."))
    b.append(p("The degree of hazard is given by the Zone designation:"))
    b.append(ul([
        "Zone 0, Zone 20 \N{EN DASH} hazardous atmosphere or dust cloud may "
        "be present continuously or a large percentage of the time",
        "Zone 1, Zone 21 \N{EN DASH} hazardous atmosphere or dust cloud may "
        "be present intermittently",
        "Zone 2, Zone 22 \N{EN DASH} hazardous atmosphere or dust cloud "
        "present only abnormally, as after equipment or containment failure.",
    ]))
    b.append(p("Thus, Class I, Division 1 includes Zone 0 and Zone 1, and "
               "Class I, Div. 2 = Zone 2. And, Class II, Division 1 includes "
               "Zone 20 and Zone 21, and Class II, Div. 2 = Zone 22."))
    b.append(T.group_equivalences("en"))

    b.append(h4("22.3.2 Temperature Class", "22.3.2 Temperature Class"))
    b.append(p("Electrical apparatus often develops areas of sufficiently "
               "high temperature to ignite a material it may contact. To "
               "allow the user to ensure equipment will not become a thermal "
               "source of ignition, the manufacturer must indicate the value "
               "of the highest temperature reached by a part that is "
               "accessible to the explosive or combustible mixture."))
    b.append(p("At present this is most often done by specifying a Temperature "
               "Class. These are defined in the table below. Classes without "
               "a suffix are internationally recognized. Those with suffixes "
               "are defined in North America, because many intermediate "
               "temperature limits were defined in electrical codes or "
               "standards prior to 1971. As a practical matter, a T4 class is "
               "safe for all but carbon disulphide and perhaps one or two "
               "other vapors. The maximum surface temperature for some "
               "equipment for use in dusty locations may be controlled by the "
               "testing standard and may not be marked on the equipment."))
    b.append(T.temperature_class("en"))
    b.append(p("The next section compares the common types of protection and "
               "where each may be used; Figure 22-1 summarizes their "
               "applicability."))
    b.append(fig(1, F.fig_f221()))

    return "".join(b)
