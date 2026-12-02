# -*- coding: utf-8 -*-
"""ABOK Unit 37 - prose module C.

Sections 37.4 (Leadership) through 37.6 (References), in Vietnamese and
English. The integration shell owns the h2/h3, the earlier sections, the
author bio, source note and copyright. Each language body has exactly eight
h4 headings and one fifteen-item reference list.
"""
from abok_common import h4, p, ul, refs


REFS_EN = [
    "1. Benedict, Robert. \"Real World Negotiating.\" (Seminar) Benedict "
    "Negotiating Seminars, Inc. Valrico, Florida. Web site: "
    "www.backdoorselling.com",
    "2. Block, Peter. Flawless Consulting: A Guide to Getting Your Expertise "
    "Used. Jossey-Bass Pfeiffer, 2000.",
    "3. Block, Peter. Stewardship: Choosing Service Over Self-Interest. "
    "Berrett-Koehler Publishers, 1996.",
    "4. Boehm, Barry W. Software Engineering Economics. Prentice Hall, 1981.",
    "5. Byham, William C. Targeted Selection®: A Behavioral Approach to "
    "Improved Hiring Decisions. (Monograph) Development Dimensions "
    "International, 1979 (revised 2004). Website: www.ddiworld.com",
    "6. Connors, Roger, Tom Smith, and Craig Hickman. The Oz Principle: "
    "Getting Results Through Individual and Organizational Accountability. "
    "Prentice Hall, 1994.",
    "7. Davis, Brian, et al. Successful Managers Handbook: Development "
    "Suggestions for Today's Managers. Personnel Decisions International, "
    "1992.",
    "8. Gruhn, Paul. Sell More Through Effective Technical Presentations—A "
    "pocket guide. ISA, 2003.",
    "9. Levi, Daniel. Group Dynamics for Teams. Sage Publications, 2001.",
    "10. Patterson, Kerry, et al. Crucial Conversations: Tools for Talking "
    "When Stakes are High. McGraw-Hill, 2002.",
    "11. Scholtes, Peter E., Brian L. Joiner, and Barbara J. Streibel. The "
    "Team Handbook. Third Edition. Oriel, 2003.",
    "12. Smith, Graham. Managing Software Contractors. Brillig Systems, "
    "2005. Website: www.brilligsys.com",
    "13. Streibel, Barbara J. The Manager's Guide to Effective Meetings. "
    "McGraw-Hill, 2003.",
    "14. Ulman, Joseph N. and Jay R. Gould. Technical Reporting. Third "
    "Edition. Holt, Rinehart, and Winston, 1972.",
    "15. Wilson Learning Corporation. Social Styles as a Global Phenomenon. "
    "(White Paper) Wilson Learning Corporation, 1999. Web site: "
    "www.wilsonlearning.com (retrieved 06/21/2005)",
]

REFS_VI = [
    "1. Benedict, Robert. \"Real World Negotiating.\" (Hội thảo) Benedict "
    "Negotiating Seminars, Inc. Valrico, Florida. Trang web: "
    "www.backdoorselling.com",
    "2. Block, Peter. Flawless Consulting: A Guide to Getting Your Expertise "
    "Used. Jossey-Bass Pfeiffer, 2000.",
    "3. Block, Peter. Stewardship: Choosing Service Over Self-Interest. "
    "Berrett-Koehler Publishers, 1996.",
    "4. Boehm, Barry W. Software Engineering Economics. Prentice Hall, 1981.",
    "5. Byham, William C. Targeted Selection®: A Behavioral Approach to "
    "Improved Hiring Decisions. (Chuyên khảo) Development Dimensions "
    "International, 1979 (sửa đổi năm 2004). Trang web: www.ddiworld.com",
    "6. Connors, Roger, Tom Smith, and Craig Hickman. The Oz Principle: "
    "Getting Results Through Individual and Organizational Accountability. "
    "Prentice Hall, 1994.",
    "7. Davis, Brian, et al. Successful Managers Handbook: Development "
    "Suggestions for Today's Managers. Personnel Decisions International, "
    "1992.",
    "8. Gruhn, Paul. Sell More Through Effective Technical Presentations—A "
    "pocket guide. ISA, 2003.",
    "9. Levi, Daniel. Group Dynamics for Teams. Sage Publications, 2001.",
    "10. Patterson, Kerry, et al. Crucial Conversations: Tools for Talking "
    "When Stakes are High. McGraw-Hill, 2002.",
    "11. Scholtes, Peter E., Brian L. Joiner, and Barbara J. Streibel. The "
    "Team Handbook. Third Edition. Oriel, 2003.",
    "12. Smith, Graham. Managing Software Contractors. Brillig Systems, "
    "2005. Trang web: www.brilligsys.com",
    "13. Streibel, Barbara J. The Manager's Guide to Effective Meetings. "
    "McGraw-Hill, 2003.",
    "14. Ulman, Joseph N. and Jay R. Gould. Technical Reporting. Third "
    "Edition. Holt, Rinehart, and Winston, 1972.",
    "15. Wilson Learning Corporation. Social Styles as a Global Phenomenon. "
    "(Báo cáo trắng) Wilson Learning Corporation, 1999. Trang web: "
    "www.wilsonlearning.com (truy cập 06/21/2005)",
]


def body_vi():
    b = []

    b.append(h4("37.4 Lãnh đạo", "37.4 Leadership"))
    b.append(p("Các chuyên gia tự động hóa thường được yêu cầu đảm nhận vai "
               "trò lãnh đạo trong các dự án, các công việc hàng ngày và các "
               "cuộc họp. Người lãnh đạo của một nhóm thành công phải có: "
               "1) kỹ năng giao tiếp tốt, 2) kỹ năng làm việc với con người "
               "tốt, và 3) kỹ năng ra quyết định tốt. (Scholtes 2003) Các "
               "nhà lãnh đạo cần phục vụ những thành viên khác trong nhóm. "
               "(Block 1996) Họ cần nhận ra giá trị của việc tạo ảnh hưởng "
               "đến các cá nhân như một cơ hội để mỗi thành viên trong nhóm "
               "phát triển những tài năng độc đáo của mình. Người lãnh đạo "
               "tạo động lực và xây dựng sự đồng thuận để đạt được mục tiêu "
               "chung. Người đó cần truyền cảm hứng cho các thành viên trong "
               "nhóm và làm việc với nhiều bên liên quan của nhóm."))

    b.append(h4("37.4.1 Tạo động lực", "37.4.1 Motivation"))
    b.append(p("Mỗi cá nhân phải có khả năng tự tìm thấy động lực để thực "
               "hiện công việc. Với tư cách là người lãnh đạo tự động hóa "
               "hoặc quản lý dự án, bạn có thể tạo ra một môi trường trong "
               "đó động lực cá nhân phát triển mạnh mẽ. Nguyên nhân hàng "
               "đầu gây mất động lực là thiếu quyền kiểm soát đối với công "
               "việc của chính mình. (Connors 1994) Người lãnh đạo tự động "
               "hóa cần tạo ra một môi trường trách nhiệm giải trình và "
               "giúp các thành viên trong nhóm hiểu rằng họ chịu trách "
               "nhiệm về công việc của mình. Người lãnh đạo cần đảm bảo sự "
               "cân bằng giữa công việc và cuộc sống và làm gương. Người "
               "lãnh đạo nhóm tự động hóa cần xem việc huấn luyện các "
               "thành viên trong nhóm là ưu tiên hàng đầu. Người lãnh đạo "
               "nhóm nên huấn luyện như thế nào? (Davis 1992)"))
    b.append(ul([
        "Xây dựng mối quan hệ đối tác giữa người lãnh đạo và chuyên gia tự "
        "động hóa. Tin tưởng lẫn nhau. Bước đầu tiên này thường là khó "
        "nhất. Hãy yêu cầu phản hồi lẫn nhau. Cùng nhau xác định một số "
        "mục tiêu và ưu tiên quan trọng.",
        "Thúc đẩy sự kiên trì và tự kỷ luật. Người lãnh đạo tập trung vào "
        "kết quả chứ không chỉ vào hoạt động. Người lãnh đạo yêu cầu "
        "thành viên trong nhóm chịu trách nhiệm về các cam kết đã thỏa "
        "thuận và mong đợi kết quả. Người đó ăn mừng những thành công và "
        "khuyến khích một cách tích cực nhu cầu cải thiện.",
        "Người lãnh đạo dỡ bỏ các rào cản, loại bỏ các quyền cho phép và "
        "phê duyệt không cần thiết. Người đó cung cấp sự hỗ trợ cần thiết.",
        "Người lãnh đạo khuyến khích học tập suốt đời. Kỹ năng mới cho "
        "phép các kỹ sư làm việc ở mức cao nhất.",
    ]))
    b.append(p("Một người lãnh đạo tốt cũng nhận ra khi nào việc huấn luyện "
               "là không phù hợp—ví dụ, khi nhân viên đang ở mức năng lực "
               "tối đa và bất kỳ phản hồi nào thêm sẽ khiến người đó quá "
               "tải; khi bối cảnh mang tính công khai, chẳng hạn như trong "
               "một cuộc họp nhóm; khi người lãnh đạo chưa chuẩn bị, bị "
               "giới hạn về thời gian, hoặc đang bận tâm với các vấn đề "
               "khác; và khi phản hồi quá chung chung hoặc quá cũ để có "
               "giá trị. Phản hồi cần kịp thời và mang tính xây dựng."))

    b.append(h4("37.4.2 Lãnh đạo các cuộc họp", "37.4.2 Leading Meetings"))
    b.append(p("Nhiều chuyên gia tự động hóa không thích các cuộc họp. Họ "
               "xem đó là một trở ngại hay khoảng thời gian bị lấy đi khỏi "
               "việc hoàn thành công việc kỹ thuật \"thực sự\". Nhưng nhu "
               "cầu trình bày ý tưởng của bạn thường được đáp ứng tốt nhất "
               "trong một cuộc họp. Sự đồng thuận cần thiết của nhóm thường "
               "có thể được tạo ra nhờ các thảo luận và quyết định trong "
               "một cuộc họp nhóm tốt. Bằng cách tuân theo một vài quy tắc "
               "đơn giản về chuẩn bị trước và quản lý cuộc họp, có thể đạt "
               "được kết quả mong muốn từ một cuộc họp."))
    b.append(p("Hãy dành thời gian để lập kế hoạch cho cuộc họp. Xác định "
               "mục đích của cuộc họp. Đảm bảo có giá trị kinh doanh khi "
               "tập hợp những người tham dự lại với nhau. Xây dựng chương "
               "trình nghị sự, bao gồm danh sách các chủ đề cần thảo luận "
               "và kết quả mong đợi. Xác định thời lượng. Đừng lên lịch "
               "cuộc họp dài hơn mức cần thiết. Chuẩn bị bài thuyết trình "
               "và tài liệu phát tay. Thực hiện các sắp xếp hậu cần cần "
               "thiết cho âm thanh, hình ảnh và/hoặc hội nghị từ xa. Bạn "
               "sẽ lãnh đạo cuộc họp như thế nào? (Strobel 2003)"))
    b.append(ul([
        "Bắt đầu cuộc họp đúng giờ. Thiết lập các quy tắc của cuộc họp.",
        "Phân công một người điều phối để quản lý thời gian, giữ nhóm đúng "
        "chương trình nghị sự và thúc đẩy cuộc họp đạt được kết quả mong "
        "muốn.",
        "Quản lý giọng điệu và nhịp độ. Đảm bảo mọi người cùng tham gia. "
        "Đừng để chỉ một vài người chi phối cuộc thảo luận. Quản lý nhu "
        "cầu đi vào các vấn đề phụ của người tham dự. Hãy vui vẻ.",
        "Thúc đẩy nhóm đạt được kết quả mong đợi. Hãy ra quyết định. Kết "
        "thúc đúng giờ.",
        "Ghi biên bản và phát hành.",
    ]))
    b.append(p("Cách tốt nhất để cải thiện các cuộc họp là đảm bảo rằng mỗi "
               "người tham dự đều đến với một cảm thức về mục đích của cuộc "
               "họp. Điều này được thực hiện bằng cách phát hành chương "
               "trình nghị sự trước cuộc họp để người tham dự có đủ thời "
               "gian chuẩn bị. Một cách khác để cải thiện các cuộc họp là "
               "xin ý kiến phản hồi từ những người tham dự. Hãy dành năm "
               "phút ở cuối cuộc họp và cho mỗi người tham dự cơ hội nhận "
               "xét về những gì diễn ra tốt và những gì cần được cải thiện. "
               "Cuối cùng, nếu cuộc họp đáng để tổ chức, hãy đảm bảo nó tạo "
               "ra hành động. Công bố biên bản và các mục cần hành động. "
               "Theo dõi và đảm bảo hoàn thành các mục cần hành động."))

    b.append(h4("37.4.3 Lãnh đạo các nhóm", "37.4.3 Leading Teams"))
    b.append(p("Thúc đẩy tinh thần làm việc nhóm đòi hỏi sự tập trung của "
               "người lãnh đạo nhóm tự động hóa. Trong môi trường tự động "
               "hóa phức tạp ngày nay, việc thực hiện các dự án và giải "
               "quyết vấn đề sẽ là không thể nếu không có các nhóm. Không "
               "một chuyên gia tự động hóa cá nhân nào có thể biết hết mọi "
               "điều về thiết bị đo, ứng dụng hệ thống và tự động hóa. Các "
               "nhóm trải qua những giai đoạn động lực bình thường có thể "
               "được phân loại là hình thành, xung đột, chuẩn hóa, rồi đến "
               "hoạt động hiệu quả. (Lough 2001)"))
    b.append(p("<i>The Team Forms.</i> Khi một nhóm được hình thành, nhóm "
               "có thể tạo ra nhiều sự hào hứng và năng lượng tích cực. "
               "Nhưng một số thành viên cũng có thể lo ngại và không chắc "
               "chắn về hoạt động mới. Nhóm xây dựng các mối quan hệ của "
               "mình. Người lãnh đạo phải trình bày rõ ràng và ngắn gọn "
               "mục đích cùng các ưu tiên của nhóm."))
    b.append(p("<i>The Team Storms.</i> Trước khi một nhóm có thể đạt đến "
               "mức hoạt động cao nhất, nhóm phải học cách làm việc cùng "
               "nhau. Điều này đòi hỏi thử nghiệm các vai trò, quyền hạn và "
               "ranh giới. Các thành viên trong nhóm học cách giải quyết "
               "những khác biệt về quan điểm. Người lãnh đạo nhóm khuyến "
               "khích sự tham gia bình đẳng, và nhóm lớn lên từ sự căng "
               "thẳng khi các ý tưởng được thảo luận."))
    b.append(p("<i>The Team Norms.</i> Một nhóm đã học cách giải quyết "
               "những khác biệt về quan điểm và giải quyết các vấn đề chung. "
               "Họ chấp nhận các chuẩn mực của nhóm và vai trò của nhau. Họ "
               "có thể góp ý phản hồi cho nhau. Mỗi thành viên trong nhóm "
               "cảm thấy được trao quyền, làm việc chăm chỉ và có thể giải "
               "quyết vấn đề. Dự án giờ đây đang tiến triển. Người lãnh đạo "
               "nhóm có thể chia sẻ những trách nhiệm quan trọng."))
    b.append(p("<i>The Team Performs.</i> Các thành viên cá nhân giờ đây "
               "hợp tác và hoạt động như một nhóm gắn kết. Nhóm mang lại "
               "kết quả ở mức cao hơn tổng đóng góp của từng cá nhân. Mỗi "
               "thành viên hỗ trợ và bổ sung cho những người khác để đạt "
               "được mức hoạt động cao nhất. Các cá nhân không chỉ tự hào "
               "về công việc của mình mà còn cảm thấy thỏa mãn với đóng "
               "góp chung của toàn nhóm. Người lãnh đạo ăn mừng thành công "
               "của nhóm."))

    b.append(h4("37.4.4 Làm việc với các bên liên quan",
                "37.4.4 Working with Stakeholders"))
    b.append(p("Các chuyên gia tự động hóa có thể có nhiều bên liên quan. "
               "Những bên liên quan này có thể bao gồm ban lãnh đạo của bộ "
               "phận vận hành, kỹ thuật quy trình, kỹ thuật nhà máy, các "
               "xưởng, công nghệ thông tin, dịch vụ kỹ thuật, kiểm soát "
               "chất lượng và nhiều lãnh đạo doanh nghiệp sản xuất khác. Để "
               "làm việc hiệu quả với các bên liên quan về một vấn đề hoặc "
               "dự án khó khăn đòi hỏi: 1) hiểu các vấn đề của họ, 2) cung "
               "cấp các giải pháp tốt và khả thi, và 3) dự báo nhu cầu "
               "tương lai. (Block 2000)"))
    b.append(p("<i>Understand their problems.</i> Hãy dành thời gian gặp "
               "trực tiếp từng bên liên quan. Tìm hiểu kỳ vọng của từng "
               "bên và nêu rõ mong muốn của bạn về một mối quan hệ cân "
               "bằng. Sẵn sàng nói \"không\" với những yêu cầu không hợp "
               "lý từ phía bên liên quan. Xây dựng thỏa thuận mức dịch vụ "
               "với các thời hạn cụ thể và được các bên liên quan ký duyệt. "
               "Hãy nhớ rằng mục đích của tất cả sự lập kế hoạch này là "
               "tạo ra hành động."))
    b.append(p("<i>Deliver solutions.</i> Triển khai khó hơn lập kế hoạch. "
               "Hãy đảm bảo bạn dính tay vào các chi tiết của vấn đề. Xin "
               "ý kiến phản hồi liên tục từ các bên liên quan trong suốt "
               "quá trình. Hãy hiểu rằng sự chỉ trích và kháng cự từ phía "
               "bên liên quan không nhắm vào cá nhân bạn. Kiên trì giải "
               "quyết mọi vấn đề. Đào tạo người vận hành và dạy họ cách "
               "giải quyết vấn đề. Khi kết thúc một dự án, hãy dành thời "
               "gian ăn mừng thành công của bạn. Và với những ít việc đã "
               "không diễn ra tốt đẹp, hãy rút kinh nghiệm rồi tha thứ."))
    b.append(p("<i>Anticipate future needs.</i> Thảo luận với các bên liên "
               "quan về điểm mạnh và điểm yếu của bạn. Đừng giả định rằng "
               "sự hiểu biết của các bên liên quan cũng giống như của bạn. "
               "Hãy cam kết với sự cải tiến không ngừng. Phát triển kỹ "
               "năng mới và xem việc học như một cuộc phiêu lưu. Hãy gắn "
               "kết với các bên liên quan trong việc lập kế hoạch dài hạn."))
    b.append(p("Chuyên gia tự động hóa phải nỗ lực tạo ảnh hưởng đến các "
               "bên liên quan—thường mà không có bất kỳ quyền lực trực tiếp "
               "nào để thực hiện thay đổi hay triển khai chương trình. Mục "
               "tiêu là xây dựng mối quan hệ hợp tác với các bên liên quan, "
               "giải quyết vấn đề của họ để những vấn đề đó không tái diễn, "
               "và đảm bảo sự chú ý được dành cho cả vấn đề kỹ thuật lẫn "
               "các mối quan hệ giữa các cá nhân. Sự tin tưởng và tôn trọng "
               "từ các bên liên quan đạt được bằng cách hoàn thành từng "
               "yêu cầu một cách chất lượng, đúng tiến độ và trong phạm vi "
               "chi phí."))

    b.append(h4("37.4.5 Xây dựng sự đồng thuận", "37.4.5 Building Consensus"))
    b.append(p("Một tổ chức tự động hóa cần có sự tập trung và thống nhất "
               "để đạt được kết quả. Mục đích chung là cách tốt nhất để "
               "xây dựng sự đồng thuận giữa các thành viên trong nhóm tự "
               "động hóa. Nếu không có mục đích chung, nỗ lực của nhóm sẽ "
               "rời rạc, và cần những nỗ lực phi thường cùng sự may mắn thì "
               "mới đạt được kết quả. Bốn bước là: 1) hiểu rõ các điều kiện "
               "hiện tại, 2) xác định trạng thái tương lai, 3) xác định "
               "những thay đổi cần thiết, và 4) lập kế hoạch và triển khai."))
    b.append(p("<i>Understand the current given.</i> Hiểu rõ mục đích hoạt "
               "động của bạn và các xu hướng trong công nghệ tự động hóa. "
               "Đánh giá so sánh với các nhóm tự động hóa khác. Xác định "
               "điểm mạnh và điểm yếu của nhóm bạn. Bước này xác định rõ "
               "trạng thái hiện tại của bạn."))
    b.append(p("<i>Define the future state.</i> Nhóm tự động hóa xây dựng "
               "mục đích của mình. Nhóm tự động hóa này muốn đạt được điều "
               "gì, và chúng ta sẽ đạt được điều đó như thế nào? Xác định "
               "các khoản đầu tư mới cần thiết. Bước này phát triển một "
               "cái nhìn ở mức cao về tương lai mà tự động hóa sẽ mang lại "
               "để hỗ trợ các hoạt động sản xuất hoặc triển khai một dự án."))
    b.append(p("<i>Define changes needed.</i> Chúng ta sẽ điều chỉnh cơ "
               "cấu tổ chức, lãnh đạo, con người, quản lý, quy trình làm "
               "việc và văn hóa như thế nào để đạt được điều đó? Xác định "
               "giá trị kinh doanh mà điều này sẽ mang lại cho khách hàng "
               "của chúng ta. Bước này xác định các năng lực mới cần thiết "
               "để chuyển sang trạng thái tương lai mới này."))
    b.append(p("<i>Plan and implement.</i> Bước cuối cùng là xây dựng và "
               "thực hiện một kế hoạch hoạt động. Xác định phạm vi, tiến độ "
               "và chi phí cụ thể cần đạt được. Xây dựng kế hoạch hành động "
               "và theo dõi tiến triển."))
    b.append(p("Các nhà lãnh đạo tự động hóa phải có mục đích rõ ràng và "
               "trình bày rõ mục đích đó. Họ phải xây dựng sự đồng thuận "
               "trong tổ chức của mình và truyền cảm hứng cho các thành "
               "viên trong nhóm cùng các bên liên quan bằng sự nhiệt tình "
               "của mình. Xây dựng sự đồng thuận phụ thuộc vào sự ủng hộ "
               "của các bên liên quan. Quan trọng không kém là giành được "
               "sự tham gia tích cực và sự ủng hộ từ mỗi thành viên trong "
               "nhóm. Hãy giải thích lý do. Hãy hỏi từng thành viên trong "
               "nhóm hoặc bên liên quan về quan điểm của họ đối với tương "
               "lai và về cách tự động hóa phù hợp với sự thành công của "
               "hoạt động. Và, cuối cùng, hãy sẵn sàng truyền đạt thông "
               "điệp súc tích này nhiều lần. Một người quản lý sản xuất "
               "khôn ngoan từng nói với tôi rằng, nếu bạn muốn đạt được "
               "sự thay đổi và khiến mọi người cùng đồng thuận, bạn cần "
               "sẵn sàng thực hiện bài nói cổ vũ của mình 37 different "
               "times."))

    b.append(h4("37.5 Kết luận", "37.5 Conclusion"))
    b.append(p("Con người là yếu tố quan trọng nhất để một nhóm tự động hóa "
               "đạt được mục tiêu của mình. Hãy phát triển các kỹ năng giao "
               "tiếp giữa các cá nhân của bạn cũng như cách bạn phát triển "
               "các kỹ năng kỹ thuật. Hãy khuyến khích và hỗ trợ các thành "
               "viên khác trong nhóm phát triển và tối đa hóa kỹ năng giao "
               "tiếp, kỹ năng làm việc với con người và kỹ năng lãnh đạo "
               "của họ."))
    b.append(p("Nếu chủ đề này khơi gợi hứng thú của bạn, tôi hy vọng bạn "
               "sẽ đọc một trong nhiều cuốn sách xuất sắc về kỹ năng giao "
               "tiếp giữa các cá nhân được trích dẫn bên dưới và trong "
               "chương này."))

    b.append(h4("37.6 Tài liệu tham khảo", "37.6 References"))
    b.append(refs(REFS_VI))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("37.4 Leadership", "37.4 Leadership"))
    b.append(p("Automation professionals are often asked to take a "
               "leadership role in projects, daily assignments, and "
               "meetings. The leader of a successful team must have: 1) "
               "good communication skills, 2) good people skills, and 3) "
               "good decision-making skills. (Scholtes 2003) Leaders need "
               "to serve the other team members. (Block 1996) They need to "
               "see the value of influencing individuals as an opportunity "
               "for each team member to develop his or her unique gifts. "
               "The leader motivates and builds consensus to achieve the "
               "common objective. She or he needs to inspire the team "
               "members and work with the team's many stakeholders."))

    b.append(h4("37.4.1 Motivation", "37.4.1 Motivation"))
    b.append(p("Individuals must be able to find their own motivation to "
               "perform. As an automation leader or project manager, you "
               "can provide an environment in which personal motivation "
               "will flourish. The top cause of loss of motivation is lack "
               "of control over one's job. (Connors 1994) An automation "
               "leader needs to create an environment of accountability and "
               "help team members understand they have responsibility over "
               "their work. The leader needs to ensure work/life balance "
               "and lead by example. The automation team leader needs to "
               "make coaching team members a priority. How does a team "
               "leader coach? (Davis 1992)"))
    b.append(ul([
        "Develop a partnership between leader and automation professional. "
        "Trust each other. This first step is often the hardest. Ask each "
        "other for feedback. Mutually develop a few critical objectives and "
        "priorities.",
        "Promote persistence and self-discipline. The leader focuses on "
        "results and not just activity. The leader holds the team member "
        "accountable to agreed commitments and expects results. He or she "
        "celebrates the successes and encourages in a positive way the need "
        "to improve.",
        "The leader removes barriers, eliminating unnecessary permissions "
        "and approvals. She or he gives the support needed.",
        "The leader encourages lifetime learning. New skills allow engineers "
        "to perform at the highest level.",
    ]))
    b.append(p("A good leader also recognizes when it is not appropriate to "
               "coach—for example, when the employee is at capacity and any "
               "more feedback will overwhelm; the setting is public, such "
               "as a group meeting; the leader is not prepared, pressed for "
               "time, or preoccupied with other problems; and when the "
               "feedback is too general or dated to be of value. Feedback "
               "needs to be timely and constructive."))

    b.append(h4("37.4.2 Leading Meetings", "37.4.2 Leading Meetings"))
    b.append(p("Many automation professionals dislike meetings. They see "
               "them as an obstacle or time away from getting the \"real\" "
               "engineering work done. But the need to sell your ideas often "
               "are best done in a meeting. The needed group consensus can "
               "often be generated by the group discussions and decisions "
               "in a good team meeting. By following a few simple rules of "
               "pre-work and meeting management, it is possible to achieve "
               "the desired outcome from a meeting."))
    b.append(p("Take the time to plan the meeting. Define the meeting's "
               "purpose. Make sure there is business value in having the "
               "participants come together. Develop an agenda and include a "
               "list of topics to discuss, and expected results. Define the "
               "length. Don't schedule the meeting for longer than is "
               "needed. Prepare presentation and handouts. Make the "
               "necessary logistical arrangements for audio, video, and/or "
               "teleconferencing. How do you lead the meeting? (Strobel "
               "2003)"))
    b.append(ul([
        "Start the meeting on time. Establish the meeting rules.",
        "Assign a facilitator to manage time, keep the group on agenda, and "
        "drive the meeting to the desired outcomes.",
        "Manage the tone and tempo. Make sure all participate. Don't allow "
        "just a few to dominate the discussion. Manage the participants' "
        "need to digress into side issues. Have fun.",
        "Drive the team to the expected results. Make a decision. Finish on "
        "time.",
        "Take minutes and publish.",
    ]))
    b.append(p("The best way to improve meetings is to make sure that every "
               "participant attends with a sense of the meeting's purpose. "
               "This is accomplished by publishing an agenda before the "
               "meeting to give participants ample time to prepare. Another "
               "way to improve meetings is to ask the meeting participants "
               "for feedback. Take five minutes at the end of the meeting "
               "and give each participant a chance to comment on what went "
               "well and what needs to be improved. Finally, if the meeting "
               "was worth having, make sure it generates action. Publish the "
               "minutes and action items. Follow-up and ensure action item "
               "completion."))

    b.append(h4("37.4.3 Leading Teams", "37.4.3 Leading Teams"))
    b.append(p("Fostering teamwork requires focus by the automation team "
               "leader. In today's complex automation environment, "
               "delivering projects, and resolving problems would be "
               "impossible without teams. No individual automation "
               "professional can know all there is to know about "
               "instrumentation, system applications, and automation. Teams "
               "go through normal dynamics that can be categorized as "
               "forming, storming, norming, and then performing. (Lough "
               "2001)"))
    b.append(p("<i>The Team Forms.</i> When a team forms, it can generate a "
               "lot of excitement and positive energy. But some team members "
               "can also be concerned and uncertain about the new activity. "
               "The team builds its relationships. The leader must clearly "
               "and concisely articulate the team's purpose and priorities."))
    b.append(p("<i>The Team Storms.</i> Before a team can get to the highest "
               "level of performance, it must learn to work together. This "
               "requires testing roles, authority, and boundaries. Team "
               "members learn to work through differences of opinions. The "
               "team leader encourages equal participation, and the team "
               "grows from the tension as ideas are discussed."))
    b.append(p("<i>The Team Norms.</i> A team has learned to work through "
               "differences of opinions and to solve common problems. They "
               "accept the team's norms and each other's roles. They are "
               "able to give each other feedback. Each team member feels "
               "empowered, works hard, and is able to solve problems. The "
               "project is now making progress. The team leader is able to "
               "share significant responsibilities."))
    b.append(p("<i>The Team Performs.</i> The individual team members now "
               "cooperate and perform as a cohesive team. The team delivers "
               "at a higher level than the sum of each individual's efforts. "
               "Each team member supports and complements the other team "
               "members to achieve the highest level of performance. "
               "Individuals not only take pride in their work, they also "
               "take satisfaction in the overall contribution of the whole "
               "team. The leader celebrates the success of the team."))

    b.append(h4("37.4.4 Working with Stakeholders",
                "37.4.4 Working with Stakeholders"))
    b.append(p("Automation professionals may have many stakeholders. These "
               "stakeholders might include the leadership of operations, "
               "process engineering, plant engineering, shops, information "
               "technology, technical services, quality control, and "
               "numerous manufacturing business leaders. To work effectively "
               "with stakeholders on a difficult issue or project requires: "
               "1) understanding their problems, 2) delivering good workable "
               "solutions, and 3) anticipating future needs. (Block 2000)"))
    b.append(p("<i>Understand their problems.</i> Take the time to meet "
               "directly with each stakeholder. Find out each stakeholder's "
               "expectations, and state clearly your desire for a balanced "
               "relationship. Be willing to say \"no\" to unreasonable "
               "stakeholder requests. Develop a service-level agreement with "
               "specific deadlines and get the stakeholders to sign off. "
               "Remember the purpose of all this planning is to generate "
               "action."))
    b.append(p("<i>Deliver solutions.</i> Implementation is more difficult "
               "than planning. Make sure you get your hands dirty in the "
               "details of the problem. Solicit feedback throughout from "
               "stakeholders. Understand that stakeholder criticism and "
               "resistance is not directed at you personally. Persevere in "
               "solving any issues. Train operators and teach them to solve "
               "problems. At the end of a project, take the time to "
               "celebrate your success. And for those few things that did "
               "not go well, learn from it and forgive."))
    b.append(p("<i>Anticipate future needs.</i> Discuss with stakeholders "
               "your strengths and weaknesses. Don't assume that the "
               "stakeholders' understanding is the same as yours. Be "
               "committed to never ending improvement. Grow new skills and "
               "see learning as an adventure. Engage with the stakeholders "
               "in long-range planning."))
    b.append(p("The automation professional must try to influence "
               "stakeholders—often without any direct power to make changes "
               "or implement programs. The goal is to develop a collaborative "
               "relationship with stakeholders, to solve their problems so "
               "they stay solved, and to ensure attention is given to both "
               "technical problems and interpersonal relationships. Trust "
               "and respect from stakeholders are gained by completing each "
               "requirement in a quality manner, on schedule, and within "
               "cost."))

    b.append(h4("37.4.5 Building Consensus", "37.4.5 Building Consensus"))
    b.append(p("An automation organization needs to have focus and alignment "
               "to achieve results. A common purpose is the best way to "
               "build consensus among automation team members. Without a "
               "common purpose, the team's effort will be random, and it "
               "will take heroic efforts and good luck to achieve results. "
               "The four steps are: 1) understand current givens, 2) define "
               "the future state, 3) define changes needed, and 4) plan and "
               "implement."))
    b.append(p("<i>Understand the current given.</i> Understand your "
               "operation's purpose and trends in automation technology. "
               "Benchmark other automation groups. Define your team's "
               "strengths and weaknesses. This step defines clearly your "
               "current state."))
    b.append(p("<i>Define the future state.</i> The automation team develops "
               "its purpose. What does this automation team want to "
               "accomplish, and how will we achieve it? Define the new "
               "investments needed. This step develops a high level view of "
               "the future that automation will bring to support production "
               "operations or to implement a project."))
    b.append(p("<i>Define changes needed.</i> How will we align organizational "
               "structure, leadership, people, management, work process, and "
               "culture to achieve? Define the business value this will bring "
               "to our customers. This step defines the new capabilities "
               "needed to move to this new future state."))
    b.append(p("<i>Plan and implement.</i> The final step is to develop and "
               "execute an operational plan. Develop specific scope, "
               "schedules, and costs to achieve. Develop an action plan and "
               "track progress."))
    b.append(p("Automation leaders must have a clear purpose and articulate "
               "it. They must build consensus in their organizations and "
               "inspire team members and stakeholders with their enthusiasm. "
               "Building consensus depends on the support of your "
               "stakeholders. Equally important is getting the active "
               "engagement and buy-in from every team member. Explain the "
               "rationale. Ask each team member or stakeholder for their view "
               "of the future and how automation fits into the success of "
               "operations. And, finally, be prepared to give this crisp "
               "message many times. A wise production manager once told me, "
               "if you wish to achieve change and have everyone buy-in, you "
               "need to be prepared to give your pep talk 37 different "
               "times."))

    b.append(h4("37.5 Conclusion", "37.5 Conclusion"))
    b.append(p("People are the most important factor in an automation team "
               "achieving its objectives. Develop your interpersonal skills "
               "just like you develop your technical skills. Encourage and "
               "support other team members to develop and maximize their "
               "communication, people, and leadership skills."))
    b.append(p("If you find your interest has been sparked by this topic, I "
               "hope you will read one of the many excellent books on "
               "interpersonal skills referenced below and in this chapter."))

    b.append(h4("37.6 References", "37.6 References"))
    b.append(refs(REFS_EN))

    return "".join(b)
