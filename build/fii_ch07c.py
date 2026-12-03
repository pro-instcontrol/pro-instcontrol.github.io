# -*- coding: utf-8 -*-
"""FII Unit 7 (Flowmeter) — sections 7.12-7.13 and problems, bilingual EN/VI prose."""
from fii_common import h4, p, fig, note
from fii_ch07_data import _eqs, PROBLEM_EN, PROBLEM_VI, _source_note
import fiifig07 as F


def body_vi():
    b = []

    b.append(h4("7.12 Lưu lượng kế siêu âm", "7.12 Ultrasonic Flowmeter"))
    b.append(p("Tín hiệu siêu âm là một chùm ngắn các sóng sin có tần số cao hơn dải tần "
               "nghe được là 20 kHz. Tần số điển hình của sóng siêu âm là 10 MHz. Đo lưu "
               "lượng thể tích bằng siêu âm là phương pháp không xâm lấn. Có hai loại lưu "
               "lượng kế siêu âm là dịch Doppler và thời gian truyền. Cả hai phương pháp "
               "đều dựa trên việc phát và thu năng lượng âm thanh. Tinh thể áp điện được "
               "dùng cho cả hai chức năng. Ở bộ phát, năng lượng điện dưới dạng chùm xung "
               "điện áp tần số cao ngắn được đưa vào tinh thể làm tinh thể dao động. Tinh "
               "thể tiếp xúc với chất lỏng, dao động được truyền vào chất lỏng và lan "
               "truyền qua đó. Dao động đến tinh thể thu, tại đây tạo ra tín hiệu điện ở "
               "đầu ra."))

    b.append(h4("7.12.1 Lưu lượng kế siêu âm dịch Doppler",
                "7.12.1 Doppler Shift Ultrasonic Flowmeter"))
    b.append(h4("7.12.1.1 Nguyên lý hoạt động",
                "7.12.1.1 Principle of Operation"))
    b.append(p("Yêu cầu cơ bản của thiết bị là phải có các phần tử tán xạ trong chất lỏng "
               "đang chảy. Đồng hồ Doppler sẽ không làm việc nếu không có đủ hạt phản xạ "
               "và/hoặc bọt khí. Lưu lượng kế này thường dùng cấu hình kẹp ngoài như trong "
               "Hình 7.27."))
    b.append(fig(27, F.fig_f0727()))
    b.append(p("Bộ phát truyền sóng siêu âm có tần số trong khoảng 0,5 đến 10 MHz vào "
               "chất lỏng đang chảy với vận tốc đồng đều v. Các hạt hoặc bọt chuyển động "
               "cùng vận tốc sẽ phản xạ một phần năng lượng về bộ thu. Các phần tử phản xạ "
               "gây dịch tần số giữa năng lượng siêu âm phát đi và năng lượng phản xạ. "
               "Tần số này được đo và hiệu chỉnh theo vận tốc dòng chảy."))
    b.append(p("Vận tốc dòng chảy (v) được cho bởi:"))
    _eqs(b, 47)
    b.append(p("Trong đó f<sub>t</sub> là tần số của sóng siêu âm phát đi; f<sub>r</sub> "
               "là tần số của sóng siêu âm thu được; c là vận tốc âm thanh trong chất lỏng "
               "đo; θ là góc tới mà sóng siêu âm phản xạ cũng tạo với trục dòng chảy "
               "trong ống."))
    b.append(p("Cả bộ phát và bộ thu đều chế tạo bằng công nghệ dao động áp điện. Lưu "
               "lượng kế dịch Doppler tương đối rẻ tiền. Độ chính xác phụ thuộc vào phân "
               "bố vận tốc, độ không đổi của chiều dày thành ống, số lượng và kích thước "
               "của các hạt phản xạ và độ chính xác của vận tốc âm thanh trong chất lỏng. "
               "Chỉ có thể đo chính xác bằng cách hiệu chuẩn cẩn thận thiết bị cho từng "
               "ứng dụng đo cụ thể. Gần đây lưu lượng kế siêu âm dịch Doppler đã được "
               "phát triển với bộ phát và bộ thu đặt phẳng trên bề mặt bên trong của ống, "
               "nhờ đó tránh được vấn đề chiều dày ống thay đổi. Tuy nhiên cần lưu ý các "
               "điểm sau khi đo vận tốc chất lỏng bằng đồng hồ dịch kiểu kẹp ngoài:"))
    b.append(p("1. Sự phụ thuộc của ‘c’, vận tốc âm thanh trong chất lỏng, gây ra những "
               "thay đổi bù trừ trong cos θ."))
    b.append(p("2. Với thiết kế này, ‘θ’ là góc nêm của bộ chuyển đổi và ‘c’ là vận tốc "
               "lan truyền của sóng trong vật liệu nêm."))

    b.append(h4("7.12.2 Lưu lượng kế siêu âm thời gian truyền",
                "7.12.2 Transit Time Ultrasonic Flowmeter"))
    b.append(p("Lưu lượng kế siêu âm thời gian truyền được thiết kế để đo lưu lượng thể "
               "tích trong chất lỏng sạch. Thiết bị gồm một cặp bộ chuyển đổi siêu âm lắp "
               "dọc theo trục tạo với trục dòng chảy một góc θ. Lưu lượng kế siêu âm thời "
               "gian truyền được cho trong Hình 7.28. Mỗi bộ chuyển đổi gồm một cặp phát–thu. "
               "Bộ phát phát năng lượng siêu âm đi tới bộ thu ở phía bên kia của ống. Chất "
               "lỏng chảy qua ống gây chênh lệch thời gian truyền giữa các chùm tia đi "
               "ngược dòng và xuôi dòng, và việc đo chênh lệch thời gian đó cho biết vận "
               "tốc dòng chảy. Thường chênh lệch thời gian là 100 ns trên tổng thời gian "
               "truyền 100 μs."))
    b.append(fig(28, F.fig_f0728()))

    b.append(h4("7.12.3 Phương pháp đo dịch thời gian",
                "7.12.3 Methods of Measuring Time Shift"))
    b.append(p("Có ba phương pháp đo dịch thời gian:"))
    b.append(p("1. Đo trực tiếp."))
    b.append(p("2. Chuyển đổi sang thay đổi pha."))
    b.append(p("3. Chuyển đổi sang thay đổi tần số."))
    b.append(p("Phương pháp thứ ba hấp dẫn vì không cần đo vận tốc âm thanh trong chất "
               "lỏng đo. Phương pháp này còn ghép kênh các chức năng phát và thu để cùng "
               "một bộ chuyển đổi có thể dùng làm cả bộ phát lẫn bộ thu."))
    b.append(p("Thời gian truyền xuôi và ngược qua ống, t<sub>f</sub> và t<sub>r</sub>, "
               "được cho bởi:"))
    _eqs(b, 48, 49)
    b.append(p("Trong đó c là vận tốc âm thanh trong chất lỏng; v là vận tốc của chất "
               "lỏng; l là khoảng cách giữa bộ phát và bộ thu siêu âm; θ là góc giữa chùm "
               "siêu âm và trục dòng chảy."))
    b.append(p("Chênh lệch thời gian δt được cho bởi:"))
    _eqs(b, 50)
    b.append(p("Tuy nhiên trong thực tế, việc nhận được xung được dùng để kích hoạt phát "
               "xung năng lượng siêu âm tiếp theo. Do đó tần số của hai chuỗi xung xuôi "
               "và ngược được cho bởi:"))
    _eqs(b, 51, 52)
    b.append(p("Nếu hai tín hiệu tần số này được nhân với nhau, tần số beat thu được là:"))
    _eqs(b, 53)
    b.append(p("Do đó:"))
    _eqs(b, 54)
    b.append(p("Hai tần số F<sub>f</sub> và F<sub>r</sub> được trộn sao cho tín hiệu thu "
               "chứa các tần số beat là tổng và hiệu của chúng. Phân tích biến đổi Fourier "
               "nhanh (FFT) của đầu ra này cho đỉnh tương ứng với tần số hiệu, và đó là "
               "thước đo vận tốc dòng chảy."))
    b.append(p("Sơ đồ đo thời gian truyền được cho trong Hình 7.29. Nếu đường kính ống "
               "lớn, lưu lượng kế thời gian truyền được ưu tiên hơn lưu lượng kế dịch "
               "Doppler vì thời gian truyền đủ lớn để đo với độ chính xác hợp lý là "
               "± 0,5%. Thiết bị có giá cao hơn lưu lượng kế dịch Doppler do mạch điều "
               "hòa tín hiệu phức tạp hơn cần thiết để đo thời gian truyền chính xác."))
    b.append(fig(29, F.fig_f0729()))

    b.append(h4("7.12.4 Ưu điểm của lưu lượng kế siêu âm",
                "7.12.4 Advantages of Ultrasonic Flowmeter"))
    b.append(p("Chất lỏng chảy qua ống không nhất thiết phải dẫn điện. Thiết bị đặc biệt "
               "hữu ích để đo lưu lượng của chất lỏng ăn mòn và bùn lỏng. Một ưu điểm nữa "
               "so với các lưu lượng kế khác là thiết bị kẹp ngoài vào ống hiện có thay "
               "vì được lắp như một phần tích hợp của đường ống. Khác với các lưu lượng kế "
               "khác, lưu lượng kế siêu âm có thể lắp đặt mà không cần cắt hoặc phá ống, "
               "vì vậy có lợi thế rất lớn về chi phí. Chế độ kẹp ngoài còn có ưu điểm an "
               "toàn đáng kể, tránh khả năng nhân viên lắp đặt tiếp xúc với chất lỏng "
               "nguy hiểm như độc hại, phóng xạ, dễ cháy. Đồng thời tránh được dễ dàng "
               "mọi nhiễm bẩn của chất lỏng đo. Lưu lượng kế siêu âm ban đầu chủ yếu dùng "
               "cho chất lỏng nhưng hiện nay cũng được dùng cho cả chất khí."))

    b.append(h4("7.12.5 Nhược điểm", "7.12.5 Disadvantages"))
    b.append(p("Lưu lượng kế siêu âm nhạy với phân bố vận tốc của dòng chảy. Thiết bị cho "
               "các số đọc khác nhau với các phân bố axisystemetic có dạng khác nhau dù "
               "cùng vận tốc trung bình. Nếu giả sử hệ số đồng hồ là ‘1’ cho phân bố đều, "
               "hệ số này giảm còn 0,75 với dòng tầng và nằm trong khoảng 0,93 đến 0,96 "
               "với dòng rối."))

    b.append(h4("7.13 Nhiệt kế dây nóng", "7.13 Hot-Wire Anemometer"))
    b.append(h4("7.13.1 Nguyên lý hoạt động", "7.13.1 Principle of Operation"))
    b.append(p("Thiết bị dựa trên nguyên lý truyền nhiệt đối lưu giữa dây điện trở và "
               "chất lỏng đang chảy. Dây được giữ ở nhiệt độ cao hơn nhiều so với nhiệt "
               "độ môi trường xung quanh, do đó có tên gọi ‘dây nóng’. Thiết bị có thể đo "
               "vận tốc trung bình và dòng rối của chất lỏng."))

    b.append(h4("7.13.2 Phần tử sử dụng", "7.13.2 Element Used"))
    b.append(p("Sợi dây nóng thường là một sợi mảnh làm bằng platin hoặc vonfram."))
    b.append(p("Kích thước điển hình là:"))
    b.append(p("1. Đường kính: 5 μm−300 μm"))
    b.append(p("2. Chiều dài: 1 mm−10 mm"))
    b.append(p("Cần chú ý để giảm thiểu mất nhiệt do dẫn nhiệt hoặc bức xạ. Vì vậy phần "
               "tử được bọc vỏ và đặt trong ống nhờ giá đỡ dạng nĩa như trong Hình 7.30."))
    b.append(fig(30, F.fig_f0730()))
    b.append(p("Ở trạng thái cân bằng, phương trình cân bằng nhiệt được viết là:"))
    _eqs(b, 55)
    b.append(p("nghĩa là nhiệt sinh ra trong dây bằng tổn thất nhiệt đối lưu từ bề mặt "
               "dây. Trong Eq. (7.17), I là dòng chạy qua dây điện trở (tính bằng ampere); "
               "R<sub>W0</sub> là điện trở của dây (tính bằng ohm); A là diện tích truyền "
               "nhiệt [tính bằng (mét)²]; T<sub>W0</sub> là nhiệt độ của dây (°C); "
               "T<sub>F</sub> là nhiệt độ của chất lỏng (°C); U(v<sub>0</sub>) là hệ số "
               "truyền nhiệt đối lưu (tính bằng Wm⁻² °C⁻¹)."))
    b.append(p("Về mặt toán học:"))
    _eqs(b, 57)
    b.append(p("trong đó"))
    _eqs(b, 58)
    b.append(p("Ở đây d là kích thước cảm biến (tính bằng mét); k là độ dẫn nhiệt của "
               "chất lỏng (tính bằng Wm⁻¹ °C⁻¹); ρ là khối lượng riêng của chất lỏng "
               "(kg m⁻³); η là độ nhớt của chất lỏng (pascal-giây)."))

    b.append(h4("7.13.3 Đặc tính động", "7.13.3 Dynamic Characteristics"))
    b.append(p("Xét đến động học của hệ thống, ta có thể viết:"))
    b.append(p("Tốc độ vào nhiệt − Tốc độ thoát nhiệt = Tốc độ tăng năng lượng nhiệt."))
    b.append(p("Do đó:"))
    _eqs(b, 56)
    b.append(p("trong đó M là khối lượng phần tử đốt nóng và C là nhiệt dung riêng. Ở "
               "trạng thái cân bằng hay trạng thái ổn định ta có Eq. (7.17)."))
    b.append(p("Với một thay đổi nhỏ ta viết:"))
    _eqs(b, 59, 60, 61, 62)
    b.append(p("trong đó"))
    _eqs(b, 63)
    b.append(p("Thay các biểu thức mới cho I, T<sub>W</sub>, R<sub>W</sub> và U(v) vào "
               "Eq. (7.18), ta được:"))
    _eqs(b, 64)
    b.append(p("Rút gọn lại:"))
    _eqs(b, 65)
    b.append(p("Đặt"))
    _eqs(b, 66)
    b.append(p("ta có:"))
    _eqs(b, 67)
    b.append(p("trong đó"))
    _eqs(b, 68)
    b.append(p("Các dạng hệ số hiệu chỉnh tương ứng là:"))
    _eqs(b, 69, 70)
    b.append(p("Sơ đồ khối của hệ thống nhiệt kế dây nóng được cho trong Hình 7.31."))
    b.append(fig(31, F.fig_f0731()))

    b.append(h4("7.13.4 Nhiệt kế dây nóng loại dòng không đổi và nhiệt độ không đổi",
                "7.13.4 Constant Current and Constant Temperature Type "
                "Hot-Wire Anemometer"))
    b.append(p("Có hai cách bố trí sơ đồ cho nhiệt kế dây nóng:"))
    b.append(p("1. Loại dòng không đổi."))
    b.append(p("2. Loại nhiệt độ không đổi (hay loại R<sub>W</sub> không đổi)."))
    b.append(p("Nhiệt kế dây nóng loại dòng không đổi với mạch cầu đo được cho trong "
               "Hình 7.32. Dòng được giữ cố định ở một giá trị nhất định. Các điện trở "
               "R<sub>1</sub>, R<sub>2</sub> và R<sub>3</sub> có cùng bậc với R<sub>W</sub>. "
               "Giá trị của R<sub>S</sub> lớn. Loại này thường dùng để đo dòng ổn định "
               "hoặc những dao động nhỏ của vận tốc và không phù hợp để đo dòng rối."))
    b.append(fig(32, F.fig_f0732()))
    b.append(p("Nhiệt kế dây nóng loại nhiệt độ không đổi được cho trong Hình 7.33. Ở đây "
               "điện trở R<sub>W</sub> được giữ không đổi nhờ phản hồi. Khi vận tốc tăng, "
               "R<sub>W</sub> giảm, tạo điện áp mất cân bằng. Sự tăng dòng đưa điện trở "
               "trở lại giá trị ban đầu. Phản hồi làm tăng băng thông nên thiết bị cũng "
               "phù hợp để đo dòng rối. Sơ đồ khối của loại nhiệt độ không đổi được cho "
               "trong Hình 7.34."))
    b.append(fig(33, F.fig_f0733()))
    b.append(fig(34, F.fig_f0734()))
    b.append(p("Phân tích sơ đồ khối Hình 7.34 cho:"))
    _eqs(b, 71)
    b.append(p("trong đó"))
    _eqs(b, 72, 73)
    b.append(p("Như vậy hằng số thời gian của hệ thống giảm và hệ thống làm việc nhanh hơn."))

    b.append(h4("7.13.5 So sánh phép đo loại dòng không đổi và nhiệt độ không đổi",
                "7.13.5 Comparison of Constant Current and Constant Temperature "
                "Type Measurements"))
    b.append(p("Nhược điểm của nhiệt kế dây nóng loại dòng không đổi như sau:"))
    b.append(p("1. Dòng phải giữ lớn và khi vận tốc chất lỏng giảm đột ngột có thể làm "
               "cháy dây."))
    b.append(p("2. Với các phép đo động cần có mạch bù riêng."))
    b.append(p("Loại nhiệt độ không đổi khắc phục các vấn đề trên nhờ đưa vòng phản hồi "
               "vào. Tuy nhiên vẫn có các vấn đề khác như mất ổn định và trôi số đọc. Với "
               "thay đổi vận tốc nhỏ, nhiễu phải được xử lý riêng, nếu không phép đo sẽ "
               "bị sai."))

    b.append(h4("Bài toán", "Problems"))
    b.append(h4("Bài toán về lưu lượng kế lỗ khoan", "Problems on Orifice Meter"))
    b.append(p("<b>Bài toán 1.</b> " + PROBLEM_VI[0]))
    b.append(p("<b>Bài toán 2.</b> " + PROBLEM_VI[1]))
    _eqs(b, 74)
    b.append(h4("Bài toán về lưu lượng kế Venturi", "Problems on Venturi Meter"))
    b.append(p("<b>Bài toán 3.</b> " + PROBLEM_VI[2]))
    _eqs(b, 75)
    b.append(p("<b>Bài toán 4.</b> " + PROBLEM_VI[3]))
    b.append(p("<b>Bài toán 5.</b> " + PROBLEM_VI[4]))
    b.append(p("<b>Bài toán 6.</b> " + PROBLEM_VI[5]))
    _eqs(b, 76)
    b.append(p("<b>Bài toán 7.</b> " + PROBLEM_VI[6]))
    b.append(fig(35, F.fig_f0735()))
    b.append(p("<b>Bài toán 8.</b> " + PROBLEM_VI[7]))
    b.append(p("<b>Bài toán 9.</b> " + PROBLEM_VI[8]))
    b.append(p("<b>Bài toán 10.</b> " + PROBLEM_VI[9]))
    _eqs(b, 77)
    b.append(p("<b>Bài toán 11.</b> " + PROBLEM_VI[10]))
    b.append(fig(36, F.fig_f0736()))
    b.append(p("<b>Bài toán 12.</b> " + PROBLEM_VI[11]))
    b.append(fig(37, F.fig_f0737()))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức cho mục đích học tập. Nội dung gốc "
               "© 2011 Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("7.12 Ultrasonic Flowmeter", "7.12 Ultrasonic Flowmeter"))
    b.append(p("The ultrasonic signal is a short burst of sine waves with a frequency "
               "above the audible range of 20 kHz. The typical frequency of an "
               "ultrasonic wave is 10 MHz. Ultrasonic measurement of volume flow rate "
               "is a non-invasive method. There are two types of ultrasonic flowmeters, "
               "namely Doppler shift and transit time. Both methods depend on "
               "transmitting and receiving acoustic energy. Piezoelectric crystals are "
               "used for both functions. In a transmitter, electrical energy in the form "
               "of a short burst of high-frequency voltage is applied to the crystal, "
               "causing it to vibrate. The crystal is in contact with the fluid and the "
               "vibration is communicated to the fluid and propagated through it. The "
               "vibration reaches the receiving crystal, which produces an electric "
               "signal as an output."))

    b.append(h4("7.12.1 Doppler Shift Ultrasonic Flowmeter",
                "7.12.1 Doppler Shift Ultrasonic Flowmeter"))
    b.append(h4("7.12.1.1 Principle of Operation",
                "7.12.1.1 Principle of Operation"))
    b.append(p("A fundamental requirement of this instrument is the presence of "
               "scattering elements within the flowing fluid. Doppler meters will not "
               "work unless sufficient reflecting particles and/or air bubbles are "
               "present. This flowmeter usually employs a clamp-on configuration as "
               "shown in Fig. 7.27."))
    b.append(fig(27, F.fig_f0727()))
    b.append(p("The transmitter propagates an ultrasonic wave of frequency ranging from "
               "0.5 to 10 MHz in the fluid, which is flowing with a uniform velocity v. "
               "The particles or bubbles moving with the same velocity will reflect some "
               "of the energy to the receiver. The reflecting elements cause a frequency "
               "shift between the transmitted and reflected ultrasonic energy. The "
               "frequency is measured and it is calibrated in terms of flow velocity."))
    b.append(p("The flow velocity (v) is given by:"))
    _eqs(b, 47)
    b.append(p("where f<sub>t</sub> is the frequency of the transmitted ultrasonic wave; "
               "f<sub>r</sub> is the frequency of the received ultrasonic wave; c is the "
               "velocity of sound in the fluid being measured; θ is the angle of "
               "incidence which the reflected ultrasonic wave also makes with the axis "
               "of the flow in the pipe."))
    b.append(p("Both the transmitters and receivers are made with piezoelectric "
               "oscillator technology. The Doppler shift flowmeter is relatively "
               "inexpensive. The measurement accuracy depends on the flow profile, the "
               "constancy of pipe wall thickness, the number and size of the reflecting "
               "particles, and the accuracy with which the velocity of sound in the "
               "fluid is known. Accurate measurement can only be achieved by carefully "
               "calibrating the instrument in each particular flow measurement "
               "application. Recently, the Doppler shift ultrasonic flowmeter has been "
               "developed with the transmitter and receiver flush in the inner surface "
               "of the pipe. In this, the problem of variable pipe thickness can be "
               "avoided. However, we must note the following points while measuring the "
               "fluid velocity by a shift flowmeter with clamp-on design:"))
    b.append(p("1. Dependence of ‘c’, the velocity of sound in the fluid, causes "
               "compensating changes in cos θ."))
    b.append(p("2. For such a design ‘θ’ is the transducer wedge angle and ‘c’ is the "
               "propagation velocity of the wave in the wedge material."))

    b.append(h4("7.12.2 Transit Time Ultrasonic Flowmeter",
                "7.12.2 Transit Time Ultrasonic Flowmeter"))
    b.append(p("The transit time ultrasonic flowmeter is designed for measuring the "
               "volume flow rate in clean liquid. It consists of a pair of ultrasonic "
               "transducers mounted along an axis aligned at an angle θ with respect to "
               "the fluid flow axis. A transit time ultrasonic flowmeter is shown in "
               "Fig. 7.28. Each transducer consists of a transmitter–receiver pair. The "
               "transmitter emits ultrasonic energy which travels across to the receiver "
               "on the other side of the pipe. Fluid flowing through the pipe causes a "
               "time difference between the transit times of the beams travelling "
               "upstream and downstream, and measurement of the difference of time of "
               "travel gives the flow velocity. Typically the time difference is 100 ns "
               "in a total transit time of 100 μs."))
    b.append(fig(28, F.fig_f0728()))

    b.append(h4("7.12.3 Methods of Measuring Time Shift",
                "7.12.3 Methods of Measuring Time Shift"))
    b.append(p("There are three different methods of time shift and they are:"))
    b.append(p("1. Direct measurement."))
    b.append(p("2. Conversion to phase change."))
    b.append(p("3. Conversion to frequency change."))
    b.append(p("The third method is attractive since it does not need to measure the "
               "speed of sound in the measured fluid. The method also multiplexes the "
               "transmitting and receiving functions so that the same transducer can be "
               "used both as transmitter and receiver."))
    b.append(p("The forward and reverse transit time across the pipe, t<sub>f</sub> and "
               "t<sub>r</sub>, are given by:"))
    _eqs(b, 48, 49)
    b.append(p("where c is the velocity of sound in the fluid; v is the velocity of the "
               "fluid; l is the distance between the ultrasonic transmitter and "
               "receiver; θ is the angle between the ultrasonic beam and the axis of "
               "the fluid flow."))
    b.append(p("The time difference δt is given by:"))
    _eqs(b, 50)
    b.append(p("However, in actual practice the receipt of the pulse is used to trigger "
               "the transmission of the next ultrasonic energy pulses. Thus, the "
               "frequencies of the forward and return pulse trains are given by:"))
    _eqs(b, 51, 52)
    b.append(p("If the two frequency signals are now multiplied together, the resulting "
               "beat frequency is given by:"))
    _eqs(b, 53)
    b.append(p("Therefore:"))
    _eqs(b, 54)
    b.append(p("The two frequencies F<sub>f</sub> and F<sub>r</sub> are mixed in such a "
               "way that the received signal contains the beat frequencies that are "
               "their sum and difference frequency. A fast Fourier transform (FFT) "
               "analysis of this output will lead us to the peak corresponding to the "
               "difference frequency, which is a measure of flow velocity."))
    b.append(p("The transit time measurement scheme is shown in Fig. 7.29. If the pipe "
               "diameter is large, the transit time flowmeter is preferred over the "
               "Doppler shift flowmeter because the transit time is sufficiently large "
               "to be measured with reasonable accuracy, which is ± 0.5%. The instrument "
               "costs more than a Doppler shift flowmeter because of the greater "
               "complexity of the signal conditioning circuit needed to make accurate "
               "transit time measurement."))
    b.append(fig(29, F.fig_f0729()))

    b.append(h4("7.12.4 Advantages of Ultrasonic Flowmeter",
                "7.12.4 Advantages of Ultrasonic Flowmeter"))
    b.append(p("The fluids flowing through the pipe are not necessarily conductive "
               "fluids. It is particularly useful for measuring the flow of corrosive "
               "fluids and slurries. A further advantage over other flowmeters is that "
               "the instrument is one which clamps on externally to existing pipe "
               "rather than being inserted as an integral part of the flow line. "
               "Unlike other flowmeters, the ultrasonic flowmeter can be installed "
               "without pipe cutting or breaking. Therefore, it has an enormous cost "
               "advantage. Its clamp-on mode of operation has a significant safety "
               "advantage in avoiding the possibility of personnel installing "
               "flowmeters coming into contact with hazardous fluid such as toxic, "
               "radioactive, flammable ones. Also any contamination of the fluid being "
               "measured can be easily avoided. Ultrasonic flowmeters have been used "
               "mainly for liquids but are now being used for gases too."))

    b.append(h4("7.12.5 Disadvantages", "7.12.5 Disadvantages"))
    b.append(p("The ultrasonic flowmeter is sensitive to the velocity profile of the "
               "flow. It will give different readings for axisystemetic profiles of "
               "different shape but with identical average velocity. If we assume the "
               "meter co-efficient to be ‘1’ for a uniform profile, this would drop to "
               "0.75 for laminar flow and it will vary between 0.93 and 0.96 for "
               "turbulent flows."))

    b.append(h4("7.13 Hot-Wire Anemometer", "7.13 Hot-Wire Anemometer"))
    b.append(h4("7.13.1 Principle of Operation", "7.13.1 Principle of Operation"))
    b.append(p("It is based on the principle of heat transfer by convection between the "
               "resistance wire and the flowing fluid. The wire is kept at a temperature "
               "much higher than the surrounding temperature and hence the name "
               "‘hot-wire’. It is capable of measuring average velocity and turbulent "
               "flow of the fluid."))

    b.append(h4("7.13.2 Element Used", "7.13.2 Element Used"))
    b.append(p("The hot-wire filament is usually a fine wire of platinum or tungsten."))
    b.append(p("The typical dimensions are:"))
    b.append(p("1. Diameter: 5 μm−300 μm"))
    b.append(p("2. Length: 1 mm−10 mm"))
    b.append(p("Care needs to be taken so that loss of heat energy due to conduction or "
               "radiation is minimised. The element is thus jacketed and placed inside "
               "the pipe with the help of a fork type support as shown in Fig. 7.30."))
    b.append(fig(30, F.fig_f0730()))
    b.append(p("At equilibrium, the heat balance equation can be written as:"))
    _eqs(b, 55)
    b.append(p("that is, the heat generated in the wire is equal to the convective loss "
               "of heat from its surface. In Eq. (7.17), I is the current flowing through "
               "the resistance wire (in ampere); R<sub>W0</sub> is the resistance of the "
               "wire (in ohm); A is the heat transfer area [in (metre)<sup>2</sup>]; "
               "T<sub>W0</sub> is the temperature of the wire (°C); T<sub>F</sub> is the "
               "temperature of the fluid (°C); U(v<sub>0</sub>) is the convective heat "
               "transfer coefficient (in Wm<sup>−2</sup> °C<sup>−1</sup>)."))
    b.append(p("Mathematically:"))
    _eqs(b, 57)
    b.append(p("where"))
    _eqs(b, 58)
    b.append(p("Here d is the sensor dimensions (in metre); k is the thermal conductivity "
               "of the fluid (in Wm<sup>−1</sup> °C<sup>−1</sup>); ρ is the fluid density "
               "(in kg m<sup>−3</sup>); η is the fluid viscosity (pascal-second)."))

    b.append(h4("7.13.3 Dynamic Characteristics", "7.13.3 Dynamic Characteristics"))
    b.append(p("Taking into account the dynamics of the system, we can write:"))
    b.append(p("Rate of heat input − Rate of heat dissipation = Rate of rise of heat "
               "energy."))
    b.append(p("We can write:"))
    _eqs(b, 56)
    b.append(p("where M is the mass of the heating element and C is the specific heat. At "
               "equilibrium or steady state we have Eq. (7.17)."))
    b.append(p("For an incremental change we can write:"))
    _eqs(b, 59, 60, 61, 62)
    b.append(p("where"))
    _eqs(b, 63)
    b.append(p("Substituting the new expressions for I, T<sub>W</sub>, R<sub>W</sub> and "
               "U(v) in Eq. (7.18), we get:"))
    _eqs(b, 64)
    b.append(p("Simplifying we get:"))
    _eqs(b, 65)
    b.append(p("Putting"))
    _eqs(b, 66)
    b.append(p("we have:"))
    _eqs(b, 67)
    b.append(p("where"))
    _eqs(b, 68)
    b.append(p("The corresponding corrected co-efficients are:"))
    _eqs(b, 69, 70)
    b.append(p("The block diagram representation of the hot-wire anemometer system is "
               "given in Fig. 7.31."))
    b.append(fig(31, F.fig_f0731()))

    b.append(h4("7.13.4 Constant Current and Constant Temperature Type "
                "Hot-Wire Anemometer",
                "7.13.4 Constant Current and Constant Temperature Type "
                "Hot-Wire Anemometer"))
    b.append(p("There are two types of schematic arrangements for hot-wire anemometers:"))
    b.append(p("1. Constant current type."))
    b.append(p("2. Constant temperature type (or constant R<sub>W</sub> type)."))
    b.append(p("A constant current type hot-wire anemometer with measuring bridge "
               "circuit is shown in Fig. 7.32. The current is kept fixed at a certain "
               "value. The resistances R<sub>1</sub>, R<sub>2</sub> and R<sub>3</sub> are "
               "of the same order as R<sub>W</sub>. The value of R<sub>S</sub> is high. "
               "It is generally used to measure steady flow or low fluctuations in the "
               "velocity. It is not good for turbulent flow measurements."))
    b.append(fig(32, F.fig_f0732()))
    b.append(p("A constant temperature type hot-wire anemometer is shown in Fig. 7.33. "
               "Here it keeps the resistance R<sub>W</sub> constant by incorporating "
               "feedback. As the velocity increases, R<sub>W</sub> decreases, thereby "
               "creating an unbalanced voltage. The increase of current brings back the "
               "resistance to the initial value. The feedback increases the bandwidth "
               "and therefore it is suitable for turbulent flow measurements also. The "
               "block diagram representation of constant temperature type is shown in "
               "Fig. 7.34."))
    b.append(fig(33, F.fig_f0733()))
    b.append(fig(34, F.fig_f0734()))
    b.append(p("Analysis of the block diagram of Fig. 7.34 gives:"))
    _eqs(b, 71)
    b.append(p("where"))
    _eqs(b, 72, 73)
    b.append(p("Thus, we see that the time constant of the system reduces and the system "
               "becomes faster."))

    b.append(h4("7.13.5 Comparison of Constant Current and Constant Temperature "
                "Type Measurements",
                "7.13.5 Comparison of Constant Current and Constant Temperature "
                "Type Measurements"))
    b.append(p("Disadvantages of constant current hot-wire anemometer are as follows:"))
    b.append(p("1. The current has to be kept large and with a sudden drop in fluid "
               "velocity it may lead to burn out of the wire."))
    b.append(p("2. For dynamic measurements separate compensating networks are required."))
    b.append(p("The constant temperature type removes the above problem with the "
               "introduction of a feedback loop. However, there are other problems such "
               "as instability and drift. For small velocity change noise has to be taken "
               "care of separately, otherwise the measurements would be erroneous."))

    b.append(h4("Problems", "Problems"))
    b.append(h4("Problems on Orifice Meter", "Problems on Orifice Meter"))
    b.append(p("<b>Problem 1.</b> " + PROBLEM_EN[0]))
    b.append(p("<b>Problem 2.</b> " + PROBLEM_EN[1]))
    _eqs(b, 74)
    b.append(h4("Problems on Venturi Meter", "Problems on Venturi Meter"))
    b.append(p("<b>Problem 3.</b> " + PROBLEM_EN[2]))
    _eqs(b, 75)
    b.append(p("<b>Problem 4.</b> " + PROBLEM_EN[3]))
    b.append(p("<b>Problem 5.</b> " + PROBLEM_EN[4]))
    b.append(p("<b>Problem 6.</b> " + PROBLEM_EN[5]))
    _eqs(b, 76)
    b.append(p("<b>Problem 7.</b> " + PROBLEM_EN[6]))
    b.append(fig(35, F.fig_f0735()))
    b.append(p("<b>Problem 8.</b> " + PROBLEM_EN[7]))
    b.append(p("<b>Problem 9.</b> " + PROBLEM_EN[8]))
    b.append(p("<b>Problem 10.</b> " + PROBLEM_EN[9]))
    _eqs(b, 77)
    b.append(p("<b>Problem 11.</b> " + PROBLEM_EN[10]))
    b.append(fig(36, F.fig_f0736()))
    b.append(p("<b>Problem 12.</b> " + PROBLEM_EN[11]))
    b.append(fig(37, F.fig_f0737()))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 Wiley India "
               "Pvt. Ltd.</i>"))
    return "".join(b)
