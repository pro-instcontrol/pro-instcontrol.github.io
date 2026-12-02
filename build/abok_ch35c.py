# -*- coding: utf-8 -*-
"""ABOK Unit 35 - final prose module C.

Sections 35.5 (Barriers to Success), 35.6 (Real-Time Cost Accounting) and
35.7 (References), in Vietnamese and English. The integration shell owns the
h2/h3, the earlier sections, the author bio, source note and copyright. Each
language body has exactly three h4 headings, one vector figure (35-8) and one
seven-item reference list, with no equations and no HTML tables.
"""
from abok_common import h4, p, ul, refs, fig
import abokfig35b as F


REFS_EN = [
    "1. Berliner, Callie, and James A. Brimson (editors). Cost Management "
    "for Today’s Advanced Manufacturing. Harvard Business School Press, 1988.",
    "2. Blevins, et al. Advanced Control Unleashed: Plant Performance "
    "Management for Optimum Benefit. ISA, 2003.",
    "3. Cooper, Robin, and Robert S. Kaplan. Cost &amp; Effect: Using "
    "Integrated Cost Systems to Drive Profitability and Performance. "
    "Harvard Business School Press, 1998.",
    "4. Friedmann, Paul G. Economics of Control Improvement. ISA, 1995.",
    "5. Gitman, Lawrence J. Principles of Managerial Finance. Tenth Edition. "
    "Addison-Wesley, 2003.",
    "6. Martin, Peter G. Bottom-Line Automation. ISA, 2002.",
    "7. Martin, Peter G. Dynamic Performance Management: The Path to World "
    "Class Manufacturing. Van Nostrand Reinhold, 1993.",
]

REFS_VI = [
    "1. Berliner, Callie, and James A. Brimson (editors). Quản lý chi phí "
    "cho sản xuất tiên tiến ngày nay. Harvard Business School Press, 1988.",
    "2. Blevins, et al. Giải phóng điều khiển tiên tiến: Quản lý hiệu suất "
    "nhà máy để đạt lợi ích tối ưu. ISA, 2003.",
    "3. Cooper, Robin, and Robert S. Kaplan. Cost &amp; Effect: Sử dụng "
    "các hệ thống chi phí tích hợp để thúc đẩy khả năng sinh lời và hiệu "
    "suất. Harvard Business School Press, 1998.",
    "4. Friedmann, Paul G. Kinh tế học của cải tiến điều khiển. ISA, 1995.",
    "5. Gitman, Lawrence J. Nguyên lý tài chính quản trị. Ấn bản thứ mười. "
    "Addison-Wesley, 2003.",
    "6. Martin, Peter G. Tự động hóa và lợi nhuận ròng. ISA, 2002.",
    "7. Martin, Peter G. Quản lý hiệu suất động: Con đường dẫn đến sản "
    "xuất đẳng cấp thế giới. Van Nostrand Reinhold, 1993.",
]


def body_vi():
    b = []

    b.append(h4("35.5 Những rào cản đối với thành công",
                "35.5 Barriers to Success"))
    b.append(p("Rào cản thứ nhất là cách tiếp cận thay thế hệ thống tự động "
               "hóa cho các dự án tự động hóa, cách tiếp cận gần như được "
               "dùng phổ biến ở mọi nơi. Cách tiếp cận thay thế hệ thống tự "
               "động hóa thường bắt đầu tại hầu hết các nhà máy công nghiệp "
               "khi ngân sách vốn của họ được phê duyệt cho một đợt nâng cấp "
               "hệ thống tự động hóa. Tại thời điểm đó, một nhóm dự án thường "
               "được thành lập để xác định các thông số kỹ thuật cho hệ "
               "thống tự động hóa mới sẽ được lắp đặt. Trong hầu hết các "
               "trường hợp, bản thông số kỹ thuật được xây dựng bằng cách "
               "xem xét chức năng của hệ thống đang lắp đặt hiện nay, sau đó "
               "xây dựng thông số kỹ thuật của hệ thống mới dựa trên hệ "
               "thống hiện có."))
    b.append(p("Điều này dẫn đến một yêu cầu chào thầu (RFP) được gửi cho "
               "một số nhà cung cấp tự động hóa để chào giá cạnh tranh. "
               "Thật không may, bản RFP này lại định nghĩa chính xác hệ "
               "thống cũ đã có sẵn. Các nhà cung cấp nhận ra rằng người "
               "thắng đơn hàng sẽ là người đáp ứng được thông số kỹ thuật "
               "với giá thấp nhất. Vì vậy, mặc dù họ có thể đã bổ sung "
               "những khả năng nâng cao hiệu năng đáng kể vào các hệ thống "
               "tự động hóa mới dựa trên máy tính của mình kể từ khi hệ "
               "thống cũ được lắp đặt, họ vẫn chào giá hệ thống có chi phí "
               "thấp nhất. Thường thì điều đó có nghĩa là tất cả các khả "
               "năng tiên tiến mà các nhà cung cấp đã đầu tư đều bị bỏ ra "
               "khỏi đề xuất. Kết quả cuối cùng là hệ thống mới được lắp "
               "đặt chỉ là bản thay thế tương đương về chức năng của hệ "
               "thống bị thay thế. Thay thế công nghệ cũ bằng công nghệ mới "
               "mà làm đúng y hệt công việc cũ thì hiếm khi dẫn đến những "
               "cải tiến đột phá."))
    b.append(p("Khi điều này được chỉ ra cho nhóm dự án của người dùng, "
               "phản hồi của họ thường là “đừng lo, sau khi hệ thống mới "
               "chạy ổn định, chúng ta sẽ tận dụng triệt để tất cả các khả "
               "năng tiên tiến.” Đây là lúc rào cản thứ hai bắt đầu phát "
               "huy tác dụng. Rào cản thứ hai là cách tiếp cận theo nhóm dự "
               "án được dùng trong hầu hết các dự án tự động hóa."))
    b.append(p("Các nhóm dự án gồm những kỹ sư trình độ cao được thành lập "
               "khi ngân sách vốn cho các dự án tự động hóa được phê duyệt. "
               "Nhóm dự án làm việc trên dự án suốt vòng đời của dự án. Một "
               "khi dự án hoàn thành, nhóm dự án sẽ giải tán. Một số thành "
               "viên có thể chuyển sang các dự án khác. Một số có thể ở lại "
               "nhà máy để quản lý các hoạt động kỹ thuật đang diễn ra. "
               "Nhưng các nguồn lực cần thiết để tận dụng các tính năng "
               "tiên tiến của hệ thống tự động hóa không còn sẵn có nữa. "
               "Kết quả là cái “sau này” mà mọi người từng hy vọng sẽ tận "
               "dụng các khả năng tiên tiến không bao giờ xảy ra."))
    b.append(p("Lợi ích ban đầu, nếu có, do hệ thống tự động hóa mang lại "
               "thường là lợi ích tốt nhất sẽ đạt được từ hệ thống trong "
               "suốt vòng đời của nó. Từ đó trở đi, lợi ích suy giảm liên "
               "tục."))

    b.append(h4("35.6 Kế toán chi phí thời gian thực",
                "35.6 Real-Time Cost Accounting"))
    b.append(p("Điểm tốt trong tất cả những điều này là, khi sự suy giảm "
               "liên tục về hiệu quả kinh tế đó đang diễn ra, chẳng ai biết "
               "đến cả. Đó là vì, trong hầu hết các trường hợp, khía cạnh "
               "lợi ích của hồ sơ kinh tế không được đo lường. Đây là rào "
               "cản thứ ba đối với thành công. Các hệ thống đo lường thường "
               "chỉ được đánh giá cao khi chúng đưa ra tin tốt."))
    b.append(p("Tin tức mà một hệ thống đo lường liên tục truyền tải về lợi "
               "ích kinh tế do tự động hóa mang lại có lẽ sẽ không mấy tích "
               "cực. Nhưng vì các phép đo lường đó không được thực hiện, "
               "hầu hết các nhà sản xuất không cảm nhận được nỗi đau của "
               "hiệu suất kém. Trong trường hợp này, không có tin tức lại là "
               "tin tốt. Hay có phải vậy không? Cách tiếp cận này từng ổn "
               "khi các nhà sản xuất quy trình không thể không thu được lợi "
               "nhuận đáng kể bất kể hoạt động của họ tốt hay kém. Trong môi "
               "trường kinh doanh toàn cầu khắc nghiệt ngày nay, cách tiếp "
               "cận đó đơn giản là không thể chấp nhận được."))
    b.append(p("Một kết quả đầy hứa hẹn từ toàn bộ phân tích này là, khi các "
               "chuyên gia trong hoạt động công nghiệp quan tâm đến các "
               "thước đo lợi ích kinh tế, dù chúng được tính toán kém chính "
               "xác và không thường xuyên, họ đã có thể đạt được những kết "
               "quả phi thường. Điều đó hàm ý rằng lợi ích kinh tế tiềm năng "
               "từ tự động hóa bị giới hạn bởi khả năng đo lường khía cạnh "
               "lợi ích của mô hình ROI. Hệ quả là, nếu khía cạnh lợi ích "
               "của mô hình được đo lường một cách có hệ thống và hiệu quả, "
               "nó sẽ khám phá ra mọi loại lợi ích tiềm năng chưa được khai "
               "thác từ các công nghệ tự động hóa."))
    b.append(p("Tin tốt trong toàn bộ cuộc thảo luận này là một số lãnh đạo "
               "điều hành tại các công ty sản xuất đã thúc đẩy một sự thay "
               "đổi căn bản trong cách các hệ thống kế toán chi phí hoạt "
               "động. Sự thay đổi này bắt đầu mang lại khả năng nhìn thấy rõ "
               "lợi ích của các hệ thống tự động hóa, cũng như của các sáng "
               "kiến cải tiến khác, và chính các hệ thống tự động hóa là "
               "then chốt để thực hiện sự thay đổi đó."))
    b.append(p("Các hệ thống kế toán chi phí truyền thống được xây dựng để "
               "cung cấp báo cáo tài chính hàng tháng cho hoạt động sản xuất "
               "ở cấp nhà máy. Công cụ kế toán phổ biến là báo cáo biến động "
               "(variance report), trình bày chi phí trên mỗi đơn vị sản "
               "phẩm được sản xuất cho từng dây chuyền sản phẩm theo từng "
               "tháng. Thông tin này đơn giản là không đủ để có được mức độ "
               "quan sát cần thiết đối với hoạt động của nhà máy. Các lãnh "
               "đạo điều hành đã thúc đẩy bộ phận kế toán cung cấp thông tin "
               "tài chính có độ phân giải cao hơn theo hai chiều: thời gian "
               "và không gian. Nghĩa là, họ muốn có dữ liệu chi phí thời gian "
               "thực ngay xuống đến cấp đơn vị công nghệ. Nếu có được dữ "
               "liệu đó, khả năng quan sát lợi ích do các khoản chi cho tự "
               "động hóa sẽ tăng lên đáng kể, và các phép tính ROI thực sự "
               "cho bất kỳ khoản đầu tư vốn nào trong nhà máy sẽ trở nên rõ "
               "ràng hơn nhiều."))
    b.append(p("Các kế toán viên đã bế tắc trong việc tạo ra thông tin tài "
               "chính đó theo thời gian thực. Họ không thể xác định được "
               "nguồn dữ liệu nào sẵn có ở tần suất như vậy và cho phép tính "
               "toán các thông tin chi phí và lợi nhuận phù hợp. May mắn "
               "thay, các kỹ sư nhà máy đã biết đến một cơ sở dữ liệu thời "
               "gian thực sẵn có trong nhà máy, đó là hệ thống thiết bị đo "
               "và điều khiển (plant instrumentation) vốn đã được dùng để "
               "giám sát và điều khiển quy trình. Đã được chứng minh là cơ "
               "sở dữ liệu thiết bị đo này cũng có thể được dùng hiệu quả "
               "làm dữ liệu nguồn cho các hệ thống kế toán nhà máy, cho phép "
               "thực hiện các phép tính kế toán thời gian thực cần thiết "
               "nhằm đánh giá ROI thực tế của các khoản đầu tư vào hệ thống "
               "tự động hóa."))
    b.append(p("Vị trí thích hợp để thực hiện các phép tính kế toán thời "
               "gian thực này là trong các hệ thống tự động hóa thời gian "
               "thực. Việc cố gắng thực hiện chúng trong các hệ thống CNTT "
               "rất khó khăn do thiết kế cố hữu của các hệ thống này. Các "
               "hệ thống tự động hóa được thiết kế để hoạt động theo thời "
               "gian thực và là nơi lý tưởng để khởi tạo các mô hình kế toán "
               "thời gian thực. Điều quan trọng cần lưu ý là cách tiếp cận "
               "này về bản chất xóa bỏ sự tách biệt truyền thống giữa hệ "
               "thống CNTT và hệ thống tự động hóa. Các mô hình kế toán thời "
               "gian thực được gọi là các thước đo hiệu năng động (dynamic "
               "performance measures), và mặc dù việc sử dụng các thước đo "
               "này vẫn còn ở giai đoạn sơ khởi, nhưng kết quả ban đầu đã "
               "rất đầy hứa hẹn."))
    b.append(fig(8, F.fig_f3508()))
    b.append(p("Mọi kỹ sư điều khiển quy trình đều nhận ra rằng, nếu một "
               "biến không thể đo lường thì không thể điều khiển được. Điều "
               "đó đúng cho cả biến vật lý, biến hóa học lẫn biến tài "
               "chính. Đối với nhân sự nhà máy, việc quản lý ROI của các hệ "
               "thống tự động hóa gần như là không thể, bởi cho đến nay ROI "
               "chưa hề được đo lường. Với sự xuất hiện của các thước đo "
               "hiệu năng động, khía cạnh lợi ích của mô hình ROI cuối cùng "
               "cũng có thể đo lường và sẵn có. Giờ đây, nhân sự nhà máy có "
               "thể thực sự nỗ lực kiểm soát ROI từ tự động hóa. Khi điều "
               "đó bắt đầu diễn ra, lợi nhuận thu được còn lớn hơn dự kiến. "
               "Các hệ thống tự động hóa một lần nữa bắt đầu trở thành "
               "phương tiện cải tiến hiệu năng, thay vì trở thành những "
               "“tội nghiệp cần thiết” như chúng đã từng bắt đầu trở thành."))
    b.append(p("Vì vậy, cách duy nhất thực sự để chứng minh với ban quản lý "
               "và các lãnh đạo điều hành trong sản xuất rằng khoản đầu tư "
               "của họ vào công nghệ hệ thống tự động hóa đã mang lại giá "
               "trị kinh tế như dự kiến là phải có một hệ thống kế toán có "
               "thể đo lường giá trị đó. Phần lớn các hệ thống kế toán hiện "
               "nay, dù cung cấp thông tin báo cáo tài chính hoàn toàn cần "
               "thiết, vẫn chưa đủ để đo lường tác động của các khoản đầu tư "
               "vào hệ thống tự động hóa hoặc gần như bất kỳ khoản đầu tư "
               "nào khác nhằm cải tiến hoạt động tại hiện trường sản xuất. "
               "Chúng đơn giản là không cung cấp dữ liệu cần thiết. Thêm vào "
               "đó, không có cách nào trích xuất thông tin về sự cải tiến "
               "từ dữ liệu mà chúng cung cấp."))
    b.append(p("Cần có kế toán chi phí thời gian thực xuống đến cấp đơn vị "
               "công nghệ, thậm chí có thể thấp hơn nữa, để có được các phép "
               "đo lường cần thiết về giá trị cải tiến. Bất cứ điều gì thiếu "
               "việc triển khai và phân tích các mô hình kế toán thời gian "
               "thực sẽ không cung cấp được mức thông tin cần thiết để "
               "chứng minh một cách đáng tin cậy khả năng thu hồi vốn của "
               "hệ thống tự động hóa."))
    b.append(p("Cũng cần lưu ý rằng việc phát triển và thu thập thông tin "
               "kế toán thời gian thực chính là điều cần thiết để dự báo "
               "chính xác ROI và IRR cho các dự án tự động hóa trong tương "
               "lai. Phần lớn các dự báo được đưa ra hiện nay dựa trên tập "
               "hợp các giả định không có căn cứ, và đang mất dần uy tín "
               "đối với ban quản lý sản xuất."))
    b.append(p("Một hệ thống kế toán thời gian thực cung cấp lịch sử về "
               "kinh tế của các dự án vốn, có thể dùng với mức độ tin cậy "
               "cao để dự báo khả năng thu hồi vốn dự kiến của các dự án "
               "được đề xuất. Thật không may, đây là một tình huống hơi "
               "giống kiểu “trứng gà, gà trứng”, bởi các hệ thống kế toán "
               "thời gian thực phải được lắp đặt và vận hành trong một thời "
               "gian thì mới thu thập đủ dữ liệu lịch sử để đưa ra dự báo "
               "hợp lý. Việc chuyển sang kế toán thời gian thực đã rất "
               "chậm, nhưng dường như đang tăng tốc. Tin tốt là kinh nghiệm "
               "ban đầu cho thấy giá trị kinh tế có thể đạt được nhờ áp "
               "dụng hiệu quả các công nghệ tự động hóa có thể lớn hơn "
               "nhiều so với mức đã dự báo. Một khi sự thật này được biết "
               "đến rộng rãi, sự tập trung vào cải thiện giá trị thông qua "
               "công nghệ hệ thống tự động hóa sẽ tăng lên đáng kể, dẫn đến "
               "một kỷ nguyên mới của tự động hóa dựa trên giá trị."))
    b.append(p("Một hệ quả thú vị của phân tích này là ROI truyền thống có "
               "thể là thước đo rất kém về giá trị của các hệ thống tự động "
               "hóa. Lý do là, một khi đạt được mức thu hồi 100%, ROI với "
               "tư cách là một thước đo thường bị bỏ qua, nhưng các hệ "
               "thống tự động hóa vẫn tiếp tục tạo ra giá trị kinh tế. "
               "Thật đáng tiếc và là một sự thiệt hại lớn khi bỏ qua giá trị "
               "liên tục được tạo ra bởi các hệ thống tự động hóa sau khi "
               "chi phí ban đầu của dự án đã được bù đắp. Với các thước đo "
               "kế toán thời gian thực sẵn có, một cách tiếp cận tốt hơn để "
               "đo lường lợi ích kinh tế của các hệ thống tự động hóa có thể "
               "dựa trên dòng tiền. Lợi ích dòng tiền từ khoản đầu tư vào "
               "tự động hóa có thể tiếp tục tích lũy và cải thiện trong suốt "
               "vòng đời của hệ thống và của các tài sản nhà máy bị ảnh "
               "hưởng. Nhìn theo cách này, giá trị kinh tế của tự động hóa, "
               "khi được áp dụng và đo lường hiệu quả, có thể và nên gấp "
               "nhiều lần giá và chi phí ban đầu của hệ thống. Chi phí vốn "
               "liên quan đến việc mua công nghệ tự động hóa trong hoạt "
               "động sản xuất đã bị giới hạn ở mức như vậy trong những năm "
               "gần đây đến mức nó thực sự có thể chứng minh là khoản đầu tư "
               "kinh doanh quan trọng nhất mà một công ty sản xuất có thể "
               "thực hiện."))
    b.append(p("Lợi ích tiềm năng từ tự động hóa là rất lớn, nhưng rất "
               "tiếc, cho đến nay vẫn chưa được hiện thực hóa hoặc chưa "
               "được nhìn thấy. Những thay đổi đang diễn ra trong cách các "
               "doanh nghiệp đo lường hiệu suất có thể cuối cùng cũng bắt "
               "đầu mang lại khả năng nhìn thấy giá trị mà công nghệ này "
               "thực sự có thể cung cấp—nếu chúng ta quản lý và đo lường nó "
               "một cách phù hợp với hoạt động kinh doanh."))

    b.append(h4("35.7 Tài liệu tham khảo", "35.7 References"))
    b.append(refs(REFS_VI))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("35.5 Barriers to Success", "35.5 Barriers to Success"))
    b.append(p("The first barrier was the <i>replacement automation "
               "approach</i> to automation projects that is almost "
               "universally used. The replacement automation approach begins "
               "at most industrial plants when their capital budget is "
               "approved for an automation system upgrade. At that point, a "
               "project team is typically established to determine the "
               "specifications for the new automation system to be "
               "installed. In most of these cases the specification is "
               "developed by looking at the functionality of the currently "
               "installed system, subsequently building the new system "
               "specification around the existing system."))
    b.append(p("This leads to a request for proposal (RFP) that is provided "
               "to a number of automation suppliers for a competitive bid. "
               "Unfortunately, this RFP exactly defines the old system that "
               "is already in place. The suppliers realize that the one who "
               "will win the order is the one who meets the specification at "
               "the lowest price. Therefore, even though they may have added "
               "significant performance enhancing capabilities to their new "
               "computer-based automation systems since the old system had "
               "been installed, they propose their lowest-cost system. "
               "Typically, this means that all of the advanced capability in "
               "which the suppliers have invested is left out of the "
               "proposal. The net result is the new system being installed "
               "is an exact functional replacement for the system being "
               "replaced. Replacing old technology with new technology that "
               "does the exact same thing seldom leads to breakthrough "
               "improvement."))
    b.append(p("When this is pointed out to the user’s project team, their "
               "response is typically “don't worry, once the new system is "
               "up and running, we will take full advantage of all of the "
               "advanced capabilities.” This is when the second barrier "
               "starts to take effect. The second barrier is the <i>project "
               "team approach</i> used on most automation projects."))
    b.append(p("Project teams of highly qualified engineers are established "
               "when capital budgets for automation projects are approved. "
               "The project team works on the project throughout the project "
               "cycle. Once the project is completed, the project team goes "
               "away. Some of the members may go on to other projects. Some "
               "may remain in the plant to manage ongoing engineering "
               "activities. But the resources required to take advantage of "
               "the advanced features of the automation system are no longer "
               "available. As a result, the “<i>later on</i>” when everyone "
               "was hoping to take advantage of advanced capabilities never "
               "happens."))
    b.append(p("The initial benefit, if any, provided by an automation "
               "system is typically the best benefit that will be realized "
               "through the system over its lifecycle. From that point, "
               "there is a continuous degradation of benefit."))

    b.append(h4("35.6 Real-Time Cost Accounting",
                "35.6 Real-Time Cost Accounting"))
    b.append(p("The good news in all of this is that, as this continuous "
               "degradation of economic performance happens, nobody knows "
               "it. This is because, in most cases, the benefit side of the "
               "economic profile is not measured. This is the third barrier "
               "to success. Measurement systems are typically only valued if "
               "they are providing good news."))
    b.append(p("The news that might be provided by a measurement system that "
               "continuously communicates the economic benefit due to "
               "automation would probably not be very positive. But since "
               "these measurements are not being made, most manufacturers do "
               "not feel the pain of poor performance. In this case, no news "
               "is good news. Or is it? This approach was fine when process "
               "manufacturers could not help but make significant profits no "
               "matter how good—or bad—their operations were. In today’s "
               "tough global business environment, this approach is just not "
               "acceptable."))
    b.append(p("One promising result from all of this analysis was that, "
               "when the professionals in industrial operations paid "
               "attention to the economic benefit measures, even if poorly "
               "calculated on an infrequent basis, they were able to realize "
               "phenomenal results. This implies the potential economic "
               "benefit from automation is limited by the ability to measure "
               "the benefit side of the ROI model. The implication is that, "
               "if the benefit side of the model were made measurable in a "
               "systematic and effective manner, it would uncover all kinds "
               "of untapped potential benefits from automation technologies."))
    b.append(p("The good news in this entire discussion is a number of "
               "executives in manufacturing companies have been pressing for "
               "a fundamental change in the way cost accounting systems "
               "work. This change is starting to bring visibility to the "
               "benefit of automation systems, as well as other improvement "
               "initiatives, and the automation systems are critical to the "
               "implementation of this change."))
    b.append(p("Traditional cost accounting systems have been developed to "
               "provide monthly financials for manufacturing operations at "
               "the plant level. The common accounting vehicle is the "
               "variance report, which presents cost per unit product made "
               "for each product line manufactured on a monthly basis. This "
               "information is just not sufficient to get the necessary "
               "level of visibility into plant operations. Executives have "
               "been pushing accounting to be able to provide "
               "higher-resolution financial information from two dimensions: "
               "time and space. That is, the executives have been pushing "
               "for real-time cost data right down to the process unit level. "
               "If such data were available, the visibility into the benefit "
               "due to automation expenditures would significantly increase "
               "and true ROI calculations for any plant capital investment "
               "would become much more visible."))
    b.append(p("Accountants have been stymied as to how to generate this "
               "financial information on a real-time basis. They have not "
               "been able to determine a data source that is available at "
               "such frequencies and that will enable the calculation of the "
               "appropriate cost and profit information. Fortunately, plant "
               "engineers have been aware of an available real-time plant "
               "database in the form of the plant instrumentation that is "
               "already used for process monitoring and control. It has been "
               "demonstrated that this plant instrument database can also be "
               "effectively used as source data for plant accounting systems "
               "enabling the necessary real-time accounting calculations that "
               "can be used to evaluate the actual ROIs for the automation "
               "system investments."))
    b.append(p("The appropriate location for these real-time accounting "
               "calculations to be made is in the real-time automation "
               "systems. Trying to execute them in the IT systems is very "
               "difficult to accomplish due to the inherent design of the IT "
               "systems. Automation systems are designed to work in real "
               "time and are the ideal location for the origination of the "
               "real-time accounting models. It is important to note that "
               "this approach essentially dissolves the traditional "
               "separation between the IT and automation systems. The "
               "real-time accounting models are referred to as dynamic "
               "performance measures, and although the use of such measures "
               "is still in its infancy, the initial results have proven to "
               "be very promising."))
    b.append(fig(8, F.fig_f3508()))
    b.append(p("Every process control engineer realizes that, if a variable "
               "is not measurable, it is not controllable. This goes for "
               "physical, chemical, and financial variables. It has been "
               "nearly impossible for plant personnel to manage the ROI of "
               "automation systems because, to this point, it has not been "
               "measured. With the advent of dynamic performance measures, "
               "the benefit side of the ROI model is finally measurable and "
               "available. Now, plant personnel can really work to control "
               "the ROI from automation. As this has begun to take place, the "
               "resulting returns have been even greater than expected. "
               "Automation systems are starting to become vehicles for "
               "performance improvement once again, rather than the "
               "“necessary evils” they had started to become."))
    b.append(p("The only true way, therefore, to prove to manufacturing "
               "management and executives that an investment they made in "
               "automation system technology has realized the economic value "
               "projected is to have an accounting system that can measure "
               "it. For the most part, today’s accounting systems, although "
               "providing absolutely necessary financial reporting "
               "information, are insufficient in measuring the impact of "
               "automation system investments or almost any other investment "
               "made to improve plant floor operations. They just do not "
               "provide the necessary data. In addition, there is no way to "
               "extract the improvement information from the data they do "
               "provide."))
    b.append(p("Real-time cost accounting down to the process unit level, "
               "and perhaps even below that level, is required to get the "
               "necessary measurements of improvement value. Anything short "
               "of implementing and analyzing the real-time accounting "
               "models will not provide the necessary level of information "
               "to credibly provide automation system payback."))
    b.append(p("It should also be noted that the development and collection "
               "of real-time accounting information is what is required to "
               "do accurate projections of ROI and IRR for future automation "
               "projects. The projections being provided for the most part "
               "today are based on sets of unsubstantiated assumptions that "
               "are losing credibility with manufacturing management."))
    b.append(p("A real-time accounting system provides a history of capital "
               "project economics which can be used with a high degree of "
               "credibility to project the expected payback of proposed "
               "projects. Unfortunately, this is a bit of a <i>chicken-and-egg</i> "
               "situation in that the real-time accounting systems must be "
               "installed and operating for a period of time in order to "
               "collect sufficient historical data to make reasonable "
               "projections. The move toward real-time accounting has been "
               "very slow, but appears to be accelerating. The good news is "
               "that initial experience has shown the economic value "
               "improvements that can be realized through the effective "
               "application of automation technologies can be much greater "
               "than has been projected. Once this fact becomes general "
               "knowledge, the focus on value improvement through automation "
               "system technology will increase significantly, which should "
               "lead to a new era of value-based automation."))
    b.append(p("An interesting corollary to this analysis is that traditional "
               "ROI may be a very poor measure of the value of automation "
               "systems. The reason is that, once 100% return is reached, ROI "
               "as a measure is typically ignored, but the automation systems "
               "keep generating economic value. It is a shame and a huge "
               "disservice to ignore the ongoing value generation incurred "
               "by automation systems once the initial project cost has been "
               "covered. With real-time accounting measures available, a "
               "better approach to the measurement of economic benefits of "
               "automation systems may be based on cash flow. The cash flow "
               "benefit from automation investment can keep accruing and "
               "improving over the life of system and the plant assets that "
               "are impacted. Viewed in this manner, the economic value of "
               "automation, effectively applied and measured, can and should "
               "be many times the original price and cost of the system. The "
               "capital cost involved in acquiring automation technology in "
               "manufacturing operations has been under such limitations in "
               "recent years that it may actually prove to be the most "
               "significant business investment a manufacturing company can "
               "make."))
    b.append(p("The potential benefits from automation are huge, but, "
               "unfortunately, have not been realized or visible to this "
               "point. Changes occurring in the way businesses measure "
               "performance may finally start to drive visibility into the "
               "value that this technology could really provide—if we just "
               "manage it and measure it in an appropriate business manner."))

    b.append(h4("35.7 References", "35.7 References"))
    b.append(refs(REFS_EN))

    return "".join(b)
