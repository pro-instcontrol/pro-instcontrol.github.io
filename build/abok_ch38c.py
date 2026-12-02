# -*- coding: utf-8 -*-
"""ABOK Unit 38 - prose module C.

Appendix A sections A.8 (Distributed Control) and A.9 (Hybrid Control), in
Vietnamese and English. Each language body has exactly two h4 headings and
four figures (A-9 through A-12). The integration shell owns the h2/h3, the
other sections, the author bio, the source note and the copyright.
"""
from abok_common import h4, p, ul, fig
import abokfig38c as F
import abokfig38d as G


def body_vi():
    b = []

    b.append(h4("A.8 Điều khiển phân tán", "A.8 Distributed Control"))
    b.append(p(
        "Sự ra đời của điều khiển phân tán đi kèm với những khả năng hữu ích "
        "của công nghệ video mới nổi trong việc hiển thị dữ liệu và cho phép "
        "người vận hành khởi tạo các tác động điều khiển “thông qua video”. "
        "Ưu điểm của phòng điều khiển trung tâm là cung cấp <i>thông tin</i> "
        "tập trung mà không đặt toàn bộ quá trình xử lý tại một vị trí dễ "
        "bị tổn thương, từ đó phân tán rủi ro."))
    b.append(p(
        "Điều khiển phân tán cũng tiết kiệm chi phí và giảm độ phức tạp của "
        "dây dẫn bằng cách gửi một tín hiệu số qua một cáp duy nhất, được "
        "dùng làm mạng truyền thông (đường cao tốc dữ liệu, data highway) "
        "kết nối các phần khác nhau của nhà máy. Phép màu của việc gửi nhiều "
        "tín hiệu qua một sợi dây là một công nghệ cũ, gọi là điện tín "
        "(telegraph). Việc sử dụng mã Morse thực chất là truyền thông số "
        "giá trị tương tự (ngược lại với thông tin thoại tương tự, như "
        "radio). Có thêm thông tin về chủ đề này trong chương “Truyền thông "
        "số”."))
    b.append(fig(9, F.fig_f3809()))
    b.append(p(
        "Kiến trúc mới này cho phép <i>phân bổ chức năng</i> (functional "
        "distribution) các tác vụ giữa nhiều bộ xử lý, giảm nguy cơ mọi thứ "
        "hỏng cùng lúc. Khi khả năng giảm các vòng lặp nối đất (ground loops) "
        "xuất hiện, việc cho phép <i>phân bổ vật lý</i> (physical "
        "distribution) cũng trở nên khả thi. Những đặc tính then chốt này "
        "bắt đầu mở ra nhiều khả năng mới trong việc liên kết thông tin tập "
        "trung với điều khiển cục bộ tại những nhà máy mà điều đó quan "
        "trọng."))
    b.append(p(
        "Cách nhìn của phòng điều khiển trung tâm về vận hành nhà máy mang "
        "đến cho người vận hành một cửa sổ duy nhất nhìn vào quy trình. Giờ "
        "đây người vận hành không còn phải đi tuần quanh nhà máy. Họ thực "
        "sự có thể “để ngón tay tự đi lại” (“let their fingers do the "
        "walking”) khi gọi từng bộ điều khiển hoặc nhóm bộ điều khiển lên "
        "màn hình để kiểm tra tiến độ của quy trình. Nếu cần, họ có thể dễ "
        "dàng thay đổi điểm đặt và đầu ra từ bàn phím, cũng như phản ứng với "
        "mọi báo động nếu quy trình “không bình thường” (“off normal”)."))
    b.append(p(
        "Hơn nữa, nếu quy trình của nhà máy yêu cầu, có thể có một số trạm "
        "vận hành dọc theo mạng này. Một trạm vận hành cục bộ có thể được "
        "đặt tại một khu vực cụ thể của nhà máy, hoặc làm việc từ cùng một "
        "đường cao tốc dữ liệu, hoặc được nối dây trực tiếp tới một cụm gồm "
        "một số vòng điều khiển."))
    b.append(p(
        "Ở mặt tích cực, điều khiển và giám sát phân tán nghĩa là các đoạn "
        "dây ngắn hơn, không còn dây dẫn giữa các bộ điều khiển và phòng "
        "điều khiển, rủi ro hỏng hóc thấp hơn, và một hệ thống dễ mở rộng "
        "hơn, nếu bạn muốn phát triển hệ thống dần dần mà không tốn nhiều "
        "chi phí thay thế."))
    b.append(p(
        "Ở mặt tiêu cực, các hệ thống điều khiển phân tán này vẫn phải nối "
        "dây cảm biến và phần tử cuối tới các tủ điều khiển, và việc kết "
        "nối các thành phần của các nhà cung cấp khác nhau không phải là "
        "chuyện nhỏ. Đó là lĩnh vực đang được giải quyết bởi I/O số—gọi là "
        "fieldbus, được trình bày trong “Truyền thông số”."))
    b.append(p(
        "Hãy nhớ lại nhận xét về việc các công ty dụng cụ xem bộ điều khiển "
        "bao gồm cả “bảng mặt” (“faceplate”)? Khác với các nhà cung cấp PLC "
        "chỉ cần một “hộp” để thực hiện một chức năng cụ thể, các nhà cung "
        "cấp DCS đều là những công ty dụng cụ với triết lý rằng giao diện "
        "người vận hành là một phần không thể tách rời của chức năng điều "
        "khiển quy trình. Kết quả là, các chiến lược điều khiển được cấu "
        "hình từ trạm làm việc, vốn được thiết kế gắn liền với các bộ điều "
        "khiển (Hình A-10). Điều này cho phép một cơ sở dữ liệu duy nhất và "
        "một giao diện người vận hành tích hợp hơn cho quản lý báo động "
        "tinh vi hơn cùng các chức năng vận hành khác. Nói một cách đơn "
        "giản, các tác động của người vận hành trong tự động hóa nhà máy "
        "theo truyền thống là “bật-tắt” (“on-off”), trong khi trong điều "
        "khiển quy trình, người vận hành xoay một van trong khi quan sát "
        "một đồng hồ—tác động mang tính “điều chỉnh cho đến khi” (“adjust "
        "until”) hơn."))
    b.append(fig(10, F.fig_f3810()))
    b.append(p(
        "Một điểm khác biệt nữa là PLC theo truyền thống không cần dự phòng "
        "hay truyền thông tinh vi. DCS thì lại thường cần dự phòng tinh vi "
        "và cái gọi là truyền thông “thời gian thực” (“real-time”). Không "
        "máy tính nào có thể làm việc trong “thời gian thực”, mà tốt nhất "
        "chỉ có thể hành động trong “thời gian đủ thực” "
        "(“real-enough-time”), bởi quy trình đang “chảy” liên tục. Để đạt "
        "được điều đó, các nhà cung cấp dụng cụ phải thiết kế bộ điều "
        "khiển, trạm làm việc và mạng truyền thông như một gói thống nhất. "
        "Không có phương pháp truyền thông chuẩn nào đủ nhanh, nên mỗi bên "
        "đã sửa đổi các chuẩn để đạt được các mạng “thời gian đủ thực” phù "
        "hợp với thiết kế bộ điều khiển và trạm làm việc riêng của mình."))
    b.append(p(
        "Ban đầu DCS dùng các trạm làm việc dựa trên UNIX, thường rất độc "
        "quyền, để đáp ứng nhu cầu “thời gian đủ thực” thực sự cần thiết, "
        "cũng như các chức năng điều khiển quy trình dạng dẫn hướng đặc "
        "thù mà các “máy kinh doanh” giao dịch dựa trên nền rời rạc không "
        "tính đến. Khi các công ty bắt đầu dùng Microsoft trong toàn bộ "
        "nhà máy, họ bắt đầu yêu cầu các trạm làm việc dựa trên PC. Điều "
        "này đặt ra không ít thách thức đáng kể cho các nhà cung cấp DCS, và "
        "họ đã bắt đầu vượt qua vì bản thân PC cũng vốn dựa trên giao dịch."))

    b.append(h4("A.9 Điều khiển lai", "A.9 Hybrid Control"))
    b.append(p(
        "Sẽ thật tuyệt nếu có được lợi thế chi phí và tính đơn giản của PLC "
        "kết hợp với sự tinh vi và khả năng mở rộng của DCS? Sẽ thật tuyệt "
        "nếu có được sức mạnh và sự tinh vi của điều khiển DCS ở quy mô nhỏ? "
        "Nhờ có bộ vi xử lý, những khả năng này đang dần thành hình. Điều "
        "chúng ta chưa đề cập đến là khả năng mới nổi của việc kết hợp một "
        "vài vòng điều khiển quy trình với một số liên kết logic rời rạc, "
        "sẽ hữu ích cho những ngành công nghiệp quy mô nhỏ đến trung bình "
        "có các đơn vị quy trình độc lập, chẳng hạn như nhà máy xử lý nhiệt "
        "và một số chức năng trong ngành thực phẩm."))
    b.append(p(
        "Một không gian thị trường mới đã mở ra nhằm mang lại năng lực sản "
        "xuất tốt hơn cho những nhà máy nhỏ hơn, vốn theo truyền thống phải "
        "“ghép nối tạm bợ” (“kludge together”) một dạng hệ thống điều "
        "khiển nào đó với ngân sách rất hạn chế. Việc có một câu trả lời tử "
        "tế cho những nhà máy nhỏ này là chuyện còn quá mới nên định nghĩa "
        "hoàn hảo vẫn chưa có. Giờ là câu hỏi lớn: hệ thống lai là gì? Điều "
        "đó tùy vào người bạn hỏi. Nếu bạn đọc nhiều bài trên các tạp chí "
        "chuyên ngành và lời lẽ tiếp thị của các nhà cung cấp khác nhau, "
        "bạn sẽ bắt đầu nhận ra có nhiều cách hiểu khác nhau về cụm từ "
        "này."))
    b.append(p(
        "Đó là lý do có một số nhầm lẫn—thậm chí tới mức một tạp chí điều "
        "khiển còn gợi ý rằng toàn bộ ý tưởng thực chất là một trò lừa của "
        "các công ty dụng cụ nhằm bán thêm hệ thống điều khiển! Bạn phải "
        "nhận ra rằng trong những ngày đầu của DCS vào thập niên 1970 và "
        "1980, vẫn có những DCS không thể thực hiện các tác động rời rạc, "
        "hoặc ít nhất là không tốt lắm. PLC thời đó nổi tiếng về việc "
        "triển khai kém điều khiển tương tự, đặc biệt là điều khiển đa vòng "
        "ngay cả ở mức tinh vi thấp. Rõ ràng <i>cả hai</i> thế giới đang "
        "tiến về phía nhau, nhưng cả hai thường mang theo hành lý của di "
        "sản ngay cả trong các thiết kế mới hơn. Đó là lý do vẫn còn một "
        "số định nghĩa, nghe <i>gần như</i> giống nhau nhưng lại khác nhau "
        "đôi chút."))
    b.append(p("Các định nghĩa bao gồm:"))
    b.append(ul([
        "Theo ngành (ARC Research, Hình A-11)",
        "Khả năng đầu vào và đầu ra",
        "I/O tương tự + rời rạc",
        "Chức năng (khả năng xử lý mẻ)",
        "Kiến trúc",
        "Ưu điểm của cả PLC và DCS",
        "Ít nhược điểm của cả hai (hy vọng vậy)",
    ]))
    b.append(fig(11, F.fig_f3811()))
    b.append(p(
        "Điều khiển lai lần đầu xuất hiện (theo tên gọi) vào đầu những năm "
        "1990 với một DCS cho phép người dùng thêm trạm làm việc dựa trên "
        "UNIX hoặc PC của bất kỳ nhà cung cấp nào vào hệ thống điều khiển. "
        "Nó độc đáo ở chỗ cho phép cấu hình các bộ điều khiển như một hệ "
        "thống, và chẩn đoán không bị giới hạn ở từng “hộp”, mà báo cáo cho "
        "toàn hệ thống, như một DCS. Đến lúc này, các trạm làm việc “nguyên "
        "hộp” (“out-of-the-box”) đã có thể được dùng, đặc biệt nếu một nhà "
        "máy đã chuẩn hóa với một nhà cung cấp trạm làm việc cụ thể. Tuy "
        "nhiên, vẫn còn vấn đề cần các tác động điều khiển quy trình dạng "
        "dẫn hướng, đặc biệt cho yêu cầu xử lý báo động và các chức năng "
        "giống như mẻ của quy trình."))
    b.append(p(
        "Vào thời điểm chuyển giao thiên niên kỷ, hầu hết nhà cung cấp đều "
        "đưa ra trạm làm việc dựa trên PC, nên điều này trở thành chuẩn. Nó "
        "bổ sung vào nhu cầu phần mềm có sẵn trên thị trường (COTS) của "
        "ngành. Tuy nhiên, để đạt được các chức năng quy trình cần thiết, "
        "hầu hết nhà cung cấp cũng đưa ra phần mềm đã chỉnh sửa riêng cho "
        "các PC này và khuyến nghị phần cứng cấp công nghiệp để tồn tại "
        "trong điều kiện khắc nghiệt của các ngành được phục vụ. Điều này "
        "đúng với cả các nhà cung cấp dụng cụ lẫn các nhà cung cấp PLC đã "
        "bước vào cái gọi là thị trường “ngành lai” (“hybrid industries”)."))
    b.append(p(
        "ARC, đơn vị định nghĩa “hybrid” là một danh mục ngành (Hình A-11), "
        "bắt đầu dùng thuật ngữ bộ điều khiển tự động hóa quy trình (PAC) "
        "để mô tả chức năng kết hợp của PLC và PC. Một PAC có thể bao gồm "
        "thiết bị từ các nhà cung cấp PLC, nhưng có thể được mở rộng để "
        "gồm thiết bị từ các nhà cung cấp của “DCS cỡ nhỏ . . . và có thể "
        "cả những bên không hoàn toàn phù hợp với danh mục nhà cung cấp "
        "nào.” Cũng lưu ý rằng các Hình A-7, A-10 và A-12 trông gần như "
        "giống nhau, chỉ khác ở từ ngữ được dùng. Sự khác biệt đang trở "
        "nên tinh tế hơn nhiều. Như hầu hết mọi thứ trong ngành này, hãy "
        "bắt đầu từ ứng dụng và các chức năng bạn cần thay vì nhãn dán khi "
        "mua một hệ thống điều khiển. Khuyến nghị của tôi? Hãy bắt đầu với "
        "câu trả lời đơn giản nhất cho nhu cầu của bạn và xây dựng dần lên "
        "khi bạn khám phá ra yêu cầu mới."))
    b.append(fig(12, G.fig_f3812()))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("A.8 Distributed Control", "A.8 Distributed Control"))
    b.append(p(
        "The advent of distributed control came with the useful capabilities "
        "of emerging video technologies to display data and to allow an "
        "operator to initiate control actions “through the video” as well. "
        "The advantage of the central control room was it provided "
        "centralized <i>information</i> without having all the processing "
        "in one vulnerable location, thereby distributing the risk."))
    b.append(p(
        "Distributed control also saved the cost and complexity of wiring by "
        "sending a digital signal through a single cable, which was used as "
        "a communication network (data highway) connecting the diverse "
        "portions of the plant. The magic of sending many signals through a "
        "single wire is an old technology, called the telegraph. The use of "
        "Morse code was really digitally communicating analog values (in "
        "contrast to analog voice-based information, like radio). There is "
        "more on this topic in the chapter “Digital Communications.”"))
    b.append(fig(9, F.fig_f3809()))
    b.append(p(
        "This new architecture permitted a <i>functional distribution</i> of "
        "the tasks among many processors, reducing the risk of everything "
        "failing at once. As capabilities for reducing ground loops emerged, "
        "it was also possible to allow <i>physical distribution</i> as well. "
        "These critical features began to open up many new possibilities for "
        "tying central information to local control in those plants where "
        "this is important."))
    b.append(p(
        "The central control room view of plant operation gives operators a "
        "single window to the process. Now operators no longer have to tour "
        "the plant. They can literally “let their fingers do the walking” "
        "as they call up each controller or group of controllers on a screen "
        "to check the progress of the process. If needed, they can easily "
        "make set point and output changes from the keyboard, as well as "
        "respond to any alarms if a process is “off normal.”"))
    b.append(p(
        "Furthermore, if a plant process requires it, there also can be "
        "several operator stations along this network. A local operator "
        "station can be positioned in a specific portion of the plant, "
        "either working from the same data highway, or wired directly to a "
        "cluster of some loops of control."))
    b.append(p(
        "On the plus side, distributed control and monitoring meant shorter "
        "wiring runs, no wires between controllers and control room, less "
        "risk of failure, and a more scalable system, if you wished to "
        "gradually grow the system without much cost of replacement."))
    b.append(p(
        "On the negative side, these distributed control systems still must "
        "wire sensors and final elements to control cabinets, and "
        "interconnection between different vendors’ components presented "
        "no small difficulty. This is the realm being addressed by digital "
        "I/O—called fieldbus, which is covered in “Digital Communications.”"))
    b.append(p(
        "Remember the comment about the instrument companies looking at "
        "controllers as including the “faceplate”? Unlike PLC suppliers who "
        "needed only a “box” to do a specific function, the DCS suppliers "
        "were all instrument companies with the philosophy that the "
        "operator interface was integral to the function of process "
        "control. As a result, the control strategies are configured from "
        "the workstation, which was designed integral to the controllers "
        "(Figure A-10). This enables a single database and a more integrated "
        "operator interface for more sophisticated alarm management and "
        "other operator functions. Simplistically, operator actions in "
        "factory automation were traditionally “on-off,” whereas in process "
        "control, the operator turned a valve while watching a gauge—the "
        "action was more “adjust until.”"))
    b.append(fig(10, F.fig_f3810()))
    b.append(p(
        "Another distinction was that PLCs had traditionally not needed "
        "redundancy or sophisticated communication. DCSs, however, usually "
        "did need sophisticated redundancy, and so-called “real-time” "
        "communication. No computer can do “real-time,” but at best has to "
        "act in “real-enough-time,” because the process is actively "
        "“flowing.” To achieve this, the instrument suppliers had to design "
        "controller, workstations, and communication networks as a single "
        "package. No standard communication method was fast enough, so they "
        "each modified the standards to achieve the “real-enough-time” "
        "networks to match their individual controller and workstation "
        "designs."))
    b.append(p(
        "DCSs originally used UNIX-based workstations, often very "
        "proprietary, to allow for the “real-enough-time” seriously needed, "
        "as well as for the unique navigational process functions not "
        "accounted for in discrete-based transactional “business machines.” "
        "As companies began using Microsoft throughout their plants, they "
        "began demanding PC-based workstations. This presented several "
        "significant challenges to the DCS suppliers, which they began to "
        "overcome because PCs were also transaction based."))

    b.append(h4("A.9 Hybrid Control", "A.9 Hybrid Control"))
    b.append(p(
        "Wouldn’t it be nice to have the cost advantage and simplicity of "
        "the PLC combined with the sophistication and scalability of the "
        "DCS? Wouldn’t it be nice to have the power and sophistication of "
        "DCS control on a small scale? Thanks to the microprocessor, these "
        "capabilities are emerging. What we haven’t mentioned yet was the "
        "emerging capabilities of combining a few process control loops and "
        "some discrete interlocking that would be helpful for those "
        "small-to-midsized industries that have stand-alone unit processes, "
        "such as heat treating plants and some food industry functions."))
    b.append(p(
        "A new market space opened to provide improved production "
        "capabilities for these smaller plants, which traditionally had to "
        "“kludge together” some sort of control system with a very limited "
        "budget. Having a decent answer for these small plants is so new "
        "that a perfect definition is wanting. Now for the big question: "
        "What is a hybrid system? It depends upon whom you ask. If you look "
        "at the many articles in the trade journals and the marketing words "
        "by the various vendors, you will begin to realize there are many "
        "different understandings of the phrase."))
    b.append(p(
        "That is why there is some confusion—even to the point where one "
        "control magazine suggested the whole idea is really a hoax by the "
        "instrument companies to sell more control systems! You must realize "
        "that in the early DCS days of the 1970s and 1980s, there were still "
        "DCSs that could not do discrete actions, or at least not very well. "
        "PLCs at that time were notable for their poor implementation of "
        "analog control, especially multiloop control of even low "
        "sophistication. Clearly <i>both</i> worlds have been moving towards "
        "each other, but both typically bring the baggage of their legacies "
        "even in their newer designs. That is why there are still several "
        "definitions, which <i>almost</i> sound alike, but are somewhat "
        "different."))
    b.append(p("Definitions include:"))
    b.append(ul([
        "Industry (ARC Research, Figure A-11)",
        "Input and output capability",
        "Analog + Discrete I/O",
        "Function (batch capability)",
        "Architecture",
        "Advantages of both PLCs and DCSs",
        "Few disadvantages of either (hopefully)",
    ]))
    b.append(fig(11, F.fig_f3811()))
    b.append(p(
        "Hybrid control first appeared (by name) in the early 1990s with a "
        "DCS that allowed users to add any supplier’s UNIX- or PC-based "
        "workstation to the control system. It uniquely allowed the "
        "controllers to be configured as a system, and diagnostics were not "
        "limited to each of the “boxes,” but reported on the system as a "
        "whole, like a DCS. By now “out-of-the-box” workstations could be "
        "used, especially if a plant had standardized with a particular "
        "workstation supplier. Nevertheless, there was still the issue of "
        "needing navigational-type process actions, especially for alarm "
        "handling requirements and process batch-like functions."))
    b.append(p(
        "By the turn of the millennium most suppliers offered PC-based "
        "workstations, so this has become the standard. It added to the "
        "commercial-off-the-shelf (COTS) needs of the industry. "
        "Nevertheless, to achieve the needed process functions, most "
        "suppliers also offer their own modified software for these PCs and "
        "recommend industrial-grade hardware to survive the harsh "
        "conditions of the industries served. This is true of the "
        "instrument suppliers and the PLC suppliers who have entered the "
        "so-called “hybrid industries” markets."))
    b.append(p(
        "ARC, which defined “hybrids” as an industry category (Figure A-11), "
        "began using the term process automation controller (PAC) to "
        "describe the combined functionality of PLCs and PCs. A PAC could "
        "include equipment from PLC suppliers, but might be stretched to "
        "include equipment from suppliers of “small DCSs . . . and perhaps "
        "could also include those who didn’t exactly fit either supplier "
        "category.” Also notice that Figures A-7, A-10, and A-12 look nearly "
        "alike, except for the words used. The distinctions are becoming "
        "much more subtle. Like most things in this business, begin with "
        "the application and functions you need rather than the labels when "
        "buying a control system. My recommendation? Start with the "
        "simplest answer for your needs and build upwards as you discover "
        "new requirements."))
    b.append(fig(12, G.fig_f3812()))

    return "".join(b)
