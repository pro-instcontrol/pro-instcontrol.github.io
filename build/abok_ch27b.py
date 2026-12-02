# -*- coding: utf-8 -*-
"""ABOK Unit 27 - Operator Interface.

Middle prose module: sections 27.3.4 through 27.5.2 (PDF pp.348-350,
printed pp.355-357), in Vietnamese and English. Figures 27-5 through
27-8 are inserted at their first prose mentions. The integration shell
supplies the title page, the remaining sections, the author bio, the
source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig27 as F


def body_vi():
    b = []

    b.append(h4("27.3.4 Cấu hình trình xem biểu đồ xu hướng",
                "27.3.4 Trend Chart Viewer Configuration"))
    b.append(p("Tùy theo sở thích của người vận hành, có thể chọn các kiểu "
               "hiển thị khác nhau:"))
    b.append(ul([
        "biểu đồ dải (strip chart)",
        "biểu đồ tròn (circular chart)",
        "đồ thị X-Y (X-Y plot)",
    ]))
    b.append(p("Hãy đặt khoảng thời gian, hay chu kỳ, được bao phủ trong màn "
               "hình. Các nét vẽ (pen) cần hiển thị được chọn đơn giản bằng "
               "cách duyệt máy chủ OPC-HDA. Có thể áp dụng phạm vi tùy "
               "chỉnh. Có thể chọn các tổng hợp (aggregates) như trung "
               "bình, nhỏ nhất, lớn nhất và tổng; dải chết (deadband) chỉ "
               "ghi lại những thay đổi vượt quá giá trị quy định. Màu sắc, "
               "lưới, kích thước và các khía cạnh bề ngoài khác cũng có "
               "thể đặt. Cấu hình của một nét vẽ được cho thấy trong Hình "
               "27-5."))
    b.append(fig(5, F.fig_f275()))

    b.append(h4("27.3.5 Xu hướng dữ liệu thời gian thực",
                "27.3.5 Live Data Trend"))
    b.append(p("Có thể hiển thị trực tiếp dữ liệu xu hướng thời gian thực "
               "từ máy chủ OPC-DA cùng với xu hướng lịch sử từ máy chủ "
               "OPC-HDA, để so sánh dữ liệu thời gian thực với dữ liệu lịch "
               "sử."))

    b.append(h4("27.3.6 Làm việc với xu hướng thời gian thực và lịch sử",
                "27.3.6 Working with Live and Historical Trends"))
    b.append(p("Có thể “quay ngược thời gian” bằng cách cuộn qua lại, phát "
               "lại các giá trị như đã được ghi. Có thể phóng to và xem "
               "giá trị nhỏ nhất, lớn nhất cùng các thống kê khác. Có thể "
               "thêm nét vẽ bằng cách kéo giá trị vào biểu đồ xu hướng. Có "
               "thể so sánh một mẻ hiện tại với một “lần chạy lý tưởng” "
               "trong quá khứ. Cũng có thể thêm chú thích, như được cho "
               "thấy trong Hình 27-6."))
    b.append(fig(6, F.fig_f276()))

    b.append(h4("27.4 Báo động", "27.4 Alarms"))
    b.append(p("OPC-A&amp;E là công nghệ chính dùng để truyền báo động và "
               "sự kiện. Máy chủ OPC-A&amp;E có thể tạo báo động trên các "
               "giá trị được giám sát, hoặc ghi nhận báo động được phát "
               "hiện trong thiết bị và truyền qua mạng. Các khách "
               "OPC-A&amp;E gồm màn hình báo động và bộ ghi báo động."))

    b.append(h4("27.4.1 Bộ tạo báo động", "27.4.1 Alarm Generator"))
    b.append(p("Phần mềm HMI gồm bộ tạo báo động giám sát biến để phát "
               "hiện các điều kiện mức và độ lệch như hi-hi, hi, lo và "
               "lo-lo:"))
    b.append(ul([
        "hi-hi",
        "hi",
        "lo",
        "lo-lo",
    ]))
    b.append(p("Cấu hình là tạo một vùng sự kiện, tức tổ chức phân cấp của "
               "các báo động, đặt giới hạn và độ ưu tiên. Máy chủ bộ tạo "
               "báo động OPC-A&amp;E cũng là khách OPC-DA: biến được chọn "
               "bằng cách duyệt máy chủ OPC-DA, sau đó chọn điều kiện báo "
               "động, mức ngắt và độ ưu tiên. Các tùy chọn khác có thể gồm "
               "vô hiệu hóa “first-out”, triệt tiêu và độ trễ "
               "(hysteresis)."))
    b.append(p("Có xu hướng tạo quá nhiều báo động, dẫn đến báo động phiền "
               "nhiễu và bão hòa báo động. Vì vậy, hãy tạo báo động một "
               "cách tiết chế và gán độ ưu tiên có hệ thống. Cấu hình bộ "
               "tạo báo động được cho thấy trong Hình 27-7."))
    b.append(fig(7, F.fig_f277()))

    b.append(h4("27.4.2 Màn hình báo động", "27.4.2 Alarm Display"))
    b.append(p("Màn hình tổng hợp báo động có thể được nhúng trong đồ họa "
               "HMI; nó hiển thị báo động dưới dạng danh sách và cho phép "
               "người vận hành xác nhận. Khách hiển thị OPC-A&amp;E có thể "
               "đăng ký báo động từ nhiều máy chủ. Các khía cạnh truyền "
               "thông đã được cấu hình sẵn trong máy chủ và không cần đặt "
               "trong phần mềm HMI."))

    b.append(h4("27.4.3 Lọc tại máy chủ", "27.4.3 Server Filtering"))
    b.append(p("Khi màn hình báo động và khách bộ ghi đăng ký báo động từ "
               "máy chủ, chúng khai báo bộ lọc để máy chủ sàng lọc những "
               "báo động mà từng khách quan tâm. Việc lọc dựa trên:"))
    b.append(ul([
        "vùng (area)",
        "kiểu (type)",
        "độ ưu tiên (priority)",
    ]))

    b.append(h4("27.4.4 Trường dữ liệu báo động &amp; sự kiện",
                "27.4.4 Alarm &amp; Event Data Field"))
    b.append(p("Không phải mọi thông tin từ máy chủ A&amp;E đều cần cho "
               "việc hiển thị, ghi cơ sở dữ liệu hoặc in. Hãy chọn các "
               "trường dữ liệu cần quan tâm khi cấu hình khách "
               "OPC-A&amp;E. Các trường dữ liệu thường gặp gồm:"))
    b.append(ul([
        "Ack...",
        "Age",
        "Tag",
        "Type",
        "Description",
        "Server Name",
        "Group Name",
        "Alarm State",
        "Time",
        "Priority",
        "Value",
        "Units",
        "Quality",
    ]))
    b.append(p("Việc chọn cột cho các trường dữ liệu được cho thấy trong "
               "Hình 27-8."))
    b.append(fig(8, F.fig_f278()))

    b.append(h4("27.4.5 Màn hình tổng hợp báo động",
                "27.4.5 Alarm Summary Display"))
    b.append(p("Màn hình tổng hợp báo động là một khách OPC-A&amp;E. Cấu "
               "hình màn hình gồm thiết lập bộ lọc đăng ký, chọn trường dữ "
               "liệu và cấu hình bề ngoài như màu nền. Độ ưu tiên được phân "
               "biệt bằng màu sắc, nhấp nháy và âm thanh."))
    b.append(p("Bảng báo động luôn nằm trên cùng và không thể bị che bởi "
               "các bảng khác, nhờ đó luôn nhìn thấy."))

    b.append(h4("27.4.6 Làm việc với báo động và sự kiện",
                "27.4.6 Working with Alarms and Events"))
    b.append(p("Trong màn hình tổng hợp báo động, báo động có thể được sắp "
               "xếp theo trình tự thời gian hoặc theo tiêu chí khác như độ "
               "ưu tiên. Báo động có thể được xác nhận và ghi chú."))

    b.append(h4("27.4.7 Cấu hình bộ ghi báo động",
                "27.4.7 Alarm Logger Configuration"))
    b.append(p("Bộ ghi báo động là một khách OPC-A&amp;E. Cấu hình bộ ghi "
               "gồm thiết lập bộ lọc đăng ký, chọn trường dữ liệu và quyết "
               "định ghi vào cơ sở dữ liệu hay máy in."))
    b.append(p("Bộ ghi cơ sở dữ liệu trước hết phải thiết lập kết nối với "
               "cơ sở dữ liệu bên dưới, chẳng hạn máy chủ cơ sở dữ liệu "
               "SQL, thường qua ODBC hoặc OLE_DB với tên đăng nhập và mật "
               "khẩu. Không có phiên bản OPC cho A&amp;E lịch sử."))

    b.append(h4("27.5 Báo cáo", "27.5 Reports"))
    b.append(p("Xu hướng lịch sử cũng như dữ liệu báo động và sự kiện được "
               "lưu trong cơ sở dữ liệu. ODBC và OLE_DB là các công nghệ mở "
               "chính dùng để trích dữ liệu từ cơ sở dữ liệu nhằm tạo báo "
               "cáo theo tiêu chí lọc. Màn hình báo cáo có thể được nhúng "
               "trong đồ họa hoặc là công cụ độc lập. Thường thì ứng dụng "
               "ghi và công cụ báo cáo có quan hệ bán độc quyền. Nếu không "
               "có chuẩn mở, việc trích dữ liệu từ cơ sở dữ liệu gần như "
               "không thể."))

    b.append(h4("27.5.1 Cấu hình", "27.5.1 Configuration"))
    b.append(p("Bộ ghi xu hướng lịch sử và bộ ghi báo động/sự kiện thường "
               "có công cụ báo cáo đi kèm được cấu hình sẵn để trích thông "
               "tin từ cơ sở dữ liệu và trình bày theo bố cục định sẵn. "
               "Cấu hình báo cáo HMI có thể gồm thiết kế định dạng báo cáo "
               "và chọn thời điểm tạo báo cáo. Các lịch phổ biến gồm:"))
    b.append(ul([
        "hàng ngày",
        "hàng tuần",
        "hàng tháng",
    ]))

    b.append(h4("27.5.2 Báo cáo báo động", "27.5.2 Alarm Report"))
    b.append(p("Báo cáo báo động được cấu hình bằng cách chọn cơ sở dữ liệu "
               "và bảng, xác định bộ lọc phù hợp và chọn trình bày trên màn "
               "hình hoặc bản in."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("27.3.4 Trend Chart Viewer Configuration",
                "27.3.4 Trend Chart Viewer Configuration"))
    b.append(p("Different display types can be selected, depending on "
               "operator preference:"))
    b.append(ul([
        "strip chart",
        "circular chart",
        "X-Y plot",
    ]))
    b.append(p("Set the time span, or period, covered in the display. The "
               "pens to be displayed are picked by simply browsing the "
               "OPC-HDA server. Customized ranges can be applied. Aggregates "
               "such as average, minimum, maximum, and total can be "
               "selected, and a deadband logs only changes exceeding the "
               "specified value. Colors, grids, size, and other appearance "
               "aspects can also be set. The configuration of a pen is shown "
               "in Figure 27-5."))
    b.append(fig(5, F.fig_f275()))

    b.append(h4("27.3.5 Live Data Trend", "27.3.5 Live Data Trend"))
    b.append(p("Live trend data can be displayed directly from an OPC-DA "
               "server together with historical trend from an OPC-HDA "
               "server, so live and historical data can be compared."))

    b.append(h4("27.3.6 Working with Live and Historical Trends",
                "27.3.6 Working with Live and Historical Trends"))
    b.append(p("It is possible to “go back in time” by scrolling back and "
               "forth, playing back the values as they were logged. It is "
               "possible to zoom, and to see minimum, maximum, and other "
               "statistics. Pens can be added by dragging values into the "
               "trend chart. A current batch can be compared against an "
               "“ideal run” from the past. Annotations can also be "
               "included, as shown in Figure 27-6."))
    b.append(fig(6, F.fig_f276()))

    b.append(h4("27.4 Alarms", "27.4 Alarms"))
    b.append(p("OPC-A&amp;E is the primary technology used to propagate "
               "alarms and events. An OPC-A&amp;E server can either generate "
               "alarms on monitored values or capture alarms detected in "
               "devices and communicated over the network. OPC-A&amp;E "
               "clients include the alarm display and the alarm logger."))

    b.append(h4("27.4.1 Alarm Generator", "27.4.1 Alarm Generator"))
    b.append(p("HMI software includes an alarm generator that monitors "
               "variables to detect level and deviation conditions such as "
               "hi-hi, hi, lo, and lo-lo:"))
    b.append(ul([
        "hi-hi",
        "hi",
        "lo",
        "lo-lo",
    ]))
    b.append(p("Configuration is a matter of creating an event area, a "
               "hierarchical organization of the alarms, setting limits, "
               "and priorities. The OPC-A&amp;E alarm generator server is "
               "also an OPC-DA client: variables are picked by browsing the "
               "OPC-DA server, then alarm condition, trip levels, and "
               "priority are chosen. Other options may include “first-out” "
               "disarm, suppression, and hysteresis."))
    b.append(p("There is a tendency to create too many alarms, resulting in "
               "nuisance alarms and alarm flooding. Therefore, create alarms "
               "sparingly and assign priorities systematically. The alarm "
               "generator configuration is shown in Figure 27-7."))
    b.append(fig(7, F.fig_f277()))

    b.append(h4("27.4.2 Alarm Display", "27.4.2 Alarm Display"))
    b.append(p("An alarm summary display may be embedded in the HMI "
               "graphics; it displays alarms as a list and permits the "
               "operator to acknowledge them. An OPC-A&amp;E display client "
               "can subscribe to alarms from many servers. Communication "
               "aspects are already configured in the server and need not be "
               "set in the HMI software."))

    b.append(h4("27.4.3 Server Filtering", "27.4.3 Server Filtering"))
    b.append(p("When alarm displays and logger clients subscribe to alarms "
               "from servers, they specify filters so the server sifts out "
               "the alarms each client is interested in. Filtering is based "
               "on:"))
    b.append(ul([
        "area",
        "type",
        "priority",
    ]))

    b.append(h4("27.4.4 Alarm &amp; Event Data Field",
                "27.4.4 Alarm &amp; Event Data Field"))
    b.append(p("Not all information from the A&amp;E server may be of "
               "interest for display, database logging, or printing. Select "
               "the data fields of interest when the OPC-A&amp;E client is "
               "configured. Typical data fields include:"))
    b.append(ul([
        "Ack...",
        "Age",
        "Tag",
        "Type",
        "Description",
        "Server Name",
        "Group Name",
        "Alarm State",
        "Time",
        "Priority",
        "Value",
        "Units",
        "Quality",
    ]))
    b.append(p("Selecting columns for the data fields is shown in Figure "
               "27-8."))
    b.append(fig(8, F.fig_f278()))

    b.append(h4("27.4.5 Alarm Summary Display",
                "27.4.5 Alarm Summary Display"))
    b.append(p("An alarm summary display is an OPC-A&amp;E client. "
               "Configuring the display includes setting up the subscription "
               "filters, selecting data fields, and configuring appearance "
               "such as background color. Priorities are distinguished using "
               "different colors, blinking, and sound."))
    b.append(p("The alarm pane is always on top and cannot be hidden behind "
               "others, so it is always visible."))

    b.append(h4("27.4.6 Working with Alarms and Events",
                "27.4.6 Working with Alarms and Events"))
    b.append(p("In the alarm summary display, alarms can be sorted "
               "chronologically or by other criteria such as priority. "
               "Alarms can be acknowledged and comments entered."))

    b.append(h4("27.4.7 Alarm Logger Configuration",
                "27.4.7 Alarm Logger Configuration"))
    b.append(p("An alarm logger is an OPC-A&amp;E client. Configuring the "
               "logger includes setting up the subscription filters, "
               "selecting data fields, and configuring whether logging is "
               "done to the database or printer."))
    b.append(p("The database logger must first establish connection with "
               "the underlying database, such as a SQL database engine, "
               "typically through ODBC or OLE_DB with a login and password. "
               "There is no OPC flavor for historical A&amp;E."))

    b.append(h4("27.5 Reports", "27.5 Reports"))
    b.append(p("Historical trend as well as alarm and event data is stored "
               "in a database. ODBC and OLE_DB are the primary open "
               "technologies used to extract data from databases to generate "
               "reports based on some filter criteria. The report display may "
               "be embedded into graphics or may be a stand-alone tool. "
               "Usually the logging application and reporting tool have a "
               "semi-proprietary relationship. Without open standards, "
               "extracting data from a database is nearly impossible."))

    b.append(h4("27.5.1 Configuration", "27.5.1 Configuration"))
    b.append(p("Historical trend loggers and alarm and event loggers usually "
               "have an accompanying reporting tool preconfigured to extract "
               "information from the database and present it according to "
               "predefined layouts. HMI report configuration may include "
               "designing the report format and selecting when the report "
               "shall be generated. Common schedules include:"))
    b.append(ul([
        "daily",
        "weekly",
        "monthly",
    ]))

    b.append(h4("27.5.2 Alarm Report", "27.5.2 Alarm Report"))
    b.append(p("An alarm report is configured by selecting the database and "
               "table, defining appropriate filters, and selecting on-screen "
               "or print presentation."))

    return "".join(b)
