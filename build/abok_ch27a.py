# -*- coding: utf-8 -*-
"""ABOK Unit 27 - Operator Interface.

Prose writer A: sections 27.1 through 27.3.3 in Vietnamese and English.
Figures 27-1 through 27-4 are inserted at their first prose mentions.
The integration shell supplies the title page, the later sections,
the author bio, the source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig27 as F


def body_vi():
    b = []

    b.append(h4("27.1 Giới thiệu", "27.1 Introduction"))
    b.append(p("Giao diện người-máy (HMI) là ứng dụng phần mềm chạy trong các "
               "bảng điều khiển của người vận hành, cho phép người vận hành "
               "hình dung quá trình. Tên gọi phổ biến khác của loại phần mềm "
               "này là “trực quan hóa quá trình” hoặc phần mềm giám sát "
               "điều khiển và thu thập dữ liệu (SCADA)."))
    b.append(p("Các khía cạnh chính của cấu hình HMI là:"))
    b.append(ul([
        "đồ họa",
        "xu hướng lịch sử",
        "báo động",
        "báo cáo",
        "kịch bản",
    ]))
    b.append(p("Các khả năng này có thể được gộp vào một ứng dụng phần mềm "
               "đơn khối, hoặc được cung cấp như các thành phần riêng biệt "
               "trong một bộ phần mềm. Các công nghệ như nhiều phiên bản "
               "khác nhau của OPC—cùng với OLE_DB, VBA và ActiveX—đã làm "
               "cho việc cấu hình và sử dụng phần mềm HMI trở nên rất dễ "
               "dàng."))

    b.append(h4("27.2 Đồ họa, thành phần &amp; điều khiển",
                "27.2 Graphics, Components &amp; Controls"))
    b.append(p("OPC-DA là công nghệ chính dùng để lấy dữ liệu thời gian "
               "thực từ tất cả các mạng điều khiển và thiết bị bên dưới "
               "thông qua các máy chủ OPC-DA. Phần mềm HMI cũ hơn có thể "
               "dùng DDE (Dynamic Data Exchange) thay thế."))

    b.append(h4("27.2.1 Truy cập dữ liệu thời gian thực",
                "27.2.1 Live Data Access"))
    b.append(p("Khi tạo màn hình đồ họa, người thiết kế dùng phần mềm HMI "
               "định vị dữ liệu trong máy chủ OPC bằng cách duyệt không "
               "gian tên (name space). Các khía cạnh truyền thông đã được "
               "cấu hình sẵn trong máy chủ và không cần đặt lại trong phần "
               "mềm HMI."))

    b.append(h4("27.2.2 OPC trực tiếp so với cơ sở dữ liệu trung gian",
                "27.2.2 Direct OPC vs. Intermediate Database"))
    b.append(p("Các cách triển khai OPC-DA khác nhau trong phần mềm HMI "
               "truy cập dữ liệu hoặc trực tiếp từ máy chủ OPC, hoặc thông "
               "qua một ứng dụng khách OPC riêng biệt ánh xạ dữ liệu tới "
               "một cơ sở dữ liệu trung gian, chẳng hạn như trình điều "
               "khiển thiết bị truyền thống. Khi truy cập trực tiếp tới "
               "máy chủ OPC, tham số chỉ cần chọn bằng cách chỉ và nhấp. "
               "Chỉ những tham số đang hiển thị hoặc đang được dùng mới "
               "được lấy mẫu từ mạng và thiết bị."))
    b.append(p("Việc dùng cơ sở dữ liệu trung gian đòi hỏi đổi tên thẻ và "
               "thêm công việc cấu hình. Nhược điểm của cơ sở dữ liệu trung "
               "gian gồm tắc nghẽn hiệu năng do DDE và việc mạng cùng thiết "
               "bị có thể bị lấy mẫu ngay cả khi dữ liệu không được hiển "
               "thị hay sử dụng."))

    b.append(h4("27.2.3 Truyền thông OPC", "27.2.3 OPC Communication"))
    b.append(p("Sâu bên trong “đường ống” của OPC, trao đổi dữ liệu có thể "
               "được thực hiện theo ba cách khác nhau; một số phần mềm HMI "
               "cho phép người thiết kế lựa chọn."))
    b.append(ul([
        "Bất đồng bộ (asynchronous): cách phổ biến nhất vì cho hiệu năng "
        "ứng dụng tốt hơn nhiều, do các tác vụ khác không phải chờ để "
        "nhận dữ liệu từ máy chủ.",
        "Đồng bộ (synchronous): có thể làm ứng dụng phản hồi chậm chạp, "
        "nhưng có thể cần thiết khi dùng cùng một số kịch bản VBA.",
        "Đăng ký (subscription): giảm số giao dịch OPC bằng cách chỉ truyền "
        "dữ liệu khi thay đổi vượt quá một dải chết (deadband) quy định.",
    ]))
    b.append(p("Hầu hết ứng dụng dùng chế độ bất đồng bộ và không để người "
               "dùng lựa chọn. Máy chủ OPC có tính năng (giao diện) bắt "
               "buộc và tùy chọn, nên tính năng có sẵn trong máy chủ này "
               "có thể không có trong máy chủ khác."))

    b.append(h4("27.2.4 Cấu hình đồ họa", "27.2.4 Graphics Configuration"))
    b.append(p("Gói phần mềm HMI cho phép tạo màn hình hoàn toàn tùy biến "
               "và cập nhật động, chẳng hạn như đồ họa mô phỏng dòng chảy "
               "quá trình, nhưng thường cũng tạo các màn hình tiêu chuẩn "
               "như tổng quan, nhóm bảng mặt thiết bị (faceplate), chi tiết "
               "điểm, chỉnh định và các màn hình khác. Có thể dùng bản mẫu "
               "và thành phần ActiveX để đơn giản hóa việc tạo màn hình "
               "nhất quán. Biến được chọn đơn giản bằng cách duyệt máy "
               "chủ. Kiểu chữ, kích thước, màu sắc và các khía cạnh bề "
               "ngoài khác đều có thể tùy biến."))
    b.append(p("Đồ họa mô phỏng dành riêng cho từng ứng dụng và được tùy "
               "chỉnh cho từng dự án. Ký hiệu có sẵn cho bơm, bình, v.v. "
               "giúp thiết kế dễ dàng trực quan hóa quá trình động sống "
               "động như thật. Hiển thị biểu đồ thanh và mức động đòi hỏi "
               "phải nhập phạm vi giá trị."))

    b.append(h4("27.2.5 Ngữ nghĩa và chuyển đổi",
                "27.2.5 Semantics and Conversion"))
    b.append(p("OPC không quy định ngữ nghĩa, hay ý nghĩa, của dữ liệu; nó "
               "chỉ chuyển giá trị từ máy chủ tới khách. Hầu như mọi giao "
               "thức và thiết bị công nghiệp đều có cách biểu diễn khác "
               "nhau."))
    b.append(p("Ví dụ, ở một giao thức, chế độ bằng tay có thể được biểu "
               "thị bằng giá trị 16 trong một tham số cụ thể của một khối, "
               "trong khi ở giao thức khác nó có thể là một bit trong một "
               "thanh ghi riêng của thiết bị. Một số giao thức dùng giá trị "
               "đo dấu chấm động, số khác dùng số nguyên đã chia tỷ lệ. Khi "
               "trộn các giao thức, cần cấu hình đồ họa để hiển thị dữ liệu "
               "từ các máy chủ OPC khác nhau một cách nhất quán. Thường cần "
               "dùng tỷ lệ và biểu thức toán học hoặc logic để chuyển đổi "
               "dữ liệu. Tham số liệt kê có thể cần chuyển thành văn bản."))

    b.append(h4("27.2.6 Trạng thái OPC", "27.2.6 OPC Status"))
    b.append(p("Với mỗi giá trị OPC đều có trạng thái cho biết tính hợp lệ "
               "của giá trị đó theo góc nhìn của OPC. Thường thì trạng thái "
               "là “Good”, nhưng nếu khách không lấy được dữ liệu từ máy "
               "chủ thì giá trị bị đánh dấu là “Bad”. Trình duyệt không "
               "gian tên phân cấp được cho thấy trong Hình 27-1."))
    b.append(fig(1, F.fig_f271()))

    b.append(h4("27.2.7 Vận hành", "27.2.7 Operation"))
    b.append(p("Có thể thiết lập kiểm tra phạm vi bổ sung trong HMI để xác "
               "thực dữ liệu nhập của người vận hành trước khi ghi xuống "
               "thiết bị. Các thông báo lỗi từ máy chủ trong khách OPC được "
               "cho thấy trong Hình 27-2."))
    b.append(fig(2, F.fig_f272()))

    b.append(h4("27.2.8 Quản lý màn hình", "27.2.8 Screen Management"))
    b.append(p("Hãy chia không gian màn hình thành các bảng, với một bảng "
               "dành riêng cho báo động; bảng này luôn nằm trên cùng và "
               "không thể bị che bởi các bảng khác để bảo đảm luôn nhìn "
               "thấy. Thông thường màn hình có các trường trên và dưới "
               "giữ nguyên ở mọi màn hình."))

    b.append(h4("27.2.9 Khách DDE", "27.2.9 DDE Client"))
    b.append(p("DDE đã được dùng trong nhiều ứng dụng HMI trước khi OPC ra "
               "đời. Một số phần mềm HMI vẫn dùng DDE và một số thiết bị "
               "chỉ có máy chủ DDE. Các ứng dụng kinh doanh như Excel cũng "
               "dựa vào DDE. Ứng dụng cổng cho phép chuyển dữ liệu giữa "
               "OPC và DDE."))
    b.append(p("Liên kết tới dữ liệu phải được nhập bằng tay vì DDE không "
               "hỗ trợ duyệt."))

    b.append(h4("27.2.10 Khách và truyền thông OPC-XML-DA",
                "27.2.10 OPC-XML-DA Client and Communication"))
    b.append(p("URL của máy và máy chủ OPC-XML-DA phải được nhập bằng tay."))
    b.append(p("Lấy mẫu dữ liệu có thể ở mức cơ bản hoặc nâng cao. Ở mức "
               "cơ bản, mọi giá trị đều được báo cáo mỗi lần; ở mức nâng "
               "cao, phản hồi chỉ chứa các giá trị đã thay đổi."))

    b.append(h4("27.2.11 ActiveX", "27.2.11 ActiveX"))
    b.append(p("Thành phần và điều khiển ActiveX là cách đơn giản để cung "
               "cấp đồ họa động, nhưng chúng cũng có sẵn dưới dạng trình "
               "xem tài liệu, công cụ báo cáo, trình điều khiển truyền "
               "thông, v.v.—dễ dàng thêm vào như một phần của HMI, miễn là "
               "HMI là một vùng chứa OLE."))

    b.append(h4("27.3 Xu hướng", "27.3 Trend"))
    b.append(p("OPC-HDA là công nghệ chính dùng để truy cập dữ liệu xu "
               "hướng lịch sử đã được ghi trong cơ sở dữ liệu."))

    b.append(h4("27.3.1 Thu thập dữ liệu lịch sử",
                "27.3.1 Historical Data Collection"))
    b.append(p("Phần mềm HMI gồm bộ ghi xu hướng, là một máy chủ OPC-HDA "
               "lấy mẫu và ghi dữ liệu vào cơ sở dữ liệu, đồng thời phản "
               "hồi các bản ghi lịch sử khi được khách hiển thị yêu cầu. "
               "Máy chủ tinh vi có thể lọc và xử lý dữ liệu cho khách."))

    b.append(h4("27.3.2 Cấu hình bộ ghi xu hướng",
                "27.3.2 Trend Logger Configuration"))
    b.append(p("Trước hết bộ ghi xu hướng phải thiết lập kết nối với cơ sở "
               "dữ liệu bên dưới, chẳng hạn như máy chủ cơ sở dữ liệu SQL. "
               "Việc này thường thực hiện qua ODBC hoặc OLE_DB và đòi hỏi "
               "cung cấp tên đăng nhập cùng mật khẩu."))
    b.append(p("Các nhóm tham số được tạo cho các tốc độ lấy mẫu khác nhau. "
               "Máy chủ OPC-HDA cũng có thể là khách OPC-DA để lấy dữ liệu "
               "thời gian thực mà nó ghi lại. Việc chọn tham số chỉ là chỉ "
               "và nhấp. Để giảm kích thước cơ sở dữ liệu, có thể cấu hình "
               "dải chết (deadband) và “tổng hợp” (aggregates). Thư viện "
               "thành phần ActiveX của bên thứ ba được cho thấy trong Hình "
               "27-3."))
    b.append(fig(3, F.fig_f273()))
    b.append(p("Tổng hợp nghĩa là tiền xử lý nhiều mẫu để lấy giá trị "
               "trung bình, nhỏ nhất, lớn nhất, tổng, v.v. Dải chết nghĩa "
               "là chỉ ghi lại những thay đổi đáng kể vượt quá giá trị đó. "
               "Cấu hình bộ ghi được cho thấy trong Hình 27-4."))
    b.append(fig(4, F.fig_f274()))

    b.append(h4("27.3.3 Hiển thị xu hướng", "27.3.3 Trend Display"))
    b.append(p("Màn hình biểu đồ xu hướng nhúng trong đồ họa HMI dùng "
               "OPC-HDA để truy cập dữ liệu từ máy chủ. Có thể “phát lại” "
               "dữ liệu, phóng to, phân tích và so sánh. Khách có thể hiển "
               "thị dữ liệu từ nhiều máy chủ."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("27.1 Introduction", "27.1 Introduction"))
    b.append(p("The human-machine interface (HMI) is the software application "
               "running in operator consoles that permits operators to "
               "visualize the process. Other common names for this type of "
               "software are “process visualization” or supervisory control "
               "and data acquisition (SCADA) software."))
    b.append(p("The primary aspects of HMI configuration are:"))
    b.append(ul([
        "graphics",
        "historical trend",
        "alarms",
        "reports",
        "scripts",
    ]))
    b.append(p("These capabilities may either be lumped into a single "
               "monolithic software application, or made available as "
               "individual components in a suite. Technologies such as the "
               "various flavors of OPC—as well as OLE_DB, VBA, and "
               "ActiveX—have made it very easy to configure and to use HMI "
               "software."))

    b.append(h4("27.2 Graphics, Components &amp; Controls",
                "27.2 Graphics, Components &amp; Controls"))
    b.append(p("OPC-DA is the primary technology used to get live data from "
               "all the underlying control and device networks through "
               "OPC-DA servers. Older HMI software may use DDE (Dynamic "
               "Data Exchange) instead."))

    b.append(h4("27.2.1 Live Data Access", "27.2.1 Live Data Access"))
    b.append(p("At the time graphic displays are created, designers using "
               "HMI software locate data in the OPC server by browsing the "
               "name space. Communication aspects are already configured "
               "in the server and need not be set in the HMI software."))

    b.append(h4("27.2.2 Direct OPC vs. Intermediate Database",
                "27.2.2 Direct OPC vs. Intermediate Database"))
    b.append(p("Different implementations of OPC-DA in HMI software access "
               "data either directly from the OPC server or through a "
               "separate OPC client application that maps the data to an "
               "intermediate database, such as a traditional device driver. "
               "When access is direct to the OPC server, parameters are "
               "simply chosen by pointing and clicking. Only parameters "
               "displayed or currently used are polled from networks and "
               "devices."))
    b.append(p("The use of an intermediate database requires tag renaming "
               "and additional configuration work. Drawbacks of an "
               "intermediate database include performance bottlenecks due "
               "to DDE and the fact that networks and devices may be polled "
               "even if the data is not displayed or used."))

    b.append(h4("27.2.3 OPC Communication", "27.2.3 OPC Communication"))
    b.append(p("Deep down in the “plumbing” of OPC, data exchange can be "
               "done in three different ways; some HMI software allows the "
               "designer to choose."))
    b.append(ul([
        "Asynchronous is the most common scheme, since it results in much "
        "better application performance because other tasks are not idle "
        "waiting to get the data back from the server.",
        "The synchronous scheme may result in sluggish application "
        "response, but may be necessary in conjunction with some VBA "
        "scripts.",
        "Subscription is a third option that reduces OPC transactions by "
        "transmitting data when changes exceed a specified deadband.",
    ]))
    b.append(p("Most applications use asynchronous mode and leave the user "
               "no option. OPC servers have mandatory and optional features "
               "(interfaces). Therefore, features available in one server "
               "may not be possible in another."))

    b.append(h4("27.2.4 Graphics Configuration",
                "27.2.4 Graphics Configuration"))
    b.append(p("HMI packages permit creating totally customizable and "
               "dynamically updated screens such as process flow mimic "
               "graphics, but often also generate standard displays such "
               "as overview, faceplate groups, point detail, tuning, etc. "
               "Templates and ActiveX components can be used to simplify "
               "consistent display creation. Variables are picked simply "
               "by browsing the server. Font, size, color, and other "
               "appearance aspects can be customized."))
    b.append(p("Mimic graphics is application-specific and is customized "
               "for every project. Ready made symbols for pumps, tanks, "
               "etc., make the design of true-to-life animated process "
               "visualization easy. Bar graph indication and dynamic level "
               "depiction will require the range to be entered."))

    b.append(h4("27.2.5 Semantics and Conversion",
                "27.2.5 Semantics and Conversion"))
    b.append(p("OPC does not specify the semantics, or meaning, of data. It "
               "just transfers values from server to client. Almost every "
               "industrial protocol and device has different "
               "representation."))
    b.append(p("For example, in one protocol, manual mode may be indicated "
               "by the value 16 in a specific parameter in a block, while "
               "in another protocol it may be indicated as a bit in a "
               "device-specific register. Some protocols use floating "
               "point measurement values while others use scaled integers. "
               "It is necessary to configure the graphics to show data "
               "coming in through different OPC servers in a consistent "
               "way if protocols are mixed. Frequently, it is necessary to "
               "use scaling and mathematical or logical expressions to "
               "convert the data. Enumerated parameters may have to be "
               "converted into text."))

    b.append(h4("27.2.6 OPC Status", "27.2.6 OPC Status"))
    b.append(p("With every OPC value there is a status that indicates the "
               "validity of the value from an OPC perspective. Usually the "
               "status is “Good” but if a client cannot get the data from "
               "the server, it is flagged as “Bad.” A hierarchical "
               "namespace browser is shown in Figure 27-1."))
    b.append(fig(1, F.fig_f271()))

    b.append(h4("27.2.7 Operation", "27.2.7 Operation"))
    b.append(p("Additional range checking can be set in the HMI to validate "
               "operator input before it is written to the device. Server "
               "error messages in the OPC client are shown in Figure 27-2."))
    b.append(fig(2, F.fig_f272()))

    b.append(h4("27.2.8 Screen Management", "27.2.8 Screen Management"))
    b.append(p("Divide the screen space into panels with one pane dedicated "
               "to alarms, which is always on top and cannot be hidden "
               "behind others to ensure it is always visible. Typically, "
               "the screens have top and bottom fields that remain the "
               "same in all displays."))

    b.append(h4("27.2.9 DDE Client", "27.2.9 DDE Client"))
    b.append(p("DDE was used in many HMI applications before OPC was "
               "introduced. Some HMI still use it, and some devices only "
               "have servers for DDE. Business applications like Excel also "
               "rely on DDE. Gateway applications allow data to be "
               "transferred between OPC and DDE."))
    b.append(p("The link to the data must be typed manually, as DDE does "
               "not support browsing."))

    b.append(h4("27.2.10 OPC-XML-DA Client and Communication",
                "27.2.10 OPC-XML-DA Client and Communication"))
    b.append(p("The URL for the OPC-XML-DA machine and server must be typed "
               "in manually."))
    b.append(p("Data polling may be either basic or advanced. Basic means "
               "all values are reported every time. Advanced means the "
               "response only contains values which have changed."))

    b.append(h4("27.2.11 ActiveX", "27.2.11 ActiveX"))
    b.append(p("ActiveX components and controls is a simple way of "
               "providing animated graphics, but these are also available "
               "in the form of document viewers, reporting tools, "
               "communication drivers, etc.—easily added as part of the "
               "HMI, provided it is an OLE container."))

    b.append(h4("27.3 Trend", "27.3 Trend"))
    b.append(p("OPC-HDA is the primary technology used to access historical "
               "trend data logged in a database."))

    b.append(h4("27.3.1 Historical Data Collection",
                "27.3.1 Historical Data Collection"))
    b.append(p("HMI software includes a trend logger, which is an OPC-HDA "
               "server that samples and logs data in a database and also "
               "responds with historical records when requested by a "
               "display client. Sophisticated servers can filter and "
               "process data for clients."))

    b.append(h4("27.3.2 Trend Logger Configuration",
                "27.3.2 Trend Logger Configuration"))
    b.append(p("The trend logger must first establish connection with the "
               "underlying database, such as a SQL database engine. This "
               "is typically done through ODBC or OLE_DB and requires login "
               "and password to be provided."))
    b.append(p("Groups of parameters are created for different sampling "
               "rates. The OPC-HDA server may be an OPC-DA client, as well, "
               "to get the live data it logs. Picking parameters is a "
               "matter of pointing and clicking. To reduce the size of the "
               "database, it is possible to configure deadband and "
               "“aggregates.” A third-party library of ActiveX components "
               "is shown in Figure 27-3."))
    b.append(fig(3, F.fig_f273()))
    b.append(p("Aggregates means preprocessing of multiple samples to "
               "obtain average, minimum, maximum, total, etc. Deadband "
               "means only significant changes exceeding this value are "
               "logged. The logger configuration is shown in Figure 27-4."))
    b.append(fig(4, F.fig_f274()))

    b.append(h4("27.3.3 Trend Display", "27.3.3 Trend Display"))
    b.append(p("A trend chart display embedded in the HMI graphics uses "
               "OPC-HDA to access data from the server. It is possible to "
               "“playback” data, zoom, analyze, and compare. A client can "
               "display data from many servers."))

    return "".join(b)
