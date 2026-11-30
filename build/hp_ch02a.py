# -*- coding: utf-8 -*-
"""Hydrocarbon Processing handbook, chapter 2, module A.

PDF pp. 5-11: Acrylonitrile recovery, Adiponitrile, Alarm management system
and the four Alkylation entries (AspenTech, Emerson, Honeywell, Yokogawa).
The three figures are redrawn by ``hpfig02.py`` and carry their own captions.
"""
from hp_common import fig, note, p
import hpfig02 as F


def body_vi():
    b = []

    # ------------------------------------------------ Acrylonitrile recovery
    b.append(p("<b>Thu hồi acrylonitrile</b>"))
    b.append(p("Ứng dụng. Điều khiển tiên tiến thu hồi acrylonitrile của IntellOpt áp "
               "dụng bộ điều khiển dự báo đa biến GMAXC để đạt được các mục tiêu về "
               "chất lượng và kinh tế, đồng thời tuân thủ các giới hạn về an toàn và "
               "thiết bị."))
    b.append(p("Chiến lược. Một bộ điều khiển GMAXC duy nhất đảm nhận việc tách trong "
               "cả tháp hấp thụ và cột thu hồi. Các chiến lược điều khiển chính là:"))
    b.append(p("• Giảm thiểu tổn thất acrylonitrile ở đỉnh tháp hấp thụ"))
    b.append(p("• Duy trì chất lượng acrylonitrile thô ở đỉnh cột thu hồi"))
    b.append(p("• Giảm thiểu tổn thất acrylonitrile ở dòng rút bên acetonitrile từ cột "
               "thu hồi"))
    b.append(p("• Giảm thiểu sử dụng làm lạnh, đồng thời duy trì sự bay hơi của nguồn "
               "cấp amonia cho các lò phản ứng."))
    b.append(p("Tích hợp liền mạch giữa phần mềm điều khiển dự báo đa biến GMAXC và trình "
               "mô phỏng động HYSYS của Hyprotech cho phép thực hiện thử nghiệm nhà máy, "
               "nhận dạng mô hình động và mô phỏng bộ điều khiển trong môi trường nhà máy "
               "ảo với tác động tối thiểu đến nhà máy đang vận hành."))
    b.append(p("Nền tảng máy tính. Để giảm chi phí phần cứng và giao tiếp, bộ điều khiển "
               "GMAXC có thể được triển khai trên các hệ thống PC/Windows với giao diện "
               "OPC, DDE hoặc PI-API."))
    b.append(p("Kinh tế. Lợi ích bao gồm năng suất được cải thiện, tiết kiệm năng lượng "
               "và tăng thông lượng. Đã đạt được thời gian thu hồi vốn là một năm cho "
               "một lần triển khai có bao gồm trình mô phỏng động để phát triển bộ điều "
               "khiển."))
    b.append(p("Các lắp đặt thương mại. Bộ điều khiển dự báo đa biến GMAXC này đã được "
               "lắp đặt tại một nhà máy acrylonitrile sử dụng giao diện mô phỏng động."))
    b.append(p("Đơn vị cấp phép. Intelligent Optimization Group."))
    b.append(fig(1, F.fig_f021()))
    b.append(note("<b>Ghi chú về nguồn.</b> Bản trích xuất văn bản chèn các ký tự điều "
                  "khiển làm gãy nhiều từ giữa chừng; trang in cho thấy các từ này viết "
                  "liền, nên các dấu gạch nối thừa đã được bỏ trong bản dịch."))
    b.append(note("<b>Thanh điều hướng của trang web.</b> Các dòng điều hướng và liên kết "
                  "gửi thư lặp lại ở đầu và cuối mỗi trang nguồn; đó là giao diện trang "
                  "web, không phải nội dung sổ tay, nên được bỏ qua."))

    # ---------------------------------------------------------- Adiponitrile
    b.append(p("<b>Adiponitrile</b>"))
    b.append(p("Ứng dụng. Một trình tối ưu hóa Real-Time Optimizer của Emerson đã được "
               "áp dụng cho một đơn vị sản xuất adiponitrile (ADN) quy mô lớn. Quá trình "
               "là phản ứng điện hóa của acrylonitrile (AN) trong một tế bào điện giải. "
               "Phản ứng xảy ra thông qua phản ứng điện hydro-dimer hóa AN thành ADN, "
               "trong đó năng suất chủ yếu được quyết định bởi dòng điện đầu vào. "
               "Real-Time Optimizer cho phép người vận hành xác định và duy trì điểm "
               "vận hành hiệu quả nhất về chi phí của nhà máy."))
    b.append(p("Ngoài ra, mô hình quá trình của Real-Time Optimizer cung cấp việc giám "
               "sát hiệu suất định kỳ cho các cụm lò phản ứng và các thiết bị quá trình "
               "khác. Có thể theo dõi sự suy giảm hiệu suất so với tình trạng mới hoặc "
               "sạch, giám sát các yếu tố ảnh hưởng đến tuổi thọ và độ tin cậy của thiết "
               "bị, và lập kế hoạch bảo trì để giảm thiểu sản lượng bị mất hoặc sự gián "
               "đoạn quá trình."))
    b.append(p("Real-Time Optimizer là một trong những công nghệ cung cấp sức mạnh cho "
               "kiến trúc nhà máy kỹ thuật số PlantWeb của Emerson nhằm tối ưu hóa thông "
               "lượng nhà máy và cải thiện tính sẵn sàng, đồng thời giảm chi phí vận hành "
               "và bảo trì."))
    b.append(p("Chiến lược. Các thành phần chính của trình tối ưu hóa là các mô hình lò "
               "phản ứng, được điều chỉnh để sử dụng trong một mô hình mô phỏng thời gian "
               "thực, tích hợp các thông số hiệu suất thiết yếu nhằm giám sát hiệu suất "
               "lò phản ứng theo thời gian và điều kiện vận hành. Khi vận hành, điểm đặt "
               "cho mỗi lò phản ứng là dòng điện cấp cho lò đó, và mỗi giá trị này được "
               "phép thay đổi trong phạm vi vận hành."))
    b.append(p("Vì mỗi lò phản ứng sẽ ở một tình trạng khác nhau do suy giảm vì đóng cặn, "
               "xói mòn và đoản mạch, trình tối ưu hóa chọn các điều kiện phù hợp để vận "
               "hành từng lò riêng lẻ tùy theo tình trạng của lò, và chọn điểm tối ưu tự "
               "nhiên mà tại đó mỗi tế bào sản xuất ADN với mức tiêu thụ điện cụ thể "
               "thấp nhất—tùy theo tình trạng của cụm thiết bị và yêu cầu chung của nhà "
               "máy. Ngoài ra, có khả năng kiểm soát nồng độ AN, ảnh hưởng đến năng suất "
               "và tính chọn lọc của các phản ứng trong chất điện giải cấp liệu cho mỗi "
               "hệ thống. Nồng độ muối cũng có thể được thay đổi để ảnh hưởng đến độ dẫn "
               "điện và giảm mức tiêu thụ điện."))
    b.append(p("Trong việc xác định vận hành tối ưu, trình tối ưu hóa xem xét cấu trúc "
               "giá điện thay đổi và đảm bảo chiến lược vận hành phù hợp với cấu trúc "
               "biểu giá điện."))
    b.append(p("Lợi ích. Lợi ích trực tiếp từ lần triển khai là biên lợi nhuận vận hành "
               "được cải thiện, với việc trình tối ưu hóa thường xuyên đưa ra các cải "
               "thiện mang tính định hướng về biên lợi nhuận khi yêu cầu, chi phí điện và "
               "hiệu suất thiết bị thay đổi. Các lợi ích hữu hình khác là giám sát hiệu "
               "quả hơn nhiều các giới hạn và hiệu suất của nhà máy. Mô hình thời gian "
               "thực cung cấp một biểu diễn “hiện tại” của quá trình và các giới hạn "
               "của nó, làm cơ sở để đánh giá các dự án mở rộng công suất, vệ sinh và "
               "các dự án khác."))
    b.append(p("Vì trình tối ưu hóa cung cấp “giá ảo” cho các giới hạn ràng buộc, có thể "
               "nhanh chóng đánh giá lợi ích chi phí của các chương trình đầu tư hoặc "
               "bảo trì, cũng như xác định các cơ hội đầu tư tốt nhất. Giám sát hiệu "
               "suất mang đến cho các nhóm vận hành và bảo trì cơ hội xác định chiến "
               "lược vận hành và bảo trì tốt hơn. Giám sát hiệu suất cũng cung cấp thông "
               "tin “cảm biến mềm” có thể hướng dẫn vận hành giữa các chu kỳ thử nghiệm "
               "trong phòng thí nghiệm, tránh hoặc trì hoãn đầu tư máy phân tích, hoặc "
               "cung cấp thông tin ở những môi trường mà việc lắp đặt thiết bị đo là quá "
               "khắc nghiệt. Cuối cùng, các tính năng đối chiếu dữ liệu của Real-Time "
               "Optimizer cung cấp cách nhanh chóng và hiệu quả để loại bỏ dữ liệu xấu "
               "và xác định các thiết bị đo bị trôi hoặc hỏng."))
    b.append(p("Các lắp đặt thương mại. Công nghệ này đã được triển khai trên một đơn vị "
               "thương mại."))
    b.append(p("Đơn vị cấp phép. Emerson Process Management."))

    # ------------------------------------------------ Alarm management system
    b.append(p("<b>Hệ thống quản lý báo động</b>"))
    b.append(p("Ứng dụng. DEA của IntellOpt là một hệ thống quản lý báo động toàn diện "
               "để thu thập, lưu trữ, hiển thị, giải thích và quản lý các báo động và sự "
               "kiện của quá trình (A&amp;Es), bao gồm cả các chỉ số về hiệu suất của hệ "
               "thống báo động. DEA là một ứng dụng rất mạnh mẽ và đã được thử nghiệm "
               "thực địa trong điều kiện có hơn 30,000 A&amp;Es mỗi ngày."))
    b.append(p("Chiến lược. Gói DEA gồm năm thành phần:"))
    b.append(p("• DEA_OPCClient để thu thập (qua giao diện OPC chuẩn ngành hoặc giao diện "
               "nối tiếp) và lưu trữ A&amp;Es trong cơ sở dữ liệu quan hệ ngay khi chúng "
               "xảy ra theo thời gian thực. Có thể lọc báo động theo thuộc tính và số "
               "trạm, và thông điệp báo động cũng có thể được phân tích cú pháp trước khi "
               "lưu trữ."))
    b.append(p("• DEA_Viewer để xem/cuộn A&amp;Es khi chúng xảy ra theo thời gian thực dựa "
               "trên thiết lập bộ lọc của người dùng. Các báo động lặp lại và dư thừa "
               "được làm nổi bật."))
    b.append(p("• DEA_Report để phân tích và nghiên cứu A&amp;Es lịch sử qua Excel. Mười "
               "báo cáo chuẩn được cấu hình sẵn để cung cấp thông tin dạng đồ thị và "
               "bảng về các báo động thường gặp nhất, quan hệ cha/con, các chỉ số báo "
               "động, thời gian phản hồi của người vận hành, v.v. Các báo cáo khác theo "
               "yêu cầu người dùng có thể được thêm qua VBA."))
    b.append(p("• DEA_Advisor để hỗ trợ xác định nguyên nhân liên quan/gốc rễ và đề xuất "
               "hành động cho người vận hành đối với điều kiện đang báo động. Cơ sở tri "
               "thức có thể được xây dựng dần qua các mục điền vào chỗ trống đơn giản "
               "khi có thời gian và kinh nghiệm. Như một phần mở rộng, DEA có thể được "
               "liên kết với một hệ thống lưu lịch sử để xác minh và làm nổi bật nguyên "
               "nhân thực tế từ danh sách các nguyên nhân có thể."))
    b.append(p("• DEA_Configurator để thiết lập triệt tiêu báo động động và đặt lại giới "
               "hạn báo động theo chế độ vận hành"))
    b.append(p("• Việc lắp đặt, kết nối giao diện và đào tạo người dùng thường có thể "
               "hoàn thành trong khoảng từ 1 đến 2 tuần."))
    b.append(p("Kinh tế. Lợi ích là nâng cao năng suất của người vận hành, xác định thiết "
               "bị đo bị lỗi, nâng mức an toàn vận hành và giảm các lần dừng máy ngoài "
               "kế hoạch."))
    b.append(p("Các lắp đặt thương mại. Ứng dụng này đã được lắp đặt tại bốn nhà máy."))
    b.append(p("Đơn vị cấp phép. Intelligent Optimization Group."))
    b.append(fig(2, F.fig_f022()))
    b.append(note("<b>Hình minh họa.</b> Phần trích xuất văn bản của trang Hệ thống quản "
                  "lý báo động chứa một chuỗi ký tự thay thế tại vị trí trang in thể hiện "
                  "sơ đồ các thành phần; hình được vẽ lại thành Hình 2 thay vì sao chép "
                  "chuỗi ký tự hỏng."))

    # -------------------------------------------- Alkylation (AspenTech, p.8)
    b.append(p("<b>Ankyl hóa</b>"))
    b.append(p("Ứng dụng. Động lực học của các bộ tiếp xúc trong đơn vị ankyl hóa và dãy "
               "chưng cất tạo nên một bài toán điều khiển phức tạp. Điều này là do thời "
               "gian trễ dài trong độ tinh khiết của sản phẩm và isobutan tái chu trình, "
               "kết hợp với đáp ứng nhanh của nhiệt độ bộ tiếp xúc và hệ thống làm lạnh. "
               "Gói điều khiển ankyl hóa DMCplus của Aspen Technology rất phù hợp cho "
               "ứng dụng này và có thể áp dụng cho cả vận hành ankyl hóa bằng axit "
               "sulfuric và axit flohydric. Ứng dụng đa biến có ràng buộc DMCplus cải "
               "thiện đáng kể hiệu suất đơn vị bằng cách tối đa hóa thông lượng đơn vị và "
               "việc thu hồi propan và isobutan, đồng thời giảm biến động chất lượng sản "
               "phẩm và tiêu thụ năng lượng."))
    b.append(p("Chiến lược điều khiển. Một bộ điều khiển DMCplus duy nhất được cấu hình "
               "cho toàn bộ nhà máy, bao gồm các bộ tiếp xúc, hệ thống làm lạnh, bình tách "
               "axit/hydrocarbon và các hệ thống cột phân đoạn. Mọi ràng buộc quan trọng "
               "đều được xử lý rõ ràng. Bộ điều khiển đáp ứng với mọi tương tác đáng kể "
               "của đơn vị, xét đến các ràng buộc của đơn vị, xử lý cả động lực học biến "
               "được điều khiển nhanh và chậm, tối đa hóa thông lượng, cải thiện năng "
               "suất, giảm biến động chất lượng sản phẩm và giảm thiểu các xáo trộn quá "
               "trình."))
    b.append(p("Bộ điều khiển thực hiện một phép tính tối ưu hóa có ràng buộc triệt để tại "
               "mỗi lần thực thi. Vận hành đồng thời tại tỷ lệ iC4/olefin tối ưu và các "
               "ràng buộc của bộ tiếp xúc, máy nén làm lạnh và phân đoạn sẽ tối đa hóa "
               "lợi nhuận của đơn vị. Bộ điều khiển DMCplus điều chỉnh tổng lượng olefin "
               "cấp cho đơn vị, lưu lượng cấp liệu cho bộ tiếp xúc, lượng bổ sung và tái "
               "chu trình iC4, dòng hồi lưu của dãy phân đoạn, nhiệt độ và áp suất. Các "
               "biến được điều khiển chính là tỷ lệ iC4/olefin, độ tinh khiết của sản "
               "phẩm propan, isobutan và n-butan, và Rvp của alkylat. Ngoài ra, nhiệt độ "
               "bộ tiếp xúc và các ràng buộc của chất làm lạnh thường là những giới hạn "
               "quan trọng của đơn vị."))
    b.append(p("Các mô hình chất lượng sản phẩm được triển khai bằng gói cảm biến suy "
               "diễn Aspen IQ. Cấu trúc máy khách/máy chủ linh hoạt cho phép người dùng "
               "“cắm vào” nhiều loại thuật toán (thực nghiệm, chặt chẽ, lôgic mờ, mạng nơ "
               "ron, tùy biến, v.v.) để tạo các mô hình trực tuyến. Việc xác nhận và cập "
               "nhật máy phân tích, cũng như các kỹ thuật SQC để xác nhận và cập nhật "
               "trong phòng thí nghiệm, được tích hợp liền mạch vào Aspen IQ."))
    b.append(p("Kinh tế. Lợi ích trong khoảng $0.10 đến $0.30/bbl tổng lượng cấp liệu "
               "(iC4 + olefin) là điển hình."))
    b.append(p("Các lắp đặt thương mại. AspenTech đã đưa vào vận hành hơn 20 ứng dụng cho "
               "đơn vị ankyl hóa."))
    b.append(p("Tài liệu tham khảo. “Điều khiển ma trận động của một đơn vị ankyl hóa,” "
               "NPRA, tháng 11 năm 1992 (Mobil Oil Corporation, Torrance, California)."))
    b.append(p("Đơn vị cấp phép. Aspen Technology, Inc."))

    # --------------------------------------------- Alkylation (Emerson, p.9)
    b.append(p("<b>Ankyl hóa</b>"))
    b.append(p("Ứng dụng. Một mô hình chặt chẽ của nhà máy ankyl hóa HF (hoặc axit "
               "sulfuric) được sử dụng cùng với trình tối ưu hóa Real-Time Optimizer "
               "trực tuyến của Emerson. Các lời giải từ trình tối ưu hóa cung cấp mục "
               "tiêu cho hệ thống điều khiển ràng buộc dự báo đa biến. Các màn hình đồ "
               "họa được phát triển cho hệ thống quản lý thông tin nhà máy cho phép "
               "người dùng xem kết quả tối ưu hóa từ hầu như bất kỳ đâu trong nhà máy."))
    b.append(p("Real-Time Optimizer có khả năng dùng chính xác cùng một mô hình cho cả "
               "mô phỏng quá trình chặt chẽ và tối ưu hóa trực tuyến. Một công cụ phân "
               "tích kỹ thuật quá trình ngoại tuyến được tạo ra trực tiếp từ việc triển "
               "khai hệ thống tối ưu hóa. Công cụ ngoại tuyến này cho phép người dùng "
               "xem xét các kịch bản “giả sử”, sử dụng một mô hình chặt chẽ đã được tự "
               "hiệu chỉnh bằng dữ liệu nhà máy thực tế."))
    b.append(p("Real-Time Optimizer là một trong những công nghệ điều khiển tiên tiến và "
               "mô hình hóa cung cấp sức mạnh cho kiến trúc nhà máy kỹ thuật số PlantWeb "
               "nhằm mang lại cải thiện về chất lượng và thông lượng."))
    b.append(p("Chiến lược. Hệ thống tối ưu hóa trực tuyến được thiết kế để đáp ứng "
               "nhiều mục tiêu. Các mục tiêu này bao gồm tối đa hóa lợi nhuận của nhà "
               "máy, giám sát hiệu suất thiết bị của nhà máy, giám sát thiết bị đo của "
               "nhà máy và cung cấp thông tin về các dòng trung gian của nhà máy. Các "
               "chức năng cụ thể do hệ thống cung cấp gồm:"))
    b.append(p("• Truyền dữ liệu thời gian thực và điều hòa dữ liệu"))
    b.append(p("• Đối chiếu dữ liệu với nhiều tập dữ liệu"))
    b.append(p("• Ước tính tham số mô hình với nhiều tập dữ liệu"))
    b.append(p("• Mô hình hóa sơ đồ dòng chảy, bao gồm cả định nghĩa sơ đồ dòng chảy con"))
    b.append(p("• Tối ưu hóa kinh tế."))
    b.append(p("Hệ thống con truyền dữ liệu thời gian thực trích xuất thông tin kịp thời "
               "từ hệ thống thông tin nhà máy và thực hiện các chức năng điều hòa dữ liệu "
               "khác nhau như lấy trung bình, kiểm tra giới hạn tuyệt đối và tốc độ thay "
               "đổi, và nhiều kiểm tra trạng thái. Các kết quả tối ưu hóa cũng được "
               "chuyển đến hệ thống điều khiển đa biến bên dưới thông qua hệ thống con "
               "truyền dữ liệu."))
    b.append(p("Việc đối chiếu dữ liệu và ước tính tham số mô hình được thực hiện đồng "
               "thời bằng nhiều tập dữ liệu thông qua phép cực tiểu hóa bình phương nhỏ "
               "nhất. Cùng mô hình như đã nêu ở trên và một hàm mục tiêu phù hợp được "
               "sử dụng. Chức năng này được thực hiện không đồng bộ và song song với các "
               "chức năng khác—bao gồm tối ưu hóa kinh tế, do đó yêu cầu tài nguyên máy "
               "tính có chi phí tương đối thấp. Một cách tiếp cận đặc biệt như thế này "
               "cho phép ước tính đáng tin cậy hơn các tham số mô hình và độ lệch của "
               "thiết bị đo so với các phương pháp dùng một tập dữ liệu duy nhất."))
    b.append(p("Các lĩnh vực lợi ích của hệ thống tối ưu hóa ankyl hóa gồm:"))
    b.append(p("• Hiểu rõ hơn nhà máy hiện hữu và các điểm nghẽn hiện tại"))
    b.append(p("• Triết lý vận hành được cải thiện cho việc tích hợp nhiệt nhằm giảm "
               "tổng chi phí tiện ích"))
    b.append(p("• Chiến lược vận hành tốt hơn dựa trên tính kinh tế chung của nhà máy"))
    b.append(p("• Vận hành quá trình tối ưu thông qua thực thi vòng lặp kín"))
    b.append(p("• Năng lực kiểm tra tốt hơn các thông số hiệu suất thiết bị."))
    b.append(p("Kinh tế. Tăng lợi nhuận trong khoảng từ $0.10 đến $0.20 cho mỗi thùng "
               "alkylat được sản xuất, ngoài các lợi ích của điều khiển tiên tiến. Thời "
               "gian thu hồi vốn của dự án thường chưa đến sáu tháng."))
    b.append(p("Các lắp đặt thương mại. Hệ thống đang vận hành tại một nhà máy lọc dầu "
               "lớn ở Bắc Mỹ."))
    b.append(p("Đơn vị cấp phép. Emerson Process Management."))

    # ------------------------------------------- Alkylation (Honeywell, p.10)
    b.append(p("<b>Ankyl hóa</b>"))
    b.append(p("Ứng dụng. Các đơn vị ankyl hóa mang lại lợi ích điều khiển tiên tiến "
               "đáng kể nhờ tầm quan trọng của số thùng-octan ankyl hóa đối với lợi "
               "nhuận nhà máy lọc dầu, chi phí vận hành cao, động lực học quá trình dài "
               "và các tương tác đa biến. Profit Controller của Honeywell, dựa trên Công "
               "nghệ Điều khiển Dự báo Đa biến Chắc chắn (RMPCT), được sử dụng trong các "
               "ứng dụng này để điều khiển và tối ưu hóa kinh tế. Thuật toán tiên tiến "
               "này giảm thiểu yêu cầu chỉnh định và duy trì điều khiển tốt trong điều "
               "kiện thay đổi và khi có sai số mô hình. Nhận dạng mô hình có sẵn trực "
               "tuyến bằng Profit Stepper và ngoại tuyến bằng Profit Design Studio. "
               "Nhiều Profit Controller có thể được phối hợp động bởi một Profit "
               "Optimizer cấp trên, thiết bị này cũng sử dụng các thuật toán Profit "
               "Controller."))
    b.append(p("Chiến lược. Ứng dụng Profit Controller được cấu hình để điều khiển và "
               "tối ưu hóa các biến sau đây chịu ràng buộc:"))
    b.append(p("• Tỷ lệ iC4/olefin (đơn vị HF) hoặc nồng độ iC4 trong lò phản ứng (đơn vị "
               "axit sunfuric)"))
    b.append(p("• Điều khiển tỷ lệ axit/hydrocarbon"))
    b.append(p("• nC4 trong sản phẩm iC4 tái chu trình"))
    b.append(p("• iC4 trong sản phẩm nC4"))
    b.append(p("• Rvp của alkylat"))
    b.append(p("• C3 trong dòng iC4 tái chu trình"))
    b.append(p("• Tỷ lệ khí thoát ra từ cột stripper/sản phẩm C3."))
    b.append(p("Bộ điều khiển thường thao tác và tối ưu hóa:"))
    b.append(p("• Lưu lượng tuần hoàn iC4"))
    b.append(p("• Lưu lượng tuần hoàn axit"))
    b.append(p("• Lượng olefin cấp liệu"))
    b.append(p("• Áp suất isostripper"))
    b.append(p("• Tải trọng lò đun lại"))
    b.append(p("• Dòng hồi lưu iC4"))
    b.append(p("• Dòng hồi lưu nC4."))
    b.append(p("Có thể phát triển các mô hình suy diễn về chất lượng sản phẩm bằng "
               "Profit SensorPro của Honeywell, một gói mô hình hóa thống kê hiện đại "
               "nhất."))
    b.append(p("Điều khiển tồn kho điều chỉnh tốc độ bổ sung iC4 để kiểm soát lượng iC4 "
               "tồn trong đơn vị ankyl hóa. Thông thường, chức năng điều khiển này bao "
               "gồm duy trì mức của một bình đệm iC4."))
    b.append(p("Có thể bổ sung các phương trình động học phản ứng cơ bản để nâng cao lợi "
               "ích điều khiển và tối ưu hóa bằng ProfitBridge nhằm cập nhật mô hình trực "
               "tuyến. Các mô hình quá trình UniSim của Honeywell hoặc các mô hình của "
               "bên thứ ba khác có thể được tích hợp liền mạch để đạt được lợi ích tối "
               "ưu hóa phi tuyến bền vững. Ngoài ra, hệ thống Tối ưu hóa Thời gian thực "
               "ProfitMax có thể cung cấp các mục tiêu tối ưu hóa trạng thái ổn định cho "
               "Profit Controller và Profit Optimizer."))
    b.append(p("Kinh tế. Dựa trên nhiều cuộc khảo sát quá trình, lợi ích điển hình dao "
               "động từ 10¢/bbl đến 25¢/bbl lượng cấp liệu tươi. Thời gian thu hồi vốn "
               "điển hình của dự án là 6–18 tháng."))
    b.append(p("Các lắp đặt thương mại. Đã triển khai điều khiển trên 17 đơn vị ankyl "
               "hóa. Đã triển khai tối ưu hóa phi tuyến trên hai đơn vị."))
    b.append(p("Đơn vị cấp phép. Honeywell Industry Solutions."))

    # ------------------------------------------- Alkylation (Yokogawa, p.11)
    b.append(p("<b>Ankyl hóa</b>"))
    b.append(p("Ứng dụng. Ankyl hóa HF là một quá trình phổ biến trong nhà máy lọc dầu, "
               "trong đó isobutan và olefin phản ứng với nhau có mặt của chất xúc tác "
               "axit HF để tạo thành nguyên liệu pha xăng có chỉ số octan cao."))
    b.append(p("Chiến lược. Các chiến lược điều khiển tiên tiến cho đơn vị ankyl hóa HF "
               "được thiết kế để tối đa hóa sản xuất alkylat, điều khiển các tỷ lệ thành "
               "phần chính trong lò phản ứng, tránh hình thành các sản phẩm phụ không "
               "mong muốn và đạt được sự tách biệt thích hợp trong các cột phân đoạn "
               "khác nhau của đơn vị ankyl hóa. Các điều khiển cũng ổn định vận hành của "
               "đơn vị ankyl hóa và tránh các xáo trộn đưa axit HF ăn mòn (chất xúc tác) "
               "vào những khu vực không mong muốn của thiết bị quá trình. Các điều "
               "khiển tiên tiến bao gồm các chiến lược sau, có thể được triển khai bằng "
               "kỹ thuật điều khiển điều chỉnh tiên tiến hoặc điều khiển đa biến."))
    b.append(p("Điều khiển lò phản ứng:"))
    b.append(p("• Điều khiển tỷ lệ axit/hydrocarbon"))
    b.append(p("• Điều khiển tỷ lệ isobutan/olefin"))
    b.append(p("• Điều khiển cân bằng lượng cấp liệu cho lò phản ứng"))
    b.append(p("• Điều khiển tổng lượng tồn kho isobutan"))
    b.append(p("• Điều khiển tái sinh axit"))
    b.append(p("• Điều khiển chất lượng dòng của isostripper, cột depropan và cột stripper "
               "HF"))
    b.append(p("Kinh tế. Các điều khiển tiên tiến có thể được thiết kế để đạt được các "
               "lợi ích sau: tăng thông lượng, điều khiển octan chặt chẽ hơn, giảm tổn "
               "thất iC4, giảm tiêu thụ axit, giảm thiểu HF trong alkylat và giảm tiêu "
               "thụ tiện ích phân đoạn."))
    b.append(p("Các lắp đặt thương mại. Công nghệ điều khiển tiên tiến này đã được lắp "
               "đặt tại ba nhà máy lọc dầu."))
    b.append(p("Đơn vị cấp phép. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(3, F.fig_f023()))
    b.append(note("<b>Đặc điểm của bản in.</b> Mục Ankyl hóa đầu tiên in nhầm một từ cho "
                  "các bộ tiếp xúc; mục của Honeywell viết liền tên một sản phẩm; và "
                  "hình cuối ghi nhầm nhãn một bình thiết bị. Bản dịch dùng thuật ngữ "
                  "kỹ thuật đúng theo ngữ cảnh."))

    return "".join(b)


def body_en():
    b = []

    # ------------------------------------------------ Acrylonitrile recovery
    b.append(p("<b>Acrylonitrile recovery</b>"))
    b.append(p("Application. IntellOpt’s acrylonitrile recovery advanced process control "
               "applies the GMAXC multivariable predictive controller to achieve quality "
               "and economic goals while respecting safety and equipment limitations."))
    b.append(p("Strategy. A single GMAXC controller handles separation in both the "
               "absorber and recovery column. The primary control strategies are:"))
    b.append(p("• Minimize acrylonitrile loss in the absorber overhead"))
    b.append(p("• Maintain crude acrylonitrile quality in the recovery column overhead"))
    b.append(p("• Minimize acrylonitrile loss in the acetonitrile side draw from the "
               "recovery column"))
    b.append(p("• Minimize refrigeration use while maintaining vaporization of process "
               "ammonia feed to the reactors."))
    b.append(p("Seamless integration between the GMAXC multivariable predictive control "
               "software and Hyprotech’s HYSYS dynamic simulator allows plant testing, "
               "dynamic model identification and controller simulation to be accomplished "
               "in a virtual plant environment with minimal impact on the operating plant."))
    b.append(p("Computer platform. To reduce hardware and interface costs, the GMAXC "
               "controller can be implemented on PC/Windows systems with an OPC, DDE or "
               "PI-API interface."))
    b.append(p("Economics. Benefits include improved yields, energy savings and increased "
               "throughput. A payback period of one year was achieved for an implementation "
               "that included a dynamic simulator for controller development."))
    b.append(p("Commercial installations. This GMAXC multivariable predictive controller "
               "has been implemented on one acrylonitrile plant using the dynamic simulator "
               "interface."))
    b.append(p("Licensor. Intelligent Optimization Group."))
    b.append(fig(1, F.fig_f021()))
    b.append(note("<b>Source note.</b> The text extraction inserts control characters that "
                  "split many words mid-word (for example 'con-trol', 'simula-tion', "
                  "'model-ing'); the printed pages show continuous words, so the stray "
                  "hyphens are removed here."))
    b.append(note("<b>Site chrome.</b> 'home process index company index' and 'CLICK HERE "
                  "to e-mail for more information' repeat at the top and bottom of every "
                  "source page; they are site navigation and a mail link, not handbook "
                  "prose, and are omitted."))

    # ---------------------------------------------------------- Adiponitrile
    b.append(p("<b>Adiponitrile</b>"))
    b.append(p("Application. An Emerson Real-Time Optimizer has been applied to a major "
               "adiponitrile (ADN) production unit. The process is the electrochemical "
               "reaction of acrylonitrile (AN) within an electrolytic cell. The reaction "
               "occurs by the electrohydrodimerization of AN to ADN, with yield driven "
               "primarily by current input. Real-Time Optimizer enables operators to "
               "determine and maintain the most cost-effective operating point of the "
               "plant."))
    b.append(p("In addition, the Real-Time Optimizer’s process model provides regular "
               "performance monitoring for the reactor packages and other process "
               "equipment. Performance degradation can be tracked against new or clean "
               "condition, factors influencing equipment life and reliability can be "
               "monitored, and maintenance programs can be planned to minimize lost "
               "production or process disruption."))
    b.append(p("Real-Time Optimizer is one of the technologies that powers Emerson’s "
               "PlantWeb digital plant architecture to optimize plant throughput and "
               "improve availability, at the same time reducing operations and maintenance "
               "costs."))
    b.append(p("Strategy. Major elements of the optimizer are the reactor models, which "
               "were adapted for use in a real-time simulation model, incorporating the "
               "essential performance parameters to monitor reactor performance over time "
               "and operating conditions. In operation, the setpoints for each reactor are "
               "the current fed to that reactor, and each of these is allowed to vary "
               "between operating ranges."))
    b.append(p("Since each reactor will be in a different condition as a result of "
               "degradation through fouling, erosion and short circuiting, the optimizer "
               "chooses the appropriate conditions to operate each individual reactor "
               "depending on its condition, and to the natural optimum at which each cell "
               "is producing the ADN at lowest specific power consumption—depending on "
               "the package condition and plant overall requirements. In addition, there "
               "is scope to control AN concentration, which affects the yield and "
               "selectivity of the reactions in the feed electrolyte for each system. The "
               "salt concentration can also be changed to affect the conductivity and "
               "reduce power consumption."))
    b.append(p("In establishing optimum operation, the optimizer considers the changing "
               "price structure for electricity and ensures that operating strategy is "
               "consistent with power tariff structures."))
    b.append(p("Benefits. The direct benefit from the implementation is improved operating "
               "margin, with the optimizer regularly providing directional improvements "
               "in margin as requirements, power costs and equipment performance changes. "
               "Other tangible benefits are much more effective monitoring of plant "
               "constraints and performance. The real-time model provides a “current” "
               "representation of the process and its constraints, against which "
               "debottlenecking, cleaning and other projects can be evaluated."))
    b.append(p("Since the optimizer provides “shadow prices” for limiting constraints, it "
               "is possible to rapidly assess the cost benefit of investment or maintenance "
               "programs as well as identify the best investment opportunities. Performance "
               "monitoring provides operations and maintenance groups with opportunities "
               "to identify better operating and maintenance strategies. Performance "
               "monitoring also offers “soft sensor” information that can guide operation "
               "between laboratory test cycles, avoid or defer analyzer investment, or "
               "provide information where environments are too aggressive for "
               "instrumentation. Finally, the data reconciliation features of Real-Time "
               "Optimizer provide a fast and effective way of screening out bad data and "
               "identifying drifting or failed instruments."))
    b.append(p("Commercial installations. The technology has been implemented on a "
               "commercial unit."))
    b.append(p("Licensor. Emerson Process Management."))

    # ------------------------------------------------ Alarm management system
    b.append(p("<b>Alarm management system</b>"))
    b.append(p("Application. IntellOpt’s DEA (Decipher for Events and Alarms) is a "
               "comprehensive alarm management system for collecting, archiving, "
               "displaying, interpreting and managing process alarms and events (A&amp;Es), "
               "including metrics for alarm system performance. DEA is a very robust "
               "application and has been field tested in conditions involving over "
               "30,000 A&amp;Es per day."))
    b.append(p("Strategy. The DEA package consists of five components:"))
    b.append(p("• DEA_OPCClient to collect (via industry standard OPC or serial interface) "
               "and archive A&amp;Es in a relational database as they occur in real time. "
               "Alarms can be filtered via attributes and station numbers, and the alarm "
               "message can also be parsed before archiving."))
    b.append(p("• DEA_Viewer to view/scroll A&amp;Es as they occur in real time based on "
               "the user’s filter settings. Repeat and redundant alarms are highlighted."))
    b.append(p("• DEA_Report to analyze and study historical A&amp;Es via Excel. Ten "
               "standard reports are preconfigured to provide graphical and tabular "
               "information on most frequent alarms, parent/child relationship, alarm "
               "metrics, operator response time, etc. Other user-specific reports can be "
               "added via VBA."))
    b.append(p("• DEA_Advisor to help identify associated/root causes and to suggest "
               "operator actions for the condition under alarm. The knowledge base can be "
               "gradually built via simple fill-in-the-blank-type entries as time permits "
               "and experience is gained. As an extension, the DEA can be linked with an "
               "historian to verify and highlight the actual cause from a list of possible "
               "causes."))
    b.append(p("• DEA_Configurator to set up dynamic alarm suppression and reset alarm "
               "limits based on operating modes"))
    b.append(p("• Installation, interfacing and user training can normally be completed "
               "between 1 and 2 weeks."))
    b.append(p("Economics. Benefits are improving operator productivity, identifying "
               "malfunctioning instrumentation, raising operational safety levels and "
               "reducing unplanned shutdowns."))
    b.append(p("Commercial installations. This application has been installed on four "
               "plants."))
    b.append(p("Licensor. Intelligent Optimization Group."))
    b.append(fig(2, F.fig_f022()))
    b.append(note("<b>Figure artwork.</b> The text extraction of the Alarm management system "
                  "page contains a run of replacement characters where the printed page "
                  "shows the DEA component diagram; the figure is redrawn as Figure 2 "
                  "instead of reproducing that garbled text."))

    # -------------------------------------------- Alkylation (AspenTech, p.8)
    b.append(p("<b>Alkylation</b>"))
    b.append(p("Application. The dynamics of the alkylation unit contactors and distillation "
               "train present a complex control application. This is due to long delay "
               "times in product and recycle isobutane purities coupled with rapid "
               "contactor temperature and refrigeration system response times. Aspen "
               "Technology’s DMCplus alkylation control package is ideally suited for "
               "this application, and can be applied to both sulfuric and hydrofluoric "
               "acid alkylation operations. The DMCplus constrained multivariable "
               "application significantly improves unit performance by maximizing unit "
               "throughput and propane and isobutane recovery, while reducing product "
               "quality variability and energy consumption."))
    b.append(p("Control strategy. A single DMCplus controller is configured for the entire "
               "plant including contactors, refrigeration, acid/hydrocarbon settlers and "
               "fractionator systems. All significant constraints are handled explicitly. "
               "The controller responds to all significant unit interactions, accounts "
               "for unit constraints, handles both fast- and slow-controlled variable "
               "dynamics, maximizes throughput, improves yields, reduces product quality "
               "variability and minimizes process upsets."))
    b.append(p("The controller performs a thorough constrained optimization calculation at "
               "each controller execution. Operating simultaneously at the optimal "
               "iC4/olefin ratio, contactor, refrigeration compressor and fractionation "
               "constraints maximize unit profitability. The DMCplus controller adjusts "
               "total unit olefin feed, contactor feed rates, iC4 make-up and recycle, "
               "fractionation train reflux, temperatures and pressures. Primary controlled "
               "variables are the iC4/olefin ratio, propane, isobutane and normal butane "
               "product purities, and alkylate Rvp. In addition, contactor temperatures "
               "and refrigerant constraints are often important unit limitations."))
    b.append(p("Product quality models are implemented using the Aspen IQ inferential "
               "sensor package. The flexible client/server allows the user to “plug in” a "
               "variety of engines (empirical, rigorous, fuzzy logic, neural net, custom, "
               "etc.) to generate the online models. Analyzer validation and update, as "
               "well as SQC techniques for laboratory validation and update, are seamlessly "
               "incorporated into Aspen IQ."))
    b.append(p("Economics. Benefits in the range of $0.10 to $0.30/bbl of total feed "
               "(iC4 + olefin) are typical."))
    b.append(p("Commercial installations. AspenTech has commissioned more than 20 "
               "alkylation unit applications."))
    b.append(p("Reference. “Dynamic Matrix Control of an Alkylation Unit,” NPRA, November "
               "1992 (Mobil Oil Corporation, Torrance, California)."))
    b.append(p("Licensor. Aspen Technology, Inc."))

    # --------------------------------------------- Alkylation (Emerson, p.9)
    b.append(p("<b>Alkylation</b>"))
    b.append(p("Application. A rigorous model of an HF (or sulfuric acid) alkylation plant "
               "is used with Emerson’s online Real-Time Optimizer. Solutions from the "
               "optimizer provide targets for the multivariable predictive constraint "
               "control system. Graphic displays developed for the plant information "
               "management system allow users to view optimizer results from virtually "
               "anywhere in the plant."))
    b.append(p("The Real-Time Optimizer has the ability to use exactly the same model for "
               "rigorous process simulation as well as online optimization. An offline "
               "process engineering analysis tool is produced directly from the "
               "implementation of the optimization system. This offline tool allows users "
               "to examine “what-if” scenarios, using a rigorous model that has been "
               "auto-tuned with real plant data."))
    b.append(p("Real-Time Optimizer is one of the advanced control and modeling technologies "
               "that powers PlantWeb digital plant architecture to deliver quality and "
               "throughput improvements."))
    b.append(p("Strategy. The online optimization system is designed to meet multiple "
               "objectives. These include maximizing plant profitability, plant equipment "
               "performance monitoring, plant instrument monitoring and providing "
               "information on intermediate plant streams. Specific functions provided by "
               "the system include:"))
    b.append(p("• Real-time data transfer and data conditioning"))
    b.append(p("• Data reconciliation with multiple data sets"))
    b.append(p("• Model parameter estimation with multiple data sets"))
    b.append(p("• Flowsheet modeling including sub-flowsheet definitions"))
    b.append(p("• Economic optimization."))
    b.append(p("The real-time data transfer subsystem extracts timely information from the "
               "plant information system and performs various data conditioning functions "
               "such as averaging, absolute and rate of change limit validation, and a "
               "variety of status checks. Optimization outputs are also transported to the "
               "underlying multivariable control system through the data transfer "
               "subsystem."))
    b.append(p("Data reconciliation and model parameter estimation are performed "
               "simultaneously using multiple data sets by performing a least squares "
               "minimization. The same model mentioned above and an appropriate objective "
               "function are employed. This function is performed asynchronously and in "
               "parallel with other functions—including economic optimization, thus "
               "requiring reasonably low-cost computer resources. A unique approach such "
               "as this allows for more reliable estimates of model parameters and "
               "instrument offsets compared to single data set methods."))
    b.append(p("Benefit areas for the alkylation optimization system include:"))
    b.append(p("• Better understanding of the existing plant and its current bottlenecks"))
    b.append(p("• Improved operating philosophy for the heat integration to minimize "
               "overall utility costs"))
    b.append(p("• Better operating strategies based on overall plant economics"))
    b.append(p("• Optimal process operation through closed-loop execution"))
    b.append(p("• Improved ability to check on equipment performance parameters."))
    b.append(p("Economics. Increase in profit of between $0.10 and $0.20 per barrel "
               "alkylate produced over and above APC benefits. Project payback is "
               "typically less than six months."))
    b.append(p("Commercial installations. The system is operating at a major North American "
               "refinery."))
    b.append(p("Licensor. Emerson Process Management."))

    # ------------------------------------------- Alkylation (Honeywell, p.10)
    b.append(p("<b>Alkylation</b>"))
    b.append(p("Application. Alkylation units provide significant advanced control benefits "
               "because of the importance of alkylation octane-barrels to refinery "
               "profitability, expensive operating costs, long process dynamics and "
               "multivariable interactions. Honeywell’s Profit Controller, based on Robust "
               "Multivariable Predictive Control Technology (RMPCT), is used in these "
               "applications for control and economic optimization. This advanced algorithm "
               "minimizes tuning requirements and maintains good control under changing "
               "conditions and model error. Model identification is available online using "
               "Profit Stepper and offline using Profit Design Studio. Multiple Profit "
               "Controllers can be dynamically coordinated by an upper-level Profit "
               "Optimizer, which also uses Profit Controller algorithms."))
    b.append(p("Strategy. The Profit Controller application is configured to control and "
               "optimize the following variables subject to constraints:"))
    b.append(p("• iC4/olefin ratio (HF unit) or reactor iC4 concentration (sulfuric acid "
               "unit)"))
    b.append(p("• Acid/hydrocarbon ratio control"))
    b.append(p("• nC4 in the iC4 recycle product"))
    b.append(p("• iC4 in the nC4 product"))
    b.append(p("• Alkylate Rvp"))
    b.append(p("• C3 in the iC4 recycle stream"))
    b.append(p("• Stripper offgas/C3 product ratio."))
    b.append(p("The controller typically manipulates and optimizes:"))
    b.append(p("• iC4 circulation rate"))
    b.append(p("• Acid circulation rate"))
    b.append(p("• Olefin feed"))
    b.append(p("• Isostripper pressure"))
    b.append(p("• Reboiler duties"))
    b.append(p("• iC4 reflux"))
    b.append(p("• nC4 reflux."))
    b.append(p("Inferential models of product qualities can be developed using "
               "Honeywell’s Profit SensorPro, a state-of-the-art statistical modeling "
               "package."))
    b.append(p("Inventory control adjusts the iC4 make-up rate to control the iC4 inventory "
               "in the alkylation unit. Typically, this control function consists of "
               "maintaining the level of an iC4 surge vessel."))
    b.append(p("The addition of fundamental kinetic reaction equations may be applied to "
               "enhance control and optimization benefits using ProfitBridge for online "
               "model updating. Honeywell’s UniSim process models or other third-party "
               "models can be integrated seamlessly to achieve sustainable nonlinear "
               "optimization benefits. In addition, the ProfitMax Real-Time Optimization "
               "system can provide steady-state optimization targets to Profit Controller "
               "and Profit Optimizer."))
    b.append(p("Economics. Based on numerous process surveys, typical benefits range from "
               "10¢/bbl to 25¢/bbl of fresh feed. Typical project payback periods are "
               "6–18 months."))
    b.append(p("Commercial installations. Controls have been implemented on 17 alkylation "
               "units. Nonlinear optimization has been implemented on two units."))
    b.append(p("Licensor. Honeywell Industry Solutions."))

    # ------------------------------------------- Alkylation (Yokogawa, p.11)
    b.append(p("<b>Alkylation</b>"))
    b.append(p("Application. HF alkylation is a common refinery process in which isobutane "
               "and olefins are reacted in the presence of an HF acid catalyst to form "
               "high-octane gasoline blending stock."))
    b.append(p("Strategy. Advanced control strategies for the HF alkylation unit are "
               "designed to maximize alkylate production, control key reactor component "
               "ratios, avoid the formation of undesirable by-products, and obtain proper "
               "separation in the various alky unit fractionators. The controls also "
               "stabilize alkylation unit operation and avoid upsets which convey "
               "corrosive HF acid (the catalyst) into undesired areas of the process "
               "equipment. The advanced controls include the following strategies which "
               "can be implemented via advanced regulatory techniques or multivariable "
               "control."))
    b.append(p("Reactor controls:"))
    b.append(p("• Acid-to-hydrocarbon ratio control"))
    b.append(p("• Isobutane-to-olefin ratio control"))
    b.append(p("• Reactor feed balancing control"))
    b.append(p("• Total isobutane inventory control"))
    b.append(p("• Acid regeneration control"))
    b.append(p("• Isostripper, depropanizer &amp; HF stripper stream quality controls"))
    b.append(p("Economics. Advanced controls can be designed to achieve the following "
               "benefits: increased throughput, tighter octane control, reduced iC4 loss, "
               "reduced acid consumption, minimization of HF in alkylate, and reduced "
               "fractionation utilities consumption."))
    b.append(p("Commercial installations. This advanced control technology has been "
               "installed in three refineries."))
    b.append(p("Licensor. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(3, F.fig_f023()))
    b.append(note("<b>Printed-source quirks.</b> The first Alkylation entry prints "
                  "'contractors' where context requires contactors; the Honeywell entry "
                  "runs 'Profit Controller application' together; and the last figure "
                  "labels a vessel 'Regent.' (compare 'Regen.'). The translation uses the "
                  "intended technical terms."))

    return "".join(b)
