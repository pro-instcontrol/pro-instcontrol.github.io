# -*- coding: utf-8 -*-
"""FII Unit 11, part B — §§11.4–11.5.1, bilingual EN/VI prose."""
from fii_common import h4, p, eq, fig, note, ul, ol, table

import fiifig11 as F
from fii_ch11_data import TABLE111


EQ14 = "Z = P/u"
EQ15 = "W = P × u"
EQ16 = "W = (1/λ)∫<sub>0</sub><sup>λ</sup> W(z) dz"
EQ17 = ("α<sub>R</sub> = W<sub>R</sub>/W<sub>I</sub> = "
        "((Z<sub>2</sub> − Z<sub>1</sub>)/(Z<sub>2</sub> + Z<sub>1</sub>))²")
EQ18 = ("α<sub>T</sub> = W<sub>T</sub>/W<sub>I</sub> = "
        "4Z<sub>1</sub>Z<sub>2</sub>/(Z<sub>2</sub> + Z<sub>1</sub>)²")
EQ19 = "α<sub>R</sub> + α<sub>T</sub> = 1"
EQ20 = "T<sub>R</sub> = 2L/C"

MATERIALS_VI = [
    "Thạch anh (Quartz) = 1.5 × 10⁷",
    "Bari titanat (Barium titanate) = 2.5 × 10⁷",
    "Polyme (PVDF) = 0.4 × 10⁷",
    "Thép (Steel) = 4.7 × 10⁷",
    "Nhôm (Aluminium) = 1.7 × 10⁷",
    "Xương (Bone) = 0.8 × 10⁷",
    "Nước (Water) = 0.15 × 10⁷",
    "Không khí (Air) = 430",
]

MATERIALS_EN = [
    "Quartz = 1.5 × 10⁷",
    "Barium titanate = 2.5 × 10⁷",
    "Polymer (PVDF) = 0.4 × 10⁷",
    "Steel = 4.7 × 10⁷",
    "Aluminium = 1.7 × 10⁷",
    "Bone = 0.8 × 10⁷",
    "Water = 0.15 × 10⁷",
    "Air = 430",
]


def body_vi():
    b = []

    b.append(h4("11.4 Truyền siêu âm", "11.4 Transmission of Ultrasound"))
    b.append(p("Nếu P là áp suất hoặc ứng suất và ẋ = u = x là vận tốc thì trở "
               "kháng đặc trưng được cho bởi"))
    b.append(eq(EQ14))
    b.append(p("và cường độ công suất được cho bởi"))
    b.append(eq(EQ15))

    b.append(h4("11.4.1 Cường độ công suất trung bình",
                "11.4.1 Average Power Intensity"))
    b.append(p("Sơ đồ truyền tín hiệu siêu âm giữa hai môi trường được thể hiện "
               "trong Hình 11.7. Trong hình này Z<sub>1</sub> là trở kháng đặc trưng "
               "của môi trường 1; Z<sub>2</sub> là trở kháng đặc trưng của môi "
               "trường 2;"))
    b.append(fig(7, F.fig_f1107()))
    b.append(p("W<sub>I</sub> là cường độ công suất tới; W<sub>R</sub> là cường độ "
               "công suất phản xạ; W<sub>T</sub> là cường độ công suất truyền qua. "
               "Cường độ công suất được cho bởi"))
    b.append(eq(EQ16))
    b.append(p("W<sub>T</sub> nhỏ hơn cường độ công suất do tinh thể tạo ra do các "
               "tổn thất trong môi trường 1. Hệ số phản xạ α<sub>R</sub> được cho "
               "bởi"))
    b.append(eq(EQ17))
    b.append(p("và hệ số truyền qua α<sub>T</sub> được cho bởi"))
    b.append(eq(EQ18))
    b.append(p("Vì vậy"))
    b.append(eq(EQ19))
    b.append(p("Nếu (Z<sub>2</sub> − Z<sub>1</sub>) lớn thì nhiều cường độ công suất "
               "tới hơn được phản xạ lại."))

    b.append(h4("11.4.2 Trở kháng đặc trưng của một số vật liệu",
                "11.4.2 Characteristic Impedance of Few Materials"))
    b.append(p("Trở kháng đặc trưng của một số vật liệu như sau:"))
    b.append(ul(MATERIALS_VI))
    b.append(p("Bảng 11.1 liệt kê α<sub>R</sub> và α<sub>T</sub> cho một số giao "
               "diện."))
    b.append(table(*TABLE111))
    b.append(note("Như vậy, có thể nói không khí là lựa chọn kém cho việc truyền "
                  "sóng siêu âm vì sự khác biệt về trở kháng đặc trưng giữa không "
                  "khí và các vật liệu khác rất lớn."))
    b.append(p("PVDF được dùng cho các ứng dụng y sinh."))

    b.append(h4("11.5 Đo lường siêu âm", "11.5 Measurement of Ultrasound"))
    b.append(p("Trong phần này, kỹ thuật phản hồi xung để đo siêu âm sẽ được thảo "
               "luận. Sơ đồ đo như vậy được thể hiện trong Hình 11.8. Một tinh thể "
               "áp điện đóng vai trò bộ phát/bộ thu được gắn vào môi trường 1. Trở "
               "kháng đặc trưng của môi trường 1 và 2 phải khác biệt đáng kể. Trước "
               "hết tinh thể đóng vai trò bộ phát và phát ra một xung (do bộ tạo "
               "xung tạo ra) có độ rộng T<sub>W</sub>."))
    b.append(p("Hầu hết năng lượng của xung được phản xạ tại ranh giới giữa môi "
               "trường 1 và 2. Tinh thể lúc này đóng vai trò bộ thu và nhận một "
               "xung. Thời gian để một xung phản xạ là"))
    b.append(eq(EQ20))
    b.append(p("trong đó L là khoảng cách từ giao diện giữa hai môi trường tới "
               "tinh thể; C là vận tốc âm thanh trong môi trường 1. Sóng phản xạ "
               "của tín hiệu siêu âm được thể hiện trong Hình 11.9."))
    b.append(p("Tần số lặp T<sub>R</sub> phải sao cho tất cả các xung phản xạ cần "
               "quan sát đều được ghi nhận trước khi gửi xung thứ hai. Thời gian "
               "truyền T<sub>R</sub> phải lớn hơn nhiều so với độ rộng xung "
               "T<sub>W</sub> để tránh giao thoa giữa xung đi ra và xung tới hoặc "
               "xung phản xạ."))

    b.append(h4("11.5.1 Ứng dụng", "11.5.1 Applications"))
    b.append(p("Phương pháp đã thảo luận ở trên có thể dùng cho các trường hợp đo "
               "lường và phát hiện vết nứt sau:"))
    b.append(ol([
        "Đo mức chất lỏng: Cần lưu ý rằng tinh thể phải được đặt ở đáy và không "
        "được đặt ở trên cùng. Nếu đặt ở trên cùng do có không khí, sẽ không có "
        "sóng nào truyền được, dẫn đến phép đo sai. Sơ đồ đo mức chất lỏng được "
        "thể hiện trong Hình 11.10.",
        "Phát hiện vết nứt: Ở đây vết nứt hoặc khe hở đóng vai trò là môi trường "
        "thứ hai và nhờ đó giúp ta xác định vị trí vết nứt. Siêu âm sẽ được phản "
        "xạ ngược lại về bộ phát/bộ thu nếu trong kim loại có vết nứt hoặc khe "
        "hở. Kỹ thuật phát hiện vết nứt được thể hiện trong Hình 11.11.",
    ]))
    b.append(fig(8, F.fig_f1108()))
    b.append(p("Siêu âm được dùng để đo lưu lượng chất lỏng và đã được thảo luận "
               "chi tiết trong Chương 7."))
    b.append(fig(9, F.fig_f1109()))
    b.append(fig(10, F.fig_f1110()))
    b.append(fig(11, F.fig_f1111()))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("11.4 Transmission of Ultrasound",
                "11.4 Transmission of Ultrasound"))
    b.append(p("If P is the pressure or stress and ẋ = u = x is the velocity then "
               "characteristic impedance is given by"))
    b.append(eq(EQ14))
    b.append(p("and the power intensity is given by"))
    b.append(eq(EQ15))

    b.append(h4("11.4.1 Average Power Intensity",
                "11.4.1 Average Power Intensity"))
    b.append(p("The schematic of transmission of ultrasonic signal in between two "
               "media is shown in Fig. 11.7. In this figure Z<sub>1</sub> is the "
               "characteristic impedance of medium 1; Z<sub>2</sub> is the "
               "characteristic impedance of medium 2;"))
    b.append(fig(7, F.fig_f1107()))
    b.append(p("W<sub>I</sub> is the incident power intensity; W<sub>R</sub> is the "
               "reflected power intensity; W<sub>T</sub> is the transmitted power "
               "intensity. The power intensity is given by"))
    b.append(eq(EQ16))
    b.append(p("W<sub>T</sub> is lesser than the power intensity generated by the "
               "crystal due to losses in the medium 1. Also the reflection "
               "coefficient α<sub>R</sub> is given by"))
    b.append(eq(EQ17))
    b.append(p("and the transmission coefficient α<sub>T</sub> is given by"))
    b.append(eq(EQ18))
    b.append(p("Thus"))
    b.append(eq(EQ19))
    b.append(p("If (Z<sub>2</sub> − Z<sub>1</sub>) is large then more of the "
               "incident power intensity is reflected back."))

    b.append(h4("11.4.2 Characteristic Impedance of Few Materials",
                "11.4.2 Characteristic Impedance of Few Materials"))
    b.append(p("The characteristic impedance of a few materials is as follows:"))
    b.append(ul(MATERIALS_EN))
    b.append(p("Table 11.1 lists α<sub>R</sub> and α<sub>T</sub> for several "
               "interfaces."))
    b.append(table(*TABLE111))
    b.append(note("Thus, we can say that air is a poor choice for the transmission "
                  "of ultrasound waves as the difference of the characteristic "
                  "impedance of air with others is very large."))
    b.append(p("PVDF is used for biomedical applications."))

    b.append(h4("11.5 Measurement of Ultrasound",
                "11.5 Measurement of Ultrasound"))
    b.append(p("In this section a pulse echo technique for measurement of "
               "ultrasound will be discussed. Such a measurement scheme is shown "
               "in Fig. 11.8. A piezoelectric crystal acting as a "
               "transmitter/receiver is attached to medium 1. The characteristic "
               "impedance of medium 1 and 2 must be substantially different. First "
               "the crystal acts as a transmitter and it sends out a pulse "
               "(generated by the pulse generator) of width T<sub>W</sub>."))
    b.append(p("Most of the pulse energy is reflected at the boundary of medium 1 "
               "and 2. The crystal now acts as the receiver and receives a pulse. "
               "The time taken by a reflected pulse is"))
    b.append(eq(EQ20))
    b.append(p("where L is the distance of the interface of the two media from the "
               "crystal; C is the velocity of sound in medium 1. The reflected "
               "wave of the ultrasonic signal is shown in Fig. 11.9."))
    b.append(p("The repetition rate T<sub>R</sub> should be such that all the "
               "reflected pulses of interest have been observed before sending "
               "the second pulse. The transmit time T<sub>R</sub> should be large "
               "compared to the pulse width T<sub>W</sub> to avoid interference "
               "between outgoing pulse and incoming or reflected pulse."))

    b.append(h4("11.5.1 Applications", "11.5.1 Applications"))
    b.append(p("The method discussed above can be used for the following cases of "
               "measurement and crack detection:"))
    b.append(ol([
        "Level measurement: It is to be noted that the crystal must be placed at "
        "the bottom and not at the top. If it is placed at the top due to presence "
        "of air, no wave will be able to propagate, thus giving us erroneous "
        "measurement. A schematic of level measurement of liquid is shown in "
        "Fig. 11.10.",
        "Crack detection: Here crack or gap acts as the second medium and thus "
        "helps us to detect where the crack has taken place. Here the ultrasound "
        "will be reflected back to transmitter/receiver if there is a crack or gap "
        "in the metal. A crack detection technique is shown in Fig. 11.11.",
    ]))
    b.append(fig(8, F.fig_f1108()))
    b.append(p("Ultrasonic are used for measurement of flow of liquid and it was "
               "discussed in detail in Chapter 7."))
    b.append(fig(9, F.fig_f1109()))
    b.append(fig(10, F.fig_f1110()))
    b.append(fig(11, F.fig_f1111()))
    return "".join(b)
