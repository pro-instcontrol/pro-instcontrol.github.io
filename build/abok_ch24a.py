# -*- coding: utf-8 -*-
"""ABOK Unit 24 — Topic 24, Industrial Networks.

Prose writer A: sections 24.1 through 24.2.2.3 in Vietnamese and English.
Figures 24-1 through 24-6 are inserted at their first prose mentions.
The integration shell supplies the title-page material, sections 24.2.3
onward, the author bios, the source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig24 as F


def body_vi():
    b = []

    b.append(h4("24.1 Phân loại mạng", "24.1 Network Classifications"))
    b.append(p("Có nhiều cách phân loại mạng công nghiệp. Mỗi cách phân loại "
               "có ích cho những ngành, ứng dụng hoặc tổ chức tiêu chuẩn "
               "nhất định."))
    b.append(p("Mạng dùng trong tự động hóa công nghiệp có thể được phân "
               "loại theo loại ứng dụng:"))
    b.append(ul([
        "điều khiển quá trình",
        "vận chuyển vật liệu",
        "điều khiển chuyển động",
        "tự động hóa rời rạc",
    ]))
    b.append(p("Chúng cũng có thể được phân loại theo loại dữ liệu được "
               "truyền:"))
    b.append(ul([
        "dữ liệu BẬT/TẮT biểu diễn bằng bit hoặc chuỗi bit",
        "dữ liệu vô hướng biểu diễn giá trị theo đơn vị kỹ thuật",
        "trao đổi cơ sở dữ liệu nói chung",
    ]))
    b.append(p("Cuối cùng, chúng có thể được phân loại theo cấp độ tự động "
               "hóa:"))
    b.append(ul([
        "cấp cảm biến",
        "cấp hiện trường",
        "cấp điều khiển",
        "cấp thông tin",
    ]))
    b.append(p("Với sự hội tụ của các giao thức mạng và việc một mạng có "
               "nhiều mục đích sử dụng, không cách phân loại nào trong số "
               "đó thực sự hiệu quả. Tuy nhiên, có những mạng được thiết kế "
               "để truyền hiệu quả một số loại dữ liệu tự động hóa công "
               "nghiệp nhất định. Bài thảo luận này dùng bốn tên gọi làm "
               "việc sau:"))
    b.append(ul([
        "dữ liệu cảm biến rời rạc",
        "fieldbus điều khiển quá trình",
        "mạng cấp điều khiển",
        "mạng công nghệ thông tin (IT)",
    ]))

    b.append(h4("24.1.1 Dữ liệu cảm biến rời rạc",
                "24.1.1 Discrete Sensor Data"))
    b.append(p("Các cảm biến rời rạc như công tắc hành trình, công tắc tiệm "
               "cận, công tắc mức và các loại rơ le, cũng như các cơ cấu chấp "
               "hành đơn giản như van điện từ và công tắc tơ động cơ, đều "
               "được biểu diễn bằng một bit dữ liệu nhị phân. Các mạng thiết "
               "kế để phân phối và thu thập dữ liệu tới và từ các thiết bị "
               "này thường có các nút tập trung dữ liệu từ nhiều thiết bị "
               "tại một vị trí: bộ tập trung kết nối mạng (network "
               "connection hub). Việc đấu dây cho các mạng này tập trung "
               "vào giảm chi phí kết nối với thiết bị I/O điều khiển. Thường "
               "thì rất ít hoặc không có điều hòa tín hiệu hay xử lý dữ liệu "
               "nào tại giao diện kết nối mạng. Trong nhiều trường hợp, "
               "kết nối mạng được đơn giản hóa hơn nhờ đầu nối cho dây chế "
               "tạo sẵn cả ở thiết bị lẫn ở bộ tập trung kết nối mạng."))

    b.append(h4("24.1.2 Fieldbus điều khiển quá trình",
                "24.1.2 Process Control Fieldbus"))
    b.append(p("Dữ liệu điều khiển quá trình thường là biểu diễn số của "
               "nhiều đại lượng vô hướng, được đóng gói thành một nhóm dữ "
               "liệu cùng với dữ liệu trạng thái rời rạc. Khi dữ liệu này "
               "dùng cho điều khiển điều chỉnh phản hồi, thời gian lấy mẫu "
               "phải được đồng bộ với thực thi vòng lặp điều khiển. Theo "
               "truyền thống, thiết bị hiện trường điều khiển quá trình "
               "được cấp nguồn từ dây truyền thông, vì vậy fieldbus cung "
               "cấp điện cho thiết bị hiện trường và thường cả phần điện "
               "tử của cơ cấu chấp hành hiện trường. Vì nhiều điểm đo, dù "
               "không phải tất cả, trong các ngành công nghiệp quá trình "
               "nằm ở khu vực nguy hiểm dễ cháy nổ, phải có biện pháp giới "
               "hạn dòng như an toàn nội tại hoặc phân loại không bắt lửa. "
               "Cuối cùng, dây dẫn trong nhà máy thường chịu nhiễu điện từ "
               "từ nhiều nguồn, gồm máy hàn, đài phát thanh và thời tiết, "
               "nên thiết kế đấu dây và giao thức fieldbus thường phải vận "
               "hành với khả năng chống nhiễu cao trong những môi trường "
               "này."))

    b.append(h4("24.1.3 Mạng cấp điều khiển",
                "24.1.3 Control-level Networks"))
    b.append(p("Mạng cấp điều khiển thường là sự thích nghi của mạng IT với "
               "môi trường công nghiệp. Sàn nhà máy hoặc nhà máy quá trình "
               "thường là nơi bẩn thỉu, nguy hiểm, có nhiều nhiễu điện và "
               "rung động thiết bị. Xu hướng là đưa mạng cấp điều khiển vào "
               "trong nhà máy, thậm chí vào cả nhà máy quá trình, nơi cần "
               "chăm sóc đặc biệt để thích nghi dây dẫn, và đặc biệt là đầu "
               "nối, với môi trường khắc nghiệt này."))
    b.append(p("Một giải pháp đấu dây điển hình khi mạng phải chịu nhiễu "
               "điện lớn là dùng cáp có vỏ che chắn (shield), với vỏ được "
               "nối đất tại một điểm duy nhất gần nguồn cấp điện của mạng. "
               "Dù theo truyền thống mạng cấp điều khiển không được yêu cầu "
               "cấp điện cho thiết bị quá trình, hiện nay các tùy chọn có "
               "sẵn trên thị trường cho phép cấp điện cho thiết bị mạng."))
    b.append(p("Mạng cấp điều khiển thường dùng cùng loại đầu nối với mạng "
               "IT, nhưng ở những khu vực nhà máy hoặc xưởng có rung động "
               "mạnh, độ ẩm, sương dầu và bụi có thể làm các đầu nối đó "
               "không tin cậy, nên thường nên dùng đầu nối được thiết kế "
               "riêng cho môi trường nhà máy."))

    b.append(h4("24.1.4 Mạng IT", "24.1.4 IT Networks"))
    b.append(p("Mạng IT đã chuẩn hóa trên phạm vi toàn thế giới việc dùng "
               "Ethernet ở các lớp thấp nhất của chồng truyền thông và bộ "
               "giao thức TCP/IP cho các lớp trên. Điều cần lưu ý duy nhất "
               "khi liên kết mạng tự động hóa công nghiệp với mạng IT là "
               "phải bảo đảm mạng tự động hóa được cô lập bằng một bộ định "
               "tuyến (router) được thiết kế để giữ các thông điệp của mạng "
               "cấp cao ra khỏi mạng hệ thống điều khiển. Ngoài ra, thường "
               "cần bảo vệ bằng tường lửa (firewall) chỉ cho phép truy cập "
               "được ủy quyền vào mạng tự động hóa công nghiệp."))

    b.append(h4("24.2 Các tiêu chuẩn mạng công nghiệp",
                "24.2 Industrial Network Standards"))
    b.append(p("Như đã nói ở trên, có quá nhiều tiêu chuẩn cho mạng công "
               "nghiệp. Phần này giới thiệu ngắn gọn nhiều mạng công nghiệp "
               "phổ biến nhất. Ở đây, từ tiêu chuẩn được hiểu là tiêu chuẩn "
               "de jure, được thiết lập bằng quá trình bỏ phiếu đồng thuận "
               "trong một cơ quan tiêu chuẩn hóa được công nhận chính "
               "thức, hoặc tiêu chuẩn de facto, được thị trường thiết lập "
               "qua sử dụng phổ biến và được hỗ trợ bởi tài liệu công khai. "
               "Nhiều mạng công nghiệp khác là độc quyền của nhà cung cấp, "
               "chưa được công bố công khai hoặc thiết kế cho một ngành "
               "hẹp, và không được đề cập trong cuốn sách này. Sau đây là "
               "cái nhìn tổng quát ngắn gọn về các mạng tiêu chuẩn phổ biến "
               "nhất dùng trong tự động hóa công nghiệp. Để có mô tả đầy "
               "đủ hơn, xin xem phần tài liệu tham khảo."))

    b.append(h4("24.2.1 Giao diện cơ cấu chấp hành/cảm biến (AS-i)",
                "24.2.1 Actuator/Sensor Interface (AS-i)"))
    b.append(p("AS-interface là mạng cảm biến phổ biến nhất để kết nối I/O "
               "rời rạc tới bộ điều khiển, I/O từ xa, thậm chí một số "
               "fieldbus. Dù ngành công nghiệp thường gọi công nghệ này là "
               "AS-i, các thành viên của Hiệp hội Quốc tế AS-International "
               "lại muốn viết đầy đủ là AS-interface. Đây là cấu trúc xe "
               "buýt đa nhánh chi phí thấp dùng cáp tròn hai dẫn; cùng một "
               "dây vừa cấp nguồn DC cho nút và thiết bị, vừa mang dữ liệu."))
    b.append(fig(1, F.fig_f241()))
    b.append(p("Ngoài ra còn có loại cáp dẹt hai dẫn độc đáo. Việc lắp đặt "
               "rất đơn giản khi dùng cáp dẹt và cảm biến có đầu nối M12: "
               "cáp được đi gần cảm biến và cơ cấu chấp hành, và một mô-đun "
               "giao tiếp 4 đến 8 cổng được kẹp vào cáp tại vị trí thuận "
               "tiện. Mỗi cảm biến và cơ cấu chấp hành được nối tới mô-đun "
               "bằng dây nhảy định hình sẵn có đầu nối M12 ở cả hai đầu. "
               "Các điểm nhánh trên cáp dẹt được kẹp bằng đầu nối ma cà "
               "rồng (vampire tap) xuyên qua lớp vỏ cách điện, và điểm "
               "nhánh tạo lớp bịt kín không thấm hơi để bảo vệ mối nối."))
    b.append(fig(2, F.fig_f242()))
    b.append(p("Mỗi điểm nhánh cung cấp giao diện cho một thiết bị hoặc cho "
               "một mô-đun kết nối I/O có thể nối tới bốn đầu vào rời rạc "
               "và bốn đầu ra rời rạc. Một mạng AS-interface đơn có thể nối "
               "tới 124 đầu vào và 124 đầu ra, với chiều dài khoảng 100 "
               "mét. Còn nhiều tùy chọn khác."))
    b.append(p("Đấu dây tùy biến tới các đầu nối dây trần của AS-interface "
               "có thể rẻ hơn về vật liệu, nhưng chi phí nhân công và bảo "
               "trì cao hơn nhiều. Đầu nối dây trần chỉ nên dùng cho các "
               "mối nối thực hiện bên trong tủ đấu dây, không dùng cho mối "
               "nối tiếp xúc với môi trường sàn nhà máy hoặc nhà máy."))
    b.append(fig(3, F.fig_f243()))
    b.append(p("Cáp dẹt AS-interface được mã hóa cơ khí và dùng các đầu nối "
               "xuyên thủng đi qua lớp cách điện để tiếp xúc với hai dẫn "
               "bên trong."))
    b.append(fig(4, F.fig_f244()))
    b.append(p("Việc tìm nhà cung cấp cảm biến và cơ cấu chấp hành có đầu "
               "nối M12 được đấu theo thông số AS-interface có thể khó "
               "khăn. Ví dụ, công tắc hành trình, tế bào quang điện và "
               "công tắc tiệm cận mang nhãn Allen-Bradley của Rockwell và "
               "nhãn Cutler Hammer đều có sẵn với đầu nối M12 được đấu theo "
               "thông số DeviceNet, chứ không theo AS-interface."))

    b.append(h4("24.2.2 Mạng điều khiển khu vực (CAN)",
                "24.2.2 Control Area Network (CAN)"))
    b.append(p("Control Area Network (CAN) ban đầu được phát triển để thay "
               "thế bó dây dẫn cho I/O phân tán trong ô tô và xe tải. Ở mức "
               "độ nhất định nó đã được dùng cho mục đích này, nhưng tính "
               "đến năm 2006 các nhà sản xuất ô tô lớn vẫn chưa triển khai "
               "rộng rãi. CAN là nền tảng kỹ thuật của các mạng DeviceNet, "
               "SDS, CAN Kingdom và CAN Open, nhưng không mạng nào trong số "
               "đó tập trung vào giảm chi phí dây dẫn."))
    b.append(p("Chip CAN thường được ghép với một bộ vi xử lý nhỏ, và một "
               "số mạng trong số này cung cấp lớp người dùng giàu chức năng "
               "cho I/O rời rạc, giống như các fieldbus làm cho I/O tương "
               "tự. Vì lý do đó chúng thường được gọi là fieldbus. Việc "
               "triển khai rộng rãi hơn trong ngành ô tô cho mạng cảm biến "
               "và cơ cấu chấp hành đặt dưới nắp ca-pô được kỳ vọng sẽ mở "
               "rộng trong những năm tới và giảm chi phí của chip CAN làm "
               "nền tảng cho mỗi giao thức."))
    b.append(p("Một đặc điểm của mọi mạng dựa trên CAN là nhắn tin nhà sản "
               "xuất/người tiêu dùng (producer/consumer), trong đó thiết bị "
               "tạo hoặc phát dữ liệu quảng bá dữ liệu đó trên mạng dưới "
               "dạng thông điệp. Mọi đơn vị nhận thông điệp đều có thể chọn "
               "có dùng dữ liệu hay không, tùy theo nhu cầu của ứng dụng. "
               "Nhắn tin nhà sản xuất/người tiêu dùng thường hiệu quả hơn "
               "trong mạng điều khiển, nơi nhiều trạm cần dữ liệu từ cùng "
               "một điểm phát."))

    b.append(h4("24.2.2.1 CAN Open", "24.2.2.1 CAN Open"))
    b.append(p("CAN Open dùng bất kỳ đấu dây vật lý nào được phát triển cho "
               "xe buýt CAN ở cấp phần cứng, gồm tất cả dây được phát triển "
               "cho SDS và DeviceNet. CAN Open là một lớp ứng dụng hướng "
               "đối tượng đặt trên các lớp vật lý và liên kết dữ liệu của "
               "CAN. Lớp ứng dụng này tổ chức phiên bản nhà sản xuất/người "
               "tiêu dùng của nhắn tin CAN để cung cấp điều khiển theo sự "
               "kiện, yêu cầu từ xa hành động điều khiển và hành động điều "
               "khiển kích hoạt bởi đồng bộ."))

    b.append(h4("24.2.2.2 DeviceNet", "24.2.2.2 DeviceNet"))
    b.append(p("DeviceNet được cung cấp như một mạng cảm biến/cơ cấu chấp "
               "hành. Có các mô-đun I/O có chức năng tương tự mô-đun "
               "AS-interface để kết thúc cảm biến và cơ cấu chấp hành thông "
               "thường và truyền thông trên mạng. Lớp ứng dụng cấp cao hơn "
               "gọi là CIP có thể biến DeviceNet thành fieldbus, nhưng không "
               "nhất thiết phải dùng, nên với tư cách mạng cảm biến "
               "DeviceNet không phức tạp hơn AS-interface. Chi phí của một "
               "nút DeviceNet có thể là yếu tố cần cân nhắc trong bất kỳ ứng "
               "dụng nào, nhưng dùng DeviceNet làm mạng cảm biến mang lại "
               "khoản tiết kiệm dây dẫn như AS-interface."))
    b.append(p("Rockwell phát triển DeviceNet nhưng đã trao các thông số "
               "kỹ thuật cho Hiệp hội Nhà cung cấp DeviceNet mở (ODVA), và "
               "hiện nay các thành viên của tổ chức này kiểm soát mọi sửa "
               "đổi. Thông số DeviceNet được công bố trên trang Web của "
               "ODVA."))
    b.append(p("DeviceNet có cả cáp tròn và cáp dẹt bốn dẫn, cấp điện cho "
               "các nút và thiết bị. Điện được cấp riêng biệt với dữ liệu "
               "trong cả hai loại cáp. Thông số DeviceNet không quy định "
               "chuẩn đấu dây giữa thiết bị và mô-đun giao tiếp, nên hầu "
               "hết mô-đun giao tiếp dùng cầu nối vặn nén cho dây trần, "
               "trong khi đầu nối tròn M12 thường được dùng để nối thiết bị "
               "tới mô-đun."))
    b.append(fig(5, F.fig_f245()))
    b.append(p("Cáp dẹt với mô-đun giao tiếp DeviceNet, như minh họa ở đây, "
               "cho lắp đặt chi phí thấp, gần sát với chi phí của "
               "AS-interface; cũng có các giao tiếp mật độ cao hơn dùng đầu "
               "nối dây trần. Chi phí lắp đặt của mạng DeviceNet có thể "
               "sánh ngang với chi phí lắp đặt của AS-interface cho các ứng "
               "dụng tương tự."))
    b.append(fig(6, F.fig_f246()))
    b.append(p("Lớp ứng dụng CIP dùng với DeviceNet có thể khai thác khả "
               "năng nhà sản xuất/người tiêu dùng của CAN để tổ chức điều "
               "khiển theo ngoại lệ và các dịch vụ CIP khác thông qua thông "
               "số kỹ thuật bảng dữ liệu điện tử (electronic data sheet)."))

    b.append(h4("24.2.2.3 SDS", "24.2.2.3 SDS"))
    b.append(p("SDS được nhúng vào cảm biến và cơ cấu chấp hành, hiện thực "
               "nhiều tính năng xử lý tín hiệu nhờ khả năng lập trình của "
               "bộ vi xử lý thường được ghép với chip giao diện CAN. SDS vẫn "
               "phần nào là độc quyền của người phát minh ra nó, Honeywell "
               "Sensing and Control, dù thông số kỹ thuật hoàn toàn mở và "
               "có tại http://content.honeywell.com/sensing/prodinfo/sds/"
               "sdspec.stm. Honeywell đã triển khai SDS trong toàn bộ dòng "
               "sản phẩm cảm biến và cơ cấu chấp hành của mình như các "
               "thiết bị thông minh, và cung cấp khối kết thúc SDS tương tự "
               "như của AS-interface hoặc DeviceNet."))
    b.append(p("Thiết bị SDS cung cấp cho người dùng nhiều chức năng mà các "
               "mạng truyền thông công nghiệp khác dành cho cảm biến và cơ "
               "cấu chấp hành rời rạc thường để lại cho lập trình PLC. Ví "
               "dụ, cảm biến tiếp điểm rời rạc đơn giản có thể được cấu hình "
               "triệt tiêu rung tiếp điểm ngay trong công tắc. Các tính năng "
               "sau có thể được hiện thực bằng cấu hình phần mềm trong công "
               "tắc hoặc rơ le đầu ra: đếm theo lô, đánh địa chỉ bằng tên "
               "thẻ, phát hiện chuyển động/kẹt, tiếp điểm thường mở/thường "
               "đóng, trễ khi bật/trễ khi tắt và đầu vào phản hồi có định "
               "thời."))
    b.append(p("Vì các chức năng tốc độ cao này có thể được gán cho cảm biến "
               "hoặc cơ cấu chấp hành, một ưu điểm của SDS là cho phép dùng "
               "bộ điều khiển dựa trên PC với chi phí thấp hơn."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("24.1 Network Classifications",
                "24.1 Network Classifications"))
    b.append(p("There are several ways to classify industrial networks. "
               "Each form of classification has utility for certain "
               "industries, applications, or standards bodies."))
    b.append(p("Networks used in industrial automation may be classified by "
               "the type of application:"))
    b.append(ul([
        "process control",
        "materials handling",
        "motion control",
        "discrete automation",
    ]))
    b.append(p("They can also be classified by the type of data they "
               "transport:"))
    b.append(ul([
        "ON/OFF data expressed in bits or bit strings",
        "scalar data representing engineering-unit values",
        "general database exchanges",
    ]))
    b.append(p("Finally, they can be classified by level of automation:"))
    b.append(ul([
        "sensor level",
        "field level",
        "control level",
        "information level",
    ]))
    b.append(p("With the convergence of network protocols and the multiple "
               "uses of networks, none of these classifications is very "
               "productive. However, some networks are designed to transport "
               "certain types of industrial automation data efficiently. "
               "This discussion uses the following four working titles:"))
    b.append(ul([
        "discrete sensor data",
        "process control fieldbus",
        "control-level networks",
        "information technology (IT) networks",
    ]))

    b.append(h4("24.1.1 Discrete Sensor Data",
                "24.1.1 Discrete Sensor Data"))
    b.append(p("Discrete sensors such as limit switches, proximity switches, "
               "level switches, and relays of all types, as well as simple "
               "actuators such as solenoid valves and motor contactors, are "
               "each represented by one binary bit of data. Networks designed "
               "to distribute and collect data to and from these devices "
               "usually have nodes that concentrate data from several devices "
               "at one location: the network connection hub. Wiring for these "
               "networks focuses on reducing the cost of connection to "
               "control I/O equipment. Typically, little or no signal "
               "conditioning or data processing is possible at the network "
               "connection interface. In many cases, network connection is "
               "further simplified with connectors for prefabricated wiring "
               "on both the devices and the network connection hubs."))

    b.append(h4("24.1.2 Process Control Fieldbus",
                "24.1.2 Process Control Fieldbus"))
    b.append(p("Process control data is usually the digital representation "
               "of several scalar items, packaged as a group of data items "
               "together with discrete status data. When this data is used "
               "for feedback regulatory control, the sample time must be "
               "synchronized with control-loop execution. Traditionally, "
               "process control field instruments have been powered from "
               "the communications wiring, so the fieldbus supplies power to "
               "field instruments and, often, to the electronic portion of "
               "field actuators. Because many, but not all, measurement "
               "points in the process industries lie in explosive hazardous "
               "areas, provision must be made for current-limiting technology "
               "such as intrinsic safety or nonincendive classifications. "
               "Finally, plant wiring is often subject to electrical "
               "interference from sources including welding machines, radios, "
               "and weather, so fieldbus wiring designs and protocols are "
               "usually required to operate with a high degree of noise "
               "rejection in these environments."))

    b.append(h4("24.1.3 Control-level Networks",
                "24.1.3 Control-level Networks"))
    b.append(p("Control-level networks are usually adaptations of IT networks "
               "to the industrial environment. The factory floor or process "
               "plant is typically a dirty, hazardous place with abundant "
               "electrical noise and equipment vibration. The trend has been "
               "to run the control-level network into the factory and even "
               "into the process plant, where special care is needed to adapt "
               "the wiring, and especially the connectors, to this harsh "
               "environment."))
    b.append(p("A typical wiring solution where the network must tolerate "
               "high levels of electrical noise is shielded cable, with the "
               "shield grounded at one point close to the network power "
               "source. Although control-level networks have not "
               "traditionally been required to deliver power to process "
               "devices, commercially available options can now electrically "
               "power network equipment."))
    b.append(p("Control-level networks often use the same connectors as IT "
               "networks, but in plant or shop areas where high vibration, "
               "moisture, oil mist, and dust would make such connectors "
               "unreliable, connectors specially designed for the factory "
               "floor are usually advised."))

    b.append(h4("24.1.4 IT Networks", "24.1.4 IT Networks"))
    b.append(p("IT networks have standardized worldwide on Ethernet at the "
               "lowest layers of the communications stack and on the TCP/IP "
               "suite for the upper layers. The only caution when "
               "interconnecting industrial automation networks with IT "
               "networks is to ensure that the automation network is isolated "
               "by a router designed to keep higher-level network messages "
               "off the control system network. Firewall protection that "
               "allows only authorized access to the automation network is "
               "usually needed as well."))

    b.append(h4("24.2 Industrial Network Standards",
                "24.2 Industrial Network Standards"))
    b.append(p("As noted earlier, there are too many standards for industrial "
               "networks. This section profiles many of the most popular "
               "industrial standard networks. Here the word standard means "
               "either a de jure standard, established by a consensus voting "
               "process within a formally recognized standards-making body, "
               "or a de facto standard, established by the marketplace "
               "through popular use and supported by public documentation. "
               "Many other networks are proprietary to suppliers, not yet "
               "publicly documented, or designed for a narrow industry "
               "focus; these are not covered in this book. The following are "
               "brief overviews of the most common standard networks used in "
               "industrial automation. For a more complete description, refer "
               "to the bibliography."))

    b.append(h4("24.2.1 Actuator/Sensor Interface (AS-i)",
                "24.2.1 Actuator/Sensor Interface (AS-i)"))
    b.append(p("AS-interface is the most popular sensor network for "
               "connecting discrete I/O to controllers, remote I/O, and even "
               "some fieldbuses. Although the industry usually calls this "
               "technology AS-i, the membership of the AS-International "
               "Association prefers the spelling AS-interface. It is a "
               "low-cost multidrop bus topology using a two-conductor round "
               "cable; the same wires deliver DC power to the node and the "
               "device and carry the data."))
    b.append(fig(1, F.fig_f241()))
    b.append(p("A unique two-conductor flat cable is also available. "
               "Installation is very simple when flat cable and sensors with "
               "M12 connectors are used: the cable is routed close to the "
               "sensors and actuators, and a four- to eight-port interface "
               "module is clamped onto it at a convenient location. Each "
               "sensor and actuator is linked to the module by pre-formed "
               "jumper cables with M12 connectors at both ends. Taps on the "
               "flat cable are clamped on with vampire taps that penetrate "
               "the insulation, and the tap forms a vapor-tight seal to "
               "protect the connection."))
    b.append(fig(2, F.fig_f242()))
    b.append(p("Each tap provides an interface either to a device or to an "
               "I/O connection module that can connect up to four discrete "
               "inputs and four discrete outputs. A single AS-interface "
               "network can connect up to 124 inputs and 124 outputs and can "
               "be about 100 meters long. Many other options exist."))
    b.append(p("Custom wiring to AS-interface bare-wire terminations may "
               "cost less for materials, but the labor and maintenance cost "
               "is much higher. Bare-wire terminations should only be used "
               "for connections made inside a wiring cabinet, not for "
               "connections exposed to the factory floor or plant "
               "environment."))
    b.append(fig(3, F.fig_f243()))
    b.append(p("The AS-interface flat cable is mechanically coded and uses "
               "piercing connectors that pass through the insulation to make "
               "contact with its two conductors."))
    b.append(fig(4, F.fig_f244()))
    b.append(p("Finding suppliers of sensors and actuators with M12 "
               "connectors wired to AS-interface specifications may be "
               "difficult. For example, Rockwell's Allen-Bradley brand and "
               "Cutler Hammer's brand of limit switches, photocells, and "
               "proximity switches are available with M12 connectors wired "
               "to DeviceNet specifications, but not to AS-interface."))

    b.append(h4("24.2.2 Control Area Network (CAN)",
                "24.2.2 Control Area Network (CAN)"))
    b.append(p("Control Area Network (CAN) was originally developed to "
               "replace wiring harnesses for distributed I/O in automobiles "
               "and trucks. It has been used for this purpose to some degree, "
               "but as of 2006 the major automobile manufacturers had not "
               "deployed it broadly. CAN is the technical basis of DeviceNet, "
               "SDS, CAN Kingdom, and CAN Open networks, none of which has "
               "concentrated on reducing wiring cost."))
    b.append(p("The CAN chip is usually coupled with a small microprocessor, "
               "and some of these networks provide a highly functional user "
               "layer for discrete I/O, much as fieldbus networks do for "
               "analog I/O. For this reason they are often called fieldbuses. "
               "Wider automotive deployment for an under-the-hood sensor and "
               "actuator network was expected to expand over the next few "
               "years and reduce the cost of the CAN chip underlying each "
               "protocol."))
    b.append(p("A feature of all CAN-based networks is producer/consumer "
               "messaging, in which a device producing or originating data "
               "broadcasts it on the network as a message. Every unit "
               "receiving the message may choose whether to use the data, "
               "according to the needs of its application. Producer/consumer "
               "messaging is usually more efficient in control networks where "
               "more than one station needs data from the originating point."))

    b.append(h4("24.2.2.1 CAN Open", "24.2.2.1 CAN Open"))
    b.append(p("CAN Open uses any physical wiring developed for the CAN bus "
               "at the hardware level, including all wiring developed for "
               "SDS and DeviceNet. CAN Open is an object-oriented application "
               "layer used on top of the physical and data link layers of "
               "CAN. Its application layer organizes the producer/consumer "
               "version of CAN messaging to provide event-based control, "
               "remote requesting for control action, and sync-triggered "
               "control action."))

    b.append(h4("24.2.2.2 DeviceNet", "24.2.2.2 DeviceNet"))
    b.append(p("DeviceNet is offered as a sensor/actuator network. I/O "
               "modules similar in function to those of AS-interface are "
               "available to terminate conventional sensors and actuators "
               "and communicate on the network. The higher-level application "
               "layer called CIP can make DeviceNet a fieldbus, but it need "
               "not be used, so as a sensor network DeviceNet is no more "
               "complex than AS-interface. The cost of a DeviceNet node may "
               "be a factor in any application, but using DeviceNet as a "
               "sensor network yields the same wiring savings as "
               "AS-interface."))
    b.append(p("Rockwell developed DeviceNet but gave the specifications to "
               "the open DeviceNet Vendor Association (ODVA), whose "
               "membership now controls all revisions. DeviceNet "
               "specifications are published on the ODVA Web site."))
    b.append(p("DeviceNet is available with four-conductor round and flat "
               "cables, which deliver electrical power to the nodes and "
               "devices. Power is delivered separately from data in both "
               "cable types. The DeviceNet specification does not call for a "
               "wiring standard between a device and its interface module, "
               "so most interface modules use compression screw terminals "
               "for bare wire, while the M12 round connector is often used "
               "to connect devices to the module."))
    b.append(fig(5, F.fig_f245()))
    b.append(p("Flat cable with DeviceNet interface modules, as shown here, "
               "provides a low-cost installation whose cost is very close to "
               "that of AS-interface; higher-density interfaces using "
               "bare-wire terminations are also available. The installed "
               "cost of a DeviceNet network can rival the installed cost of "
               "AS-interface for similar applications."))
    b.append(fig(6, F.fig_f246()))
    b.append(p("The CIP application layer used with DeviceNet can exploit "
               "the producer/consumer capability of CAN to organize control "
               "by exception and other CIP services through its electronic "
               "data sheet specifications."))

    b.append(h4("24.2.2.3 SDS", "24.2.2.3 SDS"))
    b.append(p("SDS has been embedded into sensors and actuators, "
               "implementing many signal-processing features through the "
               "programmability of the microprocessor usually coupled with "
               "the CAN interface chip. SDS has remained somewhat proprietary "
               "to its inventor, Honeywell Sensing and Control, although the "
               "specification is fully open and available at "
               "http://content.honeywell.com/sensing/prodinfo/sds/"
               "sdspec.stm. Honeywell has implemented SDS throughout its "
               "line of sensors and actuators as smart devices and offers an "
               "SDS termination block similar to those of AS-interface or "
               "DeviceNet."))
    b.append(p("SDS devices provide functionality that other industrial "
               "communications networks for discrete sensors and actuators "
               "usually leave to PLC programming. Simple discrete contact "
               "sensors, for example, may have contact bounce suppression "
               "configured in the switch itself. The following features may "
               "be implemented through software configuration in switches or "
               "output relays: batch counting, tag-name addressing, "
               "motion/jam detection, normally open/normally closed, on "
               "delay/off delay, and timed response input."))
    b.append(p("Because these high-speed functions can be assigned to the "
               "sensor or actuator, one of the advantages of SDS is that a "
               "lower-cost PC-based controller can be used."))

    return "".join(b)
