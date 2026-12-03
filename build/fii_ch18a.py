# -*- coding: utf-8 -*-
"""FII Unit 18A - Smart Sensors, sections 18.1-18.4."""
from fii_common import h4, p, fig, ol, eq, quote

import fiifig18 as F


FEATURES_VI = [
    "Thực hiện một chức năng logic.",
    "Truyền thông với một hoặc nhiều thiết bị khác.",
    "Đưa ra quyết định bằng dữ liệu rõ ràng hoặc dữ liệu mờ.",
]
FEATURES_EN = [
    "Perform a logical function.",
    "Communicate with one or more other devices.",
    "Make a decision using crisp or fuzzy data.",
]

EQ = ("V<sub>ref</sub> = V<sub>0</sub>[1 + α<sub>v</sub>(T − "
      "T<sub>0</sub>)]")

QUOTE_VI = ("Cảm biến phải có một đơn vị xử lý dữ liệu với chức năng hiệu chuẩn "
            "tự động và bù tự động, trong đó cảm biến loại bỏ các giá trị bất thường "
            "hoặc giá trị ngoại lệ. Cảm biến chứa một thuật toán có thể cấu hình lại "
            "và phải có bộ nhớ để lưu thuật toán đó. Các đặc tính mong muốn khác là "
            "cảm biến được nối với các cảm biến khác qua một bus chung, thích ứng "
            "với thay đổi của điều kiện môi trường và có chức năng phân biệt.")
QUOTE_EN = ("The sensor must have a data processing unit with automatic calibration "
            "and automatic compensation function, in which the sensor discards abnormal "
            "values or exceptional values. It incorporates an algorithm, which is "
            "reconfigurable and must have a memory where it will be stored. Further "
            "desirable characteristics are that the sensor is coupled to other sensors "
            "through a common bus and adapts to changes in environmental conditions, "
            "and has a discrimination function.")


def body_vi():
    b = []

    b.append(h4("18.1 Cảm biến tích hợp, thông minh và trí tuệ",
                "18.1 Integrated, Smart, and Intelligent Sensors"))
    b.append(p("Sự phát triển thành công của nhiều loại cảm biến bán dẫn đã dẫn đến "
               "nhu cầu giảm chi phí trên mỗi đơn vị hoặc tăng cường chức năng nhằm "
               "cải thiện ứng dụng của chúng trong lĩnh vực đo lường và thiết bị. "
               "Điều đó chỉ có thể đạt được thông qua mức độ tích hợp thiết bị cao "
               "hơn. Ngoài ra, hiện người ta đang nghiên cứu những bài toán cảm biến "
               "khó hơn đòi hỏi khả năng xử lý phức tạp hơn và ở mức cao hơn, tức là "
               "nhiều trí tuệ hơn, so với cảm biến hiện nay. Để định nghĩa rõ hơn các "
               "loại cảm biến trí tuệ, cần chia bộ xử lý thành mạch điều hòa tín hiệu "
               "(bộ chuyển đổi) và đơn vị xử lý chính, chẳng hạn bộ vi xử lý với các "
               "thiết bị ngoại vi hoặc vi điều khiển đơn chip. Mạch điều hòa tín hiệu "
               "hay bộ tiền xử lý thực hiện các tác vụ mức thấp như khuếch đại, lọc, "
               "chuyển đổi tương tự–số, v.v. Hình 18.1 đến Hình 18.3 minh họa ba "
               "mức tích hợp tạo nên các hệ thống cảm biến. Không có định nghĩa "
               "phổ biến và được chấp nhận rộng rãi về cảm biến thông minh."))
    b.append(fig(1, F.fig_f1801()))
    b.append(p("Có người đề xuất rằng thiết bị có ít nhất một phần tử cảm biến và "
               "mạch xử lý tín hiệu được tích hợp với nhau thì được gọi là cảm biến "
               "thông minh. Điểm yếu của định nghĩa này là hầu hết cảm biến đều sẽ "
               "được gọi là thông minh, ngay cả khi mức trí tuệ của chúng rất thấp "
               "đến mức việc gọi chúng là trí tuệ trở nên mơ hồ. Thay vào đó, chúng "
               "ta dùng thuật ngữ cảm biến tích hợp để mô tả dạng cảm biến thông minh "
               "mức thấp này, trong đó phần lớn bộ tiền xử lý được tích hợp, như "
               "trong Hình 18.2. Thuật ngữ thông minh được dành để chỉ sự tích hợp, "
               "một phần hoặc toàn bộ, của đơn vị xử lý chính, nhờ đó tăng thêm trí "
               "tuệ. Sơ đồ của cảm biến thông minh được cho trong Hình 18.3. Định "
               "nghĩa thực tiễn này không gây nhầm lẫn vì mọi cảm biến thông minh "
               "đều phải được tích hợp và có trí tuệ, trong khi bất kỳ cảm biến nào "
               "có trí tuệ đáng kể nhưng chưa được tích hợp thì có thể được gọi là "
               "cảm biến trí tuệ."))
    b.append(fig(2, F.fig_f1802()))
    b.append(fig(3, F.fig_f1803()))
    b.append(p("Định nghĩa do Brekenbridge và Husson đề xuất xem xét trí tuệ nhân "
               "tạo và được viết như sau:"))
    b.append(quote(QUOTE_VI, "Brekenbridge and Husson"))
    b.append(p("Định nghĩa này khá dài nhưng có chứa các chức năng thiết yếu cần "
               "có để xác định trí tuệ trong một cảm biến. Cảm biến trí tuệ phải có "
               "một hoặc nhiều đặc điểm sau:"))
    b.append(ol(FEATURES_VI))
    b.append(p("Định nghĩa này phân biệt giữa cảm biến tích hợp và cảm biến trí tuệ."))

    b.append(h4("18.2 Chức năng logic", "18.2 Logical Function"))
    b.append(p("Để cảm biến trí tuệ thực hiện chức năng logic, rõ ràng nó cần một "
               "dạng đơn vị xử lý nào đó. Đơn vị xử lý là bộ vi xử lý hoặc vi điều "
               "khiển, nhưng cũng có thể là một dạng thiết bị logic lập trình được. "
               "Việc tích hợp đơn vị xử lý với cảm biến có thể thực hiện thông qua "
               "công nghệ mạch tích hợp riêng cho ứng dụng (application specific "
               "integrated circuit, ASIC) hoặc công nghệ hệ thống trên chip "
               "(system-on-chip, SOC). Cảm biến trí tuệ có thể trao đổi với người "
               "vận hành và nhờ đó cung cấp thông tin hữu ích về các sự cố, v.v. "
               "Ngoài ra, cảm biến trí tuệ có thể truyền thông với thiết bị khác "
               "và tự điều chỉnh hoặc tự sửa đổi hành vi của mình. Dạng trí tuệ "
               "này, ở mức đơn giản nhất, có thể đưa ra báo động hoặc cảnh báo về "
               "điều kiện vận hành bất thường, hoặc tinh vi hơn là cung cấp cơ chế "
               "điều khiển phản hồi để tự hiệu chỉnh."))
    b.append(p("Cảm biến trí tuệ có thể bảo đảm mức điều khiển tốt, chẳng hạn thông "
               "qua bộ điều khiển số. Cảm biến trí tuệ cũng có thể có một dạng "
               "chiến lược điều khiển thích ứng cấp cao cho phép tự cập nhật các "
               "tham số điều khiển theo thời gian. Việc chế tạo cảm biến có thể "
               "cảnh báo người dùng hoặc thích ứng với điều kiện môi trường đòi "
               "hỏi một năng lực ra quyết định. Theo truyền thống, cảm biến dùng "
               "dữ liệu tham số để ra quyết định. Ví dụ, dòng qua diode có thể "
               "được dùng để bảo vệ quá tải cho thiết bị vượt quá nhiệt độ vận "
               "hành bình thường của nó."))
    b.append(p("Tuy nhiên, cảm biến trí tuệ trong tương lai có thể dùng các phương "
               "pháp phi tham số như mạng nơ-ron nhân tạo, trí tuệ nhân tạo hoặc "
               "hệ chuyên gia dựa trên dữ liệu mờ. Định nghĩa về cảm biến trí tuệ "
               "được dùng ở đây gồm bất kỳ hệ thống cảm biến nào chứa bộ vi xử lý "
               "hoặc vi điều khiển. Do đó có rất nhiều thiết bị được xếp vào loại "
               "cảm biến trí tuệ."))

    b.append(h4("18.3 Tích hợp xử lý tín hiệu",
                "18.3 Integration of Signal Processing"))
    b.append(p("Việc tích hợp toàn bộ đơn vị xử lý tín hiệu trên một chip duy nhất "
               "có thể mang lại nhiều lợi ích. Lập luận mạnh nhất cho việc chế tạo "
               "cảm biến tích hợp là cải thiện tỉ số tín hiệu trên nhiễu (SNR). "
               "Công suất điện đầu ra từ vi cảm biến thường thấp và dễ chịu ảnh "
               "hưởng của điện dung, điện cảm tản và nhiễu. Điều này đặc biệt đúng "
               "khi, chẳng hạn, dùng cảm biến điện dung trong vi cảm biến. Điện "
               "dung của cấu trúc silicon cộng hưởng ngang có thể chỉ là vài femto "
               "farads. Vì vậy, mạch trên chip chế tạo bằng công nghệ MOSFET rất "
               "được mong muốn để loại bỏ ảnh hưởng của điện dung đầu vào lớn của "
               "cáp truyền và của thiết bị đo tiếp theo. Rõ ràng điều này sẽ cải "
               "thiện đáp ứng, độ nhạy và độ phân giải của vi cảm biến. Có những "
               "lý do khác để tích hợp xử lý tín hiệu với cảm biến, chẳng hạn đem "
               "lại chức năng tốt hơn với chi phí, kích thước hoặc khối lượng "
               "thấp hơn."))
    b.append(p("Hình 18.4 cho thấy sơ đồ khối của quá trình xử lý tín hiệu diễn ra "
               "trong cảm biến điện dung và mạch điện tử liên quan. Vi cảm biến áp "
               "suất điện dung có mạch tụ chuyển mạch CMOS trên chip để thực hiện "
               "chuyển đổi điện dung sang điện áp chính xác, điều hòa tín hiệu và "
               "bù tự động cho nhiệt độ của thiết bị bằng điện áp tham chiếu Vref. "
               "Độ nhạy nhiệt độ αv của cảm biến thông minh này liên quan với điện "
               "áp tham chiếu Vref theo biểu thức:"))
    b.append(fig(4, F.fig_f1804()))
    b.append(eq(EQ))
    b.append(p("Ngoài ra, αv có thể được lập trình với số bit độ phân giải mong muốn."))

    b.append(h4("18.4 Vi cảm biến tự hiệu chuẩn",
                "18.4 Self-Calibrating Micro Sensors"))
    b.append(p("Hầu hết cảm biến có ít nhất hai thông số cần được thiết lập trong "
               "quá trình chế tạo: độ lệch gốc và độ nhạy hay hệ số khuếch đại. "
               "Trong quá trình chế tạo, các thông số này được thiết lập khi cảm "
               "biến đang được chế tạo trên silicon hoặc trên thiết bị bán dẫn "
               "khác. Trong công nghiệp, khi sản xuất cảm biến thông minh phần "
               "lớn làm bằng silicon, việc hiệu chuẩn từng cảm biến riêng lẻ là "
               "tẻ nhạt, tốn thời gian và đắt đỏ. Điều này không mong muốn nhưng "
               "thường là cần thiết. Hơn nữa, trong suốt vòng đời cảm biến có thể "
               "phải trải qua một chu trình hiệu chuẩn khác để tránh ảnh hưởng "
               "của trôi tham số, dù cảm biến không làm bằng chất bán dẫn. Do đó "
               "rất cần cảm biến tự hiệu chuẩn có thể tự thực hiện việc hiệu "
               "chuẩn của mình, đặc biệt khi yêu cầu độ chính xác cao. Hiệu "
               "chuẩn truyền thống của cảm biến có thể gồm cắt chỉnh laser các "
               "điện trở tích hợp. Điều đó có nghĩa là màng điện trở và công đoạn "
               "tạo mẫu phải tương thích với công nghệ mạch tích hợp và vi cảm biến."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("18.1 Integrated, Smart, and Intelligent Sensors",
                "18.1 Integrated, Smart, and Intelligent Sensors"))
    b.append(p("The successful development of many types of semiconductor sensors led "
               "to a demand for either a lower unit cost or an enhanced functionality "
               "to improve its application in the domain of instrumentation and "
               "measurement. It can be achieved only through a higher level of device "
               "integration. In addition, more difficult sensing problems are now being "
               "studied which require a higher level and more complex processing power "
               "(i.e., more intelligence) than is achievable from today’s sensors. In "
               "order to define more carefully the different types of intelligent "
               "sensor, it is necessary to subdivide the processor into a signal "
               "conditioning circuit (converter) and the main processing unit (e.g., a "
               "microprocessor with peripheral devices or a single chip "
               "microcontroller). The signal conditioning circuit or preprocessor "
               "carries out low-level tasks such as amplification, filtering, "
               "analog-to-digital conversion, etc. Figures 18.1 to 18.3 illustrate the "
               "three levels of integration which make up sensor systems. There is no "
               "universal and widely accepted definition of smart sensor."))
    b.append(fig(1, F.fig_f1801()))
    b.append(p("One proposes that a device which has at least one sensing element and "
               "signal processing circuit have been integrated is called a smart "
               "sensor. The shortcoming with this definition is that most sensors would "
               "be called smart even when they possess such a low level of intelligence "
               "that to call them intelligent is rather ambiguous. Instead we will use "
               "the term integrated sensor to describe this type of low-level smart "
               "sensor where most of its preprocessor is integrated, as shown in "
               "Fig. 18.2. The term smart is reserved to denote the integration, in "
               "part or full, of the main processing unit which adds intelligence. A "
               "schematic of smart sensor is shown in Fig. 18.3. There is no confusion "
               "in this practical definition because all smart sensors must be "
               "integrated and intelligent, while any sensor that has significant "
               "intelligence which has not been integrated can be called an "
               "intelligent sensor."))
    b.append(fig(2, F.fig_f1802()))
    b.append(fig(3, F.fig_f1803()))
    b.append(p("The definition proposed by Brekenbridge and Husson considers "
               "artificial intelligence and runs as follows:"))
    b.append(quote(QUOTE_EN, "Brekenbridge and Husson"))
    b.append(p("This definition is rather long but does include the essential functions "
               "required to define intelligence in a sensor. An intelligent sensor must "
               "possess one or more of the following three features:"))
    b.append(ol(FEATURES_EN))
    b.append(p("This definition distinguishes between an integrated sensor and an "
               "intelligent sensor."))

    b.append(h4("18.2 Logical Function", "18.2 Logical Function"))
    b.append(p("In order for an intelligent sensor to perform a logical function it "
               "clearly requires some type of processing unit. The processing unit is a "
               "microprocessor or microcontroller but could also be some type of "
               "programmable logic device. The integration of the processing unit with "
               "the sensor is possible perhaps through the use of application specific "
               "integrated circuit (ASIC) technology or system-on-chip (SOC). An "
               "intelligent sensor may be able to communicate with its operator and so "
               "provide valuable information about problems, etc. Alternatively, an "
               "intelligent sensor may communicate with another device and so adapt or "
               "modify its own behaviour. This type of intelligence can, in its "
               "simplest form, provide an alarm or warning of abnormal operating "
               "conditions, or more cleverly provide a feedback control mechanism to "
               "make auto correction."))
    b.append(p("Intelligent sensors may provide a good level of control such as via "
               "digital controller. An intelligent sensor may have some form of "
               "high-level adaptive control strategy that permits the control "
               "parameters to be automatically updated with time. The implementation "
               "of a sensor which can warn its user, or adapt to environmental "
               "conditions, requires some decision-making capability. Traditionally, "
               "sensors use parametric data to make a decision. For example, the current "
               "through a diode can be used to provide an overload protection to a "
               "device which exceeds its normal operating temperature."))
    b.append(p("However, intelligent sensors of the future may use non-parametric "
               "methods such as artificial neural networks, artificial intelligence or "
               "expert system which relies upon fuzzy data. The definition of an "
               "intelligent sensor used here includes any senor system that contains a "
               "microprocessor or microcontroller unit. Consequently, there are a large "
               "number of instruments that are classified as intelligent sensors."))

    b.append(h4("18.3 Integration of Signal Processing",
                "18.3 Integration of Signal Processing"))
    b.append(p("The integration of the entire signal processing unit on a single chip "
               "can bring many advantages. The strongest argument for the fabrication "
               "of an integrated sensor is to improve the signal-to-noise ratio (SNR). "
               "The electrical power output from a micro sensor is often low and "
               "susceptible to stray capacitance, inductance, and noise. This is "
               "particularly true when, for example, a capacitive pickup is used in a "
               "micro sensor. The capacitance of a lateral resonant silicon structure "
               "may be only a few femto farads. Thus, on-chip circuitry fabricated in "
               "MOSFET technology is highly desirable in order to remove the effect of "
               "the high input capacitance of transmission cables and subsequent "
               "instrumentation. It is obvious that this will improve the response, "
               "sensitivity, and resolution of the micro sensor. There are other "
               "reasons for integrating the signal processing with the sensor such as "
               "providing an improved functionality at a lower cost, size, or weight."))
    b.append(p("Figure 18.4 shows a block diagram of the signal processing that takes "
               "place in the capacitive sensor and its associated electronic "
               "circuitry. The capacitive pressure micro sensor has on-chip CMOS "
               "switched-capacitor circuitry to perform accurate capacitance-to-voltage "
               "conversion, signal conditioning, and an automatic compensation for the "
               "device temperature using a reference voltage Vref. The temperature "
               "sensitivity of this smart sensor αv is related to a reference voltage "
               "Vref by"))
    b.append(fig(4, F.fig_f1804()))
    b.append(eq(EQ))
    b.append(p("Also αv is programmable with the desired bit of resolution."))

    b.append(h4("18.4 Self-Calibrating Micro Sensors",
                "18.4 Self-Calibrating Micro Sensors"))
    b.append(p("Most sensors have at least two parameters that need to be set during "
               "the manufacturing process: the offset and the sensitivity or gain. "
               "During the manufacturing process these are to be done while "
               "fabricating the sensor on silicon or other semiconductor devices. In "
               "the industry when the smart sensors which are mostly in silicon are "
               "produced, the process of calibrating individual sensors is tedious, "
               "time consuming, and expensive. It is undesirable, but often essential. "
               "Moreover, the sensor may have to go through another calibration process "
               "during its lifetime to avoid the effect of any parametric drift, though "
               "it may not be on semiconductor. Consequently, there is considerable "
               "need for a self-calibrating sensor which can carry out its own "
               "calibration, and this is particularly true when a high level of "
               "precision is required. The conventional calibration of a sensor may "
               "involve the laser trimming of integrated resistors. This means that "
               "the resistor film and patterning process must be compatible with the "
               "IC and micro sensor technology."))
    return "".join(b)
