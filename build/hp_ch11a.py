# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 11 (PDF pp. 94-99).

Printed entries: "Laboratory data entry and management" (with its continued
portion), "Linear alkyl benzene", "LPG plant" (with its continued portion) and
"Lube oil plant".  The three figures are simplified vector redrawings, not
facsimiles of the printed photo and process diagrams.
"""
from hp_common import fig, note, p

import hpfig11 as F


def body_vi():
    b = []

    # ------------------------- Laboratory data entry and management (p. 94)
    b.append(p("<b>Nhập và quản lý dữ liệu phòng thí nghiệm</b>"))
    b.append(p("Ứng dụng. Giải pháp cung cấp việc nhập mẫu phòng thí nghiệm, lập lịch, ghi nhận kết quả và phân phối kết quả phòng thí nghiệm trực tiếp đến lịch sử dữ liệu thời gian thực hoặc DCS. Trong giải pháp phòng thí nghiệm, các mẫu được theo dõi qua một chu kỳ sự kiện điển hình dẫn từ việc lập lịch mẫu đến xem các kết quả đã ghi nhận."))
    b.append(p("Chiến lược. Giải pháp Resolution cho Nhập và quản lý dữ liệu phòng thí nghiệm cung cấp các chức năng sau: • Quản lý cấu hình dữ liệu phòng thí nghiệm • Quản lý kế hoạch lấy mẫu • Xử lý hàng đợi công việc lấy mẫu • Phát hành và phê duyệt sản phẩm. Vì giải pháp này được xây dựng từ các thành phần chuẩn của RESOLUTION, nó có thể được điều chỉnh để phù hợp với mọi yêu cầu kinh doanh cụ thể."))
    b.append(p("Quản lý kế hoạch lấy mẫu: Việc quản lý kế hoạch lấy mẫu cho phép người dùng tạo, sửa đổi và lập lịch các kế hoạch lấy mẫu. Các chức năng này gồm: • Tạo kế hoạch lấy mẫu • Lập lịch lấy mẫu • Lập/điều chỉnh mẫu • Lập/tạo mẫu ad hoc."))
    b.append(p("Xử lý hàng đợi công việc lấy mẫu: Các chức năng và nhiệm vụ lấy mẫu cùng xử lý mẫu trong phòng thí nghiệm đều được quản lý qua hệ thống nhắn tin và luồng công việc của Relayer. Mỗi khi một hành động được thực hiện, Relayer tự động xếp lịch cho nhiệm vụ tiếp theo cần thực hiện. Vì đây là luồng công việc có thể thích ứng, nó có thể được sửa đổi cho phù hợp với mọi yêu cầu. Thường thì gồm các nhiệm vụ sau: • Thu thập mẫu, người vận hành có thể trả lời bằng chấp nhận, sửa đổi hoặc hủy • Mẫu đã chuyển, chờ nhận, cho biết mẫu đang chờ trong phòng thí nghiệm để phân tích • Đã nhận, đang thử nghiệm, kỹ thuật viên có thể nhập kết quả, chuyển hướng đến . . ., giữ lại, hủy, công bố kết quả hoặc kết thúc mẫu."))
    b.append(p("Phát hành và phê duyệt sản phẩm: Để cấp giấy chứng nhận phân tích, các kết quả cần được xác nhận. Bước này được gọi là Product Release Builder. Khi đủ kết quả đã được nhập và xác nhận, người dùng có thể bắt đầu biên soạn một nhóm kết quả đã được phê duyệt để phát hành sản phẩm."))
    b.append(p("Quản lý dữ liệu phòng thí nghiệm là một phần của bộ ứng dụng teh RESOLUTION, vốn là tầng teh Operations Business Strategy trong giải pháp ba tầng của Matrkon cho Integrated Industrial Intelligence—MI3."))
    b.append(p("Lợi ích. Hệ thống RESOLUTION cho Nhập và quản lý dữ liệu phòng thí nghiệm tập trung vào một trong các yêu cầu chính của phòng thí nghiệm, là cung cấp hiệu quả kết quả phân tích kịp thời cho nhân viên vận hành. Luồng công việc có thể được điều chỉnh theo bất kỳ quy trình yêu cầu nào. Tiếp theo ▼"))

    # -------------------------------------------- continued (PDF p. 95)
    b.append(p("<b>Nhập và quản lý dữ liệu phòng thí nghiệm, tiếp theo</b>"))
    b.append(p("Kết quả tích hợp trực tiếp với dữ liệu đo lường, quy cách và chất lượng sản phẩm."))
    b.append(p("Các lắp đặt thương mại. Các mô-đun Quản lý dữ liệu phòng thí nghiệm RESOLUTION đã được lắp đặt tại 15 địa điểm."))
    b.append(p("Đơn vị cấp phép. Matrikon International, Inc."))
    b.append(fig(1, F.fig_f111()))

    # ------------------------------- Linear alkyl benzene (PDF p. 96)
    b.append(p("<b>Alkyl benzen tuyến tính</b>"))
    b.append(p("Ứng dụng. Việc áp dụng điều khiển ràng buộc đa biến DMCplus của Aspen Technology và tối ưu hóa thời gian thực chặt chẽ bằng Aspen Plus Optimizer cho các đơn vị alkyl benzen tuyến tính (LAB) mang lại năng suất và thông lượng cao hơn, sử dụng chất xúc tối ưu, giảm tổn thất nguyên liệu và cải thiện tách. Các bộ điều khiển đạt được những lợi ích này bằng cách liên tục đẩy thiết bị và vận hành thiết bị đồng thời tại các ràng buộc của thiết bị và quy trình."))
    b.append(p("Lợi ích của hệ thống tối ưu hóa đạt được bằng cách xác định tập ràng buộc quy trình có lợi nhất cho thiết bị và các bộ điều khiển DMCplus. Hệ thống Aspen Plus Optimizer tính toán chính xác ảnh hưởng của vận hành hiện tại lên vận hành nhà máy trong tương lai (ảnh hưởng của sự suy giảm hoạt tính chất xúc tác) và tối ưu hóa nhà máy để tối đa hóa lợi nhuận trong một khoảng thời gian nhằm sử dụng tốt nhất chất xúc tác của reactor."))
    b.append(p("Chiến lược. Các bộ điều khiển DMCplus riêng biệt được cấu hình cho đoạn reactor dehydrogenation và đoạn tách phía sau. Bộ điều khiển reactor dehydrogenation điều khiển độ chuyển hóa của reactor và tốc độ tuần hoàn hydro, tối đa hóa thông lượng đồng thời tuân thủ mọi ràng buộc của thiết bị, chẳng hạn như giới hạn lò gia nhiệt. Bộ điều khiển tách phía sau được thiết kế để tối đa hóa thông lượng, giảm thiểu LAB trong dòng paraffin tuần hoàn và tổn thất LAB trong các dòng xả, đồng thời duy trì quy cách sản phẩm và tuân thủ mọi ràng buộc của thiết bị."))
    b.append(p("Hệ thống Aspen Plus Optimizer thường bao trùm toàn bộ thiết bị. Mô hình tối ưu hóa dùng các mô hình động học chặt chẽ của các reactor, sự suy giảm hoạt tính chất xúc tác dehydrogenation và thiết bị quy trình liên quan để tính các mục tiêu tối ưu nhằm tối đa hóa lợi nhuận. Sự suy giảm hoạt tính chất xúc tác của reactor dehydrogenation mang lại nhiều cơ hội tối ưu hóa cho hệ thống Aspen Plus Optimizer khai thác. Tốc độ suy giảm hoạt tính được xác định bởi vận hành reactor (tức là thành phần reactor, mức độ nghiêm khắc). Khi hoạt tính reactor giảm, độ chọn lọc của reactor cũng thay đổi."))
    b.append(p("Hệ thống tối ưu hóa mô phỏng toàn bộ vòng đời chất xúc tác (từ đầu đến cuối chu kỳ chất xúc tác), tính đến thay đổi hoạt tính và độ chọn lọc của reactor dựa trên thay đổi vận hành của các đơn vị quy trình. Aspen Plus Optimizer tối đa hóa lợi nhuận của thiết bị trong toàn bộ vòng đời chất xúc tác. Hệ thống xác định vận hành tốt nhất hiện tại và chiếu một đường chạy tốt nhất cho tương lai. Hệ thống có thể tối ưu hóa thời gian chạy của chất xúc tác trong các giới hạn do vận hành đặt ra, hoặc thời gian chạy có thể được thiết lập. Mô-đun tối ưu hóa “tự duy trì” ở chỗ nó tự động cập nhật các thông số chính của mô hình trực tuyến, nhờ đó duy trì mô hình quy trình chính xác."))
    b.append(p("Kinh tế. Lợi ích gồm năng suất cải thiện, tiết kiệm năng lượng, tăng công suất và sử dụng chất xúc tác tối ưu. Thời gian thu hồi vốn sáu tháng đã đạt được cho cả các bộ điều khiển DMCplus và hệ thống tối ưu hóa Aspen Plus Optimizer."))
    b.append(p("Các lắp đặt thương mại. AspenTech đã triển khai hai hệ thống điều khiển và tối ưu hóa LAB, và một ứng dụng điều khiển khác đang được tiến hành."))
    b.append(p("Đơn vị cấp phép. Aspen Technology, Inc."))

    # ------------------------------------------------ LPG plant (p. 97)
    b.append(p("<b>Nhà máy LPG</b>"))
    b.append(p("Ứng dụng. Điều khiển quy trình tiên tiến của IntellOpt cho nhà máy LPG dựa trên Bộ điều khiển Dự báo Đa biến GMAXC™ nhằm tối đa hóa các mục tiêu chất lượng và kinh tế đồng thời tuân thủ các giới hạn an toàn/thiết bị."))
    b.append(p("Chiến lược. Các chiến lược điều khiển chính là: • Chất lượng sản phẩm: Duy trì chất lượng sản phẩm LPG theo tỷ lệ C3/C4, tạp chất C2, tạp chất C5 và RVP. • Tối đa hóa năng suất: Tối đa hóa thu hồi butane từ khí đầu vào. • Thông lượng cấp liệu: Tối đa hóa lưu lượng cấp liệu trong các giới hạn thiết bị, quy cách chất lượng và nguồn cấp đầu vào."))
    b.append(p("Ngoài các phép đo từ máy phân tích, các biến khác như nhiệt độ tháp, nhiệt độ trung gian và lưu lượng hồi lưu cũng được đưa vào danh sách biến được điều khiển nhằm phát hiện sớm hơn sai lệch chất lượng sản phẩm và tạo một lớp bao thứ hai để giữ quy trình trong tầm kiểm soát trong trường hợp chỉ thị của máy phân tích không chính xác hoặc không kịp thời."))
    b.append(p("Đối với các ràng buộc thiết bị, tốc độ máy nén, vị trí van expander và chênh áp của tháp debutanizer cũng được đưa vào danh sách biến được điều khiển. Các ràng buộc này được dùng để tối đa hóa lưu lượng cấp liệu."))
    b.append(p("Để tính đến thay đổi thành phần cấp liệu, các thành phần nặng trong dòng cấp đầu vào là C4% và C5+% được đưa vào làm biến đưa trước."))
    b.append(p("Nền tảng máy tính. Để chứng minh APC/MVPC có giá trị ngay cả với các nhà máy khí nhỏ, phần mềm GMAXC đã được triển khai trên Máy tính Công nghiệp dạng giá (RIC) dùng hệ điều hành Windows và liên lạc qua DDE với DCS của nhà máy."))
    b.append(p("Kinh tế. Lợi ích điển hình là cải thiện công suất từ 3% đến 5% và giảm tiêu thụ năng lượng từ 5% đến 10%. Lợi ích cũng phụ thuộc vào quy mô đơn vị quy trình, thành phần cấp liệu đầu vào và năng lực nén."))

    # ------------------------------------------------ continued (p. 98)
    b.append(p("<b>Nhà máy LPG, tiếp theo</b>"))
    b.append(p("Các lắp đặt thương mại. Bộ điều khiển Dự báo Đa biến GMAXC này đã được triển khai tại hai nhà máy khí."))
    b.append(p("Đơn vị cấp phép. Intelligent Optimization Group"))
    b.append(fig(2, F.fig_f112()))

    # ------------------------------- Lube oil plant (PDF p. 99)
    b.append(p("<b>Nhà máy dầu bôi trơn</b>"))
    b.append(p("Ứng dụng. Vận hành hiệu quả nhà máy dầu bôi trơn là một nhiệm vụ kinh doanh phức tạp và đòi hỏi cao, vì thành công của nó phụ thuộc vào quyết định sáng suốt ở mọi cấp của hệ thống phân cấp nhà máy. May mắn là các hệ thống và phần mềm điều khiển cùng thông tin sẵn có và có thể được lắp ghép phù hợp để công việc của người vận hành nhà máy dầu bôi trơn trở nên dễ dàng hơn nhiều. Một ứng dụng thực tiễn và thành công của công nghệ này được thể hiện trong hình và gồm những nội dung sau: • Điều khiển điều chỉnh DCS nối quy trình, hệ thống khóa liên động an toàn, tự động hóa trình tự rửa bộ lọc và các mô-đun đặc biệt cho điều khiển chống dao động (anti-surge) và giám sát rung của máy nén • Hệ thống phòng thí nghiệm tự động (phân tích và quy cách) • Hệ thống đo mức bồn chứa (dữ liệu bồn và vận hành MOV) • Một giao diện duy nhất, hoàn toàn tích hợp cho người vận hành • Điều khiển điều chỉnh tiên tiến tầng giữa, giám sát/điều khiển chuyển tồn kho và giám sát/khởi lệnh rửa bộ lọc • Cơ sở dữ liệu tập trung toàn nhà máy • Tích hợp với hệ thống kế toán năng suất của nhà máy • Tích hợp với máy tính cơ sở dữ liệu của công ty mẹ • Truy xuất, báo cáo và hiển thị dữ liệu thân thiện với người dùng."))
    b.append(p("Chiến lược. Cần đặc biệt chú ý trong các giai đoạn lập kế hoạch dự án và phát triển hệ thống đối với: phân tích và xác định nhu cầu hợp lý của người dùng, xác định và quy định quy trình ra quyết định cùng các yêu cầu thông tin liên quan ở mọi cấp của hệ thống phân cấp, định hướng hệ thống và dự án “từ dưới lên”, chú ý đặc biệt đến nhu cầu của người vận hành và giám sát viên, cùng một kế hoạch dài hạn thực tế với các mục tiêu dự án theo giai đoạn và mô-đun."))
    b.append(p("Kinh tế. Lợi ích gắn với việc triển khai thành công hệ thống điều khiển và thông tin tích hợp này đã biện minh cho một dự án hiện đại hóa toàn nhà máy trị giá $20-triệu (28% IRR) tại một nhà máy dầu bôi trơn lớn ở bờ biển vùng vịnh. Sản lượng dầu bôi trơn thành phẩm và sáp đã tăng đáng kể (>10%) trong khi biên chế được giảm đáng kể (hơn 10 vị trí ca)."))
    b.append(p("Các lắp đặt thương mại. Ngoài địa điểm đã nêu, việc tích hợp phần mềm liên quan đã được áp dụng thành công tại các nhà máy lọc dầu khác ở Mỹ và Nam Mỹ."))
    b.append(p("Nhà phát triển. C. F. Picou Associates, Inc., một công ty liên kết của GE Automation Services."))
    b.append(fig(3, F.fig_f113()))

    return "".join(b)


def body_en():
    b = []

    # ------------------------- Laboratory data entry and management (p. 94)
    b.append(p("<b>Laboratory data entry and management</b>"))
    b.append(p("Application. A solution that provides laboratory sample entry, scheduling, results capture and distribution of laboratory results directly to the real-time data historian or DCS. Within the laboratory solution, samples are tracked through a typical cycle of events that will lead from the sample scheduling to recorded results viewing."))
    b.append(p("Strategy. The Laboratory Data Entry and Management Resolution provides the following functions: • Manage laboratory data configuration • Manage sample plans • Sample work queue processing • Product release and approval. Since this solution is built from the standard components of RESOLUTION, it can be adapted to suit any particular business requirements."))
    b.append(p("Manage Sample Plans: Managing Sample Plans allows the user to create, modify and schedule sample plans. These functions are: • Create sample plan • Schedule sample • Plan/adjust sample • Plan/create ad hoc samples."))
    b.append(p("Sample Work Queue Processing: The functions and tasks of drawing samples and processing them through the laboratory are all managed via Relayer’s messaging and workflow. As each action is taken, Relayer automatically schedules the next task that must be performed. Since this is an adaptable workflow, it can be modified to suit any requirements. Typically, it consists of the following tasks: • Collect sample, to which the operator can respond with accept, modify or cancel • Delivered waiting receipt, indicating that the sample is waiting in the laboratory for analysis • Received now testing, to which a technician may enter results, redirect to . . ., retain, cancel, publish results or close out the sample."))
    b.append(p("Product Release and Approval: To issue a certificate of analysis, the results need to be validated. This step is called the Product Release Builder. Once enough of the results are entered and validated, a user can begin to compile a selected group of results that have been approved for the product release."))
    b.append(p("Laboratory Data Management is part of teh RESOLUTION application suite, which is teh Operations Business Strategy tier to Matrkon’s three-tiered solution for Integrated Industrial Intelligence—MI3."))
    b.append(p("Benefits. The RESOLUTION Laboratory Data Entry and Management System focuses on one of the key laboratory requirements, which is efficient delivery of timely analysis results to the operations staff. The workflow can be adapted to any required process. Continued ▼"))

    # -------------------------------------------- continued (PDF p. 95)
    b.append(p("<b>Laboratory data entry and management, continued</b>"))
    b.append(p("Results integrate directly with measurement, specification and product quality data."))
    b.append(p("Commercial installations. RESOLUTION Laboratory Data Management modules have been installed on 15 sites."))
    b.append(p("Licensor. Matrikon International, Inc."))
    b.append(fig(1, F.fig_f111()))

    # ------------------------------- Linear alkyl benzene (PDF p. 96)
    b.append(p("<b>Linear alkyl benzene</b>"))
    b.append(p("Application. Applying Aspen Technology’s DMCplus multivariable constrained control and rigorous Aspen Plus Optimizer real-time optimization to linear alkyl benzene (LAB) units results in higher yield and throughput, optimal catalyst usage, reduced feedstock losses and improved separation. The controllers obtain these benefits by continuously pushing the unit and operating the unit simultaneously at equipment and process constraints."))
    b.append(p("Optimization system benefits are obtained by determining the most profitable set of process constraints for the unit and DMCplus controllers. The Aspen Plus Optimizer system accurately accounts for the effects of current operation on future plant operation (catalyst deactivation effects) and optimizes the plant to maximize the plant profitability over a time horizon to get the best use of the reactor catalyst."))
    b.append(p("Strategy. Separate DMCplus controllers are configured for the dehydrogenation reactor section and the back-end separation section. The dehydrogenation reactor controller controls the reactor conversion and hydrogen recycle rate, maximizing throughput while honoring all unit constraints, such as furnace limits. The back-end separation controller is designed to maximize throughput, minimize LAB in the paraffin recycle stream and LAB loss in purge streams while maintaining product specifications and honoring all unit constraints."))
    b.append(p("The Aspen Plus Optimizer system usually encompasses the overall unit. The optimization model utilizes rigorous kinetic models of the reactors, dehydrogenation catalyst deactivation and associated process equipment to calculate optimum targets for maximizing profitability. Deactivation of the dehydrogenation reactor catalyst provides many optimization opportunities for Aspen Plus Optimizer system to exploit. Catalyst deactivation rate is determined by the reactor operation (i.e., reactor composition, severity). As reactor activity drops, reactor selectivity also changes."))
    b.append(p("The optimization system models the entire catalyst life (from the beginning to the end of the catalyst cycle), accounting for changes in reactor activity and selectivity based on the process units operation changes. Aspen Plus Optimizer maximizes the profitability of the unit over the entire life of the catalyst. The system determines the best current operation today and projects the best profile to run the unit in the future. The system can optimize catalyst run length within limits set by operations, or run length can be set. The optimizing module is “self maintaining” in that it automatically updates key model parameters online, thereby maintaining an accurate process model."))
    b.append(p("Economics. Benefits include improved yields, energy savings, increased capacity and optimal catalyst usage. Payback times of six months for both the DMCplus controllers and the Aspen Plus Optimizer optimization system have been obtained."))
    b.append(p("Commercial installations. AspenTech has implemented two LAB control and optimization systems, and another control application is underway."))
    b.append(p("Licensor. Aspen Technology, Inc."))

    # ------------------------------------------------ LPG plant (p. 97)
    b.append(p("<b>LPG plant</b>"))
    b.append(p("Application. IntellOpt’s Advanced Process control of the LPG plant is based on the GMAXC™, Multivariable Predictive Controller to maximize the quality and economic goals while honoring the safety/equipment limits."))
    b.append(p("Strategy. The primary control strategies are: • Product Qualities: Maintain LPG product quality in terms of C3/C4 ratio, C2 impurity, C5 impurity and RVP. • Yield Maximization: Maximize Butane recovery from the feed gas. • Feed Throughput: Maximize feed rate subject to equipment limits, quality specifications and inlet feed."))
    b.append(p("In addition to analyzer measurements, other variables like tower temperatures, intermediate temperatures and reflux flows are added to the list of controlled variables so as to detect product quality deviations faster and to provide a secondary envelope for containing the process in case the analyzer indicators are not accurate or timely."))
    b.append(p("For equipment constraints, the compressor speed, the expander valve position, and the debutanizer delta pressure are also added to the list of the controlled variables. These constraints are used for feed rate maximization."))
    b.append(p("To account for feed composition changes, the heavy components in the inlet feed stream C4% and C5+% are included as feed forward variables."))
    b.append(p("Computer platform. To justify APC/MVPC for even small gas plants, the GMAXC software has been implemented on Rack-Mounted Industrial Computers (RIC) with Windows operating systems, and communicating via DDE with the plant DCS."))
    b.append(p("Economics. Typical benefits range from 3% to 5% improvement in capacity, and a 5% to 10% reduction in energy consumption. The benefits also depend on the process unit size, inlet feed composition and compression capacity."))

    # ------------------------------------------------ continued (p. 98)
    b.append(p("<b>LPG plant, continued</b>"))
    b.append(p("Commercial installations. This GMAXC, Multivariable Predictive Controller has been implemented on two gas plants."))
    b.append(p("Licensor. Intelligent Optimization Group"))
    b.append(fig(2, F.fig_f112()))

    # ------------------------------- Lube oil plant (PDF p. 99)
    b.append(p("<b>Lube oil plant</b>"))
    b.append(p("Application. Efficient lube plant operation is a complex and demanding business task because its success depends upon informed decision making at all levels of the plant hierarchy. Fortunately, control and information systems and software are available and can be properly assembled to make the lube plant operator’s job much easier. A practical and successful application of this technology is shown in the figure and includes the following: • Process-connected DCS regulatory control, safety interlock systems, sequenced filter wash automation and special modules for compressor “anti-surge” control and vibration monitoring • Automated laboratory system (analyses and specifications) • Tank gauging system (tank data and MOV operation) • A single, totally integrated interface for operators • Mid-hierarchy advanced regulatory control, stock switch supervision/control and filter wash supervision/initiation • Centralized plantwide database • Integration with the plant yield accounting system • Integration with parent company database computer • User-friendly data retrieval, reporting and display."))
    b.append(p("Strategy. Special attention during project planning and system development phases should be given to: analysis and specification of rational user needs, qualification and specification of the decision-making process and related information requirements at all levels of the hierarchy, a “bottom-to-top” system and project orientation, special attention to the needs of operators and supervisors and a realistic long-range plan with phased, modular project goals."))
    b.append(p("Economics. The benefits associated with successful implementation of this integrated control and information system justified a $20-million plantwide modernization project (28% IRR) in a large Gulf Coast lube plant. Finished lubes and wax production have been significantly increased (>10%) while staffing was substantially reduced (by more than 10 shift positions)."))
    b.append(p("Commercial installations. Besides the location described, related software integration has been successfully applied to other US and South American refineries."))
    b.append(p("Developer. C. F. Picou Associates, Inc., an affiliate of GE Automation Services."))
    b.append(fig(3, F.fig_f113()))

    return "".join(b)
