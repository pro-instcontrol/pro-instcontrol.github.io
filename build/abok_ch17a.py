# -*- coding: utf-8 -*-
"""ABOK Unit 17 — Topic 17, Building Automation (prose writer A).

Opener plus sections 17.1, 17.2, 17.2.1, 17.3 and 17.4 in Vietnamese and
English. The integration shell supplies the h2/h3, topic highlights, the
later sections, the author bio, source note and copyright line. Printed
spellings and attributions are retained verbatim in the English body.
"""
from abok_common import h4, p, ul, table, fig
import abokfig17 as F
import abok_tbl171 as T

BYLINE = "Ken Sinclair · ISA, 2006 (2nd ed.)"


def body_vi():
    b = []
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("17.1 Giới thiệu &amp; Tổng quan",
                "17.1 Introduction &amp; Overview"))
    b.append(p("Chương này nhằm cung cấp cái nhìn sâu sắc về ngành công nghiệp "
               "tự động hóa các tòa nhà lớn. Mỗi tòa nhà lớn có một hệ thống "
               "điều hòa không khí sưởi ấm, thông gió và làm mát (heating, "
               "ventilating, and cooling — HVAC) được thiết kế riêng, trên đó "
               "các điều khiển tự động được áp dụng. Kiểm soát truy cập, an "
               "ninh, phòng cháy, an toàn sinh mạng, điều khiển chiếu sáng và "
               "các hệ thống tòa nhà khác cũng được tự động hóa như một phần "
               "của hệ thống tự động hóa tòa nhà (building automation system). "
               "Các hệ thống này được ban quản lý tòa nhà theo dõi tại chỗ và "
               "từ xa bằng công nghệ máy tính tiêu chuẩn. Trước đây, điều này "
               "được thực hiện bằng các hệ thống truyền thông độc quyền sử "
               "dụng modem điện thoại, nhưng hiện nay xu hướng là trình bày "
               "dựa trên trình duyệt (browser-based presentation) sử dụng "
               "truy cập Internet với các chuẩn truyền thông mở."))
    b.append(p("Các tên gọi dành cho hệ thống tự động hóa tòa nhà rất đa dạng:"))
    b.append(ul([
        "Hệ thống Tự động hóa Tòa nhà hay Building Automation Systems hoặc BAS;",
        "Hệ thống Quản lý Tòa nhà hay Building Management Systems hoặc BMS;",
        "Hệ thống Quản lý Cơ sở vật chất hay Facility Management Systems hoặc FMS;",
        "Hệ thống Quản lý Năng lượng hay Energy Management Systems hoặc EMS;",
        "Hệ thống Điều khiển Quản lý Năng lượng hay Energy Management Control "
        "Systems hoặc EMCS;",
        "Hệ thống Tiện nghi Khách hàng hay Client Comfort System hoặc CCS.",
    ]))
    b.append(p("Ngoài ra còn có nhiều tên gọi khác, dựa trên các chức năng của "
               "tòa nhà như điều khiển chiếu sáng, phòng cháy/an toàn sinh "
               "mạng, an ninh, video, biển báo kỹ thuật số (digital signage), "
               "v.v."))
    b.append(p("Các hệ thống điều khiển khí hậu cơ bản (HVAC của tòa nhà) khác "
               "nhau rất nhiều, tùy thuộc vào yêu cầu của chủ sở hữu và của tòa "
               "nhà cũng như thiết kế của kỹ sư cơ khí. Để cung cấp cái nhìn "
               "về toàn bộ quá trình, chương này đưa vào một ví dụ về cách bố "
               "trí thiết kế dụng cụ cho một hệ thống air handing system điển "
               "hình. Việc phân vùng tòa nhà do kỹ sư thiết kế và chủ sở hữu "
               "tòa nhà quyết định, dựa trên sự đánh đổi giữa chi phí và sự "
               "thoải mái. Các vùng nhiệt thường phản ánh các rào cản nhiệt "
               "bên trong của tòa nhà."))
    b.append(p("Hầu hết các điều khiển dựa trên phản hồi đơn giản của nhiệt độ "
               "không gian. Tuy nhiên, sự phức tạp phát sinh từ việc tối ưu "
               "hóa sự tương tác giữa thiết bị trung tâm—như máy làm lạnh, nồi "
               "hơi, bơm và thiết bị xử lý không khí—với số lượng lớn các vùng "
               "riêng lẻ cấu thành nên hệ thống HVAC. Điều khiển năng lượng "
               "mặt trời đôi khi được dùng để vận hành rèm cửa sổ, nhưng hầu "
               "hết các thiết kế tòa nhà ở Bắc Mỹ dựa vào sức mạnh thô để đáp "
               "ứng yêu cầu sưởi ấm và làm mát. Phong trào xây dựng xanh đang "
               "dần thay đổi cách tư duy này, khuyến khích thiết kế thụ động "
               "và điều khiển tương tác với vỏ bọc tòa nhà. Không khí ngoài "
               "trời được sử dụng khi có thể để làm mát miễn phí, nhưng nhiều "
               "tòa nhà chỉ có lượng không khí ngoài tối thiểu để cung cấp "
               "thông gió. Nhiệt độ thường được cảm biến bằng nhiệt trở "
               "(thermistor) chi phí thấp."))
    b.append(p("Điều khiển quản lý năng lượng của một tòa nhà có thể đơn giản "
               "như điều khiển theo đồng hồ thời gian hoặc phức tạp như "
               "Gridwise, hệ thống cung cấp các kết nối dựa trên thông tin Web "
               "tương tác cho phép tòa nhà trở thành một tải có thể điều "
               "khiển được trên lưới điện quốc gia. Ở các tòa nhà nhỏ và nhà "
               "ở, các điều khiển thường được đóng gói và cung cấp cùng với "
               "thiết bị sưởi ấm hoặc làm mát."))

    b.append(h4("17.2 Lịch sử phát triển đến Điều khiển Số Trực tiếp hay DDC",
                "17.2 History of the Evolution to Direct Digital Control or DDC"))
    b.append(p("Một lược sử ngắn gọn về sự phát triển của điều khiển giúp hiểu "
               "rõ sự hình thành của điều khiển số trực tiếp (direct digital "
               "control — DDC), một nền tảng của ngành. Sự phát triển của các "
               "tòa nhà tự động hóa đi theo sự tăng trưởng của ngành điều "
               "khiển khí nén trong suốt một thế kỷ, chứng kiến sự xuất hiện "
               "dần dần của truyền dẫn khí nén, sau đó là điều khiển điện và "
               "điều khiển điện tử. Giữa những năm 1960, điều khiển điện tử "
               "phát triển thành các hệ thống điều khiển ghép kênh (multiplex), "
               "rồi tiến hóa thành những hệ thống máy tính đầu tiên sử dụng "
               "máy tính đầu cuối (head-end computers). Điều này nhanh chóng "
               "nhường chỗ cho máy tính mini, rồi kết thúc bằng máy tính vi mô "
               "và cuộc cách mạng DDC. Cuối những năm 1970 và đầu những năm "
               "1980, việc sử dụng DDC bùng nổ, mở rộng đáng kể phạm vi của "
               "thị trường điều khiển tự động hóa tòa nhà truyền thống đồng "
               "thời thay thế ngành điều khiển khí nén truyền thống. Đường "
               "cong tăng trưởng của thị trường điều khiển tòa nhà tự động "
               "hóa gần như thẳng đứng. Thập kỷ giữa năm 1980 và 1990 chứng "
               "kiến sự tăng trưởng của nhiều công ty điều khiển mới có khả "
               "năng đưa nhanh ra thị trường các hệ thống điều khiển chi phí "
               "thấp, chức năng cao, dùng giao thức độc quyền. Đến giữa những "
               "năm 1990, chi phí của DDC thấp hơn nhiều so với chi phí của "
               "khí nén. Điều này nhanh chóng thúc đẩy việc thay thế các điều "
               "khiển khí nén và mở rộng cả thị trường tự động hóa truyền "
               "thống lẫn phi truyền thống."))
    b.append(p("Trong giữa những năm 1990, phong trào BACnet, “một trong những "
               "giao thức truyền thông mở đầu tiên,” bắt đầu được đà phát "
               "triển, và một số hệ thống được xây dựng quanh chuẩn đang "
               "hình thành. Cùng thời điểm, ngành bắt đầu đi theo cuộc cách "
               "mạng đang diễn ra ở các ngành khác với các sản phẩm dựa trên "
               "chip của Echelon. Các giao thức chuẩn trở thành điều mà ngành "
               "mong muốn đạt được. Chậm mà chắc, số lượng chuẩn truyền thông "
               "độc quyền giảm dần và được thay thế bằng các giao thức truyền "
               "thông chuẩn mở."))
    b.append(p("Cuộc cách mạng tiếp theo ập đến là Internet/intranet và các "
               "bản trình bày dựa trên trình duyệt cho mọi thứ. Điều này buộc "
               "mọi công ty phải nhìn kỹ những gì ngành công nghệ thông tin "
               "(IT) đang làm để chuẩn hóa các mô hình trình bày. Một số công "
               "ty đã xây dựng hệ thống mới của mình dựa trên tư duy IT và có "
               "thể nhanh chóng đi theo, thậm chí dẫn dắt, xu hướng mới này. "
               "Khi các khái niệm DDC được nhúng vào các bản trình bày dựa "
               "trên trình duyệt, sự hội tụ của chúng đã thúc đẩy sự phát "
               "triển nhanh chóng cùng với điện thoại di động không dây, giao "
               "diện trợ lý kỹ thuật số cá nhân (personal digital assistant — "
               "PDA), báo động gửi qua e-mail, v.v. Sau đó là sự phát triển "
               "nhanh chóng khám phá sâu hơn khả năng của Internet và tăng "
               "cường hiểu biết về toàn bộ sức mạnh của các công cụ mới kế "
               "thừa từ môi trường Web; cùng với đó, chức năng tự động hóa "
               "tòa nhà bùng nổ. Hình 17-1 cung cấp một mô tả trực quan về "
               "tất cả những sự kiện này."))
    b.append(fig(1, F.fig_f1701()))

    b.append(h4("17.2.1 Ví dụ về Ứng dụng của DDC",
                "17.2.1 Example of the Application of DDC"))
    b.append(p("Một ví dụ về danh sách điểm (points list) cho một DDC cơ bản "
               "của hệ thống xử lý không khí—được trình bày trong Bảng 17-1 ở "
               "trang sau, kèm theo Hình 17-2 sau đó—được in lại tại đây với "
               "sự cho phép của nguồn, BC Buildings Corp. (BCBC), Victoria, "
               "British Columbia, Canada."))
    b.append(table(T.HEAD_VI, T.ROWS_VI, T.CAPTION_VI))
    b.append(p("Sổ tay Thiết kế Hệ thống Tiện nghi Khách hàng của BCBC chủ yếu "
               "nhằm hướng dẫn và hỗ trợ các nhà thiết kế khi chỉ định các "
               "điều khiển tòa nhà bằng máy tính cho BC Buildings Corp. Sổ tay "
               "bắt đầu bằng phần giới thiệu mô tả cách sử dụng sổ tay trong "
               "quá trình mua sắm."))
    b.append(p("Khi bạn đã hiểu về mặt khái niệm cách thực hiện điều này, bạn "
               "sẽ thấy tự động hóa được áp dụng cho các thành phần khác của "
               "tòa nhà như thế nào. Các điểm cảm biến và điều khiển được cung "
               "cấp cho mỗi hệ thống không khí, cũng như cho tất cả các thiết "
               "bị chính khác trong thiết kế cơ khí của tòa nhà. Cả điểm phần "
               "cứng và điểm phần mềm đều được chỉ định."))
    b.append(p("Danh sách điểm cung cấp cho mỗi điểm phần cứng và phần mềm một "
               "số duy nhất, như trình bày trên Hình 17-2. Loại điểm được lập "
               "chỉ mục trong một đặc tả kỹ thuật cung cấp mô tả chi tiết đầy "
               "đủ cho từng thiết bị cảm biến và điều khiển đầu cuối cũng như "
               "cho tất cả các điểm phần mềm."))
    b.append(p("Đồ họa mô tả cách hệ thống này nên được thể hiện trên màn hình "
               "máy tính là một phần của đặc tả kỹ thuật và cho thấy vị trí "
               "chính xác của từng điểm cảm biến và thiết bị chấp hành được "
               "yêu cầu. Các điểm phần mềm, được mô tả chi tiết trong đặc tả, "
               "cũng được hiển thị. Vị trí thực tế trên đồ họa mà người vận "
               "hành nhấp vào để lấy thông tin xu hướng, lịch trình thời gian, "
               "truy cập chương trình điều khiển, v.v., cũng được hiển thị."))
    b.append(p("Sau đồ họa là ngôn ngữ điều khiển, thể hiện mối quan hệ chính "
               "xác giữa các điểm thực và điểm ảo trong hệ thống tự động hóa, "
               "được trình bày bằng ngôn ngữ điều khiển cơ bản If, Then, Else."))
    b.append(p("Đây là ví dụ về một hệ thống không khí. Trong một tòa nhà cực "
               "lớn, có thể có hàng trăm hệ thống không khí, thường là một hệ "
               "thống cho mỗi tầng trong các tòa nhà cao tầng, cộng với hàng "
               "ngàn vùng đầu cuối riêng lẻ—mỗi vùng có điều khiển DDC riêng. "
               "Ngoài ra, thiết bị trung tâm như máy làm lạnh và nồi hơi để "
               "cung cấp sưởi ấm hoặc làm mát đều có hệ thống điều khiển riêng. "
               "Tất cả các điểm điều khiển DDC này được nối mạng với nhau để "
               "cho phép tương tác giữa tất cả các điểm. Điều này được thực "
               "hiện trong ngôn ngữ điều khiển, và việc trình bày cho người "
               "vận hành là qua giao diện dựa trên trình duyệt."))
    b.append(fig(2, F.fig_f1702()))

    b.append(h4("17.3 Các Giao thức Mở trong Tự động hóa Tòa nhà",
                "17.3 Open Protocols used in Building Automation"))
    b.append(p("Trước đây, các giao thức độc quyền được dùng để nối mạng các "
               "điểm DDC. Tuy nhiên, ngày nay nhiều khả năng các giao thức mở "
               "như BACnet, LonWorks và/hoặc TCP/IP, oBIX , và các chuẩn "
               "Niagara sẽ được sử dụng."))
    b.append(p("BACnet là từ viết tắt của giao thức truyền thông dữ liệu cho "
               "Building Automation and Control Networks (Mạng Điều khiển và "
               "Tự động hóa Tòa nhà). American Society of Heating, "
               "Refrigerating and Air-Conditioning Engineers (ASHRAE) — Hiệp "
               "hội Kỹ sư Sưởi ấm, Làm lạnh và Điều hòa Không khí Hoa Kỳ — "
               "duy trì một trang Web về BACnet. Xem: http://www.bacnet.org/."))
    b.append(p("LonMark International là một tổ chức thành viên toàn cầu được "
               "thành lập để thúc đẩy và phát triển hoạt động tích hợp hiệu "
               "quả và có hiệu suất cao các hệ thống điều khiển mở, đa nhà "
               "cung cấp, sử dụng ANSI/EIA/CEA 709.1 và các chuẩn liên quan. "
               "Xem: http://www.lonmark.org/."))
    b.append(p("TCP/IP là từ viết tắt của Transmission Control "
               "Protocol/Internet Protocol, bộ giao thức truyền thông được "
               "dùng để kết nối các máy chủ trên Internet."))
    b.append(p("oBIX viết tắt của Open Building Information Xchange, một sáng "
               "kiến toàn ngành nhằm xác định các cơ chế dựa trên XML và Web "
               "Services để trình bày thông tin liên quan đến hệ thống tòa "
               "nhà trên các mạng TCP/IP như Internet. Xem: "
               "http://www.obix.org/."))
    b.append(p("Niagara là một cách tiếp cận khác để giải quyết thách thức "
               "tạo ra các hệ thống thực sự tương tác được và mở. Niagara lấy "
               "dữ liệu từ các hệ thống đa dạng và “biến đổi” tất cả dữ liệu "
               "đó thành các “thành phần” phần mềm đồng nhất. Đây là một khung "
               "phần mềm toàn diện được thiết kế để giải quyết các thách "
               "thức tích hợp các thiết bị thông minh đa dạng thành các hệ "
               "thống thống nhất. Sau đó, các thành phần này có thể dễ dàng "
               "được lắp ghép thành các ứng dụng—ví dụ, màn hình động, trình "
               "tự điều khiển (thậm chí trên các hệ thống và thiết bị khác "
               "nhau), báo động, lịch trình, báo cáo, v.v. Niagara làm cho "
               "việc phơi bày toàn bộ dữ liệu này cho doanh nghiệp theo cách "
               "thống nhất, thân thiện với IT trở nên khả thi. Niagara kết hợp "
               "các khả năng quản lý mạng, chuyển đổi giao thức, điều khiển "
               "phân tán và giao diện người dùng thành một giải pháp phần "
               "mềm duy nhất có thể chạy trên nhiều nền tảng phần cứng, từ "
               "rất nhỏ đến rất lớn. Nó có thể được dùng trên PC, trên máy "
               "chủ và trong các bộ điều khiển nhúng nhỏ. Xem: "
               "http://www.tridium.com/."))
    b.append(p("Nghệ thuật của ngành tòa nhà tự động hóa là kết nối và tạo ra "
               "các mối quan hệ đúng đắn giữa hàng ngàn điểm DDC này, đồng "
               "thời cung cấp khả năng truyền thông tới một trình duyệt Web "
               "với các giao thức mở. Sự phát triển nhanh chóng của ngành tòa "
               "nhà tự động hóa đã được thúc đẩy bởi việc chuẩn hóa các giao "
               "thức truyền thông."))
    b.append(p("Hình 17-3 lấy từ trang Web của Reliable Controls tại "
               "http://www.reliablecontrols.com/, và được in lại tại đây với "
               "sự cho phép. Hình đưa ra một ví dụ tốt về cách một hệ điều "
               "hành giao thức mở sử dụng giao thức BACnet lấy các điểm DDC và "
               "tạo ra một mối quan hệ cho từng điểm trong một ngôn ngữ điều "
               "khiển (Mã BASIC), rồi hiển thị chúng trên một trình duyệt "
               "Internet tiêu chuẩn."))
    b.append(fig(3, F.fig_f1703()))

    b.append(h4("17.4 Cách Chỉ định Hệ thống Tự động hóa Tòa nhà",
                "17.4 How to Specify Building Automation Systems"))
    b.append(p("CtrlSpecBuilder™ là gì?"))
    b.append(p("CtrlSpecBuilder™ là một công cụ năng suất trực tuyến miễn phí "
               "để chuẩn bị đặc tả mời thầu cho các hệ thống điều khiển HVAC. "
               "CtrlSpecBuilder có thể chuẩn bị đặc tả BACnet hoặc đặc tả cho "
               "phép các giao thức khác. Bạn có thể xem đặc tả trực tuyến và "
               "tải về dưới dạng tệp Microsoft Word."))
    b.append(p("CtrlSpecBuilder cung cấp công cụ để chuẩn bị đặc tả nhanh hơn, "
               "dễ hơn."))
    b.append(p("Một trang Web mới đã được ra mắt, cung cấp cho các kỹ sư HVAC "
               "một công cụ năng suất mới. Trước đây, các kỹ sư viết đặc tả từ "
               "đầu, cắt và dán từ các dự án trước, hoặc dựa vào các đặc tả "
               "“soạn sẵn” độc quyền của nhà cung cấp. CtrlSpecBuilder là một "
               "công cụ miễn phí, trực tuyến, chuẩn bị các đặc tả tùy biến, "
               "phi độc quyền. Công cụ tuân theo ASHRAE Guideline 13-2000, "
               "chỉ định các hệ thống DDC, và CSI MasterFormat cho mục 15900. "
               "Công cụ này cũng tạo ra danh sách điểm và trình tự điều khiển "
               "cho mọi thiết bị HVAC trong dự án, và có thể cung cấp đặc tả "
               "theo đơn vị Hoa Kỳ hoặc đơn vị mét."))
    b.append(p("CtrlSpecBuilder có thể truy cập tại "
               "http://www.ctrlspecbuilder.com/."))

    return "".join(b)


def body_en():
    b = []
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("17.1 Introduction &amp; Overview",
                "17.1 Introduction &amp; Overview"))
    b.append(p("This chapter is designed to provide insight into the industry "
               "that automates large buildings. Each large building has a "
               "custom-designed heating, ventilating, and cooling (HVAC) air "
               "conditioning system to which automated controls are applied. "
               "Access control, security, fire, life safety, lighting control, "
               "and other building systems are also automated as part of the "
               "building automation system. These systems are viewed by "
               "building management on-site and off-site with standard "
               "computer technology. In the past, this was done by proprietary "
               "communication systems using telephone modems, but now the "
               "trend is to browser-based presentation using Internet access "
               "with open communication standards."))
    b.append(p("The names given to building automation systems are varied:"))
    b.append(ul([
        "Building Automation Systems or BAS;",
        "Building Management Systems or BMS;",
        "Facility Management Systems or FMS;",
        "Energy Management Systems or EMS;",
        "Energy Management Control Systems or EMCS;",
        "Client Comfort System or CCS.",
    ]))
    b.append(p("plus others, based on building-based functions such as lighting "
               "control, fire/life safety, security, video, digital signage, "
               "etc."))
    b.append(p("Basic climate control systems (building HVAC) vary widely, "
               "depending on owner and building requirements and the "
               "mechanical engineer’s design. To provide insight into the "
               "complete process, this chapter includes an example of how the "
               "instrument design for a typical air handing system is laid "
               "out. The building zoning is determined by the design engineer "
               "and owner of the building and is based on cost versus comfort. "
               "Thermal zones usually reflect the internal thermal barriers "
               "of the building."))
    b.append(p("Most controls are based on simple feedback of space "
               "temperature. However, the complexity comes from optimizing "
               "the interaction of the central equipment—such as the chillers, "
               "boilers, pumps, and air-handling equipment—with the great "
               "number of individual zones that make up the HVAC system. Solar "
               "control is sometimes used to operate window shades, but most "
               "North American building designs depend on brute strength to "
               "overcome heating and cooling requirements. The green building "
               "movement is slowly changing this type of thinking, encouraging "
               "passive designs and interactive control of the building "
               "envelope. Outdoor air is used when possible for free cooling, "
               "but many buildings have only minimum outside air to provide "
               "for ventilation. Temperature is generally sensed with low-cost "
               "thermistors."))
    b.append(p("The energy management control for a building can be as simple "
               "as time clock control or as complex as Gridwise, which provides "
               "connections based on interactive Web information that allow "
               "the building to be a controllable load on the nation’s "
               "electrical grid. In smaller buildings and homes, the controls "
               "are often packaged and provided with the heating or cooling "
               "equipment."))

    b.append(h4("17.2 History of the Evolution to Direct Digital Control or DDC",
                "17.2 History of the Evolution to Direct Digital Control or DDC"))
    b.append(p("A brief history of control evolution provides insight to the "
               "development of direct digital control, or DDC, an industry "
               "foundation. The automated buildings evolution followed the "
               "growth of the pneumatic control industry for a century, seeing "
               "the gradual introduction of pneumatic transmission, followed "
               "by electric and electronic control. In the mid-1960s, "
               "electronic control evolved to multiplex control systems that "
               "evolved into the first computerized systems using head-end "
               "computers. This quickly gave way to minicomputers, then ended "
               "with microcomputers and the DDC revolution. In the late 1970s "
               "and early 80s, the use of DDC exploded, greatly expanding the "
               "scope of the traditional building automation control market "
               "while displacing the traditional pneumatic control industry. "
               "The automated building control market growth curve went almost "
               "vertical. The decade between mid-1980 and mid-1990 saw the "
               "growth of many new control companies able to bring low cost, "
               "high functionality, proprietary protocol control systems "
               "rapidly to the marketplace. By the mid-1990s, the cost of DDC "
               "was much lower than the cost of pneumatics. This rapidly "
               "fueled the replacement of pneumatic controls and the expansion "
               "of traditional and non-traditional automation markets."))
    b.append(p("During the mid-1990s, the BACnet movement, “one of the first "
               "open communication protocols,” began to gain momentum, and a "
               "few systems were built around the evolving standard. About the "
               "same time, the industry started to follow the revolution that "
               "was occurring in other industries with products based on the "
               "Echelon chip. Standard protocols became something the industry "
               "wanted to achieve. Slowly, but surely, the number of "
               "proprietary communication standards were reduced and replaced "
               "by open-standard communication protocols."))
    b.append(p("The next revolution to hit was the Internet/intranet and "
               "browser-based presentations of everything. This forced all "
               "companies to look hard at what the information technology (IT) "
               "industry was doing to standardize presentation models. Some "
               "companies had built their new systems around IT thinking and "
               "were able to rapidly follow, and even lead, this new trend. "
               "Once DDC concepts were embedded in browser-based presentations, "
               "their convergence fueled rapid evolution with wireless cell "
               "phones, personal digital assistant (PDA) interfaces, e-mailed "
               "alarms, etc. With this followed the rapid evolution that "
               "further explored Internet capabilities and increased the "
               "understanding of the complete power of the newly inherited "
               "tools from the Web environment; with this, building automation "
               "functionality exploded. Figure 17-1 provides a visual "
               "portrayal of all these events."))
    b.append(fig(1, F.fig_f1701()))

    b.append(h4("17.2.1 Example of the Application of DDC",
                "17.2.1 Example of the Application of DDC"))
    b.append(p("An example of the points list for a basic DDC for an air "
               "handling system—shown in Table 17-1 on the following page, with "
               "accompanying Figure 17-2 following—is reprinted here with "
               "permission from its source, BC Buildings Corp. (BCBC), "
               "Victoria, British Columbia, Canada."))
    b.append(table(T.HEAD_EN, T.ROWS_EN, T.CAPTION_EN))
    b.append(p("The BCBC Client Comfort System Design Manual is primarily "
               "intended to instruct and assist designers who are specifying "
               "computerized building controls for BC Buildings Corp. It "
               "starts with an introduction that describes how to use the "
               "manual for the procurement process."))
    b.append(p("Once you conceptually understand how this is done, you will "
               "see how automation is applied to other building components. "
               "Sensing and control points are provided for each air system, "
               "plus all other major pieces of equipment provided in the "
               "mechanical building design. Both hardware and software points "
               "are specified."))
    b.append(p("The points list provides each hardware and software point with "
               "a unique number, shown on Figure 17-2. The point type is "
               "indexed in a specification which provides a complete detailed "
               "specification for each end sensing and control device as well "
               "as all software points."))
    b.append(p("The graphic of how this system should be represented on the "
               "computer screen is part of the specification and shows the "
               "exact location of each of the required sensing points and the "
               "actuated devices. Software points, which are detailed in the "
               "specification, are also shown. The actual location on the "
               "graphic where the operator would click to get trend "
               "information, time schedules, access to control programs, etc., "
               "is also shown."))
    b.append(p("The graphic is followed by the control language, which shows "
               "the exact relationship between the real and virtual points in "
               "the automation system presented in a basic If, Then, Else, "
               "control language."))
    b.append(p("This is an example of one air system. In an extremely large "
               "building, there could be hundreds of air systems, typically "
               "one per floor in high-rises, plus thousands of individual "
               "terminal zones—each with their own DDC control. In addition, "
               "central equipment such as chillers and boilers to provide "
               "heating or cooling all have their own control systems. These "
               "DDC control points are all networked together to allow "
               "interaction of all points. This is done in the control "
               "language and the presentation to the operator is via a "
               "browser-based interface."))
    b.append(fig(2, F.fig_f1702()))

    b.append(h4("17.3 Open Protocols used in Building Automation",
                "17.3 Open Protocols used in Building Automation"))
    b.append(p("In the past, proprietary protocols were used to network DDC "
               "points. However, today it is more likely open protocols such "
               "as BACnet, LonWorks, and/or TCP/IP, oBIX , and Niagara "
               "standards would be used."))
    b.append(p("BACnet is an acronym for a data communication protocol for "
               "Building Automation and Control Networks. The American "
               "Society of Heating, Refrigerating and Air-Conditioning "
               "Engineers (ASHRAE) maintains a BACnet website. See: "
               "http://www.bacnet.org/."))
    b.append(p("LonMark International is a global membership organization "
               "created to promote and advance the business of efficient and "
               "effective integration of open, multi-vendor control systems "
               "utilizing ANSI/EIA/CEA 709.1 and related standards. See: "
               "http://www.lonmark.org/."))
    b.append(p("TCP/IP is the acronym for Transmission Control "
               "Protocol/Internet Protocol, the suite of communications "
               "protocols used to connect hosts on the Internet."))
    b.append(p("oBIX stands for Open Building Information Xchange, an industry "
               "wide initiative to define XML- and Web Services-based "
               "mechanisms to present building systems-related information on "
               "TCP/IP networks such as the Internet. See: "
               "http://www.obix.org/."))
    b.append(p("Niagara is a different way to address the challenge of "
               "creating true interoperable and open systems. Niagara takes "
               "data from diverse systems and “morphs” all of the data into "
               "uniform software “components.” It's a comprehensive software "
               "framework designed to address the challenges of integrating "
               "diverse smart devices into unified systems. These components "
               "can then easily be assembled into applications—for example, "
               "dynamic displays, control sequences (even across different "
               "systems and devices), alarms, schedules, reports, etc. Niagara "
               "makes it possible to expose all this data to the enterprise in "
               "a unified IT-friendly way. Niagara combines the capabilities "
               "of network management, protocol conversion, distributed "
               "control, and the user interface into a single software "
               "solution that can operate on a wide range of hardware "
               "platforms from very small to the very large. It can be used on "
               "PCs, on servers and in small, embedded controllers. See: "
               "http://www.tridium.com/."))
    b.append(p("The art of the automated buildings industry is connecting and "
               "creating the correct relationships of these thousands of DDC "
               "points, while providing communication to a Web browser with "
               "open protocols. Rapid evolution in the automated buildings "
               "industry has been fuelled with the standardization of "
               "communication protocols."))
    b.append(p("Figure 17-3 is from the Reliable Controls Web site at "
               "http://www.reliablecontrols.com/, and is reprinted here with "
               "permission. It provides a good example of how an open protocol "
               "operating system using BACnet protocol takes the DDC points "
               "and creates a relationship for each point in a control "
               "language (BASIC Code) and displays them on a standard internet "
               "browser."))
    b.append(fig(3, F.fig_f1703()))

    b.append(h4("17.4 How to Specify Building Automation Systems",
                "17.4 How to Specify Building Automation Systems"))
    b.append(p("What is CtrlSpecBuilder?"))
    b.append(p("CtrlSpecBuilder™ is a free online productivity tool for "
               "preparing bid specifications for HVAC control systems. "
               "CtrlSpecBuilder can prepare BACnet specifications or specs "
               "that allow other protocols. You can view the spec online and "
               "download it as a Microsoft Word file."))
    b.append(p("CtrlSpecBuilder provides tool for preparing quicker, easier "
               "specifications"))
    b.append(p("A new Website has been launched providing HVAC engineers with "
               "a new productivity tool. Previously, engineers wrote "
               "specifications from scratch, cut and pasted from previous "
               "projects, or relied on proprietary vendor “canned” "
               "specifications. CtrlSpecBuilder is a free, online tool that "
               "prepares non-proprietary, custom specifications. It follows "
               "ASHRAE Guideline 13-2000, specifying DDC systems, and CSI "
               "MasterFormat for section 15900. This tool also generates point "
               "lists and sequences of control for all HVAC equipment in the "
               "project, and can provide specifications in U.S. or metric "
               "units."))
    b.append(p("CtrlSpecBuilder can be accessed at "
               "http://www.ctrlspecbuilder.com/."))

    return "".join(b)
