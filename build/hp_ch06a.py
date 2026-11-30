# -*- coding: utf-8 -*-
from hp_common import fig, note, p
import hpfig06 as F


def body_vi():
    b = []

    # -------------------------------------------- Energy management (PDF p. 55)
    b.append(p("<b>Quản lý năng lượng</b>"))
    b.append(p("Lợi ích. Việc triển khai Aspen Utilities để cải thiện thực hành quản lý năng "
               "lượng hiện nay đã được chứng minh là giúp người dùng giảm chi phí năng lượng tại "
               "địa điểm tới 5%, với thời gian thu hồi vốn luôn dưới một năm. Tiềm năng lợi ích "
               "của việc triển khai Hệ thống Quản lý và Tối ưu hóa Năng lượng dựa trên Aspen "
               "Utilities mang tính riêng biệt theo từng địa điểm và phụ thuộc vào nhiều thông "
               "số, ví dụ như mức độ phức tạp và quy mô địa điểm cũng như phạm vi triển khai. "
               "Năng lượng và môi trường là các yếu tố then chốt. Aspen Utilities có ba lĩnh "
               "vực ứng dụng chính:"))
    b.append(p("• Là hệ thống tư vấn vận hành trực tuyến cho người vận hành nhằm tối ưu hóa "
               "vận hành của nhà máy tiện ích"))
    b.append(p("• Là hệ thống tư vấn chiến thuật và chiến lược để cải thiện công tác lập "
               "kế hoạch nhà máy tiện ích, bao gồm đề xuất tiện ích, giao dịch CO2, giao dịch "
               "điện, lập lịch bảo trì cũng như đàm phán hợp đồng và phân tích đầu tư"))
    b.append(p("• Là hệ thống quản lý ‘Kế hoạch so với Thực tế’ dành cho người tiêu dùng tiện "
               "ích, cho phép theo dõi và đánh giá hiệu năng thực tế so với hiệu năng mục tiêu."))
    b.append(p("Aspen Utilities hỗ trợ:"))
    b.append(p("Vận hành nhà máy tối ưu bằng tối ưu hóa trực tuyến. Thông tin trực tuyến cập "
               "nhật là điều cần thiết để đảm bảo hành động đúng và tối ưu về chi phí trong suốt "
               "các sự cố của nhà máy. Dù kế hoạch sản xuất có thể được lập trước, trên thực tế "
               "vận hành nhà máy có thể thay đổi trong khoảng thời gian đó, khiến kế hoạch tối "
               "ưu trở nên vô hiệu."))
    b.append(p("Kế hoạch so với thực tế. Theo dõi việc sử dụng năng lượng và tiện ích theo kế "
               "hoạch so với thực tế là một phương pháp đã được thiết lập để cải tiến liên tục. "
               "Điều này cho phép người vận hành lập kế hoạch sản xuất hàng ngày và so sánh "
               "hiệu năng thực tế hằng ngày với kế hoạch, làm nổi bật các khu vực có độ lệch so "
               "với kế hoạch."))
    b.append(p("Dự báo nhu cầu. Để vận hành và quản lý hệ thống cung cấp tiện ích với chi phí "
               "thấp nhất cần có kiến thức về nhu cầu hiện tại và nhu cầu có thể xảy ra trong "
               "tương lai. Điều này giúp giảm thiểu việc dùng chế độ chờ nóng (ví dụ nồi hơi), "
               "xả hơi do công suất trực tuyến dư thừa và mất nguồn cung do thiếu chế độ dự "
               "phòng hoặc điều khiển."))
    b.append(p("Lập kế hoạch sản xuất tiện ích. Aspen Utilities dùng dự báo nhu cầu để đưa ra "
               "kế hoạch sản xuất tiện ích tối ưu trong các ràng buộc hiện có về tính sẵn sàng "
               "của thiết bị, phát thải và biểu giá khí và điện."))
    b.append(p("Giao dịch điện và nhiên liệu. Như một phần của chiến lược liên tục nhằm giảm "
               "chi phí tiện ích, ngành công nghiệp chế biến đã ngày càng đầu tư vào các nhà "
               "máy đồng phát. Các thị trường tiện ích toàn cầu đang được tự do hóa và mở ra "
               "cạnh tranh, mang đến cho ngành công nghiệp chế biến những lựa chọn mới để giảm "
               "chi phí tiện ích thông qua hợp đồng với các nhà cung cấp khác nhau và các loại "
               "hợp đồng cung cấp mới."))
    b.append(p("Đánh giá biểu giá và quản lý hợp đồng. Việc chọn đúng nhà cung cấp không đơn "
               "giản chỉ là chọn đơn giá tiện ích thấp nhất, vì hầu hết cấu trúc biểu giá đều "
               "gồm các khoản phí cầu lớn nhất và các khoản phạt nặng nếu vượt quá cầu lớn nhất "
               "đó. Vì vậy, nhiệm vụ lựa chọn biểu giá có thể rất tốn công mà vẫn không đảm bảo "
               "đã chọn được phương án tốt nhất."))
    b.append(p("Giám sát hiệu năng thiết bị tiện ích. Aspen Utilities có thể theo dõi hiệu năng "
               "thiết bị tiện ích để giúp tối ưu lịch vệ sinh và bảo trì, đồng thời đưa ra dấu "
               "hiệu sớm về các vấn đề tiềm ẩn. Ví dụ, hiệu suất nồi hơi và tua-bin khí có thể "
               "được theo dõi để đảm bảo vận hành tiện ích tối ưu."))
    b.append(p("Giám sát, quản lý và giao dịch phát thải. Aspen Utilities có thể cung cấp dự "
               "báo và báo cáo phát thải CO2 và SOx, và có thể được tích hợp với các mô hình "
               "dự báo NOx."))
    b.append(p("Kế toán chi phí. Aspen Utilities có thể cung cấp đánh giá chính xác hơn về phân "
               "bổ chi phí tiện ích. Hệ thống có thể được cấu hình để cung cấp chi phí tiện ích "
               "thời gian thực và sự thay đổi chi phí sẽ xảy ra nếu giảm hoặc tăng sử dụng tiện "
               "ích."))
    b.append(p("Lập kế hoạch đầu tư. Aspen Utilities có thể được dùng để đánh giá các phương "
               "án thiết kế cho thiết bị tiện ích mới và các cải tiến đối với thiết bị hiện có "
               "nhằm xác định khoản đầu tư có lợi nhất."))
    b.append(p("Đơn vị cấp phép. Aspen Technology, Inc."))
    b.append(note("<b>Ghi chú về nguồn.</b> Bản trích xuất gãy các từ ‘opti-mize’, ‘consump-tion’ "
                  "và ‘invest-ment’ giữa chừng; trang in cho thấy các từ viết liền, nên được nối "
                  "lại. Lỗi chính tả ‘Gllobal utilities markets’ trong bản Anh được giữ nguyên. "
                  "Các ký hiệu CO2, SOx và NOx được giữ theo bản in."))

    # -------------------------------------------- Energy management (PDF pp. 56-57)
    b.append(p("<b>Quản lý năng lượng</b>"))
    b.append(p("Ứng dụng. Hệ thống hơi, nhiên liệu và điện đại diện cho một phần lớn nhưng cần "
               "thiết của chi phí vận hành tại hầu hết các nhà máy lọc dầu, nhà máy hóa chất và "
               "các cơ sở công nghiệp lớn khác. Các hệ thống này nổi tiếng là khó quản lý, với "
               "nhiều dặm đường ống lớn trải rộng khắp các nhà máy tiện ích, nhà máy quy trình "
               "và khu vực ngoài ranh giới. Sự rối loạn của hệ thống năng lượng có thể gây dừng "
               "sản xuất các nhà máy quy trình riêng lẻ, thậm chí toàn bộ cơ sở. Những thay đổi "
               "thiết kế hệ thống năng lượng cho các nhà máy quy trình mới hoặc được cải tiến "
               "thường không được xây dựng với chi phí vốn thấp nhất và hiệu suất năng lượng "
               "tốt nhất. Việc hạch toán sản xuất và sử dụng năng lượng rất khó khăn do tính "
               "phức tạp của hệ thống và công cụ đo lường kém, dẫn đến nhiều lãng phí. Sự lãng "
               "phí này không chỉ là chi phí năng lượng lớn mà còn là năng lực bị bỏ phí, có thể "
               "đáp ứng toàn bộ hoặc một phần nhu cầu mới của các nhà máy quy trình. Visual MESA "
               "giải quyết các vấn đề nêu trên nhằm giảm chi phí vận hành và nâng cao hiệu suất."))
    b.append(p("Chiến lược. Việc sử dụng Visual MESA làm tăng hiệu suất năng lượng, giảm chi "
               "phí vận hành và giúp hệ thống dễ bảo dưỡng hơn thông qua các công việc sau:"))
    b.append(p("• Tối ưu hóa"))
    b.append(p("• Tư vấn cách làm tốt nhất với những gì đang có mà vẫn nằm trong các ràng buộc "
               "vận hành thực tế"))
    b.append(p("• Được tùy biến theo từng địa điểm để không đưa ra các động tác không khả thi "
               "hoặc không an toàn"))
    b.append(p("• Có sẵn ở cả chế độ vòng hở lẫn vòng kín"))
    b.append(p("• Giám sát"))
    b.append(p("• Cung cấp khả năng truy cập và giám sát dễ dàng dữ liệu, chất lượng dữ liệu "
               "và các thay đổi trong hệ thống"))
    b.append(p("• Có tính năng cảnh báo để thu hút sự chú ý vào những thay đổi quan trọng trong "
               "hệ thống"))
    b.append(p("• Lập kế hoạch ‘Điều gì nếu?’"))
    b.append(p("• Cho phép lập kế hoạch và nghiên cứu các phương án để vận hành hiệu quả hơn "
               "với chi phí thấp hơn"))
    b.append(p("• Kiểm toán và hạch toán"))
    b.append(p("• Giúp tìm và loại bỏ việc sử dụng hơi lãng phí"))
    b.append(p("• Cải thiện chất lượng dữ liệu"))
    b.append(p("Tính năng chính."))
    b.append(p("• Visual MESA kết hợp Microsoft Visio, Microsoft Excel và chương trình MESA "
               "(MESA Company, Whitney, Texas) thành một hệ thống quản lý hơi được thiết kế để "
               "mô hình hóa hơi, BFW, nước ngưng, nhiên liệu và hệ thống điện. Đây là chương "
               "trình trực tuyến sử dụng dữ liệu trực tiếp hoặc dữ liệu lịch sử."))
    b.append(p("• Các biểu tượng hướng đối tượng đại diện từng thành phần được nối với nhau "
               "trên một loạt bản vẽ phân cấp, giúp sử dụng mô hình dễ dàng. Các biểu tượng "
               "chứa toàn bộ dữ liệu mô tả hiệu năng của một thành phần. Bản vẽ và dữ liệu nằm "
               "trong một cơ sở dữ liệu, làm giảm độ khó khi thay đổi và hiểu mô hình trong "
               "suốt thời gian địa điểm thay đổi."))
    b.append(p("• Visual MESA tạo các báo cáo tích hợp và tùy chỉnh trong Excel, cung cấp cách "
               "xem dữ liệu trong mô hình đơn giản và súc tích. Các báo cáo dễ dùng, có nhiều "
               "khả năng như tương tác với Visio và dễ chia sẻ. Nelson &amp; Roseme, Inc. cung "
               "cấp hỗ trợ quản lý năng lượng liên tục sau khi Visual MESA được lắp đặt."))
    b.append(p("Kinh tế. Visual MESA có thể tạo ra hơn $2 triệu mỗi năm lợi nhuận cải thiện tại "
               "một nhà máy lọc dầu điển hình công suất 200,000 bpd."))
    b.append(p("Các lắp đặt thương mại. Visual MESA được lắp đặt tại hơn 30 địa điểm ở Bắc và "
               "Nam Mỹ, Châu Âu và Châu Á, gồm các nhà máy lọc dầu, các khu liên hợp lớn "
               "lọc dầu/hóa chất, nhà máy hóa chất và một nhà máy kết hợp tách không khí và "
               "đồng phát."))
    b.append(p("Đơn vị cấp phép. Nelson &amp; Roseme, Inc."))
    b.append(fig(1, F.fig_f061()))
    b.append(note("<b>Ghi chú về nguồn.</b> Ký tự dùng riêng thay cho ký hiệu danh sách trước "
                  "‘Optimization’, ‘Monitoring’, ‘What If?’ planning và ‘Auditing and "
                  "Accounting’ được thay bằng dấu đầu dòng thông thường. Mục thứ ba của "
                  "‘Key features.’ bị gãy sang trang 57 sau chữ ‘Excel that’ với dấu ‘Continued "
                  "▼’; hai phần được nối lại thành một đoạn. Tiêu đề chạy ‘Energy management, "
                  "continued’ ở cuối trang 57 là tiêu đề tiếp nối của bản in."))

    # -------------------------------------------- Environmental monitoring (p. 58)
    b.append(p("<b>Giám sát môi trường</b>"))
    b.append(p("Ứng dụng. Hệ thống Kiểm soát Phát thải Thời gian thực (RT-ECOS) là một sản "
               "phần mềm dựa trên Hệ thống Giám sát Phát thải Liên tục (CEMS) và Hệ thống Giám "
               "sát Phát thải Dự báo (PEMS), với mô hình phân tán tích hợp sẵn, cung cấp hệ "
               "thống giám sát phát thải công nghệ cao cho các nhà máy lọc dầu."))
    b.append(p("Chiến lược. RT-ECOS gồm nhiều mô-đun phần mềm cung cấp các chức năng như cấu "
               "hình hệ thống giám sát, báo cáo phát thải và sự kiện, cùng phần mềm engine giám "
               "sát, dựa trên kiến trúc hệ thống hiệu năng cao và bền vững."))
    b.append(p("Kinh tế. RT-ECOS cung cấp dữ liệu đầu vào cho công nghệ lập lịch FORWARD dưới "
               "dạng các ràng buộc môi trường."))
    b.append(p("Các lắp đặt thương mại. Nhà máy lọc dầu tại Tây Âu."))
    b.append(p("Đơn vị cấp phép. Technip Italy, Anonima Petroli Italiana SpA (API)."))
    b.append(fig(2, F.fig_f062()))
    b.append(note("<b>Ghi chú về nguồn.</b> Các nhãn trong sơ đồ trang 58 được thể hiện trong "
                  "hình 2, kể cả cách viết ‘ExprotDataSystem’, ‘DispersionSimuator’ và "
                  "‘BollabyMassFlow’ theo bản in. Dòng ‘CLICK HERE to e-mail for more "
                  "information’ là dải nhà tài trợ của trang web, không phải nội dung sổ tay, "
                  "nên được ghi chú thay vì dịch."))

    # -------------------------------------------- Ethylene oxide (PDF p. 59)
    b.append(p("<b>Ethylene oxide</b>"))
    b.append(p("Ứng dụng. Ethylene oxide (EO) được sản xuất bằng cách cho ethylene (dư) phản "
               "ứng với oxygen (gần điểm cháy) trên xúc tác và có mặt của chất điều hòa. Nồng "
               "độ điều hòa tối ưu thay đổi trong suốt vòng đời của xúc tác. Ethylene chưa phản "
               "ứng được thu hồi và tuần hoàn lại. Phản ứng cũng tạo CO2 như một sản phẩm phụ, "
               "phải được xả bằng cách đưa một phần dòng tuần hoàn qua khu vực loại bỏ CO2."))
    b.append(p("Ứng dụng này của EO APC tối ưu hóa vận hành lò phản ứng bằng cách điều khiển "
               "nồng độ ethylene và CO2 trong vòng tuần hoàn, độ chuyển hóa qua lò phản ứng "
               "(đồng thời giữ khoảng cách an toàn với điểm cháy), và lưu lượng điều hòa tối ưu "
               "để đạt chọn lọc tối ưu trong suốt vòng đời xúc tác."))
    b.append(p("Chiến lược điều khiển. Độ chuyển hóa của lò phản ứng và nồng độ ethylene trong "
               "vòng được điều khiển bởi các APC điều chỉnh tốc độ cấp oxygen và nhiệt độ lò "
               "phản ứng (thông qua tốc độ loại nhiệt của lò). Các APC cho việc loại bỏ CO2 "
               "điều chỉnh lưu lượng khí vào khu vực loại bỏ CO2 và nồng độ chất hấp thụ để "
               "giảm nồng độ CO2 trong khí tuần hoàn. Phần mềm phân tích dữ liệu được dùng để "
               "giám sát và khai thác tốt nhất các máy phân tích trực tuyến dùng để tính nồng "
               "độ điều hòa trong khí tuần hoàn."))
    b.append(p("Các đồ thị dài hạn về độ chọn lọc và nồng độ điều hòa cho phép người vận hành "
               "ra quyết định sáng suốt hơn về cách tối ưu xúc tác. Các APC bổ sung trên các "
               "đơn vị tách và tinh chế EO ngăn nồng độ EO quá cao trong khí tuần hoàn, cải "
               "thiện độ tinh khiết sản phẩm và giảm sử dụng hơi cùng tiện ích. Tất cả các ứng "
               "dụng này được xây dựng trong DCS, loại bỏ nhu cầu phần cứng DCS hoặc máy tính "
               "bổ sung."))
    b.append(p("Kinh tế. Một cuộc kiểm toán sau dự án cho thấy tuổi thọ xúc tác tăng lên ít nhất "
               "sáu tháng (25%), riêng điều này đã mang lại thời gian thu hồi vốn dưới một năm."))
    b.append(p("Các lắp đặt thương mại. Điều khiển được lắp đặt tại một địa điểm."))
    b.append(p("Nhà phát triển/Đơn vị cấp phép. C. F. Picou Associates, Inc., một công ty liên "
               "kết của GE Automation Services."))
    b.append(fig(3, F.fig_f063()))
    b.append(note("<b>Ghi chú về nguồn.</b> Trang in cho thấy nhãn ‘Mixer’ và ‘Steam’ nằm riêng "
                  "biệt trong sơ đồ, nhưng bản trích xuất ghép thành ‘Mixer Steam’; các nhãn "
                  "được tách theo trang in trong hình 3. Các khối ‘APC’, dòng ‘Recycle’ và dòng "
                  "‘EO separation’ cũng được thể hiện trong hình 3."))

    return "".join(b)


def body_en():
    b = []

    # -------------------------------------------- Energy management (PDF p. 55)
    b.append(p("<b>Energy management</b>"))
    b.append(p("Benefits. Implementing Aspen Utilities to improve on the current practice of "
               "Energy Management has been proven to enable users to reduce site energy costs "
               "by up to 5%, with a project payback time of always less than one year. The "
               "benefit potential of implementing an Aspen Utilities-based Energy Management "
               "and Optimization System is site specific and depends on several parameters, "
               "e.g., site complexity and size as well as the implementation scope. Energy and "
               "environment are key elements. Aspen Utilities has three main application areas:"))
    b.append(p("• As an online operational advice system for the operators to optimize the "
               "utilities plant operation"))
    b.append(p("• As a tactical and strategic advice system to improve on utilities plant "
               "planning including utilities nomination, CO2 trading, power trading, "
               "maintenance scheduling, as well as contract negotiations and investment "
               "analysis"))
    b.append(p("• As a ‘Plan versus Actual’ management system for utilities consumers to allow "
               "tracking and evaluating actual performance compared to target performance."))
    b.append(p("Aspen Utilities supports:"))
    b.append(p("Optimal plant operation using online optimization. Up-to-date online "
               "information is essential to ensure the right and cost-optimized action "
               "throughout plant upsets. While a production plan may be developed in advance, "
               "in practice plant operations may change within that period thereby "
               "invalidating the optimum plan."))
    b.append(p("Plan vs. actual. Tracking of planned energy and utility usage versus actual is "
               "a well-established methodology for continuous improvement. This allows the "
               "operator to develop a daily production plan and to compare the actual daily "
               "performance with the plan, which highlights areas where there were deviations "
               "from the plan."))
    b.append(p("Demand forecasting. To operate and manage the utilities supply system at the "
               "lowest cost requires knowledge of current and likely future demands. This "
               "helps to minimize use of hot standby (e.g., boilers), steam venting due to "
               "excess online capacity and loss of supply due to insufficient standby or "
               "control."))
    b.append(p("Utilities production planning. Aspen Utilities uses the demand forecast to "
               "provide an optimum utilities production plan within existing constraints of "
               "equipment availability, emissions, and available gas and electricity tariffs."))
    b.append(p("Power and fuel trading. As part of an on-going strategy to reduce utilities "
               "cost, the process industry has increasingly invested in cogeneration plants. "
               "Gllobal utilities markets are becoming deregulated and opening up to "
               "competition, giving the process industry new options to reduce utilities costs "
               "by contracting with different suppliers and through new types of supply "
               "contracts."))
    b.append(p("Tariff evaluation and contract management. Making the right supplier choice is "
               "not simply a case of choosing the lowest unit cost of utility as most tariff "
               "structures include elements of maximum demand charges and punitive penalties "
               "if this maximum demand is exceeded. Thus, the task of tariff selection can be "
               "very labor intensive without any guarantee that the best option has been "
               "selected."))
    b.append(p("Utilities equipment performance monitoring. Aspen Utilities can track "
               "utilities equipment performance to help optimize its cleaning and maintenance "
               "schedules and provide early indications of potential issues. For example, "
               "boiler and gas turbine efficiency can be tracked to ensure optimal utilities "
               "operations."))
    b.append(p("Emissions monitoring, management and trading. Aspen Utilities can provide "
               "emissions prediction and reporting for CO2 and SOx, and can be integrated with "
               "predictive NOx models."))
    b.append(p("Cost accounting. Aspen Utilities can provide a more accurate assessment of "
               "utilities cost allocation. It can be configured to provide real-time utility "
               "costs and change in cost that would occur given reduced or increased use of "
               "utilities."))
    b.append(p("Investment planning. Aspen Utilities can be used to evaluate design options "
               "for new utilities equipment and modifications of existing equipment to "
               "identify the most beneficial investment"))
    b.append(p("Licensor. Aspen Technology, Inc."))
    b.append(note("<b>Source note.</b> The extraction splits ‘optimize’, ‘consumption’ and "
                  "‘investment’ mid-word; the printed page shows continuous words, so they "
                  "are rejoined here. The printed typo ‘Gllobal utilities markets’ is retained. "
                  "The CO2, SOx and NOx notations are kept as printed."))

    # -------------------------------------------- Energy management (PDF pp. 56-57)
    b.append(p("<b>Energy management</b>"))
    b.append(p("Application. Steam, fuel and power systems represent a large but necessary "
               "portion of the operating expense of most oil refineries, chemical plants and "
               "other large industrial plants. They are notoriously difficult to manage, with "
               "many miles of large piping spread over utility and process plants and offplot "
               "areas. Energy system upsets can cause shutdowns of individual process plants "
               "and even whole facilities. Energy system design changes for new or modified "
               "process plants are frequently not built at the least capital cost and best "
               "energy efficiency. Accounting for energy production and use is difficult "
               "because of system complexity and poor metering, and leads to large amounts of "
               "waste. This waste is not only a large energy cost, it is also wasted capacity "
               "that could supply all or part of the new demand for new process plants. Visual "
               "MESA addresses the above issues to reduce operating costs and improve "
               "efficiency."))
    b.append(p("Strategy. Use of Visual MESA increases energy efficiency, reduces operating "
               "costs, and makes the system easier to service and maintain by performing the "
               "following:"))
    b.append(p("• Optimization"))
    b.append(p("• Advises on how to perform the best with what you have while remaining within "
               "actual operating constraints"))
    b.append(p("• Customized to the site so no infeasible or unsafe moves are recommended"))
    b.append(p("• Available in either open- or closed-loop modes"))
    b.append(p("• Monitoring"))
    b.append(p("• Provides the capability to easily access and monitor data, data quality, and "
               "changes within the system"))
    b.append(p("• Offers alerting features to bring attention to important changes in the "
               "system"))
    b.append(p("• ‘What If?’ planning"))
    b.append(p("• Allows planning and studying alternatives for operating more efficiently and "
               "at less cost"))
    b.append(p("• Auditing and Accounting"))
    b.append(p("• Helps find and eliminate wasteful steam use"))
    b.append(p("• Improves data quality"))
    b.append(p("Key features."))
    b.append(p("• Visual MESA combines Microsoft Visio, Microsoft Excel and the MESA program "
               "(MESA Company, Whitney, Texas) into a steam management system designed to "
               "model steam, BFW, condensate, fuel and electrical systems. It is an online "
               "program that utilizes live or historical data."))
    b.append(p("• Object-oriented icons that represent each component are connected together "
               "on a series of hierarchical drawings that allow the model to be used easily. "
               "The icons contain all of the data that describe a component’s performance. The "
               "drawings and the data are in one database that reduces the difficulty of "
               "changing and understanding the model as the site changes over time."))
    b.append(p("• Visual MESA generates built-in and custom reports in Excel that provide a "
               "simple and concise alternative to viewing the data in the model. Reports are "
               "easy to use, have numerous capabilities, such as interactive capability with "
               "Visio, and are easy to share. Nelson &amp; Roseme, Inc., offers continuing "
               "energy management support after Visual MESA is installed."))
    b.append(p("Economics. Visual MESA can generate more than $2 million per year of improved "
               "profitability in a typical 200,000 bpd oil refinery."))
    b.append(p("Commercial installations. Visual MESA is installed at more than 30 sites in "
               "North and South America, Europe and Asia, including oil refineries, large "
               "combined refinery/chemical sites, chemical plants and a combination air "
               "separation and cogeneration plant."))
    b.append(p("Licensor. Nelson &amp; Roseme, Inc."))
    b.append(fig(1, F.fig_f061()))
    b.append(note("<b>Source note.</b> The private-use glyph used as a list marker before "
                  "‘Optimization’, ‘Monitoring’, ‘What If?’ planning and ‘Auditing and "
                  "Accounting’ is shown as a regular bullet. The third ‘Key features.’ item "
                  "breaks across pages after ‘Excel that’ with a ‘Continued ▼’ mark; the two "
                  "parts are joined into one paragraph here. The running head ‘Energy "
                  "management, continued’ at the foot of p. 57 is a continuation marker."))

    # -------------------------------------------- Environmental monitoring (p. 58)
    b.append(p("<b>Environmental monitoring</b>"))
    b.append(p("Application. The Real-Time Emission Control System (RT-ECOS) is a software "
               "product based on Continuous Emissions Monitoring Systems (CEMS) and Predictive "
               "Emission Monitoring System (PEMS) that, with a built-in dispersion model, "
               "provides a high-technology emissions monitoring system for refineries."))
    b.append(p("Strategy. RT-ECOS is composed of several software modules providing "
               "functionalities such as monitoring system configuration, emission and event "
               "reporting, and monitoring engine software, based on high-performance and "
               "robust system architecture."))
    b.append(p("Economics. RT-ECOS provides input to the FORWARD scheduling technology in "
               "terms of environmental constraints."))
    b.append(p("Commercial installations. Refinery in Western Europe."))
    b.append(p("Licensor. Technip Italy, Anonima Petroli Italiana SpA (API)."))
    b.append(fig(2, F.fig_f062()))
    b.append(note("<b>Source note.</b> The labels inside the diagram on p. 58 are represented "
                  "in Figure 2, including the printed spellings ‘ExprotDataSystem’, "
                  "‘DispersionSimuator’ and ‘BollabyMassFlow’. The line ‘CLICK HERE to e-mail "
                  "for more information’ is web-site sponsor chrome, not handbook prose, so "
                  "it is noted rather than translated."))

    # -------------------------------------------- Ethylene oxide (PDF p. 59)
    b.append(p("<b>Ethylene oxide</b>"))
    b.append(p("Application. Ethylene oxide (EO) is produced by reacting ethylene (in excess) "
               "with oxygen (near its flame point), over a catalyst and in the presence of a "
               "moderator. The optimum moderator concentration changes over the life of the "
               "catalyst. Unreacted ethylene is recovered and recycled. The reaction also "
               "produces CO2 as a byproduct, which must be purged by sending a portion of the "
               "recycle stream through a CO2 removal section."))
    b.append(p("This EO APC application optimizes reactor operation by controlling the "
               "concentration of ethylene and CO2 in the recycle loop, conversion across the "
               "reactor (while maintaining a safe distance from the flame point), and the "
               "optimum moderator flow to achieve optimum selectivity over the catalyst life."))
    b.append(p("Control strategy. Reactor conversion and ethylene loop concentration are "
               "controlled by APCs that adjust the oxygen feed rate and the reactor "
               "temperature (via the reactor heat removal rate). APCs for CO2 removal regulate "
               "gas flow into the CO2 removal section and the concentration of the absorbent "
               "to minimize CO2 concentration in the loop gas. Data analysis software is used "
               "to monitor and make best use of the online analyzers used to calculate "
               "moderator concentration in the loop gas."))
    b.append(p("Long-term plots of the selectivity and moderator concentrations allow the "
               "operator to make more informed decisions about how to optimize the catalyst. "
               "Additional APCs on the EO separation and purification units prevent excessive "
               "EO concentrations in the recycle gas, improve product purity, and reduce steam "
               "and utility usage. All of these applications are built into the DCS, "
               "eliminating need for additional DCS or computer hardware."))
    b.append(p("Economics. A post-project audit indicated an increased catalyst life of at "
               "least six months (25%), which alone provides a payback of less than one year."))
    b.append(p("Commercial installations. Controls installed at one site."))
    b.append(p("Developer/Licensor. C. F. Picou Associates, Inc., an affiliate of GE "
               "Automation Services."))
    b.append(fig(3, F.fig_f063()))
    b.append(note("<b>Source note.</b> The printed diagram shows ‘Mixer’ and ‘Steam’ as "
                  "separate labels, while the extraction joins them as ‘Mixer Steam’; the "
                  "labels are separated according to the printed page in Figure 3. The ‘APC’ "
                  "blocks, ‘Recycle’ line and ‘EO separation’ line are also represented in "
                  "Figure 3."))

    return "".join(b)
