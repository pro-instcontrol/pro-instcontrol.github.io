# -*- coding: utf-8 -*-
"""Hydrocarbon Processing unit 2, second half (PDF pp. 12-20).

Amine treating (with its continued page) and Ammonia (the six applications
from the process index, including the continued page of the Invensys entry).
"""
from hp_common import fig, note, p
import hpfig02 as F


def body_vi():
    b = []

    # ---- Amine treating (PDF p. 12) ----
    b.append(p("<b>Xử lý bằng amin</b>"))
    b.append(p("<b>Ứng dụng.</b> Làm ngọt khí là một quá trình phổ biến trong các "
               "nhà máy xử lý khí. Khí ẩm từ hệ thống thu gom thường chứa các chất "
               "gây ô nhiễm (CO2, H2S và mercaptan) phải được giảm đến mức quy định "
               "trước khi xuất khí. Trong tháp làm ngọt bằng amin, việc giảm một "
               "trong các chất gây ô nhiễm này được ưu tiên hơn các chất kia. Đạt "
               "được thông số khí bán ra nhờ xử lý hóa học bổ sung, ví dụ, làm sạch "
               "khí để giảm mức H2S."))
    b.append(p("Real-Time Optimizer của Emerson có thể cải thiện vận hành, đồng thời "
               "giảm đáng kể mức tiêu thụ năng lượng và hóa chất hằng năm. Real-Time "
               "Optimizer là một trong các công nghệ điều khiển và mô hình hóa tiên "
               "tiến tạo nên kiến trúc nhà máy kỹ thuật số PlantWeb của Emerson nhằm "
               "hạ chi phí sản xuất."))
    b.append(p("<b>Chiến lược điều khiển.</b> Việc vận hành nhà máy khí để đạt thông "
               "số khí trở nên phức tạp do nhiều yếu tố:"))
    b.append(p("• Nhà máy nằm ở cuối hệ thống phân phối thu gom khí từ một hoặc nhiều "
               "mỏ. Các mỏ thường sản xuất khí có chất lượng khác nhau. Khí ẩm đến vì "
               "thế chịu những biến động lớn về cả thành phần lẫn mức độ nhiễm bẩn, "
               "cũng như về lưu lượng do các sự cố giàn khoan mà nhà máy cuối không "
               "kiểm soát được."))
    b.append(p("• Người vận hành có nhiều tay điều khiển trên quá trình có thể thao "
               "tác để đạt được kết quả tương tự. Thường thì các ca khác nhau vận "
               "hành quá trình theo cách rất khác nhau nhưng vẫn đạt được cùng mục "
               "tiêu sản xuất."))
    b.append(p("• Quá trình vận hành có thể gồm nhiều dây chuyền, và người vận hành "
               "phải pha trộn khí từ các dây chuyền riêng lẻ để đạt các mục tiêu "
               "chất lượng yêu cầu."))
    b.append(p("• Các khoản phạt tài chính khi không đạt chỉ tiêu rất lớn, và bất cứ "
               "điều gì khác hơn là sự không tuân thủ ngắn hạn đều rất không mong "
               "muốn."))
    b.append(p("Những yếu tố này làm cho các nhà máy xử lý khí trở thành đối tượng phù "
               "hợp để áp dụng các kỹ thuật tối ưu hóa. Real-Time Optimizer có hai "
               "thành phần cốt lõi: các mô hình toán học thời gian thực của các thiết "
               "bị trong quá trình và các thuật toán tối ưu hóa phi tuyến. Các mô "
               "hình mô phỏng hoạt động của các thiết bị trong quá trình xử lý khí. "
               "Các thuật toán tối ưu hóa dự đoán, cho các điều kiện quá trình hiện "
               "tại, sự kết hợp tối ưu của các điểm đặt điều khiển thỏa mãn cả mục "
               "tiêu vận hành lẫn kinh tế."))
    b.append(p("Một dây chuyền xử lý khí có nhiều bậc tự do sẵn có, ví dụ, cả điểm "
               "phun lẫn tốc độ phun chất lỏng, tốc độ đi vòng và điều khiển nhiệt độ "
               "đầu vào. Real-Time Optimizer xem xét ngay lập tức nguyên nhân và hệ "
               "quả của mọi biến số, từ đó cung cấp điểm tối ưu toàn cục cho dây "
               "chuyền quá trình thay vì nghiệm tối ưu cục bộ. Những biến số có ảnh "
               "hưởng không đáng kể đến vận hành quá trình được cho trọng số như "
               "nhau. Nhờ vậy, có thể khai thác lợi ích từ việc tối ưu hóa các điều "
               "khiển mà thông thường người vận hành không xem xét."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Bản OCR của trang in ngắt nhiều từ ở cuối "
                  "dòng (ví dụ 'sig-nificantly', 'architec-ture' và 'specifica-tions') "
                  "và dùng các ký tự vùng riêng làm ký hiệu đầu dòng. Những chỗ này đã "
                  "được ghép lại và thay bằng dấu đầu dòng thông thường trong bản dịch."))
    b.append(fig(4, F.fig_f024()))

    # ---- Amine treating, continued (PDF p. 13) ----
    b.append(p("<b>Xử lý bằng amin (tiếp theo)</b>"))
    b.append(p("Một ưu điểm nữa của Real-Time Optimizer là theo bản chất của nó, hệ "
               "thống sẽ đẩy quá trình cho đến khi bị giới hạn bởi các ràng buộc, từ "
               "đó khai thác lợi ích tối đa. Người vận hành thường vận hành quá trình "
               "để duy trì thoải mái bên trong các ràng buộc của quá trình."))
    b.append(p("<b>Kinh tế.</b> Việc áp dụng công nghệ này vào quá trình làm ngọt khí "
               "của một nhà máy khí mang lại các lợi ích sau: giảm mức sử dụng hóa "
               "chất và tiêu thụ năng lượng hằng năm, cải thiện ra quyết định và dự "
               "báo cho các biến động thành phần quá trình sắp tới."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được triển khai tại "
               "một địa điểm."))
    b.append(p("<b>Đơn vị cấp phép.</b> Emerson Process Management."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Dải màu xanh 'CLICK HERE to e-mail for "
                  "more information' xuất hiện ở cuối nhiều mục là đồ họa tài trợ của "
                  "trang web, không phải nội dung của sổ tay; nó được bỏ qua trong "
                  "bản dịch."))

    # ---- Ammonia, AspenTech (PDF p. 14) ----
    b.append(p("<b>Amonia</b>"))
    b.append(p("<b>Ứng dụng.</b> Hiệu quả lợi nhuận của nhà máy amonia được tối đa hóa "
               "khi thiết bị được đẩy đồng thời đến các giới hạn vận hành có lợi nhất "
               "cho lò reform sơ cấp/thứ cấp, vòng tổng hợp, thùng tổng hợp và các "
               "phần làm lạnh và hơi. Việc đưa các phần này vào một bộ điều khiển đa "
               "biến duy nhất cải thiện độ bền vững, xử lý đồng thời mọi tương tác và "
               "ràng buộc của thiết bị, đưa các biến kinh tế then chốt vào và nâng cao "
               "độ tin cậy của hệ thống điều khiển. Bộ điều khiển DMCplus của Aspen "
               "Technology rất phù hợp cho các ứng dụng quy mô lớn này vì nó mang lại "
               "lợi ích tối đa và thời gian hoạt động cao. Nó đồng thời đẩy thiết bị "
               "chống lại nhiều ràng buộc, tối ưu hóa các điều kiện kinh tế then chốt "
               "của thiết bị với mô hình Aspen Plus Optimizer toàn nhà máy, nghiêm "
               "ngặt."))
    b.append(p("<b>Chiến lược điều khiển.</b> Mục tiêu điều khiển tiên tiến chủ yếu là "
               "tối đa hóa lợi nhuận bằng cách thao tác thông lượng thiết bị, mức thoát "
               "mêtan của lò reform thứ cấp, mức tiêu thụ riêng về khí nhiên liệu và "
               "hơi, độ chuyển hóa khí tổng hợp, nồng độ chất trơ tổng ở đầu vào thùng "
               "tổng hợp và công suất làm lạnh, đồng thời tuân thủ mọi ràng buộc vận "
               "hành và an toàn."))
    b.append(p("Bộ điều khiển DMCplus duy trì các biến được điều khiển then chốt ở một "
               "mục tiêu do người vận hành nhập hoặc trong các giới hạn điều khiển. "
               "Các biến điều khiển then chốt gồm tỷ lệ H/N, tỷ lệ hơi/carbon, hàm "
               "lượng oxy trong khí thải, mức thoát mêtan thứ cấp, áp suất vòng khí "
               "tổng hợp, nhiệt độ đầu vào giường thùng tổng hợp, nồng độ chất trơ "
               "tổng ở đầu vào thùng tổng hợp và công suất làm lạnh. Bộ điều khiển "
               "duy trì các biến được điều khiển này và đồng thời thao tác các biến "
               "then chốt của thiết bị để đạt các mục tiêu cụ thể, chịu sự ràng buộc "
               "của các điều kiện vận hành. Các biến ràng buộc gồm tốc độ máy nén và "
               "áp suất đầu ra, áp suất đầu vào của chuyển dịch nhiệt độ cao, vị trí "
               "van quạt thông gió hút và quạt cưỡng bức, nhiệt độ đầu ra giường thùng "
               "tổng hợp và vị trí van dập. Các biến thao tác then chốt gồm lượng khí "
               "đầu vào nhà máy, tỷ lệ hơi/khí, không khí quá trình, nhiệt độ đầu ra "
               "lò reform sơ cấp và quạt thông gió hút và quạt cưỡng bức, áp suất hút "
               "máy nén, lưu lượng dập thùng tổng hợp và lưu lượng khí xả vòng tổng "
               "hợp. Một bộ điều khiển nhà máy amonia điển hình có 20 biến thao tác, "
               "6 biến tiền tiếp và 45 biến được điều khiển."))
    b.append(p("Tính năng lập trình tuyến tính (LP) và mục tiêu ngoài của bộ điều "
               "khiển DMCplus đẩy nhà máy đến các điều kiện vận hành có lợi nhất chịu "
               "ràng buộc. Phép tính động của bộ điều khiển xử lý các ràng buộc trên "
               "các động tác thao tác trong tương lai và lập kế hoạch cho các biến "
               "thao tác để đưa hệ thống đến điểm tối ưu bị ràng buộc này, đảm bảo "
               "ổn định hệ thống."))
    b.append(p("Gói Aspen Plus Optimizer dạng phương trình mở xác định và gửi các mục "
               "tiêu điều kiện tối ưu về mặt kinh tế đến bộ điều khiển DMCplus cho "
               "các biến kinh tế then chốt như lượng khí đầu vào, tỷ lệ H/N, tỷ lệ "
               "hơi/carbon, mức thoát mêtan thứ cấp, phân bố nhiệt độ giường thùng "
               "tổng hợp, tốc độ xả vòng tổng hợp và áp suất hút máy nén. Gói tối ưu "
               "hóa dùng mô hình quá trình toàn nhà máy, nghiêm ngặt, để tính đến "
               "tương tác giữa mọi biến độc lập và phụ thuộc."))
    b.append(p("Mô hình này gồm lò reform sơ cấp, lò reform thứ cấp, các lò phản ứng "
               "chuyển dịch khí nước, hệ thống loại bỏ CO2 và các lò phản ứng tổng hợp "
               "amonia kèm động học, các máy nén khí tổng hợp và làm lạnh, tất cả bộ "
               "trao đổi nhiệt, cũng như các tiện ích chính. Một gói cấu hình đa dụng "
               "kết nối cơ sở dữ liệu thời gian thực và hệ thống điều khiển với gói "
               "tối ưu hóa. Gói này tự động xử lý truy cập cơ sở dữ liệu, kiểm "
               "tra/lấy trung bình dữ liệu, phát hiện trạng thái ổn định và phối hợp "
               "ràng buộc với bộ điều khiển."))
    b.append(p("<b>Kinh tế.</b> Lợi ích điều khiển và tối ưu hóa điển hình là tăng "
               "thông lượng 2–5% và tiết kiệm 2–5% tiêu thụ khí nhiên liệu trên mỗi "
               "đơn vị nguyên liệu. Lợi ích tối ưu hóa thường chiếm từ một phần ba "
               "đến một phần hai tổng lợi ích."))
    b.append(p("<b>Các lắp đặt thương mại.</b> AspenTech đã hoàn thành năm ứng dụng "
               "điều khiển tiên tiến, ba lắp đặt tối ưu hóa trực tuyến và một ứng "
               "dụng ngoại tuyến. Một số nghiên cứu đang được tiến hành."))
    b.append(p("<b>Đơn vị cấp phép.</b> Aspen Technology, Inc."))

    # ---- Ammonia, Emerson (PDF p. 15) ----
    b.append(p("<b>Amonia</b>"))
    b.append(p("<b>Ứng dụng.</b> Giải pháp của Emerson cho điều khiển nhà máy amonia "
               "được cung cấp theo cách tiếp cận nhiều tầng, gồm cả điều khiển tiên "
               "tiến truyền thống và các bộ điều khiển tối ưu đa biến, mà hiệu năng "
               "tổng thể của chúng được điều phối bởi một bộ tối ưu hóa thời gian "
               "thực."))
    b.append(p("Các bộ tối ưu hóa là công nghệ điều khiển và mô hình hóa tiên tiến "
               "giúp kiến trúc nhà máy kỹ thuật số PlantWeb tăng sản lượng đồng thời "
               "giảm chi phí."))
    b.append(p("<b>Chiến lược điều khiển.</b> Các bộ điều khiển tầng cơ sở gồm:"))
    b.append(p("• Tỷ lệ H/N. Một bộ điều khiển dự đoán theo mô hình (MPC) điều khiển "
               "khí đầu vào thùng tổng hợp bằng cách thay đổi tỷ lệ không khí/khí tại "
               "lò reform thứ cấp. Bộ điều khiển có thể thao tác cả lượng không khí và "
               "lượng khí đầu vào để tối đa hóa thông lượng chống lại ràng buộc hoạt "
               "động mạnh nhất."))
    b.append(p("• Hơi đối với đầu vào. Hơi cấp cho lò reform sơ cấp được lập tỷ lệ theo "
               "lưu lượng hydrocarbon đầu vào, dùng tỷ lệ thích ứng phụ thuộc vào phân "
               "tích hydrocarbon. Bộ điều khiển dựa trên mô hình này cũng ước tính "
               "tốc độ đóng cốc và điều chỉnh tỷ lệ hơi cho phù hợp với chu kỳ bảo "
               "trì."))
    b.append(p("• Rò rỉ mêtan. Điểm đặt nhiệt độ đầu ra lò reform sơ cấp được dùng để "
               "điều khiển mức rò rỉ mêtan từ lò reform thứ cấp, giảm tổn thất do xả "
               "và cải thiện độ ổn định chuyển hóa. Bộ điều khiển tối ưu có thể được "
               "dùng để cân bằng giữa tổn thất do xả và chi phí đốt lò reform."))
    b.append(p("• Xả chất trơ. Biện pháp này tối đa hóa áp suất vòng trong khi giữ "
               "thành phần đầu vào thùng tổng hợp ở mức mục tiêu. Phân tích trực "
               "tuyến cải thiện đáp ứng của vòng này và cung cấp phản hồi cho điều "
               "khiển lò reform sơ cấp."))
    b.append(p("• Cân bằng cuộn ống lò reform. Sản lượng hydro mục tiêu được duy trì "
               "bất chấp thành phần khí đầu vào thay đổi. Lưu lượng khí nhiên liệu "
               "được phân bổ cho các đầu đốt riêng lẻ để giảm thiểu sự khác biệt "
               "nhiệt độ giữa các đầu ống."))
    b.append(p("• Điều khiển thùng tổng hợp. Bộ điều khiển đa biến duy trì phân bố "
               "nhiệt độ giường thùng tổng hợp bằng cách thao tác các lưu lượng dập. "
               "Nó tối đa hóa độ chuyển hóa amonia chịu ràng buộc lưu lượng dập và "
               "ràng buộc nhiệt của xúc tác."))
    b.append(p("• Các thùng chuyển dịch. Độ chuyển hóa CO được điều khiển bằng cách "
               "thao tác nhiệt độ đầu vào của các thùng chuyển dịch nhiệt độ cao, "
               "nhiệt độ thấp và thùng bảo vệ (nếu có), để tính đến sự suy giảm xúc "
               "tác."))
    b.append(p("• Làm lạnh. Hệ thống này giám sát và mô hình hóa hệ thống làm mát để "
               "tận dụng các biến động theo ngày và theo mùa của công suất làm mát "
               "bằng cách thay đổi áp suất vận hành."))
    b.append(p("Hệ thống hoàn chỉnh gồm một giải pháp tối ưu hóa thời gian thực phi "
               "tuyến, nghiêm ngặt, cung cấp các điều kiện vận hành tối ưu cho toàn "
               "nhà máy sau mỗi 20–30 phút. Tương tác giữa các bộ điều khiển khác nhau "
               "và bộ tối ưu hóa được quản lý bởi một bộ điều phối tổng thể với các "
               "nhiệm vụ sau:"))
    b.append(p("• Các quỹ đạo động dự đoán được chuyển từ bộ điều khiển này sang bộ "
               "điều khiển kế tiếp"))
    b.append(p("• Các điểm đặt tối ưu được áp dụng tại các chân trời của bộ điều "
               "khiển động"))
    b.append(p("• Cấu trúc giá của bộ tối ưu hóa được chuyển đến các bộ điều khiển "
               "tối ưu đa biến thích hợp, các bộ này phản hồi bằng cập nhật thời gian "
               "thực của mức ràng buộc thực."))
    b.append(p("<b>Kinh tế.</b> Thường thì sản lượng amonia tăng 3–5% và mức tiêu thụ "
               "năng lượng giảm 1.6–1.8 MJ/te. Tối ưu hóa chiếm khoảng 25% tổng lợi "
               "ích này. Vận hành ổn định hơn làm giảm độ biến thiên của quá trình và "
               "cho phép quá trình tiến gần hơn đến các ràng buộc. Nó cũng kéo dài "
               "tuổi thọ xúc tác và cho phép phạm vi vận hành rộng hơn (giảm tải lớn "
               "hơn)."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được áp dụng tại ba "
               "nhà máy amonia lớn, trong đó có hai nhà máy dùng các tiện ích tối ưu "
               "hóa vòng kín."))
    b.append(p("<b>Đơn vị cấp phép.</b> Emerson Process Management."))

    # ---- Ammonia, GE Energy (PDF p. 16) ----
    b.append(p("<b>Amonia</b>"))
    b.append(p("<b>Ứng dụng.</b> Sản xuất amonia từ khí tự nhiên đại diện cho một cơ "
               "hội cho điều khiển đa biến phi tuyến giải quyết nhiều yếu tố ảnh hưởng "
               "đến vận hành nhà máy. Đó là: ảnh hưởng kinh tế của giá nguyên liệu (khí "
               "tự nhiên) và sản phẩm (amonia) từ cung/cầu nông sản và thời tiết; các "
               "hạn chế về công suất và thông lượng; và độ biến thiên của chất lượng "
               "và thành phần khí đầu vào đối với hiệu năng sản lượng."))
    b.append(p("<b>Chiến lược điều khiển.</b> MVC Ammonia có sự tích hợp các mô-đun "
               "điều khiển đa biến với tối ưu hóa kinh tế tổng thể từ:"))
    b.append(p("• Điều khiển tích hợp. Hệ thống giám sát và điều khiển, trong các ràng "
               "buộc đã cho, lưu lượng lớn nhất hoặc mong muốn đến nhà máy. Nó thao "
               "tác và duy trì các đại lượng sau: lưu lượng khí đầu vào, lưu lượng hơi "
               "tới lò reform sơ cấp (tỷ lệ hơi/carbon), lưu lượng khí xả, áp suất hút "
               "đầu vào máy nén vòng tổng hợp và áp suất hơi trung áp."))
    b.append(p("• Mô-đun lò reform sơ cấp. Độ chuyển hóa hydro được duy trì bằng cách "
               "điều khiển nhiệt độ đầu ra đầu ống và mức rò rỉ mêtan mong muốn thông "
               "qua thao tác lưu lượng khí nhiên liệu tới đầu đốt vòm và áp suất khí "
               "nhiên liệu tới đầu đốt đường hầm."))
    b.append(p("• Mô-đun cân bằng ống đứng lò reform sơ cấp. Mô-đun cân bằng ống đứng "
               "giảm thiểu sự khác biệt nhiệt độ giữa các đầu ống trong đầu đốt vòm "
               "để duy trì độ chuyển hóa hydro cao hơn mà không tạo điểm nóng, bằng "
               "cách thao tác đầu ra bộ điều khiển của từng đầu đốt vòm cho mỗi hàng "
               "riêng lẻ."))
    b.append(p("• Điều khiển lò reform thứ cấp. Độ chuyển hóa hydro được duy trì ở mức "
               "rò rỉ mêtan và tỷ lệ H/N mong muốn bằng cách thao tác tốc độ máy nén "
               "không khí và lưu lượng không khí."))
    b.append(p("• Các thùng chuyển dịch. Độ chuyển hóa carbon monoxide được duy trì "
               "trong các thùng chuyển dịch bằng cách thao tác nhiệt độ đầu vào cho "
               "thùng chuyển dịch nhiệt độ cao (nếu có), nhiệt độ đầu vào cho thùng "
               "chuyển dịch bảo vệ và nhiệt độ đầu vào cho thùng chuyển dịch nhiệt độ "
               "thấp."))
    b.append(p("• Điều khiển loại bỏ carbon dioxide. Việc loại bỏ carbon dioxide được "
               "điều khiển bằng tốc độ hơi tẩy và tốc độ tuần hoàn MDEA."))
    b.append(p("• Điều khiển thùng tổng hợp amonia. Độ chuyển hóa amonia được tối đa "
               "hóa bằng cách điều khiển nhiệt độ giường từ lưu lượng đầu vào tới "
               "thùng, lưu lượng đi vòng lạnh tới thùng và các lưu lượng dập tới các "
               "thùng."))
    b.append(p("<b>Kinh tế.</b> Với MVC Ammonia, quá trình được vận hành êm ái và an "
               "toàn hơn. Lợi nhuận tăng thêm đạt được nhờ sản lượng amonia tăng từ "
               "2% đến 4% với mức giảm tiêu thụ năng lượng lên tới 1.5MMBtu trên mỗi "
               "tấn amonia."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ này đã được lắp đặt tại bốn "
               "cơ sở."))
    b.append(p("<b>Đơn vị cấp phép.</b> GE Energy, Optimization and Control."))

    # ---- Ammonia, Honeywell (PDF p. 17) ----
    b.append(p("<b>Amonia</b>"))
    b.append(p("<b>Ứng dụng.</b> Trong một thị trường bị chi phối bởi sản xuất chi phí "
               "thấp và bị cản trở bởi giá khí cao, các nhà sản xuất amonia sẽ được lợi "
               "từ các giải pháp điều khiển và tối ưu hóa ổn định vận hành, giảm thiểu "
               "năng lượng và rò rỉ mêtan, đồng thời tối đa hóa độ chuyển hóa và công "
               "suất. Các giải pháp điều khiển quá trình tiên tiến (APC) và tối ưu hóa "
               "có thể loại bỏ chi phí khỏi quá trình và cung cấp thông tin giá trị cho "
               "người vận hành và kỹ sư để vận hành nhà máy trong điều kiện tối ưu. "
               "Điều khiển tiên tiến và tối ưu hóa dựa trên mô hình áp đặt các điểm đặt "
               "tối ưu trong khi tôn trọng các ràng buộc vận hành thay đổi. Các ứng "
               "dụng thường gồm các phần nhà máy sau:"))
    b.append(p("• Các lò reform"))
    b.append(p("• Loại bỏ CO2"))
    b.append(p("• Thùng tổng hợp amonia."))
    b.append(p("<b>Chiến lược điều khiển.</b> Các thiết bị xử lý được điều khiển và "
               "tối ưu hóa cục bộ bằng bộ điều khiển đa biến Profit Controller của "
               "Honeywell. Profit Controller dựa trên thuật toán Robust Multivariable "
               "Predictive Control Technology (RMPCT). Thuật toán tiên tiến này giảm "
               "thiểu yêu cầu chỉnh định và duy trì điều khiển tốt trong điều kiện "
               "thay đổi và sai số mô hình. Phần sau tập trung vào các khu vực cụ thể "
               "của nhà máy:"))
    b.append(p("Các lò reform—Chiến lược điều khiển và tối ưu hóa cục bộ lò reform sơ "
               "cấp gồm tối đa hóa độ chuyển hóa mêtan với mức sử dụng nhiên liệu và "
               "đóng cốc tối thiểu. Nhiệt độ đầu ra lò reform, lưu lượng HC và tỷ lệ "
               "hơi/HC là các tay điều khiển chính để giữ thiết bị chạy qua các nhiễu "
               "loạn như thành phần khí nhiên liệu, thành phần đầu vào, v.v. Đối với "
               "lò reform thứ cấp, chiến lược điều khiển và tối ưu hóa tập trung duy "
               "trì tỷ lệ H2/N2 (quan trọng cho độ chuyển hóa amonia phía sau) và giảm "
               "thiểu rò rỉ mêtan bằng cách thao tác lưu lượng không khí. Profit "
               "Controller dễ dàng bù cho thời gian chết dài và động học của tỷ lệ "
               "H2/N2."))
    b.append(p("Loại bỏ CO2—Các chiến lược điều khiển tập trung giảm thiểu hàm lượng "
               "CO2 trong khí tổng hợp đã tinh chế và loại bỏ hiệu quả các nhiễu loạn "
               "đầu vào và amin (lưu lượng, nhiệt độ, v.v.). Điều khiển đa biến có thể "
               "xử lý hiệu quả sự cân bằng giữa lưu lượng amin và lưu lượng đun lại "
               "thiết bị tẩy để giảm chi phí tiện ích."))
    b.append(p("Thùng tổng hợp amonia—Các mục tiêu điều khiển và tối ưu hóa gồm tối "
               "đa hóa sản xuất amonia (nếu mong muốn), giảm thiểu sử dụng hơi và "
               "năng lượng, cải thiện tải máy nén làm lạnh và tăng tuổi thọ thiết bị "
               "cùng xúc tác. Profit Controller cung cấp điều khiển nồng độ chất trơ "
               "trong giới hạn áp suất vòng tổng hợp đã quy định để giảm thiểu biến "
               "động argon và mêtan."))
    b.append(p("<b>Tối ưu hóa.</b> Ngoài tối ưu hóa cục bộ do các bộ điều khiển riêng "
               "lẻ thực hiện, có thể đạt tối ưu hóa toàn cục bằng Profit Optimizer của "
               "Honeywell, một giải pháp tối ưu hóa động hiệu quả về chi phí. Tối ưu "
               "hóa toàn cục tập trung tối đa hóa lợi nhuận bằng cách tối ưu hóa doanh "
               "thu từ sản phẩm amonia và xuất khẩu hơi/CO2, đồng thời giảm thiểu "
               "tiêu thụ khí nhiên liệu/đầu vào trong khi tuân thủ các ràng buộc toàn "
               "cục."))
    b.append(p("<b>Kinh tế.</b> Các cải tiến điển hình từ điều khiển và tối ưu hóa "
               "tiên tiến là: tăng sản lượng 3–6% và giảm 8–12% mức sử dụng năng lượng. "
               "Thời gian thu hồi vốn điển hình dao động từ 6 đến 18 tháng."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Điều khiển đã được triển khai tại một "
               "nhà máy amonia với bảy lắp đặt lò reform tương tự khác. Ngoài ra, nhiều "
               "nghiên cứu về amonia đã được thực hiện."))
    b.append(p("<b>Đơn vị cấp phép.</b> Honeywell Industry Solutions."))

    # ---- Ammonia, Invensys (PDF p. 18) ----
    b.append(p("<b>Amonia</b>"))
    b.append(p("<b>Ứng dụng.</b> Bản chất tương tác của quá trình amonia rất lý tưởng "
               "để đạt lợi ích đáng kể từ một ứng dụng điều khiển đa biến. Tùy theo "
               "thị trường amonia hiện tại và giá khí, tính kinh tế biện minh cho việc "
               "áp dụng bộ điều khiển đa biến có thể ủng hộ sản lượng tối đa hoặc năng "
               "lượng tối thiểu ở một tỷ lệ sản xuất đã cho hoặc tối ưu. Các mục tiêu "
               "điều khiển điển hình gồm:"))
    b.append(p("• Tối đa hóa thông lượng khi có lợi về mặt kinh tế bằng cách đẩy các "
               "ràng buộc như năng lực nén không khí và khí tổng hợp"))
    b.append(p("• Giảm thiểu tỷ lệ hơi/carbon kiểm soát chịu các ràng buộc quá trình"))
    b.append(p("• Điều khiển nhiệt độ đầu ra lò reform sơ cấp (có thể xác định một điểm "
               "tối ưu về mặt năng suất so với năng lượng)"))
    b.append(p("• Cân bằng nhiệt độ các dây chuyền lò reform sơ cấp để cho phép nhiệt "
               "độ tổng cao hơn mà không tạo điểm nóng"))
    b.append(p("• Điều khiển tỷ lệ hydro/azot tại đầu vào lò phản ứng amonia"))
    b.append(p("• Điều khiển phân bố nhiệt độ thùng tổng hợp"))
    b.append(p("• Tối đa hóa độ chuyển hóa trong các thùng chuyển dịch và thiết bị "
               "metan hóa"))
    b.append(p("• Điều khiển loại bỏ carbon dioxide với mức sử dụng năng lượng tối "
               "thiểu (Thường thì nguồn năng lượng là hơi áp suất thấp dư thừa, không "
               "có giá trị kinh tế. Tuy nhiên, độ ổn định vận hành cải thiện của thiết "
               "bị sẽ mang lại lợi ích sản xuất.)"))
    b.append(p("• Kiểm soát chất trơ trong khi tuân thủ giới hạn áp suất vòng tổng hợp "
               "và tốc độ xả"))
    b.append(p("• Cải thiện thu hồi hydro từ khí xả"))
    b.append(p("• Giảm thiểu áp suất đường góp hơi áp suất thấp trong khi vẫn đáp ứng "
               "người dùng hơi áp suất thấp để cung cấp thêm công suất tuabin hơi với "
               "mức tiêu thụ hơi thấp hơn"))
    b.append(p("• Ổn định vận hành khi có điều kiện môi trường, thành phần khí đầu vào "
               "và nhiên liệu, cùng tốc độ tuần hoàn hydro thay đổi"))
    b.append(p("Có thể đưa lò reform sơ cấp, lò reform thứ cấp, các thùng chuyển dịch, "
               "cơ sở loại bỏ carbon dioxide, thiết bị metan hóa, vòng khí tổng hợp, "
               "lò phản ứng amonia, cơ sở thu hồi hydro, phần làm lạnh và hệ thống hơi "
               "vào điều khiển dự đoán đa biến của nhà máy amonia. Khi khả thi, có thể "
               "dùng bộ tối ưu hóa để xác định điểm đặt tối ưu cho bộ điều khiển đa "
               "biến của thiết bị."))
    b.append(p("<b>Chiến lược điều khiển.</b> Bộ điều khiển dự đoán đa biến thường được "
               "cấu hình để thao tác lượng khí tự nhiên đầu vào, tỷ lệ hơi/khí, không "
               "khí quá trình, nhiệt độ đầu ra lò reform, quạt thông gió, áp suất hút "
               "của vòng tổng hợp và máy nén làm lạnh, van dập thùng tổng hợp, khí xả, "
               "các tay điều khiển cân bằng hơi và các đại lượng khác. Các biến được "
               "điều khiển thường gồm tỷ lệ H/N đầu vào thùng tổng hợp, tỷ lệ "
               "hơi/carbon, hàm lượng oxy khí thải, rò rỉ mêtan, áp suất vòng tổng hợp, "
               "nhiệt độ đầu vào giường thùng tổng hợp, chất trơ tổng, tải làm lạnh và "
               "các ràng buộc quá trình khác."))
    b.append(p("Các nhà máy amonia chịu những thay đổi lớn về đầu vào do điều kiện môi "
               "trường ảnh hưởng đến năng lực nén không khí và thành phần khí nhiên "
               "liệu. Khả năng loại bỏ nhiễu của bộ điều khiển đa biến có thể làm giảm "
               "ảnh hưởng của những thay đổi này trong khi vận hành thiết bị gần hơn "
               "với các ràng buộc vật lý. Invensys độc lập về công nghệ điều khiển. "
               "Tuy nhiên, phần mềm Connoisseur thường được dùng. Nó cung cấp nhiều "
               "tính năng dưới một phí bản quyền duy nhất, gồm công nghệ thích ứng "
               "thời gian thực, nhiều bộ và loại mô hình, cùng môi trường lập trình "
               "vĩ mô thời gian thực tích hợp. Các mô hình mạng nơ-ron phi tuyến RBF và "
               "khả năng logic mờ cũng có sẵn. Nó loại bỏ các nhiễu không đo được thường "
               "gặp với thay đổi nhiệt độ môi trường bằng các mô hình dạng tự hồi quy "
               "với đầu vào ngoại sinh (ARX). Loại mô hình này thường có khả năng loại "
               "bỏ nhiễu không đo được vượt trội so với các sơ đồ điều khiển dựa trên "
               "mô hình đáp ứng xung hữu hạn (FIR) phi tham số."))
    b.append(p("<b>Kinh tế.</b> Đã ghi nhận mức tăng sản lượng 1-3% với mức giảm năng "
               "lượng 1-3% (khí đầu vào và nhiên liệu) trên mỗi tấn amonia sản xuất khi "
               "dùng điều khiển dự đoán đa biến. Ngoài ra, độ ổn định nhà máy được cải "
               "thiện với ít can thiệp hơn từ người vận hành và tuổi thọ thiết bị, chẳng "
               "hạn xúc tác và ống lò reform, được kéo dài nhờ ít sự cố quá trình hơn. "
               "Thời gian thu hồi dự án thường chỉ vài tháng."))
    b.append(note("<b>Ghi chú về bản gốc:</b> Trang in kết thúc bằng nhãn mũi tên "
                  "'Continued'. Tiêu đề 'Ammonia, continued' ở trang sau mở đầu hai "
                  "tiểu mục còn lại của cùng một ứng dụng; trong văn bản OCR tiêu đề "
                  "này xuất hiện sau các tiểu mục, nhưng bản in đặt nó ở đầu trang."))

    # ---- Ammonia, continued (PDF p. 19) ----
    b.append(p("<b>Amonia (tiếp theo)</b>"))
    b.append(p("<b>Các lắp đặt thương mại.</b> Năm lắp đặt điều khiển đa biến đã được "
               "áp dụng cho quá trình amonia."))
    b.append(p("<b>Đơn vị cấp phép.</b> Invensys Performance Solutions."))

    # ---- Ammonia, Yokogawa (PDF p. 20) ----
    b.append(p("<b>Amonia</b>"))
    b.append(p("<b>Ứng dụng.</b> Amonia được tổng hợp từ mêtan và oxy (không khí) thông "
               "qua reforming bằng hơi rồi chuyển hóa xúc tác. Một lò phản ứng nhiều "
               "giường được dùng để cải thiện độ chuyển hóa và hiệu quả năng lượng."))
    b.append(p("<b>Chiến lược điều khiển.</b> Có thể triển khai điều khiển tiên tiến và "
               "các phép tính hiệu năng nhà máy amonia trên một hệ thống điều khiển phân "
               "tán. Các mô-đun điều khiển sau được sử dụng."))
    b.append(p("Tỷ lệ H/N—Hệ thống điều khiển tỷ lệ H/N trong khí thùng tổng hợp bằng "
               "cách thao tác tỷ lệ không khí/khí tại lò reform thứ cấp. Một chiến lược "
               "thay thế thao tác khí đầu vào trong vận hành bị giới hạn không khí."))
    b.append(p("Hơi tới lò reform sơ cấp—Lưu lượng hơi được điều khiển theo tỷ lệ khối "
               "lượng thích hợp với lưu lượng hydrocarbon đầu vào đã đo."))
    b.append(p("Đốt lò reform—Lượng khí nhiên liệu cần để đạt nhiệt độ đầu ra mong muốn "
               "được tính từ cân bằng năng lượng trực tuyến."))
    b.append(p("Cân bằng cuộn ống lò reform—Trong khi duy trì nhiệt độ đầu ra tổng hợp "
               "mong muốn."))
    b.append(p("Xả và chất trơ—Tối đa hóa áp suất vòng mà không vượt quá giới hạn nồng "
               "độ chất trơ."))
    b.append(p("Rò rỉ mêtan—Nhiệt độ lò reform sơ cấp được điều chỉnh đáp ứng mức mêtan "
               "ở đầu ra lò reform thứ cấp."))
    b.append(p("Điều khiển bộ phận amin—Lưu lượng amin nghèo và nhiệt lượng đầu vào tháp "
               "tái sinh được điều chỉnh để giảm thiểu tiêu thụ năng lượng."))
    b.append(p("Phân bố nhiệt độ thùng tổng hợp—Hệ thống điều khiển nhiệt độ giường lò "
               "phản ứng bằng cách thao tác nhiều lưu lượng dập. Các kỹ thuật đa biến và "
               "ràng buộc đối phó với tương tác giữa các giường và cho phép vận hành gần "
               "giới hạn lưu lượng dập tối đa và giới hạn nhiệt của xúc tác."))
    b.append(p("Tối đa hóa thông lượng—Vận hành chống lại các giới hạn cao về lưu lượng "
               "đầu vào, áp suất hút máy nén khí hoặc các ràng buộc khác."))
    b.append(p("<b>Kinh tế.</b> Lợi ích gồm sản lượng amonia tăng thêm 3–5% từ cùng một "
               "lượng khí đầu vào, vận hành quá trình ổn định hơn trong phạm vi giảm tải "
               "lớn hơn và tăng tuổi thọ xúc tác."))
    b.append(p("<b>Các lắp đặt thương mại.</b> Công nghệ điều khiển tiên tiến này đã "
               "được lắp đặt tại bốn nhà máy thương mại."))
    b.append(p("<b>Đơn vị cấp phép.</b> Yokogawa Corporation of America, Systems Division."))
    b.append(fig(5, F.fig_f025()))

    return "".join(b)


def body_en():
    b = []

    # ---- Amine treating (PDF p. 12) ----
    b.append(p("<b>Amine treating</b>"))
    b.append(p("<b>Application.</b> Gas sweetening is a common process in gas processing "
               "plants. Wet gas from the gathering systems typically contains levels of "
               "contaminants (CO2, H2S and mercaptans) that must be reduced to "
               "specification levels for gas export. In an amine sweetening column, "
               "reducing one of these contaminants is preferential to the others. Sales "
               "gas specification is achieved by further chemical processing, e.g., gas "
               "polishing to reduce H2S levels."))
    b.append(p("Emerson's Real-Time Optimizer can improve operations while significantly "
               "reducing annual energy consumption and chemical usage. Real-Time "
               "Optimizer is one of the advanced control and modeling technologies that "
               "powers Emerson's PlantWeb digital plant architecture to lower production "
               "costs."))
    b.append(p("<b>Control strategy.</b> Operation of a gas plant to achieve gas "
               "specifications is made complex by a number of factors:"))
    b.append(p("• The plant is at the end of a delivery system gathering gas from one or "
               "more fields. The fields typically produce gas of differing quality. The "
               "landed wet gas is thus subject to significant swings in both composition "
               "and contamination levels, as well as flowrates due to platform outages "
               "over which the terminal has no control."))
    b.append(p("• The operator has many handles on the process that can be manipulated to "
               "achieve similar end results. It is common for different shifts to "
               "operate the process in contrasting fashions, yet achieve the same "
               "production goals."))
    b.append(p("• The operating process could be multitrain, and the operator must blend "
               "gas from individual trains to meet the required quality targets."))
    b.append(p("• The financial penalties for missing targets are prohibitive, and "
               "anything other than short-term noncompliance is highly undesirable."))
    b.append(p("These factors make gas treatment plants suitable candidates for applying "
               "optimization techniques. The Real-Time Optimizer has two core elements: "
               "the real-time mathematical models of the process units and the nonlinear "
               "optimization algorithms. The models simulate operation of the units on "
               "the gas treatment process. The optimization algorithms predict, for the "
               "current process conditions, the optimal combination of control setpoints "
               "that satisfies both the operational and economic objectives."))
    b.append(p("A gas treatment train has many available degrees of freedom, e.g., both "
               "liquid injection points and rates, bypass rates and feed temperature "
               "controls. Real-Time Optimizer considers the cause and effect of all "
               "variables instantaneously, thereby providing a global optimal point for "
               "the process train as opposed to a local optimal solution. Those variables "
               "that have a less significant effect on process operation are lent equal "
               "weight. Thus, benefit can be extracted from optimizing controls that "
               "would not normally be considered by the operators."))
    b.append(note("<b>Source note:</b> The OCR of the printed page breaks several words "
                  "at line ends (for example, 'sig-nificantly', 'architec-ture' and "
                  "'specifica-tions') and uses private-use glyphs as bullet markers. "
                  "These have been rejoined and rendered with ordinary bullet marks in "
                  "this translation."))
    b.append(fig(4, F.fig_f024()))

    # ---- Amine treating, continued (PDF p. 13) ----
    b.append(p("<b>Amine treating, continued</b>"))
    b.append(p("A further advantage of Real-Time Optimizer is that by its very nature it "
               "will push the process until it is limited by constraints, thus extracting "
               "maximum benefit. Operators will typically operate the process to sit "
               "comfortably within the process constraints."))
    b.append(p("<b>Economics.</b> Applying this technology to the gas sweetening process "
               "of a gas plant has the following benefits: reduced annual chemicals usage "
               "and energy consumption, and improved decision-making and forecasting for "
               "upcoming process composition swings."))
    b.append(p("<b>Commercial installations.</b> This technology has been implemented at "
               "one site."))
    b.append(p("<b>Licensor.</b> Emerson Process Management."))
    b.append(note("<b>Source note:</b> The blue 'CLICK HERE to e-mail for more "
                  "information' strip that closes several entries is web-page sponsor "
                  "artwork, not handbook text; it is omitted from this translation."))

    # ---- Ammonia, AspenTech (PDF p. 14) ----
    b.append(p("<b>Ammonia</b>"))
    b.append(p("<b>Application.</b> Ammonia plant profitability is maximized when the unit "
               "is simultaneously pushed to its most profitable operating limits for the "
               "primary/secondary reformer, synthesis loop, converter, and refrigeration "
               "and steam sections. Incorporating these sections into a single "
               "multivariable controller improves robustness, simultaneously handles all "
               "unit interactions and constraints, includes key economic variables, and "
               "improves the control system reliability. Aspen Technology's DMCplus "
               "controller is extremely appropriate for these large applications because "
               "it delivers maximum benefits and high on-stream time. It simultaneously "
               "pushes the unit against multiple constraints, optimizing key economic "
               "conditions of the unit with a plantwide, rigorous Aspen Plus Optimizer "
               "model."))
    b.append(p("<b>Control strategy.</b> The principle advanced control objectives are to "
               "maximize profit by manipulating unit throughput, secondary reformer "
               "methane slip, specific fuel gas and steam consumption, synthesis gas "
               "conversion, converter inlet total inerts concentration and refrigeration "
               "capacity, while honoring all operating and safety constraints."))
    b.append(p("The DMCplus controller maintains key controlled variables to either an "
               "operator-entered target or within control limits. Key control variables "
               "include H/N ratio, steam/carbon ratio, flue gas oxygen, secondary methane "
               "slip, synthesis gas loop pressure, converter bed inlet temperatures, "
               "converter inlet total inerts concentration and refrigeration capacity. "
               "The controller maintains these controlled variables and simultaneously "
               "manipulates key unit variables to achieve the specific objectives, subject "
               "to operating constraints. Constraint variables include compressor speeds "
               "and discharge pressures, high-temperature shift inlet pressure, induced "
               "and forced draft fan valve positions, converter bed outlet temperatures "
               "and quench flow valve positions. The key manipulated variables include "
               "plant gas feed, steam/gas ratio, process air, primary reformer outlet "
               "temperature and induced and forced draft fans, compressor suction "
               "pressures, converter quench flows and synthesis loop purge gas flow. A "
               "typical ammonia plant controller has 20 manipulated, 6 feedforward and 45 "
               "controlled variables."))
    b.append(p("The DMCplus controller's linear program (LP) and external target features "
               "drive the plant to its most profitable operating conditions subject to "
               "constraints. The controller's dynamic calculation handles the constraints "
               "on the future manipulated variable moves and creates a plan for the "
               "manipulated variables to bring the system to this constrained optimum, "
               "assuring system stability."))
    b.append(p("The open-equation Aspen Plus Optimizer package determines and sends "
               "economically optimal condition targets to the DMCplus controller for key "
               "economic variables such as gas feed, H/N ratio, steam/carbon ratio, "
               "secondary methane slip, converter bed temperature profile, synthesis loop "
               "purge rate and compressor suction pressures. The optimization package "
               "uses a plantwide, rigorous process model to account for interactions "
               "between all independent and dependent variables."))
    b.append(p("This model includes the primary reformer, secondary reformer, water gas "
               "shift reactors, CO2 removal system, and ammonia synthesis reactors with "
               "kinetics, the syngas and refrigeration compressors, all heat exchangers, "
               "as well as major utilities. A general-purpose configuration package "
               "interfaces the real-time database and control system to the optimization "
               "package. It automatically handles database access, data "
               "verification/averaging, steady state detection and constraint "
               "coordination with the controller."))
    b.append(p("<b>Economics.</b> Typical control and optimization benefits are 2–5% "
               "increased throughput and 2–5% fuel gas consumption savings per unit of "
               "feed. Optimization benefits typically account for one-third to one-half "
               "of the total benefits."))
    b.append(p("<b>Commercial installations.</b> AspenTech has completed five advanced "
               "control applications, three online optimization installations and one "
               "offline application. Several studies are in progress."))
    b.append(p("<b>Licensor.</b> Aspen Technology, Inc."))

    # ---- Ammonia, Emerson (PDF p. 15) ----
    b.append(p("<b>Ammonia</b>"))
    b.append(p("<b>Application.</b> Emerson's solution for ammonia plant control is "
               "provided by a multilayer approach, containing both traditional advanced "
               "controls and multivariable, optimizing controllers, whose overall "
               "performance is coordinated by a real-time optimizer."))
    b.append(p("Optimizers are advanced control and modeling technologies that enable "
               "PlantWeb digital plant architecture to increase production yield while "
               "reducing cost."))
    b.append(p("<b>Control strategy.</b> The base level controllers consist of:"))
    b.append(p("• H/N ratio. A model predictive controller (MPC) controls the synthesis "
               "converter inlet gas by varying the air/gas ratio at the secondary "
               "reformer. The controller can manipulate both air and feed gas rates, to "
               "maximize throughput against the most active constraint."))
    b.append(p("• Steam to feed. Steam to the primary reformer is ratioed to the "
               "hydrocarbon feed rate, using an adaptive ratio dependent on the "
               "hydrocarbon analysis. This model-based controller also estimates coking "
               "rate and adjusts the steam ratio to fit in with maintenance cycles."))
    b.append(p("• Methane leakage. The primary reformer exit temperature setpoint is used "
               "to control methane leakage from the secondary reformer, reducing purge "
               "loss and improving conversion stability. The optimizing controller can "
               "be used to balance between purge losses and reformer firing costs."))
    b.append(p("• Inerts purge. This maximizes loop pressure while keeping converter inlet "
               "composition at its target level. Online analysis improves the response "
               "of this loop and provides feedback to the primary reformer control."))
    b.append(p("• Reformer coil balancing. Target hydrogen production is maintained "
               "against changing feed gas composition. Fuel gas flow is distributed to "
               "the individual burners to minimize the temperature differences between "
               "the tube headers."))
    b.append(p("• Converter control. Multivariable controller maintains a converter bed "
               "temperature profile by manipulating the quench flows. It maximizes "
               "ammonia conversion against quench flow and catalyst thermal constraints."))
    b.append(p("• Shift converters. CO conversion is controlled by manipulating inlet "
               "temperatures to the high temperatures, low temperatures and guard (if "
               "possible) converters, to account for catalyst decay."))
    b.append(p("• Refrigeration. This monitors and models the cooling system to take "
               "advantage of diurnal and seasonal variations in cooling capacity by "
               "altering the operating pressure."))
    b.append(p("The complete system includes a rigorous, nonlinear real-time optimization "
               "solution that provides the optimal operating conditions for the whole "
               "plant, every 20–30 minutes. The interaction between the various "
               "controllers and the optimizer are managed by an overall coordinator with "
               "the following duties:"))
    b.append(p("• Predicted dynamic trajectories are passed from one controller to the "
               "next"))
    b.append(p("• Optimal setpoints are applied at the dynamic controller horizons"))
    b.append(p("• Optimizer price structures are passed to the appropriate multivariable "
               "optimizing controllers, which respond with real-time updates of the true "
               "constraint levels."))
    b.append(p("<b>Economics.</b> Typically, ammonia yields are increased by 3–5%, and "
               "energy consumption reduced by 1.6–1.8 MJ/te. Optimization accounts for "
               "about 25% of these overall benefits. More stable operation reduces "
               "process variability and enables the process to push closer to "
               "constraints. It also increases catalyst life and allows wider operating "
               "ranges (greater turndown)."))
    b.append(p("<b>Commercial installations.</b> This technology has been applied on "
               "three major ammonia plants, two of which use the closed-loop optimization "
               "facilities."))
    b.append(p("<b>Licensor.</b> Emerson Process Management."))

    # ---- Ammonia, GE Energy (PDF p. 16) ----
    b.append(p("<b>Ammonia</b>"))
    b.append(p("<b>Application.</b> Ammonia production from natural gas represents an "
               "opportunity for nonlinear multivariable control that addresses several "
               "factors affecting plant operations. They are: economic effects of "
               "feedstock (natural gas) and product (ammonia) prices from agricultural "
               "products supply/demand and weather; capacity and throughput limitations; "
               "and variability of gas feedstock quality and composition on yield "
               "performance."))
    b.append(p("<b>Control strategy.</b> MVC Ammonia features the integration of "
               "multivariable control modules with overall economic optimization from:"))
    b.append(p("• Integrated control. The system monitors and controls, within given "
               "constraints, the maximum or desired flow to the plant. It manipulates and "
               "maintains the following: inlet gas flow, steam flow to primary reformer "
               "(steam/carbon ratio), purge gas flow, synthesis loop compressor inlet "
               "suction pressure and medium steam pressure."))
    b.append(p("• Primary reformer module. Hydrogen conversion is maintained by "
               "controlling the exit header temperature and desired methane leakage by "
               "manipulating the fuel gas flow to arch burners and fuel gas pressure to "
               "tunnel burners."))
    b.append(p("• Primary reformer riser balancing module. The riser balancing module "
               "minimizes the temperature difference between the tube headers within "
               "arch burners to maintain higher hydrogen conversion without creating hot "
               "spots by manipulating the arch burner(s)' controller output for each "
               "individual row."))
    b.append(p("• Secondary reformer control. Hydrogen conversion is maintained at a "
               "desired methane leakage and H/N ratio by manipulating the air compressor "
               "speed and air flow."))
    b.append(p("• Shift converters. Carbon monoxide conversion is maintained in the shift "
               "converters by manipulating the inlet feed temperature to the "
               "high-temperature shift converter (if possible), inlet feed temperature "
               "to the guard shift converter and inlet feed temperature to the low "
               "temperature shift converter."))
    b.append(p("• Carbon dioxide removal control. Carbon dioxide removal is controlled "
               "by the stripping steam rate and MDEA circulation rate."))
    b.append(p("• Ammonia converter control. Conversion of ammonia is maximized by "
               "control of the bed temperatures from inlet feed flow to the converter, "
               "cold bypass flow to the converter and quench flows to the converters."))
    b.append(p("<b>Economics.</b> With MVC Ammonia, the process is operated more smoothly "
               "and safely. Increased profits are obtained from ammonia production "
               "increases of 2% to 4% with energy consumption decreases of up to 1.5MMBtu "
               "per ton of ammonia."))
    b.append(p("<b>Commercial installations.</b> This technology has been installed at "
               "four facilities."))
    b.append(p("<b>Licensor.</b> GE Energy, Optimization and Control."))

    # ---- Ammonia, Honeywell (PDF p. 17) ----
    b.append(p("<b>Ammonia</b>"))
    b.append(p("<b>Application.</b> In a market driven by low-cost production and "
               "hampered by high gas prices, ammonia producers will benefit from control "
               "and optimization solutions that stabilize operation, minimize energy and "
               "methane leakage, and maximize conversion and capacity. Advanced process "
               "control (APC) and optimization solutions can drive cost out of the "
               "process and provide valuable information to operators and engineers to "
               "operate the plant at optimum conditions. Model-based advanced control and "
               "optimization enforces the optimum setpoints while respecting changing "
               "operating constraints. Applications normally include the following plant "
               "sections:"))
    b.append(p("• Reformers"))
    b.append(p("• CO2 Removal"))
    b.append(p("• Ammonia converter."))
    b.append(p("<b>Control strategy.</b> Processing units are controlled and locally "
               "optimized using Honeywell's multivariable Profit Controller. Profit "
               "Controller is based on the Robust Multivariable Predictive Control "
               "Technology (RMPCT) algorithm. This advanced algorithm minimizes tuning "
               "requirements and maintains good control under changing conditions and "
               "model error. The following focuses on particular plant areas:"))
    b.append(p("Reformers—The primary reformer control and local optimization strategy "
               "includes maximizing methane conversion with minimum fuel usage and "
               "coking. Reformer exit temperature, HC flow and steam/HC ratio are the "
               "primary handles to keep the unit running through disturbances such as "
               "fuel gas composition, feed composition, etc. For the secondary reformer, "
               "control and optimization strategies focus on maintaining H2/N2 ratio "
               "(critical to downstream ammonia conversion) and minimizing methane "
               "leakage by manipulating air flow. Profit Controller readily compensates "
               "for the long dead-time and dynamics of the H2/N2 ratio."))
    b.append(p("CO2 removal—Control strategies focus on minimizing CO2 content in the "
               "purified syngas and effectively rejecting feed and amine disturbances "
               "(flow, temperature, etc.). Multivariable control can effectively handle "
               "the balance between amine flow and stripper reboiler flow to minimize "
               "utility cost."))
    b.append(p("Ammonia converter—Control and optimization objectives include maximizing "
               "ammonia production (if desired), minimizing steam and energy usage, "
               "improving refrigeration compressor loading and increasing equipment and "
               "catalyst life. Profit Controller provides control of inerts concentration "
               "within specified synthesis loop pressure limits to minimize argon and "
               "methane fluctuations."))
    b.append(p("<b>Optimization.</b> In addition to local optimization performed by "
               "individual controllers, global optimization can be achieved using "
               "Honeywell's Profit Optimizer, a cost-effective, dynamic optimization "
               "solution. Global optimization would focus on maximizing profits by "
               "optimizing ammonia product and steam/CO2 export revenues and minimizing "
               "fuel/feed gas consumption while honoring global constraints."))
    b.append(p("<b>Economics.</b> Typical improvements from advanced controls and "
               "optimization are: 3–6% increased production and 8–12% reduced energy "
               "usage. Typical paybacks range from 6 to 18 months."))
    b.append(p("<b>Commercial installations.</b> Controls have been implemented at one "
               "ammonia plant with seven other similar reformer installations. In "
               "addition, numerous ammonia studies have been performed."))
    b.append(p("<b>Licensor.</b> Honeywell Industry Solutions."))

    # ---- Ammonia, Invensys (PDF p. 18) ----
    b.append(p("<b>Ammonia</b>"))
    b.append(p("<b>Application.</b> The interactive nature of the ammonia process is "
               "ideal for realizing significant benefits from a multivariable control "
               "application. Depending on the current ammonia market and gas prices, the "
               "economics justifying the application of a multivariable controller may "
               "favor maximum production or minimum energy at a given or optimum "
               "production rate. Typical control objectives include:"))
    b.append(p("• Maximizing throughput when economic to do so by pushing constraints "
               "such as air and synthesis gas compression capabilities"))
    b.append(p("• Minimizing controlling steam-to-carbon ratio subject to process "
               "constraints"))
    b.append(p("• Controlling primary reformer exit temperature (an optimum may be "
               "determined for yield versus energy considerations)"))
    b.append(p("• Balancing primary reformer pass temperatures to allow higher overall "
               "temperature without creating hot spots"))
    b.append(p("• Controlling hydrogen-to-nitrogen ratio at the ammonia reactor inlet"))
    b.append(p("• Controlling synthesis converter temperature profile"))
    b.append(p("• Maximizing conversion in the shift converters and methanator"))
    b.append(p("• Controlling carbon dioxide removal with minimal energy usage (Often "
               "the energy source is excess low-pressure steam with no economic value. "
               "However, the improved operating stability of the unit will provide "
               "production benefits.)"))
    b.append(p("• Controlling the inerts while honoring limits of synthesis loop "
               "pressure and purge rates"))
    b.append(p("• Improving recovery of hydrogen from purge gas"))
    b.append(p("• Minimizing low-pressure steam header pressure while satisfying "
               "low-pressure steam users to provide additional steam turbine horsepower "
               "at lower steam consumption"))
    b.append(p("• Stabilizing operations in the presence of changing ambient conditions, "
               "feed and fuel gas composition, and hydrogen recycle rates"))
    b.append(p("The primary reformer, secondary reformer, shift converters, carbon "
               "dioxide removal facilities, methanator, synthesis gas loop, ammonia "
               "reactor, hydrogen recovery facilities, refrigeration section and steam "
               "system can all be considered in multivariable predictive control of an "
               "ammonia plant. Where feasible, an optimizer can be applied to determine "
               "optimum setpoints for the unit multivariable controller."))
    b.append(p("<b>Control strategy.</b> The multivariable predictive controller typically "
               "is configured to manipulate natural gas feed, steam/gas ratio, process "
               "air, reformer outlet temperature, draft fans, synthesis loop and "
               "refrigeration compressor suction pressures, converter quench valves, "
               "purge gas, steam balance handles and others. Controlled variables "
               "typically include converter inlet H/N ratio, steam/carbon ratio, flue gas "
               "oxygen, methane leakage, synthesis loop pressure, converter bed inlet "
               "temperatures, total inerts, refrigeration loading and other process "
               "constraints."))
    b.append(p("Ammonia plants are subject to large changes in feed due to ambient "
               "conditions affecting air compression capability and fuel gas "
               "composition. The disturbance rejection capabilities of a multivariable "
               "controller can lessen the affects of these changes while operating the "
               "equipment closer to physical constraints. Invensys is control technology "
               "independent. The Connoisseur software offering, however, is typically "
               "used. It offers a number of features all under a single license fee "
               "including real-time adaptive technology, multiple model sets and types, "
               "and an integrated real-time macro-programming environment. Nonlinear RBF "
               "neural network models and fuzzy logic capabilities are also available. It "
               "rejects unmeasured disturbances common with ambient temperature changes "
               "with its auto-regressive with exogenous input (ARX) type models. This "
               "model type often has superior unmeasured disturbance rejection "
               "capabilities over control schemes based on nonparametric finite impulse "
               "response (FIR) models."))
    b.append(p("<b>Economics.</b> Production increases of 1-3% with 1-3% energy reductions "
               "(feed and fuel gas) per ton of ammonia produced have been experienced "
               "with multivariable predictive control. In addition, plant stability is "
               "improved with less operator intervention and the equipment life, such as "
               "catalyst and reformer tubes, is extended due to fewer process excursions. "
               "Project payouts are typically a few months."))
    b.append(note("<b>Source note:</b> The printed page ends with a 'Continued' arrow "
                  "label. The 'Ammonia, continued' heading on the following page opens "
                  "the remaining two subsections of the same application; in the OCR "
                  "text extraction that heading appears after those subsections, but the "
                  "printed page places it at the top."))

    # ---- Ammonia, continued (PDF p. 19) ----
    b.append(p("<b>Ammonia, continued</b>"))
    b.append(p("<b>Commercial installations.</b> Five multivariable control installations "
               "have been applied to the ammonia process."))
    b.append(p("<b>Licensor.</b> Invensys Performance Solutions."))

    # ---- Ammonia, Yokogawa (PDF p. 20) ----
    b.append(p("<b>Ammonia</b>"))
    b.append(p("<b>Application.</b> Ammonia is synthesized from methane and oxygen (air) "
               "by steam reforming followed by catalytic conversion. A multiple-bed "
               "reactor is used to improve conversion and energy efficiency."))
    b.append(p("<b>Control strategy.</b> Advanced controls and ammonia plant performance "
               "calculations can be implemented on a distributed control system. The "
               "following control modules are utilized."))
    b.append(p("H/N ratio—The system controls H/N ratio in synthesis converter gas by "
               "manipulating air/gas ratio at the secondary reformer. An alternate "
               "strategy manipulates feed gas during air limited operation."))
    b.append(p("Steam to primary reformer—Steam flow is controlled in proper mass "
               "proportion to the measured flow of feed hydrocarbons."))
    b.append(p("Reformer firing—The fuel gas required to produce the desired effluent "
               "temperature is calculated from an online energy balance."))
    b.append(p("Reformer coil balancing—While maintaining the desired combined outlet "
               "temperature."))
    b.append(p("Purge and inerts—Maximizes loop pressure without exceeding an inerts "
               "concentration limit."))
    b.append(p("Methane leakage—Primary reformer temperature is adjusted in response to "
               "methane in the secondary reformer outlet."))
    b.append(p("Amine unit control—Lean amine flow rate and regenerator heat input are "
               "adjusted to minimize energy consumption."))
    b.append(p("Synthesis converter temperature profile—The system controls reactor bed "
               "temperatures by manipulating multiple quench flows. Multivariable and "
               "constraint techniques counteract bed interactions and permit operation "
               "near maximum quench flow limits and catalyst thermal limits."))
    b.append(p("Throughput maximization—Operates against high limits on feed rate, gas "
               "compressor suction pressure, or other constraints."))
    b.append(p("<b>Economics.</b> Benefits include 3–5% more ammonia production from the "
               "same quantity of feed gas, more stable process operation over a larger "
               "turndown ratio, and increased catalyst life."))
    b.append(p("<b>Commercial installations.</b> This advanced control technology has "
               "been installed in four commercial plants."))
    b.append(p("<b>Licensor.</b> Yokogawa Corporation of America, Systems Division."))
    b.append(fig(5, F.fig_f025()))

    return "".join(b)
