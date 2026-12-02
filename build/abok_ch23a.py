# -*- coding: utf-8 -*-
"""ABOK Unit 23 — Topic 23, Digital Communications.

Prose writer A: sections 23.1 through 23.3.4 in Vietnamese and English.
Figure 23-1 is inserted in 23.2.1, where the communications stack and its
layers are first discussed. Tables 23-1 and 23-2 come from abok_tbl231.
The integration shell supplies the topic highlights, sections 23.3.5-23.6,
the author bios, the source note and the copyright line.
"""
from abok_common import h4, p, ul, note, fig
import abokfig23 as F
import abok_tbl231 as T


def body_vi():
    b = []

    b.append(h4("23.1 Giới thiệu", "23.1 Introduction"))
    b.append(p("Hai thuật ngữ “truyền thông dữ liệu” và “mạng” thường được "
               "dùng lẫn lộn, nhưng cả hai đều chỉ việc truyền dữ liệu dưới "
               "dạng số từ một nơi đến các nơi khác. Yếu tố quan trọng nhất "
               "là nguồn phát và các bộ nhận dùng cùng một công nghệ điện để "
               "mã hóa và giải mã dữ liệu số, đồng thời chia sẻ cùng một sơ "
               "đồ định dạng dữ liệu. Đó là những chân lý phổ quát cho mọi "
               "mạng dùng trong công nghệ thông tin (IT) cũng như trong tự "
               "động hóa công nghiệp."))
    b.append(p("Những mạng tự động hóa sớm nhất không được coi là mạng mà là "
               "các “xe buýt” nối tiếp. Thuật ngữ fieldbus bắt nguồn từ khái "
               "niệm này. Mỗi mạng tự nhiên được thiết kế để giải quyết một "
               "vấn đề, rồi mở rộng để giải quyết các vấn đề khác, có thể "
               "liên quan. Vì mô hình kinh doanh của mỗi nhà cung cấp hướng "
               "tới một thị trường ngách hơi khác nhau, xe buýt thu được lại "
               "khác với mọi xe buýt khác."))
    b.append(p("Miễn là mạng tự động hóa công nghiệp còn chậm và không phức "
               "tạp, chúng không cần linh kiện đặc biệt. Ví dụ, EIA-232, "
               "EIA-422/423 và EIA-485 thường được dùng cho các lớp vật lý, "
               "được hỗ trợ bởi chất bán dẫn thông dụng. Các giao thức, định "
               "dạng dữ liệu và thủ tục xử lý lỗi sơ khai đủ đơn giản để chạy "
               "trên các bộ vi xử lý 8 bit như 8051, Z80 hoặc 6809. Khi tốc "
               "độ cao hơn và giao thức phong phú hơn, silicon tùy biến trở "
               "nên cần thiết để hiện thực các mạng này. Silicon tùy biến "
               "đắt tiền để thiết kế do chi phí kỹ thuật không lặp lại "
               "(NRE), và vì khối lượng thường nhỏ so với thị trường IT nên "
               "cũng đắt tiền để sản xuất."))
    b.append(note("<b>1.</b> Ban đầu được ghi là RS-232, RS-422 và RS-485, "
                  "nhưng tổ chức tiêu chuẩn Electronics Industry Association "
                  "muốn dùng tên gọi EIA."))
    b.append(p("Nỗ lực đầu tiên nhằm giảm chi phí cao này là chuẩn hóa mạng "
               "tự động hóa công nghiệp thông qua các ủy ban tiêu chuẩn, hoặc "
               "thiết lập tiêu chuẩn trên thực tế bằng cách mở đặc tả cho các "
               "liên minh đa nhà cung cấp. Lý thuyết là nếu nhiều nhà cung cấp "
               "hệ thống dùng cùng một bộ chip, sẽ có hiệu quả quy mô và chi "
               "phí chế tạo thấp hơn. Điều đó không hiệu quả — có quá nhiều "
               "tiêu chuẩn! Do quá nhiều thị trường ngách của tự động hóa "
               "công nghiệp, không thể chỉ định một bộ chip đáp ứng nhu cầu "
               "của mọi ngách."))
    b.append(p("Ngành công nghiệp bắt đầu từ bỏ ý nghĩ mạng tự động hóa công "
               "nghiệp khác biệt với các mạng khác. Xu hướng rõ rệt là dùng "
               "linh kiện thương mại sẵn có (COTS) và thích nghi chúng bằng "
               "phần mềm cho các ứng dụng tự động hóa công nghiệp. Vì Ethernet "
               "là người thắng cuộc rõ ràng trên thị trường IT, không có gì "
               "ngạc nhiên khi Ethernet là nền tảng cho sự tiến hóa mới nhất "
               "của mạng tự động hóa công nghiệp — ít nhất là ở đầu hiệu năng "
               "cao — để lại các mạng cấp thấp dùng để kết nối cảm biến và cơ "
               "cấu chấp hành với một giải pháp khác, và thường đắt hơn. Các "
               "mạng này cũng chuyển dịch và hội tụ theo cả hai hướng với "
               "silicon thông dụng làm nền tảng. Một số mạng cấp thấp rất có "
               "thể dùng phiên bản thu nhỏ của các mạng tự động hóa công nghiệp "
               "hiệu năng cao hơn; trong khi số khác dùng silicon chi phí thấp "
               "phát triển cho các thị trường khác. Ở một số ứng dụng hiệu "
               "năng rất thấp, khối lượng có thể đủ để sản xuất silicon tùy "
               "biến với chi phí thấp."))

    b.append(h4("23.2 Khái niệm giao thức", "23.2 Protocol Concepts"))
    b.append(p("Trao đổi thông tin bằng bất kỳ phương pháp truyền thông nào "
               "cũng đòi hỏi bên phát và bên nhận có một thỏa thuận chung về "
               "loại tín hiệu điện dùng, cách tổ chức dữ liệu và các quá trình "
               "bảo đảm truyền thông tin thành công và không lỗi. Việc chính "
               "thức hóa thỏa thuận đó được gọi là giao thức truyền thông. Ngay "
               "cả truyền nối tiếp điểm-điểm đơn giản cũng tuân theo một giao "
               "thức, dù đặc tả có thể rất ngắn và hoàn toàn nằm trong đặc tả "
               "của chip Bộ thu/phát Đồng bộ/Không đồng bộ Phổ dụng (USART) "
               "dùng để hiện thực truyền thông."))

    b.append(h4("23.2.1 Đóng gói và phân lớp",
                "23.2.1 Encapsulation and Layering"))
    b.append(p("Chức năng mạng thường được tổ chức thành một tập phân cấp gồm "
               "các lớp gọi là chồng truyền thông. Ở lớp thấp nhất của chồng là "
               "cơ chế điện để gửi và nhận dữ liệu trên môi trường dây dẫn, "
               "quang hoặc vô tuyến. Ở lớp cao nhất là giao diện với người "
               "dùng. Ở giữa là các lớp cần thiết để thực hiện định tuyến, phân "
               "đoạn các thông điệp dài, và phát hiện và phục hồi lỗi."))
    b.append(p("Giao thức của mỗi lớp mô tả một hành động làm phát sinh một "
               "trường dữ liệu được thêm vào thông điệp trong quá trình hình "
               "thành khi truyền. Trường dữ liệu của giao thức có thể đặt trước "
               "thông điệp như nhận được từ lớp trước, sau thông điệp, hoặc ở "
               "cả hai phía. Thông điệp khi xuất hiện trên môi trường truyền "
               "thông vì thế là sự đóng gói của trường dữ liệu ban đầu trong "
               "các trường dữ liệu giao thức của mọi lớp giao thức đang hoạt "
               "động. Khi nhận, lớp tương ứng của bộ nhận sẽ bỏ phần thêm của "
               "giao thức và xử lý thông điệp cho phù hợp. Khi thông điệp tới "
               "đỉnh của chồng truyền thông, luồng dữ liệu ban đầu được trình "
               "bày cho ứng dụng với mọi giao thức truyền thông đã được gỡ "
               "bỏ."))
    b.append(p("Cách nhìn phân lớp này về giao thức mạng được chuẩn hóa bởi "
               "mô hình tham chiếu cơ bản Open Systems Interconnection (OSI) "
               "bảy lớp, ISO/IEC 7498-1:1994, như minh họa trong Hình 23-1. Hai "
               "lớp người dùng ở phía trên và mạng vật lý giữa máy khách và "
               "máy chủ cũng được thể hiện."))
    b.append(fig(1, F.fig_f231()))

    b.append(h4("23.2.2 Đánh địa chỉ", "23.2.2 Addressing"))
    b.append(p("Các thông điệp gửi qua mạng bắt đầu ở một địa chỉ nguồn và "
               "được gửi tới một địa chỉ đích. Ở các lớp thấp nhất của mạng, "
               "mọi địa chỉ đều là số, để phần cứng dễ dàng bảo đảm đúng nút "
               "mạng nhận được thông điệp. Ở các lớp cao hơn, địa chỉ mạng có "
               "thể được biểu diễn bằng tên dễ đọc với con người, thường gọi "
               "là thẻ (tag). Việc chuyển đổi giữa địa chỉ số và cách biểu diễn "
               "bằng chữ của địa chỉ đó có thể giao cho một thiết bị dịch địa "
               "chỉ mạng đặt ở đâu đó trong mạng, hoặc thậm chí giao cho chính "
               "thiết bị đầu cuối như một chức năng lớp cao. Tuy nhiên, trong "
               "mọi lần truyền dữ liệu qua mạng, rất thường gặp việc cả địa "
               "chỉ nguồn lẫn địa chỉ đích đều có trong thông điệp truyền dữ "
               "liệu."))
    b.append(p("Có một loại địa chỉ mạng đặc biệt gọi là địa chỉ quảng bá "
               "(broadcast) hoặc địa chỉ nhóm. Các thông điệp gửi tới địa chỉ "
               "quảng bá hoặc địa chỉ nhóm được mọi nút mạng hoặc các nút trong "
               "nhóm được đánh số nhận."))

    b.append(h4("23.2.3 Thứ tự bit/byte", "23.2.3 Bit/Byte Ordering"))
    b.append(p("Dữ liệu số được máy tính xử lý theo các từ có độ dài thay đổi, "
               "từ tám bit nhị phân gọi là một byte, đến các chuỗi byte nối dài "
               "có tổng độ dài 32, 64, thậm chí 128 bit. Theo quy ước, bit có "
               "trọng số cao nhất dùng để biểu thị dấu khi từ đó đại diện cho "
               "một giá trị số nguyên có dấu."))
    b.append(p("Có hai cách để gửi dữ liệu trên một kênh truyền thông nối "
               "tiếp:"))
    b.append(ul([
        "big-endian — bit dấu hoặc bit có trọng số cao nhất trước",
        "little-endian — bit có trọng số thấp nhất trước",
    ]))

    b.append(h4("23.2.4 Phát hiện và sửa lỗi",
                "23.2.4 Error Detection and Correction"))
    b.append(p("Gửi dữ liệu nhị phân qua mạng truyền thông không bao giờ là "
               "không có lỗi. Yếu tố quan trọng nhất là phát hiện lỗi, để cơ "
               "chế phục hồi lỗi có thể khôi phục dữ liệu ban đầu hoặc bộ nhận "
               "có thể bỏ qua dữ liệu. Vì vậy, chúng ta nói về độ tin cậy của "
               "mạng truyền thông dữ liệu theo xác suất KHÔNG chuyển giao các "
               "lỗi không được phát hiện. Tỷ lệ lỗi chấp nhận được đối với "
               "truyền giọng nói có thể được biểu diễn là một lỗi không phát "
               "hiện được trong 10<sup>8</sup> bit dữ liệu, hay tỷ lệ lỗi "
               "10<sup>-8</sup>. Một hệ thống điều khiển công nghiệp có thể "
               "cần tỷ lệ lỗi 10<sup>-20</sup>."))
    b.append(p("Phát hiện lỗi trong mọi giao thức truyền thông dùng một cơ chế "
               "gọi là parity (bit chẵn lẻ), thêm một hoặc nhiều bit vào khung "
               "truyền. Thuật toán đơn giản nhất chèn bit parity có giá trị "
               "“1” khi số bit dữ liệu mang giá trị 1 là lẻ, nhờ vậy tổng số "
               "bit 1 là chẵn; đây gọi là parity chẵn (even parity). Trong "
               "cùng tình huống, chèn bit dữ liệu có giá trị “0” được gọi là "
               "parity lẻ (odd parity). Phát hiện lỗi bằng parity thường dùng "
               "nhất cho truyền thông không đồng bộ và áp dụng cho từng byte."))
    b.append(p("Một phương pháp phát hiện lỗi hiệu quả hơn đôi chút gọi là "
               "tổng kiểm (checksum). Thay vì cộng tất cả các byte dữ liệu của "
               "thông điệp, tổng kiểm thường được tính bằng phép XOR tất cả "
               "các byte trong thông điệp, cho ra byte kiểm tra dựa chiều dài "
               "(LRC). Bộ nhận thực hiện phép XOR tương tự và phải nhận được "
               "cùng byte LRC. Nếu không, thông điệp đã bị lỗi khi truyền."))
    b.append(p("Một dạng phát hiện lỗi phức tạp hơn là mã kiểm tra dự phòng "
               "chu trình (CRC). Nó thường được dùng trên Ethernet và hầu hết "
               "mạng cục bộ. Thuật toán CRC được thiết kế để phát hiện tất cả "
               "lỗi một bit và thường một phần đáng kể lỗi nhiều bit. Nó dùng "
               "một đa thức phức tạp cho ra một chuỗi kiểm tra khung (FCS) được "
               "thêm vào thông điệp; bộ nhận thực hiện phép tính tương tự và "
               "phải nhận cùng giá trị FCS trừ khi có lỗi trong quá trình "
               "truyền. CRC dài 32 bit thường gọi là CRC-32, dùng cho Ethernet "
               "và hầu hết LAN, trong khi CRC-16 dùng cho Foundation Fieldbus "
               "H1."))
    b.append(p("Cách sửa lỗi truyền thông thường gặp là loại bỏ khung dữ liệu "
               "và yêu cầu truyền lại. Đôi khi truyền lại không được chấp nhận "
               "vì cửa sổ thời gian đã hết hạn, như đối với dữ liệu điều khiển "
               "trong Foundation Fieldbus. Trong những trường hợp đó, lỗi dữ "
               "liệu được ghi nhận và dữ liệu bị bỏ qua như thể không nhận "
               "được, hy vọng lần sau sẽ nhận được dữ liệu tốt. Trong các "
               "trường hợp khác, chẳng hạn tích hợp dữ liệu, việc truyền lại "
               "có thể là cần thiết."))
    b.append(p("Có một trường hợp đặc biệt mà truyền lại là không thực tế, "
               "chẳng hạn như vô tuyến telemetry dữ liệu từ không gian sâu. Với "
               "những ứng dụng này, phương pháp phục hồi lỗi phức tạp nhất sẵn "
               "có là sửa lỗi. Có thể tạo thông tin parity với độ dự phòng đủ "
               "để thực sự sửa tất cả lỗi một bit và nhiều lỗi nhiều bit. Bên "
               "phát tính mã sửa lỗi (ECC) và thêm vào thông điệp. Bộ nhận "
               "thực hiện phép tính tương tự; nếu kết quả giống nhau thì không "
               "có lỗi truyền. Nếu có khác biệt, bộ nhận có thể sửa lỗi dữ "
               "liệu. Tuy nhiên, sửa lỗi rất lãng phí băng thông: chỉ riêng "
               "việc chèn ECC lớn đã có thể tiêu thụ hơn 25% băng thông sẵn "
               "có."))

    b.append(h4("23.2.5 Làm chủ mạng", "23.2.5 Mastering"))
    b.append(p("Trước khi một nút mạng gửi dữ liệu hoặc yêu cầu dữ liệu, nút "
               "đó phải biết rằng chỉ nó điều khiển mạng và thông điệp của nó "
               "sẽ không bị hỏng trong quá trình truyền. Điều này được thực "
               "hiện bằng cách tạm thời chuyển quyền làm chủ mạng cho nút đó. "
               "Một trong những phần quan trọng nhất của giao thức mạng là xác "
               "định dùng sơ đồ làm chủ mạng nào trong các sơ đồ có sẵn. Bảng "
               "23-1 liệt kê cả bốn phương pháp làm chủ mạng đang dùng thực tế "
               "và một ví dụ về mạng dùng mỗi phương pháp, kể cả 5BaseT "
               "Ethernet cho tranh chấp."))
    b.append(T.mastering_methods("vi"))

    b.append(h4("23.3 Các giao thức mạng", "23.3 Network Protocols"))
    b.append(p("Mọi kiến trúc mạng đều được mô tả bằng tiêu chuẩn Open Systems "
               "Interconnection (OSI) của Tổ chức Tiêu chuẩn Quốc tế (ISO): "
               "mô hình tham chiếu cơ bản ISO/IEC 7498-1:1994. Mô hình này, "
               "minh họa trong Hình 23-1, gồm bảy phần độc lập với nhau. Lưu ý "
               "rằng giao thức mạng nghĩa là firmware vi xử lý nhúng trong "
               "các lớp này. Người dùng cuối chỉ quan tâm đến kết nối với các "
               "dây vật lý đi ra ở đáy và các tính năng, chức năng mà phần "
               "mềm thể hiện cho các lớp phía trên chồng ISO/OSI."))
    b.append(p("Lưu ý có hai lớp người dùng phía trên bảy lớp ISO/OSI được thể "
               "hiện trong Hình 23-1. Lớp liên kết và nhúng đối tượng cho điều "
               "khiển quá trình (OPC) có lợi ích là thích nghi các lớp mạng "
               "với hệ thống máy chủ. Nhờ vậy, có thể tạo lớp người dùng-máy "
               "khách khi chỉ biết nó sẽ được dùng với một máy chủ chạy phần "
               "mềm máy chủ OPC tương thích. Với OPC, chi tiết của các lớp mạng "
               "thực sự bị che giấu. Cũng lưu ý rằng có thể tách lớp ứng dụng "
               "mạng khỏi phần mềm lớp người dùng bằng cách dùng các công nghệ "
               "mạng khác được tích hợp trong lớp người dùng mà không dùng "
               "OPC. Hình minh họa điều này bằng sự ghép nối trực tiếp lớp "
               "người dùng với đỉnh của chồng giao thức truyền thông. Thường "
               "thì làm vậy để tận dụng hiệu quả của các kết nối lớp người "
               "dùng và làm truyền dữ liệu hiệu quả hơn hoặc xác định được hơn "
               "là OPC cho phép."))
    b.append(p("Cuối cùng, trong Hình 23-1, dây mạng được vẽ bằng một hộp nhỏ "
               "giữa máy khách và máy chủ. Hộp này thể hiện mạng vật lý không "
               "chỉ là dây và cáp. Rất thường có các bộ chuyển mạch và bộ "
               "chuyển đổi chủ động trong các mạng này vì nhiều lý do mà "
               "chúng ta sẽ thảo luận khi mô tả từng mạng ở các chương sau. Từ "
               "cáp thường được dùng vì nó bao gồm cả dây kim loại và sợi "
               "quang. Thuật ngữ này cũng nên bao gồm kết nối không dây, nhưng "
               "điều đó đòi hỏi cụm từ mâu thuẫn cáp không dây, một cách diễn "
               "đạt thực sự được dùng trên thị trường viễn thông nhưng chưa "
               "được dùng trong tự động hóa công nghiệp."))

    b.append(h4("23.3.1 Lớp vật lý (PHY)", "23.3.1 Physical Layer (PHY)"))
    b.append(p("Lớp 1 của chồng bảy lớp OSI là lớp vật lý (PHY). Lưu ý PHY "
               "không bao gồm chính môi trường truyền thông, mà chỉ giao diện "
               "điện và logic với môi trường đó. Ở đây, loại môi trường được "
               "hỗ trợ được trình bày cùng thông tin phù hợp về đặc tính điện "
               "như mức điện áp, biểu diễn ký hiệu (1 hoặc 0) và mã hóa, "
               "phương pháp báo hiệu, dải tần, loại đầu nối được hỗ trợ, và "
               "phân bổ chân cho từng loại đầu nối. Đối với mạng rất đơn giản, "
               "nơi tranh chấp quyền làm chủ môi trường có thể xác định bằng "
               "điện, đặc tả đó được đưa vào PHY bao gồm cả phát hiện va chạm. "
               "Cuối cùng, lớp này thường có một số khả năng điều khiển luồng "
               "để tạm dừng truyền khi bộ nhận quá bận không nhận được dữ "
               "liệu."))
    b.append(p("Một khái niệm rất quan trọng là lựa chọn phương pháp mã hóa, "
               "phương pháp này thực sự ảnh hưởng đến khả năng của bộ nhận "
               "trong việc phân biệt nhiễu với tín hiệu thật. Khi tín hiệu đã "
               "được thiết lập là một mức điện áp hoặc dòng điện, một dịch tần, "
               "hoặc một dịch pha, thì phải quyết định mỗi mức hoặc chuyển "
               "dịch đó đại diện cho một ký hiệu dữ liệu (bit), hay cần một "
               "chuỗi chuyển dịch phức tạp hơn để biểu diễn mỗi ký hiệu. PHY "
               "thường quy định các phương pháp dùng để xác định từng bit của "
               "quá trình truyền."))

    b.append(h4("23.3.2 Lớp liên kết dữ liệu (DLL)",
                "23.3.2 Data Link Layer (DLL)"))
    b.append(p("Lớp 2 của mô hình OSI là lớp liên kết dữ liệu (DLL). Lớp này "
               "quy định định dạng thông điệp cơ bản, bao gồm đánh địa chỉ và "
               "các phương pháp phát hiện và sửa lỗi. DLL thường được chia "
               "thành lớp con điều khiển liên kết logic (LLC) và lớp con Điều "
               "khiển truy cập môi trường (MAC). LLC cung cấp dịch vụ cho các "
               "lớp có số cao hơn, trong khi MAC tập trung vào các chức năng "
               "cấp thấp đặc thù của môi trường mạng đã chọn và đặc tính của "
               "nó. MAC quy định những gì chúng ta thường nghĩ khi nói đến "
               "giao thức, như truyền token, dựa trên va chạm, ngang hàng, "
               "hoặc chủ/tớ. Địa chỉ của thiết bị tuân theo quy tắc đánh địa "
               "chỉ MAC và thường là một số dài từ bốn đến 64 bit."))
    b.append(p("Đóng khung dữ liệu được quy định trong DLL. Khung là "
               "“phong bì” dùng để gửi dữ liệu, bao gồm địa chỉ từ và đến cùng "
               "mã kiểm lỗi cần thiết để phát hiện và sửa lỗi truyền. Cách "
               "chính xác dữ liệu được tổ chức trong khung thông điệp là rất "
               "quan trọng, vì thiết bị nhận phải giải mã chính xác cách dữ "
               "liệu được tổ chức trong khung đó. Bất kể dữ liệu trong máy "
               "tính chủ được tổ chức thế nào, mọi truyền thông dữ liệu đều "
               "được tổ chức theo thứ tự big endian."))
    b.append(p("Chức năng quan trọng nhất của MAC là xác định thiết bị mạng "
               "nào được phép gửi thông điệp khi mạng truyền thông được chia "
               "sẻ giữa nhiều thiết bị. Khi mọi chia sẻ mạng nằm dưới quyền "
               "điều khiển của một thiết bị chủ duy nhất, giao thức MAC được "
               "gọi là chủ/tớ hoặc khách/chủ. Khi quyền làm chủ mạng chuyển "
               "từ thiết bị này sang thiết bị khác theo một thứ tự xác định, "
               "giao thức được gọi là truyền token. Khi bất kỳ thiết bị nào "
               "cũng có thể truy cập mạng nếu mạng không bận, giao thức được "
               "gọi là Truy cập Nhiều lần với Nhận biết Sóng mang (CSMA). Giao "
               "thức phải cho phép thêm thiết bị mới vào mạng, thiết bị bị "
               "hỏng, và lỗi xảy ra trong quá trình truyền. Mạng truyền token "
               "phải xử lý trường hợp mất token. Mạng CSMA phải cho phép va "
               "chạm thông điệp. Ngay cả mạng chủ/tớ cũng phải xử lý trường "
               "hợp chủ bị hỏng."))

    b.append(h4("23.3.3 Lớp mạng", "23.3.3 Network Layer"))
    b.append(p("Lớp mạng bao phủ việc truyền dữ liệu ra ngoài một khu vực cục "
               "bộ tới một thiết bị trên mạng khác. Điều này đặc biệt quan "
               "trọng khi có nhiều đường đi khác nhau mà thông điệp có thể đi "
               "từ nguồn tới đích. Đây gọi là định tuyến, và là trách nhiệm "
               "chính của lớp mạng. Vì lớp mạng phải định tuyến thông điệp "
               "giữa các mạng, đánh địa chỉ mạng là đặc điểm chính của lớp "
               "này. Do đó, địa chỉ DLL chỉ quan trọng đối với mạng cục bộ; "
               "trong khi địa chỉ Giao thức Internet (IP) trở nên quan trọng "
               "khi thông điệp được gửi tới một thiết bị trên mạng khác trên "
               "Internet. Nhiệm vụ cuối của lớp mạng là chia các thông điệp "
               "dài hơn giới hạn của DLL thành các gói hoặc datagram ngắn hơn, "
               "và lắp lại các gói đó theo đúng thứ tự khi thông điệp được "
               "nhận."))
    b.append(p("Định tuyến thông điệp được thực hiện ở lớp mạng đối với các "
               "mạng phức tạp có nhiều hơn một đường đi giữa nguồn và đích. "
               "Internet là một mạng rất lớn gồm nhiều mạng với các quy tắc "
               "định tuyến rất phức tạp và động, thích ứng với lưu lượng và "
               "sự cố mạng. Các mạng cục bộ đơn giản thường được định tuyến "
               "bằng địa chỉ lớp 2, vì thường chỉ có một đường đi duy nhất."))
    b.append(p("Mạng phổ biến nhất dùng lớp mạng là Internet. Với Internet, "
               "lớp giao thức này gọi là IP, được quy định như một tiêu chuẩn "
               "Internet bởi Lực lượng Đặc nhiệm Kỹ thuật Internet (IETF), cơ "
               "quan tiêu chuẩn của Internet. Vì được dùng trong mọi ngành, "
               "địa chỉ IP rất quan trọng. Giống như địa chỉ MAC, địa chỉ IP "
               "là một số. Với IP phiên bản 4 (IPv4), phổ biến nhất năm 2005, "
               "địa chỉ IP dài 32 bit. Với IP phiên bản 6 (IPv6), có thể sẽ "
               "phổ biến trong tương lai, địa chỉ IP dài 128 bit. Một số địa "
               "chỉ IP được các "
               "tiêu chuẩn Internet dành riêng cho mục đích đánh địa chỉ cục "
               "bộ và không thể gán cho các thiết bị có thể địa chỉ hóa trên "
               "Internet. Những số dài này khó nhớ với con người, nên có một "
               "hệ thống đặt tên để biểu diễn địa chỉ IP bằng các chuỗi văn "
               "bản có ý nghĩa hơn với con người. Tổ chức Internet chịu trách "
               "nhiệm gán chuỗi văn bản cho địa chỉ Internet là Tập đoàn "
               "Internet cho Tên và Số được Gán (ICANN). Toàn bộ phạm vi của "
               "đánh địa chỉ IP nằm ngoài phạm vi của cuốn sách này."))
    b.append(p("Mạng tự động hóa công nghiệp thường là mạng cục bộ khá đơn "
               "giản và không cần dùng lớp mạng hay địa chỉ IP. Mọi định tuyến "
               "được thực hiện trong DLL bằng địa chỉ MAC, và phân đoạn, nếu "
               "cần, được thực hiện trong lớp ứng dụng hoặc trong chính ứng "
               "dụng. Khi không có khác biệt giữa độ dài thông điệp tối đa của "
               "mạng nguồn và mạng đích (ví dụ cả hai đều là Ethernet), lớp "
               "mạng không phân đoạn. Tuy nhiên, khi có khác biệt, lớp mạng "
               "tạo các đoạn có độ dài phù hợp cho đích. Phân đoạn ở lớp mạng "
               "là một dịch vụ cho DLL của nút nhận."))

    b.append(h4("23.3.4 Lớp vận chuyển", "23.3.4 Transport Layer"))
    b.append(p("Dù có một số tiêu chuẩn cho lớp vận chuyển, nhiều mạng công "
               "nghiệp không quy định lớp vận chuyển và các dịch vụ tương ứng "
               "được giao cho các lớp khác. Khi dùng lớp vận chuyển, người ta "
               "thường chỉ định một trong hai giao thức lớp vận chuyển chuẩn "
               "Internet:"))
    b.append(ul([
        "Giao thức Điều khiển Truyền (TCP) — một dịch vụ kết nối bảo đảm "
        "chuyển giao đầu-cuối qua mạng IP. Các đoạn bị hỏng hoặc không được "
        "xác nhận được truyền lại để sửa lỗi truyền. Một nhiệm vụ khác của TCP "
        "là điều khiển luồng. Vì thông điệp dài có thể được gửi theo một đường "
        "đi lúc đầu chưa xác định, các khung thông điệp đầu tiên được làm nhỏ "
        "để “dò” đường đi mạng. Sau khi đường đi đã được xác định (kết nối), "
        "các thông điệp sau thường dài hơn với kỳ vọng được chuyển giao không "
        "lỗi và không trễ. Gửi thông điệp dài hơn thường hiệu quả hơn thông "
        "điệp ngắn.",
        "Universal Datagram Protocol (UDP) — một dịch vụ đơn giản được thiết "
        "kế để chuyển các gói IP giữa hai địa chỉ IP bằng phương pháp “nỗ lực "
        "tốt nhất”. Lớp ứng dụng hoặc chính ứng dụng cung cấp mọi phát hiện "
        "lỗi, sửa lỗi, phân đoạn hoặc điều khiển luồng.",
    ]))
    b.append(p("Lớp vận chuyển phân loại các ứng dụng theo “cổng” mạng chúng "
               "dùng. Cơ quan Được ủy nhiệm Đánh số Internet (IANA) đã gán "
               "nhiều cổng TCP/UDP. Cơ chế này cho phép nhiều ứng dụng chia sẻ "
               "một đường truyền thông duy nhất; các ví dụ gồm HTTP, FTP, "
               "SMTP, Telnet và DHCP (Dynamic Host Communications Protocol). "
               "Ví dụ, Modbus/TCP, ProfiNET, EtherNet/IP và Foundation "
               "Fieldbus HSE đều dùng TCP/IP và/hoặc UDP/IP và có cổng được "
               "gán trong nhóm này. Bảng 23-2 cho thấy một số cổng được gán "
               "cho các mạng tự động hóa công nghiệp phổ biến:"))
    b.append(T.iana_ports("vi"))
    b.append(p("Một trong những nhiệm vụ của TCP là bảo đảm chuyển giao thành "
               "công đầu-cuối của mỗi thông điệp; UDP không có nhiệm vụ đó. Ở "
               "điểm này của giao thức, người ta giả định DLL phát hiện và sửa "
               "lỗi trong nội dung thông điệp. TCP chỉ bảo đảm thông điệp được "
               "chuyển giao an toàn tới đích cuối. Mỗi đoạn thông điệp được "
               "xác nhận khi nhận được. Phần đầu của đoạn thông điệp gửi đi "
               "chứa một số xác nhận. Khi khung xác nhận được trả về cho bên "
               "gửi, nó phải chứa cùng số xác nhận đó. Nếu không nhận được xác "
               "nhận trước một giới hạn thời gian, đoạn đó được tự động truyền "
               "lại. Vì mọi đoạn đều được đánh số, các đoạn trùng được loại bỏ "
               "khi lắp lại thông điệp."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("23.1 Introduction", "23.1 Introduction"))
    b.append(p("The terms “data communications” and “networking” are often "
               "used interchangeably, but both refer to the transmission of "
               "data in digital form from one place to other places. The most "
               "important factors are that the source of the data and the "
               "receivers of that data use the same electrical technology to "
               "encode and decode the digital data, and that they share the "
               "same scheme for formatting the data. These are universal "
               "truths for all networks used for information technology (IT) "
               "and for industrial automation."))
    b.append(p("The earliest automation networks were not considered networks "
               "at all but, instead, serial “buses.” The term fieldbus stems "
               "from this concept. Naturally, each network was designed to "
               "solve one problem, then extended to solve other, perhaps "
               "related, problems. Because each supplier’s business model was "
               "directed toward a slightly different business niche, the "
               "resulting bus turned out to be different from any other."))
    b.append(p("As long as industrial automation networks were slow and "
               "uncomplicated, they required no special components. For "
               "example, EIA-232, EIA-422/423, and EIA-485 were often used "
               "for the physical layers, supported by commodity "
               "semiconductors. Early protocols, data formatting, and error "
               "handling procedures were simple enough to execute on "
               "eight-bit microprocessors such as the 8051, Z80, or 6809. "
               "When speeds became higher and protocols richer in "
               "functionality, custom silicon became necessary to implement "
               "these networks. Custom silicon is expensive to design due to "
               "the nonrecurring engineering (NRE) costs, and because the "
               "volumes are usually small compared with volumes in the IT "
               "market, expensive to manufacture."))
    b.append(note("<b>1.</b> Originally noted as RS-232, RS-422, and RS-485, "
                  "but the standards organization Electronics Industry "
                  "Association prefers to designate it as EIA."))
    b.append(p("The first attempt to reduce these high costs was to "
               "standardize industrial automation networks through standards "
               "committees or establish de facto standards by opening the "
               "specifications to multivendor consortiums. The theory was "
               "that, if many system suppliers used the same chip set, there "
               "would be an economy of scale and lower manufacturing costs. "
               "It didn’t work—there were too many standards! Due to the many "
               "niches of the industrial automation market, it was not "
               "possible to specify one chip set to meet the needs of all "
               "niches."))
    b.append(p("The industry is starting to shelve the idea that industrial "
               "automation networks are somehow different from other "
               "networks. The clear trend is to use commercial off-the-shelf "
               "(COTS) components and adapt them through software to "
               "industrial automation applications. Because Ethernet has been "
               "the clear winner in the IT market, it is no surprise that "
               "Ethernet is the basis for the newest evolution of industrial "
               "automation networks—at least at the high-performance end—which "
               "leaves the lowest-level networks used for connecting sensors "
               "and actuators with a different, and often more expensive, "
               "solution. These networks are also migrating and converging in "
               "both directions with commodity silicon as the basis. Some "
               "low-level networks will most likely use scaled-down versions "
               "of the higher-performance industrial automation networks; "
               "whereas others will use low-cost silicon developed for other "
               "markets. In some of the lowest-performance applications, "
               "sufficient volume may exist to produce custom silicon at low "
               "cost."))

    b.append(h4("23.2 Protocol Concepts", "23.2 Protocol Concepts"))
    b.append(p("Exchanging information through any communications method "
               "requires the transmitters and the receivers to have a common "
               "agreement about the type of electrical signals used, the "
               "organization of the data, and the processes used to ensure "
               "successful and error-free transmission of the information. "
               "Formalization of that agreement is called the communications "
               "protocol. Even simple point-to-point serial line transmission "
               "conforms to a protocol, although such a specification may be "
               "very brief and totally contained in the specifications of the "
               "Universal Synchronous/Asynchronous Receiver/Transmitter "
               "(USART) chip used to implement the communications."))

    b.append(h4("23.2.1 Encapsulation and Layering",
                "23.2.1 Encapsulation and Layering"))
    b.append(p("Network functionality is usually organized by a hierarchical "
               "set of layers called the communications stack. At the lowest "
               "layer of the stack is the electrical mechanism for "
               "sending/receiving data on the wire, optical, or radio "
               "transport media. At the highest layer of the stack is the "
               "interface to the user. In the middle are the layers necessary "
               "to perform the routing, segmentation (of long messages), and "
               "error detection and recovery."))
    b.append(p("Each layer’s protocol describes an action that results in a "
               "data field appended to the message as it is formed during "
               "transmission. The protocol’s data field may be placed before "
               "the message as it was received from the previous layer, or "
               "after the message, or both. The message as it appears on the "
               "communications media is, therefore, the encapsulation of the "
               "original data field within the protocol data fields of all "
               "active protocol layers. Upon reception, the receiver’s "
               "corresponding layer removes its protocol appendage and "
               "processes the message accordingly. By the time the message "
               "arrives at the top of the communication stack, the original "
               "data stream is presented to the application with all "
               "communications protocols removed."))
    b.append(p("This layered view of network protocols is formalized by the "
               "seven-layer Open Systems Interconnection (OSI) basic "
               "reference model, ISO/IEC 7498-1:1994, illustrated in Figure "
               "23-1. The two upper user layers and the physical network "
               "between the client and the server are also shown."))
    b.append(fig(1, F.fig_f231()))

    b.append(h4("23.2.2 Addressing", "23.2.2 Addressing"))
    b.append(p("Messages sent across a network begin at a source address, and "
               "are sent to some destination address. At the lowest layers of "
               "the network, all addresses are numbers, so the hardware can "
               "easily make sure the correct network node receives the "
               "message. At higher layers, the network address may be "
               "expressed as a human-readable name, commonly called a tag. "
               "Translation between the numerical address and the alphabetic "
               "expression of that address may be assigned to a network "
               "address translation device located somewhere in the network, "
               "or it may even be assigned to an end device itself as a "
               "higher layer function. However, in all data transmissions "
               "across the network, it is very common to have both the source "
               "address and the destination address included in the data "
               "transmission message."))
    b.append(p("There is a special type of network address called a broadcast "
               "or group address. Messages sent to a broadcast or group "
               "address are received by all network nodes or the network "
               "nodes in the numbered group."))

    b.append(h4("23.2.3 Bit/Byte Ordering", "23.2.3 Bit/Byte Ordering"))
    b.append(p("Digital data is processed by computers in words that vary in "
               "length from eight binary bits called a byte, to longer "
               "concatenations of bytes that may be a total of 32, 64, or "
               "even 128 bits in length. Conventionally, the most significant "
               "bit is used to represent the sign, when the word represents a "
               "signed integer value."))
    b.append(p("There are two possible ways to send the data on a serial "
               "communications channel:"))
    b.append(ul([
        "big-endian — sign bit or most significant bit first",
        "little-endian — least significant bit first",
    ]))

    b.append(h4("23.2.4 Error Detection and Correction",
                "23.2.4 Error Detection and Correction"))
    b.append(p("Sending binary data via a communications network is never "
               "free of error. The most important factor is detecting errors, "
               "so an error recovery mechanism can restore the original data "
               "or the receiver can ignore the data. Therefore, we speak of "
               "reliability of a data communication network in terms of the "
               "probability of NOT delivering undetected errors. An "
               "acceptable error rate for delivery of voice might be "
               "expressed as one undetected error in 10<sup>8</sup> data bits, "
               "or expressed as an error rate of 10<sup>-8</sup>. An "
               "industrial control system might require an error rate of "
               "10<sup>-20</sup>."))
    b.append(p("Error detection for all communications protocols uses a "
               "mechanism called parity, which appends one or more extra bits "
               "to the communication frame. The simplest algorithm inserts a "
               "parity bit with a value of “1” if the number of data bits with "
               "a value of 1 is odd, thus making the total number of 1 bits "
               "even; this is called even parity. Insertion of a data bit with "
               "the value of “0” in the same situation is called odd parity. "
               "Parity error detection is most often used for asynchronous "
               "communications and applies to each byte."))
    b.append(p("A slightly more efficient error detection method is called a "
               "checksum. Rather than adding together all of the data bytes "
               "of a message, the checksum is usually computed by exclusive "
               "or-ing (XOR) all of the bytes in the message, which yields the "
               "longitudinal redundancy check (LRC) byte. The receiver "
               "performs the same XOR operation and should get the same LRC "
               "byte. If not, then there was an error in the transmitted "
               "message."))
    b.append(p("A more complex form of error detection is called cyclic "
               "redundancy code (CRC). It is typically used on Ethernet and "
               "most local area networks. The CRC algorithm is designed to "
               "detect all single-bit errors and usually some significant "
               "portion of multiple-bit errors. It uses a complex polynomial "
               "that results in a frame check sequence (FCS) appended to the "
               "message; the receiver makes the same computation and should "
               "get the same FCS value unless an error occurred during "
               "transmission. CRC with a length of 32 bits is commonly called "
               "CRC-32 and is used for Ethernet and most LANs, while CRC-16 "
               "is used for Foundation Fieldbus H1."))
    b.append(p("The usual form of correcting a transmission error is to "
               "reject the data frame and request retransmission of the "
               "data. Sometimes retransmission is not acceptable, because "
               "the time window would have expired, such as for control data "
               "in Foundation Fieldbus. In these cases, the data error is "
               "noted and the data is ignored as if it was not received, "
               "hoping that good data will be received the next time. In "
               "other cases, such as data integration, it may be necessary to "
               "retransmit."))
    b.append(p("There is a special case where retransmission is impractical, "
               "such as radio telemetry of data from deep space. For these "
               "applications, the most complex error recovery is available: "
               "error correction. It is possible to generate parity "
               "information with enough data redundancy to actually correct "
               "all single-bit errors and many multiple-bit errors. The "
               "transmitter computes the error correcting code (ECC) and "
               "appends it to the message. The receiver makes the same "
               "calculation, and if the answer is the same, then no errors in "
               "transmission occurred. If there is a difference, the receiver "
               "can correct the data errors. Error correction is highly "
               "wasteful of bandwidth, however: simple error correction can "
               "use more than 25% of the available bandwidth just by "
               "inserting a large ECC."))

    b.append(h4("23.2.5 Mastering", "23.2.5 Mastering"))
    b.append(p("Before a network node sends data or a request for data, it "
               "must know that it alone controls the network and that its "
               "message will not be corrupted during transmission. This is "
               "done by temporarily transferring network mastership to that "
               "node. One of the most important parts of a network protocol "
               "is to determine which of the available network mastering "
               "schemes to use. Table 23-1 lists all four network mastering "
               "methods in actual use and an example of the networks using "
               "each method, including 5BaseT Ethernet for contention."))
    b.append(T.mastering_methods("en"))

    b.append(h4("23.3 Network Protocols", "23.3 Network Protocols"))
    b.append(p("All network architectures are described by the International "
               "Standards Organization (ISO) standard Open Systems "
               "Interconnection (OSI) basic reference model: ISO/IEC "
               "7498-1:1994. This model, illustrated in Figure 23-1, is "
               "divided into seven parts that are independent of each other. "
               "Note that network protocol means the microprocessor firmware "
               "embedded in these layers. The end user only cares about the "
               "connection to the physical wires coming out the bottom and "
               "the features and functions made visible by the software for "
               "the layers above the ISO/OSI stack."))
    b.append(p("Notice there are two layers above the ISO/OSI seven layers "
               "shown in Figure 23-1. The object linking and embedding for "
               "process control (OPC) layer has the benefit of adapting the "
               "network layers to the host system. Thus the client-user layer "
               "can be created knowing only that it will be used with a "
               "server running compatible OPC server software. With OPC, the "
               "details of the network layers are effectively hidden from "
               "view. Also note that you can isolate the network application "
               "layer from the user layer software by using other network "
               "technologies incorporated in the user layer that do not use "
               "OPC. The figure illustrates this by the direct coupling of "
               "the user layer to the top of the communications protocol "
               "stack. Usually this is done to take advantage of the "
               "efficiency of the user layer connections and to make data "
               "transfers more efficient or deterministic than allowed by "
               "OPC."))
    b.append(p("Finally, in Figure 23-1, the network wiring is drawn with a "
               "little box between client and server. This box presents the "
               "physical network as more than just wire and cable. Very "
               "often, there are active switches and converters in these "
               "networks for a variety of reasons that we will discuss when "
               "each network is described in subsequent chapters. The word "
               "cable is often used, because it includes metallic wiring and "
               "fiber optics. The term also should include wireless "
               "connections, but that would require the oxymoron wireless "
               "cable, an expression actually used in the telecommunications "
               "market but not yet in industrial automation."))

    b.append(h4("23.3.1 Physical Layer (PHY)",
                "23.3.1 Physical Layer (PHY)"))
    b.append(p("Layer 1 of the OSI seven-layer stack is the physical layer "
               "(PHY). Note the PHY does not include the communications media, "
               "only the electrical and logical interface to the media. Here, "
               "the type of media supported is presented with suitable "
               "information about electrical characteristics such as voltage "
               "levels, symbol representation (either a 1 or a 0) and "
               "encoding, signaling method, frequency bands, type of "
               "connectors supported, and the pin assignments for each "
               "connector type. For very simple networks, where contention "
               "for the media mastership can be determined electrically, "
               "that specification is included in the PHY including collision "
               "detection. Finally, this layer usually has some flow control "
               "capabilities to temporarily stop transmission if the receiver "
               "is too busy to accept data."))
    b.append(p("A very important concept is the choice of encoding method, "
               "which actually affects the capability of the receiver to "
               "discriminate between noise and a true signal. Once the signal "
               "is established as a voltage or current level, a frequency "
               "shift, or a phase shift, then it must be decided that each "
               "level or shift transition represents a data symbol (bit) or a "
               "more complex series of transitions will be required to "
               "represent each symbol. The PHY generally specifies the "
               "methods used to determine each bit of the transmission."))

    b.append(h4("23.3.2 Data Link Layer (DLL)",
                "23.3.2 Data Link Layer (DLL)"))
    b.append(p("Layer 2 of the OSI model is the data link layer (DLL). This "
               "layer specifies the basic message format including addressing "
               "and error detection and correction methods. The DLL is "
               "usually subdivided into the logical link control (LLC) "
               "sublayer and the Media Access Control (MAC) sublayer. The LLC "
               "provides services to higher-numbered layers while the MAC "
               "concentrates on the lower-level functions particular to the "
               "chosen network media and its characteristics. The MAC "
               "specifies what we usually think of when we say protocol, such "
               "as token passing, collision-based, peer-to-peer, or "
               "master/slave protocols. The address of the device follows the "
               "rules of MAC addressing, and is usually a number between four "
               "and 64 bits long."))
    b.append(p("Data framing is specified in the DLL. The frame is the "
               "“envelope” used to send data that includes the from and to "
               "addresses and the error checking code needed to detect and "
               "correct transmission errors. Exactly how the data is "
               "organized into the message frame is vital, because the "
               "receiving device must be able to interpret exactly how the "
               "data was organized in that frame. Irrespective of how the "
               "data in the host computers is organized, all data "
               "communications is organized in big endian order."))
    b.append(p("The most important function of the MAC is to determine which "
               "network device is allowed to send messages when the "
               "communications network is shared among many devices. When all "
               "network sharing is under the control of a single host device, "
               "then the MAC protocol is called master/slave or client/server. "
               "When the network mastership passes from one device to another "
               "in a determined order, the protocol is called token passing. "
               "When any device may access the network if it is not busy, the "
               "protocol is called Carrier Sense Multiple Access (CSMA). The "
               "protocol must allow for new devices to be added to the "
               "network, devices to fail, and for errors to occur during "
               "transmission. Token-passing networks must provide for lost "
               "token failures. CSMA networks must allow for message "
               "collisions. Even master/slave networks must provide for "
               "masters that fail."))

    b.append(h4("23.3.3 Network Layer", "23.3.3 Network Layer"))
    b.append(p("The network layer covers transmission of data outside a local "
               "area to a device on another network. This is particularly "
               "important when there are a number of different paths messages "
               "can take from the source to the destination. This is called "
               "routing, and is the primary responsibility of the network "
               "layer. Because the network layer must route messages between "
               "networks, network addressing is the primary feature of this "
               "layer. Therefore, the DLL address is only important to the "
               "local area network; while the Internet Protocol (IP) address "
               "is important once the message is sent to a device on another "
               "network on the Internet. The final task of the network layer "
               "is to divide messages that are longer than the limits of the "
               "DLL into shorter packets or datagrams, and to reassemble "
               "those packets in the correct order when the message is "
               "received."))
    b.append(p("Routing messages is accomplished at the network layer for "
               "complex networks with more than one path between source and "
               "destination. The Internet is a vast network of networks with "
               "very complex and dynamic routing rules adapting to network "
               "traffic and malfunctions. Simple local area networks are "
               "usually routed using the layer 2 address, because there is "
               "usually only a single route possible."))
    b.append(p("The most common network using a network layer is the "
               "Internet. For the Internet, this level of protocol is called "
               "IP, which is specified as an Internet standard by the "
               "Internet Engineering Task Force (IETF), the standards body of "
               "the Internet. Because of its use in all industries, the IP "
               "address is very important. Like MAC addresses, the IP address "
               "is a number. Using IP version 4 (IPv4), most common in 2005, "
               "the IP address is 32 bits long. In IP version 6 (IPv6), which "
               "perhaps will be popular in the future, the IP address is 128 "
               "bits long. Several IP addresses are reserved by Internet "
               "standards for "
               "local addressing purposes, and cannot be assigned to devices "
               "addressable on the Internet. These long numbers are difficult "
               "for humans to remember, so there is a naming system to "
               "express IP addresses in text strings that have more personal "
               "meaning. The Internet organization responsible for assigning "
               "text strings to Internet addresses is the Internet "
               "Corporation for Assigned Names and Numbers (ICANN). The full "
               "scope of IP addressing is beyond the scope of this book."))
    b.append(p("Industrial automation networks are often quite simple local "
               "area networks and do not require the use of the network layer "
               "or IP addresses. Any routing is done within the DLL using MAC "
               "addresses, and segmentation, if needed, is done within the "
               "application layer or the application instead. When there is "
               "no difference between the maximum message length of the "
               "source and destination networks (e.g., both are Ethernet), "
               "the network layer does no segmentation. However, where there "
               "is a difference, the network layer produces segments of the "
               "correct length for the destination. Segmentation at the "
               "network layer is a service for the underlying DLL of the "
               "receiving node."))

    b.append(h4("23.3.4 Transport Layer", "23.3.4 Transport Layer"))
    b.append(p("Although there are several standards for transport layers, "
               "many industrial networks do not specify a transport layer, "
               "and the corresponding services are assigned to other layers. "
               "When a transport layer is used, one of the two Internet "
               "standard transport layer protocols is usually specified:"))
    b.append(ul([
        "Transmission Control Protocol (TCP) — a connected service "
        "guaranteeing end-to-end delivery across an IP network. Failed or "
        "unacknowledged segments are retransmitted to correct transmission "
        "errors. Another task of TCP is flow control. Because long messages "
        "can be sent along a route that is initially undefined, the first "
        "message frames are small to “probe” the network route. Once the "
        "route has been defined (connected), subsequent messages are usually "
        "longer with the expectation that they will be delivered without "
        "error or delay. Sending longer messages is usually more efficient "
        "than short messages.",
        "Universal Datagram Protocol (UDP) — a simple service designed to "
        "deliver IP packets between two IP address using “best effort” "
        "methods. The application layer or the application itself supplies "
        "any error detection, correction, segmentation, or flow control.",
    ]))
    b.append(p("The transport layer defines types of applications by the "
               "network “port” they use. The Internet Assigned Number "
               "Authority (IANA) has assigned many of the TCP/UDP ports. This "
               "mechanism allows many applications to share a single "
               "communications line; examples include HTTP, FTP, SMTP, "
               "Telnet, and DHCP (Dynamic Host Communications Protocol). For "
               "instance, Modbus/TCP, ProfiNET, EtherNet/IP, and Foundation "
               "Fieldbus HSE all use TCP/IP and/or UDP/IP and have ports "
               "assigned in this group. Table 23-2 shows some of the ports "
               "assigned to common industrial automation networks:"))
    b.append(T.iana_ports("en"))
    b.append(p("One of the duties of TCP is to ensure successful end-to-end "
               "delivery of every message; UDP has no such duty. At this "
               "point in the protocol, it is assumed that the DLL detects and "
               "corrects errors in the message contents. TCP only ensures the "
               "message is safely delivered to the end destination. Each "
               "message segment is acknowledged as it is received. The "
               "outgoing message segment header contains an acknowledgment "
               "number. When the acknowledgment frame is returned to the "
               "sender, it must contain the same acknowledgment number. If "
               "acknowledgment is not received before a time limit, it is "
               "automatically retransmitted. Because all segments are "
               "numbered, duplicate segments are discarded when the message "
               "is reassembled."))

    return "".join(b)
