# -*- coding: utf-8 -*-
"""McMillan Ch.19 — prose module D (printed pp. 559-565 / PDF 580-586).

Covers the three numbered analyser-house considerations, 19.10.1 with its
subheadings and the airflow equation, 19.10.2 and 19.11. Stops before the
printed ``References`` heading, which belongs to the shell.
"""
from mcmillan_common import h3, h4, p, note, fig, eq
import mcmillanfig19 as F


def body_vi():
    b = []

    # Printed p.559 (PDF 580) — the three numbered considerations under 19.10.
    b.append(p("1. Việc xả sạch và cấp áp sau đó cho nhà phân tích nhằm loại "
               "trừ các môi trường nổ bên ngoài."))
    b.append(p("2. Việc xả sạch và cấp áp sau đó cho nhà phân tích hoặc các "
               "máy phân tích bên trong nó nhằm pha loãng sự giải phóng các "
               "môi trường dễ cháy bên trong nhà phân tích hoặc các máy phân "
               "tích đó."))
    b.append(p("3. Việc xả sạch và cấp áp cho nhà phân tích nhằm đảm bảo an "
               "toàn cho nhân viên vào bên trong."))

    b.append(h3("19.10.1 Các lưu ý về cấp áp",
                "19.10.1 Pressurization considerations"))

    b.append(h4("Loại trừ môi trường bên ngoài",
                "Exclusion of external atmosphere"))
    b.append(p("Để loại trừ môi trường bên ngoài, chỉ cần thực hiện theo các "
               "quy trình dành cho vỏ bọc được cấp áp không có nguồn giải "
               "phóng bên trong. Tuy nhiên, vì người có thể vào bên trong vỏ "
               "bọc này, cấp áp bằng khí trơ không được phép và do đó phải "
               "dùng không khí. Tương tự, nên dùng hệ thống quạt thay vì không "
               "khí nén và dùng dòng chảy liên tục của không khí thay vì bù "
               "rò rỉ. Dòng chảy liên tục để đáp ứng yêu cầu này thường sẽ "
               "gấp năm lần thể tích của nhà phân tích như trong các trường "
               "hợp khác (xem BS 5345, Phần 5⁵)."))
    b.append(note("<b>Lưu ý về nguyên bản: 'Phần 5⁵'.</b> Chữ số 5 sau "
                  "'Phần 5' là chỉ số chú thích dạng mũ trên bản in; lớp văn "
                  "bản thô ghi là 'Part 55'. Chữ số mũ được giữ nguyên."))

    b.append(h4("Pha loãng các nguồn giải phóng bên trong",
                "Dilution of internal sources of release"))
    b.append(p("Các thiết bị đo bên trong nhà phân tích có thể giải phóng "
               "vật liệu dễ cháy vào trong nhà trong điều kiện bình thường "
               "hoặc khi có sự cố. Đó có thể là chất lỏng hoặc khí/hơi/sương "
               "mù."))
    b.append(p("Trường hợp chất lỏng, cần bố trí một cống thoát để đưa chất "
               "lỏng ra khỏi nhà nhanh chóng đến một điểm thu gom như bình "
               "chứa kiểu 'blow egg', và điều này tạo ra một lỗ mở bổ sung "
               "xét về mặt cấp áp, thoát khí và hơi ra môi trường bên ngoài "
               "trừ khi lối thoát đi qua một ống ngậm kín (closed lute) ngăn "
               "điều đó."))
    b.append(p("Các chất dễ cháy dạng khí, hơi hoặc sương mù được giải phóng "
               "bên trong nhà phân tích phải được pha loãng đến 25 phần trăm "
               "giới hạn nổ dưới của chúng ở tất cả các nơi, trừ các vùng pha "
               "loãng bên trong nhà phân tích. Các vùng pha loãng này cần "
               "phải nhỏ để người bên trong khó có thể đi vào và không được "
               "chứa bất kỳ thiết bị điện nào, ngoại trừ thiết bị được bảo "
               "vệ phù hợp để sử dụng trong môi trường nổ thuộc Vùng tương "
               "ứng khi không có cấp áp. (Điều này có nghĩa là đối với mức "
               "giải phóng bình thường chỉ được dùng thiết bị an toàn nội "
               "tại trong vùng pha loãng, còn đối với mức giải phóng bất "
               "thường chỉ được dùng thiết bị phù hợp sử dụng cho Vùng 1). "
               "Do đó, đầu vào của khí hoặc hơi dễ cháy phải được hạn chế ở "
               "áp suất thấp nhất có thể, và khuyến nghị áp suất tối đa nhỏ "
               "hơn 5 × 10⁴ N/m² nhằm giảm thể tích của bất kỳ sự rò rỉ nào. "
               "Tương tự, áp suất tối đa như vậy cũng được khuyến nghị cho "
               "các đường ống chất lỏng bên trong nhà, vừa để giảm rò rỉ vừa "
               "để ngăn hình thành sương mù. Khi cần các vòng mẫu nhanh để "
               "rút ngắn thời gian lấy mẫu cho cả chất lỏng và khí/hơi, các "
               "vòng này phải kết thúc bên ngoài nhà phân tích, và đầu vào "
               "của nhà trong mọi trường hợp phải có phương tiện giảm áp nếu "
               "áp suất của chúng có thể tăng vượt quá các giá trị khuyến "
               "nghị nêu trên. Cũng nên bố trí các bộ hạn chế dòng chảy khi "
               "cần thiết để giới hạn dòng chảy vào nhà phân tích và do đó "
               "hạn chế sự giải phóng trong điều kiện sự cố."))
    b.append(note("<b>Tiếp nối giữa các trang in 559–560.</b> Đoạn cuối cùng "
                  "bắt đầu ở trang in 559 bằng '…Where fast sample loops are "
                  "necessary to reduce sampling' và tiếp tục ở trang in 560 "
                  "bằng 'times for both liquids and gases/vapours…'. Không "
                  "câu nào bị mất."))

    # Printed p.560 (PDF 581).
    b.append(p("Khi vật liệu dễ cháy dưới dạng khí hoặc hơi được cố ý giải "
               "phóng như một chức năng của thiết bị mà nó được cấp vào, tốt "
               "nhất nên thải ra ngoài nhà có tính đến ảnh hưởng của nó đối "
               "với phân vùng khu vực bên ngoài. Nếu không thể làm như vậy "
               "thì thiết bị nên được cấp áp riêng bằng không khí bên trong "
               "nhà để bất kỳ sự giải phóng nào vào trong nhà thường không "
               "gây nổ."))
    b.append(p("Rất khó tạo dòng khí chảy qua nhà để pha loãng các vùng có "
               "mức giải phóng bình thường hoặc bất thường nhỏ đến mức đủ "
               "mà không tạo ra dòng khí gây khó chịu cho nhân viên. Ví dụ, "
               "một sự giải phóng ethylene với tốc độ 0,015 m³/m (250 ml/s) "
               "sẽ cần một lưu lượng không khí là 6 m³/m để pha loãng xuống "
               "còn 25 phần trăm giới hạn nổ dưới của ethylene tại lối thải "
               "của nhà (dựa trên các phương trình trong Chương 4 cho một lỗ "
               "mở 10⁻⁶ m³ và áp suất 5 × 10⁴ kg/m²). Trường hợp nhà phân "
               "tích, việc pha loãng cần xảy ra trong vùng nhỏ của nhà nơi "
               "xảy ra rò rỉ để đảm bảo phần còn lại của nhà không có khí. "
               "Điều này đòi hỏi lưu lượng không khí đáng kể để đảm bảo pha "
               "loãng trong khoảng cách nhỏ đó. Điều này thường xung đột với "
               "kỳ vọng thông thường là vận tốc chuyển động của không khí "
               "vượt quá 0,5 m/s không được chấp nhận trong nhà, điều sẽ "
               "cản trở mức lưu lượng không khí cần thiết trong một số "
               "trường hợp. Khi xảy ra điều này, một giải pháp khả thi là bố "
               "trí các cửa thoát khí gần nguồn giải phóng với vận tốc đủ "
               "lớn để gây pha loãng nhanh. Khi không khí giãn nở vào nhà "
               "phân tích, vận tốc dòng chảy giảm nhanh xuống mức chấp nhận "
               "được. Một biến thể khác là bố trí các cửa thoát cục bộ như "
               "vậy nhưng đồng thời bố trí cả hút cục bộ để các chất giải "
               "phóng được pha loãng và loại bỏ khỏi nhà phân tích ngay tại "
               "điểm giải phóng. Cách tiếp cận sau cùng phải được xử lý "
               "thận trọng vì mức áp suất làm việc tổng thể trong nhà vẫn "
               "cần lớn hơn 50 N/m²."))
    b.append(p("Một điểm có ích là lưu lượng không khí cần thiết bên trong "
               "nhà phân tích nhiều khả năng không cần vận tốc gần bằng vận "
               "tốc cần thiết trong điều kiện ngoài trời để đạt được sự pha "
               "loãng nhanh, vì dòng khí được kiểm soát và định hướng chứ "
               "không phải ngẫu nhiên."))
    b.append(p("Phương pháp cơ bản tính toán lưu lượng không khí cục bộ, nếu "
               "chọn cách này, được cho trong BS 5345, Phần 5, nêu một "
               "phương pháp dành cho thiết bị được cấp áp có nguồn giải "
               "phóng bên trong. Phương pháp này không phù hợp để tính tổng "
               "lưu lượng không khí cần thiết trong nhà, vì nhà phân tích, "
               "sẽ lớn hơn nhiều so với vỏ bọc của một thiết bị xét theo "
               "thể tích khí giải phóng và do đó hiệu quả pha loãng sẽ không "
               "giống nhau. Tuy nhiên, nếu việc cung cấp không khí là tại "
               "chỗ ở điểm rò rỉ thì phương pháp này sẽ phù hợp hơn."))
    b.append(note("<b>Lưu ý về nguyên bản: dấu phẩy lạc.</b> Bản in viết "
                  "'as the analyser house, will be much larger' với dấu phẩy "
                  "sau 'analyser house'; dấu phẩy lạc này được giữ nguyên "
                  "trong bản Anh."))

    # The one displayed equation of this module (printed pp.560-561).
    b.append(eq("Q = F × (A/100) × (100/LEL) × S                                     m³/s<br>"
                "where   Q = lưu lượng không khí cần thiết                          m³/s<br>"
                "        F = tốc độ giải phóng tối đa                              m³/s<br>"
                "        A = phần trăm khí trong chất giải phóng (nếu chất giải<br>"
                "            phóng không phải hỗn hợp khí thì giá trị này là 100)        %<br>"
                "        LEL = giới hạn nổ dưới                                   %v/v<br>"
                "        S = hệ số an toàn (Xem BS/EN 60079-14)                         4"))
    b.append(note("<b>Lưu ý về nguyên bản: chữ '4' lạc.</b> Bản in có một chữ "
                  "'4' đứng riêng ở cột phải, thẳng hàng với dòng 'S = safety "
                  "factor (See BS/EN 60079-14)'; lớp văn bản thô cũng ghi chữ "
                  "số này trên một dòng riêng. Chữ '4' được giữ nguyên; không "
                  "rõ đây là chỉ số chú thích hay lỗi in."))

    # Printed p.561 (PDF 582).
    b.append(p("Như đã nêu, phép tính này phải được thực hiện cho từng thành "
               "phần của hỗn hợp khí giải phóng và các kết quả được cộng lại "
               "để cho lưu lượng khí cục bộ cần thiết. Cần nhớ rằng, ngoài "
               "các đầu vào không khí cục bộ này, vẫn phải có một đầu vào "
               "tổng thể cho nhà phân tích để đảm bảo nhà được xả sạch hiệu "
               "quả trước khi bất kỳ thiết bị điện nào được cấp điện, cũng "
               "như mọi thiết bị được cấp áp khác."))
    b.append(p("Mặc dù các vấn đề độc hại không nằm trong phạm vi của cuốn "
               "sách này, nhưng cần lưu ý ở đây là việc dùng công thức trên "
               "với mức khí tối đa được chấp nhận đối với nguy cơ độc hại, "
               "thay vì giới hạn nổ dưới, thường sẽ đảm bảo pha loãng đúng "
               "cách các thành phần độc hại trong bất kỳ sự giải phóng nào. "
               "Điều này quan trọng xét đến việc nhân viên ra vào, mặc dù "
               "điều đó phải được chứng minh trong từng trường hợp bằng thử "
               "nghiệm hoặc đánh giá."))
    b.append(p("Có hai cách tiếp cận để chứng minh rằng các nhà phân tích phù "
               "hợp với mục đích sử dụng của chúng. Cách đầu tiên là thực "
               "hiện các thử nghiệm pha loãng tương tự như các thử nghiệm "
               "được tiến hành đối với thiết bị được cấp áp có giải phóng "
               "bên trong, với dòng khí bình thường đi qua nhà và, bằng cách "
               "này, cho thấy sự pha loãng xảy ra trong một vùng nhỏ được "
               "chấp nhận không chứa thiết bị điện và không phải là nơi dự "
               "kiến có nhân viên hiện diện. Chứng nhận/phê duyệt hiện là "
               "tùy chọn trong trường hợp này và tồn tại một lộ trình cho "
               "phép người sử dụng, dựa trên bằng chứng thu được từ các nhà "
               "phân tích tương tự, đánh giá tính phù hợp của dòng khí trong "
               "nhà phân tích mà không cần thử nghiệm. Trong những trường "
               "hợp như vậy, cần đảm bảo rằng bằng chứng từ các tình huống "
               "tương tự là đầy đủ và có liên quan. Việc sử dụng phương trình "
               "nêu chi tiết ở trên có thể tạo thành một phần của đánh giá "
               "như vậy, mặc dù vị trí thực tế của ống dẫn khí trong từng "
               "trường hợp là quan trọng. Ống này phải ở gần nguồn giải "
               "phóng nhất có thể và hướng dòng chảy của nó ra xa thiết bị "
               "điện ở vùng lân cận ngay lập tức và ra xa các khu vực mà "
               "nhân viên có thể hiện diện."))
    b.append(p("Phương pháp thứ hai là chia nhà thành hai phần, một phần chứa "
               "các nguồn giải phóng và phần kia chứa phần lớn thiết bị điện. "
               "Khi đó nhân viên chỉ được phép vào bình thường phần nhà chứa "
               "phần lớn thiết bị điện. Lưu lượng không khí ở phần kia có "
               "thể cao hơn nhiều, hoặc một số ít mạch điện ở phần đó được "
               "bảo vệ để sử dụng trong môi trường nổ. Các cách tiếp cận "
               "điển hình trong kết cấu nhà phân tích được thể hiện ở Hình "
               "19.6 và 19.7."))
    b.append(fig(6, F.fig_f1906()))
    b.append(fig(7, F.fig_f1907()))

    b.append(h4("Bảo vệ nhân viên", "Personnel protection"))
    b.append(p("Ngưỡng độc hại của nhiều, nếu không muốn nói là hầu hết, các "
               "khí và hơi dễ cháy xuất hiện trong công nghiệp thấp hơn rất "
               "nhiều so với giới hạn nổ dưới của chúng. Nếu các khí và hơi "
               "được giải phóng là độc hại thì cách tiếp cận nên là áp dụng "
               "các tiêu chí cần thiết trong bất kỳ tình huống trong nhà nào "
               "khác có nguy cơ độc hại. Các tiêu chí này có thể được áp dụng "
               "song song với biện pháp bảo vệ chống nguy cơ nổ nhưng không "
               "được làm suy giảm biện pháp đó. Nếu không thể áp dụng cả hai "
               "thì phải chọn một giải pháp thay thế. Như đã nêu, có thể giải "
               "quyết nguy cơ độc hại bằng cách dùng dòng khí cục bộ để pha "
               "loãng khí/hơi độc hại xuống dưới giới hạn phơi nhiễm nghề "
               "nghiệp⁹ của nó bằng phép tính đã mô tả ở trên."))
    b.append(note("<b>Tiếp nối giữa các trang in 561–562.</b> Câu trên bắt "
                  "đầu ở trang in 561 bằng '…very much lower than their lower' "
                  "và tiếp tục ở trang in 562 bằng 'explosive limit…'."))
    b.append(note("<b>Lưu ý về nguyên bản: 'limit⁹'.</b> Chữ số 9 sau 'limit' "
                  "là chỉ số chú thích dạng mũ trên bản in, dẫn đến tài liệu "
                  "tham khảo 9 (EH 40); lớp văn bản thô ghi 'limit9'. Chữ số "
                  "mũ được giữ nguyên."))

    # Printed p.563 (PDF 584).
    b.append(h3("19.10.2 Kết cấu và bảo vệ nhà phân tích",
                "19.10.2 Analyser house construction and protection"))
    b.append(p("Việc thử nghiệm các nhà phân tích theo cách tương tự như các "
               "thiết bị được cấp áp khác thực ra không mấy phù hợp, mặc dù "
               "các tiêu chí như nhau được áp dụng ở chỗ chúng phải đủ chắc "
               "chắn để ngăn hư hỏng trong khi sử dụng và phải đảm bảo mức độ "
               "bảo vệ bằng vỏ bọc thích hợp với nguy cơ tại vị trí lắp đặt "
               "khi không có cấp áp. (IP54 đối với điều kiện ngoài trời bình "
               "thường, tăng lên IP65 cho những khu vực có nguy cơ bụi). Tất "
               "nhiên, điều này không bao gồm cửa thoát khí, nhưng cửa này "
               "nên được lắp một thiết bị nào đó để đảm bảo hơi ẩm hoặc bụi "
               "không thể xâm nhập khi cấp áp bị ngắt."))
    b.append(p("Ngoài ra, các nhà phân tích cần có còi báo động cục bộ để "
               "đảm bảo nhân viên bên trong biết nếu lưu lượng không khí hoặc "
               "áp suất giảm dưới mức tối thiểu được chấp nhận, nhưng cần có "
               "độ trễ khoảng một hoặc hai phút trước khi ngắt điện để cho "
               "phép người vào và ra, vì áp suất trong nhà phân tích và dòng "
               "chảy trong ống dẫn thoát sẽ giảm vào những thời điểm đó. Cần "
               "có một cơ chế ghi đè để cho phép công việc bảo trì, nhưng cơ "
               "chế này phải được bảo mật để đảm bảo không thể sử dụng ngoài "
               "ý muốn."))
    b.append(p("Vấn đề nhân viên bị kẹt trong nhà phân tích cũng cần được lưu "
               "ý và nên lắp một lối thoát hiểm như cửa thứ hai hoặc tấm panel "
               "có thể đạp mở, ở đầu nhà cách xa cửa thông thường. Để tránh "
               "các vấn đề vận hành, khuyến nghị lối thoát thứ hai phải sao "
               "cho không thể sử dụng trong điều kiện làm việc bình thường "
               "và cả hai lối thoát đều nên được lắp còi báo động xác định "
               "khi nào chúng mở. Cần bố trí ánh sáng được bảo vệ bằng một "
               "khái niệm bảo vệ khác cho các trường hợp khẩn cấp, cũng như "
               "một hình thức liên lạc được bảo vệ an toàn nào đó."))
    b.append(p("Do có sự giải phóng bên trong, bên trong nhà phân tích phải "
               "được coi là Vùng 1 đối với tất cả thiết bị điện lắp đặt bên "
               "trong nó và phải duy trì trạng thái có điện khi không có dòng "
               "khí, và mọi thiết bị không được bảo vệ như vậy phải bị cô lập "
               "khi dòng khí bị mất (với độ trễ đã xác định là cần thiết) "
               "ngay cả khi vỏ bọc được lắp đặt ở Vùng 2 hoặc 22. Một lắp "
               "đặt điện điển hình được thể hiện ở Hình 19.8."))
    b.append(fig(8, F.fig_f1908()))

    b.append(h3("19.11 Phòng được cấp áp", "19.11 Pressurized rooms"))
    b.append(p("Cấp áp đôi khi được dùng cho các nơi như phòng điều khiển, "
               "nơi không có nguồn giải phóng bên trong. Đây không phải là vỏ "
               "bọc theo nghĩa 'các vỏ bọc được cấp áp' nhưng kỹ thuật bảo vệ "
               "thì tương tự. Các yêu cầu cơ bản về độ bền, ngăn bụi và môi "
               "trường bên ngoài vẫn được áp dụng và, trong trường hợp này, "
               "cần đặc biệt chú ý để đảm bảo không có rò rỉ quá mức ở những "
               "vị trí như cửa sổ và đầu vào cáp. Vì các phòng này thường rất "
               "quan trọng đối với hoạt động của một nhà máy nên thông thường "
               "không thể cô lập toàn bộ thiết bị điện bên trong nếu cấp áp "
               "bị hỏng. Điều này dẫn đến sự cần thiết của một hệ thống cấp "
               "áp chính và một hệ thống dự phòng để đảm bảo độ toàn vẹn rất "
               "cao cho việc cấp áp, cùng với nhu cầu có một buồng đệm tại "
               "các điểm ra vào nhằm giảm thiểu nguy cơ xâm nhập ngay cả khi "
               "cả hai hệ thống cấp áp đều hỏng. Việc sử dụng cả hai biện "
               "pháp phòng ngừa này không nhằm cho phép sử dụng phòng liên "
               "tục khi không có cấp áp, mà để cho phép phòng tiếp tục hoạt "
               "động đủ lâu để thực hiện việc dừng máy có kiểm soát của nhà "
               "máy nếu không thể áp lại cấp áp trong một thời gian ngắn (ví "
               "dụ, bốn giờ). Việc sử dụng phòng như vậy khi không có cấp áp "
               "nên được giới hạn trong thời gian ngắn nhất có thể (có lẽ "
               "không quá một ngày) và quyền ra vào nên được hạn chế tối đa "
               "trong thời gian đó. Các điểm ra vào nên có biển cảnh báo nhắc "
               "nhở nhân viên rằng cửa phải luôn đóng và nên được lắp còi "
               "báo động sẽ kêu nếu cửa bị chèn cố ý hoặc vô tình để mở. Còi "
               "báo động không cần kêu trong thời gian ra vào bình thường."))
    b.append(note("<b>Lưu ý về nguyên bản: 'These are not enclosure'.</b> Bản "
                  "in dùng số ít 'enclosure' trong cụm 'These are not enclosure "
                  "in the sense of…'; bản Anh giữ nguyên cách dùng này."))

    # Printed p.564 (PDF 585).
    b.append(note("<b>Tiếp nối giữa các trang in 563–564.</b> Đoạn cuối cùng "
                  "bắt đầu ở trang in 563 bằng '…Utilization of both of these "
                  "precautions is' và tiếp tục ở trang in 564 bằng 'not "
                  "intended to allow continuous use…'. Không câu nào bị mất."))
    b.append(p("Việc xả sạch ban đầu để loại bỏ mọi chất dễ cháy bên trong "
               "trước khi khởi động lại là cần thiết và phải kéo dài ít nhất "
               "đủ để cho một lượng không khí gấp năm lần thể tích phòng "
               "chảy qua phòng. Cần lắp các đầu dò áp suất và đầu dò dòng "
               "chảy có vị trí và hoạt động tương tự như các đầu dò trong nhà "
               "phân tích."))

    # Stop here: the printed References heading and list are owned by the shell.
    return "".join(b)


def body_en():
    b = []

    # Printed p.559 (PDF 580) — the three numbered considerations under 19.10.
    b.append(p("1. Purging and subsequent pressurization of the analyser house "
               "to exclude external explosive atmospheres."))
    b.append(p("2. Purging and subsequent pressurization of the analyser house "
               "or the analysers within it to dilute the release of flammable "
               "atmospheres within the analyser house or analysers therein."))
    b.append(p("3. Purging and pressurization of the analyser house to ensure "
               "that it is safe for personnel to enter."))

    b.append(h3("19.10.1 Pressurization considerations",
                "19.10.1 Pressurization considerations"))

    b.append(h4("Exclusion of external atmosphere",
                "Exclusion of external atmosphere"))
    b.append(p("For the purposes of external atmosphere, exclusion is only "
               "necessary to follow the procedures for a pressurized enclosure "
               "without internal sources of release. As people may enter this "
               "enclosure, however, pressurization with inert gas is not "
               "permitted and thus air must be used. Likewise, it is preferable "
               "to use a fan system rather than compressed air and to utilize "
               "a continuous flow of air rather than leakage compensation. The "
               "continuous flow to satisfy this requirement will normally be "
               "five times the analyser house volume as in other cases (see BS "
               "5345, Part 5⁵)."))
    b.append(note("<b>Source quirk: 'Part 5⁵'.</b> The 5 after 'Part 5' is a "
                  "superscript reference marker on the printed page; the raw "
                  "text layer reads 'Part 55'. The superscript is preserved."))

    b.append(h4("Dilution of internal sources of release",
                "Dilution of internal sources of release"))
    b.append(p("The instruments within the analyser house may release "
               "flammable material into the house normally or in fault "
               "conditions. This may be liquid or gas/vapour/mist."))
    b.append(p("In the case of liquid it is necessary to provide a drain which "
               "removes the liquid from the house expeditiously to a collection "
               "point such as a blow egg, and this provides a further aperture "
               "as far as pressurization is concerned which exhausts gas and "
               "vapour to the external atmosphere unless exit is via a closed "
               "lute which prevents this."))
    b.append(p("The releases of flammable gases, vapour or mists released "
               "within the analyser house must be diluted to 25 per cent of "
               "their lower explosive limit in all but the dilution areas "
               "within the analyser house. These dilution areas need to be "
               "small so that people are not likely to enter them and must not "
               "include any electrical apparatus except that which is "
               "protected appropriately for use in an explosive atmosphere of "
               "the appropriate Zone in the absence of pressurization. (This "
               "means that for a normal release only intrinsically safe "
               "apparatus may be used in the dilution area, and for abnormal "
               "release only apparatus suitable for Zone 1 use). Entry of feeds "
               "of flammable gases or vapours must thus be restricted to as "
               "low a pressure as possible, and pressures of less than "
               "5 × 10⁴ N/m² maximum are recommended to reduce the volume of "
               "any leaks. Likewise, the same maximum pressures for liquid "
               "lines inside the house are recommended both to reduce leakage "
               "and to prevent mists forming. Where fast sample loops are "
               "necessary to reduce sampling times for both liquids and "
               "gases/vapours these should terminate outside the analyser "
               "house, and inputs to the house in all cases should have "
               "pressure relief facilities if their pressure could rise above "
               "the values recommended above. Flow restrictors should also be "
               "provided where necessary to limit the flow into the analyser "
               "house and hence the release in fault conditions."))
    b.append(note("<b>Continuation across printed pp. 559–560.</b> The final "
                  "paragraph begins on printed p. 559 with '…Where fast sample "
                  "loops are necessary to reduce sampling' and continues on "
                  "printed p. 560 with 'times for both liquids and "
                  "gases/vapours…'. No sentence is lost."))

    # Printed p.560 (PDF 581).
    b.append(p("Where flammable material in the form of gas or vapour is "
               "deliberately released as a function of the apparatus into "
               "which it is fed, it should preferably be exhausted outside the "
               "house taking account of its effect on external area "
               "classification. If this is not possible then the apparatus "
               "should be separately pressurized with air within the house so "
               "that any release into the house is normally non-explosive."))
    b.append(p("It is very difficult to make the airflow through the house to "
               "dilute areas of any normal or abnormal release sufficiently "
               "small without producing an airflow which is uncomfortable to "
               "personnel. A release of ethylene, for example, at a rate of "
               "0.015 m³/m (250 ml/s) would require an airflow of 6 m³/m to "
               "dilute it to 25 per cent of the lower explosive limit of "
               "ethylene at the exhaust of the house (based on the equations "
               "in Chapter 4 for an aperture of 10⁻⁶ m³ and a pressure of "
               "5 × 10⁴ kg/m²). In the case of an analyser house the dilution "
               "needs to take place in the small area of the house where the "
               "leak occurs to ensure the remainder of the house is gas free. "
               "This would require significant airflow to ensure dilution in "
               "that small distance. This often conflicts with the normal "
               "expectation that air movement velocities in excess of 0.5 m/s "
               "are not acceptable indoors which would militate against the "
               "level of airflow required in some circumstances. Where this "
               "occurs a possible solution is to provide airflow outlets close "
               "to the sources of release of sufficient velocity to cause "
               "rapid dilution. As the air expands into the analyser house the "
               "flow velocity rapidly reduces to an acceptable level. Another "
               "variation is to provide such local outlets but also provide "
               "local extract so that releases are diluted and removed from "
               "the analyser house locally to the point of release. This latter "
               "approach must be treated with caution as the overall level of "
               "operating pressure in the house still needs to be greater than "
               "50 N/m²."))
    b.append(p("One point which is helpful is that the airflow required inside "
               "the analyser house is not likely to need a velocity of anything "
               "like the velocity required in outdoor situations to achieve "
               "rapid dilution as the airflow is controlled and directed and "
               "not random."))
    b.append(p("The basic method of calculating local airflows, should this "
               "route be taken, is given in BS 5345, Part 5 which gives a "
               "method for pressurized apparatus with an internal source of "
               "release. This method is not suitable for calculation of the "
               "total airflow necessary within the house, as the analyser "
               "house, will be much larger than the enclosure of an item of "
               "apparatus in relation to the volume of released gas and thus "
               "the dilution performance would not be the same. If, however, "
               "the air provision is local to the leak it will be more "
               "relevant."))
    b.append(note("<b>Source quirk: stray comma.</b> The print reads 'as the "
                  "analyser house, will be much larger', with a comma after "
                  "'analyser house'; the stray comma is preserved as printed."))

    # The one displayed equation of this module (printed pp.560-561).
    b.append(eq("Q = F × (A/100) × (100/LEL) × S                                     m³/s<br>"
                "where   Q = airflow needed                                          m³/s<br>"
                "        F = maximum release rate                                    m³/s<br>"
                "        A = percentage of gas in release (where the release is not<br>"
                "            a mixture of gases this is 100)                              %<br>"
                "        LEL = lower explosive limit                                 %v/v<br>"
                "        S = safety factor (See BS/EN 60079-14)                           4"))
    b.append(note("<b>Source quirk: stray '4'.</b> The print has a lone '4' in "
                  "the right-hand column, aligned with the 'S = safety factor "
                  "(See BS/EN 60079-14)' definition; the raw text layer also "
                  "records it on its own line. It is preserved as printed; "
                  "whether it is a footnote marker or a printing error is "
                  "uncertain."))

    # Printed p.561 (PDF 582).
    b.append(p("As already stated, this calculation should be carried out for "
               "each component of the released gas mixture and the results "
               "added together to give the necessary local gas flowrate. It "
               "must be remembered that, in addition to these local air "
               "inputs, there must still be an overall input to the analyser "
               "house to ensure that it is effectively purged before any "
               "electrical apparatus is energized in common with all other "
               "pressurized apparatus."))
    b.append(p("Although toxic matters are not within the scope of this book "
               "it is worthy of note here that the use of the above formula "
               "using the maximum acceptable gas level for toxic risks, "
               "instead of the lower explosive limit, will often ensure proper "
               "dilution of toxic elements in any release. This is important "
               "in view of the personnel access although this must be proved "
               "in each case by test or assessment."))
    b.append(p("There are two approaches to provision of proof that analyser "
               "houses are suitable for their use. The first approach is to "
               "carry out dilution tests similar to those carried out for "
               "pressurized apparatus with internal release with the normal "
               "airflow passing through the house and, by doing this, show "
               "that dilution takes place in an acceptably small area which "
               "includes no electrical apparatus and is not one where "
               "personnel are expected to be present. Certification/approval "
               "is currently optional in this case and a route exists whereby "
               "the user can, by evidence obtained from similar analyser "
               "houses, assess the suitability of the airflow in the analyser "
               "house without the need for testing. In such circumstances, it "
               "should be ensured that the evidence of similar situations is "
               "complete and relevant. The use of the equation detailed above "
               "may well form part of such an assessment although the actual "
               "positioning of the air duct in each case is important. It "
               "should be as close to the source of release as possible and "
               "direct its flow away from electrical apparatus in the "
               "immediate vicinity and from areas where personnel may be "
               "present."))
    b.append(p("The second method is to divide the house into two sections, "
               "one of which contains the sources of release and the other the "
               "majority of the electrical equipment. Personnel would then "
               "only have normal access to the part of the house with the "
               "majority of the electrical equipment. The airflow in the other "
               "part could then be much higher or the few electrical circuits "
               "in that part protected for use in explosive atmospheres. "
               "Typical approaches to analyser house construction are shown "
               "in Fig. 19.6 and 19.7."))
    b.append(fig(6, F.fig_f1906()))
    b.append(fig(7, F.fig_f1907()))

    b.append(h4("Personnel protection", "Personnel protection"))
    b.append(p("The toxic threshold level of many if not most of the "
               "flammable gases and vapours which occur in industry is very "
               "much lower than their lower explosive limit. If the gases and "
               "vapours released are toxic then the approach should be to "
               "apply the criteria which would be necessary in any other "
               "indoor situation where toxic risks occur. These can be applied "
               "alongside the protection against explosion risks but should "
               "not dilute them. If it is not possible to apply both then an "
               "alternative solution should be adopted. As already stated, it "
               "may be possible to cover the toxic risk by using the local "
               "airflow to dilute the toxic gas/vapour to below its "
               "occupational exposure limit⁹ by using the calculation already "
               "described."))
    b.append(note("<b>Continuation across printed pp. 561–562.</b> The sentence "
                  "begins on printed p. 561 with '…very much lower than their "
                  "lower' and continues on printed p. 562 with 'explosive "
                  "limit…'."))
    b.append(note("<b>Source quirk: 'limit⁹'.</b> The 9 after 'limit' is a "
                  "superscript footnote marker on the printed page, referring "
                  "to Reference 9 (EH 40); the raw text layer reads 'limit9'. "
                  "The superscript is preserved."))

    # Printed p.563 (PDF 584).
    b.append(h3("19.10.2 Analyser house construction and protection",
                "19.10.2 Analyser house construction and protection"))
    b.append(p("It is not really relevant to test analyser houses in the same "
               "way as other pressurized apparatus although the same criteria "
               "apply in that they should be sufficiently strong to prevent "
               "damage in service and must provide the appropriate degree of "
               "protection by enclosure required for the risk at their point "
               "of installation with the pressurization off. (IP54 for normal "
               "outdoor situations rising to IP65 for such areas where dust "
               "risks occur). This does not, of course, include the air outlet "
               "but it should be fitted with some device to ensure that "
               "moisture or dust cannot enter when pressurization is off."))
    b.append(p("Analyser houses additionally require local alarms to ensure "
               "that personnel inside know if the airflow or pressure falls "
               "below the acceptable minimum but require a delay of around "
               "one or two minutes before electrical shutdown to permit "
               "people to enter and leave as pressure in the analyser house "
               "and flow in the exit ducting will fall at such times. An "
               "override is necessary to allow maintenance work but this "
               "should be secure to ensure it cannot be inadvertently used."))
    b.append(p("The problem of personnel being trapped in the analyser house "
               "also needs attention and an emergency exit such as a second "
               "door or kick-out panel, should be fitted at the end of the "
               "house remote from the normal door. To avoid operational "
               "problems it is recommended that the second exit be such that "
               "it cannot be used in normal service and both exits should be "
               "fitted with alarms which identify when they are open. Lighting "
               "which is protected by another protection concept needs to be "
               "provided for emergencies as does some secure form of "
               "protected communication."))
    b.append(p("Because of the internal release the interior of the analyser "
               "house should be considered as Zone 1 in respect of all "
               "electrical apparatus installed within it and remain energized "
               "when no airflow is present, and all apparatus not so protected "
               "must be isolated when airflow fails (with the delay already "
               "identified as necessary) even if the enclosure is installed "
               "in Zone 2 or 22. A typical electrical installation is shown in "
               "Fig. 19.8."))
    b.append(fig(8, F.fig_f1908()))

    b.append(h3("19.11 Pressurized rooms", "19.11 Pressurized rooms"))
    b.append(p("Pressurization is sometimes used for such things as control "
               "rooms where no internal source of release occurs. These are "
               "not enclosure in the sense of 'pressurized enclosures' but the "
               "protection technique is similar. The basic requirements for "
               "strength, keeping out the dust and environment apply and, in "
               "this case, special attention is necessary to ensure that no "
               "excessive leaks occur at such points as windows and cable "
               "inlets. Because such rooms are usually very important to the "
               "operation of a plant it is not normally possible to isolate "
               "all electrical equipment therein if the pressurization fails. "
               "This leads to a main and stand-by pressurization system being "
               "necessary to give a very high integrity to the pressurization, "
               "together with the need for an airlock at points of entry to "
               "minimize the risk of ingress even if both pressurization "
               "systems fail. Utilization of both of these precautions is not "
               "intended to allow continuous use of the room without "
               "pressurization, but to allow it to remain in operation long "
               "enough to allow a controlled shut-down of the plant to be "
               "undertaken if the pressurization cannot be re-applied within a "
               "short time (e.g., four hours). The use of such a room without "
               "pressurization should be limited to as short a time as "
               "possible (probably not longer than one day) and access should "
               "be restricted as far as possible during that time. Entry "
               "points should have warning notices to alert personnel to the "
               "fact that the doors must be kept closed and should be fitted "
               "with alarms which sound if a door is deliberately propped or "
               "inadvertently left open. The alarm need not sound during the "
               "period of normal entry."))
    b.append(note("<b>Source quirk: 'These are not enclosure'.</b> The print "
                  "uses the singular 'enclosure' in 'These are not enclosure "
                  "in the sense of…'; it is preserved as printed."))

    # Printed p.564 (PDF 585).
    b.append(note("<b>Continuation across printed pp. 563–564.</b> The final "
                  "paragraph begins on printed p. 563 with '…Utilization of "
                  "both of these precautions is' and continues on printed p. "
                  "564 with 'not intended to allow continuous use…'. No "
                  "sentence is lost."))
    b.append(p("Initial purging to remove any internal flammables before "
               "start-up is again necessary and should be at least long enough "
               "to allow five times the room volume in air to flow through "
               "the room. Pressure detectors and flow detectors similar in "
               "position and operation to those in analyser houses should be "
               "fitted."))

    # Stop here: the printed References heading and list are owned by the shell.
    return "".join(b)
