# -*- coding: utf-8 -*-
"""FII Unit 12A - Measurement of Magnetic Field, paragraphs 12.1-12.2.2."""
from fii_common import h4, p, eq, fig

import fiifig12 as F


EQ1 = "B = μH"
EQ2 = "E = NA cosα dB/dt"
EQ3 = "φ = A cosα B"
EQ4 = "E = N dφ/dt"
EQ5 = "E<sub>r.m.s.</sub> = (1/√2) NABω"
EQ6 = "E<sub>H</sub> = K<sub>H</sub> IB/t"


def body_vi():
    b = []
    b.append(h4("12.1 Nguyên lý đo trường từ",
                "12.1 Principle of Measurement of Magnetic Field"))
    b.append(p("Sơ đồ kỹ thuật đo được thể hiện trong Hình 12.1. Một cuộn dây "
               "phẳng có N vòng được đặt trong trường từ như trong Hình 12.1. "
               "Chiều dài của cuộn dây là L và diện tích mặt cắt ngang là A."))
    b.append(p("Cường độ trường từ H và mật độ thông lượng từ B hướng theo chiều "
               "như trong hình và liên hệ với nhau theo biểu thức sau:"))
    b.append(eq(EQ1))
    b.append(p("trong đó B là mật độ thông lượng từ, đơn vị Weber/(mét)<sup>2</sup>; "
               "H là cường độ trường từ, đơn vị Ampere/mét; μ là độ thấm từ của "
               "không gian tự do và bằng 4Ω × 10<sup>−7</sup> H/m."))
    b.append(fig(1, F.fig_f1201()))

    b.append(p("Điện áp đầu ra (E) của cuộn dây được cho bởi:"))
    b.append(eq(EQ2))
    b.append(p("trong đó A là diện tích mặt cắt ngang của cuộn, tính bằng "
               "mét<sup>2</sup>; α là góc tạo bởi giữa hướng của trường từ và một "
               "đường thẳng vuông góc với mặt phẳng của cuộn; N là số vòng của "
               "cuộn dây."))
    b.append(p("Tổng thông lượng đi qua vòng dây là"))
    b.append(eq(EQ3))
    b.append(p("Do đó"))
    b.append(eq(EQ4))
    b.append(p("Điện áp đầu ra của bộ chuyển đổi tỉ lệ với tốc độ thay đổi của "
               "trường từ. Nếu một cuộn dây cố định được đặt trong một trường từ "
               "ổn định, không thay đổi theo thời gian, thì sẽ không có đầu ra. "
               "Như vậy, cuộn dò là bộ chuyển đổi biến tín hiệu trường từ thành "
               "điện áp. Để thuận tiện cho việc đo một trường từ ổn định, cần tạo "
               "ra một số chuyển động của cuộn dò. Một phương pháp điển hình là "
               "quay cuộn dây trong trường từ như trong Hình 12.2."))
    b.append(p("Giá trị căn bậc hai trung bình (rms) của điện áp đầu ra đối với "
               "thiết bị này là"))
    b.append(eq(EQ5))
    b.append(p("trong đó ω là vận tốc góc quay của cuộn dây. Độ chính xác của "
               "thiết bị cuộn dò phụ thuộc vào độ chính xác khi đo các kích "
               "thước của cuộn dây. Cuộn dây phải đủ nhỏ để trường từ không đổi "
               "trên toàn bộ diện tích của nó."))
    b.append(fig(2, F.fig_f1202()))

    # Hình 12.3 nằm đầu trang in 185, trước tiêu đề mục 12.2.
    b.append(fig(3, F.fig_f1203()))

    b.append(h4("12.2 Hiệu ứng Hall", "12.2 Hall Effect"))
    b.append(p("Hiệu ứng Hall là hiệu điện thế (điện áp Hall) xuất hiện ở phía "
               "đối diện của một tấm mỏng vật liệu dẫn điện hoặc bán dẫn ở dạng "
               "'thanh Hall', mà qua đó có dòng điện chạy và từ trường được tác "
               "dụng vuông góc với phần tử Hall. Tỷ số giữa điện áp được tạo ra "
               "và lượng dòng điện được gọi là điện trở Hall và là đặc tính của "
               "vật liệu chế tạo bộ chuyển đổi. Cảm biến hiệu ứng Hall được thể "
               "hiện trong Hình 12.3."))

    b.append(h4("12.2.1 Bộ chuyển đổi hiệu ứng Hall",
                "12.2.1 Hall-Effect Transducers"))
    b.append(p("Một tấm bán dẫn có độ dày 't' được nối như trong hình để dòng "
               "điện ngoài I chạy qua vật liệu. Khi từ trường được tác dụng lên "
               "tấm theo hướng vuông góc với mặt của tấm, sẽ sinh ra một điện "
               "thế 'E<sub>H</sub>' như thể hiện. Điện thế này được gọi là điện "
               "áp Hall và được cho bởi:"))
    b.append(eq(EQ6))
    b.append(p("trong đó I tính bằng Ampere; B tính bằng Gauss; t tính bằng "
               "centimet. Hằng số tỉ lệ được gọi là hệ số Hall và có đơn vị "
               "Volt – centimet trên Ampere – Gauss. Các thiết bị hiệu ứng Hall "
               "tạo ra mức tín hiệu điện áp rất thấp cần được khuếch đại. Cảm "
               "biến hiệu ứng Hall tích hợp thực chất là một thiết bị chứa cả "
               "cảm biến vừa được mô tả và bộ khuếch đại mạch tích hợp khuếch đại "
               "cao trong cùng một vỏ."))

    b.append(h4("12.2.2 Ưu điểm của bộ chuyển đổi hiệu ứng Hall",
                "12.2.2 Advantages of Hall-Effect Transducers"))
    b.append(p("Khi được đóng gói phù hợp, các bộ chuyển đổi hiệu ứng Hall không "
               "bị ảnh hưởng bởi bụi, bẩn, bùn và nước. Những đặc tính này làm "
               "cho chúng vượt trội trong cảm biến vị trí so với các phương pháp "
               "thay thế như cảm biến quang học và cảm biến cơ điện."))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("12.1 Principle of Measurement of Magnetic Field",
                "12.1 Principle of Measurement of Magnetic Field"))
    b.append(p("The schematic of measurement technique is shown in Fig. 12.1. A "
               "flat coil with N turns is placed in the magnetic field as shown "
               "in Fig. 12.1. The length of the coil is L and the cross-sectional "
               "area is A."))
    b.append(p("The magnetic field strength H and magnetic flux density B are in "
               "the direction shown and are related by the following expression:"))
    b.append(eq(EQ1))
    b.append(p("where B is the magnetic flux density in Weber/(metre)<sup>2</sup>; "
               "H is the magnetic field strength in Ampere/metre; μ is the "
               "magnetic permeability for free space and equals "
               "4Ω × 10<sup>−7</sup> H/m."))
    b.append(fig(1, F.fig_f1201()))

    b.append(p("The voltage output (E) of the coil is given by"))
    b.append(eq(EQ2))
    b.append(p("where A is area of cross-section of the coil, in metre<sup>2</sup>; "
               "α is the angle formed between the direction of the magnetic "
               "field and a line drawn perpendicular to the plane of the coil; "
               "N is the number of turns of the coil."))
    b.append(p("The total flux through the loop is"))
    b.append(eq(EQ3))
    b.append(p("Therefore"))
    b.append(eq(EQ4))
    b.append(p("Voltage output of the transducer is proportional to rate of "
               "change of the magnetic field. If a stationary coil is placed in "
               "a steady magnetic field which is not time varying then there "
               "will be no output. The search coil is thus a transducer that "
               "transforms a magnetic field signal into voltage. To facilitate "
               "the measurement of a steady magnetic field it is necessary to "
               "provide some movement of the search coil. A typical method is "
               "to rotate the coil in the magnetic field as shown in Fig. 12.2."))
    b.append(p("The root mean square (rms) value of the output voltage for such "
               "a device is"))
    b.append(eq(EQ5))
    b.append(p("where ω is the angular velocity of rotation of the coil. The "
               "accuracy of search coil device depends on the accuracy with "
               "which the dimensions of coil are measured. The coil should be "
               "small enough so that the magnetic field is constant over its "
               "area."))
    b.append(fig(2, F.fig_f1202()))

    # Figure 12.3 sits at the top of printed p.185, ahead of the 12.2 heading.
    b.append(fig(3, F.fig_f1203()))

    b.append(h4("12.2 Hall Effect", "12.2 Hall Effect"))
    b.append(p("The Hall effect refers to the potential difference (Hall voltage) "
               "on the opposite side of a thin sheet of conducting or "
               "semi-conducting material in the form of 'Hall bar' through which "
               "an electric current is flowing and a magnetic field is applied "
               "perpendicular to the Hall element. The ratio of the voltage "
               "created to the amount of current is known as the Hall resistance "
               "and it is the characteristic of the material of the transducer. "
               "The Hall-effect sensor is shown in Fig. 12.3."))

    b.append(h4("12.2.1 Hall-Effect Transducers",
                "12.2.1 Hall-Effect Transducers"))
    b.append(p("A semiconductor plate of thickness 't' is connected as shown so "
               "that an external current I passes through the material. When a "
               "magnetic field is applied to the plate in a direction "
               "perpendicular to the surface of the plate, there will be a "
               "potential 'E<sub>H</sub>' generated as shown. This potential is "
               "called the Hall voltage and is given by"))
    b.append(eq(EQ6))
    b.append(p("where I is in Ampere; B is in Gauss; t is in centimetres. The "
               "proportionality constant is called the Hall co-efficient and "
               "has the units of Volt – centimetres per Ampere – Gauss. "
               "Hall-effect devices produce a very low signal level of voltage "
               "that is to be amplified. Integrated Hall-effect sensor is in "
               "fact a device containing both the sensor described and a high "
               "gain integrated circuit amplifier in a single package."))

    b.append(h4("12.2.2 Advantages of Hall-Effect Transducers",
                "12.2.2 Advantages of Hall-Effect Transducers"))
    b.append(p("Hall-effect transducers when appropriately packaged are immune "
               "to dust, dirt, mud, and water. These characteristics make it "
               "superior for position sensing compared to alternative means "
               "such as optical and electromechanical sensing."))
    return "".join(b)
