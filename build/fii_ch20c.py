# -*- coding: utf-8 -*-
"""FII Unit 20C - Solutions to Problems, Chapter 5."""
from fii_common import h4, p, eq, fig

import fiifig20 as F


def body_vi():
    b = []
    b.append(h4("Chương 5", "Chapter 5"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("Trong Hình 5.26, giả sử x<sub>i</sub> là một chuyển động tuần "
               "hoàn có thành phần tần số đáng kể đến 500 Hz và tần số kích "
               "thích là 5000 Hz. Tín hiệu đầu ra thu được được đưa qua một "
               "bộ lọc thông thấp rồi tới máy hiện sóng có trở kháng đầu vào "
               "10<sup>6</sup> Ω. Yêu cầu đặt ra là gợn sóng do các tần số cao "
               "không được vượt quá 5% giá trị chưa lọc."))
    b.append(p("(a) Tìm dải tần số sau quá trình điều chế."))
    b.append(p("(b) Thiết kế bộ lọc thông thấp cho ứng dụng trên. Ngoài ra, "
               "hãy tính giá trị của R trong Hình 5.26."))
    b.append(p("(c) Tính độ trễ thời gian do bộ lọc thông thấp gây ra."))
    b.append(fig(5, F.fig_f2005()))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) Cầu diode thể hiện trong Hình 5.26 đóng vai trò như một "
               "bộ giải điều chế nhạy pha."))
    b.append(p("Tần số của chuyển động (f<sub>m</sub>) = 500 Hz"))
    b.append(p("Tần số sóng mang (f<sub>c</sub>) = 5000 Hz"))
    b.append(p("Sau quá trình điều chế, ngoài tần số chuyển động ta còn có "
               "các tần số sau."))
    b.append(eq("2f<sub>c</sub> + f<sub>m</sub> = 10,500 Hz"))
    b.append(p("và"))
    b.append(eq("2f<sub>c</sub> − f<sub>m</sub> = 9,500 Hz"))
    b.append(p("Như vậy, đó là dải tần làm việc."))
    b.append(p("(b) Để thiết kế bộ lọc thông thấp, trước hết ta cần chọn cấp "
               "của bộ lọc sao cho đạt được kết quả mong muốn. Trước tiên, "
               "ta xét bộ lọc bậc nhất như trong hình sau."))
    b.append(p("Bây giờ,"))
    b.append(eq("e<sub>1</sub>/e<sub>0</sub> (jω) = "
                "1/(jωR<sub>f</sub>C<sub>f</sub> + 1)"))
    b.append(p("Đã cho gợn sóng do các tần số cao nhỏ hơn 5% giá trị chưa "
               "lọc. Với tần số cao ta xét 9,500 Hz trở lên. Do đó"))
    b.append(eq("0.05 = 1/√(ω<sup>2</sup>τ<sub>f</sub><sup>2</sup> + 1)"))
    b.append(p("trong đó τ<sub>f</sub> = R<sub>f</sub>C<sub>f</sub> và ω = "
               "2π × 9,500. Khi đó τ<sub>f</sub> = 0.0003348 sec. Với "
               "τ<sub>f</sub> này ta có tỉ lệ biên độ là"))
    b.append(eq("|e<sub>1</sub>/e<sub>0</sub>| = "
                "1/√((2πf<sub>m</sub>τ<sub>f</sub>)<sup>2</sup> + 1) = 0.69"))
    b.append(p("Như vậy, ta thấy phần tần số cao của x<sub>i</sub> bị méo "
               "đáng kể. Vì thế, bộ lọc bậc nhất không đáp ứng được yêu cầu."))
    b.append(p("Bây giờ ta chuyển sang bộ lọc bậc hai như trong hình dưới đây."))
    b.append(eq("e<sub>2</sub>/e<sub>0</sub> (jω) = "
                "1/√(jωR<sub>f</sub>C<sub>f</sub> + 1)<sup>2</sup>"))
    b.append(p("Bây giờ"))
    b.append(eq("0.05 = 1/((ωτ<sub>f</sub>)<sup>2</sup> + 1)"))
    b.append(p("hay"))
    b.append(eq("τ<sub>f</sub> = 0.0000731 sec"))
    b.append(p("Tỉ lệ biên độ trong trường hợp trên là"))
    b.append(eq("|e<sub>2</sub>/e<sub>0</sub>| = "
                "1/((2πf<sub>m</sub>τ<sub>f</sub>)<sup>2</sup> + 1) = 0.95"))
    b.append(p("Như vậy, ta thấy tỉ lệ biên độ từ ω = 0 đến ω = 3140 rad/sec "
               "gần như phẳng, tức là từ 1.0 đến 0.95. Vì thế, dạng sóng của "
               "quá độ được tái tạo trung thực."))
    b.append(p("Để xác định giá trị của R<sub>f</sub> và C<sub>f</sub>, ta "
               "dùng thực tế là mỗi công đoạn phải có trở kháng lớn gấp 10 "
               "lần công đoạn trước đó."))
    b.append(p("Máy hiện sóng có trở kháng đầu vào = 10<sup>6</sup> Ω. Do đó"))
    b.append(eq("10R<sub>f</sub> = 10<sup>5</sup> Ω"))
    b.append(p("hay"))
    b.append(eq("R<sub>f</sub> = 10<sup>4</sup> Ω"))
    b.append(p("Bây giờ"))
    b.append(eq("C<sub>f</sub>R<sub>f</sub> = 0.0000731"))
    b.append(p("hay"))
    b.append(eq("C<sub>f</sub> = (73 × 10<sup>−6</sup>)/10<sup>4</sup>"))
    b.append(eq("= 0.0073 μF"))
    b.append(p("Như vậy, ta có bộ lọc sau."))
    b.append(p("(c) Để xác định góc pha ta lấy"))
    b.append(eq("e<sub>2</sub>/e<sub>0</sub> (jω) = "
                "−tan<sup>−1</sup>[2ωτ<sub>f</sub>/"
                "(1 − ω<sup>2</sup>τ<sub>f</sub><sup>2</sup>)]"))
    b.append(eq("= −25.8°"))
    b.append(p("Góc pha này sẽ gây ra độ trễ (25.8)/(57.3 × 3140) = "
               "144 μs. (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("Trong Hình 5.27, một voltmet có trở kháng đầu vào hữu hạn "
               "R<sub>m</sub> được nối vào. Hãy tìm biểu thức của tần số mà "
               "tại đó dịch pha bằng không."))
    b.append(fig(6, F.fig_f2006()))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Phân tích mạch ta nhận thấy rằng"))
    b.append(eq("i<sub>p</sub>R<sub>p</sub> + L<sub>p</sub>Di<sub>p</sub> − "
                "(M<sub>1</sub> − M<sub>2</sub>)Di<sub>s</sub> − "
                "e<sub>ex</sub> = 0"))
    b.append(eq("(M<sub>1</sub> − M<sub>2</sub>)Di<sub>p</sub> + "
                "(2R<sub>s</sub> + R<sub>m</sub>)i<sub>s</sub> + "
                "2L<sub>s</sub>Di<sub>s</sub> = 0"))
    b.append(p("hay"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> (D) = "
                "R<sub>m</sub>(M<sub>2</sub> − M<sub>1</sub>)D/"
                "{[(M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>]D<sup>2</sup> + "
                "[L<sub>p</sub>(2R<sub>s</sub> + R<sub>m</sub>) + "
                "2L<sub>s</sub>R<sub>p</sub>]D + "
                "(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub>}"))
    b.append(p("hay"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> (s) = "
                "R<sub>m</sub>(M<sub>2</sub> − M<sub>1</sub>)s/"
                "{[(M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>]s<sup>2</sup> + "
                "[L<sub>p</sub>(2R<sub>s</sub> + R<sub>m</sub>) + "
                "2L<sub>s</sub>R<sub>p</sub>]s + "
                "(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub>}"))
    b.append(p("hay"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> (jω) = "
                "jωR<sub>m</sub>(M<sub>2</sub> − M<sub>1</sub>)/"
                "{jω[L<sub>p</sub>(2R<sub>s</sub> + R<sub>m</sub>) + "
                "2L<sub>s</sub>R<sub>p</sub>] + "
                "[(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub> − "
                "ω<sup>2</sup>(M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>]}"))
    b.append(p("Như vậy, ta thấy dịch pha bằng không là có thể khi"))
    b.append(eq("(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub> − "
                "ω<sup>2</sup>[(M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>] = 0"))
    b.append(p("hay"))
    b.append(eq("ω = √[(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub>/"
                "((M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>)]"))
    b.append(p("Tại tần số đó"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> (jω) = "
                "R<sub>m</sub>(M<sub>2</sub> − M<sub>1</sub>)/"
                "[L<sub>p</sub>(2R<sub>s</sub> + R<sub>m</sub>) + "
                "2L<sub>s</sub>R<sub>p</sub>]"))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("Hãy thiết kế bộ biến đổi vi sai tuyến tính (LVDT) dựa trên "
               "các dữ liệu sau."))
    b.append(p("Tần số nguồn: 10 kHz"))
    b.append(p("Chiều dài lõi (L<sub>a</sub>): 20 cm"))
    b.append(p("Khoảng cách lớn nhất của lõi từ vị trí không (x<sub>max</sub>): "
               "6 cm"))
    b.append(p("Sai số do tính phi tuyến (ε): 10%"))
    b.append(p("Suất điện động lớn nhất cảm ứng trong các cuộn thứ cấp "
               "(e<sub>o</sub>): 5 V"))
    b.append(p("Dòng trong cuộn sơ cấp khi suất điện động trong cuộn thứ cấp "
               "lớn nhất: 20 mA"))
    b.append(p("Giả sử số vòng dây của cuộn thứ cấp (N<sub>S</sub>) bằng bốn "
               "lần số vòng dây của cuộn sơ cấp (N<sub>P</sub>)."))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Suất điện động cảm ứng ròng e<sub>s</sub>(jω) của các cuộn "
               "thứ cấp được cho bởi"))
    b.append(eq("e<sub>s</sub>(jω) = jωI<sub>p</sub>"
                "[4πμ<sub>o</sub>N<sub>p</sub>N<sub>s</sub>px/"
                "(3s ln(r<sub>o</sub>/r<sub>i</sub>))]"
                "(1 − x<sup>2</sup>/(2p<sup>2</sup>))"))
    b.append(p("hay"))
    b.append(eq("|e<sub>s</sub>| = ω|I<sub>p</sub>|"
                "[4πμ<sub>o</sub>N<sub>p</sub>N<sub>s</sub>px/"
                "(3s ln(r<sub>o</sub>/r<sub>i</sub>))]"
                "(1 − x<sup>2</sup>/(2p<sup>2</sup>))  (2)"))
    b.append(p("Ta biết từ giáo trình rằng tỉ lệ r<sub>i</sub>/L<sub>a</sub> "
               "khoảng 0.05. Do đó bán kính trong của bộ LVDT là"))
    b.append(eq("0.05 × 20 = 1 cm"))
    b.append(p("Tỉ lệ r<sub>o</sub>/r<sub>i</sub> thay đổi giữa 2 và 8. Ta lấy "
               "r<sub>o</sub>/r<sub>i</sub> = 4. Khi đó bán kính ngoài của bộ "
               "LVDT bằng 4 cm. Chiều dài của cuộn sơ cấp là"))
    b.append(eq("p = x<sub>max</sub>/√(2ε)"))
    b.append(eq("= 6/√(2 × 0.1)"))
    b.append(eq("= 13.4 = 14 cm (giả sử)"))
    b.append(p("Chiều dài của cuộn thứ cấp là"))
    b.append(eq("s = p + x<sub>max</sub> = 20 cm"))
    b.append(p("Bây giờ, trong Phương trình (2) khi |e<sub>o</sub>| = 5 V,"))
    b.append(eq("|I<sub>p</sub>| = 20 mA"))
    b.append(p("Thay các giá trị của p, s, r<sub>o</sub>/r<sub>i</sub>, ω vào "
               "Phương trình (2) và lưu ý rằng suất điện động lớn nhất được "
               "cảm ứng tại khoảng cách lớn nhất từ vị trí không, ta tìm được"))
    b.append(eq("5 = [(6.28 × 10<sup>4</sup> × 20 × 10<sup>−3</sup> × 4π × "
                "(N<sub>p</sub>N<sub>s</sub>) × 4π × 10<sup>−7</sup> × 0.14 × "
                "0.06)/(3 × 0.20 × ln(4))] × "
                "[1 − (1/2)(0.06/0.14)<sup>2</sup>]"))
    b.append(p("Vì"))
    b.append(eq("μ<sub>o</sub> = độ thấm của không gian tự do = "
                "4π × 10<sup>−7</sup> H/m"))
    b.append(eq("= (6.28 × 12070 × 10<sup>−8</sup>)/4.2 × "
                "(N<sub>p</sub>N<sub>s</sub>)"))
    b.append(p("hay"))
    b.append(eq("N<sub>p</sub>N<sub>s</sub> = 27427"))
    b.append(p("hay"))
    b.append(eq("4N<sub>p</sub><sup>2</sup> = 27427  "
                "(vì N<sub>s</sub> = 4N<sub>p</sub> → Đã cho)"))
    b.append(p("hay"))
    b.append(eq("N<sub>p</sub><sup>2</sup> = 6856"))
    b.append(p("hay"))
    b.append(eq("N<sub>p</sub> ≈ 83"))
    b.append(p("Ta chọn N<sub>p</sub> = 85. Khi đó N<sub>s</sub> = 340. Như "
               "vậy, các thông số thiết kế đầy đủ của LVDT là"))
    b.append(eq("L<sub>a</sub> = 20 cm"))
    b.append(eq("r<sub>i</sub> = 1 cm"))
    b.append(eq("r<sub>o</sub> = 4 cm"))
    b.append(eq("p = 14 cm"))
    b.append(eq("s = 20 cm"))
    b.append(eq("N<sub>p</sub> = 85 vòng dây"))
    b.append(eq("N<sub>s</sub> = 340 vòng dây"))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("Chapter 5", "Chapter 5"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("In Fig. 5.26, let x<sub>i</sub> be a periodic motion with a "
               "significant frequency content up to 500 Hz and excitation "
               "frequency of 5000 Hz. The output signal obtained is passed "
               "through a low-pass filter and then to an oscilloscope with an "
               "input impedance of 10<sup>6</sup> Ω. It is desired that ripple "
               "due to higher frequencies should not be more than 5% of "
               "unfiltered value."))
    b.append(p("(a) Find the frequency range after the modulation process."))
    b.append(p("(b) Design a low-pass filter for the above application. Also "
               "calculate the value of R in Fig. 5.26."))
    b.append(p("(c) Calculate the time lag introduced due to the low-pass "
               "filter."))
    b.append(fig(5, F.fig_f2005()))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) The diode bridge shown in Fig. 5.26 acts as a "
               "phase-sensitive demodulator."))
    b.append(p("The frequency of the motion (f<sub>m</sub>) = 500 Hz"))
    b.append(p("The carrier frequency (f<sub>c</sub>) = 5000 Hz"))
    b.append(p("After the modulation process, other than the motion frequency "
               "we will have frequencies."))
    b.append(eq("2f<sub>c</sub> + f<sub>m</sub> = 10,500 Hz"))
    b.append(p("and"))
    b.append(eq("2f<sub>c</sub> − f<sub>m</sub> = 9,500 Hz"))
    b.append(p("Thus, it will be frequency range of operation."))
    b.append(p("(b) In order to design the low-pass filter we first need to "
               "choose the order of the filter that will give us our desired "
               "result. First we consider a first-order filter as shown in "
               "the following figure."))
    b.append(p("Now,"))
    b.append(eq("e<sub>1</sub>/e<sub>0</sub> (jω) = "
                "1/(jωR<sub>f</sub>C<sub>f</sub> + 1)"))
    b.append(p("It is given that ripples due to higher frequencies to be less "
               "than 5% of unfiltered value. For higher frequencies we "
               "consider 9,500 Hz and above. Therefore"))
    b.append(eq("0.05 = 1/√(ω<sup>2</sup>τ<sub>f</sub><sup>2</sup> + 1)"))
    b.append(p("where τ<sub>f</sub> = R<sub>f</sub>C<sub>f</sub> and ω = "
               "2π × 9,500. Now τ<sub>f</sub> = 0.0003348 sec. For this "
               "τ<sub>f</sub> we have the amplitude ratio as"))
    b.append(eq("|e<sub>1</sub>/e<sub>0</sub>| = "
                "1/√((2πf<sub>m</sub>τ<sub>f</sub>)<sup>2</sup> + 1) = 0.69"))
    b.append(p("Thus, we see that the higher frequency portion of x<sub>i</sub> "
               "will be distorted considerably. So, a first-order filter will "
               "not serve our purpose."))
    b.append(p("Now, we go for a second-order filter as shown in figure below."))
    b.append(eq("e<sub>2</sub>/e<sub>0</sub> (jω) = "
                "1/√(jωR<sub>f</sub>C<sub>f</sub> + 1)<sup>2</sup>"))
    b.append(p("Now"))
    b.append(eq("0.05 = 1/((ωτ<sub>f</sub>)<sup>2</sup> + 1)"))
    b.append(p("or"))
    b.append(eq("τ<sub>f</sub> = 0.0000731 sec"))
    b.append(p("The amplitude ratio for the above case is"))
    b.append(eq("|e<sub>2</sub>/e<sub>0</sub>| = "
                "1/((2πf<sub>m</sub>τ<sub>f</sub>)<sup>2</sup> + 1) = 0.95"))
    b.append(p("Thus, we see that the amplitude ratio from ω = 0 to ω = 3140 "
               "rad/sec is nearly flat, that is, from 1.0 to 0.95. Hence, the "
               "waveform of the transient will be faithfully reproduced."))
    b.append(p("In order to determine the values of R<sub>f</sub> and "
               "C<sub>f</sub> we use the fact that each stage in the process "
               "must have an impedance 10 times more than that of the previous "
               "stage."))
    b.append(p("The oscilloscope has an input impedance = 10<sup>6</sup> Ω. "
               "Therefore"))
    b.append(eq("10R<sub>f</sub> = 10<sup>5</sup> Ω"))
    b.append(p("or"))
    b.append(eq("R<sub>f</sub> = 10<sup>4</sup> Ω"))
    b.append(p("Now"))
    b.append(eq("C<sub>f</sub>R<sub>f</sub> = 0.0000731"))
    b.append(p("or"))
    b.append(eq("C<sub>f</sub> = (73 × 10<sup>−6</sup>)/10<sup>4</sup>"))
    b.append(eq("= 0.0073 μF"))
    b.append(p("Thus, we have the following filter."))
    b.append(p("(c) To determine the phase angle we take"))
    b.append(eq("e<sub>2</sub>/e<sub>0</sub> (jω) = "
                "−tan<sup>−1</sup>[2ωτ<sub>f</sub>/"
                "(1 − ω<sup>2</sup>τ<sub>f</sub><sup>2</sup>)]"))
    b.append(eq("= −25.8°"))
    b.append(p("This phase angle will introduce a delay of (25.8)/(57.3 × "
               "3140) = 144 μs. (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("In Fig. 5.27, a voltmeter with a finite input impedance "
               "R<sub>m</sub> is connected. Find the expression for frequency "
               "at which the phase shift will be zero."))
    b.append(fig(6, F.fig_f2006()))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Analysing the circuit we observe that"))
    b.append(eq("i<sub>p</sub>R<sub>p</sub> + L<sub>p</sub>Di<sub>p</sub> − "
                "(M<sub>1</sub> − M<sub>2</sub>)Di<sub>s</sub> − "
                "e<sub>ex</sub> = 0"))
    b.append(eq("(M<sub>1</sub> − M<sub>2</sub>)Di<sub>p</sub> + "
                "(2R<sub>s</sub> + R<sub>m</sub>)i<sub>s</sub> + "
                "2L<sub>s</sub>Di<sub>s</sub> = 0"))
    b.append(p("or"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> (D) = "
                "R<sub>m</sub>(M<sub>2</sub> − M<sub>1</sub>)D/"
                "{[(M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>]D<sup>2</sup> + "
                "[L<sub>p</sub>(2R<sub>s</sub> + R<sub>m</sub>) + "
                "2L<sub>s</sub>R<sub>p</sub>]D + "
                "(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub>}"))
    b.append(p("or"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> (s) = "
                "R<sub>m</sub>(M<sub>2</sub> − M<sub>1</sub>)s/"
                "{[(M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>]s<sup>2</sup> + "
                "[L<sub>p</sub>(2R<sub>s</sub> + R<sub>m</sub>) + "
                "2L<sub>s</sub>R<sub>p</sub>]s + "
                "(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub>}"))
    b.append(p("or"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> (jω) = "
                "jωR<sub>m</sub>(M<sub>2</sub> − M<sub>1</sub>)/"
                "{jω[L<sub>p</sub>(2R<sub>s</sub> + R<sub>m</sub>) + "
                "2L<sub>s</sub>R<sub>p</sub>] + "
                "[(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub> − "
                "ω<sup>2</sup>(M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>]}"))
    b.append(p("Thus, we see that zero phase shift is possible when"))
    b.append(eq("(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub> − "
                "ω<sup>2</sup>[(M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>] = 0"))
    b.append(p("or"))
    b.append(eq("ω = √[(2R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub>/"
                "((M<sub>1</sub> − M<sub>2</sub>)<sup>2</sup> + "
                "2L<sub>p</sub>L<sub>s</sub>)]"))
    b.append(p("At that frequency"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> (jω) = "
                "R<sub>m</sub>(M<sub>2</sub> − M<sub>1</sub>)/"
                "[L<sub>p</sub>(2R<sub>s</sub> + R<sub>m</sub>) + "
                "2L<sub>s</sub>R<sub>p</sub>]"))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("Design a linear variable differential transformer (LVDT) "
               "based on the following details."))
    b.append(p("Supply frequency: 10 kHz"))
    b.append(p("Length of the core (L<sub>a</sub>): 20 cm"))
    b.append(p("Maximum distance of the core from null position "
               "(x<sub>max</sub>): 6 cm"))
    b.append(p("Error introduced due to non-linearity (ε): 10%"))
    b.append(p("Maximum emf induced in the secondary coils (e<sub>o</sub>): "
               "5 V"))
    b.append(p("Current in the primary for maximum emf in the secondary: "
               "20 mA"))
    b.append(p("Assume number of turns in secondary (N<sub>S</sub>) to be four "
               "times the number of turns in primary (N<sub>P</sub>)."))
    b.append(p("<b>Solution:</b>"))
    b.append(p("The net induced emf e<sub>s</sub>(jω) of the secondary coils "
               "is given by"))
    b.append(eq("e<sub>s</sub>(jω) = jωI<sub>p</sub>"
                "[4πμ<sub>o</sub>N<sub>p</sub>N<sub>s</sub>px/"
                "(3s ln(r<sub>o</sub>/r<sub>i</sub>))]"
                "(1 − x<sup>2</sup>/(2p<sup>2</sup>))"))
    b.append(p("or"))
    b.append(eq("|e<sub>s</sub>| = ω|I<sub>p</sub>|"
                "[4πμ<sub>o</sub>N<sub>p</sub>N<sub>s</sub>px/"
                "(3s ln(r<sub>o</sub>/r<sub>i</sub>))]"
                "(1 − x<sup>2</sup>/(2p<sup>2</sup>))  (2)"))
    b.append(p("We know from text that ratio of r<sub>i</sub>/L<sub>a</sub> is "
               "about 0.05. Therefore the inner radius of LVDT assembly is"))
    b.append(eq("0.05 × 20 = 1 cm"))
    b.append(p("The ratio of r<sub>o</sub>/r<sub>i</sub> varies between 2 and "
               "8. Let us take r<sub>o</sub>/r<sub>i</sub> = 4. Then outer "
               "radius of LVDT assembly equals 4 cm. The length of primary "
               "winding is"))
    b.append(eq("p = x<sub>max</sub>/√(2ε)"))
    b.append(eq("= 6/√(2 × 0.1)"))
    b.append(eq("= 13.4 = 14 cm (say)"))
    b.append(p("The length of secondary winding is"))
    b.append(eq("s = p + x<sub>max</sub> = 20 cm"))
    b.append(p("Now, in Eq. (2) when |e<sub>o</sub>| = 5 V,"))
    b.append(eq("|I<sub>p</sub>| = 20 mA"))
    b.append(p("Putting the values of p, s, r<sub>o</sub>/r<sub>i</sub>, ω in "
               "Eq. (2) and noting that maximum emf is induced at maximum "
               "distance from null position, we find"))
    b.append(eq("5 = [(6.28 × 10<sup>4</sup> × 20 × 10<sup>−3</sup> × 4π × "
                "(N<sub>p</sub>N<sub>s</sub>) × 4π × 10<sup>−7</sup> × 0.14 × "
                "0.06)/(3 × 0.20 × ln(4))] × "
                "[1 − (1/2)(0.06/0.14)<sup>2</sup>]"))
    b.append(p("As"))
    b.append(eq("μ<sub>o</sub> = permeability of free space = "
                "4π × 10<sup>−7</sup> H/m"))
    b.append(eq("= (6.28 × 12070 × 10<sup>−8</sup>)/4.2 × "
                "(N<sub>p</sub>N<sub>s</sub>)"))
    b.append(p("or"))
    b.append(eq("N<sub>p</sub>N<sub>s</sub> = 27427"))
    b.append(p("or"))
    b.append(eq("4N<sub>p</sub><sup>2</sup> = 27427  "
                "(as N<sub>s</sub> = 4N<sub>p</sub> → Given)"))
    b.append(p("or"))
    b.append(eq("N<sub>p</sub><sup>2</sup> = 6856"))
    b.append(p("or"))
    b.append(eq("N<sub>p</sub> ≈ 83"))
    b.append(p("We take N<sub>p</sub> = 85. Then N<sub>s</sub> = 340. Thus, the "
               "complete design parameters for the LVDT are"))
    b.append(eq("L<sub>a</sub> = 20 cm"))
    b.append(eq("r<sub>i</sub> = 1 cm"))
    b.append(eq("r<sub>o</sub> = 4 cm"))
    b.append(eq("p = 14 cm"))
    b.append(eq("s = 20 cm"))
    b.append(eq("N<sub>p</sub> = 85 turns"))
    b.append(eq("N<sub>s</sub> = 340 turns"))
    return "".join(b)
