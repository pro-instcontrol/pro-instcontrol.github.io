# -*- coding: utf-8 -*-
"""FII Unit 20A - Solutions to Problems, Chapters 2-3."""
from fii_common import h4, p, eq, fig

import fiifig20 as F


def body_vi():
    b = []
    b.append(h4("Chương 2", "Chapter 2"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("Một bộ chuyển đổi nhiệt độ bậc nhất được dùng để đo nhiệt độ "
               "của bình dầu. Nếu nhiệt độ vượt quá 100°C, nhiệt lượng cấp cho "
               "bình dầu phải được ngắt trong vòng 5 sec sau khi đạt 100°C. "
               "Hãy xác định hằng số thời gian lớn nhất cho phép của cảm biến "
               "nếu sai số đo 5% được chấp nhận."))
    b.append(p("<b>Solution:</b> Sai số đo = e<sup>−t/τ</sup>"))
    b.append(p("Đối với bài toán đã cho, sai số đo là 0.05."))
    b.append(p("Với t ≤ 5 sec, τ ≤ 1.66 sec. (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("Một thiết bị bậc nhất có hằng số thời gian 0.5 sec. Thiết bị "
               "đang đo một thông số quá trình có bản chất dạng sin với tần số "
               "3 Hz. Hãy xác định sai số động của hệ thống."))
    b.append(p("<b>Solution:</b>"))
    b.append(eq("d<sub>e</sub> = (y/k)/x − 1"))
    b.append(p("Ở đây"))
    b.append(eq("(y/k)/x = 1/√(1 + (ωτ)<sup>2</sup>)"))
    b.append(p("Bây giờ ω = 2π3 và τ = 0.5"))
    b.append(eq("(y/k)/x = 1/√(1 + (2π3 × 0.5)<sup>2</sup>) = "
                "1/√89.7364 = 1/9.472 = 0.105"))
    b.append(p("Do đó, sai số động = 0.105 − 1 = − 0.89 hay −89%. (Answer)"))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("Một cảm biến nhiệt độ bậc nhất được nhúng đột ngột vào một "
               "chất lỏng có nhiệt độ 100°C. Nếu sau 3 sec cảm biến chỉ ra "
               "nhiệt độ 80°C, hãy tính hằng số thời gian của thiết bị. Ngoài "
               "ra, hãy tính sai số của số đọc nhiệt độ sau 2 sec."))
    b.append(p("<b>Solution:</b> y = 100(1 − e<sup>−t/τ</sup>)"))
    b.append(p("Ở đây t = 3 sec, y<sub>t = 3 sec</sub> = 80°C. Do đó"))
    b.append(eq("80 = 100(1 − e<sup>−3/τ</sup>)"))
    b.append(eq("0.8 = 1 − e<sup>−3/τ</sup>"))
    b.append(p("Vậy"))
    b.append(eq("e<sup>−3/τ</sup> = 1 − 0.8 = 0.2"))
    b.append(eq("e<sup>3/τ</sup> = 5"))
    b.append(p("Bây giờ"))
    b.append(eq("3/τ = 2.303 × log 5"))
    b.append(p("Do đó"))
    b.append(eq("τ = 3/(2.303 × log 5) = 1.86 sec"))
    b.append(p("Bây giờ khi t = 2 sec"))
    b.append(eq("y<sub>t = 2 sec</sub> = 100(1 − e<sup>−2/1.86</sup>)"))
    b.append(eq("= 100(1 − e<sup>−1.0732</sup>)"))
    b.append(eq("= 100(1 − 0.341)"))
    b.append(eq("= 65.8°C"))
    b.append(p("Vậy, sai số = −34.2°C. (Answer)"))

    b.append(p("<b>Problem 4</b>"))
    b.append(p("Cần chọn một bộ chuyển đổi áp suất để đo áp suất của một bình "
               "chứa. Có thể xem sự biến đổi áp suất là tín hiệu dạng sin có "
               "tần số nằm giữa 1 và 4 Hz. Có nhiều cảm biến sẵn có, mỗi cảm "
               "biến có hằng số thời gian đã biết. Hãy chọn cảm biến nếu sai "
               "số động ±1% là chấp nhận được."))
    b.append(p("<b>Solution:</b> Độ lớn của sai số động là"))
    b.append(eq("|d<sub>e</sub>| ≤ 0.01"))
    b.append(p("Tỉ lệ độ lớn được cho bởi (y/k)/x và"))
    b.append(eq("0.99 ≤ (y/k)/x ≤ 1.01"))
    b.append(p("Đối với hệ bậc nhất, (y/k)/x không bao giờ vượt quá 1. Vì vậy"))
    b.append(eq("0.99 = (y/k)/x = 1/√(1 + (ωτ)<sup>2</sup>)"))
    b.append(p("Bây giờ, ω = 2π4 và ω<sup>2</sup> = 631. Do đó"))
    b.append(eq("0.981 (1 + ω<sup>2</sup>τ<sup>2</sup>) = 1"))
    b.append(eq("1 + ω<sup>2</sup>τ<sup>2</sup> = 1.01936"))
    b.append(p("Vậy, τ = 5.6 msec. Với tần số tín hiệu 1 Hz, τ = 0.0226 sec. "
               "Do đó, giá trị của τ nằm giữa 5.6 msec và 0.0226 sec. (Answer)"))

    b.append(p("<b>Problem 5</b>"))
    b.append(p("Cần đo một tín hiệu tuần hoàn bằng thiết bị bậc nhất có hằng "
               "số thời gian 3 sec. Nếu có thể chịu sai số động ±5%, hãy tìm "
               "tần số cao nhất của tín hiệu đầu vào có thể được đo bởi thiết "
               "bị."))
    b.append(p("<b>Solution:</b> Sai số động được cho bởi"))
    b.append(eq("d<sub>e</sub> = (y/k)/x − 1"))
    b.append(p("Vì thiết bị là bậc nhất, ta có"))
    b.append(eq("0.95 ≤ 1/√(1 + (ωτ)<sup>2</sup>)"))
    b.append(p("Đã cho hằng số thời gian, τ = 3 sec. Do đó"))
    b.append(eq("√(1 + (ωτ)<sup>2</sup>) ≤ 1/0.95"))
    b.append(eq("1 + (ωτ)<sup>2</sup> ≤ 1.108"))
    b.append(eq("(ωτ)<sup>2</sup> ≤ 0.108"))
    b.append(eq("ω<sup>2</sup> ≤ 0.108/9"))
    b.append(eq("ω<sup>2</sup> ≤ 0.012"))
    b.append(eq("ω ≤ 0.1095 (Answer)"))

    b.append(p("<b>Problem 6</b>"))
    b.append(p("Cần chọn một gia tốc kế có bản chất bậc hai để đo tín hiệu dạng "
               "sin có tần số dưới 100 Hz. Nếu sai số động ±6% được phép, hãy "
               "chọn cảm biến với tỉ số cản 0.6."))
    b.append(p("<b>Solution:</b> Tần số tín hiệu, f ≤ 100 Hz."))
    b.append(p("Để có ràng buộc sai số ±5%, phải thỏa mãn yêu cầu"))
    b.append(eq("0.95 ≤ (y/k)/x ≤ 1.05  (1)"))
    b.append(p("trong đó (y/k)/x là sai số động của hệ bậc hai. Phương trình "
               "(1) phải đúng trong dải tần số 0 ≤ ω ≤ 628 rad/sec. Nhiều "
               "thiết bị với tần số tự nhiên (ω<sub>n</sub>) khác nhau sẽ "
               "thực hiện được nhiệm vụ này."))
    b.append(p("Từ Phương trình (1) ta có thể viết"))
    b.append(eq("1.05 ≥ 1/{[1 − (ω/ω<sub>n</sub>)<sup>2</sup>]<sup>2</sup> + "
                "[2ξ(ω/ω<sub>n</sub>)]<sup>2</sup>}<sup>1/2</sup>"))
    b.append(eq("0.95 ≤ 1/{[1 − (ω/ω<sub>n</sub>)<sup>2</sup>]<sup>2</sup> + "
                "[2ξ(ω/ω<sub>n</sub>)]<sup>2</sup>}<sup>1/2</sup>"))
    b.append(p("trong đó ξ là tỉ số cản của hệ thống. Giải ra ta được "
               "ω<sub>n</sub> ≤ 730 rad/sec. (Answer)"))

    b.append(h4("Chương 3", "Chapter 3"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("Một thanh thép có mặt cắt hình chữ nhật (2 cm × 1 cm) chịu lực "
               "kéo 20 kN. Một cảm biến biến dạng được đặt trên thanh thép như "
               "thể hiện trong Hình 3.13. Hãy tìm sự thay đổi điện trở của cảm "
               "biến biến dạng nếu hệ số cảm biến của nó là 2 và điện trở của "
               "nó là 120 Ω khi không có tải trọng dọc trục. Mô đun đàn hồi "
               "Young của thép bằng 2 × 10<sup>8</sup> kN/m<sup>2</sup>."))
    b.append(fig(1, F.fig_f2001()))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Đã cho:"))
    b.append(p("Hệ số cảm biến (λ) = 2"))
    b.append(p("Mô đun đàn hồi Young (E) = 2 × 10<sup>8</sup> "
               "kN/m<sup>2</sup>"))
    b.append(p("Lực (P) = 20 kN"))
    b.append(p("Diện tích mặt cắt của thanh (A) = 2 × 1 cm<sup>2</sup>"))
    b.append(p("Ứng suất trên thanh được cho bởi"))
    b.append(eq("σ<sub>a</sub> = P/A = 20/(0.02 × 0.01) = 10<sup>5</sup> "
                "kN/m<sup>2</sup>"))
    b.append(p("Do đó, biến dạng dọc trục là"))
    b.append(eq("ε<sub>a</sub> = σ<sub>a</sub>/E = 10<sup>5</sup>/(2 × "
                "10<sup>8</sup>) = 5 × 10<sup>−4</sup>"))
    b.append(p("Lại có"))
    b.append(eq("ΔR/R = ε<sub>a</sub> · λ"))
    b.append(p("trong đó R là điện trở của cảm biến biến dạng và ΔR là sự thay "
               "đổi điện trở. Do đó,"))
    b.append(eq("ΔR = 120 × 5 × 10<sup>−4</sup> × 2 = 0.12 Ω (Answer)"))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("Chapter 2", "Chapter 2"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("A first-order temperature transducer is used to measure the "
               "temperature of the oil bath. If the temperature goes above "
               "100°C, heat supplied to the oil bath should be stopped within "
               "5 sec after reaching 100°C. Determine the maximum allowable "
               "time constant of the sensor if the measurement error of 5% is "
               "allowed."))
    b.append(p("<b>Solution:</b> Measurement error = e<sup>−t/τ</sup>"))
    b.append(p("For the given problem, measurement error is 0.05."))
    b.append(p("For t ≤ 5 sec, τ ≤ 1.66 sec. (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("A first-order instrument has time constant of 0.5 sec. It is "
               "measuring a process parameter that is sinusoidal in nature "
               "having a frequency of 3 Hz. Determine the dynamic error of "
               "the system."))
    b.append(p("<b>Solution:</b>"))
    b.append(eq("d<sub>e</sub> = (y/k)/x − 1"))
    b.append(p("Here"))
    b.append(eq("(y/k)/x = 1/√(1 + (ωτ)<sup>2</sup>)"))
    b.append(p("Now ω = 2π3 and τ = 0.5"))
    b.append(eq("(y/k)/x = 1/√(1 + (2π3 × 0.5)<sup>2</sup>) = "
                "1/√89.7364 = 1/9.472 = 0.105"))
    b.append(p("Therefore, dynamic error = 0.105 − 1 = − 0.89 or −89%. "
               "(Answer)"))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("A first-order temperature sensor has been suddenly immersed "
               "in a liquid that has a temperature of 100°C. If after 3 sec "
               "the sensor shows a temperature of 80°C, calculate the "
               "instrument time constant. Also calculate the error in the "
               "temperature reading after 2 sec."))
    b.append(p("<b>Solution:</b> y = 100(1 − e<sup>−t/τ</sup>)"))
    b.append(p("Here t = 3 sec, y<sub>t = 3 sec</sub> = 80°C. Therefore"))
    b.append(eq("80 = 100(1 − e<sup>−3/τ</sup>)"))
    b.append(eq("0.8 = 1 − e<sup>−3/τ</sup>"))
    b.append(p("Hence"))
    b.append(eq("e<sup>−3/τ</sup> = 1 − 0.8 = 0.2"))
    b.append(eq("e<sup>3/τ</sup> = 5"))
    b.append(p("Now"))
    b.append(eq("3/τ = 2.303 × log 5"))
    b.append(p("Therefore"))
    b.append(eq("τ = 3/(2.303 × log 5) = 1.86 sec"))
    b.append(p("Now when t = 2 sec"))
    b.append(eq("y<sub>t = 2 sec</sub> = 100(1 − e<sup>−2/1.86</sup>)"))
    b.append(eq("= 100(1 − e<sup>−1.0732</sup>)"))
    b.append(eq("= 100(1 − 0.341)"))
    b.append(eq("= 65.8°C"))
    b.append(p("Therefore, error = −34.2°C. (Answer)"))

    b.append(p("<b>Problem 4</b>"))
    b.append(p("A pressure transducer is to be selected to measure the "
               "pressure of a vessel. The pressure variation can be "
               "considered as sinusoidal signal of frequency lies between 1 "
               "and 4 Hz. Several sensors are available each with known time "
               "constant. Select a sensor if the dynamic error of ±1% is "
               "acceptable."))
    b.append(p("<b>Solution:</b> The magnitude of the dynamic error is"))
    b.append(eq("|d<sub>e</sub>| ≤ 0.01"))
    b.append(p("Magnitude ratio is given by (y/k)/x and"))
    b.append(eq("0.99 ≤ (y/k)/x ≤ 1.01"))
    b.append(p("For a first-order system (y/k)/x never exceeds 1. So"))
    b.append(eq("0.99 = (y/k)/x = 1/√(1 + (ωτ)<sup>2</sup>)"))
    b.append(p("Now, ω = 2π4 and ω<sup>2</sup> = 631. Therefore"))
    b.append(eq("0.981 (1 + ω<sup>2</sup>τ<sup>2</sup>) = 1"))
    b.append(eq("1 + ω<sup>2</sup>τ<sup>2</sup> = 1.01936"))
    b.append(p("So, τ = 5.6 msec. For 1 Hz of signal frequency, τ = 0.0226 "
               "sec. Therefore, value of τ lies in between 5.6 msec and "
               "0.0226 sec. (Answer)"))

    b.append(p("<b>Problem 5</b>"))
    b.append(p("A periodic signal is to be measured with a first-order "
               "instrument having a time constant of 3 sec. If the dynamic "
               "error of ±5% can be tolerated, find the highest frequency of "
               "input signal that can be measured by the instrument."))
    b.append(p("<b>Solution:</b> The dynamic error is given by"))
    b.append(eq("d<sub>e</sub> = (y/k)/x − 1"))
    b.append(p("Since the instrument is first order, we have"))
    b.append(eq("0.95 ≤ 1/√(1 + (ωτ)<sup>2</sup>)"))
    b.append(p("It is given that time constant, τ = 3 sec. Therefore"))
    b.append(eq("√(1 + (ωτ)<sup>2</sup>) ≤ 1/0.95"))
    b.append(eq("1 + (ωτ)<sup>2</sup> ≤ 1.108"))
    b.append(eq("(ωτ)<sup>2</sup> ≤ 0.108"))
    b.append(eq("ω<sup>2</sup> ≤ 0.108/9"))
    b.append(eq("ω<sup>2</sup> ≤ 0.012"))
    b.append(eq("ω ≤ 0.1095 (Answer)"))

    b.append(p("<b>Problem 6</b>"))
    b.append(p("An accelerometer that is second order in nature is to be "
               "selected to measure sinusoidal signal of frequency below "
               "100 Hz. If the dynamic error of ±6% is allowed, choose the "
               "sensor for damping ratio of 0.6."))
    b.append(p("<b>Solution:</b> Signal frequency, f ≤ 100 Hz."))
    b.append(p("To have ±5% error constraint, one has to fulfill the "
               "requirement of"))
    b.append(eq("0.95 ≤ (y/k)/x ≤ 1.05  (1)"))
    b.append(p("where (y/k)/x is the dynamic error of the second-order "
               "system. Equation (1) must be valid for the frequency range "
               "of 0 ≤ ω ≤ 628 rad/sec. A number of instruments with "
               "different natural frequency (ω<sub>n</sub>) will perform "
               "the task."))
    b.append(p("From Eq. (1) we can write"))
    b.append(eq("1.05 ≥ 1/{[1 − (ω/ω<sub>n</sub>)<sup>2</sup>]<sup>2</sup> + "
                "[2ξ(ω/ω<sub>n</sub>)]<sup>2</sup>}<sup>1/2</sup>"))
    b.append(eq("0.95 ≤ 1/{[1 − (ω/ω<sub>n</sub>)<sup>2</sup>]<sup>2</sup> + "
                "[2ξ(ω/ω<sub>n</sub>)]<sup>2</sup>}<sup>1/2</sup>"))
    b.append(p("where ξ is the damping ratio of the system. Solving we get "
               "ω<sub>n</sub> ≤ 730 rad/sec. (Answer)"))

    b.append(h4("Chapter 3", "Chapter 3"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("A steel bar of rectangular cross-section (2 cm × 1 cm) is "
               "subjected to tensile force of 20 kN. A strain gauge is placed "
               "on the steel bar as shown in Fig. 3.13. Find the change of "
               "resistance of the strain gauge if it has a gauge factor of 2 "
               "and the resistance of 120 Ω in absence of axial load. The "
               "Young's modulus of elasticity of steel is equal to 2 × "
               "10<sup>8</sup> kN/m<sup>2</sup>."))
    b.append(fig(1, F.fig_f2001()))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Given:"))
    b.append(p("Gauge factor (λ) = 2"))
    b.append(p("Young's modulus of elasticity (E) = 2 × 10<sup>8</sup> "
               "kN/m<sup>2</sup>"))
    b.append(p("Force (P) = 20 kN"))
    b.append(p("Area of cross-section of the bar (A) = 2 × 1 cm<sup>2</sup>"))
    b.append(p("Stress on the bar is given by"))
    b.append(eq("σ<sub>a</sub> = P/A = 20/(0.02 × 0.01) = 10<sup>5</sup> "
                "kN/m<sup>2</sup>"))
    b.append(p("Therefore, axial strain is"))
    b.append(eq("ε<sub>a</sub> = σ<sub>a</sub>/E = 10<sup>5</sup>/(2 × "
                "10<sup>8</sup>) = 5 × 10<sup>−4</sup>"))
    b.append(p("Again"))
    b.append(eq("ΔR/R = ε<sub>a</sub> · λ"))
    b.append(p("where R is the resistance of the strain gauge and ΔR is the "
               "change of resistance. Therefore,"))
    b.append(eq("ΔR = 120 × 5 × 10<sup>−4</sup> × 2 = 0.12 Ω (Answer)"))
    return "".join(b)
