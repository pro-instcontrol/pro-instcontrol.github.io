# -*- coding: utf-8 -*-
"""FII Unit 9A — Signal Conditioning Circuits, §9.1–9.2.4, bilingual EN/VI prose."""
from fii_common import h4, p, ul, eq, fig

import fiifig09 as F


CATS_EN = [
    "1. Low pass (LP).",
    "2. Band pass (BP).",
    "3. High pass (HP).",
    "4. Band reject (BR).",
    "5. Low-pass notch (LPN).",
    "6. High-pass notch (HPN).",
    "7. All pass (AP).",
]
CATS_VI = [
    "1. Lọc thông thấp (LP).",
    "2. Lọc thông dải (BP).",
    "3. Lọc thông cao (HP).",
    "4. Lọc chắn dải (BR).",
    "5. Notch thông thấp (LPN).",
    "6. Notch thông cao (HPN).",
    "7. Lọc toàn thông (AP).",
]
CLASS_EN = [
    "1. Positive feedback topology.",
    "2. Negative feedback topology.",
    "3. Enhanced negative feedback topology.",
]
CLASS_VI = [
    "1. Cấu trúc phản hồi dương.",
    "2. Cấu trúc phản hồi âm.",
    "3. Cấu trúc phản hồi âm tăng cường.",
]
PF_FEAT_EN = [
    "1. Zeros of the transfer functions are the zeros of the feedforward RC "
    "network, which can be complex.",
    "2. The poles of the transfer function are determined by the poles of the "
    "RC network, the zeros of the feedback transfer function, and the factor k.",
]
PF_FEAT_VI = [
    "1. Các nghiệm không của hàm truyền chính là các nghiệm không của mạng RC "
    "tiến tiếp, và có thể là số phức.",
    "2. Các cực của hàm truyền được xác định bởi các cực của mạng RC, các "
    "nghiệm không của hàm truyền phản hồi và hệ số k.",
]
NF_FEAT_EN = [
    "1. The zeros of the feedback network determine the poles of the transfer function.",
    "2. The zeros of the feedforward network determine the zeros of the transfer function.",
    "3. The poles and zeros can be complex; however, for a stable network the "
    "poles should lie on the left-hand side of the s-plane.",
    "4. The poles of the RC network do not contribute to the transfer function "
    "(assuming the op-amp is ideal).",
]
NF_FEAT_VI = [
    "1. Các nghiệm không của mạng phản hồi xác định các cực của hàm truyền.",
    "2. Các nghiệm không của mạng tiến tiếp xác định các nghiệm không của hàm truyền.",
    "3. Các cực và nghiệm không có thể là số phức; tuy nhiên, với một mạng ổn "
    "định thì các cực phải nằm ở phía trái của mặt phẳng s.",
    "4. Các cực của mạng RC không đóng góp vào hàm truyền (giả thiết op-amp là lý tưởng).",
]
DESIGN_EN = [
    "1. Equal R–equal C design.",
    "2. Unity gain amplifier design.",
    "3. Saraga design.",
]
DESIGN_VI = [
    "1. Thiết kế R bằng C bằng.",
    "2. Thiết kế khuếch đại có hệ số lợi bằng 1.",
    "3. Thiết kế Saraga.",
]
EQUALRC_EN = [
    "1. In this type all the resistors and capacitors are made of equal value.",
    "2. Its major drawback is that the passive sensitivities are very high.",
]
EQUALRC_VI = [
    "1. Trong kiểu này, tất cả các điện trở và tụ điện đều có cùng giá trị.",
    "2. Nhược điểm chính là độ nhạy thụ động rất cao.",
]
UG_EN = [
    "1. In this case the gain of the amplifier is chosen as 1.",
    "2. It is found that in this case the sensitivities are quite low and some "
    "of the sensitivities are even 0.",
    "3. The main disadvantage is that the capacitor spread for this type of "
    "design is very high.",
]
UG_VI = [
    "1. Trong trường hợp này, hệ số lợi của bộ khuếch đại được chọn bằng 1.",
    "2. Người ta thấy rằng độ nhạy trong trường hợp này khá thấp và một số độ "
    "nhạy thậm chí bằng 0.",
    "3. Nhược điểm chính là độ phân tán điện dung của kiểu thiết kế này rất lớn.",
]

# ---- displayed equations (identical in both language bodies) ----------------
EQ91 = ("T(s) = K(s<sup>2</sup> + (ω<sub>z</sub>/Q<sub>z</sub>)s + "
        "ω<sub>z</sub><sup>2</sup>) / "
        "(s<sup>2</sup> + (ω<sub>p</sub>/Q<sub>p</sub>)s + ω<sub>p</sub><sup>2</sup>)")
EQ92 = "T(s) = (ms<sup>2</sup> + cs + d) / (s<sup>2</sup> + as + b)"
EQ93 = "T(s) = d / (s<sup>2</sup> + as + b)"
EQ94 = "T(s) = ms<sup>2</sup> / (s<sup>2</sup> + as + b)"
EQ95 = "T(s) = cs / (s<sup>2</sup> + as + b)"
EQ96 = "T(s) = (s<sup>2</sup> + d) / (s<sup>2</sup> + as + b)"
EQ97 = "T(s) = K(s<sup>2</sup> − as + b) / (s<sup>2</sup> + as + b)"
EQ98 = "T<sub>FF</sub>(s) = V<sub>3</sub>(s)/V<sub>1</sub>(s) |<sub>V2(s)=0</sub>"
EQ99 = "T<sub>FB</sub>(s) = V<sub>3</sub>(s)/V<sub>2</sub>(s) |<sub>V1(s)=0</sub>"
EQPF_V3 = ("V<sub>3</sub>(s) = V<sup>+</sup>(s) = T<sub>FF</sub>(s)V<sub>IN</sub>(s) "
           "+ T<sub>FB</sub>(s)V<sub>o</sub>(s)")
EQPF_VM = ("V<sup>−</sup>(s) = r<sub>1</sub>V<sub>o</sub>(s)/(r<sub>1</sub> + r<sub>2</sub>) "
           "= V<sub>o</sub>(s)/k")
EQPF_K = "k = 1 + r<sub>2</sub>/r<sub>1</sub>"
EQPF_VO = "V<sub>o</sub>(s) = A[V<sup>+</sup>(s) − V<sup>−</sup>(s)]"
EQ910 = ("T(s) = V<sub>o</sub>(s)/V<sub>IN</sub>(s) = "
         "kT<sub>FF</sub>(s)/(1 − kT<sub>FB</sub>(s) + (k/A))")
EQPF_A = "A → ∞"
EQ911 = "T(s) = kT<sub>FF</sub>(s)/(1 − kT<sub>FB</sub>(s))"
EQ912 = ("T<sub>FF</sub>(s) = N<sub>FF</sub>(s)/D<sub>FF</sub>(s) and "
         "T<sub>FB</sub>(s) = N<sub>FB</sub>(s)/D<sub>FB</sub>(s)")
EQPF_D = "D(s) = D<sub>FF</sub>(s) = D<sub>FB</sub>(s)"
EQ913 = "T(s) = kN<sub>FF</sub>(s)/(D(s) − kN<sub>FB</sub>(s))"
EQ914 = ("V<sub>3</sub>(s) = V<sup>−</sup>(s) = T<sub>FF</sub>(s)V<sub>IN</sub>(s) "
         "+ T<sub>FB</sub>(s)V<sub>o</sub>(s)")
EQ915 = "V<sub>o</sub>(s) = A[V<sup>+</sup>(s) − V<sup>−</sup>(s)] = −AV<sup>−</sup>(s)"
EQNF_1 = ("T(s) = V<sub>o</sub>(s)/V<sub>IN</sub>(s) = "
          "−T<sub>FF</sub>(s)/(T<sub>FB</sub>(s) + (1/A))")
EQNF_2 = "T(s) = −T<sub>FF</sub>(s)/T<sub>FB</sub>(s)"
EQNF_3 = ("T<sub>FF</sub>(s) = N<sub>FF</sub>(s)/D(s) and "
          "T<sub>FB</sub>(s) = N<sub>FB</sub>(s)/D(s)")
EQNF_4 = "T(s) = −N<sub>FF</sub>(s)/N<sub>FB</sub>(s)"
EQEN_1 = "V<sub>o</sub>(s)/k = V<sub>IN</sub>(s)T<sub>FF</sub>(s) + V<sub>o</sub>(s)T<sub>FB</sub>(s)"
EQEN_2 = "V<sub>o</sub>(s)/V<sub>IN</sub>(s) = −T<sub>FF</sub>(s)/(T<sub>FB</sub>(s) − (1/k))"
EQEN_3 = "V<sub>o</sub>(s)/V<sub>IN</sub>(s) = kN<sub>FF</sub>(s)/(D − kN<sub>FB</sub>(s))"
EQEN_4 = "k = 1 + (r<sub>2</sub>/r<sub>1</sub>)"


def body_vi():
    b = []
    b.append(h4("9.1 Bộ lọc chủ động", "9.1 Active Filters"))
    b.append(p("Bộ lọc chủ động chỉ gồm các khuếch đại thuật toán, điện trở và "
               "tụ điện. Các nghiệm phức được tạo ra bằng cách dùng phản hồi "
               "thay cho cuộn cảm. Nhiều ứng dụng điều hòa tín hiệu cần bộ lọc "
               "có bậc lớn hơn hai. Một cách chế tạo bộ lọc bậc cao là ghép "
               "nối tiếp các bộ lọc bậc hai. Nếu bậc của bộ lọc là lẻ thì cần "
               "thêm một tầng bậc nhất. Mọi hệ thống điều hòa tín hiệu hiện đại "
               "đều gồm nhiều loại bộ lọc liên tục theo thời gian mà nhà thiết "
               "kế phải hiện thực bằng một công nghệ phù hợp."))
    b.append(p("Nhà thiết kế có thể hiện thực bằng kỹ thuật RC (điện trở–tụ "
               "điện) chủ động, MOSFET-C (MOSFET–transistor hiệu ứng trường "
               "bán dẫn oxit kim loại), tụ điện chuyển mạch hoặc dòng điện "
               "chuyển mạch. Phương pháp thiết kế bộ lọc MOSFET-C giống nhất "
               "với thiết kế bộ lọc RC chủ động. Nó dùng toàn bộ tụ điện, "
               "transistor và khuếch đại thuật toán (op-amp) bằng công nghệ "
               "bán dẫn oxit kim loại (MOS). Điểm khác biệt duy nhất là nó "
               "thay các điện trở trong mạch RC chủ động bằng một MOSFET được "
               "phân cực ở vùng tam giác (triode)."))
    b.append(p("Thông thường các bộ lọc phải chia sẻ mạch tích hợp với các hệ "
               "thống chuyển mạch hoặc hệ thống số khác, nên đường nối đất có "
               "khả năng chứa các xung quá độ chuyển mạch và nhìn chung là "
               "nhiễu. Đo tín hiệu tương tự so với đất sẽ cho tỉ số tín hiệu "
               "trên nhiễu thấp và khả năng triệt nhiễu nguồn nuôi kém. Có thể "
               "khắc phục vấn đề này bằng cách dùng op-amp ở dạng vi sai toàn "
               "phần và cân bằng. Hơn nữa, bộ lọc này có thể chỉnh điện tử được."))
    b.append(p("Giữa những năm 1980 người ta cần một bộ lọc đơn khối có diện "
               "tích silic giảm. Một giải pháp thực tế là bộ lọc tụ điện "
               "chuyển mạch (SC). Trong kỹ thuật này, một điện trở được thay "
               "bằng một tụ điện và bốn công tắc cần các xung đồng hồ không "
               "chồng chéo. Các bộ lọc SC được đặc trưng bằng phương trình "
               "sai phân, trái với phương trình vi phân của bộ lọc liên tục "
               "theo thời gian. Bộ lọc SC làm việc trong miền thời gian rời "
               "rạc, vì vậy mạch được phân tích bằng biến đổi z, còn bộ lọc "
               "liên tục dùng biến đổi Laplace. Mạch SC trở nên phổ biến nhờ "
               "hai lý do chính: (a) diện tích silic giảm; (b) hằng số thời "
               "gian của bộ tích phân có thể điều khiển chính xác chỉ bằng "
               "tỉ số các tụ điện."))
    b.append(p("Mạch dòng điện chuyển mạch (SI) tương tự mạch tụ điện chuyển "
               "mạch, chỉ khác là chúng xử lý dòng điện thay vì điện áp. Vì "
               "kỹ thuật SI có ưu điểm là khả năng làm việc ở tần số cao và "
               "dải động rộng ngay cả khi điện áp nguồn nuôi thấp, nó được "
               "dùng để chế tạo bộ lọc tương tự. Mạch SI không dùng op-amp, do "
               "đó đáp ứng tần số cao của nó không bị giới hạn bởi tích độ "
               "lợi–băng thông của op-amp. Hơn nữa, bộ lọc SI có thể chế tạo "
               "bằng công nghệ số tiêu chuẩn, nên phù hợp cho thiết kế mạch "
               "tín hiệu hỗn hợp. Tuy nhiên, trong chương này tập trung vào "
               "thiết kế bộ lọc RC chủ động bậc hai."))
    b.append(p("Bộ lọc là mạng chọn lọc tần số và được phân loại thành:"))
    b.append(ul(CATS_VI))
    b.append(p("Hàm lọc vi phương tổng quát được biểu diễn bằng:"))
    b.append(eq(EQ91, num="9.1"))
    b.append(p("trong đó ω<sub>z</sub> là tần số nghiệm không; Q<sub>z</sub> là "
               "độ chọn lọc nghiệm không; ω<sub>p</sub> là tần số cực; "
               "Q<sub>p</sub> là độ chọn lọc cực; K là hằng số khuếch đại."))
    b.append(p("Hàm lọc vi phương tổng quát cũng có thể viết (với K = 1) là:"))
    b.append(eq(EQ92, num="9.2"))
    b.append(p("Hàm lọc thông thấp bậc hai được cho bởi hàm truyền sau:"))
    b.append(eq(EQ93, num="9.3"))
    b.append(p("Hàm lọc thông cao bậc hai được cho bởi:"))
    b.append(eq(EQ94, num="9.4"))
    b.append(p("Hàm lọc thông dải bậc hai được cho bởi hàm truyền sau:"))
    b.append(eq(EQ95, num="9.5"))
    b.append(p("Hàm lọc chắn dải bậc hai được cho bởi hàm truyền sau:"))
    b.append(eq(EQ96, num="9.6"))
    b.append(p("Nếu b = d, gọi là chắn dải. Nếu b < d, gọi là notch thông "
               "thấp. Nếu b > d, gọi là notch thông cao."))
    b.append(p("Bộ lọc toàn thông bậc hai hay bộ cân bằng trễ được cho bởi:"))
    b.append(eq(EQ97, num="9.7"))

    b.append(h4("9.2 Bộ lọc một khuếch đại", "9.2 Single Amplifier Filter"))
    b.append(p("Bộ lọc một khuếch đại được phân thành ba nhóm chính:"))
    b.append(ul(CLASS_VI))

    b.append(h4("9.2.1 Cấu trúc phản hồi dương",
                "9.2.1 Positive Feedback Topology"))
    b.append(p("Trong trường hợp này, mạng RC được đặt trong đường phản hồi "
               "dương của op-amp. Tuy nhiên, cũng có phản hồi âm để giữ cho "
               "bộ lọc ổn định. Bộ lọc một khuếch đại chế tạo theo cấu trúc "
               "phản hồi dương được cho trong Hình 9.1."))
    b.append(p("Hàm truyền của mạng có thể được biểu diễn thông qua hàm "
               "truyền tiến tiếp và hàm truyền phản hồi của mạch RC thụ động."))
    b.append(p("Hàm truyền tiến tiếp được cho bởi:"))
    b.append(eq(EQ98, num="9.8"))
    b.append(p("Hàm truyền phản hồi được cho bởi:"))
    b.append(eq(EQ99, num="9.9"))
    b.append(p("Từ mạch ta thấy:"))
    b.append(eq(EQPF_V3))
    b.append(eq(EQPF_VM))
    b.append(p("trong đó"))
    b.append(eq(EQPF_K))
    b.append(eq(EQPF_VO))
    b.append(p("Do đó:"))
    b.append(eq(EQ910, num="9.10"))
    b.append(p("Với op-amp lý tưởng, A → ∞. Vì vậy, phương trình (9.10) trở thành:"))
    b.append(eq(EQPF_A))
    b.append(eq(EQ911, num="9.11"))
    b.append(p("Mặt khác:"))
    b.append(eq(EQ912, num="9.12"))
    b.append(p("1. N<sub>FF</sub>(s) và N<sub>FB</sub>(s) là các nghiệm không "
               "của mạng RC quan sát từ các cổng khác nhau."))
    b.append(p("2. Mẫu số D<sub>FF</sub>(s) và D<sub>FB</sub>(s) thu được từ "
               "định thức nút của mạng RC, do đó ta có thể viết:"))
    b.append(eq(EQPF_D))
    b.append(p("Thay các biểu thức đó vào phương trình (9.12) cho:"))
    b.append(eq(EQ913, num="9.13"))
    b.append(p("Các đặc điểm nổi bật của cấu trúc phản hồi dương là:"))
    b.append(ul(PF_FEAT_VI))
    b.append(fig(1, F.fig_f0901()))

    b.append(h4("9.2.2 Cấu trúc phản hồi âm",
                "9.2.2 Negative Feedback Topology"))
    b.append(p("Cấu trúc phản hồi âm được cho trong Hình 9.2. Mạng RC nằm "
               "trong đường phản hồi âm của op-amp, do đó có tên gọi như vậy. "
               "Như trước, hàm truyền của mạng có thể biểu diễn thông qua các "
               "hàm truyền tiến tiếp và phản hồi của mạch thụ động."))
    b.append(p("Vì vậy, ta có thể viết:"))
    b.append(eq(EQ914, num="9.14"))
    b.append(eq(EQ915, num="9.15"))
    b.append(p("Khử V<sup>−</sup>(s) từ các phương trình (9.14) và (9.15) ta được:"))
    b.append(eq(EQNF_1))
    b.append(p("Với op-amp lý tưởng A → ∞. Do đó:"))
    b.append(eq(EQNF_2))
    b.append(p("Như trước, ta có thể viết:"))
    b.append(eq(EQNF_3))
    b.append(p("Vì thế:"))
    b.append(eq(EQNF_4))
    b.append(p("Các đặc điểm nổi bật của cấu trúc phản hồi âm là:"))
    b.append(ul(NF_FEAT_VI))
    b.append(fig(2, F.fig_f0902()))

    b.append(h4("9.2.3 Cấu trúc phản hồi âm tăng cường",
                "9.2.3 Enhanced Negative Feedback Topology"))
    b.append(p("Cấu trúc phản hồi âm tăng cường được cho trong Hình 9.3. Nó "
               "tương tự cấu trúc phản hồi âm, chỉ khác là còn có thêm phản "
               "hồi dương. Cấu trúc phản hồi âm vốn đã ổn định; tuy nhiên, "
               "mạch sẽ có những đặc tính thú vị khi có thêm phản hồi dương."))
    b.append(p("Từ phân tích mạch ta được:"))
    b.append(eq(EQEN_1))
    b.append(p("hay:"))
    b.append(eq(EQEN_2))
    b.append(p("hay:"))
    b.append(eq(EQEN_3))
    b.append(p("trong đó"))
    b.append(eq(EQEN_4))
    b.append(fig(3, F.fig_f0903()))

    b.append(h4("9.2.4 Phương trình thiết kế", "9.2.4 Design Equations"))
    b.append(p("Trong các cấu trúc bộ lọc một khuếch đại phản hồi dương, bộ "
               "lọc Sallen-and-Key là loại phổ biến. Với bộ lọc Sallen-and-Key, "
               "ta thường có ba lựa chọn được dùng rộng rãi:"))
    b.append(ul(DESIGN_VI))
    b.append(h4("9.2.4.1 Thiết kế R bằng và C bằng",
                "9.2.4.1 Equal R and Equal C Design"))
    b.append(ul(EQUALRC_VI))
    b.append(h4("9.2.4.2 Thiết kế khuếch đại hệ số lợi bằng 1",
                "9.2.4.2 Unity Gain Amplifier Design"))
    b.append(ul(UG_VI))
    b.append(h4("9.2.4.3 Thiết kế Saraga", "9.2.4.3 Saraga Design"))
    b.append(p("Với thiết kế Saraga, k được gán giá trị cố định 4/3. Nhờ đó đạt "
               "được sự thỏa hiệp tốt giữa độ nhạy và độ phân tán phần tử."))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("9.1 Active Filters", "9.1 Active Filters"))
    b.append(p("Active filters consist of only operational amplifiers, "
               "resistors, and capacitors. Complex roots are achieved by the "
               "use of feedback dispensing of inductors. Many signal "
               "conditioning applications require filters of order greater "
               "than two. One of the ways to realise high-order filter is to "
               "cascade second-order filters. If the order of the filter is "
               "odd, a first-order section will be necessary. All modern "
               "signal conditioning system include various types of "
               "continuous time filters that the designer has to realise in "
               "an appropriate technology."))
    b.append(p("The designer can implement it in active resistor–capacitor "
               "(RC), MOSFET-C (MOSFET–metal-oxide-semiconductor field-effect "
               "transistor), switched capacitor, or switched current "
               "techniques. Design method of MOSFET-C filter resembles most "
               "closely the design of active RC filters. It uses all "
               "metal-oxide-semiconductor (MOS) capacitors, transistors, and "
               "operational amplifiers (op-amps). The only difference is that "
               "it replaces the resistors used in active RC circuit by a "
               "MOSFET biased in the triode region."))
    b.append(p("Usually the filters have to share an integrated circuit with "
               "other switched or digital system so that the ground lines are "
               "likely to contain switching transients and generally are "
               "noisy. Measuring the analog signals relative to the ground "
               "will give poor signal-to-noise ratio and low power supply "
               "noise rejection. This problem can be remedied by using op-amp "
               "in fully differential and balanced form. Moreover, this "
               "filter is electronically tunable."))
    b.append(p("In the mid-1980s a monolithic filter with reduced silicon area "
               "was needed. A practical alternative is the switched capacitor "
               "(SC) filter. In this technique, a resistor is replaced by a "
               "capacitor and four switches that need non-overlapping clocks. "
               "The SC filters are characterised by difference equations in "
               "contrast to differential equations for continuous time "
               "filters. SC filter works in discrete time domain, therefore "
               "the circuit will be analysed using z-transform whereas Laplace "
               "transform will be used for continuous time filter. SC circuits "
               "became popular because of the two main reasons: (a) It has "
               "reduced silicon area. (b) The time constant of the integrator "
               "can be precisely controlled by the capacitor ratios only."))
    b.append(p("The switched current (SI) circuits are similar to switched "
               "capacitor circuits except that they process current instead "
               "of voltage. As the SI technique offers advantages such as "
               "capability of operating in high frequency and wide dynamic "
               "range also with low power supply voltage, it finds "
               "applications in implementing analog filter. The SI circuit "
               "does not use op-amp and, therefore, its high frequency "
               "response is not limited by the gain bandwidth product of the "
               "op-amp. Moreover, SI filter can be implemented in standard "
               "digital technology, therefore making it suitable for mixed "
               "signal circuit design. However, in this chapter we concentrate "
               "on design of second-order active RC filter."))
    b.append(p("The filters are frequency-selective networks and they are "
               "categorised as:"))
    b.append(ul(CATS_EN))
    b.append(p("A general biquadratic filter function is expressed by"))
    b.append(eq(EQ91, num="9.1"))
    b.append(p("where ω<sub>z</sub> is the zero frequency; Q<sub>z</sub> is the "
               "zero selectivity; ω<sub>p</sub> is the pole frequency; "
               "Q<sub>p</sub> is the pole selectivity; K is the gain constant."))
    b.append(p("General biquadratic filter function can also be written (with "
               "K = 1) as"))
    b.append(eq(EQ92, num="9.2"))
    b.append(p("A second-order low-pass filter function is given by the "
               "following transfer function:"))
    b.append(eq(EQ93, num="9.3"))
    b.append(p("A second-order high-pass filter function is given by"))
    b.append(eq(EQ94, num="9.4"))
    b.append(p("A second-order band-pass filter function is given by the "
               "following transfer function:"))
    b.append(eq(EQ95, num="9.5"))
    b.append(p("A second-order band-reject filter function is given by the "
               "following transfer function:"))
    b.append(eq(EQ96, num="9.6"))
    b.append(p("If b = d, it is called band reject. If b < d, it is called "
               "low-pass notch. If b > d, it is called high-pass notch."))
    b.append(p("A second-order all pass filter or delay equaliser is given by"))
    b.append(eq(EQ97, num="9.7"))

    b.append(h4("9.2 Single Amplifier Filter", "9.2 Single Amplifier Filter"))
    b.append(p("Single amplifier filter can be classified into three major "
               "categories:"))
    b.append(ul(CLASS_EN))

    b.append(h4("9.2.1 Positive Feedback Topology",
                "9.2.1 Positive Feedback Topology"))
    b.append(p("In this case the RC network is placed in the positive feedback "
               "path of the op-amp. However, a negative feedback is also given "
               "to keep the filter stable. A single amplifier filter developed "
               "on positive feedback topology is shown in Fig. 9.1."))
    b.append(p("The transfer function of the network can be expressed in terms "
               "of feedforward and feedback transfer function of the passive "
               "RC network."))
    b.append(p("Feedforward transfer function is given by"))
    b.append(eq(EQ98, num="9.8"))
    b.append(p("Feedback transfer function is given by"))
    b.append(eq(EQ99, num="9.9"))
    b.append(p("From the circuit we see that"))
    b.append(eq(EQPF_V3))
    b.append(eq(EQPF_VM))
    b.append(p("where"))
    b.append(eq(EQPF_K))
    b.append(eq(EQPF_VO))
    b.append(p("Therefore"))
    b.append(eq(EQ910, num="9.10"))
    b.append(p("For an ideal op-amp A → ∞. Therefore, Eq. (9.10) reduces to"))
    b.append(eq(EQPF_A))
    b.append(eq(EQ911, num="9.11"))
    b.append(p("Now,"))
    b.append(eq(EQ912, num="9.12"))
    b.append(p("1. N<sub>FF</sub>(s) and N<sub>FB</sub>(s) are the zeros of the "
               "RC network observed from different ports."))
    b.append(p("2. Denominators D<sub>FF</sub>(s) and D<sub>FB</sub>(s) are "
               "obtained from the nodal determinants of the RC network and "
               "thus we can write"))
    b.append(eq(EQPF_D))
    b.append(p("Substituting these in Eq. (9.12) yields"))
    b.append(eq(EQ913, num="9.13"))
    b.append(p("The salient features of positive feedback topology are as "
               "follows:"))
    b.append(ul(PF_FEAT_EN))
    b.append(fig(1, F.fig_f0901()))

    b.append(h4("9.2.2 Negative Feedback Topology",
                "9.2.2 Negative Feedback Topology"))
    b.append(p("The negative feedback topology is shown in Fig. 9.2. The RC "
               "network is in the negative feedback path of the op-amp and "
               "hence the name. As before, the transfer function of the "
               "network can be expressed in terms of feedforward and feedback "
               "transfer functions of the passive network."))
    b.append(p("Thus, we can write"))
    b.append(eq(EQ914, num="9.14"))
    b.append(eq(EQ915, num="9.15"))
    b.append(p("Eliminating V<sup>−</sup>(s) from Eqs. (9.14) and (9.15) we get"))
    b.append(eq(EQNF_1))
    b.append(p("As for ideal op-amp A → ∞. Therefore"))
    b.append(eq(EQNF_2))
    b.append(p("As before we can write"))
    b.append(eq(EQNF_3))
    b.append(p("Hence"))
    b.append(eq(EQNF_4))
    b.append(p("The salient features of negative feedback topology are as "
               "follows:"))
    b.append(ul(NF_FEAT_EN))
    b.append(fig(2, F.fig_f0902()))

    b.append(h4("9.2.3 Enhanced Negative Feedback Topology",
                "9.2.3 Enhanced Negative Feedback Topology"))
    b.append(p("An enhanced negative feedback topology is shown in Fig. 9.3. "
               "This is similar to the negative feedback topology with the "
               "only difference that there also exists a positive feedback. "
               "The negative feedback topology is inherently stable; however, "
               "the circuit will have some interesting features once it has a "
               "positive feedback."))
    b.append(p("From circuit analysis we get"))
    b.append(eq(EQEN_1))
    b.append(p("or"))
    b.append(eq(EQEN_2))
    b.append(p("or"))
    b.append(eq(EQEN_3))
    b.append(p("where"))
    b.append(eq(EQEN_4))
    b.append(fig(3, F.fig_f0903()))

    b.append(h4("9.2.4 Design Equations", "9.2.4 Design Equations"))
    b.append(p("Among positive feedback single amplifier filter topologies, "
               "the Sallen-and-Key filter is popular. For the Sallen-and-Key "
               "filters we generally have three widely used choices, which "
               "are as follows:"))
    b.append(ul(DESIGN_EN))
    b.append(h4("9.2.4.1 Equal R and Equal C Design",
                "9.2.4.1 Equal R and Equal C Design"))
    b.append(ul(EQUALRC_EN))
    b.append(h4("9.2.4.2 Unity Gain Amplifier Design",
                "9.2.4.2 Unity Gain Amplifier Design"))
    b.append(ul(UG_EN))
    b.append(h4("9.2.4.3 Saraga Design", "9.2.4.3 Saraga Design"))
    b.append(p("For Saraga design, k is assigned a fixed value of 4/3. In "
               "doing so, a good compromise between sensitivity and element "
               "spread can be achieved."))
    return "".join(b)
