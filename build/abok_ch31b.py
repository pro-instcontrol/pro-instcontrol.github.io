# -*- coding: utf-8 -*-
"""ABOK Unit 31 - Operator Training.

Final prose module B: sections 31.4 through 31.6 (PDF pp.383-385,
printed pp.394-396), in Vietnamese and English. It owns the four-item
reference list of 31.6. The integration shell supplies the title page,
the topic highlights, modules A and B, the About the Author heading and
bio, the source note and the copyright line. Each language body has
exactly eight h4 headings and the same ordered sequence of markup calls.
"""
from abok_common import h4, p, ul, refs

REFS = [
    "ARC Advisory Group. ARC Insight #2005-21MPH, April 2005.",
    "Blevins, Terry, et al. Advanced Control Unleashed: Plant Performance "
    "Management for Optimum Benefit. ISA, 2003. pages 383-385 and 389.",
    "Dale, Edgar. Audiovisual Methods in Teaching. Revised edition. "
    "Dryden Press, 1954.",
    "Lieb, Stephen. “Principles of Adult Learning.” VISION, 1991",
]


def body_vi():
    b = []

    b.append(h4("31.4 Phong cách huấn luyện", "31.4 Training Styles"))
    b.append(p("Phong cách huấn luyện thường được quyết định bởi nội dung, "
               "ngân sách, giới hạn thời gian và nhiều yếu tố khác. Nhiều "
               "yếu tố trong số đó có thể không liên quan gì đến yêu cầu "
               "thực hiện công việc chất lượng. Nhìn chung, người lớn ghi "
               "nhớ mọi thứ theo những cách sau:"))
    b.append(ul([
        "10% những gì họ đọc",
        "20% những gì họ nghe",
        "30% những gì họ nhìn thấy",
        "50% những gì họ nhìn và nghe",
        "70% những gì họ nói và viết",
        "90% những gì họ nói trong khi đang làm",
    ]))
    b.append(p("Đây là những chìa khóa quan trọng khi quyết định sự kết hợp "
               "giữa các phương pháp huấn luyện. Các phương pháp sau đây mô "
               "tả từng cách tiếp cận khác nhau và nơi chúng có thể được "
               "áp dụng."))

    b.append(h4("31.4.1 Sổ tay vận hành", "31.4.1 Operating Manuals"))
    b.append(p("Đây chủ yếu là cách phân phát thông tin và tự học, có thể "
               "hữu ích cho các nội dung mang tính lý thuyết hơn. Định dạng "
               "có thể là bản in hoặc bản điện tử. Cách này vẫn có thể cần "
               "bao gồm sự tương tác với huấn luyện viên hoặc với những "
               "người khác trong nhóm thực hiện cùng chức năng."))
    b.append(p("Công nghệ điện tử hoặc Web rất phù hợp để xây dựng các "
               "mô-đun tương tác. Điều này không thay được yếu tố “human "
               "touch” và sự củng cố từ huấn luyện viên, vốn là một khía "
               "cạnh quan trọng của việc học."))
    b.append(p("Khả năng ghi nhớ có thể trở thành vấn đề nếu hoạt động "
               "tương tác và củng cố duy nhất là đọc thông tin."))

    b.append(h4("31.4.2 Huấn luyện tại chỗ", "31.4.2 On-the-Job Training"))
    b.append(p("OJT hoạt động tốt đối với những thay đổi đơn giản trong "
               "vận hành. Nó cũng có thể là công cụ mạnh mẽ khi dùng làm "
               "phần bổ trợ cho một chương trình huấn luyện có cấu trúc hơn. "
               "Phương pháp này có thể cần thời gian theo dõi sau đó, và "
               "cũng có thể cần sự tương tác nhóm."))
    b.append(p("Phong cách này có thể gây khó khăn khi cố gắng củng cố "
               "huấn luyện về các điều kiện bất thường. Trong điều kiện "
               "vận hành bình thường, có thể không tạo ra được các điều kiện "
               "bất thường hoặc khẩn cấp để người vận hành phản ứng."))

    b.append(h4("31.4.3 Huấn luyện trong lớp học", "31.4.3 Classroom Style"))
    b.append(p("Môi trường lớp học có thể rất hữu ích trong việc thiết lập "
               "không khí cho khóa huấn luyện. Hãy nhớ rằng không khí của "
               "khóa học giúp đặt ra kỳ vọng và cải thiện khả năng ghi nhớ "
               "của người tham gia."))
    b.append(p("Huấn luyện chỉ bằng bài giảng có thể trở nên nhàm chán nếu "
               "không gắn trực tiếp với các hoạt động áp dụng cụ thể. Việc "
               "đưa vào các hoạt động thực hành, dù ở hiện trường hay trên "
               "mô phỏng, thực sự có thể củng cố một ý và giúp ghi nhớ lâu "
               "hơn. Mô phỏng đặc biệt hữu ích để huấn luyện các điều kiện "
               "bất thường. Một cách làm tốt là bắt đầu bằng bài giảng, tiếp "
               "đến thực hành, rồi thảo luận lại về một vài nội dung liên "
               "quan."))
    b.append(p("Giữ không khí cởi mở và thân thiện. Thu hút người học, thử "
               "thách họ. Sự kích thích sinh ra học hỏi. Các câu hỏi rất "
               "quan trọng. Hãy ghi danh sách câu hỏi được đặt ra trước "
               "lớp. Dùng bảng trắng hoặc bảng giấy lớn. Xem lại những câu "
               "hỏi đó với các lớp khác nếu huấn luyện được chia theo ca. "
               "Theo dõi và trả lời các câu hỏi chưa được giải đáp."))
    b.append(p("Nghỉ giải lao thường xuyên. Nếu khóa huấn luyện kéo dài, hãy "
               "đảm bảo có đồ uống và đồ ăn nhẹ. Giữ cho khu vực thoải mái. "
               "Sự tập trung cần dành cho nội dung."))

    b.append(h4("31.4.4 Huấn luyện bằng máy tính",
                "31.4.4 Computer-Based Training"))
    b.append(p("Huấn luyện bằng máy tính có thể có hai dạng. Dạng thứ nhất "
               "có thể đơn giản chỉ là phân phát tài liệu huấn luyện dưới "
               "dạng điện tử. Nó cũng có thể bao gồm tài liệu hướng dẫn, các "
               "bài học và các phiên hỏi đáp. Đối với một số nhóm kỹ năng "
               "nhất định, đây có thể là phương pháp phù hợp."))
    b.append(p("Dạng thứ hai là kết hợp bài giảng với hệ thống mô phỏng thời "
               "gian thực, hay môi trường “virtual plant”. Cách này có thể "
               "cực kỳ hữu ích ngay cả ngoài phạm vi huấn luyện người vận "
               "hành. Ghi nhớ điều này sẽ giúp biện minh về mặt chi phí cho "
               "một bản mô phỏng động có độ trung thực cao. Việc phát triển "
               "và đưa sớm mô phỏng quá trình có độ trung thực cao vào một "
               "dự án có thể giúp khởi động nhà máy nhanh hơn và an toàn "
               "hơn—tất cả đều giúp tiết kiệm tiền về lâu dài."))
    b.append(p("Mô phỏng quy trình tốt nhất nói chung đạt được bằng cách "
               "dùng chính thiết bị hệ thống điều khiển thực tế kết hợp với "
               "một mô hình quá trình động. Điều này tạo ra một hệ thống "
               "thực tế và chức năng hơn hẳn. Nó tránh được sự trùng lặp "
               "công sức, vì hệ thống điều khiển không cần phải được mô "
               "phỏng lại. Nó cũng cung cấp một môi trường thử nghiệm cho "
               "hệ thống điều khiển. Người vận hành được huấn luyện trên "
               "các hệ thống này còn có thể phát hiện ra các lỗi ẩn có thể "
               "biểu hiện do sử dụng hàng ngày, chứ không phải trong môi "
               "trường bàn thử nghiệm. Đây cũng là cách tốt nhất để tạo ra "
               "các điều kiện bất thường hoặc khẩn cấp trong một môi trường "
               "an toàn. Các buổi thực hành nên đưa những tình huống này "
               "vào, bên cạnh các tình huống vận hành bình thường."))
    b.append(p("Khả năng ghi nhớ bị ảnh hưởng trực tiếp bởi lượng luyện tập "
               "trong quá trình học. Vì người lớn là những người giải quyết "
               "vấn đề, học thực hành trên mô phỏng tạo ra mức độ ghi nhớ "
               "cao hơn."))
    b.append(p("Những bản mô phỏng này không chỉ hữu ích cho huấn luyện "
               "trước khi khởi động, mà về sau còn có thể dùng cho huấn "
               "luyện nhắc lại, huấn luyện người vận hành mới, hoặc các kịch "
               "bản “what if”."))

    b.append(h4("31.4.5 Mô phỏng động", "31.4.5 Dynamic Simulation"))
    b.append(p("Điều quan trọng là hiểu các mức độ trung thực khác nhau hiện "
               "có và cách sử dụng của chúng."))
    b.append(p("Một “tie back” đơn giản sẽ nối đầu ra trở lại đầu vào với "
               "một độ trễ thời gian hoặc lọc nhất định, tạo thành dạng mô "
               "phỏng đơn giản nhất. Cách này hữu ích để kiểm tra hệ thống "
               "và cung cấp một mức độ trải nghiệm thực hành hợp lý cho "
               "người vận hành, đặc biệt nếu quá trình có động học rất đơn "
               "giản. Thường thì người vận hành sớm nhận ra giới hạn của "
               "loại mô phỏng này và mất niềm tin vào khả năng phản ứng như "
               "quá trình thực của nó."))
    b.append(p("Các mô hình có độ trung thực cao hơn, bao gồm cả cân bằng "
               "khối lượng và năng lượng lẫn động học phản ứng của quá "
               "trình, có thể cho người vận hành cảm nhận và nhìn nhận chân "
               "thực hơn về hệ thống thực. Chúng có thể dùng để huấn luyện "
               "các điều kiện rối loạn và phản ứng khẩn cấp, giúp người vận "
               "hành tự tin cả vào năng lực của mình lẫn vào chức năng của "
               "hệ thống điều khiển trong những điều kiện đó. Điều này cải "
               "thiện khả năng ghi nhớ và cho phép chuyển giao kiến thức "
               "sang thế giới thực. Một lần nữa, các mô hình này có thể đã "
               "tồn tại trong một gói mô hình hóa—dù là “steady state” hay "
               "động. Khoản đầu tư để làm cho chúng hữu ích cho huấn luyện "
               "có thể là nhỏ so với lợi ích mang lại."))

    b.append(h4("31.5 Đánh giá và cải tiến", "31.5 Evaluation and Improvement"))
    b.append(p("Năng lực chuyển giao kiến thức mới vào nơi làm việc của "
               "người vận hành là bao nhiêu? Đó là câu hỏi cần được trả lời "
               "để đánh giá hiệu quả tổng thể của khóa huấn luyện. Thường "
               "thì thước đo duy nhất cho kỹ năng này là sự quan sát của "
               "giám sát viên. Có thể cần đo lường sự chuyển giao này một "
               "cách khách quan hơn."))
    b.append(p("Có các công ty dịch vụ huấn luyện sẵn sàng cung cấp hướng "
               "dẫn trong những lĩnh vực này. Chỉ dựa vào sổ tay người vận "
               "hành nội bộ và đánh giá của giám sát viên có thể dẫn đến "
               "hiệu suất kém hơn mong muốn trong các tình huống quan "
               "trọng."))
    b.append(p("Huấn luyện là một quá trình. Cải tiến liên tục chỉ có thể "
               "xảy ra nếu phản hồi được dùng để tinh chỉnh và điều chỉnh. "
               "Phản hồi từ người học về mức độ phù hợp, phong cách, trình "
               "độ trình bày và khả năng ghi nhớ là rất quan trọng. Có thể "
               "thu thập phản hồi qua các bảng hỏi ẩn danh sau khóa huấn "
               "luyện hoặc qua thảo luận theo dõi. Dù dùng cách nào, hãy "
               "dùng thông tin đó để cải tiến quá trình."))

    b.append(h4("31.6 Tài liệu tham khảo", "31.6 References"))
    b.append(refs(REFS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("31.4 Training Styles", "31.4 Training Styles"))
    b.append(p("Training styles are often dictated by content, budgets, time "
               "constraints and a host of other factors. Many of these "
               "factors may not have anything to do with the requirements "
               "to do a quality job. Adults generally remember things in "
               "the following ways:"))
    b.append(ul([
        "10% of what they read",
        "20% of what they hear",
        "30% of what they see",
        "50% of what they see and hear",
        "70% of what they say and write",
        "90% of what they say as they do",
    ]))
    b.append(p("These are important keys when determining the mix of "
               "training methods to be used. The following methods describe "
               "various methods and where they might apply."))

    b.append(h4("31.4.1 Operating Manuals", "31.4.1 Operating Manuals"))
    b.append(p("This is more of a distribution of information and self-study "
               "approach, which can be useful for more theoretical content. "
               "The format could be hard copy or electronic. It may still "
               "need to include interaction with the instructor or others "
               "in the group that perform the same function."))
    b.append(p("Electronic or Web technology lends itself to interactive "
               "modules. This does not replace the “human touch” factor and "
               "instructor reinforcement that is an important aspect in "
               "learning."))
    b.append(p("Retention can be a problem if the only interaction and "
               "reinforcement is reading the information."))

    b.append(h4("31.4.2 On-the-Job Training", "31.4.2 On-the-Job Training"))
    b.append(p("OJT works well for simple changes in operations. It can also "
               "be a powerful tool as an adjunct to a more structured "
               "training program. It may require follow up time, and also "
               "may need group interaction."))
    b.append(p("This style can cause problems when trying to reinforce "
               "abnormal conditions training. Under normal operating "
               "conditions, it may be impossible to generate abnormal or "
               "emergency conditions for the operator response."))

    b.append(h4("31.4.3 Classroom Style", "31.4.3 Classroom Style"))
    b.append(p("A classroom environment can be very useful setting the tone "
               "for the training. Remember the tone of the training helps "
               "set expectations and improves retention of participants."))
    b.append(p("Pure lecture-based training can get boring if it is not tied "
               "directly to application-specific activities. Incorporating "
               "hands-on activities, both in the field or on a simulator, "
               "can really reinforce a point and help retention. A simulator "
               "is especially helpful to provide abnormal-condition "
               "training. A good practice is to have a lecture, followed by "
               "hands-on, followed up by discussion for a few related items "
               "at a time."))
    b.append(p("Keep the atmosphere open and friendly. Engage students. "
               "Challenge them. Stimulation breeds learning. Questions are "
               "important. Keep a list of questions raised in front of the "
               "class. Use a white board or flip chart. Review these "
               "questions with other classes if training is performed in "
               "shifts. Follow up on unanswered questions."))
    b.append(p("Have frequent breaks. Make sure refreshments are provided if "
               "training is for an extended period. Keep the area "
               "comfortable. The focus needs to be on the material."))

    b.append(h4("31.4.4 Computer-Based Training",
                "31.4.4 Computer-Based Training"))
    b.append(p("Computer-based training can take two forms. The first form "
               "can be as basic as electronic distribution of training "
               "manuals. It could also include instructional material, "
               "lessons, and question-and-answers sessions. For certain "
               "skill sets, this may be an appropriate method."))
    b.append(p("The second form is coupling instruction with a real-time "
               "simulation system, or “virtual plant” environment. This can "
               "be extremely useful beyond operator training. Keeping this "
               "in mind can help with cost justification of a high fidelity "
               "dynamic simulation. Early development and introduction of a "
               "high fidelity process simulation into a project can enable "
               "faster, safer plant startups—all of which can save money in "
               "the long run."))
    b.append(p("The best all around process simulation is achieved by using "
               "the actual control system equipment coupled to a dynamic "
               "process model. This gives a much more realistic and "
               "functional system. It avoids duplication of effort, since "
               "the control system does not have to be emulated. It also "
               "provides a testing environment for the control system. "
               "Operators training on these systems can also uncover hidden "
               "bugs which might manifest themselves as the result of daily "
               "use, and not the test-bed environment. It is also the best "
               "way to create abnormal or emergency conditions in a safe "
               "environment. Hands-on workshops should include these "
               "scenarios, as well as normal operations."))
    b.append(p("Retention is directly affected by the amount of practice "
               "during learning. Since they are problem-solvers, hands-on "
               "learning with a simulator generates higher levels of "
               "retention."))
    b.append(p("These simulations are not only useful for pre-startup "
               "training, they also can be used for refresher training, new "
               "operator training, or “what if” scenarios in the future."))

    b.append(h4("31.4.5 Dynamic Simulation", "31.4.5 Dynamic Simulation"))
    b.append(p("It is important to understand what levels of fidelity are "
               "available, and their uses."))
    b.append(p("A simple “tie back” loops outputs back to inputs with some "
               "time delay, or filtering, to achieve the simplest form of "
               "simulation. This can be useful for system checkout and "
               "provide some reasonable level of operator hands-on "
               "experience, especially if the process has very simple "
               "dynamics. Often operators soon recognize the limits of this "
               "type of simulation and lose confidence in its ability to "
               "respond as the real process would."))
    b.append(p("Higher fidelity models that include both mass and energy "
               "balances and process reaction dynamics can give the "
               "operators a better look and feel of the real system. It can "
               "be used for upset conditions and emergency response "
               "training that gives operators confidence in both their "
               "abilities and the functions of the control system under "
               "those conditions. This improves operator retention and "
               "allows for transferring their knowledge to the real world. "
               "Again these models may already exist in a modeling "
               "package—either “steady state” or dynamic. The investment to "
               "make them useful for training may be small, compared to the "
               "benefits."))

    b.append(h4("31.5 Evaluation and Improvement",
                "31.5 Evaluation and Improvement"))
    b.append(p("What is the operator’s ability to transfer new knowledge to "
               "the workplace? This is the question that needs to be "
               "answered to evaluate the overall effectiveness of the "
               "training. Often, the only measure of this skill is "
               "supervisor observation. It may be necessary to measure this "
               "transference more objectively."))
    b.append(p("Training service companies are available to provide guidance "
               "in these areas. Relying solely on internal operator manuals "
               "and supervisor evaluations could lead to less than desirable "
               "performance in critical situations."))
    b.append(p("Training is a process. Continued improvement can only occur "
               "if feedback is used to refine and adjust. Feedback from "
               "students on training relevance, style, level of presentation "
               "and retention is important. It can be gathered in the way of "
               "anonymous post-training questionnaires or follow-up "
               "discussion. Whichever the method, use the information to "
               "improve the process."))

    b.append(h4("31.6 References", "31.6 References"))
    b.append(refs(REFS))

    return "".join(b)
