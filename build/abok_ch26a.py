# -*- coding: utf-8 -*-
"""ABOK Unit 26 - System and Network Security.

Prose writer A: sections 26.1 through 26.2.10 in Vietnamese and English.
There are no figures, tables, or references in this module.
The integration shell supplies the title page, the later sections,
the author bio, the source note and the copyright line.
"""
from abok_common import h4, p, ul, note


def body_vi():
    b = []

    b.append(h4("26.1 Những khái niệm thiết yếu", "26.1 Essential Concepts"))
    b.append(p("Có nhiều định nghĩa về an ninh, và nhiều định nghĩa trong số "
               "đó có thể áp dụng cho các hệ thống tự động hóa và điều khiển. "
               "An ninh thường được xem là độ vững chắc của một hệ thống và "
               "khả năng cung cấp dịch vụ bất chấp các xáo trộn, lỗi, hỏng "
               "hóc hay các vấn đề khác. Trong ngành truyền tải và phân phối "
               "điện, thuật ngữ “an ninh vận hành”<sup>1</sup> được định "
               "nghĩa là “khả năng của một hệ thống điện chịu đựng hoặc hạn "
               "chế các tác động bất lợi của bất kỳ sự cố đáng tin cậy nào "
               "đối với hệ thống, bao gồm quá tải vượt quá mức đánh giá khẩn "
               "cấp, điện áp quá cao hoặc không đủ, mất ổn định hoặc các sai "
               "lệch tần số bất thường.”"))
    b.append(note("<b>1.</b> Trang web của Duke Energy. Energy 101. Glossary "
                  "of Terms. 2005. "
                  "http://www.duke-energy.com/company/energy101/glossary/O.asp"))
    b.append(p("Tuy nhiên, có một số yếu tố đã đòi hỏi một ý nghĩa mới, quan "
               "trọng không kém. Các yếu tố đó gồm:"))
    b.append(ul([
        "sự xuất hiện của khả năng truy cập từ xa và qua mạng phổ biến, dễ "
        "sử dụng tới gần như mọi thành phần của hệ thống tự động hóa và "
        "điều khiển;",
        "xu hướng kết nối các thành phần này với đường dây điện thoại, mạng "
        "điều khiển, hệ thống kinh doanh, thậm chí cả Internet; và",
        "nguy cơ xảy ra các sự cố hệ thống do mạng gây ra, có chủ đích hoặc "
        "thậm chí vô ý.",
    ]))
    b.append(p("Trong bối cảnh đó, chúng ta cần định nghĩa lại “an ninh hệ "
               "thống và mạng.” An ninh hệ thống và mạng bao gồm việc sử "
               "dụng bảo vệ vật lý và nhận dạng điện tử, xác thực, ủy quyền, "
               "lọc, chặn, kiểm soát truy cập, mã hóa, xác thực dữ liệu, phát "
               "hiện, đo lường, kiểm toán, giám sát, ghi nhật ký và các công "
               "nghệ khác, với mục tiêu ngăn chặn việc sử dụng, sửa đổi, tiết "
               "lộ hoặc phá hủy trái phép hoặc không chủ ý các hệ thống tự "
               "động hóa và điều khiển, hoặc các tài sản thông tin liên "
               "quan. Các hoạt động này được thực hiện nhằm giảm nguy cơ gây "
               "thương tích cá nhân hoặc khả năng gây nguy hiểm cho sức khỏe "
               "cộng đồng, mất niềm tin của công chúng hoặc người tiêu dùng, "
               "tiết lộ tài sản nhạy cảm, và bảo vệ tài sản kinh doanh. Các "
               "khái niệm này áp dụng cho mọi hệ thống trong quá trình sản "
               "xuất và bao gồm cả thành phần độc lập lẫn thành phần được "
               "nối mạng. Giao tiếp giữa các hệ thống có thể thông qua thông "
               "điệp nội bộ hoặc qua bất kỳ giao diện người hoặc máy nào "
               "xác thực, vận hành, điều khiển hoặc trao đổi dữ liệu với bất "
               "kỳ hệ thống tự động hóa hoặc điều khiển nào này<sup>2</sup>."))
    b.append(note("<b>2.</b> Trích từ ANSI/ISA-TR99.00.02-2004 - <i>Integrating "
                  "Electronic Security into the Manufacturing and Control "
                  "Systems Environment</i>. www.isa.org"))

    b.append(h4("26.1.1 An ninh hệ thống và mạng là gì?",
                "26.1.1 What Is System and Network Security?"))
    b.append(p("Có một số khía cạnh của định nghĩa này cần được nhấn mạnh. "
               "Định nghĩa nên được áp dụng theo nghĩa rộng nhất có thể, bao "
               "gồm mọi loại nhà máy, cơ sở và hệ thống trong mọi ngành. Các "
               "hệ thống tự động hóa và điều khiển bao gồm, nhưng không "
               "giới hạn ở:"))
    b.append(ul([
        "các hệ thống phần cứng và phần mềm như hệ thống điều khiển phân tán "
        "(DCSs), bộ điều khiển logic lập trình được (PLCs), hệ thống giám "
        "sát điều khiển và thu thập dữ liệu (SCADA), cảm biến điện tử được "
        "nối mạng, và các hệ thống giám sát và chẩn đoán;",
        "các giao diện nội bộ, người, mạng hoặc máy liên quan, cục bộ hoặc "
        "từ xa, dùng để cung cấp chức năng điều khiển, an toàn và vận hành "
        "sản xuất cho các quá trình liên tục, theo mẻ, rời rạc và khác;",
        "hệ thống điều khiển quá trình cơ bản (BPCS), hệ thống an toàn bằng "
        "thiết bị (SIS), và các hệ thống liên quan như điều khiển tiên tiến "
        "hoặc đa biến, bộ tối ưu hóa trực tuyến, thiết bị giám sát chuyên "
        "dụng và giao diện đồ họa.",
    ]))
    b.append(p("Về sau, chúng ta sẽ dùng thuật ngữ số ít “hệ thống tự động "
               "hóa” để chỉ tất cả các loại hệ thống và thiết bị này, trong "
               "mọi ứng dụng tương tự hoặc liên quan, trong mọi ngành và "
               "lĩnh vực khoa học. Đây là một vấn đề tương đối mới, vì kết "
               "nối phổ biến tạo ra rủi ro là tương đối mới, do đó nhu cầu "
               "về “ngành học” này cũng mới. Nó cũng là một ngành chưa chín "
               "muồi. Giống như mọi vấn đề mới khác là một phần của quy trình "
               "tổng thể gồm hình thành ý niệm, thiết kế, xây dựng, khởi "
               "động, vận hành, bảo trì và loại bỏ, nó chưa được hiểu rõ. Hầu "
               "hết các hệ thống cũ được lắp đặt hiện nay không có các tính "
               "năng thiết kế sẵn để cung cấp an ninh thỏa đáng. Chúng thường "
               "gặp rủi ro lớn khi được kết nối hoặc có thể kết nối với mạng "
               "hoặc thông tin liên lạc bên ngoài bản thân các hệ thống tự "
               "động hóa cụ thể. Vì vậy, cách xử lý và các chương trình đặc "
               "biệt để bảo đảm chúng được bảo vệ thỏa đáng là thiết yếu đối "
               "với các hệ thống cũ này, và việc cân nhắc, cấu hình và thiết "
               "kế cẩn thận cũng thiết yếu không kém đối với các hệ thống "
               "mới. Theo thời gian, an ninh hệ thống và mạng tự động hóa sẽ "
               "trở nên thông thường, khi các tiêu chuẩn được xây dựng, "
               "chấp nhận và triển khai bởi các nhà cung cấp và người sử "
               "dụng. Khi đó, tầm nhìn của chúng ta về các mạng tự động hóa "
               "sẽ thường xuyên bao gồm mọi khía cạnh và tính năng cần thiết "
               "để bảo đảm an ninh thỏa đáng. Tuy nhiên, cho đến lúc đó, "
               "chúng ta phải thực hiện các bước để bảo đảm rằng các hệ "
               "thống chúng ta chỉ định, thiết kế, lắp đặt, vận hành, bảo "
               "trì và loại bỏ sẽ không hỏng hóc hoặc làm tổn hại chủ sở hữu "
               "vì an ninh mà chúng ta đã không áp dụng. Chương này sẽ giúp "
               "bạn chắc chắn rằng mình đã thực hiện các bước thích hợp."))
    b.append(p("An ninh hệ thống tự động hóa không giống với an ninh hệ "
               "thống kinh doanh điển hình hay an ninh “công nghệ thông tin” "
               "(IT). Thực tế, có nhiều điểm khác biệt quan trọng. Chúng có "
               "nhiều điểm tương đồng, và chúng ta áp dụng các thực hành IT "
               "thích hợp, ở những nơi và những lúc thích hợp, cho các hệ "
               "thống và mạng tự động hóa. Nếu đó là tất cả những gì cần "
               "làm, chương này trong cuốn sách sẽ không cần thiết. Chúng ta "
               "chỉ cần đưa vào một câu: “Hãy làm theo khuyến nghị của "
               "Microsoft về điện toán an toàn,” và xong việc. À, có thể hơi "
               "phóng đại một chút, nhưng gần đúng. Có một lĩnh vực an ninh "
               "IT được thiết lập vững chắc, và thay vì bỏ qua nó hoặc sử "
               "dụng nguyên nó, chúng ta cần kết hợp chuyên môn đó với chuyên "
               "môn về hệ thống tự động hóa để bảo đảm chức năng của hệ "
               "thống không bị cản trở bởi công nghệ và thực hành an ninh mà "
               "chúng ta áp dụng. Một vài ví dụ nhanh sẽ làm nổi bật những "
               "khác biệt này, và sự cần thiết phải làm việc với tất cả các "
               "lĩnh vực chuyên môn để đạt được mục tiêu, mà không gây hại "
               "cho hệ thống nhiều hơn các sự xâm nhập điện tử mà chúng ta "
               "đang cố ngăn chặn:"))
    b.append(ul([
        "Tìm hiểu hệ thống của bạn – Để bảo vệ hệ thống đúng cách, bạn cần "
        "biết hệ thống của mình—các dịch vụ, kết nối, cổng được dùng, v.v. "
        "Có rất nhiều công cụ phần mềm tự động có thể chạy trên mạng để giúp "
        "lập danh mục và xác định mọi thiết bị được nối mạng cùng các chi "
        "tiết của mạng, gồm kết nối, cổng, v.v. Vì vậy, bạn bắt đầu “quét” "
        "mạng của mình bằng một trong các công cụ đó, và hệ thống điều "
        "khiển của bạn bị lỗi! Nhiều hệ thống tự động hóa đã bị tắt hoặc "
        "dừng bởi các lần quét mạng IT thông thường. Không bao giờ nên dùng "
        "công cụ quét mạng trên mạng tự động hóa nếu trước tiên không bảo "
        "đảm nó hoạt động được và không dừng các bộ điều khiển hoặc các phần "
        "quan trọng khác của hệ thống. Làm sao bạn chắc chắn? Hãy thử nghiệm "
        "trong môi trường không sản xuất thực sự đại diện cho hệ thống của "
        "bạn, hoặc trao đổi với một chuyên gia như nhà cung cấp hệ thống của "
        "bạn, người đã từng làm vậy. Việc khởi động lại một máy tính người "
        "dùng trong môi trường kinh doanh có thể ổn. Việc khởi động lại hoặc "
        "đặt lại bộ điều khiển đang thực hiện các chức năng an toàn hoặc "
        "điều khiển quan trọng 24/7 chỉ vì ai đó nghĩ sẽ rất hay khi biết nó "
        "dùng cổng nào thì không ổn chút nào.",
        "Bảo vệ chống virus, kiểm soát truy cập gồm xác thực, ủy quyền và "
        "các công nghệ khác – Các biện pháp an ninh này đơn giản là không "
        "thể áp dụng cho nhiều hệ thống cũ, cũng như nhiều hệ thống vẫn đang "
        "bán trên thị trường hiện nay. Tuy nhiên, các hệ thống đó có thể dễ "
        "bị tổn thương. Chúng không có sức mạnh xử lý hoặc các tính năng cần "
        "thiết để xử lý các tính năng hay thực hành vốn “thiết yếu” như "
        "chương trình chống virus. Vậy bạn bỏ cuộc? Không, bạn làm việc với "
        "IT và các chuyên gia khác để tìm các giải pháp thay thế mang lại "
        "an ninh thỏa đáng tương xứng với rủi ro.",
        "Cập nhật và bản vá phần mềm – Microsoft đã làm rất tốt việc xây "
        "dựng quy trình cung cấp cho người dùng các bản cập nhật an ninh "
        "“quan trọng” khi phát hiện lỗ hổng mới. Nếu máy trạm của người vận "
        "hành đang chạy Windows XP, bạn có cài bản cập nhật mới nhất không? "
        "Không nếu chưa thử nghiệm và kiểm tra đầy đủ ở nơi khác, trên một "
        "hệ thống không sản xuất. Một lần nữa, giống như quét mạng, nhiều "
        "sự cố hệ thống tự động hóa và điều khiển đã xảy ra do áp dụng các "
        "bản vá hoặc cập nhật tưởng chừng vô hại. Đừng “cứ làm đi.” Hãy tìm "
        "hiểu xem có ổn không, rồi sau đó—và chỉ sau đó—mới làm. Hệ thống "
        "của bạn có quan trọng đến mức không thể chịu rủi ro cho đến lúc đó "
        "không? Hãy ngắt mọi truy cập bên ngoài trong thời gian đó.",
        "Mật khẩu – Hãy nghĩ xem người vận hành của bạn sẽ phản ứng thế nào "
        "nếu bạn yêu cầu họ gõ một mật khẩu “mạnh” để đáp ứng báo động an "
        "toàn và cắt một hệ thống hoặc thành phần. Ở nhiều công ty, họ sẽ "
        "đuổi bạn ra khỏi phòng điều khiển và bảo đừng quay lại. Việc thêm "
        "thời gian cho một số bước an ninh tưởng như “tốt” là không được khi "
        "thời gian phản ứng của người vận hành là quan trọng và được huấn "
        "luyện. Các vấn đề cần được giải quyết, nhưng bằng cách khác.",
    ]))
    b.append(p("Đủ rồi, bạn sẽ nói vậy! Dừng lại! Tôi phải làm gì? Phần còn "
               "lại của chương này cung cấp một lộ trình đơn giản để giải "
               "quyết những vấn đề như vậy và hơn thế, một cách toàn diện. "
               "Không phải mọi chi tiết và hành động cần thiết đều được nêu "
               "ra ở đây. Thay vào đó, các yếu tố của một quy trình bạn nên "
               "tuân theo được trình bày, cùng với các tham chiếu đến thông "
               "tin chi tiết về quy trình và công nghệ bạn cần áp dụng. Việc "
               "tuân thủ các quy trình và thủ tục tốt, cùng các công nghệ "
               "phù hợp với ứng dụng, sẽ không bảo đảm an ninh thỏa đáng, "
               "nhưng sẽ giảm rủi ro và giảm thiểu khả năng hệ thống hỏng do "
               "xâm nhập điện tử. Được triển khai và áp dụng đúng cách, "
               "chúng sẽ bảo đảm rằng bạn đã thực hiện các bước hợp lý để "
               "đối phó với một mối đe dọa thực sự."))

    b.append(h4("26.1.2 Các hệ thống khác nhau cần cách tiếp cận khác nhau",
                "26.1.2 Different Systems Require Different Approaches"))
    b.append(p("Một điểm bổ sung rất quan trọng trong phần tổng quan "
               "này—đó là nhận ra không có một “viên đạn bạc” nào có thể "
               "mang lại an ninh thỏa đáng cho các hệ thống tự động hóa của "
               "bạn. Không có một “thiết bị an ninh” hay “quy trình an ninh” "
               "duy nhất mà bạn có thể áp dụng rồi yên tâm rằng mạng và hệ "
               "thống của mình an toàn. Mạng của các hệ thống tự động hóa "
               "vô cùng đa dạng. Công nghệ cần để bảo vệ chúng cũng đa dạng "
               "(chỉ cần nhìn vào định nghĩa ở trên). Các hệ thống thường là "
               "sự pha trộn giữa công nghệ, phần cứng và phần mềm cũ và mới. "
               "Và ngay cả khi chúng tương đối đồng nhất, chúng vẫn liên "
               "quan đến con người—con người để thiết kế, lắp đặt, vận hành "
               "và bảo trì. Vì vậy, một hệ thống phần cứng và phần mềm được "
               "thiết kế an toàn có rất ít giá trị nếu người vận hành dán "
               "mật khẩu của mình lên một mảnh giấy ghi chú màu vàng. Việc "
               "có kiểm soát truy cập xuất sắc, mã hóa, hiểu biết đầy đủ về "
               "mạng, và đội ngũ hiểu rõ rủi ro an ninh và miễn nhiễm với kỹ "
               "thuật lừa đảo (social engineering)<sup>3</sup> sẽ không bù "
               "đắp được điểm yếu do một modem thông thường được cắm sẵn để "
               "nhà cung cấp có thể hỗ trợ khắc phục và giải quyết sự cố."))
    b.append(note("<b>3.</b> Một kỹ thuật dùng để vô tình khai thác thông tin "
                  "bí mật, chẳng hạn như mật khẩu hoặc thông tin truy cập "
                  "mạng khác, từ những người có hiểu biết. Ví dụ, một kẻ xâm "
                  "nhập có thể gọi điện và giả làm nhân viên hỗ trợ mạng IT, "
                  "yêu cầu ID đăng nhập và mật khẩu của người vận hành để "
                  "giải quyết một sự cố mạng. Nghe có vẻ ngốc nghếch? Cách "
                  "này hiệu quả thường xuyên hơn bạn tưởng."))
    b.append(p("Tất cả những điều trên đang nói rằng, hiện nay, an ninh mạng "
               "và hệ thống tự động hóa theo nghĩa là một giải pháp được "
               "thiết kế riêng, vì mỗi mạng và hệ thống đều khác nhau—chúng "
               "có các lỗ hổng khác nhau và khả năng tự bảo vệ khác nhau. "
               "Điều quan trọng không kém, và có thể thấy rõ từ vài ví dụ "
               "đơn giản này, là an ninh mạng và hệ thống tự động hóa chỉ "
               "mạnh bằng mắt xích yếu nhất trong chuỗi. Vì vậy, để có an "
               "ninh thỏa đáng, bạn phải hiểu rõ chuỗi và yêu cầu an ninh "
               "được áp dụng cho toàn bộ chuỗi! Điều này có nghĩa là dùng "
               "một quy trình được cân nhắc, toàn diện—áp dụng toàn diện cho "
               "mọi khía cạnh thiết kế, mua sắm, chế tạo, lắp đặt, khởi "
               "động, vận hành và bảo trì hệ thống—từ ý niệm ban đầu đến "
               "vận hành và bảo trì. Nó phải được áp dụng cho toàn bộ hệ "
               "thống của bạn—từ phần cứng và phần mềm, (cảm biến hoặc Thiết "
               "bị điện tử thông minh<sup>4</sup> [IED], bộ điều khiển, HMI "
               "và các thành phần khác), đến quy trình, đào tạo và hành động "
               "của người vận hành, bảo trì và kỹ sư. Các quy trình và đào "
               "tạo này được áp dụng toàn diện cho nhân sự của bạn, nhân sự "
               "của nhà thầu, nhà cung cấp hệ thống và mạng cùng nhân sự của "
               "họ, và các hoạt động thiết kế, vận hành và bảo trì của bạn, "
               "chỉ là một vài lĩnh vực cần được bao phủ. Chúng ta sẽ thảo "
               "luận các yếu tố thiết yếu của quy trình này ở phần dưới."))
    b.append(note("<b>4.</b> IED là thuật ngữ dùng trong ngành điện để chỉ "
                  "các thiết bị hiện trường dựa trên bộ vi xử lý hoặc máy "
                  "tính như rơle bảo vệ time distance và các rơle bảo vệ hệ "
                  "thống khác cùng các thiết bị tương tự. Chúng đại diện cho "
                  "một nhóm thiết bị hiện trường “thông minh” ngày càng phát "
                  "triển được dùng trong mọi ngành, không chỉ thực hiện "
                  "chức năng cảm biến và điều khiển của các bộ phát, công "
                  "tắc, phần tử điều khiển cuối cùng và các thiết bị tương "
                  "tự trước đây, mà còn trao đổi dữ liệu qua mạng điều khiển "
                  "và các mạng khác, cung cấp nhiều thông tin điều khiển, an "
                  "toàn và chẩn đoán cho các mạng đó hơn bao giờ hết."))
    b.append(p("Khi bạn đã hiểu rõ mạng của mình và các lỗ hổng của chúng, "
               "bạn có thể áp dụng công nghệ và biện pháp phù hợp để giảm "
               "rủi ro xâm nhập xuống mức chấp nhận được. Đúng là có một số "
               "nguyên tắc ngón tay cái đơn giản bạn có thể dùng để cải "
               "thiện an ninh cho hệ thống của mình. Nhưng chúng sẽ lãng phí "
               "thời gian và tiền bạc, thậm chí có thể làm giảm độ tin cậy "
               "của hệ thống mà không mang lại lợi ích, trừ khi bạn nhìn "
               "nhận toàn bộ bức tranh với một quy trình toàn diện. Chương "
               "này sẽ giúp bạn làm điều đó."))

    b.append(h4("26.2 Các chương trình, kế hoạch và chính sách an ninh",
                "26.2 Security Programs, Plans, and Policies"))
    b.append(p("Có hai bước cơ bản để bảo vệ mạng và hệ thống tự động hóa. "
               "Bước thứ nhất là hiểu hệ thống của bạn và biết các lỗ hổng "
               "và điểm yếu của nó. Bước thứ hai là xử lý các điểm yếu không "
               "chấp nhận được. Như đã thảo luận ở phần trước, an ninh của "
               "một hệ thống chỉ mạnh bằng an ninh của “mắt xích yếu nhất” "
               "trong hệ thống đó—dù là con người hay điện tử. Vì vậy, cần "
               "một cách tiếp cận toàn diện để xác định tất cả các “mắt "
               "xích” hay lỗ hổng, để chúng có thể được sắp xếp ưu tiên và "
               "xử lý thích hợp. Điều này thường có hình thức một “chương "
               "trình” do đơn vị chịu trách nhiệm về hệ thống và mạng tự "
               "động hóa xây dựng và áp dụng. Hình thức hay chủ sở hữu cụ "
               "thể của chương trình như vậy không quan trọng. Nó có thể là "
               "một phần của chương trình an ninh IT chung của công ty, hoặc "
               "một chương trình vận hành riêng, hoặc một chương trình thiết "
               "kế riêng. Nó có thể do Vận hành, IT hoặc Kỹ thuật sở hữu. Nó "
               "có thể là một phần của chương trình quản lý rủi ro tích hợp "
               "hoặc chỉ tập trung vào an ninh hệ thống tự động hóa. Điều "
               "đó không quan trọng, miễn là nó thu hút tích cực tất cả các "
               "bên liên quan bị ảnh hưởng và sử dụng chuyên môn từ IT, Vận "
               "hành và các góc nhìn khác. Và, nó phải tập trung vào các "
               "khía cạnh riêng của hệ thống và mạng tự động hóa. Tương tự "
               "như vậy, không có một “câu trả lời đúng” duy nhất cho quy "
               "mô của chương trình như vậy. Nó cần bao phủ đầy đủ các rủi "
               "ro mà đơn vị phải đối mặt. Điều này có thể dẫn đến một "
               "chương trình rất đơn giản hoặc rất phức tạp, tùy thuộc vào "
               "lỗ hổng và rủi ro của từng đơn vị."))

    b.append(h4("26.2.1 Biết điểm yếu của hệ thống—Rồi khắc phục",
                "26.2.1 Know Your Systems' Weaknesses—Then Fix Them"))
    b.append(p("Bước thứ nhất là hiểu hệ thống của bạn và biết các lỗ hổng "
               "và điểm yếu của nó. Bước thứ hai là xử lý các điểm yếu không "
               "chấp nhận được. Nguyên tắc mắt xích yếu nhất đòi hỏi một "
               "danh mục toàn diện các mắt xích, được sắp xếp ưu tiên thích "
               "hợp, trong một chương trình có sự tham gia tích cực của tất "
               "cả các bên liên quan bị ảnh hưởng cùng chuyên môn của IT, "
               "Vận hành và các lĩnh vực khác. Không thể chỉ nói “À, chuyện "
               "đó đã nằm trong chương trình an ninh IT của công ty "
               "chúng tôi”—trừ khi thực sự đúng như vậy—và điều đó có nghĩa "
               "là cần rất nhiều “lưu ý,” điều kiện giới hạn và bổ sung để "
               "xử lý các khía cạnh riêng của an ninh hệ thống và mạng tự "
               "động hóa. Sau khi đã nói vậy, các hoạt động và bước sau đây "
               "đã được chứng minh là quan trọng để xây dựng và vận hành "
               "một chương trình hiệu quả giải quyết an ninh hệ thống và "
               "mạng tự động hóa<sup>5</sup>."))
    b.append(note("<b>5.</b> Các bước hay yếu tố này để xây dựng chương trình "
                  "dựa trên các yếu tố chương trình do Ủy ban Tiêu chuẩn và "
                  "Thực hành SP99 của ISA – Manufacturing and Control "
                  "Systems Security phát triển, được công bố trong "
                  "ANSI/ISA-TR99.00.02-2004 - <i>Integrating Electronic "
                  "Security into the Manufacturing and Control Systems "
                  "Environment</i>. www.isa.org"))

    b.append(h4("26.2.2 Xây dựng chương trình",
                "26.2.2 Developing a Program"))
    b.append(p("Một chương trình sẽ bao phủ tất cả các yếu tố được thảo luận "
               "trong Mục 26.2. Vì vậy, nó thường đòi hỏi nhiều hơn vài buổi "
               "tối làm việc của một quản lý hoặc kỹ sư vốn đã bận rộn. Vì "
               "vậy, bản chất của rủi ro và tầm quan trọng của việc giảm "
               "thiểu rủi ro cần được tổ chức hiểu và đồng thuận. Chương "
               "trình phải được ban quản lý cấp cao ủng hộ và có đủ ưu tiên "
               "để có được nguồn lực cần thiết nhằm xác định và sắp xếp ưu "
               "tiên các lỗ hổng rủi ro cao—và làm điều gì đó về chúng. Mọi "
               "người đều phải làm phần việc của mình, dù chỉ là hiểu rủi "
               "ro và tự miễn nhiễm với “kỹ thuật lừa đảo (social "
               "engineering).” Tất cả những điều này thường đòi hỏi các "
               "hoạt động sau:"))
    b.append(ul([
        "Lập luận kinh doanh – Mọi chương trình an ninh hệ thống và mạng tự "
        "động hóa hiệu quả đều cần sự ủng hộ của ban quản lý ở mọi cấp. Để "
        "có được điều đó, ban quản lý thường muốn hiểu rủi ro và chi phí "
        "giảm thiểu các rủi ro đó ở mức vĩ mô. Họ sẽ muốn thấy “lập luận "
        "kinh doanh” cho việc xây dựng chương trình như vậy. Các tổ chức "
        "ngành có thể giúp đặt vấn đề vào bối cảnh có ý nghĩa đối với ngành "
        "của bạn; trong một số trường hợp, họ đã thiết lập các hướng dẫn và "
        "yêu cầu về chương trình an ninh. Dù sao đi nữa, mọi đơn vị đều nên "
        "định lượng được chi phí của việc không vận hành được, hoặc vận hành "
        "sai do lỗi hệ thống tự động hóa. Thực tế, nhiều đơn vị đã làm như "
        "vậy khi biện minh cho các hệ thống tự động hóa hiện có và việc "
        "tích hợp hệ thống tự động hóa với hệ thống kinh doanh. Lỗ hổng an "
        "ninh mạng là một cơ chế lỗi mới cần được xem xét, và lập luận kinh "
        "doanh phải được xây dựng để giảm cơ chế lỗi này xuống mức chấp "
        "nhận được.",
        "Cam kết, ủng hộ và nguồn vốn của lãnh đạo – Tất cả các bên liên "
        "quan cần biết đây là một hoạt động quan trọng và họ sẽ phải chịu "
        "trách nhiệm về sự thành công của nó. Phạm vi nỗ lực nên tương xứng "
        "với rủi ro, và nguồn vốn cần tương xứng với rủi ro và phạm vi.",
        "Điều lệ và phạm vi chương trình – Cần có một điều lệ và phạm vi được "
        "viết ra cho chương trình. Trong lĩnh vực này, cũng như nhiều phần "
        "khác trong thảo luận về “chương trình,” kết quả có thể đạt được "
        "nhanh hơn và tiết kiệm chi phí hơn nếu hoạt động này được tích hợp "
        "vào các chương trình hiện có của công ty. Đồng thời, các khía cạnh "
        "riêng của hệ thống tự động hóa cần được làm rõ cho các bên liên "
        "quan và được xử lý cụ thể.",
        "Xây dựng đội ngũ – Đây là chìa khóa cho sự thành công của mọi chương "
        "trình. Theo truyền thống, có những cuộc tranh giành lãnh địa tổ "
        "chức giữa các tổ chức IT và các tổ chức vận hành hoặc kỹ thuật đối "
        "với các hệ thống tự động hóa máy tính. Đây không phải là nơi để "
        "lãng phí thời gian và năng lượng vào chuyện vô nghĩa như vậy. Chuyên "
        "môn của cả hai lĩnh vực đều cần thiết để xác định lỗ hổng, xây "
        "dựng biện pháp đối phó không gây ra nhiều vấn đề hơn chính lỗ hổng "
        "mà chúng đang cố giải quyết, và triển khai các phản ứng hiệu quả "
        "đáp ứng nhu cầu của các cơ sở vận hành ở mọi cấp trong tổ chức. "
        "Thường thì cũng có một số bên khác có thể tham gia—xây dựng, nhà "
        "cung cấp, nhà thầu, v.v. Chương trình cần giải quyết tất cả các "
        "lĩnh vực này. Để hiệu quả, cần có sự tham gia và cam kết từ tất cả "
        "những bên bị ảnh hưởng. Hãy biến họ thành một phần của đội ngũ bạn.",
        "Đào tạo – Như đã lưu ý trước đó, kỹ thuật lừa đảo và việc không dán "
        "mật khẩu lên các mảnh giấy ghi chú nhỏ là hai trong nhiều chi tiết "
        "mà toàn bộ nhân sự cần được đào tạo. Cần đào tạo ở nhiều cấp—đào "
        "tạo nhận thức cho toàn bộ nhân sự để tránh các bẫy kỹ thuật lừa "
        "đảo, và đào tạo cho lập trình viên, kỹ sư và người vận hành về cách "
        "giảm thiểu rủi ro ở mọi bước—từ thiết kế hệ thống đến vận hành "
        "trong phòng điều khiển, v.v. Điểm chính là đừng quên rằng con người "
        "sẽ là mắt xích yếu nhất, trừ khi bạn giải quyết sự thiếu hiểu biết "
        "của họ và cung cấp cho họ kiến thức để làm đúng.",
        "Chính sách công ty – Có nhiều loại “chính sách” công ty. Điều chúng "
        "ta nói ở đây không phải là chính sách chi tiết xử lý những thứ như "
        "số ký tự (và loại ký tự) cần có trong mật khẩu, mà là quan điểm "
        "tổng thể rộng của công ty về một chủ đề và cách tổ chức nên xử lý "
        "nó. Việc có một tuyên bố chính sách nói cụ thể về an ninh hệ thống "
        "và mạng tự động hóa là thiết yếu. Đó là bằng chứng về cam kết và ủng "
        "hộ của ban quản lý, và là sự thừa nhận rằng an ninh hệ thống và mạng "
        "tự động hóa là riêng biệt và cần được xử lý cẩn thận.",
        "Tổ chức – Các phân công tổ chức phát sinh từ chính sách và các yếu "
        "tố khác là một phần quan trọng khác của việc xây dựng chương trình. "
        "Chúng cần xác định ai/bộ phận nào trong tổ chức chịu trách nhiệm, và "
        "họ sẽ phối hợp và làm việc như thế nào với các bên liên quan khác. "
        "Hầu hết các đơn vị sẽ thấy cần một lãnh đạo duy nhất để xây dựng và "
        "vận hành chương trình một cách hiệu quả.",
    ]))

    b.append(h4("26.2.3 Xác định mục tiêu rủi ro",
                "26.2.3 Defining Risk Goals"))
    b.append(ul([
        "Những rủi ro nào và mức nào được chấp nhận? – Chương trình nên xác "
        "định các rủi ro do thiếu an ninh và có các mục tiêu cùng yêu cầu "
        "xác định mức rủi ro mà đơn vị sẵn sàng chấp nhận. Chúng có thể được "
        "nêu bằng sản lượng, mức độ tác động hoặc bất kỳ thước đo nào khác "
        "cho phép đội ngũ an ninh và ban quản lý của đơn vị quyết định cần "
        "gì. Chúng nên tương xứng với cách xử lý các rủi ro tương tự khác. "
        "Chúng có thể thay đổi—thay đổi khi kiến thức được tích lũy và khi "
        "các lỗ hổng cùng biện pháp đối phó tiềm năng được hiểu rõ hơn. Dù "
        "sao, chúng cần thiết như một khung để đánh giá phạm vi và mức độ "
        "của chương trình an ninh hệ thống điều khiển và mạng.",
    ]))

    b.append(h4("26.2.4 Đánh giá và xác định hệ thống hiện có",
                "26.2.4 Assessing and Defining Existing System"))
    b.append(ul([
        "Lập danh mục và lập bản đồ – Đây là bước mở rộng đầu tiên liên "
        "quan đến phần cứng và phần mềm thực tế được dùng cho hệ thống và "
        "mạng tự động hóa. Các Báo cáo kỹ thuật ISA được tham chiếu có nhiều "
        "hướng dẫn quan trọng về việc lập danh mục và lập bản đồ toàn diện "
        "thiết bị, mạng và phần mềm. Việc bảo đảm các bản đồ đầy đủ, và xác "
        "định các ranh giới vật lý, logic và điện tử của hệ thống và mạng, "
        "là nền tảng thiết yếu cho công việc tiếp theo, gồm xác định mọi kết "
        "nối của hệ thống và mạng—giao diện người cũng như giao diện điện tử.",
        "Xác định mọi kết nối – Việc xác định mọi kết nối là thiết yếu. Điều "
        "này gồm xác định cách các ranh giới hệ thống có thể bị xâm phạm, và "
        "những điểm cần áp dụng biện pháp đối phó nếu rủi ro quá cao. Cần "
        "đặc biệt cẩn thận để tìm ra mọi kết nối và xác định bản chất của "
        "chúng. Điều này không chỉ gồm những điều hiển nhiên như cổng "
        "Ethernet, mà còn cả giao diện người của người vận hành và kỹ sư, ổ "
        "đĩa mềm, cổng USB và kết nối modem. Có thể tốn rất nhiều thời gian "
        "để phân loại các kết nối như vậy, nhưng có thể hiệu quả hơn nếu "
        "đơn giản coi tất cả chúng là những điểm tiềm năng có thể bị xâm "
        "phạm và bảo đảm an ninh hệ thống có thể đối phó với các cuộc tấn "
        "công tiềm năng từ hướng đó. Một điểm cần nhớ là mục đích thiết kế "
        "của một kết nối thường không liên quan. Kích thước hay tầm quan "
        "trọng của kết nối chỉ liên quan từ góc độ nó có thể được dùng để "
        "tấn công hệ thống hoặc mạng như thế nào. Mọi đường mạng dẫn tới "
        "một thành phần quan trọng của hệ thống đều cần được xác định và "
        "xử lý.",
    ]))

    b.append(h4("26.2.5 Tiến hành đánh giá rủi ro và phân tích khoảng cách",
                "26.2.5 Conducting Risk Assessment and Gap Analysis"))
    b.append(ul([
        "Xác định các mối đe dọa, rủi ro liên quan và rủi ro không chấp nhận "
        "được. Khi đã xác định các hệ thống, ranh giới hệ thống và các điểm "
        "kết nối hoặc truy cập, lỗ hổng của các điểm truy cập này (dựa trên "
        "loại và bản chất của an ninh được cung cấp cho từng điểm) có thể "
        "được so sánh với các mục tiêu rủi ro đã được chương trình thiết "
        "lập. Ở những nơi rủi ro vượt quá mục tiêu, cần có biện pháp đối phó.",
    ]))

    b.append(h4("26.2.6 Xây dựng biện pháp đối phó",
                "26.2.6 Developing Countermeasures"))
    b.append(p("Khi đã xác định các rủi ro không chấp nhận được, cần có biện "
               "pháp đối phó để xử lý từng rủi ro và giảm rủi ro xuống mức "
               "chấp nhận được. Các biện pháp này có thể dao động từ cải "
               "thiện mật khẩu đến thêm một lớp an ninh bao quanh một hệ "
               "thống tự động hóa cũ không thể thực hiện những việc cơ bản "
               "được yêu cầu (như cung cấp tự động hóa truy cập), cho đến "
               "việc ngắt hệ thống khỏi thế giới bên ngoài."))
    b.append(p("Một số công nghệ được đề xuất trong Mục 26.3 có thể được xem "
               "xét, cùng với các công nghệ khác. Một số chỉ cần cấu hình. "
               "Một số khác sẽ cần thiết bị hoặc hệ thống mới. Trong mọi "
               "trường hợp, cần thực hiện các bước ở mọi nơi rủi ro vượt quá "
               "mức chấp nhận được để giảm chúng xuống."))

    b.append(h4("26.2.7 Xác định kế hoạch thử nghiệm thành phần, tích hợp và "
                "sau lắp đặt",
                "26.2.7 Define Component, Integration, Post Installation "
                "Test Plans"))
    b.append(p("Sau khi các biện pháp đối phó đã được thiết kế hoặc mua sắm, "
               "chúng cần được thử nghiệm kỹ lưỡng để bảo đảm không gây ra "
               "vấn đề cho hệ thống nghiêm trọng hơn rủi ro mà chúng định "
               "giảm nhẹ. Nhìn chung, không nên thực hiện việc này trên một "
               "hệ thống hoặc mạng tự động hóa đang vận hành hoặc sản xuất. "
               "Nhà sản xuất có thể cung cấp thử nghiệm và hoặc chứng nhận. "
               "Một số đơn vị có hệ thống đào tạo hoặc thử nghiệm để dùng. "
               "Một số nhóm người dùng có thể làm việc với các nhà cung cấp "
               "để thực hiện thử nghiệm như vậy. Các phòng thí nghiệm quốc "
               "gia có thể hỗ trợ thử nghiệm. Điểm mấu chốt là đừng áp dụng "
               "một “cách sửa” cho hệ thống sản xuất—dù là cập nhật virus, "
               "bản vá hệ điều hành hay thay đổi cấu hình, hoặc một tường "
               "lửa mới—nếu chưa thử nghiệm ở nơi khác trước. Xét trong bức "
               "tranh lớn, điều này không khác bất kỳ hoạt động tích hợp hệ "
               "thống nào khác. Sau khi xây dựng một thay đổi, nó được xem "
               "xét và thử nghiệm kỹ lưỡng trước khi áp dụng cho một hệ "
               "thống đang vận hành. Đây chỉ là thực hành tốt."))

    b.append(h4("26.2.8 Hoàn thiện &amp; triển khai các biện pháp an ninh "
                "vận hành",
                "26.2.8 Finalize &amp; Implement Operational Security "
                "Measures"))
    b.append(p("Sau khi các biện pháp đối phó đã được xây dựng và thử nghiệm, "
               "chúng được áp dụng ở những nơi cần thiết. Việc này được thực "
               "hiện theo cách thức mà đơn vị áp dụng bất kỳ thay đổi nào "
               "khác, với sự phối hợp, kiểm soát, đào tạo nhân sự, ghi chép "
               "tài liệu phù hợp và tất cả các yếu tố khác thường được áp "
               "dụng."))

    b.append(h4("26.2.9 Báo cáo và phân tích định kỳ",
                "26.2.9 Routine Reporting and Analysis"))
    b.append(p("Việc xem xét nhật ký hệ thống, lưu lượng mạng, kết quả phát "
               "hiện xâm nhập và các thông tin khác, cũng như xem xét các "
               "mối đe dọa mới do nhà cung cấp và người dùng khác xác định, "
               "là một quá trình liên tục. Việc giám sát hiệu năng hệ thống "
               "xem xét khả năng xâm nhập từ bên ngoài hoặc bên trong, và "
               "các dấu hiệu của những vấn đề như vậy được phân tích để xác "
               "định có cần biện pháp đối phó bổ sung hay không."))

    b.append(h4("26.2.10 Kiểm toán và tuân thủ định kỳ",
                "26.2.10 Periodic Audit and Compliance"))
    b.append(p("Chương trình được kiểm toán hoặc xem xét lại để bảo đảm nó "
               "đang được thực hiện, và nó đang xử lý hiệu quả các rủi ro "
               "tiềm năng do xâm nhập hệ thống và mạng tự động hóa."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("26.1 Essential Concepts", "26.1 Essential Concepts"))
    b.append(p("There are many definitions of security, and many of them "
               "could apply to automation and control systems. Security is "
               "often thought of as the robustness of a system and its "
               "ability to deliver a service regardless of upsets, faults, "
               "failures, or other problems. In the electrical transmission "
               "and distribution industry, the term “operational "
               "security”<sup>1</sup> is defined as “the ability of a "
               "power system to withstand or limit the adverse effects of "
               "any credible contingency to the system including overloads "
               "beyond emergency ratings, excessive or inadequate voltage, "
               "loss of stability or abnormal frequency deviations.”"))
    b.append(note("<b>1.</b> Duke Energy Web site. Energy 101. Glossary of "
                  "Terms. 2005. "
                  "http://www.duke-energy.com/company/energy101/glossary/O.asp"))
    b.append(p("However, a number of factors have mandated a new, equally "
               "important meaning. These factors include:"))
    b.append(ul([
        "the advent of ubiquitous, easy to use, remote and network access to "
        "almost every automation and control system component;",
        "the trend to connect these components to phone lines, control "
        "networks, business systems, and even the Internet; and",
        "the risk of intentional or even inadvertent network induced system "
        "failures.",
    ]))
    b.append(p("In this context we need to re-define “system and network "
               "security.” System and network security includes the use of "
               "physical protection and electronic identification, "
               "authentication, authorization, filtering, blocking, access "
               "control, encryption, validation, detection, measurement, "
               "audit, monitoring, logging, and other technologies, with the "
               "objective of precluding unauthorized or unintended use, "
               "modification, disclosure, or destruction of automation and "
               "control systems, or associated informational assets. These "
               "activities are undertaken in an effort to reduce the risk of "
               "personal injury or possibility of endangering public health, "
               "loss of public or consumer confidence, disclosure of "
               "sensitive assets, and protection of business assets. These "
               "concepts are applied to any system in the production process "
               "and include both stand-alone and networked components. "
               "Communications between systems may be either through "
               "internal messaging or by any human or machine interfaces "
               "that authenticate, operate, control, or exchange data with "
               "any of these automation or control systems<sup>2</sup>."))
    b.append(note("<b>2.</b> Adapted from ANSI/ISA-TR99.00.02-2004 - "
                  "<i>Integrating Electronic Security into the Manufacturing "
                  "and Control Systems Environment</i>. www.isa.org"))

    b.append(h4("26.1.1 What Is System and Network Security?",
                "26.1.1 What Is System and Network Security?"))
    b.append(p("There are several aspects of this definition that should be "
               "highlighted. It should be applied in the broadest practical "
               "sense, encompassing all types of plants, facilities, and "
               "systems, in all industries. Automation and control systems "
               "include, but are not limited to:"))
    b.append(ul([
        "hardware and software systems such as distributed control systems "
        "(DCSs), programmable logic controllers (PLCs), supervisory control "
        "and data acquisition (SCADA) systems, networked electronic sensing, "
        "and monitoring and diagnostic systems;",
        "associated local or remote internal, human, network, or machine "
        "interfaces used to provide control, safety, and manufacturing "
        "operations functionality to continuous, batch, discrete, and other "
        "processes;",
        "basic process control systems (BPCS), safety instrumented systems "
        "(SIS), and associated systems such as advanced or multivariable "
        "controls, online optimizers, dedicated equipment monitors, and "
        "graphical interfaces.",
    ]))
    b.append(p("Hereinafter, we will use the singular term “automation "
               "systems” to mean all of these types of systems and "
               "equipment, in any similar or related application, in all "
               "industries and sciences. It is a relatively new "
               "consideration, because the ubiquitous connectivity which "
               "creates the risk is relatively new, and hence the need for "
               "this “discipline” is new. It is also an immature "
               "discipline. Like any other new consideration that is part of "
               "an overall process of concept, design, construct, startup, "
               "operate, maintain, and decommission, it is not well "
               "understood. Most installed legacy systems today do not have "
               "the inherent design features to provide adequate security. "
               "They are typically at great risk when connected or "
               "connectable to networks or communications outside the "
               "specific automation systems themselves. Thus, special "
               "treatment and programs to assure they are adequately "
               "protected are essential for these legacy systems, and "
               "careful consideration, configuration, and design is equally "
               "essential for new systems. With time, automation system and "
               "network security will become routine, as standards are "
               "developed, accepted, and implemented by vendors and users. "
               "Then, our vision of automation networks will routinely "
               "include all of the necessary aspects and features to assure "
               "adequate security. However, until that time, we must take "
               "steps to assure that the systems we specify, design, "
               "install, operate, maintain, and decommission, will not fail "
               "or otherwise compromise the owners because of security we "
               "failed to apply. This chapter will help you to be certain "
               "you have taken the appropriate steps."))
    b.append(p("Automation systems security is not the same thing as typical "
               "business system or “information technology” (IT) "
               "security. In fact, there are many critical differences. They "
               "share many similarities, and we apply appropriate IT "
               "practices, where and when appropriate, to automation systems "
               "and networks. If that was all we needed to do, there would "
               "be no need for this chapter in this book. We would include a "
               "sentence which says: “Follow Microsoft's recommendations "
               "for secure computing,” and we would be done. Well, perhaps "
               "a bit of an exaggeration, but close. There is a well "
               "established domain of IT security, and rather than ignore "
               "it, or use it as it is, we need to combine that expertise "
               "with automation system domain expertise to assure the "
               "functionality of our systems is unhindered by the security "
               "technology and practices we apply. A few quick examples "
               "will highlight these differences, and the need to work with "
               "all of the expert domains to accomplish the objectives, "
               "without harming the systems more than the electronic "
               "intrusions we are attempting to prevent:"))
    b.append(ul([
        "Learning your system – In order to properly secure your system, "
        "you need to know the system—services, connections, ports used, and "
        "so forth. There are a lot of automated software tools which can be "
        "run on a network to help inventory and define all the networked "
        "equipment and details of the network, including connections, ports, "
        "etc. So, you set off to “scan” your network with one of these "
        "tools, and your control system fails! A number of automation "
        "systems have been shut down or halted by typical IT network scans. "
        "One should never use a network scanning tool on an automation "
        "network without first assuring it will work and not stop the "
        "controllers or other key parts of the system. How can you be sure? "
        "Test it in a non-production environment that is really "
        "representative of your system, or talk to an expert such as your "
        "system vendor who has done so. It may be OK to reboot a user "
        "computer in a business environment. It is not OK to reboot or "
        "reset a controller that is performing critical 24/7 safety or "
        "control functions, because someone thought it would be nice to "
        "find out which ports it is using.",
        "Virus protection, access control, including authentication, "
        "authorization, and other technologies – These security measures "
        "simply cannot be applied to many legacy systems, nor to many of the "
        "systems still on the market today. However, those systems may be "
        "vulnerable. They do not have the processing power or other "
        "necessary features to handle the otherwise “essential” features "
        "or practices like antivirus programs. So do you give up? No, you "
        "work with IT and other experts to find alternatives which will "
        "provide adequate security commensurate with the risk.",
        "Software updates and patches – Microsoft has done an outstanding "
        "job developing a process to provide users with “critical” "
        "security updates as new vulnerabilities are discovered. If your "
        "operator workstation is running Windows XP, do you install the "
        "latest update? Not without full testing and vetting somewhere else, "
        "on a non-production system. Again, just like network scans, many "
        "automation and control systems failures have been caused by "
        "applying seemingly innocent patches or updates. Don't “just do "
        "it.” Find out if it is OK, and then and only then, do it. Are your "
        "systems too important to stand the risk until then? Then disconnect "
        "all external access in the interim.",
        "Passwords – Just think how your operators will react if you require "
        "them to type in a “strong” password to respond to a safety alarm "
        "and trip a system or component. In many companies, they would "
        "throw you out of the control room and tell you not to come back. "
        "Adding time for certain otherwise “good” security steps is not OK "
        "when operator response time is critical and practiced. The issues "
        "need to be addressed, but in different ways.",
    ]))
    b.append(p("Enough you say! Stop it! What do I do? The rest of this "
               "chapter provides a simple roadmap to address these kinds of "
               "issues, and more, in a comprehensive manner. All of the "
               "detail and required action is not spelled out here. Rather, "
               "the elements of a process you should follow are laid out, "
               "and references to detailed information on the process and "
               "technologies which you need to apply are provided. Adherence "
               "to good processes and procedures, and application-appropriate "
               "technologies, will not guarantee adequate security, but they "
               "will reduce risk and minimize the likelihood of system "
               "failures from electronic intrusions. Correctly implemented "
               "and applied, they will assure that you have taken reasonable "
               "steps to deal with a real threat."))

    b.append(h4("26.1.2 Different Systems Require Different Approaches",
                "26.1.2 Different Systems Require Different Approaches"))
    b.append(p("An additional point is critical in this overview—recognition "
               "there is no single “silver bullet” that will provide "
               "adequate security for your automation systems. There is no "
               "single “security appliance,” or “security procedure,” "
               "that you can apply, and then rest assured your networks and "
               "systems are secure. Automation systems networks are "
               "extraordinarily diverse. Technologies needed to protect them "
               "also are diverse (just look at the definition above). The "
               "systems are often mixtures of old and new technologies and "
               "hardware and software. And even when they are relatively "
               "homogenous, they involve people—people to design, install, "
               "operate and maintain them. Thus, having a securely designed "
               "hardware and software system is of little value if the "
               "operator posts his password on a little yellow sticky. "
               "Having excellent access controls, encryption, a complete "
               "understanding of your network, and personnel who understand "
               "the security risks, and are immune to social "
               "engineering<sup>3</sup>, will not overcome a weakness "
               "introduced by the addition of a typical modem left connected "
               "so your vendor can help you troubleshoot and resolve "
               "problems."))
    b.append(note("<b>3.</b> A technique used to unwittingly extract secret "
                  "information, such as passwords or other network access "
                  "information, from knowledgeable personnel. For example, "
                  "an intruder may call and pose as an IT network support "
                  "person, asking for an operator's login ID and password to "
                  "solve a network problem. Sound stupid? It works more "
                  "frequently than you would expect."))
    b.append(p("What all of this is saying is that, today, automation network "
               "and system security is necessarily an engineered solution, "
               "because each network and system is different—they have "
               "different vulnerabilities, and different abilities to "
               "protect themselves. Equally important, and perhaps obvious "
               "from these few simple examples, automation network and "
               "systems security is only as good as the weakest link in the "
               "chain. So, to have adequate security, you have to understand "
               "the chain and insist that security be applied to the entire "
               "chain! This means using a considered, comprehensive "
               "process—comprehensively applied to all aspects of system "
               "design, procurement, fabrication, installation, startup, "
               "operation and maintenance—from initial concept through "
               "operation and maintenance. It must be applied to your entire "
               "system—from hardware and software, (sensor or Intelligent "
               "Electronic Device<sup>4</sup> [IED], controllers, HMIs, and "
               "other components), to operator, maintenance, and engineering "
               "procedures, training, and actions. These procedures and "
               "training comprehensively applied to your personnel, your "
               "contractor's personnel, your system and network vendors and "
               "their personnel, and your design, operation and maintenance "
               "activities, to name a few areas that need to be covered. We "
               "will discuss essential elements of this process below."))
    b.append(note("<b>4.</b> IEDs are the term used in the utility industry "
                  "to describe microprocessor or computer based field "
                  "devices like time distance and other system protection "
                  "relays and other similar devices. They represent a "
                  "growing class of “smart” field devices used in all "
                  "industries which not only perform the sensor and control "
                  "functions of old transmitters, switches, final control "
                  "elements, and other similar devices, but also communicate "
                  "over control and other networks and provide more control, "
                  "safety, and diagnostic information to those networks than "
                  "ever before."))
    b.append(p("Once you understand your networks and their vulnerabilities, "
               "you can apply the technologies and measures, where "
               "appropriate, to reduce risks of intrusion to acceptable "
               "levels. Yes, there are a number of simple rules of thumb you "
               "can use to improve security in your systems. But they will "
               "be a waste of time and money, and may even reduce the "
               "reliability of your systems without benefit, unless you look "
               "at the entire picture with a comprehensive process. This "
               "chapter will help you to do that."))

    b.append(h4("26.2 Security Programs, Plans, and Policies",
                "26.2 Security Programs, Plans, and Policies"))
    b.append(p("There are two fundamental steps to securing automation "
               "networks and systems. The first is to understand your system "
               "and know its vulnerabilities and weaknesses. The second is "
               "to address the weaknesses which are unacceptable. As "
               "discussed in the last section, security of a system is only "
               "as good as the security of the “weakest link” in that "
               "system—be it human or electronic. Thus, a comprehensive "
               "approach is needed to identify all of the “links” or "
               "vulnerabilities, so they may be appropriately prioritized "
               "and addressed. This normally takes the form of a “program” "
               "developed and applied by the entity responsible for the "
               "automation system and network. The exact form or owner of "
               "such a program is not critical. It could be a part of an "
               "overall corporate IT security program, or a separate "
               "operating program, or a separate design process program. It "
               "could be owned by Operations, IT or Engineering. It could be "
               "part of an integrated risk management program or just "
               "focused on automation systems security. It doesn't matter, "
               "as long as it actively involves all the affected "
               "stakeholders and uses expertise from IT, Operations, and "
               "other perspectives. And, it must be focused on the unique "
               "aspects of automation systems and networks. In a similar "
               "manner, there is no single “right answer” to the magnitude "
               "of such a program. It needs to comprehensively cover the "
               "risks faced by the entity. This could result in a very "
               "simple program, or a very complex one, depending on the "
               "vulnerabilities and risks faced by a given entity."))

    b.append(h4("26.2.1 Know Your Systems' Weaknesses—Then Fix Them",
                "26.2.1 Know Your Systems' Weaknesses—Then Fix Them"))
    b.append(p("The first step is to understand your system and know its "
               "vulnerabilities and weaknesses. The second step is to "
               "address the weaknesses which are unacceptable. The "
               "weakest-link principle demands a comprehensive inventory of "
               "links, appropriately prioritized, in a program actively "
               "involving all affected stakeholders and IT, Operations and "
               "other expertise. It is not OK to simply say, “Oh, it is "
               "covered by our corporate IT security program”—not unless "
               "it really is—and that means lots of “cautions,” "
               "qualifiers, and additions that deal with the unique aspects "
               "of automation systems and network security. Having said "
               "that, there is no single “right answer” to the magnitude "
               "of such a program; it needs to comprehensively cover the "
               "risks faced by the entity, and could result in a very simple "
               "program or a very complex one, depending on the "
               "vulnerabilities and risks faced by a given entity. The "
               "following activities and steps have been found to be "
               "important to developing and employing an effective program, "
               "which addresses automation system and network "
               "security<sup>5</sup>."))
    b.append(note("<b>5.</b> These steps or elements to developing a program "
                  "are based on the program elements developed by the ISA's "
                  "Standards and Practices SP99 Committee – Manufacturing "
                  "and Control Systems Security, as published in "
                  "ANSI/ISA-TR99.00.02-2004 - <i>Integrating Electronic "
                  "Security into the Manufacturing and Control Systems "
                  "Environment</i>. www.isa.org"))

    b.append(h4("26.2.2 Developing a Program",
                "26.2.2 Developing a Program"))
    b.append(p("A program will cover all of the elements discussed in "
               "Section 26.2. As such, it will normally be more than a few "
               "evenings of work for some otherwise already busy manager or "
               "engineer. As such, the nature of the risk and importance of "
               "minimizing it needs to be understood and agreed upon by the "
               "organization. The program must be supported by top "
               "management and have sufficient priority to obtain the "
               "resources needed to identify and prioritize the high risk "
               "vulnerabilities—and to do something about them. Everyone "
               "has to do their part, even if it is only to understand the "
               "risk and immunize themselves against “social engineering.” "
               "All of this will typically require the following activities:"))
    b.append(ul([
        "The business case – Any effective automation systems and network "
        "security program needs management support at all levels. In order "
        "to obtain that, management will normally want to understand the "
        "risks and costs to minimize those risks at a macro level. They will "
        "want to see the “business case” for developing such a program. "
        "Industry organizations can help put this into a context that is "
        "meaningful for your industry; in some cases they have established "
        "guidelines and requirements to have security programs. Regardless, "
        "all entities should be able to quantify the costs of failure to "
        "operate, or of mis-operation due to automation systems failures. "
        "Indeed, many have already done so, in justifying current automation "
        "systems and automation system integration with business systems. "
        "Cyber security vulnerabilities are a new failure mechanism that "
        "needs to be considered, and the business case must be built to "
        "reduce this failure mechanism to acceptable levels.",
        "Leadership commitment, support, and funds – All stakeholders need "
        "to know this is an important activity, and they will be held "
        "accountable for its success. The scope of the effort should be "
        "proportional to the risk and funding needs to be commensurate with "
        "the risk and the scope.",
        "Charter and scope of program – A written charter and scope of the "
        "program is needed. In this area, as in many other parts of the "
        "“program” discussion, results can be faster and more cost "
        "effective if this activity is integrated into existing corporate "
        "programs. At the same time, the unique aspects of automation "
        "systems need to be made clear to the stakeholders, and addressed "
        "specifically.",
        "Building the team – This is key to the success of any program. "
        "Traditionally, there are organizational turf wars over computerized "
        "automation systems between IT organizations and operations or "
        "engineering organizations. This is no place to waste time and "
        "energy on such nonsense. Both disciplines' expertise is needed to "
        "identify vulnerabilities, develop countermeasures that will not "
        "cause more problems than the vulnerabilities they are attempting "
        "to resolve, and implement effective responses that meet the needs "
        "of the operating facilities at all levels of the organization. "
        "There are typically a number of others who could be involved as "
        "well—construction, vendors, contractors, and so forth. The program "
        "needs to address all of these areas. To be effective, participation "
        "and buy-in is needed from all of those affected. Make them part of "
        "your team.",
        "Training – As noted previously, social engineering and not using "
        "little sticky tags with passwords on them are two of many details "
        "on which all personnel need to be trained. Training is needed at "
        "several levels—training for all personnel at an awareness level "
        "and to avoid social engineering traps, and training for "
        "programmers, engineers, and operators on how to minimize risks in "
        "all steps—from system design to operation in the control room, and "
        "so forth. The main point is not to forget that people will be the "
        "weakest link, unless you address their lack of understanding and "
        "provide them with the knowledge to do the right thing.",
        "Corporate policy – There are several kinds of corporate “policy.” "
        "What we are talking about here is not the detailed policy that "
        "deals with things like how many characters (and of what type) are "
        "required in passwords, but rather the broad overall corporate view "
        "on a subject and how it should be handled by the organization. "
        "Having a policy statement that speaks specifically of automation "
        "system and network security is essential. It is the evidence of "
        "management commitment and support, and the recognition that "
        "automation system and network security is unique and needs to be "
        "treated carefully.",
        "Organization – Organizational assignments as a result of the policy "
        "and other factors are another important part of program "
        "development. They need to define who/which parts of the "
        "organization has responsibility, and how they will coordination "
        "and work with the other stakeholders. Most entities will find they "
        "need a singular leader to develop and run the program effectively.",
    ]))

    b.append(h4("26.2.3 Defining Risk Goals",
                "26.2.3 Defining Risk Goals"))
    b.append(ul([
        "What are the risks and what is acceptable? – The program should "
        "identify the risks from lack of security and have objectives and "
        "requirements which define the level of risk the entity is willing "
        "to accept. They may be stated in terms of production or impact, or "
        "any other measure that allows the entity's security team and "
        "management to make decisions as to what is needed. They should be "
        "commensurate with the treatment of other similar risks. They may "
        "be dynamic—changing as knowledge is gained and the vulnerabilities "
        "and potential countermeasures are better understood. In any case, "
        "they are needed as a framework to judge the scope and extent of "
        "the control systems and networks security program.",
    ]))

    b.append(h4("26.2.4 Assessing and Defining Existing System",
                "26.2.4 Assessing and Defining Existing System"))
    b.append(ul([
        "Inventory and mapping – This is the first extensive step involving "
        "the actual hardware and software used for automation systems and "
        "networks. There is significant information on developing and "
        "comprehensive inventory and mapping of equipment, networks and "
        "software in the referenced ISA Technical Reports. Making sure the "
        "maps are comprehensive, and defining the physical, logical, and "
        "electronic boundaries of the systems and networks is an essential "
        "base to further work, including identification of all systems and "
        "network connections—human interfaces as well as electronic "
        "interfaces.",
        "Identification of all connectivity – Identifying all connectivity "
        "is essential. This includes defining the manner in which system "
        "boundaries can be compromised, and the points where countermeasures "
        "should be taken if the risks are too high. Extra care needs to be "
        "exercised to find all connectivity, and define its nature. It "
        "includes not only the obvious, such as Ethernet ports, but also the "
        "operator and engineering human interfaces, floppy drives, USB "
        "ports, modem connections. A great deal of time can be spent "
        "categorizing such connections, but it may be more productive to "
        "simply treat them all as potential points of compromise and make "
        "sure the system security can deal with potential attacks from that "
        "vector. A key to remember is that the intended purpose of a "
        "connection is often irrelevant. The size or significance of the "
        "connection is only relevant from the viewpoint of how it may be "
        "used to attack the system or network. Any network path to a "
        "critical system component needs to be identified and addressed.",
    ]))

    b.append(h4("26.2.5 Conducting Risk Assessment and Gap Analysis",
                "26.2.5 Conducting Risk Assessment and Gap Analysis"))
    b.append(ul([
        "Identify threats, associated risks, and unacceptable risks. Once "
        "the systems, system boundaries, and connectivity or access points "
        "have been identified, the vulnerabilities of these access points "
        "(based on the type and nature of the security provided for each) "
        "can be compared to the risk goals or objectives established by the "
        "program. Where the risks exceed the goals, countermeasures are "
        "required.",
    ]))

    b.append(h4("26.2.6 Developing Countermeasures",
                "26.2.6 Developing Countermeasures"))
    b.append(p("Once unacceptable risks are defined, countermeasures are "
               "required to address each and reduce the risk to an "
               "acceptable level. These can range from improving passwords "
               "to adding a layer of security around a legacy automation "
               "system that cannot do the fundamental things required (like "
               "provide access automation), to disconnecting the system from "
               "the external world."))
    b.append(p("A number of technologies are suggested in Section 26.3, and "
               "can be considered, along with others. Some may simply "
               "require configuration. Others will require new equipment "
               "and/or systems. In any case, steps should be taken in all "
               "cases where risks exceed acceptable levels to reduce them."))

    b.append(h4("26.2.7 Define Component, Integration, Post Installation "
                "Test Plans",
                "26.2.7 Define Component, Integration, Post Installation "
                "Test Plans"))
    b.append(p("Once countermeasures have been designed or procured, they "
               "need to be tested thoroughly to assure they will not cause "
               "systems problems that are worse than the risk they are "
               "intended to mitigate. In general, this should not be done on "
               "an operating or production automation system or network. "
               "Manufacturers may be able provide such testing and or "
               "certification. Some entities have training or test systems "
               "they can use. Some users groups may be able to work with the "
               "vendors to accomplish such testing. National labs may be "
               "able to support such testing. The point is, don't apply a "
               "“fix” to a production system—whether it is a virus update, "
               "an operating system patch or configuration change, or a new "
               "firewall—without first testing it somewhere else. When "
               "considered in the big picture, this is no different than "
               "any other system integration activity. After developing a "
               "change, it is thoroughly reviewed and tested before applying "
               "it to an operating system. This is just good practice."))

    b.append(h4("26.2.8 Finalize &amp; Implement Operational Security "
                "Measures",
                "26.2.8 Finalize &amp; Implement Operational Security "
                "Measures"))
    b.append(p("Once countermeasures are developed and tested, they are "
               "applied where necessary. This is done in the same manner the "
               "entity would apply any other change, with appropriate "
               "coordination, controls, training for personnel, "
               "documentation, and all the other elements normally applied."))

    b.append(h4("26.2.9 Routine Reporting and Analysis",
                "26.2.9 Routine Reporting and Analysis"))
    b.append(p("Reviewing system logs, network traffic, intrusion detection "
               "results, and other information, as well as reviewing new "
               "threats identified by suppliers and other users, is an "
               "ongoing process. Monitoring system performance considers the "
               "possibility of external or internal intrusions, and "
               "indications of such problems are analyzed to determine if "
               "additional countermeasures are required."))

    b.append(h4("26.2.10 Periodic Audit and Compliance",
                "26.2.10 Periodic Audit and Compliance"))
    b.append(p("The program is audited or reviewed to assure it is being "
               "carried out, and it is effectively dealing with the "
               "potential risks of automation system and network "
               "intrusions."))

    return "".join(b)
