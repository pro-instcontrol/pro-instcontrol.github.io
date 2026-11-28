# -*- coding: utf-8 -*-
"""McMillan Ch.20, prose module B — printed pp. 574-581 (PDF 595-602).

20.4 continuation; 20.4.1 Terminal construction; 20.4.2 Assemblies of
terminals (junction and barrier boxes); opening of 20.5 Earthing and bonding.
Figures 20.3-20.10 are emitted as ids 3-10 in both language bodies.
"""
from mcmillan_common import h3, p, note, fig, ol
import mcmillanfig20 as F


def body_vi():
    b = []

    # ---- printed p.574: carried-over paragraph from 20.4 (LF 24191-24194).
    b.append(p("hư hỏng trong lắp đặt cụ thể, và nơi được coi là có lợi khi có "
               "một thiết bị cách ly cục bộ bên ngoài thiết bị hoặc hộp đầu nối "
               "của thiết bị). Trong những trường hợp này cần bảo đảm rằng hộp "
               "đầu nối đáp ứng các yêu cầu kết cấu thích hợp được áp dụng nếu "
               "nó được chứng nhận/phê duyệt, và trách nhiệm ở đây thuộc về "
               "người sử dụng."))

    # ---- 20.4.1 Terminal construction (LF 24195).
    b.append(h3("20.4.1 Kết cấu đầu nối", "20.4.1 Terminal construction"))
    b.append(note("<b>Đặc điểm của nguyên bản: tiêu đề ‘20.4.1’.</b> Lớp văn bản "
                  "OCR đọc nhầm là ‘20.4.7 Terminal construction’; bản in (trang "
                  "574) cho thấy ‘20.4.1 Terminal construction’."))
    b.append(p("Các đầu nối dùng trong những hộp như vậy cần được chế tạo sao cho "
               "khoảng hở, đường rò và khoảng cách xuyên qua vật liệu đóng gói hoặc "
               "chất cách điện rắn đáp ứng các yêu cầu của an toàn nội tại (xem "
               "Bảng 13.8, 13.9 và 13.10 trong Chương 13). Ngoài ra, để giảm thiểu "
               "khả năng tiếp đất ngoài ý muốn do các sợi dây lạc ra của dẫn dẫn "
               "đã nối chạm vào mạch khác hoặc tiếp đất, khoảng cách nhỏ nhất giữa "
               "điểm nối dây và đất, và giữa điểm nối dây với các mạch khác, cần "
               "đáp ứng các yêu cầu thể hiện trong Hình 20.3."))
    b.append(fig(3, F.fig_f2003()))

    # ---- printed p.575 (LF 24210-24240).
    b.append(p("Cần lưu ý rằng trong BS 5345, Part 4, khoảng cách từ kim loại tiếp "
               "đất là 4mm tăng lên 6mm ở điện áp mạch trên 90V đỉnh và lên tới "
               "374V đỉnh. Điều này nhằm tính đến các giá trị tối thiểu trong Bảng "
               "13.8, 13.9 và 13.10, theo đó yêu cầu khoảng hở 4 mm ở 90 V đỉnh và "
               "6 mm ở 375 V đỉnh. Không cần thiết phải có biện pháp phòng ngừa như "
               "vậy vì giá trị khoảng hở được xác định bởi các bảng khi chúng vượt "
               "quá các khoảng hở cho trong Hình 20.3, do các khoảng hở trong Hình "
               "20.3 chỉ nhằm đưa ra kích thước tối thiểu vì lý do vật lý chứ không "
               "phải lý do điện như trường hợp của các bảng."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘4mm’, ‘6mm’, ‘90V peak’ và "
                  "‘374V peak’ / ‘375V peak’.</b> Câu về BS 5345, Part 4 in các "
                  "đơn vị không có dấu cách (‘4mm rising to 6mm at circuit voltage "
                  "above 90V peak and up to 374V peak’), trong khi câu ngay sau đó "
                  "dùng ‘4 mm at 90 V peak and 6 mm at 375 V peak’. Bản in mâu "
                  "thuẫn nội bộ: 374V và 375V cùng được nêu cho một khoảng hở "
                  "6 mm."))
    b.append(p("Các đầu nối trong hộp nối cũng cần tạo được niềm tin về chất lượng "
               "của mối nối. Điều này có nghĩa là phương pháp kẹp dẫn dẫn cần bảo "
               "đảm kẹp chặt tất cả các sợi dẫn dẫn và không làm chúng hư hỏng "
               "trong quá trình đó. Mặc dù đầu nối vít thông thường sẽ đáp ứng yêu "
               "cầu này khi đầu dây được lắp một ống ép (ferrule) để ngăn áp lực "
               "trực tiếp lên dẫn dẫn (xem Hình 20.4), tác động của vít khi nó ép "
               "trực tiếp lên dẫn dẫn, nhất là dẫn dẫn bện, là không thể bảo đảm "
               "việc kẹp chặt có hiệu quả và không thể bỏ qua khả năng hư hỏng dẫn "
               "dẫn hoặc các sợi của nó. Đầu nối thông thường dùng để nối một dẫn "
               "dẫn được thể hiện trong Hình 20.5 và để nối nhiều đầu dây trong "
               "Hình 20.6."))
    b.append(p("Việc sử dụng các đầu nối có thể được tóm tắt như sau. Thứ nhất, các "
               "đầu nối mà vít ép trực tiếp lên dẫn dẫn chỉ được phép dùng cho dẫn "
               "dẫn được lắp ống ép (ferrule), cho dù là dẫn dẫn đơn hay dẫn dẫn "
               "nhiều sợi (xem Hình 20.4). Ngoài ra, nhìn chung chỉ một dẫn dẫn đã "
               "lắp ống ép như vậy được nối trong một đầu nối kiểu này."))
    b.append(p("Thứ hai, các đầu nối thuộc kiểu thể hiện trong Hình 20.5 có thể "
               "dùng cho một dẫn dẫn đơn, có hoặc không có ống ép, cho dù đó là "
               "dẫn dẫn đơn hay dẫn dẫn nhiều sợi. Chỉ một dẫn dẫn như vậy nên "
               "được nối trong đầu nối thuộc kiểu này."))
    b.append(p("Thứ ba, các đầu nối thuộc kiểu thể hiện trong Hình 20.6 được thiết "
               "kế đặc biệt để cho phép nối nhiều hơn một dẫn dẫn, cho dù đó là "
               "dẫn dẫn đơn hay dẫn dẫn nhiều sợi. Dẫn dẫn có hoặc không có ống ép "
               "có thể được nối, miễn là không vượt quá số lượng tối đa do nhà sản "
               "xuất đầu nối quy định."))
    b.append(fig(4, F.fig_f2004()))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘Two Independent crimping points’.</b> "
                  "Chữ ‘Independent’ được viết hoa giữa câu trong Chú thích của "
                  "Hình 20.4."))
    b.append(fig(5, F.fig_f2005()))
    b.append(fig(6, F.fig_f2006()))

    # ---- printed p.576 (LF 24289-24293).
    b.append(p("Mặc dù có những điều nêu trên, tốt nhất vẫn là dùng ống ép "
               "(ferrule) với dẫn dẫn nhiều sợi nếu có thể, vì điều này tạo cơ hội "
               "nhận biết việc ép tất cả các sợi trong dẫn dẫn nhiều sợi trước khi "
               "nối dây."))

    # ---- printed p.577 (LF 24296-24335).
    b.append(p("Cũng cần bảo đảm các đầu nối được chắc chắn, chống nới lỏng, đặc "
               "biệt trong trường hợp hộp nối nhiều mạch, vì dây lỏng có thể gây "
               "nối liền các mạch với nhau hoặc tiếp đất ngoài ý muốn. Hầu hết các "
               "đầu nối thông thường đều đạt được độ chắc chắn cần thiết về mặt "
               "này, nhưng thông lệ là dùng các đầu nối đáp ứng yêu cầu của an toàn "
               "tăng cường ‘e’ (xem Chương 12) để bảo đảm điều đó. Những đầu nối "
               "này thường không được chứng nhận/phê duyệt như vậy, nhưng dùng "
               "cùng dạng kết cấu và dễ mua có sẵn. Hầu hết các dòng sản phẩm này "
               "cũng có khả năng nối liền các đầu nối bằng thanh nối ngắn "
               "(shorting bars), cho phép nối nhiều hơn một dẫn dẫn tại một điểm "
               "điện duy nhất mà không cần dùng đầu nối như mô tả trong Hình 20.6."))
    b.append(h3("20.4.2 Tổ hợp các đầu nối (hộp nối và hộp rào chắn)",
                "20.4.2 Assemblies of terminals (junction and barrier boxes)"))
    b.append(p("Trong khu vực nguy hiểm, hộp đầu nối chỉ có thể chứa các mạch an "
               "toàn nội tại khi được lắp trong khu vực nguy hiểm, trừ khi cấu hình "
               "của chúng được chứng nhận/phê duyệt theo một khái niệm bảo vệ khác "
               "phù hợp với khu vực nguy hiểm nơi lắp đặt (ví dụ, vỏ chống cháy nổ "
               "‘d’ hoặc an toàn tăng cường ‘e’). Trong những trường hợp đó, không "
               "chỉ hộp phải tuân thủ khái niệm bảo vệ đang xét, mà sự tách biệt "
               "giữa dây dẫn của mạch an toàn nội tại và dây dẫn của mạch không an "
               "toàn nội tại phải tuân thủ các yêu cầu về khoảng cách tách biệt "
               "cần thiết khi chúng được lắp trong khu vực không nguy hiểm."))
    b.append(p("Khi chỉ có dẫn dẫn của mạch an toàn nội tại, vỏ bọc ngoài của dẫn "
               "dẫn thường được bỏ ngay khi cáp đi vào hộp, và các dẫn dẫn bên "
               "trong hộp sau đó thường được bó lại với nhau hoặc lắp bên trong "
               "máng dây (trunking) để giữ chắc, vì chúng sẽ không dịch chuyển "
               "nhiều ngay cả khi bị tuột ra. Hình 20.7 cho thấy một sắp xếp điển "
               "hình cho các hộp như vậy. Các màn chắn (screens) thường được dẫn "
               "xuyên qua hộp mà không được nối vào hệ thống cân bằng thế trong "
               "các hộp như vậy, hoặc bằng cách gom trên một thanh dẫn điện, hoặc "
               "bằng cách dùng các đầu nối bổ sung (mặc dù phương án sau khó khăn "
               "đối với cáp nhiều lõi chỉ có một màn chắn chung). Cần hết sức "
               "cẩn trọng khi làm điều này vì các màn chắn không được nối vào hệ "
               "thống cân bằng thế và phải có khả năng chịu được thử nghiệm 500 V "
               "rms. Vì việc thử nghiệm trong khu vực nguy hiểm thường khó khăn, "
               "cách bố trí vật lý của màn chắn là quan trọng và có thể cần phải "
               "bọc ống cách điện cho nó để ngăn các kết nối ngoài ý muốn. Nếu dự "
               "định và có thể nối vào hệ thống cân bằng thế thì tất cả các màn "
               "chắn định nối đều nên được gom trên một thanh dẫn điện, và thanh "
               "này nên được nối vào hệ thống cân bằng thế bằng một dẫn dẫn cách "
               "điện có mức cách điện chịu được thử nghiệm 500 V rms, cho điện trở "
               "kết nối không vượt quá 1Ω."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘1Ω’.</b> Lớp OCR đọc nhầm thành "
                  "‘1 G?’; bản in ghi ‘connection resistance not exceeding 1Ω’."))
    b.append(fig(7, F.fig_f2007()))
    b.append(p("Các thông số kết cấu nêu trên cũng áp dụng cho hộp nối chứa cả đầu "
               "nối an toàn nội tại và đầu nối không an toàn nội tại. Mặc dù nên "
               "tránh điều này tối đa, khi cần thiết thì cách tốt nhất là chia hộp "
               "thành hai ngăn (như thể hiện trong Hình 20.8). Vách ngăn trong "
               "trường hợp này cần giống như vách yêu cầu trong thiết bị liên quan "
               "(xem Chương 13), nghĩa là nó nên kéo dài đến cách thành vỏ 1.5mm và "
               "đủ chắc chắn. Như trước, điều này thường có nghĩa là vách kim loại "
               "có chiều dày tối thiểu 0.45mm được nối chắc chắn vào hệ thống cân "
               "bằng thế, hoặc rào chắn cách điện dày 0.9mm. Nếu vật liệu dùng dễ "
               "bị biến dạng do áp lực tay ở các chiều dày này thì nên tăng chiều "
               "dày cho đến khi bảo đảm rằng các thao tác nối dây bình thường sẽ "
               "không gây biến dạng đáng kể. Vì trong tình huống này có các mạch "
               "không an toàn nội tại, điều quan trọng là không được gộp kết nối "
               "vào hệ thống cân bằng thế (liên kết) với kết nối cho màn chắn của "
               "cáp an toàn nội tại (xem Mục 20.5 của chương này)."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘1.5mm’, ‘0.45mm’, ‘0.9mm’.</b> "
                  "Các kích thước này được in không có dấu cách (trang 578), khác "
                  "với ‘500 V rms’ có dấu cách ở trang 577."))
    b.append(fig(8, F.fig_f2008()))

    # ---- printed p.579 (LF 24406-24419).
    b.append(p("Nếu không có các vách ngăn như vậy thì cấu hình nên như thể hiện "
               "trong Hình 20.9. Các điểm nối đầu dây của dẫn dẫn và màn chắn của "
               "các mạch an toàn nội tại và không an toàn nội tại được tách biệt "
               "bằng một khoảng hở ít nhất 50 mm đo xuyên qua không khí giữa "
               "chúng, đi vòng quanh các vách ngăn cứng bằng vật liệu cách điện "
               "hoặc kim loại hiện có. Trong trường hợp này, nên ưu tiên vách cách "
               "điện hơn vách kim loại, trừ khi vách kim loại được nối chắc chắn "
               "vào hệ thống cân bằng thế."))
    b.append(p("Như đã nêu trước đó, bó cáp hoặc máng dây (trunking) cho dẫn dẫn và "
               "màn chắn của mạch an toàn nội tại luôn cần thiết để ngăn chuyển "
               "động quá mức, nhưng trong trường hợp không có vách ngăn thì bó hoặc "
               "máng như vậy cũng cần thiết cho dẫn dẫn và màn chắn của mạch không "
               "an toàn nội tại để ngăn chuyển động làm giảm khoảng cách tách "
               "biệt so với các phần tương ứng an toàn nội tại."))
    b.append(p("Một ứng dụng đặc biệt của hộp nối hỗn hợp là dùng nó để lắp các "
               "thiết bị rào chắn (barrier devices), nhờ đó nó trở thành giao diện "
               "an toàn nội tại của nhiều hệ thống an toàn nội tại. Điều này được "
               "thể hiện trong Hình 20.10."))
    b.append(fig(9, F.fig_f2009()))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘50 mm minimum’.</b> Nhãn kích "
                  "thước trên Hình 20.9 bị OCR đọc nhầm thành ‘Terminal r5°'mmj "
                  "minimum’; bản in cho thấy ‘50 mm minimum’ tại mũi tên phía "
                  "trên cùng."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘collection box’ trong Hình 20.9, "
                  "Chú thích (3).</b> Chú thích in ‘intrinsically safe circuit "
                  "screen collection box’, trong khi nhãn trên hình vẽ là "
                  "‘Intrinsically safe circuit screen collection bar (insulated "
                  "from enclosure) (Note 3)’. Chú thích (3) của Hình 20.10 dùng "
                  "đúng ‘collection bar’."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘restraining harness or trunk’.</b> "
                  "Chú thích (5) của Hình 20.9 dùng số ít ‘trunk’, trong khi nhãn "
                  "trên hình vẽ dùng ‘harness’."))

    # ---- printed p.580 (LF 24441-24453).
    b.append(p("Hộp đầu nối và hộp rào chắn dùng cho mục đích chung phải đạt IP54, "
               "đặc biệt nếu dùng ngoài trời, và phải chắc chắn để chịu được việc "
               "xử lý thô ráp. Dĩ nhiên, điều này không cần thiết khi các đầu nối "
               "hoặc rào chắn được lắp bên trong phòng điều khiển hoặc nơi tương "
               "tự, và ở đây thậm chí không nhất thiết phải có hộp nếu vị trí được "
               "bảo vệ khỏi môi trường và nhiễu bởi cấu trúc của tòa nhà. Tuy "
               "nhiên, nên dùng hộp đầu nối hoặc hộp rào chắn trong mọi trường hợp "
               "trừ những trường hợp đặc biệt nhất, vì nếu không thì mức độ kiểm "
               "soát nhân sự cần thiết để tránh nguy hiểm sẽ rất cao và khó có thể "
               "duy trì trong thời gian dài."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘IP54’.</b> Bản in (trang 580) ghi "
                  "‘Terminal and barrier boxes for general use should be IP54, "
                  "particularly if used outside’."))
    b.append(p("Ít phổ biến hơn một chút, nhưng đôi khi cần thiết, là tạo một hộp "
               "nối mà hệ thống an toàn nội tại ở dạng tổ hợp, trong đó giới hạn "
               "điện áp nằm ở một thiết bị còn các mạch giới hạn dòng nằm ở thiết "
               "bị khác, như trường hợp của một số hệ thống báo động và phát thanh "
               "công cộng (public address). Điều này liên quan đến ba loại dây dẫn "
               "trong hộp như sau:"))
    b.append(fig(10, F.fig_f2010()))
    b.append(note("<b>Đặc điểm của nguyên bản: danh sách ba loại dây dẫn.</b> Sau "
                  "dấu hai chấm, bản in liệt kê: (1) dây dẫn mạch không an toàn nội "
                  "tại; (2) dây dẫn mà điện áp được kiểm soát đủ để đáp ứng yêu cầu "
                  "an toàn nội tại nhưng không có giới hạn dòng, do đó không phải "
                  "là dây dẫn mạch an toàn nội tại; (3) dây dẫn mạch an toàn nội tại."))
    b.append(ol([
        "dây dẫn mạch không an toàn nội tại;",
        "dây dẫn mà điện áp được kiểm soát đủ để đáp ứng yêu cầu của an toàn nội "
        "tại nhưng không có giới hạn dòng, do đó không phải là dây dẫn mạch an "
        "toàn nội tại;",
        "dây dẫn mạch an toàn nội tại.",
    ]))
    b.append(p("Khi cả ba loại dây dẫn cùng hiện diện, chúng cần được giữ tách "
               "biệt, và dây dẫn có điện áp được kiểm soát phải được tách khỏi dây "
               "dẫn mạch an toàn nội tại như thể nó là dây dẫn mạch không an toàn "
               "nội tại và, thêm vào đó, nó phải được tách khỏi dây dẫn mạch không "
               "an toàn nội tại như thể nó là dây dẫn mạch an toàn nội tại."))

    # ---- 20.5 heading and opening (LF 24503-24506; sentence continues p.582).
    b.append(h3("20.5 Nối đất và liên kết (kết nối với hệ thống cân bằng thế)",
                "20.5 Earthing and bonding (connection to the potential equalization system)"))
    b.append(p("Mọi vỏ kim loại của các thiết bị trong hệ thống an toàn nội tại "
               "nên được nối vào kết cấu thép tại chỗ và vào hệ thống cân bằng thế"))
    return "".join(b)


def body_en():
    b = []

    # ---- printed p.574: carried-over paragraph from 20.4 (LF 24191-24194).
    b.append(p("damage in the particular installation, and where it is considered "
               "as advantageous to have a local isolation facility outside the "
               "apparatus or its terminal box). In these cases it is necessary to "
               "ensure that the terminal box satisfies those construction "
               "requirements appropriate which would be applied if it were "
               "certified/approved and the duty here falls upon the user."))

    # ---- 20.4.1 Terminal construction (LF 24195).
    b.append(h3("20.4.1 Terminal construction", "20.4.1 Terminal construction"))
    b.append(note("<b>Printed-source feature: the ‘20.4.1’ heading.</b> The OCR "
                  "layer reads ‘20.4.7 Terminal construction’; the render on "
                  "printed p. 574 shows ‘20.4.1 Terminal construction’."))
    b.append(p("The terminals used in such boxes need to be constructed so that the "
               "clearance, creepage and distance through encapsulant or solid "
               "insulation satisfy the requirements for intrinsic safety (see "
               "Tables 13.8, 13.9 and 13.10 in Chapter 13). In addition, to "
               "minimize the possibility of inadvertent earths due to stray "
               "strands of terminated conductors touching other circuits or "
               "earth, the minimum distances between the point of termination and "
               "earth, and between the point of termination and other circuits "
               "need to satisfy the requirements shown in Fig. 20.3."))
    b.append(fig(3, F.fig_f2003()))

    # ---- printed p.575 (LF 24210-24240).
    b.append(p("It should be noted that in BS 5345, Part 4 the separation from "
               "earthed metal was 4mm rising to 6mm at circuit voltage above 90V "
               "peak and up to 374V peak. This was to take account of the minimum "
               "figures in Tables 13.8, 13.9 and 13.10 which require clearances of "
               "4 mm at 90 V peak and 6 mm at 375 V peak. Such a precaution is not "
               "necessary as the clearance figure is determined by the tables "
               "where they exceed the clearances given in Fig. 20.3, as the Fig. "
               "20.3 clearances are only to give minimum dimensions for physical "
               "reasons rather than electrical ones as is the case with the "
               "tables."))
    b.append(note("<b>Printed-source feature: ‘4mm’, ‘6mm’, ‘90V peak’ and "
                  "‘374V peak’ / ‘375V peak’.</b> The BS 5345, Part 4 sentence "
                  "prints its units without spaces (‘4mm rising to 6mm at circuit "
                  "voltage above 90V peak and up to 374V peak’), whereas the next "
                  "sentence uses ‘4 mm at 90 V peak and 6 mm at 375 V peak’. The "
                  "print is internally inconsistent: 374V and 375V are both given "
                  "for the same 6 mm clearance."))
    b.append(p("Terminals in junction boxes also need to give confidence in the "
               "quality of connection. This means that the method of clamping the "
               "conductors needs to ensure adequate clamping of all conductor "
               "strands and of not damaging them in doing so. While a normal screw "
               "terminal will satisfy this requirement where the conductor ends "
               "are fitted with a crimped ferrule to prevent direct pressure on "
               "the conductor (see Fig. 20.4), the action of the screw when it "
               "directly impinges on a conductor, particularly a stranded "
               "conductor, is such that effective clamping cannot be guaranteed "
               "and possible damage to the conductor or its strands cannot be "
               "ignored. The normal terminal used for a single conductor is shown "
               "in Fig. 20.5 and for multiple termination in Fig. 20.6."))
    b.append(p("The use of terminals can be summed up as follows. First, terminals "
               "where the screw impinges directly on the conductor are only "
               "permissible for conductors fitted with a ferrule, whether they "
               "are single conductors or multistranded conductors (see Fig. "
               "20.4). In addition, only one such ferruled conductor may normally "
               "be terminated in such a terminal."))
    b.append(p("Second, terminals of the type shown in Fig. 20.5 may be used for a "
               "single conductor with or without ferrule, whether it is a single "
               "conductor or a multi-strand conductor. Only one such conductor "
               "should be terminated in a terminal of this type."))
    b.append(p("Third, terminals of the type shown in Fig. 20.6 are specifically "
               "designed to allow termination of more than one conductor, whether "
               "it is a single conductor or multi-strand conductor. Conductors "
               "with or without ferrule may be terminated provided the maximum "
               "number specified by the terminal manufacturer is not exceeded."))
    b.append(fig(4, F.fig_f2004()))
    b.append(note("<b>Printed-source feature: ‘Two Independent crimping points’.</b> "
                  "The word ‘Independent’ is capitalized mid-sentence in the Note "
                  "to the caption of Fig. 20.4."))
    b.append(fig(5, F.fig_f2005()))
    b.append(fig(6, F.fig_f2006()))

    # ---- printed p.576 (LF 24289-24293).
    b.append(p("Notwithstanding the above it is always best to use a ferrule with "
               "multi-stranded conductors if possible as it gives the opportunity "
               "to identify the crimping of all strands in the multi-stranded "
               "conductor before termination takes place."))

    # ---- printed p.577 (LF 24296-24335).
    b.append(p("It is also necessary to ensure that terminals are secure against "
               "loosening, particularly in the case of multi-circuit junction "
               "boxes as loose wires could cause interconnection between circuits "
               "or inadvertent earths. Most normal terminals achieve the necessary "
               "integrity in this regard but the practice is to use terminals "
               "which satisfy the requirements of increased safety ‘e’ (see "
               "Chapter 12) to ensure this. These terminals are not normally "
               "certified/approved as such, but use the same forms of construction "
               "and are readily available. Most ranges of these also have the "
               "possibility of interconnection of terminals by shorting bars which "
               "allow termination of more than one conductor at a single "
               "electrical point without the necessity of using terminals as "
               "described in Fig. 20.6."))
    b.append(h3("20.4.2 Assemblies of terminals (junction and barrier boxes)",
                "20.4.2 Assemblies of terminals (junction and barrier boxes)"))
    b.append(p("In the hazardous area terminal boxes can only contain intrinsically "
               "safe circuits when mounted in a hazardous area unless their "
               "configuration is certified/approved to another protection concept "
               "suitable for the hazardous area of installation (e.g., flameproof "
               "enclosure ‘d’ or increased safety ‘e’). In such cases not only must "
               "the box comply with the protection concept in question, but the "
               "segregation of intrinsically safe circuit wiring and "
               "non-intrinsically safe circuit wiring must comply with the "
               "separation requirements which are necessary when they are mounted "
               "in a non-hazardous area."))
    b.append(p("Where only intrinsically safe circuit conductors are present the "
               "outer sheath of the conductor is usually removed as soon as the "
               "cable enters the box, and conductors inside the box are then "
               "usually loomed together or fitted inside trunking to give security "
               "as they will not move much even if they become disconnected. "
               "Figure 20.7 shows a typical arrangement for such boxes. The screens "
               "are usually led through the box without being connected to the "
               "potential equalization system in such boxes, either by being "
               "gathered on a conducting bar or by use of additional terminals "
               "(although this latter is difficult where multicore cables with an "
               "overall screen only are concerned). It is necessary to exercise "
               "extreme care when this is done as the screens are not connected to "
               "the potential equalization system and should be capable of "
               "withstanding a 500 V rms test. As testing in hazardous areas is "
               "often difficult, the physical arrangements for the screen are "
               "important and may require its sleeving to prevent inadvertent "
               "connections. If a connection to the potential equalization system "
               "is intended and possible then all of the screens intended to be "
               "connected should be gathered on a conducting bar, and the bar "
               "should be connected to the potential equalization system with an "
               "insulated conductor which has a level of insulation capable of "
               "withstanding a 500 V rms test which gives a connection resistance "
               "not exceeding 1Ω."))
    b.append(note("<b>Printed-source feature: ‘1Ω’.</b> The OCR layer garbles this "
                  "as ‘1 G?’; the print reads ‘connection resistance not exceeding "
                  "1Ω’."))
    b.append(fig(7, F.fig_f2007()))
    b.append(p("The above constructional specifications also apply to junction "
               "boxes which contain both intrinsically safe and non-intrinsically "
               "safe terminations. While this should be avoided as far as possible "
               "where it becomes necessary the best way is to divide the box into "
               "two compartments (as shown in Fig. 20.8). The partition in this "
               "case needs to be the same as would be required in associated "
               "apparatus (see Chapter 13) in that it should extend to within "
               "1.5mm of the enclosure walls and is sufficiently robust. As before, "
               "this normally means a metal partition of at least 0.45mm minimum "
               "thickness firmly connected to the potential equalization system or "
               "an insulated barrier 0.9mm thick. If the material used can be "
               "easily distorted by manual pressure at these thicknesses they "
               "should be increased until it gives confidence that normal "
               "termination activities will not cause significant distortion. As "
               "there are non-intrinsically safe circuits in this situation it is "
               "important that the connection to the potential equalization "
               "(bonding) system is not combined with that for the screen of "
               "intrinsically safe cables (see Section 20.5 of this chapter)."))
    b.append(note("<b>Printed-source feature: ‘1.5mm’, ‘0.45mm’, ‘0.9mm’.</b> These "
                  "dimensions are printed without spaces (printed p. 578), unlike "
                  "the spaced ‘500 V rms’ on printed p. 577."))
    b.append(fig(8, F.fig_f2008()))

    # ---- printed p.579 (LF 24406-24419).
    b.append(p("If such partitions are not present the configuration should be as "
               "shown in Fig. 20.9. The termination points of the conductors and "
               "screens of the intrinsically safe and non-intrinsically safe "
               "circuits are separated by a clearance of at least 50 mm measured "
               "through air between them around any rigid insulating or metal "
               "partitions present. In this case, insulating rather than metal "
               "partitions are to be preferred unless the metal partition is "
               "firmly connected to the potential equalization system."))
    b.append(p("As previously stated, cable harness or trunking for the "
               "intrinsically safe circuit conductors and screens is always "
               "necessary to prevent excessive movement, but in the case where "
               "there is no partition such harness or trunking becomes necessary "
               "for the non-intrinsically safe circuit conductors and screens to "
               "prevent movement lessening separation from intrinsically safe "
               "counterparts."))
    b.append(p("A particular application of the mixed junction box is the one where "
               "it is used for the fitting of barrier devices and thus becomes the "
               "intrinsically safe interface of several intrinsically safe "
               "systems. This is shown in Fig. 20.10."))
    b.append(fig(9, F.fig_f2009()))
    b.append(note("<b>Printed-source feature: ‘50 mm minimum’.</b> The dimension "
                  "label on Fig. 20.9 is garbled by OCR as ‘Terminal r5°'mmj "
                  "minimum’; the render shows ‘50 mm minimum’ on the top arrow."))
    b.append(note("<b>Printed-source feature: ‘collection box’ in Fig. 20.9, "
                  "Note (3).</b> The caption prints ‘intrinsically safe circuit "
                  "screen collection box’, whereas the artwork label reads "
                  "‘Intrinsically safe circuit screen collection bar (insulated "
                  "from enclosure) (Note 3)’. Note (3) of Fig. 20.10 correctly "
                  "says ‘collection bar’."))
    b.append(note("<b>Printed-source feature: ‘restraining harness or trunk’.</b> "
                  "Note (5) of Fig. 20.9 uses the singular ‘trunk’, while the "
                  "artwork label uses ‘harness’."))

    # ---- printed p.580 (LF 24441-24453).
    b.append(p("Terminal and barrier boxes for general use should be IP54, "
               "particularly if used outside, and should be robust to allow for "
               "rough handling. This is, of course, not necessary when the "
               "terminals or barriers are mounted within a control room or "
               "similar, and even a box is not strictly necessary here if the "
               "location is protected from the environment and interference by "
               "the configuration of the building. It is recommended, however, "
               "that a terminal or barrier box should be used in all but the most "
               "exceptional of circumstances as otherwise the degree of personnel "
               "control necessary to avoid danger will be very high and is "
               "unlikely to be maintained over a long period."))
    b.append(note("<b>Printed-source feature: ‘IP54’.</b> The print (printed p. "
                  "580) reads ‘Terminal and barrier boxes for general use should "
                  "be IP54, particularly if used outside’."))
    b.append(p("It is slightly less usual, but sometimes necessary, to create a "
               "junction box where the intrinsically safe system is composite "
               "whereby the voltage limitation is in one item of apparatus and the "
               "current limiting circuits in another, which is the case with some "
               "alarm and public address systems. This involves three types of "
               "wiring in the box as follows:"))
    b.append(fig(10, F.fig_f2010()))
    b.append(note("<b>Printed-source feature: the three-type wiring list.</b> After "
                  "the colon the print enumerates: (1) non-intrinsically safe "
                  "circuit wiring; (2) wiring where the voltage is sufficiently "
                  "controlled to satisfy the requirements of intrinsic safety but "
                  "there is no current limiting and so this is not intrinsically "
                  "safe circuit wiring; (3) intrinsically safe circuit wiring."))
    b.append(ol([
        "non-intrinsically safe circuit wiring;",
        "wiring where the voltage is sufficiently controlled to satisfy the "
        "requirements of intrinsic safety but there is no current limiting and so "
        "this is not intrinsically safe circuit wiring;",
        "intrinsically safe circuit wiring.",
    ]))
    b.append(p("Where all three types of wiring occur they need to be kept apart "
               "and the voltage controlled wiring must be separated from the "
               "intrinsically safe circuit wiring as though it were "
               "non-intrinsically safe circuit wiring and, in addition, it must be "
               "separated from the non-intrinsically safe circuit wiring as though "
               "it were intrinsically safe circuit wiring."))

    # ---- 20.5 heading and opening (LF 24503-24506; sentence continues p.582).
    b.append(h3("20.5 Earthing and bonding (connection to the potential equalization system)",
                "20.5 Earthing and bonding (connection to the potential equalization system)"))
    b.append(p("Any metal enclosures of items of apparatus in an intrinsically safe "
               "system should be connected to the local steelwork and the potential "
               "equalization"))
    return "".join(b)
