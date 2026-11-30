# -*- coding: utf-8 -*-
"""ABOK Unit 2 — Topic 2, Analytical Instrumentation.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 29-38
(printed pp. 19-28). The five printed figures and Table 2-1 are reproduced in
simplified vector / HTML form by abokfig02 and this module.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, table, fig
import abokfig02 as F

PAGES_SRC = 10
BYLINE = "James F. Tatera · ISA, 2006 (2nd ed.)"
TITLE_EN = "Analytical instrumentation"
TITLE_VI = "Thiết bị đo phân tích"

TABLE_ROWS = [
    ("Physical Properties", "Sulfur in Oil"),
    ("Oxygen", "Moisture"),
    ("Inferential/Virtual", "Auto Titrators"),
    ("Chromatography", "Spectroscopy"),
    ("Safety", "Environmental"),
    ("Air Quality", "Water Quality"),
    ("BTU", "LEL"),
]

REFERENCES = [
    "Carr-Brion, K. G. and J. R. P. Clarke. Sampling Systems For Process Analysers. "
    "Second Edition. Butterworth–Heinemann, 1996.",
    "Houser, E. A. Principles of Sample Handling and Sampling Systems Design For Process "
    "Analysis. ISA, 1972.",
    "Lipták, B. G., Editor-in-Chief. Instrument Engineers’ Handbook–Process Measurement and "
    "Analysis (Volume 1). Fourth Edition. CRC Press and ISA, 2003.",
    "Sherman, R. E., editor, and L. J. Rhodes. Analytical Instrumentation. Practical Guides "
    "for Measurement and Control Series. ISA, 1996.",
    "Sherman, R. E. Process Analyzer Sample-Conditioning System Technology. Wiley Series in "
    "Chemical Engineering. John Wiley and Sons Inc., 2002.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> máy phân tích quy trình · điểm lấy mẫu · "
                "điều hòa mẫu · mẫu đại diện · TURPA · nhà che máy phân tích · GC · FID · "
                "TCD · bảo trì dự báo · hiệu chuẩn · SPC · six sigma")
    return ("<b>Key terms in this unit.</b> process analyzer · sample point · sample conditioning · "
            "representative sample · TURPA · analyzer shelter · GC · FID · TCD · predictive "
            "maintenance · calibration · SPC · six sigma")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> PDF trang 29 mang số in 19, nên từ Chủ đề 2 "
                "trở đi trang in = trang PDF − 10; trang in 18 không xuất hiện trong tệp. Trang "
                "30 in Bảng 2-1 với cặp nhãn “Compositional / Single Component” và giá trị "
                "“LEL” (text layer đọc thành “LE L”). Năm hình 2-1 đến 2-5 là ảnh thiết bị; "
                "chúng được dựng lại dạng vector đơn giản hóa với nhãn và lời ghi nguồn gốc. "
                "Giữ nguyên cách viết “Analysers” trong tài liệu tham khảo, lỗi “with in” trên "
                "trang 26, cụm “Tatera &amp; Associates Inc.” và nhãn “CP” không được giải thích "
                "trong hình 2-5. Các con số in — 50 đến 80%, 5 đến 10%, 25.000 đô la cho tia laser "
                "hai lần mỗi năm, 150.000 đô la cho hệ thống và tỉ lệ 33% — được giữ nguyên.")
    return ("<b>Source quirks.</b> PDF p. 29 carries printed p. 19, so from Topic 2 onward "
            "printed page = PDF page − 10; printed p. 18 does not appear in the file. PDF p. 30 "
            "prints Table 2-1 with the paired labels “Compositional / Single Component” and the "
            "value “LEL” (the text layer reads “LE L”). Figures 2-1 to 2-5 are equipment "
            "photographs; all are redrawn as simplified vectors retaining the printed labels and "
            "credits. The British spelling “Analysers” in the reference list, the “with in” typo "
            "on printed p. 26, “Tatera &amp; Associates Inc.” and the unexplained “CP” label in "
            "Figure 2-5 are retained. All printed numbers are kept: 50 to 80%, 5 to 10%, a "
            "$25,000 laser twice a year, a $150,000 system and a 33% procurement-to-maintenance "
            "ratio.")


def body_vi():
    b = [h2("2 — " + TITLE_VI, "2 — " + TITLE_EN)]
    b.append(h3("Chủ đề 2 — Thiết bị đo phân tích",
                "Topic 2 — Analytical Instrumentation"))
    b.append(p("<i>Tác giả: James F. Tatera.</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(["Lựa chọn điểm lấy mẫu", "Lựa chọn thiết bị", "Hệ thống điều hòa mẫu",
                 "Lắp đặt hệ thống phân tích quy trình", "Bảo trì", "Sử dụng kết quả"]))

    b.append(h4("2.1 Giới thiệu", "2.1 Introduction"))
    b.append(p("Thiết bị phân tích quy trình là một nhóm đặc biệt của thiết bị điều khiển quy "
               "trình. Đây là lớp cảm biến cho phép kỹ sư điều khiển hoặc giám sát đặc tính quy "
               "trình và sản phẩm theo những cách phức tạp và đa dạng hơn nhiều so với cảm biến "
               "vật lý truyền thống như áp suất, nhiệt độ và lưu lượng."))
    b.append(p("Các yêu cầu an toàn và môi trường hiện nay, quy trình sản xuất nhạy về thời gian, "
               "nỗ lực giảm tồn kho, giảm chi phí và các scheme tự động hóa quy trình đã biến "
               "phân tích quy trình thành yêu cầu của nhiều chiến lược điều khiển. Hầu hết máy "
               "phân tích cung cấp thông tin thời gian thực cho hệ điều khiển — thông tin mà "
               "nhiều năm trước là phản hồi từ phòng thí nghiệm đảm bảo chất chất lượng của nhà "
               "máy. Hầu hết quy trình cần phản hồi nhanh hơn để điều khiển, thay vì chỉ được "
               "báo là quy trình có đang nằm trong kiểm soát hay không tại thời điểm lấy mẫu, "
               "hoặc mẫu có đạt tiêu chuẩn hay không."))
    b.append(p("Đã có nhiều người cố phân loại các thiết bị thường gọi là máy phân tích quy "
               "trình. Không scheme nào được chấp nhận rộng rãi, nên nhiều cách phân loại cùng "
               "tồn tại. Đa số dựa trên công nghệ phân tích, ứng dụng hoặc loại mẫu. Không có "
               "định nghĩa cứng nhắc cho từng loại máy phân tích, vì vậy hầu hết thiết bị phân "
               "tích thuộc nhiều nhóm khác nhau. Bảng 2-1 liệt kê vài nhãn thường gặp."))
    b.append(table(["Compositional", "Single Component"], TABLE_ROWS,
                   "Bảng 2-1 · Ví dụ về nhãn và phân loại máy phân tích"))
    b.append(p("Ví dụ một máy phân tích có thể thuộc nhiều loại là máy phân tích pH. Thiết bị "
               "đo pH — tính chất điện hóa của dung dịch, thường là dung dịch gốc nước — có thể "
               "được gọi là máy phân tích pH hoặc máy phân tích điện hóa theo công nghệ. Nếu dùng "
               "theo dõi nước thải nhà máy, nó là máy phân tích Môi trường hoặc Chất lượng nước "
               "theo ứng dụng và loại mẫu. Nếu dùng theo dõi nồng độ axit hoặc bazơ của dòng "
               "quy trình, nó là máy phân tích nồng độ thành phần đơn theo kết quả cần báo cáo. "
               "Đây chỉ là ví dụ giúp bạn hiểu rằng nhiều máy phân tích mang nhiều nhãn cùng lúc; "
               "không nên vì thế mà bối rối."))
    b.append(p("Có quá nhiều công nghệ phân tích để liệt kê hết trong chương này, nên chỉ dùng "
               "một vài ví dụ. Nhiều sách đã viết về phân tích quy trình và một số được liệt kê "
               "trong phần tài liệu tham khảo cuối chương. Phần còn lại của chương giới thiệu các "
               "khái niệm và chi tiết kỹ thuật quan trọng khi ứng dụng máy phân tích quy trình."))

    b.append(h4("2.2 Lựa chọn điểm lấy mẫu", "2.2 Sample Point Selection"))
    b.append(p("Việc chọn mẫu cần phân tích thường là quá trình lặp lại, dựa trên nhiều yếu tố "
               "và đầu vào như yêu cầu pháp lý, chất lượng sản phẩm, điều kiện quy trình, "
               "chiến lược điều khiển và biện minh kinh tế. Thường thì lựa cuối cùng là thỏa hiệp "
               "không tối ưu cho riêng yếu tố nào nhưng là phương án tốt nhất xét tổng thể. Quá "
               "thường xuyên, người ta chọn theo nguyên tắc quá đơn giản như mẫu sản phẩm cuối "
               "hoặc mẫu trung gian vẫn thường đưa lên phòng thí nghiệm. Đúng là thường có dữ liệu "
               "tương đối tốt về thành phần mẫu đó, nhưng liệu nó có giúp điều khiển quy trình "
               "tốt nhất để liên tục tạo ra sản phẩm tốt không, hay chỉ cho biết bạn đã làm ra "
               "sản phẩm tốt hay chưa? Cả hai đều hữu ích, nhưng thông tin sau thường làm tốt hơn "
               "trong phòng thí nghiệm."))
    b.append(p("Khi tính toàn bộ chi phí mua sắm, kỹ thuật, lắp đặt và bảo trì, hiếm khi bạn tiết "
               "kiệm đủ để biện minh việc lắp máy phân tích quy trình chỉ nhằm tắt hoặc thay thế "
               "máy phân tích trong phòng thí nghiệm. Tiết kiệm lớn thường đến từ điều khiển quy "
               "trình tốt hơn nhờ tín hiệu máy phân tích. Nếu thấy quy trình đang đi lệch và kéo "
               "nó về trước khi vượt giới hạn, bạn tránh được sản phẩm hỏng, làm lại và lãng phí. "
               "Nếu phải đợi phát hiện sản phẩm cuối đã vượt đặc tả, khả năng tạo thêm sản phẩm "
               "hỏng cao hơn."))
    b.append(p("Hãy nghĩ về quá trình chưng cất. Thường mẫu phòng thí nghiệm lấy từ đỉnh hoặc đáy "
               "tháp và kết quả chứa nồng độ rất thấp của thành phần nhẹ hoặc nặng khó đo, vì "
               "chúng đã được chưng cất tách ra. Thường tốt hơn là lấy mẫu bên trong tháp, tại "
               "hoặc gần điểm chuyển nồng độ lớn. Mẫu đó báo cho bạn biết thành phần nhẹ hoặc "
               "nặng đang đi sai hướng trước khi sự thay đổi tới đầu ra của tháp; khi đó bạn có "
               "thể chỉnh nhiệt độ, áp suất hoặc lưu lượng để đưa tháp về trạng thái mong muốn. "
               "Mẫu bên trong tháp thường có nồng độ chất cần phân tích dễ đo và bền vững hơn."))
    b.append(p("Để thực hiện cách chọn này, một nhóm đa ngành là cách tiếp cận tốt. Trong ví dụ "
               "chưng cất, bạn cần kỹ sư quy trình, kỹ sư điều khiển, chuyên gia máy phân tích, "
               "chuyên gia chất lượng và có thể người khác cùng xác định điểm lấy mẫu tốt nhất. "
               "Nếu có nhà máy thí điểm phù hợp, đó thường là nơi bắt đầu tốt nhất: bạn không "
               "phải mạo hiểm ảnh hưởng sản xuất khi thử các điểm lấy mẫu và chiến lược điều "
               "khiển khác nhau. Nhà máy thí điểm cũng thường được phép cố tình tạo sản phẩm hỏng "
               "và mô phỏng điều kiện vận hành không mong muốn."))
    b.append(p("Một công cụ khác để tìm điểm lấy mẫu và chiến lược điều khiển là các Máy phân "
               "tích quy trình tạm thời có thể di dời (TURPAs). Với lựa chọn thiết bị phù hợp, "
               "bạn có thể mô hình hóa quy trình và đánh giá các chiến lược điều khiển khác nhau "
               "rất tốt. Khi đã xác định điểm lấy mẫu và phép đo mong muốn, bạn sẵn sàng bước vào "
               "giai đoạn lựa chọn thiết bị."))

    b.append(h4("2.3 Lựa chọn thiết bị", "2.3 Instrument Selection"))
    b.append(p("Lựa chọn máy phân tích quy trình cũng nên do nhóm đa ngành thực hiện. Thành viên "
               "thường gồm chuyên gia phân tích quy trình, nhân viên phòng thí nghiệm chất lượng "
               "hoặc nghiên cứu, nhân viên bảo trì máy phân tích, kỹ sư quy trình, kỹ sư thiết bị "
               "và những người có liên quan. Danh sách cần gồm mọi người có trách nhiệm với dự "
               "án. Trong các nhóm việc này, nhân viên bảo trì thường là người bị gọi muộn nhất "
               "— nhưng lại quan trọng nhất cho thành công lâu dài. Mọi người đều dựa vào họ để "
               "tin tưởng thiết bị và giữ nó chạy bền bỉ."))
    b.append(p("Đến đây bạn đã xác định mẫu cần đo: dải nồng độ giám sát trong điều kiện vận hành "
               "bình thường và sự cố, độ chính xác và độ lặp cần thiết, tốc độ phân tích cần để "
               "hỗ trợ chiến lược điều khiển đã chọn, v.v. Bạn cũng nên xác định các thành phần "
               "hoặc vật liệu khác có thể xuất hiện trong điều kiện thường và bất thường. Những "
               "chất này được dùng trong quá trình chọn phương pháp để đảm bảo chúng không gây "
               "nhiễu cho công nghệ đã chọn."))
    b.append(p("Giờ là lúc xác định các công nghệ có thể và chọn phương án tốt nhất cho tình "
               "huống cụ thể. Nếu hiện có phương pháp phân tích trong phòng thí nghiệm cho mẫu "
               "này hoặc mẫu tương tự, không nên bỏ qua, nhưng thường nó không phải công nghệ tốt "
               "nhất cho phân tích quy trình. Phương pháp đó thường quá chậm, phức tạp, dễ hỏng, "
               "đắt hoặc có vấn đề khác nên không vượt qua vòng cuối. Cuối cùng, nếu có hơn một "
               "ứng viên tốt, hãy xem xét kinh nghiệm bảo trì của nhà máy với các công nghệ đó. "
               "Nhân viên bảo trì đã được đào tạo và có kinh nghiệm với chúng chưa? Nhà máy có "
               "sẵn phụ tùng và hệ thống truyền dữ liệu tương thích không? Nếu không, nguồn cung "
               "phụ tùng và hỗ trợ bảo trì sẽ ra sao?"))
    b.append(p("Tất cả những điều đó và nhiều lo ngại bảo trì khác cần được đại diện bảo trì nêu "
               "ra trong nhóm lựa chọn và được xem xét nghiêm túc. Phép đo tuyệt vời nhất nhưng "
               "không thể bảo trì để hoạt động ổn định cùng quy trình sẽ không đáp ứng nhu cầu "
               "dài hạn. Nhóm cần rà soát các phương án và chọn công nghệ phân tích phục vụ tốt "
               "nhất về lâu dài. Công nghệ được chọn không nhất thiết cho phép đo chính xác và "
               "lặp lại nhất; nó phải cung cấp phép đo bạn cần một cách kịp thời, tin cậy và tiết "
               "kiệm chi phí về lâu dài."))

    b.append(h4("2.4 Hệ thống điều hòa mẫu", "2.4 Sample Conditioning Systems"))
    b.append(p("Điều hòa mẫu nghe có vẻ đơn giản: lấy mẫu do quy trình cung cấp và điều "
               "chỉnh sao cho máy phân tích đã chọn chấp nhận được. Dù nghe đơn giản, hầu hết "
               "chuyên gia máy phân tích quy trình cho rằng 50 đến 80% lỗi của máy phân tích "
               "quy trình đến từ vấn đề điều hòa mẫu. Hệ thống phải giao mẫu tốt cho máy phân "
               "tích trong nhiều điều kiện bình thường, sự cố, khởi động, dừng máy và các điều "
               "kiện khác. Thường hệ thống lấy mẫu không chỉ lo giao diện để đưa mẫu từ quy "
               "trình tới máy phân tích, mà còn phải xử lý mẫu đó một cách tin cậy và kinh tế. "
               "Việc xử lý thường gồm hồi mẫu về quy trình, đôi khi điều hòa lại để mẫu phù hợp "
               "cho hành trình trở về."))
    b.append(p("Thế nào là mẫu tốt cho máy phân tích? Thường đó là mẫu “đại diện” cho dòng quy "
               "trình và tương thích với yêu cầu đưa mẫu của máy. “Đại diện” ở đây dễ gây nhầm: "
               "thường không cần giống quy trình về mặt vật lý. Hệ thống điều hòa điển hình "
               "thay đổi nhiệt độ, áp suất và một số thông số khác để mẫu tương thích với máy đã "
               "chọn. Nhiều khi điều hòa vượt xa nhiệt độ và áp suất, gồm cả những thứ thực sự "
               "đổi thành phần mẫu như bộ lọc, bộ tách sương, bọt khí, bộ rửa, bộ tách màng và "
               "nhiều thiết bị khác. Dù thành phần đổi, nếu mẫu cuối tương thích với máy và kết "
               "quả phân tích tương quan hoặc đại diện được cho quy trình thì đó là điều hòa mẫu "
               "tốt."))
    b.append(p("Một số hệ thống lấy mẫu còn chuyển mạch dòng hoặc tự hiệu chuẩn. Vì mẫu quy "
               "trình và mẫu hiệu chuẩn thường bắt đầu ở điều kiện khác nhau và để giảm nguy cơ "
               "nhiễm chéo, hầu hết dùng nhiều hệ thống lấy mẫu với khả năng chọn dòng — thường "
               "là van double block and bleed — ngay trước máy phân tích."))
    b.append(p("Hình 2-1 cho thấy hệ thống điều hòa mẫu điển hình đặt trong hộp. Một hệ thống "
               "lấy mẫu hoàn chỉnh thường còn gồm cách chiết mẫu (có thể là tee, đầu dò, thiết bị "
               "bay hơi), đường vận chuyển, đường hồi, vòng nhanh, vòng chậm và hồi mẫu. Trong "
               "hình có bộ lọc, bộ điều khiển lưu lượng và van đủ loại. Hình 2-2 là lắp đặt máy "
               "phân tích tại chỗ, gần như không cần điều hòa mẫu và thực tế nằm ngay trong vòng "
               "quy trình."))
    b.append(fig(1, F.fig_f201()))
    b.append(fig(2, F.fig_f202()))
    b.append(p("Hầu hết máy phân tích được thiết kế cho mẫu sạch, khô, không ăn mòn trong một "
               "dải nhiệt độ và áp suất nhất định. Hệ thống lấy mẫu phải chuyển mẫu quy trình "
               "thành yêu cầu của máy phân tích một cách kịp thời, “đại diện”, chính xác và sử "
               "dụng được. Một hệ thống lấy mẫu được thiết kế, vận hành và bảo trì tốt là điều "
               "kiện cần để dự án máy phân tích thành công. Lấy mẫu vừa là nghệ thuật vừa là khoa "
               "học then chốt cho phân tích quy trình; chủ đề này quá lớn nên chương này chỉ chạm "
               "qua. Xem các tài liệu tham khảo để biết thêm."))

    b.append(h4("2.5 Lắp đặt hệ thống phân tích quy trình",
                "2.5 Process Analytical System Installation"))
    b.append(p("Yêu cầu lắp đặt của máy phân tích quy trình khác nhau rất nhiều. Hình 2-2 cho "
               "thấy máy đo độ nhớt quy trình được bọc chắc chắn lắp trực tiếp trong môi trường "
               "quy trình, gần như không điều hòa mẫu hay môi trường. Hình 2-3 cho thấy các máy "
               "sắc ký khí (GC) quy trình lắp trong nhà che được điều hòa môi trường. Những máy "
               "GC này cần mẫu được điều hòa/kiểm soát nhiều hơn và môi trường lắp đặt cũng được "
               "kiểm soát chặt hơn."))
    b.append(p("Hình 2-4 là bên ngoài một trong những nhà che được kiểm soát môi trường đó. Lưu "
               "ý thiết bị sưởi và thông gió gần cửa bên trái, cùng các tủ điều hòa mẫu gắn trên "
               "tường nhà che, bên dưới mái che."))
    b.append(p("Sau phép đo và công nghệ lấy mẫu, yếu tố quan trọng tiếp theo khi lắp máy phân "
               "tích quy trình — cũng như bất động sản — là vị trí. Nếu môi trường khuyến nghị "
               "không phù hợp, dự án gần như chắc chắn thất bại. Điều hòa môi trường cũng có thể "
               "rất đắt và phải tính vào chi phí dự án. Nhiều trường hợp chi phí nhà che hoặc các "
               "biện pháp điều hòa khác dễ vượt chi phí của chính thiết bị."))
    b.append(p("Một số máy chịu được rung do quy trình, biến động nhẹ của điều kiện mẫu và dao "
               "động môi trường. Số khác cần môi trường rất ổn định, gần như môi trường phòng "
               "thí nghiệm. Có máy phù hợp lắp trong nhiều môi trường quy trình nguy hiểm, có máy "
               "không. Tất cả phải được cân nhắc ngay từ giai đoạn chọn công nghệ. Để có lựa chọn "
               "tốt nhất, bạn cần tính cả vấn đề lấy mẫu như mẫu phải vận chuyển bao xa để đặt máy "
               "ở vị trí phù hợp."))
    b.append(p("Các vấn đề lắp đặt điển hình gồm xếp hạng nguy hiểm của khu vực lấy mẫu so với "
               "chứng nhận khu vực nguy hiểm của máy phân tích. Có nhiều bơm và máy nén lớn gây "
               "rung đòi hỏi kỹ thuật lắp đặt đặc biệt hoặc đặt máy xa không? Mỗi máy có yêu cầu "
               "lắp đặt chi tiết riêng và nên xem lại trước khi mua. Một số tài liệu tham khảo "
               "cuối chương có hướng dẫn chung cho từng loại máy."))
    b.append(fig(3, F.fig_f203()))
    b.append(fig(4, F.fig_f204()))

    b.append(h4("2.6 Bảo trì", "2.6 Maintenance"))
    b.append(p("Bảo trì là xương sống của mọi dự án máy phân tích. Nếu không bảo trì và giữ nó "
               "hoạt động khi quy trình cần kết quả, bạn đã không nên lắp đặt nó. Không công ty "
               "nào đặt mục tiêu mua máy phân tích; họ mua để tiết kiệm tiền hoặc giữ nhà máy "
               "chạy."))
    b.append(p("Một đội ngũ thợ lành nghề, tận tâm với nguồn lực bảo trì phù hợp là điều kiện "
               "cần để máy phân tích hoạt động đúng. Không hiếm hệ thống phân tích phức tạp cần "
               "chi phí bảo trì hằng năm bằng 5 đến 10% giá mua. Một ứng dụng quang phổ Raman "
               "thực tế cần tia laser 25.000 đô la thay hai lần mỗi năm; hệ thống chỉ có giá "
               "150.000 đô la. Tỉ lệ chi phí mua so với bảo trì hằng năm vì thế là 33%. Con số "
               "này cao nhưng không nhất thiết không chấp nhận được, tùy lợi ích mà hệ thống "
               "mang lại."))
    b.append(p("Nhiều nhà máy dùng các cách bảo trì khác nhau và đã thành công với máy phân "
               "tích. Hầu hết kết hợp bảo trì dự báo, phòng ngừa và sửa chữa khi hỏng. Các việc "
               "như vệ sinh bộ lọc, thay bình khí tiện ích, đại tu van cơ khí và bộ phận chuyển "
               "động khác rất hợp với bảo trì dự báo hoặc phòng ngừa. Nhiều máy phân tích đủ "
               "phức tạp để cần bộ điều khiển vi xử lý và nhiều bộ trong số này có dung lượng dư "
               "mà nhà sản xuất dùng để chạy chẩn đoán, báo cho nhân viên bảo trì biết lỗi đã "
               "xảy ra hoặc sắp xảy ra."))
    b.append(p("Nhà che máy phân tích giúp khuyến khích kiểm tra và sửa chữa thường xuyên, đúng "
               "cách. Thiết bị sẽ được bảo trì tốt hơn nếu dễ tiếp cận và đặt trong môi trường "
               "làm việc dễ chịu, như nhà che có sưởi và điều hòa. Hình 2-5 là lò GC khá phức "
               "tạp với nhiều đầu dò, nhiều cột tách và nhiều van cần giám sát, điều khiển và "
               "đồng bộ cho quá trình tách và đo của GC."))
    b.append(p("Rõ ràng hệ thống phức tạp như vậy dễ bảo trì hơn trong môi trường nhiều ánh sáng "
               "và điều kiện thuận lợi. Các máy phức tạp như nhiều hệ GC và hệ quang phổ thường "
               "hoạt động tốt hơn khi đặt trong khu vực ổn định về môi trường. Hình 2-3 là một "
               "khu vực như vậy với ba GC quy trình. Phần trên của tủ gồm vi xử lý và điện tử "
               "phức tạp để điều khiển chức năng và vận hành máy, liên lạc với thế giới bên ngoài "
               "và đôi khi điều khiển các tính năng của hệ lấy mẫu. Phần giữa là khu điều khiển "
               "khí tiện ích, điều chỉnh lưu lượng của một số khí thiết yếu cho ứng dụng. Phần "
               "dưới là “ruột” của máy — lò tách được giữ nhiệt độ ổn định với cột tách, van và "
               "đầu dò theo từng ứng dụng (thể hiện bên trong tại hình 2-5)."))
    b.append(p("Dùng công nghệ phân tích mà bộ phận bảo trì đã quen — dù có thể không phải lựa "
               "chọn tốt nhất — mang lại nhiều lợi ích. Phụ tùng có sẵn, kỹ thuật viên đã được "
               "đào tạo và nếu các ứng dụng đã chứng minh thành công, họ bước vào giai đoạn chạy "
               "thử với thái độ rất tích cực. Hệ điều khiển của bạn có thể đã nối vào các đường "
               "dữ liệu GC thích hợp."))
    b.append(p("Hiệu chuẩn thường được coi là chức năng bảo trì. Cách xử lý khác nhau giữa các "
               "ứng dụng và nhà máy. Hầu hết ứng dụng pháp lý và môi trường yêu cầu hiệu chuẩn "
               "thường xuyên, tự động hoặc thủ công. Nhiều nhà máy áp dụng SPC và six sigma nhận "
               "ra rằng hiệu chuẩn quá mức thực sự có thể gây mất ổn định nhỏ cho quy trình. Họ "
               "bắt đầu lấy trung bình nhiều lần hiệu chuẩn và dùng giá trị trung bình đó. Sau "
               "đó họ thực hiện hiệu chuẩn chuẩn hoặc kiểm tra hiệu chuẩn; nếu kết quả kiểm tra "
               "nằm trong hướng dẫn thống kê của loạt hiệu chuẩn ban đầu, họ không chỉnh thiết "
               "bị. Nếu nằm ngoài khoảng thống kê cho phép, họ không chỉ hiệu chuẩn lại mà còn "
               "xem xét thiết bị và ứng dụng để tìm nguyên nhân thay đổi."))
    b.append(p("Với giá vi xử lý ngày càng giảm, thiết bị càng đơn giản cũng chứa vi xử lý. Nhờ "
               "dung lượng tính toán dư, ngày càng nhiều nhà sản xuất phát triển gói chẩn đoán "
               "và bảo trì để hỗ trợ hệ thống phân tích. Các gói này thường gọi là hệ thống giám "
               "sát hiệu năng hoặc chẩn đoán. Chúng theo dõi trạng thái thiết bị, khả năng phục "
               "vụ quy trình, lưu lịch sử lỗi và bảo trì, chứa tài liệu/hướng dẫn bảo trì phần "
               "mềm và phát báo động thích hợp cho bộ phận quy trình cùng bảo trì."))
    b.append(fig(5, F.fig_f205()))
    b.append(p("Cuối cùng, phân công và ưu tiên công việc bảo trì đặc biệt khó khăn với máy "
               "phân tích quy trình. Hầu hết khác nhau về mức phức tạp và các vấn đề khác. Hai hệ "
               "GC quy trình trông giống nhau có thể cần hỗ trợ bảo trì rất khác nhau do khác "
               "biệt quy trình, mẫu hoặc ứng dụng. Vì vậy tốt nhất là lập phân công khối lượng bảo "
               "trì dựa trên lịch sử thực tế khi có, lấy trung bình để loại biến thiên giữa các "
               "nhân viên và gia trọng theo thời gian để phản ánh gần đây hơn — và vì thế phản "
               "ánh đúng lắp đặt hiện tại, có thể đã được cải tiến hoặc cần thay thế."))
    b.append(p("Ưu tiên bảo trì rất phức tạp và cần nỗ lực của nhóm đa ngành. Việc máy phân tích "
               "đang làm cho bạn tại một thời điểm có thể ảnh hưởng đến mức ưu tiên. Một số máy "
               "chủ yếu dùng lúc khởi động và dừng máy nên ưu tiên tăng khi các thao tác đó gần "
               "đến. Số khác bắt buộc phải có để vận hành nhà máy — an toàn và môi trường có thể "
               "nằm nhóm này — nên ưu tiên cực cao. Số còn lại có thể xếp theo khoản tiết kiệm "
               "tài chính mà chúng mang lại."))
    b.append(p("Nhóm đa ngành phải quyết định máy nào biện minh cho bảo trì ngay lập tức, gồm gọi "
               "người đến làm thêm giờ hoặc hỗ trợ nhà cung cấp. Máy khác chỉ biện minh cho công "
               "việc bảo trì trong giờ làm việc bình thường. Sau khi đi qua một lần xác lập ưu "
               "tiên như vậy, bạn sẽ hiểu rõ hơn giá trị của các lắp đặt phân tích đối với hoạt "
               "động của mình. Nếu chưa có chương trình hoặc hoạt động giám sát bảo trì đầy đủ, "
               "rất khó đánh giá khối lượng công việc hoặc mức ưu tiên. Bước đầu tiên để thiết "
               "lập các hoạt động này là thu thập dữ liệu cần thiết cho những quyết định đó."))

    b.append(h4("2.7 Sử dụng kết quả", "2.7 Utilization of Results"))
    b.append(p("Kết quả phân tích quy trình được dùng cho nhiều mục đích. Danh sách sau gồm một "
               "số cách dùng nổi bật:"))
    b.append(ul(["Điều khiển vòng kín", "Điều khiển vòng hở", "Giám sát quy trình",
                 "Giám sát chất lượng sản phẩm", "Giám sát môi trường", "Giám sát an toàn",
                 "Báo cáo cho cơ quan quản lý"]))
    b.append(p("Với nền tảng truyền dữ liệu lớn hiện có ở hầu hết nhà máy hiện đại, kết quả hoặc "
               "đầu ra phân tích quy trình được hầu hết hệ thống lớn sử dụng, gồm hệ điều khiển "
               "quy trình, hệ quản lý thông tin phòng thí nghiệm, hệ thống thông tin nhà máy, hệ "
               "thống bảo trì, hệ thống an toàn, hệ thống doanh nghiệp và hệ thống báo cáo pháp "
               "lý như báo cáo môi trường gửi EPA. Cách các nhóm khác nhau dùng các kết quả này "
               "đã được nhắc tới ở các phần trước và được thảo luận đầy đủ hơn trong một số tài "
               "liệu tham khảo."))

    b.append(h4("2.8 Tài liệu tham khảo", "2.8 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("James F. (Jim) Tatera là Tư vấn phân tích quy trình cao cấp tại Tatera &amp; "
               "Associates Inc. Trong nhiều năm, ông cung cấp dịch vụ tư vấn và hợp đồng phân "
               "tích quy trình cho các tổ chức người dùng, nhà sản xuất và học thuật. Sự nghiệp "
               "hơn 32 năm của ông gồm hơn 27 năm làm việc với máy phân tích quy trình tại Dow "
               "Corning, với các nhiệm vụ trong nước và quốc tế về nghiên cứu phân tích, kỹ thuật "
               "quy trình, kỹ thuật dự án, quản lý sản xuất và quản lý bảo trì."))
    b.append(p("Ông là ISA Fellow, một trong những Chuyên gia được chứng nhận ban đầu về công "
               "nghệ phân tích (CSAT), tham gia hoạt động tiêu chuẩn phân tích quy trình của Mỹ "
               "và IEC, và nhận nhiều giải thưởng cho công việc trong lĩnh vực này. Ông là Cố vấn "
               "kỹ thuật Hoa Kỳ cho IEC SC65D (Thiết bị phân tích trong đo lường và điều khiển "
               "quy trình công nghiệp) và từng chủ trì cùng là thành viên ủy ban ISA SP76 "
               "(Máy phân tích thành phần)."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("2 — " + TITLE_EN, "2 — " + TITLE_EN)]
    b.append(h3("Topic 2 — Analytical Instrumentation", "Topic 2 — Analytical Instrumentation"))
    b.append(p("<i>By James F. Tatera.</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(["Sample Point Selection", "Instrument Selection", "Sample Conditioning Systems",
                 "Process Analytical System Installation", "Maintenance", "Utilization of Results"]))

    b.append(h4("2.1 Introduction", "2.1 Introduction"))
    b.append(p("Process analytical instruments are a unique category of process control "
               "instruments. They are a special class of sensors that let the control engineer "
               "control or monitor process and product characteristics in far more complex and "
               "varying ways than traditional physical sensors such as pressure, temperature and "
               "flow allow."))
    b.append(p("Today's safety and environmental requirements, time-sensitive production "
               "processes, inventory reduction, cost reduction and process automation schemes "
               "have made process analysis a requirement of many control strategies. Most process "
               "analyzers provide real-time information to the control scheme — information that "
               "years earlier would have been feedback from a plant's quality assurance "
               "laboratory. Most processes need faster feedback to control the process, rather "
               "than being told only that the process was or was not in control when the sample "
               "was taken, or that the sample was or was not in specification."))
    b.append(p("Different people have made several attempts to categorise the wide variety of "
               "monitors usually called process analyzers. No scheme has been widely accepted, so "
               "several categorisation schemes are in simultaneous use. Most are based on the "
               "analytical technology used, the application or the sample type. There are no hard "
               "and fast definitions for analyzer types; most analytical instruments therefore sit "
               "in several different groups. Table 2-1 lists a few commonly used labels."))
    b.append(table(["Compositional", "Single Component"], TABLE_ROWS,
                   "Table 2-1 · Examples of analyzer types/classification"))
    b.append(p("A pH analyzer is one example of an instrument that can be classed under many "
               "types. It measures pH, an electrochemical property of a usually water-based "
               "solution. It can report solution pH and be called a pH analyzer or "
               "electrochemical analyzer by technology. Used to monitor plant water outfall, it "
               "may be called an Environmental or Water Quality Analyzer by application and "
               "sample type. Used to monitor acid or base concentration in a process stream, it "
               "may be called a single component concentration analyzer by application and "
               "reported result. This is only an example to show that many process analyzers carry "
               "multiple labels; do not let it confuse you."))
    b.append(p("There are too many process analyzer technologies to mention all in this chapter, "
               "so only a few examples are used. Many books have been written on process "
               "analysis, and several are listed in the reference summary at the end. The "
               "remainder of this chapter introduces concepts and technical details important in "
               "applying process analyzers."))

    b.append(h4("2.2 Sample Point Selection", "2.2 Sample Point Selection"))
    b.append(p("Choosing which sample to analyse is usually iterative, based on regulatory "
               "requirements, product quality, process conditions, control strategies, economic "
               "justification and more. The final selection is usually a compromise that is not "
               "optimal for any one factor but is the best overall option under consideration. "
               "Too often, mistakes are made on existing processes when selection follows a "
               "simple guideline such as the final product or the intermediate sample routinely "
               "taken to the lab. There is usually relatively good composition data for that "
               "sample, but will it help you control the process to make good product "
               "continuously, or only tell you that you already made good or bad product? Both "
               "are useful, but the latter is usually done more effectively in a laboratory."))
    b.append(p("When all costs of procurement, engineering, installation and maintenance are "
               "counted, there is rarely enough saving to justify installing process analyzers "
               "solely to shut down or replace lab analyzers. Large savings usually come from "
               "better process control based on the analyzer input. If you can see a process "
               "moving out of control and bring it back before it goes over, you avoid bad "
               "product, rework and waste. Waiting to detect final product already moving out of "
               "specification makes additional bad product more likely."))
    b.append(p("Think of a distillation process. Lab samples are typically taken from the top or "
               "bottom of columns and contain difficult-to-measure, very low concentrations of "
               "lights or heavies that have been distilled out. Often you can do better by "
               "sampling inside the column at or near a major concentration break point. That "
               "sample tells you that lights or heavies are moving in an undesired direction "
               "before the change reaches the column take-offs, so you can adjust temperature, "
               "pressure or flow to return the column to the desired operation. An internal "
               "column sample usually has analyte concentrations that are less difficult and more "
               "robust to analyse."))
    b.append(p("A multidisciplinary team is a good way to carry out this selection. In the "
               "distillation example you would probably want a process engineer, controls "
               "engineer, analyzer specialist, quality specialist and possibly others to identify "
               "the best sampling point. If an appropriate pilot plant is available, it is often "
               "the best place to start: you need not risk interfering with production while "
               "trying sample points and control strategies. Pilot plants are also often allowed "
               "to make bad product intentionally and to demonstrate undesirable operating "
               "conditions."))
    b.append(p("Another useful tool for identifying sample points and control strategies is "
               "Temporary Relocatable Process Analyzers (TURPAs). With an appropriate selection "
               "of these instruments you can model the process and evaluate different control "
               "strategies very effectively. Once the sample point and desired measurement are "
               "identified, you are ready for instrument selection."))

    b.append(h4("2.3 Instrument Selection", "2.3 Instrument Selection"))
    b.append(p("Process analyzer selection is also best done by a multidisciplinary team. "
               "Members often include the process analytical specialist, quality assurance or "
               "research lab analysts, process analyzer maintenance personnel, process engineers, "
               "instrument engineers and others with a stake in the project. Among these roles, "
               "maintenance personnel are the ones most often not contacted until after "
               "selection — and probably the most important to long-term success. Everyone relies "
               "on them having confidence in the analyzer and keeping it working."))
    b.append(p("At this point you have identified the sample to be measured: the concentration "
               "range under normal and upset conditions, required precision and accuracy, the "
               "analysis speed needed for the control strategy, and so on. You should also have "
               "identified other components or materials present in normal and abnormal "
               "conditions. These are used in method selection to ensure they will not interfere "
               "with the chosen technology."))
    b.append(p("You are now identifying possible technologies and choosing the best for the total "
               "situation. If a lab method exists for this or a similar sample, do not ignore it, "
               "but more often than not it is not the best technology for process analysis. It is "
               "often too slow, complex, fragile, expensive or otherwise unsuitable. Finally, if "
               "more than one good candidate remains, consider the site's experience maintaining "
               "these technologies. Does maintenance have training and experience with them? Are "
               "spare parts and compatible data communications already available? If not, what "
               "are the spare-parts and support issues?"))
    b.append(p("All of these and other maintenance concerns should be raised by the maintenance "
               "representative and taken seriously. The greatest measurement in the world that "
               "cannot be maintained to perform consistently with process operations will not "
               "meet long-term needs. The team reviews its options and selects the analytical "
               "technology that will best serve those needs over the long term. It need not give "
               "the most accurate and precise measurement; it must give the measurement you need "
               "timely, reliably and cost-effectively over the long term."))

    b.append(h4("2.4 Sample Conditioning Systems", "2.4 Sample Conditioning Systems"))
    b.append(p("Sample conditioning sounds simple: take the sample the process provides and "
               "condition or modify it so the selected analyzer accepts it. Despite that simple "
               "sounding mission, most process analyzer specialists attribute 50 to 80% of "
               "analyzer failures to sample conditioning. The system must deliver acceptable "
               "sample under normal, upset, start-up, shutdown and other conditions. Usually it "
               "must also dispose of the sample reliably and cost-effectively, often by returning "
               "it to the process and sometimes conditioning it for the return journey."))
    b.append(p("An acceptable sample is usually “representative” of the process stream and "
               "compatible with the analyzer's sample introduction requirements. “Representative” "
               "can be confusing: it usually does not have to represent the process physically. "
               "Conditioning systems typically change temperature, pressure and other parameters "
               "to make the sample compatible. In many cases conditioning goes further and "
               "changes composition through filters, demisters, bubblers, scrubbers, membrane "
               "separators and similar devices. As long as the resulting sample is compatible and "
               "the analysis is correlatable or representative of the process, the conditioning "
               "is doing its job."))
    b.append(p("Some sampling systems also switch streams or auto-calibrate. Because process and "
               "calibration samples often start at different conditions and cross contamination "
               "must be avoided, most include multiple sampling systems with stream selection — "
               "often double block and bleed valving — immediately before the analyzer."))
    b.append(p("Figure 2-1 shows a typical boxed sample conditioning system. A complete sampling "
               "system would normally also include sample extraction, possibly a tee, probe or "
               "vaporizer, plus transport lines, return lines, fast loop, slow loop and sample "
               "return. The figure shows an assortment of filters, flow controllers and valves. "
               "Figure 2-2 shows an in situ analyzer installation requiring very little sample "
               "conditioning and essentially installed in the process loop."))
    b.append(fig(1, F.fig_f201()))
    b.append(fig(2, F.fig_f202()))
    b.append(p("Most analyzers are designed to work on clean, dry, non-corrosive samples in a "
               "given temperature and pressure range. The sample system must convert the process "
               "sample to the analyzer's requirements in a timely, “representative”, accurate and "
               "usable form. A well-designed, operating and maintained sampling system is "
               "necessary for success. Sampling is a crucial art and science in process analysis; "
               "the topic is too large to do more than touch on here, so see the references for "
               "more information."))

    b.append(h4("2.5 Process Analytical System Installation",
                "2.5 Process Analytical System Installation"))
    b.append(p("Installation requirements vary dramatically. Figure 2-2 shows an environmentally "
               "hardened process viscometer installed directly in the process with very little "
               "sample or environmental conditioning. Figure 2-3 shows process gas "
               "chromatographs (GCs) in an environmentally conditioned shelter; these require a "
               "much more conditioned and controlled sample and installation environment."))
    b.append(p("Figure 2-4 shows the exterior of one of these controlled shelters. Note the "
               "heating and ventilation unit near the door on the left and the sample conditioning "
               "cabinets mounted on the shelter wall under the canopy."))
    b.append(p("After measurement and sampling technology, the next most important thing in "
               "installing a process analyzer — like real estate — is location. If the recommended "
               "environment is not appropriate, the project is likely doomed. Environmental "
               "conditioning can be very expensive and must be included in project cost; in many "
               "cases a shelter or other conditioning can easily exceed the instrument cost."))
    b.append(p("Some analyzers tolerate moderate process-induced vibration, sample condition "
               "variation and ambient fluctuations. Others need a highly stable, almost lab-type "
               "environment. Some are suitable for hazardous process environments and others are "
               "not. This must be considered during technology selection. To choose well you must "
               "also consider sampling issues such as how far the sample must travel to reach a "
               "suitable analyzer location."))
    b.append(p("Typical issues include the hazardous rating of the sample area versus the "
               "analyzer's hazardous-area certification, and whether large pumps and compressors "
               "cause vibration that requires special or distant installation. Each analyzer "
               "comes with detailed installation requirements that should be reviewed before "
               "purchase; some references at the end give general guidance by analyzer type."))
    b.append(fig(3, F.fig_f203()))
    b.append(fig(4, F.fig_f204()))

    b.append(h4("2.6 Maintenance", "2.6 Maintenance"))
    b.append(p("Maintenance is the backbone of any analyzer project. If you cannot maintain it "
               "and keep it performing when the process wants its results, you should not have "
               "installed it. No analyzer user company has an objective of buying analyzers; they "
               "buy them to save money or keep plants running."))
    b.append(p("A cadre of properly trained, dedicated craftsmen with appropriate maintenance "
               "resources is essential. A complex analyzer system may require 5 to 10% of its "
               "purchase price in annual maintenance. One Raman spectroscopy application "
               "required a $25,000 laser twice a year for a $150,000 system, a 33% "
               "procurement-to-annual-maintenance ratio. That is high but not necessarily "
               "unacceptable, depending on the benefit provided."))
    b.append(p("Plants using a number of approaches have successfully used analyzers; most "
               "combine predictive, preventive and breakdown maintenance. Filter cleaning, "
               "utility gas cylinder replacement, mechanical valves and other moving-part "
               "overhauls lend themselves to predictive or preventive maintenance. Many analyzers "
               "need microprocessor controllers and vendors have put excess capacity to work "
               "running diagnostics that warn of failures or approaching failures."))
    b.append(p("Analyzer shelters encourage frequent, good maintenance checks and proper repairs. "
               "Hardware receives better attention when accessible and housed in a desirable "
               "work environment such as a heated and air-conditioned shelter. Figure 2-5 is a "
               "moderately complex GC oven with multiple detectors, separation columns and valves "
               "to monitor, control and synchronize GC separation and measurement."))
    b.append(p("Such a complex system is easier to maintain in a well-lit, environmentally "
               "conducive workspace. Complex GC and spectroscopy systems have typically performed "
               "better in environmentally stable areas. Figure 2-3 shows one such area with three "
               "process GCs. The top section holds the microprocessor and complex electronics that "
               "control analyzer functions, communicate with the outside world and sometimes "
               "control sample system features. The middle section controls required flows of "
               "several application-essential utility gases. The lower section is the guts: the "
               "thermostatically controlled separation oven with an application-specific "
               "assortment of columns, valves and detectors, depicted internally in Figure 2-5."))
    b.append(p("Using an acceptable, possibly not the best, analytical technology that maintenance "
               "already knows has benefits: spare parts may be available, technicians may already "
               "be trained, and successful applications let the team enter start-up with a very "
               "positive attitude. The control system may already have connections to appropriate "
               "GC or other data highways."))
    b.append(p("Calibration is generally treated as a maintenance function and handled differently "
               "by application and facility. Most regulatory and environmental applications need "
               "frequent automatic or manual calibration. Many plants strong in SPC and six sigma "
               "have realised that over-calibrating monitoring and control instruments can induce "
               "minor process instability. They primarily average multiple calibrations and use "
               "the average value, then run benchmark calibrations or checks. If the check lies "
               "within the statistical guidelines of the original series, they make no adjustment. "
               "If outside the acceptable statistical range, they not only recalibrate but also "
               "examine the instrument and application to find the cause."))
    b.append(p("As microprocessor prices fall, even simpler analytical instruments contain them. "
               "With excess computing capacity, more vendors develop maintenance and diagnostic "
               "packages, often called performance monitoring or diagnostics systems. They "
               "monitor instrument status and availability to the process, keep failure and "
               "maintenance history, contain software maintenance documentation and manuals, and "
               "provide appropriate alarms to process and maintenance departments."))
    b.append(fig(5, F.fig_f205()))
    b.append(p("Finally, maintenance work assignments and priorities are especially tricky for "
               "process analytical instruments. Most are unique in complexity and other issues; "
               "two GC systems that look alike may need quite different support because of "
               "process, sample or application differences. Workload assignments are best built "
               "from actual maintenance histories where available, averaged to remove individual "
               "worker variation and time-weighted to give more weight to recent history and thus "
               "to the current, possibly improved or replacement, installation."))
    b.append(p("Priorities are complex and need a multidisciplinary team. What an analyzer is doing "
               "at a given time affects its priority: some are mainly used during start-up and "
               "shutdown and rise in priority as those operations approach; others are absolutely "
               "required to run the plant — environmental and safety instruments may be here — "
               "and have extremely high priority; others rank by the financial savings they "
               "provide."))
    b.append(p("The team decides which analyzers justify immediate maintenance, including call-ins "
               "or vendor support, and which justify only normal workday activity. After one such "
               "priority exercise you understand the value of your analytical installations much "
               "better. If adequate maintenance monitoring programs are missing, it is very hard "
               "to assess workloads or priorities. The first step is to collect the data needed "
               "for those decisions."))

    b.append(h4("2.7 Utilization of Results", "2.7 Utilization of Results"))
    b.append(p("Process analytical results are used for many purposes. The following list covers "
               "some of the most prominent uses:"))
    b.append(ul(["Closed loop control", "Open loop control", "Process monitoring",
                 "Product quality monitoring", "Environmental monitoring", "Safety monitoring",
                 "Regulatory reporting"]))
    b.append(p("With the large installed data communications base in most modern plants, process "
               "analysis results and outputs are used by most major systems: process control "
               "systems, laboratory information management systems, plant information systems, "
               "maintenance systems, safety systems, enterprise systems and regulatory reporting "
               "systems such as environmental reports to the EPA. How various groups use these "
               "results has been alluded to earlier and is discussed more fully in cited "
               "references."))

    b.append(h4("2.8 References", "2.8 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("James F. (Jim) Tatera is a Senior Process Analysis Consultant with Tatera &amp; "
               "Associates Inc. For several years he has provided process analytical "
               "consulting and contracting services to user, vendor and academic organisations. "
               "His 32-plus year career includes more than 27 years with process analyzers at Dow "
               "Corning, with US and international assignments in analytical research, process "
               "engineering, project engineering, production management and maintenance "
               "management."))
    b.append(p("He is an ISA Fellow, one of the original Certified Specialists in Analytical "
               "Technology (CSAT), active in US and IEC process analysis standards activities and "
               "the recipient of several awards in the field. He is the ANSI USNC Technical "
               "Advisor to IEC SC65D (Analyzing Equipment in Industrial Process Measurement and "
               "Control) and has served as chairman and member of ISA SP76 (Compositional "
               "Analyzers)."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
