# -*- coding: utf-8 -*-
"""FII Unit 10A — Piezoelectric Sensors, §10.1–10.4.1, bilingual EN/VI prose."""
from fii_common import h4, p, ol, eq, fig

import fiifig10 as F


MATERIALS_EN = [
    "Natural: Quartz, Rochelle salt.",
    "Synthetic: Lithium sulfate, ammonium dihydrogen phosphate.",
    "Polarised ferroelectric crystals: Barium titanate, lead zirconate titanate.",
]
MATERIALS_VI = [
    "Tự nhiên: Thạch anh, muối Rochelle.",
    "Tổng hợp: Lithi sunfat, amoni dihydro photphat.",
    "Tinh thể sắt điện đã phân cực: Bari titanat, chì zirconat titanat.",
]

EQ101 = ("g<sub>33</sub> = Field produced in direction 3 / "
         "Stress applied for direction 3 = "
         "(e<sub>o</sub>/t)/(f<sub>i</sub>/wl)")
EQ102 = ("d<sub>33</sub> = Charge generated in direction 3 / "
         "Force applied in direction 3 = Q/f<sub>i</sub>")


def body_vi():
    b = []
    b.append(h4("10.1 Giới thiệu", "10.1 Introduction"))
    b.append(p("Khi một số vật liệu rắn bị biến dạng, chúng sinh ra điện tích "
               "bên trong vật liệu. Hiệu ứng này có thể đảo ngược và được gọi "
               "là hiệu ứng áp điện. Các cảm biến hoạt động theo nguyên lý "
               "chuyển đổi năng lượng cơ–điện được gọi là cảm biến áp điện. "
               "Nếu lực được tác dụng lên một tinh thể áp điện đặt giữa hai "
               "bản cực điện cực thì điện tích sẽ xuất hiện giữa hai bản cực "
               "và có thể được hiệu chuẩn theo lực và gia tốc tác dụng lên "
               "tinh thể. Các lĩnh vực ứng dụng chính là đo gia tốc và đo lực. "
               "Tinh thể cũng được dùng để phát tín hiệu siêu âm vì hiệu ứng "
               "này có thể đảo ngược."))

    b.append(h4("10.2 Hiện tượng áp điện", "10.2 Piezoelectric Phenomenon"))
    b.append(p("Năm 1880, anh em Curie đã phát hiện hiệu ứng áp điện trực tiếp "
               "ở một số chất điện môi tinh thể rắn như thạch anh. Trong điều "
               "kiện không có ứng suất, khi lực được tác dụng theo hướng dọc "
               "(sự sắp xếp các nguyên tử trong tinh thể áp điện được thể hiện "
               "ở Hình 10.1), điện tích xuất hiện trên hai mặt A và B "
               "(Hình 10.2). Đây được gọi là hiệu ứng dọc. Khi lực được tác "
               "dụng theo hướng ngang (Hình 10.3), điện tích cũng xuất hiện "
               "trên hai mặt A và B và được gọi là hiệu ứng ngang."))
    b.append(fig(1, F.fig_f1001()))
    b.append(fig(2, F.fig_f1002()))
    b.append(fig(3, F.fig_f1003()))

    b.append(h4("10.3 Vật liệu áp điện", "10.3 Piezoelectric Materials"))
    b.append(p("Các vật liệu thể hiện hiệu ứng áp điện đáng kể và hữu ích "
               "được xếp vào ba nhóm chính:"))
    b.append(ol(MATERIALS_VI))
    b.append(p("Nhờ cấu trúc phi đối xứng tự nhiên, các vật liệu tinh thể "
               "không phải tinh thể sắt điện thể hiện hiệu ứng này mà không "
               "cần xử lý thêm. Tuy nhiên, đối với tinh thể sắt điện thì cần "
               "thực hiện một công đoạn xử lý nhất định. Vật liệu sắt điện "
               "phải được phân cực nhân tạo bằng cách đặt vào vật liệu một "
               "điện trường mạnh trong khi nung nóng vật liệu lên nhiệt độ "
               "cao hơn điểm Curie của nó. Sau đó vật liệu được làm nguội "
               "chậm mà điện trường vẫn tiếp tục được duy trì. Khi điện "
               "trường bên ngoài bị loại bỏ, vật liệu còn giữ lại độ phân "
               "cực dư, cho phép nó thể hiện hiệu ứng áp điện."))

    b.append(h4("10.4 Bộ chuyển đổi áp điện",
                "10.4 Piezoelectric Transducers"))
    b.append(p("Khi có lực tác dụng, tinh thể bị biến dạng và xảy ra sự dịch "
               "chuyển tương đối giữa các điện tích âm và dương bên trong "
               "tinh thể. Sự dịch chuyển điện tích làm xuất hiện điện tích "
               "có cực tính ngược nhau trên hai bề mặt đối diện của tinh thể. "
               "Nếu các bề mặt này tiếp xúc với điện cực kim loại thì điện "
               "tích sinh ra có thể được hiệu chuẩn theo lực tác dụng. Các "
               "điện cực trở thành bản cực của tụ điện vì vật liệu áp điện "
               "về cơ bản là chất cách điện. Do đó, khi lực được tác dụng lên "
               "bộ chuyển đổi áp điện, nó được xem như một nguồn phát điện "
               "tích và một tụ điện."))
    b.append(p("Bây giờ ta sẽ định nghĩa và giải thích các đặc tính chính. "
               "Các hằng số vật lý có hai chỉ số dưới mô tả hiện tượng xảy "
               "ra bên trong tinh thể. Ở đây, chỉ số thứ nhất đề cập đến "
               "phương của hiệu ứng điện và chỉ số thứ hai đề cập đến phương "
               "của hiệu ứng cơ theo hệ thống đánh số trục. Trong Hình 10.4, "
               "các hướng 1, 2 và 3 biểu thị nén hoặc kéo, còn các hướng 4, 5 "
               "và 6 biểu thị cắt."))
    b.append(fig(4, F.fig_f1004()))
    b.append(fig(5, F.fig_f1005()))

    b.append(h4("10.4.1 Hằng số vật lý của bộ chuyển đổi áp điện",
                "10.4.1 Physical Constants of Piezoelectric Transducer"))
    b.append(p("Có hai họ hằng số được dùng để mô tả hiệu ứng áp điện: hằng "
               "số g và hằng số d. Chúng được biểu diễn bằng g<sub>ij</sub> "
               "và d<sub>ij</sub>, trong đó i là phương của hiệu ứng điện và "
               "j là phương của hiệu ứng cơ."))
    b.append(p("Hằng số g được định nghĩa là:"))
    b.append(eq(EQ101, num="10.1"))
    b.append(p("Hằng số d được định nghĩa là:"))
    b.append(eq(EQ102, num="10.2"))
    b.append(p("Hơn nữa, P = [d] σ, trong đó P là độ phân cực, σ là ứng suất "
               "và [d] là ma trận độ nhạy."))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("10.1 Introduction", "10.1 Introduction"))
    b.append(p("When some solid materials are deformed, they generate within "
               "them an electric charge. The effect is reversible and it is "
               "called piezoelectric effect. The sensors which work on the "
               "principle of electromechanical energy conversion are called "
               "piezoelectric sensors. If the force is applied to a "
               "piezoelectric crystal which is placed in between two plates "
               "of electrodes, charge will be developed across the plates and "
               "it can be calibrated in terms of force and acceleration "
               "applied to the crystals. The main application areas are "
               "measurement of acceleration and force. The crystals are also "
               "used for generating ultrasonic signals, since the effect is "
               "reversible."))

    b.append(h4("10.2 Piezoelectric Phenomenon",
                "10.2 Piezoelectric Phenomenon"))
    b.append(p("In 1880 Curie brothers discovered the direct piezoelectric "
               "effect in certain solid crystalline dielectric substances such "
               "as quartz. Under stress-free condition, when force is applied "
               "in longitudinal direction (placement of atoms in a "
               "piezoelectric crystal is shown in Fig. 10.1), charge is "
               "developed on the two faces A and B (Fig. 10.2). This is known "
               "as longitudinal effect. When force is applied in transverse "
               "direction (Fig. 10.3), charges are developed on the two faces "
               "A and B and it is known as transverse effect."))
    b.append(fig(1, F.fig_f1001()))
    b.append(fig(2, F.fig_f1002()))
    b.append(fig(3, F.fig_f1003()))

    b.append(h4("10.3 Piezoelectric Materials",
                "10.3 Piezoelectric Materials"))
    b.append(p("The materials that exhibit a significant and useful "
               "piezoelectric effect fall under three main groups:"))
    b.append(ol(MATERIALS_EN))
    b.append(p("Because of their natural asymmetric structure, the crystal "
               "materials other than ferroelectric crystals exhibit the effect "
               "without further processing. However, for ferroelectric "
               "crystals they need to undergo a certain processing. "
               "Ferroelectric materials must be artificially polarised by "
               "applying a strong electric field to the material, while it is "
               "heated to a temperature above the Curie point of the material. "
               "They are then slowly cooled with the field still applied. When "
               "external field is removed, they have a remnant polarisation "
               "which allows them to exhibit the piezoelectric effect."))

    b.append(h4("10.4 Piezoelectric Transducers",
                "10.4 Piezoelectric Transducers"))
    b.append(p("When the force is applied, the crystal deforms and there is "
               "relative displacement of the negative and positive charges "
               "within the crystal. The displacement of charges causes charges "
               "of opposite polarity to appear on the two opposite surfaces of "
               "the crystal. If the surfaces are in contact with a metal "
               "electrode, the charge developed can be calibrated in terms of "
               "the force applied. The electrodes become the plates of the "
               "capacitor since the piezoelectric material is basically an "
               "insulator. Therefore, when the force is applied on the "
               "piezoelectric transducer, it will be considered as a charge "
               "generator and capacitor."))
    b.append(p("Now we shall define and explain the main characteristics. "
               "Different double subscripted physical constants describe the "
               "phenomenon that occurs within the crystal. Here, the first "
               "subscript refers to the direction of the electrical effect and "
               "the second to that of the mechanical effect by axis numbering "
               "system. In Fig. 10.4 directions 1, 2, and 3 represent "
               "compression or tension and directions 4, 5, and 6 represent "
               "shear."))
    b.append(fig(4, F.fig_f1004()))
    b.append(fig(5, F.fig_f1005()))

    b.append(h4("10.4.1 Physical Constants of Piezoelectric Transducer",
                "10.4.1 Physical Constants of Piezoelectric Transducer"))
    b.append(p("There are two families of constants, g constants and d "
               "constants, which are used to describe the piezoelectric "
               "effect. These are expressed as g<sub>ij</sub> and "
               "d<sub>ij</sub>, where i is the direction of electric effect "
               "and j is the direction of mechanical effect."))
    b.append(p("The g constant is defined as"))
    b.append(eq(EQ101, num="10.1"))
    b.append(p("The d constant is defined as"))
    b.append(eq(EQ102, num="10.2"))
    b.append(p("Moreover, P = [d] σ, where P is the polarisation, σ is the "
               "stress, and [d] is the sensitivity matrix."))
    return "".join(b)
