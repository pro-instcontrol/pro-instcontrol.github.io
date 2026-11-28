# -*- coding: utf-8 -*-
"""Chapter 19, module C - bilingual reader (EN/VI).

Alan McMillan, *Electrical Installations in Hazardous Areas*
(Butterworth-Heinemann, 1998), printed pp. 552-558 (PDF pp. 573-579).

Covers the end of 19.5.1 (items 3-5 and the user's responsibilities),
19.5.2, 19.5.3, 19.6 with 19.6.1-19.6.2 and its four subheads, 19.7,
19.8, 19.9 and the opening of 19.10 (the three numbered considerations
belong to module D). Tables 19.4-19.6 and Fig. 19.5 sit at their
printed positions. The chapter shell owns the chapter h2, the printed
references, the glossary, the source-quirk note and the copyright.

Printed quirks are retained in the English text and bilingual notes are
added for every divergence flagged in the survey; the Vietnamese follows
the intended meaning while keeping all numbers and designations. Text
split across a page boundary is joined into one continuous paragraph
with a note recording the boundary. This is an unofficial study
translation; the source PDF is not republished.
"""
from mcmillan_common import h3, h4, p, note, fig, table
import mcmillanfig19 as F
import mcmillan_tbl19_4_6 as T2


def body_vi():
    b = []

    # Printed p.552 (PDF 573) - continuation of 19.5.1, items 3-5.
    b.append(p("3. Việc hệ thống điều khiển nhận diện áp suất quá mức và cô "
               "lập các nguồn cung cấp và kết nối điện, đồng thời thông hơi "
               "vỏ bọc để ngăn ngừa hư hỏng (đặc biệt quan trọng trong "
               "trường hợp cấp áp bằng khí nén hoặc khí trơ)."))
    b.append(p("4. Thông thường nhà sản xuất không thể xác định được hệ thống "
               "ống dẫn được dùng trong mọi lắp đặt, nhưng khi điều đó xảy "
               "ra thì cũng phải có một áp suất quá mức tối đa được quy "
               "định, và áp suất quá mức này phải được giám sát để có thể "
               "hành động khi áp suất vượt quá mức đó."))
    b.append(p("5. Nhà sản xuất chịu trách nhiệm cung cấp cơ chế điều khiển "
               "thời gian thổi rửa có khả năng thay đổi để cho phép điều "
               "chỉnh nhằm tính đến thời gian bổ sung cần thiết để thổi "
               "rửa hệ thống ống dẫn."))
    b.append(p("Người sử dụng khi đó chịu trách nhiệm về:"))
    b.append(p("1. Tính toán lượng khí trơ hoặc không khí bổ sung cần thiết "
               "để thổi rửa ống dẫn vào hoặc hệ thống ống dẫn và cộng thêm "
               "lượng đó vào cài đặt thời gian thổi rửa."))
    b.append(p("2. Cung cấp hệ thống ống dẫn phù hợp trừ khi nhà sản xuất đã "
               "cung cấp. Hệ thống ống dẫn này phải có khả năng chịu được "
               "áp suất quá mức cần thiết."))
    b.append(p("3. Cung cấp các thiết bị phụ, chẳng hạn như các hệ thống ngắt "
               "điện phụ, khi những thiết bị này không được cung cấp cùng "
               "với thiết bị do nhà sản xuất cung cấp."))

    # 19.5.2 (printed p.552 / PDF 573).
    b.append(h3("19.5.2 Nhà sản xuất chỉ cung cấp các thiết bị điều khiển",
                "19.5.2 Manufacturer provision of control devices only"))
    b.append(p("Trách nhiệm của nhà sản xuất như sau:"))
    b.append(p("1. Cung cấp thiết bị giám sát lưu lượng thổi rửa."))
    b.append(p("2. Cung cấp thiết bị giám sát áp suất quá mức tối thiểu của "
               "vỏ bọc (trong trường hợp thiết bị này nằm trong vỏ bọc và "
               "hệ thống ống dẫn xả có thể tích đáng kể, người sử dụng cần "
               "cung cấp thiết bị thứ hai cho ống dẫn đầu ra)."))
    b.append(p("3. Cung cấp thiết bị giám sát áp suất quá mức tối đa nếu cần "
               "thiết. Điều này thường chỉ cần thiết khi khí trơ hoặc không "
               "khí nén được dùng làm khí cấp áp."))
    b.append(p("4. Cung cấp bộ định thời thay đổi để cho phép người sử dụng "
               "thiết lập thời gian thổi rửa cần thiết cho vỏ bọc được cấp "
               "áp, ống dẫn vào hoặc hệ thống ống dẫn vào, và hệ thống ống "
               "dẫn ra."))
    b.append(p("5. Cung cấp thông tin cần thiết để cho phép người sử dụng dùng "
               "vỏ bọc được cấp áp. Trong trường hợp này, quy trình và thời "
               "gian thổi rửa cần được cung cấp, cùng với thông tin về các "
               "mạch điện cần được cô lập khi vỏ bọc không được cấp áp."))

    # Printed p.553 (PDF 574) - alternate lead-in, then 19.5.3.
    b.append(p("Người sử dụng khi đó chịu trách nhiệm về:"))
    b.append(note("<b>Lưu ý về cách diễn đạt dẫn nhập.</b> Trang in 552 dùng "
                  "'The user is then responsible for:' trong khi trang in 553 "
                  "dùng 'The user then is responsible for:' (đảo thứ tự từ). "
                  "Cả hai cách diễn đạt trong bản in đều được giữ nguyên "
                  "trong bản tiếng Anh."))
    b.append(p("Tất cả các thiết bị khác, chẳng hạn như các bộ truyền động "
               "cung cấp báo động và ngắt, và các đầu dò áp suất giám sát áp "
               "suất quá mức và áp suất thấp trong hệ thống ống dẫn."))

    b.append(h3("19.5.3 Nhà sản xuất chỉ cung cấp thông tin điều khiển",
                "19.5.3 Manufacturer provision of control information only"))
    b.append(p("Trong trường hợp này, nhà sản xuất chỉ cần cung cấp thông tin "
               "cần thiết để cho phép người sử dụng lựa chọn và chế tạo các "
               "thiết bị giám sát và hệ thống điều khiển cần thiết. Thông tin "
               "này phải bao gồm (tối thiểu):"))
    b.append(p("1. Mức tối thiểu của áp suất quá mức cần thiết trong cả vỏ bọc "
               "và hệ thống ống dẫn trong cả khi thổi rửa và khi vận hành "
               "bình thường."))
    b.append(p("2. Mức tối đa của áp suất quá mức được phép trong cả vỏ bọc và "
               "hệ thống ống dẫn trong khi thổi rửa và vận hành bình thường."))
    b.append(p("3. Lưu lượng tối thiểu yêu cầu của khí/không khí bảo vệ để "
               "thổi rửa và bù rò rỉ hoặc dòng chảy liên tục."))

    # Table 19.4 (printed p.553 / PDF 574).
    b.append(table(T2.HEAD194_VI, T2.ROWS194_VI, T2.CAPTION194_VI))
    b.append(note(T2.NOTE194_VI))
    b.append(note("<b>Lưu ý về chú thích treo của Bảng 19.4.</b> Nhãn hàng "
                  "thứ ba của Bảng 19.4 viện dẫn 'Notes 2, 3 and 4' nhưng bản "
                  "in chỉ có ba chú thích (1, 2 và 3). Không có Chú thích 4 "
                  "nào được in; sự viện dẫn treo này được giữ nguyên."))
    b.append(note("<b>Lưu ý về các chú thích của Bảng 19.4.</b> Lớp văn bản "
                  "thô đọc nhầm cụm cuối của Chú thích 2 thành 'initid state'; "
                  "trang in cho thấy 'initial state'. Ngoài ra, Chú thích 3 "
                  "kết thúc bằng '...the enclosure must return to its initial "
                  "state' không có dấu chấm cuối. Cách đọc theo trang in được "
                  "dùng trong nội dung bảng."))

    # Printed p.554 (PDF 575) - the 19.5.3 list continues.
    b.append(note("<b>Lưu ý về ranh giới trang trong danh sách 19.5.3.</b> Các "
                  "mục 1–3 của danh sách thông tin tối thiểu nằm trên trang "
                  "in 553, còn các mục 4–5 nằm trên trang in 554. Hai phần "
                  "được gộp thành một danh sách liên tục."))
    b.append(p("4. Chi tiết về các mạch điện cần được cô lập khi không có "
               "cấp áp."))
    b.append(p("5. Sơ đồ trình tự điều khiển hệ thống cấp áp (xem Bảng 19.4)."))

    # 19.6 (printed p.554 / PDF 575).
    b.append(h3("19.6 Khí thổi rửa và vận hành hệ thống điều khiển (rủi ro "
                "khí, hơi và sương)",
                "19.6 Purge gas and operation of control system (gas, vapour "
                "and mist risks)"))
    b.append(h3("19.6.1 Các loại khí được dùng", "19.6.1 Gases used"))
    b.append(p("Khí dùng để cấp áp nên là không khí thông thường hoặc dạng "
               "khí nén chế tạo tương đương (ví dụ, bình chứa 21 phần trăm "
               "oxy trong nitơ) hoặc khí trơ chứa ít hơn 0,1 phần trăm oxy. "
               "Đối với mục đích phân loại nhiệt độ, nhiệt độ của các khí "
               "này không được vượt quá 40°C hoặc bất kỳ nhiệt độ môi "
               "trường nào khác được quy định cho thiết bị theo BS/EN "
               "50014⁷."))
    b.append(note("<b>Lưu ý về BS/EN 50014 và ngữ pháp.</b> Trang in cho thấy "
                  "'50014' kèm chỉ số mũ 7 được nâng lên (BS/EN 50014⁷); lớp "
                  "văn bản thô gộp số 7 vào dòng ('500147'). Bản in cũng viết "
                  "'should be not exceed 40°C'; bản tiếng Anh giữ nguyên cách "
                  "viết này, bản tiếng Việt dùng nghĩa đúng."))

    b.append(h3("19.6.2 Vận hành cơ bản của hệ thống cấp áp",
                "19.6.2 Basic operation of pressurization system"))
    b.append(p("Vận hành cơ bản của hệ thống điều khiển cấp áp là đảm bảo luôn "
               "có áp suất và lưu lượng đủ của khí bảo vệ, và nếu không như "
               "vậy, hoặc vỏ bọc đạt áp suất cao hơn mức mà nó được thiết "
               "kế, thì các báo động được đưa ra để cảnh báo nhân sự và mọi "
               "hành động ngắt cần thiết được thực hiện. Chu trình cơ bản "
               "được cho trong Bảng 19.4."))

    b.append(h4("Trạng thái ban đầu", "Initial state"))
    b.append(p("Ban đầu vỏ bọc phải được cô lập khỏi tất cả các mạch điện "
               "không được bảo vệ chống nổ bằng cách khác, và điều này bao "
               "gồm các thứ như đầu ra từ, hoặc đầu vào tới, thiết bị được "
               "cấp áp có thể được cung cấp cho các mục đích như truyền "
               "thông tin hoặc điều khiển hoạt động của thiết bị. Điều này "
               "thường được thực hiện bằng cách cô lập các rơ le hoặc bằng "
               "cách làm cho các mạch này an toàn nội tại. Trong trường hợp "
               "sau, cần lưu ý rằng mặc dù an toàn nội tại không nhất thiết "
               "phải được duy trì khi thiết bị được cấp áp đang được cấp "
               "điện, các đặc tính an toàn nội tại của nó không được bị hư "
               "hại bởi tình huống này (ví dụ bằng cách cấp ngược dòng điện "
               "vào các thiết bị rào chắn và gây hư hại cho các linh kiện an "
               "toàn của chúng), và các mạch như vậy sẽ cần được tách khỏi "
               "các mạch an toàn nội tại khác và các mạch không an toàn nội "
               "tại."))

    b.append(h4("Thổi rửa ban đầu", "Initial purging"))
    b.append(p("Lưu lượng khí bảo vệ nên được thiết lập ở mức ít nhất tương "
               "đương với lưu lượng tối thiểu yêu cầu bởi tài liệu chứng "
               "nhận/phê duyệt. Ngoài ra, áp suất bên trong vỏ bọc và hệ "
               "thống ống dẫn của nó phải được thiết lập ở mức cao hơn mức "
               "tối thiểu 50 N/m² và thấp hơn áp suất tối đa chấp nhận được "
               "quy định cho vỏ bọc. Việc tính thời gian thổi rửa có thể bắt "
               "đầu khi tất cả các điều kiện này được đáp ứng."))
    b.append(note("<b>Lưu ý về ranh giới trang trong mục 'Thổi rửa ban đầu'.</b> "
                  "Đoạn bắt đầu trên trang in 554 bằng '...the pressure inside "
                  "the enclosure and its ducting must be' và tiếp tục trên "
                  "trang in 555 bằng 'established to be above the 50 N/m² "
                  "minimum...'. Hai nửa được gộp thành một đoạn liên tục."))
    b.append(p("Nếu trong thời gian thổi rửa, lưu lượng khí bảo vệ giảm xuống "
               "dưới mức tối thiểu quy định, thiết bị phát hiện lưu lượng nên "
               "khởi động việc dừng thổi rửa và việc thổi rửa không được bắt "
               "đầu lại cho đến khi các tiêu chí thổi rửa được thiết lập lại. "
               "Việc tính thời gian thổi rửa sau đó nên bắt đầu lại từ số "
               "không. Tương tự, nếu áp suất trong vỏ bọc giảm xuống dưới mức "
               "tối thiểu quy định hoặc tăng lên trên áp suất quá mức tối đa "
               "cho phép, việc thổi rửa nên được dừng và chỉ khởi động lại khi "
               "các điều kiện đúng được thiết lập lại. Ngoài ra, trong "
               "trường hợp quá áp của vỏ bọc hoặc hệ thống ống dẫn, vỏ bọc "
               "(và nếu cần, hệ thống ống dẫn riêng) nên được thông hơi hoặc "
               "nguồn cung cấp khí của nó được loại bỏ để ngăn ngừa hư hỏng."))
    b.append(p("Các mạch điện bên trong vỏ bọc phải tiếp tục được cô lập khỏi "
               "mọi nguồn cung cấp và các mạch điện không được bảo vệ khác "
               "(các mạch không được bảo vệ chống nổ bằng cách khác) trong "
               "suốt giai đoạn thổi rửa này."))
    b.append(note("<b>Lưu ý về cách ghi '50 N/m²'.</b> Trang in cho thấy "
                  "'50 N/m²' có dấu cách và số 2 ở dạng mũ; lớp văn bản thô "
                  "ghi '50N/m2' không dấu cách và số 2 thường. Cách đọc theo "
                  "trang in được dùng cho cả hai lần xuất hiện."))

    b.append(h4("Vận hành bình thường", "Normal operation"))
    b.append(p("Khi việc thổi rửa đã hoàn tất và rơ le trễ thời gian hoặc thiết "
               "bị định thời khác cho biết điều đó, thì với điều kiện lưu "
               "lượng và áp suất vẫn nằm trong các mức chấp nhận được, cửa ra "
               "của vỏ bọc được đóng lại (trong trường hợp cấp áp với bù rò "
               "rỉ) hoặc được thu nhỏ lại (trong trường hợp cấp áp với dòng "
               "chảy liên tục của khí bảo vệ). Tại thời điểm này, với điều "
               "kiện áp suất bên trong vẫn nằm trong các giới hạn của nó và, "
               "trong trường hợp dòng chảy liên tục, lưu lượng cao hơn mức "
               "tối thiểu quy định cho vận hành bình thường, các mạch điện "
               "bên trong vỏ bọc có thể được cấp điện và các mạch thông tin "
               "khác đã được cấp điện (chẳng hạn như các mạch điều khiển và "
               "truyền thông tin đã bị cô lập) có thể được kết nối lại."))

    b.append(h4("Hành động khi có sự cố trong hệ thống",
                "Actions on faults in the system"))
    b.append(p("Nếu áp suất bên trong vỏ bọc giảm xuống dưới mức tối thiểu "
               "50 N/m² hoặc lưu lượng, trong trường hợp vỏ bọc có dòng chảy "
               "liên tục của khí bảo vệ, giảm xuống dưới mức tối thiểu chấp "
               "nhận được, các thiết bị giám sát nên nhận diện điều này."))
    b.append(p("Trong mọi trường hợp (cả nơi vỏ bọc không có vật liệu dễ cháy "
               "được đưa vào và nơi có giải phóng thông thường hạn chế và bất "
               "kỳ giải phóng bất thường nào), hành động cần thực hiện khi "
               "nhận diện được điều này được cho trong Bảng 19.5. Yêu cầu chỉ "
               "báo động đối với thiết bị phù hợp cho Vùng 2 mà không cô lập "
               "chỉ áp dụng cho thiết bị tương thích Vùng 2 (tức là thiết bị "
               "Loại 'N' và thiết bị công nghiệp không phát tia lửa được lựa "
               "chọn phù hợp) chứ không phải cho mọi thiết bị không phát tia "
               "lửa. Điều này cũng chỉ có thời hạn hạn chế và nếu không thể "
               "khôi phục cấp áp trong một thời gian ngắn (khoảng bốn giờ) "
               "thì phải thực hiện cô lập. Trong trường hợp này, việc cô lập "
               "có thể là tự động hoặc thủ công thay vì chỉ tự động như "
               "trường hợp yêu cầu cô lập ngay lập tức."))
    b.append(note("<b>Lưu ý về cách viết 'Type \'N\' apparatus'.</b> Bản in dùng "
                  "dấu nháy đơn quanh 'N'. Cách viết này được giữ nguyên "
                  "trong bản tiếng Anh; bản tiếng Việt dùng 'Loại \'N\''."))

    # Table 19.5 (printed p.556 / PDF 577).
    b.append(table(T2.HEAD195_VI, T2.ROWS195_VI, T2.CAPTION195_VI))
    b.append(note(T2.NOTE195_VI))
    b.append(note("<b>Lưu ý về nhaption của Bảng 19.5.</b> Bản in ghi "
                  "'pressur-ized' bị gãy dòng ở giữa từ; lớp văn bản thô có "
                  "ký tự gạch ngang mềm. Tiêu đề bảng dùng dạng không gãy "
                  "'pressurized'."))
    b.append(p("Ở những tình huống cần cô lập (ngay lập tức hoặc trì hoãn) mà "
               "không thể cô lập thiết bị thì không được chấp nhận miễn bỏ "
               "yêu cầu này. Do đó, phải dùng một phương pháp cấp áp đáng tin "
               "cậy hơn, chẳng hạn như dùng nguồn cấp áp chính và nguồn dự "
               "phòng, với việc cô lập không cần thiết trừ khi cả hai nguồn "
               "cùng hỏng. Nếu điều này là không thể thì kỹ thuật cấp áp là "
               "không thể áp dụng được."))

    # 19.7 (printed p.556 / PDF 577).
    b.append(h3("19.7 Nhiều vỏ bọc", "19.7 Multiple enclosures"))
    b.append(p("Về nguyên tắc, không có gì ngăn cản việc cấp áp cho nhiều vỏ "
               "bọc từ cùng một nguồn, miễn là không có hành động liên quan "
               "đến bất kỳ vỏ bọc nào trong số đó gây ra việc bất kỳ vỏ bọc "
               "nào khác trong nhóm vượt quá bất kỳ yêu cầu về áp "
               "suất/lưu lượng nào được áp dụng cho chúng. Điều này thường "
               "loại trừ việc kết nối tuần tự các vỏ bọc và tuân theo các "
               "yêu cầu sau:"))
    b.append(note("<b>Lưu ý về cụm 'in principal'.</b> Bản in ghi 'There is "
                  "nothing in principal to prevent' (lỗi chính tả của 'in "
                  "principle'). Cách viết này được giữ nguyên trong bản "
                  "tiếng Anh; bản tiếng Việt dùng nghĩa đúng."))
    b.append(p("1. Việc mở bất kỳ cửa hoặc nắp nào trong bất kỳ vỏ bọc nào phải "
               "có trước đó việc cô lập thủ công hoặc tự động vỏ bọc cụ thể "
               "đó. (Khuyến nghị rằng hành động này nên là tự động bất cứ khi "
               "nào có thể, thường được thực hiện bởi một công tắc cảm nhận "
               "việc mở cửa ngay khi bắt đầu mở, từ đó đảm bảo cô lập xảy ra "
               "trước khi cửa mở hoàn toàn). Nếu còn nhiệt dư trong vỏ bọc, nó "
               "sẽ được gắn nhãn với thời gian tối thiểu trước khi có thể bắt "
               "đầu mở, và trong những trường hợp đó việc cô lập sẽ cần được "
               "thực hiện thủ công."))
    b.append(p("2. Áp suất và lưu lượng trong các vỏ bọc khác của nhóm không "
               "bị ảnh hưởng đến mức vượt quá các giới hạn thích hợp, và các "
               "thông số của chúng tiếp tục được giám sát hiệu quả."))
    b.append(p("3. Khi bất kỳ vỏ bọc nào trong nhóm đã được giảm áp, nó phải "
               "trải qua toàn bộ chu trình thổi rửa sau khi cấp áp được khôi "
               "phục và trước khi thiết bị điện được bao bọc trong đó được "
               "cấp điện lại và các mạch điện không được bảo vệ khác được "
               "kết nối lại."))

    # 19.8 (printed p.557 / PDF 578) - Fig. 19.5 at the reference point.
    b.append(h3("19.8 Hệ thống điều khiển cấp áp điển hình",
                "19.8 Typical pressurization control system"))
    b.append(note("<b>Lưu ý về số tiêu đề 19.8.</b> Lớp văn bản thô đọc nhầm "
                  "thành '1 9.8' với dấu cách thừa; trang in cho thấy '19.8'. "
                  "Số đúng từ trang in được dùng."))
    b.append(fig(5, F.fig_f1905()))
    b.append(p("Một hệ thống điều khiển cấp áp điển hình được cho trong Hình "
               "19.5. Cần lưu ý rằng thiết bị giám sát lưu lượng phải nằm "
               "trong ống dẫn xả hoặc rất gần đó để đảm bảo nó giám sát lưu "
               "lượng rời khỏi vỏ bọc. Khi hệ thống ống dẫn xả dài, nó cần ở "
               "gần van đóng sau khi thổi rửa hoặc bộ tiết lưu điều khiển "
               "lưu lượng vận hành để đảm bảo nó nhận diện được rò rỉ trong "
               "hệ thống ống dẫn. Tương tự, chỉ báo áp suất thấp cần nhận "
               "diện việc cấp áp của ống dẫn xả cũng như của vỏ bọc khi vỏ "
               "bọc dài."))

    # 19.9 (printed p.557-558 / PDF 578-579).
    b.append(h3("19.9 Vỏ bọc được cấp áp trong rủi ro bụi",
                "19.9 Pressurized enclosures in dust risks"))
    b.append(p("Các lắp đặt nên tuân thủ các yêu cầu áp dụng cho lắp đặt trong "
               "khu vực rủi ro khí/hơi ở Vùng 21 và các yêu cầu cho lắp đặt ở "
               "Vùng 1, và những yêu cầu cho Vùng 22 với các yêu cầu của Vùng "
               "2. Ngoài ra, hệ thống ống dẫn được dùng trong bất kỳ lắp đặt "
               "nào phải đảm bảo rằng, mặc dù vỏ bọc có thể không duy trì được "
               "IP6X (đối với Vùng 21) hoặc IP5X cho (Vùng 22) sau khi mất áp "
               "khi hệ thống ống dẫn không còn được cấp áp, vẫn có các nắp "
               "đậy ngăn hiệu quả sự xâm nhập của bụi bằng cách đóng các lỗ "
               "mở đầu ra. Bản thân các ống dẫn phải, với ngoại lệ là các đầu "
               "ra của chúng, đáp ứng các yêu cầu về tính toàn vẹn của vỏ bọc "
               "này."))
    b.append(note("<b>Lưu ý về ranh giới trang trong mục 19.9.</b> Đoạn bắt "
                  "đầu trên trang in 557 bằng '...closures are present which' "
                  "và tiếp tục trên trang in 558 bằng 'effectively prevent the "
                  "ingress of dust...'. Hai nửa được gộp thành một đoạn liên "
                  "tục."))
    b.append(note("<b>Lưu ý về cách ghi IP.</b> Bản in ghi 'IP6X (for Zone 21) "
                  "or IP5X for (Zone 22)' với chữ 'for' thừa trước ngoặc đơn "
                  "thứ hai. Cách viết này được giữ nguyên trong bản tiếng "
                  "Anh; bản tiếng Việt dùng nghĩa đúng."))

    # Table 19.6 (printed p.558 / PDF 579).
    b.append(table(T2.HEAD196_VI, T2.ROWS196_VI, T2.CAPTION196_VI))
    b.append(note(T2.NOTE196_VI))
    b.append(note("<b>Lưu ý về Bảng 19.6.</b> Bản in dùng 'alarm (Note)' viết "
                  "thường ở hàng thứ ba, 'Alarm and Isolate' với 'I' hoa ở "
                  "hàng thứ hai, và 'isolation is also, necessary' với dấu "
                  "phẩy lẻ sau 'also'. Tất cả được giữ nguyên trong nội dung "
                  "bảng tiếng Anh."))

    # 19.10 opening (printed p.558 / PDF 579). The three numbered
    # considerations belong to module D and are not duplicated here.
    b.append(h3("19.10 Nhà phân tích", "19.10 Analyser houses"))
    b.append(p("Nhà phân tích đã trở nên rất phổ biến trong khoảng thập kỷ qua. "
               "Đây là những tòa nhà nhỏ, thường được chế tạo sẵn, trong đó "
               "lắp đặt nhiều dụng cụ và máy phân tích và được nhân sự thường "
               "xuyên vào tiếp cận. Chúng phổ biến ở những nơi thực hiện các "
               "quá trình phân tích phức tạp hơn, đòi hỏi thiết bị không nhất "
               "thiết phù hợp để lắp đặt ngoài trời. Nhà phân tích được cấp áp "
               "để ngăn không cho bất kỳ bầu không khí nổ bên ngoài nào xâm "
               "nhập vào nhà, từ đó cho phép sử dụng thiết bị điện thông "
               "thường. Tuy nhiên, chúng cũng thường có vật liệu dễ cháy được "
               "đưa vào các máy phân tích bên trong, và những thứ này cấu "
               "thành các nguồn giải phóng bên trong, đồng thời có thể ảnh "
               "hưởng đến khu vực nguy hiểm bên ngoài bằng cách giải phóng "
               "bầu không khí nổ vào khu vực đó. Có ba yếu tố cần xem xét:"))
    b.append(note("<b>Lưu ý về viết hoa 'Analyser Houses'.</b> Trang in dùng "
                  "chữ 'H' hoa trong cụm mở đầu 'Analyser Houses have become...', "
                  "trong khi các chỗ khác dùng 'Analyser houses'. Sự không "
                  "nhất quán này được giữ nguyên trong bản tiếng Anh."))

    return "".join(b)


def body_en():
    b = []

    # Printed p.552 (PDF 573) - continuation of 19.5.1, items 3-5.
    b.append(p("3. The recognition by the control system of overpressure and "
               "isolation of the electrical supplies and connections, while "
               "at the same time its venting of the enclosure to prevent "
               "damage (particularly important in the case of pressurization "
               "with compressed air or inert gas)."))
    b.append(p("4. It is normally not possible for the manufacturer to define "
               "the ducting used in all installations but where this happens "
               "there must also be a specified maximum overpressure, and this "
               "overpressure must be monitored to allow action to be taken if "
               "the overpressure is exceeded."))
    b.append(p("5. The manufacturer is responsible for provision of purge time "
               "control provision with variability to permit adjustment to "
               "take account of additional time necessary to purge the "
               "ducting."))
    b.append(p("The user is then responsible for:"))
    b.append(p("1. Calculating the additional amount of inert gas or air "
               "necessary to purge the inlet piping or ducting and adding "
               "this to the purge time setting."))
    b.append(p("2. The provision of appropriate ducting unless this has been "
               "provided by the manufacturer. This ducting must be capable of "
               "withstanding the necessary overpressure."))
    b.append(p("3. The provision of secondary devices, such as secondary "
               "electrical shut-down systems, where these are not provided "
               "with the apparatus supplied by the manufacturer."))

    # 19.5.2 (printed p.552 / PDF 573).
    b.append(h3("19.5.2 Manufacturer provision of control devices only",
                "19.5.2 Manufacturer provision of control devices only"))
    b.append(p("The responsibilities of the manufacturer are as follows:"))
    b.append(p("1. Provision of a purge flow rate monitoring device."))
    b.append(p("2. Provision of an enclosure minimum overpressure monitoring "
               "device (where this is in the enclosure and the exhaust "
               "ducting has significant volume, a second device needs to be "
               "provided by the user for the exit ducting)."))
    b.append(p("3. Provision of a maximum overpressure monitoring device if "
               "necessary. This is usually only necessary where compressed "
               "inert gas or air is used as the pressurization gas."))
    b.append(p("4. Provision of a variable timer to permit the user to allow "
               "the purge time necessary for the pressurized enclosure, its "
               "inlet piping or ducting, and its outlet ducting."))
    b.append(p("5. Provision of the necessary information to allow the user to "
               "use the pressurized enclosure. In this case the purge "
               "procedure and timing need to be supplied, together with "
               "information on the electrical circuits which need to be "
               "isolated when the enclosure is not pressurized."))

    # Printed p.553 (PDF 574) - alternate lead-in, then 19.5.3.
    b.append(p("The user then is responsible for:"))
    b.append(note("<b>Note on the lead-in wording.</b> Printed p.552 reads "
                  "'The user is then responsible for:' while printed p.553 "
                  "reads 'The user then is responsible for:' (inverted word "
                  "order). Both printed variants are retained in the English "
                  "text."))
    b.append(p("All other devices such as the actuators which provide alarms "
               "and shut-down and the pressure detectors which monitor "
               "overpressure and underpressure in the ducting."))

    b.append(h3("19.5.3 Manufacturer provision of control information only",
                "19.5.3 Manufacturer provision of control information only"))
    b.append(p("In this case it is only necessary for the manufacturer to "
               "provide the necessary information to allow the user to select "
               "and construct the necessary monitors and control system. This "
               "information must include (as a minimum):"))
    b.append(p("1. Minimum level of overpressure necessary in both enclosure "
               "and ducting during both purge and normal service."))
    b.append(p("2. Maximum level of overpressure permissible in both enclosure "
               "and ducting during purge and normal service."))
    b.append(p("3. Minimum required flow of protective gas/air for purging and "
               "leakage compensation or continuous flow."))

    # Table 19.4 (printed p.553 / PDF 574).
    b.append(table(T2.HEAD194_EN, T2.ROWS194_EN, T2.CAPTION194_EN))
    b.append(note(T2.NOTE194_EN))
    b.append(note("<b>Note on the dangling reference in Table 19.4.</b> The "
                  "third row label of Table 19.4 cites 'Notes 2, 3 and 4' but "
                  "only three notes (1, 2 and 3) are printed. No Note 4 "
                  "appears in print; the dangling reference is retained as "
                  "printed."))
    b.append(note("<b>Note on the notes of Table 19.4.</b> The raw text layer "
                  "garbles the closing phrase of Note 2 as 'initid state'; the "
                  "render shows 'initial state'. In addition, Note 3 ends with "
                  "'...the enclosure must return to its initial state' without "
                  "a terminal full stop. The readings from the render are "
                  "used in the table content."))

    # Printed p.554 (PDF 575) - the 19.5.3 list continues.
    b.append(note("<b>Note on the page boundary in the 19.5.3 list.</b> Items "
                  "1–3 of the minimum-information list appear on printed p.553, "
                  "while items 4–5 appear on printed p.554. The two halves are "
                  "joined into one continuous list."))
    b.append(p("4. Details of electrical circuits which need to be isolated "
               "when pressurization is not present."))
    b.append(p("5. Sequence chart for pressurization system control (see Table "
               "19.4)."))

    # 19.6 (printed p.554 / PDF 575).
    b.append(h3("19.6 Purge gas and operation of control system (gas, vapour "
                "and mist risks)",
                "19.6 Purge gas and operation of control system (gas, vapour "
                "and mist risks)"))
    b.append(h3("19.6.1 Gases used", "19.6.1 Gases used"))
    b.append(p("The gas used for pressurization should be normal air or its "
               "fabricated compressed equivalent (e.g., cylinders of 21 per "
               "cent oxygen in nitrogen) or inert gas containing less than "
               "0.1 per cent oxygen. For the purposes of temperature "
               "classification the temperature of these gases should be not "
               "exceed 40°C or any other ambient temperature which is "
               "specified for the apparatus in accordance with BS/EN 50014⁷."))
    b.append(note("<b>Note on BS/EN 50014 and the grammar.</b> The render shows "
                  "'50014' with a raised superscript 7 (BS/EN 50014⁷); the raw "
                  "text layer fuses the 7 inline ('500147'). The print also "
                  "reads 'should be not exceed 40°C'; the English retains the "
                  "printed wording, while the Vietnamese follows the intended "
                  "meaning."))

    b.append(h3("19.6.2 Basic operation of pressurization system",
                "19.6.2 Basic operation of pressurization system"))
    b.append(p("The basic operation of the pressurization control system is to "
               "ensure that there is sufficient pressure and flow of "
               "protective gas at all times and that if this is not so, or the "
               "enclosure reaches a pressure above that for which it is "
               "designed, then alarms are provided to alert personnel and any "
               "necessary shut-down actions are taken. The basic cycle is "
               "given in Table 19.4."))

    b.append(h4("Initial state", "Initial state"))
    b.append(p("The enclosure must initially be isolated from all electrical "
               "circuits which are not otherwise explosion protected and this "
               "includes such things as outputs from, or inputs to, the "
               "pressurized apparatus which may be provided for such things "
               "as intelligence transfer or control of apparatus operation. "
               "This is usually done by isolating relays or by making these "
               "circuits intrinsically safe. In the latter case it should be "
               "noted that while intrinsic safety need not be maintained while "
               "the pressurized apparatus is energized its intrinsic safety "
               "features must not be damaged by this situation (for instance "
               "by back feeding currents to barrier devices and causing damage "
               "to their safety components), and such circuits will need to be "
               "separated from other intrinsically safe circuits and "
               "non-intrinsically safe circuits."))

    b.append(h4("Initial purging", "Initial purging"))
    b.append(p("The protective gas flow should be established at a rate at "
               "least equivalent to the minimum flow required by the "
               "certification/approval documentation. In addition, the "
               "pressure inside the enclosure and its ducting must be "
               "established to be above the 50 N/m² minimum and below the "
               "maximum acceptable pressure specified for the enclosure. The "
               "purge timing may begin when all of these conditions are met."))
    b.append(note("<b>Note on the page boundary in 'Initial purging'.</b> The "
                  "paragraph starts on printed p.554 with '...the pressure "
                  "inside the enclosure and its ducting must be' and continues "
                  "on printed p.555 with 'established to be above the 50 N/m² "
                  "minimum...'. The two halves are joined into one continuous "
                  "paragraph."))
    b.append(p("If during the purge time the flow of protective gas falls "
               "below the minimum figure specified, the flow detection device "
               "should initiate a cessation of purge and purging should not "
               "again begin until the purge criteria are re-established. The "
               "purge timing should then begin again from zero. Likewise if "
               "the pressure in the enclosure falls below the minimum "
               "specified figure or rises above the maximum permitted "
               "overpressure the purge should be shut down and restarted only "
               "when the correct conditions have been re-established. "
               "Additionally, in the case of overpressurization of the "
               "enclosure or ducting, the enclosure (and, if necessary, the "
               "ducting separately) should be vented or its supply of gas "
               "removed to prevent damage."))
    b.append(p("The electrical circuits within the enclosure must remain "
               "isolated from all supplies and other unprotected electrical "
               "circuits (circuits not otherwise explosion protected) during "
               "this purge period."))
    b.append(note("<b>Note on the '50 N/m²' notation.</b> The render shows "
                  "'50 N/m²' with a space and a raised 2; the raw text layer "
                  "reads '50N/m2' with no space and a flat 2. The render "
                  "reading is used for both occurrences."))

    b.append(h4("Normal operation", "Normal operation"))
    b.append(p("When the purge has been completed and the time delay relay or "
               "other timing device indicates this to be so then, provided "
               "the flow and pressure conditions remain within those "
               "acceptable, the outlet of the enclosure is closed (in the "
               "case of pressurization with leakage compensation) or reduced "
               "in size (in the case of pressurization with continuous flow of "
               "protective gas). At this time provided the internal pressure "
               "remains within its limits and, in the case of continuous flow, "
               "the flowrate is above the minimum specified for normal "
               "operation, the electrical circuits within the enclosure may "
               "be energized and the other energized intelligence connected "
               "circuits (such as control and intelligence transmission "
               "circuits which were isolated) may be reconnected."))

    b.append(h4("Actions on faults in the system",
                "Actions on faults in the system"))
    b.append(p("If the pressure inside the enclosure falls below the minimum "
               "of 50 N/m² or the flow, in the case of enclosures with "
               "continuous flow of protective gas, falls below its acceptable "
               "minimum, the monitoring devices should identify this."))
    b.append(p("In all cases (both where the enclosure does not have flammable "
               "materials fed into it and where it does have limited normal "
               "and any abnormal release) the action required on this "
               "identification is given in Table 19.5. The alarm-only "
               "requirement for apparatus suitable for Zone 2 without "
               "isolation refers only to Zone 2 compatible apparatus (i.e., "
               "Type 'N' apparatus and suitably selected industrial "
               "non-sparking apparatus) and not to all non-sparking apparatus. "
               "It is also only of limited term and if the pressurization "
               "cannot be restored in a short time (say four hours) then "
               "isolation must take place. In this case it can be automatic or "
               "manual rather than automatic only as is the case with "
               "immediate isolation requirements."))
    b.append(note("<b>Note on 'Type 'N' apparatus'.</b> The print uses single "
                  "quotation marks around 'N'. This is retained in the "
                  "English text."))

    # Table 19.5 (printed p.556 / PDF 577).
    b.append(table(T2.HEAD195_EN, T2.ROWS195_EN, T2.CAPTION195_EN))
    b.append(note(T2.NOTE195_EN))
    b.append(note("<b>Note on the caption of Table 19.5.</b> The print breaks "
                  "'pressur-ized' across lines; the raw text layer carries a "
                  "soft-hyphen glyph. The caption uses the unbroken form "
                  "'pressurized'."))
    b.append(p("Where it is not possible to isolate apparatus in situations "
               "where isolation (either immediately or delayed) is necessary "
               "it is not acceptable to waive this requirement. Thus some "
               "more reliable pressurization method, such as the use of main "
               "and standby pressurization supplies, must be used with "
               "isolation not necessary unless both supplies fail. If this is "
               "not possible then the technique of pressurization is not "
               "possible."))

    # 19.7 (printed p.556 / PDF 577).
    b.append(h3("19.7 Multiple enclosures", "19.7 Multiple enclosures"))
    b.append(p("There is nothing in principal to prevent several enclosures "
               "from being pressurized from the same source provided that no "
               "action in respect of any one of the enclosures results in any "
               "other enclosures in the group exceeding any of the "
               "pressure/flow requirements applied to them. This normally "
               "precludes serial connection of enclosures and is subject to "
               "the following requirements:"))
    b.append(note("<b>Note on 'in principal'.</b> The print reads 'There is "
                  "nothing in principal to prevent' (a typo for 'in "
                  "principle'). The printed wording is retained in the "
                  "English text; the Vietnamese follows the intended "
                  "meaning."))
    b.append(p("1. Opening of any door or cover in any one of the enclosures is "
               "preceded by manual or automatic isolation of that particular "
               "enclosure. (It is recommended that this action be automatic "
               "wherever it is possible, usually executed by a switch which "
               "senses the opening of the door as soon as opening is started "
               "thus ensuring isolation occurs before the door is fully "
               "open). If there is residual heat in the enclosure it will be "
               "marked with the minimum time before which opening can "
               "commence and in such circumstances isolation will need to be "
               "manual."))
    b.append(p("2. The pressures and flow rates in the other enclosures in the "
               "group are not affected to the extent that they exceed the "
               "appropriate limits and their parameters continue to be "
               "monitored effectively."))
    b.append(p("3. When any enclosure in the group has been de-pressurized it "
               "must go through its entire purge cycle after pressurization "
               "is restored and before the electrical equipment enclosed is "
               "re-energized and other unprotected electrical circuits "
               "reconnected."))

    # 19.8 (printed p.557 / PDF 578) - Fig. 19.5 at the reference point.
    b.append(h3("19.8 Typical pressurization control system",
                "19.8 Typical pressurization control system"))
    b.append(note("<b>Note on the 19.8 heading number.</b> The raw text layer "
                  "reads '1 9.8' with a spurious space; the render shows "
                  "'19.8'. The render reading is used."))
    b.append(fig(5, F.fig_f1905()))
    b.append(p("A typical pressurization control system is shown in Fig. 19.5. "
               "It will be noted that the flow monitor device needs to be in "
               "the exhaust duct or very close thereto to ensure that it "
               "monitors the flow leaving the enclosure. Where the exhaust "
               "ducting is long it needs to be close to the valve which closes "
               "after purging or the restrictor which controls operational "
               "flow to ensure that it identifies leakage in the ducting. "
               "Likewise, the low pressure indicator needs to identify the "
               "pressurization of the exhaust duct as well as the enclosure "
               "where the latter is long."))

    # 19.9 (printed p.557-558 / PDF 578-579).
    b.append(h3("19.9 Pressurized enclosures in dust risks",
                "19.9 Pressurized enclosures in dust risks"))
    b.append(p("Installations should comply with the requirements applied to "
               "gas/vapour risk areas installations in Zone 21 and with "
               "requirements for installations in Zone 1, and those for Zone "
               "22 with Zone 2 requirements. In addition the ducting used in "
               "any installation must ensure that, although the enclosure may "
               "not remain IP6X (for Zone 21) or IP5X for (Zone 22) after "
               "pressure failure when the ducting is no longer pressurized "
               "closures are present which effectively prevent the ingress of "
               "dust by closure of outlet apertures. The ducts themselves "
               "must, with the exception of their outlets, satisfy these "
               "enclosure integrity requirements."))
    b.append(note("<b>Note on the page boundary in 19.9.</b> The paragraph "
                  "starts on printed p.557 with '...closures are present "
                  "which' and continues on printed p.558 with 'effectively "
                  "prevent the ingress of dust...'. The two halves are joined "
                  "into one continuous paragraph."))
    b.append(note("<b>Note on the IP notation.</b> The print reads 'IP6X (for "
                  "Zone 21) or IP5X for (Zone 22)' with an extra 'for' before "
                  "the second parenthetical. The printed wording is retained "
                  "in the English text; the Vietnamese follows the intended "
                  "meaning."))

    # Table 19.6 (printed p.558 / PDF 579).
    b.append(table(T2.HEAD196_EN, T2.ROWS196_EN, T2.CAPTION196_EN))
    b.append(note(T2.NOTE196_EN))
    b.append(note("<b>Note on Table 19.6.</b> The print uses lowercase "
                  "'alarm (Note)' in the third row, 'Alarm and Isolate' with a "
                  "capital 'I' in the second row, and 'isolation is also, "
                  "necessary' with a stray comma after 'also'. All are "
                  "retained in the English table content."))

    # 19.10 opening (printed p.558 / PDF 579). The three numbered
    # considerations belong to module D and are not duplicated here.
    b.append(h3("19.10 Analyser houses", "19.10 Analyser houses"))
    b.append(p("Analyser Houses have become very common over the last decade "
               "or so. These are small, usually prefabricated, buildings into "
               "which several instruments and analysers are fitted and which "
               "are regularly accessed by personnel. They are common where "
               "more sophisticated analytical processes are carried out, "
               "requiring apparatus which is not necessarily appropriate to "
               "outdoor mounting. Analyser houses are pressurized to prevent "
               "any external explosive atmosphere from entering the house "
               "thus permitting the use of normal electrical apparatus. They "
               "also, however, normally have flammable materials fed into "
               "analysers within them and these constitute internal sources "
               "of release, and can have an effect on the external hazardous "
               "area by release of explosive atmosphere into that area. There "
               "are three considerations:"))
    b.append(note("<b>Note on the capitalisation of 'Analyser Houses'.</b> The "
                  "render uses a capital 'H' in the opening phrase 'Analyser "
                  "Houses have become...', while other occurrences read "
                  "'Analyser houses'. The inconsistency is retained in the "
                  "English text."))

    return "".join(b)
