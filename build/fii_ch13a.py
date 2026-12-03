# -*- coding: utf-8 -*-
"""FII Unit 13A — Optoelectronic Sensors, sections 13.1-13.3, bilingual EN/VI prose."""
from fii_common import h4, p, eq, fig

import fiifig13 as F


EQ1 = "I = (nμ<sub>n</sub> + pμ<sub>p</sub>)eE"
EQ2 = "σ = Conductivity = (nμ<sub>n</sub> + pμ<sub>p</sub>)e"
EQ3 = "λ<sub>C</sub> = 1.24/E<sub>G</sub> microns or micrometers"
EQ4 = "i = eP<sub>r</sub>τ/T<sub>t</sub>"
EQ5 = "I = I<sub>s</sub> + I<sub>o</sub>(1 − e<sup>V/(ηV<sub>T</sub>)</sup>)"
EQ6 = "I ≈ I<sub>s</sub> + I<sub>o</sub>"


def body_vi():
    b = []

    b.append(h4("13.1 Quang dẫn", "13.1 Photoconductivity"))
    b.append(p("Độ dẫn của một vật liệu tỉ lệ với nồng độ các hạt mang điện "
               "có mặt trong vật liệu đó. Mật độ dòng điện, tính bằng "
               "Ampere/(mét)<sup>2</sup>, có thể được biểu diễn như sau:"))
    b.append(eq(EQ1))
    b.append(p("trong đó n là độ lớn của nồng độ electron tự do; p là độ lớn của "
               "nồng độ lỗ trống; σ là độ dẫn; μ<sub>n</sub> là độ linh động của "
               "electron (cm<sup>2</sup>/(V·giây)); μ<sub>p</sub> là độ linh động "
               "của lỗ trống (cm<sup>2</sup>/(V·giây)). Bây giờ"))
    b.append(eq(EQ2))
    b.append(p("trong đó E là cường độ trường điện; e là điện tích electron. "
               "Đối với chất bán dẫn nội tại, n = p = n<sub>i</sub> là nồng độ "
               "nội tại (đơn vị: cm<sup>−3</sup>). Năng lượng bức xạ chiếu vào "
               "chất bán dẫn làm đứt các liên kết cộng hóa trị và tạo ra các cặp "
               "lỗ trống–electron. Số hạt sinh ra sẽ vượt quá số hạt sinh ra do "
               "nhiệt. Do đó điện trở của vật liệu giảm khi số hạt mang điện "
               "tăng. Vì vậy thiết bị này được gọi là quang trở hoặc photoconductor. "
               "Với sự thay đổi cường độ ánh sáng 100 foot-candle, điện trở của "
               "quang trở có thể thay đổi vài kΩ. Năng lượng tối thiểu của một "
               "photon cần thiết để kích thích nội tại chính là năng lượng vùng "
               "cấm E<sub>G</sub> (electron volt) của vật liệu bán dẫn. Bước sóng "
               "ngưỡng của ánh sáng tới được cho bởi:"))
    b.append(eq(EQ3))
    b.append(p("Đối với Si, E<sub>G</sub> = 1,1 eV, do đó λ<sub>C</sub> = 1,13 "
               "micron. Đối với Ge, E<sub>G</sub> = 0,72 eV, do đó "
               "λ<sub>C</sub> = 1,73 micron."))

    b.append(h4("13.2 Dòng quang", "13.2 Photocurrent"))
    b.append(p("Dòng ổn định được cho bởi"))
    b.append(eq(EQ4))
    b.append(p("trong đó P<sub>r</sub> là tốc độ sinh hạt mang điện bởi ánh sáng; "
               "τ là thời gian sống trung bình của các hạt mới sinh trước khi "
               "tái hợp; T<sub>t</sub> là thời gian di chuyển trung bình để các "
               "hạt tới tiếp điểm Ohmic."))
    b.append(p("Một trong những tế bào quang dẫn thương mại được dùng phổ biến "
               "nhất là Cds (cadmium sulphide) với tạp chất antimony năm hóa trị. "
               "Điện trở thay đổi từ 2 MΩ đến 10 Ω khi chuyển từ tối sang sáng. "
               "Cds có khả năng tản nhiệt cao và độ nhạy xuất sắc trong dải "
               "nhìn thấy. Công suất tiêu tán lớn hơn 300 mW. Tế bào selenium "
               "nhạy trong toàn bộ dải nhìn thấy, đặc biệt về phía đầu xanh của "
               "quang phổ."))

    b.append(h4("13.3 Diode quang bán dẫn",
                "13.3 The Semiconductor Photodiode"))
    b.append(p("Nếu một tiếp chuyển p–n phân cực ngược được chiếu sáng tại tiếp "
               "chuyển, dòng điện thay đổi gần như tuyến tính với thông lượng "
               "ánh sáng. Hiệu ứng này được ứng dụng trong diode quang bán dẫn. "
               "Dòng bão hòa ngược I<sub>o</sub> trong diode p–n tỉ lệ với nồng "
               "độ p<sub>n0</sub> và n<sub>p0</sub> của các hạt mang điện thiểu "
               "số trong vùng n và vùng p, tương ứng."))
    b.append(p("Đặc tính Volt–Ampere được cho bởi"))
    b.append(eq(EQ5))
    b.append(p("trong đó I<sub>s</sub> là dòng ngắn mạch và sẽ tỉ lệ với cường độ "
               "dòng ánh sáng dưới phân cực ngược lớn (V dương cho phân cực thuận "
               "và âm cho phân cực ngược):"))
    b.append(eq(EQ6))
    b.append(p("Tham số (η) bằng 1 đối với germanium và bằng 2 đối với silicon. "
               "V<sub>T</sub> là tương đương điện áp của nhiệt độ. Mạch tương "
               "đương của diode quang phân cực ngược được thể hiện trong "
               "Hình 13.1."))
    b.append(fig(1, F.fig_f1301()))
    b.append(p("Ký hiệu L biểu thị thông lượng ánh sáng tính bằng lumen, còn K "
               "là hằng số tỉ lệ trong khoảng 10 đến 50 mA/lumen. Dòng bão hòa "
               "ngược I<sub>o</sub> tăng gấp đôi sau mỗi lần nhiệt độ tăng 10°C. "
               "Độ nhạy điển hình là 10 mA/lumen. Lumen được định nghĩa sao cho "
               "1 W ánh sáng ở λ = 0,55 micron có thể tạo ra 680 lumen. Đặc tính "
               "của diode quang được thể hiện trong Hình 13.2."))
    b.append(fig(2, F.fig_f1302()))
    b.append(p("Một lumen trên mỗi foot vuông bằng một foot candle. Phototransistor "
               "p–n–p tạo ra khuếch đại điện nhưng có hằng số thời gian lớn hơn. "
               "Nó nhạy hơn diode quang, dù nguyên lý hoạt động cơ bản vẫn giống "
               "như diode quang."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("13.1 Photoconductivity", "13.1 Photoconductivity"))
    b.append(p("The conductivity of a material is proportional to the "
               "concentration of charge carriers present in it. Current density "
               "in Ampere/(metre)<sup>2</sup> can be expressed as follows:"))
    b.append(eq(EQ1))
    b.append(p("where n is the magnitude of free electron concentration; p is "
               "the magnitude of hole concentration; σ is the conductivity; "
               "μ<sub>n</sub> is the electron mobility (cm<sup>2</sup>/V-sec); "
               "μ<sub>p</sub> is the hole mobility (cm<sup>2</sup>/V-sec). Now"))
    b.append(eq(EQ2))
    b.append(p("where E is the electric field; e is the electronic charge. For "
               "intrinsic semiconductor n = p = n<sub>i</sub> = intrinsic "
               "concentration (unit: cm<sup>−3</sup>). The radiant energy falls "
               "on the semiconductor causing covalent bonds to be broken and "
               "hole–electron pairs to be created. This will be excess of those "
               "generated thermally. The resistance of the material decreases "
               "due to increase of current carriers. Hence such a device is "
               "called a photoconductor or photoresistor. For a light intensity "
               "change of 100 ft-candle the resistance of photoconductor may "
               "change by several kΩ. The minimum energy of a photon required "
               "for intrinsic excitation is the forbidden-gap energy E<sub>G</sub> "
               "(electron volt) of the semiconductor material. The threshold "
               "wavelength of incident light is given by"))
    b.append(eq(EQ3))
    b.append(p("For Si, E<sub>G</sub> = 1.1 eV, therefore λ<sub>C</sub> = 1.13 "
               "micron. For Ge, E<sub>G</sub> = 0.72 eV, therefore "
               "λ<sub>C</sub> = 1.73 micron."))

    b.append(h4("13.2 Photocurrent", "13.2 Photocurrent"))
    b.append(p("Steady-state current is given by"))
    b.append(eq(EQ4))
    b.append(p("where P<sub>r</sub> is the rate at which carriers are produced by "
               "light; τ is the average life time of newly created carriers "
               "before they recombine; T<sub>t</sub> is the average transit time "
               "for carriers to reach the Ohmic contact."))
    b.append(p("One of the most commonly used commercial photoconductivity cell "
               "is Cds (cadmium sulphide) with antimony as pentavalent impurity. "
               "Resistance varies from 2 MΩ to 10 Ω for dark to bright light. "
               "Cds has high dissipation capability and excellent sensitivity in "
               "the visible spectrum. Power dissipation is more than 300 mW. A "
               "selenium cell is sensitive throughout the visible and "
               "particularly toward the blue end of the spectrum."))

    b.append(h4("13.3 The Semiconductor Photodiode",
                "13.3 The Semiconductor Photodiode"))
    b.append(p("If a reverse biased p–n junction is illuminated at the junction, "
               "the current varies almost linearly with light flux. The effect "
               "is utilised in the semiconductor photodiode. The reverse "
               "saturation current I<sub>o</sub> in p–n diode is proportional to "
               "the concentrations p<sub>n0</sub> and n<sub>p0</sub> of minority "
               "carriers in the n and p region, respectively."))
    b.append(p("Volt–Ampere characteristic are given by"))
    b.append(eq(EQ5))
    b.append(p("where I<sub>s</sub> is the short-circuit current and it will be "
               "proportional to light intensity current under large reverse bias "
               "(V is +ve for forward bias and −ve for reverse bias):"))
    b.append(eq(EQ6))
    b.append(p("The parameter (η) is unity for germanium and two for silicon. "
               "V<sub>T</sub> is the Volt equivalent of temperature. The "
               "equivalent circuit of reverse-biased photodiode is shown in "
               "Fig. 13.1."))
    b.append(fig(1, F.fig_f1301()))
    b.append(p("The symbol L represents light flux in lumens, K is the "
               "proportionality constant in the range of 10 to 50 mA/lumen. The "
               "reverse saturation current I<sub>o</sub> doubles for every 10°C. "
               "Its typical sensitivity is 10 mA/lumen. The lumen is defined so "
               "that 1 W of light at λ = 0.55 microns can produce 680 lumen. The "
               "photodiode characteristics are shown in Fig. 13.2."))
    b.append(fig(2, F.fig_f1302()))
    b.append(p("One lumen per square feet is equal to one foot candle. A p–n–p "
               "phototransistor provides electrical amplification but has larger "
               "time constant. It is more sensitive than photodiode, though the "
               "basic principle of operation is the same as photodiode."))
    return "".join(b)
