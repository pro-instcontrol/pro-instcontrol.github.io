# -*- coding: utf-8 -*-
"""ABOK Unit 16, part B — Topic 16, Environmental Monitoring.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 214-217
(printed pp. 211-215). Sections 16.8 through 16.14 and the singular author
bio, in EN and VI. Figure 16-5 and the unnumbered BAF equation sit in 16.11.
The h2/h3 shell, reference list, source note and copyright line belong to the
integration shell and are not emitted here.
"""
from abok_common import h4, p, ul, eq, fig
import abokfig16 as F


def body_vi():
    b = []

    b.append(h4("16.8 Thiết kế hệ thống &amp; tích hợp",
                "16.8 System Design &amp; Integration"))
    b.append(p("Một số hệ thống CEMS/DAS/RTU được tích hợp vào hệ thống giám "
               "sát/điều khiển hiện có của nhà máy và/hoặc đường truyền dữ liệu "
               "công nghiệp hiện có. Các chuyên gia tự động hóa dùng các hệ "
               "thống hiện có để giúp giảm chi phí lắp đặt của một hay nhiều "
               "hệ thống, đồng thời cung cấp cho nhân sự vận hành và kỹ thuật "
               "thêm dữ liệu phục vụ vận hành nhà máy và bảo trì dự báo. Ví "
               "dụ, monitoring a boilers Carbon Monoxide (CO) (giám sát "
               "Carbon Monoxide (CO) của một lò hơi) có thể giúp bạn xác định "
               "hiệu suất của lò hơi (lò hơi càng hiệu quả thì nhiên liệu dùng "
               "cho mỗi BTU nhiệt đầu ra càng ít, mang lại khả năng tiết kiệm "
               "chi phí đáng kể)."))

    b.append(h4("16.9 Viết Yêu cầu Đề xuất",
                "16.9 Writing a Request for Proposals"))
    b.append(p("Một trong những chìa khóa để lắp đặt thành công là có một "
               "Yêu cầu Đề xuất (Request For Proposal - RFP) vững chắc. Mục "
               "đích chính của RFP là ghi chép đầy đủ nhu cầu của công ty bạn. "
               "RFP nên cung cấp một lịch sử ngắn gọn về nhu cầu giám sát của "
               "công ty và nêu chi tiết loại hệ thống giám sát mà bạn đang "
               "sử dụng. Điều này giúp nhà thầu xác định xem họ có thể dùng "
               "phần cứng hiện có của bạn để giảm chi phí hay có cần thay thế "
               "mọi thứ hay không."))
    b.append(p("Bạn cũng nên bao gồm:"))
    b.append(ul([
        "Danh sách chi tiết các tín hiệu I/O (đầu vào và đầu ra analog và số) "
        "của thiết bị.",
        "Các phần có liên quan trong giấy phép chất lượng không khí của cơ sở "
        "liên quan đến yêu cầu giám sát và báo cáo của bạn.",
        "Một bản sao của tất cả các quy tắc và quy định mà cơ sở của bạn phải "
        "tuân theo (bằng cách này họ không thể nói rằng họ không biết, hoặc "
        "không có thông tin).",
        "Ngày hạn nộp đề xuất, cũng như khung thời gian cần bắt đầu và hoàn "
        "thành dự án.",
        "Danh sách cụ thể những người có thể làm đầu mối liên hệ cho các câu "
        "hỏi kỹ thuật hoặc mua sắm.",
    ]))
    b.append(p("Khi viết RFP, điều quan trọng là bạn phải lôi kéo một số nhân "
               "sự chủ chốt của công ty. Đại lý mua hàng sẽ gửi các đề xuất và "
               "xử lý các phản hồi. Người này nên lập hai báo cáo để xem xét. "
               "Một gói gồm các báo cáo nhận được được sắp xếp dựa trên giá "
               "trị và nội dung đề xuất; báo cáo thứ hai nên được tổ chức dựa "
               "trên chi phí."))
    b.append(p("Bộ phận kế toán sẽ cần lập một lệnh công việc vốn và biểu đồ "
               "tài khoản cho dự án. Họ cũng chịu trách nhiệm đảm bảo các nhà "
               "thầu được thanh toán."))
    b.append(p("Sự tham gia của ban quản lý cơ sở và bộ phận vận hành sẽ rất "
               "quan trọng cho sự thành công của dự án, vì họ sẽ chịu trách "
               "nhiệm bảo trì và vận hành hệ thống. Họ cũng có thể có những "
               "mối quan tâm đặc biệt hoặc muốn báo cáo tùy chỉnh. Nếu bạn có "
               "Phòng Môi trường và/hoặc Phòng Kỹ thuật, họ sẽ tham gia vào "
               "việc quản lý dự án hoặc triển khai hệ thống. Trong một số "
               "trường hợp hiếm hoi, Phòng Công nghệ Thông tin (IT) cũng có "
               "thể tham gia."))

    b.append(h4("16.10 Viết hợp đồng",
                "16.10 Writing Contracts"))
    b.append(p("Hầu hết các hệ thống CEMS/DAS/RTU được coi là chi phí vốn và "
               "đòi hỏi nhiều hơn một Phiếu Đặt hàng cơ bản. Khi soạn thảo "
               "hợp đồng CEMS/DAS, điều quan trọng là dùng ngôn ngữ cơ bản, "
               "thẳng thắn và tránh dùng thuật ngữ kỹ thuật cùng các từ viết "
               "tắt không phổ biến. Hầu hết dữ liệu cần thiết sẽ đến từ from "
               "you RFP (RFP của bạn) và các đề xuất của nhà thầu. Cần đảm "
               "bảo rằng mọi người - từ quản lý nhà máy đến người vận hành - "
               "đều hiểu nghĩa vụ hợp đồng của cả hai bên. Thông tin này sẽ "
               "là một trong những chìa khóa cho sự thành công của việc lắp "
               "đặt CEMS và khác nhau giữa các công ty. Một số công ty có "
               "quản lý dự án hoặc kỹ sư dự án hoàn toàn đủ năng lực xử lý các "
               "yêu cầu kỹ thuật, trong khi những công ty khác có thể giao "
               "trách nhiệm này cho quản lý nhà máy, giám sát viên vận hành, "
               "thậm chí người vận hành tại chỗ (dù điều này rất hiếm xảy ra)."))

    b.append(h4("16.11 Thử nghiệm/Chứng nhận",
                "16.11 Testing/Certifications"))
    b.append(p("Sau khi hệ thống CEMS/DAS/RTU của bạn được lắp đặt, bạn sẽ "
               "được yêu cầu thực hiện một thử nghiệm xác minh tuân thủ: "
               "Kiểm toán Độ chính xác Tương đối (Relative Accuracy Test Audit "
               "- RATA)."))
    b.append(p("Một thử nghiệm RATA (CFR 40, part 75, App. A) yêu cầu một công "
               "ty thử nghiệm bên thứ ba đến cơ sở của bạn bằng một xe tải "
               "thùng lớn (còn gọi là Phương pháp Tham chiếu) và giám sát ống "
               "khói của bạn song song với hệ thống hiện có."))
    b.append(fig(5, F.fig_f1605()))
    b.append(p("Xem Hình 16-5."))
    b.append(p("Có nhiều kiểm tra đủ điều kiện mà một hệ thống phải vượt qua "
               "để được chứng nhận. Dưới đây là các yêu cầu cơ bản:"))
    b.append(ul([
        "Kiểm tra sai số hiệu chuẩn 7 ngày (7-day calibration error check) "
        "(CFR 40 part 75, App. A, Section 3.1 for NOx and O2, and CFR 40 "
        "part 60 for CO)",
        "Kiểm tra tuyến tính (Linearity check) (CFR 40, part 75 App. A)",
        "Thử nghiệm chu kỳ/thời gian đáp ứng (Cycle/Response time test) "
        "(CFR 40, part 75 App. A, Section 6.4)",
        "Phân tầng khí (Gaseous Stratification) (CFR 40, part 75, App. A)",
    ]))
    b.append(p("Công ty thử nghiệm nguồn sẽ thực hiện 12 lần chạy, giám sát "
               "cùng các chất ô nhiễm mà CEMS của bạn được yêu cầu giám sát. "
               "Họ sẽ giám sát lưu lượng ống khói bằng đầu dò loại s, nhiệt độ "
               "ống khói và độ ẩm (see CFR 40 Part 60, Method 1 – 4). Thông "
               "tin từ mỗi lần chạy sẽ được so sánh với hệ thống DAS của bạn "
               "và Hệ số Điều chỉnh Độ lệch (Bias Adjustment Factor - BAF) "
               "cuối cùng sẽ được lập bảng cho các chất ô nhiễm được giám "
               "sát."))
    b.append(p("Thử nghiệm độ lệch sẽ được áp dụng cho nồng độ NOx, tốc độ "
               "phát thải khối lượng NOx và kết quả kiểm toán độ chính xác "
               "tương đối của lưu lượng thể tích. Nếu hiệu số trung bình giữa "
               "giá trị trung bình của phương pháp tham chiếu (RM) và giá trị "
               "trung bình của CEM tại nguồn nhỏ hơn hệ số tin cậy, thì thông "
               "số vượt qua thử nghiệm độ lệch và được gán Hệ số Điều chỉnh "
               "Độ lệch (BAF) là 1.000. Nếu hiệu số trung bình lớn hơn hệ số "
               "tin cậy, than the parameter fails the bias test (thông số "
               "không vượt qua thử nghiệm độ lệch) và được gán BAF theo "
               "phương trình bên dưới:"))
    b.append(eq("BAF = 1 + |d| / |CEM|"))
    b.append(p("Trong trường hợp thông số không vượt qua thử nghiệm độ lệch, "
               "nhưng giá trị trung bình CEM lớn hơn giá trị RM, không cần "
               "điều chỉnh và BAF là 1.000 được gán."))

    b.append(h4("16.12 Bảo trì, Đảm bảo chất lượng/Kiểm soát chất lượng",
                "16.12 Maintenance, Quality Assurance/Quality Control"))
    b.append(p("Để giảm chi phí vận hành và kéo dài tuổi thọ của hệ thống "
               "CEM/DAS/RTU, cần thiết lập một chương trình QA/QC (Quality "
               "Assurance/Quality Control - Đảm bảo chất lượng/Kiểm soát "
               "chất lượng) phù hợp. Chương trình QA/QC sẽ có sự tham gia của "
               "các chuyên gia vận hành, bảo trì và tự động hóa. Chương trình "
               "QA/QC cũng là yêu cầu của EPA. Việc không có và/hoặc không "
               "thực hiện chương trình QA/QC có thể đưa cơ sở của bạn vào "
               "tình trạng vi phạm. Cơ sở có thể bị phạt cho mỗi sự cố, mỗi "
               "ngày kể từ khi vi phạm lần đầu xảy ra."))
    b.append(p("Nhân sự vận hành thường được giao kiểm tra hàng ngày, hàng "
               "tuần và hàng tháng cùng thay thế các vật tư tiêu hao cơ bản "
               "(tức là bộ lọc, bộ chuyển đổi NO2 loại hóa học, v.v.)."))
    b.append(p("Nhân sự bảo trì thường được giao thay máy bơm, vệ sinh hóa "
               "học các đường ống lấy mẫu, làm sạch đầu dò và sửa chữa hệ "
               "thống điều hòa không khí."))
    b.append(p("Các chuyên gia tự động hóa được giao đảm bảo chương trình "
               "QA/QC được thực hiện đúng cách và thực hiện bảo trì cấp cao "
               "trên các hệ thống. Họ sẽ phân tích sự cố với hệ thống CEMS và "
               "DAS, làm việc trên các máy phân tích và thực hiện sửa chữa "
               "cần thiết. Họ cũng sẽ sao lưu các hệ thống máy tính, tiến "
               "hành kiểm tra định kỳ và đề xuất các nâng cấp hoặc thay thế "
               "hệ thống cần thiết."))

    b.append(h4("16.13 Tóm tắt chương", "16.13 Chapter Summary"))
    b.append(p("Các đạo luật của Quốc hội về yêu cầu chất lượng không khí theo "
               "quy định đòi hỏi các công ty phải điều chỉnh quy trình để "
               "giảm ô nhiễm không khí, lắp đặt hệ thống giám sát và báo cáo "
               "lượng phát thải khối lượng cho APCD địa phương hoặc EPA mỗi "
               "ngày. Những yêu cầu này tốn kém và thường không mang lại lợi "
               "tức đầu tư. Tuy nhiên, các công ty có tư duy tiến bộ đã tận "
               "dụng được các yêu cầu giám sát theo quy định để hỗ trợ bảo "
               "trì thiết bị và tăng hiệu quả thiết bị."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("16.8 System Design &amp; Integration",
                "16.8 System Design &amp; Integration"))
    b.append(p("Some CEMS/DAS/RTU systems are integrated into the facility’s "
               "already existing plant monitoring/controls system and/or "
               "existing industrial data highway. Automation professionals "
               "use the existing systems to help reduce the installation costs "
               "of the system or systems, and to provide operations and "
               "engineering personnel additional data for plant operations "
               "and predictive maintenance. For example, monitoring a boilers "
               "Carbon Monoxide (CO) can help you determine the boiler’s "
               "efficiency (the more efficient the boiler, the less fuel per "
               "BTU of heat out, providing a possible significant cost "
               "savings)."))

    b.append(h4("16.9 Writing a Request for Proposals",
                "16.9 Writing a Request for Proposals"))
    b.append(p("One of the keys to a successful installation is to have a "
               "strong Request For Proposal (RFP). The main purpose of an RFP "
               "is to fully document your company’s needs. The RFP should "
               "provide a short history of your company’s monitoring needs "
               "and detail the type of monitoring system that you currently "
               "employ. This will help the vendor determine whether it can "
               "use your existing hardware in order to reduce costs, or if it "
               "will be necessary to replace everything."))
    b.append(p("You should also include:"))
    b.append(ul([
        "A detailed listing of your equipment’s I/O (analog and digital "
        "Inputs and outputs).",
        "The pertinent sections from your facilities air quality permit "
        "involving your monitoring and reporting requirements.",
        "A copy of all of the rules and regulations that your facility falls "
        "under (this way they cannot say that they did not know, or have the "
        "information).",
        "The date when the proposal is due, as well as what time frame in "
        "which the project needs to be started and completed.",
        "A list of specific personnel who may serve as a point of contact "
        "for technical or purchasing questions.",
    ]))
    b.append(p("In writing an RFP, it is important that you involve certain "
               "key company personnel. The purchasing agent will send out the "
               "proposals and handle the responses. He should create two "
               "reports for review. One package will consist of the received "
               "reports based on their merits and offerings; the second "
               "report should be organized based on cost."))
    b.append(p("Accounting will need to create a capital work order and chart "
               "of accounts for the project. They will also be responsible "
               "for making sure that the vendors get paid."))
    b.append(p("Facility management and operations involvement will be "
               "crucial to the success of the project, as they will be "
               "responsible for maintaining and operating the system. They "
               "may also have special concerns or want custom reports. If "
               "you have an Environmental Department and/or Engineering "
               "Department, they will either be involved in the project "
               "management or deployment of the system. In rare cases the "
               "Information Technology (IT) Department will also be involved."))

    b.append(h4("16.10 Writing Contracts", "16.10 Writing Contracts"))
    b.append(p("Most CEMS/DAS/RTU systems are considered a capital expenditure "
               "and require more than a basic Purchase Order. In writing a "
               "CEMS/DAS contract, it is important that you use basic, "
               "straight forward language and refrain from using technical "
               "jargon and uncommon acronyms. Most of the data required will "
               "come from you RFP and the vendors’ proposals. Making sure "
               "that everyone - from the plant manager to the operator - is "
               "able to understand what the contractual obligations are for "
               "both parties. This information will be one of the keys to the "
               "CEMS installation success and differs from company to company. "
               "Some companies have project managers or project engineers who "
               "are more than capable of handling the technical requirements, "
               "while other companies may relegate the responsibility to the "
               "plant manager, operations supervisor or even the local "
               "operator (although this rarely happens)."))

    b.append(h4("16.11 Testing/Certifications",
                "16.11 Testing/Certifications"))
    b.append(p("After your CEMS/DAS/RTU system has been installed, you will "
               "be required to perform a compliance verification test: a "
               "Relative Accuracy Test Audit (RATA)."))
    b.append(p("A RATA (CFR 40, part 75, App. A) test requires a third party "
               "testing company to come out to your facility in a large box "
               "van (also known as the Reference Method) and monitor your "
               "exhaust stack side by side with your existing system."))
    b.append(fig(5, F.fig_f1605()))
    b.append(p("See Figure 16-5."))
    b.append(p("There are many qualification checks that a system must pass "
               "in order to be certified. Here are the basic requirements:"))
    b.append(ul([
        "7-day calibration error check (CFR 40 part 75, App. A, Section 3.1 "
        "for NOx and O2, and CFR 40 part 60 for CO)",
        "Linearity check (CFR 40, part 75 App. A)",
        "Cycle/Response time test (CFR 40, part 75 App. A, Section 6.4)",
        "Gaseous Stratification (CFR 40, part 75, App. A)",
    ]))
    b.append(p("The source testing company will perform 12 runs monitoring "
               "the same pollutants that your CEMS is required to monitor. "
               "They will monitor your stack flow using an s-type probe, stack "
               "temperature, and moisture (see CFR 40 Part 60, Method 1 – 4). "
               "The information from each run will be compared to your DAS "
               "system and a final Bias Adjustment Factor (BAF) will be "
               "tabulated for your monitored pollutants."))
    b.append(p("The bias test will be applied to the NOx concentration, NOx "
               "mass emission rate and volume flow rate relative accuracy "
               "test audit results. If the mean difference between the "
               "reference method (RM) average and the source CEM average is "
               "less than the confidence coefficient, then the parameter "
               "passes the bias test and is assigned a Bias Adjustment Factor "
               "(BAF) of 1.000. If the mean difference is greater than the "
               "confidence coefficient, than the parameter fails the bias "
               "test and is assigned a BAF according to the equation below:"))
    b.append(eq("BAF = 1 + |d| / |CEM|"))
    b.append(p("In the event that the parameter fails the bias test, but the "
               "CEM average is greater than the RM value, no adjustment is "
               "necessary and a BAF of 1.000 is assigned."))

    b.append(h4("16.12 Maintenance, Quality Assurance/Quality Control",
                "16.12 Maintenance, Quality Assurance/Quality Control"))
    b.append(p("To reduce operational costs and extend the life of your "
               "CEM/DAS/RTU system, a proper QA/QC (Quality "
               "Assurance/Quality Control) program should be put in place. "
               "The QA/QC program will involve the operations, maintenance, "
               "and automation professionals. The QA/QC program is also a "
               "requirement of the EPA. Not having and/or performing a QA/QC "
               "program could put your facility in violation. The facility "
               "may be fined per incident, per day from when the violation "
               "first occurred."))
    b.append(p("Operation personnel are usually tasked with the daily, "
               "weekly, and monthly inspections and replacement of basic "
               "consumables (i.e. filters, chemical type NO2 converters, "
               "etc.)."))
    b.append(p("Maintenance personnel will usually be tasked to change out "
               "pumps, chemically cleaning the sample lines, cleaning the "
               "probe, and fixing the air conditioning system."))
    b.append(p("Automation professionals will be tasked with making sure that "
               "the QA/QC program is being properly followed and performing "
               "high level maintenance on the systems. They will analyze "
               "problems with CEMS and DAS systems, work on the analyzers, "
               "and perform needed repair. They will also perform backups of "
               "the computer systems, conduct routine inspections, and "
               "recommend any needed system upgrades or replacements."))

    b.append(h4("16.13 Chapter Summary", "16.13 Chapter Summary"))
    b.append(p("Congressional legislation regulatory air quality demands that "
               "companies modify their process to reduce air pollution, "
               "install monitoring systems, and report the mass emissions to "
               "the local APCD or the EPA on a daily basis. These requirements "
               "are costly and do not typically provide a return on "
               "investment. However, forward thinking companies have been "
               "able to take advantage of the regulatory monitoring "
               "requirements to aid in the maintenance of their equipment "
               "and to increase equipment efficiency."))

    return "".join(b)
