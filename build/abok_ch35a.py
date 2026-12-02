# -*- coding: utf-8 -*-
"""ABOK Unit 35 - Automation Benefits and Project Justifications.

Prose writer A: sections 35.1 through 35.3.2 in Vietnamese and English.
Figures 35-1 and 35-2 are inserted in the capital-project discussion;
Figure 35-3 belongs to writer B at the start of 35.4. Equations (33-1)
and (33-2) retain the misprinted numbers of the source. The integration
shell supplies the title page, the later sections, the author bio, the
source note and the copyright line.
"""
from abok_common import h4, p, ul, eq, fig
import abokfig35a as F

E1 = ("NPV = \u2211<sub>t=1</sub><sup>n</sup> (Cash Inflows)<sup>t</sup> / "
      "(1 + rate)<sup>t</sup> \u2212 Initial Investment")
E2 = ("\u2211<sub>t=1</sub><sup>n</sup> (Cash Inflows)<sup>t</sup> / "
      "(1 + IRR)<sup>t</sup> = Initial Investment")


def body_vi():
    b = []

    b.append(h4("35.1 Bối cảnh", "35.1 Background"))
    b.append(p("Khi máy tính kỹ thuật số lần đầu được đưa vào sản xuất quy "
               "trình vào cuối những năm 1960, hứa hẹn của công nghệ mới này "
               "là không giới hạn. Nhiều quản đốc sản xuất đã xem công nghệ "
               "máy tính là chìa khóa để đưa hiệu suất của các nhà máy lên "
               "những tầm cao mới, và tạo ra những lợi thế cạnh tranh thực "
               "sự trong các dây chuyền sản xuất của họ. Phần lớn, sau hơn "
               "30 năm sử dụng công nghệ này trong các ngành công nghiệp "
               "quy trình, tầm nhìn đó vẫn chưa được hiện thực hóa."))
    b.append(p("Các quyết định về việc lắp đặt ban đầu các hệ thống tự động "
               "hóa dựa trên máy tính dường như được đưa ra trên cơ sở nhị "
               "nguyên. Nghĩa là, nhiều nhà sản xuất chỉ đơn giản thấy rằng "
               "điều quan trọng là phải lắp đặt công nghệ mới để vận hành "
               "hoạt động của mình. Dường như rất ít sự cân nhắc được dành "
               "cho tác động kinh tế mà hệ thống sẽ mang lại. Một cuộc khảo "
               "sát các quản đốc sản xuất cho thấy các động lực chính thúc "
               "đẩy nhà sản xuất mua hệ thống tự động hóa bao gồm mong muốn "
               "của họ là:"))
    b.append(ul([
        "Cải thiện chất lượng nhà máy.",
        "Cải thiện an toàn.",
        "Tăng tính linh hoạt trong sản xuất.",
        "Cải thiện độ tin cậy của hoạt động.",
        "Cải thiện việc ra quyết định.",
        "Cải thiện việc tuân thủ các quy định pháp lý.",
        "Tăng tỷ suất sản phẩm.",
        "Tăng năng suất.",
        "Tăng sản lượng sản xuất.",
        "Giảm chi phí sản xuất.",
    ]))
    b.append(p("Mặc dù ít ai có thể không đồng ý với danh sách này, dường như "
               "các tiêu chí này hiếm khi được đưa vào xem xét, dù là trong "
               "lúc mua hệ thống tự động hóa hay trong suốt vòng đời của hệ "
               "thống. Tuy nhiên, hầu hết các tiêu chí được liệt kê đều có "
               "tác động trực tiếp đến hiệu quả kinh tế liên tục của hoạt "
               "động sản xuất."))

    b.append(h4("35.2 Dự án vốn", "35.2 Capital Projects"))
    b.append(p("Các hệ thống tự động hóa thường được mua từ ngân sách vốn "
               "của nhà sản xuất. Do đó, bất kỳ cuộc thảo luận nào về lợi "
               "ích kinh tế của hệ thống và công nghệ tự động hóa cũng phải "
               "được tiến hành từ góc nhìn của quy trình lập ngân sách vốn "
               "và quản lý dự án trong các công ty sản xuất. Lập ngân sách "
               "vốn thường là một quá trình dài, đôi khi kéo dài nhiều năm "
               "cho mỗi dự án vốn. Quá trình được khởi động khi một đơn vị "
               "sản xuất xác định nhu cầu về một dự án vốn, sau đó xây dựng "
               "gói đề cử cho dự án được đề xuất và chuyển tiếp gói này cho "
               "ban hoạch định của công ty. Ban hoạch định đánh giá tất cả "
               "các dự án được đề cử theo các tiêu chí đủ điều kiện, cũng "
               "như theo nguồn vốn sẵn có, rồi lựa chọn một tập hợp các dự "
               "án được đề cử để thực hiện, thường là cho năm tài chính "
               "tiếp theo. Tại thời điểm này, dự án chuyển từ hoạch định "
               "sang thực thi. Một nhóm dự án được thành lập và cung cấp "
               "gói chào thầu cho một tập hợp nhà cung cấp có thể cung cấp "
               "các sản phẩm và dịch vụ cần thiết để đáp ứng các yêu cầu đã "
               "được xác định của dự án. Các nhà cung cấp được đánh giá, "
               "một nhà được lựa chọn, và đơn hàng được đàm phán và mua. "
               "Dự án được thực thi để lắp đặt hệ thống, khởi động và đưa "
               "hệ thống vào vận hành. Sau đó hệ thống được vận hành trong "
               "suốt vòng đời của nó và, về mặt lý thuyết, công việc được "
               "thực hiện để đạt được sự cải tiến liên tục từ hệ thống."))
    b.append(p("Điều thú vị cần lưu ý là, trong quy trình dự án vốn điển "
               "hình, các nhà cung cấp hệ thống tự động hóa hầu như không "
               "có tiếng nói về giải pháp thực tế là gì. Vào thời điểm yêu "
               "cầu chào giá (RFP) được đưa ra đấu thầu ở Bước 5 của quy "
               "trình điển hình được thể hiện trong Hình 35-1, giải pháp đã "
               "được xác định từ trước. Các nhà cung cấp chỉ cần đáp ứng "
               "bằng hệ thống có giá thấp nhất có thể phù hợp với định "
               "nghĩa giải pháp. Trong suốt thập kỷ qua, khi các nhà sản "
               "xuất đã giảm đáng kể số lượng nhân sự trong các phòng kỹ "
               "thuật, vấn đề này bắt đầu trở nên rất quan trọng, bởi giờ "
               "đây các nhà cung cấp có thể có nền tảng nhân lực kỹ thuật "
               "mạnh hơn so với các nhà sản xuất và có thể ở vị thế tốt "
               "hơn để xác định các giải pháp tự động hóa tạo ra hiệu suất."))
    b.append(fig(1, F.fig_f3501()))
    b.append(p("Vì các hệ thống tự động hóa được mua từ ngân sách vốn, việc "
               "hiểu rõ kinh tế học của ngân sách vốn là rất quan trọng để "
               "phân tích hiệu quả lợi ích kinh tế của các hệ thống tự động "
               "hóa. Hình 35-2 thể hiện một hồ sơ kinh tế vốn vòng đời điển "
               "hình. Biểu đồ cột phía dưới biểu diễn chi phí của dự án "
               "vốn, bao gồm phần cứng, phần mềm, kỹ thuật, lắp đặt, khởi "
               "động, chạy thử, vận hành và bảo trì."))
    b.append(p("Chi phí trong một dự án tự động hóa có xu hướng khá cao vào "
               "đầu vòng đời, do việc mua hệ thống, kỹ thuật, lắp đặt và "
               "khởi động. Chi phí có xu hướng ổn định sau khi khởi động và "
               "phần lớn bao gồm kỹ thuật, vận hành và bảo trì hệ thống "
               "đang diễn ra."))
    b.append(p("Về cuối vòng đời, chi phí tự động hóa hằng năm có xu hướng "
               "tăng lên, do thiết bị cũ, phụ tùng thay thế và sửa chữa, "
               "cũng như mức độ đào tạo tăng lên. Một rà soát trên một số "
               "dự án tự động hóa cho thấy hầu hết các nhà sản xuất có hiểu "
               "biết khá tốt về chi phí tự động hóa của mình, ngay cả khi "
               "họ không có chương trình cụ thể nào để ghi nhận các chi phí "
               "đó trong suốt vòng đời của thiết bị. Đường đứt nét phía "
               "trên biểu diễn lợi ích kinh tế thu được từ việc triển khai "
               "hệ thống tự động hóa."))
    b.append(fig(2, F.fig_f3502()))
    b.append(p("Lưu ý rằng giá trị này bắt đầu tại thời điểm khởi động và "
               "dự kiến sẽ tiếp tục tăng trong suốt thời gian sử dụng hữu "
               "ích của hệ thống tự động hóa. Cùng một cuộc rà soát các dự "
               "án tự động hóa đã cho thấy hầu hết các nhà sản xuất nắm rõ "
               "chi phí hệ thống tự động hóa của mình cũng cho thấy gần như "
               "không ai có bất kỳ hiểu biết nào về lợi ích thực sự do tự "
               "động hóa mang lại. Điều này là vì đường lợi ích trong Hình "
               "35-2 hiếm khi, nếu có, được đo lường. Người ta xác định rằng "
               "nhiều kỹ sư nghĩ rằng nhân viên tài chính trong nhà máy của "
               "họ đang đo lường lợi ích của từng khoản đầu tư vốn và "
               "không chuyển thông tin đó lại cho bộ phận kỹ thuật. Trên "
               "thực tế, các hệ thống tài chính hiện hành trong hầu hết các "
               "đơn vị sản xuất không thể ghi nhận thông tin lợi ích ở mức "
               "độ chi tiết như vậy. Đây là một vấn đề rất lớn khi cố gắng "
               "đánh giá lợi ích kinh tế thực sự do các khoản đầu tư tự "
               "động hóa mang lại."))

    b.append(h4("35.3 Lợi tức đầu tư", "35.3 Return on Investment"))
    b.append(p("Cách phổ biến nhất để thảo luận về lợi ích kinh tế của bất "
               "kỳ khoản đầu tư vốn nào là theo lợi tức đầu tư (ROI). Về "
               "cơ bản, ROI được định nghĩa là dòng tiền vào thu được từ "
               "một khoản đầu tư vốn, chẳng hạn như hệ thống tự động hóa, "
               "chia cho khoản đầu tư ban đầu được thực hiện trong một "
               "khoảng thời gian nhất định. ROI có thể được xác định theo "
               "nhiều cách."))
    b.append(p("Cách tiếp cận đơn giản và phổ biến nhất là đánh giá giá mua "
               "như là khoản đầu tư ban đầu của hệ thống tự động hóa đối "
               "với dòng tiền vào phát sinh từ việc triển khai hệ thống. "
               "Mặc dù cách tiếp cận theo giá mua thường được sử dụng, một "
               "cái nhìn đầy đủ hơn về ROI là đánh giá giá mua cùng với "
               "tất cả các chi phí ban đầu (chi phí dự án) khác liên quan "
               "đến dự án đối với dòng tiền vào tích lũy."))
    b.append(p("Một đánh giá đầu tư đầy đủ hơn là đánh giá giá mua, chi phí "
               "dự án và chi phí vận hành và bảo trì đang diễn ra đối với "
               "dòng tiền vào tích lũy, nhưng cách tiếp cận này hiếm khi, "
               "nếu có, được thực hiện. Trong bất kỳ trường hợp nào, cách "
               "tiếp cận đánh giá cơ bản vẫn như nhau: khi dòng tiền vào "
               "tích lũy bằng giá mua hoặc bằng giá mua cộng với chi phí dự "
               "án ban đầu, tùy theo phương pháp được sử dụng, thì đạt được "
               "lợi tức đầu tư 100%."))
    b.append(p("ROI thường được nêu theo thời gian, nếu mất chưa đến một "
               "năm để đạt lợi tức 100%, hoặc theo phần trăm, nếu mất hơn "
               "một năm để đạt 100%. Thời gian để đạt 100% ROI thường được "
               "gọi là \"thời gian hoàn vốn.\" Đáng tiếc là, thời điểm trong "
               "quy trình dự án vốn mà ROI thường được giải quyết là Bước "
               "6 (Hình 35-1), khi các nhà cung cấp tự động hóa thường được "
               "yêu cầu cung cấp phân tích ROI dự kiến cùng với đề xuất của "
               "họ. Phân tích này được xây dựng dựa trên những gì nhà cung "
               "cấp tin rằng các tính năng độc đáo trong sản phẩm của họ "
               "có thể mang lại nếu được sử dụng hiệu quả trong các hoạt "
               "động sản xuất."))
    b.append(p("Tin tốt cho các nhà cung cấp này là, sau khi các hệ thống "
               "tự động hóa được lắp đặt và vận hành, các nhà sản xuất hầu "
               "như không bao giờ quay lại kiểm tra xem các dự báo ROI có "
               "thực sự đạt được hay không. Một trong những yếu tố chính "
               "góp phần gây ra việc không thực hiện phân tích này là sự "
               "thiếu hụt đã nêu ở trên về bất kỳ cách hiệu quả nào để ghi "
               "nhận phía lợi ích của mô hình ROI trong một nhà máy đang "
               "vận hành. Các hệ thống kế toán hiện hành đơn giản là không "
               "có mức độ chi tiết cần thiết để tính toán và xác minh một "
               "cách có hệ thống phân tích ROI dạng này."))

    b.append(h4("35.3.1 Giá trị hiện tại ròng",
                "35.3.1 Net Present Value"))
    b.append(p("Phân tích ROI khá đơn giản, nhưng nó cũng có thể gây hiểu "
               "lầm một chút từ góc nhìn đưa ra quyết định có nên đầu tư "
               "vào một dự án tự động hóa hay không. Lý do là, nếu mất khá "
               "nhiều thời gian để đạt lợi tức 100%, số tiền đầu tư được "
               "tính dựa trên giá trị của tiền tại thời điểm khoản đầu tư "
               "được thực hiện, trong khi dòng tiền vào sẽ xuất hiện vào "
               "thời điểm sau. Từ góc nhìn giá trị, một dòng tiền vào dự "
               "kiến với số tiền nhất định tại một thời điểm trong tương "
               "lai không có giá trị bằng số tiền đó nếu được chi trả ngay "
               "hôm nay. Do đó, việc đánh giá dòng tiền vào tương lai ở mức "
               "giá trị tương đương với giá trị thực tế của chúng khi "
               "dòng tiền xuất hiện sẽ đánh giá quá cao lợi tức. Thời gian "
               "càng dài trước khi nhận được một dòng tiền cụ thể thì giá "
               "trị của nó tính bằng tiền hiện tại càng thấp. Phân tích "
               "ROI bỏ qua tình huống này. Khi cố gắng xác định nơi nên "
               "đầu tư ngân sách vốn của công ty, cần có một đánh giá phù "
               "hợp hơn về giá trị của tiền theo thời gian."))
    b.append(p("Ví dụ, nếu một công ty có ngân sách vốn là $1,000,000 và có "
               "hai dự án tiềm năng, mỗi dự án đều có chi phí $1,000,000, "
               "trong đó một dự án cho lợi tức $2,000,000 trong 20 năm và "
               "dự án kia cho lợi tức $1,500,000 trong 2 năm, thì đâu là "
               "khoản đầu tư vốn tốt nhất? Câu trả lời cho câu hỏi này "
               "không rõ ràng. Cần một cách tiếp cận tinh vi hơn đối với "
               "ROI để trả lời hiệu quả."))
    b.append(p("Hàm Giá trị hiện tại ròng (NPV) được thiết kế để giải "
               "quyết vấn đề này. NPV của một dòng tiền dự kiến trong một "
               "khoảng thời gian là một hàm có tính đến giá trị thời gian "
               "của tiền. Các đầu vào của hàm này là dòng tiền vào dự kiến "
               "theo thời gian, khoản đầu tư ban đầu và tỷ lệ chiết khấu. "
               "Tỷ lệ chiết khấu biểu diễn giá trị của một dòng tiền tương "
               "lai tính theo đơn vị tiền hiện tại. Kết quả của hàm này "
               "cho biết giá trị hiện tại của một chuỗi dòng tiền vào dự "
               "kiến theo thời gian trừ đi số tiền đầu tư ban đầu. NPV này "
               "có thể được so sánh với các khoản đầu tư tiềm năng khác để "
               "xác định khoản đầu tư vốn nào tốt hơn cho công ty."))
    b.append(p("Phương trình của NPV như sau:"))
    b.append(eq(E1, "33-1"))

    b.append(h4("35.3.2 Tỷ suất lợi nhuận nội bộ",
                "35.3.2 Internal Rate of Return"))
    b.append(p("Một cách tiếp cận thay thế để thực hiện phân tích NPV nhằm "
               "xác định giá trị của một khoản đầu tư vốn sẽ được hoàn trả "
               "trong một thời gian dài là Tỷ suất lợi nhuận nội bộ (IRR). "
               "IRR sử dụng cách tính cơ bản giống như NPV, nhưng biến số "
               "trong phép tính là tỷ lệ chiết khấu sẽ cho kết quả NPV bằng "
               "$0 trong khoảng thời gian đã chọn. Nói cách khác, tỷ lệ "
               "chiết khấu nào được dùng trong phép tính NPV sẽ cho giá trị "
               "bằng $0? Giá trị IRR càng cao thì khoản đầu tư càng tốt. "
               "Giải phương trình sau theo IRR sẽ cho phép tính phù hợp."))
    b.append(eq(E2, "33-2"))
    b.append(p("Cả NPV và IRR đều là các hàm tài chính phổ biến trong các "
               "gói phần mềm bảng tính tiêu chuẩn như Excel, cũng như các "
               "hàm tiêu chuẩn của máy tính tài chính. Sử dụng bảng tính "
               "hoặc máy tính tài chính là cách dễ dàng để thực hiện một "
               "trong hai phép tính. Cần lưu ý rằng, mặc dù cả NPV và IRR "
               "đều đưa ra dự báo phù hợp hơn về giá trị kỳ vọng của một "
               "dự án vốn, nhưng không phương pháp nào giải quyết được vấn "
               "đề cơ bản liên quan đến các dự án tự động hóa. Đó là: giá "
               "trị lợi ích hay dòng tiền vào liên quan đến hệ thống tự "
               "động hóa hiếm khi, nếu có, được ghi nhận trong hệ thống kế "
               "toán chi phí."))
    b.append(p("Điều này có nghĩa là ROI, NPV và IRR không thể được xác minh "
               "cho bất kỳ dự án tự động hóa nào theo thời gian. Dù phương "
               "pháp nào trong số này được dùng để biện minh cho khoản đầu "
               "tư tự động hóa trong quá trình đánh giá, vẫn rất khó xác "
               "minh giá trị thực tế của một dự án sau khi nó được triển "
               "khai. Vấn đề này phải được giải quyết thì các dự án tự "
               "động hóa mới có được bất kỳ độ tin cậy đầu tư nào."))
    b.append(p("Các cuộc phỏng vấn với các lãnh đạo trong ngành đã cho thấy "
               "một diễn tiến thú vị về độ tin cậy, xuất phát từ việc không "
               "thể xác minh các khoản đầu tư tự động hóa. Ba mươi năm "
               "trước, khi ban quản lý thực sự cảm thấy cần công nghệ tự "
               "động hóa để cạnh tranh, họ sẵn sàng phê duyệt các khoản đầu "
               "tư vốn; khi sau đó họ hỏi liệu ROI, NPV hay IRR có đạt "
               "được hay không, nhóm dự án trả lời là có, và các nhà quản "
               "lý đã tin. Hai mươi năm trước, các nhà quản lý chấp nhận "
               "điều đó. Mười năm trước, họ đặt nghi vấn. Ngày nay, họ bác "
               "bỏ nó. Việc xác thực giá trị do tự động hóa tạo ra để giành "
               "lại độ tin cậy như một công nghệ tạo giá trị đang trở nên "
               "cần thiết hơn bao giờ hết."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("35.1 Background", "35.1 Background"))
    b.append(p("When the digital computer was first introduced to process "
               "manufacturing in the late 1960s, the promise of that new "
               "technology was unbounded. Many manufacturing managers saw "
               "computer technology as the key to driving the performance "
               "of their plants to new levels, and driving real competitive "
               "advantages into their manufacturing lines. For the most "
               "part, after over 30 years of using this technology in the "
               "process industries, this vision has still not been realized."))
    b.append(p("Decisions on the initial installations of computer-based "
               "automation systems appeared to have been made on a binary "
               "basis. That is, many manufacturers just felt it was "
               "important to get the new technology installed in order to "
               "run their operations. Little consideration seems to have "
               "been given to the economic impact the system would provide. "
               "A survey of manufacturing managers indicated the primary "
               "motivators driving manufacturers to purchase automation "
               "systems include their desire to:"))
    b.append(ul([
        "Improve plant quality",
        "Improve safety",
        "Increase manufacturing flexibility",
        "Improve operations reliability",
        "Improve decision-making",
        "Improve regulatory compliance",
        "Increase product yields",
        "Increase productivity",
        "Increase production",
        "Reduce manufacturing costs",
    ]))
    b.append(p("Although few would disagree with this list, it appears "
               "these criteria are seldom taken into consideration either "
               "during the purchase of an automation system or over the "
               "system's lifecycle. However, most of the criteria listed "
               "have a direct impact on the ongoing economic performance of "
               "the manufacturing operation."))

    b.append(h4("35.2 Capital Projects", "35.2 Capital Projects"))
    b.append(p("Automation systems are typically purchased from "
               "manufacturers' capital budgets. Therefore, any discussion "
               "of the economic benefits of automation systems and "
               "technologies must be from the perspective of the capital "
               "budgeting and project process in manufacturing companies. "
               "Capital budgeting is typically a long process, often "
               "involving multiple years for each capital project. The "
               "process is initiated when a manufacturing operation "
               "identifies a need for a capital project and then develops a "
               "nomination package for the proposed project that is "
               "forwarded to corporate planners. Corporate planners evaluate "
               "all the nominated projects against qualifying criteria, as "
               "well as available capital and then select a set of "
               "nominated projects for implementation, typically for the "
               "following fiscal year. At this point, the project moves "
               "from planning to execution. A project team is convened and "
               "provides a bid package to a set of vendors who can provide "
               "the products and services necessary to satisfy the defined "
               "project requirements. The vendors are evaluated, one is "
               "selected, and the order is negotiated and purchased. The "
               "project is executed to install the system, start it up and "
               "get it operational. The system is then operated for its "
               "lifecycle and, in theory, work is done to get continuous "
               "improvement from the system."))
    b.append(p("It is interesting to note that, in the typical capital "
               "project process, automation systems vendors have little-to-"
               "no say on what the actual solution is. By the time the "
               "request for proposal (RFP) is put out for bid in Step 5 of "
               "the typical process shown in Figure 35-1, the solution has "
               "already been defined. Vendors must only respond with the "
               "lowest possible priced system that meets the solution "
               "definition. Over the past decade, as manufacturers have "
               "significantly reduced headcount in their engineering "
               "departments, this issue has begun to become very important "
               "because the vendors now may have a stronger engineering "
               "talent base than the manufacturers and may be in a better "
               "position to define performance-generating automation "
               "solutions."))
    b.append(fig(1, F.fig_f3501()))
    b.append(p("Since automation systems are purchased from capital "
               "budgets, it is very important to understand capital budget "
               "economics in order to effectively analyze the economic "
               "benefits of automation systems. Figure 35-2 displays a "
               "classic lifecycle capital economic profile. The lower bar "
               "chart represents the cost of the capital project including "
               "hardware, software, engineering, installation, start-up, "
               "commissioning, operations, and maintenance."))
    b.append(p("The costs in an automation project tend to be quite high at "
               "the beginning of the lifecycle, due to the purchase of the "
               "system, engineering, installation, and startup. The costs "
               "tend to level out after startup and are largely comprised "
               "of ongoing engineering, operations, and maintenance of the "
               "system."))
    b.append(p("Toward the end of the lifecycle, annual automation costs "
               "tend to increase, due to aged equipment, spare parts and "
               "repairs, as well as increased training levels. A review of "
               "a number of automation projects revealed that most "
               "manufacturers have a fairly good understanding of their "
               "automation costs, even if they do not have specific "
               "programs to capture them over the lifecycle of the "
               "equipment. The upper dashed line represents the economic "
               "benefit derived by the deployment of the automation "
               "system."))
    b.append(fig(2, F.fig_f3502()))
    b.append(p("Notice that this value begins at start-up and is expected "
               "to continuously grow over the useful life of the automation "
               "system. The same review of the automation projects that "
               "revealed that most manufacturers have a good handle on the "
               "cost of their automation systems also revealed that almost "
               "none of them had any understanding as to the true benefits "
               "provided by the automation. This is because the benefit "
               "line in Figure 35-2 is seldom, if ever, measured. It was "
               "determined that many engineers felt the finance people in "
               "their plants were measuring the benefit of each capital "
               "investment and were not passing that information back to "
               "engineering. The fact is the finance systems in place in "
               "most manufacturing operations cannot capture benefit "
               "information at this level of specificity. This is a huge "
               "problem when trying to assess the true economic benefit "
               "provided by automation investments."))

    b.append(h4("35.3 Return on Investment", "35.3 Return on Investment"))
    b.append(p("The most common way to discuss the economic benefit for any "
               "capital investment is in terms of return on investment "
               "(ROI). Basically, ROI is defined to be the cash inflows "
               "resulting from a capital investment, such as an automation "
               "system, divided by the initial investment made over a given "
               "period of time. ROI can be determined in a number of ways."))
    b.append(p("The simplest and most common approach is to evaluate the "
               "purchase price as the initial investment of the automation "
               "system against the cash inflows that result from the "
               "deployment of the system. Although the price approach is "
               "often utilized, a more complete view of ROI would be to "
               "evaluate the purchase price and all other initial (project) "
               "costs associated with the project against the accumulated "
               "cash inflows."))
    b.append(p("A more complete investment evaluation would be to evaluate "
               "the purchase price, project costs, and ongoing operational "
               "and maintenance costs against the accumulated cash "
               "inflows, but this approach is seldom if ever done. In any "
               "case, the basic evaluation approach is the same, when the "
               "accumulated cash inflows equal the purchase price or the "
               "purchase price plus initial project costs, depending on "
               "which method is utilized, 100% return on investment is "
               "achieved."))
    b.append(p("ROI is often stated in terms of time, if it takes less than "
               "one year to reach 100% return, or in terms of percentage, "
               "if it takes greater than one year to reach 100%. The time "
               "to reach 100%, ROI is often referred to as the \"payback "
               "period.\" Unfortunately, the point in the capital project "
               "process at which ROI is addressed is typically in Step 6 "
               "(Figure 35-1), when automation vendors are often asked to "
               "provide a projected ROI analysis with their proposals. "
               "This analysis is constructed based on what the vendor "
               "believes the unique features of their offering might be "
               "able to provide if effectively used in the manufacturing "
               "operations."))
    b.append(p("The good news for these vendors is that, after the "
               "automation systems are installed and operating, "
               "manufacturers almost never go back to check to see if the "
               "ROI projections were ever really achieved. One of the "
               "major contributing factors for not doing this analysis is "
               "the aforementioned lack of any effective way to capture "
               "the benefit side of the ROI model in an operating plant. "
               "The accounting systems in place just do not have the level "
               "of resolution necessary to systematically calculate and "
               "verify an ROI analysis of this type."))

    b.append(h4("35.3.1 Net Present Value", "35.3.1 Net Present Value"))
    b.append(p("An ROI analysis is quite simple, but it may also be a bit "
               "deceptive from the perspective of making a decision as to "
               "whether or not to invest in an automation project. The "
               "reason for this is, if it takes a fairly long time to get "
               "to 100% return, the amount of the investment is based on "
               "the value of the money at the time the investment is made, "
               "while the inflows will occur at a later time. From a value "
               "perspective, an expected cash inflow of a given amount at "
               "some future time is not worth the same as if that amount "
               "were paid today. Therefore, valuing future cash inflows at "
               "an equivalent amount to what they will actually be when "
               "the inflow occurs overvalues the return. The larger the "
               "amount of time that is expected to pass prior to receiving "
               "a particular cash inflow, the less it is worth in today's "
               "currency. An ROI analysis ignores this situation. When "
               "trying to make a determination on where a company's capital "
               "budget will be invested, a more appropriate evaluation of "
               "the worth of money over time is required."))
    b.append(p("For example, if a company has a capital budget of $1,000,000 "
               "and there are two potential projects that each would cost "
               "$1,000,000, one of which has a return of $2,000,000 over 20 "
               "years and the other $1,500,000 over 2 years, which would be "
               "the best capital investment? The answer to this question "
               "is not obvious. A more sophisticated approach to ROI is "
               "required to effectively answer."))
    b.append(p("The Net Present Value (NPV) function is designed to address "
               "this issue. The NPV of an expected cash flow over a period "
               "of time is a function that takes the time value of money "
               "into consideration. The inputs to this function are the "
               "expected cash inflows over time, the initial investment, "
               "and the discount rate. The discount rate represents the "
               "value of a future cash inflow in today's terms. The result "
               "of this function provides the current value of an expected "
               "time series of cash inflows minus the initial investment "
               "amount. This NPV can be compared to other potential "
               "investments to determine which potential capital "
               "investment is better for a company to make."))
    b.append(p("The equation of NPV is as follows:"))
    b.append(eq(E1, "33-1"))

    b.append(h4("35.3.2 Internal Rate of Return",
                "35.3.2 Internal Rate of Return"))
    b.append(p("An alternative approach to conducting an NPV analysis to "
               "determine the value of a capital investment that will pay "
               "back over an extended period of time is referred to as "
               "Internal Rate of Return (IRR). IRR uses that same basic "
               "calculation approach as NPV, but the variable in the "
               "calculation is the discount rate that will result if the "
               "NPV calculation results in $0 over the selected time "
               "period. In other words, what discount rate used in an NPV "
               "calculation results in a value of $0? The higher the value "
               "of the IRR, the better the investment. Solving the "
               "following equation for IRR would result in the appropriate "
               "calculation."))
    b.append(eq(E2, "33-2"))
    b.append(p("Both NPV and IRR are common financial functions in standard "
               "spreadsheet packages such as Excel, as well as standard "
               "functions of financial calculators. Using a spreadsheet or "
               "financial calculator is an easy way to perform either "
               "calculation. It should be noted that, although both NPV and "
               "IRR provide a more appropriate projection of a capital "
               "project's expected value, neither addresses the fundamental "
               "issue involved with automation projects. That is: the "
               "benefit value or cash inflows associated with an automation "
               "system are seldom, if ever, captured in a cost accounting "
               "system."))
    b.append(p("This means ROI, NPV, and IRR are not verifiable for any "
               "automation project over time. No matter which of these "
               "methods is employed to justify the automation investment "
               "during the evaluation process, it is still difficult to "
               "verify the actual value of a project after it is "
               "implemented. This issue must be addressed for automation "
               "projects to have any investment credibility at all."))
    b.append(p("Interviews with industry executives have revealed an "
               "interesting progression in credibility that has resulted "
               "from the lack of verifiability of automation investments. "
               "Thirty years ago, when management really felt they needed "
               "automation technology to compete, they readily approved "
               "capital investments; when they later inquired as to whether "
               "the ROI, NPV, or IRR were realized, the project team "
               "answered in the affirmative, and the managers believed it. "
               "Twenty years ago the managers accepted it. Ten years ago "
               "they questioned it. Today they reject it. It is becoming "
               "more essential than ever to validate the value generated "
               "by automation to regain its credibility as a value-adding "
               "technology."))

    return "".join(b)
