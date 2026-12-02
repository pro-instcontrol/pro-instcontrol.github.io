# -*- coding: utf-8 -*-
"""ABOK Unit 36 - Project Management and Execution.

Prose module B: section 36.3 Project Lifecycle and its six subsections
(printed pp.460-467, PDF pp.445-452), in Vietnamese and English.
It owns figures 36-3 and 36-4 and footnotes 4-6. Each language body has
exactly seven h4 headings and ends with ``return "".join(b)``.
"""
from abok_common import h4, p, ul, note, fig
import abokfig36a as FA
import abokfig36b as FB


def body_vi():
    b = []

    b.append(h4("36.3 Vòng đời dự án",
                "36.3 Project Lifecycle"))
    b.append(p("Dù dự án theo hình thức nào, dù là trọn gói (lump sum) hay "
               "T&amp;M, hầu hết các dự án tự động hóa đều tương tự nhau về "
               "cách thức phát triển và thực hiện. Hình 36-3 mô tả mô hình "
               "cho chu trình này của chương trình ISA Certified Automation "
               "Professional (CAP)."))
    b.append(fig(3, FA.fig_f3603()))

    b.append(h4("36.3.1 Nghiên cứu khả thi",
                "36.3.1 Feasibility Study"))
    b.append(p("Dự án tự động hóa thường bắt đầu từ sàn sản xuất. Cần khắc "
               "phục một vấn đề hoặc cần tinh giản một quy trình. Để giải "
               "quyết vấn đề, ai đó phải cô lập vấn đề và chuẩn bị một bản "
               "mô tả bằng văn bản nêu chi tiết các đặc tính và ảnh hưởng "
               "của nó. Một số khía cạnh cần xem xét khi mô tả các ảnh hưởng "
               "như sau:"))
    b.append(p("<b>A) Mô tả nhu cầu</b> Các vấn đề cần xem xét là:"))
    b.append(ul([
        "An toàn nhân sự",
        "Năng suất sản xuất",
        "Chất lượng sản phẩm",
        "Độ tin cậy của thiết bị",
        "Bảo trì",
        "Khả năng vận hành",
    ]))
    b.append(p("<b>B) Xác định các giải pháp có thể</b>"))
    b.append(ul([
        "Phân tích vấn đề",
        "Ước tính chi phí",
    ]))
    b.append(p("<b>C) Xây dựng phạm vi công việc sơ bộ</b> Viết phạm vi công "
               "việc của dự án sao cho mô tả rõ ràng các mục tiêu của dự "
               "án. Tài liệu này nên cung cấp đủ thông tin để người khác "
               "có thể lập một bản ước tính tương đối chính xác với chi phí "
               "tối thiểu. Thông tin sau đây nên được thảo luận trong tài "
               "liệu:"))
    b.append(ul([
        "Danh mục tài liệu",
        "Danh mục thiết bị",
        "Thông số kỹ thuật hiệu năng của phần mềm/phần cứng",
        "Tiêu chí hiệu năng của nhà cung cấp dịch vụ, chẳng hạn như:<ul>"
        "<li>Tài liệu nên được truyền như thế nào?</li>"
        "<li>Nên dùng phương tiện nào để chuẩn bị tài liệu? CADD? Thủ công?</li>"
        "<li>Nên tuân thủ những tiêu chuẩn thiết kế nào? NFPA? NEC? Nội bộ?</li>"
        "<li>Tiến độ mong muốn là gì?</li>"
        "<li>Những kết quả bàn giao cụ thể nào sẽ được mong đợi?</li>"
        "</ul>",
        "Danh sách nhà cung cấp được phê duyệt",
        "Các vấn đề an toàn",
        "An ninh",
    ]))
    b.append(p("<b>D) Thực hiện phân tích chi phí/lợi ích</b> Phân tích chi "
               "phí/lợi ích so sánh chi phí đầu tư có khả năng nhất với lợi "
               "nhuận có khả năng nhất. Kết quả của phân tích này có thể "
               "được biểu thị bằng đơn vị thời gian lịch. Ví dụ, nếu một dự "
               "án có chi phí $10M và lợi nhuận ròng dự kiến từ sản phẩm là "
               "$2M/yr, thì dự án có 5-year payback (thu hồi vốn trong năm "
               "năm)."))
    b.append(p("<b>E) Xây dựng chiến lược tự động hóa</b> Chiến lược tự động "
               "hóa phải tính đến các vấn đề về khả năng vận hành như tắt "
               "máy nhà máy, tính sẵn có của thiết bị và tình trạng của cơ "
               "sở hạ tầng nhà máy. Chiến lược này phải đáp ứng các mối quan "
               "tâm của bộ phận vận hành và bộ phận bảo trì, đồng thời giải "
               "quyết các vấn đề công nghệ."))
    b.append(p("<b>F) Thực hiện các nghiên cứu kỹ thuật</b> Các nghiên cứu kỹ "
               "thuật để chứng minh các ý tưởng cơ bản là rất cần thiết cho "
               "một dự án thành công. Mục tiêu của các nghiên cứu này là "
               "loại bỏ càng nhiều biến số và điều chưa biết càng tốt."))
    b.append(p("<b>G) Thực hiện phân tích biện minh</b> Phân tích biện minh "
               "xem xét các ảnh hưởng và rủi ro thị trường, ngoài chi phí. "
               "Phân tích này xem xét vị thế tương đối của công ty so với "
               "các đối thủ cạnh tranh trên thị trường; nó dự báo ảnh hưởng "
               "của một dự án thành công và của một dự án không thành công "
               "trên thị trường."))
    b.append(p("<b>H) Soạn thảo tài liệu tóm tắt</b> Kết quả nghiên cứu khả "
               "thi nên được công bố dưới dạng một tài liệu tóm tắt phát "
               "hiện của từng hoạt động nêu trên để hỗ trợ đánh giá giá trị "
               "của dự án."))

    b.append(h4("36.3.2 Xác định",
                "36.3.2 Definition"))
    b.append(p("Giai đoạn xác định của dự án xác định các yêu cầu của khách "
               "hàng và hoàn tất phân tích ở mức cao về cách tốt nhất để "
               "đáp ứng các yêu cầu đó."))
    b.append(p("<b>A) Xác định chiến lược vận hành</b> Các bên liên quan "
               "chính nên được xác định và phỏng vấn để xác lập động lực "
               "thực sự của dự án. Nhu cầu mà dự án được hình dung là sẽ "
               "đáp ứng là gì? Nhà cung cấp dịch vụ nên dành thời gian để tự "
               "khẳng định rằng khách hàng đã xem xét mọi vấn đề và sẽ hài "
               "lòng với kết quả của dự án nếu dự án được thực hiện tốt. "
               "Cần xem xét Luật về Hậu quả Không mong muốn (Law of "
               "Unintended Consequences) trong bước này."))
    b.append(p("<b>B) Phân tích các giải pháp kỹ thuật</b> Sau khi lý do thực "
               "sự của dự án được xác định và chiến lược vận hành được xây "
               "dựng, nên tìm kiếm các giải pháp kỹ thuật cho vấn đề. Điều "
               "này có thể bao gồm các chuyến viếng thăm đến những địa điểm "
               "có tình huống tương tự, phỏng vấn nhà cung cấp và/hoặc nhà "
               "sản xuất, và đôi khi là các đánh giá trên bàn thử nghiệm "
               "(test-bed) hoặc các dự án thí điểm."))
    b.append(p("<b>C) Thiết lập các chi tiết khái niệm</b> Nhiều bộ tài liệu "
               "được tạo ra trong các giai đoạn khái niệm của dự án. Các "
               "tài liệu này được gọi là tài liệu “cấp trên” (“upper-tier”). "
               "Chúng mô tả các chi tiết khái niệm để phát triển cơ sở "
               "thiết kế."))
    b.append(p("<b>D) Lập ước tính chi phí</b> Các chi tiết khái niệm nêu trên "
               "cung cấp một đường cơ sở để áp dụng thiết kế. Giờ đây có thể "
               "lập một bản ước tính chi tiết dựa trên Work Breakdown "
               "Structure<sup>4</sup> (WBS). Sau khi bản ước tính “nháp đầu "
               "tiên” (“first-draft”) được hoàn thành, nên dùng chu kỳ xem "
               "xét để tìm các đặc điểm giảm chi phí như quy mô kinh tế, "
               "trùng lặp công việc, v.v."))
    b.append(note("<b>4.</b> Work Breakdown Structure: Phương pháp tổ chức "
                  "dự án theo nhiệm vụ, thường được phân nhóm theo khu vực "
                  "quy trình hoặc vị trí thực tế."))
    b.append(p("<b>E) Xây dựng cơ sở thiết kế</b> Cơ sở thiết kế là một kế "
               "hoạch thực hiện chi tiết cho Giai đoạn Thiết kế Hệ thống. "
               "Một danh sách đầy đủ các kết quả bàn giao được xây dựng dựa "
               "trên nghiên cứu đã thực hiện trong Giai đoạn Xác định."))

    b.append(h4("36.3.3 Thiết kế hệ thống",
                "36.3.3 System Design"))
    b.append(p("Các bước của giai đoạn “Thiết kế hệ thống” (“System Design”) "
               "của dự án là:"))
    b.append(p("<b>A) Thực hiện phân tích mối nguy (HAZOP)<sup>5</sup></b> Sau "
               "khi cơ sở thiết kế được xác định ở mức độ khá cao, nhưng "
               "trước khi bắt đầu thiết kế chi tiết, hệ thống được hình "
               "dung nên được phân tích về khả năng vận hành và an toàn."))
    b.append(note("<b>5.</b> HAZOP: Hazard and Operability Study (Nghiên cứu "
                  "Mối nguy và Khả năng Vận hành). Xem chương Process Safety "
                  "and Safety Instrumented Systems."))
    b.append(p("<b>B) Thiết lập hướng dẫn</b> Thiết lập các tiêu chuẩn, mẫu "
               "và hướng dẫn áp dụng cho hệ thống tự động hóa bằng cách dùng "
               "thông tin thu thập được trong giai đoạn xác định và xem xét "
               "các ảnh hưởng của yếu tố con người nhằm đáp ứng tiêu chí và "
               "sở thích thiết kế của khách hàng."))
    b.append(p("<b>C) Xây dựng thông số kỹ thuật thiết bị và bảng dữ liệu "
               "thiết bị đo</b> Tạo thông số kỹ thuật thiết bị và bảng dữ "
               "liệu thiết bị đo chi tiết dựa trên tiêu chí lựa chọn nhà "
               "cung cấp, đặc điểm và điều kiện của môi trường vật lý, các "
               "quy định và yêu cầu hiệu năng để mua thiết bị có thời gian "
               "giao hàng dài và hỗ trợ thiết kế và phát triển hệ thống."))
    b.append(p("<b>D) Xác định bố cục cấu trúc dữ liệu và mô hình luồng dữ "
               "liệu</b> Xác định bố cục cấu trúc dữ liệu và mô hình luồng "
               "dữ liệu, xem xét khối lượng và loại dữ liệu liên quan để "
               "cung cấp thông số kỹ thuật cho việc lựa chọn phần cứng và "
               "phát triển phần mềm."))
    b.append(p("<b>E) Lựa chọn phương tiện truyền thông vật lý, kiến trúc "
               "mạng và giao thức</b> Lựa chọn phương tiện truyền thông vật "
               "lý, kiến trúc mạng và giao thức dựa trên yêu cầu dữ liệu để "
               "hoàn tất thiết kế hệ thống và hỗ trợ phát triển hệ thống."))
    b.append(p("<b>F) Xây dựng mô tả chức năng của giải pháp tự động hóa</b> "
               "Xây dựng mô tả chức năng của giải pháp tự động hóa (ví dụ: "
               "sơ đồ điều khiển, cảnh báo, HMI, báo cáo) bằng cách dùng các "
               "quy tắc được thiết lập trong giai đoạn xác định để hướng "
               "dẫn phát triển và lập trình."))
    b.append(p("<b>G) Xây dựng kế hoạch thử nghiệm</b> Thiết kế kế hoạch thử "
               "nghiệm bằng các phương pháp đã chọn để thực hiện thử nghiệm "
               "phù hợp với yêu cầu chức năng."))
    b.append(p("<b>H) Thực hiện thiết kế chi tiết</b> Thực hiện thiết kế chi "
               "tiết cho dự án bằng cách chuyển đổi thiết kế kỹ thuật và "
               "thiết kế hệ thống thành các phiếu yêu cầu mua hàng, bản vẽ, "
               "thiết kế tủ điện và chi tiết lắp đặt phù hợp với thông số "
               "kỹ thuật và mô tả chức năng nhằm cung cấp thông tin chi tiết "
               "cho phát triển và triển khai."))
    b.append(p("<b>I) Chuẩn bị các gói công việc xây dựng</b> Chuẩn bị các "
               "gói công việc xây dựng toàn diện bằng cách tổ chức thông tin "
               "và tài liệu thiết kế chi tiết để đưa dự án vào xây dựng."))
    b.append(p("<b>J) Mua sắm</b> Nhiều hoạt động mua sắm diễn ra trong phần "
               "cuối của giai đoạn thiết kế. Phải tính đến thời gian giao "
               "hàng khi xác định thời điểm đặt hàng."))

    b.append(h4("36.3.4 Phát triển phần mềm",
                "36.3.4 Software Development"))
    b.append(p("Nếu giai đoạn thiết kế hệ thống được thực hiện đúng cách, "
               "giai đoạn phát triển phần mềm của dự án chỉ nên là vấn đề "
               "thực hiện theo kế hoạch. Trong hầu hết trường hợp, nội dung "
               "được phát triển trong các lĩnh vực mô tả dưới đây đã được "
               "xác định trong các kế hoạch được lập trước đó. Sau đây là "
               "một số bước liên quan đến phát triển phần mềm:"))
    b.append(p("<b>A) Phát triển Hệ thống Giao diện Người-Máy (HMI) bằng "
               "cách dùng:</b>"))
    b.append(ul([
        "Kế hoạch phân nhóm và thông báo cảnh báo (Alarm Grouping and "
        "Annunciation Plan)",
        "Danh sách cảnh báo và điểm đặt cảnh báo (Alarm and Alarm Setpoint "
        "List)",
        "Cấu trúc phân cấp màn hình và kế hoạch điều hướng Giao diện "
        "Người-Máy (HMI) (The Human-Machine Interface (HMI) Screen Hierarchy "
        "and Navigation Plan)",
        "Kế hoạch bảng màu và hoạt ảnh HMI (The HMI Color Scheme and "
        "Animation Plan)",
        "Kế hoạch an ninh vận hành (The Operational Security Plan)",
    ]))
    b.append(p("<b>B) Phát triển các chức năng Cơ sở dữ liệu và Báo cáo bằng "
               "cách dùng:</b>"))
    b.append(ul([
        "Danh sách lưu trữ lịch sử dữ liệu và kế hoạch lưu trữ (The Data "
        "Historian List and Archival Plan)",
        "Kế hoạch sao lưu và khôi phục dữ liệu (The Data Backup and Restore "
        "Plan)",
        "Kế hoạch báo cáo và lên lịch báo cáo (The Report and Report "
        "Scheduling Plan)",
    ]))
    b.append(p("<b>C) Phát triển Cấu hình và/hoặc Chương trình Hệ thống "
               "Điều khiển bằng cách dùng:<sup>6</sup></b>"))
    b.append(note("<b>6.</b> Nhiều kết quả bàn giao được liệt kê trong mục "
                  "này được mô tả đầy đủ trong Successful Instrumentation "
                  "and Control Systems Design của Michael Whitt."))
    b.append(ul([
        "Sơ đồ logic (Logic Diagrams)",
        "Bảng chi tiết điều khiển thiết bị (Device Control Detail Sheets) "
        "(DCDS)",
        "Bảng chi tiết điều khiển quy trình (Process Control Detail Sheets) "
        "(PCDS)",
        "Bảng chi tiết điều khiển trình tự (Sequence Control Detail Sheets) "
        "(SCDS)",
        "Công thức (Recipes)",
        "Danh sách liên khóa và danh sách điểm đặt cảnh báo/ngắt (Interlock "
        "Lists and Alarm/Trip Setpoint Lists)",
    ]))
    b.append(p("<b>D) Triển khai Kế hoạch Truyền dữ liệu</b> Triển khai "
               "phương pháp truyền dữ liệu tối ưu hóa thông lượng và đảm "
               "bảo toàn vẹn dữ liệu bằng cách dùng các giao thức và thông "
               "số kỹ thuật truyền thông để bảo đảm hiệu quả và độ tin cậy."))
    b.append(p("<b>E) Triển khai Kế hoạch An ninh Vận hành và Toàn vẹn Dữ "
               "liệu</b> Triển khai phương pháp an ninh phù hợp với yêu cầu "
               "của các bên liên quan để giảm thiểu mất mát và rủi ro."))
    b.append(p("<b>F) Thực hiện Rà soát Tuân thủ Phạm vi</b> Rà soát cấu hình "
               "và lập trình bằng các thực hành đã được xác định để xác lập "
               "sự tuân thủ các yêu cầu chức năng."))
    b.append(p("<b>G) Xây dựng và Triển khai Kế hoạch Thử nghiệm Chấp nhận "
               "Chức năng (hoặc Nhà máy) (FAT)</b> Thử nghiệm hệ thống tự "
               "động hóa bằng kế hoạch thử nghiệm để xác định sự tuân thủ "
               "các yêu cầu chức năng."))
    b.append(p("<b>H) Tập hợp Tài liệu và Chuẩn bị Bàn giao</b> Tập hợp tất "
               "cả tài liệu cần thiết và sổ tay người dùng được tạo ra "
               "trong quá trình phát triển để chuyển giao kiến thức thiết "
               "yếu cho khách hàng và người dùng cuối."))

    b.append(h4("36.3.5 Triển khai",
                "36.3.5 Deployment"))
    b.append(p("Giai đoạn “triển khai”, hay giai đoạn xây dựng, là giai đoạn "
               "mà thiết kế được thực hiện. Giai đoạn triển khai thường "
               "chồng lấp một phần với các hoạt động của giai đoạn thiết "
               "kế, bắt đầu xây dựng khi các thiết kế theo khu vực WBS được "
               "hoàn thành. Trong thời gian chồng lấp này, nhu cầu của bên "
               "xây dựng được ưu tiên hơn nhu cầu của thiết kế. Nên tránh "
               "dừng công việc bằng mọi giá, thậm chí là tạm ngưng các hoạt "
               "động thiết kế đang tiến hành để tập trung giải quyết một "
               "vấn đề phase-three."))
    b.append(p("Khi đến hiện trường, chuyên gia tự động hóa nên bắt đầu các "
               "quy trình được mô tả dưới đây."))
    b.append(p("<b>A) Kiểm tra Tình trạng Thiết bị Hiện trường</b> Thực hiện "
               "kiểm tra tiếp nhận tất cả thiết bị hiện trường bằng cách "
               "đối chiếu hồ sơ của nhà cung cấp với thông số kỹ thuật thiết "
               "kế để bảo đảm thiết bị đúng như quy định."))
    b.append(p("<b>B) Kiểm tra Thiết bị đã Lắp đặt</b> Thực hiện kiểm tra "
               "thực tế thiết bị đã lắp đặt đối chiếu với bản vẽ xây dựng để "
               "bảo đảm việc lắp đặt đúng với bản vẽ và thông số kỹ thuật "
               "thiết kế. Tình trạng hoạt động xây dựng nên được ghi lại "
               "trong một báo cáo tương tự như Startup Readiness Report, như "
               "trình bày dưới đây."))
    b.append(p("Dùng cơ sở dữ liệu thiết bị và danh sách I/O làm nền tảng, "
               "có thể lập một Startup Readiness Report để biến quá trình "
               "này thành một quy trình có tổ chức và kiểm chứng được."))
    b.append(fig(4, FB.fig_f3604()))
    b.append(p("<b>C) Lắp đặt Phần cứng và Phần mềm</b> Lắp đặt cấu hình và "
               "chương trình bằng cách tải chúng vào các thiết bị đích để "
               "chuẩn bị thử nghiệm."))
    b.append(p("<b>D) Thực hiện Kiểm tra Sơ bộ Hệ thống; Khắc phục Sự cố và "
               "Lỗi</b> Giải quyết các vấn đề không lường trước được phát "
               "hiện trong quá trình lắp đặt bằng kỹ năng khắc phục sự cố "
               "để sửa các khiếm khuyết."))
    b.append(p("<b>E) Thực hiện Thử nghiệm Chấp nhận Tại chỗ cho Phần mềm "
               "Điều khiển</b> Thử nghiệm cấu hình và lập trình theo tài "
               "liệu thiết kế bằng cách thực hiện kế hoạch thử nghiệm để "
               "kiểm tra hệ thống hoạt động đúng như quy định."))
    b.append(p("<b>F) Thực hiện Thử nghiệm Chấp nhận Tại chỗ cho Truyền thông "
               "và Thiết bị Hiện trường</b> Thử nghiệm các hệ thống truyền "
               "thông và thiết bị hiện trường theo thông số kỹ thuật thiết "
               "kế để bảo đảm hoạt động đúng. Đôi khi đây được gọi là giai "
               "đoạn “checkout” hoặc “bump and stroke”; mỗi thiết bị hiện "
               "trường nên được vận hành thử để chứng minh hoạt động đúng."))
    b.append(p("<b>G) Thực hiện Thử nghiệm An toàn Tại chỗ</b> Thử nghiệm "
               "tất cả phần tử và hệ thống an toàn bằng cách thực hiện các "
               "kế hoạch thử nghiệm để bảo đảm các chức năng an toàn hoạt "
               "động như thiết kế."))
    b.append(p("<b>H) Thực hiện Thử nghiệm An ninh Tại chỗ</b> Thử nghiệm "
               "tất cả tính năng an ninh bằng cách thực hiện các kế hoạch "
               "thử nghiệm để bảo đảm các chức năng an ninh hoạt động như "
               "thiết kế."))
    b.append(p("<b>I) Thực hiện Kế hoạch Đào tạo</b> Cung cấp đào tạo ban đầu "
               "cho nhân sự cơ sở về vận hành và bảo trì hệ thống thông qua "
               "đào tạo trên lớp và thực hành trực tiếp để bảo đảm sử dụng "
               "đúng hệ thống."))
    b.append(p("<b>J) Thực hiện Thử nghiệm Toàn vẹn Hệ thống Tại chỗ (tức là, "
               "Startup &amp; Commissioning)</b> Thực hiện các thử nghiệm ở "
               "cấp hệ thống theo kế hoạch thử nghiệm để bảo đảm toàn bộ "
               "hệ thống hoạt động như thiết kế. Một thử nghiệm thành công "
               "ở giai đoạn này chính là khởi động hệ thống. Hệ thống thường "
               "được coi là đã “đưa vào vận hành” (“commissioned”) sau khi "
               "kết thúc bước này. Việc khởi động nên được tổ chức tốt và "
               "tuần tự. Nên có một quy trình khởi động chính thức."))
    b.append(p("<b>K) Kết thúc &amp; Đánh giá</b> Bước cuối cùng của giai "
               "đoạn triển khai là bước kết thúc. Đây là bước trong đó:"))
    b.append(ul([
        "Tài liệu dự án được hoàn thiện để phản ánh tình trạng xây dựng thực "
        "tế (từ đó ghi lại các thay đổi phát sinh trong quá trình triển "
        "khai). Các ghi chú đỏ (redline) phát sinh do điều chỉnh xây dựng "
        "nên được chuyển sang gói thiết kế gốc.",
        "Tài liệu dự án được bàn giao cho người dùng cuối.",
        "Các vấn đề thanh toán cuối cùng được giải quyết.",
        "Một cuộc họp tổng kết (post-mortem) được tổ chức để đánh giá và "
        "thảo luận các bài học kinh nghiệm, cũng như ghi nhận những thành "
        "tích xuất sắc.",
        "Một buổi lễ kỷ niệm dự án được tổ chức để đánh dấu sự kết thúc của "
        "dự án. Việc ghi nhận nỗ lực của nhân sự là rất quan trọng.",
    ]))

    b.append(h4("36.3.6 Hỗ trợ",
                "36.3.6 Support"))
    b.append(p("Giai đoạn “hỗ trợ” (“support”) của dự án nên rất quan trọng "
               "đối với chuyên gia tự động hóa. Trong nhiều trường hợp, đây "
               "là nguồn gốc của dự án lớn tiếp theo."))
    b.append(p("<b>A) Xây dựng và Triển khai Kế hoạch Giám sát Hiệu năng Hệ "
               "thống</b> Kiểm chứng hiệu năng hệ thống và hồ sơ định kỳ "
               "bằng các quy trình đã thiết lập để bảo đảm tuân thủ tiêu "
               "chuẩn, quy định và thực hành tốt nhất."))
    b.append(p("<b>B) Xây dựng và Triển khai Kế hoạch Hỗ trợ Kỹ thuật Dài "
               "hạn</b> Cung cấp hỗ trợ kỹ thuật cho nhân sự cơ sở bằng cách "
               "áp dụng chuyên môn hệ thống để tối đa hóa tính sẵn có của "
               "hệ thống."))
    b.append(p("<b>C) Xây dựng và Triển khai Kế hoạch Đào tạo Dài hạn</b> "
               "Thực hiện phân tích nhu cầu đào tạo định kỳ cho nhân sự cơ "
               "sở bằng cách dùng đánh giá kỹ năng để xác lập mục tiêu cho "
               "chương trình đào tạo."))
    b.append(p("<b>D) Cung cấp Đào tạo Định kỳ cho Nhân sự Cơ sở</b> Cung "
               "cấp đào tạo cho nhân sự cơ sở bằng cách giải quyết các mục "
               "tiêu đã xác định để bảo đảm trình độ của nhân sự phù hợp "
               "với công nghệ và sản phẩm được dùng trong hệ thống."))
    b.append(p("<b>E) Giám sát Hiệu năng Hệ thống</b> Giám sát hiệu năng "
               "bằng công cụ chẩn đoán phần mềm và phần cứng để hỗ trợ phát "
               "hiện sớm các vấn đề tiềm ẩn."))
    b.append(p("<b>F) Thực hiện Kiểm tra và Thử nghiệm Định kỳ để Chứng nhận "
               "lại Hệ thống</b> Thực hiện kiểm tra và thử nghiệm định kỳ "
               "theo tiêu chuẩn và quy trình bằng văn bản để kiểm chứng "
               "hiệu năng của hệ thống hoặc thành phần so với yêu cầu."))
    b.append(p("<b>G) Xây dựng và Triển khai Kế hoạch Cải tiến Liên tục</b> "
               "Thực hiện cải tiến liên tục bằng cách làm việc với nhân sự "
               "cơ sở để tăng công suất, độ tin cậy và/hoặc hiệu quả."))
    b.append(p("<b>H) Ghi lại Bài học Kinh nghiệm</b> Ghi lại bài học kinh "
               "nghiệm bằng cách rà soát dự án với tất cả bên liên quan nhằm "
               "cải thiện các dự án tương lai."))
    b.append(p("<b>I) Xây dựng và Triển khai Kế hoạch Duy trì Hợp đồng Giấy "
               "phép và Dịch vụ</b> Duy trì giấy phép, cập nhật và hợp đồng "
               "dịch vụ cho phần mềm và thiết bị bằng cách rà soát cả lựa "
               "chọn nội bộ và bên ngoài để đáp ứng kỳ vọng về năng lực và "
               "tính sẵn có."))
    b.append(p("<b>J) Cung cấp Danh sách Phụ tùng Dự phòng Đề xuất</b> Xác "
               "định nhu cầu phụ tùng dự phòng dựa trên đánh giá về cơ sở "
               "lắp đặt và xác suất hỏng hóc nhằm tối đa hóa tính sẵn có của "
               "hệ thống và giảm thiểu chi phí."))
    b.append(p("<b>K) Xây dựng Kế hoạch Quản lý Hệ thống</b> Cung cấp kế "
               "hoạch quản lý hệ thống bằng cách thực hiện bảo trì phòng "
               "ngừa, triển khai sao lưu và thiết kế kế hoạch phục hồi để "
               "tránh và khôi phục sau các sự cố hệ thống."))
    b.append(p("<b>L) Xây dựng và Triển khai Kế hoạch Kiểm soát Thay đổi</b> "
               "Tuân theo quy trình phê duyệt và thực hiện các thay đổi phù "
               "hợp với tiêu chuẩn hoặc thực hành đã thiết lập nhằm bảo vệ "
               "tính toàn vẹn của hệ thống và tài liệu."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("36.3 Project Lifecycle",
                "36.3 Project Lifecycle"))
    b.append(p("No matter what style of project, whether lump sum or T&amp;M, "
               "most automation projects are similar in the way they are "
               "developed and executed. Figure 36-3 depicts the ISA "
               "Certified Automation Professional (CAP) program’s model for "
               "this cycle."))
    b.append(fig(3, FA.fig_f3603()))

    b.append(h4("36.3.1 Feasibility Study",
                "36.3.1 Feasibility Study"))
    b.append(p("Automation projects frequently begin on the production floor. "
               "A problem needs to be fixed or a process needs to be "
               "streamlined. For the issue to be addressed, someone must "
               "isolate the problem and prepare a written description "
               "detailing its properties and effects. Some of the areas to "
               "consider when describing the effects are as follows:"))
    b.append(p("<b>A) Describe the Need</b> Issues to consider are:"))
    b.append(ul([
        "Personnel safety",
        "Production rate",
        "Product quality",
        "Equipment reliability",
        "Maintenance",
        "Operability",
    ]))
    b.append(p("<b>B) Identify Possible Solutions</b>"))
    b.append(ul([
        "Analyze the problem",
        "Estimate the cost",
    ]))
    b.append(p("<b>C) Develop a Preliminary Scope of Work</b> Write a project "
               "scope of work that clearly describes the project goals. It "
               "should provide enough information to let someone prepare a "
               "reasonably accurate estimate with minimal expense. The "
               "following information should be discussed in the document:"))
    b.append(ul([
        "Document Lists",
        "Equipment Lists",
        "Software/hardware performance specifications",
        "Service provider performance criteria such as:<ul>"
        "<li>How should documents be transmitted?</li>"
        "<li>What media should be used to prepare the documents? CADD? "
        "Manual?</li>"
        "<li>What design standards should be adhered to? NFPA? NEC? "
        "Internal?</li>"
        "<li>What is the desired timetable?</li>"
        "<li>What specific deliverables will be expected?</li>"
        "</ul>",
        "Approved vendors lists",
        "Safety concerns",
        "Security",
    ]))
    b.append(p("<b>D) Perform a Cost/Benefit Analysis</b> The cost/benefit "
               "analysis compares the most likely investment cost to the "
               "most likely return. The result of this analysis can be "
               "expressed in units of calendar-time. For example, if a "
               "project costs $10M, and the net profit on the product is "
               "expected to be $2M/yr, then the project has a 5-year "
               "payback."))
    b.append(p("<b>E) Develop an Automation Strategy</b> The automation "
               "strategy must take into account operability issues such as "
               "plant shutdowns, equipment availability, and the state of "
               "the plant’s infrastructure. It must accommodate the "
               "operations department and the maintenance department’s "
               "concerns, as well as satisfy technology issues."))
    b.append(p("<b>F) Perform Technical Studies</b> Technical studies to "
               "prove basic concepts are essential to a successful project. "
               "The aim of these studies is to eliminate as many of the "
               "variables and unknowns as possible."))
    b.append(p("<b>G) Perform Justification Analysis</b> The justification "
               "analysis looks at marketplace effects and risk, in addition "
               "to cost. This analysis reviews the relative position of the "
               "company with respect to its competitors in the marketplace; "
               "it forecasts the effects of a successful project, and an "
               "unsuccessful project, in the marketplace."))
    b.append(p("<b>H) Generate a Summary Document</b> The feasibility study "
               "should be published as a document that summarizes the "
               "findings of each of the aforementioned activities to support "
               "a value assessment of the merits of the project."))

    b.append(h4("36.3.2 Definition",
                "36.3.2 Definition"))
    b.append(p("The definition phase of the project identifies customer "
               "requirements and completes a high-level analysis of the best "
               "way to meet those requirements."))
    b.append(p("<b>A) Determine Operational Strategies</b> Key stakeholders "
               "should be identified and interviewed to establish the true "
               "impetus of the project. What is the need this project is "
               "envisioned to fulfill? The service provider should take the "
               "time to satisfy himself or herself that the customer has "
               "considered all the issues and will be happy with the results "
               "of the project if it is executed well. The Law of Unintended "
               "Consequences should be considered in this step."))
    b.append(p("<b>B) Analyze Technical Solutions</b> Once the true reason "
               "for the project is identified, and the operational strategy "
               "developed, technical solutions to the problem should be "
               "sought. This can entail visits to sites with similar "
               "situations, vendor and/or manufacturer interviews, and "
               "sometimes test-bed evaluations or pilot projects."))
    b.append(p("<b>C) Establish Conceptual Details</b> Several sets of "
               "documents are produced during the conceptual stages of the "
               "project. These documents are referred to as “upper-tier” "
               "documents. They describe the conceptual details to develop a "
               "design basis."))
    b.append(p("<b>D) Generate a Cost Estimate</b> The conceptual details "
               "developed above provide a baseline to which the design may "
               "be applied. A detailed Work Breakdown Structure<sup>4</sup> "
               "(WBS)-based estimate can now be produced. Once the "
               "“first-draft” of the estimate is done, a review cycle should "
               "be used to look for cost-reduction characteristics such as "
               "economy of scale, duplication of work, etc."))
    b.append(note("<b>4.</b> Work Breakdown Structure: A task-based method of "
                  "organizing a project, usually sub-grouped by process area "
                  "or physical location."))
    b.append(p("<b>E) Develop the Design Basis</b> The Design Basis is a "
               "detailed plan of execution for the System Design Phase. A "
               "complete list of deliverables is developed that is based on "
               "the research done in the Definition Phase."))

    b.append(h4("36.3.3 System Design",
                "36.3.3 System Design"))
    b.append(p("Steps to the “System Design” phase of the project are:"))
    b.append(p("<b>A) Perform Hazard Analysis (HAZOP)<sup>5</sup></b> After "
               "the design basis is defined to a fairly high degree, but "
               "before the detail design has begun, the envisioned system "
               "should be analyzed for operability and safety."))
    b.append(note("<b>5.</b> HAZOP: Hazard and Operability Study. See Process "
                  "Safety and Safety Instrumented Systems chapter."))
    b.append(p("<b>B) Establish Guidelines</b> Establish standards, templates, "
               "and guidelines as applied to the automation system using the "
               "information gathered in the definition stage and considering "
               "human-factor effects to satisfy customer design criteria and "
               "preferences."))
    b.append(p("<b>C) Develop Equipment Specifications and Instrument Data "
               "Sheets</b> Create detailed equipment specifications and "
               "instrument data sheets based on vendor selection criteria, "
               "characteristics and conditions of the physical environment, "
               "regulations, and performance requirements to purchase "
               "long-lead-time equipment and support system design and "
               "development."))
    b.append(p("<b>D) Define the Data Structure Layout and Data Flow "
               "Model</b> Define the data structure layout and data flow "
               "model, considering the volume and type of data involved to "
               "provide specifications for hardware selection and software "
               "development."))
    b.append(p("<b>E) Select the Physical Communication Media, Network "
               "Architecture, and Protocols</b> Select the physical "
               "communication media, network architecture, and protocols "
               "based on data requirements to complete system design and "
               "support system development."))
    b.append(p("<b>F) Develop a Functional Description of the Automation "
               "Solution</b> Develop a functional description of the "
               "automation solution (e.g., control scheme, alarms, HMI, "
               "reports) using rules established in the definition stage to "
               "guide development and programming."))
    b.append(p("<b>G) Develop a Test Plan</b> Design the test plan using "
               "chosen methodologies to execute appropriate testing relative "
               "to functional requirements."))
    b.append(p("<b>H) Perform Detail Design</b> Perform the detailed design "
               "for the project by converting the engineering and system "
               "design into purchase requisitions, drawings, panel designs, "
               "and installation details consistent with the specification "
               "and functional descriptions to provide detailed information "
               "for development and deployment."))
    b.append(p("<b>I) Prepare Construction Work Packages</b> Prepare "
               "comprehensive construction work packages by organizing the "
               "detailed design information and documents to release project "
               "for construction."))
    b.append(p("<b>J) Procurement</b> Several procurement activities occur "
               "during the latter part of the design phase. Delivery lead "
               "times must be considered with respect to timing of orders."))

    b.append(h4("36.3.4 Software Development",
                "36.3.4 Software Development"))
    b.append(p("If the system design phase is properly executed, the software "
               "development phase of the project should be simply a matter "
               "of executing to the plan. In most cases, the content being "
               "developed in the areas described below are defined in the "
               "plans produced previously. Following are some of the steps "
               "involved in developing software:"))
    b.append(p("<b>A) Develop the Human-Machine Interface (HMI) System "
               "using:</b>"))
    b.append(ul([
        "The Alarm Grouping and Annunciation Plan",
        "The Alarm and Alarm Setpoint List",
        "The Human-Machine Interface (HMI) Screen Hierarchy and Navigation "
        "Plan",
        "The HMI Color Scheme and Animation Plan",
        "The Operational Security Plan",
    ]))
    b.append(p("<b>B) Develop Database and Reporting Functions using:</b>"))
    b.append(ul([
        "The Data Historian List and Archival Plan",
        "The Data Backup and Restore Plan",
        "The Report and Report Scheduling Plan",
    ]))
    b.append(p("<b>C) Develop the Control System Configuration and/or Program "
               "using:<sup>6</sup></b>"))
    b.append(note("<b>6.</b> Many of the deliverables listed in this section "
                  "are described fully in Successful Instrumentation and "
                  "Control Systems Design by Michael Whitt."))
    b.append(ul([
        "Logic Diagrams",
        "Device Control Detail Sheets (DCDS)",
        "Process Control Detail Sheets (PCDS)",
        "Sequence Control Detail Sheets (SCDS)",
        "Recipes",
        "Interlock Lists and Alarm/Trip Setpoint Lists",
    ]))
    b.append(p("<b>D) Implement the Data Transfer Plan</b> Implement data "
               "transfer methodology that maximizes throughput and ensures "
               "data integrity using communication protocols and "
               "specifications to assure efficiency and reliability."))
    b.append(p("<b>E) Implement the Operational Security and Data Integrity "
               "Plan</b> Implement security methodology in accordance with "
               "stakeholder requirements to mitigate loss and risk."))
    b.append(p("<b>F) Perform a Scope Compliance Review</b> Review "
               "configuration and programming using defined practices to "
               "establish compliance with functional requirements."))
    b.append(p("<b>G) Develop and Implement the Functional (or Factory) "
               "Acceptance Test Plan (FAT)</b> Test the automation system "
               "using the test plan to determine compliance with functional "
               "requirements."))
    b.append(p("<b>H) Assemble Documentation, and Prepare for Turnover</b> "
               "Assemble all required documentation and user manuals created "
               "during the development process to transfer essential "
               "knowledge to customers and end users."))

    b.append(h4("36.3.5 Deployment",
                "36.3.5 Deployment"))
    b.append(p("The “deployment” phase, or construction phase, is the phase "
               "in which the design is implemented. The deployment phase "
               "frequently overlaps the design phase activities by some "
               "margin, beginning construction as WBS area designs are "
               "completed. During this time of overlap, the needs of the "
               "constructor ascend in importance over the needs of design. "
               "Work stoppages should be avoided at all costs, even to the "
               "point of interrupting ongoing design activities to "
               "concentrate on a phase-three problem."))
    b.append(p("Upon arrival at the site, the automation professional should "
               "begin the processes described below."))
    b.append(p("<b>A) Verify Field Device Status</b> Perform receipt "
               "verification of all field devices by comparing vendor records "
               "against design specifications to ensure devices are as "
               "specified."))
    b.append(p("<b>B) Inspect Installed Equipment</b> Perform physical "
               "inspection of installed equipment against construction "
               "drawings to ensure installation in accordance with design "
               "drawings and specifications. Construction activity status "
               "should be captured in a report similar to the Startup "
               "Readiness Report, shown below."))
    b.append(p("Using the instrument database and I/O list as a basis, a "
               "Startup Readiness Report can be produced that will make this "
               "an organized, verifiable process."))
    b.append(fig(4, FB.fig_f3604()))
    b.append(p("<b>C) Install Hardware and Software</b> Install configuration "
               "and programs by loading them into the target devices to "
               "prepare for testing."))
    b.append(p("<b>D) Perform Preliminary System Checks; Troubleshoot and "
               "Correct Faults</b> Solve unforeseen problems identified "
               "during installation using troubleshooting skills to correct "
               "deficiencies."))
    b.append(p("<b>E) Perform the Site Acceptance Test for the Control "
               "Software</b> Test configuration and programming in accordance "
               "with the design documents by executing the test plan to "
               "verify the system operates as specified."))
    b.append(p("<b>F) Perform the Site Acceptance Test for Communications and "
               "Field Devices</b> Test communication systems and field "
               "devices in accordance with design specifications to ensure "
               "proper operation. This is sometimes referred to as the "
               "“checkout,” or “bump and stroke” phase, each field device "
               "should be exercised to demonstrate proper operation."))
    b.append(p("<b>G) Perform the Site Safety Test</b> Test all safety "
               "elements and systems by executing test plans to ensure safety "
               "functions operate as designed."))
    b.append(p("<b>H) Perform the Site Security Test</b> Test all security "
               "features by executing test plans to ensure security functions "
               "operate as designed."))
    b.append(p("<b>I) Execute the Training Plan</b> Provide initial training "
               "for facility personnel in system operation and maintenance "
               "through classroom and hands-on training to ensure proper use "
               "of the system."))
    b.append(p("<b>J) Perform the Site System Integrity Test (i.e., Startup "
               "&amp; Commissioning)</b> Execute system-level tests in "
               "accordance with the test plan to ensure the entire system "
               "functions as designed. A successful test at this stage "
               "constitutes the system startup. The system is generally "
               "considered to be “commissioned” upon conclusion of this "
               "step. Startup should be well organized and sequential. A "
               "formal startup procedure is recommended."))
    b.append(p("<b>K) Closeout &amp; Assess</b> The final step in the "
               "deployment phase is the closeout step. This is the step in "
               "which:"))
    b.append(ul([
        "Project documentation is finalized to reflect as-built conditions "
        "(thus documenting changes that accrued during the deployment "
        "process). Redline markups that occurred due to construction "
        "adjustments should be transcribed into the original design package.",
        "Project documents are turned over to the end user.",
        "Final billing issues are resolved.",
        "A post-mortem is held to evaluate and discuss lessons learned, and "
        "to recognize high achievement.",
        "A project celebration is held to commemorate conclusion of the "
        "project. Recognizing the staff for their work is of great "
        "importance.",
    ]))

    b.append(h4("36.3.6 Support",
                "36.3.6 Support"))
    b.append(p("The “support” phase of the project should be very important "
               "to the automation professional. In many cases, this is where "
               "the next big project is derived."))
    b.append(p("<b>A) Develop and Implement a System Performance Monitoring "
               "Plan</b> Verify system performance and records periodically "
               "using established procedures to ensure compliance with "
               "standards, regulations, and best practices."))
    b.append(p("<b>B) Develop and Implement a Long-Term Technical Support "
               "Plan</b> Provide technical support for facility personnel by "
               "applying system expertise to maximize system availability."))
    b.append(p("<b>C) Develop and Implement a Long-Term Training Plan</b> "
               "Perform training needs analysis periodically for facility "
               "personnel using skill assessments to establish objectives "
               "for the training program."))
    b.append(p("<b>D) Provide Periodic Training for Facility Personnel</b> "
               "Provide training for facility personnel by addressing "
               "identified objectives to ensure the skill level of personnel "
               "is adequate for the technology and products used in the "
               "system."))
    b.append(p("<b>E) Monitor System Performance</b> Monitor performance "
               "using software and hardware diagnostic tools to support early "
               "detection of potential problems."))
    b.append(p("<b>F) Perform Periodic Inspections and Tests to Re-certify "
               "the System</b> Perform periodic inspections and tests in "
               "accordance with written standards and procedures to verify "
               "system or component performance against requirements."))
    b.append(p("<b>G) Develop and Implement a Continuous Improvement "
               "Plan</b> Perform continuous improvement by working with "
               "facility personnel to increase capacity, reliability, and/or "
               "efficiency."))
    b.append(p("<b>H) Document Lessons Learned</b> Document lessons learned "
               "by reviewing the project with all stakeholders to improve "
               "future projects."))
    b.append(p("<b>I) Develop and Implement a License and Service Contract "
               "Maintenance Plan</b> Maintain licenses, updates, and service "
               "contracts for software and equipment by reviewing both "
               "internal and external options to meet expectations for "
               "capability and availability."))
    b.append(p("<b>J) Provide a Recommended Spare Parts List</b> Determine "
               "the need for spare parts, based on an assessment of installed "
               "base and probability of failure, to maximize system "
               "availability and minimize cost."))
    b.append(p("<b>K) Develop a System Management Plan</b> Provide a system "
               "management plan by performing preventive maintenance, "
               "implementing backups, and designing recovery plans to avoid "
               "and recover from system failures."))
    b.append(p("<b>L) Develop and Implement a Change Control Plan</b> Follow "
               "a process for authorization and implementation of changes in "
               "accordance with established standards or practices to "
               "safeguard system and documentation integrity."))

    return "".join(b)
