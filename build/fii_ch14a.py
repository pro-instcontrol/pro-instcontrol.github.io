# -*- coding: utf-8 -*-
"""FII Unit 14A - pH and Viscosity Measurement, sections 14.1-14.3.7."""
from fii_common import h4, p, eq, fig, table

import fiifig14 as F

EQ1 = "pH = − log<sub>10</sub> [H<sup>+</sup>]"
EQ2 = "V<sub>0</sub> = −2.30 (RT/F) log(C<sub>H</sub>/C<sub>R</sub>)"
EQ3 = "V<sub>0</sub> = −1.98 × 10<sup>−4</sup> T in pH units"

TABLE_VI = [
    ("Axit sunfuric", "0.3"),
    ("Nước chanh", "2.3"),
    ("Giấm", "2.9"),
    ("Nước cam", "4.3"),
    ("Axit boric", "5.0"),
    ("Sữa", "6.7"),
    ("Nước cất", "7.0"),
    ("Máu", "7.5"),
    ("Nước biển", "7.9"),
    ("Amoniac", "11.3"),
    ("Thuốc tẩy", "12.5"),
]
TABLE_EN = [
    ("Sulphuric acid", "0.3"),
    ("Lemon juice", "2.3"),
    ("Vinegar", "2.9"),
    ("Orange juice", "4.3"),
    ("Boric acid", "5.0"),
    ("Milk", "6.7"),
    ("Distilled water", "7.0"),
    ("Blood", "7.5"),
    ("Sea water", "7.9"),
    ("Ammonia", "11.3"),
    ("Bleach", "12.5"),
]


def body_vi():
    b = []
    b.append(h4("14.1 Mở đầu về pH", "14.1 Introduction to pH"))
    b.append(p("pH đo số gram ion hydrogen có trong một lít dung dịch. Về mặt "
               "toán học, người ta biểu diễn nó bằng logarit âm của nồng độ ion "
               "hydrogen:"))
    b.append(eq(EQ1, num="14.1"))
    b.append(p("trong đó [H<sup>+</sup>] là nồng độ ion hydrogen trong dung dịch. "
               "Giá trị pH có thể nằm trong khoảng 0 đến 14; 0 mô tả tính axit cực "
               "mạnh và 14 mô tả tính kiềm cực mạnh. Nước cất có pH bằng 7. Khi giá "
               "trị pH thay đổi một đơn vị, tính axit hoặc tính kiềm thay đổi theo "
               "hệ số 10. Thang pH được cho trong Hình 14.1."))
    b.append(fig(1, F.fig_f1401()))

    b.append(h4("14.2 Vì sao đo pH quan trọng?",
                "14.2 Why is pH Measurement Important?"))
    b.append(p("Đo pH của dung dịch là cần thiết để xác định chất lỏng có tính "
               "axit, kiềm hay trung tính. Phép đo được dùng trong công nghiệp "
               "thực phẩm và đồ uống, bể cá cảnh, nông nghiệp, làm vườn, nhiếp "
               "ảnh màu và nhiều lĩnh vực khác. pH của chất lỏng cũng cần được "
               "theo dõi trong nhiều hệ thống ngưng tụ để kiểm soát ăn mòn, trong "
               "sản xuất dược phẩm để đạt năng suất cao nhất, trong chế biến thực "
               "phẩm để giảm hư hỏng và cải thiện hương vị, cùng vô số quá trình "
               "hóa học. Theo dõi liên tục pH máu là cần thiết để điều trị đúng "
               "bệnh nhân gặp rối loạn chuyển hóa và hô hấp. Giá trị pH của một số "
               "chất thường gặp được cho trong Bảng 14.1."))
    b.append(table(("Chất", "pH"), TABLE_VI,
                   caption="Bảng 14.1 · Giá trị pH của một số chất thường gặp."))

    b.append(h4("14.3 Đầu dò pH", "14.3 pH Probe"))
    b.append(p("Cách truyền thống để biểu thị nồng độ ion hydrogen là dùng giấy "
               "quỳ, nhưng giấy quỳ không cho giá trị chính xác mà chỉ cho kết quả "
               "định tính. Vì vậy, để đo định lượng người ta dùng đầu dò dựa trên "
               "điện cực."))

    b.append(h4("14.3.1 Chức năng của điện cực",
                "14.3.1 Functions of Electrode"))
    b.append(p("Phép đo pH yêu cầu nhúng một điện cực vào dung dịch. Tại điện cực "
               "phát sinh một thế điện hóa và tạo thành một nửa tế bào điện giải; "
               "đây gọi là tế bào đo. Cần một điện cực thứ hai để cung cấp thế "
               "chuẩn và hoàn thiện tế bào cùng mạch điện; điện cực này gọi là tế "
               "bào tham chiếu. Tổng đại số của thế từ hai nửa tế bào tỉ lệ với nồng "
               "độ ion hydrogen trong dung dịch. Điện cực thủy tinh đo được cho "
               "trong Hình 14.2."))

    b.append(h4("14.3.2 Điện cực thủy tinh", "14.3.2 The Glass Electrode"))
    b.append(p("Điện cực hoạt động theo nguyên lí có thể quan sát một thế khi hai dung dịch "
               "có nồng độ ion hydrogen khác nhau được ngăn cách bởi một thành "
               "thủy tinh mỏng. Thế này là hàm của hai nồng độ. Một dung dịch đệm "
               "được chứa trong điện cực thủy tinh được bịt kín vĩnh viễn và được "
               "bao quanh bởi dung dịch cần đo. Dung dịch đệm có nồng độ ion "
               "hydrogen không đổi, nên thế tại điện cực phụ thuộc vào nồng độ "
               "ion hydrogen của dung dịch đo."))
    b.append(p("Mối nối lỏng được tạo bởi một lỗ nhỏ trên điện cực, được phủ bởi "
               "nắp thủy tinh mờ. Nhờ đó potassium chloride thoát chậm từ điện cực "
               "vào chất lỏng đang đo. Thế tại điện cực tham chiếu cũng không đổi. "
               "pH là thông số nhạy nhiệt độ, vì vậy cần bù sai số nhiệt độ; một "
               "RTD đơn giản được dùng cho mục đích này. Có thể đặt điện cực pH "
               "trong bình chứa hoặc trong đường ống chất lỏng. Điện cực thủy tinh "
               "calomel dùng được ở nhiệt độ chất lỏng từ 1°C đến 100°C."))
    b.append(fig(2, F.fig_f1402()))

    b.append(h4("14.3.3 Điện cực tham chiếu", "14.3.3 Reference Electrode"))
    b.append(p("Điện cực calomel là điện cực tham chiếu được dùng phổ biến nhất. "
               "Calomel (thủy ngân và thủy ngân clorua) chứa trong ống bên trong "
               "và bao phủ một dây platinum. Dung dịch potassium chloride bão hòa "
               "tiếp xúc với dung dịch đang đo bao quanh điện cực tham chiếu. "
               "Điện cực calomel được cho trong Hình 14.3."))
    b.append(fig(3, F.fig_f1403()))

    b.append(h4("14.3.4 Đầu dò pH kết hợp", "14.3.4 Combined pH Probe"))
    b.append(p("Dạng phổ biến nhất là đầu dò pH kết hợp như Hình 14.4. Đầu dò "
               "thủy tinh kết hợp chứa hai điện cực, một điện cực đo và một điện "
               "cực tham chiếu, được ngăn cách bởi vách thủy tinh rắn. Điện cực "
               "tham chiếu là điện cực được che, nhúng trong dung dịch đệm cung "
               "cấp suất điện động tham chiếu ổn định, thường là 0 V. Đầu của điện "
               "cực đo được bao bọc bởi màng thủy tinh nhạy pH ở đầu dưới cùng; "
               "màng này cho ion khuếch tán theo nồng độ ion hydrogen trong chất "
               "lỏng bên ngoài. Vì vậy điện cực đo phát suất điện động tỉ lệ với "
               "pH. Đặc tính của điện cực thủy tinh phụ thuộc nhiệt độ môi trường, "
               "với cả độ trễ không và độ trễ độ nhạy, nên cần bù nhiệt độ. Thường "
               "hiệu chuẩn đầu ra của hệ thống trước khi dùng bằng cách nhúng đầu "
               "dò vào các dung dịch có giá trị pH tham chiếu."))
    b.append(fig(4, F.fig_f1404()))

    b.append(h4("14.3.5 Phạm vi đo pH thực tế",
                "14.3.5 Practical Range of pH Measurement"))
    b.append(p("Phạm vi đo pH thực tế là 1 đến 12. Sự nhiễm bẩn điện cực trong "
               "chất lỏng có tính kiềm cao trở thành vấn đề nghiêm trọng. Thủy "
               "tinh cũng bắt đầu hòa tan trong dung dịch axit chứa fluoride, và "
               "đây là hạn chế sử dụng khác."))

    b.append(h4("14.3.6 Điện áp ra của đầu dò pH",
                "14.3.6 The Voltage Output of pH Probe"))
    b.append(p("Thế thuần tại đầu dò pH được cho bởi"))
    b.append(eq(EQ2, num="14.2"))
    b.append(p("trong đó R là hằng số khí phổ dụng (=8314 J/kgmolK); T là nhiệt độ "
               "tuyệt đối (K); F là hằng số Faraday (=9.647 × 10⁷ C/kgmol); C<sub>H</sub> "
               "là nồng độ ion hydrogen trong dung dịch; C<sub>R</sub> là nồng độ "
               "trong điện cực thủy tinh (=1.0 với 1 N HCl). Sau khi thay tất cả "
               "giá trị, điện áp ra được viết lại là"))
    b.append(eq(EQ3))

    b.append(h4("14.3.7 Bộ khuếch đại pH", "14.3.7 pH Amplifier"))
    b.append(p("Đầu dò pH có trở kháng nguồn khoảng 100 MΩ vì điện cực làm bằng "
               "thủy tinh. Bộ khuếch đại một chiều có trở kháng đầu vào rất cao là "
               "lựa chọn phù hợp; trở kháng đầu vào nên vào cỡ 10<sup>10</sup> đến "
               "10<sup>12</sup> Ω. Bộ khuếch đại đo nên được tạo từ op-amp có tầng "
               "vi sai đầu vào trở kháng cao. Op-amp tốt nhất dùng tầng vi sai đầu "
               "vào MOSFET, chế tạo theo công nghệ BiCMOS, cho trở kháng đầu vào "
               "10<sup>12</sup> Ω. Op-amp AD 5449 của Analog Devices là một ví dụ "
               "như vậy."))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("14.1 Introduction to pH", "14.1 Introduction to pH"))
    b.append(p("pH is the measurement of the number of grams of hydrogen ions per "
               "litre of a solution. Mathematically, it is expressed as negative "
               "logarithmic of hydrogen ion concentration:"))
    b.append(eq(EQ1, num="14.1"))
    b.append(p("where [H<sup>+</sup>] is the hydrogen ion concentration in the "
               "solution. The value of pH can range from 0 to 14, where 0 describes "
               "extreme acidity and 14 describes extreme alkalinity. Distilled "
               "water has a pH of 7. As pH values change by one unit, the acidity "
               "or alkalinity values change by a factor of 10. The pH scale is "
               "shown in Fig. 14.1."))
    b.append(fig(1, F.fig_f1401()))

    b.append(h4("14.2 Why is pH Measurement Important?",
                "14.2 Why is pH Measurement Important?"))
    b.append(p("Measurement of pH of a solution is necessary to judge whether the "
               "liquid is acidic, alkaline, or neutral. The measurement is "
               "necessary in food and beverage industry, aquarium, agriculture, "
               "gardening, colour photography, etc. Also the measurement of pH of "
               "liquids is necessary in many condensate systems as a check on "
               "corrosion, in pharmaceutical and drug production for maximum "
               "yield, in food manufacture to reduce spoilage and improve taste, "
               "and in innumerable chemical process. The continuous monitoring of "
               "blood pH is essential for the proper treatment of patients "
               "suffering from metabolic and respiratory problems. The pH values "
               "of some common substances are given in Table 14.1."))
    b.append(table(("Substance", "pH"), TABLE_EN,
                   caption="Table 14.1 · pH values of some common substances."))

    b.append(h4("14.3 pH Probe", "14.3 pH Probe"))
    b.append(p("Traditional method of indicating hydrogen ion concentration is "
               "the use of litmus paper that does not give exact value. It is a "
               "qualitative measurement. Therefore, for quantitative measurement "
               "the electrode-based probe is to be used."))

    b.append(h4("14.3.1 Functions of Electrode",
                "14.3.1 Functions of Electrode"))
    b.append(p("The pH measurement method requires that an electrode be immersed "
               "in the solution. An electrolytic potential is produced at the "
               "electrode which forms an electrolytic half cell. This is called "
               "the measuring cell. A second electrode is required to provide a "
               "standard potential and to complete the cell and electrical "
               "circuit. It is called the reference cell. The algebraic sum of "
               "the potentials of two half cells is proportional to the "
               "concentration of hydrogen ions in the solution. The measuring "
               "glass electrode is shown in Fig. 14.2."))

    b.append(h4("14.3.2 The Glass Electrode", "14.3.2 The Glass Electrode"))
    b.append(p("It operates on the principle that a potential is observed between "
               "two solutions of different hydrogen ion concentrations when they "
               "are separated by a thin glass well. This potential is a function "
               "of two concentrations. A buffer solution is contained in the "
               "permanently sealed glass electrode, which is surrounded by the "
               "solution whose pH is being measured. The buffer solution has a "
               "constant hydrogen ion concentration. The potential at the "
               "electrode, therefore, depends on the hydrogen ion concentration "
               "of the measured solution."))
    b.append(p("The liquid junction is provided by a small hole in the electrode "
               "over which a ground glass cap is placed. Thus, potassium chloride "
               "slowly escapes from the electrode into the measured liquid. The "
               "potential at the reference electrode is also constant. pH is a "
               "temperature-sensitive process parameter. Consequently, a "
               "temperature error must be compensated. A simple RTD is "
               "incorporated to make this compensation. The pH electrodes can be "
               "placed in the vessel or in the liquid pipeline. The glass calomel "
               "electrode can be used at liquid temperatures between 1°C and "
               "100°C."))
    b.append(fig(2, F.fig_f1402()))

    b.append(h4("14.3.3 Reference Electrode", "14.3.3 Reference Electrode"))
    b.append(p("The calomel electrode is the most commonly used reference "
               "electrode. The calomel (mercury and mercurous chloride) is "
               "contained in the inner tube and covers a platinum wire. A "
               "saturated solution of potassium chloride is in contact with the "
               "measured solution that surrounds the reference electrode. A "
               "calomel electrode is shown in Fig. 14.3."))
    b.append(fig(3, F.fig_f1403()))

    b.append(h4("14.3.4 Combined pH Probe", "14.3.4 Combined pH Probe"))
    b.append(p("The most common forms of pH measurement is the combined pH probe "
               "which is shown in Fig. 14.4. The combined glass probe consists of "
               "a glass probe containing two electrodes, a measuring one and a "
               "reference one, separated by a solid glass partition. The reference "
               "electrode is a screened electrode, immersed in a buffer solution "
               "which provides a stable reference emf and it is usually 0 V. The "
               "tip of the measuring electrode is surrounded by a pH-sensitive "
               "glass membrane at the lower most end of the probe which permits "
               "the diffusion of ions according to the hydrogen ion concentration "
               "in the fluid outside the probe. The measuring electrode, therefore, "
               "generates an emf proportional to pH. The characteristics of glass "
               "electrode are dependent on ambient temperature with both zero "
               "drift and sensitivity drift. Thus, the temperature compensation "
               "is needed. It is normally achieved through calibrating the system "
               "output before use by immersing the probe in solutions at reference "
               "pH values."))
    b.append(fig(4, F.fig_f1404()))

    b.append(h4("14.3.5 Practical Range of pH Measurement",
                "14.3.5 Practical Range of pH Measurement"))
    b.append(p("The practical range of pH measurement is 1 to 12. The electrode "
               "contamination in high alkaline liquid becomes a serious problem. "
               "The glass starts to dissolve in acid solutions containing "
               "fluoride and this represents a further limitation of use."))

    b.append(h4("14.3.6 The Voltage Output of pH Probe",
                "14.3.6 The Voltage Output of pH Probe"))
    b.append(p("The net potential in the pH probe is given by"))
    b.append(eq(EQ2, num="14.2"))
    b.append(p("where R is the universal gas constant (=8314 J/kgmolK); T is the "
               "absolute temperature (in K); F is the Faraday's constant (=9.647 "
               "× 10⁷ C/kgmol); C<sub>H</sub> is the hydrogen ion concentration in "
               "solution; C<sub>R</sub> is the concentration in glass electrode "
               "(=1.0 for 1 N HCl). Inserting all the values, the output voltage "
               "can be expressed as"))
    b.append(eq(EQ3))

    b.append(h4("14.3.7 pH Amplifier", "14.3.7 pH Amplifier"))
    b.append(p("The pH probe has source impedance of the order of 100 MΩ, because "
               "the electrode is made of glass. A very high input impedance dc "
               "amplifier is a good choice. The input impedance of the amplifier "
               "should be of the order of 10<sup>10</sup> to 10<sup>12</sup> Ω. An "
               "instrumentation amplifier should be made of op-amp which has high "
               "input impedance differential stage. Op-amp should preferably be "
               "made of MOSFET input differential stage and it is implemented in "
               "BiCMOS process. This will lead to an input impedance of 10<sup>12</sup> "
               "Ω. Analog device AD 5449 op-amp is such a device."))
    return "".join(b)
