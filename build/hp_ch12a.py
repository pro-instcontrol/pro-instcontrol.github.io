# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 12 (PDF pp. 100-103).

Printed entries: "Methanol plant" (with its continued portion on p. 101),
"Middle distillate pool management" (p. 102) and "MTBE" (p. 103).  The three
figures are simplified vector redrawings, not facsimiles of the printed
diagram, screenshot or control schematic.
"""
from hp_common import fig, note, p

import hpfig12 as F


def body_vi():
    b = []

    # ------------------------------------ Methanol plant (PDF pp. 100-101)
    b.append(p("<b>Nhà máy methanol</b>"))
    b.append(p("Ứng dụng. Công nghệ MVC áp dụng được trong một nhà máy methanol ở nhiều khu vực quy trình: cải tạo hơi nước, cải tạo tự nhiệt, chuyển hóa methanol, điều khiển vòng xả/tuần hoàn và tinh chế methanol. Mục tiêu của điều khiển đa biến là giảm thiểu biến động nhiệt độ đầu ra của các lò cải tạo chính, tối ưu hóa mức trượt methane và đạt được tỷ lệ điều khiển tốt hơn giữa hơi nước và oxy với liệu cấp vào lò cải tạo tự nhiệt, từ đó tối đa hóa chuyển hóa thành methanol và tối ưu hóa tốc độ tuần hoàn ở mức nung giảm."))
    b.append(p("Chiến lược điều khiển. MVC cung cấp điều khiển tối ưu cho nhiệt độ đầu ra của lò cải tạo chính, tỷ lệ liệu gas với oxy và hơi nước trong lò cải tạo tự nhiệt, và độ chuyển hóa thành methanol trong lò chuyển hóa. Việc tối ưu hóa này sẽ tăng sản lượng methanol, giảm mức nung của lò cải tạo hơi nước và kéo dài tuổi thọ chất xúc tác. Biến động nhiệt độ đầu ra của lò cải tạo chính được giảm thiểu bằng cách điều chỉnh áp suất gas nhiên liệu hỗn hợp cấp tới lò cải tạo chính, đồng thời tính đến biến động giá trị nhiệt của gas nhiên liệu hỗn hợp. Điều này ngăn lò cải tạo chính bị quá nhiệt và kéo dài tuổi thọ ống. Trong lò cải tạo tự nhiệt, mục tiêu chính là duy trì độ chuyển hóa methane cao ở nhiệt độ đầu ra cao. Có thể đạt độ chuyển hóa methanol cao hơn trong các lò chuyển hóa methanol bằng cách duy trì nhiệt độ phản ứng ở mức cao tối ưu, vì nhiệt độ phản ứng thấp làm giảm tốc độ phản ứng một cách không tương xứng. MVC của GE Drives &amp; Controls sẽ dự báo hành vi chuyển hóa trong tương lai, tỷ lệ S (tỷ lệ mol của hydro trừ carbon dioxide trên carbon monoxide cộng carbon dioxide) ở đầu vào lò chuyển hóa và nhiệt độ giường trong lò cải tạo tự nhiệt, giúp vận hành gần hơn với nhiệt độ giường thiết kế tối đa. Trong các lò chuyển hóa methanol dập nhanh, phân bố nhiệt độ được tối ưu bằng cách điều chỉnh lưu lượng dập để tạo độ chuyển hóa thành methanol lớn nhất. Một sơ đồ điều khiển tiên tiến dựa trên mô hình của MVC cho phép các lò chuyển hóa vận hành gần hơn với trạng thái cân bằng. Điều khiển MVC áp dụng cho khu vực tinh chế methanol cải thiện chất lượng và thu hồi sản phẩm đồng thời giảm thiểu nhu cầu hơi nước. Tối ưu hóa kinh tế trực tuyến do GE cung cấp tối đa hóa doanh thu nhà máy bằng cách sản xuất methanol với chất lượng tối ưu ở chi phí năng lượng giảm. MVC là công nghệ điều khiển đa biến phi tuyến và tối ưu hóa kinh tế, tích hợp các thuật toán dự báo và thích ứng bắt nguồn từ các mô phỏng chặt chẽ và thử nghiệm thực địa được hiệu chỉnh để khớp với hiệu năng thực tế của nhà máy. MVC vận hành ở chế độ tối ưu hóa, trong đó các biến được điều khiển tối ưu được xác định, tiếp theo là các động tác tối ưu của biến thao tác,"))

    # -------------------------------------------- continued (PDF p. 101)
    b.append(p("<b>Nhà máy methanol, tiếp theo</b>"))
    b.append(p("Hoặc ở chế độ chỉ điều khiển, MVC đẩy nhà máy tới các ràng buộc với các mục tiêu biến được điều khiển tối ưu đã được xác định trước. MVC nằm trong máy trạm Windows 2000 hoặc RISC, kết nối hoặc tích hợp trong hệ thống điều khiển của nhà máy."))
    b.append(p("Kinh tế. MVC đã giảm biến động nhiệt độ đầu ra của lò cải tạo chính từ ±8°F xuống ±2°F và giảm chênh lệch nhiệt độ trong các ống đứng từ ±24°F xuống ±5°F. Việc lắp đặt MVC đã giảm tiêu thụ năng lượng ròng 1,8% và tăng sản lượng methanol 0,7%. Công nghệ MVC kéo dài tuổi thọ của các ống lò cải tạo chính và chất xúc tác."))
    b.append(p("Lắp đặt thương mại. Công nghệ này đã được lắp đặt và chứng minh tại một nhà máy methanol trong nước, và đã được triển khai tại hai cơ sở ammonia và một cơ sở syngas."))
    b.append(p("Đơn vị cấp phép. GE Energy, Optimization and Control."))
    b.append(fig(1, F.fig_f121()))

    # -------------------------- Middle distillate pool management (p. 102)
    b.append(p("<b>Quản lý kho chất trung gian</b>"))
    b.append(p("Ứng dụng. Sử dụng quang phổ hồng ngoại gần (NIR) như một phòng thí nghiệm trực tuyến để cung cấp thông tin chất lượng theo thời gian thực cho các hệ thống điều khiển và tối ưu hóa đa biến của các thiết bị pha trộn chất trung gian."))
    b.append(p("Chiến lược. • Phân tích các thành phần pha trộn trong kho chất trung gian và dầu gasoil thương phẩm cùng dầu sưởi • Xác định chất lượng tần số cao: số cetane, chỉ số cetane, % chất chưng cất ở 300°C, 350°C, 370°C, điểm chớp cháy, điểm đông đặc, điểm mây, CFPP, tỷ trọng riêng, độ nhớt ở 40°C, % polyaromatics • Chỉ số pha trộn cho các tính chất phi tuyến của thành phần pha trộn • Đáp ứng phụ gia cho chất tăng số cetane và chất cải thiện độ chảy."))
    b.append(p("Kinh tế. • Phân tích tần số cao để chứng nhận trực tuyến các sản phẩm thương phẩm • Giảm thiểu tặng chất lượng trên dầu gasoil động cơ và dầu sưởi thương phẩm • Giảm thiểu chất tăng số cetane và phụ gia CFPP • Tối ưu hóa kho chất trung gian theo thời gian thực."))
    b.append(p("Lắp đặt thương mại. TOPNIR được dùng để giám sát/điều khiển pha trộn xăng tại 20 nhà máy lọc dầu trên toàn thế giới."))
    b.append(p("Đơn vị cấp phép. Technip France thay mặt Topnir Systems."))
    b.append(fig(2, F.fig_f122()))

    # ------------------------------------------------------- MTBE (p. 103)
    b.append(p("<b>MTBE</b>"))
    b.append(p("Ứng dụng. Methyl tertiary butyl ether (MTBE) được sản xuất bằng cách cho methanol phản ứng với isobutylene. Nhờ hàm lượng oxy và các tính chất mong muốn khác, MTBE là thành phần quan trọng trong chiến lược sản xuất xăng tái pha chế của nhiều nhà máy lọc dầu."))
    b.append(p("Chiến lược. Một số thiết kế thiết bị MTBE thương mại khác nhau đáng kể về cả cấu hình lò phản ứng và dãy phân đoạn. Vì vậy, các chiến lược điều khiển tiên tiến cần được điều chỉnh riêng cho từng lắp đặt cụ thể. Sau đây là các mô-đun điều khiển tiên tiến tiêu biểu được sử dụng:"))
    b.append(p("Điều khiển lò phản ứng • Tối đa hóa tốc độ nạp hỗn hợp butene theo các ràng buộc • Điều khiển tỷ lệ methanol trên isobutylene • Điều khiển thời gian lưu của lò phản ứng (nhà máy nhiều lò phản ứng) • Điều khiển nhiệt độ phản ứng • Điều khiển tỷ lệ chuyển hóa tổng thể."))
    b.append(p("Điều khiển tháp phân đoạn • Điều khiển thành phần sản phẩm MTBE (methanol trong MTBE) • Điều khiển nước của máy chiết methanol • Điều khiển đưa trước cho tháp phân đoạn methanol (methanol tuần hoàn)."))
    b.append(p("Kinh tế. Điều khiển tiên tiến cho quy trình MTBE mang lại các lợi ích sau: • Tăng công suất thiết bị MTBE theo các ràng buộc vận hành • Chất lượng MTBE đồng nhất hơn • Ổn định vận hành tốt hơn • Giảm hình thành sản phẩm phụ • Đáp ứng linh hoạt hơn với điều kiện thị trường thay đổi."))
    b.append(p("Lắp đặt thương mại. Các điều khiển tiên tiến này đã được triển khai trên một thiết bị MTBE."))
    b.append(p("Đơn vị cấp phép. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(3, F.fig_f123()))

    return "".join(b)


def body_en():
    b = []

    # ------------------------------------ Methanol plant (PDF pp. 100-101)
    b.append(p("<b>Methanol plant</b>"))
    b.append(p("Application. MVC technology is applicable in a methanol plant in several process areas: steam reforming, autothermal reforming, methanol conversion, purge/recycle loop control and methanol purification. The objective for multivariable control is to minimize variation in outlet temperature of primary reformers, optimize methane slippage and achieve better ratio control of steam and oxygen to feed in the autothermal reformer, thereby maximizing conversion to methanol and optimizing recycle rate at lowered firing rates."))
    b.append(p("Control strategy. MVC provides optimal control of the primary reformer outlet temperature, the feed gas to oxygen and steam ratios in the autothermal reformer and conversion to methanol in the converter. This optimization will increase methanol production, reduce stream reformer firing rates and extend catalyst life. The primary outlet temperature variation is minimized by manipulating the mixed fuel gas pressure to the primary reformer, while considering fluctuations in the mixed fuel gas heating value. This prevents the primary reformer from overheating and extends tube life. In the autothermal reformer, the main goal is to maintain high methane conversion at high exit temperature. Higher methanol conversion can be achieved in the methanol converters by maintaining the reaction temperature at an optimally high value since lower reaction temperature reduces the reaction rate disproportionately. GE Drives &amp; Controls’ MVC will predict future conversion behavior, S-ratio (mole ratio of hydrogen less carbon dioxide to carbon monoxide plus carbon dioxide) at the converter inlet and bed temperatures in the autothermal reformer, making it possible to operate closer to maximum design bed temperatures. In quenched methanol converters, the temperature profile is optimized by manipulating the quench rates to produce the maximum conversion to methanol. An MVC model-based advanced control scheme allows the converters to operate closer to equilibrium. MVC control applied to the methanol purification section improves product quality and recovery while minimizing steam demand. Online economic optimization offered by GE maximizes plant revenue by producing optimal quality methanol at reduced energy cost. MVC is a nonlinear multivariable control and economic optimization technology that incorporates predictive and adaptive algorithms derived from rigorous simulations and field tests calibrated to match actual plant performance. MVC operates in the optimization mode where the optimal controlled variables are determined, followed by the optimal manipulated variable moves, or alternatively,"))

    # -------------------------------------------- continued (PDF p. 101)
    b.append(p("<b>Methanol plant, continued</b>"))
    b.append(p("Controller-only mode to push the plant to its constraints given predetermined, optimal-controlled variable targets. MVC resides within a Windows 2000 or RISC workstation interfaced to or integrated within the plant control system."))
    b.append(p("Economics. MVC has reduced primary reformer outlet temperature variation from ±8°F to ±2°F and has decreased temperature difference in the riser tubes from ±24°F to ±5°F. MVC installation has lowered net energy consumption by 1.8% and increased methanol production by 0.7%. MVC technology extends lives of the primary reformer tubes and the catalyst."))
    b.append(p("Commercial installation. This technology has been installed and proven in a domestic methanol plant and has been implemented on two ammonia and one syngas facilities."))
    b.append(p("Licensor. GE Energy, Optimization and Control."))
    b.append(fig(1, F.fig_f121()))

    # -------------------------- Middle distillate pool management (p. 102)
    b.append(p("<b>Middle distillate pool management</b>"))
    b.append(p("Application. Use of near infrared spectroscopy (NIR) as an inline laboratory to deliver real-time quality information to the multivariable control and optimization systems of middle distillate blenders."))
    b.append(p("Strategy. • Analysis of middle distillate pool blend components and of commercial gas oil and heating oil • High-frequency quality determinations: cetane number, cetane index, % distillate at 300°C, 350°C, 370°C, flash point, pour point, cloud point, CFPP, specific gravity, viscosity at 40°C, % polyaromatics • Blend indices for nonlinear properties of blend components • Additives response for cetane booster and flow improver."))
    b.append(p("Economics. • High-frequency analysis for inline certification of commercial products • Minimal quality giveaway on commercial motor gas oil and heating oil • Minimization of cetane booster and CFPP additives • Real-time middle distillate pool optimization."))
    b.append(p("Commercial installations. TOPNIR is used to monitor/control gasoline blending in 20 refineries worldwide."))
    b.append(p("Licensor. Technip France on behalf of Topnir Systems."))
    b.append(fig(2, F.fig_f122()))

    # ------------------------------------------------------- MTBE (p. 103)
    b.append(p("<b>MTBE</b>"))
    b.append(p("Application. Methyl tertiary butyl ether (MTBE) is produced by reacting methanol and isobutylene. Due to its oxygen content and other desirable properties, MTBE is an important component in many refiners’ strategies to produce reformulated gasoline."))
    b.append(p("Strategy. Several commercial MTBE unit designs differ quite significantly in both reactor and fractionation train design. Thus, the advanced control strategies should be tailored to each specific installation. The following are representative of the advanced control modules utilized:"))
    b.append(p("Reactor controls • Mixed butenes feedrate maximization against constraints • Methanol-to-isobutylene ratio control • Reactor residence time control (multiple reactor plant) • Reaction temperature control • Overall conversion rate control."))
    b.append(p("Fractionator controls • MTBE product composition control (methanol in MTBE) • Methanol extractor water control • Methanol fractionator feedforward control (recycle methanol)."))
    b.append(p("Economics. Advanced control of the MTBE process provides the following benefits: • Increased MTBE unit capacity against operating constraints • More consistent MTBE quality • Improved operating stability • Reduced by-product formation • More flexible response to changing market conditions."))
    b.append(p("Commercial installations. These advanced controls have been implemented on one MTBE unit."))
    b.append(p("Licensor. Yokogawa Corporation of America, Systems Division."))
    b.append(fig(3, F.fig_f123()))

    return "".join(b)
