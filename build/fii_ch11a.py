# -*- coding: utf-8 -*-
"""FII Unit 11A — Ultrasonic Sensors, §§11.1–11.3, bilingual EN/VI prose."""
from fii_common import h4, p, eq, fig

import fiifig11 as F


EQ1 = "x = d × V"
EQ2 = "q = d × F"
EQ3 = "F = x × k"
EQ4 = "= d × V × k"
EQ5 = "Z<sub>G</sub> = 0"
EQ6 = "ZᴹIN = 0"
EQ7 = "L<sub>1</sub> = m/(dk)²"
EQ8 = "R<sub>1</sub> = ξ/(dk)²"
EQ9 = "C<sub>1</sub> = d²k"
EQ10 = "1/H(s) = sC + 1/(R<sub>1</sub> + sL<sub>1</sub> + (1/sC<sub>1</sub>))"
EQ11 = ("H(jω) = [ωR<sub>1</sub>C<sub>1</sub> − "
        "j(1 − ω²L<sub>1</sub>C<sub>1</sub>)] / "
        "[ω[(C + C<sub>1</sub>) − ω²L<sub>1</sub>CC<sub>1</sub>] + "
        "jω²CC<sub>1</sub>R<sub>1</sub>]")
EQ12_VI = "ω<sub>n</sub> (tần số tự nhiên nối tiếp) = 1/√(L<sub>1</sub>C<sub>1</sub>)"
EQ13_VI = ("ω<sub>p</sub> (tần số cộng hưởng song song) = "
           "√((C + C<sub>1</sub>)/(L<sub>1</sub>CC<sub>1</sub>))")
EQ12_EN = "ω<sub>n</sub> (series natural frequency) = 1/√(L<sub>1</sub>C<sub>1</sub>)"
EQ13_EN = ("ω<sub>p</sub> (parallel resonant frequency) = "
           "√((C + C<sub>1</sub>)/(L<sub>1</sub>CC<sub>1</sub>))")


def body_vi():
    b = []
    b.append(h4("11.1 Giới thiệu", "11.1 Introduction"))
    b.append(p("Hệ thống đo siêu âm gồm có bộ phát siêu âm, môi trường truyền "
               "và bộ thu siêu âm. Các cảm biến siêu âm thường được dùng là "
               "các phần tử cảm biến áp điện. Sơ đồ của bộ phát và bộ thu "
               "siêu âm được thể hiện trong Hình 11.1."))

    b.append(h4("11.2 Phân tích", "11.2 Analysis"))
    b.append(p("Như ta đã biết, hiệu ứng áp điện có thể đảo ngược nên bộ phát "
               "siêu âm dùng hiệu ứng áp điện nghịch, tức là nếu một điện áp "
               "(V) được tác dụng vào bộ phát thì tinh thể sẽ bị biến dạng "
               "tương ứng (X). Dao động của tinh thể được truyền qua môi "
               "trường từ đầu này sang đầu kia. Sự dịch chuyển của các hạt "
               "tạo ra một áp suất đi kèm, được bộ thu nhận lấy. Bộ thu dùng "
               "hiệu ứng áp điện thuận và chuyển lực (F) thành điện áp (V) "
               "tương ứng."))
    b.append(p("Đối với bộ phát, khi điện áp V được tác dụng lên tinh thể thì "
               "độ dịch chuyển x có thể viết là"))
    b.append(eq(EQ1))
    b.append(p("trong đó d (=K/k) là độ nhạy điện tích theo lực, đơn vị là "
               "Coulombs/Newton. k là độ cứng của tinh thể."))
    b.append(fig(1, F.fig_f1101()))
    b.append(p("Đối với bộ thu, điện tích ròng phát sinh có thể biểu diễn là"))
    b.append(eq(EQ2))
    b.append(p("trong đó F là lực tác dụng. Đặc tính hoạt động d trong cả hai "
               "trường hợp đều như nhau. Hơn nữa,"))
    b.append(eq(EQ3))
    b.append(eq(EQ4))

    b.append(h4("11.3 Mạch tương đương của bộ phát",
                "11.3 Equivalent Circuit of the Transmitter"))
    b.append(p("Hình 11.2 minh họa mạch tương đương của bộ phát. Trong đó "
               "Z<sub>G</sub> là trở kháng đầu ra của nguồn tín hiệu; m là "
               "khối lượng của tinh thể; ξ là hệ số giảm chấn; K là hằng số "
               "lò xo; ZᴹIN là trở kháng đầu vào của môi trường; x là vận tốc. "
               "Trong trường hợp lý tưởng,"))
    b.append(eq(EQ5))
    b.append(eq(EQ6))
    b.append(p("Tuy nhiên, mạch tương đương lý tưởng của bộ phát được thể hiện "
               "trong Hình 11.3, còn mạch tương đương với m, ξ và 1/k được "
               "phản chiếu sang phía sơ cấp được thể hiện trong Hình 11.4. "
               "Tỷ số biến áp là 1:dk. Trong Hình 11.4"))
    b.append(eq(EQ7))
    b.append(eq(EQ8))
    b.append(eq(EQ9))
    b.append(p("Trở kháng tổng là H(s). Ngoài ra,"))
    b.append(eq(EQ10))
    b.append(fig(2, F.fig_f1102()))
    b.append(fig(3, F.fig_f1103()))
    b.append(fig(4, F.fig_f1104()))
    b.append(p("Do đó,"))
    b.append(eq(EQ11))
    b.append(p("Như vậy, ta có hai tần số tự nhiên:"))
    b.append(eq(EQ12_VI))
    b.append(eq(EQ13_VI))
    b.append(p("Các đồ thị biên độ và pha của bộ phát được thể hiện lần lượt "
               "trong Hình 11.5 và Hình 11.6. Tại ω = ω<sub>n</sub>, biên độ "
               "là nhỏ nhất, còn tại ω = ω<sub>p</sub> thì biên độ là lớn "
               "nhất. Giả sử R<sub>1</sub> = 0, tại ω = ω<sub>n</sub> và "
               "ω = ω<sub>p</sub> hệ thống mang tính điện trở. Khi "
               "R<sub>1</sub> ≠ 0, đường cong trong Hình 11.5 dịch sang phía "
               "bên phải. Mạch hoạt động như một cuộn cảm giữa "
               "ω<sub>n</sub> và ω<sub>p</sub>."))
    b.append(fig(5, F.fig_f1105()))
    b.append(fig(6, F.fig_f1106()))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("11.1 Introduction", "11.1 Introduction"))
    b.append(p("The ultrasonic measurement system consists of an ultrasonic "
               "transmitter, the transmission medium, and an ultrasonic "
               "receiver. The commonly used ultrasonic sensors are the "
               "piezoelectric sensing elements. A schematic of ultrasonic "
               "transmitter and receiver is shown in Fig. 11.1."))

    b.append(h4("11.2 Analysis", "11.2 Analysis"))
    b.append(p("As we know piezoelectric effect is reversible, the ultrasonic "
               "transmitter uses the inverse piezoelectric effect, that is, if "
               "a voltage (V) is applied to the transmitter the crystal will "
               "undergo a corresponding deformation (X). The vibration of the "
               "crystal is transmitted through the medium from one end to the "
               "other. The particle displacement sets up an accompanying "
               "pressure which is picked up by the receiver. The receiver uses "
               "the direct piezoelectric effect and converts the force (F) "
               "into the corresponding voltage (V)."))
    b.append(p("For transmitter, when the voltage V is applied to the crystal "
               "the displacement x can be written as"))
    b.append(eq(EQ1))
    b.append(p("where d (=K/k) is the charge sensitivity to force and its unit "
               "is Coulombs/Newton. k is the stiffness of the crystal."))
    b.append(fig(1, F.fig_f1101()))
    b.append(p("For receiver, the net charge developed can be expressed as"))
    b.append(eq(EQ2))
    b.append(p("where F is the applied force. The performance characteristics "
               "d for both the cases are the same. Moreover,"))
    b.append(eq(EQ3))
    b.append(eq(EQ4))

    b.append(h4("11.3 Equivalent Circuit of the Transmitter",
                "11.3 Equivalent Circuit of the Transmitter"))
    b.append(p("Figure 11.2 illustrates the equivalent circuit of a "
               "transmitter. In this Z<sub>G</sub> is the output impedance of "
               "the signal growth; m is the mass of the crystal; ξ is the "
               "damping coefficient; K is the spring constant; ZᴹIN is the "
               "input impedance of the medium; x is the velocity. Ideally,"))
    b.append(eq(EQ5))
    b.append(eq(EQ6))
    b.append(p("However, the ideal equivalent circuit of transmitter is shown "
               "in Fig. 11.3 and its equivalent circuit with m, ξ, and 1/k "
               "reflected on the primary side is shown in Fig. 11.4. The "
               "transformer ratio is 1:dk. In Fig. 11.4"))
    b.append(eq(EQ7))
    b.append(eq(EQ8))
    b.append(eq(EQ9))
    b.append(p("The overall impedance is H(s). Also"))
    b.append(eq(EQ10))
    b.append(fig(2, F.fig_f1102()))
    b.append(fig(3, F.fig_f1103()))
    b.append(fig(4, F.fig_f1104()))
    b.append(p("Therefore,"))
    b.append(eq(EQ11))
    b.append(p("Thus, we have two natural frequencies:"))
    b.append(eq(EQ12_EN))
    b.append(eq(EQ13_EN))
    b.append(p("The magnitude and phase plots of the transmitter are shown in "
               "Figs. 11.5 and 11.6, respectively. At ω = ω<sub>n</sub>, the "
               "magnitude is minimum, whereas at ω = ω<sub>p</sub> it is "
               "maximum. Assuming R<sub>1</sub> = 0, at ω = ω<sub>n</sub> and "
               "ω = ω<sub>p</sub> the system is resistive. When "
               "R<sub>1</sub> ≠ 0, the curve in Fig. 11.5 shifts towards the "
               "right-hand side. The circuit behaves as an inductor between "
               "ω<sub>n</sub> and ω<sub>p</sub>."))
    b.append(fig(5, F.fig_f1105()))
    b.append(fig(6, F.fig_f1106()))
    return "".join(b)
