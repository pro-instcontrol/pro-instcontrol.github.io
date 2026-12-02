# -*- coding: utf-8 -*-
"""ABOK Unit 20 — Topic 20, Process Safety and Safety Instrumented Systems
(sections 20.5-20.8.4).

The second half of the prose module: abnormal situation management, the key
points, the rules of thumb and the four grouped reference lists. There are no
figures, tables or equations here. Printed spellings, codes, years, publisher
names and paper titles are retained verbatim in the reference entries.
"""
from abok_common import h4, p, ul, refs

REFS_STANDARDS = [
    "ANSI/ISA-84.00.01-2004 Parts 1-3 (IEC 61511-1 through 3 Mod) - "
    "Functional Safety: Safety Instrumented Systems for the Process Industry "
    "Sector.",
    "IEC 61508-SER Ed. 1.0 b:2005. Functional Safety of "
    "Electrical/Electronic/Programmable Electronic Safety-Related Systems.",
    "RP 554 - Process Instrumentation and Control. American Petroleum "
    "Institute, 1995.",
    "Guidelines for Safe Automation of Chemical Processes, American Institute "
    "of Chemical Engineers, Center for Chemical Process Safety, 1993.",
    "ISA-TR84.00.02-2002 - Parts 1-5, Safety Instrumented Functions (SIF) "
    "Safety Integrity Level (SIL) Evaluation Techniques Package.",
]

REFS_BOOKS = [
    "Gruhn, Paul and Harry Cheddie. Safety Shutdown Systems: Design, Analysis "
    "and Justification. ISA, 1998.",
    "American Institute of Chemical Engineers, Center for Chemical Process "
    "Safety. Layer of Protection Analysis: Simplified Process Risk Assessment. "
    "Wiley Publishing, 2001.",
    "McMillan, Gregory K. and Douglas M. Considine. Process/Industrial "
    "Instruments and Controls Handbook. Fifth edition. McGraw-Hill "
    "Professional, 1999.",
    "Leveson, Nancy G. Safeware - System Safety and Computers. "
    "Addison-Wesley, 1995.",
    "American Institute of Chemical Engineers, Center for Chemical Process "
    "Safety. Guidelines for Hazard Evaluation Procedures. Second edition. "
    "Wiley-Interscience, 1992.",
    "American Institute of Chemical Engineers, Center for Chemical Process "
    "Safety. Guidelines for Chemical Process Quantitative Risk Analysis. "
    "Wiley-Interscience, 1989.",
    "Kletz, Trevor A. What Went Wrong? Case Studies of Process Plant Disasters. "
    "Gulf Publishing Co., 1994.",
    "Perrow, Charles. Normal Accidents. Princeton University Press, 1999.",
    "Chiles, James R. Inviting Disaster: Lessons from the Edge of Technology. "
    "HarperBusiness, 2001.",
]

REFS_PAPERS = [
    "Gruhn, Paul. “Safety Instrumented System Design: Valuable Lessons "
    "Learned.” Hydrocarbon Processing, Aug. 2000.",
    "Gruhn, Paul. “Separate Safety and Process Controls - Or Else.” InTech, "
    "Aug. 1999, pp. 60-61.",
    "Gruhn, Paul. “Accidents lead to modern safety instrumented systems.” "
    "InTech, Jan. 1999, pp. 48-51.",
]

REFS_OTHER = [
    "ASM website: http://www.asmconsortium.com",
]

KEY_POINTS_EN = [
    "Follow the steps defined in the safety design life cycle.",
    "If you can’t define it, you can’t control it.",
    "Justify and document all of your decisions (i.e., leave an auditable "
    "trail).",
    "The goal is to have an inherently safe process (i.e., one where you "
    "don’t even need an SIS).",
    "Don’t put all of your eggs in one basket (i.e., have multiple, "
    "independent safety layers).",
    "The SIS should be fail-safe and/or fault-tolerant.",
    "Analyze the problem, before you specify the solution.",
    "All systems must be periodically tested.",
    "Never leave points in bypass during normal operation!",
]

KEY_POINTS_VI = [
    "Tuân thủ các bước đã định nghĩa trong vòng đời thiết kế an toàn (safety "
    "design life cycle).",
    "Nếu bạn không định nghĩa được nó, bạn không thể kiểm soát nó. (“If you "
    "can’t define it, you can’t control it.”)",
    "Biện minh và ghi chép lại mọi quyết định (tức là để lại một vết tích có "
    "thể kiểm toán).",
    "Mục tiêu là có một quy trình vốn an toàn (tức là một quy trình mà thậm "
    "chí không cần đến SIS).",
    "Đừng bỏ tất cả trứng vào cùng một giỏ (tức là phải có nhiều lớp bảo vệ "
    "an toàn độc lập).",
    "SIS phải fail-safe và/hoặc fault-tolerant. (“The SIS should be fail-safe "
    "and/or fault-tolerant.”)",
    "Phân tích vấn đề trước khi bạn quy định giải pháp.",
    "Tất cả các hệ thống phải được thử nghiệm định kỳ.",
    "Không bao giờ để các điểm đo ở chế độ bypass trong vận hành bình "
    "thường! (“Never leave points in bypass during normal operation!”)",
]

RULES_EN = [
    "Maximize diagnostics. (This is the most critical factor in safety "
    "performance.)",
    "Any indication is better than none (e.g., transmitters have advantages "
    "over switches, systems should provide indications even when signals are "
    "in bypass, etc.).",
    "Minimize potential common cause problems.",
    "General purpose PLCs are not suitable for use beyond SIL 1.",
    "When possible, use independently approved and/or certified "
    "components/systems (e.g., FM, TÜV, etc.).",
]

RULES_VI = [
    "Tối đa hóa chẩn đoán (diagnostics). (Đây là yếu tố quan trọng nhất đối "
    "với hiệu năng an toàn.)",
    "Bất kỳ chỉ thị nào cũng tốt hơn là không có (Any indication is better "
    "than none) — ví dụ, bộ phát có ưu điểm hơn công tắc, hệ thống nên cung "
    "cấp chỉ thị ngay cả khi tín hiệu đang ở chế độ bypass, v.v.",
    "Giảm thiểu các vấn đề tiềm ẩn do nguyên nhân chung (common cause).",
    "PLC đa dụng (General purpose PLCs) không phù hợp để dùng vượt quá SIL 1.",
    "Khi có thể, hãy dùng linh kiện/hệ thống được phê duyệt và/hoặc chứng "
    "nhận độc lập (ví dụ FM, TÜV, v.v.).",
]


def body_vi():
    b = []

    b.append(h4("20.5 Quản lý tình huống bất thường",
                "20.5 Abnormal Situation Management"))
    b.append(p("Một chủ đề con trong an toàn nhà máy quá trình là xử lý các "
               "tình huống bất thường. Phần này của chủ đề đề cập đến những gì "
               "nhà máy làm khi điều kiện vận hành đi ra ngoài vùng bình "
               "thường."))
    b.append(p("Liên minh Quản lý Tình huống Bất thường® (Abnormal Situation "
               "Management®, viết tắt là ASM®) (cụm từ này là nhãn hiệu đã "
               "đăng ký tại Hoa Kỳ của Honeywell, Inc.) là một liên minh "
               "nghiên cứu và phát triển gồm 11 công ty và trường đại học, "
               "quan tâm đến những ảnh hưởng tiêu cực của các sự cố trong nhà "
               "máy công nghiệp."))
    b.append(p("Liên minh tập hợp 11 công ty và trường đại học đó quanh một "
               "mối quan tâm chung: những ảnh hưởng tiêu cực mà sự cố trong "
               "nhà máy công nghiệp có thể gây ra."))
    b.append(p("Nhóm được thành lập vào đầu những năm 1990 như một hệ quả "
               "của nỗ lực xác định các cải tiến đối với công nghệ hệ thống "
               "báo động DCS (distributed control system — hệ thống điều "
               "khiển phân tán)."))
    b.append(p("Nói cách khác, nguồn gốc của liên minh nằm ở hệ thống báo "
               "động của các hệ thống điều khiển phân tán."))
    b.append(p("Mục tiêu của nhóm là xác định các vấn đề mà vận hành nhà máy "
               "công nghiệp phải đối mặt trong điều kiện bất thường, và "
               "phát triển các giải pháp."))
    b.append(p("Các sản phẩm đầu ra của nhóm gồm sản phẩm và dịch vụ, hướng "
               "dẫn và các tài liệu khác, cùng các hội thảo chia sẻ thông "
               "tin."))
    b.append(p("Những sản phẩm đầu ra này cho thấy cách liên minh chuyển từ "
               "phát hiện sang thực hành: sản phẩm và dịch vụ, hướng dẫn và "
               "tài liệu, cùng các hội thảo nơi các thành viên chia sẻ thông "
               "tin."))
    b.append(p("Các tình huống bất thường được quản lý bằng phòng ngừa, phát "
               "hiện sớm và giảm thiểu."))
    b.append(p("Mục đích là giảm các lần dừng máy ngoài kế hoạch và sự biến "
               "động của quá trình có thể làm giảm lợi nhuận và đặt người "
               "lao động trong nhà máy cùng cư dân địa phương vào tình trạng "
               "rủi ro."))
    b.append(p("Tầm nhìn của liên minh ASM là trao quyền và giúp các tổ chức "
               "quản lý nhà máy một cách chủ động nhằm tối đa hóa an toàn và "
               "giảm thiểu tác động đến môi trường, đồng thời cho phép các "
               "quá trình được đẩy đến giới hạn tối ưu."))
    b.append(p("Liên minh tiến hành nghiên cứu để phát triển và nâng cao "
               "kiến thức tập thể của các thành viên."))
    b.append(p("Liên minh cũng chỉ đạo việc phát triển các công cụ, thực "
               "hành tốt nhất và dịch vụ giúp chuyển kiến thức ASM thành "
               "thực hành."))
    b.append(p("Liên minh thực hiện sứ mệnh của mình thông qua ba chương "
               "trình: nghiên cứu, phát triển và truyền thông."))
    b.append(p("Chương trình nghiên cứu tiến hành các cuộc điều tra và chia "
               "sẻ kinh nghiệm về các yếu tố góp phần giảm thành công các "
               "tình huống bất thường."))
    b.append(p("Chương trình phát triển nắm bắt kiến thức được thể hiện "
               "trong và được phát triển bởi liên minh, rồi trả lại cho "
               "khách hàng dưới dạng sản phẩm và dịch vụ."))
    b.append(p("Chương trình truyền thông phổ biến thông tin trong nội bộ "
               "thành viên liên minh nhằm nâng cao hiểu biết và sử dụng các "
               "thực hành ASM hiệu quả."))
    b.append(p("Cùng nhau, ba chương trình tạo thành một vòng lặp: nghiên "
               "cứu tạo ra và nâng cao kiến thức, phát triển biến kiến thức "
               "đó thành sản phẩm và dịch vụ, còn truyền thông chuyển nó tới "
               "các thành viên."))

    b.append(h4("20.6 Những điểm chính", "20.6 Key Points"))
    b.append(p("Các điểm sau gom lại một cách ngắn gọn những thực hành được "
               "nhấn mạnh xuyên suốt chủ đề này."))
    b.append(ul(KEY_POINTS_VI))
    b.append(p("Mỗi điểm là lời nhắc nhở về một quyết định cần được biện "
               "minh và ghi chép lại khi công việc tiến triển trong vòng đời "
               "thiết kế an toàn."))

    b.append(h4("20.7 Các quy tắc kinh nghiệm", "20.7 Rules of Thumb"))
    b.append(p("Các quy tắc kinh nghiệm dưới đây chuyển những khuyến nghị "
               "hệ thống chung đã thảo luận trước đó thành hướng dẫn thực tế "
               "cho việc thiết kế và lựa chọn thiết bị."))
    b.append(ul(RULES_VI))
    b.append(p("Chúng vốn ngắn gọn và, giống như các điểm chính, được dùng "
               "cùng nhau chứ không nên áp dụng riêng lẻ từng lúc."))

    b.append(h4("20.8 Tài liệu tham khảo", "20.8 References"))
    b.append(p("Tài liệu tham khảo được chia thành bốn nhóm: tiêu chuẩn và "
               "báo cáo kỹ thuật, sách, bài báo, và các nguồn khác."))

    b.append(h4("20.8.1 Tiêu chuẩn, hướng dẫn, thực hành đề xuất, báo cáo "
                "kỹ thuật:",
                "20.8.1 Standards, Guidelines, Recommended Practices, "
                "Technical Reports:"))
    b.append(refs(REFS_STANDARDS))

    b.append(h4("20.8.2 Sách:", "20.8.2 Books:"))
    b.append(refs(REFS_BOOKS))

    b.append(h4("20.8.3 Bài báo:", "20.8.3 Papers:"))
    b.append(refs(REFS_PAPERS))

    b.append(h4("20.8.4 Khác:", "20.8.4 Other:"))
    b.append(refs(REFS_OTHER))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("20.5 Abnormal Situation Management"))
    b.append(p("One subtopic of process plant safety is the handling of "
               "abnormal situations. This part of the subject is concerned "
               "with what a plant does when conditions depart from the normal "
               "operating envelope."))
    b.append(p("The Abnormal Situation Management® (ASM®) Consortium (the "
               "phrases are U.S. registered trademarks of Honeywell, Inc.) is "
               "a research and development consortium of 11 companies and "
               "universities concerned about the negative effects of "
               "industrial plant incidents."))
    b.append(p("The consortium brings those 11 companies and universities "
               "together around a single concern: the negative effects that "
               "incidents in industrial plants can have."))
    b.append(p("The group was established in the early 1990s as an outgrowth "
               "of an effort to define improvements to DCS (distributed "
               "control system) alarm system technologies."))
    b.append(p("In other words, the roots of the consortium lie in the alarm "
               "systems of distributed control systems."))
    b.append(p("The aim of the group is to identify problems facing "
               "industrial plant operations during abnormal conditions, and "
               "to develop solutions."))
    b.append(p("The deliverables of the group consist of products and "
               "services, guidelines and other documents, and "
               "information-sharing workshops."))
    b.append(p("Those deliverables show how the consortium intends to move "
               "from findings to practice: products and services, guidelines "
               "and documents, and workshops in which members share "
               "information."))
    b.append(p("Abnormal situations are managed by prevention, early "
               "detection, and mitigation."))
    b.append(p("The intent is to reduce unplanned outages and process "
               "variability that may reduce profits and place plant "
               "employees and local residents at risk."))
    b.append(p("The vision of the ASM consortium is to empower and enable "
               "organizations to proactively manage their plants to maximize "
               "safety and minimize environmental impact, while allowing the "
               "processes to be pushed to their optimal limits."))
    b.append(p("The consortium conducts research that develops and advances "
               "the collective knowledge of its members."))
    b.append(p("It also directs the development of tools, best practices, and "
               "services that facilitate the conversion of ASM knowledge "
               "into practice."))
    b.append(p("The consortium achieves its mission with three programs: "
               "research, development, and communications."))
    b.append(p("The research program conducts investigations and shares "
               "experiences on factors contributing to the successful "
               "reduction of abnormal situations."))
    b.append(p("The development program captures the knowledge represented "
               "in, and developed by, the consortium and returns it to "
               "customers in the form of products and services."))
    b.append(p("The communication program disseminates the information "
               "within the consortium membership to enhance the "
               "understanding and use of effective ASM practices."))
    b.append(p("Together, the three programs form a loop: research creates "
               "and advances knowledge, development turns it into products "
               "and services, and communications carry it to the members."))

    b.append(h4("20.6 Key Points"))
    b.append(p("The following points collect, in compact form, the practices "
               "emphasized throughout this topic."))
    b.append(ul(KEY_POINTS_EN))
    b.append(p("Each point is a reminder of a decision that must be justified "
               "and recorded as the work proceeds through the safety design "
               "life cycle."))

    b.append(h4("20.7 Rules of Thumb"))
    b.append(p("The rules of thumb below turn the general system "
               "recommendations discussed earlier into practical guidance "
               "for design and equipment selection."))
    b.append(ul(RULES_EN))
    b.append(p("They are short by design, and like the key points they are "
               "meant to be applied together rather than one at a time."))

    b.append(h4("20.8 References"))
    b.append(p("The references are grouped into four lists: standards and "
               "technical reports, books, papers, and other sources."))

    b.append(h4("20.8.1 Standards, Guidelines, Recommended Practices, "
                "Technical Reports:"))
    b.append(refs(REFS_STANDARDS))

    b.append(h4("20.8.2 Books:"))
    b.append(refs(REFS_BOOKS))

    b.append(h4("20.8.3 Papers:"))
    b.append(refs(REFS_PAPERS))

    b.append(h4("20.8.4 Other:"))
    b.append(refs(REFS_OTHER))

    return "".join(b)
