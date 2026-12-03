# -*- coding: utf-8 -*-
"""FII Unit 16B - Gas Chromatography, sections 16.3.5-16.4.1."""
from fii_common import h4, p, eq, fig, ol

import fiifig16 as F

EQ1 = ("k = <span style=\"display:inline-block;text-align:center;vertical-align:middle\">"
       "Molar concentration in stationary phase<br><span "
       "style=\"border-top:1px solid currentColor\">"
       "Molar concentration in mobile phase</span></span>")
EQ2 = "v (z) > v (y) > v (x)"
EQ3 = "K′ = (t<sub>R</sub> − t<sub>M</sub>) / t<sub>R</sub>"
EQ4 = "α = K′<sub>B</sub> / K′<sub>A</sub>"

STEPS_VI = [
    "Tiêm liệu: liệu (hỗn hợp của nhiều thành phần) được tiêm vào pha động. Pha "
    "động chảy qua hệ thống dưới tác dụng của trọng lực, mao dẫn hoặc bơm. Trong "
    "phương pháp tiêm qua kim–vách, một mẫu nhỏ (10 μl) được đưa vào cột áp suất "
    "cao bằng kim tiêm áp suất cao, dù cũng có các hệ thống tiêm liệu khác.",
    "Tách trong cột: các thành phần khác nhau của hỗn hợp có tốc độ di chuyển khác "
    "nhau khi hỗn hợp được pha động mang đi qua pha tĩnh. Các tốc độ khác biệt này "
    "tạo ra sự tách giữa các thành phần. Việc hấp phụ/giải hấp lặp đi lặp lại trên "
    "vật liệu hấp phụ quyết định các tốc độ đó.",
    "Rửa giải khỏi cột: sau khi mẫu được dịch chuyển khỏi pha tĩnh, các thành phần "
    "khác nhau rửa giải khỏi cột ở những thời điểm khác nhau. Phân tử có ái lực càng "
    "nhỏ với pha tĩnh thì thời gian ở trong cột càng ngắn. Vì thế thành phần bị "
    "giữ lại ít nhất rửa giải trước, thành phần bị giữ mạnh nhất rửa giải sau cùng. "
    "Đạt được sự tách khi một thành phần bị giữ lại đủ để không chồng lên vùng của "
    "chất tan kế cận.",
    "Phát hiện: các thành phần rời khỏi cột được thu lại. Sau đó nồng độ và đặc "
    "tính của từng thành phần được xác nhận bằng các thủ tục phân tích như quang "
    "phổ hồng ngoại (IR), cộng hưởng từ hạt nhân (NMR), v.v.",
    "Phương pháp tách: xét hỗn hợp gồm ba thành phần x, y và z. Ngay sau khi tiêm "
    "vào cột chưa có sự tách giữa ba thành phần [Hình 16.2(a)]. Khi pha động đẩy "
    "hỗn hợp đi xuống cột, sự tách nhỏ bắt đầu xuất hiện [Hình 16.2(b)]. Giả sử "
    "tốc độ của ba thành phần là:",
]
STEPS_EN = [
    "Feed injection: The feed (mixture of various components) is injected into the "
    "mobile phase. The mobile phase flows through the system under gravity or "
    "capillary action or action of a pump. In the syringe–septum injection, a small "
    "(10 μl) sample is introduced into the pressurised column with a high pressure "
    "syringe, though there are other feed or sample injection systems which are "
    "discussed in the later part of this subsection.",
    "Separation in the column: Different components of the mixture (feed) have "
    "different rates of migration as the mixture is carried by the mobile phase over "
    "the stationary phase. These differential rates provide the separation between "
    "various components. Repeated sorption/desorption that takes place during the "
    "movement of the mixture over the adsorptive material determines the rates.",
    "Elusion from the column: After the sample is displaced from the stationary "
    "phase, the different components in the sample will elute from the column at "
    "different times. The smaller the affinity (attraction) a molecule has for the "
    "stationary phase, the shorter the time spent in the column. Thus, the least "
    "retarded component elutes first, the most strongly retained component elutes "
    "last. Separation is achieved when one component is retarded sufficiently to "
    "prevent overlap with the zone of an adjacent solute as sample components elute "
    "from the column.",
    "Detection: The different components emerging from the column are collected. "
    "Then the concentration and characteristics of each component are confirmed by "
    "using some analytical procedures like infrared (IR) spectroscopy, nuclear "
    "magnetic resonance (NMR), etc.",
    "Method of separation: Consider a mixture consisting of three components x, y, "
    "and z. Initially, as the mixture is just injected into the column there is no "
    "separation between the three components [Fig. 16.2(a)]. As the mobile phase "
    "drives the mixture down the column, a small separation becomes evident between "
    "the three components [Fig. 16.2(b)]. Let us assume that the speeds with which "
    "the three components move is",
]

QUANT_VI = [
    "Chiều cao nhân độ rộng tại nửa chiều cao: phương pháp này nhân chiều cao "
    "đỉnh thực tế với độ rộng tại nửa chiều cao. Một đường cơ sở mới được vẽ để "
    "đo chiều cao và độ rộng tại nửa chiều cao, vì đường cơ sở bình thường (tín "
    "hiệu bằng không) gây sai lệch lớn do đuôi đỉnh.",
    "Đo diện tích bằng planimeter: ở phương pháp này, đỉnh được lần theo bằng một "
    "planimeter, thiết bị cơ học đo diện tích bằng cách dò theo chu vi đỉnh. Phép "
    "đo diện tích kém chính xác hơn tích chiều cao–độ rộng vì sai số khi đặt đường "
    "cơ sở, dò đường viền đỉnh và đọc kết quả.",
    "Tam giác hóa: ở phương pháp này, các tiếp tuyến được vẽ vào hai bên đỉnh tại "
    "điểm uốn và diện tích tam giác tạo bởi các tiếp tuyến cùng đường cơ sở được "
    "xác định. Chiều cao được đo từ đường cơ sở đến điểm cắt nhau của các tiếp tuyến.",
]
QUANT_EN = [
    "Height times width at half-height: It involves multiplying the actual peak "
    "height with the width at half-height. A new base line is drawn for measuring "
    "peak height and width at half-height since normal (zero signal) baseline causes "
    "large deviations due to tailing.",
    "Planimetry: In this method, the peak is traced with a planimeter, a mechanical "
    "device which measures area by tracing the perimeter of the peak. Planimetry is "
    "less precise than height–width integrations due to errors caused from placing "
    "the baseline, tracing the peak outline, and obtaining a reading.",
    "Triangulation: In this method tangents are drawn to the sides of the peak at "
    "the inflection points and the area of the triangle formed by these tangents and "
    "the base line is determined. The height is measured from the base line to the "
    "point where the tangents intersect.",
]

EQUIP_VI = [
    "bình chứa dung môi cho pha động",
    "bơm dung môi",
    "cột tiền xử lý, trừ trường hợp pha liên kết",
    "đồng hồ áp suất",
    "thiết bị lấy mẫu hoặc tiêm mẫu để đưa mẫu vào cột",
    "cột tách",
    "đầu dò",
]
EQUIP_EN = [
    "a solvent reservoir for the mobile phase",
    "a solvent pump",
    "a precolumn, except for bonded phases",
    "a pressure gauge",
    "a sampling or injection device to introduce the sample into the column",
    "the separation column",
    "a detector",
]

PUMPS_VI = [
    "Bơm qua lại (reciprocating pumps).",
    "Bơm kiểu kim tiêm (syringe-type pumps).",
    "Bơm áp suất không đổi (constant pressure pumps).",
]
PUMPS_EN = [
    "Reciprocating pumps.",
    "Syringe-type pumps.",
    "Constant pressure pumps.",
]


def body_vi():
    b = []

    b.append(h4("16.3.5 Nguyên lí hoạt động", "16.3.5 Principle of Operation"))
    b.append(ol(STEPS_VI))
    b.append(p("trong đó v (z) là tốc độ của thành phần z; v (y) là tốc độ của "
               "thành phần y; v (x) là tốc độ của thành phần x. Nói cách khác, x có "
               "ái lực lớn nhất còn z có ái lực nhỏ nhất [Hình 16.2(c)]. Vì thế z "
               "rời khỏi cột trước, tiếp theo là y và cuối cùng là x [Hình 16.2(d)]."))
    b.append(eq(EQ2))
    b.append(fig(2, F.fig_f1602()))

    b.append(h4("16.3.6 Đặc tính sắc ký của chất tan",
                "16.3.6 Chromatic Behaviour of Solutes"))
    b.append(p("<b>1. Hệ số phân bố (k):</b> Hệ số phân bố hay hệ số cân bằng được "
               "định nghĩa là nồng độ mol của chất phân tích trong pha tĩnh chia cho "
               "nồng độ mol của chất phân tích trong pha động. Về mặt toán học:"))
    b.append(eq(EQ1))
    b.append(p("Nếu tín hiệu đầu ra của đầu dò được vẽ như một hàm của thời gian, "
               "một chuỗi đỉnh sẽ thu được. Đồ thị như vậy được gọi là sắc đồ và một "
               "sắc đồ điển hình được cho trong Hình 16.3. Các điều kiện vận hành "
               "như pH và nhiệt độ ảnh hưởng đến đầu ra của phép sắc ký. Mức độ phức "
               "tạp của mẫu được thể hiện qua số đỉnh xuất hiện. Thông tin định tính "
               "về thành phần mẫu thu được bằng cách so sánh vị trí đỉnh với vị trí "
               "của chuẩn. Thông tin định lượng về nồng độ tương đối thu được từ "
               "việc so sánh diện tích đỉnh. Trong ngữ cảnh này chúng ta sẽ giới "
               "thiệu ba đặc tính quan trọng của sắc đồ."))
    b.append(p("<b>2. Thời gian lưu (t<sub>R</sub>):</b> Thời gian giữa lúc tiêm mẫu "
               "và lúc đỉnh tới đầu dò ở cuối cột được gọi là thời gian lưu. Mỗi "
               "chất phân tích có thời gian lưu riêng. t<sub>M</sub> là thời gian "
               "pha động đi qua cột."))
    b.append(p("<b>3. Hệ số lưu (K′):</b> Đặc tính này mô tả tốc độ di chuyển của "
               "chất phân tích trên cột. Nó cũng được gọi là hệ số sức chứa và được "
               "biểu diễn như sau:"))
    b.append(eq(EQ3))
    b.append(p("Khi hệ số lưu của một chất phân tích nhỏ hơn 1, quá trình rửa giải "
               "rất nhanh. Lý tưởng nhất, hệ số lưu của chất phân tích nằm giữa 1 và 5."))
    b.append(p("<b>4. Hệ số chọn lọc (α):</b> Đặc tính này mô tả sự tách của hai "
               "thành phần (ví dụ A và B) trên cột và được cho bởi:"))
    b.append(eq(EQ4))
    b.append(p("α luôn lớn hơn 1. Vì thế, trong phương trình trên chúng ta giả thiết "
               "A rửa giải nhanh hơn B."))
    b.append(fig(3, F.fig_f1603()))

    b.append(h4("16.3.7 Phân tích định lượng", "16.3.7 Quantitative Analysis"))
    b.append(p("Trong sắc đồ cột, tín hiệu do đầu dò tạo ra được ghi lại dưới dạng "
               "các đỉnh sắc ký. Diện tích dưới các đỉnh này có thể được tích phân "
               "bằng nhiều cách và dữ liệu thu được liên quan đến thành phần mẫu "
               "có thể được nghiên cứu. Các cách tính diện tích dưới đỉnh như sau."))
    b.append(ol(QUANT_VI))

    b.append(h4("16.4 Sắc ký lỏng", "16.4 Liquid Chromatography"))
    b.append(p("Chỉ 20% số hợp chất đã biết có thể phân tích bằng sắc ký khí do độ "
               "bay hơi hoặc độ bền nhiệt không đủ. Sắc ký cột lỏng không có hạn chế "
               "này. Việc thay đổi hoặc kết hợp dung môi có thể tạo ra các hiệu ứng "
               "chọn lọc đặc biệt mà không có khi pha động là khí. Sắc ký lỏng truyền "
               "thống được thực hiện dưới trọng lực, vì thế phân tích diễn ra chậm. "
               "Trong sắc ký lỏng, áp suất được đặt lên cột để đẩy pha động đi nhanh "
               "hơn nhiều. Áp suất được tạo bằng hệ thống bơm."))
    b.append(p("Các thiết bị thường dùng cho sắc ký lỏng là:"))
    b.append(ol(EQUIP_VI))

    b.append(h4("16.4.1 Hệ thống cấp dung môi",
                "16.4.1 Solvent Delivery System"))
    b.append(p("Hệ thống cấp dung môi phải cung cấp thể tích dung môi chính xác trong "
               "phạm vi lưu lượng tương đối rộng. Phải xét đến các đặc tính khác như "
               "áp suất tối đa đạt được, khả năng tương thích với các bộ phận trong "
               "hệ thống sắc ký lỏng hiệu năng cao, khả năng tương thích với nhiều "
               "dung môi và mức nhiễu thấp của đầu dò do dao động dòng. Cũng cần loại "
               "bỏ không khí và các khí khác hòa tan trong dung môi. Có ba loại bơm "
               "chính dùng để cấp dung môi."))
    b.append(ol(PUMPS_VI))
    b.append(p("Việc lựa chọn bơm được thực hiện sau khi cân nhắc có tách riêng hay "
               "rửa giải gradient, giới hạn phát hiện nhỏ nhất mong muốn, loại cột "
               "tách, đầu dò được dùng, độ chính xác trong lượng hóa và chi phí của "
               "máy sắc ký trọn gói."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("16.3.5 Principle of Operation", "16.3.5 Principle of Operation"))
    b.append(ol(STEPS_EN))
    b.append(p("where v (z) is the speed of component z; v (y) is the speed of "
               "component y; v (x) is the speed of component x. In other words, x has "
               "the maximum affinity whereas z has the least [Fig. 16.2(c)]. Thus z "
               "will emerge of the column first followed by y, followed by x "
               "[Fig. 16.2(d)]."))
    b.append(eq(EQ2))
    b.append(fig(2, F.fig_f1602()))

    b.append(h4("16.3.6 Chromatic Behaviour of Solutes",
                "16.3.6 Chromatic Behaviour of Solutes"))
    b.append(p("<b>1. Partition co-efficient (k):</b> Partition co-efficient or "
               "equilibrium co-efficient is defined as the molar concentration of "
               "analyte in the stationary phase divided by the molar concentration of "
               "the analyte in the mobile phase. Mathematically"))
    b.append(eq(EQ1))
    b.append(p("If the output signal from the detector is plotted as function of "
               "time, a series of peak is obtained. Such a plot is called "
               "chromatogram and a typical plot is shown in Fig. 16.3. Operating "
               "conditions such as pH and temperature affect the output of "
               "chromatography. The level of complexity of the sample is indicated "
               "by the number of peaks which appear. Qualitative information about "
               "the sample composition is obtained by comparing peak positions with "
               "those of standards. Quantitative information regarding relative "
               "concentrations can be obtained from peak area comparisons. In this "
               "context we shall introduce three important characteristics of the "
               "chromatogram."))
    b.append(p("<b>2. Retention time (t<sub>R</sub>):</b> The time between sample "
               "injection and a peak reaching a detector at the end of the column is "
               "termed as retention time. Each analyte has a different retention "
               "time. t<sub>M</sub> is the time taken for the mobile phase to pass "
               "through the column."))
    b.append(p("<b>3. Retention factor (K′):</b> It describes the migration rate of "
               "an analyte on a column. It is also called capacity factor and it is "
               "expressed as follows:"))
    b.append(eq(EQ3))
    b.append(p("When an analyte’s retention factor is less than 1, elution is very "
               "fast. Ideally, the retention factor for an analyte is between 1 and 5."))
    b.append(p("<b>4. Selectivity factor (α):</b> It describes the separation of two "
               "components (say A and B) on the column and is given by"))
    b.append(eq(EQ4))
    b.append(p("α > 1 always. Therefore, in the above equation we have assumed A "
               "elutes faster than B."))
    b.append(fig(3, F.fig_f1603()))

    b.append(h4("16.3.7 Quantitative Analysis", "16.3.7 Quantitative Analysis"))
    b.append(p("In column chromatogram the signal generated by the detector is "
               "graphically recorded in the form of chromatographic peaks. The area "
               "under these peaks can then be integrated in a variety of ways and the "
               "resulting data related to the composition of the samples can be "
               "studied. The ways in which area under the peak can be calculated are "
               "as follows."))
    b.append(ol(QUANT_EN))

    b.append(h4("16.4 Liquid Chromatography", "16.4 Liquid Chromatography"))
    b.append(p("Only 20% of the known compounds can be analysed by gas chromatography "
               "owing to insufficient volatility or thermal stability. The liquid "
               "column chromatography does not have this limitation. The interchange "
               "or combination of solvents can provide special selectivity effects "
               "that are absent when the mobile phase is a gas. Traditional liquid "
               "chromatography was achieved by gravity. Hence analysis took place at "
               "a slow rate. In liquid chromatography, a pressure is applied to the "
               "column, forcing the mobile phase through at a much higher rate. The "
               "pressure is applied using a pumping system."))
    b.append(p("The common equipments for liquid chromatography are:"))
    b.append(ol(EQUIP_EN))

    b.append(h4("16.4.1 Solvent Delivery System", "16.4.1 Solvent Delivery System"))
    b.append(p("The solvent delivery system must supply precise volume of solvent over "
               "a relatively broad flow range. One must consider other features which "
               "are maximum pressure attainable; compatibility with other components "
               "in the high-performance liquid chromatography system, compatibility "
               "with a wide choice of solvents, and low noise level in the detector "
               "resulting from any pulsations. Removal of dissolved air and other "
               "gases is also necessary. There are three main types of pumps used for "
               "the delivery, namely"))
    b.append(ol(PUMPS_EN))
    b.append(p("The choice of pump is to be made after considering whether isolation "
               "or gradient elution is to be performed, the minimum delectability "
               "limit desired, type of separation column, the detector employed "
               "precision in quantisation, and the cost of the packaged "
               "chromatograph."))
    return "".join(b)
