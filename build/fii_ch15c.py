# -*- coding: utf-8 -*-
"""FII Unit 15C - sections 15.7.3-15.13.3 and calibration expressions."""
from fii_common import h4, p, eq, fig, ul, ol

import fiifig15 as F

C1 = "pO₂ = [pB − p(H₂O)] × 0.2095"
C2 = "a = (V<sub>g</sub>/V<sub>s</sub>)(273.15/T)"
C3 = "C = p₀/H"
C4 = "H = 22,414(760)/(1000a)"


def body_vi():
    b = []
    b.append(h4("15.7.3 Điện cực Mackereth", "15.7.3 Mackereth Electrode"))
    b.append(p("Người ta nhận thấy cả điện cực Clark và Mancy đều không ổn định dài "
               "hạn, hơn nữa dòng đầu ra thấp (μA). Đầu dò Mackereth khắc phục các "
               "vấn đề đó: dùng ống bạc thủng làm catôt và một khối chì xốp lớn làm "
               "anôt như Hình 15.8. Dòng đầu ra cao hơn nhiều so với các đầu dò khác "
               "nên không cần khuếch đại dòng. Độ lặp tốt trong nhiều tháng vận hành "
               "liên tục, nhưng hằng số thời gian lớn. Với màng Teflon 25 μm, đầu dò "
               "đạt 90% giá trị ổn định trong 1 phút. Nhờ ổn định dài hạn, đầu dò được "
               "dùng để giám sát oxy hòa tan trong nuôi cấy liên tục kéo dài nhiều "
               "tuần. Khi cắm thẳng đứng trong bình chứa có sục khí như bình cột bọt, "
               "đầu dò Mackereth cho đáp ứng không bị ảnh hưởng bởi bọt khí đi lên "
               "thẳng đứng, trong khi các đầu dò có catôt ở đầu bị nhiễu khi bọt chạm "
               "catôt. Vì diện tích catôt lớn, cần khuấy mạnh chất lỏng để đo tin cậy; "
               "đầu dò cũng tiêu thụ oxy nên có thể gây tải cho hệ thống, nhất là khi "
               "đo trong thể tích nhỏ. Đầu ra không tin cậy ở cuối một số quá trình "
               "lên men khi chất lỏng trở nên nhớt."))
    b.append(fig(8, F.fig_f1508()))

    b.append(h4("15.7.4 Điện cực Borkowski–Johnson",
                "15.7.4 Borkowski–Johnson Electrode"))
    b.append(p("Như Hình 15.9, catôt làm bằng dây xoắn bạc và dây chì dẹt tạo anôt. "
               "Dung dịch đệm acetate có pH thấp được dùng làm chất điện giải để ngăn "
               "nhiễu bởi CO₂ hòa tan. Đầu dò chịu được hấp tiệt trùng lặp lại, vận "
               "hành nhiều tháng và có đáp ứng tuyến tính. Với màng Teflon 50 μm, đạt "
               "90% giá trị ổn định trong 1 phút. Cũng như điện cực Mackereth, cần "
               "khuấy mạnh để đo tin cậy và đầu dò không phù hợp chất lỏng nhớt trừ khi "
               "dùng màng dày hơn."))
    b.append(fig(9, F.fig_f1509()))

    b.append(h4("15.7.5 Vi điện cực oxy", "15.7.5 Oxygen Microelectrodes"))
    b.append(p("Vi điện cực phù hợp khi hệ thống cần độ phân giải cao và thời gian "
               "đáp ứng nhanh. Nếu đường kính catôt nhỏ hơn 1 μm, ngay cả catôt kim loại "
               "trần [Hình 15.10(a)] cũng không nhạy với dòng chất lỏng và đo áp suất "
               "riêng oxy tại chỗ. Hiệu năng được cải thiện bằng cách phủ màng lên "
               "catôt [Hình 15.10(b)] hoặc kéo dài lớp cách điện [Hình 15.10(c)] để "
               "gradient khuếch tán nằm bên trong chỗ lõm. Dây platinum dày trước hết "
               "được ăn mòn trong dung dịch điện giải thành đầu nhọn đường kính 0.2–1 "
               "μm, rồi phủ một lớp thủy tinh mỏng; màng được tạo bằng nhúng polystyrene. "
               "Dù phù hợp cho một số phép đo, vi đầu dò dễ gãy, độ lặp kém và tuổi thọ "
               "ngắn."))
    b.append(fig(10, F.fig_f1510()))

    b.append(h4("15.8 Kim loại điện cực", "15.8 Electrode Metals"))
    b.append(p("Với đầu dò phân cực, platinum, vàng, bạc hoặc rhodium đã được dùng làm "
               "catôt và Ag, Ag/AgCl, Ag/Ag₂O hoặc calomel làm điện cực tham chiếu. "
               "Vàng thường được ưu tiên hơn platinum vì ít bị ngộ độc bởi khí độc như "
               "hydrogen peroxide; tuy nhiên vàng không phù hợp cho đầu dò hấp tiệt "
               "trùng bằng hơi nước và vi điện cực vì vàng và thủy tinh không hàn nóng "
               "chảy với nhau. Điện cực mạ vàng đã được dùng để khắc phục vấn đề "
               "này trong vi điện cực. Điện cực tham chiếu phải giữ thế ổn định và có "
               "diện tích bề mặt lớn để tránh phân cực; Ag/AgCl thường được dùng. Sự "
               "lắng ion bạc trên platinum, ô hóa bề mặt xúc tác hoặc lắng quá nhiều "
               "AgCl trên điện cực tham chiếu làm thay đổi hiệu chuẩn hoặc gây bất "
               "định trong phép đo. Nên làm sạch bề mặt catôt bằng bột mài mềm và da "
               "Ẩm hoặc kem đánh răng; có thể loại bỏ AgCl dư bằng rửa với 15% NH₄OH."))
    b.append(p("Với đầu dò galvanic, bạc làm catôt và chì làm anôt là phổ biến nhất, "
               "nhưng cũng dùng các cặp bạc–nhôm, platinum–nhôm, platinum–chì, vàng–kẽm "
               "và vàng–chì. Dù đầu dò galvanic ít nhiễm bẩn hơn và chịu hấp tiệt "
               "trùng, tuổi thọ bị giới hạn bởi diện tích anôt do ô hóa chậm. Tuổi thọ "
               "tăng khi rút ít dòng hơn, nghĩa là đầu dò bền hơn khi giám sát nồng độ "
               "oxy thấp thay vì cao."))

    b.append(h4("15.9 Chất điện giải trong đầu dò DO₂",
                "15.9 Electrolytes in DO2 Probe"))
    b.append(p("Vì phản ứng điện cực xảy ra trong dung dịch điện giải, thành phần, pH "
               "và thể tích của chất điện giải liên quan trực tiếp đến hiệu chuẩn. Với "
               "đầu dò phân cực, chất điện giải tham gia phản ứng hóa học nên cần nạp "
               "lại định kì. Nói chung pH của chất điện giải không ảnh hưởng đến khử oxy "
               "trên bề mặt kim loại sạch, nhưng ảnh hưởng đến kết quả nếu catôt bị ô "
               "hóa. Cần phối hợp đúng điện cực và chất điện giải để không có vấn đề "
               "hòa tan. Điện áp phân cực thay đổi khi nồng độ điện giải đổi do bay hơi "
               "hoặc nước khuếch tán qua màng. Có thể khắc phục mất dung môi bằng bể "
               "chứa điện giải lớn hoặc dùng điện giải dạng gel, sữa; khi đó dòng dư "
               "cũng nhỏ hơn vì độ thấm oxy thấp hơn trong môi trường nhớt hơn."))
    b.append(p("Như đã nói ở mục 15.3, potassium chloride là chất điện giải thường dùng "
               "nhất, cho hiệu chuẩn ổn định trong 72 giờ. Với đầu dò galvanic, KOH "
               "được ưu tiên hơn KCl vì KCl cho dòng dư cao và không giữ bề mặt anôt "
               "sạch."))

    b.append(h4("15.10 Màng", "15.10 Membrane"))
    b.append(p("Màng lý tưởng cho đầu dò DO₂ cần có độ thấm oxy tương đối thấp và độ "
               "khuếch tán oxy cao. Độ thấm thấp bảo đảm màng kiểm soát khuếch tán oxy, "
               "còn độ khuếch tán cao giảm hằng số thời gian. Màng phải bền cơ học và "
               "trơ hóa học. Vì dòng đầu ra liên quan trực tiếp đến chiều dày và độ "
               "thấm oxy, độ nhạy đầu dò chịu ảnh hưởng trực tiếp khi tính chất màng "
               "thay đổi. Các yếu tố quan trọng khác là độ thấm CO₂ và độ thấm nước. "
               "Độ thấm nước thấp ngăn mất nước khỏi dung dịch điện giải, vốn làm tăng "
               "nồng độ điện giải và đổi đường hiệu chuẩn. Độ thấm CO₂ thấp cũng đáng "
               "mong muốn cho đầu dò dùng trong nuôi cấy hiếu khí và trong máu."))
    b.append(p("Teflon, polyethylene và polypropylene là vật liệu màng phổ biến nhất, "
               "nhưng silicon, polystyrene và mylar cũng được dùng. Polypropylene hơn "
               "Teflon ở nhiều mặt: độ thấm oxy thấp hơn, độ thấm CO₂ thấp hơn và độ "
               "khuếch tán oxy cao hơn. Tuy nhiên Teflon thích hợp hơn polystyrene và "
               "polyethylene cho đầu dò hấp tiệt trùng nhờ chịu nhiệt tốt và độ thấm "
               "nước thấp. Polystyrene được dùng cho vi đầu dò vì bám tốt trên lớp "
               "cách điện thủy tinh và có độ thấm oxy tương đối thấp."))

    b.append(h4("15.11 Mạch điều kiện tín hiệu", "15.11 Signal Conditioning Circuits"))
    b.append(p("Trừ một số ít, hầu hết đầu dò DO₂ cần khuếch đại dòng. Mạch dùng op-amp "
               "được dùng cho mục đích này. Như đã nêu ở mục 15.3, đầu dò phân cực cần "
               "áp bên ngoài điện áp 0.6–0.8 V tùy loại điện cực. Với đầu dò galvanic, "
               "thường nối một điện trở nối tiếp với đầu dò và theo dõi sụt áp trên điện "
               "trở bằng voltmeter hoặc potentiometer."))

    b.append(h4("15.12 Các cân nhắc thiết kế chung",
                "15.12 General Design Considerations"))
    b.append(p("Một cân nhắc quan trọng trong thiết kế đầu dò DO₂ là giảm thiểu dòng dư, "
               "định nghĩa là dòng đầu ra khi nồng độ oxy bằng không; còn gọi là dòng zero "
               "hoặc offset. Có bốn nguồn chính gây dòng offset:"))
    b.append(ol([
        "Tạp chất điện hóa hoạt tính trong chất điện giải.",
        "Rò rỉ điện.",
        "Điện áp phân cực không đúng.",
        "Khuếch tán ngược của oxy.",
    ]))
    b.append(p("Ảnh hưởng của tạp chất bị khử hoặc ô hóa thường tồn tại ngắn vì bị catôt "
               "dọn sạch ở giai đoạn đầu phép đo. Rò điện giữa anôt và catôt qua vật liệu "
               "cách điện thường không đáng kể với catôt lớn nhưng thành vấn đề với vi "
               "điện cực. Ví dụ để có dòng offset 1 × 10⁻¹¹ A, điện trở cách điện phải "
               "lớn hơn 7 × 10¹⁰ Ω; vì vậy thủy tinh được dùng làm vật liệu cách điện "
               "cho vi điện cực. Cần cẩn trọng khi chọn nhựa epoxy vì nó hấp nước và "
               "tăng dòng offset bằng cách tạo đường dẫn điện giữa anôt và catôt."))

    b.append(h4("15.13 Hiệu chuẩn cảm biến DO₂", "15.13 Calibration of DO2 Sensors"))
    b.append(p("Đầu dò hoặc cảm biến DO₂ có thể hiệu chuẩn theo ba cách: phần trăm bão "
               "hòa, áp suất riêng của oxy và nồng độ thực tế. Trong mọi cách hiệu "
               "chuẩn cần kiểm soát nhiệt độ tốt (±0.1°C) của môi trường thử vì độ nhạy "
               "đầu dò thay đổi đáng kể theo nhiệt độ."))

    b.append(h4("15.13.1 Hiệu chuẩn theo phần trăm bão hòa",
                "15.13.1 Calibration Based on % Saturation"))
    b.append(p("Hiệu chuẩn pha khí nhanh và dễ. Dòng đầu ra từ đầu dò được hiệu chuẩn "
               "0% bão hòa trong nitrogen và đặt 100% trong không khí hoặc oxy. Cách "
               "này đơn giản nhưng không rất chính xác. Có thể loại oxy bằng phản ứng "
               "với nitrogen hoặc thêm 2% sodium sulfite hoặc sodium dithionite vào "
               "100% thể tích chất lỏng; các chất này phản ứng với oxy hòa tan tạo "
               "điều kiện kị khí."))

    b.append(h4("15.13.2 Hiệu chuẩn theo áp suất riêng",
                "15.13.2 Calibration Based on Partial Pressure"))
    b.append(p("Đầu dò DO₂ được biết là đo áp suất riêng của oxy hòa tan chứ không phải "
               "nồng độ thực tế. Kết quả đọc theo phần trăm bão hòa có thể hiệu chuẩn "
               "trực tiếp sang áp suất riêng khi biết áp suất khí quyển. Khi nước được "
               "cân bằng với không khí ở nhiệt độ T, áp suất riêng của oxy pO₂ là"))
    b.append(eq(C1))
    b.append(p("trong đó pB là áp suất khí quyển đã hiệu chỉnh theo nhiệt độ; p(H₂O) là "
               "áp suất hơi nước ở nhiệt độ đã cho; 0.2095 là phần oxy trong không khí "
               "khí quyển."))

    b.append(h4("15.13.3 Hiệu chuẩn theo nồng độ",
                "15.13.3 Calibration Based on Concentration"))
    b.append(p("Nếu đầu ra của đầu dò là áp suất riêng, có thể đổi sang nồng độ khi biết "
               "độ hòa tan của oxy trong chất lỏng. Độ hòa tan thường biểu diễn bằng hệ "
               "số Bunsen ‘a’, định nghĩa là số ml O₂ được hấp thụ bởi 1 ml dung môi ở "
               "0°C và áp suất O₂ 1 atm. Về mặt toán học,"))
    b.append(eq(C2))
    b.append(p("trong đó V<sub>g</sub>, V<sub>s</sub> và T lần lượt là thể tích khí bị "
               "hấp thụ, thể tích dung môi hấp thụ và nhiệt độ tuyệt đối."))
    b.append(p("Với khí ít hòa tan như oxy, có thể đổi áp suất sang nồng độ bằng định "
               "luật Henry:"))
    b.append(eq(C3))
    b.append(p("trong đó H là hằng số định luật Henry. Việc đổi ‘a’ sang H là"))
    b.append(eq(C4))
    b.append(p("Nhìn chung hiệu chuẩn đầu dò thay đổi khi dùng lên men kéo dài, chủ yếu "
               "do trễ zero của cảm biến. Độ nhạy cũng giảm sau sử dụng liên tục lâu, "
               "và hiệu chuẩn trở nên phi tuyến khi đặt trong chất lỏng có nồng độ oxy "
               "hòa tan cao. Với hầu hết quy trình, đo cách nhau 10 phút là đủ ngay cả "
               "khi có điều khiển vòng kín. Vệ sinh định kì đầu dò ngay trong đo liên "
               "tục có thể khắc phục các vấn đề này."))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("15.7.3 Mackereth Electrode", "15.7.3 Mackereth Electrode"))
    b.append(p("It was noted that both the Clark electrode and the Mancy electrode do "
               "not have long-term stability. Moreover, the current output is low (μA). "
               "Mackereth probe eliminated all these problems. Here a perforated silver "
               "tubing was used as the cathode and a massive shot of porous lead was "
               "used as the anode (Fig. 15.8). The current output was much higher than "
               "that of other probes so that current amplification is not necessary in "
               "this probe. The repeatability is good over many months of continuous "
               "operation. However, the time constant is large. With a 25 μm Teflon "
               "membrane, this probe gave a 90% of its steady-state value in 1 min. "
               "Because of its long-term stability, this probe has been used for "
               "monitoring the dissolved oxygen concentration in continuous cultivation "
               "which lasts several weeks. When vertically inserted in an air-sparged "
               "cylindrical vessel like bubble column reactor, the Mackereth probe "
               "exhibited a response free from any effects of air bubbles coming up "
               "vertically, whereas other probes with cathodes at the tip showed "
               "interference due to bubbles touching the cathode. Since the cathode "
               "area is relatively large, a vigorous agitation of the liquid is "
               "required for a reliable measurement. Moreover, the probe will load the "
               "system specially when measurement is required in small medium since "
               "some amount of oxygen will be consumed by the probe. The measured "
               "output is not reliable at the end of the some fermentation process "
               "when liquid becomes viscous."))
    b.append(fig(8, F.fig_f1508()))

    b.append(h4("15.7.4 Borkowski–Johnson Electrode",
                "15.7.4 Borkowski–Johnson Electrode"))
    b.append(p("As shown in Fig. 15.9 the cathode is made from a silver spiral and a "
               "flattened lead wire forms the anode. A low pH acetate buffer is used as "
               "the electrolyte to prevent interference by dissolved CO₂. The probe "
               "can withstand repeated steam sterilisations, is capable of operating "
               "for several months, and has a linear response. With a 50 μm Teflon "
               "membrane, 90% of steady-state value is reached in 1 min. As it happens "
               "in Mackereth electrode, a vigorous agitation of the liquid is required "
               "for a reliable measurement. The probe is not suitable for viscous "
               "liquids unless a thicker membrane is used."))
    b.append(fig(9, F.fig_f1509()))

    b.append(h4("15.7.5 Oxygen Microelectrodes", "15.7.5 Oxygen Microelectrodes"))
    b.append(p("The microelectrodes are suitable for measurement when the system needs "
               "high resolution and a fast response time. If the cathode diameter "
               "becomes less than 1 μm, even a bare metal cathode [Fig. 15.10(a)] "
               "becomes insensitive to liquid flow and measures local oxygen tension. "
               "The probe performance is improved by covering the cathode with a "
               "membrane [Fig. 15.10(b)] or by extending the insulation [Fig. 15.10(c)] "
               "such that the diffusion gradient remains inside the recess. A thick "
               "platinum wire is first etched in an electrolyte solution to a fine "
               "point of 0.2–1 μm diameter and then insulated with a thin layer of "
               "glass. The membrane is applied by a dip coating of polystyrene. "
               "Although the microprobe is suitable for some measurement, several "
               "problems exist with these microprobes. It is fragile, has poor "
               "repeatability, and the useful probe life is short."))
    b.append(fig(10, F.fig_f1510()))

    b.append(h4("15.8 Electrode Metals", "15.8 Electrode Metals"))
    b.append(p("For polarographic probes, platinum, gold, silver, or rhodium have been "
               "used as cathode and Ag, Ag/AgCl, Ag/Ag₂O, or calomel as the reference "
               "electrode. Gold is generally preferred to platinum as the cathode "
               "material because it is less susceptible to poisoning by noxious gas, "
               "such as hydrogen peroxide. However, gold is not suitable for "
               "applications in steam-sterilisable probes and in microelectrodes since "
               "gold and glass cannot be fused together. Gold-plated electrode has "
               "been used in making microelectrodes to prevent this problem. The "
               "reference electrode has to maintain a stable reference voltage for a "
               "good performance of the polarographic probe. Also, it has to have a "
               "large surface area to avoid polarisation. Ag/AgCl is normally used as "
               "the reference electrode. The deposition of silver ions on platinum, "
               "the oxidation of the catalytic surface, or an excessive deposition of "
               "AgCl on the reference electrode will cause the change of calibration or "
               "uncertainty in the measurement. The cathode surface should be cleaned "
               "with soft scouring powders and wet leather or by tooth paste. "
               "Excessive AgCl deposits can be removed by washing with 15% NH₄OH."))
    b.append(p("For galvanic probes, silver as the cathode and lead as the anode are "
               "most common but silver–aluminium, platinum–aluminium, platinum–lead, "
               "gold–zinc, and gold–lead pairs have also been used. Although the "
               "galvanic probes suffer less from contamination and survive autoclaving, "
               "the probe life is limited by the available surface area of the anode "
               "due to slow oxidation of anode surface. The probe life will increase "
               "if less current is drawn from it. In other words, the probe life will "
               "increase when it is used for monitoring low, rather than high oxygen "
               "concentration."))

    b.append(h4("15.9 Electrolytes in DO2 Probe", "15.9 Electrolytes in DO2 Probe"))
    b.append(p("Since the electrode reaction occurs in the electrolyte solution, the "
               "composition, pH, and volume of the electrolyte are directly related "
               "with calibration. For polarographic probes, the electrolyte is involved "
               "in the chemical reaction, so a refill of electrolyte is necessary in "
               "regular intervals. In general, pH of the electrolyte does not affect "
               "oxygen reduction on a clean metal surface. However, it influences the "
               "reading if the metal cathode is oxidised. The choice of electrode and "
               "electrolyte should properly match so that there is no solubility "
               "problem between the two. Polarisation voltage will change when the "
               "concentration of the electrolyte changes due to evaporation or "
               "diffusion of water through the membrane. The loss of solvent through "
               "the membrane can be solved by having a large electrolyte reservoir, "
               "which can effectively supply solvent to the electrolyte film where the "
               "solvent loss occurs. Another method is to have the electrolyte in the "
               "form of gel or paste. An added advantage is that the residual current "
               "becomes smaller because the oxygen permeability is normally lower in "
               "more viscous media."))
    b.append(p("As was mentioned in Section 15.3, potassium chloride is the most "
               "commonly used electrolyte which gives a constant calibration over 72 "
               "hours. For galvanic probes, KOH is preferred over KCl, because KCl "
               "gives high residual current and it does not maintain a clean anode "
               "surface."))

    b.append(h4("15.10 Membrane", "15.10 Membrane"))
    b.append(p("Ideal characteristics of a membrane for use in DO<sub>2</sub> probes are "
               "that the membrane must have relatively low oxygen permeability and "
               "high oxygen diffusivity. The permeability has to be low to ensure "
               "membrane control of oxygen diffusion, whereas a high diffusivity "
               "reduces the time constant of the probe. The membrane should be "
               "mechanically strong and chemically inert. Since the current output is "
               "directly related to the thickness and the oxygen permeability of the "
               "membrane, the probe sensitivity is directly affected by change in "
               "membrane properties. Other important factors are CO₂ permeability and "
               "water permeability. The water permeability of the membrane has to be "
               "low to prevent loss of water from the electrolyte solution, which "
               "causes an increase in electrolyte concentration and change of "
               "calibration curve. Low CO₂ permeability of the membrane is also "
               "desirable for probes to be used in aerobic cultures and in blood."))
    b.append(p("Teflon, polyethylene, and polypropylene have been most popular as the "
               "membrane material but silicon, polystyrene, and mylar have also been "
               "used. Polypropylene is better than Teflon in many aspects. It has a "
               "lower oxygen permeability; a lower CO₂ permeability; and yet a higher "
               "oxygen diffusivity. However, Teflon is more suitable than polystyrene "
               "and polyethylene for making steam-sterilisable probes due to its higher "
               "heat resistance. Moreover, Teflon has low water permeability too. "
               "Polystyrene is used in producing microprobes because it sticks well on "
               "the glass insulation and has a relatively low oxygen permeability."))

    b.append(h4("15.11 Signal Conditioning Circuits",
                "15.11 Signal Conditioning Circuits"))
    b.append(p("Except a few, most of the DO<sub>2</sub> probes need current "
               "amplification. Operational-amplifier-based circuits are used for this "
               "purpose. As it was mentioned in Section 15.3 a bias voltage of 0.6–0.8 "
               "V (depending on the type of electrode) has to be externally applied "
               "for polarographic probes. For galvanic probes, typically a resistor is "
               "connected in series with the probe and the voltage drop across the "
               "resistor is monitored with a voltmeter or a potentiometer."))

    b.append(h4("15.12 General Design Considerations",
                "15.12 General Design Considerations"))
    b.append(p("One of the important considerations in DO<sub>2</sub> probe design is "
               "to minimise the residual current, which is defined as the current "
               "output of the probe at zero oxygen concentration level. It is called "
               "zero or offset current. There are four major sources which contribute "
               "to this offset current and they are:"))
    b.append(ol([
        "Electrochemically active impurities in the electrolyte.",
        "Electrical leakage.",
        "Incorrect polarising voltage.",
        "Back diffusion of oxygen.",
    ]))
    b.append(p("The effect of reducible or oxidisable impurities in the electrolyte is "
               "normally of short life because they are scavenged by the cathode at "
               "the early stage of measurement. Electrical leakage between the anode "
               "and the cathode through the insulating material is not normally "
               "significant for large cathode but becomes a problem in microelectrodes. "
               "For example, to have an offset current of 1 × 10⁻¹¹ A, the insulation "
               "resistance must be more than 7 × 10¹⁰ Ω. For this reason glass is used "
               "as the insulating material for microelectrodes. One should be careful "
               "while making choice of epoxy resin which may absorb water and increase "
               "offset current by forming an electrical path between anode and cathode."))

    b.append(h4("15.13 Calibration of DO2 Sensors", "15.13 Calibration of DO2 Sensors"))
    b.append(p("DO<sub>2</sub> probes/sensors can be calibrated in three ways: "
               "Percentage saturation, partial pressure of oxygen, and actual "
               "concentration. In all calibrations, good temperature control (±0.1°C) "
               "of the test medium is required because the probe sensitivity changes "
               "substantially with temperature."))

    b.append(h4("15.13.1 Calibration Based on % Saturation",
                "15.13.1 Calibration Based on % Saturation"))
    b.append(p("Gas-phase calibration is fast and easy. The output current from the "
               "probe is calibrated to 0% saturation in nitrogen while that in air or "
               "oxygen is set at 100%. This method is simple but it is not very "
               "accurate. Oxygen content can be made zero either by reacting with "
               "nitrogen or adding 2% of sodium sulfite or sodium dithionite to 100% "
               "of liquid in volume. These react with dissolved oxygen to make the "
               "anaerobic conditions."))

    b.append(h4("15.13.2 Calibration Based on Partial Pressure",
                "15.13.2 Calibration Based on Partial Pressure"))
    b.append(p("DO<sub>2</sub> probes are known to measure the partial pressure of "
               "dissolved oxygen but not the actual concentration. The reading based "
               "on percentage saturation can be directly calibrated in partial "
               "pressures when the barometric pressure is known. When water is "
               "equilibrated with air at temperature T, the partial pressure of "
               "oxygen, pO₂, is expressed as follows:"))
    b.append(eq(C1))
    b.append(p("where pB is the temperature-corrected barometric pressure; p(H₂O) is "
               "the vapour pressure of water at a given temperature; 0.2095 is the "
               "fraction of oxygen in atmospheric air."))

    b.append(h4("15.13.3 Calibration Based on Concentration",
                "15.13.3 Calibration Based on Concentration"))
    b.append(p("If the probe output comes in partial pressure, it can be converted to "
               "concentrations if the solubility of oxygen in the liquid is known. The "
               "solubility is often expressed as the Bunsen coefficient, ‘a’, which is "
               "defined as ml O₂ absorbed by 1 ml of solvent at 0°C and 1 atm pressure "
               "of O₂. Mathematically,"))
    b.append(eq(C2))
    b.append(p("where V<sub>g</sub>, V<sub>s</sub>, and T are volume of gas absorbed, "
               "volume of the absorbing solvent, and absolute temperature, respectively."))
    b.append(p("For a sparingly soluble gas such as oxygen, pressures can be converted "
               "to concentrations by using Henry’s law:"))
    b.append(eq(C3))
    b.append(p("where H is the Henry’s law constant. The conversion of ‘a’ to H is as follows:"))
    b.append(eq(C4))
    b.append(p("In general, probe calibration changes when it is used for fermentation "
               "of long duration. This is caused basically due to zero drift of the "
               "sensor. Sensitivity also decreases after a long continuous use. "
               "Moreover, calibration becomes non-linear when it is placed in liquid "
               "having high dissolved oxygen concentration. For most of the process, "
               "the measurement at an interval of 10 min is sufficient even with "
               "closed-loop control. A routine cleaning of the probe even during the "
               "continuous measurement can eradicate all these problem."))
    return "".join(b)
