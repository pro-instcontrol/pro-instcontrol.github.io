# -*- coding: utf-8 -*-
"""FII Unit 20B - Solutions to Problems, Chapter 4."""
from fii_common import h4, p, eq, fig

import fiifig20 as F


def body_vi():
    b = []
    b.append(h4("Chương 4", "Chapter 4"))

    b.append(p("<b>Problem 1</b>"))
    b.append(fig(2, F.fig_f2002()))
    b.append(p("Dựa vào Hình 4.18, hãy trả lời các câu hỏi sau:"))
    b.append(p("(a) Xác định độ nhạy của cầu đo đối với x nhỏ (&lt; 0.1)."))
    b.append(p("(b) Xác định tính tuyến tính của điện áp đầu ra theo x khi x lớn."))
    b.append(fig(3, F.fig_f2003()))
    b.append(p("(c) Điều gì xảy ra với tính tuyến tính và độ nhạy khi dùng mạch "
               "trong Hình 4.19 thay vì dùng mạch điều hòa tín hiệu cầu "
               "Wheatstone?"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) Ta có"))
    b.append(eq("e<sub>A</sub> = (2/3)E<sub>ex</sub>"))
    b.append(eq("e<sub>B</sub> = [2(1 + x)/(3 + 2x)]E<sub>ex</sub>"))
    b.append(p("Do đó"))
    b.append(eq("e<sub>o</sub> = [2/3 − 2(1 + x)/(3 + 2x)]E<sub>ex</sub>"))
    b.append(p("hay"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = "
                "(1/3)[(6 + 4x − 6 − 6x)/(3 + 2x)]"))
    b.append(eq("= −2x/[3(3 + 2x)] = −(2/3)x/{3[1 + (2/3)x]}"))
    b.append(p("Khi x nhỏ"))
    b.append(eq("|e<sub>o</sub>/E<sub>ex</sub>| = (2/9)x"))
    b.append(eq("Sensitivity = |e<sub>o</sub>/E<sub>ex</sub>|/x = 2/9"))
    b.append(p("(b) Khi x lớn,"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = −(2/9)x/[1 + (2/3)x] = "
                "Kx/[1 + (2/3)x]"))
    b.append(p("với K = −2/9."))
    b.append(p("Bằng cách đặt x = 1 (là giá trị lớn so với x &lt; 0.1) ta được"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = (3/5)K"))
    b.append(p("Đường thẳng đi qua (0, 0) và điểm (2/3 K, 1) trên đường cong "
               "e<sub>o</sub>/E<sub>ex</sub> theo x được cho bởi"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = (3/5)Kx"))
    b.append(p("hay"))
    b.append(eq("e<sub>o</sub> = (3/5)K<sub>1</sub>x  "
                "(với K<sub>1</sub> = KE<sub>ex</sub> = hằng số)"))
    b.append(p("Nhưng giá trị thực tế của điện áp đầu ra là"))
    b.append(eq("e<sub>o</sub>′ = K<sub>1</sub>x/[1 + (2/3)x]"))
    b.append(p("Do đó điện áp sai số là"))
    b.append(eq("Δe<sub>o</sub> = K<sub>1</sub>x[3/5 − 3/(3 + 2x)]"))
    b.append(eq("= 3K<sub>1</sub>x[(3 + 2x − 5)/{5(3 + 2x)}]"))
    b.append(eq("= 3K<sub>1</sub>x(2x − 2)/[5(3 + 2x)]"))
    b.append(p("Để xem sai số lớn nhất theo x, ta lấy đạo hàm của "
               "Δe<sub>o</sub>. Do đó"))
    b.append(eq("∂Δe<sub>o</sub>/∂x = ∂/∂x[3K<sub>1</sub>/5 · "
                "(2x<sup>2</sup> − 2x)/(3 + 2x)]"))
    b.append(eq("= ∂/∂x[3K<sub>1</sub>/5 · "
                "(2x<sup>2</sup> + 3x − 5x − 7.5 + 7.5)/(3 + 2x)]"))
    b.append(eq("= 3K<sub>1</sub>/5 · ∂/∂x[x − 2.5 + 7.5/(3 + 2x)]"))
    b.append(p("hay"))
    b.append(eq("∂Δe<sub>o</sub>/∂x = 3K<sub>1</sub>/5 "
                "[1 − 15/(3 + 2x)<sup>2</sup>]"))
    b.append(p("Vì vậy, để Δe<sub>o</sub> đạt giá trị lớn nhất ta có"))
    b.append(eq("(3 + 2x)<sup>2</sup> = 15"))
    b.append(p("hay"))
    b.append(eq("x = (√15 − 3)/2 = 0.436"))
    b.append(p("Suy ra"))
    b.append(eq("Δe<sub>o max</sub> = 3K<sub>1</sub>/5 "
                "[(2 × 0.436 − 2)/(3 + 2 × 0.436)]"))
    b.append(eq("= −0.127 × 3K<sub>1</sub>/5"))
    b.append(p("Do đó"))
    b.append(eq("Linearity = Max Shift/Full-scale deflection × 100"))
    b.append(p("Ở đây ta đã giả sử độ lệch toàn thang là 3K<sub>1</sub>/5. "
               "Vì vậy"))
    b.append(eq("Linearity = −0.127 × 3K<sub>1</sub>/5/(3K<sub>1</sub>/5) "
                "× 100 = −12.7% (Answer)"))
    b.append(p("(c) Bây giờ ta dùng một op-amp thay cho mạch cầu Wheatstone."))
    b.append(p("Điện áp tại điểm A"))
    b.append(eq("e<sub>A</sub> = (2/3)E<sub>ex</sub>"))
    b.append(p("Bây giờ áp dụng KCL tại nút A, ta được"))
    b.append(eq("(E<sub>ex</sub> − e<sub>A</sub>)/R = "
                "(e<sub>A</sub> − e<sub>o</sub>)/[2R(1 + x)]"))
    b.append(p("hay"))
    b.append(eq("E<sub>ex</sub> − (2/3)E<sub>ex</sub> = "
                "[(2/3)E<sub>ex</sub> − e<sub>o</sub>]/[2(1 + x)]"))
    b.append(eq("(1/3)E<sub>ex</sub> = (1/3)E<sub>ex</sub>/(1 + x) − "
                "(1/2)e<sub>o</sub>/(1 + x)"))
    b.append(eq("(1/3)E<sub>ex</sub>[1 − 1/(1 + x)] = "
                "−(1/2)e<sub>o</sub>/(1 + x)"))
    b.append(eq("[(1/3)E<sub>ex</sub>]x = −(1/2)e<sub>o</sub>"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = −(2/3)x"))
    b.append(eq("|e<sub>o</sub>/E<sub>ex</sub>| = (2/3)x"))
    b.append(p("Do đó,"))
    b.append(eq("Sensitivity = |e<sub>o</sub>/E<sub>ex</sub>|/x = 2/3"))
    b.append(p("Ta thấy độ nhạy đã được cải thiện so với trường hợp trước. "
               "Ta cũng thấy đầu ra cuối cùng cũng tuyến tính theo x. Do đó, "
               "mạch trên là một cải tiến so với cầu Wheatstone."))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("Cần một đầu dò nhiệt độ điện trở (RTD) để đo nhiệt độ chính "
               "xác trong dải nhiệt độ từ 75°C đến 125°C với độ phân giải "
               "0.5°C. Điện áp đầu ra của hệ thống đo thay đổi từ 0 đến 5 V. "
               "Hãy thiết kế mạch điều hòa tín hiệu cho ứng dụng này."))
    b.append(p("Dữ liệu cho:"))
    b.append(p("α của RTD = 0.002/°C"))
    b.append(p("Điện trở của RTD = 350 Ω ở 25°C"))
    b.append(p("P<sub>D</sub> = 30 mW/°C"))
    b.append(p("<b>Solution:</b> Mạch điều hòa tín hiệu phải cho 0 V ở 75°C "
               "và 5 V ở 125°C. Vì vậy, ta dùng cầu Wheatstone cùng với một "
               "bộ khuếch đại đo lường."))
    b.append(p("Cầu Wheatstone cần thiết để cho đầu ra 0 V ở 75°C. Đầu ra của "
               "cầu Wheatstone sẽ rất nhỏ, do đó bộ khuếch đại đo lường được "
               "sử dụng. Mạch sau được đề xuất."))
    b.append(p("Một điện trở biến đổi R2 là cần thiết để cầu luôn cân bằng ở "
               "75°C. Ta lấy Eex = 10 V. Gọi RTo là điện trở của RTD ở 25°C "
               "và RT là điện trở của RTD. Khi đó"))
    b.append(eq("R<sub>T</sub> = R<sub>To</sub>(1 + αΔT)"))
    b.append(p("Do đó"))
    b.append(eq("R<sub>T</sub>|75°C = 350(1 + 0.002 × 50) = 385 Ω"))
    b.append(p("Để giữ cầu cân bằng ở 75°C, R2 được chỉnh thành 385 Ω. Bây "
               "giờ, ta cần có độ phân giải 0.5°C. Do đó, đầu ra eo phải "
               "thay đổi 0.05 V cho mỗi lần nhiệt độ thay đổi 0.5°C."))
    b.append(p("Bây giờ có thể phát sinh sai số do tự gia nhiệt của RTD. Để "
               "đảm bảo không xảy ra điều đó, ta chọn độ thay đổi nhiệt độ do "
               "tự gia nhiệt bằng 10% độ phân giải đã cho. Do đó"))
    b.append(p("ΔT (đối với tự gia nhiệt) = 0.05°C"))
    b.append(p("Ta biết rằng"))
    b.append(eq("ΔT = P/P<sub>D</sub>"))
    b.append(p("trong đó P là công suất tiêu thụ trong RTD (Watt) và "
               "P<sub>D</sub> là hằng số tản nhiệt của RTD (Watt/°C). Do đó "
               "công suất tiêu thụ tối đa cho phép trong RTD là"))
    b.append(eq("P = ΔT P<sub>D</sub> = 0.0015 Watt"))
    b.append(p("bằng tổn hao I<sup>2</sup>R<sub>T</sub>. Điều này cho"))
    b.append(eq("I<sup>2</sup>R<sub>T</sub> = 0.0015"))
    b.append(p("Điện trở ở 75°C = 385 Ω, hay"))
    b.append(eq("I = 0.00197 A ≈ 0.002 A"))
    b.append(p("Bây giờ từ mạch cầu Wheatstone ta thấy rằng"))
    b.append(eq("I(R<sub>T</sub> + R<sub>1</sub>) = 10 V"))
    b.append(p("hay"))
    b.append(eq("R<sub>T</sub> + R<sub>1</sub> = 5000"))
    b.append(p("hay"))
    b.append(eq("R<sub>1</sub> = 4615 Ω"))
    b.append(p("Ta chọn một giá trị điện trở tiêu chuẩn là 4700 Ω. Tức là"))
    b.append(eq("R<sub>1</sub> = 4700 Ω"))
    b.append(p("Khi nhiệt độ tăng, giá trị điện trở tăng nhưng điều đó vẫn "
               "không gây ra nhiều sai số. Bây giờ, lại từ mạch cầu Wheatstone "
               "ta thấy rằng"))
    b.append(eq("e<sub>A</sub> = [(385 + x)/5085 − 385/5085] × 10"))
    b.append(p("trong đó x là sự thay đổi điện trở của RTD. Vì x rất nhỏ so "
               "với 5085 Ω, ta có thể viết"))
    b.append(eq("e<sub>A</sub> = [385/5085 + x/5085 − 385/5085] × 10"))
    b.append(eq("= 10x/5085"))
    b.append(p("Bây giờ,"))
    b.append(eq("e<sub>o</sub> = Ke<sub>A</sub>"))
    b.append(p("trong đó K là hệ số khuếch đại của bộ khuếch đại đo lường. "
               "Bây giờ"))
    b.append(p("(a) e<sub>o</sub> = 0.05 V cho sự thay đổi 0.5°C của nhiệt độ."))
    b.append(p("(b) x = 0.35 Ω cho sự thay đổi 0.5°C của nhiệt độ."))
    b.append(p("Do đó K = 72.64. Vì vậy, hệ số khuếch đại của bộ khuếch đại "
               "đo lường phải được chỉnh thành 72.64."))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("Tìm quan hệ giữa nhiệt độ và điện áp đầu ra của một nhiệt trở "
               "khi dùng các kỹ thuật tuyến tính hóa sau."))
    b.append(p("(a) Dùng một điện trở mắc song song với nhiệt trở."))
    b.append(p("(b) Dùng một nhiệt trở trong cầu Wheatstone."))
    b.append(p("<b>Solution:</b> Ta biết rằng"))
    b.append(eq("R = R<sub>0</sub> exp{β(1/T − 1/T<sub>0</sub>)}"))
    b.append(p("Đặt"))
    b.append(eq("T = T<sub>0</sub> + ΔT"))
    b.append(p("hay"))
    b.append(eq("R = R<sub>0</sub> e<sup>β[(1/(T<sub>0</sub>+ΔT)) − "
                "(1/T<sub>0</sub>)]</sup>"))
    b.append(eq("= R<sub>0</sub> e<sup>−βΔT/(T<sub>0</sub>²)</sup>"))
    b.append(eq("= R<sub>0</sub> e<sup>−x</sup>"))
    b.append(p("trong đó"))
    b.append(eq("x = βΔT/T<sub>0</sub><sup>2</sup>"))
    b.append(p("(a) Dùng điện trở song song: Để có đầu ra tuyến tính, điện trở "
               "song song dùng phải có giá trị bằng giá trị của nhiệt trở ở "
               "nhiệt độ T<sub>0</sub>."))
    b.append(p("Do đó, điện trở tương đương (R<sub>eq</sub>) là"))
    b.append(eq("R<sub>eq</sub> = R<sub>T</sub>R<sub>0</sub>/"
                "(R<sub>T</sub> + R<sub>0</sub>) = "
                "R<sub>0</sub><sup>2</sup>e<sup>−x</sup>/"
                "[R<sub>0</sub>(1 + e<sup>−x</sup>)] = "
                "R<sub>0</sub> · 1/(1 + e<sup>x</sup>)"))
    b.append(p("Do đó"))
    b.append(eq("R<sub>eq</sub> = R<sub>0</sub>(1 + e<sup>x</sup>)<sup>−1</sup>"))
    b.append(p("Bây giờ"))
    b.append(eq("e<sup>x</sup> = 1 + x + x<sup>2</sup>/2 + …"))
    b.append(p("Do đó"))
    b.append(eq("(1 + e<sup>x</sup>) = 2 + x + (x<sup>2</sup>/2) + "
                "(x<sup>3</sup>/6) + …"))
    b.append(p("Dùng phương pháp chia dài, ta tìm giá trị của "
               "(1 + e<sup>x</sup>)<sup>−1</sup>"))
    b.append(eq("(1 + e<sup>x</sup>)<sup>−1</sup> = 1/2 − x/4 + "
                "x<sup>3</sup>/48 − …"))
    b.append(p("Do đó"))
    b.append(eq("R<sub>eq</sub> = R<sub>0</sub>(1/2 − x/4 + "
                "x<sup>3</sup>/48 − …)"))
    b.append(p("Bây giờ, x = βΔT/T<sub>0</sub><sup>2</sup> là một giá trị rất "
               "nhỏ. Do đó x<sup>3</sup>/48 và các số hạng bậc cao hơn trở "
               "nên không đáng kể. Vì vậy, ta thấy có quan hệ gần như tuyến "
               "tính giữa điện trở R<sub>eq</sub> và sự thay đổi nhiệt độ ΔT."))
    b.append(p("(b) Trong sơ đồ này, tất cả các điện trở đều được làm bằng "
               "với điện trở của nhiệt trở R<sub>0</sub> ở nhiệt độ T<sub>0</sub>."))
    b.append(p("Từ mạch ta thấy rằng"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = "
                "[1/2 − R<sub>0</sub>(e<sup>−x</sup>)/"
                "R<sub>0</sub>(1 + e<sup>−x</sup>)]"))
    b.append(p("hay"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = "
                "(1 + e<sup>−x</sup> − 2e<sup>−x</sup>)/(1 + e<sup>−x</sup>)"))
    b.append(eq("= −[(e<sup>−x</sup> − 1)/(e<sup>−x</sup> + 1)] = "
                "[(e<sup>x</sup> − 1)/(e<sup>x</sup> + 1)]"))
    b.append(eq("e<sup>x</sup> − 1 = x + x<sup>2</sup>/2 + "
                "x<sup>3</sup>/6 + …"))
    b.append(eq("e<sup>x</sup> + 1 = 2 + x + x<sup>2</sup>/2 + "
                "x<sup>3</sup>/6 + …"))
    b.append(p("Bằng phép chia dài ta được"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = x/2 − x<sup>3</sup>/24 + …"))
    b.append(p("Vì vậy, ta thấy rằng khi dùng cầu Wheatstone, quan hệ giữa "
               "điện áp đầu ra và sự thay đổi nhiệt độ phần lớn là tuyến tính."))

    b.append(p("<b>Problem 4</b>"))
    b.append(p("Một cặp nhiệt điện loại K được dùng để đo một dải nhiệt độ "
               "nhất định. Mạch điều hòa tín hiệu được đặt cách xa nơi đo. "
               "Hãy thiết kế mạch điều hòa tín hiệu có xét đến nhiễu cũng như "
               "bù mối nối lạnh. Hãy dùng một nhiệt trở để bù mối nối lạnh."))
    b.append(p("<b>Solution:</b> Vì mạch điều hòa tín hiệu được đặt cách xa "
               "nơi đo, ta cần cáp bù. Ở đây, ta dùng cặp nhiệt điện loại K "
               "hay chromel–alumel. Do đó, ta có thể dùng copper–constantan "
               "làm cáp bù."))
    b.append(p("Bây giờ, một cặp nhiệt điện là bộ chuyển đổi chủ động và cho "
               "đầu ra chỉ vài millivolt. Vì vậy, nó rất dễ bị nhiễu. Nhiễu "
               "cũng có thể được đưa vào mạch điều hòa tín hiệu từ đường dây "
               "điện. Để loại bỏ điều này, ta có thể dùng một tụ điện giữa "
               "nguồn cấp và mạch. Nhiễu cũng được đưa vào bởi (a) Ghép điện "
               "dung. (b) Từ trường. Để loại bỏ điều này, ta có thể dùng cáp "
               "xoắn đôi được che chắn với lớp chắn nối đất. Tín hiệu sau đó "
               "đi qua bộ lọc thông thấp trước khi đưa vào bộ khuếch đại. "
               "Vì vậy ta có mạch sau."))
    b.append(p("Cần dùng một bộ khuếch đại đo lường có tỉ số loại bỏ chế độ "
               "chung (CMRR) cao, để mọi tín hiệu chế độ chung (nhiễu) được "
               "suy giảm."))
    b.append(p("Bây giờ để bù mối nối lạnh, ta dùng một nhiệt trở. Vì nhiệt "
               "trở là thiết bị phi tuyến, ta cần dùng kỹ thuật tuyến tính "
               "hóa. Tín hiệu này sau đó đi qua một bộ khuếch đại để làm cho "
               "độ nhạy của các Hình A và B giống nhau nhằm xử lý mọi dao "
               "động nhiệt độ môi trường."))
    b.append(p("Mạch bù mối nối lạnh phải được đặt gần nhiệt độ của mối nối "
               "chuẩn để mọi dao động nhiệt độ của mối nối chuẩn có thể được "
               "phát hiện và xử lý. Lý tưởng nhất là chúng nằm trong cùng một "
               "khối đẳng nhiệt. Toàn bộ mạch được thể hiện trong Hình C."))
    b.append(p("Một mạch chiết áp đơn giản như trong Hình 4.22 được dùng để "
               "đo suất điện động của một cặp nhiệt điện sắt–constantan. Một "
               "điện áp cố định 1.215 V được đặt qua các điểm A và B. Dòng "
               "điện 3 mA chạy qua các điện trở. Dải biến đổi nhiệt độ là từ "
               "150°C đến 650°C. Hãy tìm các giá trị của R1, R2 và RG cho "
               "nhiệt độ môi trường 25°C."))
    b.append(p("Dữ liệu cho:"))
    b.append(p("emf ở 25°C = 1.022 mV"))
    b.append(p("emf ở 150°C = 14.682 mV"))
    b.append(p("emf ở 650°C = 53.512 mV"))
    b.append(p("<b>Solution:</b> Dòng điện bằng 3 mA. Bây giờ"))
    b.append(eq("i = E<sub>standard</sub>/(R<sub>1</sub> + R<sub>2</sub> + "
                "R<sub>G</sub>)"))
    b.append(p("hay"))
    b.append(eq("R<sub>1</sub> + R<sub>2</sub> + R<sub>G</sub> = 405 Ω"))
    b.append(p("Điện áp đo được ở 150°C là"))
    b.append(eq("emf at 150°C − emf at 25°C = 13.66 mV"))
    b.append(p("Tương tự, điện áp đo được ở 650°C là"))
    b.append(eq("emf at 650°C − emf at 25°C = 52.49 mV"))
    b.append(fig(4, F.fig_f2004()))
    b.append(p("Ở 150°C, từ mạch ta thấy rằng"))
    b.append(eq("R<sub>1</sub> × Current = Measured voltage at 150°C"))
    b.append(p("hay"))
    b.append(eq("R<sub>1</sub> = 13.66/3 = 4.55 Ω"))
    b.append(p("Tương tự ở 650°C"))
    b.append(eq("R<sub>1</sub> + R<sub>G</sub> = 17.496 Ω"))
    b.append(p("hay"))
    b.append(eq("R<sub>G</sub> = 12.95 Ω"))
    b.append(p("Do đó"))
    b.append(eq("R<sub>2</sub> = 405 − (R<sub>1</sub> + R<sub>G</sub>) = "
                "387.5 Ω"))
    b.append(p("Giải ra ta được"))
    b.append(eq("R<sub>1</sub> = 4.55 Ω; R<sub>2</sub> = 387.5 Ω; "
                "R<sub>G</sub> = 12.95 Ω (Answer)"))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("Chapter 4", "Chapter 4"))

    b.append(p("<b>Problem 1</b>"))
    b.append(fig(2, F.fig_f2002()))
    b.append(p("Based on Fig. 4.18 answer the following questions:"))
    b.append(p("(a) Determine the sensitivity of the bridge for small x "
               "(&lt; 0.1)."))
    b.append(p("(b) Determine the linearity of the output voltage with "
               "respect to x when x is large."))
    b.append(fig(3, F.fig_f2003()))
    b.append(p("(c) What happens to the linearity and sensitivity when the "
               "circuit in Fig. 4.19 is used instead of using the Wheatstone "
               "bridge signal conditioning circuit?"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) We have"))
    b.append(eq("e<sub>A</sub> = (2/3)E<sub>ex</sub>"))
    b.append(eq("e<sub>B</sub> = [2(1 + x)/(3 + 2x)]E<sub>ex</sub>"))
    b.append(p("Therefore"))
    b.append(eq("e<sub>o</sub> = [2/3 − 2(1 + x)/(3 + 2x)]E<sub>ex</sub>"))
    b.append(p("or"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = "
                "(1/3)[(6 + 4x − 6 − 6x)/(3 + 2x)]"))
    b.append(eq("= −2x/[3(3 + 2x)] = −(2/3)x/{3[1 + (2/3)x]}"))
    b.append(p("When x is small"))
    b.append(eq("|e<sub>o</sub>/E<sub>ex</sub>| = (2/9)x"))
    b.append(eq("Sensitivity = |e<sub>o</sub>/E<sub>ex</sub>|/x = 2/9"))
    b.append(p("(b) When x is large,"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = −(2/9)x/[1 + (2/3)x] = "
                "Kx/[1 + (2/3)x]"))
    b.append(p("where K = −2/9."))
    b.append(p("By putting x = 1 (which is a large value compared to x "
               "&lt; 0.1) we get"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = (3/5)K"))
    b.append(p("The straight line passing through (0, 0) and the pt "
               "(2/3 K, 1) in a e<sub>o</sub>/E<sub>ex</sub> versus x curve "
               "is given by"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = (3/5)Kx"))
    b.append(p("or"))
    b.append(eq("e<sub>o</sub> = (3/5)K<sub>1</sub>x  "
                "(where K<sub>1</sub> = KE<sub>ex</sub> = constant)"))
    b.append(p("But the actual value of the output voltage e<sub>o</sub>′ is"))
    b.append(eq("e<sub>o</sub>′ = K<sub>1</sub>x/[1 + (2/3)x]"))
    b.append(p("Therefore the error voltage is"))
    b.append(eq("Δe<sub>o</sub> = K<sub>1</sub>x[3/5 − 3/(3 + 2x)]"))
    b.append(eq("= 3K<sub>1</sub>x[(3 + 2x − 5)/{5(3 + 2x)}]"))
    b.append(eq("= 3K<sub>1</sub>x(2x − 2)/[5(3 + 2x)]"))
    b.append(p("To see where the error is maximum with respect to x we "
               "differentiate Δe<sub>o</sub>. Therefore"))
    b.append(eq("∂Δe<sub>o</sub>/∂x = ∂/∂x[3K<sub>1</sub>/5 · "
                "(2x<sup>2</sup> − 2x)/(3 + 2x)]"))
    b.append(eq("= ∂/∂x[3K<sub>1</sub>/5 · "
                "(2x<sup>2</sup> + 3x − 5x − 7.5 + 7.5)/(3 + 2x)]"))
    b.append(eq("= 3K<sub>1</sub>/5 · ∂/∂x[x − 2.5 + 7.5/(3 + 2x)]"))
    b.append(p("or"))
    b.append(eq("∂Δe<sub>o</sub>/∂x = 3K<sub>1</sub>/5 "
                "[1 − 15/(3 + 2x)<sup>2</sup>]"))
    b.append(p("Therefore for maximum value of Δe<sub>o</sub> we get"))
    b.append(eq("(3 + 2x)<sup>2</sup> = 15"))
    b.append(p("or"))
    b.append(eq("x = (√15 − 3)/2 = 0.436"))
    b.append(p("Hence"))
    b.append(eq("Δe<sub>o max</sub> = 3K<sub>1</sub>/5 "
                "[(2 × 0.436 − 2)/(3 + 2 × 0.436)]"))
    b.append(eq("= −0.127 × 3K<sub>1</sub>/5"))
    b.append(p("Therefore"))
    b.append(eq("Linearity = Max Shift/Full-scale deflection × 100"))
    b.append(p("Here we have assumed full-scale deflection to be "
               "3K<sub>1</sub>/5. Therefore"))
    b.append(eq("Linearity = −0.127 × 3K<sub>1</sub>/5/(3K<sub>1</sub>/5) "
                "× 100 = −12.7% (Answer)"))
    b.append(p("(c) Now we use an op-amp instead of a Wheatstone bridge "
               "circuit."))
    b.append(p("The voltage at point A"))
    b.append(eq("e<sub>A</sub> = (2/3)E<sub>ex</sub>"))
    b.append(p("Now applying KCL at node A, we get"))
    b.append(eq("(E<sub>ex</sub> − e<sub>A</sub>)/R = "
                "(e<sub>A</sub> − e<sub>o</sub>)/[2R(1 + x)]"))
    b.append(p("or"))
    b.append(eq("E<sub>ex</sub> − (2/3)E<sub>ex</sub> = "
                "[(2/3)E<sub>ex</sub> − e<sub>o</sub>]/[2(1 + x)]"))
    b.append(eq("(1/3)E<sub>ex</sub> = (1/3)E<sub>ex</sub>/(1 + x) − "
                "(1/2)e<sub>o</sub>/(1 + x)"))
    b.append(eq("(1/3)E<sub>ex</sub>[1 − 1/(1 + x)] = "
                "−(1/2)e<sub>o</sub>/(1 + x)"))
    b.append(eq("[(1/3)E<sub>ex</sub>]x = −(1/2)e<sub>o</sub>"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = −(2/3)x"))
    b.append(eq("|e<sub>o</sub>/E<sub>ex</sub>| = (2/3)x"))
    b.append(p("Therefore,"))
    b.append(eq("Sensitivity = |e<sub>o</sub>/E<sub>ex</sub>|/x = 2/3"))
    b.append(p("We see that the sensitivity has improved compared to the "
               "previous case. We also see that the final output is also "
               "linear with respect to x. Thus, the above circuit is an "
               "improvement over the Wheatstone bridge."))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("A resistance temperature detector (RTD) is required to "
               "measure temperature correctly in the temperature range of "
               "75°C to 125°C with a resolution of 0.5°C. The output voltage "
               "of the measurement system varies from 0 to 5 V. Design a "
               "signal conditioning circuit for the same."))
    b.append(p("Data given:"))
    b.append(p("α of RTD = 0.002/°C"))
    b.append(p("Resistance of RTD = 350 Ω at 25°C"))
    b.append(p("P<sub>D</sub> = 30 mW/°C"))
    b.append(p("<b>Solution:</b> The signal conditioning circuit should give "
               "a 0 V at 75°C and 5 V at 125°C. Thus, we use a Wheatstone "
               "bridge together with an instrumentation amplifier."))
    b.append(p("The Wheatstone bridge is necessary to give an output of 0 V "
               "at 75°C. The output of the Wheatstone bridge will be very "
               "small and hence an instrumentation amplifier is used. The "
               "following circuit is proposed."))
    b.append(p("A variable resistance R2 is necessary so that the bridge "
               "remains balanced at 75°C. We take Eex = 10 V. Let RTo be the "
               "resistance of RTD at 25°C and RT be the resistance of RTD. "
               "Then"))
    b.append(eq("R<sub>T</sub> = R<sub>To</sub>(1 + αΔT)"))
    b.append(p("Therefore"))
    b.append(eq("R<sub>T</sub>|75°C = 350(1 + 0.002 × 50) = 385 Ω"))
    b.append(p("To keep the bridge balanced at 75°C, R2 is adjusted to "
               "385 Ω. Now, we need to have a resolution of 0.5°C. Therefore, "
               "the output eo should change by 0.05 V for every 0.5°C change "
               "in the temperature."))
    b.append(p("Now error may be introduced due to self-heating of the RTD. "
               "To ensure that this is not so, we choose the temperature "
               "change due to self-heating to be 10% of the given resolution. "
               "Therefore"))
    b.append(p("ΔT (for self-heating) = 0.05°C"))
    b.append(p("We know that"))
    b.append(eq("ΔT = P/P<sub>D</sub>"))
    b.append(p("where P is the power dissipation in the RTD (Watt) and "
               "P<sub>D</sub> is the dissipation constant of RTD (Watt/°C). "
               "Therefore maximum allowable power dissipation in the RTD is"))
    b.append(eq("P = ΔT P<sub>D</sub> = 0.0015 Watt"))
    b.append(p("which is equal to the I<sup>2</sup>R<sub>T</sub> loss. "
               "This gives"))
    b.append(eq("I<sup>2</sup>R<sub>T</sub> = 0.0015"))
    b.append(p("Resistance at 75°C = 385 Ω, or"))
    b.append(eq("I = 0.00197 A ≈ 0.002 A"))
    b.append(p("Now from the Wheatstone bridge circuit we see that"))
    b.append(eq("I(R<sub>T</sub> + R<sub>1</sub>) = 10 V"))
    b.append(p("or"))
    b.append(eq("R<sub>T</sub> + R<sub>1</sub> = 5000"))
    b.append(p("or"))
    b.append(eq("R<sub>1</sub> = 4615 Ω"))
    b.append(p("We choose a standard value of resistance as 4700 Ω. "
               "That is"))
    b.append(eq("R<sub>1</sub> = 4700 Ω"))
    b.append(p("As temperature increases, the value of the resistance "
               "increases but still that does not introduce much of error. "
               "Now, again from the Wheatstone bridge we see that"))
    b.append(eq("e<sub>A</sub> = [(385 + x)/5085 − 385/5085] × 10"))
    b.append(p("where x is the change in the resistance of the RTD. As x is "
               "very small compared to 5085 Ω, we can write"))
    b.append(eq("e<sub>A</sub> = [385/5085 + x/5085 − 385/5085] × 10"))
    b.append(eq("= 10x/5085"))
    b.append(p("Now,"))
    b.append(eq("e<sub>o</sub> = Ke<sub>A</sub>"))
    b.append(p("where K is the gain of instrumentation amplifier. Now"))
    b.append(p("(a) e<sub>o</sub> = 0.05 V for 0.5°C change in temperature."))
    b.append(p("(b) x = 0.35 Ω for 0.5°C change in temperature."))
    b.append(p("Therefore K = 72.64. Thus, the gain of the instrumentation "
               "amplifier should be adjusted to 72.64."))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("Find the temperature versus output voltage relation for a "
               "thermistor using the following linearisation techniques."))
    b.append(p("(a) Using a resistance in parallel to a thermistor."))
    b.append(p("(b) Using a thermistor in a Wheatstone bridge."))
    b.append(p("<b>Solution:</b> We know that"))
    b.append(eq("R = R<sub>0</sub> exp{β(1/T − 1/T<sub>0</sub>)}"))
    b.append(p("Let"))
    b.append(eq("T = T<sub>0</sub> + ΔT"))
    b.append(p("or"))
    b.append(eq("R = R<sub>0</sub> e<sup>β[(1/(T<sub>0</sub>+ΔT)) − "
                "(1/T<sub>0</sub>)]</sup>"))
    b.append(eq("= R<sub>0</sub> e<sup>−βΔT/(T<sub>0</sub>²)</sup>"))
    b.append(eq("= R<sub>0</sub> e<sup>−x</sup>"))
    b.append(p("where"))
    b.append(eq("x = βΔT/T<sub>0</sub><sup>2</sup>"))
    b.append(p("(a) Using Parallel Resistance: To give a linear output, the "
               "parallel resistance used must be of the same value as that "
               "of the thermistor at temperature T<sub>0</sub>."))
    b.append(p("Thus, the equivalent resistance (R<sub>eq</sub>) is"))
    b.append(eq("R<sub>eq</sub> = R<sub>T</sub>R<sub>0</sub>/"
                "(R<sub>T</sub> + R<sub>0</sub>) = "
                "R<sub>0</sub><sup>2</sup>e<sup>−x</sup>/"
                "[R<sub>0</sub>(1 + e<sup>−x</sup>)] = "
                "R<sub>0</sub> · 1/(1 + e<sup>x</sup>)"))
    b.append(p("Therefore"))
    b.append(eq("R<sub>eq</sub> = R<sub>0</sub>(1 + e<sup>x</sup>)<sup>−1</sup>"))
    b.append(p("Now"))
    b.append(eq("e<sup>x</sup> = 1 + x + x<sup>2</sup>/2 + …"))
    b.append(p("Therefore"))
    b.append(eq("(1 + e<sup>x</sup>) = 2 + x + (x<sup>2</sup>/2) + "
                "(x<sup>3</sup>/6) + …"))
    b.append(p("Using long division method, we find the value of "
               "(1 + e<sup>x</sup>)<sup>−1</sup>"))
    b.append(eq("(1 + e<sup>x</sup>)<sup>−1</sup> = 1/2 − x/4 + "
                "x<sup>3</sup>/48 − …"))
    b.append(p("Therefore"))
    b.append(eq("R<sub>eq</sub> = R<sub>0</sub>(1/2 − x/4 + "
                "x<sup>3</sup>/48 − …)"))
    b.append(p("Now, x = βΔT/T<sub>0</sub><sup>2</sup> which is a very small "
               "value. Therefore x<sup>3</sup>/48 and higher order terms "
               "become negligible. Hence, we see a more or less linear "
               "relation between the resistance R<sub>eq</sub> and "
               "temperature change ΔT."))
    b.append(p("(b) In this scheme all the resistances are made equal to the "
               "thermistor resistance R<sub>0</sub> at temperature T<sub>0</sub>."))
    b.append(p("From the circuit we can see that"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = "
                "[1/2 − R<sub>0</sub>(e<sup>−x</sup>)/"
                "R<sub>0</sub>(1 + e<sup>−x</sup>)]"))
    b.append(p("or"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = "
                "(1 + e<sup>−x</sup> − 2e<sup>−x</sup>)/(1 + e<sup>−x</sup>)"))
    b.append(eq("= −[(e<sup>−x</sup> − 1)/(e<sup>−x</sup> + 1)] = "
                "[(e<sup>x</sup> − 1)/(e<sup>x</sup> + 1)]"))
    b.append(eq("e<sup>x</sup> − 1 = x + x<sup>2</sup>/2 + "
                "x<sup>3</sup>/6 + …"))
    b.append(eq("e<sup>x</sup> + 1 = 2 + x + x<sup>2</sup>/2 + "
                "x<sup>3</sup>/6 + …"))
    b.append(p("By long division we find that"))
    b.append(eq("e<sub>o</sub>/E<sub>ex</sub> = x/2 − x<sup>3</sup>/24 + …"))
    b.append(p("Thus, we see that using a Wheatstone bridge the relation "
               "between the output voltage and the temperature change is "
               "mostly linear."))

    b.append(p("<b>Problem 4</b>"))
    b.append(p("A K-type thermocouple is used to measure a certain "
               "temperature range. The signal conditioning circuit is kept "
               "at a distance from the place of measurement. Design a signal "
               "conditioning circuit taking into account the noise as well "
               "as the cold junction compensation. Use a thermistor for cold "
               "junction compensation."))
    b.append(p("<b>Solution:</b> Since the signal conditioning circuit is "
               "placed at a distance from the place of measurement we require "
               "compensating cables. Here, we are using a type-K or "
               "chromel–alumel thermocouple. Thus, we can use "
               "copper–constantan as the compensating cables."))
    b.append(p("Now, a thermocouple is an active transducer and it gives very "
               "few millivolts as the output voltage. Hence, it is highly "
               "prone to noisy environments. Noise can also be introduced "
               "into the signal conditioning circuit from the power line. To "
               "remove this, we may use a capacitor between power supply and "
               "the circuit. Noise is also introduced by (a) Capacitive "
               "coupling. (b) Magnetic field. To remove this we may use "
               "shielded pair of twisted cables with the shield grounded. It "
               "is then passed through the low-pass filter before feeding to "
               "an amplifier. Thus we have the following circuit."))
    b.append(p("An instrumentation amplifier with a high common-mode "
               "rejection ratio (CMRR) needs to be used, so that any common "
               "mode signals (noise) will be attenuated."))
    b.append(p("Now for cold junction compensation, we use a thermistor. "
               "Thermistor being a non-linear device we need to use "
               "linearisation techniques. This is then passed through an "
               "amplifier to make the sensitivities of Figs. A and B "
               "identical so as to take care of any ambient temperature "
               "fluctuation."))
    b.append(p("The cold junction compensation circuit should be placed "
               "close to the reference junction temperature so that any "
               "fluctuation in temperature of the reference junction can be "
               "picked up and taken care of. Ideally they should be within an "
               "isothermal block. The total circuit is shown in Fig. C."))
    b.append(p("A simple potentiometer circuit as shown in Fig. 4.22 is used "
               "to measure the emf of an iron–constantan thermocouple. A "
               "fixed voltage of 1.215 V is applied across points A and B. A "
               "current of 3 mA flows through the resistors. The range of "
               "temperature variation is from 150°C to 650°C. Find the "
               "values of R1, R2, and RG for an ambient temperature of 25°C."))
    b.append(p("Data given:"))
    b.append(p("emf at 25°C = 1.022 mV"))
    b.append(p("emf at 150°C = 14.682 mV"))
    b.append(p("emf at 650°C = 53.512 mV"))
    b.append(p("<b>Solution:</b> The current equals 3 mA. Now"))
    b.append(eq("i = E<sub>standard</sub>/(R<sub>1</sub> + R<sub>2</sub> + "
                "R<sub>G</sub>)"))
    b.append(p("or"))
    b.append(eq("R<sub>1</sub> + R<sub>2</sub> + R<sub>G</sub> = 405 Ω"))
    b.append(p("The measured voltage at 150°C is"))
    b.append(eq("emf at 150°C − emf at 25°C = 13.66 mV"))
    b.append(p("Similarly, the measured voltage at 650°C is"))
    b.append(eq("emf at 650°C − emf at 25°C = 52.49 mV"))
    b.append(fig(4, F.fig_f2004()))
    b.append(p("At 150°C, from the circuit we see that"))
    b.append(eq("R<sub>1</sub> × Current = Measured voltage at 150°C"))
    b.append(p("or"))
    b.append(eq("R<sub>1</sub> = 13.66/3 = 4.55 Ω"))
    b.append(p("Similarly at 650°C"))
    b.append(eq("R<sub>1</sub> + R<sub>G</sub> = 17.496 Ω"))
    b.append(p("or"))
    b.append(eq("R<sub>G</sub> = 12.95 Ω"))
    b.append(p("Therefore"))
    b.append(eq("R<sub>2</sub> = 405 − (R<sub>1</sub> + R<sub>G</sub>) = "
                "387.5 Ω"))
    b.append(p("Solving we get"))
    b.append(eq("R<sub>1</sub> = 4.55 Ω; R<sub>2</sub> = 387.5 Ω; "
                "R<sub>G</sub> = 12.95 Ω (Answer)"))
    return "".join(b)
