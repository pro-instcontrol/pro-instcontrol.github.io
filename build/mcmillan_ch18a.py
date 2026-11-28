# -*- coding: utf-8 -*-
"""McMillan Ch.18 prose module A — printed pp. 503-508 (PDF pp. 524-529).

Chapter opening (the chapter h2 itself is owned by the chapter shell), the
three opening standard citations, 18.1, 18.2, 18.3, 18.3.1-18.3.4, the two
unnumbered subheadings 'Earthing' and 'Bonding', and Fig. 18.1 at its printed
place on p.508. The sentence fragment at the foot of p.509 and Figs 18.2/18.3
belong to module B and are not claimed here.
"""
from mcmillan_common import h3, h4, p, note, fig, ol
import mcmillanfig18 as F


def body_vi():
    b = []

    # ---- printed p.503: chapter opening. The chapter h2 is owned by the shell.
    b.append(p("<b>BS 5345, Part 1 (1989)</b><br><b>BS/EN 60079-14 (1997)</b>"
               "<br><b>BS 6467, Part 2 (1988)</b>"))
    b.append(note("<b>Đặc điểm của nguyên bản: ba trích dẫn mở đầu.</b> Ảnh in "
                  "cho thứ tự BS 5345 → BS/EN 60079-14 → BS 6467, Phần 2; lớp "
                  "văn bản PDF đã đảo thứ tự này. Bản in dùng dấu gạch ngang "
                  "thường và không có khoảng trắng trong năm; dạng có dấu gạch "
                  "ngang dài ‘BS/EN 60079–14’ cũng xuất hiện trong ghi chú về "
                  "đặc điểm nguyên bản của chương. Các chỉ số trên ¹–⁴ là số "
                  "tham chiếu được in; danh mục tương ứng nằm ở phần tài liệu "
                  "tham khảo do chương bao quát."))
    b.append(p("Trong khi nhiều thiết bị dự định dùng trong khí quyển nổ là "
               "đối tượng của các Tiêu chuẩn kết cấu chính thức và của việc "
               "chứng nhận/phê duyệt cũng chính thức, thì việc lắp đặt lại "
               "phần lớn được bỏ cho chính người sử dụng hoặc nhà thầu của "
               "họ. Điều này là do sự đa dạng rất lớn của các tình huống sử "
               "dụng khác nhau, nghĩa là chỉ những người có hiểu biết sâu sắc "
               "về một quy trình hoặc địa điểm cụ thể mới có đủ kiến thức để "
               "bảo đảm rằng việc lắp đặt phù hợp với quy trình hoặc địa điểm "
               "đó. Các lắp đặt cụ thể tại những địa điểm nhất định có thể cần "
               "thay đổi so với các quy trình lắp đặt, bảo trì và kiểm tra "
               "thông thường (chẳng hạn như lắp các vỏ chống cháy có mặt bích "
               "đôi khi cần được bảo vệ thêm chống thời tiết để ngăn chất lỏng "
               "hoặc chất rắn hiện diện trong một môi trường cụ thể xâm nhập). "
               "Vì vậy, cách tiếp cận duy nhất khả thi là đưa ra lời khuyên cho "
               "các hoạt động như lắp đặt, kiểm tra và bảo trì, bao phủ hầu hết "
               "các trường hợp sử dụng bình thường, và dựa vào những người "
               "chịu trách nhiệm về các địa điểm cụ thể để thực hiện các khuyến "
               "nghị trong phạm vi phù hợp và biện minh cho bất kỳ sự sai lệch "
               "nào. Các yêu cầu lắp đặt có tính bắt buộc là có thể, nhưng sẽ "
               "cần ở mức tối thiểu để tránh gây ảnh hưởng bất lợi đến an toàn "
               "trong những môi trường cụ thể."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘adverse affect on safety’.</b> "
                  "Bản in viết ‘affect’, không phải ‘effect’; bản tiếng Anh giữ "
                  "nguyên, còn bản tiếng Việt theo nghĩa dự định."))
    b.append(p("Do đó, hiện nay việc lắp đặt, bảo trì và kiểm tra được xử lý "
               "trong cái gọi là Quy tắc thực hành (Codes of Practice), đưa ra "
               "các khuyến nghị về những việc cần làm thay vì các Tiêu chuẩn "
               "chứa các yêu cầu cứng nhắc. Tuy nhiên, trong trường hợp cơ quan "
               "quản lý can thiệp, bất kỳ sai lệch nào khỏi các khuyến nghị này "
               "sẽ cần được biện minh và trên thực tế hầu hết các lắp đặt đều "
               "tuân thủ hoàn toàn. Tình hình này sẽ thay đổi trong tương lai "
               "gần khi các vấn đề lắp đặt thuộc phạm vi kiểm soát của một Chỉ "
               "thị EU mới được đề xuất¹, nhiều khả năng sẽ viện dẫn một Tiêu "
               "chuẩn Châu Âu được đề xuất² về lắp đặt. Tiêu chuẩn này có các "
               "yêu cầu bắt buộc phải tuân thủ thay vì các khuyến nghị như "
               "trong Quy tắc hiện hành. Tuy nhiên, các yêu cầu này ở mức tối "
               "thiểu và do đó sẽ cần được bổ sung bằng các biện pháp phản ánh "
               "những tình huống cụ thể."))

    # ---- printed p.504: 18.1 and 18.2.
    b.append(h3("18.1 Tiêu chuẩn và quy tắc", "18.1 Standards and Codes"))
    b.append(p("Trong các khu vực có khí quyển nổ chứa khí, hơi và sương mù, "
               "các khuyến nghị về lắp đặt, bảo trì và kiểm tra được đưa trong "
               "BS 5345³, còn trong các khu vực có khí quyển nổ chứa bụi là "
               "BS 6467, Phần 2⁴. Ấn bản hiện hành của BS 5345 sẽ sớm được thay "
               "thế bằng BS/EN 60079², tiêu chuẩn sẽ trở thành Tiêu chuẩn lắp "
               "đặt của EU. Cần lưu ý rằng tài liệu này là Tiêu chuẩn chứ không "
               "phải Quy tắc và chứa các yêu cầu mang tính bắt buộc thay vì các "
               "khuyến nghị như tình hình hiện nay. Vì lý do này, trong tương "
               "lai có thể phát sinh một vấn đề tiềm ẩn: hiện nay sự thay đổi "
               "các yêu cầu lắp đặt là có thể vì lý do thương mại, hoặc bắt "
               "buộc phải có vì lý do an toàn trong trường hợp các lắp đặt cụ "
               "thể, nhưng sự thay đổi đó có thể trái với các yêu cầu trong "
               "Tiêu chuẩn mới. Tuy nhiên, hiện tại điều này dường như không "
               "phải là vấn đề lớn, vì các yêu cầu của BS/EN 60079 cơ bản hơn "
               "đáng kể so với BS 5345 và không khác biệt nhiều. Do đó, thực "
               "hành lắp đặt hiện nay, cùng với tất cả các biến thể đang được "
               "dùng, khó có thể gây xung đột và nếu có xung đột thì bất kỳ thay "
               "đổi nào để phù hợp với tài liệu mới cũng khó gây ra vấn đề "
               "đáng kể. Điều này là vì hầu hết các biến thể thực tế sẽ ở dạng "
               "các yêu cầu bổ sung chứ không phải yêu cầu thay đổi, và khi "
               "không phải vậy thì bất kỳ thay đổi cần thiết nào cũng sẽ có "
               "tính chất nhỏ. Tuy nhiên, việc đưa BS/EN 60079 vào sẽ ủng hộ "
               "cách tiếp cận trang trọng hơn của Chỉ thị Sức khỏe và An toàn "
               "EU được đề xuất¹ trong lĩnh vực này."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘which will became’.</b> Bản in "
                  "viết ‘became’, không phải ‘become’, trong cụm ‘which will "
                  "became the installation Standard of the EU’; bản tiếng Anh "
                  "giữ nguyên, bản tiếng Việt dùng nghĩa dự định. Các chỉ số "
                  "trên ³, ⁴ và ² sau BS 5345, BS 6467, Phần 2 và BS/EN 60079 "
                  "là số tham chiếu được in."))
    b.append(h3("18.2 Pháp luật và thực thi", "18.2 Legislation and enforcement"))
    b.append(p("Việc sử dụng công cụ chứng nhận/phê duyệt chính thức của bên "
               "thứ ba (vốn theo truyền thống được dùng như một lẽ thường "
               "trong trường hợp chế tạo thiết bị dùng cho các rủi ro khí, hơi "
               "và sương mù thuộc Vùng 0 và 1 tại Vương quốc Anh) không phải là "
               "đặc điểm của thực hành lắp đặt hiện nay trong lĩnh vực này tại "
               "Vương quốc Anh. Điều này không đúng ở tất cả các quốc gia Châu "
               "Âu; ví dụ, tại Đức, mọi lắp đặt đều được yêu cầu phê duyệt bởi "
               "một chuyên gia đã đăng ký với một Lander (Tiểu bang của Cộng "
               "hòa Liên bang Đức), người có thể làm việc cho chủ sở hữu lắp "
               "đặt hoặc cho bên thứ ba, chẳng hạn như TÜV, một tổ chức kiểm "
               "tra tại Đức bao phủ nhiều hoạt động đa dạng, từ các lắp đặt "
               "trong khí quyển nổ đến tương đương Đức với các bài kiểm tra "
               "MOT cho ô tô."))
    b.append(note("<b>Đặc điểm của nguyên bản: thuật ngữ Đức.</b> Bản in viết "
                  "‘Lander (State of Federal Germany)’ không có dấu umlaut và "
                  "dùng ‘Federal’ như in; ‘TÜV’ viết hoa và có dấu umlaut; "
                  "‘German Equivalent of MOT tests for cars’ viết hoa chữ "
                  "‘Equivalent’. Tất cả được giữ nguyên trong bản tiếng Anh."))
    b.append(p("Pháp luật tại Vương quốc Anh theo truyền thống đặt trách nhiệm "
               "an toàn lên chủ sở hữu và người vận hành lắp đặt, và việc quản "
               "lý được thực hiện thông qua các chuyến thăm định kỳ đến các "
               "nhà máy đang vận hành của cơ quan quản lý (Thanh tra Nhà máy), "
               "cơ quan này có quyền rộng rãi áp dụng các chế tài khi không "
               "đạt được các tiêu chuẩn vận hành cần thiết. Trong những năm "
               "gần đây đã có áp lực đáng kể nhằm thay đổi điều này và tạo ra "
               "hoạt động an toàn mang tính ‘kiểm soát từ đầu’ hơn, và xu "
               "hướng này hiện đang được củng cố bằng việc ban hành một Chỉ "
               "thị mới¹ tại EU, đang trong quá trình xây dựng, giải quyết "
               "vấn đề sức khỏe và an toàn của người lao động trong công "
               "nghiệp nơi có thể xuất hiện khí quyển nổ."))
    b.append(note("<b>Ghi chú về đoạn nối trang.</b> Cụm ‘front-end control’ "
                  "được in với dấu ngoặc kép kiểu cong; câu bắt đầu bằng ‘which "
                  "addresses’ ở cuối trang 504 tiếp tục sang trang 505 bằng "
                  "‘the health and safety of workers…’ và được nối ở đây không "
                  "thiếu chữ."))

    # ---- printed p.505: continuation, Directive items, 18.3.
    b.append(p("Chỉ thị này giải quyết các lắp đặt trong khí quyển nổ do khí, "
               "hơi, sương mù và bụi tạo ra và, trong bản thảo năm 1992 mang "
               "số 6430/92 EN, yêu cầu các hành động sau:"))
    b.append(ol([
        "Phân loại các khu vực nguy hiểm và biểu thị chúng bằng biển báo. "
        "(Mặc dù việc phân loại khu vực là thông thường tại Vương quốc Anh "
        "nhưng hiện không có luật nào yêu cầu cụ thể việc phân loại khu vực, "
        "và trong các trường hợp chuyên biệt thì hiện vẫn có thể dùng các "
        "biện pháp khác. Ngoài ra, việc xác định chi tiết các khu vực nguy "
        "hiểm bằng biển báo hiện không phổ biến tại Vương quốc Anh).",
        "Đào tạo chính thức và bổ nhiệm những người tham gia lắp đặt, bảo trì "
        "và kiểm soát, cùng với hướng dẫn công việc bằng văn bản trong mọi "
        "trường hợp. (Một lần nữa, đây là cách tiếp cận trang trọng hơn so với "
        "cách đã dùng trước đây và, mặc dù có thể tạo ra ít khác biệt thực tế "
        "trong vận hành, nó sẽ liên quan đến nhiều tài liệu trang trọng hơn "
        "đáng kể về nhân sự cũng như nhiệm vụ, quyền hạn và trách nhiệm của "
        "họ).",
        "Kiểm tra mọi lắp đặt bởi các ‘chuyên gia’ trước khi cho phép sử dụng, "
        "và các chuyên gia phải được cơ quan quản lý (Thanh tra Nhà máy) bổ "
        "nhiệm và phê duyệt cho tất cả các khu vực cụ thể nơi họ làm việc. (Đây "
        "là một sự chính thức hóa đáng kể trong vận hành vì, ngay cả khi hiện "
        "người sử dụng lao động đã được yêu cầu bảo đảm người lao động có năng "
        "lực với công việc họ làm và nên thực hiện kiểm tra trước khi sử dụng, "
        "thì nay có khả năng sẽ có yêu cầu pháp lý về việc này và cơ quan quản "
        "lý sẽ kiểm soát những người thực hiện các cuộc kiểm tra đó, ngay cả "
        "khi họ có thể được thuê bởi chủ sở hữu của một nhà máy cụ thể).",
    ]))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘experts’ và số bản thảo.</b> "
                  "Cụm ‘by ‘experts’’ giữ dấu ngoặc kép kiểu cong như in; số "
                  "bản thảo Chỉ thị năm 1992 ‘6430/92 EN’ được in hai lần "
                  "(trong đoạn giới thiệu và đoạn kết luận)."))
    b.append(p("Chỉ thị được đề xuất (6430/92 EN) có thể sẽ trải qua một số "
               "thay đổi trước khi trở thành luật nhưng rõ ràng là, trong "
               "tương lai, các sắp xếp thực tế liên quan đến lắp đặt sẽ trở "
               "nên trang trọng hơn nhiều so với hiện nay và, mặc dù nó sẽ "
               "không thay đổi đáng kể cách tiếp cận hiện hành của nhiều tổ "
               "chức, nó sẽ đưa thêm một tầng quản lý và phê duyệt đáng kể, "
               "đưa tình hình tại Vương quốc Anh đến gần hơn với tình hình "
               "hiện dùng tại Đức."))
    b.append(h3("18.3 Yêu cầu cơ bản về lắp đặt",
                "18.3 Basic installation requirements"))
    b.append(p("Các khuyến nghị chung sau đây áp dụng cho mọi loại thiết bị "
               "được lắp đặt trong mọi vùng rủi ro. Mục tiêu của chúng là bảo "
               "đảm thiết bị được lắp đặt và ghi chép đúng cách, sao cho việc "
               "lắp đặt phù hợp với vị trí, vị trí được ghi chép lại, và việc "
               "lắp đặt được thực hiện theo cách tạo điều kiện thuận lợi cho "
               "kiểm tra. Cần lưu ý rằng các yêu cầu về lựa chọn, vị trí và "
               "bảo vệ điện áp dụng cho cáp và ống dẫn đi ngang qua khu vực "
               "nguy hiểm ở mức độ như đối với thiết bị được lắp đặt trong khu "
               "vực nguy hiểm và đối với cáp hoặc ống dẫn cấp điện cho thiết "
               "bị đó."))

    # ---- printed p.506: 18.3.1 and 18.3.2 items 1-3.
    b.append(h3("18.3.1 Kiểm tra trước khi lắp đặt (thông số điện và vị trí "
                "vật lý)",
                "18.3.1 Pre-installation checks (electrical ratings and "
                "physical location)"))
    b.append(p("Mặc dù các thông số định mức của thiết bị đã được so sánh với "
               "các yêu cầu tại điểm lắp đặt trong giai đoạn thiết kế, nhưng "
               "rất hiếm khi không có thay đổi trong quá trình thi công và "
               "phải dự kiến rằng một số sai sót sẽ xảy ra trong thiết kế. Để "
               "đề phòng các tình huống như vậy, cần kiểm tra xem thiết bị đã "
               "chọn có phù hợp với các thông số điện và vật lý tại điểm lắp "
               "đặt hay không. Sau đây là các kiểm tra điển hình cần thực "
               "hiện:"))
    b.append(ol([
        "Nguồn điện có phù hợp với thiết bị không?",
        "Nhóm phụ của thiết bị, nếu có, có phù hợp với rủi ro thực tế không?",
        "Cấp nhiệt độ hoặc nhiệt độ bề mặt ngoài tối đa có đáp ứng các yêu cầu "
        "của khí quyển nổ đang xét không. Đặc biệt, có nguồn nhiệt nào trong "
        "khu vực lắp đặt có thể làm thiết bị nóng lên và đã được tính đến "
        "chưa, hoặc vị trí có đến mức thông gió hạn chế có thể dẫn đến quá "
        "nhiệt cho thiết bị không.",
        "Vị trí có đặc biệt bị phơi bày không và nếu có thì đã có biện pháp "
        "bảo vệ bổ sung nào để tránh hư hỏng cơ học cho thiết bị chưa?",
        "Các đầu nối cáp có phù hợp với thông số vỏ thiết bị (xếp hạng IP) "
        "không và đã lắp nút bịt phù hợp vào tất cả các lối vào cáp không sử "
        "dụng chưa?",
        "Khi thiết bị được lắp tại vị trí dự định, có dễ dàng tiếp cận để kiểm "
        "tra không và tất cả các nhãn có rõ ràng không?",
        "Tài liệu địa lý cho khu vực của nhà máy hoặc địa điểm có xác định rõ "
        "vị trí của thiết bị cùng các cáp hoặc ống dẫn nối liên kết không? Hồ "
        "sơ chi tiết của thiết bị có đầy đủ và rõ ràng không?",
        "Bảo vệ điện chống quá tải, ngắn mạch và sự cố tiếp đất có phù hợp với "
        "thiết bị không? Có đủ nhạy không?",
    ]))
    b.append(note("<b>Đặc điểm của nguyên bản: mục 3 của 18.3.1.</b> Mục này "
                  "kết thúc bằng dấu chấm, không phải dấu hỏi, dù các mục khác "
                  "là câu hỏi; câu bắt đầu ‘In particular…’ là câu tiếp nối "
                  "không được đánh số. ‘sub-grouping’ và ‘IP-rating’ giữ dấu "
                  "gạch nối như in."))
    b.append(h3("18.3.2 Khuyến nghị chung khi lắp đặt",
                "18.3.2 General installation recommendations"))
    b.append(p("Khi lắp đặt thiết bị, cần đặc biệt chú ý các điểm sau:"))
    b.append(ol([
        "Thiết bị phải được cố định chắc chắn tại vị trí dự định.",
        "Cáp phải được lắp vào các lối vào cáp như đã quy định và các lõi dây "
        "riêng lẻ trong hộp đấu dây phải được ép đầu khi cần thiết để tránh "
        "các sợi dây lỏng gây ngắn mạch.",
        "Chiều dài của đoạn dây nối (đuôi cáp) bên trong hộp đấu dây phải được "
        "giữ ở mức tối thiểu phù hợp với việc không gây ứng suất cho dây nối "
        "và với khả năng cần làm lại đầu dây một lần trong tương lai.",
        "Việc lắp đặt cáp phải sao cho, phù hợp với việc không tạo ra tình "
        "huống cáp được cố định không đầy đủ hoặc quá dễ bị hư hỏng, có đủ độ "
        "chùng để cho phép làm lại hoàn toàn cáp đến thiết bị một lần.",
        "Cáp phải được lắp trên các khay cáp đặt phù hợp (thường ở vị trí cao, "
        "dùng trần hoặc các tầng trên làm che chở bên trên) hoặc trong các "
        "hộp/kênh dẫn hoặc bên trong bụng dầm để giảm thiểu rủi ro hư hỏng cơ "
        "học.",
        "Cáp có lớp bọc thép hoặc lớp che chắn phải có vỏ cách điện tổng thể, "
        "và vỏ này phải cách điện đầy đủ với các cáp khác trong cùng kênh dẫn "
        "hoặc với khay cáp kim loại. (Trong trường hợp đặc biệt, chẳng hạn khi "
        "chỉ có một cáp được dẫn trong một kênh dẫn đơn, vỏ tổng thể này có "
        "thể không cần thiết nếu bản thân kênh dẫn đã bảo đảm cách điện.)",
        "Lối vào của cáp và ống dẫn vào thiết bị phải ở mặt bên hoặc mặt dưới "
        "nếu có khả năng thiết bị bị nước từ mưa hoặc vòi nước xịt. Nếu các "
        "đầu nối cáp hoặc lối vào ống dẫn được lắp ở phía trên của vỏ thì, trừ "
        "khi được bảo vệ khỏi ẩm, sẽ có sự tích tụ hơi ẩm quanh và có thể bên "
        "trong bất kỳ đầu nối, lối vào hoặc ống bọc bảo vệ nào, điều này thường "
        "cuối cùng dẫn đến rò rỉ chất lỏng vào vỏ thiết bị và có thể ảnh hưởng "
        "bất lợi đến mức độ an toàn do thiết bị mang lại.",
        "Vỏ bằng vật liệu dẫn điện phải được liên kết chắc chắn với bất kỳ "
        "kết cấu kim loại cục bộ nào để tránh phát tia lửa nếu dòng sự cố có "
        "thể gây ra sự chênh lệch thế giữa chúng (xem hướng dẫn về nối đất và "
        "liên kết ở phần sau).",
    ]))

    # ---- printed p.507: 18.3.2 items 4-8, 18.3.3 and 18.3.4.
    b.append(note("<b>Đặc điểm của nguyên bản: mục 6 và từ ‘once’.</b> Bản in "
                  "viết ‘trunking’ (lớp OCR đọc nhầm là ‘tnutking’); các mục 3 "
                  "và 4 dùng ‘once’ như in. Tất cả được giữ nguyên trong bản "
                  "tiếng Anh."))
    b.append(h3("18.3.3 Kiểm tra sau khi lắp đặt",
                "18.3.3 Post-installation checks"))
    b.append(p("Sau khi lắp đặt, thiết bị và các cáp nối liên kết của nó phải "
               "được kiểm tra để bảo đảm không có hư hỏng nào xảy ra trong quá "
               "trình lắp đặt, đặc biệt là với vỏ và cáp, rằng mọi nối đất và "
               "liên kết đều chắc chắn, và rằng bất kỳ bộ phận nào được cách ly "
               "với đất vẫn tiếp tục được cách ly. Cách tốt nhất để làm điều "
               "này là kiểm tra toàn diện (ban đầu) lắp đặt sau khi hoàn thành "
               "và trước khi cấp điện. Chi tiết đầy đủ của cuộc kiểm tra như "
               "vậy được đưa trong Chương 21."))
    b.append(p("Cũng sẽ cần bảo đảm hiệu quả của việc liên kết về mặt điện "
               "bằng phép đo; thông tin về vấn đề này cũng được đưa trong "
               "Chương 21."))
    b.append(h3("18.3.4 Nối đất và liên kết (kết nối với hệ thống cân bằng thế)",
                "18.3.4 Earthing and bonding (connection to the potential "
                "equalization system)"))
    b.append(p("Hai hoạt động ‘nối đất’ và ‘liên kết’ (kết nối với hệ thống cân "
               "bằng thế) là hai công việc hoàn toàn khác nhau và điều quan "
               "trọng là ý nghĩa của chúng phải được hiểu rõ."))
    b.append(note("<b>Đặc điểm của nguyên bản: equalization / equalisation.</b> "
                  "Thân bài và tiêu đề dùng ‘equalization’ theo cách viết Mỹ "
                  "(cả trong cụm ‘equipotential bonding’); chú thích của Hình "
                  "18.3 ở trang in sau dùng ‘equalisation’ theo cách viết Anh. "
                  "Cả hai được giữ nguyên."))

    # ---- printed p.508: unnumbered subheadings and Fig. 18.1.
    b.append(h4("Nối đất", "Earthing"))
    b.append(p("Nối đất là kết nối một dẫn điện với đất, thường thực hiện bằng "
               "cọc tiếp địa, để cho mạch điện có một điểm tham chiếu với đất "
               "và cho phép dòng điện trở về nguồn cấp khi không có kết nối "
               "điện trực tiếp, chẳng hạn như trường hợp nguồn cấp ba pha "
               "thông thường đến một địa điểm. Trong những trường hợp như vậy, "
               "kết nối trở về điện là qua mặt đất (xem Hình 18.1) nhưng, do "
               "thực tế là khi dòng điện rời cọc tiếp địa, kích thước của mặt "
               "đất (đóng vai trò dẫn điện) tăng nhanh làm giảm nhanh điện trở "
               "của đường về. Một độ dốc thế đáng kể có thể xuất hiện gần cọc "
               "tiếp địa, gây ra sự chênh lệch điện thế lớn trong khoảng cách "
               "ngắn (xem Hình 18.2). Vì lý do này, việc để dòng sự cố từ một "
               "sự cố của thiết bị chỉ trở về qua đất là không được chấp nhận "
               "trong các khu vực nguy hiểm, vì các chênh lệch thế phát sinh "
               "có thể làm cho các phần tử dẫn điện khác trong một khu vực nhỏ "
               "đạt những điện áp rất khác nhau, dẫn đến rủi ro không thể chấp "
               "nhận về tia lửa gây cháy và có thể gây điện giật."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘significant’.</b> Bản in viết "
                  "đúng ‘significant’ (lớp OCR đọc nhầm là ‘sigruficant’); câu "
                  "‘but, because of the fact that as the current leaves the "
                  "earth rod…’ được sao chép nguyên cả cấu trúc gọn lược. Hình "
                  "18.2 được nhắc ở đây nhưng chỉ được in ở trang sau."))
    b.append(h4("Liên kết (kết nối với hệ thống cân bằng thế)",
                "Bonding (connection to the potential equalization system)"))
    b.append(p("Thuật ngữ liên kết thực chất là dạng rút gọn của ‘liên kết đẳng "
               "thế’ và chỉ hoạt động kết nối, ví dụ, vỏ thiết bị với điểm nối "
               "đất của hệ thống thông qua các dẫn được chỉ định, nhằm bảo "
               "đảm dòng sự cố trở về nguồn một cách hiệu quả, và nối liên kết "
               "các bộ phận dẫn điện để bảo đảm, trong phạm vi có thể, rằng "
               "điện áp giữa chúng không đáng kể. Chức năng của nó tách biệt "
               "với quá trình nối đất, và việc nối giữa hai hệ thống này "
               "(ngoại trừ tại điểm nối đất của hệ thống cấp điện) không phải "
               "lúc nào cũng cần thiết để thiết bị tự bảo vệ chống lại sự cố "
               "của chính nó. Tuy nhiên, hai hệ thống này sẽ có nhiều kết nối "
               "không chủ ý, chẳng hạn như các kết nối phát sinh từ nhu cầu "
               "liên kết các bộ phận kim loại đã được nối đất."))
    b.append(fig(1, F.fig_f1801()))
    return "".join(b)


def body_en():
    b = []

    # ---- printed p.503: chapter opening. The chapter h2 is owned by the shell.
    b.append(p("<b>BS 5345, Part 1 (1989)</b><br><b>BS/EN 60079-14 (1997)</b>"
               "<br><b>BS 6467, Part 2 (1988)</b>"))
    b.append(note("<b>Source quirks: the three opening citations.</b> The print "
                  "gives ‘BS 5345, Part 1 (1989)’, ‘BS/EN 60079-14 (1997)’, "
                  "‘BS 6467, Part 2 (1988)’ in that order, with a plain hyphen "
                  "and no spaces inside the year; the PDF text layer scrambled "
                  "the order. The en-dash form ‘BS/EN 60079–14’ also appears in "
                  "the chapter's source-quirk note. The superscript numerals "
                  "¹–⁴ are printed reference markers; the numbered entries sit "
                  "in the chapter shell's reference list."))
    b.append(p("While much apparatus intended for use in explosive atmospheres "
               "is the subject of formal construction Standards and equally "
               "formal certification/approval, installation is left largely in "
               "the hands of the actual user or their contractor. This is "
               "because of the wide variety of differing situations of use "
               "which mean that only those with intimate knowledge of a "
               "particular process or location have sufficient knowledge to "
               "ensure that the installation is suitable for that process or "
               "location. Individual installations in particular locations may "
               "require variations on normal installation, maintenance and "
               "inspection procedures (such as installation of flanged "
               "flameproof enclosures which may from time to time require "
               "additional weather protection to prevent ingress of liquids or "
               "solids present in a particular environment). Thus the only "
               "practicable approach is to provide advice for activities such "
               "as installation, inspection and maintenance which cover most "
               "normal uses, and rely on those who have responsibility for "
               "particular sites to implement the recommendations as far as "
               "they are appropriate and to justify any deviation from them. "
               "Requirements for installation which have mandatory status are "
               "possible but will need to be minimal to avoid them having an "
               "adverse affect on safety in particular environments."))
    b.append(note("<b>Source quirk: ‘adverse affect on safety’.</b> The print "
                  "reads ‘affect’, not ‘effect’; retained as printed. The "
                  "Vietnamese rendering follows the intended meaning."))
    b.append(p("Accordingly installation, maintenance and inspection are "
               "currently dealt with in what are called Codes of Practice "
               "which provide recommendations as to what should be done, "
               "rather than Standards which contain rigid requirements. In "
               "case of regulatory body intervention, however, any deviation "
               "from these recommendations will need to be justified and in "
               "practice most installations comply with them completely. This "
               "situation is set to change in the near future when installation "
               "matters will fall within the control of a proposed new EU "
               "Directive¹ which is likely to call up a proposed European "
               "Standard² for installation. This Standard has mandatory "
               "requirements for compliance rather than the recommendations in "
               "current Codes. These requirements are, however, minimal and "
               "thus will need to be augmented by additional measures which "
               "will reflect particular situations."))

    # ---- printed p.504: 18.1 and 18.2.
    b.append(h3("18.1 Standards and Codes", "18.1 Standards and Codes"))
    b.append(p("In areas where explosive atmospheres of gas, vapour and mist "
               "are present installation, maintenance and inspection "
               "recommendations are included in BS 5345³ and, in areas where "
               "explosive atmospheres of dust occur, by BS 6467, Part 2⁴. The "
               "current issue of BS 5345 will shortly be replaced by BS/EN "
               "60079² which will became the installation Standard of the EU. "
               "It should be noted that this document is a Standard not a Code "
               "and contains requirements of a mandatory nature, rather than "
               "recommendations as is the current situation. For this reason a "
               "possible problem exists for the future where variation of "
               "installation requirements is currently possible for commercial "
               "reasons, or must exist for safety reasons in the case of "
               "particular installations, as such variation could be contrary "
               "to the requirements in the new Standard. This does not, "
               "however, appear at present to be a great problem as the "
               "requirements of BS/EN 60079 are considerably more basic than "
               "those in BS 5345 and not dissimilar. Thus the present "
               "installation practice, together with all the currently used "
               "variations, is unlikely to create a conflict and, where it "
               "does, any change to accommodate the new document is unlikely "
               "to create significant problems. This is because most practical "
               "variations will be in the form of additional and not "
               "variational requirements, and where this is not so any change "
               "required will be of a minor nature. The introduction of BS/EN "
               "60079 will, however, support the more formal approach of the "
               "proposed EU Health and Safety Directive¹ in this area."))
    b.append(note("<b>Source quirk: ‘which will became’.</b> The print reads "
                  "‘became’, not ‘become’, in ‘which will became the "
                  "installation Standard of the EU’; retained as printed, with "
                  "the intended meaning followed in Vietnamese. The "
                  "superscripts ³, ⁴ and ² after BS 5345, BS 6467 Part 2 and "
                  "BS/EN 60079 are printed reference markers."))
    b.append(h3("18.2 Legislation and enforcement",
                "18.2 Legislation and enforcement"))
    b.append(p("The use of the formal third-party certification/approval tool "
               "(which has historically been used as a matter of course in the "
               "case of construction of apparatus for use in gas, vapour and "
               "mist risks associated with Zone 0 and 1 within the UK) is not a "
               "feature of current installation practice in this field within "
               "the UK. This is not universally the case in all of the "
               "countries of Europe as, for example, in Germany all "
               "installations are required to be approved by a Lander (State "
               "of Federal Germany) registered expert who may be in the employ "
               "of the owner of the installation or from a third party, such as "
               "the TÜV, an inspection organization in Germany covering a wide "
               "range of activities as diverse as explosive atmosphere "
               "installations and the German Equivalent of MOT tests for cars."))
    b.append(note("<b>Source quirks: German terms.</b> The print reads ‘Lander "
                  "(State of Federal Germany)’ without an umlaut and with "
                  "‘Federal’ as printed; ‘TÜV’ is capitalised with an umlaut; "
                  "‘German Equivalent of MOT tests for cars’ has a capital "
                  "‘Equivalent’. All are retained."))
    b.append(p("The law within the UK has historically placed the onus for "
               "safety on the owner and operator of the installation and "
               "regulation has been achieved by routine visits to operating "
               "plant by the regulatory body (the Factory Inspectorate) who "
               "have wide powers to apply penalties for failure to achieve "
               "necessary standards of operation. Over recent years there has "
               "been a significant pressure to change this and produce a much "
               "more ‘front-end control’ operation of safety and this is now "
               "being reinforced by the production of a new Directive¹ in the "
               "EU, currently in development, which addresses the health and "
               "safety of workers in industry where explosive atmospheres can "
               "occur."))
    b.append(note("<b>Source note: the page-break sentence.</b> ‘front-end "
                  "control’ is printed with curly quotation marks. The "
                  "sentence beginning ‘which addresses’ at the foot of p.504 "
                  "continues on p.505 with ‘the health and safety of "
                  "workers…’ and is joined here without loss of text."))

    # ---- printed p.505: continuation, Directive items, 18.3.
    b.append(p("This Directive addresses installations in explosive "
               "atmospheres created by gases, vapours, mists and dusts and, in "
               "its draft of 1992 numbered 6430/92 EN, it requires the "
               "following actions:"))
    b.append(ol([
        "Classification of hazardous areas and their indication by signs. "
        "(Although area classification is normal in the UK there is currently "
        "no legislation specifically requiring area classification, and in "
        "specialized cases other means are currently possible. In addition, "
        "detailed identification of hazardous areas by signs is not usual in "
        "the UK at present).",
        "Formal training and appointment of those involved in installation, "
        "maintenance and control and written work instructions in all cases. "
        "(Again this is a more formal approach to that historically used and, "
        "although it will probably make little practical operational "
        "difference, it will involve much more formal documentation in respect "
        "of personnel and their duties, powers and responsibilities).",
        "Inspection of all installations by ‘experts’ before their use is "
        "permitted and the experts must be appointed and approved by the "
        "regulatory body (the Factory Inspectorate) for all specific areas in "
        "which they operate. (This is a significant formalization of operation "
        "as, even though employers are currently required to ensure that "
        "employees are competent for what they do and should carry out pre-use "
        "inspections, there is likely now to be a legal requirement to do so "
        "and the regulatory body will control those who carry out such "
        "inspections, even though they may be employed by the owner of a "
        "particular plant).",
    ]))
    b.append(note("<b>Source quirks: ‘experts’ and the draft number.</b> ‘by "
                  "‘experts’’ keeps the printed curly quotation marks; the "
                  "1992 draft Directive number ‘6430/92 EN’ is printed twice "
                  "(in the introduction and in the concluding paragraph)."))
    b.append(p("The proposed Directive (6430/92 EN) is likely to be subject to "
               "some change before it becomes law but it is clear that, in the "
               "future, the practical arrangements in respect of installation "
               "will become much more formal than at present and although it "
               "will not significantly change the current approach of many "
               "organizations, it will introduce a significant further layer "
               "of regulation and approval which will move the UK situation to "
               "one much more like that used in Germany."))
    b.append(h3("18.3 Basic installation requirements",
                "18.3 Basic installation requirements"))
    b.append(p("The following general recommendations apply to all types of "
               "apparatus installed in all zones of risk. Their objective is "
               "to ensure that apparatus is properly installed and recorded so "
               "that its installation is suitable for its location, its "
               "location is recorded, and it is installed in a manner which "
               "facilitates inspection. It should be noted that the "
               "requirements for choice, location and electrical protection "
               "apply to cables and conduits which traverse the hazardous area "
               "to the same degree that they apply to apparatus installed in "
               "the hazardous area and the cables or conduit which supply such "
               "apparatus."))

    # ---- printed p.506: 18.3.1 and 18.3.2 items 1-3.
    b.append(h3("18.3.1 Pre-installation checks (electrical ratings and "
                "physical location)",
                "18.3.1 Pre-installation checks (electrical ratings and "
                "physical location)"))
    b.append(p("Although the ratings of the apparatus have been compared with "
               "the requirements at its point of installation during the "
               "design stages it is rare that changes do not take place during "
               "construction and it must be expected that a few errors will "
               "occur during design. To cover the situation where such "
               "situations could occur a check should be made that the "
               "apparatus chosen is appropriate to the electrical and physical "
               "parameters of its point of installation. Typical of the checks "
               "which need to be made are:"))
    b.append(ol([
        "Is the electrical supply appropriate to the apparatus?",
        "Does the apparatus sub-grouping, if any, match the actual hazard?",
        "Does the temperature classification or maximum external surface "
        "temperature satisfy the requirements for the explosive atmosphere "
        "concerned. In particular, are there sources of heat in the "
        "installation locality which could cause heating of the apparatus and "
        "have these been allowed for, or is the location such that restricted "
        "ventilation could lead to overheating of the apparatus?",
        "Is the location particularly exposed and if so has additional "
        "protection been provided to protect the apparatus from mechanical "
        "damage?",
        "Are the cable glands appropriate to the apparatus enclosure "
        "specification (IP-rating) and are suitable blanking plugs fitted to "
        "all unused cable entries?",
        "When the apparatus is fitted at its planned location is it easily "
        "accessible for inspection and are all labels clearly visible?",
        "Does the geographical documentation for the area of the plant or "
        "location clearly identify the location of the apparatus and its "
        "interconnecting cables or conduits? Are records of the detail of the "
        "apparatus complete and clear?",
        "Is the electrical protection against overload, short circuit and "
        "earth fault appropriate to the apparatus? Is it sufficiently "
        "sensitive?",
    ]))
    b.append(note("<b>Source quirks: item 3 of 18.3.1.</b> Item 3 ends with a "
                  "full stop, not a question mark, although the surrounding "
                  "items are questions, and its ‘In particular…’ sentence is "
                  "unnumbered. ‘sub-grouping’ and ‘IP-rating’ keep the printed "
                  "hyphens."))
    b.append(h3("18.3.2 General installation recommendations",
                "18.3.2 General installation recommendations"))
    b.append(p("When installing apparatus the following points should be given "
               "particular attention:"))
    b.append(ol([
        "The apparatus should be firmly fixed at its intended location.",
        "Cables should be fitted to cable entries as specified and individual "
        "cores in terminal boxes should be crimped where necessary to prevent "
        "wandering wire strands causing short circuits.",
        "Lengths of leads (cable tails) within terminal boxes should be kept "
        "to a minimum consistent with not placing stress on the leads, and the "
        "possible future necessity of remaking the end of the lead once.",
        "Cable installation should be such that, consistent with not producing "
        "a situation where the cable is inadequately fixed or overly subject "
        "to damage, there is sufficient slack in the installation to permit "
        "total remaking of the cable to the apparatus once.",
        "Cables should be fitted on suitably located cable trays (normally "
        "located at high level, employing ceilings or upper floors as overhead "
        "protection) or in trunks or within the webs of girders to minimize "
        "the risk of mechanical damage.",
        "Cables with armouring or screens should have an overall insulating "
        "sheath which should adequately insulate it from other cables in a "
        "trunk or from a metallic cable tray. (In exceptional circumstances "
        "such as where only one cable is led in a single trunk this overall "
        "sheath may not be necessary if the trunking itself provides the "
        "insulation.)",
        "Cable and conduit entry to apparatus should be on the side or bottom "
        "if there is any chance of the apparatus being subjected to water by "
        "rain or hosing, etc. If cable glands or conduit entries are fitted to "
        "the top of the enclosure then, unless they are protected from "
        "moisture, there will be a build up of moisture around and possibly "
        "inside any gland, entry or protective boot which will often "
        "ultimately lead to liquid leakage into the apparatus enclosure which "
        "could adversely affect the security afforded by the apparatus.",
        "Enclosures of conducting material should be securely bonded to any "
        "exposed local structural metalwork to prevent sparking if fault "
        "currents could otherwise cause a differential potential to exist "
        "between them (see the following guidance on earthing and bonding).",
    ]))

    # ---- printed p.507: 18.3.2 items 4-8, 18.3.3 and 18.3.4.
    b.append(note("<b>Source quirks: item 6 and ‘once’.</b> Item 6 prints "
                  "‘trunking’ (the garbled OCR layer reads ‘tnutking’); items 3 "
                  "and 4 print ‘once’ as printed. All are retained."))
    b.append(h3("18.3.3 Post-installation checks",
                "18.3.3 Post-installation checks"))
    b.append(p("After installation the apparatus and its interconnecting "
               "cables should be inspected to ensure that no damage has "
               "occurred during installation, particularly to enclosures and "
               "cables, that all earthing and bonding is secure, and that any "
               "parts isolated from earth are still so isolated. The best way "
               "to do this is by a full (initial) inspection of the "
               "installation after completion and before it is energized. The "
               "full detail of such an inspection is given in Chapter 21."))
    b.append(p("It will also be necessary to ensure the effectiveness of "
               "bonding electrically by measurement and information on this "
               "is also given in Chapter 21."))
    b.append(h3("18.3.4 Earthing and bonding (connection to the potential "
                "equalization system)",
                "18.3.4 Earthing and bonding (connection to the potential "
                "equalization system)"))
    b.append(p("The two activities ‘earthing’ and ‘bonding’ (connection to the "
               "potential equalization system) refer to two quite different "
               "exercises and it is important that their meaning is clearly "
               "understood."))
    b.append(note("<b>Source quirk: equalization / equalisation.</b> The body "
                  "text and heading use the American ‘equalization’ (as does "
                  "‘equipotential bonding’), while the legend of Fig. 18.3 on a "
                  "later printed page uses the British ‘equalisation’. Both "
                  "are retained."))

    # ---- printed p.508: unnumbered subheadings and Fig. 18.1.
    b.append(h4("Earthing", "Earthing"))
    b.append(p("Earthing refers to the connection of an electrical conductor "
               "to earth, usually done with an earth rod, to give an electrical "
               "circuit a reference to earth and to allow current to return to "
               "its supply source when no direct electrical connection is "
               "present, such as is the case with a general three-phase supply "
               "to a site. The electrical return connection is, in such cases, "
               "via the ground (see Fig. 18.1) but, because of the fact that as "
               "the current leaves the earth rod, the dimensions of the ground "
               "(which is acting as a conductor) increase rapidly causing a "
               "fast reduction in return path resistance. A considerable "
               "voltage gradient may occur close to the earth rod causing "
               "significant voltage differences in short distances (see Fig. "
               "18.2). Because of this the return of any fault current from an "
               "apparatus fault via the earth alone is not acceptable in "
               "hazardous areas because the potential differentials occurring "
               "could cause other conducting elements in a given small area to "
               "achieve very different voltages, resulting in an unacceptable "
               "risk of incendive sparking and possibly electric shock."))
    b.append(note("<b>Source quirk: ‘significant’.</b> The print reads "
                  "‘significant’ correctly (the OCR layer reads ‘sigruficant’). "
                  "The clause ‘but, because of the fact that as the current "
                  "leaves the earth rod…’ is reproduced verbatim, including "
                  "its compressed grammar. Fig. 18.2 is cited here but printed "
                  "on the next page."))
    b.append(h4("Bonding (connection to the potential equalization system)",
                "Bonding (connection to the potential equalization system)"))
    b.append(p("The term bonding is really a shortened form of ‘equipotential "
               "bonding’ and refers to the activity of connecting, for "
               "example, apparatus enclosures to the point of system earth "
               "connection by designated conductors to ensure return of fault "
               "currents efficiently to their source, and interconnecting "
               "conducting parts to ensure that, as far as possible, the "
               "voltages between them are not significant. It has a separate "
               "function to the process of earthing, and connections between "
               "the two (other than at the point of supply system earthing) is "
               "not always necessary for apparatus protection against its own "
               "faults. The two will, however, have many accidental "
               "connections, such as those produced by the necessity for "
               "bonding of earthed metallic parts."))
    b.append(fig(1, F.fig_f1801()))
    return "".join(b)
