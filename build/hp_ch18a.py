# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 18A (PDF pp. 206-209).

Printed entries in order: "Syngas generation plant" (p. 206), three separate
"Terephthalic acid" entries (pp. 207-209), the last one titled
"Terephthalic acid dehydrator (fuzzy logic controller)". Figures 18.1-18.3
are simplified vector redrawings, not facsimiles. Printed web strips and
sponsor banners are omitted. Printed quirks such as "5 and12 months",
"over nine units", "4CBA" versus "4-CBA", and the missing full stop after
"dehydrators" are retained.
"""
from hp_common import p, fig

import hpfig18 as F


def body_vi():
    b = []

    # ---------------------------- Syngas generation plant (PDF p. 206)
    b.append(p("<b>Nhà máy khí tổng hợp</b>"))
    b.append(p("<b>Ứng dụng.</b> Điều khiển quy trình tiên tiến dựa trên MVC đã được áp dụng để tối ưu hóa lưu lượng hơi và khí tới lò cải biến hơi/metan, giúp tăng sản lượng carbon monoxide. Ba khu vực quy trình, gồm lò cải biến hơi/metan, khu vực loại bỏ carbon dioxide và khu vực cold box, đã được lắp đặt các mô-đun MVC."))
    b.append(p("<b>Chiến lược điều khiển.</b> Mục tiêu điều khiển thứ nhất là tối đa hóa lưu lượng hơi và khí nạp tới lò cải biến hơi/metan đồng thời tối ưu hóa vận hành của cold box và các thiết bị quy trình khác. Mục tiêu điều khiển thứ hai là loại bỏ carbon dioxide khỏi carbon monoxide và tối ưu hóa methane cùng carbon dioxide đồng thời đáp ứng các thông số kỹ thuật của sản phẩm carbon monoxide."))
    b.append(p("MVC là công nghệ điều khiển đa biến phi tuyến và tối ưu hóa kinh tế, kết hợp các thuật toán dự báo và thích ứng được suy ra từ các mô phỏng nghiêm ngặt và các thử nghiệm thực địa được hiệu chỉnh để khớp với hiệu năng thực tế của nhà máy. MVC nằm trong một trạm làm việc Windows 2000 hoặc RISC, được nối giao tiếp hoặc tích hợp trong hệ thống điều khiển của nhà máy."))
    b.append(p("<b>Kinh tế.</b> MVC đã đạt được mức tăng ròng về sản lượng carbon monoxide bằng cách tăng năng suất và tối đa hóa thông lượng nhà máy. Các lần dừng nhà máy không theo lịch trình đã giảm, trong khi chất lượng sản phẩm carbon monoxide được cải thiện nhờ hiệu năng tốt hơn của cold box."))
    b.append(p("<b>Lắp đặt thương mại.</b> Công nghệ này đã được triển khai tại một nhà máy trong nước."))
    b.append(p("<b>Đơn vị cấp phép.</b> GE Energy, Optimization and Control."))
    b.append(fig(1, F.fig_f181()))

    # -------------------- Terephthalic acid (PDF p. 207, Honeywell)
    b.append(p("<b>Axit terephthalic</b>"))
    b.append(p("<b>Ứng dụng.</b> Các ứng dụng điều khiển tiên tiến được áp dụng cho cả hai khu vực axit terephthalic thô (CTA) và axit terephthalic tinh chế (PTA), bao gồm các lò phản ứng và thiết bị kết tinh CTA, tháp sấy khô CTA, các lò phản ứng hydro hóa PTA, các thiết bị kết tinh PTA và lò gia nhiệt dầu nóng. Các Profit Controller dựa trên Công nghệ Điều khiển Dự báo Đa biến Robust (RMPCT) được dùng trong các ứng dụng này để điều khiển và tối ưu hóa trực tuyến. Thuật toán điều khiển tiên tiến này giảm thiểu yêu cầu chỉnh định và duy trì điều khiển tốt trong điều kiện thay đổi và khi có sai số mô hình. Việc nhận dạng mô hình, xây dựng bộ điều khiển, thử nghiệm và mô phỏng đều có sẵn trong môi trường Windows. Các Profit Controller riêng lẻ này có thể được tích hợp động bằng cách dùng một Profit Optimizer cấp cao để phối hợp các chiến lược điều khiển trong toàn khu phức hợp."))
    b.append(p("<b>Chiến lược.</b> Các Profit Controller được áp dụng cho từng khu vực chính của các khu vực nhà máy CTA và PTA."))
    b.append(p("<b>Lò phản ứng và thiết bị kết tinh CTA.</b> Bộ điều khiển sẽ tối đa hóa sản lượng CTA trong các ràng buộc của thiết bị và điều khiển các thông số chất lượng then chốt, bao gồm 4-CBA và độ quang. Bộ điều khiển điều chỉnh tỷ lệ không khí trên nạp liệu của lò phản ứng và thiết bị kết tinh, các tỷ lệ chất xúc tác/nạp liệu và dung môi/nạp liệu, cũng như việc rút nước để duy trì nhiệt độ, áp suất, O2 dư, nồng độ CO/CO2 và hàm lượng nước trong lò phản ứng."))
    b.append(p("<b>Tháp sấy khô CTA.</b> Bộ điều khiển sẽ tối đa hóa thu hồi axit acetic trong các ràng buộc của tháp. Bộ điều khiển điều chỉnh dòng hồi lưu và hơi của tháp để duy trì hàm lượng nước ổn định ở đáy tháp và giảm thiểu thất thoát axit acetic ở dòng đỉnh."))
    b.append(p("<b>Lò phản ứng hydro hóa và thiết bị kết tinh PTA.</b> Bộ điều khiển sẽ điều khiển hàm lượng 4-CBA của PTA thông qua điều khiển tỷ lệ hydro trên nạp liệu CTA, cũng như mức và áp suất của lò phản ứng."))
    b.append(p("Các điều khiển áp suất thiết bị kết tinh PTA được điều chỉnh để duy trì chênh lệch áp suất (delta-P) mong muốn giữa các thiết bị kết tinh kề nhau và giảm thiểu thất thoát nước đã khử khoáng."))
    b.append(p("<b>Lò gia nhiệt dầu nóng.</b> Bộ điều khiển sẽ điều khiển nhiệt độ đầu ra của lò và O2 dư trong lò, đồng thời giảm thiểu sử dụng khí nhiên liệu."))
    b.append(p("<b>Kinh tế.</b> Lợi ích từ việc triển khai điều khiển tiên tiến đến từ tăng tốc độ sản xuất trong toàn khu phức hợp và giảm tiêu thụ nguyên liệu thô, p-xylene, axit acetic và tiện ích. Thời gian thu hồi vốn của các dự án thường nằm trong khoảng 5 và12 tháng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Các điều khiển này đã được triển khai tại hơn chín thiết bị."))
    b.append(p("<b>Đơn vị cấp phép.</b> Honeywell Industry Solutions."))

    # ---------------- Terephthalic acid (PDF p. 208, IntellOpt APC)
    b.append(p("<b>Axit terephthalic</b>"))
    b.append(p("<b>Ứng dụng.</b> Công nghệ Điều khiển Quy trình Tiên tiến (APC) của IntellOpt bao phủ toàn diện các khu vực quy trình gồm pha trộn nạp liệu, lò phản ứng oxy hóa, thiết bị sấy khô, lò gia nhiệt dầu nóng, pha trộn nạp liệu dạng bùn và lò phản ứng hydro hóa PTA, nhằm cải thiện khả năng sinh lời đồng thời tuân thủ các giới hạn an toàn."))
    b.append(p("<b>Chiến lược.</b> Các ứng dụng APC cho thiết bị TA/PTA gồm các điều khiển điều chỉnh tiên tiến trên cơ sở DCS, kết hợp với Điều khiển Dự báo Đa biến (MVPC) dựa trên GMAXC™ cho các lò phản ứng oxy hóa TA. Các chiến lược điều khiển điển hình gồm:"))
    b.append(p("• Điều khiển chuẩn bị nạp liệu TA: Duy trì nồng độ chất xúc tác trong nạp liệu và mức của bình nạp liệu."))
    b.append(p("• MVPC lò phản ứng oxy hóa TA: Duy trì các chất lượng sản phẩm (4CBA và Transparency), oxy dư, tốc độ cháy và nhiệt độ lò phản ứng bằng cách đồng thời điều chỉnh tốc độ nạp liệu, tốc độ không khí, mức lò phản ứng, áp suất lò phản ứng và tốc độ rút nước."))
    b.append(p("• APC thiết bị sấy khô: Điều khiển logic mờ để giảm thiểu thất thoát axit ở dòng đỉnh và duy trì nồng độ nước trong dòng axit đáy."))
    b.append(p("• Điều khiển lò gia nhiệt dầu nóng: Duy trì nhiệt độ đầu ra của lò gia nhiệt và oxy dư."))
    b.append(p("• Điều khiển nạp liệu bùn PTA: Duy trì mức bình bùn và tỷ lệ phần trăm chất rắn trong nạp liệu bùn."))
    b.append(p("• Giảm thiểu năng lượng gia nhiệt sơ bộ nạp liệu PTA: Tối đa hóa thu hồi năng lượng từ các dòng quy trình đồng thời duy trì nhiệt độ nạp liệu lò phản ứng."))
    b.append(p("• Điều khiển mức thiết bị kết tinh: Logic xả van với tần suất và mức độ do người dùng chọn để tránh tắc nghẽn đường ống."))
    b.append(p("• Điều khiển lò phản ứng hydro hóa PTA: Duy trì chuyển hóa mong muốn của 4CBA thông qua điều khiển thích hợp mức, áp suất và nồng độ hydro của lò phản ứng."))
    b.append(p("<b>Kinh tế.</b> Thời gian thu hồi vốn khoảng 6–9 tháng, với các cải thiện về công suất nạp liệu, giảm tiêu thụ axit acetic (tốc độ cháy), chất lượng sản phẩm ổn định và giảm tiêu thụ năng lượng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được triển khai trên sáu thiết bị."))
    b.append(p("<b>Tài liệu tham khảo.</b> “APC Improves TA/PTA Plant Profits,” Hydrocarbon Processing, tháng 10 năm 1997."))
    b.append(p("<b>Đơn vị cấp phép.</b> Intelligent Optimization Group."))
    b.append(fig(2, F.fig_f182()))

    # --------- Terephthalic acid dehydrator (fuzzy logic controller) (p. 209)
    b.append(p("<b>Thiết bị sấy khô axit terephthalic (bộ điều khiển logic mờ)</b>"))
    b.append(p("<b>Ứng dụng.</b> Bộ Điều khiển Logic Mờ (Z-Way) của IntellOpt mô hình hóa sự bất định bằng cách chuyển các nguyên tắc heuristic và kinh nghiệm vận hành thành một mô hình định lượng để điều khiển nhiệt độ đỉnh."))
    b.append(p("<b>Chiến lược.</b> Thiết bị sấy khô đẳng áp TA cần điều khiển chặt chẽ không chỉ nhiệt độ các khay đỉnh mà còn cả chênh lệch nhiệt độ giữa hai khay cụ thể và nhạy. Z-Way:"))
    b.append(p("• Cho phép lựa chọn (trực tuyến) các cặp khay để điều khiển nhiệt độ"))
    b.append(p("• Mô hình hóa các độ lệch nhiệt độ khay định tính so với mục tiêu (như high, high-high, low, low-low) thành các khả năng toán học (hàm thuộc)"))
    b.append(p("• Mô hình hóa tốc độ thay đổi định tính của nhiệt độ khay (như tăng hoặc giảm) thành các khả năng toán học (hàm thuộc)"))
    b.append(p("• Chuyển nhiệt độ khay và độ dốc của chúng thành các giá trị độ tin cậy định lượng để suy luận luật"))
    b.append(p("• Đánh giá/tính toán tất cả các luật (ví dụ: Nếu nhiệt độ khay đỉnh cao và tốc độ nhiệt độ khay đỉnh đang tăng thì tăng dòng hồi lưu ở mức trung bình.)"))
    b.append(p("• Kết hợp kết luận của tất cả các luật (các luật khác nhau có thể đưa ra kết luận khác nhau cho cùng một quan sát)"))
    b.append(p("• Chuyển kết luận thành một số định lượng cho sự thay đổi của giá trị cài đặt lưu lượng hồi lưu."))
    b.append(p("Các cải tiến khác, chẳng hạn như thay đổi tích lũy tối đa của lưu lượng hồi lưu trong một khoảng thời gian xác định (để xử lý độ trễ quy trình) và các tính năng chờ-giữ, đã được bổ sung vào thuật toán Z-Way nhằm giảm thiểu điều chỉnh trong khi vẫn cho phép thiết bị sấy khô ổn định."))
    b.append(p("<b>Kinh tế.</b> Cải thiện ổn định quy trình và giảm hiện tượng cuốn theo axit acetic ở dòng đỉnh. Ngoài ra, giảm chi phí kỹ thuật vì không cần thử nghiệm tại nhà máy để xây dựng mô hình động (thường dùng trong công nghệ MVPC). Công nghệ Z-Way dường như lấp đầy khoảng trống giữa điều khiển điều chỉnh tiên tiến điển hình (không đủ cho quy trình này) và MVPC (quá tốn kém)."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được triển khai trên ba thiết bị sấy khô axit terephthalic đẳng áp"))
    b.append(p("<b>Đơn vị cấp phép.</b> Intelligent Optimization Group."))
    b.append(fig(3, F.fig_f183()))

    return "".join(b)


def body_en():
    b = []

    # ---------------------------- Syngas generation plant (PDF p. 206)
    b.append(p("<b>Syngas generation plant</b>"))
    b.append(p("<b>Application.</b> MVC-based advanced process control has been applied to optimize steam and gas flows to the steam/methane reformer, resulting in increased carbon monoxide production. Three process areas, the steam/methane reformer, carbon dioxide removal and cold box areas have MVC modules installed."))
    b.append(p("<b>Control strategy.</b> The first control objective is to maximize steam and feed gas flow to the steam/methane reformer while optimizing operation of the cold box and other process units. The second control objective is to remove the carbon dioxide from carbon monoxide and optimize the methane and carbon dioxide while meeting the carbon monoxide product specifications."))
    b.append(p("MVC is a nonlinear multivariable control and economic optimization technology that incorporates predictive and adaptive algorithms derived from rigorous simulations and field tests calibrated to match actual plant performance. MVC resides within a Windows 2000 or RISC workstation interfaced to or integrated within the plant control system."))
    b.append(p("<b>Economics.</b> MVC has achieved a net increase in carbon monoxide production by increasing yield and maximizing plant throughput. Unscheduled plant shut-downs have been reduced while improving carbon monoxide product quality through better cold box performance."))
    b.append(p("<b>Commercial installation.</b> This technology has been implemented at one domestic plant."))
    b.append(p("<b>Licensor.</b> GE Energy, Optimization and Control."))
    b.append(fig(1, F.fig_f181()))

    # -------------------- Terephthalic acid (PDF p. 207, Honeywell)
    b.append(p("<b>Terephthalic acid</b>"))
    b.append(p("<b>Application.</b> Advanced control applications are applied to both the crude terephthalic acid (CTA) and purified terephthalic acid (PTA) sections, including the CTA reactors and crystallizers, the CTA dehydration tower, the PTA hydrogenation reactors, PTA crystallizers and hot oil furnace. Profit Controllers based on Robust Multivariable Predictive Control Technology (RMPCT) are used in these applications for online control and optimization. This advanced control algorithm minimizes tuning requirements and maintains good control under changing conditions and model error. Model identification, controller building, testing and simulation are available in the Windows environment. These individual Profit Controllers can be dynamically integrated by using an upper-level Profit Optimizer to coordinate control strategies across the complex."))
    b.append(p("<b>Strategy.</b> Profit Controllers are applied to each of the major areas of the CTA and PTA plant sections."))
    b.append(p("<b>CTA reactors and crystallizers.</b> The controller will maximize CTA production subject to unit constraints and control key quality specs including 4-CBA and optical density. The controller adjusts reactor and crystallizer air to feed ratios, catalyst/feed and solvent/ feed ratios, and water withdrawal to maintain reactor temperature, pressure, excess O2, CO/CO2 concentration and water content."))
    b.append(p("<b>CTA dehydrator tower.</b> The controller will maximize acetic acid recovery subject to tower constraints. The controller adjusts tower reflux and steam to maintain stable water content in the tower bottoms and minimize loss of acetic acid overhead."))
    b.append(p("<b>PTA hydrogenation reactors and crystallizers.</b> The controller will control the PTA 4-CBA content by control of the hydrogen to CTA feed, and reactor level and pressure."))
    b.append(p("PTA crystallizer pressure controls are adjusted to maintain the desired delta-P across adjacent crystallizers and minimize loss of demineralized water."))
    b.append(p("<b>Hot oil furnace.</b> The controller will control furnace outlet temperature and furnace excess O2 and minimize fuel gas usage."))
    b.append(p("<b>Economics.</b> Benefits from implementing advanced controls come from increased production rate across the complex, and reduced consumption of raw materials, p-xylene, acetic acid and utilities. Paybacks from projects are typically between 5 and12 months."))
    b.append(p("<b>Commercial installations.</b> These controls have been implemented on over nine units."))
    b.append(p("<b>Licensor.</b> Honeywell Industry Solutions."))

    # ---------------- Terephthalic acid (PDF p. 208, IntellOpt APC)
    b.append(p("<b>Terephthalic acid</b>"))
    b.append(p("<b>Application.</b> IntellOpt’s Advanced Process Control (APC) technology comprehensively covers the process areas of feed mix, oxidation reactors, dehydrator, hot oil heater, slurry feed mix and PTA hydrogenation reactor, to improve profitability while honoring safety limits."))
    b.append(p("<b>Strategy.</b> The TA/PTA unit APC applications are composed of DCS-based advanced regulatory controls, coupled with GMAXC™-based Multivariable Predictive Control (MVPC) of the TA oxidation reactors. Typical control strategies include:"))
    b.append(p("• TA Feed Preparation Control: Maintain the catalyst concentration in the feed, and the feed drum level."))
    b.append(p("• TA Oxidation Reactors MVPC: Maintain the product qualities (4CBA and Transparency), excess oxygen, burn rate and reactor temperatures by simultaneously adjusting the feed rate, air rate, reactor level, reactor pressure and water withdrawal rate."))
    b.append(p("• Dehydrator APC: Fuzzy Logic Control to minimize acid loss in the overhead and maintain water concentration in the bottoms acid stream."))
    b.append(p("• Hot Oil Heater Control: Maintain the heater outlet temperature and excess oxygen."))
    b.append(p("• PTA Slurry Feed Control: Maintain slurry drum level and percent solids in slurry feed."))
    b.append(p("• PTA Feed Preheat Energy Minimization: Maximize energy recovery from process streams while maintaining reactor feed temperature."))
    b.append(p("• Crystallizer Level Control: Valve flushing logic with user selectable frequency and severity to avoid line pluggage."))
    b.append(p("• PTA Hydrogenation Reactor Control: Maintain desired conversion of 4CBA by proper control of reactor level, pressure and hydrogen concentrations."))
    b.append(p("<b>Economics.</b> Payback period is about 6–9 months, with improvements in feed rate capacity, lower acetic acid consumption (burn rate), stable product qualities and lower energy consumption."))
    b.append(p("<b>Commercial installations.</b> This technology has been implemented on six units."))
    b.append(p("<b>Reference.</b> “APC Improves TA/PTA Plant Profits,” Hydrocarbon Processing, October 1997."))
    b.append(p("<b>Licensor.</b> Intelligent Optimization Group."))
    b.append(fig(2, F.fig_f182()))

    # --------- Terephthalic acid dehydrator (fuzzy logic controller) (p. 209)
    b.append(p("<b>Terephthalic acid dehydrator (fuzzy logic controller)</b>"))
    b.append(p("<b>Application.</b> IntellOpt’s Fuzzy Logic Controller (Z-Way) models uncertainty by converting operating heuristics and experience into a quantifiable model for top temperature control."))
    b.append(p("<b>Strategy.</b> The TA azeotropic dehydrator requires tight control of not only top tray temperatures, but also of the temperature difference between two specific and sensitive trays. The Z-Way:"))
    b.append(p("• Allows (online) selection of tray pairs for temperature control"))
    b.append(p("• Models the qualitative tray temperature deviations from their targets (such as high, high-high, low, low-low) into mathematical possibilities (membership functions)"))
    b.append(p("• Models the qualitative rate of change of tray temperatures (such as up or down) into mathematical possibilities (membership functions)"))
    b.append(p("• Fuzzifies the tray temperatures and their slopes into quantitative confidence values for rule inferencing"))
    b.append(p("• Evaluates/computes all rules (e.g., If top tray temperature is high and rate of the top tray temperature is up then, increase reflux by a medium amount.)"))
    b.append(p("• Combines the conclusion of all rules (different rules can have different conclusions for the same observations)"))
    b.append(p("• Defuzzifies the conclusion into a quantitative number for change in the reflux flow setpoint."))
    b.append(p("Other enhancements, such as maximum cumulative change of reflux flow in a specified time period (to take care of process delays), and wait-and-hold features were added in the Z-Way algorithm to minimize adjustments while allowing the dehydrator to settle down."))
    b.append(p("<b>Economics.</b> Improvements in process stabilization and reduction of acetic acid carryover in the overhead. Also, reduced engineering costs as plant testing for dynamic models (typically used in MVPC technology) are not required. Z-Way technology appears to fill the technology gap between typical advanced regulatory control (not sufficient for this process) and MVPC (too costly)."))
    b.append(p("<b>Commercial installations.</b> This technology has been implemented on three terephthalic acid azeotropic dehydrators"))
    b.append(p("<b>Licensor.</b> Intelligent Optimization Group."))
    b.append(fig(3, F.fig_f183()))

    return "".join(b)
