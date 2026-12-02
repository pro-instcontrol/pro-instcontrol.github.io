# -*- coding: utf-8 -*-
"""ABOK Unit 21 - Topic 21, Electrical Installations (sections 21.5-21.8.3).

Second prose module: ground loops, noise reduction, electrostatic noise and
surge suppressors. The shell supplies the h2/h3, topic highlights, sections
21.1-21.4 and 21.9-21.12, the byline, author bios, source note and copyright.

There are exactly 15 h4 headings, three figures (21-5 through 21-7) and two
tables (21-1 and 21-2) in each language body. Tables take an explicit literal
language code because the shell does not auto-detect the page language for
table helpers.
"""
from abok_common import h4, p, ul, fig
import abokfig21_a as FA
import abokfig21_b as FB
import abok_tbl211 as T


def body_vi():
    b = []

    b.append(h4("21.5 Vòng nối đất", "21.5 Ground Loops"))
    b.append(p("Vòng nối đất (ground loop) là hiện tượng do sự chênh lệch "
               "điện thế giữa các điểm nối đất trong một mạch gây ra dòng "
               "điện không mong muốn chảy giữa các điểm đó—do đó có tên gọi "
               "là “vòng nối đất”. Vòng nối đất không nhất thiết phải liên "
               "quan đến dòng điện chảy trong lòng đất."))
    b.append(p("Đây là một lý do vì sao lớp che chắn (shield) chỉ nên được "
               "nối đất ở một đầu. Sẽ phát sinh thêm vấn đề nếu chính đường "
               "hồi tín hiệu cũng được nối đất ở cả hai đầu. Bộ phát rất có "
               "thể là bộ phát thermocouple, với cặp nhiệt điện được bắt cơ "
               "học (và do đó là điện) chạm đáy vào ống bảo vệ nhiệt (thermal "
               "well) để dẫn nhiệt tốt. Có nhiều giải pháp, nhưng đơn giản "
               "nhất là bảo đảm trong trường hợp này lớp che chỉ được nối "
               "đất ở một đầu. Nối đất lớp che ở một đầu duy nhất chính là "
               "dùng “điểm nối đất đơn” (single point ground), rất hiệu quả "
               "cho mạch có nhiễu dưới 1 MHz."))
    b.append(p("Trong hầu hết trường hợp, nối đất lớp che ở một đầu giúp "
               "giảm hiệu quả sự ghép nhiễu vì lớp che hoạt động như một "
               "tấm chắn Faraday giữa đường tín hiệu và đất. Tuy nhiên, còn "
               "nhiễu tần số cao (HF)—trên 1 MHz—thì sao? Mục đích của mặt "
               "phẳng đẳng thế (equipotential plane) là tạo một mốc 0 V trên "
               "một khu vực rộng, và trong trường hợp HF thì cần nối đất đa "
               "điểm (multiple-point ground)."))
    b.append(p("Dùng cáp có lớp che chắn là kỹ thuật nổi tiếng để chống "
               "nhiễu; tuy nhiên, khi nhiễu HF là vấn đề, có thể tốt hơn là "
               "nối đất lớp che ở cả hai đầu."))
    b.append(p("Một cáp có lớp che được liên kết ở cả hai đầu với vỏ thiết "
               "bị tương ứng hoạt động như một máy biến áp 1:1 ở tần số HF, "
               "với lớp che đóng vai trò “sơ cấp” và các dây dẫn đóng vai trò "
               "“thứ cấp”. Bất kỳ điện áp nào đặt giữa hai đầu lớp che "
               "(chênh lệch giữa hai thiết bị) sẽ sinh ra một điện áp giống "
               "hệt trong các dây dẫn. Cực tính sao cho điện áp cảm ứng "
               "triệt tiêu hoàn toàn điện áp nhiễu đặt vào hay nhiễu chế độ "
               "chung (common mode). Hiệu ứng này mạnh đến mức một đoạn cáp "
               "hồi tiếp dài 9 m (29 ft) thường giảm nhiễu chế độ chung đi "
               "60 dB (1000:1), và đoạn dài 90 m (290 ft) giảm 80 dB "
               "(10000:1). Khi chỉ một đầu lớp che được nối đất, hiệu ứng "
               "suy giảm này bị mất hoàn toàn."))
    b.append(fig(5, FA.fig_f215()))

    b.append(h4("21.6 Giảm nhiễu", "21.6 Noise Reduction"))
    b.append(p("Dù một luận giải trọn vẹn về che chắn và các kỹ thuật giảm "
               "nhiễu khác nằm ngoài phạm vi chương này, có một số chi tiết "
               "lắp đặt nếu được tuân thủ sẽ giúp ích rất nhiều trong việc "
               "giảm nhiễu điện."))

    b.append(h4("21.6.1 Mô hình nhiễu", "21.6.1 The Noise Model"))
    b.append(p("Nhiễu cũng là một dạng truyền thông, có đặc tính tương tự "
               "như tín hiệu truyền thông mong muốn. Nhiễu có nguồn, đường "
               "dẫn (path) và bộ thu (receptor). Chúng ta đã thảo luận khá "
               "dài về nối đất, và có một mạch nối đất tốt (mốc 0 volt) là "
               "điều thiết yếu để giảm nhiễu."))
    b.append(p("Về cơ bản, nếu bạn có thể chặn nhiễu ngay tại nguồn thì bạn "
               "đã đi trước rất xa. Hầu hết nỗ lực của chúng ta dồn vào việc "
               "cắt đứt đường dẫn hoặc bảo vệ (che chắn) bộ thu—bởi rất khó "
               "xác định nguồn, rất khó khi chính nguồn đó gây khó chịu, và "
               "rất khó có thẩm quyền để di dời hay suy giảm nguồn (hãy "
               "nghĩ đến sét)."))

    b.append(h4("21.6.2 Cắt đứt đường dẫn",
                "21.6.2 Interrupting the Path"))
    b.append(p("Tách biệt vật lý là (thường) một trong những phương pháp rẻ "
               "nhất để giảm nhiễu. Nhiễu bức xạ tuân theo luật bình "
               "phương, nghĩa là cường độ trường của nhiễu bức xạ suy giảm "
               "theo bình phương khoảng cách từ nguồn. Nếu bạn ở xa nguồn "
               "gấp đôi, công suất bức xạ tới bạn chỉ bằng một phần tư so "
               "với khi bạn cách nguồn một nửa khoảng cách đó. Bảng 21-1 "
               "liệt kê các nguồn sinh nhiễu, cường độ nhiễu của chúng và "
               "loại cáp nên dùng. Xin lưu ý rằng chỉ cần đi các tín hiệu ở "
               "mức khác nhau trong những ống dẫn riêng biệt là đã phá vỡ "
               "đường dẫn, làm giảm sự ghép nhiễu vào dây tín hiệu."))
    b.append(T.noise_sources("vi"))
    b.append(p("Mục tiêu của người xây dựng hệ thống phải là giảm thiểu cơ "
               "chế ghép giữa các nguồn nhiễu và bộ thu của chúng. Có năm "
               "kỹ thuật thường được dùng để xử lý nhiễu điện trong hệ "
               "thống:"))
    b.append(ul([
        "Liên kết tần số cao (High-frequency bonding)",
        "Che chắn (Shielding)",
        "Tách riêng (Segregation)",
        "Lọc (Filtering)",
        "Triệt tiêu (Suppression) tiếp điểm cơ khí",
    ]))

    b.append(h4("21.6.2.1 Liên kết tần số cao",
                "21.6.2.1 High-frequency Bonding"))
    b.append(p("Các đoạn dây dẫn, dù dày đến đâu, vẫn thể hiện trở kháng "
               "đáng kể ở HF và vì thế không phù hợp để liên kết HF. Ví dụ, "
               "một đoạn dây dài 500 mm (19.7 in) hoạt động như một ăng-ten "
               "hiệu quả ở tần số vô tuyến nghiệp dư 144 MHz. Nó tạo thành "
               "một ăng-ten bước sóng một phần tư (một phần tư bước sóng "
               "2 m), ghép trở kháng đầu ra 50 ohm của bộ phát với trở "
               "kháng của không gian tự do là 377 ohm. Vì vậy, một đoạn dây "
               "đơn giản có thể có trị số từ 50 đến 377 ohm, chỉ tùy vào "
               "chiều dài và tần số."))
    b.append(p("Mục đích của liên kết HF là bảo đảm mọi bộ phận kim loại "
               "của hệ thống đều có cùng điện áp ở HF; khi đó, nếu hai "
               "thiết bị được nối với nhau bằng cáp, cáp sẽ không mang "
               "điện áp “chế độ chung” (common mode) nào—tức điện áp giữa "
               "hai đầu cáp."))
    b.append(p("Giải pháp là áp dụng nguyên tắc “Mặt phẳng nối đất đẳng "
               "thế” (Equipotential Ground Plane): mọi điểm trên một bề mặt "
               "dẫn điện lớn, phẳng đều có cùng điện thế ở mọi tần số, nói "
               "cách khác là trở kháng gần như bằng không giữa mọi điểm. "
               "Đây là thực hành quen thuộc trong thiết kế bo mạch in. Một "
               "lớp được giữ gần như nguyên vẹn và dùng làm mốc cho tất cả "
               "linh kiện trên bo mạch."))
    b.append(p("Chúng ta có thể dễ dàng làm được điều đó trong một tủ điều "
               "khiển bằng chính tấm panel, và thuận tiện hơn nhiều nếu "
               "tấm panel làm bằng thép mạ kẽm (zinc-plated steel). Nếu dùng "
               "sơn (paint), phải cạo sơn ở dưới mỗi điểm lắp đặt, và khi đó "
               "bề mặt dễ bị ăn mòn (corrosion), làm mất tác dụng liên kết."))
    b.append(p("Nhiều tấm panel nếu nằm kề nhau có thể được liên kết ở "
               "phía trên, giữa và dưới bằng các dải dây rộng, ngắn để mở "
               "rộng mặt phẳng nối đất cho toàn bộ cụm tủ."))
    b.append(p("Cáp nguồn của bộ truyền động PWM nên luôn được che chắn nếu "
               "có thể. Ở công suất lớn điều này có thể không thực tế, nên "
               "có thể dùng ống dẫn (conduit) để tạo lớp che. Tuy nhiên, "
               "ống dẫn phải liên tục, làm bằng vật liệu ferrous (có từ "
               "tính) và được nối tại cả tủ điện lẫn khung motor."))

    b.append(h4("21.6.2.2 Tách biệt", "21.6.2.2 Separation"))
    b.append(p("Rõ ràng nếu nguồn và bộ thu được tách xa nhau (đường dẫn "
               "được kéo dài) chúng sẽ không tương tác. Khoảng cách 200 mm "
               "(7.9 in) đủ để giảm mạnh tương tác, nhưng ngay cả khoảng "
               "cách đó cũng không thực tế trong một tủ điện điển hình, "
               "chật chội. Giải pháp là xác định các khu vực của tủ điều "
               "khiển thành vùng “yên tĩnh” (quiet) và vùng “nhiễu” (noisy). "
               "Mỗi vùng được đi tới qua các máng dây “yên tĩnh” và "
               "“nhiễu”, dễ nhận biết nhất bằng cách dùng màu khác "
               "nhau—ví dụ đen cho vùng nhiễu và xám cho vùng yên tĩnh. "
               "(Xem Bảng 21-1.)"))

    b.append(h4("21.6.3 Bảo vệ bộ thu",
                "21.6.3 Protecting the Receptor"))
    b.append(p("Nếu mọi cách khác đều thất bại, chúng ta sẽ tăng cường "
               "chính bộ thu. Thực tế chúng ta có thể che chắn đối tượng "
               "(bộ thu). Có hai dạng che chắn: ferrous và nonferrous. "
               "Ferrous nghĩa là vật liệu có từ tính. Sắt và thép là "
               "ferrous; nhôm thì không. Bao quanh thiết bị bằng vật liệu "
               "nonferrous (chẳng hạn tủ làm bằng nhôm) sẽ bảo vệ nó khỏi "
               "bức xạ điện từ—tức tín hiệu bức xạ. Giảm trường tĩnh điện "
               "của bức xạ điện từ thì chính tín hiệu cũng giảm. Tuy nhiên, "
               "trong công nghiệp nhiều trường được tạo ra bởi dòng điện "
               "lớn và chúng thường là từ trường (H). Lớp che nonferrous "
               "gần như không có tác dụng với từ trường. Ở chiều ngược lại, "
               "vật liệu ferrous cung cấp đường dẫn có độ từ trở "
               "(reluctance) thấp hơn cho từ trường, nhờ đó bảo vệ khỏi "
               "chúng. Vì hầu hết vật liệu ferrous cũng dẫn điện, chúng còn "
               "bảo vệ luôn khỏi trường tĩnh điện (E)."))
    b.append(p("Khi bảo vệ một thiết bị hay thậm chí cả một cơ sở, mọi dây "
               "dẫn ra vào cơ sở đều phải được dùng bộ lọc và các kỹ thuật "
               "khác để ngăn nhiễu bị dẫn vào (hoặc trong một số trường hợp, "
               "dẫn ra khỏi) khu vực được bảo vệ."))

    b.append(h4("21.7 Nhiễu tĩnh điện", "21.7 Electrostatic Noise"))
    b.append(p("Nhiễu tĩnh điện được sinh ra khi các điện tích tích tụ trên "
               "bề mặt vật liệu cách điện phóng điện. Sét là một ví dụ "
               "ấn tượng. Các dòng gió trong luồng thổi lên của đám mây bão "
               "(thundercloud) tích điện âm cho đáy mây (và do đó đỉnh mây, "
               "nơi các nguyên "
               "tử bị ion hóa kết tụ, mang điện dương). Trái đất cung cấp "
               "một bề mặt mang điện tích ngược dấu. Khi hiệu điện thế đủ "
               "lớn, một tia dẫn (leader stroke) ion hóa đường đi, rồi tia "
               "chính cân bằng lại các điện tích trong cú sét quen thuộc, "
               "sau đó là tiếng sấm do không khí bị nóng lên quanh một hay "
               "nhiều tia sét."))
    b.append(p("Tương tự, ở quy mô nhỏ hơn rất nhiều, bất cứ khi nào có sự "
               "chênh lệch điện tích và nó đủ lớn so với khoảng cách liên "
               "quan, sẽ xảy ra hiện tượng phóng tĩnh điện (ESD), phá hủy "
               "các mạch điện tử không được bảo vệ. Tuy nhiên, mối quan tâm "
               "chính của chương này là sét cùng các ảnh hưởng bức xạ và "
               "dẫn truyền của nó."))
    b.append(fig(6, FB.fig_f216()))

    b.append(h4("21.7.1 Bức xạ từ một lần ESD",
                "21.7.1 Radiation from an ESD"))
    b.append(p("Khi xảy ra ESD, nó sinh ra năng lượng điện từ có băng cực "
               "rộng (wideband) với năng lượng (tức thời) khá cao, tạo thành "
               "một xung "
               "băng rộng. Nhiễu này có thể xâm nhập hệ thống điều khiển "
               "dưới dạng một xung hay gai xung, gây ra kết quả không "
               "lường trước được. Che chắn nhiễu và nối đất tốt sẽ giảm "
               "độ nhạy của mạch đối với nhiễu này."))

    b.append(h4("21.7.2 Nhiễu dẫn truyền từ một lần ESD",
                "21.7.2 Conducted Noise from an ESD"))
    b.append(p("Mối lo ngại chính với sét (ngoài việc bị đánh trực tiếp) là "
               "gai nhiễu được đưa vào và dẫn truyền qua hệ thống. Các đoạn "
               "dây dẫn dài song song với mặt đất (trừ khi được bọc trong "
               "ống dẫn ferrous) dễ bị ghép nhiễu ESD do cảm ứng. Một cú "
               "sét đám mây sang đám mây sẽ sinh ra dòng đất gương (mirror "
               "earth current) song song với cú sét đó. Nếu dòng này song "
               "song với dây dẫn, một dòng điện sẽ được cảm ứng trong dây "
               "dẫn và từ đó xâm nhập hệ thống. Các nhiễu xung khác thì gây "
               "rối loạn nhưng hiếm khi phá hủy thiết bị."))

    b.append(h4("21.7.3 Bảo vệ khỏi ESD", "21.7.3 Protection from ESD"))
    b.append(p("Có nhiều phương pháp bảo vệ hệ thống khỏi ảnh hưởng của "
               "sét: nối đất đúng cách, che chắn và bảo vệ chủ động dưới "
               "dạng trình kích áp (surge suppressors). Các mối lo khác, "
               "chẳng hạn gai nhiễu và xung ngẫu nhiên do thiết bị sinh ra, "
               "được giảm bằng kỹ thuật triệt tiêu nhiễu như che chắn và "
               "mạch giảm nhiễu chủ động. Các vấn đề về chất lượng điện "
               "năng (trong đó bảo vệ ESD là một vấn đề) gồm nhiều phương "
               "pháp nhằm bảo đảm chất lượng điện năng cho phép thiết bị "
               "vận hành đúng và bền lâu. Trình kích áp được dùng chính vì "
               "lý do đó và là một trong những biện pháp bảo vệ chính khỏi "
               "sét như một dạng ESD."))

    b.append(h4("21.8 Trình kích áp", "21.8 Surge Suppressors"))
    b.append(p("Trình kích áp có nhiều tên gọi, tùy theo cấu tạo và vật "
               "liệu. Hai tên được biết đến nhiều nhất là:"))
    b.append(ul([
        "Bộ Triệt tiêu Quá điện áp Tức thời (Transient Voltage Surge "
        "Suppressor - TVSS)",
        "Thiết bị Bảo vệ Quá điện áp (Surge Protection Device - SPD)",
    ]))

    b.append(h4("21.8.1 TVSS", "21.8.1 TVSS"))
    b.append(p("Các linh kiện hoạt động chính của trình kích áp quá điện áp "
               "tức thời là:"))
    b.append(ul([
        "Ống khí (gas tube), còn gọi là ống phóng khí (gas discharge) hoặc "
        "bộ chặn quá điện áp khí (gas surge arrestor)",
        "Thể rắn (solid state)",
        "SAS là diode thác lũ silicon (silicon avalanche diodes), được bán "
        "trên thị trường với tên như Transorbs.",
        "Thyristor điều khiển bằng silicon (SCR - silicon controlled "
        "rectifiers) được dùng làm mạch crowbar trong một số trình kích áp "
        "để xử lý dòng lớn hơn khả năng của SAS.",
        "Chất bán dẫn oxit kim loại (MOV - metallic oxide semiconductors) "
        "còn được gọi là điện trở phụ thuộc điện áp hay varistor. MOV bị "
        "suy giảm do các xung quá điện áp lặp lại, vì vậy nên có cầu chì "
        "(fuse) mắc nối tiếp với MOV và tốt nhất là có một dạng chỉ báo "
        "(indication) hoặc báo động (alarm) khi MOV hỏng.",
    ]))
    b.append(T.tvss_capacities("vi"))
    b.append(p("Một thiết bị thương mại gọi là RAV do Comm-Omni International "
               "chế tạo là sự kết hợp giữa một ống khí và một varistor."))

    b.append(h4("21.8.2 Mạch TVSS", "21.8.2 TVSS Circuitry"))
    b.append(p("Bản thân các linh kiện hoạt động chưa tạo thành một TVSS "
               "hoàn chỉnh; chúng cần thêm linh kiện khác để hoạt động đúng. "
               "Hầu hết TVSS là thiết bị lai (hybrid—kết hợp các linh kiện "
               "hoạt động), và một số chỉ gồm linh kiện thụ động. Sau đây "
               "là một ví dụ về mạch TVSS."))
    b.append(fig(7, FB.fig_f217()))
    b.append(p("Mạch triệt tiêu lai như minh họa trong Hình 21-7 đáp ứng "
               "được nhiều loại nhiễu loạn trên đường dây. Ống khí được "
               "kết hợp với một thiết bị kẹp điện áp bằng silicon để tạo "
               "ra triệt tiêu hai giai đoạn (two-stage suppression)."))
    b.append(p("Khi một xung quá điện áp xuất hiện, ống khí phóng điện và "
               "crowbar phần lớn năng lượng. Thiết bị kẹp điện áp bắt lấy "
               "cạnh đầu (leading edge) của xung mà ống khí có thể bỏ sót."))
    b.append(p("Trở kháng mắc nối tiếp có thể là điện trở hoặc cuộn cảm, "
               "được chọn kích thước sao cho đủ lớn để xung tạo ra điện áp "
               "đủ cao để kích hoạt ống khí. Trong sơ đồ, "
               "trở kháng cách ly (isolation impedance) có thể là R, L hoặc "
               "RL."))

    b.append(h4("21.8.3 Lắp đặt", "21.8.3 Installation"))
    b.append(p("Vị trí lắp đặt trình kích áp ảnh hưởng lớn đến hiệu quả của "
               "chúng. Tốt nhất là phân bổ chúng, thường là dọc theo mạng "
               "phân phối điện. Hình 21-8 là một ví dụ về bảo vệ theo từng "
               "cấp (staged protection)."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("21.5 Ground Loops"))
    b.append(p("Ground loops are caused by a difference in potential between "
               "ground points in a circuit that causes undesired current to "
               "flow between the ground points, hence the term \"ground "
               "loop.\" A ground loop does not have to involve current "
               "flowing in earth ground."))
    b.append(p("This is one reason why the shield should only be grounded at "
               "one end. There are other problems if the signal return "
               "itself is also grounded at both ends. The transmitter could "
               "very well be a thermocouple transmitter with the couple "
               "mechanically (and hence electrically) bottomed in the "
               "thermal well to make good thermal conductivity. There are "
               "many solutions, although the simplest is just to ensure the "
               "shield is only grounded in this case at one end. By "
               "grounding the shield at one end only we are using the "
               "\"single point ground,\" which is quite effective for "
               "circuits with noise below 1 MHz."))
    b.append(p("In most cases grounding the shield at one end only "
               "effectively reduces the noise coupling acting as a Faraday "
               "shield between the signal line and ground. However, what "
               "about high frequency (HF) noise above 1 MHz? The purpose of "
               "the equipotential plane is to have a 0 V reference over a "
               "large area, and in the case of HF a multiple-point ground is "
               "desired."))
    b.append(p("The use of shielded cable is a well-known technique for "
               "combating noise; however, when HF noise is a problem, it may "
               "be better to ground the shield at both ends."))
    b.append(p("A shielded cable, with both ends of the shield bonded to the "
               "relevant equipment chassis, acts as a 1:1 transformer at "
               "HF, the shield being the \"primary\" and the conductors "
               "being the \"secondary.\" Any voltage applied between the "
               "two ends of the shield (the difference between the two "
               "pieces of equipment) will generate an identical voltage in "
               "the conductors. The polarity is such that the induced "
               "voltage exactly cancels the applied or common mode noise "
               "voltage. This effect is so strong that a 9 m (29 ft) length "
               "of feedback cable will typically reduce the common mode "
               "noise by a factor of 60 dB (1000:1), and a 90 m (290 ft) "
               "length by 80 dB (10000:1). When only one end of the shield "
               "is grounded this attenuation effect will be completely "
               "lost."))
    b.append(fig(5, FA.fig_f215()))

    b.append(h4("21.6 Noise Reduction"))
    b.append(p("Although an entire treatise on shielding and other noise "
               "reduction techniques is beyond the scope of this chapter, "
               "there are certain installation details that if followed "
               "will go a long way toward reducing electrical noise."))

    b.append(h4("21.6.1 The Noise Model"))
    b.append(p("Noise is a communication, similar in characteristics to our "
               "desired communications. Noise has a source, a path, and a "
               "receptor. We have discussed grounding at some length, and "
               "having a good ground (0 volt reference) is essential to "
               "noise reduction."))
    b.append(p("Basically, if you can stop the noise at the source you are "
               "way ahead. Most of our efforts are placed on interrupting "
               "the path or protecting (shielding) the receptor, because it "
               "is very difficult to determine the source, when the source "
               "is offensive, and if we have the jurisdictional authority "
               "to move or diminish the source—lightning comes to mind."))

    b.append(h4("21.6.2 Interrupting the Path"))
    b.append(p("Physical separation is (usually) one of the least expensive "
               "methods for reducing noise. Radiated noise is a square law "
               "adherent, meaning the field strength of radiated noise "
               "falls off as the square of the distance from the source. "
               "If you are twice as far from the source, the radiated power "
               "reaching you is one-quarter of what it would be if you were "
               "only half that distance. Table 21-1 is a list of noise "
               "generators, their intensity of noise and what cabling to "
               "use. Please note that simply running the different level "
               "signals in different conduits will break up the paths by "
               "allowing less coupling of noise to your signal leads."))
    b.append(T.noise_sources("en"))
    b.append(p("The system builder's objective must be to minimize the "
               "coupling mechanism between noise sources and their "
               "receptors. There are five techniques commonly employed to "
               "deal with electrical noise in systems:"))
    b.append(ul([
        "High-frequency bonding",
        "Shielding",
        "Segregation",
        "Filtering",
        "Suppression (of mechanical contacts)",
    ]))

    b.append(h4("21.6.2.1 High-frequency Bonding"))
    b.append(p("Lengths of wire, however heavy, will exhibit significant "
               "impedance at HF, making them unsuitable for HF bonding. For "
               "example, a 500 mm (19.7 in) length of wire behaves as an "
               "efficient antenna at the Amateur Radio frequency of 144 "
               "MHz. It forms a quarter-wave antenna (a quarter of the 2 m "
               "wavelength) that matches the 50 ohm output impedance of the "
               "transmitter to that of free space, 377 ohms. Thus, a simple "
               "length of wire can appear as anything between 50 and 377 "
               "ohms, depending only on length and frequency."))
    b.append(p("The purpose of HF bonding is to ensure all the metalwork of "
               "a system is at the same voltage at HF; then, if two pieces "
               "of equipment are linked by a cable, the cable will not be "
               "carrying any \"common mode\" voltage (the voltage between "
               "the two ends of the cable)."))
    b.append(p("The solution is to use the \"Equipotential Ground Plane\" "
               "principle: every point on a large, flat, conductive surface "
               "will be at the same potential at all frequencies, that is, "
               "at almost zero impedance between all points. This is a "
               "well-known practice in printed circuit board design. One "
               "layer is left largely intact and used as a reference for "
               "all the devices on the board."))
    b.append(p("We can easily achieve this within a control cabinet by using "
               "the panel itself, which is much easier if the panel is "
               "zinc-plated steel. If paint is used it must be scraped off "
               "under each mounting point and is then liable to corrode, "
               "thus negating the bonding effect."))
    b.append(p("Multiple panels, if adjacent, may be bonded top, middle, and "
               "bottom with wide, short straps to extend the ground plane "
               "over the whole suite."))
    b.append(p("PWM drive power cables should always be shielded if "
               "possible. At high powers this may become impractical, so "
               "conduit may be used to create a shield. However, it must be "
               "continuous, ferrous, and terminated at both the panel and "
               "motor frame."))

    b.append(h4("21.6.2.2 Separation"))
    b.append(p("Clearly if the source and receptor are widely separated "
               "(the path is lengthened) they will not interact. A 200 mm "
               "(7.9 in) distance is enough to drastically reduce "
               "interaction, but even that amount is impractical in a "
               "typical, crowded panel. The solution is to define areas of "
               "the control panel as \"quiet\" and \"noisy\" zones. Each is "
               "reached via \"quiet\" and \"noisy\" wire ways that can be "
               "most easily identified by the use of different colors, say, "
               "black for noisy and gray for quiet. (See Table 21-1.)"))

    b.append(h4("21.6.3 Protecting the Receptor"))
    b.append(p("If all else fails, we will fortify the receptor itself. We "
               "can actually shield the target (receptor). There are two "
               "forms of shielding: ferrous and nonferrous. Ferrous means "
               "the material is magnetic. Iron and steel are ferrous; "
               "aluminum is not. Surrounding equipment in nonferrous "
               "materials (such as with a cabinet made of aluminum) "
               "protects it from electromagnetic radiation—radiated "
               "signals. Reducing the electrostatic field of an "
               "electromagnetic radiation reduces the signal itself. "
               "However, in industry many fields are created by large "
               "currents, and these tend to be magnetic fields (H). "
               "Nonferrous shielding has very little effect on magnet "
               "fields. Ferrous materials, on the other hand, provide a "
               "lower reluctance path for magnetic fields and hence protect "
               "from them. Because most ferrous materials are also "
               "conductors, they protect against the electrostatic (E) "
               "field as well."))
    b.append(p("When protecting a piece of equipment or even a facility, all "
               "conductors in and out of the facility must have filters and "
               "other techniques applied to prevent noise from being "
               "conducted into (or in some cases, out of) the protected "
               "area."))

    b.append(h4("21.7 Electrostatic Noise"))
    b.append(p("Electrostatic noise is generated when the built up charges "
               "on insulating surfaces discharge. Lightning is a dramatic "
               "example. Wind currents in the updraft of a thundercloud "
               "charge the bottom of the cloud negatively (and hence the "
               "top of the cloud, where the ionized atoms end up, "
               "positively). The earth provides an oppositely charged "
               "surface. When the potential difference is high enough a "
               "leader stroke ionizes the path, and the main stroke then "
               "attempts to equalize the charges in the familiar lightning "
               "stroke, followed by a thunderclap due to the heated air "
               "around the stroke or strokes."))
    b.append(p("Similarly, on a much smaller scale, whenever there is a "
               "charge difference and it becomes high enough for the "
               "distance involved, an electrostatic discharge (ESD) will "
               "occur, destroying unprotected electronic circuits. The main "
               "concern in this chapter, though, is with lightning and its "
               "radiated and conducted effects."))
    b.append(fig(6, FB.fig_f216()))

    b.append(h4("21.7.1 Radiation from an ESD"))
    b.append(p("When an ESD occurs, it generates extremely wideband "
               "electromagnetic energy with quite high (momentary) energy, "
               "resulting in a wideband pulse. This noise can enter control "
               "systems as a pulse, or spike, causing unanticipated results. "
               "Noise shielding and good grounding will reduce the "
               "susceptibility of circuitry to this noise."))

    b.append(h4("21.7.2 Conducted Noise from an ESD"))
    b.append(p("The major concern with lightning (other than a direct hit) "
               "is the noise spike introduced and conducted through the "
               "system. Long runs of conductors parallel to the earth's "
               "surface (unless encased in ferrous conduit) are subject to "
               "having ESD noise coupled due to induction. A cloud-to-cloud "
               "strike will produce a mirror earth current paralleling the "
               "cloud-to-cloud strike. If this is parallel to the "
               "conductor's, a current will be induced in the conductors "
               "and will have then entered the system. Other impulse noise "
               "is disruptive, but seldom destroys equipment."))

    b.append(h4("21.7.3 Protection from ESD"))
    b.append(p("There are a number of methods to protect systems from the "
               "effects of lightning: proper grounding, shielding, and "
               "active protection in the form of surge suppressors. Other "
               "concerns, such as noise spikes and random pulses produced "
               "by equipment are reduced by noise suppression techniques "
               "such as shielding and active noise reduction circuitry. "
               "Power quality concerns (of which ESD protection is one "
               "such) include a number of methods to ensure that the power "
               "quality will enable correct equipment operation and "
               "longevity. Surge suppressors are used for just that reason "
               "and are one of the primary protections from lightning as an "
               "ESD."))

    b.append(h4("21.8 Surge Suppressors"))
    b.append(p("Surge suppressors go by a number of names, dependent upon "
               "their construction and materials. Two of the best known "
               "names are:"))
    b.append(ul([
        "Transient Voltage Surge Suppressor (TVSS)",
        "Surge Protection Device (SPD)",
    ]))

    b.append(h4("21.8.1 TVSS"))
    b.append(p("The major active components of transient voltage surge "
               "suppressors are:"))
    b.append(ul([
        "Gas tube, which is also called a gas discharge or gas surge "
        "arrestor",
        "Solid state",
        "SAS are silicon avalanche diodes and go by commercial names such "
        "as Transorbs.",
        "Silicon controlled rectifiers (SCRs) are used as crowbars in some "
        "surge suppressors to handle higher currents than SAS can.",
        "Metallic oxide semiconductors (MOVs) are also known as "
        "voltage-dependent resistors or varistors. MOVs are subject to "
        "deterioration from repeated surges and should have a fuse in "
        "series with the MOV and preferably some form of indication or "
        "alarm upon MOV failure.",
    ]))
    b.append(T.tvss_capacities("en"))
    b.append(p("A commercial device called a RAV manufactured by Comm-Omni "
               "International is a combination of a gas tube and a "
               "varistor."))

    b.append(h4("21.8.2 TVSS Circuitry"))
    b.append(p("The active components alone do not make a complete TVSS but "
               "need additional components to work correctly. Most TVSS are "
               "hybrid devices (a combination of active components), and "
               "some are made up of only passive components. The following "
               "is an example of TVSS circuitry."))
    b.append(fig(7, FB.fig_f217()))
    b.append(p("Hybrid suppression circuits as illustrated in Figure 21-7 "
               "will respond to several types of line disturbances. A gas "
               "tube is combined with a silicon clamping device to provide "
               "two-stage suppression."))
    b.append(p("When a transient hits, the gas tube fires and crowbars the "
               "bulk of the energy. The clamping device catches the leading "
               "edge of the transient that the gas tube may have missed."))
    b.append(p("The series impedance may be a resistor or an inductor sized "
               "to provide sufficient impedance to ensure the pulse will "
               "produce a high enough voltage to fire the gas tube. In the "
               "circuit, the isolation impedance may be R, L, or RL."))

    b.append(h4("21.8.3 Installation"))
    b.append(p("The location of the surge suppressors has a large impact "
               "upon their efficiency. It is best if they are distributed, "
               "generally along the power distribution network. Figure "
               "21-8 is an example of this staged protection."))

    return "".join(b)
