# -*- coding: utf-8 -*-
"""ABOK Unit 29 - Software.

Middle prose module: sections 29.4 through 29.6 (PDF pp.369-372,
printed pp.377-380), in Vietnamese and English. Figures 29-3 and
29-4 are inserted at their first prose mentions. The integration
shell supplies the title page, the remaining sections, the
references, the author bio, the source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig29 as F


def body_vi():
    b = []

    b.append(h4("29.4 Cấu hình",
                "29.4 Configuration"))
    b.append(p("OPC rất dễ sử dụng từ phía client. Máy chủ (server) "
               "phải được cấu hình để cung cấp các tag dành riêng cho "
               "ứng dụng."))

    b.append(h4("29.4.1 Giao diện dữ liệu trực tiếp (OPC-DA và DDE)",
                "29.4.1 Live Data Interface (OPC-DA and DDE)"))
    b.append(p("Lý tưởng nhất là máy chủ OPC-DA được xây dựng dành "
               "riêng cho phần cứng cụ thể và tất cả các tag được tự "
               "động cấu hình trong máy chủ từ công cụ cấu hình thiết "
               "bị. Ví dụ, một trình xây dựng chiến lược điều khiển "
               "PLC cụ thể sẽ cấu hình danh sách các tag theo cấu trúc "
               "phân cấp, giống như trong chiến lược điều khiển. Khi "
               "không có máy chủ dành riêng, có thể dùng máy chủ giao "
               "thức chung, nhưng yêu cầu cấu hình thủ công. Ví dụ, "
               "cần cấu hình thủ công cổng và thanh ghi cho một máy "
               "chủ Modbus."))
    b.append(fig(3, F.fig_f293()))
    b.append(p("Máy chủ phổ dụng có thể được cấu hình cho các giao "
               "thức hiếm nhưng đơn giản, chẳng hạn như giao thức "
               "dùng trong cân điện tử. Phần mềm cũ dùng DDE thay vì "
               "OPC-DA và nhiều nhất chỉ thực hiện cấu hình bán tự "
               "động."))

    b.append(h4("29.4.2 Giao diện cơ sở dữ liệu lịch sử (OPC-HDA)",
                "29.4.2 Historical Database Interface (OPC-HDA)"))
    b.append(p("Ứng dụng ghi nhật ký xu hướng (trend logger) trong "
               "hệ thống mở có thể dùng OPC-DA để truy cập dữ liệu "
               "trực tiếp và ghi vào cơ sở dữ liệu, đồng thời cung "
               "cấp quyền truy cập cho các client thông qua OPC-HDA. "
               "OPC-HDA cũng có thể được dùng như một giao diện mở "
               "tới một ứng dụng lưu trữ lịch sử (historian) độc "
               "quyền."))

    b.append(h4("29.4.3 Báo động và Sự kiện trực tiếp (OPC-A&amp;E)",
                "29.4.3 Live Alarm &amp; Event (OPC-A&amp;E)"))
    b.append(p("OPC-A&amp;E có một số đặc thù về thuật ngữ, chẳng hạn "
               "như priority (độ ưu tiên) được gọi là severity (mức độ "
               "nghiêm trọng). Một alarm (báo động) được gọi là "
               "condition (tình trạng), và một event (sự kiện) được "
               "gọi là occurrence (lần xảy ra)."))
    b.append(p("Một trình tạo báo động trong hệ thống mở có thể dùng "
               "OPC-DA để truy cập dữ liệu trực tiếp và so sánh với "
               "các mức ngưỡng (trip levels), đồng thời dùng OPC-A&amp;E "
               "để truyền báo động và sự kiện tới các client theo các "
               "tiêu chí lọc được thiết lập dựa trên nguồn và độ ưu "
               "tiên. Máy chủ OPC-A&amp;E cũng có thể thu thập báo động "
               "và sự kiện từ các mạng hỗ trợ loại báo cáo này."))
    b.append(p("Không có giao diện OPC cho báo động và sự kiện lịch "
               "sử. Giao diện A&amp;E lịch sử có thể được cung cấp thay "
               "thế thông qua, ví dụ, OLE_DB."))

    b.append(h4("29.4.4 Marshalling OPC",
                "29.4.4 OPC Marshalling"))
    b.append(p("Có những phần mềm OPC tinh vi đáp ứng các nhu cầu đa "
               "dạng của ứng dụng. Để tích hợp ngang giữa các hệ "
               "thống con và các đơn vị đóng gói (package units) có "
               "máy chủ OPC-DA, người ta dùng một ứng dụng cầu nối "
               "(bridge), thông qua đó một máy chủ chuyển dữ liệu "
               "sang máy chủ kia. Một cách khác để thực hiện điều "
               "này, hiện chưa phổ biến, là công nghệ OPC-DX cho phép "
               "một máy chủ ghi trực tiếp vào máy chủ kia. Tương tự, "
               "phần mềm cung cấp các biến toàn cục (global variables) "
               "được chia sẻ bởi nhiều client. Ứng dụng có thể thực "
               "hiện các hàm toán học, chẳng hạn như chia tỷ lệ "
               "(scaling) và phép toán số học dựa trên nhiều tag. Cuối "
               "cùng, ứng dụng có thể đóng vai trò như một phễu "
               "(funnel), tập hợp dữ liệu từ nhiều máy chủ cho các "
               "client chỉ hỗ trợ số lượng máy chủ hạn chế."))

    b.append(h4("29.5 Tích hợp và Di chuyển hệ thống",
                "29.5 System Integration &amp; Migration"))
    b.append(p("Các hệ thống điều khiển hiện có trong nhà máy thường "
               "là độc quyền với kết nối rất ít hoặc không có. Dù mục "
               "tiêu dài hạn là thay thế các DCS cũ, điều này có thể "
               "không khả thi trong ngắn hạn."))

    b.append(h4("29.5.1 Chung tồn và Di chuyển hệ thống tự động hóa",
                "29.5.1 Automation System Coexistence &amp; Migration"))
    b.append(p("Khi nhà máy mở rộng, mô hình hệ thống điều khiển ban "
               "đầu không còn tương thích với hệ thống mới. Có sẵn "
               "máy chủ OPC cho nhiều DCS cũ, cho phép chung tồn với "
               "hệ thống mới cũng như di chuyển giai đoạn đầu thay "
               "thế các workstation. Nhờ OPC, dữ liệu từ phần cứng "
               "cũ và mới có thể được hiển thị trong cùng một đồ họa "
               "client."))

    b.append(h4("29.5.2 Lập trình",
                "29.5.2 Programming"))
    b.append(p("Trước đây, các nhà tích hợp hệ thống thường phải "
               "viết phần mềm đặc biệt để tích hợp một hệ thống. Điều "
               "này có thể, ví dụ, gồm việc viết trình điều khiển "
               "thiết bị (device driver) cho một PLC, hoặc cân điện "
               "tử để trò chuyện với DCS, hoặc để phần mềm điều khiển "
               "tiến trình nâng cao (advanced process control) trò "
               "chuyện với DCS. Các ví dụ khác có thể là viết phần "
               "mềm cho điều khiển mẻ (batch control) hoặc kiểm soát "
               "quá trình thống kê (statistical process control). Ngày "
               "nay, nhờ OPC, không cần trình điều khiển đặc biệt vì "
               "hầu hết các ứng dụng đã tương thích với nhau ngay khi "
               "cài đặt. Tương tự, mọi loại ứng dụng bạn cần đều có "
               "sẵn kèm OPC từ một số nhà cung cấp. Hơn nữa, hầu hết "
               "phần mềm trực quan hóa cho người vận hành đều có "
               "scripting VBA nhúng cho phép các chức năng khá phức "
               "tạp và có quyền truy cập vào toàn bộ dữ liệu OPC."))
    b.append(p("Trong những trường hợp hiếm hoi nhà tích hợp thực sự "
               "phải viết phần mềm, để có khả năng kết nối tốt nhất, "
               "phần mềm đó nên hỗ trợ các công nghệ phần mềm chính "
               "được dùng trong phần mềm có sẵn. Điều này bao gồm: "
               "các phiên bản OPC phù hợp, cũng như ODBC; phần mềm "
               "cũng nên là một thành phần ActiveX hoặc một vùng chứa "
               "tự động hóa OLE (OLE automation container). Điều này "
               "dẫn đến việc sử dụng ngôn ngữ lập trình C++ hoặc C# "
               "và môi trường phát triển Visual Studio."))

    b.append(h4("29.6 Khắc phục sự cố",
                "29.6 Troubleshooting"))
    b.append(p("Phần mềm có tập vấn đề riêng của nó."))

    b.append(h4("29.6.1 Khắc phục sự cố DCOM",
                "29.6.1 DCOM Troubleshooting"))
    b.append(p("Cấu hình DCOM gần như chắc chắn sẽ sai trừ khi tuân "
               "theo hướng dẫn một cách có hệ thống. Các vấn đề có "
               "thể xảy ra gồm máy chủ OPC không khởi động, không "
               "cung cấp dữ liệu hoặc khởi chạy nhiều phiên bản "
               "(instances). Vì lý do bảo mật, không có thông báo lỗi "
               "nào được hiển thị. Có sẵn công cụ hỗ trợ thiết lập và "
               "khắc phục sự cố DCOM."))

    b.append(h4("29.6.2 Khắc phục sự cố OPC",
                "29.6.2 OPC Troubleshooting"))
    b.append(p("Mỗi tag OPC đều chứa một trạng thái (status), giúp "
               "việc khắc phục sự cố OPC trở nên đơn giản sau khi "
               "DCOM đã được thiết lập. Các vấn đề như cấu hình máy "
               "chủ sai dễ dàng bị phát hiện. Máy chủ OPC bị dừng sẽ "
               "tự động khởi động lại. Nếu không có client nào sử "
               "dụng máy chủ OPC, nó sẽ tự động tắt."))
    b.append(p("OPC bao gồm các tính năng bắt buộc và tùy chọn. Do "
               "đó, các client và máy chủ đơn giản có thể không hoạt "
               "động giống như các phiên bản phức tạp hơn, nhưng tất "
               "cả đều hoạt động với mức chức năng tối thiểu được "
               "đảm bảo."))
    b.append(p("Có sẵn công cụ hỗ trợ khắc phục sự cố OPC (xem Hình "
               "29-4)."))
    b.append(fig(4, F.fig_f294()))

    b.append(h4("29.6.3 Các sự cố khác",
                "29.6.3 Other Troubles"))
    b.append(p("Hệ thống tự động hóa có thời gian hoạt động (mission "
               "times) rất dài; chúng chạy nhiều năm không ngừng. "
               "Việc cài đặt phần mềm mới có thể thay thế các tệp "
               "quan trọng bằng phiên bản mới hơn, dẫn đến hỏng hóc. "
               "Một ứng dụng được thiết kế kém có thể không giải "
               "phóng bộ nhớ không sử dụng, dẫn đến hỏng hóc cuối "
               "cùng."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("29.4 Configuration",
                "29.4 Configuration"))
    b.append(p("OPC is easy to use from the client end. The server "
               "has to be configured to provide the application "
               "specific tags."))

    b.append(h4("29.4.1 Live Data Interface (OPC-DA and DDE)",
                "29.4.1 Live Data Interface (OPC-DA and DDE)"))
    b.append(p("Ideally an OPC-DA server is native to the specific "
               "hardware and all the tags are automatically "
               "configured in the server from the device "
               "configuration tool. For example, a specific PLC "
               "control strategy builder configures the list of "
               "tags organized hierarchically, just as in the "
               "control strategy. In lieu of a native server, a "
               "generic protocol server can also be used, but "
               "requires manual configuration. For example, manual "
               "port and register configuration is required for a "
               "Modbus server."))
    b.append(fig(3, F.fig_f293()))
    b.append(p("Universal servers can be configured for rare but "
               "simple protocols such as those employed in weighing "
               "scales. Older software use DDE instead of OPC-DA "
               "and, at best, perform semi-automatic configuration."))

    b.append(h4("29.4.2 Historical Database Interface (OPC-HDA)",
                "29.4.2 Historical Database Interface (OPC-HDA)"))
    b.append(p("An open system trend logger application may use "
               "OPC-DA to access live data and log it to a database, "
               "while at the same time providing access for clients "
               "through OPC-HDA. OPC-HDA may also be used as an open "
               "interface to a proprietary historian application."))

    b.append(h4("29.4.3 Live Alarm &amp; Event (OPC-A&amp;E)",
                "29.4.3 Live Alarm &amp; Event (OPC-A&amp;E)"))
    b.append(p("OPC-A&amp;E has some terminology quirks, such as "
               "priority being called severity. An alarm is called "
               "a condition, and an event is called an occurrence."))
    b.append(p("An open system alarm generator may use OPC-DA to "
               "access live data and compare it to trip levels, "
               "while at the same time using OPC-A&amp;E to propagate "
               "alarms and events to the clients according to set "
               "filter criteria based on source and priority. An "
               "OPC-A&amp;E server may also capture alarms and events "
               "from networks supporting such reporting."))
    b.append(p("There is no OPC interface for historical alarms and "
               "events. Historical A&amp;E interface may instead be "
               "provided through, for example, OLE_DB."))

    b.append(h4("29.4.4 OPC Marshalling",
                "29.4.4 OPC Marshalling"))
    b.append(p("Clever OPC software exists to meet the diverse needs "
               "of applications. For horizontal integration between "
               "subsystems and package units with OPC-DA servers, a "
               "bridge application, through which one server passes "
               "data to the other, is used. Another means to achieve "
               "this, which has not yet become popular, is the "
               "OPC-DX technology that permits one server to write "
               "the other directly. Similarly, the software provides "
               "for global variables shared by many clients. The "
               "application can perform mathematical functions, such "
               "as scaling and arithmetic based on multiple tags. "
               "Lastly, the application can act as a funnel, "
               "aggregating data from multiple servers for clients "
               "supporting limited number of servers."))

    b.append(h4("29.5 System Integration &amp; Migration",
                "29.5 System Integration &amp; Migration"))
    b.append(p("Existing control systems found in plants are "
               "typically proprietary with little or no "
               "connectivity. Although the long-term objective is "
               "to replace legacy DCSs, it may not be feasible "
               "short-term."))

    b.append(h4("29.5.1 Automation System Coexistence &amp; Migration",
                "29.5.1 Automation System Coexistence &amp; Migration"))
    b.append(p("By the time a plant expands, the original control "
               "system model is not compatible with the new system. "
               "OPC servers are available for many legacy DCSs, "
               "enabling coexistence with new systems as well as a "
               "first phase migration replacing the workstations. "
               "Using OPC, data from the old and new hardware can be "
               "shown in the same client graphics."))

    b.append(h4("29.5.2 Programming",
                "29.5.2 Programming"))
    b.append(p("In the past, system integrators were often required "
               "to write special software in order to integrate a "
               "system. This may, for example, have included writing "
               "a device driver for a PLC, or weighing scale to talk "
               "to a DCS, or for advanced process control software "
               "to talk to a DCS. Other examples may include writing "
               "software for batch control or statistical process "
               "control. These days, thanks to OPC, special drivers "
               "are no longer required since most applications are "
               "compatible with each other right out of the box. "
               "Similarly, all the different kinds of applications "
               "you may need are available with OPC from some "
               "supplier. Moreover, most operator visualization "
               "software has embedded VBA scripting that permits "
               "relatively sophisticated functions and has access "
               "to all the OPC data."))
    b.append(p("In the rare cases that a system integrator actually "
               "has to write software, for best connectivity, it "
               "should support key software technologies used in "
               "off-the-shelf software. This includes: applicable "
               "flavors of OPC, as well as ODBC; the software should "
               "also be an ActiveX component or an OLE automation "
               "container. This inevitably leads to the use of the "
               "C++ or C# programming languages and the Visual Studio "
               "development environment."))

    b.append(h4("29.6 Troubleshooting",
                "29.6 Troubleshooting"))
    b.append(p("Software has its own set of problems."))

    b.append(h4("29.6.1 DCOM Troubleshooting",
                "29.6.1 DCOM Troubleshooting"))
    b.append(p("DCOM configuration will almost certainly be wrong "
               "unless instructions are followed methodically. "
               "Problems that may occur include OPC servers that "
               "don't start, don't supply data, or launch in multiple "
               "instances. For security reasons, no error messages "
               "are shown. Tools are available to assist in DCOM "
               "setup and troubleshooting."))

    b.append(h4("29.6.2 OPC Troubleshooting",
                "29.6.2 OPC Troubleshooting"))
    b.append(p("Every OPC tag includes a status that makes OPC "
               "troubleshooting simple once DCOM is set up. Problems "
               "such as incorrect server configuration are easy to "
               "detect. A stopped OPC server automatically restarts. "
               "If no client uses the OPC server, it will shut down "
               "automatically."))
    b.append(p("OPC includes mandatory and optional features. "
               "Therefore, simple clients and servers may not behave "
               "like their more sophisticated counterparts, but they "
               "all work with a guaranteed minimum of "
               "functionality."))
    b.append(p("Tools are available to assist in OPC troubleshooting "
               "(see Figure 29-4)."))
    b.append(fig(4, F.fig_f294()))

    b.append(h4("29.6.3 Other Troubles",
                "29.6.3 Other Troubles"))
    b.append(p("Automation systems have very long mission times; "
               "they run for years without stopping. Installing new "
               "software may replace critical files with a later "
               "version, resulting in failures. Poorly designed "
               "application may not be releasing unused memory "
               "resulting in an eventual failure."))

    return "".join(b)
