# -*- coding: utf-8 -*-
"""FII Unit 15B - sections 15.5-15.7.2, equations 15.1-15.20."""
from fii_common import h4, p, eq, fig, ol

import fiifig15 as F

E1 = "∂p/∂t = D<sub>m</sub> ∂²p/∂x²"
E2 = "p = 0 at t = 0"
E3 = "p = 0 at x = 0"
E4 = "p = p₀ at x = T<sub>m</sub>"
E5 = ("p/p₀ = x/T<sub>m</sub> + ∑<sub>n=1</sub><sup>∞</sup> "
      "2(−1)<sup>n</sup> sin(nπx/T<sub>m</sub>) "
      "exp(−n²π²D<sub>m</sub>t/T<sub>m</sub><sup>2</sup>)/(nπ)")
E6 = "I = NFAP<sub>m</sub> (∂p/∂x)<sub>x=0</sub>"
E7 = "P<sub>m</sub> = D<sub>m</sub>S<sub>m</sub>"
E8 = ("I<sub>t</sub> = NFA(P<sub>m</sub>/T<sub>m</sub>)p₀ "
      "[1 + 2∑<sub>n=1</sub><sup>∞</sup> "
      "(−1)<sup>n</sup> exp(−n²π²D<sub>m</sub>t/T<sub>m</sub><sup>2</sup>)]")
E9 = "p/p₀ = x/T<sub>m</sub>"
E10 = "I<sub>S</sub> = NFA(P<sub>m</sub>/T<sub>m</sub>)p₀"
E11 = "k = π²D<sub>m</sub>/T<sub>m</sub><sup>2</sup>"
E12 = ("J = K₀p₀ = k<sub>LM</sub>(p₀ − p<sub>m</sub>) = "
       "k<sub>m</sub>(P<sub>m</sub> − P<sub>e</sub>) = k<sub>e</sub>P<sub>e</sub>")
E13 = "1/K₀ = 1/k<sub>LM</sub> + 1/k<sub>m</sub> + 1/k<sub>e</sub>"
E14 = "1/K₀ = T<sub>L</sub>/P<sub>L</sub> + T<sub>m</sub>/P<sub>m</sub> + T<sub>e</sub>/P<sub>e</sub>"
E15 = "T<sub>m</sub>/P<sub>m</sub> ≫ T<sub>L</sub>/P<sub>L</sub> + T<sub>e</sub>/P<sub>e</sub>"
E16 = "T<sub>m</sub>/P<sub>m</sub> + T<sub>e</sub>/P<sub>e</sub> ≫ T<sub>L</sub>/P<sub>L</sub>"
E17 = "I<sub>s</sub> = NFA(P̄<sub>m</sub>/T̄)p₀"
E18 = ("T̄ = T<sub>m</sub> + (P<sub>m</sub>/P<sub>L</sub>)T<sub>L</sub> + "
       "(P<sub>m</sub>/P<sub>e</sub>)T<sub>e</sub>")
E19 = "k = π²D<sub>m</sub>/T̄<sub>t</sub><sup>2</sup>"
E20 = ("T̄<sub>t</sub> = T<sub>m</sub> + √(D<sub>m</sub>/D<sub>L</sub>)T<sub>L</sub> + "
       "√(D<sub>m</sub>/D<sub>e</sub>)T<sub>e</sub>")


def body_vi():
    b = []
    b.append(h4("15.5 Hạn chế của mô hình điện cực một lớp",
                "15.5 Limitations of Single-Layer Electrode Model"))
    b.append(p("Người ta nhận thấy oxy được khử qua phản ứng bốn electron. Khác với đầu "
               "dò phân cực, chất điện giải không tham gia phản ứng nhưng anôt bị ô "
               "hóa dần, nên tuổi thọ của đầu dò phụ thuộc vào diện tích bề mặt phơi "
               "của anôt. Dù điện áp phân cực được tạo bên trong (galvanic) hay áp từ "
               "ngoài (phân cực), nguyên lí hoạt động của điện cực vẫn như nhau. Một số "
               "khí bị khử khi có điện áp 0.6 đến 1.0 V trong môi trường thử, ví dụ "
               "halogen (Cl₂, Br₂, I₂) và oxide của nitrogen, sẽ gây đầu ra sai."))
    b.append(p("Nguyên lí đo cơ bản của đầu dò DO<sub>2</sub> phủ màng có thể giải thích "
               "như sau. Nếu khuếch tán oxy được kiểm soát bởi màng phủ catôt, dòng đầu "
               "ra tỉ lệ với hoạt độ hoặc áp suất riêng của oxy trong chất lỏng. Để phân "
               "tích toán học về phân bố áp suất và dòng đầu ra, người ta giả thiết:"))
    b.append(ol([
        "Catôt được đánh bóng tốt và màng được phủ chặt sao cho lớp chất điện giải giữa "
        "màng và catôt rất mỏng hoặc gần như không đáng kể.",
        "Đầu dò được nhúng trong chất lỏng khuấy trộn tốt để áp suất riêng của oxy tại "
        "bề mặt màng bằng với chất lỏng khối.",
        "Hiện tại chỉ xét khuếch tán oxy theo một hướng, vuông góc với bề mặt catôt.",
    ]))
    b.append(p("Đây là mô hình ‘một lớp’, có thể hiệu chỉnh để gồm ảnh hưởng của các "
               "lớp khác như sẽ bàn sau. Khi áp suất riêng của oxy trong chất lỏng đổi "
               "từ không sang p₀ tại thời điểm ban đầu, theo định luật khuếch tán thứ "
               "hai của Fick, khuếch tán không ổn định trong màng là"))
    b.append(eq(E1, num="15.1"))
    b.append(fig(4, F.fig_f1504()))
    b.append(p("trong đó D<sub>m</sub> là độ khuếch tán oxy trong màng và x là khoảng "
               "cách từ bề mặt catôt. Điều kiện ban đầu và điều kiện biên là"))
    b.append(eq(E2, num="15.2"))
    b.append(eq(E3, num="15.3"))
    b.append(eq(E4, num="15.4"))
    b.append(p("trong đó T<sub>m</sub> là chiều dày màng. Điều kiện biên đầu tiên giả "
               "thiết phản ứng rất nhanh tại bề mặt catôt. Nghiệm của phương trình "
               "(15.1) dạng chuẩn hóa là"))
    b.append(eq(E5, num="15.5"))
    b.append(p("Dòng đầu ra của điện cực tỉ lệ với thông lượng oxy tại bề mặt catôt:"))
    b.append(eq(E6, num="15.6"))
    b.append(p("trong đó N là số electron cho mỗi mol oxy bị khử, F là hằng số Faraday; "
               "A là diện tích bề mặt catôt; P<sub>m</sub> là độ thấm oxy của màng. Độ "
               "thấm liên quan với độ khuếch tán theo"))
    b.append(eq(E7, num="15.7"))
    b.append(p("trong đó S<sub>m</sub> là độ hòa tan oxy của màng. Từ (15.5) và (15.6), "
               "dòng đầu ra theo thời gian là"))
    b.append(eq(E8, num="15.8"))
    b.append(p("Áp suất riêng chuẩn hóa và dòng ở trạng thái ổn định suy ra từ (15.5) "
               "và (15.8):"))
    b.append(eq(E9, num="15.9"))
    b.append(p("và"))
    b.append(eq(E10, num="15.10"))
    b.append(p("Như vậy áp suất trong màng phân bố tuyến tính và dòng tỉ lệ với áp suất "
               "riêng của oxy trong chất lỏng khối. Phép đo DO<sub>2</sub> dựa trên "
               "(15.10). Từ (15.8), đáp ứng của đầu dò phụ thuộc hằng số đầu dò k:"))
    b.append(eq(E11, num="15.11"))
    b.append(p("Hằng số đầu dò lớn khi màng mỏng hoặc có độ khuếch tán oxy cao, khi đó "
               "hằng số thời gian nhỏ và đáp ứng nhanh. Tuy nhiên giả thiết khuếch tán "
               "do màng kiểm soát không còn đúng trong trường hợp đó, nên cần thỏa hiệp "
               "để có hiệu năng tối ưu."))
    b.append(p("Phân tích trở nên quá đơn giản với hai giả thiết đặt ở đầu mục 15.4. "
               "Thực tế có độ dày hữu hạn của lớp chất điện giải giữa catôt và màng do "
               "độ nhám bề mặt catôt, và một màng chất lỏng đứng yên tồn tại bên ngoài "
               "màng ngay cả khi chất lỏng chảy nhanh. Mô hình thực tế hơn trong Hình "
               "15.5 xét cả ba lớp: chất điện giải, màng và màng chất lỏng."))
    b.append(fig(5, F.fig_f1505()))
    b.append(p("Ở trạng thái ổn định, thông lượng oxy J qua mỗi lớp bằng nhau:"))
    b.append(eq(E12, num="15.12"))
    b.append(p("trong đó K₀ là hệ số truyền khối tổng và các k nhỏ là hệ số truyền khối "
               "riêng của màng chất lỏng (k<sub>LM</sub>), màng (k<sub>m</sub>) và chất "
               "điện giải (k<sub>e</sub>). Tổng trở truyền khối 1/K₀ là tổng các trở "
               "thành phần:"))
    b.append(eq(E13, num="15.13"))
    b.append(p("Viết lại theo độ thấm và chiều dày của từng lớp:"))
    b.append(eq(E14, num="15.14"))
    b.append(p("trong đó T<sub>L</sub>, T<sub>e</sub>, P<sub>L</sub> và P<sub>e</sub> lần "
               "lượt là chiều dày màng chất lỏng, chiều dày chất điện giải, độ thấm oxy "
               "của màng chất lỏng và của lớp chất điện giải. Giả thiết màng chất lỏng "
               "hoàn toàn đứng yên là không đúng, nên dùng hệ số truyền khối đối lưu "
               "sẽ chính xác hơn. Điều kiện để khuếch tán do màng kiểm soát là"))
    b.append(eq(E15, num="15.15"))
    b.append(p("Điều này đòi hỏi màng tương đối dày với độ thấm oxy thấp, mâu thuẫn với "
               "yêu cầu hằng số thời gian nhỏ. Đối với kích thước catôt cho trước, trở "
               "của chất điện giải gần như cố định; mặt khác chất điện giải nằm trong "
               "màng nên không ảnh hưởng đến phép đo. Vì vậy điều kiện để đo chính xác "
               "oxy hòa tan trở thành"))
    b.append(eq(E16, num="15.16"))
    b.append(p("Khi xét các trở riêng lẻ, dòng ổn định là"))
    b.append(eq(E17, num="15.17"))
    b.append(p("trong đó T̄ được định nghĩa là"))
    b.append(eq(E18, num="15.18"))
    b.append(p("Trong trường hợp này hằng số đầu dò được chỉnh thành"))
    b.append(eq(E19, num="15.19"))
    b.append(p("với"))
    b.append(eq(E20, num="15.20"))
    b.append(p("Phương trình (15.17) và (15.19) cho thấy dòng ổn định giảm và thời gian "
               "đáp ứng tăng khi có trở truyền khối đáng kể trong màng chất lỏng quanh "
               "màng. Thường người ta vận hành đầu dò sao cho ảnh hưởng này không đáng "
               "kể, bằng màng có độ thấm oxy thấp và khuấy tốt chất lỏng quanh đầu dò."))

    b.append(h4("15.6 Thiết kế điện cực", "15.6 Design of Electrodes"))
    b.append(p("Đầu dò DO<sub>2</sub> phủ màng về cơ bản gồm catôt, anôt và chất điện "
               "giải. Khi thiết kế, người ta thường xét các yêu cầu:"))
    b.append(ol([
        "Không được có độ trễ của hệ thống đo.",
        "Dòng đầu ra đủ lớn và tuyến tính với nồng độ oxy hòa tan.",
        "Nếu đặt đầu dò trong chất lỏng chảy, đầu ra không bị ảnh hưởng bởi dòng chảy.",
        "Thiết bị phải đáp ứng nhanh, dù hầu hết cảm biến DO<sub>2</sub> vốn chậm.",
        "Phải có kĩ thuật bù nhiệt độ để phép đo không phụ thuộc nhiệt độ môi trường.",
        "Đầu dò phải chịu được áp suất cao và hấp tiệt trùng lặp lại để vô trùng cho "
        "phản ứng sinh học không nhiễm bẩn.",
    ]))
    b.append(p("Tuy nhiên không thể thiết kế cảm biến DO<sub>2</sub> đáp ứng tất cả yêu "
               "cầu trên; một số yêu cầu được ưu tiên hơn tùy theo phép đo cụ thể."))

    b.append(h4("15.7 Chi tiết một số cảm biến DO₂ thương mại",
                "15.7 Details of Some Commercially Available DO2 Sensors"))
    b.append(p("Một số đầu dò DO<sub>2</sub> thương mại sẽ được bàn ở đây, cùng chi tiết "
               "cấu tạo và các ưu, nhược điểm tương đối."))

    b.append(h4("15.7.1 Điện cực Clark", "15.7.1 Clark-Type Electrode"))
    b.append(p("Như Hình 15.6, đầu dò này có catôt dạng đĩa phẳng và điện cực tham chiếu "
               "Ag/AgCl nhúng trong chất điện giải. Dù kích thước catôt, vật liệu màng "
               "và chất điện giải rất khác nhau, thiết kế này phổ biến nhất trong đầu "
               "dò DO<sub>2</sub> thương mại dùng trong phòng thí nghiệm hoặc hiện "
               "trường. Tuy nhiên có thể đọc sai do lắng AgCl trên anôt, bạc lắng trên "
               "catôt, cạn Cl⁻ trong chất điện giải hoặc màng lỏng. Với màng Teflon "
               "25 μm, thời gian đáp ứng 95% thường là 15–20 giây, nhưng các điện cực "
               "này có hiện tượng trễ: đường hiệu chuẩn tăng và giảm nồng độ oxy không "
               "trùng nhau. Đáp ứng khi tăng oxy nhanh hơn khi giảm, do chất điện giải "
               "giữ oxy hòa tan và hydrogen peroxide tích lũy, phân hủy chậm gần catôt."))
    b.append(fig(6, F.fig_f1506()))

    b.append(h4("15.7.2 Điện cực Mancy", "15.7.2 Mancy Electrode"))
    b.append(p("Sơ đồ đầu dò galvanic do Mancy thiết kế ban đầu cho trong Hình 15.7. "
               "Điểm khác chính so với điện cực Clark là buồng chất điện giải được thay "
               "bằng một màng mỏng đặt giữa catôt và màng, giúp triệt tiêu hiện tượng "
               "trễ."))
    b.append(fig(7, F.fig_f1507()))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("15.5 Limitations of Single-Layer Electrode Model",
                "15.5 Limitations of Single-Layer Electrode Model"))
    b.append(p("It is observed that oxygen is reduced via four-electron reaction. "
               "Unlike the polarographic probe, the electrolyte is not involved in "
               "the reaction but the anode is gradually oxidised. Therefore, the life "
               "of the probe depends on the exposed surface area of the anode. Whether "
               "the polarisation voltage is applied internally (galvanic) or externally "
               "(polarographic), the operating principle of the electrode remains the "
               "same. There are some gases which reduce in the presence of 0.6 to 1.0 V "
               "in the test medium. Examples are halogens (Cl₂, Br₂, I₂) and oxides of "
               "nitrogen. It will lead to erroneous output in the measurement system."))
    b.append(p("The basic principle of measurement for the membrane-covered DO<sub>2</sub> "
               "probes can be explained as follows. If the oxygen diffusion is "
               "controlled by the membrane covering the cathode, the current output of "
               "the probe is proportional to the oxygen activity or the partial "
               "pressure in the liquid medium. The following assumptions are made to "
               "get the mathematical analysis of the pressure profile of oxygen in the "
               "liquid and the current output of dissolved oxygen sensor:"))
    b.append(ol([
        "The cathode is well polished and the membrane is tightly fit over the cathode "
        "surface so that the thickness of the electrolyte layer between the membrane "
        "and the cathode is very small or almost negligible.",
        "The probe is immersed in well-stirred and agitated liquid so that the partial "
        "pressure of oxygen at the membrane surface is same as that of the bulk liquid.",
        "At present we consider that the oxygen diffusion occurs only in one direction, "
        "perpendicular to the cathode surface.",
    ]))
    b.append(p("It is the ‘one-layer’ model but it can be modified to include the "
               "effects of other layers as will be discussed later. Now, at time zero, "
               "the partial pressure of oxygen in the liquid is changed from zero to "
               "p₀. According to Fick’s second law, the unsteady-state diffusion in "
               "the membrane is described as:"))
    b.append(eq(E1, num="15.1"))
    b.append(fig(4, F.fig_f1504()))
    b.append(p("where D<sub>m</sub> is the oxygen diffusivity in the membrane and x is "
               "the distance from the cathode surface. The initial and boundary "
               "conditions are:"))
    b.append(eq(E2, num="15.2"))
    b.append(eq(E3, num="15.3"))
    b.append(eq(E4, num="15.4"))
    b.append(p("where T<sub>m</sub> is the membrane thickness. The first boundary "
               "condition [Eq. (15.2)] assumes very fast reaction at the cathode "
               "surface. The solution of Eq. (15.1) in normalised form with the "
               "boundary condition in Eq. (15.2) is given by"))
    b.append(eq(E5, num="15.5"))
    b.append(p("The current output of the electrode is proportional to the oxygen flux "
               "at the cathode surface:"))
    b.append(eq(E6, num="15.6"))
    b.append(p("where N is the number of electrons per mole of oxygen reduced, F is "
               "Faraday’s constant; A is the surface area of the cathode; P<sub>m</sub> "
               "is the oxygen permeability of the membrane. The permeability, "
               "P<sub>m</sub>, is related to the diffusivity, D<sub>m</sub>, by the "
               "following expression:"))
    b.append(eq(E7, num="15.7"))
    b.append(p("where S<sub>m</sub> is the oxygen solubility of the membrane. From Eqs. "
               "(15.5) and (15.6), the current output (I<sub>t</sub>) of the electrode "
               "as a function of time will be expressed as follows:"))
    b.append(eq(E8, num="15.8"))
    b.append(p("The normalised partial pressure and the current under steady-state "
               "conditions can be obtained from Eqs. (15.5) and (15.8), respectively:"))
    b.append(eq(E9, num="15.9"))
    b.append(p("and"))
    b.append(eq(E10, num="15.10"))
    b.append(p("It is observed that the pressure in the membrane is linear and the "
               "current is proportional to the partial pressure of oxygen in the bulk "
               "liquid. DO<sub>2</sub> probe measurements are based on Eq. (15.10). "
               "From Eq. (15.8), the probe response depends on the probe constant, k, "
               "defined as follows:"))
    b.append(eq(E11, num="15.11"))
    b.append(p("Probe constant is large when membrane is thin and/or has high oxygen "
               "diffusivity (D<sub>m</sub>). This in turn implies that the time "
               "constant is small and as a consequence the probe response will be "
               "fast. However, the assumption of membrane-controlled diffusion will no "
               "more be valid with these conditions. Thus, a compromise has to be made "
               "for an optimum performance of the DO<sub>2</sub> probe."))
    b.append(p("The analysis becomes too simplified with assumptions 1 and 2 which "
               "were made in the beginning of Section 15.4. In reality, there exists a "
               "finite thickness of electrolyte layer between the cathode and the "
               "membrane because of the roughness of the cathode surface. Also, a "
               "stagnant film of liquid exists outside the membrane even at very high "
               "liquid velocity. A more practical model of the electrode is shown in "
               "Fig. 15.5. Here all three layers, namely, the electrolyte, the "
               "membrane, and the liquid film have been considered."))
    b.append(fig(5, F.fig_f1505()))
    b.append(p("At steady state, the oxygen flux, J, through each layer becomes equal. "
               "Therefore, we can write"))
    b.append(eq(E12, num="15.12"))
    b.append(p("where K₀ is the overall or total mass transfer coefficient and small "
               "k’s represent individual mass transfer co-efficient corresponding to "
               "the liquid film (k<sub>LM</sub>), the membrane (k<sub>m</sub>), and the "
               "electrolyte (k<sub>e</sub>), respectively. The overall mass transfer "
               "resistance, 1/K₀, is expressed as the sum of the individual "
               "resistances:"))
    b.append(eq(E13, num="15.13"))
    b.append(p("Equation (15.13) can be rewritten by using the oxygen permeability and "
               "the thickness of each layer as follows:"))
    b.append(eq(E14, num="15.14"))
    b.append(p("where T<sub>L</sub>, T<sub>e</sub>, P<sub>L</sub>, and P<sub>e</sub> are "
               "liquid film thickness, the electrolyte thickness, the oxygen "
               "permeability of the liquid film and that of the electrolyte layer, "
               "respectively. The assumption of completely stagnant liquid film is "
               "not correct. Therefore, it is more accurate to use the convective "
               "mass transfer coefficient. Hence, the condition for membrane-controlled "
               "diffusion becomes"))
    b.append(eq(E15, num="15.15"))
    b.append(p("This means that a relatively thick membrane with a low oxygen "
               "permeability is required, which contradicts the requirement for a "
               "lower time constant of the probe. For a given dimension of cathode, "
               "the resistance of the electrolyte is almost fixed. Also, since the "
               "electrolyte is contained inside the membrane, it does not affect the "
               "measurement. Therefore, the condition for accurate measurements of "
               "dissolved oxygen becomes"))
    b.append(eq(E16, num="15.16"))
    b.append(p("When the individual resistances are taken under consideration, the "
               "steady-state current output can be written as"))
    b.append(eq(E17, num="15.17"))
    b.append(p("where T̄ is defined as"))
    b.append(eq(E18, num="15.18"))
    b.append(p("In this case, the probe constant, k, is modified as follows:"))
    b.append(eq(E19, num="15.19"))
    b.append(p("where"))
    b.append(eq(E20, num="15.20"))
    b.append(p("Equations (15.17) and (15.19) show that the steady-state current "
               "decreases and the probe response time increases when there is a "
               "significant mass transfer resistance in the liquid film around the "
               "membrane. Usually, probes are operated such that the effect of liquid "
               "film resistance is negligible. It is achieved by using membranes of "
               "low oxygen permeability and by the well agitation of the liquid around "
               "the probe."))

    b.append(h4("15.6 Design of Electrodes", "15.6 Design of Electrodes"))
    b.append(p("The membrane-covered DO<sub>2</sub> probe basically consists of a "
               "cathode, an anode, and the electrolyte. In designing DO<sub>2</sub> "
               "probes, the following requirements are generally considered:"))
    b.append(ol([
        "There will be no drift of the measurement system.",
        "The current output of the probe should be sufficiently high and it is to be "
        "linear with dissolve oxygen concentration.",
        "If the probe is placed in flowing liquid, measured output should not be "
        "affected by flowing fluid.",
        "The instrument should have fast response, though most of the DO<sub>2</sub> "
        "sensor is sluggish in nature which is inherent to the system.",
        "The temperature compensation technique is to be incorporated in "
        "instrumentation to make the measurement independent of ambient temperature "
        "change.",
        "The probe must withstand high pressure and repeated autoclaving which is "
        "necessary to sterilise it for contamination-free bio-reaction.",
    ]))
    b.append(p("However, it is impossible to design a DO<sub>2</sub> sensor which will "
               "satisfy all the above-mentioned requirements. Therefore some of the "
               "requirements will be emphasised more than others depending on specific "
               "measurement requirement."))

    b.append(h4("15.7 Details of Some Commercially Available DO2 Sensors",
                "15.7 Details of Some Commercially Available DO2 Sensors"))
    b.append(p("Some of the commercially available DO<sub>2</sub> probe will be "
               "discussed here. The constructional details, relative advantages and "
               "disadvantages will also be pointed out."))

    b.append(h4("15.7.1 Clark-Type Electrode", "15.7.1 Clark-Type Electrode"))
    b.append(p("As shown in Fig. 15.6, this probe is characterised by a flat-disk-type "
               "cathode and a reference electrode (Ag/AgCl) which is immersed in an "
               "electrolyte. Although the size of the cathode, the membrane material, "
               "and the electrolyte differ widely, this design is most popular in "
               "commercial DO<sub>2</sub> probes for use in the laboratory or in the "
               "field. However, there would erroneous reading due to AgCl deposition "
               "on the anode surface, a deposition of silver on the cathode, a "
               "depletion of Cl– from the electrolyte, or a loose membrane. However, "
               "with routine cleanings of the electrode, membrane replacements, "
               "electrolyte replenishments, and periodic calibrations, these probes "
               "can be used for a long period of time. With a 25 μm Teflon membrane, "
               "95% response time of 15–20 sec is usually obtained. But these "
               "electrodes show a hysteresis. It means that calibration curve’s "
               "increasing and decreasing oxygen concentrations do not overlap. It is "
               "found that the response to an increased oxygen concentration is faster "
               "than that to a decreased oxygen concentration. This phenomenon is "
               "caused by the electrolyte acting as a reservoir of dissolved oxygen "
               "and/or the accumulation and slow decomposition of hydrogen peroxide "
               "in the vicinity of cathode."))
    b.append(fig(6, F.fig_f1506()))

    b.append(h4("15.7.2 Mancy Electrode", "15.7.2 Mancy Electrode"))
    b.append(p("A schematic of the galvanic probe originally designed by Mancy is "
               "shown in Fig. 15.7. The major difference from the Clark electrode is "
               "the replacement of the electrolyte chamber by a thin film of "
               "electrolyte which is placed between the cathode and the membrane and "
               "it will eliminate the hysteresis."))
    b.append(fig(7, F.fig_f1507()))
    return "".join(b)
