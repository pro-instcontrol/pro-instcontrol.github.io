# -*- coding: utf-8 -*-
"""ABOK Unit 12 — Topic 12, Process Modeling.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 168-177
(printed pp. 165-174). Seven figures, four references and one author bio are
reproduced in EN and VI. No tables and no displayed or numbered equations.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, table, fig
import abokfig12 as F

PAGES_SRC = 10
BYLINE = "Gregory K. McMillan · ISA, 2006 (2nd ed.)"
TITLE_EN = "Process modeling"
TITLE_VI = "Mô hình hóa quá trình"

REFERENCES = [
    "McMillan, Gregory K., Terrance L. Blevins, and Willy K. Wojsznis. "
    "“Advanced Control Smorgasbord.” Control, Vol. 17 No. 5 (May 2004), "
    "pp. 41 – 48.",
    "Blevins, Terrence, Gregory K. McMillan, Willy K. Wojsznis, and Michael "
    "Brown. Advanced Control Unleashed – Plant Performance Management for "
    "Optimum Benefits. ISA, 2003.",
    "McMillan, Gregory K. and Robert A. Cameron. Models Unleashed – "
    "Applications of the Virtual Plant and Model Predictive Control – A "
    "Pocket Guide. ISA, 2003.",
    "Mansy, Michael M., Gregory K. McMillan, and Mark S. Sowell. "
    "“Step into the Virtual Plant.” Chemical Engineering Progress, "
    "Vol. 98, No. 2 (February 2002), p. 56+.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> mô hình hóa quá trình · "
                "biến được điều khiển · đáp ứng động · hệ số tăng quá trình · "
                "thời gian chết · hằng số thời gian · bộ ước tính động tuyến "
                "tính · điều khiển dự đoán mô hình · mô hình hồi tiếp · kiểm "
                "soát quy trình thống kê đa biến · phân tích thành phần chính · "
                "biến tiềm ẩn · đồ thị Scores · đồ thị Worm · bình phương tối "
                "thiểu từng phần · mạng nơ-ron nhân tạo · lớp ẩn · hàm sigmoid · "
                "mô hình nguyên lý thứ nhất · tích lũy · nhà máy ảo · "
                "stick-slip · backlash · độ trung thực")
    return ("<b>Key terms in this unit.</b> process modeling · controlled "
            "variable · dynamic response · process gain · dead time · time "
            "constant · linear dynamic estimator · model predictive control · "
            "tieback model · multivariate statistical process control · "
            "principal component analysis · latent variable · Scores plot · "
            "Worm plot · partial least squares · artificial neural network · "
            "hidden layer · sigmoidal function · first principal models · "
            "accumulation · virtual plant · stick-slip · backlash · fidelity")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> PDF trang 168 mang số in 165, "
            "các trang in 165–174 liền nhau, và PDF trang 178 / trang in 175 "
            "mở đầu Chủ đề 13 “Advanced Process Control”. Đầu đề chạy là "
            "`ADVANCED CONTROL TOPICS – III` ở trang chẵn và `Chapter 12: "
            "Process Modeling` ở trang lẻ. Mục 12.3 in một lần `principle "
            "components` dù nơi khác dùng `principal components`; 12.5 in "
            "`times constants` mà nghĩa là `time constants`; 12.6 in `process "
            "principals` mà nghĩa là `process principles`. Giữ cả hai dạng ở "
            "cả hai ngôn ngữ. Đầu đề là `First Principal Models` (số ít) ở "
            "mọi nơi, gồm 12.5 và chú thích Hình 12-7; không sửa thành “First "
            "Principles”. Văn bản trích xuất làm hỏng ký hiệu: `'` thay cho "
            "`∆`, ký tự điều khiển thay cho dấu trừ, `UL` thay cho `ρL`, và "
            "`¦` thay cho `Σ`; các trang rendered dùng ký hiệu thật và được "
            "tái hiện ở đây. Dấu câu tài liệu tham khảo được giữ nguyên: "
            "tham khảo 1 in `Terrance L. Blevins` còn tham khảo 2 in "
            "`Terrence`; `Vol. 17 No. 5` không có dấu phẩy sau Vol.; "
            "`pp. 41 – 48` có dấu cách quanh dấu gạch ngang; tham khảo 4 kết "
            "thúc bằng `p. 56+`. Phần tác giả dùng số ít `About the Author`, "
            "“Kermit Fischer Environmental” trong dấu nháy cong, "
            "`University of Missouri – Rolla` với dấu gạch ngang có dấu "
            "cách, và `Control magazine’s`. Giữ nguyên các quy tắc số: `50 "
            "process inputs` và `less than five process inputs`; bước thay "
            "đổi `five times larger than the noise band`; `at least two steps "
            "held for the time to steady state, which is the dead time plus "
            "four time constants`; `at least five data points` cho mỗi đầu "
            "vào và `at least 500 data points` cho một trăm đầu vào; "
            "`10-to-20%`; `30 minutes`; `less than one fifth of the smallest "
            "time constant`; và trục Hình 12-5 chạy từ −20 đến 10 (PC1) và "
            "từ −5 đến 5 (PC2). Chú thích hình in với dấu hai chấm; bản "
            "dịch thay bằng dấu chấm giữa theo từng ngữ và không có lời cảm "
            "ơn hình nào. Mọi dấu và được thoát thành `&amp;` trong HTML và "
            "SVG; không có ký tự CJK, không có từ cấm tiếng Tây Ban Nha và "
            "không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> PDF p. 168 carries printed p. 165, printed "
        "pp. 165–174 are continuous, and PDF p. 178 / printed p. 175 begins "
        "Topic 13 “Advanced Process Control”. The running heads are "
        "`ADVANCED CONTROL TOPICS – III` on even pages and `Chapter 12: "
        "Process Modeling` on odd pages. Section 12.3 prints `principle "
        "components` once where `principal components` is used elsewhere; "
        "12.5 prints `times constants` where `time constants` is meant; 12.6 "
        "prints `process principals` where `process principles` is meant. "
        "Both forms are retained in each language. The heading is `First "
        "Principal Models` (singular) throughout, including 12.5 and the "
        "Figure 12-7 caption; it is not silently corrected to “First "
        "Principles”. The extracted text corrupts the notation: `'` stands "
        "for `∆`, control characters for minus, `UL` for `ρL`, and `¦` for "
        "`Σ`; the rendered pages carry the real symbols, which are "
        "reproduced here. Reference punctuation is kept exactly: reference 1 "
        "prints `Terrance L. Blevins` while reference 2 prints `Terrence`; "
        "`Vol. 17 No. 5` has no comma after Vol.; `pp. 41 – 48` has spaces "
        "around the dash; reference 4 ends with `p. 56+`. The author section "
        "is singular `About the Author`, with “Kermit Fischer Environmental” "
        "in curly quotes, `University of Missouri – Rolla` with a spaced "
        "dash, and `Control magazine’s`. Numeric rules are verbatim: `50 "
        "process inputs` and `less than five process inputs`; step changes "
        "`five times larger than the noise band`; `at least two steps held "
        "for the time to steady state, which is the dead time plus four time "
        "constants`; `at least five data points` per input and `at least 500 "
        "data points` for a hundred inputs; `10-to-20%`; `30 minutes`; "
        "`less than one fifth of the smallest time constant`; and the Figure "
        "12-5 axes run from −20 to 10 (PC1) and −5 to 5 (PC2). Figure "
        "captions are printed with a colon, replaced by a middle dot in each "
        "language, with no courtesy credits. Every literal ampersand is "
        "escaped as `&amp;` in HTML and SVG; there are no CJK characters, no "
        "Spanish guard hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("12 — " + TITLE_VI, "12 — " + TITLE_EN)]
    b.append(h3("Chủ đề 12 — Mô hình hóa quá trình", "Topic 12 — Process Modeling"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Các nguyên lý cơ bản",
        "Bộ ước tính động tuyến tính",
        "Kiểm soát quy trình thống kê đa biến",
        "Mạng nơ-ron nhân tạo",
        "Mô hình nguyên lý thứ nhất",
        "Khả năng và hạn chế",
        "Chi phí và lợi ích",
        "Tài liệu tham khảo",
    ]))

    b.append(h4("12.1 Các nguyên lý cơ bản", "12.1 Fundamentals"))
    b.append(p("Các mô hình quá trình được dùng để cung cấp các biến được "
               "điều khiển quan trọng (CV1*n), chẳng hạn như thành phần dòng "
               "chảy, từ các đầu vào của quá trình (X1n và X2n), chẳng hạn "
               "như lưu lượng, áp suất và nhiệt độ. Các mô hình quá trình "
               "giúp hệ thống tự động hóa tăng hiệu suất và công suất của "
               "hệ thống sản xuất bất chấp những thay đổi về cấp sản phẩm, "
               "nguyên liệu thô, tiện ích, môi trường và điều kiện vận hành "
               "thiết bị, bằng cách cung cấp các biến được điều khiển tốt "
               "hơn và tìm các điểm đặt tối ưu hơn. Sự thay đổi của đầu ra "
               "mô hình (∆CV1*n) theo thời gian, tức đáp ứng động, đối với "
               "sự thay đổi của các đầu vào quá trình (∆X1n và ∆X2n) như "
               "thể hiện trong Hình 12-1, là điều được quan tâm nhất để xác "
               "định mức độ có thể dự đoán một biến được điều khiển hoặc đưa "
               "nó đến một điểm đặt tốt hơn. Khả năng cơ bản và thực tiễn "
               "của các mô hình quá trình trong việc cung cấp đáp ứng động "
               "đúng về ba thông số cơ bản gọi là hệ số tăng quá trình (K11 "
               "và K12), thời gian chết tổng (τd1), và hằng số thời gian vòng "
               "hở (τo1) là rất quan trọng, và mức độ thay đổi của các thông "
               "số này là thước đo tính phi tuyến và độ khó của hệ thống."))
    b.append(p("Cách thông thường để cho biết độ trung thực của mô hình dựa "
               "trên thiết kế quá trình, trong đó nhấn mạnh vào sai số (E1ss) "
               "giữa biến được điều khiển mô phỏng (CV1ss) và biến quá trình "
               "đo được (PV1ss) với các đầu vào (X1ss và X2ss) đều ở trạng "
               "thái ổn định, như ghi chú trong Hình 12-1. Hiện nay, các mô "
               "hình “độ trung thực cao” cho thiết kế quá trình lại có “độ "
               "trung thực thấp” về thời gian chết của quá trình, dao động "
               "và nhiễu, vì độ trễ vận chuyển, cảm biến, van và hành vi quá "
               "độ chưa được mô phỏng đầy đủ. Cần nhấn mạnh độ trung thực cho "
               "hệ thống điều khiển, thay vì thiết kế quá trình. Đối với "
               "thiết kế hệ thống điều khiển, sai số delta động (∆E1n) giữa "
               "đáp ứng thời gian của sự thay đổi trong biến được điều khiển "
               "mô phỏng (∆CV1n) và sự thay đổi trong biến quá trình đo được "
               "(∆PV1n) là điều được quan tâm nhất. Các độ lệch hoặc sai số "
               "cố định giữa các giá trị trạng thái ổn định của mô hình và "
               "của quá trình có thể dễ dàng được hiệu chỉnh bằng một độ "
               "lệch (bias) ở đầu ra mô hình."))
    b.append(fig(1, F.fig_f1201()))
    b.append(p("Nếu một biến phụ thuộc vào một biến khác, sẽ có tương quan "
               "chéo giữa nguyên nhân và kết quả. Nếu các giá trị hiện tại "
               "của một biến đầu vào hoặc đầu ra phụ thuộc vào các giá trị "
               "quá khứ của chính biến đó—như trường hợp của một biến quá "
               "trình có hằng số thời gian trong đáp ứng động của nó, chẳng "
               "hạn như nhiệt độ—thì có tương quan tự. Nên có tương quan "
               "chéo đáng kể giữa đầu ra mô hình và từng đầu vào mô hình. "
               "Tương quan chéo giữa các đầu vào mô hình hoặc giữa các đầu ra "
               "mô hình, và tương quan tự trong các đầu vào mô hình, là có "
               "vấn đề."))
    b.append(p("Bộ ước tính động tuyến tính, kiểm soát quy trình thống kê đa "
               "biến và mạng nơ-ron nhân tạo được tạo ra từ dữ liệu nhà máy, "
               "lý tưởng nhất là từ các thử nghiệm tại nhà máy, và vì vậy "
               "được gọi là các mô hình thực nghiệm. Các mô hình nguyên lý "
               "thứ nhất dựa trên các định luật vật lý và đòi hỏi phương "
               "trình cho các tính chất vật lý và đầu ra quá trình như hàm "
               "của thành phần và điều kiện của từng dòng chảy."))
    b.append(p("Phải dùng các phép đo trực tuyến, trên giá thử nghiệm (test "
               "skid) hoặc trong phòng thí nghiệm về các biến quá trình để "
               "kiểm chứng và cải thiện độ chính xác của dự báo mô hình về "
               "đáp ứng động của biến được điều khiển. Như thể hiện trong "
               "Hình 12-1, phương pháp tốt nhất là thay đổi đầu vào của cả "
               "quá trình và mô hình rồi tính sai số giữa biến được điều "
               "khiển và biến quá trình. Người ta lầm tưởng rằng có thể tạo "
               "mô hình từ dữ liệu lịch sử không thay đổi, như có thể xảy ra "
               "với một quá trình ở trạng thái ổn định, hoặc đối với các "
               "biến quá trình không bao giờ được đo."))

    b.append(h4("12.2 Bộ ước tính động tuyến tính",
                "12.2 Linear Dynamic Estimators"))
    b.append(p("Bộ Ước tính Động Tuyến tính (LDE), như thể hiện trong Hình "
               "12-2, là một mô hình gia tăng cộng tổng các tích của sự thay "
               "đổi trong các đầu vào quá trình và hệ số tăng của chúng "
               "(K11*∆X1n và K12*∆X2n), rồi cộng thêm một hiệu chỉnh phản hồi "
               "từ phép đo trong phòng thí nghiệm hoặc trực tuyến của biến "
               "quá trình (PV1n). Lưu ý rằng các chỉ số dưới n và n-1 lần "
               "lượt biểu thị lần quét đo hoặc lần thực thi mô hình hiện tại "
               "và lần trước. Trong LDE, sự thay đổi của biến được điều "
               "khiển (∆CV1n) được cộng vào giá trị trước đó của biến được "
               "điều khiển (CV1n-1) để tạo ra giá trị tức thời của biến được "
               "điều khiển (CV1n) chỉ bị trễ bởi thời gian thực thi."))
    b.append(fig(2, F.fig_f1202()))
    b.append(p("Việc loại bỏ thời gian chết của quá trình khỏi đáp ứng mang "
               "lại cải thiện đáng kể cho hiệu năng của hệ thống điều khiển "
               "và dự báo nơi biến được điều khiển sẽ ở trong tương lai. Tuy "
               "nhiên, để có hiệu chỉnh phản hồi, biến được điều khiển phải "
               "được đồng bộ với phép đo tại hiện trường hoặc trong phòng "
               "thí nghiệm. Delta giữa giá trị tức thời (CV1n) và một giá "
               "trị ban đầu (CV10) bị trễ một thời gian bằng thời gian chết "
               "của quá trình, được lọc với thời gian lọc bằng hằng số thời "
               "gian của quá trình, rồi được cộng lại vào giá trị ban đầu "
               "(CV10). Biến được điều khiển đã đồng bộ thu được (CV1*n) "
               "được trừ khỏi phép đo biến quá trình (PV1n), rồi nhân với "
               "hệ số tăng phản hồi phân số (Kfb) và cộng vào các thay đổi "
               "từ các đầu vào để hiệu chỉnh đầu ra LDE."))
    b.append(p("Hệ số tăng, thời gian chết và hằng số thời gian của quá trình "
               "được lấy bằng các thử nghiệm và nhận dạng thủ công hoặc tự "
               "động. Phần mềm và kỹ thuật giống như dùng để phát triển và "
               "triển khai điều khiển dự đoán mô hình (MPC) được dùng cho bộ "
               "ước tính động tuyến tính. Tính chất gia tăng của cả LDE và "
               "MPC là then chốt vì các delta nắm bắt được độ dốc cục bộ và "
               "giảm thiểu tính phi tuyến cho những thay đổi nhỏ tại một "
               "điểm vận hành, nhằm cung cấp đáp ứng động tốt hơn."))
    b.append(p("Trong mô hình hồi tiếp (tieback), phần trăm biến thao tác "
               "(%MV1n), đầu ra của bộ điều khiển PID, được nối hồi tiếp với "
               "phần trăm biến được điều khiển (%CV1n), đầu vào của bộ điều "
               "khiển PID, như thể hiện trong Hình 12-3. Dù các mô hình này "
               "có thể có quy định cho hệ số tăng quá trình, hằng số thời "
               "gian và thời gian chết, các thông số này thường được để ở "
               "giá trị mặc định hoặc nhiều nhất là được đặt thủ công để cho "
               "một kiểu đáp ứng chung do vận hành đề xuất. Vì hệ số tăng "
               "quá trình thường thay đổi đáng kể trên toàn thang đo và mô "
               "hình hồi tiếp không phải là mô hình gia tăng, độ trung thực "
               "của mô hình thường kém ngay cả khi đã điều chỉnh thông số "
               "tăng. Mô hình hồi tiếp dùng một đầu vào duy nhất và cho một "
               "đầu ra duy nhất, do đó không thể hiện ảnh hưởng của tương "
               "tác và nhiễu loạn."))

    b.append(h4("12.3 Kiểm soát quy trình thống kê đa biến",
                "12.3 Multivariate Statistical Process Control"))
    b.append(fig(3, F.fig_f1203()))
    b.append(p("Kiểm soát quy trình thống kê đa biến (MSPC) dùng phân tích "
               "thành phần chính (PCA) để cung cấp một tập nhỏ các thành "
               "phần chính không tương quan, gọi là biến tiềm ẩn, từ tổ hợp "
               "tuyến tính của một tập lớn các đầu vào quá trình có thể "
               "tương quan với nhau. Hãy xem xét một đồ thị ba chiều (3-D) về "
               "dữ liệu đầu ra quá trình theo ba đầu vào quá trình như thể "
               "hiện trong Hình 12-4. Biến tiềm ẩn thứ nhất (PC1) là một "
               "đường thẳng đi qua dữ liệu theo hướng có độ biến thiên lớn "
               "nhất. Biến tiềm ẩn thứ hai (PC2) là một đường thẳng vuông "
               "góc (trực giao) với đường thứ nhất theo hướng có độ biến "
               "thiên lớn thứ hai. Dữ liệu được chiếu lên mặt phẳng mới này "
               "tạo thành đồ thị “Scores”. Dù ví dụ này giảm ba đầu vào quá "
               "trình xuống hai biến tiềm ẩn, MSPC có thể giảm hàng trăm đầu "
               "vào quá trình xuống chỉ còn vài thành phần chính (nguyên "
               "bản in là `principle components`) mà vẫn nắm bắt được một "
               "phần đáng kể độ biến thiên của tập dữ liệu."))
    b.append(fig(4, F.fig_f1204()))
    b.append(p("Nếu các điểm dữ liệu được nối theo trình tự thời gian thích "
               "hợp, chúng tạo thành đồ thị “Worm”, như thể hiện trong Hình "
               "12-5, trong đó đầu con sâu là điểm dữ liệu gần nhất (PV1n). "
               "Các điểm ngoại lệ, chẳng hạn như điểm dữ liệu tại lần quét "
               "n-x (PV1n-x), bị loại bỏ như những giá trị ngoại lai của một "
               "biến quá trình, có thể do phân tích hoặc mẫu trong phòng "
               "thí nghiệm kém. Khi các điểm dữ liệu là điểm cuối của mẻ, "
               "đồ thị nắm bắt và dự báo hành vi bất thường của mẻ. Trong "
               "Hình 12-5, trình tự các điểm dữ liệu cho thấy quá trình đang "
               "đi ra khỏi vòng tròn bên trong của các mẻ tốt."))
    b.append(fig(5, F.fig_f1205()))
    b.append(p("Bộ ước tính Bình phương Tối thiểu Từng phần (PLS) dự báo một "
               "biến được điều khiển dựa trên tổ hợp tuyến tính của các biến "
               "tiềm ẩn sao cho tổng bình phương sai số ở đầu ra mô hình là "
               "nhỏ nhất. Để đồng bộ biến quá trình dự báo với biến quá trình "
               "quan sát được, mỗi đầu vào quá trình bị trễ một thời gian "
               "xấp xỉ bằng tổng thời gian chết và hằng số thời gian của quá "
               "trình."))

    b.append(h4("12.4 Mạng nơ-ron nhân tạo", "12.4 Artificial Neural Networks"))
    b.append(p("Mạng Nơ-ron Nhân tạo (ANN) gồm một chuỗi các nút trong các "
               "lớp ẩn, trong đó mỗi nút là một hàm sigmoid phi tuyến để mô "
               "phỏng hành vi của não. Đầu vào của mỗi nút trong lớp ẩn đầu "
               "tiên là tổng của các đầu vào quá trình đã được dịch và nhân "
               "với các hệ số trọng số tương ứng, như thể hiện trong Hình "
               "12-6. Đầu ra từ các nút trong một lớp là đầu vào cho các nút "
               "trong lớp kế tiếp. Biến được điều khiển dự báo là tổng đầu ra "
               "của các nút từ lớp cuối. Trọng số của mỗi nút được phần mềm "
               "tự động điều chỉnh để giảm thiểu sai số giữa biến quá trình "
               "dự báo và biến quá trình đo được trong tập dữ liệu huấn "
               "luyện. Phương pháp đồng bộ cho ANN tương tự như cho bộ ước "
               "tính PLS, dù ANN có thể dùng nhiều phiên bản của cùng một "
               "đầu vào với các độ trễ được đặt tương ứng để mô phỏng đáp "
               "ứng thời gian hũy mũ của một hằng số thời gian."))
    b.append(fig(6, F.fig_f1206()))

    b.append(h4("12.5 Mô hình nguyên lý thứ nhất",
                "12.5 First Principal Models"))
    b.append(p("Các mô hình nguyên lý thứ nhất dùng các phương trình tuân "
               "theo định luật vật lý, chẳng hạn như bảo toàn số lượng của "
               "khối lượng, thành phần, năng lượng, điện tích và động lượng. "
               "Tốc độ tích lũy của một lượng vật lý nhất định là tốc độ "
               "lượng đó đi vào trừ đi tốc độ lượng đó đi ra khỏi thể tích. "
               "Các biến được điều khiển được tính từ sự tích lũy, kích "
               "thước thiết bị, tính chất vật lý và phương trình trạng thái. "
               "Cân bằng khối lượng cho mức chất lỏng và áp suất được tính "
               "bằng tích phân của các lưu lượng khối lượng vào và ra khỏi "
               "pha lỏng và pha khí, tương ứng. Nhiệt độ được tính từ cân "
               "bằng năng lượng và pH từ cân bằng điện tích."))
    b.append(p("Ngành công nghiệp thường dùng phương trình vi phân thường "
               "cho các mô hình nguyên lý thứ nhất động, trong đó lượng vật "
               "lý quan tâm được giả định phân bố đều trong toàn thể tích. "
               "Các profile và độ trễ vận chuyển được mô phỏng bằng cách chia "
               "một thể tích quá trình, chẳng hạn như phía ống của một bộ "
               "trao đổi nhiệt, thành nhiều thể tích nối tiếp nhau. Phương "
               "pháp thông số tập trung này tránh dùng phương trình vi phân "
               "riêng phần và các bài toán giá trị biên liên quan."))
    b.append(p("Trong mô hình trạng thái ổn định, các thuộc tính vật lý, "
               "chẳng hạn như thành phần và nhiệt độ, của một dòng được xác "
               "định bằng một lời giải lặp đi từ dòng đầu vào đến dòng đầu ra, "
               "hoặc ngược lại, để hội tụ về tốc độ tích lũy bằng không của "
               "một lượng, chẳng hạn như khối lượng của một thành phần hóa "
               "học hoặc năng lượng, bên trong thể tích. Trong mô hình động, "
               "tốc độ tích lũy khác không và được tích phân. Tuy nhiên, hầu "
               "hết mô hình động đều có mô hình trạng thái ổn định và do đó "
               "có lời giải lặp cho mối quan hệ áp suất–lưu lượng của các "
               "dòng lỏng, vì bước tích phân cần thiết cho đáp ứng thời gian "
               "của cân bằng động lượng mili giây là quá nhỏ. Cần phần mềm "
               "chuyên dụng riêng để dùng cân bằng động lượng nghiên cứu "
               "thủy lực, búa nước và dao động. Các mô hình trạng thái ổn định "
               "nói chung không có bộ giải áp suất–lưu lượng vì nó làm cho "
               "hội tụ của toàn mô hình quá khó và quá lâu. Do đó, trong các "
               "mô hình này lưu lượng dòng phải được đặt trực tiếp, vì thay "
               "đổi vị trí van hoặc điểm vận hành trên đường cong bơm không "
               "làm thay đổi lưu lượng."))
    b.append(p("Hình 12-7 là ví dụ về mô hình động và trạng thái ổn định để "
               "tính mức. Trong mô hình động, tốc độ tích lũy khối lượng chất "
               "lỏng (∆MLn /∆t) là lưu lượng khối lượng ròng (F1n và F2n) vào "
               "và ra khỏi thể tích (F3n). Tốc độ tích lũy nhân với bước tích "
               "phân (∆t) rồi cộng vào lần tích lũy trước (∆MLn-1) cho tích "
               "lũy mới (∆MLn). Mức chất lỏng (LLn) là tích lũy khối lượng "
               "hiện tại chia cho tích của mật độ chất lỏng (ρL) và diện "
               "tích mặt cắt ngang (Av) của bình. Trong mô hình trạng thái "
               "ổn định, khối lượng chất lỏng (MLn) và mức (LLn) không đổi vì "
               "tốc độ tích lũy bằng không. Ngoài ra, lưu lượng khối lượng ra "
               "(F3n) của bình không phải là hàm của độ giảm áp, hệ số lưu "
               "lượng cực đại của van điều khiển và đầu ra bộ điều khiển mức, "
               "mà được đặt bằng tổng lưu lượng khối lượng vào bình (F1n + "
               "F2n)."))
    b.append(fig(7, F.fig_f1207()))
    b.append(p("Mô hình động chạy theo thời gian thực nếu thời gian giữa các "
               "lần thực thi liên tiếp của mô hình (thời gian thực thi) bằng "
               "bước tích phân. Mô hình động chạy nhanh hơn thời gian thực nếu "
               "thời gian thực thi nhỏ hơn bước tích phân. Để mô hình được "
               "đồng bộ với hệ thống điều khiển, cả hai phải bắt đầu cùng "
               "một thời điểm và chạy với cùng hệ số thời gian thực, điều "
               "khó khăn nếu mô hình và hệ thống điều khiển nằm trong các gói "
               "phần mềm riêng biệt. Thường thì các mô hình động phức tạp sẽ "
               "chậm lại do mất thời gian rảnh trong một sự cố, khi đáp ứng "
               "động của mô hình và hệ thống điều khiển được quan tâm nhiều "
               "nhất."))

    b.append(h4("12.6 Khả năng và hạn chế",
                "12.6 Capabilities and Limitations"))
    b.append(p("Bộ Ước tính Động Tuyến tính (LDE) và Kiểm soát Quy trình "
               "Thống kê Đa biến (MSPC) dùng các mô hình tuyến tính. Cả hai "
               "đều yêu cầu không có tương quan giữa các đầu ra quá trình. "
               "Tuy nhiên, MSPC được thiết kế thông qua PCA để xử lý các đầu "
               "vào quá trình tương quan. Theo định nghĩa, LDE có thể mô "
               "hình hóa chính xác các đầu ra quá trình có hằng số thời gian "
               "và tương quan tự đáng kể. Tuy nhiên, hiện nay phần mềm LDE có "
               "giới hạn thực tế là 50 đầu vào quá trình, và hầu hết LDE có "
               "ít hơn năm đầu vào quá trình, trong khi phần mềm MSPC và ANN "
               "được thiết kế để xử lý hàng trăm đầu vào."))
    b.append(p("ANN vượt trội trong nội suy các quan hệ phi tuyến. Tuy nhiên, "
               "ngoại suy vượt quá tập huấn luyện có thể dẫn đến đầu ra quá "
               "trình cực kỳ sai do bản chất hũy mũ của đáp ứng. Ngoài ra, số "
               "lượng lớn đầu vào và lớp có thể dẫn đến đáp ứng gồ ghề."))
    b.append(p("LDE yêu cầu thử nghiệm quá trình để nhận dạng chính xác đáp "
               "ứng động. Cả MSPC và ANN đều quảng cáo rằng bạn có thể phát "
               "triển mô hình chỉ bằng cách đổ dữ liệu lịch sử vào. Nhìn "
               "chung, người ta nhận dạng mối quan hệ giữa các giá trị toàn "
               "phần thay vì sự thay đổi của đầu vào và đầu ra. Hệ quả là "
               "các mô hình này có nguy cơ không nhận dạng được hệ số tăng "
               "thực của quá trình tại các điều kiện vận hành. MSPC và ANN "
               "cũng thường yêu cầu quá trình tự điều chỉnh, nghĩa là các "
               "biến đầu ra đạt trạng thái ổn định do các đầu vào quá trình "
               "đo được xác định. Hành vi không dừng (các đầu ra quá trình "
               "dịch chuyển) do nhiễu loạn không đo được hoặc đáp ứng tích "
               "phân được xử lý tốt hơn bằng các phương pháp nhận dạng và "
               "hiệu chỉnh phản hồi mà LDE sử dụng."))
    b.append(p("Các mô hình nguyên lý thứ nhất về bản chất có thể xử lý mọi "
               "loại phi tuyến, tương quan và không tự điều chỉnh, đồng thời "
               "thể hiện thành phần và điều kiện của các dòng. Tuy nhiên, dữ "
               "liệu tính chất vật lý bị thiếu đối với nhiều thành phần, bắt "
               "người dùng phải xây dựng các hợp chất lý thuyết. Ngoài ra, "
               "các mô hình này có xu hướng tập trung vào các quan hệ quá "
               "trình và bỏ qua độ trễ vận chuyển và trộn, độ trễ nhiệt, hành "
               "vi van điều khiển không lý tưởng và độ trễ cảm biến. Hệ quả "
               "là, dù các mô hình nguyên lý thứ nhất có tiềm năng thể hiện "
               "các mối liên hệ phi tuyến tốt hơn mô hình thực nghiệm, sai "
               "số trong thời gian chết và các hằng số thời gian (nguyên bản "
               "in là `times constants`) của quá trình lớn hơn nhiều so với "
               "mong muốn."))
    b.append(p("Các mô hình nguyên lý thứ nhất mang lại cơ hội đáng kể để "
               "khám phá các vùng vận hành mới, điều tra các tình huống bất "
               "thường và cung cấp hiển thị trực tuyến về thành phần của mọi "
               "dòng cùng mọi chỉ số có thể tưởng tượng được về hiệu năng quá "
               "trình."))
    b.append(p("LDE yêu cầu các bước thay đổi lớn gấp năm lần băng nhiễu cho "
               "mỗi đầu vào quá trình, với ít nhất hai bước được giữ trong "
               "khoảng thời gian đến trạng thái ổn định, tức là thời gian "
               "chết cộng với bốn hằng số thời gian."))
    b.append(p("MSPC và ANN nên có ít nhất năm điểm dữ liệu, tốt nhất là ở "
               "các giá trị khác nhau vượt đáng kể mức nhiễu, cho mỗi đầu vào "
               "quá trình. Một trăm đầu vào quá trình cần ít nhất 500 điểm "
               "dữ liệu. Hiệu chỉnh phản hồi từ phép đo trực tuyến hoặc trong "
               "phòng thí nghiệm có thể được thêm vào MSPC và ANN tương tự "
               "như LDE. Nếu dùng phép đo trong phòng thí nghiệm, độ trễ đồng "
               "bộ phải dựa trên thời gian giữa lúc lấy mẫu và lúc nhập kết "
               "quả phân tích. Trong hầu hết trường hợp, tổng số và tần suất "
               "mẫu phòng thí nghiệm là quá thấp."))
    b.append(p("Các mô hình MSPC và ANN chỉ dựa hoàn toàn vào dữ liệu lịch "
               "sử, thay vì một thiết kế thử nghiệm, đặc biệt có nguy cơ xác "
               "định một đầu vào quá trình là nguyên nhân trong khi thực tế "
               "nó là hệ quả hoặc là sự trùng hợp. Ví dụ, một con gà trống "
               "gáy lúc bình minh không phải là nguyên nhân của bình minh, và "
               "nền tối của xe tăng địch vào ban đêm không phải là dấu hiệu "
               "cho thấy các xe tăng đó là mục tiêu hợp lệ. Mỗi quan hệ nên "
               "được kiểm chứng là hợp lý, dựa trên các nguyên lý quá trình "
               "(nguyên bản in là `process principals`). Một dấu hiệu chắc "
               "chắn của một đầu vào ngoại lai được trọng số hóa đáng kể là "
               "mô hình MSPC hoặc ANN ban đầu trông rất tốt nhưng lại không "
               "chính xác khi có sự thay đổi nhỏ về điều kiện quá trình hoặc "
               "thiết bị."))
    b.append(p("LDE, MSPC và ANN đều đưa ra các giá trị tương lai của biến "
               "được điều khiển nhờ dùng đầu ra mô hình mà không có độ trễ "
               "thời gian và hằng số thời gian của quá trình cần thiết để "
               "đồng bộ với phép đo quá trình phục vụ phát triển mô hình và "
               "hiệu chỉnh phản hồi. Đồng bộ cho LDE chính xác hơn cho MSPC "
               "hoặc ANN vì nó bao gồm hằng số thời gian của quá trình."))
    b.append(p("Thường thì hệ số tăng, thời gian chết và hằng số thời gian "
               "của các biến được điều khiển, chẳng hạn như nhiệt độ và "
               "thành phần, tỷ lệ nghịch với lưu lượng. Do đó, mô hình thực "
               "nghiệm chỉ hợp lệ cho những thay đổi hạn chế về tốc độ sản "
               "xuất. Đối với những thay đổi lớn về thông lượng, cần phát "
               "triển các mô hình khác và chuyển đổi giữa chúng nếu không "
               "thể tính toán và cập nhật hệ số tăng, thời gian chết và hằng "
               "số thời gian trong mô hình."))
    b.append(p("Các mô hình nguyên lý thứ nhất trạng thái ổn định cho các "
               "trạng thái ổn định dự kiến. Tuy nhiên, một mô hình trạng thái "
               "ổn định lớn có thể mất 30 phút trở lên để hội tụ. Các mô hình "
               "nguyên lý thứ nhất động có thể chạy nhanh hơn thời gian thực "
               "để nhanh chóng cho thấy đáp ứng động trong tương lai, kể cả "
               "đáp ứng khi chuyển giữa các trạng thái ổn định. Nó không bị "
               "giới hạn ở quá trình tự điều chỉnh và có thể thể hiện đáp ứng "
               "tích phân và đáp ứng vượt khỏi tầm kiểm soát. Bước tích phân "
               "phải nhỏ hơn một phần năm hằng số thời gian nhỏ nhất để tránh "
               "mất ổn định số, do đó chạy nhanh hơn thời gian thực tốt nhất "
               "đạt được bằng cách giảm thời gian thực thi thay vì tăng bước "
               "tích phân. Hệ số thời gian thực nhanh nhất là bước tích phân "
               "ổn định lớn nhất chia cho bước tích phân ban đầu, hoặc thời "
               "gian thực thi ban đầu chia cho thời gian tính toán (thời gian "
               "thực thi trừ đi thời gian chờ)."))
    b.append(p("Các mô hình động có thể chạy trên máy tính với cấu hình và "
               "màn hình đã tải xuống từ hệ thống tự động hóa thực tế để tạo "
               "thành một nhà máy ảo. Nhà máy ảo cung cấp sự đồng bộ và tích "
               "hợp vốn có giữa mô hình và hệ thống tự động hóa, loại bỏ nhu "
               "cầu mô phỏng chiến lược điều khiển và giao diện người vận "
               "hành, đồng thời cho phép di chuyển các cấu hình thực tế."))
    b.append(p("Các mô hình nguyên lý thứ nhất trạng thái ổn định chỉ giới "
               "hạn ở quá trình liên tục và trạng thái ổn định. Vì vậy, mô "
               "hình nguyên lý thứ nhất cần phải động để dự báo đầu ra quá "
               "trình cho phản ứng hóa học hoặc động học tế bào sinh hóa, "
               "hành vi trong chuyển đổi sản phẩm hoặc cấp, và cho các quá "
               "trình theo mẻ và không tự điều chỉnh. Các thông số, chẳng hạn "
               "như hệ số bộ trao đổi nhiệt, phải được hiệu chỉnh trong mô "
               "hình dựa trên sự không khớp giữa mô hình quá trình và nhà máy "
               "thực tế. Đối với mô hình trạng thái ổn định, điều này được "
               "thực hiện bằng một bước đối chiếu, trong đó mô hình quá trình "
               "được giải để tìm thông số mô hình. Đối với mô hình động trực "
               "tuyến trong nhà máy ảo đồng bộ với nhà máy thực tế, bộ điều "
               "khiển dự đoán mô hình đã được chứng minh là hiệu quả trong "
               "việc điều chỉnh các thông số mô hình."))
    b.append(p("Chỉ các mô hình nguyên lý thứ nhất động mới có khả năng mô "
               "phỏng độ phân giải của van (stick-slip) và vùng chết "
               "(backlash). Tuy nhiên, hầu hết đến nay chưa bao gồm hành vi "
               "động này của van điều khiển và do đó sẽ không thể hiện chu "
               "trình giới hạn hoặc thời gian chết tương ứng."))
    b.append(p("Thường thì thành phần của nguyên liệu thô không được đo đầy "
               "đủ hoặc thường xuyên đủ. Phần lớn độ biến thiên của các hệ "
               "thống tự động hóa tốt thường do nguyên liệu thô gây ra."))
    b.append(p("Điều quan trọng là phải phân biệt độ trung thực theo mục "
               "đích. Nhìn chung, các mô hình quá trình dùng để tối ưu hóa "
               "hệ thống điều khiển cần độ trung thực cao nhất. Các mô hình "
               "quá trình dùng để thử nghiệm cấu hình cần độ trung thực "
               "thấp nhất. Huấn luyện người vận hành để làm quen với màn "
               "hình có thể dùng mô hình độ trung thực thấp. Tuy nhiên, huấn "
               "luyện quy trình, tạo mẫu chiến lược điều khiển và quản lý "
               "tình huống bất thường cần mô hình có ít nhất độ trung thực "
               "trung bình. Rất khó đạt được hơn độ trung thực thấp trong mô "
               "phỏng khởi động và tắt máy, và nhiều mô hình nguyên lý thứ "
               "nhất sẽ lỗi khi thể tích bằng không."))

    b.append(h4("12.7 Chi phí và lợi ích", "12.7 Costs and Benefits"))
    b.append(p("Các mô hình quá trình cung cấp tri thức về quá trình và xác "
               "định các điểm vận hành tối ưu hơn, với lợi ích thường trả "
               "được chi phí phần mềm LDE, MSPC và ANN trong chưa tới một "
               "năm. Chi phí phần mềm mô hình hóa nguyên lý thứ nhất toàn "
               "diện kèm gói tính chất vật lý nói chung cao hơn nhiều lần, "
               "và do đó đòi hỏi các ứng dụng lớn hơn nhiều và thời gian thu "
               "hồi vốn dài hơn."))
    b.append(p("Tri thức quy trình cần thiết để triển khai các mô hình nguyên "
               "lý thứ nhất lớn hơn, nhưng tương ứng, lượng tri thức quy "
               "trình thu được cũng rộng và sâu hơn. Một số phần mềm LDE, "
               "MSPC và ANN ít hoặc gần như không cần hỗ trợ bên ngoài sau "
               "ứng dụng đầu tiên, nhưng cần một phần hiểu biết về quá trình "
               "để kiểm chứng quan hệ nhân–quả. Chi phí kỹ thuật ứng dụng nội "
               "bộ để cấu hình, nhận dạng và chạy các mô hình thực nghiệm "
               "này thường thấp hơn chi phí phần mềm sau khi đã vượt qua "
               "đường cong học tập. Tuy nhiên, chi phí kỹ thuật hệ thống để "
               "tích hợp, kết nối và lưu trữ dữ liệu giữa phần mềm ngoài mới "
               "và hệ thống tự động hóa hiện có có thể cao hơn nhiều lần chi "
               "phí kỹ thuật ứng dụng."))
    b.append(p("Các mô hình nguyên lý thứ nhất hiện cần hỗ trợ bên ngoài hoặc "
               "chuyên gia mô phỏng nội bộ, và tổng chi phí kỹ thuật nói "
               "chung vượt quá chi phí phần mềm. Tất cả mô hình đều cần chi "
               "phí bảo trì hàng năm liên tục khoảng 10-to-20% chi phí lắp "
               "đặt ban đầu, nếu không lợi ích sẽ dần suy giảm và cuối cùng "
               "biến mất."))
    b.append(p("Tổng chi phí của mô hình quá trình LDE, MSPC và ANN nói chung "
               "thấp hơn chi phí lắp đặt của một máy phân tích tại hiện "
               "trường kèm hệ thống lấy mẫu. Tuy nhiên, phải tính đến chi phí "
               "cải thiện độ chính xác của phân tích trong phòng thí nghiệm "
               "và tăng tần suất lấy mẫu. Thường bị bỏ qua là lợi ích từ việc "
               "giảm ảnh hưởng của nhiễu, thời gian chết và hỏng hóc trên "
               "các máy phân tích hiện có, và từ việc tận dụng thông tin "
               "thành phần trong phép đo mật độ từ đồng hồ Coriolis."))

    b.append(h4("12.8 Tài liệu tham khảo", "12.8 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Gregory K. McMillan là một Senior Fellow đã nghỉ hưu của "
               "Solutia Inc. và là Fellow của ISA. McMillan nhận giải thưởng "
               "ISA “Kermit Fischer Environmental” cho điều khiển pH năm 1991 "
               "và giải “Engineer of the Year” của tạp chí Control cho ngành "
               "công nghiệp quy trình năm 1994. Greg được vinh danh trong "
               "“Process Automation Hall of Fame” của tạp chí Control năm "
               "2001 và được vinh danh là một trong những người đổi mới có "
               "ảnh hưởng nhất của tạp chí InTech năm 2003. Ông nhận bằng BS "
               "từ Kansas University năm 1969 chuyên ngành Vật lý Kỹ thuật và "
               "bằng MS từ University of Missouri – Rolla năm 1976 chuyên "
               "ngành Kỹ thuật Điện (Lý thuyết Điều khiển)."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 "
               "ISA — The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("12 — " + TITLE_EN)]
    b.append(h3("Topic 12 — Process Modeling"))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Fundamentals",
        "Linear Dynamic Estimators",
        "Multivariate Statistical Process Control",
        "Artificial Neural Networks",
        "First Principal Models",
        "Capabilities and Limitations",
        "Costs and Benefits",
        "References",
    ]))

    b.append(h4("12.1 Fundamentals", "12.1 Fundamentals"))
    b.append(p("Process models are used to provide important controlled "
               "variables (CV1*n), such as stream compositions, from process "
               "inputs (X1n and X2n), such as flows, pressures, and "
               "temperatures. Process models help automation systems increase "
               "the efficiency and capacity of production systems despite "
               "changes in product grade, raw materials, utilities, "
               "environment, and equipment operating conditions by providing "
               "better controlled variables and finding more optimum "
               "setpoints. The change in a model output (∆CV1*n) with time, "
               "the dynamic response, for a change in process inputs (∆X1n and "
               "∆X2n) as shown in Figure 12-1, is of greatest interest for "
               "determining how well a controlled variable can be predicted "
               "or moved to a better setpoint. The fundamental and practical "
               "ability of process models to provide the correct dynamic "
               "response in terms of three fundamental parameters called "
               "process gain (K11 and K12), total dead time (τd1), and the "
               "open loop time constant (τo1) is important, and the degree to "
               "which these parameters vary is a measure of the nonlinearity "
               "and difficulty of the system."))
    b.append(p("The conventional indication of model fidelity is based on "
               "process design where the emphasis is on the error (E1ss) "
               "between the modeled controlled variable (CV1ss) and the "
               "measured process variable (PV1ss) for inputs (X1ss and X2ss) "
               "all at steady state, as noted in Figure 12-1. Presently, "
               "“high fidelity” models for process design have “low "
               "fidelity” in terms of process dead time, cycling, and noise "
               "because transportation delays, sensors, valves, and "
               "transient behavior are not adequately modeled. The fidelity "
               "for control system, rather than process design, should be "
               "emphasized. For control system design, the dynamic delta "
               "error (∆E1n) between the time response of a change in a "
               "modeled controlled variable (∆CV1n) and a change in a "
               "measured process variable (∆PV1n) is of greatest interest. "
               "Offsets or fixed errors between steady state values from the "
               "model and process can easily be corrected by a bias to the "
               "model output."))
    b.append(fig(1, F.fig_f1201()))
    b.append(p("If one variable depends upon another variable, there is a "
               "cross correlation from cause and effect. If current values of "
               "an input or output variable depend upon past values of the "
               "same variable—as would be the case for a process variable "
               "with a time constant in its dynamic response, such as "
               "temperature—there is an auto correlation. It is desirable "
               "that there be a significant cross correlation between the "
               "model output and each model input. Cross correlations between "
               "model inputs or between model outputs and auto correlations "
               "in model inputs are problematic."))
    b.append(p("Linear dynamic estimators, multivariate statistical process "
               "control, and artificial neural networks are generated from "
               "plant data, ideally plant tests, and are thus termed "
               "experimental models. First principal models are based on "
               "physical laws and require equations for physical properties "
               "and process outputs as functions of the process compositions "
               "and conditions of each stream."))
    b.append(p("Online, test skid, or laboratory measurements of the process "
               "variables must be used to verify and improve the accuracy of "
               "the model’s prediction of the dynamic response of the "
               "controlled variable. As shown in Figure 12-1, the best method "
               "is by changing inputs to the process and model and computing "
               "the error between the controlled variable and the process "
               "variable. It is mistakenly thought that models can be "
               "generated from historical data that does not change, as "
               "might be the case with a process that is at steady state, or "
               "for process variables that are never measured."))

    b.append(h4("12.2 Linear Dynamic Estimators",
                "12.2 Linear Dynamic Estimators"))
    b.append(p("A Linear Dynamic Estimator (LDE), as shown in Figure 12-2, is "
               "an incremental model that sums the products of the changes in "
               "process inputs and their process gains (K11*∆X1n and "
               "K12*∆X2n) and adds a feedback correction from a lab or online "
               "measurement of the process variable (PV1n). Note that the "
               "subscripts n and n-1 denote the current and last measurement "
               "scan or model execution, respectively. In an LDE, the change "
               "in the controlled variable (∆CV1n) is added to the last value "
               "of the controlled variable (CV1n-1) to create an instantaneous "
               "value of the controlled variable (CV1n) delayed by just the "
               "execution time."))
    b.append(fig(2, F.fig_f1202()))
    b.append(p("The elimination of process dead time in the response provides "
               "considerable improvement in the performance of the control "
               "system and predicts where the controlled variable will be in "
               "the future. However, in order to get feedback correction, the "
               "controlled variable must be synchronized with the field or "
               "lab measurement. The delta between the instantaneous value "
               "(CV1n) and an initial value (CV10) is delayed by a time equal "
               "to the process dead time, filtered with a filter time equal "
               "to the process time constant, and added back in the initial "
               "value (CV10). The resulting synchronized controlled variable "
               "(CV1*n) is subtracted from the measurement of the process "
               "variable (PV1n) and multiplied by a fractional feedback gain "
               "(Kfb) and summed with the changes from the inputs to correct "
               "the LDE output."))
    b.append(p("The process gain, dead time, and time constant are obtained "
               "by manual or automatic tests and identification. The same "
               "software and techniques used for developing and deploying "
               "model predictive control (MPC) are used for linear dynamic "
               "estimators. The incremental nature of both the LDE and MPC is "
               "critical because the deltas capture the local slope and "
               "minimize the nonlinearities for small changes at an operating "
               "point to provide a better dynamic response."))
    b.append(p("In a tieback model, the percent manipulated variable "
               "(%MV1n), a PID controller output, is tied back to the percent "
               "controlled variable (%CV1n), a PID controller input, as shown "
               "in Figure 12-3. While these models may have provisions for a "
               "process gain, time constant, and dead time, these parameters "
               "are typically left at defaults or are at best manually set "
               "to provide a general type of response suggested by "
               "operations. Since the process gain normally changes "
               "significantly over the scale range, and a tieback model is "
               "not an incremental model, the model fidelity is usually poor "
               "even when the gain parameter is adjusted. The tieback model "
               "uses a single input and provides a single output and "
               "therefore does not show the effect of interactions and "
               "disturbances."))

    b.append(h4("12.3 Multivariate Statistical Process Control",
                "12.3 Multivariate Statistical Process Control"))
    b.append(fig(3, F.fig_f1203()))
    b.append(p("Multivariate statistical process control (MSPC) uses "
               "principal component analysis (PCA) to provide a small set of "
               "uncorrelated principal components, called latent variables, "
               "from a linear combination of a large set of possibly "
               "correlated process inputs. Consider a three-dimensional (3-D) "
               "plot of process output data versus three process inputs as "
               "shown in Figure 12-4. The first latent variable (PC1) is a "
               "line through the data in the direction of maximum "
               "variability. The second latent variable (PC2) is a line "
               "perpendicular (orthogonal) to the first in the direction of "
               "second greatest variability. The data projected on this new "
               "plane is a “Scores” plot. While this example is for three "
               "process inputs reduced to two latent variables, MSPC can "
               "reduce hundreds of process inputs into a few principle "
               "components and still capture a significant amount of the "
               "variability in the dataset."))
    b.append(fig(4, F.fig_f1204()))
    b.append(p("If the data points are connected in the proper time sequence, "
               "they form a “Worm” plot, as shown in Figure 12-5, where the "
               "head of the worm is the most recent data point (PV1n). "
               "Outliers, such as data point at scan n-x (PV1n-x), are "
               "screened out as extraneous values of a process variable, "
               "possibly because of a bad lab analysis or sample. When the "
               "data points are batch end points, the plot captures and "
               "predicts abnormal batch behavior. In Figure 12-5, the "
               "sequence of data points indicates that the process is headed "
               "out of the inner circle of good batches."))
    b.append(fig(5, F.fig_f1205()))
    b.append(p("A Partial Least Squares (PLS) estimator predicts a controlled "
               "variable based on a linear combination of the latent "
               "variables that minimizes the sum of the squared errors in "
               "the model output. To synchronize the predicted with the "
               "observed process variable, each process input is delayed by "
               "a time approximately equal to the sum of the process dead "
               "time and time constant."))

    b.append(h4("12.4 Artificial Neural Networks",
                "12.4 Artificial Neural Networks"))
    b.append(p("An Artificial Neural Network (ANN) consists of a series of "
               "nodes in hidden layers where each node is a nonlinear "
               "sigmoidal function to mimic the behavior of the brain. The "
               "input to each node in the first hidden layer is the summation "
               "of the process inputs biased and multiplied by their "
               "respective weighting factors as shown in Figure 12-6. The "
               "outputs from nodes in a layer are the inputs to the nodes in "
               "a subsequent layer. The predicted controlled variable is the "
               "summation of the outputs of the nodes from the last layer. "
               "The weights of each node are automatically adjusted by "
               "software to minimize the error between the predicted and "
               "measured process variables in the training data set. The "
               "synchronization method for an ANN is similar to that for a "
               "PLS estimator, although an ANN may use multiple instances of "
               "the same input with accordingly set delays to simulate the "
               "exponential time response from a time constant."))
    b.append(fig(6, F.fig_f1206()))

    b.append(h4("12.5 First Principal Models", "12.5 First Principal Models"))
    b.append(p("First principal models use equations that obey the laws of "
               "physics, such as the conservation of quantities of mass, "
               "component, energy, charge, and momentum. The rate of "
               "accumulation of a given physical quantity is the rate of the "
               "quantity entering minus the rate of the quantity exiting the "
               "volume. The controlled variables are computed from the "
               "accumulation, equipment dimensions, physical properties, and "
               "equations of state. The mass balance for level and pressure "
               "is calculated by the integration of the mass flows entering "
               "and exiting the liquid and gas phase, respectively. "
               "Temperature is computed from an energy balance and pH from "
               "a charge balance."))
    b.append(p("Industry tends to use ordinary differential equations for "
               "dynamic first principal models where the physical quantity "
               "of interest is assumed to be evenly distributed throughout "
               "the volume. Profiles and transportation delays are modeled "
               "by the breaking of a process volume, such as the tube side of "
               "a heat exchanger, into several interconnected volumes. This "
               "lumped parameter method avoids the use of partial "
               "differential equations and the associated boundary value "
               "problems."))
    b.append(p("In steady state models, physical attributes, such as "
               "composition and temperature, of a stream are set by an "
               "iterative solution proceeding from input to output streams, "
               "or vice versa, to converge to a zero rate of accumulation of "
               "a quantity, such as the mass of a chemical component or "
               "energy, within the volume. In dynamic models, the rate of "
               "accumulation is nonzero and is integrated. However, most "
               "dynamic models have steady state models and thus iterative "
               "solutions for pressure-flow interrelationship of liquid "
               "streams because the integrations step sizes required for the "
               "millisecond momentum balance response time are too small. "
               "Special dedicated software is required to use momentum "
               "balances to study hydraulics, hammer, and surge. Steady state "
               "models generally do not have a pressure-flow solver because "
               "it makes convergence of the overall model too difficult and "
               "lengthy. Consequently, a stream flow must be directly set in "
               "such models because a change in valve position or operating "
               "point on a pump curve does not change flow."))
    b.append(p("Figure 12-7 is an example of a dynamic and steady state model "
               "to compute level. In the dynamic model the rate of "
               "accumulation of liquid mass (∆MLn /∆t) is the net mass flows "
               "(F1n and F2n) into and out of the volume (F3n). The rate of "
               "accumulation multiplied by the integration step size (∆t) "
               "and added to the last accumulation (∆MLn-1) gives the new "
               "accumulation (∆MLn). The liquid level (LLn) is the present "
               "accumulation of mass divided by the product of the liquid "
               "density (ρL) and cross sectional area (Av) of the vessel. In "
               "the steady state model, the liquid mass (MLn) and level "
               "(LLn) is constant since the rate of accumulation is zero. "
               "Also, the mass flow out (F3n) of the vessel is not a function "
               "of the pressure drop, maximum flow coefficient of the "
               "control valve, and the level controller output, but is set "
               "equal to sum of the mass flows into the vessel (F1n + F2n)."))
    b.append(fig(7, F.fig_f1207()))
    b.append(p("Dynamic models run real time if the time between successive "
               "executions of the model (execution time) is equal to the "
               "integration step size. A dynamic model will run faster than "
               "real time if the execution time is less than the integration "
               "step size. In order for the model to be synchronized with "
               "the control system, both must start at the same point in "
               "time and run at the same real time factor, which is difficult "
               "if the model and control system are in separate software "
               "packages. Frequently, complex dynamic models will slow down "
               "because of a loss of free time during an upset when the "
               "dynamic response of the model and control system is of "
               "greatest interest."))

    b.append(h4("12.6 Capabilities and Limitations",
                "12.6 Capabilities and Limitations"))
    b.append(p("A Linear Dynamic Estimator (LDE) and Multivariate Statistical "
               "Process Control (MSPC) use linear models. Both require that "
               "there be no correlations between process outputs. However, "
               "the MSPC is designed via PCA to handle correlated process "
               "inputs. An LDE by definition can accurately model process "
               "outputs with significant time constants and auto "
               "correlations. However, presently, LDE software tend to have "
               "practical limits of 50 process inputs, and most LDE have less "
               "than five process inputs, whereas MSPC and ANN software are "
               "designed to handle hundreds of inputs."))
    b.append(p("An ANN excels at interpolation of nonlinear relationships. "
               "However, extrapolation beyond the training set can lead to "
               "extremely erroneous process outputs because of the "
               "exponential nature of the response. Also, a large number of "
               "inputs and layers can lead to a bumpy response."))
    b.append(p("An LDE requires testing the process to accurately identify "
               "the dynamic response. Both MSPC and ANN advertise that you "
               "can develop models by just dumping historical data. "
               "Generally, the relationships between whole values rather "
               "than changes in the inputs and outputs are identified. "
               "Consequently, these models are at risk of not identifying "
               "the actual process gain at operating conditions. An MSPC and "
               "ANN also generally require the process to be self-regulating, "
               "meaning output variables reach steady states determined by "
               "measured process inputs. Non-stationary behavior (shifting "
               "process outputs) from an unmeasured disturbance or an "
               "integrating response is better handled by identification and "
               "feedback correction methods employed by an LDE."))
    b.append(p("First principal models can inherently handle all types of "
               "nonlinearities, correlations, and non-self-regulation, and "
               "show the compositions and conditions of streams. However, "
               "the physical property data is missing for many components, "
               "requiring the user to construct theoretical compounds. Also, "
               "these models tend to focus on process relationships and omit "
               "transportation and mixing delays, thermal lags, non-ideal "
               "control valve behavior, and sensor lags. Consequently, while "
               "first principal models potentially show nonlinear "
               "interrelationships better than experimental models, the "
               "errors in the process dead times and times constants are "
               "much larger than desired."))
    b.append(p("First principal models offer the significant opportunity to "
               "explore new operating regions, investigate abnormal "
               "situations, and provide online displays of the composition "
               "of all streams and every conceivable indicator of process "
               "performance."))
    b.append(p("An LDE requires step changes five times larger than the noise "
               "band for each process input with at least two steps held for "
               "the time to steady state, which is the dead time plus four "
               "time constants."))
    b.append(p("An MSPC and ANN should have at least five data points, "
               "preferably at different values significantly beyond the "
               "noise level, for each process input. A hundred process inputs "
               "would require at least 500 data points. A feedback correction "
               "from an online or laboratory measurement can be added to an "
               "MSPC and ANN similar to an LDE. If laboratory measurement is "
               "used, the synchronizing delay must be based on the time "
               "between when the sample was taken and the analysis entered. "
               "In most cases, the total number and frequency of lab samples "
               "is too low."))
    b.append(p("MSPC and ANN models that rely totally upon historical data, "
               "rather than a design of experiments, are particularly at "
               "risk at identifying a process input as a cause, when it is "
               "really an effect or a coincidence. For example, a rooster "
               "crowing at dawn is not the cause of the sunrise and the dark "
               "background of enemy tanks at night is not an indicator that "
               "the tanks are a legitimate target. Each relationship should "
               "be verified that it makes sense, based on process principals. "
               "A sure sign of a significantly weighted extraneous input is "
               "an MSPC or ANN model that initially looks good but is "
               "inaccurate for a slight change in process or equipment "
               "conditions."))
    b.append(p("The LDE, MSPC, and ANN all offer future values of controlled "
               "variables by the use of the model output without the process "
               "time delay and the time constant for synchronization with "
               "the process measurement needed for model development and "
               "feedback correction. The synchronization for an LDE is more "
               "accurate than for an MSPC or ANN because it includes the "
               "process time constant."))
    b.append(p("Frequently the process gain, dead time, and time constant of "
               "controlled variables, such as temperature and composition, "
               "are inversely related to flow rate. Consequently, an "
               "experimental model is only valid for limited changes in "
               "production rate. For large changes in throughput, different "
               "models should be developed and switched if the process gain, "
               "dead time, and time constant cannot be computed and updated "
               "in the model."))
    b.append(p("Steady state first principal models offer projected steady "
               "states. However, it may take 30 minutes or more for a large "
               "steady state model to converge. Dynamic first principal "
               "models can run faster than real time to rapidly show the "
               "dynamic response into the future, including response as it "
               "moves between steady states. It is not limited to "
               "self-regulating processes and can show integrating and "
               "runaway responses. The step size should be less than one "
               "fifth of the smallest time constant to avoid numerical "
               "stability, so faster than real time execution is preferably "
               "achieved by a reduction in the execution time rather than an "
               "increase in integration step size. The fastest real time "
               "multiple is the largest stable integration step size divided "
               "by the original step size or the original execution time "
               "divided by the calculation time (execution time minus the "
               "wait time)."))
    b.append(p("Dynamic models can be run in a computer with a downloaded "
               "configuration and displays of the actual automation system "
               "to form a virtual plant. A virtual plant provides inherent "
               "synchronization and integration of the model and the "
               "automation system, eliminates the need for emulation of the "
               "control strategy and the operator interface, and enables "
               "migration of actual configurations."))
    b.append(p("Steady state first principal models are limited to continuous "
               "processes and steady states. Thus, the first principal model "
               "needs to be dynamic to predict the process outputs for "
               "chemical reaction or biochemical cell kinetics, behavior "
               "during product or grade transitions, and for batch and "
               "non-self-regulating processes. Parameters, such as heat "
               "exchanger coefficients, must be corrected within the models "
               "based on the mismatch between the process model and the "
               "actual plant. For steady state models, this is done by a "
               "reconciliation step where the process model is solved for "
               "the model parameter. For online dynamic models in a virtual "
               "plant synchronized with actual plant, a model predictive "
               "controller has been shown to be effective in adjusting model "
               "parameters."))
    b.append(p("Only dynamic first principal models are capable of simulating "
               "valve resolution (stick-slip) and deadband (backlash). "
               "However, most to date do not include this dynamic behavior of "
               "control valves and consequently will not show the associated "
               "limit cycle or dead time."))
    b.append(p("Often the compositions of raw materials are not measured "
               "comprehensively enough or frequently enough. Most of the "
               "variability of well automated systems is typically caused by "
               "raw materials."))
    b.append(p("It is important to distinguish fidelity based on the purpose. "
               "In general, process models for control system optimization "
               "require the most fidelity. Process models for configuration "
               "testing require the least fidelity. Operator training for "
               "familiarization with displays can be accomplished by low "
               "fidelity models. However, process training, control strategy "
               "prototyping, and abnormal situation management require at "
               "least medium fidelity models. It is difficult to achieve "
               "more than low fidelity in the modeling of start-ups and "
               "shutdowns and many first principal models will crash for "
               "zero volumes."))

    b.append(h4("12.7 Costs and Benefits", "12.7 Costs and Benefits"))
    b.append(p("Process models provide process knowledge and identify more "
               "optimum operating points whose benefits generally pay for "
               "the cost of the LDE, MSPC, and ANN software in less than a "
               "year. The cost of comprehensive first principal modeling "
               "software with physical property packages is generally "
               "several times greater, and consequently require much larger "
               "applications and longer payoff periods."))
    b.append(p("The process knowledge needed to implement first principal "
               "models is greater but correspondingly, the process knowledge "
               "gain is more extensive and deeper. Some LDE, MSPC, and ANN "
               "software require little, if any, outside support after the "
               "first application, but require some process understanding to "
               "verify cause and effects. The cost of inside application "
               "engineering to configure, identify, and run these "
               "experimental models is usually less than the software cost "
               "after the learning curve. However, the systems engineering "
               "cost to integrate, interface, and historize data between new "
               "external software and an existing automation system can be "
               "several times greater than application engineering cost."))
    b.append(p("First principal models presently require outside support or "
               "internal simulation experts and a total engineering cost "
               "that generally exceeds the software cost. All of the models "
               "require an on-going yearly maintenance cost that is about "
               "10-to-20% of the initial installed cost, or else the benefits "
               "will steadily diminish and eventually disappear."))
    b.append(p("The total cost of an LDE, MSPC, and ANN process model is "
               "generally less than the installed cost of a field analyzer "
               "with a sample system. However, the cost of improving the "
               "accuracy of lab analysis and increasing the frequency of lab "
               "samples must be considered. Often overlooked are the benefits "
               "from reducing the effect of noise, dead time, and failures on "
               "existing analyzers, and taking advantage of the composition "
               "information in density measurements from Coriolis meters."))

    b.append(h4("12.8 References", "12.8 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("Gregory K. McMillan is a retired Senior Fellow from Solutia "
               "Inc. and an ISA Fellow. McMillan received the ISA “Kermit "
               "Fischer Environmental” Award for pH control in 1991 and "
               "Control magazine’s “Engineer of the Year” award for the "
               "process industry in 1994. Greg was inducted into Control "
               "magazine’s “Process Automation Hall of Fame” in 2001 and "
               "honored as one of InTech magazine’s most influential "
               "innovators in 2003. He received a BS from Kansas University "
               "in 1969 in Engineering Physics and an MS from University of "
               "Missouri – Rolla in 1976 in Electrical Engineering (Control "
               "Theory)."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 "
               "ISA — The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
