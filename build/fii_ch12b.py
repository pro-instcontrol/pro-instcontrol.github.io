# -*- coding: utf-8 -*-
"""FII Unit 12, part B - sections 12.2.3 to 12.2.9 and Problems, bilingual EN/VI prose."""
from fii_common import h4, p, fig, ul, ol

import fiifig12 as F
from fii_ch12_data import PROBLEM_EN, PROBLEM_VI


def body_vi():
    b = []

    b.append(fig(4, F.fig_f1204()))

    b.append(h4("12.2.3 Đo dòng bằng cảm biến hiệu ứng Hall",
                "12.2.3 Measurement of Current by Hall-Effect Transducers"))
    b.append(p("Nếu cần đo cả dòng xoay chiều lẫn dòng một chiều, có thể dùng "
               "các cảm biến dựa trên hiệu ứng Hall. Trong một cảm biến điển "
               "hình 'vòng hở' (Hình 12.4), dây dẫn mang dòng được luồn qua "
               "'lỗ' của lõi ferit có khe hở, lõi này được dùng để tập trung "
               "trường từ. Cảm biến Hall được đặt trong khe hở. Như ta đã biết, "
               "cảm biến Hall là một chất bán dẫn nhạy từ, cho điện áp ra tỉ lệ "
               "với tích của dòng chạy qua nó (được giữ không đổi) và thành phần "
               "trường từ vuông góc với bề mặt của nó. Nếu giữ dòng không đổi thì "
               "điện áp ra tỉ lệ trực tiếp với trường từ. Tuy nhiên, trường này "
               "lại tỉ lệ với dòng đang được đo. Vì vậy, điện áp ra của thiết bị "
               "có thể được hiệu chuẩn theo dòng cần đo. Cảm biến dòng Hall có "
               "dải đo từ 0 đến 350 A với đáp ứng tần số từ 0 đến 1 kHz."))

    b.append(h4("12.2.4 Bộ chuyển đổi dòng hiệu ứng Hall thương mại",
                "12.2.4 Commercially Available Hall-Effect Current Transducers"))
    b.append(p("Trường từ có thể chính là trường do các electron chảy qua một "
               "dây dẫn tạo ra. Như vậy, có thể chế tạo một cảm biến dòng không "
               "tiếp xúc, trong đó cáp dẫn mang dòng cần đo được luồn qua một lỗ "
               "trong thiết bị cảm biến. Thiết bị có ba cực (Hình 12.5)."))
    b.append(fig(5, F.fig_f1205()))
    b.append(p("Có sẵn cảm biến dòng hiệu ứng Hall tích hợp mạch khuếch đại. "
               "Thông thường khe mở có kích thước 8 mm. Điện áp ra khi không có "
               "dòng nằm ở mức giữa hai điện áp nguồn duy trì chênh lệch 4 đến "
               "8 V. Đáp ứng với dòng khác không tỉ lệ với điện áp cấp và tuyến "
               "tính đến 60 A đối với thiết bị cụ thể này (25 A). Điện áp cảm "
               "biến được đặt vào hai trong ba cực, và điện áp tỉ lệ với dòng "
               "được cảm biến được lấy ra ở cực còn lại."))
    b.append(p("Bộ chuyển đổi dòng có một số ưu điểm:"))
    b.append(ol([
        "Không cần mắc một điện trở (một 'shunt') vào mạch chính.",
        "Điện áp hiện có trên dây cần cảm biến không được nối vào bộ chuyển đổi, "
        "một đặc tính giúp tăng cường an toàn cho thiết bị đo.",
    ]))

    b.append(h4("12.2.5 Dải đo của bộ chuyển đổi dòng",
                "12.2.5 Range of Current Transducer"))
    b.append(p("Dải đo của một bộ chuyển đổi dòng kiểu luồn dây cho trước có thể "
               "được mở rộng lên và xuống bằng cách đấu dây phù hợp. Để mở rộng "
               "dải đo về phía dòng nhỏ hơn, có thể luồn nhiều vòng dây dẫn mang "
               "dòng qua lỗ. Để mở rộng dải đo về phía dòng lớn hơn, có thể dùng "
               "bộ chia dòng, trong đó phần dòng chảy qua một dây song song nhỏ "
               "hơn, còn dây dày hơn mang phần dòng lớn đi qua bộ chuyển đổi."))

    b.append(h4("12.2.6 Bộ chuyển đổi dòng dạng vòng kẹp chẻ",
                "12.2.6 Split Ring Clamp-On Current Transducers"))
    b.append(p("Một biến thể của bộ chuyển đổi dạng vòng dùng cảm biến chẻ được "
               "kẹp vào dây thay vì luồn dây qua cảm biến, cho phép đưa thiết bị "
               "vào trong dụng cụ thử nghiệm mà không phải lắp cố định vào thiết "
               "bị đang thử. Cách này cũng đơn giản hóa việc bổ sung cảm biến "
               "dòng vĩnh viễn vào các mạch hiện có, vì không cần tháo rời chúng "
               "để thực hiện lắp đặt."))

    b.append(h4("12.2.7 Nhân tương tự", "12.2.7 Analog Multiplication"))
    b.append(p("Người ta nhận thấy rằng đối với bộ chuyển đổi dòng, đầu ra tỉ lệ "
               "với cả trường từ đặt vào lẫn điện áp cảm biến đặt vào. Nếu trường "
               "từ được tạo bởi một solenoid, đầu ra của cảm biến tỉ lệ với tích "
               "của dòng chạy qua solenoid và điện áp cảm biến."))

    b.append(h4("12.2.8 Cảm biến công suất", "12.2.8 Power Sensing"))
    b.append(p("Bằng cách cảm biến dòng cấp cho tải và dùng điện áp đặt vào thiết "
               "bị làm điện áp cảm biến, có thể xác định công suất chảy qua thiết "
               "bị. Công suất này (đối với thiết bị một chiều) là tích của dòng "
               "và điện áp. Với tinh chỉnh phù hợp, các thiết bị này có thể được "
               "dùng trong các ứng dụng xoay chiều, nơi chúng có khả năng đọc "
               "công suất thực do thiết bị sinh ra hoặc tiêu thụ."))

    b.append(h4("12.2.9 Cảm biến vị trí và chuyển động",
                "12.2.9 Position and Motion Sensing"))
    b.append(p("Khi được dùng để cảm biến chuyển động cơ khí và công tắc giới hạn "
               "chuyển động, thiết bị hiệu ứng Hall có thể mang lại độ tin cậy "
               "cao hơn trong môi trường khắc nghiệt. Vì không có bộ phận chuyển "
               "động bên trong bộ chuyển đổi hay nam châm, tuổi thọ sử dụng dự "
               "kiến cao hơn nhiều so với công tắc cơ điện. Bộ chuyển đổi và nam "
               "châm có thể được đóng gói vĩnh viễn và hoàn toàn trong một vật "
               "liệu phù hợp."))

    b.append(h4("Bài toán", "Problems"))
    b.append(p("<b>Bài toán 1.</b> " + PROBLEM_VI[0]))
    b.append(p("<b>Bài toán 2.</b> " + PROBLEM_VI[1]))
    b.append(p("<b>Bài toán 3.</b> " + PROBLEM_VI[2]))

    return "".join(b)


def body_en():
    b = []

    b.append(fig(4, F.fig_f1204()))

    b.append(h4("12.2.3 Measurement of Current by Hall-Effect Transducers",
                "12.2.3 Measurement of Current by Hall-Effect Transducers"))
    b.append(p("If both ac and dc are to be measured, sensors based on the Hall "
               "effect can be used. In a typical 'open-loop' sensor (Fig. 12.4), "
               "the current-carrying conductor is passed through the 'hole' in a "
               "gapped ferrite core which is used to concentrate the magnetic "
               "field. The Hall sensor is placed in the gap. As we know, the Hall "
               "sensor is a magneto-sensitive semiconductor that provides an "
               "output voltage proportional to the product of its current (which "
               "is held constant) and the component of magnetic field that is "
               "perpendicular to its surface. If we keep the current constant "
               "then the output voltage will be directly proportional to the "
               "magnetic field. However, this field is proportional to the "
               "current being measured. Therefore, device output voltage can be "
               "calibrated in current that is to be measured. The Hall current "
               "sensor has a range of 0 to 350 A with a frequency response from "
               "0 to 1 kHz."))

    b.append(h4("12.2.4 Commercially Available Hall-Effect Current Transducers",
                "12.2.4 Commercially Available Hall-Effect Current Transducers"))
    b.append(p("The magnetic field may be that provided as a consequence of "
               "electrons flowing through a conductor. It is, thus, possible to "
               "create a non-contacting current sensor in which the conducting "
               "cable with current to be measured is threaded through a hole in "
               "the sensing device. The device has three terminals (Fig. 12.5)."))
    b.append(fig(5, F.fig_f1205()))
    b.append(p("The Hall-effect current sensor with built-in integrated circuit "
               "amplifier is available. Typically the opening is of 8 mm. Zero "
               "current output voltage is midway between the supply voltages "
               "that maintain a 4 to 8 V differential. Non-zero current response "
               "is proportional to the voltage supplied and is linear to 60 A "
               "for this particular (25 A) device. Across two of these is applied "
               "a sensor voltage and from the third is taken a voltage "
               "proportional to the current being sensed."))
    b.append(p("The current transducer has several advantages:"))
    b.append(ol([
        "No resistance (a 'shunt') needs be inserted in the primary circuit.",
        "The voltage present on the line to be sensed is not connected to the "
        "transducer, a characteristic which enhances the safety of measuring "
        "equipment.",
    ]))

    b.append(h4("12.2.5 Range of Current Transducer",
                "12.2.5 Range of Current Transducer"))
    b.append(p("The range of a given feed through transducer may be extended "
               "upward and downward by appropriate wiring. To extend the range "
               "to lower currents, multiple turns of the current-carrying wire "
               "may be made through the opening. To extend the range to higher "
               "currents a current divider may be used, with a portion of the "
               "current carried by a large wire flowing through a smaller "
               "parallel wire with the thicker wire passing through the "
               "transducer."))

    b.append(h4("12.2.6 Split Ring Clamp-On Current Transducers",
                "12.2.6 Split Ring Clamp-On Current Transducers"))
    b.append(p("A variation on the ring transducer uses a split sensor which is "
               "clamped onto the line, rather than threading the line through "
               "the sensor, enabling the device to be included in test equipment "
               "not permanently installed in the device being tested. This also "
               "simplifies the permanent addition of current sensing to existing "
               "circuits as they need not be dismantled to perform the "
               "installation."))

    b.append(h4("12.2.7 Analog Multiplication", "12.2.7 Analog Multiplication"))
    b.append(p("It is observed that for current transducer the output is "
               "proportional to both the applied magnetic field and the applied "
               "sensor voltage. If the magnetic field is applied by a solenoid, "
               "the sensor output is proportional to product of the current "
               "through the solenoid and the sensor voltage."))

    b.append(h4("12.2.8 Power Sensing", "12.2.8 Power Sensing"))
    b.append(p("By sensing the current provided to a load and using the device "
               "applied voltage as a sensor voltage, it is possible to determine "
               "the power flowing through a device. This power (for direct "
               "current devices) is the product of the current and the voltage. "
               "With appropriate refinement, the devices may be applied to "
               "alternating current applications where they are capable of "
               "reading the true power produced or consumed by a device."))

    b.append(h4("12.2.9 Position and Motion Sensing",
                "12.2.9 Position and Motion Sensing"))
    b.append(p("When it is applied to mechanical motion sensing and motion limit "
               "switches, the Hall-effect device can offer enhanced reliability "
               "in extreme environments. As there are no moving parts involved "
               "within the transducer or magnet, there is a far greater useful "
               "life expected than from electro-mechanical switches. The "
               "transducer and magnet may be permanently and completely "
               "encapsulated in an appropriate material."))

    b.append(h4("Problems", "Problems"))
    b.append(p("<b>Problem 1.</b> " + PROBLEM_EN[0]))
    b.append(p("<b>Problem 2.</b> " + PROBLEM_EN[1]))
    b.append(p("<b>Problem 3.</b> " + PROBLEM_EN[2]))

    return "".join(b)
