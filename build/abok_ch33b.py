# -*- coding: utf-8 -*-
"""ABOK Unit 33 - Troubleshooting.

Final prose module B: sections 33.3.3 through 33.7 (PDF pp.402-408,
printed pp.413-419), in Vietnamese and English. It owns figures 3-6
and the three-item reference list of 33.7. The integration shell
supplies the title page, the topic highlights, modules A and B, the
About the Author heading and bio, the source note and the copyright
line. Each language body has exactly eighteen h4 headings and the same
ordered sequence of markup calls.
"""
from abok_common import h4, p, ul, fig, refs
import abokfig33a as FA
import abokfig33b as F

REFS = [
    "Mostia, William L., Jr., PE. “The Art of Troubleshooting.” Control. "
    "(Volume IX, No. 2), February 1996. pp. 65 – 69.",
    "Mostia, William L., Jr., PE. Troubleshooting: A Technician’s Guide. "
    "ISA, 2000.",
    "Goettsche, L.D., editor. Maintenance of Instruments &amp; Systems. "
    "Second Edition. Practical Guides for Measurement and Control Series. "
    "ISA, 2005.",
]


def body_vi():
    b = []

    b.append(h4("33.3.3 BƯỚC 3: Phân tích thông tin",
                "33.3.3 STEP 3: Analyze the Information"))
    b.append(p("Sau khi đã thu thập thông tin, bạn phải bắt đầu phân tích "
               "để xem mình có đủ thông tin để đề xuất giải pháp hay không. "
               "Hãy bắt đầu bằng cách sắp xếp những gì bạn đã thu thập được."))
    b.append(p("Sau đó, bạn có thể phân tích vấn đề bằng cách xem lại những "
               "gì mình đã biết, cộng thêm thông tin mới đã thu thập—kết nối "
               "nguyên nhân và hệ quả, khám phá các chuỗi nhân-quả, áp dụng "
               "logic “If/Then” và “If/Then Not”, áp dụng quá trình loại trừ, "
               "và áp dụng các phương pháp phân tích hoặc logic khác có liên "
               "quan."))
    b.append(p("<b>Lập luận dựa trên trường hợp (Case-Based Reasoning)</b> "
               "Có lẽ kỹ thuật phân tích đầu tiên bạn sẽ dùng là kinh nghiệm "
               "quá khứ—bạn đã từng gặp vấn đề này trước đây. Nếu bạn đã từng "
               "gặp tình huống hay trường hợp này trước đây, thì bạn biết một "
               "giải pháp có thể có. Lưu ý rằng chúng ta nói “một giải pháp "
               "có thể có”, vì những triệu chứng tương tự đôi khi lại có "
               "nguyên nhân khác nhau, và do đó cần những giải pháp khác "
               "nhau."))
    b.append(p("<b>Phân tích “Tương tự” (“Similar To” Analysis)</b> Hãy so "
               "sánh hệ thống bạn đang làm việc với những hệ thống tương tự "
               "mà bạn đã từng xử lý trong quá khứ. Ví dụ, một bộ truyền áp "
               "suất, một bộ truyền áp suất chênh lệch và một bộ truyền mức "
               "dùng áp suất chênh lệch là những thiết bị tương tự. Các nhãn "
               "PLC khác nhau thường có nhiều điểm tương đồng đáng kể. Các "
               "liên kết truyền thông RS-485 cũng tương tự nhau ngay cả khi "
               "các thiết bị nguồn và đích rất khác nhau. Các thiết bị và hệ "
               "thống tương tự hoạt động theo những nguyên lý cơ bản như "
               "nhau và có thể gặp những vấn đề và giải pháp tương tự."))
    b.append(p("<b>Phân tích “Cái gì, Ở đâu, Khi nào” (“What, Where, When” "
               "Analysis)</b> Loại phân tích này giống như trò chơi “Hai mươi "
               "câu hỏi”. Bạn đặt câu hỏi về những gì thông tin đã thu thập "
               "có thể cho bạn biết. Đó là những câu như:"))
    b.append(ul([
        "Cái gì đang hoạt động?",
        "Cái gì không hoạt động?",
        "Cái gì là nguyên nhân của một hệ quả (triệu chứng), và cái gì "
        "không phải?",
        "Cái gì đã thay đổi?",
        "Cái gì không thay đổi?",
        "Vấn đề xảy ra ở đâu?",
        "Vấn đề không xảy ra ở đâu?",
        "Vấn đề xảy ra khi nào?",
        "Vấn đề đã không xảy ra khi nào?",
    ]))
    b.append(p("<b>Mô hình (Patterns)</b> Đôi khi các triệu chứng có thể "
               "phức tạp và phân bổ theo thời gian. Việc tìm kiếm mô hình—dù "
               "trong cách các triệu chứng diễn ra, sự thiếu hành động, hay "
               "trong thời điểm xuất hiện—đôi khi có thể giúp ích cho việc "
               "phân tích triệu chứng."))
    b.append(p("<b>Nguyên lý cơ bản (Basic Principles)</b> Hãy áp dụng các "
               "nguyên lý khoa học cơ bản để phân tích dữ liệu—chẳng hạn như "
               "dòng điện chỉ có thể chảy theo một số cách nhất định. Định "
               "luật Ohm và định luật Kirchhoff luôn đúng, khối lượng và "
               "năng lượng luôn cân bằng, các tính chất vật lý, v.v."))
    b.append(p("<b>Sổ tay hướng dẫn (The Manual)</b> Khi còn nghi ngờ, hãy "
               "đọc sổ tay! Trong đó có thể có thông tin về mạch điện, phân "
               "tích hệ thống hoặc khắc phục sự cố giúp dẫn đến giải pháp. "
               "Sổ tay cũng có thể cung cấp số đọc về điện áp, dòng điện "
               "hoặc chỉ thị, các điểm thử nghiệm và quy trình phân tích. "
               "Thường thì sổ tay có bảng hoặc sơ đồ khắc phục sự cố để hỗ "
               "trợ bạn."))
    b.append(p("<b>Phương pháp logic (Logical Methods)</b> Bây giờ bạn cần "
               "một cách tiếp cận logic để làm cho quy trình lặp đi lặp lại "
               "này thành công. Có thể áp dụng một số cách, chẳng hạn như "
               "cách tiếp cận tuyến tính và phương pháp “Chia và Chinh phục”."))
    b.append(p("Trước hết, hãy thử cách tiếp cận tuyến tính, hay còn gọi là "
               "đi từng bước một (minh họa trong Hình 33-3). Đây là một quy "
               "trình từng bước bạn thực hiện xuyên suốt hệ thống. Bước đầu "
               "tiên là quyết định điểm bắt đầu. Nếu điểm bắt đầu kiểm tra "
               "đúng, bạn hãy kiểm tra điểm tiếp theo ở phía hạ lưu trên "
               "đường tín hiệu tuyến tính. Nếu điểm thử này vẫn tốt, bạn chọn "
               "điểm tiếp theo ở phía hạ lưu của điểm thử trước, cứ thế tiếp "
               "tục. Ngược lại, nếu điểm bắt đầu bị hỏng, hãy chọn điểm bắt "
               "đầu tiếp theo ở phía thượng lưu và bắt đầu lại quy trình. "
               "Khi bạn đi xuôi dòng hay ngược dòng, mỗi bước sẽ thu hẹp phạm "
               "vi khả năng. Bất kỳ nhánh nào cũng phải được kiểm tra tại "
               "điểm khả dĩ đầu tiên ở phía hạ lưu của nhánh đó."))
    b.append(fig(3, FA.fig_f3303()))
    b.append(p("Thứ hai, “Chia và Chinh phục” là một cách tiếp cận chung "
               "được minh họa trong Hình 33-4. Bạn chọn một điểm khả dĩ, "
               "thường là điểm giữa của hệ thống, và kiểm tra nó. Nếu kết "
               "quả kiểm tra xấu, phần thượng lưu của hệ thống chứa bộ phận "
               "bị lỗi. Phần thượng lưu sau đó được chia làm hai và hệ thống "
               "được kiểm tra tại điểm chia. Nếu, ngược lại, kết quả kiểm tra "
               "tốt, phần hạ lưu chứa bộ phận hỏng. Hãy chia đôi phần đó, và "
               "cứ thế, cho đến khi tìm ra nguyên nhân của vấn đề."))
    b.append(fig(4, F.fig_f3304()))

    b.append(h4("33.3.4 Bước 4: Xác định thông tin đã đầy đủ chưa",
                "33.3.4 Step 4: Determine Sufficiency of Information"))
    b.append(p("Khi bạn đang thu thập thông tin, làm thế nào để biết mình "
               "đã có đủ? Bạn có thể xác định nguyên nhân và đề xuất giải "
               "pháp để giải quyết vấn đề không? Đây là một điểm quyết định "
               "để chuyển sang bước tiếp theo là đề xuất giải pháp."))

    b.append(h4("33.3.5 Bước 5: Đề xuất giải pháp",
                "33.3.5 Step 5: Propose a Solution"))
    b.append(p("Khi bạn tin rằng mình đã xác định được nguyên nhân của vấn "
               "đề, hãy đề xuất giải pháp. Trên thực tế, bạn có thể đề xuất "
               "một số giải pháp dựa trên phân tích của mình. Thông thường "
               "giải pháp được đề xuất sẽ là tháo bỏ và thay thế (hoặc sửa "
               "chữa) một bộ phận hỏng. Tuy nhiên, trong một số trường hợp, "
               "đề xuất của bạn có thể không mang lại sự chắc chắn hoàn toàn "
               "là đã giải quyết được vấn đề và sẽ cần được kiểm tra. Nếu "
               "bạn có một số giải pháp khả thi, hãy đề xuất chúng theo thứ "
               "tự xác suất thành công. Nếu các xác suất này xấp xỉ bằng "
               "nhau, hoặc có các giới hạn vận hành khác phát huy tác dụng, "
               "bạn có thể dùng các tiêu chí khác. Bạn có thể đề xuất các "
               "giải pháp theo thứ tự từ dễ nhất đến khó nhất. Trong những "
               "trường hợp khác, có thể phát sinh chi phí (chi phí nhân "
               "công, chi phí vật tư tiêu hao, mất sản xuất, v.v.) khi thử "
               "các giải pháp khác nhau; bạn có thể đề xuất thử phương án "
               "chi phí thấp nhất nhưng vẫn khả thi."))
    b.append(p("Đừng thử nhiều giải pháp cùng một lúc. Điều này được gọi là "
               "“Cách tiếp cận Shotgun” (“Shotgun Approach”) và thường chỉ "
               "làm vấn đề thêm rối. Ban quản lý đôi khi thúc ép dùng cách "
               "tiếp cận dạng shotgun vì giới hạn thời gian hoặc vận hành, "
               "nhưng bạn nên chống lại điều đó. Với một chút phân tích, bạn "
               "có thể giải quyết vấn đề và đáp ứng các ràng buộc của ban "
               "quản lý với chi phí thấp hơn. Với cách tiếp cận shotgun, bạn "
               "có thể thấy mình không biết cái gì đã khắc phục được vấn đề, "
               "và chi phí sẽ cao hơn cả trước mắt lẫn về lâu dài. Nếu không "
               "biết cái gì đã sửa được vấn đề, bạn có thể sẽ bị lặp lại "
               "lỗi đó."))
    b.append(p("Cũng đừng vội vàng chấp nhận giải pháp thỏa hiệp do một "
               "“ủy ban” đề xuất. Hãy xem xét câu chuyện nổi tiếng “Chuyến đi "
               "đến Abilene” (“Trip to Abilene”), minh họa cho khái niệm "
               "“tư duy nhóm” (“group think”)—đối lập với sự cộng hưởng. "
               "Trong câu chuyện, một số người đang cân nhắc đi Abilene, dù "
               "không ai trong họ thực sự muốn đi. Thế nhưng cuối cùng họ lại "
               "đến Abilene, vì ai trong nhóm cũng nghĩ người khác muốn đi "
               "Abilene. Điều này đôi khi xảy ra trong khắc phục sự cố khi "
               "một ủy ban họp lại để “hỗ trợ” người khắc phục sự cố và ủy "
               "ban bị lạc hướng bởi chuyến đi đến Abilene."))

    b.append(h4("33.3.6 Bước 6: Kiểm tra giải pháp đã đề xuất",
                "33.3.6 Step 6: Test The Proposed Solution"))
    b.append(p("Sau khi một giải pháp, hoặc sự kết hợp của các giải pháp, đã "
               "được đề xuất, nó phải được kiểm tra để xem liệu phân tích "
               "của bạn về vấn đề có đúng không."))
    b.append(p("<b>Giải pháp cụ thể so với giải pháp tổng quát (Specific "
               "Versus General Solutions)</b> Tuy nhiên, hãy cẩn trọng với "
               "các giải pháp cụ thể cho những vấn đề mang tính tổng quát "
               "hơn. Ở bước này, bạn phải xác định xem giải pháp cần thiết "
               "có tổng quát hơn giải pháp cụ thể đã đề xuất hay không. "
               "Trong hầu hết các trường hợp, giải pháp cụ thể là sửa chữa "
               "hoặc thay thế thiết bị hỏng, nhưng điều đó có thể không "
               "giải quyết được vấn đề."))
    b.append(p("Nhưng điều gì sẽ xảy ra nếu việc thay thế một thiết bị chỉ "
               "khiến thiết bị mới cũng bị hỏng? Giả sử một thiết bị có "
               "đường tín hiệu rất dài bị hư hại do xung quá tải sét. Giải "
               "pháp cụ thể sẽ là thay thế thiết bị; giải pháp tổng quát có "
               "thể là lắp thêm bảo vệ chống xung quá tải cho thiết bị đó."))
    b.append(p("<b>Quy trình lặp lại (The Iterative Process)</b> Nếu giải "
               "pháp đã đề xuất và kiểm tra không đúng, hãy quay lại Bước 3, "
               "“Phân tích thông tin”. Có thể bạn đã đi sai ở đâu? Nếu tìm ra "
               "lỗi của mình, hãy chuyển sang đề xuất một giải pháp khác. Nếu "
               "không, hãy lùi lại Bước 2, “Thu thập thông tin”. Đã đến lúc "
               "thu thập thêm thông tin để dẫn đến giải pháp đúng."))

    b.append(h4("33.3.7 Bước 7: Sửa chữa",
                "33.3.7 Step 7: The Repair"))
    b.append(p("Trong bước sửa chữa, hãy thực hiện giải pháp bạn đã đề xuất. "
               "Trong một số trường hợp, việc kiểm tra giải pháp đồng thời "
               "là sửa chữa, như khi thay thế một bộ truyền—vừa kiểm tra giải "
               "pháp vừa khắc phục sự cố. Ngay cả trong trường hợp đó, nhìn "
               "chung vẫn còn công việc bổ sung cần làm, chẳng hạn như gắn "
               "nhãn, cập nhật cơ sở dữ liệu và cập nhật hồ sơ bảo trì, để "
               "hoàn tất việc sửa chữa. Hãy ghi chép lại việc sửa chữa để "
               "những lần khắc phục sự cố sau dễ dàng hơn."))

    b.append(h4("33.4 Hỗ trợ của nhà cung cấp: Lợi ích và cạm bẫy",
                "33.4 Vendor Assistance: Advantages and Pitfalls"))
    b.append(p("Đôi khi cần đưa nhà cung cấp vào quá trình khắc phục sự cố, "
               "hoặc trực tiếp hoặc qua điện thoại. Nhân viên dịch vụ của "
               "nhà sản xuất có thể rất hữu ích (và mang lại trải nghiệm học "
               "hỏi), nhưng một số người lại vội đổ lỗi cho các bộ phận khác "
               "của hệ thống (không phải của họ) khi không tìm ra lỗi "
               "gì—trong một số trường hợp, thậm chí trước cả khi họ kiểm tra "
               "hệ thống của chính mình. Đừng để nhà cung cấp thoát trách "
               "nhiệm khi đang giải quyết vấn đề chỉ vì họ nói đó không phải "
               "là thiết bị của họ. Hãy đặt câu hỏi và bắt họ biện minh cho "
               "lập trường của mình."))

    b.append(h4("33.5 Các phương pháp khắc phục sự cố khác",
                "33.5 Other Troubleshooting Methods"))
    b.append(p("Còn có những loại phương pháp khắc phục sự cố khác bổ trợ "
               "cho khung logic/phân tích. Một số phương pháp đó là Thay "
               "thế, Chèn lỗi, “Loại bỏ và Chinh phục,” “Vòng tròn xe ngựa,” "
               "“Từ phức tạp đến đơn giản,” “Đặt bẫy,” Tham vấn, Trực giác và "
               "Tư duy “Ngoài khuôn khổ”."))

    b.append(h4("33.5.1 Phương pháp thay thế",
                "33.5.1 The Substitution Method"))
    b.append(p("Phương pháp thay thế dùng một bộ phận tốt đã biết thay cho "
               "một bộ phận bị nghi là hỏng. Đối với các hệ thống dạng mô-đun "
               "hoặc hệ thống có bộ phận dễ thay thế, việc thay thế có thể "
               "cho thấy bộ phận nào là nguyên nhân gây ra vấn đề. Trước hết, "
               "hãy xác định vấn đề, thu thập thông tin và phân tích giống "
               "như bạn làm trong khung khắc phục sự cố chung. Sau đó, chọn "
               "một ứng viên thay thế khả dĩ và thay vào đó một bộ phận tốt "
               "đã biết. Bằng cách thay thế từng bộ phận cho đến khi tìm ra "
               "vấn đề, phương pháp thay thế có thể phát hiện lỗi ngay cả "
               "khi không có ứng viên rõ ràng hay chỉ có một vùng nghi ngờ "
               "mơ hồ. Một vấn đề tiềm ẩn của việc thay thế là nguyên nhân ở "
               "cấp cao hơn có thể làm hỏng bộ phận thay thế ngay khi bạn "
               "lắp nó vào, hoặc một xung quá tải (chẳng hạn như sét) có thể "
               "đã gây ra hư hỏng và cách sửa của bạn chỉ là tạm thời. Việc "
               "dùng phương pháp này có thể làm tăng chi phí bảo trì chung do "
               "chi phí mô-đun bổ sung và chi phí tồn kho các mô-đun thay "
               "thế."))

    b.append(h4("33.5.2 Phương pháp chèn lỗi",
                "33.5.2 The Fault Insertion Method"))
    b.append(p("Đôi khi bạn có thể chèn một lỗi thay vì một tín hiệu hoặc "
               "giá trị tốt đã biết và xem hệ thống phản ứng thế nào. Ví dụ, "
               "khi một giao diện truyền thông phần mềm thường xuyên bị "
               "treo, bạn có thể nghi ngờ giao diện đó không phản ứng đúng "
               "với thời gian chờ I/O. Bạn có thể kiểm tra điều này bằng "
               "cách chèn một lỗi—thời gian chờ I/O."))

    b.append(h4("33.5.3 Phương pháp “Loại bỏ và Chinh phục”",
                "33.5.3 The “Remove and Conquer” Method"))
    b.append(p("Đối với các hệ thống liên kết lỏng có nhiều thiết bị độc "
               "lập, việc lần lượt loại bỏ từng thiết bị có thể giúp bạn tìm "
               "ra một số loại vấn đề. Ví dụ, nếu một liên kết truyền thông "
               "với 10 thiết bị độc lập trao đổi với máy tính không hoạt động "
               "đúng, bạn có thể tháo từng hộp một cho đến khi tìm ra hộp gây "
               "lỗi. Sau khi thiết bị gây vấn đề đã được xác định và sửa "
               "chữa, các thiết bị đã tháo ra nên được lắp lại từng cái một "
               "để xem có phát sinh vấn đề nào khác không."))
    b.append(p("Kỹ thuật “Loại bỏ và Chinh phục” đặc biệt hữu ích khi một "
               "hệ thống truyền thông được lắp đặt không đúng cách hoặc "
               "vượt quá thông số thiết kế. Ví dụ, có thể có quá nhiều hộp "
               "trên một liên kết truyền thông, cáp quá dài, cáp không đồng "
               "loại, lắp cáp sai, trở kháng không phù hợp hoặc quá nhiều bộ "
               "lặp. Trong những tình huống đó, có thể ngắt kết nối từng đoạn "
               "của hệ thống truyền thông để xem điều gì xảy ra."))
    b.append(p("Một kỹ thuật tương tự, “Cộng lại và Chinh phục” (“Add Back "
               "and Conquer”), nghĩa là tháo tất cả các hộp rồi thêm chúng "
               "lại từng cái một cho đến khi bạn tìm ra nguyên nhân của vấn "
               "đề."))

    b.append(h4("33.5.4 Phương pháp “Vòng tròn xe ngựa”",
                "33.5.4 The “Circle the Wagons” Method"))
    b.append(p("Khi bạn tin rằng nguyên nhân của vấn đề nằm bên ngoài thiết "
               "bị hoặc hệ thống, hãy thử kỹ thuật “Vòng tròn xe ngựa”. Hãy "
               "vẽ một vòng tròn hay ranh giới tưởng tượng quanh thiết bị "
               "hoặc hệ thống; sau đó xem những giao diện nào (như tín hiệu, "
               "nguồn điện, tiếp địa, môi trường và EMI) cắt ngang vòng tròn "
               "đó. Rồi cô lập và kiểm tra từng điểm giao cắt ranh giới. "
               "Thường thì đây chỉ là một bài tập trong đầu giúp bạn nghĩ "
               "về các ảnh hưởng bên ngoài, từ đó dẫn đến giải pháp. Hình "
               "33-5 và Hình 33-6 minh họa khái niệm này."))
    b.append(fig(5, F.fig_f3305()))
    b.append(fig(6, F.fig_f3306()))

    b.append(h4("33.5.5 Chúng ta sẽ đi đặt bẫy",
                "33.5.5 A Trapping We Shall Go"))
    b.append(p("Đôi khi một sự kiện kích hoạt hoặc gây ra vấn đề lại không "
               "được báo động, hoặc là một xung quá tải thoáng qua, hoặc "
               "xảy ra quá nhanh đến mức hệ thống không kịp ghi nhận. Điều "
               "này khá giống như việc có một con chuột trong nhà bạn. Nhìn "
               "chung bạn không thấy nó, nhưng bạn thấy những gì nó đã làm."))
    b.append(p("Làm thế nào để bắt con chuột? Bạn đặt một cái bẫy. Trong các "
               "hệ thống tinh vi, bạn có thể có khả năng đặt thêm các báo "
               "động hoặc nhận diện xu hướng để giúp truy tìm nguyên nhân "
               "của vấn đề. Với các hệ thống đơn giản hơn, bạn có thể phải "
               "dùng thiết bị thử nghiệm bên ngoài hoặc tự chế một cái bẫy. "
               "Nếu có phần mềm liên quan, bạn có thể phải tạo các bẫy phần "
               "mềm gồm logic hoặc mã bổ sung để phát hiện xung quá tải "
               "thoáng qua hoặc lỗi phần mềm."))

    b.append(h4("33.5.6 Phương pháp Từ phức tạp đến đơn giản",
                "33.5.6 The Complex-to-Simple Method"))
    b.append(p("Nhiều vòng điều khiển và hệ thống có thể có các mức vận hành "
               "hay mức độ phức tạp khác nhau với mức độ tinh vi thay đổi. "
               "Một phương pháp khắc phục sự cố là chia nhỏ hệ thống từ "
               "phức tạp đến đơn giản. Điều này đòi hỏi tìm ra các bộ phận "
               "đơn giản hoạt động để tạo nên chỉnh thể. Khi đã tìm ra “bộ "
               "phận” đơn giản nhất không hoạt động, bạn có thể đánh giá bộ "
               "phận đó hoặc, nếu cần, bắt đầu từ một bộ phận tốt đã biết và "
               "“xây dựng lại” hệ thống cho đến khi tìm ra vấn đề."))

    b.append(h4("33.5.7 Tham vấn", "33.5.7 Consultation"))
    b.append(p("Tham vấn, còn gọi là kỹ thuật “cái đầu thứ ba” (“third "
               "head”), nghĩa là bạn dùng người thứ ba—có thể là người từ "
               "phòng ban khác hoặc một chuyên gia tư vấn bên ngoài—có "
               "kiến thức sâu về hệ thống hoặc về nguyên lý khắc phục sự cố. "
               "Người này có thể không trực tiếp giải quyết vấn đề, nhưng "
               "có thể đặt câu hỏi làm lộ rõ nguyên nhân hoặc gợi ý những ý "
               "tưởng mới cho bạn. Quá trình này cho phép bạn lùi lại trong "
               "các cuộc thảo luận, đôi khi giúp bạn phân biệt được cái cây "
               "với khu rừng. Điều then chốt là biết khi nào mình đã chạm "
               "đến giới hạn của cuộc điều tra và cần thêm sự giúp đỡ hoặc "
               "góc nhìn khác."))

    b.append(h4("33.5.8 Trực giác", "33.5.8 Intuition"))
    b.append(p("Trực giác có thể là một công cụ mạnh mẽ. Điều mà nhiều người "
               "gọi là “trực giác” trong khắc phục sự cố chắc chắn cải thiện "
               "theo kinh nghiệm. Trong lúc khắc phục sự cố hoặc giải quyết "
               "vấn đề, những sợi suy nghĩ trong ý thức hoặc tiềm thức của "
               "bạn có thể hình thành, và một trong số đó có thể dẫn bạn đến "
               "giải pháp. Bạn càng có nhiều kinh nghiệm, càng có nhiều sợi "
               "suy nghĩ hình thành trong quá trình khắc phục sự cố. Bạn có "
               "thể rèn luyện trực giác không? Kinh nghiệm cho thấy là có, "
               "nhưng mức độ thành công thay đổi từ người này sang người "
               "khác và từ kỹ thuật này sang kỹ thuật khác. Hãy tìm cái phù "
               "hợp với bạn!"))

    b.append(h4("33.5.9 Tư duy “Ngoài khuôn khổ”",
                "33.5.9 “Out-of-the-Box” Thinking"))
    b.append(p("Những vấn đề khó có thể đòi hỏi các cách tiếp cận khác ngoài "
               "các phương pháp khắc phục sự cố thông thường hay truyền "
               "thống. Cụm từ “out-of-the-box thinking” từng là một từ thông "
               "dụng dành cho các chuyên gia tư vấn tổ chức trong thập niên "
               "1990. Tư duy “Ngoài khuôn khổ” nghĩa là tiếp cận vấn đề từ "
               "một góc nhìn mới, không bị giới hạn bởi những cách suy nghĩ "
               "quen thuộc."))
    b.append(p("Vấn đề khi dùng cách tiếp cận này là “góc nhìn” khắc phục "
               "sự cố của chúng ta thường được hình thành theo hướng thực "
               "dụng, tức là cái đã từng hiệu quả trước đây; việc thay đổi "
               "đôi khi có thể khó khăn."))
    b.append(p("Làm thế nào để rèn luyện tư duy “ngoài khuôn khổ”? Làm sao "
               "để thay đổi góc nhìn nhằm tìm một cách khác để giải quyết "
               "vấn đề? Dưới đây là một số câu hỏi có thể giúp ích:"))
    b.append(ul([
        "Có cách nào khác để nhìn nhận vấn đề không?",
        "Có thể chia vấn đề theo cách khác không?",
        "Có thể dùng những nguyên lý khác để phân tích vấn đề không?",
        "Việc phân tích cái hoạt động thay vì cái không hoạt động có giúp "
        "giải quyết vấn đề không?",
        "Có thể dùng một điểm bắt đầu khác để phân tích vấn đề không?",
        "Bạn có đang nhìn một mảnh quá nhỏ của bức tranh ghép không? "
        "Hay quá lớn?",
        "Có thông tin nào trong số những thông tin làm cơ sở cho phân tích "
        "bị sai, bị hiểu nhầm, hoặc cần được nhìn theo cách khác không?",
        "Có thể hình dung vấn đề theo cách khác không?",
        "Có một “hộp” nào khác có điểm tương tự và có thể mang lại góc "
        "nhìn khác không?",
    ]))

    b.append(h4("33.6 Tóm tắt", "33.6 Summary"))
    b.append(p("Mặc dù khắc phục sự cố là một nghệ thuật, nó cũng dựa trên "
               "các nguyên lý khoa học và là một kỹ năng được phát triển, "
               "vừa có thể huấn luyện được vừa phát triển qua kinh nghiệm "
               "chất lượng. Một cách tiếp cận có tổ chức và logic là cần "
               "thiết để thành công, và có thể đạt được bằng cách tuân theo "
               "một khung logic, được bổ sung bằng các kỹ thuật tổng quát "
               "như Thay thế, “Loại bỏ và Chinh phục,” “Vòng tròn xe ngựa,” "
               "và tư duy “Ngoài khuôn khổ”."))

    b.append(h4("33.7 Tài liệu tham khảo", "33.7 References"))
    b.append(refs(REFS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("33.3.3 STEP 3: Analyze the Information",
                "33.3.3 STEP 3: Analyze the Information"))
    b.append(p("Once you have collected information, you must start analyzing "
               "it to see if you have enough to propose a solution. Begin by "
               "organizing what you have collected."))
    b.append(p("You then can analyze the problem by reviewing what you already "
               "know, plus the new information you have "
               "gathered—connecting causes and effects, exploring causal "
               "chains, applying “If/Then” and “If/Then Not” logic, applying "
               "the process of elimination, and applying other relevant "
               "analytical or logical methods."))
    b.append(p("<b>Case-Based Reasoning</b> Probably the first analytical "
               "technique that you will use is past experience—you have seen "
               "the same problem before. If you have seen this situation or "
               "case before, then you know a possible solution. Note that we "
               "say “a possible solution” because similar symptoms sometimes "
               "have different causes and hence different solutions."))
    b.append(p("<b>“Similar To” Analysis</b> Compare the system you are "
               "working on to similar systems you have worked on in the past. "
               "For example, a pressure transmitter, a differential pressure "
               "transmitter, and a differential pressure level transmitter "
               "are similar instruments. Different PLC brands often have "
               "considerable similarities. RS-485 communication links are "
               "similar even on very different source and destination "
               "instruments. Similar instruments and systems operate on the "
               "same basic principles and have potentially similar problems "
               "and solutions."))
    b.append(p("<b>“What, Where, When” Analysis</b> This type of analysis "
               "resembles the “Twenty Questions” game. You ask questions "
               "about what the gathered information may tell you. These are "
               "questions such as:"))
    b.append(ul([
        "What is working?",
        "What is not working?",
        "What is a cause of an effect (symptom) and what is not?",
        "What has changed?",
        "What has not changed?",
        "Where does the problem occur?",
        "Where does it not occur?",
        "When did the problem occur?",
        "When did it not occur?",
    ]))
    b.append(p("<b>Patterns</b> Symptoms can sometimes be complex and can be "
               "distributed over time. Looking for patterns either in symptom "
               "actions or lack of action or in time of occurrence can "
               "sometimes help in the analysis of symptoms."))
    b.append(p("<b>Basic Principles</b> Apply basic scientific principles to "
               "analyze data—such as electrical current can only flow certain "
               "ways. Ohm’s and Kirchhoff’s Laws always work, mass and energy "
               "always balance, physical properties, etc."))
    b.append(p("<b>The Manual</b> When in doubt, read the manual! It may have "
               "information on circuits, system analysis, or troubleshooting "
               "that can lead to a solution. It may also provide voltage, "
               "current, or indicator readings, test points, and analytical "
               "procedures. Often manuals have troubleshooting tables or "
               "charts to assist you."))
    b.append(p("<b>Logical Methods</b> Now you will need a logical approach "
               "to make this iterative procedure successful. Several "
               "approaches, such the linear approach and the “Divide and "
               "Conquer” method, may apply."))
    b.append(p("First, try the linear or walk-through approach. This is a "
               "step-by-step process (illustrated in Figure 33-3) that you "
               "follow through a system. The first step is to decide on an "
               "entry point. If the entry point tests correctly, then you "
               "test the next point downstream in a linear signal path. If "
               "this test point is all right, then you choose the next point "
               "downstream of the previous test point, and so on. "
               "Conversely, if the entry point is found to be bad, choose the "
               "next entry point upstream and begin the process again. As you "
               "move downstream or upstream, each step narrows down the "
               "possibilities. Any branches must be tested at the first "
               "likely point downstream of the branch."))
    b.append(fig(3, FA.fig_f3303()))
    b.append(p("Second, “Divide and Conquer” is a general approach that is "
               "illustrated in Figure 33-4. You choose a likely point, or "
               "commonly the midpoint of the system, and test it. If it tests "
               "bad, then the upstream section of the system contains the "
               "faulty part. The upstream section is then divided in two "
               "parts and the system is tested at the dividing point. If, on "
               "the other hand, the test is good, the downstream section "
               "contains the bad part. Divide that in two, and so on, until "
               "the cause of the problem has been found."))
    b.append(fig(4, F.fig_f3304()))

    b.append(h4("33.3.4 Step 4: Determine Sufficiency of Information",
                "33.3.4 Step 4: Determine Sufficiency of Information"))
    b.append(p("When you are gathering information, how do you know that you "
               "have enough? Can you determine a cause and propose a solution "
               "to solve the problem? This is a decision point for moving on "
               "to the next step of proposing a solution."))

    b.append(h4("33.3.5 Step 5: Propose a Solution",
                "33.3.5 Step 5: Propose a Solution"))
    b.append(p("When you believe you have determined the cause of the problem, "
               "propose a solution. In fact, you may propose several "
               "solutions, based on your analysis. Usually the proposed "
               "solution will be to remove and replace (or repair) a bad "
               "part. In some cases, however, your proposal may not offer "
               "complete certainty of solving the problem and will have to be "
               "tested. If you have several possible solutions, propose them "
               "in the order of their probability of success. If this is "
               "roughly equal, or other operational limitations come into "
               "play, you can use other criteria. You might propose solutions "
               "in the order of the easiest to the most difficult. In other "
               "cases, there may be cost penalties (labor costs, cost of "
               "consumable parts, lost production, etc.) associated with "
               "trying various solutions; you may propose to try the least "
               "costly but viable option."))
    b.append(p("Do not try several solutions at once. This is called the "
               "“Shotgun Approach” and will typically only confuse the "
               "issue. Management will sometimes push for a shotgun approach "
               "due to time or operational constraints, but you should resist "
               "it. With a little analytical work, you may be able to solve "
               "the problem and meet management constraints at a lower cost. "
               "With the shotgun approach, you may find you do not know what "
               "fixed the problem, and it will be more costly both "
               "immediately and in the long term. If you do not know what "
               "fixed the problem, you may be doomed to repeat it."))
    b.append(p("Do not rush to a compromise solution proposed by a "
               "“committee,” either. Consider the well-known “Trip to "
               "Abilene” story, illustrating the “group think” concept that "
               "is the opposite of synergy. In the story, some people are "
               "considering going to Abilene, though none of them really "
               "wants to go. They end up in Abilene, however, because everyone "
               "in the group figures everyone else wants to go to Abilene. "
               "This sometimes occurs in troubleshooting when a committee "
               "gets together to “assist” the troubleshooter and the "
               "committee gets side tracked by a trip to Abilene."))

    b.append(h4("33.3.6 Step 6: Test The Proposed Solution",
                "33.3.6 Step 6: Test The Proposed Solution"))
    b.append(p("Once a solution, or combination of solutions, has been "
               "proposed, it must be tested to see if your analysis of the "
               "problem is correct."))
    b.append(p("<b>Specific Versus General Solutions</b> However, be careful "
               "of specific solutions to more general problems. At this step, "
               "you must determine if the solution needed is more general "
               "than the specific one proposed. In most cases, a specific "
               "solution will be repairing or replacing the bad instrument, "
               "but that may not solve the problem."))
    b.append(p("But what if replacing an instrument only results in the new "
               "instrument going bad? Suppose an instrument with very long "
               "signal lines sustains damage from lightning transients. The "
               "specific solution would be replacing the instrument; the "
               "general solution might be to install transient protection on "
               "the instrument as well."))
    b.append(p("<b>The Iterative Process</b> If the proposed and tested "
               "solution is not the correct one, then return to Step 3, "
               "“Analyze the Information.” Where might you have gone astray? "
               "If you find your mistake, then move on to propose another "
               "solution. If not, move back to Step 2, “Collect Information.” "
               "It is time to gather more information that will lead you to "
               "the real solution."))

    b.append(h4("33.3.7 Step 7: The Repair",
                "33.3.7 Step 7: The Repair"))
    b.append(p("In the repair step, implement the solution you have proposed. "
               "In some cases, testing a solution results in the repair, as "
               "in replacing a transmitter, which both tests the solution "
               "and repairs the problem. Even in this case, there will "
               "generally be some additional work to be done, such as "
               "tagging, updating the database, and updating maintenance "
               "records, in order to complete the repair. Document the repair "
               "so future troubleshooting is made easier."))

    b.append(h4("33.4 Vendor Assistance: Advantages and Pitfalls",
                "33.4 Vendor Assistance: Advantages and Pitfalls"))
    b.append(p("Sometimes it is necessary to involve vendors in "
               "troubleshooting, either directly or by phone. "
               "Manufacturer’s service personnel can be very helpful (and "
               "can provide a learning experience), but some are quick to "
               "blame other parts of the system (not their own) when they "
               "cannot find anything wrong—in some cases before they have "
               "even checked out their own system. Do not let vendors off the "
               "hook when trying to solve a problem just because they say it "
               "is not their equipment. Ask questions and make them justify "
               "their position."))

    b.append(h4("33.5 Other Troubleshooting Methods",
                "33.5 Other Troubleshooting Methods"))
    b.append(p("There are other types of troubleshooting methods available "
               "which complement the logical/analytical framework. Some of "
               "these are Substitution, Fault Insertion, “Remove and "
               "Conquer,” “Circle the Wagons,” “Complex-to-Simple,” "
               "“Trapping,” Consultation, Intuition, and “Out-of-the-Box” "
               "Thinking."))

    b.append(h4("33.5.1 The Substitution Method",
                "33.5.1 The Substitution Method"))
    b.append(p("The substitution method substitutes a known good component "
               "for a suspected bad component. For modularized systems or "
               "those with easily replaceable components, substitution may "
               "reveal the component that is the cause of the problem. First, "
               "define the problem and gather information and analyze just "
               "as you do in the generic troubleshooting framework. Then, "
               "select a likely replacement candidate and substitute a known "
               "good component for it. By substituting components until the "
               "problem is found, the substitution method may find problems "
               "even where there is no likely candidate or only a vague area "
               "of suspicion. One potential problem with substitution is a "
               "higher-level cause can damage the replacement component as "
               "soon as you install it, or a transient (such as lightning) "
               "may have caused the failure and your fix may only be "
               "temporary. The use of this method can raise the overall "
               "maintenance cost due to extra module cost and the cost of "
               "inventory of replacement modules."))

    b.append(h4("33.5.2 The Fault Insertion Method",
                "33.5.2 The Fault Insertion Method"))
    b.append(p("Sometimes you can insert a fault instead of a known good "
               "signal or value and see how the system responds. For example, "
               "when a software communication interface is periodically "
               "locking up, you may suspect that the interface is not "
               "responding to an I/O timeout properly. You can test this by "
               "inserting a fault—an I/O timeout."))

    b.append(h4("33.5.3 The “Remove and Conquer” Method",
                "33.5.3 The “Remove and Conquer” Method"))
    b.append(p("For loosely coupled systems that have multiple independent "
               "devices, removing the devices one at a time may help you find "
               "certain types of problems. For example, if a communication "
               "link with 10 independent devices talking to a computer is "
               "not communicating properly, you might remove the boxes one "
               "at a time until the offending box is found. Once the problem "
               "device has been detected and repaired, the removed devices "
               "should be reinstalled one at a time to see if any other "
               "problems occur."))
    b.append(p("The “Remove and Conquer” technique is particularly useful "
               "when a communication system has been put together incorrectly "
               "or exceeds system design specifications. For example, there "
               "might be too many boxes on a communication link, cables that "
               "are too long, cable mismatches, wrong cable installation, "
               "impedance mismatches, or too many repeaters. In these "
               "situations, sections of the communication system can be "
               "disconnected to see what happens."))
    b.append(p("A similar technique, “Add Back and Conquer,” means removing "
               "all the boxes and adding them back one by one until you find "
               "the cause of the problem."))

    b.append(h4("33.5.4 The “Circle the Wagons” Method",
                "33.5.4 The “Circle the Wagons” Method"))
    b.append(p("When you believe the cause of a problem is external to the "
               "device or system, try the “Circle the Wagons” technique. "
               "Draw an imaginary circle or boundary around the device or "
               "system; then see what interfaces (such as signals, power, "
               "grounding, environmental, and EMI) cross the circle. Then, "
               "isolate and test each boundary crossing. Often this is just "
               "a mental exercise that helps you think about external "
               "influences, which then leads to a solution. Figures 33-5 and "
               "33-6 illustrate this concept."))
    b.append(fig(5, F.fig_f3305()))
    b.append(fig(6, F.fig_f3306()))

    b.append(h4("33.5.5 A Trapping We Shall Go",
                "33.5.5 A Trapping We Shall Go"))
    b.append(p("Sometimes an event that triggers or causes the problem is not "
               "alarmed, or is a transient, or happens so fast the system "
               "cannot catch it. This is somewhat like akin to having a mouse "
               "in your house. You generally cannot see it, but you can see "
               "what it has done."))
    b.append(p("How do you catch the mouse? You set a trap. In sophisticated "
               "systems, you may have the ability to set additional alarms "
               "or identify trends to help track down the cause of the "
               "problem. For less sophisticated systems, you may have to use "
               "external test equipment or build a trap. If software is "
               "involved, you may have to build software traps that involve "
               "additional logic or code to detect the transient or bug."))

    b.append(h4("33.5.6 The Complex-to-Simple Method",
                "33.5.6 The Complex-to-Simple Method"))
    b.append(p("Many control loops and systems may have different levels of "
               "operation or complexity with varying levels of "
               "sophistication. One troubleshooting method is to break "
               "systems down from complex to simple. This involves finding "
               "the simple parts that function to make the whole. Once you "
               "find the simplest non-functioning “part,” you can evaluate "
               "the non-functioning part or, if necessary, you can start at "
               "a simple known good part and “rebuild” the system until you "
               "can find the problem."))

    b.append(h4("33.5.7 Consultation", "33.5.7 Consultation"))
    b.append(p("Consultation, also known as the “third head” technique, "
               "means you use a third person, perhaps someone from another "
               "department, or an outside consultant, with advanced "
               "knowledge about the system or the principles for "
               "troubleshooting the problem. This person may not solve the "
               "problem but may ask questions that make the cause apparent "
               "or that spark fresh ideas for you. This process allows you "
               "to stand back during the discussions, which sometimes can "
               "help you distinguish trees from forest. The key is to know "
               "when you have reached the limitations of your investigation "
               "and need some additional help or insight."))

    b.append(h4("33.5.8 Intuition", "33.5.8 Intuition"))
    b.append(p("Intuition can be a powerful tool. What many people would call "
               "troubleshooting “intuition” certainly improves with "
               "experience. During troubleshooting or problem solving, "
               "threads of thought in your consciousness or sub-consciousness "
               "may develop, one of which may lead you to the solution. The "
               "more experience you have, the more threads develop during "
               "the troubleshooting process. Can you cultivate intuition? "
               "Experience suggests that you can, but success varies from "
               "person to person and from technique to technique. Find what "
               "works for you!"))

    b.append(h4("33.5.9 “Out-of-the-Box” Thinking",
                "33.5.9 “Out-of-the-Box” Thinking"))
    b.append(p("Difficult problems may require different approaches beyond "
               "normal or traditional troubleshooting methods. The term "
               "”out-of-the-box thinking” was a buzzword for organizational "
               "consultants during the 1990s. “Out-of-the-box” thinking "
               "means approaching a problem from a new perspective, not "
               "being limited to the usual ways of thinking about it."))
    b.append(p("The problem in using this approach is that our troubleshooting "
               "“perspective” is generally developed along pragmatic lines, "
               "i.e., what has worked before; changing can sometimes be "
               "difficult."))
    b.append(p("How can you practice “out-of-the-box” thinking? How can you "
               "shift your perspective to find another way to solve the "
               "problem? Here are some questions that may help:"))
    b.append(ul([
        "Is there some other way to look at the problem?",
        "Can the problem be divided up in a different way?",
        "Can different principles be used to analyze the problem?",
        "Can analyzing what works rather than what does not work help to "
        "solve the problem?",
        "Can a different starting point be used to analyze the problem?",
        "Are you looking at too small a piece of the puzzle? Too big?",
        "Could any of the information on which the analysis is based be in "
        "error, misinterpreted, or looked at in a different way?",
        "Can the problem be conceptualized differently?",
        "Is there another “box” that that has similarities that might "
        "provide a different perspective?",
    ]))

    b.append(h4("33.6 Summary", "33.6 Summary"))
    b.append(p("While troubleshooting is an art, it is also based on "
               "scientific principles and is a developed skill that is both "
               "trainable and develops with quality experience. An organized, "
               "logical approach to troubleshooting is necessary to be "
               "successful and can be provided by following a logical "
               "framework, supplemented by generalized techniques such as "
               "Substitution, “Remove and Conquer,” “Circle the Wagons,” and "
               "“Out-of-the-Box” thinking."))

    b.append(h4("33.7 References", "33.7 References"))
    b.append(refs(REFS))

    return "".join(b)
