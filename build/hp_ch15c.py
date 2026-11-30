# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 15C (PDF pp. 138-142).

Printed entries: "Planning and scheduling (olefins)" (Invensys NL Planner),
"Planning and scheduling (refining)" (PETRO) and "Planning, blending and
scheduling" (aspenONE). Figures 15.5 and 15.6 are simplified vector redrawings
of the generic nonlinear-model artwork, not facsimiles.
"""
from hp_common import fig, p

import hpfig15 as F


def body_vi():
    b = []

    # ---------------- Planning and scheduling / NL Planner (pp. 138-139)
    b.append(p("<b>Lập kế hoạch và điều độ (olefin)</b>"))
    b.append(p("<b>Các ứng dụng.</b> Hệ thống lập kế hoạch phi tuyến của Invensys, NL Planner, có thể được dùng để cung cấp hỗ trợ ra quyết định kinh tế, chẳng hạn như đánh giá và lập kế hoạch nguyên liệu, cũng như hướng dẫn hàng ngày cho vận hành nhà máy olefin. Vì vậy, hệ thống khép được “khoảng cách” truyền thống giữa lập kế hoạch và vận hành. Trước đây, các hệ thống lập kế hoạch chưa đủ chính xác để cung cấp hướng dẫn hàng ngày cho hoạt động của nhà máy. Tại các nhà máy olefin, cũng như tại nhiều cơ sở HPI quan trọng khác, mức độ chính xác đó chỉ có thể đạt được bằng một hệ thống phi tuyến như NL Planner."))
    b.append(p("<b>Chiến lược.</b> Mặc dù các công cụ lập kế hoạch dựa trên lập trình tuyến tính (LP) được sử dụng rộng rãi trong ngành lọc dầu, chúng lại được chấp nhận hạn chế trong các nhà máy ethylene và các ứng dụng quy trình khác. NL Planner cung cấp khả năng độc đáo là mô hình hóa chính xác các quy trình có tính phi tuyến cao này. Các tính năng chính của hệ thống gồm: • Mô hình hóa theo nguyên lý đầu tiên, dựa trên phương trình • Giao diện người dùng đồ họa (GUI) để xây dựng mô hình • Giao diện Microsoft Excel dành cho người lập kế hoạch và điều độ."))
    b.append(p("Những tính năng này, kết hợp với tốc độ thực thi nhanh của hệ thống và khả năng quản lý kịch bản tinh vi, cho phép nhiều loại cơ sở quy trình cải thiện lợi nhuận. NL Planner dựa trên các thành phần của công nghệ mô phỏng quy trình và tối ưu hóa phi tuyến SimSci của Invensys. Đối với các nhà máy ethylene, toàn bộ khả năng của chương trình lợi suất lò nung Spyro từ Technip-Coflexip được tích hợp."))
    b.append(p("Công nghệ đã được chứng minh của hệ thống, kiến trúc phần mềm hiện đại và GUI trực quan mang lại lợi tức đầu tư được cải thiện và chi phí sở hữu giảm. Những lợi ích này đạt được nhờ rút ngắn đường cong học tập, triển khai ứng dụng nhanh hơn, bảo trì dài hạn dễ dàng hơn, sử dụng ứng dụng rộng rãi hơn và kéo dài vòng đời ứng dụng."))
    b.append(p("Nhờ khả năng tối ưu hóa mở dựa trên phương trình độc đáo, người vận hành nhà máy hóa dầu có thể phát triển các mô hình rất chính xác, đáng tin cậy về cơ sở của mình để hỗ trợ ra quyết định kinh tế. Những ưu điểm chính của cách tiếp cận phi tuyến trong lập kế hoạch và điều độ gồm: • Chính xác trên phạm vi vận hành rộng • Xử lý nghiêm ngặt các ràng buộc • Mô hình lò phản ứng động học đầy đủ • Tính toán tiện ích chính xác dựa trên cân bằng nhiệt và vật liệu."))
    b.append(p("NL Planner có thể được dùng trong văn phòng để đánh giá nguyên liệu và lập kế hoạch sản xuất. Nó cũng có thể được dùng trong nhà máy để tối ưu hóa hàng ngày và cung cấp dự báo lợi suất chính xác cho việc lập lịch sản xuất."))
    b.append(p("<b>Kinh tế.</b> Tính kinh tế thay đổi tùy theo hoàn cảnh cụ thể của từng lắp đặt; tuy nhiên, lợi ích từ các hệ thống này thường được tìm thấy ở những lĩnh vực sau: • Cải thiện lựa chọn nguyên liệu • Cải thiện cơ cấu lợi suất • Giảm tiêu thụ tiện ích."))
    b.append(p("<b>Lập kế hoạch và điều độ (olefin), tiếp theo</b>"))
    b.append(p("Đối với nhiều nhà máy olefin, chi phí nguyên liệu và tiện ích có thể nằm trong khoảng 70–80% chi phí vận hành biến đổi. Bằng cách giảm các chi phí này, NL Planner có thể mang lại lợi ích tiềm năng trong khoảng $5–15/ton sản phẩm ethylene, cộng dồn thành hàng triệu đô la Mỹ mỗi năm tiền tiết kiệm. Các hệ thống này thường tự thu hồi vốn chỉ trong vài tháng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ NL Planner của Invensys đã được áp dụng tại bốn địa điểm olefin."))
    b.append(p("<b>Đơn vị cấp phép.</b> Invensys Performance Solutions."))
    b.append(fig(5, F.fig_f155()))

    # ----------------- Planning and scheduling / PETRO (pp. 140-141)
    b.append(p("<b>Lập kế hoạch và điều độ (lọc dầu)</b>"))
    b.append(p("<b>Các ứng dụng.</b> PETRO là phần mềm tiên tiến được thiết kế để nâng cao năng suất của người lập kế hoạch nhà máy lọc dầu. Hệ thống này vô song về mức độ dễ sử dụng, tốc độ và độ chính xác."))
    b.append(p("PETRO có thể được dùng cho toàn bộ phạm vi ứng dụng lập kế hoạch nhà máy lọc dầu. Điều này bao gồm đánh giá nguyên liệu, lập kế hoạch sản xuất và lập kế hoạch chiến lược. Thuật toán giải mạnh mẽ không chỉ cho phép độ chính xác cao hơn thông qua việc dùng các biểu diễn quy trình rất chi tiết, mà còn hỗ trợ lập kế hoạch trong điều kiện bất định để tính đến nhiều yếu tố bất định thực tế như biến động dầu thô, giá và nhu cầu thị trường, cùng các vấn đề về độ tin cậy."))
    b.append(p("<b>Chiến lược.</b> Giao diện người dùng PETRO cho phép người lập kế hoạch dễ dàng xác định, chạy và phân tích các kịch bản mà không cần học chi tiết mô hình PETRO. Giao diện hỗ trợ cả nhập dữ liệu lẫn kết quả đầu ra. Việc xây dựng mô hình trong PETRO được thực hiện trong môi trường Microsoft Excel. Người xây dựng mô hình dùng các bảng tính Excel để cung cấp thông tin về các thiết bị quy trình và các phép pha trộn trong một loạt bảng tính. Thiết kế độc đáo của PETRO cho phép người xây dựng mô hình làm việc ở cấp ma trận để đạt tính linh hoạt tối đa. Điều này đơn giản hóa đáng kể quá trình học tập."))
    b.append(p("Sau khi xây dựng mô hình hoàn tất, hệ thống PETRO có thể được dùng để đọc các bảng tính, thực hiện chẩn đoán rồi tạo ma trận cho mô hình. Hệ thống bao gồm một quy trình chẩn đoán toàn diện để bảo đảm tính toàn vẹn của việc xây dựng mô hình. Nếu phát hiện sự cố, các thông báo chẩn đoán sẽ được tạo ra để giúp người xây dựng mô hình nhanh chóng giải quyết các vấn đề tiềm ẩn."))
    b.append(p("PETRO có các tiện ích để dễ dàng hiệu chỉnh các mô hình quy trình. Việc hiệu chỉnh có thể cần thiết, ví dụ, để cập nhật dữ liệu phân tích dầu thô hoặc thay đổi lợi suất quy trình do thay thế xúc tác."))
    b.append(p("Một trong những ưu điểm chính của PETRO là chuyên môn mô hình hóa được tích lũy qua nhiều năm ứng dụng thực tế tại các nhà máy lọc dầu. Chuyên môn này tạo ra các mô hình PETRO với những đặc điểm sau: • Độ chính xác cao • Chất lượng mô phỏng để áp dụng trên phạm vi vận hành rộng • Độ bền lâu • Dễ hiệu chỉnh để tính đến xúc tác mới, v.v. • Hội tụ nhanh • Tránh được các cực tiểu cục bộ. Thiết kế hệ thống hiện đại của PETRO, kết hợp với chuyên môn mô hình hóa, tạo ra lợi thế cạnh tranh."))
    b.append(p("<b>Kinh tế.</b> Lập kế hoạch nhà máy lọc dầu, đặc biệt là đánh giá nguyên liệu, là một quy trình kinh doanh then chốt trong ngành lọc dầu. Quyết định mua dầu thô hợp lý là rất quan trọng để duy trì năng lực cạnh tranh trong nền kinh tế toàn cầu ngày nay. Ngoài việc tăng đáng kể năng suất của bộ phận lập kế hoạch, độ chính xác mô hình hóa được nâng cao của PETRO có thể mang lại lợi ích tiềm năng trong khoảng 5–10 cents/barrel. Những lợi ích kinh tế bổ sung cũng thường được ghi nhận nhờ cải thiện lập kế hoạch dừng máy. Trong một ví dụ về lập kế hoạch dừng máy, hệ thống đa chu kỳ của PETRO đã mang lại khoản tiết kiệm ước tính khoảng $2 million."))
    b.append(p("<b>Lập kế hoạch và điều độ (lọc dầu), tiếp theo</b>"))
    b.append(p("<b>Các lắp đặt thương mại.</b> Hệ thống PETRO LP hiện được cấp phép tại 10 địa điểm. Hệ thống hiện được sử dụng tại Bắc Mỹ, châu Á và Trung Đông."))
    b.append(p("<b>Đại lý cấp phép.</b> Invensys Performance Solutions."))
    b.append(fig(6, F.fig_f156()))

    # ------------- Planning, blending and scheduling / aspenONE (p. 142)
    b.append(p("<b>Lập kế hoạch, pha trộn và điều độ</b>"))
    b.append(p("<b>Ứng dụng:</b> aspenONE Planning, Blending and Scheduling for Petroleum giúp cải thiện hiệu quả vận hành và tài chính tổng thể bằng cách tích hợp các quy trình lập kế hoạch (như đánh giá nguyên liệu, tối ưu hóa cơ cấu sản phẩm, thiết kế nhà máy và tối ưu hóa vận hành) và các quy trình điều độ (như điều độ dầu thô và nguyên liệu, vận hành thiết bị, pha trộn sản phẩm và vận chuyển sản phẩm) trong môi trường đơn người dùng hoặc đa người dùng."))
    b.append(p("Với toán học độc quyền và các kỹ thuật phi tuyến được phát triển bởi các học giả hàng đầu cùng các chuyên gia lĩnh vực của AspenTech, aspenONE Planning, Scheduling and Blending tận dụng thành tích đã được chứng minh và phong phú của ứng dụng mô hình hóa Aspen PIMS, được lắp đặt tại hơn 400 địa điểm trên toàn thế giới; cùng với ứng dụng điều độ thiết bị Aspen Orion. Việc tích hợp các ứng dụng chính, cùng với các ứng dụng và tùy chọn khác, cho phép giải quyết bốn hoạt động trọng yếu: lập kế hoạch cho nhà máy lọc dầu và nhà máy, điều độ cho nhà máy lọc dầu và nhà máy, lập kế hoạch và điều độ pha trộn, và kiểm soát cùng tối ưu hóa chất lượng pha trộn."))
    b.append(p("Bằng môi trường làm việc theo vai trò và hạ tầng CNTT thống nhất “lấy mô hình làm trung tâm”, aspenONE Planning, Scheduling and Blending có thể tích hợp liền mạch với các giải pháp aspenONE for Petroleum khác cho các lĩnh vực kinh doanh, chẳng hạn như aspenONE Plant Operations for Petroleum, cũng như với các quy trình kinh doanh như lập kế hoạch khu vực; cung ứng, phân phối và kinh doanh; và tiếp thị nhiên liệu."))
    b.append(p("<b>Lợi ích.</b>"))
    b.append(p("• Tăng lợi nhuận nhờ độ chính xác và tính linh hoạt của mô hình. Sử dụng các mô hình nhất quán cho các quy trình lập kế hoạch trọng yếu, gồm phân tích mô hình, lựa chọn dầu thô và nguyên liệu, lập kế hoạch sản xuất, lập kế hoạch vận hành và pha trộn."))
    b.append(p("• Giảm chi phí vận hành. Cải thiện sử dụng tài sản và đạt được điều chỉnh công suất tiện ích phù hợp, giảm tiện ích và giảm tổn thất."))
    b.append(p("• Tăng thông lượng và cải thiện quản lý hiệu suất. Dựa quyết định vào đo lường thực nghiệm và khả năng thấy rõ kế hoạch so với hiệu suất thực tế cùng các KPI quan trọng khác."))
    b.append(p("• Giá trị bền vững. Đạt được và duy trì giá trị thông qua việc dùng các mô hình quy trình chung và các phương pháp xác thực, hiệu chỉnh mô hình nhất quán, cũng như báo cáo tùy biến."))
    b.append(p("• Loại bỏ việc ra quyết định trong khủng hoảng. Dùng kỹ thuật tối ưu hóa để phát triển các công thức pha trộn được kích hoạt theo sự kiện trên toàn chu kỳ điều độ. Sử dụng Thư viện Mô hình Pha trộn AspenTech (ABML) phong phú làm nền tảng cho pha trộn tuyến tính và phi tuyến, các thuộc tính suy ra và phức hợp, cùng các hệ số tương tác."))
    b.append(p("<b>Đơn vị cấp phép.</b> Aspen Technology, Inc."))

    return "".join(b)


def body_en():
    b = []

    # ---------------- Planning and scheduling / NL Planner (pp. 138-139)
    b.append(p("<b>Planning and scheduling (olefins)</b>"))
    b.append(p("<b>Applications.</b> The Invensys nonlinear planning system, NL Planner, can be applied to provide economic decision support, such as feedstock evaluation and planning, as well as day-to-day guidance for olefins plant operations. The system, therefore, closes the traditional “gap” between planning and operations. In the past, planning systems were not accurate enough to provide daily guidance to plant operations. In olefins plants, as well as in a number of other important HPI facilities, this level of accuracy can only be achieved by a nonlinear system such as NL Planner."))
    b.append(p("<b>Strategy.</b> Although linear programming (LP)-based planning tools are widely used in the oil refining industry, they have found limited acceptance in ethylene plants and other process applications. NL Planner provides a unique ability to accurately model these highly nonlinear processes. Key system features are: • First-principles, equation-based modeling • Graphical user interface (GUI) for model building • Microsoft Excel interface for planners and schedulers."))
    b.append(p("These features, combined with fast system execution and sophisticated case management, enable a broad range of process facilities to improve their profitability. NL Planner is based on elements of Invensys' SimSci process simulation and nonlinear optimization technology. For ethylene plants, the full capability of the Spyro furnace yield program from Technip-Coflexip is included."))
    b.append(p("The system's proven technology, modern software architecture and intuitive GUI result in improved return on investment and reduced cost of ownership. These benefits are achieved through a shortened learning curve, faster application implementation, easier long-term maintenance, broader use of the applications and increased application life span."))
    b.append(p("Because of its unique open equation-based optimization, petrochemical plant operators can develop very accurate, credible models of their facilities for economic decision support. Key advantages of the nonlinear approach to planning and scheduling are: • Accurate over a broad operating range • Rigorous treatment of constraints • Full kinetic reactor models • Accurate utility calculations based on heat and material balances."))
    b.append(p("NL Planner can be used in the office for feedstock evaluation and production planning. It can also be used in the plant for daily optimization and to provide accurate yield projections for production scheduling."))
    b.append(p("<b>Economics.</b> Economics vary depending on the specific circumstances of each installation; however, benefits from these systems are typically found in the following areas: • Improved feedstock selection • Improved yield slate • Reduced utility consumption."))
    b.append(p("<b>Planning and scheduling (olefins), continued</b>"))
    b.append(p("For many olefins plants, feedstock and utility costs can be in the range of 70–80% of variable operating costs. By reducing these costs, NL Planner can provide potential benefits in the range of $5–15/ton of ethylene product, which can add up to millions of dollars per year in savings. These systems often pay for themselves in a few months."))
    b.append(p("<b>Commercial installations.</b> The Invensys NL Planner technology has been applied at four olefins sites."))
    b.append(p("<b>Licensor.</b> Invensys Performance Solutions."))
    b.append(fig(5, F.fig_f155()))

    # ----------------- Planning and scheduling / PETRO (pp. 140-141)
    b.append(p("<b>Planning and scheduling (refining)</b>"))
    b.append(p("<b>Applications.</b> PETRO is state-of-the-art software designed to enhance productivity of refinery planners. The system is unparalleled in terms of ease-of-use, speed and accuracy."))
    b.append(p("PETRO can be used for the full range of refinery planning applications. This includes feedstock evaluation, production planning and strategic planning. The robust solution algorithm not only allows more accuracy through use of very detailed process representations, but also facilitates uncertainty planning to account for a range of real world uncertainties from crude oil variations, market pricing/demand and reliability issues."))
    b.append(p("<b>Strategy.</b> The PETRO user interface enables planners to easily define, run and analyze cases without having to learn the details of the PETRO model. The interface facilitates both data input and output results. Model building in PETRO is done in a Microsoft Excel environment. Model builders use Excel spreadsheets to provide information about process units and blending operations in a series of spreadsheets. PETRO's unique design enables model builders to work at the matrix level for maximum flexibility. This greatly simplifies the learning process."))
    b.append(p("Once model building is complete, the PETRO system can be used to read the spreadsheets, perform diagnostics and then generate the matrix for the model. The system includes a comprehensive diagnostic procedure to ensure model building integrity. If a problem is found, diagnostics messages are created to enable the model builder to quickly resolve potential problems."))
    b.append(p("Facilities are included in PETRO to easily tune the process models. Tuning may be required, for example, to update crude oil assay data or change process yields as a result of catalyst replacement."))
    b.append(p("One of the key advantages of PETRO is the modeling expertise developed over many years of real world refinery applications. This expertise enables PETRO models with the following features: • Highly accurate • Simulation quality to apply over a broad operating range • Long lasting • Easily tuned to account for new catalysts, etc. • Rapid convergence • Avoids local optimums. PETRO's modern system design, combined with modeling expertise, produces a competitive edge."))
    b.append(p("<b>Economics.</b> Refinery planning, particularly feedstock evaluation, is a key business process in the refining industry. Proper crude oil purchase decisions are vital to remain competitive in today's global economy. In addition to providing a significant increase in planning department productivity, PETRO's increased modeling accuracy can yield potential benefits in the range of 5–10 cents/barrel. Additional economic benefits are also often realized through improved shutdown planning. In one shutdown planning example, PETRO's multiperiod system resulted in an estimated savings of approximately $2 million."))
    b.append(p("<b>Planning and scheduling (refining), continued</b>"))
    b.append(p("<b>Commercial installations.</b> The PETRO LP system is currently licensed at 10 locations. The system is currently used in North America, Asia and the Middle East."))
    b.append(p("<b>Licensing agent.</b> Invensys Performance Solutions."))
    b.append(fig(6, F.fig_f156()))

    # ------------- Planning, blending and scheduling / aspenONE (p. 142)
    b.append(p("<b>Planning, blending and scheduling</b>"))
    b.append(p("<b>Application:</b> aspenONE Planning, Blending and Scheduling for Petroleum helps improve overall operational and financial performance by integrating planning processes (such as feedstock evaluation, product slate optimization, plant design and operational optimization) and scheduling processes (such as crude and feedstock scheduling, unit operations, product blending and product shipping) in either single- or multiuser environments."))
    b.append(p("With proprietary mathematics and nonlinear techniques developed by leading academics and AspenTech's domain experts, aspenONE Planning, Scheduling and Blending utilizes the proven and extensive record of the Aspen PIMS modeling application, which is installed at over 400 sites worldwide; and the Aspen Orion unit scheduling application. The integration of the key applications, along with other applications and options, enables addressing four key activities: refinery and plant planning, refinery and plant scheduling, blend planning and scheduling, and blend quality control and optimization."))
    b.append(p("Using a role-based workflow environment and unified “model-centric” IT infrastructure, aspenONE Planning, Scheduling and Blending can integrate seamlessly with other aspenONE for Petroleum business area solutions such as aspenONE Plant Operations for Petroleum, as well as with business processes such as regional planning; supply, distribution and trading; and fuels marketing."))
    b.append(p("<b>Benefits.</b>"))
    b.append(p("• Increased profits through model accuracy and flexibility. Use consistent models of key planning work processes, including model analysis, crude and feedstock selection, production planning, operations planning and blending."))
    b.append(p("• Reduced operating costs. Improve asset utilization and achieve utility right-sizing, utilities reduction and loss reduction."))
    b.append(p("• Increased throughput and improved performance management. Base decision making on empirical measurement and visibility of plan versus actual performance and other critical KPIs."))
    b.append(p("• Sustained value. Achieve and sustain value through the use of common process models and consistent model validation and calibration methods, as well as custom reporting."))
    b.append(p("• Elimination of crisis decision making. Use optimization techniques to develop blend recipes that are event-driven across the scheduling horizon. Employ AspenTech's extensive Aspen Blend Model Library (ABML) as a basis for linear and nonlinear blending, derived and complex properties, and interaction coefficients."))
    b.append(p("<b>Licensor.</b> Aspen Technology, Inc."))

    return "".join(b)
