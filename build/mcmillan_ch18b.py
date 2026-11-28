# -*- coding: utf-8 -*-
"""McMillan Ch.18 prose module B — printed pp. 509-515 (PDF pp. 530-536).

Continues the §18.3.4 earthing/bonding discussion from module A with Fig. 18.2
and Fig. 18.3 at the top of p.509, then §§18.3.5-18.3.7, the three numbered
items on protective-conductor armouring/conduits, the unnumbered 'Rotating
machines' subheading, and the paragraph cut off at the foot of p.515. Six
figures (18.2-18.7) are emitted at their printed places; there are no tables
and no equations. The chapter shell owns the h2 and the reference list.
"""
from mcmillan_common import h3, h4, p, note, fig, ol
import mcmillanfig18 as F


def body_vi():
    b = []

    # ---- printed p.509: Figs 18.2-18.3, close of 18.3.4, heading 18.3.5.
    b.append(fig(2, F.fig_f1802()))
    b.append(fig(3, F.fig_f1803()))
    b.append(p("Ngay cả khi đó, hai hoạt động này vẫn hoàn toàn khác biệt rõ "
               "rệt. Việc liên kết để bảo đảm bảo vệ hoạt động và việc liên "
               "kết để bảo đảm rằng mọi bộ phận dẫn điện tại chỗ đều có thế "
               "tương tự được thể hiện trong Hình 18.3."))
    b.append(note("<b>Tiếp nối §18.3.4.</b> Đoạn này kết thúc cuộc thảo luận "
                  "về hai hoạt động đã mở đầu trong §18.3.4; Hình 18.2 và "
                  "Hình 18.3 được in ở đầu trang này. Chú giải của Hình 18.3 "
                  "ghi ‘Potential equalisation CDR’ với cách viết Anh ‘s’, "
                  "trong khi tiêu đề §18.3.6 ở trang sau dùng cách viết Mỹ "
                  "‘equalization’ với ‘z’; cả hai được giữ nguyên."))

    b.append(h3("18.3.5 Ứng dụng của nối đất",
                "18.3.5 Application of earthing"))
    b.append(p("Việc nối đất chính thức tại một địa điểm cụ thể có chứa các "
               "khu vực nguy hiểm thường chỉ giới hạn ở việc bố trí một kết "
               "nối đất để tạo đường trở về cho dòng sự cố từ cuộn sơ cấp của "
               "máy biến áp cấp nguồn (đã thảo luận trong Chương 17) đến nguồn "
               "cấp, thường là nhà máy điện hoặc trạm phân phối chính. Kết "
               "nối này được thực hiện bằng cách bố trí một cọc hoặc lưới "
               "tiếp đất tại vị trí của máy biến áp, và các yêu cầu về dẫn "
               "điện cho những tiếp địa đó cũng chính là những yêu cầu sẽ áp "
               "dụng ngay cả khi không tồn tại các khu vực nguy hiểm. Tuy "
               "nhiên, chất lượng của kết nối tiếp đất bằng cọc hoặc lưới này "
               "phải sao cho bảo đảm rằng phần lớn dòng sự cố chảy qua nó chứ "
               "không phải qua kết cấu thép của nhà máy hoặc tòa nhà, vốn "
               "cũng sẽ được nối đất thông qua kết cấu của chính nó (ví dụ, "
               "bằng cách được bê tông hóa xuống đất) và được nối với hệ "
               "thống liên kết đẳng thế thông qua các vật như vỏ thiết bị; "
               "hệ thống này được nối với điểm sao của cuộn thứ cấp của máy "
               "biến áp."))

    # ---- printed p.510: heading 18.3.6, rationale, numbered item 1.
    b.append(h3("18.3.6 Ứng dụng của liên kết (cân bằng thế)",
                "18.3.6 Application of bonding (potential equalization)"))
    b.append(p("Nhu cầu chính tại các địa điểm chứa khu vực nguy hiểm là giảm "
               "thiểu sự chênh lệch điện áp có thể phát sinh giữa các bộ phận "
               "dẫn điện hở riêng biệt (chẳng hạn như vỏ và kết cấu thép), "
               "sao cho việc nối hai bộ phận đó với nhau qua một mảnh kim loại "
               "hoặc qua con người không thể phát sinh hồ quang hay tia lửa "
               "có khả năng gây cháy, và bảo đảm rằng mọi sự cố phát sinh giữa "
               "các mạch được bao kín và các bộ phận kim loại (chẳng hạn như "
               "khung và vỏ) gây ra việc ngắt nguồn nhanh chóng."))
    b.append(p("Để đạt được điều đó, mọi khung thiết bị dẫn điện, vỏ và các bộ "
               "phận khác không tạo thành một phần của mạch điện, nhưng có "
               "thể bị nối với các dây dẫn và linh kiện của thiết bị trong "
               "điều kiện sự cố, đều cần được nối chắc chắn và đáng tin cậy "
               "với dây dẫn bảo vệ. Từ các chương trước cần nhớ rằng một cọc "
               "đầu cuối bên trong được bố trí cho mục đích này, và dây dẫn "
               "bảo vệ được nối với tiếp địa của nguồn cấp chính phải được "
               "nối vào cọc đó. Mặc dù nên đưa một dây dẫn bảo vệ vào cáp cấp "
               "nguồn của thiết bị, người ta chấp nhận rằng lớp giáp bằng dây "
               "hoặc bím thép của cáp và các vỏ bọc dẫn điện tương tự, chẳng "
               "hạn như vỏ đồng của cáp cách điện khoáng (nhưng không phải "
               "lớp che chắn, vì người ta coi lớp này dễ bị hư hỏng gây mất "
               "kết nối), có thể thực hiện chức năng này nếu kết nối của nó "
               "có thể được bảo đảm thỏa đáng."))
    b.append(p("Trong trường hợp ống dẫn, một ống dẫn cứng được lắp đúng cách, "
               "dạng kéo liền hoặc hàn đường may, cũng có thể thực hiện chức "
               "năng của dây dẫn bảo vệ nếu khi lắp đặt, ảnh hưởng của sự ăn "
               "mòn tại các mối nối đã được xem xét và đã có hành động để "
               "giảm thiểu rủi ro này. (Tuy nhiên, ống dẫn mềm không được phép "
               "thực hiện chức năng này vì độ tin cậy của chúng bị coi là "
               "thấp hơn trong trường hợp này.) Lớp giáp hoặc ống dẫn phải "
               "đáp ứng các điều kiện sau."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘may, perform this function’ "
                  "và ‘fulfil’.</b> Bản in đặt một dấu phẩy thừa sau ‘may’; "
                  "cách viết Anh ‘fulfil’ với một chữ ‘l’ cũng được in như "
                  "vậy. Cả hai được giữ nguyên; bản tiếng Việt theo nghĩa dự "
                  "định."))

    # ---- printed pp.510-512: the three numbered items, with Figs 18.4/18.5
    # printed between the two halves of item 2.
    b.append(ol([
        "Có điện trở trên một đơn vị chiều dài không nhỏ hơn các giá trị sau:"
        "<ul>"
        "<li>Bằng dây dẫn cấp nguồn lớn nhất trong cáp, đối với dây dẫn có "
        "tiết diện đến 16 mm²</li>"
        "<li>16 mm² khi dây dẫn cấp nguồn lớn nhất trong cáp trong cáp vượt "
        "quá 16 mm² nhưng không vượt quá 35 mm²</li>"
        "<li>Một dây dẫn cùng vật liệu với các dây dẫn trong cáp nhưng có "
        "tiết diện bằng một nửa tiết diện của dây dẫn cấp nguồn lớn nhất "
        "trong cáp khi giá trị này vượt quá 35 mm²</li>"
        "</ul>",
        "Lớp giáp hoặc ống dẫn phải được kết thúc ở cả hai đầu bằng một đầu "
        "nối cáp phù hợp hoặc bằng các biện pháp thích hợp khác, tạo tiếp "
        "xúc điện chắc chắn với lớp giáp hoặc ống dẫn và bố trí phương tiện "
        "để nối chắc chắn với cọc tiếp địa bên trong. Một đầu nối cáp điển "
        "hình được chấp nhận cho cáp bọc giáp được thể hiện trong Hình 18.4; "
        "nó kẹp cả lớp giáp và vỏ bọc ngoài của cáp để ngăn hơi ẩm xâm nhập, "
        "thứ "
        + fig(4, F.fig_f1804())
        + fig(5, F.fig_f1805())
        + "có thể gây ăn mòn và mất kết nối điện. Những đầu nối cáp như vậy "
          "thường được bọc bằng một ống bảo vệ chứa mỡ (xem Hình 18.5), "
          "nhưng nếu làm vậy thì cần kiểm tra định kỳ để bảo đảm rằng mỡ "
          "không chảy ra làm cho ống bị rỗng hoặc rỗng một phần. Nếu xảy ra "
          "điều đó, ống bọc có thể có tác động có hại là giữ ẩm và hỗ trợ sự "
          "ăn mòn.",
        "Đầu nối cáp hoặc phương pháp kết thúc được dùng phải được nối với "
        "bộ phận kim loại tương ứng nếu nó được lắp qua một lỗ hở, bằng "
        "cách dùng một vòng đệm dẫn điện có răng và một nhãn tiếp điểm dạng "
        "vòng ở mặt sau của chi tiết bắt vít, từ đó một dây dẫn có kích "
        "thước yêu cầu phải được đưa tới cọc tiếp địa bên trong (xem Hình "
        "18.6.). Chỉ trong những trường hợp đầu nối cáp hoặc ống dẫn được "
        "vặn vào thành vỏ với hơn năm ren ăn khớp thì mới có thể coi kết nối "
        "giữa đầu nối và vỏ là đạt yêu cầu mà không cần các biện pháp phòng "
        "ngừa bổ sung này và, ngay cả trong những trường hợp đó, dây dẫn bổ "
        "sung vẫn có thể cần thiết nếu môi trường lắp đặt đặc biệt khắc "
        "nghiệt, chẳng hạn như trong trường hợp ngoài khơi.",
    ]))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘within the cable in the "
                  "cable’.</b> Tiểu mục thứ hai lặp lại cụm ‘the cable’ như "
                  "in; bản tiếng Anh giữ nguyên, bản tiếng Việt cũng giữ "
                  "sự lặp từ là ‘trong cáp trong cáp’."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘Non-amoured cable gland’.</b> "
                  "Tiêu đề phụ in nghiêng của hình dưới trong Hình 18.4 thiếu "
                  "chữ ‘r’ trong ‘armoured’; đây là cách in đúng và được giữ "
                  "nguyên. Tiêu đề phụ phía trên ‘Armoured cable gland’ được "
                  "viết bình thường, và hai nhãn ‘flameproof enclosure "
                  "limit’ khác nhau về chữ hoa."))

    b.append(p("Ngoài ra, mọi bộ phận kim loại hở của thiết bị như vỏ và các "
               "vật tương tự cần được nối chắc chắn và đáng tin cậy với các "
               "vật liệu dẫn điện kết cấu hở tại chỗ và các vật liệu dẫn "
               "điện không thuộc hệ thống điện khác như kết cấu thép, v.v. "
               "Từ các chương trước cần nhớ rằng thiết bị được yêu cầu có cả "
               "phương tiện nối đất bên trong lẫn bên ngoài, và đây là lý do "
               "của phương tiện bên ngoài. Mối lo ngại đối với các khu vực "
               "nguy hiểm là nếu kim loại tại chỗ, chẳng hạn kết cấu thép, "
               "mang một điện áp khác biệt đáng kể so với vỏ thiết bị được "
               "nối với hệ thống cân bằng thế hoặc dây dẫn bảo vệ, thì bất kỳ "
               "sự kiện nào chẳng hạn như sự can thiệp của nhân viên hoặc "
               "việc nối hai thứ đó lại với nhau bởi các vật dẫn điện tình "
               "cờ đều có thể gây ra hồ quang hoặc tia lửa gây cháy."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘(see Fig. 18.6.)’ và số "
                  "ren.</b> Dấu chấm nằm bên trong dấu ngoặc đóng như in. Mục "
                  "3 ghi ‘hơn năm ren ăn khớp’, trong khi Ghi chú 2 của Hình "
                  "18.6 ghi ‘5 ren trở lên’; cả hai được giữ nguyên."))

    # ---- printed p.513: Fig 18.6 and the potential-equalization paragraph.
    b.append(fig(6, F.fig_f1806()))
    b.append(p("Bằng cách nối mọi bộ phận kim loại hoặc vật liệu dẫn điện "
               "khác có thể mang thế khác nhau với vỏ thiết bị, mà bản thân "
               "các vỏ này lại được nối với hệ thống cân bằng thế, các điện "
               "áp chênh lệch đáng kể được giảm thiểu. Việc chỉ bắt vít thiết "
               "bị vào kết cấu kim loại có thể đáp ứng yêu cầu này, nhưng nói "
               "chung người ta cho là chưa đủ, và một kết nối bằng dây được "
               "bố trí có chủ đích giữa cọc tiếp địa bên ngoài của thiết bị "
               "và các bộ phận dẫn điện tại chỗ được coi là yêu cầu tối "
               "thiểu thông thường. Điều này gây ra vấn đề do bản chất của "
               "các dẫn thể, ví dụ như kết cấu thép tại chỗ, và cần bảo đảm "
               "— bằng cách dùng vòng đệm có răng hoặc các linh kiện tương "
               "tự ăn sâu vào kết cấu kim loại — rằng tồn tại một kết nối "
               "tốt (xem Hình 18.7)."))

    # ---- printed p.514: heading 18.3.7, isolation, Fig 18.7.
    b.append(p("Ngoài ra, mọi kết cấu thép và các bộ phận dẫn điện khác của "
               "nhà máy hoặc tòa nhà phải được liên kết chắc chắn với nhau "
               "để ngăn ngừa bất kỳ sự phóng điện nào giữa các bộ phận dẫn "
               "điện riêng biệt của công trình."))
    b.append(h3("18.3.7 Cách ly điện", "18.3.7 Electrical isolation"))
    b.append(p("Như đã quy định trong Chương 17, mọi lắp đặt trong khu vực "
               "nguy hiểm đều cần có sự cách ly tác động nhanh, bảo vệ chống "
               "quá tải, ngắn mạch và sự cố tiếp đất. Mọi thiết bị bảo vệ "
               "phải ‘tác động nhanh’, nghĩa là không được chấp nhận độ trễ "
               "cố hữu nào, vì điều đó có thể kéo dài tia lửa gây cháy trong "
               "trường hợp sự cố và làm tăng đáng kể nguy cơ cháy nổ. Yêu "
               "cầu này đặc biệt quan trọng ở Vùng 0 hoặc 20, nơi luôn giả "
               "định rằng bầu khí quyển nổ hiện diện."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘quick acting’ và ‘Zone 0 or "
                  "20’.</b> Bản in dùng dấu ngoặc kép kiểu cong quanh ‘quick "
                  "acting’ và đánh số vùng hỗn hợp khí/bụi ‘Zone 0 or 20’; "
                  "cả hai được giữ nguyên trong bản tiếng Anh."))
    b.append(p("Cầu chì và cầu dao thông thường (sẽ tác động trong vòng "
               "20–30 mili giây đối với các sự cố có dòng điện dự kiến gấp "
               "20 lần định mức của chúng"))
    b.append(fig(7, F.fig_f1807()))
    b.append(p("hoặc lớn hơn) thường là đủ. Cầu chì được ưu tiên vì, do sự "
               "tăng điện trở của chúng xảy ra trong giai đoạn trước khi "
               "cháy, năng lượng sự cố truyền qua nhỏ hơn so với cầu dao "
               "thông thường. Những thiết bị như vậy thường cũng tác động "
               "trong vòng hai giờ ở mức 1,6 lần dòng định mức nhưng sẽ không "
               "tác động với dòng nhỏ hơn đáng kể so với mức đó, dù các dòng "
               "đó cao hơn định mức của chúng. Vì lý do này, cầu chì hoặc cầu "
               "dao phải được định mức càng gần với dòng thiết bị bình "
               "thường càng tốt và nhà sản xuất sẽ đưa ra lời khuyên về "
               "định mức khuyến nghị cho thiết bị bảo vệ dùng cho thiết bị "
               "của họ."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘20–30’ và các giá trị định "
                  "mức.</b> Bản in dùng dấu gạch ngang giữa 20 và 30 mili "
                  "giây, ghi ‘20 times their rating’ và ‘two hours at 1.6 "
                  "times their rated current’; tất cả được giữ nguyên."))
    b.append(note("<b>Đặc điểm của nguyên bản: các nhãn ghi chú của Hình "
                  "18.7.</b> Chú đề in ‘local steel work’ (hai từ), trong khi "
                  "nhãn trong hình của phương pháp 1 ghi ‘local steelwork’ "
                  "(một từ); các ký hiệu ghi chú viết thường ‘(note)’ ở "
                  "phương pháp 1 và 2 nhưng viết hoa ‘(Note)’ ở phương pháp 3 "
                  "và trong ‘Note:’ của chú đề. Tất cả được giữ nguyên."))

    # ---- printed p.515: auto-reset, emergency switch-off, rotating machines.
    b.append(p("Vì thiết bị điện được lắp đặt trong bầu khí quyển nổ, người "
               "ta không coi là chấp nhận được việc sử dụng các thiết bị bảo "
               "vệ điện tự động thiết lập lại, bởi nếu thực sự có sự cố thì "
               "việc đóng lại các thiết bị đó sẽ tạo ra một sự kiện có khả "
               "năng gây cháy."))
    b.append(p("Ngoài phương tiện cách ly thủ công cho thiết bị được bố trí "
               "trong khu vực không nguy hiểm để cho phép cách ly phục vụ "
               "bảo trì v.v., cần bố trí phương tiện ngắt khẩn cấp cho mọi "
               "thiết bị đặt trong một khu vực (vị trí) nguy hiểm nhất định. "
               "Mục tiêu của các phương tiện này là bảo đảm cách ly mọi "
               "nguồn điện cung cấp cho một khu vực nguy hiểm cụ thể trong "
               "trường hợp khẩn cấp (chẳng hạn như sự rò rỉ lớn vật liệu dễ "
               "cháy trong trường hợp tai nạn thảm khốc, hoặc bảo đảm nguồn "
               "cung cấp vật liệu dễ cháy bị ngừng lại khi có hỏa hoạn tại "
               "một khu vực nhất định mà nguồn động lực để vận chuyển nhiên "
               "liệu đó nằm ngay trong khu vực và do đó không thể tiếp cận "
               "dễ dàng). Phương tiện khẩn cấp này thường là thủ công nhưng "
               "có dạng một nút hoặc công tắc khẩn cấp để một thao tác duy "
               "nhất có thể cách ly nhiều thiết bị. Có một yếu tố tự động ở "
               "chỗ thao tác công tắc hoặc nút khẩn cấp phải được các mạch "
               "nhận biết, và các mạch này nhanh chóng tự động tác động mọi "
               "phương tiện cách ly riêng lẻ cho từng mạch riêng lẻ. Có thể "
               "một số thiết bị cần tiếp tục được cấp điện trong những "
               "trường hợp như vậy, ví dụ để hỗ trợ dọn vật liệu dễ cháy ra "
               "khỏi khu vực hoặc bảo đảm tính liên tục của nguồn cấp cho "
               "công tác chữa cháy. Trong những trường hợp đó, các mạch cụ "
               "thể này không nên đưa vào hệ thống cách ly khẩn cấp mà phải "
               "có phương tiện cách ly khẩn cấp riêng."))
    b.append(p("Vị trí của mọi phương tiện cách ly khẩn cấp phải được cân "
               "nhắc cẩn thận để bảo đảm luôn có thể tiếp cận chúng; điều "
               "này có thể có nghĩa là lắp đặt chúng ở xa vị trí cụ thể hoặc "
               "bố trí lặp lại tại hơn một điểm để bảo đảm khả năng tiếp cận "
               "chúng không bao giờ bị chặn bởi chính tình huống khẩn cấp "
               "cần đến chúng."))

    b.append(h4("Máy quay", "Rotating machines"))
    b.append(p("Trong các quy tắc thực hành hiện hành, nhìn chung không có "
               "sự thay đổi cụ thể nào đối với khuyến nghị này, nhưng trong "
               "BS/EN 60079² có một sự thay đổi cụ thể được đưa ra cho tất cả "
               "các máy quay không chịu được dòng khởi động khi có tải mà "
               "không bị quá nhiệt hoặc hỏng hóc. Yêu cầu này là máy phải "
               "được cấp từ một nguồn có thiết bị bảo vệ mà"))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘BS/EN 60079²’ và sự ngắt "
                  "trang.</b> ‘²’ là số tham chiếu được in, không phải số mũ; "
                  "câu cuối bị cắt ở chân trang 515 và tiếp tục ở trang 516 "
                  "(nằm ngoài mô-đun này)."))
    return "".join(b)


def body_en():
    b = []

    # ---- printed p.509: Figs 18.2-18.3, close of 18.3.4, heading 18.3.5.
    b.append(fig(2, F.fig_f1802()))
    b.append(fig(3, F.fig_f1803()))
    b.append(p("The two operations are even then quite distinguishable one "
               "from another. Bonding for assurance that protection operates "
               "and bonding to ensure that all local conductive parts are at "
               "a similar potential are shown in Fig. 18.3."))
    b.append(note("<b>Continuation of §18.3.4.</b> This paragraph closes the "
                  "discussion of the two operations begun in §18.3.4; Figs "
                  "18.2 and 18.3 are printed at the top of this page. The "
                  "legend of Fig. 18.3 reads ‘Potential equalisation CDR’ "
                  "with the British ‘s’, while the §18.3.6 heading on the "
                  "next page uses the American ‘equalization’ with ‘z’; "
                  "both spellings are retained."))

    b.append(h3("18.3.5 Application of earthing",
                "18.3.5 Application of earthing"))
    b.append(p("Formal earthing at a particular location containing hazardous "
               "areas is normally limited to the provision of an earth "
               "connection to provide a return path for fault current from "
               "the primary of the supply transformer (discussed in Chapter "
               "17) to the supply source which is usually the power station "
               "or a main distribution station. This connection is achieved "
               "by the provision of an earth rod or mat at the location of "
               "the transformer and the conduction requirements for such "
               "earths are those which would apply even if hazardous areas "
               "did not exist. The quality of this rod or mat connection to "
               "earth should, however, be such as to ensure that the majority "
               "of the fault current flows in it and not the structural "
               "steelwork of the plant or building which will also be "
               "connected to earth via its construction (e.g., by being "
               "concreted into the ground) and connected by such things as "
               "apparatus enclosures to the equipotential bonding system "
               "which is connected to the transformer secondary star point."))

    # ---- printed p.510: heading 18.3.6, rationale, numbered item 1.
    b.append(h3("18.3.6 Application of bonding (potential equalization)",
                "18.3.6 Application of bonding (potential equalization)"))
    b.append(p("The primary need in sites containing hazardous areas is to "
               "minimize the difference in voltage which can occur between "
               "separate exposed conducting parts (such as enclosures and "
               "structural steelwork) so that interconnection of the two via "
               "a piece of metal or a human being cannot generate "
               "ignition-capable arcs or sparks, and to ensure that any "
               "faults which occur between enclosed circuits and metal parts "
               "(such as chassis and enclosures) cause swift disconnection "
               "of supplies."))
    b.append(p("To achieve this any conducting apparatus chassis, enclosures "
               "and other parts not forming parts of the electrical circuit, "
               "but to which electrical conductors and components of the "
               "apparatus may, in fault conditions, be connected, need to be "
               "firmly and reliably connected to the protective conductor. "
               "From earlier chapters it will be remembered that an internal "
               "terminal is provided for this purpose and the protective "
               "conductor which is connected to the main power supply earth "
               "should be connected to this. While it is recommended that a "
               "protective conductor should be included in the apparatus "
               "supply cable it is accepted that the steel wire or braid "
               "armouring of a cable and similar electrically conducting "
               "sheaths, such as the copper sheath of mineral insulated cable "
               "(but not screening as this is considered as subject to damage "
               "causing disconnection), may, perform this function if its "
               "connection can be adequately guaranteed."))
    b.append(p("In the case of conduits, a properly installed solid drawn or "
               "seam welded rigid conduit may also perform the function of "
               "protective conductor if, in its installation, the effects of "
               "corrosion at its joints has been considered and action taken "
               "to minimize this risk. (Flexible conduits may not, however, "
               "perform this function as their reliability is considered as "
               "inferior in this regard.) The armouring or conduit should "
               "fulfil the following conditions."))
    b.append(note("<b>Source quirks: ‘may, perform this function’ and "
                  "‘fulfil’.</b> The print places a stray comma after ‘may’; "
                  "the British single-‘l’ ‘fulfil’ is also as printed. Both "
                  "are kept verbatim; the VI follows the intended meaning."))

    # ---- printed pp.510-512: the three numbered items, with Figs 18.4/18.5
    # printed between the two halves of item 2.
    b.append(ol([
        "It should have a resistance per unit length of not less than the "
        "following:"
        "<ul>"
        "<li>The same as the largest of the supply conductors in the cable "
        "up to conductors of cross section 16 mm²</li>"
        "<li>16 mm² where the largest supply conductor within the cable in "
        "the cable exceeds 16 mm² but does not exceed 35 mm²</li>"
        "<li>A conductor of the same material as the conductors within the "
        "cable but half the cross-sectional area of the largest supply "
        "conductor within the cable where this exceeds 35 mm²</li>"
        "</ul>",
        "The armouring or conduit should be terminated at both ends in an "
        "appropriate gland or by other appropriate means, giving secure "
        "electrical contact to the armouring or conduit and providing "
        "facilities for a secure connection to the internal earth terminal. "
        "A typical acceptable gland for armoured cables is shown in Fig. "
        "18.4 and it clamps both the armouring and the outer sheath of the "
        "cable to prevent the ingress of moisture which "
        + fig(4, F.fig_f1804())
        + fig(5, F.fig_f1805())
        + "could cause corrosion and loss of electrical connection. Such "
          "glands are often covered with a grease-filled boot (see Fig. "
          "18.5) but, if this is done, regular inspection is necessary to "
          "ensure that the grease has not flowed out leaving the boot empty "
          "or partially so. If this occurs the boot can have a deleterious "
          "effect in harbouring moisture and aiding corrosion.",
        "The gland or termination method used should be connected to the "
        "metalwork in question if it is fitted through a clearance hole by "
        "using a serrated conducting washer and eyelet tag on the rear of "
        "the fixing from which a conductor of the requisite size should be "
        "fed to the internal earth terminal (see Fig. 18.6.) Only in cases "
        "where the gland or conduit is screwed into the enclosure wall with "
        "more than five threads engaged can the connection between the "
        "gland and enclosure be considered as satisfactory without these "
        "additional precautions and, even in such cases, the additional "
        "lead may be necessary if the installed environment is particularly "
        "hostile such as in the offshore situation.",
    ]))
    b.append(note("<b>Source quirk: ‘within the cable in the cable’.</b> The "
                  "second sub-bullet repeats ‘the cable’ as printed; the "
                  "repetition is kept in both languages."))
    b.append(note("<b>Source quirk: ‘Non-amoured cable gland’.</b> The italic "
                  "sub-caption of the lower drawing in Fig. 18.4 misses the "
                  "‘r’ in ‘armoured’; this is verified in the print and "
                  "retained verbatim. The upper sub-caption ‘Armoured cable "
                  "gland’ is spelled normally, and the two ‘flameproof "
                  "enclosure limit’ labels differ in capitalisation."))

    b.append(p("In addition, all exposed metalwork on apparatus such as "
               "enclosures and the like needs to be firmly and reliably "
               "connected to the local exposed structural and other "
               "non-electrical conducting materials such as steelwork, etc. "
               "From previous chapters it will be remembered that apparatus "
               "is required to have both an internal and an external earth "
               "connection facility and this is the reason for the external "
               "facility. Concern in respect of hazardous areas is that, if "
               "the local metalwork, such as structural steelwork, adopts a "
               "voltage significantly different to the enclosure of "
               "apparatus which is connected to the potential equalization "
               "or protective conductor, any event such as intervention of "
               "personnel or connection of the two by accidental conducting "
               "items could cause an incendive arc or spark."))
    b.append(note("<b>Source quirks: ‘(see Fig. 18.6.)’ and the thread "
                  "count.</b> The period falls inside the closing parenthesis "
                  "as printed. Item 3 says ‘more than five threads engaged’, "
                  "whereas Note 2 of Fig. 18.6 says ‘5 or more threads’; "
                  "both are kept as printed."))

    # ---- printed p.513: Fig 18.6 and the potential-equalization paragraph.
    b.append(fig(6, F.fig_f1806()))
    b.append(p("By connection of all metalwork or other conducting materials "
               "which may adopt different potentials to apparatus enclosures, "
               "which are in their turn connected to the potential "
               "equalization system, significant differential potentials are "
               "minimized. While the mere bolting of apparatus to structural "
               "metalwork may satisfy this requirement it is not felt to be "
               "sufficient in general, and a deliberate wire connection "
               "between the external earth terminal of the apparatus and "
               "local conducting parts is felt to be the normal minimum "
               "requirement. This poses problems because of the nature of "
               "conductors, for example, local steelwork and it is necessary "
               "to ensure, by use of serrated washers or similar components "
               "which bite into the structural metalwork, that a good "
               "connection exists (see Fig. 18.7)."))

    # ---- printed p.514: heading 18.3.7, isolation, Fig 18.7.
    b.append(p("In addition, all steelwork and other conducting parts of a "
               "plant or building should be firmly bonded together to "
               "prevent any discharges between separate conducting parts of "
               "the construction."))
    b.append(h3("18.3.7 Electrical isolation", "18.3.7 Electrical isolation"))
    b.append(p("As already specified in Chapter 17, all installations in "
               "hazardous areas need quick-acting isolation which protects "
               "against overload, short circuit and earth fault. All "
               "protective devices must be ‘quick acting’ in that no "
               "in-built delay is acceptable as this could prolong incendive "
               "sparking in case of fault and significantly increase the "
               "risk of ignition. This requirement is particularly important "
               "in Zone 0 or 20 where the explosive atmosphere is always "
               "assumed to be present."))
    b.append(note("<b>Source quirks: ‘quick acting’ and ‘Zone 0 or 20’.</b> "
                  "The print uses curly quotation marks around ‘quick "
                  "acting’ and the mixed gas/dust zone numbering ‘Zone 0 or "
                  "20’; both are kept verbatim."))
    b.append(p("Normal fuses and circuit breakers (which will operate within "
               "20–30 milliseconds with faults at prospective currents of 20 "
               "times their rating"))
    b.append(fig(7, F.fig_f1807()))
    b.append(p("or more) are usually sufficient. Fuses are preferred as, due "
               "to the increase in their resistance which occurs during "
               "their pre-arcing period, the fault let-through energy is "
               "less than with normal circuit breakers. Such devices will "
               "normally also operate within two hours at 1.6 times their "
               "rated current but will not operate a current significantly "
               "less than that even though such currents are above their "
               "rating. For this reason the fuse or circuit breaker should "
               "be rated as close to the normal apparatus current as "
               "possible and the manufacturers will give advice upon the "
               "recommended ratings for protective devices for their "
               "apparatus."))
    b.append(note("<b>Source quirks: ‘20–30’ and the rating values.</b> The "
                  "print uses an en dash between 20 and 30 milliseconds, and "
                  "gives ‘20 times their rating’ and ‘two hours at 1.6 "
                  "times their rated current’; all are retained."))
    b.append(note("<b>Source quirks: the Fig. 18.7 note labels.</b> The "
                  "caption prints ‘local steel work’ (two words) while "
                  "method 1's in-figure label reads ‘local steelwork’ (one "
                  "word); the note markers are lowercase ‘(note)’ in methods "
                  "1 and 2 but capital ‘(Note)’ in method 3 and in the "
                  "caption's ‘Note:’. All are retained in the figure."))

    # ---- printed p.515: auto-reset, emergency switch-off, rotating machines.
    b.append(p("Because of the fact that the electrical apparatus is "
               "installed in explosive atmospheres it is not considered as "
               "acceptable to use electrical protection devices which "
               "automatically reset as, if a fault is indeed present, the "
               "reclosure of such devices would provide an ignition-capable "
               "incident."))
    b.append(p("Apart from the manual means of isolation of apparatus "
               "provided in the non-hazardous area to allow isolation for "
               "maintenance, etc., emergency switch-off facilities need to "
               "be provided for all apparatus located in a given hazardous "
               "area (location). The objective of such facilities is to "
               "ensure isolation of all electrical supplies to a particular "
               "hazardous area in cases of emergency (such as a major release "
               "of flammable materials in the case of a catastrophic "
               "accident, or to ensure the supply of flammable material is "
               "stopped in case of fire in a given area where the driving "
               "force for delivery of such fuel is therein and thus cannot "
               "be readily accessed). This emergency facility is normally "
               "manual but is in the form of an emergency button or switch "
               "so that one operation can isolate many items of apparatus. "
               "There is an automatic element in that the operation of the "
               "emergency switch or button must be recognized by circuits "
               "which rapidly operate automatically all of the individual "
               "means of isolation for each individual circuit. It is "
               "possible that some items of apparatus need to remain powered "
               "in such circumstances to, for example, assist in removal of "
               "flammable material from the area or to ensure continuity of "
               "fire-fighting supplies. In such cases these particular "
               "circuits should not be included in the emergency isolation "
               "system but have individual emergency isolation facilities."))
    b.append(p("The location of all emergency isolation facilities should be "
               "carefully considered to ensure that they are always "
               "accessible and this may mean their installation remote from "
               "the particular location or their being repeated at more than "
               "one point to ensure access to them is never blocked by the "
               "emergency situation which necessitates them."))

    b.append(h4("Rotating machines", "Rotating machines"))
    b.append(p("In existing codes of practice there are no specific "
               "variations on this recommendation in general but in BS/EN "
               "60079² a specific variation is included for all rotating "
               "machines which cannot withstand their on-load starting "
               "current without overheating or becoming faulty. This "
               "requirement is that the machine must be fed from a supply "
               "which has a protective device which"))
    b.append(note("<b>Source quirks: ‘BS/EN 60079²’ and the page break.</b> "
                  "The ‘²’ is a printed reference numeral, not a power; the "
                  "final sentence is cut off at the foot of p.515 and "
                  "continues on p.516 (outside this module)."))
    return "".join(b)
