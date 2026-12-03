# -*- coding: utf-8 -*-
"""FII Unit 13, part C - sections 13.4.2 to 13.4.7, bilingual EN/VI prose."""
from fii_common import h4, p, fig, ol

import fiifig13 as F


def body_vi():
    b = []

    b.append(h4("13.4.2 Các thành phần của hệ thống sợi quang",
                "13.4.2 Components of Optical Fibre System"))
    b.append(p("Phần trung tâm của hệ thống sợi quang là một cáp dẫn ánh sáng "
               "chứa ít nhất một và thường thì một bó sợi thủy tinh hoặc sợi "
               "nhựa. Ở mỗi đầu, cáp được nối với một cặp bộ chuyển đổi gồm bộ "
               "phát và bộ thu, như thể hiện trong Hình 13.6. Ở phía đầu vào, "
               "bộ chuyển đổi biến tín hiệu ở dạng điện thành ánh sáng."))
    b.append(fig(6, F.fig_f1306()))
    b.append(p("Ở đầu ra, bộ chuyển đổi biến ánh sáng đã truyền qua cáp trở lại "
               "thành dạng điện phù hợp để dùng trong các hệ thống ghi, xử lý "
               "và hiển thị dữ liệu. Hai bộ chuyển đổi này thường được gọi lần "
               "lượt là bộ phát và bộ thu. Cách bố trí nêu trên có phần thay "
               "đổi khi chính sợi cáp được dùng làm cảm biến. Khi đó, ánh sáng "
               "đưa vào cáp đến trực tiếp từ một nguồn sáng chứ không phải từ "
               "một tín hiệu điện. Tuy nhiên, vẫn phải dùng các cơ chế sẽ được "
               "mô tả sau để đưa ánh sáng vào trong cáp."))

    b.append(h4("13.4.3 Cáp sợi quang", "13.4.3 Fibre Optic Cable"))
    b.append(p("Cáp sợi quang gồm một lõi hình trụ bên trong được bao quanh bởi "
               "một lớp vỏ bọc hình trụ đồng trục bên ngoài, như thể hiện trong "
               "Hình 13.7. Để có phản xạ toàn phần, chiết suất của vật liệu lõi "
               "được làm lớn hơn chiết suất của vật liệu vỏ bọc, và chiết suất "
               "tương đối ảnh hưởng đến đặc tính truyền ánh sáng dọc theo chiều "
               "dài của cáp. Mức suy hao ánh sáng khi đi dọc cáp thay đổi theo "
               "bước sóng của ánh sáng được truyền. Đặc tính này rất phi tuyến; "
               "đồ thị suy hao theo bước sóng cho thấy một số đỉnh và đáy. Vị trí "
               "của các đỉnh và đáy này thay đổi theo vật liệu chế tạo sợi. Cần "
               "lưu ý rằng các nhà sản xuất sợi quang hiếm khi nhắc đến những "
               "đặc tính suy hao phi tuyến này mà chỉ nêu giá trị suy hao tại "
               "bước sóng thuận lợi nhất. Người dùng nên tuân theo đúng bước "
               "sóng ánh sáng đã được quy định đó."))
    b.append(fig(7, F.fig_f1307()))
    b.append(p("Có hai loại cáp, gọi là đơn chế độ và đa chế độ. Cáp đơn chế độ "
               "có lõi đường kính nhỏ, điển hình là 6 μm, trong khi cáp đa chế "
               "độ có đường kính lớn hơn nhiều, điển hình từ 50 μm đến 200 μm. "
               "Thủy tinh và nhựa được dùng với tỉ lệ khác nhau để chế tạo các "
               "dạng cáp khác nhau. Một lựa chọn là dùng các loại sợi thủy tinh "
               "khác nhau cho cả lõi lẫn vỏ bọc. Một lựa chọn khác, rẻ hơn, là "
               "lõi bằng sợi thủy tinh và vỏ bọc bằng nhựa; cách này còn có ưu "
               "điểm là ít giòn hơn so với loại làm hoàn toàn bằng thủy tinh. "
               "Tuy nhiên, cũng có loại cáp làm hoàn toàn bằng nhựa, trong đó "
               "dùng hai loại sợi nhựa có chiết suất khác nhau."))
    b.append(p("Đây là dạng rẻ nhất trong tất cả các loại sợi quang nhưng có "
               "nhược điểm là suy hao lớn, nên không phù hợp để truyền ánh sáng "
               "đi xa. Cáp thường được bảo vệ bằng cách bọc trong cùng loại "
               "vật liệu cách điện và vật liệu giáp bọc được dùng cho cáp đồng. "
               "Lớp bọc này bảo vệ cáp khỏi nhiều môi trường làm việc khắc "
               "nghiệt và khỏi hư hỏng cơ học. Khi được bảo vệ thích hợp, cáp "
               "sợi quang thậm chí còn chịu được ngọn lửa."))

    b.append(h4("13.4.4 Bộ phát sợi quang",
                "13.4.4 Fiber Optic Transmitter"))
    b.append(p("Điốt phát sáng (LED) thường được dùng làm bộ chuyển đổi biến "
               "tín hiệu điện thành ánh sáng và truyền vào cáp. LED đặc biệt "
               "phù hợp cho nhiệm vụ này vì có quan hệ xấp xỉ tuyến tính giữa "
               "dòng vào và đầu ra ánh sáng. Loại LED được chọn phải khớp chặt "
               "với đặc tính suy hao của đường truyền ánh sáng trong cáp và với "
               "đáp ứng phổ của bộ chuyển đổi thu. Một đặc tính quan trọng của "
               "bộ phát là tỉ lệ công suất của nó được đưa vào cáp sợi quang, "
               "quan trọng hơn công suất đầu ra tuyệt đối. Tỉ lệ này được tối "
               "đa hóa bằng cách chế tạo các bộ phát LED có hình dạng đặc biệt, "
               "với thấu kính cầu được tích hợp sẵn trong chip trong quá trình "
               "sản xuất. Kết quả là một chùm sáng gần song song đi vào cáp với "
               "đường kính điển hình 400 μm. Tỉ lệ ánh sáng đi vào cáp sợi quang "
               "cũng phụ thuộc vào chất lượng mặt đầu của cáp và cách mặt đầu "
               "đó được liên kết với bộ phát. Có thể tạo mặt đầu tốt bằng đánh "
               "bóng hoặc cắt tách. Đánh bóng là mài đầu sợi bằng các hợp chất "
               "đánh bóng ngày càng mịn cho đến khi đạt được bề mặt có chất "
               "lượng yêu cầu. Sau đó bộ phát được dán gắn vào."))
    b.append(p("Tỉ lệ ánh sáng truyền vào cáp còn phụ thuộc vào việc căn chỉnh "
               "đúng tâm của cáp với bộ phát. Ảnh hưởng của sự lệch trục phụ "
               "thuộc vào đường kính tương đối của cáp. Hình 13.8 cho thấy ảnh "
               "hưởng của sự lệch trục đến tỉ lệ công suất truyền vào cáp trong "
               "các trường hợp đường kính cáp lớn hơn, bằng và nhỏ hơn đường "
               "kính chùm sáng. Điều này cho thấy có thể chấp nhận một mức độ "
               "lệch trục nhất định, trừ khi đường kính chùm sáng và đường kính "
               "cáp bằng nhau. Chi phí để căn chỉnh chính xác bộ phát và cáp "
               "rất cao, vì đòi hỏi LED phải được định vị chính xác trong vỏ, "
               "sợi phải được định vị chính xác trong đầu nối và vỏ phải được "
               "căn chỉnh chính xác với đầu nối. Vì vậy, có thể tiết kiệm đáng "
               "kể chi phí nếu cho phép một mức độ lệch trục nhất định trong "
               "thông số kỹ thuật của cáp."))
    b.append(fig(8, F.fig_f1308()))

    b.append(h4("13.4.5 Bộ thu sợi quang", "13.4.5 Fibre Optic Receiver"))
    b.append(p("Thiết bị dùng để chuyển tín hiệu từ ánh sáng trở lại dạng điện "
               "thường là diốt PIN hoặc phototransistor. Phototransistor có độ "
               "nhạy tốt nhưng băng thông thấp. Mặt khác, diốt PIN có băng "
               "thông rộng hơn nhiều nhưng độ nhạy thấp hơn. Nếu cần cả băng "
               "thông cao lẫn độ nhạy cao, người ta dùng các photodiode tuyết "
               "lã (avalanche photodiode) đặc biệt, nhưng điều này sẽ làm tăng "
               "chi phí của bộ phát. Các lưu ý về tổn hao tại giao diện giữa cáp "
               "và bộ thu cũng áp dụng cho bộ phát, và cả đánh bóng lẫn cắt "
               "tách đều được dùng để chuẩn bị đầu sợi. Điện áp đầu ra từ bộ "
               "thu rất nhỏ nên luôn cần khuếch đại. Bộ khuếch đại có nhiễu "
               "thấp, hệ số khuếch đại cao là giải pháp duy nhất."))

    b.append(h4("13.4.6 Đặc tính truyền dẫn",
                "13.4.6 Transmission Characteristics"))
    b.append(p("Sợi chỉ số bậc thang đơn chế độ có cơ chế truyền dẫn rất đơn "
               "giản vì lõi có đường kính rất nhỏ và ánh sáng chỉ đi theo đường "
               "thẳng dọc theo sợi. Loại sợi này chỉ duy trì được một chế độ "
               "truyền và cần nguồn sáng laser kết hợp. Mặt khác, sợi chỉ số "
               "bậc thang đa chế độ có đặc tính truyền dẫn khá phức tạp do đường "
               "kính lõi tương đối lớn. Nhiều chế độ có thể truyền trong sợi đa "
               "chế độ; nhờ lõi lớn hơn mà việc đưa công suất quang vào sợi và "
               "nối hai hay nhiều sợi với nhau cũng dễ dàng hơn. Hơn nữa, có "
               "thể dùng nguồn LED thông thường để đưa ánh sáng vào. Dù bộ phát "
               "được thiết kế để tối đa hóa lượng ánh sáng đi vào cáp theo "
               "hướng song song với chiều dài của cáp, một phần ánh sáng vẫn "
               "không tránh khỏi đi vào cáp đa chế độ ở các góc khác. Ánh sáng "
               "vào cáp đa chế độ ở góc bất kỳ không vuông góc với mặt đầu sẽ bị "
               "khúc xạ trong lõi rồi được phản xạ toàn phần. Sau đó nó đi theo "
               "đường thẳng cho đến khi gặp ranh giới giữa vật liệu lõi và vật "
               "liệu vỏ bọc. Tại ranh giới này, một phần ánh sáng được phản xạ "
               "trở lại lõi và một phần bị khúc xạ vào vỏ bọc. Sợi chỉ số phân "
               "bố dần đa chế độ có lõi với chiết suất không đồng nhất. Các sợi "
               "này được đặc trưng bởi đường đi cong của tia sáng, mang lại một "
               "số ưu điểm nhưng đắt hơn loại chỉ số bậc thang."))

    b.append(h4("13.4.7 Cảm biến sợi quang", "13.4.7 Fibre Optic Sensors"))
    b.append(p("Nguyên lý hoạt động của cảm biến sợi quang là chuyển đại lượng "
               "vật cần đo thành sự thay đổi của một hoặc nhiều thông số của "
               "chùm sáng. Các thông số ánh sáng có thể bị điều chế là một hoặc "
               "nhiều thông số sau:"))
    b.append(ol([
        "Cường độ.",
        "Pha.",
        "Độ phân cực.",
        "Bước sóng.",
        "Thời gian truyền.",
    ]))
    b.append(p("Cảm biến sợi quang thường dùng cáp thủy tinh hoặc nhựa, hoặc cáp "
               "làm hoàn toàn bằng nhựa. Loại làm hoàn toàn bằng thủy tinh dễ vỡ "
               "và đắt tiền vì tính giòn của nó. Cáp nhựa có ưu điểm riêng trong "
               "ứng dụng cảm biến vì rẻ và có đường kính tương đối lớn từ 0,5 "
               "đến 1,0 mm, giúp việc kết nối với bộ phát và bộ thu dễ dàng. "
               "Chi phí của chính sợi cáp không đáng kể trong các ứng dụng cảm "
               "biến, vì chi phí tổng của cảm biến chủ yếu do bộ phát và bộ thu "
               "quyết định. Cảm biến sợi quang thường có tuổi thọ dài. Ví dụ, "
               "tuổi thọ dự kiến của công tắc sợi quang phản xạ được nêu là 10 "
               "triệu lần thao tác. Nếu được hiệu chuẩn đúng, độ chính xác của "
               "chúng cũng vào khoảng ±1% của giá trị đầu thang đo đối với cảm "
               "biến áp suất sợi quang. Tuy nhiên, dù có những ưu điểm rõ rệt "
               "này, việc sử dụng trong công nghiệp hiện vẫn còn khá hạn chế."))
    b.append(p("Có hai loại chính của cảm biến sợi quang: cảm biến nội tại và "
               "cảm biến ngoại tại. Ở cảm biến nội tại, chính cáp sợi quang là "
               "cảm biến, còn ở cảm biến ngoại tại, cáp sợi quang chỉ được dùng "
               "để dẫn ánh sáng tới hoặc từ một cảm biến thông thường."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("13.4.2 Components of Optical Fibre System",
                "13.4.2 Components of Optical Fibre System"))
    b.append(p("The central part of a fibre optic system is a light-transmitting "
               "cable containing at least one but more often a bundle of glass "
               "or plastic fibres. This is terminated at each end by a "
               "transducer or transmitter and receiver pair as shown in Fig. "
               "13.6. At the input side, the transducer converts the signal "
               "from the electrical form into light."))
    b.append(fig(6, F.fig_f1306()))
    b.append(p("At the output end, the transducer converts the transmitted light "
               "back into an electrical form suitable for use by data recording, "
               "manipulation, and display systems. These two transducers are "
               "often known as transmitter and receiver, respectively. The "
               "arrangement described above is somewhat modified when the "
               "cable is used directly as a sensor. In that case, the light "
               "launched into the cable comes directly from a light source and "
               "does not originate as an electrical signal. However, the same "
               "mechanisms described later have to be used to get the light "
               "into the cable."))

    b.append(h4("13.4.3 Fibre Optic Cable", "13.4.3 Fibre Optic Cable"))
    b.append(p("Fibre optic cable consists of an inner cylindrical core "
               "surrounded by an outer coaxial cylindrical cladding, as shown "
               "in Fig. 13.7. To get total internal reflection, the refractive "
               "index of the inner material is made greater than that of the "
               "outer material, and the relative refractive index affects the "
               "transmission characteristics of light along length of the "
               "cable. The amount of attenuation of light as it travels along "
               "the cable varies with the wavelength of the light transmitted. "
               "This characteristic is very non-linear and a graph of "
               "attenuation against wavelength shows a number of peaks and "
               "troughs. The position of these peaks and troughs varies "
               "according to the material used for the fibres. It should be "
               "noted that fibre manufacturers rarely mention these non-linear "
               "attenuation characteristics and quote the value of attenuation "
               "which occurs at the most favourable wavelength. The user should "
               "adhere to that prescribed wavelength of light."))
    b.append(fig(7, F.fig_f1307()))
    b.append(p("Two forms of cable exist, known as monomode and multimode. "
               "Monomode cables have a small-diameter core, typically 6 μm, "
               "whereas multimode cables have much larger diameter, typically "
               "between 50 μm and 200 μm. Both glass and plastic are used in "
               "different proportions to make various forms of cables. One "
               "option is to use different types of glass fibres for both the "
               "core and the cladding. A second, and cheaper, option is to have "
               "a glass fibre core and a plastic cladding. This has the "
               "additional advantage of being less brittle than the all-glass "
               "version. However, all-plastic cables also exist where two types "
               "of plastic fibres with different refractive indices are used."))
    b.append(p("This is the cheapest form of all optical fibres but it has the "
               "disadvantage of having high attenuation characteristics, making "
               "it unsuitable for the transmission of light over large "
               "distances. Protection is normally given to the cable by "
               "enclosing it in the same types of insulating and armouring "
               "materials that are used for copper cables. It protects the "
               "cable against various hostile operating environments and also "
               "against mechanical damage. When suitably protected, fibre optic "
               "cables can even withstand the flames."))

    b.append(h4("13.4.4 Fiber Optic Transmitter",
                "13.4.4 Fiber Optic Transmitter"))
    b.append(p("The light-emitting diode (LED) is commonly used as the "
               "transducer which converts an electrical signal into light and "
               "transmits it into the cable. The LED is particularly suitable "
               "for this task as it has an approximately linear relationship "
               "between the input current and the light output. The type of LED "
               "chosen must closely match the attenuation characteristics of "
               "the light path through the cable and the spectral response of "
               "the receiving transducer. An important characteristic of the "
               "transmitter is the proportion of its power which is launched "
               "into the fibre optic cable and this is more important than its "
               "absolute output power. This proportion is maximised by making "
               "special-shaped LED transmitters which have a spherical lens "
               "incorporated into the chip during manufacture. This produces an "
               "approximately parallel beam of light into the cable with a "
               "typical diameter of 400 μm. The proportion of light entering "
               "the fibre optic cable is also governed by the quality of the "
               "end face of the cable and the way it is bonded to the "
               "transmitter. A good end face can be produced by either "
               "polishing or cleaving. Polishing involves grinding the fibre "
               "end down with progressively finer polishing compounds until a "
               "surface of the required quality is obtained. The transmitter "
               "is then attached by gluing."))
    b.append(p("The proportion of light transmitted into the cable is also "
               "dependent on the proper alignment of the transmitter with the "
               "centre of the cable. The effect of misalignment depends on the "
               "relative diameters of the cable. Figure 13.8 shows the effect "
               "on the proportion of power transmitted into the cable for the "
               "cases of cable diameter greater than beam diameter, equal to "
               "beam diameter, and less than beam diameter. This shows that "
               "some degree of misalignment can be tolerated except where the "
               "beam and cable diameters are equal. The cost of producing exact "
               "alignment of the transmitter and cable is very high, as it "
               "requires the LED to be exactly aligned in its housing, the "
               "fibre to be exactly aligned in its connector, and the housing "
               "to be exactly aligned with the connector. Therefore, great cost "
               "savings can be achieved wherever some misalignment can be "
               "tolerated in the specification for the cable."))
    b.append(fig(8, F.fig_f1308()))

    b.append(h4("13.4.5 Fibre Optic Receiver",
                "13.4.5 Fibre Optic Receiver"))
    b.append(p("The device used to convert the signal back from light to "
               "electrical form is usually, either a PIN diode or a "
               "phototransistor. Phototransistors have good sensitivity but "
               "low bandwidth. On the other hand, PIN diodes have a much wider "
               "bandwidth but a lower sensitivity. If both high bandwidth and "
               "high sensitivity are required, then special avalanche "
               "photodiodes are used, but it will increase the cost of the "
               "transmitter. The same considerations regarding the losses at "
               "the interface between the cable and receiver apply for the "
               "transmitter, and both polishing and cleaving are used to "
               "prepare the fiber ends. The output voltages from the receiver "
               "are very small and amplification is always necessary. A "
               "low-noise, high-gain amplifier is the only solution."))

    b.append(h4("13.4.6 Transmission Characteristics",
                "13.4.6 Transmission Characteristics"))
    b.append(p("Monomode step index fibres have very simple transmission "
               "mechanism because the core has a very small diameter and light "
               "can only travel in a straight line down it. This type of fibre "
               "can sustain only one mode of propagation and requires coherent "
               "laser light source. On the other hand, multimode step index "
               "fibres have quite complicated transmission characteristics "
               "because of the relatively large diameter of the core. Many "
               "modes can be propagated in multimode fibres, because of larger "
               "core diameter it is also much easier to launch optical power "
               "into the fibre and also to connect two or more fibres together. "
               "Moreover, ordinary LED source can be used to launch light. "
               "While the transmitter is designed to maximise the amount of "
               "light which enters the cable in a direction parallel to its "
               "length, some light will inevitably enter multimode cables at "
               "other angles. Light which enters a multimode cable at any angle "
               "other than normal to the end face will be refracted in the core "
               "and then reflected by total internal reflection. It will then "
               "travel in a straight line until it meets the boundary between "
               "the core and cladding materials. At this boundary, some of the "
               "light will be reflected back into the core and some will be "
               "refracted in the cladding. Multimode graded index fibres have "
               "a core with non-uniform refractive index. These fibres are "
               "characterised by curved ray paths which offer some advantages, "
               "but are more expensive than the step index type."))

    b.append(h4("13.4.7 Fibre Optic Sensors",
                "13.4.7 Fibre Optic Sensors"))
    b.append(p("The basis of operation of fibre optic sensors is the conversion "
               "of the physical quantity measured into a change in one or more "
               "parameters of a light beam. The light parameters that can be "
               "modulated are one or more of the following:"))
    b.append(ol([
        "Intensity.",
        "Phase.",
        "Polarisation.",
        "Wavelength.",
        "Transmission time.",
    ]))
    b.append(p("Fibre optic sensors usually incorporate either glass/plastic "
               "cables or all-plastic cables. All-glass types are fragile and "
               "expensive because of their fragility. Plastic cables have "
               "particular advantages for sensor applications because they are "
               "cheap and have a relatively large diameter of 0.5 to 1.0 mm, "
               "making connection to the transmitter and receiver easy. The "
               "cost of the fibre optic cable itself is insignificant for "
               "sensing applications, as the total cost of the sensor is "
               "dominated by the cost of the transmitter and the receiver. "
               "Fibre optic sensors typically have a long life. For example, "
               "the life expectancy of reflective fibre optic switches is "
               "quoted at 10 million operations. If properly calibrated, their "
               "accuracy is also around ±1% of full-scale reading level for a "
               "fibre optic pressure sensor. However, in spite of these "
               "obvious merits, industrial usage is currently quite low."))
    b.append(p("Two major classes of fibre optic sensor exist, intrinsic sensors "
               "and extrinsic sensors. In intrinsic sensors, the fibre optic "
               "cable itself is the sensor, whereas in extrinsic sensors, the "
               "fibre optic cable is only used to guide light to/from a "
               "conventional sensor."))

    return "".join(b)
