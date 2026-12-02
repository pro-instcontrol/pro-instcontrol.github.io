# -*- coding: utf-8 -*-
"""ABOK Unit 37 — Interpersonal Skills (prose writer A).

Printed pp. 473-475 / PDF pp. 458-460: sections 37.1 Introduction, 37.2
Communication, 37.2.1 Presentations, 37.2.2 Reports, 37.2.3 E-mail Etiquette
and 37.2.4 Conversations. Section 37.3 People opens writer B. The shell
supplies the h2/h3, topic highlights, author bio, source note and copyright.
"""
from abok_common import h4, p, ul, fig
import abokfig37 as F


def body_vi():
    b = []

    b.append(h4("37.1 Giới thiệu", "37.1 Introduction"))
    b.append(p("Chương này đề cập đến chủ đề kỹ năng giao tiếp giữa các cá "
               "nhân cần thiết cho một thành viên, trưởng nhóm hoặc quản lý "
               "dự án tự động hóa. Chương đề cập đến giao tiếp, viết lách, "
               "phỏng vấn, tạo động lực, đàm phán, dẫn dắt các nhóm và chủ "
               "trì các cuộc họp. Thật là một mục tiêu đầy tham vọng khi "
               "muốn đề cập đến nhiều điều như vậy chỉ trong vài trang!"))
    b.append(p("Không, tác giả của chủ đề này không phải là một chuyên gia "
               "nhân sự. Thực ra, tôi là một chuyên gia tự động hóa đã hành "
               "nghề 30 năm và đã có nhiều cơ hội đảm nhiệm vai trò lãnh "
               "đạo. Tôi cũng đã chỉnh chu các vòng điều khiển quá trình, "
               "viết mã ứng dụng cho nhiều cơ sở sản xuất và quản lý nhiều "
               "dự án tự động hóa. Tôi có một niềm đam mê với ngành tự động "
               "hóa và tình yêu với những người làm tự động hóa. Qua nhiều "
               "năm, tôi nhận thấy các chuyên gia tự động hóa cần phải 1) "
               "am hiểu quy trình và thiết bị, 2) có các quy trình kinh "
               "doanh và kỹ năng quản lý dự án phù hợp, và 3) có kỹ năng "
               "giao tiếp giữa các cá nhân. Sự cân bằng giữa các kỹ năng kỹ "
               "thuật, kinh doanh và giao tiếp giữa các cá nhân là cần "
               "thiết cho mọi dự án hay nhóm. Tất cả các dự án của tôi đều "
               "có những chuyên gia chăm chỉ và có năng lực kỹ thuật."))
    b.append(p("Tuy nhiên, các dự án thành công còn có thêm:"))
    b.append(fig(1, F.fig_f3701()))
    b.append(ul([
        "1. một mục tiêu và kế hoạch rõ ràng,",
        "2. sự tôn trọng và quan tâm chân thành giữa các đồng nghiệp, và",
        "3. mức độ cao về sự liêm chính cá nhân và tinh thần trách nhiệm "
        "của tất cả những người tham gia.",
    ]))

    b.append(h4("37.2 Giao tiếp", "37.2 Communication"))
    b.append(p("Các kỹ sư tự động hóa cần trao đổi ý tưởng và thành quả của "
               "mình. Thế nhưng, nhiều chuyên gia kỹ thuật không có chút tự "
               "tin nào vào khả năng mô tả và giới thiệu các dự án cùng "
               "công nghệ tự động hóa tới các lãnh đạo doanh nghiệp. Với sự "
               "chuẩn bị và luyện tập, kỹ năng giao tiếp có thể được phát "
               "triển cũng như bất kỳ kỹ năng kỹ thuật nào."))

    b.append(h4("37.2.1 Bài thuyết trình", "37.2.1 Presentations"))
    b.append(p("Một số lời khuyên chung để nói và trình bày hiệu quả là "
               "gì? (Gruhn 2003)"))
    b.append(ul([
        "1. Hãy đảm bảo thông điệp của bạn ngắn gọn và rõ ràng. Phác thảo ý "
        "tưởng từ trước. Hãy luyện tập.",
        "2. Nói rõ ràng. Kiểm soát nhịp độ. Thay đổi giọng điệu. Hãy thể "
        "hiện sự nhiệt tình. Hãy nhớ, điều quan trọng không chỉ là bạn nói "
        "gì mà là bạn nói như thế nào.",
        "3. Hãy nói với sự tự tin của một chuyên gia, nhưng hãy nhận ra "
        "rằng khán giả có thể có những kinh nghiệm và hiểu biết quý giá để "
        "chia sẻ.",
        "4. Hãy quan sát các tín hiệu phi ngôn ngữ ở người nghe (ánh mắt, "
        "tư thế, biểu cảm khuôn mặt và bàn tay). Nếu bạn đang làm mất sự "
        "chú ý của khán giả, hãy đặt cho họ một câu hỏi.",
    ]))

    b.append(h4("37.2.2 Báo cáo", "37.2.2 Reports"))
    b.append(p("Hãy dành thời gian tóm tắt công việc của bạn trong một báo "
               "cáo. Với áp lực ngày càng tăng của các nhiệm vụ hàng ngày, "
               "việc viết báo cáo thường bị kỹ sư tự động hóa bỏ qua khi "
               "một dự án hay nhiệm vụ đã hoàn thành. Tuy nhiên, đừng coi "
               "dự án của bạn là hoàn tất cho đến khi báo cáo cuối cùng "
               "được hoàn thành. Một số nguyên tắc để có một báo cáo thành "
               "công là gì? (Ulman 1972)"))
    b.append(ul([
        "1. Hãy cân nhắc đối tượng đọc báo cáo. Tránh lạm dụng thuật ngữ "
        "chuyên môn về hệ thống điều khiển quá trình. Hy vọng rằng các lãnh "
        "đạo doanh nghiệp sẽ muốn đọc báo cáo của bạn, và họ sẽ muốn hiểu "
        "nó.",
        "2. Hãy cho người đọc một ý rõ ràng về nội dung bạn sẽ trình bày "
        "ngay từ đầu báo cáo. Một bản tóm tắt một trang và mục đích trên "
        "trang đầu của báo cáo là cách bắt đầu rất tốt.",
        "3. Hãy ghi lại các chi tiết trong phần thân của báo cáo. Giữ cho "
        "nó rõ ràng và súc tích. Đừng làm nó quá dài. Đừng giấu công "
        "việc quan trọng của bạn dưới một núi chi tiết nhỏ nhặt. Hãy sử "
        "dụng tiêu đề một cách thoải mái. Hãy chắc chắn lặp lại những điểm "
        "quan trọng nhất.",
        "4. Hãy dùng động từ chủ động. Hãy tích cực. Hãy cùng ăn mừng "
        "thành công của bạn và của các đồng nghiệp.",
        "5. Hãy dùng dữ liệu trong bảng và biểu đồ. Đó là cách hiệu quả để "
        "củng cố và nhấn mạnh các điểm chính.",
        "6. Hãy chắc chắn ghi ngày tháng vào mọi báo cáo kỹ thuật.",
        "7. Hãy chắc chắn nêu rõ kết luận và khuyến nghị của bạn.",
        "8. Khi hoàn thành báo cáo, hãy tự hỏi liệu bạn đã diễn đạt rõ "
        "ràng một chủ đề súc tích chưa. Hãy nhờ một đồng nghiệp xem lại.",
    ]))

    b.append(h4("37.2.3 Nghi thức e-mail", "37.2.3 E-mail Etiquette"))
    b.append(p("Khi bạn viết một e-mail, hãy cân nhắc người nhận. Sự dễ "
               "dàng của việc gửi một thông điệp điện tử có thể làm giảm đi "
               "phần nào chất lượng của các thông tin liên lạc bằng văn bản "
               "của bạn. Nhưng e-mail “chết não” vừa được gửi đi có thể "
               "nhanh chóng lan khắp toàn công ty chỉ trong vài phút. Hãy "
               "dành thời gian đọc lại và sửa lỗi. Và nếu bạn biết nội dung "
               "mang tính tranh cãi, hãy nhờ một đồng nghiệp đáng tin đọc "
               "qua trước khi gửi đi."))

    b.append(h4("37.2.4 Cuộc trò chuyện", "37.2.4 Conversations"))
    b.append(p("Các chuyên gia tự động hóa cần có ảnh hưởng đến người khác "
               "trong các cuộc trò chuyện hàng ngày. Giao tiếp giữa các "
               "chuyên gia tự động hóa đòi hỏi bạn tạo ra một cuộc đối thoại "
               "cởi mở và trung thực. Điều đó đòi hỏi kỹ năng nói và kỹ năng "
               "lắng nghe. Cuộc trò chuyện cần giữ tập trung vào điều bạn "
               "thực sự mong muốn, nhưng cũng phải an toàn để người khác "
               "nói chuyện với bạn. Hãy cởi mở với phản hồi mang tính phê "
               "phán, và đừng coi đó là chuyện cá nhân. Hãy nói một cách "
               "thuyết phục chứ không gắt gao. Một cộng sự đào tạo đã từng "
               "nói với tôi rằng giao tiếp chỉ là 20% những gì bạn nói và "
               "80% cách bạn nói. Hãy lắng nghe điều được nói ra, hiểu nó, "
               "rồi mới đáp lại. Uy tín và sự tin tưởng phụ thuộc vào việc "
               "lắng nghe tốt hơn là vào việc trở thành một diễn giả "
               "giỏi. (Patterson 2002)"))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("37.1 Introduction", "37.1 Introduction"))
    b.append(p("This chapter covers the topic of interpersonal skills needed "
               "by an automation team member, team leader, or project "
               "manager. It covers communicating, writing, interviewing, "
               "motivating, negotiating, leading teams, and leading meetings. "
               "What an ambitious goal to cover in only a few pages!"))
    b.append(p("No, the author of this topic is not a human resources "
               "professional. Rather, I am a 30-year practicing automation "
               "professional who has had many leadership opportunities. I "
               "also have tuned process control loops, wrote application code "
               "for many production facilities, and managed numerous "
               "automation projects. I have a passion for the automation "
               "discipline and a love for automation professionals. I have "
               "found over the years that automation professionals need to "
               "1) know the process and the equipment, 2) have appropriate "
               "business processes and project management skills, and 3) have "
               "interpersonal skills. A balance of these technical, business, "
               "and interpersonal skills are needed on every project or team. "
               "All my projects had hardworking and technically competent "
               "professionals."))
    b.append(p("The successful projects, however, also had:"))
    b.append(fig(1, F.fig_f3701()))
    b.append(ul([
        "1. a strong purpose and plan,",
        "2. genuine respect and caring among co-workers, and",
        "3. high levels of personal integrity and accountability from all "
        "participants.",
    ]))

    b.append(h4("37.2 Communication", "37.2 Communication"))
    b.append(p("Automation engineers need to communicate their ideas and "
               "accomplishments. Yet many technical professionals do not have "
               "any confidence in their ability to describe and sell "
               "automation projects and technology to their business leaders. "
               "With preparation and practice, communication skills can be "
               "developed just like any technical skill."))

    b.append(h4("37.2.1 Presentations", "37.2.1 Presentations"))
    b.append(p("What are some general tips for speaking and presenting "
               "effectively? (Gruhn 2003)"))
    b.append(ul([
        "1. Make sure you have a crisp message. Outline your thoughts ahead "
        "of time. Practice.",
        "2. Speak clearly. Manage your pace. Vary your tone. Be enthusiastic. "
        "Remember, it is not just what you say but how you say it.",
        "3. Speak with the confidence of an expert, but recognize that the "
        "audience may have valuable experiences and insights to share.",
        "4. Look for non-verbals in your listeners (eye contact, posture, "
        "facial expression, and hands). If you are losing your audience, ask "
        "them a question.",
    ]))

    b.append(h4("37.2.2 Reports", "37.2.2 Reports"))
    b.append(p("Take the time to summarize your work in a report. With the "
               "pressure of day-to-day assignments increasing all the time, "
               "writing a report is lost in the shuffle by the automation "
               "engineer when a project or assignment is completed. However, "
               "don’t consider your project complete until the final report "
               "is finished. What are some rules for successful reports? "
               "(Ulman 1972)"))
    b.append(ul([
        "1. Consider your audience. Avoid the overuse of process control "
        "system jargon. Hopefully, business leaders will want to read your "
        "report, and they will want to understand it.",
        "2. Give the reader a clear idea of what it is you are going to talk "
        "about at the beginning of the report. A one-page summary and the "
        "purpose on the first page of the report is a great way to start.",
        "3. Document the details in the body of the report. Keep it clear "
        "and crisp. Don’t make it too long. Don’t hide your important work "
        "under a mountain of minor details. Make liberal use of headings. "
        "Make sure to repeat the most important points.",
        "4. Use active verbs. Be positive. Celebrate your and your co-workers’ "
        "success.",
        "5. Use data in charts and graphs. It is an effective way to "
        "reinforce and emphasize key points.",
        "6. Be sure to include the date on every technical report.",
        "7. Be sure to state your conclusions and recommendations.",
        "8. When you are finished with the report, ask yourself if you "
        "clearly articulated a crisp theme. Ask a peer to review.",
    ]))

    b.append(h4("37.2.3 E-mail Etiquette", "37.2.3 E-mail Etiquette"))
    b.append(p("When you write an e-mail, consider the audience. The ease of "
               "sending an electronic message can cause some loss of the "
               "quality of your written communications. But the “brain dead” "
               "e-mail that was just sent can quickly ripple throughout the "
               "whole corporation in a matter of minutes. Take the time to "
               "proof it. And if you know the content is controversial, get a "
               "trusted peer to read it before you send it out."))

    b.append(h4("37.2.4 Conversations", "37.2.4 Conversations"))
    b.append(p("Automation professionals need to influence others in their "
               "daily conversations. Communicating between automation "
               "professionals requires you to create a dialogue that is open "
               "and honest. It requires speaking and listening skills. The "
               "conversation needs to stay focused on what you really want, "
               "but it has to be safe for others to talk to you. Be open to "
               "critical feedback, and don’t take it personally. Speak "
               "persuasively and not abrasively. A training associate once "
               "told me communicating is just 20% what you say and 80% how "
               "you say it. Listen to what is said, understand it, and then "
               "respond. Credibility and trust is more a function of good "
               "listening than being a good speaker. (Patterson 2002)"))

    return "".join(b)
