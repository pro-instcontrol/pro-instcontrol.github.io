# -*- coding: utf-8 -*-
"""McMillan Ch.18 prose module E — printed pp. 530-535 (PDF pp. 551-556).

Opens with the tail of the section 18.4.2 rotating-machines paragraph begun
on printed p.529 (Survey D), covers Table 18.4 and its two Notes, the tₑ time
curve and Fig. 18.17 with its two caption Notes, sections 18.4.3-18.4.5,
and section 18.5 Heating tapes with all nine numbered recommendations.
The module stops at the foot of printed p.535; the chapter shell owns the
References heading and all 14 references. One table (Table 18.4) and one
figure (Fig. 18.17) are emitted once per language.
"""
from mcmillan_common import h3, h4, p, note, fig, table, ol
import mcmillanfig18 as F
import mcmillan_tbl18_4 as T3


def body_vi():
    b = []

    # ---- printed p.530: tail of the section 18.4.2 rotating-machines
    # paragraph, the 300 degC limit and Table 18.4 with its two Notes.
    b.append(p("các yêu cầu về kết cấu (ví dụ, khoảng hở giữa stato và rô-to "
               "cần thiết để bảo đảm khả năng rất thấp xảy ra va chạm giữa "
               "stato và rô-to) khiến máy có tổn hao lớn hơn, sinh nhiệt nhiều "
               "hơn và hiệu suất thấp hơn."))
    b.append(note("<b>Tiếp nối giữa các trang in 529–530.</b> Đoạn văn về máy "
                  "quay an toàn tăng cường được mở đầu ở trang in 529 (mô-đun "
                  "D) tiếp tục tại đây bằng 'các yêu cầu về kết cấu…'. Không "
                  "có câu nào bị mất."))
    b.append(p("Nhìn chung, nhiệt độ rô-to vượt quá 300°C không được phép đối "
               "với máy an toàn tăng cường, vì độ ổn định của rô-to sẽ suy "
               "giảm trên nhiệt độ này. Do đó, trong thực tế hầu hết các động "
               "cơ an toàn tăng cường sẽ có phân loại nhiệt độ T2 hoặc tốt "
               "hơn. Ngoài ra, các giới hạn nhiệt độ đối với các động cơ này "
               "còn chịu thêm hạn chế do giới hạn nhiệt độ làm việc của vật "
               "liệu cách điện stato, thường được áp đặt bởi cấp nhiệt độ của "
               "vật liệu cách điện. Không được vượt quá giới hạn này, vì ở "
               "nhiệt độ cao hơn vật liệu cách điện sẽ xuống cấp khiến khả "
               "năng xảy ra lỗi tăng lên mức không thể chấp nhận được. Nhiệt "
               "độ giới hạn của các cấp cách điện khác nhau cao hơn trong "
               "thời gian thiết bị bảo vệ hoạt động của chu kỳ ngắt so với "
               "khi làm việc bình thường, và Bảng 18.4 cho thấy mối quan hệ "
               "này."))
    b.append(note("<b>Đặc điểm của nguyên bản: '300°C'.</b> Trang in 530 viết "
                  "'300°C' không có dấu cách trước °C ở cả hai chỗ, trong khi "
                  "trang in 531 viết '5 °C', '300 °C' và '10 °C' có dấu cách. "
                  "Giữ nguyên theo từng trang."))
    b.append(table(T3.HEAD184_VI, T3.ROWS184_VI, T3.CAPTION184_VI))
    b.append(note(T3.NOTE184_VI))
    b.append(note("<b>Đặc điểm của nguyên bản trong Bảng 18.4.</b> Cặp hàng "
                  "đầu dùng chữ thường '– rated service', '– during "
                  "shut-down', còn cặp hàng sau dùng chữ hoa '– Rated "
                  "service', '– During shut-down'; Ghi chú 2 viết 'eg.,' và "
                  "để ngoặc đơn mở không đóng sau 'shut-down.'. Tất cả như "
                  "in."))
    b.append(p("Vì vậy, các thiết bị bảo vệ của máy phải bảo đảm máy được "
               "cách ly khỏi nguồn điện trước khi: nhiệt độ làm việc tối đa "
               "của rô-to bị vượt quá (thường là 300°C); và nhiệt độ làm việc "
               "tối đa của vật liệu cách điện stato trong điều kiện ngắt bị "
               "vượt quá (xem Bảng 18.4); và trước khi bất kỳ bộ phận nào của "
               "máy vượt quá nhiệt độ tối đa cho phép đối với phân loại nhiệt "
               "độ bề mặt của nó"))
    b.append(note("<b>Tiếp nối giữa các trang in 530–531.</b> Câu '…trước khi "
                  "bất kỳ bộ phận nào của máy vượt quá nhiệt độ tối đa cho "
                  "phép đối với phân loại nhiệt độ bề mặt' ở trang 530 tiếp "
                  "tục bằng '(thường thấp hơn 5 °C…)' ở trang 531."))

    # ---- printed p.531: interpretation of Table 18.4, the te time,
    # inverse-time devices, then Fig. 18.17 and its caption Notes.
    b.append(p("(thường thấp hơn 5 °C so với giới hạn của cấp, vì hầu hết các "
               "máy sẽ là T3 hoặc tốt hơn, nhưng khi stato có thể thực sự đạt "
               "300 °C thì lấy 10 °C thấp hơn, do phân loại nhiệt độ bề mặt "
               "thu được sẽ là T2)."))
    b.append(p("Bảng 18.4 cho thấy nhiệt độ tối đa mà vật liệu cách điện có "
               "thể đạt được trong stato của máy trong điều kiện ngắt, và nếu "
               "stato là yếu tố giới hạn thì điều này có nghĩa là phân loại "
               "nhiệt độ bề mặt T4 đối với các cấp cách điện A, E và B, nhưng "
               "là T3 đối với các cấp cách điện F và H. Trong những trường "
               "hợp này, cần cẩn thận bảo đảm thiết bị bảo vệ động cơ ngắt "
               "máy khỏi nguồn trước khi đạt đến nhiệt độ giới hạn (không "
               "phải mức tối đa của phân loại nhiệt độ bề mặt), vì nếu nhiệt "
               "độ máy vượt quá mức đó, độ tin cậy bị suy giảm và các lỗi có "
               "khả năng gây cháy trở nên không thể chấp nhận được. Điều này "
               "cũng đúng trong vận hành bình thường, nơi nhiệt độ làm việc "
               "liên tục của stato máy không được vượt quá mức tối đa quy "
               "định trong Bảng 18.4."))
    b.append(p("Hầu hết các máy, đặc biệt là loại nhỏ được dùng rộng rãi trong "
               "công nghiệp, không có cảm biến nhiệt nhúng trong stato mà thay "
               "vào đó được nhà sản xuất cho một thời gian tₑ. Thời gian này "
               "xác định thời gian máy cần để đạt đến nhiệt độ giới hạn khi "
               "được cấp dòng khởi động với rô-to bị kẹt. Giá trị này có dạng "
               "một đường cong cho thấy thời gian tₑ tối đa cho phép ứng với "
               "các tỷ lệ khác nhau giữa dòng khởi động (Iₐ) và dòng làm việc "
               "tối đa khi có tải (Iₙ) (xem Hình 18.17), và cho phép người sử "
               "dụng bảo đảm các cơ chế bảo vệ thỏa mãn đường cong này bằng "
               "cách ngắt nguồn điện của máy trước khi đạt đến các nhiệt độ "
               "bên trong đó. Tất cả các nhiệt độ bên trong của máy đều đã "
               "được tính đến khi xác định thời gian tₑ."))
    b.append(p("Các máy sử dụng chức năng này để điều khiển việc ngắt thường "
               "được bảo vệ bằng các thiết bị bảo vệ trễ nghịch thời gian "
               "được đối chiếu với thời gian tₑ, sao cho việc cắt điện xảy ra "
               "trước thời gian tₑ quy định trong đường cong ứng với tỷ lệ "
               "Iₐ/Iₙ đạt được trong lắp đặt cụ thể."))
    b.append(fig(17, F.fig_f1817()))
    b.append(note("<b>Đặc điểm của nguyên bản: chú thích Hình 18.17.</b> Bản "
                  "in viết '5s' không có dấu cách, dùng dấu gạch nối trong "
                  "'3–8' và không có dấu chấm cuối; câu 'Thus Iₐ/Iₙ of >8 is "
                  "not permitted' được giữ nguyên. Hai nhãn trong hình '(Note "
                  "2)' và 'Note 1' chỉ có trong bản vẽ, không có trong lớp "
                  "OCR."))

    # ---- printed p.532: inverse-time overload protection, 80 per cent
    # nominal tripping times, single phasing and the 'Thus If' quirk.
    b.append(p("Các thiết bị bảo vệ dùng cho mục đích này thường có dạng "
               "thiết bị bảo vệ quá tải trễ nghịch thời gian, được yêu cầu "
               "ngắt trong các khung thời gian đã xác định sơ bộ trong chương "
               "này (tức là, dù không hoạt động trong vòng hai giờ ở dòng quá "
               "tải 105 phần trăm, chúng phải hoạt động trong vòng hai giờ ở "
               "các dòng quá tải vượt quá 120 phần trăm). Ngoài ra, khi dùng "
               "cho các máy an toàn tăng cường, các thiết bị này phải cách ly "
               "máy trong thời gian tₑ quy định cho dòng khởi động đạt được "
               "trong từng trường hợp cụ thể. Mặc dù thời gian ngắt của các "
               "thiết bị này thay đổi theo dòng quá tải, người ta khuyến "
               "nghị rằng đường cong ngắt về cơ bản phải tiệm cận càng gần "
               "mức trên 105 phần trăm dòng làm việc tối đa (dòng tải đầy) "
               "càng tốt, cho thời gian ngắt gần với thời gian tₑ trong mọi "
               "trường hợp như vậy."))
    b.append(p("Nên chọn các thiết bị bảo vệ quá tải có thời gian ngắt danh "
               "định bằng 80 phần trăm thời gian tₑ để tính đến các sai số và "
               "độ trôi xảy ra trong quá trình sử dụng."))
    b.append(p("Các thiết bị bảo vệ quá tải nên giám sát cả ba pha của máy ba "
               "pha và bảo vệ chống mất pha (trong đó một pha của máy bị hở "
               "mạch), vì dù trong trường hợp stato nối hình sao máy sẽ dừng, "
               "dòng chạy sau đó lại nhỏ hơn tổng dòng khi cả ba pha được "
               "nối, điều này có thể gây ra sự cố ngắt. Có một vấn đề đặc "
               "biệt đối với máy ba pha nối tam giác trong trường hợp này: "
               "nếu một pha hở mạch, máy có thể tiếp tục quay và thậm chí "
               "được khởi động lại, khác với trường hợp máy nối hình sao "
               "tương ứng. Để khắc phục điều này và bảo đảm máy được cách ly "
               "trước khi đạt đến nhiệt độ giới hạn trong điều kiện mất pha "
               "ở máy nối tam giác, thường chỉ cần bổ sung bảo đảm thiết bị "
               "bảo vệ ngắt trong thời gian tₑ tạo ra bởi tỷ lệ dòng sử dụng "
               "giá trị 0.87 Iₐ thay vì chính Iₐ. Một lần nữa, nên dùng giá "
               "trị danh định 80 phần trăm để lựa chọn thiết bị."))
    b.append(note("<b>Đặc điểm của nguyên bản: '0.87 Iₐ'.</b> Chữ 'a' là chỉ "
                  "số dưới thật trong Iₐ (lớp OCR đọc nhầm thành 'I,'); giữ "
                  "nguyên dạng chỉ số dưới."))
    b.append(p("Những điều trên giả định máy đang ở nhiệt độ làm việc tối đa "
               "cho phép khi xảy ra quá tải hoặc sự cố, và bảo vệ quá tải ở "
               "trạng thái sẽ xảy ra nếu các điều kiện làm việc đó hiện diện. "
               "Như vậy, nếu đã xảy ra một sự cố trước đó và máy không có đủ "
               "thời gian nguội về nhiệt độ làm việc tối đa cho phép trước "
               "khi được khởi động lại, thì loại thiết bị bảo vệ này có thể "
               "không cung cấp được sự bảo vệ cần thiết. Trong những trường "
               "hợp như vậy, cách bảo vệ động cơ này không được chấp nhận, "
               "và các máy được lắp đặt nơi tình huống này xảy ra do bắt "
               "buộc hoặc do vô tình không được bảo vệ theo cách này. Chúng "
               "phải có cảm biến nhiệt nhúng trong stato để việc cách ly "
               "được điều khiển theo độ tăng nhiệt và xảy ra trước khi nhiệt "
               "độ stato tăng tới giá trị làm động cơ vượt quá cấp nhiệt độ "
               "của nó, hoặc các giá trị nhiệt độ làm việc tối đa của stato "
               "hoặc rô-to. Các thiết bị này thường là thermistor."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'Thus If'.</b> Chữ 'If' được "
                  "viết hoa sau 'Thus' như in."))
    b.append(p("Tất cả các máy tiêu thụ dòng lớn hơn dòng làm việc tải đầy "
               "trong lúc khởi động và có khả năng ngắt trong lúc khởi động "
               "nếu thời gian khởi động quá dài. Thường thì không có vấn đề "
               "gì nếu thời gian khởi động ngắn hơn thời gian tₑ và, trong "
               "hầu hết các trường hợp, khi thời gian đó"))
    b.append(note("<b>Tiếp nối giữa các trang in 532–533.</b> Câu '…trong hầu "
                  "hết các trường hợp, khi thời gian đó' ở trang 532 tiếp "
                  "tục bằng 'ngắn hơn 1.7 lần thời gian tₑ.' ở trang 533."))

    # ---- printed p.533: long starting times, invertors, then 18.4.3-18.4.5.
    b.append(p("ngắn hơn 1.7 lần thời gian tₑ. Điều này là do máy nguội khi "
               "khởi động và cần nhiều nhiệt hơn. Ngoài ra, dòng giảm khi "
               "tốc độ tăng, và điều này tạo ra thời gian ngắt từ trạng thái "
               "nguội dài hơn cho thiết bị bảo vệ. Tuy nhiên, nếu thời gian "
               "khởi động vượt quá thời gian tₑ hơn 1.7 lần thì một lần nữa "
               "cần dùng cảm biến nhiệt trong cuộn dây để điều khiển ngắt, "
               "sao cho có thể khởi động được."))
    b.append(p("Nói chung, khi khởi động nặng (ở tải đầy) hoặc chu kỳ làm "
               "việc–nghỉ là điều thường xuyên, luôn luôn ưu tiên dùng cảm "
               "biến nhiệt trong cuộn dây để điều khiển ngắt hơn là dùng các "
               "thiết bị sử dụng thời gian tₑ."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'in winding'.</b> Cụm 'in "
                  "winding' xuất hiện ở cả hai đoạn và được giữ nguyên dù "
                  "nghe bất thường; bản dịch tiếng Việt theo ý nghĩa đúng."))
    b.append(p("Đôi khi máy an toàn tăng cường được cấp từ các thiết bị biến "
               "tần để cho phép vận hành tốc độ thay đổi. Khác với động cơ "
               "chống cháy, an toàn trong trường hợp này đạt được bằng cách "
               "kiểm soát các yếu tố như nhiệt độ trong chính động cơ, và vì "
               "dạng sóng của biến tần thay đổi dẫn đến tản nhiệt thay đổi "
               "trong máy, an toàn chỉ có thể được bảo đảm nếu hiệu năng của "
               "sự kết hợp giữa động cơ và biến tần đã được biết. Do đó, máy "
               "an toàn tăng cường chỉ có thể dùng với các biến tần mà chúng "
               "đã được thử nghiệm như một tổ hợp và được chứng minh là đáp "
               "ứng các yêu cầu an toàn tăng cường."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'invertor'.</b> Bản in dùng "
                  "'invertor'/'invertors' (không phải 'inverter'/'inverters'); "
                  "giữ nguyên như in."))
    b.append(h4("18.4.3 Thiết bị Type ‘N’", "18.4.3 Type ‘N’ apparatus"))
    b.append(p("Các lắp đặt như vậy được đề cập trong BS 5345, Phần 7³. Do "
               "rủi ro hiện diện của khí quyển nổ thấp hơn, yêu cầu lắp đặt "
               "ít nghiêm ngặt hơn so với các khái niệm bảo vệ khác và về cơ "
               "bản là những yêu cầu cần có trong một tình huống công nghiệp "
               "bình thường. Tuy nhiên, cần chú ý đến vị trí và đầu kết thúc "
               "của cáp để giảm thiểu nguy cơ phát tia lửa do hư hỏng hoặc "
               "thao tác nối kém, và cần cẩn thận bảo đảm tính nguyên vẹn của "
               "vỏ được duy trì sau khi cáp đi qua các đầu nối cáp và ống "
               "dẫn."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'Part 7³'.</b> Chữ '3' là số "
                  "tham chiếu dạng chỉ số trên, như in."))
    b.append(h4("18.4.4 Các loại bảo vệ khác",
                "18.4.4 Other types of protection"))
    b.append(p("Việc lắp đặt các loại thiết bị được bảo vệ khác được đề cập "
               "trong các phần khác của BS 5345 và, đối với bụi, trong BS "
               "6467⁴. Có rất ít điểm khác biệt so với yêu cầu lắp đặt chung "
               "nhưng nên tham khảo các Tiêu chuẩn đó trong mọi trường hợp."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'BS 6467⁴'.</b> Chữ '4' là số "
                  "tham chiếu dạng chỉ số trên, như in."))
    b.append(h4("18.4.5 Các vấn đề đặc biệt", "18.4.5 Particular problems"))
    b.append(p("Trong một số trường hợp cần duy trì thiết bị điện đang vận "
               "hành, vì việc ngắt thiết bị sẽ dẫn đến trực tiếp hoặc gián "
               "tiếp một nguy hiểm phi điện, chẳng hạn như nguy cơ ngộ độc "
               "hoặc thảm họa. Trong những tình huống như vậy có thể lập luận "
               "rằng không được phép ngắt điện ngay cả khi bảo vệ của thiết "
               "bị bị hỏng. Đây là một vấn đề khó giải quyết, vì bằng cách "
               "giữ thiết bị có điện người ta chỉ đơn giản thay thế một rủi "
               "ro bằng một rủi ro khác. Thiết kế của"))
    b.append(note("<b>Đặc điểm của nguyên bản: 'nonelectrical'.</b> Viết liền "
                  "một từ như in; bản dịch tiếng Việt theo ý nghĩa 'nguy hiểm "
                  "phi điện'."))
    b.append(note("<b>Tiếp nối giữa các trang in 533–534.</b> Câu '…Thiết kế "
                  "của' ở trang 533 tiếp tục bằng 'quá trình phải bảo đảm…' ở "
                  "trang 534."))

    # ---- printed p.534: the three zone subheadings and section 18.5.
    b.append(p("quá trình phải bảo đảm không để xảy ra tình huống đó, vì nguy "
               "cơ của một vụ nổ lớn (như vụ đã xảy ra tại Flixborough) cũng "
               "không thể chấp nhận được như rủi ro phát thải lớn một hóa "
               "chất độc hại. Vấn đề nên được tiếp cận theo hướng sau."))
    b.append(h4("Vùng 0 và 20", "Zone 0 and 20"))
    b.append(p("Không có trường hợp nào có thể biện minh cho việc giữ có điện "
               "một lắp đặt điện đã trở nên có khả năng gây cháy. Điều này "
               "thường không phải là vấn đề vì chỉ an toàn nội tại được dùng "
               "trong Vùng 0 và 20, nhưng nó có thể liên quan trong một số "
               "trường hợp đặc biệt."))
    b.append(h4("Vùng 1 và 21", "Zone 1 and 21"))
    b.append(p("Có rủi ro thấp hơn về sự hiện diện của khí quyển nổ và, như "
               "kết quả, có thể nới lỏng cách tiếp cận. Tuy nhiên, vẫn không "
               "được chấp nhận để thiết bị được bảo vệ tiếp tục có điện sau "
               "khi nó trở nên có khả năng gây cháy nếu sự phát thải khí quyển "
               "nổ là kết quả của cùng một sự cố; nhưng nếu hai sự việc riêng "
               "biệt thì có thể giữ thiết bị vận hành nếu một báo động ngay "
               "lập tức được phát ra và có một kế hoạch hành động được mô tả "
               "rõ ràng để loại bỏ vật liệu nguy hiểm và sau đó ngắt điện "
               "thiết bị ngay khi có báo động đó. Cách tiếp cận này vẫn có "
               "mức độ tin cậy thấp hơn mức thường được chấp nhận và chỉ có "
               "thể viện dẫn khi thiết kế không thể loại trừ một tình huống "
               "như vậy, và khi hoạt động có thể được biện minh đầy đủ ngay "
               "cả trong những hoàn cảnh đó. Chỉ riêng lý do thương mại không "
               "được kỳ vọng là đủ."))
    b.append(h4("Vùng 2 và 22", "Zone 2 and 22"))
    b.append(p("Cách tiếp cận ở đây nên giống như ở Vùng 1 và 21."))
    b.append(h3("18.5 Băng gia nhiệt", "18.5 Heating tapes"))
    b.append(p("Băng gia nhiệt (dây dẫn điện dùng để gia nhiệt điện trở) và "
               "bộ gia nhiệt dạng hũ được dùng rộng rãi ở những nơi có thể "
               "xuất hiện khí quyển nổ. Các thiết bị này cần có một loại bảo "
               "vệ phù hợp với khu vực nơi chúng được lắp đặt. Các yêu cầu "
               "về thiết kế của các đơn vị/cáp gia nhiệt điện, thiết kế hệ "
               "thống và lắp đặt của chúng được đưa ra trong BS 6351¹³ và "
               "cần đọc kỹ Tiêu chuẩn này trước khi lắp đặt bất kỳ hệ thống "
               "gia nhiệt điện nào. Xét riêng về các khu vực nguy hiểm, các "
               "khuyến nghị sau đây sẽ bảo đảm một lắp đặt phù hợp (kết hợp "
               "với BS 6351¹³)."))
    b.append(note("<b>Đặc điểm của nguyên bản: từ bị thiếu.</b> Bản in viết "
                  "'electrical heating units/cables their system design and "
                  "installation' — thiếu từ nối sau 'cables'. Không sửa thầm "
                  "lặng; bản dịch tiếng Việt theo ý nghĩa đúng. Chỉ số trên "
                  "¹³ xuất hiện hai lần trong 'BS 6351¹³'."))

    # ---- printed p.535: all nine numbered heating-tape recommendations.
    b.append(ol([
        "Tất cả các thiết bị gia nhiệt nên được lựa chọn có khái niệm bảo vệ "
        "phù hợp với Vùng rủi ro của chúng theo BS 5345³ hoặc BS 6467⁴, để "
        "bảo đảm chúng phù hợp với rủi ro nổ liên quan.",
        "Bộ gia nhiệt dạng hũ, chẳng hạn như loại dùng trong máy điện, và các "
        "thiết bị tương tự để ngăn ngưng tụ hơi nên là một phần của chính "
        "thiết bị hoặc, nếu không thể, thì không được ảnh hưởng bất lợi đến "
        "bảo vệ của thiết bị đó. Cần đặc biệt cẩn thận về việc cách ly điện "
        "để bảo trì, bảo đảm bộ gia nhiệt cũng được cách ly bên cạnh thiết "
        "bị, nhất là vì bộ gia nhiệt có thể cần được cấp điện khi thiết bị "
        "không sử dụng.",
        "Không được áp dụng gia nhiệt bề mặt điện nào trong Vùng 0 hoặc 20.",
        "Khi gia nhiệt bề mặt điện dù thuộc loại nào được dùng trong các khu "
        "vực nguy hiểm, nó phải được phân loại nhiệt độ, có tính đến nhiệt độ "
        "tối đa cần đạt được của phần tử được gia nhiệt (ví dụ, ống), vì bộ "
        "gia nhiệt sẽ đạt nhiệt độ cao hơn nhiệt độ đó.",
        "Phân loại nhiệt độ bề mặt phải luôn được bảo đảm bằng các cơ cấu "
        "ngắt quá nhiệt tách biệt với bất kỳ phần tử điều khiển nhiệt độ nào. "
        "Điều này đúng ngay cả với các băng gia nhiệt gọi là tự giới hạn.",
        "Không nên lắp cáp và băng gia nhiệt vào các vật thường xuyên tháo ra "
        "để bảo trì, và trong những trường hợp đó nên dùng bộ gia nhiệt dạng "
        "hũ trong các gá định vị khi cần gia nhiệt, để bảo đảm các điều kiện "
        "thiết kế có thể được lặp lại thường xuyên.",
        "Cáp và băng gia nhiệt dùng trong Vùng 1 hoặc 21 phải luôn có vỏ bọc "
        "kim loại hoặc bện kim loại để bảo đảm ngắt nhanh khi xảy ra sự cố, "
        "và vỏ bọc hoặc lớp bện kim loại phải được cách điện khỏi bất kỳ bộ "
        "phận kim loại không được cách điện nào như đối với giáp bọc cáp. Dù "
        "lớp phủ kim loại hoặc bện không cần thiết trong Vùng 2 hoặc 22, bảo "
        "vệ chạm đất phải có loại giống như đối với Vùng 1.",
        "Các đơn vị và cáp gia nhiệt trong tất cả các khu vực nguy hiểm phải "
        "được lắp bảo vệ chạm đất nhạy có giá trị định mức ít nhất 300 mA và "
        "tốt nhất là 30 mA. Bảo vệ này cần hoạt động trong vòng 5 giây tại "
        "điểm làm việc định mức của nó (300 mA hoặc 30 mA), nhưng trong 0.15 "
        "giây ở 5 lần giá trị đó. Mặc dù các thiết bị bảo vệ có dòng hoạt "
        "động lớn hơn 30 mA được phép dùng, nên tuân thủ mức 30 mA trừ khi nó "
        "dẫn đến mức ngắt không mong muốn không thể chấp nhận và việc thiết "
        "kế lại hệ thống không thể giải quyết vấn đề đó. Chỉ được tăng dòng "
        "hoạt động đến mức vừa đủ để giải quyết vấn đề này, và trong mọi "
        "trường hợp mức tăng không được vượt quá 300 mA. Phải thừa nhận rằng "
        "ngay cả các lỗi chạm đất dòng thấp cũng có thể tạo ra tia lửa có "
        "khả năng gây cháy, do đó mức dòng và thời gian của chúng nên càng "
        "thấp càng tốt, với các con số ở đây được coi là giá trị tối đa.",
        "Ngoài các thiết bị bảo vệ hạn chế nhiệt độ và thiết bị bảo vệ chạm "
        "đất, các phần tử gia nhiệt và băng gia nhiệt phải luôn có bảo vệ quá "
        "dòng bằng cầu chì hoặc thiết bị tương tự có dòng định mức càng gần "
        "với dòng làm việc tối đa của bộ gia nhiệt hoặc băng gia nhiệt càng "
        "tốt.",
    ]))
    b.append(note("<b>Đặc điểm của nguyên bản: chín khuyến nghị.</b> Các mục "
                  "được đánh số 1–9 như in; 'BS 5345³' và 'BS 6467⁴' mang chỉ "
                  "số trên; 'position defining jigs' và 'armouring' giữ "
                  "chính tả như in; các giá trị '300 mA' và '30 mA' có dấu "
                  "cách trước 'mA' (lớp OCR gộp lại thành '300mA')."))
    return "".join(b)


def body_en():
    b = []

    # ---- printed p.530: tail of the section 18.4.2 rotating-machines
    # paragraph, the 300 degC limit and Table 18.4 with its two Notes.
    b.append(p("constructional requirements (e.g., the running stator/rotor "
               "clearances required to give the necessary low likelihood of "
               "stator/rotor clashes) mean that the machine will have greater "
               "losses, generate more heat, and be less efficient."))
    b.append(note("<b>Continuation across printed pp. 529–530.</b> The "
                  "rotating-machines paragraph opened on printed p.529 "
                  "(module D) continues here with 'constructional "
                  "requirements…'. No sentence is lost."))
    b.append(p("In general a rotor temperature of more than 300°C is not "
               "permissible for an increased safety machine because the rotor "
               "stability will deteriorate above this temperature. Therefore, "
               "in practice most increased safety motors will have a "
               "temperature classification of T2 or better. In addition the "
               "temperature limitations on such motors will have further "
               "limitations because of the limit on operating temperature of "
               "the stator insulation which is generally imposed by the "
               "temperature class of the insulation. This must not be exceeded "
               "as the insulation would deteriorate at higher temperatures "
               "causing fault liability to increase unacceptably. The limiting "
               "temperatures for the various grades of insulation are higher "
               "during the protection operating period in the shut-down cycle "
               "than in normal operation and Table 18.4 shows this "
               "relationship."))
    b.append(note("<b>Source quirk: '300°C'.</b> Printed p.530 writes '300°C' "
                  "with no space before °C in both places, while printed p.531 "
                  "writes '5 °C', '300 °C' and '10 °C' with spaces. Each page "
                  "is kept as printed."))
    b.append(table(T3.HEAD184_EN, T3.ROWS184_EN, T3.CAPTION184_EN))
    b.append(note(T3.NOTE184_EN))
    b.append(note("<b>Source quirks in Table 18.4.</b> The first pair of rows "
                  "uses lowercase '– rated service' / '– during shut-down', "
                  "the second pair capitalised '– Rated service' / '– During "
                  "shut-down'; Note 2 prints 'eg.,' and leaves the parenthesis "
                  "after 'shut-down.' unclosed. All as printed."))
    b.append(p("The protection devices for the machine must therefore ensure "
               "that the machine is isolated from its electrical supplies "
               "before: the maximum operating temperature of its rotor is "
               "exceeded (normally 300°C); and the maximum operating "
               "temperature of its stator insulation in the shut-down "
               "condition is exceeded (see Table 18.4); and before any part of "
               "the machine exceeds the maximum temperature permitted for its "
               "surface temperature"))
    b.append(note("<b>Continuation across printed pp. 530–531.</b> '…before "
                  "any part of the machine exceeds the maximum temperature "
                  "permitted for its surface temperature' on p.530 continues "
                  "with 'classification (normally 5 °C less…' on p.531."))

    # ---- printed p.531: interpretation of Table 18.4, the te time,
    # inverse-time devices, then Fig. 18.17 and its caption Notes.
    b.append(p("classification (normally 5 °C less than the class limit as "
               "nearly all machines will be T3 or better, but where the stator "
               "can actually reach 300 °C, 10 °C as the resultant surface "
               "temperature classification will be T2)."))
    b.append(p("Table 18.4 indicates the maximum temperature which insulation "
               "may reach in the machine stator during shut-down conditions, "
               "and if the stator is the limiting feature this will mean a "
               "surface temperature classification of T4 for insulation "
               "classes A, E and B, but T3 for insulation classes F and H. In "
               "these cases, care is necessary to ensure that the motor "
               "protection clears the machine from the supply before the "
               "limiting temperature (not the surface temperature "
               "classification maximum) is reached because if the machine "
               "temperature exceeds this the reliability is prejudiced and "
               "ignition-capable faults become unacceptably likely. This is "
               "also true of normal operation where the continuous operating "
               "temperature of the machine stator must not exceed the maximum "
               "specified in Table 18.4."))
    b.append(p("The majority of machines, particularly of the smaller type "
               "widely used in industry, do not have embedded thermal "
               "detectors in their stators and instead are given a tₑ time by "
               "the manufacturer. This will define the time taken for the "
               "machine to reach its limiting temperature when fed with its "
               "starting current with a locked rotor. This takes the form of "
               "a curve showing the maximum permissible tₑ time for varying "
               "ratios of starting current (Iₐ) to maximum on-load operating "
               "current (Iₙ) (see Fig. 18.17) and allows the user to ensure "
               "that the protection mechanisms satisfy this curve by isolating "
               "the electrical supplies to the machine before these internal "
               "temperatures are reached. All of the internal temperatures in "
               "the machine will have been taken into account in the "
               "determination of tₑ time."))
    b.append(p("Machines which utilize this function to control isolation are "
               "normally protected by using inverse time delay protective "
               "devices matched to the tₑ time so that disconnection will "
               "occur before the defined tₑ time specified in the curve for "
               "the Iₐ/Iₙ ratio achieved in the particular installation."))
    b.append(fig(17, F.fig_f1817()))
    b.append(note("<b>Source quirks in the Fig. 18.17 caption.</b> The print "
                  "has '5s' with no space, the en dash in '3–8' and no final "
                  "full stop; 'Thus Iₐ/Iₙ of >8 is not permitted' is kept "
                  "verbatim. The in-image labels '(Note 2)' and 'Note 1' "
                  "appear only in the artwork, not in the OCR layer."))

    # ---- printed p.532: inverse-time overload protection, 80 per cent
    # nominal tripping times, single phasing and the 'Thus If' quirk.
    b.append(p("The protective devices for this use normally take the form of "
               "inverse time delay overload protective devices which are "
               "required to clear in time frames defined earlier in this "
               "chapter (i.e., while not operating within two hours at an "
               "overload current of 105 per cent they must operate within two "
               "hours at overload currents in excess of 120 per cent). In "
               "addition, these devices, when used for increased safety "
               "machines, must isolate the machine within the tₑ time "
               "specified for the starting current achieved in the particular "
               "situation. Although the tripping time of such devices will "
               "vary in respect of overload current it is recommended that "
               "the tripping curve is essentially asymptotic as near above "
               "105 per cent maximum operating current (full load current) as "
               "possible, giving tripping times close to the tₑ time in all "
               "such circumstances."))
    b.append(p("Overload protection devices which have nominal tripping times "
               "of 80 per cent of the tₑ time should be chosen to allow for "
               "tolerances and drifts which occur in service."))
    b.append(p("Overload protection devices should monitor all three phases of "
               "a three-phase machine and protect against single phasing "
               "(where one phase of the machine becomes open circuit) as, "
               "although in the case of star-connected stators the machine "
               "will stop, the current which then flows will in total be less "
               "than if all three phases were connected, which could "
               "otherwise cause tripping problems. There is a particular "
               "problem with delta-connected three-phase machines in this "
               "regard in that, if one-phase open circuits, the machine may "
               "continue to rotate and may even be restarted unlike the "
               "situation in the case of its star-connected counterpart. To "
               "overcome this and ensure that the machine is isolated before "
               "limiting temperatures are reached in phase-failure conditions "
               "in delta-connected machines (single phasing) it is normally "
               "sufficient to additionally ensure that the protection device "
               "will clear within the tₑ time produced by a current ratio "
               "using a figure of 0.87 Iₐ instead of Iₐ itself. Again a nominal "
               "figure of 80 per cent should be used for device selection."))
    b.append(note("<b>Source quirk: '0.87 Iₐ'.</b> The 'a' is a true subscript "
                  "in Iₐ (the OCR misreads it); it is kept as a subscript."))
    b.append(p("The foregoing assumes that the machine is at maximum "
               "permissible operating temperature when the overload or "
               "failure occurs, and the overload protection is in the "
               "condition which would occur if those machine operating "
               "conditions existed. Thus If a previous failure had occurred "
               "and the machine had not had sufficient time to cool to the "
               "maximum permissible operating temperature before being "
               "restarted, this type of protection device may not afford the "
               "necessary protection. In such cases this type of motor "
               "protection is not acceptable and machines installed where "
               "this situation occurs by necessity or accidentally should not "
               "be protected in this way. They should have embedded "
               "temperature sensors in the stator so that isolation is "
               "controlled by temperature rise and occurs before the stator "
               "temperature rises to a value which would mean that the motor "
               "exceeded its temperature classification, or the maximum "
               "operating temperature values for its stator or rotor. These "
               "devices are normally thermistors."))
    b.append(note("<b>Source quirk: 'Thus If'.</b> The capital 'If' after "
                  "'Thus' is as printed."))
    b.append(p("All machines consume larger currents than their full load "
               "operating current during starting and there is the "
               "possibility of tripping during starting if the starting time "
               "is too long. There is normally no problem if the starting time "
               "is shorter than the tₑ time and, in most cases, where it"))
    b.append(note("<b>Continuation across printed pp. 532–533.</b> '…in most "
                  "cases, where it' on p.532 continues with 'is shorter than "
                  "1.7 times the tₑ time.' on p.533."))

    # ---- printed p.533: long starting times, invertors, then 18.4.3-18.4.5.
    b.append(p("is shorter than 1.7 times the tₑ time. This is because the "
               "machine is cold when it starts and more heating is necessary. "
               "In addition, the current falls as speed increases and this "
               "produces a longer tripping time from cold for the protective "
               "device. If, however, the starting time exceeds the tₑ time by "
               "more than 1.7 it will again be necessary, in winding, to use "
               "temperature sensors to control tripping so that starting can "
               "be achieved."))
    b.append(p("In general terms, where arduous (on full load) starting or "
               "duty cycling are the norm, it is always preferable in winding "
               "to use temperature sensors to control tripping in preference "
               "to devices which utilize tₑ time."))
    b.append(note("<b>Source quirk: 'in winding'.</b> The phrase 'in winding' "
                  "appears in both paragraphs and is kept as printed; the "
                  "Vietnamese translation follows the intended meaning."))
    b.append(p("Increased safety machines are sometimes fed from invertor "
               "devices to allow variable speed operation. Unlike flameproof "
               "motors, safety in this case is achieved by the control of such "
               "things as temperatures in the motors themselves, and because "
               "the waveforms of invertors vary giving variable heat "
               "dissipation in the machine, safety can only be guaranteed if "
               "the performance of the combination of motor and invertor is "
               "known. Thus increased safety machines can only be used with "
               "invertors with which they have been tested as a combination "
               "and shown to satisfy increased safety requirements."))
    b.append(note("<b>Source quirk: 'invertor'.</b> The print uses "
                  "'invertor'/'invertors', not 'inverter'/'inverters'; kept as "
                  "printed."))
    b.append(h4("18.4.3 Type ‘N’ apparatus", "18.4.3 Type ‘N’ apparatus"))
    b.append(p("Such installations are covered in BS 5345, Part 7³. Because "
               "of the lower risk of the presence of an explosive atmosphere, "
               "installation requirements are less onerous than those for "
               "other protection concepts and are essentially those which "
               "would be required for a normal industrial situation. Attention "
               "needs to be paid, however, to location and termination of "
               "cables to minimize the risk of sparking due to damage or poor "
               "jointing procedures, and care needs to be taken to ensure that "
               "enclosure integrity is maintained after entry of cables via "
               "glands and conduits."))
    b.append(note("<b>Source quirk: 'Part 7³'.</b> The '3' is a superscript "
                  "reference numeral, as printed."))
    b.append(h4("18.4.4 Other types of protection",
                "18.4.4 Other types of protection"))
    b.append(p("Installation of other types of protected apparatus is covered "
               "in other parts of BS 5345 and, for dusts, in BS 6467⁴. There "
               "are few variations from general installation requirements but "
               "those Standards should be consulted in all cases."))
    b.append(note("<b>Source quirk: 'BS 6467⁴'.</b> The '4' is a superscript "
                  "reference numeral, as printed."))
    b.append(h4("18.4.5 Particular problems", "18.4.5 Particular problems"))
    b.append(p("In some cases there is a need to maintain electrical apparatus "
               "in operation as to isolate it would lead directly or "
               "indirectly to a nonelectrical danger, such as a poisoning risk "
               "or catastrophe. In such circumstances it may be argued that "
               "disconnection could not be permitted even if apparatus "
               "protection failed. This is a difficult problem to address as "
               "by leaving the apparatus energized one is merely substituting "
               "one risk for another. The design of the"))
    b.append(note("<b>Source quirk: 'nonelectrical'.</b> Printed as one word; "
                  "the Vietnamese translation follows the intended meaning."))
    b.append(note("<b>Continuation across printed pp. 533–534.</b> '…The "
                  "design of the' on p.533 continues with 'process should "
                  "ensure…' on p.534."))

    # ---- printed p.534: the three zone subheadings and section 18.5.
    b.append(p("process should ensure that such an eventuality does not occur "
               "as the danger of a major explosion (such as that occurring at "
               "Flixborough) is just as unacceptable as is the risk of a major "
               "release of a toxic chemical. The problem should be approached "
               "from the following direction."))
    b.append(h4("Zone 0 and 20", "Zone 0 and 20"))
    b.append(p("There is no circumstance where it can be justified to leave "
               "energized an electrical installation which has become ignition "
               "capable. This is normally not a problem as only intrinsic "
               "safety is used in Zone 0 and 20 but it may be relevant in some "
               "special circumstances."))
    b.append(h4("Zone 1 and 21", "Zone 1 and 21"))
    b.append(p("There is a reduced risk of the presence of an explosive "
               "atmosphere and, as a result, it may be possible to relax the "
               "approach. It is still not acceptable to have protected "
               "apparatus remain energized after it becomes ignition capable "
               "if the release of explosive atmosphere is a result of the same "
               "malfunction, but if the two are separate it is possible to "
               "leave the apparatus operational if an immediate alarm is "
               "sounded and there is a clearly detailed action plan to remove "
               "the hazardous material and then isolate the apparatus "
               "immediately on such an alarm. This approach is still of lower "
               "integrity than normally acceptable and can only be invoked "
               "where design cannot preclude such a situation, and where the "
               "operation can be fully justified even in these circumstances. "
               "Commercial justification alone is not expected to be "
               "sufficient."))
    b.append(h4("Zone 2 and 22", "Zone 2 and 22"))
    b.append(p("The approach here should be the same as in Zone 1 and 21."))
    b.append(h3("18.5 Heating tapes", "18.5 Heating tapes"))
    b.append(p("Heating tapes (electrical conductors which are used for "
               "resistance heating) and cartridge heaters are used widely in "
               "areas where explosive atmospheres may occur. These devices "
               "are required to have a type of protection appropriate to the "
               "area in which they are installed. The requirements for design "
               "of electrical heating units/cables their system design and "
               "installation are given in BS 6351¹³ and this Standard should "
               "be read in detail before any electric heating is installed. As "
               "far as hazardous areas are concerned the following "
               "recommendations will ensure a suitable installation (taken "
               "together with BS 6351¹³)."))
    b.append(note("<b>Source quirk: missing word.</b> The print reads "
                  "'electrical heating units/cables their system design and "
                  "installation' — the conjunction after 'cables' is absent. "
                  "It is not silently corrected; the superscript '¹³' appears "
                  "twice in 'BS 6351¹³'."))

    # ---- printed p.535: all nine numbered heating-tape recommendations.
    b.append(ol([
        "All heating devices should be selected as having a protection "
        "concept appropriate to their Zone of risk in accordance with BS "
        "5345³ or BS 6467⁴ to ensure that they are suitable for the risk of "
        "explosion involved.",
        "Cartridge heaters, such as those used in electrical machines, and "
        "similar devices to prevent condensation should form part of the "
        "apparatus itself or, if this is not possible, should not adversely "
        "affect the protection of such apparatus. Special care is necessary in "
        "respect of electrical isolation for maintenance to ensure the heater "
        "is isolated in addition to the apparatus, particularly as the heater "
        "may be required to be energized when the apparatus is not in use.",
        "No electrical surface heating should be applied in Zone 0 or 20.",
        "Where electrical surface heating of any type is used in hazardous "
        "areas it should be temperature classified, taking account of the "
        "maximum temperature required to be reached by the element which it "
        "is heating (e.g., pipe) as the heater will adopt a temperature higher "
        "than this.",
        "Surface temperature classification should always be guaranteed by "
        "over-temperature trips which are separate from any temperature "
        "control elements. This is true even with so-called self-limiting "
        "heating tapes.",
        "Heating cables and tapes should not be fitted to items which are "
        "removed regularly for maintenance, and cartridge heaters in position "
        "defining jigs should be used in such circumstances where heating is "
        "required to ensure that the design conditions can be regularly "
        "repeated.",
        "Heating cables and tapes used in Zone 1 or 21 should always be metal "
        "or braid sheathed to ensure rapid isolation in case of fault, and the "
        "metal sheath or braid should be insulated from any uninsulated "
        "metalwork as for cable armouring. While such metal or braid covering "
        "is not necessary in Zone 2 or 22, earth fault protection should be of "
        "the same type as for Zone 1.",
        "Heating units and cables in all hazardous areas should be fitted with "
        "sensitive earth fault protection which has a rating of at least 300 "
        "mA and preferably 30 mA. This protection needs to operate within 5 "
        "seconds at its rated operating point (300 mA or 30 mA) but at 0.15 "
        "seconds at 5 times this figure. While protective devices of greater "
        "than 30 mA operating currents are permitted, the 30 mA figure should "
        "be adhered to unless it results in an unacceptable level of nuisance "
        "tripping and re-design of the system cannot resolve that problem. "
        "Increases in operating current are only acceptable to a level which "
        "will remove this problem and in no case may the increase produce "
        "levels above 300 mA. It must be recognized that even low current "
        "earth faults may produce potentially ignition-capable sparking and "
        "thus their current level and duration should be as low as possible "
        "with the figures here considered as maxima.",
        "In addition to temperature limitation protective devices and earth "
        "fault protective devices, heating elements and tapes should always "
        "have overcurrent protection by fuses or similar devices whose rated "
        "current is as close to the maximum heater or heating tape operating "
        "current as possible.",
    ]))
    b.append(note("<b>Source quirks in the nine recommendations.</b> The items "
                  "are numbered 1–9 as printed; 'BS 5345³' and 'BS 6467⁴' "
                  "carry superscripts; 'position defining jigs' and "
                  "'armouring' keep the printed spellings; '300 mA' and '30 "
                  "mA' have a space before 'mA' (the OCR collapses them)."))
    return "".join(b)
