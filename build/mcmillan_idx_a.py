# -*- coding: utf-8 -*-
"""McMillan Ch.22 index module A — printed pp. 637-641 (PDF pp. 658-662).

All printed index entries of these five pages, in printed reading order (left
column top-to-bottom, then right column).  The OCR layer scrambles the two
columns, so entry order, wording and page numbers were restored from the
authoritative page images.  One paragraph per printed main-entry group; every
letter band, sub-entry, standard, designation and page range is retained.
"""
from mcmillan_common import p, note


def _join(head, subs):
    return "<b>" + head + "</b> — " + "; ".join(subs)


# The British Standards block is identical in both languages: standards and
# their page numbers are designations, not translated words.
_BS = [
    "BS 31, 520",
    "BS 161, 313, 330",
    "BS 229, 228, 229, 260, 273, 526, 537",
    "BS 732, 500, 502",
    "BS 1259, 332, 426",
    "BS 2000 part 15, 218, 225",
    "BS 2757, 330",
    "BS 2782, 207, 222, 223, 462",
    "BS 2818, 438, 454",
    "BS 3643, 207",
    "BS 3772, 438, 440, 454",
    "BS 4014, 207",
    "BS 4017, 207",
    "BS 4032, 207",
    "BS 4137, 175, 177, 427",
    "BS 4168 part 1, 207",
    "BS 4168 part 2, 207",
    "BS 4168 part 3, 208",
    "BS 4168 part 4, 208",
    "BS 4168 part 5, 208",
    "BS 4265, 213, 224",
    "BS 4500, 274",
    "BS 4533 part 3, 429, 438, 453",
    "BS 4568 part 1, 500, 502, 520",
    "BS 4568 part 2, 500, 502, 520",
    "BS 4578, 614, 615",
    "BS 4641, 614, 615",
    "BS 4683 part 2, 229, 230, 260, 273, 526",
    "BS 4683 part 3, 175, 177, 429, 453",
    "BS 4683 part 4, 297, 329",
    "BS 4782, 438, 454",
    "BS 4999 part 105, 202, 208, 288, 295, 298, 459, 473, 329, 430, 437, 454",
    "BS 5000 part 16, 429, 437, 453",
    "BS 5042, 438, 454",
    "BS 5101, 271, 274",
    "BS 5345 part 1, 90–9, 121, 124, 196, 197, 453, 490, 491, 494, 495, "
    "502–4, 516, 535, 536, 543, 565, 596, 597, 612, 615",
    "BS 5345 part 2, 25, 42, 43, 85, 86, 87, 88, 126, 147, 148",
    "BS 5345 part 3, 504, 535, 536, 612, 615",
    "BS 5345 part 4, 502, 596, 597, 612, 615",
    "BS 5245 part 5, 504, 535, 536, 538–40, 559, 612, 615",
    "BS 5345 part 6, 504, 535, 536, 612, 615",
    "BS 5345 part 7, 491, 502, 536, 612, 615",
    "BS 5345 part 8, 504, 535, 536, 612, 615",
    "BS 5420, 473",
    "BS 5490, 430, 473",
    "BS 5501 part 1, 176, 179, 180, 193, 195, 224, 335, 426, 537, 565, 198, "
    "209–11",
    "BS 5501 part 2, 176, 216–8, 225",
    "BS 5501 part 3, 176, 275, 295, 538, 565",
    "BS 5501 part 4, 176, 223, 225",
    "BS 5501 part 5, 176, 229, 232, 246, 256, 526, 527, 537, 273",
    "BS 5501 part 6, 176, 212, 224, 297, 319, 326",
    "BS 5501 part 7, 174, 176, 212, 224, 332, 333, 348, 354, 426, 568, 597",
    "BS 5501 part 8, 173, 174, 176, 179, 192, 224, 211, 215, 209, 210",
    "BS 5501 part 9, 174, 176, 331, 333, 426, 568, 597",
    "BS 5600 part 3, 266",
    "BS 5737, 218, 225",
    "BS 5874, 218, 225",
    "BS 5901, 274, 330, 376, 426, 454",
    "BS 5917, 435, 454",
    "BS 5958 part 1, 616, 618, 627",
    "BS 5958 part 2, 616, 618, 627",
    "BS 5971, 313, 330",
    "BS 6334, 462",
    "BS 6351, 534, 537",
    "BS 6458, 462",
    "BS 6467 part 1, 456, 457, 473, 491, 492, 502",
    "BS 6467 part 2, 25, 29, 30, 42, 150, 163, 176, 177, 456, 457, 473, 491, "
    "502, 503, 536",
    "BS 6651, 619, 627",
    "BS 6656, 616, 620, 621, 624–7",
    "BS 6664 part 5, 218, 225",
    "BS 6702, 438, 454",
    "BS 6776, 438, 454",
    "BS 6941, 175, 216, 225, 429, 435, 437, 438, 453, 473",
    "BS 7535, 176, 177, 457, 473, 502",
    "BS/CP1003, 25, 41, 275, 295, 427, 453",
]

_G1_EN = [
    "application of additional natural ventilation, 135–7",
    "calculation (gases/vapours) basis for, 87–8",
    "classification into zones, 27, 156–8, 165",
    "classification of sources of release, 26, 155, 156",
    "continuous grade release, 26, 155",
    "effects of oxygen enrichment, 45",
    "european and international zonal relationships — gases/vapors/mists, 28",
    "frequency of repeats, 41",
    "generalized zonal classification — gas/vapour/mist, 46, 47",
    "generalized zonal extents — gas/vapour/mist, 47",
    "hazardous area extents — above ground rooms, 126, 134–43; around "
    "apertures in buildings, 139, 141, 147; below ground rooms, 127, 144, "
    "145; covered areas, 126; cyclone and bag filter, 159, 161 (drains, ducts, "
    "etc.) 76–80; dusts, 158–63; effect of forced local ventilation in "
    "buildings, 140–3; effect of high integrity ventilation in buildings, 143; "
    "effect of a roof with or without walls, 127–34; effect of forced "
    "ventilation in buildings, 137–40; effect of walls, 127–30; "
    "hoppers-indoor and outdoor, 159–62; intercommunication between open; "
    "areas with walls, 126; areas, 82–4; moving seals, 64, 65",
    "paint drying ovens, 146, 147",
    "paint spray booths, 146, 147",
    "pipe joints, 54–64",
    "rotating seals, 66, 67",
    "road and rail tankers, 72–6",
    "rooms adjacent to hazardous areas, 145",
    "sampling points, 80–2",
    "stock tanks, 67–72",
    "use of building dividers, 142",
    "hazardous areas for dusts, 150–63, 165",
    "hazardous areas in situations which are not well ventilated "
    "(gas/vapour/mist), 126–47",
    "hazardous areas in well ventilated situations (gas/vapour/mist), 43–85",
]

_G1_VI = [
    "áp dụng thông gió tự nhiên bổ sung, 135–7",
    "cơ sở tính toán (khí/hơi), 87–8",
    "phân loại thành các vùng, 27, 156–8, 165",
    "phân loại nguồn phát thải, 26, 155, 156",
    "mức phát thải liên tục, 26, 155",
    "ảnh hưởng của làm giàu oxy, 45",
    "mối quan hệ vùng châu Âu và quốc tế — khí/hơi/sương, 28",
    "tần suất lặp lại, 41",
    "phân loại vùng tổng quát — khí/hơi/sương, 46, 47",
    "phạm vi vùng tổng quát — khí/hơi/sương, 47",
    "phạm vi khu vực nguy hiểm — phòng ở mặt đất, 126, 134–43; quanh các lỗ "
    "mở trong tòa nhà, 139, 141, 147; phòng dưới mặt đất, 127, 144, 145; khu "
    "vực được che phủ, 126; bộ lọc dạng xoắn và túi, 159, 161 (cống, ống "
    "dẫn, v.v.) 76–80; bụi, 158–63; ảnh hưởng của thông gió cục bộ cưỡng "
    "bức trong tòa nhà, 140–3; ảnh hưởng của thông gió toàn vẹn cao trong tòa "
    "nhà, 143; ảnh hưởng của mái có hoặc không có tường, 127–34; ảnh hưởng "
    "của thông gió cưỡng bức trong tòa nhà, 137–40; ảnh hưởng của tường, "
    "127–30; phễu trong nhà và ngoài trời, 159–62; thông tin liên lạc giữa "
    "các khu vực hở; khu vực có tường, 126; các khu vực, 82–4; phớt di động, "
    "64, 65",
    "lò sấy sơn, 146, 147",
    "buồng phun sơn, 146, 147",
    "mối nối ống, 54–64",
    "phớt quay, 66, 67",
    "xe tăng và toa tăng đường sắt, 72–6",
    "phòng kề khu vực nguy hiểm, 145",
    "điểm lấy mẫu, 80–2",
    "bồn chứa, 67–72",
    "sử dụng vách ngăn tòa nhà, 142",
    "khu vực nguy hiểm đối với bụi, 150–63, 165",
    "khu vực nguy hiểm ở những nơi thông gió kém (khí/hơi/sương), 126–47",
    "khu vực nguy hiểm ở những nơi thông gió tốt (khí/hơi/sương), 43–85",
]

_G2_EN = [
    "(gases/vapours/liquids/mists/dusts), 30–2",
    "information sheet (dusts), 35",
    "process conditions, 30–4",
    "information sheet (gases/vapours mists), 33",
    "information sheet (process conditions-LEAC sheet), 36, 41",
    "inter area communication, 83, 84",
    "marking on drgs., 50, 51",
    "primary grade release, 26, 155, 156",
    "personnel required, 39–41",
    "procedures, 34–40",
    "relationship between — gas/vapour/mist and dust zones, 150",
    "relationship between grades of release and zones (dust clouds and "
    "layers), 156",
    "release times, 26",
    "secondary grade release, 26, 156",
    "simultaneous releases, 49",
    "source of hazard method, 48, 49",
]

_G2_VI = [
    "(khí/hơi/chất lỏng/sương/bụi), 30–2",
    "phiếu thông tin (bụi), 35",
    "điều kiện công nghệ, 30–4",
    "phiếu thông tin (khí/hơi sương), 33",
    "phiếu thông tin (điều kiện công nghệ – bảng LEAC), 36, 41",
    "liên lạc giữa các khu vực, 83, 84",
    "đánh dấu trên bản vẽ, 50, 51",
    "mức phát thải chính, 26, 155, 156",
    "nhân sự cần thiết, 39–41",
    "quy trình, 34–40",
    "mối quan hệ giữa — khí/hơi/sương và vùng bụi, 150",
    "mối quan hệ giữa cấp phát thải và vùng (đám bụi và lớp bụi), 156",
    "thời gian phát thải, 26",
    "mức phát thải phụ, 26, 156",
    "phát thải đồng thời, 49",
    "phương pháp nguồn nguy hiểm, 48, 49",
]

_G3_EN = [
    "types of gas/vapour/liquid release, 50, 51",
    "Zone 0, 27, 30, 52, 69, 70, 73, 76–80, 82–5, 140–2",
    "Zone 1, 145, 146, 165, 169, 171, 27, 30, 52, 53, 65–7, 69–71, 73–80, "
    "82–5, 134–42, 145–7, 165, 167–70, 171",
    "Zone 2, 28, 30, 52, 53, 65–7, 69, 70, 75, 76, 78, 80, 82–5, 136, 138, "
    "142, 145–7, 165, 167–70, 175",
    "Zone 20, 29, 30, 150, 155, 156, 159–63, 457",
    "Zone 21, 29, 30, 150, 156, 159–63",
    "Zone 22, 29–30, 150, 156, 157, 457, 159–63, 458",
    "Zone Y, 29, 30, 149, 150, 456–8",
    "Zone Z, 28, 30, 149, 150, 456–8",
]

_G3_VI = [
    "các loại phát thải khí/hơi/chất lỏng, 50, 51",
    "Zone 0, 27, 30, 52, 69, 70, 73, 76–80, 82–5, 140–2",
    "Zone 1, 145, 146, 165, 169, 171, 27, 30, 52, 53, 65–7, 69–71, 73–80, "
    "82–5, 134–42, 145–7, 165, 167–70, 171",
    "Zone 2, 28, 30, 52, 53, 65–7, 69, 70, 75, 76, 78, 80, 82–5, 136, 138, "
    "142, 145–7, 165, 167–70, 175",
    "Zone 20, 29, 30, 150, 155, 156, 159–63, 457",
    "Zone 21, 29, 30, 150, 156, 159–63",
    "Zone 22, 29–30, 150, 156, 157, 457, 159–63, 458",
    "Zone Y, 29, 30, 149, 150, 456–8",
    "Zone Z, 28, 30, 149, 150, 456–8",
]

_G5_EN = [
    "airflow calculation ‘p’, 560, 561",
    "cable inductance/resistance ratio ‘i’, 407",
    "distance travelled by liquid jet, 107, 108",
    "effect of obstructions (gas/vapour), 103–5",
    "evaporation rate from a pool, 108–11",
    "examples of release and extent calculations (gas/vapour), 105, 106",
    "examples of release and extent calculations (liquid below its boiling "
    "point), 113–6",
    "example of release and extent calculations (liquid above its boiling "
    "point), 118, 119",
    "example of dilution air requirement (gas/vapour release), 123",
    "extent of hazardous area around a pool of liquid, 111, 112",
    "extent of hazardous area (gas/vapour), 100–2, 143",
    "mass release of gas/vapour, 88–9",
    "mass release (liquid above its boiling point), 88, 89, 116, 117",
    "mass release (liquid below its atmospheric boiling point), 107",
    "minimum air flowrate for limited release ‘p’, 286",
    "minimum inert gas flowrate for unlimited release ‘p’, 287",
    "piezo electric device charge ‘i’, 369",
    "release velocity (gas/vapour), 100",
    "release velocity (liquid jet), 107, 108",
    "rotor/stator clearance ‘e’, 325",
    "rotor/stator clearances ‘e’, 325",
    "use of gas/vapour calculations, 119–21",
    "vaporization of liquid released above its boiling point, 116, 117",
    "volume of air to disperse gas/vapour release, 121",
    "volume of explosive atmosphere, 121, 122, 143",
    "volume release of gas/vapour, 89",
    "winding temperature ‘i’, 356, 357",
    "wiring temperature ‘i’, 355, 356",
]

_G5_VI = [
    "tính toán lưu lượng gió ‘p’, 560, 561",
    "tỷ số cảm kháng/điện trở của cáp ‘i’, 407",
    "quãng đường tia chất lỏng đi được, 107, 108",
    "ảnh hưởng của vật cản (khí/hơi), 103–5",
    "tốc độ bay hơi từ vũng, 108–11",
    "ví dụ về phát thải và mức độ — tính toán (khí/hơi), 105, 106",
    "ví dụ về phát thải và mức độ — tính toán (chất lỏng dưới điểm sôi), 113–6",
    "ví dụ về phát thải và mức độ — tính toán (chất lỏng trên điểm sôi), 118, 119",
    "ví dụ về yêu cầu không khí pha loãng (phát thải khí/hơi), 123",
    "mức độ khu vực nguy hiểm quanh vũng chất lỏng, 111, 112",
    "mức độ khu vực nguy hiểm (khí/hơi), 100–2, 143",
    "lượng phát thải khí/hơi, 88–9",
    "lượng phát thải (chất lỏng trên điểm sôi), 88, 89, 116, 117",
    "lượng phát thải (chất lỏng dưới điểm sôi khí quyển), 107",
    "lưu lượng không khí tối thiểu cho phát thải hạn chế ‘p’, 286",
    "lưu lượng khí trơ tối thiểu cho phát thải không hạn chế ‘p’, 287",
    "điện tích thiết bị áp điện ‘i’, 369",
    "vận tốc phát thải (khí/hơi), 100",
    "vận tốc phát thải (tia chất lỏng), 107, 108",
    "khe hở rôto/stato ‘e’, 325",
    "các khe hở rôto/stato ‘e’, 325",
    "sử dụng tính toán khí/hơi, 119–21",
    "sự bay hơi của chất lỏng thoát ra trên điểm sôi, 116, 117",
    "thể tích không khí để phân tán phát thải khí/hơi, 121",
    "thể tích bầu khí quyển nổ, 121, 122, 143",
    "thể tích phát thải khí/hơi, 89",
    "nhiệt độ cuộn dây ‘i’, 356, 357",
    "nhiệt độ dây dẫn ‘i’, 355, 356",
]

_G6_EN = [
    "Certificate of Conformity, 8–9",
    "example of Certificate, 14",
    "certification and marking information, 15–8",
    "certification body marks, 13, 204–7",
    "ex (conformity) mark, 8, 9, 170, 171",
    "future of certification, 18–20",
    "inspection certificate, 8–9",
    "protection coding, 15",
    "route to certification(future), 18–20",
    "sub-group coding, 17, 204–7",
    "temperature class coding, 17–18, 204–7",
]

_G6_VI = [
    "Giấy chứng nhận hợp chuẩn, 8–9",
    "ví dụ về Giấy chứng nhận, 14",
    "thông tin về chứng nhận và đánh dấu, 15–8",
    "dấu của tổ chức chứng nhận, 13, 204–7",
    "dấu Ex (hợp chuẩn), 8, 9, 170, 171",
    "tương lai của chứng nhận, 18–20",
    "giấy chứng nhận kiểm tra, 8–9",
    "mã bảo vệ, 15",
    "lộ trình chứng nhận(tương lai), 18–20",
    "mã nhóm phụ, 17, 204–7",
    "mã cấp nhiệt độ, 17–18, 204–7",
]

_G7_EN = [
    "construction of apparatus for dust risks, 456–73",
    "cable and conduit entries, 467",
    "dust protected enclosures, 459",
    "dust tight enclosures, 458, 459",
    "enclosures, 461, 462",
    "external connections, 466, 467",
    "external surface temperature, 459–61",
    "fuses and switchgear, 467, 468",
    "light transmitting parts, 465",
    "luminaires, 468",
    "normally opened joints, 462–4",
    "plugs and sockets, 468",
    "selection of ‘d’ apparatus, 471",
    "selection of ‘e’ apparatus, 471",
    "selection of ‘i’ apparatus, 471, 472",
    "selection of ‘m’ apparatus, 472",
    "selection of ‘o’ apparatus, 470",
    "selection of ‘p’ apparatus, 470",
    "selection of ‘q’ apparatus, 470, 471",
    "semi permanent joints, 464, 465",
]

_G7_VI = [
    "kết cấu thiết bị cho rủi ro bụi, 456–73",
    "đầu vào cáp và ống dẫn, 467",
    "vỏ bảo vệ chống bụi, 459",
    "vỏ kín bụi, 458, 459",
    "vỏ bọc, 461, 462",
    "kết nối bên ngoài, 466, 467",
    "nhiệt độ bề mặt bên ngoài, 459–61",
    "cầu chì và thiết bị đóng cắt, 467, 468",
    "bộ phận truyền sáng, 465",
    "đèn, 468",
    "mối nối mở bình thường, 462–4",
    "phích cắm và ổ cắm, 468",
    "lựa chọn thiết bị ‘d’, 471",
    "lựa chọn thiết bị ‘e’, 471",
    "lựa chọn thiết bị ‘i’, 471, 472",
    "lựa chọn thiết bị ‘m’, 472",
    "lựa chọn thiết bị ‘o’, 470",
    "lựa chọn thiết bị ‘p’, 470",
    "lựa chọn thiết bị ‘q’, 470, 471",
    "mối nối bán cố định, 464, 465",
]

_G8_EN = [
    "shafts and spindles, 465",
    "standards, 456–8",
    "construction of apparatus for gas/vapour/mist risks",
    "apparatus specification ‘i’, 406–11",
    "arcing and sparking internal parts ‘d’, 236, 264",
    "barrier devices ‘i’, 402–6",
    "bolt and screw shrouds, 196, 197",
    "breathing and draining devices ‘d’, 264–7",
    "bushings, 198, 261",
    "bushings ‘d’, 261",
    "cable entries/glands, 199–201, 267, 268",
    "cable glands ‘d’, 267, 268",
    "cables ‘i’, 419–26",
    "cap lamp requirements ‘e’, 317",
    "capacitors ‘q’, 221",
    "cemented joints ‘d’, 249",
    "cements, 198",
    "cells and batteries – protection concept ‘m’, 214, 215",
    "closing devices for unused entries ‘d’, 262",
    "comparison of grouping classification systems, 185",
    "comparison of temperature classification systems, 187",
    "conductor insulation ‘N’, 436, 437",
    "conduit entries, 201",
    "connection facilities, 198",
    "connection methods permitted ‘e’, 300",
    "construction requirements ‘e’, 297–310",
    "construction requirements ‘i’, 360–3, 370–84",
    "containment of flammable material ‘p’, 285–7",
    "containment with limited release ‘p’, 286, 287",
    "containment with unlimited release ‘p’, 287",
    "crimped connections ‘e’, 300, 301",
    "crowbar circuits ‘i’, 351, 352",
    "cylindrical joints ‘d’, 245, 246",
    "definition of terms, 178",
    "direct entry enclosures ‘d’, 259, 260",
    "earth/bonding connections, 198",
    "earth/bonding connections ‘i’, 382–4",
    "electronic and low power apparatus ‘N’, 442",
    "empty enclosures ‘d’, 269, 270",
    "encapsulant specification ‘m’, 210, 211",
    "encapsulation by embedding ‘m’, 213",
    "encapsulation by potting ‘m’, 213",
    "encapsulation ‘i’, 384, 385",
    "enclosure requirements, 188, 190, 191, 216, 217, 219, 220, 256–61, 297, "
    "298, 430–2",
    "enclosure with internal release ‘p’, 282–4",
    "enclosure with no internal release ‘p’, 280–3",
    "energy decay limits, 189",
    "energy limitation ‘N’, 447–9",
    "entry arrangements ‘d’, 261, 263, 267–9",
    "Ex components, 204",
    "external connections, 370–74, 433",
    "fasteners, 195",
    "faults and fault counting ‘i’, 338, 339, 411–9",
    "filling material electrical quality ‘q’, 219",
    "filling material size limits ‘q’, 219",
    "filling material type ‘q’, 219",
    "fixings, cylindrical joints ‘d’, 245–6",
    "fixings, flanged joints ‘d’, 232–6",
    "fixings, spigot joints, 242–4",
    "fixing, threaded joints ‘d’, 248, 249",
    "flamepaths, cylindrical joints ‘d’, 245, 246",
    "flamepaths-flanged joints ‘d’, 231",
    "flamepaths-spigot joints ‘d’, 236, 241",
    "flameproof joints and fixings ‘d’, 230–56",
    "flanged joints-flat ‘d’, 230–6",
    "fuses, 203, 213, 214, 221, 359, 360, 438",
    "general construction of apparatus to European standards, 178–207",
    "greasing arrangements, rotating shafts ‘d’, 254, 262",
    "heating devices ‘e’, 322–4",
    "indirect entry enclosures ‘d’, 259, 260",
    "infallible components and assemblies ‘i’, 385–402",
    "infallible containment ‘p’, 285, 286",
    "insulation and fixing of insulation of wiring ‘i’, 375",
    "machine conductors ‘e’, 325, 326",
    "interconnections in systems ‘i’, 335",
    "internal components and assemblies ‘p’, 292, 293",
    "internal connections, 364–6, 432, 433",
    "joints, shafts and rods ‘d’, 250–2",
    "joints shafts of rotating machines ‘d’, 242–54",
    "insulating materials ‘q’, 222",
    "interlocks, 197",
    "labyrinth joints ‘d’, 250",
    "lampholders ‘d’, 270–3",
    "lamp types permitted ‘e’, 313",
    "light metal enclosures, 193, 194",
    "liquids in enclosures ‘d’, 264",
    "luminaires, 203, 438–42",
    "mains powered luminaires ‘e’, 313–7",
    "maintenance arrangements ‘p’, 288, 289",
    "marking and labels, 204–7",
    "measuring instruments ‘e’, 318, 319",
    "mechanical and thermal strength, 188, 189, 192",
    "method of sub grouping, 181–4",
    "method of temperature classification, 181–7",
    "optocouplers ‘q’, 221",
    "non incendive components ‘N’, 443–5",
    "obstructions near flamepaths ‘d’, 264",
    "non-sealed apparatus ‘o’, 217",
    "oil requirements ‘o’, 218",
    "operating temperature limits, 188",
    "piezo electric devices ‘i’, 368, 369",
    "plastics material charge, 192",
    "plugs and sockets, 203",
    "plugs and sockets ‘e’, 298, 299",
    "printed circuit board conductor temperature ‘i’, 354, 355",
    "resistors ‘q’, 221",
    "requirements for ducting ‘p’, 290–2",
    "requirements for enclosures ‘p’, 287–9",
    "restricted breathing enclosures ‘N’, 450–2",
    "rotating electrical machines, 202, 324–9, 437, 438",
    "sealed apparatus and devices, 216, 217, 445–7",
    "safety provisions and devices ‘p’, 293–5",
    "safety shunts ‘i’, 343, 344, 354, 363, 364",
    "secondary battery construction ‘e’, 319–22",
    "semiconductors ‘i’, 363, 364",
    "separation of bare live, 213, 214, 221, 222, 256, 257, 300–11, 376–82, "
    "433–7",
    "simple apparatus ‘i’, 354",
    "size limits-non metallic enclosures ‘d’, 256, 257",
    "small component temperature relaxations ‘i’, 354",
    "soldered joints ‘i’, 366, 367",
    "spark arresters ‘p’, 291, 292",
    "special fasteners, 195–7",
    "spigot joints, plane and composite ‘d’, 236–44",
    "starting current-machines ‘e’, 328",
    "stator/rotor clearance of machines ‘e’, 325",
    "stopper boxes ‘d’, 268, 269",
    "switchgear, 203",
    "terminal box temperatures ‘e’, 311, 312",
    "terminal boxes, 199",
    "terminal boxes ‘o’, 218",
    "terminal boxes ‘q’, 223",
    "terminals and connections ‘e’, 298–300",
    "threaded joints-parallel and taper ‘d’, 246–8",
    "transformers ‘e’, 317, 318",
    "transformers ‘q’, 220",
    "tₑ time for machines ‘e’, 326–8",
    "weatherproofing of flanged joints ‘d’, 231, 232",
    "weatherproofing of spigot joints ‘d’, 241, 241",
    "windings ‘e’, 309, 310",
    "winding and wiring temperature, 326–8, 354–6, 398, 399",
]

_G8_VI = [
    "trục và trục quay, 465",
    "tiêu chuẩn, 456–8",
    "kết cấu thiết bị cho rủi ro khí/hơi/sương",
    "thông số kỹ thuật thiết bị ‘i’, 406–11",
    "bộ phận bên trong phát hồ quang và tia lửa ‘d’, 236, 264",
    "thiết bị rào ‘i’, 402–6",
    "mũ che bulông và vít, 196, 197",
    "thiết bị thở và thoát nước ‘d’, 264–7",
    "ống lót, 198, 261",
    "ống lót ‘d’, 261",
    "đầu vào cáp/ống dẫn, 199–201, 267, 268",
    "đầu nối cáp ‘d’, 267, 268",
    "cáp ‘i’, 419–26",
    "yêu cầu đèn mũ ‘e’, 317",
    "tụ điện ‘q’, 221",
    "mối nối xi măng ‘d’, 249",
    "xi măng, 198",
    "pin và ắc quy – nguyên lý bảo vệ ‘m’, 214, 215",
    "thiết bị đóng các đầu vào không dùng ‘d’, 262",
    "so sánh hệ thống phân nhóm, 185",
    "so sánh hệ thống phân loại nhiệt độ, 187",
    "cách điện dẫn điện ‘N’, 436, 437",
    "đầu vào ống dẫn, 201",
    "tiện ích kết nối, 198",
    "phương pháp nối được phép ‘e’, 300",
    "yêu cầu kết cấu ‘e’, 297–310",
    "yêu cầu kết cấu ‘i’, 360–3, 370–84",
    "chứa vật liệu dễ cháy ‘p’, 285–7",
    "chứa có phát thải hạn chế ‘p’, 286, 287",
    "chứa có phát thải không hạn chế ‘p’, 287",
    "mối nối ép ‘e’, 300, 301",
    "mạch crowbar ‘i’, 351, 352",
    "mối nối hình trụ ‘d’, 245, 246",
    "định nghĩa thuật ngữ, 178",
    "vỏ vào trực tiếp ‘d’, 259, 260",
    "kết nối nối đất/liên kết, 198",
    "kết nối nối đất/liên kết ‘i’, 382–4",
    "thiết bị điện tử công suất thấp ‘N’, 442",
    "vỏ rỗng ‘d’, 269, 270",
    "thông số kỹ thuật chất đúc bọc ‘m’, 210, 211",
    "đúc bọc bằng nhúng ‘m’, 213",
    "đúc bọc bằng chân không ‘m’, 213",
    "đúc bọc ‘i’, 384, 385",
    "yêu cầu vỏ bọc, 188, 190, 191, 216, 217, 219, 220, 256–61, 297, 298, 430–2",
    "vỏ có phát thải bên trong ‘p’, 282–4",
    "vỏ không có phát thải bên trong ‘p’, 280–3",
    "giới hạn suy giảm năng lượng, 189",
    "giới hạn năng lượng ‘N’, 447–9",
    "sắp xếp đầu vào ‘d’, 261, 263, 267–9",
    "linh kiện Ex, 204",
    "kết nối bên ngoài, 370–74, 433",
    "chi tiết cố định, 195",
    "lỗi và đếm lỗi ‘i’, 338, 339, 411–9",
    "chất độn – chất lượng điện ‘q’, 219",
    "giới hạn kích thước chất độn ‘q’, 219",
    "loại chất độn ‘q’, 219",
    "chi tiết cố định, mối nối hình trụ ‘d’, 245–6",
    "chi tiết cố định, mối nối mặt bích ‘d’, 232–6",
    "chi tiết cố định, mối nối ren chốt, 242–4",
    "chi tiết cố định, mối nối ren ‘d’, 248, 249",
    "đường ngọn lửa, mối nối hình trụ ‘d’, 245, 246",
    "đường ngọn lửa – mối nối mặt bích ‘d’, 231",
    "đường ngọn lửa – mối nối ren chốt ‘d’, 236, 241",
    "mối nối chống cháy nổ và chi tiết cố định ‘d’, 230–56",
    "mối nối mặt bích – phẳng ‘d’, 230–6",
    "cầu chì, 203, 213, 214, 221, 359, 360, 438",
    "kết cấu chung của thiết bị theo tiêu chuẩn châu Âu, 178–207",
    "sắp xếp bôi trơn, trục quay ‘d’, 254, 262",
    "thiết bị gia nhiệt ‘e’, 322–4",
    "vỏ vào gián tiếp ‘d’, 259, 260",
    "linh kiện và cụm không hỏng ‘i’, 385–402",
    "chứa không hỏng ‘p’, 285, 286",
    "cách điện và cố định cách điện của dây dẫn ‘i’, 375",
    "dẫn điện của máy ‘e’, 325, 326",
    "kết nối liên hệ trong hệ thống ‘i’, 335",
    "linh kiện và cụm bên trong ‘p’, 292, 293",
    "kết nối bên trong, 364–6, 432, 433",
    "mối nối, trục và thanh ‘d’, 250–2",
    "mối nối trục của máy quay ‘d’, 242–54",
    "vật liệu cách điện ‘q’, 222",
    "khóa liên động, 197",
    "mối nối mê cung ‘d’, 250",
    "đui đèn ‘d’, 270–3",
    "loại đèn được phép ‘e’, 313",
    "vỏ kim loại nhẹ, 193, 194",
    "chất lỏng trong vỏ bọc ‘d’, 264",
    "đèn, 203, 438–42",
    "đèn nguồn chính ‘e’, 313–7",
    "sắp xếp bảo trì ‘p’, 288, 289",
    "dấu nhãn và nhãn mác, 204–7",
    "dụng cụ đo ‘e’, 318, 319",
    "độ bền cơ học và nhiệt, 188, 189, 192",
    "phương pháp phân nhóm phụ, 181–4",
    "phương pháp phân loại nhiệt độ, 181–7",
    "bộ ghép quang ‘q’, 221",
    "linh kiện không đánh lửa ‘N’, 443–5",
    "vật cản gần đường ngọn lửa ‘d’, 264",
    "thiết bị không kín ‘o’, 217",
    "yêu cầu dầu ‘o’, 218",
    "giới hạn nhiệt độ vận hành, 188",
    "thiết bị áp điện ‘i’, 368, 369",
    "điện tích vật liệu nhựa, 192",
    "phích cắm và ổ cắm, 203",
    "phích cắm và ổ cắm ‘e’, 298, 299",
    "nhiệt độ dẫn mạch in ‘i’, 354, 355",
    "điện trở ‘q’, 221",
    "yêu cầu đối với ống dẫn ‘p’, 290–2",
    "yêu cầu đối với vỏ bọc ‘p’, 287–9",
    "vỏ thở hạn chế ‘N’, 450–2",
    "máy điện quay, 202, 324–9, 437, 438",
    "thiết bị và dụng cụ kín, 216, 217, 445–7",
    "thiết bị và dụng cụ an toàn ‘p’, 293–5",
    "đường dẫn an toàn ‘i’, 343, 344, 354, 363, 364",
    "cấu tạo ắc quy phụ ‘e’, 319–22",
    "chất bán dẫn ‘i’, 363, 364",
    "khoảng cách dây mang điện trần, 213, 214, 221, 222, 256, 257, 300–11, "
    "376–82, 433–7",
    "thiết bị đơn giản ‘i’, 354",
    "giới hạn kích thước – vỏ bọc không kim loại ‘d’, 256, 257",
    "nới lỏng nhiệt độ linh kiện nhỏ ‘i’, 354",
    "mối hàn ‘i’, 366, 367",
    "bộ chặn tia lửa ‘p’, 291, 292",
    "chi tiết cố định đặc biệt, 195–7",
    "mối nối ren chốt, phẳng và ghép ‘d’, 236–44",
    "dòng khởi động – máy ‘e’, 328",
    "khe hở stato/rôto của máy ‘e’, 325",
    "hộp chặn ‘d’, 268, 269",
    "thiết bị đóng cắt, 203",
    "nhiệt độ hộp đầu cuối ‘e’, 311, 312",
    "hộp đầu cuối, 199",
    "hộp đầu cuối ‘o’, 218",
    "hộp đầu cuối ‘q’, 223",
    "đầu cuối và kết nối ‘e’, 298–300",
    "mối nối ren – song song và côn ‘d’, 246–8",
    "máy biến áp ‘e’, 317, 318",
    "máy biến áp ‘q’, 220",
    "thời gian tₑ của máy ‘e’, 326–8",
    "làm kín chống thời tiết mối nối mặt bích ‘d’, 231, 232",
    "làm kín chống thời tiết mối nối ren chốt ‘d’, 241, 241",
    "cuộn dây ‘e’, 309, 310",
    "nhiệt độ cuộn dây và dây dẫn, 326–8, 354–6, 398, 399",
]

_NOTE_EN = (
    "<b>Printed-source feature: Zone Y and Zone Z, and the two-column index.</b> "
    "The entries 'Zone Y, 29, 30, 149, 150, 456–8' and 'Zone Z, 28, 30, 149, "
    "150, 456–8' are exactly as printed; they are not corrected to Zones 3 "
    "and 4 or to any other designation, and their page numbers are retained "
    "unchanged. On printed pp. 637–641 the OCR text layer scrambles the two "
    "index columns, so entry order was restored from the page images in "
    "printed reading order (left column top-to-bottom, then right column). "
    "Other printed oddities kept verbatim include 'BS 5245 part 5', "
    "'BS 229, 228, 229', 'gases/vapors/mists, 28', "
    "'route to certification(future), 18–20', the inserted line 'areas with "
    "walls, 126' between the wrapped lines of 'intercommunication between "
    "open areas, 82–4', and the repeated page number '241, 241' in "
    "'weatherproofing of spigot joints'."
)

_NOTE_VI = (
    "<b>Đặc điểm của nguyên bản: Zone Y và Zone Z, và chỉ mục hai cột.</b> "
    "Các mục 'Zone Y, 29, 30, 149, 150, 456–8' và 'Zone Z, 28, 30, 149, 150, "
    "456–8' được giữ đúng như bản in; không sửa thành Vùng 3, Vùng 4 hay ký "
    "hiệu khác, và giữ nguyên số trang. Trên các trang in 637–641, lớp văn "
    "bản OCR xáo trộn hai cột chỉ mục, nên thứ tự mục được khôi phục từ ảnh "
    "trang in theo thứ tự đọc (cột trái từ trên xuống, rồi cột phải). Các nét "
    "đặc thù khác của bản in cũng được giữ nguyên: 'BS 5245 part 5', "
    "'BS 229, 228, 229', 'gases/vapors/mists, 28', "
    "'route to certification(future), 18–20', dòng chèn 'areas with walls, "
    "126' nằm giữa hai dòng của 'intercommunication between open areas, 82–4', "
    "và số trang lặp '241, 241' trong 'weatherproofing of spigot joints'."
)


def body_vi():
    b = []
    b.append(p(_join("Phân loại khu vực:", _G1_VI)))
    b.append(p(_join("Thu thập thông tin", _G2_VI)))
    b.append(p(_join("Phân loại khu vực: (tiếp theo)", _G3_VI)))
    b.append(note(_NOTE_VI))
    b.append(p(_join("Tiêu chuẩn và quy phạm Anh:", _BS)))
    b.append(p(_join("Tính toán:", _G5_VI)))
    b.append(p(_join("Chứng nhận và dấu của Cộng đồng (Châu Âu):", _G6_VI)))
    b.append(p(_join("Thiết bị điện cho môi trường nổ:", _G7_VI)))
    b.append(p(_join("Thiết bị điện cho môi trường nổ: (tiếp theo)", _G8_VI)))
    return "".join(b)


def body_en():
    b = []
    b.append(p(_join("Area classification:", _G1_EN)))
    b.append(p(_join("Information collection", _G2_EN)))
    b.append(p(_join("Area classification: (continued)", _G3_EN)))
    b.append(note(_NOTE_EN))
    b.append(p(_join("British Standards and codes:", _BS)))
    b.append(p(_join("Calculations:", _G5_EN)))
    b.append(p(_join("Community (European) certificates and marks:", _G6_EN)))
    b.append(p(_join("Electrical apparatus for explosive atmospheres:", _G7_EN)))
    b.append(p(_join("Electrical apparatus for explosive atmospheres: "
                     "(continued)", _G8_EN)))
    return "".join(b)
