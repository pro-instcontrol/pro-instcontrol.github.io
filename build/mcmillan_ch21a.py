# -*- coding: utf-8 -*-
"""McMillan Ch.21 prose module A — printed pp. 598-603 (PDF pp. 619-624).

Chapter opening; 21.1 Documentation; 21.2 Detailed inspection requirements;
21.2.1 Initial inspection (new-plant paragraphs, the 16 general numbered
items and the flameproof / intrinsically safe / pressurized concept lists).
Ends with “The pre-energization purge period should also be checked.”
Module B begins with Oil-immersed and powder-filled apparatus.
No chapter h2 (owned by the shell), no references, no fig/table/eq.
"""
from mcmillan_common import h3, h4, p, note


def body_vi():
    b = []

    # ---- printed p.598: chapter opener (chapter h2 is owned by the shell).
    b.append(p("Các đặc điểm cung cấp khả năng bảo vệ chống nổ trong thiết bị "
               "điện trong nhiều trường hợp không tạo thành các bộ phận cần "
               "thiết cho hoạt động đúng đắn của các lắp đặt (ví dụ: vỏ chống "
               "cháy nổ, sự cấp áp, các linh kiện bổ sung cần thiết để đạt "
               "được an toàn nội tại, v.v.). Do đó trong hầu hết các trường "
               "hợp không có cảnh báo nào về sự hỏng hóc của các đặc điểm này "
               "và thiết bị có thể tiếp tục hoạt động trong khi có các lỗi "
               "khiến nó có khả năng gây bắt lửa. Vì lý do này, một quy trình "
               "kiểm tra chính thức và toàn diện, được hỗ trợ bởi các quy "
               "trình thử nghiệm và bảo trì chi tiết, là cần thiết."))
    b.append(note("<b>Đặc điểm của nguyên bản: trang mở đầu chương.</b> Trang "
                  "in có ký hiệu ‘— 21 —’ giữa các gạch ngang và tiêu đề in "
                  "đậm nghiêng gồm bốn dòng. Tiêu đề chương do khung chương "
                  "phát hành; module này bắt đầu bằng đoạn mở đầu."))

    # ---- 21.1 Documentation (printed pp.598-599).
    b.append(h3("21.1 Tài liệu", "21.1 Documentation"))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘21 .I’.</b> Lớp văn bản OCR "
                  "đọc tiêu đề là ‘21 .I Documentation’ (có dấu cách trước "
                  "dấu chấm và chữ ‘I’ viết hoa); bản in là ‘21.1 "
                  "Documentation’."))
    b.append(p("Sự an toàn của một nhà máy, địa điểm, khu kỹ thuật hoặc khu "
               "vực nơi có thể xuất hiện khí quyển nổ phụ thuộc rất nhiều vào "
               "các lắp đặt điện bên trong đó. Vì lý do này tất cả các lắp "
               "đặt phải được lập tài liệu đầy đủ và tài liệu này phải được "
               "cung cấp cho những người liên quan đến việc vận hành, bảo "
               "trì và kiểm tra các lắp đặt, để đảm bảo họ nắm rõ chi tiết về "
               "các đặc điểm an toàn của lắp đặt. Thông tin như vậy nên đầy "
               "đủ và nên bao gồm, cùng với các thông tin khác mang tính cụ "
               "thể hơn:"))
    b.append(p("<b>1.</b> Các bản vẽ phân loại khu vực phù hợp thể hiện vùng "
               "của khu vực nguy hiểm nơi tất cả các bộ phận của mọi lắp đặt "
               "điện được đặt, nhóm con của tất cả khí, hơi và sương mù hiện "
               "có, và nhiệt độ bắt lửa của bất kỳ khí, hơi, sương mù và bụi "
               "nào."))
    b.append(p("<b>2.</b> Chứng chỉ/tài liệu phê duyệt cho mọi thiết bị đã "
               "được chứng nhận/phê duyệt, nhóm con và phân loại nhiệt độ bề "
               "mặt được cấp, và mọi thông tin cần thiết để làm nổi bật các "
               "yêu cầu lắp đặt đặc biệt nào được đưa vào chứng chỉ/phê "
               "duyệt cho một lắp đặt cụ thể."))
    b.append(p("<b>3.</b> Thông tin về nhóm con, nếu phù hợp, và nhiệt độ bề "
               "mặt tối đa của mọi thiết bị chưa được chứng nhận có trong "
               "lắp đặt, lý do đầy đủ cho việc sử dụng nó và mọi yêu cầu lắp "
               "đặt đặc biệt cần thiết."))
    b.append(p("<b>4.</b> Chi tiết về loại cáp liên kết cụ thể được yêu cầu, "
               "và các thiết bị bảo vệ điện cùng các cài đặt được quy định "
               "cho lắp đặt."))
    b.append(p("<b>5.</b> Mọi thông tin bổ sung cụ thể, chẳng hạn như yêu cầu "
               "thổi rửa và các tính năng ngừng hoạt động đối với thiết bị "
               "cấp áp và thiết bị điều khiển của nó, và cáp nhiều lõi cho "
               "các lắp đặt an toàn nội tại, v.v."))
    b.append(p("Tất cả thông tin này sẽ cần thiết để lập bất kỳ lịch kiểm tra "
               "nào và lên kế hoạch cho các hoạt động thử nghiệm và bảo trì."))
    b.append(note("<b>Đặc điểm của nguyên bản: dấu gạch nối ngắt dòng.</b> "
                  "Lớp OCR chèn các dấu gạch nối ngắt dòng vào các từ như "
                  "‘instal-lations’, ‘sched-ules’, ‘sand-filled’, "
                  "‘non-intrinsically’, ‘intrinsi-cally’ và ‘like-wise’; bản "
                  "in chỉ có gạch nối ngắt dòng thông thường, đã được nối "
                  "lại."))

    # ---- 21.2 Detailed inspection requirements (printed p.599).
    b.append(h3("21.2 Yêu cầu kiểm tra chi tiết",
                "21.2 Detailed inspection requirements"))
    b.append(p("Có ba loại kiểm tra có thể được sử dụng và chúng như sau:"))
    b.append(p("<b>1.</b> Kiểm tra ban đầu, là một cuộc kiểm tra hoàn toàn "
               "chi tiết và cần thiết sau khi lắp đặt ban đầu hoặc thay thế "
               "thiết bị trước khi lắp đặt được cấp điện hoặc cấp điện lại."))
    b.append(p("<b>2.</b> Kiểm tra định kỳ, về cơ bản chi tiết như kiểm tra "
               "ban đầu nhưng có thể sử dụng kỹ thuật lấy mẫu khi phù hợp. "
               "Kiểm tra này thường yêu cầu cô lập các lắp đặt được kiểm tra "
               "trong ít nhất một phần của quy trình kiểm tra. Vì nó mang "
               "tính chi tiết nên trong hầu hết các trường hợp nó sẽ dùng "
               "các tiêu chí giống như kiểm tra ban đầu."))
    b.append(p("<b>3.</b> Kiểm tra bằng mắt, là một cuộc kiểm tra mang tính "
               "hời hợt hơn, tìm các vấn đề bên ngoài rõ ràng, chẳng hạn như "
               "ăn mòn hoặc hư hỏng, và thông thường không yêu cầu cô lập "
               "lắp đặt trừ khi phát hiện bất kỳ vấn đề tiềm ẩn nào, khi đó "
               "phải kích hoạt một cuộc kiểm tra chi tiết lắp đặt hoặc phần "
               "lắp đặt liên quan, được thực hiện trên cơ sở các tiêu chí "
               "kiểm tra ban đầu."))

    # ---- 21.2.1 Initial inspection (printed pp.599-600).
    b.append(h4("21.2.1 Kiểm tra ban đầu", "21.2.1 Initial inspection"))
    b.append(note("<b>Đặc điểm của nguyên bản: tiêu đề 21.2.1.</b> Bản in "
                  "tiêu đề này nghiêng; bản dịch dùng h4 theo quy ước cấu "
                  "trúc."))
    b.append(p("Kiểm tra ban đầu nhằm đảm bảo rằng một lắp đặt đáp ứng các "
               "tiêu chí thiết kế và phù hợp với vị trí lắp đặt của nó ngay "
               "từ đầu. Kiểm tra này phải được thực hiện trên mọi lắp đặt sau "
               "khi hoàn thành và trước khi được cấp điện. Cách thực hiện sẽ "
               "thay đổi tùy theo điều kiện."))
    b.append(p("Đối với một khu kỹ thuật, nhà máy hoặc địa điểm mới, hoặc "
               "các phần mở rộng của chúng, tốt hơn là thực hiện kiểm tra "
               "ban đầu các lắp đặt cùng lúc, càng gần ngày đưa vào vận hành "
               "càng tốt nhưng trước khi cấp điện cho địa điểm hoặc trước khi "
               "đưa vật liệu dễ cháy đến công trường. Điều này làm cho công "
               "việc dễ dàng hơn vì các địa điểm không phải là khu vực nguy "
               "hiểm vào thời điểm kiểm tra, nhưng cũng có khả năng phát hiện "
               "tốt hơn các hư hỏng hoặc thay đổi vô tình được tạo ra sau khi "
               "hoàn thành lắp đặt và thường xảy ra khi các lắp đặt sau đó "
               "được thực hiện."))
    b.append(p("Kiểm tra ban đầu cho mọi loại lắp đặt được bảo vệ chống nổ "
               "nên bao gồm các mục được liệt kê sau đây nhưng có thể bao "
               "gồm các mục bổ sung khi các lắp đặt cụ thể yêu cầu các đặc "
               "điểm khiến chúng cần thiết. Cơ sở để đưa ra phán đoán như "
               "vậy là nếu một đặc điểm lắp đặt được coi là cần thiết cho mục "
               "đích bảo vệ chống nổ (ví dụ: một tấm che đặc biệt nơi nguy cơ "
               "hư hỏng cơ học cao bất thường) thì nó phải tạo thành một phần "
               "của mọi quy trình kiểm tra."))

    # ---- general initial-inspection list, items 1-16 (pp.600-601).
    b.append(p("<b>1.</b> Thiết bị phải thuộc khái niệm bảo vệ phù hợp với "
               "Vùng lắp đặt của nó. Điều này thường được xác định bằng thông "
               "tin trên nhãn của thiết bị."))
    b.append(p("<b>2.</b> Thiết bị phải thuộc nhóm con (nếu khái niệm bảo vệ "
               "có chia nhóm con) phù hợp với khí quyển nổ dự kiến. Điều này "
               "thường được xác định bằng thông tin trên nhãn của thiết bị."))
    b.append(p("<b>3.</b> Thiết bị phải thuộc cấp nhiệt độ bề mặt phù hợp với "
               "khí quyển nổ dự kiến. Điều này thường được xác định bằng "
               "thông tin trên nhãn của thiết bị."))
    b.append(p("<b>4.</b> Thiết bị mang nhận dạng mạch (lắp đặt) đúng. Mọi "
               "thiết bị đã lắp đặt phải được nhận dạng duy nhất để cho phép "
               "xác định thông tin lựa chọn và lắp đặt đúng đắn vào một thời "
               "điểm sau đó. Đây là việc kiểm tra nhãn của từng lắp đặt so với "
               "yêu cầu thiết kế của nó."))
    b.append(p("<b>5.</b> Không có dấu hiệu hư hỏng hoặc ăn mòn ở bên ngoài "
               "vỏ và không có sự tích tụ quá mức bụi hoặc bẩn. Đây là kiểm "
               "tra bằng mắt được thực hiện từ bên ngoài vỏ để nhận biết sự "
               "xuống cấp của vỏ hoặc sự tích tụ vật liệu có thể chứa các "
               "tác nhân gây ăn mòn."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘identdy deterioration’.</b> "
                  "Lớp OCR đọc ‘identdy’ thay vì ‘identify’ và chèn dấu gạch "
                  "nối ngắt dòng; bản in là ‘identify deterioration’. Bản Anh "
                  "giữ từ in."))
    b.append(p("<b>6.</b> Không có sự tích tụ quá mức bụi hoặc ăn mòn bên "
               "trong vỏ, các gioăng không bị hư hỏng và mọi kết nối điện đều "
               "chặt, bao gồm cả kết nối tiếp đất. Đây là kiểm tra bên trong "
               "và yêu cầu thiết bị được cô lập khỏi nguồn cung cấp và tháo "
               "nắp. Cần có dụng cụ để kiểm tra độ chặt."))
    b.append(p("<b>7.</b> Đèn có định mức và loại đúng. Đây là kiểm tra bên "
               "trong và gồm việc kiểm tra các ký hiệu trên mọi đèn để đảm "
               "bảo chúng là những đèn được xác định trên chứng chỉ/phê "
               "duyệt. Thường cần tháo nắp và thiết bị phải được cô lập để "
               "kiểm tra."))
    b.append(p("<b>8.</b> Không có dấu hiệu xuống cấp của vật liệu đóng gói "
               "trong các vỏ và hộp nút bịt và hộp cáp và hộp nút bịt và hộp "
               "cáp được lấp đầy đúng như quy định. Đây là kiểm tra bằng mắt "
               "bên trong các vỏ và yêu cầu tháo nắp vỏ. Trường hợp hộp nút "
               "bịt và hộp cáp, chỉ cần tháo nút lấp để đảm bảo vật liệu lấp "
               "có mặt và có vẻ nguyên vẹn, vì kiểm tra sâu hơn ở những chỗ "
               "này có thể phản tác dụng và làm hỏng hộp. Đây là kiểm tra bên "
               "trong yêu cầu tháo nắp và thiết bị phải được cô lập."))
    b.append(note("<b>Đặc điểm của nguyên bản: cụm từ lặp lại trong mục 8.</b> "
                  "Bản in viết ‘in enclosures and stopper and cable boxes and "
                  "stopper and cable boxes are properly filled as specified’; "
                  "bản Anh giữ nguyên sự lặp lại, bản Việt giữ nguyên thứ tự "
                  "các vế."))
    b.append(p("<b>9.</b> Khe hở không khí của mô tơ và các khe hở chạy khác "
               "là đúng. Đây có thể là kiểm tra bên ngoài hoặc bên trong tùy "
               "theo cấu tạo máy. Kiểm tra này nhằm nhận biết mòn hoặc biến "
               "dạng quá mức do các thay đổi gây hư hỏng ở khe hở rôto/stato "
               "hoặc khe hở cánh quạt. Khi cần tháo nắp để lộ các đầu nối có "
               "điện, v.v., máy phải được cô lập để thực hiện việc này."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘fis may’.</b> Lớp OCR đọc "
                  "‘fis’ thay vì ‘This’ ở đầu mục 9; bản in là ‘This may be "
                  "either an external or internal inspection...’."))
    b.append(p("<b>10.</b> Không có các sửa đổi trái phép. Đây là kiểm tra "
               "bằng mắt có thể cả bên ngoài và bên trong và tìm kiếm dấu "
               "hiệu của sự sửa đổi. Khi kiểm tra bên trong, thiết bị phải "
               "được cô lập trước khi tháo nắp vỏ."))
    b.append(p("<b>11.</b> Bu lông, đầu nối cáp và nút bịt phải chặt. Đây là "
               "kiểm tra bên ngoài trong đó bu lông giữ vỏ, đầu nối cáp, nút "
               "bịt, kết nối tiếp đất bên ngoài, v.v., được kiểm tra độ chặt "
               "bằng dụng cụ khi cần. Nếu kiểm tra (4.) được thực hiện thì "
               "kiểm tra này sẽ theo sau kiểm tra đó."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘Bolts glands and stoppers’.</b> "
                  "Mục 11 in không có dấu phẩy sau ‘Bolts’ và viết ‘inspection "
                  "(4.)’ với dấu chấm trong ngoặc; bản Anh giữ nguyên."))
    b.append(p("<b>12.</b> Các kết nối tới hệ thống cân bằng thế (các kết nối "
               "liên kết) không bị hư hỏng và chắc chắn, và các dây dẫn tiếp "
               "đất cũng không bị hư hỏng và chắc chắn. Đây là kiểm tra bên "
               "ngoài mọi dây dẫn liên kết và tiếp đất, cùng với việc kiểm tra "
               "rằng mọi kết nối liên kết và tiếp đất, kể cả những kết nối "
               "cũng tạo thành các bộ phận cố định vỏ, đều chặt và các vùng "
               "xung quanh chúng sạch sẽ và không bị ăn mòn."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘C~~ecti~ns’.</b> Lớp OCR làm "
                  "sai từ đầu mục 12; bản in là ‘Connections to the potential "
                  "equalization system’."))
    b.append(p("<b>13.</b> Mọi tấm che bên ngoài quanh thiết bị hoặc máng cáp, "
               "ống dẫn hoặc ống cáp đều có mặt và không bị hư hỏng. Đây là "
               "kiểm tra bên ngoài và là kiểm tra thực tế bất kỳ tấm che đặc "
               "biệt nào được lắp để bảo vệ thiết bị hoặc cáp và ống dẫn."))
    b.append(p("<b>14.</b> Bảo vệ điện là đạt yêu cầu. Đây là kiểm tra bằng "
               "mắt các thứ như cầu chì, cầu dao và các thiết bị tương tự, "
               "nhưng có thể yêu cầu mở tủ cầu chì và tủ công tắc, chủ yếu ở "
               "khu vực không nguy hiểm. Không phải lúc nào cũng cần cô lập, "
               "nhưng khi kiểm tra thực tế được thực hiện với cầu chì hoặc "
               "công tắc có điện thì chỉ nhân viên có trình độ phù hợp mới "
               "được thực hiện kiểm tra, và các thiết bị phải được dán nhãn "
               "theo cách sao cho không cần chạm vào hoặc di chuyển chúng "
               "hoặc dùng những thứ như gương đòi hỏi phải tiếp cận gần. Khi "
               "phải sử dụng các kỹ thuật tiếp cận gần này thì việc cô lập "
               "trở nên cần thiết."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘require close access be "
                  "used’.</b> Bản in thiếu ‘to’ trong cấu trúc này; bản Anh "
                  "giữ nguyên, bản Việt dịch theo ý định."))
    b.append(p("<b>15.</b> Lớp bảo vệ bên ngoài áp dụng cho thiết bị để ngăn "
               "ăn mòn có mặt và không bị hư hỏng. Đây là kiểm tra bên ngoài "
               "để đảm bảo mọi lớp phủ nhằm cung cấp bảo vệ môi trường đều có "
               "mặt và không bị hư hỏng. Mỡ bôi lên các mối nối và gioăng, "
               "băng dính và ống bọc đầu nối cáp là những ví dụ điển hình."))
    b.append(p("<b>16.</b> Cáp và ống dẫn không bị hư hỏng. Đây là kiểm tra "
               "thực tế bên ngoài cáp, ống dẫn, máng và ống để đảm bảo không "
               "có hư hỏng nào xảy ra với vỏ bọc, v.v. Khi cáp được dẫn ngầm "
               "trong rãnh lấp cát hoặc qua hộp cát, không cần dỡ cát trừ khi "
               "có dấu hiệu bị xáo trộn không thể giải thích được bằng các "
               "hoạt động thi công, sửa đổi hoặc bảo trì."))

    # ---- concept-specific additional inspections (printed pp.602-603).
    b.append(p("Các cuộc kiểm tra ban đầu nêu trên sẽ cần được bổ sung bằng "
               "các kiểm tra bổ sung cụ thể riêng cho khái niệm bảo vệ đang "
               "xét. Chúng sẽ bao gồm những điều sau:"))
    b.append(p("<i>Vỏ chống cháy nổ</i>"))
    b.append(p("<b>1.</b> Vỏ, bu lông cố định, kính vỏ và bất kỳ gioăng "
               "kính/kim loại nào không có hư hỏng bên ngoài. Đây là kiểm tra "
               "bên ngoài để nhận biết bất kỳ hư hỏng nào đối với vỏ hoặc "
               "kính và gioăng kính/kim loại tạo thành một phần của vỏ chống "
               "cháy nổ và để đảm bảo các khe hở không bị cản trở quá mức "
               "bởi sơn hoặc bụi bẩn. Kiểm tra này cũng nhằm đảm bảo rằng bu "
               "lông có thông số kỹ thuật về độ bền kéo đúng được sử dụng. "
               "Chúng có thể được nhận biết bằng dấu trên đầu bu lông thường "
               "được áp để xác định chất lượng bu lông."))
    b.append(p("<b>2.</b> Không có vật cản bên ngoài không được phép đối với "
               "đường dẫn ngọn lửa. Đây là kiểm tra khu vực xung quanh vỏ "
               "chống cháy nổ để đảm bảo không có vật cản bên ngoài đối với "
               "đường dẫn ngọn lửa mà không phải là một phần của vỏ, trong "
               "phạm vi khoảng cách tối thiểu quy định (Xem Chương 10)."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘(See Chapter 10)’.</b> Mục 2 "
                  "viết hoa ‘See’, còn mục 4 viết thường ‘see’; bản Anh giữ "
                  "cả hai cách viết."))
    b.append(p("<b>3.</b> Đầu nối cáp và hộp nút bịt có loại đúng. Đây là "
               "kiểm tra bên ngoài để nhận biết, bằng ký hiệu trên chúng, rằng "
               "đầu nối cáp và hộp nút bịt có loại đúng."))
    b.append(p("<b>4.</b> Kích thước khe hở mặt bích là đúng. Đây là kiểm tra "
               "bằng thước lá để đảm bảo khe hở mặt bích không mở rộng vượt "
               "quá kích thước tối đa cho phép. Thước lá được dùng phải bằng "
               "khe hở tối đa quy định (có thể khác với khe hở tối đa cho "
               "phép quy định cho nhóm con cụ thể - xem Chương 10) cộng thêm "
               "0.05 mm. Lượng cộng thêm này nhằm đảm bảo vỏ không bị loại "
               "bỏ khi khe hở chỉ bằng khe hở tối đa quy định. Cần lưu ý rằng "
               "không cần đảm bảo khe hở vượt quá một mức tối thiểu quy định "
               "vì không tồn tại mức tối thiểu quy định nào. Các khe hở hình "
               "trụ và mối nối chốt không thể dễ dàng đo tại hiện trường do "
               "cấu tạo của chúng. Tuy nhiên, chúng không dễ bị biến dạng như "
               "khe hở mặt bích và quy trình kiểm tra này thường không cần "
               "thiết."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘plus 0.05mm’.</b> Bản in "
                  "không có dấu cách giữa số và đơn vị và dùng gạch ngang có "
                  "dấu cách trước ‘see Chapter 10’; bản Anh giữ nguyên, bản "
                  "Việt giữ nguyên giá trị 0.05 mm."))
    b.append(p("<b>5.</b> Đường dẫn ngọn lửa và các bộ phận bên trong của "
               "kính và gioăng kính/kim loại không bị hư hỏng. Các mặt bích "
               "và bộ phận bên trong của giá đỡ kính và gioăng kính/kim loại "
               "nên được kiểm tra để phát hiện hư hỏng hoặc tác động của ăn "
               "mòn. Đây là kiểm tra bên trong yêu cầu tháo nắp và thiết bị "
               "phải được cô lập trước khi tháo chúng."))
    b.append(p("<i>Các lắp đặt an toàn nội tại</i>"))
    b.append(p("<b>1.</b> Không có kết nối trái phép tới hệ thống cân bằng "
               "thế (liên kết). Đây là kiểm tra bên trong nhưng vì các mạch "
               "là an toàn nội tại nên không yêu cầu cô lập trừ khi có các "
               "mạch không an toàn nội tại trong cùng một vỏ ở điện áp tạo "
               "thành nguy cơ giật điện, hoặc thiết bị là thiết bị liên quan. "
               "Cần đặc biệt chú ý đến các hộp nối nhiều mạch chứa nhiều mạch "
               "an toàn nội tại."))
    b.append(p("<b>2.</b> Sự tách biệt được duy trì trong các hộp nối nhiều "
               "mạch. Đây là kiểm tra bên trong nhưng không cần cô lập trừ khi "
               "hộp chứa các mạch không an toàn nội tại ở thế năng tạo thành "
               "nguy cơ giật điện. Sự tách biệt giữa mạch an toàn nội tại và "
               "mạch không an toàn nội tại nên được duy trì theo cách quy "
               "định trong Chương 20 ở các mức quy định trong Chương 13."))
    b.append(p("<b>3.</b> Thiết bị rào chắn có loại đúng và được lắp đặt đúng. "
               "Đây là kiểm tra bên trong các hộp rào chắn nhưng chỉ cần cô "
               "lập khi hộp chứa các mạch không an toàn nội tại ở điện áp tạo "
               "thành nguy cơ giật điện. Nên kiểm tra nhãn của rào chắn để "
               "đảm bảo rào chắn đúng được lắp, xác nhận việc lắp đặt đúng "
               "của rào chắn (nếu lắp sai điều này thường sẽ rõ ràng qua thực "
               "tế là chúng không đối xứng quanh vị trí lắp), và xác minh sự "
               "tách biệt của các dây dẫn. Việc kết nối đúng thanh cân bằng "
               "thế (liên kết/tiếp đất) và sự cô lập của nó khỏi vỏ là quan "
               "trọng và nên được kiểm tra."))
    b.append(p("<b>4.</b> Cáp được tách biệt đúng và ống dẫn không chứa cả "
               "mạch an toàn nội tại lẫn mạch không an toàn nội tại. Đây là "
               "kiểm tra bên ngoài và thường nên xác nhận rằng cáp của mạch "
               "an toàn nội tại nằm trên máng khác hoặc trong ống dẫn khác "
               "với cáp của mạch không an toàn nội tại, hoặc nếu không phải "
               "vậy thì đó là theo thiết kế và cáp của mạch không an toàn nội "
               "tại được bọc giáp. Cũng nên kiểm tra ống dẫn để đảm bảo các "
               "dây dẫn dẫn vào đó không cấp cho cả hai loại mạch."))
    b.append(p("<i>Vỏ cấp áp</i>"))
    b.append(p("<b>1.</b> Ống dẫn vào và ra không bị hư hỏng. Đây là kiểm tra "
               "bên ngoài và nhằm đảm bảo không có hư hỏng đối với ống dẫn có "
               "thể gây rò rỉ khí vào hoặc ra khỏi ống dẫn vì điều này có thể "
               "làm nhiễm bẩn vỏ hoặc vùng xả, tùy theo hệ thống vận hành."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘wluch … tlus’.</b> Lớp OCR "
                  "đọc sai thành ‘wluch’ và ‘tlus’ ở mục 1; bản in là ‘which "
                  "… this’."))
    b.append(p("<b>2.</b> Nguồn cung cấp khí cấp áp không bị nhiễm bẩn. Đây là "
               "kiểm tra bên ngoài để đảm bảo các cửa lấy gió không gần bất "
               "kỳ cửa xả nào có thể làm nhiễm bẩn nguồn cấp áp hoặc, nếu "
               "nguồn cấp từ bình chứa hoặc khí nén, không có cửa xả gần cửa "
               "hút của máy nén hoặc bình chứa đúng là loại được quy định nếu "
               "nguồn cấp từ bình chứa."))
    b.append(p("<b>3.</b> Các thiết bị giám sát áp suất cấp áp và lưu lượng "
               "hoạt động đúng. Điều này có thể không liên quan đến việc mở "
               "vỏ nhưng sẽ liên quan đến việc ngắt khí cấp áp để đảm bảo "
               "nguồn cấp bị ngắt ở áp suất và lưu lượng quy định."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘The pressure and flow of "
                  "pressurizing gas is adequate’.</b> Bản in dùng động từ số "
                  "ít với chủ ngữ ghép; bản Anh giữ nguyên, bản Việt dịch theo "
                  "ý định."))
    b.append(p("<b>4.</b> Áp suất và lưu lượng của khí cấp áp là đầy đủ. Áp "
               "suất trong vỏ nên được giám sát để đảm bảo đúng như quy định "
               "và tương tự như vậy, lưu lượng khí ra khỏi vỏ. Thời gian thổi "
               "rửa trước khi cấp điện cũng nên được kiểm tra."))

    return "".join(b)


def body_en():
    b = []

    # ---- printed p.598: chapter opener (chapter h2 is owned by the shell).
    b.append(p("The features which provide explosion protection in electrical "
               "apparatus do not in many cases form parts necessary for "
               "satisfactory operation of installations (e.g., flameproof "
               "enclosure, pressurization, additional components necessary "
               "to achieve intrinsic safety, etc.). Thus in most cases there "
               "is no warning of failure of these features and the apparatus "
               "may continue to operate while having faults which make it "
               "ignition capable. For this reason a formal and exhaustive "
               "inspection procedure, backed by detailed testing and "
               "maintenance procedures, is necessary."))
    b.append(note("<b>Printed-source feature: chapter opener.</b> The page "
                  "carries the ornament ‘— 21 —’ between rules and a "
                  "four-line bold italic title. The chapter title is emitted "
                  "by the shell; this module begins with the opening "
                  "paragraph."))

    # ---- 21.1 Documentation (printed pp.598-599).
    b.append(h3("21.1 Documentation", "21.1 Documentation"))
    b.append(note("<b>Printed-source feature: ‘21 .I’.</b> The OCR text layer "
                  "reads the heading as ‘21 .I Documentation’ (space before "
                  "the period, capital ‘I’); the print reads ‘21.1 "
                  "Documentation’."))
    b.append(p("The security of a factory, location, plant or area where an "
               "explosive atmosphere can occur is heavily dependent upon the "
               "electrical installations therein. For this reason all "
               "installations must be fully documented and this documentation "
               "must be made available to those concerned with the operation, "
               "maintenance and inspection of the installations to ensure "
               "that they are aware of the detail of the safety features of "
               "the installation. Such information should be comprehensive "
               "and should include among other information of a more "
               "particular nature:"))
    b.append(p("<b>1.</b> Appropriate area classification drawings showing "
               "the zone of the hazardous area where all parts of all "
               "electrical installations are located, the sub-grouping of all "
               "gases, vapours and mists present, and the ignition temperature "
               "of any gases, vapours, mists and dusts."))
    b.append(p("<b>2.</b> Certificates/approval documents for all items of "
               "certified/approved apparatus, the sub-grouping and surface "
               "temperature classification awarded, and any information "
               "necessary to highlight any special installation requirements "
               "included in the certificate/approval for a particular "
               "installation."))
    b.append(p("<b>3.</b> Sub-grouping, if appropriate, and maximum surface "
               "temperature information on all non-certified apparatus "
               "included in the installation, full justification for its use "
               "and any special installation requirements necessary."))
    b.append(p("<b>4.</b> Details of the specific type of interconnecting "
               "cabling required, and the electrical protection devices and "
               "settings specified for the installation."))
    b.append(p("<b>5.</b> Any specific additional information, such as purging "
               "requirements and shut-down features for pressurized apparatus "
               "and its control gear, and multicore cables for intrinsically "
               "safe installations, etc."))
    b.append(p("All of this information will be necessary to prepare any "
               "inspection schedules and plan testing and maintenance "
               "activities."))
    b.append(note("<b>Printed-source feature: line-break hyphens.</b> The OCR "
                  "layer inserts line-break hyphen markers into words such as "
                  "‘instal-lations’, ‘sched-ules’, ‘sand-filled’, "
                  "‘non-intrinsically’, ‘intrinsi-cally’ and ‘like-wise’; "
                  "the print shows ordinary line-break hyphens, so the words "
                  "are rejoined."))

    # ---- 21.2 Detailed inspection requirements (printed p.599).
    b.append(h3("21.2 Detailed inspection requirements",
                "21.2 Detailed inspection requirements"))
    b.append(p("There are three types of inspection which can be used and "
               "these are as follows:"))
    b.append(p("<b>1.</b> Initial inspection, which is a fully detailed "
               "inspection and is necessary after initial installation or "
               "replacement of apparatus before the installation is energized "
               "or re-energized."))
    b.append(p("<b>2.</b> Routine inspection, which is essentially as detailed "
               "as the initial inspection but may utilize sampling techniques "
               "where appropriate. This inspection normally requires isolation "
               "of the installations being inspected for at least part of the "
               "inspection procedure. As it is detailed it will use the same "
               "criteria as the initial inspection in most cases."))
    b.append(p("<b>3.</b> Visual inspection, which is a more cursory inspection "
               "looking for obvious external problems, such as corrosion or "
               "damage, and which will not normally require isolation of the "
               "installation unless any potential problems are identified when "
               "it should trigger a detailed inspection of the installation or "
               "part of the installation in question, carried out on the basis "
               "of the initial inspection criteria."))

    # ---- 21.2.1 Initial inspection (printed pp.599-600).
    b.append(h4("21.2.1 Initial inspection", "21.2.1 Initial inspection"))
    b.append(note("<b>Printed-source feature: the 21.2.1 heading.</b> The "
                  "heading is printed in italics; it is rendered here as h4 "
                  "by house convention."))
    b.append(p("The initial inspection is intended to ensure that an "
               "installation satisfies its design criteria and is suitable "
               "for its location of installation at the outset. It must be "
               "carried out on all installations after they are completed and "
               "before they are energized. How this is done will vary as the "
               "conditions vary."))
    b.append(p("For a new plant, factory or location, or extensions of these, "
               "it is better to carry out the initial inspection of the "
               "installations together as near to the commissioning date as "
               "possible but before the energization of the location takes "
               "place, or flammable materials are brought to site. This makes "
               "the work easier as the locations are not hazardous areas at "
               "the time of inspection, but also is more likely to pick up "
               "damage or changes inadvertently made after completion of the "
               "installation and which often occur when later installations "
               "are carried out."))
    b.append(p("The initial inspection for all types of explosion protected "
               "installation should include the following listed items but "
               "may include additional items where particular installations "
               "require features which make them necessary. The basis on "
               "which such a judgement would be made is that if an "
               "installation feature is considered necessary for explosion "
               "protection purposes (e.g., a special guard where the risk of "
               "mechanical damage is unusually high) then it must form part "
               "of all inspection procedures."))

    # ---- general initial-inspection list, items 1-16 (pp.600-601).
    b.append(p("<b>1.</b> The apparatus should be of a protection concept "
               "appropriate to its Zone of installation. This is normally "
               "identified by information on the apparatus label."))
    b.append(p("<b>2.</b> The apparatus should be of a sub-group (if the "
               "protection concept is subject to sub-grouping) appropriate to "
               "the expected explosive atmosphere. This is normally identified "
               "by information on the apparatus label."))
    b.append(p("<b>3.</b> The apparatus should be of a surface temperature "
               "class appropriate to the expected explosive atmosphere. This "
               "is normally identified by information on the apparatus label."))
    b.append(p("<b>4.</b> The apparatus carries the correct circuit "
               "(installation) identification. All installed apparatus must "
               "be uniquely identified to permit identification of the correct "
               "selection and installation information at a later date. This "
               "constitutes the inspection of individual installation labelling "
               "against its design requirement."))
    b.append(p("<b>5.</b> There is no evidence of damage or corrosion on the "
               "outside of the enclosure and no undue accumulation of dust or "
               "dirt. This is a visual inspection carried out from the outside "
               "of the enclosure to identify deterioration of the enclosure or "
               "accumulation of materials which could harbour corrosion "
               "agents."))
    b.append(note("<b>Printed-source feature: ‘identdy deterioration’.</b> "
                  "OCR reads ‘identdy’ in place of ‘identify’ and inserts a "
                  "line-break hyphen; the print reads ‘identify "
                  "deterioration’. The EN text keeps the printed word."))
    b.append(p("<b>6.</b> There is no undue accumulation of dust or corrosion "
               "inside the enclosure, gaskets are undamaged and all electrical "
               "connections are tight including earth connections. This is an "
               "internal inspection and requires apparatus to be isolated from "
               "its source of supply and have its cover removed. Tools are "
               "necessary for tightness inspection."))
    b.append(p("<b>7.</b> Lamps are of correct rating and type. This is an "
               "internal inspection and consists of an examination of the "
               "markings of all lamps to ensure they are the ones identified "
               "on certificates/approvals. This usually requires the removal "
               "of covers and the apparatus must be isolated for the "
               "inspection."))
    b.append(p("<b>8.</b> There are no signs of deterioration of encapsulating "
               "materials in enclosures and stopper and cable boxes and "
               "stopper and cable boxes are properly filled as specified. "
               "This is a visual inspection inside enclosures and requires "
               "removal of the enclosure cover. In the case of stopper and "
               "cable boxes removal of the filling plug to ensure that the "
               "filling is present and appears intact is sufficient, as "
               "further inspection in these might be counterproductive in "
               "damaging the box. This is an internal inspection requiring the "
               "removal of covers and the apparatus must be isolated."))
    b.append(note("<b>Printed-source feature: duplicated phrase in item 8.</b> "
                  "The print reads ‘in enclosures and stopper and cable boxes "
                  "and stopper and cable boxes are properly filled as "
                  "specified’; the repetition is retained in EN."))
    b.append(p("<b>9.</b> Motor air gaps and other running clearance are "
               "correct. This may be either an external or internal inspection "
               "depending upon machine construction. It seeks to identify undue "
               "wear or distortion due to damage-causing changes in "
               "rotor/stator clearances or fan clearances. Where it is "
               "necessary to remove covers exposing live terminals, etc., the "
               "machine must be isolated for this."))
    b.append(note("<b>Printed-source feature: ‘fis may’.</b> OCR reads ‘fis’ "
                  "for ‘This’ at the start of item 9; the print reads ‘This "
                  "may be either an external or internal inspection...’."))
    b.append(p("<b>10.</b> There are no unauthorized modifications. This is a "
               "visual inspection which may be both external and internal and "
               "is seeking signs of modification. Where it is internal the "
               "apparatus must be isolated before the enclosure cover is "
               "removed."))
    b.append(p("<b>11.</b> Bolts glands and stoppers are tight. This is an "
               "external examination in which enclosure retaining bolts, "
               "glands, stoppers, external earth connections, etc., are checked "
               "for tightness using tools as necessary. If inspection (4.) is "
               "carried out this inspection will follow that."))
    b.append(note("<b>Printed-source feature: ‘Bolts glands and stoppers’.</b> "
                  "Item 11 is printed without a comma after ‘Bolts’ and with "
                  "‘inspection (4.)’ (period inside the parentheses); both "
                  "are retained."))
    b.append(p("<b>12.</b> Connections to the potential equalization system "
               "(bonding connections) are undamaged and secure and earthing "
               "conductors are likewise undamaged and secure. This is an "
               "external inspection of all bonding and earthing conductors "
               "together with a check that all bonding and earthing "
               "connections, including those which also form enclosure "
               "fixings, are tight and the areas around them are clean and "
               "free from corrosion."))
    b.append(note("<b>Printed-source feature: ‘C~~ecti~ns’.</b> The OCR layer "
                  "corrupts the opening word of item 12; the print reads "
                  "‘Connections to the potential equalization system’."))
    b.append(p("<b>13.</b> Any external guards around apparatus or cable "
               "trays or ducts or conduits are present and undamaged. This is "
               "an external inspection and is a physical inspection of any "
               "special guards which are fitted to protect apparatus or cables "
               "and conduits."))
    b.append(p("<b>14.</b> Electrical protection is satisfactory. This is a "
               "visual inspection of such things as fuses, circuit breakers, "
               "and similar devices, but may require opening of fuse and "
               "switch cabinets mainly in the non-hazardous area. Isolation is "
               "not always necessary but where the physical inspection is "
               "carried out with fuses or switches energized only suitably "
               "qualified personnel may carry out the inspection, and the "
               "devices must be labelled in such a way that it is not "
               "necessary to touch or move them or use such things as mirrors "
               "which require close access be used. Where these close access "
               "techniques have to be used then isolation becomes necessary."))
    b.append(note("<b>Printed-source feature: ‘require close access be "
                  "used’.</b> The print omits ‘to’ in this construction; the "
                  "EN text keeps it as printed."))
    b.append(p("<b>15.</b> External protection applied to apparatus to prevent "
               "corrosion is present and undamaged. This is an external "
               "inspection to ensure that any applications intended to provide "
               "environmental protection are in place and have not been "
               "damaged. Greases applied to joints and gaskets, tape and gland "
               "boots are typical of what is included."))
    b.append(p("<b>16.</b> Cables and conduits are undamaged. This is an "
               "external physical inspection of cables, conduits, trays and "
               "ducts to ensure that no damage has occurred to sheaths, etc. "
               "Where cables are led underground in sand-filled trenches or "
               "through sandboxes it is not necessary to remove the sand "
               "unless there is evidence of disturbance which cannot be "
               "accounted for by construction, modification or maintenance "
               "activities."))

    # ---- concept-specific additional inspections (printed pp.602-603).
    b.append(p("The above initial inspections will need to be augmented by "
               "specific additional inspections which will be particular to "
               "the protection concept in question. These will include the "
               "following:"))
    b.append(p("<i>Flameproof enclosure</i>"))
    b.append(p("<b>1.</b> Enclosures, fixing bolts, enclosure glasses and any "
               "glass/metal seals show no external damage. This is an external "
               "inspection to identify any damage to enclosures or glasses and "
               "glass/metal seals which form part of the flameproof enclosure "
               "and to ensure that gaps are not unduly obstructed by paint or "
               "dirt. It is also intended to ensure that bolts of the correct "
               "tensile specification are used. These can be identified by the "
               "head marking usually applied to identify bolt quality."))
    b.append(p("<b>2.</b> There are no unacceptable external obstructions to "
               "flamepaths. This is an examination of the site surrounding a "
               "flameproof enclosure to ensure that there are no external "
               "obstructions to the flamepaths which are not a part of the "
               "enclosure, within the specified minimum distances (See "
               "Chapter 10)."))
    b.append(note("<b>Printed-source feature: ‘(See Chapter 10)’.</b> Item 2 "
                  "capitalizes ‘See’ while item 4 has lower-case ‘see’; both "
                  "forms are retained in EN."))
    b.append(p("<b>3.</b> Cable glands and stopper boxes are of the correct "
               "type. This is an external inspection to identify, by their "
               "marking, that cable glands and stopper boxes are of the "
               "correct type."))
    b.append(p("<b>4.</b> Flange gap dimensions are correct. This is a check "
               "with feeler gauges to ensure that flange gaps have not opened "
               "to above their maximum permissible size. The feeler gauge used "
               "should be equal to the maximum specified gap (which may be "
               "different from the maximum permissible gap specified for the "
               "particular sub-group - see Chapter 10) plus 0.05mm. This "
               "addition is to ensure that enclosures are not rejected when "
               "the gaps only equal the maximum specified gap. It should be "
               "noted that there is no necessity to ensure that the gap "
               "exceeds a specified minimum as no specified minimum exists. "
               "Cylindrical gaps and spigot joints cannot be easily measured "
               "in the field due to their configuration. They are not, "
               "however, as easily distorted as flange gaps and this checking "
               "procedure is not normally necessary."))
    b.append(note("<b>Printed-source feature: ‘plus 0.05mm’.</b> The print has "
                  "no space between value and unit and uses a spaced hyphen "
                  "before ‘see Chapter 10’; both are retained in EN."))
    b.append(p("<b>5.</b> Flamepaths and internal parts of glasses and "
               "glass/metal seals are undamaged. The flanges and internal "
               "parts of glass mountings and glass/metal seals should be "
               "examined for damage or corrosion effects. This is an internal "
               "inspection requiring the removal of covers and the apparatus "
               "must be isolated before they are removed."))
    b.append(p("<i>Intrinsically safe installations</i>"))
    b.append(p("<b>1.</b> There are no unauthorized connections to the "
               "potential equalization (bonding) system. This is an internal "
               "inspection but because the circuits are intrinsically safe "
               "isolation is not required unless there are non-intrinsically "
               "safe circuits in the same enclosure at voltages which "
               "constitute an electric shock risk, or the apparatus is "
               "associated apparatus. Particular attention should be paid to "
               "multi-circuit junction boxes containing several intrinsically "
               "safe circuits."))
    b.append(p("<b>2.</b> Segregation is maintained in multi-circuit junction "
               "boxes. This is an internal inspection but isolation is not "
               "necessary unless the box contains non-intrinsically safe "
               "circuits at potentials which constitute an electric shock "
               "risk. Segregation between intrinsically safe and "
               "non-intrinsically safe circuits should be maintained in the "
               "way specified in Chapter 20 to the levels specified in Chapter "
               "13."))
    b.append(p("<b>3.</b> Barrier devices are of the correct type and "
               "correctly mounted. This is an internal inspection of barrier "
               "boxes but isolation is only necessary when the box contains "
               "non-intrinsically safe circuits at voltages which constitute "
               "an electric shock risk. Barrier labels should be inspected to "
               "ensure that the correct barriers are fitted, the correct "
               "mounting of barriers should be confirmed (if they are "
               "incorrectly mounted this will be obvious usually by the fact "
               "that they will be asymmetrical about their mounting), and "
               "segregation of conductors should be verified. The correct "
               "connection of the potential equalization (bonding/earth) bar "
               "and its isolation from the enclosure are important and should "
               "be checked."))
    b.append(p("<b>4.</b> Cables are correctly segregated and conduits do not "
               "contain both intrinsically safe and non-intrinsically safe "
               "circuits. This is an external inspection and it should "
               "normally confirm that intrinsically safe circuit cables are "
               "on different trays or in different ducts to non-intrinsically "
               "safe circuit cables or, where they are not, this is by design "
               "and the non-intrinsically safe circuit cables are armoured. "
               "Conduits should also be checked to ensure that the conductors "
               "led in them do not feed both types of circuit."))
    b.append(p("<i>Pressurized enclosures</i>"))
    b.append(p("<b>1.</b> Inlet and exit ducting is undamaged. This is an "
               "external inspection and is intended to ensure that there is "
               "no damage to the ducting which could cause gas leakage into "
               "or out of the ducting as this could contaminate the enclosure "
               "or exhaust area dependent upon the operating system."))
    b.append(note("<b>Printed-source feature: ‘wluch … tlus’.</b> OCR reads "
                  "‘wluch’ and ‘tlus’ in item 1; the print reads ‘which … "
                  "this’."))
    b.append(p("<b>2.</b> Pressurizing gas supplies are free from "
               "contamination. This is an external inspection to ensure that "
               "air inlets are not close to any exhausts which could "
               "contaminate the pressurization supply or, if the supply is "
               "from a cylinder or compressed air, there is no exhaust near "
               "to the compressor inlet or the cylinder is that specified if "
               "the supply is from a cylinder."))
    b.append(p("<b>3.</b> The pressurizing and flow monitoring devices are "
               "operating properly. This may not involve opening the enclosure "
               "but will involve shutting off the pressurizing gas to ensure "
               "that the supplies trip at the pressure and flow specified."))
    b.append(note("<b>Printed-source feature: ‘The pressure and flow of "
                  "pressurizing gas is adequate’.</b> The print uses a "
                  "singular verb with a compound subject; the EN text keeps "
                  "it as printed."))
    b.append(p("<b>4.</b> The pressure and flow of pressurizing gas is "
               "adequate. The enclosure pressure should be monitored to ensure "
               "that it is as specified and, likewise, the flow out of the "
               "enclosure. The pre-energization purge period should also be "
               "checked."))

    return "".join(b)
