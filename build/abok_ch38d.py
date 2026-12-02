# -*- coding: utf-8 -*-
"""ABOK Unit 38 - prose writer D.

A.10 PC Control, A.11 Control in the Field, A.12 What Next?, A.13
References and Standards, in Vietnamese and English. The integration shell
owns the h2/h3, the earlier sections, the author bio, the source note, the
key terms and the copyright. Each language body has exactly five h4
headings, two figures, one Standards note and one three-item reference list.
"""
from abok_common import h4, p, ul, note, refs, fig
import abokfig38d as F


REFS = [
    "Herb, Samuel M. Understanding Distributed Processor Systems for "
    "Control. ISA, 1999.",
    "Boyer, Stuart A. SCADA: Supervisory Control and Data Acquisition, "
    "3rd edition. ISA, 2004.",
    "Feeley, J., et al. “100 Years of Process Automation.” Control "
    "Magazine. (Vol. XII, No. 12), December 1999 (Special Issue).",
]

STANDARDS = (
    "<i>ANSI/ISA-50 Series, Parts 2-6</i> – Fieldbus Standard for Use in "
    "Industrial Control Systems.<br>"
    "<i>IEC 61158 Series, Parts 1-6</i> – Digital Data Communications for "
    "Measurement and Control – Fieldbus for Use in Industrial Control Systems."
)


def body_vi():
    b = []

    b.append(h4("A.10 Điều khiển bằng PC", "A.10 PC Control"))
    b.append(p("Không nên bỏ qua lĩnh vực các bộ điều khiển PC. Công nghệ "
               "của Microsoft—và khả năng tận dụng công nghệ giá rẻ—đã hiện "
               "diện trong thế giới điều khiển quy trình ngay từ khi PC trở "
               "nên phổ biến. Cho đến gần đây, các bộ điều khiển PC vẫn bị "
               "hạn chế bởi tính dễ tổn thương của các bộ phận chuyển động "
               "mỏng manh, không thực tế trong nhiều môi trường khắc nghiệt "
               "của các ngành công nghiệp quy trình. Tuy nhiên, đây đã trở "
               "thành một thế giới của Microsoft."))
    b.append(p("Thế hệ bộ điều khiển tiếp theo sẽ chịu ảnh hưởng đáng kể "
               "bởi Microsoft. Xu hướng sẽ là hướng tới phần cứng có sẵn trên "
               "thị trường, và xa rời các hệ thống độc quyền. Giá trị gia "
               "tăng từ các nhà cung cấp thiết bị điều khiển sẽ nằm ở phần "
               "mềm, phần mềm này không chỉ cung cấp khả năng điều khiển mà "
               "vẫn phải vượt qua các trở ngại của thời gian thực “thật”. "
               "Cũng sẽ có nhu cầu đáng kể về các tiêu chuẩn ở nhiều nơi để "
               "điều này được hiện thực hóa đầy đủ. Điều này đang diễn ra "
               "nhiều hơn với việc PLC nhường chỗ cho “logic mềm” trong các "
               "ứng dụng tự động hóa nhà máy, nhưng một số ứng dụng quy "
               "trình cũng phù hợp. ARC Advisory Group gọi đây là Open "
               "Control Software (OCS)."))
    b.append(p("Mặc dù điều khiển bằng PC có tiềm năng “giải phóng” người "
               "dùng khỏi việc bị ràng buộc với một nhà cung cấp duy nhất, "
               "vẫn còn một số vấn đề cần cân nhắc về độ bền vững. "
               "“Cấp công nghiệp” cho các quy trình khắc nghiệt hơn nhiều so "
               "với sàn nhà máy, nơi một số bộ điều khiển PC đã thay thế "
               "PLC. Khác với tự động hóa nhà máy vốn thường chia sẻ môi "
               "trường với con người, điều khiển quy trình thường diễn ra "
               "trong bầu khí quyển ăn mòn nguy hiểm cho con người, nơi rung "
               "động thường đáng kể. Thường thì hệ điều hành đa năng của PC "
               "không đủ ổn định để điều khiển. Các hệ thống lắp đặt điều "
               "khiển bằng PC buộc phải xử lý các sự cố treo hệ thống và "
               "khởi động lại ngoài kế hoạch."))
    b.append(p("Khi thị trường điều khiển và tự động hóa tiếp tục phát "
               "triển, các công nghệ được phát triển và trau chuốt bởi các "
               "nhà cung cấp điều khiển dựa trên PC đang tìm đường thâm nhập "
               "vào nhiều nền tảng đa dạng như Compact PCI, VME, PC/104, và "
               "máy tính một bo mạch (SBC) tùy biến."))

    b.append(h4("A.11 Điều khiển tại hiện trường", "A.11 Control in the Field"))
    b.append(p("Chúng ta khép lại vòng lặp, điều trở nên khả thi nhờ sự phát "
               "triển của truyền thông fieldbus kỹ thuật số, đặc biệt là "
               "Foundation Fieldbus. Foundation Fieldbus (xem “Industrial "
               "Networks”) cung cấp các khối chức năng điều khiển, cho phép "
               "một vòng điều khiển hoàn chỉnh tồn tại giữa các bộ phát và "
               "phần tử cuối mà không cần một “hộp” bộ điều khiển cụ thể "
               "(Hình A-13). Với kiến trúc này, một PC có thể được đặt ngay "
               "trên fieldbus và dùng làm trạm làm việc. Điều thú vị là các "
               "thiết bị hiện trường có thể đến từ các nhà cung cấp khác "
               "nhau, bởi vì bất kể nhà cung cấp nào, các khối chức năng "
               "được viết theo cùng một tiêu chuẩn nên chúng dễ dàng trao "
               "đổi thông tin với nhau. Tuy nhiên, nội dung thực tế của các "
               "khối chức năng có thể có những đặc điểm riêng, cho phép các "
               "nhà cung cấp tạo sự khác biệt cho sản phẩm của mình."))
    b.append(fig(13, F.fig_f3813()))
    b.append(p("Khả năng này có thể rất hữu ích trong các ứng dụng độc lập "
               "quy mô nhỏ. Nó cũng cho phép người dùng tích hợp nhiều hệ "
               "thống độc lập riêng biệt vào một hệ thống lớn hơn, với quyền "
               "truy cập từ phòng điều khiển trung tâm. Việc phân mảnh phần "
               "cứng điều khiển có thể phản tác dụng đối với các sơ đồ điều "
               "khiển phối hợp hơn hoặc đa biến. Tuy nhiên, cách bố trí này "
               "không loại trừ việc sử dụng các bộ điều khiển đa biến cho "
               "các chiến lược điều khiển phức tạp hơn. Hiện tại, hạn chế là "
               "chỉ một số ít thiết bị (khoảng sáu) có thể tồn tại trên cùng "
               "một đoạn của bus, và không có liên lạc peer-to-peer tới các "
               "đoạn khác. Cách bố trí này có thể không thực tế cho các ứng "
               "dụng mẻ phức tạp hơn."))
    b.append(p("Các chiến lược điều khiển có thể được phát triển giữa một số "
               "bộ phát và phần tử cuối như thể hiện trong Hình A-14. Mặc dù "
               "một số người lo ngại rằng tính dễ tổn thương của các “tín "
               "hiệu bên trong” của bộ điều khiển nằm trong sự chi phối của "
               "mạng hiện trường, nhưng độ bền vững của các ứng dụng đã lắp "
               "đặt dường như đang xoa dịu những lo ngại đó."))
    b.append(fig(14, F.fig_f3814()))
    b.append(p("Một số công ty van đã đưa ra các thiết kế đặt phép đo lưu "
               "lượng ngang qua van cùng với phép đo nhiệt độ, cấp liệu cho "
               "các chip điều khiển và cung cấp tín hiệu trực tiếp tới bộ "
               "truyền động van—tất cả bên trong nắp chụp của van."))

    b.append(h4("A.12 Tiếp theo là gì?", "A.12 What Next?"))
    b.append(p("Tất nhiên, các công nghệ mới sẽ tiếp tục xuất hiện để khắc "
               "phục các hạn chế, nhưng tôi nghi ngờ rằng bất kỳ loại nào "
               "trong số các loại đã đề cập sẽ biến mất hoàn toàn. Mỗi loại "
               "đều có những ưu điểm rất mạnh tùy theo ứng dụng. Hãy nhớ "
               "rằng luôn luôn chính là ứng dụng, và các chức năng bạn cần, "
               "chứ không phải là các nhãn gọi tên. Tin tốt là ngày nay các "
               "lựa chọn đang ngày càng tăng, và nhìn chung giá đang giảm, "
               "đặc biệt khi bạn xét đến tổng chi phí sở hữu (total cost of "
               "ownership)."))

    b.append(h4("A.13 Tài liệu tham khảo", "A.13 References"))
    b.append(p("Để biết thêm thông tin về sự phát triển của điều khiển, "
               "xem:"))
    b.append(refs(REFS))

    b.append(h4("Tiêu chuẩn", "Standards"))
    b.append(note(STANDARDS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("A.10 PC Control", "A.10 PC Control"))
    b.append(p("Not to be overlooked is the realm of PC controllers. "
               "Microsoft technology—and the ability to take advantage of "
               "the inexpensive technology—has been hovering over the "
               "process control world ever since PCs became so popular. "
               "Until recently PC controllers have been limited by the "
               "vulnerability of delicate moving components, not practical "
               "in many of the harsh environments of the process "
               "industries. Nevertheless, this has become a Microsoft "
               "world."))
    b.append(p("The next generation of controllers will be influenced "
               "significantly by Microsoft. The trend will be towards "
               "off-the-shelf hardware, and away from proprietary systems. "
               "Value added by controls vendors will be to the software, "
               "which will not only provide control capability, but will "
               "still have to overcome the obstacles to “real” real-time. "
               "There will also be a significant need for standards in many "
               "places for this to be fully realized. This is happening "
               "more with PLCs giving way to “soft logic” in factory-"
               "automation applications, but some process applications are "
               "also suitable. ARC Advisory Group refers to this as Open "
               "Control Software (OCS)."))
    b.append(p("Although PC control has the potential to “liberate” the "
               "user from being held hostage by a single supplier, there "
               "are some remaining considerations about robustness. "
               "“Industrial strength” for processes is far more severe than "
               "the factory floor where some PC controllers have replaced "
               "PLCs. Unlike factory automation, which usually shares the "
               "environment with people, process control often occurs in "
               "corrosive atmospheres dangerous to people, where vibration "
               "is frequently significant. Often, the PC's general-purpose "
               "operating system is not stable enough for control. "
               "PC-controlled installations are forced to handle system "
               "crashes and unplanned rebooting."))
    b.append(p("As the control and automation market continues to evolve, "
               "technologies developed and honed by PC-based control "
               "suppliers are finding their way into a diverse range of "
               "platforms such as Compact PCI, VME, PC/104, and custom "
               "single-board computer (SBC)."))

    b.append(h4("A.11 Control in the Field", "A.11 Control in the Field"))
    b.append(p("We complete the circle, which is made possible through the "
               "development of digital fieldbus communications, "
               "particularly Foundation Fieldbus. Foundation Fieldbus (see "
               "“Industrial Networks”) provides control function blocks, "
               "allowing a complete control loop to exist among the "
               "transmitters and end elements without a specific controller "
               "“box” (Figure A-13). With this architecture, a PC can be "
               "placed on the fieldbus itself and used as a workstation. "
               "The neat part is the field devices can come from different "
               "suppliers, because no matter the supplier, the function "
               "blocks are written to the same standard so they readily "
               "communicate with each other. Nevertheless, the actual "
               "content of the function blocks can have unique "
               "characteristics, allowing suppliers to differentiate their "
               "products."))
    b.append(fig(13, F.fig_f3813()))
    b.append(p("This capability can be very useful in small stand-alone "
               "applications. It also allows users to incorporate many "
               "separate stand-alone systems into a larger system, with "
               "access from a central control room. Fragmenting the control "
               "hardware may be counterproductive for more coordinated or "
               "multivariable control schemes. The arrangement, however, "
               "does not preclude the use of multivariable controllers for "
               "more complex control strategies. At present, the limitation "
               "is that only a few devices (about six) can exist on the same "
               "segment of the bus, with no peer-to-peer communication to "
               "other segments. The arrangement may not be practical for "
               "more intricate batch applications."))
    b.append(p("Control strategies can be developed among several "
               "transmitters and end elements as shown in Figure A-14. "
               "Although some have concerns that the vulnerability of "
               "“inner signals” of controllers are at the mercy of the "
               "field network, the robustness of installed applications "
               "seems to be placing those fears to rest."))
    b.append(fig(14, F.fig_f3814()))
    b.append(p("Some valve companies have released designs that have placed "
               "flow measurement across the valve along with temperature "
               "measurement, feeding controller chips and providing a "
               "signal directly to the valve actuator—all inside the bonnet "
               "of the valve."))

    b.append(h4("A.12 What Next?", "A.12 What Next?"))
    b.append(p("Of course new technologies will continually appear to "
               "overcome limitations, but I doubt any one of the types "
               "covered will fully disappear. Each has some very strong "
               "advantages depending upon the application. Remember, it is "
               "always the application, and the functions you need, not the "
               "labels. The good news is that today the choices are "
               "growing, and generally the prices are coming down, "
               "especially when you look at total cost of ownership."))

    b.append(h4("A.13 References", "A.13 References"))
    b.append(p("For further information on the evolution of control see:"))
    b.append(refs(REFS))

    b.append(h4("Standards", "Standards"))
    b.append(note(STANDARDS))

    return "".join(b)
