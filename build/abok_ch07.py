# -*- coding: utf-8 -*-
"""ABOK Unit 7 — Topic 7, Control Equipment.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 97-108
(printed pp. 89-100). Five figures, no numbered tables or equations,
three references and the author bio are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, fig
import abokfig07 as F

PAGES_SRC = 12
BYLINE = "Douglas C. White · ISA, 2006 (2nd ed.)"
TITLE_EN = "Control equipment"
TITLE_VI = "Thiết bị điều khiển"

REFERENCES = [
    "Feeley, J., et al. “100 Years of Process Automation.” <i>Control Magazine</i>. "
    "(Vol. XII, No. 12), December 1999 (Special Issue).",
    "ANSI/ISA-50 Series, Parts 2-6 - <i>Fieldbus Standard for Use in Industrial "
    "Control Systems</i>.",
    "IEC 61158 Series, Parts 1-6 - <i>Digital Data Communications for Measurement "
    "and Control – Fieldbus for Use in Industrial Control Systems</i>.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> đầu vào/đầu ra (I/O) · khí nén 3-15 psi · "
                "4-20 mA · I/O rời rạc · truyền thông nối tiếp · HART · bus số · mạng điều khiển · "
                "mô-đun điều khiển · DCS · giao diện người–máy (HMI) · faceplate · cảnh báo · "
                "lịch sử/xu hướng · OPC · XML/SOAP · ESD · PLC · HMI-SCADA")
    return ("<b>Key terms in this unit.</b> input/output (I/O) · pneumatic 3-15 psi · 4-20 mA · "
            "discrete I/O · serial communication · HART · digital buses · control network · "
            "control module · DCS · human machine interface (HMI) · faceplate · alarms · "
            "historian/trend · OPC · XML/SOAP · ESD · PLC · HMI-SCADA")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> PDF trang 97 mang số in 89, nên từ Chủ đề 7 trở "
                "đi trang in = trang PDF − 8 (Chủ đề 6 vẫn dùng − 9); các trang in 101 và 102 "
                "không có trong sách, PDF trang 109 là trang in 103 và mở đầu Chủ đề 8, vì đơn vị "
                "này kết thúc tại PDF trang 108 / trang in 100. Giữ nguyên `3-15 psi`, `4-20 mA`, "
                "`16-bit converters`, `about 0.1%, i.e., 4 significant digits`; các nhãn `HART/ "
                "Classic I/O` (có dấu cách sau dấu gạch chéo), `H1 Fieldbus` và `Profibus`; cùng "
                "các cách viết `FOUNDATION fieldbus`, `PROcess FieldBUS`, `Profibus DP or "
                "Decentralized Peripherals`, `AS-i, or Actuator Sensor interface`, `DeviceNet`, "
                "`TCP/IP`, `ISO-OSI`. Danh sách tác vụ thời gian thực ở 7.4 giữ ký tự đầu dòng "
                "không có dấu cách trước `Execute step` và `Diagnostics`, các mục con lồng nhau, "
                "`and, or, not, nand, nor`, `equal to, greater than, less than, not equal to` và "
                "`sensor to boardroom`. Giữ `Object Linking and Execution (OLE)` (không phải "
                "“Embedding”), `OLE for Process Control (OPC)`, `eXtensible Markup Language "
                "(XML)`, `SOAP`, `XML-RPC`, `Microsoft's .NET software architecture`. Tiêu đề "
                "`7.6 HMI—System Workstation` dùng dấu gạch ngang dài không có dấu cách, còn "
                "`HMI-SCADA` dùng dấu gạch ngang ngắn. Dấu câu tài liệu tham khảo được giữ "
                "nguyên, kể cả `Feeley, J., et al. “100 Years of Process Automation.” Control "
                "Magazine. (Vol. XII, No. 12), December 1999 (Special Issue).`; tiểu sử tác giả "
                "giữ `Douglas C. “Doug” White`, `BChE from the University of Florida`, `MS from "
                "California Institute of Technology` và `MA and PhD from Princeton University`.")
    return ("<b>Source quirks.</b> PDF p. 97 carries printed p. 89, so from Topic 7 onward "
            "printed page = PDF page − 8 (Topic 6 used − 9); printed pp. 101 and 102 are absent, "
            "and PDF p. 109 is printed p. 103 and begins Topic 8, so this unit ends at PDF p. 108 "
            "/ printed p. 100. Retained as printed: `3-15 psi`, `4-20 mA`, `16-bit converters`, "
            "`about 0.1%, i.e., 4 significant digits`; the labels `HART/ Classic I/O` (with the "
            "space after the slash), `H1 Fieldbus` and `Profibus`; and `FOUNDATION fieldbus`, "
            "`PROcess FieldBUS`, `Profibus DP or Decentralized Peripherals`, `AS-i, or Actuator "
            "Sensor interface`, `DeviceNet`, `TCP/IP`, `ISO-OSI`. The long real-time task list in "
            "7.4 keeps the unspaced bullet glyph before `Execute step` and `Diagnostics`, their "
            "nested items, `and, or, not, nand, nor`, `equal to, greater than, less than, not "
            "equal to` and `sensor to boardroom`. Also retained: `Object Linking and Execution "
            "(OLE)` (not “Embedding”), `OLE for Process Control (OPC)`, `eXtensible Markup "
            "Language (XML)`, `SOAP`, `XML-RPC`, `Microsoft's .NET software architecture`. The "
            "heading `7.6 HMI—System Workstation` uses an em dash with no spaces, while "
            "`HMI-SCADA` uses a hyphen. Reference punctuation is kept exactly, including "
            "`Feeley, J., et al. “100 Years of Process Automation.” Control Magazine. (Vol. "
            "XII, No. 12), December 1999 (Special Issue).`; the bio keeps `Douglas C. “Doug” "
            "White`, `BChE from the University of Florida`, `MS from California Institute of "
            "Technology` and `MA and PhD from Princeton University`.")


def body_vi():
    b = [h2("7 — " + TITLE_VI, "7 — " + TITLE_EN)]
    b.append(h3("Chủ đề 7 — Thiết bị điều khiển", "Topic 7 — Control Equipment"))
    b.append(p("<i>Tác giả: Douglas C. White.</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Đầu vào/đầu ra (I/O)", "Giao diện linh kiện khí nén – 3-15 psi",
        "I/O tương điện tử chuẩn – 4-20 mA", "I/O rời rạc", "Truyền thông nối tiếp",
        "HART", "Bus số", "I/O chuyên dụng", "Không dây", "Mạng điều khiển",
        "Mô-đun điều khiển", "Cơ sở dữ liệu", "Cấu hình", "Dự phòng", "Sao lưu",
        "Nâng cấp phiên bản trực tuyến", "Giao diện người–máy (HMI)", "Bàn phím",
        "Màn hình chuẩn", "Cảnh báo", "Trình tự sự kiện", "Gói lịch sử/xu hướng",
        "HMI – Trạm làm việc hệ thống", "Máy chủ ứng dụng", "Khả năng truy cập từ xa",
        "Kết nối", "Các hệ thống điều khiển khác", "Hệ thống dừng khẩn cấp (ESD)",
        "Bộ điều khiển logic lập trình được", "Hệ thống HMI-SCADA",
        "Sự phát triển trong tương lai của DCS",
    ]))

    b.append(h4("7.1 Giới thiệu và tổng quan", "7.1 Introduction and Overview"))
    b.append(p("Các phần trước đã thảo luận về cảm biến, cơ cấu chấp hành và thuật toán điều "
               "khiển. Chủ đề của phần này là tích hợp phần cứng và phần mềm của ba yếu tố đó "
               "để tạo thành một vòng điều khiển. Những nhà máy quá trình sớm nhất có rất nhiều "
               "chỉ thị đo lường tại chỗ và nhiều van điều khiển tại chỗ. Người vận hành đi "
               "quanh nhà máy và chỉnh tay van dựa trên kinh nghiệm cùng số đọc trên đồng hồ; "
               "có thể họ mang theo bảng ghi để lưu vài giá trị đo quan trọng và một số hướng "
               "dẫn phối hợp chung. Người vận hành chính là bộ điều khiển, đồng thời là liên "
               "kết giữa cảm biến và cơ cấu chấp hành."))
    b.append(p("Người ta thường cho rằng sự tích hợp trực tiếp sớm nhất giữa cảm biến và bộ điều "
               "khiển là bộ điều tốc của động cơ hơi nước do James Watt phát triển những năm "
               "1780, dùng tác động cơ khí để điều chỉnh áp suất hơi. Thập niên 1870, William "
               "Fisher phát triển một bộ điều chỉnh điều chỉnh lưu lượng hơi tới bơm theo áp "
               "suất đầu ra. Khoảng năm 1900 xuất hiện các bộ điều khiển khí nén kết hợp cảm "
               "biến khí nén phát hiện lưu lượng, mức hoặc áp suất, tính toán lượng thay đổi "
               "cần thiết và gửi tín hiệu khí nén tới van màng. Chúng được lắp tại chỗ và người "
               "vận hành lại đi quanh nhà máy để chỉnh từng bộ điều khiển. Máy phát khí nén "
               "xuất hiện những năm 1930, cho phép hiển thị từ xa đáp ứng của biến và chỉnh "
               "điểm đặt từ xa, dẫn tới những phòng điều khiển tập trung đầu tiên, nơi có thể "
               "phối hợp điều khiển nhiều bộ điều khiển tại một vị trí. Biểu đồ tròn lớn được "
               "dùng để hiển thị đáp ứng, và tường phòng điều khiển thường kín những biểu đồ "
               "này."))
    b.append(p("Bộ điều khiển tương đơn vòng điện tử xuất hiện những năm 1940 và 1950, dần được "
               "dùng thay bộ điều khiển khí nén nhờ đáp ứng điều khiển tốt hơn, độ chính xác cao "
               "hơn, kích thước nhỏ hơn và chi phí bảo trì thấp hơn. Từ cuối thập niên 1950 đến "
               "thập niên 1960, một số lắp đặt dùng máy tính tập trung để thực hiện trực tiếp "
               "mọi thuật toán điều khiển của nhà máy; các hệ thống này gọi là điều khiển số "
               "trực tiếp (DDC), nhưng chi phí và độ tin cậy hạn chế việc áp dụng rộng rãi. "
               "Trong thập niên 1970, hệ thống điều khiển phân tán (DCS) dựa trên bộ vi xử lý "
               "thương mại được giới thiệu và áp dụng rộng rãi. Các hệ thống này chuyển mọi dữ "
               "liệu sang dạng số, thực hiện nhiều bộ điều khiển trong một linh kiện điện tử, "
               "dùng ống tia âm cực (CRT) làm giao diện người vận hành và bàn phím để điều "
               "khiển, đồng thời nối tất cả thành phần bằng một mạng dữ liệu số duy nhất. Chữ "
               "“phân tán” trong DCS có nghĩa là các tác vụ phần mềm điều khiển khác nhau được "
               "thực hiện trong các thiết bị vật lý khác nhau, dưới một chương trình phần mềm "
               "tổng thể phối hợp và lập lịch. Sự phát triển những năm 1990 của máy tính cá nhân "
               "(PC) chi phí thấp cùng máy chủ, hệ điều hành chuẩn như Microsoft Windows, chuẩn "
               "truyền thông bên ngoài và giao thức bus số chuẩn đã cho phép giới thiệu thế hệ "
               "DCS mới."))
    b.append(p("Các thành phần của một DCS hiện đại được cho trong Hình 7-1. Những thành phần "
               "chính của hệ thống điển hình gồm kết nối và xử lý đầu vào/đầu ra, mô-đun điều "
               "khiển, trạm người vận hành, trạm làm việc hệ thống, máy chủ ứng dụng và bus "
               "điều khiển quá trình. Mỗi thành phần được thảo luận kỹ hơn ở các phần sau."))
    b.append(fig(1, F.fig_f701()))

    b.append(h4("7.2 Đầu vào/đầu ra (I/O)", "7.2 Input/Output (I/O)"))
    b.append(p("Bước đầu tiên của điều khiển là chuyển phép đo cảm nhận được thành giá trị đọc "
               "mà thuật toán điều khiển có thể đánh giá. Trước đây người ta thường đưa mọi I/O "
               "của nhà máy về các bảng phân phối tín hiệu (marshalling panel) trong tòa nhà "
               "điều khiển, từ đó nối đến bộ điều khiển; cách này giúp bảo trì và nâng cấp thiết "
               "bị dễ dàng. Nhiều loại thiết bị phải được nối vào một DCS hiện đại, mỗi giao "
               "diện có yêu cầu điện tử và vật lý riêng. Mỗi loại I/O nêu dưới đây cần một thẻ "
               "giao diện I/O chuyên dụng riêng để chuyển tín hiệu thành giá trị số dùng trong "
               "DCS."))

    b.append(h4("7.2.1 Giao diện linh kiện khí nén – 3-15 psi",
                "7.2.1 Pneumatic Component Interface – 3-15 psi"))
    b.append(p("Khi bộ điều khiển và máy phát khí nén ra đời, người ta nhận thấy cần một dải tín "
               "hiệu vào/ra chuẩn để thiết bị của nhiều nhà sản xuất có thể dùng trong cùng một "
               "nhà máy. Dải 3-15 pound trên inch vuông (psi) được chọn, với 3 psi ứng với 0% "
               "thang đo và 15 psi ứng với 100%. Vẫn còn nhiều bộ điều khiển khí nén đang vận "
               "hành; việc giao tiếp chúng với DCS hiện đại thường cần bộ chuyển đổi "
               "áp suất/dòng điện (P/I) ở đầu vào và bộ chuyển đổi I/P ở đầu ra từ thẻ I/O tới "
               "bộ điều khiển, trong khi bản thân thẻ giao diện là loại tương điện tử chuẩn."))

    b.append(h4("7.2.2 I/O tương điện tử chuẩn – 4-20 mA",
                "7.2.2 Standard Electronic Analog I/O – 4-20 mA"))
    b.append(p("Khi thiết bị đo điện tử lần đầu được giới thiệu, cũng có nhiều chuẩn khác nhau "
               "cho tín hiệu I/O điện tử. Cuối cùng tín hiệu một chiều (DC) tương 4-20 "
               "milliampere (mA) được chọn làm chuẩn và vẫn là định dạng đầu vào/đầu ra được "
               "dùng rộng rãi nhất. Mỗi tín hiệu dùng cho điều khiển có dây riêng, được đưa về "
               "bảng phân phối tín hiệu rồi nối tới bộ điều khiển. Các thẻ I/O tương được dùng "
               "phổ biến nhất là bộ chuyển đổi 16-bit, nghĩa là độ phân giải tối đa khoảng "
               "0,1%, i.e., 4 significant digits."))

    b.append(h4("7.2.3 I/O rời rạc", "7.2.3 Discrete I/O"))
    b.append(p("Có nhiều thiết bị như công tắc hành trình và động cơ có trạng thái nhị phân, "
               "tức là tắt hoặc bật. Chúng cần xử lý I/O riêng so với I/O tương và, thường "
               "nhất, cần thẻ I/O riêng."))

    b.append(h4("7.2.4 Truyền thông nối tiếp", "7.2.4 Serial Communication"))
    b.append(p("Với thiết bị tương đối phức tạp như sắc ký khí, thiết bị giám sát rung, điều "
               "khiển tua-bin và PLC, người ta muốn truyền nhiều hơn một giá trị tương và/hoặc "
               "một tín hiệu số. Giao thức truyền thông nối tiếp và mạch điện giao diện được "
               "phát triển để hỗ trợ việc này. Modbus là một trong những giao thức phổ biến "
               "nhất. Các thanh ghi I/O trong thiết bị hỗ trợ lệnh đọc/ghi định nghĩa sẵn; các "
               "triển khai gần đây cũng hỗ trợ truyền khối dữ liệu bên cạnh truyền từng giá trị."))

    b.append(h4("7.2.5 HART", "7.2.5 HART"))
    b.append(p("Việc thu nhỏ máy tính liên tục cho phép bổ sung năng lực tính toán nâng cao cho "
               "thiết bị hiện trường (“thiết bị thông minh”), tạo nhu cầu về một giao thức có "
               "thể truyền thêm thông tin mà không cần thêm dây. Giao thức Highway Addressable "
               "Remote Transducer (HART) ban đầu do Rosemount phát triển những năm 1980 và "
               "được chuyển giao cho một tổ chức độc lập, HART Communication Foundation, năm "
               "1993. HART giữ tín hiệu 4-20 mA để đo lường và truyền thông tin chẩn đoán khác "
               "trên cùng một đường dây vật lý bằng giao thức số. Cần một thẻ I/O HART chuyên "
               "dụng để đọc cả tín hiệu tương lẫn thông tin chẩn đoán từ cùng một dây."))

    b.append(h4("7.2.6 Bus số", "7.2.6 Digital Buses"))
    b.append(p("Vì DCS hiện đại là hệ thống số và thiết bị đo hiện trường mới hỗ trợ truyền "
               "thông số, nhu cầu tự nhiên xuất hiện là một bus số hoàn chỉnh để nối chúng. Giao "
               "thức như vậy giảm yêu cầu dây dẫn, vì nhiều thiết bị có thể nối vào cùng một "
               "đoạn bus mà không cần dây riêng cho từng tín hiệu. Thường thì dây bus được nối "
               "trực tiếp vào bộ điều khiển, bỏ qua bảng phân phối tín hiệu và giảm thêm chi phí "
               "lắp đặt. Có nhiều bus số đang được dùng; những loại phổ biến hơn được mô tả "
               "dưới đây."))
    b.append(p("<b>Fieldbus.</b> FOUNDATION fieldbus là giao thức truyền thông số hỗ trợ kết nối "
               "giữa cảm biến, cơ cấu chấp hành và bộ điều khiển. Giao thức cấp nguồn cho thiết "
               "bị hiện trường, hỗ trợ phân tán chức năng tính toán và đóng vai trò mạng cục "
               "bộ. Ví dụ, với FOUNDATION fieldbus có thể nối số một máy phát thông minh với "
               "một van thông minh và thực thi thuật toán điều khiển PID ngay trong điện tử của "
               "van, mang lại độ tin cậy cao hơn nhờ cấu trúc này. Chuẩn FOUNDATION fieldbus do "
               "một tổ chức độc lập, Fieldbus Foundation, quản lý."))
    b.append(p("<b>Profibus.</b> Profibus, hay PROcess FieldBUS, ban đầu là chuẩn của Đức và "
               "nay là chuẩn châu Âu. Có nhiều biến thể: Profibus DP or Decentralized Peripherals "
               "tập trung vào tự động hóa nhà máy, trong khi Profibus PA hướng tới công nghiệp "
               "quá trình. Profibus do tổ chức Profibus International quản lý."))
    b.append(p("<b>AS-i.</b> AS-i, hay Actuator Sensor interface, cung cấp mạng số chi phí thấp "
               "truyền thông tin có thể mã hóa bằng vài bit số. Giao thức phổ biến cho thiết bị "
               "rời rạc hỗ trợ chỉ thị bật/tắt như khởi động cơ, công tắc mức, van bật/tắt và "
               "cuộn điện từ."))
    b.append(p("<b>DeviceNet.</b> DeviceNet là giao thức truyền thông số hỗ trợ thông điệp hai "
               "chiều tới tám byte. Nó thường được dùng cho bộ truyền tốc độ thay đổi, cụm van "
               "điện từ, điều khiển van rời rạc và một số khởi động cơ."))
    b.append(p("<b>Ethernet.</b> Một số thiết bị hiện trường như máy phân tích trực tuyến tinh "
               "vi hiện hỗ trợ kết nối Ethernet trực tiếp dùng giao thức TCP/IP chuẩn."))

    b.append(h4("7.2.7 I/O chuyên dụng", "7.2.7 Specialized I/O"))
    b.append(p("Có nhiều phép đo chuyên dụng với yêu cầu giao diện cũng rất riêng."))
    b.append(p("<b>Cặp nhiệt điện.</b> Cặp nhiệt điện có thể được bù hoặc không được bù điểm "
               "nối lạnh. Mỗi định dạng đầu vào cần phép tính khác nhau để chuyển tín hiệu "
               "thành giá trị đọc. Bộ ghép kênh thường được dùng cho nhiều lần đọc cặp nhiệt "
               "điểm để giảm dây I/O."))
    b.append(p("<b>Đếm xung.</b> Với đồng hồ tua-bin và một số thiết bị khác, cần cộng dồn số "
               "xung đã truyền kể từ một thời điểm bắt đầu định nghĩa sẵn."))

    b.append(h4("7.2.8 Không dây", "7.2.8 Wireless"))
    b.append(p("Truyền thông không dây đang trở nên phổ biến hơn, đặc biệt với các giá trị đọc "
               "không trọng yếu. Các chuẩn trong lĩnh vực này đang phát triển nhanh nhưng dự "
               "kiến sẽ ổn định trong tương lai gần."))

    b.append(h4("7.3 Mạng điều khiển", "7.3 Control Network"))
    b.append(p("Mạng bus điều khiển là xương sống của DCS và hỗ trợ trao đổi thông tin giữa các "
               "thành phần. Dữ liệu và thông tin trạng thái từ I/O được truyền tới và từ bộ "
               "điều khiển; tương tự, dữ liệu và trạng thái từ I/O cùng bộ điều khiển đi tới và "
               "từ HMI. Thứ tự ưu tiên truyền được áp dụng — dữ liệu và liên lạc liên quan đến "
               "điều khiển có ưu tiên cao nhất, thông tin quá trình và thay đổi cấu hình có ưu "
               "tiên thấp hơn. Thường thì bus được dự phòng và hỗ trợ truyền tốc độ cao. Với "
               "DCS thời kỳ đầu, mỗi nhà cung cấp có giao thức bus độc quyền riêng xác định "
               "địa chỉ nguồn và đích của dữ liệu, độ dài gói tin và tốc độ truyền. Ngày nay "
               "mạng Ethernet với giao thức nền TCP/IP và địa chỉ IP là lựa chọn phổ biến nhất. "
               "Mô hình International Organization for Standardization – Open System "
               "Interconnection (ISO-OSI) là chuẩn xác định cho việc triển khai mạng điều khiển "
               "tổng thể và được hầu hết nhà cung cấp tuân theo; mô hình gồm bảy tầng tham chiếu "
               "triển khai, từ tầng vật lý đến tầng ứng dụng."))

    b.append(h4("7.4 Mô-đun điều khiển", "7.4 Control Modules"))
    b.append(p("Các mô-đun điều khiển trong DCS điển hình được nối với thẻ I/O bằng bus tốc độ "
               "cao đưa dữ liệu thô tới mô-đun. Mỗi mô-đun chứa bộ vi xử lý thực hiện theo thời "
               "gian thực các tác vụ sau:"))
    b.append(ul([
        "Xử lý biến quá trình",
        "Điều khiển tần số thực thi quét",
        "Kiểm tra trạng thái biến quá trình",
        "Chuyển đổi đơn vị kỹ thuật của biến quá trình—có thể gồm chuyển đổi phần tử lưu "
        "lượng, bù lưu lượng khối, lấy căn bậc hai, tuyến tính hóa, lọc và/hoặc cộng dồn",
        "So sánh biến với giới hạn cảnh báo và phát cảnh báo khi vượt giới hạn",
        "Đặc tính hóa tín hiệu",
        "Tạo biến tính toán—kết hợp một hoặc nhiều biến bằng phép cộng, trừ, nhân, chia, "
        "tích phân, tích lũy, chọn cao/thấp và bù động như lead/lag và thời gian chết",
        "Truyền tín hiệu đầu vào “hỏng” xuyên qua các phép tính",
        "Thuật toán điều khiển",
        "Chuyển đổi chế độ—thủ công, tự động, từ xa, máy tính",
        "Khởi tạo thuật toán khi thực thi lần đầu sau khi đổi chế độ",
        "Thực thi vòng điều khiển ở tần số xác định—PID, tỉ lệ, override, cascade, feedforward",
        "Thực thi chức năng điều khiển nâng cao—Điều khiển dự đoán mô hình, Điều khiển logic "
        "mờ, Điều khiển thích ứng",
        "Bảo vệ chống tích tụ (windup)",
        "Giám sát hiệu năng vòng—chế độ, trạng thái I/O, độ biến thiên",
        "Xử lý đầu ra của biến được điều khiển",
        "Giới hạn đầu ra và áp dụng giới hạn tốc độ thay đổi",
        "Xử lý biến đầu vào rời rạc",
        "Phát hiện thay đổi trạng thái",
        "Flip-flop set/reset",
        "Tính toán logic qua hàm Boolean—and, or, not, nand, nor",
        "Logic so sánh—equal to, greater than, less than, not equal to",
        "Xử lý đầu ra rời rạc",
        "Thực thi đầu ra xung hoặc chốt (latching)",
        "Thực thi thủ công",
        "<b>Điều khiển tuần tự</b>" + ul([
            "▪<b>Thực thi từng bước</b>" + ul([
                "Thực thi thuật toán sau độ trễ đặt trước",
                "Thực thi thuật toán sau khi bộ đếm đạt giá trị đặt trước",
                "Thực thi thuật toán khi logic so sánh đúng",
                "Thực thi thuật toán khi logic Boolean đúng",
            ]),
            "Giữ bước nếu tồn tại điều kiện",
            "Khởi động lại bước nếu tồn tại điều kiện",
            "Bỏ qua một hoặc nhiều bước nếu tồn tại điều kiện",
            "Quay lại bước trước nếu tồn tại điều kiện",
        ]),
        "<b>Lịch sử/Xu hướng</b>" + ul([
            "Lưu giá trị và trạng thái tương tự và số để truy xuất và vẽ xu hướng sau này",
            "Lưu thông tin cảnh báo để truy xuất sau này",
            "Lưu thông tin do người vận hành nhập để truy xuất sau này",
        ]),
        "▪<b>Chẩn đoán</b>" + ul([
            "Thực thi chẩn đoán hiệu năng trên các chức năng nêu trên",
            "Thu thập thông tin chẩn đoán của thiết bị hiện trường",
            "Thực thi kiểm soát truy cập hệ thống",
        ]),
    ]))
    b.append(p("Bộ vi xử lý dùng cho thực thi thời gian thực có dung lượng xử lý và bộ nhớ "
               "hạn chế, dù các giới hạn này không ngừng được nâng cao nhờ sự phát triển liên "
               "tục của công nghiệp máy tính. Vì vậy số điểm I/O, số vòng điều khiển và số phép "
               "tính được xử lý trong một mô-đun đều có giới hạn. Nhiều mô-đun được dùng để đáp "
               "ứng toàn bộ yêu cầu của một quá trình. Mô-đun điều khiển thường được đặt trong "
               "môi trường có điều hòa nhiệt độ."))

    b.append(h4("7.4.1 Cơ sở dữ liệu", "7.4.1 Database"))
    b.append(p("Mỗi mô-đun chứa một cơ sở dữ liệu lưu thông tin hiện tại được quét và tính "
               "toán, cũng như thông tin cấu hình và chỉnh định."))

    b.append(h4("7.4.2 Cấu hình", "7.4.2 Configuration"))
    b.append(p("Cấu hình mô-đun điều khiển thường được thực hiện ngoại tuyến trên trạm làm việc "
               "kỹ thuật; cấu hình ban đầu và các cập nhật được tải xuống mô-đun điều khiển để "
               "thực thi. Có thể tải cập nhật cấu hình mà chỉ gián đoạn điều khiển quá trình "
               "trong chốc lát. Ngày nay việc này thường được thực hiện trong hệ thống dựa trên "
               "GUI với biểu tượng kéo thả, cửa sổ hộp thoại và biểu mẫu điền vào chỗ trống, "
               "không cần lập trình. Màn hình cấu hình điển hình được cho trong Hình 7-2, trong "
               "đó các hộp biểu thị khối I/O hoặc khối điều khiển PID, còn đường nối biểu thị "
               "việc truyền dữ liệu giữa các khối điều khiển."))
    b.append(fig(2, F.fig_f702()))
    b.append(p("Nhìn chung sẽ có các mẫu định nghĩa sẵn cho chức năng I/O và điều khiển chuẩn, "
               "kết hợp biểu tượng, kết nối và chức năng cảnh báo. Tìm kiếm và thay thế toàn cục "
               "được hỗ trợ. Trước khi tải xuống mô-đun điều khiển, cấu hình cập nhật được kiểm "
               "tra tính hợp lệ và mọi lỗi sẽ được xác định."))

    b.append(h4("7.4.3 Dự phòng", "7.4.3 Redundancy"))
    b.append(p("Với chức năng điều khiển trọng yếu, người ta thường dùng mô-đun điều khiển dự "
               "phòng. Các mô-đun này hỗ trợ chuyển đổi tự động từ bộ điều khiển chính sang bộ "
               "dự phòng khi phát hiện lỗi."))

    b.append(h4("7.4.4 Sao lưu", "7.4.4 Backup"))
    b.append(p("Thông tin cơ sở dữ liệu và cấu hình hiện tại thường được tạo mà không cần đưa "
               "mô-đun điều khiển ngoại tuyến và được lưu để sao lưu."))

    b.append(h4("7.4.5 Nâng cấp phiên bản trực tuyến", "7.4.5 Online Version Upgrade"))
    b.append(p("Phần cứng và phần mềm DCS tiếp tục phát triển, và người ta mong muốn cài đặt "
               "bản phát hành mới mà không đưa mô-đun điều khiển ngoại tuyến. Nếu có mô-đun dự "
               "phòng, có thể thực hiện bằng cách chạy trên mô-đun chính, chuyển phần cứng sang "
               "mô-đun phụ và/hoặc tải bản phát hành phần mềm mới, chuyển sang mô-đun phụ để "
               "điều khiển (sau khi khởi tạo phù hợp), rồi lặp lại cập nhật cho mô-đun chính."))

    b.append(h4("7.5 Giao diện người–máy (HMI)", "7.5 Human Machine Interface (HMI)"))
    b.append(h4("7.5.1 Trạm người vận hành", "7.5.1 Operator Station"))
    b.append(p("Thường có hai giao diện người dùng khác nhau cho DCS: một dành cho người vận "
               "hành chạy quá trình và một dành cho hỗ trợ hệ thống, dùng để cấu hình, chẩn "
               "đoán hệ thống và bảo trì. Trong ứng dụng nhỏ, hai giao diện này có thể cùng nằm "
               "trong một phần cứng trạm làm việc; với hệ thống trung bình trở lên chúng tách "
               "biệt về mặt vật lý. Phần này đề cập giao diện người vận hành, phần sau đề cập "
               "giao diện hệ thống. Một trạm người vận hành điển hình được cho trong Hình 7-3."))
    b.append(fig(3, F.fig_f703()))
    b.append(p("Số bàn điều khiển cần thiết do quy mô hệ thống và độ phức tạp của ứng dụng điều "
               "khiển quyết định. Các bàn điều khiển truy cập cơ sở dữ liệu mô-đun điều khiển "
               "qua bus điều khiển để hiển thị thông tin về trạng thái hiện tại và quá khứ của "
               "quá trình, đồng thời dùng để khởi tạo tác vụ điều khiển như thay đổi điểm đặt "
               "của vòng và đổi chế độ. Kiểm soát truy cập được các bàn điều khiển thực hiện "
               "thông qua đăng nhập cá nhân và phân quyền."))

    b.append(h4("7.5.2 Bàn phím", "7.5.2 Keyboard"))
    b.append(p("Bàn phím và chuột máy tính chuẩn là giao diện bàn điều khiển phổ biến nhất, đôi "
               "khi được bổ sung bằng bàn phím chuyên dụng với các tổ hợp phím thường dùng được "
               "lập trình sẵn vào từng phím."))

    b.append(h4("7.5.3 Màn hình chuẩn", "7.5.3 Standard Displays"))
    b.append(p("Bàn điều khiển dựa trên giao diện đồ họa người dùng (GUI) được trang bị các loại "
               "màn hình chuẩn thường dùng bởi người vận hành."))
    b.append(p("<b>Faceplate.</b> Màn hình faceplate hiển thị tham số động và trạng thái của một "
               "vòng điều khiển đơn, cho phép người vận hành đổi chế độ điều khiển và giá trị "
               "tham số đã chọn của vòng."))
    b.append(p("<b>Màn hình đồ họa tùy biến.</b> Các màn hình này trình bày biểu diễn đồ họa của "
               "nhà máy với dữ liệu thời gian thực được làm mới thường xuyên, chồng lên đồ họa "
               "tại vị trí tương ứng với vị trí gần đúng của chúng trong quá trình. Một màn hình "
               "chuẩn được cho trong Hình 7-4, với màn hình faceplate chồng lên."))
    b.append(fig(4, F.fig_f704()))
    b.append(p("Các màn hình có thể được nhóm và liên kết qua phân cấp và phân trang để xem kỹ "
               "dữ liệu của một khu vực cụ thể của nhà máy hoặc cái nhìn tổng thể toàn bộ hoạt "
               "động của nhà máy."))

    b.append(h4("7.5.4 Cảnh báo", "7.5.4 Alarms"))
    b.append(p("Cảnh báo phát sinh sẽ hiển thị rõ trên bàn điều khiển của người vận hành, ví dụ "
               "thẻ nhận dạng màu đỏ nhấp nháy và thường có tín hiệu âm thanh. Người vận hành "
               "xác nhận cảnh báo đang hoạt động và thực hiện hành động phù hợp. Cảnh báo được "
               "gắn dấu thời gian và lưu trong hệ thống lịch sử cảnh báo để truy xuất phân tích "
               "và xem lại. Các trạm người vận hành khác nhau có thể chịu trách nhiệm xác nhận "
               "những cảnh báo khác nhau. “Lũ” cảnh báo xảy ra khi nhà máy bị xáo trộn lớn; số "
               "lượng cảnh báo khi đó thực sự làm người vận hành phân tâm và tiêu thụ quá nhiều "
               "tài nguyên hệ thống. Ứng phó với những “lũ” này và cung cấp thông tin hữu ích "
               "cho người vận hành trong tình huống khẩn cấp thực sự là lĩnh vực đang được phát "
               "triển tích cực."))

    b.append(h4("7.5.5 Trình tự sự kiện", "7.5.5 Sequence of Events"))
    b.append(p("Các sự kiện khác như đăng nhập của người vận hành, thay đổi điểm đặt, đổi chế "
               "độ, thay đổi tham số hệ thống, thay đổi điểm trạng thái và thông báo lỗi thiết "
               "bị tự động cũng được ghi lại, gắn dấu thời gian và lưu trong hệ thống trình tự "
               "sự kiện — lại được truy xuất để phân tích và xem lại. Nếu ghi trình tự sự kiện "
               "được bố trí trên thiết bị quá trình cụ thể như máy nén, nó có thể được tích hợp "
               "với hệ thống này."))

    b.append(h4("7.5.6 Gói lịch sử/xu hướng", "7.5.6 Historian/Trend Package"))
    b.append(p("Gói thu thập dữ liệu lịch sử được dùng để hỗ trợ vẽ xu hướng, ghi nhật ký và lập "
               "báo cáo. Gói xu hướng hiển thị dữ liệu thời gian thực và lịch sử trên màn hình "
               "xu hướng. Các xu hướng được cấu hình sẵn thường được cung cấp cùng khả năng "
               "xu hướng do người dùng định nghĩa. Một màn hình xu hướng điển hình được cho "
               "trong Hình 7-5."))
    b.append(fig(5, F.fig_f705()))

    b.append(h4("7.6 HMI—Trạm làm việc hệ thống", "7.6 HMI—System Workstation"))
    b.append(p("Trạm làm việc hệ thống hỗ trợ các chức năng sau, đã được thảo luận ở phần trước:"))
    b.append(ul([
        "Cấu hình hệ thống và điều khiển",
        "Tạo, chỉnh sửa và sao lưu cơ sở dữ liệu",
        "Quản lý truy cập hệ thống",
        "Truy cập chẩn đoán",
        "Định nghĩa và gán nhóm khu vực/nhà máy/thiết bị",
    ]))
    b.append(p("Các chức năng khác gồm:"))
    b.append(p("<b>Xây dựng đồ họa.</b> Một tiện ích chuẩn được cung cấp để tạo và sửa đồ họa "
               "do người dùng định nghĩa. Tiện ích dùng các phần tử đồ họa cấu hình sẵn, gồm ký "
               "hiệu ISA điển hình và bảng điền của người dùng. Có thể thêm đồ họa mới và xóa "
               "đồ họa mà không làm gián đoạn chức năng điều khiển."))
    b.append(p("<b>Mô phỏng/Giả lập.</b> Nên kiểm tra và gỡ lỗi thay đổi cấu hình cùng đồ họa "
               "trước khi tải xuống mô-đun điều khiển. Khả năng mô phỏng/giả lập cho phép thực "
               "hiện việc này trên trạm làm việc hệ thống với cấu hình nhà máy thực tế hiện "
               "hành."))
    b.append(p("<b>Dấu vết kiểm toán/Kiểm soát thay đổi.</b> Thường yêu cầu có dấu vết kiểm toán "
               "hoặc bản ghi các thay đổi cấu hình và tham số trong hệ thống, kèm tài liệu về "
               "cá nhân đã cho phép các thay đổi đó."))

    b.append(h4("7.7 Máy chủ ứng dụng", "7.7 Application Servers"))
    b.append(p("Máy chủ ứng dụng được dùng để lưu trữ các ứng dụng phần mềm bổ sung đòi hỏi nhiều "
               "tính toán, phức tạp hoặc hướng theo giao dịch, như thực thi và quản lý mẻ, quản "
               "lý sản xuất, huấn luyện người vận hành, tối ưu quá trình/năng lượng trực tuyến "
               "v.v."))

    b.append(h4("7.7.1 Khả năng truy cập từ xa", "7.7.1 Remote Accessibility"))
    b.append(p("Người dùng cần truy cập thông tin từ DCS từ xa. Máy chủ ứng dụng có thể đóng vai "
               "trò máy chủ đầu cuối từ xa an toàn, cung cấp truy cập cho nhiều người dùng đồng "
               "thời và kiểm soát đặc quyền cùng khu vực được truy cập."))

    b.append(h4("7.7.2 Kết nối", "7.7.2 Connectivity"))
    b.append(p("Máy chủ ứng dụng cũng dùng để lưu trữ phần mềm truyền thông cho trao đổi dữ liệu "
               "bên ngoài. Có một số chuẩn thường dùng cho việc trao đổi này."))
    b.append(p("<b>OPC.</b> Chuẩn Object Linking and Execution (OLE) ban đầu do Microsoft phát "
               "triển để tạo điều kiện tương tác giữa các ứng dụng. Chuẩn được mở rộng thành OLE "
               "for Process Control (OPC), chuẩn chuyên biệt đáp ứng yêu cầu truyền dữ liệu của "
               "máy khách và máy chủ ứng dụng thời gian thực. OPC được ủng hộ rộng rãi trong "
               "ngành tự động hóa và cho phép liên lạc giữa các chương trình phần mềm từ nhiều "
               "nguồn khác nhau."))
    b.append(p("<b>XML/SOAP/Web Services.</b> Cung cấp một giao diện người dùng duy nhất dựa trên "
               "Web cho nhiều ứng dụng là mục tiêu của nhiều phần mềm. eXtensible Markup "
               "Language (XML) là giao thức thông điệp/tài liệu chuẩn cho phép liên lạc giữa các "
               "ứng dụng và giao diện người dùng. Simple Object Access Protocol (SOAP) dùng XML "
               "và Remote Procedure Calls (RPC) để các chương trình viết bằng ngôn ngữ lập trình "
               "khác nhau liên lạc với nhau. Web services dùng SOAP và XML-RPC để cung cấp giao "
               "diện người dùng cho nhiều ứng dụng và cho phép truy cập Web vào thông tin. Khung "
               "này được dùng trong Microsoft's .NET software architecture."))

    b.append(h4("7.8 Các hệ thống điều khiển khác", "7.8 Other Control Systems"))
    b.append(h4("7.8.1 Hệ thống dừng khẩn cấp (ESD)",
                "7.8.1 Emergency Shutdown Systems (ESD)"))
    b.append(p("Hệ thống dừng khẩn cấp là hệ thống điều khiển chuyên dụng lắp trong nhà máy với "
               "mục tiêu tự động dừng nhà máy và đưa nó về trạng thái an toàn khi có sự cố lớn. "
               "Thường chúng có van và máy phát riêng, khác với thiết bị dùng cho điều khiển "
               "bình thường. Thay cho mô-đun điều khiển là bộ giải logic được lập trình để phát "
               "hiện các điều kiện không an toàn xác định. Nếu những điều kiện đó xảy ra, ESD "
               "được kích hoạt để dừng thiết bị liên quan hoặc toàn bộ nhà máy."))

    b.append(h4("7.8.2 Bộ điều khiển logic lập trình được",
                "7.8.2 Programmable Logic Controllers"))
    b.append(p("So sánh PLC với DCS, PLC thường có chi phí ban đầu thấp hơn trên mỗi điểm I/O "
               "nhưng nhìn chung chức năng và dự phòng ít hơn. PLC là lựa chọn phổ biến cho hệ "
               "thống chủ yếu dùng I/O rời rạc với logic tương đối cố định, cũng như cho điều "
               "khiển máy và điều khiển chuyển động cần quét tốc độ rất cao. DCS thường được chọn "
               "cho ứng dụng liên tục, bán liên tục và mẻ quá trình, cùng ứng dụng có số lượng "
               "I/O tương lớn. Các khác biệt khác gồm: PLC có cơ sở dữ liệu riêng cho I/O, cho "
               "điều khiển và cho giao diện người–máy (HMI), trong khi DCS dùng một cơ sở dữ liệu "
               "chung cho tất cả chức năng đó. Cấu hình PLC chủ yếu dùng logic ladder, còn DCS "
               "có chỉnh sửa cấu hình tự động điền vào chỗ trống và hỗ trợ ngôn ngữ cấp cao. "
               "Nhiều PLC yêu cầu đưa hệ thống ngoại tuyến để sửa logic điều khiển, trong khi "
               "hầu hết DCS có thể cập nhật trực tuyến. Hỗ trợ các ứng dụng tự động hóa nâng cao "
               "như mẻ và điều khiển tiên tiến thường lớn hơn ở DCS so với PLC."))

    b.append(h4("7.8.3 Hệ thống HMI-SCADA", "7.8.3 HMI-SCADA Systems"))
    b.append(p("Sự phát triển của máy tính cá nhân (PC) giá rẻ dẫn tới các hệ thống chi phí thấp "
               "dựa trên PC có thể dùng để giám sát tình trạng thiết bị, tập trung dữ liệu — có "
               "thể từ các khu vực khác nhau về mặt địa lý — và hiển thị cho người vận hành cùng "
               "nhà quản lý. Các hệ thống này thường được gọi là hệ thống HMI-SCADA, trong đó "
               "SCADA là viết tắt của supervisory control and data acquisition. Thông thường "
               "chức năng điều khiển trong các hệ thống này bị hạn chế."))

    b.append(h4("7.9 Sự phát triển trong tương lai của DCS", "7.9 Future DCS Evolution"))
    b.append(p("Chức năng mới không ngừng được bổ sung cho DCS cùng với sự phát triển liên tục "
               "của năng lực tính toán và truyền thông. Có một số xu hướng rõ rệt. Một là các "
               "phòng điều khiển trung tâm được đặt vật lý xa nhà máy thực tế, có khi cách hàng "
               "trăm dặm, và chịu trách nhiệm nhiều nhà máy cùng lúc. Điều này làm tăng nhu cầu "
               "thông tin chẩn đoán về cả thiết bị đo lường lẫn thiết bị quá trình khác, nhằm "
               "chẩn đoán và dự báo tốt hơn sự cố quá trình để hành động khắc phục trước khi "
               "chúng xảy ra. Xu hướng liên quan thứ hai là yêu cầu ngày càng lớn về tích hợp "
               "“sensor to boardroom”, đặt ra nhu cầu băng thông truyền thông tăng liên tục. "
               "Quyết định doanh nghiệp thời gian thực tốt phụ thuộc vào thông tin thời gian "
               "thực tốt về trạng thái nhà máy. Tích hợp an toàn thiết bị hiện trường và thiết "
               "đầu cuối không dây vào hệ thống điều khiển là lĩnh vực đang được phát triển "
               "tích cực."))

    b.append(h4("Tài liệu tham khảo", "References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Douglas C. “Doug” White</b> là Phó Chủ tịch Dịch vụ APC, thuộc Bộ phận Hệ "
               "thống và Giải pháp Quá trình của Emerson Process Management. Trước đây, ông giữ "
               "các vị trí quản lý cấp cao và kỹ thuật tại MDC Technology, Profitpoint Solutions, "
               "Aspen Technology và Setpoint. Ở các vị trí này, ông chịu trách nhiệm phát triển "
               "và triển khai các hệ thống tự động hóa và tối ưu hóa tiên tiến hiện đại nhất "
               "trong các nhà máy quá trình trên khắp thế giới và đã công bố hơn 50 bài báo kỹ "
               "thuật về các chủ đề này. Ông bắt đầu sự nghiệp tại Caltex Petroleum Corporation "
               "với các vị trí tại nhà máy lọc dầu ở Úc và các nhóm kỹ thuật trung tâm. Ông có "
               "bằng BChE từ Đại học Florida, bằng MS từ Viện Công nghệ California, và bằng MA "
               "cùng PhD từ Đại học Princeton, tất cả đều thuộc kỹ thuật hóa học."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("7 — " + TITLE_EN, "7 — " + TITLE_EN)]
    b.append(h3("Topic 7 — Control Equipment", "Topic 7 — Control Equipment"))
    b.append(p("<i>By Douglas C. White.</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Input/Output (I/O)", "Pneumatic Component Interface – 3-15 psi",
        "Standard Electronic Analog I/O – 4-20 mA", "Discrete I/O",
        "Serial Communication", "HART", "Digital Buses", "Specialized I/O",
        "Wireless", "Control Network", "Control Modules", "Database",
        "Configuration", "Redundancy", "Backup", "Online Version Upgrade",
        "Human Machine Interface (HMI)", "Keyboard", "Standard Displays",
        "Alarms", "Sequence of Events", "Historian/Trend Package",
        "HMI – System Workstation", "Application Servers", "Remote Accessibility",
        "Connectivity", "Other Control Systems", "Emergency Shutdown Systems (ESD)",
        "Programmable Logic Controllers", "HMI-SCADA Systems", "Future DCS Evolution",
    ]))

    b.append(h4("7.1 Introduction and Overview", "7.1 Introduction and Overview"))
    b.append(p("Sensors, actuators, and control algorithms were discussed in previous sections. "
               "Integrating the hardware and software of these three elements to produce a control "
               "loop is the subject of this section. The earliest process plants were characterized "
               "by numerous local measurement indicators and many local control valves. Operators "
               "walked around the plant and made manual adjustments based on their experience and "
               "readings on the indicators, perhaps carrying a clipboard to record a few key "
               "measurement values and some overall coordinating instructions. The operator was "
               "the controller, as well as the connection between the sensor and the actuator."))
    b.append(p("The earliest direct integration between sensors and controllers is generally "
               "believed to be the governor on a steam engine, developed by James Watt in the "
               "1780s, which regulated steam pressure via mechanical action. In the 1870s William "
               "Fisher developed a regulator that adjusted steam flow to a pump based on its "
               "outlet pressure. Around 1900, pneumatic controllers appeared that combined a "
               "pneumatic sensor detecting flow, level, or pressure, calculated a required change "
               "in output, and sent a pneumatic signal to a diaphragm valve. These controllers "
               "were mounted locally and the operator would again walk through the plant to make "
               "individual adjustments. Pneumatic transmitters appeared in the 1930s, permitting "
               "remote display of variable response and remote adjustment of controller setpoints. "
               "This led to the first centralized control rooms where coordinated control action "
               "on many controllers could be made in one location. Large circular charts displayed "
               "responses, and control-room walls were filled with these charts."))
    b.append(p("Electronic single-loop analog controllers appeared in the 1940s and 1950s and were "
               "eventually adopted in place of pneumatic controllers because of improved control "
               "response, increased accuracy, reduced size, and reduced maintenance costs. From "
               "the late 1950s through the 1960s there were several installations using "
               "centralized computer systems to execute all plant control algorithms directly; "
               "these were called direct digital control (DDC), but cost and reliability issues "
               "limited widespread adoption. During the 1970s, distributed control systems (DCSs), "
               "based on commercial microprocessors, were introduced and widely adopted. They "
               "converted all data to digital form, executed multiple controllers in a single "
               "electronic component, used cathode ray tubes (CRTs) for the operator interface and "
               "keyboards for control, and connected all components with a single digital data "
               "network. The “distributed” in DCS implies that various control software tasks are "
               "performed in different physical devices under an overall coordinating and "
               "scheduling software program. Development in the 1990s of lower-cost personal "
               "computers (PCs) with their associated servers, standard operating systems such as "
               "Microsoft Windows, external communication standards, and standard digital bus "
               "protocols permitted a new generation of DCSs."))
    b.append(p("The elements of a modern DCS are shown in Figure 7-1. Major components of a "
               "typical system include input/output connectivity and processing, control modules, "
               "operator stations, system workstations, application servers, and a process control "
               "bus. Each is discussed further in the following sections."))
    b.append(fig(1, F.fig_f701()))

    b.append(h4("7.2 Input/Output (I/O)", "7.2 Input/Output (I/O)"))
    b.append(p("The first step in control is to convert the sensed measurement into a reading that "
               "can be evaluated by the control algorithms. It has been common in the past to "
               "bring all plant I/O to marshalling panels in a control building, from which "
               "connections are made to the controllers; this facilitates maintaining and "
               "upgrading equipment. Many types of equipment must be connected to a modern DCS, "
               "with different specific electronic and physical requirements for each interface. "
               "Each I/O type discussed below requires its own specialized I/O interface card "
               "that converts the signal to the digital value used in the DCS."))

    b.append(h4("7.2.1 Pneumatic Component Interface – 3-15 psi",
                "7.2.1 Pneumatic Component Interface – 3-15 psi"))
    b.append(p("With the development of pneumatic controllers and transmitters, it became apparent "
               "that a standard input and output range was required so equipment from multiple "
               "manufacturers could be used in the same plant. The 3-15 pounds per square inch "
               "(psi) range was adopted, with 3 psi representing 0% of span and 15 psi "
               "representing 100%. Many pneumatic controllers are still operating; interfacing "
               "them to a modern DCS typically requires a pressure/current (P/I) converter on the "
               "input and an I/P converter on the output from the I/O card to the controller, with "
               "the actual interface card of a standard electronic analog type."))

    b.append(h4("7.2.2 Standard Electronic Analog I/O – 4-20 mA",
                "7.2.2 Standard Electronic Analog I/O – 4-20 mA"))
    b.append(p("When electronic instrumentation was first introduced there were also many "
               "different standards for the electronic I/O signals. Eventually the 4-20 "
               "milliampere (mA) analog direct current (DC) signal was adopted as standard and is "
               "still the most widely used input/output format. Each signal used for control has "
               "its own wire, which is brought back to the marshalling panel and then connected to "
               "the controller. The most common analog I/O cards used are 16-bit converters, "
               "meaning the maximum resolution is about 0.1%, i.e., 4 significant digits."))

    b.append(h4("7.2.3 Discrete I/O", "7.2.3 Discrete I/O"))
    b.append(p("There are a number of devices, such as limit switches and motors, whose state is "
               "binary, i.e., off or on. These require separate I/O processing from the analog I/O "
               "and, most commonly, separate I/O cards."))

    b.append(h4("7.2.4 Serial Communication", "7.2.4 Serial Communication"))
    b.append(p("For relatively complicated equipment such as gas chromatographs, vibration "
               "monitors, turbine controls, and PLCs, it is desirable to communicate more than "
               "just an analog value and/or a digital signal. Serial communication protocols and "
               "interface electronics were developed to support this communication. Modbus is one "
               "of the most common protocols. I/O registers within the device support predefined "
               "read/write commands, and recent implementations support block data transfer as "
               "well as single value transmission."))

    b.append(h4("7.2.5 HART", "7.2.5 HART"))
    b.append(p("With continuing computer miniaturization it became possible to add enhanced "
               "calculation capability to field devices (“smart” instrumentation). This created a "
               "need for a communication protocol that could support transmitting more "
               "information without adding more wires. The Highway Addressable Remote Transducer "
               "(HART) protocol was developed initially by Rosemount in the 1980s and turned over "
               "to an independent body, the HART Communication Foundation, in 1993. HART retains "
               "the 4-20 mA signal for measurement and transmits other diagnostic information on "
               "the same physical line via a digital protocol. A specialized HART I/O card is "
               "required to read both the analog signal and diagnostic information from the same "
               "wire."))

    b.append(h4("7.2.6 Digital Buses", "7.2.6 Digital Buses"))
    b.append(p("Since modern DCSs are digital and new field instrumentation supports digital "
               "communication, there was a natural demand for a fully digital bus to connect them. "
               "Such a protocol reduces wiring requirements, since several devices can be "
               "connected to each bus segment and individual wires for each signal are "
               "unnecessary. It is common to connect the bus wiring directly to the controller, "
               "bypassing the marshalling panel and further reducing installation costs. Several "
               "digital buses are in use; some of the more popular ones are described below."))
    b.append(p("<b>Fieldbus.</b> FOUNDATION fieldbus is a digital communication protocol "
               "supporting interconnection between sensors, actuators, and controllers. It "
               "provides power to the field devices, supports distribution of computational "
               "functions, and acts as a local network. For example, with FOUNDATION fieldbus it "
               "is possible to digitally connect a smart transmitter and a smart valve and execute "
               "the PID controller algorithm connecting them locally in the valve electronics, "
               "with the increased reliability that results from such an architecture. The "
               "FOUNDATION fieldbus standard is administered by an independent body, the Fieldbus "
               "Foundation."))
    b.append(p("<b>Profibus.</b> Profibus, or PROcess FieldBUS, was originally a German standard "
               "and is now a European standard. There are several variations. Profibus DP or "
               "Decentralized Peripherals is focused on factory automation, while Profibus PA "
               "targets the process industries. It is administered by the Profibus International "
               "organization."))
    b.append(p("<b>AS-i.</b> AS-i, or Actuator Sensor interface, provides a low-cost digital "
               "network that transmits information that can be encoded in a few digital bits. It "
               "is popular for discrete devices supporting on/off indicators such as motor "
               "starters, level switches, on/off valves, and solenoids."))
    b.append(p("<b>DeviceNet.</b> DeviceNet is a digital communication protocol that can support "
               "bi-directional messages up to eight bytes. It is commonly used for variable speed "
               "drives, solenoid valve manifolds, discrete valve controls, and some motor "
               "starters."))
    b.append(p("<b>Ethernet.</b> Some field devices, such as sophisticated on-line analyzers, now "
               "support direct Ethernet connectivity using standard TCP/IP protocols."))

    b.append(h4("7.2.7 Specialized I/O", "7.2.7 Specialized I/O"))
    b.append(p("There are many specialized measurements with equally special interface "
               "requirements."))
    b.append(p("<b>Thermocouples.</b> Thermocouples may be cold junction compensated or "
               "uncompensated. Each of these input formats requires different calculations to "
               "convert the signal to a reading. Multiplexers are often used for multiple "
               "thermocouple readings to reduce I/O wiring."))
    b.append(p("<b>Pulse Counts.</b> For turbine meters and some other devices it is necessary to "
               "accumulate the number of pulses transmitted since a predefined start time."))

    b.append(h4("7.2.8 Wireless", "7.2.8 Wireless"))
    b.append(p("Wireless communication is becoming more popular, particularly for non-critical "
               "readings. Standards in this area are rapidly evolving but should stabilize in "
               "the near future."))

    b.append(h4("7.3 Control Network", "7.3 Control Network"))
    b.append(p("The control bus network is the backbone of the DCS and supports communication "
               "among the various components. Data and status information from the I/O components "
               "is transferred to and from the controller. Similarly, data and status information "
               "from the I/O and controllers goes to and from the HMI. Transit priorities are "
               "enforced — data and communication concerning control is the highest priority, "
               "with process information and configuration changes of lower priority. Typically "
               "the bus is redundant and supports high speed transfer. With early DCSs each vendor "
               "had their own proprietary bus protocol defining data source and destination "
               "addressing, data packet length, and the speed of data transmission. Today, "
               "Ethernet networks with the TCP/IP base protocol and IP addressing have become the "
               "most common choice. The International Organization for Standardization – Open "
               "System Interconnection (ISO-OSI) model is the defining standard for the overall "
               "control networks implementation and is followed by most vendors. It consists of "
               "seven layers of implementation references from the physical layer through the "
               "application layer."))

    b.append(h4("7.4 Control Modules", "7.4 Control Modules"))
    b.append(p("The control modules in a typical DCS are connected to the I/O cards by a high "
               "speed bus that brings the raw data to the module. The module contains a "
               "microprocessor that executes, in real time, the following actions:"))
    b.append(ul([
        "Process variable processing",
        "Scan execution frequency control",
        "Process variable status checking",
        "Process variable engineering units conversion—this may involve flow element "
        "conversion, mass flow compensation, square root extraction, linearization, filtering, "
        "and/or totalization",
        "Comparison of variable against alarm limits, and alarming if outside limits",
        "Signal characterization",
        "Calculated variable generation—combining one or more variables via addition, "
        "subtraction, multiplication, division, integration, accumulation, high/low select and "
        "dynamic compensation, such as lead/lag and dead time",
        "“Bad” input propagation through the calculations",
        "Control algorithms",
        "Mode change—manual, auto, remote, computer",
        "Algorithm initialization on first execution of new mode",
        "Control loop execution at defined frequency—PID, ratio, override, cascade, feedforward",
        "Advanced control function execution—Model Predictive Control, Fuzzy Logic Control, "
        "Adaptive Control",
        "Windup protection",
        "Loop performance monitoring—mode, I/O condition, variability",
        "Controlled variable output processing",
        "Output clamping and rate of change limit implementation",
        "Discrete input variable processing",
        "Change of state detection",
        "Set/reset flip flops",
        "Logic calculations via Boolean functions—and, or, not, nand, nor",
        "Comparison logic—equal to, greater than, less than, not equal to",
        "Discrete output processing",
        "Execute pulse or latching outputs",
        "Manual execution",
        "<b>Sequential control</b>" + ul([
            "▪<b>Execute step</b>" + ul([
                "Execute algorithm after preset delay",
                "Execute algorithm after counter reaches preset value",
                "Execute algorithm when comparison logic is true",
                "Execute algorithm when Boolean logic is true",
            ]),
            "Hold step if condition exists",
            "Restart step if condition exists",
            "Skip one or more steps if condition exists",
            "Recycle to previous step if condition exists",
        ]),
        "<b>Historian/Trending</b>" + ul([
            "Store analog and digital values and status for later retrieval and trending",
            "Store alarm information for later retrieval",
            "Store operator entered information for later retrieval",
        ]),
        "▪<b>Diagnostics</b>" + ul([
            "Execution of performance diagnostics on the functions above",
            "Field instrument diagnostic information capture",
            "System access control enforcement",
        ]),
    ]))
    b.append(p("The microprocessors used for real time execution have limited processor capacity "
               "and memory, though these limits are continually being raised with ongoing "
               "developments in the computer industry. As a result, the number of I/O points, the "
               "number of control loops, and the number of calculations processed in a single "
               "module are limited. Multiple modules are used to handle the complete requirements "
               "for a process. Control modules are usually located in a climate controlled "
               "environment."))

    b.append(h4("7.4.1 Database", "7.4.1 Database"))
    b.append(p("Each module contains a database that stores the current information scanned and "
               "calculated as well as configuration and tuning information."))

    b.append(h4("7.4.2 Configuration", "7.4.2 Configuration"))
    b.append(p("Configuration of the control module is normally performed off-line in the "
               "engineering workstation, with initial configuration and updates downloaded to the "
               "control module for execution. Configuration updates can be downloaded with only "
               "momentary interruption of process control. Today this configuration is usually "
               "done in a GUI based system with drop-and-drag icons, dialog windows and "
               "fill-in-the-blank forms, with no programming required. A typical screen for "
               "configuration is shown in Figure 7-2, where the boxes represent I/O or PID control "
               "blocks and the lines represent data transfer between control blocks."))
    b.append(fig(2, F.fig_f702()))
    b.append(p("Generally there will be predefined templates for standard I/O and control "
               "functions, which combine icons, connections, and alarming functions. Global "
               "search and replace is supported. Prior to downloading to the control modules, the "
               "updated configuration is checked for validity and any errors identified."))

    b.append(h4("7.4.3 Redundancy", "7.4.3 Redundancy"))
    b.append(p("For critical control functions, redundant control modules are often used. These "
               "support automatic switching from the primary to the backup controller upon "
               "detection of a failure."))

    b.append(h4("7.4.4 Backup", "7.4.4 Backup"))
    b.append(p("Current database and configuration information is normally generated without "
               "taking a control module offline and stored for backup purposes."))

    b.append(h4("7.4.5 Online Version Upgrade", "7.4.5 Online Version Upgrade"))
    b.append(p("Hardware and software for DCSs continue to evolve, and it is desirable to be able "
               "to install new releases without taking the control module offline. If redundant "
               "modules are available, this can be done by running on the primary module, "
               "switching the hardware for the secondary module, and/or downloading the new "
               "release of software, switching to the secondary module for control (after "
               "appropriate initialization), and repeating the update for the primary module."))

    b.append(h4("7.5 Human Machine Interface (HMI)", "7.5 Human Machine Interface (HMI)"))
    b.append(h4("7.5.1 Operator Station", "7.5.1 Operator Station"))
    b.append(p("There are usually two different user interfaces for the DCS — one for the "
               "operator running the process and a second one for system support used for "
               "configuration, system diagnostics, and maintenance. In a small application these "
               "two interfaces may be physically resident in the same workstation hardware. For "
               "systems of moderate or larger size, they will be physically separate. The "
               "operator interface is covered in this section and the system interface in the "
               "next section. A typical operator station is shown in Figure 7-3."))
    b.append(fig(3, F.fig_f703()))
    b.append(p("The number of consoles required is set by the size of the system and the "
               "complexity of the control application. The consoles access the control module "
               "database via the control bus to display information about the current and past "
               "state of the process and are used to initiate control actions such as setpoint "
               "changes to loops and mode changes. Access security is enforced by the consoles "
               "through individual login and privilege assignment."))

    b.append(h4("7.5.2 Keyboard", "7.5.2 Keyboard"))
    b.append(p("Standard computer keyboards and mice are the most common operator console "
               "interface, supplemented occasionally with dedicated key pads that include common "
               "sets of keystrokes preprogrammed into individual keys."))

    b.append(h4("7.5.3 Standard Displays", "7.5.3 Standard Displays"))
    b.append(p("The Graphical User Interface (GUI) consoles are equipped with standard display "
               "types commonly used by the operator."))
    b.append(p("<b>Faceplates.</b> Faceplate displays show dynamic and status parameters about a "
               "single control loop and permit an operator to change control mode and selected "
               "parameter values for the loop."))
    b.append(p("<b>Custom Graphic Displays.</b> These displays present graphic representations of "
               "the plant with real time data displays, regularly refreshed, superimposed on the "
               "graphics at a point in the display corresponding to their approximate location in "
               "the process. A standard display is shown in Figure 7-4, with a faceplate display "
               "superimposed."))
    b.append(fig(4, F.fig_f704()))
    b.append(p("Displays can be grouped and linked via hierarchies and paging to permit closer "
               "examination of the data from a specific section of a plant or an overview of the "
               "whole plant operation."))

    b.append(h4("7.5.4 Alarms", "7.5.4 Alarms"))
    b.append(p("Alarms generated will cause a visible display on the operator console such as a "
               "blinking red tag identifier and often an audible indication. Operators acknowledge "
               "active alarms and take appropriate action. Alarms are time stamped and stored in "
               "an alarm history system retrievable for analysis and review. Different operator "
               "stations may have responsibility for acknowledgement of different alarms. Alarm "
               "“floods” occur when a plant has a major upset, and the number of alarms can "
               "actually distract the operator and consume excessive system resources. Responding "
               "to these “floods” and providing useful information to the operator in real "
               "emergency situations is an area of active system development."))

    b.append(h4("7.5.5 Sequence of Events", "7.5.5 Sequence of Events"))
    b.append(p("Other events such as operator logins, setpoint changes, mode changes, system "
               "parameter changes, status point changes, and automation equipment error messages "
               "are captured, time stamped, and stored in a sequence of events system — again "
               "retrievable for analysis and review. If sequence of events recording is included "
               "on specific process equipment, such as a compressor, it may be integrated with "
               "this system."))

    b.append(h4("7.5.6 Historian/Trend Package", "7.5.6 Historian/Trend Package"))
    b.append(p("A historical data collection package is used to support trending, logging, and "
               "reporting. The trend package shows real time and historical data on the trend "
               "display. Preconfigured trends are normally provided along with the capabilities "
               "for user defined trends. A typical trend display is shown in Figure 7-5."))
    b.append(fig(5, F.fig_f705()))

    b.append(h4("7.6 HMI—System Workstation", "7.6 HMI—System Workstation"))
    b.append(p("The system workstation supports the following functionality, which has been "
               "discussed previously:"))
    b.append(ul([
        "System and control configuration",
        "Database generation, edit and backup",
        "System access management",
        "Diagnostics access",
        "Area/plant/equipment group definition and assignment",
    ]))
    b.append(p("Other functionality includes:"))
    b.append(p("<b>Graphic Building.</b> A standard utility is provided to generate and modify "
               "user defined graphics. This uses preconfigured graphic elements, including "
               "typical ISA symbols and user fill-in tables. New graphics can be added and "
               "graphics deleted without interrupting control functionality."))
    b.append(p("<b>Simulation/Emulation.</b> It is desirable to test and debug configuration "
               "changes and graphics prior to downloading to the control module. "
               "Simulation/emulation capabilities permit this to be performed in the system "
               "workstation using the current actual plant configuration."))
    b.append(p("<b>Audit Trail/Change Control.</b> It is common to require an audit trail or "
               "record of configuration and parameter changes in the system, along with "
               "documentation of the individual authorizing the changes."))

    b.append(h4("7.7 Application Servers", "7.7 Application Servers"))
    b.append(p("Application servers are used to host additional software applications that are "
               "computationally intensive, complicated, or transaction-oriented, such as batch "
               "execution and management, production management, operator training, online "
               "process/energy optimization, etc."))

    b.append(h4("7.7.1 Remote Accessibility", "7.7.1 Remote Accessibility"))
    b.append(p("It is desirable for users to be able to access information from the DCS remotely. "
               "Application servers can act as a secure remote terminal server, providing access "
               "for multiple users simultaneously and controlling privileges and area access."))

    b.append(h4("7.7.2 Connectivity", "7.7.2 Connectivity"))
    b.append(p("The application server is also used to host communication software for external "
               "data transfer. There are several standards that are commonly used for this "
               "transfer."))
    b.append(p("<b>OPC.</b> The Object Linking and Execution (OLE) standard was initially "
               "developed by Microsoft to facilitate application interoperability. The standard "
               "was extended to become OLE for Process Control (OPC), which is a specialized "
               "standard for the data transfer demands of real time application client and "
               "servers. It is widely supported in the automation industry and permits "
               "communication among software programs from many different sources."))
    b.append(p("<b>XML/SOAP/Web Services.</b> Providing a single Web-based user interface to "
               "multiple applications is the goal of many software applications. The eXtensible "
               "Markup Language (XML) is a standard message/document protocol to permit "
               "communication between applications and the user interface. The Simple Object "
               "Access Protocol (SOAP) uses XML and Remote Procedure Calls (RPC) to permit "
               "programs in different programming languages to communicate. Web services use "
               "SOAP and XML-RPC to provide the user interface to multiple applications and "
               "permit web access to the information. This framework is used in Microsoft's .NET "
               "software architecture."))

    b.append(h4("7.8 Other Control Systems", "7.8 Other Control Systems"))
    b.append(h4("7.8.1 Emergency Shutdown Systems (ESD)",
                "7.8.1 Emergency Shutdown Systems (ESD)"))
    b.append(p("Emergency shutdown systems are specialized control systems installed in plants "
               "with the objective to automatically shutdown a plant and bring it to a safe state "
               "in the event of a major emergency. Typically they will have separate valves and "
               "transmitters to those used for normal control. In place of a control module is a "
               "logic solver that is programmed to detect specified unsafe conditions. If these "
               "conditions occur, the ESD is activated to shutdown the equipment in question or "
               "an entire plant."))

    b.append(h4("7.8.2 Programmable Logic Controllers",
                "7.8.2 Programmable Logic Controllers"))
    b.append(p("Comparing PLCs with DCSs, PLCs typically cost less initially per I/O point but "
               "have, in general, less functionality and less redundancy. PLCs are the common "
               "choice for systems that are predominately discrete I/O with relatively fixed "
               "logic, and also for machine control and motion control where very high speed "
               "scanning is required. DCSs are most often chosen for continuous, semi-continuous "
               "and process batch applications, and applications where the analog I/O count is "
               "high. Other differences include separate databases for the I/O, the control, and "
               "the human-machine interface (HMI) for PLCs, while DCSs have a common database for "
               "all of these functions. Configuration of PLCs is predominately done with ladder "
               "logic, while DCSs have automated fill-in-the-blanks configuration editing and "
               "high-level language support. Many PLCs require the system be taken offline for "
               "control logic modifications while most DCSs can be updated online. Advanced "
               "automation applications' support, like batch and advanced control, is typically "
               "greater in a DCS, as compared with a PLC."))

    b.append(h4("7.8.3 HMI-SCADA Systems", "7.8.3 HMI-SCADA Systems"))
    b.append(p("The development of cheaper personal computers (PCs) led to development of "
               "lower-cost systems, based on these PCs, that could be used to monitor equipment "
               "conditions; concentrate data, perhaps from geographically distinct areas and "
               "display it to operators and managers. These systems are often called HMI-SCADA "
               "systems, where SCADA stands for supervisory control and data acquisition. "
               "Typically control functionality is limited in these systems."))

    b.append(h4("7.9 Future DCS Evolution", "7.9 Future DCS Evolution"))
    b.append(p("New functionality is continually added to DCSs with the ongoing evolution of "
               "computation and communication capabilities. Several trends are evident. One is "
               "that central control rooms are being installed physically remote from the actual "
               "plant, in some cases hundreds of miles distant, with responsibility for many "
               "plants simultaneously. This increases the demand for diagnostic information on "
               "both the instrumentation and other process equipment to better diagnose and "
               "predict process problems so that corrective action can be taken before they "
               "occur. A second related trend is the increased requirement for “sensor to "
               "boardroom” integration that imposes ever increasing communication bandwidth "
               "demands. Good, real-time corporate decisions depend on good, real-time "
               "information about the state of the plant. Secure integration of wireless field "
               "devices and terminals into the control system is an active area of current "
               "development."))

    b.append(h4("References", "References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Douglas C. “Doug” White</b> is Vice President, APC Services, for the Process "
               "Systems and Solutions Division of Emerson Process Management. Previously, he held "
               "senior management and technical positions with MDC Technology, Profitpoint "
               "Solutions, Aspen Technology, and Setpoint. In these positions, he has been "
               "responsible for developing and implementing state-of-the-art advanced automation "
               "and optimization systems in process plants around the world and has published "
               "more than 50 technical papers on these subjects. He started his career with "
               "Caltex Petroleum Corporation with positions at their Australian refinery and "
               "central engineering groups. He has a BChE from the University of Florida, an MS "
               "from California Institute of Technology, and an MA and PhD from Princeton "
               "University, all in chemical engineering."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
