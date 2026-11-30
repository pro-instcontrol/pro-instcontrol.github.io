# -*- coding: utf-8 -*-
from hp_common import fig, note, p
import hpfig04 as F


def body_vi():
    b = []

    # ---- Cracking furnace (PDF p. 41) ----
    b.append(p("<b>Lò cracking</b>"))
    b.append(p("<b>Ứng dụng.</b> Gói điều khiển tiên tiến này hỗ trợ người vận hành "
               "trong việc khởi động và dừng các lò cracking của nhà máy ethylene. Gói "
               "giúp ổn định và tự động hóa các thao tác vốn đòi hỏi nhiều nhân công "
               "này, đồng thời giảm phát sinh hư hỏng cuộn gia nhiệt do các dao động "
               "về nhiệt độ và tốc độ nạp liệu trong các thao tác khởi động và dừng."))
    b.append(p("<b>Chiến lược điều khiển.</b> Các điều khiển khởi động và dừng hoạt "
               "động phối hợp với các điều khiển tiên tiến thông thường của lò nhiệt "
               "phân. Mỗi lò được trang bị một điều khiển tổng khởi động/dừng cùng một "
               "bảng mục tiêu tương ứng cho lưu lượng hydrocarbon, lưu lượng hơi nước, "
               "nhiệt độ đầu ra của lò, lưu lượng mercaptan và lưu lượng hơi nước xả "
               "tráng cho mỗi giai đoạn khởi động và dừng. Thường có ba hoặc bốn giai "
               "đoạn khởi động và ba hoặc bốn giai đoạn dừng cho mỗi lò."))
    b.append(p("Để sử dụng điều khiển, người vận hành chọn giai đoạn khởi động hoặc dừng "
               "cụ thể mà mình muốn khởi phát cho lò đang xét. Điều khiển tổng sau đó "
               "chọn các giá trị mặc định thích hợp từ bảng tương ứng cho các mục tiêu "
               "quá trình và tổng thời gian của giai đoạn. Người vận hành xem lại các "
               "mục tiêu đã chọn và có thể chấp nhận các giá trị mặc định hoặc nhập các "
               "giá trị khác khi thích hợp. Khi đã hài lòng với các mục tiêu cho giai "
               "đoạn vận hành cụ thể này, người vận hành kích hoạt điều khiển tổng. Điều "
               "khiển tổng sau đó đưa các giá trị đã được người vận hành xác nhận vào "
               "làm điểm đặt và kích hoạt các điều khiển này. Điều khiển tổng cũng tính "
               "toán các tốc độ dốc riêng lẻ cần thiết để hoàn thành giai đoạn vận hành "
               "này cho mỗi biến số vào cuối khoảng thời gian mong muốn, và cài đặt các "
               "tốc độ dốc đó vào các điều khiển dốc tương ứng. Tất nhiên, ứng dụng này "
               "chứa các kiểm tra hợp lệ rộng rãi để đảm bảo rằng các mục tiêu đã chọn "
               "nằm trong giới hạn vận hành bình thường của lò và của giai đoạn vận hành "
               "cụ thể."))
    b.append(p("<b>Kinh tế.</b> Tại một nhà máy ethylene có 10 lò, các điều khiển này "
               "đặc biệt hiệu quả trong việc giảm 50% yêu cầu về người vận hành và, "
               "đồng thời, kéo dài thời gian chạy của lò cracking từ 90 lên 120 ngày. "
               "Thời gian thu hồi vốn chỉ là vài tháng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được lắp đặt tại ba "
               "nhà máy ethylene, trên mỗi nhà máy có 15 lò cracking riêng biệt (thuộc "
               "bảy kiểu thiết kế khác nhau). Bộ lò cũ nhất đã hoạt động hiệu quả trong "
               "nhiều năm."))
    b.append(p("<b>Nhà phát triển/Đơn vị cấp phép.</b> C. F. Picou Associates, Inc., "
               "một công ty liên kết của GE Automation Services."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'fur-nace' và 'effec-tively') và dùng dải màu xanh tài trợ ở cuối "
                  "trang; bản dịch ghép lại các từ và bỏ qua dải màu này. Tiêu đề in "
                  "'Developer/Licensor' được giữ nguyên với tư cách là một mục duy nhất."))
    b.append(fig(5, F.fig_f045(), lang="vi"))

    # ---- Cracking furnace (PDF p. 42) ----
    b.append(p("<b>Lò cracking</b>"))
    b.append(p("<b>Ứng dụng.</b> SmartProcess® Furnace Optimizer kết hợp điều khiển "
               "dự báo dựa trên mô hình PredictPro (MPC) với các mô-đun điều khiển điều "
               "chỉnh tiên tiến và điều khiển cháy để tối ưu hóa hoạt động của các lò "
               "cracking olefin. Các trình tự khởi động, dừng và loại cốc của lò có thể "
               "được tự động hóa nhờ khả năng biểu đồ trình tự chức năng (SFC) tích hợp "
               "sẵn, giúp nhà máy vận hành trơn tru và nhất quán trong các giai đoạn "
               "chuyển tiếp. Một bộ tối ưu thời gian thực tùy chọn có thể được dùng để "
               "tính toán và đặt các mục tiêu điều khiển lò nhằm tối đa hóa lợi nhuận "
               "chung của nhà máy."))
    b.append(p("<b>Chiến lược.</b> Người vận hành hoặc một ứng dụng tối ưu hóa đặt "
               "mục tiêu tải tổng của lò và một tỷ lệ hơi nước, nhiệt độ đầu ra cuộn "
               "ống hoặc mục tiêu độ nghiêm trọng mong muốn. Các điều khiển được cấu "
               "hình để đạt được các mục tiêu sau:"))
    b.append(p("• Điều khiển tổng lượng liệu theo mục tiêu hoặc tối đa hóa khi mong muốn"))
    b.append(p("• Điều khiển theo nhiệt độ hoặc độ nghiêm trọng mong muốn"))
    b.append(p("• Cân bằng lưu lượng các nhánh để san bằng nhiệt độ đầu ra của từng nhánh"))
    b.append(p("• Điều chỉnh không khí đầu vào và cửa gió tản nhiệt để giảm thiểu không "
               "khí dư"))
    b.append(p("• Điều chỉnh lưu lượng hơi nước theo nhánh để điều khiển theo tỷ lệ hơi "
               "nước/HC mục tiêu"))
    b.append(p("• Vận hành trong mọi ràng buộc của lò."))
    b.append(p("Một bộ PredictPro MPC được dùng để điều chỉnh nhu cầu nhiên liệu và "
               "không khí cùng lưu lượng các nhánh sao cho đạt được các mục tiêu điều "
               "khiển. Các ràng buộc điển hình gồm giới hạn van và cửa gió, áp suất "
               "nhiên liệu, nhiệt độ lò, O2 khí thải, CO và áp suất gió tản. Các điều "
               "khiển cháy được bố trí để duy trì vận hành an toàn, nhưng liên tục "
               "hoạt động gần hơn với điểm hiệu suất tối đa của lò. Đối với các lò có "
               "máy phân tích dòng hiệu ứng trực tuyến, độ nghiêm trọng của lò được "
               "tính toán có thể dùng để đặt nhiệt độ đầu ra cuộn ống mục tiêu."))
    b.append(p("Các chức năng SFC tiêu chuẩn được cung cấp để khởi phát chu trình khởi "
               "động, dừng và loại cốc tự động của lò chỉ với một lần chạm nút. Các "
               "chức năng điều khiển này được triển khai trong các mô-đun hệ thống "
               "DeltaV, vốn vận hành, tạo dốc và giám sát trạng thái của quá trình."))
    b.append(p("Tùy chọn, tối ưu hóa thời gian thực có thể được dùng ở chế độ trực "
               "tuyến để đặt mục tiêu về liệu, độ nghiêm trọng và tỷ lệ hơi nước cho "
               "nhiều lò cracking. Bộ tối ưu dùng các mô hình nguyên lý đầu tiên kết "
               "hợp phương trình phản ứng động học và cơ học để dự báo danh sách sản "
               "phẩm thu hồi cho mỗi lò. Các mục tiêu gia nhiệt tối ưu được xác định "
               "để vận hành sát với giới hạn chung của nhà máy như máy nén khí "
               "cracking, hệ thống làm lạnh hoặc các ràng buộc tháp chưng cất."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Các mô-đun công nghệ khác nhau của công "
               "nghệ điều khiển quy trình tiên tiến và tối ưu thời gian thực SmartProcess "
               "Furnace đã được dùng tại sáu địa điểm olefin trên toàn thế giới."))
    b.append(p("<b>Lợi ích.</b> Ổn định độ nghiêm trọng của lò, cải thiện hiệu suất và "
               "tối đa hóa tốc độ nạp liệu có thể mang lại hơn $1 triệu mỗi năm cho một "
               "nhà máy olefin điển hình. Tối ưu hóa thời gian thực thường có thể cộng "
               "thêm $1 triệu hoặc hơn vào lợi ích hằng năm."))
    b.append(p("<b>Đơn vị cấp phép.</b> Emerson Process Management."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'Pre-dictPro', 'con-trols' và 'opti-mizer') và dùng dải màu xanh tài "
                  "trợ ở cuối trang; bản dịch ghép lại các từ và bỏ qua dải màu này. "
                  "Ký hiệu ® và các chữ viết tắt MPC, SFC, HC, CO, O2 được giữ nguyên "
                  "như trên trang in."))
    b.append(fig(6, F.fig_f046(), lang="vi"))

    # ---- Cracking furnace (PDF p. 43) ----
    b.append(p("<b>Lò cracking</b>"))
    b.append(p("<b>Ứng dụng.</b> Cân bằng nhánh bằng điều khiển tiên tiến thực hiện một "
               "trong những mục tiêu đã được khẳng định lâu dài của triết lý điều "
               "khiển quá trình: tối đa hóa hiệu năng của đơn vị trong khi vẫn nằm "
               "trong ràng buộc của từng nhánh. Trong ví dụ này, chiến lược cân bằng "
               "được áp dụng cho các lò cracking ethylene. Tổng lưu lượng liệu tới mỗi "
               "lò được xác định bởi các yếu tố bên ngoài. Hiệu năng của lò (chuyển "
               "hóa nguyên liệu hydrocarbon bão hòa thành olefin) bị giảm nếu việc gia "
               "nhiệt cho một trong các cuộn ống bị giới hạn bởi một ràng buộc giới "
               "hạn trên đang hoạt động. Chiến lược cân bằng cải thiện hiệu năng của "
               "đơn vị bằng cách điều chỉnh phân bổ liệu giữa các cuộn ống của mỗi lò, "
               "cố gắng đáp ứng điểm đặt chuyển hóa trong khi vận hành trong ranh giới "
               "ràng buộc. Kỹ thuật logic mờ được dùng để cân bằng cách tiếp cận của lò "
               "đối với các mục tiêu ràng buộc cạnh tranh."))
    b.append(p("<b>Chiến lược.</b> Chiến lược cân bằng có hai mục đích chính:"))
    b.append(p("1. Nếu bất kỳ biến ràng buộc nào sau đây đang vận hành quá gần điểm đặt "
               "cực đại của nó, hãy dịch chuyển phân bổ liệu để đưa biến đó ra xa điểm "
               "đặt trở lại:"))
    b.append(p("• Áp suất nhiên liệu đầu đốt"))
    b.append(p("• Độ mở van nhiên liệu"))
    b.append(p("• Áp suất đầu vào bộ trao đổi đường chuyền."))
    b.append(p("2. Nếu tất cả các biến ràng buộc nêu trên đều nằm đủ xa trong điểm đặt "
               "cực đại của chúng để thỏa mãn tiêu chí 1, hãy san bằng các biến sau:"))
    b.append(p("▸ Áp suất nhiên liệu đầu đốt"))
    b.append(p("▸ Áp suất đầu vào bộ trao đổi đường chuyền."))
    b.append(p("<b>Kinh tế.</b> Kinh nghiệm thực tế với kỹ thuật này cho thấy sản lượng "
               "của đơn vị được cải thiện khoảng 0.5% công suất danh định."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Kỹ thuật cân bằng nhánh này đã được "
               "triển khai trên 12 lò cracking ethylene. Kỹ thuật có thể được triển "
               "khai trên một hệ thống DCS hiện đại hoặc trong một máy chủ."))
    b.append(p("<b>Đơn vị cấp phép.</b> Yokogawa Corporation of America."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'hydro-carbon' và 'effec-tively') và dùng dải màu xanh tài trợ ở cuối "
                  "trang; bản dịch ghép lại các từ và bỏ qua dải màu này. Trang in dùng "
                  "dấu đầu dòng tròn cho danh sách thứ nhất và dấu đầu dòng tam giác cho "
                  "danh sách thứ hai trong mục Chiến lược; bản dịch phân biệt hai dấu "
                  "này bằng '•' và '▸'."))
    b.append(fig(7, F.fig_f047(), lang="vi"))

    # ---- Crude mix quality identification (PDF p. 44) ----
    b.append(p("<b>Nhận dạng chất lượng hỗn hợp dầu thô</b>"))
    b.append(p("<b>Ứng dụng.</b> Sử dụng quang phổ hồng ngoại gần (NIR) như một phòng "
               "thí nghiệm trực tuyến để cung cấp thông tin chất lượng thời gian thực "
               "cho các hệ thống điều khiển đa biến và tối ưu hóa của đơn vị chưng cất "
               "thô."))
    b.append(p("<b>Chiến lược.</b>"))
    b.append(p("• Phân tích liệu thô tại đầu ra thiết bị khử muối"))
    b.append(p("• Phân tích dòng phụ từ xăng chạy thẳng đến cặn dầu khí quyển"))
    b.append(p("• Xác định chất lượng dầu thô gồm đường cong TBP, trọng lượng riêng, "
               "ước tính % lưu huỳnh và hàm lượng kim loại."))
    b.append(p("<b>Kinh tế.</b>"))
    b.append(p("▸ Cải thiện hệ số vận hành của các chiến lược điều khiển tiên tiến nhờ "
               "phân tích tần số cao biến động chất lượng hỗn hợp dầu thô và điều chỉnh "
               "đón đầu điểm cắt"))
    b.append(p("▸ Giảm thời gian quá độ, thường là thời gian lưu giữ của thiết bị khử "
               "muối khi chuyển đổi dầu thô"))
    b.append(p("▸ Tăng thông lượng dầu thô"))
    b.append(p("▸ Giảm chi phí bảo trì máy phân tích trực tuyến."))
    b.append(p("<b>Các lắp đặt thương mại.</b> TOPNIR được dùng tại bảy nhà máy lọc dầu "
               "để điều khiển đơn vị chưng cất thô."))
    b.append(p("<b>Đơn vị cấp phép.</b> Technip France thay mặt Topnir Systems."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'labora-tory' và 'deter-minations') và dùng dải màu xanh tài trợ ở "
                  "cuối trang; bản dịch ghép lại các từ và bỏ qua dải màu này. Trang in "
                  "dùng dấu đầu dòng tròn cho mục Chiến lược và dấu đầu dòng tam giác "
                  "cho mục Kinh tế; bản dịch giữ nguyên sự phân biệt này bằng '•' và "
                  "'▸'. Các nhãn trong sơ đồ được thể hiện trong hình 8."))
    b.append(fig(8, F.fig_f048(), lang="vi"))

    # ---- Crude unit (PDF p. 45) ----
    b.append(p("<b>Đơn vị chưng cất thô</b>"))
    b.append(p("<b>Ứng dụng.</b> Tối ưu hóa vòng kín thời gian thực dùng Aspen Plus "
               "Optimizer và điều khiển ràng buộc đa biến dự báo dùng DMCplus nhằm tối "
               "đa hóa lợi nhuận của đơn vị chưng cất thô và chân không, bằng cách cho "
               "phép vận hành tại các ràng buộc tối ưu và giảm thiểu ảnh hưởng của các "
               "thay đổi dầu thô."))
    b.append(p("<b>Chiến lược.</b> Tối ưu hóa vòng kín thời gian thực của đơn vị chưng "
               "cất thô và chân không với Aspen Optimizer dùng các mô hình kỹ thuật "
               "nghiêm ngặt dạng phương trình mở của toàn bộ đơn vị, gồm hệ thống gia "
               "nhiệt sơ bộ, lò gia nhiệt, các tháp chưng cất nhẹ và tháp tách naphtha. "
               "Mô hình được hiệu chuẩn trước mỗi lần chạy tối ưu bằng dữ liệu nhà máy "
               "để tính thành phần liệu, hệ số truyền nhiệt, hiệu suất lò, v.v."))
    b.append(p("Mô hình cũng được dùng ngoại tuyến cho các nghiên cứu kỹ thuật về lựa "
               "chọn nguyên liệu hoặc nghiên cứu thiết kế, và để cập nhật các mô hình "
               "lập kế hoạch và lập lịch. Các điểm đặt tối ưu hóa gồm lưu lượng và "
               "nhiệt độ của đoạn gia nhiệt sơ bộ, tốc độ tuần hoàn hơi nóng, hơi nước "
               "tẩy, chất lượng sản phẩm, áp suất tháp và nhiệt độ đầu ra lò. Các điểm "
               "đặt của Aspen Plus Optimizer được tải tự động xuống bộ điều khiển "
               "DMCplus."))
    b.append(p("Một bộ điều khiển duy nhất cho các tháp chưng cất thô và chân không "
               "giúp giảm biến động chất lượng sản phẩm, tối đa hóa tốc độ nạp liệu và "
               "tăng sản lượng sản phẩm có giá trị hơn bằng cách vận hành sát các ràng "
               "buộc về lò gia nhiệt, ngập úng tháp và thủy lực. DMCplus ổn định vận "
               "hành của đơn vị chưng cất thô và giảm thiểu thời gian quá độ trong các "
               "lần chuyển đổi dầu thô nhờ phát hiện chuyển đổi động."))
    b.append(p("Điều này cung cấp tác động đón đầu trước khi lần chuyển đổi tới tháp. "
               "Thông tin phân tích dầu thô, nếu có, được đưa vào các mô hình động của "
               "DMCplus để giảm thiểu nhiễu loạn cùng với các biến đón đầu khác. Quy "
               "mô điển hình của một bộ điều khiển DMCplus cho đơn vị chưng cất thô và "
               "chân không là 25 biến độc lập và 50 biến được điều khiển, có thể tăng "
               "lên 50 biến độc lập và 100 biến được điều khiển đối với các đơn vị "
               "phức tạp hơn. Cân bằng nhánh lò gia nhiệt, các tháp chất nhẹ và tháp "
               "tách naphtha được điều khiển bằng các bộ điều khiển riêng. Tối ưu hóa "
               "cục bộ do chương trình bậc hai (QP) thực hiện, kết hợp với tối ưu hóa "
               "thời gian thực, đảm bảo đơn vị luôn vận hành tại các ràng buộc tối ưu."))
    b.append(p("Các chất lượng sản phẩm suy ra được triển khai bằng gói Aspen IQ. Gói "
               "máy khách/máy chủ linh hoạt hỗ trợ các mô hình FIR, tệp mô hình IQ (PLS "
               "tuyến tính, PLS mờ, mạng thần kinh lai), các mô hình nghiêm ngặt đã "
               "tuyến tính hóa, biểu thức đại số và mô hình xác thực cảm biến. Các mô "
               "hình Aspen IQ xử lý dữ liệu tương quan, ngoại suy, phân bố dữ liệu lịch "
               "sử và lựa chọn biến, từ đó giảm thiểu hiệu quả rủi ro của khách hàng "
               "đối với các mô hình suy diễn kém hiệu quả."))
    b.append(p("Xác thực và cập nhật máy phân tích cùng các kỹ thuật SQC để xác thực và "
               "cập nhật dữ liệu phòng thí nghiệm được tích hợp liền mạch vào gói Aspen "
               "IQ. Công nghệ xác thực cảm biến phát hiện lỗi ở đầu vào mô hình trực "
               "tuyến và thay thế chúng, nếu có thể, bằng các giá trị đại diện. Điều "
               "này cho phép mô hình suy diễn dự báo một giá trị khá chính xác ngay cả "
               "khi có lỗi cảm biến."))
    b.append(p("<b>Kinh tế.</b> Lợi ích $0.05–0.12/bbl đạt được nhờ tăng công suất, "
               "cải thiện thu hồi sản phẩm và tiết kiệm năng lượng. Thời gian thu hồi "
               "vốn của dự án ngắn hơn sáu tháng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> AspenTech đã lắp đặt hơn 70 ứng dụng "
               "điều khiển tiên tiến cho các đơn vị chưng cất thô và 10 hệ thống tối "
               "ưu hóa."))
    b.append(p("<b>Tài liệu tham khảo.</b> “Crude Distillation Unit Control: Minimizing "
               "the Impact of Crude Feedstock Changes,” 1999, European Refining "
               "Technology Conference; “Crude Distillation Unit Control. Improvement "
               "from Experience,” Aspen World 2001 Conference."))
    b.append(p("<b>Đơn vị cấp phép.</b> Aspen Technology, Inc."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'DMC-plus', 'vac-uum' và 'main-tenance') và dùng dải màu xanh tài "
                  "trợ ở cuối trang; bản dịch ghép lại các từ và bỏ qua dải màu này. "
                  "Trang in dùng cả hai tên 'Aspen Plus Optimizer' và 'Aspen Optimizer'; "
                  "cả hai được giữ nguyên. Tiêu đề hai tài liệu tham khảo và tên hội "
                  "nghị được giữ bằng nguyên ngữ."))

    # ---- Crude unit (PDF p. 46) ----
    b.append(p("<b>Đơn vị chưng cất thô</b>"))
    b.append(p("<b>Ứng dụng.</b> Các đơn vị chưng cất thô là ứng viên lý tưởng cho "
               "SmartProcess Fractionation Optimizer của Emerson, bao gồm các ứng dụng "
               "điều khiển dự báo dựa trên mô hình DeltaV PredictPro (MPC) — những công "
               "cụ giúp PlantWeb của Emerson tăng thông lượng và chất lượng đồng thời "
               "giảm chi phí. Tháp chưng cất khí quyển là đơn vị quá trình lớn đầu tiên "
               "trong một nhà máy lọc dầu, và vận hành của nó về cơ bản thiết lập sản "
               "lượng chuyển đầu tiên cho toàn cơ sở. Dao động về tốc độ hoặc chất "
               "lượng thường gây rối loạn cho các đơn vị phía sau. Đơn vị được tích hợp "
               "nhiệt cao và lò gia nhiệt của nó thường là một trong những thiết bị "
               "tiêu thụ năng lượng lớn nhất trong nhà máy. Với DeltaV PredictPro, lợi "
               "ích lớn từ MPC trên các đơn vị chưng cất thô có thể đạt được với chi "
               "phí chỉ bằng một phần so với cách làm truyền thống."))
    b.append(p("Các đơn vị chưng cất thô khí quyển cũng có thể hưởng lợi từ các bộ ước "
               "tính tính chất suy diễn, vốn tính toán và hiển thị các biến chất lượng "
               "sản phẩm như điểm cuối, điểm 95%, điểm đông đặc, độ nhớt, v.v. Sản phẩm "
               "DeltaV Neural dùng công nghệ mạng thần kinh để học các mối quan hệ từ "
               "dữ liệu quá trình và phòng thí nghiệm lịch sử. Sau khi mạng thần kinh "
               "được huấn luyện, dự báo thời gian thực của biến chất lượng được tính "
               "toán mỗi phút. Hệ thống đi kèm các chức năng nhập dữ liệu phòng thí "
               "nghiệm tự động lưu mẫu vào nhật ký DCS và cập nhật các mô hình trực "
               "tuyến."))
    b.append(p("Cả DeltaV PredictPro và Neural đều được cấu hình trong môi trường đồ "
               "họa để đạt được một số mục tiêu vận hành:"))
    b.append(p("• Tối đa hóa tốc độ nạp liệu sát ràng buộc của đơn vị ở chất lượng sản "
               "phẩm yêu cầu khi mong muốn"))
    b.append(p("• Ổn định và điều khiển chất lượng sản phẩm theo quy cách"))
    b.append(p("• Tối đa hóa sản lượng các dòng rút phụ có giá trị hơn đến giới hạn "
               "chất lượng"))
    b.append(p("• Giảm thiểu tiêu thụ năng lượng của đơn vị."))
    b.append(p("<b>Chiến lược.</b> Một bộ điều khiển dự báo dựa trên mô hình PredictPro "
               "duy nhất được cấu hình để điều khiển dòng rút phụ và dòng tuần hoàn "
               "hơi nóng, nhiệt độ đầu ra lò, tốc độ nạp liệu và dòng hồi lưu đỉnh. Các "
               "biến được điều khiển chính gồm biến chất lượng suy diễn, điểm cắt hoặc "
               "nhiệt độ đã bù áp suất cho mỗi sản phẩm. Các ràng buộc gồm giới hạn van, "
               "bơm, nhiệt độ và lưu lượng hơi/lỏng. LP tích hợp trong bộ điều khiển "
               "PredictPro cho phép dùng chi phí để đẩy đơn vị tới vùng có lợi nhuận "
               "cao nhất. Bộ điều khiển có thể được cấu hình với tối đa năm chiến lược "
               "vận hành khác nhau do người vận hành lựa chọn. Tổng tốc độ nạp liệu của "
               "đơn vị được điều khiển trong một mô-đun riêng phân bổ liệu giữa các "
               "nhánh lò gia nhiệt. Một khối điều khiển cân bằng nhánh được dùng để san "
               "bằng nhiệt độ đầu ra từ từng nhánh của lò gia nhiệt. Các điều khiển cháy "
               "có thể được dùng để giảm không khí dư cho lò và cung cấp các chức năng "
               "giới hạn chéo không khí–nhiên liệu. Các bộ điều khiển tỷ lệ hơi nước "
               "được dùng trên các tháp tẩy phụ để điều chỉnh tiêu thụ hơi nước theo "
               "tốc độ và khác biệt sản lượng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Các mô-đun khác nhau của SmartProcess "
               "Fractionation Optimizer đã được triển khai trên ba đơn vị chưng cất "
               "thô trên toàn thế giới, trong đó đơn vị cũ nhất đã vận hành hơn hai "
               "năm."))
    b.append(p("<b>Lợi ích.</b> Các điều khiển tiên tiến của đơn vị chưng cất thô khí "
               "quyển thường mang lại tiết kiệm kinh tế từ các nguồn sau:"))
    b.append(p("▸ Công suất bổ sung nhờ vận hành sát hơn giới hạn thiết bị quá trình "
               "thực tế"))
    b.append(p("▸ Sản lượng cao hơn của các sản phẩm có giá trị hơn"))
    b.append(p("▸ Chi phí năng lượng thấp hơn trên mỗi thùng liệu"))
    b.append(p("▸ Tách sản phẩm tốt hơn"))
    b.append(p("▸ Điều khiển chất lượng sản phẩm ổn định hơn, ít sản phẩm không đạt "
               "quy cách hơn và vận hành đơn vị phía sau tốt hơn."))
    b.append(p("Giá trị danh nghĩa của các lợi ích này thường nằm trong khoảng "
               "$0.05–0.10 mỗi thùng liệu, tùy vào ưu đãi của nhà máy lọc dầu đối với "
               "công suất dầu thô, chênh lệch giá sản phẩm và chi phí nhiên liệu."))
    b.append(p("<b>Đơn vị cấp phép.</b> Emerson Process Management."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'Emer-son’s', 'Pre-dictPro' và 'con-trols') và dùng dải màu xanh tài "
                  "trợ ở cuối trang; bản dịch ghép lại các từ và bỏ qua dải màu này. "
                  "Trang in dùng dấu đầu dòng tròn trong mục Ứng dụng và dấu đầu dòng "
                  "tam giác trong mục Lợi ích; bản dịch giữ nguyên sự phân biệt này bằng "
                  "'•' và '▸'."))

    # ---- Crude unit (model predictive control productivity) (PDF p. 47) ----
    b.append(p("<b>Đơn vị chưng cất thô (năng suất điều khiển dự báo dựa trên mô hình)</b>"))
    b.append(p("<b>Ứng dụng.</b> Điều khiển dự báo dựa trên mô hình công nghiệp (MPC) "
               "chủ yếu gồm các ứng dụng dùng mô hình đa biến tuyến tính ánh xạ hành vi "
               "động và trạng thái ổn định giữa các biến thao tác của quá trình (MV) và "
               "các biến phụ thuộc hoặc được điều khiển tương ứng (CV). Các mô hình này "
               "bao gồm trong cấu trúc của chúng việc cấu hình và chỉnh định các vòng "
               "PID “cấp cơ sở”, mô hình được thu thập từ nhận dạng dữ liệu thử nghiệm "
               "bằng cách dịch bước các MV (ví dụ, điểm đặt bộ điều khiển lưu lượng, "
               "nhiệt độ hoặc áp suất) để thu được đáp ứng động của các CV (ví dụ, "
               "chất lượng sản phẩm được phân tích, nhiệt độ, lưu lượng, mức, v.v.)."))
    b.append(p("Một đơn vị chưng cất thô có tích hợp nhiệt đáng kể với các bộ đun lại "
               "của đoạn chưng cất nhà máy khí bão hòa có thể gây ra các vấn đề ổn định "
               "điều khiển điều chỉnh khó khăn ở cả hệ thống tuần hoàn hơi nóng (P/A) và "
               "cân bằng nhiệt của nhà máy khí. Tương tác giữa cân bằng nhiệt của tháp "
               "nhà máy khí và việc loại nhiệt P/A của đơn vị chưng cất thô khiến việc "
               "chỉnh định các hệ thống này rất thách thức. Universal process "
               "identification UPID là một gói nhận dạng mô hình xác định các mô hình "
               "đáp ứng xung hữu hạn (FIR), với khả năng đặc biệt là cập nhật mô hình "
               "FIR để bù cho các thay đổi chỉnh định PID và cấu hình vòng."))
    b.append(p("Khả năng loại bỏ toàn bộ động học của bộ điều khiển PID để tạo mô hình "
               "dựa trên van từ dữ liệu thử nghiệm vòng kín hoặc vòng mở cho phép nghiên "
               "cứu chi tiết cấu hình cấp cơ sở và chiến lược chỉnh định tối ưu cho các "
               "bộ điều khiển PID một vòng trong môi trường đa biến. Dùng kỹ thuật này, "
               "hệ thống P/A và nhà máy khí tích hợp của đơn vị chưng cất thô đã được "
               "phân tích bằng cách xây dựng các mô hình gốc van từ các thử nghiệm dịch "
               "bước rất ngắn đại diện cho cấu trúc điều khiển điều chỉnh vòng mở."))
    b.append(p("Khi các mô hình này đã có sẵn, chúng được dùng với UPID để phát triển "
               "có hệ thống các chiến lược chỉnh định mang lại điều khiển ổn định trên "
               "phạm vi vận hành rộng. Dùng cách tiếp cận này, có thể tìm thấy sơ đồ PID "
               "mà tại đó tương tác giữa các vòng điều khiển liên quan được giảm thiểu "
               "và chỉnh định được siết chặt hơn để có đáp ứng nhanh hơn với thay đổi "
               "điểm đặt và nhiễu loạn. Đây là một công cụ năng suất cho kỹ sư điều "
               "khiển tiên tiến trong một dự án MPC; cấu hình PID đúng là yếu tố thành "
               "công then chốt của các dự án MPC."))
    b.append(p("<b>Chiến lược.</b> Dùng UPID kết hợp với dữ liệu thử nghiệm nhà máy được "
               "tạo đúng cách, đại diện cho các đáp ứng vòng mở đơn giản, kỹ sư điều "
               "khiển có thể phân tích rất hiệu quả cấu trúc điều khiển PID khó. Trên "
               "các đơn vị chưng cất thô, hệ thống đun lại P/A và nhà máy khí có thể "
               "rất khó để có được một chiến lược điều chỉnh đáng tin cậy. Áp dụng "
               "phương pháp lấy dữ liệu thử nghiệm dịch bước rất ngắn tại khu vực P/A "
               "và nhà máy khí sẽ tạo ra dữ liệu để phân tích trong UPID. UPID sau đó "
               "được dùng tương tác để phát triển, thử nghiệm và tinh chỉnh các cấu "
               "trúc PID cùng sơ đồ chỉnh định mang lại điều khiển điều chỉnh ổn định. "
               "Khi các sơ đồ này có sẵn, chúng có thể được đưa vào đơn vị rất nhanh để "
               "cung cấp nền tảng điều khiển điều chỉnh ổn định cho vận hành bình "
               "thường cũng như để phát triển bất kỳ hệ thống MPC nào."))
    b.append(p("<b>Kinh tế.</b> Khả năng chỉnh định lại hoặc cấu hình lại hệ thống "
               "điều khiển điều chỉnh mà không cần thử nghiệm lại giúp cải thiện hệ số "
               "vận hành trong các ứng dụng điều khiển tiên tiến và giảm tổng chi phí "
               "bảo trì ứng dụng. Đây là lợi ích dài hạn của công cụ UPID. Dùng UPID "
               "trong các dự án MPC mang lại tăng năng suất nhờ sự dễ dàng trong cấu "
               "hình các sơ đồ PID phức tạp và đánh giá chỉnh định mà không làm gián "
               "đoạn quá mức vận hành bình thường."))
    b.append(p("<b>Các lắp đặt thương mại.</b> UPID đã được dùng theo cách này trên ba "
               "dự án MPC ở châu Âu và năm dự án MPC ở Hàn Quốc."))
    b.append(p("<b>Đơn vị triển khai.</b> Applied Manufacturing Technologies, Inc."))
    b.append(p("<b>Đơn vị cấp phép.</b> UPID của Cutler Technology Corporation."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'domi-nated', 'sys-tematically' và 'produc-tivity') và dùng dải màu "
                  "xanh tài trợ ở cuối trang; bản dịch ghép lại các từ và bỏ qua dải "
                  "màu này. Tiêu đề gồm hai dòng trên trang in được ghép thành một dòng; "
                  "các cặp mục 'Implementer' và 'Licensor' được giữ riêng biệt. Dấu "
                  "ngoặc kép kiểu cong quanh 'base-level' được giữ nguyên."))

    # ---- Cyclohexane (PDF p. 48) ----
    b.append(p("<b>Cyclohexane</b>"))
    b.append(p("<b>Ứng dụng.</b> Cyclohexane là thành phần chính trong sản xuất nylon. "
               "Nó được tạo ra bằng phản ứng giữa benzen và hydro trong một chuỗi lò "
               "phản ứng cố định xúc tác. Việc tính đến mọi tương tác quá trình, giới "
               "hạn thủy lực và ràng buộc thiết bị đặc biệt quan trọng để giảm chi phí "
               "vận hành. Triển khai điều khiển ràng buộc đa biến DMCplus cải thiện "
               "giám sát hiệu năng của quá trình và cho phép vận hành đơn vị sát nhất "
               "có thể với các ràng buộc quá trình thực tế, giúp tăng sản lượng "
               "cyclohexane độ tinh khiết cao."))
    b.append(p("<b>Chiến lược.</b> Khi có hydro dư, bộ điều khiển DMCplus tăng tốc độ "
               "nạp benzen đến các ràng buộc thủy lực của đơn vị, giới hạn nhiệt độ "
               "vận hành của lò phản ứng, và/hoặc quy cách độ tinh khiết của cyclohexane. "
               "Phân bổ đều truyền thống lượng liệu giữa ba lò phản ứng đầu tiên không "
               "phải lúc nào cũng là chiến lược vận hành tối ưu để tăng sản lượng."))
    b.append(p("Bằng cách tính đúng mọi tương tác quá trình, bộ điều khiển phân bổ liệu "
               "benzen tươi giữa từng lò phản ứng sao cho tối đa hóa sản lượng đồng thời "
               "đáp ứng ràng buộc vận hành và độ tinh khiết sản phẩm. Bộ điều khiển "
               "DMCplus cũng có thể cải thiện độ ổn định của đơn vị và đáp ứng hiệu quả "
               "các nhiễu loạn thường xuyên về lưu lượng và chất lượng hydro."))
    b.append(p("<b>Kinh tế.</b> Tăng 5% sản lượng cyclohexane có thể đạt được khi triển "
               "khai các bộ điều khiển DMCplus trên các đơn vị cyclohexane. Thời gian "
               "thu hồi vốn là 6 đến 12 tháng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được lắp đặt trên một "
               "đơn vị cyclohexane."))
    b.append(p("<b>Đơn vị cấp phép.</b> Aspen Technology, Inc."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'manu-facture', 'con-straints' và 'achiev-able') và dùng dải màu xanh "
                  "tài trợ ở cuối trang; bản dịch ghép lại các từ và bỏ qua dải màu này. "
                  "Cụm 'fixed bed' và 'and/or' được giữ nguyên sát với nguyên bản."))

    return "".join(b)


def body_en():
    b = []

    # ---- Cracking furnace (PDF p. 41) ----
    b.append(p("<b>Cracking furnace</b>"))
    b.append(p("<b>Application.</b> This advanced control package assists the operator "
               "in starting up and shutting down ethylene plant cracking furnaces. It "
               "stabilizes and automates these otherwise labor-intensive operations, "
               "and reduces the incidence of heater coil damage due to excursions in "
               "temperature and charge rate during the startup and shutdown operations."))
    b.append(p("<b>Control strategy.</b> The startup and shutdown controls operate in "
               "conjunction with conventional pyrolysis furnace advanced controls. Each "
               "furnace is provided with a master startup/shutdown control and an "
               "associated table of targets for hydrocarbon flow, steam flow, furnace "
               "outlet temperature, mercaptan flow and flushing steam flow for each "
               "phase of startup and shutdown. There are typically three or four phases "
               "for startup and three or four phases for shutdown for each furnace."))
    b.append(p("To use the control, the operator selects the particular phase of startup "
               "or shutdown that he or she wishes to initiate for the furnace of "
               "interest. The master control then selects the appropriate default values "
               "from the associated table for the process targets and the total time "
               "duration for the phase. The operator reviews the selected targets and "
               "can accept the default values or enter alternate values when appropriate. "
               "When satisfied with the targets for this particular phase of operation, "
               "the operator activates the master control. The master control then "
               "enters the operator-verified values as setpoints and activates these "
               "controls. The master control also calculates the individual ramp rates "
               "required to complete this phase of operation for each variable at the "
               "end of the desired time period and installs these ramp rates in the "
               "respective ramp controls. Of course, this application contains extensive "
               "validity checks to ensure that the selected targets fall within the "
               "normal operating limitations of the furnace and for the particular "
               "phase of operation."))
    b.append(p("<b>Economics.</b> In one ethylene plant with 10 furnaces, these controls "
               "have been singularly effective in reducing operator requirements by 50% "
               "and, at the same time, in extending cracking furnace run lengths from "
               "90 to 120 days. Payback is a few months."))
    b.append(p("<b>Commercial installations.</b> This technology has been installed in "
               "three ethylene plants on each of 15 separate cracking furnaces (of seven "
               "distinct types of design). The oldest set has performed effectively for "
               "many years."))
    b.append(p("<b>Developer/Licensor.</b> C. F. Picou Associates, Inc., an affiliate of "
               "GE Automation Services."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'fur-nace' and 'effec-tively') and uses a blue sponsor strip at the "
                  "foot of the page; this translation rejoins the words and omits the "
                  "strip. The printed 'Developer/Licensor' heading is retained as a "
                  "single item."))
    b.append(fig(5, F.fig_f045(), lang="en"))

    # ---- Cracking furnace (PDF p. 42) ----
    b.append(p("<b>Cracking furnace</b>"))
    b.append(p("<b>Application.</b> The SmartProcess® Furnace Optimizer combines "
               "PredictPro model predictive control (MPC) with advanced regulatory and "
               "combustion control modules to optimize olefins cracking furnace "
               "operations. The furnace startup, shutdown and decoke sequences can be "
               "automated using built-in sequence function chart (SFC) capability for "
               "smooth, consistent plant operation during transitions. An optional "
               "real-time optimizer can be used to calculate and set furnace control "
               "targets to maximize overall plant profit."))
    b.append(p("<b>Strategy.</b> The operator or an optimization application sets the "
               "total furnace charge target and a desired steam ratio, coil outlet "
               "temperature or severity target. The controls are configured to achieve "
               "the following objectives:"))
    b.append(p("• Control total feed to target or maximize when desired"))
    b.append(p("• Control to desired temperature or severity"))
    b.append(p("• Balance pass flows to equalize pass outlet temperatures"))
    b.append(p("• Adjust inlet air and draft dampers to minimize excess air"))
    b.append(p("• Adjust pass steam flows to control to target steam/HC ratio"))
    b.append(p("• Operate within all furnace constraints."))
    b.append(p("A PredictPro MPC is used to adjust fuel and air demand and pass flows "
               "such that the control objectives are met. Typical constraints include "
               "valve and damper limits, fuel pressure, furnace temperatures, stack O2, "
               "CO and draft pressure. Combustion controls are provided to maintain safe "
               "operation, but continuously operate closer to the maximum furnace "
               "efficiency point. For furnaces with online effluent analyzers, a "
               "calculated furnace severity can be used to set the target coil outlet "
               "temperature."))
    b.append(p("Standard SFC functions are provided to initiate an automatic furnace "
               "startup, shutdown and decoke cycle with the touch of a button. These "
               "control functions are implemented in DeltaV system modules that operate, "
               "ramp and monitor status of the process."))
    b.append(p("Optionally, a real-time optimization can be used in an online mode to "
               "set feed, severity and steam ratio targets to multiple cracking "
               "furnaces. The optimizer uses first-principles models that combine "
               "kinetic and mechanistic reaction equations to predict a yield slate for "
               "each furnace. Optimal heater targets are determined to operate against "
               "overall plant limits such as cracked gas compressor, refrigeration or "
               "column constraints."))
    b.append(p("<b>Commercial installations.</b> Various technology modules from the "
               "SmartProcess Furnace advanced process control and real-time optimizer "
               "technology have been used in six olefins sites worldwide."))
    b.append(p("<b>Benefits.</b> Stabilizing furnace severity, improving efficiency and "
               "maximizing charge rate can yield more than $1 million per year for a "
               "typical olefins plant. Real-time optimization can often add an "
               "additional $1 million or more to the annual benefits."))
    b.append(p("<b>Licensor.</b> Emerson Process Management."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'Pre-dictPro', 'con-trols' and 'opti-mizer') and uses a blue sponsor "
                  "strip at the foot of the page; this translation rejoins the words and "
                  "omits the strip. The registered mark and the abbreviations MPC, SFC, "
                  "HC, CO and O2 are kept as printed."))
    b.append(fig(6, F.fig_f046(), lang="en"))

    # ---- Cracking furnace (PDF p. 43) ----
    b.append(p("<b>Cracking furnace</b>"))
    b.append(p("<b>Application.</b> Advanced control pass balancing implements one of "
               "the time-honored process control philosophy objectives: maximize unit "
               "performance while staying within the constraints of the individual "
               "passes. In this example, the balancing strategy is applied to ethylene "
               "cracking furnaces. Total feed flow to each furnace is set by outside "
               "considerations. Furnace performance (conversion of saturated hydrocarbon "
               "feedstock to olefins) is reduced if firing to one of the individual coils "
               "is limited by an active high-limit constraint. The balancing strategy "
               "improves unit performance by adjusting feed distribution among the coils "
               "of each furnace to try to honor the conversion setpoint while operating "
               "within the constraint boundaries. Fuzzy logic techniques are used to "
               "balance the furnace’s approach to competing constraint objectives."))
    b.append(p("<b>Strategy.</b> The balancing strategy has two major purposes:"))
    b.append(p("1. If any of the following constraint variables is operating too close "
               "to its maximum setpoint, shift the feed distribution to bring that "
               "variable back away from setpoint:"))
    b.append(p("• Burner fuel pressure"))
    b.append(p("• Fuel valve opening"))
    b.append(p("• Transfer line exchanger inlet pressure."))
    b.append(p("2. If all the above constraint variables are far enough within their "
               "maximum setpoints to satisfy criterion 1, then equalize the following "
               "variables:"))
    b.append(p("▸ Burner fuel pressure"))
    b.append(p("▸ Transfer line exchanger inlet pressure."))
    b.append(p("<b>Economics.</b> Actual experience with this technique shows improved "
               "unit production of about 0.5% of nameplate rating."))
    b.append(p("<b>Commercial installations.</b> This pass balancing technique has been "
               "implemented on 12 ethylene cracking furnaces. The technique could be "
               "implemented on a modern DCS system or in a host computer."))
    b.append(p("<b>Licensor.</b> Yokogawa Corporation of America."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'hydro-carbon' and 'effec-tively') and uses a blue sponsor strip at "
                  "the foot of the page; this translation rejoins the words and omits the "
                  "strip. The printed page uses round bullets in the first constraint "
                  "list and triangular bullets in the second; these are rendered as '•' "
                  "and '▸' respectively."))
    b.append(fig(7, F.fig_f047(), lang="en"))

    # ---- Crude mix quality identification (PDF p. 44) ----
    b.append(p("<b>Crude mix quality identification</b>"))
    b.append(p("<b>Application.</b> Use of near infrared spectroscopy (NIR) as an inline "
               "laboratory to deliver real-time quality information to crude unit "
               "multivariable control and optimization systems."))
    b.append(p("<b>Strategy.</b>"))
    b.append(p("• Crude feed analysis at desalter outlet"))
    b.append(p("• Sidestream analysis from straight-run gasoline to atmospheric residue"))
    b.append(p("• Crude quality determinations include TBP curve, specific gravity, "
               "estimate of % sulfur and metals content."))
    b.append(p("<b>Economics.</b>"))
    b.append(p("▸ Improved APC strategies on-stream factor with high-frequency analysis "
               "of crude mixture quality variations and feed-forward adjustment of cut "
               "points"))
    b.append(p("▸ Reduced transient time, typically the desalter hold-up for crude swings"))
    b.append(p("▸ Higher crude throughput"))
    b.append(p("▸ Reduced online analyzer maintenance costs."))
    b.append(p("<b>Commercial installations.</b> TOPNIR is used in seven refineries to "
               "control the crude distillation unit."))
    b.append(p("<b>Licensor.</b> Technip France on behalf of Topnir Systems."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'labora-tory' and 'deter-minations') and uses a blue sponsor strip at "
                  "the foot of the page; this translation rejoins the words and omits the "
                  "strip. The printed page uses round bullets in Strategy and triangular "
                  "bullets in Economics; these are rendered as '•' and '▸'. The diagram "
                  "labels are represented in Figure 8."))
    b.append(fig(8, F.fig_f048(), lang="en"))

    # ---- Crude unit (PDF p. 45) ----
    b.append(p("<b>Crude unit</b>"))
    b.append(p("<b>Application.</b> Closed-loop, real-time optimization using Aspen Plus "
               "Optimizer and predictive multivariable constraint control using DMCplus "
               "to maximize crude and vacuum unit profits by enabling operation at "
               "optimal constraints and minimizing the effects of crude changes."))
    b.append(p("<b>Strategy.</b> Closed-loop, real-time optimization of the crude and "
               "vacuum unit with Aspen Optimizer uses rigorous, open-equation engineering "
               "models of the complete unit including the preheat system, heaters, "
               "light-ends columns and naphtha splitter column. The model is calibrated "
               "before each optimization run using plant data to calculate the feed "
               "composition, heat transfer coefficients, furnace efficiencies, etc."))
    b.append(p("The model is also used offline for engineering studies for feedstock "
               "selection or design studies, and to update planning and scheduling "
               "models. Optimization setpoints include preheat section flows and "
               "temperatures, pumparound rates, stripping steam, product qualities, tower "
               "pressure and furnace outlet temperatures. The Aspen Plus Optimizer "
               "setpoints automatically download to the DMCplus controller."))
    b.append(p("A single controller for the crude and vacuum columns reduces variability "
               "in product qualities, maximizes feed rate and increases yield of more "
               "valuable products by running against heater, column flooding and "
               "hydraulic constraints. DMCplus stabilizes the crude unit operation and "
               "minimizes transient time during crude switches with dynamic switch "
               "detection."))
    b.append(p("This provides the feedforward action before the switch hits the tower. "
               "The crude assay information, if available, is incorporated into DMCplus "
               "dynamic models to minimize disturbances in conjunction with other "
               "feedforward variables. Typical size of a DMCplus crude and vacuum "
               "controller is 25 independent and 50 controlled variables, and can "
               "increase to 50 independent and 100 controlled variables for more complex "
               "units. Heater pass-balancing, light-end columns and naphtha splitter "
               "columns are controlled with individual controllers. The local "
               "optimization performed by the quadratic program (QP), combined with the "
               "real-time optimization, ensures that the unit operates at optimal "
               "constraints at all times."))
    b.append(p("Inferred product qualities are implemented using the Aspen IQ package. "
               "The flexible client/server package supports FIR models, IQ model files "
               "(linear PLS, fuzzy PLS, hybrid neural net), linearized rigorous models, "
               "algebraic expressions and sensor validation models. Aspen IQ models deal "
               "with correlated data, extrapolation, historical data distribution and "
               "variable selection, effectively minimizing the client’s risk of poorly "
               "performing inferential models."))
    b.append(p("Analyzer validation and updates and SQC techniques for laboratory "
               "validation and update are seamlessly incorporated into the Aspen IQ "
               "package. Sensor validation technology detects faults in online model "
               "inputs and replaces them, if possible, with representative values. This "
               "allows the inferential to predict a reasonably accurate value even with "
               "a sensor fault."))
    b.append(p("<b>Economics.</b> Benefits of $0.05–0.12/bbl achievable from increased "
               "capacity, improved product recoveries and energy savings. Project "
               "paybacks are less than six months."))
    b.append(p("<b>Commercial installations.</b> AspenTech has installed over 70 advanced "
               "control applications for crude units and 10 optimization systems."))
    b.append(p("<b>Reference.</b> “Crude Distillation Unit Control: Minimizing the "
               "Impact of Crude Feedstock Changes,” 1999, European Refining Technology "
               "Conference; “Crude Distillation Unit Control. Improvement from "
               "Experience,” Aspen World 2001 Conference."))
    b.append(p("<b>Licensor.</b> Aspen Technology, Inc."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'DMC-plus', 'vac-uum' and 'main-tenance') and uses a blue sponsor strip "
                  "at the foot of the page; this translation rejoins the words and omits "
                  "the strip. The printed page uses both 'Aspen Plus Optimizer' and "
                  "'Aspen Optimizer'; both are retained. The two reference titles and "
                  "conference names are kept verbatim."))

    # ---- Crude unit (PDF p. 46) ----
    b.append(p("<b>Crude unit</b>"))
    b.append(p("<b>Application.</b> Crude distillation units are ideal candidates for "
               "Emerson’s SmartProcess Fractionation Optimizer including DeltaV PredictPro "
               "model predictive control (MPC) applications, tools that power Emerson’s "
               "PlantWeb to improve throughput and quality, while reducing costs. The "
               "atmospheric tower is the first major process unit in a refinery, and its "
               "operation essentially sets the first pass yields for the whole facility. "
               "Fluctuations in rate or quality often cause upsets in downstream units. "
               "The unit is highly heat integrated and its heater is often one of the "
               "largest energy consumers in the refinery. With DeltaV PredictPro, the "
               "huge benefits from MPC on crude units can be achieved for a fraction of "
               "the traditional cost."))
    b.append(p("Atmospheric crude units can also benefit from inferential property "
               "estimators that calculate and display product quality variables like end "
               "point, 95% point, pour point, viscosity, etc. The DeltaV Neural product "
               "uses neural net technology to learn relationships from historical process "
               "and laboratory data. Once the neural net is trained, a real-time "
               "prediction of the quality variable is calculated every minute. The system "
               "comes with automatic lab entry functions that store sample data in the "
               "DCS historian and update the online models."))
    b.append(p("Both DeltaV PredictPro and Neural are configured in a graphical "
               "environment to achieve a number of operating objectives:"))
    b.append(p("• Maximize feedrate against unit constraints at required product quality "
               "when desired"))
    b.append(p("• Stabilize and control product qualities to specifications"))
    b.append(p("• Maximize yield of more valuable side draws up to quality limits"))
    b.append(p("• Minimize unit energy consumption."))
    b.append(p("<b>Strategy.</b> A single PredictPro model predictive controller is "
               "configured to manipulate the side draw and pumparound flows, heater "
               "outlet temperature, charge rate and top reflux. Key controlled variables "
               "include inferred quality variables, cutpoints or pressure-compensated "
               "temperatures for each product. Constraints include valve, pump, "
               "temperature and vapor/liquid traffic limits. The embedded LP in the "
               "PredictPro controller allows costs to be used to drive the unit to the "
               "most profitable region. The controller can be configured with up to five "
               "different operating strategies that are selectable by the operator. "
               "Total unit charge rate is controlled in a separate module that splits "
               "the feed between furnace passes. A pass balancing control block is used "
               "to equalize outlet temperatures from each of the heater passes. "
               "Combustion controls can be used to minimize excess air to the heater and "
               "provide the air-fuel cross-limiting functions. Steam ratio controllers "
               "are used on side strippers to adjust steam consumption with rates and "
               "yield differences."))
    b.append(p("<b>Commercial installations.</b> Various modules from the SmartProcess "
               "Fractionation Optimizer have been implemented on three crude units "
               "worldwide, with the oldest being in operation for more than two years."))
    b.append(p("<b>Benefits.</b> Atmospheric crude unit advanced controls typically "
               "produce economic savings from the following sources:"))
    b.append(p("▸ Additional capacity from operating closer to actual process equipment "
               "limits"))
    b.append(p("▸ Higher yields of more valuable products"))
    b.append(p("▸ Lower energy cost per barrel of feed"))
    b.append(p("▸ Improved product separation"))
    b.append(p("▸ More stable product quality controls, fewer off-spec products and "
               "improved downstream unit operation."))
    b.append(p("The nominal value for these benefits is normally in the range of "
               "$0.05–0.10 per barrel feed, depending on the refinery incentives for "
               "crude capacity, differential product prices and fuel costs."))
    b.append(p("<b>Licensor.</b> Emerson Process Management."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'Emer-son’s', 'Pre-dictPro' and 'con-trols') and uses a blue sponsor "
                  "strip at the foot of the page; this translation rejoins the words and "
                  "omits the strip. The printed page uses round bullets in Application "
                  "and triangular bullets in Benefits; these are rendered as '•' and "
                  "'▸'."))

    # ---- Crude unit (model predictive control productivity) (PDF p. 47) ----
    b.append(p("<b>Crude unit (model predictive control productivity)</b>"))
    b.append(p("<b>Application.</b> Industrial model-predictive control (MPC) is dominated "
               "by applications using linear multivariable models that map the dynamic "
               "and steady-state behavior between process manipulated variables (MVs) "
               "and their related dependent or controlled variables (CVs). These models "
               "include in their structure configuration and tuning of the “base-level” "
               "PID loops, the models being obtained from identification of test data "
               "gathered by stepping the MVs (e.g., flow, temperature or pressure "
               "controller setpoints) to obtain dynamic response of the CVs (e.g., "
               "analyzed product qualities, temperatures, flows, levels, etc.)."))
    b.append(p("A crude unit that has significant heat integration with saturated gas "
               "plant distillation section reboilers can present difficult regulatory "
               "control stability issues in both the pump-around (P/A) system and the gas "
               "plant heat balance. Interaction between the gas plant column heat balance "
               "and the crude unit P/A heat removal make tuning these systems very "
               "challenging. Universal process identification UPID is a model "
               "identification package that identifies finite impulse response (FIR) "
               "models, with the unique ability to update the FIR model to compensate "
               "for PID tuning and loop configuration changes."))
    b.append(p("The ability to remove all PID controller dynamics to produce a valve-based "
               "model from either closed- or open-loop test data allows detailed "
               "investigation of optimal base-level configuration and tuning strategies "
               "for single-loop PID controllers in a multivariable environment. Using "
               "this technique, the crude unit integrated P/A and gas plant system was "
               "analyzed by developing valve base models from very brief step tests that "
               "represented open-loop regulatory control structure."))
    b.append(p("Once these models were available, they were used with UPID to "
               "systematically develop tuning strategies that provide stable control "
               "over a broad range of operation. Using this approach, it was possible to "
               "find the PID scheme where the interaction between related control loops "
               "can be minimized, and tuning tightened to result in faster responses to "
               "setpoint changes and disturbances. This is a productivity tool for the "
               "advanced control engineer during an MPC project; correct PID "
               "configuration is a critical success factor for MPC projects."))
    b.append(p("<b>Strategy.</b> Using UPID in conjunction with correctly generated plant "
               "test data representing simple open-loop responses, the control engineer "
               "can very effectively analyze difficult PID control structure. On crude "
               "units, the P/A and gas plant reboil systems can be very difficult to "
               "obtain a reliable regulatory strategy for. Employing a methodology of "
               "taking very brief plant step test data around the P/A and gas plant "
               "section will generate data for analysis in UPID. UPID is then used "
               "interactively to develop, test and refine PID structures and tuning "
               "schemes that provide stable regulatory control. Once these are available, "
               "they can be very quickly put in place on the unit to provide a stable "
               "regulatory control platform for normal operation and also for developing "
               "any MPC system."))
    b.append(p("<b>Economics.</b> The ability to retune or reconfigure the regulatory "
               "control system without retesting improves the onstream factor in advanced "
               "control applications and reduces overall application maintenance costs. "
               "This is a long-term benefit of the UPID tool. Using UPID during MPC "
               "projects gives productivity gains because of the ease in which complex "
               "PID schemes can be configured and tuning evaluated without excessive "
               "disruption of normal operations."))
    b.append(p("<b>Commercial installations.</b> UPID has been used in this way on three "
               "MPC projects in Europe, and on five MPC projects in South Korea."))
    b.append(p("<b>Implementer.</b> Applied Manufacturing Technologies, Inc."))
    b.append(p("<b>Licensor.</b> UPID by Cutler Technology Corporation."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'domi-nated', 'sys-tematically' and 'produc-tivity') and uses a blue "
                  "sponsor strip at the foot of the page; this translation rejoins the "
                  "words and omits the strip. The two-line printed entry title is joined "
                  "into one line, while the separate 'Implementer' and 'Licensor' items "
                  "are retained. The curly quotes around “base-level” are preserved."))

    # ---- Cyclohexane (PDF p. 48) ----
    b.append(p("<b>Cyclohexane</b>"))
    b.append(p("<b>Application.</b> Cyclohexane is a major component in the manufacture "
               "of nylon. It is produced by reacting benzene and hydrogen in a series of "
               "catalytic fixed bed reactors. Accounting for all process interactions, "
               "hydraulic limits and equipment constraints is particularly important to "
               "reduce operating costs. Implementing DMCplus multivariable constrained "
               "control improves performance monitoring of the process and allows "
               "operating the unit as close as possible to the true process constraints, "
               "which increases high-purity cyclohexane production."))
    b.append(p("<b>Strategy.</b> When excess hydrogen is available, the DMCplus controller "
               "increases the benzene feed rate up to the hydraulic constraints of the "
               "unit, the reactor operating temperature limits, and/or the cyclohexane "
               "purity specifications. The conventional equal distribution of the feed "
               "among the first three reactors is not always the optimum operating "
               "strategy for increasing production."))
    b.append(p("By correctly accounting for all process interactions, the controller "
               "splits fresh benzene feed among each reactor in such a way as to maximize "
               "production while satisfying operating constraints and product purity. "
               "The DMCplus controller is also able to improve unit stability and respond "
               "effectively to the frequent hydrogen flow and quality disturbances."))
    b.append(p("<b>Economics.</b> An increase of 5% in cyclohexane production is "
               "achievable with the implementation of DMCplus controllers on cyclohexane "
               "units. Payback period is 6 to 12 months."))
    b.append(p("<b>Commercial installations.</b> The technology has been installed on one "
               "cyclohexane unit."))
    b.append(p("<b>Licensor.</b> Aspen Technology, Inc."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'manu-facture', 'con-straints' and 'achiev-able') and uses a blue "
                  "sponsor strip at the foot of the page; this translation rejoins the "
                  "words and omits the strip. The phrases 'fixed bed' and 'and/or' are "
                  "kept as printed."))

    return "".join(b)
