# -*- coding: utf-8 -*-
"""ABOK Unit 13 — Topic 13, Advanced Process Control (prose writer A).

Opener plus sections 13.1-13.4 in Vietnamese and English: figures 13-1..13-5,
equations (13-1)..(13-10) and the eight unnumbered worked substitutions.
The integration shell supplies the h2/h3, references, author bio, source note
and unofficial-translation paragraph.
"""
from abok_common import h4, p, ul, eq, fig
import abokfig13 as F

BYLINE = "Gregory K. McMillan · ISA, 2006 (2nd ed.)"

# Numbered equations — printed notation retained (underscore subscripts,
# '*' for multiplication, spelled-out minimum/maximum, CV_E/SD_E in 13-2).
E1 = "E_s = (CV_n − SP_n) / S_E"
E2 = "ΔE_s = [(CV_E − SP_n) - (CV_{n-1} − SP_{n-1})] / SD_E"
E3 = "P_E = 0.5 + 0.5*E_s"
E4 = "N_E = 0.5 - 0.5*E_s"
E5 = "P_ΔE = 0.5 + 0.5*ΔE_s"
E6 = "N_ΔE = 0.5 - 0.5*ΔE_s"
E7 = "P_ΔMV = minimum (N_E, N_ΔE)"
E8 = "Z_ΔMV = maximum (minimum (N_E, P_ΔE), minimum (P_E, N_ΔE))"
E9 = "N_ΔMV = minimum (P_E, P_ΔE)"
E10 = "ΔMV = (P_ΔMV − N_ΔMV) / (P_ΔMV + Z_ΔMV + N_ΔMV) * S_ΔMV"

# The eight worked substitutions printed under the numbered formulas.
W1 = "= 0.5 + 0.5*(-0.8) = 0.1"
W2 = "= 0.5 - 0.5*(-0.8) = 0.9"
W3 = "= 0.5 + 0.5*(-0.2) = 0.4"
W4 = "= 0.5 - 0.5*(-0.2) = 0.6"
W5 = "= minimum (0.9, 0.6) = 0.6"
W6 = "= maximum (minimum (0.9, 0.4), minimum (0.1, 0.6)) = 0.4"
W7 = "= minimum (0.1, 0.4) = 0.1"
W8 = "= (0.6 − 0.1) / (0.6 + 0.4 + 0.1) * S_ΔMV = 0.45 * S_ΔMV"


def body_vi():
    b = []
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Cơ sở",
        "Điều khiển logic mờ",
        "Điều khiển thích nghi",
        "Điều khiển dự báo mô hình",
        "Tối ưu hóa thời gian thực",
        "Khả năng và hạn chế",
        "Chi phí và lợi ích",
        "Tài liệu tham khảo",
    ]))

    b.append(h4("13.1 Cơ sở", "13.1 Fundamentals"))
    b.append(p("Trong điều khiển tiến trình nâng cao, kiến thức về quy trình thông qua "
               "các mô hình quy trình được dùng để làm cho hệ thống điều khiển trở nên "
               "thông minh hơn. Chủ đề Lập mô hình Quy trình cho thấy các mô hình quy "
               "trình định lượng có thể cung cấp các biến điều khiển suy ra, chẳng hạn "
               "như thành phần của dòng vật liệu, có thể rẻ hơn, nhanh hơn và đáng tin "
               "cậy hơn so với các phép đo từ máy phân tích hiện trường. Trong phần "
               "này, các mô hình định lượng từ phần trước và các mô hình định tính dựa "
               "trên logic mờ được dùng để cung cấp các cài đặt chỉnh định bộ điều "
               "khiển, giá trị đặt và thuật toán tốt hơn cho điều khiển phản hồi và "
               "điều khiển đầu vào (feedforward)."))

    b.append(h4("13.2 Điều khiển logic mờ", "13.2 Fuzzy Logic Control"))
    b.append(p("Logic mờ dùng các thước đo định tính trong các luật ngôn ngữ mô phỏng "
               "các đặc tính phi tuyến, nhanh và hiệp đồng của logic con người. Các "
               "thước đo định tính là các dấu hiệu, chẳng hạn như “âm” và “dương”, và "
               "các kích thước tương đối, chẳng hạn như “nhỏ” và “vừa phải”. Các luật "
               "ngôn ngữ thường có dạng các câu lệnh “Nếu, Thì”. Giá trị tương đối được "
               "tỷ lệ hóa từ -1 đến +1 của mỗi tiền đề (điều kiện) và mỗi hệ quả (kết "
               "quả) được xác định bởi các hàm thuộc, thường được biểu diễn bằng hình "
               "học là các tam giác và các thanh. Kỹ thuật và thuật ngữ này không được "
               "hiểu rộng rãi và được giải thích rõ nhất bằng cách xem xét một ví dụ "
               "đơn giản nhưng quan trọng trong công nghiệp."))
    b.append(p("Trong ngành công nghiệp chế biến, một bộ điều khiển logic mờ chỉ cần "
               "bốn luật đã thay thế thành công một bộ điều khiển tỷ lệ - tích phân "
               "(PI). Đối với bộ điều khiển tác động nghịch, các luật đó là:"))
    b.append(ul([
        "Luật 1: Nếu sai số là âm và độ thay đổi của sai số là âm thì độ thay đổi của "
        "đầu ra là dương.",
        "Luật 2: Nếu sai số là âm và độ thay đổi của sai số là dương thì độ thay đổi "
        "của đầu ra là zero.",
        "Luật 3: Nếu sai số là dương và độ thay đổi của sai số là âm thì độ thay đổi "
        "của đầu ra là zero.",
        "Luật 4: Nếu sai số là dương và độ thay đổi của sai số là dương thì độ thay "
        "đổi của đầu ra là âm.",
    ]))
    b.append(p("Bộ điều khiển PI hoạt động để giữ một đầu ra từ quy trình, gọi là biến "
               "điều khiển (CV), ở một điểm vận hành mong muốn gọi là giá trị đặt (SP), "
               "bằng cách điều chỉnh một đầu vào của quy trình gọi là biến thao tác "
               "(MV). Sai số điều khiển (E) là biến điều khiển trừ đi giá trị đặt. Các "
               "chỉ số dưới “n” và “n-1” biểu thị giá trị của biến tại các lần quét n "
               "và n-1. CV, SP và E trong thuật toán điều khiển PI được chuyển đổi "
               "thành phần trăm của thang đo, còn MV là phần trăm của thang đo của "
               "đại lượng được thao tác, có thể là van, tốc độ hoặc giá trị đặt. Trong "
               "thuật toán logic mờ, các biến này được chuyển đổi thành giá trị phân "
               "số từ -1 đến +1 dựa trên các hệ số tỷ lệ mà người dùng phải nhập cho "
               "mỗi biến. Bộ điều khiển PI được chỉnh định bằng cách điều chỉnh hệ số "
               "khuếch đại hoặc dải tỷ lệ và thời gian tích phân. Bộ điều khiển logic "
               "mờ được chỉnh định bằng cách điều chỉnh các hệ số tỷ lệ."))
    b.append(p("Các luật của bộ thay thế logic mờ cho bộ điều khiển PI có hai tiền đề "
               "(điều kiện) và một hệ quả (kết quả). Các đầu vào mờ cho tiền đề thứ "
               "nhất và thứ hai lần lượt là sai số đã tỷ lệ hóa (E_s) và độ thay đổi "
               "của sai số đã tỷ lệ hóa (ΔE_s). Quá trình fuzzification các đầu vào "
               "của bộ điều khiển PI, gồm biến điều khiển (CV) và giá trị đặt (SP), để "
               "tạo ra các đầu vào mờ có giá trị từ -1 đến +1, được tính từ các hệ số "
               "tỷ lệ cho sai số (S_E) và độ thay đổi của sai số (S_ΔE)."))
    b.append(eq(E1, "13-1"))
    b.append(eq(E2, "13-2"))
    b.append(p("Để hiểu rõ hơn cách thuật toán hoạt động, xét một sai số bằng -80% thang "
               "sai số (E = -0.8*S_E) và một độ thay đổi của sai số bằng -20% thang độ "
               "thay đổi của sai số (ΔE = -0.2*DS_E). Giá trị của tập thuộc “dương” cho "
               "sai số (P_E) và tập thuộc “âm” cho sai số (N_E) là giao điểm của đầu "
               "vào sai số đã tỷ lệ hóa với tam giác vuông tương ứng trong Hình 13-1 "
               "và có thể được tính cho từng tiền đề như sau:"))
    b.append(eq(E3, "13-3"))
    b.append(eq(W1))
    b.append(eq(E4, "13-4"))
    b.append(eq(W2))
    b.append(p("Giá trị của tập thuộc “dương” cho độ thay đổi của sai số (P_ΔE) và tập "
               "thuộc “âm” cho độ thay đổi của sai số (N_ΔE) là giao điểm của đầu vào "
               "độ thay đổi của sai số đã tỷ lệ hóa với tam giác vuông tương ứng trong "
               "Hình 13-2 và có thể được tính cho tiền đề như sau:"))
    b.append(eq(E5, "13-5"))
    b.append(eq(W3))
    b.append(eq(E6, "13-6"))
    b.append(eq(W4))
    b.append(p("Bộ điều khiển logic mờ tính toán một độ thay đổi của đầu ra, trở thành "
               "độ thay đổi của biến thao tác (ΔMV) cho điều khiển phản hồi. Giá trị "
               "của tập thuộc “dương” cho độ thay đổi của đầu ra (P_ΔMV), tập thuộc "
               "“âm” cho độ thay đổi của đầu ra (N_ΔMV) và tập thuộc “zero” cho độ "
               "thay đổi của đầu ra (Z_ΔMV) là chiều cao của các thanh trong Hình "
               "13-3 và có thể được tính cho bộ điều khiển tác động nghịch bằng cách "
               "đơn giản lấy giá trị nhỏ nhất của mỗi tiền đề:"))
    b.append(fig(1, F.fig_f1301()))
    b.append(fig(2, F.fig_f1302()))
    b.append(p("<b>Luật 1:</b>"))
    b.append(eq(E7, "13-7"))
    b.append(eq(W5))
    b.append(p("<b>Các luật 2 và 3:</b>"))
    b.append(eq(E8, "13-8"))
    b.append(eq(W6))
    b.append(p("<b>Luật 4:</b>"))
    b.append(eq(E9, "13-9"))
    b.append(eq(W7))
    b.append(p("Việc chuyển đổi độ thay đổi của đầu ra FLC thành độ thay đổi của biến "
               "thao tác (defuzzification) được thực hiện bằng cách tính trọng tâm "
               "(center of gravity, centroid) từ vị trí và chiều cao của thanh cho "
               "mỗi trong ba tập thuộc của đầu ra, nhân với hệ số tỷ lệ (S_ΔMV)."))
    b.append(eq(E10, "13-10"))
    b.append(eq(W8))
    b.append(p("Hệ số tỷ lệ FLC cho sai số, độ thay đổi của sai số và độ thay đổi của "
               "đầu ra có thể được tính từ một mô hình quy trình, từ các cài đặt "
               "chỉnh định hiện có của bộ điều khiển PI, hoặc từ chu kỳ và hệ số "
               "khuếch đại tới hạn được xác định bởi một bộ tự chỉnh định cho một phạm "
               "vi cụ thể của tỷ số thời gian trễ trên hằng số thời gian. Nếu kích "
               "thước danh định của các thay đổi giá trị đặt được đưa vào tính toán, "
               "có thể cải thiện đáp ứng giá trị đặt. Tác động vi phân trên các thay "
               "đổi của biến quy trình như được triển khai trong bộ điều khiển tỷ lệ - "
               "tích phân - vi phân (PID) công nghiệp có thể được thêm vào FLC."))
    b.append(p("Mặc dù đây là một ví dụ về cách logic mờ đã được triển khai thành công "
               "trên quy mô rộng, các thuật toán logic mờ riêng cho từng ứng dụng đã "
               "được phát triển để xử lý các phi tuyến tính nghiêm trọng và không xác "
               "định thay đổi, đặc biệt là những gì gặp phải trong điều khiển pH của "
               "nước thải nhà máy."))
    b.append(fig(3, F.fig_f1303()))

    b.append(h4("13.3 Điều khiển thích nghi", "13.3 Adaptive Control"))
    b.append(p("Thuật ngữ điều khiển thích nghi đã được dùng rộng rãi để mô tả bất kỳ "
               "ứng dụng nào mà cài đặt chỉnh định của bộ điều khiển được thay đổi. "
               "Ví dụ, các bộ điều khiển bình phương sai số và bộ điều khiển hệ số "
               "khuếch đại notch đã được gọi là bộ điều khiển thích nghi vì hệ số "
               "khuếch đại của bộ điều khiển được thay đổi theo hàm của sai số. Ngoài "
               "ra, các bộ tự chỉnh định “theo yêu cầu” tính toán cài đặt chỉnh định "
               "từ một trình tự thử nghiệm thủ công hoặc tự động do một người khởi "
               "xướng đôi khi cũng được gọi là thích nghi."))
    b.append(p("Phần này tập trung vào sự thích nghi của cài đặt chỉnh định bộ điều "
               "khiển PID, trong đó các mô hình quy trình định lượng được nhận dạng "
               "liên tục trực tuyến và được dùng để tính toán các cài đặt chỉnh định. "
               "Hình 13-4 cho thấy cấu trúc chung của các bộ điều khiển “tự chỉnh "
               "định” này, gồm có một mô hình quy trình, một bộ giám sát và một tập "
               "luật chỉnh định. Người dùng có thể không biết điều gì đang diễn ra "
               "phía sau vì các thông số mô hình và luật chỉnh định có thể không hiển "
               "thị hoặc không truy cập được."))
    b.append(fig(4, F.fig_f1304()))
    b.append(p("Bộ điều khiển tự chỉnh định được áp dụng rộng rãi nhất trong ngành "
               "công nghiệp chế biến vào những năm 1980 dùng một mô hình heuristic dựa "
               "trên nhận dạng mẫu (pattern recognition). Hệ số khuếch đại của bộ điều "
               "khiển được tăng lên cho đến khi vòng lặp dao động. Chiều cao và khoảng "
               "thời gian của các đỉnh được dùng để tính độ quá đỉnh, chu kỳ và độ "
               "giảm chấn (suy giảm) của dao động. Sau đó, các luật chỉnh định dạng "
               "Ziegler-Nichols được áp dụng nhưng với tỷ số của thời gian reset và "
               "thời gian vi phân trên chu kỳ được thuật toán điều chỉnh."))
    b.append(p("Một thế hệ bộ điều khiển thích nghi mới đã được phát triển, nhận dạng "
               "các thông số sao cho sai số bình phương giữa đáp ứng của mô hình và "
               "đáp ứng của quy trình trước những thay đổi đã biết của giá trị đặt "
               "hoặc đầu ra bộ điều khiển là nhỏ nhất. Thuật toán dùng chuyển đổi mô "
               "hình (model switching — phương pháp thích nghi nhanh nhất đã biết) "
               "kết hợp nội suy thông số và tái định tâm (re-centering — cách tiếp "
               "cận tối ưu đã được chứng minh) để cho ra giá trị tốt nhất cho hệ số "
               "khuếch đại quy trình, thời gian trễ và hằng số thời gian. Các thông "
               "số mô hình có thể được lưu lịch sử và lưu trữ vào các vùng vận hành "
               "do người dùng định nghĩa như một hàm của bất kỳ biến quy trình hoặc "
               "biến thao tác nào. Các thông số mô hình đã lưu có thể được dùng để lập "
               "lịch trước (preemptive scheduling) các cài đặt chỉnh định khi bộ "
               "điều khiển đi vào một vùng, để bộ điều khiển không phải chờ một kích "
               "thích và thích nghi. Người dùng có thể thiết lập luật chỉnh định "
               "(Lambda, Internal Model Control và Ziegler-Nichols cải tiến), mức độ "
               "hiệu năng so với độ bền vững, chế độ (giám sát, học, lập lịch và "
               "thích nghi hoàn toàn) và các điểm kích hoạt."))
    b.append(p("Quy trình nhận dạng tương tự được dùng để tìm mô hình cho đáp ứng của "
               "quy trình trước các thay đổi của biến thao tác trong điều khiển phản "
               "hồi có thể được dùng để tìm mô hình cho đáp ứng của quy trình trước "
               "các nhiễu đo được. Sau đó, các mô hình quy trình phản hồi và đầu vào "
               "(feedforward) được dùng để tính hệ số khuếch đại feedforward cho đúng "
               "độ lớn và thời gian trễ cùng thời gian lead-lag của feedforward để "
               "hiệu chỉnh đúng thời điểm. Các mô hình này cũng có thể được lưu lịch "
               "sử và lưu trữ để lập lịch trước các cài đặt feedforward."))

    b.append(h4("13.4 Điều khiển dự báo mô hình",
                "13.4 Model Predictive Control"))
    b.append(p("Điều khiển dự báo mô hình (MPC) dùng các mô hình tăng lượng của quy "
               "trình, trong đó độ thay đổi của một biến điều khiển (CV) hoặc biến "
               "ràng buộc (AV) được dự báo cho một độ thay đổi của biến thao tác (MV) "
               "hoặc biến nhiễu (DV). Các giá trị ban đầu của biến điều khiển, biến "
               "ràng buộc, biến thao tác và biến nhiễu được đặt để khớp với các giá "
               "trị trong nhà máy khi MPC ở chế độ khởi tạo. MPC có thể chạy ở chế độ "
               "thủ công và các quỹ đạo được giám sát. Khi ở chế độ thủ công, một tín "
               "hiệu tính ngược từ các khối chức năng phía dưới được dùng để các biến "
               "thao tác bám theo các giá trị đặt thích hợp."))
    b.append(p("Một xem xét đơn giản hóa về chức năng của MPC giúp cung cấp sự hiểu "
               "biết tốt hơn, quan trọng cho thảo luận về khả năng và hạn chế của nó "
               "sau này. Hình 13-5 cho thấy đáp ứng của độ thay đổi biến điều khiển "
               "trước một thay đổi bước ở mỗi trong hai biến thao tác tại thời điểm "
               "zero. Nếu thay đổi bước của các biến thao tác lớn gấp đôi, đáp ứng "
               "riêng lẻ của biến điều khiển được dự báo sẽ lớn gấp đôi. Đồ thị dưới "
               "cùng cho thấy tổ hợp tuyến tính của hai đáp ứng. Các phi tuyến tính và "
               "sự tương quan có thể làm cho nguyên lý chồng chất tuyến tính (linear "
               "superposition) của các đáp ứng trở nên không chính xác."))
    b.append(fig(5, F.fig_f1305()))
    b.append(p("Mọi sai số giữa đáp ứng quy trình được mô hình hóa và đáp ứng thực tế "
               "đều xuất hiện dưới dạng sai số giữa giá trị dự báo và giá trị thực tế "
               "của biến điều khiển, như trong đồ thị phía trên của Hình 13-6. Một "
               "phần của sai số này sau đó được dùng để dịch chuyển (bias) vectơ quy "
               "trình, như trong đồ thị ở giữa. Thuật toán MPC sau đó tính toán một "
               "chuỗi các bước dịch chuyển của các biến thao tác sẽ tạo ra một vectơ "
               "điều khiển là ảnh phản chiếu (mirror image) của vectơ quy trình qua "
               "giá trị đặt, như trong đồ thị dưới cùng của Hình 13-6. Nếu không có "
               "phi tuyến tính, nhiễu tải hoặc sai lệch mô hình, đáp ứng dự báo và ảnh "
               "phản chiếu của nó sẽ triệt tiêu lẫn nhau, để biến điều khiển kết thúc "
               "tại giá trị đặt của nó. Tốc độ biến điều khiển đạt đến giá trị đặt phụ "
               "thuộc vào thời gian trễ của quy trình, hằng số thời gian, suppression "
               "bước dịch chuyển, giới hạn kích thước bước và số bước dịch chuyển được "
               "đặt cho các biến thao tác."))
    b.append(p("Bước dịch chuyển đầu tiên của biến thao tác thực chất là tổng tuyến "
               "tính của tất cả các bước dịch chuyển đầu tiên dựa trên các biến điều "
               "khiển, biến nhiễu và biến ràng buộc. Chỉ bước đầu tiên được thực hiện "
               "vì toàn bộ thuật toán được đánh giá lại ở lần thực thi bộ điều khiển "
               "tiếp theo."))
    b.append(p("Là một ví dụ về ứng dụng MPC đang nổi lên, xét một lò phản ứng mẻ có "
               "cấp liệu. Mục tiêu quy trình trong trường hợp này là giảm thiểu thời "
               "gian chu kỳ mẻ và tổn thất chất phản ứng và sản phẩm trong hệ thống "
               "đỉnh tháp. Trước hết, các bộ ước lượng trực tuyến dựa trên nguyên lý "
               "đầu tiên (first principle) được phát triển và đưa vào vận hành để "
               "cung cấp nồng độ trực tuyến của chất phản ứng trong dòng đỉnh và sản "
               "phẩm trong lò phản ứng khớp với các mẫu phân tích định kỳ của phòng "
               "thí nghiệm. Cấu hình MPC dùng các nồng độ này làm biến điều khiển, giá "
               "trị đặt nhiệt độ tụn hồi lưu và tỷ lệ chất phản ứng làm biến thao tác, "
               "vị trí van nước làm mát áo lò và tụn hồi lưu làm biến ràng buộc, và "
               "nhiệt độ lò cùng lưu lượng cấp liệu làm biến tối ưu. Nhiệt độ lò và "
               "tốc độ cấp chất phản ứng được tối đa hóa để giảm thời gian chu kỳ mẻ, "
               "nếu vị trí van nước làm mát dự kiến nằm dưới giới hạn cao của chúng. "
               "Cấu hình MPC được cho trong Hình 13-7, cùng các quỹ đạo tương đối cho "
               "từng ghép cặp của một biến điều khiển và biến ràng buộc với một biến "
               "thao tác."))
    b.append(p("Các mô hình MPC phải có khả năng cung cấp đáp ứng thời gian tương đối "
               "chính xác của độ thay đổi mỗi đầu ra quy trình (biến điều khiển hoặc "
               "biến ràng buộc) trước một độ thay đổi của mỗi đầu vào quy trình (biến "
               "thao tác hoặc biến nhiễu). Bất kỳ vòng điều khiển nào dùng các biến "
               "MPC này phải ở chế độ thủ công trong khi quy trình được thử nghiệm, "
               "nếu không thì rất khó, thậm chí không thể, tách đáp ứng của thuật toán "
               "và chỉnh định bộ điều khiển ra khỏi đáp ứng của quy trình. Nên tìm MPC "
               "có quy mô nhỏ nhất đáp ứng được mục tiêu quy trình để giảm thiểu số "
               "vòng ở chế độ thủ công và thời gian thử nghiệm."))
    b.append(p("Thử nghiệm quy trình đầu tiên thực hiện một thay đổi bước đơn giản ở "
               "mỗi MV và DV và thường được gọi là thử nghiệm va chạm (bump test). "
               "Thử nghiệm ban đầu này cung cấp ước lượng các thông số mô hình cũng "
               "như đánh giá kích thước bước và thời gian đạt trạng thái ổn định. Các "
               "thông số cung cấp ước lượng số điều kiện (condition number) của ma "
               "trận, rất quan trọng để đánh giá các biến đã chọn."))
    b.append(p("Thử nghiệm tiếp theo là một chuỗi nhiều bước hơn, mỗi bước được giữ "
               "trong thời gian dài nhất đến trạng thái ổn định, hoặc một dãy nhị phân "
               "giả ngẫu nhiên (PRBS). Thử nghiệm PRBS được ưu tiên vì nó kích thích "
               "nhiều tần số hơn của quy trình và khi kết hợp với mô hình nhiễu có thể "
               "loại bỏ ảnh hưởng của nhiễu và nhiễu tải. Trong thử nghiệm PRBS, mỗi "
               "bước tiếp theo ngược hướng với bước trước, giống như thử nghiệm va "
               "chạm, nhưng thời gian giữa các bước liên tiếp là ngẫu nhiên (như tung "
               "đồng xu). Tuy nhiên, một hoặc nhiều bước phải được giữ đến trạng thái "
               "ổn định và thời gian tối thiểu giữa các bước, gọi là thời gian lật "
               "(flip time), phải lớn hơn một phần của hằng số thời gian trễ (time "
               "lag). Về mặt lý thuyết, thời gian lật có thể nhỏ tới 1/8 của time lag, "
               "nhưng trên thực tế người ta thấy các quy trình công nghiệp thường "
               "yêu cầu flip time lớn hơn 1/2 của time lag."))
    b.append(p("Số lần lật và do đó thời gian của thử nghiệm PRBS được tăng lên đối "
               "với các quy trình có nhiều nhiễu và nhiễu không đo được. Thời gian "
               "thử nghiệm PRBS thông thường khoảng 10 lần thời gian dài nhất đến "
               "trạng thái ổn định nhân với số đầu vào quy trình. Ví dụ, thời gian thử "
               "nghiệm PRBS điển hình là bốn giờ đối với một quy trình có bốn biến "
               "thao tác và T98 lớn nhất là sáu phút. Đối với các cột chưng cất, thử "
               "nghiệm có thể dễ dàng kéo dài qua nhiều ca và dễ bị gián đoạn bởi vận "
               "hành bất thường. Mặc dù thử nghiệm PRBS về mặt lý thuyết có thể dịch "
               "chuyển tất cả các biến thao tác, các thử nghiệm PRBS thường được chia "
               "thành các thử nghiệm riêng cho từng biến thao tác để giảm rủi ro bị "
               "gián đoạn và làm cho quá trình nhận dạng dễ dàng hơn. Nếu dịch chuyển "
               "nhiều hơn một biến thao tác, điều quan trọng là các bước dịch chuyển "
               "không tương quan. Dãy PRBS được thiết kế để cung cấp thời gian bước "
               "ngẫu nhiên và các bước dịch chuyển không tương quan, nhằm đảm bảo "
               "phần mềm nhận dạng quy trình chứ không phải người vận hành."))
    b.append(p("Đôi khi ngay cả phần mềm tinh vi nhất cũng bị rối và có thể gây ra sai "
               "số lớn trong các thông số, thậm chí đáp ứng sai hướng. Kỹ sư nên ước "
               "lượng hệ số khuếch đại quy trình, thời gian trễ và hằng số thời gian "
               "trễ từ thử nghiệm va chạm đơn giản, và kiểm tra rằng hướng của mô hình "
               "và các ước lượng thông số phù hợp với các quan sát này và các nguyên "
               "lý cơ bản của quy trình. Các giá trị ước lượng thủ công có thể được "
               "dùng khi phần mềm không tìm được mô hình phù hợp với dữ liệu. Nguyên "
               "tắc là “nếu bạn nhìn thấy mô hình và nó hợp lý, hãy dùng nó.”"))

    return "".join(b)


def body_en():
    b = []
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Fundamentals",
        "Fuzzy Logic Control",
        "Adaptive Control",
        "Model Predictive Control",
        "Real Time Optimization",
        "Capabilities and Limitations",
        "Costs and Benefits",
        "References",
    ]))

    b.append(h4("13.1 Fundamentals", "13.1 Fundamentals"))
    b.append(p("In advanced process control, process knowledge by way of process models "
               "is used to make the control system more intelligent. The Process "
               "Modeling topic shows how quantitative process models can provide "
               "inferred controlled variables, such as stream compositions, that can "
               "be less expensive, faster, and more reliable than the measurements "
               "from field analyzers. In this section, the quantitative models from "
               "the previous section and qualitative models based on fuzzy logic are "
               "used to provide better controller tuning settings, setpoints, and "
               "algorithms for feedback and feedforward control."))

    b.append(h4("13.2 Fuzzy Logic Control", "13.2 Fuzzy Logic Control"))
    b.append(p("Fuzzy logic uses qualitative measures in linguistic rules that mimic "
               "the rapid nonlinear and synergistic characteristics of human logic. "
               "The qualitative measures are signs, such as “negative” and "
               "“positive,” and relative sizes, such as “small” and “moderate.” The "
               "linguistic rules usually take the form of “If, Then” statements. The "
               "relative value scaled from -1 to +1 of each antecedent (condition) "
               "and each consequent (result) is determined by membership functions "
               "that are often geometrically represented by triangles and bars. The "
               "technique and terminology is not commonly understood and is best "
               "explained by looking at a simple but significant example in "
               "industry."))
    b.append(p("In the process industry, a fuzzy logic controller that only requires "
               "four rules has successfully replaced a proportional-integral (PI) "
               "controller. For a reverse acting controller, these rules are:"))
    b.append(ul([
        "Rule 1: If the error is negative and the change in error is negative, then "
        "the change in output is positive.",
        "Rule 2: If the error is negative and the change in error is positive, then "
        "the change in output is zero.",
        "Rule 3: If the error is positive and the change in error is negative, then "
        "the change in output is zero.",
        "Rule 4: If the error is positive and the change in error is positive, then "
        "the change in output is negative.",
    ]))
    b.append(p("A PI controller works to keep an output from the process termed the "
               "controlled variable (CV) at a desired operating point called the "
               "setpoint (SP) by adjusting an input to the process known as the "
               "manipulated variable (MV). The control error (E) is the controlled "
               "variable minus the setpoint. The subscripts “n” and “n-1” denote the "
               "value of the variable at scans, n and n-1, respectively. The CV, SP, "
               "and E in a PI control algorithm are converted to percent of "
               "measurement scale, and the MV is the percent of the scale of "
               "whatever is manipulated, which could be a valve, speed, or setpoint. "
               "In a fuzzy logic algorithm, these variables are converted to "
               "fractional value from -1 to +1 based on scale factors that the user "
               "must enter for each variable. A PI controller is tuned by adjusting "
               "the gain or proportional band and integral time settings. A fuzzy "
               "logic controller is tuned by adjusting the scale factors."))
    b.append(p("The rules for the fuzzy logic replacement for a PI controller have two "
               "antecedents (conditions) and one consequent (result). The fuzzy "
               "inputs to the first and second antecedents are a scaled error (E_s), "
               "and a scaled change in error (ΔE_s), respectively. The fuzzification "
               "of the PI controller inputs, which is the controlled variable (CV) "
               "and the setpoint (SP), to provide these fuzzy inputs with values that "
               "range from -1 to +1 is computed from the scale factors for error "
               "(S_E) and change in error (S_ΔE)."))
    b.append(eq(E1, "13-1"))
    b.append(eq(E2, "13-2"))
    b.append(p("To better understand how the algorithm works, consider an error that "
               "is -80% of the error scale (E = -0.8*S_E) and a change in error that "
               "is -20% of the change in error scale (ΔE = -0.2*DS_E). The value of "
               "the “positive” membership set for the error (P_E) and the “negative” "
               "membership set for the error (N_E) is the intersection of the scaled "
               "error input with the respective right triangle in Figure 13-1 and "
               "can be computed as follows for each antecedent:"))
    b.append(eq(E3, "13-3"))
    b.append(eq(W1))
    b.append(eq(E4, "13-4"))
    b.append(eq(W2))
    b.append(p("The value of the “positive” membership set for the change in error "
               "(P_ΔE) and the “negative” membership set for the change in error "
               "(N_ΔE) is the intersection of the scaled change in error input with "
               "the respective right triangle in Figure 13-2 and can be computed as "
               "follows for antecedent:"))
    b.append(eq(E5, "13-5"))
    b.append(eq(W3))
    b.append(eq(E6, "13-6"))
    b.append(eq(W4))
    b.append(p("The FLC computes a change in output that becomes the change in the "
               "manipulated variable (ΔMV) for feedback control. The value of the "
               "“positive” membership set for the change in output (P_ΔMV), the "
               "“negative” membership set for the change in output (N_ΔMV), and the "
               "“zero” membership set for the change in output (Z_ΔMV) are the height "
               "of the bars in Figure 13-3 and can be computed as follows for a "
               "reverse acting controller by simply taking the minimum value of each "
               "antecedent:"))
    b.append(fig(1, F.fig_f1301()))
    b.append(fig(2, F.fig_f1302()))
    b.append(p("<b>Rule 1:</b>"))
    b.append(eq(E7, "13-7"))
    b.append(eq(W5))
    b.append(p("<b>Rules 2 and 3:</b>"))
    b.append(eq(E8, "13-8"))
    b.append(eq(W6))
    b.append(p("<b>Rule 4:</b>"))
    b.append(eq(E9, "13-9"))
    b.append(eq(W7))
    b.append(p("The conversion of the change in FLC output to a change in the "
               "manipulated variable (defuzzification) is done by computing the "
               "center of gravity (centroid) from the location and height of the bar "
               "for each of the 3 membership sets for the output multiplied by the "
               "scale factor (S_ΔMV)."))
    b.append(eq(E10, "13-10"))
    b.append(eq(W8))
    b.append(p("The FLC scale factor for the error, change in error, and change in "
               "output can be computed from a process model, existing PI controller "
               "tuning settings, or the ultimate period and gain identified by an "
               "auto tuner for a particular range of dead time to time constant "
               "ratios. If the nominal size of setpoint changes is included in the "
               "calculations, the setpoint response can be improved. Derivative "
               "action on changes in the process variable as implemented in an "
               "industrial proportional-integral-derivative (PID) can be added to the "
               "FLC."))
    b.append(p("While this was an example of how fuzzy logic has been successfully "
               "deployed on a wide scale, application specific fuzzy logic algorithms "
               "have been developed to deal with variable and severe unknown "
               "nonlinearities, particularly as would be encountered in the pH control "
               "of plant waste."))
    b.append(fig(3, F.fig_f1303()))

    b.append(h4("13.3 Adaptive Control", "13.3 Adaptive Control"))
    b.append(p("The term adaptive control has been liberally used to describe any "
               "application where the controller tuning was changed. For example, "
               "error squared and notch gain controllers have been called adaptive "
               "controllers because the controller gain is changed as a function of "
               "error. Also, “on demand” auto tuners that calculate tuning settings "
               "from a manual or automated test sequence initiated by a person have "
               "been sometimes termed adaptive."))
    b.append(p("This section will focus on the adaptation of the tuning of the PID "
               "controller, where quantitative process models are continuously "
               "identified online and used to compute tuning settings. Figure 13-4 "
               "shows the general structure of these “self-tuning” controllers, where "
               "there are a process model, supervisor, and a set of tuning rules. "
               "Users may not be aware what is at work behind the scene because the "
               "model parameters and tuning rules may not be visible or accessible."))
    b.append(fig(4, F.fig_f1304()))
    b.append(p("The most widely applied self tuning controller in the process industry "
               "in the 1980s used a heuristic model based on pattern recognition. The "
               "controller gain was increased until the loop oscillates. The height "
               "and time interval of peaks were used to compute the overshoot, "
               "period, and damping (decay) of the oscillation. The Ziegler-Nichols "
               "type tuning rules were then applied but with the ratios of the reset "
               "and derivative time to the period adjusted by the algorithm."))
    b.append(p("A new generation of adaptive controllers has been developed that "
               "identifies parameters that minimize the squared error between the "
               "response of the model and the process to known changes in the "
               "setpoint or output of the controller. The algorithm uses model "
               "switching (fastest known adaptation method) with parameter "
               "interpolation and re-centering (proven optimal approach) to provide "
               "the best value for the process gain, dead time, and the time "
               "constant. The model parameters can be historized and stored into "
               "user defined operating regions as a function of any process or "
               "manipulated variable. The stored model parameters can be used to "
               "provide a preemptive scheduling of the tuning settings when the "
               "controller enters a region so that controller does not have to wait "
               "for an excitation and adaptation. Tuning rules (Lambda, Internal "
               "Model Control, and modified Ziegler-Nichols), the degree of "
               "performance versus robustness, modes (monitoring, learning, "
               "scheduling, and full adaptive), and triggers can be set by the user."))
    b.append(p("The same identification procedure used to find the model for the "
               "process response to changes in the manipulated variable for feedback "
               "control can be used to find the model for the process response to "
               "measured disturbances. The feedback and feedforward process models "
               "are then used to compute the feedforward gain to give the correct "
               "magnitude and the feedforward delay and lead-lag time to provide the "
               "correct timing of the correction. These models can also be historized "
               "and stored for preemptive scheduling of feedforward settings."))

    b.append(h4("13.4 Model Predictive Control",
                "13.4 Model Predictive Control"))
    b.append(p("Model predictive control (MPC) uses incremental models of the process "
               "where the change in a controlled (CV) or constraint variable (AV) for "
               "a change in the manipulated (MV) or disturbance variable (DV) is "
               "predicted. The initial values of the controlled, constraint, "
               "manipulated, and disturbance variables are set to match those in the "
               "plant when the MPC is in the initialization mode. The MPC can be run "
               "in manual and the trajectories monitored. While in manual, a back "
               "calculated signal from the downstream function blocks is used so the "
               "manipulated variables track the appropriate setpoints."))
    b.append(p("A simplified review of the functionality of the MPC helps to provide "
               "a better understanding important for a later discussion of its "
               "capabilities and limitations. Figure 13-5 shows the response of a "
               "change in the controlled variable to a step change in each of two "
               "manipulated variables at time zero. If the step change in the "
               "manipulated variables was twice as large, the individual responses of "
               "the controlled variable would be predicted to be twice as large. The "
               "bottom plot shows the linear combination of the two responses. "
               "Nonlinearities and interdependencies can cause this principal of "
               "linear superposition of responses to be inaccurate."))
    b.append(fig(5, F.fig_f1305()))
    b.append(p("Any errors in the modeled versus actual process response shows up as "
               "an error between the predicted value and actual valve of the "
               "controlled variable as shown in the upper plot of Figure 13-6. A "
               "portion of this error is then used to bias the process vector as "
               "shown in the middle plot. The MPC algorithm then calculates a series "
               "of moves in the manipulated variables that will provide a control "
               "vector that is the mirror image of the process vector about the "
               "setpoint as shown in the bottom plot of Figure 13-6. If there are no "
               "nonlinearities, load upsets, or model mismatch, the predicted response "
               "and its mirror image should cancel out with the controlled variable "
               "ending up at its setpoint. How quickly the controlled variable reaches "
               "setpoint depends upon the process dead time, time constant, move "
               "suppression, move size limit, and number of moves set for the "
               "manipulated variables."))
    b.append(p("The first move in the manipulated variable is actually the linear "
               "summation of all the first moves based on controlled, disturbance, "
               "and constraint variables. Only the first move is executed because the "
               "whole algorithm is revaluated in the next controller execution."))
    b.append(p("As an example of an emerging MPC application, consider a feed-batch "
               "reactor. The process objectives in this case are to minimize batch "
               "cycle time and losses of reactant and product in the overhead system. "
               "Online first principal estimators are first developed and commissioned "
               "to provide online concentrations of the reactant in the overheads and "
               "product in the reactor that match periodic lab samples. The MPC setup "
               "uses these concentrations as controlled variables, the condenser "
               "temperature setpoint and reactant ratio as manipulated variables, the "
               "reactor jacket and condenser coolant valve positions as constraint "
               "variables, and the reactor temperature and feed flow as optimization "
               "variables. The reactor temperature and reactant feed rate is maximized "
               "to reduce the batch cycle time, if the projected coolant valve "
               "positions are below their high limit. The MPC setup is shown in Figure "
               "13-7 with the relative trajectories for each pairing of a controlled "
               "and constraint variable with a manipulated variable."))
    b.append(p("MPC Models must be able to provide a reasonably accurate time response "
               "of the change in each process output (controlled or constraint "
               "variable) for a change in each process input (manipulated or "
               "disturbance variable). Any control loops that use these MPC variables "
               "must be in manual while the process is tested, otherwise it is "
               "difficult to impossible to separate the response of the controller "
               "algorithms and tuning from the process. The smallest size MPC should "
               "be sought that meets the process objectives to minimize the number of "
               "loops in manual and the test time."))
    b.append(p("The first process test makes a simple step change in each MV and DV and "
               "is commonly known as a bump test. This initial test provides an "
               "estimate of the model parameters as well as an evaluation of the step "
               "size and time to steady state. The parameters provide an estimate of "
               "the condition number of the matrix that is critical for evaluation of "
               "the variables selected."))
    b.append(p("The next test is either a more numerous series of steps each held for "
               "the longest time to steady state or a pseudo random binary sequence "
               "(PRBS). The PRBS test is favored because it excites more of the "
               "frequencies of the process and when combined with a noise model can "
               "eliminate the effects of noise and load upsets. In a PRBS test, each "
               "subsequent step is in opposite directions like the bump test, but the "
               "time between successive steps is random (a coin toss). However, one "
               "or more of the steps must be held to steady state and the minimum time "
               "between steps, called the flip time, must be larger than a fraction "
               "of the time lag. Theoretically the flip time could be as small as 1/8 "
               "of the time lag, but in practice it has been found that industrial "
               "processes generally require flip times larger than 1/2 of the time "
               "lag."))
    b.append(p("The number of flips and consequently the duration of the PRBS test are "
               "increased for processes with extensive noise and unmeasured upsets. A "
               "normal PRBS test time is about 10 times the longest time to steady "
               "state multiplied by the number of process inputs. For example, a "
               "typical PRBS test time would be four hours for a process with four "
               "manipulated variables and a maximum T98 of six minutes. For "
               "distillation columns, the test can easily span several shifts and is "
               "susceptible to interruption by abnormal operation. While the PRBS test "
               "can theoretically make moves in all of the manipulated variables, "
               "PRBS tests are often broken up into individual tests for each "
               "manipulated variable to reduce the risk from an interruption and to "
               "make the identification process easier. If more than one manipulated "
               "variable is moved, it is important that the moves not be correlated. "
               "The PRBS sequence is designed to provide random step durations and "
               "uncorrelated moves to insure the software will identify the process "
               "rather than the operator."))
    b.append(p("Sometimes even the most sophisticated software gets confused and can "
               "cause gross errors in parameters and even a response in the wrong "
               "direction. The engineer should estimate the process gain, time delay, "
               "and time lag from the simple bump test and verify that the model "
               "direction and parameter estimates are consistent with these "
               "observations and process fundamentals. The manually estimated values "
               "can be used when the software has failed to find a model that fits the "
               "data. The rule is “if you can see the model, and it makes sense, use "
               "it.”"))

    return "".join(b)
