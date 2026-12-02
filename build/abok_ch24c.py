# -*- coding: utf-8 -*-
"""ABOK Unit 24 - Topic 24, Industrial Networks.

Final prose module: sections 24.2.9 through 24.3 (PDF pp.319-325, printed
pp.325-331), in Vietnamese and English. It owns Figure 24-12 and Figure
24-13, all three tables (24-1 through 24-3), the seven-item RLL definition
list and the single eight-item bibliography. The shell supplies the h2/h3,
the topic highlights, modules A and B, the joint author-bios heading, the
source note and the copyright. Each language body has eight h4 headings.
"""
from abok_common import h4, p, ul, refs, fig
import abokfig24 as F
import abok_tbl241 as T

REFS_VI = [
    "Caro, Richard H. (Dick). <i>Automation Network Selection</i>. ISA, 2004.",
    "ANSI/ISA-50.02, Part 2-1992 – <i>Fieldbus Standard for Use in Industrial "
    "Control Systems Part 2: Physical Layer Specification and Service "
    "Definition</i>.",
    "Web site: Profibus International http://www.profibus.com",
    "Web site: WorldFIP http://www.worldfip.org",
    "Web site: Interbus http://www.interbusclub.com",
    "Web site: SDS http://content.honeywell.com/sensing/prodinfo/sds/",
    "IEC 61158-2003-04 – <i>Digital data communications for measurement and "
    "control – Fieldbus for use in industrial control systems</i>.",
    "IEC 61804-2-2004 – <i>Function blocks (FB) for process control – Part 2: "
    "Specification of FB concept and Electronic Device Description Language "
    "(EDDL)</i>.",
]

REFS_EN = [
    "Caro, Richard H. (Dick). <i>Automation Network Selection</i>. ISA, 2004.",
    "ANSI/ISA-50.02, Part 2-1992 – <i>Fieldbus Standard for Use in Industrial "
    "Control Systems Part 2: Physical Layer Specification and Service "
    "Definition</i>.",
    "Web site: Profibus International http://www.profibus.com",
    "Web site: WorldFIP http://www.worldfip.org",
    "Web site: Interbus http://www.interbusclub.com",
    "Web site: SDS http://content.honeywell.com/sensing/prodinfo/sds/",
    "IEC 61158-2003-04 – <i>Digital data communications for measurement and "
    "control – Fieldbus for use in industrial control systems</i>.",
    "IEC 61804-2-2004 – <i>Function blocks (FB) for process control – Part 2: "
    "Specification of FB concept and Electronic Device Description Language "
    "(EDDL)</i>.",
]


def body_vi():
    b = []

    b.append(h4("24.2.9 Modbus", "24.2.9 Modbus"))
    b.append(p("Modbus ở mọi dạng của nó là bus cấp điều khiển phổ biến nhất. "
               "Modicon, hiện là một tên thương hiệu của Schneider Electric, "
               "ban đầu tạo ra Modbus như một phương thức để máy tính thu "
               "thập thông tin và điều khiển hoạt động của các PLC của họ. "
               "Mô hình dữ liệu của mọi PLC là một tập các thanh ghi có thể "
               "đánh địa chỉ, được tổ chức thành các nhóm I/O, relay điều "
               "khiển, đầu vào analog, đầu ra analog và biến. I/O của PLC "
               "được tổ chức sao cho mỗi thiết bị đầu vào rời rạc số xuất "
               "hiện như một bit duy nhất trong các thanh ghi I/O theo vị trí "
               "của nó trong phần cứng I/O. Điều này thường có nghĩa là đầu ra "
               "rời rạc số thường được xếp chung trong một số thanh ghi, đòi "
               "hỏi một mặt nạ thanh ghi (register mask) để xác định các đầu "
               "ra."))
    b.append(p("Lệnh Modbus cung cấp cách chuyển nội dung của một hoặc nhiều "
               "thanh ghi từ PLC tới thiết bị chủ, có thể là máy tính hoặc một "
               "PLC khác. Tập lệnh Modbus đã rất phổ biến khi mới được tạo ra "
               "năm 1979 đến mức nó thường được sao chép cho các PLC khác. Dạng "
               "phái sinh phổ biến nhất của Modbus là J-Bus, được Siemens, "
               "Telemechanique và nhiều nhà cung cấp PLC nhỏ hơn khác dùng làm "
               "giao thức truy cập thứ cấp trên nhiều PLC không có nguồn gốc "
               "từ Modicon. Ý tưởng đằng sau Modbus — một tập lệnh thao tác "
               "trên các thanh ghi 16-bit — đã được mọi nhà cung cấp PLC sử "
               "dụng, cũng như bởi ISO 9506 Manufacturing Message "
               "Specification (MMS). Ngoài ra, Modbus tiếp tục là giao thức "
               "phổ biến nhất dùng trong SCADA (supervisory control and data "
               "acquisition). Cấu trúc tương tự cũng được dùng trong OPC/DA."))
    b.append(p("Cùng một tập lệnh Modbus đã được triển khai trên nhiều lớp "
               "vật lý khác nhau. Bảng 24-1 liệt kê các lớp vật lý dùng cho "
               "Modbus, cũng được minh họa trong Hình 24-12."))
    b.append(T.modbus_physical_layers("vi"))
    b.append(fig(12, F.fig_f2412()))
    b.append(p("Ban đầu Modbus được phát triển để hoạt động trên một đường "
               "nối tiếp không đồng bộ, hiện được định nghĩa bởi chuẩn "
               "ANSI/EIA/TIA-232F. Điều này làm nó tương thích với modem cổng "
               "nối tiếp mà không cần định nghĩa thêm. Khi các đơn vị kết thúc "
               "từ xa (RTU) được phát triển cho hệ thống SCADA, Modbus là lựa "
               "chọn tự nhiên làm giao thức truyền tải qua các đường truyền "
               "nối tiếp quay số. Phiên bản này của Modbus được gọi là "
               "Modbus/ASCII, và vẫn rất phổ biến cho nhiều ứng dụng, không "
               "chỉ RTU."))
    b.append(p("Trong các nhà máy tại chỗ, nơi nhiều PLC cần được nối với một "
               "máy tính duy nhất, Modbus/ASCII bị coi là quá chậm và không hỗ "
               "trợ truyền thông đa nhánh (multidrop). Với các ứng dụng này, "
               "Modbus được triển khai trên xe buýt nối tiếp đa nhánh "
               "ANSI/EIA/TIA-485 như Modbus/RTU. Xe buýt 485 dùng đường tín "
               "hiệu vi sai cân bằng, cho phép khoảng cách lớn hơn nhiều, tốc "
               "độ cao hơn nhiều và khả năng chống nhiễu tốt hơn 232F trên cáp "
               "xoắn đôi. Đây vẫn là lựa chọn rất phổ biến để triển khai "
               "Modbus."))
    b.append(p("Schneider/Modicon cũng hỗ trợ một phiên bản Modbus gọi là "
               "Modbus Plus, thường gọi là Modbus+. Đặc tả của Modbus+ chưa "
               "từng được chính thức phát hành như một mạng mở, nhưng nó vẫn "
               "được dùng trên các sản phẩm nhãn Modicon cũng như các sản "
               "phẩm bên ngoài được phát triển theo thỏa thuận với Schneider. "
               "Modbus+ dùng một đường nối tiếp với giao thức High-level Data "
               "Link Control (HDLC), cho phép truyền thông đa nhánh."))
    b.append(p("Modbus/TCP được phát triển năm 1998 và được tuyên bố là 'mở'. "
               "Trang Web của Modicon/Schneider đã công bố đặc tả, nhưng quyền "
               "sở hữu hiện đã chuyển sang hiệp hội độc lập Modbus-IDA. Đặc tả "
               "được công bố trên trang Web của hiệp hội "
               "(http://www.modbus-ida.org). Modbus/TCP mang lại một số cải "
               "tiến cho truyền thông Modbus: giảm chi phí nhờ dùng linh kiện "
               "Ethernet thương mại, cho phép vận hành từ xa qua mạng LAN của "
               "công ty hoặc Internet, và tăng tốc độ hoạt động lên các lựa "
               "chọn 10/100/1000 Mbps của Ethernet. Nó cũng phơi bày PLC với "
               "các vấn đề bảo mật thường gặp của Internet, đòi hỏi bảo vệ an "
               "nin và riêng tư bằng các phương pháp đã biết. Các đơn vị của "
               "Schneider đã triển khai hơn 75 sản phẩm với Modbus/TCP như một "
               "phần của sáng kiến Transparent Factory. Nhiều công ty khác "
               "cũng đã chọn Modbus/TCP làm lớp ứng dụng chính cho giao diện "
               "Ethernet của họ."))
    b.append(p("Các lệnh của lớp ứng dụng Modbus được liệt kê trong Bảng "
               "24-2. Modicon đã đưa các thuật ngữ trong Bảng 24-2 vào khi tạo "
               "ra relay ladder logic (RLL) cho PLC của họ, nhưng hiện các "
               "thuật ngữ này đã được dùng phổ biến. Sau đây là các định nghĩa "
               "dùng trong RLL:"))
    b.append(T.modbus_commands("vi"))
    b.append(ul([
        "<b>Coil</b> — Một bit đầu ra duy nhất",
        "<b>Input</b> — Một bit đầu vào duy nhất",
        "<b>Register</b> — Tập hợp 16 bit hoặc một giá trị",
        "<b>Holding</b> — Bộ nhớ thanh ghi nội bộ, thường trong dải 40,000",
        "<b>Force</b> — Đặt trạng thái thực tế của một bit hoặc nhiều bit đầu ra",
        "<b>Preset</b> — Đặt một giá trị vào thanh ghi lưu giữ",
        "<b>Mask</b> — XOR (logical exclusive OR) với một thanh ghi mặt nạ "
        "trước khi đưa ra đầu ra",
    ]))

    b.append(h4("24.2.10 Profibus-DP", "24.2.10 Profibus-DP"))
    b.append(p("Dù Profibus được tạo ra để làm liên kết truyền thông chuẩn "
               "giữa các PLC và hệ thống chủ như HMI, Profibus-FMS ban đầu "
               "lại quá chậm để hỗ trợ cập nhật HMI. Khi cần một kết nối chuẩn "
               "với các RTU PLC hoặc bộ ghép kênh từ xa, Profibus-DP đã được "
               "tạo ra để giải quyết cả hai vấn đề. Tốc độ cao của "
               "Profibus-DP, lên tới 12 Mbps cho khoảng cách ngắn, trở thành "
               "tài sản hấp dẫn nhất của nó. Điều này làm cho Profibus-DP vừa "
               "là bus cấp điều khiển vừa là fieldbus. Profibus International "
               "ưu tiên dùng thuật ngữ Profibus thay vì bất kỳ tên bổ sung nào "
               "như FMS, DP hay PA, nhưng ngành công nghiệp vẫn tiếp tục dùng "
               "các cách gọi đó."))
    b.append(p("Nhiều công ty hỗ trợ truyền thông Profibus cho sản phẩm của "
               "họ. Dù bắt đầu như một chuẩn quốc gia Đức, hiện nó đã được "
               "quốc tế hóa hoàn toàn nhờ đưa vào chuẩn fieldbus IEC 61158. "
               "Một trong các lợi ích của Profibus là nó là chuẩn truyền "
               "thông nhà máy của Siemens, một trong những nhà tích hợp hệ "
               "thống tự động hóa công nghiệp lớn nhất thế giới và là nhà "
               "sản xuất PLC lớn nhất thế giới. Việc tích hợp với sản phẩm "
               "Siemens trở nên dễ dàng hơn nhiều khi dùng Profibus."))
    b.append(p("Thay vì dùng FMS làm giao diện lập trình cho một mạng thiết "
               "bị tự động hóa, Profibus International đã tạo ra một phương "
               "pháp hướng đối tượng dùng các tệp GSD (Gerätestammdaten hay "
               "dữ liệu chủ thiết bị) và EDD (Electronic Device Descriptions). "
               "Có GSD cho một thiết bị cho phép người dùng truy cập mọi dữ "
               "liệu sẵn có của thiết bị đó. EDD rất giống với DD của cả HART "
               "và Foundation Fieldbus, và hiện dùng chung một định dạng với "
               "các mạng này dựa trên IEC 61804 Function blocks (FB) for "
               "process control – Part 2: Specification of FB concept and "
               "Electronic Device Description Language (EDDL)."))

    b.append(h4("24.2.11 Profibus-PA", "24.2.11 Profibus-PA"))
    b.append(p("Profibus-PA được tạo ra như một công nghệ truyền dữ liệu số "
               "hoàn toàn hai chiều dùng trong điều khiển quá trình. Ngay từ "
               "đầu, giống như Foundation Fieldbus H1, nó được thiết kế để "
               "thay thế truyền tín hiệu 4–20 mA DC trước đây dùng cho thiết "
               "bị điều khiển analog. Nó cũng dùng cùng loại dây thường dùng "
               "cho truyền analog, cấp nguồn cho thiết bị hiện trường và tuân "
               "thủ hoàn toàn các yêu cầu an toàn nội tại. Profibus-PA cũng "
               "được định nghĩa đầy đủ như một phần của chuẩn fieldbus quốc tế "
               "IEC 61158. Nó có cùng lớp vật lý với Foundation Fieldbus, "
               "nhưng dùng lớp liên kết dữ liệu của Profibus-DP. Điều này giúp "
               "nhà sản xuất dễ dàng chế tạo thiết bị hiện trường cho một "
               "trong hai bus, nhưng hai mạng không thể dùng chung do khác "
               "biệt ở lớp liên kết dữ liệu."))
    b.append(p("Profibus-PA được thiết kế cho các ứng dụng điều khiển quá "
               "trình truyền thống, nơi cần cấp nguồn DC cho thiết bị hiện "
               "trường và hỗ trợ an toàn nội tại. Khác với Foundation "
               "Fieldbus H1, Profibus-PA là mạng chủ/tớ (master/slave), là một "
               "phần mở rộng của Profibus-DP. Thông thường, các thiết bị hiện "
               "trường được đấu dây tới một hộp đấu dây hiện trường, tại đó "
               "chúng kết thúc ở bộ ghép nối Profibus DP/PA. Profibus-DP được "
               "dùng làm fieldbus cấp điều khiển bậc cao để nối các đoạn PA "
               "với bộ chủ của hệ thống điều khiển. Nguồn cho thiết bị hiện "
               "trường thường được cấp từ hộp đấu dây. Vì không có rào chắn an "
               "toàn nội tại cho Profibus-DP, các hệ thống an toàn nội tại "
               "yêu cầu hộp đấu dây có bộ ghép nối DP/PA phải nằm ở khu vực an "
               "toàn và rào chắn an toàn nội tại được đặt trên từng đoạn "
               "Profibus-PA."))

    b.append(h4("24.2.11.1 Đấu dây và Tín hiệu",
                "24.2.11.1 Wiring and Signaling"))
    b.append(p("Profibus-PA hướng tới việc kết nối thiết bị đo trong ứng dụng "
               "thay thế 4–20 mA. Giống như Foundation Fieldbus H1, "
               "Profibus-PA hoạt động ở 31,250 bps — một tốc độ rất thấp đối "
               "với bus truyền thông, nhưng cần thiết vì yêu cầu chống nhiễu, "
               "cấp nguồn DC và an toàn nội tại. Khả năng chống nhiễu được "
               "tăng cường nhờ dùng dạng sóng hình thang (trapezoidal "
               "waveform) thay vì sóng vuông số truyền thống. Mã hóa là "
               "Manchester Bi-phase, đòi hỏi cả trạng thái cao lẫn thấp cho "
               "mỗi bit. Tín hiệu là vi sai giữa hai dây, thay vì tín hiệu một "
               "đầu (single-ended) dễ nhiễu của RS-232. Dây là cáp xoắn đôi "
               "đơn có vỏ che chắn (shielded single twisted-pair), với trở "
               "kháng không được quy định để cho phép dùng cáp thiết bị analog "
               "thông thường."))
    b.append(p("Cấu trúc liên kết của Profibus-PA được gọi là thân và nhánh "
               "(trunk and spur), như minh họa trong Hình 24-13. Có rất ít hạn "
               "chế về đấu dây cho Profibus-PA, cho phép lắp cáp theo cách "
               "kinh tế nhất. Cách đấu dây minh họa được dùng phổ biến nhất vì "
               "dễ bảo trì, nhưng cũng cho phép đấu dây chuỗi nối tiếp "
               "(daisy-chain) từ thiết bị này sang thiết bị khác. Hộp đấu dây "
               "thường chứa 'Profibus PD/PA Coupler' và nguồn cấp cho từng "
               "đoạn dây. Trong trường hợp cần an toàn nội tại, đoạn dây có "
               "thể được nối trong hộp đấu dây và một dây xoắn có vỏ che chắn "
               "duy nhất được dẫn tới các rào chắn an toàn nội tại ở khu vực "
               "an toàn."))
    b.append(fig(13, F.fig_f2413()))

    b.append(h4("24.2.11.2 An toàn nội tại và Cấp nguồn",
                "24.2.11.2 Intrinsic Safety and Power Delivery"))
    b.append(p("Profibus-PA hỗ trợ an toàn nội tại nhưng không bắt buộc. Yêu "
               "cầu cơ bản của an toàn nội tại là một rào chắn đặt tại vị trí "
               "dây dẫn đi từ khu vực an toàn sang khu vực nguy hiểm. Rào chắn "
               "đảm bảo không có dòng điện đủ năng lượng để đốt cháy hỗn hợp "
               "khí dễ cháy đi qua; thay vào đó, mọi dòng điện như vậy được "
               "dẫn xuống tiếp địa. Vì Profibus-PA là tín hiệu vi sai, rào chắn "
               "an toàn nội tại là lưỡng cực (bipolar), khác với tín hiệu "
               "analog thường có một cực được nối tiếp địa. Rào chắn giới hạn "
               "điện áp có thể truyền trên liên kết Profibus-PA, do đó cũng "
               "giới hạn công suất sẵn có cho các thiết bị hiện trường được "
               "nối. Đặc tả Profibus-PA ban đầu chỉ giới hạn số thiết bị được "
               "nối trên một đoạn fieldbus bằng số địa chỉ không dành riêng "
               "(125), nhưng có giới hạn dòng tiêu thụ tối đa để an toàn nội "
               "tại. Khi yêu cầu công suất của thiết bị hiện trường giảm nhờ "
               "điện tử công suất thấp, số thiết bị trên mỗi đoạn có thể tăng "
               "lên mà vẫn duy trì an toàn nội tại. Đặc tả Profibus-PA sửa đổi "
               "dựa trên đặc tả FISCO, dùng mức tiêu thụ công suất thực tế của "
               "thiết bị hiện trường, thường thấp hơn đáng kể so với công "
               "suất tối đa, cho phép nhiều thiết bị hơn trên mỗi đoạn "
               "Profibus-PA an toàn nội tại. Đặc tả sau đó, FNICO, thừa nhận "
               "rằng hầu hết nhà máy điều khiển quá trình không có hơi dễ nổ "
               "hiện diện mọi lúc và cho phép tăng thêm một bậc số thiết bị "
               "trên mỗi đoạn Profibus-PA."))
    b.append(p("Dù nguồn DC cho thiết bị hiện trường có thể được lấy từ đoạn "
               "Profibus-PA, điều đó không bắt buộc. Thiết bị có thể tự cấp "
               "nguồn như trong hệ thống điều khiển analog. Thiết bị được cấp "
               "nguồn từ fieldbus thường hoạt động ở 9–32 VDC. Hầu hết nguồn "
               "cấp fieldbus thương mại hoạt động ở khoảng 24 VDC. Số thiết bị "
               "tối đa có thể được cấp nguồn từ đoạn Profibus-PA phụ thuộc vào "
               "việc dùng an toàn nội tại hay phân loại không cháy "
               "(nonincendive). Thông thường, khoảng chín thiết bị có thể được "
               "cấp nguồn từ một fieldbus an toàn nội tại theo FISCO. FNICO "
               "tăng con số này lên khoảng 12 thiết bị. Khoảng 30 thiết bị có "
               "thể được cấp nguồn từ một đoạn fieldbus không an toàn nội tại. "
               "Tuy nhiên, thực hành kỹ thuật tốt thường giới hạn số thiết bị "
               "trên mỗi đoạn Profibus-PA thấp hơn các giới hạn đó. Nhìn "
               "chung, vì Profibus-PA không hỗ trợ điều khiển trong thiết bị "
               "hiện trường, có thể nối nhiều thiết bị hơn trên mỗi đoạn so "
               "với Foundation Fieldbus H1."))

    b.append(h4("24.2.12 Profinet", "24.2.12 Profinet"))
    b.append(p("Profinet là bước tiếp theo sau Profibus. Giống như Foundation "
               "Fieldbus, Profinet là một kiến trúc hệ thống điều khiển gồm "
               "cấu trúc truyền thông đa cấp. Ý tưởng cơ bản là truyền thông "
               "diễn ra giữa các đối tượng thành phần trong mạng. Mô hình đối "
               "tượng Profinet mở rộng các khái niệm GSD và EDD của Profibus "
               "thành các mô tả đối tượng đầy đủ dựa trên XML (extensible "
               "markup language). Như với mọi hệ thống hướng đối tượng, các "
               "thuộc tính bên ngoài hay bị lộ của mỗi đối tượng (còn gọi là "
               "tham số) là những mục có thể được truyền thông theo các quy "
               "tắc được định nghĩa rõ ràng. Định dạng dữ liệu của mọi thuộc "
               "tính đối tượng Profinet là một cấu trúc dữ liệu XML. Cấu hình "
               "Profinet là hành động liên kết các đối tượng Profinet qua các "
               "thuộc tính của chúng."))
    b.append(p("Profinet dùng một loạt chuẩn quốc tế để định nghĩa mọi khía "
               "cạnh của giao thức. Công nghệ nền tảng dựa trên Ethernet chuẩn "
               "ISO/IEC 8802-3 với TCP/IP và mô hình đối tượng cùng giao thức "
               "Microsoft COM/DCOM. Profinet được thiết kế để tương tác với "
               "các mạng khác nhưng hỗ trợ đầy đủ các mạng Profibus. Phạm vi "
               "cuối cùng của Profinet là được dùng trong mọi thao tác mà hiện "
               "nay dùng Profibus, miễn là môi trường vật lý phù hợp. Nhiều "
               "phần của Profinet dùng linh kiện dây dẫn Ethernet thương mại "
               "hoặc các phiên bản chắc chắn hơn hiện có. Dù khả năng giao "
               "tiếp với mạng Profibus được hỗ trợ đầy đủ, Profinet còn hơn "
               "nhiều so với Profibus trên Ethernet."))
    b.append(p("Profinet dùng một khái niệm phần mềm gọi là proxy để mô hình "
               "hóa các thiết bị bus cũ, biến chúng thành một phần không thể "
               "tách rời của cấu trúc dữ liệu Profinet. Proxy được triển khai "
               "trên thiết bị chủ fieldbus đối với hệ thống Profibus, dù nó "
               "có thể dùng để giao tiếp với bất kỳ mạng tự động hóa công "
               "nghiệp nào khác. Vai trò của proxy Profinet là làm cho dữ liệu "
               "của hệ thống điều khiển trên fieldbus sẵn có một cách trong "
               "suốt cho Profinet. Dù phần mềm proxy có thể được thêm vào bộ "
               "điều khiển hiện có, nó thường được triển khai với một bộ đồng "
               "xử lý trên giao diện Ethernet của bộ điều khiển đó."))
    b.append(p("Profinet được tạo ra cho mọi loại hệ thống điều khiển nhằm "
               "làm cho việc đánh địa chỉ I/O đơn giản và ít lỗi hơn so với "
               "đánh địa chỉ phần cứng PLC truyền thống. Các điểm I/O được "
               "đặt tên như các đối tượng với thuộc tính phù hợp với loại "
               "thiết bị của chúng, do thiết bị cuối hỗ trợ Profinet hoặc do "
               "một proxy Profinet thực hiện. Điều này cho phép các công cụ kỹ "
               "thuật hướng đối tượng tạo ra các chương trình tự ghi chép bằng "
               "ngôn ngữ tương thích IEC 61131-3, tham chiếu I/O theo tên đối "
               "tượng."))
    b.append(p("Profibus International cung cấp một thư viện các lớp đối "
               "tượng Profinet được định nghĩa bằng XML, tương tự như cách họ "
               "cung cấp các tệp GSD và EDD dạng văn bản. Hầu hết GSD và EDD "
               "dự kiến sẽ được cung cấp dưới dạng các lớp đối tượng "
               "Profinet."))

    b.append(h4("24.2.13 WorldFIP", "24.2.13 WorldFIP"))
    b.append(p("WorldFIP là giao thức mà từ đó ANSI/ISA Fieldbus đã được phát "
               "triển. Dù công việc đó trở thành Type 1 của IEC 61158 vào năm "
               "2000, WorldFIP cũng được đưa vào như đã định nghĩa ban đầu là "
               "Type 7 của chuẩn fieldbus IEC. Mô hình ban đầu của WorldFIP là "
               "một mạng thu thập dữ liệu cho ngành điện hạt nhân Pháp đang "
               "phát triển mạnh. Mục tiêu là thu thập rất nhanh một lượng lớn "
               "dữ liệu analog và rời rạc, dùng tối thiểu điện tử tại thiết "
               "bị và chỉ một lỗ xuyên qua vách chứa lò phản ứng hạt nhân. Dù "
               "chưa từng được dùng cho mục đích đó, WorldFIP đã được dùng "
               "rộng rãi trong các đoạn thời gian thực của phần còn lại của "
               "ngành điện và lĩnh vực vận tải tại nhiều quốc gia."))
    b.append(p("Giống như Foundation Fieldbus, giao thức WorldFIP dựa trên "
               "trọng tài phân tán (distributed arbitration), thay vì phát "
               "hiện va chạm, chủ/tớ hoặc chuyển mã thông báo. Cả hai cũng "
               "cung cấp phân phối dữ liệu dùng logic publish/subscribe, cho "
               "phép đồng bộ thời gian chặt chẽ cho các hành động điều khiển "
               "phân tán."))
    b.append(p("Các phiên bản của WorldFIP được gọi là cấu hình (profile), "
               "liên quan đến ứng dụng. Bảng 24-3, được sao chép từ trang Web "
               "của WorldFIP, mô tả các cấu hình của WorldFIP. Profile 1 chỉ "
               "dành cho thiết bị rất đơn giản và thiếu các tính năng do "
               "profile cấp cao hơn hỗ trợ. Các cấp thấp hơn thường gọi là "
               "MicroFIP hoặc WorldFIP-I/O, trong khi các cấp cao hơn thường "
               "gọi là FullFIP."))
    b.append(T.worldfip_profiles("vi"))
    b.append(p("WorldFIP quy định một số lớp vật lý để triển khai các ứng dụng "
               "khác nhau. Hệ thống cáp xoắn đôi có vỏ che chắn tốc độ thấp "
               "(31,250 bps) dùng chung bởi Foundation Fieldbus H1 và "
               "Profibus-PA cũng được quy định cho WorldFIP dành cho thiết bị "
               "đo và điều khiển quá trình an toàn nội tại, cấp nguồn từ "
               "trường. Ngoài ra, tốc độ cao hơn (1.0 và 2.5 Mbps) được quy "
               "định cho mạng dây đồng. Tốc độ 5.0 Mbps được quy định cho mạng "
               "cáp quang. Tất cả các quy định này cũng nằm trong lớp vật lý "
               "của IEC 61158, chuẩn fieldbus quốc tế."))

    b.append(h4("24.3 Tài liệu tham khảo", "24.3 Bibliography"))
    b.append(refs(REFS_VI))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("24.2.9 Modbus", "24.2.9 Modbus"))
    b.append(p("Modbus in all of its forms is the most popular control-level "
               "bus. Modicon, now a brand name of Schneider Electric, "
               "originally created it as a means for computers to gather "
               "information and control the operation of their PLCs. The data "
               "model for all PLCs is a set of addressable registers organized "
               "into sets of I/O, control relay, analog inputs, analog outputs, "
               "and variables. PLC I/O is organized so each digital discrete "
               "input device appears as a single bit in the I/O registers "
               "according to its location in the I/O hardware. This usually "
               "means that digital discrete output is often mixed together in "
               "some of the registers, requiring a register mask to define the "
               "outputs."))
    b.append(p("Modbus commands provide ways to transfer the content of one or "
               "many registers from the PLC to the host device, which may be a "
               "computer or another PLC. The Modbus command set was so popular "
               "when it was first created in 1979 that it has often been copied "
               "for other PLCs. The most popular Modbus spin-off is J-Bus, "
               "which Siemens, Telemechanique, and many other smaller PLC "
               "suppliers used as a secondary access protocol on many PLCs not "
               "originating from Modicon roots. The idea behind Modbus, a "
               "command set operating on 16-bit registers, has been used by all "
               "PLC suppliers and by the ISO 9506 Manufacturing Message "
               "Specification (MMS). Additionally, Modbus continues to be the "
               "most common protocol for use in supervisory control and data "
               "acquisition (SCADA). The same structure is used in OPC/DA."))
    b.append(p("The identical command set for Modbus has been implemented "
               "using several different physical layers. Table 24-1 shows the "
               "physical layers used for Modbus, also illustrated in Figure "
               "24-12."))
    b.append(T.modbus_physical_layers("en"))
    b.append(fig(12, F.fig_f2412()))
    b.append(p("Modbus was originally developed for operation on an "
               "asynchronous serial line, now defined by the standard "
               "ANSI/EIA/TIA-232F. This made it compatible with serial port "
               "modems without further definition. When remote termination "
               "units (RTUs) were developed for SCADA systems, Modbus was a "
               "natural selection for the transport protocol across serial "
               "dial-up communications lines. This version of Modbus has "
               "become known as Modbus/ASCII, and it is still very popular for "
               "many applications, not just RTUs."))
    b.append(p("In local plants, where many PLCs need to be connected to a "
               "single computer, Modbus/ASCII is considered too slow, and it "
               "does not support multidrop communications. For these "
               "applications, Modbus has been implemented on an "
               "ANSI/EIA/TIA-485 multidropped serial bus as Modbus/RTU. The 485 "
               "bus uses a balanced differential line enabling much longer "
               "distances, much higher speeds, and better noise rejection than "
               "232F on a twisted-pair cable. This continues to be a very "
               "popular choice for implementation of Modbus."))
    b.append(p("Schneider/Modicon also supported a version of Modbus called "
               "Modbus Plus or, usually, Modbus+. The specification for "
               "Modbus+ has never been formally released as an open network, "
               "but it is still used on Modicon-brand products as well as "
               "those external products developed with Schneider agreements. "
               "Modbus+ uses a serial line with the High-level Data Link "
               "Control (HDLC) protocol, which enables multidrop "
               "communications."))
    b.append(p("Modbus/TCP was developed in 1998 and was declared “open.” The "
               "Modicon/Schneider Web site has published the specification, "
               "but ownership has now been transferred to the independent "
               "Modbus-IDA association. The specification is published on the "
               "association's Web site (http://www.modbus-ida.org). Modbus/TCP "
               "enables several improvements to Modbus communications: it "
               "lowers cost by using commercial Ethernet components, enables "
               "remote operation via the corporate LAN or the Internet, and "
               "increases operational speed to the LAN choices of 10/100/1000 "
               "Mbps of Ethernet. It also exposes the PLC to the usual "
               "Internet security problems, requiring security and privacy "
               "protection with known methods. Schneider divisions have "
               "implemented more than 75 products with Modbus/TCP as part of "
               "their Transparent Factory initiative. Many other companies "
               "have also chosen to use Modbus/TCP as the primary application "
               "layer for their Ethernet interfaces."))
    b.append(p("The Modbus application layer commands are given in Table "
               "24-2. Modicon first introduced the terms used in Table 24-2 in "
               "the creation of relay ladder logic (RLL) for its PLC, but they "
               "are now in common use. The following are the definitions used "
               "in RLL:"))
    b.append(T.modbus_commands("en"))
    b.append(ul([
        "<b>Coil</b> — A single output bit",
        "<b>Input</b> — A single input bit",
        "<b>Register</b> — A 16-bit assembly of bits or a value",
        "<b>Holding</b> — Internal register storage, typically in the 40,000 range",
        "<b>Force</b> — Sets the actual state of an output bit or multiple bits",
        "<b>Preset</b> — Sets a value into a holding register",
        "<b>Mask</b> — XOR (logical exclusive OR) with a mask register before output",
    ]))

    b.append(h4("24.2.10 Profibus-DP", "24.2.10 Profibus-DP"))
    b.append(p("Although Profibus was created to be a standard communications "
               "link between PLCs and host systems such as HMI, the original "
               "Profibus-FMS was too slow to support HMI update. When a "
               "standard connection with PLC RTUs or remote multiplexers became "
               "a requirement, Profibus-DP was created to solve both problems. "
               "The high speed of Profibus-DP, up to 12 Mbps for short "
               "distances, became its most attractive asset. This makes "
               "Profibus-DP both a control-level bus and a fieldbus. Profibus "
               "International prefers the term Profibus rather than any of its "
               "modifiers such as FMS, DP, or PA, but industry continues to "
               "use these designations."))
    b.append(p("Many companies support Profibus communications for their "
               "products. Although it began as a German national standard, it "
               "has now been fully internationalized with inclusion into the "
               "IEC 61158 Fieldbus standard. Among the benefits of Profibus are "
               "that it is the factory communications standard for Siemens, "
               "one of the world's largest industrial automation system "
               "integrators and the largest manufacturer of PLCs in the world. "
               "Integration with Siemens products becomes much easier when "
               "using Profibus."))
    b.append(p("Rather than using FMS as a programming interface to a network "
               "of automation devices, Profibus International has created an "
               "object-oriented method using GSD (Gerätestammdaten or "
               "equipment master data) files and EDD (Electronic Device "
               "Descriptions). Having the GSD for a device allows the user to "
               "access all the available data for that device. The EDD is very "
               "similar to the DD of both HART and Foundation Fieldbus, and "
               "now shares a common format with these networks based on IEC "
               "61804 Function blocks (FB) for process control – Part 2: "
               "Specification of FB concept and Electronic Device Description "
               "Language (EDDL)."))

    b.append(h4("24.2.11 Profibus-PA", "24.2.11 Profibus-PA"))
    b.append(p("Profibus-PA was created as a two-way all-digital data "
               "transmission network technology for use in process control. "
               "From the beginning, just like Foundation Fieldbus H1, it was "
               "to replace the 4–20 mA DC transmissions previously used for "
               "analog control instrumentation. It was also to use the same "
               "type of wire typically used for analog transmission, supply "
               "power to field instruments, and to fully conform to intrinsic "
               "safety requirements. Profibus-PA is also fully specified as "
               "part of the international fieldbus standard, IEC 61158. It "
               "has the same physical layer as Foundation Fieldbus, but uses "
               "Profibus-DP's data link layer. This makes it easy for "
               "manufacturers to build field devices for either bus, but they "
               "cannot share the same network due to differences in the data "
               "link layer."))
    b.append(p("Profibus-PA is intended for traditional process control "
               "applications where delivery of DC power to the field "
               "instrument and support of intrinsic safety is necessary. "
               "Unlike Foundation Fieldbus H1, Profibus-PA is a master/slave "
               "network that is an extension of Profibus-DP. Normally, the "
               "field instruments are wired to a field junction box where they "
               "are terminated in a Profibus DP/PA coupler. Profibus-DP is used "
               "as the higher-level control-level fieldbus to connect PA "
               "segments to the control system master. Field instrument power "
               "is often supplied from the junction box. Because intrinsic "
               "safety barriers do not exist for Profibus-DP, intrinsically "
               "safe systems require the junction box with the DP/PA coupler "
               "to be in a safe area and the intrinsic safety barrier to be "
               "placed on each Profibus-PA segment."))

    b.append(h4("24.2.11.1 Wiring and Signaling",
                "24.2.11.1 Wiring and Signaling"))
    b.append(p("Profibus-PA targets instrumentation connection in a 4–20 mA "
               "replacement application. Like Foundation Fieldbus H1, "
               "Profibus-PA operates at 31,250 bps, a very low speed for a "
               "communications bus, but necessary because of the need to "
               "reject noise, deliver DC power, and provide intrinsic safety. "
               "Noise rejection is enhanced by using a trapezoidal waveform, "
               "rather than the traditional digital square wave. Encoding is "
               "Manchester Bi-phase, which requires both a high and low state "
               "for each bit. The signal is differential between the two wires "
               "rather than the more noise-prone single-ended signals of "
               "RS-232. The wire is a shielded single twisted-pair in which "
               "the impedance is not specified to allow conventional analog "
               "instrument cable to be used."))
    b.append(p("The topology of Profibus-PA is called trunk and spur, as "
               "illustrated in Figure 24-13. There are very few wiring "
               "restrictions for Profibus-PA, allowing the cable to be "
               "installed in the most economical way. The illustrated wiring "
               "is used most often, because it is easy to maintain, but "
               "daisy-chain wiring from instrument to instrument is also "
               "allowed. The junction box usually contains the 'Profibus "
               "PD/PA Coupler' and power supplies for each wiring segment. In "
               "cases where intrinsic safety must be provided, the segment may "
               "be joined in the junction box, and a single twisted-shielded "
               "wire is routed to intrinsic safety barriers in a safe area."))
    b.append(fig(13, F.fig_f2413()))

    b.append(h4("24.2.11.2 Intrinsic Safety and Power Delivery",
                "24.2.11.2 Intrinsic Safety and Power Delivery"))
    b.append(p("Intrinsic safety is supported by Profibus-PA but not required. "
               "The basic requirement for intrinsic safety is a barrier "
               "located where the wiring passes from a safe zone into the "
               "hazardous zone. The barrier ensures that no electrical current "
               "with enough energy to ignite a flammable gas mixture can cross "
               "the barrier. Instead, any such currents are shunted to an "
               "earth ground. Because Profibus-PA is a differential signal, "
               "the intrinsic safety barrier is bipolar, unlike an analog "
               "signal where one side is usually referenced to an earth "
               "ground. The barrier limits the voltage that can be "
               "transmitted on the Profibus-PA link and consequently also "
               "limits the power available to the connected field instruments. "
               "The original Profibus-PA specification only limits the number "
               "of units connected with a single fieldbus segment to the "
               "number of unreserved addresses (125), but does limit the "
               "maximum current draw for intrinsic safety. As field device "
               "power requirements are decreased with low-powered electronics, "
               "the number of units per segment can be increased to maintain "
               "intrinsic safety. The revised Profibus-PA specification is "
               "based on the FISCO specification, which refers to the actual "
               "power consumption of the field devices being used. This is "
               "often significantly lower than the maximum power requirements "
               "and allows many more field devices per intrinsically safe "
               "Profibus-PA segment. A later specification, FNICO, recognizes "
               "that most process plants do not have explosive vapors present "
               "at all times and allows another increment in the number of "
               "devices per Profibus-PA segment."))
    b.append(p("Although DC power for the field device can be extracted from a "
               "Profibus-PA segment, it is not required. Devices may be "
               "self-powered much as they were in analog control systems. "
               "Devices powered from the fieldbus usually operate with 9–32 "
               "VDC. Most commercial fieldbus power supplies operate at "
               "approximately 24 VDC. The maximum number of devices that can "
               "be powered from the Profibus-PA segment depends upon the use "
               "of intrinsic safety and nonincendive classifications. "
               "Typically, about nine devices can be powered from an "
               "intrinsically safe FISCO-conforming fieldbus. FNICO increases "
               "this to about 12 devices. Nominally, about 30 devices can be "
               "powered from a non-intrinsically safe fieldbus segment. "
               "However, good engineering practice usually limits the number "
               "of devices per Profibus-PA segment to fewer than these limits. "
               "Generally, because Profibus-PA does not support control in "
               "field devices, more devices may be connected to each segment "
               "than for Foundation Fieldbus H1."))

    b.append(h4("24.2.12 Profinet", "24.2.12 Profinet"))
    b.append(p("Profinet is the next step beyond Profibus. Like Foundation "
               "Fieldbus, Profinet is an architecture for a control system "
               "that includes a multilevel communications structure. The basic "
               "concept is that communications exist between component objects "
               "in the network. The Profinet object model expands the GSD and "
               "EDD concepts of Profibus into full XML (extensible markup "
               "language) based object descriptions. As with all object-based "
               "systems, the external or exposed attributes (also called "
               "parameters) of each object are the items that can be "
               "communicated using well-defined rules. The data format for all "
               "Profinet object attributes is an XML data structure. "
               "Configuration of Profinet is the action of linking the "
               "Profinet objects through their attributes."))
    b.append(p("Profinet uses a series of international standards to define "
               "all aspects of its protocol. The underlying technology is "
               "based on ISO/IEC 8802-3 standard Ethernet with TCP/IP and the "
               "Microsoft COM/DCOM object model and protocol. It is designed "
               "to interoperate with other networks but supports Profibus "
               "networks fully. The eventual scope of Profinet is to be used "
               "in all operations where Profibus is used today, as long as the "
               "physical environment is suitable. Many parts of Profinet use "
               "commercial Ethernet wiring components or the more rugged "
               "versions now available. Although the ability to interface with "
               "Profibus networks is fully supported, Profinet is much more "
               "than Profibus on Ethernet."))
    b.append(p("Profinet uses a software concept called a proxy to model "
               "legacy bus devices to make them an integral part of the "
               "Profinet data structure. The proxy is implemented on the "
               "fieldbus master device for Profibus systems, although it can "
               "be used to interface any other industrial automation network "
               "as well. The role of the Profinet proxy is to make the data of "
               "the control system accessible on the fieldbus transparently "
               "available to Profinet. While the proxy software may be added "
               "to existing controllers, it is most often implemented with a "
               "coprocessor on the Ethernet interface to an existing "
               "controller."))
    b.append(p("Profinet was created for all types of control systems to make "
               "the task of I/O addressing much simpler and more error-free "
               "than traditional PLC hardware-oriented addressing. I/O points "
               "are named as objects with attributes appropriate for their "
               "device type by the end device supporting Profinet or in a "
               "Profinet proxy. This allows object-oriented engineering tools "
               "to create self-documenting programs in IEC 61131-3 compatible "
               "languages referring to I/O by its object name."))
    b.append(p("Profibus International makes available a library of Profinet "
               "object classes defined in XML in the same way that it has made "
               "text-oriented GSD and EDD files available. Most of the GSDs "
               "and EDDs are expected to be made available as Profinet object "
               "classes."))

    b.append(h4("24.2.13 WorldFIP", "24.2.13 WorldFIP"))
    b.append(p("WorldFIP is the protocol from which ANSI/ISA Fieldbus was "
               "developed. Although this work became Type 1 of IEC 61158 in "
               "2000, WorldFIP is also included as originally specified as "
               "Type 7 of the IEC fieldbus standard. The original model for "
               "WorldFIP was as a data acquisition network for the thriving "
               "French nuclear power industry. The objective was to collect "
               "large volumes of analog and discrete data very rapidly, using "
               "minimal electronics at the device, and using only one hole "
               "through the nuclear reactor containment wall. Although it has "
               "not been used for this purpose, WorldFIP has been used widely "
               "in real-time segments of the rest of the electric power "
               "industries and the transportation sector in many countries."))
    b.append(p("The WorldFIP protocol, like Foundation Fieldbus, is based on "
               "distributed arbitration, rather than collision detection, "
               "master/slave, or token passing. Also, they both provide data "
               "distribution using publish/subscribe logic, which allows tight "
               "time synchronization for distributed control action."))
    b.append(p("The versions of WorldFIP are called profiles that relate to "
               "the applications. Table 24-3, reproduced from the WorldFIP Web "
               "site, describes the WorldFIP profiles. Profile 1 is intended "
               "to be used only for very simple devices and lacks features "
               "supported by higher-level profiles. The lowest numbered levels "
               "are often called MicroFIP or WorldFIP-I/O, while the higher "
               "levels are often called FullFIP."))
    b.append(T.worldfip_profiles("en"))
    b.append(p("WorldFIP specifies several physical layers for implementing "
               "different applications. The same low-speed (31,250 bps) "
               "shielded twisted-pair cabling system used by both Foundation "
               "Fieldbus H1 and Profibus-PA is also specified for WorldFIP for "
               "intrinsically safe, field-powered process control "
               "instrumentation. Additionally, higher speeds (1.0 and 2.5 "
               "Mbps) are specified for copper-wired networks. A speed of 5.0 "
               "Mbps is specified for fiber-optic networks. All of these "
               "specifications are also included in the physical layer of IEC "
               "61158, the international fieldbus standard."))

    b.append(h4("24.3 Bibliography", "24.3 Bibliography"))
    b.append(refs(REFS_EN))
    return "".join(b)
