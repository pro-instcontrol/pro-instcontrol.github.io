# -*- coding: utf-8 -*-
"""Bilingual study reader — McMillan, *Electrical Installations in Hazardous
Areas*, Chapter 20, printed pp. 582-589 (PDF 603-610): module C.

20.5 Earthing and bonding body continuation, 20.5.1-20.5.3 and the opening
of 20.5.4. The six figures are vector redrawings supplied by mcmillanfig20;
the source PDF is never republished.
"""
from mcmillan_common import h4, p, note, fig
import mcmillanfig20 as F


def body_vi():
    b = []

    # ---- printed p.582: continuation of 20.5 from printed p.581
    b.append(note("<b>Tiếp nối giữa các trang in 581–582.</b> Đoạn văn mở đầu "
                  "ở trang in 581 (mô-đun B) tiếp tục tại đây bằng cụm '(hệ "
                  "thống liên kết) theo cách tương tự như trên…'. Không có "
                  "câu nào bị bỏ sót."))
    b.append(p("(hệ thống liên kết) theo cách tương tự như trên, cũng như vỏ "
               "bọc của thiết bị sử dụng tất cả các khái niệm bảo vệ khác. "
               "Tương tự, lớp giáp bọc áp dụng cho cáp của các hệ thống an "
               "toàn nội tại, vỏ bọc cáp bằng kim loại và ống dẫn điện cũng "
               "phải được xử lý tương tự (xem Chương 18)."))
    b.append(p("Các kết nối giữa mạch an toàn nội tại và bất kỳ màn chắn nào "
               "dùng trên cáp cần được xử lý hoàn toàn khác đi. Vì việc phát "
               "lửa tại các đầu nối và ở những nơi khác trong hệ thống lắp "
               "đặt được cho phép trong khái niệm an toàn nội tại, trọng tâm "
               "chuyển từ sự an toàn của kết nối sang việc ngăn ngừa các kết "
               "nối nhiều lần tới hệ thống cân bằng thế, bởi vì trong các sự "
               "cố về nguồn, thế tại các phần khác nhau của hệ thống cân "
               "bằng thế có thể thay đổi so với nhau. Nếu đúng như vậy và nếu "
               "có nhiều hơn một kết nối giữa hệ thống an toàn nội tại và hệ "
               "thống cân bằng thế thì sự chênh lệch điện áp giữa hai nơi đó "
               "có thể cộng thêm vào điện áp của hệ thống an toàn nội tại, và "
               "hệ thống này có thể phát lửa gây cháy trong điều kiện vận hành "
               "bình thường hoặc trong điều kiện sự cố. Hình 20.11 cho thấy "
               "tình huống có thể xảy ra nếu một mạch an toàn nội tại, được "
               "nối tới hệ thống cân bằng thế tại nguồn của nó, được kết nối "
               "theo cách sao cho các dòng sự cố phát sinh trong các mạch "
               "điện khác gây nâng cao điểm kết nối dù chỉ một điện áp nhỏ. "
               "Điện áp đó sẽ được cộng thêm vào điện áp của mạch an toàn nội "
               "tại và nếu xảy ra sự cố tiếp địa tới hệ thống cân bằng thế ở "
               "nơi khác trong mạch mà tại đó không có sự nâng cao thì việc "
               "phát lửa có thể gây cháy. Điều này đặc biệt quan trọng tại"))
    b.append(fig(11, F.fig_f2011()))
    b.append(fig(12, F.fig_f2012()))
    b.append(note("<b>Đặc điểm của nguyên bản: khối định nghĩa ký hiệu bên "
                  "cạnh Hình 20.12.</b> Khối in ra rằng: I_p = Dòng rò và "
                  "dòng sự cố từ thiết bị lắp tại hiện trường; = I_1 + I_2 + "
                  "I_3 + I_4 + I_5 + I_6; I_g = Dòng rò và dòng sự cố ra đất "
                  "từ thiết bị lắp tại hiện trường; I_r + I_y + I_b = Dòng "
                  "nguồn cấp; I_b = Dòng tại điểm sao của máy biến áp; = 0 "
                  "(I_r + I_y + I_b + I_p + I_g = 0). Các định nghĩa này thuộc "
                  "về hình vẽ/chú giải hình, không phải phương trình trong "
                  "thân văn bản."))

    # ---- printed p.583
    b.append(p("đầu nguồn của hệ thống vì đây là nơi tất cả các dòng trở về "
               "tụ họp, kể cả các dòng sự cố, và do đó khả năng nâng cao thế "
               "lớn hơn nhiều. Hình 20.12 cho thấy cấu hình chung của dòng "
               "chảy trong hệ thống lắp đặt điện."))
    b.append(p("Do đó, các tiêu chí cơ bản cho mạch an toàn nội tại như sau."))
    b.append(p("<b>1.</b> Chúng nên được cách ly khỏi hệ thống cân bằng thế, "
               "tốt nhất là thông qua một kết nối điện trở cao (khoảng "
               "0.5–1.0 MΩ) để ngăn sự tích tụ điện tích do phát sinh tĩnh "
               "điện."))
    b.append(note("<b>Đặc điểm của nguyên bản: '0.5–1.0 MΩ'.</b> Trang in 583 "
                  "ghi kết nối điện trở cao là 'khoảng 0.5–1.0 MΩ'; lớp OCR "
                  "đã đọc nhầm ký hiệu ôm thành 'Mi2'. Giữ nguyên giá trị in."))
    b.append(p("<b>2.</b> Chúng nên được nối vào hệ thống cân bằng thế tại "
               "một nơi duy nhất và ở những nơi khác được cách điện khỏi hệ "
               "thống đó bằng lớp cách điện có khả năng chịu được phép thử "
               "cách điện 500 V rms."))
    b.append(note("<b>Đặc điểm của nguyên bản: phép thử cách điện '500 V "
                  "rms'.</b> Trang in 583 yêu cầu lớp cách điện chịu được "
                  "phép thử cách điện 500 V rms. Giữ nguyên giá trị và ký "
                  "hiệu 'rms'."))
    b.append(p("<b>3.</b> Điểm nối vào hệ thống cân bằng thế, nếu có, phải là "
               "nơi mà thế của hệ thống có khả năng nhất ở mức điện áp tương "
               "tự như phần lớn hệ thống cân bằng thế, và do đó tương tự như "
               "kết cấu kim loại liên quan và mặt đất."))

    # ---- printed p.584: 20.5.1
    b.append(h4("20.5.1 Mạch an toàn nội tại điển hình Vùng 1 và Vùng 21 với "
                "kết nối liên kết trong vùng không nguy hiểm",
                "20.5.1 Typical Zone 1 and Zone 21 intrinsically safe circuits "
                "with bonding connection in the non-hazardous area"))
    b.append(p("Loại hệ thống an toàn nội tại phổ biến nhất là loại mà trên "
               "thực tế có sự cần thiết phải có tiếp địa mạch, và do đó điển "
               "hình cho mạch được mô tả ở mục 2 trong danh sách ở trang "
               "trước. Điều này mang lại lợi thế tài chính đáng kể so với "
               "loại mạch được mô tả ở mục 1 và, nếu được lắp đặt đúng cách, "
               "phù hợp để sử dụng trong Vùng 1 và 21. (Tình huống Vùng 0 và "
               "20 sẽ được mô tả trong Mục 20.5.5 của chương này). Mạch này "
               "thường có tối đa ba hạng mục cần nối vào hệ thống cân bằng "
               "thế, tất cả đều nằm trong thiết bị liên quan. Đó thường là "
               "vỏ bọc, một màn chắn trong máy biến áp nguồn và mạch an toàn "
               "nội tại."))
    b.append(h4("Vỏ bọc", "The enclosure"))
    b.append(p("Vỏ bọc thường làm bằng kim loại và nếu vậy cần được tiếp địa "
               "để bảo đảm hoạt động của các thiết bị bảo vệ mạch trong "
               "trường hợp sự cố và để bảo đảm an toàn cho nhân viên chống "
               "lại nguy cơ điện giật. Nó thường được lắp trên một kết cấu "
               "thép mà kết cấu này cũng lắp các thiết bị điện khác, bao gồm "
               "các thứ như chiếu sáng và thiết bị điều khiển, chỉ thị và "
               "đóng cắt không an toàn nội tại, kể cả các phần không an toàn "
               "nội tại của thiết bị liên quan mà bản thân chúng có thể phát "
               "sinh dòng sự cố đáng kể. Do đó nó sẽ chịu các dòng sự cố từ "
               "tất cả thiết bị được lắp trên đó và, vì lý do này cần được "
               "nối vào hệ thống cân bằng thế (liên kết) để bảo đảm bảo vệ "
               "điện hoạt động và loại bỏ nguy cơ điện giật. Tuy nhiên, kết "
               "nối này sẽ có nhiều dòng khác nhau chảy qua do số lượng "
               "thiết bị rất nhiều tiếp xúc với nó (xem Hình 20.13)."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'It will be normally be "
                  "mounted'.</b> Trang in 584 lặp lại từ 'be' trong cụm 'It "
                  "will be normally be mounted on a steel structure'. Giữ "
                  "nguyên từ lặp theo bản in."))
    b.append(h4("Giao diện mạch an toàn nội tại",
                "The intrinsically safe circuit interface"))
    b.append(p("Đây thường là một máy biến áp (xem Hình 20.13) tạo thành "
               "giao diện, cung cấp điều khiển điện áp sơ cấp cho mạch an "
               "toàn nội tại và có khả năng được lắp một màn chắn giữa các "
               "cuộn dây cấp cho các mạch an toàn nội tại và các cuộn dây "
               "khác; màn chắn này sẽ chở dòng nếu xảy ra sự cố bên trong máy "
               "biến áp vì mục tiêu của nó là bảo đảm thiết bị bảo vệ máy "
               "biến áp hoạt động trước khi xuyên thủng màn chắn xảy ra. Lõi "
               "máy biến áp sẽ được liên kết vào hệ thống cân bằng thế chung, "
               "thường thông qua vỏ thiết bị, và nếu màn chắn được liên kết "
               "vào lõi thì kết nối của nó đã được xác định. Nếu không phải "
               "vậy thì màn chắn sẽ đáp ứng các yêu cầu cách điện cơ bản đối "
               "với thiết bị liên quan và vẫn nên được liên kết như vậy vì "
               "mục tiêu của nó là chuyển dòng sơ cấp ra khỏi mạch an toàn "
               "nội tại. Mạch an toàn nội tại sẽ được nối vào cuộn thứ cấp "
               "của máy biến áp và hầu như luôn được nối vào hệ thống cân "
               "bằng thế để ngăn"))

    # ---- printed p.585
    b.append(fig(13, F.fig_f2013()))
    b.append(p("nhiễu gây ra các vấn đề vận hành và, vì hầu hết các mạch về "
               "cơ bản là không đối xứng, để ngăn các thiết bị hạn chế dòng "
               "bị ngắn mạch bởi các sự cố tiếp địa (xem Hình 20.14). Kết "
               "nối này rất quan trọng vì nó nối trực tiếp vào chính mạch an "
               "toàn nội tại, và việc nối vào hệ thống cân bằng thế chung "
               "cùng với màn chắn máy biến áp và vỏ bọc thường không được "
               "chấp nhận do các dòng sự cố có thể chảy. Lý tưởng nhất là nối "
               "trực tiếp vào điểm sao của máy biến áp nguồn chính vì đây là "
               "điểm mà các dòng sự cố cân bằng bằng nhau và không xảy ra "
               "nâng cao điện áp. Thường không thể thực hiện được kết nối tới "
               "chính máy biến áp nhưng kinh nghiệm cho thấy thanh tiếp địa "
               "chính trong phòng đóng cắt chính là đủ và đó là nơi thường "
               "thực hiện kết nối. Đây là kết nối được dùng trong các trường "
               "hợp khác mà mạch an toàn nội tại được liên quan trực tiếp, "
               "chẳng hạn như các mạch dùng rào chắn an toàn diode zener "
               "shunt."))

    # ---- printed p.586
    b.append(fig(14, F.fig_f2014()))
    b.append(p("Tình huống mong muốn đạt được bằng cách tạo ra hai thanh tiếp "
               "địa lớn, một thanh cho các kết nối chung vào hệ thống cân "
               "bằng thế và thanh thứ hai cho tiếp địa được bảo vệ (hoặc "
               "sạch) cần thiết cho các mạch an toàn nội tại. Cần phải cách "
               "ly cẩn thận thanh sau khỏi kết cấu thép địa phương và các "
               "vật dẫn điện khác được nối vào hệ thống cân bằng thế cho đến "
               "điểm mà nó được nối có chủ đích vào hệ thống đó, để nó không "
               "bị xâm nhập bởi các dòng không mong muốn chảy trong các bộ "
               "phận dẫn điện đó. Cũng cần cung cấp một đường dẫn bảo đảm "
               "rằng tổng điện trở của kết nối từ mạch tới điểm nối chính "
               "vào hệ thống cân bằng thế (thanh tiếp địa phòng đóng cắt) "
               "nhỏ hơn 1 Ω. Để có đủ độ bền cơ học, dây dẫn dùng cho kết "
               "nối cần có tiết diện 4 mm² trở lên."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'less than 1 Ω'.</b> Trang in "
                  "586 yêu cầu tổng điện trở kết nối 'nhỏ hơn 1 Ω'; lớp OCR "
                  "đọc nhầm ôm thành 'SZ'. Giữ nguyên giá trị in."))
    b.append(note("<b>Đặc điểm của nguyên bản: '4 mm² or more'.</b> Trang in "
                  "586 ghi tiết diện dây dẫn là '4 mm² trở lên' (OCR: "
                  "'4mm2'). Giữ nguyên chỉ số trên ² và khoảng cách theo bản "
                  "in."))
    b.append(p("Tất cả các phần khác của mạch an toàn nội tại phải duy trì "
               "được cách điện khỏi hệ thống cân bằng thế, bao gồm vỏ bọc và "
               "kết cấu thép tại chỗ, trừ những tình huống có lắp tụ điện "
               "triệt nhiễu vô tuyến. Các tụ này nối trực tiếp giữa mạch và "
               "vỏ bọc và/hoặc hệ thống cân bằng thế. May mắn là chúng được "
               "dùng để triệt nhiễu tần số cao và có trở kháng đáng kể ở 50 "
               "Hz, tần số của nguồn điện lưới gây rủi ro chính. BS/EN "
               "50020³ cho phép dòng rò 5 mA chảy trong các phép thử mà tiêu "
               "chuẩn này yêu cầu đối với cách điện của mạch an toàn nội tại "
               "và điều này tương đương với các tụ RFI có tổng giá trị lên "
               "đến khoảng 40 000 μF (tức là tất cả các tụ được mắc song "
               "song). Mặc dù tụ RFI thường được lắp trong giai đoạn sản xuất "
               "nhưng dường như có rất ít ý kiến phản đối việc lắp thêm chúng "
               "sau này như 'thiết bị đơn giản' với điều kiện chúng đáp ứng "
               "yêu cầu của BS/EN 50020³ và các yêu cầu nêu trên."))
    b.append(note("<b>Đặc điểm của nguyên bản: '50 Hz'.</b> Trang in 586 nêu "
                  "tụ triệt nhiễu RFI có trở kháng đáng kể ở 50 Hz, tần số "
                  "của nguồn điện lưới gây rủi ro chính. Giữ nguyên giá trị "
                  "in."))
    b.append(note("<b>Đặc điểm của nguyên bản: '5 mA'.</b> Trang in 586 nêu "
                  "BS/EN 50020³ cho phép dòng rò 5 mA trong các phép thử cách "
                  "điện. Giữ nguyên giá trị và dấu chú thích chỉ số trên."))
    b.append(note("<b>Đặc điểm của nguyên bản: '40 000 μF'.</b> Trang in 586 "
                  "ghi tổng điện dung RFI 'lên đến khoảng 40 000 μF (tức là "
                  "tất cả các tụ mắc song song)'; lớp OCR đọc nhầm μF thành "
                  "'~LF'. Giữ nguyên giá trị và khoảng cách in."))
    b.append(p("Các hệ thống lắp đặt rào chắn là không bình thường ở chỗ "
               "chúng thường chứa một vỏ rào chắn có nhiều mạch an toàn nội "
               "tại và các mạch không an toàn nội tại"))

    # ---- printed p.587
    b.append(p("Cấu hình này được thể hiện trong Hình 20.10 và không cần "
               "giải thích thêm. Tuy nhiên, vấn đề là để thử đường dây nối "
               "cách điện nối thanh rào chắn vào hệ thống cân bằng thế chính "
               "thì phải cô lập nhiều mạch an toàn nội tại thay vì một mạch "
               "như thường lệ. Có thể khắc phục vấn đề này bằng cách dùng hai "
               "kết nối song song, mỗi kết nối đều có khả năng đáp ứng các "
               "yêu cầu của kết nối. Như vậy một trong hai có thể được ngắt "
               "để thử mà không ảnh hưởng đến hoạt động của các mạch đang "
               "xét."))
    b.append(h4("20.5.2 Mạch an toàn nội tại điển hình Vùng 1 và Vùng 21 với "
                "kết nối liên kết trong vùng nguy hiểm",
                "20.5.2 Typical Zone 1 and Zone 21 intrinsically safe circuits "
                "with bonding connection in the hazardous area"))
    b.append(p("Trong một số trường hợp cần thiết phải đặt kết nối cân bằng "
               "thế trong vùng nguy hiểm vì lý do vận hành. Một trường hợp "
               "điển hình là khi cần hàn cặp nhiệt điện vào một vật dẫn điện "
               "có nhiệt độ cần đo và loại kết nối này là cần thiết để đạt "
               "được độ chính xác yêu cầu. Cặp nhiệt điện được hàn vào đó cũng "
               "tạo ra kết nối tới hệ thống cân bằng thế thông qua chính vật "
               "đó và không được phép có kết nối nào khác ngoài một kết nối "
               "điện trở cao, ví dụ để triệt nhiễu RFI."))
    b.append(p("Cách đơn giản nhất để xử lý vấn đề này là dùng một thiết bị "
               "rào chắn cung cấp cách ly galva trong vùng không nguy hiểm "
               "nhưng cách này để lại một đoạn cáp dài cần thiết để truyền "
               "tín hiệu cặp nhiệt điện rất nhỏ. Có lẽ một cách tốt hơn để có "
               "cấu hình mạch an toàn nội tại bình thường hơn, đồng thời hợp "
               "lý hơn về vận hành, là dùng một bộ điều hòa tín hiệu tách "
               "galva đặt ngay tại cặp nhiệt điện. Điều này cho phép lắp một "
               "thiết bị rào chắn zener thông thường trong vùng không nguy "
               "hiểm làm giao diện và việc tiếp địa trở nên bình thường hơn. "
               "Ảnh hưởng của hai lựa chọn này được thể hiện trong Hình "
               "20.15."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'The effect of these two "
                  "options are shown'.</b> Trang in 587 dùng động từ số nhiều "
                  "'are' với chủ ngữ số ít 'The effect'. Giữ nguyên theo bản "
                  "in."))
    b.append(h4("20.5.3 Mạch điển hình Vùng 1 và Vùng 21 với kết nối liên kết "
                "tại nhiều hơn một điểm",
                "20.5.3 Typical Zone 1 and Zone 21 circuits with bonding "
                "connection at more than one point"))
    b.append(p("Loại mạch này đang trở nên ít cần thiết hơn khi các kỹ thuật "
               "cách ly galva ngày càng sẵn có và hiện có thể chia mạch thành "
               "hai mạch nếu cần, để các kết nối nhiều lần không còn xảy ra "
               "phổ biến. Tuy nhiên, về mặt lịch sử chúng phổ biến hơn nhiều "
               "và một số mạch như vậy đã được chứng nhận và vẫn đang được "
               "sử dụng. Điển hình cho các mạch như vậy là các đầu dò pH và "
               "đầu dò oxy hòa tan."))
    b.append(p("Cách tiếp cận trong những trường hợp này là liên kết cả hai "
               "đầu của mạch bằng một dây dẫn liên kết chắc chắn nhằm cố gắng "
               "giảm thiểu mọi chênh lệch thế giữa hệ thống cân bằng thế tại "
               "mỗi đầu của mạch nơi có các kết nối tiếp địa. Để bảo đảm thêm "
               "điều này, chiều dài của dây dẫn liên kết được yêu cầu không "
               "vượt quá 100 m, về thực tế có nghĩa là hai đầu của hệ thống "
               "không thể"))

    # ---- printed p.588
    b.append(fig(15, F.fig_f2015()))
    b.append(p("cách nhau hơn khoảng 60 m vì cáp không được lắp theo đường "
               "chim bay. Người ta không rõ chính là sự gần nhau của hai phần "
               "của hệ thống giúp đạt được an toàn nội tại hay là tác động "
               "liên kết của dây dẫn. Tuy nhiên, cách tiếp cận này dường như "
               "được chấp nhận và đã được sử dụng rộng rãi. Việc các phần tử "
               "mạch cách ly galva có sẵn rộng rãi hơn, chẳng hạn như rào "
               "chắn và bộ phát cách ly galva, hiện đã làm cho"))
    b.append(note("<b>Đặc điểm của nguyên bản: '100 m' và '60 m'.</b> Trang in "
                  "587 yêu cầu chiều dài dây dẫn liên kết 'không vượt quá "
                  "100 m'; trang in 588 tiếp nối 'cách nhau hơn khoảng 60 m "
                  "vì cáp không được lắp theo đường chim bay' (OCR: 'lOOm' và "
                  "'60m'). Giữ nguyên giá trị và khoảng cách in."))

    # ---- printed p.589
    b.append(fig(16, F.fig_f2016()))
    b.append(p("cách tiếp cận này trở nên ít cần thiết hơn và người ta "
               "khuyến nghị rằng nên dùng cách tiếp cận cách ly galva được "
               "mô tả trong Mục 20.5.2 bất cứ khi nào có sẵn."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'it is recommended, that'.</b> "
                  "Trang in 589 chèn dấu phẩy sau 'recommended' trong cụm 'it "
                  "is recommended, that the galvanic isolation approach…'. "
                  "Giữ nguyên dấu phẩy theo bản in."))
    b.append(p("Một mạch liên kết điển hình được thể hiện trong Hình 20.16. "
               "Nên tách hệ thống cân bằng thế/liên kết cho những mạch này "
               "khỏi hệ thống của các mạch kết nối đơn thông thường bằng "
               "cách dùng một thanh thu gom riêng và một kết nối tới điểm "
               "nối chính của hệ thống cân bằng thế (thanh tiếp địa phòng "
               "đóng cắt). Điều này được coi là đặc biệt quan trọng khi "
               "thiết bị điện có khả năng dòng sự cố đáng kể được lắp gần đầu "
               "vùng nguy hiểm của loại mạch này."))
    b.append(p("Không nên dùng cách tiếp cận dây dẫn liên kết cho bất kỳ mạch "
               "'ia' nào đi vào Vùng 0 hoặc 20, vì các dòng có thể chảy trong "
               "dây dẫn liên kết trong trường hợp sự cố điện tại hoặc gần "
               "đầu vùng nguy hiểm của hệ thống lắp đặt, và sự nguy hiểm của "
               "chúng đối với một vùng mà khí nổ luôn luôn hoặc thường xuyên "
               "hiện diện."))

    # ---- 20.5.4 opening
    b.append(h4("20.5.4 Liên kết và cách điện của màn chắn cho mạch an toàn "
                "nội tại",
                "20.5.4 Bonding and insulation of screens for intrinsically "
                "safe circuits"))
    b.append(p("Việc nối các màn chắn trong cáp chứa mạch an toàn nội tại đã "
               "được đề cập và các yêu cầu cơ bản như sau."))
    b.append(p("<b>1.</b> Màn chắn trên cáp chứa một mạch an toàn nội tại duy "
               "nhất hoặc màn chắn tổng của cáp nhiều lõi Loại B (xem Chương "
               "13) chứa nhiều hơn một mạch an toàn nội tại phải được nối vào "
               "hệ thống cân bằng thế tại cùng điểm với mạch hoặc các mạch, "
               "và được cách điện khỏi hệ thống cân bằng thế ở những nơi khác "
               "khi màn chắn được áp trực tiếp lên các dây dẫn mà không tính "
               "đến lớp lót cáp"))
    b.append(note("<b>Tiếp nối sang trang in 590.</b> Mục 1 bị cắt giữa câu ở "
                  "cuối trang in 589 tại cụm '…without consideration of the "
                  "cable' và tiếp tục ở trang in 590 (phạm vi của mô-đun D). "
                  "Không có mục nào trong phạm vi của mô-đun này bị bỏ sót."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'must be also be treated'.</b> "
                  "Ở phần sau của chương (trang in 591), bản in viết 'Type C "
                  "and D multicore cables must be also be treated in this "
                  "way.' Từ 'be' lặp lại là đặc điểm in ấn được giữ nguyên tại "
                  "vị trí đó."))
    return "".join(b)


def body_en():
    b = []

    # ---- printed p.582: continuation of 20.5 from printed p.581
    b.append(note("<b>Continuation across printed pp. 581–582.</b> The "
                  "paragraph opened on printed p.581 (module B) continues here "
                  "with '(bonding) system in the same way as above…'. No "
                  "sentence is lost."))
    b.append(p("(bonding) system in the same way as above, as are the "
               "enclosures of apparatus using all other protection concepts. "
               "Likewise, armouring applied to the cables of intrinsically "
               "safe systems, metal cable sheaths and conduits should be "
               "similarly treated (see Chapter 18)."))
    b.append(p("Connections between the intrinsically safe circuit and any "
               "screens used on cables need to be treated quite differently. "
               "Because sparking at terminals and elsewhere in the "
               "installation is permitted within the concept of intrinsic "
               "safety, the emphasis moves from security of connection to "
               "prevention of multiple connections to the potential "
               "equalization system as, during power faults, the potential at "
               "different parts of the potential equalization system may vary "
               "from one another. If this is the case and if there is more "
               "than one connection between the intrinsically safe system and "
               "the potential equalization system a difference in voltage "
               "between the two may add to the voltage of the intrinsically "
               "safe system which may then spark incendively in normal "
               "operation or in fault conditions. Figure 20.11 shows the "
               "situation which could occur if an intrinsically safe circuit, "
               "connected to the potential equalization at its source, is "
               "connected in such a way that fault currents occurring in "
               "other electrical circuits cause elevation of the point of "
               "connection by even a small voltage. That voltage will be "
               "added to the voltage of the intrinsically safe circuit and if "
               "a fault to the potential equalization system occurs elsewhere "
               "in the circuit where no elevation is present then sparking "
               "could be incendive. This is most important at"))
    b.append(fig(11, F.fig_f2011()))
    b.append(fig(12, F.fig_f2012()))
    b.append(note("<b>Source quirk: the symbol-definition block beside Fig. "
                  "20.12.</b> The rendered block reads: I_p = Leakage and "
                  "fault currents from field mounted equipment; = I_1 + I_2 "
                  "+ I_3 + I_4 + I_5 + I_6; I_g = Leakage and fault ground "
                  "currents from field mounted equipment; I_r + I_y + I_b = "
                  "Supply currents; I_b = Current at transformer star point; "
                  "= 0 (I_r + I_y + I_b + I_p + I_g = 0). These definitions "
                  "belong to the figure artwork/caption; they are not a body "
                  "equation."))

    # ---- printed p.583
    b.append(p("the source end of the system as this is where all return "
               "currents congregate, including fault currents, and thus "
               "elevation is much more likely. Figure 20.12 shows the general "
               "configuration of current flow in the electrical installation."))
    b.append(p("The base criteria for intrinsically safe circuits are "
               "therefore as follows."))
    b.append(p("<b>1.</b> They should preferably be isolated from the "
               "potential equalization system subject to a high resistance "
               "connection (say 0.5–1.0 MΩ) to prevent accrual of charge due "
               "to static electricity generation."))
    b.append(note("<b>Source quirk: '0.5–1.0 MΩ'.</b> Printed p.583 gives the "
                  "high-resistance connection as 'say 0.5–1.0 MΩ'; the OCR "
                  "layer misread the omega as 'Mi2'. The printed value is "
                  "retained."))
    b.append(p("<b>2.</b> They should be connected to the potential "
               "equalization system in one place only and elsewhere insulated "
               "from that system with insulation capable of withstanding a "
               "500 V rms insulation test."))
    b.append(note("<b>Source quirk: '500 V rms insulation test'.</b> Printed "
                  "p.583 requires insulation capable of withstanding a 500 V "
                  "rms insulation test. The value and the 'rms' qualifier are "
                  "retained."))
    b.append(p("<b>3.</b> The point of connection to the potential "
               "equalization system, if one exists, must be one where the "
               "potential of the system is most likely to be at a similar "
               "voltage to the generality of the potential equalization "
               "system and hence the involved structural metalwork and "
               "ground."))

    # ---- printed p.584: 20.5.1
    b.append(h4("20.5.1 Typical Zone 1 and Zone 21 intrinsically safe circuits "
                "with bonding connection in the non-hazardous area",
                "20.5.1 Typical Zone 1 and Zone 21 intrinsically safe circuits "
                "with bonding connection in the non-hazardous area"))
    b.append(p("The most general type of intrinsically safe system is one "
               "where there is, in fact, a necessity of a circuit earth, and "
               "thus typical of the circuit described in 2 in the list on the "
               "previous page. This offers considerable financial advantages "
               "over the type of circuit described in 1 and, if properly "
               "installed, is satisfactory for use in Zone 1 and 21. (The "
               "Zone 0 and 20 situation will be described in Section 20.5.5 of "
               "this chapter). This circuit will normally have up to three "
               "items requiring connection to the potential equalization "
               "system, all of them being in the associated apparatus. These "
               "are normally the enclosure, a screen in the mains transformer, "
               "and the intrinsically safe circuit."))
    b.append(h4("The enclosure", "The enclosure"))
    b.append(p("The enclosure is often of metal and if so it needs to be "
               "earthed to ensure operation of circuit protection devices in "
               "case of fault and to ensure personnel protection from electric "
               "shock. It will be normally be mounted on a steel structure "
               "which will also mount other electrical apparatus, including "
               "such things as lighting and non-intrinsically safe control, "
               "indicating and switching apparatus, including the "
               "non-intrinsically safe parts of the associated apparatus which "
               "could themselves generate considerable fault currents. Thus "
               "it will be subject to fault currents from all of the apparatus "
               "mounted on it and, because of this needs to be connected to "
               "the potential equalization (bonding) system in order to ensure "
               "that electrical protection operates and to remove the risk of "
               "electric shock. This connection will, however, have many "
               "different currents flowing in it due to the multiplicity of "
               "apparatus with which it is in contact (see Fig. 20.13)."))
    b.append(note("<b>Source quirk: 'It will be normally be mounted'.</b> "
                  "Printed p.584 repeats 'be' in 'It will be normally be "
                  "mounted on a steel structure'. The duplicated word is "
                  "retained verbatim."))
    b.append(h4("The intrinsically safe circuit interface",
                "The intrinsically safe circuit interface"))
    b.append(p("This is often a transformer (see Fig. 20.13) which forms the "
               "interface, providing the primary voltage control for the "
               "intrinsically safe circuit is likely to be fitted with a "
               "screen between the windings feeding the intrinsically safe "
               "circuits and other windings, and this will carry current if a "
               "fault occurs within the transformer as its objective is to "
               "ensure that the transformer protection operates before any "
               "breakthrough of the screen occurs. The transformer core will "
               "be bonded to the general potential equalization system, "
               "usually via the apparatus case, and if the screen is bonded to "
               "the core then its connection is already defined. If this is "
               "not the case then the screen will satisfy the basic insulation "
               "requirements for associated apparatus and it should still be "
               "so bonded as its objective is to divert primary current from "
               "the intrinsically safe circuit. The intrinsically safe circuit "
               "will be connected to the secondary of the transformer and "
               "will almost always be connected to the potential equalization "
               "system to prevent"))

    # ---- printed p.585
    b.append(fig(13, F.fig_f2013()))
    b.append(p("noise causing operational problems and, as most circuits are "
               "basically asymmetrical, to prevent current limiting devices "
               "being short circuited by earth faults (see Fig. 20.14). This "
               "connection is very important as it is to the intrinsically "
               "safe circuit itself and connection to the general potential "
               "equalization system together with the transformer screen and "
               "the enclosure is normally not acceptable due to the fault "
               "currents which could flow. The ideal is to directly connect "
               "to the main supply transformer star point as this is the point "
               "where fault currents equalize and no voltage elevation "
               "occurs. It is not usually possible to achieve connection to "
               "the transformer itself but experience has shown that the main "
               "earth bar in the principal switchroom is adequate and that is "
               "where the connection is normally made. This is the connection "
               "used in other cases where the intrinsically safe circuit is "
               "directly involved, such as circuits using shunt zener diode "
               "safety barriers."))

    # ---- printed p.586
    b.append(fig(14, F.fig_f2014()))
    b.append(p("The desired situation is achieved by producing two large "
               "earth bars, one for general connections to the potential "
               "equalization system and a second for the protected (or clean) "
               "earth required for intrinsically safe circuits. It is "
               "necessary for the latter to be carefully insulated from local "
               "steelwork and other conducting items connected to the "
               "potential equalization system up to the point where it "
               "deliberately connects to that system so that it cannot be "
               "invaded by spurious currents flowing in such conducting "
               "parts. It is also required to provide a path which will ensure "
               "that the total resistance of connection from the circuit to "
               "the main point of connection to the potential equalization "
               "system (switch room earth bar) is less than 1 Ω. In order to "
               "provide sufficient mechanical strength, the conductor used "
               "for the connection needs to be of a cross-sectional area of 4 "
               "mm² or more."))
    b.append(note("<b>Source quirk: 'less than 1 Ω'.</b> Printed p.586 "
                  "requires the total connection resistance to be 'less than "
                  "1 Ω'; the OCR layer misread the omega as 'SZ'. The printed "
                  "value is retained."))
    b.append(note("<b>Source quirk: '4 mm² or more'.</b> Printed p.586 prints "
                  "the conductor cross-sectional area as '4 mm² or more' "
                  "(OCR: '4mm2'). The superscript ² and the spacing are "
                  "retained."))
    b.append(p("All other parts of the intrinsically safe circuit must remain "
               "insulated from the potential equalization system including "
               "enclosures and local structural steelwork except for "
               "situations where radio interference suppression capacitors "
               "are fitted. These connect directly between the circuit and "
               "the enclosure and/or potential equalization system. "
               "Fortunately they are there to suppress high frequencies and "
               "have a significant impedance at 50 Hz, the frequency of the "
               "mains which provided the major risk. BS/EN 50020³ permits a "
               "leakage current of 5 mA to flow in the tests which it requires "
               "for insulation of intrinsically safe circuits and this "
               "equates to RFI capacitors of total value up to around 40 000 "
               "μF (that is all of the capacitors in parallel). While RFI "
               "capacitors are usually fitted at the manufacturing stage "
               "there appears to be little objection to fitting them later as "
               "'simple apparatus' provided they satisfy the requirements of "
               "BS/EN 50020³ and the above requirements."))
    b.append(note("<b>Source quirk: '50 Hz'.</b> Printed p.586 states that RFI "
                  "suppression capacitors have a significant impedance at 50 "
                  "Hz, the frequency of the mains which provided the major "
                  "risk. The value is retained."))
    b.append(note("<b>Source quirk: '5 mA'.</b> Printed p.586 states that "
                  "BS/EN 50020³ permits a leakage current of 5 mA in its "
                  "insulation tests. The value and the superscript footnote "
                  "marker are retained."))
    b.append(note("<b>Source quirk: '40 000 μF'.</b> Printed p.586 gives the "
                  "total RFI capacitance as 'up to around 40 000 μF (that is "
                  "all of the capacitors in parallel)'; the OCR layer misread "
                  "μF as '~LF'. The printed value and spacing are retained."))
    b.append(p("Barrier installations are unusual in that they usually "
               "contain a barrier enclosure containing several intrinsically "
               "safe circuits and non-intrinsically"))

    # ---- printed p.587
    b.append(p("safe circuits. The configuration is shown in Fig. 20.10 and "
               "needs no further explanation. The problem, however, is that "
               "to test the insulated connecting lead which connects the "
               "barrier bar to the main potential equalization system would "
               "mean isolating several intrinsically safe circuits rather "
               "than one as is usually the case. This problem can be overcome "
               "by using two parallel connections, each capable of satisfying "
               "the connection requirements. Thus one can be disconnected for "
               "testing without interfering with the operation of the "
               "circuits in question."))
    b.append(h4("20.5.2 Typical Zone 1 and Zone 21 intrinsically safe circuits "
                "with bonding connection in the hazardous area",
                "20.5.2 Typical Zone 1 and Zone 21 intrinsically safe circuits "
                "with bonding connection in the hazardous area"))
    b.append(p("In some cases it is necessary for the potential equalization "
               "connection to be in the hazardous area for operational "
               "reasons. A typical case is one where thermocouples need to be "
               "welded on to a conducting item whose temperature is to be "
               "measured and this type of connection is necessary to achieve "
               "the required accuracy. The welded-on thermocouple also "
               "provides a connection to the potential equalization system "
               "via the item in question and no other connection is permissible "
               "other than a high resistance connection for the purposes of "
               "RFI suppression for instance."))
    b.append(p("The most simple way of dealing with this problem is to "
               "utilize a barrier device which provides galvanic isolation in "
               "the non-hazardous area but this will leave a long cable run "
               "necessary to transfer the very small thermocouple signal. "
               "Possibly a better way of providing a more normal intrinsically "
               "safe circuit configuration, as well as being operationally "
               "more sensible, is to use a galvanically separating signal "
               "conditioner local to the thermocouple itself. This allows a "
               "normal zener barrier device to be installed in the "
               "non-hazardous area as the interface and earthing to appear "
               "more normal. The effect of these two options are shown in "
               "Fig. 20.15."))
    b.append(note("<b>Source quirk: 'The effect of these two options are "
                  "shown'.</b> Printed p.587 uses the plural verb 'are' with "
                  "the singular subject 'The effect'. Retained verbatim."))
    b.append(h4("20.5.3 Typical Zone 1 and Zone 21 circuits with bonding "
                "connection at more than one point",
                "20.5.3 Typical Zone 1 and Zone 21 circuits with bonding "
                "connection at more than one point"))
    b.append(p("This type of circuit is becoming less necessary as galvanic "
               "isolation techniques become more available and the circuit "
               "can now be divided into two circuits if necessary, so that "
               "multiple connections no longer occur commonly. Historically, "
               "however, they were much more common and several such circuits "
               "were certified and remain in use. Typical of such circuits "
               "are such things as pH probes and dissolved oxygen probes."))
    b.append(p("The approach in such cases is to bond both ends of the circuit "
               "with a robust bonding conductor in order to try to minimize "
               "any potential difference between the potential equalization "
               "system at each end of the circuit where the earth connections "
               "exist. To further ensure this to be the case the length of "
               "the bonding conductor was required not to exceed 100 m which "
               "effectively meant that the two ends of the system could not "
               "be"))

    # ---- printed p.588
    b.append(fig(15, F.fig_f2015()))
    b.append(p("more than around 60 m apart as cable is not routed as the crow "
               "flies. It is not clear if it is the proximity of the two parts "
               "of the system which assists in the achievement of intrinsic "
               "safety or the bonding action of the conductor. The approach "
               "did, however, appear to be acceptable and was often used. The "
               "wider availability of galvanically isolating circuit "
               "elements, such as galvanically isolating barriers and "
               "transmitters, has now made this"))
    b.append(note("<b>Source quirk: '100 m' and '60 m'.</b> Printed p.587 "
                  "requires the bonding conductor length 'not to exceed 100 "
                  "m'; printed p.588 continues 'more than around 60 m apart "
                  "as cable is not routed as the crow flies' (OCR: 'lOOm' and "
                  "'60m'). The printed spacing and values are retained."))

    # ---- printed p.589
    b.append(fig(16, F.fig_f2016()))
    b.append(p("approach less necessary and it is recommended, that the "
               "galvanic isolation approach described in Section 20.5.2 be "
               "used wherever it is available."))
    b.append(note("<b>Source quirk: 'it is recommended, that'.</b> Printed "
                  "p.589 inserts a comma after 'recommended' in 'it is "
                  "recommended, that the galvanic isolation approach…'. The "
                  "comma is retained."))
    b.append(p("A typical bonded circuit is shown in Fig. 20.16. It is wise "
               "to separate the potential equalization/bonding system for "
               "such circuits from that of normal one connection circuits by "
               "using a separate collection bar and connection to the main "
               "potential equalization system connection point (switch room "
               "earth bar). This is considered as particularly important when "
               "electrical apparatus with significant fault current capability "
               "is installed near the hazardous area end of this type of "
               "circuit."))
    b.append(p("The bonding conductor approach is not recommended for use in "
               "any 'ia' circuit which enters Zone 0 or 20 because of the "
               "possible currents which may flow in the bonding conductor "
               "during electrical faults in or near the hazardous-area end "
               "of the installation, and their danger in respect of an area "
               "where explosive atmosphere is always or regularly present."))

    # ---- 20.5.4 opening
    b.append(h4("20.5.4 Bonding and insulation of screens for intrinsically "
                "safe circuits",
                "20.5.4 Bonding and insulation of screens for intrinsically "
                "safe circuits"))
    b.append(p("The connection of the screens in cables containing "
               "intrinsically safe circuits has already been touched on and "
               "the basic requirements are as follows."))
    b.append(p("<b>1.</b> The screen on the cable containing a single "
               "intrinsically safe circuit or the overall screen on a Type B "
               "multicore cable (see Chapter 13) containing more than one "
               "intrinsically safe circuit must be connected to the potential "
               "equalization system at the same point as the circuit or "
               "circuits, and insulated from the potential equalization system "
               "elsewhere when the screen is applied directly over the "
               "conductors without consideration of the cable"))
    b.append(note("<b>Continuation on printed p.590.</b> Item 1 is cut off "
                  "mid-sentence at the end of printed p.589 with '…without "
                  "consideration of the cable' and continues on printed p.590 "
                  "(module D's span). No item within this module's span is "
                  "omitted."))
    b.append(note("<b>Source quirk: 'must be also be treated'.</b> Later in "
                  "the chapter (printed p.591) the printed text reads 'Type C "
                  "and D multicore cables must be also be treated in this "
                  "way.' The duplicated 'be' is a printed quirk retained "
                  "verbatim where it occurs."))
    return "".join(b)
