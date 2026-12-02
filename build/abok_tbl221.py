# -*- coding: utf-8 -*-
"""Safe use and application of electrical apparatus (ABOK Unit 22) — six bilingual tables.

Transcribed from work/abok_ch22_survey.md (authoritative table data) and
formatted to work/abok_ch22_brief.md. The printed codes and values are kept
verbatim in both languages: `Group A –Acetylene`, `Div. 1`, `100cc`, `1cc`,
`2/3 rating`, `nA`/`nC`/`nR`/`nL`, `30V`, `40 microjoules`, `IP6X`,
`tDA20 or tDA21or tDA22`, `ortDB22` and the three printed typos
`of by damage`, `etc..`, `ao ignition`. Only descriptive cell text is
translated.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402


# -------------------------------------------------------------- Table 22-1
HEAD_CLASS_EN = [
    "Class I<br>Gases and Vapors",
    "Class II<br>Combustible Dusts",
    "Class III<br>Ignitable Flyings",
]
HEAD_CLASS_VI = [
    "Class I<br>Khí và hơi",
    "Class II<br>Bụi dễ cháy",
    "Class III<br>Sợi bay dễ bắt cháy",
]

# Row 1 of the tbody carries the NEC groups; row 2 the grouping criterion
# (printed only under Class I); rows 4 and 6 are the two group headers.
ROWS_CLASS_EN = [
    [
        "Group A –Acetylene<br>"
        "Group B – Hydrogen, butadiene, ethylene oxide, etc.<br>"
        "Group C – Ethyl ether, cyclopropane, ethylene, etc.<br>"
        "Group D – Gasoline, common solvents, natural gas, vinyl chloride. "
        "Propylene, styrene, etc.",
        "Group E – Metallic dusts<br>"
        "Group F – Coal dust, carbon black and similar carbonaceous dusts<br>"
        "Group G – Grain dusts, plastics, sugar and other organic dusts",
        "No Groups assigned. Typical materials are kapok, cotton linters, "
        "nylon, flax, wood chips, which are not normally in suspension",
    ],
    [
        "Criteria for grouping – Ease of ignition by electric arc and/or "
        "passage of explosion through narrow gap",
        "",
        "",
    ],
    "Division 1",
    [
        "Continuous or intermittent hazard, as in below grade pits in "
        "Division 2 locations, near sources of release, such as packing "
        "glands, open kettles or vents, or where release of material and "
        "damage to electrical equipment may occur simultaneously.",
        "Dust cloud of flammable concentration exists periodically, "
        "frequently, or intermittently, as near processing equipment.<br>"
        "Where conducting dust may accumulate.",
        "Where cotton, Spanish moss, etc. are manufactured or processed.",
    ],
    "Division 2",
    [
        "Areas below grade in unclassified location, or adjacent to "
        "Division 1 locations, or where flammable liquids are stored or "
        "piped in closed systems, or Div. 1 locations made nonhazardous by "
        "forced ventilation",
        "Where failure of equipment may release a cloud or where dust layers "
        "deposited on floor or equipment may be resuspended as a cloud.",
        "Areas where materials are stored or handled.",
    ],
]

ROWS_CLASS_VI = [
    [
        "Group A –Acetylene<br>"
        "Group B – Hydrogen, butadiene, ethylene oxide, etc.<br>"
        "Group C – Ethyl ether, cyclopropane, ethylene, etc.<br>"
        "Group D – Gasoline, dung môi thông thường, khí tự nhiên, vinyl "
        "chloride. Propylene, styrene, etc.",
        "Group E – Bụi kim loại<br>"
        "Group F – Bụi than, carbon black và các bụi cacbon tương tự<br>"
        "Group G – Bụi ngũ cốc, nhựa, đường và các bụi hữu cơ khác",
        "Không phân nhóm. Vật liệu tiêu biểu là kapok, cotton linters, "
        "nylon, flax, wood chips, thường không ở trạng thái lơ lửng.",
    ],
    [
        "Tiêu chí phân nhóm – Mức dễ bắt cháy bởi hồ quang điện và/hoặc "
        "sự lan truyền của vụ nổ qua khe hẹp",
        "",
        "",
    ],
    "Division 1",
    [
        "Nguy hiểm liên tục hoặc gián đoạn, như ở các hố dưới mặt đất trong "
        "vị trí Division 2, gần nguồn phát thải như vòng đệm kín, nồi hở hoặc "
        "cửa thông hơi, hoặc nơi vật liệu có thể thoát ra và thiết bị điện "
        "có thể bị hư hỏng đồng thời.",
        "Đám mây bụi có nồng độ dễ cháy tồn tại định kỳ, thường xuyên hoặc "
        "gián đoạn, như gần thiết bị chế biến.<br>"
        "Nơi bụi dẫn điện có thể tích tụ.",
        "Nơi bông, rêu Tây Ban Nha, etc. được sản xuất hoặc chế biến.",
    ],
    "Division 2",
    [
        "Khu vực dưới mặt đất ở vị trí không phân loại, hoặc kề cận vị trí "
        "Division 1, hoặc nơi chất lỏng dễ cháy được lưu trữ hoặc dẫn qua "
        "hệ thống kín, hoặc vị trí Div. 1 được làm không nguy hiểm bằng "
        "thông gió cưỡng bức",
        "Nơi hỏng hóc thiết bị có thể giải phóng đám mây hoặc nơi lớp bụi "
        "lắng trên sàn hoặc thiết bị có thể bay lại thành đám mây.",
        "Khu vực lưu trữ hoặc xử lý vật liệu.",
    ],
]

CAP_CLASS = {
    "vi": "Bảng 22-1 · Phân loại vật liệu, nhóm và phân vùng – National "
          "Electrical Code (NEC) Article 500",
    "en": "Table 22-1 · Material Classes and Groups and Divisions – National "
          "Electrical Code (NEC) Article 500",
}


# ------------------------------------------------- unnumbered equivalence box
HEAD_EQ_EN = ["IEC material group", "NEC group"]
HEAD_EQ_VI = ["Nhóm vật liệu IEC", "Nhóm NEC"]

ROWS_EQ_EN = [
    [
        "Material group IIA - equivalent to Group D<br>"
        "Material group IIB - equivalent to Group C<br>"
        "Material group IIC - equivalent to Groups A and B",
        "Alternatively:<br>Group A = IIC",
    ],
    ["", "Group B = IIB + Hydrogen"],
    ["", "Group C = IIB"],
    ["", "Group D = IIA"],
]

ROWS_EQ_VI = [
    [
        "Nhóm vật liệu IIA - tương đương Group D<br>"
        "Nhóm vật liệu IIB - tương đương Group C<br>"
        "Nhóm vật liệu IIC - tương đương Group A và B",
        "Ngoài ra:<br>Group A = IIC",
    ],
    ["", "Group B = IIB + Hydrogen"],
    ["", "Group C = IIB"],
    ["", "Group D = IIA"],
]

CAP_EQ = {
    "vi": "Bảng · Tương đương nhóm vật liệu",
    "en": "Table · Material group equivalences",
}


# ------------------------------------------- unnumbered temperature-class table
HEAD_TEMP_EN = [
    "Maximum Temperature<br>°C",
    "Maximum Temperature<br>°F",
    "Temperature Class",
]
HEAD_TEMP_VI = [
    "Nhiệt độ tối đa<br>°C",
    "Nhiệt độ tối đa<br>°F",
    "Cấp nhiệt độ",
]

ROWS_TEMP = [
    ["450", "842", "T1"],
    ["300", "572", "T2"],
    ["280", "536", "T2A"],
    ["260", "500", "T2B"],
    ["230", "446", "T2C"],
    ["215", "419", "T2D"],
    ["200", "392", "T3"],
    ["180", "356", "T3A"],
    ["165", "329", "T3B"],
    ["160", "320", "T3C"],
    ["135", "275", "T4"],
    ["120", "248", "T4A"],
    ["100", "212", "T5"],
    ["85", "185", "T6"],
]

CAP_TEMP = {
    "vi": "Bảng · Cấp nhiệt độ",
    "en": "Table · Temperature Class",
}


# -------------------------------------------------------------- Table 22-2
HEAD_PROT_EN = [
    "Type of Protection",
    "Protection Concept",
    "Salient Construction Features",
    "User Duties to Maintain Safe Installation",
]
HEAD_PROT_VI = [
    "Loại bảo vệ",
    "Khái niệm bảo vệ",
    "Đặc điểm cấu tạo nổi bật",
    "Nhiệm vụ của người dùng để duy trì lắp đặt an toàn",
]

ROWS_PROT_EN = [
    [
        "d – flameproof/explosionproof",
        "An explosion inside the enclosure is not transmitted to the outside "
        "flammable atmosphere through gaps, shaft clearances, of by damage "
        "to the enclosure.",
        "Heavy walls, usually cast metal, but may be plastic in small sizes.<br>"
        "Joints are tight fitting bolted flanges with narrow gaps or close "
        "fitting multiple threads.<br>"
        "Shaft clearances very small.<br>"
        "Small thick windows in reinforced mounting. Seals in wiring system "
        "complete the flameproof enclosure.",
        "Ensure all bolts and threaded joints are tight and remain so. Ensure "
        "damage by corrosion or accident detected and corrected. Remove "
        "covers only if area nonhazardous, and ensure joints are clean, and "
        "undamaged before covers are replaced.<br>"
        "Ensure all seals are installed per codes.",
    ],
    [
        "p – pressurized",
        "Positive pressure of air, or sometimes inert gas, inside the "
        "enclosure prevents entry of flammable gases, vapors and dusts.",
        "Electrical equipment may be of standard design, though cost of "
        "supplying leaking pressurization medium may require sealing of "
        "openings.<br>"
        "User may supply controls, interlocks, alarms, and warning labels "
        "required to ensure safe operation, but certified assemblies of "
        "apparatus and controls are available.",
        "Periodic check to ensure that pressure or flow-actuated alarm or "
        "interlock works as designed. Enforce rules against energizing "
        "without ensuring enclosure is free of explosive materials if "
        "purging is not automatic.",
    ],
    [
        "i – intrinsic safety",
        "Extremely conservative construction rules and limits on current and "
        "voltage available, even after failures, reduce probability to nearly "
        "zero that any failure in component or wiring has enough energy to "
        "ignite a flammable material. The only standard protection concept "
        "recognized safe in Zone 0.<br>"
        "Only protection concept generally suited for some servicing while "
        "energized without ‘hot permit.’<br>"
        "ia – safe in Zone 0 or 1.<br>"
        "ib – safe in Zone 1.",
        "Useful primarily for low power measurement and control applications "
        "(Note 1). Control of power ratings on components and stringent rules "
        "for spacings between conductors demands design for intrinsic safety "
        "from inception for apparatus located in Div. 1 or Zone 0/1 location. "
        "Isolating assemblies (barriers) can permit connection of general "
        "purpose equipment in a safe or Div. 2/Zone 2 location to "
        "intrinsically safe apparatus in the field. Stringent limitations on "
        "capacitance and inductance of field wiring and apparatus.",
        "Essential that installation instructions, especially limits of "
        "inductance and capacitance of field apparatus and wiring, and "
        "grounding, be observed. Administrative controls must ensure that "
        "changes to the installation or addition of a new device do not "
        "violate installation rules and restrictions, and that i(b) apparatus "
        "is used only in Zone 1, not Zone 0.",
    ],
    [
        "e – increased safety",
        "Originated as conservative design to reduce probability of ignition "
        "capable arc developing in non-sparking rotating machinery, but same "
        "principles applied to terminals, connection facilities, resistance "
        "heaters, transformers, etc..<br>"
        "Type e construction often used for connection facilities of "
        "flameproof enclosures, and in conjunction with flameproof enclosures "
        "in switchgear.",
        "In rotating machines stator-rotor gaps are wider than normal to avoid "
        "frictional sparking. Coils are conservatively designed to reduce "
        "temperature rise and must be impregnated. Conservative rules for "
        "stating Temperature Class and selecting overcurrent protection "
        "devices to limiting temperature rise during short circuit and "
        "stalled rotor conditions.<br>"
        "Internal connections are robust, soldered, welded, etc., and external "
        "connection terminals must not be under voltage, shock or temperature "
        "cycling and must maintain a low resistance connection.",
        "Careful attention to specified ratings of protective devices, "
        "installation of external wiring. Safety is dependent upon equipment "
        "being operated within all specified ratings.",
    ],
    [
        "m – encapsulation",
        "Ignition capable elements sealed in encapsulant or potted to prevent "
        "exposure to flammable mixture.<br>"
        "ma – safe after two faults of encapsulated components, no switching "
        "contacts permitted, more robust construction than mb.<br>"
        "mb – safe after one fault. Less restrictive construction requirements.",
        "Devices up to volume of 100cc encapsulated with specified minimum "
        "wall thickness except for volumes less than 1cc.<br>"
        "Protection shall be maintained after faults). Creepage and clearances "
        "are defined which are presumed not to fault, as are certain "
        "components used at less than 2/3 rating.<br>"
        "Encapsulant is tested for water absorption and dielectric strength. "
        "Device tested over rated temperature range to ensure temperature "
        "rating of encapsulant and surface temperature class are not exceeded.",
        "Primary duty of user, in addition to ensuring only in zone permitted, "
        "is to ensure that encapsulated device is housed in a protective "
        "enclosure if it is not rated for unprotected mounting, and that "
        "ambient limits and power ratings are not exceeded in use.",
    ],
    [
        "n – Apparatus which is nonsparking in normal operation,<br>"
        "– Normally sparking apparatus prevented from being an ignition "
        "source by one of several methods.<br>"
        "– Circuits in which opens, shorts, or arcing contacts are energy "
        "limited in normal operation ao ignition does not occur.",
        "nA – nonsparking apparatus.<br>"
        "nC – sparking apparatus isolated from flammable atmosphere by "
        "enclosed break device, hermetic sealing, sealing, non-incendive "
        "component, or encapsulation.<br>"
        "nR – restricted breathing enclosure.<br>"
        "nL – energy limited apparatus.<br><br>"
        "Note 1. Single limiting values for voltage, power or energy cannot "
        "be stated, but most systems and devices operate at less than 30V, "
        "and a few watts, depending on the explosive material classification. "
        "However, electrostatic paint spray systems operating at kilovolts "
        "have been approved as intrinsically safe. Typical ignition energies "
        "in the standard test apparatus are 40 microjoules or higher.",
        "nA – rotating machines, low power measuring and control apparatus.<br>"
        "nC – enclosed break device in low volume enclosure strong and tight "
        "so explosion doesn't propagate outside if it should occur.<br>"
        "– hermetic seal is made by soldering, welding, etc.<br>"
        "– sealed device, a small enclosure made tight by means other than "
        "fused metal or glass.<br>"
        "– nonincendive component, construction such that arcing contact is "
        "incapable of causing ignition.<br>"
        "– restricted breathing enclosure<br>"
        "ignition-capable contacts, but so tight that outside flammable "
        "atmosphere in Zone 2 will not result in inside flammable<br>"
        "Internal temperature rise must be low.<br>"
        "– energy limited apparatus is assessed, in normal operation only, "
        "using ignition criteria for intrinsically safe.",
        "User must be especially aware of the conditions and limitations of "
        "use required by the certification documents or instructions, as "
        "ambient conditions are very important in assessing safety of each "
        "design.<br>"
        "Techniques depending on maintaining an inflammable atmosphere inside "
        "enclosure demand care in use, and inspection often enough to reveal "
        "any degradation of the enclosure integrity.",
    ],
]

ROWS_PROT_VI = [
    [
        "d – chống ngọn lửa/chống nổ",
        "Vụ nổ bên trong vỏ không truyền sang khí quyển dễ cháy bên ngoài qua "
        "các khe hở, khe hở trục, of by damage to the enclosure.",
        "Thành vỏ dày, thường bằng kim loại đúc, nhưng có thể bằng nhựa với "
        "kích thước nhỏ.<br>"
        "Mối nối là mặt bích bắt bulông khít với khe hở hẹp hoặc nhiều ren lắp "
        "khít chặt.<br>"
        "Khe hở trục rất nhỏ.<br>"
        "Cửa sổ nhỏ, dày, lắp gia cố. Các vòng đệm trong hệ thống dây dẫn "
        "hoàn thiện vỏ chống nổ.",
        "Đảm bảo tất cả bulông và mối nối ren được siết chặt và luôn giữ chặt. "
        "Phát hiện và khắc phục hư hỏng do ăn mòn hoặc tai nạn. Chỉ tháo nắp "
        "khi khu vực không nguy hiểm và đảm bảo mối nối sạch sẽ, không hư hỏng "
        "trước khi lắp lại nắp.<br>"
        "Đảm bảo tất cả vòng đệm được lắp theo quy chuẩn.",
    ],
    [
        "p – áp suất dương",
        "Áp suất dương của không khí, đôi khi là khí trơ, bên trong vỏ ngăn "
        "không cho khí, hơi dễ cháy và bụi xâm nhập.",
        "Thiết bị điện có thể thiết kế tiêu chuẩn, dù chi phí cung cấp môi "
        "tạo áp bị rò rỉ có thể đòi hỏi phải bịt kín các lỗ mở.<br>"
        "Người dùng có thể cung cấp điều khiển, liên khóa, báo động và nhãn "
        "cảnh báo cần thiết để đảm bảo vận hành an toàn, nhưng cũng có sẵn các "
        "cụm thiết bị và điều khiển được chứng nhận.",
        "Kiểm tra định kỳ để đảm bảo báo động hoặc liên khóa tác động theo áp "
        "suất hoặc lưu lượng hoạt động đúng thiết kế. Thi hành quy định cấm "
        "cấp điện khi chưa đảm bảo vỏ không còn vật liệu nổ nếu việc thổi rửa "
        "không tự động.",
    ],
    [
        "i – an toàn nội tại",
        "Các quy tắc kết cấu và giới hạn dòng điện, điện áp cực kỳ thận trọng, "
        "ngay cả sau hỏng hóc, đưa xác suất về gần bằng không là hỏng hóc ở "
        "linh kiện hoặc dây dẫn có đủ năng lượng để đốt cháy vật liệu dễ cháy. "
        "Đây là khái niệm bảo vệ tiêu chuẩn duy nhất được công nhận an toàn "
        "trong Zone 0.<br>"
        "Khái niệm bảo vệ duy nhất nhìn chung phù hợp để bảo trì khi vẫn có "
        "điện mà không cần ‘hot permit.’<br>"
        "ia – an toàn trong Zone 0 hoặc 1.<br>"
        "ib – an toàn trong Zone 1.",
        "Chủ yếu hữu ích cho đo lường và điều khiển công suất thấp (Note 1). "
        "Việc kiểm soát công suất định mức của linh kiện và quy tắc nghiêm "
        "ngặt về khoảng cách giữa dây dẫn đòi hỏi thiết kế an toàn nội tại ngay "
        "từ đầu cho thiết bị đặt tại vị trí Div. 1 hoặc Zone 0/1. Cụm cách ly "
        "(barriers) cho phép nối thiết bị đa năng ở vị trí an toàn hoặc "
        "Div. 2/Zone 2 với thiết bị an toàn nội tại tại hiện trường. Giới hạn "
        "nghiêm ngặt điện dung và độ tự cảm của dây dẫn và thiết bị hiện trường.",
        "Cần tuân thủ hướng dẫn lắp đặt, đặc biệt giới hạn độ tự cảm và điện "
        "dung của thiết bị và dây dẫn hiện trường, và tiếp địa. Kiểm soát hành "
        "chính phải đảm bảo các thay đổi đối với lắp đặt hoặc thêm thiết bị "
        "mới không vi phạm quy tắc và hạn chế lắp đặt, và thiết bị i(b) chỉ "
        "được dùng trong Zone 1, không dùng trong Zone 0.",
    ],
    [
        "e – an toàn tăng cường",
        "Ban đầu là thiết kế thận trọng nhằm giảm khả năng phát sinh hồ quang "
        "có khả năng gây cháy trong máy quay không phát tia lửa, nhưng nguyên "
        "tắc tương tự áp dụng cho cực đấu, phương tiện kết nối, máy sấy điện "
        "trở, máy biến áp, etc..<br>"
        "Kết cấu loại e thường dùng cho phương tiện đấu nối của vỏ chống nổ "
        "và kết hợp với vỏ chống nổ trong tủ điện.",
        "Trong máy quay, khe hở stato-roto rộng hơn bình thường để tránh tia "
        "lửa do ma sát. Cuộn dây được thiết kế thận trọng để giảm độ tăng "
        "nhiệt và phải được tẩm ngấm. Quy tắc thận trọng khi nêu Temperature "
        "Class và chọn thiết bị bảo vệ quá dòng nhằm hạn chế độ tăng nhiệt "
        "trong điều kiện ngắn mạch và roto bị kẹt.<br>"
        "Kết nối bên trong chắc chắn, hàn thiếc, hàn, etc., và cực đấu nối "
        "bên ngoài không chịu điện áp, va chạm hoặc chu trình nhiệt và phải "
        "duy trì kết nối điện trở thấp.",
        "Chú ý cẩn thận đến giá trị định mức quy định của thiết bị bảo vệ và "
        "việc lắp đặt dây dẫn bên ngoài. An toàn phụ thuộc vào việc thiết bị "
        "được vận hành trong mọi giá trị định mức quy định.",
    ],
    [
        "m – bọc kín",
        "Các phần tử có khả năng gây cháy được bịt kín trong vật liệu bọc hoặc "
        "đúc kín để tránh tiếp xúc với hỗn hợp dễ cháy.<br>"
        "ma – an toàn sau hai hỏng hóc của linh kiện được bọc, không cho phép "
        "tiếp điểm đóng cắt, kết cấu chắc chắn hơn mb.<br>"
        "mb – an toàn sau một hỏng hóc. Yêu cầu kết cấu ít nghiêm ngặt hơn.",
        "Thiết bị có thể tích đến 100cc được bọc với độ dày thành tối thiểu "
        "quy định, trừ thể tích nhỏ hơn 1cc.<br>"
        "Phải duy trì bảo vệ sau hỏng hóc). Khoảng cách rò và khoảng hở được "
        "xác định, giả định không bị hỏng, cũng như một số linh kiện dùng ở "
        "dưới 2/3 giá trị định mức.<br>"
        "Vật liệu bọc được thử nghiệm hút ẩm và độ bền điện môi. Thiết bị "
        "được thử trong dải nhiệt định mức để đảm bảo không vượt quá giá trị "
        "nhiệt định mức của vật liệu bọc và cấp nhiệt độ bề mặt.",
        "Nhiệm vụ chính của người dùng, ngoài việc đảm bảo chỉ dùng trong zone "
        "được phép, là đảm bảo thiết bị được bọc kín được đặt trong vỏ bảo vệ "
        "nếu không được đánh giá để lắp không bảo vệ, và không vượt quá giới "
        "hạn nhiệt độ môi trường và công suất định mức khi sử dụng.",
    ],
    [
        "n – Thiết bị không phát tia lửa trong vận hành bình thường,<br>"
        "– Thiết bị thường phát tia lửa được ngăn không trở thành nguồn gây "
        "cháy bằng một trong nhiều phương pháp.<br>"
        "– Các mạch mà thao tác đóng/cắt hoặc tiếp điểm phát hồ quang được "
        "giới hạn năng lượng trong vận hành bình thường ao ignition does not occur.",
        "nA – thiết bị không phát tia lửa.<br>"
        "nC – thiết bị phát tia lửa được cách ly với môi trường dễ cháy bằng "
        "thiết bị ngắt kín, bịt kín hermetic, làm kín, linh kiện không gây "
        "cháy hoặc bọc kín.<br>"
        "nR – vỏ thông hơi hạn chế.<br>"
        "nL – thiết bị năng lượng hạn chế.<br><br>"
        "Note 1. Không thể nêu giá trị giới hạn duy nhất cho điện áp, công "
        "suất hoặc năng lượng, nhưng hầu hết hệ thống và thiết bị hoạt động "
        "dưới 30V và vài watt, tùy theo phân loại vật liệu nổ. Tuy nhiên, hệ "
        "thống phun sơn tĩnh điện hoạt động ở mức kilovolts đã được phê duyệt "
        "là an toàn nội tại. Năng lượng đánh lửa điển hình trong thiết bị thử "
        "nghiệm tiêu chuẩn là 40 microjoules hoặc cao hơn.",
        "nA – máy quay, thiết bị đo và điều khiển công suất thấp.<br>"
        "nC – thiết bị ngắt kín trong vỏ thể tích nhỏ, chắc chắn và kín để vụ "
        "nổ không lan ra bên ngoài nếu có xảy ra.<br>"
        "– bịt kín hermetic bằng hàn thiếc, hàn, etc.<br>"
        "– thiết bị được làm kín, vỏ nhỏ được làm kín bằng cách khác với kim "
        "loại hoặc thủy tinh nóng chảy.<br>"
        "– linh kiện không gây cháy, kết cấu sao cho tiếp điểm phát hồ quang "
        "không thể gây cháy.<br>"
        "– vỏ thông hơi hạn chế<br>"
        "tiếp điểm có khả năng gây cháy, nhưng kín đến mức khí quyển dễ cháy "
        "bên ngoài trong Zone 2 không dẫn đến bên trong dễ cháy.<br>"
        "Độ tăng nhiệt bên trong phải thấp.<br>"
        "– thiết bị năng lượng hạn chế được đánh giá, chỉ trong vận hành bình "
        "thường, theo tiêu chí gây cháy của an toàn nội tại.",
        "Người dùng cần đặc biệt lưu ý đến điều kiện và hạn chế sử dụng theo "
        "yêu cầu của tài liệu chứng nhận hoặc hướng dẫn, vì điều kiện môi "
        "trường rất quan trọng khi đánh giá an toàn của từng thiết kế.<br>"
        "Các kỹ thuật phụ thuộc vào việc duy trì khí quyển không dễ cháy bên "
        "trong vỏ đòi hỏi cẩn trọng khi sử dụng và kiểm tra đủ thường xuyên "
        "để phát hiện bất kỳ suy giảm nào của tính nguyên vẹn vỏ.",
    ],
]

CAP_PROT = {
    "vi": "Bảng 22-2 · Khái niệm bảo vệ, đặc điểm cấu tạo nổi bật và nhiệm vụ "
          "của người dùng để duy trì lắp đặt an toàn cho từng loại bảo vệ",
    "en": "Table 22-2 · Protection Concept, Salient Construction Features, "
          "and User Duties Specific to Each Type of Protection",
}


# -------------------------------------------------------------- Table 22-3
HEAD_METHOD_EN = [
    "Type of Protection",
    "Division 1<br>Zone 20",
    "Division 1<br>Zone 21",
    "Division 2 / Zone 22",
]
HEAD_METHOD_VI = [
    "Loại bảo vệ",
    "Division 1<br>Zone 20",
    "Division 1<br>Zone 21",
    "Division 2 / Zone 22",
]

_METHOD_TYPES = [
    "Dust ignitionproof",
    "Intrinsic Safety",
    "Pressurized",
    "Dusttight",
    "Nonincendive circuit",
    "Nonincendive equipment",
]
_METHOD_TYPES_VI = [
    "Chống cháy bụi",
    "An toàn nội tại",
    "Áp suất dương",
    "Kín bụi",
    "Mạch không gây cháy",
    "Thiết bị không gây cháy",
]
_METHOD_MARKS = [
    ["No", "Yes", "Yes"],
    ["Yes", "Yes", "Yes"],
    ["No", "Yes", "Yes"],
    ["No", "No", "Yes"],
    ["No", "No", "Yes"],
    ["No", "No", "Yes"],
]
_METHOD_MARKS_VI = [
    ["Không", "Có", "Có"],
    ["Có", "Có", "Có"],
    ["Không", "Có", "Có"],
    ["Không", "Không", "Có"],
    ["Không", "Không", "Có"],
    ["Không", "Không", "Có"],
]

CAP_METHOD = {
    "vi": "Bảng 22-3 · Phương pháp bảo vệ thiết bị tại vị trí NEC Class II",
    "en": "Table 22-3 · Methods of Protection for Equipment in NEC Class II "
          "Locations",
}


# -------------------------------------------------------------- Table 22-4
HEAD_IEC_EN = ["Type of Dust", "Zone 20", "Zone 21", "Zone 22"]
HEAD_IEC_VI = ["Loại bụi", "Zone 20", "Zone 21", "Zone 22"]

ROWS_IEC_EN = [
    [
        "Nonconductive",
        "tDA20<br>tDB20<br>iaD<br>maD",
        "tDA20 or tDA21<br>tDB20 or tDB21<br>iaD or ibD<br>maD or mbD<br>pD",
        "tDA20 or tDA21or tDA22<br>tDB20 or tDB21<br>ortDB22<br>iaD or ibD"
        "<br>maD or mbD<br>pD",
    ],
    [
        "Conductive",
        "tDA20<br>tDB20<br>iaD<br>maD",
        "tDA20 or tDA21<br>tDB20 or tDB21<br>iaD or ibD<br>maD or mbD<br>pD",
        "tDA20 or tDA21or tDA22<br>IP6X<br>tDB20 or tDB21<br>ortDB22"
        "<br>iaD or ibD<br>maD or mbD<br>pD",
    ],
]

ROWS_IEC_VI = [
    [
        "Không dẫn điện",
        "tDA20<br>tDB20<br>iaD<br>maD",
        "tDA20 or tDA21<br>tDB20 or tDB21<br>iaD or ibD<br>maD or mbD<br>pD",
        "tDA20 or tDA21or tDA22<br>tDB20 or tDB21<br>ortDB22<br>iaD or ibD"
        "<br>maD or mbD<br>pD",
    ],
    [
        "Dẫn điện",
        "tDA20<br>tDB20<br>iaD<br>maD",
        "tDA20 or tDA21<br>tDB20 or tDB21<br>iaD or ibD<br>maD or mbD<br>pD",
        "tDA20 or tDA21or tDA22<br>IP6X<br>tDB20 or tDB21<br>ortDB22"
        "<br>iaD or ibD<br>maD or mbD<br>pD",
    ],
]

CAP_IEC = {
    "vi": "Bảng 22-4 · Khuyến nghị của IEC",
    "en": "Table 22-4 · IEC Recommendations",
}


def _method_rows(types, marks):
    """Pair the type-of-protection labels with the printed Yes/No grid."""
    return [row[:1] + list(marks_row)
            for row, marks_row in zip([[t] for t in types], marks)]


def material_classes(lang):
    """Table 22-1: NEC classes, groups and divisions, six body rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_CLASS_VI if vi else HEAD_CLASS_EN,
                             ROWS_CLASS_VI if vi else ROWS_CLASS_EN,
                             CAP_CLASS[lang])


def group_equivalences(lang):
    """Unnumbered equivalence box: one header and four data rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_EQ_VI if vi else HEAD_EQ_EN,
                             ROWS_EQ_VI if vi else ROWS_EQ_EN,
                             CAP_EQ[lang])


def temperature_class(lang):
    """Unnumbered temperature-class table: fourteen data rows."""
    return abok_common.table(HEAD_TEMP_VI if lang == "vi" else HEAD_TEMP_EN,
                             ROWS_TEMP,
                             CAP_TEMP[lang])


def protection_concept(lang):
    """Table 22-2: protection concept, construction and user duties."""
    vi = lang == "vi"
    return abok_common.table(HEAD_PROT_VI if vi else HEAD_PROT_EN,
                             ROWS_PROT_VI if vi else ROWS_PROT_EN,
                             CAP_PROT[lang])


def class_ii_methods(lang):
    """Table 22-3: six dust-protection methods across three zones."""
    vi = lang == "vi"
    return abok_common.table(HEAD_METHOD_VI if vi else HEAD_METHOD_EN,
                             _method_rows(_METHOD_TYPES_VI if vi
                                          else _METHOD_TYPES,
                                          _METHOD_MARKS_VI if vi
                                          else _METHOD_MARKS),
                             CAP_METHOD[lang])


def iec_recommendations(lang):
    """Table 22-4: IEC dust recommendations, two data rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_IEC_VI if vi else HEAD_IEC_EN,
                             ROWS_IEC_VI if vi else ROWS_IEC_EN,
                             CAP_IEC[lang])
