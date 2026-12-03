# -*- coding: utf-8 -*-
"""FII Unit 10, part B — §10.5 Measuring Circuit and §10.6 Piezoelectric Accelerometers."""
from fii_common import h4, p, ul, eq, fig

import fiifig10 as F


def body_vi():
    b = []

    b.append(h4("10.5 Mạch đo", "10.5 Measuring Circuit"))
    b.append(p("Mạch tương đương của một tinh thể áp điện được cho trong Hình 10.6. "
               "Trong hình này, R<sub>cry</sub> là điện trở rò rỉ của tinh thể, có giá "
               "trị vào khoảng 10<sup>12</sup> Ω; C<sub>cry</sub> = εwl/t là điện dung "
               "của tụ điện được tạo bởi hai bản cực đặt trên hai mặt đối diện của tinh "
               "thể; q là điện tích được sinh ra."))
    b.append(fig(6, F.fig_f1006()))
    b.append(p("Bộ chuyển đổi áp điện gồm một tinh thể, một bộ khuếch đại và một sợi cáp. "
               "Một hệ thống đo như vậy được cho trong Hình 10.7. Trở kháng nguồn của "
               "tinh thể rất cao; vì vậy trở kháng vào của bộ khuếch đại cũng phải cực "
               "cao. Vì điện dung của cáp tương đương với điện dung của tinh thể, cần phải "
               "xem xét điện dung của cáp khi vẽ mạch tương đương cho toàn bộ hệ thống đo "
               "áp điện."))
    b.append(fig(7, F.fig_f1007()))
    b.append(p("Mạch tương đương đầy đủ được cho trong Hình 10.8."))
    b.append(fig(8, F.fig_f1008()))

    b.append(p("Mạch tương đương đơn giản hóa được cho trong Hình 10.9. Trong hình này"))
    b.append(fig(9, F.fig_f1009()))
    b.append(eq("C = C<sub>cry</sub> + C<sub>cab</sub> + C<sub>amp</sub>"))
    b.append(eq("R = R<sub>cry</sub> || R<sub>amp</sub>"))
    b.append(p("Điện áp ra e<sub>o</sub> được cho bởi"))
    b.append(eq("e<sub>o</sub> = iR = (dq/dt − C de<sub>o</sub>/dt)R", num="10.3"))
    b.append(p("trong đó i là dòng điện chạy qua điện trở R. Phương trình (10.3) có thể "
               "viết lại thành"))
    b.append(eq("RC de<sub>o</sub>/dt + e<sub>o</sub> = R dq/dt"))
    b.append(p("Do đó"))
    b.append(eq("e<sub>o</sub>(s)/q = Rs/(RCs + 1)", num="10.4"))
    b.append(p("Ta biết rằng q = d × f [Phương trình (10.2)], trong đó d là hằng số d của "
               "tinh thể và f là lực tác dụng lên tinh thể. Kết hợp các phương trình "
               "(10.2) và (10.4) ta được"))
    b.append(eq("e<sub>o</sub>(s)/f = dRs/(RCs + 1) = (d/C)τs/(1 + τs)", num="10.5"))
    b.append(p("trong đó τ = RC là hằng số thời gian của hệ thống đo. Phương trình (10.5) "
               "biểu diễn một hàm truyền đạt thông cao. Không thể đo bất kỳ lực tĩnh nào "
               "bằng mạch này. Độ nhạy tĩnh của hệ thống cảm biến (d/C) sẽ thay đổi khi "
               "giá trị của C<sub>cab</sub> hoặc C<sub>amp</sub> thay đổi. Tất cả các "
               "vấn đề đo đạc có thể được giải quyết ngay bằng cách dùng bộ khuếch đại "
               "điện tích như trong Hình 10.10."))
    b.append(fig(10, F.fig_f1010()))
    b.append(p("Phân tích mạch trong Hình 10.10 cho ta"))
    b.append(eq("dq/dt = −e<sub>o</sub>/R<sub>f</sub> − C<sub>f</sub> de<sub>o</sub>/dt"))
    b.append(p("trong đó C<sub>f</sub> và R<sub>f</sub> là tụ điện và điện trở phản hồi. "
               "Phương trình này có thể được viết thành"))
    b.append(eq("R<sub>f</sub>C<sub>f</sub> de<sub>o</sub>/dt + e<sub>o</sub> = "
                "−R<sub>f</sub> dq/dt"))
    b.append(p("hay"))
    b.append(eq("e<sub>o</sub>(s)/q + e<sub>o</sub> = "
                "−R<sub>f</sub>s/(1 + R<sub>f</sub>C<sub>f</sub>s)"))
    b.append(p("hay"))
    b.append(eq("e<sub>o</sub>(s)/f = −(d/C<sub>f</sub>)τ<sub>f</sub>s/"
                "(1 + τ<sub>f</sub>s)", num="10.6"))
    b.append(p("trong đó τ<sub>f</sub> = R<sub>f</sub>C<sub>f</sub>. Phương trình (10.6) "
               "cho thấy mạch khuếch đại điện tích cũng không đo được lực tĩnh, nhưng nó "
               "loại bỏ được sự phụ thuộc của điện áp ra vào điện dung và điện trở của cáp."))

    b.append(h4("10.6 Gia tốc kế áp điện", "10.6 Piezoelectric Accelerometers"))
    b.append(p("Gia tốc kế được dùng để đo gia tốc, va đập và rung động. Nhìn chung, các "
               "lực phá hủy sinh ra bởi rung động và va đập được định lượng tốt nhất thông "
               "qua phép đo gia tốc. Gia tốc kế áp điện sử dụng nguyên lý của bộ chuyển "
               "đổi địa chấn, trong đó phần tử áp điện cung cấp một phần lực lò xo. Cấu "
               "hình cơ bản của gia tốc kế được cho trong Hình 10.11; điểm khác biệt nằm ở "
               "phần tử lò xo, bộ chuyển đổi cảm nhận chuyển động tương đối và bộ cản."))
    b.append(fig(11, F.fig_f1011()))
    b.append(p("Sơ đồ khối của gia tốc kế áp điện được cho trong Hình 10.12. Tinh thể được "
               "dán vào một khối nặng sao cho khi gia tốc kế chịu tác động của một lực g, "
               "khối nặng sẽ ép tinh thể và sinh ra điện tích; điện tích này được đo và "
               "hiệu chuẩn như một lực g. Tinh thể được đặt trong vỏ cảm biến để chịu được "
               "các điều kiện môi trường. Thường thì vỏ được làm bằng thép không gỉ, với "
               "các bộ phận được hàn lại để ngăn bụi và nước xâm nhập. Một lực ép sơ bộ "
               "được tạo ra cho phần tử áp điện bằng cách siết đai ốc giữ khối nặng và "
               "phần tử áp điện tại chỗ."))
    b.append(fig(12, F.fig_f1012()))
    b.append(p("Việc ép sơ bộ là cần thiết để cảm biến làm việc chủ yếu trong vùng tuyến "
               "tính của đặc tính điện tích–biến dạng. Lực ép sơ ban đầu sẽ tạo ra một "
               "điện áp ra có cực tính xác định."))
    b.append(p("Xét bộ chuyển đổi địa chấn như một hệ thống bậc hai, ta có thể viết"))
    b.append(eq("x<sub>o</sub>(s)/a<sub>i</sub>(s) = "
                "1/(s<sup>2</sup> + 2ξω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>)",
                num="10.7"))
    b.append(p("trong đó ξ và ω<sub>n</sub> là tỷ số cản và tần số tự nhiên của hệ thống. "
               "Đối với bộ chuyển đổi áp điện, ta có thể viết"))
    b.append(eq("e<sub>o</sub>(s)/f<sub>i</sub> = (d/c)τs/(1 + τs)", num="10.8"))
    b.append(p("trong đó τ = RC và d là độ nhạy. Kết hợp các phương trình (10.7) và "
               "(10.8) ta được"))
    b.append(eq("e<sub>o</sub>(s)/a<sub>i</sub> = [e<sub>o</sub>(s)/f<sub>i</sub>] · "
                "[f<sub>i</sub>/x<sub>o</sub>] · [x<sub>o</sub>/a<sub>i</sub>]"))
    b.append(eq("= (d/c)τs/(1 + τs) · K · "
                "1/(s<sup>2</sup> + 2ξω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>)"))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("10.5 Measuring Circuit", "10.5 Measuring Circuit"))
    b.append(p("The equivalent circuit of a piezoelectric crystal is shown in Fig. 10.6. "
               "In this figure, R<sub>cry</sub> is the leakage resistance of the crystal "
               "in the order of 10<sup>12</sup> Ω; C<sub>cry</sub> = εwl/t is the "
               "capacitance of the capacitor formed by the two plates placed on the two "
               "opposite faces of the crystal; q is the charge generated."))
    b.append(fig(6, F.fig_f1006()))
    b.append(p("The piezoelectric transducer consists of a crystal, an amplifier, and a "
               "cable. Such a measurement system is shown in Fig. 10.7. The crystal "
               "source impedance is very high; therefore, the input impedance of the "
               "amplifier should also be extremely high. Since the capacitance of the "
               "cable is comparable to the crystal capacitance, the cable capacitance "
               "should also be considered for drawing the equivalent circuit of the "
               "piezoelectric measuring system as whole."))
    b.append(fig(7, F.fig_f1007()))
    b.append(p("The complete equivalent circuit is shown in Fig. 10.8."))
    b.append(fig(8, F.fig_f1008()))

    b.append(p("The simplified equivalent circuit is shown in Fig. 10.9. In this figure"))
    b.append(fig(9, F.fig_f1009()))
    b.append(eq("C = C<sub>cry</sub> + C<sub>cab</sub> + C<sub>amp</sub>"))
    b.append(eq("R = R<sub>cry</sub> || R<sub>amp</sub>"))
    b.append(p("The output voltage e<sub>o</sub> is given as"))
    b.append(eq("e<sub>o</sub> = iR = (dq/dt − C de<sub>o</sub>/dt)R", num="10.3"))
    b.append(p("where i is the current through the resistor R. Equation (10.3) can be "
               "rewritten as"))
    b.append(eq("RC de<sub>o</sub>/dt + e<sub>o</sub> = R dq/dt"))
    b.append(p("Therefore"))
    b.append(eq("e<sub>o</sub>(s)/q = Rs/(RCs + 1)", num="10.4"))
    b.append(p("We know that q = d × f [Eq. (10.2)], where d is the d constant of the "
               "crystal and f is the force applied on the crystal. Combining Eqs. (10.2) "
               "and (10.4) we get"))
    b.append(eq("e<sub>o</sub>(s)/f = dRs/(RCs + 1) = (d/C)τs/(1 + τs)", num="10.5"))
    b.append(p("where τ = RC is the time constant of the measurement system. Equation "
               "(10.5) represents a high-pass transfer function. It is not possible to "
               "measure any static force with this circuit. Static sensitivity of the "
               "sensor system (d/C) will change with the change in any of the values of "
               "C<sub>cab</sub> or C<sub>amp</sub>. All the problems of measurement can "
               "be immediately removed by using a charge amplifier as shown in "
               "Fig. 10.10."))
    b.append(fig(10, F.fig_f1010()))
    b.append(p("The analysis of circuit of Fig. 10.10 gives us"))
    b.append(eq("dq/dt = −e<sub>o</sub>/R<sub>f</sub> − C<sub>f</sub> de<sub>o</sub>/dt"))
    b.append(p("where C<sub>f</sub> and R<sub>f</sub> are the feedback capacitor and "
               "resistor. This equation can be expressed as"))
    b.append(eq("R<sub>f</sub>C<sub>f</sub> de<sub>o</sub>/dt + e<sub>o</sub> = "
                "−R<sub>f</sub> dq/dt"))
    b.append(p("or"))
    b.append(eq("e<sub>o</sub>(s)/q + e<sub>o</sub> = "
                "−R<sub>f</sub>s/(1 + R<sub>f</sub>C<sub>f</sub>s)"))
    b.append(p("or"))
    b.append(eq("e<sub>o</sub>(s)/f = −(d/C<sub>f</sub>)τ<sub>f</sub>s/"
                "(1 + τ<sub>f</sub>s)", num="10.6"))
    b.append(p("where τ<sub>f</sub> = R<sub>f</sub>C<sub>f</sub>. Equation (10.6) shows "
               "that charge amplifier circuit also cannot measure the static force but "
               "it removes dependencies of the output voltage on cable capacitance and "
               "resistances."))

    b.append(h4("10.6 Piezoelectric Accelerometers", "10.6 Piezoelectric Accelerometers"))
    b.append(p("The accelerometers are used for the measurement of acceleration, shock, "
               "and vibration. In general, the destructive forces generated by vibration "
               "and shock are best quantified through the measurement of acceleration. "
               "The piezoelectric accelerometer employs the principles of a seismic "
               "transducer through the use of a piezoelectric element to provide a "
               "portion of the spring force. The basic configuration of an accelerometer "
               "is shown in Fig. 10.11; however, the difference will be in spring "
               "element, transducer for sensing the relative motion and the damping."))
    b.append(fig(11, F.fig_f1011()))
    b.append(p("The block diagram of piezoelectric accelerometer is shown in Fig. 10.12. "
               "The crystal is bonded to a mass such that when the accelerometer is "
               "subjected to a 'g' force the mass compresses the crystal and the charges "
               "will be developed; it will be measured and calibrated as 'g' force. The "
               "crystal is housed in the sensor body to withstand the environmental "
               "conditions. Typically the body is made of stainless-steel with welding "
               "of various parts to prevent the dust, water from going inside. A preload "
               "is applied to the piezoelectric element by tightening the nut that holds "
               "the mass and the piezoelectric element in place."))
    b.append(fig(12, F.fig_f1012()))
    b.append(p("The preloading is necessary to work the sensor more in the linear region "
               "of charge strain characteristics. The initial preloading will produce "
               "some output voltage of certain polarity."))
    b.append(p("Considering the seismic transducer as a second-order system, we can write"))
    b.append(eq("x<sub>o</sub>(s)/a<sub>i</sub>(s) = "
                "1/(s<sup>2</sup> + 2ξω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>)",
                num="10.7"))
    b.append(p("where ξ and ω<sub>n</sub> are the damping ratio and the natural frequency "
               "of the system. For piezoelectric transducer, we can write"))
    b.append(eq("e<sub>o</sub>(s)/f<sub>i</sub> = (d/c)τs/(1 + τs)", num="10.8"))
    b.append(p("where τ = RC and d is the sensitivity. Combining Eqs. (10.7) and (10.8), "
               "we get"))
    b.append(eq("e<sub>o</sub>(s)/a<sub>i</sub> = [e<sub>o</sub>(s)/f<sub>i</sub>] · "
                "[f<sub>i</sub>/x<sub>o</sub>] · [x<sub>o</sub>/a<sub>i</sub>]"))
    b.append(eq("= (d/c)τs/(1 + τs) · K · "
                "1/(s<sup>2</sup> + 2ξω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>)"))
    return "".join(b)
