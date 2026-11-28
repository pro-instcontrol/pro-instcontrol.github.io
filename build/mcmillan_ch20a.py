# -*- coding: utf-8 -*-
"""McMillan Ch.20 prose module A — printed pp. 566-573 (PDF pp. 587-594).

Chapter opening and the four installation considerations; 20.1 Standards and
Codes; 20.2 Basic installation requirements; 20.3 Cables, conduits and
conductors (20.3.1-20.3.6); and the opening of 20.4 Conductor terminations.
Figures 20.1-20.2 and Tables 20.1-20.2. No chapter h2 (owned by the shell),
no reference list, no body eq() blocks. The 20.4 paragraph continues on
printed p.574 and belongs to module B.
"""
from mcmillan_common import h3, h4, p, note, fig, table
import mcmillanfig20 as F
import mcmillan_tbl20_1_2 as T1


def body_vi():
    b = []

    # ---- printed p.566: chapter opening. The chapter h2 is owned by the shell.
    b.append(p("<b>BS 5345, Part 4 (1977)</b><br><b>BS/EN 60079-14 (1997)</b>"))
    b.append(note("<b>Đặc điểm của nguyên bản: tiêu đề chương, dagger và "
                  "‘apparatus/associated apparatus’.</b> Tiêu đề in đậm nghiêng "
                  "gồm ba dòng được in là ‘Installation of intrinsically safe "
                  "apparatus/associated apparatus and intrinsically safe systems "
                  "†’, với một dagger mũ trên sau ‘systems’ và không có nội dung "
                  "chú thích trên trang; lớp văn bản PDF đọc dấu gạch chéo thành "
                  "‘l’ và dagger thành ‘7’. Hai dòng tiêu chuẩn căn giữa cũng "
                  "được in đậm. Bản tiếng Anh giữ nguyên hình thức in; bản tiếng "
                  "Việt dịch theo nghĩa dự định nhưng vẫn giữ các ký hiệu."))
    b.append(p("An toàn nội tại rất khác với các khái niệm bảo vệ khác ở chỗ nó "
               "không hoạt động bằng cách ngăn ngừa sự giải phóng năng lượng có "
               "khả năng gây cháy, ngăn ngừa sự xâm nhập của khí quyển nổ vào "
               "các sự giải phóng đó, hoặc kiểm soát các lần bắt lửa xảy ra khi "
               "các sự giải phóng đó xảy ra, mà bằng cách ngăn năng lượng có khả "
               "năng gây cháy đi vào khu vực nguy hiểm và kiểm soát năng lượng "
               "được tích trữ trong khu vực nguy hiểm bởi các linh kiện điện có "
               "khả năng tích trữ năng lượng, chẳng hạn như cuộn cảm và tụ điện. "
               "Do đó, việc giải phóng năng lượng dưới dạng hồ quang hoặc tia lửa "
               "trong khí quyển nổ là được phép, và đặc điểm này quy định thực "
               "hành lắp đặt, cùng với thực tế là một số lắp đặt an toàn nội tại "
               "được phép ở Vùng 0 (và có lẽ ở Vùng 20 — xem Chương 15)."))
    b.append(p("Các lắp đặt an toàn nội tại cũng thường dựa trên thiết bị đo "
               "đạc hơn là trên các cơ sở điện. Hệ quả là, trong nhiều trường "
               "hợp, nếu không phải tất cả, người ta sử dụng cáp nhiều lõi mang "
               "nhiều hơn một mạch an toàn nội tại, việc lắp đặt tách thành các "
               "cáp riêng lẻ để cấp cho các mạch riêng lẻ ở một vị trí cụ thể tại "
               "mỗi đầu của bó cáp nhiều lõi. Hình 20.1 cho thấy cách điển hình "
               "lắp đặt các hệ thống thiết bị đo đạc và điều này cũng áp dụng "
               "cho các mạch an toàn nội tại."))
    b.append(p("Những đặc tính này đòi hỏi phải xem xét cẩn thận các đặc điểm "
               "sau của bất kỳ lắp đặt nào."))
    b.append(p("<b>1.</b> Bất kỳ sự xâm nhập nào vào mạch an toàn nội tại bởi "
               "năng lượng từ các mạch an toàn nội tại khác hoặc các mạch không "
               "an toàn nội tại đều có thể thêm năng lượng vào một mạch cụ thể "
               "và do đó có thể làm cho bất kỳ sự giải phóng năng lượng nào trở "
               "nên có khả năng gây cháy. Vì vậy, việc tách biệt các mạch an "
               "toàn nội tại khỏi các mạch khác là một yếu tố quan trọng cần "
               "xem xét cho dù các mạch đó là an toàn nội tại hay không an toàn "
               "nội tại."))
    b.append(p("<b>2.</b> Khi dòng điện sự cố chạy trong dây nối đất và dây "
               "liên kết trong điều kiện sự cố điện, các phần khác nhau của hệ "
               "thống cân bằng thế có thể ở các điện áp khác nhau. Mặc dù những "
               "khác biệt này không lớn và ít có tác động đối với các lắp đặt "
               "dùng các khái niệm bảo vệ khác,"))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘a potential equalization "
                  "systems’.</b> Bản in viết số nhiều ‘systems’ sau ‘a’; bản "
                  "tiếng Anh giữ nguyên, bản tiếng Việt dùng số tự nhiên "
                  "‘hệ thống cân bằng thế’."))

    # ---- printed p.567: Fig. 20.1, then the continuation of item 2, items 3-4.
    b.append(fig(1, F.fig_f2001()))
    b.append(p("chúng có thể đáng kể nếu cộng vào thế của một mạch an toàn nội "
               "tại và do đó các lắp đặt phải tính đến tình huống này."))
    b.append(p("<b>3.</b> Khả năng tích trữ năng lượng của thiết bị được chứng "
               "nhận/phê duyệt được xác định và có thể xác định được tính an "
               "toàn của nó. Bất kỳ năng lượng nào được tích trữ trong cáp liên "
               "kết có thể cộng vào tổng và do đó kết cấu cáp quan trọng hơn "
               "trong trường hợp này so với các lắp đặt không an toàn nội tại."))
    b.append(p("<b>4.</b> Các lắp đặt an toàn nội tại ở Vùng 0 (và khi có thể ở "
               "Vùng 20) đạt được mức độ toàn vẹn cao hơn nhiều so với các lắp "
               "đặt ở các Vùng có rủi ro thấp hơn. Những tác động của điều này "
               "phải được tính đến đối với các lắp đặt ở Vùng 0."))

    # ---- 20.1 (starts on printed p.567, continues on p.568).
    b.append(h3("20.1 Tiêu chuẩn và quy tắc", "20.1 Standards and Codes"))
    b.append(p("Do cách tiếp cận đặc thù, ranh giới giữa chế tạo và lắp đặt "
               "trong an toàn nội tại không rõ ràng như trường hợp của các khái "
               "niệm bảo vệ khác, ở chỗ các vấn đề lắp đặt, chẳng hạn như lựa "
               "chọn cáp và đầu cuối, cũng ảnh hưởng đến thiết kế thiết bị và "
               "hệ thống. Một số thông tin, đặc biệt là thông tin trong Tiêu "
               "chuẩn hệ thống an toàn nội tại, cũng là thông tin lắp đặt (ví "
               "dụ, việc lựa chọn loại cáp - A, B, C hoặc D - là vấn đề thiết "
               "kế hệ thống an toàn nội tại khi một hệ thống được chứng "
               "nhận/phê duyệt và cũng là vấn đề lắp đặt khi một hệ thống được "
               "tạo ra trên cơ sở các thông số của thiết bị được chứng "
               "nhận/phê duyệt và bản thân nó không được chứng nhận). Trong khi "
               "việc lắp đặt cơ bản hiện nằm trong Quy tắc thực hành, BS 5345, "
               "Part 4¹ (hiện đang được thay thế bằng BS/EN 60079-14²), thì "
               "thông tin liên quan cũng xuất hiện trong Tiêu chuẩn chế tạo "
               "thiết bị BS/EN 50020³ và tiền nhiệm của nó, BS 5501, Part 7 "
               "Part 9⁴."))
    b.append(note("<b>Đặc điểm của nguyên bản: các chỉ số trên chú thích ¹ ² ³ "
                  "⁴.</b> Bản in dùng các chỉ số trên sau BS 5345, Part 4, "
                  "BS/EN 60079-14, BS/EN 50020 và BS 5501, Part 7 Part 9; lớp "
                  "văn bản PDF đọc nhầm thành chữ số nối tiếp tên tiêu chuẩn "
                  "(‘Part 4l’, ‘BS/EN 600792’, ‘BS/EN 500203’, ‘Part 94’). Cả "
                  "hai bản giữ nguyên ký hiệu in; không có nội dung chú thích "
                  "trên các trang này."))

    # ---- printed p.568: 20.2.
    b.append(h3("20.2 Yêu cầu lắp đặt cơ bản", "20.2 Basic installation requirements"))
    b.append(p("Như với các khái niệm bảo vệ khác, thiết bị nên được lắp đặt ở "
               "nơi có thể tiếp cận và nhãn của chúng nhìn rõ để thuận tiện "
               "kiểm tra. Ngoài ra, mặc dù hư hỏng cơ học sẽ không dẫn đến giải "
               "phóng năng lượng có khả năng gây cháy, cần nhớ rằng các Tiêu "
               "chuẩn chế tạo không bao gồm yêu cầu nào về độ bền vỏ bọc và do "
               "đó, để đảm bảo vận hành tin cậy, nên chọn vị trí mà tại đó hư "
               "hỏng cơ học ít có khả năng xảy ra trừ khi đã chọn thiết bị có "
               "vỏ bọc đủ chắc chắn (xem Chương 17). Ngoài ra cần tính đến khả "
               "năng có môi trường khắc nghiệt mà thiết bị không được thiết kế "
               "cho. Đúng là hầu hết nhà sản xuất sẽ bao bọc thiết bị an toàn "
               "nội tại cho vị trí ngoài trời bình thường, nhưng phải nhớ rằng "
               "các thử nghiệm liên quan đến chứng nhận/phê duyệt thường không "
               "xác nhận điều này. Bên cạnh đó, nhiều thiết bị liên quan được "
               "thiết kế để dùng trong nhà trong phòng điều khiển hoặc tương "
               "tự."))
    b.append(p("Thiết bị liên quan dùng điện lưới cũng nên được lắp thêm bảo vệ "
               "quá tải ngắn mạch và bảo vệ sự cố lưới/đất thích hợp để đảm bảo "
               "rằng nếu xảy ra sự cố ở phần thiết bị có điện lưới, không xảy ra "
               "hồ quang liên tục hoặc nóng lên có thể ảnh hưởng bất lợi đến "
               "mạch an toàn nội tại."))
    b.append(p("Việc sử dụng các thiết bị rào chắn, dù loại đi-ốt zener song "
               "song hay các loại phức tạp hơn, trong đó một số có cách ly "
               "galvanic giữa các đầu vào hoặc đầu ra, hiện rất phổ biến và đa "
               "số lắp đặt sử dụng các thiết bị này. Các thiết bị rào chắn không "
               "cung cấp cách ly galvanic (ví dụ, rào chắn đi-ốt zener song "
               "song) hiện chiếm đa số và, trừ khi có biện pháp phòng ngừa, "
               "việc sử dụng các thiết bị này có thể gây nguy hiểm bằng cách "
               "tạo ra các kết nối không dự tính đến với hệ thống cân bằng thế "
               "và do đó tạo khả năng xâm nhập vào các mạch an toàn nội tại. Khi "
               "sử dụng các thiết bị như vậy, và khi sử dụng bất kỳ thiết bị "
               "liên quan nào khác không cung cấp cách ly galvanic khỏi nguồn "
               "lưới, thiết bị mà các đầu cuối vùng không nguy hiểm của chúng "
               "được nối vào phải cung cấp sự cách ly đó. Đủ điều kiện là bất kỳ "
               "thiết bị cấp nguồn lưới nào nối vào các đầu cuối vùng không "
               "nguy hiểm của chúng được cấp điện từ lưới qua máy biến áp hai "
               "cuộn dây (không phải auto transformer), và cuộn sơ cấp của máy "
               "biến áp đó được cầu chì phù hợp (cầu chì như yêu cầu trong sử "
               "dụng công nghiệp bình thường)."))

    # ---- printed p.569: 20.3, 20.3.1 and Table 20.1.
    b.append(h3("20.3 Cáp, ống dẫn và dây dẫn", "20.3 Cables, conduits and conductors"))
    b.append(p("Cáp và các dây dẫn liên kết dùng bên trong ống dẫn nên được "
               "chọn theo các yêu cầu nêu trong Chương 13 và 17, với sự chú ý "
               "đặc biệt đến các thông số phản kháng của cáp hoặc dây dẫn và "
               "khả năng nóng lên do dòng điện trong mạch. Đối với các nhà máy "
               "mới, các yếu tố này có thể đã được xem xét trong giai đoạn thiết "
               "kế khi cáp và dây dẫn ban đầu được lựa chọn, nhưng trong trường "
               "hợp cải tạo thì có thể không phải vậy vì ví dụ tuyến cáp nhiều "
               "lõi hiện có có thể được dùng để tiết kiệm. Cần kiểm tra lắp đặt "
               "để đảm bảo không có sai sót trong cả hai trường hợp."))
    b.append(p("Các mạch an toàn nội tại và không an toàn nội tại không được "
               "nối vào dây dẫn trong cùng một cáp, trừ trường hợp đặc biệt. "
               "(Lưu ý rằng, ví dụ, có thể dùng một mạch an toàn nội tại để "
               "giám sát phích cắm và ổ cắm sao cho nếu chúng bị tách ra thì "
               "các mạch không an toàn nội tại bên trong chúng được ngắt trước "
               "khi các chân tiếp điểm tách ra. Vấn đề này được đề cập sau "
               "trong chương này nhưng mạch an toàn nội tại trong trường hợp "
               "này không được trộn với các mạch an toàn nội tại khác.)."))

    b.append(h4("20.3.1 Nhiệt độ dây dẫn", "20.3.1 Conductor temperature"))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘20.3.1’ bị OCR đọc thành "
                  "‘20.3.7’.</b> Bản in ghi 20.3.1; lớp văn bản PDF ghi 20.3.7 "
                  "nhưng chuỗi đánh số không có mục 20.3.7. Cả hai bản dùng "
                  "20.3.1 theo bản in."))
    b.append(p("Dây dẫn của cáp và dây dẫn luồn trong ống không khác với dây "
               "dẫn bên trong thiết bị và kích thước dây dẫn (kể cả kích "
               "thước của lớp màn hình nếu có) nên đáp ứng các yêu cầu đối với "
               "dây dẫn bên trong thiết bị (xem Bảng 20.1)"))
    b.append(table(T1.HEAD201_VI, T1.ROWS201_VI, T1.CAPTION201_VI))
    b.append(note(T1.NOTE201_VI))

    # ---- printed p.570: 20.3.2 and Table 20.2.
    b.append(h4("20.3.2 Độ tự cảm và điện dung", "20.3.2 Inductance and capacitance"))
    b.append(p("Cách bố trí cáp hoặc dây dẫn sẽ đã được lựa chọn để đảm bảo "
               "khả năng tích trữ năng lượng của nó không ảnh hưởng bất lợi đến "
               "an toàn nội tại và điều này thường liên quan đến tỷ lệ "
               "inductance/resistance và điện dung. (Bản thân độ tự cảm thường "
               "không được dùng làm thông số lựa chọn, trừ khi tỷ lệ "
               "inductance/resistance chấp nhận được trong mạch quá thấp đến "
               "mức không thể dùng với cấu hình dây dẫn tiêu chuẩn, như có thể "
               "xảy ra trong các mạch dòng cao.) Điện dung giữa các dây dẫn của "
               "mạch có thể dựa trên các hỏng hóc gây nối liền các dây dẫn với "
               "nhau, vì điều này làm tăng điện dung và do đó tăng năng lượng "
               "tích trữ, thay vì làm giảm năng lượng tích trữ như thường xảy "
               "ra với độ tự cảm do sự phân chia dòng điện. (Điều này thường "
               "chỉ là vấn đề trong các mạch dùng màn hình chắn, dùng nhiều hơn "
               "hai dây dẫn hoặc dẫn qua cáp nhiều lõi có thể xảy ra sự cố - "
               "xem Chương 13). Các thí nghiệm đã chỉ ra rằng cấu hình nhiều "
               "dây dẫn không dẫn đến tình huống cộng dồn trực tiếp và điện "
               "dung của các tình huống điển hình nhiều dây dẫn xấp xỉ các số "
               "liệu cho trong Bảng 20.2."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘failures between the causing of "
                  "interconnection of conductors’.</b> Bản in có cách diễn đạt "
                  "lạ này; bản tiếng Anh giữ nguyên từng chữ, bản tiếng Việt "
                  "dịch theo nghĩa dự định."))
    b.append(table(T1.HEAD202_VI, T1.ROWS202_VI, T1.CAPTION202_VI))
    b.append(note(T1.NOTE202_VI))
    b.append(p("Khi sử dụng hệ thống ống dẫn, không thể dùng các dây dẫn cách "
               "điện riêng biệt như thường lệ trừ khi có thể xác định độ tự "
               "cảm, tỷ lệ inductance/resistance và điện dung của mạch trong "
               "trường hợp xấu nhất do khả năng dây dẫn di chuyển bên trong "
               "ống dẫn. Thường cần đảm bảo các dây dẫn được buộc chặt với nhau "
               "để bảo đảm vị trí tương đối của chúng và lắp một màn hình chắn "
               "có thể nối vào hệ thống cân bằng thế để trung hòa ảnh hưởng "
               "của ống dẫn nếu ống làm bằng kim loại. Bất kỳ màn hình chắn nào "
               "dùng cho mục đích này phải, được cách điện để chịu được điện "
               "áp thử 500 V rms."))
    b.append(note("<b>Đặc điểm của nguyên bản: dấu phẩy thừa trong ‘must, be "
                  "insulated’.</b> Bản in có dấu phẩy lạ sau ‘must’; bản tiếng "
                  "Anh giữ nguyên, bản tiếng Việt dịch theo nghĩa dự định."))
    b.append(p("Các mạch an toàn nội tại và các mạch không an toàn nội tại "
               "không được chứa trong cùng một ống dẫn."))

    # ---- printed p.571: 20.3.3 and Fig. 20.2.
    b.append(h4("20.3.3 Lắp đặt cáp", "20.3.3 Cable installation"))
    b.append(p("Cáp chứa mạch an toàn nội tại nên được lắp đặt để giảm thiểu "
               "nguy cơ hư hỏng. Mặc dù hỏng hóc của cáp chỉ chứa một mạch an "
               "toàn nội tại không trực tiếp gây ra tia lửa có khả năng gây "
               "cháy, nhưng sự nối liền của nó với kết cấu thép địa phương, ví "
               "dụ, có thể dẫn đến xâm nhập. Vì vậy, các biện pháp phòng ngừa "
               "thường áp dụng cho lắp đặt công nghiệp trong khu vực có rủi ro "
               "cơ học và môi trường tương tự là phù hợp. Nếu nguy cơ can thiệp "
               "cơ học cao, nên cân nhắc dùng cáp bọc thép hoặc cáp có vỏ kim "
               "loại để giảm thiểu nguy cơ hư hỏng."))
    b.append(p("Đặc biệt, cáp nhiều lõi Loại ‘B’ (xem Chương 13) cần có biện "
               "pháp phòng ngừa đặc biệt để tránh hư hỏng vật lý vì chúng chứa "
               "nhiều hơn một mạch an toàn nội tại, chỉ được tách biệt bằng "
               "lớp cách điện của dây dẫn."))
    b.append(p("Để tránh xâm nhập, tốt nhất không nên lắp cáp chứa mạch an toàn "
               "nội tại trên cùng máng cáp hoặc trong cùng ống dẫn cáp với cáp "
               "của các mạch không an toàn nội tại, trừ khi ít nhất một trong "
               "các loại cáp là cáp bọc thép dây thép hoặc bọc lưới kim loại "
               "hoặc có vỏ kim loại. Nếu không phải vậy thì khi chúng được dẫn "
               "trong cùng hệ thống ống dẫn hoặc trên cùng máng, hệ thống ống "
               "dẫn hoặc máng phải được lắp vách ngăn tách biệt hiệu quả hai "
               "loại cáp (xem Hình 20.2). Vách ngăn này phải cứng, chắc chắn "
               "và, nếu dẫn điện, được lắp sao cho tiếp xúc tốt với kết cấu kim "
               "loại tại chỗ và do đó với hệ thống liên kết (cân bằng thế)."))
    b.append(p("Khi cáp chứa mạch an toàn nội tại được lắp gần các dây dẫn và "
               "cáp khác chứa các mạch không an toàn nội tại"))

    # ---- printed p.572: Fig. 20.2, then the continuation of that paragraph.
    b.append(fig(2, F.fig_f2002()))
    b.append(p("thì cần xem xét khả năng cảm ứng năng lượng từ các mạch đó vào "
               "các mạch an toàn nội tại vì trong trường hợp cực đoan nó có thể "
               "ảnh hưởng bất lợi đến an toàn nội tại. Điều này chỉ có thể là "
               "vấn đề khi cáp mạch an toàn nội tại được dẫn song song và ở gần "
               "các cáp một dây dẫn mang dòng cao hoặc song song với đường dây "
               "điện trên không cao thế."))

    b.append(h4("20.3.4 Lắp đặt ống dẫn", "20.3.4 Conduit installation"))
    b.append(p("Tất cả ống dẫn đều tuân theo các yêu cầu lắp đặt bình thường "
               "đối với ống dẫn (xem Chương 18). Khả năng cảm ứng, dù ít hơn "
               "với ống dẫn, vẫn phải được xem xét trong các trường hợp đã xác "
               "định trong Mục 20.3.3."))

    b.append(h4("20.3.5 Đánh dấu cáp, bó cáp, máng cáp hoặc ống dẫn",
                "20.3.5 Marking of cables, cable bundles, cable trays, or ducts and conduits"))
    b.append(p("Hiện không có yêu cầu cụ thể nào ở Vương quốc Anh về đánh dấu "
               "cáp, bó cáp hoặc ống dẫn chứa mạch an toàn nội tại, mặc dù "
               "BS/EN 50020 yêu cầu đánh dấu các điểm kết nối trong thiết bị "
               "được chứng nhận/phê duyệt. Tuy nhiên, nên đánh dấu cáp, bó cáp "
               "và ống dẫn bằng cách nào đó để đảm bảo tính an toàn đạt được "
               "khi lắp đặt ban đầu không bị suy giảm sau này, ví dụ trộn cáp "
               "an toàn nội tại và không an toàn nội tại không bọc thép trên "
               "cùng máng hoặc trong cùng ống dẫn, hoặc kéo dây dẫn không an "
               "toàn nội tại vào ống dẫn chứa dây dẫn mạch an toàn nội tại. "
               "BS/EN 60079-14⁴ lần đầu tiên đưa ra các yêu cầu đánh dấu tối "
               "thiểu. Những yêu cầu này là mức tối thiểu và nên tuân theo quy "
               "trình sau đây, nghiêm ngặt hơn một chút."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘BS/EN 60079-14⁴’ tại đây.</b> "
                  "Lớp văn bản PDF đọc là ‘BS/EN 60079-142’, nhưng bản in cho "
                  "thấy chỉ số trên ⁴ (số chú thích), không phải một phần của "
                  "số tiêu chuẩn; bản tiếng Anh giữ chỉ số trên."))
    b.append(p("<b>1.</b> Cáp riêng lẻ nên được đánh dấu trừ khi cách lắp đặt "
               "của chúng làm rõ rằng chúng chứa mạch an toàn nội tại, ví dụ "
               "khi chúng nằm trong máng cáp hoặc ống dẫn hoặc một phần được "
               "xác định rõ của máng/ống, và phần đó được đánh dấu rõ ràng "
               "(xem 2)."))
    b.append(p("<b>2.</b> Máng cáp hoặc ống dẫn hoặc các phần của chúng chỉ "
               "dành riêng cho cáp mạch an toàn nội tại nên được đánh dấu rõ "
               "ràng nếu cáp bên trong chúng không được đánh dấu."))
    b.append(p("<b>3.</b> Các điểm trên hệ thống ống dẫn mà tại đó dây dẫn có "
               "thể được kéo vào ống, chẳng hạn như hộp đấu nối, nên được đánh "
               "dấu để ngăn dây dẫn mạch không an toàn nội tại được kéo vào "
               "ống."))
    b.append(p("Việc đánh dấu có thể bằng nhãn, mã màu hoặc bằng biện pháp "
               "hiệu lực tương đương. Tuy nhiên cần lưu ý rằng các điểm kết "
               "nối bên trong thiết bị an toàn nội tại và thiết bị liên quan "
               "được chứng nhận/phê duyệt sẽ được đánh dấu bằng màu xanh nhạt "
               "nếu dùng mã màu, và do đó khi mã màu được dùng cho cáp, máng cáp "
               "hoặc ống dẫn hoặc các phần của chúng thì luôn phải dùng cùng "
               "màu đó (xanh nhạt). Cần đảm bảo rằng không có cáp nào khác có "
               "vỏ màu xanh nhạt (ví dụ cáp nhiệt điện) khi mã màu vỏ được dùng "
               "để nhận diện cáp mạch an toàn nội tại. Khi mã màu được dùng cho "
               "máng/ống dẫn hoặc ống dẫn, cáp khác có thể có màu xanh nhạt mặc "
               "dù điều này không lý tưởng vì có thể gây nhầm lẫn."))

    # ---- printed p.573: 20.3.6 and the opening of 20.4.
    b.append(h4("20.3.6 Yêu cầu bổ sung cho Vùng 0 (và Vùng 20 khi phù hợp)",
                "20.3.6 Additional requirements for Zone 0 (and Zone 20 where appropriate)"))
    b.append(p("Bất chấp Chương 13, các mạch an toàn nội tại đi vào Vùng 0 (hoặc "
               "Vùng 20 khi phù hợp) chỉ nên được cấp qua cáp nhiều lõi Loại 9 "
               "chứa nhiều hơn một mạch an toàn nội tại khi tất cả các mạch an "
               "toàn nội tại trong cáp đều thuộc danh mục ‘ia’ (xem Chương 13). "
               "(Các mạch danh mục ‘ib’ chỉ an toàn nội tại với một sự cố và "
               "do đó, với nhiều sự cố hơn phải được coi là không an toàn nội "
               "tại, nghĩa là với hai sự cố các mạch có thể hoạt động theo cách "
               "có thể làm hỏng cáp)."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘Type 9 multicore cables’.</b> "
                  "Bản in ghi ‘Type 9’ (khác với các loại cáp A–D và Loại ‘B’ ở "
                  "nơi khác); có thể là lỗi in nhưng không được sửa trong bản "
                  "tiếng Anh. Bản tiếng Việt dịch sát là ‘cáp nhiều lõi Loại 9’ "
                  "và giữ nguyên ký hiệu."))
    b.append(p("Các mạch an toàn nội tại có thể được cấp qua cáp nhiều lõi như "
               "vậy khi các mạch trong cáp và các màn hình chắn của nó được nối "
               "vào hệ thống cân bằng thế tại cùng một điểm, hoặc mỗi màn hình "
               "chắn trong cáp được cách điện với tất cả các màn hình chắn khác "
               "bằng lớp cách điện có khả năng chịu điện áp thử 500Vrms (nghĩa "
               "là tổng lớp cách điện giữa các màn hình chắn phải có khả năng "
               "chịu điện áp thử 1000V rms). (Nếu các màn hình chắn có thể bị "
               "nối liền với nhau và được nối đất tại các điểm khác nhau thì "
               "có thể xâm nhập vào các mạch bên trong bởi bất kỳ dòng điện nào "
               "chạy khi hai điểm trên hệ thống cân bằng thế ở các thế khác "
               "nhau, như có thể xảy ra trong điều kiện sự cố)."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘500Vrms’ và ‘1000V rms’.</b> "
                  "Bản in dùng hai cách viết không nhất quán (không có dấu "
                  "cách ở giá trị thứ nhất, có dấu cách ở giá trị thứ hai); cả "
                  "hai bản giữ nguyên cách viết của bản in."))

    b.append(h3("20.4 Đầu cuối dây dẫn", "20.4 Conductor terminations"))
    b.append(p("Trong các lắp đặt an toàn nội tại, đặc biệt khi sử dụng cáp "
               "nhiều lõi, thường thấy các hộp đấu nối chưa được chứng nhận "
               "trong lắp đặt, thay vì trường hợp ở các khái niệm bảo vệ khác, "
               "nơi bất kỳ hộp như vậy đều cần chứng nhận/phê duyệt vì nội dung "
               "của nó sẽ có khả năng gây cháy nếu xảy ra tia lửa. Hộp đấu nối "
               "trong lắp đặt an toàn nội tại được dùng để phân phối riêng lẻ "
               "các mạch khi nhiều mạch được chứa trong cùng một cáp và cho "
               "các mạch riêng lẻ khi có lợi (ví dụ, trong trường hợp thiết bị "
               "được chứng nhận/phê duyệt có dây dẫn nối sẵn thay vì đầu cuối "
               "và do đó không có phần đầu cuối, hoặc khi các đầu cuối trong "
               "thiết bị được chứng nhận/phê duyệt nằm trong cùng vỏ với các "
               "linh kiện điện và người ta cho rằng điều này tạo ra nguy cơ "
               "hư hỏng không thể chấp nhận"))
    b.append(note("<b>Đặc điểm của nguyên bản: dấu phẩy thừa trong ‘rather, "
                  "than’.</b> Bản in có dấu phẩy lạ sau ‘rather’; bản tiếng Anh "
                  "giữ nguyên, bản tiếng Việt dịch theo nghĩa dự định. Câu "
                  "tiếp tục trên trang in 574 (thuộc module B)."))

    return "".join(b)


def body_en():
    b = []

    # ---- printed p.566: chapter opening. The chapter h2 is owned by the shell.
    b.append(p("<b>BS 5345, Part 4 (1977)</b><br><b>BS/EN 60079-14 (1997)</b>"))
    b.append(note("<b>Printed-source feature: chapter title, dagger and "
                  "‘apparatus/associated apparatus’.</b> The italic bold "
                  "three-line title is printed as ‘Installation of intrinsically "
                  "safe apparatus/associated apparatus and intrinsically safe "
                  "systems †’, with a superscript dagger after ‘systems’ and no "
                  "footnote text on the page; the raw text layer reads the slash "
                  "as ‘l’ and the dagger as ‘7’. The two centred standards "
                  "lines are also bold on the print. The English text below "
                  "keeps the printed form; the Vietnamese translation follows "
                  "the intended meaning while retaining the designations."))
    b.append(p("Intrinsic safety is very different to the other protection "
               "concepts in that it does not operate by prevention of the "
               "release of ignition-capable energy, the prevention of access of "
               "the explosive atmosphere to such releases, or the control of "
               "the ignitions which result when such releases occur, but by the "
               "prevention of ignition-capable energy from entering the "
               "hazardous area and control of energy stored in the hazardous "
               "area by electrical components which can store energy, such as "
               "inductors and capacitors. Thus release of energy in the form of "
               "arcs or sparks in an explosive atmosphere is permitted and this "
               "feature dictates the installation practice together with the "
               "fact that some intrinsically safe installations are permitted "
               "in Zone 0 (and probably in Zone 20 — see Chapter 15)."))
    b.append(p("Intrinsically safe installations are also normally based upon "
               "instrumentation rather than electrical bases. A result of this "
               "is that in many, if not all, use is made of multicore cables "
               "which carry more than one intrinsically safe circuit, the "
               "installation splitting into individual cables to supply "
               "individual circuits in a particular location at each end of the "
               "multicore. Figure 20.1 shows the typical way in which "
               "instrumentation systems are installed and this also applies to "
               "intrinsically safe circuits."))
    b.append(p("These attributes require the following features of any "
               "installation to be carefully considered."))
    b.append(p("<b>1.</b> Any invasion of the intrinsically safe circuit by "
               "energy from other intrinsically safe circuits or "
               "non-intrinsically safe circuits may add energy to a particular "
               "circuit and hence may make any release of energy ignition "
               "capable. Thus separation of intrinsically safe circuits from "
               "other circuits is an important consideration whether those "
               "circuits are intrinsically safe or non-intrinsically safe."))
    b.append(p("<b>2.</b> When fault currents are flowing in earth and bonding "
               "conductors are in conditions of electrical fault, different "
               "parts of a potential equalization systems may be at different "
               "voltages. Although these differences are not large and have "
               "little effect in the case of installations with other "
               "protection concepts,"))
    b.append(note("<b>Printed-source feature: ‘a potential equalization "
                  "systems’.</b> The print has the plural ‘systems’ after ‘a’; "
                  "the English text keeps it, while the Vietnamese translation "
                  "uses the natural singular."))

    # ---- printed p.567: Fig. 20.1, then the continuation of item 2, items 3-4.
    b.append(fig(1, F.fig_f2001()))
    b.append(p("they may be significant if added to the potential of an "
               "intrinsically safe circuit and thus installations must take "
               "this situation into account."))
    b.append(p("<b>3.</b> The energy storage capability of certified/approved "
               "apparatus is defined and its safety can be determined. Any "
               "energy stored in interconnecting cables can add to the total "
               "and thus cable construction is more important in this regard "
               "than in respect of non-intrinsically safe installations."))
    b.append(p("<b>4.</b> Intrinsically safe installations in Zone 0 (and where "
               "possible in Zone 20) achieve a much higher level of integrity "
               "than those in Zones of lower risk. The effects of this must be "
               "taken into account for installations in Zone 0."))

    # ---- 20.1 (starts on printed p.567, continues on p.568).
    b.append(h3("20.1 Standards and Codes", "20.1 Standards and Codes"))
    b.append(p("Due to its unique approach, the division between construction "
               "and installation in intrinsic safety is not as clear as is the "
               "case for other protection concepts in that installation "
               "matters, such as choice of cable and termination, also impinge "
               "upon apparatus and system design. Some information, "
               "particularly that in the intrinsically safe system Standard, "
               "is also installation information (e.g., the choice of type of "
               "cable - A, B, C or D - is a matter for intrinsically safe system "
               "design where a system is certified/approved and also is a "
               "matter for installation where a system is produced on the "
               "basis of the parameters of certified/approved apparatus and is "
               "not itself certified). While the basic installation is "
               "currently in the Code of Practice, BS 5345, Part 4¹ (now being "
               "replaced by BS/EN 60079-14²), relevant information also appears "
               "in the apparatus construction Standard BS/EN 50020³, and its "
               "predecessor, BS 5501, Part 7 Part 9⁴."))
    b.append(note("<b>Printed-source feature: footnote superscripts ¹ ² ³ ⁴.</b> "
                  "The print shows superscripts after BS 5345, Part 4, "
                  "BS/EN 60079-14, BS/EN 50020 and BS 5501, Part 7 Part 9; the "
                  "raw text layer absorbed them into the designations "
                  "(‘Part 4l’, ‘BS/EN 600792’, ‘BS/EN 500203’, ‘Part 94’). Both "
                  "versions keep the printed superscripts; there is no footnote "
                  "text on these pages."))

    # ---- printed p.568: 20.2.
    b.append(h3("20.2 Basic installation requirements",
                "20.2 Basic installation requirements"))
    b.append(p("As with other protection concepts, apparatus should be "
               "installed where it is accessible and its labels are clearly "
               "visible to facilitate inspection. Also, notwithstanding that "
               "physical damage will not result in the release of "
               "ignition-capable energy, it should be remembered that the "
               "construction Standards do not include any enclosure strength "
               "requirements and thus, to ensure that reliable operation is "
               "achieved, locations should be such that mechanical damage is "
               "unlikely unless apparatus with a suitably rugged enclosure has "
               "been chosen (see Chapter 17). Also the possibility of hostile "
               "environments for which the apparatus is not designed should be "
               "taken into account. It is true that most manufacturers will "
               "enclose intrinsically safe apparatus for normal outdoor "
               "location but it must be remembered that the tests associated "
               "with certification/approval do not usually confirm this. In "
               "addition, much associated apparatus is designed for indoor use "
               "in a control room or similar."))
    b.append(p("Mains powered associated apparatus should also be fitted with "
               "appropriate short circuit overcurrent and mains/earth fault "
               "protection to ensure that if a fault occurs in the part of the "
               "apparatus where the mains is present, continuous arcing or "
               "heating which could adversely affect the intrinsically safe "
               "circuit does not occur."))
    b.append(p("The use of barrier devices either of the shunt zener diode type "
               "or of more complex types, some of which offer galvanic "
               "isolation between their inputs or outputs, is now very common "
               "and the majority of installations use such devices. Barrier "
               "devices which do not provide galvanic isolation (e.g., shunt "
               "zener diode barriers) are currently in the majority and, unless "
               "precautions are taken, the use of such devices can cause danger "
               "by providing unplanned connections to the potential equalization "
               "system and thus the possibility of invasion of the intrinsically "
               "safe circuits. Where such devices are used, and where any other "
               "associated apparatus not providing galvanic isolation from the "
               "mains supplies is used, the apparatus to which their "
               "non-hazardous area terminals are connected must provide such "
               "isolation. It is sufficient that any mains fed apparatus "
               "connected to their non-hazardous area terminals be fed from the "
               "mains via a double wound transformer (not an auto transformer), "
               "and the primary of that transformer be appropriately fused "
               "(fused as would be required in normal industrial use)."))

    # ---- printed p.569: 20.3, 20.3.1 and Table 20.1.
    b.append(h3("20.3 Cables, conduits and conductors",
                "20.3 Cables, conduits and conductors"))
    b.append(p("Cables and interconnecting conductors used within conduits "
               "should be chosen in accordance with the requirements set out in "
               "Chapters 13 and 17, with particular consideration given to the "
               "reactance parameters of the cable or the conductors and their "
               "possible heating due to current in the circuit. For new plants "
               "these factors will probably have been covered in the design "
               "phase where the cables and conductors were initially selected, "
               "but in the case of modifications this may not be so as existing "
               "multicore routes, for example, may be used for economy. An "
               "installation check is necessary to ensure errors have not "
               "occurred in either case."))
    b.append(p("Intrinsically safe and non-intrinsically safe circuits must not "
               "be connected to conductors in the same cable except in "
               "exceptional circumstances. (It is noted that it is, for example, "
               "possible to use an intrinsically-safe circuit to monitor a plug "
               "and socket so that if they are separated the non-intrinsically "
               "safe circuits within them are isolated before the pins part. "
               "This is dealt with later in this chapter but the intrinsically "
               "safe circuit in this case must not be mixed with other "
               "intrinsically safe circuits.)."))

    b.append(h4("20.3.1 Conductor temperature", "20.3.1 Conductor temperature"))
    b.append(note("<b>Printed-source feature: ‘20.3.1’ misread as ‘20.3.7’.</b> "
                  "The print reads 20.3.1; the raw text layer reads 20.3.7, but "
                  "there is no 20.3.7 in the numbering sequence. Both versions "
                  "use 20.3.1 as printed."))
    b.append(p("The conductors of cables and those led in conduit are no "
               "different to those inside apparatus and the conductor size "
               "(including the screen size if one is fitted) should satisfy "
               "the requirements for conductors within apparatus (see Table "
               "20.1)"))
    b.append(table(T1.HEAD201_EN, T1.ROWS201_EN, T1.CAPTION201_EN))
    b.append(note(T1.NOTE201_EN))

    # ---- printed p.570: 20.3.2 and Table 20.2.
    b.append(h4("20.3.2 Inductance and capacitance",
                "20.3.2 Inductance and capacitance"))
    b.append(p("The cable or conductor arrangement will have been selected to "
               "ensure that its energy storage capability does not adversely "
               "affect intrinsic safety and this normally involves "
               "inductance/resistance ratio and capacitance. (Inductance itself "
               "is normally not used as a selection parameter except where the "
               "inductance/resistance ratio acceptable in the circuit is so low "
               "as not to be usable with standard conductor configurations such "
               "as can be the case in high current circuits.) The capacitance "
               "between the circuit conductors may be based upon failures "
               "between the causing of interconnection of conductors as this "
               "increases capacitance and hence stored energy, rather than "
               "reducing stored energy as is normally the case with inductance "
               "because of current division. (This is normally only a problem "
               "in circuits using screens, using more than two conductors or "
               "led through multicore cables which are subject to fault - see "
               "Chapter 13). Experiments have shown that the multi-conductor "
               "configuration does not lead to a directly additive situation "
               "and the capacitance of typical multi-conductor situations "
               "approximates to the figures given in Table 20.2."))
    b.append(note("<b>Printed-source feature: ‘failures between the causing of "
                  "interconnection of conductors’.</b> The print has this odd "
                  "wording; the English text keeps it verbatim, while the "
                  "Vietnamese translation follows the intended meaning."))
    b.append(table(T1.HEAD202_EN, T1.ROWS202_EN, T1.CAPTION202_EN))
    b.append(note(T1.NOTE202_EN))
    b.append(p("Where conduit systems are used it is not possible to use "
               "separate insulated conductors as is normally the case unless "
               "the inductance, inductance/resistance ratio, and capacitance of "
               "the circuit can be defined in the worst case because of the "
               "possible movement of conductors within the conduit. It is "
               "normally necessary to ensure that the conductors are secured "
               "together to guarantee their respective positions and to fit a "
               "screen which can be connected to the potential equalization "
               "system to negate the influence of the conduit if it is metallic. "
               "Any screen used for this purpose must, be insulated to "
               "withstand a test voltage of 500 V rms."))
    b.append(note("<b>Printed-source feature: the stray comma in ‘must, be "
                  "insulated’.</b> The print has a comma after ‘must’; the "
                  "English text keeps it, while the Vietnamese translation "
                  "follows the intended meaning."))
    b.append(p("Intrinsically safe circuits and non-intrinsically safe circuits "
               "must not be contained within the same conduit."))

    # ---- printed p.571: 20.3.3 and Fig. 20.2.
    b.append(h4("20.3.3 Cable installation", "20.3.3 Cable installation"))
    b.append(p("Cables containing intrinsically safe circuits should be "
               "installed to minimize the risk of damage. Although failure of a "
               "cable which contains only one intrinsically safe circuit does "
               "not directly cause ignition-capable sparking its interconnection "
               "with local structural steel, for example, can result in "
               "invasion. Thus the precautions normally taken with industrial "
               "installations in areas of similar mechanical and environmental "
               "risk are appropriate. If the risk of mechanical intervention is "
               "high, consideration should be given to using armoured or metal "
               "sheathed cable to minimize the risk of damage."))
    b.append(p("In particular multicore cables of Type ‘B’ (see Chapter 13) "
               "require special precautions to be taken to prevent physical "
               "damage as they will contain more than one intrinsically safe "
               "circuit, with separation only by conductor insulation."))
    b.append(p("In order to avoid invasion, cables containing intrinsically "
               "safe circuits preferably should not be mounted on the same "
               "cable tray or in the same cable duct as those for "
               "non-intrinsically safe circuits, unless at least one of the "
               "types of cable is steel wire or braid armoured or is metal "
               "sheathed. If this is not the case then where they are led in the "
               "same ducting or on the same tray, the ducting or tray should be "
               "fitted with a divider which effectively divides the two types "
               "of cable (see Fig. 20.2). This divider should be rigid, robust "
               "and, if conducting, be fitted in such a way that it makes good "
               "contact with the local structural metalwork and hence the "
               "bonding (potential equalization) system."))
    b.append(p("When cables containing intrinsically safe circuits are fitted "
               "in the proximity of other conductors and cables which contain "
               "non-intrinsically safe"))

    # ---- printed p.572: Fig. 20.2, then the continuation of that paragraph.
    b.append(fig(2, F.fig_f2002()))
    b.append(p("circuits, the possibility of induction of energy from those "
               "circuits into the intrinsically safe circuits needs to be "
               "considered as in extreme cases it could adversely affect "
               "intrinsic safety. This is only likely to be a problem when "
               "intrinsically safe circuit cables are led parallel to and, in "
               "close proximity with, single conductor cables carrying high "
               "currents parallel to high voltage overhead power lines."))

    b.append(h4("20.3.4 Conduit installation", "20.3.4 Conduit installation"))
    b.append(p("All conduits are subject to the normal installation "
               "requirements for conduits (see Chapter 18). The possibility of "
               "induction, while being less with conduits, must still be "
               "considered in the cases identified in Section 20.3.3."))

    b.append(h4("20.3.5 Marking of cables, cable bundles, cable trays, or ducts and conduits",
                "20.3.5 Marking of cables, cable bundles, cable trays, or ducts and conduits"))
    b.append(p("There are currently no specific requirements in the UK for "
               "marking of cables, cable bundles or conduits containing "
               "intrinsically safe circuits although, in BS/EN 50020, marking "
               "of connection facilities in certified/approved apparatus is "
               "required. It is, however, wise to mark cables, cable bundles "
               "and conduits in some way to ensure that the security achieved "
               "in initial installation is not later compromised by, for "
               "example, mixing of unarmoured intrinsically safe and "
               "non-intrinsically safe cables on the same tray or in the same "
               "duct, or pulling non-intrinsically safe conductors into conduits "
               "containing intrinsically safe circuit conductors. BS/EN "
               "60079-14⁴ for the first time sets out minimum marking "
               "requirements. These requirements are minimum and it is "
               "recommended that the following procedure, which is slightly "
               "more onerous, be followed."))
    b.append(note("<b>Printed-source feature: ‘BS/EN 60079-14⁴’ here.</b> The "
                  "raw text layer reads ‘BS/EN 60079-142’, but the print shows "
                  "a superscript ⁴ (a footnote number), not part of the Standard "
                  "designation; the English text keeps the superscript."))
    b.append(p("<b>1.</b> Individual cables should be marked unless their "
               "installation makes it obvious that they contain intrinsically "
               "safe circuits, for example, where they are in a cable tray or "
               "duct or a clearly defined part thereof, which is clearly marked "
               "(see 2)."))
    b.append(p("<b>2.</b> Cable trays or ducts or parts thereof, which are "
               "reserved for intrinsically safe circuit cables only, should be "
               "clearly marked if the cables within them are not marked."))
    b.append(p("<b>3.</b> Points on conduit systems at which conductors may be "
               "drawn into the conduit, such as junction boxes, should be "
               "marked to prevent non-intrinsically safe circuit conductors "
               "from being drawn into the conduit."))
    b.append(p("Marking may be by label or colour coding or by equally "
               "effective means. It should be noted, however, that connection "
               "facilities within certified/approved intrinsically safe and "
               "associated apparatus will be marked by the colour light blue "
               "if a colour code is used, and thus where colour coding of "
               "cables, cable trays or conduits or parts thereof and conduits "
               "is used for this purpose then the same colour (light blue) "
               "should always be used. It is necessary to ensure that no other "
               "cables have sheath colouring of light blue (e.g., thermocouple "
               "cable) where sheath colour coding is used to identify "
               "intrinsically safe circuit cables. Where the colour coding is "
               "used for tray/ducting or conduits, other cables can be light "
               "blue although this is not ideal as it could cause confusion."))

    # ---- printed p.573: 20.3.6 and the opening of 20.4.
    b.append(h4("20.3.6 Additional requirements for Zone 0 (and Zone 20 where appropriate)",
                "20.3.6 Additional requirements for Zone 0 (and Zone 20 where appropriate)"))
    b.append(p("Notwithstanding Chapter 13 intrinsically safe circuits entering "
               "Zone 0 (or where appropriate Zone 20) should only be fed down "
               "Type 9 multicore cables containing more than one intrinsically "
               "safe circuit where all intrinsically safe circuits within the "
               "cable are category ‘ia’ (see Chapter 13). (Category ‘ib’ "
               "circuits are only intrinsically safe with one fault and thus, "
               "with more faults must be considered as non-intrinsically safe, "
               "which means that with two faults the circuits could operate in "
               "a way which could damage the cable)."))
    b.append(note("<b>Printed-source feature: ‘Type 9 multicore cables’.</b> "
                  "The print reads ‘Type 9’ (unlike cable types A–D and Type ‘B’ "
                  "elsewhere); this is probably a printing error but is not "
                  "silently emended in the English text. The Vietnamese "
                  "translation renders it literally while keeping the "
                  "designation."))
    b.append(p("Intrinsically safe circuits may be fed down such multicore "
               "cables where the circuits within the cable and its screens are "
               "connected to the potential equalization system at the same "
               "point, or each screen within the cable is insulated from all "
               "other screens with insulation capable of withstanding a test "
               "voltage of 500Vrms (this means that the total insulation between "
               "screens should be capable of withstanding a test voltage of "
               "1000V rms). (If the screens can become interconnected and are "
               "earthed at different points it is possible to invade the "
               "enclosed circuits with any current which flows when the two "
               "points on the potential equalization system are at different "
               "potentials as may be the case in fault conditions)."))
    b.append(note("<b>Printed-source feature: ‘500Vrms’ and ‘1000V rms’.</b> "
                  "The print uses inconsistent styles (no space in the first "
                  "value, a space in the second); both versions keep the "
                  "printed styling."))

    b.append(h3("20.4 Conductor terminations", "20.4 Conductor terminations"))
    b.append(p("In intrinsically safe installations, particularly where "
               "multicore cables are used, it is common to find uncertified "
               "junction boxes in installations rather, than the case in other "
               "protection concepts where any such box would need "
               "certification/approval because its content would be ignition "
               "capable if sparking occurred. Junction boxes in intrinsically "
               "safe installations are used to allow individual distribution "
               "of circuits where several are included in the same cable and "
               "in individual circuits where advantage can be identified "
               "(e.g., in cases where certified/approved apparatus has a flying "
               "lead rather than terminals and thus no termination provision, "
               "where the terminals in the certified/approved apparatus are in "
               "the same enclosure as the electrical components and it is "
               "considered this constitutes an unacceptable risk of"))
    b.append(note("<b>Printed-source feature: the stray comma in ‘rather, "
                  "than’.</b> The print has a comma after ‘rather’; the English "
                  "text keeps it, while the Vietnamese translation follows the "
                  "intended meaning. The sentence continues on printed p.574 "
                  "(module B)."))

    return "".join(b)
