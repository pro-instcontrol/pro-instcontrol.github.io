# -*- coding: utf-8 -*-
from hp_common import fig, note, p
import hpfig08 as F


def body_vi():
    b = []

    # ------------------------------------------------------------ Fractionator
    b.append(p("<b>Tháp phân đoạn</b>"))
    b.append(p("Ứng dụng. SmartProcess Distillation Optimizer kết hợp điều khiển dự "
               "báo mô hình (MPC), bao gồm các phép đo suy diễn, và các mô-đun điều "
               "khiển điều chỉnh tiên tiến để tối ưu hóa vận hành của bất kỳ cột chưng "
               "cất hai sản phẩm nào. LP tích hợp tối ưu hóa các mục tiêu của cột nhằm "
               "tối đa hóa một hàm mục tiêu đã chọn, chẳng hạn lợi nhuận tối đa hoặc "
               "thông lượng tối đa."))
    b.append(p("Chiến lược. Một bộ mô-đun được thiết kế sẵn theo tiêu chuẩn được dùng "
               "để tính toán các biến ràng buộc và biến điều khiển chính của cột chưng "
               "cất, bao gồm:"))
    b.append(p("• Nhiệt độ đã bù áp suất"))
    b.append(p("• Lưu lượng hồi lưu bên trong"))
    b.append(p("• Lưu lượng hơi và lỏng bên trong"))
    b.append(p("• Tải của thiết bị đun lại và thiết bị ngưng tụ"))
    b.append(p("• Ngập do tia chất lỏng"))
    b.append(p("• Các tỷ lệ vận hành chính: V/F, Q/F, R/D, D/F, v.v."))
    b.append(p("Hai khối thần kinh được cấu hình sẵn được đưa vào làm “cảm biến mềm” "
               "để ước tính tạp chất ở đầu và đáy theo thời gian thực dựa trên dữ liệu "
               "phòng thí nghiệm lịch sử hoặc dữ liệu máy phân tích trực tuyến. Khối "
               "MPC điều chỉnh tối đa bốn biến thao tác, thường gồm: cấp liệu, tỷ lệ "
               "chưng cất so với cấp liệu, lưu lượng thiết bị đun lại hoặc hồi lưu, "
               "và áp suất. Bộ tối ưu MPC nhúng được thiết lập để vận hành ở một hoặc "
               "nhiều chế độ, cho phép người vận hành chọn giữa các chế độ khác nhau "
               "nhằm đạt được các mục tiêu vận hành khác nhau."))
    b.append(p("Các lắp đặt thương mại. Các mô-đun công nghệ khác nhau từ SmartProcess "
               "Distillation Optimizer đã được lắp đặt trên hơn ba cột chưng cất trên "
               "toàn thế giới."))
    b.append(p("Lợi ích. Các lợi ích điển hình của điều khiển tiên tiến khi sử dụng "
               "SmartProcess Distillation Optimizer gồm tăng công suất 3–10%, giảm "
               "2–5% năng lượng trên mỗi đơn vị cấp liệu và giảm 50–80% độ lệch chuẩn "
               "của các biến chất lượng chính."))
    b.append(p("Đơn vị cấp phép. Emerson Process Management."))
    b.append(fig(1, F.fig_f081()))
    b.append(note("<b>Ghi chú về nguồn.</b> Bản trích xuất văn bản chèn ký tự điều "
                  "khiển làm gãy nhiều từ giữa chừng; trang in cho thấy các từ viết "
                  "liền nên các dấu gạch nối thừa đã được bỏ. Sơ đồ trên PDF trang 66 "
                  "được vẽ lại dạng vector đơn giản hóa, với nhãn bên trong được rút "
                  "gọn để dễ đọc. Thanh điều hướng web và biểu ngữ quảng cáo liên "
                  "kết gửi thư là giao diện trang web, không phải nội dung sổ tay, nên "
                  "được bỏ qua."))

    # ----------------------------------------------- Fractionator (crude), I
    b.append(p("<b>Tháp phân đoạn (dầu thô)</b>"))
    b.append(p("Ứng dụng. Hệ thống điều khiển cấu trúc dầu thô sử dụng sự kết hợp giữa "
               "điều khiển quá trình tiên tiến và các công nghệ khác nhằm tối đa hóa "
               "lợi nhuận và cải thiện vận hành các tháp phân đoạn dầu thô. Hệ thống "
               "đặc biệt phù hợp để giảm thiểu ảnh hưởng của các đợt chuyển đổi cấp dầu "
               "thô. Hệ thống áp dụng công nghệ phân tích cộng hưởng từ quá trình (MRA) "
               "cho các phép phân tích thành phần dòng không xâm lấn, được tích hợp "
               "chặt chẽ với điều khiển đa biến mạnh mẽ và tối ưu hóa trực tuyến dựa "
               "trên phương trình."))
    b.append(p("Chiến lược điều khiển. Công nghệ MRA quá trình giám sát thành phần các "
               "dòng dầu thô/cấp liệu và chưng cất. Đây là kỹ thuật không xâm lấn, chỉ "
               "yêu cầu một dòng mẫu liên tục và chuẩn bị mẫu cơ bản. Chỉ cần một máy "
               "phân tích để lấy mẫu nhiều dòng trong vài phút, từ đó giảm nhu cầu về "
               "các máy phân tích phòng thí nghiệm phức tạp. Phân tích dầu thô cấp liệu "
               "cung cấp thông tin đặc trưng hóa dầu thô, giúp bộ điều khiển đa biến bù "
               "cho các đợt chuyển đổi cấp liệu. Phép phân tích có thể được tích hợp "
               "vào bộ điều khiển đa biến để điều khiển dự báo tháp dầu thô và tháp "
               "chân không."))
    b.append(p("Bộ điều khiển đa biến, với bộ tối ưu lập trình tuyến tính (LP), tối đa "
               "hóa thông lượng cấu trúc (khi áp dụng), kiểm soát chất lượng sản phẩm, "
               "tăng sản lượng các sản phẩm có giá trị cao hơn và đẩy các tháp tới "
               "điều kiện tối ưu cục bộ, tuân thủ các ràng buộc về lò gia nhiệt, ngập "
               "tháp và các ràng buộc thông lượng khác. Các cột đầu nhẹ, cột tách "
               "naphtha và cân bằng lưu lượng qua các đường ống lò gia nhiệt cũng có "
               "thể được đưa vào phạm vi điều khiển. Chất lượng sản phẩm cho bộ điều "
               "khiển đa biến có thể do máy phân tích trực tuyến cung cấp hoặc từ các "
               "phép tính thuộc tính suy diễn được phát triển bổ sung cho hoặc thay "
               "thế công nghệ MRA quá trình."))
    b.append(p("Mặc dù giải pháp của Invensys độc lập với công nghệ điều khiển, phần "
               "mềm Connoisseur MPC thường được sử dụng. Phần mềm này cung cấp nhiều "
               "tính năng với một khoản phí cấp phép duy nhất. Các tính năng đó gồm "
               "công nghệ thích ứng thời gian thực, nhiều bộ và loại mô hình, cùng môi "
               "trường lập trình vĩ mô thời gian thực tích hợp. Các mô hình mạng thần "
               "kinh RBF phi tuyến và khả năng logic mờ cũng có sẵn. Hệ thống bao gồm "
               "cơ sở dữ liệu lịch sử thời gian thực với khả năng tạo xu hướng tốt và "
               "loại bỏ các nhiễu loạn không đo được thường gặp khi chuyển đổi dầu thô "
               "nhờ các mô hình dạng hồi quy tự hồi với đầu vào ngoại sinh (ARX). Loại "
               "mô hình này thường có khả năng loại bỏ nhiễu loạn không đo được vượt "
               "trội so với các sơ đồ điều khiển dựa trên mô hình đáp ứng xung hữu hạn "
               "(FIR) không tham số."))
    b.append(p("Khi Mô hình hóa trực tuyến nghiêm ngặt với Tối ưu hóa dựa trên phương "
               "trình (ROMeo) được kết hợp với bộ điều khiển đa biến, vận hành tối ưu "
               "toàn nhà máy theo thời gian thực được duy trì liên tục ngay cả khi có "
               "các đợt chuyển đổi dầu thô. ROMeo là môi trường mô hình hóa và tối ưu "
               "hóa hiện đại, cung cấp giao diện người dùng chung cho mọi khía cạnh "
               "của ứng dụng tối ưu hóa thời gian thực. Người dùng làm việc trong môi "
               "trường này để hoàn thiện mô hình hóa sơ đồ dòng chảy, cấu hình đối "
               "chiếu dữ liệu, xác định hàm mục tiêu kinh tế và cấu hình các tác vụ "
               "lập lịch trình và tuần tự hóa để thực thi theo thời gian thực."))
    b.append(p("Hệ thống điều khiển cấu trúc dầu thô tích hợp MRA và tối ưu hóa điều "
               "khiển đa biến có thể đẩy cấu trúc áp sát các ràng buộc tối ưu, từ đó "
               "tối đa hóa lợi nhuận ngay cả trong các đợt chuyển đổi dầu thô. Kết quả "
               "có thể là khoản tiết kiệm đáng kể cho mỗi lần chuyển đổi, vì sự gián "
               "đoạn điển hình 4–8 giờ về cơ bản được loại bỏ."))
    b.append(p("Kinh tế. Bao gồm bù chuyển đổi dầu thô và tối ưu hóa cấu trúc, lợi ích "
               "tổng thể nằm trong khoảng từ $0.1 đến $0.2/bbl cấp liệu. Ngoài ra, độ "
               "ổn định của nhà máy được cải thiện với ít sự can thiệp của người vận "
               "hành hơn. Thời gian thu hồi vốn của dự án thường chỉ vài tháng."))
    b.append(p("Các lắp đặt thương mại. ROMeo được lắp đặt tại năm cấu trúc dầu thô, "
               "MRA quá trình tại ba cấu trúc dầu thô, và các ứng dụng điều khiển đa "
               "biến tại 25 cấu trúc, bao gồm cấu trúc dầu thô lớn nhất thế giới tại "
               "Ả Rập Xê Út."))
    b.append(p("Đơn vị cấp phép. Invensys Performance Solutions."))
    b.append(fig(2, F.fig_f082()))
    b.append(note("<b>Ghi chú về nguồn.</b> Mục này kéo dài từ PDF trang 67 sang 68, "
                  "với tiêu đề tiếp nối được in trên trang 68. Sơ đồ trang 67 được vẽ "
                  "lại dạng vector đơn giản hóa. Các từ bị gãy giữa chừng do trích "
                  "xuất văn bản đã được ghép lại theo trang in. Thanh điều hướng web "
                  "và biểu ngữ quảng cáo liên kết gửi thư được bỏ qua vì là giao diện "
                  "trang web, không phải nội dung sổ tay."))

    # ---------------------------------------------- Fractionator (crude), II
    b.append(p("<b>Tháp phân đoạn (dầu thô)</b>"))
    b.append(p("Ứng dụng. Mục tiêu chính của điều khiển tháp phân đoạn cấu trúc dầu thô "
               "là vận hành trong điều kiện an toàn và ổn định, đồng thời tối đa hóa "
               "sản xuất các sản phẩm có giá trị cao hơn. Mục tiêu thứ hai là giảm "
               "thiểu tiêu thụ năng lượng. Trong một số điều kiện, cần tối đa hóa tốc "
               "độ nạp dầu thô. Honeywell’s Profit Controller, dựa trên Công nghệ Điều "
               "khiển Dự báo Đa biến Mạnh mẽ (RMPCT), được dùng trong các ứng dụng này "
               "để điều khiển trực tuyến và tối ưu hóa kinh tế. Thuật toán tiên tiến "
               "này giảm thiểu yêu cầu chỉnh định và duy trì điều khiển tốt trong điều "
               "kiện thay đổi và sai số mô hình. Nhận dạng mô hình có sẵn trực tuyến "
               "bằng Profit Stepper và ngoại tuyến bằng Profit Design Studio. Nhiều "
               "Profit Controller có thể được phối hợp động bởi một Profit Optimizer "
               "cấp cao, bộ này cũng dùng thuật toán Profit Controller. Các điều "
               "khiển lò phản ứng này có thể được tích hợp động với các điều khiển "
               "khác của cấu trúc dầu thô, chẳng hạn điều khiển các tháp đầu nhẹ, và "
               "với điều khiển cấu trúc chân không hoặc các cấu trúc lọc dầu khác."))
    b.append(p("Chiến lược. Bộ tối ưu tích hợp của Profit Controller được cấu hình để "
               "tối ưu giá trị sản phẩm tổng, tối ưu thu hồi nhiệt và tối đa hóa cấp "
               "liệu. Hệ thống gồm các chức năng sau:"))
    b.append(p("Tối ưu hóa gia nhiệt sơ bộ. Robust Preheat Maximization (RPM) được dùng "
               "trong đoạn gia nhiệt sơ bộ để tạo nhiệt độ cao nhất có thể khi vào lò "
               "gia nhiệt dầu thô. Nhiệt độ tăng lên này có thể dùng để tiết kiệm khí "
               "nhiên liệu, tăng tốc độ nạp dầu thô hoặc nâng nhiệt độ đầu ra lò gia "
               "nhiệt."))
    b.append(p("Điều khiển chất lượng sản phẩm. Các dòng rút bên sản phẩm và vòng tuần "
               "hoàn bơm bên ngoài được điều chỉnh để tối đa hóa các sản phẩm có giá "
               "trị cao hơn, đúng thông số kỹ thuật, trong giới hạn vận hành trong và "
               "giữa các đợt thay đổi chất lượng dầu thô. Các biến điều khiển có thể "
               "gồm:"))
    b.append(p("• Naphtha 95% pt."))
    b.append(p("• Naphtha nặng IBP"))
    b.append(p("• Naphtha nặng 95% pt."))
    b.append(p("• Điểm chớp cháy của kerosine"))
    b.append(p("• Overflash"))
    b.append(p("• Điểm đám mây của gasoil"))
    b.append(p("Các ràng buộc được xem xét có thể gồm:"))
    b.append(p("• Ngập tháp"))
    b.append(p("• Giới hạn thủy lực"))
    b.append(p("• Mức của cột tách"))
    b.append(p("• Loại bỏ nhiệt"))
    b.append(p("• Dầu khí chân không nhẹ 95% pt."))
    b.append(p("• Nhiệt độ vùng chớp"))
    b.append(p("• Dầu khí chân không nặng 95% pt."))
    b.append(p("Các phép tính chất lượng sản phẩm dựa trên điều kiện vận hành, hoặc "
               "tùy chọn, được đo bằng máy phân tích. Các mô hình chất lượng sản phẩm "
               "dựa trên bộ công cụ tiêu chuẩn hoặc có thể được phát triển bằng gói "
               "Profit Sensor của Honeywell."))
    b.append(p("Kinh tế. Lợi ích nằm trong khoảng từ 4¢/bbl đến 12¢/bbl cấp liệu với "
               "thời gian thu hồi vốn điển hình từ 6 đến 12 tháng."))
    b.append(p("Các lắp đặt thương mại. Các điều khiển đã được triển khai trên 135 tháp "
               "phân đoạn cấu trúc dầu thô khí quyển và/hoặc chân không."))
    b.append(p("Đơn vị cấp phép. Honeywell Industry Solutions."))
    b.append(fig(3, F.fig_f083()))
    b.append(note("<b>Ghi chú về nguồn.</b> Đây là mục thứ hai mang cùng tiêu đề in, "
                  "khác với mục ở các trang 67–68; hai mục được giữ riêng. Mục kéo "
                  "dài đến PDF trang 70 với tiêu đề tiếp nối được in. Các cách diễn "
                  "đạt bất thường của nguyên bản và lỗi thiếu dấu cách trong các con "
                  "số được giữ nguyên ở bản Anh. Sơ đồ trang 69 được vẽ lại dạng vector "
                  "đơn giản hóa; các dòng điều hướng web được bỏ qua."))

    # ------------------------------------------------------ Fractionator (FCCU)
    b.append(p("<b>Tháp phân đoạn (FCCU)</b>"))
    b.append(p("Ứng dụng. Các cấu trúc cracking xúc tác chất lỏng (FCC) mang lại lợi "
               "ích đáng kể từ điều khiển tiên tiến nhờ những nâng cấp sản phẩm lớn, "
               "chi phí vận hành cao và các tương tác đa biến phức tạp. Honeywell’s "
               "Profit Controller, dựa trên Công nghệ Điều khiển Dự báo Đa biến Mạnh "
               "mẽ (RMPCT), được dùng trong các ứng dụng này để điều khiển trực tuyến "
               "và tối ưu hóa kinh tế. Thuật toán tiên tiến này giảm thiểu yêu cầu "
               "chỉnh định và duy trì điều khiển tốt trong điều kiện thay đổi và sai "
               "số mô hình. Nhận dạng mô hình có sẵn trực tuyến bằng Profit Stepper "
               "hoặc ngoại tuyến bằng Profit Design Studio. Các điều khiển lò phản "
               "ứng/thiết bị tái sinh này có thể được tích hợp động với điều khiển lò "
               "phản ứng/thiết bị tái sinh FCC và cấu trúc tập trung khí bằng một "
               "Profit Optimizer cấp cao, bộ này cũng dùng thuật toán Profit "
               "Controller. Các điều khiển này cũng áp dụng cho cấu trúc cracking "
               "phần dư (RCC)."))
    b.append(p("Chiến lược. Bộ tối ưu tích hợp của Profit Controller được cấu hình để "
               "tối ưu giá trị sản phẩm của lò phản ứng."))
    b.append(p("Chất lượng sản phẩm được điều khiển bằng cách điều chỉnh các dòng rút "
               "bên sản phẩm và vòng tuần hoàn bơm bên ngoài nhằm tối đa hóa các sản "
               "phẩm đúng thông số có giá trị cao hơn, trong giới hạn vận hành. Các "
               "điều khiển có thể dùng tín hiệu máy phân tích, thuộc tính suy diễn hoặc "
               "kết hợp cả hai. Các mô hình chất lượng sản phẩm dựa trên bộ công cụ "
               "tiêu chuẩn, hoặc có thể được phát triển bằng Profit SensorPro của "
               "Honeywell, một gói thống kê hiện đại để xây dựng mô hình suy diễn. Các "
               "biến điều khiển có thể gồm:"))
    b.append(p("• Naphtha 95% pt."))
    b.append(p("• Naphtha nặng IBP"))
    b.append(p("• Naphtha nặng 95% pt."))
    b.append(p("• Điểm chớp cháy của LCO"))
    b.append(p("• LCO 95% pt."))
    b.append(p("• HCO 95% pt."))
    b.append(p("Các ràng buộc được xem xét có thể gồm:"))
    b.append(p("• Ngập tháp"))
    b.append(p("• Nhiệt độ đáy"))
    b.append(p("• Mức của cột tách"))
    b.append(p("• Loại bỏ tải vòng tuần hoàn bơm."))
    b.append(p("Các điều khiển điều chỉnh trung gian được cung cấp bằng các gói tiêu "
               "chuẩn để tạo điều khiển mức và tỷ lệ phi tuyến."))
    b.append(p("Kinh tế. Lợi ích điển hình nằm trong khoảng từ 5¢/bbl đến 10¢/bbl cấp "
               "liệu với thời gian thu hồi vốn điển hình từ 6 đến 12 tháng."))
    b.append(p("Các lắp đặt thương mại. Các điều khiển đã được triển khai trên 78 tháp "
               "phân đoạn chính FCC."))
    b.append(p("Đơn vị cấp phép. Honeywell Industry Solutions."))
    b.append(fig(4, F.fig_f084()))
    b.append(note("<b>Ghi chú về nguồn.</b> Sơ đồ trên PDF trang 71 được vẽ lại dạng "
                  "vector đơn giản hóa, với nhãn bên trong được rút gọn để dễ đọc. Các "
                  "cách diễn đạt và con số in đặc thù được giữ nguyên ở bản Anh. Các "
                  "từ bị gãy do trích xuất văn bản đã được ghép lại theo trang in; "
                  "thanh điều hướng web và biểu ngữ quảng cáo liên kết gửi thư được bỏ "
                  "qua."))

    # ------------------------------------------------- Fractionator (heavy oil)
    b.append(p("<b>Tháp phân đoạn (dầu nặng)</b>"))
    b.append(p("Ứng dụng. Cấu trúc dầu thô, cấu trúc chân không, tháp phân đoạn chính "
               "FCCU, tháp phân đoạn HDS và tháp kết hợp coker đều là các tháp phân đoạn "
               "dầu nặng có tính chất dòng được suy diễn và điều khiển thành công mà "
               "không cần máy phân tích."))
    b.append(p("Chiến lược. Công nghệ này dùng một mô hình trực tuyến độc quyền để dự "
               "đoán điểm sôi của sản phẩm (ví dụ IBP, 90%) và các tính chất liên quan "
               "như điểm chớp cháy, điểm đám mây, điểm chảy, v.v. Mô hình suy diễn dự "
               "đoán trực tiếp điểm sôi ASTM thực tế. Khác với “điểm cắt”, các tính "
               "chất ASTM dự đoán phản ánh chính xác mức độ tách trong tháp và tương "
               "ứng với phép đo ASTM do phòng thí nghiệm của nhà máy thực hiện. Các "
               "tính chất mong muốn được tính trực tuyến từ các phép đo quá trình thời "
               "gian thực sẵn có. Các tính chất sôi tính toán sau đó được dùng để điều "
               "khiển sản phẩm đạt thông số bằng cách thao tác lưu lượng rút bên và "
               "lưu lượng vòng tuần hoàn bơm. Có cung cấp khả năng phản hồi không "
               "thường xuyên từ phòng thí nghiệm, và không cần máy phân tích trực "
               "tuyến."))
    b.append(p("Công nghệ điểm sôi dùng mô hình động; do đó các phép tính vẫn hợp lệ khi "
               "tháp không ở trạng thái ổn định, chẳng hạn trong đợt chuyển đổi dầu thô "
               "hoặc nhiễu loạn khác. Vì dùng các phép đo trong tháp, mô hình tính toán "
               "tính chất của sản phẩm rời tháp tại bất kỳ thời điểm nào. Mô hình tự "
               "tính đến ảnh hưởng của tương tác vòng điều khiển, loại bỏ nhu cầu về "
               "mạng giải ghép phức tạp hoặc bộ điều khiển đa biến."))
    b.append(p("Các chiến lược bổ sung có thể tăng cường điều khiển điểm sôi trực "
               "tuyến, dùng kỹ thuật điều chỉnh tiên tiến DCS hoặc gói điều khiển đa "
               "biến thương mại. Các chiến lược này gồm điều khiển cháy lò, cân bằng "
               "cuộn ống, điều khiển nhiệt độ đầu ra hoặc overflash, điều khiển vòng "
               "tuần hoàn bơm, điều khiển hơi tẩy, giảm thiểu áp suất, tối ưu năng "
               "lượng đoạn gia nhiệt sơ bộ và/hoặc vòng tuần hoàn bơm, và tối đa hóa "
               "thông lượng."))
    b.append(p("Kinh tế. Tiết kiệm điển hình nằm trong khoảng từ $1–2 triệu mỗi năm cho "
               "một cấu trúc dầu thô 100,000 barrel. Nhiều lắp đặt thành công của công "
               "nghệ suy diễn này đã chứng minh các lợi ích sau:"))
    b.append(p("• Sản lượng tối đa của các sản phẩm có giá trị nhất"))
    b.append(p("• Tăng thông lượng khi cần"))
    b.append(p("• Giảm biến động chất lượng sản phẩm"))
    b.append(p("• Loại bỏ chi phí máy phân tích điểm sôi trực tuyến"))
    b.append(p("• Giảm thời gian chuyển đổi dầu thô"))
    b.append(p("Các lắp đặt thương mại. Công nghệ này đã được lắp đặt trên nhiều loại "
               "tháp phân đoạn dầu nặng khác nhau tại Hoa Kỳ, Nam Mỹ, Châu Âu và Châu "
               "Á. Các phép tính và điều khiển suy diễn có thể được triển khai trong "
               "DCS hiện đại mà không cần máy tính chủ."))
    b.append(p("Đơn vị cấp phép. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(5, F.fig_f085()))
    b.append(note("<b>Ghi chú về nguồn.</b> Mục này kéo dài từ PDF trang 72 sang 73, "
                  "với tiêu đề tiếp nối được in trên trang 73. Sơ đồ trang 72 được vẽ "
                  "lại dạng vector đơn giản hóa, với nhãn bên trong được rút gọn để dễ "
                  "đọc. Các cách diễn đạt và con số in đặc thù được giữ nguyên ở bản "
                  "Anh; các từ bị gãy do trích xuất đã được ghép lại theo trang in. "
                  "Thanh điều hướng web và biểu ngữ quảng cáo liên kết gửi thư được bỏ "
                  "qua."))

    return "".join(b)


def body_en():
    b = []

    # ------------------------------------------------------------ Fractionator
    b.append(p("<b>Fractionator</b>"))
    b.append(p("Application. The SmartProcess Distillation Optimizer combines model "
               "predictive control (MPC) including inferred measurements and advanced "
               "regulatory control modules to optimize operation of any two-product "
               "distillation column. The built-in LP optimizes the column targets to "
               "maximize a selected objective function such as maximum profit or "
               "maximum throughput."))
    b.append(p("Strategy. A standard set of pre-engineered modules are used to "
               "calculate the key constraint and control variables for a distillation "
               "column including:"))
    b.append(p("• Pressure-compensated temperature"))
    b.append(p("• Internal reflux rate"))
    b.append(p("• Internal vapor and liquid traffic"))
    b.append(p("• Reboiler and condenser duties"))
    b.append(p("• Jet flooding"))
    b.append(p("• Key operating ratios: V/F, Q/F, R/D, D/F, etc."))
    b.append(p("Two preconfigured neural blocks are included as “soft sensors” to "
               "estimate overhead and bottoms impurities in real time based on "
               "historical laboratory or online analyzer data. The MPC block adjusts "
               "up to four manipulated variables that normally include: feed, "
               "distillate-to-feed ratio, reboiler or reflux rate, and pressure. The "
               "embedded MPC optimizer is set up to operate to one or more operating "
               "modes, allowing an operator to select between the different modes to "
               "achieve various operating objectives."))
    b.append(p("Commercial installations. Various technology modules from the "
               "SmartProcess Distillation Optimizer have been installed on more than "
               "three distillation columns worldwide."))
    b.append(p("Benefits. Typical advanced control benefits for utilizing the "
               "SmartProcess Distillation Optimizer include 3–10% increased capacity, "
               "2–5% energy reduction per feed and 50–80% reduction in standard "
               "deviation of key quality variables."))
    b.append(p("Licensor. Emerson Process Management."))
    b.append(fig(1, F.fig_f081()))
    b.append(note("<b>Source note.</b> The text extraction inserts control characters "
                  "that split several words mid-word ('optimiza-tion', 'devia-tion'); "
                  "the printed page shows continuous words, so the stray hyphens are "
                  "removed here. The diagram on PDF p. 66 is a simplified vector "
                  "redrawing whose internal labels are shortened for legibility. The "
                  "web navigation strip and the sponsor e-mail banner are site chrome, "
                  "not handbook prose, and are omitted."))

    # ----------------------------------------------- Fractionator (crude), I
    b.append(p("<b>Fractionator (crude)</b>"))
    b.append(p("Application. The crude unit control system utilizes a combination of "
               "advanced process control and other technologies to maximize "
               "profitability and improve operation of crude fractionators. It is "
               "ideally suited to minimize the effects of crude grade transitions. The "
               "system applies process magnetic resonance analysis (MRA) technology "
               "for noninvasive stream composition analyses tightly integrated with "
               "robust multivariable control and online equation-based optimization."))
    b.append(p("Control strategy. Process MRA technology monitors crude/feed and "
               "distillate stream compositions. It is a noninvasive technique "
               "requiring only a continuous sample flow and basic sample conditioning. "
               "Only one analyzer is required to sample multiple streams in minutes, "
               "thereby reducing need for complex lab analyzers. Its crude feed "
               "analysis supplies crude characterization information that enables a "
               "multivariable controller to compensate for feed transitions. The "
               "analysis can be integrated into a multivariable controller for crude "
               "and vacuum tower predictive control."))
    b.append(p("The multivariable controller, with its linear program (LP) optimizer, "
               "maximizes unit throughput (when applicable), controls product "
               "qualities, increases yields of the more valuable products and pushes "
               "the towers to their local optimum conditions subject to furnace, "
               "flooding and other throughput constraints. Light end columns, naphtha "
               "splitter and heater pass balancing can also be controlled in the "
               "scope. Product qualities for the multivariable controller can be "
               "provided by online analyzers or inferred property calculations that "
               "are developed in addition to or in place of the Process MRA."))
    b.append(p("While Invensys’ solution is control technology-independent, the "
               "Connoisseur MPC software offering is typically used. It offers a "
               "number of features under a single license fee. These include "
               "real-time adaptive technology, multiple model sets and types, and an "
               "integrated real-time macro-programming environment. Nonlinear RBF "
               "neural network models and fuzzy logic capabilities are also available. "
               "It includes a real-time historical database with excellent trending "
               "capabilities and rejects unmeasured disturbances common with crude "
               "switches with its auto-regressive with exogenous input (ARX) type "
               "models. This model type often has superior unmeasured disturbance "
               "rejection capabilities over control schemes based on nonparametric "
               "finite impulse response (FIR) models."))
    b.append(p("When Rigorous On-line Modeling with Equation-based Optimization "
               "(ROMeo) is combined with a multivariable controller, a real-time "
               "plantwide optimum operation is continually maintained even in the "
               "presence of crude switches. ROMeo is a state-of-the-art modeling and "
               "optimization environment that provides a common user interface for "
               "all aspects of a real-time optimization application. Users work in "
               "this environment to complete flowsheet modeling, configuring data "
               "reconciliation, defining economic objective functions and configuring "
               "scheduling and sequencing tasks for execution in real time."))
    b.append(p("The MRA-enhanced multivariable control and optimization crude unit "
               "control system can push the unit against its optimal constraints, "
               "thereby maximizing profit even through crude transitions. The result "
               "can be a dramatic savings per crude transition, since the typical 4–8 "
               "hour upset is essentially eliminated."))
    b.append(p("Economics. Including crude transition compensation and unit "
               "optimization, overall benefit ranges between $0.1 and $0.2/bbl feed. "
               "In addition, plant stability is improved with less operator "
               "intervention. Project payouts are typically only a few months."))
    b.append(p("Commercial installations. ROMeo is installed at five crude units, "
               "Process MRA at three crude units, and multivariable control "
               "applications at 25, including the world’s largest crude unit in Saudi "
               "Arabia."))
    b.append(p("Licensor. Invensys Performance Solutions."))
    b.append(fig(2, F.fig_f082()))
    b.append(note("<b>Source note.</b> This entry spans PDF pp. 67–68 and carries the "
                  "printed running head 'Fractionator (crude), continued' on p. 68; the "
                  "diagram on p. 67 is a simplified vector redrawing. OCR hyphenation "
                  "splits ('profit-ability', 'transi-tions', "
                  "'tech-nology-independent') are rejoined to the printed continuous "
                  "words. The web navigation strip and the sponsor e-mail banner are "
                  "omitted as site chrome."))

    # ---------------------------------------------- Fractionator (crude), II
    b.append(p("<b>Fractionator (crude)</b>"))
    b.append(p("Application. The primary objective of crude unit fractionator control "
               "is to operate in safe and stable conditions and maximize production "
               "of more valuable products. The secondary objective is to minimize "
               "energy consumption. Under some conditions crude charge rate should be "
               "maximized. Honeywell’s Profit Controller, based on Robust "
               "Multivariable Predictive Control Technology (RMPCT), is used in these "
               "applications for online control and economic optimization. This "
               "advanced algorithm minimizes tuning requirements and maintains good "
               "control under changing conditions and model error. Model "
               "identification is available online using Profit Stepper and offline "
               "using Profit Design Studio. Multiple Profit Controllers can be "
               "dynamically coordinated by an upper-level Profit Optimizer which also "
               "uses Profit Controller algorithms. These reactor controls can be "
               "dynamically integrated with other crude unit controls, such as those "
               "for the light ends towers, and with controls for a vacuum unit or "
               "other refinery units."))
    b.append(p("Strategy. The Profit Controller built-in optimizer is configured for "
               "total product value optimization, heat recovery optimization and feed "
               "maximization. The system consists of the following functions:"))
    b.append(p("Preheat optimization. Robust Preheat Maximization (RPM) is employed in "
               "the preheat section to produce the hottest possible temperature "
               "entering the crude heater. The resulting temperature increase can be "
               "used for fuel gas savings, increased crude charge rates or higher "
               "heater outlet temperatures."))
    b.append(p("Product quality controls. Product draws and external pumparounds are "
               "adjusted to maximize higher-value on-specification products, within "
               "operating limits during and between crude quality swings. Controlled "
               "variables may include:"))
    b.append(p("• Naphtha 95% pt."))
    b.append(p("• Heavy naphtha IBP"))
    b.append(p("• Heavy naphtha 95% pt."))
    b.append(p("• Kerosine flashpoint"))
    b.append(p("• Overflash"))
    b.append(p("• Gasoil cloud point."))
    b.append(p("Constraints considered may include:"))
    b.append(p("• Tower flooding"))
    b.append(p("• Hydraulic limits"))
    b.append(p("• Stripper levels"))
    b.append(p("• Heat removal"))
    b.append(p("• Light vacuum gas oil 95% pt."))
    b.append(p("• Flash zone temperature"))
    b.append(p("• Heavy vacuum gas oil 95% pt."))
    b.append(p("Product qualities calculations are based on operating conditions, or "
               "optionally, are measured using analyzers. Product quality models are "
               "based on standard toolkits or can be developed using Honeywell’s "
               "Profit Sensor package."))
    b.append(p("Economics. Benefits range from 4¢/bbl to12¢/bbl of feed with typical "
               "paybacks from 6 to12 months."))
    b.append(p("Commercial installations. Controls have been implemented on 135 "
               "atmospheric and/or vacuum crude unit fractionators."))
    b.append(p("Licensor. Honeywell Industry Solutions."))
    b.append(fig(3, F.fig_f083()))
    b.append(note("<b>Source note.</b> This is a second, distinct 'Fractionator "
                  "(crude)' entry (PDF pp. 69–70), not a duplicate of the entry on pp. "
                  "67–68. The printed running head 'Fractionator (crude), continued' "
                  "appears on p. 70. The printed quirks 'These reactor controls', "
                  "'Product qualities calculations' and the missing spaces in "
                  "'4¢/bbl to12¢/bbl' and '6 to12 months' are retained. The diagram on "
                  "p. 69 is a simplified vector redrawing; site navigation is omitted."))

    # ------------------------------------------------------ Fractionator (FCCU)
    b.append(p("<b>Fractionator (FCCU)</b>"))
    b.append(p("Application. Fluidized catalytic cracking (FCC) units provide "
               "significant advanced control benefits because of the large product "
               "upgrades, expensive operating costs and difficult multivariable "
               "interactions. Honeywell’s Profit Controller, based on Robust "
               "Multivariable Predictive Control Technology (RMPCT), is used in these "
               "applications for online control and economic optimization. This "
               "advanced algorithm minimizes tuning requirements and maintains good "
               "control under changing conditions and model error. Model "
               "identification is available online using Profit Stepper or offline "
               "using Profit Design Studio. These reactor/regenerator controls can be "
               "dynamically integrated with the FCC reactor/regenerator and gas "
               "concentration unit controls by using an upper-level Profit Optimizer, "
               "which also uses Profit Controller algorithms. These controls also are "
               "applicable to resid cracking (RCC) units."))
    b.append(p("Strategy. The Profit Controller built-in optimizer is configured for "
               "reactor product value optimization."))
    b.append(p("Product qualities are controlled by adjusting product draws and "
               "external pumparounds to maximize higher-value, on-specification "
               "products, within operating limits. The controls may utilize analyzer "
               "inputs, inferred properties or a combination of both. Product quality "
               "models are based upon standard toolkits, or can be developed using "
               "Honeywell’s Profit SensorPro, a state-of-the-art statistical package "
               "for developing inferential models. Controlled variables may include:"))
    b.append(p("• Naphtha 95% pt."))
    b.append(p("• Heavy naphtha IBP"))
    b.append(p("• Heavy naphtha 95% pt."))
    b.append(p("• LCO flashpoint"))
    b.append(p("• LCO 95% pt."))
    b.append(p("• HCO 95% pt."))
    b.append(p("Constraints considered may include:"))
    b.append(p("• Tower flooding"))
    b.append(p("• Bottom temperature"))
    b.append(p("• Stripper levels"))
    b.append(p("• Pumparound duty removals."))
    b.append(p("Intermediate regulatory controls are supplied using standard packages "
               "to provide nonlinear level and ratio controls."))
    b.append(p("Economics. Typical benefits range from 5¢/bbl to 10¢/bbl of feed with "
               "typical paybacks from 6 to 12 months."))
    b.append(p("Commercial installations. Controls have been implemented on 78 FCC "
               "main fractionators."))
    b.append(p("Licensor. Honeywell Industry Solutions."))
    b.append(fig(4, F.fig_f084()))
    b.append(note("<b>Source note.</b> The diagram on PDF p. 71 is a simplified vector "
                  "redrawing with shortened internal labels. The printed wording "
                  "'These reactor/regenerator controls', 'reactor product value "
                  "optimization' and 'Profit SensorPro' is retained, along with "
                  "'5¢/bbl to 10¢/bbl' and '6 to 12 months'. OCR line-break splits are "
                  "rejoined; site navigation and the sponsor e-mail banner are "
                  "omitted."))

    # ------------------------------------------------- Fractionator (heavy oil)
    b.append(p("<b>Fractionator (heavy oil)</b>"))
    b.append(p("Application. The crude unit, vacuum unit, FCCU main fractionator, HDS "
               "fractionator and coker combination tower are all heavy oil "
               "fractionators whose stream properties can be successfully inferred "
               "and controlled without analyzers."))
    b.append(p("Strategy. This technology uses a proprietary, online model to predict "
               "product boiling points (e.g., IBP, 90%) and related properties such as "
               "flash, cloud, pour, etc. The inferential model directly predicts "
               "actual ASTM boiling points. Unlike “cut points” the predicted ASTM "
               "properties accurately reflect degree of separation in the tower and "
               "correspond with the ASTM measurements made by the plant lab. The "
               "desired properties are calculated online from commonly available "
               "real-time process measurements. The calculated boiling properties are "
               "then used to control products to specification by manipulating draw "
               "rates and pumparound flows. Provisions are included for infrequent "
               "lab feedback, and online analyzers are not required."))
    b.append(p("The boiling point technology uses a dynamic model; thus, the "
               "calculations remain valid when the tower is not at steady state, such "
               "as during a crude switch or other disturbance. Since in-tower "
               "measurements are utilized, the model calculates the properties of the "
               "products leaving the tower at any instant. The model inherently "
               "accounts for the effects of control loop interaction, eliminating the "
               "need for complex decoupling networks or multivariable controllers."))
    b.append(p("Additional strategies can supplement the online boiling point "
               "controls, using either DCS advanced regulatory techniques or a "
               "commercial multivariable control package. These include furnace "
               "combustion control, coil balancing, outlet temperature or overflash "
               "control, pumparound control, stripping steam control, pressure "
               "minimization, preheat train and/or pumparound energy optimization, and "
               "throughput maximization."))
    b.append(p("Economics. Typical savings range from $1–2 million per year for a "
               "100,000 barrel crude unit. Many successful installations of this "
               "inferential technology have proven the following benefits:"))
    b.append(p("• Maximum yield of most valuable products"))
    b.append(p("• Increased throughput, when needed"))
    b.append(p("• Reduced product quality variability"))
    b.append(p("• Eliminating online boiling point analyzer costs"))
    b.append(p("• Decreased crude switch time"))
    b.append(p("Commercial installations. This technology has been installed on many "
               "different types of heavy oil fractionators in the United States, South "
               "America, Europe and Asia. The inferential calculations and controls "
               "can be implemented in a modern DCS without a host computer."))
    b.append(p("Licensor. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(5, F.fig_f085()))
    b.append(note("<b>Source note.</b> This entry spans PDF pp. 72–73 and carries the "
                  "printed running head 'Fractionator (heavy oil), continued' on p. 73. "
                  "The diagram on p. 72 is a simplified vector redrawing with shortened "
                  "internal labels. Printed quirks such as 'Unlike “cut points” the "
                  "predicted ASTM properties', '$1–2 million' and '100,000 barrel crude "
                  "unit' are retained; OCR splits are rejoined. Site navigation and the "
                  "sponsor banner are omitted."))

    return "".join(b)
