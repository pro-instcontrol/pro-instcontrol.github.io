# -*- coding: utf-8 -*-
"""McMillan Ch.18 prose module D — printed pp. 524-529 (PDF pp. 545-550).

Continues the flameproof-enclosure discussion opened in module C (§18.4.1)
with siting/obstructions, Table 18.2, weatherproofing and the grease list,
then the mixed-standards apparatus discussion and thread engagement with
Table 18.3 and its three printed Notes. §18.4.2 (increased safety 'e')
opens on printed p.528 and runs to the seam with module E at the foot of
printed p.529. No figures or equations; Tables 18.2 and 18.3 are emitted
once per language from mcmillan_tbl18_2_3. The chapter shell owns the h2
and the reference list.
"""
from mcmillan_common import h4, p, note, table
import mcmillan_tbl18_2_3 as T2


def body_vi():
    b = []

    # ---- printed p.524: continuation of the §18.4.1 flameproof discussion,
    # 'Siting/obstructions', Table 18.2, 'Weatherproofing' starts here.
    b.append(h4("Vị trí/vật cản", "Siting/obstructions"))
    b.append(note("<b>Tiếp nối §18.4.1.</b> Phần thảo luận về vỏ chống cháy "
                  "được mở đầu ở trang in 520 (§18.4.1, 'Thiết bị đầu vào') "
                  "tiếp tục tại đây, trên trang in 524, bằng nội dung về vị trí "
                  "lắp đặt và vật cản. Không có câu nào bị ngắt qua ranh giới "
                  "giữa hai mô-đun."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'Siting/obstructions'.</b> Tiêu "
                  "đề phụ được in không có dấu cách sau dấu gạch chéo; bản dịch "
                  "giữ lối viết dính đó."))
    b.append(p("Việc bố trí vị trí các vỏ chống cháy đặc biệt quan trọng xét "
               "từ góc độ hoạt động của các đường dẫn ngọn lửa (flamepath) "
               "trong trường hợp có sự cháy bên trong. Các thí nghiệm đã chỉ ra "
               "rằng nếu một vật cản bên ngoài được đặt rất gần một đường dẫn "
               "ngọn lửa, nó sẽ làm nhiễu loạn hình dạng ngọn lửa và, trong "
               "những trường hợp cực đoan, có thể gây truyền ngọn lửa ra môi "
               "trường bên ngoài. Để tránh điều này, cần bảo đảm không có vật "
               "cản nào ở gần các đường dẫn ngọn lửa sau khi lắp đặt (ví dụ, giá "
               "đỡ kim loại, các vỏ khác, máng cáp, v.v.). Khoảng cách tối thiểu "
               "mà các vật cản đó phải giữ làm khoảng cách với mép ngoài của "
               "đường dẫn ngọn lửa (bao gồm cả phần phẳng của mối nối dạng chờm "
               "/ spigot) được cho trong Bảng 18.2 và cần cẩn thận đạt được các "
               "khoảng cách này trong mọi trường hợp."))
    b.append(table(T2.HEAD182_VI, T2.ROWS182_VI, T2.CAPTION182_VI))
    b.append(note(T2.NOTE182_VI))
    b.append(note("<b>Đặc điểm của nguyên bản: dòng nguồn của Bảng 18.2.</b> "
                  "Dòng ghi nguồn là '(from BS/EN 50018)' với dấu gạch chéo, "
                  "không phải dấu gạch nối, và không có dấu chấm kết thúc; "
                  "được giữ nguyên trong ghi chú của bảng."))
    b.append(p("Không cần tính đến bất kỳ vật cản nào tạo thành một phần của "
               "bản thân vỏ, vì những vật này đã được xem xét trong quá trình "
               "thử nghiệm liên quan đến chứng nhận hoặc phê duyệt."))
    b.append(h4("Chống thấm thời tiết", "Weatherproofing"))
    b.append(p("Theo bản chất của chúng, các đường dẫn ngọn lửa không thể có "
               "gioăng bên trong, do đó mọi biện pháp chống thấm thời tiết đều "
               "cần được bố trí bên ngoài đường dẫn ngọn lửa. Trong trường hợp "
               "mối nối dạng chờm, việc lắp gioăng bên ngoài đường dẫn ngọn lửa, "
               "ở phần phẳng của mối nối, thường đã được tính đến và nằm trong "
               "phạm vi chứng nhận hoặc phê duyệt của vỏ. Đối với các mối nối "
               "mặt bích phẳng, v.v., tuy nhiên, việc bảo đảm chống thấm thời "
               "tiết không dễ dàng như vậy, và mặc dù đôi khi người ta đạt được "
               "điều này bằng cách dùng một vòng ‘o’ trong một rãnh lõm bên "
               "ngoài mối nối nhưng ngay trong chính mặt bích, cách này không "
               "được ưa chuộng vì nó đòi hỏi phải cẩn thận đáng kể khi đóng mối "
               "nối, bởi nếu vòng không được đặt đúng chỗ nó có thể làm tăng "
               "khe hở cuối cùng trong đường dẫn ngọn lửa. Vì lý do này, hầu hết "
               "các vỏ mặt bích hiện có"))
    b.append(note("<b>Đặc điểm của nguyên bản: '‘o’ ring'.</b> Bản in dùng một "
                  "chữ 'o' tròn nhỏ đặt trong dấu ngoặc kép kiểu cong; lớp OCR "
                  "đọc nhầm thành chữ số không. Giữ nguyên như in."))
    b.append(note("<b>Tiếp nối giữa các trang in 524–525.</b> Câu về chống "
                  "thấm thời tiết kết thúc bằng '…hầu hết các vỏ mặt bích hiện "
                  "có' ở trang 524 và tiếp tục bằng 'không được thiết kế có "
                  "biện pháp chống thấm thời tiết chủ ý…' ở trang 525; không "
                  "mất đoạn văn bản nào."))

    # ---- printed p.525: continuation, grease paragraph and list, taping,
    # 'IIC enclosures'.
    b.append(p("không được thiết kế có biện pháp chống thấm thời tiết chủ ý, "
               "và cần áp dụng biện pháp này tại hiện trường khi cần thiết. Có "
               "hai cách để làm điều này."))
    b.append(p("Việc bôi mỡ lên các bề mặt mặt bích trước khi đóng mối nối có "
               "thể tạo ra sự chống thấm thời tiết cần thiết một cách khá dễ "
               "dàng, nhưng những loại mỡ như vậy có thể ảnh hưởng bất lợi đến "
               "tính chất chống cháy bằng cách ngăn không cho mối nối đóng kín "
               "hoàn toàn, dẫn đến các khe hở lớn hơn mà ngọn lửa có thể đi qua. "
               "Vì vậy, bất kỳ loại mỡ nào được dùng cũng phải chảy tương đối "
               "tự do để bảo đảm điều này không xảy ra. Sự chảy tự do kiểu này "
               "lại trái với độ bền lâu của lớp chống thấm thời tiết đã tạo ra, "
               "vì mỡ sẽ di chuyển dần theo thời gian. Cần có một sự thỏa hiệp: "
               "chấp nhận một loại mỡ đủ lỏng để không ảnh hưởng bất lợi đến "
               "kích thước đường dẫn ngọn lửa, nhưng lại đủ đặc để không di "
               "chuyển quá nhanh. Điều này đã dẫn đến việc chấp nhận một số "
               "loại mỡ là phù hợp và những loại hiện được dùng chủ yếu là:"))
    b.append(p("Bất kỳ loại mỡ dầu mỏ nhẹ nào<br>"
               "Bất kỳ loại mỡ silicon nào<br>"
               "Hylomar (Marston Lubricants)<br>"
               "Moly-Paul (hợp chất chống kẹt – K. S. Paul)<br>"
               "Kopr Cote (Jet Lube)<br>"
               "Coppergrease (Chemodex Products)<br>"
               "Hợp chất nối TS-6 (Vecom)<br>"
               "Hợp chất Ensis 356 (Shell)"))
    b.append(note("<b>Đặc điểm của nguyên bản: danh sách các loại mỡ.</b> Tám "
                  "mục được in dạng liệt kê không đánh số, không có dấu đầu dòng "
                  "và được lùi vào bên trong, không có tiêu đề hay ghi chú. "
                  "‘Any silicon grease’ viết là 'silicon' chứ không phải "
                  "'silicone'; 'Moly-Paul' dùng dấu gạch ngang dài trước "
                  "'K. S. Paul', còn 'TS-6' dùng dấu gạch nối thường. Tất cả "
                  "được giữ nguyên."))
    b.append(p("Nhiều trong số các loại mỡ và hợp chất này, đặc biệt là những "
               "loại có tên thương mại được xác định bằng tên nhà sản xuất "
               "trong ngoặc đơn, đã được thử nghiệm để chứng minh tính phù hợp. "
               "Tuy nhiên, việc dùng mỡ sẽ cần kiểm tra định kỳ cụ thể để bảo "
               "đảm không xảy ra sự di chuyển, nếu việc chống thấm thời tiết là "
               "cần thiết cho vận hành — vì nó cũng sẽ cần thiết cho mục đích "
               "chống cháy."))
    b.append(p("Một kỹ thuật khác, lâu đời hơn, là quấn băng keo quanh các mặt "
               "bích bằng một loại băng không đông đặc phù hợp như băng Denso. "
               "Vấn đề ở đây là khi làm như vậy người ta đang đưa một vật cản "
               "vào mép ngoài của đường dẫn ngọn lửa và điều này, như đã nêu ở "
               "trên, có thể gây ra vấn đề. Tuy nhiên, thí nghiệm đã cho thấy "
               "việc quấn băng là chấp nhận được trong một số trường hợp với "
               "loại băng phù hợp, miễn là băng chỉ gồm một lớp với độ chồng lên "
               "nhau tối thiểu khoảng 2.5 mm để tránh phun tia tại chỗ nối băng "
               "và băng được quấn đều. Trong những trường hợp đó, các tình huống "
               "sau đây là chấp nhận được, vì dù việc quấn băng làm giảm hệ số "
               "an toàn của khe hở chống truyền ngọn lửa, vẫn còn tồn tại một hệ "
               "số an toàn nhất định và do đó hành động quấn băng như mô tả ở "
               "trên nhìn chung là chấp nhận được, miễn là không có yếu tố đặc "
               "biệt nào và các giới hạn sau được áp dụng cho mọi hoạt động "
               "quấn băng:"))
    b.append(note("<b>Đặc điểm của nguyên bản: từ bị thiếu.</b> Bản in viết "
                  "'an obstruction is being introduced the outer edge of the "
                  "flamepath' — chữ 'at' bị thiếu trước 'the outer edge'. Không "
                  "sửa thầm lặng; bản dịch tiếng Việt theo ý nghĩa đúng. Cụm "
                  "'around 2.5 mm' cũng giữ dấu cách trước 'mm' như in."))
    b.append(h4("Vỏ IIC", "IIC enclosures"))
    b.append(p("Không được quấn băng trong bất kỳ trường hợp nào, vì việc quấn "
               "băng theo cách quy định đã được chứng minh là tạo ra tình huống "
               "có thể xảy ra truyền ngọn lửa."))

    # ---- printed p.526: IIB/IIA enclosures, mixed standards, BS 2298/4683,
    # continuation of §18.4.1 into printed p.527.
    b.append(h4("Vỏ IIB", "IIB enclosures"))
    b.append(p("Việc quấn băng như mô tả ở trên là chấp nhận được, miễn là khe "
               "hở tối đa thiết kế của vỏ nhỏ hơn 0.1 mm. (Đây là khoảng một nửa "
               "khe hở tối đa cho phép đối với vỏ IIB – xem Chương 10)."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'design maximum design gap'.</b> "
                  "Chữ 'design' xuất hiện hai lần trong bản in; dấu gạch ngang "
                  "dài trước 'see Chapter 10' và dấu cách trong '0.1 mm' cũng "
                  "như in. Bản dịch tiếng Việt theo ý nghĩa đúng."))
    b.append(h4("Vỏ IIA", "IIA enclosures"))
    b.append(p("Tất cả các vỏ dùng trong các khu vực liên quan đến nhóm phụ IIA, "
               "kể cả những vỏ được chứng nhận dùng trong các nhóm phụ IIB và "
               "IIC, đều có thể quấn băng như mô tả ở trên. Vỏ IIC dùng trong "
               "các khu vực mà rủi ro liên quan đến nhóm phụ IIB cũng chấp nhận "
               "được trong những trường hợp này."))
    b.append(h4("Thiết bị theo các tiêu chuẩn hỗn hợp",
                "Apparatus to mixed standards"))
    b.append(p("Tại Vương quốc Anh, việc sử dụng vỏ chống cháy đã có lịch sử "
               "lâu đời và thiết bị theo bốn Tiêu chuẩn vẫn còn sẵn có "
               "(BS 2298⁸, BS 4683, Phần 2⁹, BS 5501, Phần 5¹⁰ và BS/EN "
               "50018¹⁴). Mặc dù các yêu cầu của BS 5501 Phần 5 và BS/EN 50018 "
               "không khác nhau nhiều về nguyên tắc, vẫn có một số điểm khác "
               "biệt và, trong trường hợp các tiêu chuẩn cũ hơn, sự khác biệt "
               "còn lớn hơn nữa. Những điểm khác biệt cơ bản liên quan đến lắp "
               "đặt như sau:"))
    b.append(note("<b>Đặc điểm của nguyên bản: chỉ số trên của các tiêu "
                  "chuẩn.</b> 'BS 2298⁸', 'Phần 2⁹', 'Phần 5¹⁰' và '50018¹⁴' "
                  "mang số tham chiếu dạng chỉ số trên như in; cụm 'basic "
                  "principal differences' dùng 'principal' chứ không phải "
                  "'principle'."))
    b.append(h4("BS 2298⁹", "BS 2298⁹"))
    b.append(note("<b>Đặc điểm của nguyên bản: số tham chiếu không nhất "
                  "quán.</b> Tiêu đề phụ in 'BS 2298⁹', trong khi đoạn văn ở "
                  "trên trích 'BS 2298⁸'; cả hai được giữ nguyên."))
    b.append(p("Tiêu chuẩn này không cho phép đầu vào ‘trực tiếp’ và do đó các "
               "đầu kết thúc cáp/dây dẫn luôn được thực hiện trong các hộp đầu "
               "cuối. Vì vậy, việc kết thúc trong các vỏ có tiếp điểm thường "
               "phát tia lửa hoặc bề mặt nóng không xảy ra và không phải được "
               "tính đến. Trong các sửa đổi về sau, Tiêu chuẩn này đã cho phép "
               "các đầu vào ren (một thủ tục không được phép trong thiết bị "
               "thời kỳ đầu, vốn yêu cầu một đầu vào đặc biệt với đường dẫn "
               "ngọn lửa hình trụ). Chiều dài của ren lớn hơn đáng kể so với "
               "trường hợp thiết bị hiện đại, có nghĩa là các đầu nối thông "
               "thường dùng cho các Tiêu chuẩn hiện hành không được chấp nhận. "
               "Một sự so sánh được cho trong Bảng 18.3. Ngoài ra, không có "
               "phân loại nhiệt độ nào được nêu trong tài liệu chứng nhận hoặc "
               "phê duyệt cho các vỏ này, do đó việc lắp đặt cần xem xét nhiệt "
               "độ bề mặt tối đa."))
    b.append(note("<b>Đặc điểm của nguyên bản: dấu phẩy lạc.</b> Các cụm 'did, "
                  "permit threaded entries' và 'The length of threads was, "
                  "considerably greater' giữ dấu phẩy đúng như in."))
    b.append(h4("BS 4683 Phần 3⁹", "BS 4683 Part 3⁹"))
    b.append(note("<b>Đặc điểm của nguyên bản: số phần không nhất quán.</b> "
                  "Tiêu đề phụ viết 'BS 4683 Part 3⁹', còn đoạn văn ở trên "
                  "trích 'BS 4683, Part 2⁹'; cả hai được giữ nguyên."))
    b.append(p("Tiêu chuẩn này chấp nhận đầu vào trực tiếp và do đó các yêu "
               "cầu nêu trong Bảng 18.1 được áp dụng. Ngoài ra, các yêu cầu về "
               "chiều dài ăn ren đối với đầu nối cáp và ống dẫn khác với những "
               "yêu cầu hiện hành và các đầu nối hiện nay có thể không phù hợp. "
               "Một sự so sánh các yêu cầu được cho trong Bảng 18.3."))
    b.append(p("Mặc dù thiết bị chống cháy theo các Tiêu chuẩn cũ vẫn được "
               "chấp nhận trong nhiều trường hợp, cần nhớ rằng chúng chỉ có ở "
               "Vương quốc Anh và chỉ thiết bị theo BS 5501 Phần 5¹⁰ và BS/EN "
               "50018¹⁴ là"))

    # ---- printed p.527: Table 18.3 with its parenthetical and three Notes,
    # then the continuation of §18.4.1 and 'Special requirements'.
    b.append(table(T2.HEAD183_VI, T2.ROWS183_VI, T2.CAPTION183_VI))
    b.append(note(T2.NOTE183_VI))
    b.append(note("<b>Đặc điểm của nguyên bản trong Bảng 18.3.</b> Nhãn cột in "
                  "là 'BS 229' (không phải 'BS 2298'), và phần đầu bảng hứa "
                  "'Notes 1, 2, 3 and 4' dù chỉ có ba ghi chú được in. Cả hai "
                  "được giữ trong bảng và ghi chú của bảng."))
    b.append(p("được chấp nhận ở châu Âu. Tình hình này cũng chỉ là tạm thời, "
               "vì khi Chỉ thị mới nhất 94/9/EC¹² có hiệu lực, việc đưa các "
               "thiết bị đó ra thị trường sẽ không còn hợp pháp. Vì lý do này, "
               "nên chọn thiết bị theo BS 5501, Phần 5 hoặc BS/EN 50018 cho "
               "tất cả các lắp đặt mới."))
    b.append(note("<b>Tiếp nối giữa các trang in 526–527.</b> Câu '…và BS/EN "
                  "50018¹⁴ là' ở trang 526 tiếp tục bằng 'được chấp nhận ở châu "
                  "Âu.' ở trang 527. Chỉ số trên ¹² của 'Directive 94/9/EC¹²' "
                  "như in; câu cuối 'BS 5501, Phần 5 hoặc BS/EN 50018' không "
                  "có chỉ số trên."))
    b.append(h4("Yêu cầu đặc biệt", "Special requirements"))
    b.append(p("Gần đây, việc tạo ra hệ dẫn tốc độ thay đổi bằng cách dùng biến "
               "tần (invertor) để cung cấp các tần số khác nhau cho máy quay nhằm"))

    # ---- printed p.528: continuation, BS/EN 60079², heading 18.4.2,
    # 'Enclosure integrity' starts here.
    b.append(note("<b>Tiếp nối giữa các trang in 527–528.</b> Cụm '…cho máy "
                  "quay nhằm' ở trang 527 tiếp tục bằng 'thay đổi tốc độ của "
                  "chúng.' ở trang 528."))
    b.append(p("thay đổi tốc độ của chúng. Việc dùng biến tần với dạng sóng "
               "không lý tưởng hơn và các ảnh hưởng của tần số đến hiệu suất "
               "của máy kết hợp lại tạo ra tình huống mà công suất tiêu thụ "
               "trong máy có thể vượt quá mức sẽ xảy ra nếu máy được cấp từ "
               "nguồn lưới thông thường. Tình huống lý tưởng là phân loại "
               "nhiệt độ bề mặt của máy khi được cấp từ đúng biến tần dự kiến, "
               "từ đó đưa ra một phân loại nhiệt độ được chứng nhận áp dụng cho "
               "sử dụng tốc độ thay đổi. Tuy nhiên, điều này không phải lúc nào "
               "cũng khả thi và có thể rất hạn chế trong áp dụng."))
    b.append(p("Vấn đề này đã được giải quyết trong bản thảo BS/EN 60079² và "
               "người ta đã tận dụng thực tế là, đối với thiết bị chống cháy, "
               "chỉ bề mặt ngoài của vỏ có liên quan khi xét đến phân loại "
               "nhiệt độ bề mặt. Theo đó, người ta lưu ý rằng nếu nhiệt độ "
               "cuộn dây bên trong có thể được giám sát bằng các cảm biến nhiệt "
               "nhúng, máy có thể được ngắt nếu nhiệt độ của nó tăng đến mức "
               "có khả năng làm vượt quá phân loại nhiệt độ bề mặt của máy, "
               "được quy định ở tần số lưới thông thường. Vì vậy, có thể chấp "
               "nhận sử dụng các máy quay được phân loại nhiệt độ bề mặt ở tần "
               "số lưới thông thường trong các lắp đặt tốc độ thay đổi, miễn "
               "là chúng được trang bị các cảm biến nhiệt đó và có hệ thống "
               "điều khiển ngắt máy nếu nhiệt độ bên trong tăng đến mức có thể "
               "làm nhiệt độ bề mặt ngoài tăng lên mức không chấp nhận được. "
               "Cần lưu ý rằng cách tiếp cận này chỉ áp dụng cho các thành phần "
               "chống cháy của máy và nếu, ví dụ, máy có một hộp đầu cuối an "
               "toàn tăng cường ‘e’ (một sự kết hợp thường gặp), thì hộp đó "
               "phải được xử lý như đối với các thiết bị an toàn tăng cường "
               "khác, vì xung điện áp cũng là đặc điểm của nhiều biến tần và "
               "những xung này không được làm hư hỏng lớp cách điện của hộp "
               "đầu cuối cũng như không gây nóng lên bên trong hộp do sự hiện "
               "diện của chúng."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'invertors' và 'BS/EN 60079²'.</b> "
                  "'invertors' được viết với 'or' (không phải 'inverters') ở cả "
                  "hai lần xuất hiện, và chữ '2' trong 'BS/EN 60079²' là số "
                  "tham chiếu dạng chỉ số trên. Cả hai được giữ như in."))
    b.append(h4("18.4.2 Thiết bị an toàn tăng cường ‘e’",
                "18.4.2 Increased safety apparatus ‘e’"))
    b.append(p("Việc lắp đặt và bảo trì thiết bị an toàn tăng cường hiện được "
               "đề cập trong BS 5345, Phần 6¹ nhưng Quy tắc thực hành này sẽ "
               "sớm được thay thế bằng BS/EN 60079. Vì khái niệm bảo vệ này "
               "phụ thuộc vào việc thiết bị hoạt động đúng như thiết kế và "
               "không có lỗi, việc lắp đặt và vận hành của nó chịu các hạn chế "
               "đặc biệt, nhất là trong trường hợp máy quay."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'BS 5345, Part 6¹'.</b> Chữ '1' "
                  "là số tham chiếu dạng chỉ số trên, còn 'BS/EN 60079' ở câu "
                  "sau không có chỉ số trên; cả hai như in."))
    b.append(h4("Tính nguyên vẹn của vỏ", "Enclosure integrity"))
    b.append(p("Loại bảo vệ này phụ thuộc rất nhiều vào tính nguyên vẹn của vỏ "
               "đủ phù hợp với môi trường nơi nó được lắp đặt, vì nếu hơi ẩm, "
               "chất rắn hoặc dung môi xâm nhập, ví dụ, chúng có thể làm hư "
               "hỏng hoặc vượt qua (by-pass) lớp cách điện và gây phát tia lửa "
               "cháy được hoặc làm bề mặt nóng hơn mức dự kiến trong chứng "
               "nhận/phê duyệt. Do đó, cần hết sức cẩn thận khi lắp đặt để bảo "
               "đảm trong các trường hợp thông thường vị trí lắp đặt không "
               "khắc nghiệt hơn một nơi chỉ chịu ảnh hưởng của môi trường "
               "bình thường. Những nơi mà"))
    b.append(note("<b>Tiếp nối giữa các trang in 528–529.</b> Cụm '…môi trường "
                  "bình thường. Những nơi mà' ở trang 528 tiếp tục bằng 'có thể "
                  "cần tưới rửa bằng vòi…' ở trang 529."))

    # ---- printed p.529: continuation, IP ratings, 'Termination',
    # 'Rotating machines' and the seam with module E.
    b.append(p("có thể cần tưới rửa bằng vòi, nơi dung môi hoặc hơi ẩm có thể "
               "rơi vào vỏ (loại sau khắc nghiệt hơn trường hợp trời mưa) hoặc "
               "nơi có thể xảy ra sự tích tụ chất rắn như bụi, thì nên tránh, "
               "trừ khi vỏ của thiết bị có mức bảo vệ phù hợp – cao hơn IP54. "
               "Trong bối cảnh này, một số thiết bị an toàn tăng cường có vỏ "
               "với mức bảo vệ thấp hơn IP54 (hoặc IP44 đối với dây dẫn được "
               "cách điện hoàn toàn). Những thiết bị đó được nhận diện bằng "
               "ký hiệu đặc biệt. Điển hình của loại thiết bị này là các máy "
               "quay an toàn tăng cường dùng trong nhà ở môi trường sạch. Khi "
               "sử dụng những máy này, môi trường phải được giám sát cẩn thận "
               "để bảo đảm nó luôn sạch và không có sự tích tụ các chất như bụi "
               "tại vị trí lắp đặt."))
    b.append(note("<b>Đặc điểm của nguyên bản: dấu gạch ngang dài và các cấp "
                  "IP.</b> 'appropriate – higher than IP54' dùng dấu gạch ngang "
                  "dài; các cấp bảo vệ là 'IP54' và 'IP44' ('IPM' trong lớp OCR "
                  "là lỗi đọc sai). Tất cả như in."))
    b.append(p("Cũng quan trọng là phải bảo đảm các thiết bị đầu vào duy trì "
               "tính nguyên vẹn của vỏ, và vì mục đích này, đầu nối cáp và đầu "
               "vào ống dẫn thường được lắp một vòng đệm bằng nhựa hoặc "
               "elastomer để duy trì cấp bảo vệ của vỏ. Chỉ riêng ren thường "
               "cũng đáp ứng được yêu cầu này nếu nó tuân theo lời khuyên nêu "
               "trong Chương 17, nhưng vì ở đây không có vấn đề như có thể xảy "
               "ra với vòng đệm làm giảm chiều dài ăn ren trong vỏ chống cháy, "
               "việc dùng vòng đệm có lẽ là cách dễ nhất để đạt được tính "
               "nguyên vẹn của vỏ và không đòi hỏi phải theo dõi chặt chẽ chiều "
               "dài ăn ren."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'require' và 'thread "
                  "engagement'.</b> Bản in viết 'does not require the careful "
                  "monitoring of thread engagement'; lớp OCR đọc nhầm thành "
                  "'quire' và 'had engagement'. Giữ nguyên như in."))
    b.append(h4("Kết thúc dây dẫn", "Termination"))
    b.append(p("Việc kết thúc dây dẫn cũng quan trọng vì, trong trường hợp an "
               "toàn tăng cường, các đầu kết thúc phải về cơ bản không phát "
               "tia lửa. Cần bảo đảm dây dẫn được kết thúc đúng cách và, đặc "
               "biệt, không được kết thúc nhiều hơn một dây dẫn trong một cọc "
               "đấu không được thiết kế để kết thúc nhiều hơn một dây. Hầu hết "
               "các cọc đấu được dùng chỉ nhằm kết thúc một dây dẫn, do đó cách "
               "hiệu quả là chỉ thiết kế cho một dây dẫn được kết thúc ở một "
               "cọc, và coi các đầu kết thúc nhiều dây là bất thường, cần xem "
               "xét đặc biệt."))
    b.append(h4("Máy quay", "Rotating machines"))
    b.append(p("Như đã nêu trước đó (xem Chương 12), máy quay cần được chú ý "
               "đặc biệt để bảo đảm chúng không vượt quá phân loại nhiệt độ bề "
               "mặt hoặc nhiệt độ vận hành an toàn tối đa của lớp cách điện "
               "stato trong lúc khởi động hoặc trong các tình huống như kẹt "
               "rô-to, có thể xảy ra nếu thiết bị mà chúng dẫn động bị kẹt. Bộ "
               "phận nóng nhất của máy an toàn tăng cường thường (mặc dù không "
               "phải lúc nào) là rô-to, đạt nhiệt độ cao hơn stato (những máy "
               "này được gọi là máy nhạy rô-to). Trong một số trường hợp bất "
               "thường, điều này có thể không đúng và máy trong trường hợp đó "
               "được gọi là máy nhạy stato. Tuy nhiên, những máy như vậy là "
               "hiếm. Ngoài ra, hiệu năng của máy an toàn tăng cường kém hơn so "
               "với các máy công nghiệp tương đương vì"))
    b.append(note("<b>Đặc điểm của nguyên bản và ranh giới mô-đun.</b> 'siezes' "
                  "được in với chữ 'z' (không phải 'seizes'), và các cụm 'rotor "
                  "sensitive machines' / 'stator sensitive machine' không có "
                  "dấu gạch nối. Đoạn văn tiếp tục ở trang in 530 (thuộc "
                  "mô-đun E), bắt đầu bằng 'constructional requirements…'."))
    return "".join(b)


def body_en():
    b = []

    # ---- printed p.524: continuation of the §18.4.1 flameproof discussion,
    # 'Siting/obstructions', Table 18.2, 'Weatherproofing' starts here.
    b.append(h4("Siting/obstructions", "Siting/obstructions"))
    b.append(note("<b>Continuation of §18.4.1.</b> The flameproof-enclosure "
                  "discussion opened on printed p.520 (§18.4.1, 'Entry devices') "
                  "continues here, on printed p.524, with siting and "
                  "obstructions. No sentence is split across this boundary."))
    b.append(note("<b>Source quirk: 'Siting/obstructions'.</b> The subheading "
                  "is printed with no space after the slash; it is reproduced "
                  "as printed."))
    b.append(p("The siting of flameproof enclosures is especially important "
               "from the point of view of the performance of the flamepaths in "
               "the case of an internal ignition. Experiments have shown that "
               "if an external obstruction is placed in close proximity to a "
               "flamepath it disturbs the flame profile and can cause flame "
               "transmission into the external atmosphere in extreme "
               "circumstances. To avoid this it is necessary to ensure that no "
               "obstructions are in the proximity of flamepaths after "
               "installation (e.g., metal supports, other enclosures, cable "
               "trays, etc.). The minimum distances which such obstructions "
               "must achieve as separation from the outer flamepath edge "
               "(including the plane part of spigot joints) is given in Table "
               "18.2 and care should be taken to achieve these in all cases."))
    b.append(table(T2.HEAD182_EN, T2.ROWS182_EN, T2.CAPTION182_EN))
    b.append(note(T2.NOTE182_EN))
    b.append(note("<b>Source quirk: the source line of Table 18.2.</b> It reads "
                  "'(from BS/EN 50018)' with a slash, not a hyphen, and no "
                  "final full stop; it is kept in the table note."))
    b.append(p("It is not necessary to take account of any obstructions which "
               "form a part of the enclosure itself as these will already have "
               "been considered in the testing process associated with "
               "certification or approval."))
    b.append(h4("Weatherproofing", "Weatherproofing"))
    b.append(p("By their very nature, flamepaths cannot have gaskets within "
               "them and thus any weatherproofing needs to be outside the "
               "flamepath. In the case of spigot joints the fitting of gaskets "
               "outside the flamepath in the plane part of the joint is usually "
               "provided for and covered by enclosure certification or "
               "approval. For plane flanged joints, etc., however, it is not so "
               "easy to ensure weatherproofing and, although this is sometimes "
               "achieved by the use of an ‘o’ ring in a recess outside the joint "
               "but in the flange itself, this is not a popular approach as it "
               "requires considerable care in closing the joint because if the "
               "ring is not correctly seated it can cause the final gap in the "
               "flamepath to be enlarged. Because of this most available "
               "flanged enclosures"))
    b.append(note("<b>Source quirk: '‘o’ ring'.</b> The print has a small round "
                  "'o' inside curly quotation marks; the OCR misread it as the "
                  "digit zero. Kept as printed."))
    b.append(note("<b>Continuation across printed pp. 524–525.</b> The "
                  "weatherproofing sentence ends '…most available flanged "
                  "enclosures' on p.524 and continues with 'have no deliberate "
                  "weatherproofing by design…' on p.525; no text is lost."))

    # ---- printed p.525: continuation, grease paragraph and list, taping,
    # 'IIC enclosures'.
    b.append(p("have no deliberate weatherproofing by design and it is "
               "necessary to apply this on site where necessary. There are two "
               "ways to do this."))
    b.append(p("Applying grease to the faces of the flanges prior to closing "
               "the joint can produce the necessary weatherproofing with "
               "relative ease but such greases can adversely affect the "
               "flameproof properties by preventing full closure of the joint, "
               "resulting in enlarged gaps through which flame could pass. "
               "Thus any grease used must flow relatively freely to ensure "
               "this does not happen. Free flow of this type is contrary to the "
               "longevity of the weatherproofing provided as the grease will "
               "migrate over time. A compromise is necessary to accept a grease "
               "which is fluid enough not to adversely affect the flamepath "
               "dimensions and yet viscous enough not to migrate at too high a "
               "rate. This has led to the acceptance of certain greases as "
               "suitable and the principal ones currently used are:"))
    b.append(p("Any light petroleum grease<br>"
               "Any silicon grease<br>"
               "Hylomar (Marston Lubricants)<br>"
               "Moly-Paul (Anti-seize compound – K. S. Paul)<br>"
               "Kopr Cote (Jet Lube)<br>"
               "Coppergrease (Chemodex Products)<br>"
               "TS-6 Plastic Jointing Compound (Vecom)<br>"
               "Ensis Compound 356 (Shell)"))
    b.append(note("<b>Source quirks in the grease list.</b> The eight items are "
                  "unnumbered and indented in print, with no heading or "
                  "bullets. 'Any silicon grease' says 'silicon', not "
                  "'silicone'; 'Moly-Paul' uses an en dash before 'K. S. Paul', "
                  "while 'TS-6' uses a plain hyphen. All spellings are as "
                  "printed."))
    b.append(p("Many of these greases and compounds particularly those with "
               "trade names identified by a manufacturers name in brackets, "
               "have been tested to demonstrate their suitability. However, "
               "the use of greases will require specific regular inspection to "
               "ensure migration has not occurred if the weatherproofing is "
               "necessary for operation, as it will be also for flameproof "
               "purposes."))
    b.append(p("A further, and older, technique is to tape the flanges with a "
               "suitable non-setting tape such as Denso tape. The problem here "
               "is that in doing this an obstruction is being introduced the "
               "outer edge of the flamepath and this can, as already mentioned, "
               "cause problems. Experimentation has, however, shown that it is "
               "acceptable to tape in certain circumstances with appropriate "
               "tape, provided that the tape consists of only one layer with "
               "around 2.5 mm minimum overlap to prevent jetting at the tape "
               "join and that this tape is evenly applied. In these circumstances "
               "the following situations are acceptable as, even though the "
               "taping decreases the safety factor of the gap against flame "
               "transmission, some safety factor still exists and thus the "
               "action of taping as described above is generally acceptable "
               "providing no special factors exist and the following "
               "limitations are applied to any taping activity:"))
    b.append(note("<b>Source quirk: missing word.</b> The print reads 'an "
                  "obstruction is being introduced the outer edge of the "
                  "flamepath' — the word 'at' is absent before 'the outer edge'. "
                  "It is not silently corrected; 'around 2.5 mm' also keeps its "
                  "space before 'mm'."))
    b.append(h4("IIC enclosures", "IIC enclosures"))
    b.append(p("No taping is permitted under any circumstances as taping "
               "applied as specified has been shown to produce a situation "
               "where flame transmission can occur."))

    # ---- printed p.526: IIB/IIA enclosures, mixed standards, BS 2298/4683,
    # continuation of §18.4.1 into printed p.527.
    b.append(h4("IIB enclosures", "IIB enclosures"))
    b.append(p("Taping as described above is acceptable provided the design "
               "maximum design gap of the enclosure is less than 0.1 mm. (This "
               "is approximately half of the maximum gap permitted for IIB "
               "enclosures – see Chapter 10)."))
    b.append(note("<b>Source quirk: 'design maximum design gap'.</b> 'design' "
                  "appears twice in the print; the en dash before 'see Chapter "
                  "10' and the space in '0.1 mm' are also as printed."))
    b.append(h4("IIA enclosures", "IIA enclosures"))
    b.append(p("All enclosures used in areas associated with sub-group IIA "
               "including those certified for use in sub-groups IIB and IIC may "
               "be taped as described above. IIC enclosures used in areas where "
               "the risk is associated with sub-group IIB are also acceptable "
               "in these circumstances."))
    b.append(h4("Apparatus to mixed standards",
                "Apparatus to mixed standards"))
    b.append(p("In the UK there is a long history of the use of flameproof "
               "enclosure, and apparatus to four Standards is still available "
               "(BS 2298⁸, BS 4683, Part 2⁹, BS 5501, Part 5¹⁰ and BS/EN "
               "50018¹⁴). While the requirements of BS 5501 Part 5 and BS/EN "
               "50018 do not vary greatly in principle there are some "
               "differences and, in the case of the older standards, the "
               "differences are even greater. The basic principal differences "
               "associated with installation are as follows:"))
    b.append(note("<b>Source quirks: standard superscripts.</b> 'BS 2298⁸', "
                  "'Part 2⁹', 'Part 5¹⁰' and '50018¹⁴' carry reference "
                  "superscripts as printed; 'basic principal differences' uses "
                  "'principal', not 'principle'."))
    b.append(h4("BS 2298⁹", "BS 2298⁹"))
    b.append(note("<b>Source quirk: inconsistent reference numerals.</b> The "
                  "subheading prints 'BS 2298⁹' although the prose above cites "
                  "'BS 2298⁸'; both are preserved."))
    b.append(p("This Standard did not permit ‘direct’ entry and so "
               "cable/conductor terminations were always made in terminal "
               "boxes. Thus termination in enclosures with normally sparking "
               "contacts or hot surfaces did not occur and did not have to be "
               "allowed for. In its later modifications the Standard did, "
               "permit threaded entries (a procedure not permitted in earlier "
               "apparatus which required a special entry with a cylindrical "
               "flamepath). The length of threads was, considerably greater "
               "than is the case with modern apparatus, which means that the "
               "normal glands used for current Standards are not acceptable. A "
               "comparison is given in Table 18.3. In addition, no temperature "
               "classification was given in certification or approval documents "
               "for these enclosures and so installation requires consideration "
               "of maximum surface temperatures."))
    b.append(note("<b>Source quirks: stray commas.</b> 'did, permit threaded "
                  "entries' and 'The length of threads was, considerably "
                  "greater' carry the commas exactly as printed."))
    b.append(h4("BS 4683 Part 3⁹", "BS 4683 Part 3⁹"))
    b.append(note("<b>Source quirk: inconsistent part number.</b> The "
                  "subheading reads 'BS 4683 Part 3⁹' while the prose cites "
                  "'BS 4683, Part 2⁹'; both are preserved."))
    b.append(p("This Standard did accept direct entry and so the requirements "
               "given in Table 18.1 apply. In addition, the requirements for "
               "thread engagement for glands and conduit differ from those "
               "currently used and current glands may not be suitable. A "
               "comparison of requirements is given in Table 18.3."))
    b.append(p("Although flameproof apparatus to the older Standards is still "
               "acceptable in many circumstances, it must be remembered that "
               "they are unique to the UK and only apparatus to BS 5501 Part 5¹⁰ "
               "and BS/EN 50018¹⁴ are"))

    # ---- printed p.527: Table 18.3 with its parenthetical and three Notes,
    # then the continuation of §18.4.1 and 'Special requirements'.
    b.append(table(T2.HEAD183_EN, T2.ROWS183_EN, T2.CAPTION183_EN))
    b.append(note(T2.NOTE183_EN))
    b.append(note("<b>Source quirks in Table 18.3.</b> The printed column label "
                  "is 'BS 229' (not 'BS 2298'), and the stub promises 'Notes 1, "
                  "2, 3 and 4' although only Notes 1–3 are printed. Both are "
                  "retained in the table and its note."))
    b.append(p("acceptable in Europe. This situation is also only temporary as "
               "when the latest Directive 94/9/EC¹² becomes effective it will "
               "not be legal to market such apparatus. For this reason it is "
               "recommended that for all new installations apparatus to BS 5501, "
               "Part 5 or BS/EN 50018 be chosen."))
    b.append(note("<b>Continuation across printed pp. 526–527.</b> The sentence "
                  "'…and BS/EN 50018¹⁴ are' on p.526 continues with 'acceptable "
                  "in Europe.' on p.527. The superscript ¹² on 'Directive "
                  "94/9/EC¹²' is as printed; the later sentence 'BS 5501, Part 5 "
                  "or BS/EN 50018' carries no superscripts."))
    b.append(h4("Special requirements", "Special requirements"))
    b.append(p("Recently it has become more and more common to produce "
               "variable speed drive using invertors to provide various "
               "frequencies to rotating machines in"))

    # ---- printed p.528: continuation, BS/EN 60079², heading 18.4.2,
    # 'Enclosure integrity' starts here.
    b.append(note("<b>Continuation across printed pp. 527–528.</b> '…to "
                  "rotating machines in' on p.527 continues with 'order to vary "
                  "their speed.' on p.528."))
    b.append(p("order to vary their speed. The use of invertors with their less "
               "ideal waveform and the effects of frequency on the efficiency "
               "of the machine combine to produce a situation where the power "
               "dissipation in the machine may exceed that which would occur if "
               "it were fed from normal mains supplies. The ideal situation is "
               "to have the machine surface temperature classified with its "
               "supplies from the intended invertor, thus giving a certified "
               "temperature classification applicable to variable speed use. "
               "This is not always possible, however, and can be very "
               "restrictive in application."))
    b.append(p("This problem has been addressed in the draft of BS/EN 60079² "
               "and advantage has been taken of the fact that only the "
               "enclosure outer surface is relevant where surface temperature "
               "classification is concerned in the case of flameproof "
               "apparatus. Accordingly it is noted that if the internal winding "
               "temperatures can be monitored by embedded thermal detectors the "
               "machine can be isolated if its temperature rises to a level "
               "which is likely to cause its surface temperature "
               "classification, specified at normal mains frequency, to be "
               "exceeded. It is, therefore, acceptable to utilize rotating "
               "machines that are surface temperature classified at normal "
               "mains frequency in variable speed installations, provided that "
               "they are fitted with such thermal detectors and have control "
               "systems which switch off the machine if internal temperature "
               "rises to a level which may cause the external surface "
               "temperature to rise unacceptably. It should be noted that the "
               "approach is only applicable to the flameproof elements of the "
               "machine and if, for example, it has an increased safety ‘e’ "
               "terminal box (a common combination) that must be dealt with as "
               "for other increased safety apparatus because voltage spikes "
               "are also a feature of many invertors and these must not damage "
               "the insulation of the terminal box nor cause heating within it "
               "due to their presence."))
    b.append(note("<b>Source quirks: 'invertors' and 'BS/EN 60079²'.</b> "
                  "'invertors' is spelled with 'or', not 'inverters', in both "
                  "occurrences, and the '2' in 'BS/EN 60079²' is a superscript "
                  "reference numeral. Both are kept as printed."))
    b.append(h4("18.4.2 Increased safety apparatus ‘e’",
                "18.4.2 Increased safety apparatus ‘e’"))
    b.append(p("The installation and maintenance of increased safety apparatus "
               "is currently dealt with in BS 5345, Part 6¹ but this Code of "
               "Practice will soon be replaced by BS/EN 60079. Because this "
               "protection concept relies on the operation of the apparatus as "
               "designed and the absence of faults, its installation and "
               "operation is subject to particular limitations particularly in "
               "the case of rotating machines."))
    b.append(note("<b>Source quirk: 'BS 5345, Part 6¹'.</b> The '1' is a "
                  "superscript reference numeral and the later 'BS/EN 60079' "
                  "carries none; both are as printed."))
    b.append(h4("Enclosure integrity", "Enclosure integrity"))
    b.append(p("This type of protection depends to a large degree on the "
               "integrity of its enclosure being sufficient for the environment "
               "in which it is installed as, if moisture, solids or solvents "
               "enter, for example, they could damage or by-pass insulation and "
               "cause incendive sparking or surfaces to become hotter than "
               "envisaged by the certification/approval. Thus great care should "
               "be taken in installation to ensure that in normal cases the "
               "location is not more onerous than one affected by the normal "
               "environment. Places where"))
    b.append(note("<b>Continuation across printed pp. 528–529.</b> '…normal "
                  "environment. Places where' on p.528 continues with 'hosing "
                  "down may be necessary…' on p.529."))

    # ---- printed p.529: continuation, IP ratings, 'Termination',
    # 'Rotating machines' and the seam with module E.
    b.append(p("hosing down may be necessary, where solvents or moisture can "
               "fall on the enclosure (the latter more onerously than would be "
               "the case in a rainstorm) or where a build-up of solids such as "
               "dust can occur, should be avoided unless the enclosure of the "
               "apparatus has a degree of protection appropriate – higher than "
               "IP54. In this context some increased safety apparatus has an "
               "enclosure of less protection than IP54 (or IP44 for wholly "
               "insulated conductors). Such apparatus is identified by special "
               "marking. Typical of such apparatus are increased safety "
               "rotating machines for use indoors in clean environments. Where "
               "these are used the environment must be carefully monitored to "
               "ensure that it remains clean and no build-up of such things as "
               "dust occur at the location."))
    b.append(note("<b>Source quirks: en dash and IP ratings.</b> 'appropriate – "
                  "higher than IP54' uses an en dash; the ratings are 'IP54' "
                  "and 'IP44' (the OCR's 'IPM' is a misread). All are as "
                  "printed."))
    b.append(p("It is also important to ensure that entry devices maintain the "
               "integrity of the enclosure and to this end cable glands and "
               "conduit entries will normally be fitted with a plastic or "
               "elastomeric washer to maintain the rating of the enclosure. A "
               "thread alone will often achieve this requirement if it complies "
               "with the advice given in Chapter 17 but, as there is no problem "
               "such as could occur with washers reducing thread engagement in "
               "flameproof enclosures, the use of a washer is probably the "
               "easiest way of achievement of enclosure integrity and does not "
               "require the careful monitoring of thread engagement."))
    b.append(note("<b>Source quirk: 'require' and 'thread engagement'.</b> The "
                  "print reads 'does not require the careful monitoring of "
                  "thread engagement'; the OCR misread these as 'quire' and "
                  "'had engagement'. Kept as printed."))
    b.append(h4("Termination", "Termination"))
    b.append(p("Termination is also important as terminations must, in the case "
               "of increased safety, be effectively non-sparking. It is "
               "essential to ensure that conductors are properly terminated "
               "and, in particular, that more than one conductor is not "
               "terminated in a terminal not intended to terminate more than "
               "one conductor. Most terminals used are only intended to "
               "terminate one conductor and thus the effective way to do this "
               "is to only design for one conductor to be terminated in one "
               "terminal, and to treat multi-conductor terminations as abnormal "
               "and needing special consideration."))
    b.append(h4("Rotating machines", "Rotating machines"))
    b.append(p("As previously stated (see Chapter 12) rotating machines need "
               "special attention to ensure that they do not exceed their "
               "surface temperature classification or the maximum safe "
               "operating temperature of their stator insulation during "
               "starting or in such situations as locked rotor conditions which "
               "may occur if the equipment which they drive siezes. The hottest "
               "part of an increased safety machine is normally (although not "
               "always) its rotor which reaches a higher temperature than its "
               "stator (these are called rotor sensitive machines). In a few "
               "unusual circumstances this may not be so and the machine in "
               "such circumstances is called a stator sensitive machine. Such "
               "machines are, however, unusual. In addition, the performance of "
               "increased safety machines is inferior to their industrial "
               "counterparts because"))
    b.append(note("<b>Source quirks and seam.</b> 'siezes' is printed with a "
                  "'z', not 'seizes', and 'rotor sensitive machines' / 'stator "
                  "sensitive machine' are unhyphenated. The paragraph continues "
                  "on printed p.530 (module E), beginning 'constructional "
                  "requirements…'."))
    return "".join(b)
