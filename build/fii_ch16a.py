# -*- coding: utf-8 -*-
"""FII Unit 16A - Gas Chromatography, sections 16.1-16.3.4."""
from fii_common import h4, p, fig, ol

import fiifig16 as F


METHODS_VI = [
    "Sắc ký khí dùng bình khí áp suất cao và khí mang, chẳng hạn helium, để "
    "đưa chất tan đi qua cột.",
    "Sắc ký hấp phụ khí (khí–rắn) dùng lớp nhồi chứa chất hấp phụ làm pha tĩnh. "
    "Các chất hấp phụ thường gặp là zeolite, silica gel và alumina hoạt tính. "
    "Phương pháp này chủ yếu dùng để tách hỗn hợp khí.",
    "Sắc ký khí–lỏng là dạng phổ biến hơn của sắc ký khí phân tích. Trong cột "
    "loại này, một chất rắn xốp trơ được phủ bằng chất lỏng nhớt đóng vai trò "
    "pha tĩnh. Diatomaceous Earth là chất rắn được dùng phổ biến nhất. Các chất "
    "tan trong dòng cấp vào hòa tan vào pha lỏng rồi cuối cùng bay hơi, vì thế "
    "phép tách dựa trên độ bay hơi tương đối.",
    "Sắc ký khí mao quản dùng thành ống mao quản bằng thủy tinh hoặc silica "
    "nóng chảy được phủ chất hấp phụ hoặc dung môi khác. Cột chỉ có sức chứa "
    "hạn chế vì lượng pha tĩnh rất ít; tuy nhiên phương pháp này vẫn tách hỗn "
    "hợp rất nhanh.",
]
METHODS_EN = [
    "Gas chromatography makes use of a pressurised gas cylinder and a carrier gas, "
    "such as helium, to carry the solute through the column.",
    "Gas adsorption (gas–solid) chromatography involves a packed bed comprising an "
    "adsorbent used as the stationary phase. Common adsorbents are zeolite, silica "
    "gel, and activated alumina. This method is mainly used for separating mixtures "
    "of gases.",
    "Gas–liquid chromatography is a more common type of analytical gas "
    "chromatography. In this type of column, an inert porous solid is coated with a "
    "viscous liquid which acts as the stationary phase. Diatomaceous Earth is the "
    "most common solid used. Solutes in the feed stream dissolve into the liquid "
    "phase and eventually vaporise. The separation is thus based on relative "
    "volatilities.",
    "Capillary gas chromatography uses glass or fused silica capillary walls that "
    "are coated with an absorbent or other solvent. The column has only a limited "
    "capacity because of the small amount of stationary phase. However, this method "
    "also yields rapid separation of mixtures.",
]

FLUIDS_VI = [
    "Sắc ký khí: pha động là khí, nói chung có tính trơ. Pha tĩnh là chất hấp phụ "
    "rắn hoặc chất lỏng phân bố trên bề mặt của giá thể xốp trơ.",
    "Sắc ký lỏng: pha động nói chung là chất lỏng có độ nhớt thấp chảy qua lớp "
    "pha tĩnh. Lớp này có thể là chất lỏng không trộn lẫn được phủ lên giá thể "
    "xốp, màng lỏng liên kết với bề mặt chất hấp phụ rắn, hoặc chất rắn có kích "
    "thước lỗ kiểm soát được.",
]
FLUIDS_EN = [
    "Gas chromatography: Here the mobile phase is a gas. Generally the gas is inert "
    "in nature. The stationary phase is adsorbent (solid) or liquid distributed over "
    "the surface of a porous, inert support.",
    "Liquid chromatography: Here the mobile phase is generally a low viscosity liquid "
    "which flows through the stationary phase bed. This bed may be of an immiscible "
    "liquid coated onto a porous support, a thin film of liquid phase bonded to the "
    "surface of adsorbent (solid), or a solid of controlled pore size.",
]

DETECTORS_VI = [
    "đầu dò dẫn nhiệt (thermal conductivity detector)",
    "đầu dò ion hóa ngọn lửa (flame ionisation detector)",
    "đầu dò phát xạ ion nhiệt (thermo ionic emission detector)",
    "đầu dò quang hóa ngọn lửa (flame photometric detector)",
    "đầu dò bắt electron (electron capture detector)",
    "đầu dò helium (helium detector)",
]
DETECTORS_EN = [
    "thermal conductivity detector",
    "flame ionisation detector",
    "thermo ionic emission detector",
    "flame photometric detector",
    "electron capture detector",
    "helium detector",
]


def body_vi():
    b = []

    b.append(h4("16.1 Giới thiệu", "16.1 Introduction"))
    b.append(p("Phép sắc ký là phương pháp dùng để tách và/hoặc phân tích các hỗn "
               "hợp phức tạp. Đây là phương pháp tách, nhận dạng và xác định các "
               "thành phần của hỗn hợp khí phức tạp. Nói chung, trong phép tách sắc "
               "ký mẫu được hòa tan trong một pha động, có thể là khí, chất lỏng "
               "hoặc chất lưu siêu tới hạn. Các thành phần cần tách được phân bố "
               "giữa hai pha không trộn lẫn là pha tĩnh và pha động khi đưa chúng "
               "tiếp xúc nhau. Pha tĩnh tạo thành lớp nền và pha động thấm qua lớp "
               "này. Hai pha được chọn sao cho các thành phần của mẫu phân bố giữa "
               "pha động và pha tĩnh. Thành phần được giữ mạnh bởi pha tĩnh di "
               "chuyển chậm theo dòng pha động, trong khi thành phần được giữ yếu "
               "đi nhanh hơn. Nhờ sự khác nhau về tốc độ, các thành phần tách thành "
               "các dải hoặc vùng rời rạc có thể phân tích định tính và định lượng."))
    b.append(p("Với sắc ký khí có thể tách các hỗn hợp phức tạp với độ chính xác "
               "cao. Ngay cả các thành phần rất giống nhau, chẳng hạn protein chỉ "
               "khác nhau ở một thành phần amino acid, cũng có thể được tách. "
               "Trước đây việc tách các hợp chất sinh học này bằng sắc ký rất tốn "
               "công, mất nhiều thời gian và không tin cậy. Sắc ký có thể dùng để "
               "tách các sản phẩm rất tinh vi vì điều kiện thực hiện phép đo thường "
               "không khắc nghiệt. Thông tin thu được từ sắc ký khí không chỉ hữu "
               "ích cho nhà nghiên cứu muốn biết mình đã tổng hợp chất gì trong "
               "phòng thí nghiệm mà còn cho kỹ sư và nhà khoa học muốn biết thành "
               "phần sản phẩm của mình hoặc của đối thủ cạnh tranh."))

    b.append(h4("16.2 Các phương pháp sắc ký khác nhau",
                "16.2 Different Methods in Chromatography"))
    b.append(p("Các phương pháp chính được liệt kê dưới đây."))
    b.append(ol(METHODS_VI))

    b.append(h4("16.3 Cơ sở của sắc ký", "16.3 Basics of Chromatography"))
    b.append(p("Về cơ bản, máy sắc ký khí gồm sáu bộ phận: (a) nguồn khí mang "
               "trong bình áp suất cao, (b) hệ thống tiêm mẫu, (c) cột tách, "
               "(d) đầu dò, (e) máy ghi và (f) khoang điều hòa nhiệt độ để chứa "
               "cột. Sơ đồ của máy sắc ký khí được cho trong Hình 16.1."))

    b.append(h4("16.3.1 Cột", "16.3.1 Column"))
    b.append(p("Về cơ bản có hai loại cột: cột nhồi và cột mở dạng ống hay cột "
               "mao quản. Cột nhồi được chế tạo từ ống thép không gỉ, đồng hoặc "
               "thủy tinh có đường kính 1.6–9.5 mm và chiều dài 3 m. Cột mao quản "
               "có đường đi không bị cản trở cho khí mang bên trong cột. Đây là "
               "ống dài và hẹp, chiều dài 50–150 m, đường kính 0.25 mm, thành trong "
               "được phủ pha lỏng tĩnh dày khoảng 1 micron. Cột chế tạo từ thủy "
               "tinh Pyrex đã xử lý bằng silane (silicon tetrahydride) có đặc tính "
               "tốt nhất. Sức chứa mẫu của cột mao quản chủ yếu do độ dày của pha "
               "tĩnh trên thành cột quyết định; lớp phủ thường dùng là silicone gum. "
               "Cột nhồi thường được uốn thành nhiều vòng và đặt trong khoang điều "
               "hòa nhiệt độ. Cột mao quản được cuốn thành hình xoắn mở, dạng giỏ "
               "hoặc dạng bánh plan."))
    b.append(fig(1, F.fig_f1601()))

    b.append(h4("16.3.2 Hệ thống tiêm mẫu", "16.3.2 Sample Injection System"))
    b.append(p("Pha động gồm một dung môi, trong đó mẫu được tiêm vào. Mẫu và dung "
               "môi chảy qua cột cùng nhau, vì thế pha động đôi khi được gọi là "
               "‘chất lỏng mang’. Pha tĩnh là vật liệu trong cột đối với các thành "
               "phần cần tách của mẫu có ái lực khác nhau. Tùy theo vật liệu cấu "
               "tạo pha động, có hai dạng quá trình sắc ký."))
    b.append(ol(FLUIDS_VI))
    b.append(p("Mẫu phải được đưa vào ở trạng thái hơi với thể tích nhỏ nhất và "
               "trong thời gian ngắn nhất mà không bị phân hủy. Mẫu lỏng, có thể "
               "tích 1–10 μl, thường được tiêm bằng microkim qua vách cao su silicone "
               "tự kín. Phương pháp chính xác và tinh xảo nhất cho mẫu khí dùng vòng "
               "mẫu đã hiệu chuẩn (0.5–10 ml) và van quay nhiều cổng. Mẫu càng nhỏ "
               "thì dạng đỉnh càng tốt. Khi cần phân tích dung dịch rất loãng, việc "
               "dùng cột tiền tập trung, chẳng hạn polymer xốp 2,6-diphenyl-p-"
               "phenylene oxide, cho phép chuyển định lượng tới 20 μl mẫu. Pha lỏng "
               "tĩnh đảm nhiệm việc tách mẫu. Ngoài tính chọn lọc, pha lỏng còn phải "
               "ổn định về hóa học và nhiệt."))

    b.append(h4("16.3.3 Buồng điều hòa nhiệt độ",
                "16.3.3 Temperature-Controlled Chamber"))
    b.append(p("Lò được dùng để duy trì kiểm soát nhiệt độ chính xác quanh cột. Vì "
               "vậy lò cột phải tránh được ảnh hưởng của nhiệt độ môi trường thay "
               "đổi và phải có hệ thống dòng khí thiết kế tốt, đầy đủ."))

    b.append(h4("16.3.4 Đầu dò", "16.3.4 Detectors"))
    b.append(p("Đầu dò cảm nhận sự hiện diện của từng thành phần khi chúng rời khỏi "
               "cột. Sau khuếch đại, đầu ra của đầu dò được vẽ trên máy ghi. Các loại "
               "đầu dò thường dùng gồm:"))
    b.append(ol(DETECTORS_VI))
    b.append(p("Đầu dò trong sắc ký nói chung hoạt động theo hai cách: đáp ứng theo "
               "nồng độ chất tan hoặc theo lưu lượng khối. Đầu dò loại thứ nhất cho "
               "tín hiệu tỉ lệ với nồng độ chất tan đi qua đầu dò; khi vẽ tín hiệu "
               "theo thời gian sẽ thu được một đỉnh rửa giải. Với loại này, diện "
               "tích đỉnh tỉ lệ với khối lượng thành phần và tỉ lệ nghịch với lưu "
               "lượng pha động, vì thế cần giữ lưu lượng không đổi. Ở đầu dò vi "
               "phân đáp ứng theo lưu lượng khối, diện tích đỉnh tỉ lệ trực tiếp "
               "với tổng khối lượng và không phụ thuộc vào lưu lượng pha động."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("16.1 Introduction", "16.1 Introduction"))
    b.append(p("Chromatography is a method used to separate and/or to analyse complex "
               "mixtures. It is the method of separation, identification, and "
               "determination of components of complex mixture of gases. In general "
               "chromatographic separations the sample is dissolved in a mobile "
               "phase, which may be gas, liquid, or a supercritical fluid. The "
               "components to be separated are distributed between two mutually "
               "immiscible phases: stationary phase and mobile phase which are "
               "brought into contact. The stationary phase forms the bed and the "
               "mobile phase percolates through it. The two phases are chosen so "
               "that the components of the sample distribute themselves between the "
               "mobile and stationary phases. The components strongly retained by "
               "the stationary phase move slowly with the flow of mobile phase. "
               "However, the components that are weakly held by the stationary phase "
               "travel rapidly. Therefore, due to these differences in flow rate, "
               "sample components separate into discrete bands, or zones, that can "
               "be analysed qualitatively and quantitatively."))
    b.append(p("By gas chromatography we can separate complex mixtures with great "
               "precision. Even very similar components like proteins varying only "
               "by a single amino acid composition can be separated. Earlier "
               "chromatography separating these biological compounds was extremely "
               "tedious, time-consuming, and unreliable. Chromatography can be used "
               "to separate very delicate products, since the conditions under which "
               "it is performed are not typically severe. The information obtained "
               "by gas chromatography is not only useful for a researcher who wants "
               "to know what material he or she has synthesised in the laboratory "
               "but also for scientists/engineers who want to know the composition "
               "of their own or competitors products."))

    b.append(h4("16.2 Different Methods in Chromatography",
                "16.2 Different Methods in Chromatography"))
    b.append(p("The different methods are as follows."))
    b.append(ol(METHODS_EN))

    b.append(h4("16.3 Basics of Chromatography", "16.3 Basics of Chromatography"))
    b.append(p("Basically, a gas chromatograph consists of six parts: (a) a supply of "
               "carrier gas in a high pressure cylinder, (b) a sample injection "
               "system, (c) the separation column, (d) the detector, (e) a recorder, "
               "and (f) a temperature-controlled compartment for housing the column. "
               "The schematic of a gas chromatograph is given in Fig. 16.1."))

    b.append(h4("16.3.1 Column", "16.3.1 Column"))
    b.append(p("There are basically two types of columns, the packed and the open "
               "tubular or capillary column. The packed columns are made of stainless "
               "steel, copper, or glass tubing of diameter 1.6–9.5 mm and 3 m in "
               "length. Capillary columns have an open unrestricted path for the "
               "carrier gas within the column. It is a long narrow tubing of length "
               "50–150 m and diameter 0.25 mm and its inner wall is coated with the "
               "liquid stationary phase to about 1 micron thickness. Columns "
               "constructed of silane (silicon tetrahydride) treated Pyrex glass have "
               "the most desirable features. The sample capacity of capillary column "
               "is determined principally by the thickness of the stationary phase on "
               "the column walls. The coating usually done is of silicone gum. Packed "
               "columns are usually formed into several coils and placed within the "
               "temperature-controlled compartment. Capillary columns have tubing "
               "coiled in to an open spiral, a basket-coil, or a flat pancake shape."))
    b.append(fig(1, F.fig_f1601()))

    b.append(h4("16.3.2 Sample Injection System", "16.3.2 Sample Injection System"))
    b.append(p("The mobile phase comprises a solvent into which the sample is "
               "injected. The sample and the solvent flow through the column "
               "together; hence, the mobile phase is often called as ‘carrier fluid’. "
               "The stationary phase is the material in the column for which the "
               "components of the sample to be separated have varying affinities. "
               "Depending on the materials which comprise the mobile phase, two "
               "general types of chromatographic process exist and they are:"))
    b.append(ol(FLUIDS_EN))
    b.append(p("The sample must be introduced in a vapour state in the smallest "
               "possible volume and in a minimum time without decomposition. Liquid "
               "samples, 1–10 μl in volume are usually injected by a microsyringe "
               "through a self-sealing silicone rubber septum. The most accurate and "
               "precise method for gas samples used a calibrated sample loop "
               "(0.5–10 ml) and a multiport rotary valve. The smaller the sample, the "
               "better the peak shapes. When very dilute solutions are to be "
               "analysed, the use of a concentration precolumn, such as "
               "2,6-diphenyl-p-phenylene oxide porous polymer, allows the quantitative "
               "transfer of up to 20 μl of sample. The stationary liquid phase "
               "provides separation of the sample. In addition to selectivity, the "
               "liquid phase should be chemically and thermally stable."))

    b.append(h4("16.3.3 Temperature-Controlled Chamber",
                "16.3.3 Temperature-Controlled Chamber"))
    b.append(p("The oven is used for maintaining the precise temperature control "
               "around the column. Hence, the column oven should be free from the "
               "influence of changing ambient temperatures and should have a "
               "well-designed and adequate air flow system."))

    b.append(h4("16.3.4 Detectors", "16.3.4 Detectors"))
    b.append(p("The detector senses the presence of the individual components as "
               "they leave the column. The detector output, after amplification, is "
               "traced on recorder. The different types of detectors generally used "
               "are:"))
    b.append(ol(DETECTORS_EN))
    b.append(p("Detectors in chromatography are generally operated in two different "
               "ways. They respond either to the concentration of solute or the mass "
               "flow rate. Those responding to the concentration yield a signal which "
               "is proportional to the solute concentration which traverses the "
               "detector. An elution peak will result when the signal is plotted "
               "against time. For such detectors, the area under the peak is "
               "proportional to the mass of a component and is inversely proportional "
               "to the flow rate of the mobile phase. Hence, care is necessary for "
               "keeping the flow of mobile phase constant for such detectors. In "
               "differential detectors that respond to mass flow rate, the peak area "
               "is directly proportional to the total mass and there is no dependency "
               "on flow rate of the mobile phase."))
    return "".join(b)
