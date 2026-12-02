# -*- coding: utf-8 -*-
"""ABOK Unit 19 — Topic 19, Reliability (prose writer A).

Sections 19.1 through 19.6 in Vietnamese and English. The integration shell
supplies the h2/h3, topic highlights, sections 19.7-19.10, the author bio,
source note and copyright line. Printed spellings are retained in the
English body, including the positive-exponent line printed after the words
"Substituting -λt for x".
"""
from abok_common import h4, p, ul, ol, eq, fig
import abokfig19_a as FA
import abokfig19_b as FB

# Numbered equations 19-1 ... 19-17, in the printed order.
E1 = "0.999 × 0.999 = 0.998"
E2 = "P(t) = 0.999<sup>t</sup>"
E3 = "λ(t) = λ"
E4 = "R(t) = e<sup>−λt</sup>"
E5 = "F(t) = 1 − e<sup>−λt</sup>"
E6 = "MTTF = 1/λ"
E7 = "e<sup>x</sup> = 1 + x + x<sup>2</sup>/2! + x<sup>3</sup>/3! + x<sup>4</sup>/4! + …"
E8 = "F(t) = λt"
E9 = "PF(t) = λt"
E10 = "µ = 1/MTTR"
E11 = "MTBF = MTTF + MTTR"
E12 = "U(t) = 1 – A(t)"
E13 = "A = MTTF/(MTTF + MTTR)"
E14 = "U = MTTR/(MTTF + MTTR)"
E15 = "PF<sub>avg</sub> = (1/T) ∫<sub>0</sub><sup>T</sup> PF(t) dt"
E16 = "PF<sub>avg</sub> = λt/2"
E17 = ("PF<sub>avg</sub> = C<sub>PT</sub> λ T<sub>I</sub>/2 + "
       "(1 − C<sub>PT</sub>) λ L<sub>T</sub>/2")

# Three unnumbered displayed equations. W2 deliberately keeps the printed
# positive exponent; the source typo is part of the record.
W1 = "e<sup>x</sup> = 1 + x"
W2 = "e<sup>λt</sup> = 1 + λt"
W3 = ("PFD<sub>avg</sub>(T<sub>I</sub>) = (1/T<sub>I</sub>) "
      "∫<sub>0</sub><sup>T<sub>I</sub></sup> PFD(t) dt")


def body_vi():
    b = []

    b.append(h4("19.1 Giới thiệu", "19.1 Introduction"))
    b.append(p("Có nhiều số đo thông dụng được dùng trong lĩnh vực kỹ thuật "
               "độ tin cậy. Những số đo chính gồm độ tin cậy (reliability), "
               "độ không tin cậy (unreliability), độ sẵn sàng (availability), "
               "độ không sẵn sàng (unavailability) và thời gian trung bình "
               "đến hỏng (mean time to failure — MTTF)."))
    b.append(p("Khi xét đến các chế độ hỏng khác nhau—như khi thực hiện kiểm "
               "chứng chức năng an toàn thiết bị (safety integrated "
               "functions — SIF)—cần đến các số đo mới. Đó là xác suất hỏng "
               "an toàn (probability of failing safely — PFS), xác suất hỏng "
               "theo yêu cầu (probability of failure on demand — PFD), xác "
               "suất hỏng theo yêu cầu trung bình (PFDavg), thời gian trung "
               "bình đến hỏng giả (mean-time-to-failure spurious — MTTFS) và "
               "thời gian trung bình đến hỏng nguy hiểm (mean time to "
               "dangerous failure — MTTFD)."))

    b.append(h4("19.2 Đo lường vận hành thành công – Không sửa chữa",
                "19.2 Measurements of Successful Operation – No Repair"))
    b.append(p("Xác suất thành công—Thuật ngữ này thường được định nghĩa là "
               "xác suất để một hệ thống thực hiện chức năng dự định của nó, "
               "khi cần thiết và khi được vận hành trong các giới hạn quy "
               "định. Cụm từ ở cuối câu trước cho người sử dụng thiết bị biết "
               "rằng các tỷ lệ hỏng được công bố chỉ áp dụng khi hệ thống "
               "không bị lạm dụng hay vận hành ngoài các giới hạn quy định."))
    b.append(p("Bằng các quy tắc của kỹ thuật độ tin cậy, người ta có thể tính "
               "xác suất vận hành thành công cho một tập hoàn cảnh cụ thể. "
               "Tùy theo hoàn cảnh, xác suất đó được gọi là “độ tin cậy” hoặc "
               "“độ sẵn sàng” (đôi khi mang một tên gọi khác)."))
    b.append(p("Độ tin cậy—thước đo sự vận hành thành công trong một khoảng "
               "thời gian quy định. Độ tin cậy, R(t), được định nghĩa là "
               "“xác suất để một hệ thống thực hiện chức năng dự định của nó "
               "khi được yêu cầu, nếu được vận hành trong các giới hạn quy "
               "định trong một khoảng thời gian vận hành quy định.” Định "
               "nghĩa gồm năm khía cạnh quan trọng:"))
    b.append(ol([
        "Phải biết “chức năng dự định” của hệ thống.",
        "Phải xác định được “thời điểm hệ thống được yêu cầu hoạt động”.",
        "Phải xác định được “hiệu năng thỏa mãn”.",
        "Phải biết các “giới hạn thiết kế quy định”.",
        "Một khoảng thời gian vận hành được quy định.",
    ]))
    b.append(p("Xét một linh kiện mới chế tạo và đã được thử nghiệm thành "
               "công. Nó vận hành đúng khi đưa vào sử dụng (T = 0). Khi "
               "khoảng thời gian vận hành (T) tăng lên, khả năng linh kiện "
               "tiếp tục vận hành thành công giảm dần. Vì linh kiện cuối "
               "cùng sẽ hỏng, xác suất thành công trong khoảng thời gian vô "
               "hạn bằng không. Do đó, mọi hàm độ tin cậy đều bắt đầu ở xác "
               "suất một và giảm xuống xác suất không (Hình 19-1)."))
    b.append(fig(1, FA.fig_f191()))
    b.append(p("Độ tin cậy là hàm của khoảng thời gian vận hành. Một phát "
               "biểu như “system reliability is 0.95\" là vô nghĩa vì không "
               "biết khoảng thời gian. Phát biểu “Độ tin cậy bằng 0,98 cho "
               "thời gian nhiệm vụ một trăm giờ” thì hoàn toàn có ý nghĩa."))
    b.append(p("Có thể suy ra hàm độ tin cậy trực tiếp từ lý thuyết xác suất. "
               "Giả sử xác suất vận hành thành công trong một khoảng một giờ "
               "là 0,999. Xác suất vận hành thành công trong khoảng hai giờ "
               "là bao nhiêu? Hệ thống chỉ thành công nếu nó thành công trong "
               "cả giờ thứ nhất lẫn giờ thứ hai. Vì vậy xác suất thành công "
               "trong hai giờ bằng:"))
    b.append(eq(E1, "19-1"))
    b.append(p("Có thể tiếp tục phân tích cho các khoảng thời gian dài hơn. "
               "Với mỗi khoảng thời gian, xác suất được tính bằng phương "
               "trình:"))
    b.append(eq(E2, "19-2"))
    b.append(fig(2, FA.fig_f192()))
    b.append(p("Hình 19-2 biểu diễn xác suất theo thời gian vận hành bằng "
               "phương trình đó. Đồ thị chính là một hàm độ tin cậy. Độ tin "
               "cậy là số đo được phát triển ban đầu để xác định xác suất "
               "vận hành thành công cho một “thời gian nhiệm vụ” cụ thể. Ví "
               "dụ: nếu thời gian chuyến bay là 10 giờ, câu hỏi hợp lý là, "
               "“Xác suất vận hành thành công trong suốt chuyến bay là bao "
               "nhiêu?” Câu trả lời chính là độ tin cậy cho khoảng 10 giờ đó. "
               "Đây là phép đo thường áp dụng cho những tình huống không thể "
               "sửa chữa trực tuyến, như chuyến bay không người lái hay máy "
               "bay đang bay."))
    b.append(p("Độ không tin cậy là phần bù của độ tin cậy. Nó được định "
               "nghĩa là xác suất hỏng trong một thời gian nhiệm vụ cụ thể."))
    b.append(p("Thời gian trung bình đến hỏng (MTTF)—Một trong những thông "
               "số độ tin cậy được dùng rộng rãi nhất là MTTF. Nó được định "
               "nghĩa chính thức là “giá trị kỳ vọng” của biến ngẫu nhiên "
               "Thời gian đến hỏng, T. Tiếc thay, số đo này đã trở thành một "
               "con số gây nhầm lẫn. MTTF đã bị lạm dụng và hiểu sai. Nó bị "
               "hiểu nhầm là “tuổi thọ tối thiểu được bảo đảm.”"))
    b.append(p("Công thức tính MTTF được suy ra và thường dùng cho sản phẩm "
               "trong thời gian sử dụng hữu ích. Cách này loại trừ hỏng do "
               "mòn. Hãy hỏi một kỹ sư nhà máy giàu kinh nghiệm, “MTTF của "
               "một bộ phát áp suất là bao nhiêu?” Kỹ sư đó có thể tính cả "
               "hao mòn và trả lời “35 năm.” Rồi người đó nhìn vào MTTF quy "
               "định là 300 năm và nghĩ rằng người tính con số ấy nên ra "
               "hiện trường ở lại vài năm để thấy thực tế. Nhìn chung, thuật "
               "ngữ MTTF được xác định trong thời gian sử dụng hữu ích của "
               "thiết bị; hỏng “cuối tuổi thọ” không được tính vào con số "
               "này."))
    b.append(p("Tỷ lệ hỏng không đổi—Khi giả định tỷ lệ hỏng không đổi (giả "
               "định này đúng trong thời gian sử dụng hữu ích của thiết bị), "
               "mối quan hệ giữa độ tin cậy, độ không tin cậy và MTTF trở "
               "nên đơn giản. Nếu tỷ lệ hỏng không đổi thì:"))
    b.append(eq(E3, "19-3"))
    b.append(p("Với giả định đó, có thể chứng minh rằng:"))
    b.append(eq(E4, "19-4"))
    b.append(eq(E5, "19-5"))
    b.append(eq(E6, "19-6"))
    b.append(fig(3, FA.fig_f193()))
    b.append(p("Hình 19-3 cho thấy các hàm độ tin cậy và độ không tin cậy với "
               "tỷ lệ hỏng không đổi là 0,001 lần hỏng mỗi giờ. Lưu ý đồ thị "
               "độ tin cậy trông giống Hình 19-2, vốn cho thấy xác suất vận "
               "hành thành công khi xác suất thành công trong một giờ là "
               "0,999. Có thể chứng minh rằng xác suất thành công không đổi "
               "tương đương với phân bố xác suất thành công dạng hàm mũ theo "
               "khoảng thời gian vận hành."))

    b.append(h4("19.3 Các xấp xỉ hữu ích", "19.3 Useful Approximations"))
    b.append(p("Về mặt toán học, có thể chứng minh một số hàm được xấp xỉ "
               "bằng một chuỗi các hàm khác. Với mọi giá trị của x, ta có:"))
    b.append(eq(E7, "19-7"))
    b.append(p("Với giá trị x đủ nhỏ, hàm mũ có thể được xấp xỉ bằng"))
    b.append(eq(W1))
    b.append(p("Thay –λt vào x"))
    b.append(eq(W2))
    b.append(p("Dòng in giữ số mũ dương dù phép thay thế vừa nêu dùng –λt; "
               "sự không nhất quán của nguyên bản được giữ nguyên tại đây. "
               "Như vậy, có một phép xấp xỉ cho độ không tin cậy khi λt đủ "
               "nhỏ:"))
    b.append(eq(E8, "19-8"))
    b.append(p("Cần nhớ đây chỉ là phép xấp xỉ, không phải phương trình cơ "
               "bản. Thường ký hiệu độ không tin cậy là PF (xác suất hỏng) "
               "và phương trình được viết là"))
    b.append(eq(E9, "19-9"))

    b.append(h4("19.4 Đo lường vận hành thành công—Hệ thống có thể sửa chữa",
                "19.4 Measurements of Successful Operation—Repairable Systems"))
    b.append(p("Phép đo “độ tin cậy” đòi hỏi một hệ thống phải vận hành thành "
               "công trong một khoảng thời gian. Dù xác suất này là một ước "
               "tính có giá trị cho những tình huống không thể sửa chữa hệ "
               "thống trong một nhiệm vụ, vẫn cần một cái gì đó khác cho một "
               "hệ thống điều khiển quy trình công nghiệp, nơi có thể sửa "
               "chữa—thường là khi quy trình vẫn đang vận hành."))
    b.append(p("Thời gian trung bình đến phục hồi (MTTR)—MTTR là “giá trị kỳ "
               "vọng” của biến ngẫu nhiên “thời gian phục hồi” (hay thời "
               "gian sửa chữa). Định nghĩa gồm cả thời gian cần để phát hiện "
               "hỏng đã xảy ra lẫn thời gian cần để sửa chữa sau khi hỏng "
               "được phát hiện và xác định. Giống như MTTF, MTTR là một giá "
               "trị trung bình. MTTR là thời gian trung bình cần để chuyển "
               "từ vận hành không thành công sang vận hành thành công."))
    b.append(p("Trước đây, từ viết tắt MTTR mang nghĩa “Mean Time To Repair” "
               "(thời gian trung bình đến sửa chữa). Thuật ngữ được đổi trong "
               "IEC 61508 vì sự nhầm lẫn về nội dung được tính vào. Một số "
               "người cho rằng “Mean Time To Repair” chỉ gồm thời gian sửa "
               "chữa thực tế. Số khác hiểu thuật ngữ này gồm cả thời gian "
               "phát hiện hỏng (thời gian chẩn đoán) lẫn thời gian sửa chữa "
               "thực tế. Thuật ngữ “Mean Dead Time (MDT)” — thời gian chết "
               "trung bình — được dùng phổ biến ở một số nơi trên thế giới "
               "và có cùng nghĩa với Mean Time To Restore."))
    b.append(p("Mean Time To Restore (MTTR) là thuật ngữ được tạo ra để gồm "
               "rõ ràng cả thời gian phát hiện chẩn đoán lẫn thời gian sửa "
               "chữa thực tế. Tất nhiên, khi ước tính MTTR, người ta phải "
               "tính thời gian phát hiện, nhận biết và xác định hỏng, thời "
               "gian tìm kiếm phụ tùng, thời gian đội sửa chữa đến hiện "
               "trường, thời gian sửa chữa thực tế, thời gian ghi chép mọi "
               "hoạt động và thời gian đưa thiết bị trở lại vận hành."))
    b.append(p("Các kỹ sư độ tin cậy thường giả định xác suất sửa chữa là một "
               "hàm phân bố mũ, khi đó “tỷ lệ phục hồi” là hằng số. Theo "
               "quy ước, chữ cái Hy Lạp viết thường mu được dùng để biểu "
               "diễn tỷ lệ phục hồi. Phương trình của tỷ lệ phục hồi là:"))
    b.append(eq(E10, "19-10"))
    b.append(p("Thời gian phục hồi có thể khó ước tính. Điều này đặc biệt "
               "đúng khi liên quan đến các hoạt động định kỳ. Hãy tưởng "
               "tượng tình huống một hỏng trong hệ thống thiết bị an toàn "
               "không được chú ý cho đến khi kiểm tra và thử nghiệm định kỳ "
               "được thực hiện. Hỏng có thể xảy ra ngay trước đợt kiểm tra "
               "và thử nghiệm, khi đó thời gian phát hiện có thể gần bằng "
               "không. Hoặc hỏng có thể xảy ra ngay sau đợt kiểm tra và thử "
               "nghiệm, khi đó thời gian phát hiện có thể lớn bằng cả chu "
               "kỳ kiểm tra."))
    b.append(p("Trong những trường hợp như vậy, tốt hơn hết là mô hình hóa "
               "xác suất sửa chữa như một hàm tuần hoàn, chứ không phải một "
               "hằng số (xem Tài liệu tham khảo 1). Vấn đề này được thảo "
               "luận sau trong mục “Độ không sẵn sàng trung bình với kiểm "
               "tra và thử nghiệm định kỳ.”"))
    b.append(p("Thời gian trung bình giữa các lần hỏng (MTBF)—MTBF được định "
               "nghĩa là khoảng thời gian trung bình của một chu kỳ hỏng/"
               "sửa chữa. Nó gồm thời gian đến hỏng, mọi thời gian cần để "
               "phát hiện hỏng và thời gian sửa chữa thực tế. Điều này ngụ "
               "ý một linh kiện đã hỏng rồi được sửa chữa thành công. Đối "
               "với một linh kiện đơn giản có thể sửa chữa,"))
    b.append(eq(E11, "19-11"))
    b.append(p("Thuật ngữ MTBF cũng có thể gây nhầm lẫn. Vì MTTR thường nhỏ "
               "hơn nhiều so với MTTF, MTBF xấp xỉ bằng MTTF. Thuật ngữ MTBF "
               "thường được thay cho MTTF và áp dụng cho cả hệ thống có thể "
               "sửa chữa lẫn hệ thống không thể sửa chữa."))
    b.append(p("Độ sẵn sàng—Phép đo độ tin cậy chưa đủ hữu ích cho các kỹ sư "
               "cần biết cơ hội trung bình để hệ thống thành công khi có thể "
               "sửa chữa. Cần một thước đo khác về sự thành công của hệ "
               "thống có thể sửa chữa. Đó là “độ sẵn sàng”. Độ sẵn sàng được "
               "định nghĩa là “xác suất để một thiết bị vận hành thành công "
               "tại thời điểm t khi cần và được vận hành trong các giới hạn "
               "quy định.” Không có khoảng thời gian vận hành nào được nêu "
               "trực tiếp. Nếu một hệ thống đang vận hành thành công thì nó "
               "sẵn sàng. Không quan trọng là nó đã từng hỏng và được sửa "
               "chữa, hay đã vận hành liên tục từ lúc khởi động mà không hỏng "
               "lần nào. Độ sẵn sàng là thước đo “thời gian hoạt động” "
               "(uptime) của một hệ thống, đơn vị hoặc mô-đun."))
    b.append(p("Độ sẵn sàng và độ tin cậy là những số đo khác nhau. Độ tin cậy "
               "luôn là hàm của tỷ lệ hỏng và khoảng thời gian vận hành. Độ "
               "sẵn sàng là hàm của tỷ lệ hỏng và tỷ lệ sửa chữa. Dù độ sẵn "
               "sàng tức thời thay đổi trong suốt khoảng thời gian vận hành, "
               "sự thay đổi đó là do tỷ lệ hỏng và tình huống sửa chữa thay "
               "đổi. Thường độ sẵn sàng được tính như một giá trị trung bình "
               "trên một khoảng thời gian vận hành dài. Đây được gọi là “độ "
               "sẵn sàng trạng thái ổn định” (steady state availability)."))
    b.append(p("Ở một số hệ thống, đặc biệt là hệ thống thiết bị an toàn "
               "(SIS), tình huống sửa chữa không phải là hằng số. Trong hệ "
               "thống thiết bị an toàn, hỏng được phát hiện và sửa chữa trong "
               "đợt kiểm tra và thử nghiệm định kỳ. Với những hệ thống này, "
               "độ sẵn sàng trạng thái ổn định KHÔNG phải là thước đo tốt về "
               "sự thành công của hệ thống. Thay vào đó, độ sẵn sàng trung "
               "bình được tính cho khoảng thời gian vận hành giữa các lần "
               "kiểm tra. [Lưu ý: Đây không phải là cùng một phép đo với độ "
               "sẵn sàng trạng thái ổn định.]"))
    b.append(p("Độ không sẵn sàng—Thước đo về hỏng được dùng chủ yếu cho các "
               "hệ thống có thể sửa chữa. Nó được định nghĩa là “xác suất để "
               "một thiết bị không vận hành thành công (bị hỏng) tại thời "
               "điểm t.” Có thể tính các số đo khác nhau, gồm độ không sẵn "
               "sàng trạng thái ổn định và độ không sẵn sàng trung bình trên "
               "một khoảng thời gian vận hành. Độ không sẵn sàng là phần bù "
               "một của độ sẵn sàng (one's complement); do đó,"))
    b.append(eq(E12, "19-12"))
    b.append(p("Độ sẵn sàng trạng thái ổn định—Theo truyền thống, các kỹ sư độ "
               "tin cậy giả định tỷ lệ sửa chữa không đổi. Khi làm vậy, các "
               "mô hình xác suất có thể được giải để tìm xác suất thành công "
               "trung bình hay “trạng thái ổn định”. Số đo này có thể hữu "
               "ích, nhưng chỉ có ý nghĩa với những khoảng thời gian dài."))
    b.append(p("Hình 19-4 cho thấy mô hình xác suất Markov của một linh kiện "
               "đơn lẻ với một chế độ hỏng duy nhất. Mô hình này có thể được "
               "giải để tìm độ sẵn sàng và độ không sẵn sàng trạng thái ổn "
               "định:"))
    b.append(fig(4, FA.fig_f194()))
    b.append(eq(E13, "19-13"))
    b.append(eq(E14, "19-14"))
    b.append(p("Khi mô hình Markov trong Hình 19-4 được giải để tìm độ sẵn "
               "sàng như một hàm của khoảng thời gian vận hành, kết quả được "
               "cho trong Hình 19-5, gắn nhãn A(t). Có thể thấy độ sẵn sàng "
               "đạt “trạng thái ổn định” sau một khoảng thời gian nào đó."))
    b.append(fig(5, FB.fig_f195()))
    b.append(p("Hình 19-6 biểu diễn độ không sẵn sàng so với độ không tin cậy. "
               "Các đồ thị này là phần bù của những đồ thị trong Hình 19-5."))
    b.append(fig(6, FB.fig_f196()))

    b.append(h4("19.5 Độ không sẵn sàng trung bình với kiểm tra và thử nghiệm định kỳ",
                "19.5 Average Unavailability with Periodic Inspection and Test"))
    b.append(p("Trong các ứng dụng hệ thống thiết bị an toàn yêu cầu thấp "
               "(low demand), tỷ lệ phục hồi KHÔNG phải là hằng số. Với "
               "những hỏng không được phát hiện cho đến khi kiểm tra và thử "
               "nghiệm định kỳ, tỷ lệ phục hồi bằng không cho đến thời điểm "
               "thử nghiệm. Nếu phát hiện hệ thống vẫn vận hành thành công, "
               "xác suất hỏng được đặt về không. Nếu phát hiện hệ thống bị "
               "hỏng, nó được sửa chữa. Trong cả hai trường hợp, tỷ lệ phục "
               "hồi rất cao trong một thời gian ngắn. Bà Julia V. Bukowski "
               "đã mô tả tình huống này và đề xuất mô hình hóa việc sửa chữa "
               "như một hàm xung tuần hoàn (periodic impulse function) (xem "
               "Tài liệu tham khảo 1)."))
    b.append(p("Hình 19-7 cho thấy đồ thị xác suất hỏng trong tình huống này. "
               "Có thể so sánh nó với độ không sẵn sàng được tính bằng mô "
               "hình tỷ lệ phục hồi không đổi như một hàm của thời gian vận "
               "hành. Với mô hình phục hồi không đổi, độ không sẵn sàng đạt "
               "một giá trị trạng thái ổn định. Giá trị này rõ ràng khác với "
               "kết quả thu được khi lấy trung bình độ không sẵn sàng tính "
               "theo chu kỳ phục hồi định kỳ."))
    b.append(fig(7, FB.fig_f197()))
    b.append(p("Người ta thường giả định kiểm tra và thử nghiệm định kỳ sẽ "
               "phát hiện mọi linh kiện đã hỏng và hệ thống được đổi mới về "
               "tình trạng hoàn hảo. Vì vậy, hàm độ không tin cậy phù hợp với "
               "bài toán này. Người ta dùng thời gian nhiệm vụ bằng với thời "
               "gian giữa các lần kiểm tra và thử nghiệm định kỳ. Trong ứng "
               "dụng hệ thống thiết bị an toàn, mục tiêu là tìm một mô hình "
               "cho xác suất hệ thống hỏng khi một điều kiện nguy hiểm xảy "
               "ra. Điều kiện nguy hiểm đó được gọi là một “yêu cầu tác động” "
               "(demand)."))
    b.append(p("Mục tiêu của chúng ta, vì thế, là tính xác suất hỏng theo "
               "yêu cầu. Nếu hệ thống vận hành trong môi trường mà các yêu "
               "cầu tác động rất hiếm (ví dụ, mười năm một lần) và độc lập "
               "với các thử nghiệm chứng minh của hệ thống, thì trung bình "
               "của hàm độ không tin cậy sẽ cho xác suất hỏng trung bình. "
               "Theo định nghĩa, đây là một “hàm độ không sẵn sàng” vì sửa "
               "chữa được cho phép. [Lưu ý: Kỹ thuật lấy trung bình này "
               "không đúng khi các yêu cầu tác động thường xuyên hơn. Khi "
               "đó cần các kỹ thuật mô hình hóa đặc biệt.]"))
    b.append(p("Làm ví dụ, xét hàm độ không tin cậy của một linh kiện đơn "
               "được cho trong Phương trình 19-5. Hàm này có thể được xấp "
               "xỉ như đã trình bày với Phương trình 19-8. Giá trị trung "
               "bình thu được bằng cách dùng phương trình giá trị kỳ vọng,"))
    b.append(eq(E15, "19-15"))
    b.append(p("với kết quả là một phương trình xấp xỉ"))
    b.append(eq(E16, "19-16"))
    b.append(p("Đối với một linh kiện đơn (không dự phòng) hoặc một hệ thống "
               "một kênh, phép xấp xỉ được biểu diễn trong Hình 19-8. Lưu ý "
               "phép xấp xỉ mang tính bảo thủ và cho một giá trị bi quan."))
    b.append(fig(8, FB.fig_f198()))

    b.append(h4("19.6 Phục hồi định kỳ và thử nghiệm không hoàn hảo",
                "19.6 Periodic Restoration and Imperfect Testing"))
    b.append(p("Giả định rằng quá trình kiểm tra và thử nghiệm sẽ phát hiện "
               "mọi hỏng là rất không thực tế. Trong trường hợp xấu nhất, "
               "giả định không thực hiện thử nghiệm. Khi đó thời gian nhiệm "
               "vụ là gì? Nếu thiết bị được dùng trong suốt vòng đời của một "
               "cơ sở công nghiệp, thì thời gian nhiệm vụ chính là vòng đời "
               "nhà máy. Xác suất hỏng sẽ được mô hình hóa bằng hàm độ không "
               "tin cậy với vòng đời nhà máy làm khoảng thời gian."))
    b.append(p("Nếu thiết bị chỉ được yêu cầu vận hành theo yêu cầu tác động, "
               "và yêu cầu tác động đó độc lập với hỏng của hệ thống, thì "
               "có thể lấy trung bình hàm độ không tin cậy như đã trình bày "
               "trong mục trước. Dạng tổng quát của giá trị trung bình đó là"))
    b.append(eq(W3))
    b.append(p("Khi chỉ một số hỏng được phát hiện trong kiểm tra và thử "
               "nghiệm định kỳ, xác suất hỏng trung bình được tính bằng một "
               "phương trình kết hợp hai loại hỏng—những hỏng được thử "
               "nghiệm phát hiện và những hỏng không được thử nghiệm phát "
               "hiện. Phải ước tính tỷ lệ phần trăm hỏng được thử nghiệm "
               "phát hiện để thực hiện sự tách này. Phương trình là:"))
    b.append(eq(E17, "19-17"))
    b.append(p("trong đó λ = tỷ lệ hỏng, C<sub>PT</sub> = tỷ lệ phần trăm hỏng "
               "được thử nghiệm chứng minh phát hiện, T<sub>I</sub> = khoảng "
               "thời gian thử nghiệm định kỳ và L<sub>T</sub> = tuổi thọ của "
               "thiết bị quy trình."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("19.1 Introduction", "19.1 Introduction"))
    b.append(p("There are a number of common metrics used within the field of "
               "reliability engineering. The primary ones include reliability, "
               "unreliability, availability, unavailability, and mean time to "
               "failure (MTTF)."))
    b.append(p("When different failure modes are considered—as they are when "
               "doing safety integrated functions (SIF) verification—then new "
               "metrics are needed. These include probability of failing "
               "safely (PFS), probability of failure on demand (PFD), "
               "probability of failure on demand average (PFDavg), mean-time-"
               "to-failure spurious (MTTFS), and mean time to dangerous "
               "failure (MTTFD)."))

    b.append(h4("19.2 Measurements of Successful Operation – No Repair",
                "19.2 Measurements of Successful Operation – No Repair"))
    b.append(p("Probability of Success—This is often defined as the probability "
               "that a system will perform its intended function, when needed, "
               "and when operated within its specified limits. The phrase at "
               "the end of the last sentence tells the user of the equipment "
               "that the published failure rates only apply when the system "
               "is not abused or otherwise operated outside its specified "
               "limits."))
    b.append(p("Using the rules of reliability engineering, one can calculate "
               "probability of successful operation for a particular set of "
               "circumstances. Depending on the circumstances, that probability "
               "is called “reliability” or “availability” (or, on occasion, "
               "some other name)."))
    b.append(p("Reliability—a measure of successful operation for a specified "
               "interval of time. Reliability, R(t), is defined as “the "
               "probability that a system will perform its intended function "
               "when required to do so if operated within its specified limits "
               "for a specified operating time interval.” The definition "
               "includes five important aspects:"))
    b.append(ol([
        "The system's “intended function” must be known.",
        "“When the system is required to function” must be judged.",
        "“Satisfactory performance” must be determined.",
        "The “specified design limits” must be known.",
        "An operating time interval is specified.",
    ]))
    b.append(p("Consider a newly manufactured and successfully tested "
               "component. It operates properly when put into service (T = 0). "
               "As the operating time interval (T) increases, it becomes less "
               "likely that the component will remain successful. Since the "
               "component will eventually fail, the probability of success "
               "for an infinite time interval is zero. Thus, all reliability "
               "functions start at a probability of one and decrease to a "
               "probability of zero (Figure 19-1)."))
    b.append(fig(1, FA.fig_f191()))
    b.append(p("Reliability is a function of the operating time interval. A "
               "statement such as “system reliability is 0.95\" is meaningless "
               "because the time interval is not known. The statement “The "
               "reliability equals 0.98 for a mission time of one hundred "
               "hours” makes perfect sense."))
    b.append(p("A reliability function can be derived directly from probability "
               "theory. Assume the probability of successful operation for a "
               "one-hour time interval is 0.999. What is the probability of "
               "successful operation for a two-hour time interval? The system "
               "will be successful only if it is successful for both the "
               "first hour and the second hour. Therefore the two hour "
               "probability of success equals:"))
    b.append(eq(E1, "19-1"))
    b.append(p("The analysis can be continued for longer time intervals. For "
               "each time interval the probability can be calculated by the "
               "equation:"))
    b.append(eq(E2, "19-2"))
    b.append(fig(2, FA.fig_f192()))
    b.append(p("Figure 19-2 shows a plot of probability versus operating time "
               "using this equation. The plot is a reliability function. "
               "Reliability is a metric originally developed to determine "
               "probability of successful operation for a specific “mission "
               "time.” For example: if a flight time is 10 hours, a logical "
               "question is, “What is the probability of successful operation "
               "for the entire flight?” The answer would be the Reliability "
               "for the 10 hours duration. It is generally a measurement "
               "applicable to situations where online repair is not possible, "
               "like an unmanned space flight or an airborne aircraft."))
    b.append(p("Unreliability is the complement of reliability. It is defined "
               "as the probability of failure during a specific mission time."))
    b.append(p("Mean Time To Failure (MTTF)—One of the most widely used "
               "reliability parameters is the MTTF. It has been formally "
               "defined as the “expected value” of the random variable Time "
               "To Fail, T. Unfortunately, the metric has evolved into a "
               "confusing number. MTTF has been misused and misunderstood. "
               "It has been misinterpreted as “guaranteed minimum life.”"))
    b.append(p("Formulas for MTTF are derived and often used for products "
               "during the useful life period. This method excludes wearout "
               "failures. Ask an experienced plant engineer “What is the MTTF "
               "of a pressure transmitter?” This engineer would likely "
               "include wearout and might answer “35 years.” Then the engineer "
               "would look at the specified MTTF of 300 years and think that "
               "the person who calculated that number should come out and "
               "stay with him for a few years and see the real world. "
               "Generally, the term MTTF is being defined during the useful "
               "life of a device. “End of life” failures are generally not "
               "included in the number."))
    b.append(p("Constant Failure Rate—When a constant failure rate is assumed "
               "(which is valid during the useful life of a device) then the "
               "relationship between reliability, unreliability, and MTTF are "
               "straightforward. If the failure rate is constant then:"))
    b.append(eq(E3, "19-3"))
    b.append(p("For that assumption it can be shown that:"))
    b.append(eq(E4, "19-4"))
    b.append(eq(E5, "19-5"))
    b.append(eq(E6, "19-6"))
    b.append(fig(3, FA.fig_f193()))
    b.append(p("Figure 19-3 shows the reliability and unreliability functions "
               "for a constant failure rate of 0.001 failures per hour. Note "
               "the plot for reliability looks the same as Figure 19-2, which "
               "shows the probability of successful operation given a "
               "probability of success for one hour of 0.999. It can be shown "
               "that a constant probability of success is equivalent to an "
               "exponential probability of success distribution as a function "
               "of operating time interval."))

    b.append(h4("19.3 Useful Approximations", "19.3 Useful Approximations"))
    b.append(p("Mathematically, it can be shown certain functions can be "
               "approximated by a series of other functions. For all values "
               "of x, it can be shown that"))
    b.append(eq(E7, "19-7"))
    b.append(p("For a sufficiently small value of x, the exponential can be "
               "approximated with"))
    b.append(eq(W1))
    b.append(p("Substituting –λt for x"))
    b.append(eq(W2))
    b.append(p("The printed line retains a positive exponent even though the "
               "substitution just described uses –λt; the inconsistency is "
               "preserved verbatim here. Thus, there is an approximation for "
               "unreliability when λt is sufficiently small:"))
    b.append(eq(E8, "19-8"))
    b.append(p("Remember, this is only an approximation and not a fundamental "
               "equation. Often the notation for unreliability is PF "
               "(probability of failure) and the equation is shown as"))
    b.append(eq(E9, "19-9"))

    b.append(h4("19.4 Measurements of Successful Operation—Repairable Systems",
                "19.4 Measurements of Successful Operation—Repairable Systems"))
    b.append(p("The measurement “reliability” requires that a system be "
               "successful for an interval of time. While this probability is "
               "a valuable estimate for situations where a system cannot be "
               "repaired during a mission, something different is needed for "
               "an industrial process control system where repairs can be "
               "made—often with the process operating."))
    b.append(p("Mean Time To Restore (MTTR)—MTTR is the “expected value” of "
               "the random variable “restore time” (or time to repair). The "
               "definition includes the time required to detect that a "
               "failure has occurred as well as the time required to make a "
               "repair once the failure has been detected and identified. "
               "Like MTTF, MTTR is an average value. MTTR is the average time "
               "required to move from unsuccessful operation to successful "
               "operation."))
    b.append(p("In the past, the acronym MTTR stood for “Mean Time To Repair.” "
               "The term was changed in IEC 61508 because of confusion as to "
               "what was included. Some thought that “Mean Time To Repair” "
               "included only actual repair time. Others interpreted the term "
               "to include both time to detect a failure (diagnostic time) and "
               "actual repair time. The term “Mean Dead Time (MDT)” is "
               "commonly used in some parts of the world and means the same "
               "as Mean Time To Restore."))
    b.append(p("Mean Time To Restore (MTTR) is a term created to clearly "
               "include both diagnostic detection time and actual repair "
               "time. Of course, when actually estimating MTTR, one must "
               "include time to detect, recognize and identify the failure, "
               "time to obtain spare parts, time for repair team personnel to "
               "respond, actual time to do the repair, time to document all "
               "activities and time to get the equipment back in operation."))
    b.append(p("Reliability engineers often make the assumption that the "
               "probability of repair is an exponentially distributed "
               "function, in which case the “restore rate” is a constant. The "
               "lower case Greek letter mu is used to represent restore rate "
               "by convention. The equation for restore rate is:"))
    b.append(eq(E10, "19-10"))
    b.append(p("Restore times can be difficult to estimate. This is especially "
               "true when periodic activities are involved. Imagine the "
               "situation where a failure in the safety instrumented system "
               "is not noticed until a periodic inspection and test is done. "
               "The failure may occur right before the inspection and test, "
               "in which case the detection time might be near zero. Or it "
               "may occur right after the inspection and test, in which case "
               "the detection time may get as large as the inspection period."))
    b.append(p("In such cases, it is probably best to model repair probability "
               "as a periodic function, not as a constant (see Ref. 1). This "
               "is discussed later in the section “Average Unavailability "
               "with Periodic Inspection and Test.”"))
    b.append(p("Mean Time Between Failures (MTBF)—MTBF is defined as the "
               "average time period of a failure/repair cycle. It includes "
               "time to failure, any time required to detect the failure and "
               "actual repair time. This implies that a component has failed "
               "and then has been successfully repaired. For a simple "
               "repairable component,"))
    b.append(eq(E11, "19-11"))
    b.append(p("The MTBF term can also be confusing. Since MTTR is usually "
               "much smaller than MTTF, MTBF is approximately equal to MTTF. "
               "The term MTBF is often substituted for MTTF and applies to "
               "both repairable systems and non-repairable systems."))
    b.append(p("Availability—The reliability measurement was not sufficiently "
               "useful for engineers who needed to know the average chance of "
               "success of a system when repairs are possible. Another measure "
               "of system success for repairable systems was needed. That "
               "metric is “availability.” Availability is defined as “the "
               "probability that a device is successful at time t when needed "
               "and operated within specified limits.” No operating time "
               "interval is directly involved. If a system is operating "
               "successfully, it is available. It does not matter whether it "
               "has failed in the past and has been repaired or has been "
               "operating continuously from startup without any failures. "
               "Availability is a measure of “uptime” in a system, unit, or "
               "module."))
    b.append(p("Availability and reliability are different metrics. Reliability "
               "is always a function of failure rates and operating time "
               "interval. Availability is a function of failure rates and "
               "repair rates. While instantaneous availability will vary "
               "during the operating time interval, this is due to changes in "
               "failure probabilities and repair situations. Often "
               "availability is calculated as an average over a long "
               "operating time interval. This is referred to as “steady state "
               "availability.”"))
    b.append(p("In some systems, especially safety instrumented systems (SIS), "
               "the repair situation is not constant. In safety instrumented "
               "systems the situation occurs when failures are discovered and "
               "repaired during a periodic inspection and test. For these "
               "systems, steady state availability is NOT a good measure of "
               "system success. Instead, average availability is calculated "
               "for the operating time interval between inspections. [Note: "
               "This is not the same measurement as steady state "
               "availability.]"))
    b.append(p("Unavailability—A measure of failure that is used primarily "
               "for repairable systems. It is defined as “the probability "
               "that a device is not successful (is failed) at time t.” "
               "Different metrics can be calculated including steady state "
               "unavailability and average unavailability over an operating "
               "time interval. Unavailability is the one's complement of "
               "availability; therefore,"))
    b.append(eq(E12, "19-12"))
    b.append(p("Steady State Availability—Traditionally, reliability engineers "
               "have assumed a constant repair rate. When this is done, "
               "probability models can be solved for “steady state” or "
               "average probability of successful operation. The metric can "
               "be useful, but it has relevance only for long intervals of "
               "time."))
    b.append(p("Figure 19-4 shows a Markov probability model of a single "
               "component with a single failure mode. This model can be "
               "solved for steady state availability and steady state "
               "unavailability:"))
    b.append(fig(4, FA.fig_f194()))
    b.append(eq(E13, "19-13"))
    b.append(eq(E14, "19-14"))
    b.append(p("When the Markov model of Figure 19-4 is solved for availability "
               "as a function of operating time interval, the result is shown "
               "in Figure 19-5 labeled A(t). It can be seen that the "
               "availability reaches a “steady state” after some period of "
               "time."))
    b.append(fig(5, FB.fig_f195()))
    b.append(p("Figure 19-6 shows a plot of Unavailability versus "
               "Unreliability. These plots are complementary to those shown "
               "in Figure 19-5."))
    b.append(fig(6, FB.fig_f196()))

    b.append(h4("19.5 Average Unavailability with Periodic Inspection and Test",
                "19.5 Average Unavailability with Periodic Inspection and Test"))
    b.append(p("In low demand safety instrumented system applications, the "
               "restore rate is NOT constant. For failures not detected until "
               "a periodic inspection and test, the restore rate is zero until "
               "the time of the test. If it is discovered the system is "
               "operating successfully, then the probability of failure is "
               "set to zero. If it is discovered the system has a failure, it "
               "is repaired. In both cases the restore rate is high for a "
               "brief period of time. Dr. Julia V. Bukowski has described this "
               "situation and proposed modeling repair as a periodic impulse "
               "function (Ref. 1)."))
    b.append(p("Figure 19-7 shows a plot of probability of failure in this "
               "situation. This can be compared with unavailability calculated "
               "with the constant restore rate model as a function of "
               "operating time. With the constant restore model, the "
               "unavailability reaches a steady state value. This value is "
               "clearly different than the result that would be obtained by "
               "averaging the unavailability calculated using a periodic "
               "restore period."))
    b.append(fig(7, FB.fig_f197()))
    b.append(p("It is often assumed that periodic inspection and test will "
               "detect all failed components, and the system will be renewed "
               "to perfect condition. Therefore, the unreliability function "
               "is suitable for the problem. A mission time equal to the time "
               "between periodic inspection and test is used. In safety "
               "instrumented system applications, the objective is to find a "
               "model for the probability that a system will fail when a "
               "dangerous condition occurs. This dangerous condition is "
               "called a “demand.”"))
    b.append(p("Our objective, then, is to calculate the probability of failure "
               "on demand. If the system is operating in an environment where "
               "demands are infrequent (for example, once per 10 years) and "
               "independent from system proof tests; then an average of the "
               "unreliability function will provide the average probability "
               "of failure. This by definition is an “unavailability function” "
               "since repair is allowed. [Note: This averaging technique is "
               "not valid when demands are more frequent. Special modeling "
               "techniques are needed in that case.]"))
    b.append(p("As an example, consider the single component unreliability "
               "function given in Equation 19-5. This can be approximated as "
               "explained previously with Equation 19-8. The average can be "
               "obtained by using the expected value equation,"))
    b.append(eq(E15, "19-15"))
    b.append(p("with the result being an approximation equation"))
    b.append(eq(E16, "19-16"))
    b.append(p("For a single component (non-redundant) or a single channel "
               "system; the approximation is shown in Figure 19-8. Note that "
               "the approximation is conservative and supplies a pessimistic "
               "value."))
    b.append(fig(8, FB.fig_f198()))

    b.append(h4("19.6 Periodic Restoration and Imperfect Testing",
                "19.6 Periodic Restoration and Imperfect Testing"))
    b.append(p("It is quite unrealistic to assume that inspection and testing "
               "processes will detect all failures. In the worst case, assume "
               "that testing is not done. In that situation what is the "
               "mission time? If the equipment is used for the life of an "
               "industrial facility then plant life is the mission time. "
               "Probability of failure would be modeled with the "
               "unreliability function using the plant life as the time "
               "interval."))
    b.append(p("If the equipment is required to operate only on demand, and "
               "the demand is independent of system failure, then the "
               "unreliability function can be averaged as explained in the "
               "preceding section. The general form of that average is"))
    b.append(eq(W3))
    b.append(p("When only some failures are detected during the periodic "
               "inspection and test, then the average probability of failure "
               "can be calculated using an equation that combines the two "
               "types of failures—those detected by the test and those "
               "undetected by the test. One must estimate the percentage of "
               "failures detected by the test to make this split. The "
               "equation would be:"))
    b.append(eq(E17, "19-17"))
    b.append(p("where λ = the failure rate, C<sub>PT</sub> = the percentage of "
               "failures detected by the proof test, T<sub>I</sub> = the "
               "periodic test interval, and L<sub>T</sub> = lifetime of the "
               "process unit."))

    return "".join(b)
