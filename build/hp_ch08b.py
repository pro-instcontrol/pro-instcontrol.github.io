# -*- coding: utf-8 -*-
from hp_common import fig, note, p
import hpfig08 as F


def body_vi():
    b = []

    # ---- Fractionator (light products), Yokogawa (PDF p. 74) ----
    b.append(p("<b>Tháp phân đoạn (sản phẩm nhẹ)</b>"))
    b.append(p("<b>Ứng dụng.</b> Một số nhà máy được chuyên dùng hoàn toàn cho việc "
               "phân đoạn, chẳng hạn như cơ sở tách NGL hoặc nhà máy khí. Các quá trình "
               "khác, theo mẻ lẫn liên tục, sử dụng phân đoạn để tách sản phẩm và kiểm "
               "soát chất lượng. Mặc dù hầu hết các tháp phân đoạn sản phẩm nhẹ có sự "
               "tương đồng chung, vẫn có sự khác biệt đáng kể về mục tiêu vận hành và "
               "thiết bị phụ trợ như bộ đun lại và bộ làm mát. Chiến lược điều khiển "
               "tiên tiến cần được điều chỉnh cho phù hợp."))
    b.append(p("<b>Chiến lược điều khiển.</b> Nhiều mô-đun điều khiển tiên tiến đã được "
               "phát triển cho việc điều khiển tháp phân đoạn nhẹ. Tuy nhiên, điều quan "
               "trọng là các mô-đun này phải được lựa chọn, kết hợp và điều chỉnh đúng "
               "cách để phản ánh sự khác biệt giữa các nhà máy, chẳng hạn như:"))
    b.append(p("• Thiết kế vật lý của tháp"))
    b.append(p("• Mục tiêu vận hành của nhà máy"))
    b.append(p("• Môi trường vận hành của nhà máy (ràng buộc và nhiễu loạn)"))
    b.append(p("• Tình hình kinh tế của nhà máy."))
    b.append(p("Các chiến lược điều khiển tiên tiến cho tháp phân đoạn nhẹ sử dụng tổ "
               "hợp các mô-đun điều khiển sau:"))
    b.append(p("• Điều khiển ràng buộc"))
    b.append(p("• Điều khiển nhiệt tổng (Q)"))
    b.append(p("• Điều khiển hồi lưu nội bộ"))
    b.append(p("• Giải ghép"))
    b.append(p("• Điều khiển bằng máy phân tích"))
    b.append(p("• Điều khiển đón đầu"))
    b.append(p("• Bù thời gian trễ chết"))
    b.append(p("• Điều khiển đa biến"))
    b.append(p("• Điều khiển áp suất nổi"))
    b.append(p("• Tối ưu hóa năng lượng"))
    b.append(p("• Tính chất suy diễn."))
    b.append(p("<b>Kinh tế.</b> Thời gian thu hồi vốn từ 6 đến 18 tháng là phổ biến, "
               "đạt được từ các lợi ích sau."))
    b.append(p("• Tăng công suất chế biến (nếu cần)"))
    b.append(p("• Ổn định vận hành tốt hơn và tỷ lệ giảm tải lớn hơn"))
    b.append(p("• Cải thiện chất lượng sản phẩm"))
    b.append(p("• Giảm tác động đến môi trường"))
    b.append(p("• Giảm hao hụt sản phẩm"))
    b.append(p("• Giảm tiêu thụ năng lượng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được lắp đặt thành công "
               "tại nhiều địa điểm, bao gồm các nhà máy khí, quy trình lọc dầu và hóa "
               "chất, cũng như khu vực hoàn thiện của các nhà máy hóa dầu theo mẻ."))
    b.append(p("<b>Đơn vị cấp phép.</b> Yokogawa Corporation of America, Systems Division."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'frac-tionator', 'devel-oped' và 'pro-ducts') và dùng ký tự mũi tên "
                  "vùng riêng làm dấu đầu dòng trong danh sách mô-đun điều khiển; bản "
                  "dịch ghép lại các từ và dùng dấu đầu dòng thông thường. Dải màu xanh "
                  "'CLICK HERE to e-mail for more information' ở cuối trang là đồ họa "
                  "tài trợ của trang web, không phải nội dung sổ tay, và được bỏ qua."))
    b.append(fig(6, F.fig_f086()))

    # ---- Fractionator (light products), Honeywell (PDF p. 75) ----
    b.append(p("<b>Tháp phân đoạn (sản phẩm nhẹ)</b>"))
    b.append(p("<b>Ứng dụng.</b> Mục tiêu của việc điều khiển tháp phân đoạn sản phẩm "
               "nhẹ là đạt được sự tách biệt mong muốn, thu hồi tối đa các sản phẩm có "
               "giá trị nhất, tiêu thụ năng lượng tối thiểu và vận hành trong điều kiện "
               "an toàn, ổn định. Các điều khiển này được dùng cho các nhà máy khí của "
               "nhiều đơn vị lọc dầu khác nhau, gồm các quy trình chưng cất dầu thô, FCC, "
               "coking, reformer và hydrocracking, hoặc có thể áp dụng cho một đơn vị cô "
               "đặc khí chung. Các điều khiển tương tự cũng được dùng trong các đơn vị "
               "lọc dầu và hóa dầu khác có liên quan đến phân đoạn sản phẩm và hấp thụ. "
               "Các nhà máy khí tự nhiên cũng dùng điều khiển tương tự như mô tả ở đây. "
               "Profit Controller của Honeywell, dựa trên công nghệ Robust Multivariable "
               "Predictive Control (RMPCT), được dùng trong các ứng dụng này để điều "
               "khiển và tối ưu hóa kinh tế. Thuật toán tiên tiến này giảm thiểu yêu cầu "
               "chỉnh định và duy trì điều khiển tốt trong điều kiện thay đổi và khi có "
               "sai số mô hình. Nhận dạng mô hình có sẵn trực tuyến bằng Profit Stepper "
               "và ngoại tuyến bằng Profit Design Studio. Các điều khiển tháp phân đoạn "
               "này có thể được tích hợp động với các Profit Controller trong các đơn vị "
               "quy trình liên quan bằng cách dùng Profit Optimizer cấp cao, cũng dùng "
               "thuật toán Profit Controller."))
    b.append(p("<b>Chiến lược điều khiển.</b> Một Profit Controller cho tháp phân đoạn "
               "sản phẩm nhẹ thường có ba đến năm biến thao tác. Lưu lượng hồi lưu và "
               "lưu lượng môi chất gia nhiệt của bộ đun lại hầu như luôn được thao tác, "
               "và áp suất đỉnh thường cũng được thao tác. Nhiệt độ gia nhiệt sơ bộ có "
               "thể được thao tác khi có bộ gia nhiệt sơ bộ. Trong nhiều trường hợp, "
               "lưu lượng cấp liệu của tháp phân đoạn phải được xem là biến nhiễu loạn "
               "(đón đầu). Trong một số ít trường hợp có thêm nguyên liệu và kinh tế ủng "
               "hộ việc tối đa hóa nó, Profit Controller có thể thao tác tốc độ cấp liệu "
               "cho đến giới hạn ràng buộc đang kìm hãm."))
    b.append(p("Sản phẩm nhẹ thường cần máy phân tích trực tuyến để đo thành phần. Một "
               "số thành phần sản phẩm có thể được suy diễn (ví dụ Rvp và quy cách ASTM "
               "D86). Mô hình chất lượng sản phẩm dựa trên các bộ công cụ chuẩn, hoặc "
               "có thể được phát triển bằng Profit SensorPro của Honeywell, một gói "
               "thống kê hiện đại để xây dựng mô hình suy diễn."))
    b.append(p("Có những trường hợp không cần Profit Controller. Các tháp phân đoạn chỉ "
               "có hai biến thao tác, không khó điều khiển và không có cơ hội tối ưu hóa "
               "có thể được điều khiển đơn giản hơn bằng các kỹ thuật điều khiển tiên "
               "tiến chuẩn, chẳng hạn điều khiển đón đầu hoặc điều khiển tỷ lệ."))
    b.append(p("<b>Kinh tế.</b> Lợi ích điển hình dao động từ 5¢/bbl đến 10¢/bbl nguyên "
               "liệu, với thời gian thu hồi vốn điển hình từ 6 đến 12 tháng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Các Profit Controller đã được triển khai "
               "trên hơn 120 tháp phân đoạn sản phẩm nhẹ, gồm 50 đơn vị cô đặc khí FCC "
               "và 23 nhà máy khí cùng các cơ sở LNG."))
    b.append(p("<b>Đơn vị cấp phép.</b> Honeywell Industry Solutions."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'refin-ing', 'predic-tive' và 'frac-tionators') và dùng dải màu xanh "
                  "tài trợ ở cuối trang; bản dịch ghép lại các từ và bỏ qua dải màu này."))
    b.append(fig(7, F.fig_f087()))

    # ---- Fractionator (NGL), Invensys (PDF pp. 76-77) ----
    b.append(p("<b>Tháp phân đoạn (NGL)</b>"))
    b.append(p("<b>Ứng dụng:</b> Quy trình phân đoạn chất lỏng khí tự nhiên (NGL) mang "
               "lại nhiều cơ hội đáng kể cho điều khiển tiên tiến. Các động lực kinh tế "
               "cho việc áp dụng Connoisseur MPC gồm tối đa hóa công suất, tối thiểu hóa "
               "năng lượng và thành phần sản phẩm tối ưu."))
    b.append(p("Một dãy phân đoạn NGL điển hình gồm một deethanizer, một depropanizer, "
               "một debutanizer và một butanes splitter. Các sản phẩm gồm ethane, "
               "propane, iso-butane, normal butane và xăng tự nhiên (pentane trở lên). "
               "Có thể cấu hình một bộ điều khiển đa biến: hoặc một bộ cho mỗi tháp, hoặc "
               "một bộ cho tất cả các tháp. Một bộ tối ưu LP cục bộ sẽ xác định điểm đặt "
               "tối ưu cho các biến thao tác để đạt lợi ích tối đa mà không vi phạm "
               "ràng buộc nào."))
    b.append(p("<b>Chiến lược điều khiển.</b> Bằng cách thao tác tốc độ cấp liệu, lưu "
               "lượng hồi lưu và lưu lượng môi chất 'head' của bộ đun lại, đồng thời "
               "giám sát các nhiễu loạn điển hình—chẳng hạn thành phần nguyên liệu và "
               "nhiệt độ môi trường—một ứng dụng Connoisseur MPC có thể:"))
    b.append(p("• Tối đa hóa tốc độ cấp liệu cho dãy phân đoạn mà không vi phạm giới hạn "
               "vận hành"))
    b.append(p("• Duy trì chất lượng sản phẩm đỉnh và đáy"))
    b.append(p("• Giảm thiểu áp suất tháp"))
    b.append(p("• Tuân thủ các giới hạn vận hành."))
    b.append(p("Để kiểm soát thành phần chặt chẽ hơn, có thể dùng các tính chất suy diễn "
               "dựa trên các biến quá trình như nhiệt độ đã hiệu chỉnh theo áp suất để "
               "điều khiển thành phần sản phẩm với các lần cập nhật từ máy phân tích. "
               "Cách tiếp cận này dùng phản ứng nhanh của biến quá trình cùng độ chính "
               "xác của máy phân tích chạy không thường xuyên để đạt kiểm soát thành phần "
               "chặt chẽ."))
    b.append(p("Các nhà máy phân đoạn NGL chịu sự thay đổi lớn về thành phần nguyên liệu "
               "và điều kiện môi trường. Khả năng kháng nhiễu của Connoisseur có thể "
               "giảm nhẹ tác động của những thay đổi này trong khi vận hành thiết bị "
               "gần hơn với giới hạn vật lý."))
    b.append(p("Connoisseur chạy trên các nền tảng máy tính chuẩn ngành và kết nối với "
               "quy trình qua thiết bị điều khiển quá trình hiện có, chẳng hạn DCS và "
               "PLC. Vui lòng liên hệ Invensys để có danh sách đầy đủ các kết nối sẵn có."))
    b.append(p("<b>Kinh tế.</b> Đã ghi nhận mức tăng sản lượng tới 2% và giảm năng lượng "
               "tới 1% mỗi thùng NGL sản xuất với điều khiển dự báo đa biến. Việc tối đa "
               "hóa lượng thành phần giá trị thấp trong sản phẩm giá trị cao và tối "
               "thiểu hóa lượng thành phần giá trị cao trong sản phẩm giá trị thấp có "
               "thể tăng tổng doanh thu của nhà máy. Ngoài ra, độ ổn định của nhà máy "
               "được cải thiện với ít sự can thiệp của người vận hành hơn. Thời gian "
               "hoàn vốn của dự án thường chưa tới một năm."))
    b.append(p("<b>Tháp phân đoạn (NGL), tiếp theo</b>"))
    b.append(p("<b>Các lắp đặt thương mại.</b> Có bốn lắp đặt Connoisseur trong ngành "
               "chế biến khí."))
    b.append(p("<b>Đơn vị cấp phép.</b> Invensys Performance Solutions."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR dùng ký tự vùng riêng trong vùng "
                  "hình ảnh của trang 76 và ngắt từ ở cuối dòng (ví dụ 'frac-tionation', "
                  "'distur-bances' và 'con-straints'); bản dịch ghép lại các từ. Bản in "
                  "ghi 'Application:' có dấu hai chấm, 'Control strategy.' với 'strategy' "
                  "viết thường, và cụm 'reboiler head medium flows'; những điểm này được "
                  "giữ nguyên. Dải màu xanh tài trợ được bỏ qua."))
    b.append(fig(8, F.fig_f088()))

    # ---- Fractionator optimal control, OSA (PDF pp. 78-79) ----
    b.append(p("<b>Điều khiển tối ưu tháp phân đoạn</b>"))
    b.append(p("<b>Các ứng dụng.</b> Các hệ thống phân đoạn tích hợp, chặt chẽ, dựa trên "
               "tri thức gồm Design Simulation Analysis (DSA) và Operation Simulation "
               "Analysis (OSA) đã được phát triển và triển khai để tối đa thu hồi sản "
               "phẩm, kiểm soát chất lượng, tháo nút thắt quy trình, giảm thiểu chất "
               "thải, tiết kiệm năng lượng và điều khiển tối ưu trực tuyến/ngoại tuyến. "
               "Các hệ thống này được tích hợp vào mô phỏng hệ thống lò phản ứng đầu vào "
               "với mô hình động học chặt chẽ, áp dụng cho dừng khẩn cấp, mô phỏng khởi "
               "động, an toàn và phòng ngừa tổn thất, bảo trì và điều khiển dự báo toàn "
               "nhà máy, tháo nút thắt và giảm chi phí."))
    b.append(p("<b>Chiến lược điều khiển.</b>"))
    b.append(p("<b>Phát triển cơ sở dữ liệu tri thức thông tin.</b> Các hệ thống phân "
               "đoạn OSA và DSA đã được phát triển và triển khai dựa trên lịch sử vận "
               "hành toàn dải (trạng thái ổn định và các sự cố quy trình, tải vận hành "
               "đầy đủ từ 60% đến 130%), cũng như thành phần nguyên liệu toàn dải, dữ "
               "liệu vật lý và nhiệt động, và kinh nghiệm thiết kế cùng vận hành phong "
               "phú làm cơ sở tri thức."))
    b.append(p("<b>Phát triển mô hình OSA cho hệ thống phân đoạn.</b> Kết hợp mô phỏng "
               "trạng thái ổn định chặt chẽ với logic mờ OSA, mạng nơ-ron và thuật toán "
               "hỗn loạn hỗ trợ mô phỏng động đa biến dự báo dựa trên tri thức của hệ "
               "chuyên gia, rồi tích hợp vào hệ thống lò phản ứng OSA toàn dải đầu vào "
               "để đạt thu hồi sản phẩm tối đa và tính linh hoạt vận hành bao phủ toàn "
               "dải:"))
    b.append(p("A. Tải vận hành (từ 50% đến 140% công suất thiết kế)"))
    b.append(p("B. Năng suất lò phản ứng toàn dải ở mức độ nghiêm trọng vận hành đầy đủ"))
    b.append(p("C. Quy cách sản phẩm toàn dải, thậm chí thay đổi sản phẩm (sản xuất LLDPE "
               "trong nhà máy HDPE thương mại)"))
    b.append(p("D. Thay đổi thành phần nguyên liệu (đối với dầu thô toàn dải, LPG, "
               "naphtha, gas oil và tỷ lệ cấp liệu trong phân đoạn dầu thô, cũng như các "
               "nhà máy quy trình olefin, ethylbenzene, styrene và caprolactam)."))
    b.append(p("Các mô phỏng OSA này cung cấp tác động đầy đủ của năng suất lò phản ứng "
               "đến nguyên liệu phân đoạn, thu hồi sản phẩm đỉnh/đáy của phân đoạn, điều "
               "kiện vận hành bộ đun lại và bộ ngưng tụ, cải thiện chất lượng sản phẩm, "
               "giảm thiểu năng lượng và chất thải (giảm kết dính polymer ở đáy bộ đun "
               "lại), tháo nút thắt và các ứng dụng điều khiển tối ưu."))
    b.append(p("<b>Triển khai quản lý vận hành.</b> Tư vấn OSA, Tiến sĩ Huang, sẽ thiết "
               "lập các đội OSA phân đoạn liên phòng ban định hướng thực thi theo nhiệm "
               "vụ, với chi phí và chất lượng làm mục tiêu, để tiến hành rà soát thiết "
               "kế, vận hành và xác định mục tiêu; phát triển và triển khai OSA hiện tại "
               "và tương lai, đồng thời liên kết với mô phỏng lò phản ứng cho mô phỏng "
               "vận hành hệ thống quy trình tích hợp, điều khiển tối ưu, tháo nút thắt "
               "và giảm chi phí."))
    b.append(p("<b>Kinh tế.</b> Có thể đạt mức tăng thu hồi sản phẩm tới 3% so với thiết "
               "kế cho hầu hết tháp phân đoạn, với công suất tăng tới 45% so với thiết kế "
               "và giảm tiêu thụ năng lượng tới 40%. Điều này đạt được bằng cách tích hợp "
               "OSA vào các lò phản ứng của quy trình. Có thể giảm chi phí tới 10 triệu "
               "USD mỗi năm về nguyên liệu và đơn giá năng lượng mà không cần cải tạo "
               "phần cứng, với thời gian hoàn vốn chỉ vài tuần."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Hơn 150 tháp phân đoạn đã được cải thiện "
               "bởi các đội OSA phân đoạn tại nhà máy lọc dầu, khí tự nhiên, LNG, LPG, "
               "olefin, LLDPE/HDPE/LDPE/PP, ethylbenzene, cyclohexanone, caprolactam và "
               "polyester do Tiến sĩ Warren Huang chỉ đạo; 25 hội thảo giảm chi phí phân "
               "đoạn đã được tổ chức."))
    b.append(p("<b>Tài liệu tham khảo.</b> Tất cả của Tiến sĩ Warren Huang, OSA: "
               "“Capitalize on LPG Feed Changes,” Oil &#38; Gas Journal, tháng 4 năm "
               "1979; “Improve Naphtha Cracker Operations,” “Improve Process by OSA,” "
               "“Improve Demethanizer Operation,” Hydrocarbon Processing, tháng 2, tháng "
               "5, tháng 12 năm 1980; “Control of Cracking Furnace,” Bằng sáng chế Hoa Kỳ "
               "1981, 1982; “Improve Deethanizer Operation,” “OSA Saves Energy in C2 "
               "Splitter Operations,” Oil &#38; Gas Journal, tháng 6, tháng 9 năm 1980; "
               "“Energy and Resource Conservation in Olefin Plant Design and Operation,” "
               "World Congress, Montreal, Tokyo, Karlsruhe,1982, 1986, 1991; “Refinery, "
               "Petrochemical Process Improvement, Debottleneck on PC,” ISA "
               "Philadelphia,1989; Large Chemical Plant Conference, Antwerp, Belgium, "
               "1992, 1995; INTER PEC CHINA 91, Beijing, 1991, 1995; “OSA Decision "
               "Supported TQM,” Quality Productivity Conference by Hydrocarbon "
               "Processing, Houston, 1993; AIChE meeting, Dallas, 1999, Supply chain "
               "strategy maximize oil, chemical profits conference/workshops, Singapore, "
               "Beijing, 2001, Taipei, 2002."))
    b.append(p("<b>Điều khiển tối ưu tháp phân đoạn, tiếp theo</b>"))
    b.append(p("<b>Đơn vị cấp phép.</b> OSA Int’l Operations Analysis."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'frac-tionation', 'Febru-ary' và 'Hydro-carbon') và thiếu dấu cách sau "
                  "dấu phẩy ở một số chỗ ('Karlsruhe,1982' và 'Philadelphia,1989'); bản "
                  "dịch ghép từ nhưng giữ nguyên các chỗ thiếu dấu cách đó. Dải màu xanh "
                  "tài trợ được bỏ qua."))

    # ---- Fractionator (soft analyzer), C. F. Picou (PDF p. 80) ----
    b.append(p("<b>Tháp phân đoạn (bộ phân tích mềm)</b>"))
    b.append(p("<b>Ứng dụng.</b> Bộ phân tích mềm hữu ích nhất để điều khiển tính chất "
               "sản phẩm đỉnh và sản phẩm dòng bên trong các tháp phân đoạn phức tạp "
               "(tháp phân đoạn chính của chưng cất dầu thô áp suất khí quyển và chân "
               "không, FCCU, thiết bị coking, thiết bị hydrocracking và thiết bị "
               "visbreaking). Bộ phân tích mềm chạy theo thời gian thực dùng các phép đo "
               "áp suất, nhiệt độ và lưu lượng, và dựa trên nguyên lý cơ bản để tính tốc "
               "độ hơi và lỏng bên trong tháp tại các vị trí then chốt, phân số mol, áp "
               "suất riêng phần, điểm bọt và điểm sương."))
    b.append(p("Tính chất chưng cất (ví dụ 90% hoặc điểm cuối) tương quan trực tiếp với "
               "điểm bọt hoặc điểm sương, nhưng chịu ảnh hưởng của các thông số tách (ví "
               "dụ tỷ lệ L/V tại điểm rút mẫu). Phản hồi dữ liệu phòng thí nghiệm định "
               "kỳ giúp hiệu chỉnh sai số mô hình. Các tính chất phụ (ví dụ điểm đục hoặc "
               "điểm đông) tương quan với tổ hợp của các tính chất chưng cất chính. Có "
               "thể dùng Ls và Vs để tính ngập tháp."))
    b.append(p("<b>Chiến lược điều khiển.</b> Bộ phân tích mềm cung cấp đầu vào đáng "
               "tin cậy, tiện lợi cho bộ điều khiển APC. Biến Soft analyzer đáp ứng gần "
               "như giống hệt đầu vào của “máy phân tích cứng”, nhưng thực ra hữu ích "
               "hơn vì nó là tín hiệu liên tục, trái với đầu vào không liên tục điển "
               "hình của máy sắc ký khí."))
    b.append(p("<b>Kinh tế.</b> Bộ phân tích mềm đóng góp trực tiếp vào cải thiện năng "
               "suất các sản phẩm chưng cất có giá trị hơn. Thường đạt được mức dịch "
               "chuyển năng suất 1–2%. Trên một đơn vị chưng cất dầu thô 100-Kbpd, dịch "
               "chuyển năng suất 1% trên nguyên liệu sang sản phẩm có giá trị nâng cấp "
               "tương đối $1/thùng tương ứng cải thiện biên lợi nhuận gộp $0.35 triệu/"
               "năm. Khi đó thời gian thu hồi vốn chỉ vài tháng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Bộ phân tích mềm đã được lắp đặt trên chín "
               "tháp phân đoạn, sáu đơn vị chưng cất dầu thô và/hoặc chân không, hai "
               "thiết bị coking và một thiết bị hydrocracking."))
    b.append(p("<b>Nhà phát triển/đơn vị cấp phép.</b> C. F. Picou Associates, Inc., một "
               "công ty liên kết của GE Automation Services."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'identi-cally', 'chro-matograph' và 'mil-lion') và giữ chữ 'Soft' viết "
                  "hoa giữa câu ở mục Chiến lược; bản dịch ghép từ và giữ nguyên cách "
                  "viết hoa đó. Dải màu xanh tài trợ được bỏ qua."))

    # ---- Fractionator (vacuum distillation), Emerson (PDF pp. 81-82) ----
    b.append(p("<b>Tháp phân đoạn (chưng cất chân không)</b>"))
    b.append(p("<b>Ứng dụng.</b> Các đơn vị chưng cất chân không trong nhà máy lọc dầu "
               "thường có nhiều cơ hội tăng công suất, cải thiện tách sản phẩm, tăng "
               "năng suất chưng cất và giảm tiêu thụ năng lượng bằng các kỹ thuật điều "
               "khiển quy trình tiên tiến hiện đại. SmartProcess Fractionation Optimizer "
               "của Emerson cung cấp các ứng dụng và công cụ được thiết kế sẵn, giúp "
               "PlantWeb của Emerson tăng công suất và chất lượng đồng thời giảm chi "
               "phí. Gói phần mềm dùng bộ điều khiển dự báo mô hình PredictPro (MPC) để "
               "ổn định vận hành đơn vị và duy trì mục tiêu chất lượng sản phẩm ở chi "
               "phí thấp nhất có thể."))
    b.append(p("Đối với các nhà máy lọc dầu nhiên liệu nơi giá trị của các dòng rút bên "
               "gần như bằng nhau, lợi ích chính đến từ việc thu hồi thêm chưng cất từ "
               "cặn chân không. Trong nhà máy lọc dầu dầu bôi trơn, mỗi dòng rút bên có "
               "giá trị khác nhau và chênh lệch giá có thể thay đổi theo điều kiện thị "
               "trường, khiến ứng dụng DeltaV PredictPro MPC với LP nhúng trở nên có "
               "giá trị hơn. Thường các đơn vị chân không tích hợp nhiệt chặt chẽ, tiêu "
               "thụ nhiều nhiên liệu, nên các ứng dụng tối đa thu hồi nhiệt và cải thiện "
               "hiệu suất lò gia nhiệt dễ dàng được chấp nhận."))
    b.append(p("Cảm biến tính chất suy diễn dự báo tính chất chưng cất, tỷ trọng hoặc độ "
               "nhớt của sản phẩm dòng rút bên cũng có thể là công cụ hữu ích. Với DeltaV "
               "Neural, mô hình dự báo dễ dàng được xây dựng từ dữ liệu quá trình và dữ "
               "liệu phòng thí nghiệm lịch sử của nhà máy bằng trình hướng dẫn cấu hình "
               "đồ họa. Dự báo chất lượng sản phẩm chạy theo thời gian thực trong bộ "
               "điều khiển DeltaV với tần suất tới 1/giây để dùng trong chiến lược điều "
               "khiển và hiển thị cho người vận hành."))
    b.append(p("Tính chất nhúng của các công cụ APC DeltaV, PredictPro và Neural, kết "
               "hợp với tính dễ dùng của thế hệ mới, hiện đưa các công cụ này đến tay "
               "mọi kỹ sư điều khiển quy trình. Cả PredictPro và Neural đều được cấu hình "
               "trong cùng môi trường đồ họa dùng để cấu hình vòng PID. Chúng được tích "
               "hợp liền mạch với cơ sở dữ liệu DCS, lưu trữ lịch sử và màn hình người "
               "vận hành mà không cần nỗ lực gì."))
    b.append(p("Các chiến lược điều khiển tiên tiến được thiết kế để đạt một số mục tiêu "
               "vận hành:"))
    b.append(p("• Tối đa tốc độ cấp liệu theo giới hạn đơn vị (khi mong muốn)"))
    b.append(p("• Ổn định và kiểm soát chất lượng sản phẩm theo quy cách"))
    b.append(p("• Tối đa năng suất các dòng rút bên có giá trị hơn đến giới hạn chất lượng"))
    b.append(p("• Giảm thiểu tiêu thụ năng lượng của đơn vị trên mỗi thùng nguyên liệu."))
    b.append(p("<b>Chiến lược điều khiển.</b> Một bộ điều khiển dự báo mô hình PredictPro "
               "duy nhất được cấu hình để thao tác các dòng rút bên và dòng tuần hoàn, "
               "nhiệt độ đầu ra lò gia nhiệt, lưu lượng cặn khí quyển và hồi lưu đỉnh. "
               "Các biến được kiểm soát chính gồm biến chất lượng suy diễn, điểm cắt hoặc "
               "nhiệt độ đã hiệu chỉnh theo áp suất cho mỗi điểm rút sản phẩm. Các ràng "
               "buộc gồm giới hạn van, bơm, nhiệt độ và lưu lượng hơi/lỏng. LP nhúng "
               "trong bộ điều khiển PredictPro cho phép dùng chi phí để đưa đơn vị về "
               "vùng có lợi nhuận cao nhất. Có thể cấu hình bộ điều khiển với tới năm "
               "chiến lược vận hành khác nhau do người vận hành lựa chọn."))
    b.append(p("Tổng tốc độ nạp của đơn vị được điều khiển trong một mô-đun riêng phân "
               "chia nguyên liệu giữa các nhánh lò. Một khối điều khiển cân bằng nhánh "
               "được dùng để cân bằng nhiệt độ đầu ra của từng nhánh lò gia nhiệt. Điều "
               "khiển cháy có thể dùng để giảm thiểu không khí dư cho lò và cung cấp các "
               "chức năng giới hạn chéo không khí–nhiên liệu. Bộ điều khiển tỷ lệ hơi "
               "được dùng trên các tháp tách bên để điều chỉnh tiêu thụ hơi theo tốc độ "
               "và chênh lệch năng suất."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Nhiều thành phần, gồm DeltaV Predict và "
               "PreditPro, đã được triển khai trên ba đơn vị chân không trên toàn thế "
               "giới, trong đó đơn vị lâu nhất đã vận hành hơn hai năm."))
    b.append(p("<b>Lợi ích.</b> Điều khiển tiên tiến cho đơn vị chưng cất chân không "
               "thường mang lại tiết kiệm kinh tế từ các nguồn sau:"))
    b.append(p("• Công suất bổ sung nhờ vận hành gần hơn giới hạn thiết bị quy trình "
               "thực tế"))
    b.append(p("• Năng suất cao hơn các sản phẩm có giá trị hơn"))
    b.append(p("• Chi phí năng lượng thấp hơn trên mỗi thùng nguyên liệu"))
    b.append(p("• Tách sản phẩm tốt hơn"))
    b.append(p("<b>Tháp phân đoạn (chưng cất chân không), tiếp theo</b>"))
    b.append(p("• Kiểm soát chất lượng sản phẩm ổn định hơn, ít sản phẩm ngoài quy cách "
               "hơn và cải thiện vận hành đơn vị phía sau."))
    b.append(p("Giá trị danh nghĩa của các lợi ích này thường nằm trong khoảng $0.03–0.08 "
               "cho mỗi thùng nguyên liệu, tùy vào ưu đãi của nhà máy lọc dầu đối với "
               "công suất chân không, chênh lệch giá sản phẩm và chi phí nhiên liệu."))
    b.append(p("<b>Đơn vị cấp phép.</b> Emerson Process Management."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'predic-tive', 'equip-ment' và 'pro-ducts'), dùng ký tự mũi tên vùng "
                  "riêng làm dấu đầu dòng trong danh sách lợi ích và ghi 'wordwide' thay "
                  "vì 'worldwide'; bản dịch ghép từ, dùng dấu đầu dòng thông thường và "
                  "sửa chính tả theo bản in. Bản in giữ nguyên tên 'PreditPro' ở mục lắp "
                  "đặt thương mại. Dải màu xanh tài trợ được bỏ qua."))

    return "".join(b)


def body_en():
    b = []

    # ---- Fractionator (light products), Yokogawa (PDF p. 74) ----
    b.append(p("<b>Fractionator (light products)</b>"))
    b.append(p("<b>Application.</b> Some plants are totally dedicated to fractionation, "
               "such as an NGL separation facility or gas plant. Other processes, both "
               "batch and continuous, utilize fractionation for product separation and "
               "quality control. Despite the general similarity of most light product "
               "fractionators, considerable variation occurs in operating objectives "
               "and in auxiliary equipment such as reboilers and coolers. Advanced "
               "control strategies should be tailored accordingly."))
    b.append(p("<b>Strategy.</b> A number of advanced control modules have been "
               "developed for light fractionator control. However, it is important that "
               "these modules be correctly selected, combined and tailored to reflect "
               "plant-to-plant differences such as:"))
    b.append(p("• Tower physical design"))
    b.append(p("• Plant operating objectives"))
    b.append(p("• Plant operating environment (constraints and disturbances)"))
    b.append(p("• Plant economics."))
    b.append(p("Light fractionator advanced control strategies use a combination of the "
               "following control modules:"))
    b.append(p("• Constraint control"))
    b.append(p("• Total heat (Q) control"))
    b.append(p("• Internal reflux control"))
    b.append(p("• Decoupling"))
    b.append(p("• Analyzer control"))
    b.append(p("• Feed-forward control"))
    b.append(p("• Deadtime compensation"))
    b.append(p("• Multivariable control"))
    b.append(p("• Floating pressure control"))
    b.append(p("• Energy optimization"))
    b.append(p("• Inferred properties."))
    b.append(p("<b>Economics.</b> Payback periods of 6–18 months are common, and are "
               "derived from the following benefits."))
    b.append(p("• Increased throughput (if needed)"))
    b.append(p("• Greater operating stability and turndown ratio"))
    b.append(p("• Improved product quality"))
    b.append(p("• Reduced environmental impact"))
    b.append(p("• Reduced product giveaway"))
    b.append(p("• Decreased energy consumption."))
    b.append(p("<b>Commercial installations.</b> This technology has been successfully "
               "installed at many sites including gas plants, refinery and chemical "
               "processes, and in the finishing area of batch petrochemical plants."))
    b.append(p("<b>Licensor.</b> Yokogawa Corporation of America, Systems Division."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'frac-tionator', 'devel-oped' and 'pro-ducts') and uses private-use "
                  "arrow glyphs as bullets in the control-module list; this translation "
                  "rejoins the words and uses ordinary bullets. The blue 'CLICK HERE to "
                  "e-mail for more information' strip at the foot of the page is "
                  "web-page sponsor artwork, not handbook text, and is omitted."))
    b.append(fig(6, F.fig_f086()))

    # ---- Fractionator (light products), Honeywell (PDF p. 75) ----
    b.append(p("<b>Fractionator (light products)</b>"))
    b.append(p("<b>Application.</b> The objective of light product fractionator control "
               "is to achieve desired separation, maximum recovery of most valuable "
               "products, minimum energy consumption and operation in safe and stable "
               "conditions. These controls are used for the gas plants of various "
               "refining units, which include crude, FCC, coker, reformer and "
               "hydrocracking processes or may be applied to a common gas concentration "
               "unit. Similar controls are used in other refining and petrochemical "
               "units that involve product fractionation and absorption. Natural gas "
               "plants also use controls similar to those described here. Honeywell’s "
               "Profit Controller, based on Robust Multivariable Predictive Control "
               "technology (RMPCT), is used in these applications for control and "
               "economic optimization. This advanced algorithm minimizes tuning "
               "requirements and maintains good control under changing conditions and "
               "model error. Model identification is available online using Profit "
               "Stepper and offline using Profit Design Studio. These fractionator "
               "controls can be dynamically integrated with Profit Controllers in "
               "associated process units by using an upper-level Profit Optimizer, which "
               "also uses Profit Controller algorithms."))
    b.append(p("<b>Strategy.</b> A light product fractionator Profit Controller usually "
               "has three to five manipulated variables. Reflux flow and reboiler "
               "heating medium flow are almost always manipulated and overhead pressure "
               "is usually manipulated. Preheat temperature may be manipulated when a "
               "preheater exists. In many cases, fractionator feed flow must be treated "
               "as a disturbance (feedforward) variable. In those few instances when "
               "additional feed is available and economics favors maximizing it, the "
               "Profit Controller can manipulate the feed rate up to whatever constraint "
               "is limiting."))
    b.append(p("Light products usually require online analyzers for composition "
               "measurement. Some product compositions may be inferred (e.g., Rvp and "
               "ASTM D86 specifications). Product quality models are based upon standard "
               "toolkits, or can be developed using Honeywell’s Profit SensorPro, a "
               "state-of-the-art statistical package for developing inferential models."))
    b.append(p("There are situations where a Profit Controller is not required. "
               "Fractionators that have only two manipulated variables, are not difficult "
               "to control and do not have opportunities for optimization may be "
               "controlled more simply by standard advanced control techniques, such as "
               "feedforward or ratio controls."))
    b.append(p("<b>Economics.</b> Typical benefits range from 5¢/bbl to 10¢/bbl of feed "
               "with typical paybacks from 6 to 12 months."))
    b.append(p("<b>Commercial installations.</b> Profit Controllers have been "
               "implemented on more than 120 light product fractionators, including 50 "
               "FCC gas concentration units and 23 gas plants and LNG facilities."))
    b.append(p("<b>Licensor.</b> Honeywell Industry Solutions."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'refin-ing', 'predic-tive' and 'frac-tionators') and the blue sponsor "
                  "strip at the foot of the page is omitted; this translation rejoins the "
                  "words and omits the strip."))
    b.append(fig(7, F.fig_f087()))

    # ---- Fractionator (NGL), Invensys (PDF pp. 76-77) ----
    b.append(p("<b>Fractionator (NGL)</b>"))
    b.append(p("<b>Application:</b> The natural gas liquids (NGL) fractionation process "
               "offers significant advanced control opportunities. Economic drivers for "
               "the application of Connoisseur MPC include throughput maximization, "
               "energy minimization and optimum product compositions."))
    b.append(p("A typical NGL fractionation train consists of a deethanizer, "
               "depropanizer, debutanizer and butanes splitter. The products include "
               "ethane, propane, iso-butane, normal butane and natural gasoline "
               "(pentanes plus). A multivariable controller can be configured; either "
               "one for each tower or one for all towers. A local LP optimizer will "
               "determine optimum setpoints for the manipulated variables to obtain "
               "maximum benefits without violating any constraints."))
    b.append(p("<b>Control strategy.</b> By manipulating feed rate, reflux flows and "
               "reboiler head medium flows and monitoring typical disturbances—such as "
               "feed composition and ambient temperature—a Connoisseur MPC application "
               "can:"))
    b.append(p("• Maximize feed rate to the fractionation train without violating "
               "operating constraints"))
    b.append(p("• Maintain top and bottom product qualities"))
    b.append(p("• Minimize tower pressures"))
    b.append(p("• Honor operating constraints."))
    b.append(p("For tighter composition control, inferred properties based on process "
               "variables such as pressure-compensated temperatures can be used to "
               "control product compositions with analyzer updates. This approach "
               "utilizes fast process variable response and accuracy of infrequent "
               "analyzers to achieve tight compositional control."))
    b.append(p("NGL fractionation plants are subject to large changes in the feed "
               "composition and ambient conditions. The disturbance rejection "
               "capabilities of Connoisseur can lessen the effects of these changes while "
               "operating the equipment closer to physical constraints."))
    b.append(p("Connoisseur runs on industry-standard computing platforms and connects "
               "to the process via existing process control equipment, such as DCS and "
               "PLCs. Please contact Invensys for a full list of available connections."))
    b.append(p("<b>Economics.</b> Up to 2% production increases and 1% energy reductions "
               "per barrel of NGL produced have been experienced with multivariable "
               "predictive control. Maximizing the quantity of lesser-valued components "
               "in higher-valued products and minimizing the quantity of higher-valued "
               "components in lower-valued products can increase total plant revenue. In "
               "addition, plant stability improves with less operator intervention. "
               "Project payouts are typically less than one year."))
    b.append(p("<b>Fractionator (NGL), continued</b>"))
    b.append(p("<b>Commercial installations.</b> There are four Connoisseur installations "
               "in the gas processing industry."))
    b.append(p("<b>Licensor.</b> Invensys Performance Solutions."))
    b.append(note("<b>Source note:</b> The OCR uses private-use glyphs in the image-text "
                  "region of p. 76 and breaks words at line ends (for example, "
                  "'frac-tionation', 'distur-bances' and 'con-straints'); these are "
                  "rejoined. The print has 'Application:' with a colon, 'Control "
                  "strategy.' with a lowercase 'strategy', and the phrase 'reboiler head "
                  "medium flows'; these quirks are retained. The blue sponsor strip is "
                  "omitted."))
    b.append(fig(8, F.fig_f088()))

    # ---- Fractionator optimal control, OSA (PDF pp. 78-79) ----
    b.append(p("<b>Fractionator optimal control</b>"))
    b.append(p("<b>Applications.</b> Integrated rigorous, knowledge-based fractionation "
               "system Design Simulation Analysis (DSA) and Operation Simulation "
               "Analysis (OSA) systems have been developed and implemented to maximize "
               "product recovery, quality control, process debottlenecking, waste "
               "minimization, energy conservation and on/offline optimal control. These "
               "systems are integrated into a rigorous, kinetic model front-end reactor "
               "system simulation applied for emergency shutdown, startup simulation, "
               "safety and loss prevention, maintenance applications and plantwide "
               "predictive control, debottlenecking and cost reductions."))
    b.append(p("<b>Strategy.</b>"))
    b.append(p("<b>Information knowledge base development.</b> OSA and DSA fractionation "
               "systems have been developed and implemented based on full-range operating "
               "history (steady-state and process upsets, full operating load, from 60% to "
               "130%), and full-range feed compositions, physical and thermodynamic data, "
               "and extensive design and operating experience as the knowledge base."))
    b.append(p("<b>Fractionation system OSA models development.</b> Combining rigorous "
               "steady-state simulation with OSA fuzzy logic, neural net and chaos "
               "algorithm supported expert system knowledge-based multivariate dynamic "
               "predictive simulation and integrated into front-end OSA full-range "
               "reactor system OSA to achieve maximum products recovery and operating "
               "flexibility that covers the full range:"))
    b.append(p("A. Operating loads (from 50% to 140% of design capacity)"))
    b.append(p("B. Full-range reactor yields in full operating severity"))
    b.append(p("C. Full-range product specifications, even product changes (produce LLDPE "
               "in commercial HDPE plant)"))
    b.append(p("D. Feed composition changes (for full-range crude oils, LPG, naphtha, gas "
               "oils and feed ratios in crude fractionation, olefin, ethylbenzene, styrene "
               "and caprolactam process plants)."))
    b.append(p("These OSA simulations provide full impact of reactor yields on "
               "fractionation feeds, fractionation top/bottom products recovery, reboiler "
               "and condenser operating conditions, products quality improvement, energy "
               "and waste minimization (cut reboiler bottom polymer fouling), "
               "debottlenecking and optimal control applications."))
    b.append(p("<b>Operations management implementation.</b> OSA consultant, Dr. Huang, "
               "will set up cost, quality as a goal, mission performance-oriented "
               "cross-departmental execution fractionation OSA teams to conduct design, "
               "operation review and goal definition; develop and implement current and "
               "future OSA, and tie into reactors simulation for integrated process "
               "system operations simulation, optimal control, debottlenecking and cost "
               "reduction."))
    b.append(p("<b>Economics.</b> Up to a 3% increase in products recovery over design can "
               "be achieved for most fractionators with up to 45% increase over design "
               "capacity and up to 40% cut in energy consumption. This is achieved by "
               "integrating into process reactors OSA. Up to $10-million cost cut "
               "annually in feedstock and energy unit costs without hardware retrofit, "
               "with payout in a few weeks is possible."))
    b.append(p("<b>Commercial installations.</b> Over 150 fractionators have been "
               "improved by refinery, natural gas, LNG, LPG, olefin, LLDPE/HDPE/LDPE/PP, "
               "ethylbenzene, cyclohexanone, caprolactam and polyester plant fractionation "
               "OSA teams directed by Dr. Warren Huang; 25 fractionation cost reduction "
               "workshops have been offered."))
    b.append(p("<b>References.</b> All by Dr. Warren Huang, OSA: “Capitalize on LPG Feed "
               "Changes,” Oil &#38; Gas Journal, April 1979; “Improve Naphtha Cracker "
               "Operations,” “Improve Process by OSA,” “Improve Demethanizer Operation,” "
               "Hydrocarbon Processing, February, May, December 1980; “Control of Cracking "
               "Furnace,” US Patents 1981, 1982; “Improve Deethanizer Operation,” “OSA "
               "Saves Energy in C2 Splitter Operations,” Oil &#38; Gas Journal, June, "
               "September 1980; “Energy and Resource Conservation in Olefin Plant Design "
               "and Operation,” World Congress, Montreal, Tokyo, Karlsruhe,1982, 1986, "
               "1991; “Refinery, Petrochemical Process Improvement, Debottleneck on PC,” "
               "ISA Philadelphia,1989; Large Chemical Plant Conference, Antwerp, Belgium, "
               "1992, 1995; INTER PEC CHINA 91, Beijing, 1991, 1995; “OSA Decision "
               "Supported TQM,” Quality Productivity Conference by Hydrocarbon "
               "Processing, Houston, 1993; AIChE meeting, Dallas, 1999, Supply chain "
               "strategy maximize oil, chemical profits conference/workshops, Singapore, "
               "Beijing, 2001, Taipei, 2002."))
    b.append(p("<b>Fractionator optimal control, continued</b>"))
    b.append(p("<b>Licensor.</b> OSA Int’l Operations Analysis."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'frac-tionation', 'Febru-ary' and 'Hydro-carbon') and drops spaces "
                  "after commas in a few places ('Karlsruhe,1982' and "
                  "'Philadelphia,1989'); words are rejoined but those missing spaces are "
                  "retained. The blue sponsor strip is omitted."))

    # ---- Fractionator (soft analyzer), C. F. Picou (PDF p. 80) ----
    b.append(p("<b>Fractionator (soft analyzer)</b>"))
    b.append(p("<b>Application.</b> Soft analyzers are most useful for control of overhead "
               "and sidestream product properties in complex fractionators (main "
               "fractionators for crude atmospheric and vacuum distillation, FCCU, "
               "cokers, hydrocrackers, and visbreakers). Soft analyzers run in real time "
               "using pressure, temperature and flow measurements, and rely on first "
               "principles for calculating column internal vapor and liquid rates at key "
               "locations, mole fractions, partial pressures, bubble points and dew "
               "points."))
    b.append(p("Distillation properties (e.g., 90% or end point) are correlated directly "
               "with the bubble point or dew point, but as influenced by separation "
               "parameters (e.g., the L/V ratio at the draw point). Periodic laboratory "
               "data feedback helps correct for model inaccuracies. Secondary properties "
               "(e.g., cloud or freeze) are correlated with a combination of the primary "
               "distillation properties. The Ls and Vs can also be used for flooding "
               "calculations."))
    b.append(p("<b>Strategy.</b> Soft analyzers provide reliable, convenient inputs for "
               "APC controllers. The Soft analyzer variable responds more or less "
               "identically to a “hard analyzer” input, but is actually more useful "
               "because it is a continuous signal, as opposed to a typical discontinuous "
               "gas chromatograph input."))
    b.append(p("<b>Economics.</b> Soft analyzers contribute directly to improving yields "
               "of the more valuable distillate products. Yield shifts of 1–2% are "
               "regularly achieved. On a 100-Kbpd crude distillation unit, a yield shift "
               "of 1% on feed to a product with a relative upgrade value of $1/bbl "
               "represents an improvement in gross operating margin of $0.35 "
               "million/year. Payback would then be a couple of months."))
    b.append(p("<b>Commercial Installations.</b> Soft analyzers have been installed on "
               "nine fractionators, six crude and/or vacuum distillation units, two cokers "
               "and one hydrocracker."))
    b.append(p("<b>Developer/licensor.</b> C. F. Picou Associates, Inc., an affiliate of "
               "GE Automation Services."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'identi-cally', 'chro-matograph' and 'mil-lion') and capitalizes 'Soft' "
                  "mid-sentence in the Strategy item; words are rejoined and the "
                  "capitalization is retained. The blue sponsor strip is omitted."))

    # ---- Fractionator (vacuum distillation), Emerson (PDF pp. 81-82) ----
    b.append(p("<b>Fractionator (vacuum distillation)</b>"))
    b.append(p("<b>Application.</b> Vacuum distillation units in refineries often have "
               "many opportunities for increasing capacity, improving product separation, "
               "increasing distillate yields and lowering energy consumption using modern "
               "advanced process control techniques. Emerson’s SmartProcess Fractionation "
               "Optimizer provides pre-engineered applications and tools that power "
               "Emerson’s PlantWeb to improve throughput and quality, while reducing "
               "costs. The package utilizes a PredictPro model predictive controller "
               "(MPC) to help stabilize unit operation and maintain product quality "
               "targets at the lowest possible cost."))
    b.append(p("For fuels refineries where the individual side draws are almost equal in "
               "value, the key benefit comes from recovering more distillates from the "
               "vacuum resid. In a lube refinery, each sidedraw has a different value and "
               "the price differentials can change depending on market conditions, making "
               "the DeltaV PredictPro MPC application with its embedded LP even more "
               "valuable. Often vacuum units are highly heat integrated, large fuel "
               "consumers, so applications that maximize heat recovery and improve heater "
               "efficiency are easily justified."))
    b.append(p("Inferential property sensors that predict distillation properties, "
               "density or viscosity of the side draw products can also be valuable "
               "tools. With DeltaV Neural, predictive models are easily built from plant "
               "historical process and laboratory data using graphical configuration "
               "wizards. The product quality predictions run in real time in a DeltaV "
               "controller as frequently as 1/sec for use in control strategies and "
               "display to the operators."))
    b.append(p("The embedded nature of the DeltaV APC tools, PredictPro and Neural, "
               "combined with next-generation ease-of-use features now puts these tools "
               "in the hands of every process control engineer. Both PredictPro and "
               "Neural are configured in the same graphical environment used to configure "
               "PID loops. They are seamlessly integrated with the DCS database, historian "
               "and operator displays without any effort."))
    b.append(p("Advanced control strategies are designed to achieve a number of operating "
               "objectives:"))
    b.append(p("• Maximize feed rate against unit constraints (when desired)"))
    b.append(p("• Stabilize and control product qualities to specifications"))
    b.append(p("• Maximize yield of more valuable side draws up to quality limits"))
    b.append(p("• Minimize unit energy consumption per barrel feed."))
    b.append(p("<b>Strategy.</b> A single PredictPro model predictive controller is "
               "configured to manipulate the side draw and pumparound flows, heater "
               "outlet temperature, atmospheric resid rate and top reflux. Key controlled "
               "variables include inferred quality variables, cutpoints or "
               "pressure-compensated temperatures for each product draw. Constraints "
               "include valve, pump, temperature and vapor/liquid traffic limits. The "
               "embedded LP in the PredictPro controller allows costs to be used to drive "
               "the unit to the most profitable region. The controller can be configured "
               "with up to five different operating strategies that are selectable by the "
               "operator."))
    b.append(p("Total unit charge rate is controlled in a separate module that splits the "
               "feed between furnace passes. A pass balancing control block is used to "
               "equalize outlet temperatures from each of the heater passes. Combustion "
               "controls can be used to minimize excess air to the heater and provide the "
               "air-fuel cross-limiting functions. Steam ratio controllers are used on "
               "side strippers to adjust steam consumption with rates and yield "
               "differences."))
    b.append(p("<b>Commercial installations.</b> Various components including DeltaV "
               "Predict and PreditPro have been implemented on three vacuum units "
               "worldwide, with the oldest in operation for over two years."))
    b.append(p("<b>Benefits.</b> Vacuum distillation unit advanced controls typically "
               "produce economic savings from the following sources:"))
    b.append(p("• Additional capacity from operating closer to actual process equipment "
               "limits"))
    b.append(p("• Higher yields of more valuable products"))
    b.append(p("• Lower energy cost per barrel of feed"))
    b.append(p("• Improved product separation"))
    b.append(p("<b>Fractionator (vacuum distillation), continued</b>"))
    b.append(p("• More stable product quality controls, fewer off-spec products and "
               "improved downstream unit operation."))
    b.append(p("The nominal value for these benefits is normally in the range of "
               "$0.03–0.08 per barrel feed, depending on the refinery incentives for "
               "vacuum capacity, differential product prices and fuel costs."))
    b.append(p("<b>Licensor.</b> Emerson Process Management."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'predic-tive', 'equip-ment' and 'pro-ducts'), uses private-use arrow "
                  "glyphs as bullets in the benefits list, and reads 'wordwide' where the "
                  "print has 'worldwide'; words are rejoined, ordinary bullets are used "
                  "and the spelling follows the print. The print retains the name "
                  "'PreditPro' in the commercial-installations item. The blue sponsor "
                  "strip is omitted."))

    return "".join(b)
