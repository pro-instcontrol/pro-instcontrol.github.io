# -*- coding: utf-8 -*-
from hp_common import fig, note, p
import hpfig04 as F


def body_vi():
    b = []

    # ------------------------------------------------- Catalytic reformer (p31)
    b.append(p("<b>Reform xúc tác</b>"))
    b.append(p("Ứng dụng. Việc áp dụng điều khiển quá trình tiên tiến vào các thiết bị "
               "reform xúc tác mang lại lợi ích kinh tế nhờ chênh lệch lớn giữa giá trị "
               "các chất phản ứng, chi phí vận hành cao, động lực học quá trình khó khăn "
               "và sự mất hoạt tính của xúc tác. Aspen Technology giải quyết các vấn đề "
               "này bằng cách kết hợp công nghệ điều khiển đa biến DMCplus và Gói tính "
               "chất suy diễn Aspen Reformer với công nghệ tối ưu hóa thời gian thực "
               "Aspen Plus Optimizer cùng mô hình động học reform lò phản ứng, Aspen "
               "Catref. Các công nghệ này được áp dụng cho các thiết bị reform bán tái "
               "sinh, chu trình và liên tục."))
    b.append(p("Chiến lược. Độ nghiêm của lò phản ứng reform được duy trì bằng bộ điều "
               "khiển DMCplus với phản hồi từ chỉ số octan đo được hoặc suy diễn, đồng "
               "thời tuân thủ các giới hạn quan trọng về thủy lực, cơ khí và mất hoạt "
               "tính xúc tác. Một bộ điều khiển DMCplus duy nhất giải quyết sự tương tác "
               "giữa độ nghiêm và điều khiển tích lũy cốc, bao gồm cả các yếu tố mất hoạt "
               "tính xúc tác. Gói tính chất suy diễn Aspen Reformer tính toán độ nghiêm, "
               "tốc độ tích lũy cốc và nhiệt độ thành vách ống gia nhiệt."))
    b.append(p("Các điều khiển phân đoạn tối ưu hóa hồi lưu, nhiệt độ đáy và áp suất tháp "
               "để đáp ứng thông số kỹ thuật của reformate và sản phẩm đỉnh tháp như Rvp "
               "của reformate và kiểm soát thành phần ở đỉnh tháp. Điều khiển tái sinh "
               "được cung cấp trên các thiết bị lưu thông liên tục nhằm giảm nhiệt độ "
               "đỉnh vùng đốt."))
    b.append(p("Hệ thống Aspen Plus Optimizer sử dụng mô hình động học reform xúc tác chặt "
               "chẽ Aspen Catref của các lò phản ứng với sự mất hoạt tính xúc tác và các "
               "thiết bị quá trình liên quan để tính toán các mục tiêu tối ưu nhằm tối "
               "đa hóa lợi nhuận của thiết bị hoặc tổ hợp. Aspen CatRef mô phỏng chặt chẽ "
               "cả các lò phản ứng và vòng tuần hoàn hydro. Là một phần của họ mô hình "
               "đơn vị vận hành Aspen Plus Optimizer, Aspen CatRef có thể dễ dàng được "
               "đưa vào một sơ đồ dòng trình tổng thể bao gồm lò gia nhiệt, mô hình "
               "thiết bị ổn định và thiết bị tách, tạo ra một mô hình tích hợp đầy đủ cho "
               "toàn bộ thiết bị vận hành reform xúc tác hoặc tổ hợp."))
    b.append(p("Aspen CatRef có thể được tích hợp vào mô hình của nhiều hoạt động reform, "
               "chẳng hạn như mô hình của một tổ hợp hóa học thơm hoàn chỉnh hoặc bất kỳ "
               "một trong số các kịch bản chế biến khác nhau. Aspen Catref cũng hữu ích "
               "cho việc lập kế hoạch/tạo vector LP (vector cơ sở và vector dịch chuyển), "
               "các nhiệm vụ kỹ thuật như lựa chọn nguyên liệu và xúc tác, tháo tắc nghẽn "
               "và tối ưu hóa, cùng giám sát hiệu năng thiết bị trực tuyến. Các nhà lọc "
               "dầu có thể so sánh dự báo với hiệu năng thực tế, chẩn đoán sự cố và xác "
               "định xu hướng hiệu suất cơ khí cùng các tắc nghẽn."))
    b.append(p("Phạm vi của hệ thống tối ưu hóa có thể từ một phần lò phản ứng duy nhất "
               "đến một tổ hợp vận hành gồm nhiều thiết bị reform với nhiều hoạt động "
               "thượng nguồn và hạ nguồn. Mô-đun tối ưu hóa có tính 'tự duy trì' vì nó tự "
               "động cập nhật các thông số mô hình quan trọng trực tuyến, từ đó duy trì "
               "một mô hình quá trình chính xác. Tối ưu hóa theo thiết bị cũng được thấy "
               "là đặc biệt có lợi cho các thiết bị reform vận hành ở chế độ BTX."))
    b.append(p("Phần mềm Aspen Plus Optimizer có sự kết hợp giữa hệ thống mô hình hóa "
               "phương trình mở và bộ giải SQP chắc chắn, giải và tối ưu hóa đồng thời "
               "lò phản ứng và sơ đồ dòng trình. Nghiệm pháp tối ưu xác định quỹ đạo của "
               "các điều kiện vận hành tối ưu, tối đa hóa tổng lợi nhuận từ thời điểm hiện "
               "tại cho đến khi tái sinh xúc tác."))
    b.append(p("Kinh tế. Lợi ích bao gồm tăng hiệu suất thu hồi, tiết kiệm năng lượng, "
               "tăng công suất, giảm biến động độ nghiêm của thiết bị, cải thiện chất "
               "lượng sản phẩm và sử dụng xúc tác tối ưu. Lợi ích điển hình nằm trong "
               "khoảng từ $0.10 đến $0.40/bbl. nguyên liệu. Thời gian thu hồi vốn đơn "
               "giản thường ít hơn 12 tháng."))
    b.append(p("Các lắp đặt thương mại. AspenTech đã lắp đặt hơn 28 thiết bị reform, trong "
               "đó năm thiết bị sử dụng Gói tính chất suy diễn Aspen Reformer. Có sáu ứng "
               "dụng tối ưu hóa thời gian thực vòng kín và năm lắp đặt thương mại của "
               "Aspen CatRef (trực tuyến hoặc ngoại tuyến)."))
    b.append(p("Đơn vị cấp phép. Aspen Technology, Inc."))
    b.append(note("<b>Ghi chú về nguồn.</b> Bản trích xuất văn bản chèn ký tự điều khiển "
                  "làm gãy nhiều từ giữa chừng; trang in cho thấy các từ viết liền, nên "
                  "các dấu gạch nối thừa đã được bỏ. Cách viết hoa khác nhau của tên mô "
                  "hình Aspen CatRef được giữ nguyên theo bản in."))
    b.append(note("<b>Thanh điều hướng của trang web.</b> Các dòng điều hướng và liên kết "
                  "gửi thư lặp lại ở đầu và cuối trang nguồn; đó là giao diện trang web, "
                  "không phải nội dung sổ tay, nên được bỏ qua."))

    # ------------------------------------------------- Catalytic reformer (p32)
    b.append(p("<b>Reform xúc tác</b>"))
    b.append(p("Ứng dụng. Điều khiển dự báo đa biến (MPC) của Emerson cho các thiết bị "
               "reform xúc tác naphtha mang lại lợi ích đáng kể cho các loại thiết bị "
               "liên tục, bán tái sinh và tái sinh hoàn toàn. Các mục tiêu của bộ điều "
               "khiển gồm:"))
    b.append(p("• Tối đa hóa tốc độ cấp liệu theo các ràng buộc của thiết bị ở chất lượng "
               "sản phẩm yêu cầu khi cần thiết"))
    b.append(p("• Tối đa hóa hiệu suất thu hồi reformate ở độ nghiêm và thông số chất "
               "lượng yêu cầu"))
    b.append(p("• Giảm thiểu tiêu thụ năng lượng của thiết bị"))
    b.append(p("• Đáp ứng chiều dài chu trình vận hành yêu cầu giữa các lần tái sinh "
               "(thiết bị bán tái sinh)."))
    b.append(p("Các chức năng điều khiển PredictPro thường được triển khai cho các thiết "
               "bị reform gồm:"))
    b.append(p("➤ Điều khiển tiền xử lý naphtha để ổn định chất lượng nguyên liệu và "
               "kiểm soát các tiền chất thơm trong nguyên liệu reform về mục tiêu mong "
               "muốn"))
    b.append(p("➤ Điều khiển lò gia nhiệt để ổn định nhiệt độ đầu ra và giảm thiểu không "
               "khí dư"))
    b.append(p("➤ Điều khiển đoạn reform để kiểm soát độ nghiêm bằng cách điều chỉnh nhiệt "
               "độ đầu vào lò phản ứng, tuần hoàn hydro, tốc độ cấp liệu và áp suất lò "
               "phản ứng, đến giới hạn tạo cốc của xúc tác"))
    b.append(p("➤ Điều khiển thiết bị ổn định để kiểm soát Rvp đáy hoặc thành phần C4 và "
               "C5s đỉnh tháp về mục tiêu."))
    b.append(p("PredictPro là một trong các công nghệ tối ưu hóa quá trình cung cấp sức "
               "mạnh cho kiến trúc nhà máy số PlantWeb của Emerson nhằm tăng thông lượng "
               "nhà máy đồng thời giảm chi phí."))
    b.append(p("Chiến lược. PredictPro là một bộ điều khiển dự báo mô hình. Chiến lược "
               "điều khiển thiết bị reform naphtha tiêu chuẩn có thể bao gồm điều khiển "
               "tiền xử lý, điều khiển lò phản ứng và điều khiển nhiều cột. Một bộ điều "
               "phối quản lý sự tương tác phức tạp giữa các ràng buộc và bộ điều khiển. "
               "Các điều khiển tiền xử lý được thiết kế để kiểm soát các tiền chất thơm "
               "và dải điểm sôi của nguyên liệu nhằm tối đa hóa sản xuất reformate mong "
               "muốn ở chỉ số octan mục tiêu và thông số chất lượng sản phẩm. Các giới "
               "hạn chất lượng sản phẩm này có thể bao gồm hàm lượng benzene cực đại và "
               "điểm cuối."))
    b.append(p("Các điều khiển lò phản ứng bao gồm các mô hình suy diễn về chỉ số octan "
               "của reform và cốc/hoạt tính xúc tác. Các mô hình này được dùng cùng với "
               "các máy phân tích trực tuyến sẵn có hoặc cập nhật trong phòng thí nghiệm "
               "để cung cấp phản hồi cho hệ thống điều khiển. Các biến thao tác của lò "
               "phản ứng thường gồm tốc độ cấp liệu reform, nhiệt độ đầu vào lò phản ứng, "
               "lưu lượng hydro tuần hoàn và áp suất bình tách. Các ràng buộc thường gồm "
               "giới hạn giường xúc tác và lò gia nhiệt, giới hạn máy nén, giới hạn thiết "
               "bị tái sinh xúc tác (thiết bị tái sinh liên tục) và các cột hạ nguồn. "
               "Điều khiển lò phản ứng sẽ ổn định chỉ số octan của reform ở mục tiêu mong "
               "muốn và cho phép tối đa hóa tốc độ cấp liệu hoặc hiệu suất C5+, tùy theo "
               "mục tiêu hiện tại của thiết bị."))
    b.append(p("Điều khiển lò gia nhiệt sẽ tối đa hóa hiệu suất nhiệt hiện tại của lò bằng "
               "cách kiểm soát không khí dư trong giới hạn CO cực đại và O2 cực tiểu. Bù "
               "trước được cung cấp tự động cho các thay đổi đã phát hiện về thành phần "
               "khí nhiên liệu, tốc độ cấp liệu và thay đổi điểm đặt nhiệt độ đầu vào."))
    b.append(p("Điều khiển cột sẽ điều chỉnh hồi lưu, thiết bị đun lại và áp suất để đáp "
               "ứng Rvp của reformate mục tiêu và thành phần sản phẩm của nhà máy khí ở "
               "mức năng lượng tối thiểu. Các mô hình thành phần suy diễn cung cấp phản "
               "hồi cho các điều khiển cùng với các máy phân tích trực tuyến sẵn có."))
    b.append(p("Các lắp đặt thương mại. Đã lắp đặt điều khiển trên một thiết bị thương "
               "mại."))
    b.append(p("Lợi ích. Các điều khiển tiên tiến cho thiết bị reform thường tạo ra tiết "
               "kiệm kinh tế từ các nguồn sau:"))
    b.append(p("• Công suất bổ sung"))
    b.append(p("• Chu trình chạy lò phản ứng dài hơn cho thiết bị bán tái sinh"))
    b.append(p("• Điều khiển chỉ số octan reformate ổn định hơn"))
    b.append(p("• Hiệu suất C5+ cao hơn"))
    b.append(p("• Tiêu thụ năng lượng riêng thấp hơn."))
    b.append(p("Lợi ích cho các chức năng điều khiển này thường nằm trong khoảng "
               "$0.10–0.15 mỗi thùng nguyên liệu."))
    b.append(p("Đơn vị cấp phép. Emerson Process Management."))
    b.append(note("<b>Ghi chú về nguồn.</b> Bản trích xuất chèn ký tự điều khiển làm gãy "
                  "nhiều từ giữa chừng; trang in cho thấy các từ viết liền, nên các dấu "
                  "gạch nối thừa đã được bỏ. Ký hiệu C5+ và các mức CO, O2 được giữ nguyên "
                  "theo bản in."))

    # ------------------------------------------------- Catalytic reformer (p33)
    b.append(p("<b>Reform xúc tác</b>"))
    b.append(p("Ứng dụng. Các thiết bị reform mang lại lợi ích đáng kể từ điều khiển tiên "
               "tiến nhờ giá trị cao gắn với chỉ số octan reformate và hydro, chi phí vận "
               "hành đắt đỏ và các tương tác đa biến khó khăn. Bộ điều khiển Profit "
               "Controller của Honeywell, dựa trên Công nghệ Điều khiển Dự báo Đa biến "
               "Chắc chắn (RMPCT), được dùng trong các ứng dụng này để điều khiển trực "
               "tuyến và tối ưu hóa kinh tế. Thuật toán tiên tiến này giảm thiểu yêu cầu "
               "chỉnh định và duy trì điều khiển tốt trong điều kiện thay đổi và sai số "
               "mô hình. Nhận dạng mô hình có sẵn trực tuyến bằng Profit Stepper và ngoại "
               "tuyến bằng Profit Design Studio. Nhiều Profit Controller có thể được điều "
               "phối động bởi một Profit Optimizer cấp cao, cũng dùng các thuật toán "
               "Profit Controller. Công nghệ điều khiển và tối ưu hóa lò phản ứng của "
               "thiết bị reform áp dụng cho cả thiết bị xăng và BTX, và xử lý được thiết "
               "bị reform tái sinh, bán tái sinh và liên tục."))
    b.append(p("Chiến lược. Các phép tính và công nghệ mô hình hóa đã được kiểm chứng "
               "cung cấp các phép tính trực tuyến sau:"))
    b.append(p("• Nhiệt độ giường trung bình có trọng số (WAIT)"))
    b.append(p("• Chỉ số octan sản phẩm"))
    b.append(p("• Rvp sản phẩm"))
    b.append(p("• Tốc độ tạo cốc của xúc tác."))
    b.append(p("Một ứng dụng Profit Controller cung cấp các chức năng điều khiển sau:"))
    b.append(p("Nhiệt độ đầu vào lò phản ứng được điều khiển để giữ WAIT trong một dải và, "
               "nếu mong muốn, áp đặt một phân bố nhiệt độ lò phản ứng theo ý muốn."))
    b.append(p("Chỉ số octan được điều khiển khi WAIT và phân bố nhiệt độ không phải là "
               "ràng buộc. Bộ điều khiển bảo vệ các ràng buộc của lò gia nhiệt như nhiệt "
               "độ buồng lửa cực đại và công suất gia nhiệt."))
    b.append(p("Tốc độ cấp liệu được tối đa hóa đến một mục tiêu mong muốn, tuân theo các "
               "ràng buộc của thiết bị. Các đánh đổi giữa độ nghiêm và thông lượng được "
               "xác định tự động bằng tối ưu hóa kinh tế."))
    b.append(p("Áp suất thiết bị được giảm thiểu tuân theo các ràng buộc máy nén và tốc độ "
               "tạo cốc, nhằm tối đa hóa hiệu suất reformate và H2."))
    b.append(p("Tốc độ tuần hoàn H2 được điều chỉnh để duy trì một mục tiêu đã chọn (H2 / "
               "nguyên liệu, áp suất riêng phần H2, hoặc tuần hoàn H2 cực đại)."))
    b.append(p("Việc bổ sung các phương trình động học phản ứng cơ bản có thể được áp dụng "
               "để tăng lợi ích điều khiển và tối ưu hóa bằng Profit Bridge để cập nhật "
               "mô hình trực tuyến. Các mô hình quá trình UniSim của Honeywell hoặc các "
               "mô hình bên thứ ba khác có thể được tích hợp liền mạch để đạt được lợi "
               "ích tối ưu phi tuyến bền vững. Ngoài ra, hệ thống Tối ưu hóa Thời gian "
               "thực ProfitMax có thể cung cấp các mục tiêu tối ưu hóa trạng thái ổn định "
               "cho Profit Controller và Profit Optimizer."))
    b.append(p("Kinh tế. Dựa trên nhiều khảo sát quá trình, lợi ích điển hình nằm trong "
               "khoảng từ 10¢/bbl đến 26¢/bbl nguyên liệu tươi. Thời gian thu hồi vốn điển "
               "hình là 6–18 tháng."))
    b.append(p("Các lắp đặt thương mại. Đã triển khai điều khiển trên 37 thiết bị reform. "
               "Tối ưu hóa mô hình trực tuyến chặt chẽ đã được triển khai trên sáu thiết "
               "bị."))
    b.append(p("Đơn vị cấp phép. Honeywell Industry Solutions."))
    b.append(note("<b>Ghi chú về nguồn.</b> Bản trích xuất chèn ký tự điều khiển làm gãy "
                  "nhiều từ giữa chừng; trang in cho thấy các từ viết liền, nên các dấu "
                  "gạch nối thừa đã được bỏ. Ký hiệu ¢ và các tỷ lệ H2 được giữ nguyên "
                  "theo bản in."))

    # ------------------------------------------------- Catalytic reformer (p34)
    b.append(p("<b>Reform xúc tác</b>"))
    b.append(p("Ứng dụng. Hiệu năng tối ưu của một thiết bị reform xúc tác đạt được nhờ "
               "một hệ thống điều khiển tích hợp các phản ứng điều khiển lò phản ứng với "
               "động lực học tích lũy cốc có khung thời gian dài hơn nhiều. Các tính năng "
               "và tính linh hoạt của hệ thống điều khiển dự báo đa biến Connoisseur dễ "
               "dàng đáp ứng thiết kế điều khiển này. Ứng dụng này phù hợp cho cả chế độ "
               "vận hành chỉ số octan và BTX. Đối với các thiết bị có nguyên liệu hoặc mục "
               "tiêu sản phẩm thay đổi mạnh, công nghệ phân tích cộng hưởng từ của quá "
               "trình (MRA) có thể được áp dụng để cung cấp phân tích PONA liên tục cho "
               "nguyên liệu và phân tích chỉ số octan hoặc thành phần sản phẩm."))
    b.append(p("Chiến lược điều khiển. Vòng điều khiển chính tối đa hóa thông lượng cấp "
               "liệu đồng thời tuân thủ chỉ số octan hoặc mục tiêu thành phần tối thiểu "
               "và duy trì các ràng buộc về lò gia nhiệt, tốc độ tạo cốc và thủy lực. Để "
               "cải thiện hiệu suất thu hồi sản phẩm, áp suất hệ thống được giảm thiểu, "
               "tuân theo giới hạn máy nén tuần hoàn hydro và tốc độ tạo cốc cực đại. Các "
               "giá trị suy diễn về chỉ số octan và tốc độ tạo cốc được dùng và được cập "
               "nhật bằng phân tích nguyên liệu và sản phẩm trong phòng thí nghiệm khi "
               "không có máy phân tích trực tuyến. WAIT của lò phản ứng được duy trì để "
               "đạt mục tiêu chỉ số octan hoặc thành phần; tuy nhiên, nhiệt độ đầu ra của "
               "từng lò gia nhiệt được điều chỉnh khi cần để giảm ràng buộc lò gia nhiệt "
               "và cho phép tăng thông lượng thiết bị."))
    b.append(p("Một bộ điều khiển tích lũy cốc với động lực học dài hạn được dùng để tích "
               "hợp ảnh hưởng của sự tích lũy cốc trên xúc tác và đặt mục tiêu tốc độ tạo "
               "cốc đảm bảo sử dụng tối đa năng lực của hệ thống tái sinh. Các ràng buộc "
               "trong đoạn tái sinh được duy trì bởi điều khiển thiết bị tái sinh, giúp "
               "giảm thiểu hàm lượng oxy của khí tái sinh và điều chỉnh tốc độ xúc tác "
               "theo yêu cầu để duy trì phân bố đốt cháy xúc tác mong muốn và tuân thủ "
               "các ràng buộc thủy lực."))
    b.append(p("Điều khiển thiết bị ổn định và các cột chưng cất bổ sung được đưa vào để "
               "đảm bảo thông lượng thiết bị cực đại. Sự kết hợp giữa các phép tính suy "
               "diễn và máy phân tích trực tuyến được dùng để tuân thủ thông số cột, trong "
               "khi áp suất cột được giảm thiểu nhằm tăng hiệu quả tách và giảm tiêu thụ "
               "năng lượng."))
    b.append(p("Tất cả các bộ điều khiển này được cấu hình trong hệ thống điều khiển "
               "Connoisseur. Không cần thêm phần mềm hay nỗ lực giao diện cho các ứng "
               "dụng tầng này, và không yêu cầu lập trình tùy biến có chi phí bảo trì cao. "
               "Công cụ thích ứng mô hình của Connoisseur giảm việc thử lại sau khi thay "
               "thế xúc tác."))
    b.append(p("Kinh tế. Lợi ích điển hình nằm trong khoảng từ $0.10 đến $0.30/ bbl "
               "nguyên liệu và thời gian thu hồi vốn thường nằm trong vài tháng."))
    b.append(p("Các lắp đặt thương mại. Đã lắp đặt bộ điều khiển đa biến trên 20 thiết bị "
               "reform. Process MRA đã được lắp đặt trên một thiết bị reform."))
    b.append(p("Đơn vị cấp phép. Invensys Performance Solutions."))
    b.append(fig(1, F.fig_f041()))
    b.append(note("<b>Ghi chú về nguồn.</b> Vùng ký tự bị hỏng ở cuối trang 34 trong bản "
                  "trích xuất là các nhãn của sơ đồ Connoisseur; các nhãn này được thể "
                  "hiện trong hình 1. Bản trích xuất cũng chèn ký tự điều khiển làm gãy "
                  "nhiều từ giữa chừng; trang in cho thấy các từ viết liền, nên các dấu "
                  "gạch nối thừa đã được bỏ."))

    # ------------------------------------------------- Catalytic reformer (p35)
    b.append(p("<b>Reform xúc tác</b>"))
    b.append(p("Ứng dụng. Các thiết bị reform xúc tác có thể là nguồn quan trọng cung cấp "
               "thành phần pha xăng hoặc sản xuất BTX cho nhà máy hóa học thơm."))
    b.append(p("Chiến lược. Gói này sử dụng công nghệ điều khiển tiên tiến, mô hình dự "
               "báo và phản hồi từ phòng thí nghiệm để đáp ứng các mục tiêu vận hành cụ "
               "thể và cho phép phản ứng linh hoạt với thay đổi mục tiêu vận hành toàn "
               "nhà máy. Gói gồm sáu mô-đun tích hợp: điều khiển chỉ số octan, điều khiển "
               "nhiệt độ lò phản ứng, điều khiển áp suất, điều khiển tỷ lệ mol H2/HC, điều "
               "khiển phân đoạn và điều khiển đốt lò."))
    b.append(p("Bốn mô-đun đầu tiên có tầm quan trọng đặc biệt vì chúng ảnh hưởng tương "
               "tác đến tuổi thọ xúc tác, hiệu suất thu hồi sản phẩm và chỉ số octan của "
               "reformate. Độ nghiêm, đo bằng chỉ số octan của reformate, được điều khiển "
               "bằng cách thao tác nhiệt độ đầu vào lò phản ứng. Chỉ số octan được dự báo "
               "bởi một mô hình trực tuyến như hàm của tốc độ cấp liệu, nhiệt độ vận hành "
               "và phân tích PONA. Mô hình chỉ số octan được cập nhật trực tuyến dựa trên "
               "các phân tích định kỳ trong phòng thí nghiệm. Áp suất thường được giảm "
               "thiểu theo các ràng buộc vận hành để tăng hiệu suất reformate. Bù cho các "
               "thay đổi áp suất giúp ổn định tốc độ mất hoạt tính của xúc tác."))
    b.append(p("Kinh tế. Điều khiển lò phản ứng reform thường tăng hiệu suất thu hồi, giảm "
               "độ lệch chỉ số octan từ 40% đến 50% và giảm tiêu thụ nhiên liệu. Điều "
               "khiển thiết bị ổn định thường giảm độ lệch chuẩn của Rvp 60% và cho thấy "
               "công suất tháp thấp hơn. Ngoài ra, khả năng nhanh chóng ổn định ở mục "
               "tiêu chỉ số octan mới hỗ trợ tính linh hoạt của nhà lọc dầu."))
    b.append(p("Các lắp đặt thương mại. Đã triển khai các điều khiển này tại một địa điểm."))
    b.append(p("Đơn vị cấp phép. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(2, F.fig_f042()))
    b.append(note("<b>Ghi chú về nguồn.</b> Các nhãn trong sơ đồ ở trang 35 (mô hình RON, "
                  "điều khiển chỉ số octan reformate, điều khiển WAIT và các vòng điều "
                  "khiển khác) được thể hiện trong hình 2. Bản trích xuất chèn ký tự điều "
                  "khiển làm gãy nhiều từ giữa chừng; trang in cho thấy các từ viết liền, "
                  "nên các dấu gạch nối thừa đã được bỏ."))

    # ------------------------------------------------- Geometric process control (p36-37)
    b.append(p("<b>Reform xúc tác (điều khiển quá trình hình học)</b>"))
    b.append(p("Ứng dụng. Nhà máy CRU này có bốn dòng nguyên liệu riêng biệt, mỗi dòng "
               "thay đổi về cả thành phần và tốc độ dòng. Mục tiêu là tối đa hóa thu hồi "
               "chất thơm từ cột cuối, tránh ngập úng ở cột đầu, giảm thiểu vật liệu nặng "
               "trong LPG và duy trì Rvp cùng RON trong giới hạn thông số cho các dòng sản "
               "phẩm reformate. Để đạt được điều này, bao vận hành của bốn lò phản ứng và "
               "bốn cột tách như trong sơ đồ được hiển thị cho người vận hành cùng với "
               "báo động và lời khuyên vận hành được cập nhật thời gian thực nhằm duy trì "
               "liên tục việc đạt được các mục tiêu. Tối ưu hóa thời gian thực (RTO) được "
               "dùng để đưa quá trình tới các điểm tối ưu trong bao vận hành bằng chính "
               "mô hình hình học đó."))
    b.append(p("Thiết bị chủ yếu có điều khiển điều tiết, ngoại trừ một sơ đồ điều khiển "
               "MPC bao phủ chỉ một phần ba phía trên của cột đầu. Động lực học của thiết "
               "bị trở nên phức tạp do một số dòng thu hồi nhiệt có tác dụng duy trì các "
               "nhiễu loạn. Người vận hành xem các cột tách là vấn đề và đòi hỏi một tỷ lệ "
               "thời gian cùng sự chú ý không tương xứng."))
    b.append(p("Điều khiển Quá trình Hình học được dùng để tạo mô hình bao vận hành của các "
               "phần khác nhau của thiết bị. Các mô hình này được thử nghiệm riêng lẻ để "
               "tạo lời khuyên vận hành phù hợp với hiểu biết hiện hành về hành vi quá "
               "trình, sau đó được kết hợp thành một mô hình toàn thiết bị. Người ta quan "
               "sát thấy dự báo rất sớm các vấn đề vận hành tiềm ẩn, chẳng hạn như cảnh "
               "báo 25 phút trước khi ngập cột bắt đầu xuất hiện ở áp suất chênh lệch của "
               "cột, và thường thì lời khuyên vận hành được đưa ra để tránh ngập."))
    b.append(p("Mô hình bao vận hành được tạo từ dữ liệu truy xuất từ lịch sử quá trình và "
               "chất lượng của địa điểm. Từ đó, bằng phân tích trực quan, người ta trích "
               "xuất các khoảng thời gian vận hành trong quá khứ mà tại đó các mục tiêu "
               "mong muốn đã đạt được. Điều này cung cấp định nghĩa cần thiết về vận hành "
               "'bình thường' và đồng thời nắm bắt, dưới dạng một bao hình học phi tuyến, "
               "các mối quan hệ của cả chất lượng quá trình lẫn chất lượng trong phòng thí "
               "nghiệm. Sau đó bao này có thể được dùng vừa làm tiêu chuẩn so sánh để đánh "
               "giá mức độ tốt của vận hành hiện tại, vừa làm bộ dự báo suy diễn để dự báo "
               "chất lượng sẽ thu được từ vận hành quá trình hiện tại, với bất kỳ sai lệch "
               "nào được dùng để đưa ra lời khuyên hành động khắc phục cho các biến quá "
               "trình có thể thao tác."))
    b.append(p("Mô hình hình học được cho là thành viên đầu tiên của một lớp mô hình toán "
               "học mới xử lý các tương tác giữa các dải giá trị của biến thay vì các "
               "tương tác quen thuộc giữa các giá trị của biến. Không cần phương trình "
               "nào, dù là DAE trong mô hình nguyên lý cơ bản (first-principles) hay các "
               "phương trình được tạo ra từ việc ép khớp với một hàm định nghĩa sẵn như "
               "trong mô hình thực nghiệm. Giả định duy nhất được đưa ra với mô hình hình "
               "học là quá trình có khả năng vận hành trong tương lai theo cùng cách đã "
               "vận hành trong quá khứ."))
    b.append(p("Kinh tế. Khả năng điều khiển vận hành của một thiết bị như CRU để đạt các "
               "mục tiêu thường đo bằng phép đo trong phòng thí nghiệm cho phép tối đa hóa "
               "số lượng và chất lượng của các dòng sản phẩm thơm giá trị cao, đồng thời "
               "sản xuất các thành phần pha trộn tùy biến được thiết kế để giúp hỗn hợp "
               "cuối cùng tiến gần hơn đến giới hạn thông số với mức vượt chất lượng giảm. "
               "Sự phụ thuộc vào máy phân tích trực tuyến được giảm. Chúng cung cấp các "
               "phép đo quá trình hữu ích nếu có, nhưng nếu không có thì có thể dùng phép "
               "đo trong phòng thí nghiệm từ quá khứ thay thế. Việc dự báo và tránh các "
               "tình huống bất thường làm tăng khả năng đạt mục tiêu KPI và, trong nhiều "
               "trường hợp, còn góp phần kéo dài tuổi thọ của các hạng mục quan trọng như "
               "xúc tác và tuổi thọ ống lò."))
    b.append(p("Các lắp đặt thương mại. Hai thiết bị vận hành đầy đủ với C:Suite Process "
               "Modeller cho giai đoạn hai của Điều khiển Quá trình Hình học, và khoảng "
               "tám thiết bị khác đang ở các giai đoạn chạy thử khác nhau trong các ngành "
               "từ lọc dầu, hóa chất và thủy tinh đến thực phẩm, dược phẩm và chất bán "
               "dẫn. Hơn 80 nhà máy hiện đang dùng C:Suite Visual Explorer cho giai đoạn "
               "một bắt buộc của Điều khiển Quá trình Hình học. Điều này cải thiện vận hành "
               "bằng cách cho phép tìm quy trình vận hành và giới hạn báo động tốt hơn "
               "trong thời gian ngắn hơn nhiều, cũng như thường xuyên đưa ra các góc nhìn "
               "mới bất ngờ và có giá trị kinh tế về cách thức các quá trình thậm chí đã "
               "quen thuộc thực sự vận hành."))
    b.append(p("Người phát minh và đơn vị cấp phép. Curvaceous Software Limited."))
    b.append(fig(3, F.fig_f043()))
    b.append(note("<b>Ghi chú về nguồn.</b> Mục này tiếp tục sang trang 37 dưới tiêu đề "
                  "tiếp nối 'Reform xúc tác (điều khiển quá trình hình học), tiếp theo'. "
                  "Sơ đồ bốn lò phản ứng và bốn cột tách ở trang 36 được thể hiện trong "
                  "hình 3. Bản trích xuất chèn ký tự điều khiển làm gãy nhiều từ giữa "
                  "chừng; trang in cho thấy các từ viết liền, nên các dấu gạch nối thừa đã "
                  "được bỏ."))

    # ------------------------------------------------- Catalytic reformer octane (p38)
    b.append(p("<b>Chỉ số octan của reform xúc tác</b>"))
    b.append(p("Ứng dụng. Các điều khiển chỉ số octan của reformate dùng độ giảm nhiệt độ "
               "qua các lò phản ứng để suy diễn thành phần nguyên liệu. Các điều chỉnh WAIT "
               "dựa trên mô hình được thực hiện theo thời gian thực, ngay cả trong các "
               "giai đoạn thành phần nguyên liệu thay đổi lớn. Chiến lược này cải thiện "
               "đáng kể so với các cách tiếp cận trước đây cho các thiết bị reform được "
               "cấp naphtha nguyên sinh trực tiếp từ chưng cất dầu thô hoặc từ bồn chứa "
               "theo đồng hồ chạy."))
    b.append(p("Chiến lược điều khiển. Một bộ điều khiển đa biến (MVC) điều chỉnh khí "
               "nhiên liệu để điều khiển nhiệt độ đầu ra lò gia nhiệt và WAIT. Nhiệt độ "
               "đầu vào của từng lò phản ứng có thể được người vận hành hoặc tự động bằng "
               "MVC điều chỉnh lệch để nhận diện ràng buộc lò gia nhiệt. Điều khiển WAIT "
               "được đặt lại bởi điều khiển chỉ số octan dựa trên mô hình."))
    b.append(p("Kinh tế. Giảm 0.5 độ lệch chuẩn của chỉ số octan thường mang lại cải thiện "
               "hiệu suất C5+ khoảng 0.3%, tương đương khoảng 2–4¢/bbl nguyên liệu tươi. "
               "Thời gian thu hồi vốn là vài tháng đối với thiết bị reform 20,000-bpd."))
    b.append(p("Các lắp đặt thương mại. Đã lắp đặt các điều khiển này trên bốn thiết bị "
               "reform bán tái sinh xử lý naphtha nguyên sinh từ nhiều loại dầu thô khác "
               "nhau. Một dự án đang được tiến hành cho thiết bị thứ năm. Kinh nghiệm vận "
               "hành rất tốt."))
    b.append(p("Nhà phát triển/Đơn vị cấp phép. C. F. Picou Associates, Inc., một công ty "
               "liên kết của GE Automation Services."))
    b.append(note("<b>Ghi chú về nguồn.</b> Bản trích xuất chèn ký tự điều khiển làm gãy "
                  "nhiều từ giữa chừng; trang in cho thấy các từ viết liền, nên các dấu "
                  "gạch nối thừa đã được bỏ. Cụm từ cuối đoạn Ứng dụng được dịch sát theo "
                  "cách diễn đạt của bản in."))

    # ------------------------------------------------- Cogeneration plant (p39-40)
    b.append(p("<b>Nhà máy đồng phát</b>"))
    b.append(p("Ứng dụng. Điều khiển tối ưu vòng kín liên tục tối ưu hóa vận hành nhà máy "
               "đồng phát để đạt lợi nhuận tối đa. Phần mềm điều khiển đa biến MVC điều "
               "khiển động nhà máy để đạt và duy trì phát điện ròng được điều phối (tại "
               "điểm bán) bất kể biến động hơi và tải của nhà máy chủ. Hệ thống xác định "
               "cách vận hành nhà máy có lợi nhất dựa trên giá 'theo thời điểm trong "
               "ngày', mức tải, sự xuống cấp của thiết bị và các ràng buộc vận hành. Vận "
               "hành nhà máy càng động và quá trình càng phức tạp thì hệ thống Điều khiển "
               "Tối ưu Vòng kín thời gian thực MVC càng tạo ra nhiều lợi nhuận tăng thêm."))
    b.append(p("Lợi ích."))
    b.append(p("• Điều khiển nhà máy ở điều kiện tối ưu để tối đa hóa lợi nhuận bằng cách "
               "cải thiện hiệu suất nhiệt khoảng 0.5% đến 1.0%"))
    b.append(p("• Đạt vận hành mượt mà hơn nhờ điều khiển tốt hơn trong các ràng buộc về "
               "thiết bị, môi trường và vận hành"))
    b.append(p("• Giảm khối lượng công việc của người vận hành với kiến thức quá trình và "
               "kinh tế hữu ích"))
    b.append(p("• Duy trì điều khiển phát điện ròng theo điều phối, tại điểm bán, bất kể "
               "biến động hơi và công suất của nhà máy chủ, đồng thời cung cấp chi phí "
               "thời gian thực cho bộ phận tiếp thị"))
    b.append(p("• Lập lịch hợp đồng điện và đạt điều khiển phát điện chính xác tại điểm "
               "bán."))
    b.append(p("Tính năng."))
    b.append(p("➤ Thu hẹp khoảng cách giữa tối ưu hóa trạng thái ổn định và vận hành động "
               "của nhà máy"))
    b.append(p("➤ Duy trì các liên khóa và biện pháp bảo vệ hiện có của hệ thống điều "
               "khiển phân tán"))
    b.append(p("➤ Dự báo và điều khiển hành vi động của nhà máy bằng phần mềm điều khiển "
               "dựa trên mô hình."))
    b.append(p("Chế độ giám sát—thời gian thực. GE cấu hình phần mềm MVC dựa trên dữ liệu "
               "và yêu cầu vận hành của cơ sở, dữ liệu riêng của thiết bị, cấu hình điều "
               "khiển nhà máy và các thỏa thuận mua điện để:"))
    b.append(p("• Tự động triển khai các điểm vận hành tối ưu do phần mềm tối ưu của "
               "EfficiencyMap tính toán"))
    b.append(p("• Tự động và liên tục hiệu chỉnh điểm vận hành tối ưu trạng thái ổn định "
               "theo các biến động quá trình thời gian thực"))
    b.append(p("• Giám sát và duy trì vận hành trong các ràng buộc môi trường và vận hành "
               "đã đo, chẳng hạn NOX"))
    b.append(p("• Dự báo ảnh hưởng của các nhiễu loạn đã đo tới nhà máy và thực hiện hành "
               "động khắc phục trước khi nhà máy bị ảnh hưởng"))
    b.append(p("• Duy trì ổn định và an toàn bằng cách giảm đáng kể các biến động quá trình"))
    b.append(p("• Lập lịch các hợp đồng điện khác nhau"))
    b.append(p("• Điều khiển chính xác công suất điện bán/mua tại đường liên kết ở chế độ "
               "khối (MWh) hoặc tức thời (MW) Tiếp theo ▼"))
    b.append(p("• Đảm bảo đáp ứng lịch phát điện và giảm thiểu mất cân bằng."))
    b.append(p("Các lắp đặt thương mại. Hệ thống Điều khiển Tối ưu Vòng kín MVC đã được "
               "lắp đặt tại một số cơ sở đồng phát trong nước."))
    b.append(p("Đơn vị cấp phép. GE Energy, Optimization and Control."))
    b.append(fig(4, F.fig_f044()))
    b.append(note("<b>Ghi chú về nguồn.</b> Ảnh chụp giao diện trong sơ đồ trang 39 được "
                  "thể hiện trong hình 4. Mục này tiếp tục sang trang 40 dưới tiêu đề "
                  "tiếp nối 'Nhà máy đồng phát, tiếp theo', với dấu 'Tiếp theo ▼'. Bản "
                  "trích xuất chèn ký tự điều khiển làm gãy nhiều từ giữa chừng; trang in "
                  "cho thấy các từ viết liền, nên các dấu gạch nối thừa đã được bỏ."))

    return "".join(b)


def body_en():
    b = []

    # ------------------------------------------------- Catalytic reformer (p31)
    b.append(p("<b>Catalytic reformer</b>"))
    b.append(p("Application. Applying advanced process control to catalytic reforming units "
               "is economically advantageous because of the large spread between reactant "
               "values, high operating costs, difficult process dynamics and catalyst "
               "deactivation. Aspen Technology addresses these issues by combining the "
               "DMCplus multivariable control technology and the Aspen Reformer Inferred "
               "Properties Package with the Aspen Plus Optimizer real-time optimization "
               "technology and the kinetic reformer model, Aspen Catref. These technologies "
               "are applied to semi-regenerative, cyclic and continuous reforming units."))
    b.append(p("Strategy. Reformer reactor severity is maintained using the DMCplus "
               "controller with feedback from a measured or inferred octane, while "
               "respecting the critical hydraulic, mechanical and catalyst deactivation "
               "limits. A single DMCplus controller addresses the interaction of severity "
               "and coke laydown control, including catalyst deactivation considerations. "
               "The Aspen Reformer Inferred Property Package calculates severity, coke "
               "laydown rate and heater tubeskin temperatures."))
    b.append(p("Fractionation controls optimize reflux, bottoms temperature and tower "
               "pressure to meet reformate and overhead product specifications such as "
               "reformate Rvp and component control in the overhead. Regenerator control is "
               "provided on continuous circulation units to reduce burn zone peak "
               "temperatures."))
    b.append(p("The Aspen Plus Optimizer system utilizes the Aspen Catref rigorous "
               "catalytic reformer kinetic model of the reactors with catalyst deactivation "
               "and the associated process equipment to calculate the optimum targets for "
               "maximizing unit or complex profitability. Aspen CatRef rigorously simulates "
               "both the reactors and the hydrogen recycle loop. As part of the Aspen Plus "
               "Optimizer unit operation model family, Aspen CatRef can easily be "
               "incorporated into an overall flowsheet including fired heaters and "
               "stabilizer and splitter models, creating a fully integrated model of the "
               "entire catalytic reformer operating unit or complex."))
    b.append(p("Aspen CatRef can be integrated into a model of multiple reformer operations, "
               "such as a model of a full aromatics complex or any one of several processing "
               "scenarios. Aspen Catref is also instrumental for use in planning/LP vector "
               "generation (base and shift vectors), engineering tasks such as feedstock and "
               "catalyst selection, debottlenecking and optimization, and online unit "
               "performance monitoring. Refiners can compare predictions with actual "
               "performance, diagnose problems and identify mechanical efficiency trends "
               "and bottlenecks."))
    b.append(p("Scope of the optimization system can range from a single reactor section to "
               "an operating complex of multiple reformers with multiple upstream and "
               "downstream operations. The optimizing module is “self-maintaining” in that "
               "it automatically updates key model parameters online, thereby maintaining "
               "an accurate process model. Unit-based optimization also has been found to "
               "be particularly profitable for reformers in BTX operation."))
    b.append(p("The Aspen Plus Optimizer software features a combination of an "
               "open-equation modeling system and a robust SQP solver, which solves and "
               "optimizes the reactor and flowsheet simultaneously. The optimization "
               "solution determines the trajectory of optimum operating conditions, which "
               "maximize total profit from current time until catalyst regeneration."))
    b.append(p("Economics. Benefits include improved yields, energy savings, increased "
               "capacity, reduced variation of unit severity, improved product quality and "
               "optimal catalyst usage. Typical benefits range from $0.10 to $0.40/bbl. of "
               "feed. Simple payback is usually less than 12 months."))
    b.append(p("Commercial installations. AspenTech has installed over 28 reformers, five "
               "of which utilize the Aspen Reformer Inferred Property Package. There are "
               "six closed-loop, real-time optimization applications and five commercial "
               "installations of Aspen CatRef (either online or offline)."))
    b.append(p("Licensor. Aspen Technology, Inc."))
    b.append(note("<b>Source note.</b> The text extraction inserts control characters that "
                  "split many words mid-word (for example 'reform-ing', 'dynam-ics', "
                  "'deactiva-tion'); the printed page shows continuous words, so the stray "
                  "hyphens are removed here. The two capitalizations of the Aspen CatRef "
                  "model name are kept as printed."))
    b.append(note("<b>Site chrome.</b> The navigation line and the mail link repeat at the "
                  "top and bottom of the source page; they are site navigation and a mail "
                  "link, not handbook prose, and are omitted."))

    # ------------------------------------------------- Catalytic reformer (p32)
    b.append(p("<b>Catalytic reformer</b>"))
    b.append(p("Application. Emerson’s multivariable model predictive control (MPC) of "
               "naphtha catalytic reforming units offers significant benefits for "
               "continuous, semiregenerator and fully-regenerator type units. Objectives "
               "for the controls include:"))
    b.append(p("• Maximize feed rate against unit constraints at required product quality "
               "when desired"))
    b.append(p("• Maximize reformate yield at the required severity and quality "
               "specifications"))
    b.append(p("• Minimize unit energy consumption"))
    b.append(p("• Meet required cycle length between regenerations (semiregen units)."))
    b.append(p("PredictPro control functions typically implemented for reformers include:"))
    b.append(p("➤ Naphtha pretreater controls to stabilize feed quality and control the "
               "aromatic precursors in the reformer feed to the desired target"))
    b.append(p("➤ Heater controls that stabilize outlet temperatures and minimize excess "
               "air"))
    b.append(p("➤ Reforming section controls that control severity by adjusting reactor "
               "inlet temperatures, hydrogen circulation, feed rate and reactor pressure, "
               "up to the catalyst coking limit"))
    b.append(p("➤ Stabilizer controls that control bottoms Rvp or C4 compositions and "
               "overhead C5s to target."))
    b.append(p("PredictPro is one of the process optimization technologies that powers "
               "Emerson’s PlantWeb digital plant architecture to improve plant throughput "
               "while reducing cost."))
    b.append(p("Strategy. PredictPro is a model predictive controller. A standard naphtha "
               "reformer control strategy may incorporate pretreater controls, reactor "
               "controls and multiple column controls. A coordinator manages the complex "
               "interaction of constraints and controllers. Pretreater controls are designed "
               "to control aromatic precursors and the feed boiling range to maximize "
               "desired reformate production at the target octane and product quality "
               "specifications. These product quality limits may include maximum benzene "
               "composition and end point."))
    b.append(p("The reactor controls include inferential models of reformer octane and "
               "catalyst coke/activity. These models are used in conjunction with available "
               "online analyzers or laboratory updates to provide feedback to the control "
               "system. The reactor-manipulated variables typically include reformer feed "
               "rate, reactor inlet temperatures, recycle hydrogen flow and separator "
               "pressure. Constraints will usually include reactor bed and heater limits, "
               "compressor limits, catalyst regenerator limits (continuous regen units) and "
               "downstream columns. Reactor controls will stabilize the reformer octane at "
               "the desired target and permit maximizing feed rate or C5+ yield, depending "
               "on current unit objectives."))
    b.append(p("Heater controls will maximize current heater thermal efficiencies by "
               "controlling excess air within maximum CO and minimum O2 constraints. "
               "Feedforward compensation is automatically provided for detected changes in "
               "fuel gas composition, feed rate and inlet temperature target changes."))
    b.append(p("Column controls will adjust reflux, reboilers and pressure to meet the "
               "target reformate Rvp and gas plant product compositions at minimum energy. "
               "Inferential composition models provide feedback for the controls along "
               "with available online analyzers."))
    b.append(p("Commercial installations. Controls have been installed on one commercial "
               "unit."))
    b.append(p("Benefits. Reformer advanced controls typically produce economic savings "
               "from the following sources:"))
    b.append(p("• Additional capacity"))
    b.append(p("• Longer reactor run lengths for semiregen units"))
    b.append(p("• More stable reformate octane control"))
    b.append(p("• Higher C5+ yield"))
    b.append(p("• Lower specific energy consumption."))
    b.append(p("Benefits for these control functions are normally in the range of "
               "$0.10–0.15 per barrel of feed."))
    b.append(p("Licensor. Emerson Process Management."))
    b.append(note("<b>Source note.</b> The text extraction inserts control characters that "
                  "split many words mid-word (for example 'contin-uous', 'Object-ives', "
                  "'opera-tions'); the printed page shows continuous words, so the stray "
                  "hyphens are removed here. The C5+ notation and the CO and O2 limits are "
                  "kept as printed."))

    # ------------------------------------------------- Catalytic reformer (p33)
    b.append(p("<b>Catalytic reformer</b>"))
    b.append(p("Application. Reforming units provide significant advanced control benefits "
               "because of the high value attached to reformate octane and hydrogen, "
               "expensive operating costs and difficult multivariable interactions. "
               "Honeywell’s Profit Controller, based on Robust Multivariable Predictive "
               "Control Technology (RMPCT), is used in these applications for online "
               "control and economic optimization. This advanced algorithm minimizes tuning "
               "requirements and maintains good control under changing conditions and model "
               "error. Model identification is available online using Profit Stepper and "
               "offline using Profit Design Studio. Multiple Profit Controllers can be "
               "dynamically coordinated by an upper-level Profit Optimizer, which also uses "
               "Profit Controller algorithms. The reforming unit reactor control and "
               "optimization technologies are applicable to both gasoline and BTX units, "
               "and handle regenerative, semiregenerative and continuous reformers."))
    b.append(p("Strategy. Proven calculations and modeling technology provide the following "
               "online calculations:"))
    b.append(p("• Weighted average bed temperature (WAIT)"))
    b.append(p("• Product octane"))
    b.append(p("• Product Rvp"))
    b.append(p("• Catalyst coking rate."))
    b.append(p("A Profit Controller application provides the following control functions:"))
    b.append(p("Reactor inlet temperatures are controlled to maintain the WAIT within a "
               "range and, if desired, to enforce a desired reactor temperature profile."))
    b.append(p("Octane is controlled when the WAIT and temperature profile are not "
               "constraints. The controller protects heater constraints such as maximum "
               "firebox temperatures and heater duties."))
    b.append(p("Feed rate is maximized up to a desired target, subject to unit constraints. "
               "Trade-offs between severity and throughput are determined automatically "
               "with economic optimization."))
    b.append(p("Unit pressure is minimized subject to compressor and coking rate "
               "constraints, to maximize reformate and H2 yields."))
    b.append(p("H2 recycle rate is adjusted to maintain a selected target (H2 / feed, H2 "
               "partial pressure, or maximum H2 recycle)."))
    b.append(p("The addition of fundamental kinetic reaction equations may be applied to "
               "enhance control and optimization benefits using Profit Bridge for online "
               "model updating. Honeywell’s UniSim process models or other third-party "
               "models can be integrated seamlessly to achieve sustainable nonlinear "
               "optimization benefits. In addition, the ProfitMax Real-Time Optimization "
               "system can provide steady-state optimization targets to Profit Controller "
               "and Profit Optimizer."))
    b.append(p("Economics. Based on numerous process surveys, typical benefits range from "
               "10¢/bbl to 26¢/bbl of fresh feed. Typical project payback periods are 6–18 "
               "months."))
    b.append(p("Commercial installations. Controls have been implemented on 37 reformer "
               "units. Rigorous online model optimization has been implemented on six "
               "units."))
    b.append(p("Licensor. Honeywell Industry Solutions."))
    b.append(note("<b>Source note.</b> The text extraction inserts control characters that "
                  "split many words mid-word (for example 'applica-tions', 'optimiza-"
                  "tion'); the printed page shows continuous words, so the stray hyphens "
                  "are removed here. The ¢ signs and the H2 ratios are kept as printed."))

    # ------------------------------------------------- Catalytic reformer (p34)
    b.append(p("<b>Catalytic reformer</b>"))
    b.append(p("Application. Optimal performance of a catalytic reformer is achieved with "
               "a control system that integrates the reactor control responses with the "
               "much longer time horizon dynamics of coke accumulation. The features and "
               "flexibility of the Connoisseur multivariable predictive control system "
               "easily address this control design. This application is suitable for both "
               "octane and BTX operating modes. For units with highly varying feedstocks or "
               "product targets, Process magnetic resonance analyzer (MRA) technology can "
               "be applied to provide continuous feed PONA analysis and product octane or "
               "composition analysis."))
    b.append(p("Control strategy. The primary control loop maximizes feed throughput while "
               "honoring the minimum octane or composition target and maintaining heater, "
               "coking rate and hydraulic constraints. To improve product yields, the "
               "system pressure is minimized, subject to hydrogen recycle compressor "
               "limits, and maximum coking rates. Octane and coking rate inferentials are "
               "used, and updated with laboratory feed and product analysis when online "
               "analyzers are not available. The reactor WAIT is maintained to achieve the "
               "octane or composition targets; however, the individual heater outlet "
               "temperatures are adjusted as needed to relieve heater constraints and allow "
               "increased unit throughput."))
    b.append(p("A coke laydown controller with long-term dynamics is used to integrate the "
               "effects of coke accumulation on the catalyst and set a coking rate target "
               "that ensures the maximum capacity of the regeneration system is utilized. "
               "Constraints in the regenerator section are maintained by the regenerator "
               "control which minimizes the regeneration gas oxygen content and adjusts the "
               "catalyst rate as required to maintain the desired catalyst burn profile and "
               "honor hydraulic constraints."))
    b.append(p("Stabilizer and additional distillation column controls are included to "
               "ensure maximum unit throughput. A combination of inferential calculations "
               "and online analyzers are used to honor column specifications while column "
               "pressures are minimized to increase separation efficiency and reduce energy "
               "usage."))
    b.append(p("All these controllers are configured in the Connoisseur control system. No "
               "additional software or interface efforts are needed for these cascaded "
               "applications, and high maintenance custom programming is not required. "
               "Connoisseur’s model adaptation tool reduces the re-testing upon catalyst "
               "replacement."))
    b.append(p("Economics. Typical benefits range between $0.10 and $0.30/ bbl of feed and "
               "payback periods are typically within several months."))
    b.append(p("Commercial installations. Multivariable controllers has been installed on "
               "20 reformers. Process MRA has been installed on one reformer."))
    b.append(p("Licensor. Invensys Performance Solutions."))
    b.append(fig(1, F.fig_f041()))
    b.append(note("<b>Source note.</b> The block of garbled characters at the end of page "
                  "34 in the text extraction is the set of labels inside the Connoisseur "
                  "diagram; those labels are represented in Figure 1. The extraction also "
                  "inserts control characters that split many words mid-word (for example "
                  "'perfor-mance', 'con-trol'); the printed page shows continuous words, so "
                  "the stray hyphens are removed here."))

    # ------------------------------------------------- Catalytic reformer (p35)
    b.append(p("<b>Catalytic reformer</b>"))
    b.append(p("Application. Catalytic reforming units may be a key source of gasoline "
               "blend stock or may produce BTX for an aromatics plant."))
    b.append(p("Strategy. This package employs advanced control technology, predictive "
               "models and laboratory feedback to meet specific operating targets and to "
               "permit flexible response to changes in plantwide operating goals. The "
               "package consists of six integrated modules: octane control, reactor "
               "temperature control, pressure control, H2/HC mole ratio control, "
               "fractionation control and furnace firing control."))
    b.append(p("The first four modules are of special importance because they interactively "
               "affect catalyst life, product yield and reformate octane. Severity, as "
               "measured by reformate octane, is controlled by manipulation of reactor "
               "inlet temperatures. Octane is predicted by an online model as a function of "
               "feed rate, operating temperatures and PONA analysis. The octane model is "
               "updated online based upon periodic lab analyses. Pressure is normally "
               "minimized against operating constraints to increase reformate yield. "
               "Compensation for pressure changes aids in stabilizing catalyst deactivation "
               "rate."))
    b.append(p("Economics. Reforming reactor controls typically increase yield, reduce "
               "octane number deviation by 40% to 50% and decrease fuel consumption. "
               "Stabilizer controls typically reduce Rvp standard deviation by 60% and "
               "result in lower tower duty. In addition, the ability to quickly line-out on "
               "new octane targets aids refinery flexibility."))
    b.append(p("Commercial installations. These controls have been implemented at one "
               "location."))
    b.append(p("Licensor. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(2, F.fig_f042()))
    b.append(note("<b>Source note.</b> The labels inside the diagram on page 35 (the RON "
                  "model, reformate octane control, reactor WAIT controls and the other "
                  "control loops) are represented in Figure 2. The extraction inserts "
                  "control characters that split many words mid-word (for example 'key "
                  "source', 'opera-ting'); the printed page shows continuous words, so the "
                  "stray hyphens are removed here."))

    # ------------------------------------------------- Geometric process control (p36-37)
    b.append(p("<b>Catalytic reformer (geometric process control)</b>"))
    b.append(p("Application. This refinery CRU had four separate feed streams, each of "
               "which was variable in both composition and flowrate. The objectives were "
               "to maximize aromatics recovery from the final column, avoid flooding in "
               "the first column, minimize heavy material in LPG and maintain Rvp and RON "
               "within specification limits for the reformate product streams. To achieve "
               "this, the operating envelope of the four reactors and four separation "
               "columns shown in the diagram was displayed to the process operator together "
               "with alarms and operating advice updating in real time to maintain "
               "continuous achievement of objectives. Real-time optimization (RTO) was used "
               "to drive the process toward optima within the operating envelope using the "
               "same geometric model."))
    b.append(p("The unit had predominantly regulatory controls with the exception of an "
               "MPC control scheme covering the top third only of the first column. Unit "
               "dynamics were complicated by a number of heat recovery streams that had the "
               "effect of perpetuating disturbances. Operators considered the separation "
               "columns to be problematic and requiring a disproportionate amount of their "
               "time and attention."))
    b.append(p("Geometric Process Control was used to create models of the operating "
               "envelopes of different parts of the unit. These were tested individually "
               "for generating operating advice consistent with the then-current "
               "understanding of process behavior and subsequently combined into one "
               "whole-of-unit model. Very early prediction of potential operating problems "
               "were observed, such as 25 minutes warning of column flooding before the "
               "column differential pressure began to change with, frequently, operating "
               "advice being given to avoid the flood."))
    b.append(p("The operating envelope model was created with data retrieved from the "
               "site’s process and quality historians. From this were extracted, by visual "
               "analysis, intervals of operation in the past when the desired objectives "
               "had been achieved. This provided the necessary definition of “normal” "
               "operation and simultaneously captured, in the form of a nonlinear geometric "
               "envelope, the relationships between both process and laboratory qualities. "
               "The envelope could then be used both as a comparator to judge goodness of "
               "the current operation and as an inferential predictor to predict the "
               "qualities that would result from the current process operation with any "
               "mismatch used to advise corrective action to the manipulable process "
               "variables."))
    b.append(p("The geometric model is believed to be the first member of a new class of "
               "mathematical models that deal with the interactions between the ranges of "
               "values of variables rather than the familiar interactions between the "
               "values of variables. No equations, either DAEs in a first-principles model "
               "or those generated from forced fits to a predefined function as in an "
               "empirical model, were required. The only assumption made with geometric "
               "models is that the process is capable of performing in the future in the "
               "same way that it has in the past."))
    b.append(p("Economics. Being able to control operation of a unit such as a CRU to "
               "achieve objectives normally measured by laboratory measurements allows "
               "maximizing quantity and quality of high-value aromatic product streams and "
               "also production of customized blending components designed to allow the "
               "final blend to be closer to specification limits with reduced quality "
               "give-away. Dependency on online analyzers is reduced. They provide useful "
               "process measurements if available but, if unavailable, laboratory "
               "measurements from the past can be used instead. Prediction and avoidance of "
               "abnormal situations increase achieving KPI targets and, in many cases, also "
               "contributes to longer lifetimes for critical items such as catalyst and "
               "furnace tube-life."))
    b.append(p("Commercial installations. Two units are fully operational with C:Suite "
               "Process Modeller for the second stage of Geometric Process Control, and "
               "about eight others are in various stages of commissioning across industries "
               "ranging from refining, chemicals and glass through food, pharmaceuticals and "
               "semiconductors. Over 80 plants are now using the C:Suite Visual Explorer "
               "for the prerequisite first stage of Geometric Process Control. This improves "
               "operations by allowing finding better operating procedure and alarm limits "
               "in much less time, as well as by frequently providing surprising and "
               "economically valuable new insights into how even well-known processes "
               "actually operate."))
    b.append(p("Inventor and licensor. Curvaceous Software Limited."))
    b.append(fig(3, F.fig_f043()))
    b.append(note("<b>Source note.</b> The entry continues on page 37 under the running head "
                  "“Catalytic reformer (geometric process control), continued”. The diagram "
                  "of four reactors and four separation columns on page 36 is represented in "
                  "Figure 3. The extraction inserts control characters that split many words "
                  "mid-word (for example 'opera-tions', 'com-bined'); the printed page shows "
                  "continuous words, so the stray hyphens are removed here."))

    # ------------------------------------------------- Catalytic reformer octane (p38)
    b.append(p("<b>Catalytic reformer octane</b>"))
    b.append(p("Application. The reformate octane controls use the temperature drops across "
               "the reactors to infer feed composition. Model-based WAIT adjustments are "
               "made on a real-time basis, even during periods of major changes in feed "
               "composition. This strategy represents a significant improvement over "
               "previous approaches for reformers that are fed virgin naphthas directly "
               "from crude distillation or from tank on running gauge."))
    b.append(p("Control strategy. A multivariable controller (MVC) adjusts the fuel gas to "
               "control heater outlet temperatures and the WAIT. The individual reactor "
               "inlet temperatures can be biased by the operator or automatically by the "
               "MVC for heater constraint recognition. The WAIT control is reset by the "
               "model-based octane control."))
    b.append(p("Economics. A reduction in octane number standard deviation of 0.5 results "
               "typically in a C5+ yield improvement of about 0.3%, which is worth about "
               "2–4¢/bbl of fresh feed. Payback is a few months for a 20,000-bpd reformer."))
    b.append(p("Commercial installations. These controls were installed in four semiregen "
               "reformers that handle virgin naphtha from a wide variety of crudes. A "
               "project is underway for a fifth unit. Operating experience has been "
               "excellent."))
    b.append(p("Developer/Licensor. C. F. Picou Associates, Inc., an affiliate of GE "
               "Automation Services."))
    b.append(note("<b>Source note.</b> The text extraction inserts control characters that "
                  "split many words mid-word (for example 'com-position', 'improve-ment'); "
                  "the printed page shows continuous words, so the stray hyphens are removed "
                  "here. The phrase “from tank on running gauge” at the end of the "
                  "Application paragraph is kept as printed."))

    # ------------------------------------------------- Cogeneration plant (p39-40)
    b.append(p("<b>Cogeneration plant</b>"))
    b.append(p("Application. Closed-loop optimal control continuously optimizes "
               "cogeneration plant operation for maximum profitability. The MVC "
               "multivariable control software dynamically controls the plant to achieve "
               "and maintain dispatched net generation (at the point of sale) irrespective "
               "of host steam and load variations. The system determines the most profitable "
               "way to operate the plant given “time-of-day” prices, load levels, equipment "
               "degradation and operational constraints. The more dynamic the plant "
               "operation and the more complex the process, the more the MVC real-time "
               "Closed-Loop Optimal Control system will generate increased profits."))
    b.append(p("Benefits."))
    b.append(p("• Control the plant at optimal conditions to maximize profitability by "
               "improving heat rate performance by an estimated 0.5% to 1.0%"))
    b.append(p("• Achieve smoother operations by better control within equipment, "
               "environmental and operational constraints"))
    b.append(p("• Reduce operators work load with useful process and economic knowledge"))
    b.append(p("• Maintain control of net generation, per dispatch, at the point of sale, "
               "irrespective of host steam and power variations and provide real-time costs "
               "to marketing"))
    b.append(p("• Schedule power contracts and achieve accurate generation control at the "
               "point of sale."))
    b.append(p("Features."))
    b.append(p("➤ Closes the gap between steady-state optimization and dynamic plant "
               "operations"))
    b.append(p("➤ Maintains existing distributed control system interlocks and safeguards"))
    b.append(p("➤ Predicts and controls plant dynamic behavior using model-based control "
               "software."))
    b.append(p("Real-time—supervisory mode. GE configures the MVC software based on "
               "facility operating data and requirements, equipment-specific data, plant "
               "control configuration and power purchase agreements to:"))
    b.append(p("• Implement automatically the optimum operating points calculated by the "
               "EfficiencyMap’s optimizer software"))
    b.append(p("• Correct automatically and continuously the steady-state optimal operating "
               "point for real-time process variations"))
    b.append(p("• Monitor and maintain operations within measured environmental and "
               "operating constraints such as NOX"))
    b.append(p("• Predict effects of measured disturbances to the plant and take corrective "
               "action before the plant is affected"))
    b.append(p("• Maintain stability and safety by significantly reducing process "
               "variations"))
    b.append(p("• Schedule different power contracts"))
    b.append(p("• Control power sold/purchased at the tie-line precisely in either block "
               "(MWh) or instantaneous (MW) modes Continued ▼"))
    b.append(p("• Ensure that generating schedules are met and imbalances minimized."))
    b.append(p("Commercial installations. The MVC Closed-Loop Optimal Control system has "
               "been installed at several domestic cogeneration facilities."))
    b.append(p("Licensor. GE Energy, Optimization and Control."))
    b.append(fig(4, F.fig_f044()))
    b.append(note("<b>Source note.</b> The interface screenshot in the diagram on page 39 "
                  "is represented in Figure 4. The entry continues on page 40 under the "
                  "running head “Cogeneration plant, continued”, marked “Continued ▼”. The "
                  "extraction inserts control characters that split many words mid-word (for "
                  "example 'maxi-mize', 'opera-tions'); the printed page shows continuous "
                  "words, so the stray hyphens are removed here."))

    return "".join(b)
