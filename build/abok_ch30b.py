# -*- coding: utf-8 -*-
"""ABOK Unit 30 - Custom Software.

Final prose module B: sections 30.4 through 30.7 (PDF pp.377-379,
printed pp.385-387), in Vietnamese and English. It owns the one-item
reference list of 30.7. The integration shell supplies the title page,
the topic highlights, modules A and B, the About the Author heading and
bio, the source note and the copyright line. Each language body has
exactly four h4 headings and the same ordered sequence of markup calls.
"""
from abok_common import h4, p, refs

REFS = [
    "W3C Web site: http://www.w3.org/TR/xhtml1/",
]


def body_vi():
    b = []

    b.append(h4("30.4 Kiểm soát phiên bản", "30.4 Revision Control"))
    b.append(p("Lập trình đã cải thiện rất nhiều trong những năm qua, nhưng "
               "vẫn là một công việc phức tạp. Viết ra những chương trình "
               "hoàn hảo rất khó, và ngay cả những chương trình hoàn hảo "
               "cũng phải thay đổi khi quá trình sản xuất không ngừng thay "
               "đổi. Điều này đòi hỏi các chương trình phải được sửa đổi "
               "thường xuyên để phản ánh đúng yêu cầu thực tế và để sửa "
               "lỗi cả trong mã lẫn trong thiết kế, dù lỗi do đặc tả không "
               "đúng hay do cách triển khai chương trình. Để chắc chắn rằng "
               "mình đang dùng phiên bản mới nhất của một chương trình, bạn "
               "cần áp dụng quy trình kiểm soát phiên bản phù hợp. Trong các "
               "dự án lớn, nơi nhiều lập trình viên bận rộn xây dựng và thử "
               "nghiệm các mô-đun phần mềm, nên dùng phần mềm kiểm soát "
               "phiên bản để theo dõi và ghi lại các lần sửa đổi của từng "
               "mô-đun, đồng thời cho phép ban quản lý dự án báo cáo tiến độ. "
               "Tuy nhiên, trong các hệ thống tự động hóa thì việc quản lý "
               "dự án ở mức độ phức tạp như vậy vẫn chưa phổ biến."))
    b.append(p("Khía cạnh quan trọng nhất của kiểm soát phiên bản đối với "
               "bất kỳ chương trình nào là tạo ra nó với đủ tài liệu nội bộ "
               "để sau này có thể dễ hiểu và dễ bảo trì. Rất có khả năng "
               "công việc bảo trì và nâng cấp phần mềm sẽ không do chính "
               "người đã tạo ra mô-đun chương trình ban đầu thực hiện. Dù "
               "bản đặc tả thiết kế phần mềm (software design specification "
               "(SDS)) luôn nên trình bày các thuật toán và phương pháp mà "
               "chương trình sẽ dùng, các chú thích bên trong chương trình "
               "vẫn phải liên kết luồng chương trình với bản đặc tả đó. Một "
               "kỹ thuật hiệu quả là chèn trực tiếp các đoạn từ bản đặc tả "
               "thiết kế phần mềm vào phần chú thích của mã nguồn."))
    b.append(p("Một trong những lý do dùng SFC trong thiết kế các chương "
               "trình sản xuất theo lô và rời rạc là sơ đồ thu được ghi lại "
               "logic và luồng điều khiển. Khi bạn tạo các LD hoặc các "
               "mô-đun chương trình khác trong cấu trúc khối tổng thể của "
               "SFC, logic và luồng điều khiển vẫn được ghi lại rõ ràng "
               "trong dạng đồ họa dễ đọc này. Rất nên lựa chọn hệ thống tự "
               "động hóa thiên về những hệ thống cung cấp công cụ vẽ sơ đồ "
               "đồ họa SFC cho lập trình viên. Hầu hết các hệ thống điều "
               "khiển quá trình liên tục (DCS) đã hỗ trợ các công cụ xây "
               "dựng chiến lược bằng sơ đồ khối hàm đồ họa."))
    b.append(p("Lập trình viên có nhiều lựa chọn khi viết mã chương trình. "
               "Một số lựa chọn giúp chương trình chạy nhanh hơn hoặc hiệu "
               "quả hơn, trong khi số khác làm mã rõ ràng hơn cho người bảo "
               "trì. Trên các bộ vi xử lý nhanh hiện nay, hiệu suất thực thi "
               "hiệu quả hiếm khi là yêu cầu bắt buộc. Bất cứ khi nào có "
               "thể, lập trình viên nên chọn các cấu trúc lập trình giúp "
               "cách triển khai thật rõ ràng cho người sẽ bảo trì và nâng "
               "cấp trong tương lai."))
    b.append(p("Quy trình kiểm soát phiên bản nên cho phép mỗi mô-đun chương "
               "trình mang một mã phiên bản cả ở dòng chú thích đầu tiên "
               "lẫn dưới dạng chuỗi văn bản không thực thi xuất hiện ở dòng "
               "mã thứ hai của chương trình. Mã phiên bản gồm ba thành "
               "phần: một số sửa đổi cấp cao nhất chỉ thay đổi khi có thay "
               "đổi về chức năng của đặc tả, một số thứ hai thay đổi cho "
               "mỗi lần phát hành chính thức, và một mã chữ cái công tác "
               "phản ánh từng phiên bản mới đang được thử nghiệm. Như vậy "
               "“5.25.aa” sẽ phản ánh một mô-đun mã triển khai phiên bản "
               "thứ năm của đặc tả, lần phát hành thứ hai mươi lăm của "
               "mô-đun đó, và bản sửa đổi thứ hai mươi bảy đang được thử "
               "nghiệm."))

    b.append(h4("30.5 Tìm nguồn thực hiện", "30.5 Sourcing"))
    b.append(p("Ai nên viết các bản đặc tả và thực hiện công việc cấu hình "
               "và lập trình? Ngày nay, rất ít công ty người dùng có đủ nhân "
               "sự để làm các bản đặc tả thiết kế ban đầu, cấu hình hay lập "
               "trình cho hệ thống tự động hóa. Trong quá trình triển khai "
               "các dự án xây dựng mới, thường người ta giao cả cấu hình "
               "vòng điều khiển lẫn lập trình hệ thống cho các nhà cung cấp "
               "hệ thống tự động hóa chính. Điều này hiện được gọi là "
               "“outsourcing.” Điều rất quan trọng là các bản đặc tả mà "
               "những bên triển khai này làm việc theo đó phải phản ánh nhu "
               "cầu bảo trì và nâng cấp cả vòng điều khiển lẫn chương trình "
               "tự động hóa về sau bởi chính người dùng cuối, dùng các kỹ "
               "thuật đã nêu ở các đoạn trước."))
    b.append(p("Peer review là một bước cần thiết nhưng thường bị bỏ qua khi "
               "thuê ngoài bất kỳ dự án nào. Ở mỗi bước chính của thiết kế "
               "và triển khai, những người am hiểu về quá trình và hệ thống "
               "điều khiển nên xem xét các bản đặc tả, kế hoạch chi tiết, "
               "thậm chí cả mã chương trình do các nhà cung cấp dịch vụ thuê "
               "ngoài chuẩn bị. Những người thực hiện peer review đại diện "
               "cho người dùng cuối và làm việc trực tiếp cho họ, dù trong "
               "thời đại nhân sự tối thiểu này họ thường là các chuyên gia "
               "tư vấn được thuê riêng cho mục đích đó. Điều sống còn là "
               "peer review không được do chính nhà cung cấp dịch vụ thuê "
               "ngoài thực hiện, ngay cả khi họ giao cho một đơn vị "
               "“independent”."))
    b.append(p("Khi việc triển khai được giao cho các nhóm ở nước ngoài, việc "
               "dùng các đặc tả tài liệu nghiêm ngặt càng trở nên sống còn "
               "để bảo đảm khả năng bảo trì trong tương lai của các chiến "
               "lược và chương trình thu được. Việc tuân theo quy trình peer "
               "review chính thức cũng càng trở nên sống còn để bảo đảm sự "
               "phù hợp với các bản đặc tả."))

    b.append(h4("30.6 Thử nghiệm", "30.6 Testing"))
    b.append(p("Có hai tiêu chí để đánh giá một hệ thống tự động hóa:"))
    b.append(p("1. Hệ thống có tạo ra sản phẩm chế tạo với sự can thiệp tối "
               "thiểu của con người không?"))
    b.append(p("2. Hệ thống có chạy đủ nhanh để bản thân hệ thống tự động "
               "hóa không trở thành điểm nghẽn của quá trình không?"))
    b.append(p("Cơ sở cho việc thử nghiệm là bản đặc tả sản xuất được mô tả "
               "trong paragraph 30.2.1. Các hệ thống tùy biến lớn thường "
               "được thử nghiệm trong môi trường mô phỏng quá trình, nhưng "
               "hầu hết các hệ thống tự động hóa sản xuất được thử nghiệm "
               "trực tuyến (online). Trong các ngành công nghiệp quá trình "
               "chất lỏng, nhiều chức năng tự động hóa được thử nghiệm khi "
               "thiết bị chứa nước thay vì chất lỏng công nghệ, vì lý do an "
               "toàn."))
    b.append(p("Lập trình viên thường thử nghiệm phần mềm tùy biến như một "
               "phần của quy trình phát hành để chấp nhận phần mềm. Mỗi "
               "mô-đun hoặc đối tượng phần mềm phải được thử nghiệm riêng "
               "lẻ trước khi tích hợp với các mô-đun hoặc đối tượng phần "
               "mềm khác trong hệ thống tự động hóa. SDS là cơ sở cho việc "
               "thử nghiệm từng mô-đun hoặc đối tượng phần mềm. Sau khi tích "
               "hợp tất cả mô-đun và đối tượng phần mềm, toàn bộ dự án phần "
               "mềm phải được thử nghiệm theo các đặc tả thử nghiệm có "
               "trong SDS."))

    b.append(h4("30.7 Tài liệu tham khảo", "30.7 References"))
    b.append(refs(REFS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("30.4 Revision Control", "30.4 Revision Control"))
    b.append(p("Programming has greatly improved in the past several years, "
               "but it is still a complex task. Writing perfect programs is "
               "very difficult, and even perfect programs must be changed as "
               "processes keep changing. This demands that programs be "
               "revised frequently to match actual requirements, and to "
               "correct errors in both coding and in design resulting from "
               "either incorrect specifications or in the implementation of "
               "the programs. To make sure you use the most recent revision "
               "of a program, you must use proper revision control "
               "procedures. In major projects where many programmers are "
               "busy building and testing software modules, revision "
               "control software should be used to track and document "
               "revisions to each module and allow project management to "
               "report on progress. However, it is not common in automation "
               "systems to manage projects with this level of complexity."))
    b.append(p("The most important aspect of revision control for any "
               "program is to create it with enough internal documentation "
               "so that it can easily be understood and maintained later. "
               "It is highly likely that software maintenance and "
               "enhancement will not be done by the same person who "
               "originally creates the program module. Although the "
               "software design specification (SDS) should always present "
               "the algorithms and methods to be used by the program, "
               "internal program comments must link the program flow to "
               "that specification. A successful technique is to actually "
               "embed paragraphs from the software design specification "
               "into comments of the source program."))
    b.append(p("One of the reasons for using SFC in the design of batch and "
               "discrete manufacturing programs is that the resulting "
               "diagram documents the logic and flow of control. When you "
               "construct LDs or other program modules into the overall "
               "block structure of the SFC, the logic and flow of control "
               "remains well documented in this easy-to-read graphical "
               "format. It is strongly recommended that the choice of "
               "automation system be biased toward systems that make SFC "
               "graphical diagramming tools available to the system "
               "programmers. Most continuous process control systems (DCS) "
               "already support graphical function block diagram strategy "
               "builders."))
    b.append(p("Programmers have many choices to make in coding programs. "
               "Some choices make programs run faster or more efficiently, "
               "while other choices make the code clearer to the "
               "maintainer. Efficient execution is rarely required on "
               "today’s fast microprocessors. Whenever possible, the "
               "programmer should choose programming constructs that make "
               "the implementation very clear to the person doing "
               "maintenance and enhancement in the future."))
    b.append(p("The revision control procedures should allow each program "
               "module to carry a revision code in both the first line of "
               "comments and as a nonexecutable text string appearing as "
               "the second line of code in the program. There are three "
               "elements to the revision number: a top-level revision that "
               "changes only with a specification function change, a second "
               "number that changes for each formal release, and a working "
               "letter code reflecting each new version being tested. Thus "
               "“5.25.aa” will reflect a code module implementing the fifth "
               "version of the specification, the twenty-fifth release of "
               "that module, and the twenty-seventh revision being tested."))

    b.append(h4("30.5 Sourcing", "30.5 Sourcing"))
    b.append(p("Who should write the specifications and do the actual "
               "configuration and programming work? Today, very few user "
               "companies have sufficient staff to do the original design "
               "specifications, configuration, or programming for automation "
               "systems. During the implementation of new construction "
               "projects, it is common to assign both control loop "
               "configuration and system programming to the suppliers of "
               "the major automation systems. This is now called "
               "“outsourcing.” It is very important that the specifications "
               "against which these implementers work reflect the need to "
               "maintain and enhance both the control loops and automation "
               "programs by the end user in the future using the techniques "
               "mentioned in the previous paragraphs."))
    b.append(p("Peer review is a necessary and frequently overlooked step in "
               "outsourcing any project. At each major step of the design "
               "and implementation, people knowledgeable about the process "
               "and the control system should review the specifications, "
               "detailed plans, and even the program code prepared by the "
               "outsource suppliers. Persons doing the peer review represent "
               "the end users, and work directly for them, although they "
               "are frequently consultants hired for this purpose in these "
               "days of minimal staffing. It is vital that peer review not "
               "be undertaken by the outsource supplier, even if assigned "
               "to an “independent” unit."))
    b.append(p("When implementation is assigned to offshore groups, it is "
               "even more vital to use strict documentation specifications "
               "to assure the future maintainability of the resulting "
               "strategies and programs. It is also even more vital to "
               "follow formal peer review procedures to assure conformance "
               "to the specifications."))

    b.append(h4("30.6 Testing", "30.6 Testing"))
    b.append(p("There are two criteria for evaluating an automation system:"))
    b.append(p("1. Does it produce the manufactured product with minimal "
               "human involvement?"))
    b.append(p("2. Does it work fast enough that the automation system "
               "itself is not a process bottleneck?"))
    b.append(p("The basis for testing is the manufacturing specification "
               "described in paragraph 30.2.1. Large custom systems are "
               "often tested in a process simulation environment, but most "
               "manufacturing automation systems are tested online. In the "
               "fluid process industries many of the automation functions "
               "are tested with the equipment filled with water rather than "
               "the process fluids for safety purposes."))
    b.append(p("The programmer usually tests custom software as part of the "
               "release procedures for software acceptance. Each software "
               "module or object must be individually tested prior to "
               "integration with other software modules or objects in the "
               "automation system. The SDS is the basis for the testing of "
               "each software module or object. After integrating all "
               "software modules and objects, the entire software project "
               "must be tested using the test specifications contained in "
               "the SDS."))

    b.append(h4("30.7 References", "30.7 References"))
    b.append(refs(REFS))

    return "".join(b)
