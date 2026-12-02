# -*- coding: utf-8 -*-
"""ABOK Unit 29 - Software.

Prose writer A: sections 29.1 through 29.3 in Vietnamese and English.
Figures 29-1 and 29-2 are inserted at their first prose mentions.
The integration shell supplies the later sections, the author bio, the
source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig29 as F


def body_vi():
    b = []

    b.append(h4("29.1 Giới thiệu và tổng quan",
                "29.1 Introduction &amp; Overview"))
    b.append(p("Một hệ thống tự động hóa hiện đại cần nhiều hơn khả năng cấu "
               "hình và giám sát. Vì vậy, trong những năm gần đây, hạ tầng "
               "phần mềm đã trở thành một tiêu chí ngày càng quan trọng khi "
               "lựa chọn hệ thống tự động hóa. Bởi vì các ứng dụng phải làm "
               "việc cùng nhau, một kiến trúc phần mềm mở lại càng quan "
               "trọng hơn."))
    b.append(p("Phần mềm chính là màn hình của người vận hành, nhưng phần "
               "mềm cũng xử lý điều khiển nâng cao, ghi log dữ liệu, báo "
               "cáo, v.v."))

    b.append(h4("29.1.1 Phần mềm tự động hóa",
                "29.1.1 Automation Software"))
    b.append(p("Những người khác nhau trong nhà máy cần những thông tin "
               "khác nhau. Phần mềm là một phần then chốt trong kiến trúc "
               "thông tin, hiển thị số đọc biến quá trình cho người vận "
               "hành và tính toán các chỉ số hiệu suất chính cho nhà quản "
               "lý. Các giao diện phần mềm chuẩn cho phép các ứng dụng "
               "trao đổi dữ liệu với nhau."))
    b.append(p("Nhiều công nghệ cùng tham gia tạo nên kiến trúc thông tin "
               "mở (xem Hình 29-1). Trong mô hình máy khách-máy chủ, một "
               "ứng dụng máy khách hiển thị dữ liệu từ một ứng dụng máy "
               "chủ như cơ sở dữ liệu hoặc nguồn phần cứng. Một giao diện "
               "máy khách-máy chủ cơ bản trong hệ điều hành Windows là "
               "Component Object Model (COM) của Microsoft, được mở rộng "
               "thành Distributed COM (DCOM) giữa các máy tính trong mạng. "
               "Để duyệt và trao đổi đơn giản dữ liệu tự động hóa trực "
               "tiếp, chẳng hạn các biến quá trình, công nghệ OLE for "
               "Process Control-Data Access (OPC-DA) đã được OPC Foundation "
               "phát triển. Một số phần mềm, đặc biệt là phần mềm không "
               "thuộc tự động hóa, vẫn dựa vào công nghệ Windows cũ gọi là "
               "Dynamic Data Exchange (DDE) để trao đổi dữ liệu trực tiếp, "
               "nhưng nó không nhanh và dễ dùng bằng OPC. Các báo động và "
               "sự kiện được truyền giữa các ứng dụng bằng công nghệ đăng "
               "ký và lọc OPC-A&amp;E. Các động cơ cơ sở dữ liệu được dùng "
               "để lưu cấu hình và dữ liệu lịch sử của nhà máy. Ở mức thấp, "
               "giao diện cơ sở dữ liệu dựa trên Structured Query Language "
               "(SQL), nhưng phần lớn ứng dụng lưu và truy xuất dữ liệu "
               "dùng giao diện mức cao hơn dựa trên Open DataBase "
               "Connectivity (ODBC), OLE for DataBase (OLE_DB) hoặc ActiveX "
               "Data Objects (ADO). Để truy cập dữ liệu lịch sử dễ dàng "
               "hơn, các hệ thống lưu lịch sử quá trình dùng "
               "OPC-Historical Data Access (OPC-HDA), cho phép duyệt và "
               "tổng hợp dữ liệu."))
    b.append(fig(1, F.fig_f291()))
    b.append(p("Khi phải tích hợp các hệ thống con không tương thích, chẳng "
               "hạn hệ thống điều khiển chính và một thiết bị đóng gói dùng "
               "mạng điều khiển Ethernet với các giao thức ứng dụng khác "
               "nhau, công nghệ OPC-Data eXchange (DX) cho phép một hệ "
               "thống ghi dữ liệu sang hệ thống kia. DCOM không thân thiện "
               "với tường lửa. Vì vậy, các công nghệ Web được dùng để đưa "
               "thông tin ra ngoài hệ thống tự động hóa. HyperText Transfer "
               "Protocol (HTTP) là giao thức vận chuyển thân thiện với "
               "tường lửa cho Internet, rất phù hợp cho việc này. Các định "
               "dạng cơ bản thường dùng để trao đổi dữ liệu trên Internet "
               "là HyperText Markup Language (HTML) và eXtensible Markup "
               "Language (XML). Dựa trên nền tảng này, OPC Foundation đã "
               "phát triển OPC-XML-DA dựa trên dịch vụ Web để truyền dữ "
               "liệu trực tiếp qua tường lửa, chẳng hạn từ hệ thống điều "
               "khiển tới phần còn lại của doanh nghiệp, dù hiệu năng thấp "
               "hơn DCOM. OPC-Unified Architecture (UA) sắp ra mắt sẽ cung "
               "cấp giao diện nhanh và thân thiện với tường lửa cho dữ liệu "
               "trực tiếp và lịch sử, cũng như báo động và sự kiện. Các "
               "chuỗi phức tạp như khởi động, dừng và vận hành mẻ được lập "
               "trình tốt nhất dưới dạng script. Visual Basic for "
               "Applications (VBA) là ngôn ngữ kịch bản được dùng trong "
               "nhiều ứng dụng tự động hóa. ActiveX là công nghệ thành "
               "phần bao gồm các điều khiển Windows như nút bấm, cũng như "
               "các biểu tượng động như máy bơm có thể đưa vào đồ họa là "
               "các OLE container. Các ứng dụng hỗ trợ OLE Automation cho "
               "phép đưa các ứng dụng khác vào đồ họa, chẳng hạn bảng tính "
               "Excel."))
    b.append(p("Phần mềm bảo đảm tính toàn vẹn dữ liệu bằng cách lưu trữ dưới "
               "dạng số thay vì ghi trên biểu đồ giấy. Các giao diện mở như "
               "OPC được hỗ trợ ở mức độ khác nhau. Hệ thống mở được xây "
               "dựng hoàn toàn quanh OPC, trong khi hệ thống độc quyền có "
               "thể chỉ có OPC như một giao diện tích hợp ngang bên ngoài "
               "cho phần mềm vốn là khối nguyên khối."))

    b.append(h4("29.1.2 Phân cấp phần mềm",
                "29.1.2 Software Hierarchy"))
    b.append(p("Phần mềm ở cấp tự động hóa có đặc điểm là tích hợp chặt chẽ, "
               "khối lượng dữ liệu nhỏ gần thời gian thực, trong khi phần "
               "mềm ở cấp doanh nghiệp là kết nối lỏng lẻo, khối lượng lớn "
               "dữ liệu dựa trên giao dịch."))

    b.append(h4("29.1.3 Lịch sử phần mềm tự động hóa",
                "29.1.3 History of Automation Software"))
    b.append(p("Trước kia, phải phát triển các trình điều khiển tùy chỉnh để "
               "các ứng dụng khác nhau trao đổi dữ liệu, nếu điều đó là có "
               "thể. Người dùng bức xúc vì không thể tự do chọn bất kỳ sự "
               "kết hợp nào giữa phần cứng và các ứng dụng phần mềm khác "
               "nhau. Nhà sản xuất cũng bức xúc vì phải liên tục phát "
               "triển trình điều khiển mới. Kết quả là OPC Foundation được "
               "thành lập để phát triển một công nghệ giải quyết vấn đề "
               "này. Nền tảng Windows phổ biến cùng giao diện OPC hiện đã "
               "giúp kết nối ứng dụng dễ dàng hơn nhiều."))

    b.append(h4("29.1.4 Sự tiến hóa của kiến trúc phần mềm",
                "29.1.4 Evolution of Software Architecture"))
    b.append(p("Các hệ thống điều khiển phân tán (DCS) thế hệ cũ có phần "
               "mềm độc quyền dạng khối nguyên khối, trong đó ứng dụng của "
               "bên thứ ba không thể thay thế phần mềm hiện có. Các giải "
               "pháp “PLC+HMI” thì mở nhưng đòi hỏi công cấu hình công "
               "phu. Giờ đây các giao diện OPC mang lại khả năng kết nối "
               "vừa mở vừa dễ sử dụng."))

    b.append(h4("29.2 Lợi ích, tiết kiệm và hoài nghi",
                "29.2 Benefits, Savings &amp; Doubts"))
    b.append(p("Kiến trúc phần mềm mở cho phép tiết kiệm cả chi phí đầu tư "
               "(CAPEX) lẫn chi phí vận hành (OPEX)."))

    b.append(h4("29.2.1 Hiện thực hóa lợi ích từ các chuẩn phần mềm",
                "29.2.1 Realizing Benefits from Software Standards"))
    b.append(p("Các giao diện OPC đã thúc đẩy sự ra đời của rất nhiều ứng "
               "dụng tự động hóa khác nhau có thể làm việc cùng với mọi "
               "loại phần cứng (xem Hình 29-2). Tất cả ứng dụng cần thiết "
               "có thể được kết hợp lại, bất kể nhà cung cấp, để tạo thành "
               "một giải pháp hoàn chỉnh. Có thể bổ sung thêm ứng dụng sau "
               "này để đáp ứng nhu cầu tương lai. Phần mềm cầu nối cho phép "
               "tích hợp ngang các hệ thống con và thiết bị đóng gói. "
               "Chất lượng kết nối được bảo đảm nhờ thử nghiệm và chứng "
               "nhận các sản phẩm máy khách và máy chủ."))
    b.append(fig(2, F.fig_f292()))
    b.append(p("Sự dễ dàng và hiệu năng của OPC giúp truy cập mọi dữ liệu "
               "liên quan, cho phép hệ thống làm được nhiều việc hơn. Việc "
               "thu thập dữ liệu thủ công không đúng lúc bị loại bỏ. Các "
               "công nghệ Web cho phép kết nối an toàn tới cấp doanh nghiệp "
               "qua tường lửa. Mọi ứng dụng máy khách truy cập các tag "
               "trong máy chủ OPC bằng cùng tên như trong một cơ sở dữ liệu "
               "tích hợp duy nhất. Máy khách và máy chủ OPC “cắm vào” nhau, "
               "chia sẻ dữ liệu mà không cần trình điều khiển hay phải ánh "
               "xạ thanh ghi sang tag. Từ máy khách, bạn chỉ cần trỏ và "
               "nhấn vào tag trong máy chủ; mọi máy khách đều thấy cùng "
               "dữ liệu được tổ chức theo cùng cách."))
    b.append(p("Giao diện phần mềm loại bỏ sự can thiệp của con người trong "
               "việc chuyển dữ liệu, từ đó loại bỏ lỗi đọc và nhập lại dữ "
               "liệu."))

    b.append(h4("29.2.2 Giảm chi phí đầu tư (CAPEX)",
                "29.2.2 Reducing Capital Expenditure (CAPEX)"))
    b.append(p("OPC đã hạ chi phí phần mềm vì không cần phát triển hàng loạt "
               "trình điều khiển khác nhau. Việc loại bỏ giao diện độc "
               "quyền bảo đảm giá phần mềm theo cơ chế thị trường. Các ứng "
               "dụng tích hợp chặt chẽ không còn đồng nghĩa với một DCS "
               "nguyên khối; điều đó cũng có thể đạt được bằng phần mềm dựa "
               "trên OPC. Thay vì trả nhiều hơn cho thứ mình không cần chỉ "
               "để đạt được khả năng tương thích, OPC cho phép bạn chọn "
               "giải pháp phù hợp nhất cho công việc từ nhiều ứng dụng. Một "
               "Manufacturing Intelligence System (MIS) dựa trên máy chủ "
               "SQL có thể được xây dựng với chi phí thấp và trong nhiều "
               "trường hợp có thể thay thế MES hoặc ERP."))
    b.append(p("OPC giảm công sức và chi phí tích hợp, đồng thời loại bỏ chi "
               "phí trình điều khiển tùy chỉnh. Chi phí đào tạo giảm vì OPC "
               "rất dễ dùng và hoạt động như nhau trên nhiều ứng dụng khác "
               "nhau. Công cụ khắc phục sự cố OPC cũng có sẵn từ nhiều nhà "
               "cung cấp với giá thị trường, thậm chí miễn phí."))
    b.append(p("Tính minh bạch của OPC giúp đội dự án mới tiếp quản dễ dàng "
               "sau đội ban đầu khi mở rộng. Vì OPC loại bỏ phần mềm nguyên "
               "khối, có thể thay đổi từng ứng dụng một khi nhu cầu về năng "
               "lực và công suất thay đổi."))

    b.append(h4("29.2.3 Giảm chi phí vận hành (OPEX)",
                "29.2.3 Reducing Operational Expenditure (OPEX)"))
    b.append(p("Giao diện mở cho phép gom dữ liệu từ phần cứng và cơ sở dữ "
               "liệu khác nhau. Sau đó có thể thêm phần mềm mới để cải "
               "thiện điều khiển và thực thi, trong khi một số người vận "
               "hành có thể được điều chuyển sang việc khác."))
    b.append(p("Dựa trên dữ liệu thực tế về tình trạng thiết bị, bảo trì dự "
               "báo có thể giảm chi phí và kỹ thuật viên có thể dành nhiều "
               "thời gian hơn để xử lý các vấn đề thực sự. Giảm phụ thuộc "
               "vào nhà cung cấp bảo đảm giá dịch vụ theo cơ chế thị "
               "trường. Khi hệ thống cũ trở nên khó và tốn kém để bảo trì, "
               "OPC cho phép di chuyển từng bước, thay thế máy trạm của "
               "người vận hành, máy in, v.v."))

    b.append(h4("29.2.4 Giải quyết các lo ngại về phần mềm",
                "29.2.4 Software Concerns Addressed"))
    b.append(p("Bảo mật có thể đạt được bằng nhiều cách. Trước hết, chỉ kết "
               "nối hệ thống điều khiển với mạng doanh nghiệp khi thật sự "
               "cần thiết. Triển khai bảo mật mạng bằng giải pháp tường lửa "
               "De-Militarized Zone (DMZ) và bảo mật phần mềm bằng cách dùng "
               "các cấp phân quyền khác nhau cùng xác thực bằng mật khẩu."))
    b.append(p("Áp dụng hệ thống mới dựa trên OPC không nhất thiết gây gián "
               "đoạn. Máy chủ OPC cho DCS thế hệ cũ giúp hệ thống mới có thể "
               "cùng tồn tại với hệ thống cũ, làm mượt quá trình di "
               "chuyển."))
    b.append(p("Hiệu năng OPC không đáng lo ngại. COM/DCOM là dạng nhị phân "
               "thay vì văn bản, nhờ đó bảo đảm hiệu năng rất tốt."))
    b.append(p("Công nghệ lỗi thời không đáng lo. Hãy bám vào giao diện mở "
               "và dùng sản phẩm mới nhất để tránh lỗi thời."))
    b.append(p("Tính sẵn sàng không đáng lo. OPC có thể được dự phòng để "
               "tăng tính sẵn sàng và phần mềm có thể chạy trên máy chủ "
               "chịu lỗi (fault-tolerant servers)."))
    b.append(p("Tích hợp với các hệ điều hành khác là có thể. OPC-XML-DA và "
               "OPC-UA sắp ra mắt cho phép tích hợp với các nền tảng không "
               "phải Windows."))

    b.append(h4("29.3 Thiết lập", "29.3 Setup"))
    b.append(p("Dù phần mềm hiện nay dễ cài đặt, cần chú ý đến cấp phép cũng "
               "như kết nối mạng qua tường lửa và miền (domain)."))

    b.append(h4("29.3.1 Thực thi ứng dụng", "29.3.1 Application Execution"))
    b.append(p("Máy chủ OPC thường nên luôn chạy và thường được thực thi "
               "như một dịch vụ NT hoặc được thiết lập tự động khởi động "
               "và đăng nhập khi bật nguồn."))

    b.append(h4("29.3.2 Kết nối mạng hệ thống", "29.3.2 System Networking"))
    b.append(p("OPC dựa trên DCOM được dùng bên trong hệ thống tự động hóa. "
               "Kết nối tới hệ thống doanh nghiệp hoặc Internet/mạng nội bộ "
               "được thực hiện qua tường lửa, dùng giao diện là công nghệ "
               "Web thay vì DCOM. Kết nối từ bên ngoài cũng có thể thực hiện "
               "bằng cách quay số vào remote access server (RAS) trên mạng. "
               "Một lựa chọn đa người dùng khác là dùng sơ đồ máy chủ "
               "terminal, nghĩa là máy tính đơn giản, hay “thin clients,” "
               "được dùng như terminal thụ động, trong khi mọi xử lý do một "
               "máy chủ mạnh thực hiện. Sơ đồ máy chủ terminal mang tính "
               "tập trung nên có vấn đề về tính sẵn sàng và hiệu năng."))

    b.append(h4("29.3.3 Thiết lập DCOM", "29.3.3 DCOM Setup"))
    b.append(p("Bảo mật truy cập mạng Windows có thể dựa trên sơ đồ workgroup "
               "hoặc domain. Workgroup chỉ tiện lợi cho hệ thống có rất ít "
               "máy tính. Cách tốt nhất để cấu hình xác thực và phân quyền "
               "là tạo các nhóm cho các vai trò người dùng khác nhau như "
               "người vận hành và quản trị viên."))
    b.append(p("Khi máy khách và máy chủ OPC nằm trên các máy tính khác nhau, "
               "phải thay đổi thiết lập DCOM và tường lửa Windows trên cả "
               "máy khách lẫn máy chủ để cho phép truy cập. Trước hết thực "
               "hiện cấu hình mặc định cho toàn máy tính, sau đó cấu hình "
               "tùy chỉnh thuộc tính, bảo mật và giao thức cho các thành "
               "phần liên quan."))
    b.append(p("Thông thường kết nối DCOM không được thực hiện ra ngoài hệ "
               "thống tự động hóa. Tuy nhiên, khi cần đưa OPC qua tường lửa "
               "hoặc qua môi trường có độ trễ, có thể dùng phần mềm đường "
               "hầm (tunneling). Các lựa chọn gồm tinh chỉnh thời gian chờ "
               "và số lần thử lại, dùng một cổng duy nhất, và bọc trong "
               "công nghệ Web."))

    b.append(h4("29.3.4 Giấy phép", "29.3.4 License"))
    b.append(p("Hầu hết phần mềm tự động hóa được kiểm soát cấp phép bằng "
               "soft key hoặc hard key. Soft key là một chuỗi ký tự nhập "
               "vào phần mềm. Chuỗi này được nhà sản xuất cung cấp dựa trên "
               "mã riêng của máy, lấy qua phần mềm tại thời điểm cài đặt. "
               "Hard key là một phần cứng cắm vào cổng của máy tính. Khóa "
               "cấp phép quy định tính năng được dùng, số tag được phép, "
               "v.v. Vì soft key gắn riêng với từng máy, việc chuyển từ máy "
               "bị hỏng sang máy mới có thể không đơn giản."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("29.1 Introduction &amp; Overview",
                "29.1 Introduction &amp; Overview"))
    b.append(p("A modern automation system needs more than just configuration "
               "and monitoring capability. Software infrastructure has "
               "therefore become an increasingly important criterion in "
               "recent years for selecting an automation system. Because the "
               "applications have to work together, an open software "
               "architecture is even more important."))
    b.append(p("Software is the operator display, but software also handles "
               "advanced control, data logging, reports, etc."))

    b.append(h4("29.1.1 Automation Software", "29.1.1 Automation Software"))
    b.append(p("Different plant people need different information. Software "
               "is a key part in the information architecture, displaying "
               "process variable readings to operators and computing key "
               "performance indexes to managers. Standard software "
               "interfaces permit applications to exchange data."))
    b.append(p("Several technologies are involved in open software "
               "architecture (see Figure 29-1). In a client-server scheme, a "
               "client application displays data from a server application "
               "such as a database or hardware source. A basic client-server "
               "interface is in the Windows operating system provided by "
               "Microsoft's Component Object Model (COM), extended by "
               "Distributed COM (DCOM) between networked computers. To "
               "provide simpler browsing and exchange of live automation "
               "system data, such as process variables, the OLE for Process "
               "Control-Data Access (OPC-DA) technology was developed by the "
               "OPC Foundation. Some software, particularly non-automation "
               "software, still rely on an old Windows technology called "
               "Dynamic Data Exchange (DDE) for live data exchange, but it "
               "is not as fast or easy to use as OPC. Alarms and events are "
               "propagated between applications using the OPC-A&amp;E "
               "subscription and filter technology. Database engines are "
               "used to store configurations and historical plant data. At a "
               "low level, database interface is based on Structured Query "
               "Language (SQL), but a higher interface based on Open "
               "DataBase Connectivity (ODBC), OLE for DataBase (OLE_DB), or "
               "ActiveX Data Objects (ADO) is used by most applications that "
               "store and retrieve data. To make access to historical data "
               "easier, process historians use OPC-Historical Data Access "
               "(OPC-HDA) that permits browsing and aggregation of data."))
    b.append(fig(1, F.fig_f291()))
    b.append(p("When incompatible subsystems must be integrated, such as a "
               "main control system and a package unit using Ethernet "
               "control networks based on different application protocols, "
               "the OPC-Data eXchange (DX) technology can be used for one "
               "system to write data in the other. DCOM is not "
               "firewall-friendly. Therefore Web technologies are used to "
               "bring information beyond the automation system. HyperText "
               "Transfer Protocol (HTTP) is a firewall-friendly transport "
               "protocol for the Internet, ideal for this task. Common basic "
               "formats to exchange data on the Internet are HyperText "
               "Markup Language (HTML) and eXtensible Markup Language (XML). "
               "Based on this, the OPC Foundation developed the Web services "
               "based OPC-XML-DA to communicate live data through a "
               "firewall, such as from a control system to the rest of the "
               "enterprise, albeit with lower performance than DCOM. The "
               "upcoming OPC-Unified Architecture (UA) will provide fast and "
               "firewall-friendly interface for live and historical data, as "
               "well as alarms and events. Complex sequences such as "
               "start-up, shutdown, and batch operations are best programmed "
               "as scripts. Visual Basic for Applications (VBA) is a "
               "scripting language used in many automation applications. "
               "ActiveX is a component technology that includes Windows "
               "controls, such as a button, as well as animated symbols such "
               "as pumps that can be included in graphics that are OLE "
               "containers. Applications that support OLE Automation make it "
               "possible to include other applications in the graphics, such "
               "as an Excel spreadsheet."))
    b.append(p("Software ensures data integrity by storing digitally, rather "
               "than recording on paper charts. Open interfaces like OPC are "
               "supported to a different degree. Open systems are built "
               "entirely around OPC, while proprietary systems may have OPC "
               "only as an external horizontal integration interface to "
               "otherwise monolithic software."))

    b.append(h4("29.1.2 Software Hierarchy", "29.1.2 Software Hierarchy"))
    b.append(p("The software at the automation-level can be characterized as "
               "tightly integrated, low volumes of data near real-time, "
               "while the software at the enterprise-level is loosely "
               "coupled, high volumes of transaction-based data."))

    b.append(h4("29.1.3 History of Automation Software",
                "29.1.3 History of Automation Software"))
    b.append(p("In the past, custom drivers had to be developed to make "
               "different applications exchange data, if at all possible. "
               "Users were frustrated at not being able to freely select any "
               "given combination of hardware and different software "
               "applications. Manufacturers were frustrated with endless "
               "development of new drivers. As a result, the OPC Foundation "
               "was formed to develop a technology to solve this problem. "
               "The ubiquitous Windows platform and the OPC interface have "
               "now made application connectivity much easier."))

    b.append(h4("29.1.4 Evolution of Software Architecture",
                "29.1.4 Evolution of Software Architecture"))
    b.append(p("Legacy distributed control systems (DCSs) had proprietary "
               "monolithic software, where third-party applications could "
               "not take the place of existing software. “PLC+HMI” solutions "
               "were open, but needed laborious configuration work. The OPC "
               "interfaces now provide connectivity that is both open and "
               "easy to use."))

    b.append(h4("29.2 Benefits, Savings &amp; Doubts",
                "29.2 Benefits, Savings &amp; Doubts"))
    b.append(p("An open software architecture enables both capital "
               "expenditure (CAPEX) and operational expenditure (OPEX) "
               "savings."))

    b.append(h4("29.2.1 Realizing Benefits from Software Standards",
                "29.2.1 Realizing Benefits from Software Standards"))
    b.append(p("The OPC interfaces have sparked the creation of a vast array "
               "of different automation applications that can work together "
               "with all kinds of hardware (see Figure 29-2). All the "
               "necessary applications can be combined together, regardless "
               "of supplier, to form a complete solution. More can also be "
               "added later to meet future needs. Bridging software enables "
               "horizontal integration of subsystems and package units. "
               "Quality connectivity is ensured by test and certification of "
               "client and server products."))
    b.append(fig(2, F.fig_f292()))
    b.append(p("The ease and performance of OPC makes access to all relevant "
               "data feasible, enabling systems to do more. Untimely manual "
               "data collection is eliminated. Web technologies enable "
               "secure connection to the enterprise level through firewalls. "
               "All client applications access the tags in the OPC servers "
               "by the same name as in a single integrated database. OPC "
               "clients and servers “plug-in,” sharing data without using "
               "drivers or having to map registers to tags. From the client "
               "you point and click to tags in the server, all clients see "
               "the same data organized the same way."))
    b.append(p("Software interfaces eliminate the need for human involvement "
               "in data transfer, thus eliminating data reading and re-entry "
               "errors."))

    b.append(h4("29.2.2 Reducing Capital Expenditure (CAPEX)",
                "29.2.2 Reducing Capital Expenditure (CAPEX)"))
    b.append(p("OPC has lowered cost of software, as scores of different "
               "drivers need not be developed. Eliminating proprietary "
               "interfaces ensures market-based software pricing. Tightly "
               "integrated applications no longer mean a monolithic DCS; "
               "this can also be achieved by software based on OPC. Rather "
               "than paying more for something you don't need in order to "
               "achieve compatibility, OPC permits you to select the right "
               "fit for the job from a wide selection of applications. A "
               "Manufacturing Intelligence System (MIS) based on a SQL "
               "server can be achieved at low cost and can in many cases be "
               "used in place of MES or ERP."))
    b.append(p("OPC reduces integration effort and cost and eliminates the "
               "expense of custom drivers. Training costs are reduced, as "
               "OPC is very easy to use and works the same across a wide "
               "range of different applications. OPC troubleshooting tools "
               "are also available from multiple suppliers at market-based "
               "prices, or even for free."))
    b.append(p("The transparency of OPC makes it easier for a new project "
               "team to pick up after the original team at the time of "
               "expansion. Since OPC eliminates monolithic software, it "
               "becomes possible to exchange applications one-by-one as "
               "capacity requirements grow and capability needs change."))

    b.append(h4("29.2.3 Reducing Operational Expenditure (OPEX)",
                "29.2.3 Reducing Operational Expenditure (OPEX)"))
    b.append(p("Open interfaces allow data from different hardware and "
               "databases to be pulled together. New software can then be "
               "added to improve control and execution while some operators "
               "can be reallocated."))
    b.append(p("Based on actual condition data, predictive maintenance can "
               "reduce cost, and technicians can spend more time fixing "
               "actual problems. Reduced vendor dependence ensures "
               "market-based service pricing. As legacy systems become hard "
               "and expensive to maintain, OPC permits a step-by-step "
               "migration, replacing operator workstations, printers, etc."))

    b.append(h4("29.2.4 Software Concerns Addressed",
                "29.2.4 Software Concerns Addressed"))
    b.append(p("Security may be achieved by several means. First, connect "
               "the control system to the enterprise network only if really "
               "necessary. Implement network security using De-Militarized "
               "Zone (DMZ) firewall solutions and software security by "
               "employing different authorization levels and password "
               "authentication."))
    b.append(p("Applying a new system based on OPC need not be disruptive. "
               "OPC servers for legacy DCS make it possible for new systems "
               "to coexist with old, smoothing the migration."))
    b.append(p("OPC performance is not a concern. COM/DCOM is binary, rather "
               "than text, thereby ensuring excellent performance."))
    b.append(p("Technology getting out of date need not be a worry. Stick to "
               "open interfaces and use the latest products to stave off "
               "obsolescence."))
    b.append(p("Availability need not be a concern. OPC can be made "
               "redundant for availability and software can run on "
               "fault-tolerant servers."))
    b.append(p("Integration with other operating systems is possible. "
               "OPC-XML-DA and the upcoming OPC-UA enable integration with "
               "non-Windows platforms."))

    b.append(h4("29.3 Setup", "29.3 Setup"))
    b.append(p("Although software is now easy to install, attention must be "
               "paid to licensing, as well as networking across firewalls "
               "and domains."))

    b.append(h4("29.3.1 Application Execution",
                "29.3.1 Application Execution"))
    b.append(p("OPC servers typically should always be running and are often "
               "executed as an NT service or set to automatically start and "
               "login at power on."))

    b.append(h4("29.3.2 System Networking", "29.3.2 System Networking"))
    b.append(p("DCOM-based OPC is used within the automation system. "
               "Connection to the enterprise system or Internet/intranet is "
               "done through a firewall, interfacing using Web technologies "
               "instead. External connection is also possible dialing in to "
               "a remote access server (RAS) on the network. Yet another "
               "multi-user option is to use a terminal server scheme, "
               "meaning that simple computers, or “thin clients,” are used "
               "as dumb terminals, while all processing is done by a "
               "powerful server. The terminal server scheme is centralized "
               "and, thus, has availability and performance issues."))

    b.append(h4("29.3.3 DCOM Setup", "29.3.3 DCOM Setup"))
    b.append(p("Windows network access security can either be based on a "
               "workgroup or a domain scheme. Workgroup is convenient only "
               "for systems involving very few computers. Authentication and "
               "authorization is best configured by creating groups for "
               "different user roles such as operators and administrators."))
    b.append(p("When OPC clients and servers are located in different "
               "computers, Windows DCOM and firewall settings must be "
               "modified in both client and server to enable access. First, "
               "the default configuration for the computer as a whole is "
               "done, followed by custom configuration of properties, "
               "security, and protocols for the relevant components."))
    b.append(p("Typically DCOM connections are not made outside the "
               "automation system. However, when it is necessary to bring "
               "OPC through a firewall or across media with latency, this "
               "can be done using tunneling software. Options include tuned "
               "timeout and retry times, use of a single port, and wrapping "
               "in Web technologies."))

    b.append(h4("29.3.4 License", "29.3.4 License"))
    b.append(p("Most automation software is license controlled using soft key "
               "or hard key. A soft key is a character string entered into "
               "the software. It is obtained from the manufacturer based on "
               "a machine specific code obtained through the software at the "
               "time of installation. A hard key is a piece of hardware that "
               "plugs into a computer port. The license key controls what "
               "features can be used, how many tags it may have, etc. Since "
               "the soft key is machine-specific, it may not be trivial to "
               "change from a failed machine to a new one."))

    return "".join(b)
