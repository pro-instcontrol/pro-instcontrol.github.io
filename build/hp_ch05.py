# -*- coding: utf-8 -*-
"""Unit 5 — Process applications D: delayed coker.

Unofficial bilingual study reader of *Hydrocarbon Processing's Advanced Process
Control & Information Systems Handbook* (2005), PDF pp. 49-54. The six printed
"Delayed coker" entries are kept separate; the two printed process diagrams are
simplified vector redrawings, not facsimiles.
"""
from hp_common import fig, h2, note, p

import hpfig05 as F

PAGES_SRC = 6
BYLINE = "Hydrocarbon Processing · Advanced Process Control &amp; Information Systems Handbook (2005)"
TITLE_EN = "Process applications D: delayed coker"
TITLE_VI = "Ứng dụng quy trình D: lò coke chậm"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> coking chậm · bình coke · "
                "tháp phân đoạn · điều khiển tiên tiến · thông lượng · đơn vị cấp phép")
    return ("<b>Key terms in this unit.</b> delayed coking · coke drum · fractionator · "
            "advanced control · throughput · licensor")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Sổ tay không có chương được đánh số; đơn vị này nhóm "
                "các mục theo thứ tự bảng chữ cái của chỉ mục quy trình in, gồm PDF trang 49–54. Chỉ "
                "mục in ghi mục này là ‘Delayed coker [6]’: sáu mục in cùng mang tiêu đề ‘Delayed "
                "coker’ được giữ riêng, không gộp lại. Hai sơ đồ quy trình in (PDF trang 53 và 54) "
                "được vẽ lại dạng vector đơn giản hóa; nhãn trong sơ đồ được rút gọn để dễ đọc. Các "
                "lỗi OCR ghép âm và gãy dòng được nối lại, ký tự mũi tên vùng riêng ở trang 53 được "
                "thay bằng dấu đầu dòng thông thường; thanh điều hướng web và dải nhà tài trợ ‘CLICK "
                "HERE to e-mail for more information’ được ghi chú thay vì dịch. Cả hai cách viết ‘Aspen "
                "IQ’ và ‘AspenIQ’, cũng như ‘prewarming’/‘pre-warming’ và ‘full scope’/‘full-scope’, "
                "được giữ nguyên theo bản in.")
    return ("<b>Source quirks.</b> The handbook has no numbered chapters; this unit groups applications "
            "in the printed process-index alphabetical order, covering PDF pp. 49-54. The printed index "
            "lists this entry as ‘Delayed coker [6]’: six printed entries share the heading ‘Delayed "
            "coker’ and are kept separate rather than merged. Two printed process diagrams (PDF pp. "
            "53 and 54) are simplified vector redrawings; their internal labels are shortened for "
            "legibility. OCR ligature and line-break splits are rejoined and the private-use bullet "
            "glyph on p. 53 is shown as a regular bullet; web navigation strips and the sponsor banner "
            "‘CLICK HERE to e-mail for more information’ are noted rather than translated. Both printed "
            "spellings ‘Aspen IQ’ and ‘AspenIQ’, as well as ‘prewarming’/‘pre-warming’ and "
            "‘full scope’/‘full-scope’, are retained.")


def body_vi():
    b = [h2("5 — " + TITLE_VI, "5 — " + TITLE_EN)]

    # -------------------------------------------- Delayed coker (PDF p. 49)
    b.append(p("<b>Lò coke chậm</b>"))
    b.append(p("Ứng dụng. Thiết bị coking chậm nâng cấp cả dầu nặng có hàm lượng lưu huỳnh cao lẫn "
               "thấp để sản xuất các loại coke thương phẩm với cấp khác nhau và các sản phẩm lỏng "
               "nhẹ mong muốn. Điều khiển tiến trình tiên tiến cho lò coke là một ứng dụng điều "
               "khiển khó khăn trong nhà máy lọc dầu, vì thiết bị này gồm các lò phản ứng mẻ (bình "
               "coke) tích hợp với một quá trình chưng cất liên tục. Trong ứng dụng điều khiển này, "
               "lò coke có bốn bình vận hành theo cặp, dù phương pháp này phù hợp với bất kỳ số "
               "bình coke nào. Việc chuyển lò phản ứng diễn ra khoảng 12 giờ một lần. Các sự kiện "
               "gia nhiệt và chuyển bình gây nhiễu loạn cho vận hành của lò gia nhiệt và tháp phân "
               "đoạn, khiến thiết bị thiếu nhiệt đáng kể và thiếu các sản phẩm nhẹ từ dòng ra của "
               "lò phản ứng. Thách thức chính là giữ thiết bị trong tầm kiểm soát trong các sự kiện "
               "gia nhiệt và chuyển bình. Tối ưu hóa việc tách sản phẩm là thách thức thứ hai. "
               "Chênh lệch giá lớn giữa các sản phẩm tạo động lực để kiểm soát chặt chẽ chất lượng "
               "sản phẩm."))
    b.append(p("Chiến lược. Các dự báo suy đoán của lò coke dùng nhiệt độ và áp suất bình cùng tỷ "
               "lệ tuần hoàn của thiết bị để dự báo thời điểm bình coke đầy, trong khi các mô hình "
               "dựa trên nguyên lý cơ bản (tính toán điểm cắt tổng quát, GCC) cung cấp các dự báo "
               "suy đoán về chất lượng sản phẩm lỏng của tháp phân đoạn. Trong ứng dụng này không "
               "có máy phân tích và các mô hình GCC đưa ra dự báo chính xác các tính chất với yêu "
               "cầu phản hồi từ phòng thí nghiệm tối thiểu. Nhìn chung, GCC có thể nhận tín hiệu từ "
               "máy phân tích để hiệu chỉnh động các mô hình suy đoán khi có máy phân tích đáng tin "
               "cậy. Mục tiêu điều khiển là tối đa hóa lưu lượng liệu tươi của thiết bị đến một mục "
               "tiêu sản xuất nhằm đáp ứng kế hoạch của nhà máy lọc dầu, và tối đa hóa lưu lượng "
               "liệu vào lò phản ứng trong các ràng buộc về lò gia nhiệt, thời điểm bình coke đầy "
               "hoặc điểm đặt liệu vào bình. Các phép tính trạng thái bình coke được dùng để tạo "
               "tín hiệu đưa trước cho các sự kiện gia nhiệt và chuyển bình, cho phép bộ điều khiển "
               "đa biến điều chỉnh các biến vận hành của thiết bị nhằm giảm thiểu tác động của "
               "nhiễu loạn dự báo lên chất lượng sản phẩm. Các chế độ vận hành lưu huỳnh cao và "
               "thấp được đưa vào vận hành, với khả năng người vận hành chọn bình chứa liệu và "
               "công thức, đặt áp suất tháp phân đoạn và tỷ lệ tuần hoàn mong muốn theo tính chất "
               "coke mong muốn. Thông lượng được tối đa hóa trong các ràng buộc của lò gia nhiệt "
               "liệu tươi và lò coke, các ràng buộc tồn kho (mức đáy tháp phân đoạn) và cũng là các "
               "ràng buộc của tháp phân đoạn khi không còn bậc tự do trong các tay điều khiển của "
               "tháp. Điều khiển đa biến được thực hiện bằng DMCplus của AspenTech, với các dự báo "
               "suy đoán thời điểm bình coke đầy và GCC của Petrocontrol được triển khai trong gói "
               "cảm biến suy đoán AspenIQ của AspenTech. Logic tùy biến được bổ sung để kiểm tra đầu "
               "vào cho các điều khiển đa biến, trong khi các quy trình kiểm tra chuẩn trong AspenIQ "
               "được dùng rộng rãi để cải thiện độ tin cậy của các dự báo suy đoán."))
    b.append(p("Kinh tế. Liệu được tối đa hóa trong các ràng buộc của thiết bị, các sản phẩm lỏng "
               "được tối đa hóa và chất lượng sản phẩm được đưa vào kiểm soát chặt chẽ hơn."))
    b.append(p("Các lắp đặt thương mại. Sự kết hợp giữa các dự báo suy đoán lò coke của "
               "Petrocontrol và điều khiển DMCplus (hoặc RMPCT của Honeywell) đã được đưa vào vận "
               "hành thành công trong nhiều ứng dụng. GCC trên Aspen IQ đang vận hành tại một nhà "
               "máy lọc dầu ở Đức, với các ứng dụng bổ sung đã được lập trình và ở các giai đoạn "
               "chạy thử khác nhau."))
    b.append(p("Tài liệu tham khảo. “Coker Advanced Control and Inferential Modeling at BP "
               "Gelsenkirchen Refinery,” ERTC Asset Maximization Conference (23–25 tháng 5 năm "
               "2005, Budapest, Hungary)."))
    b.append(p("Đơn vị triển khai. Applied Manufacturing Technologies."))
    b.append(p("Đơn vị cấp phép. DMCplus và AspenIQ được cấp phép bởi Aspen Technology, Inc., còn "
               "các dự báo suy đoán bởi Petrocontrol, Inc."))

    # -------------------------------------------- Delayed coker (PDF p. 50)
    b.append(p("<b>Lò coke chậm</b>"))
    b.append(p("Ứng dụng. Việc áp dụng điều khiển tiến trình tiên tiến trên thiết bị coking chậm "
               "tối đa hóa lợi nhuận thông qua kiểm soát chất lượng sản phẩm hiệu quả, năng suất "
               "sản phẩm chưng cất và tối ưu hóa liệu cấp. Bằng cách giảm thiểu ảnh hưởng của các "
               "nhiễu loạn do vận hành bình theo chu kỳ gây ra và giảm thiểu tuần hoàn, công nghệ "
               "điều khiển đa biến DMCplus của Aspen Technology cải thiện chất lượng sản phẩm tổng "
               "thể, năng suất sản phẩm chưng cất, tiêu thụ năng lượng và độ ổn định của thiết bị. "
               "Công nghệ này đã được triển khai trên các thiết bị sản xuất cả coke cấp nhiên liệu "
               "lẫn coke cao cấp."))
    b.append(p("Chiến lược. Một bộ điều khiển DMCplus phạm vi đầy đủ đơn lẻ được áp dụng cho các "
               "lò gia nhiệt và bình coke, tháp phân đoạn chính và nhà máy khí. Bộ điều khiển này "
               "giảm thiểu tác động lên chất lượng sản phẩm bằng cách điều chỉnh đồng thời tất cả "
               "các biến vận hành quan trọng để đáp ứng các sự kiện chuyển bình. Kiểm soát chất "
               "lượng sản phẩm tốt hơn cho phép tăng sản xuất các sản phẩm có giá trị như nhiên "
               "liệu phản lực và giảm tuần hoàn vật liệu cùng cấp sản phẩm về bình coke. Bộ điều "
               "khiển phạm vi đầy đủ cho phép tối đa hóa lưu lượng cấp liệu của thiết bị đến giới "
               "hạn bình coke đầy, lò gia nhiệt, tháp phân đoạn chính và nhà máy khí. Bộ điều "
               "khiển DMCplus đẩy thiết bị chống lại mọi ràng buộc bằng cách đưa ra giải pháp điểm "
               "đặt ràng buộc tối ưu cho toàn nhà máy. Một ứng dụng lò coke điển hình gồm 40 biến "
               "thao tác, 10 biến đưa trước và 80 biến được điều khiển. Các mô hình chất lượng "
               "sản phẩm được triển khai bằng gói cảm biến suy đoán Aspen IQ. Cấu trúc "
               "client/server linh hoạt cho phép người dùng “cắm vào” nhiều loại động cơ khác "
               "nhau (thực nghiệm, chặt chẽ, logic mờ, mạng nơ-ron, tùy biến, v.v.) để tạo các mô "
               "hình trực tuyến. Việc xác nhận và cập nhật máy phân tích, cũng như các kỹ thuật SQC "
               "để xác nhận và cập nhật dữ liệu phòng thí nghiệm, được tích hợp liền mạch vào "
               "Aspen IQ. Tất cả các ràng buộc quan trọng đều được xử lý rõ ràng. Các phép tính "
               "trạng thái bình coke cung cấp thông tin then chốt cho các biến đưa trước của tháp "
               "phân đoạn chính và nhà máy khí cùng dự báo thời điểm bình coke đầy."))
    b.append(p("Kinh tế. Lợi ích điển hình là $0.15–0.30/bbl."))
    b.append(p("Các lắp đặt thương mại. Các bộ điều khiển dự báo đa biến DMCplus đã được đưa vào "
               "vận hành trên hơn 30 lò coke và hai ứng dụng bổ sung đang được phát triển."))
    b.append(p("Tài liệu tham khảo. “Model-Based Control of a Delayed Coker Unit Improves "
               "Profitability,” AIChE, tháng 11 năm 1992 (Arco Products Company, Carson, "
               "California); “Upgrade of Predictive Multivariable Control for a Delayed Coker,” "
               "Petroleum Technology Quarterly, Winter 1997/98."))
    b.append(p("Đơn vị cấp phép. Aspen Technology, Inc."))

    # -------------------------------------------- Delayed coker (PDF p. 51)
    b.append(p("<b>Lò coke chậm</b>"))
    b.append(p("Ứng dụng. Mục tiêu chính của các điều khiển tiên tiến cho lò coke là ổn định vận "
               "hành của các lò gia nhiệt và tháp phân đoạn chính, cải thiện điều chỉnh chất lượng "
               "của các sản phẩm dòng bên, đặc biệt trong các giai đoạn gia nhiệt trước và chuyển "
               "bình, và tối đa hóa lượng liệu nạp ở độ chuyển hóa không đổi."))
    b.append(p("Chiến lược điều khiển. Tối đa hóa lượng liệu nạp (giảm thiểu thời điểm bình coke "
               "đầy) gần như luôn là mục tiêu vận hành quan trọng của lò coke. Một chiến lược "
               "kết hợp đầu vào từ phép đo mức bình coke và một mô hình dự báo lượng coke tạo ra, "
               "dựa trên tính chất liệu và các biến vận hành thời gian thực, được dùng để tối đa "
               "hóa tổng lượng liệu nạp vào lò gia nhiệt trong chu kỳ coking mà không làm đầy bình "
               "quá mức. Khi lò gia nhiệt là nút thắt, các điều khiển ràng buộc phối hợp với mô hình "
               "coking để tối đa hóa lưu lượng liệu, đồng thời bảo vệ lò gia nhiệt khỏi các dao "
               "động nhiệt độ thành ống và thông lượng nhiệt quá mức. Các điều khiển thông thường "
               "của tháp phân đoạn, kết hợp với điều khiển điểm cắt suy đoán, được dùng để ổn định "
               "vận hành của tháp phân đoạn chính. Ngoài ra, trong các giai đoạn gia nhiệt trước và "
               "chuyển bình, các biến này bị ghi đè để giảm thiểu tác động không mong muốn của các "
               "thao tác này lên chất lượng sản phẩm và hiệu quả tách. Các điều khiển ghi đè đặc "
               "biệt hiệu quả vì chúng dựa trên sự thay đổi và kiểu thay đổi của các biến như nhiệt "
               "độ và áp suất bình, lưu lượng hơi cùng nhiệt độ và áp suất đầu tháp."))
    b.append(p("Kinh tế. Độ biến thiên điểm cuối của diesel và dầu khí từ lò coke (thường là "
               "± 50°F trong các lần chuyển bình) có thể giảm một nửa (xuống ± 25°F hoặc thấp hơn), "
               "cho phép thu hồi tốt hơn các sản phẩm có giá trị cao hơn từ 1% đến 2%. Các điều "
               "khiển giảm thiểu thời điểm bình coke đầy có thể tăng lưu lượng liệu tươi (ở độ "
               "chuyển hóa không đổi) lên 5%. Thời gian thu hồi vốn chỉ là vài tháng."))
    b.append(p("Các lắp đặt thương mại. Điều khiển tiên tiến cho lò coke đã được triển khai trên "
               "tám lò coke và đang được triển khai trên lò thứ chín. Kinh nghiệm vận hành dài hạn "
               "rất tốt tại tất cả các địa điểm."))
    b.append(p("Nhà phát triển/Đơn vị cấp phép. C. F. Picou Associates, Inc., một công ty liên "
               "kết của GE Automation Services."))

    # -------------------------------------------- Delayed coker (PDF p. 52)
    b.append(p("<b>Lò coke chậm</b>"))
    b.append(p("Ứng dụng. Các thiết bị lò coke chậm mang lại lợi ích đáng kể từ điều khiển tiên "
               "tiến nhờ chênh lệch giá trị giữa coke và các sản phẩm chưng cất, và vì điều khiển "
               "tiên tiến giúp ổn định vận hành thiết bị trong các nhiễu loạn do sự kiện bình coke "
               "gây ra. Giải pháp điều khiển và tối ưu hóa tiên tiến của Honeywell tích hợp mô hình "
               "năng suất coke và logic sự kiện bình coke đặc biệt với ứng dụng Profit Controller "
               "của Honeywell, vốn dựa trên RMPCT (Robust Multivariable Predictive Control "
               "Technology). Mô hình năng suất coke trực tuyến dùng các phép đo thực tế của quá "
               "trình, đưa ra ước tính chính xác về tốc độ tạo coke và dự báo thời điểm bình coke "
               "đầy. Logic sự kiện bình coke đặc biệt được dùng để cải thiện điều khiển và ổn định "
               "tháp phân đoạn chính trong các sự kiện bình coke. Thuật toán tiên tiến của Profit "
               "Controller đòi hỏi hiệu chỉnh thiết bị đo và duy trì điều khiển tốt trong điều "
               "kiện thay đổi và sai số mô hình. Nhận dạng mô hình có sẵn trực tuyến dùng Profit "
               "Stepper và ngoại tuyến dùng Profit Design Studio. Nhiều Profit Controller có thể "
               "được phối hợp động bởi một Profit Optimizer cấp cao, cũng dùng các thuật toán của "
               "Profit Controller."))
    b.append(p("Chiến lược. Mục tiêu là tối đa hóa lưu lượng cấp liệu của thiết bị, tăng thời gian "
               "chạy của lò gia nhiệt, cải thiện năng suất sản phẩm và duy trì chất lượng sản phẩm "
               "không đổi (suy đoán hoặc đo bằng máy phân tích trực tuyến) trong các ràng buộc, và "
               "loại bỏ nhiễu loạn do gia nhiệt trước, chuyển và xì hơi các bình coke liên quan "
               "đến mỗi chu kỳ bình coke. Mô hình năng suất coke dùng nhiệt độ và áp suất thực tế "
               "của bình, tỷ lệ tuần hoàn của thiết bị và đặc trưng hóa chất lượng liệu, đưa ra "
               "ước tính chính xác về tốc độ tạo coke và dự báo thời điểm bình coke đầy. Tích hợp "
               "mô hình năng suất coke và dự báo thời điểm bình coke đầy với Profit Controller "
               "cải thiện đáng kể việc sử dụng dung tích bình coke bằng cách cho phép vận hành đổ "
               "đầy bình coke đến mục tiêu đầy một cách nhất quán hơn. Điều khiển tối đa hóa liệu "
               "và kiểm soát thời điểm bình coke đầy điều chỉnh lượng liệu vào lò để tối đa hóa "
               "lưu lượng cấp liệu, trong các ràng buộc như thời điểm bình coke đầy, nhiệt độ kim "
               "loại ống lò gia nhiệt, oxy dư, tải trọng tháp phân đoạn hoặc công suất máy nén. "
               "Nếu thời điểm bình coke đầy đang giới hạn thông lượng, lượng liệu vào lò được điều "
               "chỉnh để đạt mức đầy tối thiểu vào cuối chu kỳ bình coke. Các phép tính chất "
               "lượng sản phẩm dựa trên điều kiện vận hành hoặc tùy chọn được đo bằng máy phân "
               "tích. Các mô hình chất lượng sản phẩm dựa trên bộ công cụ tiêu chuẩn, hoặc có thể "
               "được phát triển bằng Profit SensorPro, gói mô hình hóa thống kê hiện đại của "
               "Honeywell. Phát hiện chuyển bình được thực hiện bằng cách xác định một số biến "
               "xác định sự khởi đầu của các thao tác bình khác nhau. Các biến này được mô hình hóa "
               "như nhiễu loạn đối với Profit Controller."))
    b.append(p("Kinh tế. Lợi ích điển hình dao động từ 10¢/bbl đến 25¢/bbl liệu cấp. Thông lượng "
               "có thể tăng tới 15%."))
    b.append(p("Các lắp đặt thương mại. Profit Controller đã được triển khai trên 17 lò coke chậm."))
    b.append(p("Tài liệu tham khảo. “Delayed coker advanced control project,” Oil &amp; Gas "
               "Journal, Aug. 20, 2001, Vol 99.34, pp. 52–56."))
    b.append(p("Đơn vị cấp phép. Honeywell Industry Solutions."))

    # -------------------------------------------- Delayed coker (PDF p. 53)
    b.append(p("<b>Lò coke chậm</b>"))
    b.append(p("Ứng dụng. I-GMAXC, một Bộ điều khiển Thông minh dùng Gensym/G2, được dùng để "
               "điều khiển Lò coke chậm ở các chế độ vận hành Normal, Drum Warmup, Drum Switch và "
               "Steam Out. Bộ điều khiển suy ra chế độ quá trình và tự động cấu hình lại trực "
               "tuyến sự pha trộn công nghệ điều khiển giữa Điều khiển Dự báo Đa biến, Điều khiển "
               "Phi tuyến, Điều khiển Trình tự và Điều khiển Heuristic, nhằm mang lại hiệu suất "
               "điều khiển tối ưu cho từng chế độ vận hành của quá trình đa chế độ này."))
    b.append(p("Chiến lược. Quá trình chuyển bình tạo ra khoảng năm nhiễu loạn cơ bản về khối "
               "lượng và nhiệt trong mỗi chu kỳ. Các sơ đồ Bộ điều khiển Dự báo Đa biến (MVPC) "
               "thông thường không đầy đủ trong các nhiễu loạn và thay đổi chế độ vận hành này. Để "
               "điều khiển tốt hơn, bộ điều khiển cần thích ứng với các thay đổi chế độ, với hành "
               "động điều khiển tự động chuyển từ MVPC được chỉnh tinh sang hành động phi tuyến "
               "tùy biến theo sự kiện. • Phần thông minh của bộ điều khiển giám sát áp suất và "
               "nhiệt độ bình coke, suy ra và phát hiện sự kiện, rồi tái cấu trúc phần MVPC và sự "
               "pha trộn công nghệ của bộ điều khiển để đưa ra hành động điều khiển tốt nhất cho "
               "điều kiện quá trình cụ thể. • Ở mỗi lần thực thi, thông tin sẵn có cho người vận "
               "hành và kỹ sư để hiểu hành động của bộ điều khiển, các ràng buộc đang hoạt động và "
               "các dự báo quá trình. Có thể tùy biến các hệ thống tư vấn cụ thể hơn. • Dù bộ "
               "điều khiển dùng các mô hình động của riêng nó, các dự báo suy đoán dựa trên Mạng "
               "nơ-ron về Thời điểm bình coke đầy và tính chất sản phẩm cũng đã được tích hợp "
               "liền mạch."))
    b.append(p("Kinh tế. Lợi ích điển hình là khoảng $0.75–2 triệu/năm cho một thiết bị 20-Mbpd, "
               "nhờ cải thiện năng suất sản phẩm, tăng công suất, ổn định chất lượng sản phẩm và "
               "thu hồi năng lượng."))
    b.append(p("Các lắp đặt thương mại. Công nghệ thế hệ mới này đã được triển khai tại một địa "
               "điểm nhà máy lọc dầu."))
    b.append(p("Tài liệu tham khảo. “Intelligent Controller,” CE Expo &amp; Conference, tháng 6 "
               "năm 1998."))
    b.append(p("Đơn vị cấp phép. Intelligent Optimization Group."))
    b.append(fig(1, F.fig_f051()))

    # -------------------------------------------- Delayed coker (PDF p. 54)
    b.append(p("<b>Lò coke chậm</b>"))
    b.append(p("Ứng dụng. Thiết bị coking chậm nâng cấp dầu nặng bằng cracking để tạo ra các sản "
               "phẩm nhẹ mong muốn và coke thương phẩm."))
    b.append(p("Chiến lược. Các điều khiển sau được sử dụng: Điều khiển lò gia nhiệt gồm điều "
               "khiển cháy, điều khiển phun hơi vào cuộn ống và điều khiển cân bằng đốt. Các điều "
               "khiển này cải thiện hiệu suất và tăng thời gian chạy của lò gia nhiệt. Điều khiển "
               "nhiệt độ dập giảm thiểu lượng dập. Điều khiển trình tự làm nguội bình coke giảm "
               "thiểu thời gian chuyển bình coke và đạt được tính nhất quán cao hơn. Điều khiển "
               "tiên tiến chất lượng sản phẩm đảm bảo các sản phẩm lỏng đúng quy cách, đồng thời "
               "tối đa hóa năng suất của các sản phẩm có giá trị cao hơn. Mô hình điểm sôi độc "
               "quyền tính toán điểm sôi ASTM của naphtha và sản phẩm LCGO mà không cần máy phân "
               "tích trực tuyến. Điều khiển giảm thiểu tỷ lệ tuần hoàn ổn định tính chất HCGO, "
               "tối đa hóa HCGO, giảm thiểu tạo coke và tối đa hóa năng suất chất lỏng. Điều khiển "
               "đưa trước nhiễu loạn do chuyển bình đối chóng nhiễu loạn nhiệt nghiêm trọng tác "
               "động đến tháp tổ hợp trong và ngay sau lần chuyển bình coke. Điều khiển tồn kho "
               "của tháp hơi bên và bình chứa của tháp tổ hợp làm giảm ảnh hưởng của nhiễu loạn "
               "nhiệt do chuyển bình. Điều khiển giảm áp suất đưa áp suất thiết bị xuống theo các "
               "ràng buộc vận hành thay đổi để tiến gần điều kiện coking tối ưu. Các giới hạn vận "
               "hành được giám sát và tránh trong quá trình giảm áp suất."))
    b.append(p("Kinh tế. Điều khiển tiên tiến cho lò coke chậm có thể đạt tăng thông lượng, sản "
               "xuất và thu hồi tối đa sản phẩm đúng quy cách, nâng cao hiệu suất năng lượng, tăng "
               "thời gian chạy của lò gia nhiệt và giảm thiểu nước thải."))
    b.append(p("Các lắp đặt thương mại. Đang vận hành tại một nhà máy lọc dầu."))
    b.append(p("Đơn vị cấp phép. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(2, F.fig_f052()))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2005 "
               "Hydrocarbon Processing.</i>"))
    return "".join(b)


def body_en():
    b = [h2("5 — " + TITLE_EN, "5 — " + TITLE_EN)]

    # -------------------------------------------- Delayed coker (PDF p. 49)
    b.append(p("<b>Delayed coker</b>"))
    b.append(p("Application. The delayed coking unit upgrades both high-sulfur and low-sulfur "
               "heavy oil to produce varying grades of commercial coke and desirable lighter "
               "liquid products. Coker advanced process control is a difficult refinery control "
               "application, because the unit involves batch reactors (coke drums) integrated "
               "with a continuous distillation process. In this control application, the coker "
               "unit has four drums operating in pairs, though the methodology is suitable for "
               "any number of coke drums. Reactor switching takes place every 12 hours or so. "
               "The reactor drum warmup and switch events cause disturbances on the heater and "
               "fractionator operation, with the unit being significantly short of heat and "
               "reactor effluent light products. The main challenge is to keep the unit under "
               "control during drum warm-up and switch events. Optimizing the product "
               "separation is a secondary challenge. Large price differences in product prices "
               "provide incentive to precisely control the product qualities."))
    b.append(p("Strategy. Coker unit inferentials using drum temperatures and pressures and unit "
               "recycle ratio provide prediction of coke drum outage, while first-principles "
               "models (generalized cut-point calculation, GCC) provide inferentials of the "
               "fractionator liquid product qualities. In this application, there are no "
               "analyzers and the GCC models provide accurate prediction of properties with "
               "minimal requirement for laboratory feedback. In general GCC may accept an "
               "analyzer signal for dynamic correction of the inference models, when reliable "
               "analyzers exist. The control objectives are to maximize unit fresh feed rate to "
               "a production target to meet the refinery schedule and to maximize reactor feed "
               "rates subject to heater constraints, drum outage or drum feed target. Coke drum "
               "status calculations are used to provide drum warm and switch event feed-forward "
               "signals, allowing the multivariable controller to adjust the unit operating "
               "variables to minimize the impact of the predicted disturbance on the product "
               "qualities. High- and low-sulfur operating modes are included in the operation, "
               "with the operators able to select the feed tanks and recipe, set the desired "
               "fractionator pressure and recycle ratio according to the desired coke "
               "properties. Throughput is maximized subject to fresh feed furnace and coker "
               "furnace constraints, inventory constraints (the fractionator bottom level) and "
               "also fractionator constraints when there are no degrees of freedom in the "
               "fractionator handles. The multivariable control is provided using AspenTech’s "
               "DMCplus, with the Petrocontrol drum outage and GCC inferentials being "
               "implemented within AspenTech’s AspenIQ inferential sensor package. Custom "
               "logic is added to validate inputs to the multivariable controls, while the "
               "standard validation procedures within AspenIQ are used extensively to improve "
               "reliability of the inferentials."))
    b.append(p("Economics. Feed is maximized subject to unit constraints, liquid products are "
               "maximized and product qualities are brought under tighter control."))
    b.append(p("Commercial installations. The combination of Petrocontrol coker unit "
               "inferentials and DMCplus (or Honeywell’s RMPCT) control has been commissioned "
               "successfully in many applications. GCC on Aspen IQ is in operation at one "
               "refinery in Germany, with additional applications coded and in various stages "
               "of commissioning."))
    b.append(p("Reference. “Coker Advanced Control and Inferential Modeling at BP Gelsenkirchen "
               "Refinery,” ERTC Asset Maximization Conference (May 23–25, 2005, Budapest, "
               "Hungary)."))
    b.append(p("Implementer. Applied Manufacturing Technologies."))
    b.append(p("Licensor. DMCplus and AspenIQ licensed by Aspen Technology, Inc., inferentials "
               "by Petrocontrol, Inc."))

    # -------------------------------------------- Delayed coker (PDF p. 50)
    b.append(p("<b>Delayed coker</b>"))
    b.append(p("Application. Applying advanced process control on a delayed coking unit "
               "maximizes profitability through effective product quality control, distillate "
               "yields and feed optimization. By minimizing the effect of the disturbances "
               "caused by cyclic drum operations and minimizing recycle, Aspen Technology’s "
               "DMCplus multivariable control technology improves overall product quality, "
               "distillate yields, energy consumption and unit stability. This technology has "
               "been implemented on units producing both fuel grade and premium coke."))
    b.append(p("Strategy. A single DMCplus full scope controller is applied to the furnaces and "
               "coke drums, main fractionator and gas plant. This controller minimizes impact "
               "on product qualities by adjusting all significant operating variables "
               "simultaneously in response to drum events. Improved product quality control "
               "enables increased production of valuable products such as jet fuel and "
               "decreases recycle of product grade material to the coke drums. The full-scope "
               "controller allows unit feed rate maximization up to drum outage, furnace, main "
               "fractionator and gas plant constraints. The DMCplus controller pushes against "
               "all unit constraints by providing an optimal constraint target solution to the "
               "entire plant. A typical coker application consists of 40 manipulated variables, "
               "10 feedforward variables and 80 controlled variables. Product quality models "
               "are implemented using the Aspen IQ inferential sensor package. The flexible "
               "client/server allows the user to “plug in” a variety of engines (empirical, "
               "rigorous, fuzzy logic, neural net, custom, etc.) to generate the online models. "
               "Analyzer validation and update, as well as SQC techniques for laboratory "
               "validation and update, are seamlessly incorporated into Aspen IQ. All "
               "significant constraints are handled explicitly. Coke drum status calculations "
               "provide key information for main fractionator and gas plant feed-forward "
               "variables and outage predictions in the coke drums."))
    b.append(p("Economics. Benefits of $0.15–0.30/bbl are typical."))
    b.append(p("Commercial installations. DMCplus multivariable predictive controllers have "
               "been commissioned on over 30 coker units and two additional applications are "
               "currently under development."))
    b.append(p("References. “Model-Based Control of a Delayed Coker Unit Improves "
               "Profitability,” AIChE, November 1992 (Arco Products Company, Carson, "
               "California); “Upgrade of Predictive Multivariable Control for a Delayed Coker,” "
               "Petroleum Technology Quarterly, Winter 1997/98."))
    b.append(p("Licensor. Aspen Technology, Inc."))

    # -------------------------------------------- Delayed coker (PDF p. 51)
    b.append(p("<b>Delayed coker</b>"))
    b.append(p("Application. The primary objectives of the coker advanced controls are to "
               "stabilize operation of the heaters and main fractionator, improve sidestream "
               "product quality regulation, especially during drum prewarming and switching, "
               "and maximize charge at constant conversion."))
    b.append(p("Control strategy. Charge maximization (drum outage minimization) is almost "
               "always an important coker operating objective. A strategy combining inputs "
               "from coke drum level measurements and a model that predicts coke make, based "
               "on feed properties and real-time operating variables, is used to maximize the "
               "integrated heater charge over the coking cycle without overfilling the drums. "
               "When the heater is the bottleneck, constraint controls work with the coking "
               "model to maximize feed rate while protecting the heater from skin temperature "
               "excursions and excessive heat flux. Conventional fractionator controls, "
               "combined with inferred cut-point controls, are used to stabilize main "
               "fractionator operation. In addition, during periods of drum pre-warming and "
               "switching, these variables are overridden to minimize the undesirable effects "
               "of these operations on product quality and separation. The override controls "
               "are especially effective because they key on changes and patterns of changes "
               "for such variables as drum temperature and pressure, steam flow and tower "
               "overhead temperature and pressure."))
    b.append(p("Economics. Coker gas diesel and gas oil end point variability (typically "
               "± 50°F during drum switches) can be reduced by half (to ± 25°F or less), "
               "allowing improved recovery of more valuable products of 1% to 2%. Drum outage "
               "minimization controls can increase fresh charge rate (at constant conversion) "
               "by 5%. Payback is a few months."))
    b.append(p("Commercial installations. Coker advanced controls have been implemented on "
               "eight cokers and are being implemented on a ninth. Long-term operating "
               "experience has been excellent at all sites."))
    b.append(p("Developer/Licensor. C. F. Picou Associates, Inc., an affiliate of GE "
               "Automation Services."))

    # -------------------------------------------- Delayed coker (PDF p. 52)
    b.append(p("<b>Delayed coker</b>"))
    b.append(p("Application. Delayed coker units provide significant advanced control benefits "
               "due to the difference in value between coke and distilled products, and because "
               "advanced controls help stabilize unit operation during drum event "
               "disturbances. Honeywell’s solution for advanced control and optimization "
               "integrates a coke yield model and special drum event logic with Honeywell’s "
               "Profit Controller application which is based on Robust Multivariable "
               "Predictive Control Technology (RMPCT). The online coke yield model using "
               "actual process measurements, provides an accurate estimate of coking rate and "
               "outage prediction. Special drum event logic is employed to improve control and "
               "stabilize the main fractionator during drum events. Profit Controller’s "
               "advanced algorithm requires tuning instruments and maintains good control "
               "under changing conditions and model error. Model identification is available "
               "online using Profit Stepper and offline using Profit Design Studio. Multiple "
               "Profit Controllers can be dynamically coordinated by an upper-level Profit "
               "Optimizer which also uses Profit Controller algorithms."))
    b.append(p("Strategy. Objectives are to maximize unit feed rate, increase heater run "
               "lengths, improve product yields and maintain constant product qualities "
               "(inferred or measured by online analyzers) subject to constraints, and reject "
               "disturbances caused by preheating, switching, and steaming of the coke drums "
               "associated with each coke drum cycle. A coke yield model using actual drum "
               "temperatures and pressures, unit recycle ratio and a characterization of the "
               "feed quality, provides an accurate estimate of coking rate and drum outage "
               "prediction. Integrating the coke yield model and drum outage prediction with "
               "the Profit Controller greatly improves drum capacity utilization by allowing "
               "operations to fill the coke drums more consistently to outage targets. Feed "
               "maximization and coke drum outage control adjusts furnace charge to maximize "
               "feed rate, subject to constraints such as coke drum outage, heater tube metal "
               "temperatures, excess oxygen, fractionator loading or compressor capacity. If "
               "the coke drum outage is limiting throughput, furnace charge is adjusted to "
               "reach the minimum outage at the end of the drum cycle. Product quality "
               "calculations are based upon operating conditions or are optionally measured "
               "using analyzers. Product quality models are based upon standard toolkits, or "
               "can be developed using Profit SensorPro, Honeywell state-of-the-art "
               "statistical modeling package. Drum switch detection is achieved by "
               "determining several variables that define the onset of the various drum "
               "operations. These variables are modeled as disturbances to the Profit "
               "Controller."))
    b.append(p("Economics. Typical benefits range from 10¢/bbl to 25¢/bbl of feed. Throughput "
               "can be increased by as much as 15%."))
    b.append(p("Commercial installations. Profit Controllers have been implemented on 17 "
               "delayed cokers."))
    b.append(p("Reference. “Delayed coker advanced control project,” Oil &amp; Gas Journal, "
               "Aug. 20, 2001, Vol 99.34, pp. 52–56."))
    b.append(p("Licensor. Honeywell Industry Solutions."))

    # -------------------------------------------- Delayed coker (PDF p. 53)
    b.append(p("<b>Delayed coker</b>"))
    b.append(p("Application. I-GMAXC, an Intelligent Controller using Gensym/G2, is used to "
               "control the Delayed Coker in its Normal, Drum Warmup, Drum Switch and Steam Out "
               "operating modes. The controller infers the process mode and automatically "
               "reconfigures online the control technology mix between Multivariable "
               "Predictive Control, Nonlinear Control, Sequence Control and Heuristic Control "
               "to provide optimal control performance for each of the operating modes of this "
               "multimode process."))
    b.append(p("Strategy. The process of drum switching results in about five basic mass and "
               "thermal disturbances in every cycle. Conventional Multivariable Predictive "
               "Controller (MVPC) schemes are inadequate during these disturbances and "
               "operating mode changes. For better control, the controller needs to adapt to "
               "mode changes with controller action changing automatically from a fine-tuned "
               "MVPC to an ad hoc nonlinear event-based action. • The intelligent part of the "
               "controller monitors coker drum pressures and temperatures, infers and detects "
               "events, and then reformulates the MVPC portion and the technology mix of the "
               "controller to deliver the best control action for the specific process "
               "condition. • At each execution, information is available for operators and "
               "engineers to understand controller actions, active constraints and process "
               "predictions. More specific advisory systems can also be customized. • While "
               "the controller uses its own dynamic models, Neural Network-based inferential "
               "predictions for Drum Outage and product properties have also been integrated "
               "seamlessly."))
    b.append(p("Economics. Typical benefits are about $0.75–2 million/yr for a 20-Mbpd unit in "
               "improved product yield, increased capacity, stable product qualities and "
               "energy recovery."))
    b.append(p("Commercial installations. This new generation technology has been implemented "
               "at one refinery site."))
    b.append(p("Reference. “Intelligent Controller,” CE Expo &amp; Conference, June 1998."))
    b.append(p("Licensor. Intelligent Optimization Group."))
    b.append(fig(1, F.fig_f051()))

    # -------------------------------------------- Delayed coker (PDF p. 54)
    b.append(p("<b>Delayed coker</b>"))
    b.append(p("Application. The delayed coking unit upgrades heavy oil by cracking to produce "
               "desirable lighter products and commercial coke."))
    b.append(p("Strategy. The following controls are utilized: Furnace controls include "
               "combustion control, coil steam injection control and firing balancing control. "
               "These controls improve efficiency and increase furnace run length. Quench "
               "temperature control minimizes quench. Coke drum cool-down sequence control "
               "minimizes coke drum switch time and achieves greater consistency. Product "
               "quality advanced controls ensure on-specification liquid products while "
               "maximizing the yield of the more valuable products. A proprietary boiling "
               "point model calculates the ASTM boiling point of naphtha and LCGO product "
               "without online analyzers. Recycle ratio minimization controls stabilize HCGO "
               "properties, maximize HCGO, minimize coking, and maximize liquid yield. Drum "
               "switch disturbance feed-forward controls counteract the severe thermal "
               "disturbance that impacts the combination tower during and immediately after a "
               "coke drum switch. Combination tower side stripper and accumulator inventory "
               "controls dampen the effects of the drum switch thermal disturbances. Pressure "
               "minimization control reduces unit pressure against shifting operating "
               "constraints to approach optimal coking conditions. Operating limits are "
               "monitored and avoided during the pressure minimization process."))
    b.append(p("Economics. Delayed coker advanced controls can achieve increased throughput, "
               "maximum production and recovery of on-spec products, enhanced energy "
               "efficiency, increased furnace run length and minimized production of waste "
               "water."))
    b.append(p("Commercial installations. In operation at one refinery."))
    b.append(p("Licensor. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(2, F.fig_f052()))

    b.append(note(_source_note("en")))
    b.append(p("<i>This is an unofficial translation for study purposes. Original content "
               "© 2005 Hydrocarbon Processing.</i>"))
    return "".join(b)
