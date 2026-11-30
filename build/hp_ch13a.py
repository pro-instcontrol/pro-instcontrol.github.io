# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 13 (PDF pp. 104-105).

Printed entries: "NGL plant" and its continued portion on the next page.
The printed process diagram is a simplified vector redrawing, not a facsimile.
"""
from hp_common import fig, note, p

import hpfig13 as F


def body_vi():
    b = []

    # --------------------------------------------------- NGL plant (p. 104)
    b.append(p("<b>Nhà máy NGL</b>"))
    b.append(p("Ứng dụng. MVC tối ưu hóa về mặt kinh tế việc thu hồi các chất lỏng khí tự nhiên (NGL) từ khí ngoài mỏ. Chiến lược điều khiển được thiết kế để tối ưu hóa thu hồi các thành phần NGL thông qua điều chỉnh tải của nhà máy, thao tác các thông số vận hành then chốt và đẩy các ràng buộc, đồng thời tính đến tiêu thụ năng lượng. Nhiều hạn chế về ràng buộc quy trình và quy cách sản phẩm khác nhau được tuân thủ tại giải pháp tối ưu."))
    b.append(p("Chiến lược điều khiển. Mục tiêu của chiến lược điều khiển MVC để tối ưu hóa nhà máy NGL là tối đa hóa lợi nhuận gia tăng của thiết bị và duy trì quy cách sản phẩm—gồm hàm lượng methane, carbon dioxide và/hoặc ethane tối đa trong NGL, cùng Rvp của condensate. Mục tiêu này được thực hiện qua nhiều chiến lược điều khiển: • Tối ưu hóa về kinh tế sự phân bổ ethane và propane giữa NGL và khí nhiên liệu. • Phân bổ khí cấp để tận dụng sự khác biệt vận hành giữa các dây chuyền song song, đồng thời duy trì hàm lượng ethane, carbon dioxide hoặc propane của sản phẩm đáy tháp demethanizer hỗn hợp tại giá trị mục tiêu. • Tối ưu hóa sản xuất condensate."))
    b.append(p("Các chiến lược riêng lẻ này kết hợp để tạo ra lưu lượng và thành phần NGL tối ưu về mặt kinh tế, đồng thời tuân thủ các ràng buộc quy trình khác nhau cũng như Rvp của condensate và các quy cách NGL."))
    b.append(p("MVC thường sử dụng các phép phân tích thành phần của nhà máy. Khi không có các phép phân tích này, MVC có thể dùng các phép tính suy đoán để ước tính thành phần hoặc tính chất của dòng. Trong sơ đồ nhà máy NGL điển hình được trình bày, các phép tính đó được ghi bằng chữ “I” cạnh điểm phân tích. Các phép phân tích trực tuyến được ghi bằng chữ “A” cạnh điểm phân tích."))
    b.append(p("MVC là công nghệ điều khiển đa biến phi tuyến và tối ưu hóa kinh tế, bao gồm các thuật toán dự báo và thích ứng lấy từ các mô phỏng chặt chẽ và các thử nghiệm thực địa được hiệu chỉnh để khớp với hiệu năng thực tế của nhà máy. MVC nằm trong một máy trạm Windows 2000 hoặc RISC, được nối giao tiếp hoặc tích hợp với hệ thống điều khiển của nhà máy."))
    b.append(p("Kinh tế. Lợi ích gắn với việc triển khai thành công hệ thống điều khiển và tối ưu hóa tích hợp này vừa hữu hình vừa vô hình. Một số lợi ích vô hình gồm: • Vận hành ổn định hơn • Ít cần người vận hành can thiệp hơn • An toàn quy trình được cải thiện • Sử dụng thiết bị quy trình tốt hơn."))
    b.append(p("Các lợi ích hữu hình gồm: • Tăng doanh thu • Giảm chi phí vận hành."))
    b.append(fig(1, F.fig_f131()))

    # -------------------------------------------- continued (PDF p. 105)
    b.append(p("<b>Nhà máy NGL, tiếp theo</b>"))
    b.append(p("• Ít bị phạt hơn do sản phẩm không đạt quy cách. Kinh nghiệm cho thấy lợi ích hàng năm là $1 triệu/năm có thể đạt được cho một đơn vị NGL có quy mô điển hình."))
    b.append(p("Các lắp đặt. Hệ thống điều khiển quy trình MVC cho NGL đã được triển khai trên 13 đơn vị xử lý trong nước và 24 đơn vị xử lý quốc tế."))
    b.append(p("Đơn vị cấp phép. GE Energy, Optimization and Control."))

    return "".join(b)


def body_en():
    b = []

    # --------------------------------------------------- NGL plant (p. 104)
    b.append(p("<b>NGL plant</b>"))
    b.append(p("Application. MVC economically optimizes natural gas liquids (NGL) recovery from field gas. The control strategy is designed to optimize NGL component recovery through plant load adjustment, manipulating key operating parameters and constraint pushing while considering energy consumption. Various process constraint and product specification limitations are honored at the optimum solution."))
    b.append(p("Control strategy. The objective of the MVC control strategy for NGL plant optimization is maximizing unit incremental profit and maintaining product specifications—including maximum methane, carbon dioxide and/or ethane in the NGL, and condensate Rvp. This objective is realized through multiple control strategies: • Economically optimize the ethane and propane distribution between NGL and fuel gas. • Distribute the feed gas to take advantage of operational differences between parallel trains while maintaining the ethane, carbon dioxide or propane content of the mixed demethanizer bottoms product at target. • Optimize condensate production."))
    b.append(p("These individual strategies combine to produce the economically optimum NGL flowrate and composition while honoring various process constraints, as well as the condensate Rvp and NGL specifications."))
    b.append(p("MVC often uses plant composition analyses. When these are not available, MVC can use inferential calculations to estimate stream compositions or properties. These are indicated in the typical NGL plant diagram shown with the “I” next to the analyzer point. Online analyses are indicated with the “A” next to the analyzer point."))
    b.append(p("MVC is a nonlinear multivariable control and economic optimization technology that incorporates predictive and adaptive algorithms derived from rigorous simulations and field tests calibrated to match actual plant performance. MVC resides within a Windows 2000 or RISC workstation interfaced to or integrated with the plant control system."))
    b.append(p("Economics. Benefits associated with successful implementation of this integrated control and optimization system are both tangible and intangible. Some of the intangible benefits include: • More stable operation • Less operator interaction • Improved process safety • Better process equipment utilization."))
    b.append(p("Tangible benefits include: • Increased revenues • Decreased operating costs."))
    b.append(fig(1, F.fig_f131()))

    # -------------------------------------------- continued (PDF p. 105)
    b.append(p("<b>NGL plant, continued</b>"))
    b.append(p("• Reduced occurrences of off-specification penalties. Experience indicates that annual benefits of $1 million/yr is achievable for a typical-sized NGL unit."))
    b.append(p("Installations. The MVC NGL process control system has been implemented on 13 domestic and 24 international processing units."))
    b.append(p("Licensor. GE Energy, Optimization and Control."))

    return "".join(b)
