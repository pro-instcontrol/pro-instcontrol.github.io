# -*- coding: utf-8 -*-
"""ABOK Unit 29 - Software.

Final prose module C: sections 29.7 through 29.9 (PDF pp.371-374,
printed pp.379-382), in Vietnamese and English. It owns the two-item
reference list of 29.9 and inserts figures 29-5 and 29-6 at their first
prose mentions. The integration shell supplies the title page, modules
A and B, the About the Author heading and bio, the source note and the
copyright line. Each language body has exactly eight h4 headings and
the same ordered sequence of markup calls.
"""
from abok_common import h4, p, ul, refs, fig

import abokfig29 as F

REFS = [
    "Berge, Jonas. Fieldbuses for Process Control: Engineering, Operation, "
    "and Maintenance. ISA, 2002.",
    "Berge, Jonas. Software for Automation: Architecture, Integration, and "
    "Security. ISA, 2005.",
]


def body_vi():
    b = []

    b.append(h4("29.7 Vận hành &amp; Ứng dụng",
                "29.7 Operation &amp; Applications"))
    b.append(p("Có rất nhiều phần mềm và phần cứng được thiết kế riêng cho "
               "tự động hóa. Các ứng dụng và nền tảng này có thể mang lại "
               "khoản tiết kiệm nhờ chi phí vận hành thấp hơn và hiệu suất "
               "cao hơn."))

    b.append(h4("29.7.1 Phần mềm cấp tự động hóa",
                "29.7.1 Automation Level Software"))
    b.append(p("OPC đã giúp việc bổ sung rất nhiều lựa chọn ứng dụng phần "
               "mềm vào một hệ thống điều khiển trở nên dễ dàng. Một ứng "
               "dụng then chốt là phần mềm trực quan hóa cho người vận "
               "hành, bao gồm đồ họa, báo động, xu hướng, báo cáo, v.v. "
               "Ứng dụng này thường được gọi là phần mềm supervisory control "
               "and data acquisition (SCADA) hoặc human-machine interface "
               "(HMI). Việc thu thập dữ liệu quy mô lớn, vượt xa tính năng "
               "vẽ xu hướng trong HMI, được thực hiện bởi một hệ thống quản "
               "lý thông tin quá trình (PIMS), còn gọi là phần mềm historian. "
               "Phần mềm advanced process control (APC) điều khiển nhiều "
               "biến phụ thuộc với nhiều ràng buộc. Phần mềm real-time "
               "optimization (RTO) xác định các điểm vận hành tối ưu cho "
               "APC. Phần mềm đo lường suy diễn (inferential measurement) "
               "ước tính các giá trị dựa trên các phép đo đơn giản mà không "
               "thể đo trực tiếp. Phần mềm huấn luyện người vận hành mô phỏng "
               "quá trình, cho phép huấn luyện mà không có rủi ro. Phần mềm "
               "quản lý báo động sắp xếp thứ tự ưu tiên và lọc bỏ các báo "
               "động gây nhiễu vốn làm người vận hành phân tâm. Phần mềm báo "
               "động đa phương tiện phát báo động qua nhắn tin di động, "
               "Internet, v.v. Phần mềm tự chỉnh định (auto-tuning) chỉnh "
               "định các bộ điều khiển PID (xem Hình 29-5)."))
    b.append(fig(5, F.fig_f295()))
    b.append(p("Phần mềm thực hiện lô (batch execution) xử lý nhiều dòng, "
               "công thức và thiết bị chế biến. Phần mềm statistical process "
               "control (SPC) phát hiện các nguyên nhân đặc biệt gây biến "
               "động quá trình. Nhiều ứng dụng chuyên biệt khác cũng sẵn có "
               "cho quản lý kho chứa (tank farm), phát hiện rò rỉ đường ống, "
               "điều khiển, tính toán, v.v."))

    b.append(h4("29.7.2 Máy chủ dữ liệu", "29.7.2 Data Servers"))
    b.append(p("Một số công ty bên thứ ba chuyên chế tạo máy chủ OPC cho các "
               "DCS cũ, giúp hệ thống cũ có thể cùng tồn tại với hệ thống "
               "mới. Máy chủ OPC có sẵn cho tất cả các mạng và giao diện công "
               "nghiệp chính, bao gồm FOUNDATION™ Fieldbus, PROFIBUS, "
               "Modbus, v.v. Có các máy chủ OPC đặc biệt để quản lý chuyển "
               "mạch Ethernet và cho Windows task manager. Cũng tồn tại các "
               "cổng OPC tới máy chủ và máy khách DDE. Máy chủ đa dụng có "
               "thể được cấu hình cho các giao thức đơn giản dùng trong máy "
               "quét mã vạch và cân. Ngoài ra còn có các trình mô phỏng máy "
               "chủ OPC tạo ra các dạng sóng khác nhau để thử nghiệm."))

    b.append(h4("29.7.3 Thiết bị ngoại vi máy tính công nghiệp",
                "29.7.3 Industrial Computer Peripherals"))
    b.append(p("Có rất nhiều màn hình, màn hình cảm ứng, bàn phím và thiết bị "
               "con trỏ như chuột và bàn di được gia cố công nghiệp để dùng "
               "trong môi trường công nghiệp khắc nghiệt. Các giải pháp sẵn "
               "có còn bao gồm màn hình lắp bảng, nhiều màn hình, màn hình "
               "cho khu vực nguy hiểm và màn hình cho điều kiện vệ sinh. Bàn "
               "điều khiển trung tâm và tường hiển thị có sẵn cho phòng điều "
               "khiển."))

    b.append(h4("29.8 Sẵn sàng &amp; Tuân thủ",
                "29.8 Availability &amp; Compliance"))
    b.append(p("Tính sẵn sàng cao của nhà máy là yêu cầu bắt buộc trong hầu "
               "hết các ngành công nghiệp. Tuân thủ quy định về hồ sơ điện "
               "tử là một yêu cầu trong ngành dược phẩm."))

    b.append(h4("29.8.1 Tính sẵn sàng", "29.8.1 Availability"))
    b.append(p("Các hệ thống điều khiển trung bình đến lớn sẽ có nhiều trạm "
               "làm việc và máy chủ được nối mạng với nhau bằng LAN "
               "Ethernet. Có thể đạt được mức sẵn sàng cao hơn ở một mức độ "
               "nào đó bằng cách dùng cấu trúc vòng dựa trên các chuyển mạch "
               "đặc biệt, thay vì cấu trúc hình sao thông thường. Tuy nhiên, "
               "cấu trúc vòng vẫn còn nhiều điểm đơn hỏng. Mức sẵn sàng cao "
               "nhất đạt được bằng dự phòng LAN đầy đủ, trong đó mọi chuyển "
               "mạch đều được nhân đôi và mọi thiết bị đều có hai cổng "
               "Ethernet. Tính sẵn sàng có thể tăng thêm nhờ ổ cứng dùng "
               "mảng đĩa dự phòng giá rẻ (RAID), nguồn điện dự phòng và bộ "
               "lưu điện không ngắt quãng (UPS), cũng như máy tính công "
               "nghiệp được gia cố cho sàn nhà máy."))
    b.append(p("Khi dùng máy chủ OPC dự phòng, phần mềm quản lý dự phòng cài "
               "đặt trên mỗi trạm làm việc truy cập dữ liệu từ máy chủ chính "
               "và máy chủ phụ, đồng thời đóng vai trò là điểm duy nhất để "
               "các máy khách OPC trong máy nhận dữ liệu. Một số ứng dụng, "
               "chẳng hạn như thực hiện lô, không dễ triển khai theo cách dự "
               "phòng. Trong những trường hợp đó, có thể có lợi khi dùng thay "
               "thế một máy chủ chịu lỗi có cấu trúc dự phòng bên trong."))

    b.append(h4("29.8.2 21CFR11 Hồ sơ điện tử và Chữ ký điện tử",
                "29.8.2 21CFR11 Electronic Records and Electronic "
                "Signatures"))
    b.append(p("Một trong những lý do chính để sử dụng phần mềm là thay thế "
               "hồ sơ thủ công bằng lưu trữ dữ liệu điện tử. Để tuân thủ "
               "quy định 21CFR11 của Cục Quản lý Thực phẩm và Dược phẩm Hoa "
               "Kỳ (FDA), hệ thống phải, cùng với các yêu cầu khác, cung "
               "cấp chữ ký điện tử gồm tên và mật khẩu hoặc định danh sinh "
               "trắc học cho các hồ sơ này (xem Hình 29-6)."))
    b.append(fig(6, F.fig_f296()))
    b.append(p("Việc tuân thủ tại cơ sở có thể được bên thứ ba xác minh và "
               "được đơn giản hóa rất nhiều nếu phần mềm được dùng có các "
               "tính năng tích hợp sẵn đáp ứng yêu cầu của 21CFR11. Bảo mật "
               "ngăn ngừa việc sử dụng trái phép, và nhật ký kiểm toán (audit "
               "trail) ghi lại mọi hoạt động. Các yêu cầu khác bao gồm ghi "
               "nhận việc xác nhận báo động, thi hành các trình tự thủ công "
               "và kiểm soát sửa đổi. Nhiều yêu cầu của 21CFR11 không thể "
               "đáp ứng thuần túy bằng phần mềm."))

    b.append(h4("29.9 Tài liệu tham khảo", "29.9 References"))
    b.append(refs(REFS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("29.7 Operation &amp; Applications",
                "29.7 Operation &amp; Applications"))
    b.append(p("Lots of software and hardware specifically designed for "
               "automation is available. These applications and platforms "
               "can bring about savings, thanks to lower costs of operation "
               "and increased efficiencies."))

    b.append(h4("29.7.1 Automation Level Software",
                "29.7.1 Automation Level Software"))
    b.append(p("OPC has made it easy to add a vast selection of software "
               "applications to a control system. A key application is "
               "operator visualization software that includes graphics, "
               "alarms, trends, reporting, etc. This application is often "
               "called supervisory control and data acquisition (SCADA), or "
               "human-machine interface (HMI), software. Large-scale data "
               "collection, beyond the trending in the HMI, is done by a "
               "process information management system (PIMS), a.k.a. "
               "historian software. Advanced process control (APC) software "
               "controls multiple dependent variables considering multiple "
               "constraints. Real-time optimization (RTO) software determines "
               "optimum operating points for APC. Inferential measurement "
               "software estimates values, based on simple measurements, "
               "which cannot be measured directly. Operator training software "
               "simulates the process enabling training, without risk. Alarm "
               "management software prioritizes and filters out nuisance "
               "alarms that would otherwise distract operators. Multimedia "
               "alarming software announces alarms through mobile messaging "
               "and the Internet, etc. Auto-tuning software tune PID "
               "controllers (see Figure 29-5)."))
    b.append(fig(5, F.fig_f295()))
    b.append(p("Batch execution software handles multiple streams, recipes, "
               "and processing equipment. Statistical process control (SPC) "
               "software detects special causes for process fluctuations. "
               "Many other specialized applications are available for tank "
               "farm management, pipeline leak detection, control, computing, "
               "etc."))

    b.append(h4("29.7.2 Data Servers", "29.7.2 Data Servers"))
    b.append(p("Several third-party companies specialize in making OPC servers "
               "for legacy DCSs, making it possible for old systems to "
               "coexist with new. OPC servers are available for all major "
               "industrial networks and interfaces including FOUNDATION™ "
               "Fieldbus, PROFIBUS, Modbus, etc. Special OPC servers exist "
               "for Ethernet switch management and Windows task manager. OPC "
               "gateways to DDE servers and clients also exist. Universal "
               "servers can be configured for simple protocols used in "
               "barcode scanners and weighing scales. There are also OPC "
               "server simulators generating different waveforms for test."))

    b.append(h4("29.7.3 Industrial Computer Peripherals",
                "29.7.3 Industrial Computer Peripherals"))
    b.append(p("A vast array of industrially hardened displays, touch screens, "
               "keyboards, and pointing devices such as mouse and touch pads "
               "are available for use in the harsh industrial environment. "
               "Available solutions also include panel-mounted displays, "
               "multiple screens, hazardous area screens, and display for "
               "sanitary conditions. Control center consoles and display "
               "walls are available for the control room."))

    b.append(h4("29.8 Availability &amp; Compliance",
                "29.8 Availability &amp; Compliance"))
    b.append(p("High plant availability is a must in most industries. "
               "Regulatory compliance for electronic records is a "
               "requirement in the pharmaceutical industries."))

    b.append(h4("29.8.1 Availability", "29.8.1 Availability"))
    b.append(p("Medium-to-large control systems will have multiple workstations "
               "and servers that are networked together using an Ethernet "
               "LAN. Greater availability can, to a certain extent, be "
               "achieved using a ring topology based on special switches, "
               "rather than the regular star topology. However, ring topology "
               "still has several single points of failure. The highest "
               "availability can be achieved using full LAN redundancy where "
               "all switches are duplicated and all devices have dual "
               "Ethernet ports. Availability can be further increased using "
               "hard disks based on redundant array of inexpensive disks "
               "(RAID), redundant power sources and an uninterruptible power "
               "supply (UPS), as well as industrial computers hardened for "
               "the plant floor."))
    b.append(p("When redundant OPC servers are used, redundancy management "
               "software installed in each workstations access data from the "
               "primary and secondary servers and act as a single point from "
               "which OPC clients in the machine get their data. Certain "
               "applications, such as batch execution, are not easily "
               "implemented in a redundant fashion. In such cases it may be "
               "advantageous to instead use a fault tolerant server which has "
               "a redundant architecture internally."))

    b.append(h4("29.8.2 21CFR11 Electronic Records and Electronic "
                "Signatures",
                "29.8.2 21CFR11 Electronic Records and Electronic "
                "Signatures"))
    b.append(p("One of the main reasons for using software is to put "
               "electronic data storage in place of manual records. To comply "
               "with the U.S. Food and Drug Administration (FDA) regulation "
               "21CFR11, the system must, among other things, provide "
               "electronic signatures consisting of name and password or "
               "biometric identifier for these records (see Figure 29-6)."))
    b.append(fig(6, F.fig_f296()))
    b.append(p("Site compliance can be verified by third parties, and is "
               "greatly simplified if the software used has built-in features "
               "to meet 21CFR11 requirements. Security prevents unauthorized "
               "use, and an audit trail logs all activities. Other "
               "requirements include recording alarm acknowledgement, "
               "enforcement of manual sequences, and revision controls. Many "
               "21CFR11 requirements cannot be met purely by software."))

    b.append(h4("29.9 References", "29.9 References"))
    b.append(refs(REFS))

    return "".join(b)
