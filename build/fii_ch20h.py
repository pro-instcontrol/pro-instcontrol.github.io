# -*- coding: utf-8 -*-
"""FII Unit 20H - Solutions to Problems, Chapter 14 Problem 1."""
from fii_common import h4, p, eq, fig
import fiifig20 as F


def body_vi():
    b = []
    b.append(h4("Chương 14", "Chapter 14"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("Để tính pH, người ta đã thực hiện sắp xếp sau. Một điện cực pH "
               "được nối qua cáp được che chắn vào một bộ khuếch đại không đảo "
               "như trong Hình 14.20. Điện trở đầu vào của bộ khuếch đại không "
               "đảo được cho bởi"))
    b.append(eq("R = R<sub>i</sub>(1 + A<sub>0</sub>R<sub>F</sub>/R<sub>1</sub>)"))
    b.append(p("trong đó A<sub>0</sub> là hệ số khuếch đại vòng hở; R<sub>i</sub> "
               "là điện trở đầu vào của op-amp. Hãy tìm điện áp đầu ra V<sub>0</sub> "
               "của mạch khi một tín hiệu 225 mV được sinh ra tại điện cực."))
    b.append(fig(11, F.fig_f2011()))
    b.append(p("Dữ liệu cho:"))
    b.append(p("Điện trở của điện cực = 10<sup>8</sup> Ω"))
    b.append(p("Điện trở (rò rỉ) của cáp được che chắn = 2 × 10<sup>8</sup> Ω"))
    b.append(p("A<sub>0</sub> = 10<sup>5</sup>"))
    b.append(p("R<sub>i</sub> = 10<sup>6</sup> Ω"))
    b.append(p("R<sub>F</sub> = 2 kΩ"))
    b.append(p("R<sub>1</sub> = 1 kΩ"))
    b.append(p("<b>Solution:</b> Op-amp đã cho trong bài toán có thể được biểu "
               "diễn như trong hình sau."))
    b.append(p("Bây giờ"))
    b.append(eq("R<sub>iF</sub> = R<sub>i</sub>(1 + A<sub>0</sub>R<sub>F</sub>/R<sub>1</sub>)"))
    b.append(eq("R<sub>iF</sub> = 10<sup>6</sup>(1 + 10<sup>5</sup> × 2/1)"))
    b.append(eq("= 2 × 10<sup>11</sup> Ω"))
    b.append(p("Mạch tương đương có thể được biểu diễn như trong hình sau."))
    b.append(p("Trong hình này R<sub>s</sub> là điện trở của đầu dò; R<sub>L</sub> "
               "là điện trở rò rỉ. Do đó"))
    b.append(eq("Hệ số khuếch đại (vòng kín) K = (1 + R<sub>F</sub>/R<sub>1</sub>) = 3"))
    b.append(p("Phân tích mạch trên, ta có thể viết"))
    b.append(eq("V<sub>0</sub> = KV<sub>i</sub>(R<sub>L</sub> || R<sub>iF</sub>)/"
                "(R<sub>s</sub> + (R<sub>L</sub> || R<sub>iF</sub>))"))
    b.append(eq("≈ 3 × 225 × R<sub>L</sub>/(R<sub>s</sub> + R<sub>L</sub>) "
                "(∵ R<sub>iF</sub> = 2 × 10<sup>11</sup> ≫ R<sub>1</sub> = 2 × 10<sup>8</sup>)"))
    b.append(eq("= 3 × 225 × (2 × 10<sup>8</sup>)/(10<sup>8</sup> + 2 × 10<sup>8</sup>)"))
    b.append(eq("= (3 × 225 × 2)/3 = 450 mV (Answer)"))

    return "".join(b)


def body_en():
    b = []
    b.append(h4("Chapter 14", "Chapter 14"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("In order to calculate the pH the following arrangement has been "
               "made. A pH electrode is connected through a shielded cable to a "
               "non-inverting amplifier as shown in the Fig. 14.20 The input "
               "resistance of the non-inverting amplifier is given by"))
    b.append(eq("R = R<sub>i</sub>(1 + A<sub>0</sub>R<sub>F</sub>/R<sub>1</sub>)"))
    b.append(p("where A<sub>0</sub> is the open-loop gain; R<sub>i</sub> is the "
               "input resistance of op-amp. Find the output voltage V<sub>0</sub> "
               "of the circuit when a 225 mV signal is generated at the electrode."))
    b.append(fig(11, F.fig_f2011()))
    b.append(p("Data given:"))
    b.append(p("Resistance of the electrode = 10<sup>8</sup> Ω"))
    b.append(p("Resistance (leakage) of the shielded cable = 2 × 10<sup>8</sup> Ω"))
    b.append(p("A<sub>0</sub> = 10<sup>5</sup>"))
    b.append(p("R<sub>i</sub> = 10<sup>6</sup> Ω"))
    b.append(p("R<sub>F</sub> = 2 kΩ"))
    b.append(p("R<sub>1</sub> = 1 kΩ"))
    b.append(p("<b>Solution:</b> The op-amp given in the problem can be represented "
               "as in the following figure."))
    b.append(p("Now"))
    b.append(eq("R<sub>iF</sub> = R<sub>i</sub>(1 + A<sub>0</sub>R<sub>F</sub>/R<sub>1</sub>)"))
    b.append(eq("R<sub>iF</sub> = 10<sup>6</sup>(1 + 10<sup>5</sup> × 2/1)"))
    b.append(eq("= 2 × 10<sup>11</sup> Ω"))
    b.append(p("The equivalent circuit can be represented as in the following figure."))
    b.append(p("In this figure R<sub>s</sub> is the resistance of the probe; "
               "R<sub>L</sub> is the leakage resistance. Therefore"))
    b.append(eq("Gain (closed loop) K = (1 + R<sub>F</sub>/R<sub>1</sub>) = 3"))
    b.append(p("Analysing the above circuit we can write"))
    b.append(eq("V<sub>0</sub> = KV<sub>i</sub>(R<sub>L</sub> || R<sub>iF</sub>)/"
                "(R<sub>s</sub> + (R<sub>L</sub> || R<sub>iF</sub>))"))
    b.append(eq("≈ 3 × 225 × R<sub>L</sub>/(R<sub>s</sub> + R<sub>L</sub>) "
                "(∵ R<sub>iF</sub> = 2 × 10<sup>11</sup> ≫ R<sub>1</sub> = 2 × 10<sup>8</sup>)"))
    b.append(eq("= 3 × 225 × (2 × 10<sup>8</sup>)/(10<sup>8</sup> + 2 × 10<sup>8</sup>)"))
    b.append(eq("= (3 × 225 × 2)/3 = 450 mV (Answer)"))

    return "".join(b)
