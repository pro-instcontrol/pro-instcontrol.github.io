# -*- coding: utf-8 -*-
"""FII Unit 20D - Solutions to Problems, Chapter 6."""
from fii_common import h4, p, eq, fig

import fiifig20 as F


def body_vi():
    b = []
    b.append(h4("Chương 6", "Chapter 6"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("Trong Hình 6.17, bốn cảm biến biến dạng được đặt trên một "
               "màng. Hãy vẽ mạch điều hòa tín hiệu cho cấu hình này."))
    b.append(p("Dữ liệu cho:"))
    b.append(p("r<sub>t</sub> = 0.015 m"))
    b.append(p("r<sub>r</sub> = 0.064 m"))
    b.append(p("Đường kính của màng (D) = 0.15 m"))
    b.append(p("Chiều dày của màng (t) = 1.28 mm"))
    b.append(p("Hệ số Poisson (ν) = 0.26"))
    b.append(p("Điện áp kích thích (E<sub>ex</sub>) của cầu Wheatstone = 5 V"))
    b.append(p("Hệ số cảm biến = 2"))
    b.append(p("Điện trở cảm biến = 120 Ω"))
    b.append(p("Mật độ vật liệu màng (ρ) = 6 × 10<sup>3</sup> kg/m<sup>3</sup>"))
    b.append(p("Mô đun đàn hồi của vật liệu màng (E) = 2.1 × 10<sup>11</sup> Pa"))
    b.append(p("(a) Tìm độ nhạy của mạch theo (mV/Pa)."))
    b.append(p("(b) Tính tần số tự nhiên trong chân không."))
    b.append(p("(c) Tìm áp suất lớn nhất cho phép khi độ phi tuyến là 2%."))
    b.append(p("(d) Tính đầu ra toàn thang."))
    b.append(fig(7, F.fig_f2007()))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) Các cảm biến biến dạng 1 và 3 được đặt gần tâm và do đó "
               "được định hướng để đọc biến dạng tiếp tuyến, có giá trị lớn "
               "nhất tại tâm. Mặt khác, các cảm biến 2 và 4 được đặt gần "
               "ngoại vi và được định hướng để đọc biến dạng hướng tâm vì "
               "biến dạng này đạt giá trị lớn nhất tại đó. Mạch cầu được chỉ "
               "ra trong hình dưới đây."))
    b.append(p("Cả bốn cảm biến tạo thành bốn nhánh của cầu Wheatstone; "
               "điện áp đầu ra e<sub>o</sub> được lấy qua một đường chéo và "
               "điện áp kích thích E<sub>ex</sub> được đặt qua đường chéo kia."))
    b.append(p("Ứng suất hướng tâm và ứng suất tiếp tuyến tại bất kỳ điểm nào "
               "được cho bởi các phương trình sau [Phương trình (6.1) và "
               "(6.2) trong chương]:"))
    b.append(eq("S<sub>r</sub> = [3pR<sup>2</sup>ν/(8t<sup>2</sup>)]"
                "[(1/ν + 1) − (3/ν + 1)(r/R)<sup>2</sup>]"))
    b.append(eq("S<sub>t</sub> = [3pR<sup>2</sup>ν/(8t<sup>2</sup>)]"
                "[(1/ν + 1) − (1/ν + 3)(r/R)<sup>2</sup>]"))
    b.append(p("Giả sử"))
    b.append(eq("3pR<sup>2</sup>ν/(8t<sup>2</sup>) = A (say)"))
    b.append(p("và đã cho R = 0.075 m. Khi đó,"))
    b.append(p("tại r = r<sub>t</sub>, S<sub>t</sub> = 4.572 A và "
               "S<sub>r</sub> = 4.344 A."))
    b.append(p("Lại có,"))
    b.append(p("tại r = r<sub>r</sub>, S<sub>r</sub> = −4.285 A và "
               "S<sub>t</sub> = −0.139 A."))
    b.append(p("Màng ở trạng thái ứng suất hai trục và cả ứng suất hướng tâm "
               "lẫn ứng suất tiếp tuyến đều góp phần vào biến dạng hướng tâm "
               "và biến dạng tiếp tuyến. Ta có:"))
    b.append(p("Biến dạng tiếp tuyến (ε<sub>t</sub>):"))
    b.append(eq("ε<sub>t</sub> = (S<sub>t</sub> − νS<sub>r</sub>)/E"))
    b.append(p("Tại r = r<sub>t</sub>,"))
    b.append(eq("ε<sub>t</sub> = 3.4426 A/E"))
    b.append(p("Lại có,"))
    b.append(p("Biến dạng hướng tâm (ε<sub>r</sub>):"))
    b.append(eq("ε<sub>r</sub> = (S<sub>r</sub> − νS<sub>t</sub>)/E"))
    b.append(p("Tại r = r<sub>r</sub>,"))
    b.append(eq("ε<sub>r</sub> = −4.249 A/E"))
    b.append(p("Giả sử"))
    b.append(eq("A/E = B (say)"))
    b.append(p("Do đó, ε<sub>t</sub> = 3.4426B và ε<sub>r</sub> = −4.249B."))
    b.append(p("Hệ số cảm biến bằng 2, do đó khi áp suất được áp dụng, sự thay "
               "đổi điện trở của các cảm biến 1 và 3 sẽ bằng nhau và của các "
               "cảm biến 2 và 4 cũng bằng nhau. Ban đầu tất cả có giá trị "
               "R = 120 Ω. Các giá trị điện trở đã thay đổi của các cảm biến "
               "như sau:"))
    b.append(eq("R<sub>1</sub>′ = R<sub>3</sub>′ = R<sub>0</sub>(1 + λε<sub>t</sub>), "
                "R<sub>2</sub>′ = R<sub>4</sub>′ = R<sub>0</sub>(1 + λε<sub>r</sub>)"))
    b.append(p("Điện áp mất cân bằng e<sub>o</sub> được cho bởi"))
    b.append(eq("e<sub>o</sub> = [R<sub>2</sub>′/(R<sub>1</sub>′ + R<sub>2</sub>′) "
                "− R<sub>3</sub>′/(R<sub>4</sub>′ + R<sub>3</sub>′)] E<sub>ex</sub>"))
    b.append(p("Thay các giá trị của R<sub>1</sub>′, R<sub>2</sub>′, R<sub>3</sub>′ "
               "và R<sub>4</sub>′ vào, ta được"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> = "
                "−[1/(2R<sub>0</sub> + 2R<sub>0</sub>ε<sub>t</sub> + "
                "2R<sub>0</sub>ε<sub>r</sub>)][2R<sub>0</sub>ε<sub>t</sub> "
                "− 2R<sub>0</sub>ε<sub>r</sub>]"))
    b.append(eq("= −[1/(1 + (ε<sub>t</sub> + ε<sub>r</sub>))]"
                "[ε<sub>t</sub> − ε<sub>r</sub>]"))
    b.append(eq("= −[1/(1 − 0.8064B)][7.6916B]"))
    b.append(p("Bây giờ thay tất cả các giá trị vào, ta được"))
    b.append(eq("B = [3pR<sup>2</sup>ν/(8t<sup>2</sup>)](1/E)"))
    b.append(eq("= [3 × (0.075)<sup>2</sup> × 0.26 p]/"
                "[8 × (1.28)<sup>2</sup> × 10<sup>−6</sup> × 2.1 × 10<sup>11</sup>]"))
    b.append(eq("= 1.6 × 10<sup>−9</sup> p"))
    b.append(p("Do đó"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> = "
                "−(7.6916 × 1.6 × 10<sup>−9</sup> p)/"
                "(1 − 0.8064 × 7.6916 × 1.6 × 10<sup>−9</sup> p)"))
    b.append(eq("e<sub>o</sub>/p ≈ −7.6916 × 1.6 × 10<sup>−9</sup> e<sub>ex</sub>"))
    b.append(p("Vì vậy độ nhạy theo mV/Pa là"))
    b.append(eq("S = e<sub>o</sub>/p = −7.6916 × 1.6 × 5 × 10<sup>−6</sup> "
                "(mV/Pa) = −0.615 × 10<sup>−4</sup> (mV/Pa) (Answer)"))

    b.append(p("(b) Ta biết rằng tần số tự nhiên được cho bởi phương trình sau "
               "[Phương trình (6.7) trong chương]:"))
    b.append(eq("f = [10.21/(πR<sup>2</sup>)]"
                "√[Et<sup>2</sup>/(12(1 − ν<sup>2</sup>)ρ)] Hz"))
    b.append(p("Do đó tần số là"))
    b.append(eq("f = [10.21 t/(πR<sup>2</sup>)]"
                "√[E/(12(1 − ν<sup>2</sup>)ρ)] Hz"))
    b.append(eq("= 1308 Hz (Answer)"))

    b.append(p("(c) Độ phi tuyến lớn nhất cho phép là 2%. Ta biết rằng quan hệ "
               "giữa áp suất và độ võng của điểm chính giữa màng được cho bởi "
               "phương trình sau [Phương trình (6.3) trong chương]:"))
    b.append(eq("p = [16Et<sup>4</sup>/(3R<sup>4</sup>(1 − ν<sup>2</sup>))]"
                "[y<sub>c</sub>/t + 0.488(y<sub>c</sub>/t)<sup>3</sup>]"))
    b.append(p("Độ phi tuyến phát sinh do số hạng thứ hai. Do đó"))
    b.append(eq("0.488(y<sub>c</sub>/t)<sup>3</sup> ≤ 2/100"))
    b.append(p("hay"))
    b.append(eq("(y<sub>c</sub>/t)<sup>3</sup> ≤ 2/48.8"))
    b.append(p("hay"))
    b.append(eq("y<sub>c</sub>/t = ∛(2/48.8) = 0.345"))
    b.append(p("Do đó, từ đây ta có áp suất lớn nhất cho phép:"))
    b.append(eq("p = [16 × 2.1 × 10<sup>11</sup> × (1.28)<sup>4</sup> × "
                "10<sup>−12</sup>]/[3 × (0.075)<sup>4</sup> × "
                "(1 − 0.26<sup>2</sup>)] × [0.345 + 0.02]"))
    b.append(eq("= 371.96 kPa (Answer)"))

    b.append(p("(d) Ta biết rằng độ nhạy là"))
    b.append(eq("S = −0.615 × 10<sup>−4</sup> mV/Pa"))
    b.append(p("Áp suất lớn nhất cho phép là 371.96 Pa. Do đó đầu ra toàn "
               "thang được cho bởi"))
    b.append(eq("|e<sub>o</sub>| = 0.615 × 10<sup>−4</sup> × 371.96 × 10<sup>3</sup>"))
    b.append(eq("= 0.615 × 37.196 mV"))
    b.append(eq("= 22.87 mV (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("Một áp kế McLeod có bóng đựng thể tích 110 cm<sup>3</sup>. "
               "Đường kính của mao dẫn là 1.2 mm. Ban đầu số đọc được ghi là "
               "3 cm. Về sau người ta phát hiện số đọc quan sát được là sai. "
               "Hãy tìm sai số của áp suất đo được nếu số đọc đúng là 2.5 cm."))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Thể tích của bóng đựng được cho bởi"))
    b.append(eq("V<sub>B</sub> = 11 × 10<sup>4</sup> mm<sup>3</sup>"))
    b.append(p("Thể tích của mao dẫn ứng với số đọc ban đầu được quan sát là"))
    b.append(eq("V<sub>C1</sub> = π(1.2)<sup>2</sup>/4 × 30.0"))
    b.append(eq("= 33.93 mm<sup>3</sup>"))
    b.append(p("Áp suất là"))
    b.append(eq("p<sub>1</sub> = (33.93 × 30)/(11 × 10<sup>4</sup> − 33.93)"))
    b.append(eq("= 0.009256 torr"))
    b.append(eq("= 1.2332 Pa"))
    b.append(p("Tuy nhiên, thể tích chính xác của mao dẫn là"))
    b.append(eq("V<sub>C2</sub> = π(1.2)<sup>2</sup>/4 × 25"))
    b.append(eq("= 28.27"))
    b.append(p("Áp suất tương ứng là"))
    b.append(eq("p<sub>2</sub> = (28.27 × 25)/(11 × 10<sup>4</sup> − 28.27)"))
    b.append(eq("= 0.00642 torr"))
    b.append(eq("= 0.857 Pa"))
    b.append(p("Đây là áp suất đúng. Do đó sai số trong phép đo là"))
    b.append(eq("(0.857 − 1.2332)/0.857 × 100% = −43.9% (Answer)"))

    return "".join(b)


def body_en():
    b = []
    b.append(h4("Chapter 6", "Chapter 6"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("In Fig. 6.17, four strain gauges are placed over a diaphragm. "
               "For this arrangement draw the signal conditioning circuit."))
    b.append(p("Data given:"))
    b.append(p("r<sub>t</sub> = 0.015 m"))
    b.append(p("r<sub>r</sub> = 0.064 m"))
    b.append(p("Diameter of diaphragm (D) = 0.15 m"))
    b.append(p("Thickness of diaphragm (t) = 1.28 mm"))
    b.append(p("Poisson's ratio (ν) = 0.26"))
    b.append(p("Excitation voltage (E<sub>ex</sub>) of the Wheatstone bridge = 5 V"))
    b.append(p("Gauge factor = 2"))
    b.append(p("Gauge resistance = 120 Ω"))
    b.append(p("Density of diaphragm material (ρ) = 6 × 10<sup>3</sup> kg/m<sup>3</sup>"))
    b.append(p("Modulus of elasticity for the diaphragm material (E) = 2.1 × 10<sup>11</sup> Pa"))
    b.append(p("(a) Find the sensitivity of the circuit in (mV/Pa)."))
    b.append(p("(b) Calculate the natural frequency in vacuum."))
    b.append(p("(c) Find the maximum allowable pressure for a non-linearity of 2%."))
    b.append(p("(d) Find the full-scale output."))
    b.append(fig(7, F.fig_f2007()))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) Strain gauges 1 and 3 are placed close to the centre and "
               "are therefore oriented to read tangential strain which is "
               "maximum at the centre. Gauges 2 and 4, on the other hand, are "
               "placed close to the periphery and are oriented to read radial "
               "strain as they have maximum value there. The bridge circuit "
               "is shown in the figure below."))
    b.append(p("All four gauges form the four arms of the Wheatstone bridge; "
               "the output voltage e<sub>o</sub> is taken across one diagonal "
               "and the excitation voltage E<sub>ex</sub> is applied across "
               "the other."))
    b.append(p("The radial and tangential stresses at any point are given by "
               "the following equations [Eqs. (6.1) and (6.2) in the chapter]:"))
    b.append(eq("S<sub>r</sub> = [3pR<sup>2</sup>ν/(8t<sup>2</sup>)]"
                "[(1/ν + 1) − (3/ν + 1)(r/R)<sup>2</sup>]"))
    b.append(eq("S<sub>t</sub> = [3pR<sup>2</sup>ν/(8t<sup>2</sup>)]"
                "[(1/ν + 1) − (1/ν + 3)(r/R)<sup>2</sup>]"))
    b.append(p("Let us represent"))
    b.append(eq("3pR<sup>2</sup>ν/(8t<sup>2</sup>) = A (say)"))
    b.append(p("and it is given that R = 0.075 m. Then,"))
    b.append(p("at r = r<sub>t</sub>, S<sub>t</sub> = 4.572 A and "
               "S<sub>r</sub> = 4.344 A."))
    b.append(p("Again,"))
    b.append(p("at r = r<sub>r</sub>, S<sub>r</sub> = −4.285 A and "
               "S<sub>t</sub> = −0.139 A."))
    b.append(p("The diaphragm is in a state of biaxial stress and both radial "
               "stress and tangential stress contribute to the radial strain "
               "and tangential strain. We know that"))
    b.append(p("Tangential strain (ε<sub>t</sub>):"))
    b.append(eq("ε<sub>t</sub> = (S<sub>t</sub> − νS<sub>r</sub>)/E"))
    b.append(p("At r = r<sub>t</sub>,"))
    b.append(eq("ε<sub>t</sub> = 3.4426 A/E"))
    b.append(p("Again,"))
    b.append(p("Radial strain (ε<sub>r</sub>):"))
    b.append(eq("ε<sub>r</sub> = (S<sub>r</sub> − νS<sub>t</sub>)/E"))
    b.append(p("At r = r<sub>r</sub>,"))
    b.append(eq("ε<sub>r</sub> = −4.249 A/E"))
    b.append(p("Let us take"))
    b.append(eq("A/E = B (say)"))
    b.append(p("Therefore, ε<sub>t</sub> = 3.4426B and ε<sub>r</sub> = −4.249B."))
    b.append(p("The gauge factor is equal to 2, therefore with the application "
               "of pressure the resistance changes for strain gauges 1 and 3 "
               "will be equal and that of gauges 2 and 4 also will be equal. "
               "Initially all their values are R = 120 Ω. The modified values "
               "of resistance of the gauges are as follows:"))
    b.append(eq("R<sub>1</sub>′ = R<sub>3</sub>′ = R<sub>0</sub>(1 + λε<sub>t</sub>), "
                "R<sub>2</sub>′ = R<sub>4</sub>′ = R<sub>0</sub>(1 + λε<sub>r</sub>)"))
    b.append(p("The unbalanced voltage e<sub>o</sub> is given by"))
    b.append(eq("e<sub>o</sub> = [R<sub>2</sub>′/(R<sub>1</sub>′ + R<sub>2</sub>′) "
                "− R<sub>3</sub>′/(R<sub>4</sub>′ + R<sub>3</sub>′)] E<sub>ex</sub>"))
    b.append(p("Substituting the values of R<sub>1</sub>′, R<sub>2</sub>′, "
               "R<sub>3</sub>′, and R<sub>4</sub>′, we get"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> = "
                "−[1/(2R<sub>0</sub> + 2R<sub>0</sub>ε<sub>t</sub> + "
                "2R<sub>0</sub>ε<sub>r</sub>)][2R<sub>0</sub>ε<sub>t</sub> "
                "− 2R<sub>0</sub>ε<sub>r</sub>]"))
    b.append(eq("= −[1/(1 + (ε<sub>t</sub> + ε<sub>r</sub>))]"
                "[ε<sub>t</sub> − ε<sub>r</sub>]"))
    b.append(eq("= −[1/(1 − 0.8064B)][7.6916B]"))
    b.append(p("Now substituting all the values we get"))
    b.append(eq("B = [3pR<sup>2</sup>ν/(8t<sup>2</sup>)](1/E)"))
    b.append(eq("= [3 × (0.075)<sup>2</sup> × 0.26 p]/"
                "[8 × (1.28)<sup>2</sup> × 10<sup>−6</sup> × 2.1 × 10<sup>11</sup>]"))
    b.append(eq("= 1.6 × 10<sup>−9</sup> p"))
    b.append(p("Therefore"))
    b.append(eq("e<sub>o</sub>/e<sub>ex</sub> = "
                "−(7.6916 × 1.6 × 10<sup>−9</sup> p)/"
                "(1 − 0.8064 × 7.6916 × 1.6 × 10<sup>−9</sup> p)"))
    b.append(eq("e<sub>o</sub>/p ≈ −7.6916 × 1.6 × 10<sup>−9</sup> e<sub>ex</sub>"))
    b.append(p("Hence sensitivity in mV/Pa is"))
    b.append(eq("S = e<sub>o</sub>/p = −7.6916 × 1.6 × 5 × 10<sup>−6</sup> "
                "(mV/Pa) = −0.615 × 10<sup>−4</sup> (mV/Pa) (Answer)"))

    b.append(p("(b) We know that the natural frequency is given by the "
               "following equation [Eq. (6.7) in the chapter]:"))
    b.append(eq("f = [10.21/(πR<sup>2</sup>)]"
                "√[Et<sup>2</sup>/(12(1 − ν<sup>2</sup>)ρ)] Hz"))
    b.append(p("Therefore the frequency is"))
    b.append(eq("f = [10.21 t/(πR<sup>2</sup>)]"
                "√[E/(12(1 − ν<sup>2</sup>)ρ)] Hz"))
    b.append(eq("= 1308 Hz (Answer)"))

    b.append(p("(c) The maximum allowable non-linearity is 2%. We know that "
               "the relation between pressure and deflection of the central "
               "point of diaphragm is given by the following equation "
               "[Eq. (6.3) in the chapter]:"))
    b.append(eq("p = [16Et<sup>4</sup>/(3R<sup>4</sup>(1 − ν<sup>2</sup>))]"
                "[y<sub>c</sub>/t + 0.488(y<sub>c</sub>/t)<sup>3</sup>]"))
    b.append(p("The non-linearity is introduced due to second term. Therefore"))
    b.append(eq("0.488(y<sub>c</sub>/t)<sup>3</sup> ≤ 2/100"))
    b.append(p("or"))
    b.append(eq("(y<sub>c</sub>/t)<sup>3</sup> ≤ 2/48.8"))
    b.append(p("or"))
    b.append(eq("y<sub>c</sub>/t = ∛(2/48.8) = 0.345"))
    b.append(p("Therefore, from here we get the maximum allowable pressure as"))
    b.append(eq("p = [16 × 2.1 × 10<sup>11</sup> × (1.28)<sup>4</sup> × "
                "10<sup>−12</sup>]/[3 × (0.075)<sup>4</sup> × "
                "(1 − 0.26<sup>2</sup>)] × [0.345 + 0.02]"))
    b.append(eq("= 371.96 kPa (Answer)"))

    b.append(p("(d) We know that the sensitivity is"))
    b.append(eq("S = −0.615 × 10<sup>−4</sup> mV/Pa"))
    b.append(p("The maximum allowable pressure is 371.96 Pa. Therefore, the "
               "full-scale output is given by"))
    b.append(eq("|e<sub>o</sub>| = 0.615 × 10<sup>−4</sup> × 371.96 × 10<sup>3</sup>"))
    b.append(eq("= 0.615 × 37.196 mV"))
    b.append(eq("= 22.87 mV (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("A McLeod gauge has a bulb of volume 110 cm<sup>3</sup>. The "
               "capillary diameter is 1.2 mm. Initially the reading was found "
               "to be 3 cm. Later it was found that the observed reading was "
               "wrong. Find the error in the measured pressure if the true "
               "reading is 2.5 cm."))
    b.append(p("<b>Solution:</b>"))
    b.append(p("The volume of the bulb is given by"))
    b.append(eq("V<sub>B</sub> = 11 × 10<sup>4</sup> mm<sup>3</sup>"))
    b.append(p("The volume of the capillary for the initial reading is "
               "observed to be"))
    b.append(eq("V<sub>C1</sub> = π(1.2)<sup>2</sup>/4 × 30.0"))
    b.append(eq("= 33.93 mm<sup>3</sup>"))
    b.append(p("The pressure is"))
    b.append(eq("p<sub>1</sub> = (33.93 × 30)/(11 × 10<sup>4</sup> − 33.93)"))
    b.append(eq("= 0.009256 torr"))
    b.append(eq("= 1.2332 Pa"))
    b.append(p("However, the exact capillary volume is"))
    b.append(eq("V<sub>C2</sub> = π(1.2)<sup>2</sup>/4 × 25"))
    b.append(eq("= 28.27"))
    b.append(p("The corresponding pressure is"))
    b.append(eq("p<sub>2</sub> = (28.27 × 25)/(11 × 10<sup>4</sup> − 28.27)"))
    b.append(eq("= 0.00642 torr"))
    b.append(eq("= 0.857 Pa"))
    b.append(p("This is the true pressure. Therefore the error in measurement is"))
    b.append(eq("(0.857 − 1.2332)/0.857 × 100% = −43.9% (Answer)"))

    return "".join(b)
