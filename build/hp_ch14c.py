# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 14C (PDF pp. 121-127).

Printed entries, in order: Online controller maintenance (p. 121); the
regulatory-and-MPC follow-up (p. 122); Operational excellence operations
solutions (pp. 123-124, with the VISA jigsaw figure); Operational excellence
safety solutions (p. 125); and FCCU/ROC/DCC with its reference list
(pp. 126-127).  Web strips, sponsor banners and private-use bullet glyphs
are not rendered; the integrator owns the source-quirk note.
"""
from hp_common import p, fig, refs

import hpfig14 as F


def body_vi():
    b = []

    # -------------------------------- Online controller maintenance (p. 121)
    b.append(p("<b>Bảo trì bộ điều khiển trực tuyến</b>"))
    b.append(p("<b>Ứng dụng.</b> Lợi ích kinh tế dài hạn của một hệ thống APC phụ thuộc rất nhiều vào sự thành công của các hoạt động bảo trì bộ điều khiển. Nếu không được bảo trì đầy đủ, hiệu năng của bộ điều khiển có thể suy giảm dần—dẫn đến sự xói mòn lợi ích của APC và mất niềm tin của người vận hành. Tuy nhiên, các hoạt động bảo trì bộ điều khiển có thể duy trì giá trị của hệ thống APC và mang lại những lợi ích đáng kể:"))
    b.append(p("• Hiệu năng kinh tế tối ưu của bộ điều khiển trong suốt vòng đời của nó"))
    b.append(p("• Khai thác hiệu quả hơn nguồn lực hỗ trợ của hệ thống điều khiển"))
    b.append(p("• Lợi ích kinh tế được cải thiện nhờ hệ số vận hành cao hơn."))
    b.append(p("<b>Chiến lược.</b> Các hệ thống điều khiển dự báo tiên tiến hiện được triển khai trong hàng ngàn ứng dụng trên toàn thế giới, mang lại lợi ích tài chính đáng kể. Tuy nhiên, quy trình phải chịu nhiều thay đổi thường xuyên. Các biến đổi theo mùa, thay đổi trong mệnh lệnh vận hành và sự suy giảm quy trình cũng như các cải tiến quy trình đều có thể ảnh hưởng xấu đến hiệu năng của bộ điều khiển."))
    b.append(p("Vì lý do này, lợi ích kinh tế dài hạn của hệ thống APC phụ thuộc vào sự thành công của các hoạt động bảo trì bộ điều khiển. Aspen Sustained Value gồm hai công cụ phần mềm chính—Aspen Watch và Aspen SmartStep—kết hợp với đào tạo thực hành và đóng góp từ các chuyên gia lĩnh vực điều khiển quy trình của AspenTech. Giải pháp này có thể cải thiện đáng kể hiệu năng của bộ điều khiển, đồng thời giảm đáng kể số người cần thiết để hỗ trợ ứng dụng."))
    b.append(p("Aspen Watch là công nghệ hàng đầu của AspenTech để giám sát và chẩn đoán hiệu năng hệ thống điều khiển. Là một sản phẩm tầng lớp cho DMCplus, nó tích hợp chặt chẽ công nghệ điều khiển tiên tiến và công nghệ cơ sở dữ liệu vào một công cụ mới mang tính cách mạng. Aspen Watch cung cấp khả năng lưu trữ và trực quan hóa đầy đủ, không nén, của mọi dữ liệu do bộ điều khiển tính toán theo từng chu kỳ."))
    b.append(p("Điều này cho phép các kỹ sư hỗ trợ—dùng lịch sử tích lũy—xác định xu hướng, vấn đề và các khu vực tiềm năng cần cải thiện. Aspen Watch cũng có phạm vi ngày càng mở rộng các mô-đun ứng dụng giám sát hiệu năng và chẩn đoán, gồm cả công nghệ giám sát hiệu năng và chỉnh định bộ điều khiển PID. Công nghệ này tận dụng nguồn lực kỹ sư hạn chế, ưu tiên hóa nỗ lực của kỹ sư và giảm yêu cầu hỗ trợ."))
    b.append(p("Aspen SmartStep được dùng để kiểm toán và tối ưu hiệu năng của DMCplus. Dựa trên thuật toán thử bước có ràng buộc đang chờ cấp bằng sáng chế, Aspen SmartStep tự động tạo dữ liệu thử bước vòng kín chất lượng cao với sự giám sát kỹ sư giảm, đồng thời tuân thủ mọi ràng buộc về khả năng vận hành của đơn vị quy trình. Các kỹ sư hỗ trợ dùng nó để tiến hành thử lại có mục tiêu bất cứ khi nào hiệu năng suy giảm do thay đổi của đơn vị quy trình."))
    b.append(p("<b>Kinh tế.</b> Aspen Sustained Value có thể giúp một nhà máy lọc dầu điển hình tăng lợi ích APC lên tới 15% to 20%."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Aspen Watch và Aspen SmartStep được cấp phép tại hơn 70 địa điểm thương mại trên toàn thế giới."))
    b.append(p("<b>Đơn vị cấp phép.</b> Aspen Technology, Inc."))

    # ------------- Online controller maintenance: Regulatory and MPC (p. 122)
    b.append(p("<b>Bảo trì bộ điều khiển trực tuyến: Điều khiển điều chỉnh và MPC</b>"))
    b.append(p("<b>Ứng dụng.</b> ProcessDoctor Online cung cấp một giải pháp hoàn chỉnh để liên tục giám sát và chẩn đoán tình trạng của công nghệ điều khiển điều chỉnh, xác định và sắp xếp ưu tiên các vòng điều khiển có vấn đề, cũng như giám sát các bộ điều khiển tiên tiến nhằm đảm bảo lợi tức đầu tư của công nghệ điều khiển điều chỉnh và điều khiển tiên tiến được duy trì theo thời gian."))
    b.append(p("<b>Chiến lược.</b> ProcessDoctor Online dùng dữ liệu quy trình tiêu chuẩn (ở chế độ vòng kín bình thường) để liên tục giám sát hiệu năng của các tài sản điều khiển trong nhà máy. Các báo cáo theo lịch và theo yêu cầu được phân phối qua Web, cung cấp thông tin cho mọi cấp bậc nhân sự nhà máy—từ giám sát, kỹ sư đến kỹ thuật viên—cho phép triển khai hiệu quả nhân sự kỹ thuật và cung cấp thông tin cùng khuyến nghị phù hợp để giải quyết các vấn đề bảo trì bộ điều khiển (cung cấp thông tin chỉnh định, van và mô hình). Các danh sách Top 10 gồm những vòng điều khiển hiệu năng kém nhất được cung cấp, và các chỉ số hiệu năng then chốt (KPIs) hữu ích được tạo ra như: điểm chuẩn so với hiệu năng tốt nhất trong quá khứ Relative Performance Index, thông tin Six Sigma, kẹt van (valve stiction) và nhiều chỉ số khác về tình trạng vòng điều khiển."))
    b.append(p("Mô-đun điều khiển dự báo (MPC) giúp duy trì hiệu năng của các công nghệ MPC đa nhà cung cấp, gồm Profit Controller của Honeywell và DMCplus của Aspen, xác định các vấn đề như sai số mô hình lớn và nhiều vấn đề khác. Có sẵn chức năng bổ sung cho mô hình hóa quy trình."))
    b.append(p("ProcessDoctor Online có khả năng kết nối phổ dụng với mọi hệ thống điều khiển nhà máy và hệ thống lưu lịch sử quy trình. Các mẫu chuẩn cho mọi hệ thống và cấu hình chính cho phép lắp đặt nhanh và mang lại giá trị tức thì. ProcessDoctor là mô-đun tài sản điều khiển trong Process Suite của Matrikon. Process Suite là một phần của bộ giải pháp ba tầng của Matrikon cho Integrated Industrial Intelligence—MI3."))
    b.append(p("<b>Kinh tế.</b> ROI thường thấy trong 3–6 months. Các lợi ích ví dụ: tăng thông lượng, vận hành sát hơn các ràng buộc của nhà máy, giảm hao mòn thiết bị, cải thiện kiểm soát chất lượng, vận hành ổn định hơn nhờ giảm độ biến động, tăng hiệu quả của nhân sự kỹ thuật và hệ số vận hành tốt hơn cho các bộ điều khiển dự báo đa biến dựa trên mô hình."))
    b.append(p("<b>Các lắp đặt thương mại.</b> ProcessDoctor là một trong những sản phẩm đánh giá vòng điều khiển đầu tiên có sẵn trên thị trường, và đã được lắp đặt tại hơn 100 địa điểm trên toàn thế giới, gồm Bắc Mỹ, Trung Đông, châu Á, châu Âu và Úc."))
    b.append(p("<b>Đơn vị cấp phép.</b> Matrikon International, Inc."))

    # -------------- Operational excellence operations solutions (pp. 123-124)
    b.append(p("<b>Giải pháp vận hành hướng đến sự xuất sắc</b>"))
    b.append(p("<b>Ứng dụng.</b> Bộ ứng dụng Value-added Information Sourced Applications (VISA) của Yokogawa là các ứng dụng phần mềm được thiết kế để tối ưu hóa vận hành, cung cấp thông tin kịp thời và chính xác cho nhân sự vận hành và quản lý. VISA là sản phẩm cốt lõi được cung cấp như một phần của khái niệm Yokogawa Enterprise Technology Solutions. VISA tích hợp thông tin từ nhiều gói phần mềm vào các báo cáo cấp quản lý dễ truy cập, theo ngữ cảnh người dùng và tự cấu hình. Các ứng dụng này gồm nhưng không giới hạn ở:"))
    b.append(p("• Cân bằng khối lượng (Mass balancing) cung cấp cân bằng khối lượng hoặc năng lượng theo giờ, theo ca và theo ngày dựa trên thể tích, khối lượng hoặc mol ở cấp nhà máy hoặc cấp đơn vị."))
    b.append(p("• Kế toán sản xuất (Production accounting) mở rộng từ dữ liệu cân bằng đã được kiểm chứng để cung cấp một bộ báo cáo sản xuất liên quan đến tồn kho, mức sử dụng, tiêu hao, tiếp nhận, bán hàng và tương tự."))
    b.append(p("• Giám sát hiệu năng (Performance monitoring) kết hợp dữ liệu cân bằng khối lượng với dữ liệu vận hành bổ sung để tính các chỉ số hiệu năng then chốt như năng suất và hiệu suất, sau đó trình bày trong báo cáo thực tế so với kế hoạch."))
    b.append(p("• Giám sát môi trường (Environmental monitoring) cung cấp giám sát, tính toán, báo động và báo cáo theo thời gian thực cho mọi khí thải, giảm nguy cơ không tuân thủ quy định pháp luật và chứng minh sự cẩn trọng trong chiến lược quản lý khí thải."))
    b.append(p("• Quản lý hoạt động vận hành (Operations Activity Management, OAM) cung cấp nhật ký công việc để đảm bảo luồng công việc được cải thiện và theo dõi các chỉ dẫn cùng hành động then chốt của người vận hành từ thông báo tự động ban đầu đến khi hoàn tất."))
    b.append(p("• Đối chiếu dữ liệu (Data reconciliation) cung cấp kiểm chứng dữ liệu quy trình và suy ra phép đo để đảm bảo độ chính xác và chất lượng của dữ liệu."))
    b.append(p("• Hệ thống quản lý thông tin phòng thí nghiệm (Laboratory information management system, LIMS). VISA cung cấp giải pháp có cấu trúc để tích hợp dữ liệu LIMS vào môi trường kinh doanh, phân tích chất lượng vượt mức cần thiết, chi phí, v.v."))
    b.append(p("• Hệ thống quản lý thông tin nhà máy (Plant information management system, PIMS). VISA trung lập với PIMS, chấp nhận dữ liệu từ nhiều hệ thống PIMS khác nhau. Bộ máy VISA thực hiện xử lý thông minh dữ liệu PIMS cho mục đích kinh doanh, lưu trữ dài hạn dữ liệu có độ chi tiết thấp và trình bày thông tin từ các hệ thống điều khiển quy trình."))
    b.append(p("<b>Chiến lược.</b> VISA dựa trên dữ liệu thu thập từ các mô-đun lịch sử của các hệ thống đóng góp ở tầng thấp hơn trong kim tự tháp phần mềm công nghiệp. Một khi đã nằm trong VISA, dữ liệu này có thể được tự do kết hợp để tạo ra các giá trị mới có liên quan trực tiếp đến tối ưu hóa vận hành."))
    b.append(p("VISA là mắt xích thiết yếu giữa dữ liệu cấp nhà máy và nhu cầu về dữ liệu quản lý nhà máy được suy ra và đối chiếu ở cấp ERP và tối ưu hóa kinh doanh."))
    b.append(fig(6, F.fig_f146()))
    b.append(p("<b>Kinh tế.</b> Các lợi ích kinh doanh đạt được khi triển khai thành công Visa gồm:"))
    b.append(p("• Giảm thời gian dừng máy ngoài kế hoạch"))
    b.append(p("• Ra quyết định tốt hơn"))
    b.append(p("• Hiệu năng được tối ưu"))
    b.append(p("• Năng suất được cải thiện"))
    b.append(p("• Trao quyền cho người vận hành"))
    b.append(p("• Phản ứng của người vận hành được cải thiện"))
    b.append(p("• Mức sử dụng nhà máy được cải thiện"))
    b.append(p("• Quản lý khí thải hiệu quả"))
    b.append(p("• Chu kỳ lập kế hoạch và lập lịch được tối ưu"))
    b.append(p("• Kiểm soát tồn kho tốt hơn"))
    b.append(p("• Chu kỳ lập kế hoạch được tích hợp"))
    b.append(p("<b>Các lắp đặt thương mại.</b> Yokogawa có hơn 200 địa điểm đã triển khai hệ thống quản lý thông tin. Hơn 150 trong số đó thuộc lĩnh vực hydrocarbon"))
    b.append(p("<b>Đơn vị cấp phép.</b> Yokogawa Electric Corporation."))
    b.append(p("<b>Giải pháp vận hành hướng đến sự xuất sắc, tiếp theo</b>"))

    # ----------------- Operational excellence safety solutions (p. 125)
    b.append(p("<b>Giải pháp an toàn hướng đến sự xuất sắc vận hành</b>"))
    b.append(p("<b>Ứng dụng.</b> ProSafe-RS của Yokogawa là một hệ thống an toàn hiệu năng cao được thiết kế để tích hợp với các ứng dụng tự động hóa quy trình (PA). The TÜV Rheinland đã kiểm chứng hệ thống điều khiển an toàn ProSafe-RS theo tiêu chuẩn IEC 61508, tiêu chuẩn quy định các yêu cầu an toàn cho các ứng dụng liên quan đến an toàn nói chung và nói riêng. Chứng nhận này cũng bao gồm các tiêu chuẩn ứng dụng bổ sung như IEC61131-2 (2003), EN 298(2004), EN 50156 (2004), NFPA 85 (2001), EN 54-2 (2004) và NFPA 72 (2002). Việc tuân thủ IEC 61511 (2004), “Functional safety—Safety instrumented systems for the process industry sector,” cũng được chứng nhận."))
    b.append(p("<b>Chiến lược.</b> ProSafe-RS được tích hợp với dãy hệ thống điều khiển quy trình CENTUM của Yokogawa, loại bỏ nhu cầu xây dựng riêng hệ thống điều khiển quy trình và hệ thống an toàn. Thông tin nhà máy có thể được quản lý tập trung, và thông tin tích hợp góp phần nâng cao hiệu quả vận hành và tính an toàn. Sản phẩm đáp ứng nhu cầu của khách hàng trong việc tích hợp hai hệ thống để tập trung quản lý thông tin nhà máy. Có yêu cầu ngày càng lớn nhằm nâng cao tính an toàn và độ tin cậy của các hệ thống an toàn, cũng như áp dụng các hệ thống an toàn có thể xử lý linh hoạt nhà máy thuộc mọi quy mô. Bộ điều khiển an toàn ProSafe-RS đáp ứng các yêu cầu thị trường này và là một khối xây dựng cốt lõi trong giải pháp VigilantPlant của Yokogawa. Các tính năng của sản phẩm gồm:"))
    b.append(p("• Tích hợp với hệ thống điều khiển quy trình. Hệ thống điều khiển quy trình và hệ thống an toàn có thể dùng chung một mạng điều khiển, một HMI và cả dữ liệu. ProSafe-RS có thể được vận hành và giám sát bằng chính thiết bị của hệ thống điều khiển quy trình. Vì người vận hành có thể thực hiện giám sát an toàn trong một môi trường vận hành quen thuộc, tính an toàn chung của nhà máy được cải thiện đáng kể. Báo động do hệ thống điều khiển quy trình và hệ thống an toàn báo cáo có thể được hiển thị đồng thời trên một màn hình để phản ứng nhanh."))
    b.append(p("• An toàn cấp cao trong cấu hình đơn. Khi được lắp trong cấu hình đơn, mức toàn vẹn an toàn (SIL) 3 được đạt được vì ProSafe-RS dùng cùng công nghệ cực kỳ đáng tin cậy đã được phát triển cho dãy CENTUM. Cấp SIL 3 hàm ý mức giảm thiểu rủi ro cao. Hệ số rủi ro của một nhà máy có biện pháp an toàn SIL 3 nằm trong khoảng 1/1,000 to 1/10,000. Ngược lại, hệ số rủi ro của nhà máy có biện pháp an toàn SIL 1 nằm trong khoảng 1/10 to 1/100. Để đảm bảo mức sẵn sàng hệ thống và khả năng chịu lỗi cao hơn 3, cả CPU lẫn các bo mạch trên ProSafe-RS đều có thể được cấu hình dự phòng kép. Cách triển khai “pair and spare” này hiện dễ hơn vì bo mạch có kích thước bằng một nửa bo mạch dùng trong các phiên bản bộ điều khiển trước."))
    b.append(p("<b>Kinh tế.</b> Lợi ích kinh doanh lớn nhất đạt được khi dùng cấu hình dự phòng kép đầy đủ, mang lại khả năng sẵn có của quy trình tối đa. Với hệ số bao phủ chẩn đoán cực cao hơn 99%, ProSafe-RS phát hiện lỗi nhanh; việc sửa chữa có thể được thực hiện với tác động tối thiểu đến quy trình."))
    b.append(p("<b>Các lắp đặt thương mại.</b> ProSafe-RS được dùng để giám sát trạng thái của các ứng dụng quy trình dầu, khí tự nhiên, hóa dầu và khác, đảm bảo an toàn bằng cách dừng nhà máy bất cứ khi nào phát hiện điều kiện bất thường. Đây là sản phẩm then chốt của khái niệm Yokogawa Enterprise Technology Solutions."))
    b.append(p("<b>Đơn vị cấp phép.</b> Yokogawa Electric Corporation."))

    # ------------------------------ FCCU/ROC/DCC (pp. 126-127)
    b.append(p("<b>FCCU/ROC/DCC</b>"))
    b.append(p("<b>Các ứng dụng.</b> Các hệ thống chuyên gia dựa trên tri thức phân tích mô phỏng vận hành (Operations Simulations Analysis—OSA) tối ưu cho riser reactor/regenerator FCC/ROC chặt chẽ đã được phát triển và triển khai cho thành phần dầu thô European, US, Arabian và Asian đầy đủ dải trong điều khiển, tối ưu hóa tích hợp FCC/ROC/DCC, tái cơ cấu và tái kỹ thuật hóa doanh nghiệp, cùng các ứng dụng quản lý thay đổi giảm chi phí TQM của chuỗi cung ứng."))
    b.append(p("Hệ thống này sẽ cung cấp mô phỏng chủ động và dự báo trước một tháng tác động của chính sách tiền tệ của các ngân hàng trung ương toàn cầu đến giá dầu thô toàn cầu, dầu cặn, gas oil, chiến lược mua và tồn kho chuỗi cung ứng; định giá cạnh tranh của sản phẩm lọc dầu và olefin cùng năng suất reactor FCC/ROC/DCC; cải thiện theo dõi hoạt tính và hàm lượng carbon của chất xúc tác regenerator, gỡ tắc nghẽn cho thành phần nguyên liệu đầy đủ dải, tải vận hành và thay đổi mức độ nghiêm trọng; cùng mô phỏng đào tạo tại chỗ cho quản lý doanh nghiệp, nhân sự kỹ thuật và vận hành."))
    b.append(p("<b>Chiến lược.</b>"))
    b.append(p("<b>Phát triển cơ sở tri thức thông tin.</b> Hệ thống này được phát triển từ dữ liệu Wall Street Journals của Mỹ, châu Á và châu Âu trong 12 years’ qua, dữ liệu IMF và NPRA; giá dầu thô, olefin và sản phẩm lọc dầu toàn cầu hàng ngày. market newsletter, dữ liệu thương mại điện tử; toàn bộ lịch sử vận hành của công ty/nhà máy (nguyên liệu và tải đầy đủ dải, mức độ nghiêm trọng vận hành); tra cứu rộng rãi tài liệu và bằng sáng chế về xúc tác reactor FCC/HOC/DCC; cơ chế và thiết kế động học; và chuyên môn vận hành của người vận hành cùng nhân sự kỹ thuật và tâm lý thị trường làm cơ sở tri thức."))
    b.append(p("<b>Phát triển mô hình mô phỏng OSA.</b> Áp dụng các lý thuyết kinh tế và động học mới nhất, trí tuệ nhân tạo, logic mờ, mạng nơ-ron và hệ chuyên gia dựa trên lý thuyết hỗn loạn, các hệ thống này mô phỏng tác động của chính sách tiền tệ của các ngân hàng trung ương toàn cầu đến kinh tế toàn cầu hàng ngày, thị trường tài chính, giá dầu, sản phẩm lọc dầu và hóa dầu; thành phần dầu thô đầy đủ dải, tải vận hành và thay đổi mức độ nghiêm trọng tác động đến năng suất reactor nhà máy lọc dầu cho các thiết kế của nhiều đơn vị cấp phép, với sai số trung bình dưới 1.5%. Các tính năng gồm:"))
    b.append(p("• OSA rủi ro đầu tư chiến lược chủ động cho tín dụng toàn cầu, lãi suất, tỷ giá hối đoái, biên lợi nhuận, cổ phiếu, phái sinh tài chính, cùng mô phỏng và điều khiển rủi ro đầu tư"))
    b.append(p("• OSA hậu cần chuỗi cung ứng dự báo giá dầu thô, khí, dầu nhiên liệu và nguyên liệu toàn cầu, dự báo và mua hàng, cùng chiến lược tồn kho"))
    b.append(p("• OSA tiếp thị chiến lược, CRM: Tạo lợi nhuận cho sản phẩm lọc dầu toàn cầu, định giá cạnh tranh olefin, dự báo, cùng chiến lược tiếp thị và bán hàng"))
    b.append(p("• OSA nguồn nhân lực: Phân tích quyết định chủ động tại chỗ cho quản lý tài chính, tiếp thị và chuỗi cung ứng của hội đồng quản trị công ty"))
    b.append(p("• OSA tối ưu hóa quy trình: Điều khiển dự báo mức độ nghiêm trọng đầy đủ dải, gas oil, dầu nặng, FCC, DCC để nâng cấp octane, năng suất riser reactor, hoạt tính và hàm lượng carbon của chất xúc tác regenerator, tối đa thu hồi sản phẩm và giảm thiểu năng lượng cùng chất thải."))
    b.append(p("<b>Triển khai quản lý vận hành.</b> Quản lý chương trình OSA, Dr. Warren Huang, sẽ tiến hành rà soát vận hành tái cơ cấu hệ thống HDS và xác lập mục tiêu, đồng thời triển khai các chương trình đội OSA giảm chi phí."))
    b.append(p("<b>Kinh tế.</b> Tiết kiệm up to one billion US dollars mà không cắt giảm nhân sự hay đầu tư phần cứng trong chương trình OSA kéo dài một năm."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Một số nhà máy lọc dầu toàn cầu đã áp dụng, đã tổ chức 80 hội thảo tối ưu hóa quy trình điều hành cho quản lý nhà máy lọc dầu và hàng trăm hội thảo đầu tư cho ngân hàng, chứng khoán, CEOs, CFOs, nhà đầu tư, v.v."))
    b.append(p("<b>Tài liệu tham khảo.</b> Tất cả của Dr. Warren Huang, OSA:"))
    b.append(refs([
        "“Cải tiến quy trình bằng OSA,” “Cải thiện vận hành lò cracking naphtha,” và loạt 12 bài báo trên Hydrocarbon Processing, Oil &amp; Gas Journal, 1979–1983;",
        "“Goal, Mission Performance Oriented Design/Operations Simulations Analysis Predictive Control Maximize Refinery-Olefin Productivity, Flexibility,” AIChE 1983 Diamond Jubilee, 1990 Orlando, 1999 Dallas, AIChE annual meeting;",
        "World Congress II, III, IV, Canada, Tokyo, Germany, 1983, 1986, 1991, Singapore, Beijing, Antwerp, 1989, 1991, 1992,1995, 1999;",
        "“Monetary Policy Impact on Global Financial Crisis, Commodities, Financial Derivatives, Stock Prices,” Washington, DC, Taipei, Bangkok, London, Rome, Barcelona, Macao, Chicago, Los Angeles, 1998–2001;",
        "Supply chain strategy maximizes oil, gas, chemicals profits conference workshops, Singapore, April 26–27, 2001, and many others to 2005.",
    ]))
    b.append(p("<b>Đơn vị cấp phép.</b> OSA Int’l Operations Analysis."))
    b.append(p("<b>FCCU/ROC/DCC, tiếp theo</b>"))

    return "".join(b)


def body_en():
    b = []

    # -------------------------------- Online controller maintenance (p. 121)
    b.append(p("<b>Online controller maintenance</b>"))
    b.append(p("<b>Application.</b> Long-term economic benefit of an APC system strongly depends on the success of the controller maintenance activities. Without adequate maintenance, controller performance can slowly deteriorate—resulting in an erosion of APC benefits and loss of operator confidence. Controller maintenance activities, however, can sustain APC system value, and provide substantial benefits:"))
    b.append(p("• Optimal economic performance of the controller over its full life cycle"))
    b.append(p("• More effective leverage of control system support resources"))
    b.append(p("• Improved economic benefit due to higher onstream factor."))
    b.append(p("<b>Strategy.</b> Advanced model-predictive control systems are now deployed in thousands of applications worldwide, delivering substantial financial benefits. The process, however, is subject to multiple and frequent changes. Seasonal variations, changes in operational mandates and process degradation as well as process improvements can all adversely impact controller performance."))
    b.append(p("For this reason, the long-term economic benefit of an APC system depends on the success of controller maintenance activities. Aspen Sustained Value consists of two primary software tools—Aspen Watch and Aspen SmartStep—combined with practical training and input from AspenTech’s process control domain experts. The solution can dramatically improve controller performance, while providing a significant reduction in the number of people required to support the application."))
    b.append(p("Aspen Watch is AspenTech’s premier technology for control system performance monitoring and diagnosis. A layered product for DMCplus, it tightly integrates advanced control and database technology into a revolutionary new tool. Aspen Watch provides full uncompressed historization and visualization of all controller-calculated data on a cycle-to-cycle basis."))
    b.append(p("This allows support engineers—using accumulated history—to identify trends, problems and potential areas for improvement. Aspen Watch also features an expanding range of performance monitoring and diagnostic application modules, including PID controller performance monitoring and tuning technology. This technology leverages limited engineering resources, providing prioritization of engineering effort and reducing support requirements."))
    b.append(p("Aspen SmartStep is used to audit and optimize DMCplus performance. Based on a patent-pending constrained step-testing algorithm, Aspen SmartStep automatically generates high-quality closed-loop step test data with reduced engineering supervision, while observing all process unit operability constraints. Support engineers use it to conduct focused retests whenever performance degrades due to changes in the process unit."))
    b.append(p("<b>Economics.</b> Aspen Sustained Value can help a typical refinery increase APC benefits by as much as 15% to 20%."))
    b.append(p("<b>Commercial installations.</b> Aspen Watch and Aspen SmartStep are licensed at over 70 commercial sites worldwide."))
    b.append(p("<b>Licensor.</b> Aspen Technology, Inc."))

    # ------------- Online controller maintenance: Regulatory and MPC (p. 122)
    b.append(p("<b>Online controller maintenance: Regulatory and MPC</b>"))
    b.append(p("<b>Application.</b> ProcessDoctor Online provides a complete solution for constant monitoring and diagnosing health of regulatory control technology, identifying and prioritizing problem loops, and monitoring advanced controllers to ensure that return on investment for regulatory and advanced control technology is sustained over time."))
    b.append(p("<b>Strategy.</b> ProcessDoctor Online uses standard process data (in normal closed-loop mode) to constantly monitor plant control asset performance. Scheduled and on-demand reports are Web-delivered, and provide information to all plant personnel levels—from supervisory, to engineering, to technicians—to allow for effective deployment of technical personnel, and to provide the appropriate information and recommendations to address controller maintenance issues (provides tuning, valve and model information). Top 10 lists of worst performing loops are provided, and helpful key performance indicators (KPIs) are generated such as: benchmarks to best past performance Relative Performance Index, Six Sigma information, valve stiction and many other indicators of control loop health."))
    b.append(p("The model predictive controller (MPC) module helps sustain performance of multivendor MPC technologies, including Honeywell’s Profit Controller and Aspen’s DMCplus, identifying problems such as large model errors and more. Additional add-on functionality is available for process modeling."))
    b.append(p("ProcessDoctor Online has universal connectivity to all plant control systems and process historians. Standard templates for all major systems and configurations allow for fast installation and instant value. ProcessDoctor is the control asset module in Matrikon’s Process Suite. Process Suite is part of Matrikon’s three-tiered solution suite for Integrated Industrial Intelligence—MI3."))
    b.append(p("<b>Economics.</b> ROI often seen in 3–6 months. Example benefits: increased throughput, closer operation to plant constraints, reduced equipment wear, improved quality control, more stable plant operation due to reduced variability, increased effectiveness of technical personnel and better in-service factor for model-based multivariable predictive controllers."))
    b.append(p("<b>Commercial installations.</b> ProcessDoctor was one of the first control loop assessment products available, and has been installed at over 100 sites worldwide, including North America, the Middle East, Asia, Europe and Australia."))
    b.append(p("<b>Licensor.</b> Matrikon International, Inc."))

    # -------------- Operational excellence operations solutions (pp. 123-124)
    b.append(p("<b>Operational excellence operations solutions</b>"))
    b.append(p("<b>Application.</b> The Value-added Information Sourced Applications (VISA) suite from Yokogawa are software applications designed to optimize operations, delivering timely and accurate information to operational and management staff. VISA is a core product delivered as part of the Yokogawa Enterprise Technology Solutions concept. VISA integrates information from many software packages in readily accessed, user-contextual, self-configuring management level reports. These applications include, but are not limited to:"))
    b.append(p("• Mass balancing providing hourly, shift and daily mass or energy balances based on volume, mass or mole at the plant or unit level."))
    b.append(p("• Production accounting expands on the validated balance data to provide a suite of production reports relating to inventories, utilizations, consumptions, receipts, sales and similar."))
    b.append(p("• Performance monitoring combining mass balance data with additional operational data to calculate key performance indicators such as yields and efficiencies, which are then presented in actual versus plan reports."))
    b.append(p("• Environmental monitoring provides real-time monitoring, calculation, alarms and reports for all emissions, reducing risk of legislative noncompliance, and demonstrating due diligence in emissions management strategies."))
    b.append(p("• Operations Activity Management (OAM) provides a log-book to ensure improved workflow, and track key operator instructions and actions through the initial automatic notification to completion."))
    b.append(p("• Data reconciliation provides process data validation and measurement inference to guarantee data accuracy and quality."))
    b.append(p("• Laboratory information management system (LIMS). VISA provides a structured solution to integrate LIMS data into the business environment, providing analysis of quality giveaway, costs, etc."))
    b.append(p("• Plant information management system (PIMS). VISA is PIMS impartial, accepting data from a wide range of PIMS systems. The VISA engine provides business intelligent preprocessing of PIMS data, long-term data storage of low-granularity data and presentation of information from process control systems."))
    b.append(p("<b>Strategy.</b> VISA is based on data gathered from the history modules of the contributing systems lower in the industrial software pyramid. Once in VISA this data may be freely combined to create new values of direct relevance to operational optimization."))
    b.append(p("VISA is the essential link between plant-level data and the demand for derived and reconciled plant management data at the ERP and business optimization levels."))
    b.append(fig(6, F.fig_f146()))
    b.append(p("<b>Economics.</b> Business benefits achieved with the successful implementation of Visa include:"))
    b.append(p("• Reduced unplanned downtime"))
    b.append(p("• Improved decision making"))
    b.append(p("• Optimized performance"))
    b.append(p("• Improved yield"))
    b.append(p("• Empowerment of operators"))
    b.append(p("• Improved operator response"))
    b.append(p("• Improved plant utilisation"))
    b.append(p("• Effective emissions management"))
    b.append(p("• Optimized planning and scheduling cycles"))
    b.append(p("• Better stock control"))
    b.append(p("• Integrated planning cycles"))
    b.append(p("<b>Commercial installations.</b> Yokogawa has over 200 sites where information management systems have been implemented. In excess of 150 of these are in the hydrocarbons arena"))
    b.append(p("<b>Licensor.</b> Yokogawa Electric Corporation."))
    b.append(p("<b>Operational excellence operations solutions, continued</b>"))

    # ----------------- Operational excellence safety solutions (p. 125)
    b.append(p("<b>Operational excellence safety solutions</b>"))
    b.append(p("<b>Application.</b> ProSafe-RS from Yokogawa is a high-performance safety system designed for integration with process automation (PA) applications. The TÜV Rheinland has verified the ProSafe-RS safety control system against the IEC 61508 standard, which prescribes the safety requirements for generic and specific safety-related applications. The certification also includes additional application standards such as IEC61131-2 (2003), EN 298(2004), EN 50156 (2004), NFPA 85 (2001), EN 54-2 (2004) and NFPA 72 (2002). Compliance to the IEC 61511 (2004), “Functional safety—Safety instrumented systems for the process industry sector,” is also certified."))
    b.append(p("<b>Strategy.</b> ProSafe-RS is integrated with Yokogawa’s CENTUM series of process control systems, eliminating the need to build process control and safety systems separately. Plant information can be managed centrally, and the integrated information contributes to greater operational efficiency and safety. The product satisfies customers’ need to integrate the two systems to centralize plant information management. There is an increased requirement to enhance the safety and reliability of safety systems and to adopt safety systems that can flexibly handle plants of all sizes. The ProSafe-RS safety controller meets these market requirements and is a core building block in Yokogawa’s VigilantPlant solution. Product features include:"))
    b.append(p("• Integration with the process control system. The process control and safety systems can share the same control network and HMI, as well as data. The ProSafe-RS can be operated and monitored using the process control system equipment. Since operators can perform safety monitoring in a familiar operational environment, overall plant safety is greatly improved. Alarms reported by the process control and safety systems can be simultaneously displayed on a single screen for quick response."))
    b.append(p("• High-level safety in single configuration. When mounted in a single configuration, safety integrity level (SIL) 3 is achieved because the ProSafe-RS uses the same ultra-reliable technology that was developed for the CENTUM series. Level SIL 3 implies a high level of risk reduction. The risk factor of a plant with SIL 3 safety measures is in the range 1/1,000 to 1/10,000. By contrast, the risk factor of a plant with SIL 1 safety measures is in the range of 1/10 to 1/100. To ensure levels of system availability and fault tolerance higher than 3, both the CPU and the boards on the ProSafe-RS can be configured for dual redundancy. This “pair and spare” implementation is now easier because the boards are half the size of those used in previous controller versions."))
    b.append(p("<b>Economics.</b> Greatest business benefits are achieved by using full dual-redundant configuration that offers the maximum process availability. With the extremely high diagnostic coverage factor of more than 99%, ProSafe-RS provides rapid fault detection; repairs can be effected with minimal impact on the process."))
    b.append(p("<b>Commercial installations.</b> ProSafe-RS is used to monitor the status of oil, natural gas, petrochemical and other process applications, ensuring safety by shutting down a plant whenever an unexpected condition is detected. It is a key product of the Yokogawa Enterprise Technology Solutions concept."))
    b.append(p("<b>Licensor.</b> Yokogawa Electric Corporation."))

    # ------------------------------ FCCU/ROC/DCC (pp. 126-127)
    b.append(p("<b>FCCU/ROC/DCC</b>"))
    b.append(p("<b>Applications.</b> Rigorous FCC/ROC riser reactor/regenerator optimal Operations Simulations Analysis (OSA) knowledge-based expert systems have been developed and implemented for full-range European, US, Arabian and Asian crude oil composition in integrated FCC/ROC/DCC control, optimization, corporate restructuring and reengineering and supply chain TQM cost-reduction change management applications."))
    b.append(p("This system will provide proactive simulation and predict a month ahead of global central banks’ monetary policy impact on global crude oils, residue oil, gas oil prices simulation, procurement and inventory supply chain strategy; refining and olefins products competitive pricing and FCC/ROC/DCC reactor yields; regenerator catalyst activity carbon content tracking improvement, debottlenecking for full-range feedstock compositions, operating loads and severity changes; and corporate manager, technical and operating staff on-the-job training simulators."))
    b.append(p("<b>Strategy.</b>"))
    b.append(p("<b>Information knowledge base development.</b> This system has been developed out of the past 12 years’ daily US, Asian and European Wall Street Journals, IMF and NPRA data; daily global crude oil, olefin and refining product prices. market newsletter, e-commerce data; corporate/plant entire operating history (full-range feeds and loads, operating severity); extensive literature and patent search for FCC/HOC/DCC reactors catalytic; kinetics mechanism and design; and operators’ and technical staffs’ operating expertise and market forces psychology as the knowledge base."))
    b.append(p("<b>OSA simulation models development.</b> Applying the latest economic, kinetics theory, artificial intelligence, fuzzy logic, neural net and chaos theory-based expert systems, these systems simulate global central banks’ monetary policy impact on daily global economy, financial markets, oils, refining products and petrochemicals prices; full-range crude oil compositions, operating load and severity change impact on refinery reactor yields for various licensors’ designs, with average error below 1.5%. Features include:"))
    b.append(p("• Proactive strategic investment risk OSA for global credit, interest rates, currency exchange rates, profit margin, stocks, financial derivatives, and investment risk simulation and control"))
    b.append(p("• Supply chain logistics OSA predict global crude oil, gas, fuel oil and feedstock prices, forecasts and procurement, and inventory strategy"))
    b.append(p("• Strategic marketing, CRM OSA: Profit creation for global refining products, olefin competitive pricing, forecasts, and marketing and sales strategy"))
    b.append(p("• Human resource OSA: Corporate board finance marketing, and supply chain managers proactive decision analysis on-the-job training"))
    b.append(p("• Process optimization OSA: Predictive control of full-range severity, gas oil, heavy oils, FCC, DCC for octane upgrading, riser reactor yields and regenerator catalyst activity and carbon content, maximize product recovery and minimize energy and wastes."))
    b.append(p("<b>Operations management implementation.</b> OSA program manager, Dr. Warren Huang, will conduct an HDS system restructuring operations review and goal setting, and implement cost reduction OSA team programs."))
    b.append(p("<b>Economics.</b> Up to one billion US dollars saving without staff reduction or hardware investment in one-year OSA program."))
    b.append(p("<b>Commercial installations.</b> Several global refinery applied, 80 executive process optimization workshops offered to refinery managers and hundreds of investment workshops for banks, securities, CEOs, CFOs, investors, etc."))
    b.append(p("<b>References.</b> All by Dr. Warren Huang, OSA:"))
    b.append(refs([
        "“Improve process by OSA,” “Improve naphtha crackers operations,” and 12-paper series in Hydrocarbon Processing, Oil &amp; Gas Journal, 1979–1983;",
        "“Goal, Mission Performance Oriented Design/Operations Simulations Analysis Predictive Control Maximize Refinery-Olefin Productivity, Flexibility,” AIChE 1983 Diamond Jubilee, 1990 Orlando, 1999 Dallas, AIChE annual meeting;",
        "World Congress II, III, IV, Canada, Tokyo, Germany, 1983, 1986, 1991, Singapore, Beijing, Antwerp, 1989, 1991, 1992,1995, 1999;",
        "“Monetary Policy Impact on Global Financial Crisis, Commodities, Financial Derivatives, Stock Prices,” Washington, DC, Taipei, Bangkok, London, Rome, Barcelona, Macao, Chicago, Los Angeles, 1998–2001;",
        "Supply chain strategy maximizes oil, gas, chemicals profits conference workshops, Singapore, April 26–27, 2001, and many others to 2005.",
    ]))
    b.append(p("<b>Licensor.</b> OSA Int’l Operations Analysis."))
    b.append(p("<b>FCCU/ROC/DCC, continued</b>"))

    return "".join(b)
