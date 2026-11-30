# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 14B (PDF pp. 114-120).

Printed entries: five "Olefins" applications (PAS NOVA/STAR, Yokogawa
four-level control philosophy, inline laboratory, predictive control and
production optimizer). The p115 diagram is a simplified vector redrawing.
"""
from hp_common import p, fig, refs

import hpfig14 as F


def body_vi():
    b = []

    # ------------------------------------- Olefins / PAS NOVA-STAR (p. 114)
    b.append(p("<b>Olefin</b>"))
    b.append(p("<b>Ứng dụng.</b> Tối ưu hóa kinh tế vận hành nhà máy olefin dựa trên sự kết hợp giữa bộ tối ưu hóa NOVA và các bộ điều khiển dự báo đa biến STAR. Cả NOVA và STAR đều là một phần của bộ phần mềm mô hình hóa và điều khiển quy trình tiên tiến DOT Products."))
    b.append(p("<b>Chiến lược tối ưu hóa.</b> NOVA gồm một công cụ giải cho tối ưu hóa phi tuyến và giải phương trình, một thư viện mô hình đơn vị vận hành dựa trên phương trình và một hệ thống tính chất vật lý thành phần tinh khiết."))
    b.append(p("Một mô hình nhà máy chặt chẽ dựa trên phương trình thường được giải trước ở chế độ ước lượng tham số để khớp mô hình với vận hành hiện tại của nhà máy. Bài toán ước lượng tham số này được thiết lập nhằm đạt độ tin cậy lời giải 100%."))
    b.append(p("Sau khi mô hình được khớp với nhà máy thực tế, nó được chạy ở chế độ tối ưu hóa kinh tế. Phương pháp mô hình hóa và mức độ chi tiết được lựa chọn để đảm bảo dự báo chính xác các biến phụ thuộc nhằm phản ánh các ràng buộc của nhà máy. Các biến độc lập cho tối ưu hóa trực tuyến thường gồm tốc độ cấp liệu và mức độ cracking của lò; áp suất được điều khiển của các máy nén chính (khí cracking, ethylene, propylene); quy cách mềm, áp suất được điều khiển và phân bổ cấp liệu, gia nhiệt sơ bộ và reboil phụ cho các tháp tách."))
    b.append(p("Tối ưu hóa trực tuyến được một bộ thực thi thời gian thực lập lịch, xử lý quản lý dữ liệu và tác vụ."))
    b.append(p("<b>Chiến lược điều khiển.</b> Kết quả từ tối ưu hóa đóng vai trò điểm đặt và giới hạn cho các bộ điều khiển dự báo đa biến STAR chạy mỗi 1–3 minutes để đảm bảo các ràng buộc thiết bị được tuân thủ khi kết quả tối ưu hóa được triển khai trong nhà máy."))
    b.append(p("Các bộ điều khiển dự báo đa biến STAR được triển khai trên lò cracking, tháp làm nguội, demethanizer và làm lạnh sâu, tách C2 và C3, và các máy nén trong dãy tách. Các ứng dụng đa biến được thiết kế với sự tôn trọng các tương tác đáng kể và động lực học phức tạp của khu vực tách."))
    b.append(p("STAR là bộ điều khiển dự báo đa biến thích ứng được thiết kế để giúp các ứng dụng lớn dễ triển khai và bảo trì hơn. Việc triển khai STAR chỉ yêu cầu các quan hệ hệ số tăng ở trạng thái ổn định. Các phép tính tổng hợp động lực học quy trình sau đó được bộ điều khiển thực hiện ở mỗi chu kỳ điều khiển. Nhờ vậy STAR thu được lợi ích của công nghệ điều khiển dự báo đa biến đồng thời giảm thiểu khó khăn và nhược điểm."))
    b.append(p("<b>Lợi ích.</b> Cải thiện biên lợi nhuận gộp nằm trong khoảng 3–10% tùy theo kinh tế, loại nguyên liệu và tính linh hoạt, cùng kịch bản bị giới hạn bởi thị trường hoặc sản xuất."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được triển khai tại 15 đơn vị olefin trên toàn thế giới."))
    b.append(p("<b>Đơn vị cấp phép.</b> PAS, Inc."))

    # ---------------------------- Olefins / Yokogawa four levels (p. 115)
    b.append(p("<b>Olefin</b>"))
    b.append(p("<b>Ứng dụng.</b> Ethylene là một ngành kinh doanh rất cạnh tranh và các chiến lược điều khiển/tối ưu hóa tiên tiến có thể mang lại cho người dùng lợi thế cạnh tranh hơn. Ethylene được sản xuất bằng phản ứng nhiệt phân trong các lò cracking nhiều ống. Các chiến lược điều khiển dựa trên mô hình và tối ưu hóa thời gian thực có thể có tác động đáng kể đến năng suất và kinh tế."))
    b.append(p("<b>Chiến lược điều khiển.</b> Triết lý điều khiển áp dụng cho các nhà máy ethylene hiện đại giải quyết cả phía nóng và phía lạnh của nhà máy và gồm bốn tầng riêng biệt:"))
    b.append(p("• <b>Điều khiển phân tán.</b> Tầng điều khiển đầu tiên được triển khai ở cấp DCS. Cả chiến lược điều khiển điều chỉnh và điều khiển điều chỉnh tiên tiến đều được triển khai ở tầng này."))
    b.append(p("• <b>Điều khiển ràng buộc tiên tiến.</b> Tầng này liên quan đến việc áp dụng các bộ điều khiển ràng buộc đa biến dựa trên mô hình. Các bộ điều khiển đa biến này duy trì vận hành ổn định trong các sự cố và giữ các khu vực trong nhà máy vận hành sát các ràng buộc cục bộ của chúng."))
    b.append(p("• <b>Điều khiển ràng buộc toàn nhà máy.</b> Các LP toàn nhà máy cung cấp ràng buộc thay đổi cho các bộ điều khiển đa biến. Các LP này vận hành theo thời gian thực và đóng vai trò phối hợp hoạt động của các bộ điều khiển đa biến. Tầng ứng dụng này giữ nhà máy vận hành sát nhiều ràng buộc tại nhiều khu vực khác nhau."))
    b.append(p("• <b>Tối ưu hóa chặt chẽ toàn nhà máy.</b> Mô hình chặt chẽ toàn nhà máy của nhà máy ethylene được dùng để cung cấp mục tiêu tối ưu cho các LP điều khiển ràng buộc toàn nhà máy. Mô hình kết hợp các mô hình động học chặt chẽ với mô hình tính chất nhiệt động và mô hình thiết bị. Mô hình này cũng được định tham số hoặc cập nhật định kỳ bằng dữ liệu từ nhà máy. Tối ưu hóa ở tầng cao nhất này cho phép thay đổi vận hành dựa trên các mục tiêu khác nhau như tối đa hóa lợi nhuận hoặc sản lượng olefin của nhà máy, hoặc tối thiểu hóa chi phí ở sản lượng olefin cố định."))
    b.append(p("<b>Kinh tế.</b> Lợi ích điển hình đã được báo cáo nằm trong khoảng $1 million đến $3 million mỗi năm."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Các triết lý điều khiển và tối ưu hóa đã được triển khai tại sáu địa điểm khác nhau. Một số lắp đặt này gồm nhiều đơn vị ethylene."))
    b.append(p("<b>Đơn vị cấp phép.</b> Yokogawa Corporation of America, Systems Division."))
    b.append(fig(5, F.fig_f145()))

    # ----------------------------- Olefins / inline laboratory (p. 116)
    b.append(p("<b>Olefin (phòng thí nghiệm inline)</b>"))
    b.append(p("<b>Ứng dụng.</b> Sử dụng quang phổ hồng ngoại gần (NIR) như một phòng thí nghiệm inline, thời gian thực để cung cấp thông tin chất lượng kịp thời và chính xác cho các hệ thống điều khiển và hỗ trợ quyết định."))
    b.append(p("<b>Chiến lược.</b> • Phân tích tần số cao nguyên liệu naphtha cấp cho lò cracking: trọng lực riêng, khối lượng phân tử, PIONA trên mỗi nguyên tử carbon để dùng cho công nghệ SPYRO của Technip, đường cong chưng cất và chỉ số coking • Phân tích nguyên liệu cho các đơn vị hydro hóa: PIONA, diene, BTX • Phân tích xăng pyrolysis: RON, MON, Rvp, PIONA."))
    b.append(p("<b>Kinh tế.</b> • Đánh giá theo thời gian thực biến động chất lượng nguyên liệu để điều chỉnh feed-forward mức độ cracking của lò và tối ưu hóa nhà máy dùng SPYRO làm công cụ dự báo năng suất • Tối ưu hóa hydro hóa diene • Cho phép thay đổi chất lượng naphtha an toàn • Đánh giá tối ưu giá bán xăng pyrolysis."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Một số lò cracking hơi ở châu Âu và Nam Mỹ."))
    b.append(p("<b>Đơn vị cấp phép:</b> Technip France thay mặt Topnir Systems."))

    # ------------------------- Olefins predictive control (pp. 117-118)
    b.append(p("<b>Điều khiển dự báo olefin</b>"))
    b.append(p("<b>Các ứng dụng.</b> Thiết kế và phân tích mô phỏng quy trình nhà máy olefin tích hợp (Design Simulation Analysis—DSA) và phân tích mô phỏng vận hành (Operation Simulation Analysis—OSA) gồm các mô hình động học chặt chẽ, mô hình lò cracking và lò loại bỏ acetylene dựa trên tri thức, cùng hệ thống thu hồi máy nén và phân đoạn hạ lưu dựa trên mô hình chặt chẽ OSA cho các ứng dụng CIM và DCS nhằm tối đa năng suất và thu hồi ethylene, propylene từ lò phản ứng hàng ngày đồng thời tối thiểu năng lượng và chất thải ngoài quy cách cho điều khiển quy trình tối ưu và gỡ tắc nghẽn."))
    b.append(p("Hệ thống này cũng có thể dùng cho bảo trì phòng ngừa và mô phỏng sự cố, dừng khẩn cấp và khởi động nhằm an toàn và phòng ngừa tổn thất, cũng như giảm chi phí chuỗi cung ứng và TQM."))
    b.append(p("<b>Chiến lược.</b>"))
    b.append(p("<b>Phát triển cơ sở tri thức thông tin.</b> DSA và OSA của lò olefin, lò phản ứng acetylene và đơn vị thu hồi hạ lưu đã được phát triển và triển khai dựa trên 10 years’ dữ liệu toàn cầu về dầu nhiên liệu, LPG, naphtha, gas oil, chi phí mua nguyên liệu, tồn kho và chuỗi cung ứng; giá giao ngay và hợp đồng của sản phẩm olefin (DeWitt, market newsletter); toàn bộ lịch sử vận hành của công ty/nhà máy (gồm cả các thao tác khẩn cấp thông thường và các sự cố); dữ liệu thiết kế đơn vị quy trình, tài liệu mới nhất và tra cứu bằng sáng chế; và chuyên môn của ban quản lý cùng người vận hành như cơ sở tri thức thông tin."))
    b.append(p("<b>Phát triển mô hình mô phỏng thiết kế và vận hành dự báo.</b> Các lý thuyết động học chặt chẽ, logic mờ, mạng nơ-ron và lý thuyết hỗn loạn được hỗ trợ bởi hệ chuyên gia thu hồi lò phản ứng, nén và phân đoạn hạ lưu bao phủ toàn dải tải vận hành và mức độ cracking cho các thiết kế mới nhất của đơn vị cấp phép."))
    b.append(p("Các lò phản ứng theo dõi toàn dải thời gian chạy trước khi coking để dự báo chính xác toàn dải nguyên liệu khí (ethane, propane, butane và LPG), naphtha, gas oil, thành phần nguyên liệu, mức độ cracking, tải vận hành (from 60% to 120%), tỷ lệ hơi/HC, tác động của thay đổi áp suất đầu ra đến cải thiện năng suất olefin, tối thiểu tiêu thụ năng lượng và tổn thất olefin, đồng thời tối đa thu hồi sản phẩm."))
    b.append(p("<b>Triển khai quản lý vận hành.</b> Tư vấn OSA, Dr. Huang, sẽ thiết lập các đội OSA chiến lược liên phòng ban hướng theo hiệu năng sứ mệnh, với chi phí, chất lượng và thị phần làm mục tiêu, để tiến hành rà soát thiết kế và vận hành, xác định mục tiêu và chỉ tiêu; phát triển và triển khai mô phỏng lò phản ứng và kết nối với các đơn vị thu hồi hạ lưu nhằm mô phỏng vận hành, điều khiển tối ưu và giảm chi phí tắc nghẽn cho hệ thống quy trình olefin tích hợp."))
    b.append(p("<b>Kinh tế.</b> Có thể đạt mức tăng năng suất olefin lên tới 3% so với thiết kế với công suất vượt thiết kế tới 20% và giảm 15% năng lượng tiêu thụ của đơn vị. Điều này đạt được bằng cách tích hợp lò olefin và lò loại bỏ acetylene vào các đơn vị thu hồi hạ lưu OSA mà không cần cải tạo thiết bị. Có thể giảm chi phí nguyên liệu và năng lượng trên đơn vị tới $40 million với lợi nhuận và thị phần được cải thiện mà không cần cắt giảm nhân sự."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Bốn cải tiến vận hành nhà máy olefin tích hợp đã được các đội OSA của nhà máy olefin và Dr. Warren Huang triển khai. Hai mười hội thảo giảm chi phí đã được tổ chức."))
    b.append(p("<b>Tài liệu tham khảo.</b> Tất cả của Dr. Warren Huang, OSA:"))
    b.append(refs([
        "“Tận dụng các thay đổi nguyên liệu LPG,” April 1979, Oil &amp; Gas Journal;",
        "“Cải tiến quy trình bằng OSA,” Hydrocarbon Processing, May 1980,",
        "“Cải thiện vận hành lò cracking naphtha,” Hydrocarbon Processing, February 1980;",
        "một loạt 12 bài báo trên Oil &amp; Gas Journal và Hydrocarbon Processing, 1980–1983;",
        "“Điều khiển lò cracking,” bằng sáng chế Hoa Kỳ, 1981,1982;",
        "“Bảo tồn năng lượng và tài nguyên trong thiết kế và vận hành nhà máy olefin,” đã trình bày tại World Congress, Montreal, Tokyo, 1982, 1986;",
        "“Cải tiến quy trình lọc dầu và hóa dầu, gỡ tắc nghẽn trên PC,” ISA, 1989, Philadelphia;",
        "hội nghị nhà máy hóa chất quy mô lớn, Antwerp, Belgium, 1992, 1995;",
        "INTER PEC CHINA 91, Beijing, 1991, 1995;",
        "“OSA Decision Supported TQM,” Quality Productivity Conference by Hydrocarbon Processing, Houston, 1993;",
        "“Goal, Mission Performance Oriented Design/Operations Simulations Analysis Predictive Control Maximize Refinery/Petrochemicals Productivity, Flexibility,” Dallas, 1999;",
        "Supply chain strategy maximize oil, chemical profits conference/workshops, Singapore, April 26–27, 2001.",
        "China gas, LPG, LNG conference Asian business forum;",
        "strategic risk management workshop, Beijing, February 2005.",
    ]))
    b.append(p("<b>Điều khiển dự báo olefin, tiếp theo</b>"))
    b.append(p("<b>Đơn vị cấp phép.</b> OSA Int’l Operations Analysis."))

    # ----------------------- Olefins production optimizer (pp. 119-120)
    b.append(p("<b>Tối ưu hóa sản xuất olefin</b>"))
    b.append(p("<b>Ứng dụng:</b> Tối ưu hóa nhà máy olefin theo truyền thống dựa trên các mô hình quy trình toán học chặt chẽ, không chỉ cho từng đơn vị vận hành mà cho toàn nhà máy, gồm mọi dòng tuần hoàn và hiệu ứng tích hợp nhiệt. Để triển khai giải pháp tối ưu, cần một sơ đồ điều khiển đa biến nhằm đưa vận hành tiến tới các mục tiêu tối ưu trên cơ sở từng phút trong các nhiễu loạn bình thường của đơn vị. Cách tiếp cận mô hình hóa rất chặt chẽ tốn kém và ảnh hưởng nghiêm trọng đến chi phí/lợi ích và thời gian hoàn vốn của một dự án tối ưu hóa như vậy."))
    b.append(p("Trong ứng dụng này, thành phần naphtha cấp liệu thường xuyên thay đổi và các dao động ngày/đêm làm thay đổi công suất xử lý phía cuối; vì vậy người vận hành phải điều chỉnh COT của lò gia nhiệt để tối đa sản xuất propylene. Đơn vị bị ràng buộc bởi lò, máy nén khí nạp và các ràng buộc phía lạnh, nên là ứng viên lý tưởng cho điều khiển và tối ưu hóa đa biến. Với ứng dụng này, một bộ tối ưu hóa sản xuất đã được áp dụng, trong đó mô hình hóa toán học được chi tiết hóa ở nơi cần thiết và đơn giản hóa ở nơi khác."))
    b.append(p("<b>Chiến lược.</b> Bộ tối ưu hóa sản xuất gồm các mô hình chi tiết về năng suất lò dùng SPYRO của Technip, cùng mô hình phía cuối đơn giản dùng các bộ tách thành phần và các mô hình ràng buộc tuyến tính dựa trên hệ số tăng tuyến tính từ các mô hình DMCplus đã nhận dạng. Đầu vào của bộ tối ưu hóa là các giá trị đo được tại khu vực lò và các mục tiêu trạng thái ổn định phía cuối do các bộ điều khiển DMCplus tạo ra, còn đầu ra là các điểm đặt mức độ cracking của lò. Bộ tối ưu hóa sản xuất chạy và triển khai giải pháp mỗi 30 minutes, mất chưa đầy ba phút để thực thi."))
    b.append(p("Bộ tối ưu hóa sản xuất được xây dựng bằng DMCplus và Composite Suite của AspenTech cùng AspenPlus Optimizer và các mô hình năng suất lò SPYRO. Bộ tối ưu hóa sản xuất tối ưu mức độ cracking và có thể xử lý các kịch bản vượt quá khả năng của riêng DMCplus và Composite LP, như: • Tối đa sản xuất ethylene cộng propylene trước các ràng buộc phía cuối • Đưa ra sự đánh đổi phi tuyến giữa mức độ cracking và năng suất đồng thời tuân thủ các ràng buộc phía cuối • Tối đa sản xuất propylene và duy trì sản xuất ethylene mục tiêu trước các ràng buộc phía cuối • Duy trì sản xuất ethylene và propylene mục tiêu với chi phí nguyên liệu thấp nhất."))
    b.append(p("Với cập nhật giải pháp nhanh, bộ tối ưu hóa sản xuất phản ứng nhanh với thay đổi nguyên liệu naphtha hoặc thay đổi tốc độ sản xuất. Bộ tối ưu hóa sản xuất được thử nghiệm kỹ trong quá trình chạy thử và người ta thấy nó phản ứng quyết liệt hơn nhiều so với người vận hành, đẩy nhà máy rất sát ràng buộc tháp tách C3 và máy nén khí nạp."))
    b.append(p("Bộ tối ưu hóa sản xuất rất bền vững và cần rất ít bảo trì. Cách tiếp cận đơn giản hóa bài toán tối ưu mang đến một bước khởi đầu có tỷ lệ giá/hiệu năng xuất sắc cho tối ưu hóa trực tuyến và có thể được bổ sung chi tiết chặt chẽ hơn khi yêu cầu thay đổi trong tương lai."))
    b.append(p("<b>Kinh tế.</b> Triển khai bộ tối ưu hóa sản xuất đòi hỏi khoảng five to six man-months công sức vượt trên DMCplus và Composite LP. Điều này so sánh thuận lợi với 30 man-month điển hình để cấu hình một bộ tối ưu hóa chặt chẽ. Lợi ích tối ưu hóa đạt được nhanh hơn một dự án tối ưu olefin chặt chẽ đầy đủ, với một phần đáng kể lợi ích tiềm năng từ điều chỉnh mức độ cracking được đạt được qua một sơ đồ đơn giản."))
    b.append(p("Đối với các nhà máy olefin có nhiều lần thay đổi nguyên liệu và vận hành sát các ràng buộc phía cuối bị ảnh hưởng mạnh bởi mức độ cracking, bộ tối ưu hóa lò là một lựa chọn hấp dẫn cần cân nhắc. Trong ứng dụng này, bộ tối ưu hóa lò đã thu được hơn 80% lợi ích tiềm năng của tối ưu hóa trực tuyến chặt chẽ liên quan đến điều chỉnh mức độ cracking. Những lợi ích này đạt được với chi phí triển khai và yêu cầu bảo trì thấp hơn đáng kể."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Lò cracking naphtha tại Maruzen Petrochemical Co. Ltd., Chiba, Japan, với một số hệ thống khác đang triển khai."))
    b.append(p("<b>Tối ưu hóa sản xuất olefin, tiếp theo</b>"))
    b.append(p("<b>Tài liệu tham khảo.</b>"))
    b.append(refs([
        "“Bộ tối ưu hóa lò trong lò cracking naphtha,” 16th Annual Ethylene Producers Conference at the AIChE 2004 Spring National Meeting, April 25-29, 2004, New Orleans, USA.",
    ]))
    b.append(p("<b>Đơn vị triển khai.</b> Applied Manufacturing Technologies."))
    b.append(p("<b>Đơn vị cấp phép.</b> AspenPlus, DMCplus và Composite Suite được cấp phép bởi Aspen Technology, Inc. và SPYRO được cấp phép bởi Technip Benelux B.V./Pyrotec Division."))

    return "".join(b)


def body_en():
    b = []

    # ------------------------------------- Olefins / PAS NOVA-STAR (p. 114)
    b.append(p("<b>Olefins</b>"))
    b.append(p("<b>Application.</b> Economic optimization of olefins plant operations is based on a combination of the NOVA optimizer and STAR multivariable predictive controllers. Both NOVA and STAR are part of the DOT Products advanced process modeling and control suite."))
    b.append(p("<b>Optimization strategy.</b> NOVA consists of a solution engine for nonlinear optimization and equation solving, a library of equation-based unit operations models and a pure component physical property system."))
    b.append(p("A fully rigorous equation-based plant model is typically solved first in parameter estimation mode to match the model to current plant operation. This parameter estimation problem is posed so as to attain 100% solution robustness."))
    b.append(p("After the model is matched to the actual plant, it is then run in economic optimization mode. The modeling approach and fidelity are selected to ensure accurate prediction of dependent variables to reflect plant constraints. Independent variables for online optimization typically include furnace feed rates and severities; controlled pressures for main compressors (cracked gas, ethylene, propylene); soft specifications, controlled pressures and feed distribution, preheat and side reboil for separation columns."))
    b.append(p("Online optimization is scheduled by a real-time executive that deals with data and task management."))
    b.append(p("<b>Control strategy.</b> Results from the optimization act as setpoints and limits for STAR multivariable predictive controllers that run every 1–3 minutes to ensure that equipment constraints are honored as the optimization results are implemented in the plant."))
    b.append(p("STAR multivariable predictive controllers are implemented on the cracking furnaces, quench towers, demethanizer and deep chilling, C2 and C3 separation, and compressors in the separation train. The multivariable applications are designed respecting the significant interactions and complex dynamics of the separation area."))
    b.append(p("STAR is an adaptive multivariable predictive controller designed to make large applications easier to implement and maintain. STAR implementation only requires steady-state gain relationships. Calculations to synthesize process dynamics are then performed by the controller at each control cycle. STAR thus captures the benefits of multivariable predictive control technology while minimizing the difficulties and disadvantages."))
    b.append(p("<b>Benefits.</b> Gross margin improvements range from 3–10% dependent on economics, feedstock type and flexibility, and market or production constrained scenario."))
    b.append(p("<b>Commercial installations.</b> This technology has been implemented in 15 olefins units around the world."))
    b.append(p("<b>Licensor.</b> PAS, Inc."))

    # ---------------------------- Olefins / Yokogawa four levels (p. 115)
    b.append(p("<b>Olefins</b>"))
    b.append(p("<b>Application.</b> Ethylene is a very competitive business and advanced control/optimization strategies can give the user a competitive edge over. Ethylene is produced by a pyrolysis reaction in multitube cracking furnaces. Model-based control strategies and real-time optimization can have significant impacts on yields and economics."))
    b.append(p("<b>Control strategy.</b> The control philosophy applied to modern ethylene plants addresses both the hot and cold sides of the plant and involves four distinct levels:"))
    b.append(p("• <b>Distributed control.</b> The first control level is implemented on the DCS level. Both regulatory and advanced regulatory control strategies are implemented at this level."))
    b.append(p("• <b>Advanced constraint controls.</b> This level involves application of multivariable model-based constraint controllers. These multivariable controllers maintain stable operation during upsets and keep areas within the plant operating against their local constraints."))
    b.append(p("• <b>Plantwide constraint control.</b> Plantwide LPs provide shifting constraints for the multivariable controllers. These LPs operate in real time and serve to coordinate the operation of the multivariable controllers. This application layer keeps the plant operating against several constraints in multiple plant areas."))
    b.append(p("• <b>Plantwide rigorous optimization.</b> A plantwide rigorous model of the ethylene plant is employed to provide optimal targets to the plantwide constraint control LPs. The model combines rigorous kinetic models with thermodynamic property models and equipment models. This model is also periodically parameterized or updated using data from the plant. This top level optimization allows changing operation based on different objectives such as maximizing plant profit or olefin production or minimizing costs at a fixed olefin production."))
    b.append(p("<b>Economics.</b> Typical benefits have been reported from $1 million to $3 million per year."))
    b.append(p("<b>Commercial installations.</b> The control and optimization philosophies have been implemented at six different sites. Some of these installations involve multiple ethylene units."))
    b.append(p("<b>Licensor.</b> Yokogawa Corporation of America, Systems Division."))
    b.append(fig(5, F.fig_f145()))

    # ----------------------------- Olefins / inline laboratory (p. 116)
    b.append(p("<b>Olefins (inline laboratory)</b>"))
    b.append(p("<b>Application.</b> Use of near infrared spectroscopy (NIR) as an inline, real-time laboratory to provide control and decision support systems with timely and accurate quality information."))
    b.append(p("<b>Strategy.</b> • High-frequency analysis of naphtha feeds to the cracking furnaces: specific gravity, molecular weight, PIONA per carbon atom to be used by the Technip SPYRO technology, distillation curve and coking index • Feed analysis to hydrogenation units: PIONA, dienes, BTX • Pyrolysis gasoline analysis: RON, MON, Rvp, PIONA."))
    b.append(p("<b>Economics.</b> • Real-time assessment of feed qualities variations for feed-forward adjustment of furnace severity control and plant optimization using SPYRO as yield predictor • Dienes hydrogenation optimization • Safe naphtha quality swings • Optimal evaluation of pyrolysis gasoline selling price."))
    b.append(p("<b>Commercial installations.</b> Several steam crackers in Europe and South America."))
    b.append(p("<b>Licensor:</b> Technip France on behalf of Topnir Systems."))

    # ------------------------- Olefins predictive control (pp. 117-118)
    b.append(p("<b>Olefins predictive control</b>"))
    b.append(p("<b>Applications.</b> Integrated olefin process plant Design Simulation Analysis (DSA) and Operation Simulation Analysis (OSA) includes rigorous, kinetic models, knowledge-based cracking furnace and acetylene removal reactor models, and rigorous model-based downstream compressor and fractionation recovery system OSA for CIM and DCS applications to maximize daily ethylene and propylene reactor yields and recovery while minimizing energy and off-spec wastes for process optimal control and debottlenecking."))
    b.append(p("This system can also be used for preventive maintenance and accident, emergency shutdown and startup simulation for safety and loss prevention, and supply chain and TQM cost reductions."))
    b.append(p("<b>Strategy.</b>"))
    b.append(p("<b>Information knowledge base development.</b> Olefin furnace, acetylene reactors and downstream recovery unit DSA and OSA have been developed and implemented based on the past 10 years’ global fuel oils, LPG, naphtha, gas oil, feedstock procurement, inventory and supply chain costs; olefin products spot and contract prices (DeWitt, market newsletter); corporate/plant full operating history (including normal emergency operations and upsets); process unit design data, latest literature and patent search; and management and plant operators’ expertise as the information knowledge base."))
    b.append(p("<b>Design and predictive operations simulation models development.</b> Rigorous kinetic theories, fuzzy logic, neural network and chaos theory supported by reactor and downstream compression and fractionation train recovery expert systems cover full-range operating loads and severity for the latest licensors’ designs."))
    b.append(p("The furnace reactors track full-range coking run length to accurately predict full-range gas feeds (ethane, propane, butane and LPG), naphtha, gas oil, feed compositions, operating severity, operating load (from 60% to 120%), steam to HC ratio, outlet pressure changes impact on olefin yield improvements, minimize energy consumption and olefin loss, and maximize products recovery."))
    b.append(p("<b>Operations management implementation.</b> The OSA consultant, Dr. Huang, will set up cost, quality, market shares as goal, mission performance-oriented cross-departmental strategic execution OSA teams to conduct design, operation review, goal and objective definition; develop and implement reactors simulation and tie into downstream recovery units for integrated olefin process systems operations simulation, optimal control and debottlenecking cost reduction."))
    b.append(p("<b>Economics.</b> Up to a 3% of olefin yield increase over design can be achieved with up to 20% over design capacity and 15% reduction of unit energy consumption. This is achieved by integrating olefin and acetylene removal reactors into downstream recovery units OSA without any equipment retrofit. Up to a $40 million cost reduction in feedstock and energy unit costs with improved profit and market shares without staff reduction is possible."))
    b.append(p("<b>Commercial installations.</b> Four integrated olefin plant operation improvements have been implemented by olefin plant OSA teams, and Dr. Warren Huang. Twenty cost reduction workshops have been offered."))
    b.append(p("<b>References.</b> All by Dr. Warren Huang, OSA:"))
    b.append(refs([
        "“Capitalize on LPG Feed Changes,” April 1979, Oil &amp; Gas Journal;",
        "“Improve process by OSA,” Hydrocarbon Processing, May 1980,",
        "“Improve naphtha cracker operations,” Hydrocarbon Processing, February 1980;",
        "a 12-paper series in Oil &amp; Gas Journal and Hydrocarbon Processing, 1980–1983;",
        "“Control of Cracking Furnace,” US patents, 1981,1982;",
        "“Energy and Resource Conservation in Olefin Plant Design and Operation,” presented to World Congress, Montreal, Tokyo, 1982, 1986;",
        "“Refinery, Petrochemical Process Improvement, Debottleneck on PC,” ISA, 1989, Philadelphia;",
        "Large chemical plant conference, Antwerp, Belgium, 1992, 1995;",
        "INTER PEC CHINA 91, Beijing, 1991, 1995;",
        "“OSA Decision Supported TQM,” Quality Productivity Conference by Hydrocarbon Processing, Houston, 1993;",
        "“Goal, Mission Performance Oriented Design/Operations Simulations Analysis Predictive Control Maximize Refinery/Petrochemicals Productivity, Flexibility,” Dallas, 1999;",
        "Supply chain strategy maximize oil, chemical profits conference/workshops, Singapore, April 26–27, 2001.",
        "China gas, LPG, LNG conference Asian business forum;",
        "strategic risk management workshop, Beijing, February 2005.",
    ]))
    b.append(p("<b>Olefins predictive control, continued</b>"))
    b.append(p("<b>Licensor.</b> OSA Int’l Operations Analysis."))

    # ----------------------- Olefins production optimizer (pp. 119-120)
    b.append(p("<b>Olefins production optimizer</b>"))
    b.append(p("<b>Application:</b> Olefins plant optimization is traditionally based on rigorous mathematical process models, not just of each unit operation but the whole plant including all recycle flows and heat integration effects. To implement the optimizer solution, a multivariable control scheme is required to move the operation on a minute-by-minute basis toward the optimum targets during the normal disturbances in the unit. The very rigorous approach to modeling is costly and severely impacts the cost/benefit and pay-out of such an optimization project."))
    b.append(p("In this application, the feed naphtha composition is regularly changing, and day/night swings changed the back-end processing capacity; as a result, operators had to adjust the heater COTs to maximize propylene production. The unit is constrained by furnace, charge-gas compressor and cold-end constraints and so is a prime candidate for multivariable control and optimization. For this application, a production optimizer has been applied, where the mathematical modeling is detailed where necessary and simplified elsewhere."))
    b.append(p("<b>Strategy.</b> The production optimizer comprises detailed models of furnace yields using Technip’s SPYRO, with a simplified back-end model using component splitters and linear constraint models based on the linear gains from the identified DMCplus models. Inputs to the optimizer are measured furnace area plant values and back-end steady-state targets generated by the DMCplus controllers, with the optimizer outputs being the furnace severity targets. The production optimizer runs and implements its solution every 30 minutes, taking less than three minutes to execute."))
    b.append(p("The production optimizer is constructed using AspenTech’s DMCplus and Composite Suite together with the AspenPlus Optimizer and SPYRO furnace yield models. The production optimizer optimizes cracking severity and can handle scenarios that are beyond the capabilities of DMCplus and the Composite LP alone such as: • Maximizing ethylene plus propylene production against back-end constraints • Deliver the nonlinear trade-off between severity and yield while honoring the back-end constraints • Maximizing propylene production and maintaining target ethylene production against back-end constraints • Maintaining target ethylene and propylene production at minimum feed cost."))
    b.append(p("With the rapid solution update, the production optimizer responds quickly to feed naphtha changes or production rate changes. The production optimizer was extensively tested during commissioning and it was found that the optimizer responded much more aggressively than the operator, and it pushed the plant very close to C3 splitter and charge-gas compressor constraints."))
    b.append(p("The production optimizer is extremely robust and requires little maintenance. The simplified approach to the optimization problem provides an excellent price/performance introduction to online optimization and can be enhanced with more rigorous detail as requirements change in the future."))
    b.append(p("<b>Economics.</b> Implementing the production optimizer requires approximately five to six man-months effort over and above the DMCplus and Composite LP. This compares favorably with a typical 30 man-month effort for configuring a rigorous optimizer. The optimization benefits are achieved faster than a full rigorous olefins optimization project, with a significant portion of the potential benefits from furnace severity adjustment being achieved from a simplified scheme."))
    b.append(p("For olefins plants that have many feed changes and are operating against back-end constraints strongly affected by cracking severity, the furnace optimizer is an attractive option to consider. In this application, the furnace optimizer was able to capture more than 80% of the potential benefits of applying rigorous online optimization associated with severity adjustment. These benefits were captured with a significantly lower implementation cost and maintenance requirement."))
    b.append(p("<b>Commercial installations.</b> Naphtha Cracker at Maruzen Petrochemical Co. Ltd., Chiba, Japan, with several more systems in progress."))
    b.append(p("<b>Olefins production optimizer, continued</b>"))
    b.append(p("<b>Reference.</b>"))
    b.append(refs([
        "“Furnace Optimizer in a Naphtha Cracker,” 16th Annual Ethylene Producers Conference at the AIChE 2004 Spring National Meeting, April 25-29, 2004, New Orleans, USA.",
    ]))
    b.append(p("<b>Implementer.</b> Applied Manufacturing Technologies."))
    b.append(p("<b>Licensor.</b> AspenPlus, DMCplus and Composite Suite licensed by Aspen Technology, Inc. and SPYRO licensed by Technip Benelux B.V./Pyrotec Division."))

    return "".join(b)
