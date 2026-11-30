# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 14A (PDF pp. 106-113).

Printed entries: "Oil movement management", "Oil movements and blending",
"Oils movements", and three "Olefins" entries (Aspen, Emerson, Honeywell).
The printed diagrams are simplified vector redrawings, not facsimiles.
"""
from hp_common import fig, p, table

import hpfig14 as F


def body_vi():
    b = []

    # ------------------------------------- Oil movement management (p. 106)
    b.append(p("<b>Quản lý vận chuyển dầu</b>"))
    b.append(p("<b>Ứng dụng.</b> Order Movement Management (OMM) và Movement Automation System (MAS) được thiết kế để giám sát các kho bồn và bến terminal tại một hoặc nhiều cơ sở. Chúng cung cấp khả năng tạo và quản lý lệnh, sau đó giám sát và điều khiển các chuyển động sản phẩm thực tế."))
    b.append(p("Khác với các hệ thống kế toán dầu, OMM theo dõi các chuyển động thực tế. OMM cho phép người dùng ghi dữ liệu chuyển động vào một cơ sở dữ liệu quan hệ chuẩn, cung cấp báo cáo chuyển động tự động hoặc thủ công, cho phép người vận hành dừng hoặc khởi động chuyển động, và tiếp nhận lệnh cùng chuyển động từ bộ phận lập lịch. Hệ thống tạo kho dữ liệu cho tồn kho sản phẩm."))
    b.append(p("MAS được thiết kế để tự động hóa vận hành việc chuyển giao sản phẩm bằng cách cung cấp quản lý tài nguyên thiết bị, lựa chọn đường dẫn tự động, tự động hóa chuyển động và giám sát chuyển giao. MAS tích hợp với OMM."))
    b.append(p("<b>Mô tả.</b> Hệ thống OMM gồm Cơ sở dữ liệu lệnh Trung tâm, Khu vực điều khiển chuyển động và các client OMM. Những người lập kế hoạch và vận hành tạo và thực thi lệnh cùng chuyển động bằng ứng dụng client. Chức năng ứng dụng của OMM gồm: • Tiếp nhận lệnh và chuyển động từ các gói lập kế hoạch bên ngoài • Tạo lệnh và chuyển động thủ công • Nhập, kiểm tra và thu thập dữ liệu lịch sử vận chuyển dầu của người vận hành • Chuẩn bị và phối hợp chuyển động • Giám sát và đăng ký lệnh • Giám sát và đăng ký chuyển động • Báo cáo tự động và thủ công cho các hệ thống khác của nhà máy lọc dầu • Cảnh báo và thông báo cho người vận hành về các hoạt động chuyển động."))
    b.append(p("Sau khi được tạo, OMM quản lý các lệnh/chuyển động và ghi lại dữ liệu bắt đầu-kết thúc đồng thời báo hiệu trạng thái của các lệnh/chuyển động này. Dữ liệu lệnh và chuyển động đã đăng ký được dùng để tạo báo cáo và được cung cấp cho các hệ thống thông tin của nhà máy lọc dầu phục vụ kế toán sản xuất (yield accounting) và các mục đích khác."))
    b.append(p("MAS dùng một công cụ hệ thống chuyên gia để cấu hình cấu trúc liên kết ngoại vi của nhà máy và logic điều khiển. Phương pháp hướng đối tượng đồ họa được dùng để cấu hình hậu cần kho bồn cho lựa chọn đường dẫn tự động, các mô hình chuyển động, cấu hình chuyển trạng thái và tính toán chuyển động."))
    b.append(p("Về mặt vận hành, MAS thực hiện thi hành chuyển động, cung cấp quản lý thiết bị phong phú, kiểm tra cân bằng vật liệu chuyển giao và nhiễm bẩn. Hệ thống cũng cung cấp chuyển đổi tự động nguồn/đích và phục hồi tự động khi thiết bị hỏng."))
    b.append(fig(1, F.fig_f141()))

    # -------------------------------------------- continued (PDF p. 107)
    b.append(p("<b>Quản lý vận chuyển dầu, tiếp theo</b>"))
    b.append(p("Công nghệ đối tượng cho phép đưa hệ thống vào vận hành nhanh chóng và cung cấp mức độ linh hoạt phần mềm cao, giúp hệ thống tự động hóa chuyển động luôn bắt kịp cấu hình thiết bị thực địa hiện tại. Nó thay thế các kỹ thuật lỗi thời lưu trữ thư viện đường dẫn, lập trình trình tự truyền thống và mã hóa báo cáo."))
    b.append(p("<b>Kinh tế.</b> Lợi ích kinh tế của hạ tầng OMM / MAS gồm: ngăn ngừa nhiễm bẩn sản phẩm, sử dụng tối ưu tài sản vật chất, giảm phí lưu bến và tràn đổ, hạch toán tồn kho chính xác, xác định các khu vực cần tự động hóa, tính nhất quán trong vận hành và chi phí bảo trì CNTT thấp hơn."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Có hơn 35 bản sao được cấp phép của OMM/MAS đang hoạt động trên toàn thế giới."))
    b.append(p("<b>Đơn vị cấp phép.</b> Invensys Performance Solutions."))

    # ------------------------------- Oil movements and blending (p. 108)
    b.append(p("<b>Vận chuyển và pha trộn dầu</b>"))
    b.append(p("<b>Ứng dụng.</b> Vận chuyển dầu gồm nhiều loại thao tác chuyển giao như bốc dỡ tàu chở dầu, cấp liệu và chảy ra từ thiết bị quy trình, chuyển bồn sang bồn, đẩy qua đường ống, v.v. Pha trộn là một tập con của vận chuyển dầu, trong đó nhiều dòng được trộn với nhau để tạo ra sản phẩm có tính chất vật lý và hóa học quy định."))
    b.append(p("<b>Chiến lược.</b> Nhiều yêu cầu vận chuyển và pha trộn dầu trong nhà máy lọc dầu, đến mức toàn bộ chuyển giao dầu tự động, có thể được đáp ứng bằng cách triển khai các gói phần mềm sau, vừa mô-đun vừa tích hợp: • Exatim—Giám sát tồn kho bồn và cơ sở dữ liệu bồn • Exablend—Pha trộn inline theo mẻ với sắp xếp đường dẫn tự động • Exabpc—Điều khiển và tối ưu hóa đa biến tính chất của hỗn hợp • Exatrans—Giám sát tác vụ chuyển giao cho các tác vụ ngoài pha trộn • Exaomc—Điều khiển tác vụ giám sát cho việc định nghĩa tác vụ và giao tiếp với hệ thống lập lịch của nhà máy lọc dầu • Exapath—Tạo thư viện đường dẫn chuyển giao dầu."))
    b.append(p("Các gói EXA-OMS gồm giao diện người dùng nhất quán, một cửa sổ cho mọi thao tác vận chuyển và pha trộn dầu."))
    b.append(p("<b>Kinh tế.</b> Lợi ích từ vận chuyển và pha trộn dầu được tính là $1 million/yr cho pha trộn MOGAS và cao tới $2 million/yr cho vận chuyển tự động nhờ giảm phí lưu bến tàu chở dầu."))
    b.append(p("Sau đây là các nguồn lợi ích điển hình: • Sử dụng thiết bị hiệu quả hơn (hoàn thành tác vụ nhanh hơn) • Giảm hao phí chất lượng sản phẩm của máy pha trộn và chi phí pha trộn • Giảm tổn thất dầu và giảm pha trộn lại • Giảm nhiễm bẩn chéo giữa các sản phẩm, dầu cặn và chạy lại • Giảm phí lưu bến và loại bỏ lỗi bốc dỡ • Lưu trữ hồ sơ tự động và tích hợp dữ liệu toàn nhà máy."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Các gói OMS này được lắp đặt tại 33 nhà máy lọc dầu trên toàn thế giới. Các gói Exa dựa trên công nghệ và kinh nghiệm từ 40 dự án vận chuyển và pha trộn dầu trên các nền tảng phần cứng cũ hơn."))
    b.append(p("<b>Đơn vị cấp phép.</b> Yokogawa Corporation of America, Systems Division."))
    b.append(fig(2, F.fig_f142()))

    # -------------------------------------------- Oils movements (p. 109)
    b.append(p("<b>Oils movements</b>"))
    b.append(p("<b>Ứng dụng.</b> Tự động hóa các thao tác vận chuyển dầu và lưu trữ trong nhà máy lọc dầu, từ tiếp nhận dầu thô đến xuất hàng sản phẩm, gồm giám sát, cảnh báo, điều khiển, lưu trữ và báo cáo dữ liệu tồn kho và vận chuyển."))
    b.append(p("<b>Chiến lược.</b> Movement Automation là một bộ module tích hợp bao gồm mọi khía cạnh của thao tác chuyển giao vật liệu:"))
    b.append(p("Production Tracker là nhật ký điện tử nâng cao của người vận hành, dùng để đơn giản hóa việc ghi chép mọi loại chuyển động vật liệu và vị trí tồn kho, đồng thời cung cấp chức năng quản lý tồn kho cho kho bồn của nhà máy lọc dầu. Ứng dụng này thường lấy mức và nhiệt độ từ bất kỳ hệ thống đo bồn thương mại nào và, dùng bảng đo bồn (tank strapping tables), tính thể tích ròng, khối lượng, lưu lượng, sức chứa sẵn có và thể tích có thể bơm."))
    b.append(p("Production Tracker giám sát điều kiện bắt đầu, dừng và chuyển đổi chuyển động, so sánh trạng thái bồn dự kiến với thực tế, tính lưu lượng và thể tích chuyển động, ước tính thời gian hoàn thành và thu thập lịch sử chuyển động. Chức năng cảnh báo chuyển động phong phú giúp người vận hành biết các tình huống bất thường trong kho bồn."))
    b.append(p("Production Tracker hỗ trợ diễn đạt và thực thi giải pháp lập lịch sản xuất được tải xuống cho vận hành, và giao tiếp với các ứng dụng lập lịch sản xuất của Honeywell."))
    b.append(p("Task Control Module (TCM) cung cấp khả năng trình tự hóa tự động cho các chuyển động và điều khiển thực thi tác vụ bằng cách thao tác các phần tử hiện trường. TCM dùng Path Finder Module (PFM) để chọn thiết bị và đường dẫn dòng chảy. Khi một chuyển động được kích hoạt, hệ thống vận hành các van và bơm cần thiết theo một chuỗi các pha thường gồm cô lập, sắp xếp đường dẫn (lineup), và bắt đầu và dừng dòng chảy. TCM tận dụng thiết bị hiện trường được điều khiển từ xa và tương tác với người vận hành để đảm bảo vận hành an toàn và nhất quán cho các phần tử điều khiển thủ công."))
    b.append(p("Path Finder Module (PFM) xác định đường dẫn tốt nhất sẵn có để dẫn vật liệu từ bồn nguồn hoặc dòng quy trình đến bồn đích hoặc dòng quy trình. Sơ đồ quy trình được dùng để chọn bằng đồ họa nguồn, đích và thiết bị được đưa vào hoặc loại trừ. PFM tự động xác định kiểu sử dụng trình tự cho mỗi bơm và van đã chọn. PFM cũng đưa ra cảnh báo cho các thao tác thủ công và phân tích nổi (flotation analysis) nhằm giảm nguy cơ nhiễm bẩn và hư hỏng thiết bị."))
    b.append(p("<b>Kinh tế.</b> Các module Movement Automation giúp giảm bồn chứa và tồn kho, nâng cao hiệu quả người vận hành, giảm thiểu sự cố và tăng an toàn. Lập lịch và báo cáo ngoại vi được cải thiện, cung cấp thông tin kịp thời và chính xác hơn."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Các giải pháp Movement Automation của Honeywell được lắp đặt tại hơn 100 địa điểm trên toàn thế giới."))
    b.append(p("<b>Đơn vị cấp phép.</b> Honeywell Industry Solutions."))
    b.append(fig(3, F.fig_f143()))

    # ------------------------------------- Olefins / Aspen (p. 110)
    b.append(p("<b>Olefin</b>"))
    b.append(p("<b>Ứng dụng.</b> Tối ưu hóa olefin có thể thực hiện qua giải pháp do Aspen Technology, Inc. cung cấp. Trên cơ sở hàng tháng và hàng tuần, lựa chọn nguyên liệu và lập kế hoạch sản xuất được thực hiện bằng Aspen PIMS. Phạm vi thường gồm toàn bộ khu công trình để đảm bảo đáp ứng mọi yêu cầu và ràng buộc phía hạ lưu. Các biến quyết định điển hình gồm xếp hạng và tốc độ nguyên liệu, mức độ cracking ưu tiên và lượng sản xuất hàng ngày. Tối ưu hóa đơn vị được thực hiện hàng giờ bằng các mô hình Aspen Plus Optimizer dựa trên các nguyên lý kỹ thuật hóa học cơ bản."))
    b.append(p("Giá tích hợp từ Aspen PIMS đảm bảo bộ tối ưu hóa đơn vị và khu công trình có cùng mục tiêu. Các biến quyết định điển hình gồm thông số lò (nguyên liệu, tỷ lệ hơi/hydrocarbon và mức độ cracking), áp suất hút máy nén và áp suất tháp chưng cất cùng quy cách sản phẩm."))
    b.append(p("Các biến ràng buộc thường được thiết kế để gồm thời gian chạy của lò, giới hạn hiệu năng quy trình và thiết bị, tiêu chí an toàn nhà máy và giới hạn môi trường đối với khí thải. Chi phí sản xuất ethylene được tối thiểu hóa cho kinh tế bị giới hạn bởi nhu cầu, còn sản xuất của nhà máy được tối đa hóa cho kinh tế bị giới hạn bởi sản lượng, theo thời gian thực."))
    b.append(p("Trên cơ sở từng phút, các biến quyết định tối ưu hóa được thực hiện thông qua bộ điều khiển đa biến DMCplus, thường áp dụng cho lò cracking, thiết bị phân đoạn chính và các tháp làm nguội, máy nén khí nạp (charge gas compressor), và các khu vực thu hồi ethylene và propylene."))
    b.append(p("DMCplus Composite Controller liên kết nhiều bộ điều khiển để được phối hợp bởi một bộ tối ưu hóa duy nhất. Công nghệ điều khiển con (subcontroller) cho phép giao diện người vận hành đơn giản hơn cho các bài toán điều khiển olefin quy mô lớn. Composite Controller tối đa hóa thông lượng nguyên liệu, tuân theo các ràng buộc hạ lưu."))
    b.append(p("Mô hình hóa lò là chìa khóa thành công của các giải pháp này. Mô hình năng suất lò chặt chẽ SPYRO của Technip được tích hợp chặt chẽ với toàn bộ giải pháp, cung cấp ước tính dòng đầu ra lò từng phút cho các bộ điều khiển lò cracking DMCplus. Điều này cho phép kiểm soát hiệu quả mức độ cracking ngay cả khi không có dữ liệu phân tích dòng đầu ra lò. Ngoài ra, các mô hình lò chặt chẽ FIREBOX, TES và CONVEC của Technip cho buồng đốt, thiết bị trao đổi nhiệt đường chuyển và đoạn đối lưu lần lượt cũng được tích hợp với mô hình olefin Aspen Plus Optimizer. Các mô hình này thuộc hạng tốt nhất và cho kết quả xuất sắc."))
    b.append(p("Cuối cùng, giám sát hiệu năng là thiết yếu để đảm bảo kế hoạch và vận hành thực tế thực sự đồng bộ. Tính toán sản xuất thực tế, tính toán hiệu suất toàn đơn vị, xác định độ chính xác của mô hình lập kế hoạch và báo cáo kế hoạch so với thực tế hàng ngày đều được thực hiện trong giải pháp này."))
    b.append(p("<b>Kinh tế.</b> Giải pháp hoàn chỉnh có thể tạo lợi ích từ $7 đến $30/ton ethylene sản xuất."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Thành phần lựa chọn nguyên liệu và lập kế hoạch sản xuất đã được triển khai tại hơn 40 địa điểm; tối ưu hóa vòng kín và điều khiển đa biến đã được triển khai tại hơn 35 nhà máy. Công nghệ Composite Control đã được triển khai tại hơn 30 nhà máy."))
    b.append(p("<b>Đơn vị cấp phép.</b> Aspen Technology, Inc."))

    # ---------------------------------- Olefins / Emerson (p. 111)
    b.append(p("<b>Olefin</b>"))
    b.append(p("<b>Ứng dụng.</b> Nhà máy olefin là một trong những ứng dụng quan trọng nhất của Advanced Process Control (APC) và Real-Time Optimizer của Emerson — các công nghệ then chốt giúp PlantWeb cải thiện hiệu năng nhà máy. Chúng sở hữu mọi đặc điểm khiến các công nghệ này phát huy lợi ích."))
    b.append(p("Theo góc nhìn APC, nhà máy olefin: • Có tương tác mạnh, đặc biệt là đoạn chưng cất phía cuối • Có độ trễ và động lực học quy trình phức tạp • Thường đạt lợi nhuận tối đa tại các ràng buộc."))
    b.append(p("Xét về Real-Time Optimizer, các điểm sau áp dụng: • Quy trình phức tạp, người vận hành không thể suy ra điểm tối ưu nếu không có công cụ mô hình hóa • Quy trình chịu thay đổi liên tục • Có nhiều bậc tự do."))
    b.append(p("Vì vậy, toàn bộ hệ thống phải đáp ứng hai yêu cầu cơ bản: 1) thường xuyên và nhanh chóng xác định các điểm đặt và ràng buộc tối ưu; 2) điều khiển các ràng buộc đó."))
    b.append(p("<b>Chiến lược/công nghệ.</b> Real-Time Optimizer đã được chứng minh và các sản phẩm điều khiển đa biến của Emerson cung cấp mọi chức năng cần thiết cho bất kỳ ứng dụng olefin cụ thể nào: • Môi trường mô hình hóa cho mô hình hóa thiết bị quy trình chặt chẽ • Bộ tối ưu lập trình phi tuyến hỗn số nguyên tiên tiến cho tối ưu hóa điểm đặt và lựa chọn nguyên liệu lò • Hiệu chỉnh mô hình thống kê và xác thực dữ liệu tinh vi • Điều khiển quy trình tiên tiến dưới dạng công cụ APC nhúng • Bộ thực thi thời gian thực, một tầng độc lập với nền tảng xử lý mọi dữ liệu và quản lý tác vụ."))
    b.append(p("<b>Lợi ích.</b> Lợi ích từ $2.5 million to $6 million per year đã đạt được nhờ: • Tăng thông lượng • Lựa chọn và sử dụng nguyên liệu tốt hơn • Tăng năng suất các olefin mong muốn • Giảm tiêu thụ năng lượng trên mỗi tấn olefin sản xuất • Vận hành sát ràng buộc hơn • Dự báo được cải thiện."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Được lắp đặt tại 16 địa điểm olefin trên toàn thế giới."))
    b.append(p("<b>Đơn vị cấp phép.</b> Emerson Process Management."))
    b.append(fig(4, F.fig_f144()))

    # --------------------------------- Olefins / Honeywell (p. 112-113)
    b.append(p("<b>Olefin</b>"))
    b.append(p("<b>Ứng dụng.</b> Nhà máy olefin nhìn chung rất phù hợp với điều khiển quy trình tiên tiến và các ứng dụng tối ưu hóa thời gian thực. Những nhà máy này là ứng viên lý tưởng để hưởng lợi từ: giảm năng lượng, tăng công suất, tối ưu hóa năng suất và lựa chọn nguyên liệu, và cung cấp thông tin có giá trị cho người vận hành và kỹ sư để vận hành nhà máy ở điều kiện tối ưu. Điều khiển tiên tiến dựa trên mô hình áp đặt các điểm đặt tối ưu trong khi vẫn tuân theo các ràng buộc vận hành thay đổi."))
    b.append(p("<b>Chiến lược điều khiển.</b> Lò, khu vực làm nguội, tháp chưng cất và bộ chuyển hóa acetylene cùng MAPD được điều khiển bằng các Profit Controller đa biến của Honeywell."))
    b.append(p("<b>Điều khiển lò.</b> Mỗi bộ điều khiển chịu trách nhiệm đạt các mục tiêu tối ưu hóa cho lò đồng thời ngăn ngừa vi phạm ràng buộc. Bộ tối ưu hóa tính toán mức độ cracking, tốc độ nguyên liệu và tỷ lệ hơi/hydrocarbon mục tiêu cho từng lò, sau đó được thực hiện bởi Profit Controller riêng của từng lò."))
    b.append(p("<b>Khu vực tách.</b> Khi có thể, điều khiển tháp được triển khai dưới dạng các bộ điều khiển độc lập. Tuy nhiên, trong nhiều ứng dụng, điều khiển các tháp phân đoạn lạnh (ví dụ demethanizer, deethanizer và ethylene fractionator) được ghép với điều khiển làm lạnh do liên kết năng lượng giữa các tháp này."))
    b.append(p("<b>Bộ chuyển hóa.</b> Các bộ chuyển hóa acetylene và MAPD được điều khiển bằng Profit Controller. Acetylene hoặc MAPD đầu ra được điều khiển bằng cách điều chỉnh tỷ lệ hydro/diolefin. Profit Controller đặt nhiệt độ giường đầu vào và độ chuyển hóa đầu ra của giường thứ nhất đồng thời giữ các bộ chuyển hóa trong ràng buộc."))
    b.append(p("<b>Tối ưu hóa.</b> Bộ tối ưu hóa nhà máy của Honeywell dùng mô hình năng suất lò, cân bằng vật liệu và năng lượng cùng mô hình ràng buộc để tính các mục tiêu tối ưu. Hệ thống phân cấp tối ưu hóa có bốn tầng. Tầng thứ nhất chứa Profit Controller, giữ quy trình tại các điểm đặt quy định với mức năng lượng đầu vào tối thiểu. Mỗi bộ điều khiển có một mô hình quy trình động. Thường thì một thiết bị quy trình là cơ sở cho bộ điều khiển."))
    b.append(p("Tầng tiếp theo trong hệ thống phân cấp là Profit Optimizer, dùng mô hình bộ điều khiển để phối hợp vận hành lò với các ràng buộc trong khu vực tách của nhà máy. Thông tin ràng buộc của nhà máy, cùng với giá nguyên liệu và sản phẩm, là đầu vào của hàm tối ưu bậc hai phân tán. Profit Optimizer đặt lại tốc độ cấp liệu lò, mức độ cracking, áp suất hút máy nén khí nạp và thành phần mục tiêu mềm cho một số tháp phía lạnh."))
    b.append(p("Tầng thứ ba dùng Profit Bridge để giao tiếp với các mô hình động học lò chặt chẽ dùng cập nhật hệ số năng suất lò trong Profit Controller và Profit Optimizer. Các hệ số phi tuyến này tính đúng sự thay đổi thành phần nguyên liệu và lớp cốc."))
    b.append(p("Tầng cao nhất có thể là tối ưu hóa ProfitMax, một mô hình toán học chặt chẽ dựa trên nguyên lý cơ bản cho toàn nhà máy, mô phỏng thực tế các mối quan hệ phức tạp giữa điều kiện vận hành, lợi nhuận và ràng buộc của nhà máy. ProfitMax là mô hình quy trình tự hiệu chỉnh, ổn định trạng thái. Giải pháp xác định điều kiện vận hành ổn định tối ưu được chuyển xuống cho Profit Optimizer. Bảng dưới đây tóm tắt điểm tương đồng và khác biệt giữa Profit Controller, Profit Optimizer, Profit Bridge và ProfitMax."))
    b.append(table(
        ["Tên", "Loại mô hình", "Phạm vi", "Khoảng thời gian chạy", "Chức năng"],
        [
            ["Profit Controller", "Tuyến tính động", "Một đơn vị", "1–2 min", "Điều khiển và tối ưu hóa cục bộ"],
            ["Profit Optimizer", "Tuyến tính động", "Đa đơn vị", "1–2 min", "Điều khiển và tối ưu hóa đa đơn vị"],
            ["Profit Bridge", "Phi tuyến động", "Một hoặc nhiều đơn vị", "2–5 min", "Cập nhật hệ số tăng phi tuyến cho điều khiển và tối ưu hóa phi tuyến"],
            ["ProfitMax", "Ổn định trạng thái, phi tuyến", "Một hoặc nhiều đơn vị", "1–2 hour", "Tối ưu hóa toàn cục ở trạng thái ổn định"],
        ],
        caption="Bảng 14.1 · Hệ thống phân cấp tối ưu hóa của Honeywell"))

    # -------------------------------------------- continued (PDF p. 113)
    b.append(p("<b>Olefin, tiếp theo</b>"))
    b.append(p("<b>Kinh tế.</b> Cải thiện điển hình từ điều khiển tiên tiến và tối ưu hóa trong nhà máy ethylene là: tăng sản lượng ethylene 3–8%, giảm 8–12% năng lượng sử dụng, tăng 20–30% thời gian chạy lò. Thời gian hoàn vốn điển hình nằm trong khoảng 10 to 20 months."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được triển khai tại 27 nhà máy olefin trên khắp thế giới. 15 Profit Optimizer đã được lắp đặt và 6 cái khác đang trong quá trình triển khai."))
    b.append(p("<b>Đơn vị cấp phép.</b> Honeywell Industry Solutions."))

    return "".join(b)


def body_en():
    b = []

    # ------------------------------------- Oil movement management (p. 106)
    b.append(p("<b>Oil movement management</b>"))
    b.append(p("<b>Application.</b> Order Movement Management (OMM) and Movement Automation System (MAS) are designed for supervising tank farms and terminals at single or multiple facilities. They provide the capability to generate and manage orders, and then monitor and control actual product movements."))
    b.append(p("Unlike oil accounting systems, OMM tracks actual movements. OMM provides users the ability to record movement data in a standard relational database, provide automatic or manual reporting of movements, enable operators to stop or start movements, and accept orders and movements from schedulers. It creates the data warehouse for product inventory."))
    b.append(p("MAS is designed to automate operation of product transfers by providing equipment resource management, automated path selection, movement automation and transfer monitoring. MAS integrates with OMM."))
    b.append(p("<b>Description.</b> The OMM system consists of a Central Order Database, Movement Control Area and OMM clients. Planners and operators create and execute orders and movements using the client application. OMM application functionality includes: • Accepting orders and movements from external planning packages • Creating manual orders and movements • Operator entry, checking and collecting historical oil movement data • Movement preparation and coordination • Order monitoring and registration • Movement monitoring and registration • Automated and manual reporting to other refinery systems • Operator warnings and messages regarding movement activities."))
    b.append(p("Once created, OMM manages the orders/movements and registers start-stop data and signals the status of these orders/movements. Registered order and movement data are used to generate reports, and is made available to refinery information systems for use by yield accounting and others."))
    b.append(p("MAS uses an expert system engine to configure the plant offsites topology and control logic. The graphical object-oriented approach is used to configure tank farm logistics for automatic path selection, movement models, state transition configuration and movement calculations."))
    b.append(p("Operationally, MAS executes movement execution, provides extensive equipment management, checks transfer material balance and contamination. It also provides automatic source/destination switching and automatic recovery upon equipment failure."))
    b.append(fig(1, F.fig_f141()))

    # -------------------------------------------- continued (PDF p. 107)
    b.append(p("<b>Oil movement management, continued</b>"))
    b.append(p("Object technology allows the system to be brought online quickly and provides a high degree of software flexibility that enables the movement automation system to remain current with the actual field equipment configuration. It replaces outdated techniques of path library storage, traditional sequence programming and report coding."))
    b.append(p("<b>Economics.</b> Economic benefits for an OMM / MAS infrastructure include: preventing product contamination, optimal use of physical assets, reductions in demurrage and spillage, accurate accounting of inventories, identifying areas requiring automation, consistency in operations and lower IT maintenance costs."))
    b.append(p("<b>Commercial installations.</b> There are over 35 licensed copies of OMM/MAS in service around the world."))
    b.append(p("<b>Licensor.</b> Invensys Performance Solutions."))

    # ------------------------------- Oil movements and blending (p. 108)
    b.append(p("<b>Oil movements and blending</b>"))
    b.append(p("<b>Application.</b> Oil movements include a wide variety of transfer operations such as tanker loading/unloading, process unit feed and rundown, tank-to-tank transfers, pipeline sending, etc. Blending is a subset of oil movements wherein multiple streams are mixed to produce a product with specified physical and chemical properties."))
    b.append(p("<b>Strategy.</b> A wide spectrum of refinery oil movement and blending requirements, up to and including fully automatic oil transfers, can be accomplished by implementing the following modular yet integrated packages: • Exatim—Tank inventory monitoring and tank database • Exablend—Batch inline blending with automated lineup • Exabpc—Multivariable blend property control and optimization • Exatrans—Transfer job monitoring for jobs other than blending • Exaomc—Supervisory job control for job definition and interface to refinery scheduling system • Exapath—Oil transfer path library generation."))
    b.append(p("The EXA-OMS packages include a consistent, single-window operator interface for all oil movements and blending operations."))
    b.append(p("<b>Economics.</b> Oil movement and blending benefits have been calculated at $1 million/yr for MOGAS blending and as high as $2 million/yr for automated movements resulting in reduced tanker demurrage."))
    b.append(p("The following are typical benefits sources: • More efficient equipment utilization (faster job turnaround) • Decreased blender product quality giveaway and blending costs • Reduced oil losses and reduction in reblending • Reduced cross-product contamination, slop and rerun • Reduced demurrage and elimination of loading errors • Automated record keeping and plantwide data integration."))
    b.append(p("<b>Commercial installations.</b> These OMS packages are installed in 33 refineries worldwide. The Exa packages are based on technology and experience from 40 oil movements and blending projects on earlier hardware platforms."))
    b.append(p("<b>Licensor.</b> Yokogawa Corporation of America, Systems Division."))
    b.append(fig(2, F.fig_f142()))

    # -------------------------------------------- Oils movements (p. 109)
    b.append(p("<b>Oils movements</b>"))
    b.append(p("<b>Application.</b> Automation of refinery oil movements and storage operations from crude receipts to product shipments including monitoring, alarming, control, archiving and reporting of inventory and movement data."))
    b.append(p("<b>Strategy.</b> Movement Automation is an integrated suite of modules that encompasses all aspects of material movement operations:"))
    b.append(p("Production Tracker is an enhanced electronic operator’s logbook used to simplify the task of logging all types of material movements and inventory positions, and provide inventory management functions for the refinery tank farm. The application typically takes levels and temperatures from any of the commercial tank gauging systems and, using tank strapping tables, calculates net volume, mass, flowrate, available capacity and pumpable volume."))
    b.append(p("Production Tracker monitors movement start, stop and swing conditions, compares expected versus actual tank state, calculates movement flowrate and volume, estimates time to completion and collects movement history. Extensive movement alarming functionality alerts the operator to abnormal situations in the tank farm."))
    b.append(p("Production Tracker supports articulation and execution of the production scheduling solution downloaded to operations, and interfaces with Honeywell’s production scheduling applications."))
    b.append(p("Task Control Module (TCM) provides automated sequencing capability for movements and controls task execution by operating field elements. TCM uses the Path Finder Module (PFM) for selecting equipment and flow paths. When a movement is activated, the system operates the required valves and pumps in a sequence of phases that typically includes isolation, lineup, and start and stop flow. TCM takes advantage of remotely operated field equipment and interacts with the operator to ensure safe and consistent operation of manually controlled elements."))
    b.append(p("Path Finder Module (PFM) determines the best available path for routing material from a source tank or process stream to a destination tank or process stream. Process schematics are used to graphically select the source, destination, and included and excluded equipment. PFM automatically determines the sequence usage type for each pump and valve selected. PFM also provides warnings for manual operations and flotation analysis to reduce risk of contamination and equipment damage."))
    b.append(p("<b>Economics.</b> Movement Automation modules help reduce tankage and inventory, improve operator efficiencies, minimize incidents and increase safety. Offsite scheduling and reporting are improved, providing more timely and accurate information."))
    b.append(p("<b>Commercial installations.</b> Honeywell’s Movement Automation solutions are installed at over 100 sites worldwide."))
    b.append(p("<b>Licensor.</b> Honeywell Industry Solutions."))
    b.append(fig(3, F.fig_f143()))

    # ------------------------------------- Olefins / Aspen (p. 110)
    b.append(p("<b>Olefins</b>"))
    b.append(p("<b>Application.</b> Olefins optimization can be accomplished through a solution offered by Aspen Technology, Inc. On monthly and weekly bases, feedstock selection and production planning are performed by Aspen PIMS. The scope typically includes the entire site to ensure all downstream requirements and constraints are met. Typical decision variables include feed rank and rate, preferred cracking severities and daily production amounts. Unit optimization is accomplished hourly using Aspen Plus Optimizer models based on fundamental chemical engineering principles."))
    b.append(p("Integrated prices from Aspen PIMS ensure that the unit and site optimizers have the same objective. Typical decision variables include furnace parameters (feed, steam-to-hydrocarbon ratios and cracking severities), compressor suction pressure, and distillation column pressures and product specifications."))
    b.append(p("Constraint variables are typically designed to include furnace runlengths, process and equipment performance limitations, plant safety criteria and environmental limits on emissions. Cost of ethylene manufacture is minimized for demand-limited economics, and plant production is maximized for production-limited economics in real time."))
    b.append(p("On a minute-by-minute basis, optimization decision variables are implemented through DMCplus multivariable controllers, typically applied to cracking furnaces, primary fractionator and quench columns, the charge gas compressor, and ethylene and propylene recovery sections."))
    b.append(p("DMCplus Composite Controller links the multiple controllers for coordination by a single optimizer. Subcontroller technology allows for simpler operator interfaces to large olefins control problems. The Composite Controller maximizes feed throughput, subject to downstream constraints."))
    b.append(p("Furnace modeling is key to success of these solutions. Technip’s rigorous furnace yield model, SPYRO, is tightly integrated with the entire solution, providing minute-by-minute furnace effluent estimates for the DMCplus cracking furnace controllers. This allows effective severity control even when furnace effluent analysis data are not available. In addition, Technip’s FIREBOX, TES and CONVEC rigorous furnace models for the firebox, transfer line exchanger and convection section respectively, are also integrated with the Aspen Plus Optimizer olefins model. These models are best in class and provide excellent results."))
    b.append(p("Finally, performance monitoring is essential to ensure that planning and actual operations are truly in sync. Actual production calculations, overall unit efficiency calculations, planning model accuracy determination and daily plan versus actual reporting, are all accomplished in this solution."))
    b.append(p("<b>Economics.</b> The complete solution can produce benefits between $7 and $30/ton of ethylene produced."))
    b.append(p("<b>Commercial installations.</b> The feedstock selection and production planning components have been implemented in over 40 sites; closed-loop optimization and multivariable control has been implemented in over 35 plants. Composite Control technology has been implemented in over 30 plants."))
    b.append(p("<b>Licensor.</b> Aspen Technology, Inc."))

    # ---------------------------------- Olefins / Emerson (p. 111)
    b.append(p("<b>Olefins</b>"))
    b.append(p("<b>Application.</b> Olefin plants are one of the most important applications for Emerson’s Advanced Process Control (APC) and Real-Time Optimizer, key technologies that power PlantWeb to improve plant performance. They possess all the characteristics that make the technologies beneficial."))
    b.append(p("From the APC perspective, olefin plants: • Are highly interactive, particularly the back-end distillation section • Have complex time delays and process dynamics • Often make maximum profit at constraints."))
    b.append(p("In terms of Real-Time Optimizer, the following apply: • The process is complex, and it is impossible for the operator to deduce the optimum without modeling tools • The process is subject to constant change • There are many degrees of freedom."))
    b.append(p("The overall system must, therefore, address the two fundamental requirements: 1) to regularly and quickly identify the optimum setpoints and constraints; 2) to control these constraints."))
    b.append(p("<b>Strategy/technology.</b> Emerson’s proven Real-Time Optimizer and multivariable control products provide all the functionality required for any particular olefins application: • A modeling environment for rigorous unit operation modeling • Advanced mixed integer nonlinear programming optimizer for setpoint optimization and furnace feed selection • Sophisticated statistical model fitting and data validation • Advanced process control in the form of embedded APC tools • Real-time executive, which is a platform-independent layer dealing with all data and task management."))
    b.append(p("<b>Benefits.</b> Benefits of between $2.5 million to $6 million per year have been achieved through: • Increased throughput • Better feedstock selection and utilization • Increased yields of desirable olefins • Reduced energy consumption per ton of olefin produced • Closer operation to constraints • Improved forecasting."))
    b.append(p("<b>Commercial installations.</b> Installed in 16 olefins sites worldwide."))
    b.append(p("<b>Licensor.</b> Emerson Process Management."))
    b.append(fig(4, F.fig_f144()))

    # --------------------------------- Olefins / Honeywell (p. 112-113)
    b.append(p("<b>Olefins</b>"))
    b.append(p("<b>Applications.</b> Olefins plants are generally well suited for advanced process control and real-time optimization applications. These plants are ideal candidates to benefit from: energy reduction, increased capacity, optimization of yields and feedstock selection, and for providing valuable information to operators and engineers to run the plant at optimum conditions. Model-based advanced control enforces the optimum setpoints while respecting changing operating constraints."))
    b.append(p("<b>Control strategies.</b> Furnaces, quench area, distillation columns and acetylene and MAPD converters are controlled with Honeywell’s multivariable Profit Controllers."))
    b.append(p("<b>Furnace controls.</b> Each controller is responsible for achieving optimization targets for the furnace while preventing constraint violations. The optimizer calculates a severity, feed rate and steam-to-hydrocarbon ratio target for each furnace that will then be implemented by the individual furnace Profit Controller."))
    b.append(p("<b>Separation area.</b> Where possible the column controls are implemented as independent controllers. However, in many applications, controls for the cold fractionation columns (e.g., demethanizer, deethanizer and ethylene fractionator) are coupled with the refrigeration controls due to the energy link between these columns."))
    b.append(p("<b>Converters.</b> The acetylene and MAPD converters are controlled with Profit Controllers. The outlet acetylene or MAPD is controlled by adjusting the hydrogen-to-diolefin ratio. The Profit Controller sets the inlet bed temperature and first bed outlet conversion while maintaining the converters within constraints."))
    b.append(p("<b>Optimization.</b> Honeywell’s plant optimizer uses furnace yield models, material and energy balances and constraint models to calculate the optimum targets. The optimization hierarchy has four layers. The first layer contains the Profit Controller, which holds the process at specified setpoints with minimum energy input. Each controller has a dynamic process model. Typically, a unit operation is the basis for the controller."))
    b.append(p("The next layer in the hierarchy is Profit Optimizer, which uses the controller models to coordinate furnace operation with constraints in the plant separation area. Plant constraint information, along with feed and product prices, are the input to the distributed quadratic optimization function. Profit Optimizer resets the furnace feedrates, severity, charge gas compressor suction pressure and soft targets compositions for some cold-side columns."))
    b.append(p("The third layer utilizes Profit Bridge to interface with rigorous furnace kinetic models used to update the furnace yield gains in Profit Controller and Profit Optimizer. These nonlinear gains properly account for changing feed compositions and coke profiles."))
    b.append(p("The top layer may be ProfitMax optimization, a rigorous, first-principles mathematical model for the entire plant that realistically represents the complex relationships that exist between plant operating conditions, plant profitability and plant constraints. ProfitMax is a self-tuning, steady-state process model. The solution determines the optimum steady-state operating conditions passed down to Profit Optimizer. The table below summarizes the similarities and differences between Profit Controller, Profit Optimizer, Profit Bridge and ProfitMax."))
    b.append(table(
        ["Name", "Model type", "Scope", "Run-time interval", "Function"],
        [
            ["Profit Controller", "Dynamic linear", "Single unit", "1–2 min", "Local control and optimization"],
            ["Profit Optimizer", "Dynamic linear", "Multiunit", "1–2 min", "Multiunit control and optimization"],
            ["Profit Bridge", "Dynamic nonlinear", "Single or multiunit", "2–5 min", "Nonlinear gain updating for nonlinear control and optimization"],
            ["ProfitMax", "Steady-state, nonlinear", "Single or multiunit", "1–2 hour", "Global steady-state optimization"],
        ],
        caption="Table 14.1 · Honeywell optimization hierarchy"))

    # -------------------------------------------- continued (PDF p. 113)
    b.append(p("<b>Olefins, continued</b>"))
    b.append(p("<b>Economics.</b> Typical improvements from advanced controls and optimization in an ethylene plant are: 3–8% increased ethylene production, 8–12% reduced energy usage, 20–30% increased furnace run lengths. Typical paybacks range from 10 to 20 months."))
    b.append(p("<b>Commercial installations.</b> This technology has been implemented in 27 olefin plants around the world. Fifteen Profit Optimizers have been installed, and six more are in progress."))
    b.append(p("<b>Licensor.</b> Honeywell Industry Solutions."))

    return "".join(b)
