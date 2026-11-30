# -*- coding: utf-8 -*-
from hp_common import fig, note, p
import hpfig03 as F


def body_vi():
    b = []

    # ---- Blending, Emerson (PDF pp. 26-27) ----
    b.append(p("<b>Pha trộn</b>"))
    b.append(p("<b>Ứng dụng.</b> Gói SmartProcess® Blend Control and Optimization "
               "cung cấp một bộ mô-đun đầy đủ chức năng cho các thiết bị pha trộn trực "
               "tuyến dùng cho xăng, diesel, nhựa đường, dầu bôi trơn hoặc các thiết bị "
               "pha trộn sản phẩm đa dòng khác. Các chức năng tiêu chuẩn gồm tăng giảm "
               "dần, điều chỉnh nhịp và điều khiển tỷ lệ cho tới 12 thành phần, cũng "
               "như trình tự khởi động/dừng để tự động hóa việc thực hiện một lần pha "
               "trộn. Các mô-đun tùy chọn gồm điều khiển hiệu chỉnh bằng máy phân tích, "
               "quản lý lệnh pha trộn, giám sát tồn kho bình chứa, định tuyến thành "
               "phần, kiểm soát chất lượng pha trộn và tối ưu hóa trực tuyến lẫn ngoại "
               "tuyến."))
    b.append(p("<b>Chiến lược điều khiển.</b> Gói phần mềm điều chỉnh lưu lượng các "
               "thành phần để duy trì các tỷ lệ mục tiêu do người vận hành hoặc một "
               "chức năng cấp cao hơn thiết lập. Mục tiêu lưu lượng tổng được duy trì "
               "chừng nào tất cả các bộ điều khiển lưu lượng còn nằm trong giới hạn vị "
               "trí van cực đại và cực tiểu. Điều khiển vòng kín chất lượng sản phẩm "
               "được thực hiện thông qua điều khiển hiệu chỉnh bằng máy phân tích cho "
               "tối đa hai chỉ tiêu chất lượng, hoặc mô-đun Blend Quality Control (BQC) "
               "cho tối đa 25 biến chất lượng. Mô-đun BQC dùng một bộ mô hình pha trộn "
               "phi tuyến và thuật toán tối ưu hóa chung để tìm tập tỷ lệ tốt nhất "
               "giúp giảm thiểu độ lệch có trọng số so với tất cả các mục tiêu chất "
               "lượng. Có sẵn một mô-đun tối ưu hóa pha trộn để tối ưu lần pha trộn "
               "hiện tại theo chi phí thấp nhất, độ lệch nhỏ nhất so với công thức đã "
               "định hoặc một mục tiêu khác. Gói tối ưu hóa có thể dùng ở chế độ ngoại "
               "tuyến để phân tích các kịch bản giả định hoặc ở chế độ trực tuyến để tự "
               "động đặt tỷ lệ mục tiêu nhằm đạt được lô hàng tối ưu, đúng quy cách. "
               "Kết quả từ máy phân tích trực tuyến cung cấp phản hồi cho điều khiển "
               "hiệu chỉnh, các chức năng tích hợp chất lượng và bộ tối ưu hóa trực "
               "tuyến."))
    b.append(p("Cũng có sẵn mô-đun Quản lý lệnh pha trộn để quản lý toàn bộ vòng đời "
               "của lệnh pha trộn và cung cấp các chức năng báo cáo cần thiết. Giao "
               "diện Excel tiêu chuẩn tạo liên kết tới bảng tính của Blend Planner, cho "
               "phép xác định các lệnh pha trộn. Cơ sở dữ liệu lệnh pha trộn được kết "
               "nối với bảng điều khiển vận hành của hệ thống DeltaV để các lệnh có thể "
               "được tự động chọn và thực thi từ danh sách công việc. Lượng thành phần "
               "sử dụng thực tế và thông tin chất lượng được truy xuất khi kết thúc lần "
               "pha trộn và được lưu cùng lệnh pha trộn đã hoàn thành để phục vụ báo "
               "cáo."))
    b.append(p("Các mô-đun tồn kho bình chứa cung cấp tính toán đo mức bình tự động, "
               "cảnh báo và màn hình hiển thị. Các chức năng theo dõi chất lượng bình "
               "chứa quản lý mọi tập dữ liệu chất lượng liên quan đến bình chứa thành "
               "phần hoặc bình chứa thành phẩm, dùng tất cả mẫu thí nghiệm, máy phân "
               "tích trực tuyến và mô hình dự báo chất lượng pha trộn sẵn có."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Nhiều mô-đun công nghệ của gói "
               "SmartProcess Blend Control and Optimization đã được dùng cùng các hệ "
               "thống tự động hóa số DeltaV trên bảy thiết bị pha trộn tại năm địa "
               "điểm trên toàn thế giới. Các phiên bản trước trên nền tảng DCS cũ đã "
               "được triển khai cho hơn tám khách hàng."))
    b.append(p("<b>Lợi ích.</b> Công nghệ điều khiển tiên tiến này mang lại cải thiện "
               "đáng kể về tổng chi phí pha trộn và hao hụt chất lượng, đồng thời giảm "
               "số lô không đạt quy cách cần điều chỉnh hoặc pha trộn lại. Các nhà máy "
               "lọc dầu cũng có thể sản xuất tỷ lệ cao hơn các loại sản phẩm có giá "
               "trị hơn, chẳng hạn các lô xăng tái pha chế. Khách hàng cho biết mức cải "
               "thiện đạt $0.10 – $0.20 mỗi thùng cho các công nghệ này."))
    b.append(p("<b>Pha trộn (tiếp theo)</b>"))
    b.append(p("<b>Đơn vị cấp phép.</b> Emerson Process Management."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR của các trang in ngắt nhiều từ ở "
                  "cuối dòng (ví dụ 'prod-uct', 'con-trollers' và 'cal-culations') và "
                  "dùng các ký tự vùng riêng cùng một vùng văn bản bị lỗi trích từ hình "
                  "ảnh thay cho dấu đầu dòng và mũi tên 'Continued'. Đoạn Lợi ích kéo "
                  "dài từ trang 26 sang trang 27; tiêu đề in 'Blending, continued' ở "
                  "đầu trang 27 được giữ lại. Những chỗ này đã được ghép lại và hiển "
                  "thị bằng dấu thông thường trong bản dịch."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Dải màu xanh 'CLICK HERE to e-mail for "
                  "more information' ở cuối trang là đồ họa tài trợ của trang web, "
                  "không phải nội dung của sổ tay; nó được bỏ qua trong bản dịch."))
    b.append(fig(4, F.fig_f034()))

    # ---- Blending, Honeywell (PDF p. 28) ----
    b.append(p("<b>Pha trộn</b>"))
    b.append(p("<b>Ứng dụng.</b> Mục tiêu chính của hoạt động pha trộn là chuẩn bị các "
               "sản phẩm đáp ứng quy cách và tối đa hóa lợi nhuận pha trộn bằng cách "
               "giảm thiểu hao hụt chất lượng và việc pha trộn lại. Thường thì người ta "
               "dùng hai hoặc ba mô-đun cho việc pha trộn:"))
    b.append(p("• Blend Ratio Control (BRC)"))
    b.append(p("• Blend Property Control (BPC)"))
    b.append(p("• Tối ưu hóa lập kế hoạch và điều phối pha trộn đa giai đoạn (BLEND)."))
    b.append(p("BRC điều chỉnh điểm đặt của các bộ điều khiển lưu lượng để đảm bảo lưu "
               "lượng và thể tích tổng của thiết bị pha trộn trực tuyến đúng mục tiêu "
               "và duy trì áp suất đường góp pha trộn."))
    b.append(p("Các thao tác theo trình tự gồm khởi động và dừng bơm tự động, tăng giảm "
               "dần lưu lượng pha trộn tổng, các liên kết và cắt ngắt để xử lý các lần "
               "khởi động, cũng như dừng máy bình thường và khẩn cấp. Cảnh báo được "
               "cung cấp dưới nhiều hình thức."))
    b.append(p("Các phép tính đặc biệt gồm tính chất thành phần theo thể tích, sai số "
               "tính chất tích lũy và hiệu chuẩn đồng hồ đo lưu lượng tuabin."))
    b.append(p("BPC tối ưu các lần pha trộn theo chi phí thấp nhất, hao hụt chất lượng "
               "và độ lệch so với công thức, hoặc bất kỳ tổ hợp nào của các yếu tố này, "
               "đồng thời đảm bảo quy cách sản phẩm và các ràng buộc khác được duy trì. "
               "Việc tối ưu hóa được thực hiện trực tuyến theo thời gian thực dựa trên "
               "phản hồi của máy phân tích. Mô-đun BPC có bộ tối ưu phi tuyến liên tục "
               "giám sát BRC và lập lại công thức bằng dữ liệu quá trình hiện tại. Vì "
               "vậy, BPC và BRC có thể được xem như một bộ điều khiển pha trộn đa biến "
               "động."))
    b.append(p("Open BPC dành cho các hệ thống điều khiển pha trộn không dùng BRC. Ngoài "
               "khả năng kết nối với các DCS khác nhau qua OPC, OpenBPC còn cho phép "
               "dùng các bộ tối ưu khác, pha trộn chạy liên tục, tối ưu hóa nhiều thiết "
               "bị pha trộn và tối ưu hóa ngoại tuyến."))
    b.append(p("BLEND là bộ tối ưu hóa toàn cục đa chu kỳ, đa sản phẩm cho hoạt động "
               "pha trộn, bao gồm mua và bán nguyên liệu pha trộn, nhằm tối đa hóa biên "
               "lợi nhuận của nhà máy lọc dầu."))
    b.append(p("<b>Kinh tế.</b> Các điều khiển pha trộn tiên tiến giảm hao hụt chất "
               "lượng và gần như loại bỏ nhu cầu pha trộn lại. Theo kinh nghiệm của "
               "khách hàng, mức tiết kiệm tiềm năng nằm trong khoảng 5–50 xu mỗi thùng. "
               "Sau đây là các ví dụ về mục tiêu hao hụt chất lượng điển hình:"))
    b.append(p("• Chỉ số octan xăng"))
    b.append(p("• Áp suất hơi Reid (Rvp) 0.15 psia hoặc 0.01 kg/cm2"))
    b.append(p("• Điểm đục của chất chưng cất 1.0°F (0.5°C)"))
    b.append(p("• Độ nhớt dầu nhiên liệu 5 cSt."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Được triển khai tại hơn 140 địa điểm để "
               "điều khiển tỷ lệ và tại hơn 80 địa điểm để tối ưu hóa."))
    b.append(p("<b>Đơn vị cấp phép.</b> Honeywell Industry Solutions."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'profi-tability' và 'calibra-tion') và dùng dải màu xanh tài trợ ở "
                  "cuối trang; bản dịch ghép lại các từ và bỏ qua dải màu này."))
    b.append(fig(5, F.fig_f035()))

    # ---- Blending, Technip (PDF p. 29) ----
    b.append(p("<b>Pha trộn</b>"))
    b.append(p("<b>Ứng dụng.</b> Công nghệ quản lý và điều khiển pha trộn của Technip "
               "tích hợp điều phối ngắn hạn đa lần pha trộn; điều khiển đa biến xăng, "
               "chất chưng cất và nhiên liệu; và quang phổ NIR tiên tiến nhằm tối đa "
               "hóa lợi nhuận từ việc sản xuất các sản phẩm lọc dầu hoàn chỉnh."))
    b.append(p("<b>Chiến lược điều khiển.</b> Các thành phần chính của gói công nghệ "
               "này gồm:"))
    b.append(p("• Hệ thống điều phối FORWARD để tối ưu các lần pha trộn tương lai và "
               "tạo các lệnh pha trộn"))
    b.append(p("• Hệ thống điều khiển và tối ưu hóa đa biến trực tuyến ANAMEL dùng "
               "phản hồi từ các máy phân tích trực tuyến (máy quang phổ ASTM hoặc "
               "FTNIR) để giảm thiểu hao hụt chất lượng và tạo cơ hội chứng nhận sản "
               "phẩm trực tuyến"))
    b.append(p("• Đối với pha trộn xăng, công nghệ TOPNIR độc quyền để xác định với tần "
               "số cao RON, MON, độ bay hơi, Rvp, % benzen và các tính chất chưng "
               "cất, cùng với chỉ số pha trộn của các thành phần pha trộn"))
    b.append(p("• Đối với pha trộn dầu gasoil, công nghệ TOPNIR độc quyền để xác định "
               "số cetan, chỉ số cetan, tỷ lệ phần trăm hydrocarbon thơm đa vòng, phép "
               "chưng cất ASTM, CFPP, điểm đục, điểm đông đặc và điểm cháy, cùng với "
               "chỉ số pha trộn của các thành phần trong nhóm chất chưng cất trung "
               "gian."))
    b.append(p("<b>Kinh tế.</b> Lợi ích chính của gói công nghệ này đến từ cách tiếp "
               "cận tích hợp giữa các chức năng lập kế hoạch, điều phối và điều khiển. "
               "Một ưu điểm lớn khác là việc dùng công nghệ TOPNIR để cung cấp chỉ số "
               "pha trộn cập nhật và nguồn xác định chất lượng chính xác, tần số cao "
               "đáng tin cậy tại đường góp pha trộn và trên các thành phần. Các nguồn "
               "lợi ích chính là:"))
    b.append(p("• Thực thi các mục tiêu lập kế hoạch và sử dụng thành phần tối ưu theo "
               "thời gian nhờ FORWARD"))
    b.append(p("• Hao hụt chất lượng tối thiểu nhờ ANAMEL"))
    b.append(p("• Giảm đầu tư thiết bị đo và chi phí vận hành nhờ TOPNIR"))
    b.append(p("• Tăng tính linh hoạt vận hành nhờ chứng nhận trực tuyến từ ANAMEL và "
               "TOPNIR."))
    b.append(p("<b>Các lắp đặt thương mại của Technip.</b> Công nghệ này đã hoặc đang "
               "được triển khai ở các mức độ tích hợp khác nhau tại nhiều nhà máy lọc "
               "dầu ở châu Âu, châu Phi và Trung Đông."))
    b.append(p("<b>Đơn vị cấp phép.</b> • FORWARD: Technip France • ANAMEL: Total • "
               "TOPNIR: Topnir Systems."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR dùng ký tự mũi tên vùng riêng làm "
                  "dấu đầu dòng trong danh sách lợi ích và ngắt từ ở cuối dòng (ví dụ "
                  "'spec-trometer' và 'distilla-tion'); bản dịch dùng dấu đầu dòng "
                  "thông thường và ghép lại các từ. Dải màu xanh tài trợ được bỏ qua."))
    b.append(fig(6, F.fig_f036()))

    # ---- Blending, Invensys (PDF p. 30) ----
    b.append(p("<b>Pha trộn</b>"))
    b.append(p("<b>Ứng dụng.</b> Blend Optimization and Supervisory System (BOSS) là "
               "ứng dụng tối ưu hóa trực tuyến, thời gian thực, dựa trên ràng buộc để "
               "pha trộn các sản phẩm lọc dầu có giá trị cao như xăng và dầu diesel, "
               "cũng như pha trộn dầu thô. BOSS cung cấp tỷ lệ pha trộn hoặc điểm đặt "
               "lưu lượng tối ưu cho các thành phần pha trộn, dựa trên các phép đo "
               "chất lượng dòng trực tuyến thời gian thực (dùng Process MRA của "
               "Invensys hoặc các máy phân tích khác) hoặc kết quả phân tích trong "
               "phòng thí nghiệm. Điều này giúp các nhà máy lọc dầu đạt lợi nhuận cao "
               "nhất trong hoạt động pha trộn. BOSS là ứng dụng độc lập với nền tảng "
               "DCS, được thiết kế sẵn bằng một cơ sở dữ liệu quan hệ có sẵn trên "
               "thị trường. BOSS tích hợp với các ứng dụng khác của Invensys để cung "
               "cấp giải pháp quản lý toàn diện cho các khu vực ngoài thiết bị chính."))
    b.append(p("<b>Mô tả.</b> BOSS giải quyết các vấn đề liên quan đến độ phức tạp pha "
               "trộn tăng lên do các yêu cầu tái pha chế mới và các quy định bắt buộc "
               "về môi trường. BOSS làm được điều này bằng cách tận dụng tối đa không "
               "gian điều khiển sẵn có và đồng thời tối ưu hóa nhiều đường góp pha "
               "trộn độc lập trong toàn bộ nhóm pha trộn."))
    b.append(p("Ứng dụng BOSS điều khiển tiên tiến đồng bộ hóa và xác thực liên tục mọi "
               "tín hiệu đầu vào từ máy phân tích. Lần pha trộn được tối ưu hóa liên "
               "tục trong không gian điều khiển và các điểm đặt điều khiển mới được "
               "tính toán sau mỗi chu kỳ điều khiển. Ứng dụng vận hành ở chế độ mở "
               "(tư vấn) hoặc chế độ đóng. Hàm mục tiêu của bộ tối ưu hóa mang lại "
               "tính linh hoạt bằng cách điều khiển dựa trên bất kỳ tổ hợp nào sau "
               "đây:"))
    b.append(p("• Tối ưu hóa dựa trên chi phí thành phần thuần túy hoặc hao hụt chất "
               "lượng"))
    b.append(p("• Hình phạt bất đối xứng cho độ lệch công thức theo từng thành phần"))
    b.append(p("• Hình phạt bất đối xứng cho độ lệch tính chất theo từng chỉ tiêu chất "
               "lượng."))
    b.append(p("Trong trường hợp vận hành bị ràng buộc quá mức, hệ thống BOSS Advice "
               "cung cấp cho người vận hành các giải pháp thay thế đã được xếp theo "
               "thứ tự ưu tiên. BOSS cũng cung cấp điều khiển tính chất tuân thủ các "
               "tiêu chuẩn tái pha chế EPA Simple Model và EPA Complex Model. Các tính "
               "năng của ứng dụng điều khiển pha trộn tiên tiến Invensys BOSS gồm:"))
    b.append(p("Tối ưu hóa trực tuyến thực sự tạo ra các sản phẩm pha trộn cuối cùng "
               "theo cách đáp ứng quy cách chất lượng với chi phí thấp nhất có thể. "
               "Các mục tiêu chất lượng tối ưu được tính toán trong suốt quá trình "
               "pha trộn dựa trên hàm mục tiêu đã chọn, bao gồm chi phí thành phần, "
               "hao hụt chất lượng và kiểm soát tồn kho tuyệt đối."))
    b.append(p("Bộ Điều khiển Đa biến Định hướng bằng Máy phân tích cung cấp điều khiển "
               "đón đầu cho các biến động chất lượng thành phần và điều khiển phản hồi "
               "cho các biến động chất lượng sản phẩm thực tế hoặc dự báo. Máy phân "
               "tích quá trình trực tuyến MRA cung cấp dữ liệu gần thời gian thực cho "
               "BOSS bằng cách giám sát chất lượng dòng thành phần đầu vào và chất "
               "lượng sản phẩm pha trộn đầu ra. BOSS xử lý đồng bộ hóa máy phân tích "
               "và thực hiện kiểm tra tính hợp lệ rộng rãi. Chế độ dự báo mô hình có "
               "sẵn khi máy phân tích bị lỗi."))
    b.append(p("Các bộ tối ưu hóa pha trộn ngoại tuyến đa lần pha trộn được cung cấp "
               "như một phần của giải pháp BOSS. Có khả năng tích hợp với phần mềm "
               "điều phối và lập kế hoạch, hệ thống thông tin phân tích và hệ thống "
               "kinh doanh. Tính độc lập về nền tảng của BOSS cho phép nó giám sát các "
               "thiết bị pha trộn tỷ lệ trên nhiều hệ thống điều khiển phân tán khác "
               "nhau. BOSS cũng được thiết kế để tích hợp với gói Ratio Blending của "
               "Invensys, các ứng dụng Tank Inventory System (TIS) Order Movement "
               "Manager (OOM) và Material Automation System (MAS)."))
    b.append(p("Hệ thống hướng dẫn Blending Advice cung cấp cho người dùng danh sách "
               "các khuyến nghị cụ thể để đạt được nghiệm khả thi."))
    b.append(p("<b>Kinh tế.</b> BOSS mang lại lợi ích kinh tế bằng cách cung cấp tối "
               "ưu hóa liên tục dựa trên chi phí cho hoạt động pha trộn của nhà máy "
               "lọc dầu. Dựa trên kinh nghiệm thực tế, lợi ích $0.15 đến $0.30/thùng "
               "và thời gian thu hồi vốn từ 12 đến 18 tháng là điển hình."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Có 55 ứng dụng BOSS đã được cấp phép, "
               "lắp đặt và vận hành tại các nhà máy lọc dầu ở châu Mỹ, châu Âu, châu Á "
               "và Úc."))
    b.append(p("<b>Đơn vị cấp phép.</b> Invensys Performance Solutions."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR ngắt từ ở cuối dòng (ví dụ "
                  "'blend-ing', 'environmen-tal' và 'applica-tions') và bỏ dấu phẩy "
                  "giữa '(TIS)' và 'Order Movement Manager'; bản dịch ghép lại các từ "
                  "và giữ nguyên cấu trúc đó. Dải màu xanh tài trợ được bỏ qua."))

    return "".join(b)


def body_en():
    b = []

    # ---- Blending, Emerson (PDF pp. 26-27) ----
    b.append(p("<b>Blending</b>"))
    b.append(p("<b>Application.</b> The SmartProcess® Blend Control and Optimization "
               "package provides a full-function set of modules for in-line blenders "
               "for gasoline, diesel, asphalt, lube oils or other multi-stream product "
               "blenders. Standard functions include ramping, pacing and ratio control "
               "for up to 12 components as well as start/stop sequencing for automated "
               "execution of a blend. Optional modules include analyzer trim control, "
               "blend order management, tank inventory monitoring, component routing, "
               "blend quality control and online and offline optimization."))
    b.append(p("<b>Strategy.</b> Component flows are adjusted by the package to "
               "maintain target ratios set by the operator or a higher-level function. "
               "A master flow target is maintained as long as all of the flow "
               "controllers are within their maximum and minimum valve positions. "
               "Closed-loop control of product qualities is handled either through an "
               "analyzer trim control for up to two qualities or a Blend Quality "
               "Control (BQC) module for up to 25 quality variables. The BQC module "
               "utilizes a common set of nonlinear blend models and optimization "
               "algorithms to find the best set of ratios that minimize a weighted "
               "deviation from all quality targets. A blend optimization module is "
               "available to optimize the current blend for minimum cost, minimum "
               "deviation from planned recipe or some other objective. The optimization "
               "package can be used in either offline mode for “what-if” analysis or "
               "online mode to automatically set the ratio targets to achieve an "
               "optimal, on-spec batch. Results from the online analyzer provide "
               "feedback to the analyzer trim, quality integration functions and the "
               "online optimizer."))
    b.append(p("A Blend Order Management module is also available to manage the full "
               "blend order lifecycle and provide the necessary reporting functions. A "
               "standard Excel interface provides the link to a Blend Planner's "
               "spreadsheet that allows blend orders to be defined. The blend order "
               "database is connected to the DeltaV system operator consoles so that "
               "orders can be automatically selected and executed from a work list. "
               "Actual component usage and quality information are retrieved at the "
               "end of a blend and stored with the completed blend order for reporting "
               "purposes."))
    b.append(p("Tank inventory modules provide automated tank gauging calculations, "
               "alarms and displays. The tank quality tracking functions manage all "
               "quality data sets associated with a component or finished product "
               "tank, using all available laboratory samples, online analyzers and "
               "blend quality prediction models."))
    b.append(p("<b>Commercial installations.</b> Various technology modules from the "
               "SmartProcess Blend Control and Optimization package have been used "
               "with the DeltaV digital automation systems on seven blenders at five "
               "sites worldwide. Previous versions on legacy DCS platforms have been "
               "implemented for over eight customers."))
    b.append(p("<b>Benefits.</b> Significant improvement in total blend costs and "
               "quality giveaways can be achieved with this advanced control "
               "technology while reducing the number of off-spec batches that need to "
               "be touched up or reblended. Refineries can also make a higher "
               "percentage of more valuable grades such as reformulated gasoline "
               "blends. Customers have claimed improvements in the $0.10 – $0.20 per "
               "barrel for these technologies."))
    b.append(p("<b>Blending, continued</b>"))
    b.append(p("<b>Licensor.</b> Emerson Process Management."))
    b.append(note("<b>Source note:</b> The OCR of the printed pages breaks words at "
                  "line ends (for example, 'prod-uct', 'con-trollers' and "
                  "'cal-culations') and uses private-use glyphs plus a garbled "
                  "image-text region in place of ordinary bullets and the 'Continued' "
                  "arrow. The benefits paragraph runs across pp. 26–27; the printed "
                  "'Blending, continued' heading at the head of p. 27 is retained. "
                  "These have been rejoined and rendered with ordinary marks in this "
                  "translation."))
    b.append(note("<b>Source note:</b> The blue 'CLICK HERE to e-mail for more "
                  "information' strip at the foot of the page is web-page sponsor "
                  "artwork, not handbook text; it is omitted from this translation."))
    b.append(fig(4, F.fig_f034()))

    # ---- Blending, Honeywell (PDF p. 28) ----
    b.append(p("<b>Blending</b>"))
    b.append(p("<b>Application.</b> Primary blending operation objectives are to "
               "prepare products that meet their specifications and to maximize blend "
               "profitability by minimizing giveaway and reblending. Typically, two or "
               "three modules are used for blending:"))
    b.append(p("• Blend Ratio Control (BRC)"))
    b.append(p("• Blend Property Control (BPC)"))
    b.append(p("• Multistage blend planning and scheduling optimization (BLEND)."))
    b.append(p("BRC adjusts flow controller setpoints to ensure that total inline "
               "blender flowrate and volume are on target, and blend header pressure is "
               "maintained."))
    b.append(p("Sequenced operations include automatic pump startup and shutdown, total "
               "blend flow ramping, interlocks and trips to handle startups, and both "
               "normal and emergency shutdowns. Alarms are provided in many forms."))
    b.append(p("Special calculations include volume composite properties, totalized "
               "property error and turbine flowmeter calibration."))
    b.append(p("BPC optimizes blends for minimum cost, giveaway and deviation from "
               "recipe, or any combination of these while ensuring that product "
               "specifications and other constraints are maintained. Optimization is "
               "performed online in real time based on analyzer feedback. The BPC "
               "module has a nonlinear optimizer that continuously monitors BRC and "
               "reformulates the recipe using current process data. BPC and BRC can "
               "thus be viewed as a dynamic multivariable blend controller."))
    b.append(p("Open BPC is available for non-BRC blend control systems. In addition to "
               "being able to interface to different DCSs via OPC, OpenBPC also allows "
               "use of different optimizers, run-down blending, multiblender "
               "optimization and offline optimization."))
    b.append(p("BLEND is a multiperiod, multiproduct global optimizer of blending "
               "operations, including blendstocks buying and selling, to maximize "
               "refinery margins."))
    b.append(p("<b>Economics.</b> Advanced blend controls reduce giveaway and virtually "
               "eliminate need for reblending. Based on customer experience, potential "
               "savings are in the range of 5–50 cents per barrel. Examples of typical "
               "giveaway targets include:"))
    b.append(p("• Gasoline octane number"))
    b.append(p("• 0.15 psia Reid vapor pressure (Rvp) or 0.01 kg/cm2"))
    b.append(p("• 1.0°F (0.5°C) distillate cloud point"))
    b.append(p("• 5 cSt fuel oil viscosity."))
    b.append(p("<b>Commercial installations.</b> Implemented at more than 140 sites for "
               "ratio control and at over 80 sites for optimization."))
    b.append(p("<b>Licensor.</b> Honeywell Industry Solutions."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'profi-tability' and 'calibra-tion') and the blue sponsor strip at "
                  "the foot of the page is omitted; this translation rejoins the words "
                  "and uses ordinary bullets."))
    b.append(fig(5, F.fig_f035()))

    # ---- Blending, Technip (PDF p. 29) ----
    b.append(p("<b>Blending</b>"))
    b.append(p("<b>Application.</b> Technip blending management and control technology "
               "integrates multiblends short-term scheduling; multivariable control of "
               "gasoline, distillates and fuels; and state-of-the-art NIR spectroscopy "
               "to maximize profit from refinery finished products manufacturing."))
    b.append(p("<b>Strategy.</b> Key components of this technology package include:"))
    b.append(p("• The FORWARD scheduling system to optimize future blends and generate "
               "blend orders"))
    b.append(p("• The ANAMEL online multivariable control and optimization system using "
               "feedback from online analyzers (ASTM or FTNIR spectrometer) to minimize "
               "quality giveaway and provide opportunities for inline products "
               "certification"))
    b.append(p("• For gasoline blending, the proprietary TOPNIR technology to determine "
               "at high frequency RON, MON, volatility, Rvp, % benzene and distillation "
               "properties along with blending indices of blend components"))
    b.append(p("• For gas oil blending, the proprietary TOPNIR technology to determine "
               "cetane number, cetane index, % polyaromatics, ASTM distillation, CFPP, "
               "cloud point, pour point and flash point, along with blend indices of "
               "the middle distillates pool components."))
    b.append(p("<b>Economics.</b> The major benefit offered by this technology package "
               "comes from the integrated approach between planning, scheduling and "
               "control functions. Another major advantage is use of the TOPNIR "
               "technology to provide up-to-date blending indices and a reliable source "
               "of high-frequency accurate quality determinations at the blend header "
               "and on components. The main sources of benefits are:"))
    b.append(p("• Enforcement of planning objectives and optimal component usage over "
               "time by FORWARD"))
    b.append(p("• Minimal quality giveaway by ANAMEL"))
    b.append(p("• Reduced instrumentation investment and operating costs with TOPNIR"))
    b.append(p("• Increased operations flexibility from inline certification by ANAMEL "
               "and TOPNIR."))
    b.append(p("<b>Commercial installations by Technip.</b> This technology has been or "
               "is being implemented at various levels of integration in several "
               "refineries of Europe, Africa and the Middle East."))
    b.append(p("<b>Licensor.</b> • FORWARD: Technip France • ANAMEL: Total • TOPNIR: "
               "Topnir Systems."))
    b.append(note("<b>Source note:</b> The OCR uses private-use arrow glyphs as bullets "
                  "in the benefits list and breaks words at line ends (for example, "
                  "'spec-trometer' and 'distilla-tion'); these are rendered with "
                  "ordinary bullets and rejoined words. The blue sponsor strip is "
                  "omitted."))
    b.append(fig(6, F.fig_f036()))

    # ---- Blending, Invensys (PDF p. 30) ----
    b.append(p("<b>Blending</b>"))
    b.append(p("<b>Application.</b> Blend Optimization and Supervisory System (BOSS) is "
               "an online, real-time, constraint-based optimization application for "
               "blending high-value refinery products such as gasoline and diesel fuel "
               "as well as crude oil blending. BOSS provides optimal blend ratio or "
               "flow setpoints for the blend components, based on real-time stream "
               "quality measurements (utilizing Invensys' Process MRA or other "
               "analyzers) or laboratory analyses results. This enables refiners to "
               "realize the greatest profitability in the blending operations. BOSS is "
               "a DCS platform-independent application that's pre-engineered using a "
               "commercially available relational database. BOSS integrates with other "
               "Invensys applications to provide a complete offsites management "
               "solution."))
    b.append(p("<b>Description.</b> BOSS addresses the problems associated with "
               "increased blending complexity driven by new reformulation requirements "
               "and environmental mandates. BOSS achieves this by maximum utilization "
               "of available control space and simultaneously optimizing multiple "
               "independent blend headers across the blend pool."))
    b.append(p("The BOSS advanced control application continuously synchronizes and "
               "validates all analyzer input. The blend is continually reoptimized "
               "within the control space and new control setpoints are calculated with "
               "each control cycle. The application operates in either an open "
               "(advisory) or closed mode. The optimizer objective function provides "
               "flexibility by controlling based on any combination of the following:"))
    b.append(p("• Pure component cost or quality giveaway-based optimization"))
    b.append(p("• Asymmetric penalty for recipe deviation on a component-by-component "
               "basis"))
    b.append(p("• Asymmetric penalty for property deviation on a quality-by-quality "
               "basis."))
    b.append(p("In the case of an over-constrained operation, the BOSS Advice system "
               "provides the operator with prioritized alternate solutions. BOSS also "
               "provides property control adhering to EPA Simple Model and EPA Complex "
               "Model Reformulation standards. Features of Invensys BOSS advanced "
               "control blend application include:"))
    b.append(p("True online optimization produces final blended products in a manner "
               "that satisfies quality specifications at the lowest possible cost. "
               "Optimum quality targets are computed throughout the blend based on the "
               "selected objective function that includes component cost, quality "
               "giveaway and absolute inventory control."))
    b.append(p("The Multivariable Analyzer-Directed Controller provides feedforward "
               "control for component quality variations and feedback control for "
               "actual or predicted product quality variations. The MRA online process "
               "analyzer provides near real-time data to BOSS by monitoring inlet "
               "component stream quality and outlet blended product quality. BOSS "
               "handles analyzer synchronization and provides for extensive analyzer "
               "validity checking. A model-predictive mode is available in the event of "
               "an analyzer failure."))
    b.append(p("Multiblend offline blend optimizers are provided as part of the BOSS "
               "solution. Integration capabilities exist to scheduling and planning "
               "software, analytical information systems and business systems. BOSS's "
               "platform independence allows it to supervise ratio blenders on a "
               "variety of distributed control systems. BOSS is also designed to "
               "integrate with Invensys' Ratio Blending package, Tank Inventory System "
               "(TIS) Order Movement Manager (OOM) and Material Automation System (MAS) "
               "applications."))
    b.append(p("The Blending Advice guidance system provides the user a list of "
               "specific recommendations for achieving a feasible solution."))
    b.append(p("<b>Economics.</b> BOSS offers economic benefits by providing continuous "
               "cost-based optimization of a refiner's blending operation. Benefits of "
               "$0.15 to $0.30/bbl and paybacks of 12 to 18 months are typical based on "
               "actual experience."))
    b.append(p("<b>Commercial installations.</b> There are 55 BOSS applications "
               "licensed, installed and operating in refineries across the Americas, "
               "Europe, Asia and Australia."))
    b.append(p("<b>Licensor.</b> Invensys Performance Solutions."))
    b.append(note("<b>Source note:</b> The OCR breaks words at line ends (for example, "
                  "'blend-ing', 'environmen-tal' and 'applica-tions') and drops the "
                  "comma between '(TIS)' and 'Order Movement Manager'; this translation "
                  "rejoins the words and keeps that structure. The blue sponsor strip "
                  "is omitted."))

    return "".join(b)
