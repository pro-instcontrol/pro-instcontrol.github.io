# -*- coding: utf-8 -*-
"""ABOK Unit 36 — writer D: 36.5 Project Management Techniques through 36.6
References (printed pp.470-472 / PDF pp.455-457).

Covers 36.5, 36.5.1, 36.5.2 and 36.6 with four h4 headings, Figure 36-6
after the seven status-assessment metric bullets, and five references.
The shell owns the author bio that follows the reference list.
"""
from abok_common import h4, p, ul, note, refs, fig
import abokfig36b as F


def body_vi():
    b = []

    b.append(h4("36.5 Các kỹ thuật quản lý dự án",
                "36.5 Project Management Techniques"))

    b.append(h4("36.5.1 Đánh giá trạng thái dự án",
                "36.5.1 Assessing Project Status"))
    b.append(p("Dữ liệu cập nhật trạng thái dự án đã thu thập tại Mục 36.4.4 có thể được người "
               "quản lý dự án dùng để phát triển thêm dữ liệu giúp dự báo khả năng thành công "
               "của dự án (Xem Hình 36-6). Một số thông tin bổ sung cần thiết sẽ là:"))
    b.append(ul([
        "Giờ kiếm được = Estimated percent complete X budgeted man hours.",
        "Giờ thực tế: Số giờ thực sự đã chi đến nay, theo báo cáo của hệ thống bảng chấm công.",
        "Ước tính để hoàn thành (ETC): Do nhóm thiết kế nhập để phản ánh khối lượng công việc "
        "còn lại.",
        "Ước tính khi hoàn thành (EAC) = Manhrs actual + manhrs ETC; Cho biết số manhrs cuối "
        "cùng dự kiến.",
        "Phần trăm hoàn thành biểu kiến = Manhrs actual/allocated manhrs; đo thực tế so với "
        "kỳ vọng ban đầu.",
        "Phần trăm hoàn thành thực tế = Manhrs actual/manhrs EAC; đo thực tế so với kỳ vọng "
        "cuối cùng.",
        "Xếp hạng hiệu suất = Actual percent complete/apparent percent complete.",
    ]))
    b.append(fig(6, F.fig_f3606()))
    b.append(p("Hãy lưu ý sự khác biệt giữa các tỉ lệ hoàn thành ước tính, biểu kiến và thực tế. "
               "Trong trường hợp của WBS-T01-2, nhóm thiết kế nghĩ rằng họ đã hoàn thành 95% "
               "(ước tính). Nhưng họ đã vượt ngân sách ban đầu 60% (biểu kiến), và lẽ ra phải "
               "hoàn thành từ lâu. Từ quan điểm của EAC — con số thực sự quan trọng — họ thực "
               "sự chỉ ở mức 83% (thực tế)."))

    b.append(h4("36.5.2 Quản lý thay đổi (MOC)",
                "36.5.2 Management of Change (MOC)"))
    b.append(p("Mọi dự án, bất kể loại hợp đồng, đều có cả hai tập kỳ vọng ngầm định và rõ ràng "
               "(implicit and explicit). Điều này là vì không thể quy định hết mọi hoàn cảnh có "
               "thể có trong một hợp đồng. Các thông số dự án như đã nêu trong hợp đồng (kỳ vọng "
               "rõ ràng) có thể được đáp ứng, nhưng dự án vẫn có thể thất bại do các mối quan hệ "
               "kém, hiểu lầm, nhận thức sai lệch và tương tự (kỳ vọng ngầm định)."))
    b.append(p("Nhớ lại Tam giác thành công (Hình 36-1), người mua tập trung vào chất lượng và "
               "chi phí; người bán tập trung vào chất lượng và lợi nhuận. Ít dự án nào bắt đầu "
               "được nếu một trong hai bên biết rằng tam giác đó quá nhỏ hoặc không tồn tại. "
               "Tuy nhiên, các dự án vẫn thất bại. Vì vậy, trong những trường hợp đó phải có sự "
               "không khớp giữa những gì được suy đoán lúc ban đầu và những gì được biết lúc "
               "cuối cùng."))
    b.append(p("Chìa khóa của điều bí ẩn này là khả năng quản lý thay đổi của cả hai bên. Loại "
               "hợp đồng có ảnh hưởng đến lượng công sức đầu tư vào quy trình MOC, nhưng MOC "
               "cần được giải quyết bằng một cách nào đó trên phạm vi rộng. Thực tế, ngay trong "
               "trường hợp ôn hòa nhất của hợp đồng cost-plus, người mua vẫn có kỳ vọng về giá "
               "cuối cùng. Nếu phạm vi công việc được phép mở rộng không kiểm soát trong một "
               "thời gian dài, không báo giá ngân sách nào là an toàn và khả năng người mua "
               "tiếp tục hài lòng với người bán, bất kể năng lực của người bán, là rất thấp."))
    b.append(p("Vì vậy, điều quan trọng là chủ đề quản lý thay đổi (MOC) phải được thảo luận "
               "công khai và thẳng thắn ngay khi dự án khởi động. Một quy trình xử lý các thông "
               "báo thay đổi (change notices) nên được tất cả các bên phê duyệt và ghi chép đầy "
               "đủ — ngay cả đến mức sửa đổi hợp đồng nếu cần thiết."))
    b.append(p("Để quản lý thay đổi, cần thiết lập một đường cơ sở tốt. Đường cơ sở này là cơ sở "
               "thiết kế (design basis). Cơ sở thiết kế không chỉ bao gồm danh mục các sản phẩm "
               "bàn giao, mà còn cả kế hoạch thực hiện dự án (PEP). PEP bao hàm phạm vi công việc "
               "và nêu chi tiết các phương pháp cùng giả định. Mọi thành viên của nhóm dự án cần "
               "nắm rõ cơ sở thiết kế, và phải liên tục đối chiếu các công việc đang thực hiện "
               "với tài liệu đó. Khi phát hiện thay đổi, cần lập một thông báo thay đổi để "
               "chuyển qua ban quản lý xem xét và phê duyệt."))

    b.append(h4("36.6 Tài liệu tham khảo", "36.6 References"))
    b.append(refs([
        "Cockrell, Gerald W. Practical Project Management: Learning to Manage the Professional. "
        "ISA, 2001.",
        "Courter, Gini, and Annette Marquis. Mastering Microsoft® Project 2000. Sybex Books, 2000.",
        "ANSI/PMI 99-001-2004, A Guide to the Project Management Body of Knowledge. Ấn bản thứ "
        "ba. Project Management Institute, 2004.",
        "Whitt, Michael D. Successful Instrumentation and Control Systems Design. ISA, 2004.",
        "Scholtes, Peter R. The Team Handbook: How to Use Teams to Improve Quality. Joiner "
        "Associates, 1988.",
    ]))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("36.5 Project Management Techniques",
                "36.5 Project Management Techniques"))

    b.append(h4("36.5.1 Assessing Project Status",
                "36.5.1 Assessing Project Status"))
    b.append(p("The project status update data that was collected in Section 36.4.4 can be used "
               "by the project manager to develop additional data that will help forecast the "
               "likelihood of success for the project (See Figure 36-6). Some of the additional "
               "information needed will be:"))
    b.append(ul([
        "Earned hours = Estimated percent complete X budgeted man hours.",
        "Actual hours: The number of hours actually expended to date, as reported by the "
        "timesheet system.",
        "Estimate to complete (ETC): Entered by the design team to reflect the amount of work "
        "remaining.",
        "Estimate at completion (EAC) = Manhrs actual + manhrs ETC; Indicates the expected final "
        "manhrs.",
        "Apparent percent complete = Manhrs actual/allocated manhrs; measures actual vs. initial "
        "expectations.",
        "Actual percent complete = Manhrs actual/manhrs EAC; measures actual vs. final "
        "expectations.",
        "Efficiency rating = Actual percent complete/apparent percent complete.",
    ]))
    b.append(fig(6, F.fig_f3606()))
    b.append(p("Note the differences between the estimated, apparent, and actual completion "
               "percentages. In the case of WBS-T01-2, the design staff thought they were 95% "
               "complete (estimated). But, they had already exceeded the original budget by 60% "
               "(apparent), and should have been done a long time ago. From the standpoint of "
               "the EAC, the one that counts, they are really at 83% (actual)."))

    b.append(h4("36.5.2 Management of Change (MOC)",
                "36.5.2 Management of Change (MOC)"))
    b.append(p("Every project, regardless of the type of contract, has both implicit and "
               "explicit sets of expectations. This is because it is impossible to spell out "
               "every permutation in a contract. Project parameters as noted in the contract "
               "(explicit expectations) can be met, and yet the project can still fail due to "
               "poor relationships, misunderstandings, bad perceptions, and the like (implicit "
               "expectations)."))
    b.append(p("Thinking back to the Success Triangle (Figure 36-1), the buyer’s focus is on "
               "quality and cost; the seller’s focus is on quality and profit. Few projects get "
               "off the ground if either party knows that the triangle is either too small, or "
               "non-existent. However, projects still fail. So, in those cases there must be a "
               "disconnect between what is suspected at the beginning, and what is known at the "
               "end."))
    b.append(p("The key to this mystery is both parties’ ability to manage change. The type of "
               "contract has a bearing on the amount of energy that is put into the MOC process, "
               "but MOC needs to be addressed in some fashion across the board. In fact, in the "
               "most benign case of the cost-plus contract, the buyer still has an expectation "
               "of ultimate price. If the scope of work is allowed to expand unchecked over a "
               "long period of time, no budgetary quote is safe and the likelihood of the "
               "buyer’s remaining happy with the seller, regardless of the seller’s abilities, "
               "is remote."))
    b.append(p("Therefore, it is important that the management of change (MOC) topic be "
               "discussed openly and frankly at the project’s inception. A procedure for "
               "processing change notices should be approved by all parties, and documented "
               "thoroughly—even to the point of amending the contract if necessary."))
    b.append(p("To manage change, a good baseline should be established. This baseline is the "
               "design basis. The design basis includes not only the list of deliverables, but "
               "also the project execution plan (PEP). The PEP incorporates the scope of work, "
               "and details methods and assumptions. Every member of the project team should be "
               "cognizant of the design basis, and should continually compare the tasks being "
               "done to that document. As changes are discovered, a change notice should be "
               "generated to be passed through the management team for review and approval."))

    b.append(h4("36.6 References", "36.6 References"))
    b.append(refs([
        "Cockrell, Gerald W. Practical Project Management: Learning to Manage the Professional. "
        "ISA, 2001.",
        "Courter, Gini, and Annette Marquis. Mastering Microsoft® Project 2000. Sybex Books, 2000.",
        "ANSI/PMI 99-001-2004, A Guide to the Project Management Body of Knowledge. Third "
        "Edition. Project Management Institute, 2004.",
        "Whitt, Michael D. Successful Instrumentation and Control Systems Design. ISA, 2004.",
        "Scholtes, Peter R. The Team Handbook: How to Use Teams to Improve Quality. Joiner "
        "Associates, 1988.",
    ]))

    return "".join(b)
