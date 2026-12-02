# -*- coding: utf-8 -*-
"""ABOK Unit 27 - Operator Interface.

Final prose module C: sections 27.5.3 through 27.8 (PDF pp.351-354,
printed pp.358-361), in Vietnamese and English. It owns figures 27-9
and 27-10, the EEMUA attribute list, the lighting and alarm-rule values,
and the six-item reference list. The integration shell supplies the
title page, modules A and B, the About the Author heading and bio, the
source note and the copyright line. Each language body has exactly nine
h4 headings and the same ordered sequence of markup calls.
"""
from abok_common import h4, p, ul, refs, fig
import abokfig27 as F

REFS = [
    "Berge, Jonas. <i>Software for Automation: Architecture, Integration, "
    "and Security</i>. ISA, 2005.",
    "Tryan, Jana Lee. <i>“Ergonomics in the Control Room.”</i> "
    "<i>Version Control: EC-MK-WP-ECC–V1.0.</i> March 30, 2005.",
    "Tryan, Jana Lee. <i>“Ergonomic Overview Paper.”</i> "
    "<i>Version Control: EC-MK-WP-EP-1.2.</i> January 5, 2005.",
    "ISA–RP60.1–1990. <i>Control Center Facilities</i>.",
    "ISA–RP60.3–1985. <i>Human Engineering for Control Centers</i>.",
    "Engineering Equipment and Materials Users Association (EEMUA). "
    "<i>Alarm Systems: A Guide to Design, Management and Procurement</i>. "
    "Publication No.191. EEMUA, 1999.",
]


def body_vi():
    b = []

    b.append(h4("27.5.3 Báo cáo lịch sử",
                "27.5.3 Historical Report"))
    b.append(p("Một báo cáo lịch sử là một tập con của dữ liệu đã ghi, dựa "
               "trên một thẻ cụ thể hoặc một cửa sổ thời gian. Dữ liệu được "
               "xuất ra một tệp. Việc cấu hình được thực hiện bằng cách chọn "
               "cơ sở dữ liệu, các thẻ và khoảng thời gian, với cơ sở dữ liệu "
               "thường được truy cập qua ODBC hoặc OLE_DB."))

    b.append(h4("27.5.4 Báo cáo nâng cao và báo cáo chung",
                "27.5.4 Advanced and generic reporting"))
    b.append(p("Các công cụ báo cáo định dạng tự do cho phép linh hoạt hơn "
               "trong thiết kế biểu mẫu. Các trường cơ sở dữ liệu có thể được "
               "kéo và thả vào thiết kế báo cáo."))

    b.append(h4("27.5.5 Phân phối báo cáo",
                "27.5.5 Distributing reports"))
    b.append(p("Báo cáo có thể được trình bày trên màn hình, in trên giấy, "
               "gửi fax, lưu thành tệp .PDF, hoặc hiển thị dưới dạng trang "
               "Web hoặc e-mail."))

    b.append(h4("27.6 Kịch bản", "27.6 Scripts"))
    b.append(p("Ngôn ngữ VBA, quen thuộc từ Microsoft Office và các ứng dụng "
               "khác, là ngôn ngữ chính dùng cho các kịch bản HMI. Các thành "
               "phần của VBA gồm hàm, câu lệnh, phương thức, thuộc tính, đối "
               "tượng và sự kiện. Các hàm VBA cho phép tạo kịch bản tinh vi "
               "để thực hiện mọi loại tác vụ, gồm điều khiển luồng chương "
               "trình, chuyển đổi dữ liệu, quản lý tệp, truy cập và in tệp, "
               "số học, so sánh, logic và thao tác chuỗi văn bản."))
    b.append(p("Các từ khóa quen thuộc gồm IF...THEN...ELSE, FOR...NEXT, GO "
               "TO, v.v. Phần mềm HMI đi kèm các thư viện có hỗ trợ OPC. VBA "
               "mạnh nhất khi dùng cùng các thành phần ActiveX và các ứng "
               "dụng hỗ trợ tự động hóa OLE. Một kịch bản VBA truy cập dữ "
               "liệu OPC thông qua thành phần ActiveX của bên thứ ba được "
               "cho thấy trong Hình 27-9."))
    b.append(fig(9, F.fig_f279()))

    b.append(h4("27.7 Kỹ thuật con người", "27.7 Human Engineering"))
    b.append(p("Việc đưa máy tính vào phòng điều khiển đã thay đổi cách "
               "người vận hành làm việc. Người lao động dành nhiều thời gian "
               "ngồi hơn khi thực hiện các chuyển động lặp đi lặp lại bằng "
               "chuột và bàn phím. Điều này có thể gây đau lưng và đau tay. "
               "Tư thế khó chịu như vặn cổ, vươn tay xa, hoặc giữ một tư thế "
               "quá lâu dẫn đến đau và tuần hoàn máu kém. Mỏi mắt có thể do "
               "chói lóa hoặc ánh sáng không đúng. Công thái học đúng đắn "
               "giúp giảm chấn thương, các yêu cầu bồi thường và số ngày "
               "làm việc bị mất. Kỹ thuật con người là một khía cạnh quan "
               "trọng trong thiết kế và lựa chọn trung tâm điều khiển."))

    b.append(h4("27.7.1 Bàn điều khiển công thái học cho người vận hành",
                "27.7.1 Ergonomic Operator Consoles"))
    b.append(p("Công thái học phải là một phần không thể thiếu trong thiết "
               "kế của một trung tâm điều khiển. Để giảm thiểu rủi ro, có thể "
               "dùng nội thất trung tâm điều khiển được thiết kế theo tiêu "
               "chuẩn công thái học, cho phép người vận hành thay đổi tư thế "
               "trong suốt cả ngày. Các bàn điều khiển này có thể điều chỉnh "
               "để phù hợp với thể hình đa dạng của người vận hành. Ít khó "
               "chịu hơn dẫn đến giảm mệt mỏi, hiệu năng cao hơn, năng suất "
               "tăng, mức độ chú ý cao hơn và chất lượng công việc tốt hơn. "
               "Một bản vẽ đường nét công thái học được cho thấy trong Hình "
               "27-10."))
    b.append(fig(10, F.fig_f2710()))
    b.append(p("Các khả năng điều chỉnh có thể gồm, ví dụ, mặt bàn làm việc "
               "thay đổi được để phù hợp với nhiều người dùng, cũng như tư "
               "thế ngồi hoặc đứng. Màn hình có thể được lắp trên cánh tay "
               "xoay để bảo đảm tầm nhìn (line-of-sight) đúng, góc nhìn tối "
               "ưu và chói lóa tối thiểu. Tấm che màn hình chống chói giúp "
               "giảm mỏi mắt. Khoảng để chân đầy đủ bên dưới bàn điều khiển "
               "cũng quan trọng. Sự thoải mái cho cổ tay được tăng lên bằng "
               "cách loại bỏ các cạnh sắc. Một số bàn điều khiển thậm chí có "
               "thể chuyển đổi từ mức mặt bàn ngồi sang đứng chỉ với một nút "
               "bấm."))

    b.append(h4("27.7.2 Ánh sáng", "27.7.2 Lighting"))
    b.append(p("Mức chiếu sáng tại màn hình máy tính phải là 500-1,000 lux "
               "(một độ sáng tương đương một lumen trên mét vuông, như đã "
               "in). Hãy bảo đảm lắp đặt ánh sáng sao cho gây ra ít chói lóa "
               "nhất. Cũng có thể dùng đèn chiếu sáng công việc có thể điều "
               "chỉnh cho từng mặt bàn. Chói lóa trên bề mặt thiết bị hiển "
               "thị có thể giảm bằng cách dùng kính hoặc vật liệu chống chói "
               "cho màn hình. Hãy dùng mái che kéo dài phía trên màn hình, "
               "đặc biệt đối với màn hình ống tia âm cực (CRT). Màn hình với "
               "góc điều chỉnh cũng giúp giảm chói lóa và phản xạ."))

    b.append(h4("27.7.3 Trình bày thông tin",
                "27.7.3 Information Presentation"))
    b.append(p("Khả năng đồ họa gần như không giới hạn mà phần mềm HMI thừa "
               "hưởng từ hệ điều hành Windows khiến việc trở nên quá nghệ "
               "thuật khi tạo đồ họa và quá tham vọng khi thêm thông tin trở "
               "nên dễ dàng. Trước đây, màn hình chỉ giới hạn ở các ký hiệu "
               "đơn giản với 16 màu. Ngày nay, màn hình mô phỏng dòng chảy "
               "quá trình có thể dùng kết xuất 3D, ảnh chụp hoặc video trực "
               "tuyến. Thiết bị đo được kết nối mạng cho phép hiển thị hàng "
               "trăm thông số cho mỗi thiết bị. Đồ họa sống động như thật có "
               "ích đến một mức độ nhất định, nhưng khi lạm dụng sẽ tạo ra "
               "màn hình lộn xộn khó sử dụng. Thêm quá nhiều thông tin khiến "
               "các thông số thiết yếu khó tìm hơn. Màn hình “kiểu DCS” được "
               "sắp xếp theo kiểu phân cấp, cho phép đi từ màn hình mô phỏng "
               "dòng chảy quá trình và các màn hình tổng quan đơn giản, đi "
               "sâu vào màn hình nhóm bảng mặt thiết bị (faceplate), rồi "
               "tiếp tục đi sâu vào màn hình chỉnh định chi tiết với mức độ "
               "chi tiết ngày càng tăng. Phần mềm HMI tiên tiến còn cho phép "
               "xếp lớp đồ họa, cho phép người vận hành “dọn bớt” (declutter) "
               "màn hình bằng cách “phóng ra” (zooming) từ các lớp đầy đủ "
               "sang các lớp chỉ chứa thông tin cơ bản, ẩn đi những gì kém "
               "thiết yếu."))
    b.append(p("Hệ thống báo động cần được thiết kế cẩn thận để hỗ trợ, chứ "
               "không cản trở, vận hành. Việc thực hiện các biện pháp ngay "
               "trong giai đoạn thiết kế là quan trọng nhằm loại bỏ bão hòa "
               "báo động trong quá trình rối loạn hoặc sự cố. Theo nguyên "
               "tắc chung, hệ thống báo động nên được thiết kế để tạo không "
               "quá 10 báo động trong 10 phút đầu sau một sự rối loạn lớn. "
               "Các quy tắc cơ bản khác gồm chỉ tạo báo động cho các sự kiện "
               "bất thường và không mong đợi—không phải sự kiện bình thường "
               "hay mong đợi. Gán tối đa 10% báo động ở độ ưu tiên “cao” "
               "(high) và tối đa 20% ở mức “trung bình” (medium). Chỉ gán một "
               "báo động trước (pre-alarm) cho mỗi báo động."))
    b.append(p("Báo động hữu ích để thu hút sự chú ý của người vận hành đến "
               "một sự rối loạn đang bắt đầu từ giai đoạn sớm—đặc biệt vì "
               "quá trình có thể diễn ra khá yên ổn, gần như nhàm chán, "
               "trong vận hành bình thường. Tuy nhiên, trong trường hợp sự cố "
               "hoặc rối loạn, nhiều báo động có thể liên tiếp kích hoạt do "
               "hiệu ứng lan tỏa của vấn đề thực sự. Người vận hành không thể "
               "xử lý được làn sóng báo động ập đến, và các báo động đó cũng "
               "không cho thấy vấn đề thực sự. Để tránh bão hòa báo động, "
               "đừng cấu hình báo động phiền nhiễu—những báo động không cung "
               "cấp cho người vận hành thông tin mới hoặc hữu ích. Báo động "
               "phiền nhiễu gồm những báo động kích hoạt trực tiếp sau một "
               "vấn đề đã được báo cáo trước đó, những tình huống người vận "
               "hành không thể làm gì được, hoặc những tình huống không cần "
               "hành động. Engineering Equipment Materials and Users "
               "Association (EEMUA) Specification 191 đưa ra một số gợi ý "
               "hữu ích cho thực hành quản lý báo động."))
    b.append(p("Theo EEMUA Specification 191, các báo động phải:"))
    b.append(ul([
        "<b>Relevant</b> – Có căn cứ và phù hợp với các ưu tiên của người "
        "vận hành",
        "<b>Unique</b> – Không lặp lại những gì người vận hành đã biết từ "
        "các báo động trước",
        "<b>Timely</b> – Không quá sớm, cũng không quá muộn",
        "<b>Prioritized</b> – Thể hiện mức khẩn cấp hoặc mức độ nghiêm trọng",
        "<b>Understandable</b> – Thông điệp rõ ràng, dễ hiểu",
        "<b>Diagnostic</b> – Giúp tìm ra vấn đề",
        "<b>Advisory</b> – Giúp xác định hành động đúng",
        "<b>Focusing</b> – Hướng sự chú ý của người vận hành đúng chỗ",
    ]))

    b.append(h4("27.8 Tài liệu tham khảo", "27.8 References"))
    b.append(refs(REFS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("27.5.3 Historical Report",
                "27.5.3 Historical Report"))
    b.append(p("A historical report is a subset of logged data, based on a "
               "particular tag or a time window. The data is exported to a "
               "file. Configuring is done by selecting the database, tags, "
               "and time span, with the database typically accessed through "
               "ODBC or OLE_DB."))

    b.append(h4("27.5.4 Advanced and generic reporting",
                "27.5.4 Advanced and generic reporting"))
    b.append(p("Free format reporting tools provide greater flexibility for "
               "form design. Database fields can be dragged and dropped into "
               "the report design."))

    b.append(h4("27.5.5 Distributing reports",
                "27.5.5 Distributing reports"))
    b.append(p("Reports can be presented on screen, printed on paper, faxed, "
               "saved as .PDF files, or rendered as a Web page or e-mail."))

    b.append(h4("27.6 Scripts", "27.6 Scripts"))
    b.append(p("The language VBA familiar from Microsoft Office and other "
               "applications is the primary language used for HMI scripts. "
               "Elements of VBA are functions, statements, methods, "
               "properties, objects, and events. VBA functions permit "
               "sophisticated scripts to perform all kinds of tasks "
               "including program flow control, data conversion, file "
               "management, file access and printing, arithmetic, "
               "comparison, logic, and text string manipulation."))
    b.append(p("Familiar keywords include IF...THEN...ELSE, FOR...NEXT, GO "
               "TO, etc. HMI software comes with libraries that include OPC "
               "support. VBA is most powerful when used with ActiveX "
               "components and applications that support OLE automation. A "
               "VBA script for third-party ActiveX component access to OPC "
               "data is shown in Figure 27-9."))
    b.append(fig(9, F.fig_f279()))

    b.append(h4("27.7 Human Engineering", "27.7 Human Engineering"))
    b.append(p("The introduction of computers in the control room has changed "
               "the way operators work. Workers spend more time sitting while "
               "performing repetitive movements with mouse and keyboard. "
               "This can result in pain in their backs and hands. An awkward "
               "posture such as twisting the neck, extended reaching, or "
               "maintaining the same posture for prolonged periods of time "
               "leads to pain and poor blood circulation. Eye strain may be "
               "caused by glare or incorrect lighting. Proper ergonomics "
               "results in fewer injuries, subsequent compensation claims, "
               "and fewer lost working days. Human engineering is an "
               "important aspect in control center design and selection."))

    b.append(h4("27.7.1 Ergonomic Operator Consoles",
                "27.7.1 Ergonomic Operator Consoles"))
    b.append(p("Ergonomics has to be an integral part of the design of a "
               "control center. To minimize risks, it is possible to use "
               "control center furniture designed to ergonomic standards, "
               "which allows the operator to change posture throughout the "
               "day. These consoles are adjustable to meet the diverse build "
               "of operators. Less discomfort results in reduced fatigue, "
               "higher performance, increased productivity, elevated "
               "attention level, and better work quality. An ergonomic line "
               "drawing is shown in Figure 27-10."))
    b.append(fig(10, F.fig_f2710()))
    b.append(p("Adjustment possibilities may, for example, include variable "
               "work surfaces to accommodate a wide range of users, as well "
               "as sitting or standing positions. The monitor may be mounted "
               "on a swivel arm to ensure proper line-of-sight, optimum "
               "viewing angle, and minimum glare. Anti-glare monitor shields "
               "reduce eye strain. Sufficient leg room below the console is "
               "also important. Wrist comfort is enhanced by eliminating "
               "sharp edges. Some consoles can even transform by adjusting "
               "the work surface from sitting to standing levels at the "
               "touch of a button."))

    b.append(h4("27.7.2 Lighting", "27.7.2 Lighting"))
    b.append(p("The illumination level at the computer monitor shall be "
               "500-1,000 lux (a luminance equal to one lumen per square "
               "meter). Be sure to install lighting so as to cause a minimum "
               "of glare. Adjustable task lighting for each work surface may "
               "also be used. Glare on the surface of the display device may "
               "be reduced by using antiglare glass or materials for the "
               "monitors. Make use of shading hoods that extend over the "
               "monitor tops, particularly for cathode ray tube (CRT) "
               "monitors. Monitors with adjustable angles also help to "
               "reduce glare and reflections."))

    b.append(h4("27.7.3 Information Presentation",
                "27.7.3 Information Presentation"))
    b.append(p("The almost limitless graphical capabilities that HMI software "
               "inherits from the Windows operating system makes it easy to "
               "get overly artistic in creating graphics and ambitious when "
               "adding information. In the past, displays were limited to "
               "simple symbols in 16 colors. Today, the process flow mimic "
               "display can be done with 3D rendering, or photos and live "
               "streaming video. Networked instrumentation makes it possible "
               "to display hundreds of parameters per instrument. "
               "True-to-life graphics are helpful to some point but, when "
               "over done, result in cluttered displays that are harder to "
               "use. Adding too much information makes the essential "
               "parameters harder to locate. “DCS-style” displays are "
               "arranged in a hierarchical manner where it is possible, from "
               "process flow mimic screens and simple overview displays, to "
               "drill down to faceplate group screens and further down to "
               "tuning detail screens with ever-increasing details. Advanced "
               "HMI software also permit graphics to be layered, permitting "
               "operators to “declutter” the display by “zooming” out from "
               "fully populated layers to layers with only the basic "
               "information, hiding what is less essential."))
    b.append(p("The alarm system needs to be designed carefully to help, not "
               "hinder, operation. Taking measures at design time is "
               "important in order to eliminate alarm flooding during a "
               "process upset or fault situation. As a rule of thumb, the "
               "alarm system should be designed to generate no more than 10 "
               "alarms the first 10 minutes after a major upset. Other basic "
               "rules include alarms only on abnormal and unexpected "
               "events—not normal or expected. Assign a maximum 10% of "
               "alarms as “high” priority and a maximum 20% of alarms as "
               "“medium.” Assign only one pre-alarm per alarm."))
    b.append(p("Alarms are useful to get the operator's attention to a "
               "beginning process upset at an early stage—especially "
               "considering the process can, during normal operation, be "
               "quite uneventful, almost boring. However, during a fault or "
               "process upset, many alarms may subsequently trip as a result "
               "of the ripple effect of the real problem. The operators are "
               "not able to deal with the ensuing flood of alarms, nor do "
               "the alarms reveal the real problem. To avoid alarm flooding, "
               "do not configure nuisance alarms—alarms that will not "
               "provide the operator with any new or useful information. "
               "Nuisance alarms include those that trigger as a direct "
               "result of an earlier problem already reported, or situations "
               "the operator can do nothing about, or which require no "
               "action. The Engineering Equipment Materials and Users "
               "Association (EEMUA) Specification 191 gives some useful "
               "hints for alarm management practices."))
    b.append(p("As per the EEMUA Specification 191 alarms shall be:"))
    b.append(ul([
        "<b>Relevant</b> – Justified and pertinent to the operator's "
        "priorities",
        "<b>Unique</b> – Not a repetition of what the operator knew from "
        "previous alarms",
        "<b>Timely</b> – Not too early, and not too late",
        "<b>Prioritized</b> – Indicating the urgency or severity",
        "<b>Understandable</b> – A clear, easy-to-understand message",
        "<b>Diagnostic</b> – Helps find the problem",
        "<b>Advisory</b> – Helps identify the correct action",
        "<b>Focusing</b> – Direct the operator's attention in the right "
        "direction",
    ]))

    b.append(h4("27.8 References", "27.8 References"))
    b.append(refs(REFS))

    return "".join(b)
