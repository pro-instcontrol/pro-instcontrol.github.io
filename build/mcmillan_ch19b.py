# -*- coding: utf-8 -*-
"""Bilingual study reader — McMillan, *Electrical Installations in Hazardous
Areas*, Chapter 19, printed pp. 545-551 (PDF 566-572): module B.

Continuation of 19.4.1, sections 19.4.2-19.4.4, 19.5 and 19.5.1 items 1-2.
The source PDF is never republished; the four figures are vector redrawings
supplied by mcmillanfig19.
"""
from mcmillan_common import h3, h4, p, note, fig, eq
import mcmillanfig19 as F


def body_vi():
    b = []

    # ---- printed p.545: continuation of 19.4.1 from printed p.544
    b.append(note("<b>Tiếp nối giữa các trang in 544–545.</b> Đoạn văn mở đầu "
                  "ở trang in 544 (mô-đun A) tiếp tục tại đây bằng cụm 'cùng "
                  "với hệ thống ống dẫn đầu vào và ống dẫn xả của nó có tổng "
                  "thể tích 5 lít…'. Không có câu nào bị bỏ sót."))
    b.append(p("cùng với hệ thống ống dẫn đầu vào và ống dẫn xả của nó có tổng "
               "thể tích 5 lít thì khó có khả năng tạo ra một vùng nguy hiểm có "
               "bán kính lớn hơn 10cm). Do đó, đường xả có thể nằm trong vùng "
               "nguy hiểm cục bộ vì trong những trường hợp như vậy nó sẽ không "
               "ảnh hưởng đến phân loại vùng, hoặc nằm trong vùng không nguy "
               "hiểm. Nếu nằm trong vùng không nguy hiểm, vị trí của nó phải "
               "sao cho thể tích nhỏ của hỗn hợp khí nổ tạo ra trong quá trình "
               "thổi sạch khó có thể bị bất kỳ thiết bị điện nào đánh lửa, và "
               "điều này thường đạt được bằng cách đặt nó ở vị trí cao (như "
               "cách làm ở các trạm xăng)."))
    b.append(note("<b>Đặc điểm của nguyên bản: '10cm'.</b> Trang in 545 viết "
                  "'10cm' không có dấu cách giữa số và đơn vị. Giữ nguyên theo "
                  "bản in."))
    b.append(p("Đối với các vỏ bọc lớn hơn, chẳng hạn như máy quay lớn và tủ "
               "thiết bị đo, việc sử dụng khí nén có thể tốn kém do lượng khí "
               "thổi sạch cần thiết và, trong những trường hợp như vậy, thường "
               "tốt hơn là sử dụng hệ thống trong đó không khí được đưa vào vỏ "
               "bọc từ một ống dẫn nối với đầu xả của quạt. Cách tiếp cận này "
               "có ưu điểm là, vì khả năng tạo áp của hệ thống cấp áp thấp, nên "
               "khả năng xảy ra áp suất quá mức không chấp nhận được trong vỏ "
               "bọc thấp hơn nhiều."))
    b.append(p("Theo cách tiếp cận này, không khí hút vào quạt phải lấy từ vùng "
               "không nguy hiểm, điều này thường có nghĩa là chiều dài ống dẫn "
               "lớn và, do áp suất thấp liên quan, ống dẫn có đường kính lớn "
               "thường là cần thiết. Điều này tạo ra thể tích ống dẫn lớn hơn "
               "đáng kể so với thể tích vỏ bọc so với trường hợp thường gặp khi "
               "sử dụng khí nén. Trong những hoàn cảnh này, lưu lượng khí thổi "
               "sạch cần thiết để làm sạch vỏ bọc (dựa trên phép tính đã mô tả "
               "ở trên) với thể tích ống dẫn đầu vào thay cho thể tích ống dẫn "
               "đầu vào (sẽ lớn hơn nhiều) và do đó thời gian thổi sạch sẽ kéo "
               "dài đáng kể so với thời gian quy định cho chính vỏ bọc."))
    b.append(p("Khi sử dụng hệ thống do quạt dẫn động, bản thân quạt có thể "
               "được lắp tại đầu vào của vỏ bọc hoặc tại đầu ống dẫn phía vùng "
               "không nguy hiểm. Đầu phía vùng không nguy hiểm là vị trí được "
               "ưu tiên vì điều này bảo đảm toàn bộ ống dẫn ở áp suất cao hơn "
               "khí quyển, ngăn không cho vật liệu dễ cháy từ các vùng nguy "
               "hiểm mà nó đi qua xâm nhập vào. Nếu quạt ở đầu vỏ bọc của ống "
               "dẫn thì ngược lại và ống dẫn sẽ ở áp suất thấp hơn khí quyển. "
               "Trong trường hợp này, tính toàn vẹn của ống dẫn trở nên quan "
               "trọng hơn nhiều và cần có mức bảo đảm cao rằng nó không bị rò "
               "rỉ. Hình 19.1 cho thấy các bố trí điển hình để thổi sạch và "
               "cấp áp cho một vỏ bọc bằng cả khí nén và không khí do quạt cung "
               "cấp. Cần lưu ý rằng áp suất trong vỏ bọc và trong tất cả các "
               "ống dẫn đầu vào và xả không được giảm xuống dưới 50 N/m², được "
               "coi là áp suất tối thiểu cho phép mà dưới mức đó không thể bảo "
               "đảm an toàn."))
    b.append(fig(1, F.fig_f1901()))
    b.append(note("<b>Đặc điểm in ấn: nhãn '< 50 N/m²' tại đầu van trên các "
                  "hình.</b> Các nhãn trong Hình 19.1, 19.2 và 19.3 in '< 50 "
                  "N/m² ở cả hai trạng thái thổi sạch và cấp áp' (Hình 19.3 "
                  "viết '<50 N/m²'), trong khi văn bản ở các trang in 545 và "
                  "550 yêu cầu áp suất không được giảm xuống dưới 50 N/m² và "
                  "phải được duy trì cao hơn 50 N/m². Giữ nguyên dấu '<' như "
                  "bản in; không tự ý sửa thành '>'."))
    b.append(p("Trong trường hợp này, khác với trường hợp xảy ra trong các ống "
               "có đường kính nhỏ được cấp áp cao dùng để cấp áp từ nguồn khí "
               "nén, lưu lượng không khí chảy dọc theo ống dẫn đầu vào phải "
               "được duy trì trong chu kỳ thổi sạch ở mức bảo đảm dòng chảy "
               "rối. Nếu không như vậy, ống dẫn có thể không được quét sạch "
               "hiệu quả. Giới hạn xác định một cách hiệu quả sự bắt đầu của "
               "dòng chảy rối và sự chấm dứt của dòng chảy tia thẳng hoặc dòng "
               "chảy tầy thường được chấp nhận, trong các ống và ống dẫn, là "
               "dòng chảy tạo ra số Reynolds (Rₑ) từ 4000 trở lên. (Số Reynolds "
               "là một yếu tố không thứ nguyên xác định mức độ rối). Điều này "
               "cho phép tính toán vận tốc dòng chảy cần thiết từ phương trình "
               "sau:"))
    b.append(eq("v = (R<sub>e</sub> × δ)/(d × σ)    m/s<br>"
                "trong đó    v = vận tốc không khí                                       m/s<br>"
                "         R<sub>e</sub> = số Reynolds                                     –<br>"
                "         δ = độ nhớt tuyệt đối                               Ns/m²<br>"
                "         d = đường kính ống dẫn                                    m<br>"
                "         σ = mật độ                                          kg/m³"))
    b.append(note("<b>Đặc điểm của nguyên bản: 'reynolds' viết thường và các "
                  "ký hiệu trong phương trình.</b> Trang in 545 viết 'reynolds "
                  "number (Rₑ)' với chữ 'r' thường. Phương trình ở trang in 546 "
                  "in Rₑ (R có chỉ số dưới e), δ và σ; lớp văn bản OCR đã đọc "
                  "nhầm thành '%', 'S' và 'a'. Giữ nguyên cách viết thường và "
                  "các ký hiệu Hy Lạp như bản in."))
    b.append(p("Với các máy quay bên trong vỏ bọc được cấp áp, thường có sự "
               "tuần hoàn không khí để làm mát do quạt của động cơ tạo ra. Áp "
               "suất đầu vào của quạt này đôi khi có thể thấp hơn áp suất khí "
               "quyển nhưng trong những hoàn cảnh như vậy, vỏ bọc phải được bố "
               "trí sao cho đầu vào của quạt không làm áp suất tại các thành "
               "bên trong của vỏ bọc giảm xuống dưới 50 N/m² cần thiết để cấp "
               "áp (xem Hình 19.2)."))
    b.append(fig(2, F.fig_f1902()))

    # ---- printed pp.546-548: 19.4.2
    b.append(h4("19.4.2 Cấp áp với bù rò rỉ bằng khí trơ",
                "19.4.2 Pressurization with leakage compensation using inert gas"))
    b.append(p("Khí trơ có thể được dùng trong mọi tình huống mà cấp áp với bù "
               "rò rỉ bằng không khí là có thể. Ngoài ra, nó có thể được dùng "
               "trong các vỏ bọc mà ở đó có thể xảy ra sự phát thải bên trong "
               "vật liệu dễ cháy, với điều kiện là bất kỳ sự phát thải nào cũng "
               "chỉ xảy ra trong hoàn cảnh bất thường (ví dụ, không phải là sự "
               "phát thải cố ý xảy ra trong quá trình hoạt động bình thường của "
               "thiết bị). Bản thân sự phát thải không được chứa nhiều hơn 2 "
               "phần trăm ô xy theo thể tích trong khí hoặc hơi có mặt tại điểm "
               "phát thải, và lượng vật liệu được phát thải có thể được kiểm "
               "soát sao cho có thể coi là một 'sự phát thải hạn chế' (một sự "
               "phát thải khí hoặc hơi dễ cháy có thể định lượng được – xem "
               "BS/EN 60079). Điều này có nghĩa là vật liệu dễ cháy bên trong "
               "vật chứa mà từ đó xảy ra sự phát thải sẽ ở dạng khí hoặc hơi và "
               "cho phép tính toán tốc độ rò của khí hoặc hơi. Điều này sẽ không "
               "thể thực hiện được trong trường hợp phát thải chất lỏng do vấn "
               "đề xác định tốc độ bay hơi từ chất lỏng."))
    b.append(p("Không thể dùng cấp áp với bù rò rỉ bằng khí trơ khi sự phát "
               "thải vật liệu dễ cháy bên trong vỏ bọc là một phần chức năng "
               "bình thường của thiết bị được bao bọc và/hoặc không bị giới "
               "hạn rõ ràng sao cho lưu lượng của nó không thể xác định được, "
               "làm cho sự phát thải trở thành một 'sự phát thải không hạn "
               "chế' (một sự phát thải mà tốc độ phát thải không thể dễ dàng "
               "xác định – xem BS/EN 60079). Những tình huống như vậy thường "
               "xảy ra khi sự phát thải là chất lỏng, vì lượng hơi phát thải "
               "khi đó liên quan đến tốc độ bay hơi và khó xác định hơn. Cũng "
               "không được phép khi nồng độ ô xy trong khí hoặc hơi phát thải "
               "vượt quá 2 phần trăm theo thể tích, và trong những trường hợp "
               "như vậy nên dùng cấp áp với dòng chảy liên tục của khí bảo vệ "
               "(xem các Mục 19.3.3 và 19.3.4)."))
    b.append(p("Ngoài ra, cấp áp với bù rò rỉ không được phép (khi có thể có "
               "bất kỳ sự phát thải bên trong nào của vật liệu dễ cháy đến mức "
               "không ổn định có khả năng phản ứng tỏa nhiệt) khi có rất ít hoặc "
               "không có ô xy. Điển hình cho nhóm vật liệu sau là axetilen, "
               "chứa liên kết hóa học rất không ổn định trong phân tử của nó và "
               "có thể thực sự phát nổ khi không có ô xy."))
    b.append(p("Không được chấp nhận sự tích tụ chất lỏng trong vỏ bọc và cần "
               "cung cấp các phương tiện thoát nước phù hợp để loại bỏ chất "
               "lỏng khỏi vỏ bọc và xử lý nó bằng một cống được bảo vệ, một "
               "bình chứa dạng 'blow egg', hoặc một thiết bị tương tự."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'blow egg'.</b> Trang in 548 dùng "
                  "thuật ngữ bất thường 'blow egg' (một dạng bình chứa/thu hồi) "
                  "cho cơ sở xử lý chất lỏng. Giữ nguyên như bản in."))
    b.append(p("Trong một số trường hợp, sự phát thải chất lỏng sẽ chứa ô xy "
               "hòa tan, điều này có thể được xem là một yếu tố phức tạp. Khi "
               "điều này xảy ra, vấn đề duy nhất có thể là lượng ô xy có thể "
               "được giải phóng tại điểm phát thải do sự bay hơi ngay lập tức "
               "của chất lỏng dễ cháy (ví dụ bằng cách giảm áp đáng kể khi phát "
               "thải). Lượng này cũng phải nhỏ hơn 2 phần trăm của pha khí."))
    b.append(p("Khi khí trơ được dùng làm môi trường cấp áp, nó được xử lý "
               "hoàn toàn như trường hợp dùng không khí, ở chỗ việc thổi sạch "
               "trước khi cấp áp phải đủ để làm sạch toàn bộ bầu không khí hiện "
               "có cả trong vỏ bọc và trong bất kỳ ống dẫn nào ngay từ đầu. "
               "Điều này có nghĩa là nó phải tạo ra ít nhất năm lần thay đổi "
               "khí ở cả hai nơi và cũng phải đáp ứng các yêu cầu về lưu lượng "
               "và thể tích/thời gian quy định trong bất kỳ tài liệu chứng "
               "nhận/phê duyệt nào."))

    # ---- printed pp.548-550: 19.4.3
    b.append(h4("19.4.3 Cấp áp với pha loãng liên tục bằng không khí",
                "19.4.3 Pressurization with continuous dilution using air"))
    b.append(p("Theo cách tiếp cận này, một dòng không khí liên tục được cho "
               "chảy qua vỏ bọc sau khi thổi sạch. Việc thổi sạch để loại bỏ "
               "bất kỳ bầu khí nổ nào hiện có ban đầu bên trong vỏ bọc có thể "
               "ở lưu lượng cao hơn dòng không khí liên tục sau đó, hoặc có thể "
               "giống như vậy, quyết định được đưa ra trên cơ sở kinh tế với "
               "điều kiện là dòng chảy đủ để pha loãng bất kỳ sự phát thải bên "
               "trong nào đến mức yêu cầu (xem Hình 19.3). Không khí dùng để "
               "thổi sạch và dòng chảy liên tục sau đó có thể lấy từ nguồn khí "
               "nén hoặc từ hệ thống do quạt dẫn động, mặc dù do mục đích sử "
               "dụng nên thường kinh tế hơn khi dùng hệ thống do quạt dẫn "
               "động."))
    b.append(fig(3, F.fig_f1903()))
    b.append(p("Loại cấp áp này phù hợp cho các vỏ bọc mà người đi vào nếu nó "
               "được cấp áp bằng hệ thống do quạt dẫn động, nhưng không phù hợp "
               "nếu được cấp từ nguồn khí nén, vì có thể trong điều kiện sự cố "
               "áp suất đáng kể tồn tại bên trong vỏ bọc, hoặc do nhầm lẫn một "
               "nguồn cung cấp khí trơ có thể được nối vào vỏ bọc. Nó cũng phù "
               "hợp cho những tình huống mà sự phát thải hạn chế của vật liệu "
               "dễ cháy xảy ra trong hoạt động bình thường hoặc xảy ra bất "
               "thường (xem Mục 19.3.2). Tuy nhiên, nó không phù hợp khi xảy ra "
               "sự phát thải không hạn chế của vật liệu dễ cháy (xem Mục "
               "19.3.2), dù trong hoạt động bình thường hay bất thường. Người "
               "cũng có thể đi vào các vỏ bọc nơi xảy ra sự phát thải hạn chế, "
               "với điều kiện là cấp áp được tạo ra bằng hệ thống do quạt dẫn "
               "động và những người đó không làm ảnh hưởng đến vùng pha loãng "
               "(vùng mà khí, hơi hoặc sương dễ cháy đang được pha loãng nhưng "
               "chưa đạt đến mức tối đa cuối cùng có thể chấp nhận được – xem "
               "Hình 19.4). Tuy nhiên, độ độc của vật liệu dễ cháy thường ngăn "
               "cản điều này, vì mức ngưỡng do lý do độc hại nhỏ hơn rất nhiều "
               "so với mức có thể chấp nhận do lý do an toàn chống nổ."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'It is not, however suitable'.</b> "
                  "Trang in 548 thiếu dấu phẩy sau 'however'. Giữ nguyên theo "
                  "bản in."))
    b.append(fig(4, F.fig_f1904()))
    b.append(p("Việc thổi sạch ban đầu của các vỏ bọc này cần đạt được các "
               "yêu cầu giống như đối với hệ thống bù rò rỉ cấp bằng không khí, "
               "ở chỗ nó phải quét sạch hiệu quả vỏ bọc và mọi ống dẫn (trong "
               "trường hợp hệ thống do quạt dẫn động) các khí, hơi hoặc sương "
               "dễ cháy có thể đã xâm nhập trong thời gian vỏ bọc không được "
               "sử dụng và cấp áp bị ngắt. Dòng không khí liên tục sau đó phải "
               "đủ để pha loãng bất kỳ sự phát thải bên trong nào xuống dưới 25 "
               "phần trăm giới hạn nổ dưới của nó ở tất cả các nơi trừ vùng pha "
               "loãng (xem Hình 19.4)."))
    b.append(p("Cách cấp áp này không được chấp nhận khi có thể xảy ra sự phát "
               "thải không hạn chế trong hoạt động bình thường hoặc bất thường, "
               "vì không thể bảo đảm sự pha loãng cần thiết tại hoặc gần điểm "
               "phát thải."))
    b.append(p("Áp suất trong vỏ bọc và trong bất kỳ ống dẫn liên quan nào phải "
               "được duy trì ở mức cao hơn 50 N/m² trong cả điều kiện thổi sạch "
               "và điều kiện dòng chảy liên tục để bảo đảm không có bầu không "
               "khí bên ngoài nào có thể xâm nhập vào vỏ bọc, và các vỏ bọc nên "
               "được lắp thiết bị giám sát bảo vệ chống quá áp, đặc biệt nếu "
               "việc cấp áp bằng khí nén."))

    # ---- printed pp.550-551: 19.4.4
    b.append(h4("19.4.4 Cấp áp với pha loãng liên tục bằng khí trơ",
                "19.4.4 Pressurization with continuous dilution using inert gas"))
    b.append(p("Có thể dùng cách tiếp cận này khi không có sự phát thải vật liệu "
               "dễ cháy vào vỏ bọc, khi có sự phát thải hạn chế vật liệu dễ cháy "
               "trong hoạt động bình thường hoặc trong hoàn cảnh bất thường, và "
               "khi có sự phát thải không hạn chế vật liệu dễ cháy (mặc dù trong "
               "trường hợp sau này, bất kỳ sự phát thải nào cũng không được xảy "
               "ra trong hoạt động bình thường). Rõ ràng là người không được đi "
               "vào các vỏ bọc như vậy vì nguy cơ ngạt thở."))
    b.append(p("Khi có bất kỳ sự phát thải nào xảy ra bên trong vỏ bọc, cần lưu "
               "ý là nó sẽ được dòng khí liên tục truyền ra bầu không khí xung "
               "quanh và do đó có thể có ảnh hưởng đáng kể đến phân loại vùng "
               "của khu vực xung quanh, trừ khi có biện pháp phòng ngừa, chẳng "
               "hạn như đưa nó vào hệ thống thông hơi hoặc hệ thống rửa khí."))
    b.append(p("Một lần nữa, không thể dùng cấp áp với dòng chảy liên tục của "
               "khí trơ khi bất kỳ sự phát thải bình thường hay bất thường nào "
               "là của các khí kém ổn định hơn, chẳng hạn như axetilen, mà ở đó "
               "giới hạn nổ trên vượt quá 80 phần trăm, vì chỉ cần rất ít ô xy "
               "để gây nổ đến mức không thể bảo đảm an toàn, ngay cả khi dùng "
               "khí trơ (axetilen sẽ nổ ngay cả khi không có ô xy hiệu quả)."))
    b.append(p("Cách tiếp cận trong trường hợp này tương tự như cách tiếp cận "
               "dùng không khí, ở chỗ cần có việc thổi sạch sơ bộ để bảo đảm vỏ "
               "bọc được quét sạch mọi vật liệu dễ cháy có thể đã xâm nhập trong "
               "thời gian nó không được sử dụng, và áp suất quá mức tối thiểu "
               "nên vượt quá 50 N/m², cả trong thời gian thổi sạch và sau đó "
               "trong tình trạng được cấp áp. Tuy nhiên, sau khi thổi sạch, "
               "tình huống pha loãng thì khác đi. Không có giới hạn về ô xy "
               "trong hỗn hợp khí hoặc hơi tại điểm phát thải, nhưng tốc độ "
               "pha loãng phải đủ để bảo đảm hàm lượng ô xy của bầu không khí "
               "bên trong vỏ bọc nhỏ hơn 2 phần trăm ở mọi nơi trừ vùng pha "
               "loãng (xem Hình 19.4). Rõ ràng là vùng pha loãng không được bao "
               "gồm ống dẫn xả. Con số 2 phần trăm này dựa trên hỗn hợp "
               "khí/hơi/ô xy tại điểm phát thải, mà trong trường hợp phát thải "
               "chất lỏng sẽ được xác định bởi những yếu tố như sự bay hơi ngay "
               "lập tức do thay đổi áp suất và áp suất hơi của bản thân chất "
               "lỏng. Một lần nữa, không thể chấp nhận sự tích tụ chất lỏng "
               "trong vỏ bọc và cần thực hiện các bố trí thoát nước phù hợp."))

    # ---- printed p.551: 19.5 and 19.5.1 items 1-2
    b.append(h3("19.5 Thiết bị và quy trình an toàn",
                "19.5 Safety devices and procedures"))
    b.append(p("Các thiết bị an toàn để bảo vệ chống lại việc tiếp tục vận hành "
               "khi mất cấp áp, mất dòng khí/không khí, hoặc quá áp của vỏ bọc "
               "có thể do nhà sản xuất lắp vào vỏ bọc, hoặc chỉ do nhà sản xuất "
               "quy định trong các tài liệu chứng nhận/phê duyệt, trong trường "
               "hợp đó người sử dụng phải cung cấp các thiết bị này. Việc sử "
               "dụng các thiết bị an toàn này phụ thuộc vào cách sử dụng cụ thể "
               "của thiết bị được cấp áp, và mặc dù các hệ thống điều khiển cần "
               "thiết có thể do nhà sản xuất cung cấp như một phần của thiết "
               "bị, nhưng các hệ thống như vậy sẽ có phương tiện để đưa ra "
               "mức phản ứng đúng trong mọi trường hợp. Tuy nhiên, đối với thiết "
               "bị được chứng nhận/phê duyệt theo BS/EN 50016⁴, nhà sản xuất "
               "chịu trách nhiệm chính trong việc bảo đảm rằng các thiết bị và "
               "hệ thống được sử dụng là chấp nhận được, ở chỗ chúng không làm "
               "giảm mức độ an toàn của hệ thống."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'BS/EN 50016⁴'.</b> Chữ '4' sau "
                  "50016 là số chỉ chú thích dạng chỉ số trên, không phải một "
                  "phần của số hiệu tiêu chuẩn; không có nội dung chú thích nào "
                  "xuất hiện trên trang in này. Giữ nguyên chỉ số trên như bản "
                  "in."))
    b.append(p("Các thiết bị được dùng cần có độ tin cậy thỏa đáng và hiện "
               "không có tiêu chuẩn kết cấu cụ thể nào. Các thiết bị nên có "
               "chất lượng thường được dùng cho các hệ thống liên quan đến an "
               "toàn, nên có chất lượng công nghiệp tốt và độ tin cậy cao, và "
               "nên hỏng theo cách an toàn nhất có thể (ví dụ, chế độ hỏng chung "
               "của bộ giám sát dòng chảy nên là chuyển sang dòng thấp, v.v.). "
               "Một Tiêu chuẩn Châu Âu, EN 954, bao phủ các bộ phận liên quan "
               "đến an toàn của hệ thống điều khiển đang được soạn thảo và khi "
               "được công bố sẽ là Tiêu chuẩn phù hợp để xác định tiêu chuẩn "
               "chất lượng cho các hệ thống điều khiển cấp áp."))
    b.append(p("Trách nhiệm của nhà sản xuất thường được thực hiện như sau, "
               "mặc dù có thể mua trọn gói một hệ thống thổi sạch và cấp áp từ "
               "một nhà cung cấp, điều này làm cho tình huống trở nên đơn giản "
               "hơn."))
    b.append(h4("19.5.1 Nhà sản xuất cung cấp thiết bị và hệ thống điều khiển",
                "19.5.1 Manufacturer provision of control devices and systems"))
    b.append(p("Nhà sản xuất chịu trách nhiệm cung cấp tất cả phần cứng để thực "
               "hiện những điều sau đây và chương trình theo đó nó hoạt động."))
    b.append(p("<b>1.</b> Các phương tiện cách ly cho nguồn điện và mọi kết nối "
               "điện khác với thiết bị mà không được làm phù hợp theo cách khác "
               "cho vùng nguy hiểm lắp đặt (ví dụ, bằng cách dùng một khái niệm "
               "bảo vệ khác) khi vỏ bọc không được cấp áp, trừ khi có khoảng "
               "thời gian được phép giữa sự mất áp và việc ngắt, và phương tiện "
               "để bảo đảm việc nối lại không thể thực hiện cho đến sau một "
               "chu kỳ thổi sạch."))
    b.append(p("<b>2.</b> Hệ thống điều khiển xác định sự mất cấp áp và sự mất "
               "dòng thổi sạch trong chu kỳ thổi sạch."))
    b.append(note("<b>Tiếp nối sang trang in 552.</b> Các mục 3, 4 và 5 của "
                  "19.5.1 và danh sách 'Người sử dụng sau đó chịu trách nhiệm "
                  "về:' tiếp tục ở trang in 552 (nằm ngoài phạm vi của mô-đun "
                  "này). Không có mục nào trong phạm vi được giao bị bỏ sót."))
    return "".join(b)


def body_en():
    b = []

    # ---- printed p.545: continuation of 19.4.1 from printed p.544
    b.append(note("<b>Continuation across printed pp. 544–545.</b> The paragraph "
                  "opened on printed p.544 (module A) continues here with "
                  "'together with its inlet piping and exhaust ducting has a "
                  "total volume…'. No sentence is lost."))
    b.append(p("together with its inlet piping and exhaust ducting has a total "
               "volume of 5 litres is not likely to produce a hazardous area of "
               "a radius of more than 10cm). The exhaust may therefore be either "
               "in the local hazardous area as it will not in such cases affect "
               "area classification, or in a non-hazardous area. If it is in a "
               "non-hazardous area its siting should be such that the small "
               "volume of explosive atmosphere produced during purging is not "
               "likely to be ignited by any electrical equipment, and this is "
               "normally achieved by siting it at a high level (as is done in "
               "petrol stations)."))
    b.append(note("<b>Source quirk: '10cm'.</b> Printed p.545 writes '10cm' with "
                  "no space between the number and the unit. Kept as printed."))
    b.append(p("For larger enclosures, such as large rotating machines and "
               "instrumentation cabinets, it may be costly to utilize "
               "compressed air due to the purge quantities necessary and, in "
               "such cases, it is often better to utilize a system where air is "
               "fed into the enclosure from a duct which is connected to the "
               "exhaust of a fan. This approach has the advantage that, because "
               "the pressure generating capability of the pressurization system "
               "is low, it is much less likely that an unacceptable overpressure "
               "will occur in the enclosure."))
    b.append(p("In this approach the air drawn into the fan should be from a "
               "non-hazardous area which often means that ducting lengths are "
               "long and, because of the low pressure involved, large diameter "
               "ducting is normally necessary. This gives a ducting volume which "
               "will be more significant in relation to the enclosure volume "
               "than is usually the case with the use of compressed air. In "
               "these circumstances it is likely that the purge airflow "
               "required to clear the enclosure (based upon the calculation "
               "already described) with the inlet piping volume replaced by the "
               "inlet ducting volume (which will be much larger) and thus the "
               "purge time will be considerably extended over that which is "
               "specified for the enclosure itself."))
    b.append(p("Where fan-driven systems are used the fan itself may be mounted "
               "at the enclosure entry or at the non-hazardous-area end of the "
               "ducting. The non-hazardous-area end is the preferred location "
               "as this will ensure the ducting is all above atmospheric "
               "pressure thus preventing the ingress of flammable material from "
               "the hazardous areas through which it passes. If the fan is at "
               "the enclosure end of the ducting the converse is true and the "
               "ducting will be at less than atmospheric pressure. In this case "
               "the integrity of the ducting becomes much more important and a "
               "high level of assurance that it will not leak is necessary. "
               "Figure 19.1 shows typical arrangements for the purging and "
               "pressurization of an enclosure using both compressed air and "
               "fan-provided air. It will be noted that the pressure in the "
               "enclosure and all inlet and exhaust ducting should not fall "
               "below 50 N/m² which is considered as the minimum permissible "
               "pressure below which safety cannot be assured."))
    b.append(fig(1, F.fig_f1901()))
    b.append(note("<b>Printed quirk: the '< 50 N/m²' valve-input labels in the "
                  "figures.</b> The labels in Figs. 19.1, 19.2 and 19.3 print "
                  "'< 50 N/m² in both purge and pressurization states' (Fig. "
                  "19.3 prints '<50 N/m²'), whereas the prose on printed pp.545 "
                  "and 550 requires the pressure not to fall below 50 N/m² and "
                  "to be maintained at more than 50 N/m². The printed '<' is "
                  "retained; it has not been silently changed to '>'."))
    b.append(p("In this case, unlike that which occurs in the highly pressurized "
               "small bore pipes used for pressurization from a source of "
               "compressed air, the flowrate of air down the inlet ducting must "
               "be maintained during the purging cycle at a rate which assures "
               "turbulent flow. If this is not the case the ducting may not be "
               "effectively scavenged. The boundary which effectively defines "
               "the start of turbulent flow and the cessation of streamline or "
               "laminar flow is usually accepted, within pipes and ducts, as "
               "the flow which would produce a reynolds number (Rₑ) of 4000 or "
               "above. (The reynolds number is a dimensionless factor which "
               "defines the degree of turbulence). This allows a calculation of "
               "flow velocity required from the following equation:"))
    b.append(eq("v = (R<sub>e</sub> × δ)/(d × σ)    m/s<br>"
                "where    v = air velocity                                       m/s<br>"
                "         R<sub>e</sub> = reynolds number                                     –<br>"
                "         δ = absolute viscosity                               Ns/m²<br>"
                "         d = diameter of duct                                    m<br>"
                "         σ = density                                          kg/m³"))
    b.append(note("<b>Source quirk: lowercase 'reynolds' and the equation "
                  "symbols.</b> Printed p.545 writes 'reynolds number (Rₑ)' with "
                  "a lowercase 'r'. The equation on printed p.546 prints Rₑ (R "
                  "with subscript e), δ and σ; the OCR text layer misread these "
                  "as '%', 'S' and 'a'. The lowercase spelling and Greek symbols "
                  "are kept as printed."))
    b.append(p("With rotating machines within pressurized enclosures there is "
               "often a circulation of air for cooling purposes produced by the "
               "motor fan. The inlet pressure to this fan occasionally may be "
               "below atmospheric pressure but in these circumstances the "
               "enclosure must be arranged so that the fan inlet does not cause "
               "the pressure at the inside walls of the enclosure to fall below "
               "the 50 N/m² required for pressurization (see Fig. 19.2)."))
    b.append(fig(2, F.fig_f1902()))

    # ---- printed pp.546-548: 19.4.2
    b.append(h4("19.4.2 Pressurization with leakage compensation using inert gas",
                "19.4.2 Pressurization with leakage compensation using inert gas"))
    b.append(p("Inert gas may be used in all situations where pressurization "
               "with leakage compensation using air is possible. In addition, "
               "it may be used in enclosures where an internal release of "
               "flammable material is possible provided that any release occurs "
               "in abnormal circumstances only (e.g., is not a deliberate "
               "release which occurs during the normal operational functioning "
               "of the apparatus). The release itself must not contain more "
               "than 2 per cent oxygen by volume in the gas or vapour which is "
               "present at the point of release and the amount of such material "
               "released can be controlled such that it can be assumed to be a "
               "'limited release' (a release of flammable gas or vapour which "
               "can be quantified – see BS/EN 60079). This will mean that the "
               "flammable material inside the containment from which release "
               "occurs will be in the form of a gas or vapour and will permit "
               "calculation of the gas or vapour leak rate. This would not be "
               "possible in the case of liquid release due to the problem of "
               "definition of the vaporization rate from the liquid."))
    b.append(p("Pressurization with leakage compensation using inert gas cannot "
               "be used where the release of flammable material inside the "
               "enclosure is a part of the normal function of the enclosed "
               "apparatus and/or not definably restricted so that its flowrate "
               "cannot be defined making the release an 'unlimited release' "
               "(one where the rate of release cannot be readily defined – see "
               "BS/EN 60079). Such situations usually occur when the release is "
               "of liquid as the amount of vapour released is then related to "
               "the rate of vaporization and is more difficult to define. It is "
               "also not permitted when the oxygen concentration in the "
               "released gas or vapour exceeds 2 per cent by volume and in such "
               "cases pressurization with continuous flow of protective gas "
               "should be used (see Sections 19.3.3 and 19.3.4)."))
    b.append(p("In addition, pressurization with leakage compensation is not "
               "permissible (where there may be any internal release of "
               "flammable material which is so unstable as to be capable of "
               "exothermic reaction) when little or no oxygen is present. "
               "Typical of these latter materials is acetylene which contains "
               "highly unstable chemical bonding in its molecules and can "
               "effectively explode in the absence of oxygen."))
    b.append(p("A liquid build-up in the enclosure cannot be tolerated and "
               "suitable draining facilities need to be provided to remove the "
               "liquid from the enclosure and dispose of it in a protected "
               "drain or blow egg or some similar facility."))
    b.append(note("<b>Source quirk: 'blow egg'.</b> Printed p.548 uses the "
                  "unusual term 'blow egg' (a receiver/vessel) for the "
                  "liquid-disposal facility. It is retained verbatim."))
    b.append(p("In some cases liquid release will contain dissolved oxygen "
               "which may be seen as a complication. Where this occurs the only "
               "possible problem is the amount of oxygen which may be liberated "
               "at the point of release due to immediate vaporization of a "
               "flammable liquid (for instance by significant pressure "
               "reduction on release). This must also be less than 2 per cent "
               "of the gas phase."))
    b.append(p("When inert gas is used as the pressurization medium it is "
               "treated exactly as would be the case with air in that the "
               "pre-pressurization purge must be sufficient to clear all the "
               "atmosphere existing in both the enclosure and any ducting at "
               "the outset. This means that it must produce at least five gas "
               "changes in both and must also satisfy the requirements of "
               "flowrate and volume/time specified in any certification/approval "
               "documentation."))

    # ---- printed pp.548-550: 19.4.3
    b.append(h4("19.4.3 Pressurization with continuous dilution using air",
                "19.4.3 Pressurization with continuous dilution using air"))
    b.append(p("In this approach a continuous flow of air is passed through the "
               "enclosure after purging. The purge to remove any explosive "
               "atmosphere initially existing within the enclosure may be at a "
               "higher flowrate than the ensuing continuous airflow, or may be "
               "the same the decision being made on grounds of economy provided "
               "that the flow is sufficient to dilute any internal release to "
               "the required level (see Fig. 19.3). The air for purging and the "
               "ensuing continuous flow may be from a compressed air source or "
               "a fan-driven system, although because of the usage it is "
               "normally more economic to utilize fan-driven systems."))
    b.append(fig(3, F.fig_f1903()))
    b.append(p("This type of pressurization is suitable for enclosures into "
               "which people enter if it is pressurized with a fan-driven "
               "system, but not if fed from compressed air sources as it is "
               "possible that in fault conditions considerable pressure could "
               "exist within the enclosure, or in error a supply of inert gas "
               "could be connected to the enclosure. It is also suitable for "
               "those situations where a limited release of flammable material "
               "occurs in normal service or occurs abnormally (see Section "
               "19.3.2). It is not, however suitable where an unlimited release "
               "of flammable material occurs (see Section 19.3.2), be it in "
               "normal service or abnormally. People may also enter enclosures "
               "where limited releases occur provided the pressurization is "
               "produced by a fan-driven system and such personnel are not able "
               "to compromise the dilution area (the area in which the "
               "flammable gas, vapour or mist is being diluted but has not yet "
               "reached the final maximum acceptable level – see Fig. 19.4). "
               "The toxicity of flammable materials usually prohibits this, "
               "however, as the threshold level for toxic reasons is very much "
               "smaller than the acceptable level for explosion safety reasons."))
    b.append(note("<b>Source quirk: 'It is not, however suitable'.</b> Printed "
                  "p.548 omits the comma after 'however'. Kept as printed."))
    b.append(fig(4, F.fig_f1904()))
    b.append(p("The initial purge of these enclosures needs to achieve the same "
               "requirements as for an air-fed leakage compensation system in "
               "that it must effectively sweep the enclosure and any ducting "
               "(in the case of fan-driven systems) of flammable gases, vapours "
               "or mists which may have entered while the enclosure was out of "
               "use with the pressurization isolated. The ensuing continuous "
               "flow of air has to be sufficient to dilute any internal release "
               "to less than 25 per cent of its lower explosive limit in all but "
               "the dilution area (see Fig. 19.4)."))
    b.append(p("This approach to pressurization is not acceptable where an "
               "unlimited release is possible in either normal service or "
               "abnormally as it is not possible to ensure the necessary "
               "dilution required at or close to the point of release."))
    b.append(p("The pressure in the enclosure and any associated ducts must be "
               "maintained at more than 50 N/m² in both the purge and "
               "continuous flow conditions to ensure that no external "
               "atmosphere can access the enclosure, and enclosures should be "
               "fitted with protection against overpressure monitoring devices "
               "particularly if the pressurization is by compressed air."))

    # ---- printed pp.550-551: 19.4.4
    b.append(h4("19.4.4 Pressurization with continuous dilution using inert gas",
                "19.4.4 Pressurization with continuous dilution using inert gas"))
    b.append(p("This approach may be used where there is no release of "
               "flammable material into the enclosure, where there is a limited "
               "release of flammable material in either normal service or in "
               "abnormal circumstances, and where there is an unlimited release "
               "of flammable material (although in this latter case any release "
               "must not occur in normal service). Obviously, people may not "
               "enter such enclosures because of the risk of asphyxiation."))
    b.append(p("Where any release occurs within the enclosure it must be noted "
               "that it will be transmitted to the surrounding atmosphere by "
               "the continuous flow of gas and thus may have a significant "
               "effect on the area classification of the surrounding area "
               "unless precautions are taken, such as feeding it into a vent or "
               "scrubbing system."))
    b.append(p("Again it is not possible to utilize pressurization with "
               "continuous flow of inert gas where any normal or abnormal "
               "release is of the more unstable gases, such as acetylene where "
               "the upper explosive limit exceeds 80 per cent as so little "
               "oxygen is necessary to cause an explosion that safety cannot be "
               "guaranteed, even with the use of inert gas (acetylene will "
               "explode with no effective oxygen presence)."))
    b.append(p("The approach in this case is similar to the approach using air "
               "in that a pre-purge is necessary to ensure that the enclosure "
               "is swept of any flammable material which may have entered "
               "during the time when it has been out of use, and the minimum "
               "overpressure should exceed 50 N/m², both during the purging "
               "time and after in the pressurized situation. After purging the "
               "dilution situation is, however, different. There is no limit on "
               "the oxygen in the gas or vapour mixture at the point of release "
               "but the dilution rate must be sufficient to ensure that the "
               "oxygen content of the atmosphere within the enclosure is less "
               "than 2 per cent everywhere except in the dilution area (see "
               "Fig. 19.4). Clearly the dilution area should not include the "
               "exhaust ducting. This 2 per cent figure is based upon the "
               "gas/vapour/oxygen mixture at the point of release which, in the "
               "case of liquid release, will be determined by such things as "
               "the immediate vaporization due to a change in pressure, and the "
               "vapour pressure of the liquid itself. Again a build-up of "
               "liquid in the enclosure cannot be tolerated and suitable "
               "draining arrangements need to be made."))

    # ---- printed p.551: 19.5 and 19.5.1 items 1-2
    b.append(h3("19.5 Safety devices and procedures",
                "19.5 Safety devices and procedures"))
    b.append(p("The safety devices to protect against continued operation in "
               "the face of loss of pressurization, loss of gas/airflow, or "
               "overpressure of the enclosure may be fitted to the enclosure by "
               "the manufacturer or merely specified by the manufacturer in "
               "the certification/approval documents in which case it is for "
               "the user to supply the devices. The use of these safety devices "
               "depends upon the particular use of the pressurized apparatus "
               "and although the necessary control systems may be supplied by "
               "the manufacturer as part of the apparatus such systems will "
               "have facilities to provide the correct level of response in all "
               "cases. However, in apparatus which is certified/approved in "
               "accordance with BS/EN 50016⁴ the manufacturer is primarily "
               "responsible for assuring that the devices and systems used are "
               "acceptable in that they do not reduce the level of security of "
               "the system."))
    b.append(note("<b>Source quirk: 'BS/EN 50016⁴'.</b> The '4' after 50016 is a "
                  "superscript footnote reference, not part of the standard "
                  "designation; no footnote text appears on that printed page. "
                  "The superscript is retained as printed."))
    b.append(p("The devices used need to be of adequate reliability and there "
               "are currently no specific constructional standards. The devices "
               "should be of the quality generally used for safety related "
               "systems, should be of good industrial quality and of high "
               "reliability, and should fail as safely as far as possible "
               "(e.g., the general mode of failure of the flow monitor should "
               "be to low flow, etc.). A European Standard, EN 954, covering "
               "the safety related parts of control systems is in preparation "
               "and when published will be the appropriate Standard for "
               "determination of the quality standard for the pressurization "
               "control systems."))
    b.append(p("The manufacturer's responsibility is normally satisfied as "
               "follows, although a purge and pressurization system can be "
               "purchased complete from a supplier which simplifies the "
               "situation."))
    b.append(h4("19.5.1 Manufacturer provision of control devices and systems",
                "19.5.1 Manufacturer provision of control devices and systems"))
    b.append(p("The manufacturer is responsible for the provision of all of the "
               "hardware to achieve the following and for the programme by "
               "which it operates."))
    b.append(p("<b>1.</b> The isolation facilities for power supplies and any "
               "other electrical connections to the apparatus which are not "
               "otherwise made suitable for the hazardous area of installation "
               "(e.g., by use of another protection concept) when the enclosure "
               "is not pressurized, except where a time is allowed between "
               "pressure failure and shut-down, and provision to ensure that "
               "reconnection is not possible until after a purge cycle."))
    b.append(p("<b>2.</b> The control system which identifies failure of "
               "pressurization and of purge flow during the purge cycle."))
    b.append(note("<b>Continuation on printed p.552.</b> Items 3, 4 and 5 of "
                  "19.5.1 and the 'The user is then responsible for:' list "
                  "continue on printed p.552 (outside this module's span). No "
                  "item within the assigned span is omitted."))
    return "".join(b)
