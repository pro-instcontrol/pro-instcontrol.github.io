# -*- coding: utf-8 -*-
"""ABOK Unit 19 — Topic 19, Reliability (sections 19.7-19.10).

The second half of the prose module: equipment failure modes, SIF modeling of
failure modes, redundancy and references. Four tables come from abok_tbl191;
one unnumbered displayed PFDavg integral is emitted in section 19.8. Printed
spellings and attributions are retained verbatim in the English body.
"""
from abok_common import h4, p, eq, refs
import abok_tbl191 as T

REFERENCES = [
    "Bukowski, J. V. “Modeling and Analyzing the Effects of Periodic "
    "Inspection on the Performance of Safety-Critical Systems.” IEEE "
    "Transactions of Reliability. Vol. 50, No. 3 (September 2001).",
    "Goble, W. M. Control System Safety Evaluation and Reliability. "
    "Second Edition. ISA, 1998.",
    "Goble W. M. and H. Cheddie. Safety Instrumented Systems Verification: "
    "Practical Probabilistic Calculations. ISA, 2005.",
    "Billinton, R. and R.N. Allan. Reliability Evaluation of Engineering "
    "Systems: Concepts and Techniques. Plenum Press, 1983.",
]

PFD_INTEGRAL = "PFDavg(T_I) = (1/T_I) ∫₀ᵀᴵ PFD(t) dt"


def body_vi():
    b = []

    b.append(h4("19.7 Chế độ hỏng của thiết bị",
                "19.7 Equipment Failure Modes"))
    b.append(p("Thiết bị đo lường và điều khiển có thể hỏng theo nhiều cách "
               "khác nhau. Chúng ta gọi những cách đó là “chế độ hỏng” "
               "(failure modes). Hãy xét một bộ phát áp suất hai dây "
               "(two-wire pressure transmitter). Thiết bị này được thiết kế "
               "để phát ra tín hiệu dòng điện 4–20 milliamp tỷ lệ với áp suất "
               "đầu vào. Phân tích chi tiết về chế độ hỏng, ảnh hưởng và "
               "chẩn đoán của một số thiết bị như vậy cho thấy nhiều chế độ "
               "hỏng: đầu ra bị đóng băng (frozen output), dòng điện lên "
               "giới hạn trên (current to upper limit), dòng điện xuống "
               "giới hạn dưới (current to lower limit), hỏng chẩn đoán "
               "(diagnostic failure), hỏng truyền thông (communications "
               "failure) và đầu ra trôi lệch/thất thường (drifting/erratic "
               "output), cùng với nhiều chế độ khác có thể có."))
    b.append(p("Những hỏng hóc của thiết bị có thể được phân loại vào các "
               "nhóm chế độ hỏng khi đã biết rõ ứng dụng. Nếu một bộ phát đơn "
               "lẻ (không dự phòng) được nối tới một PLC an toàn được lập "
               "trình để ngắt (trip) khi dòng điện tăng (ngắt cao, high "
               "trip), thì các chế độ hỏng của thiết bị có thể được phân loại "
               "như trong Bảng 19-1."))
    b.append(T.transmitter("vi"))
    b.append(p("Hãy xét các chế độ hỏng có thể có của một PLC với một đầu vào "
               "số và một đầu ra số, cả hai đều được thiết kế theo nguyên "
               "tắc mất điện để ngắt (de-energize to trip, logic 0). Các chế "
               "độ hỏng của PLC có thể được phân loại theo chức năng an toàn "
               "như trong Bảng 19-2."))
    b.append(T.plc("vi"))
    b.append(p("Các thành phần của phần tử cuối (final element) cũng có thể "
               "hỏng và, một lần nữa, các chế độ hỏng cụ thể của từng thành "
               "phần được phân loại theo các chế độ hỏng liên quan tùy vào "
               "ứng dụng. Điều quan trọng là phải biết van sẽ mở hay đóng khi "
               "ngắt. Bảng 19-3 cho thấy một ví dụ về phân loại chế độ hỏng "
               "dựa trên cấu hình đóng để ngắt (close to trip)."))
    b.append(T.final_element("vi"))
    b.append(p("Cần lưu ý rằng các nhóm chế độ hỏng nêu trên áp dụng cho một "
               "thiết bị đơn lẻ và có thể không áp dụng cho tập thiết bị "
               "thực hiện chức năng an toàn thiết bị (safety instrumented "
               "function — SIF), vì tập thiết bị này có thể chứa dự phòng. "
               "Cũng cần làm rõ rằng các danh sách trên không có ý định liệt "
               "kê đầy đủ hay đại diện cho mọi loại linh kiện."))
    b.append(p("<b>Fail-Safe</b>. Hầu hết những người thực hành dùng định "
               "nghĩa “Fail-Safe” cho một thiết bị để chỉ một hỏng hóc gây ra "
               "ngắt giả hoặc ngắt ngoài ý muốn (false or spurious trip) của "
               "một chức năng an toàn thiết bị, trừ khi lần ngắt đó được "
               "ngăn chặn bởi cấu trúc của chính chức năng an toàn. Nhiều "
               "định nghĩa chính thức đã được đưa ra, trong đó có “a failure "
               "which causes the system to go to a safe state or increases "
               "the probability of going to a safe state” (một hỏng hóc làm "
               "hệ thống chuyển sang trạng thái an toàn hoặc làm tăng xác "
               "suất chuyển sang trạng thái an toàn). Định nghĩa này hữu ích "
               "ở cấp độ hệ thống và bao gồm nhiều trường hợp sử dụng cấu "
               "trúc dự phòng."))
    b.append(p("<b>Định nghĩa của IEC 61508</b>. IEC 61508 dùng định nghĩa "
               "“failure which does not have the potential to put the "
               "safety-related system in a hazardous or fail-to-function "
               "state” (hỏng hóc không có khả năng đưa hệ thống liên quan an "
               "toàn vào trạng thái nguy hiểm hoặc trạng thái không thực hiện "
               "được chức năng). Định nghĩa này bao gồm nhiều hỏng hóc không "
               "gây ngắt giả trong bất kỳ trường hợp nào và khác khá nhiều "
               "với định nghĩa mà người thực hành cần để tính xác suất ngắt "
               "giả."))
    b.append(p("<b>Fail-Danger</b>. Nhiều người thực hành định nghĩa "
               "“Fail-Danger” là hỏng hóc ngăn không cho một chức năng an toàn "
               "thiết bị thực hiện chức năng bảo vệ tự động của nó. Nhiều "
               "biến thể của định nghĩa này tồn tại trong các tiêu chuẩn. "
               "IEC 61508 đưa ra định nghĩa tương tự với định nghĩa dùng "
               "trong cuốn sách này: “failure which has the potential to put "
               "the safety-related system in a hazardous or fail-to-function "
               "state” (hỏng hóc có khả năng đưa hệ thống liên quan an toàn "
               "vào trạng thái nguy hiểm hoặc trạng thái không thực hiện được "
               "chức năng)."))
    b.append(p("<b>Ghi chú của IEC 61508</b>. Định nghĩa từ IEC 61508 còn có "
               "thêm một ghi chú: “Whether or not the potential is realized "
               "may depend on the channel architecture of the system; in "
               "systems with multiple channels to improve safety, a dangerous "
               "hardware failure is less likely to lead to the overall "
               "dangerous or fail-to-function state.” (Việc khả năng đó có "
               "trở thành hiện thực hay không phụ thuộc vào cấu trúc kênh của "
               "hệ thống; trong các hệ thống có nhiều kênh để tăng an toàn, "
               "một hỏng hóc phần cứng nguy hiểm ít có khả năng dẫn đến trạng "
               "thái nguy hiểm chung hoặc trạng thái không thực hiện được "
               "chức năng.) Ghi chú này thừa nhận rằng định nghĩa cho một "
               "thiết bị có thể không có cùng ý nghĩa ở cấp độ chức năng an "
               "toàn thiết bị hoặc cấp độ hệ thống."))
    b.append(p("<b>Annunciation</b>. Một số người thực hành nhận ra rằng một "
               "số hỏng hóc nhất định bên trong thiết bị được dùng trong "
               "chức năng an toàn thiết bị ngăn chặn việc chẩn đoán tự động "
               "hoạt động đúng. Khi xây dựng các mô hình độ tin cậy, nhiều "
               "người tính đến khả năng của chẩn đoán tự động trong việc "
               "giảm xác suất hỏng. Khi các chẩn đoán này ngừng hoạt động, "
               "xác suất hỏng nguy hiểm hoặc ngắt giả sẽ tăng lên."))
    b.append(p("Những ảnh hưởng này có thể không đáng kể, nhưng nếu không "
               "được mô hình hóa thì ảnh hưởng đó là không biết rõ. Do đó, "
               "hỏng hóc thông báo (annunciation failure) được định nghĩa là "
               "hỏng hóc ngăn chẩn đoán tự động phát hiện hoặc thông báo rằng "
               "đã xảy ra hỏng hóc bên trong thiết bị. Lưu ý rằng hỏng hóc có "
               "thể nằm trong chính thiết bị bị hỏng hoặc bên trong một thiết "
               "bị bên ngoài được thiết kế cho mục đích chẩn đoán tự động. "
               "Theo định nghĩa trong IEC 61508, những hỏng hóc này được phân "
               "loại là “Fail-Safe”."))
    b.append(p("<b>No Effect</b>. Một số hỏng hóc bên trong một thiết bị "
               "không có ảnh hưởng đến chức năng an toàn thiết bị, cũng "
               "không gây ngắt giả, cũng không ngăn chẩn đoán tự động hoạt "
               "động. Một số chức năng do thiết bị thực hiện bị suy giảm "
               "nhưng chức năng đó lại không cần thiết. Những hỏng hóc này "
               "có thể đơn giản được gọi là hỏng hóc “No Effect” (không ảnh "
               "hưởng)."))
    b.append(p("Chúng thường không được dùng trong bất kỳ mô hình độ tin cậy "
               "nào nhằm thu được xác suất ngắt giả hoặc xác suất hỏng nguy "
               "hiểm (fail-danger). Theo IEC61508, những hỏng hóc này được "
               "phân loại là “Fail-Safe” hoặc có thể bị loại hoàn toàn khỏi "
               "bất kỳ phân tích nào tùy theo cách hiểu của người phân tích."))
    b.append(p("<b>Detected/Undetected</b>. Các chế độ hỏng có thể được phân "
               "loại thêm là “được phát hiện” (detected) hoặc “không được phát "
               "hiện” (undetected) bởi chẩn đoán tự động được thực hiện ở đâu "
               "đó trong hệ thống an toàn thiết bị."))

    b.append(h4("19.8 Mô hình hóa chế độ hỏng của chức năng an toàn tích hợp "
                "(SIF)",
                "19.8 Safety Integrated Function (SIF) Modeling of Failure "
                "Modes"))
    b.append(p("Khi đánh giá mức toàn vẹn an toàn của một chức năng an toàn "
               "thiết bị, kỹ sư phải xem xét nhiều hơn là xác suất vận hành "
               "thành công. Các chế độ hỏng của hệ thống phải được tính toán "
               "riêng lẻ. Các số liệu thông thường về độ tin cậy, độ sẵn sàng "
               "và MTTF chỉ gợi ý một thước đo về thành công."))
    b.append(p("Các số liệu bổ sung để đo lường mức toàn vẹn an toàn gồm xác "
               "suất hỏng theo yêu cầu (probability of failure on demand — "
               "PFD), xác suất hỏng trung bình theo yêu cầu (PFDavg), hệ số "
               "giảm rủi ro (risk reduction factor — RRF) và thời gian trung "
               "bình đến hỏng nguy hiểm (mean time to fail dangerously — "
               "MTTFD). Các thuật ngữ liên quan khác là xác suất hỏng an toàn "
               "(probability of failing safely — PFS) và thời gian trung bình "
               "đến hỏng ngoài ý muốn (mean time to fail spurious — MTTFS)."))
    b.append(p("<b>PFS/PFD</b>. Có một xác suất là một chức năng an toàn thiết "
               "bị sẽ hỏng và gây ra ngắt giả/ngắt ngoài ý muốn của quy "
               "trình. Đây được gọi là xác suất hỏng an toàn (probability of "
               "failure safely — PFS). Cũng có một xác suất là một chức năng "
               "an toàn thiết bị hỏng đến mức không thể đáp ứng một điều kiện "
               "có khả năng nguy hiểm. Đây được gọi là xác suất hỏng theo yêu "
               "cầu (probability of failure on demand — PFD)."))
    b.append(p("<b>PFDavg</b>. PFD trung bình (PFDavg) là thuật ngữ dùng để "
               "mô tả xác suất hỏng trung bình theo yêu cầu. PFD thay đổi như "
               "một hàm của khoảng thời gian vận hành của thiết bị. Nó sẽ "
               "không đạt đến một giá trị ổn định nếu có bất kỳ kiểm tra, thử "
               "nghiệm và sửa chữa định kỳ nào được thực hiện."))
    b.append(p("Do đó, giá trị trung bình của PFD trong một khoảng thời gian "
               "có thể là một số liệu hữu ích nếu giả định rằng điều kiện có "
               "khả năng nguy hiểm (cũng gọi là mối nguy, hazard) độc lập với "
               "các hỏng hóc của thiết bị trong chức năng an toàn thiết bị."))
    b.append(p("Giả định về tính độc lập giữa các mối nguy và các hỏng hóc "
               "của chức năng an toàn thiết bị có vẻ rất thực tế. (LƯU Ý: Nếu "
               "các chức năng điều khiển và các chức năng an toàn được thực "
               "hiện bởi cùng một thiết bị thì giả định này có thể không "
               "đúng! Phải phân tích chi tiết để đảm bảo an toàn trong những "
               "tình huống như vậy, và tốt nhất là tránh hoàn toàn các thiết "
               "kế kiểu này.) Khi các mối nguy và thiết bị độc lập với nhau, "
               "người ta nhận ra rằng một mối nguy có thể xuất hiện vào bất "
               "kỳ thời điểm nào. Vì vậy, các tiêu chuẩn quốc tế đã quy định "
               "PFDavg là số liệu thích hợp để đo lường hiệu quả của một "
               "chức năng an toàn thiết bị."))
    b.append(p("PFDavg được định nghĩa là trung số cộng của một giá trị trên "
               "một khoảng thời gian xác định. Trong trường hợp một chức năng "
               "an toàn thiết bị được kiểm tra và thử nghiệm định kỳ, khoảng "
               "thời gian giữa các lần thử là khoảng thời gian đúng. Do đó:"))
    b.append(eq(PFD_INTEGRAL))
    b.append(p("Định nghĩa này được dùng để thu được kết quả số trong một số "
               "kỹ thuật mô hình hóa hệ thống. Trong mô hình Markov thời gian "
               "rời rạc dùng kỹ thuật giải số, lấy trung bình trực tiếp các "
               "giá trị số phụ thuộc thời gian sẽ cho đáp án chính xác nhất. "
               "Khi các phương trình giải tích cho PFD được thu được bằng cây "
               "lỗi (fault tree), phương trình trên có thể được dùng để thu "
               "được các phương trình cho PFDavg."))

    b.append(h4("19.9 Dự phòng", "19.9 Redundancy"))
    b.append(p("Có những ứng dụng mà độ tin cậy hoặc mức toàn vẹn an toàn của "
               "một thiết bị đơn lẻ là chưa đủ. Trong những trường hợp đó, "
               "người ta dùng nhiều hơn một thiết bị trong thiết kế."))
    b.append(p("Một số sắp xếp thiết bị được thiết kế để cung cấp độ tin cậy "
               "cao hơn (thường để bảo vệ chống lại một hỏng hóc “an toàn” "
               "đơn lẻ). Một số sắp xếp khác được thiết kế để cung cấp mức "
               "toàn vẹn an toàn cao hơn (thường để bảo vệ chống lại một hỏng "
               "hóc “nguy hiểm” đơn lẻ). Lại có những sắp xếp được thiết kế "
               "để cung cấp cả độ tin cậy cao lẫn mức toàn vẹn an toàn cao."))
    b.append(p("Khi nhiều thiết bị được đấu dây (hoặc cấu hình) để cung cấp "
               "dự phòng nhằm bảo vệ chống lại một hoặc nhiều chế độ hỏng, "
               "những sắp xếp này được gọi là các “cấu trúc” (architectures). "
               "Một danh sách một số cấu trúc thông dụng được cho trong Bảng "
               "19-4. Các cấu trúc này được mô tả chi tiết trong Chương 14 của "
               "Tài liệu tham khảo 2."))
    b.append(p("Quy ước đặt tên mang nghĩa X trên Y (X out of Y), trong đó Y "
               "là số tập thiết bị trong thiết kế và X là số tập thiết bị cần "
               "thiết để thực hiện chức năng. Trong một số tên cấu trúc nâng "
               "cao, thuật ngữ D được thêm vào để chỉ một công tắc do chẩn "
               "đoán điều khiển nhằm cấu hình lại thiết bị khi phát hiện hỏng "
               "hóc trong một tập thiết bị."))
    b.append(T.architectures("vi"))
    b.append(p("Bảng 19-4 cho thấy 1oo1 là cấu trúc cơ bản; 1oo2 và 1oo1D "
               "hướng tới an toàn cao; 2oo2 duy trì đầu ra; còn 2oo3, 2oo2D "
               "và 1oo2D hướng tới cả an toàn lẫn độ sẵn sàng."))

    b.append(h4("19.10 Tài liệu tham khảo", "19.10 References"))
    b.append(refs(REFERENCES))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("19.7 Equipment Failure Modes"))
    b.append(p("Instrumentation equipment can fail in different ways. We call "
               "these “failure modes.” Consider a two wire pressure "
               "transmitter. This instrument is designed to provide a 4–20 "
               "milliamp electrical current signal in proportion to the "
               "pressure input. Detail failure modes, effects and diagnostic "
               "analysis of several of these devices reveals a number of "
               "failure modes; frozen output, current to upper limit, current "
               "to lower limit, diagnostic failure, communications failure "
               "and drifting/erratic output among perhaps others."))
    b.append(p("These instrument failures can be classified into failure mode "
               "categories when the application is known. If a single "
               "transmitter (no redundancy) were connected to a safety PLC "
               "programmed to trip when the current goes up (high trip), then "
               "the instrument failure modes could be classified as shown in "
               "Table 19-1."))
    b.append(T.transmitter("en"))
    b.append(p("Consider possible failure modes of a PLC with a digital input "
               "and a digital output, both in a de-energize to trip (logic 0) "
               "design. The PLC failure modes can be categorized relative to "
               "the safety function as shown in Table 19-2."))
    b.append(T.plc("en"))
    b.append(p("Final element components will fail also and, again, the "
               "specific failure modes of the components can be classified "
               "into relevant failure modes depending on the application. It "
               "is important to know if a valve will open or close on trip. "
               "Table 19-3 shows an example failure mode classification based "
               "on a close to trip configuration."))
    b.append(T.final_element("en"))
    b.append(p("It should be noted the above failure mode categories apply to "
               "an individual instrument and may not apply to the set of "
               "equipment that performs a safety instrumented function, as "
               "the equipment set may contain redundancy. It should be also "
               "made clear that the above listings are not intended to be "
               "comprehensive or representative of all component types."))
    b.append(p("<b>Fail-Safe</b>. Most practitioners use a definition of "
               "“Fail-Safe” for an instrument to define a failure that causes "
               "a “false or spurious” trip of a safety instrumented function "
               "unless that trip is prevented by the architecture of the "
               "safety instrumented function. Many formal definitions have "
               "been attempted that include “a failure which causes the "
               "system to go to a safe state or increases the probability of "
               "going to a safe state.” This definition is useful at the "
               "system level and includes many cases where redundant "
               "architectures are used."))
    b.append(p("<b>IEC 61508 definition</b>. IEC 61508 uses the definition "
               "“failure which does not have the potential to put the "
               "safety-related system in a hazardous or fail-to-function "
               "state.” This definition includes many failures that do not "
               "cause a false trip under any circumstances and is quite "
               "different from the definition practitioners need to "
               "calculate the false trip probability."))
    b.append(p("<b>Fail-Danger</b>. Many practitioners define “Fail-Danger” as "
               "a failure that prevents a safety instrumented function from "
               "performing its automatic protection function. Variations of "
               "this definition exist in standards. IEC 61508 provides a "
               "definition similar to the one used in this book which reads "
               "“failure which has the potential to put the safety-related "
               "system in a hazardous or fail-to-function state.”"))
    b.append(p("<b>IEC 61508 note</b>. The definition from IEC 61508 goes on "
               "to add a note: “Whether or not the potential is realized may "
               "depend on the channel architecture of the system; in systems "
               "with multiple channels to improve safety, a dangerous "
               "hardware failure is less likely to lead to the overall "
               "dangerous or fail-to-function state.” The note from IEC 61508 "
               "recognizes that a definition for a piece of equipment may not "
               "have the same meaning at the safety instrumented function "
               "level or the system level."))
    b.append(p("<b>Annunciation</b>. Some practitioners recognize that certain "
               "failures within equipment used in a safety instrumented "
               "function prevent the automatic diagnostics from correct "
               "operation. When reliability models are built, many account "
               "for the automatic diagnostics ability to reduce the "
               "probability of failure. When these diagnostics stop working, "
               "the probability of dangerous failure or false trip is "
               "increased."))
    b.append(p("While these effects may not be significant, unless they are "
               "modeled the effect is not known. An annunciation failure is "
               "therefore defined as a failure that prevents automatic "
               "diagnostics from detecting or annunciating that a failure has "
               "occurred inside the equipment. Note the failure may be within "
               "the equipment that fails or inside an external piece of "
               "equipment designed for the purpose of automatic diagnostics. "
               "These failures would be classified as “Fail-Safe” in the "
               "definition provided in IEC 61508."))
    b.append(p("<b>No Effect</b>. Some failures within a piece of equipment "
               "have no effect on the safety instrumented function nor cause "
               "a false trip nor prevent automatic diagnostics from working. "
               "Some functionality performed by the equipment is impaired "
               "but that functionality is not needed. These may simply be "
               "called “No Effect” failures."))
    b.append(p("They are typically not used in any reliability model intended "
               "to obtain probability of a false trip or probability of a "
               "fail-danger. Per IEC61508, these would be classified as "
               "“Fail-Safe” or may be excluded completely from any analysis "
               "depending on interpretation of the analyst."))
    b.append(p("<b>Detected/Undetected</b>. Failure modes can be further be "
               "classified as “detected” or “undetected” by automatic "
               "diagnostics performed somewhere in the safety instrumented "
               "system."))

    b.append(h4("19.8 Safety Integrated Function (SIF) Modeling of Failure "
                "Modes"))
    b.append(p("When evaluating safety instrumented function safety "
               "integrity, an engineer must examine more than the probability "
               "of successful operation. The failure modes of the system must "
               "be individually calculated. The normal metrics of "
               "reliability, availability and MTTF only suggest a measure of "
               "success."))
    b.append(p("Additional metrics to measure safety integrity include "
               "probability of failure on demand (PFD), average probability "
               "of failure on demand (PFDavg), risk reduction factor (RRF) "
               "and mean time to fail dangerously (MTTFD). Other related "
               "terms are probability of failing safely (PFS) and mean time "
               "to fail spurious (MTTFS)."))
    b.append(p("<b>PFS/PFD</b>. There is a probability that a safety "
               "instrumented function will fail and cause a spurious/false "
               "trip of the process. This is called probability of failure "
               "safely (PFS). There is also a probability that a safety "
               "instrumented function will fail such that it cannot respond "
               "to potentially dangerous condition. This is called "
               "probability of failure on demand (PFD)."))
    b.append(p("<b>PFDavg</b>. PFD average (PFDavg) is a term used to describe "
               "the average probability of failure on demand. PFD will vary "
               "as a function of the operating time interval of the "
               "equipment. It will not reach a steady state value if any "
               "periodic inspection, test and repair is done."))
    b.append(p("Therefore, the average value of PFD over a period of time can "
               "be a useful metric if it assumed that the potentially "
               "dangerous condition (also called hazard) is independent from "
               "equipment failures in the safety instrumented function."))
    b.append(p("The assumption of independence between hazards and safety "
               "instrumented function failures seems very realistic. (NOTE: "
               "If control functions and safety functions are performed by "
               "the same equipment, the assumption may not be valid! Detailed "
               "analysis must be done to ensure safety in such situations, "
               "and it is best to avoid such designs completely.) When "
               "hazards and equipments are independent, it is realized a "
               "hazard may come at any time. Therefore, international "
               "standards have specified that PFDavg is an appropriate metric "
               "for measuring the effectiveness of a safety instrumented "
               "function."))
    b.append(p("PFDavg is defined as the arithmetic mean over a defined time "
               "interval. For situations where a safety instrumented function "
               "is periodically inspected and tested, the test interval is "
               "correct time period. Therefore:"))
    b.append(eq(PFD_INTEGRAL))
    b.append(p("This definition is used to obtain numerical results in "
               "several of the system modeling techniques. In a discrete time "
               "Markov model using numerical solution techniques, a direct "
               "average of the time dependent numerical values will provide "
               "the most accurate answer. When analytical equations for PFD "
               "are obtained using a fault tree, the above equation can be "
               "used to obtain equations for PFDavg."))

    b.append(h4("19.9 Redundancy"))
    b.append(p("There are applications where the reliability or safety "
               "integrity of a single instrument is not sufficient. In these "
               "cases more than one instrument is used in a design."))
    b.append(p("Some arrangements of the instruments are designed to provide "
               "higher reliability (typically to protect against a single "
               "“safe” failure). Other arrangements of instruments are "
               "designed to provide higher safety integrity (typically to "
               "protect against a single “dangerous” failure). And some "
               "arrangements are designed to provide both high reliability "
               "and high safety integrity."))
    b.append(p("When multiple instruments are wired (or configured) to "
               "provide redundancy to protect against one or more failure "
               "modes, these arrangements are known as “architectures.” A "
               "listing of some common architectures is shown in Table 19-4. "
               "These architectures are described in detail in Chapter 14 of "
               "Reference 2."))
    b.append(p("The naming convention stands for X out of Y where Y is the "
               "number of equipment sets in the design and X is the number of "
               "equipment sets needed to perform the function. In some "
               "advanced architecture names, the term D is added to designate "
               "a switch that is controlled by diagnostics to reconfigure the "
               "equipment if a failure is detected in one equipment set."))
    b.append(T.architectures("en"))
    b.append(p("Table 19-4 shows the 1oo1 base unit, the 1oo2 and 1oo1D "
               "arrangements aimed at high safety, the 2oo2 arrangement that "
               "maintains output, and the 2oo3, 2oo2D and 1oo2D arrangements "
               "aimed at both safety and availability."))

    b.append(h4("19.10 References"))
    b.append(refs(REFERENCES))
    return "".join(b)
