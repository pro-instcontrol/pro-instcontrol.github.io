# -*- coding: utf-8 -*-
"""FII Unit 14B - sections 14.4-14.4.4 and Problem, bilingual EN/VI prose."""
from fii_common import h4, p, eq, fig, ul, ol

import fiifig14 as F
from fii_ch14_data import (PROBLEM_EN, PROBLEM_VI, DATA_EN, DATA_VI)

EQ4 = "τ = μ (dv/dy)"
EQ5 = "μ<sub>k</sub> = μ/ρ"
EQ6 = "dv/dy = V/b"
EQ7 = "dV/dy = R<sub>2</sub>ω/b"
EQ8 = "τ = T/(2πR<sub>1</sub><sup>2</sup>L)"
EQ9 = "μ = Tb/(2πR<sub>1</sub><sup>2</sup>R<sub>2</sub>Lω)"
EQ10 = "T<sub>d</sub> = μωR<sub>1</sub><sup>4</sup>/(2a)"
EQ11 = "T = μωR<sub>1</sub><sup>2</sup>(R<sub>2</sub><sup>2</sup>/(2a) + 2LR<sub>2</sub>/b)"
EQ12 = "R<sub>e</sub> = ρv<sub>m</sub>d/μ"
EQ13 = "Q = πR<sup>4</sup>(p<sub>1</sub> − p<sub>2</sub>)/(8μL) (m<sup>3</sup>/s)"
EQ14 = "ρv<sub>m</sub> = ṁ/(πr<sup>2</sup>)"
EQ15 = "ṁ = πR<sup>4</sup>(p<sub>1</sub><sup>2</sup> − p<sub>2</sub><sup>2</sup>)/(16μR<sub>0</sub>T)"
EQ16 = "L/d > R<sub>e</sub>/8"
EQ17 = "μ<sub>k</sub> = μ/ρ = C<sub>1</sub>t"
EQ18 = "μ<sub>k</sub> = C<sub>1</sub>t + C<sub>2</sub>/t"
EQ19 = "R = R<sub>i</sub>(1 + A<sub>0</sub>R<sub>F</sub>/R<sub>1</sub>)"


def body_vi():
    b = []
    b.append(h4("14.4 Đo độ nhớt", "14.4 Measurement of Viscosity"))
    b.append(p("Độ nhớt tuyệt đối được cho bởi"))
    b.append(eq(EQ4, num="14.3"))
    b.append(p("trong đó τ là ứng suất cắt giữa các lớp chất lỏng trong dòng "
               "tầng (N/m²); μ là độ nhớt động (N·s/m²); dv/dy là gradient vận "
               "tốc pháp tuyến như Hình 14.5. Độ nhớt động học được cho bởi"))
    b.append(eq(EQ5))
    b.append(p("trong đó μ<sub>k</sub> là độ nhớt động học, tính bằng N·s·m/kg, "
               "và ρ là mật độ chất lỏng, đơn vị kg/m³. Một số đơn vị thường gặp "
               "cùng hệ số chuyển đổi được cho bên dưới."))
    b.append(fig(5, F.fig_f1405()))
    b.append(p("Độ nhớt động:"))
    b.append(ul([
        "1N·s/m2 = 10 P = 1000 centipoise (cP) = 1 kg/m·s",
        "1P = 100 cP = 1 dyn·s/cm2 = 0.1 N·s/m2 = 0.1 kg/m·s",
    ]))
    b.append(p("Độ nhớt động học:"))
    b.append(ul([
        "1 m2/s = 10⁴ St",
        "1 St = 1 cm2/s = 100 centistokes (cSt) = 10⁻⁴ m2/s",
    ]))
    b.append(p("Hai phương pháp đo độ nhớt phổ biến nhất là:"))
    b.append(ol([
        "Phương pháp trục đồng tâm quay.",
        "Phương pháp chảy qua ống mao dẫn.",
    ]))

    b.append(h4("14.4.1 Phân bố vận tốc của chất lỏng giữa hai bản song song",
                "14.4.1 Velocity Distribution of Liquid Placed Between Parallel Plates"))
    b.append(p("Xét hai bản song song như Hình 14.6. Một bản đứng yên, bản kia "
               "chuyển động với vận tốc không đổi V. Phân bố vận tốc của chất lỏng "
               "giữa hai bản là một đường thẳng và gradient vận tốc là"))
    b.append(eq(EQ6, num="14.4"))
    b.append(p("Nguyên lí này có thể dùng để đo độ nhớt bằng cách đo lực cần "
               "thiết để giữ bản chuyển động ở vận tốc không đổi V."))
    b.append(fig(6, F.fig_f1406()))

    b.append(h4("14.4.2 Phương pháp trục đồng tâm quay",
                "14.4.2 Rotating-Concentric-Cylinder Method"))
    b.append(p("Hệ bản song song mô tả ở mục 14.4.1 khó chế tạo; thay vào đó "
               "người ta dùng hai trục đồng tâm quay như Hình 14.7. Trục trong "
               "đứng yên và nối với thiết bị đo mô-men, trong khi trục ngoài được "
               "động cơ dẫn với vận tốc góc không đổi ω."))
    b.append(fig(7, F.fig_f1407()))
    b.append(p("Nếu khe hở ‘b’ rất nhỏ so với bán kính của trục trong thì bố trí "
               "trục quay xấp xỉ trường hợp bản song song và phân bố vận tốc của "
               "chất lỏng trong khe có thể coi là thẳng. Khi đó"))
    b.append(eq(EQ7, num="14.5"))
    b.append(p("trong đó khoảng cách ‘y’ được đo theo phương xuyên tâm và giả "
               "thiết b ≪ R₁. Nếu đo mô-men T, ứng suất cắt của chất lỏng là"))
    b.append(eq(EQ8, num="14.6"))
    b.append(p("trong đó L là chiều dài của trục trong. Độ nhớt được xác định "
               "bằng cách kết hợp các phương trình (14.3), (14.5) và (14.6):"))
    b.append(eq(EQ9, num="14.7"))
    b.append(p("Nếu khe đáy ‘a’ nhỏ, đĩa đáy cũng đóng góp vào mô-men và làm "
               "thay đổi phép tính độ nhớt. Mô-men trên đĩa đáy là"))
    b.append(eq(EQ10, num="14.8"))
    b.append(p("Tổng mô-men do đĩa đáy và khe vành khuyên là"))
    b.append(eq(EQ11, num="14.9"))
    b.append(p("Nếu đo được mô-men, vận tốc góc và kích thước của hai trục thì "
               "có thể tính độ nhớt từ phương trình (14.9)."))

    b.append(h4("14.4.3 Phương pháp chảy mao dẫn",
                "14.4.3 Capillary Flow Method"))
    b.append(p("Trong phương pháp này, người ta đo độ giảm áp trên một ống mao "
               "dẫn có chất lỏng chảy tầng. Xét ống trong Hình 14.8. Số Reynolds "
               "được định nghĩa là"))
    b.append(eq(EQ12, num="14.10"))
    b.append(p("Nếu dòng trong ống là tầng, sẽ xuất hiện phân bố vận tốc dạng "
               "parabol như Hình 14.8. Nếu chất lỏng không nén được và dòng ổn "
               "định, lưu thể tích Q được cho bởi"))
    b.append(eq(EQ13, num="14.11"))
    b.append(p("Có thể đo độ nhớt bằng cách đo lưu thể tích và độ giảm áp cho "
               "dòng trong ống như vậy. Để bảo đảm dòng tầng, dùng ống mao dẫn "
               "đường kính nhỏ; đường kính nhỏ làm giảm số Reynolds theo phương "
               "trình (14.10). Trong phương trình đó, tích ρv<sub>m</sub> được "
               "tính từ"))
    b.append(eq(EQ14))
    b.append(p("trong đó ṁ là lưu lượng khối lượng. Khi đo độ nhớt của khí, cần "
               "xét đến tính nén được của khí. Khi đó biểu thức lưu lượng khối "
               "lượng của khí trong điều kiện chảy tầng trong ống mao dẫn là"))
    b.append(eq(EQ15))
    b.append(p("trong đó R₀ là hằng số khí riêng của khí đó. Cần bảo đảm dòng "
               "trong ống mao dẫn phát triển hoàn toàn, nghĩa là phân bố vận tốc "
               "parabol đã được thiết lập. Vì vậy nên lấy số đo áp suất xa về "
               "phía hạ lưu so với đầu vào của ống. Có thể kỳ vọng dòng có phân "
               "bố parabol khi"))
    b.append(eq(EQ16))
    b.append(p("trong đó L là khoảng cách từ đầu vào của ống."))
    b.append(fig(8, F.fig_f1408()))

    b.append(h4("14.4.4 Viscosimeter công nghiệp", "14.4.4 Industrial Viscosimeter"))
    b.append(p("Trong công nghiệp, dụng cụ dùng để đo độ nhớt gọi là viscosimeter "
               "Saybolt. Dụng cụ dùng nguyên lí ống mao dẫn để đo độ nhớt chất "
               "lỏng; sơ đồ cho trong Hình 14.9. Một xi lanh được đầy chất lỏng "
               "đến miệng, sau đó chất lỏng chảy ra từ đáy qua ống mao dẫn. Thời "
               "gian cần để một thể tích chất lỏng nhất định chảy ra được ghi lại "
               "và hiệu chỉnh theo độ nhớt. Vì ống mao dẫn ngắn, phân bố vận tốc "
               "tầng phát triển hoàn toàn không được thiết lập, nên cần áp hệ số "
               "hiệu chỉnh cho phân bố thực tế. Nếu phân bố vận tốc phát triển "
               "hoàn toàn, độ nhớt động học sẽ thay đổi tỉ lệ thuận với thời gian "
               "chảy ra, tức là"))
    b.append(eq(EQ17))
    b.append(p("Sau khi đưa hệ số hiệu chỉnh vào, biểu thức chỉnh sửa là"))
    b.append(eq(EQ18))
    b.append(p("trong đó C₁ và C₂ là các hằng số được xác định bằng thực nghiệm."))
    b.append(fig(9, F.fig_f1409()))

    b.append(h4("Bài toán", "Problem"))
    b.append(p("<b>Bài toán 1.</b> " + PROBLEM_VI[0]))
    b.append(eq(EQ19))
    b.append(fig(10, F.fig_f1410()))
    b.append(p("Dữ kiện cho:"))
    b.append(ul(DATA_VI))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("14.4 Measurement of Viscosity", "14.4 Measurement of Viscosity"))
    b.append(p("Absolute viscosity is given by"))
    b.append(eq(EQ4, num="14.3"))
    b.append(p("where τ is the shear stress between fluid layers in laminar flow "
               "(in N/m²); μ is the dynamic viscosity (in Ns/m²); dv/dy is the "
               "normal velocity gradient as indicated in Fig. 14.5. The kinematic "
               "viscosity is given by"))
    b.append(eq(EQ5))
    b.append(p("where μ<sub>k</sub> is the kinematic viscosity expressed in "
               "N·s·m/kg and ρ is the density of the fluid, its unit being kg/m³. "
               "Some of the more common units are given below along with the "
               "conversion factors."))
    b.append(fig(5, F.fig_f1405()))
    b.append(p("Dynamic viscosity:"))
    b.append(ul([
        "1N·s/m2 = 10 P = 1000 centipoise (cP) = 1 kg/m·s",
        "1P = 100 cP = 1 dyn·s/cm2 = 0.1 N·s/m2 = 0.1 kg/m·s",
    ]))
    b.append(p("Kinematic viscosity:"))
    b.append(ul([
        "1 m2/s = 10⁴ St",
        "1 St = 1 cm2/s = 100 centistokes (cSt) = 10⁻⁴ m2/s",
    ]))
    b.append(p("The two most common methods of viscosity measurement are:"))
    b.append(ol([
        "The rotating-concentric-cylinder method.",
        "The capillary-flow method.",
    ]))

    b.append(h4("14.4.1 Velocity Distribution of Liquid Placed Between Parallel Plates",
                "14.4.1 Velocity Distribution of Liquid Placed Between Parallel Plates"))
    b.append(p("Let us consider two parallel plates as shown in Fig. 14.6. One of "
               "the plates is stationary and other moves with constant velocity V. "
               "The velocity profile for the fluid between the two plates is a "
               "straight line, and the velocity gradient is"))
    b.append(eq(EQ6, num="14.4"))
    b.append(p("This principle could be used to measure the viscosity by measuring "
               "the force required to maintain the moving plate at the constant "
               "velocity V."))
    b.append(fig(6, F.fig_f1406()))

    b.append(h4("14.4.2 Rotating-Concentric-Cylinder Method",
                "14.4.2 Rotating-Concentric-Cylinder Method"))
    b.append(p("The parallel plate system described in Subsection 14.4.1 is "
               "difficult to construct; however, the parallel flat-plate situation "
               "will be realised with the rotating concentric cylinders shown in "
               "Fig. 14.7. The inner cylinder is stationary and connected to a "
               "torque-measuring device while the outer cylinder is driven by a "
               "motor at a constant angular velocity ω."))
    b.append(fig(7, F.fig_f1407()))
    b.append(p("If the annular space ‘b’ is very thin in comparison with the "
               "radius of the inner cylinder then the rotating cylinder "
               "arrangement approximates the parallel plate situation, and the "
               "velocity profile of the liquid in the gap in between the cylinders "
               "may be assumed to be linear. Then,"))
    b.append(eq(EQ7, num="14.5"))
    b.append(p("where the distance ‘y’ is measured in the radial direction and it "
               "is assumed that b ≪ R₁. If the torque T is measured, the fluid "
               "shear stress will be expressed by"))
    b.append(eq(EQ8, num="14.6"))
    b.append(p("where L is the length of the inner cylinder. The viscosity is "
               "determined by combining Eqs. (14.3), (14.5), and (14.6) as"))
    b.append(eq(EQ9, num="14.7"))
    b.append(p("If the bottom gap space ‘a’ is small, then the bottom disk will "
               "also contribute to the torque and modify the calculation of the "
               "viscosity. The torque on the bottom disk is given by"))
    b.append(eq(EQ10, num="14.8"))
    b.append(p("The total torque due to the bottom and the annular space is given by"))
    b.append(eq(EQ11, num="14.9"))
    b.append(p("If the torque, angular velocity, and dimensions of the cylinders "
               "are measured, the viscosity may be calculated from Eq. (14.9)."))

    b.append(h4("14.4.3 Capillary Flow Method", "14.4.3 Capillary Flow Method"))
    b.append(p("In this method the pressure drop is measured across a capillary "
               "tube in which the liquid is flowing in laminar fashion. Consider "
               "the tube shown in Fig. 14.8. Reynolds number is defined by"))
    b.append(eq(EQ12, num="14.10"))
    b.append(p("If the laminar flow exists in the tube, the familiar parabolic-"
               "velocity profile will be experienced as shown in Fig. 14.8. If the "
               "fluid is incompressible and the flow is steady, the volume rate of "
               "flow Q will be given by"))
    b.append(eq(EQ13, num="14.11"))
    b.append(p("A viscosity measurement is possible by measuring the volume rate "
               "of flow and pressure drop for flow in such a tube. To ensure that "
               "the flow will be laminar, a small-diameter capillary tube is used. "
               "The small diameter reduces the Reynolds number as calculated from "
               "Eq. (14.10). In Eq. (14.10) the product ρv<sub>m</sub> may be "
               "calculated from"))
    b.append(eq(EQ14))
    b.append(p("where ṁ is the mass flow rate. When a viscosity measurement is "
               "made for a gas, the compressibility of the gas will come under "
               "consideration. Therefore, the expression for the mass flow of the "
               "gas under laminar flow conditions in the capillary is by"))
    b.append(eq(EQ15))
    b.append(p("where R₀ is the gas constant for the particular gas. It is to be "
               "ensured that the flow in the capillary is fully developed, that "
               "is, the full parabolic-velocity profile has been established. "
               "This means that the pressure measurements should be taken far in "
               "the downstream from the entrance of the tube to ensure that "
               "required flow conditions are present. It may be expected that the "
               "flow will have parabolic-velocity profile when"))
    b.append(eq(EQ16))
    b.append(p("where L is the distance from the entrance of the tube."))
    b.append(fig(8, F.fig_f1408()))

    b.append(h4("14.4.4 Industrial Viscosimeter", "14.4.4 Industrial Viscosimeter"))
    b.append(p("In industry the instrument which is used for measurement of "
               "viscosity is called the Saybolt viscosimeter. It uses the "
               "capillary-tube principle for measurement of viscosities of liquids. "
               "A schematic of the instrument is shown in Fig. 14.9. A cylinder is "
               "filled to the top with the liquid. The liquid is then allowed to "
               "drain from the bottom through the capillary tube. The time "
               "required for a given quantity of liquid to drain is recorded, and "
               "this time is calibrated in viscosity of the liquid. Since the "
               "capillary tube is short, a fully developed laminar-viscosity "
               "profile is not established, and it is necessary to apply a "
               "correction factor for the actual profile. If the velocity profile "
               "were fully developed, the kinematic viscosity would vary directly "
               "with the time for drainage; that is"))
    b.append(eq(EQ17))
    b.append(p("Introducing the correction factor the modified expression will be"))
    b.append(eq(EQ18))
    b.append(p("where C₁ and C₂ are constants which are to be found experimentally."))
    b.append(fig(9, F.fig_f1409()))

    b.append(h4("Problem", "Problem"))
    b.append(p("<b>Problem 1.</b> " + PROBLEM_EN[0]))
    b.append(eq(EQ19))
    b.append(fig(10, F.fig_f1410()))
    b.append(p("Data given:"))
    b.append(ul(DATA_EN))
    return "".join(b)
