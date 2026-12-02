# -*- coding: utf-8 -*-
"""ABOK Unit 23 - Topic 23, Digital Communications.

Final prose module: sections 23.3.5 through 23.6 (PDF pp.300-306, printed
pp.306-312). The shell supplies the h2/h3, topic highlights, module A, the
joint author-bios heading, the source note and the copyright. Figures 23-2
through 23-8 come from abokfig23.
Each language body has thirteen h4 headings, seven figures, two line-broken
service lists and one reference list of three items.
"""
from abok_common import h4, p, refs, fig
import abokfig23 as F

REFS_VI = [
    "ANSI/ISA-50.02, Parts 2-6 – <i>Fieldbus Standard for Use in Industrial "
    "Control Systems</i>.",
    "Caro, Richard (Dick). <i>Wireless Networks for Industrial Automation"
    "</i>. Second Edition. ISA, 2005.",
    "IEC 61158-SER Ed. 1.0 b:2005 – <i>Digital data communications for "
    "measurement and control – Fieldbus for use in industrial control "
    "systems</i>.",
]

REFS_EN = [
    "ANSI/ISA-50.02, Parts 2-6 – <i>Fieldbus Standard for Use in Industrial "
    "Control Systems</i>.",
    "Caro, Richard (Dick). <i>Wireless Networks for Industrial Automation"
    "</i>. Second Edition. ISA, 2005.",
    "IEC 61158-SER Ed. 1.0 b:2005 – <i>Digital data communications for "
    "measurement and control – Fieldbus for use in industrial control "
    "systems</i>.",
]


def body_vi():
    b = []

    b.append(h4("23.3.5 Lớp phiên", "23.3.5 Session Layer"))
    b.append(p("Cũng hữu ích khi xem xét việc sử dụng các mạng điện thoại lớn "
               "hoàn toàn số. Tại đây, lớp phiên chứa giao thức thiết lập và "
               "duy trì một kết nối ảo đầu-cuối cho cuộc gọi điện thoại chất "
               "lượng giọng nói."))
    b.append(p("Lớp phiên không thường được dùng trong các giao thức truyền "
               "thông tự động hóa công nghiệp. Khác với bốn lớp thấp hơn, lớp "
               "phiên cung cấp các kết nối bền bỉ giữa các ứng dụng trên "
               "những máy tính khác nhau qua mạng. Trong các mạng tự động hóa "
               "công nghiệp, các dịch vụ kết nối này thường được triển khai ở "
               "lớp ứng dụng hoặc ngay trong bản thân ứng dụng. Lớp này bắt "
               "nguồn từ việc dùng socket trong phần mềm UNIX để kết nối các "
               "tiến trình đồng thời; lớp phiên mở rộng socket của UNIX qua "
               "toàn bộ mạng."))

    b.append(h4("23.3.6 Lớp trình bày", "23.3.6 Presentation Layer"))
    b.append(p("Mạng tự động hóa công nghiệp cũng không thường dùng một lớp "
               "trình bày riêng biệt; khi cần, chức năng tương ứng được nhúng "
               "vào lớp ứng dụng. Ba chức năng truyền thống của lớp trình bày "
               "là:"))
    b.append(p("Chuyển đổi (translation)<br>Nén (compression)<br>"
               "Mã hóa (encryption)"))
    b.append(p("Vì máy tính ở hai đầu kết nối truyền thông có thể rất khác "
               "nhau, mọi khác biệt về định dạng dữ liệu và mã hóa ký tự đều "
               "được giải quyết ở lớp trình bày. Chức năng cổ điển là chuyển "
               "đổi giữa mã hóa ký tự ASCII và EBCDIC, như được Viện Tiêu "
               "chuẩn Quốc gia Hoa Kỳ (ANSI) định nghĩa và như IBM dùng cho "
               "tất cả máy tính lớn (mainframe) của hãng."))
    b.append(p("Dữ liệu thường được nén trong quá trình truyền thông để tiết "
               "kiệm băng thông. Ứng dụng cũng có thể nén tệp, nhưng điều đó "
               "không phải là nén động do các chuẩn modem truyền thông thực "
               "hiện. Nén từng phổ biến trong thời kỳ truyền qua modem trên "
               "đường dây điện thoại, nhưng hiện ít được dùng hơn khi truyền "
               "thông băng rộng trở nên phổ biến."))
    b.append(p("Mã hóa dữ liệu được dùng rộng rãi để thiết lập mạng ảo riêng "
               "(VPN), vì cần bảo vệ dữ liệu khỏi bị chặn bắt khi dùng một "
               "môi trường truyền tải rất công khai như Internet. Truyền dữ "
               "liệu không dây cũng làm lộ dữ liệu cho việc nghe lén; điều này "
               "được khắc phục bằng Chuẩn Mã hóa Nâng cao (AES) mạnh mẽ, đã "
               "được chấp nhận như một phần của chuẩn bảo mật truyền dữ liệu "
               "không dây IEEE 802.11i (còn gọi là Wireless Protected Access)."))

    b.append(h4("23.3.7 Lớp ứng dụng", "23.3.7 Application Layer"))
    b.append(p("Lớp ứng dụng là lớp trên cùng của stack truyền thông chính "
               "thức, nhưng không phải là phần mềm mà chúng ta thường gọi là "
               "“ứng dụng”. Nhiều khi các ứng dụng dùng tính năng của hệ điều "
               "hành, rồi hệ điều hành lại dùng một số dịch vụ do lớp ứng dụng "
               "cung cấp. Sau đây là các dịch vụ tiêu biểu do lớp ứng dụng "
               "cung cấp:"))
    b.append(p("HTTP – Giao thức Truyền Siêu văn bản (Worldwide Web)<br>"
               "FTP – Giao thức Truyền Tệp<br>"
               "SMTP – Giao thức Truyền Thư đơn giản (e-Mail)<br>"
               "DHCP – Dynamic Host Communications Protocol<br>"
               "Telnet – Ngôn ngữ lệnh và điều khiển dựa trên văn bản cho máy "
               "tính từ xa<br>"
               "SNMP – Giao thức Quản lý Mạng đơn giản<br>"
               "RMON – Giao thức giám sát mạng từ xa"))
    b.append(p("Tất cả các dịch vụ này đều thuộc bộ giao thức TCP/IP. Các lớp "
               "1 đến 4 và lớp 7 được định nghĩa bởi các tiêu chuẩn Internet, "
               "tức một tập tài liệu gọi là Request for Comments (RFC) do IETF "
               "quản lý."))

    b.append(h4("23.4 Cấu trúc liên kết mạng", "23.4 Network Topology"))
    b.append(p("Mọi mạng truyền thông dữ liệu đều kết nối các thiết bị được bố "
               "trí cho ứng dụng của chúng, không phải cho sự tiện lợi của "
               "việc lắp đặt mạng. Kiến trúc mạng, hay sơ đồ dây dẫn, được gọi "
               "là “cấu trúc liên kết” (topology) dùng để liên kết các thiết "
               "bị mạng. Giao thức mạng phải nhận biết và tương thích với cấu "
               "trúc liên kết đã chọn—hai yếu tố này không độc lập với nhau."))

    b.append(h4("23.4.1 Cấu trúc liên kết hình sao",
                "23.4.1 Star Topology"))
    b.append(p("Cấu trúc liên kết phổ biến nhất là hình sao, như minh họa trong "
               "Hình 23-2. Chúng được dùng trong hầu hết mạng văn phòng, đặc "
               "biệt khi dùng Ethernet và Token Ring. Mạng hình sao thường có "
               "một máy chủ, bộ chuyển mạch hoặc bộ tập trung (hub) active ở "
               "vị trí trung tâm. Các nhánh nối của sao được nối trực tiếp tới "
               "thiết bị từ xa, không có sự phân nhánh. Việc tập trung máy "
               "chủ, bộ chuyển mạch hoặc hub cho phép cấu hình lại mạng dễ "
               "dàng khi thiết bị di chuyển; nó cũng đặt hầu hết thiết bị mạng "
               "active tại một vị trí trung tâm để bảo trì thuận tiện."))
    b.append(fig(2, F.fig_f232()))

    b.append(h4("23.4.2 Cấu trúc liên kết đa nhánh",
                "23.4.2 Multidrop Topology"))
    b.append(p("Một số thiết bị sản xuất được chế tạo thành một dãy máy móc "
               "dài theo đường thẳng. Theo đó, cảm biến và bộ truyền động được "
               "bố trí dọc theo dây chuyền sản xuất. Cách dây tự nhiên nhất "
               "cho các thiết bị này là dùng “cáp chính” (trunk cable) với "
               "các “nhánh rẽ” (drops) tới từng thiết bị. Vì cần nhiều nhánh "
               "rẽ, cấu trúc này được gọi là đa nhánh (multidrop). Giao thức "
               "mạng phải hỗ trợ cấu trúc này, vì—khác với hình sao với kết "
               "nối riêng tới điểm trung tâm—mọi thiết bị được nối đều nhận "
               "bất kỳ thông điệp nào đặt lên mạng đa nhánh. Dây chính, hay "
               "bus như thường gọi, phải truyền tải toàn bộ chiều dài dây và "
               "tất cả các nhánh rẽ. Cấu trúc đa nhánh đôi khi dùng với giao "
               "thức ngang hàng (peer-to-peer) cho phép truyền thông trực "
               "tiếp giữa các thiết bị, nhưng thường dùng với giao thức "
               "chủ/tớ (master/slave) chỉ cho phép truyền thông giữa chủ và "
               "một thiết bị tớ. Mạng đa nhánh được minh họa trong Hình 23-3."))
    b.append(fig(3, F.fig_f233()))

    b.append(h4("23.4.3 Cấu trúc liên kết chuỗi nối tiếp",
                "23.4.3 Daisy-chain Topology"))
    b.append(p("Rất giống với cấu trúc đa nhánh, mạng chuỗi nối tiếp "
               "(daisy-chain) được thiết kế cho các thiết bị bố trí theo kiểu "
               "phân bố tuyến tính. Tuy nhiên, mỗi thiết bị chỉ phải truyền "
               "tín hiệu trên dây tới thiết bị kế tiếp, nên thường cần công "
               "suất thấp hơn cấu trúc đa nhánh. Dữ liệu không dành cho một "
               "thiết bị luôn được chuyển tiếp tới thiết bị kế tiếp. Để dùng "
               "cấu trúc chuỗi nối tiếp cho các thiết bị ngang hàng, đường "
               "dẫn dữ liệu phải truyền dữ liệu theo cả hai hướng; vì vậy "
               "chuỗi nối tiếp ít được dùng cho mạng dùng giao thức ngang "
               "hàng. Hình 23-4 minh họa cấu trúc liên kết chuỗi nối tiếp."))
    b.append(fig(4, F.fig_f234()))

    b.append(h4("23.4.4 Cấu trúc liên kết vòng",
                "23.4.4 Ring Topology"))
    b.append(p("Mạng vòng thường được dùng khi tổ chức mong muốn độ tin cậy "
               "cao. Mạng vòng rất giống với cấu trúc chuỗi nối tiếp, ngoại "
               "trừ việc thiết bị cuối luôn được nối dây trở lại thiết bị đầu "
               "tiên hoặc thiết bị chủ của mạng. Hình 23-5 minh họa một mạng "
               "vòng đơn giản."))
    b.append(fig(5, F.fig_f235()))
    b.append(p("Hầu hết mạng vòng dùng trong tự động hóa để đạt độ tin cậy cao "
               "thực chất dùng vòng kép với dữ liệu chuyển động theo hai hướng "
               "ngược nhau: các vòng quay ngược chiều (counter-rotating "
               "rings). Vòng kép dự phòng quay ngược chiều cho phép mọi truyền "
               "thông tiếp tục không bị gián đoạn khi cáp mạng bị cắt tại một "
               "vị trí bất kỳ. Hình 23-6 minh họa cấu trúc liên kết vòng kép "
               "dự phòng quay ngược chiều."))
    b.append(fig(6, F.fig_f236()))

    b.append(h4("23.4.5 Cấu trúc liên kết lưới",
                "23.4.5 Mesh Topology"))
    b.append(p("Mạng lưới (mesh) có nhiều hơn một đường dẫn dữ liệu giữa các "
               "nút để đạt dự phòng đường dẫn nhằm tăng độ tin cậy. Tuy nhiên, "
               "mạng lưới cũng thường có gánh nặng giao thức tăng lên gọi là "
               "“định tuyến” (routing). Ở hầu hết mạng khác không có đường "
               "dẫn thay thế—đường dẫn duy nhất được xác định hoàn toàn bởi "
               "dây dẫn. Vì mạng lưới có các đường dẫn thay thế, nó cần tuyến "
               "đường được xác định bởi địa chỉ đích khi một thông điệp đi vào "
               "mạng. Chính Internet là một mạng lưới có dây rất lớn được "
               "thiết kế để sống sót qua việc mất một phần lớn mạng trong "
               "thảm họa hạt nhân. Hình 23-7 minh họa cấu trúc liên kết mạng "
               "lưới có dây trong đó mỗi thiết bị được nối với mọi thiết bị "
               "khác."))
    b.append(fig(7, F.fig_f237()))
    b.append(p("Mạng lưới không yêu cầu mọi thiết bị được nối trực tiếp với "
               "mọi thiết bị khác. Để tới các thiết bị không nối trực tiếp, "
               "phải xây dựng bảng định tuyến (routing tables) cung cấp đủ "
               "thông tin để chuyển thông điệp tới một thiết bị được nối trực "
               "tiếp theo “hướng” của thiết bị đích. Mỗi lần một thông điệp "
               "được chuyển theo hướng đó gọi là một chặng (hop). Ví dụ, "
               "Internet thường tới đích cuối trong chưa tới 15 chặng. Bảng "
               "định tuyến của Internet cực kỳ phức tạp, nhưng mạng lưới công "
               "nghiệp với số thiết bị hạn chế thì không phức tạp lắm."))
    b.append(p("Một trong những xu hướng mới nhất trong mạng là các liên kết "
               "dữ liệu không dây. Mạng lưới không dây mang lại dự phòng cho "
               "mạng không dây mà không tốn chi phí lớn cho dây dẫn dự phòng, "
               "dù chi phí định tuyến vẫn còn. Mạng lưới không dây được minh "
               "họa trong Hình 23-8."))
    b.append(fig(8, F.fig_f238()))

    b.append(h4("23.5 Mạng không dây", "23.5 Wireless Networks"))
    b.append(p("Ít ai nghi ngờ vai trò tương lai của mạng không dây trong tự "
               "động hóa công nghiệp, nhưng năm 2005 mới có rất ít lắp đặt hay "
               "tiêu chuẩn cho việc dùng không dây trong ngành này. Như đã "
               "nhắc trong bàn về cấu trúc liên kết mạng, mạng lưới không dây "
               "khác với mạng lưới có dây. Rõ ràng, giảm chi phí nhờ bỏ dây "
               "dẫn là có lợi, đặc biệt trong môi trường công nghiệp nơi chi "
               "phí đi dây qua các khu vực nhà máy chật chội với thiết bị và "
               "dây điện có thể rất cao."))
    b.append(p("Có nhiều lĩnh vực mà mạng không dây và công nghệ vô tuyến rất "
               "hữu ích trong truyền thông dữ liệu trong môi trường sản xuất. "
               "Trong nhiều trường hợp, không dây thay thế truyền thông có "
               "dây, mang lại tiết kiệm chi phí lắp đặt và vận hành. Cũng có "
               "một lĩnh vực mà công nghệ không dây không có tương đương có "
               "dây: nhận dạng bằng tần số vô tuyến (radio-frequency tagging)."))

    b.append(h4("23.5.1 LAN không dây", "23.5.1 Wireless LAN"))
    b.append(p("Một số tiêu chuẩn không dây của IEEE, ISO và ITU có tiềm năng "
               "thay thế mạng có dây trong tự động hóa công nghiệp. Tính đến "
               "giữa năm 2005, giải pháp thay thế duy nhất sẵn có là một số "
               "liên kết thiết bị hiện trường thường dùng ở nơi chi phí đi "
               "dây quá cao. Có trường hợp LAN không dây được thay cho các "
               "đoạn mạng Ethernet có dây vì lý do tiết kiệm hoặc khả thi, "
               "nhưng chưa nhà cung cấp tự động hóa công nghiệp nào chuẩn hóa "
               "việc dùng LAN không dây. ISA đã thành lập ủy ban tiêu chuẩn "
               "SP100 để nghiên cứu vấn đề này và xây dựng hướng dẫn, thực "
               "hành đề xuất và tiêu chuẩn."))
    b.append(p("Nhìn chung, LAN không dây có thể thay cho các lớp thấp nhất "
               "(vật lý và môi trường) của stack truyền thông ISO/OSI. Tuy "
               "nhiên, đặc tính của LAN không dây khác khá nhiều so với đoạn "
               "LAN có dây bị thay thế. Miễn những khác biệt đó vẫn chấp nhận "
               "được với ứng dụng thì hiệu năng không bị ảnh hưởng nhiều. "
               "Truyền thông vô tuyến có thể kém tin cậy hơn truyền thông có "
               "dây do nhiễu và suy giảm tín hiệu từ nhiều nguồn. Miễn giao "
               "thức tổng thể có phát hiện và phục hồi lỗi thì khi sử dụng sẽ "
               "ít thấy khác biệt thực tế so với LAN có dây."))

    b.append(h4("23.5.2 Nhận dạng bằng tần số vô tuyến",
                "23.5.2 Radio-frequency Tagging"))
    b.append(p("Nhận dạng bằng tần số vô tuyến là một phần của lĩnh vực Nhận "
               "dạng Tự động (Automatic Identification), vốn cũng gồm mã "
               "vạch. Vì lý do đó, thẻ tần số vô tuyến thường được gọi là RFID "
               "(radio frequency identification), dù ứng dụng còn nhiều hơn "
               "chỉ là nhận dạng."))
    b.append(p("Thẻ RFID có thể là những “biển số” đơn giản như nhãn mã vạch. "
               "Trong các ứng dụng nhận dạng đó, thẻ RFID có một trường 64 "
               "đến 128 bit chứa số nhận dạng duy nhất. Máy đọc có thể lấy giá "
               "trị này khi vật mang thẻ đi vào vùng đọc. Dữ liệu về vật được "
               "mang đó sau đó được truy xuất từ cơ sở dữ liệu và xử lý. Thẻ "
               "RFID không chứa dữ liệu khác ngoài giá trị ID, vì vậy mức bảo "
               "mật của thẻ tương đương với cơ sở dữ liệu chứa dữ liệu vật."))
    b.append(p("Tầm đọc của thẻ RFID có thể thay đổi từ vài xentimét đến vài "
               "mét, tùy công nghệ thẻ và máy đọc. Thẻ thụ động (passive) "
               "được cấp năng lượng từ trường điện từ của máy đọc và gửi một "
               "thông điệp ngắn chứa giá trị ID. Với anten khuếch đại cao "
               "(high gain antenna), có thể đọc các thẻ này ở khoảng cách tới "
               "khoảng 3 mét. Thẻ chủ động (active) có pin và thường có thể "
               "đọc ở khoảng cách tới khoảng 10 mét."))
    b.append(p("Nhiều cơ quan ban hành tiêu chuẩn mã hóa và giao thức cho thẻ, "
               "nhưng cơ quan có thẩm quyền toàn cầu là EPC Global. Hiện có "
               "một loạt tiêu chuẩn đang được xem xét dưới dạng Đặc tả Công "
               "khai ISO/IEC (ISO/IEC Publicly Available Specifications, PAS) "
               "—một bước trong tiến trình trở thành tiêu chuẩn quốc tế đầy "
               "đủ. Tiêu chuẩn đã được ban hành cho cả thẻ EPC Global Type 1 "
               "và Type 2. Nhìn chung, thẻ Type 1 của EPC Global là thẻ RFID "
               "thụ động, có thể ghi lại được. Thẻ Type 2 là thẻ chủ động, có "
               "cả trường ID có thể ghi lại lẫn trường dữ liệu có thể "
               "đọc/ghi. EPC Global cũng quản lý tiêu chuẩn Đánh số Bài viết "
               "Điện tử (Electrical Article Numbering, EAN), là phần mở rộng "
               "của UPC (Universal Product Code) cũ hơn hiện dùng trên nhãn "
               "mã vạch ở Bắc Mỹ."))
    b.append(p("Thẻ Type 2 có thể chứa dữ liệu được ghi trong quá trình sản "
               "xuất và kiểm tra. Hiện chưa có tiêu chuẩn cho định dạng của "
               "dữ liệu này, trừ khi nó là cơ sở dữ liệu được chuyển giữa nhà "
               "cung cấp và khách hàng. Loại dữ liệu này thường gọi là giao "
               "dịch (transaction), đã là chủ đề của một bộ tiêu chuẩn khác "
               "gọi là Trao đổi Dữ liệu Điện tử (Electronic Data Interchange, "
               "EDI). Tiêu chuẩn EDI đã tồn tại cho nhiều ngành để truyền trên "
               "mạng dữ liệu có dây riêng giá trị gia tăng (private "
               "value-added wired data communications networks). Công trình "
               "gần đây giúp các định dạng dữ liệu này dùng được để ghi vào "
               "thẻ Type 2. Công trình đó do UN/EDIFACT (United Nations rules "
               "for Electronic Data Interchange for Administration, Commerce "
               "and Transport) thực hiện, tổ chức đã xác định định dạng cho "
               "mọi trao đổi dữ liệu điện tử độc lập với mạng hoặc môi trường."))

    b.append(h4("23.6 Tài liệu tham khảo", "23.6 Bibliography"))
    b.append(refs(REFS_VI))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("23.3.5 Session Layer", "23.3.5 Session Layer"))
    b.append(p("It is also useful to think about the use of large all-digital "
               "telephone networks. Here, the session layer contains the "
               "protocol for establishing and holding open a virtual "
               "end-to-end connection for the voice grade telephone call."))
    b.append(p("The session layer is not often used for industrial automation "
               "communications protocols. Unlike the lower four layers, the "
               "session layer provides sustaining connections between "
               "applications on different computers across the network. These "
               "connected services in industrial automation networks are "
               "usually implemented at the application layer or in the actual "
               "application itself. The layer originated with the use of "
               "sockets in UNIX software for connection between concurrent "
               "processes. The session layer extends the UNIX socket across "
               "the network."))

    b.append(h4("23.3.6 Presentation Layer", "23.3.6 Presentation Layer"))
    b.append(p("Industrial automation networks also do not often use a "
               "specific presentation layer; the corresponding functionality "
               "is embedded into the application layer when needed. The three "
               "traditional functions of the presentation layer are:"))
    b.append(p("Translation<br>Compression<br>Encryption"))
    b.append(p("Because the computers at each end of the communications "
               "connection may be quite different, any differences in data "
               "formats and character encoding are resolved in the "
               "presentation layer. The classic function was the translation "
               "between ASCII and EBCDIC character encoding as defined by the "
               "American National Standards Institute (ANSI) and that defined "
               "by IBM for all of its mainframe computers."))
    b.append(p("Data transmissions are often compressed during the "
               "communications process to conserve bandwidth. The application "
               "can also compress files, but that does not define the dynamic "
               "compression used by modem communications standards. "
               "Compression was frequently used in the days of telephone-line "
               "modem transmission, but is used less frequently true today "
               "with broadband transmission."))
    b.append(p("Data encryption is widely used to establish virtual private "
               "networks (VPNs), because safeguarding data against interception "
               "is necessary when use of a very public carrier such as the "
               "Internet. Wireless data transmission also exposes the data to "
               "eavesdropping and is corrected with the robust Advanced "
               "Encryption Standard (AES) that has been adopted as part of the "
               "privacy standard for wireless data transmission, IEEE 802.11i "
               "(also known as Wireless Protected Access)."))

    b.append(h4("23.3.7 Application Layer", "23.3.7 Application Layer"))
    b.append(p("The application layer is the top layer of the formal "
               "communications stack, but it is not the software that we think "
               "of as an “application.” Many times applications use features "
               "of the operating system that in turn use some of the services "
               "provided by the application layer. The following are typical "
               "services provided by the application layer:"))
    b.append(p("HTTP – Hypertext Transfer Protocol (Worldwide Web)<br>"
               "FTP – File Transfer Protocol<br>"
               "SMTP – Simple Mail Transfer Protocol (e-Mail)<br>"
               "DHCP – Dynamic Host Communications Protocol<br>"
               "Telnet – A text-based command and control language for remote "
               "computers<br>"
               "SNMP – Simple Network Management Protocol<br>"
               "RMON – Remote network monitoring protocol"))
    b.append(p("All of these services are part of the TCP/IP “suite” of "
               "protocols. Layers 1-4 and 7 are defined by the Internet "
               "standards, a set of documents called Request for Comments "
               "(RFC) administered by the IETF."))

    b.append(h4("23.4 Network Topology", "23.4 Network Topology"))
    b.append(p("All data communications networks connect devices positioned "
               "for their application, not for the convenience of the network "
               "installation. The network architecture, or wiring plan, is "
               "called the “topology” designed to interconnect network "
               "devices. The network protocol must be aware of, and compatible "
               "with, the topology selected—they are not independent."))

    b.append(h4("23.4.1 Star Topology", "23.4.1 Star Topology"))
    b.append(p("The most popular of all network topologies is the star, "
               "illustrated in Figure 23-2. They are used in practically all "
               "office networks, especially where Ethernet and Token Ring are "
               "used. Star networks usually have an active server, switch, or "
               "hub at the central location. The spokes of the star are "
               "directly connected to the remote device with no branching. "
               "Centralization of the server, switch, or hub allows easy "
               "reconfiguration of the network as the devices move from one "
               "location to another. It also places most of the active network "
               "equipment at one central location for easier maintenance."))
    b.append(fig(2, F.fig_f232()))

    b.append(h4("23.4.2 Multidrop Topology", "23.4.2 Multidrop Topology"))
    b.append(p("Some manufacturing equipment is built as a long sequence of "
               "machines organized in a straight line. Accordingly, the "
               "sensors and actuators are positioned along the manufacturing "
               "line. The most natural method to wire these devices is with a "
               "“trunk cable” with “drops” to each device. Because many drops "
               "are required, this topology is called multidrop. The network "
               "protocol must support this topology, because, unlike a star "
               "with individual connections to a central location, all "
               "connected devices will receive any message placed on a "
               "multidropped network. The trunk wire, or bus as it is commonly "
               "called, must drive the entire line and all of the drops. A "
               "multidrop topology is sometimes used with a peer-to-peer "
               "protocol that allows direct communications between devices, "
               "but is often used with a master/slave protocol that only "
               "allows communications between the master and one slave "
               "device. A multidropped network is illustrated in Figure "
               "23-3."))
    b.append(fig(3, F.fig_f233()))

    b.append(h4("23.4.3 Daisy-chain Topology",
                "23.4.3 Daisy-chain Topology"))
    b.append(p("Very similar to the multidropped network topology, a "
               "daisy-chain network is designed for devices laid out in a "
               "linearly distributed pattern. However, each device must drive "
               "the signal on the wire only as far as the next device, often "
               "requiring less power than a multidropped topology. Data not "
               "intended for a device is always forwarded to the next device. "
               "To use a daisy-chain topology for peer-to-peer devices, the "
               "data path must move data in both directions; therefore daisy "
               "chain is not often used for peer-to-peer protocol networks. "
               "Figure 23-4 illustrates a daisy-chain topology."))
    b.append(fig(4, F.fig_f234()))

    b.append(h4("23.4.4 Ring Topology", "23.4.4 Ring Topology"))
    b.append(p("Ring networks are usually used when organizations desire "
               "high-reliability networking. The ring network is very similar "
               "to the daisy-chain topology except the last device is always "
               "wired back to the first device or network master device. "
               "Figure 23-5 illustrates a simple ring topology network."))
    b.append(fig(5, F.fig_f235()))
    b.append(p("Most ring networks used in automation for high reliability "
               "actually use a dual ring with data moving in opposite "
               "directions: counter-rotating rings. Dual redundant "
               "counter-rotating rings allow all communications to continue "
               "uninterrupted when the network cable is cut at any one "
               "location. Figure 23-6 illustrates a dual redundant "
               "counter-rotating ring topology."))
    b.append(fig(6, F.fig_f236()))

    b.append(h4("23.4.5 Mesh Topology", "23.4.5 Mesh Topology"))
    b.append(p("Mesh networks have more than one data path between network "
               "nodes to achieve path redundancy for reliability. However, "
               "mesh networks also usually have an increased protocol burden "
               "called “routing.” In most other networks, there are no "
               "alternative paths—the one path is fully determined by the "
               "wiring. Mesh networks, because they have alternative paths, "
               "need to have the route defined by the destination address when "
               "a message enters the network. The Internet itself is a very "
               "large wired mesh network that was designed to survive loss of "
               "a major part of the network during a nuclear disaster. Figure "
               "23-7 illustrates a wired mesh network topology in which each "
               "device is wired to every other device."))
    b.append(fig(7, F.fig_f237()))
    b.append(p("Mesh networks do not require that every device be directly "
               "connected to every other device. To reach devices not directly "
               "connected, routing tables must be constructed to supply "
               "sufficient information to pass messages to a directly "
               "connected device in the “direction” of the intended device. "
               "Each time a message is passed in such a direction is called a "
               "hop. The Internet generally reaches the final destination in "
               "less than 15 hops, for example. Routing tables for the "
               "Internet are exceedingly complex, but industrial mesh networks "
               "with a limited number of devices are not very complex."))
    b.append(p("One of the newest trends in networking is wireless data links. "
               "Mesh networking provides redundancy in wireless networks "
               "without the large cost of redundant wiring connections, "
               "although the cost of routing still applies. A wireless mesh "
               "network is illustrated in Figure 23-8."))
    b.append(fig(8, F.fig_f238()))

    b.append(h4("23.5 Wireless Networks", "23.5 Wireless Networks"))
    b.append(p("Few question the future role of wireless networks in "
               "industrial automation, but in 2005 there are few installations "
               "or standards for using wireless in this industry. Already "
               "mentioned in context of network topologies has been the "
               "wireless mesh network as differentiated from wired mesh "
               "networks. Clearly, the cost reductions made possible by "
               "eliminating wiring is beneficial, especially in the industrial "
               "environment where the cost of wiring through plant areas "
               "densely packed with equipment and power wiring may be "
               "prohibitive."))
    b.append(p("There are several areas in which wireless networks and radio "
               "technology are very useful in data communications within the "
               "manufacturing environment. In many cases, wireless replaces "
               "wired communications with a resulting installation and "
               "operational cost savings. There is also one area in which "
               "wireless technology has no equivalent in wired communications: "
               "radio-frequency tagging."))

    b.append(h4("23.5.1 Wireless LAN", "23.5.1 Wireless LAN"))
    b.append(p("Several IEEE, ISO, and ITU wireless standards have the "
               "potential to substitute for wired networks in industrial "
               "automation. As of mid-2005 the only available substitutions "
               "are for some field instrumentation links typically used where "
               "wired costs have been prohibitive. There are some situations "
               "in which wireless LANs have been substituted for wired "
               "Ethernet network segments for a variety of cost savings or "
               "feasibility reasons, but no industrial automation supplier has "
               "standardized on the use of wireless LANs. ISA has formed the "
               "SP100 standards committee to study the subject and to develop "
               "guidelines, recommended practices, and standards."))
    b.append(p("In general, wireless LANs may be substituted for the lowest "
               "layers (physical and media) of the ISO/OSI communications "
               "stack. However, the characteristics of the wireless LAN will "
               "be quite different from the wired LAN segment displaced. As "
               "long as those differences are acceptable for the application, "
               "there will be few performance effects. Radio communications "
               "may not be as reliable as wired communications due to "
               "interference effects and fading that can come from many "
               "sources. As long as the overall protocol provides for error "
               "detection and recovery, few actual differences from wired "
               "LANs may actually be noted during use."))

    b.append(h4("23.5.2 Radio-frequency Tagging",
                "23.5.2 Radio-frequency Tagging"))
    b.append(p("Radio-frequency tagging is part of the Automatic "
               "Identification field that also includes bar coding. For this "
               "reason radio-frequency tags are often called RFID for radio "
               "frequency identification, but there are more applications "
               "than just ID."))
    b.append(p("RFID tags may be simple “license plates” such as barcode "
               "labels. In these ID applications, the RFID tag has a 64- to "
               "128-bit field filled with a unique number. A reader may obtain "
               "this value as the item with the tag passes within its reading "
               "range. Data on the tagged item is then retrieved from a "
               "database and processed. RFID tags do not contain data other "
               "than their ID value, and so may be as secure as the database "
               "containing the item data."))
    b.append(p("Reading range for RFID tags may vary from a few centimeters "
               "to a few meters, depending upon tag and reader technology. "
               "Passive tags are powered by an electromagnetic field from the "
               "reader, and send a short message containing the ID value. "
               "Using a high gain antenna, it is possible to read such tags at "
               "distances up to about 3 meters. Active tags contain a battery "
               "and can usually be read from distances up to about 10 meters."))
    b.append(p("A variety of agencies issue tag encoding and protocol "
               "standards, but the worldwide authority is EPC Global. There "
               "are a series of standards currently being considered as "
               "ISO/IEC Publicly Available Specifications (PAS), a step in "
               "the process of becoming full international standards. "
               "Standards have been issued for both Type 1 and Type 2 EPC "
               "Global tags. Generally, EPC Global Type 1 standard tags are "
               "for passive, rewritable, RFID tags. Type 2 tags are active and "
               "have both a rewritable ID field as well as a read/write data "
               "field. EPC Global also controls the standards for Electrical "
               "Article Numbering (EAN) that is an extension of the older UPC "
               "(Universal Product Code) now used for barcode labels in North "
               "America."))
    b.append(p("Type 2 tags may contain data that can be written as part of "
               "the manufacturing and inspection process. Currently, there "
               "are no standards for the format of this data, except when it "
               "is a database to be passed between a supplier and customer. "
               "This type of data is generally called a transaction that has "
               "been the subject of another set of standards called Electronic "
               "Data Interchange (EDI). Standards for EDI have existed for "
               "several industries for transmission on private value-added "
               "wired data communications networks. Recent work makes these "
               "data formats available for writing to Type 2 tags. The work "
               "has been done by UN/EDIFACT (United Nations rules for "
               "Electronic Data Interchange for Administration, Commerce and "
               "Transport), which has been defining the format for any "
               "electronic data interchange independent of the network or "
               "medium."))

    b.append(h4("23.6 Bibliography", "23.6 Bibliography"))
    b.append(refs(REFS_EN))
    return "".join(b)
