# -*- coding: utf-8 -*-
"""FII Unit 17A - Pollution Measurement, sections 17.1-17.6."""
from fii_common import h4, p, eq, ol

EQ1 = "NO + O<sub>3</sub> → NO<sub>2</sub><sup>*</sup> + O<sub>2</sub>"
EQ2 = "NO<sub>2</sub><sup>*</sup> → NO<sub>2</sub> + h"

GENERAL_VI = [
    "<b>Kích thước mẫu:</b> Thể tích mẫu không khí được quyết định bởi nồng độ "
    "chất ô nhiễm nhỏ nhất cần đo, độ nhạy của phép đo và thông tin mong muốn. "
    "Kích thước mẫu thường được chọn bằng thử nghiệm; có thể cần mẫu thử lớn hơn "
    "10 m³ để xác định nồng độ môi trường.",
    "<b>Tốc độ lấy mẫu:</b> Tốc độ lấy mẫu hữu ích thay đổi theo thiết bị và "
    "nên được xác định bằng thử nghiệm. Hầu hết thiết bị lấy mẫu thành phần khí "
    "có lưu lượng cho phép từ 0.003 đến 0.03 m³/min.",
    "<b>Thời gian lấy mẫu:</b> Thời điểm trong ngày và khoảng thời gian lấy "
    "mẫu do thông tin cần có quyết định. Chu kỳ lấy mẫu chỉ cho biết nồng độ "
    "trung bình trong khoảng thời gian đó.",
    "<b>Bảo quản mẫu:</b> Thời gian bảo quản mẫu không khí nên được giữ ngắn "
    "nhất và mẫu phải tránh nóng và ánh sáng. Cần đảm bảo thành phần cần thử "
    "không phản ứng với các thành phần khác hoặc với dụng cụ chứa. Mẫu khí đôi "
    "khi được thu bằng cách hấp phụ lên chất rắn và các khí không được thoát ra "
    "trước khi phân tích.",
]
GENERAL_EN = [
    "<b>Size of sample:</b> The volume of air sample is governed by the minimum "
    "pollutant concentration that must be measured, the sensitivity of the "
    "measurement, and the information desired. The sample size is generally "
    "chosen by trial-and-error method. Trial samples of more than 10 m³ may be "
    "required to determine ambient concentrations.",
    "<b>Rate of sampling:</b> The useful sampling rate will vary with the "
    "sampling device and should be determined experimentally. Most sampling "
    "devices for gaseous constituents have permissible flow rate of 0.003 to "
    "0.03 m³/min.",
    "<b>Duration of sampling:</b> The time of day and duration of sampling will "
    "be determined by the information that is desired. Sampling period will "
    "give an indication of only the average concentration during that period.",
    "<b>Sample storage:</b> Storage time of air samples should be kept to a "
    "minimum. They should be protected from heat and light. Care should be "
    "taken that the desired test component does not react with other "
    "constituents or with the container. Gaseous samples are sometimes "
    "collected by adsorption onto a solid and the gases must not be lost by "
    "desorption prior to analysis.",
]

TRAIN_VI = [
    "<b>Nguồn chân không:</b> Bơm chân không cơ khí hoặc bơm tay, máy hút và "
    "máy hút của ô tô thường được dùng để kéo mẫu đi qua thiết bị thu. Khi "
    "nguồn chân không kéo mẫu qua bộ lọc có tổn thất áp suất tăng dần trong "
    "lúc lấy mẫu, nên lắp thêm một thiết bị duy trì lưu lượng không đổi.",
    "<b>Thiết bị đo lường:</b> Thiết bị đo lưu lượng có hai loại: thiết bị đo "
    "tốc độ và thiết bị đo thể tích. Loại đo tốc độ nhỏ, rẻ nhưng chỉ cho tốc "
    "độ tức thời, ví dụ rotameter và ống Pitot. Loại đo thể tích cho tổng lưu "
    "lượng đi qua nên hữu ích hơn, ví dụ orifice hoặc venturimeter, nhưng cồng "
    "kềnh và đắt hơn. Mọi đồng hồ đo lưu lượng đều phải được hiệu chuẩn trước "
    "khi dùng.",
    "<b>Bộ thu:</b> Thành phần cuối cùng của dây chuyền lấy mẫu là bộ thu; "
    "loại bộ thu tùy thuộc vào ứng dụng cụ thể.",
]
TRAIN_EN = [
    "<b>Vacuum source:</b> Motor or hand-driven vacuum pumps, aspirators, and "
    "automobile vacuums are generally used to draw the sample through the "
    "collection device. When vacuum devices are being used to draw the sample "
    "through a filter in which pressure loss may build up during sampling, it "
    "is recommended that some constant flow device be attached to it.",
    "<b>Metering devices:</b> Flow measurement devices (Chapter 7) are of two "
    "general types: One measures the rate and other measures the volume. The "
    "devices that measure flow rate are small and inexpensive but have the "
    "disadvantage of measuring only instantaneous rate of flow, for example, "
    "rotameter, pitot tube. The devices that measure volume measure the total "
    "flow passing through them and are therefore more useful, for example, "
    "orifice or venturimeter. They are, however, bulkier and more expensive. "
    "All flowmeter should be calibrated before use.",
    "<b>Collector:</b> The last component of the sampling train is the "
    "collector, which may be of various types depending on the particular "
    "application.",
]

CO_VI = [
    "<b>Đầu dò dựa trên hấp thụ nhiệt:</b> Phương pháp này dựa trên đo năng "
    "lượng hoặc nhiệt giải phóng sau khi tia hồng ngoại đi qua mẫu. Máy phân "
    "tích carbon monoxide cho chùm tia hồng ngoại đi luân phiên qua một buồng "
    "tham chiếu chứa khí không hấp thụ như N₂ và một buồng mẫu chứa không khí "
    "cần đo. Ánh sáng hồng ngoại bước sóng 4.67 μm bị hấp thụ trong mẫu theo "
    "mức tương ứng với nồng độ carbon monoxide. Chùm tia đi qua buồng tham "
    "chiếu chứa nitrogen và buồng mẫu có cường độ khác nhau do sự hấp thụ; "
    "hiệu cường độ đo được được chuyển thành nồng độ carbon monoxide.",
    "<b>Đầu dò dựa trên phân tích điện hóa:</b> Phương pháp này dựa trên phân "
    "tích điện hóa. Khi khí bị điện phân trong khi duy trì điện thế giữa các "
    "điện cực nhúng trong chất điện giải, dòng điện có giá trị tỉ lệ với nồng "
    "độ khí. Vì điện thế xảy ra điện phân phụ thuộc vào loại khí, chỉ nồng độ "
    "carbon monoxide được đo; điện thế được hiệu chuẩn theo nồng độ carbon "
    "monoxide.",
]
CO_EN = [
    "<b>Detectors based on heat absorption:</b> The method depends on the "
    "measurement of energy or heat liberated after IR rays have passed through "
    "the sample. Carbon monoxide analyzers pass an IR light beam alternatively "
    "through a reference cell containing a non-absorbing gas like N₂, and a "
    "sample cell containing air with carbon monoxide to be measured. The IR "
    "light of 4.67 μm wavelength is absorbed from the sample to the extent that "
    "corresponds to the carbon monoxide concentration. Now the IR beams through "
    "the nitrogen-filled reference cell and sample cell are received. However, "
    "beams which will come out from sample cell have different intensities due "
    "to light absorption by carbon monoxide in the sample cell and the "
    "nitrogen-filled reference cell. The difference in the measured intensity "
    "is converted to a carbon monoxide concentration.",
    "<b>Detectors based on electro chemical analysis:</b> The method depends on "
    "the electrochemical analysis. When gas is electrolyzed while maintaining "
    "potential between electrodes immersed in electrolyte, the current assumes "
    "values proportional to the gas concentration. Because the electric "
    "potential at which electrolysis takes place depends on the gas, only "
    "carbon monoxide concentration is measured. The electric potential is "
    "calibrated in carbon monoxide concentration.",
]


def body_vi():
    b = []

    b.append(h4("17.1 Giới thiệu", "17.1 Introduction"))
    b.append(p("Nguồn gây ô nhiễm rất nhiều và đa dạng, gồm nhà máy, ô tô, bãi "
               "đốt, nhà máy điện, lò sưởi gia đình và nhiều nguồn khác. Các hóa "
               "chất có hại thường gặp thải vào khí quyển gồm hydrocarbon, oxit "
               "nitơ, carbon monoxide và sulphur dioxide. Nồng độ carbon monoxide "
               "từ 10–70 mg/m³ thường gặp trên các đường phố đông xe và mức trên "
               "120 mg/m³ được coi là nguy hiểm. Tác hại của các chất ô nhiễm này "
               "đối với sức khỏe con người và môi trường đã được biết rõ. Người "
               "ta hiện nhận ra rằng nhiều hóa chất trải qua phân hủy và phản ứng "
               "quang hóa trong khí quyển, tạo ra chất ô nhiễm mới có thể còn độc "
               "hơn chất ban đầu. Ví dụ, oxit nitơ và hydrocarbon là nguồn quan "
               "trọng nhất của chất ô nhiễm thứ cấp gọi là khói mù."))
    b.append(p("Dụng cụ phân tích và phép đo quang phổ đóng vai trò rất quan "
               "trọng trong phân tích định lượng ô nhiễm môi trường. Toàn bộ "
               "quá trình có thể chia thành hai bước: thu mẫu và phân tích mẫu."))

    b.append(h4("17.2 Thu mẫu", "17.2 Sample Collection"))
    b.append(p("Một trong những bước quan trọng nhất của phân tích không khí là "
               "thu mẫu. Sau khi mẫu đã được thu, có thể áp dụng các kỹ thuật đo "
               "chuẩn. Thu mẫu được chia thành hai nhóm lớn: các lưu ý chung và "
               "dây chuyền lấy mẫu."))
    b.append(p("<b>1. Các lưu ý chung:</b> Cần ghi nhớ các điểm sau trước khi "
               "thu mẫu chất ô nhiễm."))
    b.append(ol(GENERAL_VI))
    b.append(p("<b>2. Dây chuyền lấy mẫu:</b> Yêu cầu đối với lấy mẫu không khí "
               "gián đoạn gồm nguồn chân không, thiết bị đo lượng không khí đã "
               "lấy và bộ thu."))
    b.append(ol(TRAIN_VI))

    b.append(h4("17.3 Chất ô nhiễm dạng khí dung", "17.3 Aerosol Contaminants"))
    b.append(p("Cách thu chất ô nhiễm dạng khí dung được dùng phổ biến nhất là "
               "lọc. Các bộ lọc sợi (sợi gỗ, giấy, sợi thủy tinh, amiang), bộ "
               "lọc hạt (thủy tinh hoặc kim loại, gốm xốp, cát) và bộ lọc màng "
               "(cellulose, ester) đều được dùng. Thiết bị thu thứ hai cho cả "
               "khí dung rắn và lỏng là impinger, trong đó các hạt va vào bề mặt "
               "tiếp xúc với dòng không khí. Có cả impinger khô và ướt. Các bộ "
               "thu tinh vi hơn gồm thiết bị kết tĩnh điện và thiết bị kết tủa "
               "nhiệt."))

    b.append(h4("17.4 Chất ô nhiễm dạng khí", "17.4 Gaseous Contaminants"))
    b.append(p("Khí và hơi có thể được thu bằng hấp thụ vào chất lỏng, hấp phụ "
               "trên bề mặt chất rắn, đông lạnh hoặc ngưng tụ, hoặc nạp vào bình "
               "đã hút chân không. Hấp thụ là một trong những kỹ thuật thu khí "
               "được dùng rộng rãi nhất. Thành phần khí cần quan tâm được hòa "
               "tan trong chất lỏng hoặc dung dịch phù hợp, hoặc trên bề mặt "
               "chất rắn hút ẩm."))

    b.append(h4("17.5 Phát hiện carbon monoxide", "17.5 Carbon Monoxide Detection"))
    b.append(p("Nồng độ carbon monoxide được đo bằng kỹ thuật quang phổ hồng "
               "ngoại không phân tán. Đa số phân tử liên kết cộng hóa trị hấp thụ "
               "bức xạ hồng ngoại (IR) ở đâu đó trong dải bước sóng 3–15 μm. "
               "Đây là lượng năng lượng cần để bắt đầu dao động giữa các nguyên "
               "tử. Carbon monoxide là phân tử rất đơn giản chỉ có một kiểu "
               "dao động, tương tự lò xo. Carbon monoxide hấp thụ bức xạ IR ở "
               "bước sóng khoảng 4.67 μm. Các nguyên tử hấp thụ năng lượng ánh "
               "sáng và giãn ra xa hơn bình thường một chút, rồi giải phóng lại "
               "năng lượng đó dưới dạng nhiệt khi nén lại."))
    b.append(p("Đầu dò carbon monoxide được chia thành hai loại:"))
    b.append(ol(CO_VI))

    b.append(h4("17.6 Đo NO<sub>x</sub>", "17.6 NOx Measurement"))
    b.append(p("Khi nitrogen monoxide (NO) hoặc nitrogen dioxide (NO₂) trong mẫu "
               "phản ứng với ozone [được tạo bằng cách đưa O₂ cấp ngoài đi qua "
               "đèn cực tím (UV)], một phần NO bị oxy hóa thành nitrogen dioxide "
               "(NO₂). Một phần NO₂ tạo ra ở trạng thái ‘exited’ (NO₂*) và phát "
               "sáng khi trở về trạng thái cơ bản. Hiện tượng này được gọi là "
               "phát quang hóa học."))
    b.append(eq(EQ1))
    b.append(eq(EQ2))
    b.append(p("Phản ứng trên rất nhanh và chỉ liên quan đến NO, hầu như không "
               "ảnh hưởng đến các khí khác có mặt. Nếu nồng độ NO thấp, lượng "
               "phát sáng tỉ lệ với nồng độ đó. Máy phân tích NO<sub>x</sub> tách "
               "khí mẫu thành hai phần. Ở một phần, NO₂ được khử thành NO bằng "
               "bộ chuyển NO<sub>x</sub> và dùng làm mẫu để đo NO<sub>x</sub> "
               "(NO + NO₂). Ở phần kia, mẫu NO được dùng nguyên trạng. Các mẫu "
               "này được chuyển sang đường NO<sub>x</sub>, NO và khí tham chiếu "
               "bởi van solenoid mỗi 0.5 giây rồi đưa vào buồng phản ứng. Ở chiều "
               "khác, không khí ngoài được hút riêng qua bộ lọc, làm khô bằng "
               "máy sấy silica gel tự tái tạo rồi đưa vào buồng phản ứng dưới "
               "dạng khí ozone nhờ máy tạo ozone."))
    b.append(p("Một vấn đề của phép đo NO<sub>x</sub> là ái lực của nó với nước. "
               "Vì vậy, việc loại gần như toàn bộ nước khỏi mẫu là rất quan "
               "trọng; máy sấy được dùng cho mục đích này."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("17.1 Introduction", "17.1 Introduction"))
    b.append(p("The sources of pollution are many and varied and include "
               "factories, automobiles, burning dumps, power-generating stations, "
               "household furnaces, and so forth. Common harmful chemicals that "
               "are emitted into the atmosphere include hydrocarbons, oxides of "
               "nitrogen, carbon monoxide, and sulphur dioxide. About 10–70 mg/m³ "
               "of carbon monoxide is common on busy streets with heavy vehicular "
               "traffic and more than 120 mg/m³ is considered dangerous. The "
               "various ill effects of these pollutants on human health and "
               "environment are well known. It is now recognised that many "
               "chemicals undergo photochemical decomposition and reaction in "
               "the atmosphere, creating new pollutants which may be even "
               "potentially more toxic than their precursors. For example, "
               "nitrogen oxides and hydrocarbons are the most important sources "
               "of secondary pollutant called smog."))
    b.append(p("Analytical instrumentation and photospectrometry play a very "
               "important role in making quantitative analysis of environmental "
               "pollution. The complete process can be broadly split up into two "
               "steps: sample collection and sample analysis."))

    b.append(h4("17.2 Sample Collection", "17.2 Sample Collection"))
    b.append(p("One of the most important steps in air analysis is the collection "
               "of the sample. Once the sample has been collected, standard "
               "measurement techniques may be employed. The topic of sample "
               "collection can be broken down to two broad categories: general "
               "considerations and sampling train."))
    b.append(p("<b>1. General Considerations:</b> The following are the points "
               "which must be kept in the mind before going for sample collection "
               "for the pollutants."))
    b.append(ol(GENERAL_EN))
    b.append(p("<b>2. The sampling train:</b> The requirements for intermittent "
               "air sampling are a vacuum source, a means of measuring the amount "
               "of air sampled, and a collector."))
    b.append(ol(TRAIN_EN))

    b.append(h4("17.3 Aerosol Contaminants", "17.3 Aerosol Contaminants"))
    b.append(p("One of the most commonly used means of collecting aerosol "
               "contaminants is filtration. Fibre filters (wood fibre, paper, "
               "glass fibre, asbestos), granular filters (glass or metal, "
               "porous ceramic, sand), and membrane filters (cellulose, ester) "
               "are used. A second type of collection device for both solid and "
               "liquid aerosols contaminants is the impinger. The aerosols "
               "impinge on a surface exposed to the air stream. These contain "
               "both dry and wet impingers. More sophisticated collectors "
               "include electrostatic precipitators and thermal precipitators."))

    b.append(h4("17.4 Gaseous Contaminants", "17.4 Gaseous Contaminants"))
    b.append(p("Gases and vapours may be collected by absorption in a liquid, "
               "adsorption on a solid surface, freezing or condensation, or "
               "filling an evacuated container. Absorption is one of the most "
               "widely used techniques for gaseous collection. The gas components "
               "of interest are dissolved in a suitable liquid or solution or on "
               "the surface of a hygroscopic solid."))

    b.append(h4("17.5 Carbon Monoxide Detection", "17.5 Carbon Monoxide Detection"))
    b.append(p("Carbon monoxide concentrations are measured by a technique known "
               "as non-dispersive infra-red spectroscopy. The vast majority of "
               "the covalently bonded molecules absorb infra-red (IR) radiation "
               "somewhere in the wavelength range of 3–15 μm. This represents "
               "the amount of energy required to start atoms vibrating with "
               "respect to each other. Carbon monoxide is a very simple molecule "
               "that has only one mode of vibration, analogous to that of a coil "
               "spring. Carbon monoxide absorbs IR radiation at wavelengths "
               "around 4.67 μm. The atoms take up the light energy to move "
               "slightly further apart than normal and then re-liberate that "
               "energy in the form of heat when they recompress."))
    b.append(p("Carbon monoxide detectors can be split into two types:"))
    b.append(ol(CO_EN))

    b.append(h4("17.6 NO<sub>x</sub> Measurement",
                "17.6 NO<sub>x</sub> Measurement"))
    b.append(p("When nitrogen monoxide (NO) or nitrogen dioxide (NO₂) in the "
               "sample reacts with ozone [which is produced by passing externally "
               "supplied O₂ over the ultraviolet (UV) lamp] part of the NO is "
               "oxidised to become nitrogen dioxide (NO₂). Some volume of "
               "generated NO₂ is in exited state (NO₂*) and radiates light when "
               "it comes back to ground state. This phenomenon is called as "
               "chemiluminescence."))
    b.append(eq(EQ1))
    b.append(eq(EQ2))
    b.append(p("The above-mentioned reaction is very fast and only NO is "
               "involved, without almost any effect on the other co-existent "
               "gases. If NO is at a low concentration, the quantity of "
               "luminescence is in proportion to that concentration. NOx "
               "analyzer’s separate the sampled gas into two portions. In one "
               "portion NO₂ is reduced to NO by the NOx converter and used as "
               "the sample gas for measuring NOx (NO + NO₂). In the other, the "
               "NO sample gas is used as it is. These sample gases are switched "
               "to NOx, NO, and reference gas lines by the solenoid valves every "
               "0.5 sec and are in turn introduced to the reaction chamber. On "
               "the other hand, the open air that was separately sucked through "
               "the air filter is dried by the self-reproducing–type silica gel "
               "dryer and then introduced as ozone gas into the reaction chamber "
               "by the ozonizer."))
    b.append(p("One of the problems with NOx measurement is its affinity to "
               "water. For this reason it is important to remove practically all "
               "the water from the sample. Dryer is used for this purpose."))
    return "".join(b)
