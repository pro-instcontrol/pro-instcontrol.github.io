# -*- coding: utf-8 -*-
"""FII Unit 15A - Dissolved Oxygen Sensors, sections 15.1-15.4."""
from fii_common import h4, p, eq, fig, ol

import fiifig15 as F

R1 = "O<sub>2</sub> + 2H<sub>2</sub>O + 2e⁻ → H<sub>2</sub>O<sub>2</sub> + 2OH⁻"
R2 = "H<sub>2</sub>O<sub>2</sub> + 2e⁻ → 2OH⁻"
R3 = "Ag + Cl⁻ → AgCl + e⁻"
R4 = "4Ag + O<sub>2</sub> + 2H<sub>2</sub>O + 4Cl⁻ → 4AgCl + 4OH⁻"
R5 = "O<sub>2</sub> + 2H<sub>2</sub>O + 4e⁻ → 4OH⁻"
R6 = "Pb → Pb<sup>2+</sup> + 2e⁻"
R7 = "O<sub>2</sub> + 2Pb + 2H<sub>2</sub>O → 2Pb(OH)<sub>2</sub>"


def body_vi():
    b = []
    b.append(h4("15.1 Mở đầu", "15.1 Introduction"))
    b.append(p("Các quy trình công nghệ sinh học dùng tế bào vi sinh, tế bào động vật "
               "và thực vật hoặc các thành phần của tế bào như enzyme để chế tạo sản "
               "phẩm mới và tiêu hủy chất thải có hại. Các quy trình này cần kĩ thuật "
               "điều khiển hiệu quả vì nhu cầu ngày càng cao về năng suất, chất lượng "
               "sản phẩm và trách nhiệm môi trường. Điều này đặc biệt đúng khi vật liệu "
               "sinh học dùng trong quy trình đắt tiền và cần kiểm soát chặt chẽ việc "
               "hình thành sản phẩm, như trong nuôi cấy tế bào động vật."))
    b.append(p("Bình phản ứng sinh học là nơi diễn ra quy trình công nghệ sinh học; "
               "thiết kế và vận hành có điều khiển của nó rất quan trọng cho độ sạch, "
               "số lượng, hiệu suất và an toàn. Về cơ bản có hai loại quy trình sinh "
               "học là hiếu khí và kị khí, tùy theo cần hay không cần oxy. Nhiều loại "
               "bình phản ứng được thiết kế và sử dụng trong phòng thí nghiệm lẫn công "
               "nghiệp quy mô lớn, như bình khuấy liên tục, cột bọt, cột nâng, bình "
               "đung đưa và bình đệm tĩnh; theo tên gọi, chúng dùng cho phản ứng sinh "
               "học hiếu khí."))
    b.append(p("Phản ứng sinh học diễn ra chậm, có khi mất vài ngày hoặc ít nhất vài "
               "giờ. Tuy vậy vẫn có sinh nhiệt hoặc hấp thụ nhiệt và sự thay đổi pH "
               "của chất lỏng theo thời gian. Nhiệt độ và pH được coi là biến môi "
               "trường và cần giữ trong dải hẹp để vi sinh vật tồn tại. Hàm lượng oxy "
               "hòa tan trong chất lỏng có lẽ là biến công nghệ đơn lẻ quan trọng nhất "
               "để tối đa hóa năng suất sản phẩm. Tốc độ quạt trong bình khuấy liên tục "
               "là biến điều khiển tương ứng. Vì vậy quy trình sinh học cần đo liên tục "
               "oxy hòa tan, nhiệt độ và pH."))

    b.append(h4("15.2 Cảm biến oxy hòa tan", "15.2 Dissolved Oxygen Sensing"))
    b.append(p("Cảm biến hoặc điện cực oxy hòa tan được dùng rộng rãi trong nghiên cứu "
               "và công nghiệp. So với phân tích hóa học, đo oxy hòa tan trong nước bằng "
               "điện cực phủ màng có các ưu điểm sau:"))
    b.append(ol([
        "Đơn giản.",
        "Ít bị nhiễu bởi các chất tan khác trong nước.",
        "Đo tại chỗ với hằng số thời gian nhỏ hơn.",
        "Đo liên tục.",
        "Điều khiển thời gian thực nồng độ oxy hòa tan trong bình phản ứng sinh học "
        "hoặc nhà máy xử lý nước thải.",
    ]))
    b.append(p("Cảm biến DO<sub>2</sub> được phát triển cho nhiều lĩnh vực nhằm đáp ứng "
               "yêu cầu riêng của từng ứng dụng, ví dụ đầu dò DO<sub>2</sub> có thể hấp "
               "tiệt trùng bằng hơi nước cho bình phản ứng sinh học, vi điện cực oxy để "
               "đo trong mô người, cảm biến đáp ứng nhanh để phân tích khí hô hấp và "
               "phép đo dấu vết oxy trong nước cấp lò hơi. Ba lĩnh vực rộng mà phép đo "
               "nồng độ DO<sub>2</sub> là thiết yếu là kỹ thuật sinh hóa, vi sinh học "
               "và kỹ thuật môi trường."))

    b.append(h4("15.3 Nguyên lí hoạt động của điện cực phân cực",
                "15.3 Principle of Operation of Polarographic Electrode"))
    b.append(p("Khi một điện cực kim loại quý như platinum hoặc gold được đặt âm hơn "
               "0.6–0.8 V so với điện cực tham chiếu calomel hoặc Ag/AgCl trong dung "
               "dịch KCl trung tính, oxy hòa tan bị khử tại bề mặt catôt. Hiện tượng "
               "này được quan sát qua giản đồ dòng–áp gọi là polarogram, như Hình "
               "15.1(a). Dòng ban đầu tăng khi điện áp phân cực âm tăng, rồi tiến vào "
               "vùng bão hòa trong đó dòng gần như không đổi. Trong vùng này phản ứng "
               "của oxy tại catôt diễn ra nhanh đến mức tốc độ phản ứng bị giới hạn "
               "bởi khuếch tán oxy tới bề mặt catôt."))
    b.append(p("Nếu tiếp tục tăng điện áp phân cực âm, dòng đầu ra tăng nhanh do các "
               "phản ứng khác, chủ yếu là khử nước thành hydrogen. Nếu đặt một điện áp "
               "cố định trong vùng bão hòa, dòng đầu ra có thể vẽ theo các nồng độ oxy "
               "hòa tan khác nhau như Hình 15.1(b). Cần lưu ý rằng dòng không tỉ lệ với "
               "nồng độ thực tế mà với hoạt độ hoặc áp suất riêng tương đương của oxy "
               "hòa tan, thường gọi là ‘oxygen tension’. Với Ag/AgCl làm điện cực tham "
               "chiếu, người ta thường đặt điện áp cố định giữa –0.6 và –0.8 V."))
    b.append(fig(1, F.fig_f1501()))
    b.append(p("Khi catôt, anôt và chất điện giải bị ngăn cách với môi trường đo bằng "
               "màng nhựa thấm khí nhưng không thấm hầu hết ion, và phần lớn trở kháng "
               "truyền khối nằm trong màng, hệ điện cực có thể đo oxygen tension trong "
               "nhiều chất lỏng khác nhau. Đó là nguyên lí cơ bản của cảm biến DO<sub>2</sub> "
               "phân cực phủ màng. Điện cực phân cực được cho trong Hình 15.2."))
    b.append(fig(2, F.fig_f1502()))
    b.append(p("Đối với điện cực phân cực, các phản ứng là:"))
    b.append(p("Phản ứng tại catôt:"))
    b.append(eq(R1))
    b.append(eq(R2))
    b.append(p("Phản ứng tại anôt:"))
    b.append(eq(R3))
    b.append(p("Phản ứng tổng:"))
    b.append(eq(R4))
    b.append(p("Phản ứng tạo kiềm cho môi trường và cũng tạo ra một lượng nhỏ hydrogen "
               "peroxide."))

    b.append(h4("15.4 Nguyên lí hoạt động của điện cực galvanic",
                "15.4 Principle of Operation of Galvanic Electrode"))
    b.append(p("Điện cực galvanic được cho trong Hình 15.3. Khác với loại phân cực, nó "
               "không cần nguồn điện áp ngoài để khử oxy tại catôt. Khi dùng kim loại "
               "cơ bản như kẽm, chì hoặc cadmium làm anôt và kim loại quý như bạc hoặc "
               "vàng làm catôt, điện áp do cặp điện cực sinh ra đủ để khử oxy tại bề mặt "
               "catôt."))
    b.append(fig(3, F.fig_f1503()))
    b.append(p("Các phản ứng của đầu dò galvanic bạc–chì là:"))
    b.append(p("Phản ứng tại catôt:"))
    b.append(eq(R5))
    b.append(p("Phản ứng tại anôt:"))
    b.append(eq(R6))
    b.append(p("Phản ứng tổng:"))
    b.append(eq(R7))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("15.1 Introduction", "15.1 Introduction"))
    b.append(p("Bioprocess operations make use of microbial, animal, and plant cells "
               "and components of cells such as enzymes to manufacture new products "
               "and to destroy harmful wastes. These processes require effective "
               "control techniques due to increased demand on productivity, product "
               "quality, and environmental responsibility. It is typically so in the "
               "case where the biomaterials used in the process are costly and "
               "required stringent control over product formation as in animal cell "
               "culture."))
    b.append(p("Bioreactor is where the bioprocess operation takes place, and its "
               "design and controlled operation are very important for several "
               "aspects of production such as purity, quantity, efficiency, safety, "
               "etc. Basically, there are two kinds of bioprocesses, one aerobic and "
               "the other anaerobic, depending on whether oxygen is required or not "
               "required to carry out the bioprocess operation. There are several "
               "types of bioreactors designed and used in the laboratory as well as "
               "in large-scale industrial applications. Some of these are continuous "
               "stirred tank, bubble column, airlift, see-saw, and packed bed "
               "reactors. As their names indicate, they are meant for aerobic "
               "bio-reaction processes."))
    b.append(p("Bio-reaction is a slow process and takes days or at least hours to "
               "complete. Nevertheless, there is some heat generation (or absorption) "
               "and change in pH value of the bioreactor fluid over the time takes "
               "place. Temperature and pH values of the bioreactor fluid are "
               "considered as environmental variables and need to be controlled "
               "within a tight band for the micro-organisms to survive. Dissolved "
               "oxygen content of the bioreactor fluid is probably the most important "
               "single process variable for maximising the product yield. The fan "
               "speed in the continuous stirred tank reactor acts as the "
               "corresponding control variable. Thus, a bio-reaction process requires "
               "continuous measurement of the dissolved oxygen content, temperature, "
               "and pH value of the bioreactor fluid."))

    b.append(h4("15.2 Dissolved Oxygen Sensing", "15.2 Dissolved Oxygen Sensing"))
    b.append(p("Dissolved oxygen sensors or electrodes have been widely used both in "
               "research and industry. Compared with the chemical analysis, the "
               "measurement of dissolved oxygen in water by membrane-covered "
               "electrode offers several advantages. They are as follows:"))
    b.append(ol([
        "Simplicity.",
        "Less interference by other solutes in water.",
        "In-situ measurement with lower time constant.",
        "Continuous measurement.",
        "Real-time control of dissolved oxygen concentration in bioreactors or "
        "wastewater treatment plant.",
    ]))
    b.append(p("Dissolved oxygen (DO<sub>2</sub>) sensors have been developed for "
               "different areas to meet requirements of the specific applications. "
               "Examples are steam sterilisable DO<sub>2</sub> probe suitable for "
               "bioreactor, oxygen micro-electrodes for DO<sub>2</sub> measurement in "
               "human tissue, fast responding sensor for respiratory gas analysis, "
               "and measurement of trace of oxygen in boiler feed water. Three broad "
               "areas where the measurement of DO<sub>2</sub> concentration is "
               "essential are biochemical engineering, microbiology, and "
               "environmental engineering."))

    b.append(h4("15.3 Principle of Operation of Polarographic Electrode",
                "15.3 Principle of Operation of Polarographic Electrode"))
    b.append(p("When an electrode of noble metal such as platinum or gold is made "
               "0.6–0.8 V negative with respect to a reference electrode made of "
               "calomel or Ag/AgCl in a neutral potassium chloride (KCl) solution, "
               "the dissolved oxygen is reduced at the surface of the cathode. This "
               "phenomenon can be observed from a current–voltage diagram, called a "
               "polarogram, of the electrode. As shown in Fig. 15.1(a), the current "
               "increases initially with an increase in the negative bias voltage. "
               "Then it reaches a region where the current becomes essentially "
               "constant. In this saturation region of the polarogram, the reaction "
               "of oxygen at the cathode is so fast that the rate of reaction is "
               "limited by the diffusion of oxygen to the cathode surface."))
    b.append(p("When the negative bias voltage is further increased, the current "
               "output of the electrode increases rapidly due to other reactions, "
               "mainly, the reduction of water to hydrogen. Now, if a fixed voltage "
               "in the saturation region of the polarogram is applied to the cathode, "
               "then the current output of the electrode can be plotted for different "
               "dissolved oxygen concentrations. Figure 15.1(b) shows such a "
               "calibration curve. It has to be noted that the current is proportional "
               "not to the actual concentration but to the activity or equivalent "
               "partial pressure of dissolved oxygen, which is often referred to as "
               "‘oxygen tension’. A fixed voltage between –0.6 and –0.8 V is usually "
               "applied as the bias voltage (or polarisation voltage) when using "
               "Ag/AgCl as the reference electrode."))
    b.append(fig(1, F.fig_f1501()))
    b.append(p("When the cathode, anode, and electrolyte are separated from the "
               "measuring medium with a plastic membrane, which is permeable to gas "
               "but not to most of the ions, and when most of the mass transfer "
               "resistance is confined in the membrane, the electrode system can "
               "measure oxygen tension in various liquids. This is the basic "
               "operating principle of the membrane-covered polarographic DO<sub>2</sub> "
               "sensor. A polarographic electrode is shown in Fig. 15.2."))
    b.append(fig(2, F.fig_f1502()))
    b.append(p("For polarographic electrodes, the reactions are as follows."))
    b.append(p("Reaction at cathode:"))
    b.append(eq(R1))
    b.append(eq(R2))
    b.append(p("Reaction at anode:"))
    b.append(eq(R3))
    b.append(p("Overall reaction:"))
    b.append(eq(R4))
    b.append(p("The reaction produces alkalinity in the medium and a small amount of "
               "hydrogen peroxide is also produced."))

    b.append(h4("15.4 Principle of Operation of Galvanic Electrode",
                "15.4 Principle of Operation of Galvanic Electrode"))
    b.append(p("The galvanic electrode is shown in Fig. 15.3. It is different from "
               "the polarographic type in that it does not require external voltage "
               "source for the reduction of oxygen at the cathode. When a basic metal "
               "such as zinc, lead, or cadmium is used as the anode and a noble metal "
               "such as silver or gold is used as the cathode, the voltage generated "
               "by the electrode pair is sufficient for the reduction of oxygen at "
               "the cathode surface."))
    b.append(fig(3, F.fig_f1503()))
    b.append(p("The electrode reactions of the silver–lead galvanic probe are as follows:"))
    b.append(p("Reaction at cathode:"))
    b.append(eq(R5))
    b.append(p("Reaction at anode:"))
    b.append(eq(R6))
    b.append(p("Overall reaction:"))
    b.append(eq(R7))
    return "".join(b)
