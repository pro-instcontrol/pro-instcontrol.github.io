# -*- coding: utf-8 -*-
"""ABOK Unit 20 — Topic 20, Process Safety and Safety Instrumented Systems.

Prose writer A: sections 20.1 through 20.4 in Vietnamese and English. The
integration shell supplies the h2/h3, topic highlights, sections 20.5-20.8,
the author bio, source note and copyright. Printed spellings such as
“cookbook”, “dumb”, “smart”, “go” mode, MTBFsp, PFD, RRF and SA are retained
in the English body; ampersands in headings are escaped.
"""
from abok_common import h4, p, ul, ol, eq, fig
import abokfig20 as F
import abok_tbl201 as T


def body_vi():
    b = []

    b.append(h4("20.1 Giới thiệu", "20.1 Introduction"))
    b.append(p("Các nhà máy quy trình sản xuất những sản phẩm mà xã hội ngày "
               "nay cần dùng. Tuy nhiên, vận hành các nhà máy này luôn kèm "
               "theo một mức độ rủi ro nào đó. Dù không có khái niệm rủi ro "
               "bằng không, một mục tiêu là thiết kế quy trình sao cho rủi "
               "ro được giữ ở mức thấp nhất trong thực tế. Điều đó có nghĩa "
               "là chúng ta cần có khả năng đánh giá và xếp hạng rủi ro để "
               "đưa ra quyết định về các phương án thiết kế và chi phí nhằm "
               "kiểm soát rủi ro."))
    b.append(p("Hệ thống an toàn bằng thiết bị đo (safety instrumented "
               "systems — SIS) là một trong những phương tiện duy trì an toàn "
               "cho nhà máy quy trình. Các hệ thống này giám sát nhà máy để "
               "phát hiện điều kiện có thể mất an toàn và đưa thiết bị hoặc "
               "quy trình về trạng thái an toàn khi vượt quá những điều kiện "
               "quy định. Các tiêu chuẩn về SIS hiện nay dựa trên hiệu năng "
               "(performance-based), chứ không mang tính quy định cứng nhắc "
               "(prescriptive). Nói cách khác, chúng không bắt buộc công "
               "nghệ cụ thể, mức dự phòng, chu kỳ thử nghiệm hay logic của "
               "hệ thống. Về cơ bản, các tiêu chuẩn nêu rằng “mức độ rủi ro "
               "càng cao thì hệ thống an toàn cần để kiểm soát rủi ro đó "
               "càng tốt.”"))
    b.append(p("Có nhiều phương pháp đánh giá rủi ro, cũng như nhiều phương "
               "pháp đối chiếu rủi ro với hiệu năng yêu cầu của hệ thống an "
               "toàn. Thiết kế tổng thể của các hệ thống an toàn bằng thiết "
               "bị đo không phải là vấn đề đơn giản, trực tiếp. Toàn bộ "
               "kiến thức và kỹ năng kỹ thuật cần thiết thường vượt quá khả "
               "năng của bất kỳ một cá nhân nào. Cần có sự hiểu biết về quy "
               "trình, vận hành, thiết bị đo, hệ thống điều khiển và phân "
               "tích mối nguy. Vì vậy thường cần sự phối hợp của một nhóm "
               "đa ngành."))
    b.append(p("Kinh nghiệm cho thấy cần một quá trình thiết kế chi tiết, có "
               "hệ thống, có phương pháp và được ghi chép đầy đủ. Quá trình "
               "này bắt đầu bằng rà soát an toàn quy trình, triển khai các "
               "lớp an toàn khác, phân tích có hệ thống, cùng với tài liệu "
               "và quy trình chi tiết. Các bước này được mô tả trong nhiều "
               "quy định, tiêu chuẩn, hướng dẫn và thực hành được khuyến "
               "nghị. Tập hợp các bước đó được gọi là vòng đời thiết kế an "
               "toàn. Ý định là để lại một chuỗi hồ sơ có thể kiểm toán "
               "được (documented, auditable trail) và bảo đảm không có hạng "
               "mục nào bị bỏ sót hay rơi vào các kẽ hở không tránh khỏi "
               "trong mọi tổ chức."))
    b.append(p("Nhìn lại thì dễ: ai cũng có tầm nhìn 20/20 sau khi đã biết "
               "kết quả (hindsight). Nhưng nhìn về phía trước (foresight) "
               "lại khó hơn nhiều, và đó là điều cần thiết với các hệ thống "
               "lớn, rủi ro cao ngày nay. Chúng ta đơn giản là không thiết "
               "kế được các nhà máy hóa dầu lớn bằng cách thử và sai; rủi ro "
               "quá lớn để học theo cách đó. Chúng ta phải cố gắng ngăn ngừa "
               "một số tai nạn, dù khả năng xảy ra có nhỏ đến đâu và dù "
               "chúng chưa từng xảy ra. Đó chính là chủ đề của an toàn hệ "
               "thống."))

    b.append(h4("20.2 Vòng đời thiết kế hệ thống an toàn bằng thiết bị đo",
                "20.2 Safety Instrumented System Design Life Cycle"))
    b.append(p("Các hệ thống an toàn bằng thiết bị đo đòi hỏi một quá trình "
               "thiết kế có phương pháp để tránh các yếu tố quan trọng bị "
               "rơi qua kẽ hở. Hình 20-1 cho thấy các bước của vòng đời như "
               "được mô tả trong tiêu chuẩn ANSI/ISA-84.00.01-2004 Parts "
               "1-3 (IEC 61511-1 through 3 Mod) - Functional Safety: Safety "
               "Instrumented Systems for the Process Industry Sector. Đây "
               "chỉ nên được coi là một ví dụ; các tài liệu ngành khác có "
               "thể trình bày vòng đời với những biến thể riêng, và một công "
               "ty có thể xây dựng biến thể của mình dựa trên yêu cầu đặc "
               "thù."))
    b.append(fig(1, F.fig_f201()))
    b.append(p("Sẽ có người phàn nàn rằng thực hiện toàn bộ các bước của vòng "
               "đời—cũng như mọi công việc nhằm giảm rủi ro—sẽ làm tăng chi "
               "phí tổng thể và giảm năng suất. Tuy nhiên, một nghiên cứu "
               "chuyên sâu do một nhóm gồm các hiệp hội kỹ thuật lớn, 20 "
               "ngành công nghiệp và 60 nhóm sản phẩm thực hiện, với tổng "
               "mức độ phơi nhiễm trên 50 tỷ giờ, đã kết luận rằng sản xuất "
               "tăng lên khi an toàn được cải thiện. Tại Hoa Kỳ, OSHA "
               "(Occupational Safety and Health Administration) ghi nhận "
               "rằng kể từ khi áp dụng quy định quản lý an toàn quy trình "
               "(29 CFR 1910.119), số tai nạn đã giảm trên 20% và các công "
               "ty báo cáo năng suất cao hơn."))

    b.append(h4("20.2.1 Phân tích mối nguy và rủi ro",
                "20.2.1 Hazard &amp; Risk Analysis"))
    b.append(p("Một mục tiêu của thiết kế nhà máy quy trình là có một cơ sở "
               "an toàn ngay từ bản chất. Trevor Kletz, một trong những trụ "
               "cột của cộng đồng an toàn quy trình, đã nhiều lần nói: "
               "“What you don’t have, can’t leak.” Thiết kế quy trình tốt "
               "có thể loại bỏ nhiều mối nguy, chẳng hạn như tồn trữ không "
               "cần thiết các sản phẩm trung gian hay dùng xúc tác an toàn "
               "hơn."))
    b.append(p("Một trong những bước đầu tiên khi thiết kế hệ thống an toàn "
               "là hình thành sự hiểu biết về các mối nguy và rủi ro liên "
               "quan đến quy trình."))
    b.append(p("Phân tích mối nguy gồm việc xác định các mối nguy và sự kiện "
               "nguy hiểm. Có nhiều kỹ thuật có thể dùng, ví dụ HAZOP "
               "(HAZard and OPerability study — nghiên cứu mối nguy và khả "
               "năng vận hành), what-if, cây lỗi (fault tree), danh mục kiểm "
               "tra (checklist), v.v. Các kỹ thuật như danh mục kiểm tra hữu "
               "ích cho những quy trình đã được biết rõ và có nhiều kinh "
               "nghiệm tích lũy; kinh nghiệm đó có thể được cô đọng thành "
               "danh mục các hạng mục cần xem xét trong giai đoạn thiết kế. "
               "Những kỹ thuật khác như HAZOP hay what-if lại hữu ích hơn "
               "cho quy trình ít dữ liệu tích lũy. Chúng tiếp cận có hệ "
               "thống hơn và thường đòi hỏi một nhóm đa ngành, rà soát chi "
               "tiết bản vẽ thiết kế và đặt một chuỗi câu hỏi nhằm gợi ra "
               "các vấn đề tiềm ẩn cùng nguyên nhân có thể gây ra chúng—ví "
               "dụ: điều gì sẽ xảy ra nếu lưu lượng quá cao, quá thấp hoặc "
               "chảy ngược? Điều gì có thể gây ra tình trạng đó?"))
    b.append(p("Đánh giá rủi ro gồm việc xếp hạng rủi ro của các sự kiện "
               "nguy hiểm đã được xác định. Rủi ro là hàm của tần suất hay "
               "xác suất xảy ra sự kiện và mức độ nghiêm trọng hay hậu quả "
               "của sự kiện đó. Rủi ro có thể ảnh hưởng đến nhân sự, sản "
               "xuất, thiết bị vốn, môi trường, hình ảnh công ty, v.v."))
    b.append(p("Đánh giá rủi ro có thể mang tính định tính hoặc định lượng. "
               "Đánh giá định tính xếp hạng rủi ro chủ quan từ thấp đến cao. "
               "Đánh giá định lượng cố gắng gán các yếu tố số cho rủi ro, "
               "chẳng hạn tỷ lệ tử vong hay tai nạn, quy mô thực tế của một "
               "lần rò rỉ, v.v. Những nghiên cứu này không chỉ là trách "
               "nhiệm riêng của kỹ sư thiết bị đo hay hệ thống điều khiển; "
               "rõ ràng cần nhiều ngành khác như an toàn, vận hành, bảo trì, "
               "công nghệ quy trình, thiết kế cơ khí và điện."))

    b.append(h4("20.2.2 Phân bổ chức năng an toàn cho các lớp bảo vệ",
                "20.2.2 Allocation of Safety Functions to Protective Layers"))
    b.append(p("Hình 20-2 cho thấy ví dụ về nhiều lớp bảo vệ độc lập có thể "
               "được dùng trong một nhà máy. Nhiều tiêu chuẩn ngành bắt "
               "buộc hoặc khuyến khích mạnh mẽ rằng hệ thống an toàn phải "
               "hoàn toàn tách biệt và độc lập với hệ thống điều khiển. Mỗi "
               "lớp góp phần giảm mức rủi ro tổng thể. Các lớp bên trong "
               "giúp ngăn sự kiện nguy hiểm (ví dụ nổ do quá áp) xảy ra, và "
               "được gọi là lớp bảo vệ (protection layers); các lớp bên "
               "ngoài được dùng để giảm nhẹ hậu quả sau khi sự kiện đã xảy "
               "ra, và được gọi là lớp giảm nhẹ (mitigation layers)."))
    b.append(fig(2, F.fig_f202()))
    b.append(p("Xét ví dụ rủi ro một vụ nổ nghiêm trọng xảy ra một lần mỗi "
               "năm nếu không có lớp an toàn nào. Mục tiêu an toàn của công "
               "ty (tức mức rủi ro chấp nhận được) cho sự kiện này là "
               "1/10.000 mỗi năm. (Việc xác lập những mục tiêu như vậy là "
               "một đề tài lớn, nằm ngoài phạm vi chương này.) Hệ thống "
               "điều khiển quy trình cơ bản (BPCS) giữ các biến quy trình "
               "trong giới hạn an toàn nên cung cấp một mức bảo vệ. Tiêu "
               "chuẩn nêu rằng không nên đòi BPCS giảm rủi ro quá 10 lần. "
               "Nếu có cảnh báo tách biệt với hệ thống điều khiển và người "
               "vận hành có đủ thời gian phản ứng cùng quy trình thao tác rõ "
               "ràng, có thể giả định yếu tố giảm rủi ro là 10 cho người "
               "vận hành. Nếu van xả áp cũng ngăn được tình trạng quá áp, tỷ lệ "
               "hỏng và chu kỳ thử nghiệm có thể dùng để tính yếu tố giảm "
               "rủi ro của chúng (cũng là đề tài lớn nằm ngoài phạm vi chương "
               "này); ở đây giả định yếu tố đó là 100. Khi không có hệ thống "
               "an toàn bằng thiết bị đo, mức rủi ro tổng thể là:"))
    b.append(eq("1 / year × 1 / 10 × 1 / 10 × 1 / 100 = 1 / 10,000"))
    b.append(p("Như vậy, ví dụ trên chưa đạt mục tiêu rủi ro 1/10.000 của "
               "công ty khi thiếu hệ thống an toàn. Tuy nhiên, chỉ cần thêm "
               "một hệ thống an toàn bảo đảm mức giảm rủi ro ít nhất là 10 "
               "là đạt được mục tiêu. Theo Bảng 20-1, mức đó thuộc phạm vi "
               "SIL (Safety Integrity Level) 1. Đây là một ví dụ về LOPA "
               "(Layer Of Protection Analysis — phân tích lớp bảo vệ), một "
               "trong một số kỹ thuật dùng để xác định hiệu năng yêu cầu của "
               "hệ thống an toàn."))
    b.append(p("Hình 20-3 biểu diễn trực quan mức giảm rủi ro mà mỗi lớp "
               "cung cấp. Đường thẳng đứng bên phải biểu thị mức rủi ro vốn "
               "có của quy trình, được xác định từ cuộc rà soát an toàn; "
               "đường thẳng đứng bên trái biểu thị mức rủi ro có thể chấp "
               "nhận được. Nêm thu hẹp dần biểu thị quy trình, còn các mũi "
               "tên chỉ sang trái tương ứng với BPCS, cảnh báo, SIS, bảo vệ "
               "cơ khí (Mech) và các biện pháp khác (Other)."))
    b.append(fig(3, F.fig_f203()))
    b.append(p("Nếu mối nguy có thể được ngăn ngừa hoặc giảm nhẹ bằng biện "
               "pháp khác thay vì bằng thiết bị đo—vốn phức tạp, tốn kém, "
               "cần bảo trì và dễ hỏng—thì càng tốt. Ví dụ, một bờ đê là "
               "thiết bị đơn giản và đáng tin cậy, có thể dễ dàng chứa một "
               "lần tràn chất lỏng. KISS (Keep It Simple, Stupid) nên là "
               "nguyên tắc bao trùm."))
    b.append(p("Với mọi chức năng an toàn được giao cho thiết bị đo (tức "
               "chức năng an toàn bằng thiết bị đo), cần xác định mức hiệu "
               "năng yêu cầu. Tiêu chuẩn gọi đó là Mức toàn vẹn an toàn "
               "(Safety Integrity Level — SIL). Đây vẫn là bước khó đối với "
               "nhiều tổ chức. Cần lưu ý rằng SIL không phải là thước đo "
               "trực tiếp rủi ro của quy trình, mà là thước đo hiệu năng "
               "của hệ thống an toàn cần thiết để kiểm soát các rủi ro đã "
               "xác định ở mức có thể chấp nhận. Tiêu chuẩn mô tả nhiều kỹ "
               "thuật xác định mức toàn vẹn an toàn; không nên tóm tắt thêm "
               "ở đây ngoài ví dụ LOPA ngắn gọn nêu trên."))
    b.append(p("Các bảng trong tiêu chuẩn sau đó liệt kê yêu cầu hiệu năng "
               "cho từng mức toàn vẹn. Bảng 20-1 nêu yêu cầu hiệu năng cho "
               "hệ thống chế độ yêu cầu thấp (low demand), phổ biến nhất "
               "trong ngành công nghiệp quy trình."))
    b.append(T.sil("vi"))
    b.append(p("Bảng này cho thấy tiêu chuẩn hướng theo hiệu năng chứ không "
               "mang tính quy định cứng nhắc, tức là không bắt buộc công "
               "nghệ, mức dự phòng hay chu kỳ thử nghiệm cụ thể."))

    b.append(h4("20.2.3 Xây dựng đặc tả yêu cầu an toàn",
                "20.2.3 Develop Safety Requirements Specification"))
    b.append(p("Bước tiếp theo là xây dựng đặc tả yêu cầu an toàn (safety "
               "requirements specification — SRS). Bước này ghi chép yêu "
               "cầu về I/O (Input and Output — tín hiệu vào và ra), logic "
               "chức năng và SIL của từng chức năng an toàn. Nội dung này "
               "đương nhiên thay đổi theo từng hệ thống; không thể đưa ra "
               "một khuyến nghị chung áp dụng cho mọi trường hợp."))
    b.append(p("Một ví dụ đơn giản có thể là: “Nếu cảm biến nhiệt độ TT2301 "
               "vượt quá 410 độ, đóng các van XV5301 và XV5302. Chức năng "
               "này phải đáp ứng trong vòng ba giây và cần đạt SIL 2.” Nếu "
               "lo ngại về các lần cắt ngang không mong muốn (nuisance "
               "trips), nên liệt kê thêm yêu cầu về độ tin cậy. Nhiều hệ "
               "thống khác nhau có thể đáp ứng SIL 2 nhưng hiệu năng cắt "
               "ngang không mong muốn lại khác nhau. Xét đến chi phí do "
               "thời gian dừng sản xuất cũng như các vấn đề an toàn, đây "
               "có thể là một vấn đề quan trọng. Ngoài ra, cần đưa vào tất "
               "cả các trạng thái vận hành của quy trình, từ khởi động đến "
               "dừng máy và cả bảo trì; có thể phát hiện một số điều kiện "
               "logic xung đột nhau ở các chế độ vận hành khác nhau."))
    b.append(p("Hệ thống sẽ được lập trình và thử nghiệm theo logic được "
               "xác định tại bước này. Nếu xảy ra sai sót ở đây, sai sót đó "
               "sẽ lan sang toàn bộ phần thiết kế còn lại. Dù hệ thống có "
               "dự phòng đến đâu hay được thử nghiệm thủ công thường xuyên "
               "đến đâu, nó vẫn không hoạt động đúng khi cần. Những lỗi này "
               "được gọi là lỗi hệ thống (systematic) hoặc lỗi chức năng "
               "(functional)."))

    b.append(h4("20.2.4 Thiết kế và kỹ thuật SIS",
                "20.2.4 SIS Design &amp; Engineering"))
    b.append(p("Mọi thiết kế ý niệm đề xuất (tức phương án triển khai đề "
               "xuất) cần được phân tích để xem có đáp ứng yêu cầu chức năng "
               "và hiệu năng hay không. Trước hết cần chọn công nghệ, cấu "
               "hình, chu kỳ thử nghiệm, v.v.; điều này áp dụng cho cả "
               "thiết bị hiện trường lẫn hộp logic. Các yếu tố cần xét gồm "
               "quy mô tổng thể, ngân sách, mức phức tạp, tốc độ đáp ứng, "
               "yêu cầu truyền thông, yêu cầu giao tiếp, cách thức thực "
               "hiện bỏ qua (bypass), thử nghiệm, v.v. Sau đó có thể thực "
               "hiện một phân tích định lượng đơn giản để xem phương án có "
               "đáp ứng yêu cầu hiệu năng hay không. Ý định là đánh giá hệ "
               "thống trước khi chỉ định giải pháp. Cũng như nên thực hiện "
               "HAZOP trước khi xây nhà máy thay vì sau đó, nên phân tích hệ "
               "thống an toàn đề xuất trước khi chỉ định, chế tạo và lắp "
               "đặt. Lý do của cả hai đều đơn giản: sửa thiết kế trên giấy "
               "rẻ hơn, nhanh hơn và dễ hơn."))
    b.append(p("Thiết kế chi tiết gồm việc lập tài liệu và chế tạo hệ thống. "
               "Khi đã chọn phương án, hệ thống phải được kỹ thuật hóa và "
               "xây dựng theo các quy trình nghiêm ngặt và thận trọng. Đây "
               "là phương pháp thực tế duy nhất chúng ta biết để ngăn lỗi "
               "thiết kế và lỗi triển khai. Quá trình đòi hỏi tài liệu đầy "
               "đủ, đóng vai trò là chuỗi hồ sơ có thể kiểm toán để người "
               "khác thực hiện kiểm chứng độc lập. Rất khó để tự phát hiện "
               "lỗi của chính mình."))
    b.append(p("Sau khi hệ thống được chế tạo, phần cứng và phần mềm nên "
               "được thử nghiệm đầy đủ tại cơ sở của đơn vị tích hợp. Mọi "
               "thay đổi cần thiết sẽ dễ thực hiện tại nhà máy hơn là tại "
               "công trường lắp đặt."))

    b.append(h4("20.2.5 Lắp đặt, chạy thử và xác nhận",
                "20.2.5 Installation, Commissioning and Validation"))
    b.append(p("Điều quan trọng là bảo đảm hệ thống được lắp đặt và đưa vào "
               "vận hành theo yêu cầu thiết kế và đáp ứng đặc tả yêu cầu an "
               "toàn. Toàn bộ hệ thống phải được kiểm tra, lần này gồm cả "
               "thiết bị hiện trường. Cần có tài liệu chi tiết về lắp đặt, "
               "chạy thử và thử nghiệm, nêu rõ từng quy trình cần thực "
               "hiện. Các lần kiểm tra hoàn tất phải được ký xác nhận bằng "
               "văn bản, chứng minh rằng từng chức năng đã được kiểm tra và "
               "đạt qua tất cả các phép thử."))

    b.append(h4("20.2.6 Vận hành và bảo trì",
                "20.2.6 Operations and Maintenance"))
    b.append(p("Không phải lỗi nào cũng tự bộc lộ. Vì vậy, mọi hệ thống an "
               "toàn bằng thiết bị đo phải được thử nghiệm và bảo trì định "
               "kỳ để bảo đảm hệ thống đáp ứng đúng khi có yêu cầu tác động "
               "thực tế. Tần suất kiểm tra và thử nghiệm đã được xác định từ "
               "trước trong vòng đời. Mọi lần thử nghiệm đều phải được ghi "
               "chép. Điều này cho phép một cuộc kiểm toán xác định liệu "
               "các giả định ban đầu trong thiết kế (ví dụ tỷ lệ hỏng, chế "
               "độ hỏng, chu kỳ thử nghiệm, v.v.) có còn đúng dựa trên kinh "
               "nghiệm thực tế hay không."))

    b.append(h4("20.2.7 Sửa đổi", "20.2.7 Modifications"))
    b.append(p("Khi điều kiện quy trình thay đổi, có thể cần sửa đổi hệ "
               "thống an toàn. Mọi thay đổi đề xuất đều phải quay lại giai "
               "đoạn thích hợp của vòng đời để rà soát tác động của thay "
               "đổi. Một thay đổi bị một người coi là nhỏ có thể lại gây "
               "tác động lớn cho toàn bộ quy trình. Điều đó chỉ có thể xác "
               "định nếu thay đổi được ghi chép và được một nhóm có trình độ "
               "rà soát kỹ lưỡng. Kinh nghiệm quá khứ cho thấy nhiều tai nạn "
               "đã xảy ra vì thiếu sự rà soát này. Các thay đổi được thực "
               "hiện phải được thử nghiệm kỹ lưỡng."))

    b.append(h4("20.2.8 Ngừng hoạt động", "20.2.8 Decommissioning"))
    b.append(p("Ngừng hoạt động một hệ thống đòi hỏi rà soát để bảo đảm việc "
               "đưa hệ thống ra khỏi vận hành sẽ không ảnh hưởng đến quy "
               "trình hay bất kỳ thiết bị lân cận nào. Trong suốt quá trình "
               "ngừng hoạt động phải có biện pháp bảo vệ nhân sự, thiết "
               "bị và môi trường."))

    b.append(h4("20.3 Công nghệ hệ thống", "20.3 System Technologies"))

    b.append(h4("20.3.1 Hệ thống logic", "20.3.1 Logic Systems"))
    b.append(p("Có nhiều công nghệ có thể dùng trong hệ thống an toàn: khí "
               "nén (pneumatic), relay cơ điện (electromechanical relays), "
               "mạch thể rắn (solid state) và PLC (programmable logic "
               "controllers). Không có hệ thống nào là “tốt nhất” nói chung; "
               "mỗi loại đều có ưu và nhược điểm. Quyết định chọn hệ thống "
               "phù hợp cho một ứng dụng phụ thuộc vào nhiều yếu tố như ngân "
               "sách, quy mô, mức rủi ro, tính linh hoạt, bảo trì, yêu cầu "
               "giao tiếp và truyền thông, an ninh, v.v."))
    b.append(p("Hệ thống khí nén phù hợp nhất cho các ứng dụng nhỏ, nơi coi "
               "trọng tính đơn giản, an toàn nội tại (intrinsic safety) và "
               "việc thiếu nguồn điện."))
    b.append(p("Hệ thống relay khá đơn giản, tương đối rẻ khi mua, không bị "
               "ảnh hưởng bởi hầu hết các dạng nhiễu EMI/RFI và có thể chế "
               "tạo cho nhiều dải điện áp khác nhau. Nhìn chung chúng không "
               "tích hợp giao tiếp hay truyền thông. Thay đổi logic đòi thay "
               "đổi tài liệu bằng thủ công. Nói chung hệ thống relay thường "
               "chỉ dùng cho các ứng dụng tương đối nhỏ."))
    b.append(p("Cũng có các hệ thống thể rắn (hardwired systems that do not "
               "incorporate software). Một số hệ thống trong số đó được chế "
               "tạo riêng cho các ứng dụng an toàn và có các tính năng thử "
               "nghiệm, bỏ qua (bypass) và truyền thông. Thay đổi logic vẫn "
               "đòi thay đổi tài liệu bằng thủ công. Nhiều người đã giảm "
               "ưa chuộng các hệ thống này vì chi phí cao, đồng thời các hệ "
               "thống dựa trên phần mềm đã được chấp nhận rộng rãi."))
    b.append(p("Các hệ thống dựa trên phần mềm, thường là PLC công nghiệp, "
               "mang lại tính linh hoạt của phần mềm, tự lập tài liệu, truyền "
               "thông và giao diện ở mức cao hơn. Tiếc thay, nhiều hệ thống "
               "đa dụng không được thiết kế riêng cho an toàn và không có "
               "các tính năng cần cho các ứng dụng quan trọng hơn (chẳng hạn "
               "tự chẩn đoán hiệu quả). Tuy nhiên, một số hệ thống chuyên "
               "biệt đơn, kép và ba lần (single, dual and triplicated) được "
               "phát triển cho các ứng dụng quan trọng hơn và đã được thiết "
               "lập vững chắc trong ngành công nghiệp quy trình. Chúng có "
               "chẩn đoán phong phú và các sơ đồ dự phòng tốt hơn, thường "
               "được gọi là “Safety PLCs”."))

    b.append(h4("20.3.2 Thiết bị hiện trường", "20.3.2 Field Devices"))
    b.append(p("Trong ngành công nghiệp quy trình, lỗi phần cứng xảy ra "
               "nhiều hơn ở thiết bị ngoại vi—tức thiết bị đo/bộ phát và van "
               "điều khiển—so với bản thân hệ thống logic. Vì vậy độ tin cậy "
               "tổng thể của một hệ thống điều khiển máy tính có thể không "
               "khác biệt đáng kể so với hệ thống relay dây cứng hay hệ "
               "thống thể rắn thông thường."))
    b.append(p("Cảm biến (sensors) được dùng để đo các biến quy trình như "
               "nhiệt độ, áp suất, lưu lượng, mức, v.v. Chúng có thể là công "
               "tắc khí nén hoặc điện đơn giản đổi trạng thái khi đạt đến "
               "điểm đặt, hoặc là bộ phát tương tự khí nén/điện cho đầu ra "
               "thay đổi theo cường độ hay mức của biến quy trình."))
    b.append(p("Cảm biến, như mọi thiết bị khác, có thể hỏng theo nhiều "
               "cách. Chúng có thể gây cắt ngang không mong muốn (tức phản "
               "ứng dù tín hiệu đầu vào không đổi), hoặc không phản ứng với "
               "một thay đổi thực tế của điều kiện đầu vào. Đây là hai chế "
               "độ hỏng được quan tâm nhiều nhất đối với hệ thống an toàn, "
               "nhưng còn có các chế độ khác như rò rỉ, đầu ra sai lệch "
               "liên tục, phản ứng ở mức không đúng, v.v."))
    b.append(p("Hầu hết hệ thống an toàn được thiết kế an toàn khi mất điện "
               "(fail-safe). Thường điều đó nghĩa là khi mất nguồn, hệ thống "
               "đưa quy trình về trạng thái an toàn, và thường là dừng sản "
               "xuất. Cũng nên tránh cắt ngang không mong muốn vì lý do an "
               "toàn, do các thao tác khởi động và dừng máy thường gắn với "
               "mức rủi ro cao nhất. Cần cân nhắc cách cảm biến phải phản "
               "ứng để đạt được trạng thái fail-safe."))
    b.append(p("Phần tử cuối (final elements) thường có tỷ lệ hỏng cao nhất "
               "trong hệ thống. Chúng là thiết bị cơ khí và phải chịu điều "
               "kiện quy trình khắc nghiệt. Van ngắt an toàn còn gặp bất "
               "lợi là thường mở và không được tác động trong thời gian dài, "
               "trừ lúc thử nghiệm. Một trong những chế độ hỏng phổ biến "
               "nhất là van bị kẹt hay đông cứng tại chỗ. Van nên về trạng "
               "thái an toàn khi mất điện, thường bằng cách dùng bộ truyền "
               "động lò xo (spring-loaded actuator)."))
    b.append(p("Van điện từ (solenoids) là một trong những linh kiện quan "
               "trọng nhất của phần tử cuối. Cần dùng van điện từ công "
               "nghiệp chất lượng tốt. Van phải chịu được nhiệt độ cao, kể "
               "cả nhiệt do chính cuộn dây sinh ra. Nhìn chung độ tin cậy "
               "của van điện từ rất thấp; một trong những lỗi thường gặp "
               "nhất là cuộn dây cháy, gây cắt ngang giả."))

    b.append(h4("20.4 Phân tích hệ thống", "20.4 System Analysis"))
    b.append(p("Cái gì phù hợp cho SIL 1, cho SIL 2 và cho SIL 3? (SIL 4 hiện "
               "được định nghĩa trong phiên bản 2004 của ANSI/ISA-84.00.01, "
               "nhưng người dùng được chuyển sang IEC 61508, vì các hệ "
               "thống như vậy nên cực kỳ hiếm trong ngành công nghiệp quy "
               "trình.) Công nghệ nào, mức dự phòng nào, chu kỳ thử nghiệm "
               "thủ công nào và còn thiết bị hiện trường thì sao—tất cả "
               "đều là câu hỏi cần được trả lời. Mọi thứ không hiển nhiên "
               "như vẻ ngoài của nó. Hệ thống kép không phải lúc nào cũng "
               "tốt hơn hệ thống đơn, và hệ thống ba lần không phải lúc "
               "nào cũng tốt hơn hệ thống kép."))
    b.append(p("Chúng ta không thiết kế nhà máy điện hạt nhân hay máy bay "
               "bằng cảm giác hay trực giác. Với tư cách kỹ sư, chúng ta phải "
               "dựa trên các đánh giá định lượng làm cơ sở cho phán đoán. "
               "Phân tích định lượng có thể không chính xác và không hoàn "
               "hảo, nhưng vẫn là một bài tập có giá trị vì những lý do "
               "sau:"))
    b.append(ul([
        "Nó cung cấp dấu hiệu sớm về khả năng đáp ứng yêu cầu thiết kế của "
        "hệ thống.",
        "Nó cho phép xác định mắt xích yếu nhất của hệ thống (và sửa nó, nếu "
        "cần).",
    ]))
    b.append(p("Để dự báo hiệu năng của một hệ thống, cần có dữ liệu hiệu "
               "năng của mọi linh kiện. Thông tin có thể lấy từ hồ sơ của "
               "người sử dụng, hồ sơ của nhà cung cấp, các dự báo theo cách "
               "quân đội và các cơ sở dữ liệu thương mại trong các ngành "
               "khác nhau."))
    b.append(p("Khi mô hình hóa hiệu năng của hệ thống an toàn, cần xét đến "
               "hai chế độ hỏng:"))
    b.append(ul([
        "Hỏng an toàn (safe failures) gây cắt ngang không mong muốn và mất "
        "sản xuất. Các thuật ngữ thường dùng để mô tả chế độ hiệu năng này "
        "là MTBFsp (Mean Time Between Failure, spurious) và tỷ lệ cắt ngang "
        "không mong muốn.",
        "Hỏng nguy hiểm (dangerous failures) tạo ra lỗi ẩn, khiến hệ thống "
        "không phản ứng khi cần. Các thuật ngữ thường dùng để định lượng "
        "hiệu năng trong chế độ này là PFD (Probability of Failure on "
        "Demand), RRF (Risk Reduction Factor, bằng 1/PFD) và SA (Safety "
        "Availability, bằng 1-PFD).",
    ]))
    b.append(p("Cần lưu ý rằng mức toàn vẹn an toàn chỉ đề cập đến hiệu năng "
               "nguy hiểm của hệ thống. Không có mối liên hệ nào giữa hiệu "
               "năng an toàn và hiệu năng nguy hiểm. Một hệ thống SIL 4 có "
               "thể cắt ngang không mong muốn mỗi tháng, cũng như một hệ "
               "thống SIL 1 có thể cắt ngang một lần trong 20 năm. Biết hiệu "
               "năng ở chế độ này không cho biết gì về hiệu năng ở chế độ "
               "kia."))
    b.append(p("Có nhiều kỹ thuật mô hình hóa được dùng để phân tích và dự "
               "báo hiệu năng của hệ thống an toàn. Báo cáo kỹ thuật của ISA "
               "ISA-TR84.00.02-2002 - Parts 1-5, Safety Instrumented "
               "Functions (SIF) Safety Integrity Level (SIL) Evaluation "
               "Techniques Package, trình bày tổng quan về sơ đồ khối độ "
               "tin cậy (reliability block diagrams), cây lỗi (fault trees) "
               "và mô hình Markov. Mỗi phương pháp có ưu và nhược riêng. "
               "Không phương pháp nào “đúng” hay “sai” hơn phương pháp nào; "
               "tất cả đều là sự đơn giản hóa và có thể tính đến những yếu "
               "tố khác nhau. Với các kỹ thuật này, người ta có thể mô hình "
               "hóa các công nghệ, mức dự phòng, chu kỳ thử nghiệm và cấu "
               "hình thiết bị hiện trường khác nhau. Có thể mô hình hệ "
               "thống bằng máy tính tay, hoặc xây dựng bảng tính hay chương "
               "trình độc lập để tự động hóa và đơn giản hóa công việc."))
    b.append(p("Bảng 20-2 là một ví dụ về “cookbook” mà người ta có thể xây "
               "dựng bằng bất kỳ kỹ thuật mô hình hóa nào."))
    b.append(T.recommendations("vi"))
    b.append(ol([
        "Giả định các hệ thống logic riêng biệt cho các ứng dụng an toàn. "
        "Chức năng an toàn không được thực hiện duy nhất trong BPCS (Basic "
        "Process Control System).",
        "Giả định một cảm biến và hai phần tử cuối. Các thiết bị hiện trường "
        "được giả định có MTBF (Mean Time Between Failure) ở cả hai chế độ "
        "hỏng (an toàn và nguy hiểm) là 50 năm.",
        "Các bộ phát đơn (không dự phòng) được giả định có 30% chẩn đoán; "
        "các bộ phát dự phòng có >95% chẩn đoán.",
        "“Transmitters with comparison” nghĩa là so sánh bộ phát điều khiển "
        "với bộ phát an toàn và giả định 90% chẩn đoán.",
        "Van “dumb” không có tự chẩn đoán; van “smart” (ví dụ van tự động "
        "dịch chuyển một phần) được giả định có 80% chẩn đoán.",
        "Khi xét hệ thống logic thể rắn, chỉ nên xem xét các hệ thống thể "
        "rắn được chế tạo đặc biệt cho ứng dụng an toàn. Các hệ thống này "
        "hoặc vốn an toàn khi mất điện (như relay), hoặc có chẩn đoán nội "
        "bộ rất rộng.",
        "PLC đa dụng không phù hợp cho ứng dụng vượt quá SIL 1. Chúng không "
        "có mức chẩn đoán đủ hiệu quả để đáp ứng yêu cầu hiệu năng cao hơn. "
        "Hãy liên hệ với nhà cung cấp để biết thêm chi tiết.",
        "Giả định thử nghiệm thủ công một năm một lần cho mọi thiết bị. "
        "(Thử nghiệm thường xuyên hơn sẽ mang lại mức hiệu năng an toàn cao "
        "hơn.)",
        "Giả định cấu hình dự phòng là 1oo2 hoặc 2oo3. [Ghi chú của biên tập "
        "viên: “1oo2” là cách nói theo tiêu chuẩn ISA để chỉ “one out of "
        "two” (một trong hai); “1oo2” nghĩa là có hai thiết bị cùng đưa ra "
        "quyết định và cả hai đều phải ở chế độ “go” trước khi có thể tạo ra "
        "đầu ra. Tương đương điện của 1oo2 là hai công tắc mắc nối tiếp và "
        "nối với một tải.] Cấu hình 1oo2 an toàn hơn, nhưng đổi lại có "
        "nhiều lần cắt ngang không mong muốn hơn. Cấu hình 2oo2 kém an toàn "
        "hơn cấu hình đơn và chỉ nên dùng nếu có thể chứng minh bằng tài "
        "liệu là chúng đáp ứng yêu cầu an toàn tổng thể.",
        "Bảng trên không phân loại hiệu năng cắt ngang không mong muốn của "
        "bất kỳ hệ thống nào.",
    ]))
    b.append(p("Những bảng như vậy, về bản chất, là sự đơn giản hóa quá mức. "
               "Không thể thể hiện tác động của mọi đặc điểm thiết kế (tỷ lệ "
               "hỏng, phân chia chế độ hỏng, mức chẩn đoán, số lượng, chu kỳ "
               "thử nghiệm thủ công, hệ số nguyên nhân chung, v.v.) trong "
               "một bảng duy nhất. Người dùng được khuyến khích tự thực "
               "hiện phân tích để biện minh cho quyết định thiết kế của "
               "mình. Bảng trên chỉ nên được coi là một ví dụ, dựa trên các "
               "giả định đã nêu trong các ghi chú."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("20.1 Introduction", "20.1 Introduction"))
    b.append(p("Process plants produce products needed in today’s society. "
               "The drawback of such plants is their operation involves some "
               "risk. While there is no such thing as zero risk, one goal is "
               "to design the process to keep the risk to as low a level as "
               "practical. This means we need to be able to evaluate and rank "
               "risk in order to make decisions on various design and cost "
               "options to control it."))
    b.append(p("Safety instrumented systems (SIS) are one means of "
               "maintaining the safety of process plants. These systems "
               "monitor a plant for potentially unsafe conditions and bring "
               "the equipment or the process to a safe state if certain "
               "conditions are violated. Today’s safety instrumented system "
               "standards are performance-based, not prescriptive. In other "
               "words, they do not mandate technologies, levels of "
               "redundancy, test intervals, or system logic. Essentially "
               "they state “the greater the level of risk, the better the "
               "safety systems needed to control it.”"))
    b.append(p("There are a variety of methods of evaluating risk. There are "
               "also a variety of methods of equating risk to the performance "
               "required of a safety system. The overall design of safety "
               "instrumented systems is not a simple, straightforward matter. "
               "The total engineering knowledge and skills required are often "
               "beyond that of any single person. An understanding is "
               "required of the process, operations, instrumentation, control "
               "systems, and hazard analysis. This typically calls for the "
               "interaction of a multi-disciplined team."))
    b.append(p("Experience has shown a detailed, systematic, methodical, well "
               "documented design process is necessary in the design of "
               "safety instrumented systems. This starts with a safety review "
               "of the process, implementation of other safety layers, and "
               "systematic analysis, as well as detailed documentation and "
               "procedures. These steps are described in various regulations, "
               "standards, guidelines and recommended practices. The steps "
               "are referred to as the safety design life cycle. The intent "
               "is to leave a documented, auditable trail and make sure that "
               "nothing is neglected or falls between the inevitable cracks "
               "within every organization."))
    b.append(p("Hindsight is easy. Everyone always has 20/20 hindsight. "
               "Foresight, however, is a bit more difficult. Foresight is "
               "required with today’s large, high risk systems. We simply "
               "can’t afford to design large petrochemical plants by trial "
               "and error. The risks are too great to learn that way. We have "
               "to try and prevent certain accidents, no matter how remote "
               "the possibility, even if they have never yet happened. This "
               "is the subject of system safety."))

    b.append(h4("20.2 Safety Instrumented System Design Life Cycle",
                "20.2 Safety Instrumented System Design Life Cycle"))
    b.append(p("Safety instrumented systems require a methodical design "
               "process to prevent important items from falling through "
               "cracks. Figure 20-1 shows the life cycle steps as described "
               "in the ANSI/ISA-84.00.01-2004 Parts 1-3 (IEC 61511-1 through "
               "3 Mod) - Functional Safety: Safety Instrumented Systems for "
               "the Process Industry Sector standards. This should be "
               "considered one example only. There are variations of the "
               "life cycle presented in other industry documents. A company "
               "may wish to develop its own variation of the life cycle based "
               "on its unique requirements."))
    b.append(fig(1, F.fig_f201()))
    b.append(p("Some will complain that performing all of the steps in the "
               "life cycle, like all other tasks designed to lower risk, will "
               "increase overall costs and result in lower productivity. One "
               "in-depth study conducted by a group including major "
               "engineering societies, 20 industries, and 60 product groups "
               "with a combined exposure of over 50 billion hours, concluded "
               "that production increased as safety increased. In the U.S., "
               "OSHA (Occupational Safety and Health Administration) "
               "documented that, since the adoption of their process safety "
               "management regulation (29 CFR 1910.119), the number of "
               "accidents has decreased over 20%, and companies are reporting "
               "their productivity is higher."))

    b.append(h4("20.2.1 Hazard &amp; Risk Analysis",
                "20.2.1 Hazard &amp; Risk Analysis"))
    b.append(p("One of the goals of process plant design is to have a facility "
               "that is inherently safe. Trevor Kletz, one of the pillars of "
               "the process safety community, has said many times, “What you "
               "don’t have, can’t leak.” Hopefully the design of the process "
               "can eliminate many of the hazards, such as unnecessary "
               "storage of intermediate products, use of safer catalysts, "
               "etc."))
    b.append(p("One of the first steps in designing a safety system is "
               "developing an understanding of the hazards and risks "
               "associated with the process."))
    b.append(p("Hazard analysis consists of identifying the hazards and "
               "hazardous events. There are numerous techniques that can be "
               "used (e.g., HAZOP – HAZard and OPerability study, what-if, "
               "fault tree, checklist, etc.). Techniques such as checklists "
               "are useful for well-known processes where there is a large "
               "amount of accumulated knowledge. The accumulated knowledge "
               "can be condensed in a checklist of items that needs to be "
               "considered during the design phase. Other techniques, such as "
               "HAZOP or what-if, are more useful for processes that have "
               "less accumulated knowledge. These techniques are more "
               "systematic in their approach and typically require a "
               "multi-disciplined team. They typically require detailed "
               "review of design drawings and asking a series of questions "
               "intended to stimulate the team into thinking about potential "
               "problems, and what might cause them. For example, what if the "
               "flow is too high, too low, reverse, etc.? What might cause "
               "such a condition?"))
    b.append(p("Risk assessment consists of ranking the risk of the hazardous "
               "events that have been identified in the hazard analysis. Risk "
               "is a function of the frequency, or probability, of an event, "
               "and the severity or consequences of the event. Risks may "
               "impact personnel, production, capital equipment, the "
               "environment, company image, etc."))
    b.append(p("Risk assessment can either be qualitative or quantitative. "
               "Qualitative assessments subjectively rank the risks from low "
               "to high. Quantitative assessments attempt to assign numerical "
               "factors to the risk, such as death or accident rates, actual "
               "size of a release, etc. These studies are not the sole "
               "responsibility of the instrument or control system engineer. "
               "There are obviously a number of other disciplines required to "
               "perform these assessments, such as safety, operations, "
               "maintenance, process, mechanical design, electrical, etc."))

    b.append(h4("20.2.2 Allocation of Safety Functions to Protective Layers",
                "20.2.2 Allocation of Safety Functions to Protective Layers"))
    b.append(p("Figure 20-2 shows an example of multiple independent "
               "protection layers that may be used in a plant. Various "
               "industry standards either mandate or strongly suggest that "
               "safety systems be completely separate and independent from "
               "control systems. Each layer helps reduce the overall level of "
               "risk. The inner layers help prevent a hazardous event (e.g., "
               "an explosion due to an over pressure condition) from ever "
               "occurring and are referred to as protection layers. The outer "
               "layers are used to lessen the consequences of a hazardous "
               "event once it has already occurred, and are referred to as "
               "mitigation layers."))
    b.append(fig(2, F.fig_f202()))
    b.append(p("Let’s consider an example of the risk of a serious explosion "
               "to be once per year, assuming no safety layers were in place. "
               "Let’s also assume our corporate safety target (i.e., the "
               "tolerable level of risk) for such an event is 1/10,000 per "
               "year. (Determining such targets is a significant subject all "
               "unto itself and is beyond the scope of this chapter.) The "
               "basic process control system (BPCS) maintains process "
               "variables within safe boundaries and therefore provides a "
               "level of protection. Standards state that one should not "
               "claim more than a risk reduction factor of 10 for the BPCS. "
               "If there are alarms separate from the control system, and "
               "assuming the operators have enough time to respond and have "
               "procedures to follow, one might assume a risk reduction "
               "factor of 10 for the operators. If relief valves could also "
               "prevent the overpressure condition, failure rates and test "
               "intervals could be used to calculate their risk reduction "
               "factor (also a significant subject all unto itself and "
               "beyond the scope of this chapter). Let’s assume a risk "
               "reduction factor of 100 for the relief valves. Without a "
               "safety instrumented system, the level of overall risk is:"))
    b.append(eq("1 / year × 1 / 10 × 1 / 10 × 1 / 100 = 1 / 10,000"))
    b.append(p("Without a safety system, the example above does not meet the "
               "corporate risk target of 1/10,000. However, adding a safety "
               "system that provides a level of risk reduction of at least 10 "
               "will result in meeting the corporate risk target. As shown in "
               "Table 20-1 below, this falls into the SIL (Safety Integrity "
               "Level) 1 range. This is an example of LOPA (Layer Of "
               "Protection Analysis), which is one of several techniques for "
               "determining the performance required of a safety system."))
    b.append(p("Figure 20-3 is a graphical way of representing the risk "
               "reduction that each layer provides. The vertical line on the "
               "right side of the figure represents the level of risk "
               "inherent in the process. This would be determined from the "
               "safety review. The vertical line on the left side is the "
               "tolerable risk level. The tapering wedge represents the "
               "process, and the arrows pointing to the left correspond to "
               "BPCS, alarms, SIS, mechanical protection (Mech), and other "
               "means (Other)."))
    b.append(fig(3, F.fig_f203()))
    b.append(p("If the risks associated with a hazardous event can be "
               "prevented or mitigated with something other than "
               "instrumentation—which is complex, expensive, requires "
               "maintenance, and is prone to failure—so much the better. For "
               "example, a dike is a simple and reliable device that can "
               "easily contain a liquid spill. KISS (Keep It Simple, Stupid) "
               "should be an overriding theme."))
    b.append(p("For all safety functions assigned to instrumentation (i.e., "
               "safety instrumented functions), the level of performance "
               "required needs to be determined. The standards refer to this "
               "as Safety Integrity Level (SIL). This continues to be a "
               "difficult step for many organizations. Note that SIL is not "
               "directly a measure of process risk, but rather a measure of "
               "the safety system performance required in order to control "
               "the risks identified earlier to an acceptable level. The "
               "standards describe a variety of techniques on how safety "
               "integrity levels can be determined. This text will not "
               "attempt to summarize that material beyond the brief LOPA "
               "example given above."))
    b.append(p("Tables in the standards then show the performance requirements "
               "for each integrity level. Table 20-1 lists the performance "
               "requirements for “low demand” mode systems, which are most "
               "common in the process industries."))
    b.append(T.sil("en"))
    b.append(p("This shows how the standards are performance-oriented and not "
               "prescriptive (i.e., they do not mandate technologies, levels "
               "of redundancy, or test intervals)."))

    b.append(h4("20.2.3 Develop Safety Requirements Specification",
                "20.2.3 Develop Safety Requirements Specification"))
    b.append(p("The next step consists of developing the safety requirements "
               "specification. This consists of documenting the I/O (Input "
               "and Output) requirements, functional logic, and the SIL of "
               "each safety function. This will naturally vary for each "
               "system. There is no general, across-the-board recommendation "
               "that can be made."))
    b.append(p("One simple example might be: “If temperature sensor TT2301 "
               "exceeds 410 degrees, then close valves XV5301 and XV5302. "
               "This function must respond within three seconds and needs to "
               "meet SIL 2.” It may also be beneficial to list reliability "
               "requirements if nuisance trips are a concern. For example, "
               "many different systems may be designed to meet SIL 2 "
               "requirements, but each will have different nuisance trip "
               "performance. Considering the costs associated with lost "
               "production downtime, as well as safety concerns, this may be "
               "an important issue. Also, one should include all operating "
               "conditions of the process, from start-up through shutdown, as "
               "well as maintenance. One may find that certain logic "
               "conditions conflict during different operating modes of the "
               "process."))
    b.append(p("The system will be programmed and tested according to the "
               "logic determined during this step. If an error is made here, "
               "it will carry through for the rest of the design. It won’t "
               "matter how redundant or how often the system is manually "
               "tested. It simply won’t work properly when required. These "
               "are referred to as systematic or functional failures."))

    b.append(h4("20.2.4 SIS Design &amp; Engineering",
                "20.2.4 SIS Design &amp; Engineering"))
    b.append(p("Any proposed conceptual design (i.e., a proposed "
               "implementation) needs to be analyzed to see if it meets the "
               "functional and performance requirements. One needs to "
               "initially select a technology, configuration, test interval, "
               "etc. This pertains to the field devices as well as the logic "
               "box. Factors to consider are overall size, budget, "
               "complexity, speed of response, communication requirements, "
               "interface requirements, method of implementing bypasses, "
               "testing, etc. One can then perform a simple quantitative "
               "analysis to see if the proposed system meets the performance "
               "requirements. The intent is to evaluate the system before "
               "one specifies the solution. Just as it’s better to perform a "
               "HAZOP before you build the plant rather than afterwards, "
               "it’s better to analyze the proposed safety system before you "
               "specify, build, and install it. The reason for both is "
               "simple. It’s cheaper, faster, and easier to redesign on "
               "paper."))
    b.append(p("Detail design involves the actual documentation and "
               "fabrication of the system. Once a design has been chosen, the "
               "system must be engineered and built following strict and "
               "conservative procedures. This is the only realistic method "
               "we know of for preventing design and implementation errors. "
               "The process requires thorough documentation which serves as "
               "an auditable trail that someone else may follow for "
               "independent verification purposes. It’s difficult to catch "
               "one’s own mistakes."))
    b.append(p("After the system is constructed, the hardware and software "
               "should be fully tested at the integrator’s facility. Any "
               "changes that may be required will be easier to implement at "
               "the factory rather than the installation site."))

    b.append(h4("20.2.5 Installation, Commissioning and Validation",
                "20.2.5 Installation, Commissioning and Validation"))
    b.append(p("It is important to ensure the system is installed and started "
               "up according to the design requirements, and it performs per "
               "the safety requirements specification. The entire system "
               "must be checked, this time including the field devices. "
               "There should be detailed installation, commissioning, and "
               "testing documents outlining each procedure to be carried "
               "out. Completed checks should be signed off in writing "
               "documenting that each and every function has been checked "
               "and has satisfactorily passed all tests."))

    b.append(h4("20.2.6 Operations and Maintenance",
                "20.2.6 Operations and Maintenance"))
    b.append(p("Not all faults are self-revealing. Therefore, every safety "
               "instrumented system must be periodically tested and "
               "maintained. This is necessary to make certain the system "
               "will respond properly to an actual demand. The frequency of "
               "inspection and testing will have been determined earlier in "
               "the life cycle. All testing must be documented. This will "
               "enable an audit to determine if the initial assumptions made "
               "during the design (e.g., failure rates, failure modes, test "
               "intervals, etc.) are valid based on actual experience."))

    b.append(h4("20.2.7 Modifications", "20.2.7 Modifications"))
    b.append(p("As process conditions change, it may be necessary to make "
               "modifications to the safety system. All proposed changes "
               "require returning to the appropriate phase of the life cycle "
               "in order to review the impact of the change. A change that "
               "may be considered minor by one individual may actually have "
               "a major impact to the overall process. This can only be "
               "determined if the change is documented and thoroughly "
               "reviewed by a qualified team. Hindsight has shown that many "
               "accidents have been caused by this lack of review. Changes "
               "that are made must be thoroughly tested."))

    b.append(h4("20.2.8 Decommissioning", "20.2.8 Decommissioning"))
    b.append(p("Decommissioning a system entails a review to make sure "
               "removing the system from service will not impact the process "
               "or any other surrounding units. Means must be available "
               "during the decommissioning process to protect the personnel, "
               "equipment, and the environment."))

    b.append(h4("20.3 System Technologies", "20.3 System Technologies"))

    b.append(h4("20.3.1 Logic Systems", "20.3.1 Logic Systems"))
    b.append(p("There are a number of technologies available for use in "
               "safety systems—pneumatic, electromechanical relays, solid "
               "state, and PLCs (programmable logic controllers). There is no "
               "one overall “best” system, each has advantages and "
               "disadvantages. The decision over which system may be best "
               "suited for an application will depend on many factors, such "
               "as budget, size, level of risk, flexibility, maintenance, "
               "interface and communication requirements, security, etc."))
    b.append(p("Pneumatic systems are most suitable for small applications "
               "where there are concerns over simplicity, intrinsic safety, "
               "and lack of available electrical power."))
    b.append(p("Relay systems are fairly simple, relatively inexpensive to "
               "purchase, immune to most forms of EMI/RFI interference, and "
               "can be built for many different voltage ranges. They "
               "generally do not incorporate any form of interface or "
               "communications. Changes to logic require manually changing "
               "documentation. In general, relay systems are usually only "
               "used for relatively small applications."))
    b.append(p("Solid state systems (hardwired systems that do not incorporate "
               "software) are also available. Several of these systems were "
               "built specifically for safety applications and include "
               "features for testing, bypasses and communications. Logic "
               "changes still require manually changing documentation. These "
               "systems have fallen out of favor with many due to their high "
               "cost, along with the acceptance of software-based systems."))
    b.append(p("Software-based systems, generally industrial PLCs, offer "
               "software flexibility, self-documentation, communications, "
               "and higher level interfaces. Unfortunately, many general "
               "purpose systems were not designed specifically for safety "
               "and do not offer features required for more critical "
               "applications (such as effective self-diagnostics). However, "
               "certain specialized single, dual and triplicated systems "
               "were developed for more critical applications and have "
               "become firmly established in the process industries. These "
               "systems offer extensive diagnostics and better redundancy "
               "schemes and are often referred to as “Safety PLCs.”"))

    b.append(h4("20.3.2 Field Devices", "20.3.2 Field Devices"))
    b.append(p("In the process industries, more hardware faults occur in the "
               "peripheral equipment—that is, the measuring "
               "instruments/transmitters and the control valves—than in the "
               "logic system itself. The overall reliability of a computerized "
               "control system may therefore not be significantly different "
               "than a conventional hard-wired relay or solid-state system."))
    b.append(p("Sensors are used to measure process variables, such as "
               "temperature, pressure, flow, level, etc. They may consist of "
               "simple pneumatic or electric switches which change state "
               "when a setpoint is reached, or they may contain pneumatic or "
               "electric analog transmitters which give a variable output in "
               "relation to the strength or level of the process variable."))
    b.append(p("Sensors, like any other device, may fail in a number of "
               "different ways. They may cause nuisance trips (i.e., respond "
               "without any change of input signal). They may also fail to "
               "respond to an actual change of input condition. While these "
               "are the two failure modes of most concern for safety systems, "
               "there are additional failure modes as well, such as leaking, "
               "erratic output, responding at an incorrect level, etc."))
    b.append(p("Most safety systems are designed to be fail-safe. This "
               "usually means that, when power is lost, the safety system "
               "makes the process revert to a safe state, which usually means "
               "stopping production. (Nuisance trips should be avoided for "
               "safety reasons as well, since startup and shutdown operations "
               "are usually associated with the highest levels of risk.) "
               "Thought must be given to how the sensors should respond in "
               "order to be fail-safe."))
    b.append(p("Final elements generally have the highest failure rates of "
               "any component in the system. They are mechanical devices and "
               "subject to harsh process conditions. Safety shutoff valves "
               "also suffer from the fact that they are usually open and not "
               "activated for long periods of time, except for testing. One "
               "of the most common failure modes is a valve that is stuck, or "
               "frozen in place. Valves should be fail-safe upon loss of "
               "power, which usually entails the use of a spring loaded "
               "actuator."))
    b.append(p("Solenoids are one of the most critical components of final "
               "elements. It is important to use a good industrial grade "
               "solenoid valve. The valve must be able to withstand high "
               "temperatures, including the heat generated by the coil "
               "itself. In general, the reliability of solenoids is very low. "
               "One of the most common failures is a coil burning out, which "
               "causes a false trip."))

    b.append(h4("20.4 System Analysis", "20.4 System Analysis"))
    b.append(p("What is suitable for SIL 1, for SIL 2, and SIL 3? (SIL 4 is "
               "now defined in the 2004 version of ANSI/ISA-84.00.01, but "
               "users are referred to IEC 61508, as such systems should be "
               "extremely rare in the process industry.) Which technology, "
               "what level of redundancy, what manual test interval, and "
               "what about the field devices are all questions that need to "
               "be answered. Things are not as intuitively obvious as they "
               "may seem. Dual is not always better than simplex, and triple "
               "is not always better than dual."))
    b.append(p("We do not design nuclear power plants or aircraft by gut feel "
               "or intuition. As engineers, we must rely on quantitative "
               "evaluations as the basis for our judgments. Quantitative "
               "analyses may be imprecise and imperfect, but it nevertheless "
               "is a valuable exercise for the following reasons:"))
    b.append(ul([
        "It provides an early indication of a system’s potential to meet the "
        "design requirements.",
        "It enables one to determine the weak link in the system (and fix it, "
        "if necessary).",
    ]))
    b.append(p("In order to predict the performance of a system, one needs "
               "performance data of all the components. Information is "
               "available from user records, vendor records, military style "
               "predictions, and commercially available data bases in "
               "different industries."))
    b.append(p("When modeling the performance of a safety system, one needs "
               "to consider two failure modes:"))
    b.append(ul([
        "Safe failures result in nuisance trips and lost production. Common "
        "terms used to describe this mode of performance are MTBFsp (Mean "
        "Time Between Failure, spurious) and nuisance trip rate.",
        "Dangerous failures result in hidden failures where the system will "
        "not respond when required. Common terms used to quantify "
        "performance in this mode are PFD (Probability of Failure on Demand), "
        "RRF (Risk Reduction Factor, which is 1/PFD), and SA (Safety "
        "Availability, which is 1-PFD).",
    ]))
    b.append(p("Note that safety integrity levels only refer to dangerous "
               "system performance. There is no relationship between safe and "
               "dangerous system performance. A SIL 4 system may produce a "
               "nuisance trip every month, just as a SIL 1 system may produce "
               "a nuisance trip once in 20 years. Knowing the performance in "
               "one mode tells you nothing about the performance in the "
               "other."))
    b.append(p("There are a number of modeling techniques used to analyze "
               "and predict safety system performance. The ISA technical "
               "report ISA-TR84.00.02-2002 - Parts 1-5, Safety Instrumented "
               "Functions (SIF) Safety Integrity Level (SIL) Evaluation "
               "Techniques Package provides an overview of reliability block "
               "diagrams, fault trees, and Markov models. Each method has "
               "its pros and cons. No method is more “right” or “wrong” than "
               "any other. They are all simplifications and can account for "
               "different factors. Using such techniques, one can model "
               "different technologies, levels of redundancy, test intervals, "
               "and field device configurations. One can model systems using "
               "a hand calculator, or develop spreadsheets or stand-alone "
               "programs to automate and simplify the task."))
    b.append(p("Table 20-2 is an example of a “cookbook” that one could "
               "develop using any of the modeling techniques."))
    b.append(T.recommendations("en"))
    b.append(ol([
        "Separate logic systems are assumed for safety applications. Safety "
        "functions should not be performed solely within the BPCS (Basic "
        "Process Control System).",
        "One sensor and two final elements are assumed. Field devices are "
        "assumed to have an MTBF (Mean Time Between Failure) in both failure "
        "modes (safe and dangerous) of 50 years.",
        "Simplex (non-redundant) transmitters are assumed to have 30% "
        "diagnostics, redundant transmitters >95%.",
        "“Transmitters with comparison” means comparing the control "
        "transmitter with the safety transmitter and assuming 90% "
        "diagnostics.",
        "“Dumb” valves offer no self-diagnostics, “smart” valves (e.g., "
        "automated partial stroking valves) are assumed to offer 80% "
        "diagnostics.",
        "When considering solid state logic systems, only solid state systems "
        "specifically built for safety applications should be considered. "
        "These systems are either inherently fail-safe (like relays) or "
        "offer extensive self-diagnostics.",
        "General purpose PLCs are not appropriate beyond SIL 1 applications. "
        "They do not offer effective enough diagnostic levels to meet the "
        "higher performance requirements. Check with your vendors for "
        "further details.",
        "One-year manual testing is assumed for all devices. (More frequent "
        "testing would offer higher levels of safety performance.)",
        "Redundant configurations are assumed to be either 1oo2 or 2oo3. "
        "[Editor’s note: “1oo2” is ISA Standards speak for “one out of two”; "
        "“1oo2” means there are two devices making the decision and they "
        "both must be in a “go” mode before an output can be achieved. The "
        "electrical equivalent of 1oo2 is two switches wired in series and "
        "connected to a load.] 1oo2 configurations are safe, at the expense "
        "of more nuisance trips. 2oo2 configurations are less safe than "
        "simplex and should only be used if it can be documented that they "
        "meet the overall safety requirements.",
        "The above table does not categorize the nuisance trip performance "
        "of any of the systems.",
    ]))
    b.append(p("Such tables are, by their very nature, oversimplifications. "
               "It is not possible to show the impact of all design features "
               "(failure rates, failure mode splits, diagnostic levels, "
               "quantities, manual test intervals, common cause factors, "
               "etc.) in a single table. Users are urged to perform their own "
               "analysis in order to justify their design decisions. The "
               "above table should be considered an example only, based on "
               "the assumptions listed in the notes."))

    return "".join(b)
