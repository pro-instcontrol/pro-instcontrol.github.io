# -*- coding: utf-8 -*-
"""FII Unit 17B - Pollution Measurement, sections 17.7-17.11.1."""
from fii_common import h4, p, eq, ol, table

EQ3 = "CH<sup>*</sup> + O → CHO<sup>+</sup> + e<sup>−</sup>"
EQ4 = ("Index value = <span style=\"display:inline-block;text-align:center;"
       "vertical-align:middle\">Pollutant concentration<br><span "
       "style=\"border-top:1px solid currentColor\">Pollutant goal "
       "concentration</span></span> × 100")

T171_VI = [
    ("Ozone", "0.10 ppm", "1 hour"),
    ("Nitrogen dioxide", "0.12 ppm", "1 hour"),
    ("Sulphur dioxide", "0.20 ppm", "1 hour"),
    ("Carbon monoxide", "9 ppm", "8 hour"),
    ("PM 10", "50 μg/m³", "24 hour"),
]
T171_EN = [
    ("Ozone", "0.10 ppm", "1 hour"),
    ("Nitrogen dioxide", "0.12 ppm", "1 hour"),
    ("Sulphur dioxide", "0.20 ppm", "1 hour"),
    ("Carbon monoxide", "9 ppm", "8 hour"),
    ("PM 10", "50 μg/m³", "24 hour"),
]
T172_VI = [("Visibility", "20 km", "1 hour")]
T172_EN = [("Visibility", "20 km", "1 hour")]
T173_VI = [
    ("0–50", "Good", "Green"),
    ("51–100", "Marginal", "Yellow"),
    ("101–200", "Unhealthy (poor)", "Orange"),
    ("201–300", "Very unhealthy (very poor)", "Red"),
    ("301+", "Critical", "Purple"),
]
T173_EN = [
    ("0–50", "Good", "Green"),
    ("51–100", "Marginal", "Yellow"),
    ("101–200", "Unhealthy (poor)", "Orange"),
    ("201–300", "Very unhealthy (very poor)", "Red"),
    ("301+", "Critical", "Purple"),
]

AQI_VI = [
    "Thông báo và cảnh báo cho công chúng về nguy cơ tiếp xúc với mức ô nhiễm "
    "hàng ngày.",
    "Thực hiện các biện pháp quản lý nhằm cải thiện AQI.",
]


def body_vi():
    b = []

    b.append(h4("17.7 Máy phân tích sulphur dioxide",
                "17.7 Sulphur Dioxide Analyzer"))
    b.append(p("Phân tích sulphur dioxide dựa trên nguyên lí quang phổ huỳnh "
               "quang. Sulphur dioxide có hấp thụ UV mạnh ở bước sóng giữa 200 nm "
               "và 240 nm. Hấp thụ photon ở các bước sóng này dẫn đến phát xạ "
               "huỳnh quang. Đèn phóng điện kẽm và bộ lọc dải thông chiếu tia UV "
               "ở 215 nm vào buồng phản ứng, nơi tia tương tác với phân tử SO₂. "
               "Huỳnh quang được đo vuông góc với chùm tia bằng ống nhân quang "
               "tử. Lượng huỳnh quang tỉ lệ trực tiếp với nồng độ sulphur dioxide."))
    b.append(p("Một trong những vấn đề lớn của SO₂ là tính ăn mòn cực mạnh và ái "
               "lực với nước. Sự có mặt của bất kỳ chất ngưng tụ nào cũng sẽ nhanh "
               "chóng loại bỏ mọi dấu vết SO₂ khỏi hệ thống đo. Ngoài ra, có một "
               "vạch hấp thụ của nước rất gần vạch của SO₂, nghĩa là hơi nước sẽ "
               "ảnh hưởng đến các chỉ số thấp của sulphur dioxide. Cảm biến hồng "
               "ngoại cho sulphur dioxide có ưu điểm chi phí thấp hơn nhưng đổi "
               "lại kích thước lớn hơn. Dù vậy, cảm biến hồng ngoại vẫn là một "
               "trong những phương pháp được ưu tiên đo SO₂ tại hiện trường."))

    b.append(h4("17.8 Phát hiện ozone", "17.8 Ozone Detection"))
    b.append(p("Máy phát hiện ozone hoạt động theo nguyên lí đo phổ hấp thụ "
               "(quang phổ). Dải bước sóng của ozone là 220–330 nm và phổ hấp thụ "
               "kéo dài tới 253.7 nm, tương ứng với vạch phát xạ chính của thủy "
               "ngân. Vì thế hệ số hấp thụ ozone được xác định thực nghiệm tại "
               "253.7 nm. Để xác định nồng độ ozone, một mẫu không khí môi trường "
               "được hút qua buồng dòng, nơi chiếu tia UV bước sóng 253.7 nm từ "
               "đèn hơi thủy ngân. Cường độ UV được máy ghi nhận giảm tùy theo "
               "lượng ozone trong mẫu hấp thụ. Sau đó, một nguồn thứ hai đã được "
               "loại bỏ ozone bằng bộ lọc manganese dioxide (MnO₂) được dẫn qua "
               "buồng hấp thụ, làm cường độ sáng tới đầu dò cao hơn. Hiệu cường "
               "độ của hai lần đo cho nồng độ ozone trong mẫu."))

    b.append(h4("17.9 Phát hiện hydrocarbon", "17.9 Detection of Hydrocarbons"))
    b.append(p("Đầu dò ion hóa ngọn lửa là đầu dò được dùng phổ biến nhất để phân "
               "tích hợp chất hữu cơ. Độ nhạy, tính tuyến tính và dễ sử dụng làm "
               "nó trở thành đầu dò lý tưởng để đo hydrocarbon. Cơ chế ion hóa "
               "các chất hữu cơ trong ngọn lửa diễn ra qua hai giai đoạn:"))
    b.append(ol([
        "Nứt các hợp chất hữu cơ trong vùng trung tâm của ngọn lửa, tạo các gốc "
        "CH*, CH₂* và CH₃*.",
        "Ion hóa hóa học khi tiếp xúc với oxy theo phản ứng:",
    ]))
    b.append(eq(EQ3))
    b.append(p("Đáp ứng mol được định nghĩa là tỉ lệ với số nguyên tử carbon của "
               "phân tử. Các electron (e⁻) được trích ra khỏi ngọn lửa bằng điện "
               "thế (phân cực) đặt giữa vòi phun và điện cực thu (ống khói). "
               "Dòng từ điện cực thu được chuyển thành điện áp, sau đó được số "
               "hóa bằng bộ chuyển đổi analog-to-digital (ADC)."))

    b.append(h4("17.10 Chỉ số chất lượng không khí", "17.10 Air Quality Index"))
    b.append(p("Chỉ số chất lượng không khí (AQI) là chỉ số hoặc thang đánh giá "
               "dùng để báo cáo hằng ngày mức ô nhiễm không khí môi trường ghi "
               "nhận tại các trạm quan trắc. Hai mục tiêu của AQI là:"))
    b.append(ol(AQI_VI))
    b.append(p("AQI thông báo cho công chúng về chất lượng không khí và tác động "
               "sức khỏe liên quan khi hít phải không khí ô nhiễm. Giá trị AQI "
               "càng cao thì mức ô nhiễm càng lớn. Bốn chất ô nhiễm chính, bao "
               "gồm chất rắn lơ lửng (PM10), được xét khi báo cáo AQI."))

    b.append(h4("17.11 Đo và tính toán", "17.11 Measurement and Calculation"))
    b.append(p("Nồng độ chất ô nhiễm được thiết bị giám sát chất lượng không khí "
               "đo tại một trạm quan trắc. Nồng độ này được chuyển thành giá "
               "trị chỉ số theo phương trình sau:"))
    b.append(eq(EQ4))
    b.append(p("‘Nồng độ mục tiêu của chất ô nhiễm’ dùng để tính chỉ số là Tiêu "
               "chuẩn Air NEPM của chất đó hoặc mục tiêu EPP (Air) trong trường "
               "hợp tầm nhìn. Các tiêu chuẩn Air NEPM và mục tiêu EPP (Air) dùng "
               "trong tính chỉ số được trình bày ở Bảng 17.1 và Bảng 17.2."))
    b.append(table(("Chất ô nhiễm", "Tiêu chuẩn Air NEPM", "Thời gian lấy trung bình"),
                   T171_VI,
                   caption="Bảng 17.1 · Tiêu chuẩn Air NEPM."))
    b.append(table(("Chất ô nhiễm", "Mục tiêu EPP (Air)", "Thời gian lấy trung bình"),
                   T172_VI,
                   caption="Bảng 17.2 · Mục tiêu EPP (Air)."))

    b.append(h4("17.11.1 Ý nghĩa hoặc giải thích chỉ số AQI",
                "17.11.1 Meaning or Interpretation of AQI Reading"))
    b.append(p("Giá trị AQI càng cao thì mức ô nhiễm càng lớn và nguy cơ đối với "
               "sức khỏe càng cao. Nếu AQI của chất rắn lơ lửng là 305 và là cao "
               "nhất trong năm chất ô nhiễm, kết quả được báo cáo là ‘AQI bằng "
               "305’. AQI cho biết mức an toàn tối đa của một chất ô nhiễm. Trên "
               "mức này chất ô nhiễm có tác động không mong muốn tới con người "
               "và môi trường. Nếu AQI dưới 50, chất lượng không khí được coi là "
               "‘tốt’. AQI từ 51 đến 100 cho chất lượng ‘trung bình’, từ 101 đến "
               "200 cho chất lượng ‘kém’. Chỉ số trên 201 cho chất lượng ‘rất "
               "kém’ và AQI trên 301 được coi là ‘nghiêm trọng’ đối với sức "
               "khỏe con người. Mã màu của AQI được cho trong Bảng 17.3."))
    b.append(p("Mục tiêu EPP (Air) đối với hạt làm giảm tầm nhìn là 20 km, nghĩa "
               "là bạn có thể nhìn rõ ít nhất 20 km. Mục tiêu này liên quan đến "
               "giá trị hệ số tán xạ ánh sáng đo bằng Nephelometer. Độ tán xạ "
               "235 Mm⁻¹ hoặc thấp hơn tương ứng với tầm nhìn hơn 20 km "
               "(Mm⁻¹ = trên mỗi triệu mét)."))
    b.append(table(("Giá trị chỉ số", "Mô tả", "Màu"),
                   T173_VI,
                   caption="Bảng 17.3 · Mã màu của AQI."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("17.7 Sulphur Dioxide Analyzer", "17.7 Sulphur Dioxide Analyzer"))
    b.append(p("Analysis of sulphur dioxide is based on the principle of "
               "fluorescence spectroscopy. Sulphur dioxide has a strong UV "
               "absorption at a wavelength between 200 nm and 240 nm. The "
               "absorption of photons at these wavelengths results in the "
               "emission of fluorescence. A zinc discharge lamp and a band-pass "
               "filter radiate UV light at 215 nm into the reaction chamber where "
               "it interacts with the SO₂ molecules. The fluorescence is measured "
               "perpendicular to the beam using a photomultiplier tube. The "
               "amount of fluorescence is directly proportional to the "
               "concentration of sulphur dioxide."))
    b.append(p("One of the major problems with SO₂ is that it is extremely "
               "corrosive in nature and its affinity for water. The presence of "
               "any condensate will quickly remove all traces of SO₂ from a "
               "measuring system. In addition, there is an absorption line for "
               "water very near the line for SO₂. This means that the presence "
               "of any water vapour will affect the low readings of sulphur "
               "dioxide to be expected. The infrared sensor for sulphur dioxide "
               "has the advantage of lower cost, but at the expense of greater "
               "size. Nevertheless, infrared sensors are one of the most "
               "preferred methods of measuring SO₂ in the field."))

    b.append(h4("17.8 Ozone Detection", "17.8 Ozone Detection"))
    b.append(p("Ozone detector works on the principle of absorption spectrometry "
               "(photometric). The wavelength range for ozone is 220–330 nm and "
               "the absorption spectrum is extended to 253.7 nm, which "
               "corresponds to main emission line of mercury. So the ozone "
               "absorption co-efficient was experimentally defined at 253.7 nm. "
               "To determine ozone concentration a sample of ambient air is drawn "
               "through a flow cell, which is irradiated with UV light of "
               "wavelength 253.7 nm from a mercury vapour lamp. The intensity of "
               "UV light detected by the instrument is reduced depending on how "
               "much ozone is in the sample to absorb it. A second source that "
               "has been scrubbed of ozone using a manganese dioxide (MnO₂) "
               "scrubber is then drawn through the absorption chamber resulting "
               "in a higher intensity of light reaching the detector. The "
               "difference in the intensity of the two yields the concentration "
               "of ozone in the sample."))

    b.append(h4("17.9 Detection of Hydrocarbons", "17.9 Detection of Hydrocarbons"))
    b.append(p("The flame ionisation detector is the most commonly used detector "
               "for the analysis of organic compounds. Its sensitivity, "
               "linearity, and user friendliness make it the ideal detector for "
               "the measurement of hydrocarbons. The ionisation mechanism of "
               "organic substances in the flame is carried out in two phases:"))
    b.append(ol([
        "Cracking of organic compounds in the centre zone of the flame and "
        "forming of CH*, CH₂* and CH₃* radicals.",
        "Chemical ionisation in contact with oxygen according to reaction:",
    ]))
    b.append(eq(EQ3))
    b.append(p("The molar response is defined as being proportional to the "
               "number of atoms of carbon of the molecule. The electrons (e⁻) "
               "are extracted from the flame using a voltage (polarisation) "
               "applied between the nozzle and the collecting electrode "
               "(chimney). Current obtained from the collecting electrode is "
               "converted into voltage. Subsequently, it is digitised by "
               "analog-to-digital converter (ADC)."))

    b.append(h4("17.10 Air Quality Index", "17.10 Air Quality Index"))
    b.append(p("The air quality index (AQI) is an index or rating scale for "
               "reporting daily the ambient air pollution recorded in the "
               "monitoring sites. The two objectives of AQI are:"))
    b.append(ol([
        "To inform and warn the public about the risk of exposure to daily "
        "pollution levels.",
        "To enforce regulatory measures for improving AQI.",
    ]))
    b.append(p("The AQI informs the public about the quality of air and "
               "associated health effects resulting from inhaling polluted air. "
               "The higher the AQI value greater is the level of air pollution. "
               "Four major pollutants including suspended particulate matter "
               "(PM10) are considered for reporting AQI."))

    b.append(h4("17.11 Measurement and Calculation", "17.11 Measurement and Calculation"))
    b.append(p("The concentration of a pollutant is measured by air quality "
               "monitoring equipment at a monitoring station. This pollutant "
               "concentration is converted to an index value using the following "
               "equation:"))
    b.append(eq(EQ4))
    b.append(p("The ‘pollutant goal concentration’ used to calculate the index "
               "value is either the Air NEPM Standard for that particular "
               "pollutant or the EPP (Air) goal in the case of visibility. The "
               "Air NEPM standards and EPP (Air) goal used in calculating the "
               "index value are presented in Tables 17.1 and 17.2."))
    b.append(table(("Pollutant", "Air NEPM Standards", "Averaging Time"),
                   T171_EN,
                   caption="Table 17.1 · Air NEPM standards."))
    b.append(table(("Pollutant", "EPP (Air) Goal", "Averaging Time"),
                   T172_EN,
                   caption="Table 17.2 · EPP (Air) goal."))

    b.append(h4("17.11.1 Meaning or Interpretation of AQI Reading",
                "17.11.1 Meaning or Interpretation of AQI Reading"))
    b.append(p("The higher the AQI value, the greater is the level of air "
               "pollution and greater is the danger to health. If AQI for "
               "suspended particles is 305 and is highest out of the five "
               "pollutants, it is reported as an ‘AQI of 305’. AQI indicates the "
               "maximum safe levels for a pollutant. Above this level the "
               "pollutant has undesirable impact on people and environment. If "
               "AQI falls below 50 the air quality is considered ‘good’. An AQI "
               "reading between 51 and 100 indicates ‘moderate’ air quality and "
               "an AQI reading between 101 and 200 indicates ‘poor’ air quality. "
               "A reading over 201 indicates ‘very poor’ air quality and an AQI "
               "of above 301 is regarded as ‘critical’ to human health. The "
               "colour code of AQI is shown in Table 17.3."))
    b.append(p("The EPP (Air) goal for visibility-reducing particles is 20 km "
               "visibility, which means you would be able to see clearly for at "
               "least 20 km. This goal is related to a light scattering "
               "co-efficient value measured using a Nephelometer. A scattering "
               "of 235 Mm⁻¹ or less is equivalent to a visibility of more than "
               "20 km (Mm⁻¹ = per million metres)."))
    b.append(table(("Index Value", "Description", "Colour"),
                   T173_EN,
                   caption="Table 17.3 · Colour code of AQI."))
    return "".join(b)
