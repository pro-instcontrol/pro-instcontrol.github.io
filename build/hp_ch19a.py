# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 19 (PDF p. 215).

The single printed entry is "Waste incinerator load optimization". Figure 19.1
is a simplified vector redrawing of the printed allocation diagram; web
navigation strips and sponsor banners are omitted.
"""
from hp_common import p, fig
import hpfig19 as F


def body_vi():
    b = []
    b.append(p("<b>Tối ưu tải lò đốt chất thải</b>"))
    b.append(p("<b>Ứng dụng.</b> Ứng dụng tối ưu tải lò đốt chất thải của IntellOpt dùng hệ chuyên gia Gensym/G2 kết hợp với bộ tối ưu số nguyên hỗn hợp để tối đa hóa tải cho nhiều lò đốt."))
    b.append(p("<b>Chiến lược.</b> Để thu nhỏ bài toán tổ hợp về kích thước khả thi cho tối ưu hóa thời gian thực, một ứng dụng hệ chuyên gia dựa trên G2 được dùng để suy ra các tổ hợp vận hành được ưu tiên nhất từ điều kiện quy trình hiện có. Sau đó các chế độ này được thiết lập thành các bài toán tối ưu số nguyên hỗn hợp với các ràng buộc sau:"))
    b.append(p("• Chỉ một kết nối lò đốt cho mỗi dòng khí thải"))
    b.append(p("• Chỉ một kết nối lò đốt cho mỗi dòng chất thải lỏng"))
    b.append(p("• Không thể điều chỉnh lưu lượng dòng khí thải"))
    b.append(p("• Ràng buộc tổng lưu lượng khí thải cho mỗi lò đốt"))
    b.append(p("• Ràng buộc tổng lưu lượng chất lỏng cho mỗi lò đốt"))
    b.append(p("• Ràng buộc tổng tải của thành phần chất thải cụ thể"))
    b.append(p("• Ràng buộc pha trộn dòng lỏng và hơi riêng cho từng thiết bị"))
    b.append(p("• Ràng buộc tải nhiệt tổng cho mỗi lò đốt"))
    b.append(p("• Ràng buộc phát thải ống khói lò đốt."))
    b.append(p("Chế độ có giá trị hàm mục tiêu kinh tế cao nhất sau đó được chọn để phân bổ các dòng chất lỏng và hơi vào nhiều lò đốt."))
    b.append(p("<b>Kinh tế.</b> Lợi ích quan sát được nằm ở năng lực xử lý thông lượng chất thải, điều này cũng có thể hỗ trợ sản xuất của các đơn vị thượng nguồn bị giới hạn bởi chất thải sinh ra từ phản ứng phụ. Lợi ích phụ thuộc vào số lượng và loại dòng chất thải cùng số lượng lò đốt."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Ứng dụng này đã được lắp đặt tại một địa điểm."))
    b.append(p("<b>Đơn vị cấp phép.</b> Intelligent Optimization Group."))
    b.append(fig(1, F.fig_f191()))
    return "".join(b)


def body_en():
    b = []
    b.append(p("<b>Waste incinerator load optimization</b>"))
    b.append(p("<b>Application.</b> IntellOpt’s waste incinerator load optimization application uses the Gensym/G2 expert system with a mixed integer optimizer to maximize loading of multiple incinerators."))
    b.append(p("<b>Strategy.</b> To reduce the combinatorial problem to a feasible size for real-time optimization, a G2-based expert system application is used to infer the most preferable operating combinations from the existing process conditions. These modes are then formulated as mixed integer optimization problems with the following constraints:"))
    b.append(p("• Only one incinerator connection per vent flow"))
    b.append(p("• Only one incinerator connection per liquid waste flow"))
    b.append(p("• Vent flowrates cannot be adjusted"))
    b.append(p("• Total vent flow per incinerator constraint"))
    b.append(p("• Total liquid flow per incinerator constraint"))
    b.append(p("• Specific waste component total loading constraint"))
    b.append(p("• Unit-specific liquid and vapor flow mixing constraints"))
    b.append(p("• Total heat load per incinerator constraint"))
    b.append(p("• Incinerator stack emission constraints."))
    b.append(p("The mode offering the highest economic objective function value is then selected for allocating the multiple liquid and vapor streams into multiple incinerators."))
    b.append(p("<b>Economics.</b> Observable benefits are in waste throughput handling capacity, which can also help production of upstream units that are constrained by side-reaction waste production. Benefits would depend on the number and types of waste streams and the number of incinerators."))
    b.append(p("<b>Commercial installations.</b> This application has been installed at one site."))
    b.append(p("<b>Licensor.</b> Intelligent Optimization Group."))
    b.append(fig(1, F.fig_f191()))
    return "".join(b)
