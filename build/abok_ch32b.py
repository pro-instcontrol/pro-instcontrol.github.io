# -*- coding: utf-8 -*-
"""ABOK Unit 32 - Checkout, System Testing, and Startup.

Final prose module B: sections 32.2.3 through 32.8 (PDF pp.390-397,
printed pp.401-408), in Vietnamese and English. It owns the six-item
reference list of 32.8. The integration shell supplies the title page,
the topic highlights, modules A, the figure, the table, the About the
Author heading and bio, the source note and the copyright line. Each
language body has exactly 13 h4 headings and the same ordered sequence
of markup calls.
"""
from abok_common import h4, p, ul, refs


REFS = [
    "Cable, Mike. Calibration: A Technician Guide. Technician Series. ISA, 2005.",
    "Coggan, D.A. editor. Fundamentals of Industrial Control. Second Edition. "
    "Practical Guides for Measurement and Control Series. ISA, 2005.",
    "GAMP Good Practice Guide - Validation of Process Control Systems. ISPE, 2003.",
    "GAMP Guide for Validation of Automated Systems in Pharmaceutical "
    "Manufacture. ISPE, 2001.",
    "Jeffery, Harley M. Loop Checking: A Technicians Guide. Technician Series. "
    "ISA, 2005.",
    "Whitt, Michael D. Successful Instrumentation and Control Systems Design. "
    "ISA, 2004.",
]


def body_vi():
    b = []

    b.append(h4("32.2.3 Kiểm tra vòng", "32.2.3 Loop Checks"))
    b.append(p("Một vòng dụng cụ là sự kết hợp của các dụng cụ được nối với "
               "nhau để đo và/hoặc điều khiển một biến số quá trình. Sơ đồ "
               "vòng dụng cụ là biểu diễn tổng hợp thông tin của vòng dụng cụ, "
               "chứa tất cả các kết nối điện và đường ống liên quan. Các sơ đồ "
               "vòng dụng cụ được xây dựng theo tiêu chuẩn ISA-5.4-1991 - "
               "Instrument Loop Diagrams. Các yêu cầu tối thiểu về nội dung "
               "bao gồm:"))
    b.append(ul([
        "Nhận dạng vòng và các linh kiện của vòng",
        "Kết nối từ điểm đến điểm với số nhận dạng hoặc màu sắc của dây điện "
        "và/hoặc dây và ống khí nén, bao gồm hộp nối, cọc đấu, vách ngăn, "
        "cổng và kết nối tiếp địa",
        "Vị trí chung của các thiết bị như tại hiện trường, trên tủ, tủ I/O, "
        "phòng điều khiển, v.v.",
        "Nguồn năng lượng của các thiết bị",
        "Tác động điều khiển hoặc điều kiện an toàn khi mất điện/mất khí "
        "(fail-safe)",
    ]))
    b.append(p("Kiểm tra vòng được thực hiện cho từng điểm I/O. Kiểm tra vòng "
               "được thực hiện để xác minh mỗi vòng dụng cụ được kết nối đúng "
               "cách, các chỉ thị được chia tỷ lệ đúng, các báo động hoạt động "
               "đúng và các vị trí an toàn khi mất điện/mất khí (fail position) "
               "được cấu hình đúng. Việc kiểm tra vòng chính thức nên được ghi "
               "chép trước khi đưa bất kỳ vòng nào vào hoạt động. Chương trình "
               "chính thức này nên bao gồm việc xác minh lắp đặt theo sơ đồ "
               "vòng và mô phỏng tín hiệu để kiểm tra đáp ứng đầu ra và các "
               "chỉ thị trong suốt dải đo."))
    b.append(p("Tại sao điều này quan trọng? Một tỷ lệ đáng kể các vòng dụng "
               "cụ có một số vấn đề, trong đó có một số dẫn đến lỗi ẩn. Ví dụ, "
               "đầu ra của bộ phát nhiệt độ được đấu dây đến một ngõ vào "
               "analog của PLC để hiển thị nhiệt độ trên giao diện người vận "
               "hành. Bộ phát được hiệu chuẩn từ 0-100°C để tạo đầu ra 4-20 mA "
               "tỷ lệ thuận. Nếu lập trình viên PLC viết mã cho ngõ vào này là "
               "0-150°C cho đầu vào 4-20 mA và không thực hiện kiểm tra vòng, "
               "giá trị hiển thị sẽ không chính xác (và có thể dẫn đến tác động "
               "điều khiển không đúng)."))
    b.append(p("Các vấn đề điển hình khác được phát hiện và khắc phục khi kiểm "
               "tra vòng bao gồm dây được đấu nhầm điểm, vòng tiếp địa (ground "
               "loop) và dây bị đứt. Bất cứ khi nào có thể, kiểm tra vòng nên "
               "được thực hiện đồng thời với hiệu chuẩn tại hiện trường cho "
               "các thiết bị trong vòng. Cùng một thiết bị thử nghiệm sẽ được "
               "sử dụng và một số kết nối thử nghiệm giống nhau cũng được dùng. "
               "Điều này giúp sử dụng thời gian và nguồn lực hiệu quả hơn."))
    b.append(p("Có nhiều cách để thực hiện kiểm tra vòng. Để kiểm tra vòng đạt "
               "hiệu quả tối đa, nên phối hợp với yêu cầu hiệu chuẩn tại hiện "
               "trường và nên thực hiện khi chương trình hệ thống điều khiển, "
               "chẳng hạn mã bộ điều khiển logic lập trình được (PLC) hoặc "
               "chương trình hệ thống điều khiển phân tán (DCS), đã hoàn tất "
               "và được nạp."))
    b.append(p("Tại sao điều này quan trọng? Hãy xem xét ví dụ sau."))
    b.append(p("Giả sử hiệu chuẩn tại hiện trường của một bộ phát nhiệt độ "
               "được thực hiện với RTD được nối và đặt trong một khối nhiệt "
               "(temperature block). Đầu ra 4-20 mA của bộ phát đã được kiểm "
               "tra trên dải đầu vào đã hiệu chuẩn 0-100°C. Không có chỉ thị từ "
               "xa hoặc báo động nào được kiểm tra trong quá trình hiệu chuẩn. "
               "Điều đó hoàn toàn bình thường. Có một số lựa chọn cho việc kiểm "
               "tra vòng. Kiểm tra vòng có thể đã được thực hiện đồng thời với "
               "hiệu chuẩn, với các chỉ thị từ xa tại HMI được xác minh và báo "
               "động được kiểm tra. Hoặc, nếu hiệu chuẩn tại hiện trường đã "
               "hoàn tất, kiểm tra vòng có thể được thực hiện bằng cách dùng bộ "
               "mô phỏng milliamp (milliamp simulator) nối từ đầu ra bộ phát để "
               "xác minh các chỉ thị và báo động từ xa."))
    b.append(p("Tuy nhiên, nếu không cần hiệu chuẩn tại hiện trường vì hiệu "
               "chuẩn trên bàn là yêu cầu duy nhất, bạn sẽ phải bắt đầu kiểm tra "
               "vòng từ RTD để xác minh tất cả linh kiện trong vòng hoạt động "
               "cùng nhau. Tất nhiên, điều rất quan trọng là nối lại vòng đúng "
               "cách sau khi kiểm tra vòng hoàn tất, nếu không mọi việc sẽ vô "
               "hiệu."))
    b.append(p("Hãy xét trường hợp khác là chương trình hệ thống điều khiển chưa "
               "được nạp khi thực hiện kiểm tra vòng. Theo kinh nghiệm của tôi "
               "điều này rất phổ biến, nên cần lập kế hoạch rất tốt để đảm bảo "
               "chương trình sẵn sàng khi đến lúc kiểm tra vòng. Nếu chương trình "
               "chưa sẵn sàng và kiểm tra vòng chỉ được thực hiện bằng cách xác "
               "minh ngõ vào PLC đúng hiển thị đúng các bit, thì chúng ta chưa "
               "kiểm tra toàn bộ vòng. Trong quá nhiều trường hợp tôi đã phải "
               "kiểm tra vòng nhiều lần, một lần đến ngõ vào của hệ thống điều "
               "khiển (chỉ để chúng ta có thể thể hiện tiến độ) và lần sau từ "
               "ngõ vào để xác minh các chỉ thị HMI. Chỉ cần một chút lập kế "
               "hoạch đã có thể tiết kiệm thời gian và tiền bạc (và rất nhiều "
               "lời than phiền)."))
    b.append(p("Kiểm tra vòng có thể được chia thành bốn loại chính: ngõ vào "
               "analog, ngõ ra analog, ngõ vào rời rạc và ngõ ra rời rạc. Analog "
               "chỉ các thiết bị nhận hoặc phát ra tín hiệu thay đổi theo tỷ lệ "
               "(bao gồm cả tín hiệu analog đã được số hóa). Rời rạc chỉ các "
               "tín hiệu bật-tắt. Ví dụ cho từng loại tín hiệu bao gồm:"))
    b.append(ul([
        "Ngõ vào rời rạc (DI) - nút ấn, công tắc, phản hồi vị trí van",
        "Ngõ ra rời rạc (DO) - solenoid, báo động",
        "Ngõ vào analog (AI) - các thông số quá trình như nhiệt độ, áp suất, "
        "mức, lưu lượng",
        "Ngõ ra analog (AO) - đầu ra điều khiển tới bộ chuyển đổi I/P hoặc van "
        "tỷ lệ, ngõ vào analog được truyền lại",
    ]))
    b.append(p("Các kiểm tra vòng khác có thể bao gồm ngõ vào RTD và van chặn "
               "(block valve). Ngõ vào RTD là một ngõ vào analog nhưng có thể "
               "yêu cầu quy trình và biểu mẫu thử nghiệm khác. Kiểm tra vòng của "
               "van chặn có thể được dùng để kiểm tra đồng thời van solenoid và "
               "các ngõ vào vị trí van cho hiệu quả hơn."))
    b.append(ul([
        "Ngõ vào RTD (RTD) - ngõ vào RTD nối trực tiếp vào card ngõ vào RTD mà "
        "không dùng bộ phát",
        "Van chặn (BV) - bao gồm kiểm tra solenoid, van và công tắc phản hồi vị "
        "trí van trong một lần kiểm tra vòng, nếu muốn. (Nếu không, vẫn được "
        "thực hiện kiểm tra ngõ ra rời rạc cho solenoid và van cùng với kiểm tra "
        "ngõ vào rời rạc cho công tắc vị trí van.)",
    ]))
    b.append(p("Để có thêm thông tin về kiểm tra vòng, hãy tham khảo Loop "
               "Checking: A Technicians Guide, của Harley M. Jeffrey, một phần "
               "của Dòng sách Kỹ thuật viên của ISA (2005)."))

    b.append(h4("32.2.4 Hiệu chuẩn", "32.2.4 Calibration"))
    b.append(p("Định nghĩa của ISA về hiệu chuẩn là “một phép thử trong đó các "
               "giá trị đã biết của đại lượng đo được áp dụng cho bộ chuyển đổi "
               "và các số đọc đầu ra tương ứng được ghi lại trong các điều kiện "
               "quy định.” Để thực hiện hiệu chuẩn, một chuẩn thử nghiệm được "
               "nối vào ngõ vào của thiết bị và ngõ vào được thay đổi qua dải "
               "hiệu chuẩn của dụng cụ trong khi đầu ra của thiết bị được đo "
               "bằng một chuẩn thử nghiệm phù hợp. Sau khi các số đọc ban đầu "
               "(as-found) đã được ghi lại, thiết bị được điều chỉnh cho đến khi "
               "tất cả số đọc nằm trong dung sai yêu cầu, sau đó quy trình được "
               "lặp lại để lấy các số đọc sau cùng (as-left)."))
    b.append(p("Có một số thời điểm khác nhau trong dự án khi có thể thực hiện "
               "hiệu chuẩn. Trước hết, nhà cung cấp dụng cụ có thể hiệu chuẩn "
               "dụng cụ theo quy cách yêu cầu và cung cấp tài liệu hiệu chuẩn. "
               "Trong trường hợp này, chỉ một chứng nhận nói rằng thiết bị đã "
               "được hiệu chuẩn là chưa đủ. Tối thiểu phải có một báo cáo hiệu "
               "chuẩn gồm dữ liệu hiệu chuẩn, chuẩn thử nghiệm đã dùng, tham "
               "chiếu quy trình, chữ ký của kỹ thuật viên và ngày. Hiệu chuẩn "
               "trên bàn có thể được thực hiện khi nhận hàng hoặc ngay trước khi "
               "lắp đặt. Hiệu chuẩn tại hiện trường có thể được thực hiện sau "
               "khi lắp đặt và tích hợp vào vòng dụng cụ. Hiệu chuẩn tại hiện "
               "trường có thể được thực hiện đồng thời với kiểm tra vòng như đã "
               "mô tả ở trên để tăng hiệu quả. Tùy thuộc vào dụng cụ và yêu cầu "
               "của người dùng cuối, một số dụng cụ có thể được hiệu chuẩn bởi "
               "nhà cung cấp, trên bàn và tại hiện trường, trong khi những dụng "
               "cụ khác chỉ được hiệu chuẩn bởi nhà cung cấp. Dưới đây là một "
               "số gợi ý về thời điểm hiệu chuẩn khi kiểm định một dự án mới:"))
    b.append(p("Hiệu chuẩn bởi nhà cung cấp: Các thông số hiệu chuẩn được quy "
               "định trước khi đặt hàng và thường thì không thực hiện hiệu "
               "chuẩn trên bàn cho dự án này."))
    b.append(p("Hiệu chuẩn trên bàn: Không thực hiện hiệu chuẩn bởi nhà cung "
               "cấp và/hoặc theo thông lệ của người dùng cuối là thực hiện "
               "hiệu chuẩn trên bàn."))
    b.append(p("Hiệu chuẩn tại hiện trường: Luôn luôn thực hiện, trừ khi không "
               "thể tiếp cận dụng cụ một cách an toàn tại hiện trường hoặc theo "
               "thông lệ của người dùng cuối là thực hiện hiệu chuẩn trên bàn."))
    b.append(p("Hãy tham khảo Calibration: A Technician Guide (2005) của ISA để "
               "xem ví dụ về quy trình hiệu chuẩn và thông tin bổ sung về các "
               "yếu tố khác nhau của hiệu chuẩn."))

    b.append(h4("32.3 Thử nghiệm phần mềm", "32.3 Software Testing"))

    b.append(h4("32.3.1 Phát triển phần mềm", "32.3.1 Software Development"))
    b.append(p("Phần mềm nên được nhà cung cấp phát triển theo các tiêu chuẩn "
               "phát triển phần mềm đã được phê duyệt và một Chương trình Đảm "
               "bảo Chất lượng Phần mềm. Các tài liệu này nên quy định chi tiết "
               "tiêu chuẩn lập trình, kiểm soát phiên bản, thử nghiệm nội bộ "
               "trong quá trình phát triển, ghi chép lỗi và các hành động khắc "
               "phục đã thực hiện để sửa lỗi."))

    b.append(h4("32.3.2 Thử nghiệm mã chương trình",
                "32.3.2 Program Code Testing"))
    b.append(p("Trước khi triển khai, các yếu tố chức năng của mã lập trình nên "
               "được thử nghiệm bằng mô phỏng. Các phép mô phỏng có thể được "
               "thực hiện bằng cách cưỡng bức các ngõ vào bên trong chương trình "
               "và quan sát đầu ra. Nếu khả thi, tốt hơn là dùng một hệ thống "
               "mô phỏng điều khiển bên ngoài có thể cung cấp các ngõ vào mô "
               "phỏng và cho phép quan sát đầu ra. Dùng bộ mô phỏng giúp tránh "
               "sửa đổi chương trình vì mục đích thử nghiệm, điều có thể dẫn "
               "đến lỗi nếu chương trình không được khôi phục về trạng thái ban "
               "đầu."))
    b.append(p("Thử nghiệm trở nên nhẹ nhàng hơn đáng kể nếu việc lập trình "
               "được phát triển bằng các khối chức năng cho từng tác động điều "
               "khiển cụ thể. Ví dụ, tiêu chuẩn ANSI/ISA-88.01-1995 - Batch "
               "Control dùng các thao tác hoặc giai đoạn trong mô hình thủ tục "
               "và logic thiết bị có thể được nhân bản cho mỗi chức năng tương "
               "tự của chương trình. Cách này giúp một khối chức năng sau khi "
               "đã được thử nghiệm một lần thì không cần lặp lại cho các mã "
               "chương trình khác dùng cùng khối chức năng đó."))

    b.append(h4("32.3.3 Thử nghiệm bảo mật", "32.3.3 Security Testing"))
    b.append(p("Phải có các biện pháp kiểm soát thích hợp đối với các chương "
               "trình hệ thống điều khiển quá trình và các thiết bị có khả năng "
               "cấu hình để ngăn ngừa các thay đổi trái phép và không được ghi "
               "chép. Các biện pháp kiểm soát được quy định trong giai đoạn phát "
               "triển chương trình hoặc thiết kế thiết bị. Các yếu tố bảo mật "
               "hệ thống tối thiểu cần được thử nghiệm là bảo mật đăng nhập và "
               "các cấp độ truy cập."))
    b.append(p("Bảo mật đăng nhập đảm bảo các biện pháp kiểm soát thích hợp "
               "được thiết lập để truy cập hợp pháp vào chương trình và ngăn "
               "chặn truy cập trái phép. Đây có thể là sự kết hợp giữa ID người "
               "dùng và mật khẩu, hoặc sử dụng sinh trắc học như vân tay hoặc "
               "quét võng mạc. Ví dụ về bảo mật đăng nhập gồm mật khẩu có thể "
               "được cấu hình với số ký tự tối thiểu, dùng cả ký tự chữ và số, "
               "bắt buộc đổi mật khẩu khi đăng nhập lần đầu và yêu cầu đổi mật "
               "khẩu theo khoảng thời gian quy định. Truy cập nên bị khóa đối "
               "với bất kỳ người dùng nào không đăng nhập thành công sau một số "
               "lần thử quy định. Tất cả cấu hình đã quy định nên được kiểm tra "
               "thử thách trong quá trình thử nghiệm."))
    b.append(p("Mỗi người dùng nên được gán một cấp độ truy cập dựa trên chức "
               "năng công việc của họ liên quan đến chương trình hoặc thiết bị. "
               "Ví dụ về các cấp độ truy cập gồm Chỉ đọc (Read-only), Người vận "
               "hành (Operator), Giám sát viên (Supervisor), Kỹ sư (Engineer) và "
               "Quản trị viên (Administrator). Mỗi cấp độ truy cập sẽ có khả năng "
               "xem, thêm, sửa, xóa, in, tạo báo cáo, v.v., tùy theo chức năng "
               "công việc của họ. Tất cả cấp độ truy cập sẽ được kiểm tra thử "
               "thách trong quá trình thử nghiệm."))

    b.append(h4("32.4 Thử nghiệm cấp hệ thống", "32.4 System Level Testing"))
    b.append(p("Để tiếp tục xây dựng hồ sơ chứng minh, chúng ta cần thu thập "
               "bằng chứng rằng các linh kiện hoạt động cùng nhau khi được tích "
               "hợp với thiết bị và hệ thống điều khiển. Ở cấp hệ thống, cơ hội "
               "đầu tiên để thu thập bằng chứng này là khi dụng cụ, bộ điều "
               "khiển, thiết bị và các tiện ích đã được kết nối, cấp điện và bàn "
               "giao từ bộ phận thi công."))

    b.append(h4("32.4.1 Thử nghiệm báo động và liên khóa",
                "32.4.1 Alarm and Interlock Testing"))
    b.append(p("Thử nghiệm báo động và liên khóa được thực hiện để xác minh tất "
               "cả báo động và liên khóa hoạt động đúng và kích hoạt tại các "
               "điểm đặt/điều kiện thích hợp. Nhiều thử nghiệm báo động và liên "
               "khóa có thể được thực hiện cùng với kiểm tra vòng, vì hầu hết "
               "báo động và liên khóa được kích hoạt từ một linh kiện của vòng "
               "hoặc đầu ra của hệ thống điều khiển. Nếu thử nghiệm báo động và "
               "liên khóa được thực hiện riêng biệt với kiểm tra vòng, chúng "
               "được ghi chép như một phần của Thử nghiệm chấp nhận tại nhà máy "
               "(Factory Acceptance Test), Thử nghiệm chấp nhận tại hiện trường "
               "(Site Acceptance Test) hoặc thử nghiệm định tính vận hành "
               "(operational qualification test)."))

    b.append(h4("32.4.2 Thử nghiệm ướt và chỉnh vòng",
                "32.4.2 Wet Testing and Loop Tuning"))
    b.append(p("Giờ đây, khi đã có bằng chứng các linh kiện quy định được lắp "
               "đặt và hiệu chuẩn đúng cách, các linh kiện của vòng đã liên lạc "
               "với nhau, và chương trình đã được phát triển theo các quy trình "
               "chất lượng phù hợp và đã được thử nghiệm, chúng ta có thể hoàn "
               "tất hồ sơ chứng minh bằng cách thử nghiệm hoạt động tích hợp của "
               "hệ thống. Chỉnh vòng cũng sẽ được thực hiện trong thử nghiệm "
               "ướt."))
    b.append(p("Chỉnh vòng được thực hiện để tối ưu đáp ứng của vòng đối với "
               "các thay đổi điểm đặt và các rối loạn quá trình. Các thông số "
               "PID của bộ điều khiển gồm Dải tỷ lệ (Proportional band hoặc "
               "gain), Tích phân (Integral) và Vi phân (Derivative) được điều "
               "chỉnh để tối ưu đáp ứng vòng và giảm thiểu vượt quá (overshoot). "
               "Nhiều phương pháp đã được phát triển để chỉnh vòng, bao gồm "
               "phương pháp Ziegler-Nichols và phương pháp thử-sai "
               "(trial-and-error). ISA có một số tài liệu để có thêm thông tin "
               "về chỉnh vòng, như Tuning of Industrial Control Systems "
               "(Corripio) và Maintenance of Instruments and Systems "
               "(Goettsche)."))
    b.append(p("Phải dùng quy trình thử nghiệm chi tiết để thử nghiệm ướt được "
               "thực hiện an toàn. Hệ thống phải ở trạng thái sẵn sàng vận hành "
               "với tất cả tiện ích được kết nối và, nếu áp dụng, được đầy một "
               "môi trường phù hợp."))
    b.append(p("Mỗi hệ thống nên được thử nghiệm theo Trình tự vận hành "
               "(Sequence of Operations) đã quy định cho khởi động, dừng và các "
               "thao tác vận hành. Ví dụ, hệ thống nên được khởi động và mọi "
               "khía cạnh của trình tự khởi động được xác minh. Trong một số "
               "trường hợp, chỉ cần nhấn nút ON là hệ thống đi vào vận hành "
               "bình thường. Trong trường hợp khác, người vận hành phải can "
               "thiệp trong trình tự khởi động. Trong cả hai trường hợp, mọi "
               "thao tác đã quy định đều phải được xác minh."))
    b.append(p("Sau khi thử nghiệm trình tự vận hành, hệ thống nên được thử "
               "nghiệm cho vận hành bình thường, các thay đổi điểm đặt của quá "
               "trình, các rối loạn quá trình và các thao tác bất thường (để xác "
               "minh hệ thống nhận diện được các thông số vận hành không đúng "
               "và đưa hệ thống vào trạng thái an toàn). Ví dụ bao gồm:"))
    b.append(ul([
        "Vận hành bình thường - Mức bình giảm đến điểm đặt mức thấp và khởi "
        "động quá trình cấp đầy bình",
        "Thay đổi điểm đặt quá trình - điểm đặt nhiệt độ được đổi từ 40ºC sang "
        "80ºC",
        "Rối loạn hoặc nhiễu loạn quá trình – áp suất hơi của bộ trao đổi nhiệt "
        "giảm",
        "Thao tác bất thường – van bị lệch vị trí, bơm không chạy, bộ lọc bị tắc",
    ]))

    b.append(h4("32.5 Thử nghiệm chấp nhận tại nhà máy (FAT)",
                "32.5 Factory Acceptance Testing (FAT)"))
    b.append(p("Thử nghiệm chấp nhận tại nhà máy (FAT) là một mốc quan trọng "
               "của dự án khi hệ thống đã được chế tạo, nhà cung cấp sẵn sàng "
               "giao hàng và người dùng cuối có cơ hội xem xét tài liệu và chứng "
               "kiến thử nghiệm hiệu năng. FAT được dùng để xác minh phần cứng, "
               "cấu hình và phần mềm của hệ thống đã được chế tạo, lắp ráp và "
               "lập trình theo đúng quy định."))
    b.append(p("Khi thích hợp, nên xem xét các tài liệu bàn giao của nhà cung "
               "cấp và thực hiện thử nghiệm tại địa điểm của nhà cung cấp trước "
               "khi giao hệ thống. Điều này cho phép khắc phục sự cố và giải "
               "quyết vấn đề trước khi vận chuyển, mang lại mức độ đảm bảo cao "
               "hơn rằng hệ thống sẽ đáp ứng quy cách và hoạt động đúng khi "
               "được giao. Ngoài ra, các vấn đề được phát hiện và khắc phục tại "
               "địa điểm của nhà cung cấp có thể được sửa với chi phí thấp hơn "
               "và ít ảnh hưởng hơn đến tiến độ dự án. FAT nên được thực hiện "
               "với đại diện người dùng cuối từ các phòng ban như sản xuất, kỹ "
               "thuật, bảo trì, công nghệ thông tin và chất lượng. Trong quá "
               "trình thử nghiệm, hệ thống nên được kiểm tra thử thách để mô "
               "phỏng tốt nhất điều kiện sản xuất thực tế. Kế hoạch và quy trình "
               "thử nghiệm FAT nên do nhà cung cấp xây dựng và được người dùng "
               "cuối phê duyệt trước khi thử nghiệm. Một số hoạt động cần cân "
               "nhắc trong FAT được mô tả dưới đây."))
    b.append(p("<b>Tài liệu</b>"))
    b.append(p("Thực hiện rà soát chính thức tất cả sản phẩm bàn giao của dự "
               "án, chẳng hạn:"))
    b.append(ul([
        "Quy cách thiết kế",
        "P&amp;ID",
        "Danh mục dụng cụ",
        "Quy cách dụng cụ",
        "Bản vẽ vị trí dụng cụ",
        "Sơ đồ vòng",
        "Chi tiết lắp đặt dụng cụ",
        "Trình tự sự kiện",
        "Sơ đồ logic",
        "Chương trình DCS/PLC",
        "Hướng dẫn vận hành",
        "Sơ đồ dòng quá trình",
        "Tài liệu kỹ thuật của dụng cụ, thiết bị và linh kiện",
    ]))
    b.append(p("<b>Phần mềm</b>"))
    b.append(p("Dù đã rà soát và thử nghiệm chương trình nhiều đến đâu, không "
               "thể thử nghiệm được tất cả. Cách sử dụng nguồn lực hiệu quả "
               "nhất là xác minh:"))
    b.append(ul([
        "Tuân thủ Đảm bảo Chất lượng Phát triển Phần mềm",
        "Tuân thủ tiêu chuẩn lập trình phần mềm",
        "Thử nghiệm theo quy cách thiết kế phần mềm",
        "Bảo mật và các chức năng quan trọng nên được thử nghiệm trong FAT, SAT, "
        "kiểm định và/hoặc thử nghiệm định tính",
        "Tạo và xem xét mẫu dữ liệu lịch sử, dữ liệu xu hướng và báo cáo để đánh "
        "giá mức độ đầy đủ",
    ]))
    b.append(p("<b>Giao diện người vận hành</b>"))
    b.append(p("Khả năng tương tác với hệ thống của người dùng cuối phụ thuộc "
               "rất nhiều vào nỗ lực đảm bảo giao diện người vận hành được "
               "triển khai hợp lý về mặt công thái học và thực tiễn. Các mục "
               "sau nên được rà soát cho từng giao diện người vận hành:"))
    b.append(ul([
        "Bố trí màn hình HMI",
        "Tính dễ sử dụng",
        "Tính dễ đọc",
        "Tính đáp ứng",
    ]))
    b.append(p("<b>Phần cứng</b>"))
    b.append(p("Thử nghiệm phần cứng được thực hiện để xác minh hệ thống đã "
               "được chế tạo theo quy cách thiết kế phần cứng đã được phê duyệt. "
               "Ngoài ra, hãy rà soát tài liệu hoàn tất cho bất kỳ hoạt động "
               "kiểm định dụng cụ, thử nghiệm phần mềm và thử nghiệm cấp hệ "
               "thống nào đã được thực hiện như mô tả trong các mục 32.1 và "
               "32.2. Nếu có thể—và nhiều khi là có—hãy khởi động và vận hành "
               "hệ thống. Nhiều nhà cung cấp hiện có cơ sở vật chất để kết nối "
               "các tiện ích tạm thời nhằm hệ thống hoạt động như thể được lắp "
               "đặt tại cơ sở của người dùng cuối. Hãy tận dụng cơ hội này. Bất "
               "kỳ thử nghiệm nào hoàn tất tại FAT đều có thể giảm đáng kể yêu "
               "cầu thử nghiệm tại cơ sở người dùng cuối, từ đó giảm áp lực cho "
               "một tiến độ vốn đã chặt chẽ."))

    b.append(h4("32.6 Thử nghiệm chấp nhận tại hiện trường (SAT)",
                "32.6 Site Acceptance Testing (SAT)"))
    b.append(p("Thử nghiệm chấp nhận tại hiện trường (SAT) chứng minh hệ thống "
               "hoạt động trong môi trường vận hành và giao tiếp với dụng cụ, "
               "thiết bị từ các nhà cung cấp khác. SAT thường bao gồm lặp lại "
               "các yếu tố của FAT trong môi trường của người dùng cộng thêm các "
               "thử nghiệm trở nên khả thi khi đã thiết lập đầy đủ kết nối cho "
               "quá trình, dụng cụ hiện trường, giao diện và dịch vụ. Không cần "
               "lặp lại toàn bộ thử nghiệm FAT. Sau cùng, một trong các mục "
               "đích của FAT là giảm thiểu thử nghiệm cần thực hiện tại cơ sở "
               "người dùng cuối. Rõ ràng, với các hệ thống được chế tạo tại cơ "
               "sở của người dùng cuối thì không thực hiện FAT. Do đó, mọi yếu "
               "tố đã nêu ở phần FAT trước đó đều nên được thực hiện trong SAT. "
               "Kế hoạch Thử nghiệm chấp nhận tại hiện trường nên do nhà cung "
               "cấp và người dùng cuối cùng xây dựng trước khi thử nghiệm. Một "
               "số hoạt động cần cân nhắc trong SAT được mô tả dưới đây:"))
    b.append(ul([
        "Lặp lại các yếu tố quan trọng của FAT có thể bị ảnh hưởng bởi tháo rời, "
        "vận chuyển và lắp đặt lại",
        "Thực hiện các thử nghiệm giờ đây có thể thực hiện khi đã thiết lập đầy "
        "đủ kết nối cho quá trình, dụng cụ hiện trường, giao diện, truyền thông "
        "và dịch vụ",
        "Thử nghiệm giao diện với các yếu tố quan trọng của Hệ thống cấp 3 (ví "
        "dụ: MES), nếu áp dụng",
        "Thử nghiệm giao diện với các yếu tố quan trọng của Hệ thống cấp 4 (ví "
        "dụ: ERP), nếu áp dụng.",
    ]))

    b.append(h4("32.7 Lưu ý về an toàn", "32.7 Safety Considerations"))
    b.append(p("Đáng nói là cần đề cập đến các lưu ý an toàn trong quá trình "
               "kiểm định và thử nghiệm hệ thống. Các chuyên gia tự động hóa "
               "không thường xuyên có mặt tại một địa điểm sản xuất thường "
               "tham gia vào khởi động, kiểm định và thử nghiệm hệ thống. Bên "
               "cạnh đó, hệ thống được đưa vào các cấu hình bất thường và hoạt "
               "động thi công thường vẫn đang diễn ra trong quá trình kiểm "
               "định. Thêm vào đó, nhiều lỗi thiết bị xảy ra khi mới đưa vào "
               "hoạt động, trước khi được “chạy rốt-ga”. Vì những lý do này, "
               "nhiều sự cố xảy ra hơn trong quá trình kiểm tra và kiểm định. "
               "Dĩ nhiên phải tuân thủ các quy định của OSHA, nhưng hãy nêu thêm "
               "một số biện pháp phòng ngừa an toàn theo lẽ thường đối với các "
               "kỹ sư không thường xuyên ra hiện trường."))
    b.append(p("An toàn điện – Về mặt kỹ thuật, bất kỳ nguồn điện nào trên 30 "
               "volts đều có thể gây chết người. Trong quá trình thi công và "
               "khởi động, tủ điện thường bị bỏ ngỏ. Bạn nên luôn giả định dây "
               "dẫn còn điện cho đến khi chứng minh được ngược lại. Hãy thực "
               "hiện các biện pháp phòng ngừa thích hợp khi làm việc trong và "
               "quanh tủ điều khiển có điện. Ví dụ, tháo mọi vật dụng kim loại "
               "(đồng hồ đeo tay, trang sức), cách ly các khu vực xung quanh, đi "
               "giày đế cao su và không bao giờ làm việc một mình. Luôn có người "
               "làm việc cùng bạn (và không ở trong tủ cùng bạn!). Tùy theo "
               "điện áp hiện diện và mức độ rủi ro, có thể nên buộc dây cứu sinh "
               "quanh người để người kia có thể kéo bạn ra, phòng khi cần "
               "thiết."))
    b.append(p("Hệ thống chịu áp – Phải thực hiện biện pháp phòng ngừa cho bất "
               "kỳ hệ thống hoặc linh kiện nào có thể chịu áp. Trong quá trình "
               "khởi động, hệ thống được bàn giao từ bộ phận thi công ở trạng "
               "thái không rõ ràng. Nên kiểm tra cấu hình van (valve line-up) để "
               "đưa hệ thống về trạng thái đã biết. Dù vậy, hệ thống vẫn được "
               "đưa vào các điều kiện vận hành bất thường để thử nghiệm. Luôn "
               "biết rõ bạn đang làm việc với cái gì và luôn thận trọng khi "
               "thao tác linh kiện và thay đổi điều kiện hệ thống. Như đã nêu "
               "trước đó, nếu một linh kiện sắp hỏng, nó thường hỏng ngay khi mới "
               "đưa vào hoạt động. Tôi đã nhiều lần chứng kiến đĩa vỡ (rupture "
               "disk) của bình hỏng ngay lần đầu hệ thống được đưa lên áp hơi. "
               "Điều đó xảy ra ngay cả khi đĩa vỡ đã được kiểm tra trực quan để "
               "phát hiện khuyết tật trong quá trình kiểm tra lắp đặt. Khi "
               "những thứ đó nổ, tốt nhất là bạn không đứng ở đường phóng của "
               "nó. Hãy kiểm tra áp suất hệ thống bằng bất kỳ chỉ thị nào có sẵn "
               "trước khi tháo linh kiện làm phá vỡ tính kín của hệ thống. Tuy "
               "nhiên, ngay cả khi đồng hồ đọc 0 psig, hãy tháo linh kiện cẩn "
               "thận. Đồng hồ có thể bị hỏng. Và một lần nữa, không bao giờ làm "
               "việc một mình. Hãy đảm bảo có người biết bạn đang làm việc ở "
               "đâu."))
    b.append(p("Nhiệt độ cực đoan – Các hệ thống nhiệt độ cao và thấp, chẳng "
               "hạn hơi nước, nước nóng, bình chứa chất siêu lạnh (cryogenic "
               "storage) và tủ đông siêu thấp, có thể rất nguy hiểm ngay cả khi "
               "mọi thứ được giữ bên trong ống, bình và buồng. Dù lớp cách "
               "nhiệt giúp giảm nguy cơ bỏng, vẫn có các đoạn ống hở. Đừng cầm "
               "vào bất kỳ đoạn ống hở nào cho đến khi bạn biết chắc an toàn khi "
               "chạm vào. Chúng ta đã học được điều này từ nhỏ khi lần đầu chạm "
               "vào bếp nóng. Dường như chúng ta phải học lại điều đó cho mỗi dự "
               "án mới. Ngay cả vết bỏng nhỏ nhất do hơi nước cũng gây đau nhiều "
               "ngày. Tiếp xúc với nhiệt độ siêu lạnh như nitơ lỏng cũng giống "
               "như bị sương giá và bỏng hơi, và đau không kém. Cũng có nguy "
               "hiểm khi dùng nitơ lỏng trong không gian nhỏ, kín. Nitơ sẽ "
               "chiếm chỗ không khí và làm bạn ngất rồi cuối cùng tử vong. Kết "
               "luận là hãy biết rõ bạn đang làm việc với cái gì, hãy suy nghĩ "
               "thấu đáo và không bao giờ làm việc một mình."))

    b.append(h4("32.8 Tài liệu tham khảo", "32.8 References"))
    b.append(refs(REFS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("32.2.3 Loop Checks", "32.2.3 Loop Checks"))
    b.append(p("An instrument loop is a combination of interconnected "
               "instruments that measure and/or control a process variable. An "
               "instrument loop diagram is a composite representation of "
               "instrument loop information containing all associated electrical "
               "and piping connections. Instrument loop diagrams are developed "
               "in accordance with standard ISA-5.4-1991 - Instrument Loop "
               "Diagrams. Minimum content requirements include:"))
    b.append(ul([
        "Identification of the loop and loop components",
        "Point-to-point interconnections with identifying numbers or colors of "
        "electrical and/or pneumatic wires and tubing, including junction "
        "boxes, terminals, bulkheads, ports, and grounding connections",
        "General location of devices such as field, panel, I/O cabinet, control "
        "room, etc.",
        "Energy sources of devices",
        "Control action or fail-safe conditions",
    ]))
    b.append(p("Loop checks are performed for every I/O point. Loop checks are "
               "performed to verify each instrument loop is connected properly, "
               "indications are properly scaled, alarms are functioning "
               "properly, and fail positions are properly configured. A "
               "formalized loop check should be documented prior to placing any "
               "loop in service. This formalized program should include "
               "verifying installation against the loop diagram and simulation "
               "of signals to verify output responses and indications throughout "
               "the range."))
    b.append(p("Why is this important? A significant percentage of instrument "
               "loops have some problem, some of which would result in hidden "
               "failures. As an example, a temperature transmitter output wired "
               "to a PLC analog input provides a temperature display on an "
               "operator interface. The transmitter is calibrated from 0-100°C "
               "to provide a proportional 4-20 mA output. If the PLC programmer "
               "writes the code for this input as 0-150°C for a 4-20 mA input "
               "and a loop check is not performed, an inaccurate displayed value "
               "will result (and possibly improper control action)."))
    b.append(p("Other typical problems found and corrected by performing loop "
               "checks include wiring connected to the wrong points, ground "
               "loops, and broken wires. Whenever possible, loop checks should "
               "be performed at the same time as the field calibration for "
               "devices in the loop. The same test equipment will be utilized "
               "and some of the same test connections will be used. This makes "
               "more efficient use of time and resources."))
    b.append(p("There are a number of ways to perform loop checks. To perform "
               "loop checks with maximum effectiveness, they should be "
               "coordinated with the field calibration requirements and should "
               "be performed with the control system program, such as "
               "programmable logic controller (PLC) code or distributed control "
               "system (DCS) program, completed and loaded."))
    b.append(p("Why is this important? Consider the following."))
    b.append(p("Let’s say a field calibration of a temperature transmitter was "
               "performed with the RTD connected and placed in a temperature "
               "block. The 4-20 mA transmitter output was checked over the "
               "calibrated input range of 0-100°C. No remote indications or "
               "alarms were checked during the calibration. That is perfectly "
               "normal. There are a few options for the loop check. The loop "
               "check could have been performed at the same time as the "
               "calibration with the remote indications at the HMI verified and "
               "alarms checked. Or, if the field calibration was already "
               "completed, the loop check could be performed by using a "
               "milliamp simulator connected from the transmitter output to "
               "verify remote indications and alarms."))
    b.append(p("However, if no field calibration is required because the bench "
               "calibration was the only calibration requirement, you would have "
               "to start the loop check at the RTD to verify all loop components "
               "are working together. Of course, it is very important to properly "
               "reconnect the loop once the loop check is completed, or the whole "
               "thing is null and void."))
    b.append(p("Let’s take the other issue where the control system program is "
               "not loaded when performing loop checks. This has been common in "
               "my experience, so it takes excellent planning to make sure the "
               "program is ready when it’s time for loop checks. If the program "
               "is not ready and loop check is performed by verifying the "
               "correct PLC input displays the correct bits, we have not checked "
               "the whole loop. In too many cases I’ve had to do loop checks "
               "multiple times, once to the control system input (just so we "
               "could show progress) and again later from the input to verify "
               "HMI indications. A little planning would have saved time and "
               "money (and a lot of complaining)."))
    b.append(p("Loop checks can be divided into four main categories: analog "
               "input, analog output, discrete input, and discrete output. "
               "Analog refers to devices that accept or deliver signals that "
               "change proportionately (includes analog signals that have been "
               "digitalized). Discrete refers to on-off signals. Examples of "
               "each signal type include:"))
    b.append(ul([
        "Discrete Input (DI) - pushbuttons, switches, valve position feedback",
        "Discrete Output (DO) - solenoids, alarms",
        "Analog Input (AI) - process parameters such as temperature, pressure, "
        "level, flow",
        "Analog Output (AO) - control output to an I/P or proportional valve, "
        "retransmitted analog input",
    ]))
    b.append(p("Other loop checks may include RTD input and block valve. The "
               "RTD input is an analog input but may require a different test "
               "procedure and form. The block valve loop check can be used for "
               "efficiency to test the solenoid valve and valve position inputs "
               "all together."))
    b.append(ul([
        "RTD Input (RTD) - RTD input direct to RTD input card without the use "
        "of a transmitter",
        "Block Valve (BV) - includes testing of solenoid, valve, and valve "
        "position feedback switch(es) in one loop check, if desired. "
        "(Otherwise, it’s OK to do a discrete output check for the solenoid and "
        "valve with discrete input checks for the valve position switch(es).",
    ]))
    b.append(p("For additional information on loop checks, refer to Loop "
               "Checking: A Technicians Guide, by Harley M. Jeffery, a part of "
               "ISA’s Technician Series (2005)."))

    b.append(h4("32.2.4 Calibration", "32.2.4 Calibration"))
    b.append(p("The ISA definition of calibration is “a test during which "
               "known values of measurand are applied to the transducer and "
               "corresponding output readings are recorded under specified "
               "conditions.” To perform a calibration, a test standard is "
               "connected to the device input and the input is varied through "
               "the calibration range of the instrument while the device output "
               "is measured with an appropriate test standard. Once the "
               "as-found readings have been recorded, the device is adjusted "
               "until all readings are within the required tolerance and the "
               "procedure is repeated to obtain as-left readings."))
    b.append(p("There are a few different times during the project when "
               "calibration can be performed. First of all, the instrument "
               "vendor can calibrate the instrument to the required "
               "specification and provide calibration documentation. In this "
               "case, a certificate simply stating the device has been "
               "calibrated is not sufficient. A calibration report including "
               "calibration data, test standards used, procedure reference, "
               "technician signature and date must be included as a minimum. A "
               "bench calibration can be performed upon receipt or just prior "
               "to installation. A field calibration can be performed once "
               "installed and integrated with the instrument loop. A field "
               "calibration can be performed at the same time as a loop check, "
               "described previously, for increased efficiency. Depending on "
               "the instrument and end user requirements, a vendor calibration, "
               "bench calibration, and field calibration may be performed for "
               "some instruments with only a vendor calibration for other "
               "instruments. Here are some suggestions for when to calibrate "
               "for commissioning of a new project:"))
    b.append(p("Vendor Calibration: The calibration parameters are specified "
               "prior to order and bench calibration will typically not be "
               "performed for this project."))
    b.append(p("Bench Calibration: Vendor calibration is not performed and/or "
               "it is the end-user’s practice to perform bench calibrations."))
    b.append(p("Field Calibration: Always, unless it is impossible to access "
               "the instrument safely in the field or it is the end-user’s "
               "practice to perform bench calibrations."))
    b.append(p("Refer to ISA’s Calibration: A Technician Guide (2005) for "
               "examples of calibration procedures and additional information "
               "on the various elements of calibration."))

    b.append(h4("32.3 Software Testing", "32.3 Software Testing"))

    b.append(h4("32.3.1 Software Development", "32.3.1 Software Development"))
    b.append(p("Software should be developed by the supplier in accordance "
               "with approved software development standards and a Software "
               "Quality Assurance program. These documents should detail "
               "programming standards, version control, internal testing during "
               "development, documentation of bugs and corrective actions taken "
               "to debug."))

    b.append(h4("32.3.2 Program Code Testing", "32.3.2 Program Code Testing"))
    b.append(p("Prior to deployment, the functional elements of the "
               "programming code should be testing using simulations. The "
               "simulations can be performed by forcing inputs internal to the "
               "program and observing outputs. If practicable, it is better to "
               "use an external control system simulator setup that can be used "
               "to provide simulated inputs and observe outputs. Using a "
               "simulator prevents modifying the program for testing purposes, "
               "which may lead to errors if the program is not restored to "
               "original."))
    b.append(p("The testing is significantly less demanding if the programming "
               "is developed using functional blocks for each specific control "
               "actions. For example the ANSI/ISA-88.01-1995 - Batch Control "
               "standard uses operations or phases in procedural model and "
               "equipment logic which can be duplicated for each similar "
               "program function. This way, once the functional block is tested "
               "once, it does not need to be repeated for other program code "
               "that uses the same functional block."))

    b.append(h4("32.3.3 Security Testing", "32.3.3 Security Testing"))
    b.append(p("Adequate controls must be placed on process control system "
               "programs and configurable devices to prevent unauthorized and "
               "undocumented changes. The controls are specified during program "
               "development or device design. Elements of system security that "
               "should be tested at a minimum are login security and access "
               "levels."))
    b.append(p("Login security ensures the appropriate controls are in place "
               "to gain authorized access to the program and to prevent "
               "unauthorized access. This can be a combination of a user ID and "
               "password or use of biometrics such a fingerprint or retina scan. "
               "Examples of login security include passwords that can be "
               "configured for a minimum number of characters, use of both "
               "alpha and numeric characters, force password change at initial "
               "login, and require password change at specified intervals. "
               "Access should be locked out for any user that cannot "
               "successfully log in after a specified number of attempts. All "
               "of the specified configurations should be challenged during "
               "testing."))
    b.append(p("Each user should be assigned an access level based on his or "
               "her job function associated with the program or device. "
               "Examples of access levels include Read-only, Operator, "
               "Supervisor, Engineer, and Administrator. Each access level "
               "would have the ability to view, add, edit, delete, print, create "
               "reports, etc., as applicable to their job function. All of the "
               "access levels would be challenged during testing."))

    b.append(h4("32.4 System Level Testing", "32.4 System Level Testing"))
    b.append(p("To continue building a case, we need to gather evidence that "
               "the components are working together when integrated with the "
               "equipment and control systems. At the system level, the first "
               "opportunity to gather this evidence is when the instrumentation, "
               "controls, equipment, and utilities have been connected, powered "
               "up, and turned over from construction."))

    b.append(h4("32.4.1 Alarm and Interlock Testing",
                "32.4.1 Alarm and Interlock Testing"))
    b.append(p("Alarm and interlock testing is performed to verify all alarms "
               "and interlocks are functioning properly and activate at the "
               "proper setpoints/conditions. Many of the alarm and interlock "
               "tests could be performed with loop checks, since most alarms "
               "and interlocks are activated from some loop component or "
               "control system output. If alarm and interlock tests are "
               "performed separately from loop checks, they are documented as "
               "part of the Factory Acceptance Test, Site Acceptance Test, or "
               "operational qualification test."))

    b.append(h4("32.4.2 Wet Testing and Loop Tuning",
                "32.4.2 Wet Testing and Loop Tuning"))
    b.append(p("Now that we have evidence the specified components are properly "
               "installed and calibrated, the loops components are "
               "communicating, and the programming has been developed using "
               "appropriate quality procedures and tested, we can make a final "
               "case by testing the integrated operation of the system. Loop "
               "tuning would also be performed with wet testing."))
    b.append(p("Loop tuning is performed to optimize loop response to setpoint "
               "changes and process upsets. Controller PID parameters of "
               "Proportional band (or gain), Integral, and Derivative are "
               "adjusted to optimize the loop response and minimize overshoot. "
               "Various methods have been developed to perform loop tuning, "
               "including the Ziegler-Nichols and trial-and-error method. ISA "
               "has several resources for additional information on loop "
               "tuning, such as Tuning of Industrial Control Systems (Corripio) "
               "and Maintenance of Instruments and Systems (Goettsche)."))
    b.append(p("Detailed test procedures must be used so wet testing is "
               "performed safely. The system must be in operational condition "
               "with all utilities connected, and filled with an appropriate "
               "medium, if applicable."))
    b.append(p("Each system should be tested against the specified Sequence of "
               "Operations for startup, shutdown, and operations. As an example, "
               "the system should be started up and all aspects of the startup "
               "sequence verified. In some cases simply pressing the ON button "
               "is all that is required to bring the system up to normal "
               "operation. In other cases, operator intervention is required "
               "during the startup sequence. In either case, all specified "
               "operations must be verified."))
    b.append(p("Once sequence of operation testing is performed, the system "
               "should be tested for normal operation, process setpoint changes, "
               "process upsets, and abnormal operations (to verify it recognizes "
               "improper operating parameters and places the system in a safe "
               "condition). Examples include:"))
    b.append(ul([
        "Normal operation - Tank level drops to the low fill setpoint and "
        "initiates a tank filling operation",
        "Process setpoint change - temperature setpoint is changed from 40ºC to "
        "80ºC",
        "Process upset or disturbance – heat exchanger steam pressure decreases",
        "Abnormal operations – valve(s) out of position, pump not running, "
        "filter is clogged",
    ]))

    b.append(h4("32.5 Factory Acceptance Testing (FAT)",
                "32.5 Factory Acceptance Testing (FAT)"))
    b.append(p("Factory acceptance testing (FAT) is a major milestone in a "
               "project when the system has been built, the supplier is ready "
               "to deliver, and the end-user has an opportunity to review "
               "documentation and witness performance testing. FAT is used to "
               "verify the system hardware, configuration, and software has "
               "been built, assembled, and programmed as specified."))
    b.append(p("Whenever appropriate, supplier documentation deliverables "
               "should be reviewed and testing conducted at the supplier site "
               "prior to system delivery. This will allow for troubleshooting "
               "and problem resolution prior to shipment, providing a higher "
               "level of assurance that the system will meet specifications and "
               "function properly upon delivery. In addition, problems found "
               "and corrected at the supplier site can be corrected at less "
               "cost and with less impact on project schedule. FAT should be "
               "performed with end-user representatives from various departments "
               "such as manufacturing, engineering, maintenance, information "
               "technology, and quality. During testing, systems should be "
               "challenged to best simulate actual production conditions. FAT "
               "test plan and procedures should be developed by the supplier "
               "and approved by the end user prior to testing. Some of the "
               "activities to consider during FAT are described below."))
    b.append(p("<b>Documentation</b>"))
    b.append(p("Perform a formal review of all project deliverables such as:"))
    b.append(ul([
        "Design specifications",
        "•P&amp;IDs",
        "Instrument index",
        "Instrument specifications",
        "Instrument location drawings",
        "Loop diagrams",
        "Instrument installation details",
        "Sequence of events",
        "Logic diagrams",
        "DCS/PLC program",
        "Operating instructions",
        "Process flow diagrams",
        "Instrument, equipment, component technical manuals",
    ]))
    b.append(p("<b>Software</b>"))
    b.append(p("No matter how much review and testing of the programming is "
               "performed, it is impossible to test it all. The most efficient "
               "use of resources for is to verify:"))
    b.append(ul([
        "Compliance with Software Development Quality Assurance",
        "Compliance with software programming standard",
        "Test against software design specifications",
        "Security and critical functions should be tested during FAT, SAT, "
        "commissioning, and/or qualification testing",
        "Generate and review a sampling of historical data, trend data, and "
        "reports for adequacy",
    ]))
    b.append(p("<b>Operator Interface</b>"))
    b.append(p("The end user’s ability to interact with the system depends "
               "heavily on the effort taken to ensure ergonomic and practical "
               "implementation of the operator interface. The following items "
               "should be reviewed for each operator interface:"))
    b.append(ul([
        "HMI screen layouts",
        "Usability",
        "Readability",
        "Responsiveness",
    ]))
    b.append(p("<b>Hardware</b>"))
    b.append(p("Hardware testing is performed to verify the system has been "
               "built according to approved hardware design specification. In "
               "addition, review completed documentation for any instrument "
               "commissioning, software testing and system level testing "
               "described in sections 32.1 and 32.2 that has been performed. If "
               "at all possible, and many times it is, startup and operate the "
               "system. Many suppliers now have the facilities to connect "
               "temporary utilities so the system can be operated as if it were "
               "installed at the end-user’s facility. Take advantage of this "
               "opportunity. Any testing completed at the FAT can significantly "
               "reduce the testing requirements at the end-user facility which "
               "can reduce the burden on an already tight schedule."))

    b.append(h4("32.6 Site Acceptance Testing (SAT)",
                "32.6 Site Acceptance Testing (SAT)"))
    b.append(p("The Site Acceptance Test demonstrates the system is working in "
               "its operational environment and interfaces with instruments "
               "and equipment from other suppliers. The SAT normally "
               "constitutes a repeat of elements of the FAT in the user’s "
               "environment plus those tests made possible with all process, "
               "field instruments, interfaces, and service connections "
               "established. A repeat of all FAT testing is not necessary. "
               "After all, one of the purposes of FAT is to minimize the testing "
               "required at the end-user’s facility. Obviously, for systems "
               "built at the end-user facility, a FAT is not performed. All "
               "elements mentioned previously in the FAT should therefore be "
               "performed during SAT. A Site Acceptance Test Plan should be "
               "co-developed by the supplier and end-user prior to testing. Some "
               "of the activities to consider during SAT are described below:"))
    b.append(ul([
        "Repeat critical FAT elements possibly compromised by disassembly, "
        "shipment, and reassembly",
        "Perform testing that is now made possible with all process, field "
        "instrumentation, interfaces, communications, and service connections "
        "established",
        "Interface testing of critical elements of Level 3 System (e.g., MES), "
        "if applicable",
        "Interface testing with critical elements of Level 4 System (e.g., ERP), "
        "if applicable.",
    ]))

    b.append(h4("32.7 Safety Considerations", "32.7 Safety Considerations"))
    b.append(p("It is worth mentioning safety considerations during "
               "commissioning and system testing. Automation professionals who "
               "are not permanently assigned to a manufacturing location are "
               "typically involved with startup, commissioning, and system "
               "testing. In addition, systems are placed in unusual "
               "configurations and construction activities are usually still "
               "going on during commissioning. Also, more equipment failures "
               "occur when initially placed in service, before they are “broken "
               "in.” For these reasons, more incidents occur during checkout and "
               "commissioning. Of course OSHA regulations must be followed, but "
               "let’s mention a few common sense safety precautions for those "
               "engineers that don’t often get out in the field."))
    b.append(p("Electrical safety – Technically, any voltage source over 30 "
               "volts can kill you. During construction and startup, electrical "
               "panels are routinely left open. You should always assume the "
               "wires are live until proven otherwise. Taken adequate "
               "precautions when working in and around control panels that are "
               "energized. For example, remove all metal objects (watches, "
               "jewelry), insulate surrounding areas, wear rubber sole shoes, "
               "and never work alone. Always have someone working with you (and "
               "not in the panel with you!). Depending on the voltages present "
               "and risk involved it may be a good idea to tie a rope around "
               "yourself so the other person can pull you out, just in case."))
    b.append(p("Pressurized systems – Precautions must be taken for any system "
               "or component that could be under pressure. During startup, "
               "systems are turned over from construction in an unknown status. "
               "Valve line-up checks should be performed to place the system in "
               "a known condition. Even then systems are placed in unusual "
               "operating conditions to perform testing. Always know what you’re "
               "working with and always proceed with caution when manipulating "
               "system components and changing system conditions. As mentioned "
               "before, if a component is going to fail, it will tend to fail "
               "when initially placed in service. I’ve seen, on more than one "
               "occasion, tank rupture disks fail the first time a system is "
               "brought up under steam pressure. This is even after the rupture "
               "disk was visually inspected for defects during installation "
               "verification. When those things blow, you better hope you are "
               "not in its discharge path. Check system pressure using any "
               "available indications before removing a component that would "
               "breech system integrity. However, even if a gauge reads 0 psig, "
               "carefully remove the component. The gauge could be faulty. And "
               "again, never work alone. Make sure somebody knows where you are "
               "working."))
    b.append(p("Extreme temperature – High- and low-temperature systems, such "
               "as steam, hot water, cryogenic storage, and ultra low "
               "temperature freezer systems can be very dangerous even if "
               "everything is kept inside the pipes, tanks, and chambers. "
               "Although insulation minimizes burn risks, there is exposed "
               "piping. Do not grab any exposed piping until you know it is safe "
               "to touch. We learned this as a kid the first time we touched a "
               "hot stove. We seem to have to relearn this for every new project. "
               "Even the smallest steam burn hurts for several days. Exposure "
               "to cryogenic temperatures such as liquid nitrogen is just like "
               "frostbite and steam burn and hurts just as badly. There are also "
               "dangers with using liquid nitrogen in small, enclosed spaces. "
               "The nitrogen will displace the air and cause you to pass out and "
               "eventually die. The bottom line is to know what you’re working "
               "with, be smart, and never work alone."))

    b.append(h4("32.8 References", "32.8 References"))
    b.append(refs(REFS))

    return "".join(b)
