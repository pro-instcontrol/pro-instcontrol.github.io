# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 10 (PDF pp. 84-93).

Printed entries: Heavy hydrocarbon stream identification, Hydrocracker,
Hydrocracker/hydrotreater [2], Hydrogen production, Hydrotreater, Hydrotreating
and Hydrotreating (catalyst monitoring).  Figures 10.1-10.3 are simplified
vector redrawings rather than facsimiles.
"""
from hp_common import fig, note, p

import hpfig10 as F


def body_vi():
    b = []

    # -------------------------------------------- Heavy hydrocarbon stream identification (PDF p. 84)
    b.append(p("<b>Nhận dạng dòng hydrocarbon nặng</b>"))
    b.append(p("Ứng dụng. Sử dụng quang phổ hồng ngoại gần (NIR) tại đường hoặc ngoại tuyến để "
               "cung cấp thông tin chất lượng cho giám sát và điều khiển tiên tiến các thiết bị "
               "quy trình. Ứng dụng này kết hợp kỹ thuật mô hình hóa toán học của Topnir và một "
               "pin nhiệt độ cao được cấp bằng sáng chế (đến 200°C)."))
    b.append(p("Chiến lược. • Phân tích tại đường các tính chất liệu FCC: trọng số riêng, % lưu "
               "huỳnh, độ nhớt, CCR, chỉ số khúc xạ, điểm anilin, KUOP, hàm lượng nitơ tổng, hàm "
               "lượng kim loại (Ni, V), chỉ số crackability và cokability • Phân tích tại đường "
               "cặn của thiết bị visbreaker/nứt nhiệt: độ ổn định, MCRT/Conradson Carbon, độ nhớt, "
               "tỷ trọng, asphaltene, lưu huỳnh ước tính • Phân tích tại đường các cặn dài và ngắn: "
               "MCRT/Conradson carbon, độ nhớt, asphaltene, sáp, lưu huỳnh • Phân tích tại đường "
               "hoặc trực tuyến bitum/nhựa đường: độ thâm nhập, điểm mềm, tỷ trọng và độ nhớt • "
               "Phân tích trực tuyến dầu bôi trơn: hydrocarbon thơm đa vòng, lưu huỳnh, CCR, điểm "
               "đông đặc, độ nhớt, chỉ số độ nhớt, hàm lượng sáp/dầu."))
    b.append(p("Kinh tế. • Cải thiện hệ số vận hành của tối ưu hóa theo thời gian thực cho các "
               "thiết bị xử lý cặn, ví dụ FCC • Cải thiện kiểm soát chất lượng bitum (thiết bị "
               "chân không, thiết bị thổi, thiết bị pha trộn) • Cải thiện hệ số vận hành của các "
               "chiến lược APC trên các thiết bị xử lý cặn."))
    b.append(p("Các lắp đặt thương mại. Một số nhà máy lọc dầu ở Tây Âu và Đông Á."))
    b.append(p("Các đơn vị cấp phép: • Pin nhiệt độ cao: Shell Global Solutions (công nghệ "
               "Residir) • TOPNIR: Topnir Systems"))

    b.append(fig(1, F.fig_f101()))

    # -------------------------------------------- Hydrocracker (PDF p. 85)
    b.append(p("<b>Lò hydrocracking</b>"))
    b.append(p("Ứng dụng. Mục tiêu chính của điều khiển lò phản ứng hydrocracking là cung cấp "
               "vận hành an toàn, ổn định trong các ràng buộc của thiết bị. Các mục tiêu thứ cấp "
               "gồm điều khiển chuyển hóa/tồn kho, điều khiển biên dạng giường và tối đa hóa liệu "
               "cấp. Honeywell’s Profit Controller, dựa trên Robust Multivariable Predictive "
               "Control Technology (RMPCT), được dùng trong các ứng dụng này để điều khiển trực "
               "tuyến và tối ưu hóa kinh tế. Thuật toán tiên tiến này giảm thiểu yêu cầu chỉnh "
               "định và duy trì điều khiển tốt trong điều kiện thay đổi và sai số mô hình. Nhận "
               "dạng mô hình có sẵn trực tuyến dùng Proft Stepper và ngoại tuyến dùng Profit "
               "Design Studio. Các điều khiển lò phản ứng này có thể được tích hợp động với các "
               "điều khiển khác của phân đoạn hydrocracking, gồm các dãy lò phản ứng song song và "
               "tháp phân đoạn sản phẩm, bằng cách dùng Profit Optimizer cấp cao, cũng dùng thuật "
               "toán Profit Controller."))
    b.append(p("Chiến lược. Bộ tối ưu hóa tích hợp của Profit Controller được cấu hình để tối ưu "
               "hóa giá trị sản phẩm lò phản ứng và/hoặc tối đa hóa liệu cấp. Lưu lượng khí "
               "nhiên liệu lò gia nhiệt, lưu lượng hydrogen dập và lưu lượng liệu được điều "
               "chỉnh để duy trì độ chuyển hóa và thông lượng, đồng thời duy trì điều kiện vận "
               "hành an toàn. Triệt nhiễu được áp dụng để ổn định điều khiển nhiệt độ giường, "
               "tính đến bản chất tỏa nhiệt và tương tác mạnh của vận hành hydrocracking."))
    b.append(p("Các biến được điều khiển có thể gồm: • Nhiệt độ giường trung bình có trọng số "
               "(WABT) • Biên dạng lò phản ứng (hoặc nhiệt độ giường) • Độ chuyển hóa của lò phản "
               "ứng."))
    b.append(p("Các ràng buộc được xét gồm: • Nhiệt độ giường lò phản ứng • Chênh lệch nhiệt độ "
               "lò phản ứng • Van dập hydrogen • Hydrogen bổ sung • Tỷ lệ hydrogen/hydrocarbon • "
               "Vận tốc dòng tại bộ làm mát hiệu ứng • Tỷ lệ tạo coke tính toán."))
    b.append(p("Các phép tính năng suất sản phẩm và tỷ lệ tạo coke dùng đầu vào điều kiện vận "
               "hành có thể dựa trên các mô hình động học chặt chẽ, cũng có thể được dùng để xác "
               "định cải thiện điều khiển và tối ưu hóa. Việc bổ sung các phương trình động học "
               "phản ứng cơ bản có thể áp dụng để nâng cao lợi ích điều khiển và tối ưu hóa bằng "
               "Profit Bridge cập nhật mô hình trực tuyến. Các mô hình quy trình UniSim của "
               "Honeywell hoặc các mô hình bên thứ ba khác có thể được tích hợp liền mạch để đạt "
               "lợi ích tối ưu hóa phi tuyến bền vững. Ngoài ra, hệ thống Tối ưu hóa Thời gian "
               "thực ProfitMax có thể cung cấp các điểm đặt tối ưu hóa trạng thái ổn định cho "
               "Profit Controller và Profit Optimizer. Bằng cách cập nhật mô hình, lưu lượng liệu "
               "tối ưu có thể được tính dựa trên sự suy giảm xúc tác và chiều dài chu kỳ mong "
               "muốn. Ngoài ra, ảnh hưởng của độ chuyển hóa và biên dạng nhiệt độ giường lên năng "
               "suất sản phẩm và tuổi thọ xúc tác có thể được cập nhật để tối đa hóa năng suất "
               "sản phẩm và chiều dài chu kỳ."))
    b.append(p("Kinh tế. Lợi ích điển hình từ 8¢/bbl đến 28¢/bbl liệu tươi. Các lợi ích này gồm "
               "cải thiện tách sản phẩm nhờ vận hành ổn định lò phản ứng. Lợi ích bổ sung gồm kéo "
               "dài chu kỳ vận hành và vận hành an toàn hơn."))
    b.append(p("Các lắp đặt thương mại. Điều khiển đã được triển khai trên 20 lò hydrocracking. "
               "Tối ưu hóa mô hình trực tuyến chặt chẽ đã được áp dụng cho năm thiết bị."))
    b.append(p("Đơn vị cấp phép. Honeywell Industry Solutions."))

    # -------------------------------------------- Hydrocracker/hydrotreater (PDF p. 86)
    b.append(p("<b>Lò hydrocracking/lò hydrotreating</b>"))
    b.append(p("Ứng dụng. Điều khiển quy trình tiên tiến và tối ưu hóa theo thời gian thực có "
               "thể áp dụng cho các vận hành hydrocracking và hydrotreating nhằm cải thiện đáng "
               "kể hiệu năng thiết bị. Các mô hình chặt chẽ phát triển cho tối ưu hóa có thể dùng "
               "để mô hình hóa động học và dự báo chính xác năng suất, tiêu thụ hydrogen và tính "
               "chất sản phẩm. Công nghệ điều khiển tiên tiến DMCplus của Aspen Technology và "
               "công nghệ tối ưu hóa theo thời gian thực Aspen Plus Optimizer rất phù hợp cho các "
               "ứng dụng lò hydrocracking/lò hydrotreating. Aspen Hydrocracker và Aspen "
               "Hydrotreater mô hình hóa chặt chẽ động học lò phản ứng cho HDN, HDS, bão hòa và "
               "cracking với nhiều nguyên liệu và điều kiện vận hành rất khác nhau."))
    b.append(p("Chiến lược. Một bộ điều khiển DMCplus duy nhất được cấu hình cho các hệ thống "
               "phản ứng, hydrogen tuần hoàn và phân đoạn của một thiết bị hydrocracking hoặc "
               "hydrotreating. Trong một số trường hợp, nhà máy hydrogen cũng được đưa vào. "
               "DMCplus thực hiện tính toán tối ưu hóa đầy đủ có ràng buộc tại mỗi lần chạy điều "
               "khiển. Lợi nhuận thiết bị được tối đa hóa bằng cách vận hành đồng thời tại các "
               "ràng buộc tối ưu về hydrogen, độ chuyển hóa, lò phản ứng và tháp phân đoạn. Bộ "
               "điều khiển điều chỉnh liệu tươi của thiết bị, lưu lượng và nhiệt độ hydrogen đầu "
               "vào lò phản ứng, liệu dầu tuần hoàn vào giai đoạn hai, nhiệt độ đầu vào giường lò "
               "phản ứng cùng lưu lượng hydrogen bổ sung và xả. Các biến được điều khiển chính là "
               "độ chuyển hóa tổng hoặc cho mỗi lượt, độ sạch hydrogen tuần hoàn, mức độ nghiêm "
               "ngặt của lò hydrotreating, biên dạng nhiệt độ lò phản ứng và chất lượng sản phẩm "
               "tháp phân đoạn. Mô hình chặt chẽ cho thiết bị hydrocracking hoặc hydrotreating "
               "chạy phối hợp với bộ điều khiển DMCplus. Bộ tối ưu hóa chạy hai giai đoạn. Trước "
               "tiên, nó thu thập dữ liệu từ DCS của nhà máy và điều chỉnh thông số mô hình cho "
               "phù hợp với vận hành hiện tại. Dữ liệu được xác thực và đối chiếu. Sau đó mô hình "
               "điều chỉnh các biến chính của nhà máy, trong các ràng buộc vận hành, để tối đa hóa "
               "hàm lợi nhuận kinh tế. Kết quả được truyền tới bộ điều khiển như điểm đặt mới cho "
               "các biến được điều khiển của DMCplus. Một lưu trình Aspen Hydrocracker mô phỏng "
               "tất cả các phân đoạn của thiết bị hydrocracking. Nó có thể gồm các mô hình phân "
               "đoạn đơn giản hoặc hoàn toàn chặt chẽ. Aspen Hydrocracker tối ưu hóa các đánh đổi "
               "giữa lưu lượng liệu, độ chuyển hóa, tuổi thọ chu kỳ xúc tác, mức độ nghiêm ngặt của "
               "nguyên liệu, điều kiện vận hành và chi phí. Với các thiết bị hydrocracking tuần "
               "hoàn, Aspen Hydrocracker tối ưu hóa đánh đổi giữa lưu lượng liệu tươi và độ "
               "chuyển hóa cho mỗi lượt trong thiết bị một giai đoạn, hoặc giữa độ chuyển hóa "
               "giai đoạn một và giai đoạn hai trong thiết bị hai giai đoạn."))
    b.append(p("Kinh tế. Lợi ích $0.30/bbl đã đạt được từ điều khiển tiên tiến và tối ưu hóa trực "
               "tuyến. Lợi ích bổ sung đạt được trong các ứng dụng ngoại tuyến Aspen Hydrocracker "
               "hoặc Aspen Hydrotreater nhờ lựa chọn tốt hơn điều kiện vận hành và nguyên liệu "
               "cùng hiểu biết sâu hơn về sự suy giảm xúc tác."))
    b.append(p("Các lắp đặt thương mại. AspenTech đã đưa vào vận hành 30 ứng dụng điều khiển tiên "
               "tiến cho lò hydrocracking và 13 cho lò hydrotreating, và đã áp dụng tối ưu hóa "
               "theo thời gian thực cho 3 lò hydrocracking. Các ứng dụng bổ sung đang triển khai. "
               "Có ba lắp đặt thương mại của Aspen Hydrocracker."))
    b.append(p("Đơn vị cấp phép. Aspen Technology, Inc."))

    # -------------------------------------------- Hydrocracker/hydrotreater (PDF pp. 87-88)
    b.append(p("<b>Lò hydrocracking/lò hydrotreating</b>"))
    b.append(p("Các ứng dụng. Các hệ thống chuyên gia dựa trên tri thức về vận hành tối ưu của lò "
               "phản ứng hydrocracking/hydrotreating chặt chẽ đã được phát triển và triển khai "
               "cho các thành phần dầu thô đầy đủ phạm vi ở châu Âu, Hoa Kỳ, Ả Rập và châu Á trong "
               "điều khiển dự báo dựa trên mô hình hydrocracking của nhà máy lọc dầu tích hợp, "
               "tối ưu hóa, tái cấu trúc chiến lược của tập đoàn, tìm nguồn cung cạnh tranh, tái "
               "kỹ thuật và hậu cần chuỗi cung ứng, giảm chi phí TQM. Hệ thống này sẽ cung cấp mô "
               "phỏng chủ động về tác động của chính sách tiền tệ của các ngân hàng trung ương "
               "toàn cầu lên giá dầu thô, dầu cặn và dầu khí toàn cầu; chiến lược chuỗi cung ứng "
               "mua sắm và tồn kho; giá cạnh tranh của sản phẩm lọc dầu và olefin cùng năng suất "
               "lò phản ứng hydrocracking; cải thiện theo dõi hoạt tính xúc tác tái sinh; tối ưu "
               "hóa năng suất lò phản ứng dự báo; giải nút thắt cho các thành phần liệu đầy đủ "
               "phạm vi, thay đổi tải và mức độ nghiêm ngặt; và mô phỏng đào tại chỗ cho quản lý "
               "cấp tập đoàn, nhân viên kỹ thuật và vận hành."))
    b.append(p("Chiến lược. Phát triển cơ sở tri thức thông tin. Hệ thống này được phát triển từ "
               "dữ liệu nhật ký Wall Street Journals hằng ngày của Hoa Kỳ, châu Á và châu Âu trong "
               "20 năm qua, dữ liệu IMF và NPRA, dữ liệu Internet hằng ngày về giá dầu thô, dầu "
               "khí, olefin và sản phẩm lọc dầu toàn cầu, lịch sử vận hành toàn bộ chuỗi cung ứng "
               "của tập đoàn/nhà máy (liệu và tải đầy đủ phạm vi, mức độ nghiêm ngặt vận hành); "
               "tìm kiếm rộng rãi tài liệu và bằng sáng chế về cơ chế xúc tác và động học lò phản "
               "ứng hydrocracking cùng thiết kế, chuyên môn vận hành của người vận hành và nhân "
               "viên kỹ thuật, và tâm lý thị trường làm cơ sở tri thức."))
    b.append(p("Phát triển các mô hình OSA. Áp dụng lý thuyết kinh tế và động học mới nhất, trí "
               "tuệ nhân tạo, logic mờ, mạng nơ-ron và hệ thống chuyên gia dựa trên lý thuyết hỗn "
               "loạn, các hệ thống này mô phỏng và dự báo một tháng trước các xu hướng thị trường "
               "mới nổi của tác động chính sách tiền tệ của ngân hàng trung ương toàn cầu lên "
               "kinh tế hằng ngày, thị trường tài chính, dầu, sản phẩm lọc dầu, giá olefin, thành "
               "phần dầu thô đầy đủ phạm vi và dầu nặng; và tác động của thay đổi tải và mức độ "
               "nghiêm ngặt lên năng suất lò phản ứng với thiết kế của các đơn vị cấp phép khác "
               "nhau, sai số trung bình dưới 1,5%. Các tính năng gồm: • OSA rủi ro đầu tư chiến "
               "lược chủ động: Dự báo một tháng trước xu hướng mới nổi của tín dụng, lãi suất, tỷ "
               "giá, biên lợi nhuận, cổ phiếu và mô phỏng cùng điều khiển rủi ro phái sinh tài "
               "chính • OSA hậu cần chuỗi cung ứng chiến lược chủ động: Dự báo xu hướng thị "
               "trường mới nổi của dầu thô, khí, nhiên liệu và giá nguyên liệu toàn cầu, chiến "
               "lược mua sắm và tồn kho • OSA CRM tiếp thị/bán hàng chiến lược: Dự báo xu hướng "
               "thị trường mới nổi của giá cạnh tranh sản phẩm lọc dầu và olefin toàn cầu, dự "
               "báo, chiến lược tiếp thị và bán hàng • OSA quyết định chủ động về nguồn nhân lực "
               "cho quản lý tài chính, tiếp thị, mua sắm và quản lý quy trình: phân tích quyết "
               "định và đào tại chỗ • Tối ưu hóa vận hành quy trình: Điều khiển dự báo cho mức độ "
               "nghiêm ngặt đầy đủ phạm vi, dầu khí, dầu nặng, cải thiện năng suất lò phản ứng "
               "hydrocracking và hydrotreating HDS • Mua sắm-tồn kho tích hợp chiến lược chủ "
               "động: Tận dụng xu hướng thị trường mới nổi của sản xuất-tiếp thị và bán hàng để "
               "giảm chi phí thương mại điện tử chuỗi cung ứng."))
    b.append(p("Triển khai quản lý vận hành. Tiến sĩ Huang sẽ tiến hành rà soát tái cấu trúc vận "
               "hành hệ thống HDS và đặt mục tiêu, và triển khai chương trình nhóm OSA giảm chi "
               "phí thương mại điện tử chuỗi cung ứng."))
    b.append(p("Kinh tế. Tiết kiệm tới $100 triệu không giảm nhân sự hoặc đầu tư phần cứng trong "
               "chương trình OSA một năm."))
    b.append(p("Các lắp đặt thương mại. Đã áp dụng tại một số nhà máy lọc dầu toàn cầu và cung "
               "cấp 50 hội thảo giảm chi phí TQM cho quản lý nhà máy lọc dầu."))
    b.append(p("Tài liệu tham khảo. Tất cả của Tiến sĩ Warren Huang, OSA: “Improve Process by "
               "OSA,” “Improve Naphtha Crackers Operations,” và chuỗi 12 bài trong Hydrocarbon "
               "Processing, Oil &amp; Gas Journal, 1979–1983; “Goal, Mission Performance Oriented "
               "Design/Operations Simulations Analysis Predictive Control Maximized Refinery-Olefin "
               "Productivity,” AIChE 1983 Diamond Jubilee; các cuộc họp thường niên AIChE 1990, "
               "1999 tại Dallas; Đại hội Thế giới II, III, IV, Canada, Tokyo, Đức, 1983, 1986, "
               "1991; “OSA Supported Refinery-Olefin CIM Maximize Productivity, Flexibility,” "
               "Singapore, Beijing, Antwerp, Shanghai, Dallas,1989, 1992, 1995, 1997, 1999; "
               "“Monetary Policy Impact on Global Financial Crisis, Commodities, Financial "
               "Derivative, Stock Prices,” Washington, D.C., Louisiana, Rome, Barcelona, Taipei, "
               "Bangkok, 1999–2001; hội thảo chiến lược chuỗi cung ứng tối đa hóa lợi nhuận dầu và "
               "hóa chất, Singapore, 26–27 tháng 4 năm 2001, và nhiều bài khác đến 2005."))
    b.append(p("Đơn vị cấp phép. OSA Int’l Operations Analysis."))

    # -------------------------------------------- Hydrogen production (PDF p. 89)
    b.append(p("<b>Sản xuất hydrogen</b>"))
    b.append(p("Ứng dụng. Mục tiêu chính của một cơ sở sản xuất hydrogen là cân bằng sản xuất "
               "hydrogen với nhu cầu dùng hỗn hợp liệu tối ưu, đồng thời giữ lò cải tạo trong "
               "điều kiện vận hành an toàn. Mục tiêu thứ hai là giảm thiểu tiêu thụ năng lượng. "
               "Honeywell’s Profit Controller, dựa trên Robust Multivariable Predictive Control "
               "Technology (RMPCT), được dùng trong các ứng dụng này để điều khiển trực tuyến và "
               "tối ưu hóa kinh tế. Thuật toán tiên tiến này giảm thiểu yêu cầu chỉnh định và duy "
               "trì điều khiển tốt trong điều kiện thay đổi và sai số mô hình. Nhận dạng mô hình "
               "có sẵn trực tuyến dùng Profit Stepper và ngoại tuyến dùng Profit Design Studio. "
               "Các điều khiển lò cải tạo này có thể được tích hợp động với hệ thống lọc/tinh chế "
               "và với các Profit Controller của thiết bị tiêu thụ và sản xuất hydrogen của nhà "
               "máy lọc dầu bằng cách dùng Profit Optimizer cấp cao, cũng dùng thuật toán Profit "
               "Controller."))
    b.append(p("Chiến lược. Bộ tối ưu hóa tích hợp của Profit Controller được cấu hình để giảm "
               "thiểu chi phí liệu và tối đa hóa sản phẩm hydrogen. Lưu lượng liệu, lưu lượng hơi "
               "và nhiệt độ đầu ra buồng được điều chỉnh để duy trì sản xuất hydrogen, tỷ lệ "
               "hơi/hydrocarbon và thông lượng, đồng thời duy trì điều kiện vận hành an toàn. "
               "Nhiệt độ đầu ra cuộn ống (COT), điều khiển cháy và gió lùa cùng đưa trước thay đổi "
               "thành phần liệu được đưa vào bộ điều khiển. Người tiêu thụ hydrogen được giám "
               "sát như nhiễu loạn đòi hỏi nhiều hoặc ít hydrogen hơn. Lưu lượng hơi tối ưu tới "
               "cuộn cải tạo phụ thuộc vào thành phần liệu và điều kiện vận hành lò. Mô-đun điều "
               "khiển tỷ lệ hơi tính toán nhu cầu hơi theo hệ số stoichiometric rồi nhân với tỷ lệ "
               "tối ưu đã xác định ngoại tuyến."))
    b.append(p("Kinh tế. Tối ưu hóa liệu và điều khiển tỷ lệ hơi có tác động lớn đến chi phí sản "
               "xuất hydrogen, đặc biệt khi có khác biệt lớn về giá và chất liệu và khi nguồn "
               "cung liệu thay đổi theo thời gian. Ước tính sơ bộ, gói giải pháp đạt tăng 5–10% "
               "liệu rẻ nhất và giảm tương ứng liệu đắt nhất. Bộ điều khiển tỷ lệ hơi và cháy lò "
               "kết hợp giảm tiêu thụ năng lượng lò 5–10%. Vận hành êm ái tăng tuổi thọ thiết bị "
               "và an toàn lò. Các giai đoạn sản xuất hydrogen vượt mức kéo dài gần như được loại "
               "bỏ."))
    b.append(p("Các lắp đặt thương mại. Các điều khiển này đã được triển khai trên bảy thiết bị."))
    b.append(p("Đơn vị cấp phép. Honeywell Industry Solutions."))

    # -------------------------------------------- Hydrotreater (PDF p. 90)
    b.append(p("<b>Lò hydrotreating</b>"))
    b.append(p("Ứng dụng. Vận hành lò hydrotreating naphtha có thể được cải thiện nhờ dùng điều "
               "khiển dự báo đa biến của Emerson, một trong các công nghệ điều khiển tiên tiến và "
               "mô hình hóa cung cấp năng lượng cho kiến trúc nhà máy số PlantWeb để mang lại cải "
               "thiện thông lượng và chi phí. Các ứng dụng đặc biệt có giá trị khi năng lực "
               "hydrotreating hoặc tính sẵn có của hydrogen là ràng buộc tiềm ẩn của nhà máy lọc "
               "dầu. Khi thế giới hướng tới quy cách lưu huỳnh thấp hơn, yêu cầu quản lý tối ưu "
               "vận hành lò hydrotreating ngày càng quan trọng."))
    b.append(p("Chiến lược. Điều khiển dự báo đa biến được dùng để ổn định quy trình và điều "
               "khiển êm ái, an toàn qua các nhiễu loạn quy trình điển hình như thay đổi lưu lượng "
               "liệu, thành phần khí nhiên liệu và nồng độ khí tuần hoàn. MPC gồm các mô-đun điều "
               "khiển tỷ lệ hydrogen/hydrocarbon, điều khiển nhiệt độ đầu vào lò phản ứng và điều "
               "khiển độ sạch H2 tuần hoàn, thao tác lưu lượng H2, lưu lượng khí nhiên liệu và các "
               "cửa xả H2. Điều khiển O2 ống khói và cân bằng lượt chạy có thể cải thiện hiệu suất "
               "và ổn định vận hành lò. Cân bằng lượt chạy điều chỉnh lưu lượng từng lượt để khớp "
               "nhiệt độ đầu ra và ngăn điểm nóng ở lò nhiều lượt. Bộ điều khiển dự báo đa biến "
               "được triển khai để đẩy nhiều ràng buộc vận hành, đáp ứng quy cách sản phẩm và đặt "
               "thông lượng thiết bị khi mong muốn tải tối đa."))
    b.append(p("Lợi ích. Lợi ích từ công nghệ này chủ yếu đến từ năng lực sản xuất cao hơn và "
               "tiêu thụ hydrogen thấp hơn mỗi thùng liệu. Thường kỳ vọng cải thiện trong khoảng "
               "2–5%. Hiệu suất lò thường có thể cải thiện nhờ điều khiển O2 ống khói tốt hơn, "
               "tùy vào trạng thái ban đầu so với giới hạn vận hành an toàn."))
    b.append(p("Các lắp đặt thương mại. Công nghệ đã được triển khai trên hơn hai thiết bị thương "
               "mại."))
    b.append(p("Đơn vị cấp phép. Emerson Process Management."))

    # -------------------------------------------- Hydrotreating (PDF p. 91)
    b.append(p("<b>Quá trình hydrotreating</b>"))
    b.append(p("Ứng dụng. Hydrotreating là quá trình trong đó sản phẩm hydrocarbon được xử lý với "
               "lượng hydrogen dư, chuyển lưu huỳnh và nitơ có trong thành phần thành hydrogen "
               "sulfide và ammonia để loại bỏ. Lò hydrotreating có thể dùng để chuẩn bị nguyên "
               "liệu (ví dụ cho lò hydrocracking) hoặc nâng cấp chất lượng sản phẩm hoàn thiện "
               "(như diesel)."))
    b.append(p("Chiến lược. Chiến lược điều khiển tiên tiến phù hợp cho lò hydrotreating phụ thuộc "
               "một phần vào mức độ nghiêm ngặt của vận hành. Các vận hành hydrotreating nghiêm "
               "ngặt hơn tiêu thụ nhiều hydrogen và tỏa nhiều nhiệt hơn. Chúng là ứng viên tốt cho "
               "điều khiển đa biến như thường dùng trên các thiết bị hydrocracking. Các thiết bị "
               "hydrotreating ít nghiêm ngặt hơn có thể không biện minh cho độ phức tạp tăng thêm "
               "của điều khiển đa biến, và điều khiển của chúng thường được triển khai bằng các "
               "kỹ thuật điều khiển tiên tiến DCS như điều khiển ràng buộc và điều khiển ghi đè. "
               "Các chiến lược điều khiển tiên tiến gồm: • Điều khiển tỷ lệ lưu lượng liệu "
               "hydrogen/dầu (có phân tích Hydrogen tuần hoàn) • Điều khiển độ nghiêm ngặt lò phản "
               "ứng (tính trực tuyến từ các phép đo quy trình) • Điều khiển nhiệt độ đầu ra giường "
               "lò phản ứng • Điều khiển biên dạng nhiệt độ đầu vào giường lò phản ứng • Điều "
               "khiển ràng buộc lò phản ứng • Điều khiển tối đa hóa liệu cấp."))
    b.append(p("Kinh tế. Điều khiển tiên tiến quá trình hydrotreating mang lại các lợi ích sau. • "
               "Kiểm soát tốt hơn độ nghiêm ngặt phản ứng (loại bỏ mức S và N mong muốn) • Duy trì "
               "biên dạng nhiệt độ giường phản ứng mong muốn • Tuổi thọ xúc tác dài hơn (không có "
               "dao động nhiệt độ) • Thực thi các ràng buộc vận hành vật lý • Tăng thông lượng (nếu "
               "mong muốn)."))
    b.append(p("Các lắp đặt thương mại. Công nghệ điều khiển thiết bị hydrotreating này đã được "
               "lắp đặt tại hai nhà máy lọc dầu."))
    b.append(p("Đơn vị cấp phép. Yokogawa Corporation of America, Systems Division."))

    b.append(fig(2, F.fig_f102()))

    # -------------------------------------------- Hydrotreating (catalyst monitoring), PDF pp. 92-93
    b.append(p("<b>Hydrotreating (giám sát xúc tác)</b>"))
    b.append(p("Ứng dụng. Các thông số vận hành chính từ các thiết bị hydrotreating tại chỗ được "
               "thu thập và tập trung để chia sẻ an toàn với nhà cung cấp xúc tác được chọn và/hoặc "
               "các chuyên gia xúc tác bên ngoài khác. Các phép tính hiệu năng xúc tác tiên tiến "
               "được tích hợp với dữ liệu thu thập để định lượng hiệu năng năng suất và cho phép "
               "nhà cung cấp xúc tác cung cấp từ xa các phân tích chủ động và hỗ trợ khắc phục sự "
               "cố khi cần. Ứng dụng tăng đóng góp lợi nhuận của hydrotreating bằng cách tối ưu "
               "hóa việc sử dụng và hiệu quả xúc tác."))
    b.append(p("Chiến lược. Không cần phần mềm mới tại chỗ: Ứng dụng Giám sát Xúc tác "
               "Hydrotreating được triển khai như một giải pháp lưu trữ từ xa. Nó kết hợp thu "
               "thập dữ liệu quy trình thời gian thực với lưu trữ an toàn và tích hợp các phép "
               "tính hiệu năng độc quyền. Ứng dụng không yêu cầu lắp đặt phần mềm mới hay hỗ trợ "
               "địa phương tại chỗ và được cung cấp như một dịch vụ được hỗ trợ đầy đủ từ "
               "Industrial Evolution và nhà cung cấp xúc tác."))
    b.append(p("Truy cập an toàn AnyWhere/AnyTime: Các chuyên gia xúc tác có thể xem an toàn vận "
               "hành hydrotreating quá khứ và hiện tại theo thời gian thực từ bất kỳ PC kết nối "
               "Internet nào qua bảng dữ liệu và màn hình đồ họa dùng trình duyệt Web chuẩn. Nếu "
               "nhà máy lọc dầu cho phép, dữ liệu cũng có thể được chuyển sang môi trường khác (ví "
               "dụ bảng tính, cơ sở dữ liệu SQL, Hệ thống PI, v.v.) để phân tích thêm. Mọi truy "
               "cập của người dùng chỉ tới các trang Web; không cấp quyền truy cập vào bất kỳ hệ "
               "thống nào của địa điểm."))
    b.append(p("Hợp tác thời gian thực được kích hoạt: Lưu trữ từ xa tạo điều kiện hợp tác thời "
               "gian thực giữa nhân viên nhà máy và chuyên gia xúc tác ngoài địa điểm. Cả hai bên "
               "có thể đồng thời xem dữ liệu quy trình và kết quả tính toán hiệu năng để cùng "
               "khắc phục sự cố và tối ưu hóa vận hành hydrotreating. Nhân viên địa điểm không "
               "còn phải thu thập dữ liệu thủ công sau sự kiện, và chuyên gia xúc tác không còn "
               "phải xử lý dữ liệu thiếu hoặc không đầy đủ."))
    b.append(p("Cảnh báo điện tử có thể cấu hình theo người dùng: Ứng dụng Giám sát Xúc tác "
               "Hydrotreating đi kèm khả năng tự động cảnh báo nhà máy lọc dầu và/hoặc chuyên gia "
               "xúc tác từ xa về thay đổi hiệu năng hydrotreating so với mục tiêu hoặc giới hạn "
               "quy định. Người dùng có thể cá nhân hóa cảnh báo của mình, nhận qua e-mail, điện "
               "thoại di động, máy nhắn tin, v.v."))
    b.append(p("Dịch vụ giám sát xúc tác: Ứng dụng Giám sát Xúc tác Hydrotreating thường được "
               "cung cấp như dịch vụ hằng tháng phối hợp với nhà cung cấp xúc tác của bạn hoặc "
               "chuyên gia bên thứ ba đáng tin cậy. Dịch vụ này đã sẵn có phối hợp với hầu hết các "
               "nhà cung cấp xúc tác hydrotreating lớn."))
    b.append(p("Kinh tế. Ứng dụng Giám sát Xúc tác Hydrotreating mang lại các lợi ích sau: • Tăng "
               "năng suất hydrotreating • Lượng xúc tác bổ sung tối ưu • Giảm chi phí xúc tác • "
               "Khắc phục sự cố đáp ứng nhanh hơn • Hỗ trợ kỹ thuật nâng cao."))
    b.append(p("Các lắp đặt thương mại. Hydrotreating Catalyst Monitor đã có sẵn trên thị trường "
               "và được lắp đặt để hợp tác với hầu hết các nhà cung cấp xúc tác hàng đầu từ năm "
               "2002. Các dịch vụ kết nối an toàn, thu thập dữ liệu và lưu trữ nền tảng đã được "
               "cung cấp cho hơn 1.000 địa điểm và thiết bị trên toàn thế giới.."))
    b.append(p("Đơn vị cấp phép. Industrial Evolution, Inc."))

    b.append(fig(3, F.fig_f103()))
    return "".join(b)


def body_en():
    b = []

    # -------------------------------------------- Heavy hydrocarbon stream identification (PDF p. 84)
    b.append(p("<b>Heavy hydrocarbon stream identification</b>"))
    b.append(p("Application. Use of near infrared spectroscopy (NIR) atline or offline to provide "
               "quality information for monitoring and advanced control of process units. This "
               "application combines the mathematical modeling technique of Topnir and a patented "
               "high-temperature cell (up to 200°C)."))
    b.append(p("Strategy. • Atline analysis of FCC feed qualities: specific gravity, % sulfur, "
               "viscosity, CCR, refractive index, aniline point, KUOP, total nitrogen content, "
               "metals content (Ni, V), crackability and cokability index • Atline analysis of "
               "visbreaker/thermal cracking unit residue: stability, MCRT/Conradson Carbon, "
               "viscosity, density, asphaltenes, estimated sulfur • Atline analysis of long and "
               "short residues: MCRT/Conradson carbon, viscosity, asphaltenes, wax, sulfur • "
               "Atline or online analysis of bitumens/asphalt: penetration, softening point, "
               "density and viscosity • Online analysis of lube oils: polycyclic aromatics, "
               "sulfur, CCR, pour point, viscosity, viscosity index, wax/oil content."))
    b.append(p("Economics. • Improved onstream factor of real-time optimization for residue "
               "processing units, e.g., FCC • Improved bitumen quality control (vacuum unit, "
               "blowing unit, blender) • Improved on-stream factor of APC strategies on residue "
               "processing units."))
    b.append(p("Commercial installations. Several refineries in Western Europe and East Asia."))
    b.append(p("Licensors: • High temperature cell: Shell Global Solutions (Residir technology) "
               "• TOPNIR: Topnir Systems"))

    b.append(fig(1, F.fig_f101()))

    # -------------------------------------------- Hydrocracker (PDF p. 85)
    b.append(p("<b>Hydrocracker</b>"))
    b.append(p("Application. The primary objective of hydrocracker reactor control is to provide "
               "safe, stable operation within unit constraints. Secondary objectives include "
               "conversion/inventory control, bed profile control and feed maximization. "
               "Honeywell’s Profit Controller, based on Robust Multivariable Predictive Control "
               "Technology (RMPCT), is used in these applications for online control and economic "
               "optimization. This advanced algorithm minimizes tuning requirements and maintains "
               "good control under changing conditions and model error. Model identification is "
               "available online using Proft Stepper and offline using Profit Design Studio. "
               "These reactor controls can be dynamically integrated with other hydrocracker "
               "section controls, including parallel reactor trains and the product fractionator, "
               "by using an upper-level Profit Optimizer, which also uses Profit Controller "
               "algorithms."))
    b.append(p("Strategy. The Profit Controller built-in optimizer is configured for reactor "
               "product value optimization and/or feed maximization. Furnace fuel gas, hydrogen "
               "quench flows and feed flow are adjusted to maintain conversion and throughput, "
               "while maintaining safe operating conditions. Disturbance rejection is applied for "
               "bed temperature control stability to account for the exothermic and highly "
               "interactive nature of hydrocracker operation."))
    b.append(p("Controlled variables may include: • Weighted average bed temperature (WABT) • "
               "Reactor profiles (or bed temperatures) • Reactor conversion."))
    b.append(p("Constraints considered include: • Reactor bed temperatures • Reactor delta "
               "temperatures • Hydrogen quench valves • Hydrogen make-up • Hydrogen/hydrocarbon "
               "ratios • Effluent cooler velocities • Calculated coking rate."))
    b.append(p("Product yield and coking rate calculations using operating condition inputs can "
               "be based upon rigorous kinetic models, which may also be used to determine "
               "improve control and optimization. The addition of fundamental kinetic reaction "
               "equations may be applied to enhance control and optimization benefits using "
               "Profit Bridge for online model updating. Honeywell’s UniSim process models or "
               "other third-party models can be integrated seamlessly to achieve sustainable "
               "nonlinear optimization benefits. In addition, the ProfitMax Real-Time "
               "Optimization system can provide stady-state optimization targets to Profit "
               "Controller and Profit Optimizer. By updating models, optimum feed rates can be "
               "calculated based on catalyst deactivation and desired run lengths. In addition, "
               "effects of conversion and bed temperature profiles on product yields and "
               "catalyst life can be updated to maximize product yields and run length."))
    b.append(p("Economics. Typical benefits range from 8¢/bbl to 28¢/bbl of fresh feed. These "
               "benefits include improvements in product separation due to stable reactor "
               "operation. Additional benefits include extended run length and safer operation."))
    b.append(p("Commercial installations. Controls have been implemented on 20 hydrocracker "
               "units. Rigorous online model optimization has been applied to five units."))
    b.append(p("Licensor. Honeywell Industry Solutions."))

    # -------------------------------------------- Hydrocracker/hydrotreater (PDF p. 86)
    b.append(p("<b>Hydrocracker/hydrotreater</b>"))
    b.append(p("Application. Advanced process control and real-time optimization can be applied "
               "to hydrocracking and hydrotreating operations for significant improvement of unit "
               "performance. The rigorous models developed for optimization can be used for "
               "kinetic modeling and accurate prediction of yields, hydrogen consumption and "
               "product properties. Aspen Technology’s DMCplus advanced control technology and "
               "Aspen Plus Optimizer real-time optimization technology are ideally suited for "
               "hydrocracker/hydrotreater applications. Aspen Hydrocracker and Aspen Hydrotreater "
               "rigorously model reactor kinetics for HDN, HDS, saturation and cracking for widely "
               "different feedstocks and operating conditions."))
    b.append(p("Strategy. A single DMCplus controller is configured for the reaction, recycle "
               "hydrogen and fractionator systems of a hydrocracking or hydrotreating unit. In "
               "some cases, the hydrogen plant is included. DMCplus performs a thorough "
               "constrained optimization calculation at each controller execution. Unit "
               "profitability is maximized by operating simultaneously at the optimal hydrogen, "
               "conversion, reactor and fractionator constraints. The controller adjusts unit "
               "fresh feed, reactor inlet hydrogen flow and temperature, recycle oil feed to the "
               "second stage, reactor bed inlet temperatures and hydrogen makeup and purge flows. "
               "The primary controlled variables are the overall or per pass conversion, recycle "
               "hydrogen purity, hydrotreater severity, reactor temperature profiles and "
               "fractionator product qualities. The rigorous model for the hydrocracking or "
               "hydrotreating unit executes in coordination with the DMCplus controller. The "
               "optimizer executes in two phases. First, it captures data from the plant DCS and "
               "adjusts model parameters to conform to current plant operation. The data are "
               "validated and reconciled. The model then adjusts key plant variables, within plant "
               "operating constraints, to maximize an economic profit function. The results are "
               "transmitted to the controller as new targets for the controlled variables of the "
               "DMCplus controller. An Aspen Hydrocracker flowsheet simulates all hydrocracking "
               "unit sections. It can include simplified or fully rigorous fractionation models. "
               "Aspen Hydrocracker optimizes tradeoffs between feed rate, conversion, catalyst "
               "cycle life, feedstock severity, operating conditions and costs. For recycle "
               "hydrocracking units, Aspen Hydrocracker optimizes tradeoffs between fresh feed "
               "rates and conversion-per-pass in single-stage units, or between 1st stage and 2nd "
               "stage conversion in two-stage units."))
    b.append(p("Economics. Benefits of $0.30/bbl have been achieved from advanced control and "
               "online optimization. Additional benefits are achieved in offline Aspen Hydrocracker "
               "or Aspen Hydrotreater applications through improved selection of operating "
               "conditions and feedstocks and a better understanding of catalyst deactivation."))
    b.append(p("Commercial installations. AspenTech has commissioned 30 hydrocracker and 13 "
               "hydrotreater advanced control applications, and has applied real-time optimization "
               "to 3 hydrocrackers. Additional applications are underway. There are three "
               "commercial installations of Aspen Hydrocracker."))
    b.append(p("Licensor. Aspen Technology, Inc."))

    # -------------------------------------------- Hydrocracker/hydrotreater (PDF pp. 87-88)
    b.append(p("<b>Hydrocracker/hydrotreater</b>"))
    b.append(p("Applications. Rigorous hydrocracking/hydrotreating reactor optimal operations "
               "knowledge model-based expert systems have been developed and implemented for "
               "full-range European, US, Arabian and Asian crude oil compositions in integrated "
               "refinery hydrocracking model-based predictive control, optimization, strategic "
               "corporate restructuring, competitive sourcing, reengineering and supply chain "
               "logistics TQM cost reductions. This system will provide proactive simulation of "
               "global central banks’ monetary policy impact on global crude oils, residue oil "
               "and gas oil prices; procurement and inventory supply chain strategy; refining and "
               "olefins products competitive pricing and hydrocracking reactor yields; regenerator "
               "catalyst activity tracking improvement; predictive reactor yields optimization; "
               "debottlenecking for full-range feedstock compositions, operating load and severity "
               "changes; and corporate manager, technical and operating staff on-the-job training "
               "simulators."))
    b.append(p("Strategy. Information knowledge base development. This system has been developed "
               "out of the past 20 years’ daily US, Asian and European Wall Street Journals, IMF "
               "and NPRA data, daily Internet data on global crude oils, gas oils, olefin and "
               "refining products price data, corporate/plant entire supply chain operating "
               "history (full-range feeds and loads, operating severity); extensive literature and "
               "patent search for hydrocracking reactor catalytic and kinetics mechanism and "
               "design, operators and technical staff’s operating expertise, and market forces "
               "psychology as the knowledge base."))
    b.append(p("OSA models development. Applying the latest economic, kinetics theory, artificial "
               "intelligence, fuzzy logic, neural net and chaos theory-based expert systems, these "
               "systems simulate and forecast a month ahead of emerging market trends of global "
               "central banks’ monetary policy impact on daily global economy, financial markets, "
               "oils, refining products, olefin prices, full-range crude oil and heavy oil "
               "compositions; and operating load and severity change impact on reactor yields for "
               "various licensors’ designs with average error below 1.5%. Features include: • "
               "Proactive strategic investment risk OSA: Predict a month ahead of the emerging "
               "trend of global credit, interest rates, currency exchange rates, profit margin, "
               "stocks, and financial derivatives risks simulation and control • Proactive "
               "strategic supply chain logistics OSA: Predict emerging market trend of global "
               "crude oil, gas, fuel oils and feedstock price forecasts, procurement and inventory "
               "strategy • Strategic marketing/sales CRM OSA: Predict emerging market trend of "
               "global refining products and olefin competitive pricing, forecasts, marketing and "
               "sales strategy • Human resources proactive decisions OSA for corporate finance, "
               "marketing, procurement and process managers proactive decisions analysis on-the-job "
               "training • Process operations optimization: Predictive control for full-range "
               "severity, gas oil, heavy oils, hydrocracking and hydrotreating HDS reactor yield "
               "improvement • Proactive strategic integrated procurement-inventory: Capitalize on "
               "the emerging market trend of production-marketing and sales supply chain "
               "e-commerce cost reduction system."))
    b.append(p("Operations management implementation. Dr. Huang will conduct HDS system "
               "restructuring operations review and goal setting, and implement a supply chain "
               "e-business cost reduction OSA teams program."))
    b.append(p("Economics. Up to $100 million saving without staff reduction or hardware "
               "investment in one-year OSA program."))
    b.append(p("Commercial installations. Several global refinery applied and 50 TQM cost "
               "reduction workshops offered to refinery managers."))
    b.append(p("References. All by Dr. Warren Huang, OSA: “Improve Process by OSA,” “Improve "
               "Naphtha Crackers Operations,” and 12-paper series in Hydrocarbon Processing, Oil "
               "&amp; Gas Journal, 1979–1983; “Goal, Mission Performance Oriented "
               "Design/Operations Simulations Analysis Predictive Control Maximized Refinery-Olefin "
               "Productivity,” AIChE 1983 Diamond Jubilee; 1990, 1999 AIChE annual meeting Dallas; "
               "World Congress II, III, IV, Canada, Tokyo, Germany, 1983, 1986, 1991; “OSA "
               "Supported Refinery-Olefin CIM Maximize Productivity, Flexibility,” Singapore, "
               "Beijing, Antwerp, Shanghai, Dallas,1989, 1992, 1995, 1997, 1999; “Monetary Policy "
               "Impact on Global Financial Crisis, Commodities, Financial Derivative, Stock "
               "Prices,” Washington, D.C., Louisiana, Rome, Barcelona, Taipei, Bangkok, "
               "1999–2001; Supply chain strategy maximize oil, chemical profits "
               "conference/workshops, Singapore, April 26–27, 2001, and many others to 2005."))
    b.append(p("Licensor. OSA Int’l Operations Analysis."))

    # -------------------------------------------- Hydrogen production (PDF p. 89)
    b.append(p("<b>Hydrogen production</b>"))
    b.append(p("Application. The primary objective of a hydrogen production facility is to balance "
               "hydrogen production with demand using the optimum feed mixture, while maintaining "
               "the reformer in safe operating conditions. A secondary objective is to minimize "
               "energy consumption. Honeywell’s Profit Controller, based on Robust Multivariable "
               "Predictive Control Technology (RMPCT), is used in these applications for online "
               "control and economic optimization. This advanced algorithm minimizes tuning "
               "requirements and maintains good control under changing conditions and model error. "
               "Model identification is available online using Profit Stepper and offline using "
               "Profit Design Studio. These reformer controls can be dynamically integrated with "
               "the scrubber/purification system and with refinery hydrogen consuming and "
               "producing unit Profit Controllers by using an upper-level Profit Optimizer, which "
               "also uses Profit Controller algorithms."))
    b.append(p("Strategy. The Profit Controller built-in optimizer is configured for feed cost "
               "minimization and hydrogen product maximization. Feed flows, steam rates and cell "
               "outlet temperatures are adjusted to maintain hydrogen production, "
               "steam-to-hydrocarbon ratios and throughput, while maintaining safe operating "
               "conditions. Coil outlet temperature (COT), combustion and draft controls and feed "
               "composition change feedforward are incorporated into the controller. Hydrogen "
               "consumers are monitored as disturbances that require more or less hydrogen "
               "production. Optimum steam flow to the reforming coil depends on feed composition "
               "and furnace operating conditions. The steam ratio control module calculates the "
               "stoichiometric steam demand and multiplies by the optimum ratio that has been "
               "determined offline."))
    b.append(p("Economics. Feed optimization and steam ratio control have a major effect on "
               "hydrogen production costs, particularly when there are large differences in feed "
               "prices and qualities and when feed availabilities vary with time. As a rough "
               "estimate, the package would achieve an increase of 5–10% of the cheapest feed and "
               "a corresponding reduction in the most expensive feed. The steam ratio and furnace "
               "combustion controllers combine to reduce furnace energy consumption by 5–10%. The "
               "smooth operation increases equipment life and furnace safety. Long periods of "
               "hydrogen over-production are virtually eliminated."))
    b.append(p("Commercial installations. These controls have been implemented on seven units."))
    b.append(p("Licensor. Honeywell Industry Solutions."))

    # -------------------------------------------- Hydrotreater (PDF p. 90)
    b.append(p("<b>Hydrotreater</b>"))
    b.append(p("Application. Naphtha hydrotreater operation can be improved through the use of "
               "Emerson’s multivariable predictive control, one of the advanced control and "
               "modeling technologies that power PlantWeb digital plant architecture to deliver "
               "throughput and cost improvements. The applications are particularly valuable when "
               "hydrotreating capacity or hydrogen availability is a potential refinery "
               "constraint. As the world moves to even lower sulfur specs, requirements for "
               "optimally managing hydrotreater operation become increasingly important."))
    b.append(p("Strategy. Multivariable predictive control is used to stabilize the process and "
               "control smoothly and safely through typical process disturbances such as changes "
               "in feed rate, fuel gas composition and recycle gas concentration. MPC includes "
               "hydrogen-to-hydrocarbon ratio control, reactor inlet temperature control and "
               "recycle H2 purity control modules that manipulate H2 flow, fuel gas flow and H2 "
               "vents. Stack O2 control and pass balancing can improve efficiency and stabilize "
               "furnace operation. Pass balancing adjusts pass flows to match outlet temperatures "
               "and prevent hot-spots for multipass furnaces. A multivariable predictive "
               "controller is implemented to push multiple operating constraints, meet product "
               "specs and set unit throughput when maximum charge is desired."))
    b.append(p("Benefits. Benefits from applying this technology are primarily derived from "
               "higher production capacity and lower hydrogen consumption per barrel of feed. "
               "Typically, improvements in the 2–5% range can be expected. Furnace efficiency can "
               "usually be improved through better stack O2 control, depending on the starting "
               "condition relative to safe operating limits."))
    b.append(p("Commercial installations. The technology has been implemented on over two "
               "commercial units."))
    b.append(p("Licensor. Emerson Process Management."))

    # -------------------------------------------- Hydrotreating (PDF p. 91)
    b.append(p("<b>Hydrotreating</b>"))
    b.append(p("Application. Hydrotreating is a process wherein a hydrocarbon product is "
               "processed in the presence of excess quantities of hydrogen, converting embedded "
               "sulfur and nitrogen into hydrogen sulfide and ammonia for removal. The "
               "hydrotreater can be used for feedstock preparation (e.g., for a hydrocracker) or "
               "for upgrading the quality of finished products (such as diesel)."))
    b.append(p("Strategy. Appropriate hydrotreater advanced control strategies depend somewhat "
               "upon the severity of operation. More severe hydrotreating operations consume more "
               "hydrogen and release more heat. They are good candidates for multivariable "
               "controls such as those commonly employed on hydrocracking units. Less severe "
               "hydrotreating units may not justify the added complexity of multivariable control, "
               "and their controls are commonly implemented using DCS advanced regulatory "
               "techniques such as constraint and override control. Advanced control strategies "
               "include the following: • Hydrogen-to-oil feed rate ratio control (with recycle "
               "Hydrogen analysis) • Reactor severity control (calculated online from process "
               "measurements) • Reactor bed outlet temperature control • Reactor bed inlet "
               "temperature profile control • Reactor constraint controls • Feed maximization "
               "control."))
    b.append(p("Economics. Advanced control of the hydrotreating process provides the following "
               "benefits. • Improved reaction severity control (removal of desired levels of S "
               "and N) • Maintains desired reaction bed temperature profile • Longer catalyst life "
               "(no temperature excursions) • Enforcement of physical operating constraints • "
               "Increased throughput (if desired)."))
    b.append(p("Commercial installations. This hydrotreating unit control technology has been "
               "installed in two refineries."))
    b.append(p("Licensor. Yokogawa Corporation of America, Systems Division."))

    b.append(fig(2, F.fig_f102()))

    # -------------------------------------------- Hydrotreating (catalyst monitoring), pp. 92-93
    b.append(p("<b>Hydrotreating (catalyst monitoring)</b>"))
    b.append(p("Application. Key operating parameters from onsite hydrotreating units are "
               "collected and centralized for secure sharing with the selected catalyst vendor(s) "
               "or other external catalyst expert(s). Advanced catalyst performance calculations "
               "are integrated with the collected data to quantify yield performance and to "
               "enable the catalyst vendor to remotely provide proactive analyses and as-needed "
               "troubleshooting support. The application increases the hydrotreating profit "
               "contribution by optimizing catalyst use and efficiency."))
    b.append(p("Strategy. No new onsite software: The Hydrotreating Catalyst Monitoring "
               "application is implemented as a remotely hosted solution. It combines real-time "
               "process data collection with secure hosting and integration with proprietary "
               "performance calculations. The application requires no onsite installation of new "
               "software or local support and is provided as a fully supported service from "
               "Industrial Evolution and the catalyst vendor."))
    b.append(p("Secure AnyWhere/AnyTime access: Catalyst experts can securely view past and "
               "current hydrotreating operation in real time from any Internet-connected PC via "
               "data tables and graphical displays using a standard Web browser. If authorized by "
               "the refinery, the data can also be transferred into another environment (e.g., "
               "spreadsheet, SQL database, PI System, etc.) for further analysis. All user access "
               "is to the Web pages only; no user access is granted to any site systems."))
    b.append(p("Real-time collaboration enabled: Remote hosting facilitates real-time "
               "collaboration between plant staff and offsite catalyst experts. Both parties can "
               "view process data and performance calculation results simultaneously to "
               "troubleshoot and optimize hydrotreating operations together. After-the-fact manual "
               "data collection is no longer required of site personnel, and catalyst experts no "
               "longer have to deal with missing or incomplete data."))
    b.append(p("User-configurable electronic alerting: The Hydrotreating Catalyst Monitoring "
               "application comes with the ability to automatically alert refinery and/or remote "
               "catalyst experts of changes in hydrotreating performance versus specified targets "
               "or limits. Users can personalize their own alerts, which can be received via "
               "e-mail, cell phone, pager, etc."))
    b.append(p("Catalyst monitoring service: The Hydrotreating Catalyst Monitoring application "
               "is typically delivered as a monthly service in conjunction with your catalyst "
               "vendor or a trusted third-party specialist. This service is already available in "
               "conjunction with most major hydrotreating catalyst vendors."))
    b.append(p("Economics. The Hydrotreating Catalyst Monitoring application provides the "
               "following benefits: • Increased hydrotreating yield • Optimum catalyst addition • "
               "Reduced catalyst costs • More responsive troubleshooting • Enhanced technical "
               "support."))
    b.append(p("Commercial installations. The Hydrotreating Catalyst Monitor has been "
               "commercially available and installed for collaboration with most leading catalyst "
               "vendors since 2002. The underlying secure connectivity, data collection and "
               "hosting services have been delivered to over 1,000 sites and units around the "
               "world.."))
    b.append(p("Licensor. Industrial Evolution, Inc."))

    b.append(fig(3, F.fig_f103()))
    return "".join(b)
