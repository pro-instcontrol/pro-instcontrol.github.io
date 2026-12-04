# -*- coding: utf-8 -*-
"""FII Unit 20F - Solutions to Problems, Chapter 7 Problems 7-12."""
from fii_common import h4, p, eq, fig
import fiifig20 as F


def body_vi():
    b = []

    b.append(p("<b>Problem 7</b>"))
    b.append(p("Một lưu lượng kế siêu âm dịch Doppler (Doppler shift "
               "ultrasonic flowmeter) được trình bày trong Hình 7.35 cùng với "
               "mạch điều hòa tín hiệu. Hai tinh thể áp điện, mỗi tinh thể có "
               "tần số tự nhiên 2.4 MHz, được dùng làm bộ phát và bộ thu. "
               "Tinh thể phát hướng một sóng siêu âm vào đường ống, sóng này "
               "tạo một góc 45° với dòng chảy. Hãy tính tần số tín hiệu thu "
               "được cũng như tần số cắt của bộ lọc thông thấp. Biết rằng "
               "vận tốc chất lỏng đang chảy = 10 ms<sup>−1</sup> và vận tốc "
               "của âm thanh trong chất lỏng = 10<sup>3</sup> ms<sup>−1</sup>."))
    b.append(fig(8, F.fig_f2008()))
    b.append(p("<b>Solution:</b> Ở đây ta giả sử góc tới (θ<sub>i</sub>) và "
               "góc phản xạ (θ<sub>r</sub>) bằng nhau. Khi đó ta có thể viết"))
    b.append(eq("f<sub>r</sub> = [f<sub>i</sub>(1 − v cosθ)/c]/"
                "[(1 + v cosθ)/c] = f<sub>i</sub>(1 − v cosθ/c)/"
                "(1 + v cosθ/c) = f<sub>i</sub>(1 − v cosθ/c)<sup>2</sup>"))
    b.append(p("trong đó f<sub>i</sub> là tần số của chùm tia tới; f<sub>r</sub> "
               "là tần số của chùm tia phản xạ; v là vận tốc của chất lỏng "
               "trong ống; c là vận tốc của sóng siêu âm trong chất lỏng khi "
               "chất lỏng đứng yên. Lại có"))
    b.append(eq("f<sub>r</sub> ≈ f<sub>i</sub>(1 − 2v cosθ/c) "
                "(∵ v cosθ ≪ c)"))
    b.append(p("hay"))
    b.append(eq("f<sub>r</sub> = 2.366 MHz"))
    b.append(p("Bây giờ,"))
    b.append(eq("Tín hiệu vào = v sin 2πf<sub>i</sub>t"))
    b.append(eq("Tín hiệu phản xạ = v sin 2πf<sub>r</sub>t"))
    b.append(p("Do đó"))
    b.append(eq("Đầu ra của bộ cộng = v (sin 2πf<sub>i</sub>t + "
                "sin 2πf<sub>r</sub>t)"))
    b.append(eq("= 2v cos[2π(f<sub>i</sub> − f<sub>r</sub>)t/2] "
                "sin[2π(f<sub>r</sub> + f<sub>i</sub>)t/2]"))
    b.append(eq("= {2v cos[2π(Δf/2)t]} sin[2π(f<sub>r</sub> + f<sub>i</sub>)t/2]"))
    b.append(p("Biểu thức trên biểu diễn một tín hiệu được điều chế biên độ "
               "với tần số sóng mang là (f<sub>r</sub> + f<sub>i</sub>)/2 và "
               "tần số điều chế là Δf/2. Gọi"))
    b.append(eq("Δf/2 = ω<sub>m</sub> và (f<sub>r</sub> + f<sub>i</sub>)/2 = ω<sub>c</sub>"))
    b.append(p("Bây giờ, tín hiệu này được đưa qua bộ giải điều chế. Do đó"))
    b.append(eq("Đầu vào của bộ giải điều chế = "
                "v[sin(ω<sub>c</sub> + ω<sub>m</sub>)t + "
                "sin(ω<sub>c</sub> − ω<sub>m</sub>)t]"))
    b.append(p("Giải điều chế với K sin ω<sub>c</sub>t ta được"))
    b.append(eq("Đầu ra của bộ giải điều chế = "
                "Kv[sin ω<sub>c</sub>t sin(ω<sub>c</sub> + ω<sub>m</sub>)t + "
                "sin ω<sub>c</sub>t sin(ω<sub>c</sub> − ω<sub>m</sub>)t]"))
    b.append(eq("= (Kv/2)[cos(2ω<sub>c</sub> + ω<sub>m</sub>)t − cos ω<sub>m</sub>t "
                "+ cos(2ω<sub>c</sub> − ω<sub>m</sub>)t − cos ω<sub>m</sub>t]"))
    b.append(p("Như vậy, khi tín hiệu đi qua bộ lọc thông thấp, đầu ra sẽ là"))
    b.append(eq("(Kv/2) cos ω<sub>m</sub>t"))
    b.append(p("Nói cách khác, ta chỉ còn tín hiệu gồm thành phần Δf/2. Vì vậy "
               "tần số cắt của bộ lọc thông thấp phải lớn hơn Δf/2. Do đó"))
    b.append(eq("Δf = |(f<sub>r</sub> − f<sub>i</sub>)| = 33.93 kHz"))
    b.append(p("hay"))
    b.append(eq("Δf/2 = 16.96 kHz"))
    b.append(p("Vậy"))
    b.append(eq("Tần số cắt của bộ lọc thông thấp = 20 kHz (giả sử) (Answer)"))

    b.append(p("<b>Problem 8</b>"))
    b.append(p("Một lưu lượng kế siêu âm đo thời gian truyền được dùng để đo "
               "vận tốc của chất lỏng chảy trong một đường ống. Trong trường "
               "hợp này, người ta thấy thời gian truyền khi không có dòng "
               "chảy là 1.2 ms, còn khi có dòng chảy thì thời gian truyền chênh "
               "biệt là 115 μs. Góc giữa đường nối giữa bộ phát và bộ thu với "
               "hướng dòng chảy của chất lỏng là 30°. Hãy tìm vận tốc của chất "
               "lỏng. Thời gian truyền sẽ thay đổi bao nhiêu khi vận tốc âm "
               "thanh thay đổi ±2%? Vận tốc âm thanh trong khí là "
               "500 ms<sup>−1</sup>."))
    b.append(p("<b>Solution:</b> Ta thấy rằng"))
    b.append(eq("T<sub>BA</sub> = L/(c − v cosθ)"))
    b.append(eq("T<sub>AB</sub> = L/(c + v cosθ)"))
    b.append(p("hay"))
    b.append(eq("ΔT = 2Lv cosθ/c<sup>2</sup> (vì v cosθ ≪ c) "
                "= (2 v cosθ/c)(L/c)"))
    b.append(p("Bây giờ"))
    b.append(eq("L/c = Thời gian truyền khi không có dòng chảy = T<sub>0</sub> (giả sử)"))
    b.append(p("Do đó"))
    b.append(eq("v = (ΔT/T<sub>0</sub>) × (c/2) × (1/cosθ) "
                "(trong đó v là vận tốc của khí)"))
    b.append(eq("= (115 × 10<sup>−6</sup>)/(1.2 × 10<sup>−3</sup>) × "
                "500/2 × 1/cos 30°"))
    b.append(eq("= 27.66 ms<sup>−1</sup> (Answer)"))
    b.append(p("Bây giờ ta biết rằng"))
    b.append(eq("ΔT<sub>1</sub> = (2 v cosθ · L)/c<sub>1</sub><sup>2</sup>"))
    b.append(p("Ngoài ra"))
    b.append(eq("L/c = 1.2 ms"))
    b.append(p("Vậy"))
    b.append(eq("L = 1.2 × 10<sup>−3</sup> × 500 = 0.6 m"))
    b.append(p("Bây giờ c<sub>1</sub> = 1.02 × c, hay"))
    b.append(eq("ΔT<sub>1</sub> = (2 v cosθ · L)/[(1.02)<sup>2</sup> c<sup>2</sup>]"))
    b.append(eq("= [1/(1.02)<sup>2</sup>] × ΔT"))
    b.append(eq("= 115/(1.02)<sup>2</sup> = 110.5 μs"))
    b.append(p("Đối với c<sub>2</sub> = 0.98 c ta có"))
    b.append(eq("ΔT<sub>2</sub> = [1/(0.98)<sup>2</sup>] × ΔT = 119.7 μs"))
    b.append(p("Vậy, sự thay đổi thời gian truyền = ∓ 3.9%. (Answer)"))

    b.append(p("<b>Problem 9</b>"))
    b.append(p("Trong một thí nghiệm, một lưu lượng kế điện từ được dùng để đo "
               "lưu lượng trung bình của chất lỏng chảy trong một đường ống "
               "hình trụ. Mật độ từ thông của trường điện áp dụng có giá trị "
               "đỉnh là 1.4 Tesla (Wb/m<sup>2</sup>). Tín hiệu từ các điện cực "
               "được đưa vào một bộ khuếch đại có hệ số khuếch đại 10 và trở "
               "kháng đầu vào 2.2 MΩ. Điện trở nội tại phát sinh do chất lỏng "
               "giữa các điện cực được tìm thấy là 200 kΩ."))
    b.append(p("(a) Xác định vận tốc của chất lỏng khi điện áp đầu ra đỉnh-đỉnh "
               "của bộ khuếch đại là 4 V."))
    b.append(p("(b) Tìm phần trăm thay đổi số đọc của bộ khuếch đại khi độ dẫn "
               "của chất lỏng đang chảy tăng 10%."))
    b.append(p("Cho biết đường kính ống = 0.1 m."))
    b.append(p("<b>Solution:</b> (a) Điện áp đỉnh ở đầu ra của bộ khuếch đại là"))
    b.append(eq("E = 2 V"))
    b.append(p("Bây giờ ta biết"))
    b.append(eq("E = e − i × R<sub>int</sub> = i × R<sub>amp</sub>"))
    b.append(p("hay"))
    b.append(eq("e = E(1 + R<sub>int</sub>/R<sub>amp</sub>)"))
    b.append(p("trong đó e là điện áp sinh ra do từ trường. Ngoài ra, điện áp "
               "mạch hở được cho bởi"))
    b.append(eq("e = 2(1 + (200 × 10<sup>3</sup>)/(2.2 × 10<sup>6</sup>)) = 2.18 V"))
    b.append(p("Lại biết rằng"))
    b.append(eq("e = Bℓv × gain"))
    b.append(p("(trong đó B là từ thông; ℓ là chiều dài của đoạn cảm ứng, tức "
               "là đường kính của ống; v là vận tốc của chất lỏng)"))
    b.append(p("hay"))
    b.append(eq("v = e/(Bℓ × gain)"))
    b.append(eq("= 2.18/(1.4 × 0.1 × 10) = 1.557 ms<sup>−1</sup> (Answer)"))
    b.append(p("(b) Độ dẫn tăng 10%, tức là điện trở giảm 9.1%. Điều này cho"))
    b.append(eq("R′ = 0.91 × 200 kΩ = 182 kΩ"))
    b.append(p("Do đó điện áp đầu ra là"))
    b.append(eq("(2 × 2.18)/(1 + [(182 × 10<sup>3</sup>)/(2.2 × 10<sup>6</sup>)]) "
                "= 4.36/1.08 = 4.026"))
    b.append(p("Vì vậy phần trăm thay đổi của điện áp đầu ra là"))
    b.append(eq("[(4.026 − 4)/4] × 100 = 67% (Answer)"))

    b.append(p("<b>Problem 10</b>"))
    b.append(p("Nguyên lý hoạt động của lưu lượng kế xoáy dựa trên hiện tượng "
               "tự nhiên thoát xoáy (vortex shedding). Nếu một hình trụ tròn "
               "có đường kính d mét được lắp làm vật cản (bluff body) trong "
               "một đường ống có đường kính D mét thì tần số f Hz của sự thoát "
               "xoáy được cho bởi"))
    b.append(eq("f/Q = [4S/(πD<sup>3</sup>)] × 1/{(d/D)[1 − 1.4(d/D)]}"))
    b.append(p("trong đó Q là lưu lượng thể tích của chất lỏng (m<sup>3</sup>/sec); "
               "S là số Strouhal (0.2 trong trường hợp này). Số Strouhal là một "
               "đại lượng không thứ nguyên và tương đối không đổi "
               "(0.20 ≤ S ≤ 0.21) trong dải số Reynolds từ 300 đến 150,000. "
               "Hãy tính đường kính đúng của hình trụ cho một ống 0.15 m dẫn "
               "nước có lưu lượng từ 0.1 đến 1.32 m<sup>3</sup>/sec. Tìm tần số "
               "thoát xoáy lớn nhất."))
    b.append(p("<b>Solution:</b> Đã cho rằng"))
    b.append(eq("f/Q = [4S/(πD<sup>3</sup>)] × 1/{(d/D)[1 − 1.4(d/D)]}"))
    b.append(p("Ta biết rằng để có sự thoát xoáy đều đặn nhất và biên độ lớn "
               "nhất, ta cần chọn tỷ số (d/D) sao cho tỷ số (f/Q) là nhỏ nhất. "
               "Ở đây D cố định. Vì vậy ta lấy đạo hàm của tỷ số (f/Q) theo d. "
               "Ta có"))
    b.append(eq("d(f/Q)/d(d) = [4S/(πD<sup>3</sup>)] × "
                "{[D/d<sup>2</sup>] − [2.8/d]}/[1 − 1.4(d/D)]<sup>2</sup>"))
    b.append(p("Cho biểu thức trên bằng không ta được"))
    b.append(eq("D/d<sup>2</sup> = 2.8/d"))
    b.append(p("hay"))
    b.append(eq("d/D = 1/2.8 = 0.357"))
    b.append(p("Vậy"))
    b.append(eq("d = 0.357 × 0.15 = 0.054 m (Answer)"))
    b.append(p("Tần số thoát xoáy lớn nhất đạt được ở lưu lượng lớn nhất. Do đó"))
    b.append(eq("f = Q × [4S/(πD<sup>3</sup>)] × 1/{(d/D)[1 − 1.4(d/D)]}"))
    b.append(eq("= 1.32 × (4 × 0.2)/[π × (0.15)<sup>3</sup>] × "
                "1/{0.357[1 − 1.4 × 0.357]}"))
    b.append(eq("= 557.96 Hz (Answer)"))

    b.append(p("<b>Problem 11</b>"))
    b.append(p("Trong Bài toán 10, L = 0.15 m; V = 0.5 m/sec. Các dao động về "
               "tần số lên tới 110 Hz. Hãy xác định xem lưu lượng kế trong "
               "Hình 7.36 có phù hợp cho ứng dụng này hay không."))
    b.append(fig(9, F.fig_f2009()))
    b.append(p("<b>Solution:</b> Đầu ra của bộ lấy trung bình được cho bởi"))
    b.append(eq("R<sub>xy</sub>(β) = K sin ω<sub>c</sub>(β − τ)/(β − τ)"))
    b.append(p("trong đó τ = L/V. Ta thấy hàm tương quan chéo là một hàm dine "
               "có độ rộng 2π/ω<sub>c</sub>. Vì vậy, để đo chính xác ta cần "
               "τ ≫ 2π/ω<sub>c</sub>"))
    b.append(p("hay"))
    b.append(eq("τ ≫ 1/f<sub>c</sub>"))
    b.append(p("Ở đây,"))
    b.append(eq("τ = 0.15/0.5 = 0.3 và 1/f<sub>c</sub> = 1/100 = 0.01"))
    b.append(p("Ta thấy τ ≫ 1/f<sub>c</sub>. Do đó lưu lượng kế này phù hợp "
               "cho ứng dụng đã nêu."))

    b.append(p("<b>Problem 12</b>"))
    b.append(p("Sơ đồ của một lưu lượng kế khối lượng hay lưu lượng kế Coriolis "
               "được trình bày trong Hình 7.37. Ta có một ống chữ U ABCD dài "
               "1.2 m quay với vận tốc góc 4π rad/sec. Nước chảy vào với vận "
               "tốc 1.5 m/sec. Hãy tính lực tác dụng lên mỗi nhánh AB và CD. "
               "Đường kính của ống chữ U là 0.15 m. Hãy chứng minh rằng mô-men "
               "xoắn sinh ra tỷ lệ trực tiếp với lưu lượng khối."))
    b.append(fig(10, F.fig_f2010()))
    b.append(p("<b>Solution:</b> Nếu xét một phần nhỏ của nhánh AB là Δx thì"))
    b.append(eq("Δm = ρAΔx"))
    b.append(p("Phần tử này chịu một lực Coriolis cho bởi"))
    b.append(eq("ΔF = 2Δmωv = 2ρωvAΔx"))
    b.append(p("hay"))
    b.append(eq("F = 2ρωAv ∫<sub>0</sub><sup>1</sup> dx = 2ρωAvl"))
    b.append(p("Bây giờ,"))
    b.append(eq("A = πD<sup>2</sup>/4 = 0.0176 m<sup>2</sup>"))
    b.append(p("hay"))
    b.append(eq("F = 2 × 1000 × 0.0176 × 4 × π × 1.5 × 1.2"))
    b.append(eq("= 799.43 kg/m<sup>2</sup>"))
    b.append(p("Ta thấy cả hai nhánh AB và CD đều chịu một lực vuông góc với "
               "hướng vận tốc của chất lỏng cũng như với vận tốc góc. Điều này "
               "sinh ra một mô-men xoắn cho bởi"))
    b.append(eq("T = F·2r"))
    b.append(eq("T = 4ρωAvlr"))
    b.append(eq("= 4ωlr(fAv)"))
    b.append(eq("= 4ωlrṁ (trong đó ṁ là lưu lượng khối)"))
    b.append(p("hay"))
    b.append(eq("T ∝ ṁ"))
    b.append(p("Điều trên giải thích nguyên lý hoạt động của lưu lượng kế "
               "Coriolis."))

    return "".join(b)


def body_en():
    b = []

    b.append(p("<b>Problem 7</b>"))
    b.append(p("A Doppler shift ultrasonic flowmeter is shown in Fig. 7.35 with "
               "its signal conditioning circuit. Two piezoelectric crystals, "
               "each having a natural frequency of 2.4 MHz, are used as "
               "transmitter and receiver. The transmitting crystal directs an "
               "ultrasonic wave into the pipe which makes an angle of 45° with "
               "the flow. Calculate the received frequency as well as the "
               "cut-off frequency of the low-pass filter. It is given that "
               "velocity of flowing fluid = 10 ms<sup>−1</sup> and velocity of "
               "sound in the fluid = 10<sup>3</sup> ms<sup>−1</sup>."))
    b.append(fig(8, F.fig_f2008()))
    b.append(p("<b>Solution:</b> Here we assume that the angle of incidence "
               "(θ<sub>i</sub>) and angle of reflection (θ<sub>r</sub>) are "
               "equal. Then we can write"))
    b.append(eq("f<sub>r</sub> = [f<sub>i</sub>(1 − v cosθ)/c]/"
                "[(1 + v cosθ)/c] = f<sub>i</sub>(1 − v cosθ/c)/"
                "(1 + v cosθ/c) = f<sub>i</sub>(1 − v cosθ/c)<sup>2</sup>"))
    b.append(p("where f<sub>i</sub> is the frequency of incident beam; "
               "f<sub>r</sub> is the frequency of the reflected beam; v is the "
               "velocity of liquid in the pipe; c is the velocity of ultrasonic "
               "wave in the liquid when it is stationary. Again"))
    b.append(eq("f<sub>r</sub> ≈ f<sub>i</sub>(1 − 2v cosθ/c) "
                "(∵ v cosθ ≪ c)"))
    b.append(p("or,"))
    b.append(eq("f<sub>r</sub> = 2.366 MHz"))
    b.append(p("Now,"))
    b.append(eq("Input signal = v sin 2πf<sub>i</sub>t"))
    b.append(eq("Reflected signal = v sin 2πf<sub>r</sub>t"))
    b.append(p("Therefore"))
    b.append(eq("Output of adder = v (sin 2πf<sub>i</sub>t + sin 2πf<sub>r</sub>t)"))
    b.append(eq("= 2v cos[2π(f<sub>i</sub> − f<sub>r</sub>)t/2] "
                "sin[2π(f<sub>r</sub> + f<sub>i</sub>)t/2]"))
    b.append(eq("= {2v cos[2π(Δf/2)t]} sin[2π(f<sub>r</sub> + f<sub>i</sub>)t/2]"))
    b.append(p("Now, the above represents an amplitude modulated signal with a "
               "carrier frequency of (f<sub>r</sub> + f<sub>i</sub>)/2 and "
               "modulating frequency of Δf/2. Let"))
    b.append(eq("Δf/2 = ω<sub>m</sub> and (f<sub>r</sub> + f<sub>i</sub>)/2 = ω<sub>c</sub>"))
    b.append(p("Now, it is passed through a demodulator. Therefore"))
    b.append(eq("Input of demodulator = "
                "v[sin(ω<sub>c</sub> + ω<sub>m</sub>)t + "
                "sin(ω<sub>c</sub> − ω<sub>m</sub>)t]"))
    b.append(p("Demodulated with K sin ω<sub>c</sub>t we get"))
    b.append(eq("Output of demodulator = "
                "Kv[sin ω<sub>c</sub>t sin(ω<sub>c</sub> + ω<sub>m</sub>)t + "
                "sin ω<sub>c</sub>t sin(ω<sub>c</sub> − ω<sub>m</sub>)t]"))
    b.append(eq("= (Kv/2)[cos(2ω<sub>c</sub> + ω<sub>m</sub>)t − cos ω<sub>m</sub>t "
                "+ cos(2ω<sub>c</sub> − ω<sub>m</sub>)t − cos ω<sub>m</sub>t]"))
    b.append(p("Thus, when it is passed through a low-pass filter, the output "
               "would be"))
    b.append(eq("(Kv/2) cos ω<sub>m</sub>t"))
    b.append(p("That is we will only have the signal consisting of Δf/2 term. "
               "Therefore the cut-off frequency of the low-pass filter must be "
               "greater than that of Δf/2. Hence"))
    b.append(eq("Δf = |(f<sub>r</sub> − f<sub>i</sub>)| = 33.93 kHz"))
    b.append(p("or"))
    b.append(eq("Δf/2 = 16.96 kHz"))
    b.append(p("Therefore"))
    b.append(eq("Cut-off frequency of low-pass filter = 20 kHz (say) (Answer)"))

    b.append(p("<b>Problem 8</b>"))
    b.append(p("A transit time ultrasonic flowmeter is used to measure velocity "
               "of a fluid flowing in a pipe. In such a case it was found that "
               "the zero flow transit time as 1.2 ms, whereas when there was "
               "flow, the differential transit time was 115 μs. The angle "
               "between the line connecting the transmitter/the receiver and "
               "the direction flow of fluid is 30°. Find the velocity of the "
               "fluid. By what will the transit time change for ±2% change in "
               "the velocity of sound. Velocity of sound in the gas is "
               "500 ms<sup>−1</sup>."))
    b.append(p("<b>Solution:</b> We see that"))
    b.append(eq("T<sub>BA</sub> = L/(c − v cosθ)"))
    b.append(eq("T<sub>AB</sub> = L/(c + v cosθ)"))
    b.append(p("or"))
    b.append(eq("ΔT = 2Lv cosθ/c<sup>2</sup> (as v cosθ ≪ c) "
                "= (2 v cosθ/c)(L/c)"))
    b.append(p("Now"))
    b.append(eq("L/c = Zero flow transit time = T<sub>0</sub> (say)"))
    b.append(p("Therefore"))
    b.append(eq("v = (ΔT/T<sub>0</sub>) × (c/2) × (1/cosθ) "
                "(where v is the velocity of the gas)"))
    b.append(eq("= (115 × 10<sup>−6</sup>)/(1.2 × 10<sup>−3</sup>) × "
                "500/2 × 1/cos 30°"))
    b.append(eq("= 27.66 ms<sup>−1</sup> (Answer)"))
    b.append(p("Now, we know that"))
    b.append(eq("ΔT<sub>1</sub> = (2 v cosθ · L)/c<sub>1</sub><sup>2</sup>"))
    b.append(p("Also"))
    b.append(eq("L/c = 1.2 ms"))
    b.append(p("Therefore"))
    b.append(eq("L = 1.2 × 10<sup>−3</sup> × 500 = 0.6 m"))
    b.append(p("Now c<sub>1</sub> = 1.02 × c or"))
    b.append(eq("ΔT<sub>1</sub> = (2 v cosθ · L)/[(1.02)<sup>2</sup> c<sup>2</sup>]"))
    b.append(eq("= [1/(1.02)<sup>2</sup>] × ΔT"))
    b.append(eq("= 115/(1.02)<sup>2</sup> = 110.5 μs"))
    b.append(p("For c<sub>2</sub> = 0.98 c we have"))
    b.append(eq("ΔT<sub>2</sub> = [1/(0.98)<sup>2</sup>] × ΔT = 119.7 μs"))
    b.append(p("Therefore, transit time variation = ∓ 3.9%. (Answer)"))

    b.append(p("<b>Problem 9</b>"))
    b.append(p("In an experiment an electromagnetic flowmeter was used to "
               "measure the average flow rate of a liquid flowing in a "
               "cylindrical pipe. The flux density of the electric field "
               "applied is to have a peak value of 1.4 Tesla (Wb/m<sup>2</sup>). "
               "The output from the electrodes was fed to an amplifier with a "
               "gain of 10 and an input impedance of 2.2 MΩ. The internal "
               "resistance developed due to the fluid between the electrodes "
               "is found to be 200 kΩ."))
    b.append(p("(a) Determine the velocity of the liquid when the peak-to-peak "
               "output voltage of the amplifier was found to be 4 V."))
    b.append(p("(b) Find the percentage change in the reading of the amplifier "
               "for a 10% increase in the conductivity of the flowing fluid."))
    b.append(p("Given, the diameter of pipe = 0.1 m."))
    b.append(p("<b>Solution:</b> (a) The peak voltage at the output of the "
               "amplifier is"))
    b.append(eq("E = 2 V"))
    b.append(p("Now we know"))
    b.append(eq("E = e − i × R<sub>int</sub> = i × R<sub>amp</sub>"))
    b.append(p("or"))
    b.append(eq("e = E(1 + R<sub>int</sub>/R<sub>amp</sub>)"))
    b.append(p("where e is the voltage induced due to the magnetic field. Also, "
               "the open circuit voltage is given by"))
    b.append(eq("e = 2(1 + (200 × 10<sup>3</sup>)/(2.2 × 10<sup>6</sup>)) = 2.18 V"))
    b.append(p("Now, we also know."))
    b.append(eq("e = Bℓv × gain"))
    b.append(p("(where B is the magnetic flux; ℓ is the length of inductor, "
               "that is, diameter of the pipe; v is the velocity of the liquid)"))
    b.append(p("or"))
    b.append(eq("v = e/(Bℓ × gain)"))
    b.append(eq("= 2.18/(1.4 × 0.1 × 10) = 1.557 ms<sup>−1</sup> (Answer)"))
    b.append(p("(b) The conductivity increases by 10%, that is, the resistance "
               "decreases by 9.1%. This gives"))
    b.append(eq("R′ = 0.91 × 200 kΩ = 182 kΩ"))
    b.append(p("Therefore the output voltage is"))
    b.append(eq("(2 × 2.18)/(1 + [(182 × 10<sup>3</sup>)/(2.2 × 10<sup>6</sup>)]) "
                "= 4.36/1.08 = 4.026"))
    b.append(p("Hence % change in output voltage is"))
    b.append(eq("[(4.026 − 4)/4] × 100 = 67% (Answer)"))

    b.append(p("<b>Problem 10</b>"))
    b.append(p("The operating principle of vortex flowmeter is based on the "
               "natural phenomenon of vortex shedding. If a circular cylinder "
               "of diameter d metre is installed as a bluff body in a pipe of "
               "diameter D metre then the frequency f Hz of vortex shedding is "
               "given by"))
    b.append(eq("f/Q = [4S/(πD<sup>3</sup>)] × 1/{(d/D)[1 − 1.4(d/D)]}"))
    b.append(p("where Q is the volume flow rate of fluid (m<sup>3</sup>/sec); S "
               "is the Strouhal number (0.2 in this case). The Strouhal number "
               "is a dimensionless quantity and it is relatively constant "
               "(0.20 ≤ S ≤ 0.21) over the range of Reynolds numbers from 300 "
               "to 150,000. Calculate the correct cylinder diameter for a 0.15 m "
               "pipe carrying water flow between 0.1 and 1.32 m<sup>3</sup>/sec. "
               "Find the maximum vortex-shedding frequency."))
    b.append(p("<b>Solution:</b> It is given that"))
    b.append(eq("f/Q = [4S/(πD<sup>3</sup>)] × 1/{(d/D)[1 − 1.4(d/D)]}"))
    b.append(p("We know that in order to have most regular and highest amplitude "
               "shedding we need to choose a (d/D) ratio that minimises (f/Q) "
               "ratio. Here D is fixed. Hence we differentiate the (f/Q) ratio "
               "with respect to d. Thus we have"))
    b.append(eq("d(f/Q)/d(d) = [4S/(πD<sup>3</sup>)] × "
                "{[D/d<sup>2</sup>] − [2.8/d]}/[1 − 1.4(d/D)]<sup>2</sup>"))
    b.append(p("Equating the above expression to zero we get"))
    b.append(eq("D/d<sup>2</sup> = 2.8/d"))
    b.append(p("or"))
    b.append(eq("d/D = 1/2.8 = 0.357"))
    b.append(p("Thus"))
    b.append(eq("d = 0.357 × 0.15 = 0.054 m (Answer)"))
    b.append(p("The maximum shedding frequency will be obtained for maximum "
               "flow rate. Thus,"))
    b.append(eq("f = Q × [4S/(πD<sup>3</sup>)] × 1/{(d/D)[1 − 1.4(d/D)]}"))
    b.append(eq("= 1.32 × (4 × 0.2)/[π × (0.15)<sup>3</sup>] × "
                "1/{0.357[1 − 1.4 × 0.357]}"))
    b.append(eq("= 557.96 Hz (Answer)"))

    b.append(p("<b>Problem 11</b>"))
    b.append(p("In Problem 10, L = 0.15 m; V = 0.5 m/sec. Fluctuations in "
               "frequencies are upto 110 Hz. State whether the flowmeter in "
               "Fig. 7.36 is suitable for the application."))
    b.append(fig(9, F.fig_f2009()))
    b.append(p("<b>Solution:</b> The output of the average is given by"))
    b.append(eq("R<sub>xy</sub>(β) = K sin ω<sub>c</sub>(β − τ)/(β − τ)"))
    b.append(p("where τ = L/V. We see that the cross-correlation function is a "
               "dine function with a width 2π/ω<sub>c</sub>. Thus, for accurate "
               "measurements we need to have τ ≫ 2π/ω<sub>c</sub>"))
    b.append(p("or"))
    b.append(eq("τ ≫ 1/f<sub>c</sub>"))
    b.append(p("Here,"))
    b.append(eq("τ = 0.15/0.5 = 0.3 and 1/f<sub>c</sub> = 1/100 = 0.01"))
    b.append(p("We find that τ ≫ 1/f<sub>c</sub>. Therefore, the flowmeter is "
               "suitable for the application."))

    b.append(p("<b>Problem 12</b>"))
    b.append(p("The schematic of a mass flowmeter or Coriolis flowmeter is shown "
               "in Fig. 7.37. We have a U-tube ABCD of length 1.2 m rotating "
               "with an angular velocity of 4π rad/sec. Water flows in with a "
               "velocity of 1.5 m/sec. Calculate the force on each of the limbs "
               "AB and CD. The diameter of the U-tube is 0.15 m. Show that the "
               "torque developed is directly proportional to the mass flow rate."))
    b.append(fig(10, F.fig_f2010()))
    b.append(p("<b>Solution:</b> If we consider a small part of the limb AB as "
               "Δx, then,"))
    b.append(eq("Δm = ρAΔx"))
    b.append(p("The element experiences a Coriolis force given by"))
    b.append(eq("ΔF = 2Δmωv = 2ρωvAΔx"))
    b.append(p("or"))
    b.append(eq("F = 2ρωAv ∫<sub>0</sub><sup>1</sup> dx = 2ρωAvl"))
    b.append(p("Now,"))
    b.append(eq("A = πD<sup>2</sup>/4 = 0.0176 m<sup>2</sup>"))
    b.append(p("or"))
    b.append(eq("F = 2 × 1000 × 0.0176 × 4 × π × 1.5 × 1.2"))
    b.append(eq("= 799.43 kg/m<sup>2</sup>"))
    b.append(p("We see that both the limbs AB and CD experience a force which "
               "is perpendicular to the direction of the fluid velocity as well "
               "as the angular velocity. This results in a torque given by"))
    b.append(eq("T = F·2r"))
    b.append(eq("T = 4ρωAvlr"))
    b.append(eq("= 4ωlr(fAv)"))
    b.append(eq("= 4ωlrṁ (where ṁ = mass flow rate)"))
    b.append(p("or"))
    b.append(eq("T ∝ ṁ"))
    b.append(p("The above explains the working principle of Coriolis flowmeter."))

    return "".join(b)
