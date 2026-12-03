# -*- coding: utf-8 -*-
"""FII Unit 18B - Smart Sensors, sections 18.5-18.8."""
from fii_common import h4, p


def body_vi():
    b = []

    b.append(h4("18.5 Tự kiểm tra cảm biến thông minh",
                "18.5 Self-Testing of Smart Sensors"))
    b.append(p("Khi cảm biến ra khỏi nhà máy sản xuất, cần kiểm tra các thông số "
               "kĩ thuật đã được quy định trước khi tiến hành phát triển. Năng lực "
               "tự kiểm tra chức năng của cảm biến là rất mong muốn. Những phát "
               "triển gần đây trong lĩnh vực cảm biến thông minh đang dẫn tới cảm "
               "biến có một số khả năng chẩn đoán hạn chế. Về cơ bản, đây là khả "
               "năng của cảm biến tự xác định xem nó có đang hoạt động bình thường "
               "hay không. Hỏng hóc hoàn toàn thường được người dùng phát hiện vì "
               "đầu ra, dòng hoặc áp, giảm xuống dưới thông số vận hành quy định. "
               "Trong nhiều trường hợp cảm biến có thể không thực hiện đúng chức "
               "năng nhưng vẫn cho đầu ra hợp lí. Khi đó cần bảo đảm chất tin cậy "
               "phức tạp hơn. Ví dụ, đặc tính nhiễu, chẳng hạn mật độ công suất phổ, "
               "có thể liên quan đến tính chất vật lí của phần tử cảm biến đang "
               "thay đổi và ảnh hưởng đến hoạt động của nó, vì thế có thể dùng để "
               "cung cấp thông tin chẩn đoán. Người ta đã báo cáo mức tự kiểm tra "
               "đáng kể trên một vi gia tốc kế thông minh, trong đó hiệu năng cơ "
               "khí cơ bản có thể được thử thường xuyên và nhờ đó chẩn đoán các "
               "lỗi mang tính thảm họa hoặc lỗi tham số."))
    b.append(p("Độ phức tạp kết cấu ngày càng tăng của các linh kiện điện tử trong "
               "cảm biến thông minh khiến việc kiểm tra trở thành nhiệm vụ đầy "
               "thách thức, đặc biệt trong điều kiện ràng buộc về chất lượng và "
               "chi phí. Động lực của kiểm tra là cho phép phát hiện nhanh sau khi "
               "xảy ra hỏng hóc. Tự kiểm tra tích hợp (Built-in Self-Test, BIST) "
               "là kĩ thuật thiết kế để kiểm tra, trong đó việc kiểm tra được thực "
               "hiện bằng phần cứng tích hợp sẵn. Với cảm biến thông minh có hàng "
               "trăm bóng bán dẫn, phần cứng cần thiết cho việc kiểm tra có thể "
               "được tích hợp trên chip bằng cách dành một tỉ lệ nhỏ diện tích cho "
               "mạch BIST. Theo cách này, BIST là một bước quan trọng hướng tới "
               "việc xem kiểm tra như một trong các chức năng của hệ thống. "
               "Nguyên lí của BIST như sau: bộ điều khiển BIST tạo các mẫu thử, "
               "điều khiển xung nhịp của thiết bị đang được thử (device under test, "
               "DUT), đồng thời thu thập và phân tích các đáp ứng. Có thể khởi "
               "động tự kiểm tra qua một chân duy nhất; kết quả ‘chấp nhận’ hoặc "
               "‘loại bỏ’ được báo hiệu qua chân thứ hai. Tùy chọn, một luồng bit "
               "nối tiếp mang dữ liệu chẩn đoán có thể được cung cấp ở chân thứ "
               "ba có trên chip cảm biến thông minh."))

    b.append(h4("18.6 Đa cảm biến", "18.6 Multisensing"))
    b.append(p("Cảm biến thông minh thường cải thiện hiệu năng bằng cách dùng các "
               "cảm biến khác để giám sát các biến phụ thuộc không mong muốn. Ví "
               "dụ, độ nhạy nhiệt độ của vi cảm biến có thể được bù bằng một diode "
               "được chế tạo trên cùng chip. Cảm biến thông minh cũng có thể loại "
               "bỏ tín hiệu sai ngẫu nhiên thay vì tín hiệu sai có tính hệ thống. "
               "Ví dụ, có thể dùng một mảng gồm các cảm biến giống hệt nhau và "
               "kết hợp với vi điều khiển để tính giá trị trung bình của đầu ra "
               "cảm biến hoặc có thể loại bỏ các chỉ số bất thường. Cách tiếp cận "
               "trước đã được dùng để chế tạo cảm biến pH thông minh với 10 phần "
               "tử cảm biến giống hệt nhau. Cảm biến tích hợp cũng có thể có một "
               "mức năng lực xử lý cao hơn, tức là trí tuệ. Ví dụ, dùng một mảng "
               "vi cảm biến hóa học khác nhau rồi xử lý tín hiệu bằng mạng nơ-ron "
               "nhân tạo đã dẫn đến sự phát triển của mũi điện tử trí tuệ."))

    b.append(h4("18.7 Truyền thông", "18.7 Communication"))
    b.append(p("Các thiết bị hiển thị có thể được bố trí bên trong cảm biến thông "
               "minh. Dạng đơn giản nhất của mạch đọc thường là đầu ra dòng hoặc "
               "áp. Ví dụ, vòng dòng 4 đến 20 mA là một chuẩn phổ biến và cho khả "
               "năng chống nhiễu tốt trong hệ thống thiết bị và đo lường. Cách "
               "thứ hai là dùng điều chế tần số. Ví dụ, vi cảm biến cộng hưởng tạo "
               "tín hiệu đầu ra dao động có thể được đếm hoặc chuyển thành điện áp "
               "bởi mạch được tích hợp trên chip cảm biến. Sau đó tín hiệu có thể "
               "được số hóa trên chip và đầu ra số được nối giao tiếp với hệ "
               "thống bus. Các chức năng này thường được tích hợp trên cảm biến "
               "thông minh. Một yếu tố quan trọng khi quyết định có chế tạo cảm "
               "biến tích hợp hay không là khả năng tương thích của quá trình xử "
               "lí vật liệu cần dùng, đặc biệt là dải nhiệt độ mà các nền công "
               "nghệ hoạt động. CMOS khối tương đối rẻ nhưng bị giới hạn ở dải "
               "nhiệt độ thấp và có thể không phù hợp khi cần một số lớp hoạt tính "
               "vô cơ. Ngược lại, Silicon-on-insulator (SOI) chịu được nhiệt độ "
               "xử lý cao hơn nhưng là công đoạn đắt hơn nhiều."))

    b.append(h4("18.8 Ứng dụng của cảm biến thông minh",
                "18.8 Applications of Smart Sensors"))
    b.append(p("Cảm biến quang thông minh tương đối dễ chế tạo vì công nghệ cảm "
               "biến silicon tương thích với xử lý mạch tích hợp. Cảm biến hình "
               "ảnh charge-coupled device (CCD) có bộ tăng cường hình ảnh tích "
               "hợp cũng đã đạt được một số thành công thương mại. Tuy nhiên, "
               "các cảm biến mảng như vậy đắt tiền. Cảm biến cơ khí thông minh, "
               "chẳng hạn cảm biến áp suất, ban đầu được chế tạo với chi phí tương "
               "đối cao và số lượng thấp. Tuy nhiên, nhu cầu của ngành ô tô trong "
               "việc phát triển vi gia tốc kế chi phí thấp cho túi khí đã thay đổi "
               "tình hình này. Thiết bị Hall effect bằng silicon thông minh đã "
               "được chế tạo với độ lệch gốc tích hợp cho điện áp null và bù nhiệt "
               "độ bên trong. Có lẽ sự phát triển đáng giá nhất trong lĩnh vực cảm "
               "biến thông minh sẽ nằm ở cảm biến hóa học và sinh học. Theo "
               "truyền thống, cảm biến hóa học gặp nhiều vấn đề như trôi thông số "
               "độ lệch gốc, suy giảm độ nhạy do nhiễm độc hoặc lão hóa, và nhiễu "
               "từ độ ẩm cùng các loài hóa học khác. Việc thiết kế và tích hợp "
               "thuật toán xử lý trí tuệ trong vi cảm biến (bio) hóa học có thể "
               "khắc phục những thiếu hụt này và sẽ tạo ra các thị trường lớn "
               "trong những lĩnh vực như giám sát môi trường và chẩn đoán y tế."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("18.5 Self-Testing of Smart Sensors",
                "18.5 Self-Testing of Smart Sensors"))
    b.append(p("When the sensors are coming out from the manufacturing unit, it is "
               "necessary to check their specifications which are prescribed before "
               "the development process. The ability of a sensor to test its "
               "functionality is highly desirable. Recent developments in the field "
               "of smart sensors are leading to sensors with some limited diagnostic "
               "capability. This is basically an ability of a sensor to determine "
               "whether it is functioning normally. A complete failure would usually "
               "be detected by the user as the output, either current or voltage, "
               "falls below its operating specification. In many cases a sensor can "
               "fail to perform adequately but provide a reasonable output. In these "
               "cases more sophisticated quality assurance is necessary. For instance, "
               "a noise characteristic (e.g., power spectral density) may be related "
               "to the physical property of the sensing element that is changing and "
               "affecting its performance and can thus be used to provide diagnostic "
               "information. A significant level of self-testing has been reported on "
               "a smart micro accelerometer in which the basic mechanical performance "
               "can be tested routinely and thus diagnosed for faults that are either "
               "catastrophic or parametric."))
    b.append(p("The increasing structural complexity of electronic components in "
               "smart sensor makes testing a challenging task, particularly under the "
               "constraints of quality and cost. The motivation for test is to allow "
               "rapid detection after failure. Built-in Self-Test (BIST) is a design "
               "for test technique in which testing is accomplished through built-in "
               "hardware. For smart sensors with hundreds of transistors the hardware "
               "required for testing can be integrated on the chip by dedicating a "
               "small percentage for the BIST circuit. In this way BIST represents an "
               "important step towards regarding the test as one of the system "
               "functions. The principle of BIST is as follows: A BIST controller "
               "generates the test patterns, controls the device under test (DUT) "
               "clock, and collects and analyses the responses. The self-test can be "
               "initiated over a single pin; the result (‘accept’ or ‘reject’) can be "
               "signaled via a second pin. Optionally a serial bit stream with "
               "diagnostic data may be provided at a third pin available in the smart "
               "sensor chip."))

    b.append(h4("18.6 Multisensing", "18.6 Multisensing"))
    b.append(p("Smart sensors often improve their performance through the use of other "
               "sensors to monitor undesirable dependent variables. For example, the "
               "temperature sensitivity of a micro sensor could be compensated by a "
               "diode which is fabricated on the same chip. A smart sensor can also "
               "eliminate spurious rather than systematic erroneous signals. For "
               "instance, an array of identical sensors can be employed and coupled "
               "to a microcontroller which calculates the average sensor output or "
               "perhaps discards any anomalous readings. The former approach has been "
               "adopted to make a smart pH sensor with 10 identical sensing elements. "
               "Integrated sensors may also have some higher level of processing "
               "capability (i.e., intelligence). For example, the use of an array of "
               "dissimilar chemical micro sensors and subsequently processing the "
               "signal by an artificial neural network has led to the development of "
               "an intelligent electronic nose."))

    b.append(h4("18.7 Communication", "18.7 Communication"))
    b.append(p("The display devices may be accommodated in a smart sensor. The "
               "simplest form of the read-out circuitry is often a current or voltage "
               "output. For example, the 4 to 20 mA current loop is a common standard "
               "and provides good immunity to noise in instrumentation and "
               "measurement systems. A second approach is to use frequency "
               "modulation. For example, resonant micro sensors produce an oscillatory "
               "output signal which can be either counted or converted to a voltage by "
               "a circuit integrated onto the sensor chip. The signal can then be "
               "digitalised on the chip, and the digital output interfaced to a bus "
               "system. These functions are commonly integrated onto a smart sensor. "
               "One important consideration when deciding whether to fabricate an "
               "integrated sensor is the compatibility of the materials’ processing "
               "required, in particular the temperature range over which the "
               "technology bases operate. Bulk CMOS is relatively inexpensive but is "
               "limited to a low temperature range and may be unsuitable when some "
               "inorganic active layers are required. In contrast, Silicon-on-insulator "
               "(SOI) can withstand a higher processing temperature but is a much more "
               "expensive process."))

    b.append(h4("18.8 Applications of Smart Sensors",
                "18.8 Applications of Smart Sensors"))
    b.append(p("Smart optical sensors are relatively easy to make because the silicon "
               "sensor technology is compatible with the IC processing. "
               "Charge-coupled device (CCD) image sensors with integrated image "
               "intensifiers have also got some commercial success. Such array sensors "
               "are, however, expensive. Smart mechanical sensors, such as pressure "
               "sensors, were initially fabricated at a relatively high cost and in "
               "low volumes. However, the need of the automotive industry to develop "
               "low-cost micro accelerometers for air bags has changed this situation. "
               "Smart silicon Hall effect devices have been fabricated which include "
               "a built-in offset for the null voltage and internal temperature "
               "compensation. Perhaps the most rewarding development in the field of "
               "smart sensors will be in chemical and biological sensing. "
               "Traditionally, chemical sensors suffer from various problems, such as "
               "drift in any offset parameters, degradation of sensitivity due to "
               "poisoning or aging, and interference from humidity and other chemical "
               "species. The design and integration of intelligent processing "
               "algorithms in (bio) chemical micro sensors could overcome these "
               "deficiencies and would create large markets in fields such as "
               "environmental monitoring and medical diagnostics."))
    return "".join(b)
