# -*- coding: utf-8 -*-
"""FII Unit 21A - Objective Type Questions Q1-Q20, with Figures 1-6."""
from fii_common import p, ul, fig

import fiifig21_a as F


def body_vi():
    b = []

    b.append(p("<b>Q1.</b> Phương trình đặc trưng của một hệ thống được cho bởi "
               "d<sup>2</sup>y/dt<sup>2</sup> + dy/dt + 25y = 0. Tỉ số cản của "
               "hệ thống là"))
    b.append(ul(["<b>(A)</b> 1",
                 "<b>(B)</b> 0.2",
                 "<b>(C)</b> 0.1",
                 "<b>(D)</b> 0"]))

    b.append(p("<b>Q2.</b> Hạng của ma trận A = [[1, 2, 3], [3, 1, 1], "
               "[4, 3, 4]] là"))
    b.append(ul(["<b>(A)</b> 0",
                 "<b>(B)</b> 1",
                 "<b>(C)</b> 2",
                 "<b>(D)</b> 3"]))

    b.append(p("<b>Q3.</b> Công suất đầu ra cực đại của một động cơ cảm ứng ba "
               "pha đấu tam giác là 300 kW. Nếu cuộn dây bây giờ được đấu hình "
               "sao, công suất đầu ra cực đại sẽ là"))
    b.append(ul(["<b>(A)</b> 100 kW",
                 "<b>(B)</b> 300 kW",
                 "<b>(C)</b> 100√3 kW",
                 "<b>(D)</b> 300√3 kW"]))

    b.append(p("<b>Q4.</b> Trong các thiết bị sau, thiết bị nào có thể đóng vai "
               "trò đầu dò cân bằng cho phép đo cầu xoay chiều?"))
    b.append(ul(["<b>(A)</b> Galvanometer D'Arsonval",
                 "<b>(B)</b> Galvanometer ballistic",
                 "<b>(C)</b> Galvanometer dao động",
                 "<b>(D)</b> Fluxmeter"]))

    b.append(p("<b>Q5.</b> Một hệ thống có đáp ứng xung h(t) được kích thích bởi "
               "tín hiệu u(t). Đầu ra y(t) có thể được viết là"))
    b.append(ul(["<b>(A)</b> ∫<sub>0</sub><sup>t</sup> u(t)h(t) dt",
                 "<b>(B)</b> ∫<sub>0</sub><sup>t</sup> u(t − x)h(x) dx",
                 "<b>(C)</b> ∫<sub>0</sub><sup>t</sup> u(t − x)h(t) dx",
                 "<b>(D)</b> ∫<sub>0</sub><sup>t</sup> u(t)h(t − x) dt"]))

    b.append(p("<b>Q6.</b> Khi một dòng điện có giá trị (3√2 sin 314t + 4) A chạy "
               "qua ampe kế RMS thực, số đọc của đồng hồ sẽ là"))
    b.append(ul(["<b>(A)</b> 3 A",
                 "<b>(B)</b> 3√2 A",
                 "<b>(C)</b> 5 A",
                 "<b>(D)</b> 4 A"]))

    b.append(p("<b>Q7.</b> Công suất cực đại có thể truyền tới tải R<sub>L</sub> "
               "như trong Hình 1 là"))
    b.append(ul(["<b>(A)</b> 2 W",
                 "<b>(B)</b> 5 W",
                 "<b>(C)</b> 10 W",
                 "<b>(D)</b> 100 W"]))
    b.append(fig(1, F.fig_f211()))

    b.append(p("<b>Q8.</b> Để cân bằng cầu mạch thể hiện trong Hình 2, phần tử X "
               "sẽ là"))
    b.append(ul(["<b>(A)</b> Cuộn cảm thuần túy",
                 "<b>(B)</b> Tụ điện thuần túy",
                 "<b>(C)</b> Điện trở thuần túy",
                 "<b>(D)</b> Phần tử nối tiếp R-L"]))
    b.append(fig(2, F.fig_f212()))

    b.append(p("<b>Q9.</b> Trong một nguồn dòng không lý tưởng, trở kháng tải thì"))
    b.append(ul(["<b>(A)</b> Bằng trở kháng của nguồn",
                 "<b>(B)</b> Lớn hơn nhiều so với trở kháng của nguồn",
                 "<b>(C)</b> Nhỏ hơn nhiều so với trở kháng của nguồn",
                 "<b>(D)</b> Không phụ thuộc vào trở kháng của nguồn"]))

    b.append(p("<b>Q10.</b> Máy biến dòng dùng cho đo lường và bảo vệ được xem là "
               "đạt yêu cầu nếu sai số ít nhất là"))
    b.append(ul(["<b>(A)</b> Nhỏ hơn 5%",
                 "<b>(B)</b> Nhỏ hơn 1%",
                 "<b>(C)</b> Nhỏ hơn 0.01%",
                 "<b>(D)</b> Nhỏ hơn 10%"]))

    b.append(p("<b>Q11.</b> Điện áp đầu ra tiêu chuẩn từ một máy biến điện áp "
               "(PT) trong trạm biến áp là"))
    b.append(ul(["<b>(A)</b> 220 V xoay chiều",
                 "<b>(B)</b> 220 V một chiều",
                 "<b>(C)</b> 110 V xoay chiều",
                 "<b>(D)</b> 110 V một chiều"]))

    b.append(p("<b>Q12.</b> Trong mạch thể hiện trong Hình 3, vôn kế có điện trở "
               "trong 1200 Ω sẽ đọc"))
    b.append(ul(["<b>(A)</b> 24 V",
                 "<b>(B)</b> 21.81 V",
                 "<b>(C)</b> 34.28 V",
                 "<b>(D)</b> 40 V"]))
    b.append(fig(3, F.fig_f213()))

    b.append(p("<b>Q13.</b> Hằng số thời gian tính bằng giây của mạch thể hiện "
               "trong Hình 4 là"))
    b.append(ul(["<b>(A)</b> 1",
                 "<b>(B)</b> 2",
                 "<b>(C)</b> 1/2",
                 "<b>(D)</b> 1/4"]))
    b.append(fig(4, F.fig_f214()))

    b.append(p("<b>Q14.</b> Các điện trở 100 Ω ± 6 Ω và 200 Ω ± 8 Ω được mắc "
               "nối tiếp. Độ bất định được biểu diễn theo độ lệch chuẩn. Khi đó "
               "điện trở tương đương sẽ là"))
    b.append(ul(["<b>(A)</b> 300 Ω ± 2 Ω",
                 "<b>(B)</b> 300 Ω ± 10 Ω",
                 "<b>(C)</b> 300 Ω ± 14 Ω",
                 "<b>(D)</b> 300 Ω ± 48 Ω"]))

    b.append(p("<b>Q15.</b> Cơ sở thời gian của máy hiện sóng analog được tạo "
               "ra từ"))
    b.append(ul(["<b>(A)</b> Một bộ dao động hình sin",
                 "<b>(B)</b> Một bộ phát sóng vuông",
                 "<b>(C)</b> Một bộ phát sóng răng cưa",
                 "<b>(D)</b> Một bộ dao động tinh thể"]))

    b.append(p("<b>Q16.</b> Trong các cầu đo sau đây, cầu nào được dùng để đo "
               "điện trở rất nhỏ?"))
    b.append(ul(["<b>(A)</b> Cầu Wheatstone",
                 "<b>(B)</b> Cầu kép Kelvin",
                 "<b>(C)</b> Cầu Schering",
                 "<b>(D)</b> Cầu Anderson"]))

    b.append(p("<b>Q17.</b> Tốc độ của một máy phát điện xoay chiều trong một "
               "nhà máy nhiệt điện điển hình với hệ thống 50 Hz là"))
    b.append(ul(["<b>(A)</b> 3080 rpm",
                 "<b>(B)</b> 2000 rpm",
                 "<b>(C)</b> 3000 rpm",
                 "<b>(D)</b> 2500 rpm"]))

    b.append(p("<b>Q18.</b> Điện áp mất cân bằng trong mạch cầu thể hiện trong "
               "Hình 5 là"))
    b.append(ul(["<b>(A)</b> IRx/2",
                 "<b>(B)</b> IRx",
                 "<b>(C)</b> 2IRx",
                 "<b>(D)</b> Ix"]))
    b.append(fig(5, F.fig_f215()))

    b.append(p("<b>Q19.</b> Mạch thể hiện trong Hình 6 là một"))
    b.append(ul(["<b>(A)</b> Bộ khuếch đại vi sai",
                 "<b>(B)</b> Bộ tích phân",
                 "<b>(C)</b> Bộ vi phân",
                 "<b>(D)</b> Bộ chỉnh lưu"]))
    b.append(fig(6, F.fig_f216()))

    b.append(p("<b>Q20.</b> Có thể thiết kế một bộ dao động với bộ lọc chắn "
               "(notch filter) bằng cách"))
    b.append(ul(["<b>(A)</b> Đặt nó trong hồi tiếp âm",
                 "<b>(B)</b> Đặt nó trong hồi tiếp dương",
                 "<b>(C)</b> Mắc nối tiếp nó ở đầu ra",
                 "<b>(D)</b> Nối nó ở đầu vào"]))

    return "".join(b)


def body_en():
    b = []

    b.append(p("<b>Q1.</b> The characteristic equation of a system is given by "
               "d<sup>2</sup>y/dt<sup>2</sup> + dy/dt + 25y = 0. The damping "
               "ratio of the system is"))
    b.append(ul(["<b>(A)</b> 1",
                 "<b>(B)</b> 0.2",
                 "<b>(C)</b> 0.1",
                 "<b>(D)</b> 0"]))

    b.append(p("<b>Q2.</b> The rank of the matrix A = [[1, 2, 3], [3, 1, 1], "
               "[4, 3, 4]] is"))
    b.append(ul(["<b>(A)</b> 0",
                 "<b>(B)</b> 1",
                 "<b>(C)</b> 2",
                 "<b>(D)</b> 3"]))

    b.append(p("<b>Q3.</b> The maximum power output of a three-phase delta "
               "connected induction motor is 300 kW. If the windings are now "
               "star connected, the maximum power output should be"))
    b.append(ul(["<b>(A)</b> 100 kW",
                 "<b>(B)</b> 300 kW",
                 "<b>(C)</b> 100√3 kW",
                 "<b>(D)</b> 300√3 kW"]))

    b.append(p("<b>Q4.</b> Which one of the following can act as a null detector "
               "for ac bridge measurements?"))
    b.append(ul(["<b>(A)</b> D'Arsonval galvanometer",
                 "<b>(B)</b> Ballistic galvanometer",
                 "<b>(C)</b> Vibration galvanometer",
                 "<b>(D)</b> Fluxmeter"]))

    b.append(p("<b>Q5.</b> A system with impulse response h(t) is excited by a "
               "signal u(t). The output y(t) can be written as"))
    b.append(ul(["<b>(A)</b> ∫<sub>0</sub><sup>t</sup> u(t)h(t) dt",
                 "<b>(B)</b> ∫<sub>0</sub><sup>t</sup> u(t − x)h(x) dx",
                 "<b>(C)</b> ∫<sub>0</sub><sup>t</sup> u(t − x)h(t) dx",
                 "<b>(D)</b> ∫<sub>0</sub><sup>t</sup> u(t)h(t − x) dt"]))

    b.append(p("<b>Q6.</b> When a current of (3√2 sin 314t + 4) A is passed "
               "through a true rms ammeter, the meter reading will be"))
    b.append(ul(["<b>(A)</b> 3 A",
                 "<b>(B)</b> 3√2 A",
                 "<b>(C)</b> 5 A",
                 "<b>(D)</b> 4 A"]))

    b.append(p("<b>Q7.</b> The maximum power that can be transferred to the load "
               "R<sub>L</sub> as shown in Fig. 1 is"))
    b.append(ul(["<b>(A)</b> 2 W",
                 "<b>(B)</b> 5 W",
                 "<b>(C)</b> 10 W",
                 "<b>(D)</b> 100 W"]))
    b.append(fig(1, F.fig_f211()))

    b.append(p("<b>Q8.</b> To balance the bridge shown in Fig. 2, the element X "
               "will be"))
    b.append(ul(["<b>(A)</b> Pure inductor",
                 "<b>(B)</b> Pure capacitor",
                 "<b>(C)</b> Pure resistor",
                 "<b>(D)</b> R-L series element"]))
    b.append(fig(2, F.fig_f212()))

    b.append(p("<b>Q9.</b> In a practical constant current source, load "
               "impedance is"))
    b.append(ul(["<b>(A)</b> Equal to the source impedance",
                 "<b>(B)</b> Much greater than source impedance",
                 "<b>(C)</b> Much less than source impedance",
                 "<b>(D)</b> Not dependent on the source impedance"]))

    b.append(p("<b>Q10.</b> The instrument and metering CT are qualified if the "
               "error is at least"))
    b.append(ul(["<b>(A)</b> Less than 5%",
                 "<b>(B)</b> Less than 1%",
                 "<b>(C)</b> Less than 0.01%",
                 "<b>(D)</b> Less than 10%"]))

    b.append(p("<b>Q11.</b> The standard output voltage from a PT in a "
               "substation is"))
    b.append(ul(["<b>(A)</b> 220 V ac",
                 "<b>(B)</b> 220 V dc",
                 "<b>(C)</b> 110 V ac",
                 "<b>(D)</b> 110 V dc"]))

    b.append(p("<b>Q12.</b> In the circuit shown in Fig. 3, the voltmeter with "
               "internal resistance 1200 Ω reads"))
    b.append(ul(["<b>(A)</b> 24 V",
                 "<b>(B)</b> 21.81 V",
                 "<b>(C)</b> 34.28 V",
                 "<b>(D)</b> 40 V"]))
    b.append(fig(3, F.fig_f213()))

    b.append(p("<b>Q13.</b> The time constant in seconds for the circuit shown "
               "in Fig. 4 is"))
    b.append(ul(["<b>(A)</b> 1",
                 "<b>(B)</b> 2",
                 "<b>(C)</b> 1/2",
                 "<b>(D)</b> 1/4"]))
    b.append(fig(4, F.fig_f214()))

    b.append(p("<b>Q14.</b> The resistances 100 Ω ± 6 Ω and 200 Ω ± 8 Ω are "
               "connected in series. The uncertainties are expressed in terms "
               "of standard deviation. Then the equivalent resistance would be"))
    b.append(ul(["<b>(A)</b> 300 Ω ± 2 Ω",
                 "<b>(B)</b> 300 Ω ± 10 Ω",
                 "<b>(C)</b> 300 Ω ± 14 Ω",
                 "<b>(D)</b> 300 Ω ± 48 Ω"]))

    b.append(p("<b>Q15.</b> The time base of analog oscilloscope is generated "
               "from"))
    b.append(ul(["<b>(A)</b> A sinusoidal oscillator",
                 "<b>(B)</b> A square wave generator",
                 "<b>(C)</b> A sawtooth generator",
                 "<b>(D)</b> A crystal clock generator"]))

    b.append(p("<b>Q16.</b> Which one of the following bridges is used for "
               "measurement of very low resistance?"))
    b.append(ul(["<b>(A)</b> Wheatstone bridge",
                 "<b>(B)</b> Kelvin's double bridge",
                 "<b>(C)</b> Schering bridge",
                 "<b>(D)</b> Anderson bridge"]))

    b.append(p("<b>Q17.</b> The speed of an alternator in a typical thermal "
               "power plant in 50 Hz system is"))
    b.append(ul(["<b>(A)</b> 3080 rpm",
                 "<b>(B)</b> 2000 rpm",
                 "<b>(C)</b> 3000 rpm",
                 "<b>(D)</b> 2500 rpm"]))

    b.append(p("<b>Q18.</b> The unbalance voltage in the bridge circuit shown "
               "in Fig. 5 is"))
    b.append(ul(["<b>(A)</b> IRx/2",
                 "<b>(B)</b> IRx",
                 "<b>(C)</b> 2IRx",
                 "<b>(D)</b> Ix"]))
    b.append(fig(5, F.fig_f215()))

    b.append(p("<b>Q19.</b> The circuit shown in Fig. 6 is a"))
    b.append(ul(["<b>(A)</b> Differential amplifier",
                 "<b>(B)</b> Integrator",
                 "<b>(C)</b> Differentiator",
                 "<b>(D)</b> Rectifier"]))
    b.append(fig(6, F.fig_f216()))

    b.append(p("<b>Q20.</b> One can design an oscillator with a notch filter by"))
    b.append(ul(["<b>(A)</b> Putting it in the negative feedback",
                 "<b>(B)</b> Putting it in the positive feedback",
                 "<b>(C)</b> Cascading it at the output",
                 "<b>(D)</b> Connecting at the input"]))

    return "".join(b)
