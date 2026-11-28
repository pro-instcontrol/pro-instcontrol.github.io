# -*- coding: utf-8 -*-
"""McMillan Ch.22 index module B — printed pp. 642-645 (PDF pp. 663-666).

All printed index entries of these four pages, in printed reading order
(left column top-to-bottom, then right column top-to-bottom), rebuilt from the
page images because the OCR layer scrambles the two columns.  The long main
entry "Electrical apparatus for explosive atmospheres" dominates these pages;
its sub-entries run across column and page breaks and are grouped with a
"(continued)" heading where the print itself continues a prior group.
"""
from mcmillan_common import p, note


# Each row is (bold_heading, subs).  A row with heading None is a bilingual note.
_ROWS_VI = [
    ("note", None),
    ("Electrical apparatus for explosive atmospheres: (continued)",
     "dây dẫn 'N', 432; thiết kế cho rủi ro bụi, 170, 176, 177; thiết kế cho rủi "
     "ro khí/hơi/sương, 166-70; thiết kế cho các vùng, 2, 169, 170; khả năng "
     "thiết kế đặc biệt, 169, 170; phải chống được tia lửa, 167, 168, 170; phải "
     "chịu được một vụ nổ bên trong, 168, 170; phải loại trừ được bầu khí quyển "
     "nổ, 166, 167, 170; giới hạn năng lượng giải phóng, 168, 169, 170"),
    ("encapsulated apparatus 'm'",
     "167, 173, 174, 209-15; cell và ắc quy, 214, 215; nhúng bao bọc, 213; cầu "
     "chảy, 213, 214; các yêu cầu kết cấu chung không áp dụng, 209, 210; thử "
     "nghiệm kiểu nhiệt độ tối đa, 215; đúc bọc, 213; cách ly các bộ phận mang "
     "điện trần, 213, 214; thử nghiệm kiểu chu trình nhiệt, 215; các loại mạch "
     "và linh kiện thiết bị được chấp nhận, 211-3"),
    ("enclosure construction", "188-94"),
    ("ex components", "204"),
    ("flameproof apparatus, 'd'",
     "168, 226-74; các bộ phận bên trong phát hồ quang hoặc tia lửa, 263, 264; "
     "nguyên lý cơ bản, 227, 228; thiết bị thở và thoát nước, 264-7; ống dẫn "
     "có đầu nối cách điện, 261; đầu vào cáp, 267, 268; mối nối xi măng, 249; "
     "thiết bị đóng, các đầu vào không sử dụng, 262; mối nối hình trụ, toàn "
     "phần và một phần, 245, 246; vỏ vào trực tiếp, 259, 260; vỏ rỗng, 269, "
     "270; kết cấu vỏ bọc, 256-61; sắp xếp đầu vào, 261, 263, 267-9; chi tiết "
     "cố định, mối nối mặt bích, 232-6; chi tiết cố định, mối nối ren chốt, "
     "242, 244; chi tiết cố định, mối nối ren, 248, 249; đường ngọn lửa, mối "
     "nối hình trụ, 245, 246; đường ngọn lửa, mối nối mặt bích, 231; đường "
     "ngọn lửa, mối nối ren chốt, 236-41; mối nối và chi tiết cố định chống "
     "cháy nổ, 241, 244-6, 253, 264, 271; mối nối mặt bích, phẳng, 230-6; bố "
     "trí tra mỡ, 254, 255; vỏ vào gián tiếp, 259, 260; mối nối cho trục và "
     "thanh, 250-2; mối nối cho trục của máy quay, 242-54; mối nối mê cung, "
     "250; giá đèn, 270-3; chất lỏng trong vỏ bọc, 264; chướng ngại vật gần "
     "đường ngọn lửa, 264; chồng áp suất, 258-60; áp suất tham chiếu, vỏ nhỏ, "
     "258; cách ly các bộ phận mang điện trần, 257, 258; giới hạn kích thước, "
     "vỏ không bằng kim loại, 256, 257; mối nối ren chốt, dạng phẳng và dạng "
     "ghép, 236-44; tiêu chuẩn sử dụng, 228-30; hộp chắn, 268, 269; phân nhóm "
     "phụ, 235, 236, 238, 240, 246-8; mối nối ren-song song và côn, 231, 232; "
     "Chống thấm, mối nối mặt bích, 242; chống thấm, mối nối ren chốt, 241, 246"),
    ("for dust risks", "165"),
    ("for gas/vapour risks", "164, 165, 166-76"),
    ("fuses", "203"),
    ("future apparatus requirements",
     "474-81; thiết bị loại 1, 479, 481; thiết bị loại 2, 480; thiết bị loại 3, "
     "483, 484; các yêu cầu thiết yếu, 476-9; ký hiệu nhận dạng, 477, 478"),
    ("history of development", "164"),
    ("increased safety apparatus ('e')", "168, 173, 296-329"),
    ("increased safety apparatus ('e') (continued)",
     "yêu cầu đèn đội đầu, 317; phương pháp nối được phép, 300; yêu cầu kết "
     "cấu, 297-310; mối nối ép, 300, 301; yêu cầu vỏ bọc, 297, 298; thiết bị "
     "gia nhiệt, 322-4; cách điện và cố định dây dẫn máy, 325, 326; loại đèn "
     "được phép, 313; đèn chiếu sáng dùng điện lưới, 313-7; yêu cầu đối với "
     "dụng cụ đo, 318, 319; phích cắm và ổ cắm, 298, 299; máy quay, 324-9; cấu "
     "tạo ắc quy thứ cấp, 319-22; cách ly các bộ phận dẫn điện, 300-11; tiêu "
     "chuẩn sử dụng, 297; dòng khởi động, 328; khoảng hở stator/rotor của máy, "
     "325; đầu nối và mối nối, 298-300; nhiệt độ hộp đầu cuối, 311, 312; yêu "
     "cầu đối với máy biến áp, 317, 318; t, thời gian đối với máy, 326-8; cuộn "
     "dây, 309, 310; nhiệt độ cuộn dây của máy, 326-8"),
    ("intrinsically safe apparatus and systems ('i')",
     "168, 169, 173, 174; nhãn thiết bị, 411; đặc tả thiết bị liên kết, 406-9; "
     "thiết bị rào chắn, 402-6; nguyên lý cơ bản, 331, 332; đánh giá mạch điện "
     "dung, 346-9; đánh giá mạch ghép, 350-2; đánh giá mạch cảm ứng, 344-9; "
     "đánh giá mạch điện trở, 349, 350; thiết bị liên kết, 334; đo thông số "
     "cáp, 424-6; cáp, 419-23; tụ điện chặn-không hỏng, 395, 396; loại 'ia', "
     "336, 337; loại 'ib', 337; mối nối, không hỏng, 399, 400; yêu cầu kết "
     "cấu, 370-84; cấu tạo và định mức cell và ắc quy, 360-3; hỏng hóc đếm "
     "được, 338; mạch crowbar, 351, 352; cuộn giảm chấn-không hỏng, 394; nối "
     "đất, 382-4; ảnh hưởng của hỏng hóc, 338, 339; bọc kín, 384, 385; kết cấu "
     "vỏ bọc, 374, 375; mạch shunt an toàn năng lượng, không hỏng, 396, 398; "
     "kết nối bên ngoài, 367, 368; chế độ hỏng, 370-4; đếm hỏng hóc trong thiết "
     "bị, 411-7; đếm hỏng hóc trong hệ thống, 417-9; loại cầu chảy và định "
     "mức, 359, 360; cách ly galvanic, không hỏng, 400-2; tính không hỏng, 339; "
     "tụ chặn không hỏng, 395, 396; linh kiện và cụm không hỏng, 385-402; mối "
     "nối không hỏng, 399, 400; điện trở hạn dòng không hỏng, 394, 395; cuộn "
     "giảm chấn không hỏng, lõi rơle v.v., 394; mạch shunt an toàn năng lượng "
     "không hỏng, 396, 398; cách ly galvanic không hỏng, 400-2; máy biến áp "
     "nguồn không hỏng, 387-93; máy biến áp không nguồn không hỏng, 391-3; bảo "
     "vệ máy biến áp không hỏng, 393, 394; cụm shunt an toàn không hỏng, 396-8; "
     "bộ hạn áp không hỏng, 396, 397; cách điện dây dẫn, 375; dây dẫn và pcb "
     "không hỏng, 398, 399; kết nối liên mạch trong hệ thống, 335; kết nối bên "
     "trong, 364-6; thiết bị an toàn nội tại, 333, 334"),
    ("intrinsically safe apparatus and systems ('i') (continued)",
     "đặc tả thiết bị an toàn nội tại, 409-11; mạch an toàn nội tại, 335, 336; "
     "hệ thống an toàn nội tại, 336, 415-24; máy biến áp nguồn-không hỏng, "
     "387-93; cáp nhiều lõi a, b, c và d, 419-24; hỏng hóc không đếm được, 338; "
     "máy biến áp không nguồn không hỏng, 391-3; thiết bị áp điện, 368, 369; "
     "nhiệt độ dây dẫn mạch in, 354, 355; điện trở hạn dòng không hỏng, 394, "
     "395; hệ số an toàn, định mức, 357-9; hệ số an toàn, đánh lửa do tia lửa, "
     "343-4; hệ số an toàn, đánh lửa do nhiệt độ bề mặt, 354; chất bán dẫn, 363, "
     "364; rào chắn diode shunt, 402-6; cụm shunt an toàn, không hỏng, 396-8; "
     "cách ly các bộ phận mang điện trần, 376-82; thiết bị đơn giản, 335; nới "
     "lỏng đối với linh kiện nhỏ, 354; mối hàn, 366, 367; tiêu chuẩn, 332, 333; "
     "đặc tả đầu cuối, thiết bị liên kết, 406-9; đặc tả đầu cuối, thiết bị an "
     "toàn nội tại, 409-11; thử nghiệm đánh lửa do tia lửa/hồ quang, 339-43; máy "
     "biến áp loại 1a, 1b, 2a và, 2b, 387-91; bảo vệ máy biến áp, máy biến áp "
     "không hỏng, 393, 394; nhiệt độ cuộn dây, 356, 357; nhiệt độ dây dẫn, 354-6; "
     "dây dẫn và pcb, không hỏng, 398, 399"),
    ("note", None),
    ("luminaires (light fittings)", "204"),
    ("marking and labels", "204-7"),
    ("maximum experimental safe gap limits", "182, 183"),
    ("minimum igniting current limits", "181, 182"),
    ("oil immersed apparatus 'o'",
     "167, 173, 216-9; thiết bị không kín, 217; thiết bị kín, 216, 217"),
    ("overpressure type test", "218, 219"),
    ("terminals and boxes", "218"),
    ("underpressure type test", "219"),
    ("pressurized apparatus ('p')",
     "167, 173, 275-95; chứa vật liệu dễ cháy, 285-7; chứa với khả năng giải "
     "phóng hạn chế, 286, 287; chứa với khả năng giải phóng không hạn chế, 287; "
     "vỏ không có giải phóng bên trong vật liệu dễ cháy, 280-3; vỏ có giải "
     "phóng bên trong vật liệu dễ cháy, 282-4; chứa không hỏng, 285, 286; linh "
     "kiện và cụm bên trong, 292, 293; sắp xếp bảo trì, 288.289; cấp áp với pha "
     "loãng liên tục, 283, 284; cấp áp với bù rò rỉ, 280-2; khí thổi sạch và "
     "pha loãng, 284; yêu cầu đối với ống dẫn, 290-2; yêu cầu đối với vỏ bọc, "
     "287-9; quy định và thiết bị an toàn, 293, 295; tình huống sử dụng, 276-8; "
     "thiết bị chắn tia lửa, 291, 292; cấp áp tĩnh, 279, 280; tiêu chuẩn sử "
     "dụng, 275, 276"),
    ("plugs and sockets", "203"),
    ("powder filled apparatus ('q')",
     "168, 173, 219-24; yêu cầu vỏ bọc, 219, 220; tụ điện ngắn mạch-không hỏng, "
     "221; linh kiện nói chung, 220; thử nghiệm kiểu cháy vật liệu vỏ, 223; thử "
     "nghiệm kiểu áp suất vỏ, 223; chất lượng điện của vật liệu độn, 219; kích "
     "thước hạt vật liệu độn, 219; loại vật liệu độn, 219; cầu chảy, 222"),
    ("powder filled apparatus ('q') (continued)",
     "optocoupler-ngắn mạch-không hỏng, 221; thử nghiệm kiểu độ bền điện của "
     "bột, 223; điện trở-ngắn mạch-không hỏng, 221; cách ly-không hỏng, 221, "
     "222; thử nghiệm kiểu nhiệt độ bề mặt, 224; đầu cuối và hộp, 223; cầu dao "
     "nhiệt, 222; máy biến áp-ngắn mạch-không hỏng, 221"),
    ("rotating electrical machines", "202"),
    ("specially protected apparatus (s')", "169, 174, 175"),
    ("switchgear", "203"),
    ("type 'N' ('n') apparatus",
     "170, 175, 427-52; thiết bị phát hồ quang, tia lửa và nóng, 443-52; nguyên "
     "lý cơ bản, 427; thử nghiệm cách điện dây dẫn, 436, 437; mạch điện tử và "
     "công suất thấp, 447-9; thiết bị có tiếp điểm trong vỏ kín, 443-5; cấp IP "
     "của vỏ bọc, 430, 431; độ bền cơ học của vỏ bọc, 431, 432; thiết bị và mạch "
     "giới hạn năng lượng, 447-9; phương tiện kết nối bên ngoài, 433; cầu chảy, "
     "438; thiết bị hàn kín khí, 445, 446; kết nối bên trong, 432, 433; thiết bị "
     "điều khiển đèn, 440, 441; giá đèn, 439, 440; đèn chiếu sáng, 438-42; linh "
     "kiện không gây cháy, 443-5; vỏ thở hạn chế, 450-2; máy điện quay, 437, "
     "438; thiết bị kín, 447; cách ly các bộ phận mang điện trần, 433-7; tiêu "
     "chuẩn, 427-9; dây dẫn, 432"),
    ("Các tiêu chuẩn Châu Âu (CENELEC and IEC/CENELEC):",
     "BS/EN 9002, 21; BS/EN 50014, 173, 174, 179, 180, 192, 198-204, 207, 209, "
     "210, 196, 197, 317, 330, 467, 473, 535, 554, 565, 597; BS/EN 50015, 173, "
     "209, 217-9, 225; BS/EN 50016, 173, 274, 283, 285, 295, 538-40, 551, 565; "
     "BS/EN 50017, 173, 209, 219, 223, 225; BS/EN 50018, 173, 229, 230, 232, "
     "246, 249, 251, 254, 256, 266, 273, 299, 313, 314, 330, 526, 527, 535; "
     "BS/EN 50019, 173, 212, 218-20, 223, 224, 274, 297, 309, 311, 329, 284, "
     "426; BS/EN 50020, 173, 182, 212, 220, 224, 331-3, 348, 349, 354, 364, "
     "382, 426, 568, 572, 586, 595-7; BS/EN 60034, 459; BS/EN 60079-10, 88, "
     "121, 123, 124, 148; BS/EN 60079-14, 494, 499, 502, 504, 515, 516, 520, "
     "528, 536, 538-40, 547, 565, 566, 568, 572, 597; BS/EN 60127 part 1, 211, "
     "222, 224, 359, 426; BS/EN 60127 part 2, 211, 222, 224, 359, 426; BS/EN "
     "60127 part 3, 211, 222, 224, 359, 426; BS/EN 60529, 188, 203, 204, 208, "
     "219, 288, 295, 298, 329, 363, 374, 426, 454, 459, 473; EN 954 (đang soạn "
     "thảo), 295; EN 50014, 176, 217, 225; EN 50015, 176; EN 50016, 176, 275; "
     "EN 50017, 176; EN 50018, 176, 179, 229; EN 50019, 176, 297; EN 50028, "
     "173, 176, 209, 210; EN 50039, 174, 176; EN 60034-5, 288; EN 60061-1, 313, "
     "330; HD 555, 309, 330"),
    ("Glossary of terms / Bảng thuật ngữ", "628-35"),
    ("Health and safety executive, Industry company and other codes/documents:",
     "BASEEFA standard SFA 3009, 174, 175"),
]

_ROWS_VI[0] = ("note",
    "<b>Đặc điểm của nguyên bản: thứ tự hai cột trong chỉ mục.</b> Trên các "
    "trang in 642-645, lớp văn bản thô xếp lộn xộn hai cột của mục lục; bản "
    "dịch dựa vào ảnh trang để khôi phục đúng thứ tự in (cột trái từ trên xuống, "
    "rồi cột phải). Các mục 'Electrical apparatus for explosive atmospheres' "
    "và 'intrinsically safe apparatus and systems' kéo dài qua cả hai cột và qua "
    "nhiều trang; các tiêu đề '(continued)' được thêm để chỉ sự tiếp nối, còn "
    "mọi từ, ký hiệu và số trang in đều được giữ nguyên. Cũng giữ nguyên chữ "
    "'Weatherproofing' viết hoa và ký hiệu bất thường '(s')'.")

_ROWS_VI[15] = ("note",
    "<b>Đặc điểm của nguyên bản: '2a and, 2b'.</b> Ảnh trang in "
    "'transformers types 1a, 1b, 2a and, 2b, 387-91' với dấu phẩy đứng sau "
    "'and'; dấu phẩy này được giữ nguyên, không sửa lặng lẽ. Ảnh trang cũng ghi "
    "rõ 'EN 60034-5, 288' (có dấu gạch ngang), trong khi lớp văn bản thô ghi "
    "'EN 600345'.")

_ROWS_VI[24] = ("note",
    "<b>Đặc điểm của nguyên bản: '288.289'.</b> Mục 'maintenance arrangements' "
    "được in với dấu chấm giữa hai số trang, không phải dấu phẩy. Bản dịch giữ "
    "nguyên '288.289' và không tự ý đổi thành '288, 289'.")

_ROWS_EN = [
    ("note", None),
    ("Electrical apparatus for explosive atmospheres: (continued)",
     "wiring 'N', 432; design for dust risks, 170, 176, 177; design for "
     "gas/vapour/mist risks, 166-70; designs for zones, 2, 169, 170; special "
     "design possibility, 169, 170; to be proof against sparking, 167, 168, "
     "170; to contain an internal explosion, 168, 170; to exclude the explosive "
     "atmosphere, 166, 167, 170; to have release energy limited, 168, 169, 170"),
    ("encapsulated apparatus 'm'",
     "167, 173, 174, 209-15; cells and batteries, 214, 215; embedding, 213; "
     "fuses, 213, 214; general constructional requirements which do not apply, "
     "209, 210; maximum temperature type test, 215; potting, 213; separation of "
     "bare live parts, 213, 214; temperature cycling type test, 215; types of "
     "apparatus circuits and components acceptable, 211-3"),
    ("enclosure construction", "188-94"),
    ("ex components", "204"),
    ("flameproof apparatus, 'd'",
     "168, 226-74; arcing or sparking internal parts, 263, 264; basic "
     "philosophy, 227, 228; breathing and draining devices, 264-7; bushings, "
     "261; cable glands, 267, 268; cemented joints, 249; closing devices, "
     "unused entries, 262; cylindrical joints, total and partial, 245, 246; "
     "direct entry enclosures, 259, 260; empty enclosures, 269, 270; enclosure "
     "construction, 256-61; entry arrangements, 261, 263, 267-9; fixings, "
     "flanged joints, 232-6; fixings, spigot joints, 242, 244; fixing, threaded "
     "joints, 248, 249; flamepaths, cylindrical joints, 245, 246; flamepaths, "
     "flanged joints, 231; flamepaths, spigot joints, 236-41; flameproof joints "
     "and fixings, 241, 244-6, 253, 264, 271; flanged joints, flat, 230-6; "
     "greasing arrangements, 254, 255; indirect entry enclosures, 259, 260; "
     "joints for shafts and rods, 250-2; joints for shafts of rotating machines, "
     "242-54; labyrinth joint, 250; lampholders, 270-3; liquids in enclosures, "
     "264; obstacles near flamepaths, 264; pressure piling, 258-60; reference "
     "pressure, small enclosures, 258; separation of bare live parts, 257, 258; "
     "size limit, non metallic enclosures, 256, 257; spigot joints, plane and "
     "composite, 236-44; standards used, 228-30; stopper boxes, 268, 269; sub "
     "grouping, 235, 236, 238, 240, 246-8; threaded joints-parallel and taper, "
     "231, 232; Weatherproofing, flanged joints, 242; weatherproofing, spigot "
     "joints, 241, 246"),
    ("for dust risks", "165"),
    ("for gas/vapour risks", "164, 165, 166-76"),
    ("fuses", "203"),
    ("future apparatus requirements",
     "474-81; category 1 apparatus, 479, 481; category 2 apparatus, 480; "
     "category 3 apparatus, 483, 484; essential requirements, 476-9; marking, "
     "477, 478"),
    ("history of development", "164"),
    ("increased safety apparatus ('e')", "168, 173, 296-329"),
    ("increased safety apparatus ('e') (continued)",
     "caplamp requirements, 317; connection methods permissible, 300; "
     "construction requirements, 297-310; crimped connections, 300, 301; "
     "enclosure requirements, 297, 298; heating devices, 322-4; insulation and "
     "fixing of machine conductors, 325, 326; lamp types permitted, 313; mains "
     "powered luminaires, 313-7; measuring instrument requirements, 318, 319; "
     "plugs and sockets, 298, 299; rotating machines, 324-9; secondary battery "
     "construction, 319-22; separation of conducting parts, 300-11; standards "
     "used, 297; starting current, 328; stator/rotor clearances of machines, "
     "325; terminals and connections, 298-300; terminal box temperatures, 311, "
     "312; transformer requirements, 317, 318; t, time for machines, 326-8; "
     "windings, 309, 310; winding temperature of machines, 326-8"),
    ("intrinsically safe apparatus and systems ('i')",
     "168, 169, 173, 174; apparatus labels, 411; associated apparatus "
     "specification, 406-9; barrier devices, 402-6; basic philosophy, 331, 332; "
     "assessment of capacitive circuits, 346-9; assessment of composite "
     "circuits, 350-2; assessment of inductive circuits, 344-9; assessment of "
     "resistive circuits, 349, 350; associated apparatus, 334; cable parameter "
     "measurement, 424-6; cables, 419-23; capacitors-blocking-infallible, 395, "
     "396; category 'ia', 336, 337; category 'ib', 337; connections, infallible, "
     "399, 400; construction requirements, 370-84; cell and battery construction "
     "and rating, 360-3; countable faults, 338; crowbar circuits, 351, 352; "
     "damping windings-infallible, 394; earth connections, 382-4; effects of "
     "faults, 338, 339; encapsulation, 384, 385; enclosure construction, 374, "
     "375; energy safety shunts, infallible, 396, 398; external connections, "
     "367, 368; failure modes, 370-4; fault counting in apparatus, 411-7; fault "
     "counting in the system, 417-9; fuse types and ratings, 359, 360; galvanic "
     "separation, infallible, 400-2; infallibility, 339; infallible blocking "
     "capacitors, 395, 396; infallible components and assemblies, 385-402; "
     "infallible connections, 399, 400; infallible current limiting resistors, "
     "394, 395; infallible damping windings, relay slugs etc., 394; infallible "
     "energy safety shunts, 396, 398; infallible galvanic separation, 400-2; "
     "infallible mains transformers, 387-93; infallible non mains transformers, "
     "391-3; infallible transformer protection, 393, 394; infallible shunt "
     "safety assemblies, 396-8; infallible voltage limiters, 396, 397; "
     "insulation of wiring, 375; infallible wiring and pcb's, 398, 399; "
     "interconnections in system, 335; internal connections, 364-6; "
     "intrinsically safe apparatus, 333, 334"),
    ("intrinsically safe apparatus and systems ('i') (continued)",
     "intrinsically safe apparatus specification, 409-11; intrinsically safe "
     "circuit, 335, 336; intrinsically safe system, 336, 415-24; mains "
     "transformers-infallible, 387-93; multicore cables a, b, c, and d, 419-24; "
     "non countable faults, 338; non mains transformers infallible, 391-3; "
     "piezo electric devices, 368, 369; printed circuit conductor temperature, "
     "354, 355; resistors, current limiting infallible, 394, 395; safety "
     "factors, rating, 357-9; safety factors, spark ignition, 343-4; safety "
     "factors, surface temperature ignition, 354; semiconductors, 363, 364; "
     "shunt diode safety barriers, 402-6; shunt safety assemblies, infallible, "
     "396-8; separation of bare live parts, 376-82; simple apparatus, 335; "
     "small component relaxations, 354; soldered joints, 366, 367; standards, "
     "332, 333; terminal specifications, associated apparatus, 406-9; terminal "
     "specifications, intrinsically safe apparatus, 409-11; testing for "
     "spark/arc ignition, 339-43; transformers types 1a, 1b, 2a and, 2b, 387-91; "
     "transformer protection, infallible transformers, 393, 394; winding "
     "temperature, 356, 357; wiring temperature, 354-6; wiring and pcb's, "
     "infallible, 398, 399"),
    ("note", None),
    ("luminaires (light fittings)", "204"),
    ("marking and labels", "204-7"),
    ("maximum experimental safe gap limits", "182, 183"),
    ("minimum igniting current limits", "181, 182"),
    ("oil immersed apparatus 'o'",
     "167, 173, 216-9; non-sealed apparatus, 217; sealed apparatus, 216, 217"),
    ("overpressure type test", "218, 219"),
    ("terminals and boxes", "218"),
    ("underpressure type test", "219"),
    ("pressurized apparatus ('p')",
     "167, 173, 275-95; containment of flammable materials, 285-7; containment "
     "with limited release capability, 286, 287; containment with unlimited "
     "release capability, 287; enclosures with no internal release of flammable "
     "material, 280-3; enclosures with internal release of flammable material, "
     "282-4; infallible containment, 285, 286; internal components and "
     "assemblies, 292, 293; maintenance arrangements, 288.289; pressurization "
     "with continuous dilution, 283, 284; pressurization with leakage "
     "compensation, 280-2; purge and dilution gases, 284; requirements for "
     "ducting, 290-2; requirements for enclosures, 287-9; safety provisions and "
     "devices, 293, 295; situations of use, 276-8; spark arresters, 291, 292; "
     "static pressurization, 279, 280; standards used, 275, 276"),
    ("plugs and sockets", "203"),
    ("powder filled apparatus ('q')",
     "168, 173, 219-24; enclosure requirements, 219, 220; capacitors s/c fault "
     "free, 221; components general, 220; enclosure material burning type test, "
     "223; enclosure pressure type test, 223; filling material electrical "
     "quality, 219; filling material particle size, 219; filling material type, "
     "219; fuses, 222"),
    ("powder filled apparatus ('q') (continued)",
     "optocouplers-s/c fault free, 221; powder electric strength type test, 223; "
     "resistors-s/c fault free, 221; separations-fault free, 221, 222; surface "
     "temperature type test, 224; terminals and boxes, 223; thermal trips, 222; "
     "transformers-s/c fault free, 221"),
    ("rotating electrical machines", "202"),
    ("specially protected apparatus (s')", "169, 174, 175"),
    ("switchgear", "203"),
    ("type 'N' ('n') apparatus",
     "170, 175, 427-52; arcing, sparking and hot apparatus, 443-52; basic "
     "philosophy, 427; conductor insulation tests, 436, 437; electronic and low "
     "power circuits, 447-9; enclosed break apparatus, 443-5; enclosure IP "
     "ratings, 430, 431; enclosure mechanical strength, 431, 432; energy "
     "limited apparatus and circuits, 447-9; external connection facilities, "
     "433; fuses, 438; hermetically sealed devices, 445, 446; internal "
     "connections, 432, 433; lamp control gear, 440, 441; lampholders, 439, 440; "
     "luminaires, 438-42; non incendive components, 443-5; restricted breathing "
     "enclosures, 450-2; rotating electric machines, 437, 438; sealed devices, "
     "447; separation of bare live parts, 433-7; standards, 427-9; wiring, 432"),
    ("European (CENELEC and IEC/CENELEC) standards:",
     "BS/EN 9002, 21; BS/EN 50014, 173, 174, 179, 180, 192, 198-204, 207, 209, "
     "210, 196, 197, 317, 330, 467, 473, 535, 554, 565, 597; BS/EN 50015, 173, "
     "209, 217-9, 225; BS/EN 50016, 173, 274, 283, 285, 295, 538-40, 551, 565; "
     "BS/EN 50017, 173, 209, 219, 223, 225; BS/EN 50018, 173, 229, 230, 232, "
     "246, 249, 251, 254, 256, 266, 273, 299, 313, 314, 330, 526, 527, 535; "
     "BS/EN 50019, 173, 212, 218-20, 223, 224, 274, 297, 309, 311, 329, 284, "
     "426; BS/EN 50020, 173, 182, 212, 220, 224, 331-3, 348, 349, 354, 364, "
     "382, 426, 568, 572, 586, 595-7; BS/EN 60034, 459; BS/EN 60079-10, 88, "
     "121, 123, 124, 148; BS/EN 60079-14, 494, 499, 502, 504, 515, 516, 520, "
     "528, 536, 538-40, 547, 565, 566, 568, 572, 597; BS/EN 60127 part 1, 211, "
     "222, 224, 359, 426; BS/EN 60127 part 2, 211, 222, 224, 359, 426; BS/EN "
     "60127 part 3, 211, 222, 224, 359, 426; BS/EN 60529, 188, 203, 204, 208, "
     "219, 288, 295, 298, 329, 363, 374, 426, 454, 459, 473; EN 954 (in "
     "preparation), 295; EN 50014, 176, 217, 225; EN 50015, 176; EN 50016, 176, "
     "275; EN 50017, 176; EN 50018, 176, 179, 229; EN 50019, 176, 297; EN "
     "50028, 173, 176, 209, 210; EN 50039, 174, 176; EN 60034-5, 288; EN "
     "60061-1, 313, 330; HD 555, 309, 330"),
    ("Glossary of terms", "Glossary of terms, 628-35"),
    ("Health and safety executive, Industry company and other codes/documents:",
     "BASEEFA standard SFA 3009, 174, 175"),
]

_ROWS_EN[0] = ("note",
    "<b>Printed-source feature: the two-column index order.</b> On printed "
    "pp. 642-645 the raw text layer scrambles the two index columns, so both "
    "versions were rebuilt from the page images in printed reading order (left "
    "column top-to-bottom, then right column). The long entries 'Electrical "
    "apparatus for explosive atmospheres' and 'intrinsically safe apparatus and "
    "systems' run across both columns and several pages; '(continued)' headings "
    "mark the resumption of a group, while every printed word, designation and "
    "page number is retained. The capitalised 'Weatherproofing' and the odd "
    "designation '(s')' are also as printed.")

_ROWS_EN[15] = ("note",
    "<b>Printed-source feature: '2a and, 2b'.</b> The page image reads "
    "'transformers types 1a, 1b, 2a and, 2b, 387-91', with a comma after "
    "'and'; it is kept verbatim and not silently corrected. The image also "
    "shows 'EN 60034-5, 288' with a hyphen, where the raw text layer has "
    "'EN 600345'.")

_ROWS_EN[24] = ("note",
    "<b>Printed-source feature: '288.289'.</b> The entry 'maintenance "
    "arrangements' is printed with a full stop between the two page numbers "
    "rather than a comma. Both versions keep '288.289' and do not silently "
    "change it to '288, 289'.")


def body_vi():
    b = []
    for head, subs in _ROWS_VI:
        if head is None:
            b.append(note(subs))
        else:
            b.append(p("<b>" + head + "</b> — " + subs))
    return "".join(b)


def body_en():
    b = []
    for head, subs in _ROWS_EN:
        if head is None:
            b.append(note(subs))
        else:
            b.append(p("<b>" + head + "</b> — " + subs))
    return "".join(b)
