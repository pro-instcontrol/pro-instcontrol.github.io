# -*- coding: utf-8 -*-
"""ABOK Unit 35 - Automation Benefits and Project Justifications.

Middle prose module B: sections 35.4 Lifecycle Costs and 35.4.1 Lifecycle
Economics (PDF pp.431-436, printed pp.445-450), in Vietnamese and English.
It owns figures 35-3 through 35-7 and equation (33-3). Each language body
has exactly two h4 headings, five figures and one equation block.
"""
from abok_common import h4, p, ul, eq, fig
import abokfig35a as FA
import abokfig35b as FB


E3 = ("LCC = Price + Project Engineering + Installation + "
      "NPV(Ongoing Annual Costs)")


def body_vi():
    b = []

    b.append(h4("35.4 Chi phí vòng đời",
                "35.4 Lifecycle Costs"))
    b.append(p("Việc thiếu một cách hiệu quả để đo lường lợi ích từ các khoản "
               "đầu tư tự động hóa đã dẫn đến việc các tiêu chí lựa chọn hệ "
               "thống tự động hóa bị hạ thấp xuống thành hệ thống có giá thấp "
               "nhất hoặc hệ thống có chi phí vòng đời thấp nhất. Rõ ràng là, "
               "khi nhìn nhận toàn bộ chi phí vòng đời (Hình 35-3) thay vì chỉ "
               "nhìn vào giá, ta có được một đánh giá toàn diện hơn nhiều. "
               "Nhưng cả hai cách nhìn đều gán việc lựa chọn hệ thống tự động "
               "hóa vào một chi phí, mà không có lợi ích đo lường được đi kèm. "
               "Bất kỳ sản phẩm nào chỉ có thể được đánh giá dưới góc độ chi "
               "phí, sớm muộn cũng bị xếp vào loại “tội ác cần thiết” "
               "(“necessary evil”), và thị trường tiến tới tình trạng hàng "
               "hóa hóa (commoditization). Đó là điều đã xảy ra với các hệ "
               "thống tự động hóa trong suốt thập kỷ qua."))
    b.append(fig(3, FA.fig_f3503()))
    b.append(p("Đã có những bước chuyển đáng kể theo hướng nhìn nhận chi phí "
               "vòng đời của các hệ thống tự động hóa thay vì chỉ nhìn vào "
               "giá. Mô hình sau đây được xây dựng để phản ánh cái nhìn mở "
               "rộng này. Phương trình cơ bản dùng để phân tích chi phí vòng "
               "đời là:"))
    b.append(eq(E3, "33-3"))
    b.append(ul([
        "LCC = Chi phí vòng đời",
        "Price = Giá của hệ thống tự động hóa",
        "Project Engineering = Tổng chi phí để thiết kế kỹ thuật cho dự án",
        "Installation = Tổng chi phí lắp đặt hệ thống (bao gồm cả chạy thử)",
        "NPV = Hàm giá trị hiện tại ròng của các chi phí phát sinh liên tục",
        "Ongoing Annual Costs = Chi phí kỹ thuật, vận hành và bảo trì hằng "
        "năm của hệ thống",
    ]))
    b.append(p("Hàm giá trị hiện tại ròng có tác dụng tính toán giá trị theo "
               "thời gian của tiền trong những khoảng thời gian dài (Hình "
               "35-4)."))
    b.append(fig(4, FA.fig_f3504()))
    b.append(p("Điều đáng chú ý là giá của hệ thống thường chỉ chiếm một phần "
               "tương đối nhỏ trong tổng chi phí của hệ thống tự động hóa. "
               "Thực tế, các nghiên cứu đã xác định mức giá trung bình chiếm "
               "chưa tới 35% tổng chi phí dự án, thậm chí chưa tính đến các "
               "chi phí phát sinh liên tục. Điều này cho thấy một trong những "
               "điểm yếu của cách tiếp cận chỉ dựa trên giá."))
    b.append(p("Việc mở rộng góc nhìn kinh tế từ giá sang chi phí vòng đời là "
               "một bước tiến lớn cho ngành, nhưng vẫn còn rất hạn chế. Đó là "
               "góc nhìn của hầu hết người sử dụng tự động hóa công nghiệp "
               "hiện nay, vì đa số họ vẫn dùng phương pháp đánh giá kinh tế "
               "chỉ dựa trên chi phí. Nếu việc lắp đặt một hệ thống tự động "
               "hóa không mang lại lợi ích kinh tế cho hoạt động sản xuất, "
               "thì rõ ràng các hệ thống tự động hóa không đáp ứng được mục "
               "tiêu của ban quản lý, và có lẽ chỉ nên triển khai những hệ "
               "thống sơ khai nhất."))

    b.append(h4("35.4.1 Kinh tế học vòng đời",
                "35.4.1 Lifecycle Economics"))
    b.append(p("Nhiều người sử dụng hệ thống tự động hóa đã thảo luận về lợi "
               "tức từ các khoản đầu tư tự động hóa của mình. Tuy nhiên, để "
               "tính toán lợi tức cần có một thước đo chính xác về lợi ích "
               "vòng đời mà hoạt động sản xuất thu được từ việc sử dụng hệ "
               "thống tự động hóa, chứ không chỉ là chi phí vòng đời. Trong "
               "các cuộc phỏng vấn với hàng trăm giám đốc điều hành trong "
               "sản xuất, người ta nhận ra không ai thực sự đo lường lợi ích "
               "thu được từ tự động hóa. Hầu hết thừa nhận họ không biết cách "
               "tiếp cận các chỉ số này một cách hợp lý, và các hệ thống kế "
               "toán chi phí hiện tại của họ không cung cấp dữ liệu kinh tế "
               "chi tiết để có thể suy ra giá trị lợi ích."))
    b.append(p("Hoạt động sản xuất nhìn thấy lợi ích kinh tế từ các hệ thống "
               "tự động hóa chủ yếu ở hai lĩnh vực lớn:"))
    b.append(ul([
        "Thứ nhất, tiết kiệm chi phí sản xuất nhờ những yếu tố như giảm tiêu "
        "thụ điện năng, giảm chi phí nguyên vật liệu và giảm nhu cầu nhân công",
        "Thứ hai, gia tăng sản lượng có được nhờ sử dụng tài sản hiệu quả hơn",
    ]))
    b.append(p("Trong số đó, chỉ có yếu tố giảm nhân công nhờ tự động hóa "
               "được theo dõi thường xuyên, vì nó tương đối dễ đo lường. Các "
               "yếu tố còn lại trong phép tính lợi ích là những biến số luôn "
               "thay đổi trong quá trình sản xuất sản phẩm và vì thế rất khó "
               "đo lường."))
    b.append(p("Khi khái niệm về hồ sơ kinh tế vòng đời của các hệ thống tự "
               "động hóa bắt đầu được công nhận vào cuối những năm 1990, tác "
               "giả được yêu cầu chủ trì một phiên thảo luận về chủ đề này tại "
               "Hội nghị Kỹ thuật ISA năm 1996. Tại hội nghị đó và tại các "
               "cuộc họp sau này, nhiều chuyên gia từ các công ty như E. I. "
               "DuPont, General Foods, Eli Lilly và Dow Chemical đã đóng góp "
               "một lượng lớn dữ liệu từ nhiều dự án tự động hóa để giúp xây "
               "dựng hồ sơ kinh tế vòng đời. Một cái nhìn tổng quan về hồ sơ "
               "dùng cho bài tập này được thể hiện trong Hình 35-5. Hồ sơ này "
               "định nghĩa lợi ích là giá trị hiện tại ròng (NPV) của khoản "
               "tiết kiệm chi phí sản xuất hằng năm và mức tăng sản lượng "
               "hằng năm nhờ hệ thống tự động hóa. Giá trị hiện tại ròng là "
               "một hàm tính toán giá trị hiện tại của số tiền được chi trả "
               "định kỳ trong nhiều năm. Hàm này phù hợp khi cần ra quyết "
               "định ngay từ đầu về giá trị kinh tế tốt nhất trong số nhiều "
               "lựa chọn có thể, dù là tạo ra chi phí hay lợi ích kinh tế "
               "trong một khoảng thời gian. Một hệ thống tự động hóa làm cả "
               "hai."))
    b.append(fig(5, FB.fig_f3505()))
    b.append(p("Years of Expected Life (YEL), hay tuổi thọ dự kiến, là một "
               "chỉ báo cho biết phép tính NPV nên được thực hiện trên toàn "
               "bộ vòng đời dự kiến của hệ thống tự động hóa. Điều này giúp "
               "xác định giá trị của các hệ thống tự động hóa có tuổi thọ "
               "lắp đặt dự kiến khác nhau. Phép tính chi phí vòng đời có hai "
               "thành phần cơ bản: chi phí dự án và chi phí phát sinh liên "
               "tục. Chi phí dự án được gom vào ba nhóm chung: giá, chi phí "
               "thiết kế kỹ thuật ban đầu và chi phí lắp đặt. Hàm giá trị "
               "hiện tại ròng cũng được dùng cho phần chi phí phát sinh liên "
               "tục gồm chi phí kỹ thuật, vận hành và bảo trì hằng năm."))
    b.append(p("Trong khuôn khổ công việc này, một số dự án tự động hóa đã "
               "được phân tích và từ dữ liệu thu thập được, một hồ sơ kinh tế "
               "thực tế đã được xây dựng. Có rất nhiều dữ liệu cho phía chi "
               "phí của hồ sơ, nhưng chỉ có dữ liệu hạn chế để phân tích phía "
               "lợi ích. Điều này không đáng ngạc nhiên, bởi trong toàn ngành "
               "người ta gần như không tập trung vào thành phần lợi ích của "
               "phương trình."))
    b.append(p("Một số kết quả thú vị đã xuất hiện từ việc phân tích dữ liệu "
               "này. Thứ nhất, như Hình 35-6 cho thấy, hầu hết các dự án mà "
               "phía lợi ích được đo lường đều cho thấy sự suy giảm liên tục "
               "giá trị lợi ích trong suốt vòng đời của hệ thống. Kết quả này "
               "được chia sẻ với nhiều chuyên gia đã cung cấp dữ liệu. Họ "
               "không quá bất ngờ trước kết quả đó. Nhiều người cho rằng sự "
               "suy giảm liên tục là do hệ thống trở nên lỗi thời. Kết luận "
               "này sau đó được chứng minh là sai, hoặc ít nhất là không chính "
               "xác, vì có nhiều dự án thực sự đạt được cải thiện liên tục về "
               "lợi ích kinh tế từ hệ thống tự động hóa. Thực tế, sự suy giảm "
               "dường như liên quan nhiều hơn đến việc thiếu đo lường phía "
               "lợi ích của hồ sơ, chứ không phải do giảm sút vì lỗi thời."))
    b.append(fig(6, FB.fig_f3506()))
    b.append(p("Một trong những nguyên lý cơ bản của điều khiển quá trình là "
               "nếu bạn không đo lường được biến được điều khiển, bạn không "
               "thể điều khiển nó. Điều đó cũng đúng với các biến tài chính "
               "như lợi ích vòng đời. Dường như khi một biến không được đo "
               "lường, rất có thể nó sẽ đi sai hướng, và đó chính là điều mà "
               "dữ liệu cho thấy."))
    b.append(p("Một khía cạnh thú vị khác của dữ liệu thu thập được là cách "
               "dữ liệu chi phí vòng đời thực sự phân bổ trong tập dữ liệu, "
               "như thể hiện trong Hình 35-7. Giá, vốn theo truyền thống là "
               "biến kinh tế chính trong quá trình ra quyết định về hệ thống "
               "tự động hóa, chỉ chiếm chưa tới một phần tư chi phí năm năm "
               "đầu tiên của hệ thống. Giữa chi phí kỹ thuật ban đầu và chi "
               "phí kỹ thuật vòng đời năm năm, công tác kỹ thuật của hệ thống "
               "tự động hóa chiếm 37.8% chi phí. Con số này lớn hơn đáng kể so "
               "với giá của hệ thống ban đầu."))
    b.append(fig(7, FB.fig_f3507()))
    b.append(p("Có lẽ kết quả thú vị nhất của phân tích lại nằm ở phía lợi ích "
               "của mô hình. Dữ liệu lợi ích thu thập được, vốn không có giá "
               "trị thống kê do cỡ mẫu dự án nhỏ, cho thấy tỷ lệ lợi ích trên "
               "chi phí trong năm năm đầu là 3.4:1. Điều này có nghĩa là ROI "
               "trung bình của công nghệ tự động hóa đối với các dự án mà "
               "lợi ích được đo lường đã đạt mức lợi nhuận kinh tế rất mạnh. "
               "Nhóm phân tích không tin rằng tỷ lệ 3.4:1 đại diện cho mức "
               "lợi tức trung bình đạt được từ tự động hóa. Thực tế, những "
               "người sử dụng tự động hóa đo lường lợi ích thu được từ tự "
               "động hóa lại được xem là những đơn vị hoạt động tốt nhất. "
               "Điều này có nghĩa là tỷ lệ 3.4:1 là kết quả “thực hành tốt "
               "nhất” (“best practices”) so với kết quả trung bình. Khi dữ "
               "liệu này được chia sẻ với nhiều người sử dụng tự động hóa "
               "hơn, sự đồng thuận dường như là những kết quả này không gây "
               "bất ngờ. Thực tế, hầu hết những người được phỏng vấn đều dễ "
               "dàng chấp nhận các kết quả đó. Điều này khiến chúng tôi đặt "
               "câu hỏi tại sao không có nhiều người dùng hơn tập trung vào "
               "lợi ích kinh tế thu được từ tự động hóa. Dù hầu hết những "
               "người được hỏi không có câu trả lời chắc chắn, một phân tích "
               "bổ sung, chi tiết hơn đã phát hiện ba thông lệ là rào cản "
               "đáng kể đối với cách tiếp cận kinh tế vòng đời toàn diện "
               "trong tự động hóa."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("35.4 Lifecycle Costs",
                "35.4 Lifecycle Costs"))
    b.append(p("The lack of an effective way to measure the benefit from "
               "automation investments has resulted in the selection criteria "
               "for automation systems being relegated to either the low price "
               "system or the lowest lifecycle cost system. Clearly, taking a "
               "full lifecycle cost view (Figure 35-3), as compared to a "
               "price-only view, provides a much more comprehensive evaluation. "
               "But either view relegates the selection of the automation "
               "system to a cost, with no associated measurable benefit. Any "
               "offering that can be evaluated only from the perspective of "
               "cost sooner or later is categorized as a “necessary evil,” "
               "and the market moves toward commoditization. This has been the "
               "case with automation systems over the past decade."))
    b.append(fig(3, FA.fig_f3503()))
    b.append(p("There has been fairly significant movement toward a lifecycle "
               "cost view of automation systems, rather than a price-only view. "
               "The following model was developed to reflect this expanded "
               "view. The basic equation used for the analysis of the "
               "lifecycle cost is:"))
    b.append(eq(E3, "33-3"))
    b.append(ul([
        "LCC = Lifecycle Costs",
        "Price = Automation system price",
        "Project Engineering = Total cost to engineer the project",
        "Installation = Total cost to install the system (including start-up)",
        "NPV = The net present value function of the ongoing costs",
        "Ongoing Annual Costs = The annual engineering, operations, and "
        "maintenance cost of the system",
    ]))
    b.append(p("The net present value function serves to calculate the "
               "time-value of money over extended periods (Figure 35-4)."))
    b.append(fig(4, FA.fig_f3504()))
    b.append(p("It is interesting to note that the system price tends to be a "
               "reasonably small component of the overall automation system "
               "cost. In fact, studies have placed the average price at less "
               "than 35% of the total project cost, without even taking into "
               "consideration the ongoing costs. This tends to demonstrate "
               "one of the deficiencies in the price-only approach."))
    b.append(p("The expansion of economic perspective from price to lifecycle "
               "cost was a major step forward for the industry, but was still "
               "very limiting. This is the perspective of most of the "
               "industrial automation users today, since most of them still "
               "use a cost-only economic evaluation approach. If there is no "
               "economic benefit to the manufacturing operation for putting "
               "in an automation system, then automation systems are certainly "
               "not meeting management’s objectives, and probably nothing but "
               "the most rudimentary system should ever be deployed."))

    b.append(h4("35.4.1 Lifecycle Economics",
                "35.4.1 Lifecycle Economics"))
    b.append(p("Many automation system users have discussed returns on their "
               "automation investments. However, calculating returns requires "
               "an accurate measure of the lifecycle benefits the "
               "manufacturing operation derives from the utilization of the "
               "automation system, not just the lifecycle costs. In interviews "
               "conducted with hundreds of manufacturing executives, it was "
               "learned none was actually measuring the benefits derived from "
               "automation. Most admitted they did not know how to get at "
               "these metrics in any reasonable way, and their current cost "
               "accounting systems did not provide the detailed economic data "
               "to be able to infer the benefit value."))
    b.append(p("A manufacturing operation sees the economic benefits from "
               "automation systems essentially in two major areas:"))
    b.append(ul([
        "First, manufacturing cost savings through such things as reduced "
        "power consumption, raw material costs, and manpower requirements",
        "Second, the increase in production that can be gained through better "
        "asset utilization",
    ]))
    b.append(p("Of these, the only one that was regularly monitored was "
               "reduced manpower due to automation, because it is relatively "
               "easy to measure. The other elements of the benefit calculation "
               "are variables that constantly change as products are produced "
               "and are, therefore, very difficult to measure."))
    b.append(p("As the concept of automation systems’ lifecycle economic "
               "profiles started to gain recognition during the late 1990s, "
               "the author was asked to lead a session on the subject at the "
               "ISA Technical Conference of 1996. At that conference, and at "
               "subsequent meetings, a number of professionals from companies "
               "such as E. I. DuPont, General Foods, Eli Lilly, and Dow "
               "Chemical contributed a considerable amount of data from a "
               "number of automation projects to help build a lifecycle "
               "economic profile. A high-level view of the profile used for "
               "this exercise is shown in Figure 35-5. This profile defines "
               "the benefit as the net present value (NPV) of the annual "
               "manufacturing cost savings and the annual production increases "
               "resulting from the automation system. The net present value "
               "is a function that calculates the current value of money paid "
               "on a regular basis over a number of years. It is appropriate "
               "when trying to make an up-front decision of the best economic "
               "value among a number of possible choices that will either be "
               "generating cost or economic benefit over a period of time. An "
               "automation system does both."))
    b.append(fig(5, FB.fig_f3505()))
    b.append(p("Years of Expected Life (YEL) is an indicator that the NPV "
               "calculation should be done over the automation system’s "
               "expected lifecycle. This helps to determine the value of "
               "automation systems that have different expected installed "
               "lifecycles. The lifecycle cost calculation has two basic "
               "components, the project costs and the ongoing costs. The "
               "project costs can be captured in the three general categories "
               "of price, initial engineering costs and installation costs. "
               "The net present value function was also utilized for the "
               "ongoing aspect of annual engineering, operations and "
               "maintenance costs."))
    b.append(p("As part of this activity, a number of automation projects were "
               "analyzed and, from the data collected, an actual economic "
               "profile developed. Considerable data was available for the "
               "cost side of the profile, but only limited data was available "
               "to analyze the benefit side. This is not surprising in light "
               "of the lack of focus industry-wide on the benefits component "
               "of the equation."))
    b.append(p("A number of interesting results developed from the analysis "
               "of this data. First, as Figure 35-6 depicts, most of the "
               "projects for which the benefit side was measured at all "
               "showed a continuous decline in the benefit value over the "
               "system’s lifecycle. This result was shared with a number of "
               "the professionals who contributed the data. They were not "
               "overly surprised by this result. Many of the professionals "
               "attributed the continuous decline to the obsolescence of the "
               "system. This conclusion was later demonstrated to be "
               "erroneous, at best, since there are many projects that do "
               "realize continuous improvement in the economic benefit "
               "derived from the automation system. In fact, the decline "
               "seems to be more associated with the lack of measurement of "
               "the benefit side of the profile than to the reduction due to "
               "obsolescence."))
    b.append(fig(6, FB.fig_f3506()))
    b.append(p("One of the basic principles of process control is that if you "
               "cannot measure the controlled variable, you cannot control it. "
               "The same is true for financial variables such as lifecycle "
               "benefits. It also appears that, if the variable is not "
               "measured, it will most probably move in the wrong direction, "
               "which is exactly what the data showed."))
    b.append(p("Another interesting aspect of the data collected was how the "
               "lifecycle cost data was actually distributed across the set "
               "of data, as shown in Figure 35-7. The price, which had "
               "traditionally been the primary economic variable in the "
               "automation system decision process, represented less than a "
               "quarter of the first five-year cost of the system. Between the "
               "initial engineering costs and the five-year lifecycle "
               "engineering costs, the engineering of the automation system "
               "accounted for 37.8% of the costs. This is considerably greater "
               "than the price of the initial system."))
    b.append(fig(7, FB.fig_f3507()))
    b.append(p("Perhaps the most interesting result of the analysis was found "
               "on the benefit side of the model. The benefit data collected, "
               "which was not statistically valid due to the small sample size "
               "of projects for which benefit data was available, showed the "
               "benefit to cost ratio over the first five years was 3.4:1. This "
               "means that the average ROI on automation technology for "
               "projects for which the benefit data was measured realized very "
               "strong economic returns. The analysis team did not believe the "
               "3.4:1 ratio was representative of the average return on "
               "automation realized. In fact, the automation users who were "
               "measuring the benefit resulting from automation were considered "
               "to be among the best performers. This would mean that the "
               "3.4:1 ratio is a “best practices” result as compared to an "
               "average result. When this data was shared with a larger number "
               "of automation users, the consensus seemed to be that these "
               "results were not surprising. In fact, most of those interviewed "
               "readily accepted the results. This caused us to ask why more "
               "users were not focused on the economic benefit resulting from "
               "automation. Although most of those asked did not have any solid "
               "response, an additional, more detailed analysis uncovered "
               "three practices that were significant barriers to a total "
               "lifecycle economic approach to automation."))

    return "".join(b)
