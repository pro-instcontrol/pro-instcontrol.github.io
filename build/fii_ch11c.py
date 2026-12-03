# -*- coding: utf-8 -*-
"""FII Unit 11, part C — §§11.5.2–11.6.2, bilingual EN/VI prose."""
from fii_common import h4, p, ol, eq, fig

import fiifig11 as F


def body_vi():
    b = []

    b.append(h4("11.5.2 Ưu điểm", "11.5.2 Advantages"))
    b.append(p("Phương pháp này có các ưu điểm sau:"))
    b.append(ol([
        "Dễ dàng định hướng và hội tụ một chùm tia siêu âm vì sự nhiễu xạ của "
        "các sóng này rất nhỏ do bước sóng ngắn.",
        "Sóng siêu âm có thể đi qua kim loại dễ dàng. Điều này giúp lắp đặt hệ "
        "thống đo bên ngoài hệ thống và dẫn đến sự phát triển của cảm biến "
        "không xâm lấn.",
    ]))

    b.append(h4("11.6 Ứng dụng đặc biệt", "11.6 Special Application"))
    b.append(p("Cảm biến siêu âm có nhiều ứng dụng trong thiết bị y sinh, và một "
               "số ứng dụng trong đó sẽ được thảo luận trong phần này."))

    b.append(h4("11.6.1 Xác định huyết áp",
                "11.6.1 Determination of Blood Pressure"))
    b.append(p("Sơ đồ đo sử dụng cảm biến Doppler để phát hiện chuyển động của "
               "thành mạch máu ở các trạng thái tắc nghẽn khác nhau. Hai tinh thể "
               "siêu âm nhỏ (8 MHz) được dùng làm bộ phát và bộ thu. Tín hiệu phát "
               "từ thiết bị siêu âm Doppler được hội tụ vào thành mạch và dòng "
               "máu. Tín hiệu phản xạ được phát hiện và giải mã. Hiệu số giữa tín "
               "hiệu phát và tín hiệu thu nằm trong dải tần 40–500 Hz và tỉ lệ với "
               "vận tốc chuyển động của thành mạch và vận tốc dòng máu. Khi áp "
               "suất băng cao hơn áp suất tâm trương nhưng thấp hơn áp suất tâm "
               "thu, mạch máu mở và đóng sau mỗi nhịp tim vì áp suất trong động "
               "mạch cũng dao động dưới và trên áp suất băng ngoài. Việc mở và "
               "đóng được hệ thống siêu âm xác định. Khi áp suất tiếp tục tăng, "
               "khoảng thời gian giữa các lần mở và đóng ngắn lại và chỉ số đọc "
               "cho biết áp suất tâm thu. Ngược lại, khi giảm áp suất trong băng, "
               "áp suất tâm trương được ghi nhận. Ưu điểm của sơ đồ này là có thể "
               "dùng cho trẻ sơ sinh và hoạt động tốt trong môi trường nhiều "
               "nhiễu. Nhược điểm chính là chuyển động của cơ thể làm thay đổi "
               "đường truyền siêu âm giữa cảm biến và mạch máu."))
    b.append(fig(12, F.fig_f1112()))

    b.append(h4("11.6.2 Lưu lượng kế máu", "11.6.2 Blood Flowmeter"))
    b.append(p("Phép đo lưu lượng chất lỏng trong ống đã được thảo luận trong "
               "Chương 7. Nguyên lý tương tự được áp dụng ở đây để đo lưu lượng "
               "máu trong động mạch. Như chúng ta đã biết có hai loại phép đo: một "
               "là đo thời gian truyền, còn lại là đo dịch Doppler."))
    b.append(p("Hình 11.13 minh họa các cấu hình bộ chuyển đổi siêu âm khác nhau. "
               "Trong trường hợp (I), đầu dò đo thời gian truyền cần hai bộ "
               "chuyển đổi hướng vào nhau. Chiều dài đường đi giữa chúng là L và "
               "chúng nghiêng so với trục mạch máu một góc θ. Vùng được tô bóng "
               "biểu diễn một xung âm. Đối với đầu dò phát/thu như trong trường "
               "hợp (II), cả hai bộ chuyển đổi đều được đặt cùng một phía. Chúng "
               "có thể được đặt trên da. Vùng giao nhau của chùm tia được tô "
               "bóng. Trong trường hợp (III), có thể dùng thấu kính để hội tụ và "
               "thu hẹp chùm tia. Trường hợp (IV) được dùng cho các thao tác xung. "
               "Trong trường hợp này, bộ chuyển đổi được tải bằng cách lót mặt "
               "sau bằng hỗn hợp bột tungsten trong epoxy. Vùng tô bóng được thể "
               "hiện tại một thời điểm của cổng đo thời gian."))
    b.append(fig(13, F.fig_f1113()))
    b.append(p("Một lưu lượng kế máu Doppler được cho trong Hình 11.14. Đối với "
               "lưu lượng kế Doppler, chúng ta biết rằng:"))
    b.append(eq('f<sub>d</sub>/f<sub>o</sub> = u/c'))
    b.append(fig(14, F.fig_f1114()))
    b.append(p("trong đó f<sub>d</sub> là độ dịch tần Doppler; f<sub>o</sub> là tần "
               "số nguồn; u là vận tốc vật thể phản xạ; c là vận tốc âm thanh. Đối "
               "với lưu lượng kế máu, các hồng cầu đóng vai trò là các hạt tạo "
               "bề mặt phản xạ. Trong cách bố trí như trong hình, sự dịch tần xảy "
               "ra hai lần, một lần giữa nguồn phát và hồng cầu chuyển động, và "
               "lần khác giữa hồng cầu chuyển động và bộ thu:"))
    b.append(eq('f<sub>d</sub>/f<sub>o</sub> = 2u/c'))
    b.append(p("vì c ≫ u. Lấy góc θ là góc giữa chùm âm và trục của mạch máu, "
               "ta được:"))
    b.append(eq('f<sub>d</sub> = 2f<sub>o</sub>u cosθ / c'))
    b.append(p("Như trong hình, sóng siêu âm được truyền tới hồng cầu, và hồng "
               "cầu phản xạ sóng đã dịch Doppler về bộ thu. Tín hiệu tần số vô "
               "tuyến (RF) đã được khuếch đại cộng với tín hiệu sóng mang được "
               "phát hiện và giải điều chế để tạo ra tín hiệu tần số âm thanh."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("11.5.2 Advantages", "11.5.2 Advantages"))
    b.append(p("The advantages of this method are:"))
    b.append(ol([
        "It is easy to direct and focus a beam of ultrasound as diffraction of "
        "these waves is small due to their short wavelength.",
        "Ultrasonic waves can easily pass through metals. This helps in mounting "
        "the measurement system outside the system and it will lead to the "
        "development of non-invasive sensor.",
    ]))

    b.append(h4("11.6 Special Application", "11.6 Special Application"))
    b.append(p("Ultrasonic sensors have wide application in biomedical "
               "instrumentation and some of them will be discussed in this "
               "section."))

    b.append(h4("11.6.1 Determination of Blood Pressure",
                "11.6.1 Determination of Blood Pressure"))
    b.append(p("The measurement scheme employs a Doppler sensor which detects "
               "the motion of the blood vessel walls at various states of "
               "occlusion. Two small ultrasonic crystals (8 MHz) are used as "
               "transmitter and receiver. The transmitted signal from the "
               "Doppler ultrasonic is focused on the vessel wall and the blood. "
               "The reflected signal is detected and decoded. The difference "
               "between the transmitted and received signal is in the frequency "
               "range of 40–500 Hz and is proportional to the velocity of the "
               "wall motion and the blood velocity. When cuff pressure is above "
               "diastolic but below systolic, the vessel opens and closes each "
               "heartbeat as the pressure in the artery also oscillates below "
               "and above the external cuff pressure. The opening and closing "
               "are determined by the ultrasonic system. As pressure is "
               "increased further, the time between opening and closing "
               "decreases and the reading indicates systolic pressure. "
               "Conversely, when we decrease the pressure in the cuff, diastolic "
               "pressure is recorded. The advantages of the scheme are that it "
               "can be used on infants and it works well in high noise "
               "environment. Its main disadvantage is that movements of body "
               "cause changes in the ultrasonic path between sensor and the "
               "blood vessel."))
    b.append(fig(12, F.fig_f1112()))

    b.append(h4("11.6.2 Blood Flowmeter", "11.6.2 Blood Flowmeter"))
    b.append(p("The measurement of flow of liquid in a pipe is discussed in "
               "Chapter 7. The same principle is applied here for the measurement "
               "of flow of blood in artery. As we know there are two types of "
               "measurement: one is measurement of transit time and other one is "
               "Doppler shift."))
    b.append(p("Figure 11.13 illustrates the various ultrasonic transducer "
               "configurations. For case (I), the transit time probe requires "
               "two transducers facing each other. The path length between them "
               "is L and they are inclined to the vessel axis at an angle θ. The "
               "shaded region is representing an acoustic pulse. For "
               "transmitter/receiver probe as in case (II) both the transducers "
               "are placed on the same side. They can be placed on the skin. The "
               "beam intersection region is shaded. For case (III), a lens can "
               "be used to focus and narrow the beam. Case (IV) is used for "
               "pulse operations. In this case the transducer is loaded by "
               "backing it with a mixture of tungsten powder in epoxy. Shaded "
               "region is shown for a single time of range gating."))
    b.append(fig(13, F.fig_f1113()))
    b.append(p("A Doppler blood flowmeter is shown in Fig. 11.14. For Doppler "
               "flowmeter we know that"))
    b.append(eq('f<sub>d</sub>/f<sub>o</sub> = u/c'))
    b.append(fig(14, F.fig_f1114()))
    b.append(p("where f<sub>d</sub> is the Doppler frequency shift; f<sub>o</sub> "
               "is the source frequency; u is the target velocity; c is the "
               "velocity of sound. For blood flowmeters, the blood cells act as "
               "the particulate matters which form reflecting targets. In the "
               "arrangement as shown in the figure frequency shift occurs twice, "
               "once between transmitting source and moving cell and another "
               "between moving cell and receiver:"))
    b.append(eq('f<sub>d</sub>/f<sub>o</sub> = 2u/c'))
    b.append(p("as c ≫ u. Taking angle θ which is the angle between the beam of "
               "sound and axis of blood vessel we get"))
    b.append(eq('f<sub>d</sub> = 2f<sub>o</sub>u cosθ / c'))
    b.append(p("As in the figure, the ultrasonic waves are transmitted to the "
               "cell which reflects the Doppler shifted wave to the receiver. "
               "The amplified radio frequency (RF) signal plus the carrier "
               "signal is detected and demodulated to produce an audio frequency "
               "signal."))
    return "".join(b)
