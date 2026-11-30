# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 15B (PDF pp. 134-137).

Printed entries: "Phenol" (Emerson MPC) and "Planning and scheduling"
(Honeywell Business.FLEX PKS). Figures 15.3 and 15.4 are simplified vector
redrawings, not facsimiles.
"""
from hp_common import fig, p

import hpfig15 as F


def body_vi():
    b = []

    # -------------------------------- Phenol / Emerson MPC (PDF pp. 134-135)
    b.append(p("<b>Phenol</b>"))
    b.append(p("<b>Ứng dụng.</b> Các lò phản ứng đa tầng trong một nhà máy phenol tạo ra những cơ hội tuyệt vời để giảm chi phí, đồng thời cải thiện việc kiểm soát chất lượng của sản phẩm phenol cuối cùng. Các nhà máy phenol có thể có tới bốn lò phản ứng nối tiếp, trong đó độ tinh khiết của sản phẩm cuối cùng bị ảnh hưởng bởi tất cả các lò phản ứng phía trước. Quy trình có tính tương tác cao này với những hằng số thời gian cực dài khiến điều khiển dự báo mô hình (MPC) của Emerson trở thành một ứng dụng điều khiển tiên tiến có giá trị. Công nghệ MPC là một trong những công cụ hỗ trợ kiến trúc nhà máy số PlantWeb của Emerson nhằm nâng cao thông lượng và chất lượng, đồng thời giảm chi phí."))
    b.append(p("Các cảm biến thuộc tính suy diễn có thể dự đoán nồng độ của dòng ra khỏi lò phản ứng để hướng dẫn người vận hành hoặc làm tín hiệu đo phản hồi cho khối MPC. Các ước tính thuộc tính suy diễn được cập nhật bằng kết quả phòng thí nghiệm hoặc các máy phân tích trực tuyến. Những mô hình dự đoán này phải được xây dựng từ dữ liệu quy trình lịch sử và dữ liệu phòng thí nghiệm của nhà máy. Các dự đoán về chất lượng sản phẩm chạy theo thời gian thực để hiển thị cho người vận hành, theo dõi xu hướng và báo động."))
    b.append(p("Điều khiển MPC cũng có thể được triển khai trên phần chưng cất của nhà máy để mang lại lợi ích bổ sung. Các hệ thống điều khiển này giúp giảm biến động quy trình và hạ chi phí năng lượng cho các tháp chưng cất."))
    b.append(p("Các chiến lược điều khiển tiên tiến được thiết kế để đạt được một số mục tiêu vận hành sau: • Tối đa hóa tốc độ nạp liệu trước các ràng buộc của thiết bị đồng thời duy trì chất lượng sản phẩm (khi mong muốn) • Ổn định và điều khiển nồng độ dòng ra khỏi lò phản ứng về các mục tiêu mong muốn • Giảm thiểu không khí dư • Giảm thiểu mức tiêu thụ năng lượng của thiết bị trên mỗi thùng nguyên liệu nạp."))
    b.append(p("<b>Chiến lược.</b> Một ứng dụng MPC duy nhất được dùng để thao tác nhiệt độ lò phản ứng và lưu lượng không khí tới từng lò phản ứng nhằm điều khiển nồng độ dòng ra khỏi lò phản ứng và nồng độ O2 trong khí thải. Các ràng buộc gồm giới hạn van, bơm, nhiệt độ và tốc độ phản ứng. Phần tối ưu hóa nhúng trong thuật toán bộ điều khiển MPC cho phép dùng chi phí để đưa thiết bị về vùng có lợi nhuận cao nhất, thường là ở mức tiêu thụ không khí và năng lượng thấp nhất."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Giải pháp điều khiển MPC trên một thiết bị phenol do Emerson triển khai đã vận hành tại một địa điểm trong hơn bảy năm."))
    b.append(p("<b>Lợi ích.</b> Các hệ thống điều khiển tiên tiến cho nhà máy phenol thường mang lại khoản tiết kiệm kinh tế từ các nguồn sau: • Công suất bổ sung nhờ vận hành sát hơn với giới hạn thực tế của thiết bị quy trình (khi mong muốn) • Chuyển hóa trung bình tốt hơn trên toàn hệ thống lò phản ứng • Chất lượng sản phẩm ổn định hơn • Giảm lượng sản phẩm vượt mức chất lượng • Chi phí năng lượng thấp hơn trên mỗi thùng nguyên liệu nạp."))
    b.append(p("<b>Phenol, tiếp theo</b>"))
    b.append(p("Giá trị danh nghĩa của những lợi ích này thường nằm trong khoảng $0.01– 0.05/barrel feed, tùy thuộc vào động lực kinh tế của nhà máy đối với công suất phenol, giá sản phẩm và chi phí nhiên liệu."))
    b.append(p("<b>Đơn vị cấp phép.</b> Emerson Process Management."))
    b.append(fig(3, F.fig_f153()))

    # ----------------- Planning and scheduling / Business.FLEX PKS (136-137)
    b.append(p("<b>Lập kế hoạch và điều độ</b>"))
    b.append(p("<b>Các ứng dụng.</b> Các ứng dụng phần mềm Business.FLEX PKS cung cấp Giải pháp Tri thức Quy trình (PKS) thống nhất giữa tự động hóa kinh doanh và tự động hóa sản xuất. Các mục tiêu kinh doanh được chuyển đổi trực tiếp thành chỉ tiêu sản xuất, và dữ liệu sản xuất đã được xác thực được trả về để “khép vòng” chu kỳ lập kế hoạch kinh doanh. Các ứng dụng Business.FLEX PKS dành cho lập kế hoạch và điều độ cho phép xây dựng các kế hoạch sản xuất tối ưu, bền vững và phân phối chúng tới các hệ thống tự động hóa để thực thi."))
    b.append(p("Mô-đun SAND là một công cụ tối ưu hóa chuỗi cung ứng xác định phương pháp tối ưu để sản xuất sản phẩm và đáp ứng nhu cầu khách hàng với nhiều cơ sở sản xuất. Khả năng mô hình hóa đa chu kỳ đặc biệt có giá trị khi nhu cầu sản phẩm hoặc năng lực sản xuất khác biệt đáng kể giữa các chu kỳ."))
    b.append(p("Mô-đun ASSAY2 là một ứng dụng tích hợp lựa chọn và đánh giá dầu thô nhằm hỗ trợ ra quyết định nhanh chóng, hiệu quả về việc nên mua, bán hay trao đổi loại dầu thô nào. ASSAY2 tạo ra dữ liệu về năng suất và chất lượng cần thiết để đánh giá các loại dầu thô được chọn chế biến và để lập kế hoạch sản xuất."))
    b.append(p("Mô-đun Production Planner (RPMS) là một công cụ lập kế hoạch hỗ trợ đánh giá và lựa chọn nguyên liệu, xây dựng kế hoạch sản xuất tối ưu, đánh giá các khoản đầu tư vốn, và đánh giá các thỏa thuận chế biến và trao đổi."))
    b.append(p("Mô-đun Production Scheduler chuẩn bị lịch trình chi tiết cho các hoạt động như lập lịch dầu thô và lập lịch pha trộn. Nó cho phép người lập lịch phản ứng nhanh với các sự kiện như thiết bị ngừng hoạt động, cũng như các thay đổi về cung ứng và phân phối, đồng thời duy trì một lịch trình bền vững, khả thi và có lợi nhuận. Mô-đun này lập một kế hoạch pha trộn tối ưu với các công thức pha trộn kinh tế nhất cho việc pha trộn các thành phần trung gian nhằm đáp ứng đúng hạn nhu cầu sản phẩm cuối cùng mà không có lượng sản phẩm vượt mức chất lượng."))
    b.append(p("Mô-đun Production Analyst cho phép so sánh hiệu suất kế hoạch với kết quả thực tế nhằm liên tục cải thiện hiệu suất tổng thể."))
    b.append(p("<b>Chiến lược.</b> Bộ giải pháp Lập kế hoạch và Điều độ Tiên tiến điều chỉnh kế hoạch sản xuất phù hợp với mục tiêu của doanh nghiệp, xây dựng kế hoạch tối ưu, chuyển đổi kế hoạch thành lịch trình sản xuất và thiết lập các chỉ tiêu vận hành để đáp ứng lịch trình đó. Khả năng lập kế hoạch đa địa điểm được hỗ trợ. Giải pháp đóng vai trò là giao diện giữa lập kế hoạch và điều khiển, mang lại lựa chọn nguyên liệu, năng suất và biên lợi nhuận tốt hơn, cùng các lịch trình khả thi tối đa hóa thông lượng. Tập trung vào kinh tế, giải pháp Lập kế hoạch và Điều độ Tiên tiến giải quyết lập lịch dầu thô, lập kế hoạch vận hành, tối ưu hóa cung ứng và phân phối, lập lịch vận hành, tối ưu hóa pha trộn và giám sát hiệu suất, cùng các yêu cầu khác."))
    b.append(p("<b>Kinh tế.</b> Lợi ích được ghi nhận nhờ việc thống nhất hiệu quả giữa tự động hóa kinh doanh và tự động hóa sản xuất. Kết quả là, các công ty thường có thể tăng sản lượng 2–5% và giảm chi phí 0.5–1%. Các lĩnh vực lợi ích chính gồm cải thiện hiệu quả vận hành, khả năng đáp ứng thị trường, kiểm soát chất lượng, năng suất lao động, sự hài lòng của khách hàng, tuân thủ các quy định về môi trường và giảm nhu cầu vốn lưu động, chi phí vận hành, sử dụng nguyên liệu, tiêu thụ tiện ích, hàng trả lại và mức tồn kho."))
    b.append(p("<b>Lập kế hoạch và điều độ, tiếp theo</b>"))
    b.append(p("<b>Các lắp đặt thương mại.</b> Hơn 1,000 giấy phép Business.FLEX PKS đã được lắp đặt trên khắp thế giới, bao gồm tại các nhà máy lọc dầu, giàn khoan ngoài khơi, nhà máy hóa chất và khu phức hợp hóa dầu."))
    b.append(p("<b>Đơn vị cấp phép.</b> Honeywell Industry Solutions."))
    b.append(fig(4, F.fig_f154()))

    return "".join(b)


def body_en():
    b = []

    # -------------------------------- Phenol / Emerson MPC (PDF pp. 134-135)
    b.append(p("<b>Phenol</b>"))
    b.append(p("<b>Application.</b> The multistage reactors in a phenol plant make excellent opportunities to lower costs while improving product quality control of the final phenol product. Phenol plants can have as many as four reactors in series with the final product purity being affected by all of the upstream reactors. This highly interactive process with its extremely long time constants makes Emerson's model predictive control (MPC) a valuable advanced control application. MPC technology is one of the tools that powers Emerson's PlantWeb digital plant architecture to improve throughput and quality, while reducing costs."))
    b.append(p("Inferential property sensors can predict concentrations of reactor effluent for operator guidance or feedback measurements to the MPC block. The inferential property estimates are updated by laboratory results or online analyzers. These predictive models must be generated from plant historical process and laboratory data. The product quality predictions run in real time for operator display, trending and alarms."))
    b.append(p("MPC controls can also be implemented on the fractionation section of the plant for additional benefits. These controls help reduce process variability and lower energy costs in the distillation columns."))
    b.append(p("Advanced control strategies are designed to achieve a number of operating objectives: • Maximize feed rate against unit constraints while maintaining product quality (when desired) • Stabilize and control reactor effluent concentrations to desired targets • Minimize excess air • Minimize unit energy consumption per barrel feed."))
    b.append(p("<b>Strategy.</b> A single MPC application is used to manipulate reactor temperatures and air flow to each of the reactors to control reactor effluent concentrations and offgas O2 concentrations. Constraints include valve, pump, temperature and reaction rate limits. The embedded optimization in the MPC controller algorithm allows costs to be used to drive the unit to the most profitable region, which is normally at minimum air and energy consumption."))
    b.append(p("<b>Commercial installations.</b> MPC control on a phenol unit implemented by Emerson has been operating on one site for over seven years."))
    b.append(p("<b>Benefits.</b> Phenol plant advanced controls typically produce economic savings from the following sources: • Additional capacity from operating closer to actual process equipment limits (when desired) • Better average conversion across the reactor system • More stable product quality • Reduced quality giveaway • Lower energy cost per barrel of feed."))
    b.append(p("<b>Phenol, continued</b>"))
    b.append(p("The nominal value for these benefits is normally in the range of $0.01– 0.05/barrel feed, depending on the plant's incentives for phenol capacity, product prices and fuel costs."))
    b.append(p("<b>Licensor.</b> Emerson Process Management."))
    b.append(fig(3, F.fig_f153()))

    # ----------------- Planning and scheduling / Business.FLEX PKS (136-137)
    b.append(p("<b>Planning and scheduling</b>"))
    b.append(p("<b>Applications.</b> Business.FLEX PKS software applications provide Process Knowledge Solutions (PKS) that unify business and production automation. Business objectives are directly translated into manufacturing targets, and validated production data are returned to “close the loop” on the business planning cycle. Business.FLEX PKS applications for planning and scheduling enable optimal, robust production plans to be created and distributed to automation systems for execution."))
    b.append(p("The SAND module is a supply chain optimization tool that determines the optimal method of producing products and satisfying customer demand with multiple manufacturing facilities. A multiperiod modeling capability is most valuable when product demands or manufacturing capabilities are significantly different between periods."))
    b.append(p("The ASSAY2 module is an integrated crude selection and evaluation application to support rapid, effective decision making about which crudes to buy, sell or trade. ASSAY2 generates yield and quality data that are essential for evaluating crude oils selected for processing and for preparing production plans."))
    b.append(p("The Production Planner (RPMS) module is a planning tool that supports evaluating and selecting raw materials, formulating optimal production plans evaluating capital investments, and evaluating processing and exchange agreements."))
    b.append(p("The Production Scheduler module prepares a detailed schedule for operations such as crude scheduling and blending scheduling. It enables a scheduler to rapidly respond to events such as equipment outages, and supply and distribution changes, all while maintaining a robust, feasible and profitable schedule. It prepares an optimal blend plan with the most economical blending recipes for intermediate component blending to meet the final product demand on time and without quality giveaway."))
    b.append(p("The Production Analyst module enables comparing planned performance to actual results to continuously improve overall performance."))
    b.append(p("<b>Strategy.</b> The Advanced Planning and Scheduling solution suite aligns production planning with corporate objectives, prepares an optimal plan, transforms the plan into a production schedule and establishes operational targets for meeting that schedule. Multi-site planning is supported. The solution acts as the interface between planning and control and provides better feedstock selection, yields and margins, and feasible schedules that maximize throughput. Focusing on economics, the Advanced Planning and Scheduling solution addresses crude scheduling, operations planning, supply and distribution optimization operations scheduling, blending optimization, and performance monitoring, as well as other requirements."))
    b.append(p("<b>Economics.</b> Benefits are realized from effective unification of business and production automation. As a result, companies can typically increase production by 2–5% and decrease costs by 0.5–1%. Major benefit areas are improved operational effectiveness, market responsiveness, quality control, personnel productivity, customer satisfaction, conformance to environmental controls and reduced working capital requirements, operating costs, raw material utilization, utility consumption, product returns and inventory levels."))
    b.append(p("<b>Planning and scheduling, continued</b>"))
    b.append(p("<b>Commercial installations.</b> Over 1,000 Business.FLEX PKS licenses have been installed throughout the world, including at refineries, offshore platforms, chemical plants and petrochemical complexes."))
    b.append(p("<b>Licensor.</b> Honeywell Industry Solutions."))
    b.append(fig(4, F.fig_f154()))

    return "".join(b)
