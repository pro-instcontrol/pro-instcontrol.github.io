# -*- coding: utf-8 -*-
"""McMillan Ch.20 — prose module D (printed pp. 590-597 / PDF 611-618).

Continuation of 20.5.4 screen bonding, the five unnumbered subheadings of
20.5.5 (Zone 0 / Zone 20 intrinsically safe circuits), and 20.5.6 special
circuits. Stops before the printed ``References`` heading, which belongs to
the chapter shell. Figures 20.17-20.21 are emitted in source order.
"""
from mcmillan_common import h3, h4, p, note, fig
import mcmillanfig20 as F


def body_vi():
    b = []

    # Printed p.590 (PDF 611) — continuation of item 1 of 20.5.4 (item 1
    # begins on printed p.589, in module C).
    b.append(note("<b>Tính liên tục giữa các trang in 589-590.</b> Mục 1 của "
                  "20.5.4 bắt đầu trên trang in 589 và tiếp tục ở đây bằng cụm "
                  "từ 'lớp lót (xem Phương án a của Hình 20.17)'. Không có câu "
                  "nào bị lược bỏ."))
    b.append(p("lớp lót (xem Phương án a của Hình 20.17). Điều này có nghĩa là "
               "tất cả các mạch trong cáp nhiều lõi Loại B (xem Chương 13) có "
               "cấu trúc này đều phải được nối đất tại cùng một điểm."))

    # Item 2 — printed p.590.
    b.append(p("2. Màn chắn của một cáp, kể cả màn chắn tổng thể trên cáp "
               "nhiều lõi Loại B được bọc trên lớp lót (xem Phương án b của "
               "Hình 20.17), trong đó lớp lót đáp ứng cùng các yêu cầu đã quy "
               "định cho lớp cách điện của dẫn, có thể được nối đất tại một "
               "điểm khác với các mạch bên trong, với điều kiện là cáp — dù là "
               "cáp của một mạch riêng lẻ hay cáp nhiều lõi Loại B — được lắp "
               "đặt theo cách thức cần thiết để bảo đảm an toàn chống sự nối "
               "liên kết giữa các mạch trong cáp nhiều lõi Loại B (xem Mục "
               "20.3.3)."))

    # Item 3 — printed p.590, first part; Fig. 20.17 sits between this and
    # its continuation on printed p.591.
    b.append(p("3. Trường hợp cáp nhiều lõi Loại A chứa hơn một mạch an toàn "
               "nội tại có các màn chắn đáp ứng yêu cầu của mục (2) nêu trên, "
               "có lớp cách điện được bọc trên từng màn chắn riêng lẻ và lớp "
               "cách điện đó đáp ứng các yêu cầu cách điện đã quy định cho "
               "lớp cách điện của dẫn, và việc lắp đặt cáp đáp ứng các yêu cầu "
               "lắp đặt để bảo đảm an toàn chống sự nối liên kết giữa các mạch"))

    b.append(fig(17, F.fig_f2017()))
    b.append(note("<b>Nhãn nguyên bản trong Hình 20.17.</b> Bản in ghi "
                  "'Conductor insulation capable of withstanding 500 V "
                  "insulation test (≥2 mm thick if polyethylene or PVC)'; "
                  "'Screen (≥60% coverage) (directly over core insulation or "
                  "over thin insulation tape)'; 'Bedding capable of "
                  "withstanding 500 V insulation test'; 'Screen (≥60% "
                  "coverage) over bedding'; và 'Outer sheath capable of "
                  "withstanding 500 N insulation test (thickness appropriate "
                  "to minimum industrial mechanical cable strength "
                  "requirements)'. Cụm '500 N insulation test' trên vỏ ngoài "
                  "được giữ nguyên theo bản in (nhiều khả năng là ý định ghi "
                  "500 V); các giá trị '≥2 mm' và '≥60%' cũng được giữ nguyên."))

    # Item 3 continued — printed p.591.
    b.append(p("trong cáp Loại B (xem Mục 20.3.3), thì các mạch và màn chắn "
               "bên trong cáp có thể được nối đất theo bất kỳ sự kết hợp nào "
               "như sau:"))
    b.append(p("1. Mỗi mạch nên được nối đất tại cùng điểm với màn chắn riêng "
               "của nó."))
    b.append(p("2. Các mạch trong cáp có thể đều được nối vào hệ thống đẳng "
               "thế tại cùng một điểm hoặc tại các điểm khác nhau."))
    b.append(p("3. Các màn chắn riêng lẻ có thể đều được nối vào hệ thống "
               "đẳng thế tại cùng một điểm hoặc tại các điểm khác nhau, "
               "nhưng vẫn nên được nối tại cùng các điểm với mạch riêng của "
               "chúng."))
    b.append(p("4. Trường hợp lắp thêm một màn chắn tổng thể, các màn chắn "
               "riêng lẻ và màn chắn tổng thể đều phải được nối vào hệ thống "
               "đẳng thế tại cùng một điểm, trừ khi màn chắn tổng thể được "
               "bọc trên lớp lót đáp ứng các yêu cầu cách điện đối với lớp "
               "cách điện của dẫn; khi đó chúng có thể được nối như vậy tại "
               "các điểm khác nhau và tại các điểm khác với điểm nối của "
               "màn chắn tổng thể."))

    # Bonding-conductor paragraph — printed p.591.
    b.append(p("Trong một số trường hợp, ví dụ trong một số ứng dụng tần số "
               "cao hoặc khi màn chắn có điện trở cao, có thể cần phải nối "
               "màn chắn vào hệ thống đẳng thế tại nhiều hơn một điểm. Điều "
               "này không thể thực hiện trực tiếp nhưng có thể thực hiện bằng "
               "cách tạo ra một dây dẫn liên kết riêng, mà màn chắn được nối "
               "vào dây đó tại nhiều điểm, rồi nối dây dẫn này vào hệ thống "
               "đẳng thế tại điểm mà lẽ ra màn chắn đã được nối đến. Điều này "
               "đòi hỏi dây dẫn đang nói đến phải được cách điện với tất cả "
               "các bộ phận dẫn điện cục bộ trong suốt đường đi của nó, trừ "
               "tại điểm nối duy nhất đã định. Để đạt được điều này và bảo "
               "đảm độ bền cơ học đủ, dây dẫn sử dụng nên có tiết diện ít "
               "nhất 4 mm² và lớp cách điện của nó phải đủ chịu được điện áp "
               "thử nghiệm 500 V. Hình 20.18 cho thấy cách tiếp cận cần được "
               "áp dụng trong những trường hợp như vậy."))
    b.append(note("<b>Đặc điểm nguyên bản: 4 mm² và 500 V.</b> Bản in ghi "
                  "'tiết diện ít nhất 4 mm²' và 'điện áp thử nghiệm 500 V'. "
                  "Các nhãn trong Hình 20.18 ghi 'Screen connections to 4 "
                  "mm² conductor' và '4 mm² min. insulated conductor'."))

    # 20.5.5 — printed p.591.
    b.append(h3("20.5.5 Các mạch an toàn nội tại điển hình cho Vùng 0 và "
                "Vùng 20",
                "20.5.5 Typical Zone 0 and Zone 20 intrinsically safe "
                "circuits"))
    b.append(p("Mạch Vùng 0 hoặc Vùng 20 là mạch dự định lắp đặt tại những "
               "khu vực luôn được giả định là có môi trường nổ, và cần có "
               "sự cẩn trọng bổ sung để bảo đảm các mạch được an toàn. Điều "
               "này đòi hỏi phải thực hiện các biện pháp phòng ngừa bổ sung."))
    b.append(p("Chỉ các mạch 'ia' (xem Chương 13) mới được phép đi vào Vùng 0 "
               "hoặc Vùng 20, vì các mạch 'ib' (xem Chương 13) không được coi "
               "là có mức độ an toàn đủ cao chống lại khả năng trở thành "
               "nguồn gây cháy nổ."))
    b.append(note("<b>Ký hiệu bảo vệ 'ia' và 'ib'.</b> Đây là các cấp bảo vệ "
                  "an toàn nội tại theo BS/EN 50020 và Chương 13; bản in giữ "
                  "cả hai trong dấu nháy đơn. Chỉ mạch 'ia' được phép đi vào "
                  "Vùng 0 hoặc Vùng 20; mạch 'ib' không đáp ứng mức an toàn "
                  "đó. Cả hai ký hiệu và dấu nháy được giữ nguyên."))

    # Unnumbered subheading 1 — printed p.591.
    b.append(h4("Sử dụng cáp nhiều lõi", "Use of multicore cables"))
    b.append(p("Khi các mạch 'ia' đi vào Vùng 0 hoặc Vùng 20 được cấp nguồn "
               "bằng cáp nhiều lõi, tất cả các mạch trong cáp đều phải là "
               "'ia'. Điều này là do các mạch 'ib', vì mức độ an toàn thấp "
               "hơn, phải được coi là các mạch không an toàn nội tại xét về "
               "Vùng 0 hoặc Vùng 20, và do đó sự hiện diện của chúng trong "
               "các cáp nhiều lõi như vậy là không được chấp nhận."))

    # Fig. 20.18 — printed p.592, between the two halves of the paragraph.
    b.append(fig(18, F.fig_f2018()))
    b.append(p("Tương tự, cáp nhiều lõi Loại B không được chấp nhận cho các "
               "mạch đi vào Vùng 0 hoặc Vùng 20 trừ khi sự kết hợp của các "
               "mạch trong cáp nhiều lõi vẫn an toàn nội tại ở mức 'ia' ngay "
               "cả khi bị nối liên kết với nhau. Một lần nữa, điều này là do "
               "mức độ an toàn chống sự cố thấp hơn của cáp Loại B ngay cả "
               "khi được lắp đặt đúng cách. Cáp nhiều lõi Loại C và Loại D "
               "cũng phải được xử lý theo cách này."))
    b.append(note("<b>Đặc điểm nguyên bản: 'must be also be treated'.</b> "
                  "Cụm từ này được giữ nguyên trên bản in; ý định là các cáp "
                  "nhiều lõi Loại C và Loại D 'phải được xử lý theo cách này' "
                  "(must be treated in this way)."))

    # Unnumbered subheading 2 — printed p.592.
    b.append(h4("Mạch không có cách ly galvani",
                "Circuits without galvanic isolation"))
    b.append(p("Các mạch không có cách ly galvani, dù là trong thiết bị liên "
               "quan hay trong thiết bị an toàn nội tại đặt trong mạch bên "
               "ngoài Vùng 0 hoặc Vùng 20, chỉ nên được sử dụng khi phần mạch "
               "nằm trong Vùng 0 hoặc Vùng 20 được bảo vệ đặc biệt tốt. Điển "
               "hình là trường hợp cặp nhiệt điện hoặc nhiệt kế điện trở có "
               "vỏ bọc kim loại được dẫn vào Vùng 0 hoặc Vùng 20 thông qua "
               "các đầu vào cáp kín (gland), sao cho các đầu nối của chúng nằm "
               "ở khu vực ít nguy hiểm hơn, và phần tử cặp nhiệt điện hoặc "
               "điện trở được cách điện với vỏ bọc kim loại. Hình 20.19 cho "
               "thấy các loại mạch được đề cập."))

    # Fig. 20.19 — printed p.593.
    b.append(fig(19, F.fig_f2019()))
    b.append(note("<b>Hình 20.19 — Ghi chú in nguyên văn.</b> (1) Multicore "
                  "may contain only 'ia' circuits. (2) Electrical circuit "
                  "inside sheath must be fully insulated and sheath must be "
                  "high integrity (e.g., welded metal sheath). Bản dịch: "
                  "(1) Cáp nhiều lõi chỉ được chứa các mạch 'ia'. (2) Mạch "
                  "điện bên trong vỏ bọc phải được cách điện hoàn toàn và vỏ "
                  "bọc phải có độ toàn vẹn cao (ví dụ vỏ bọc kim loại hàn)."))

    # Unnumbered subheading 3 — printed p.593.
    b.append(h4("Mạch có cách ly galvani và được cách điện hoàn toàn trong "
                "khu vực nguy hiểm",
                "Circuits with galvanic isolation which are fully insulated "
                "in the hazardous area"))
    b.append(p("Các mạch được sử dụng có thể có cách ly galvani và bất kỳ sự "
               "nối có chủ đích nào vào hệ thống đẳng thế có thể thực hiện "
               "tại điểm mà mạch đi vào Vùng 0 hoặc Vùng 20 hoặc trong khu "
               "vực không nguy hiểm. Cách tiếp cận này chỉ được chấp nhận khi "
               "thiết bị trong khu vực nguy hiểm được cách điện hoàn toàn, ví "
               "dụ như trong đầu dò mức siêu âm, v.v. Hình 20.20 cho thấy "
               "cách tiếp cận cho loại mạch này."))

    # Unnumbered subheading 4 — printed p.593.
    b.append(h4("Mạch có cách ly galvani nhưng không được cách điện hiệu quả "
                "trong khu vực nguy hiểm",
                "Circuits with galvanic isolation which are not effectively "
                "insulated in the hazardous area"))
    b.append(p("Trường hợp không thể bảo đảm lớp cách điện trong khu vực "
               "nguy hiểm, bất kỳ sự nối có chủ đích nào vào hệ thống đẳng thế "
               "phải đặt gần Vùng 0 hoặc Vùng 20. Điều này không có nghĩa là "
               "đặt bên trong chính Vùng đó, vì các mối nối như vậy sẽ khó "
               "giám sát, nhưng chúng nên được đặt tại ranh giới của Vùng. "
               "Kết cấu và sự liên kết điện bên trong Vùng 0 hoặc Vùng 20 "
               "phải đủ tốt để tạo niềm tin rằng không có khả năng xuất hiện "
               "điện áp chênh lệch bên trong đó. Ngoài ra, không được có "
               "thiết bị điện công suất lớn gần Vùng 0 hoặc Vùng 20, vì trong "
               "điều kiện sự cố thiết bị đó có thể cho dòng lớn chạy qua hệ "
               "thống đẳng thế, và các dòng này có thể dẫn đến điện thế chênh "
               "lệch trong hệ thống đẳng thế và có thể"))

    # Fig. 20.20 — printed p.594, between the two halves of the paragraph.
    b.append(fig(20, F.fig_f2020()))
    b.append(note("<b>Hình 20.20 — Ghi chú in nguyên văn.</b> (1) Multicore "
                  "may contain only 'ia' circuits. (2) The circuit and screen "
                  "may, in principle, be connected to the potential "
                  "equalization system (bonded) at either end but not both. "
                  "(3) Multicore may contain only 'ia' circuits unless "
                  "intrinsically safe apparatus with isolation maintains "
                  "intrinsic safety with 'ib' circuit faults in the cable. "
                  "(4) Connection of screen (and circuit if necessary) to "
                  "potential equalization system should be at Zone 0 or 20 "
                  "interface. Bản dịch: (1) Cáp nhiều lõi chỉ được chứa các "
                  "mạch 'ia'. (2) Về nguyên tắc, mạch và màn chắn có thể được "
                  "nối vào hệ thống đẳng thế (liên kết) ở một trong hai đầu "
                  "nhưng không được nối ở cả hai. (3) Cáp nhiều lõi chỉ được "
                  "chứa các mạch 'ia', trừ khi thiết bị an toàn nội tại có "
                  "cách ly duy trì được an toàn nội tại khi có sự cố mạch "
                  "'ib' trong cáp. (4) Việc nối màn chắn (và mạch nếu cần) "
                  "vào hệ thống đẳng thế nên thực hiện tại ranh giới Vùng 0 "
                  "hoặc Vùng 20."))
    b.append(p("dẫn đến sự xâm nhập vào mạch an toàn nội tại. Điển hình cho "
               "loại mạch này là đầu dò độ dẫn điện hoặc tế bào oxy hòa tan. "
               "Hình 20.21 cho thấy một mạch điển hình thuộc loại này."))

    # Unnumbered subheading 5 — printed p.594.
    b.append(h4("Bảo vệ chống sét cho mạch Vùng 0 hoặc Vùng 20",
                "Lightning protection for Zone 0 or Zone 20 circuits"))
    b.append(p("Nguy cơ điện thế tăng cao do tác động trực tiếp hoặc gián "
               "tiếp của sét là vấn đề đối với tất cả các mạch an toàn nội "
               "tại. Trong khi ở Vùng 1 hoặc Vùng 21 và các khu vực ít nguy "
               "hiểm hơn thì điều này chỉ có khả năng là vấn đề đối với các "
               "mạch tiếp xúc rất trực tiếp, thì đối với các mạch đi vào Vùng "
               "0 hoặc Vùng 20 nó trở thành vấn đề nghiêm trọng hơn do khả "
               "năng trùng hợp lớn hơn giữa tình huống đó với sự hiện diện "
               "của môi trường nổ. Vì lý do này, bất cứ khi nào mạch tiếp xúc "
               "đủ để tình huống đó có thể xảy ra (ngay cả khi các cáp của "
               "hệ thống an toàn nội tại chỉ được dẫn ra ngoài kết cấu của "
               "một nhà máy hoặc tòa nhà trong một đoạn ngắn và"))

    # Fig. 20.21 — printed p.595, between the two halves of the paragraph.
    b.append(fig(21, F.fig_f2021()))
    b.append(note("<b>Hình 20.21 — Ghi chú in nguyên văn.</b> (1) Apparatus "
                  "may not be effectively isolated (2) Surge diverters only "
                  "necessary where atmospheric electricity is a problem. If "
                  "fitted must be as close to Zone 0 or 20 entry as possible "
                  "(3) Connection to local steelwork also provides connection "
                  "to PE system (bonding connection) via steelwork (4) Cable "
                  "may only contain 'ia' circuits unless intrinsically safe "
                  "apparatus maintains isolation with 'ib' circuits. Bản "
                  "dịch: (1) Thiết bị có thể không được cách ly hiệu quả. "
                  "(2) Chỉ cần lắp bộ chuyển hướng quá áp khi điện khí quyển "
                  "là vấn đề; nếu lắp thì phải càng gần lối vào Vùng 0 hoặc "
                  "Vùng 20 càng tốt. (3) Việc nối vào kết cấu thép cục bộ "
                  "cũng tạo kết nối với hệ thống PE (liên kết) thông qua kết "
                  "cấu thép. (4) Cáp chỉ được chứa các mạch 'ia' trừ khi "
                  "thiết bị an toàn nội tại duy trì sự cách ly với các mạch "
                  "'ib'."))
    b.append(p("không có kết cấu dẫn điện cao hơn nào có thể hút ưu tiên bất "
               "kỳ điện khí quyển nào), thì nên lắp bộ chuyển hướng quá áp "
               "cho tất cả các dẫn của mạch không nối vào hệ thống đẳng thế, "
               "càng gần Vùng 0 hoặc Vùng 20 càng tốt nhưng nằm bên ngoài "
               "vùng đó, và liên kết với kết cấu cục bộ (xem Hình 20.21)."))

    # 20.5.6 — printed p.595.
    b.append(h3("20.5.6 Mạch đặc biệt", "20.5.6 Special circuits"))
    b.append(p("Thông thường không nên cho các mạch an toàn nội tại dùng chung "
               "một vỏ bọc với các mạch không an toàn nội tại, trừ khi vỏ bọc "
               "được chia làm hai phần một cách hiệu quả hoặc sự tách biệt "
               "giữa hai loại mạch bằng cách khác đáp ứng các yêu cầu của "
               "BS/EN 50020³. Tuy nhiên, có những tình huống trong đó không "
               "thể tách biệt và ngay cả khi sự tách biệt đúng như yêu cầu "
               "của BS/EN 50020 thì khả năng các sự cố về điện làm suy giảm "
               "an toàn nội tại của toàn bộ hệ thống vẫn quá cao không thể "
               "bỏ qua. Trường hợp điển hình trong số này là động cơ an toàn "
               "tăng cường được lắp các cảm biến nhiệt độ nhúng trong cuộn dây "
               "stator và, vì nó nằm trong khu vực nguy hiểm, các mạch nối với "
               "cảm biến nhiệt độ được yêu cầu phải là mạch an toàn nội tại."))
    b.append(note("<b>Đặc điểm nguyên bản: BS/EN 50020³.</b> Chữ số 3 sau "
                  "lần đầu tiên của 'BS/EN 50020' là chỉ số chú thích dạng mũ "
                  "trên bản in; lớp văn bản thô ghi là 'BS/EN 500203'. Các "
                  "lần xuất hiện sau đó của BS/EN 50020 không có chỉ số này."))

    # Printed p.596.
    b.append(p("Cần hai biện pháp phòng ngừa trong những trường hợp như vậy. "
               "Thứ nhất, việc lắp đặt các thiết bị cảm biến nhiệt độ trong "
               "máy phải đáp ứng các yêu cầu về kết cấu của BS/EN 50020, bao "
               "gồm các yêu cầu tách biệt đối với linh kiện, dây dẫn và đầu "
               "nối khỏi các mạch không an toàn nội tại ở điện áp nguồn tối "
               "đa của máy. (Nên dùng hộp đầu nối riêng cho máy và cho các "
               "thiết bị giám sát nhiệt độ, nhưng nếu không thể thì các đầu "
               "nối của máy phải nằm trong một phần bên trong riêng của hộp "
               "đầu nối có nắp riêng, và đường đi dây cáp vào phải được sắp "
               "xếp để giữ hai loại cáp tách biệt)."))
    b.append(p("Thứ hai, và bất chấp những điều nêu trên, các mạch an toàn nội "
               "tại dùng cho mục đích này nên được tách khỏi các mạch an toàn "
               "nội tại khác và bất kỳ sự nối cần thiết nào vào hệ thống "
               "đẳng thế (mối liên kết) phải đi thẳng đến điểm nối chính "
               "(thanh nối đất của phòng đóng cắt), điểm này phải được cách "
               "điện hoàn toàn ở những nơi khác. Điều này là vì, mặc dù các "
               "sự cố có khả năng gây cháy nổ trong máy an toàn tăng cường "
               "đủ hiếm để máy được chấp nhận dùng cho Vùng 1 hoặc Vùng 21, "
               "chúng có thể đủ nghiêm trọng để gây hư hại cho các mạch an "
               "toàn nội tại này dù các mạch đó đáp ứng BS/EN 50020."))
    b.append(p("Tình huống tương tự tồn tại đối với mạch điều khiển (pilot "
               "circuit) có nguồn gốc từ các lắp đặt trong hầm mỏ nhưng không "
               "giới hạn ở các lắp đặt đó. Đây là các mạch an toàn nội tại "
               "dùng để ngăn việc cấp điện cho các bộ cắm và ổ cắm trừ khi "
               "chúng được lắp ráp hoàn chỉnh. Cái cắm hoặc ổ cắm chứa một "
               "mạch an toàn nội tại sẽ bị ngắt nếu có nỗ lực rút phích cắm "
               "trước khi các tiếp điểm khác của cắm/ổ cắm tách ra, hoặc nếu "
               "khái niệm bảo vệ (ví dụ vỏ bọc chống cháy nổ) bị suy giảm, "
               "cho phép tự động cắt nguồn điện và ngăn ngừa các tia lửa có "
               "khả năng gây cháy nổ. Mặc dù đây là một tính năng an toàn, nó "
               "thường đặt mạch an toàn nội tại trong cùng một cáp với các "
               "mạch điện lực và ở vị trí có thể bị suy giảm."))
    b.append(p("Một lần nữa, cần một cách tiếp cận đặc biệt. Thứ nhất, cáp "
               "nên được chế tạo sao cho mạch an toàn nội tại được chứa trong "
               "một màn chắn tách nó một cách đáng tin cậy khỏi các mạch điện "
               "lực (màn chắn phải đủ bền để ngăn bị rách trong trường hợp "
               "các mạch điện lực bị sự cố chạm vào màn chắn). Các mạch điện "
               "lực cần được lắp thiết bị bảo vệ điện tác động nhanh để xử "
               "lý những sự cố như vậy."))
    b.append(p("Thứ hai, các dẫn an toàn nội tại bên trong màn chắn và các "
               "phương tiện đấu nối phải đáp ứng các yêu cầu của BS/EN 50020 "
               "đối với điện áp tối đa của các mạch điện lực."))
    b.append(p("Thứ ba, và bất chấp những điều đã nêu ở trên, các mạch an "
               "toàn nội tại phải được giữ tách biệt khỏi các mạch an toàn "
               "nội tại khác, vì, như trong trường hợp máy an toàn tăng "
               "cường, một sự cố nghiêm trọng trong cáp có thể ảnh hưởng bất "
               "lợi đến các mạch an toàn nội tại khác."))

    # STOP — the printed References heading/list belongs to the shell.
    return "".join(b)


def body_en():
    b = []

    # Printed p.590 (PDF 611) — continuation of item 1 of 20.5.4 (item 1
    # begins on printed p.589, in module C).
    b.append(note("<b>Continuity across printed pages 589-590.</b> Item 1 of "
                  "20.5.4 begins on printed p.589 and continues here with "
                  "'bedding (see Option a of Fig. 20.17)'. No sentence is "
                  "omitted."))
    b.append(p("bedding (see Option a of Fig. 20.17). This means that all "
               "circuits in Type B multicore cables (see Chapter 13) of this "
               "construction must be earthed at the same point."))

    # Item 2 — printed p.590; the comma after 'conductor' is as printed.
    b.append(p("2. The screen of a cable including an overall screen on a "
               "Type B multicore cable which is fitted over bedding (see "
               "Option b of Fig. 20.17), where the bedding satisfies the same "
               "requirements as specified for the conductor, insulation may "
               "be earthed at a point different to the contained circuits "
               "provided that the cable, be it an individual circuit cable or "
               "a Type B multicore cable, is installed in the manner required "
               "for security against interconnection of circuits in Type B "
               "multicore cables (see Section 20.3.3)."))

    # Item 3 — printed p.590, first part; Fig. 20.17 sits between this and
    # its continuation on printed p.591.
    b.append(p("3. Where a Type A multicore cable, containing more than one "
               "intrinsically safe circuit with screens satisfying the "
               "requirements of (2) above, has insulation fitted over each "
               "individual screen, which satisfies the insulation "
               "requirements specified for conductor insulation, and the "
               "cable installation satisfies the installation requirements "
               "for security against interconnection of circuits"))

    b.append(fig(17, F.fig_f2017()))
    b.append(note("<b>Printed labels in Fig. 20.17.</b> The render reads "
                  "'Conductor insulation capable of withstanding 500 V "
                  "insulation test (≥2 mm thick if polyethylene or PVC)'; "
                  "'Screen (≥60% coverage) (directly over core insulation or "
                  "over thin insulation tape)'; 'Bedding capable of "
                  "withstanding 500 V insulation test'; 'Screen (≥60% "
                  "coverage) over bedding'; and 'Outer sheath capable of "
                  "withstanding 500 N insulation test (thickness appropriate "
                  "to minimum industrial mechanical cable strength "
                  "requirements)'. The printed '500 N insulation test' on the "
                  "outer sheath is retained as printed (it would appear to be "
                  "intended as 500 V); the values '≥2 mm' and '≥60%' are also "
                  "as printed."))

    # Item 3 continued — printed p.591.
    b.append(p("in Type B cables (see Section 20.3.3), the circuits and "
               "screens within the cable may be earthed in any combination "
               "as follows:"))
    b.append(p("1. Each circuit should be earthed at the same point as its "
               "individual screen."))
    b.append(p("2. The circuits in the cable may all be connected to the "
               "potential equalization system at the same or different "
               "points."))
    b.append(p("3. The individual screens may be all connected to the "
               "potential equalization system at the same point or different "
               "points but should still be connected at the same points as "
               "their individual circuits."))
    b.append(p("4. Where an additional overall screen is fitted the "
               "individual screens and the overall screen must all be "
               "connected to the potential equalization system at the same "
               "point, unless the overall screen is fitted over bedding which "
               "satisfies the insulation requirements for conductor "
               "insulation when they may be so connected at different points "
               "and at points different from the point of connection of the "
               "overall screen."))

    # Bonding-conductor paragraph — printed p.591.
    b.append(p("In some cases, for example, in some high frequency "
               "applications or where a screen is high resistance, it may be "
               "necessary to connect the screen to the potential equalization "
               "system at more than one point. This cannot be done directly "
               "but may be done by producing a dedicated bonding conductor to "
               "which the screen is connected at several points, and then "
               "connecting that conductor to the potential equalization "
               "system at the point where the screen would otherwise have "
               "been connected. This requires that the conductor in question "
               "be insulated from all local conducting parts throughout its "
               "route, except where the single intended connection is made. "
               "To achieve this and to ensure sufficient mechanical strength "
               "the conductor used should have a cross section of at least "
               "4 mm² and its insulation must be sufficient to withstand a "
               "test voltage of 500 V. Figure 20.18 shows the approach which "
               "needs to be adopted in such cases."))
    b.append(note("<b>Source quirks: 4 mm² and 500 V.</b> The render reads "
                  "'a cross section of at least 4 mm²' and 'a test voltage of "
                  "500 V'. The labels in Fig. 20.18 read 'Screen connections "
                  "to 4 mm² conductor' and '4 mm² min. insulated conductor'."))

    # 20.5.5 — printed p.591.
    b.append(h3("20.5.5 Typical Zone 0 and Zone 20 intrinsically safe "
                "circuits",
                "20.5.5 Typical Zone 0 and Zone 20 intrinsically safe "
                "circuits"))
    b.append(p("Zone 0 or Zone 20 circuits are circuits intended for "
               "installations in areas where the explosive atmosphere is "
               "always assumed present and additional care needs to be taken "
               "to ensure that the circuits are secure. This requires that "
               "additional precautions be taken."))
    b.append(p("Only 'ia' circuits (see Chapter 13) may enter Zones 0 or 20 "
               "as 'ib' circuits (see Chapter 13) are not considered to have "
               "a high enough level of security against becoming a source of "
               "ignition."))
    b.append(note("<b>Protection symbols 'ia' and 'ib'.</b> These are the "
                  "intrinsic safety levels of protection under BS/EN 50020 "
                  "and Chapter 13; the print keeps both in single quotes. "
                  "Only an 'ia' circuit may enter Zone 0 or Zone 20; an 'ib' "
                  "circuit does not meet that level of security. Both symbols "
                  "and their quotations are retained."))

    # Unnumbered subheading 1 — printed p.591.
    b.append(h4("Use of multicore cables", "Use of multicore cables"))
    b.append(p("When 'ia' circuits entering a Zone 0 or 20 are fed in "
               "multicore cables all circuits in the cable must be 'ia'. This "
               "is because 'ib' circuits, due to their lower level of "
               "security, have to be considered as non-intrinsically safe "
               "circuits as far as Zone 0 or 20 are concerned and thus their "
               "presence in such multicore cables is not acceptable."))

    # Fig. 20.18 — printed p.592, between the two halves of the paragraph.
    b.append(fig(18, F.fig_f2018()))
    b.append(p("Likewise, Type B multicore cables are not acceptable for "
               "circuits which enter Zone 0 or 20 unless the combination of "
               "circuits in the multicore are intrinsically safe to 'ia' "
               "levels even when interconnected. Again, this is because of "
               "the lower level of security against fault of Type B cables "
               "even when properly installed. Type C and D multicore cables "
               "must be also be treated in this way."))
    b.append(note("<b>Source quirk: 'must be also be treated'.</b> This "
                  "wording is retained exactly as printed; the intended "
                  "meaning is that Type C and D multicore cables 'must be "
                  "treated in this way'."))

    # Unnumbered subheading 2 — printed p.592.
    b.append(h4("Circuits without galvanic isolation",
                "Circuits without galvanic isolation"))
    b.append(p("Circuits which do not have galvanic isolation, either in the "
               "associated apparatus or in intrinsically safe apparatus placed "
               "in the circuit outside the Zone 0 or Zone 20, should only be "
               "used where the part of the circuit in the Zone 0 or 20 is "
               "exceptionally well protected. Typically this would be where "
               "metal sheathed thermocouples or resistance thermometers are "
               "led into Zone 0 or 20 through glands so that their terminals "
               "are in a less hazardous area, and where the thermocouple or "
               "resistance element is insulated from the metal sheath. Figure "
               "20.19 shows the types of circuit referred to."))

    # Fig. 20.19 — printed p.593.
    b.append(fig(19, F.fig_f2019()))
    b.append(note("<b>Fig. 20.19 — Notes verbatim from the print.</b> "
                  "(1) Multicore may contain only 'ia' circuits. (2) Electrical "
                  "circuit inside sheath must be fully insulated and sheath "
                  "must be high integrity (e.g., welded metal sheath)."))

    # Unnumbered subheading 3 — printed p.593.
    b.append(h4("Circuits with galvanic isolation which are fully insulated "
                "in the hazardous area",
                "Circuits with galvanic isolation which are fully insulated "
                "in the hazardous area"))
    b.append(p("The circuits used may have galvanic isolation and any "
               "deliberate connection to the potential equalization system "
               "may be at the point where the circuit enters the Zone 0 or 20 "
               "or in the non-hazardous area. This type of approach is only "
               "acceptable where the apparatus in the hazardous area is fully "
               "insulated, for example, in ultrasonic level detectors, etc. "
               "Figure 20.20 shows the approach for this type of circuit."))

    # Unnumbered subheading 4 — printed p.593.
    b.append(h4("Circuits with galvanic isolation which are not effectively "
                "insulated in the hazardous area",
                "Circuits with galvanic isolation which are not effectively "
                "insulated in the hazardous area"))
    b.append(p("Where insulation in the hazardous area cannot be guaranteed, "
               "any deliberate connection to the potential equalization "
               "system must be local to the Zone 0 or Zone 20. This does not "
               "mean inside such a Zone as such connections would be hard to "
               "monitor but they should be at the Zone interface. The "
               "structure and electrical bonding inside the Zone 0 or 20 "
               "should be sufficiently good to give confidence that "
               "differential voltages are unlikely to occur within it. In "
               "addition, there should be no powerful electrical apparatus "
               "near the Zone 0 or 20 which would, in fault conditions, pass "
               "large currents through the potential equalization system as "
               "such currents could lead to differential potentials in the "
               "potential equalization system and could"))

    # Fig. 20.20 — printed p.594, between the two halves of the paragraph.
    b.append(fig(20, F.fig_f2020()))
    b.append(note("<b>Fig. 20.20 — Notes verbatim from the print.</b> "
                  "(1) Multicore may contain only 'ia' circuits. (2) The "
                  "circuit and screen may, in principle, be connected to the "
                  "potential equalization system (bonded) at either end but "
                  "not both. (3) Multicore may contain only 'ia' circuits "
                  "unless intrinsically safe apparatus with isolation "
                  "maintains intrinsic safety with 'ib' circuit faults in the "
                  "cable. (4) Connection of screen (and circuit if necessary) "
                  "to potential equalization system should be at Zone 0 or 20 "
                  "interface."))
    b.append(p("lead to invasion of the intrinsically safe circuit. Typical "
               "of this type of circuit is the conductivity probe or dissolved "
               "oxygen cell. Figure 20.21 shows a typical circuit of this "
               "type."))

    # Unnumbered subheading 5 — printed p.594.
    b.append(h4("Lightning protection for Zone 0 or Zone 20 circuits",
                "Lightning protection for Zone 0 or Zone 20 circuits"))
    b.append(p("The risk of potential elevation by the direct or indirect "
               "effects of lightning are a problem with all intrinsically safe "
               "circuits. While in Zones 1 or 21 and less hazardous areas this "
               "is only likely to be a problem in very exposed circuits, in "
               "the case of circuits entering Zone 0 or 20 it becomes a more "
               "significant problem because of the increased likelihood of "
               "coincidence of such a situation with the presence of an "
               "explosive atmosphere. For this reason, wherever the circuit "
               "is sufficiently exposed to make this situation possible (even "
               "where the cables of the intrinsically safe system are only "
               "led outside the structure of a plant or building for a short "
               "distance and"))

    # Fig. 20.21 — printed p.595, between the two halves of the paragraph.
    b.append(fig(21, F.fig_f2021()))
    b.append(note("<b>Fig. 20.21 — Notes verbatim from the print.</b> "
                  "(1) Apparatus may not be effectively isolated (2) Surge "
                  "diverters only necessary where atmospheric electricity is "
                  "a problem. If fitted must be as close to Zone 0 or 20 entry "
                  "as possible (3) Connection to local steelwork also provides "
                  "connection to PE system (bonding connection) via steelwork "
                  "(4) Cable may only contain 'ia' circuits unless "
                  "intrinsically safe apparatus maintains isolation with 'ib' "
                  "circuits."))
    b.append(p("there is no higher conducting structure which would "
               "preferentially attract any atmospheric electricity), surge "
               "diverters should be fitted to all of the conductors of the "
               "circuit not connected to the potential equalization system as "
               "close to the Zone 0 or 20 as possible, but outside it, and "
               "bonded to the local structure (see Fig. 20.21)."))

    # 20.5.6 — printed p.595.
    b.append(h3("20.5.6 Special circuits", "20.5.6 Special circuits"))
    b.append(p("It is not normally recommended that intrinsically safe "
               "circuits share an enclosure with non-intrinsically safe "
               "circuits unless the enclosure is effectively divided into "
               "two, or the separation of the two types of circuit otherwise "
               "satisfies the requirements of BS/EN 50020³. There are, however, "
               "situations where separation is not possible and even though "
               "the separation is as required by BS/EN 50020 the possibility "
               "of power faults damaging the intrinsic safety of the "
               "arrangement is too high to be ignored. Typical among these is "
               "the situation where an increased safety motor is fitted with "
               "temperature sensors embedded in its stator winding and, "
               "because it is in a hazardous area, the circuits connected to "
               "the temperature sensors are required to be intrinsically safe "
               "circuits."))
    b.append(note("<b>Source quirk: BS/EN 50020³.</b> The 3 after the first "
                  "occurrence of 'BS/EN 50020' is a superscript reference "
                  "marker on the printed page; the raw text layer reads "
                  "'BS/EN 500203'. Later occurrences of BS/EN 50020 carry no "
                  "marker."))

    # Printed p.596.
    b.append(p("Two precautions are required in such cases. First, the "
               "installation in the machine of the temperature sensing "
               "devices must satisfy the constructional requirements of "
               "BS/EN 50020, including the separation requirements for "
               "components, wiring and terminations from non-intrinsically "
               "safe circuits for the maximum supply voltage of the machine. "
               "(The use of separate terminal boxes for the machine and the "
               "temperature monitoring devices is recommended, but if not "
               "possible the machine terminations should be in a separate "
               "inner part of the terminal box with its own cover and incoming "
               "cable routing arranged to keep the two types of cable "
               "separate)."))
    b.append(p("Second, and notwithstanding the above, the intrinsically safe "
               "circuits used for this purpose should be separated from other "
               "intrinsically safe circuits and any connection to the "
               "potential equalization system (bonding connection) necessary "
               "should go directly to the main connection point (switch room "
               "earth bar) which should be fully insulated elsewhere. This is "
               "because, although ignition-capable faults in increased safety "
               "machines are sufficiently rare to make the machines "
               "acceptable for Zone 1 or 21, they can be sufficiently severe "
               "to cause damage to these intrinsically safe circuits despite "
               "their satisfying BS/EN 50020."))
    b.append(p("A similar situation exists with pilot circuits which have "
               "their origin in mining installations but are not limited to "
               "such installations. These are intrinsically safe circuits used "
               "to prevent energization of plug and socket assemblies unless "
               "they are fully assembled. The plug or socket contains an "
               "intrinsically safe circuit which will become disconnected if "
               "an attempt to remove the plug is made before the other "
               "plug/socket contacts separate, or the protection concept "
               "(e.g., flameproof enclosure) is compromised, thus allowing "
               "automatic isolation of power supplies and preventing "
               "ignition-capable sparks. While this is a safety feature it "
               "often places the intrinsically safe circuit in the same cable "
               "as power circuits and in a position where it can be "
               "compromised."))
    b.append(p("Again a special approach is necessary. First, the cable should "
               "be constructed in such a way that the intrinsically safe "
               "circuit is contained in a cable in a screen which separates "
               "it reliably from the power circuits (the screen must be "
               "sufficiently strong to prevent rupture in the case where the "
               "power circuits fail to the screen). The power circuits need "
               "to be fitted with quick-acting electrical protection to allow "
               "for such failures."))
    b.append(p("Second, the intrinsically safe conductors within the screen "
               "and the connection facilities must satisfy the requirements "
               "of BS/EN 50020 for the maximum voltage of the power circuits."))
    b.append(p("Third, and notwithstanding the foregoing, the intrinsically "
               "safe circuits must be kept separate from other intrinsically "
               "safe circuits as, in the case of the increased safety machine, "
               "a severe failure in the cable could adversely affect other "
               "intrinsically safe circuits."))

    # STOP — the printed References heading/list belongs to the shell.
    return "".join(b)
