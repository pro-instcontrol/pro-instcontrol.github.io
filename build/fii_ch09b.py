# -*- coding: utf-8 -*-
"""FII Unit 9 — Sallen-and-Key filters, bilingual EN/VI prose (§9.2.5–9.2.7)."""
from fii_common import h4, p, eq, fig

import fiifig09 as F


def body_vi():
    b = []

    b.append(h4("9.2.5 Bộ lọc thông thấp Sallen-and-Key",
                "9.2.5 Sallen-and-Key Low-Pass Filter"))
    b.append(p("Bộ lọc thông thấp Sallen-and-Key được cho trong Hình 9.4. Từ "
               "mạch điện ta có:"))
    b.append(eq("V<sub>o</sub>(s)/V<sub>IN</sub>(s) = "
                "[k/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)] / "
                "[s<sup>2</sup> + s(1/(R<sub>1</sub>C<sub>1</sub>) + "
                "1/(R<sub>2</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>2</sub>C<sub>2</sub>)) + "
                "1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)]"))
    b.append(p("hay:"))
    b.append(eq("ω<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>"
                "C<sub>2</sub>))"))
    b.append(eq("Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>"
                "C<sub>2</sub>)) / [1/(R<sub>1</sub>C<sub>1</sub>) + "
                "1/(R<sub>2</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>2</sub>C<sub>2</sub>)]"))
    b.append(eq("K = k/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)"))
    b.append(fig(4, F.fig_f0904()))

    b.append(h4("9.2.5.1 Thiết kế với R bằng nhau và C bằng nhau",
                "9.2.5.1 Equal R and Equal C Design"))
    b.append(p("Các phương trình thiết kế như sau:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = R = 1/ω<sub>p</sub>"))
    b.append(eq("k = 3 − 1/Q<sub>p</sub>"))

    b.append(h4("9.2.5.2 Thiết kế bộ khuếch đại đơn vị",
                "9.2.5.2 Unity Gain Amplifier Design"))
    b.append(p("Các phương trình thiết kế như sau:"))
    b.append(eq("C<sub>2</sub> = C, C<sub>1</sub> = "
                "4Q<sub>p</sub><sup>2</sup>C"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = R"))
    b.append(eq("CR = 1/(2ω<sub>p</sub>Q<sub>p</sub>)"))
    b.append(p("Để đơn giản ta lấy:"))
    b.append(eq("C<sub>2</sub> = 1"))
    b.append(p("Do đó:"))
    b.append(eq("C<sub>1</sub> = 4Q<sub>p</sub><sup>2</sup>"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = 1/(2ω<sub>p</sub>Q<sub>p</sub>)"))

    b.append(h4("9.2.5.3 Thiết kế Saraga", "9.2.5.3 Saraga Design"))
    b.append(p("Các phương trình thiết kế như sau:"))
    b.append(eq("C<sub>2</sub> = 1, C<sub>1</sub> = √3 Q<sub>p</sub>"))
    b.append(eq("R<sub>1</sub> = 1/(Q<sub>p</sub>ω<sub>p</sub>), "
                "R<sub>2</sub> = 1/(√3 ω<sub>p</sub>)"))
    b.append(eq("k = 4/3 = (1 + r<sub>2</sub>/r<sub>1</sub>)"))

    b.append(h4("9.2.6 Bộ lọc thông cao Sallen-and-Key",
                "9.2.6 Sallen-and-Key High-Pass Filter"))
    b.append(p("Mạch lọc thông cao Sallen-and-Key được cho trong Hình 9.5. "
               "Từ mạch điện ta có:"))
    b.append(eq("V<sub>o</sub>(s)/V<sub>IN</sub>(s) = ks<sup>2</sup> / "
                "[s<sup>2</sup> + s(1/(R<sub>2</sub>C<sub>2</sub>) + "
                "1/(R<sub>2</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>1</sub>C<sub>1</sub>)) + "
                "1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)]"))
    b.append(p("Do đó:"))
    b.append(eq("ω<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>"
                "C<sub>2</sub>))"))
    b.append(eq("Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>"
                "C<sub>2</sub>)) / [1/(R<sub>2</sub>C<sub>2</sub>) + "
                "1/(R<sub>2</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>1</sub>C<sub>1</sub>)]"))
    b.append(eq("K = k(1 + r<sub>2</sub>/r<sub>1</sub>)"))
    b.append(fig(5, F.fig_f0905()))

    b.append(h4("9.2.6.1 Thiết kế với R bằng nhau và C bằng nhau",
                "9.2.6.1 Equal R and Equal C Design"))
    b.append(p("Các phương trình thiết kế như sau:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = 1/ω<sub>p</sub>"))
    b.append(eq("k = 3 − 1/Q<sub>p</sub>"))

    b.append(h4("9.2.6.2 Thiết kế bộ khuếch đại đơn vị",
                "9.2.6.2 Unity Gain Amplifier Design"))
    b.append(p("Với k = 1, các phương trình thiết kế như sau:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = C"))
    b.append(eq("R<sub>1</sub> = R"))
    b.append(eq("R<sub>2</sub> = 4Q<sub>p</sub><sup>2</sup>R"))
    b.append(eq("CR = 1/(2ω<sub>p</sub>Q<sub>p</sub>)"))
    b.append(p("Để đơn giản ta lấy:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(eq("R<sub>1</sub> = R = 1/(2ω<sub>p</sub>Q<sub>p</sub>)"))
    b.append(eq("R<sub>2</sub> = 2Q<sub>p</sub>/ω<sub>p</sub>"))

    b.append(h4("9.2.6.3 Thiết kế Saraga", "9.2.6.3 Saraga Design"))
    b.append(p("Các phương trình thiết kế như sau:"))
    b.append(eq("C<sub>1</sub> = Q<sub>p</sub>, C<sub>2</sub> = √3"))
    b.append(eq("R<sub>1</sub> = 1/(√3 ω<sub>p</sub>Q<sub>p</sub>), "
                "R<sub>2</sub> = 1/ω<sub>p</sub>"))
    b.append(eq("k = 1 + r<sub>2</sub>/r<sub>1</sub> = 4/3"))

    b.append(h4("9.2.7 Bộ lọc thông dải Sallen-and-Key",
                "9.2.7 Sallen-and-Key Band-Pass Filter"))
    b.append(p("Mạch lọc thông dải Sallen-and-Key được cho trong Hình 9.6. "
               "Từ mạch điện ta có:"))
    b.append(eq("V<sub>o</sub>(s)/V<sub>IN</sub>(s) = "
                "(ks/R<sub>1</sub>C<sub>1</sub>) / "
                "[s<sup>2</sup> + s(1/(R<sub>1</sub>C<sub>1</sub>) + "
                "1/(R<sub>3</sub>C<sub>2</sub>) + "
                "1/(R<sub>3</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>2</sub>C<sub>1</sub>)) + "
                "(R<sub>1</sub> + R<sub>2</sub>)/"
                "(R<sub>1</sub>R<sub>2</sub>R<sub>3</sub>C<sub>1</sub>"
                "C<sub>2</sub>)]"))
    b.append(p("Do đó:"))
    b.append(eq("ω<sub>p</sub> = √((R<sub>1</sub> + R<sub>2</sub>)/"
                "(R<sub>1</sub>R<sub>2</sub>R<sub>3</sub>C<sub>1</sub>"
                "C<sub>2</sub>))"))
    b.append(eq("Q<sub>p</sub> = √((R<sub>1</sub> + R<sub>2</sub>)/"
                "(R<sub>1</sub>R<sub>2</sub>R<sub>3</sub>C<sub>1</sub>"
                "C<sub>2</sub>)) / [1/(R<sub>1</sub>C<sub>1</sub>) + "
                "1/(R<sub>3</sub>C<sub>2</sub>) + "
                "1/(R<sub>3</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>2</sub>C<sub>1</sub>)]"))
    b.append(eq("K = k/(R<sub>1</sub>C<sub>1</sub>)"))
    b.append(fig(6, F.fig_f0906()))

    b.append(h4("9.2.7.1 Thiết kế với R bằng nhau và C bằng nhau",
                "9.2.7.1 Equal R and Equal C Design"))
    b.append(p("Các phương trình thiết kế như sau:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = R<sub>3</sub> = "
                "√2/ω<sub>p</sub>"))
    b.append(eq("k = 4 − √2/Q<sub>p</sub>"))

    b.append(h4("9.2.7.2 Thiết kế bộ khuếch đại đơn vị",
                "9.2.7.2 Unity Gain Amplifier Design"))
    b.append(p("Với k = 1, các phương trình thiết kế là:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = C"))
    b.append(eq("R<sub>1</sub> = R<sub>3</sub> = "
                "(9Q<sub>p</sub><sup>2</sup> − 1)R"))
    b.append(eq("R<sub>2</sub> = R"))
    b.append(eq("CR = 3Q<sub>p</sub>/"
                "[(9Q<sub>p</sub><sup>2</sup> − 1)ω<sub>p</sub>]"))
    b.append(p("Để đơn giản:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(p("Do đó:"))
    b.append(eq("R<sub>2</sub> = 3Q<sub>p</sub>/"
                "[(9Q<sub>p</sub><sup>2</sup> − 1)ω<sub>p</sub>]"))
    b.append(eq("R<sub>1</sub> = R<sub>3</sub> = 3Q<sub>p</sub>/ω<sub>p</sub>"))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("9.2.5 Sallen-and-Key Low-Pass Filter",
                "9.2.5 Sallen-and-Key Low-Pass Filter"))
    b.append(p("The Sallen-and-Key low-pass filter is shown in Fig. 9.4. From "
               "the circuit we find that"))
    b.append(eq("V<sub>o</sub>(s)/V<sub>IN</sub>(s) = "
                "[k/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)] / "
                "[s<sup>2</sup> + s(1/(R<sub>1</sub>C<sub>1</sub>) + "
                "1/(R<sub>2</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>2</sub>C<sub>2</sub>)) + "
                "1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)]"))
    b.append(p("or"))
    b.append(eq("ω<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>"
                "C<sub>2</sub>))"))
    b.append(eq("Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>"
                "C<sub>2</sub>)) / [1/(R<sub>1</sub>C<sub>1</sub>) + "
                "1/(R<sub>2</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>2</sub>C<sub>2</sub>)]"))
    b.append(eq("K = k/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)"))
    b.append(fig(4, F.fig_f0904()))

    b.append(h4("9.2.5.1 Equal R and Equal C Design",
                "9.2.5.1 Equal R and Equal C Design"))
    b.append(p("The design equations are as follows:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = R = 1/ω<sub>p</sub>"))
    b.append(eq("k = 3 − 1/Q<sub>p</sub>"))

    b.append(h4("9.2.5.2 Unity Gain Amplifier Design",
                "9.2.5.2 Unity Gain Amplifier Design"))
    b.append(p("The design equations are as follows:"))
    b.append(eq("C<sub>2</sub> = C, C<sub>1</sub> = "
                "4Q<sub>p</sub><sup>2</sup>C"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = R"))
    b.append(eq("CR = 1/(2ω<sub>p</sub>Q<sub>p</sub>)"))
    b.append(p("For simplicity we take"))
    b.append(eq("C<sub>2</sub> = 1"))
    b.append(p("Therefore"))
    b.append(eq("C<sub>1</sub> = 4Q<sub>p</sub><sup>2</sup>"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = 1/(2ω<sub>p</sub>Q<sub>p</sub>)"))

    b.append(h4("9.2.5.3 Saraga Design", "9.2.5.3 Saraga Design"))
    b.append(p("The design equations are as follows:"))
    b.append(eq("C<sub>2</sub> = 1, C<sub>1</sub> = √3 Q<sub>p</sub>"))
    b.append(eq("R<sub>1</sub> = 1/(Q<sub>p</sub>ω<sub>p</sub>), "
                "R<sub>2</sub> = 1/(√3 ω<sub>p</sub>)"))
    b.append(eq("k = 4/3 = (1 + r<sub>2</sub>/r<sub>1</sub>)"))

    b.append(h4("9.2.6 Sallen-and-Key High-Pass Filter",
                "9.2.6 Sallen-and-Key High-Pass Filter"))
    b.append(p("The Sallen-and-Key high-pass filter circuit is shown in "
               "Fig. 9.5. From the circuit we get"))
    b.append(eq("V<sub>o</sub>(s)/V<sub>IN</sub>(s) = ks<sup>2</sup> / "
                "[s<sup>2</sup> + s(1/(R<sub>2</sub>C<sub>2</sub>) + "
                "1/(R<sub>2</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>1</sub>C<sub>1</sub>)) + "
                "1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)]"))
    b.append(p("Thus,"))
    b.append(eq("ω<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>"
                "C<sub>2</sub>))"))
    b.append(eq("Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>"
                "C<sub>2</sub>)) / [1/(R<sub>2</sub>C<sub>2</sub>) + "
                "1/(R<sub>2</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>1</sub>C<sub>1</sub>)]"))
    b.append(eq("K = k(1 + r<sub>2</sub>/r<sub>1</sub>)"))
    b.append(fig(5, F.fig_f0905()))

    b.append(h4("9.2.6.1 Equal R and Equal C Design",
                "9.2.6.1 Equal R and Equal C Design"))
    b.append(p("The design equations are as follows:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = 1/ω<sub>p</sub>"))
    b.append(eq("k = 3 − 1/Q<sub>p</sub>"))

    b.append(h4("9.2.6.2 Unity Gain Amplifier Design",
                "9.2.6.2 Unity Gain Amplifier Design"))
    b.append(p("With k = 1, the design equations are as follows:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = C"))
    b.append(eq("R<sub>1</sub> = R"))
    b.append(eq("R<sub>2</sub> = 4Q<sub>p</sub><sup>2</sup>R"))
    b.append(eq("CR = 1/(2ω<sub>p</sub>Q<sub>p</sub>)"))
    b.append(p("For simplicity we take"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(eq("R<sub>1</sub> = R = 1/(2ω<sub>p</sub>Q<sub>p</sub>)"))
    b.append(eq("R<sub>2</sub> = 2Q<sub>p</sub>/ω<sub>p</sub>"))

    b.append(h4("9.2.6.3 Saraga Design", "9.2.6.3 Saraga Design"))
    b.append(p("The design equations are as follows:"))
    b.append(eq("C<sub>1</sub> = Q<sub>p</sub>, C<sub>2</sub> = √3"))
    b.append(eq("R<sub>1</sub> = 1/(√3 ω<sub>p</sub>Q<sub>p</sub>), "
                "R<sub>2</sub> = 1/ω<sub>p</sub>"))
    b.append(eq("k = 1 + r<sub>2</sub>/r<sub>1</sub> = 4/3"))

    b.append(h4("9.2.7 Sallen-and-Key Band-Pass Filter",
                "9.2.7 Sallen-and-Key Band-Pass Filter"))
    b.append(p("The Sallen-and-Key band-pass filter circuit is shown in "
               "Fig. 9.6. From the circuit we get"))
    b.append(eq("V<sub>o</sub>(s)/V<sub>IN</sub>(s) = "
                "(ks/R<sub>1</sub>C<sub>1</sub>) / "
                "[s<sup>2</sup> + s(1/(R<sub>1</sub>C<sub>1</sub>) + "
                "1/(R<sub>3</sub>C<sub>2</sub>) + "
                "1/(R<sub>3</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>2</sub>C<sub>1</sub>)) + "
                "(R<sub>1</sub> + R<sub>2</sub>)/"
                "(R<sub>1</sub>R<sub>2</sub>R<sub>3</sub>C<sub>1</sub>"
                "C<sub>2</sub>)]"))
    b.append(p("Thus,"))
    b.append(eq("ω<sub>p</sub> = √((R<sub>1</sub> + R<sub>2</sub>)/"
                "(R<sub>1</sub>R<sub>2</sub>R<sub>3</sub>C<sub>1</sub>"
                "C<sub>2</sub>))"))
    b.append(eq("Q<sub>p</sub> = √((R<sub>1</sub> + R<sub>2</sub>)/"
                "(R<sub>1</sub>R<sub>2</sub>R<sub>3</sub>C<sub>1</sub>"
                "C<sub>2</sub>)) / [1/(R<sub>1</sub>C<sub>1</sub>) + "
                "1/(R<sub>3</sub>C<sub>2</sub>) + "
                "1/(R<sub>3</sub>C<sub>1</sub>) + "
                "(1 − k)/(R<sub>2</sub>C<sub>1</sub>)]"))
    b.append(eq("K = k/(R<sub>1</sub>C<sub>1</sub>)"))
    b.append(fig(6, F.fig_f0906()))

    b.append(h4("9.2.7.1 Equal R and Equal C Design",
                "9.2.7.1 Equal R and Equal C Design"))
    b.append(p("The design equations are as follows:"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(eq("R<sub>1</sub> = R<sub>2</sub> = R<sub>3</sub> = "
                "√2/ω<sub>p</sub>"))
    b.append(eq("k = 4 − √2/Q<sub>p</sub>"))

    b.append(h4("9.2.7.2 Unity Gain Amplifier Design",
                "9.2.7.2 Unity Gain Amplifier Design"))
    b.append(p("With k = 1, the design equations are"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = C"))
    b.append(eq("R<sub>1</sub> = R<sub>3</sub> = "
                "(9Q<sub>p</sub><sup>2</sup> − 1)R"))
    b.append(eq("R<sub>2</sub> = R"))
    b.append(eq("CR = 3Q<sub>p</sub>/"
                "[(9Q<sub>p</sub><sup>2</sup> − 1)ω<sub>p</sub>]"))
    b.append(p("For simplicity"))
    b.append(eq("C<sub>1</sub> = C<sub>2</sub> = 1"))
    b.append(p("Therefore"))
    b.append(eq("R<sub>2</sub> = 3Q<sub>p</sub>/"
                "[(9Q<sub>p</sub><sup>2</sup> − 1)ω<sub>p</sub>]"))
    b.append(eq("R<sub>1</sub> = R<sub>3</sub> = 3Q<sub>p</sub>/ω<sub>p</sub>"))
    return "".join(b)
