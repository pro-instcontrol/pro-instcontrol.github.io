# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 16A (PDF pp. 143-150).

Printed entries: "Plant information (operational performance benchmarking)",
"Plant information (alarm and event collection and analysis)",
"Plant information (critical condition management)",
"Plant information (data reconciliation)",
"Plant information (inbound chemical management)" and
"Plant information (key performance indicator management)".
Figures 16.1-16.5 are simplified vector redrawings, not facsimiles.
Printed banner strips, sponsor banners and private-use glyphs are omitted.
"""
from hp_common import p, fig

import hpfig16 as F


def body_vi():
    b = []

    # ------------------ Operational performance benchmarking (PDF pp. 143-144)
    b.append(p("<b>Thông tin nhà máy (đánh giá chuẩn hiệu quả vận hành)</b>"))
    b.append(p("<b>Ứng dụng.</b> Ứng dụng Đánh giá hiệu quả Định chuẩn IndustryBest tự động hóa các khía cạnh chính của quy trình đánh giá định chuẩn do Solomon Associates thiết lập nhằm cung cấp phản hồi thời gian thực về hoạt động của nhà máy so với các mục tiêu hiệu quả đã đề ra, các địa điểm vận hành cùng hệ thống hoặc các đối thủ cạnh tranh cùng nhóm. Dữ liệu vận hành được đối chiếu với các chuẩn mực do Solomon định nghĩa để cung cấp cái nhìn cạnh tranh và cơ sở cho những gia tăng có thể đo lường và bền vững về hiệu quả vận hành và năng suất, dẫn đến tăng cường khả năng sinh lời và thị phần."))
    b.append(p("<b>Chiến lược.</b> Chuẩn Solomon: Dữ liệu vận hành thời gian thực từ từng nhà máy được thu thập từ các hệ thống hiện có tại chỗ và chuyển đến cơ sở dữ liệu tập trung an toàn tại Industrial Evolution để tích hợp với ứng dụng đánh giá định chuẩn của Solomon. Kết quả ứng dụng được đối chiếu với các Nghiên cứu Solomon trước đây và kinh nghiệm thực tế, sau đó gửi trở lại nhà máy để trình bày trước ban quản lý và nhân viên vận hành."))
    b.append(p("<b>Bảo mật dữ liệu nghiêm ngặt:</b> Bảo mật dữ liệu là yếu tố then chốt của ứng dụng này—theo nhiều năm kinh nghiệm đánh giá định chuẩn của Solomon Associates, không dữ liệu nào được cung cấp cho bất kỳ cá nhân hoặc công ty nào ngoài những bên được công ty vận hành ủy quyền. Mọi liên lạc dữ liệu đều thực hiện qua Mạng riêng ảo (Virtual Private Network), với mã hóa và nén dữ liệu được dùng để bảo vệ thêm các lần truyền dữ liệu riêng lẻ hoặc kết quả ứng dụng."))
    b.append(p("<b>Cảnh báo điện tử có thể cấu hình theo người dùng:</b> Mỗi ứng dụng IndustryBest đều có khả năng tự động cảnh báo nhân viên nhà máy và/hoặc nhà cung cấp khi kết quả đánh giá hiệu quả thay đổi so với các mục tiêu hoặc giới hạn quy định. Cảnh báo được thiết lập theo từng người dùng và có thể nhận qua e-mail, điện thoại di động, máy nhắn tin, v.v."))
    b.append(p("<b>Giao tiếp với các hệ thống hiện có:</b> Ứng dụng IndustryBest có thể thu thập dữ liệu từ hơn 350 loại hệ thống và thiết bị của nhà máy để chuyển giao an toàn. Dữ liệu thu thập có thể được nhân viên nhà máy xem lại trước khi chạy ứng dụng, nếu muốn. Kết quả ứng dụng có thể được lưu trở lại hệ thống điều khiển tại chỗ, cơ sở dữ liệu thời gian thực, v.v., để nhân viên nhà máy truy cập và sử dụng theo quyền truy cập đã thiết lập."))
    b.append(p("<b>Mô hình cung cấp dịch vụ:</b> Ứng dụng Đánh giá hiệu quả Định chuẩn IndustryBest được cung cấp dưới dạng dịch vụ hàng tháng bởi Solomon Associates và Industrial Evolution. Khách hàng có thể chọn từ nhiều chỉ số hiệu quả được tính toán để đánh giá định chuẩn so với nhóm đồng đẳng phù hợp trong thị trường hoặc khu vực địa lý của mình."))

    # --------------------------------------------- continued (PDF p. 144)
    b.append(p("<b>Thông tin nhà máy (đánh giá chuẩn hiệu quả vận hành), tiếp theo</b>"))
    b.append(p("<b>Kinh tế.</b> IndustryBest mang đến các thành phần giá trị cao từ các nghiên cứu đánh giá định chuẩn hai năm một lần đã được thiết lập vững chắc của Solomon Associates tới nhà máy dưới dạng các chỉ số hiệu quả và cạnh tranh thời gian thực. Điều này làm tăng nhận thức về chi phí vận hành, hiệu quả nhà máy và hiệu quả tổng thể của nhà máy, dẫn đến nhận thức cạnh tranh cao hơn và khả năng sinh lời bền vững."))
    b.append(p("<b>Các lắp đặt thương mại.</b> IndustryBest đã được cung cấp thương mại với việc lắp đặt các thành phần chính khác nhau tại các nhà máy lọc dầu từ năm 2001. Các dịch vụ kết nối an toàn, thu thập dữ liệu và lưu trữ nền tảng đã được cung cấp cho hơn 1,000 địa điểm và thiết bị trên toàn thế giới."))
    b.append(p("<b>Đơn vị cấp phép.</b> Industrial Evolution, Inc. và Solomon Associates."))
    b.append(fig(1, F.fig_f161()))

    # ----------- Alarm and event collection and analysis (PDF p. 145)
    b.append(p("<b>Thông tin nhà máy (thu thập và phân tích báo động và sự kiện)</b>"))
    b.append(p("<b>Ứng dụng.</b> ProcessGuard cung cấp giải pháp hoàn chỉnh để quản lý các điều kiện và tình huống quan trọng. Nhiều người vận hành đã trở nên kém nhạy với các báo động quan trọng do số lượng báo động khổng lồ hiện dễ dàng được thiết lập trên hầu hết các hệ thống điều khiển (DCS). Cả an toàn và khả năng sinh lời đều có thể bị ảnh hưởng bởi việc quản lý không đúng các tình huống quan trọng, và ngành công nghiệp đã chứng kiến những tổn thất hàng triệu đô la do: hư hại thiết bị, mất sản lượng hoặc giảm mức độ an toàn. ProcessGuard là một hệ thống lưu trữ báo động và công cụ lập chiến lược, thu thập tất cả báo động và sự kiện từ mọi hệ thống điều khiển chính, và phân tích thông tin này để xác định các vấn đề về chiến lược báo động, cũng như nhanh chóng thực hiện rà soát sự kiện—cải thiện hoạt động và an toàn nhà máy."))
    b.append(p("<b>Chiến lược.</b> ProcessGuard là ứng dụng dựa trên máy chủ trực tuyến, thu thập thông tin báo động và sự kiện từ bất kỳ DCS nào qua kết nối mạng hoặc cổng máy in nối tiếp. Các báo cáo phân tích của ProcessGuard có thể được xem bởi bất kỳ PC được ủy quyền nào trong mạng của địa điểm, cho phép kỹ sư hoặc kỹ thuật viên truy cập thông tin về bất kỳ khủng hoảng hiện tại hoặc quá khứ nào từ văn phòng của họ—giúp họ bước vào phòng điều khiển với các khuyến nghị thay vì các câu hỏi."))
    b.append(p("Các chức năng phân tích phong phú bao gồm: danh sách top 10 các báo động xuất hiện thường xuyên nhất, các chỉ số hiệu quả then chốt (KPI) hữu ích và trình tự sự kiện, kể ra một vài. ProcessGuard được phát triển theo hướng dẫn EEUMA và phản hồi của ngành."))
    b.append(p("ProcessGuard có khả năng kết nối phổ dụng với mọi hệ thống điều khiển của nhà máy và được tích hợp với các hệ thống lưu trữ lịch sử quy trình, cho phép xem đồng thời dữ liệu báo động và dữ liệu quy trình—thể hiện rõ trình tự sự kiện. Các mẫu chuẩn cho mọi hệ thống và cấu hình chính cho phép lắp đặt nhanh chóng và mang lại giá trị tức thì."))
    b.append(p("ProcessGuard là mô-đun quản lý báo động và sự kiện của ProcessSuite của Matrikon. ProcessSuite là một phần của giải pháp ba tầng của Matrikon cho Trí tuệ Công nghiệp Tích hợp—MI3."))
    b.append(p("<b>Kinh tế.</b> Ví dụ về lợi ích bao gồm: giảm 50–70% số báo động, xác định được hoạt động tốn kém (như van bị mở sai), tăng thông lượng, vận hành sát giới hạn nhà máy hơn, vận hành ổn định hơn nhờ xác định được độ biến động hoặc điều khiển kém (thể hiện qua báo động thường xuyên và/hoặc thay đổi chế độ bộ điều khiển thường xuyên), tăng hiệu quả của nhân viên kỹ thuật, hệ số sẵn sàng cao hơn cho các bộ điều khiển điều tiết và bộ điều khiển dự báo đa biến dựa trên mô hình."))
    b.append(p("<b>Các lắp đặt thương mại.</b> ProcessGuard đã được lắp đặt và cấp phép tại hơn 100 địa điểm trên toàn thế giới, bao gồm các cơ sở ở Bắc Mỹ, Trung Đông, Châu Á, Châu Âu và Úc."))
    b.append(p("<b>Đơn vị cấp phép.</b> Matrikon International, Inc."))
    b.append(fig(2, F.fig_f162()))

    # -------------------------- Critical condition management (PDF p. 146)
    b.append(p("<b>Thông tin nhà máy (quản lý điều kiện quan trọng)</b>"))
    b.append(p("<b>Ứng dụng.</b> Các điều kiện quan trọng phát sinh từ các nhiễu loạn quy trình với hậu quả tiềm ẩn từ những xáo trộn nhỏ đến các sự cố thảm khốc. Dữ liệu ngành tiếp tục cho thấy phần lớn trong số đó có thể được giảm thiểu tác động hoặc hoàn toàn tránh được nhờ hành động kịp thời và chính xác của người vận hành. AMO Suite, AMO Plus và PlantState Suite cung cấp giải pháp hoàn chỉnh lấy người vận hành làm trung tâm để quản lý điều kiện quan trọng (CCM), giải quyết các lĩnh vực chính: • Quản lý báo động • Hiệu năng vòng điều khiển • Phát hiện sớm lỗi và chẩn đoán • Quản lý chuyển tiếp • Tự động hóa theo quy trình."))
    b.append(p("<b>Chiến lược.</b> Đối chiếu hiệu quả vận hành của nhà máy trong quản lý điều kiện quan trọng với kho tri thức và thực hành tốt nhất trong ngành của PAS. Sau đó, áp dụng cách tiếp cận mang tính chỉ định để cải tiến với một kế hoạch cải tiến chi tiết, tùy chỉnh, sử dụng các khái niệm six sigma."))
    b.append(p("<b>Kinh tế.</b> Động lực kinh tế rất lớn nếu xét đến tác động của mất sản lượng, hư hại thiết bị và cơ sở vật chất, các lần vượt giới hạn môi trường và nguy hiểm đến tính mạng con người. Các nhóm nghiên cứu tập trung vào ngành ước tính tổn thất do sự cố ở mức 3–8% tổng công suất sản xuất mỗi năm, hay hơn $20 tỷ/năm tại Mỹ."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Hiện có hơn 100 lắp đặt CCM với nhiều thành phần phần mềm khác nhau từ AMO Suite, AMO Plus và PlantState Suite."))
    b.append(p("<b>Đơn vị cấp phép.</b> PAS, Inc."))

    # -------------------------------------- Data reconciliation (PDF p. 147)
    b.append(p("<b>Thông tin nhà máy (đối chiếu dữ liệu)</b>"))
    b.append(p("<b>Ứng dụng.</b> Công nghệ phần mềm đối chiếu dữ liệu thời gian thực DATREC được dùng để nâng cao độ chính xác của phép đo và/hoặc tạo ra các giá trị bị thiếu trong trường hợp thiết bị hiện trường không đủ hoặc bị lỗi. Phần mềm này được thiết kế để vận hành hoàn toàn tự động trên các thiết bị quy trình và mạng tiện ích. Nó nâng cao khả năng sẵn có của các chiến lược điều khiển quy trình nhờ phát hiện trực tuyến các lỗi thiết bị đo và cung cấp dữ liệu nhất quán cho các ứng dụng như: tối ưu hóa quy trình, lập lịch trình, chẩn đoán thiết bị, đối chiếu cân bằng khối lượng toàn nhà máy, giám sát hiệu năng thiết bị và bảo trì thiết bị đo."))
    b.append(p("<b>Chiến lược.</b> Với các kỹ thuật thống kê tiên tiến, DATREC đối chiếu các giá trị đo thô bằng các quan hệ dự phòng liên kết các phép đo này và tính đến độ chính xác của thiết bị đo."))
    b.append(p("Phiên bản mới nhất của DATREC cung cấp các tính năng sau: • Xử lý tự động các sai số lớn trên phép đo • Tạo hướng dẫn thiết bị đo cho công tác bảo trì • Cân bằng khối lượng, enthalpy và thành phần tuyến tính và phi tuyến • Tính toán động cho các thiết bị không được giám sát hoặc vượt thang đo • Tự động cấu hình lại hệ thống để phù hợp với thay đổi chế độ vận hành của thiết bị quy trình."))
    b.append(p("Phần mềm DATREC có hai chế độ vận hành: • Chế độ trực tuyến tự động để cung cấp dữ liệu cho các hệ thống máy tính khác • Chế độ ngoại tuyến để xây dựng các ứng dụng đối chiếu, cũng như cho các nghiên cứu thiết bị đo."))
    b.append(p("<b>Kinh tế.</b> DATREC được dùng để cải thiện giám sát quy trình và nâng cao hiệu năng của các ứng dụng tối ưu hóa phía sau. Nó đơn giản hóa bảo trì thiết bị đo, góp phần tăng độ chính xác của cảm biến, cung cấp thông tin đáng tin cậy cho tối ưu hóa thời gian thực và tối ưu hóa việc bố trí cảm biến thông qua các nghiên cứu thiết bị đo."))
    b.append(p("<b>Các lắp đặt thương mại bởi Technip.</b> DATREC trực tuyến đã được lắp đặt tại hơn 120 thiết bị quy trình của nhà máy lọc dầu, nhà máy ethylene hoặc mạng tiện ích tại nhiều địa điểm ở Châu Âu, Trung Đông và Hoa Kỳ."))
    b.append(p("<b>Đơn vị cấp phép.</b> Total."))
    b.append(fig(3, F.fig_f163()))

    # ---------------------- Inbound chemical management (PDF pp. 148-149)
    b.append(p("<b>Thông tin nhà máy (quản lý hóa chất đầu vào)</b>"))
    b.append(p("<b>Ứng dụng.</b> Mức tồn kho hóa chất mua được thu thập và hiển thị để nhà cung cấp hóa chất xem an toàn. Thông tin này được nhà cung cấp dùng để quản lý việc giao hóa chất đến địa điểm và hỗ trợ mô hình mua hàng “just-in-time”, trong đó nhà cung cấp vẫn giữ quyền sở hữu hóa chất cho đến thời điểm nhà máy tiêu thụ. Điều này giảm vốn lưu động tại nhà máy, đồng thời giảm thiểu rủi ro cung ứng và chi phí mua hàng."))
    b.append(p("<b>Chiến lược.</b> Giải pháp lưu trữ từ xa: Dữ liệu tồn kho hóa chất được thu thập từ các hệ thống hiện có tại chỗ và chuyển đến cơ sở dữ liệu tập trung, nơi từng nhà cung cấp có thể truy cập thông tin tồn kho về sản phẩm của mình theo ủy quyền của nhà máy. Việc thu thập dữ liệu vào cơ sở dữ liệu tập trung được thực hiện từ các PLC, mạng điều khiển, cơ sở dữ liệu thời gian thực hiện có, v.v., với liên lạc an toàn, mã hóa qua các kênh sẵn có (Internet, điện thoại, mạng nhắn tin, vệ tinh, v.v.)."))
    b.append(p("<b>Truy cập an toàn mọi nơi/mọi lúc:</b> Nhà cung cấp chỉ truy cập qua các trang web an toàn được bảo vệ bằng mật khẩu, từ bất kỳ PC nào kết nối Internet hoặc thiết bị không dây. Mọi truy cập của người dùng chỉ giới hạn ở các trang Web; không cấp quyền truy cập vào bất kỳ hệ thống nào của địa điểm."))
    b.append(p("<b>Cảnh báo điện tử có thể cấu hình theo người dùng:</b> Mỗi ứng dụng đều có khả năng tự động cảnh báo nhân viên nhà máy và/hoặc nhà cung cấp khi mức tồn kho thay đổi so với mục tiêu hoặc giới hạn quy định. Cảnh báo được thiết lập theo từng người dùng và có thể nhận qua e-mail, điện thoại di động, máy nhắn tin, v.v."))
    b.append(p("<b>Hoạt động với các hệ thống kinh doanh hiện có:</b> WEB*VMI giao tiếp với hầu hết các hệ thống doanh nghiệp, cho phép thông tin đặt hàng lại tự động thúc đẩy việc giao hàng sản phẩm. Ứng dụng cũng có thể chuyển dữ liệu tồn kho thời gian thực—ngay khi thu thập—đến các hệ thống kinh doanh để tối ưu hóa sản phẩm, lập lịch hậu cần, v.v."))
    b.append(p("<b>Dịch vụ quản lý tồn kho từ bất kỳ nhà cung cấp nào:</b> Ứng dụng Quản lý hóa chất Đầu vào được cung cấp dưới dạng dịch vụ hàng tháng, phù hợp cho 1 hoặc 100 nhà cung cấp. Mỗi nhà cung cấp có thể đảm nhận hoàn toàn trách nhiệm quản lý tồn kho, loại bỏ vốn lưu động và nhân viên nhà máy vốn cần thiết để mua và lưu trữ hóa chất tại chỗ."))
    b.append(p("<b>Kinh tế.</b> Ứng dụng Quản lý tồn kho Đầu vào mang lại các lợi ích sau: • Giảm vốn lưu động • Đảm bảo nguồn cung tồn kho • Tránh các lô hàng “gấp” • Giảm công sức đối chiếu tồn kho và giao dịch"))

    # --------------------------------------------- continued (PDF p. 149)
    b.append(p("<b>Thông tin nhà máy (quản lý hóa chất đầu vào), tiếp theo</b>"))
    b.append(p("<b>Các lắp đặt thương mại.</b> Tính đến giữa năm 2005, các giải pháp Quản lý tồn kho WEB*VMI đã được cung cấp cho hơn 11,000 địa điểm tồn kho trên khắp thế giới."))
    b.append(p("<b>Đơn vị cấp phép.</b> Industrial Evolution, Inc."))
    b.append(fig(4, F.fig_f164()))

    # ----------- Key performance indicator management (PDF p. 150)
    b.append(p("<b>Thông tin nhà máy (quản lý chỉ số hiệu quả then chốt)</b>"))
    b.append(p("<b>Ứng dụng.</b> KPI là giải pháp để quản lý các chỉ số hiệu quả then chốt (KPI). Giải pháp cung cấp các màn hình hiển thị và tùy chọn biểu đồ toàn diện để rà soát hiệu quả KPI, cùng khả năng “drill down” nhằm hỗ trợ xác định vấn đề. Giải pháp KPI bao gồm đầy đủ khả năng báo cáo và cảnh báo không đạt chuẩn. Điều này cho phép gửi thư điện tử tới các bên có trách nhiệm khi KPI vi phạm giới hạn hoặc khi cần leo thang."))
    b.append(p("<b>Chiến lược.</b> Mỗi KPI gắn liền với một mục tiêu kinh doanh. Nhìn chung, mỗi KPI sẽ có một giá trị mục tiêu có thể thay đổi theo thời gian. Giá trị thực tế của KPI được so sánh với giá trị mục tiêu để xác định mức độ tiến bộ hướng tới mục tiêu kinh doanh. Các biểu mẫu dựa trên Web của RISnet (hoặc giao diện), bao gồm trình khám phá KPI và điều hướng Resolving, cung cấp môi trường rất linh hoạt để quản lý và phân tích KPI."))
    b.append(p("Dữ liệu KPI có thể được nhập thủ công, trích trực tiếp từ các cơ sở dữ liệu thời gian thực được kết nối, hoặc là kết quả của các phép tính phức tạp được thực hiện bằng mô-đun Recalculator."))
    b.append(p("Các biểu mẫu Web có sẵn dành riêng cho việc giám sát tiến độ của KPI: Người dùng có thể duyệt hệ thống phân cấp KPI và đi sâu để xem giá trị của các KPI phụ thuộc. Có sẵn công cụ biểu đồ để vẽ KPI so với các giới hạn của nó."))
    b.append(p("Quản lý KPI là một phần của bộ ứng dụng RESOLUTION và là tầng Operations Business Strategy Suite trong giải pháp ba tầng của Matrikon cho Trí tuệ Công nghiệp Tích hợp—MI3."))
    b.append(p("<b>Lợi ích.</b> KPI cho phép người dùng nhìn thấy “cái rừng thay vì cái cây” (“wood for the trees”). Thay vì bị ngập trong lượng thông tin khổng lồ, KPI cô đọng thông tin thành một vài chỉ số dễ theo dõi. Ngay khi một chỉ số lệch khỏi trục, khả năng đi sâu cho phép tập trung vào khu vực có vấn đề. Vì KPI được xây dựng trên cơ sở dữ liệu RESOLUTION, các KPI có quyền truy cập vào mọi dữ liệu của nhà máy: an toàn, kỹ thuật, vận hành, kinh tế và hơn thế nữa."))
    b.append(p("Kết hợp với giải pháp Thiết lập mục tiêu của RESOLUTION, một lắp đặt đã báo cáo phá vỡ 18 kỷ lục vận hành trong tháng ngay sau khi lắp đặt. Lợi ích được ước tính trong khoảng $8 triệu đến $20 triệu/năm."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Các mô-đun KPI của RESOLUTION đã được lắp đặt tại 13 địa điểm."))
    b.append(p("<b>Đơn vị cấp phép.</b> Matrikon International, Inc."))
    b.append(fig(5, F.fig_f165()))

    return "".join(b)


def body_en():
    b = []

    # ------------------ Operational performance benchmarking (PDF pp. 143-144)
    b.append(p("<b>Plant information (operational performance benchmarking)</b>"))
    b.append(p("<b>Application.</b> The IndustryBest Performance Benchmarking application automates key aspects of the benchmarking process established by Solomon Associates to deliver real-time feedback on plant operations versus established performance goals, sister operating sites or peer group competitors. Operating data are validated against Solomon-defined norms to provide competitive insight and a basis for measurable and sustainable increases in operational efficiency and productivity, leading to strengthened profitability and market share."))
    b.append(p("<b>Strategy.</b> Solomon benchmarks: Real-time operating data from individual plants are collected from existing onsite systems and transferred to a secure, central database at Industrial Evolution for integration with the Solomon benchmarking application. Application results are validated versus past Solomon Studies and experience and sent back to the plant site for display to management and operations personnel."))
    b.append(p("<b>Rigorous Data Security:</b> Data security is key to this application—in accordance with Solomon Associates' years of benchmarking experience, no data are made available to any individual or company outside of those authorized by the operating company. All data communication is via Virtual Private Network only, with data encryption and compression used to further secure individual data transfers or application results."))
    b.append(p("<b>User-configurable electronic alerting:</b> Each IndustryBest application comes with the ability to automatically alert plant and/or vendor personnel of changes in performance benchmarking results versus specified targets or limits. Alerts are set on a per-user basis and can be received via e-mail, cellphone, pager, etc."))
    b.append(p("<b>Interfaces to existing systems:</b> The IndustryBest application is able to collect data from over 350 types of plant systems and devices for secure data transfer. Collected data can be optionally reviewed by plant personnel prior to application execution. Application results can be stored back in the onsite control system, real-time database, etc., for access and use by plant personnel, per their established access privileges."))
    b.append(p("<b>Service delivery model:</b> The IndustryBest Performance Benchmarking application is available as a monthly service from Solomon Associates and Industrial Evolution. Customers can select from a range of calculated performance indicators to be benchmarked versus appropriate peer group(s) in their market or geography."))

    # --------------------------------------------- continued (PDF p. 144)
    b.append(p("<b>Plant information (operational performance benchmarking), continued</b>"))
    b.append(p("<b>Economics.</b> IndustryBest brings the high-value components of the well-established Solomon Associates' biennial performance benchmarking studies to the plant as real-time performance and competitive indicators. This increases awareness of operating costs, plant efficiencies and overall plant performance, resulting in heightened competitive awareness and sustainable plant profitability."))
    b.append(p("<b>Commercial installations.</b> IndustryBest has been commercially available with installation of various key components at oil refineries since 2001. The underlying secure connectivity, data collection and hosting services have been delivered to over 1,000 sites and units around the world."))
    b.append(p("<b>Licensor.</b> Industrial Evolution, Inc. and Solomon Associates."))
    b.append(fig(1, F.fig_f161()))

    # ----------- Alarm and event collection and analysis (PDF p. 145)
    b.append(p("<b>Plant information (alarm and event collection and analysis)</b>"))
    b.append(p("<b>Application.</b> ProcessGuard provides a complete solution for critical condition and situation management. Many operators have become desensitized to critical alarms due to the sheer numbers of alarms that are now so easy to implement on most control systems (DCSs). Both safety and profitability can be affected by improper critical situation management, and the industry has seen losses of millions of dollars from: damage to equipment, lost production or reduced safety. ProcessGuard is an alarm historian and strategizer, collecting all alarms and events from all major control systems, and analyzing this information to identify alarm strategy issues, as well as quickly perform incident reviews—improving plant operations and safety."))
    b.append(p("<b>Strategy.</b> ProcessGuard is an online server-based application that collects alarm and event information from any DCS via a network or serial printer port connection. ProcessGuard analysis reports are viewable by any authorized PC on the site's network, allowing engineers or technicians to access information on any current or past crises from their office—enabling them to enter the control room prepared with recommendations, instead of questions."))
    b.append(p("The many analysis functions include: top 10 lists of most frequent occurring alarms, helpful key performance indicators (KPIs) and sequence of events, to name a few. ProcessGuard was developed following EEUMA guidelines and industry feedback."))
    b.append(p("ProcessGuard has universal connectivity to all plant control systems and is integrated with process historians, allowing simultaneous alarm and process data viewing—clearly showing the sequence of events. Standard templates for all major systems and configurations allow for fast installation and instant value."))
    b.append(p("ProcessGuard is the alarm and event management module for Matrikon's ProcessSuite. ProcessSuite is part of Matrikon's three-tier solution for Integrated Industrial Intelligence—MI3."))
    b.append(p("<b>Economics.</b> Example benefits include: 50–70% reduction in alarms, identifying costly operation (such as incorrectly opened valves), increased throughput, closer operation to plant constraints, more stable plant operation due to identifying variability or poor control (shown with frequent alarming and/or frequent controller mode changes), increased effectiveness of technical personnel, better in-service factor for regulatory and model-based multivariable predictive controllers."))
    b.append(p("<b>Commercial installations.</b> ProcessGuard is installed and licensed at over 100 sites worldwide, including facilities in North America, the Middle East, Asia, Europe and Australia."))
    b.append(p("<b>Licensor.</b> Matrikon International, Inc."))
    b.append(fig(2, F.fig_f162()))

    # -------------------------- Critical condition management (PDF p. 146)
    b.append(p("<b>Plant information (critical condition management)</b>"))
    b.append(p("<b>Application.</b> Critical conditions result from process disturbances with potential outcomes extending from minor upsets through catastrophic incidents. Industry data continue to show that most of these can be minimized in impact or completely avoided with timely and accurate operator actions. AMO Suite, AMO Plus and PlantState Suite provide a complete operator-centric solution to critical condition management (CCM) addressing the key areas of: • Alarm management • Control loop performance • Early fault detection &amp; diagnostics • Transition management • Procedural automation."))
    b.append(p("<b>Strategy.</b> Benchmark your plant performance in critical condition management against the PAS body of knowledge and industry best practices. Then, take a prescriptive approach to improvement with a detailed customized improvement plan employing six sigma concepts."))
    b.append(p("<b>Economics.</b> The economic incentive is large considering the impact of lost production, equipment and facility damage, environmental excursions and endangerment to human life. Industry-focused research groups estimate losses due to incidents at 3–8% of overall production capacity annually or over $20 billion/year in the US."))
    b.append(p("<b>Commercial installations.</b> There are currently over 100 CCM installations with a variety of software components from AMO Suite, AMO Plus and PlantState Suite."))
    b.append(p("<b>Licensor.</b> PAS, Inc."))

    # -------------------------------------- Data reconciliation (PDF p. 147)
    b.append(p("<b>Plant information (data reconciliation)</b>"))
    b.append(p("<b>Application.</b> The real-time data reconciliation software technology, DATREC, is used to improve accuracy of measurements and/or generate missing values in case of insufficient or faulty field instruments. This software is designed for fully automatic operation on process units and utility networks. It improves availability of process control strategies by online detection of instrumentation errors and provides consistent data for applications such as: process optimization, scheduling, equipment diagnosis, plantwide mass balance reconciliation, unit performance monitoring and instrumentation maintenance."))
    b.append(p("<b>Strategy.</b> With advanced statistical techniques, DATREC reconciles raw measurement values using redundancy relations linking these measurements and taking into account instruments accuracy."))
    b.append(p("The latest release of DATREC provides the following features: • Automatic processing of gross errors on measurements • Generation of an instrumentation guide for instrument maintenance • Linear and nonlinear mass, enthalpy and composition balances • Dynamic accounting of nonmonitored or out-of-scale instruments • Automatic system reconfiguration to match changes of process unit operating modes."))
    b.append(p("The DATREC software has two modes of operation: • An automatic online mode to provide data to other computer systems • An offline mode to build reconciliation applications, as well as for instrumentation studies."))
    b.append(p("<b>Economics.</b> DATREC is used to improve process monitoring and enhance performance of downstream optimization applications. It simplifies instrumentation maintenance, contributes to increased sensor accuracy, provides reliable information to real-time optimization and optimizes sensor implementation through instrumentation studies."))
    b.append(p("<b>Commercial installations by Technip.</b> DATREC online has been installed in more than 120 refineries process units, ethylene plants or utility networks at various sites in Europe, the Middle East and in the USA."))
    b.append(p("<b>Licensor.</b> Total."))
    b.append(fig(3, F.fig_f163()))

    # ---------------------- Inbound chemical management (PDF pp. 148-149)
    b.append(p("<b>Plant information (inbound chemical management)</b>"))
    b.append(p("<b>Application.</b> Purchased chemical inventory levels are collected and displayed for secure viewing by chemical vendors. This information is used by vendors to manage chemical deliveries to the site and supports a “just-in-time” purchasing model in which the vendor retains chemical ownership until the time of consumption by the site. This reduces working capital at the plantsite, while also minimizing supply risks and purchase costs."))
    b.append(p("<b>Strategy.</b> Remote-hosted solution: The chemical inventory data are collected from existing onsite systems and transferred to a central database where individual vendors can access their inventory information for their products as authorized by the plant. Data collection into the central database is from existing PLCs, control networks, real-time databases, etc., with secure, encrypted communications across available channels (Internet, telephone, paging network, satellite, etc.)."))
    b.append(p("<b>Secure AnyWhere/AnyTime access:</b> Vendor access is by secure password-protected web pages only, from any internet-connected PC or wireless device. All user access is to the Web pages only; no user access is granted to any site systems."))
    b.append(p("<b>User-configurable electronic alerting:</b> Each application comes with the ability to automatically alert plant and/or vendor personnel of changes in inventory levels versus specified targets or limits. Alerts are set on a per-user basis and can be received via e-mail, cellphone, pager, etc."))
    b.append(p("<b>Works with existing business systems:</b> WEB*VMI interfaces to most enterprise systems, allowing automated reorder information to drive product shipments. The application can also transfer real-time inventory data—as collected—to business systems for product optimization, logistics scheduling, etc."))
    b.append(p("<b>Inventory management services from any vendor:</b> The Inbound Chemical Management application is delivered as a monthly service, suitable for use by 1 or 100 vendors. Each vendor is able to take on complete inventory management responsibility, eliminating the working capital and plant personnel otherwise required for procuring and storing chemicals onsite."))
    b.append(p("<b>Economics.</b> The Inbound Inventory Management application provides the following benefits: • Reduced working capital • Guaranteed inventory supplies • Avoids “rush” shipments • Reduced inventory reconciliation and transaction effort"))

    # --------------------------------------------- continued (PDF p. 149)
    b.append(p("<b>Plant information (inbound chemical management), continued</b>"))
    b.append(p("<b>Commercial installations.</b> As of mid-2005, WEB*VMI Inventory Management solutions have been delivered for over 11,000 inventory locations around the world."))
    b.append(p("<b>Licensor.</b> Industrial Evolution, Inc."))
    b.append(fig(4, F.fig_f164()))

    # ----------- Key performance indicator management (PDF p. 150)
    b.append(p("<b>Plant information (key performance indicator management)</b>"))
    b.append(p("<b>Application.</b> KPI is a solution for managing key performance indicators (KPIs). It provides comprehensive displays and charting options for KPI performance review, and a “drill down” capability to facilitate identifying problems. Included in the KPI solution is full nonconformance reporting and alerting capability. This enables mail messages to be sent to responsible parties when KPIs violate limits, or when escalation is required."))
    b.append(p("<b>Strategy.</b> A KPI is linked to a business goal. In general, every KPI will have a target value that may change over time. The actual value of the KPI is compared to the target value to determine how much progress has been made toward achieving the business goal. RISnet's KPI Web-based forms (or interface) including a KPI explorer and Resolving navigation provide a very flexible environment for managing and analyzing KPIs."))
    b.append(p("KPI data can be entered manually, extracted directly from the attached real-time databases, or the result of complex calculations implemented using the Recalculator module."))
    b.append(p("Web forms are available specifically for monitoring the progress of KPIs: The user is able to browse the KPI hierarchy and drill down to reveal values for dependent KPIs. Charting tools are available to plot the KPI versus its limits."))
    b.append(p("KPI Management is part of the RESOLUTION applications suite and is the Operations Business Strategy Suite tier to Matrikon's three-tiered solution for Integrated Industrial Intelligence—MI3."))
    b.append(p("<b>Benefits.</b> KPI allows users to see the “wood for the trees.” Instead of being swamped by vast quantities of information, KPI distills the information down into a few indicators that are easy to watch. As soon as one indicator is out of alignment, the drill down capability allows focus to be brought on the problem area. Since KPI is built on the RESOLUTION database, KPIs have access to all plant data: safety, engineering, operational, economic and more."))
    b.append(p("In combination with RESOLUTION's Target-Setting solution, one installation reported breaking 18 operating records the month after installation. Benefits were estimated at between $8 million and $20 million/yr."))
    b.append(p("<b>Commercial installations.</b> RESOLUTION KPI modules have been installed on 13 sites."))
    b.append(p("<b>Licensor.</b> Matrikon International, Inc."))
    b.append(fig(5, F.fig_f165()))

    return "".join(b)
