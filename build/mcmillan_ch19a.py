# -*- coding: utf-8 -*-
"""McMillan Ch.19 prose module A — printed pp. 538-544 (PDF pp. 559-565).

Chapter opening and standards block; 19.1 Standards for pressurization;
19.2 Certification/approval (both unnumbered subheads); 19.3 Basic
installation approach (Unpressurized situations, Electrical isolation);
19.4 Pressurization arrangements (Static pressurization, leakage
compensation, continuous dilution, enclosure overpressure, spark
arresters) and 19.4.1 with the purge-time equation. No figures, no
chapter h2 (owned by the shell), no reference list. The text continues
mid-sentence on printed p.545, which belongs to module B.
"""
from mcmillan_common import h3, h4, p, note, table, eq
import mcmillan_tbl19_1_3 as T1


def body_vi():
    b = []

    # ---- printed p.538: chapter opening. The chapter h2 is owned by the shell.
    b.append(p("<b>BS 5345, Part 5 (1983)</b><br><b>BS/EN 50016 (1995)</b>"
               "<br><b>BS/EN 60079-14 (1997)</b>"))
    b.append(note("<b>Đặc điểm của nguyên bản: phần mở đầu chương và khối tiêu chuẩn.</b> "
                  "Ảnh in cho thấy số chương được căn giữa và tiêu đề in đậm nghiêng "
                  "gồm ba dòng, tiếp theo là ba trích dẫn in đậm, căn giữa theo thứ "
                  "tự BS 5345, Part 5 (1983) → BS/EN 50016 (1995) → BS/EN 60079-14 "
                  "(1997); lớp văn bản PDF làm mất định dạng này (và đọc chữ cái "
                  "đầu của tiêu đề là ‘l’ thường). Các chỉ số trên ¹–⁶ là số tham "
                  "chiếu được in, không có nội dung trên các trang này; lớp văn bản "
                  "PDF làm phẳng chúng thành chữ số ở cuối tên tiêu chuẩn (ví dụ "
                  "‘EN 500164’, ‘Part 55’, ‘BS/EN 600796’). Chính tả Anh–Mỹ trộn lẫn "
                  "và sự không nhất quán của dấu phẩy trong tên tiêu chuẩn (BS 5501 "
                  "Part 3 so với BS 5345, Part 5) được giữ như bản in."))
    b.append(p("Kỹ thuật cấp áp đã được sử dụng gần như từ khi kỹ thuật vỏ chống cháy "
               "cổ điển ra đời, nhưng cho đến khi các Tiêu chuẩn Châu Âu xuất hiện, "
               "nó luôn được áp dụng một cách đặc thù, được nhắc đến trong một Quy "
               "tắc thực hành nhưng không có yêu cầu chi tiết như một khái niệm bảo "
               "vệ chính thức. Điều này không có gì đáng ngạc nhiên vì kỹ thuật này "
               "dựa vào sự can thiệp bên ngoài, đưa một môi trường cấp áp (khí trơ "
               "hoặc không khí) vào thiết bị từ một nguồn bên ngoài và giám sát nó "
               "bằng các thiết bị giám sát bên ngoài vốn điều khiển các thiết bị "
               "bảo vệ bên ngoài. Vì vậy, việc sử dụng nó chủ yếu dành cho các phòng "
               "và thiết bị mà các khái niệm bảo vệ khác không thể áp dụng. Dù đây "
               "là quan điểm của Anh, nó không nhất thiết được chia sẻ ở các quốc "
               "gia khác: ví dụ, tại Hoa Kỳ kỹ thuật này được mô tả chi tiết trong "
               "Bộ luật Điện Quốc gia¹. Tương tự, ở một số quốc gia khác tại Châu "
               "Âu, kỹ thuật này được xác định chính thức hơn nhiều."))
    b.append(p("Khi các cuộc thảo luận bắt đầu tại CENELEC² nhằm xây dựng dải Tiêu "
               "chuẩn EN 500 bao phủ tất cả các khái niệm bảo vệ được công nhận, "
               "cấp áp là một trong các kỹ thuật nằm trong danh sách cần thảo luận. "
               "Sự phát triển của dầu Biển Bắc cũng tạo ra các yêu cầu đối với thiết "
               "bị dùng trong khu vực nguy hiểm mà trên thực tế chỉ có thể giải "
               "quyết một cách kinh tế bằng cấp áp, điều này tiếp thêm động lực cho "
               "kỹ thuật, cũng như sự mở rộng nhanh chóng của thiết bị phân tích "
               "phức tạp sau khi bóng bán dẫn ra đời. Những thực tế này dẫn đến sự "
               "công nhận rằng cấp áp là một kỹ thuật đáng được xếp cùng tất cả các "
               "kỹ thuật chính thức khác, như vỏ chống cháy và an toàn nội tại. Do "
               "đó, sự quan tâm đến việc xây dựng một Tiêu chuẩn Châu Âu cho kỹ "
               "thuật này ngày càng tăng."))
    b.append(p("Ngoài ra, một doanh nhân Anh nhận ra tiềm năng của kỹ thuật này và "
               "khi khai thác nó đã dẫn đến kết quả là phần lớn công việc phát "
               "triển và ứng dụng thực tế ban đầu của kỹ thuật được thực hiện tại "
               "Anh."))

    # ---- printed p.539: 19.1, 19.2.
    b.append(h3("19.1 Tiêu chuẩn về cấp áp", "19.1 Standards for pressurization"))
    b.append(p("Tiêu chuẩn đầu tiên là BS 5501 Part 3 (1977)³, bản văn của Anh cho "
               "EN 50016⁴ (Tiêu chuẩn Châu Âu đầu tiên về kỹ thuật này), nhưng Tiêu "
               "chuẩn này chỉ bao phủ thiết bị mà không có khí quyển dễ cháy nào "
               "được đưa vào một cách có chủ đích, cũng như không có khả năng có "
               "người ở bên trong. Trong những trường hợp đó, cấp áp thường được "
               "lấy từ nguồn khí nén hoặc khí trơ nén để tiện lợi, mặc dù không có "
               "lý do gì — nếu việc đó thuận tiện hơn — lại không thể dùng hệ thống "
               "do quạt dẫn, dùng quạt thổi không khí hoặc khí vào một vỏ qua một "
               "ống dẫn (thực tế các hệ thống như vậy thường gặp đối với các phòng "
               "nằm ngoài phạm vi của Tiêu chuẩn nhưng được cấp áp theo BS 5345, "
               "Part 5⁵)."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘had it it been’.</b> Bản in viết "
                  "‘if it had it been more convenient’ với chữ ‘it’ bị lặp lại; "
                  "bản tiếng Anh giữ nguyên, còn bản tiếng Việt dịch theo nghĩa "
                  "dự định."))
    b.append(p("Ấn bản thứ hai của Tiêu chuẩn Châu Âu, xuất hiện tại Anh với tên "
               "BS/EN 50016 vào năm 1996, đã sửa đổi một phần điều này bằng cách đưa "
               "vào các thiết bị có vật liệu dễ cháy được dẫn vào vỏ, để kỹ thuật "
               "này có thể dùng cho những thứ như máy phân tích. Tuy nhiên, Tiêu "
               "chuẩn này vẫn không bao gồm các vỏ mà người đi vào, dù có hay không "
               "có vật liệu dễ cháy được dẫn ống vào bên trong."))

    b.append(h3("19.2 Chứng nhận/phê duyệt", "19.2 Certification/approval"))
    b.append(p("Vì vậy, tình hình hiện nay đối với cấp áp là như sau."))
    b.append(h4("Vỏ không có chất dễ cháy đi vào", "Enclosures without entry of flammables"))
    b.append(p("Vỏ thiết bị của những thứ như thiết bị đóng cắt, động cơ, màn hình "
               "hiển thị và dụng cụ đo, cũng như các vỏ lớn hơn chứa nhiều thiết bị "
               "như vậy, có thể được chứng nhận/phê duyệt theo BS/EN 50016⁴ với "
               "điều kiện không thể có người đi vào. Các vỏ như phòng điều khiển, "
               "xưởng hoặc các vỏ hay tòa nhà lớn khác, nơi có quy định cho người "
               "tiếp cận, không thể được chứng nhận/phê duyệt (ngoại trừ có thể là "
               "được bảo vệ đặc biệt ‘s’) vì không có Tiêu chuẩn nào tồn tại. Cần "
               "lưu ý, tuy nhiên, rằng Quy tắc thực hành Quốc gia của Anh, BS 5345, "
               "Part 5⁵ đưa ra hướng dẫn về việc áp dụng kỹ thuật này cho những nơi "
               "như vậy. Tiêu chuẩn thay thế cho BS 5345, Part 5 (BS/EN 60079⁶), "
               "sắp được xuất bản, chỉ giới hạn ở thiết bị được cấp áp ‘p’ và do đó "
               "ở thiết bị tuân thủ BS/EN 50016, vốn không bao gồm loại phòng hoặc "
               "vỏ này."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘limits itself, to’.</b> Bản in có "
                  "dấu phẩy thừa sau ‘itself’; bản tiếng Anh giữ nguyên, còn bản "
                  "tiếng Việt dịch theo nghĩa dự định."))
    b.append(h4("Vỏ có chất dễ cháy đi vào", "Enclosures with entry of flammables"))
    b.append(p("Thiết bị có chất dễ cháy đi vào, chẳng hạn như máy sắc ký và các máy "
               "phân tích khác, có thể được chứng nhận/phê duyệt với điều kiện không "
               "có khả năng người đi vào thiết bị, hoặc nếu thiết bị đủ lớn để"))
    b.append(p("việc đi vào đó bị ngăn cản. Tiêu chuẩn phù hợp trong trường hợp này "
               "lại là BS/EN 50016⁴. Các tòa nhà và vỏ khác có chất dễ cháy đi vào, "
               "chẳng hạn như nhà máy phân tích, phòng thí nghiệm nằm trong khu vực "
               "nguy hiểm và các vị trí tương tự nơi nhân viên cần tiếp cận, không "
               "được bao phủ bởi Tiêu chuẩn thiết bị nào và do đó không thể được "
               "chứng nhận/phê duyệt, ngoại trừ có thể là được bảo vệ đặc biệt 's'. "
               "Chúng được đề cập trong BS 5345, Part 5⁵, nhưng tiêu chuẩn thay thế "
               "được đề xuất, BS/EN 60079⁶, chỉ giới hạn ở thiết bị được cấp áp 'p' "
               "và do đó ở thiết bị tuân thủ BS/EN 50016, vốn loại trừ loại tòa nhà "
               "này."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘They are, covered in’.</b> Bản in có "
                  "dấu phẩy thừa sau ‘are’; bản tiếng Anh giữ nguyên, còn bản tiếng "
                  "Việt dịch theo nghĩa dự định."))

    # ---- printed p.540: 19.3.
    b.append(h3("19.3 Cách tiếp cận lắp đặt cơ bản", "19.3 Basic installation approach"))
    b.append(p("Tất cả vỏ được cấp áp, dù cấp áp bằng cách nào, đều cần được lắp đặt "
               "có tính đến các khuyến nghị lắp đặt chung nêu trong Chương 18."))
    b.append(h4("Tình huống không cấp áp", "Unpressurized situations"))
    b.append(p("Ngoài các yêu cầu lắp đặt chung, cần lưu ý rằng đôi khi các vỏ này "
               "được để không cấp áp với các mạch điện bên trong đã được cắt điện. "
               "Do đó, áp suất dư bên trong vỏ khi được cấp áp không thể được tin "
               "cậy để loại trừ môi trường bên ngoài, vì nó sẽ không hiện diện vào "
               "những thời điểm đó. Vỏ cần có mức độ kín nhất định khi không có cấp "
               "áp để các thứ như hơi ẩm và bụi bị loại trừ thỏa đáng. Dù các mạch "
               "bên trong đã được cách ly, một khi những yếu tố đó đã xâm nhập vào "
               "vỏ, chúng có thể gây sự cố khi cấp điện lại và ảnh hưởng bất lợi "
               "đến các tính năng an toàn. Điều này có nghĩa, ví dụ, một vỏ lắp ngoài "
               "trời sẽ cần ít nhất IP54 khi không cấp áp. Tính toàn vẹn này không "
               "nhất thiết phải mở rộng đến các lối ra áp suất của vỏ, nhưng chúng "
               "phải được thiết kế để ngăn hơi ẩm và bụi xâm nhập bằng cấu hình thay "
               "vì bằng chính vỏ. Các đầu vào và đầu ra cấp áp và xả thanh trừng "
               "cũng cần được thiết kế sao cho khi không có cấp áp, chúng không cho "
               "khí quyển nổ bên ngoài vào dễ dàng hơn phần còn lại của vỏ."))
    b.append(p("Những nhu cầu này có thể bao gồm việc lắp các nắp che trên các lối "
               "ra, nhưng ít có khả năng cần chú ý đến các lối vào vì cấu hình của "
               "chúng (chúng thường được bịt kín và chỉ nối với ống dẫn hoặc đường "
               "ống kín)."))
    b.append(h4("Cách ly điện", "Electrical isolation"))
    b.append(p("Các phương tiện cách ly tự động dùng khi cấp áp bị mất cần cách ly "
               "tất cả mạch điện đi vào vỏ, trừ khi các mạch đó được làm an toàn theo "
               "cách khác để dùng trong khí quyển nổ (ví dụ, bằng cách là an toàn "
               "nội tại). Cần lưu ý rằng các mạch được dẫn vào vỏ như an toàn nội tại "
               "có thể không còn như vậy khi thiết bị được cấp áp được cấp điện, và "
               "việc lắp đặt phải tính đến điều này."))

    # ---- printed p.541: 19.4 and the interrupted Static pressurization sentence.
    b.append(h3("19.4 Các sắp xếp cấp áp", "19.4 Pressurization arrangements"))
    b.append(p("Có ba phương pháp cấp áp chính: cấp áp tĩnh; cấp áp bù rò rỉ; và cấp "
               "áp pha loãng liên tục. Bảng 19.1 và Bảng 19.2 tóm tắt các cách sử "
               "dụng có thể có của các môi trường cấp áp khác nhau này."))
    b.append(h4("Cấp áp tĩnh", "Static pressurization"))
    b.append(p("Cấp áp tĩnh chỉ dùng được khi không có khả năng phát thải vật liệu "
               "dễ cháy bên trong vỏ (tức là khi bất kỳ vật liệu dễ cháy nào được dẫn "
               "vào vỏ đều được chứa chắc chắn trong một vỏ khác nằm bên trong vỏ "
               "được cấp áp). Cấp áp tĩnh không cần"))
    b.append(note("<b>Đặc điểm của nguyên bản: câu bị ngắt bởi các bảng.</b> Trong "
                  "bản in, câu ‘Static pressurization does not need any supply of "
                  "protective gas…’ bị ngắt bởi Bảng 19.1 và Bảng 19.2 trên trang in "
                  "541 và tiếp tục trên trang in 542. Cả hai bản ngôn ngữ đều giữ "
                  "nguyên chỗ ngắt này."))
    b.append(table(T1.HEAD191_VI, T1.ROWS191_VI, T1.CAPTION191_VI))
    b.append(note(T1.NOTE191_VI))
    b.append(table(T1.HEAD192_VI, T1.ROWS192_VI, T1.CAPTION192_VI))
    b.append(note(T1.NOTE192_VI))
    # ---- printed p.542: resumed sentence.
    b.append(p("bất kỳ nguồn cung cấp khí bảo vệ nào trong khu vực nguy hiểm, vì khí "
               "được nạp ở khu vực không nguy hiểm rồi được bịt kín trước khi đưa vào "
               "khu vực nguy hiểm. Loại thiết bị này thường được nạp khí bảo vệ, phải "
               "là khí trơ, tới một áp suất sao cho tổn thất áp suất trong khi sử "
               "dụng không gây vấn đề. Yêu cầu cấp áp của nó sẽ được quy định trong "
               "tài liệu chứng nhận/phê duyệt nhưng không liên quan trực tiếp đến "
               "việc lắp đặt của nó. Vì vậy, thiết bị có cấp áp tĩnh nên được lắp đặt "
               "theo các yêu cầu lắp đặt chung trong Chương 18, và các thiết bị cảm "
               "biến mất áp suất của nó được xử lý như mô tả tại Mục 19.5."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘as described Section 19.5’.</b> Bản "
                  "in thiếu chữ ‘in’ sau ‘described’; bản tiếng Anh giữ nguyên, còn "
                  "bản tiếng Việt dịch theo nghĩa dự định."))
    b.append(h4("Cấp áp bù rò rỉ", "Pressurization with leakage compensation"))
    b.append(p("Cấp áp bù rò rỉ bằng không khí thường chỉ có thể thực hiện khi không "
               "có phát thải vật liệu dễ cháy bên trong vỏ và không có người truy cập "
               "bình thường. Điều này loại bỏ sự cần thiết phải có dòng khí bảo vệ "
               "chảy liên tục qua vỏ. Lý do cấm sử dụng khi có người hiện diện là "
               "khả năng tích tụ khí độc hoặc khí gây ngạt bên trong vỏ nếu nó không "
               "được quét sạch định kỳ bằng không khí sạch."))
    b.append(p("Cấp áp bù rò rỉ bằng khí trơ được chấp nhận trong những trường hợp "
               "việc dùng không khí được chấp nhận và, thêm vào đó, khi có khả năng "
               "phát thải vật liệu dễ cháy bên trong vỏ, vì dù nó có thể không pha "
               "loãng sự phát thải đó, nó loại bỏ oxy, có tác dụng tương tự. Rõ ràng "
               "việc dùng khí trơ ở nơi người có thể đi vào vỏ là không được chấp "
               "nhận."))
    b.append(h4("Cấp áp pha loãng liên tục", "Pressurization with continuous dilution"))
    b.append(p("Khi có phát thải xảy ra bên trong vỏ, việc dùng cấp áp pha loãng "
               "liên tục bằng không khí, thay vì bù rò rỉ, được sử dụng phổ biến hơn "
               "vì nó cho phép pha loãng khí quyển dễ cháy xuống dưới giới hạn nổ "
               "dưới bên trong vỏ và nhờ đó ngăn ngừa sự cháy hoặc sự phát thải khí "
               "quyển nổ ra khỏi vỏ. Chỉ có thể làm được điều này, tuy nhiên, khi "
               "sự phát thải được kiểm soát sao cho có thể bảo đảm việc pha loãng, và "
               "nơi không phải vậy thì phải chuyển sang dùng khí trơ. Sự hiện diện "
               "của người được chấp nhận khi môi trường pha loãng là không khí, với "
               "điều kiện các tính chất khác của bất kỳ sự phát thải nào cũng được "
               "chấp nhận cho người truy cập, nhưng trong trường hợp dùng khí trơ "
               "thì sự truy cập đó đương nhiên không được chấp nhận."))
    b.append(h4("Áp suất dư của vỏ", "Enclosure overpressure"))
    b.append(p("Trong mọi trường hợp, áp suất dư tối thiểu được chấp nhận để bảo "
               "đảm không có vật liệu dễ cháy từ khí quyển xung quanh đi vào là "
               "50N/m², và trong những trường hợp cụ thể (ví dụ, khi vỏ phải chịu "
               "gió mạnh với tần suất bất thường) áp suất tối thiểu yêu cầu có thể"))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘50N/m²’.</b> Bản in viết ‘50N/m²’ "
                  "(không có khoảng trắng, chỉ số ² ở dạng trên) trên trang in 542; "
                  "về sau trong chương dùng ‘50 N/m²’ có khoảng trắng. Bản tiếng "
                  "Anh giữ nguyên dạng in đầu."))
    # ---- printed p.543.
    b.append(p("cao hơn để bảo đảm an toàn chống lại sự xâm nhập của khí quyển bên "
               "ngoài. Trong mọi trường hợp, cần lắp các thiết bị bảo vệ để nhận "
               "diện những tình huống áp suất giảm xuống dưới mức tối thiểu quy "
               "định."))
    b.append(p("Một vỏ được cấp áp từ khí nén hoặc có phát thải bên trong có thể xảy "
               "ra của khí hoặc hơi dễ cháy ở áp suất cao có thể, trong điều kiện sự "
               "cố, vượt quá áp suất tối đa cho phép. Điều này cũng phải được nhận "
               "diện bằng các thiết bị giám sát áp suất."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘with an possible internal release’.</b> "
                  "Bản in viết ‘an possible’ thay vì ‘a possible’; bản tiếng Anh giữ "
                  "nguyên, còn bản tiếng Việt dịch theo nghĩa dự định."))
    b.append(h4("Bẫy tia lửa", "Spark arresters"))
    b.append(p("Khi cấp áp dùng dòng chảy liên tục của khí bảo vệ, lỗ ra của vỏ vẫn "
               "mở sau thời gian xả thanh trừng và do đó vẫn mở khi các mạch bên "
               "trong được cấp điện. Có thể trong điều kiện bình thường hoặc sự cố, "
               "hồ quang hoặc tia lửa có thể phát sinh trong vỏ và sản phẩm của "
               "chúng có thể đi ra dọc ống dẫn và gây cháy. Để ngăn điều này, đôi "
               "khi người ta lắp bẫy tia lửa trong ống dẫn đầu ra. Cách xử lý thông "
               "thường cho những thứ này phụ thuộc vào khu vực lắp đặt và loại cụm "
               "lắp ráp bên trong vỏ được cấp áp. Bảng 19.3 xác định những tình "
               "huống cần lắp bẫy tia lửa."))
    b.append(table(T1.HEAD193_VI, T1.ROWS193_VI, T1.CAPTION193_VI))
    b.append(p("Cần lưu ý rằng thiết bị được xác định là phát sinh tia lửa có khả "
               "năng gây cháy hoặc hạt nóng trong hoạt động bình thường không chỉ "
               "giới hạn ở thiết bị có dạng bảo vệ ‘N’, mà còn bao gồm bất kỳ thiết "
               "bị nào khác đáp ứng yêu cầu, miễn là nó có chất lượng công nghiệp "
               "bình thường để sự cố ở mức có thể chấp nhận được, phù hợp với tiêu "
               "chí chấp nhận đối với thiết bị khác với thiết bị Loại ‘N’ trong Khu "
               "vực 2 (xem BS 5345, Part 15⁵)."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘type of protection ‘N'’ và ‘Type "
                  "'N' apparatus’.</b> Bản in viết thường chữ ‘N’ ở lần đầu và viết "
                  "hoa ở lần sau trong cùng một đoạn; bản tiếng Anh giữ nguyên sự "
                  "không thống nhất này, bản tiếng Việt chuẩn hóa theo nghĩa."))

    # ---- printed p.544: 19.4.1 and the purge-time equation.
    b.append(h3("19.4.1 Cấp áp bù rò rỉ bằng không khí",
                "19.4.1 Pressurization with leakage compensation using air"))
    b.append(p("Cấp áp bù rò rỉ bằng không khí không được phép trong bất kỳ tình "
               "huống nào mà vật liệu dễ cháy được giải phóng trong điều kiện bình "
               "thường hoặc trong điều kiện sự cố từ thiết bị được bao kín hoặc các "
               "mối nối của nó. Nó cũng không được khuyến nghị dùng trong các vỏ mà "
               "người có thể đi vào, vì khả năng tích tụ khí độc hoặc khí gây ngạt "
               "bên trong vỏ trong khi sử dụng."))
    b.append(p("Khi cấp áp bù rò rỉ bằng không khí là cách tiếp cận được chọn, người "
               "ta thường dùng khí nén từ nguồn cấp của nhà máy hoặc từ bình chứa "
               "đối với các vỏ nhỏ. Tài liệu chứng nhận/phê duyệt cho các vỏ cụ thể "
               "sẽ xác định lưu lượng không khí tối thiểu và thời gian xả thanh "
               "trừng cần thiết trước khi cấp điện, và phải tuân thủ các giá trị "
               "tối thiểu này."))
    b.append(p("Thể tích của ống dẫn đầu vào sau van giảm áp (van này sẽ cần được "
               "lắp nếu dùng khí nén) cộng với tổng thể tích của bất kỳ ống dẫn xả "
               "nào phải được tính đến trong chu trình xả thanh trừng và thời gian "
               "xả thanh trừng được kéo dài để tính đến thể tích bổ sung này. Thường "
               "thì chỉ cần bảo đảm thể tích không khí xả thanh trừng là thể tích do "
               "tài liệu chứng nhận/phê duyệt quy định cho vỏ cộng với năm lần thể "
               "tích của ống dẫn và đường ống (xem BS 5345, Part 5). Vì vậy, thời "
               "gian tối thiểu cho phép để xả thanh trừng cần là:"))
    b.append(eq("t<sub>t</sub> = t<sub>enc</sub> + t<sub>p</sub> + t<sub>d</sub><br>"
                "trong đó   t<sub>t</sub> = tổng thời gian xả thanh trừng cần thiết<br>"
                "           t<sub>enc</sub> = thời gian quy định để xả thanh trừng vỏ<br>"
                "           t<sub>p</sub> = thời gian cần để cho năm lần thể tích "
                "không khí của nó đi qua ống dẫn đầu vào ở lưu lượng xả thanh "
                "trừng tối thiểu quy định<br>"
                "           t<sub>d</sub> = thời gian cần để cho năm lần thể tích "
                "không khí của nó đi qua ống xả ở lưu lượng xả thanh trừng tối "
                "thiểu quy định"))
    b.append(p("Thường thì không cần tính đến thể tích của đường ống cấp khí khi "
               "dùng khí nén, vì thể tích này thường rất nhỏ so với thể tích của vỏ. "
               "Tiêu chí áp dụng trong trường hợp này là khi năm lần thể tích của "
               "ống dẫn đầu vào nhỏ hơn 10 phần trăm thể tích tự do của vỏ thì "
               "thường không cần cộng thêm. Ngoài ra, người ta thường không tính "
               "đến phần áp suất cao của đường ống vì áp suất cao đến mức, nếu có "
               "khí xâm nhập trong lúc ngắt áp, nó chỉ chiếm một phần nhỏ của khí "
               "trong ống khi cấp áp lại (đối với nguồn khí 10 × 10⁵ N/m², khí trong "
               "ống chỉ chiếm khoảng 10 phần trăm hỗn hợp trong đường ống áp suất "
               "cao, vì nhiều khả năng nó chỉ xâm nhập ở áp suất khí quyển)."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘10 × 10⁵ N/m²’.</b> Bản in dùng dấu "
                  "nhân × và các chỉ số trên ⁵, ²; bản tiếng Anh giữ nguyên ký hiệu "
                  "này."))
    b.append(p("Sự phát thải dễ cháy tại lối xả xả thanh trừng chỉ được tạo ra bởi "
               "vật liệu dễ cháy có thể đã xâm nhập từ khí quyển xung quanh trước khi "
               "vỏ được xả thanh trừng, và điều này chỉ tạo ra một lượng nhỏ khí "
               "quyển nổ (ví dụ, một vỏ mà"))

    return "".join(b)


def body_en():
    b = []

    # ---- printed p.538: chapter opening. The chapter h2 is owned by the shell.
    b.append(p("<b>BS 5345, Part 5 (1983)</b><br><b>BS/EN 50016 (1995)</b>"
               "<br><b>BS/EN 60079-14 (1997)</b>"))
    b.append(note("<b>Printed-source feature: chapter opening and standards block.</b> "
                  "The render shows the centred chapter number and three-line "
                  "bold-italic title, followed by three bold, centred citations in "
                  "the order BS 5345, Part 5 (1983) → BS/EN 50016 (1995) → BS/EN "
                  "60079-14 (1997); the PDF text layer loses this formatting (and "
                  "reads the title's initial ‘I’ as a lowercase ‘l’). The superscript "
                  "markers ¹–⁶ are printed reference numbers whose texts are not on "
                  "these pages; the PDF text layer flattens them into trailing "
                  "digits on designations (e.g. ‘EN 500164’, ‘Part 55’, "
                  "‘BS/EN 600796’). Mixed US/UK spellings and the inconsistent comma "
                  "in standard designations (BS 5501 Part 3 versus BS 5345, Part 5) "
                  "are retained as printed."))
    b.append(p("The technique of pressurization has been in use for almost as long "
               "as the classic flameproof enclosure technique but until the advent "
               "of European Standards it was always applied in an <i>ad hoc</i> "
               "manner, being referred to in a Code of Practice but not having "
               "detailed requirements as a formal protection concept. This is not "
               "surprising as the technique relies upon external intervention by "
               "inputting a pressurization medium (inert gas or air) into the "
               "apparatus from an external source and monitoring it with external "
               "monitors which operate external protective apparatus. Its use was, "
               "therefore, mainly for rooms and apparatus where other protection "
               "concepts were not possible. While this was a UK view it was not "
               "necessarily shared in other countries: the USA, for example, having "
               "the technique described in detail in the National Electrical Code¹. "
               "Likewise, in some other countries in Europe the technique was much "
               "more formally identified."))
    b.append(p("When discussions began in CENELEC² for the development of the EN 500 "
               "range of Standards to cover all of the recognized protection "
               "concepts, pressurization was one of the techniques in the list to "
               "be discussed. The development of North Sea oil also produced "
               "requirements for apparatus for use in hazardous areas which were "
               "effectively only solvable economically by pressurization, which "
               "added further impetus to the technique, as did the rapid expansion "
               "of complex analytical instrumentation following the exploitation of "
               "the transistor. These facts led to a recognition that pressurization "
               "was a technique which should rank with all of the other formal "
               "techniques, such as flameproof enclosure and intrinsic safety. Thus "
               "interest quickened in the production of a European Standard for the "
               "technique."))
    b.append(p("In addition, a UK entrepreneur recognized the potential of the "
               "technique and in exploiting it produced the result that much of the "
               "initial practical development and application of the technique was "
               "carried out in the UK."))

    # ---- printed p.539: 19.1, 19.2.
    b.append(h3("19.1 Standards for pressurization", "19.1 Standards for pressurization"))
    b.append(p("The first Standard was BS 5501 Part 3 (1977)³ which was the UK text "
               "of EN 50016⁴ (the first European Standard on the technique), but "
               "this only covered apparatus which neither had any flammable "
               "atmosphere deliberately introduced into it, nor any possibility of "
               "people inside it. In these circumstances pressurization was normally "
               "derived from a compressed air or compressed inert gas source as a "
               "matter of convenience, although there was no reason why, if it had "
               "it been more convenient, a fan-driven system, using a fan blowing "
               "air or gas into an enclosure via a duct, should not have been used "
               "(indeed such systems were common for rooms which were outside the "
               "scope of the Standard but were pressurized in accordance with BS "
               "5345, Part 5⁵)."))
    b.append(note("<b>Printed-source feature: ‘had it it been’.</b> The print reads "
                  "‘if it had it been more convenient’, with the word ‘it’ doubled; "
                  "the English keeps this verbatim while the Vietnamese follows the "
                  "intended meaning."))
    b.append(p("The second edition of the European Standard which appeared in the "
               "UK as BS/EN 50016 in 1996 partially corrected this in that it "
               "included apparatus with flammable material fed into the enclosure "
               "so that the technique could be used for such things as analysers. "
               "This Standard, however, still does not include enclosures into which "
               "people go, whether they have flammable materials piped into them or "
               "not."))

    b.append(h3("19.2 Certification/approval", "19.2 Certification/approval"))
    b.append(p("The current situation in respect of pressurization is therefore as "
               "follows."))
    b.append(h4("Enclosures without entry of flammables",
                "Enclosures without entry of flammables"))
    b.append(p("Apparatus enclosures of such things as switchgear, motors, display "
               "units and instruments, and larger enclosures containing several "
               "such items may be certified/approved in accordance with BS/EN "
               "50016⁴ provided entry of people is not possible. Enclosures such as "
               "control rooms, workshops or other large enclosures or buildings, "
               "where provision for human access is provided cannot be "
               "certified/approved (other than possibly as specially protected 's') "
               "as no Standard exists. It should be noted, however, that the UK "
               "National Code of Practice, BS 5345, Part 5⁵ gives guidance on the "
               "application of the technique to such places. The replacement "
               "Standard for BS 5345, Part 5 (BS/EN 60079⁶) shortly to be published, "
               "limits itself, to pressurized apparatus 'p' and thus to apparatus "
               "complying with BS/EN 50016 which does not include this type of room "
               "or enclosure."))
    b.append(note("<b>Printed-source feature: ‘limits itself, to’.</b> The print has "
                  "a stray comma after ‘itself’; the English keeps it verbatim while "
                  "the Vietnamese follows the intended meaning."))
    b.append(h4("Enclosures with entry of flammables", "Enclosures with entry of flammables"))
    b.append(p("Apparatus with flammable entry, such as chromatographs and other "
               "analysers, can be certified/approved provided there is no "
               "possibility of human entry into the apparatus or, if the apparatus "
               "is large enough for"))
    b.append(p("such entry, entry is prevented. The appropriate Standard in this "
               "case is, again, BS/EN 50016⁴. Buildings and other enclosures with "
               "flammable entry, such as analyser houses, laboratories sited in "
               "hazardous areas and similar locations where personnel need access, "
               "are not covered by any apparatus Standard and thus cannot be "
               "certified/approved, except possibly as specially protected 's'. "
               "They are, covered in BS 5345, Part 5⁵ but its proposed replacement, "
               "BS/EN 60079⁶ limits itself to pressurized apparatus 'p' and thus to "
               "apparatus complying with BS/EN 50016 which excludes this type of "
               "building."))
    b.append(note("<b>Printed-source feature: ‘They are, covered in’.</b> The print "
                  "has a stray comma after ‘are’; the English keeps it verbatim "
                  "while the Vietnamese follows the intended meaning."))

    # ---- printed p.540: 19.3.
    b.append(h3("19.3 Basic installation approach", "19.3 Basic installation approach"))
    b.append(p("All pressurized enclosures, however pressurized, need to be "
               "installed taking account of the general installation recommendations "
               "given in Chapter 18."))
    b.append(h4("Unpressurized situations", "Unpressurized situations"))
    b.append(p("In addition to the general installation requirements it should be "
               "noted that such enclosures are sometimes left unpressurized with "
               "the electrical circuits inside them de-energized. Thus the "
               "overpressure inside the enclosure when it is pressurized cannot be "
               "relied on to exclude the external environment as it will not be "
               "present at such times. The enclosure needs to have a level of "
               "security when no pressurization is present so that such things as "
               "moisture and dust are adequately excluded. Even though the internal "
               "circuits are isolated once these elements have penetrated the "
               "enclosure, they may cause problems when re-energization takes place "
               "and adversely affect safety features. This would mean, for example, "
               "that an enclosure mounted outdoors would need to be at least IP54 "
               "with no pressurization. This integrity need not extend to pressure "
               "outlets from the enclosure but they must be designed to prevent "
               "ingress of moisture and dust by configuration rather than by "
               "enclosure. Purge and pressurization inlets and outlets need also to "
               "be designed so that when there is no pressurization they do not "
               "admit an external explosive atmosphere any more readily than the "
               "remainder of the enclosure."))
    b.append(p("These necessities may involve the fitting of flaps over the outlets "
               "but it is less likely that attention is required in respect of the "
               "inlets because of their configuration (they are normally sealed and "
               "only connected to closed ducting or piping)."))
    b.append(h4("Electrical isolation", "Electrical isolation"))
    b.append(p("Automatic isolation provisions for use when pressurization fails "
               "need to isolate all electrical circuits entering the enclosure, "
               "unless those circuits are otherwise made safe for use in explosive "
               "atmospheres (e.g., by being intrinsically safe). It should be noted "
               "that circuits fed into the enclosure as intrinsically safe may not "
               "be so when the pressurized apparatus is energized, and installation "
               "must take account of this."))

    # ---- printed p.541: 19.4 and the interrupted Static pressurization sentence.
    b.append(h3("19.4 Pressurization arrangements", "19.4 Pressurization arrangements"))
    b.append(p("There are three principal methods of pressurization: static "
               "pressurization; pressurization with leakage compensation; and "
               "pressurization with continuous dilution. Tables 19.1 and 19.2 "
               "summarize the possible uses of these various pressurization media."))
    b.append(h4("Static pressurization", "Static pressurization"))
    b.append(p("Static pressurization is only usable where there is no possibility "
               "of the release of flammable material within the enclosure (i.e., "
               "where any flammable material fed into the enclosure is infallibly "
               "contained within a further enclosure within the pressurized "
               "enclosure). Static pressurization does not need"))
    b.append(note("<b>Printed-source feature: sentence interrupted by tables.</b> "
                  "In the print, the sentence ‘Static pressurization does not need "
                  "any supply of protective gas…’ is interrupted by Tables 19.1 and "
                  "19.2 on printed page 541 and resumes on printed page 542. Both "
                  "language bodies preserve that interruption."))
    b.append(table(T1.HEAD191_EN, T1.ROWS191_EN, T1.CAPTION191_EN))
    b.append(note(T1.NOTE191_EN))
    b.append(table(T1.HEAD192_EN, T1.ROWS192_EN, T1.CAPTION192_EN))
    b.append(note(T1.NOTE192_EN))
    # ---- printed p.542: resumed sentence.
    b.append(p("any supply of protective gas in the hazardous area as it is charged "
               "in a non-hazardous area and then sealed before being taken into a "
               "hazardous area. This type of apparatus is normally charged with "
               "protective gas, which must be inert gas, to a pressure such that its "
               "pressure loss in service does not create a problem. Its "
               "pressurization requirements will be specified in its "
               "certification/approval documents but are not directly relevant to "
               "its installation. Thus apparatus with static pressurization should "
               "be installed in accordance with the general installation "
               "requirements in Chapter 18, and its pressure failure sensing "
               "devices treated as described Section 19.5."))
    b.append(note("<b>Printed-source feature: ‘as described Section 19.5’.</b> The "
                  "print omits ‘in’ after ‘described’; the English keeps this "
                  "verbatim while the Vietnamese follows the intended meaning."))
    b.append(h4("Pressurization with leakage compensation",
                "Pressurization with leakage compensation"))
    b.append(p("Pressurization with leakage compensation using air is normally only "
               "possible when there is no release of flammable material within the "
               "enclosure and no normal access for personnel. This removes the "
               "necessity to have a continuous flow of protective gas through the "
               "enclosure. The reason for its prohibition in the case of the "
               "presence of personnel is the possibility of the build-up of "
               "poisonous or asphyxiant gases within the enclosure if it is not "
               "regularly swept with clean air."))
    b.append(p("Pressurization with leakage compensation using inert gas is "
               "acceptable in circumstances where the use of air is acceptable and, "
               "in addition, when there is the possibility of release of a "
               "flammable material within the enclosure as, although it may not "
               "dilute such a release, it removes the oxygen which has a similar "
               "effect. Obviously the use of inert gas where people may enter the "
               "enclosure is not acceptable."))
    b.append(h4("Pressurization with continuous dilution",
                "Pressurization with continuous dilution"))
    b.append(p("Where releases occur within the enclosure the use of pressurization "
               "with continuous dilution by air, rather than leakage compensation, "
               "is more normally used as it allows for dilution of the flammable "
               "atmosphere to below its lower explosive limit within the enclosure "
               "and thus prevents ignition or the release of an explosive "
               "atmosphere from the enclosure. It is only possible to do this, "
               "however, when the release is controlled so that dilution can be "
               "assured and where this is not so then recourse has to be made to the "
               "use of inert gas. The presence of people is acceptable when the "
               "dilution medium is air, subject to the other properties of any "
               "release being acceptable for personnel access, but in the case where "
               "inert gas is used such access is, of course, not acceptable."))
    b.append(h4("Enclosure overpressure", "Enclosure overpressure"))
    b.append(p("In all cases the minimum overpressure acceptable to ensure that no "
               "flammable materials enter from the surrounding atmosphere is "
               "50N/m² and in specific circumstances (e.g., where the enclosure is "
               "subjected to high winds with unusual regularity) the minimum "
               "required pressure may be"))
    b.append(note("<b>Printed-source feature: ‘50N/m²’.</b> The print reads "
                  "‘50N/m²’ (no space, superscript ²) on printed page 542; later in "
                  "the chapter the form ‘50 N/m²’ with a space is used. The English "
                  "keeps the first printed form."))
    # ---- printed p.543.
    b.append(p("higher to ensure security against entry of external atmosphere. In "
               "all cases protective devices need to be fitted to identify "
               "situations where the pressure falls below the specified minimum "
               "level."))
    b.append(p("An enclosure pressurized from compressed air or with an possible "
               "internal release of flammable gas or vapour at high pressure may, "
               "in fault conditions, exceed its permissible maximum pressure. This "
               "must also be identified by pressure monitoring devices."))
    b.append(note("<b>Printed-source feature: ‘with an possible internal "
                  "release’.</b> The print reads ‘an possible’ instead of ‘a "
                  "possible’; the English keeps this verbatim while the Vietnamese "
                  "follows the intended meaning."))
    b.append(h4("Spark arresters", "Spark arresters"))
    b.append(p("Where pressurization uses continuous flow of protective gas the "
               "outlet aperture of the enclosure remains open after the purging "
               "period and thus is open when the internal circuits are energized. "
               "It is possible that in normal or fault conditions arcs or sparks "
               "may be produced in the enclosure and the products of these may exit "
               "down the ducting and initiate an ignition. To prevent this spark "
               "arresters are sometimes fitted in the exit ducting. The normal "
               "approach to these depends upon the zone of installation and the "
               "type of assemblies within the pressurized enclosure. Table 19.3 "
               "defines the situations where spark arresters are necessary."))
    b.append(table(T1.HEAD193_EN, T1.ROWS193_EN, T1.CAPTION193_EN))
    b.append(p("It should be noted that apparatus defined as producing "
               "ignition-capable sparks or hot particles in normal operation is not "
               "limited to apparatus with type of protection 'N' but also includes "
               "any other apparatus which satisfies the requirement, provided it is "
               "of normal industrial quality so the faults are at an acceptably low "
               "level in common with the acceptance criteria for apparatus other "
               "than Type 'N' apparatus in Zone 2 (see BS 5345, Part 15⁵)."))
    b.append(note("<b>Printed-source feature: ‘type of protection 'N'’ and ‘Type "
                  "'N' apparatus’.</b> The print uses a lowercase ‘N’ on the first "
                  "occurrence and a capital on the second within the same paragraph; "
                  "the English preserves the inconsistency while the Vietnamese "
                  "follows the intended meaning."))

    # ---- printed p.544: 19.4.1 and the purge-time equation.
    b.append(h3("19.4.1 Pressurization with leakage compensation using air",
                "19.4.1 Pressurization with leakage compensation using air"))
    b.append(p("Pressurization with leakage compensation using air is not permitted "
               "in any situation where flammable material is released either "
               "normally or in fault conditions from the enclosed apparatus or its "
               "connections. It is also not recommended for use in enclosures where "
               "people may enter because of the possibility of a build-up of toxic "
               "or asphyxiant gas within the enclosure during service."))
    b.append(p("Where pressurization with leakage compensation using air is the "
               "chosen approach it is usual in small enclosures to utilize compressed "
               "air from a plant supply or cylinders. The certification/approval "
               "documentation for particular enclosures will identify the minimum "
               "flowrate of air and purge time necessary before energization and "
               "this must be adhered to as a minimum."))
    b.append(p("The volume of the inlet piping after the pressure reducing valve "
               "(which will need to be fitted if compressed air is used) plus the "
               "total volume of any exhaust ducting must be taken into account in "
               "the purging cycle and the purge time lengthened to allow for this "
               "extra volume. It is normally only necessary to ensure that the purge "
               "air volume is that specified by the certification/approval "
               "documents for the enclosure plus five times the volume of the "
               "ducting and piping (see BS 5345, Part 5). Thus the minimum time "
               "allowed for purging needs to be:"))
    b.append(eq("t<sub>t</sub> = t<sub>enc</sub> + t<sub>p</sub> + t<sub>d</sub><br>"
                "where   t<sub>t</sub> = total required purge time<br>"
                "        t<sub>enc</sub> = time specified for purge of the enclosure<br>"
                "        t<sub>p</sub> = time required to pass five times its volume "
                "of air through inlet piping at minimum specified purge rate<br>"
                "        t<sub>d</sub> = time required to pass five times its volume "
                "of air through exhaust ducting at minimum specified purge rate"))
    b.append(p("It is often not necessary to make any allowance for the volume of "
               "the air supply pipework when compressed air is used as this is "
               "normally very small in comparison with the volume of the enclosure. "
               "The criteria applicable in this case is that where five times the "
               "volume of the inlet piping is less than 10 per cent of the free "
               "volume of the enclosure no addition should normally be necessary. In "
               "addition, no allowance is usually made for the high pressure part of "
               "the piping as the high pressure is such that, if any gas ingressed "
               "during pressure shut-down it would only form a small part of the gas "
               "in the pipe when repressurization takes place (for a 10 × 10⁵ N/m² "
               "air supply the gas in the pipe would constitute only around 10 per "
               "cent of the mixture in the high pressure piping as it is only likely "
               "to enter at atmospheric pressure)."))
    b.append(note("<b>Printed-source feature: ‘10 × 10⁵ N/m²’.</b> The print uses "
                  "the multiplication sign × and superscript ⁵ and ²; the English "
                  "keeps the notation verbatim."))
    b.append(p("The flammable release at the purge exhaust will only be produced by "
               "the flammable material which may have entered from the surrounding "
               "atmosphere before the enclosure has been purged, and this will "
               "constitute only a small amount of explosive atmosphere (for example, "
               "an enclosure which"))

    return "".join(b)
