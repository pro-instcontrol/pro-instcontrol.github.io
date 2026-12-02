# -*- coding: utf-8 -*-
"""ABOK Unit 26 - System and Network Security.

Final prose module B: sections 26.2.11 through 26.5 (PDF pp.341-343,
printed pp.348-350), in Vietnamese and English. It opens with 26.2.11 at
the top of printed p.348, owns footnote 6, the lists in 26.3.2-26.3.7 and
the single references list in 26.5. There are no figures and no tables in
this unit. The integration shell supplies the h2/h3, the highlights,
module A, the About the Author heading, the source note and the copyright.
Each language body has 13 h4 headings and an identical sequence of markup
calls.
"""
from abok_common import h4, p, ul, note, refs

REFS = [
    "ANSI/ISA-TR99.00.01-2004 - <i>Security Technologies for Manufacturing "
    "and Control Systems</i>.",
    "ANSI/ISA-TR99.00.02-2004 - <i>Integrating Electronic Security into the "
    "Manufacturing and Control Systems Environment</i>.",
]


def body_vi():
    b = []

    b.append(h4("26.2.11 Đánh giá lại", "26.2.11 Reevaluation"))
    b.append(p("Bất cứ khi nào thiết kế hệ thống hoặc mạng được thay đổi; bất "
               "cứ khi nào việc xem xét định kỳ các báo cáo và nhật ký hoặc "
               "phân tích, hoặc các cuộc kiểm toán, cho thấy chương trình hiện "
               "tại không kiểm soát rủi ro ở mức chấp nhận được; hoặc khi các "
               "mối đe dọa mới được xác định làm tăng rủi ro vượt quá mức chấp "
               "nhận được, các hành động được thực hiện để xác định và áp dụng "
               "các biện pháp đối phó mới hoặc đã được sửa đổi nhằm đưa rủi ro "
               "trở lại mức chấp nhận được."))

    b.append(h4("26.2.12 Làm việc với nhà cung cấp và tư vấn viên",
                "26.2.12 Work with Suppliers and Consultants"))
    b.append(p("Nhà cung cấp các thành phần và hệ thống tự động hóa và mạng là "
               "một nguồn thông tin thiết yếu về các bước cần thực hiện để giảm "
               "thiểu lỗ hổng và áp dụng biện pháp đối phó. Họ có thể không biết "
               "câu trả lời cho các câu hỏi của bạn, nhưng họ nên được tham vấn "
               "và thường có thể đóng góp chuyên môn quý giá cho đội ngũ của "
               "bạn. Họ nên trở thành một phần của chương trình khi họ đã "
               "chứng tỏ khả năng cải thiện nó. Như đã lưu ý trước đó, an ninh "
               "hệ thống và mạng tự động hóa là một ngành tương đối mới. Vì "
               "vậy, không có nhiều chuyên gia trong công ty có sự kết hợp "
               "giữa chuyên môn về hệ thống tự động hóa và an ninh IT. Có "
               "những tư vấn viên có thể cung cấp chuyên môn đó khi cần. Họ là "
               "một nguồn lực quý giá khác. Trong việc lựa chọn hỗ trợ từ những "
               "người này, người sử dụng nên tránh những người không có chuyên "
               "môn ở cả hai lĩnh vực hệ thống tự động hóa và an ninh IT, và "
               "những người gắn với một giải pháp cụ thể nào đó. Ngành này vẫn "
               "chưa chín muồi đến mức có một nhà cung cấp hay nhà cung cấp "
               "dịch vụ duy nhất có câu trả lời cuối cùng."))

    b.append(h4("26.2.13 Làm việc với các nhóm ngành",
                "26.2.13 Work with Industry Groups"))
    b.append(p("Như đã nêu, các nhóm ngành có thể cung cấp hỗ trợ và nên được "
               "sử dụng khi thích hợp. Một số, chẳng hạn như CIDX của Ngành "
               "Công nghiệp Chế biến Hóa chất (Chemical Process Industry's "
               "CIDX), cung cấp hướng dẫn phong phú và được các nhà lãnh đạo "
               "trong ngành ủng hộ. Hãy cảnh giác với những hiệp hội ngành nói "
               "rằng đây không phải là vấn đề đáng kể. Trường hợp duy nhất mà "
               "điều đó đúng là đối với những đơn vị về cơ bản không có kết "
               "nối với thế giới bên ngoài. Hiện nay có rất ít hệ thống, kể cả "
               "các hệ thống cũ, đáp ứng được tiêu chí đó."))

    b.append(h4("26.3 Các kỹ thuật cơ bản về an ninh hệ thống và mạng",
                "26.3 Basic System and Network Security Techniques"))
    b.append(p("Các chủ đề sau đây đưa ra danh sách hầu hết các công cụ và "
               "công nghệ được dùng hiện nay để bảo vệ hệ thống và mạng tự "
               "động hóa. Tất cả đều phù hợp khi tình huống đòi hỏi. Đây là các "
               "biện pháp đối phó có thể được áp dụng khi chương trình của bạn "
               "cho thấy cần mức an ninh cao hơn. Mỗi công cụ hay tập hợp công "
               "cụ đều có ưu điểm và nhược điểm, và nhiều công cụ có những lưu "
               "ý đặc biệt khi áp dụng cho hệ thống và mạng tự động hóa. "
               "Thảo luận chi tiết từng công nghệ này và những hạn chế đó vượt "
               "xa phạm vi của chương này. Tuy nhiên, đó là trọng tâm của một "
               "Báo cáo Kỹ thuật ISA, trong đó 80 trang được dành riêng cho "
               "cuộc thảo luận đó<sup>6</sup>. Có một số “principals” (sic) cần "
               "được xem xét và áp dụng khi các công nghệ này được lựa chọn và "
               "triển khai."))
    b.append(note("<b>6.</b> ANSI/ISA-TR99.00.01-2004 của ISA - "
                  "<i>Security Technologies for Manufacturing and Control "
                  "Systems</i>. www.isa.org"))

    b.append(h4("26.3.1 Sử dụng công nghệ để cải thiện an ninh hệ thống và "
                "mạng tự động hóa",
                "26.3.1 Using Technologies to Improve Automation Systems and "
                "Network Security"))
    b.append(ul([
        "Đừng chấp nhận lập luận rằng hệ thống hoặc mạng “incapable to doing "
        "what is needed” (không có khả năng làm những gì cần thiết). Nếu an "
        "ninh quan trọng, như phân tích rủi ro cho thấy, và các hệ thống cũ bạn "
        "đang dùng không hỗ trợ các tính năng cần thiết, hãy tìm cách bao bọc "
        "hoặc tăng cường hệ thống của mình để cung cấp các tính năng đó. Hoặc "
        "ngắt kết nối nó, và để nó chạy mà không có kết nối gây ra rủi ro. "
        "Đừng để nó ở trạng thái rủi ro.",
        "Áp dụng khái niệm “phòng thủ nhiều lớp” (defense in depth). Đừng giả "
        "định rằng một rào cản duy nhất sẽ ngăn chặn xâm nhập vào hệ thống và "
        "mạng tự động hóa của bạn. Điều này phải được cân bằng với chi phí và "
        "các cân nhắc thực tế khác. Tuy nhiên, hệ thống tự động hóa càng quan "
        "trọng (thường điều khiển các hệ thống quan trọng hơn cho sản xuất "
        "hoặc an toàn), điều này càng trở nên quan trọng. Và trong các hệ "
        "thống như vậy, thường có những chức năng hoặc dữ liệu quan trọng hơn "
        "có thể được bảo vệ bổ sung. Ví dụ, các thông số quá trình quan trọng "
        "được trao đổi qua các mạng tự động hóa chuyên dụng lớn có thể cần mã "
        "hóa vì nhiều lý do. Đối với dữ liệu quan trọng, có thể thực hiện các "
        "bước bổ sung để tính toán lại dữ liệu bằng các phép đo đa dạng, từ đó "
        "bảo đảm thêm tính hợp lệ của dữ liệu. Khả năng thay đổi các thông số "
        "then chốt trong hệ thống hoặc mạng tự động hóa có thể được giới hạn "
        "cho một tập hợp nhỏ hơn gồm các cá nhân hoặc thành phần hệ thống so "
        "với, ví dụ, các thông số vận hành bình thường. Phòng thủ nhiều lớp "
        "không chỉ tốt cho các nhà máy điện hạt nhân hoặc các mạng IT quan "
        "trọng (như Microsoft gợi ý). Đây là thực hành tốt nên áp dụng ở đây, "
        "nhưng cần thận trọng thêm để tránh vô tình làm hệ thống kém đáp ứng "
        "hoặc kém tin cậy hơn.",
    ]))

    b.append(h4("26.3.2 Xác thực và ủy quyền",
                "26.3.2 Authentication and Authorization"))
    b.append(ul([
        "Công cụ ủy quyền dựa trên vai trò (Role Based Authorization Tools)",
        "Xác thực bằng mật khẩu (Password Authentication)",
        "Xác thực thách thức – đáp ứng (Challenge Response Authentication)",
        "Xác thực vật lý/thẻ (Physical/Token Authentication)",
        "Xác thực bằng thẻ thông minh (Smart Card Authentication)",
        "Xác thực sinh trắc học (Biometric Authentication)",
        "Xác thực dựa trên vị trí (Location-Based Authentication)",
        "Công nghệ phân phối và quản lý mật khẩu (Password Distribution and "
        "Management Technologies)",
        "Xác thực thiết bị đến thiết bị (Device-to-Device Authentication)",
    ]))

    b.append(h4("26.3.3 Lọc/Chặn/Kiểm soát truy cập",
                "26.3.3 Filtering/Blocking/Access Control"))
    b.append(ul([
        "Tường lửa chuyên dụng (dựa trên phần cứng)",
        "Tường lửa dựa trên máy chủ (dựa trên phần mềm)",
        "Mạng LAN ảo (VLANs)",
    ]))

    b.append(h4("26.3.4 Mã hóa và xác thực dữ liệu",
                "26.3.4 Encryption and Data Validation"))
    b.append(ul([
        "Mã hóa bằng khóa đối xứng (khóa riêng)",
        "Mã hóa bằng khóa công khai và phân phối khóa",
        "Mạng riêng ảo (VPNs)",
        "Chứng chỉ số",
    ]))

    b.append(h4("26.3.5 Công cụ kiểm toán, đo lường, giám sát và phát hiện",
                "26.3.5 Audit, Measurement, Monitoring and Detection Tools"))
    b.append(ul([
        "Tiện ích kiểm toán nhật ký",
        "Phát hiện virus/mã độc hại",
        "Hệ thống phát hiện xâm nhập",
        "Máy quét lỗ hổng mạng",
        "Công cụ điều tra pháp y và phân tích mạng",
        "Công cụ quản lý cấu hình máy chủ",
        "Công cụ quản lý phần mềm tự động",
    ]))

    b.append(h4("26.3.6 Hệ điều hành", "26.3.6 Operating Systems"))
    b.append(ul([
        "Hệ điều hành máy chủ và máy trạm",
        "Hệ điều hành thời gian thực và nhúng",
        "Công nghệ Web và Internet",
    ]))

    b.append(h4("26.3.7 An ninh vật lý", "26.3.7 Physical Security"))
    b.append(ul([
        "Bảo vệ vật lý",
        "An ninh nhân sự",
    ]))

    b.append(h4("26.4 Kết luận về an ninh hệ thống và mạng tự động hóa",
                "26.4 Conclusions on Automation System and Network Security"))
    b.append(p("Trong tương lai, mọi đối tượng của hệ thống tự động hóa sẽ có "
               "các thuộc tính và khả năng an ninh phù hợp để giải quyết an ninh "
               "một cách trong suốt đối với người dùng. Các thành phần hệ "
               "thống sẽ thực hiện các bước tương xứng với mức độ dễ bị tổn "
               "thương và tầm quan trọng của thông tin chúng đang xử lý và tầm "
               "quan trọng của hành động của chúng, nhằm bảo đảm tính hợp lệ "
               "của thông tin đó và tự bảo vệ mình khỏi các hình thức tấn công "
               "mạng khác. Tuy nhiên, cho đến lúc đó, các kỹ sư hệ thống và mạng "
               "tự động hóa, chuyên gia IT, nhà cung cấp, nhân viên bảo trì, "
               "người vận hành và những người khác làm việc với hệ thống và "
               "mạng tự động hóa sẽ cần cân nhắc an ninh cẩn thận trong suốt "
               "vòng đời của các hệ thống mà họ liên quan."))
    b.append(p("Vì có nhiều cân nhắc cần thiết, các nhà sản xuất sẽ cần các "
               "chương trình hiệu quả để bảo đảm họ làm một công việc toàn "
               "diện, và họ sẽ cần xem xét và hiểu rõ các hạn chế lấy hệ thống "
               "tự động hóa làm trung tâm của các công nghệ an ninh mà họ áp "
               "dụng. Một chương trình như vậy được phác thảo trong chương này; "
               "chi tiết được cung cấp trong các Báo cáo Kỹ thuật và Tiêu "
               "chuẩn ISA SP99."))

    b.append(h4("26.5 Tài liệu tham khảo", "26.5 References"))
    b.append(refs(REFS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("26.2.11 Reevaluation", "26.2.11 Reevaluation"))
    b.append(p("Whenever system or network design is changed; whenever "
               "routine review of reports and logs or analysis, or audits, "
               "indicate the existing program is not controlling risks to "
               "acceptable levels; or new threats are identified that increase "
               "risks above acceptable levels, actions are taken to identify "
               "and apply new or revised countermeasures to bring risks back "
               "to acceptable levels."))

    b.append(h4("26.2.12 Work with Suppliers and Consultants",
                "26.2.12 Work with Suppliers and Consultants"))
    b.append(p("Suppliers of automation system and networking components and "
               "systems are one essential source of information on steps to "
               "take to minimize vulnerabilities and apply countermeasures. "
               "They may not know the answers to your questions, but they "
               "should be consulted and often can add valuable expertise to "
               "your team. They should be part of your program when they have "
               "shown capability to improve it. As noted previously, "
               "automation systems and network security is a relatively new "
               "discipline. As such, there are not a large number of corporate "
               "experts with the combination of automation systems and IT "
               "security expertise. There are consultants that can provide "
               "that expertise when needed. They are another valuable "
               "resource. In selecting support from such personnel, the users "
               "should avoid those without expertise in both the automation "
               "systems and IT security domain, and those associated with one "
               "particular solution. The industry is not mature enough yet to "
               "have a single vendor or supplier who has the final answer."))

    b.append(h4("26.2.13 Work with Industry Groups",
                "26.2.13 Work with Industry Groups"))
    b.append(p("As noted, industry groups can provide support, and should be "
               "used where appropriate. Some, such as the Chemical Process "
               "Industry's CIDX, offer extensive guidance and are supported "
               "by industry leaders. Beware of those industry associations "
               "which say this is not a significant issue. The only case where "
               "this is not a significant issue is for those who have "
               "essentially no connectivity to the outside world. There are "
               "very few systems today, even older legacy systems, which meet "
               "this criterion."))

    b.append(h4("26.3 Basic System and Network Security Techniques",
                "26.3 Basic System and Network Security Techniques"))
    b.append(p("The following topics provide a list of most tools and "
               "technologies used to secure automation systems and networks "
               "today. All are appropriate when the circumstances dictate. "
               "These are the countermeasures that can be applied when your "
               "program indicates a greater level of security is needed. Each "
               "tool or set of tools has advantages and disadvantages, and "
               "many have special considerations when applied to automation "
               "systems and networks. Discussion of each of these technologies "
               "and those limitations is well beyond the scope of this "
               "chapter. However, it is the focus of an ISA Technical Report, "
               "where 80 pages are dedicated to just that "
               "discussion<sup>6</sup>. There are several principals that "
               "should be considered and employed, as these technologies are "
               "selected and deployed."))
    b.append(note("<b>6.</b> ISA's ANSI/ISA-TR99.00.01-2004 - "
                  "<i>Security Technologies for Manufacturing and Control "
                  "Systems</i>. www.isa.org"))

    b.append(h4("26.3.1 Using Technologies to Improve Automation Systems and "
                "Network Security",
                "26.3.1 Using Technologies to Improve Automation Systems and "
                "Network Security"))
    b.append(ul([
        "Don't accept the argument the system or network is incapable to "
        "doing what is needed. If security is important, as shown by risk "
        "analysis, and the legacy systems you are using cannot support the "
        "features you need, find a way to encapsulate or augment your system "
        "to provide the necessary features. Or unplug it, and let it run "
        "without the connectivity that brings the risk. Don't leave it at "
        "risk.",
        "Apply the concept of “defense in depth.” Do not assume that one "
        "barrier will preclude intrusion into your automation systems and "
        "networks. This must be balanced against the cost and other practical "
        "considerations. However, the more significant the automation system "
        "(typically controlling the more significant systems for production "
        "or safety), the more important this becomes. And within such systems, "
        "there are usually more important functions or data that can be "
        "provided with additional protection. As an example, important process "
        "parameters exchanged across large dedicated automation networks "
        "might require encryption for a variety of reasons. For critical data, "
        "one could take additional steps to re-calculate the data using "
        "diverse measurements, further assuring its validity. Capability to "
        "change key parameters in an automation system or network could be "
        "limited to a smaller set of individuals or system components than, "
        "say, normal operating parameters. Defense in depth is not just good "
        "for nuclear plants or important IT networks (as suggested by "
        "Microsoft). It is a good practice to employ here, but with the extra "
        "caution to avoid unwittingly making the system less responsive or "
        "reliable.",
    ]))

    b.append(h4("26.3.2 Authentication and Authorization",
                "26.3.2 Authentication and Authorization"))
    b.append(ul([
        "Role Based Authorization Tools",
        "Password Authentication",
        "Challenge Response Authentication",
        "Physical/Token Authentication",
        "Smart Card Authentication",
        "Biometric Authentication",
        "Location-Based Authentication",
        "Password Distribution and Management Technologies",
        "Device-to-Device Authentication",
    ]))

    b.append(h4("26.3.3 Filtering/Blocking/Access Control",
                "26.3.3 Filtering/Blocking/Access Control"))
    b.append(ul([
        "Dedicated Firewalls (Hardware Based)",
        "Host-based Firewalls (Software Based)",
        "Virtual Local Area Networks (VLANs)",
    ]))

    b.append(h4("26.3.4 Encryption and Data Validation",
                "26.3.4 Encryption and Data Validation"))
    b.append(ul([
        "Symmetric (Private) Key Encryption",
        "Public Key Encryption and Key Distribution",
        "Virtual Private Networks (VPNs)",
        "Digital Certificates",
    ]))

    b.append(h4("26.3.5 Audit, Measurement, Monitoring and Detection Tools",
                "26.3.5 Audit, Measurement, Monitoring and Detection Tools"))
    b.append(ul([
        "Log Auditing Utilities",
        "Virus/Malicious Code Detection",
        "Intrusion Detection Systems",
        "Network Vulnerability Scanners",
        "Network Forensics and Analysis Tools",
        "Host Configuration Management Tools",
        "Automated Software Management Tools",
    ]))

    b.append(h4("26.3.6 Operating Systems", "26.3.6 Operating Systems"))
    b.append(ul([
        "Server and Workstation Operating Systems",
        "Real-time and Embedded Operating Systems",
        "Web and Internet Technologies",
    ]))

    b.append(h4("26.3.7 Physical Security", "26.3.7 Physical Security"))
    b.append(ul([
        "Physical Protection",
        "Personnel Security",
    ]))

    b.append(h4("26.4 Conclusions on Automation System and Network Security",
                "26.4 Conclusions on Automation System and Network Security"))
    b.append(p("In the future, every automation system object will have the "
               "appropriate security attributes and capabilities to address "
               "security transparently to the user. The system components "
               "will take steps, commensurate with the vulnerability and "
               "significance of the information they are acting on and the "
               "importance of their actions, to assure the validity of that "
               "information and to protect themselves from other forms of "
               "cyber attack. However, until that time, the automation system "
               "and network engineers, IT specialists, vendors, maintenance "
               "personnel, operators, and others who work on automation "
               "systems and networks will need to consider security carefully "
               "throughout the lifecycle of the systems with which they are "
               "associated."))
    b.append(p("Because of the many considerations necessary, manufacturers "
               "will need effective programs to assure they are doing a "
               "comprehensive job, and they will need to carefully review and "
               "understand the automation systems' centric limitations of the "
               "security technologies they apply. Such a program is outlined "
               "in this chapter, details are provided in ISA SP99's Technical "
               "Reports and Standards."))

    b.append(h4("26.5 References", "26.5 References"))
    b.append(refs(REFS))

    return "".join(b)
