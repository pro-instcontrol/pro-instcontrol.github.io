# -*- coding: utf-8 -*-
"""ABOK Unit 31 - Operator Training.

Prose writer A: sections 31.1 through 31.3 in Vietnamese and English.
Table 31-1 is inserted at its first prose mention in 31.1. The integration
shell supplies the later sections, the author bio, the source note and the
copyright line. There are no figures in this unit.
"""
from abok_common import h4, p, ul
import abok_tbl311 as T


def body_vi():
    b = []

    b.append(h4("31.1 Giới thiệu", "31.1 Introduction"))
    b.append(p("Một người vận hành có năng lực là yếu tố then chốt trong bất "
               "kỳ cơ sở sản xuất nào. Dù các cơ sở vận hành ở các mức độ tự "
               "động hóa khác nhau, người vận hành vẫn là một phần quan "
               "trọng của hệ thống đó. Kiến thức của người vận hành về cách "
               "quy trình được thiết kế hoạt động là rất quan trọng để "
               "đảm bảo vận hành an toàn, hiệu quả và tiết kiệm chi phí."))
    b.append(p("Việc chỉ cung cấp đào tạo theo quy định của pháp luật liên "
               "bang, tiểu bang hoặc địa phương là chưa đủ. Mục đích phải "
               "là xây dựng một nền tảng kiến thức trong đội ngũ vận hành. "
               "Người vận hành cần có khả năng ứng phó phù hợp với mọi tình "
               "huống liên quan đến môi trường làm việc của họ."))
    b.append(p("Một cuộc khảo sát gần đây do ARC Advisory Group thực hiện cho "
               "thấy xu hướng đào tạo người vận hành ngày càng ít trang "
               "trọng hơn. Ngoại lệ của xu hướng này là “Startup-New "
               "Processes,” vốn ưu tiên đào tạo trong lớp học theo lịch "
               "trình (Scheduled Classroom Training). (Xem Bảng 31-1)."))
    b.append(T.training_methods("vi"))
    b.append(ul([
        "OJT – On-the-Job Training",
        "CBT – Computer-Based Training",
        "CR – Scheduled Classroom Training",
    ]))
    b.append(p("Việc ưu tiên OJT và sử dụng sổ tay vận hành là những phương "
               "pháp ít được định hướng hơn và dựa vào tự đào tạo hoặc kinh "
               "nghiệm của đồng nghiệp. Cách tiếp cận này có thể đủ để đạt "
               "được hiệu quả tổng thể, nhưng rất có thể sẽ không mang lại "
               "lợi thế cạnh tranh so với các nhà sản xuất tốt nhất trong "
               "ngành."))

    b.append(h4("31.1.1 Tại sao chúng ta đào tạo", "31.1.1 Why We Train"))
    b.append(p("Cùng một cuộc khảo sát của ARC cho thấy ba mục tiêu hàng đầu "
               "của đào tạo là cải thiện an toàn, tăng cường kiến thức về "
               "quy trình và nâng cao lợi nhuận của nhà máy. Vận hành an "
               "toàn đứng đầu danh sách với cách biệt hai đối một. Người "
               "vận hành được xem là một tài sản quan trọng của công ty."))

    b.append(h4("31.2 Quy trình đào tạo", "31.2 Training Process"))
    b.append(p("Một chương trình đào tạo thành công đòi hỏi lập kế hoạch, "
               "thực hiện và đánh giá. Cũng như bất kỳ dự án nào, lập kế "
               "hoạch từ đầu là chìa khóa. Việc lồng ghép khóa đào tạo vào "
               "bức tranh tổng thể là một yếu tố cần được cân nhắc."))
    b.append(p("Ngay cả chương trình không trang trọng nhất cũng cần có mục "
               "tiêu rõ ràng để đạt hiệu quả. Đào tạo về một thay đổi quy "
               "trình hoặc nâng cấp hệ thống chắc chắn phải mang lại lợi "
               "ích cho công ty. Hãy làm rõ những lợi ích đó cho người vận "
               "hành. Việc giành được sự đồng thuận của người vận hành sẽ "
               "biến họ thành một phần của quy trình và cho họ lý do để "
               "thay đổi."))
    b.append(p("Hãy tạo cho người tham gia một môi trường thoải mái, không "
               "gây căng thẳng. Khi có thể, hãy tổ chức đào tạo tránh xa các "
               "yếu tố gây nhiễu từ bên ngoài. Những sự phân tâm trong đào "
               "tạo ảnh hưởng đến tất cả mọi người liên quan."))
    b.append(p("Cần có đánh giá để hoàn tất chu trình đào tạo. Có hai phần "
               "trong đánh giá. Thứ nhất là xác định xem người vận hành đã "
               "chuyển hóa kiến thức trình bày vào sử dụng hay chưa. Việc "
               "này có thể chính thức hoặc không chính thức, có thể do nội "
               "bộ hoặc bên thứ ba thực hiện. Phương pháp phù hợp tùy thuộc "
               "vào mức độ quan trọng của chủ đề. Thứ hai là đánh giá bản "
               "thân quy trình đào tạo, đòi hỏi phản hồi từ người tham gia. "
               "Cả hai đều có thể được dùng để điều chỉnh và cải tiến quy "
               "trình."))

    b.append(h4("31.2.1 Quá trình học tập", "31.2.1 Learning Process"))
    b.append(p("Có bốn yếu tố cần được giải quyết để đảm bảo việc học tập:"))
    b.append(ul([
        "<b>Motivation (Động lực).</b> Người hướng dẫn cần thiết lập mối "
        "quan hệ tốt với người tham gia để chuẩn bị cho họ việc học tập. "
        "Học viên không được cảm thấy bị xúc phạm hay e ngại. Động lực đòi "
        "hỏi một bầu không khí thân thiện, cởi mở. Cần thiết lập mức độ "
        "quan tâm phù hợp, tương ứng với tầm quan trọng của nội dung được "
        "trình bày. Mức độ khó nên đòi hỏi họ phải suy nghĩ mà không gây "
        "cảm giác bực bội.",
        "<b>Reinforcement (Củng cố).</b> Củng cố tích cực thưởng cho hành vi "
        "đúng. Củng cố tiêu cực có thể cần thiết để thay đổi hành vi sai "
        "hoặc giúp “unlearn” một hoạt động không đúng hoặc một thói quen "
        "cũ. Cả hai có thể cần thiết để giúp học viên ghi nhớ những gì đã "
        "học.",
        "<b>Retention (Ghi nhớ).</b> Nếu học viên thấy ý nghĩa của thông "
        "tin, họ sẽ cố gắng áp dụng nó. Khả năng diễn giải và áp dụng đúng "
        "cách có nghĩa là quá trình học tập đã thành công. Việc ghi nhớ này "
        "liên quan trực tiếp đến lượng bài tập thực hành mà học viên có "
        "được trong quá trình đào tạo.",
        "<b>Transference (Chuyển hóa).</b> Đây là bước cuối cùng của quá "
        "trình học tập. Đó là khả năng của học viên mang kiến thức ra ngoài "
        "sang một môi trường mới và áp dụng đúng cách. Cũng như củng cố, "
        "điều này có thể có hai dạng. Chuyển hóa tích cực là dùng thông tin "
        "đã học để đạt được kết quả mong muốn. Chuyển hóa tiêu cực xảy ra "
        "khi hành vi là sai nhưng lại cho ra kết quả mong muốn. Cần đánh "
        "giá chuyển hóa tiêu cực để xác định xem đó có phải là cách tiếp "
        "cận chấp nhận được hay không. Nếu không, đây là cơ hội để đào tạo "
        "lại và có thể điều chỉnh quy trình đào tạo.",
    ]))
    b.append(p("Học tập ở người lớn là một quá trình khác với trẻ em hay "
               "thanh thiếu niên. Người lớn có nhu cầu đặc biệt với tư cách "
               "là người học. Có nhiều lý thuyết khác nhau về học tập người "
               "lớn, nhưng tất cả đều tập trung vào một số nguyên tắc cốt "
               "lõi. Việc học tập người lớn nên dựa trên kinh nghiệm, phải "
               "có ý nghĩa và được trình bày trong một môi trường tích cực. "
               "Loại hình giảng dạy này nên tập trung vào cả quá trình lẫn "
               "nội dung. Người hướng dẫn cần đóng vai trò là người tạo "
               "điều kiện (facilitator) hoặc nguồn tài nguyên hơn là một "
               "người giảng bài (lecturer)."))
    b.append(p("Người lớn có nền tảng kinh nghiệm và kiến thức lớn hơn trẻ "
               "em. Điều này đòi hỏi họ phải kết nối việc học với nền tảng "
               "đó. Thực tế, một số lý thuyết cho rằng người lớn cần có "
               "kiến thức trước đó thì mới có thể tiếp thu kiến thức mới."))
    b.append(p("Người lớn cần thấy lý do để học một điều gì đó. Họ cần thấy "
               "nội dung có liên quan đến tình huống của mình. Họ sẽ tập "
               "trung vào những khía cạnh hữu ích cho công việc. Họ là "
               "những người giải quyết vấn đề và học bằng cách thực hành."))
    b.append(p("Người lớn cần được tôn trọng. Người hướng dẫn phải thừa "
               "nhận nền tảng kinh nghiệm mà người tham gia mang đến. Bầu "
               "không khí nên không gây căng thẳng, sử dụng các kỹ thuật "
               "củng cố tích cực."))

    b.append(h4("31.2.2 Người hướng dẫn", "31.2.2 Trainers"))
    b.append(p("Thường thì việc đào tạo người hướng dẫn là rất quan trọng. "
               "Điều này đặc biệt quan trọng nếu phần lớn kiến thức về một "
               "quy trình nằm ngoài cơ sở. Quá trình “train the trainer” "
               "này thường căng thẳng hơn và tốn nhiều thời gian hơn đào "
               "tạo người vận hành. Nó có thể giúp thiết lập mối quan hệ "
               "lâu dài giữa học viên và người hướng dẫn. Nếu có thể, người "
               "hướng dẫn được đào tạo nên có cơ hội phát triển tài liệu "
               "đào tạo cho người vận hành."))
    b.append(p("<b>Know Your Audience.</b> Để tổ chức lớp học phù hợp, điều "
               "quan trọng là hiểu được trình độ kỹ năng của người tham "
               "gia. Nếu hệ thống điều khiển mới của bạn dựa trên PC và "
               "không có người vận hành nào từng dùng chuột hoặc thiết bị "
               "chỉ điểm, thì các thuật ngữ và kỹ thuật như “Click and "
               "Drag” sẽ đặt họ vào thế bất lợi. Việc đưa đào tạo kỹ năng "
               "cơ bản vào sớm trong chương trình với các buổi thực hành "
               "trực tiếp là rất quan trọng. Điều này càng quan trọng hơn "
               "nếu người vận hành có trình độ kỹ năng lẫn lộn, cần điều "
               "chỉnh các buổi đào tạo hoặc đào tạo bên ngoài để đưa mọi "
               "người lên cùng một trình độ trước khi trình bày nội dung "
               "chính. Điều này quay trở lại lý thuyết xây dựng trên kiến "
               "thức đã có (building-on-knowledge theory) của học tập "
               "người lớn."))
    b.append(p("<b>Additional Training.</b> Nếu quy trình là mới hoặc khác "
               "biệt đáng kể, nên cung cấp đào tạo rút gọn hoặc tổng quan "
               "cho các bộ phận khác trong nhà máy. Ví dụ, đào tạo nhân "
               "viên bảo trì về vận hành có thể cải thiện khả năng hỗ trợ "
               "hệ thống của họ. Sẽ dễ hơn nhiều để khắc phục sự cố khi "
               "bạn hiểu hệ thống được thiết kế hoạt động như thế nào."))

    b.append(h4("31.3 Chuẩn bị", "31.3 Preparation"))
    b.append(p("Rất khó đưa ra con số chính xác cho thời gian chuẩn bị một "
               "buổi đào tạo. Đối với tài liệu kỹ thuật, có thể mất dễ dàng "
               "từ vài giờ đến một ngày để soạn thảo cho một giờ tài liệu "
               "đào tạo. Bất kể thời gian đã bỏ ra, điều quan trọng là nêu "
               "rõ mục tiêu của buổi học. Cũng quan trọng là nhắc lại các "
               "mục tiêu để mọi người đi đúng hướng. Hãy dành đủ thời gian "
               "trong lịch trình để phát triển các dụng cụ trực quan và sổ "
               "tay hướng dẫn."))

    b.append(h4("31.3.1 Các hoạt động trước đào tạo",
                "31.3.1 Pre-Training Activities"))
    b.append(p("Điều quan trọng là học viên cũng phải được chuẩn bị, bên "
               "cạnh người hướng dẫn. Các gợi ý về hoạt động hoặc chương "
               "trình trước đào tạo để đảm bảo tất cả người tham gia có "
               "trình độ kỹ năng tương tự có thể mang ý nghĩa quyết định."))
    b.append(p("Cũng có thể quan trọng là cân nhắc ai sẽ được đào tạo cùng "
               "nhau. Trộn lẫn giám sát viên hoặc quản lý với người vận "
               "hành có thể tạo ra bầu không khí kìm hãm những câu hỏi quan "
               "trọng hoặc các vấn đề nhạy cảm. Hãy nhớ rằng môi trường "
               "tốt nhất cho việc học là môi trường không gây căng thẳng."))
    b.append(p("Hãy thông báo trước về những gì sẽ diễn ra. Nhiều thông tin "
               "sai lệch có thể lan truyền nhanh chóng khi kế hoạch không "
               "được truyền đạt. Điều này có thể tạo ra nhu cầu “unlearning” "
               "ngay cả trước khi khóa đào tạo bắt đầu."))

    b.append(h4("31.3.2 Thiết kế khóa học", "31.3.2 Course Design"))
    b.append(p("Như đã thảo luận ở trên, có hai quá trình liên quan: quy "
               "trình đào tạo và quá trình học tập. Mục tiêu là để quá "
               "trình đầu tiên tạo điều kiện cho quá trình thứ hai."))
    b.append(p("Điều quan trọng là giới hạn mỗi buổi học ở một vài ý chính "
               "xây dựng lẫn nhau hoặc có thể liên hệ với kiến thức hiện "
               "có của học viên. Hãy dành thời gian cho câu hỏi và đối thoại "
               "để lôi kéo cả lớp vào cuộc thảo luận. Nếu có thể, hãy xếp "
               "các khái niệm khó hơn vào đầu buổi học. Các dụng cụ trực "
               "quan giúp cải thiện khả năng ghi nhớ."))
    b.append(p("Trong môi trường lớp học, quá trình này hoạt động tốt với "
               "sự cân bằng giữa thuyết trình, thực hành, thảo luận và "
               "nghỉ giải lao thường xuyên. Hãy điều chỉnh nội dung buổi "
               "học nếu người vận hành được đào tạo ngoài giờ làm. Ngồi "
               "hàng giờ nghe thuyết trình ngay sau một ca làm kéo dài tám "
               "giờ sẽ không cải thiện được quá trình học tập."))
    b.append(p("Đào tạo tại chỗ (OJT) có thể được hưởng lợi từ thời gian "
               "thảo luận tránh xa môi trường sàn nhà máy. Nó có thể rất "
               "hiệu quả khi kết hợp với giảng dạy trong lớp học."))
    b.append(p("Các chương trình tự học có định hướng có thể phù hợp với "
               "một số người. Không phải ai cũng có thể hấp thụ tài liệu "
               "theo cách đó. Điều quan trọng là cung cấp hỗ trợ bổ sung "
               "cho những người cần nó. Điều này có thể ở dạng thảo luận "
               "tiếp theo hoặc gán một người cố vấn (mentor)."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("31.1 Introduction", "31.1 Introduction"))
    b.append(p("A competent operator is a critical element in any "
               "manufacturing facility. Even though facilities operate at "
               "varying levels of automation, the operators are a key part "
               "of that system. The operators’ knowledge of how the process "
               "is intended to function is crucial in providing a safe, "
               "efficient, and cost-effective operation."))
    b.append(p("It is not sufficient to provide only that training which is "
               "mandated by Federal, state or local regulations. The "
               "purpose should be to build a knowledge base within the "
               "operating personnel. Operators need to be able to respond "
               "appropriately to any and all circumstances associated with "
               "their work environment."))
    b.append(p("A recent survey performed by the ARC Advisory Group revealed "
               "the trend towards less formal operator training. The "
               "exception to this trend was in “Startup-New Processes,” "
               "which preferred Scheduled Classroom Training. (See Table "
               "31-1)."))
    b.append(T.training_methods("en"))
    b.append(ul([
        "OJT – On-the-Job Training",
        "CBT – Computer-Based Training",
        "CR – Scheduled Classroom Training",
    ]))
    b.append(p("The favored OJT and use of Operating Manuals are less "
               "directed methods and rely on self-training or experience of "
               "co-workers. This approach may be adequate to achieve "
               "overall performance effectiveness, but it is probably not "
               "going to lead to a competitive advantage compared to best "
               "in class manufacturers."))

    b.append(h4("31.1.1 Why We Train", "31.1.1 Why We Train"))
    b.append(p("That same ARC survey found the top three objectives for "
               "training were to improve safety, increase process "
               "knowledge, and improve plant profitability. Running the "
               "operation safely was at the top of the list by a two-to-one "
               "margin. Operators are considered an important company "
               "asset."))

    b.append(h4("31.2 Training Process", "31.2 Training Process"))
    b.append(p("A successful training program requires planning, execution, "
               "and evaluation. As with any project, upfront planning is "
               "key. Fitting the training into the big picture is an "
               "important consideration."))
    b.append(p("Even the most informal program requires clear objectives to "
               "be effective. Training on a process change or system "
               "upgrade must certainly have advantages to the company. Make "
               "those benefits clear to the operators. Gaining operator "
               "buy-in will make them part of the process and give them "
               "reason for the change."))
    b.append(p("Provide participants with a comfortable non-threatening "
               "environment. Where possible, hold training away from "
               "outside influences. Distractions during training affect "
               "everyone involved."))
    b.append(p("Evaluation is needed to complete the training cycle. There "
               "are two parts to the evaluation. The first is to "
               "adequately determine if the operators transferred the "
               "knowledge presented to use. This can be formal or "
               "informal. It can be performed internally or by a third "
               "party. The proper method depends on the critical nature of "
               "the subject. The second part is to evaluate the training "
               "process itself. This requires feedback from the "
               "participants. Both can to be used to adjust and improve "
               "the process."))

    b.append(h4("31.2.1 Learning Process", "31.2.1 Learning Process"))
    b.append(p("There are four elements that must be addressed to ensure "
               "learning:"))
    b.append(ul([
        "<b>Motivation.</b> The instructor needs to establish a rapport "
        "with participants to prepare them for learning. Students must not "
        "feel offended or intimidated. Motivation requires a friendly open "
        "atmosphere. There should be an appropriate level of concern "
        "established. This should match the level of importance of the "
        "material presented. The level of difficulty should require them "
        "to think without frustration.",
        "<b>Reinforcement.</b> Positive reinforcement rewards correct "
        "behavior. Negative reinforcement may be required to change "
        "incorrect behavior or to help “unlearn” an incorrect activity or "
        "an old practice. Both may be required to help students retained "
        "what they have learned.",
        "<b>Retention.</b> If the student sees meaning for information, he "
        "or she will attempt to apply it. The ability to interpret and "
        "apply correctly means the learning process was successful. This "
        "retention is directly related to the amount of practice the "
        "student gets during the training process.",
        "<b>Transference.</b> This is the final step of the learning "
        "process. It is the ability of the student to carry the knowledge "
        "outside to a new setting and apply it properly. As with "
        "reinforcement, this can take two forms. Positive transference is "
        "using the information taught to achieve the desired results. "
        "Negative transference occurs when behavior is incorrect, but "
        "results in the desired outcome. Negative transference should be "
        "evaluated to determine if it is an acceptable approach. If not, "
        "it presents an opportunity for retraining and possibly "
        "modification to the training process.",
    ]))
    b.append(p("Adult learning is a different process than that of children "
               "or teenagers. Adults have special needs as learners. There "
               "are several different theories on adult learning, but they "
               "all focus on some key fundamentals. Adult learning should "
               "be based on experiences, be meaningful, and be presented "
               "in a positive environment. This type of instruction should "
               "focus on the process as well as the content. The instructor "
               "needs to take on more the role of a facilitator, or "
               "resource, than a lecturer."))
    b.append(p("Adults have a base foundation of experience and knowledge "
               "greater than that of children. This requires them to "
               "connect learning to this foundation. In fact, some theories "
               "feel it is required for an adult to have prior knowledge "
               "to acquire new knowledge."))
    b.append(p("Adults must see a reason for learning something. They need "
               "to see the material has relevance to their situation. They "
               "will focus on the aspects that will be useful to them in "
               "their work. They are problem-solvers and learn by doing."))
    b.append(p("Adults need to be shown respect. Instructors must acknowledge "
               "the experience base the participants bring to the session. "
               "The atmosphere should be non-threatening, using positive "
               "reinforcement techniques."))

    b.append(h4("31.2.2 Trainers", "31.2.2 Trainers"))
    b.append(p("It is often important to provide instructor training. This "
               "is especially important if the body of knowledge about a "
               "process is concentrated outside the facility. This "
               "“train the trainer” process is normally more intense and "
               "requires more time than operator training. It can often "
               "help establish a long-term relationship between students "
               "and the instructor. If possible, the instructor being "
               "trained should have the opportunity to develop training "
               "materials for the operators."))
    b.append(p("<b>Know Your Audience.</b> In order to structure the class "
               "properly it is important to understand the skill levels of "
               "participants. If your new control system is PC-based, and "
               "none of the operators have used a mouse or pointing device, "
               "terms and techniques such as “Click and Drag” are going to "
               "put them at a disadvantage. It would be important to "
               "include that basic skills training early in the training "
               "with hands-on workshops. It is even more important if the "
               "operators have a mixed skill set to adjust training "
               "sessions or external training to get everyone at the same "
               "level before the main subject information is presented. "
               "This goes back to the building-on-knowledge theory of "
               "adult learning."))
    b.append(p("<b>Additional Training.</b> If the process is new or "
               "significantly different, it is a good idea to offer a "
               "modified or overview training to other plant disciplines. "
               "For instance, training maintenance personnel on operations "
               "can improve their ability to support the system. It is much "
               "easier to troubleshoot something when you understand how "
               "it is supposed to function."))

    b.append(h4("31.3 Preparation", "31.3 Preparation"))
    b.append(p("It is hard to put hard numbers to preparation time for a "
               "training session. For technical material, it can easily "
               "take several hours to a day of development to prepare one "
               "hour’s worth of training material. Regardless of the time "
               "spent preparing, it is important to state the objectives "
               "of the session clearly. It is also important to revisit "
               "the objectives to keep everyone on track. Allow sufficient "
               "time in the schedule to develop visual aids and manuals."))

    b.append(h4("31.3.1 Pre-Training Activities",
                "31.3.1 Pre-Training Activities"))
    b.append(p("It is important for the students to be prepared, as well as "
               "the instructor. Suggestions for pre-training activities or "
               "programs to ensure all participants are at similar skill "
               "levels can be crucial."))
    b.append(p("It can also be important to consider who will be trained "
               "together. Mixing supervisors or managers with operators can "
               "create an atmosphere that suppresses important questions "
               "or sensitive issues. Remember the best environment for "
               "learning is a non-threatening one."))
    b.append(p("Communicate what is going to happen in advance. A lot of "
               "misinformation can spread quickly when plans are not "
               "communicated. This can create “unlearning” requirements "
               "before the training even begins."))

    b.append(h4("31.3.2 Course Design", "31.3.2 Course Design"))
    b.append(p("As discussed earlier, there are two processes involved: a "
               "training process and a learning process. The goal is for "
               "the first to facilitate the second."))
    b.append(p("It is important to limit each session to a few key points "
               "that build on each other, or can be related to students’ "
               "existing knowledge. Allow time for questions and dialogue "
               "to draw the class into the discussion. If possible, arrange "
               "harder concepts for early in the session. Visual aids help "
               "improve retention."))
    b.append(p("In a classroom setting, the process works well with a "
               "balance of lecture, hands-on, discussion, and frequent "
               "breaks. Adjust session content if operators are being "
               "trained on overtime. Sitting through hours of lecture "
               "immediately following an eight-hour shift is not going to "
               "enhance the learning process."))
    b.append(p("On-the-job training (OJT) may benefit from discussion time "
               "away from the plant floor environment. It can be very "
               "effective in conjunction with classroom instruction."))
    b.append(p("Self-directed learning programs may work well for some. Not "
               "everyone is able to absorb material in that manner. It is "
               "important to provide supplemental support for those who "
               "need it. This can be in the form of follow-up discussion or "
               "assigning a mentor."))

    return "".join(b)
