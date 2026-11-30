# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 7 (PDF pp. 60-65).

Printed entries: three vendor FCCU applications, FCCU (catalyst monitoring)
and FCCU/RCCU.  The two printed diagrams are figures 7.1 and 7.2.
"""
from hp_common import fig, note, p

import hpfig07 as F


def body_vi():
    b = []

    # -------------------------------------------- FCCU (PDF p. 60)
    b.append(p("<b>FCCU</b>"))
    b.append(p("Ứng dụng. Các thiết bị cracking xúc tác chất lỏng (FCCUs) mang lại lợi ích điều "
               "khiển tiên tiến đáng kể nhờ quy mô nâng cấp sản phẩm, chi phí vận hành cao và các "
               "tương tác đa biến khó khăn. Các Profit Controller dựa trên Công nghệ Điều khiển "
               "Dự báo Đa biến Bền vững (RMPCT) được dùng trong các ứng dụng này để điều khiển "
               "trực tuyến và tối ưu hóa kinh tế. Thuật toán tiên tiến này giảm thiểu yêu cầu "
               "chỉnh tinh và duy trì điều khiển tốt trong điều kiện thay đổi và có sai số mô "
               "hình. Nhận dạng mô hình có sẵn trong môi trường Windows. Các điều khiển "
               "lò phản ứng/thiết bị tái sinh này có thể được tích hợp động với các điều khiển "
               "tháp phân đoạn chính và thiết bị tập trung khí của FCC bằng một Profit Optimizer "
               "cấp cao hơn, cũng dùng thuật toán RMPCT. Các điều khiển này cũng áp dụng được cho "
               "các thiết bị cracking cặn (RCC). Ngoài ra, khi có thay đổi đáng kể về chất lượng "
               "liệu hoặc về kinh tế, Profit Bridge được dùng cùng các mô hình động học chặt chẽ "
               "để cập nhật hệ số năng suất của lò phản ứng. UniSim, công cụ mô phỏng quy trình "
               "của Honeywell, có thể được dùng để lưu trữ các mô hình động học chặt chẽ."))
    b.append(p("Chiến lược. Bộ tối ưu hóa tích hợp sẵn của Profit Controller được cấu hình để "
               "tối ưu giá trị sản phẩm của lò phản ứng và/hoặc tối đa hóa liệu vào. Điều khiển "
               "và tối ưu phi tuyến được cung cấp khi Profit Bridge được dùng để cập nhật hệ số "
               "năng suất của lò phản ứng. Cân bằng carbon của thiết bị tái sinh, mức độ phản ứng "
               "và thông lượng được điều khiển bằng cách điều chỉnh lưu lượng liệu và không khí "
               "đốt, áp suất thiết bị tái sinh và lò phản ứng, thiết bị làm mát xúc tác cùng nhiệt "
               "độ ống đứng, nhằm tối đa hóa sản xuất các sản phẩm có giá trị cao hơn trong các "
               "giới hạn vận hành. Các điều khiển dùng lưu lượng sản phẩm đo được hoặc dự đoán và "
               "lưu lượng xúc tác được tính toán. Các biến được điều khiển có thể gồm: • %O2 "
               "trong khí thải • pha đặc của thiết bị tái sinh • nhiệt độ %CO trong khí thải. "
               "Các ràng buộc được xét có thể gồm: • nhiệt độ thiết bị tái sinh • chênh áp "
               "lò phản ứng/thiết bị tái sinh • tỷ lệ xúc tác/dầu • độ chuyển hóa • giới hạn van "
               "trượt • công suất thiết bị làm mát xúc tác • chênh áp van trượt • nhiệt độ khay "
               "dưới của tháp phân đoạn chính • mức tháp phân đoạn chính • áp suất hút của máy "
               "nén khí ướt. Phép tính độ chuyển hóa, lưu lượng xúc tác và năng suất sản phẩm dựa "
               "trên điều kiện vận hành, có phản hồi từ các giá trị đo được. Các phép tính này "
               "được thực hiện bằng các bộ công cụ tiêu chuẩn cung cấp tập hợp các chương trình "
               "có thể cấu hình thân thiện với người dùng. Các phép tính của bộ công cụ có thể "
               "dựa trên một mô hình động học chặt chẽ. Một mô hình động học chặt chẽ cũng có thể "
               "được dùng để xác định các mục tiêu vận hành tối ưu cho tối ưu hóa trực tuyến."))
    b.append(p("Kinh tế. Dựa trên nhiều khảo sát quy trình, lợi ích điển hình từ 13¢/bbl đến "
               "30¢/bbl liệu tươi và tăng thông lượng lên đến 5%, với thời gian thu hồi vốn "
               "điển hình từ 6 đến 12 tháng."))
    b.append(p("Các lắp đặt thương mại. Các điều khiển đã được triển khai trên 78 thiết bị FCC "
               "và RCC. Tối ưu hóa phi tuyến đã được triển khai trên hơn 10 thiết bị."))
    b.append(p("Đơn vị cấp phép. Honeywell Industry Solutions."))

    # -------------------------------------------- FCCU (PDF p. 61)
    b.append(p("<b>FCCU</b>"))
    b.append(p("Ứng dụng. Tính tương tác của FCCU rất phù hợp để đạt được lợi ích đáng kể từ các "
               "ứng dụng điều khiển và tối ưu đa biến. Giải pháp của Invensys tối đa hóa lợi nhuận "
               "của FCCU và cải thiện vận hành. Các mục tiêu điển hình là tối đa hóa thông lượng "
               "thiết bị, cân bằng áp suất thiết bị tái sinh với lò phản ứng, tối đa hóa khả năng "
               "đốt coke, tăng mức độ phản ứng, kiểm soát chất lượng sản phẩm, tăng năng suất các "
               "sản phẩm có giá trị hơn và tối ưu sử dụng năng lượng. Bộ điều khiển đa biến (MPC) "
               "và bộ tối ưu thời gian thực (RTO) phối hợp với nhau để đạt được các lợi ích này. "
               "RTO xác định các ràng buộc vận hành và chất lượng đại diện cho điều kiện tối ưu "
               "về kinh tế, rồi gửi điểm đặt tới MPC để duy trì vận hành tại các điều kiện đó. "
               "MPC nhận biết tương tác động của hệ thống, cho phép đẩy vận hành tiến xa hơn tới "
               "các ràng buộc nhằm tối đa lợi ích kinh tế."))
    b.append(p("Chiến lược điều khiển. Phần lò phản ứng/thiết bị tái sinh của bộ điều khiển xử lý "
               "điều khiển cháy và mức độ phản ứng của lò phản ứng. Việc cháy trong thiết bị tái "
               "sinh chủ yếu được xử lý bằng cách thao tác không khí đốt, nhưng cũng có thể được "
               "điều khiển bằng cách thao tác chất lượng liệu và/hoặc áp suất thiết bị tái sinh. "
               "Mức độ phản ứng được điều khiển thông qua bộ điều khiển nhiệt độ ống đứng. Thường "
               "thì mục tiêu vận hành của phần điều khiển này là tối đa hóa lưu lượng tuần hoàn "
               "xúc tác đồng thời tối đa hóa thông lượng hoặc nhiệt độ ống đứng. Bộ điều khiển "
               "tuân thủ mọi ràng buộc vận hành được đo. Điều khiển sản phẩm của tháp phân đoạn "
               "chính của FCC phụ thuộc nhiều vào thay đổi ở phần lò phản ứng/thiết bị tái sinh. "
               "Chất lượng sản phẩm cho MPC có thể do máy phân tích trực tuyến cung cấp hoặc được "
               "tính từ các tính chất suy đoán. Bộ điều khiển phản ứng với điều kiện thay đổi trong "
               "lò phản ứng/thiết bị tái sinh, tăng năng suất các thành phần có giá trị hơn và "
               "điều khiển chặt chẽ hơn các quy cách chất lượng sản phẩm. Các ràng buộc của máy "
               "nén khí ướt được bảo đảm. Bộ điều khiển bảo đảm sử dụng phù hợp mạch tuần hoàn "
               "và mạch bùn để đạt hiệu suất năng lượng hoặc hiệu suất tách tối đa. Nên dùng một "
               "MPC duy nhất để xử lý cả phần lò phản ứng/thiết bị tái sinh lẫn phần tháp phân "
               "đoạn chính. Các điều khiển thiết bị thu hồi khí, đôi khi do một bộ điều khiển "
               "khác xử lý, cũng được đưa vào để cải thiện hiệu suất tách và giảm tiêu thụ năng "
               "lượng. MPC dùng máy phân tích và/hoặc tính chất suy đoán để điều khiển hệ thống "
               "theo đúng quy cách yêu cầu. Ngoài ra, có thể tối ưu tích hợp nhiệt giữa thiết bị "
               "thu hồi xăng và tháp phân đoạn chính để giảm mức sử dụng năng lượng tổng thể của "
               "thiết bị và cho phép thông lượng tối đa bằng cách giải phóng hiệu quả các ràng "
               "buộc vận hành. Giải pháp của Invensys độc lập với công nghệ điều khiển. Tuy nhiên, "
               "phần mềm Connoisseur MPC thường được dùng. Phần mềm này cung cấp nhiều tính năng "
               "với một khoản phí cấp phép duy nhất, gồm công nghệ thích ứng thời gian thực, "
               "nhiều bộ mô hình và loại mô hình, cùng môi trường lập trình vĩ mô thời gian thực "
               "tích hợp. Các mô hình mạng nơ-ron RBF phi tuyến và khả năng logic mờ cũng có sẵn. "
               "Phần mềm loại bỏ các nhiễu loạn không đo được nhờ mô hình dạng tự hồi quy với đầu "
               "vào ngoại sinh (ARX). Loại mô hình này thường có khả năng loại bỏ nhiễu loạn không "
               "đo được vượt trội so với các sơ đồ điều khiển dựa trên mô hình đáp ứng xung hữu "
               "hạn (FIR) không tham số. ROMeo (Rigorous On-line Modeling with Equation-based "
               "Optimization) bảo đảm nhà máy luôn vận hành ở mức tối ưu chung của toàn nhà máy. "
               "ROMeo là môi trường mô hình hóa và tối ưu hóa hiện đại nhất của Invensys, cung "
               "cấp giao diện người dùng chung cho mọi khía cạnh của ứng dụng tối ưu thời gian "
               "thực. Người dùng làm việc trong môi trường này để hoàn thành mô phỏng sơ đồ dòng "
               "chảy, cấu hình đối chiếu dữ liệu, xác định hàm mục tiêu kinh tế và cấu hình các "
               "tác vụ lập lịch cùng trình tự thực thi theo thời gian thực."))
    b.append(p("Kinh tế. Lợi ích điển hình từ điều khiển và tối ưu hóa dao động từ $0.1 đến "
               "$0.30/bbl liệu. Thời gian thu hồi vốn của dự án thường chỉ là vài tháng."))
    b.append(p("Các lắp đặt thương mại. Hiện ROMeo được lắp đặt tại năm thiết bị FCC và các ứng "
               "dụng điều khiển đa biến tại 32 thiết bị, với ba dự án ROMeo khác đang bắt đầu "
               "phát triển mô hình."))
    b.append(p("Đơn vị cấp phép. Invensys Performance Solutions."))

    # -------------------------------------------- FCCU (PDF p. 62)
    b.append(p("<b>FCCU</b>"))
    b.append(p("Ứng dụng. Cracking xúc tác chất lỏng là một quy trình chính của nhà máy lọc dầu "
               "dùng để nâng cấp các dòng dầu nặng thành olefin, xăng và dầu tuần hoàn. Các phản "
               "ứng tương tác của cracking và đốt coke, kết hợp với tuần hoàn xúc tác vật lý, "
               "khiến FCCU trở thành một trong những quy trình nhà máy lọc dầu khó ổn định nhất."))
    b.append(p("Chiến lược. Gói điều khiển tiên tiến dùng điều khiển dự báo đa biến (MVPC) để giữ "
               "thiết bị trước các ràng buộc thay đổi và tại các mục tiêu vận hành. Các thông số "
               "được điều khiển thường gồm mức độ phản ứng, lưu lượng liệu tươi và liệu tuần "
               "hoàn, nhiệt độ thiết bị tái sinh, oxy dư và cân bằng áp suất của thiết bị. Gói "
               "điều khiển tuân thủ nhiều ràng buộc vận hành, cả trong lẫn xuôi dòng của khu vực "
               "lò phản ứng/thiết bị tái sinh. Các phép tính điểm sôi ASTM suy đoán được dùng để "
               "điều khiển tính chất xăng thô và LCO của tháp phân đoạn chính. Công nghệ này dùng "
               "một mô hình động trực tuyến để tính quy cách sản phẩm từ các phép đo sẵn có của "
               "tháp phân đoạn, từ đó loại bỏ độ trễ tín hiệu, chi phí và bảo trì của máy phân "
               "tích điểm sôi trực tuyến. Các phép tính suy đoán đóng vai trò như một “máy phân "
               "tích ảo”, chuyển kết quả tới MVPC dưới dạng biến được điều khiển. Ngoài ra, MVPC "
               "có thể phù hợp hoặc không phù hợp với nhà máy khí của FCCU, tùy vào từng ứng dụng "
               "cụ thể."))
    b.append(p("Kinh tế. Điều khiển tiên tiến cho một FCCU lớn có thể tăng lợi nhuận lên tới $5 "
               "triệu/năm, và thời gian thu hồi vốn khoảng 12–18 tháng là phổ biến đối với các "
               "thiết bị thương mại nhỏ. Những lợi ích này thường đến từ tăng thông lượng và/hoặc "
               "cải thiện năng suất sản phẩm."))
    b.append(p("Các lắp đặt thương mại. Công nghệ điều khiển tiên tiến của chúng tôi đã được "
               "lắp đặt trên bảy thiết bị FCC."))
    b.append(p("Đơn vị cấp phép. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(1, F.fig_f071()))

    # -------------------------------------------- FCCU (catalyst monitoring) (PDF pp. 63-64)
    b.append(p("<b>FCCU (giám sát xúc tác)</b>"))
    b.append(p("Ứng dụng. Các thông số vận hành then chốt từ các thiết bị FCC tại chỗ được thu "
               "thập và tập trung để chia sẻ an toàn với đơn vị cung cấp xúc tác FCC đã chọn "
               "và/hoặc các chuyên gia xúc tác bên ngoài khác. Các phép tính hiệu năng xúc tác tiên "
               "tiến được tích hợp với dữ liệu thu thập để định lượng hiệu năng năng suất và cho "
               "phép đơn vị cung cấp xúc tác từ xa cung cấp phân tích chủ động cùng hỗ trợ khắc "
               "phục sự cố khi cần. Ứng dụng này tăng đóng góp lợi nhuận của FCC bằng cách tối ưu "
               "việc sử dụng và hiệu quả của xúc tác."))
    b.append(p("Chiến lược. <b>Không cần phần mềm mới tại chỗ:</b> Ứng dụng FCC Catalyst "
               "Monitoring được triển khai như một giải pháp lưu trữ từ xa. Ứng dụng kết hợp thu "
               "thập dữ liệu quy trình thời gian thực với lưu trữ an toàn và tích hợp các phép "
               "tính hiệu năng độc quyền. Ứng dụng không yêu cầu cài đặt phần mềm mới tại chỗ hay "
               "hỗ trợ địa phương và được cung cấp như một dịch vụ được hỗ trợ đầy đủ từ Industrial "
               "Evolution và đơn vị cung cấp xúc tác. <b>Truy cập an toàn mọi lúc, mọi nơi:</b> "
               "Các chuyên gia xúc tác có thể xem an toàn quá trình vận hành FCC quá khứ và hiện "
               "tại theo thời gian thực từ bất kỳ máy tính nào có kết nối Internet, thông qua bảng "
               "dữ liệu và đồ thị trong một trình duyệt Web chuẩn. Nếu được nhà máy lọc dầu cho "
               "phép, dữ liệu cũng có thể được chuyển sang môi trường khác (ví dụ bảng tính, cơ "
               "sở dữ liệu SQL, hệ thống PI, v.v.) để phân tích thêm. Mọi truy cập của người dùng "
               "chỉ tới các trang Web; không cấp cho người dùng quyền truy cập vào bất kỳ hệ "
               "thống nào của địa điểm. <b>Hỗ trợ cộng tác thời gian thực:</b> Việc lưu trữ từ xa "
               "thuận lợi cho cộng tác thời gian thực giữa nhân sự nhà máy và chuyên gia xúc tác "
               "ngoài địa điểm. Cả hai bên có thể đồng thời xem dữ liệu quy trình và kết quả tính "
               "hiệu năng để cùng khắc phục sự cố và tối ưu vận hành FCC. Nhân sự tại chỗ không "
               "còn phải thu thập dữ liệu thủ công sau sự kiện, và chuyên gia xúc tác không còn "
               "phải xử lý dữ liệu bị thiếu hoặc không đầy đủ. <b>Cảnh báo điện tử do người dùng "
               "cấu hình:</b> Ứng dụng FCC Catalyst Monitoring có khả năng tự động báo cho nhà máy "
               "lọc dầu và/hoặc chuyên gia xúc tác từ xa khi hiệu năng FCC thay đổi so với mục "
               "tiêu hoặc giới hạn quy định. Người dùng có thể cá nhân hóa cảnh báo của mình, "
               "nhận qua thư điện tử, điện thoại di động, máy nhắn tin, v.v. <b>Dịch vụ giám sát xúc "
               "tác:</b> Ứng dụng FCC Catalyst Monitoring thường được cung cấp dưới dạng dịch vụ "
               "hàng tháng cùng với đơn vị cung cấp xúc tác hoặc một chuyên gia bên thứ ba đáng "
               "tin cậy. Dịch vụ này đã có sẵn cùng hầu hết các đơn vị cung cấp xúc tác FCC lớn."))
    b.append(p("Kinh tế. Ứng dụng FCC Catalyst Monitoring mang lại các lợi ích sau: • Tăng năng "
               "suất FCC • Lượng xúc tác được bổ sung tối ưu • Giảm chi phí xúc tác • Khắc phục "
               "sự cố đáp ứng nhanh hơn • Hỗ trợ kỹ thuật được nâng cao."))
    b.append(fig(2, F.fig_f072()))
    b.append(p("<b>FCCU (giám sát xúc tác), tiếp theo</b>"))
    b.append(p("Các lắp đặt thương mại. FCC Catalyst Monitor đã có mặt trên thị trường và được "
               "lắp đặt để cộng tác với hầu hết các đơn vị cung cấp xúc tác hàng đầu từ năm 2002. "
               "Các dịch vụ kết nối an toàn, thu thập dữ liệu và lưu trữ nền tảng đã được cung cấp "
               "cho hơn 1.000 địa điểm và thiết bị trên khắp thế giới."))
    b.append(p("Đơn vị cấp phép. Industrial Evolution, Inc."))

    # -------------------------------------------- FCCU/RCCU (PDF p. 65)
    b.append(p("<b>FCCU/RCCU</b>"))
    b.append(p("Ứng dụng. Một bộ điều khiển đa biến DMCplus quy mô lớn, dùng cho một ứng dụng "
               "duy nhất, tối đa hóa lợi nhuận của thiết bị cracking xúc tác chất lỏng (FCCU) và "
               "các thiết bị cracking xúc tác cặn (RCCU) bằng cách thao tác mọi biến chính trong "
               "lò phản ứng, thiết bị tái sinh và tháp phân đoạn chính. Một bộ điều khiển riêng "
               "được lắp đặt trên nhà máy khí để tối đa phân tách sản phẩm và ngăn ngập tháp. Khi "
               "các ràng buộc của nhà máy khí thường hạn chế liệu vào ống đứng/độ chuyển hóa, một "
               "phần hoặc toàn bộ nhà máy khí và FCCU hiện có thể được xử lý trong một bộ điều "
               "khiển duy nhất. Tối ưu thời gian thực phi tuyến tạo lợi ích kinh tế tối đa và được "
               "thực hiện bằng cách ghép bộ điều khiển với một mô hình FCCU chặt chẽ. Mô hình Aspen "
               "Plus Optimizer mô phỏng các hỗn hợp và hóa học phức tạp của FCCU, đồng thời mô "
               "hình hóa các vòng tuần hoàn nhiệt và vật liệu trong tháp phân đoạn chính và nhà "
               "máy khí tích hợp nhiệt. Hệ thống dựa trên phương trình này giải đồng thời các "
               "phương trình cân bằng nhiệt và vật liệu chặt chẽ trong khi tối ưu một hàm lợi "
               "nhuận kinh tế. Aspen FCC, một trong những mô hình lò phản ứng nhà máy lọc dầu thế "
               "hệ mới của AspenTech, mô phỏng chặt chẽ động học và thủy động lực của lò phản "
               "ứng, thiết bị tái sinh, các ống đứng, van trượt và đường chuyển trong FCCU. Các "
               "mô hình này dự báo chính xác năng suất cho nhiều nguyên liệu và điều kiện vận "
               "hành. Aspen FCC cũng hữu ích cho việc tạo vector quy hoạch/LP (vector cơ sở và "
               "vector dịch chuyển), các tác vụ kỹ thuật như lựa chọn nguyên liệu và xúc tác, "
               "tháo nút thắt và tối ưu, cùng giám sát hiệu năng thiết bị trực tuyến. Các nhà máy "
               "lọc dầu có thể so sánh dự báo với hiệu năng thực tế, chẩn đoán sự cố và nhận "
               "biết xu hướng hiệu suất cơ học cùng các nút thắt."))
    b.append(p("Chiến lược. Bộ điều khiển DMCplus thao tác lưu lượng liệu và nhiệt độ gia nhiệt "
               "sơ bộ, máy thổi không khí, nhiệt độ ống đứng, áp suất thiết bị tái sinh, áp suất "
               "hút của máy nén khí, dòng hồi lưu của tháp phân đoạn, các điểm rút sản phẩm và "
               "các mạch tuần hoàn. Các biến được điều khiển gồm chênh áp van trượt và vị trí "
               "van, nhiệt độ thiết bị tái sinh, oxy dư trong khí thải (hoặc tỷ lệ CO/CO2 đối với "
               "vận hành cháy một phần), chênh áp tháp phân đoạn, chất lượng sản phẩm, cùng các "
               "ràng buộc của máy thổi không khí và máy nén khí. Để tối đa lưu lượng liệu hoặc độ "
               "chuyển hóa, các ràng buộc trong hệ thống gia nhiệt sơ bộ, lò phản ứng, thiết bị "
               "tái sinh, tháp phân đoạn và máy nén phải được đưa vào một mô hình động duy nhất, "
               "và bộ điều khiển có thể gồm cả nhà máy khí. Loại trừ bất kỳ ràng buộc nào khỏi bộ "
               "điều khiển sẽ làm giảm lợi nhuận. Chương trình tuyến tính (LP) của DMCplus được "
               "giải ở mỗi lần lặp của bộ điều khiển. Dựa trên mô hình năng suất ngoại tuyến và "
               "kinh tế của thiết bị, LP dùng các giá trị hiện tại của biến thao tác và giá trị "
               "trạng thái ổn định dự đoán cho từng biến được điều khiển. Năng suất FCCU là phi "
               "tuyến và thường không quan sát được từ dữ liệu thử nghiệm của nhà máy, và việc "
               "hiểu các đánh đổi giữa điều kiện vận hành và năng suất là mối quan tâm then chốt. "
               "Aspen FCC cho phép đánh giá hành vi quá trình phi tuyến, hành vi LP và chi phí LP "
               "cho một số kịch bản vận hành khả thi khác nhau. Chi phí LP của DMCplus có thể dễ "
               "dàng được cập nhật chặt chẽ bằng Aspen FCC, ngay cả khi điều kiện vận hành và/hoặc "
               "nguyên liệu thay đổi. Mô hình FCCU chặt chẽ chạy song song với bộ điều khiển như "
               "một bộ tối ưu trực tuyến, thu dữ liệu DCS và điều chỉnh các thông số mô hình trạng "
               "thái ổn định để phù hợp với vận hành hiện tại. Mô hình kiểm tra dữ liệu bằng một "
               "tập quy tắc cho dữ liệu không hợp lệ. Với các thông số này, các biến then chốt "
               "được điều chỉnh trong các ràng buộc vận hành để tối đa một hàm lợi nhuận kinh tế. "
               "Sau đó, các mục tiêu tối ưu được tải xuống bộ điều khiển để thực hiện. Các phương "
               "phép thực hành tốt nhất và nhân sự APC FCC được áp dụng trong các dự án của "
               "AspenTech để bảo đảm chất lượng triển khai nhất quán."))
    b.append(p("Kinh tế. Lợi ích từ giải pháp FCCU của AspenTech cho một thiết bị điển hình dao "
               "động từ 10 đến 35 cent/thùng."))
    b.append(p("Các lắp đặt thương mại. AspenTech đã lắp đặt các bộ điều khiển đa biến trên hơn "
               "100 FCCU.Có 10 lắp đặt thương mại của Aspen FCC."))
    b.append(p("Đơn vị cấp phép. Aspen Technology, Inc."))

    return "".join(b)


def body_en():
    b = []

    # -------------------------------------------- FCCU (PDF p. 60)
    b.append(p("<b>FCCU</b>"))
    b.append(p("Application. Fluidized catalytic cracking Units (FCCUs) provide significant "
               "advanced control benefits because of the large product upgrades, expensive "
               "operating costs and difficult multivariable interactions. Profit Controllers "
               "based on Robust Multivariable Predictive Control Technology (RMPCT) are used in "
               "these applications for online control and economic optimization. This advanced "
               "algorithm minimizes tuning requirements and maintains good control under "
               "changing conditions and model error. Model identification is available in the "
               "Windows environment. These reactor/regenerator controls can be dynamically "
               "integrated with the FCC main fractionator and gas concentration unit controls by "
               "using an upper-level Profit Optimizer, which also uses RMPCT algorithms. These "
               "controls also are applicable to resid cracking (RCC) units. In addition, when "
               "significant feed quality or economic changes are present, Profit Bridge is used "
               "in conjunction with rigorous kinetic models to update reactor yield gains. "
               "UniSim, Honeywell’s process simulation tool, can be used to host the rigorous "
               "kinetic models."))
    b.append(p("Strategy. The Profit Controller built-in optimizer is configured for reactor "
               "product value optimization and/or feed maximization. Nonlinear control and "
               "optimization are provided when Profit Bridge is used to update the reactor yield "
               "gains. Regenerator carbon balance, reaction severity and throughput are "
               "controlled by adjusting feed and combustion air rates, regenerator and reactor "
               "pressures, the catalyst cooler and riser temperature to maximize production of "
               "higher-value products within operating limits. The controls utilize measured or "
               "predicted product rates and calculated catalyst flow. Controlled variables may "
               "include: • Flue gas %O2 • Regenerator dense phase • Flue gas %CO temperature. "
               "Constraints considered may include: • Regenerator temperatures • "
               "Reactor/regenerator delta-pressure • Catalyst-to-oil ratio • Conversion • Slide "
               "valve limits • Catalyst cooler duty • Slide valve differential pressures • Main "
               "fractionator lower tray temperature • Main fractionator level • Wet gas "
               "compressor suction pressure. Conversion, catalyst flow and product yields "
               "calculations are based on operating conditions, with feedback from measured "
               "values. These calculations are performed using standard toolkits that provide a "
               "standard, user-friendly collection of configurable programs. The toolkit "
               "calculations may be based on a rigorous kinetic model. A rigorous kinetic model "
               "may also be used to determine optimum operating targets for online optimization."))
    b.append(p("Economics. Based on numerous process surveys, typical benefits range from 13¢/bbl "
               "to 30¢/bbl of fresh feed and up to a 5% increase in throughput with typical "
               "paybacks from 6 to 12 months."))
    b.append(p("Commercial installations. Controls have been implemented on 78 FCC and RCC units. "
               "Nonlinear optimization has been implemented on more than 10 units."))
    b.append(p("Licensor. Honeywell Industry Solutions."))

    # -------------------------------------------- FCCU (PDF p. 61)
    b.append(p("<b>FCCU</b>"))
    b.append(p("Application. The interactive nature of the FCCU is ideal for realizing "
               "significant benefits from multivariable control and optimization applications. "
               "Invensys’ solution maximizes FCCU profitability and improves operation. Typical "
               "objectives are to maximize unit throughput, balance regenerator versus reactor "
               "pressure, maximize coke burning capacity, increase severity, control product "
               "qualities, increase yields of the more valuable products, and optimize energy "
               "utilization. The multivariable controller (MPC) and real-time optimizer (RTO) "
               "work together to achieve these benefits. The RTO identifies operating and "
               "quality constraints that represent economically optimal conditions and sends "
               "setpoints to the MPC to enforce operation at these conditions. The MPC recognizes "
               "dynamic system interaction to allow operation to be pushed even further to "
               "constraints to maximize economic benefit."))
    b.append(p("Control strategy. The reactor/regenerator section of the controller handles the "
               "combustion control and reactor severity. Combustion in the regenerator is handled "
               "primarily by manipulating combustion air, but may also be controlled by "
               "manipulating feed quality and/or the regenerator pressure. The reaction severity "
               "is controlled through manipulation of the riser temperature controller. "
               "Typically, the operating objective for this section of the controller is to "
               "maximize catalyst circulation while maximizing throughput or riser temperature. "
               "The controller observes all measured operating constraints. The FCC main "
               "fractionator product control is highly dependent upon changes in the "
               "reactor/regenerator section. Product qualities for the MPC can be provided by "
               "online analyzers or inferred property calculations. The controller reacts to "
               "changing conditions in the reactor/regenerator, increases the yields of more "
               "valuable components, and provides tighter control of product quality "
               "specifications. Wet gas compressor constraints are enforced. The controller "
               "ensures the appropriate utilization of the pumparound and slurry circuit for "
               "maximum energy or separation efficiency. A single MPC is recommended for handing "
               "the reactor/regenerator and main fractionator sections. Gas recovery unit "
               "controls, sometimes handled in a different controller, are also included to "
               "improve separation efficiency and reduce energy consumption. The MPC utilizes "
               "analyzers and/or inferred properties to control the system to the required "
               "specifications. In addition, heat integration between the gasoline recovery unit "
               "and main fractionator can be optimized to reduce overall unit energy utilization "
               "and allow maximum throughput by efficiently relieving operating constraints. "
               "Invensys’ solution is control technology-independent. However, Connoisseur MPC "
               "software is typically used. It offers a number of features under a single license "
               "fee. These include real-time adaptive technology, multiple model sets and types, "
               "and an integrated real-time macro- programming environment. Nonlinear RBF neural "
               "network models and fuzzy logic capabilities are also available. It rejects "
               "unmeasured disturbances with its Auto-Regressive with exogenous input (ARX) type "
               "models. This model type often has superior unmeasured disturbance rejection "
               "capabilities over control schemes based on the nonparametric finite impulse "
               "response (FIR) models. Rigorous On-line Modeling with Equation-based Optimization "
               "(ROMeo) ensures that the plant continually operates at an overall plant wide "
               "optimum. ROMeo is Invensys’ state-of-the-art modeling and optimization "
               "environment that provides a common user interface for all aspects of a real-time "
               "optimization application. Users work in this environment to complete flowsheet "
               "modeling, configuration of data reconciliation, definition of economic objective "
               "functions and configuration of scheduling and sequencing tasks for execution in "
               "real time."))
    b.append(p("Economics. Typical control and optimization benefits range from $0.1 to $0.30/bbl "
               "feed. Project payouts are typically only a few months."))
    b.append(p("Commercial Installations. Currently ROMeo is installed at five FCC units and "
               "multivariable control applications at 32 units, with three additional other "
               "ROMeo projects starting model development."))
    b.append(p("Licensor. Invensys Performance Solutions."))

    # -------------------------------------------- FCCU (PDF p. 62)
    b.append(p("<b>FCCU</b>"))
    b.append(p("Application. Fluid catalytic cracking is a major refinery process for upgrading "
               "heavy oil streams into olefins, gasoline and cycle oil. The interacting reactions "
               "of cracking and coke combustion, combined with physical catalyst circulation, "
               "make the FCCU one of the most difficult refinery processes to stabilize."))
    b.append(p("Strategy. The advanced control package uses multivariable predictive control "
               "(MVPC) to hold the unit against changing constraints and at operational targets. "
               "Controlled parameters typically include reaction severity, fresh and recycle feed "
               "rates, regenerator temperature(s), excess oxygen and unit pressure balance. The "
               "control package honors multiple operating constraints, both within and downstream "
               "of the reactor/regenerator area. Inferred ASTM boiling point calculations are "
               "used for control of main fractionator raw gasoline and LCO properties. This "
               "technology uses an online dynamic model to calculate product specifications from "
               "commonly available fractionator measurements, thus eliminating the signal delay, "
               "cost and maintenance of online boiling analyzers. The inferential calculations "
               "serve as a “virtual analyzer” whose results are passed to the MVPC as controlled "
               "variables. In addition, MVPC may or may not be appropriate for the FCCU gas plant, "
               "depending on the specific application."))
    b.append(p("Economics. Advanced control of a large FCCU can increase profitability by up to "
               "$5 million/yr, and payback times on the order of 12–18 months are common for small "
               "commercial units. These benefits typically derive from increased throughput "
               "and/or improved product yields."))
    b.append(p("Commercial installations. Our advanced control technology has been installed on "
               "seven FCC units."))
    b.append(p("Licensor. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(1, F.fig_f071()))

    # -------------------------------------------- FCCU (catalyst monitoring) (PDF pp. 63-64)
    b.append(p("<b>FCCU (catalyst monitoring)</b>"))
    b.append(p("Application. Key operating parameters from onsite FCC units are collected and "
               "centralized for secure sharing with the selected FCC catalyst vendor(s) or other "
               "external catalyst expert(s). Advanced catalyst performance calculations are "
               "integrated with the collected data to quantify yield performance and enable the "
               "catalyst vendor to remotely provide proactive analyses and as-needed "
               "troubleshooting support. The application increases the FCC profit contribution by "
               "optimizing catalyst use and efficiency."))
    b.append(p("Strategy. <b>No new onsite software:</b> The FCC Catalyst Monitoring application "
               "is implemented as a remotely hosted solution. It combines real-time process data "
               "collection with secure hosting and integration with proprietary performance "
               "calculations. The application requires no onsite installation of new software or "
               "local support and is provided as a fully supported service from Industrial "
               "Evolution and the catalyst vendor. <b>Secure AnyWhere/AnyTime access:</b> "
               "Catalyst experts can securely view past and current FCC operation in real time "
               "from any Internet-connected PC via data tables and graphical displays using a "
               "standard Web browser. If authorized by the refinery, the data can also be "
               "transferred into another environment (e.g., spreadsheet, SQL database, PI System, "
               "etc.) for further analysis. All user access is to the Web pages only; no user "
               "access is granted to any site systems. <b>Real-time collaboration enabled:</b> "
               "Remote hosting facilitates real-time collaboration between plant staff and "
               "offsite catalyst experts. Both parties can view process data and performance "
               "calculation results simultaneously to troubleshoot and optimize FCC operations "
               "together. After-the-fact manual data collection is no longer required of site "
               "personnel, and catalyst experts no longer have to deal with missing or incomplete "
               "data. <b>User-configurable electronic alerting:</b> The FCC Catalyst Monitoring "
               "application comes with the ability to automatically alert refinery and/or remote "
               "catalyst experts of changes in FCC performance versus specified targets or "
               "limits. Users can personalize their own alerts, which can be received via e-mail, "
               "cell phone, pager, etc. <b>Catalyst monitoring service:</b> The FCC Catalyst "
               "Monitoring application is typically delivered as a monthly service in conjunction "
               "with your catalyst vendor or a trusted third-party specialist. This service is "
               "already available in conjunction with most major FCC catalyst vendors."))
    b.append(p("Economics. The FCC Catalyst Monitoring application provides the following "
               "benefits: • Increased FCC yield • Optimum catalyst addition • Reduced catalyst "
               "costs • More responsive troubleshooting • Enhanced technical support."))
    b.append(fig(2, F.fig_f072()))
    b.append(p("<b>FCCU (catalyst monitoring), continued</b>"))
    b.append(p("Commercial installations. The FCC Catalyst Monitor has been commercially "
               "available and installed for collaboration with most leading catalyst vendors "
               "since 2002. The underlying secure connectivity, data collection and hosting "
               "services have been delivered to over 1,000 sites and units around the world."))
    b.append(p("Licensor. Industrial Evolution, Inc."))

    # -------------------------------------------- FCCU/RCCU (PDF p. 65)
    b.append(p("<b>FCCU/RCCU</b>"))
    b.append(p("Application. A single-application, large-scale DMCplus multivariable controller "
               "maximizes fluidized catalytic cracking unit (FCCU) and residuum catalytic "
               "cracking units (RCCU) profitability by manipulating all primary variables in the "
               "reactor, regenerator and main fractionator. A separate controller is installed on "
               "the gas plant to maximize product separation and prevent column flooding. When "
               "gas plant constraints frequently limit riser feed/conversion, part or all of the "
               "gas plant and FCCU may now be addressed in a single controller. Nonlinear, "
               "real-time optimization creates maximum economic benefits and is achieved by "
               "coupling the controller with a rigorous FCCU model. An Aspen Plus Optimizer model "
               "simulates the FCCU’s complex mixtures and chemistry, simultaneously modeling the "
               "heat and material recycles in the heat-integrated main fractionator and gas "
               "plant. This equation-based system simultaneously solves rigorous heat and "
               "material balance equations while optimizing an economic profit function. Aspen "
               "FCC, one of AspenTech’s new generation of refinery reactor models, rigorously "
               "simulates the kinetics and hydrodynamics of the reactor, regenerator, risers, "
               "slide valves and transfer lines in the FCCU. These models accurately predict "
               "yields for a wide range of feedstocks and operating conditions. Aspen FCC is also "
               "instrumental for use in planning/LP vector generation (base and shift vectors), "
               "engineering tasks such as feedstock and catalyst selection, debottlenecking and "
               "optimization, and online unit performance monitoring. Refiners can compare "
               "predictions with actual performance, diagnose problems and identify mechanical "
               "efficiency trends and bottlenecks."))
    b.append(p("Strategy. A DMCplus controller manipulates the feed flow and preheat temperature, "
               "air blower, riser temperature, regenerator pressure, gas compressor suction "
               "pressure, fractionator reflux, product draws and pumparounds. Controlled "
               "variables include slide valve differential pressures and valve positions, "
               "regenerator temperatures, flue gas excess oxygen (or CO/CO2 ratio for partial "
               "combustion operation), fractionator differential pressures, product qualities, "
               "and air blower and gas compressor constraints. To maximize feed rate or "
               "conversion, constraints in the preheat system, reactor, regenerator, "
               "fractionator and compressor must be included in one dynamic model, and the "
               "controller can include the gas plant. Excluding any of these constraints from "
               "the controller limits profitability. The DMCplus linear program (LP) is solved at "
               "each controller iteration. Based on an offline yield model and unit economics, "
               "the LP uses current manipulated variable values and predicted steady-state "
               "values for each controlled variable. FCCU yields are nonlinear and typically not "
               "observable from plant test data, and understanding operating condition/yield "
               "tradeoffs are a key concern. Aspen FCC allows evaluating nonlinear process and "
               "LP behavior and LP costs for a number of feasible different operating scenarios. "
               "DMCplus LP costs can easily be updated rigorously with Aspen FCC, even when "
               "operating conditions and/or feedstocks change. The rigorous FCCU model executes "
               "alongside the controller as an online optimizer, capturing DCS data and adjusting "
               "steady-state model parameters to conform to current operation. The model "
               "validates data with a set of rules for invalid data. With these parameters, key "
               "variables are adjusted within operating constraints to maximize an economic "
               "profit function. Optimization targets are then downloaded to the controller for "
               "implementation. FCC APC best-practice methods and personnel are employed in "
               "AspenTech projects to ensure consistent implementation quality."))
    b.append(p("Economics. Benefits from AspenTech’s FCCU solution for a typical unit range from "
               "10 to 35 cents/barrel."))
    b.append(p("Commercial installations. AspenTech has installed multivariable controllers on "
               "over 100 FCCUs.There are 10 commercial installations of Aspen FCC."))
    b.append(p("Licensor. Aspen Technology, Inc."))

    return "".join(b)
