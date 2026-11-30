# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 16B (PDF pp. 151-158).

Printed entries: "Plant information (mass balance)",
"Plant information (offsite data management)",
"Plant information (online downtime reporting)",
"Plant information (OPC data management)",
"Plant information (operating envelope models)" and
"Plant information (outbound inventory management)".
Figures 16.6-16.8 are simplified vector redrawings, not facsimiles.
Printed banner strips, sponsor banners and private-use glyphs are omitted.
"""
from hp_common import p, fig

import hpfig16 as F


def body_vi():
    b = []

    # ------------------------------- Mass balance (PDF p. 151)
    b.append(p("<b>Thông tin nhà máy (cân bằng khối lượng)</b>"))
    b.append(p("<b>Ứng dụng.</b> Hệ thống đối chiếu cân bằng khối lượng GERA được dùng để tạo ra một cách tương tác các bản cân bằng khối lượng toàn nhà máy hàng ngày, cung cấp dữ liệu nhất quán cho các hệ thống hỗ trợ quyết định."))
    b.append(p("<b>Chiến lược.</b> Các cơ sở vật chất của nhà máy được mô tả như một sơ đồ dòng quy trình đơn giản hóa—mạng GERA—bao gồm các nút (đơn vị quy trình, bể chứa, thiết bị pha trộn, cơ sở tiếp nhận/vận chuyển) và các dòng chảy giữa các nút. Mạng GERA được biểu diễn dưới dạng đồ họa và cung cấp các tiện ích để quản lý các dòng tạm thời."))
    b.append(p("GERA đối chiếu các phép đo lưu lượng tích lũy, tồn kho bể chứa và các tổn thất ước tính cùng với độ bất định tương ứng của chúng."))
    b.append(p("Phiên bản mới nhất của GERA bao gồm : • Tạo hoàn toàn bằng đồ họa các phương trình cân bằng khối lượng • Hiển thị trực tiếp kết quả đối chiếu cân bằng trên sơ đồ nhà máy • Tuân thủ đầy đủ các chuẩn Windows NT và ORACLE • Truy cập đa người dùng để xem các kết quả đã được xác thực."))
    b.append(p("<b>Kinh tế.</b> Lợi ích do GERA mang lại về cơ bản bắt nguồn từ hiểu biết tốt hơn theo từng ngày về hoạt động của nhà máy, từ tiếp nhận nguyên liệu đến vận chuyển thành phẩm. Đặc biệt, các lợi ích gắn liền với một bộ dữ liệu nhất quán và kịp thời được các phòng ban khác nhau của nhà máy sử dụng, cải thiện việc giám sát thiết bị đo và tiết kiệm tương ứng trong công tác bảo trì và tính toán cân bằng khối lượng. GERA cũng cung cấp báo cáo nhất quán về tồn kho bãi chứa và sự dịch chuyển sản phẩm, phân tích năng suất đáng tin cậy cho các đơn vị quy trình, cũng như nhận biết kịp thời và tốt hơn về quy mô và vị trí của các tổn thất. Thông thường, lợi ích đạt khoảng $0.5–1.5 triệu/năm tại các nhà máy lọc dầu phức tạp hoặc nhà máy ethylene công suất lớn."))
    b.append(p("<b>Các lắp đặt thương mại bởi Technip.</b> GERA đã và đang được triển khai tại nhiều địa điểm ở Châu Âu, Châu Á và Trung Đông."))
    b.append(p("<b>Đơn vị cấp phép.</b> Total."))
    b.append(fig(6, F.fig_f166()))

    # ---------------------- Offsite data management (PDF p. 152)
    b.append(p("<b>Thông tin nhà máy (quản lý dữ liệu khu vực ngoài nhà máy)</b>"))
    b.append(p("<b>Ứng dụng.</b> Giải pháp Quản lý dữ liệu khu vực ngoài nhà máy của RESOLUTION cung cấp các công cụ để rà soát và thay đổi thành phần bể chứa, báo cáo tồn kho hợp nhất theo khu vực và loại hàng tồn kho, nhập và báo cáo dữ liệu dịch chuyển, cũng như đối chiếu tồn kho/dịch chuyển vật liệu."))
    b.append(p("<b>Chiến lược.</b> Giải pháp này cung cấp tất cả các công cụ cần thiết để xác định sơ đồ đường dẫn vật liệu, lập kế hoạch và thực hiện các dịch chuyển vật liệu, lập kế hoạch và ghi nhận nội dung bể chứa, cũng như tạo ra nhiều loại báo cáo."))
    b.append(p("RESOLUTION cho phép quản lý các dịch chuyển trong suốt toàn bộ vòng đời của chúng từ trong một giải pháp duy nhất. Các tuyến đường được phép có thể được xác định bằng Trình biên tập sơ đồ đường dẫn (Line-up Editor). Trình biên tập dịch chuyển (Movement Editor), Trình quản lý dịch chuyển (Movement Manager) và Nhập dịch chuyển (Movement Entry) cho phép người dùng xác định các dịch chuyển sau đó sẽ được lập lịch qua sơ đồ đường dẫn. Ngoài ra, các dịch chuyển đã lên kế hoạch có thể được nhập từ công cụ lập kế hoạch và lập lịch bằng giao diện XML Relayer."))
    b.append(p("Thời gian dịch chuyển có thể được ghi nhận thủ công bằng ứng dụng Bắt đầu/Dừng dịch chuyển (Movement Start/Stop). Ngoài ra, Máy dò dịch chuyển tự động (Automatic Movement Detector) suy ra thông tin này từ sự kết hợp giữa trạng thái của bể và các dịch chuyển đã lên kế hoạch."))
    b.append(p("Trình xem sơ đồ đường dẫn của đơn vị (“bảng trắng”) hiển thị tất cả các tuyến dịch chuyển hiện tại và đã lên kế hoạch đi đến và đi từ một đơn vị. Điều này cung cấp khả năng “nhìn trước” mà phòng điều khiển cần để biết các thay đổi sơ đồ đường dẫn tiềm ẩn."))
    b.append(p("Trình xem dịch chuyển (Movement Viewer) cho phép người dùng xem lịch trình các dịch chuyển trên thang thời gian dạng Gantt."))
    b.append(p("Nội dung của một bể (dự kiến hoặc thực tế) theo thời gian có thể được xem và quản lý qua Trình biên tập mặt hàng—hàng hóa (Item-Commodity Editor)."))
    b.append(p("Quản lý dữ liệu khu vực ngoài nhà máy là một phần của bộ ứng dụng RESOLUTION, đây là tầng Operations Business Strategy Suite trong giải pháp ba tầng của Matrikon cho Trí tuệ Công nghiệp Tích hợp—MI3."))
    b.append(p("<b>Lợi ích.</b> Quản lý dữ liệu khu vực ngoài nhà máy cung cấp giải pháp hoàn chỉnh cho việc quản lý dữ liệu khu vực ngoại vi trong suốt toàn bộ vòng đời của một giao dịch vật liệu—từ lập kế hoạch, lập lịch, thực hiện, báo cáo và đối chiếu."))
    b.append(p("RESOLUTION cũng cung cấp quản lý đầy đủ hàng tồn kho: hàng tồn dự kiến theo loại và vị trí, hàng tồn thực tế, các quyền sở hữu hàng tồn khác nhau, thành phần của hàng tồn và số lượng đã đối chiếu."))
    b.append(p("Quản lý dữ liệu khu vực ngoài nhà máy cho phép tạo ra thường xuyên cả báo cáo cân bằng vật liệu của đơn vị lẫn báo cáo sản xuất dự kiến so với thực tế. Bằng cách theo dõi các số liệu này, có thể nâng cao độ tin cậy vào các số liệu tồn kho dự kiến và do đó vào tồn kho dự kiến tại từng kho. Điều này giúp quản lý tồn kho tốt hơn."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Các mô-đun Quản lý dữ liệu khu vực ngoài nhà máy của RESOLUTION đã được lắp đặt tại 10 địa điểm."))
    b.append(p("<b>Đơn vị cấp phép.</b> Matrikon International, Inc."))
    b.append(fig(7, F.fig_f167()))

    # ------------- Online downtime reporting (PDF p. 153)
    b.append(p("<b>Thông tin nhà máy (báo cáo thời gian dừng máy trực tuyến)</b>"))
    b.append(p("<b>Ứng dụng.</b> ProcessMORe for Automated Missed Opportunity Reporting theo dõi nguyên nhân của thời gian “dừng sản xuất”, “chậm trễ” hoặc “giảm tải”—tóm lại là những cơ hội bị bỏ lỡ trong việc đạt sản lượng mục tiêu. Do đó, bất cứ khi nào cần đưa ra quyết định về nơi nên tập trung tiền bạc hoặc nguồn lực để có ROI tốt nhất, thông tin luôn sẵn có, cho kỹ sư và ban quản lý biết vấn đề của họ nằm ở đâu—cho dù trong bảo trì, hạn chế của thiết bị hay các lĩnh vực khác."))
    b.append(p("<b>Chiến lược.</b> ProcessMORe là một ứng dụng trực tuyến dựa trên máy khách mỏng, được tích hợp với các hệ thống điều khiển và thông tin hiện có của nhà máy tại địa điểm để cung cấp thông tin đầy đủ về nguyên nhân và chi phí của cơ hội bị bỏ lỡ trong việc đạt sản lượng mục tiêu. Thông tin sản xuất, tài chính và sự kiện được lấy từ tất cả DCS và hệ thống thông tin nhà máy, cung cấp các báo cáo phân tích ProcessMORe dựa trên Web có thể xem bởi bất kỳ ID người dùng được ủy quyền nào trên mạng nội bộ của công ty. Các báo cáo này được các phòng vận hành, bảo trì và điều khiển của nhà máy sử dụng—để đo lường, hiểu và xử lý các hạng mục hàng đầu đang hạn chế khả năng sinh lời của địa điểm. Trước đây, các báo cáo này mất hàng tuần để các phòng bảo trì và sản xuất tiếp thu—giờ đây được tự động hóa và có sẵn liên tục, ngay lập tức."))
    b.append(p("Nhiều chức năng phân tích bao gồm: danh sách top 10 các hạn chế sản xuất tốn kém nhất và xuất hiện thường xuyên nhất; các chỉ số hiệu quả then chốt (KPI) về độ sẵn sàng cơ khí; và trình tự sự kiện, kể ra một vài."))
    b.append(p("ProcessMORe là mô-đun báo cáo thời gian dừng máy/cơ hội bị bỏ lỡ trong ProcessSuite của Matrikon. ProcessSuite là một phần của giải pháp ba tầng của Matrikon cho Trí tuệ Công nghiệp Tích hợp—MI3."))
    b.append(p("<b>Kinh tế.</b> Ví dụ về lợi ích bao gồm cải thiện độ sẵn sàng cơ khí lên 7%."))
    b.append(p("<b>Các lắp đặt thương mại.</b> ProcessMORe đã được lắp đặt và cấp phép tại hơn 10 cơ sở."))
    b.append(p("<b>Đơn vị cấp phép.</b> Matrikon International, Inc."))
    b.append(fig(8, F.fig_f168()))

    # ---------------------- OPC data management (PDF p. 154)
    b.append(p("<b>Thông tin nhà máy (quản lý dữ liệu OPC)</b>"))
    b.append(p("<b>Ứng dụng.</b> OPC Data Manager (ODM) của Matrikon là một ứng dụng phần mềm chuyển dữ liệu từ máy chủ OPC này sang máy chủ OPC khác. Hãy dùng ODM khi bạn cần chia sẻ dữ liệu giữa hai hoặc nhiều hệ thống điều khiển (ví dụ, PLC và DCS). Với ODM, khả năng kết nối này có thể thực hiện được bằng phần mềm thương mại sẵn có."))
    b.append(p("<b>Chiến lược.</b> Các hệ thống hỗ trợ OPC truyền thống chia sẻ dữ liệu bằng cách triển khai một ứng dụng làm máy khách OPC và ứng dụng kia làm máy chủ OPC. Nhưng đôi khi không ứng dụng nào là máy khách OPC; thay vào đó, cả hai đều là máy chủ. Hai máy chủ OPC không thể trao đổi dữ liệu vì chúng được thiết kế để đáp ứng yêu cầu của máy khách và không thể tạo yêu cầu. ODM của Matrikon giải quyết vấn đề này bằng cách đóng vai trò là máy khách OPC “hai đầu” hoặc “mỏng” đối với cả hai máy chủ. Nó yêu cầu dữ liệu từ một máy chủ và ngay lập tức gửi dữ liệu đó đến máy chủ OPC kia."))
    b.append(p("Lợi ích bao gồm: • Không cần lập trình (dùng thao tác kéo—thả thay thế) • Đọc/ghi hai chiều • Hỗ trợ OPC 1.0a và 2.0 • Chạy như một dịch vụ Windows."))
    b.append(p("ODM là một phần của bộ giải pháp OPCSuite của Matrikon. OPCSuite là tầng kết nối và tương tác phổ dụng trong bộ giải pháp ba tầng của Matrikon cho Trí tuệ Công nghiệp Tích hợp—MI3."))
    b.append(p("<b>Kinh tế.</b> ODM là một ứng dụng phần mềm có sẵn trên thị trường kết nối các hệ thống điều khiển có máy chủ OPC. Với ODM, người dùng tránh được nhu cầu dùng các giải pháp phần cứng độc quyền để kết nối các hệ thống điều khiển của mình. Vì không yêu cầu lập trình, người dùng có thể đạt được kết nối nhanh chóng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> OPC Data Manager đã được sử dụng trong hơn 100 ứng dụng."))
    b.append(p("<b>Đơn vị cấp phép.</b> Matrikon International, Inc."))

    # ----------- Operating envelope models (PDF pp. 155-156)
    b.append(p("<b>Thông tin nhà máy (mô hình bao vùng vận hành)</b>"))
    b.append(p("<b>Ứng dụng.</b> Geometric Process Control (GPC) sử dụng bao vùng vận hành, nơi quy trình đạt được mục tiêu vận hành mong muốn như các giá trị mục tiêu của KPI và/hoặc chất lượng thành phần trung gian hoặc sản phẩm cuối được quy định. C:Suite Process Modeller (CPM) ghi lại thông tin tương tác giữa các biến từ hình dạng của bao vùng, cho phép mô tả bao vùng chi tiết và phi tuyến hơn nhiều so với bất cứ điều gì có thể đạt được bằng phương trình. Đối với người dùng, đây là một phương pháp hoàn toàn không mang tính toán học để tạo ra mô hình quy trình thời gian thực."))
    b.append(p("Các KPI và chất lượng sản phẩm không thể đo trong thời gian thực được suy ra từ hình dạng của bao vùng vận hành và các giá trị sẵn có của biến quy trình. Bao vùng được hiển thị cho người vận hành trên một đồ thị đa biến chỉ dùng các biến quy trình và chất lượng hiện có mà người đó đã quen thuộc. Giá trị hiện tại của mỗi biến được hiển thị như một dấu chấm đen, và không gian luôn thay đổi sẵn có quanh các giá trị này bên trong bao vùng vận hành được hiển thị như một bao vùng bên trong màu xanh lá. Giữ quy trình bên trong bao vùng xanh lá sẽ đạt được các mục tiêu vận hành mà bao vùng vận hành đã được chọn dựa trên."))
    b.append(p("Việc giữ bên trong bao vùng xanh lá có thể được đơn giản hóa và cải thiện đáng kể nhờ điều khiển quy trình bằng các bộ điều khiển truyền thống hoặc MPC. Bao vùng xanh lá bên trong tương ứng với các ràng buộc trong sơ đồ điều khiển MPC và có thể mang lại sự hiệp đồng hơn nữa nếu kết hợp với MPC và được dùng để cung cấp các giá trị ràng buộc mới cho MPC tại mỗi bước thời gian, từ đó cho phép MPC đưa ra các động tác động lực ngắn hạn tốt hơn và tránh các vấn đề truyền thống của MPC như “góc ràng buộc” hay các giá trị ràng buộc cố định luôn sai."))
    b.append(p("Khi CPM phát hiện quy trình đang đi ra ngoài bao vùng vận hành theo nghĩa đơn biến hoặc đa biến, nó hiển thị các vi phạm dưới dạng báo động hoặc cảnh báo và tạo ra các dịch chuyển hiệu chỉnh của biến thao tác bằng một thuật toán tư vấn. Kết quả của thuật toán tư vấn có thể được hiển thị cho người vận hành dưới dạng lời khuyên vận hành hoặc chuyển đến điều khiển quy trình dưới dạng giá trị đặt hoặc mục tiêu mới."))
    b.append(p("Thuật toán tư vấn giống nhau cho quy trình liên tục và quy trình theo mẻ, cũng như các quá trình khởi động/dừng máy ở trạng thái không ổn định. Nó không yêu cầu cơ sở luật, mạng nơ-ron hay bất kỳ công phát triển nào từ phía người dùng. Nền tảng hình học của thuật toán tư vấn đảm bảo rằng lời khuyên vận hành nó tạo ra vốn an toàn, vì nó chỉ có thể dẫn quy trình đi vào bên trong bao vùng vận hành."))
    b.append(p("Khi quy trình nằm bên trong bao vùng vận hành, tồn tại cơ hội hơn nữa cho tối ưu hóa thời gian thực. Điều này được thực hiện mà không cần thêm công sức từ người dùng, thông qua sự kết hợp giữa các mục tiêu do người vận hành đặt ra và các dải mục tiêu về chất lượng và/hoặc biến quy trình, và được trình bày giống hệt lời khuyên từ thuật toán tư vấn để không cần thêm đào tạo về giao diện người vận hành. Không cần bộ dò trạng thái ổn định hay mô hình nguyên lý đầu tiên. Các điểm dữ liệu đại diện cho các trường hợp từ các mô hình trạng thái ổn định hiện có có thể được thêm vào các điểm dữ liệu quan sát được từ hệ thống lưu trữ lịch sử quy trình để mở rộng không gian vận hành khi"))

    # --------------------------------------------- continued (PDF p. 156)
    b.append(p("<b>Thông tin nhà máy (mô hình bao vùng vận hành), tiếp theo</b>"))
    b.append(p("tạo bao vùng vận hành bằng C:Suite Visual Explorer."))
    b.append(p("<b>Năng lực.</b> C:Suite Process Modeller (CPM) chạy trên PC với Microsoft Windows NT, 2000 hoặc XP. Nó yêu cầu CVE để tạo mô hình và phân tích sau các lần chạy trực tuyến và ngoại tuyến. Sản phẩm bao gồm nhiều tính năng hỗ trợ phát triển, thử nghiệm, triển khai và bảo trì liên tục các mô hình, bao gồm giao diện thời gian thực cơ bản, mô phỏng thời gian thực được dẫn động bởi các tệp dữ liệu từ hệ thống lưu trữ lịch sử quy trình và tạo ra nhật ký báo động truyền thống cũng như lịch sử chạy chi tiết có thể sau đó được CVE dùng để phát hiện trật tự quy mô lớn trong quy trình, chẳng hạn các cụm báo động tương ứng với hành vi quy trình cụ thể."))
    b.append(p("<b>Kinh tế.</b> Một nhà máy công suất 300,000 tpy đang đạt lợi ích $1.2M/năm. Điều này tương đương ROI tốt hơn 350% trong năm năm. Các phương pháp đa biến mới mà GPC dùng để quản lý báo động quy trình dự kiến sẽ giảm số sự cố nhỏ trước đây leo thang thành sự cố lớn. Những sự cố này được Liên hiệp ASM ước tính ở mức 3–8% công suất mỗi năm. GPC nhận ra rằng mọi vấn đề với báo động đều bắt đầu từ các giá trị mà tại đó giới hạn báo động được đặt và cung cấp phương pháp đầu tiên từng có để tính các giá trị đó. GPC đã đoạt Giải thưởng European Process Safety Centre (EPSC) năm 2003 cho đóng góp đơn lẻ lớn nhất vào việc tăng cường an toàn quy trình. Tương đương tại Mỹ của EPSC được xem là CPSC."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Vào tháng 7 năm 2005, có sáu triển khai thương mại tại Vương quốc Anh và Bắc Châu Âu ở các giai đoạn triển khai khác nhau. Hai trong số đó vận hành đầy đủ."))
    b.append(p("<b>Đơn vị cấp phép.</b> Curvaceous Software Limited."))
    b.append(fig(9, F.fig_f169()))

    # --------- Outbound inventory management (PDF pp. 157-158)
    b.append(p("<b>Thông tin nhà máy (quản lý tồn kho đầu ra)</b>"))
    b.append(p("<b>Ứng dụng.</b> Mức tồn kho sản phẩm sản xuất được thu thập từ các bình chứa tại địa điểm khách hàng và hiển thị để nhân viên quản lý sản phẩm xem an toàn. Việc xem tập trung dữ liệu tồn kho tại hiện trường cho phép nhân viên sản phẩm tối ưu hóa lịch sản xuất, việc vận chuyển sản phẩm và nâng cao dịch vụ khách hàng. Khách hàng được lợi từ mô hình mua hàng “just-in-time” hoặc hàng ký gửi, giúp giảm vốn lưu động và công sức bổ sung hàng."))
    b.append(p("<b>Chiến lược.</b>"))
    b.append(p("<b>Giải pháp lưu trữ từ xa:</b> Dữ liệu tồn kho sản phẩm được thu thập từ các thiết bị đo tồn kho mới hoặc hiện có và chuyển đến cơ sở dữ liệu tập trung, nơi đại diện dịch vụ khách hàng và nhân viên quản lý sản phẩm khác có thể truy cập. Dữ liệu được thu thập an toàn qua các kênh sẵn có (Internet, điện thoại, mạng nhắn tin, vệ tinh, v.v.)."))
    b.append(p("<b>Truy cập an toàn mọi nơi/mọi lúc:</b> Truy cập dữ liệu tồn kho thường qua một bộ trang Web được bảo vệ bằng mật khẩu dành riêng cho từng người dùng, cho phép truy cập mọi nơi/mọi lúc từ bất kỳ thiết bị kết nối Internet nào. Ngoài ra, dữ liệu thu thập có thể được chuyển ngược lại hệ thống của nhà máy hoặc công ty để tích hợp với công cụ lập kế hoạch sản xuất hoặc tối ưu hóa tại chỗ. Mọi truy cập của người dùng đều đến các trang Web, do đó không gây tải thêm cho hệ thống tại địa điểm từ xa."))
    b.append(p("<b>Cảnh báo điện tử có thể cấu hình theo người dùng:</b> Mỗi ứng dụng đều có khả năng tự động cảnh báo nhân viên sản phẩm và/hoặc vận hành khi mức tồn kho thay đổi so với mục tiêu hoặc giới hạn quy định. Cảnh báo được thiết lập theo từng người dùng và có thể nhận qua e-mail, điện thoại di động, máy nhắn tin, v.v."))
    b.append(p("<b>Quản lý tồn kho đa khách hàng:</b> Ứng dụng Quản lý sản phẩm Đầu ra được cung cấp dưới dạng dịch vụ hàng tháng, phù hợp cho bất kỳ số lượng sản phẩm nào tại nhiều địa điểm khách hàng. Việc thu thập dữ liệu tự động diễn ra tại từng địa điểm, cho phép nhân viên sản phẩm đảm nhận hoàn toàn trách nhiệm quản lý tồn kho cho khách hàng của mình. Điều này giảm vốn lưu động và chi phí bổ sung hàng cho khách hàng, và thường dẫn đến các thỏa thuận cung ứng độc quyền nhiều năm."))
    b.append(p("<b>Kinh tế.</b> Ứng dụng Quản lý tồn kho Đầu ra mang lại các lợi ích sau: • Tăng lòng trung thành của khách hàng • Cải thiện quản lý sản phẩm, loại bỏ các yêu cầu giao hàng “gấp” của khách hàng • Cải thiện lập kế hoạch sản phẩm và vận hành"))

    # --------------------------------------------- continued (PDF p. 158)
    b.append(p("<b>Thông tin nhà máy (quản lý tồn kho đầu ra), tiếp theo</b>"))
    b.append(p("• Tăng khả năng nhìn rõ mức tiêu thụ của khách hàng và nhu cầu sản phẩm dự kiến • Giảm công sức đối chiếu tồn kho và giao dịch."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Tính đến giữa năm 2005, các giải pháp Quản lý tồn kho WEB*VMI đã được cung cấp cho hơn 11,000 địa điểm tồn kho trên khắp thế giới."))
    b.append(p("<b>Đơn vị cấp phép.</b> Industrial Evolution, Inc."))
    b.append(fig(10, F.fig_f1610()))

    return "".join(b)


def body_en():
    b = []

    # ------------------------------- Mass balance (PDF p. 151)
    b.append(p("<b>Plant information (mass balance)</b>"))
    b.append(p("<b>Application.</b> The GERA mass balance reconciliation system is used to interactively generate daily plantwide mass balances, providing coherent data to decision support systems."))
    b.append(p("<b>Strategy.</b> Plant facilities are described as a simplified process flow sheet—the GERA network—including nodes (process units, tanks, blenders, receipt/shipment facilities) and flows between nodes. The GERA network is represented graphically and provides facilities to manage temporary flows."))
    b.append(p("GERA reconciles cumulated flow measurements, tank inventories and estimated losses together with their associated uncertainty."))
    b.append(p("The latest release of GERA includes : • Full graphical generation of the mass balance equations • Direct visualization of the balance reconciliation results on the plant graph • Full compliance with Windows NT standards and ORACLE • Multiuser access for consulting validated results."))
    b.append(p("<b>Economics.</b> Benefits generated by GERA are essentially derived from a better day-by-day knowledge of the plant operations from feed receipts to finished products shipments. In particular, the benefits are associated with a coherent and timely set of data being used by various plant departments, improved instrumentation monitoring and consequent savings in maintenance and mass balancing computation workload. GERA also provides coherent tank farm inventory and product movements reporting, reliable process unit yield analysis as well as timely and better knowledge of magnitude and location of the losses. Typically, benefits amount to $0.5–1.5 million/yr in complex refineries or ethylene plants with high capacity."))
    b.append(p("<b>Commercial installations by Technip.</b> GERA has been and is being implemented at several sites in Europe, Asia and the Middle East."))
    b.append(p("<b>Licensor.</b> Total."))
    b.append(fig(6, F.fig_f166()))

    # ---------------------- Offsite data management (PDF p. 152)
    b.append(p("<b>Plant information (offsite data management)</b>"))
    b.append(p("<b>Application.</b> RESOLUTION’s Offsite Data Management solution provides tools for reviewing and changing tank compositions, consolidated inventory reporting by area and stock category, movement data entry and reporting, and inventory/material movement balancing."))
    b.append(p("<b>Strategy.</b> This solution provides all of the tools required to define material line-ups, plan and execute material movements, plan and record storage tank contents, and produce a variety of reports."))
    b.append(p("RESOLUTION enables management of movements throughout their entire life cycle from within a single solution. Allowable routes can be defined using the Line-up Editor. The Movement Editor, Movement Manager and Movement Entry allow a user to define movements that will later be scheduled via line-ups. Alternatively, planned movements can be imported from a planning and scheduling tool using the Relayer XML interface."))
    b.append(p("Movement times can be manually recorded using the Movement Start/Stop application. Alternatively, Automatic Movement Detector infers this information from a combination of the tanks’ state and planned movements."))
    b.append(p("The Unit Line-up Viewer (“white board”) shows all current and planned movement routes to and from a unit. This provides the “look ahead” required by the control room of potential line-up switches."))
    b.append(p("The Movement Viewer allows a user to view the schedule of movements on a Gantt-like time scale."))
    b.append(p("Contents of a tank (planned or actual) over time can be viewed and managed via the Item-Commodity Editor."))
    b.append(p("Off-site data management is part of the RESOLUTION applications suite, which is the Operations Business Strategy Suite tier to Matrikon’s three-tiered solution for Integrated Industrial Intelligence—MI3."))
    b.append(p("<b>Benefits.</b> Offsite Data Management provides the complete solution for offsite data management throughout the entire life cycle of a material transaction—from planning, scheduling, execution, reporting and reconciliation."))
    b.append(p("RESOLUTION also provides complete management of stocks: planned stocks by category and location, actual stocks, different stock ownership, composition of the stocks and reconciled quantities."))
    b.append(p("Offsite Data Management enables both unit material balance reports to be generated regularly, as well as a planned-versus-actual production report. By tracking these figures, confidence can be improved on the projected stock figures and, hence, the projected stocks at each of the depots. This allows for better inventory management."))
    b.append(p("<b>Commercial installations.</b> RESOLUTION Offsite Data Management modules have been installed on 10 sites."))
    b.append(p("<b>Licensor.</b> Matrikon International, Inc."))
    b.append(fig(7, F.fig_f167()))

    # ------------- Online downtime reporting (PDF p. 153)
    b.append(p("<b>Plant information (online downtime reporting)</b>"))
    b.append(p("<b>Application.</b> ProcessMORe for Automated Missed Opportunity Reporting tracks the cause of production “downtime,” “delays” or “reduced rates”—in summary, missed opportunities to make targeted production. Thus, any time decisions need to be made on where to focus money or resources for the best ROI, at hand is the information, telling engineers and management where their issues lie—whether in maintenance, equipment restrictions or other areas."))
    b.append(p("<b>Strategy.</b> ProcessMORe is an online thin client-based application integrated with a site’s existing plant control and information systems to provide complete information on causes and costs of missed opportunity to achieve targeted production. Production, financial and event information are taken from all DCS and plant information systems, providing Web-based ProcessMORe analysis reports viewable by any authorized user IDs on the company’s intranet. These reports are used by plant operations, maintenance and control departments—to measure, understand and address the top items that are limiting the site’s profitability. In the past, these reports took maintenance and production departments weeks to assimilate—which now automated are available continuously and immediately."))
    b.append(p("The many analysis functions include: top 10 lists of the most costly and frequently occurring production limitations; mechanical availability key performance indicators (KPIs); and sequence of events, to name a few."))
    b.append(p("ProcessMORe is the downtime/missed opportunity reporting module in Matrikon’s ProcessSuite. ProcessSuite is part of Matrikon’s three tiered solution for Integrated Industrial Intelligence—MI3."))
    b.append(p("<b>Economics.</b> Example benefits include improving mechanical availability by 7%."))
    b.append(p("<b>Commercial installations.</b> ProcessMORe is installed and licensed at over 10 facilities."))
    b.append(p("<b>Licensor.</b> Matrikon International, Inc."))
    b.append(fig(8, F.fig_f168()))

    # ---------------------- OPC data management (PDF p. 154)
    b.append(p("<b>Plant information (OPC data management)</b>"))
    b.append(p("<b>Application.</b> Matrikon’s OPC Data Manager (ODM) is a software application that transfers data from one OPC server to another. Use ODM when you need to share data between two or more control systems (e.g., PLC and a DCS). With ODM, this connectivity can be accomplished with standard off-the-shelf software."))
    b.append(p("<b>Strategy.</b> Traditional OPC-enabled systems share data by implementing one application as an OPC client and another as an OPC server. But sometimes neither application is an OPC client; instead, both are servers. Two OPC servers cannot exchange data since they are designed to respond to a client’s requests and are unable to generate requests. Matrikon’s ODM solves this problem by acting as a “double-headed” or “thin” OPC client to both servers. It requests data from one server and immediately sends it to the other OPC server."))
    b.append(p("Benefits include: • No programming (use drag-and-drop operation instead) • Bidirectional read/write • Support for OPC 1.0a and 2.0 • Runs as a Windows service."))
    b.append(p("ODM is part of Matrikon’s OPCSuite of solutions. OPCSuite is the universal connectivity and interoperability tier of Matrikon’s three-tier solution suite for Integrated Industrial Intelligence—MI3."))
    b.append(p("<b>Economics.</b> ODM is an off-the-shelf software application that connects control systems that have OPC servers. With ODM, users avoid the need to use proprietary hardware solutions to bridge their control systems. Since no programming is required, users can get the connectivity quickly."))
    b.append(p("<b>Commercial installations.</b> The OPC Data Manager has been used in over 100 applications."))
    b.append(p("<b>Licensor.</b> Matrikon International, Inc."))

    # ----------- Operating envelope models (PDF pp. 155-156)
    b.append(p("<b>Plant information (operating envelope models)</b>"))
    b.append(p("<b>Application.</b> Geometric Process Control (GPC) utilizes the operating envelope where a process achieves a desired operating objective such as target values of KPIs and/or specified intermediate component or final product qualities. C:Suite Process Modeller (CPM) captures variable interaction information from the shape of the envelope allowing a much more detailed and nonlinear description of the envelope than could ever be obtained with equations. For the user, this is a wholly nonmathematical method of creating a real-time process model."))
    b.append(p("KPIs and product qualities that cannot be measured in real time are inferred from the shape of the operating envelope and available values of process variables. The envelope is shown to the operator on a multivariable graph using only existing process and quality variables with which he or she is already familiar. The current value of each variable is shown as a black dot and the ever-changing space available around these values within the operating envelope is shown as an inner envelope in green. Keeping the process inside the green envelope achieves the operating objectives by which the operating envelope was chosen."))
    b.append(p("Keeping inside the green envelope can be substantially simplified and improved by process control using traditional or MPC process controls. The inner green envelope corresponds to the constraints in an MPC control scheme and may offer further synergy if coupled with MPC and used to provide new constraint values to MPC at each time step, thus allowing MPC to provide better short-term dynamic moves and avoiding traditional MPC problems such as “constraint corners” or always-wrong fixed constraint values."))
    b.append(p("When CPM detects that the process is straying outside the operating envelope in a single- or multivariate sense it displays the violations as alarms or alerts and generates corrective movements of manipulated variables using an advisory algorithm. Results of the advisory algorithm can be shown to operators as operating advice or passed to process control as new setpoints or targets."))
    b.append(p("The advisory algorithm is the same for continuous and batch processes and unsteady state startup/shutdown processes. It does not require a rule base or neural net or any development on the part of the user. The geometric basis of the advisory algorithm ensures that the operating advice it generates is intrinsically safe since it can only ever direct the process into the operating envelope."))
    b.append(p("When the process is inside the operating envelope, further opportunity exists for real-time optimization. This is implemented without additional user effort by a combination of operator-set objectives and target ranges on quality and/or process variables, and is presented identically to advice from the advisory algorithm so that no further operator interface training is required. No steady-state detector or first-principles model are required. Data points representing cases from existing steady-state models can be added to observed data points from the process historian to enlarge the operating space when"))

    # --------------------------------------------- continued (PDF p. 156)
    b.append(p("<b>Plant information (operating envelope models), continued</b>"))
    b.append(p("creating the operating envelope using the C:Suite Visual Explorer."))
    b.append(p("<b>Capabilities.</b> C:Suite Process Modeller (CPM) operates on a PC with Microsoft Windows NT, 2000 or XP. It requires CVE for creating models and post-analysis of online and offline runs. It includes many features to assist in developing, testing, implementing and ongoing maintenance of models including a basic real-time interface, real-time simulation driven by files of data from a process historian and generating a traditional alarm log as well as a detailed run history that can subsequently be used by CVE for detecting large-scale order in the process such as alarm clusters corresponding to particular process behavior."))
    b.append(p("<b>Economics.</b> One 300,000 tpy plant is achieving benefits of $1.2M/year. This represents a better than 350% ROI over five years. The new multivariable methods GPC employs for process alarm management are expected to reduce the number of minor incidents that would have previously escalated into major incidents. These have been estimated by the ASM Consortium at 3–8% of capacity per year. GPC recognizes that all problems with alarms begin with the values at which alarm limits are set and provides the first-ever methods to calculate these values. GPC won the European Process Safety Centre (EPSC) Award in 2003 for the biggest single contribution to increasing process safety. The US equivalent of the EPSC is considered to be the CPSC."))
    b.append(p("<b>Commercial installations.</b> At July 2005, there are six commercial implementations in the UK and Northern Europe at various stages of implementation. Two are fully operational."))
    b.append(p("<b>Licensor.</b> Curvaceous Software Limited."))
    b.append(fig(9, F.fig_f169()))

    # --------- Outbound inventory management (PDF pp. 157-158)
    b.append(p("<b>Plant information (outbound inventory management)</b>"))
    b.append(p("<b>Application.</b> Manufactured product inventory levels are collected from storage vessels at customer sites and displayed for secure viewing by product management personnel. Centralized field inventory data viewing allows product personnel to optimize production schedules, product shipments and enhance customer service. Customers benefit from a “just-in-time” or consignment purchasing model that reduces working capital and product restocking efforts."))
    b.append(p("<b>Strategy.</b>"))
    b.append(p("<b>Remote-hosted solution:</b> Product inventory data are collected from new or existing inventory measurement devices and transferred to a central database where they are accessible to customer service representatives and other product management personnel. Data are securely collected across available channels (Internet, telephone, paging network, satellite, etc.)."))
    b.append(p("<b>Secure AnyWhere/AnyTime access:</b> Inventory data access is typically via a set of user-specific password-protected Web pages, allowing anywhere/anytime access from any Internet-connected device. Alternatively, collected data can be forwarded back to plant or corporate systems for integrating with local production planning or optimization tools. All user access is to the Web pages so that there is no additional load to the remote site systems."))
    b.append(p("<b>User-configurable electronic alerting:</b> Each application comes with the ability to automatically alert product and/or operations personnel of changes in inventory levels versus specified targets or limits. Alerts are set on a per-user basis and can be received via e-mail, cellphone, pager, etc."))
    b.append(p("<b>Multi-customer inventory management:</b> The Outbound Product Management application is delivered as a monthly service, suitable for use by any number of products at multiple customer sites. Automated data collection takes place for each site, allowing product personnel to take on complete inventory management responsibility for their customers. This reduces working capital and product restocking costs for the customer, and often leads to exclusive multiyear supply arrangements."))
    b.append(p("<b>Economics.</b> The Outbound Inventory Management application provides the following benefits: • Increased customer loyalty • Improved product management, eliminating customer “rush shipment” requests • Improved product and operations planning"))

    # --------------------------------------------- continued (PDF p. 158)
    b.append(p("<b>Plant information (outbound inventory management), continued</b>"))
    b.append(p("• Increased visibility into customer consumption and projected product demand • Reduced inventory reconciliation and transaction effort."))
    b.append(p("<b>Commercial installations.</b> As of mid-2005, WEB*VMI the Inventory Management solutions have been delivered for over 11,000 inventory locations around the world."))
    b.append(p("<b>Licensor.</b> Industrial Evolution, Inc."))
    b.append(fig(10, F.fig_f1610()))

    return "".join(b)
