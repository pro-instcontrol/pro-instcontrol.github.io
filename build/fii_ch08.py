# -*- coding: utf-8 -*-
"""FII Unit 8 — Flapper-Nozzle System, bilingual EN/VI prose."""
from fii_common import h2, h3, h4, p, ul, fig, note

from fii_ch08_data import (PAGES_SRC, BYLINE, TITLE_EN, TITLE_VI, HI_EN, HI_VI,
                           note_terms, _source_note, _eqs)
import fiifig08 as F


CONSTRUCTION_EN = [
    "Nozzle diameter = 1/32 inch ≈ 0.8 mm",
    "Volume = 1 (inch)3 ≈ 16 cc",
    "Supply orifice diameter = 1/64 inch ≈ 0.4 mm (fixed side restriction)",
    "Value of K = 8000 psi/inch",
]
CONSTRUCTION_VI = [
    "Đường kính vòi phun = 1/32 inch ≈ 0,8 mm",
    "Thể tích = 1 (inch)3 ≈ 16 cc",
    "Đường kính lỗ cấp = 1/64 inch ≈ 0,4 mm (tiết lưu cố định)",
    "Giá trị K = 8000 psi/inch",
]

DRAWBACKS_EN = [
    "The bender does not have a very good repeatability and will tend to locate "
    "in a different position for the same input signal. This creep is cumulative "
    "and eventually exceeds the adjustment range of the calibration mechanism. "
    "An electronic feedback sensor can be combined with the piezo-ceramic bender "
    "to compensate for the creep temporarily, but the feedback circuit typically "
    "uses much of the power available from the input signal leaving little to "
    "energise the bender.",
    "The bender cannot balance against the force of the nozzle air, unless the "
    "nozzle is kept relatively small. Thus large nozzles must be traded for "
    "improved bender control.",
    "Plugging of small nozzle is the chief reason for I/P field failure.",
]
DRAWBACKS_VI = [
    "Bộ uốn không có độ lặp lại rất tốt và có xu hướng đứng ở vị trí khác cho "
    "cùng một tín hiệu đầu vào. Độ trôi này tích lũy và cuối cùng vượt quá dải "
    "chỉnh của cơ cấu hiệu chuẩn. Có thể kết hợp cảm biến phản hồi điện tử với "
    "bộ uốn áp điện để bù tạm thời độ trôi, nhưng mạch phản hồi thường dùng phần "
    "lớn công suất có được từ tín hiệu đầu vào, chỉ còn rất ít để cấp cho bộ uốn.",
    "Bộ uốn không thể cân bằng với lực của khí từ vòi phun trừ khi vòi phun được "
    "giữ tương đối nhỏ. Vì vậy phải đổi vòi phun lớn lấy khả năng điều khiển bộ "
    "uốn tốt hơn.",
    "Tắc vòi phun nhỏ là lý do chính gây hỏng I/P tại hiện trường.",
]


def body_vi():
    b = [h2("8 — " + TITLE_VI, "8 — " + TITLE_EN)]
    b.append(h3("Chương 8 — Hệ thống Vòi phun–Cánh van",
                "Chapter 8 — Flapper-Nozzle System"))
    b.append(p("<b>Mục tiêu học tập:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("8.1 Giới thiệu", "8.1 Introduction"))
    b.append(p("Vòi phun–cánh van là một trong những thiết bị quan trọng và đa "
               "dụng nhất. Nó được dùng như thiết bị đo dịch chuyển trong truyền "
               "áp suất chênh và như bộ chuyển đổi I–P. Nguyên lý cơ bản vẫn "
               "không đổi trong mọi ứng dụng: cánh van di chuyển tùy theo áp suất "
               "khí tới từ vòi phun."))

    b.append(h4("8.2 Ứng dụng như thiết bị đo dịch chuyển",
                "8.2 Application as a Displacement Measuring Device"))
    b.append(p("Hệ thống vòi phun–cánh van được dùng để đo các dịch chuyển nhỏ. "
               "Một chuyển động rất nhỏ của cánh van có thể gây ra thay đổi lớn "
               "ở áp suất đầu ra, vì vậy nó được xem như bộ chuyển dịch sang áp "
               "suất. Các bộ chuyển đổi này được thiết kế cho cả nguồn công suất "
               "thủy lực và khí nén. Hệ thống khí nén làm việc ở dải áp suất "
               "100 đến 200 kN/m²."))
    b.append(p("Hình 8.1 cho thấy hệ thống vòi phun–cánh van, trong đó "
               "P<sub>atmospheric</sub> là áp suất khí quyển; x<sub>i</sub> là "
               "độ dịch chuyển của cánh van; G<sub>u</sub> là lưu lượng khối đầu "
               "ra; G<sub>s</sub> là lưu lượng khối đầu vào; P<sub>s</sub>, "
               "T<sub>s</sub> là áp suất và nhiệt độ của khí cấp; P<sub>o</sub> "
               "là áp suất đầu ra. Áp suất đầu ra của buồng sau vòi phun được "
               "đo bằng cảm biến áp suất."))
    b.append(p("Hệ thống gồm một buồng thể tích nhỏ nối với nguồn áp suất không "
               "đổi ở một đầu và thông ra khí quyển qua vòi phun ở đầu kia. "
               "Cánh van giữ trước vòi phun dùng để điều chỉnh tốc độ khí thoát "
               "qua vòi phun. Khi cánh van ép chặt vào vòi phun, không có khí "
               "thoát ra và cuối cùng P<sub>o</sub> đạt bằng áp suất cấp "
               "P<sub>s</sub>. Khi cánh van ở quá xa, nó không còn tác động "
               "điều khiển lưu lượng và lưu lượng chỉ phụ thuộc kích thước cùng "
               "cấu hình hệ thống. Vì hệ thống được thiết kế để đo dịch chuyển, "
               "tiết lưu phía cấp và vòi phun được bố trí sao cho áp suất đầu ra "
               "không bao giờ giảm tới áp suất khí quyển, ngay cả khi cánh van "
               "được giữ rất xa."))
    b.append(fig(1, F.fig_f0801()))
    b.append(p("Đặc tính vòi phun–cánh van được cho trong Hình 8.2. Đặc tính "
               "cho thấy một thay đổi nhỏ về dịch chuyển tạo ra thay đổi lớn ở "
               "đầu ra. Việc ước lượng thông số từ các đường cong thực nghiệm "
               "được trình bày trong Hình 8.3 đến Hình 8.5."))
    b.append(fig(2, F.fig_f0802()))
    b.append(p("Gần điểm làm việc ta có thể dùng xấp xỉ tuyến tính:"))
    _eqs(b, 0)
    b.append(p("trong đó G<sub>s,0</sub> là giá trị của G<sub>s</sub> tại điểm "
               "làm việc cân bằng; p<sub>0,0</sub> là giá trị của p<sub>0</sub> "
               "tại điểm đó; p<sub>0,p</sub> là độ thay đổi nhỏ của p<sub>0</sub> "
               "so với p<sub>0,0</sub>; K<sub>sf</sub> là giá trị của "
               "dG<sub>s</sub>/dp<sub>0</sub> tại điểm làm việc."))
    b.append(p("Tương tự:"))
    _eqs(b, 1)
    b.append(p("trong đó G<sub>u,s</sub> là giá trị của G<sub>u</sub> tại điểm "
               "làm việc cân bằng và x<sub>i,p</sub> là độ lệch nhỏ từ điểm "
               "làm việc (x<sub>i,0</sub>). Do đó:"))
    _eqs(b, 2)
    b.append(fig(3, F.fig_f0803()))
    b.append(fig(4, F.fig_f0804()))
    b.append(fig(5, F.fig_f0805()))
    b.append(p("Ta đã biết: Khối lượng vào − Khối lượng ra = Khối lượng được "
               "tích lũy thêm. Hơn nữa, với định luật khí lý tưởng "
               "p<sub>0</sub>V = MpRT<sub>0</sub>. Do đó:"))
    _eqs(b, 3, 4)
    b.append(p("Giả thiết G<sub>s,0</sub> = G<sub>u,0</sub>, ta được:"))
    _eqs(b, 5)
    b.append(p("Đặt:"))
    _eqs(b, 6, 7)
    b.append(p("hay:"))
    _eqs(b, 8)
    b.append(p("hay:"))
    _eqs(b, 9)
    b.append(p("Như vậy vòi phun–cánh van là một hệ thống bậc nhất. Nó cũng là "
               "bộ chuyển đổi tác động ngược và là bộ khuếch đại khí nén tác "
               "động rất nhanh với độ phân giải tốt. Nó được dùng trong đo lường "
               "chính xác."))
    b.append(h4("Cấu tạo", "Construction"))
    b.append(ul(CONSTRUCTION_VI))
    b.append(p("Mạch tương đương điện của hệ thống vòi phun–cánh van được cho "
               "trong Hình 8.6. Ở đây R<sub>o</sub> là tiết lưu thay đổi, "
               "R<sub>i</sub> là tiết lưu cố định và C là dung lượng của hệ "
               "thống (thể tích). Nếu ống nối giữa áp suất cấp và buồng "
               "vòi phun–cánh van là ống mao dẫn, tiết lưu phía cấp có giá trị "
               "không đổi. Tuy nhiên, tiết lưu phía tải là biến đổi nếu không "
               "nối với ống mao dẫn. Hàm truyền của mạch điện là:"))
    b.append(fig(6, F.fig_f0806()))
    _eqs(b, 10)
    b.append(p("Nếu áp suất cấp V<sub>i</sub>, tiết lưu phía cấp R<sub>i</sub> "
               "và điện dung C của hệ thống không đổi, V<sub>o</sub> sẽ là "
               "hàm của R<sub>o</sub>."))

    b.append(h4("8.3 Độ nhạy tĩnh", "8.3 Static Sensitivity"))
    b.append(p("Vẽ lại hệ thống vòi phun–cánh van như Hình 8.7. Để tính độ "
               "nhạy tĩnh, dòng qua tiết lưu được giả thiết là không nén được. "
               "Dòng qua tiết lưu cố định là:"))
    b.append(fig(7, F.fig_f0807()))
    _eqs(b, 11)
    b.append(p("trong đó C<sub>d1</sub> là hệ số lưu lượng của tiết lưu cố định. "
               "Vì vòi phun xả khí ra khí quyển, dòng qua vòi phun là:"))
    _eqs(b, 12)
    b.append(p("trong đó C<sub>d2</sub> là hệ số lưu lượng của vòi phun và x là "
               "khoảng cách từ cánh van tới vòi phun. Giả thiết điều kiện liên "
               "tục dòng và C<sub>d1</sub> = C<sub>d2</sub> = C<sub>d</sub>, "
               "từ Eqs. (8.1) và (8.2) ta được:"))
    _eqs(b, 13)
    b.append(p("Các giả thiết để đưa tới Eqs. (8.1) và (8.2) là:"))
    b.append(ul([
        "Bỏ qua vận tốc tiến tới.",
        "Với x nhỏ, diện tích lối ra của vòi phun ra khí quyển được lấy là πdx².",
    ]))
    b.append(p("Đường đặc tính chuẩn hóa được cho trong Hình 8.8. Độ dốc đáp ứng "
               "dP<sub>n</sub>/dx<sub>n</sub> xấp xỉ tuyến tính trong các đoạn "
               "ngắn của P<sub>n</sub>. Độ dốc lớn nhất, tức độ nhạy, thu được "
               "khi x<sub>n</sub> = 0,144. Điều này cho:"))
    b.append(fig(8, F.fig_f0808()))
    _eqs(b, 14, 15)
    b.append(p("Dấu âm cho thấy độ dốc âm. Khi x<sub>n</sub> đủ lớn, "
               "P<sub>n</sub> trở thành hằng số. Để tránh đoạn độ nhạy bằng "
               "không này, giới hạn dưới và trên được đặt tại P<sub>n</sub> = "
               "0,75 và P<sub>n</sub> = 0,15. Với P<sub>s</sub> = 138 kN/m² "
               "(20 psi), P<sub>o</sub> nằm giữa 20,7 kN/m² và 103 kN/m² "
               "(3 đến 15 psi). Giới hạn trên chủ yếu do chiều dày ống; giới "
               "hạn dưới không đặt bằng zero để kiểm tra dương áp suất điều "
               "khiển ở phía thấp và cũng để tránh rò rỉ từ bên ngoài vào hệ "
               "thống."))

    b.append(h4("8.4 Bộ truyền áp suất chênh cân bằng lực",
                "8.4 Force Balance Differential Pressure Transmitter"))
    b.append(p("Nguyên lý phản hồi được dùng để đo áp suất chênh trong hệ thống "
               "cân bằng lực. Bộ truyền áp suất như vậy được cho trong Hình 8.9 "
               "và biểu diễn khối tương đương trong Hình 8.10. Ở đây áp suất "
               "chênh được chuyển thành áp suất một đầu và có thể được truyền "
               "đi một đoạn nhất định."))
    b.append(p("Trong sơ đồ Hình 8.9, nếu p<sub>1</sub> > p<sub>2</sub> thì "
               "ống sóng trên tác dụng lực lớn hơn ống sóng dưới, cánh van rời "
               "xa vòi phun và áp suất trong ống A giảm. Ống sóng phản hồi "
               "không thể giữ cánh van ở vị trí đó và kéo nó trở lại."))
    b.append(fig(9, F.fig_f0809()))
    b.append(fig(10, F.fig_f0810()))
    b.append(p("Áp suất đầu ra được cho bởi:"))
    _eqs(b, 16)

    b.append(h4("8.5 Vòi phun–cánh van với rơ le khí",
                "8.5 Flapper Nozzle with Air Relay"))
    b.append(p("Để vòi phun–cánh van làm việc thỏa mãn, các thay đổi áp suất "
               "phải nhỏ. Điều này đạt được bằng rơ le khí. Rơ le cho áp suất "
               "điều khiển 23 đến 15 psi từ thay đổi áp suất quy trình chỉ "
               "20,7 kN/m² và 103 kN/m² (23 đến 115 psi), và chỉ cần một phần "
               "sáu chuyển động ban đầu của cánh van. Ở đây vị trí cánh van tỉ "
               "lệ trực tiếp với thay đổi áp suất; nói cách khác, hệ thống làm "
               "việc nghiêm ngặt trong vùng tuyến tính."))
    b.append(p("Rơ le khí trong Hình 8.11 thuộc loại tác động ngược. Khi cánh "
               "van rời xa vòi phun (tức áp suất quy trình lớn hơn), áp suất "
               "P<sub>i</sub> giảm, màng giật xuống và kéo theo quả bóng 'd' "
               "của van bi. Đường 'b' được đóng chặt hơn và đường giữa 'a' và "
               "'c' mở rộng, cho chỉ số áp suất lớn hơn ở đồng hồ g<sub>2</sub>. "
               "Số đọc của g<sub>1</sub> và g<sub>2</sub> tỉ lệ nghịch với "
               "nhau. Vì P<sub>o</sub> được lấy từ P<sub>s</sub>, số đọc lớn "
               "nhất chịu ảnh hưởng của yếu tố này. Rơ le khí cho đầu ra được "
               "khuếch đại từ một thay đổi nhỏ của tín hiệu áp suất."))
    b.append(fig(11, F.fig_f0811()))

    b.append(h4("8.6 Bộ chuyển đổi dòng sang áp (I/P)",
                "8.6 Current-to-Pressure (I/P) Transducer"))
    b.append(p("Bộ chuyển đổi dòng sang áp (I/P) được dùng chủ yếu trong điều "
               "khiển quy trình để đổi tín hiệu điện tử 4 đến 20 mA từ một bộ "
               "điều khiển điện tử sang tín hiệu khí nén 20,7 kN/m² và "
               "103 kN/m² (3 đến 15 psi). Một bộ chuyển đổi I/P hiệu quả phải "
               "có các đặc điểm sau. Trong hệ thống vòi phun–cánh van, khí phải "
               "thoát qua vòi phun nhanh khi áp suất giảm; đồng thời tiêu thụ "
               "ít khí từ hệ thống. Hệ thống cánh van phải bền để chịu rung, "
               "nhiệt độ cực đoan và môi trường ăn mòn. Tất cả các đặc điểm đó "
               "làm nó hấp dẫn khi chế tạo bộ chuyển đổi dòng sang áp."))
    b.append(p("Dòng đầu vào (4 đến 20 mA) được đưa vào cụm cuộn dây–phần ứng "
               "tác động lên một thanh. Thanh (cánh van) tự định vị trước vòi "
               "phun có khí chảy qua. Khoảng hở giữa cánh van và vòi phun quy "
               "định áp suất ngược, còn gọi là áp suất dẫn, tích tụ trong vòi "
               "phun. Đôi khi một ống sóng được nối vào vùng vòi phun để cân "
               "bằng các lực trên cánh van phần ứng. Áp suất dẫn cho hoạt động "
               "tuyến tính được dẫn tới rơ le hoặc bộ tăng áp khí nén. Bộ tăng "
               "hoặc rơ le này hoạt động như bộ khuếch đại, chuyển áp suất dẫn "
               "thấp thành áp suất và công suất đầu ra cao hơn."))
    b.append(p("Các I/P cơ học dùng vòi phun–cánh van và không dùng cảm biến "
               "phản hồi điện tử gặp một số khó khăn khi xử lý các yếu tố môi "
               "trường. Cánh van nhạy với rung động và theo truyền thống bắt "
               "người dùng phải lắp riêng I/P trên ống hoặc giá đỡ. Điều này "
               "cần thêm ống dẫn để đưa tín hiệu đầu ra của I/P tới van. Chi "
               "phí phát sinh triệt tiêu lợi ích của việc lắp các I/P cùng một "
               "vị trí chung. Thời gian chết và độ trễ đưa vào vòng lặp do ống "
               "tín hiệu đầu ra dài có tác động đáng kể tới hiệu năng vòng lặp. "
               "I/P truyền thống cũng chịu ảnh hưởng bất lợi từ dao động nguồn "
               "khí, rò rỉ ống phía dưới, thay đổi nhiệt độ và lão hóa cuộn từ "
               "bên trong I/P. Cần kiểm tra hiệu chuẩn định kỳ để giữ đầu ra "
               "I/P trong dải mong muốn."))
    b.append(fig(12, F.fig_f0812()))
    b.append(p("Khí cấp bẩn là nguyên nhân chính gây dừng I/P. Các I/P cơ học "
               "không có phản hồi điện tử để bù cho tắc một phần. Tuy nhiên, "
               "có thể tránh vấn đề này bằng cách thiết kế lỗ vòi phun có "
               "đường kính ít nhất 0,04 cm (0,015 inch)."))

    b.append(h4("8.6.1 Bộ chuyển đổi I/P mới",
                "8.6.1 New I/P Converter"))
    b.append(p("Nhiều ý tưởng mới đã được đưa vào bộ chuyển đổi dòng sang áp. "
               "Các ý tưởng này làm thay đổi bản chất của tầng dẫn và tích hợp "
               "điện tử dựa trên cảm biến. Chúng có những đánh đổi, chẳng hạn "
               "giữa hiệu suất và chi phí, hoặc cải thiện một yếu tố này lại "
               "làm suy giảm yếu tố kia. Một thiết bị quan trọng như vậy là "
               "vòi phun bộ uốn gốm áp điện."))

    b.append(h4("8.6.2 Vòi phun bộ uốn gốm áp điện",
                "8.6.2 Piezo-Ceramic Bender Nozzle"))
    b.append(p("Thiết bị được cho trong Hình 8.13. Thay vì dùng cuộn dây để di "
               "chuyển cánh van, cánh van được làm từ các lớp vật liệu khác "
               "nhau ép lại. Các vật liệu này uốn cong khi có điện áp đặt lên "
               "chúng. Tín hiệu đầu vào 4 đến 20 mA của I/P trước hết được đổi "
               "thành điện áp 20 đến 30 V dc. Thiết kế này có xu hướng ổn định "
               "hơn với rung động so với cánh van phần ứng thông thường."))
    b.append(fig(13, F.fig_f0813()))
    b.append(p("Một số nhược điểm của thiết bị mới là:"))
    b.append(ul(DRAWBACKS_VI))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức cho mục đích học tập. Nội dung gốc "
               "© 2011 Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("8 — " + TITLE_EN, "8 — " + TITLE_EN)]
    b.append(h3("Chapter 8 — Flapper-Nozzle System",
                "Chapter 8 — Flapper-Nozzle System"))
    b.append(p("<b>Learning objectives:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("8.1 Introduction", "8.1 Introduction"))
    b.append(p("Flapper nozzle is one of the most important and versatile "
               "devices. It finds its application as a displacement measuring "
               "device in differential pressure transmission and as an I–P "
               "converter. The basic principle, which is the movement of flapper "
               "depending on the air pressure coming from the nozzle, remains "
               "the same in each application."))

    b.append(h4("8.2 Application as a Displacement Measuring Device",
                "8.2 Application as a Displacement Measuring Device"))
    b.append(p("A flapper–nozzle system is used for the measurement of small "
               "displacements. A small movement of the flapper can result in a "
               "large change in the output pressure, and hence it is treated as "
               "a displacement to pressure converter. Such transducers are "
               "designed for use on both hydraulic and pneumatic power supplies. "
               "The pneumatic system is operated at an air pressure range of "
               "100 to 200 kN/m2."))
    b.append(p("A flapper–nozzle system is shown in Fig. 8.1 where "
               "P<sub>atmospheric</sub> is the atmospheric pressure; x<sub>i</sub> "
               "is the displacement of the flapper; G<sub>u</sub> is the outlet "
               "mass flow rate; G<sub>s</sub> is the inlet mass flow rate; "
               "P<sub>s</sub>, T<sub>s</sub> are pressure of supply air and its "
               "temperature; P<sub>o</sub> is the pressure output. The output "
               "pressure of the nozzle back chamber is measured by a pressure "
               "sensor."))
    b.append(p("The flapper–nozzle system shown in Fig. 8.1 consists of a "
               "chamber of small volume connected to a constant pressure source "
               "on one side and vented on the other side to the atmosphere "
               "through a nozzle. The flapper held in front of the nozzle is "
               "used to regulate the rate of air flow bleeding out through the "
               "nozzle to the atmosphere. When the flapper is held tightly "
               "against the nozzle no air leaks out and ultimately the output "
               "pressure (P<sub>o</sub>) reaches the value of the supply "
               "pressure (P<sub>s</sub>). When the flapper is held too far away, "
               "it has no effect or control on the output flow rate and the "
               "flow rate is governed by the systems size and configuration. As "
               "the system is designed for measurement of displacements, the "
               "supply side restrictor and nozzle are so designed that the "
               "output pressure never falls to the atmospheric pressure, even "
               "with the flapper held far away."))
    b.append(fig(1, F.fig_f0801()))
    b.append(p("The flapper nozzle characteristic is shown in Fig. 8.2. The "
               "characteristics show that a small change in displacement "
               "produces large output change. The estimation of parameters "
               "from experimental curves are shown in Figs. 8.3–8.5."))
    b.append(fig(2, F.fig_f0802()))
    b.append(p("In the neighbourhood of the operating point we can do a linear "
               "approximation:"))
    _eqs(b, 0)
    b.append(p("where G<sub>s,0</sub> is the value of G<sub>s</sub> at "
               "equilibrium operating point; p<sub>0,0</sub> is the value of "
               "p<sub>0</sub> at equilibrium operating point; p<sub>0,p</sub> is "
               "the small change in p<sub>0</sub> from p<sub>0,0</sub>; "
               "K<sub>sf</sub> is the value of dG<sub>s</sub>/dp<sub>0</sub> at "
               "operating point."))
    b.append(p("Also"))
    _eqs(b, 1)
    b.append(p("where G<sub>u,s</sub> is the value of G<sub>u</sub> at "
               "equilibrium operating point; x<sub>i,p</sub> is the small "
               "departure from equilibrium operating point (x<sub>i,0</sub>). "
               "Therefore,"))
    _eqs(b, 2)
    b.append(fig(3, F.fig_f0803()))
    b.append(fig(4, F.fig_f0804()))
    b.append(fig(5, F.fig_f0805()))
    b.append(p("Now, we know that Mass In − Mass Out = Additional Mass Stored. "
               "Moreover, for perfect gas law we know "
               "p<sub>0</sub>V = MpRT<sub>0</sub>. Therefore"))
    _eqs(b, 3, 4)
    b.append(p("Let us assume that G<sub>s,0</sub> = G<sub>u,0</sub>. Then"))
    _eqs(b, 5)
    b.append(p("Let"))
    _eqs(b, 6, 7)
    b.append(p("or"))
    _eqs(b, 8)
    b.append(p("or"))
    _eqs(b, 9)
    b.append(p("Thus we see that the flapper nozzle is a first-order system. It "
               "is also a reverse kind of transducer. It is a very fast acting "
               "pneumatic amplifier with good resolution. It is used in "
               "precision measurement."))
    b.append(h4("Construction", "Construction"))
    b.append(ul(CONSTRUCTION_EN))
    b.append(p("The electrical equivalent circuit of a flapper nozzle system "
               "is shown in Fig. 8.6. Here, R<sub>o</sub> is the variable "
               "restriction; R<sub>i</sub> is the fixed restriction; C is the "
               "capacity of the system (volume). If the connecting tube between "
               "the supply pressure and the flapper–nozzle chamber is a "
               "capillary tube, then supply side restrictor has a constant "
               "value. However, the load side restrictor is variable if it is "
               "not connected to a capillary tube. The transfer function of the "
               "electrical system is given by"))
    b.append(fig(6, F.fig_f0806()))
    _eqs(b, 10)
    b.append(p("If the supply pressure (V<sub>i</sub>), supply side restriction "
               "(R<sub>i</sub>) and the capacitance (C) of the flapper–nozzle "
               "system are constant, V<sub>o</sub> will be a function of "
               "R<sub>o</sub>."))

    b.append(h4("8.3 Static Sensitivity", "8.3 Static Sensitivity"))
    b.append(p("Let us redraw the flapper–nozzle system in Fig. 8.7. For static "
               "sensitivity calculations, the flow through the restriction is "
               "assumed to be incompressible. Flow through fixed restriction is "
               "given by"))
    b.append(fig(7, F.fig_f0807()))
    _eqs(b, 11)
    b.append(p("where C<sub>d1</sub> is the discharge co-efficient of fixed "
               "restriction. As the nozzle discharges air to the atmosphere, "
               "flow through the nozzle is"))
    _eqs(b, 12)
    b.append(p("where C<sub>d2</sub> is the discharge co-efficient of nozzle; x "
               "is the distance of the flapper from the nozzle. Assuming now "
               "the condition of flow continuity and C<sub>d1</sub> = "
               "C<sub>d2</sub> = C<sub>d</sub>, using Eqs. (8.1) and (8.2) we "
               "get"))
    _eqs(b, 13)
    b.append(p("Assumptions made for arriving at Eqs. (8.1) and (8.2) are as "
               "follows:"))
    b.append(ul([
        "The velocity of approach is neglected.",
        "For small x the area of nozzle outlet to atmosphere is taken as πdx2.",
    ]))
    b.append(p("The normalised response curve is shown in Fig. 8.8. The response "
               "slope (dP<sub>n</sub>/dx<sub>n</sub>) is approximately linear "
               "for short P<sub>n</sub> ranges. The maximum slope or sensitivity "
               "is obtained by equating such that x<sub>n</sub> = 0.144. This "
               "gives"))
    b.append(fig(8, F.fig_f0808()))
    _eqs(b, 14, 15)
    b.append(p("Here the negative sign indicates that the slope is negative. "
               "When x<sub>n</sub> is sufficiently large, P<sub>n</sub> becomes "
               "constant. To avoid this zero sensitivity portion, the lower and "
               "upper limits or bounds are fixed at P<sub>n</sub> = 0.75 and "
               "P<sub>n</sub> = 0.15. For P<sub>s</sub> = 138 kN/m2 (20 psi), "
               "this will lead the P<sub>o</sub> to lie in between 20.7 kN/m2 "
               "and 103 kN/m2 (3 to 15 psi). The upper limit is fixed mainly by "
               "the pipe thickness; the lower is not kept zero to enable "
               "positive check on the control pressure on the low side as also "
               "to avoid any leakage from outside into the system."))

    b.append(h4("8.4 Force Balance Differential Pressure Transmitter",
                "8.4 Force Balance Differential Pressure Transmitter"))
    b.append(p("The feedback principle is used to measure the differential "
               "pressure in a force balance system. Such a pressure transmitter "
               "is shown in Fig. 8.9 and its equivalent block representation is "
               "shown in Fig. 8.10. Here the differential pressure is converted "
               "into single-ended pressure and can be transmitted over a certain "
               "length."))
    b.append(p("In the schematic diagram of Fig 8.9, if p<sub>1</sub> > "
               "p<sub>2</sub> then the upper bellow exerts more force than the "
               "lower one, the flapper moves away from the nozzle, and the "
               "pressure inside tube A falls. The feedback bellow cannot hold "
               "the flapper in such a position and brings it down."))
    b.append(fig(9, F.fig_f0809()))
    b.append(fig(10, F.fig_f0810()))
    b.append(p("The output pressure will be given by"))
    _eqs(b, 16)

    b.append(h4("8.5 Flapper Nozzle with Air Relay",
                "8.5 Flapper Nozzle with Air Relay"))
    b.append(p("In order for the flapper nozzle to work satisfactorily the "
               "pressure changes must be small. This is accomplished by using "
               "an air relay. A control pressure of 23 to 15 psi is obtained "
               "from the relay by a process pressure change of only 20.7 kN/m2 "
               "and 103 kN/m2 (23 to 115 psi) and this involves only one-sixth "
               "of the original movement of the flapper. Here, the flapper "
               "position is directly proportional to the pressure change. In "
               "other words, the system is strictly operated in the linear "
               "region. The schematic arrangement of a relay is shown in "
               "Fig. 8.11."))
    b.append(p("The air relay shown in Fig 8.11 is reverse acting type. With the "
               "flapper moving away (i.e., larger process pressure) from the "
               "nozzle, pressure Pi falls, the diaphragm comes down, and along "
               "with it the ball 'd' of the ball valve. It closes the path 'b' "
               "more and the passage between 'a' and 'c' is more open giving a "
               "larger pressure indication in pressure gauge g2. The readings "
               "in gauges g1 and g2 are inversely related. As the output "
               "pressure P<sub>o</sub> is derived from the supply pressure "
               "P<sub>s</sub>, the highest reading is influenced by this factor. "
               "The air relay gives an amplified output for a small change in "
               "pressure signal."))
    b.append(fig(11, F.fig_f0811()))

    b.append(h4("8.6 Current-to-Pressure (I/P) Transducer",
                "8.6 Current-to-Pressure (I/P) Transducer"))
    b.append(p("Current-to-pressure transducers (I/Ps) are used primarily in "
               "process control to change a 4-to-20 mA electronic signal from a "
               "electronic controller into a 20.7 kN/m2 and 103 kN/m2 (3 to 15 "
               "psi) pneumatic signal. An effective current-to-pressure "
               "converter must incorporate the following features. In the "
               "flapper–nozzle system air should bleed through the nozzle "
               "quickly when pressure decreases. It also consumes little air "
               "from the system. The flapper system is rugged to withstand "
               "vibration, temperature extreme, and corrosive conditions. All "
               "these features make it attractive in making current-to-pressure "
               "converter."))
    b.append(p("The input current (4 to 20 mA) is applied to a coil-armature "
               "arrangement that acts on a beam. The beam (flapper) positions "
               "itself against a nozzle that has air flowing through it. The "
               "gap between flapper and nozzle determines the back pressure, "
               "also called pilot pressure, that builds up in the nozzle. A "
               "bellows is sometimes connected to the nozzle area to balance "
               "the forces on the armature flapper. The pilot pressure for "
               "linear operations is channeled to a pneumatic relay or booster. "
               "This booster or relay acts as an amplifier translating the low "
               "pilot pressure into a higher output pressure and capacity."))
    b.append(p("Mechanical I/Ps that use flapper nozzle and which do not use "
               "electronic feedback sensors face some difficulty in dealing "
               "with environmental factors. The flapper is susceptible to "
               "vibration and traditionally has forced users to mount the I/P "
               "separately on a pipe or rack. This requires additional tubing "
               "to carry I/P output signal to the valve. The additional cost "
               "nullifies the benefits from mounting the I/Ps together in a "
               "common location. The dead time and lag time introduced into the "
               "loop by longer output signal tubing has a significant impact on "
               "loop performance. Traditional I/Ps are also adversely affected "
               "by fluctuations in air supply, downstream tube leaks, "
               "temperature changes, and aging of the magnetic coil within the "
               "I/P. Periodic calibration checks are required in order to keep "
               "the output of the I/P within the desired range."))
    b.append(fig(12, F.fig_f0812()))
    b.append(p("Dirty supply air is a major cause of I/P downtime. Mechanical "
               "I/Ps do not have electronic feedback to compensate for partial "
               "plugging. But by designing the nozzle opening to be at least "
               "0.04 cm (0.015 inch) in diameter this problem can be avoided."))

    b.append(h4("8.6.1 New I/P Converter", "8.6.1 New I/P Converter"))
    b.append(p("Several new concepts have been introduced for current-to-pressure "
               "converter. These new concepts have changed the nature of the "
               "pilot stage and have incorporated sensor-based electronics. It "
               "includes some tradeoffs like between efficiency and cost or "
               "improvement of one factor which leads to the degradation of the "
               "other. One such important device is piezo-ceramic bender nozzle."))

    b.append(h4("8.6.2 Piezo-Ceramic Bender Nozzle",
                "8.6.2 Piezo-Ceramic Bender Nozzle"))
    b.append(p("The device is as shown in Fig. 8.13. This unit does not use the "
               "coil to move the flapper, but instead, the flapper itself is "
               "made of layers of different materials which are laminated "
               "together. These different materials flex or bend when a voltage "
               "is applied across them. The 4-to-20 mA input signal to the I/P "
               "is first converted to a voltage in the range of 20-to-30 V dc. "
               "This design tends to be more stable in vibration than the "
               "typical flapper armature."))
    b.append(fig(13, F.fig_f0813()))
    b.append(p("Some of the drawbacks of this new device are"))
    b.append(ul(DRAWBACKS_EN))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
