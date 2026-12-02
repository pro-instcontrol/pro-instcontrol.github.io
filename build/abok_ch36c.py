# -*- coding: utf-8 -*-
"""ABOK Unit 36 — Topic 36, Project Management and Execution, module C.

Sections 36.4 Project Management Tools through 36.4.4 The Status Report
(printed pp.467-470 / PDF pp.452-455). The prose ends just before 36.5
Project Management Techniques, which belongs to module D. Figure 36-5 comes
from abokfig36b; footnote 7 is defined where its marker appears.
"""
from abok_common import h4, p, ul, note, fig
import abokfig36b as F


def body_vi():
    b = []

    b.append(h4("36.4 Các công cụ quản lý dự án",
                "36.4 Project Management Tools"))
    b.append(p("Một dự án được lên kế hoạch tốt và quản lý tốt là dự án đã "
               "được tạo cơ hội để thành công. Một bộ công cụ đã được phát "
               "triển để giúp đội ngũ dự án đi đúng hướng. Nếu được xây "
               "dựng và sử dụng đúng cách, các công cụ này sẽ giúp xác định "
               "các nhiệm vụ cần thực hiện, tạo điều kiện báo cáo tiến độ "
               "chính xác và cung cấp cảnh báo sớm về các trường hợp vượt "
               "chi phí và/hoặc xung đột tiến độ tiềm ẩn. Các công cụ này "
               "bao gồm phạm vi công việc, bản ước tính của dự án, tiến độ "
               "của dự án và các báo cáo khác nhau của dự án."))

    b.append(h4("36.4.1 Phạm vi công việc (SOW)",
                "36.4.1 The Scope of Work (SOW)"))
    b.append(p("Phạm vi công việc đơn giản là mô tả các nhiệm vụ cần được "
               "hoàn thành để đạt được kết quả mong muốn. Đây là kết quả "
               "của một chu trình điều tra nhằm loại bỏ hoặc giảm số lượng "
               "giả định cần được đưa ra sau này. Vì vậy, SOW nên liệt kê "
               "từng nhiệm vụ chính cho mỗi khu vực quy trình thuộc phạm "
               "vi của dự án. Sau đó, mỗi nhiệm vụ nên được đánh giá từ "
               "góc độ của từng chuyên ngành. Tất cả các phát biểu thực "
               "hiện nên bắt đầu bằng động từ để truyền tải loại công "
               "việc đang được thực hiện."))
    b.append(p("Mỗi nhiệm vụ nên có một số duy nhất gọi là số cấu trúc "
               "phân rã công việc (WBS). Ước tính và chi phí vật liệu sẽ "
               "được suy ra cho hạng mục này và được lưu trữ như một phần "
               "của phạm vi công việc."))

    b.append(h4("36.4.2 Ước tính", "36.4.2 The Estimate"))
    b.append(p("Ước tính là một công cụ chưa được sử dụng đúng mức của "
               "người quản lý dự án. Quá thường xuyên, một dự án được ước "
               "tính bằng một bộ tiêu chí không liên quan đến cách dự án "
               "sẽ được thực hiện, tạo ra một tài liệu vô dụng chỉ phục vụ "
               "việc đưa ra mức giá. Mức giá đưa ra có thể chính xác, "
               "nhưng đã mất đi một cơ hội để cung cấp cấu trúc có ý nghĩa "
               "cho dự án. Cách tốt hơn là xây dựng bản ước tính được định "
               "dạng để phản ánh kế hoạch thực hiện trong phạm vi công "
               "việc."))
    b.append(p("Mối quan hệ giữa bản ước tính và phạm vi công việc tạo ra "
               "một vùng thành công có thể đủ rộng hoặc quá chặt. Phạm vi "
               "và tiến độ xác định “cơ chế” của dự án. Bản ước tính xác "
               "định “vật lý” của tình huống, thiết lập các giới hạn ảnh "
               "hưởng đến cách dự án sẽ được thực hiện. Các thước đo vật "
               "lý này là công cụ chính của người quản lý dự án khi theo "
               "dõi dự án ở cấp chiến lược và của người giám sát thiết kế "
               "quản lý công việc ở cấp chiến thuật. Phạm vi công việc "
               "xác định công việc cần thực hiện. Ước tính chi phí vật "
               "liệu và ước tính chi phí nhân công xác định các thông số "
               "mà công việc sẽ được thực hiện trong đó."))
    b.append(p("Có ba loại ước tính chính: ngân sách, đấu thầu và xác "
               "định. Sau đây là mô tả ngắn gọn về từng loại:"))
    b.append(ul([
        "Ước tính chi phí và nhân công theo ngân sách được lập bởi một "
        "nhóm am hiểu địa điểm và quy trình. Nhóm này có thể thực hiện "
        "hoặc không thực hiện phần còn lại của dự án. Mục đích của loại "
        "ước tính này chủ yếu là để có được nguồn vốn ban đầu. Nó thường "
        "được thực hiện nhanh và thô và được kỳ vọng là khá không chính "
        "xác. Trên thực tế, sai số ±30% là chấp nhận được cho loại ước "
        "tính này. Trước bản ước tính này, một phạm vi công việc chính "
        "thức có thể chưa được lập và, rất có thể, đặc tả dự án chưa "
        "được hoàn tất. Loại ước tính này thường không được khách hàng "
        "cấp vốn, hoặc ít nhất là cấp chưa đủ.",
        "Ước tính chi phí vật liệu và nhân công cho chào thầu được lập "
        "bởi các bên thiết kế khác nhau đang cạnh tranh để giành lấy "
        "công việc. Một lần nữa, ước tính này thường không được khách "
        "hàng cấp vốn.",
        "Ước tính chi phí vật liệu và nhân công xác định được lập bởi "
        "công ty thiết kế đã được trao hợp đồng dựa trên chào thầu của "
        "họ. Khách hàng thường đưa điều này vào như một phần của dự án, "
        "vì vậy có thể là được cấp vốn đầy đủ. Sau khi hợp đồng đã được "
        "trao và các vấn đề về thỏa thuận bảo mật đã được giải quyết, "
        "nhà thầu thiết kế được cấp toàn quyền truy cập thông tin do "
        "khách hàng phát triển trong quá trình đánh giá nội bộ. Sau đó, "
        "công ty thiết kế thực hiện một số nghiên cứu để xác nhận các "
        "giả định cơ bản và phát triển phạm vi công việc được hoàn tất. "
        "Thông tin này đôi khi làm thay đổi đáng kể bức tranh, và nhà "
        "thầu thiết kế được trao cơ hội điều chỉnh ước tính và tiến độ "
        "theo thông tin mới. Tất nhiên, quá trình ước tính lại này được "
        "bỏ qua nếu đã công bố đầy đủ thông tin trong quá trình chào "
        "thầu. Trong trường hợp đó, ước tính chào thầu trở thành ước "
        "tính xác định.",
    ]))
    b.append(p("Bản ước tính trở thành tài liệu cơ sở cho quản lý dự án, "
               "cung cấp thước đo mà hiệu suất cuối cùng sẽ được đánh "
               "giá. Nó dựa trên phạm vi công việc và nên phản ánh phạm "
               "vi công việc trên cơ sở từng nhiệm vụ, bất cứ khi nào có "
               "thể. Nhiều công cụ ước tính có sẵn. Bất kể chọn công cụ "
               "nào, bạn nên có khả năng tạo ra các bản ước tính:"))
    b.append(ul([
        "chính xác, bằng cách xác định từng nhiệm vụ liên quan đến phạm "
        "vi công việc rồi định lượng nhân công và chi phí để thực hiện "
        "nhiệm vụ đó.",
        "kịp thời, bằng cách có khả năng lặp lại.",
        "có thể kiểm chứng, bằng cách thêm tham chiếu, ghi chú và phần "
        "giải thích mở rộng, và bằng cách để các phép tính có thể được "
        "xem xét chi tiết.",
        "có ý nghĩa, bằng cách liên kết tất cả các sản phẩm bàn giao với "
        "dữ liệu cứng.",
        "linh hoạt, bằng cách dễ dàng sửa đổi để phù hợp với các kịch "
        "bản “giả sử gì nếu”.",
    ]))

    b.append(h4("36.4.3 Tiến độ thiết kế", "36.4.3 The Design Schedule"))
    b.append(p("Có thể lập tiến độ từ bản ước tính của dự án, miễn là bản "
               "ước tính có đủ chi tiết và hướng theo nhiệm vụ. Mỗi nhiệm "
               "vụ nên được gán một mã WBS duy nhất. Các mối quan hệ liên "
               "kết nên được xác định và phân tích. Trong hầu hết các "
               "trường hợp, các mối quan hệ này có thể được định nghĩa "
               "như sau:"))
    b.append(ul([
        "Start-to-start: Nhiệm vụ B không thể bắt đầu cho đến khi nhiệm "
        "vụ A bắt đầu. Mối quan hệ này được sử dụng khi một yếu tố kích "
        "hoạt bên ngoài khởi đầu một chuỗi sự kiện theo tiến độ. Ví dụ, "
        "việc nhận được một lô hàng vật liệu cụ thể có thể kích hoạt "
        "đồng thời nhiều nhiệm vụ.",
        "Finish-to-start: Nhiệm vụ B không thể bắt đầu cho đến khi nhiệm "
        "vụ A kết thúc.",
        "Start-to-finish: Nhiệm vụ A không thể kết thúc cho đến khi nhiệm "
        "vụ B bắt đầu.",
        "Finish-to-finish: Nhiệm vụ B không thể kết thúc cho đến khi nhiệm "
        "vụ A kết thúc.",
    ]))
    b.append(p("Sau khi các mối quan hệ đã được xác định và nguồn lực đã "
               "được phân bổ cho từng nhiệm vụ, thời hạn tổng thể của dự "
               "án có thể được ước tính. Khách hàng có thể đã có sẵn một "
               "khung thời gian trong tâm trí, điều này ràng buộc tiến độ "
               "theo một tập hợp mốc cụ thể.<sup>7</sup> Khi tiến độ được "
               "so sánh với dòng thời gian này, nguồn lực có thể cần được "
               "điều chỉnh để kéo dài hoặc rút ngắn tiến độ."))
    b.append(note("<b>7.</b> Milestone – Một hạng mục tiến độ được gắn với "
                  "một ngày cụ thể. Các hạng mục này thường đại diện cho "
                  "các điểm mục tiêu trong quá trình kỹ thuật, chẳng hạn "
                  "như “phát hành bản vẽ”."))

    b.append(h4("36.4.4 Báo cáo trạng thái",
                "36.4.4 The Status Report"))
    b.append(p("Theo định kỳ, đội thiết kế sẽ được yêu cầu cung cấp một "
               "số phản hồi về trạng thái thực hiện của họ. Phản hồi này "
               "sẽ trả lời các câu hỏi như sau: Bạn có bắt đầu dự án đúng "
               "giờ không? Bạn đã tiến được bao xa? Bạn đã bắt đầu những "
               "nhiệm vụ nào và khi nào bạn bắt đầu chúng? Bạn có kết "
               "thúc dự án đúng giờ và trong ngân sách không?"))
    b.append(p("Sử dụng tiến độ mốc WBS là một cách để chia nhỏ số giờ "
               "công và/hoặc chi phí hiện có. Điều này thực sự chia ngân "
               "sách thành các phần nhỏ hơn, dễ quản lý hơn, có thể báo "
               "cáo riêng lẻ. Dữ liệu nên được thu thập cho từng nhiệm vụ "
               "(hạng mục WBS) và sau đó được đưa ngược lại vào tiến độ "
               "tổng thể của dự án bởi PM. Báo cáo trạng thái thường bao "
               "gồm việc cập nhật các thông số sau:"))
    b.append(ul([
        "Ngày bắt đầu.",
        "Ngày kết thúc.",
        "Phần trăm hoàn thành.",
        "Ước tính giờ công còn lại để hoàn thành (Manhrs ETC).",
    ]))
    b.append(p("Hình 36-5 cho thấy một mẫu thu thập dữ liệu trạng thái có "
               "10 nhóm WBS. Mỗi nhóm được chia nhỏ bằng sáu nhiệm vụ con, "
               "trong trường hợp này tương ứng với sáu giai đoạn của một "
               "dự án (Mô hình CAP), đã được thảo luận trước đó. Trong 10 "
               "nhóm, chỉ WBS-T01 và WBS-T02 đã được bắt đầu. WBS-T01 bao "
               "phủ khu vực Dỡ hàng toa xe của kế hoạch, và có 250 giờ "
               "công được phân bổ. Lý tưởng nhất là bản ước tính đã được "
               "lập theo định dạng này, với mỗi nhiệm vụ con được ước "
               "tính theo giá trị riêng của nó, và các giờ công được cộng "
               "dồn vào nhiệm vụ chính bằng 250. Trọng số nhiệm vụ con "
               "phải bằng 100%."))
    b.append(p("Tổng giờ công, trọng số nhiệm vụ con và các giá trị giờ "
               "công của nhiệm vụ con đã được nạp vào lúc bắt đầu dự án, "
               "tạo thành dữ liệu cơ sở mà tất cả các cập nhật được so "
               "sánh. Dữ liệu cần cập nhật là các ngày trên dòng thời gian "
               "dự án và Manhrs ETC. Nhóm lập tiến độ đưa thông tin ngày "
               "tháng ngược lại vào tiến độ, và người quản lý dự án đưa "
               "dữ liệu giờ công ngược lại vào ngân sách để phân tích (sẽ "
               "được thảo luận sau). Lưu ý rằng ETC của WBS-T01 cho thấy "
               "188 giờ công còn lại để hoàn thành, với 250 giờ có sẵn. "
               "Từ điều này, có thể suy ra rằng đội thiết kế đã hoàn "
               "thành 188/250 = 75%. Điều này là không đúng, như chúng ta "
               "sẽ thấy."))
    b.append(fig(5, F.fig_f3605()))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("36.4 Project Management Tools",
                "36.4 Project Management Tools"))
    b.append(p("A well-conceived, well-managed project is one that has "
               "been given a chance to succeed. A set of tools have been "
               "developed to help the project team stay on track. If "
               "properly developed and used, these tools will help define "
               "the tasks to be performed, facilitate accurate progress "
               "reporting, and provide early warning of potential cost "
               "overruns and/or scheduling conflicts. These tools include "
               "the scope of work, the project estimate, the project "
               "schedule, and various project reports."))

    b.append(h4("36.4.1 The Scope of Work (SOW)",
                "36.4.1 The Scope of Work (SOW)"))
    b.append(p("A scope of work is simply a description of tasks that need "
               "to be accomplished to achieve the desired end. It is the "
               "result of a cycle of investigation intended to eliminate "
               "or reduce the number of assumptions that need to be made "
               "later. Thus, an SOW should list each major task for each "
               "process area that falls under the scope of the project. "
               "Each task should then be evaluated from the perspective "
               "of each discipline. All execution statements should begin "
               "with verbs to convey the type of work being done."))
    b.append(p("Each task should have a unique number called a work "
               "breakdown structure (WBS) number. An estimate and material "
               "cost will be derived for this item and stored as part of "
               "the scope of work."))

    b.append(h4("36.4.2 The Estimate", "36.4.2 The Estimate"))
    b.append(p("The estimate is an under-utilized tool for the project "
               "manager. All too often, a project is estimated using a set "
               "of criteria that have no bearing on how the project will "
               "be executed, yielding a throw-away document that has "
               "little or no use beyond generation of a price. The price "
               "generated might be accurate, but an opportunity has been "
               "lost to provide meaningful structure to the project. A "
               "better way is to build an estimate formatted to reflect "
               "the execution plan in the scope of work."))
    b.append(p("The relationship between the estimate and the scope of "
               "work results in a success envelope that is either big "
               "enough or too tight. Scope and schedule define the "
               "“mechanics” of the project. The estimate defines the "
               "“physics” of the situation, setting limits that affect "
               "the way in which the project will be executed. These "
               "physical measures are the primary tools of the project "
               "manager when tracking the project on the strategic level "
               "and of the design supervisor managing the work on the "
               "tactical level. The scope of work defines the work to be "
               "done. The material cost estimate and labor cost estimate "
               "define the parameters within which the work will be "
               "done."))
    b.append(p("There are three main types of estimates: budget, bid, and "
               "definitive. Following is a brief description of each:"))
    b.append(ul([
        "The budgetary cost and labor estimate is produced by a group "
        "intimate with the site and process. This group may or may not "
        "execute the remainder of the project. The purpose of this type "
        "of estimate is primarily to obtain initial funding. It is "
        "typically “quick and dirty” and is expected to be rather "
        "inaccurate. In fact, an error margin of ±30% is acceptable for "
        "this type of estimate. Prior to this estimate, a formal scope "
        "of work has probably not been done and, quite possibly, the "
        "project specification has not been finalized. This type of "
        "estimate is generally unfunded by the customer, or at least "
        "under-funded.",
        "The bid material cost and labor estimate is produced by the "
        "various engineering bidders vying for the work. Again, this "
        "estimate is typically unfunded by the customer.",
        "The definitive material cost and labor estimate is prepared by "
        "the engineering firm that was awarded the contract based on "
        "their bid. The customer typically includes this as a part of "
        "the project, so it probably is fully funded. Once the contract "
        "has been awarded and any secrecy agreement issues have been "
        "settled, the engineering contractor is given full access to the "
        "information developed by the customer during the internal "
        "evaluation process. The engineering firm then does some research "
        "to validate the basic assumptions and develops a finalized "
        "scope of work. This information sometimes alters the picture "
        "significantly, and the engineering contractor is given an "
        "opportunity to adapt the estimate and schedule to the new "
        "information. Of course, this re-estimating process is bypassed "
        "if full disclosure was made during the bid process. In that "
        "case, the bid estimate becomes the definitive estimate.",
    ]))
    b.append(p("The estimate becomes the baseline document for project "
               "management, providing a yardstick to which performance "
               "will eventually be measured. It is based on the scope of "
               "work and should reflect the work scope on a task-by-task "
               "basis, wherever possible. Many estimating tools are "
               "available. Whichever is chosen, you should be able to "
               "produce estimates that are:"))
    b.append(ul([
        "accurate, by identifying each task relating to the scope of work "
        "and then quantifying the labor and expense of its execution.",
        "timely, by being repeatable.",
        "verifiable, by adding references, notes and amplifications, and "
        "by making the calculations available for dissection.",
        "meaningful, by relating all the deliverables to hard data.",
        "adaptable, by being easy to modify to accommodate “what-if” "
        "scenarios.",
    ]))

    b.append(h4("36.4.3 The Design Schedule",
                "36.4.3 The Design Schedule"))
    b.append(p("A schedule can be built from the project estimate, "
               "provided the estimate has enough detail and is "
               "task-oriented. Each task should be given a unique WBS "
               "identifier. Linked relationships should be identified "
               "and analyzed. In most cases, these relationships may be "
               "defined as follows:"))
    b.append(ul([
        "Start-to-start: Task B can’t start until Task A starts. This "
        "relationship is used when an outside trigger initiates a scheduled "
        "chain of events. For example, receipt of a specific material "
        "shipment might trigger several tasks at the same time.",
        "Finish-to-start: Task B can’t start until Task A finishes.",
        "Start-to-finish: Task A can’t finish until Task B starts.",
        "Finish-to-finish: Task B can’t finish until Task A finishes.",
    ]))
    b.append(p("After the relationships are defined and the resources have "
               "been assigned to each task, the overall project duration "
               "may be estimated. The customer may have a time frame in "
               "mind already, which constrains the schedule to a "
               "particular set of milestones.<sup>7</sup> When the "
               "schedule is compared to this time line, resources may "
               "need to be modified to lengthen or shorten the schedule."))
    b.append(note("<b>7.</b> Milestone – A schedule item pegged to a "
                  "particular date. These usually represent targeted "
                  "points in the engineering process, such as “issue "
                  "drawings.”"))

    b.append(h4("36.4.4 The Status Report", "36.4.4 The Status Report"))
    b.append(p("Periodically, the design team will be asked to provide "
               "some feedback as to their execution status. This feedback "
               "will answer questions such as the following: Did you "
               "start the project on time? How far along are you? Which "
               "tasks have you started, and when did you start them? Will "
               "you finish the project on time and within budget?"))
    b.append(p("Using the WBS milestone schedule is a way to subdivide "
               "the available man hours and/or costs. This effectively "
               "breaks the budget into smaller, easier to manage sections "
               "that can be reported against individually. Data should be "
               "collected for each task (WBS item) and then plowed back "
               "into the overall project schedule by the PM. Status "
               "reporting typically includes updating the following "
               "parameters:"))
    b.append(ul([
        "Start date.",
        "Finish date.",
        "Percent complete.",
        "Man-hours estimate to complete (Manhrs ETC).",
    ]))
    b.append(p("Figure 36-5 shows a status data collection form that has "
               "10 WBS groupings. Each grouping is subdivided by six "
               "subtasks, which, in this case, equates to the six phases "
               "of a project (CAP Model), discussed previously. Of the 10, "
               "only WBS-T01 and WBS-T02 have been started. WBS-T01 covers "
               "the Railcar Unloading area of the plan, and has "
               "250-manhours allocated. Ideally, the estimate would have "
               "been done in this format, with each subtask being "
               "estimated on its own merit, and the hours rolling up into "
               "the main task equaling 250. The Subtask Weight must equal "
               "100%."))
    b.append(p("Total manhours, subtask weight, and subtask manhours "
               "values were loaded at the beginning of the project, "
               "forming the baseline data to which all updates are "
               "compared. The data to be updated are the project timeline "
               "dates and the Manhrs ETC. The scheduling team plows the "
               "date information back into the schedule, and the project "
               "manager plows the manhour data back into the budget for "
               "analysis (to be discussed later). Notice that the ETC for "
               "WBS-T01 shows 188 manhours to complete, with 250 "
               "available. From this, it might be inferred the design "
               "staff is 188/250 = 75% complete. This is incorrect, as we "
               "shall see."))
    b.append(fig(5, F.fig_f3605()))
    return "".join(b)
