# -*- coding: utf-8 -*-
"""ABOK Unit 36 - Project Management and Execution.

Prose writer A: sections 36.1 through 36.2.6 in Vietnamese and English.
Figure 36-1 follows the success-triangle paragraph of 36.2; Figure 36-2
follows the time/cost-driven explanation of 36.2.1; Table 36-1 follows the
0-4 rating scale and the 1/3 discussion of 36.2.1. Footnotes 1-3 are
rendered at their prose points. The integration shell supplies the later
sections, the highlights, the author bio, the source note and the
copyright line.
"""
from abok_common import h4, p, ul, note, fig, table
import abokfig36a as F
import abok_tbl361 as T


def body_vi():
    b = []

    b.append(h4("36.1 Giới thiệu", "36.1 Introduction"))
    b.append(p("<b>Dự án:</b> Dự án là một hoạt động tạm thời nhằm tạo ra một "
               "sản phẩm hoặc dịch vụ. Các dự án tạm thời có điểm bắt đầu và "
               "điểm kết thúc xác định. Các dự án thường bao gồm một chuỗi "
               "nhiệm vụ với các điểm bắt đầu và kết thúc rõ ràng. Những "
               "điểm này bị giới hạn bởi thời gian, nguồn lực và kết quả "
               "cuối cùng.<sup>1</sup>"))
    b.append(note("<b>1.</b> Cockrell, Gerald W., Practical Project Management: "
                  "Learning to Manage the Professional (ISA, 2001), p. 2."))
    b.append(p("Một dự án kỹ thuật là phương tiện để đạt được mục đích, với "
               "một mục tiêu cụ thể. Để một dự án như vậy tồn tại, phải có "
               "một nhu cầu được nhận thức và kỳ vọng rằng nhu cầu đó có thể "
               "được đáp ứng với mức đầu tư hợp lý. Chủ đầu tư phải cân nhắc "
               "rủi ro so với phần thưởng và kết luận rằng dự án đáng giá. "
               "Việc đưa ra đánh giá rủi ro/phần thưởng đó đôi khi thiên về "
               "nghệ thuật hơn là khoa học. Mọi dự án — đặc biệt là dự án tự "
               "động hóa — đều có một mức độ rủi ro nhất định."))
    b.append(p("<i>Tất cả các phi công đôi khi đều mạo hiểm, nhưng biết — "
               "chứ không phải đoán — về những gì bạn có thể mạo hiểm thường "
               "là điểm khác biệt then chốt giữa việc thoát được chuyện đó "
               "và việc khoan một lỗ sâu năm mươi feet xuống Mẹ Trái Đất.</i>"))
    b.append(p("<i>—Chuck Yeager, 1985<sup>2</sup></i>"))
    b.append(note("<b>2.</b> Yeager, General Chuck and Leo Janos, Yeager: An "
                  "Autobiography (Bantam Books, 1985), p. 84."))
    b.append(p("Hơn hầu hết các nỗ lực khác, hậu quả của việc xử lý sai rủi ro "
               "trong một dự án tự động hóa có thể mang tính thảm khốc. Ngoài "
               "các hệ quả kinh tế của một ước tính kém — vốn đã đủ tệ — rủi "
               "ro tiềm ẩn đối với người vận hành và công chúng nói chung có "
               "thể rất lớn. Do đó, cần có một quá trình được thiết kế chu "
               "đáo gồm đánh giá sơ bộ, lập kế hoạch ngắn hạn và dài hạn, "
               "cùng với kiểm soát dự án. Việc đánh giá này bắt đầu bằng sự "
               "hiểu biết thấu đáo về các vấn đề. Cũng như Đại tướng Yeager, "
               "chìa khóa là biết, chứ không phải đoán."))
    b.append(p("Quản lý dự án tốt bắt đầu từ người quản lý dự án (PM). Một số "
               "phẩm chất của một PM giỏi là gì? Một PM giỏi sẽ:"))
    b.append(ul([
        "Hiểu rõ ai là khách hàng thực sự của mình và nắm bắt thấu đáo các "
        "lực lượng thúc đẩy khách hàng/chủ đầu tư (người chấp nhận rủi ro) "
        "quyết định đầu tư ngay từ đầu.",
        "Là người biện hộ cho khách hàng khi làm việc trong tổ chức của chính "
        "mình và là người biện hộ cho tổ chức của mình khi làm việc với khách "
        "hàng. PM phải, hơn bất kỳ ai khác trong nhóm dự án, sống với một "
        "chân trong mỗi phe.",
        "Có kiến thức liên quan đến các kỹ thuật quản lý dự án và các thách "
        "thức công nghệ, hậu cần và giao tiếp cá nhân mà mình phải đối mặt.",
        "Đảm bảo rằng mỗi thành viên trong nhóm dự án đều có hiểu biết thấu "
        "đáo về các vấn đề.",
        "Liên tục theo dõi tiến độ dự án, đo lường theo các thông số đã "
        "thỏa thuận.",
    ]))
    b.append(p("Dù bạn là người quản lý dự án hay thành viên nhóm dự án, sự "
               "hiểu biết thấu đáo về các nguyên lý và khái niệm được thảo "
               "luận ở đây sẽ mở rộng con đường dẫn đến thành công của bạn. "
               "Các chủ đề chính sau được thảo luận trong chương này:"))
    b.append(ul([
        "<i>Hợp đồng – Một số loại dự án phổ biến nhất là gì?</i>",
        "<i>Vòng đời dự án – Trật tự thông thường của mọi việc là gì?</i>",
        "<i>Công cụ quản lý dự án – Trong hộp công cụ của người quản lý dự "
        "án có gì (tức là các biện pháp kiểm soát dự án)?</i>",
        "<i>Thực thi dự án – Một số kỹ thuật chính để quản lý một dự án đang "
        "diễn ra là gì?</i>",
    ]))

    b.append(h4("36.2 Hợp đồng", "36.2 Contracts"))
    b.append(p("Mỗi thành viên trong nhóm dự án xác định thành công từ góc "
               "nhìn riêng của mình, nhìn qua lăng kính của các thông số dự "
               "án. Từ quan điểm của khách hàng, thành công đạt được khi "
               "kết quả mong muốn đạt được trong khung thời gian đã định "
               "và/hoặc trong ngân sách đã phân bổ. Đây có thể là cách hiểu "
               "rộng hơn so với nhà cung cấp dịch vụ, người cũng quan tâm "
               "đến việc kiếm lợi nhuận. Một dự án thực sự thành công là dự "
               "án mà cả khách hàng lẫn nhà cung cấp dịch vụ đều hài lòng "
               "với kết quả. Để điều đó xảy ra, cần tạo ra một vùng thành "
               "công lớn nhất có thể (xem Hình 36-1)."))
    b.append(p("Một “tam giác thành công” được hình thành tại điểm mà hàng "
               "hóa bàn giao đáp ứng được kỳ vọng về chi phí và chất lượng "
               "của khách hàng, đồng thời vẫn cho phép nhà cung cấp dịch vụ "
               "có lợi nhuận hợp lý và duy trì danh tiếng về công việc chất "
               "lượng tốt. Việc duy trì trong vùng thoải mái này đôi khi "
               "hơi khó khăn, và việc hiểu rõ “vật lý” liên quan thực sự "
               "giúp ích rất nhiều. Vật lý của một dự án được xác định bởi "
               "các ràng buộc của nó."))
    b.append(fig(1, F.fig_f3601()))

    b.append(h4("36.2.1 Ràng buộc", "36.2.1 Constraints"))
    b.append(p("Thời gian và nguồn lực là hai thông số áp đặt giới hạn lên "
               "quá trình thiết kế (xem Hình 36-2). Thời gian, liên quan đến "
               "một dự án, có thể mang nghĩa là thời lượng (thời gian lịch) "
               "hoặc cường độ (giờ lao động). Thuật ngữ <i>theo thời gian</i> "
               "trong ngữ cảnh này ngụ ý dự án bị ràng buộc bởi lịch; thuật "
               "ngữ <i>theo chi phí</i> ngụ ý dự án bị ràng buộc bởi chi phí. "
               "Chi phí được tính bằng cách tìm chi phí vật tư rồi đo mức "
               "cường độ trên mỗi đơn vị thời gian dự án (tính bằng giờ "
               "công) cần thiết để thiết kế và xây dựng."))
    b.append(fig(2, F.fig_f3602()))
    b.append(p("Mối quan hệ giữa khách hàng và kỹ sư hoặc nhà thầu cần được "
               "xác định rõ ràng. Nếu một nhà cung cấp đưa ra báo giá, thì "
               "nhà cung cấp đó bị ràng buộc bởi báo giá và phải cung cấp "
               "vật tư hoặc dịch vụ với giá được nêu trong báo giá. Khái "
               "niệm tương tự áp dụng cho nhà cung cấp dịch vụ tự động hóa "
               "(người bán). Với tư cách là người bán, việc nộp đề xuất cấu "
               "thành việc bắt đầu quá trình ký kết hợp đồng. Nếu khách "
               "hàng (người mua) chấp nhận đề xuất, người bán bị ràng buộc "
               "về mặt pháp lý phải thực hiện theo hợp đồng, và người mua "
               "bị ràng buộc về mặt pháp lý phải tuân thủ nó. Sau đây là "
               "một số loại hợp đồng phổ biến nhất:"))
    b.append(ul([
        "“Cost-Plus”",
        "“Time and Material” (also, “Time and Material, Not-to-Exceed”)",
        "“Lump Sum” or “Fixed-Fee”",
        "“Turnkey”",
        "“Hybrid”",
    ]))
    b.append(p("Mỗi loại hợp đồng tạo ra một sự cân bằng khác nhau giữa rủi "
               "ro/phần thưởng cho mỗi bên tham gia, như được nêu trong phần "
               "bình luận sau."))
    b.append(p("Bảng 36-1 (dưới đây) mô tả các yếu tố rủi ro/phần thưởng tương "
               "đối của một số loại hợp đồng phổ biến nhất. Mỗi loại hợp "
               "đồng được phân tích theo ràng buộc của dự án và được xếp "
               "hạng theo thang điểm 0 – 4 như sau:"))
    b.append(p("0: Không có<br/>1: Tối thiểu<br/>2: Trung bình<br/>3: Tối đa"))
    b.append(p("Do đó, tỷ lệ rủi ro/phần thưởng là 1/3 cho thấy điều kiện có "
               "rủi ro tối thiểu, với phần thưởng tối đa… một trạng thái rất "
               "đáng mong muốn, thực sự, đối với bên liên quan."))
    b.append(T.risk_reward("vi"))
    b.append(p("Các phần bình luận sau thảo luận chi tiết từng loại hợp đồng "
               "chính này:"))

    b.append(h4("36.2.2 Cost-Plus (CP)", "36.2.2 Cost-Plus (CP)"))
    b.append(p("Một hợp đồng cost-plus đảm bảo lợi nhuận cho người bán. Đổi "
               "lại, người mua có thể duy trì quyền kiểm soát đối với nội "
               "dung dự án và phương pháp thực hiện của người bán. Các thông "
               "số do hợp đồng xác định là đơn giá — chứ không phải giá dự "
               "án. Đơn giá có thể được áp dụng cho mức lương theo giờ của "
               "từng nhân viên, hoặc cho các mức giá thương thảo dựa trên "
               "phân loại nhân viên (ví dụ: kỹ sư, lập trình viên, nhà thiết "
               "kế, nhân viên văn phòng, v.v.). Các đơn giá này có giá trị "
               "trong suốt vòng đời của hợp đồng, hợp đồng có thể kéo dài "
               "trong tương lai cho đến khi phạm vi công việc được đáp ứng. "
               "Đối với người bán, điều này đảm bảo mức lợi nhuận tối thiểu "
               "đã được thương thảo bất kể ràng buộc của dự án (Lợi nhuận: "
               "không rủi ro, phần thưởng tối thiểu). Nếu người bán hoàn "
               "thành công việc dưới ngân sách, người mua được hưởng lợi "
               "bất ngờ. Nhưng nếu người bán vượt ngân sách, người mua phải "
               "trả. Tuy nhiên, nếu người bán bị ràng buộc bởi tiến độ, thì "
               "có thể thiết lập một dạng kiểm soát ngân sách để giảm nhẹ "
               "tỷ lệ rủi ro/phần thưởng."))
    b.append(p("Tham khảo Bảng 36-1: Nếu ràng buộc là nội dung, người bán cuối "
               "cùng sẽ nhận được những gì mình muốn (Chất lượng: 0, không "
               "rủi ro), nhưng với rủi ro rất thực tế là chi phí cao (Chi "
               "phí: 3, rủi ro cao). Trong kịch bản này, người bán có thể "
               "làm việc vô thời hạn cho đến khi người mua hài lòng với kết "
               "quả. Nhưng nếu tiến độ được xác định là ràng buộc, thì rủi ro "
               "về chất lượng tăng lên mức trung bình với sự giảm tương ứng "
               "của rủi ro vượt chi phí từ cao xuống trung bình. Người bán "
               "đơn giản là không có thời gian để dành vô số nguồn lực. Lưu "
               "ý rằng Chi phí không phải là một ràng buộc trong dạng thức "
               "này, dù người mua luôn có ngân sách đã được phê duyệt nội "
               "bộ. Ngân sách nội bộ của người mua không ảnh hưởng gì đến "
               "loại hợp đồng này. Dù việc biết mục tiêu của người mua và "
               "cố gắng làm việc trong đó là có lợi cho người bán, người bán "
               "không bị ràng buộc về mặt hợp đồng phải làm như vậy."))

    b.append(h4("36.2.3 Time and Material (T&amp;M)",
                "36.2.3 Time and Material (T&amp;M)"))
    b.append(p("Hợp đồng T&amp;M và hợp đồng Cost-Plus rất giống nhau. Với "
               "Cost-Plus, nhà cung cấp dịch vụ được hoàn trả chi phí cộng "
               "lợi nhuận và các khoản chi. Hợp đồng T&amp;M hoàn trả chi "
               "phí, cộng lợi nhuận và các khoản chi, cộng vật tư và phần "
               "đánh giá cao (markup). Một lần nữa, các thông số do hợp đồng "
               "xác định là đơn giá — chứ không phải giá dự án. Do đó, điểm "
               "khác biệt lớn nhất giữa hai loại là lợi nhuận tiềm năng cao "
               "hơn cho người bán nhờ phần markup trên vật tư (xem Bảng "
               "36-1). Xin lưu ý rằng các kịch bản rủi ro/phần thưởng của "
               "hợp đồng T&amp;M về Chất lượng và Chi phí cũng giống như của "
               "dạng Cost-Plus. Vui lòng tham khảo phần mô tả của Cost-Plus "
               "để hiểu thêm về loại hợp đồng này."))
    b.append(p("Cả hai dạng T&amp;M và CP đều là cấu trúc đã được kiểm "
               "chứng, thường dẫn đến các mối quan hệ kinh doanh ổn định, "
               "lâu dài giữa người mua và người bán — miễn là người bán bảo "
               "vệ lợi ích của người mua và quản lý tốt mối quan hệ. Sức hút "
               "của công việc trong tương lai là củ cà rốt giúp cân bằng xu "
               "hướng tự mãn của người bán. Các kỹ thuật quản lý dự án tốt "
               "quan trọng cho việc quản lý các hợp đồng này cũng như cho "
               "bất kỳ hợp đồng nào khác — có lẽ còn quan trọng hơn, vì đôi "
               "khi nhu cầu đó không hiển nhiên. Xem phần Quản lý thay đổi "
               "(MOC) sau trong chương này."))

    b.append(h4("36.2.4 Time and Material/Not-To-Exceed (T&amp;M/NTE)",
                "36.2.4 Time and Material/Not-To-Exceed (T&amp;M/NTE)"))
    b.append(p("Các kịch bản CP và T&amp;M đặt phần lớn rủi ro ngân sách lên "
               "vai người mua. Quy định “not-to-exceed” đảo ngược điều này "
               "bằng cách thêm ràng buộc “chi phí”. Phần thưởng tiềm năng "
               "của người bán vẫn ở mức trung bình, như trong dạng T&amp;M "
               "thông thường, nhưng rủi ro lợi nhuận của người bán tăng lên "
               "mức rất cao rất nhanh khi các ràng buộc được thêm vào. Ngoài "
               "ra, nếu người bán hoàn thành dưới ngân sách thì người mua "
               "nhận được lợi bất ngờ — chứ không phải người bán. Rủi ro "
               "cao/phần thưởng trung bình cho người bán khiến cường độ và "
               "sự tập trung của người bán tăng lên, đồng thời giảm mong "
               "muốn làm việc với người mua để “điều chỉnh” sản phẩm. Do đó, "
               "người mua mất một phần quyền kiểm soát cách dự án được thực "
               "hiện, và khả năng bất đồng giữa hai tổ chức tăng lên đôi "
               "chút."))

    b.append(h4("36.2.5 Lump-Sum, or Fixed-Price",
                "36.2.5 Lump-Sum, or Fixed-Price"))
    b.append(p("Các thuật ngữ lump-sum và fixed-price có thể thay thế cho "
               "nhau. Trong hợp đồng lump-sum, các thông số do hợp đồng xác "
               "định là một giá dự án cố định cho một tập hợp nhiệm vụ hoặc "
               "sản phẩm bàn giao cố định. Vì giá được thương thảo trước khi "
               "dịch vụ được thực hiện, hợp đồng giá cố định giúp giảm "
               "thiểu rủi ro chi phí cho người mua. Hơn nữa, người mua thường "
               "chỉ ký hợp đồng sau một quá trình đấu thầu, trong đó một số "
               "người bán tiềm năng cạnh tranh hợp đồng bằng cách đưa ra mức "
               "giá thấp nhất. Người mua có thể chấp nhận mức thấp nhất, "
               "hoặc phân tích các mức giá để xác định mức “hợp lý” thấp "
               "nhất giúp tiết kiệm nhiều tiền nhất đồng thời vẫn giữ được "
               "cảm giác an tâm rằng người bán có thể thực hiện theo các "
               "điều khoản của hợp đồng."))
    b.append(p("Rủi ro lợi nhuận cho người bán phụ thuộc vào việc dịch vụ "
               "hoặc sản phẩm là “xác định” (deterministic) hay “xác suất” "
               "(probabilistic). Nếu bán “widget”, trong đó rất ít hoặc "
               "không cần nghiên cứu và phát triển, thì sản phẩm mang tính "
               "xác định, và có lẽ người bán biết chính xác cần bao nhiêu "
               "nguồn lực và kinh phí để sản xuất. Nếu thực hiện các sửa đổi "
               "cải tạo cho một cơ sở hiện hữu mà bản vẽ và/hoặc danh sách "
               "phần mềm đã lỗi thời, chẳng hạn, thì dự án được coi là mang "
               "tính xác suất, và rủi ro của người bán ở mức tối đa. Một cách "
               "để người bán giảm thiểu rủi ro, đồng thời tối đa hóa phần "
               "thưởng, là thêm “dự phòng” (contingency) vào mức giá chào."))
    b.append(p("Dự phòng là hệ số dùng để bù đắp các vấn đề phát triển thiết "
               "kế bình thường khó định lượng, và cũng để bù đắp những điều "
               "chưa biết. Nếu mức độ bất định thấp thì mức dự phòng có thể "
               "thấp. Nếu không, dự phòng nên cao. Mức dự phòng phù hợp phản "
               "ánh sự cân bằng giữa mức độ bất định hiện có và mức rủi ro "
               "được xem là chấp nhận được. Đôi khi người bán sẵn sàng từ bỏ "
               "lợi nhuận để giữ chân nhân sự, làm giảm dự phòng; đôi khi "
               "nhân sự bận rộn, khiến người bán tăng dự phòng."))
    b.append(p("Lợi nhuận của người bán có rủi ro, tùy theo các kịch bản mô "
               "tả ở trên. Nhưng khả năng nhận phần thưởng cũng cao. Nếu "
               "người bán thực hiện công việc dưới ngân sách, người mua vẫn "
               "phải trả toàn bộ số tiền của hợp đồng. Rủi ro cao/phần "
               "thưởng cao."))
    b.append(p("Một dự án giá cố định, hay lump-sum, mang lại cho người mua "
               "một số lợi ích, quan trọng nhất là khả năng phân bổ nguồn "
               "lực tốt hơn. Người mua có thể dành riêng kinh phí dự án "
               "(cộng thêm một bộ đệm an toàn) với mức độ tin cậy cao rằng "
               "sẽ không cần kinh phí bổ sung. Điều này có lợi cho người bán "
               "trong việc lên kế hoạch cho công việc khác. Người mua nhận "
               "được những lợi ích này, nhưng, so với dạng cost-plus, mất "
               "đi nhiều quyền kiểm soát trong quá trình thực hiện dự án. "
               "Để nộp chào giá cố định, các bên chào giá tự bỏ công sức xác "
               "định rõ không chỉ tập hợp các sản phẩm bàn giao, mà cả "
               "phương pháp họ dự định dùng để đáp ứng phạm vi công việc đã "
               "được xác định của chủ đầu tư."))
    b.append(p("Một dự án chi phí cố định, nếu được quản lý tốt, có thể là "
               "dạng thức hiệu quả và hiệu suất nhất cho cả hai tổ chức. Tuy "
               "nhiên, người bán phải luôn cảnh giác trong việc quản lý "
               "scope-creep.<sup>3</sup> Khi người mua đã chấp nhận một mức "
               "chào, người bán không có nghĩa vụ điều chỉnh sản phẩm bàn "
               "giao hay phương pháp nếu có thể chứng minh rằng việc đó sẽ "
               "ảnh hưởng tiêu cực đến khả năng kiếm lợi nhuận của mình. Nếu "
               "người mua đưa ra yêu cầu vượt quá phạm vi công việc, người "
               "bán có quyền — và nghĩa vụ — từ chối yêu cầu đó cho đến khi "
               "người mua phê duyệt lệnh thay đổi kỹ thuật (xem Quản lý thay "
               "đổi). Tư thế phòng thủ này của người bán có thể dẫn đến mối "
               "quan hệ căng thẳng với khách hàng nếu không áp dụng phương "
               "pháp kiểm soát thay đổi đã được thỏa thuận từ trước."))
    b.append(note("<b>3.</b> “Scope-creep” mô tả trường hợp người bán đồng ý "
                  "thực hiện công việc bổ sung ngoài phạm vi mà không sửa "
                  "đổi hợp đồng."))

    b.append(h4("36.2.6 Hybrid", "36.2.6 Hybrid"))
    b.append(p("Một dự án cụ thể có thể thể hiện một số đặc điểm trong các "
               "kịch bản khác nhau mô tả ở trên. Ví dụ, giai đoạn kỹ thuật sơ "
               "bộ (discovery) thường được thực hiện theo cơ sở cost-plus, "
               "vì đơn giản là không có đủ thông tin để đưa ra mức giá cố "
               "định có trách nhiệm. Các giai đoạn tiếp theo như thiết kế "
               "chi tiết và xây dựng sau đó có thể được thực hiện theo cơ sở "
               "lump-sum."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("36.1 Introduction", "36.1 Introduction"))
    b.append(p("<b>Project:</b> A project is a temporary activity whose purpose "
               "is to create a product or service. Temporary projects have a "
               "defined beginning and end. Projects usually involve a sequence "
               "of tasks with definite starting and ending points. These points "
               "are bounded by time, resources, and end results.<sup>1</sup>"))
    b.append(note("<b>1.</b> Cockrell, Gerald W., Practical Project Management: "
                  "Learning to Manage the Professional (ISA, 2001), p. 2."))
    b.append(p("An engineering project is a means to an end, with a specific "
               "objective. For such a project to exist there must be a perceived "
               "need and an expectation that the need can be met with a "
               "reasonable investment. The owner must weigh the risks against "
               "the rewards and conclude the project is worthwhile. Making that "
               "risk/reward assessment is sometimes more of an art than a "
               "science. Every project— particularly an automation "
               "project—involves some level of risk."))
    b.append(p("<i>All pilots take chances from time to time, but "
               "knowing—not guessing—about what you can risk is often the "
               "critical difference between getting away with it and drilling "
               "a fifty-foot hole in Mother Earth.</i>"))
    b.append(p("<i>—Chuck Yeager, 1985<sup>2</sup></i>"))
    b.append(note("<b>2.</b> Yeager, General Chuck and Leo Janos, Yeager: An "
                  "Autobiography (Bantam Books, 1985), p. 84."))
    b.append(p("More than in most endeavors, the effects of mishandling risk in "
               "an automation project can be catastrophic. Beyond the economic "
               "ramifications of a poor estimate, which are bad enough, the "
               "potential risk to the operators and the public at large can be "
               "extensive. Therefore, a well-conceived process of preliminary "
               "evaluation, short- and long-range planning, and project control "
               "is necessary. This evaluation begins with a thorough "
               "understanding of the issues. Like General Yeager, the key is to "
               "know, not to guess."))
    b.append(p("Proper project management starts with the project manager (PM). "
               "What are some attributes of a good PM? A good PM will:"))
    b.append(ul([
        "Understand who his real customer is and gain a thorough understanding "
        "of the forces driving the customer/owner (risk-taker) to make the "
        "investment in the first place.",
        "Be the customer’s advocate when working within his own organization "
        "and be an advocate for his own organization when working with the "
        "customer. The PM must, more than any other individual on the project "
        "team, live with one foot in each camp.",
        "Have knowledge relating to the techniques of project management and "
        "the technological, logistical, and interpersonal challenges facing him.",
        "Ensure that each member of the project team has a thorough knowledge "
        "of the issues.",
        "Continually monitor the project’s progress, measuring against the "
        "agreed-upon parameters.",
    ]))
    b.append(p("Whether you are a project manager, or a project team member, a "
               "thorough understanding of the principles and concepts discussed "
               "here will broaden your avenue to success. The following major "
               "topics are discussed in this chapter:"))
    b.append(ul([
        "<i>Contracts – What are some of the most common project types?</i>",
        "<i>Project Life Cycle – What is the normal order of things?</i>",
        "<i>Project Management Tools – What is in the project manager’s "
        "toolbar (i.e. project controls)?</i>",
        "<i>Project Execution – What are some of the key techniques for "
        "managing an ongoing project?</i>",
    ]))

    b.append(h4("36.2 Contracts", "36.2 Contracts"))
    b.append(p("Each member of the project team defines success from his or her "
               "own unique perspective, as viewed through the prism of the "
               "project parameters. From the customer’s point of view, success "
               "is achieved when the desired end is reached within the time "
               "allotted and/or the funds allocated. This is likely to be a "
               "broader interpretation than that of the service provider, who "
               "is also interested in making a profit. A truly successful "
               "project is one in which both the customer and the service "
               "provider are satisfied with the outcome. For this to occur, a "
               "zone of success must be created that is as large as possible "
               "(see Figure 36-1)."))
    b.append(p("A “success triangle” is formed at the point where the goods "
               "delivered meet the customer’s cost and quality expectations, "
               "while still allowing the service provider to make a fair profit "
               "and maintain his reputation for good quality work. Staying "
               "within this comfort zone is sometimes a bit tricky, and it "
               "really helps to understand the “physics” involved. The physics "
               "of a project are defined by its constraints."))
    b.append(fig(1, F.fig_f3601()))

    b.append(h4("36.2.1 Constraints", "36.2.1 Constraints"))
    b.append(p("Time and resources are two parameters that impose limits on the "
               "design process (see Figure 36-2). Time, as it relates to a "
               "project, can mean either duration (calendar time) or intensity "
               "(labor hours). The term <i>time driven</i> in this context "
               "implies the project is constrained by the calendar; the term "
               "<i>cost driven</i> implies the project is constrained by cost. "
               "Cost is calculated by finding material cost and then measuring "
               "the level of intensity per unit of project time (in man-hours) "
               "required to design and construct."))
    b.append(fig(2, F.fig_f3602()))
    b.append(p("The relationship between the customer and the engineer or "
               "constructor requires clear definition. If a vendor provides a "
               "quote, then that vendor is bound by it, and must provide the "
               "materials or services for the price offered in the quote. The "
               "same concept applies to the automation service provider "
               "(seller). As the seller, the act of submitting a proposal "
               "constitutes initiating the contracting process. If the customer "
               "(buyer) accepts the proposal, the seller is legally bound to "
               "execute according to the contract, and the buyer is legally "
               "bound to honor it. Following are some of the most common types "
               "of contracts:"))
    b.append(ul([
        "“Cost-Plus”",
        "“Time and Material” (also, “Time and Material, Not-to-Exceed”)",
        "“Lump Sum” or “Fixed-Fee”",
        "“Turnkey”",
        "“Hybrid”",
    ]))
    b.append(p("Each contract type strikes a different balance of risk/reward "
               "for each participant as noted in the following commentary."))
    b.append(p("Table 36-1 (below) depicts the relative risk/reward factors of "
               "several of the most common types of contracts. Each contract "
               "type is analyzed with respect to the project constraint, and "
               "rated on a scale of 0 – 4 as follows:"))
    b.append(p("0: None<br/>1: Minimal<br/>2: Moderate<br/>3: Maximum"))
    b.append(p("A risk/reward ratio of 1/3, therefore, would indicate the "
               "condition has minimal risk, with maximum reward… a very "
               "desirable state, indeed, for the concerned party."))
    b.append(T.risk_reward("en"))
    b.append(p("The following commentaries discuss each of these major contract "
               "types in detail:"))

    b.append(h4("36.2.2 Cost-Plus (CP)", "36.2.2 Cost-Plus (CP)"))
    b.append(p("A cost-plus contract guarantees a profit for the seller. In "
               "return, the buyer may retain control over project content and "
               "the seller’s method of execution. The parameters defined by "
               "the contract are unit rates—not project price. The unit rates "
               "can be applied to either the various employees’ hourly rates, "
               "or to negotiated rates based on employee’s classification "
               "(e.g., engineer, programmer, designer, clerk, etc.). These unit "
               "rates are valid over the life of the contract, which can extend "
               "into the future until the scope of work is satisfied. For the "
               "seller, this guarantees a minimal, negotiated profit regardless "
               "of project constraint (Profit: no risk, minimal reward). If the "
               "seller completes the task below budget, the buyer realizes a "
               "windfall. But, if the seller exceeds budget, the buyer must pay. "
               "However, if the seller is constrained by schedule, then a sort "
               "of budgetary control can be established that can mitigate the "
               "risk/reward ratio."))
    b.append(p("Refer to Table 36-1: If the constraint is content, the seller "
               "will eventually get what he wants (Quality: 0, no risk), but "
               "with a very real risk of high cost (Cost: 3, high risk). In "
               "this scenario, the seller may work indefinitely until the buyer "
               "is satisfied with the result. But, if schedule is defined as a "
               "constraint, then the risk to quality rises to moderate levels "
               "with a corresponding drop in the risk of cost overruns from high "
               "to moderate. The seller just has no time to spend an infinite "
               "amount of resources. Note that Cost is not a constraint in this "
               "format, even though the buyer always has a budget that was "
               "approved internally. The buyer’s internal budget has no bearing "
               "on this type of contract. Though it is in the seller’s best "
               "interest to know the buyer’s target and try to work within it, "
               "he is not contractually obligated to do so."))

    b.append(h4("36.2.3 Time and Material (T&amp;M)",
                "36.2.3 Time and Material (T&amp;M)"))
    b.append(p("The T&amp;M contract and the Cost-Plus contract are very "
               "similar. For Cost-Plus, the service provider is reimbursed for "
               "his cost, plus profit and expenses. The T&amp;M contract "
               "reimburses for cost, plus profit and expenses, plus material and "
               "markup. Again, the parameters defined by the contract are unit "
               "rates – not project price. Therefore, the only major difference "
               "between the two is a higher potential profit for the seller due "
               "to his markup on materials (see Table 36-1). Please note that "
               "the T&amp;M contract’s risk/reward scenarios for Quality and "
               "Cost are the same as for the Cost-Plus format. Please refer to "
               "the narrative description for Cost-Plus for more insight into "
               "this contract type."))
    b.append(p("Both the T&amp;M and the CP formats are tried-and-true "
               "structures that tend toward stable, long-term business "
               "relationships between buyer and seller—provided the seller "
               "guards the buyer’s interests and manages the relationship. The "
               "allure of future project work is the carrot that offsets the "
               "seller’s tendency to become complacent. Good project management "
               "techniques are as important for management of these contracts as "
               "for any other—perhaps more so, since the need for it is "
               "sometimes not readily apparent. See the section on Management "
               "of Change (MOC) later in this chapter."))

    b.append(h4("36.2.4 Time and Material/Not-To-Exceed (T&amp;M/NTE)",
                "36.2.4 Time and Material/Not-To-Exceed (T&amp;M/NTE)"))
    b.append(p("The CP and T&amp;M scenarios place most of the budgetary risk "
               "squarely on the shoulders of the buyer. The “not-to-exceed” "
               "stipulation reverses this by adding the constraint of “cost.” "
               "The seller’s potential reward remains moderate, as in the "
               "straight T&amp;M format, but his profit risk climbs to very high "
               "levels very quickly as constraints are added. In addition, if "
               "the seller finishes below budget the buyer receives the "
               "windfall—not the seller. High-risk/moderate reward for the "
               "seller causes an increase in his intensity and focus, and "
               "decreases his desire to work with the buyer to “tweak” the "
               "product. Thus, the buyer loses some control over the way the "
               "project is executed, and the likelihood of disagreements between "
               "the two organizations increases somewhat."))

    b.append(h4("36.2.5 Lump-Sum, or Fixed-Price",
                "36.2.5 Lump-Sum, or Fixed-Price"))
    b.append(p("The terms lump-sum and fixed-price are interchangeable. In the "
               "lump-sum contract, the parameters defined by the contract are a "
               "fixed project price for a fixed set of tasks or deliverables. "
               "Since the price is negotiated before the services are rendered, "
               "the fixed price contract minimizes cost risk for the buyer. "
               "Further, the buyer usually signs a contract only after a bidding "
               "process in which several potential sellers compete for the "
               "contract by providing their lowest bids. The buyer can either "
               "accept the lowest bid, or he can analyze them to determine the "
               "lowest “reasonable” bid that will save him the most money while "
               "letting him retain a sense of comfort that the seller can "
               "execute to the terms of the contract."))
    b.append(p("The profit risk to the seller depends on whether the service or "
               "product is “deterministic” or “probabilistic.” If selling "
               "“widgets,” in which little or no research and development is "
               "needed, the product is deterministic, and presumably the seller "
               "knows exactly how much resources and funds are required in "
               "their production. If making retrofit modifications to an "
               "existing facility in which drawings and/or software listings "
               "are out of date, for example, then the project is deemed "
               "probabilistic, and his or her risk is maximized. One way for the "
               "seller to mitigate risk, and also maximize reward, is to add "
               "“contingency” to the bid."))
    b.append(p("Contingency is a factor used to cover normal design development "
               "issues that are hard to quantify, and also to cover those things "
               "unknown. If the level of uncertainty is low, then the level of "
               "contingency can be low. If not, then contingency should be high. "
               "The proper amount of contingency reflects the balance between "
               "the level of uncertainty that exists, and the level of risk "
               "deemed acceptable. Sometimes the seller is willing to forego "
               "profit to retain staff, reducing contingency; sometimes the "
               "staff is busy, leading the seller to raise it."))
    b.append(p("Profit, for the seller, is at risk, depending on the scenarios "
               "described above. But, the possibility of reward is also high. "
               "If the seller manages to execute his or her task below budget, "
               "the buyer must pay the full amount of the contract. High "
               "risk/high reward."))
    b.append(p("A fixed-price, or lump-sum, project offers the buyer several "
               "benefits, foremost of which is an enhanced ability to allocate "
               "resources. The buyer can set aside project funds (plus a safety "
               "buffer) with a high level of confidence that additional funds "
               "will not be required. This works to the seller’s advantage in "
               "planning other work. The buyer gains these benefits, but, in "
               "comparison to the cost-plus format, loses much control during "
               "the execution of the project. To submit fixed-price bids, "
               "bidders work at their own expense to clearly define not only "
               "the set of deliverables, but the methods they expect to employ "
               "to meet the owner’s defined scope of work."))
    b.append(p("A fixed-cost project, if properly managed, can be the most "
               "efficient and effective format for both organizations. However, "
               "the seller must be ever vigilant in managing "
               "scope-creep.<sup>3</sup> Once the buyer accepts a bid, the seller "
               "has no obligation to adjust the deliverables or methods if it "
               "can be demonstrated that doing so will negatively affect his "
               "ability to turn a profit. If the buyer makes a request that is "
               "out of bounds with respect to the scope of work, the seller has "
               "the right—and obligation—to refuse the request until the buyer "
               "approves an engineering change order (See Management of Change). "
               "This defensive posture on the seller’s part can lead to a "
               "fractious relationship with the customer if a previously agreed "
               "upon method of change control is not employed."))
    b.append(note("<b>3.</b> “Scope-creep” describes the case where the seller "
                  "agrees to perform additional out-of-scope work without "
                  "amending the contract."))

    b.append(h4("36.2.6 Hybrid", "36.2.6 Hybrid"))
    b.append(p("A particular project may exhibit several of the characteristics "
               "in the various scenarios described above. For example, the "
               "preliminary engineering (discovery) phase is frequently done on "
               "a cost-plus basis because there is simply not enough information "
               "available to produce a responsible fixed quote. Subsequent "
               "phases such as detail engineering and construction may then be "
               "done on a lump-sum basis."))

    return "".join(b)
