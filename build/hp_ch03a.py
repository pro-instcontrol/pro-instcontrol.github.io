# -*- coding: utf-8 -*-
from hp_common import fig, note, p
import hpfig03 as F


def body_vi():
    b = []

    # -------------------------------------------- Batch reactor production
    b.append(p("<b>Sản xuất bằng lò phản ứng mẻ</b>"))
    b.append(p("Ứng dụng. Thư viện PCR là một tập hợp các mô-đun điều khiển dự báo dựa "
               "trên mô hình (MBPC) dành riêng cho các bo mạch PLC hoặc DCS, cho các vòng "
               "SISO không được điều khiển tốt bằng PID. Mục tiêu ban đầu của PCR là các "
               "lò phản ứng hóa học (Predictive Control of Reactors), mặc dù hiện nay các "
               "mô-đun PCR đang được vận hành trên nhiều loại quá trình rất khác nhau."))
    b.append(p("Tại lò phản ứng polyol của REPSOL, việc điều khiển động tốt hơn nhiệt độ "
               "trong một lò phản ứng hóa học tỏa nhiệt đã cho phép tăng lượng chất phản "
               "ứng được cấp vào."))
    b.append(p("Phản ứng tỏa nhiệt đòi hỏi làm mát hiệu quả để đạt được điểm đặt nhiệt độ "
               "ở giá trị cao nhất có thể, vì điều này làm tăng cường độ phản ứng và do đó "
               "đẩy nhanh sản xuất trong giới hạn nhiệt độ cao."))
    b.append(p("Các dao động được giảm ít nhất ở mức tỷ lệ hai lần, giúp nhà sản xuất có "
               "thể đưa điểm đặt nhiệt độ gần hơn với ràng buộc giới hạn trên."))
    b.append(p("Kinh tế. Tổng thời gian của mỗi mẻ được rút ngắn nhờ tăng lưu lượng cấp chất "
               "phản ứng. Sản lượng tăng lên, nhờ việc tăng điểm đặt nhiệt độ, được ước tính "
               "trong khoảng từ 17% đến 20%."))
    b.append(p("Một ưu điểm khác là khả năng tạo ra các điều kiện vận hành có thể lặp lại "
               "cho các mẻ khác nhau, từ đó thu được chất lượng sản phẩm đồng đều hơn."))
    b.append(p("Các lắp đặt thương mại. Ngoài ứng dụng đã nêu tại Tarragona ở Tây Ban Nha, "
               "PCR được lắp đặt tại một nhà máy lọc dầu YPF ở Argentina, tại BASF ở Bỉ, tại "
               "MITSUI và KANEKA ở Nhật Bản, cũng như trong một số ngành công nghiệp khác tại "
               "Pháp như máy phát hơi, ngành thép và thực phẩm."))
    b.append(p("Đơn vị cấp phép. PCR được cấp phép bởi Sherpa Engineering và Soteica Ideas "
               "&amp; Technology."))
    b.append(fig(1, F.fig_f031()))
    b.append(note("<b>Ghi chú về nguồn.</b> Bản trích xuất văn bản chèn các ký tự điều "
                  "khiển làm gãy nhiều từ giữa chừng; trang in cho thấy các từ này viết "
                  "liền, nên các dấu gạch nối thừa đã được bỏ trong bản dịch."))
    b.append(note("<b>Thanh điều hướng của trang web.</b> Các dòng điều hướng và liên kết "
                  "gửi thư lặp lại ở đầu và cuối trang nguồn; đó là giao diện trang web, "
                  "không phải nội dung sổ tay, nên được bỏ qua."))

    # ---------------------------------------------------------- Bisphenol A
    b.append(p("<b>Bisphenol A</b>"))
    b.append(p("Ứng dụng. Bisphenol A [2,2—bis (p-hydroxy-phenyl) propane] là một thành "
               "phần then chốt trong sản xuất nhựa polycarbonate. Quá trình BPA là sự kết "
               "hợp giữa quá trình mẻ và liên tục, chuyển đổi acetone và phenol thành BPA. "
               "Thường thì quá trình phản ứng mẻ dao động, gây nhiễu loạn ở các công đoạn "
               "phía sau. Hoặc quá trình bị buộc phải giảm tốc độ hoặc tăng thời gian lưu "
               "trong lò phản ứng do các vấn đề cơ khí tại các thiết bị tách phía sau. Để "
               "đạt được điều khiển thành công, một bộ điều khiển đa biến giám sát tích hợp "
               "(MVC) được dùng để duy trì thời gian lưu của phản ứng và ổn định các quá "
               "trình tách phía sau, đồng thời tối ưu hóa hoàn toàn việc sử dụng các bình "
               "đệm nhằm ổn định hoạt động có tính gián đoạn cao."))
    b.append(p("Chiến lược điều khiển. Chiến lược điều khiển MVC cho quá trình BPA gồm một "
               "mô-đun tích hợp với ba mục tiêu điều khiển:"))
    b.append(p("• Trong phần phản ứng, mục tiêu của MVC là ổn định và điều khiển tổng thời "
               "gian lưu của phản ứng trong khuôn khổ các ràng buộc về nhiệt độ. MVC thao tác "
               "lưu lượng chất phản ứng và dòng đầu ra của lò phản ứng để ổn định thời gian "
               "lưu. Bộ điều khiển được chỉnh định để giảm thiểu sự biến đổi của lưu lượng."))
    b.append(p("• Mục tiêu của MVC trong phần tách là cung cấp vận hành ổn định và điều "
               "khiển chặt chẽ nhiệt độ bù áp suất (PCT) ở đáy cột tách khí axit theo yêu "
               "cầu nhằm đáp ứng các thông số kỹ thuật về loại bỏ axit. Các nhiễu loạn quá "
               "trình được xem là một phần không thể tách rời của thuật toán điều khiển. "
               "Nhờ đó, PCT được điều khiển chặt chẽ. Nhiệt lượng cấp cho cột, lưu lượng cấp "
               "liệu và áp suất cột được điều khiển để duy trì PCT ở đáy cột ổn định."))
    b.append(p("• Mức của các bình đệm trong toàn bộ dãy tinh chế được mô hình hóa và điều "
               "khiển trong giới hạn ràng buộc của chúng, nhằm hấp thụ các dao động của quá "
               "trình và giảm thiểu các đột biến lưu lượng ở dòng cấp liệu cho lò phản ứng. "
               "Điều này mang lại sự ổn định của quá trình và khai thác tốt hơn các bình đệm "
               "trong các trường hợp nhiễu loạn, dẫn đến giảm thiểu việc điều chỉnh giảm cấp "
               "liệu trong các sự cố nhà máy do hỏng hóc cơ khí hoặc các vấn đề quá trình "
               "khác."))
    b.append(p("MVC là một công nghệ điều khiển đa biến phi tuyến và tối ưu hóa kinh tế đã "
               "được kiểm chứng, bao gồm các thuật toán dự báo và thích ứng bắt nguồn từ các "
               "mô phỏng chặt chẽ và các thử nghiệm thực địa được hiệu chỉnh để phù hợp với "
               "hiệu năng thực tế của nhà máy. MVC nằm trong một trạm làm việc Windows 2000 "
               "hoặc RISC, được nối giao diện hoặc tích hợp trong hệ thống điều khiển của "
               "nhà máy."))
    b.append(p("Kinh tế. Lợi ích của việc điều khiển MVC trên quá trình BPA bao gồm:"))
    b.append(p("➤ Thời gian lưu không đổi của chất phản ứng"))
    b.append(p("➤ Giảm các isomer không mong muốn và nhựa tar"))
    b.append(p("➤ Vận hành nhà máy ổn định"))
    b.append(p("➤ Tối đa hóa sản xuất thông qua khai thác tối ưu năng lực bình đệm nội bộ "
               "của nhà máy."))
    b.append(p("Đã đạt được mức tăng sản lượng từ 3–6.5% với công nghệ này."))
    b.append(p("Các lắp đặt thương mại. Công nghệ này đã được triển khai tại một địa điểm "
               "quốc tế và một địa điểm trong nước."))
    b.append(p("Đơn vị cấp phép. GE Energy, Optimization and Control."))
    b.append(fig(2, F.fig_f032()))
    b.append(note("<b>Ghi chú về nguồn.</b> Bản trích xuất chèn ký tự điều khiển làm gãy "
                  "nhiều từ giữa chừng, trong khi trang in cho thấy các từ viết liền; các "
                  "dấu gạch nối thừa đã được bỏ. Tên hóa chất trong ngoặc vuông được giữ "
                  "nguyên cả dấu gạch ngang dài. Phần lợi ích kinh tế tiếp tục sang trang "
                  "23 dưới một tiêu đề tiếp nối."))

    # ------------------------------------------------------- Blend management
    b.append(p("<b>Quản lý pha trộn</b>"))
    b.append(p("Các ứng dụng. Các ứng dụng phần mềm Business.FLEX PKS cung cấp các Giải pháp "
               "Tri thức Quy trình (Process Knowledge Solutions — PKS) thống nhất tự động "
               "hóa kinh doanh và sản xuất. Các mục tiêu kinh doanh được chuyển đổi trực "
               "tiếp thành các mục tiêu sản xuất, và dữ liệu sản xuất đã được xác nhận được "
               "trả về để 'đóng vòng lặp' trên chu kỳ lập kế hoạch kinh doanh. Các ứng dụng "
               "Business.FLEX PKS cho Quản lý pha trộn hỗ trợ lập kế hoạch, lập lịch và phân "
               "tích các hoạt động pha trộn, cũng như cung cấp tích hợp với các hệ thống "
               "điều khiển, tối ưu hóa và tự động hóa pha trộn, bao gồm cả giải pháp Honeywell "
               "Blending and Movement Automation."))
    b.append(p("Mô-đun BLEND chuẩn bị một kế hoạch pha trộn tối ưu với các công thức pha trộn "
               "tiết kiệm nhất cho việc pha trộn các thành phần trung gian, nhằm đáp ứng nhu "
               "cầu sản phẩm cuối cùng đúng hạn và không gây hao phí do chất lượng vượt mức "
               "yêu cầu."))
    b.append(p("Mô-đun Production Scheduler nhận một kế hoạch tối ưu và tạo ra một lịch trình "
               "chắc chắn cho các đợt chạy thiết bị, các hoạt động pha trộn và việc vận "
               "chuyển sản phẩm. Mô-đun cho phép người lập lịch phản ứng nhanh với các sự "
               "kiện như thiết bị ngừng hoạt động, cũng như các thay đổi về cung ứng và phân "
               "phối, đồng thời vẫn duy trì một lịch trình chắc chắn, khả thi và có lợi "
               "nhuận."))
    b.append(p("Mô-đun Production Tracker xem xét, giám sát và quản lý các dịch chuyển vật "
               "liệu đã lập kế hoạch và thực tế trong toàn nhà máy. Nó có thể đóng vai trò "
               "là mắt xích giữa lập kế hoạch, lập lịch và điều khiển dịch chuyển, đảm bảo "
               "các lệnh dịch chuyển được truyền đạt, thực thi và ghi nhận đúng cách."))
    b.append(p("Mô-đun Blend Management so sánh những gì đã được lập kế hoạch với những gì "
               "thực tế xảy ra trong các hoạt động pha trộn, xác định các nguồn gốc mang tính "
               "hệ thống gây hao phí chất lượng sản phẩm để có hành động khắc phục. Bằng cách "
               "thắt chặt liên kết giữa lập kế hoạch và tự động hóa, các nhà máy có thể giảm "
               "hao phí và tồn kho, đồng thời sản xuất các sản phẩm có giá trị cao hơn."))
    b.append(p("Chiến lược. Với khả năng phân tích dữ liệu, giải pháp Blend Management của "
               "Honeywell rất toàn diện và hướng đến kết quả. Giải pháp cho phép nhà lọc dầu "
               "tập trung vào quá trình thiết yếu của cải tiến liên tục—bao gồm cả nhiệm vụ "
               "xây dựng các thực hành công việc giúp củng cố hành vi kỷ luật này trong các "
               "hoạt động hàng ngày. Blend Management cung cấp khả năng tự động hóa việc "
               "giám sát hiệu suất để các cơ hội cải tiến quá trình được ưu tiên. Hiệu suất "
               "theo kế hoạch so với kết quả thực tế có thể được dễ dàng so sánh, chỉ ra "
               "chính xác lý do sai lệch. Sau đó, các bên liên quan chịu trách nhiệm có thể "
               "xác định hành động khắc phục phù hợp. Blend Management cũng cung cấp khả "
               "năng cắt dữ liệu động theo nhiều thuộc tính pha trộn khác nhau, rồi đi sâu "
               "vào các chi tiết bên dưới để phân tích hiệu quả."))
    b.append(p("Kinh tế. Lợi ích đạt được từ việc thống nhất hiệu quả giữa tự động hóa kinh "
               "doanh và tự động hóa sản xuất. Kết quả là, khoản tiết kiệm tiềm năng nằm "
               "trong khoảng từ 5–50 cent mỗi thùng. Các lĩnh vực lợi ích chính là giảm hao "
               "phí nhờ khai thác tồn kho tốt hơn, loại bỏ việc pha trộn lại tốn kém và khả "
               "năng nhìn trước để dự báo các thay đổi về nhu cầu thị trường, giá cả, thông "
               "số kỹ thuật sản phẩm và chất lượng thành phần."))
    b.append(p("Các lắp đặt thương mại. Hơn 1,000 giấy phép Business.FLEX PKS đã được lắp "
               "đặt trên toàn thế giới, bao gồm tại các nhà máy lọc dầu, giàn khoan ngoài "
               "khơi, nhà máy hóa chất và tổ hợp hóa dầu."))
    b.append(p("Đơn vị cấp phép. Honeywell Industry Solutions."))
    b.append(fig(3, F.fig_f033()))
    b.append(note("<b>Ghi chú về nguồn.</b> Một từ trong đoạn chiến lược bị gãy giữa cuối "
                  "trang 24 và đầu trang 25; bản dịch ghép lại thành từ hoàn chỉnh. Mục này "
                  "tiếp tục sang trang 25 dưới một tiêu đề tiếp nối. Các dòng điều hướng và "
                  "liên kết gửi thư ở đầu và cuối trang nguồn là giao diện trang web, không "
                  "phải nội dung sổ tay, nên được bỏ qua."))

    return "".join(b)


def body_en():
    b = []

    # -------------------------------------------- Batch reactor production
    b.append(p("<b>Batch reactor production</b>"))
    b.append(p("Application. The PCR library is a set of model-based predictive control "
               "(MBPC) modules dedicated to PLCs or DCS boards for SISO loops that are not "
               "well controlled by PIDs. The original targets of PCR were chemical reactors "
               "(Predictive Control of Reactors) although the PCR modules are running today "
               "on very different kinds of processes."))
    b.append(p("At REPSOL’s polyol reactor, better dynamic control of the temperature in "
               "an exothermic chemical reactor allowed increasing reactant injection."))
    b.append(p("The exothermic reaction requires efficient cooling to meet a temperature "
               "setpoint at its highest possible value because that increases reaction "
               "strength and, therefore, speeds production within a high-temperature limit."))
    b.append(p("The fluctuations are reduced at least by a ratio of two and that makes it "
               "possible for the producer to increase the temperature setpoint closer to "
               "the high-limit constraint."))
    b.append(p("Economics. Total batch duration is reduced due to reactant injection "
               "flowrate increase. The production increase, coming from the temperature "
               "setpoint increase, is estimated between 17% and 20%."))
    b.append(p("Another advantage is the capability to perform reproducible operating "
               "conditions for the different batches and, therefore, obtaining a more "
               "uniform product quality."))
    b.append(p("Commercial installations. Added to the described application at Tarragona "
               "in Spain, PCR is installed in a YPF refinery in Argentina, at BASF in "
               "Belgium, at MITSUI and KANEKA in Japan and in several other industrial "
               "sectors in France such as steam generators, steel and food industries."))
    b.append(p("Licensor. PCR is licensed by Sherpa Engineering and by Soteica Ideas "
               "&amp; Technology."))
    b.append(fig(1, F.fig_f031()))
    b.append(note("<b>Source note.</b> The text extraction inserts control characters that "
                  "split many words mid-word (for example 'con-trol', 'tempera-ture', "
                  "'oper-ating'); the printed page shows continuous words, so the stray "
                  "hyphens are removed here."))
    b.append(note("<b>Site chrome.</b> The navigation line and the mail link repeat at the "
                  "top and bottom of the source page; they are site navigation and a mail "
                  "link, not handbook prose, and are omitted."))

    # ---------------------------------------------------------- Bisphenol A
    b.append(p("<b>Bisphenol A</b>"))
    b.append(p("Application. Bisphenol A [2,2—bis (p-hydroxy-phenyl) propane] is a key "
               "element in polycarbonate resin production. The BPA process is a combination "
               "batch/continuous process that converts acetone and phenol to BPA. Often, "
               "the batch reaction process fluctuates, causing downstream disturbances. Or "
               "it is forced to reduce rates or increase reactor residence time due to "
               "mechanical problems in the downstream separation units. To achieve "
               "successful control, an integrated supervisory multivariable controller "
               "(MVC) is used to maintain reaction residence time and stabilize the "
               "downstream separation processes, while fully optimizing use of buffer "
               "vessels to stabilize the highly discontinuous operation."))
    b.append(p("Control strategy. The MVC control strategy for the BPA process involves "
               "one integrated module with three control objectives:"))
    b.append(p("• In the reaction section, the MVC control objective is to stabilize and "
               "control total reaction residence time subject to temperature constraints. "
               "MVC manipulates reactant flow and reactor effluent to stabilize residence "
               "time. The controller is tuned to minimize flow variability."))
    b.append(p("• The MVC objective in the separations section is to provide stable "
               "operating and tight pressure compensated temperature (PCT) control at the "
               "bottom of the acid gas stripper as required to meet acid removal "
               "specifications. Process disturbances are considered an integral part of "
               "the controller algorithm. Thus, the PCT is tightly controlled. Column heat "
               "input, feed flowrate and column pressure are controlled to maintain a "
               "steady column bottom PCT."))
    b.append(p("• Buffer levels throughout the purification train are modeled and "
               "controlled, within their constraint limits, to absorb process swings and "
               "minimize flow excursions on the reactor feed. This provides process "
               "stability and better utilization of these buffers during process upsets, "
               "resulting in minimized downward feed adjustments during plant upsets caused "
               "by mechanical failure or other process problems."))
    b.append(p("MVC is a proven nonlinear multivariable control and economic optimization "
               "technology, incorporating predictive and adaptive algorithms derived from "
               "rigorous simulations and field tests that are calibrated to match actual "
               "plant performance. MVC resides within a Windows 2000 or RISC workstation "
               "interfaced to or integrated within the plant control system."))
    b.append(p("Economics. Benefits of MVC control on the BPA process include:"))
    b.append(p("➤ Constant reactant residence time"))
    b.append(p("➤ Reduction in undesired isomers and tar"))
    b.append(p("➤ Stabilized plant operation"))
    b.append(p("➤ Maximized production through optimal utilization of plant internal "
               "buffer capacity."))
    b.append(p("A production increase of 3–6.5% has been realized with this technology."))
    b.append(p("Commercial installations. This technology has been implemented at one "
               "international and one domestic site."))
    b.append(p("Licensor. GE Energy, Optimization and Control."))
    b.append(fig(2, F.fig_f032()))
    b.append(note("<b>Source note.</b> The text extraction inserts control characters that "
                  "split many words mid-word (for example 'super-visory', 'algo-rithms'); "
                  "the printed pages show continuous words, so the stray hyphens are "
                  "removed here. The bracketed chemical name keeps the printed long dash. "
                  "The Economics list continues on page 23 under the running head "
                  "'Bisphenol A, continued'."))

    # ------------------------------------------------------- Blend management
    b.append(p("<b>Blend management</b>"))
    b.append(p("Applications. Business.FLEX PKS software applications provide Process "
               "Knowledge Solutions (PKS) that unify business and production automation. "
               "Business objectives are directly translated into manufacturing targets, "
               "and validated production data are returned to “close the loop” on the "
               "business planning cycle. Business.FLEX PKS applications for Blend "
               "Management support planning, scheduling and analysis of blending "
               "operations, as well as providing integration with blend control, "
               "optimization and automation systems including the Honeywell Blending and "
               "Movement Automation solution."))
    b.append(p("The BLEND module prepares an optimal blend plan with the most economical "
               "blending recipes for intermediate component blending to meet the final "
               "product demand on time and without quality giveaway."))
    b.append(p("The Production Scheduler module takes an optimal plan and generates a "
               "robust schedule for unit rundowns, blending operations and product "
               "shipments. The module enables a scheduler to rapidly respond to events "
               "such as equipment outages, and supply and distribution changes, all while "
               "maintaining a robust, feasible and profitable schedule."))
    b.append(p("The Production Tracker module reviews, monitors and manages planned and "
               "actual material movements throughout a plant. It can serve as the link "
               "between planning, scheduling and movements control, ensuring that movement "
               "orders are properly communicated, executed and captured."))
    b.append(p("The Blend Management module compares what was planned to what actually "
               "happened in blending operations, identifying systematic sources of product "
               "quality giveaway for corrective action. By tightening the link between "
               "planning and automation, plants are able to reduce giveaway and inventory, "
               "and produce higher value products."))
    b.append(p("Strategy. With its data analysis capabilities, Honeywell’s Blend Management "
               "solution is comprehensive and results-driven. It allows the refiner to "
               "focus on the essential process of continuous improvement—including the "
               "task of building work practices that entrench this disciplined behavior "
               "into daily activities. Blend Management provides the ability to automate "
               "performance monitoring so that opportunities to improve the process are "
               "prioritized. Planned performance versus actual results can be easily "
               "compared, pinpointing the reasons for deviation. Responsible stakeholders "
               "can then determine the appropriate corrective actions. Blend Management "
               "also provides the capability to dynamically slice the data by various "
               "blend attributes, and then drill down into the underlying details for "
               "effective analysis."))
    b.append(p("Economics. Benefits are realized from effective unification of business "
               "and production automation. As a result, potential savings are in the range "
               "of 5–50 cents per barrel. Major benefit areas are reduced giveaway from "
               "better inventory utilization, eliminating costly reblending and the "
               "look-ahead capability to anticipate changes in market demand, prices, "
               "product specifications and component qualities."))
    b.append(p("Commercial installations. Over 1,000 Business.FLEX PKS licenses have been "
               "installed throughout the world, including at refineries, offshore "
               "platforms, chemical plants and petrochemical complexes."))
    b.append(p("Licensor. Honeywell Industry Solutions."))
    b.append(fig(3, F.fig_f033()))
    b.append(note("<b>Source note.</b> The word 'disciplined' is split across pages 24 and "
                  "25 ('disci-' / '-plined') in the printed source; it is joined into one "
                  "word here. The entry continues on page 25 under the running head "
                  "'Blend management, continued'. The site navigation and mail link at the "
                  "top and bottom of each source page are omitted as site chrome."))

    return "".join(b)
