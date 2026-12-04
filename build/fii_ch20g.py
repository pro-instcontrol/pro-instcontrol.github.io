# -*- coding: utf-8 -*-
"""FII Unit 20G - Solutions to Problems, Chapter 12 Problems 1-3."""
from fii_common import h4, p, eq


def body_vi():
    b = []
    b.append(h4("Chương 12", "Chapter 12"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("Một cuộn dây có 10 vòng với diện tích mặt cắt ngang 10 cm<sup>2</sup>. "
               "Cuộn dây quay với tốc độ không đổi 100 rpm. Điện áp đầu ra là "
               "80 mV. Hãy tính cường độ từ trường."))
    b.append(p("<b>Solution:</b> Mật độ từ thông liên quan đến điện áp rms sinh ra "
               "trong cuộn dây dò của từ kế được cho bởi"))
    b.append(eq("B = √2 E<sub>rms</sub>/(NAω) = √2 × 0.08/"
                "(10 × 10 × 10<sup>−4</sup> × 100 × 2π/60)"))
    b.append(eq("= 1.08 Weber/m<sup>2</sup>"))
    b.append(p("Do đó, cường độ từ trường là"))
    b.append(eq("H = B/μ = 1.08/(4π × 10<sup>−7</sup>) = "
                "8.6 × 10<sup>5</sup> A/m (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("Một cuộn dây quay có diện tích danh định 1 cm<sup>2</sup> với "
               "100 vòng. Tốc độ quay danh định là 180 rpm. Hãy tính điện áp "
               "đầu ra khi cuộn dây được đặt trong từ trường 1 Weber/m<sup>2</sup>."))
    b.append(p("<b>Solution:</b> Ta biết rằng giá trị rms của điện áp trong cuộn "
               "dây dò của từ kế được cho bởi"))
    b.append(eq("E<sub>rms</sub> = (1/√2) NABω"))
    b.append(eq("= (1 × 100 × 1 × 10<sup>−4</sup> × 180 × 2π/60)/√2"))
    b.append(eq("= 1.27278 V (Answer)"))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("Một tinh thể germani có kích thước 6 × 6 mm<sup>2</sup> và chiều "
               "dày 3 mm được dùng để đo mật độ từ thông bằng bộ chuyển đổi hiệu "
               "ứng Hall. Khi trường Hall và lực Lorentz cân bằng nhau, người ta "
               "quan sát thấy mật độ dòng điện trong tinh thể là 0.3 A/mm<sup>2</sup> "
               "và điện áp Hall sinh ra là −0.35 V. Hãy tìm giá trị mật độ từ thông "
               "và vận tốc của các electron. Cho biết: hệ số Hall của tinh thể "
               "germani = −8 × 10<sup>−3</sup> V − m/A − Weber/m<sup>2</sup>."))
    b.append(p("<b>Solution:</b> Ta có"))
    b.append(eq("E<sub>H</sub> = K<sub>H</sub>BI/t"))
    b.append(p("Do đó"))
    b.append(eq("B = E<sub>H</sub> × t/(K<sub>H</sub> × I)"))
    b.append(eq("= (−0.35 × 3 × 10<sup>−3</sup>)/(−8 × 10<sup>−3</sup> × 10.8)"))
    b.append(eq("B = 0.012 Weber/m<sup>2</sup>"))
    b.append(p("Bây giờ, khi trường Hall = lực Lorentz ta được"))
    b.append(eq("BeV = eE<sub>H</sub>/b"))
    b.append(p("Do đó"))
    b.append(eq("V = E<sub>H</sub>/(Bb)"))
    b.append(eq("= 0.35/(0.012 × 3 × 10<sup>−3</sup>) = 9722 m/sec"))

    return "".join(b)


def body_en():
    b = []
    b.append(h4("Chapter 12", "Chapter 12"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("A coil has 10 turns with a cross-sectional area of 10 cm<sup>2</sup>. "
               "It rotates at a constant speed of 100 rpm. The output voltage is "
               "80 mV. Calculate the magnetic field strength."))
    b.append(p("<b>Solution:</b> The magnetic flux density related to rms voltage "
               "produced in a magnetometer search coil is given by"))
    b.append(eq("B = √2E<sub>rms</sub>/(NAω) = √2 × 0.08/"
                "(10 × 10 × 10<sup>−4</sup> × 100 × 2π/60)"))
    b.append(eq("= 1.08 Weber/m<sup>2</sup>"))
    b.append(p("Therefore, magnetic field strength is"))
    b.append(eq("H = B/μ = 1.08/(4π × 10<sup>−7</sup>) = "
                "8.6 × 10<sup>5</sup> A/m (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("A rotating coil has a nominal area of 1 cm<sup>2</sup> with 100 turns. "
               "The rotational speed is nominally 180 rpm. Calculate the voltage "
               "output when the coil is placed in a magnetic field of 1 Weber/m<sup>2</sup>."))
    b.append(p("<b>Solution:</b> We know that the rms value of the voltage in a "
               "magnetometer search coil is given by"))
    b.append(eq("E<sub>rms</sub> = (1/√2) NABω"))
    b.append(eq("= (1 × 100 × 1 × 10<sup>−4</sup> × 180 × 2π/60)/√2"))
    b.append(eq("= 1.27278 V (Answer)"))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("A germanium crystal having dimensions of 6 × 6 mm<sup>2</sup> and "
               "thickness of 3 mm is used for the measurement of flux density, using "
               "Hall-effect transducer. When the Hall field and the Lorentz force "
               "balance each other, it is observed that the current density in the "
               "crystal is 0.3 A/mm<sup>2</sup> and the Hall voltage developed is "
               "−0.35 V. Find the value of flux density and velocity of electrons. "
               "Given: Hall co-efficient for germanium crystal = −8 × 10<sup>−3</sup> "
               "V − m/A − Weber/m<sup>2</sup>."))
    b.append(p("<b>Solution:</b> We have"))
    b.append(eq("E<sub>H</sub> = K<sub>H</sub>BI/t"))
    b.append(p("Therefore"))
    b.append(eq("B = E<sub>H</sub> × t/(K<sub>H</sub> × I)"))
    b.append(eq("= −0.35 × 3 × 10<sup>−3</sup>/(−8 × 10<sup>−3</sup> × 10.8)"))
    b.append(eq("B = 0.012 Weber/m<sup>2</sup>"))
    b.append(p("Now when Hall field = Lorentz force we get"))
    b.append(eq("BeV = eE<sub>H</sub>/b"))
    b.append(p("Therefore"))
    b.append(eq("V = E<sub>H</sub>/(Bb)"))
    b.append(eq("= 0.35/(0.012 × 3 × 10<sup>−3</sup>) = 9722 m/sec"))

    return "".join(b)
