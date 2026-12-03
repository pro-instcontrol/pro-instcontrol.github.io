# -*- coding: utf-8 -*-
"""FII Unit 9 — Signal Conditioning Circuits (§§9.9–9.13), bilingual EN/VI prose."""
from fii_common import h4, p, ul, eq, fig
import fiifig09 as F


CAP_PROBLEMS_EN = [
    "Polarisation phenomenon which causes the stored voltage to decay with a "
    "time constant of several seconds. In effect this is the leakage resistance "
    "of capacitor.",
    "Dielectric absorption which causes a capacitor to ‘remember’ a fraction "
    "of its previous charge.",
]
CAP_PROBLEMS_VI = [
    "Hiện tượng phân cực làm điện áp lưu trữ suy giảm với hằng số thời gian "
    "vài giây. Thực chất đây là điện trở rò rỉ của tụ.",
    "Hấp thụ điện môi làm tụ ‘nhớ’ một phần điện tích trước đó.",
]
CAP_FACTORS_EN = [
    "Aperture time (typically less than 100 ns) is the delay between the time "
    "when the voltage is applied to the gate of the switch and the actual time "
    "the switch closes.",
    "Acquisition time is the time that the capacitor takes to change from one "
    "level of holding voltage to the new value of the input voltage after the "
    "switch is closed.",
]
CAP_FACTORS_VI = [
    "Thời gian khẩu độ (thường nhỏ hơn 100 ns) là độ trễ giữa thời điểm điện áp "
    "được đặt vào cổng công tắc và thời điểm công tắc thực sự đóng.",
    "Thời gian thu thập là thời gian tụ cần để chuyển từ một mức điện áp giữ "
    "sang giá trị mới của điện áp đầu vào sau khi công tắc đã đóng.",
]
SWITCH_FEATURES_EN = [
    "The OFF resistance of the switch should be very high.",
    "It should offer minimum resistance when it is closed.",
    "ON resistance of the switch should be independent of input voltage, "
    "otherwise output signal will be non-linearly distorted.",
    "The input voltage can be positive or negative, therefore the switch "
    "should be able to conduct is both direction. Hence, it must be a "
    "bidirectional switch.",
    "The transmission gate will be ON when control signal (V<sub>C</sub>) is "
    "high.",
]
SWITCH_FEATURES_VI = [
    "Điện trở OFF của công tắc phải rất cao.",
    "Công tắc phải có điện trở nhỏ nhất khi đóng.",
    "Điện trở ON của công tắc phải không phụ thuộc điện áp đầu vào, nếu không "
    "tín hiệu đầu ra sẽ bị méo phi tuyến.",
    "Điện áp đầu vào có thể dương hoặc âm, do đó công tắc phải dẫn được theo "
    "cả hai hướng. Nghĩa là nó phải là công tắc lưỡng hướng.",
    "Cổng truyền ở trạng thái ON khi tín hiệu điều khiển (V<sub>C</sub>) ở "
    "mức cao.",
]


def body_vi():
    b = []
    b.append(h4("9.9 Mạch lấy mẫu và giữ", "9.9 Sample-and-Hold Circuit"))
    b.append(p("Mạch lấy mẫu và giữ lấy mẫu một tín hiệu đầu vào và giữ giá trị "
               "lấy mẫu cuối cùng cho đến khi tín hiệu đầu vào được lấy mẫu lại. "
               "Loại mạch này rất hữu ích để ghép nối các nguồn tín hiệu tương "
               "tự với bộ chuyển đổi tương tự sang số. Sơ đồ mạch lấy mẫu và "
               "giữ được cho trong Hình 9.14. Điện áp trên tụ C đi theo tín hiệu "
               "đầu vào trong khoảng thời gian T<sub>s</sub> khi công tắc S "
               "đóng. Tụ giữ điện tích hay tín hiệu điện áp (V<sub>IN</sub>) "
               "đạt được vào cuối khoảng T<sub>s</sub> khi công tắc S mở."))
    b.append(fig(14, F.fig_f0914()))
    b.append(p("S mở. Công tắc có thể là transistor lưỡng cực, MOSFET được "
               "điều khiển bằng điện áp tín hiệu cổng V, hoặc cổng truyền CMOS. "
               "Một trong những mạch lấy mẫu và giữ thực tế đơn giản nhất được "
               "cho trong Hình 9.15. Bộ khuếch đại đệm đầu vào (A<sub>1</sub>) "
               "có trở kháng đầu ra thấp, cho phép tụ nạp nhanh. Ngược lại, trở "
               "kháng đầu vào cao của bộ khuếch đại đầu ra (A<sub>2</sub>) duy "
               "trì điện tích trên C trong thời gian dài hơn khi công tắc S mở."))
    b.append(fig(15, F.fig_f0915()))
    b.append(p("Điện áp dương tại cổng của NMOS sẽ bật ON công tắc S. Tụ C sẽ "
               "nạp tới giá trị tức thời của điện áp đầu vào với hằng số thời "
               "gian [r<sub>0</sub> + r<sub>DS(ON)</sub>]C. Trong đó r<sub>0</sub> "
               "= điện trở đầu ra rất nhỏ của op-amp đầu vào A<sub>1</sub>, "
               "r<sub>DS(ON)</sub> = điện trở khi ON của MOSFET. Công tắc được "
               "tắt OFF khi điện áp tại cổng của NMOS được bỏ ra và tụ C bị cô "
               "lập với mọi tải qua op-amp A<sub>2</sub>. Như vậy nó sẽ giữ "
               "điện áp đã nạp vào nó. Trong mạch, nên dùng tụ có điện môi "
               "polycarbonate, polyethylene, polystyrene Mylar hoặc Teflon. Hầu "
               "hết các tụ khác ngoài những loại đã nêu có hai vấn đề chính là:"))
    b.append(ul(CAP_PROBLEMS_VI))
    b.append(p("Ngay cả khi không xảy ra phân cực và hấp thụ, dòng OFF và dòng "
               "phân cực của op-amp vẫn chảy qua C. Với dòng phân cực đầu vào "
               "lớn nhất và tụ 0,1 μF, tốc độ trôi trong thời gian giữ sẽ nhỏ "
               "hơn 10 mV/giây. Có hai yếu tố nữa ảnh hưởng đến hoạt động của "
               "mạch là:"))
    b.append(ul(CAP_FACTORS_VI))

    b.append(h4("9.10 Bộ khuếch đại logarit", "9.10 Logarithmic Amplifier"))
    b.append(p("Bộ khuếch đại này được dùng khi muốn điện áp đầu ra tỉ lệ với "
               "logarit của điện áp đầu vào. Bộ khuếch đại logarit dùng op-amp "
               "và bộ khuếch đại vi sai được cho trong Hình 9.16. Để phân tích, "
               "ta giả thiết i<sub>B1</sub> ≪ i<sub>C1</sub> và "
               "i<sub>B2</sub> ≪ i<sub>C2</sub>:"))
    b.append(fig(16, F.fig_f0916()))
    b.append(eq("V<sub>x</sub> = V<sub>BE2</sub> − V<sub>BE1</sub> = "
                "V<sub>T</sub> ln i<sub>C2</sub> − V<sub>T</sub> ln "
                "i<sub>C1</sub><br>= −V<sub>T</sub> ln(i<sub>C1</sub>/"
                "i<sub>C2</sub>)", num="9.24"))
    b.append(p("Bỏ qua V<sub>x</sub> so với điện áp tham chiếu V<sub>R</sub>, "
               "ta được"))
    b.append(eq("i<sub>C2</sub> = V<sub>R</sub>/R<sub>2</sub> và "
                "i<sub>C1</sub> = V<sub>IN</sub>/R<sub>1</sub>", num="9.25"))
    b.append(p("Lại có"))
    b.append(eq("V<sub>o</sub> = V<sub>x</sub>(R<sub>3</sub> + R<sub>4</sub>)/"
                "R<sub>3</sub>", num="9.26"))
    b.append(p("Kết hợp các phương trình (9.24), (9.25) và (9.26) ta được"))
    b.append(eq("V<sub>o</sub> = −V<sub>T</sub>((R<sub>3</sub> + R<sub>4</sub>)/"
                "R<sub>3</sub>)[ln (V<sub>IN</sub>/R<sub>1</sub>)"
                "(R<sub>2</sub>/V<sub>R</sub>)]"))
    b.append(p("trong đó i<sub>B1</sub>, i<sub>B2</sub>, i<sub>C1</sub> và "
               "i<sub>C2</sub> lần lượt là mạch phân cực và mạch collector của "
               "transistor T<sub>1</sub> và T<sub>2</sub>. V<sub>T</sub> là "
               "điện áp nhiệt tương đương."))

    b.append(h4("9.11 Bộ khuếch đại phản logarit",
                "9.11 Antilogarithmic Amplifier"))
    b.append(p("Bộ khuếch đại này được dùng khi muốn điện áp đầu ra tỉ lệ với "
               "phản logarit hay hàm mũ của điện áp đầu vào. Bộ khuếch đại phản "
               "logarit được cho trong Hình 9.17. Điện áp tham chiếu "
               "V<sub>R</sub> cho một dòng không đổi i<sub>C1</sub> chạy qua "
               "transistor T<sub>1</sub>. Tuy nhiên, i<sub>C2</sub> phụ thuộc "
               "vào điện áp đầu vào V<sub>IN</sub>. Đầu vào của op-amp thứ hai "
               "ở thế ảo. Do đó"))
    b.append(fig(17, F.fig_f0917()))
    b.append(eq("−V<sub>x</sub> = V<sub>BE1</sub> − V<sub>BE2</sub>"))
    b.append(p("Lại có"))
    b.append(eq("i<sub>C1</sub> = V<sub>R</sub>/R<sub>2</sub> và "
                "i<sub>C2</sub> = V<sub>o</sub>/R<sub>1</sub>"))
    b.append(p("Hơn nữa"))
    b.append(eq("−V<sub>x</sub> = R<sub>3</sub>V<sub>IN</sub>/(R<sub>3</sub> + "
                "R<sub>4</sub>) = V<sub>T</sub> ln(i<sub>C1</sub>/"
                "i<sub>C2</sub>)"))
    b.append(p("Sau khi rút gọn ta được"))
    b.append(eq("V<sub>o</sub> = (R<sub>1</sub>V<sub>R</sub>/R<sub>2</sub>) "
                "exp{(−V<sub>IN</sub>/V<sub>T</sub>) · R<sub>3</sub>/"
                "(R<sub>3</sub> + R<sub>4</sub>)}"))

    b.append(h4("9.12 Công tắc tương tự", "9.12 Analog Switch"))
    b.append(p("Công tắc tương tự là thiết bị điều khiển bằng điện áp, nối một "
               "tín hiệu tương tự vào mạch khi cần thiết. Các công tắc tương tự "
               "được dùng trong bộ chuyển đổi tương tự sang số, bộ chuyển đổi "
               "số sang tương tự, bộ lọc tụ chuyển mạch, ghép kênh–tách kênh và "
               "hệ thống thu thập dữ liệu."))
    b.append(p("Công tắc MOSFET bổ sung hay công tắc CMOS (kết hợp PMOS và "
               "NMOS) đáp ứng mọi đặc tính mong muốn của công tắc tương tự. Mạch "
               "này thường được gọi là cổng truyền. Cổng truyền CMOS được cho "
               "trong Hình 9.18. Điện trở ON của MOS là hàm phi tuyến của sụt áp "
               "trên transistor hiệu ứng trường (FET), tức (V<sub>IN</sub> − "
               "V<sub>o</sub>). Khi V<sub>IN</sub> tăng, điện trở của "
               "T<sub>1</sub> tăng và điện trở của T<sub>2</sub> giảm. Vì vậy "
               "điện trở ON của CMOS tuyến tính và không phụ thuộc "
               "V<sub>IN</sub>, đúng cho cả V<sub>IN</sub> dương và âm."))
    b.append(fig(18, F.fig_f0918()))
    b.append(p("Các đặc tính mong muốn của công tắc tương tự như sau:"))
    b.append(ul(SWITCH_FEATURES_VI))

    b.append(h4("9.13 Bộ ghép kênh và tách kênh tương tự",
                "9.13 Analog Multiplexer and Demultiplexer"))
    b.append(p("Bộ ghép kênh chọn một trong nhiều nguồn và truyền tín hiệu trên "
               "một đường truyền đơn. Mỗi tín hiệu tương tự chiếm một khe thời "
               "gian riêng. Ở đầu cuối của đường truyền, mỗi tín hiệu phải được "
               "tách khỏi các tín hiệu khác và đưa vào kênh đầu ra riêng. Quá "
               "trình ngược lại gọi là tách kênh."))
    b.append(fig(19, F.fig_f0919()))
    b.append(p("Bộ ghép kênh và tách kênh bốn kênh được cho trong Hình 9.20. Các "
               "tín hiệu chảy vào và chảy ra khỏi kênh qua các công tắc tương tự "
               "hay cổng truyền. Tín hiệu điều khiển được lấy từ bộ giải mã 2 "
               "đến 4 dòng, phải được đồng bộ ở đầu phát và đầu thu. Quá trình "
               "ghép kênh và tách kênh tiết kiệm chi phí đường truyền vì mọi tín "
               "hiệu từ các nguồn khác nhau đều được truyền trên một kênh duy "
               "nhất."))
    b.append(fig(20, F.fig_f0920()))
    b.append(p("Trong mạch đã thảo luận ở trên, có thể tiết kiệm nhiều cáp hơn "
               "khi số công tắc tăng. Bốn điện áp đầu vào và đầu ra khác nhau "
               "được cho trong Hình 9.21 và Hình 9.22, tương ứng."))
    b.append(fig(21, F.fig_f0921()))
    b.append(fig(22, F.fig_f0922()))
    b.append(p("Cho đầu ra của bộ tách kênh đi qua bộ lọc thông thấp, ta sẽ thu "
               "lại tín hiệu ban đầu. National Semiconductors 4016, 4066 và "
               "Motorola Corporation MC 14066 là các công tắc tương tự. Đây là "
               "các công tắc bốn kênh trên một chip. Chúng là công tắc tương tự "
               "lưỡng hướng, được chứa trong gói DIP 14 chân (Dual in Line "
               "Package). Điện trở ON của công tắc tương tự là 100 Ω đến 600 Ω. "
               "Tín hiệu đầu vào phải nằm giữa V<sub>DD</sub> và "
               "V<sub>SS</sub>, với V<sub>DD</sub> = +5 V và V<sub>SS</sub> = "
               "−5 V."))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("9.9 Sample-and-Hold Circuit", "9.9 Sample-and-Hold Circuit"))
    b.append(p("A sample-and-hold circuit samples an input signal and holds to "
               "its last sampled value till the input signal is sampled again. "
               "This type of circuit is very useful for interfacing the analog "
               "signal sources and analog-to-digital converter. A circuit "
               "schematic of a sample-and-hold circuit is shown in Fig. 9.14. "
               "The voltage across the capacitor C follows the input signal "
               "during time T<sub>s</sub> when switch S is closed. The capacitor "
               "holds the charge or the voltage signal (V<sub>IN</sub>) attained "
               "at the end of the interval T<sub>s</sub> when the switch S is "
               "open."))
    b.append(fig(14, F.fig_f0914()))
    b.append(p("S is open. The switch may be a bipolar transistor, a MOSFET "
               "controlled by V gating–signal voltage, or a CMOS transmission "
               "gate. One of the simplest practical sample-and-hold circuit is "
               "shown in Fig. 9.15. The input buffer amplifier (A<sub>1</sub>) "
               "has low output impedance that allows the capacitor to charge "
               "quickly. In contrast, the high input impedance of the output "
               "amplifier (A<sub>2</sub>) maintains the charge on C over a longer "
               "period of time when the switch S is open."))
    b.append(fig(15, F.fig_f0915()))
    b.append(p("A positive voltage at the gate of NMOS will turn ON the switch "
               "S. The capacitor C will charge to the instantaneous value of the "
               "input voltage with a time constant [r<sub>0</sub> + "
               "r<sub>DS(ON)</sub>]C. Where r<sub>0</sub> = very small output "
               "resistance of input op-amp A<sub>1</sub>, r<sub>DS(ON)</sub> = "
               "ON resistance of the MOSFET. The switch is turned OFF when the "
               "voltage at the gate of NMOS is removed and the capacitor C is "
               "isolated from any load through the op-amp A<sub>2</sub>. Thus it "
               "will hold the voltage impressed on it. It is recommended in "
               "circuits, a capacitor with polycarbonate, polyethylene, "
               "polystyrene Mylar or Teflon dielectric can be used. Most "
               "capacitors other than those mentioned above have two major "
               "problems and they are:"))
    b.append(ul(CAP_PROBLEMS_EN))
    b.append(p("Even if the polarisation and absorption do not occur, the OFF "
               "current and the bias current of the op-amp will flow through C. "
               "For maximum input bias current with a capacitor 0.1 μF, the "
               "drift rate during the hold period will be less than 10 mV/sec. "
               "There are two more factors which influence the operation of the "
               "circuit and they are:"))
    b.append(ul(CAP_FACTORS_EN))

    b.append(h4("9.10 Logarithmic Amplifier", "9.10 Logarithmic Amplifier"))
    b.append(p("This amplifier is used when it is desired to name the output "
               "voltage proportional to the logarithm of the input voltage. A "
               "logarithmic amplifier which uses an op-amp and a differential "
               "amplifier is shown in Fig. 9.16. For analyses we assume "
               "i<sub>B1</sub> ≪ i<sub>C1</sub> and i<sub>B2</sub> ≪ "
               "i<sub>C2</sub>:"))
    b.append(fig(16, F.fig_f0916()))
    b.append(eq("V<sub>x</sub> = V<sub>BE2</sub> − V<sub>BE1</sub> = "
                "V<sub>T</sub> ln i<sub>C2</sub> − V<sub>T</sub> ln "
                "i<sub>C1</sub><br>= −V<sub>T</sub> ln(i<sub>C1</sub>/"
                "i<sub>C2</sub>)", num="9.24"))
    b.append(p("Neglecting V<sub>x</sub> compared to reference voltage "
               "V<sub>R</sub>, we get"))
    b.append(eq("i<sub>C2</sub> = V<sub>R</sub>/R<sub>2</sub> and "
                "i<sub>C1</sub> = V<sub>IN</sub>/R<sub>1</sub>", num="9.25"))
    b.append(p("Again"))
    b.append(eq("V<sub>o</sub> = V<sub>x</sub>(R<sub>3</sub> + R<sub>4</sub>)/"
                "R<sub>3</sub>", num="9.26"))
    b.append(p("Combining Eqs. (9.24), (9.25) and (9.26) we get"))
    b.append(eq("V<sub>o</sub> = −V<sub>T</sub>((R<sub>3</sub> + R<sub>4</sub>)/"
                "R<sub>3</sub>)[ln (V<sub>IN</sub>/R<sub>1</sub>)"
                "(R<sub>2</sub>/V<sub>R</sub>)]"))
    b.append(p("where i<sub>B1</sub>, i<sub>B2</sub>, i<sub>C1</sub>, and "
               "i<sub>C2</sub> are the bias circuits and collector circuits of "
               "transistor T<sub>1</sub> and T<sub>2</sub>, respectively. "
               "V<sub>T</sub> is the volt equipment of temperature."))

    b.append(h4("9.11 Antilogarithmic Amplifier",
                "9.11 Antilogarithmic Amplifier"))
    b.append(p("This amplifier is used when it is desired to have output voltage "
               "proportional to the antilog or exponential of the input voltage. "
               "An antilog amplifier is shown in Fig. 9.17. The reference voltage "
               "V<sub>R</sub> will pass a constant current i<sub>C1</sub> through "
               "the transistor T<sub>1</sub>. However, i<sub>C2</sub> will depend "
               "on input voltage V<sub>IN</sub>. The input of the second op-amp "
               "is at virtual ground. Therefore"))
    b.append(fig(17, F.fig_f0917()))
    b.append(eq("−V<sub>x</sub> = V<sub>BE1</sub> − V<sub>BE2</sub>"))
    b.append(p("Again"))
    b.append(eq("i<sub>C1</sub> = V<sub>R</sub>/R<sub>2</sub> and "
                "i<sub>C2</sub> = V<sub>o</sub>/R<sub>1</sub>"))
    b.append(p("Moreover"))
    b.append(eq("−V<sub>x</sub> = R<sub>3</sub>V<sub>IN</sub>/(R<sub>3</sub> + "
                "R<sub>4</sub>) = V<sub>T</sub> ln(i<sub>C1</sub>/"
                "i<sub>C2</sub>)"))
    b.append(p("After simplification we get"))
    b.append(eq("V<sub>o</sub> = (R<sub>1</sub>V<sub>R</sub>/R<sub>2</sub>) "
                "exp{(−V<sub>IN</sub>/V<sub>T</sub>) · R<sub>3</sub>/"
                "(R<sub>3</sub> + R<sub>4</sub>)}"))

    b.append(h4("9.12 Analog Switch", "9.12 Analog Switch"))
    b.append(p("An analog switch is a voltage-controlled device that connects an "
               "analog signal to the circuit as and when desired. The analog "
               "switches are used in analog-to-digital converters, "
               "digital-to-analog converters, switched capacitor filler, "
               "multiplexing–demultiplexing, and data acquisition system."))
    b.append(p("A complementary MOSFET switch or CMOS switch (a combination of "
               "PMOS and NMOS) will satisfy all the desired features of an analog "
               "switch. This circuit is commonly known as a transmission gate. A "
               "CMOS transmission gate is shown in Fig. 9.18. ON resistance of "
               "MOS is a non-linear function of voltage drop across a "
               "field-effect transistor (FET), that is, (V<sub>IN</sub> − "
               "V<sub>o</sub>). As V<sub>IN</sub> increases, the resistance of "
               "T<sub>1</sub> increases and that of T<sub>2</sub> decreases. Thus "
               "the ON resistance of CMOS is linear and independent of "
               "V<sub>IN</sub> and is valid for both V<sub>IN</sub> positive and "
               "negative."))
    b.append(fig(18, F.fig_f0918()))
    b.append(p("The desired features of an analog switch are as follows:"))
    b.append(ul(SWITCH_FEATURES_EN))

    b.append(h4("9.13 Analog Multiplexer and Demultiplexer",
                "9.13 Analog Multiplexer and Demultiplexer"))
    b.append(p("A multiplexer selects one out of several sources and transmits "
               "the signal over a single transmission line. Each analog signal "
               "occupies its own time slot. At the end of the transmission line, "
               "each signal must be separated from others and placed in the "
               "individual output channel. The reverse process is called "
               "demultiplexing."))
    b.append(fig(19, F.fig_f0919()))
    b.append(p("A four-channel multiplexer and demultiplexer is shown in "
               "Fig. 9.20. The signals will flow in and flow out of the channel "
               "through the analog switches or transmission gates. The control "
               "signals will be obtained from a 2 to 4 line decoder which must "
               "be synchronised at the sending and receiving ends. The process "
               "of multiplexing and demultiplexing saves the cost of the channels "
               "since all the signals from different source are transmitted on a "
               "single channel."))
    b.append(fig(20, F.fig_f0920()))
    b.append(p("In the circuitry discussed above much of cables can be saved as "
               "the number of switches increases. Four different voltage input "
               "and output are shown in the Figs. 9.21 and 9.22, respectively."))
    b.append(fig(21, F.fig_f0921()))
    b.append(fig(22, F.fig_f0922()))
    b.append(p("On passing the output of the demultiplexer through a low-pass "
               "filter we will get back the original signal. National "
               "Semiconductors 4016, 4066 and Motorola Corporation MC 14066 are "
               "analog switches. These are quad switches on a single chip. They "
               "are bidirectional analog switches and are accommodated in 14-pin "
               "DIP (Dual in Line Package). ON resistance of the analog switch is "
               "100 Ω to 600 Ω. Input signals must lie between "
               "V<sub>DD</sub> and V<sub>SS</sub> where V<sub>DD</sub> = +5 V and "
               "V<sub>SS</sub> = −5 V."))
    return "".join(b)
