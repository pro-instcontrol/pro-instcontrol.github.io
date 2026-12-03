# -*- coding: utf-8 -*-
"""FII Unit 7 (Flowmeter), sections 7.1-7.5: bilingual EN/VI prose."""
from fii_common import h4, p, ul, fig
from fii_ch07_data import _eqs, COMMON_EN, COMMON_VI
import fiifig07 as F


def body_vi():
    b = []

    b.append(h4("7.1 Giới thiệu", "7.1 Introduction"))
    b.append(p("Lưu lượng chất lỏng có thể được nêu bằng thể tích trên một đơn vị "
               "thời gian, gọi là lưu lượng thể tích, hoặc bằng khối lượng trên một "
               "đơn vị thời gian, gọi là lưu lượng khối. Tổng lượng chất lỏng là "
               "tích phân theo thời gian của lưu lượng."))
    b.append(p("Việc đo lưu lượng thể tích và lưu lượng khối là cần thiết để xác "
               "định tỉ lệ vật liệu đưa vào một quy trình và lượng vật liệu được "
               "tạo ra. Ví dụ, trong quá trình trao đổi nhiệt, tốc độ năng lượng "
               "có thể lấy đi hoặc cấp vào chất lỏng đang chuyển động tỉ lệ trực "
               "tiếp với lưu lượng khối của chất lỏng. Các bộ chuyển đổi đo lưu "
               "lượng rất đa dạng; việc đo lưu lượng trải từ lưu lượng máu trong "
               "động mạch người đến tổng thể tích nước cung cấp cho một thành phố "
               "trong một ngày."))
    b.append(p("Chương này thảo luận một số bộ chuyển đổi lưu lượng thường dùng "
               "nhất. Lưu lượng, độ chính xác, chi phí, tổn thất áp suất và khả "
               "năng tương thích với chất lỏng là những cân nhắc thiết kế quan "
               "trọng. Ví dụ, với chất lỏng ăn mòn có thể cần lớp lót "
               "polyterafluroethylene (PTFE). Mọi bộ chuyển đổi đều có ưu điểm "
               "và nhược điểm, đòi hỏi thỏa hiệp khi chọn cảm biến tốt nhất cho "
               "một ứng dụng cụ thể. Ví dụ, đo lưu lượng cho đường ống dẫn khí "
               "cần độ chính xác rất cao, vì sai số nhỏ có thể gây tốn kém lớn "
               "theo thời gian; trong khi đó, đo lưu lượng nước ở kênh tưới tiêu "
               "không đòi hỏi nhiều độ chính xác. Nguyên lý hoạt động của tất cả "
               "các thiết bị đo lưu lượng được trình bày trong chương này. Cuối "
               "chương có một tập bài toán về đo lưu lượng và lời giải cũng được "
               "đưa ra ở phần cuối. Dù lưu lượng kế rụng xoáy không được thảo luận "
               "trong nội dung chính, một giới thiệu ngắn về nó được đưa vào bài "
               "toán tương ứng."))
    b.append(p("Lưu lượng của chất lỏng trong ống kín có thể đo bằng các bộ "
               "chuyển đổi sau: (1) lưu lượng kế chênh áp, gồm lưu lượng kế "
               "Venturi và lưu lượng kế lỗ khoan; (2) lưu lượng kế diện tích thay "
               "đổi; (3) lưu lượng kế tuabin; (4) lưu lượng kế điện từ; (5) lưu "
               "lượng kế siêu âm; (6) lưu lượng kế Laser Doppler. Dòng chất lỏng "
               "trong kênh hở được đo bằng đập tràn và ống pitot."))

    b.append(h4("7.2 Lưu lượng kế chênh áp",
                "7.2 Differential Pressure Flowmeters"))
    b.append(p("Đây là loại lưu lượng kế được dùng rộng rãi nhất cho chất lỏng "
               "và khí. Một vật cản được đặt trong ống và chênh áp sinh ra qua "
               "vật cản được đo. Đầu ra chênh áp được hiệu chuẩn theo lưu lượng "
               "thể tích. Lưu lượng kế chênh áp được cho trong Hình 7.1."))
    b.append(fig(1, F.fig_f0701()))
    b.append(p("Xét hai mặt cắt ngang 1 và 2. Tổng năng lượng được bảo toàn tại "
               "mọi điểm trong chất lỏng. Do đó, tổng năng lượng trên một đơn vị "
               "khối lượng là như nhau tại cả hai mặt cắt:"))
    _eqs(b, 3)
    b.append(p("Trong đó P là áp suất tính bằng N/m<sup>2</sup>; v là vận tốc "
               "trung bình tính bằng m/sec; ρ là khối lượng riêng của chất lỏng "
               "tính bằng kg/m<sup>3</sup>; A là diện tích mặt cắt ngang tính "
               "bằng m<sup>2</sup>; Z là độ cao so với mốc tính bằng mét."))
    b.append(p("Các giả thiết sau được đưa ra khi tính lưu lượng thể tích: "
               "(1) Dòng chảy không ma sát, nghĩa là không có tổn thất năng "
               "lượng do ma sát trong bản thân chất lỏng hoặc giữa chất lỏng và "
               "thành ống. (2) Không có tổn thất hay tăng nhiệt do trao đổi nhiệt "
               "giữa chất lỏng và môi trường xung quanh. (3) Tổng năng lượng "
               "(áp suất + động năng + thế năng) được bảo toàn tại mọi điểm "
               "của chất lỏng. (4) Chất lỏng không nén được, tức là "
               "ρ<sub>1</sub> = ρ<sub>2</sub> = ρ, trong đó ρ<sub>1</sub> và "
               "ρ<sub>2</sub> là khối lượng riêng ở thượng lưu và hạ lưu. "
               "(5) Ống nằm ngang, tức là Z<sub>1</sub> = Z<sub>2</sub>. Do đó "
               "Eq. (7.1) trở thành:"))
    _eqs(b, 4)
    b.append(p("(6) Lưu lượng thể tích được bảo toàn, tức là Q<sub>1</sub> = "
               "Q<sub>2</sub> = Q và Q<sub>1</sub> = A<sub>1</sub>v<sub>1</sub>, "
               "Q<sub>2</sub> = A<sub>2</sub>v<sub>2</sub>, trong đó "
               "Q<sub>1</sub> và Q<sub>2</sub> là lưu lượng thể tích trong ống "
               "và tại vật cản; A<sub>1</sub> và A<sub>2</sub> là diện tích mặt "
               "cắt của ống và của vật cản. Từ giả thiết 6, vì A<sub>2</sub> < "
               "A<sub>1</sub> nên v<sub>2</sub> > v<sub>1</sub> và "
               "P<sub>2</sub> < P<sub>1</sub>. Do đó giá trị lý thuyết của lưu "
               "lượng thể tích trong lưu lượng kế chênh áp (Venturi và lỗ "
               "khoan) là:"))
    _eqs(b, 5)
    b.append(p("Giá trị lý thuyết của lưu lượng thể tích luôn khác lưu lượng "
               "thực tế vì hai lý do chính. (1) Dòng không ma sát không bao giờ "
               "xảy ra trong ống; điều này đúng với dòng rối trong ống nhẵn, "
               "nơi tổn thất ma sát nhỏ. Dòng tầng và dòng rối được đặc trưng "
               "bằng số Reynolds. Số Reynolds được cho bởi:"))
    _eqs(b, 0)
    b.append(p("Trong đó D là đường kính ống; η là độ nhớt của chất lỏng chảy "
               "trong ống; V là vận tốc chất lỏng trong ống và P là chênh áp qua "
               "mặt cắt ống."))
    b.append(p("(2) Diện tích mặt cắt của ống là πD<sup>2</sup>/4 và diện tích "
               "mặt cắt của đồng hồ là πd<sup>2</sup>/4, với D và d là các "
               "đường kính tương ứng. Nếu chất lỏng lấp đầy ống thì:"))
    _eqs(b, 1)
    b.append(p("Tuy nhiên, diện tích mặt cắt nhỏ nhất được cho bởi:"))
    _eqs(b, 2)
    b.append(p("đối với ống Venturi. Vật cản của lưu lượng kế Venturi thay đổi "
               "dần, trong khi tấm lỗ khoan gây cản đột ngột làm diện tích mặt "
               "cắt chất lỏng có giá trị nhỏ nhất tại chỗ thắt lưu "
               "(vena contracta). Do đó biểu thức lý thuyết của lưu lượng thể "
               "tích được hiệu chỉnh thành:"))
    _eqs(b, 6)
    b.append(p("Trong đó C là hệ số lưu lượng; β là tỉ lệ đường kính của lưu "
               "lượng kế, d/D; A<sub>2</sub> là diện tích mặt cắt của lưu lượng "
               "kế. Giá trị hệ số lưu lượng phụ thuộc vào loại lưu lượng kế, ví "
               "dụ lỗ khoan hay Venturi, số Reynolds Re và tỉ lệ đường kính β. "
               "Vì vậy, với một lưu lượng kế cho trước, C = f (Re, β). Giá trị "
               "của C được xác định thực nghiệm cho nhiều loại lưu lượng kế "
               "trong dải vận tốc chất lỏng rộng. Với chất lỏng cho trước và "
               "lưu lượng thể tích đã biết, có thể tìm C từ Eq. (7.4)."))
    b.append(p("Các đặc điểm chung của lưu lượng kế chênh áp như sau: "
               "(1) Không có bộ phận chuyển động, bền bỉ, tin cậy, dễ bảo trì "
               "và được sử dụng rộng rãi. (2) Luôn có tổn thất áp suất vĩnh "
               "viễn và cần năng lượng bơm thêm để khắc phục. Độ giảm áp dọc "
               "theo chiều dài của lưu lượng kế lỗ khoan được cho trong "
               "Hình 7.2. (3) Cả lưu lượng kế Venturi và lỗ khoan đều phi tuyến. "
               "Lưu lượng thể tích tỉ lệ với căn bậc hai của chênh áp. Điều này "
               "giới hạn dải đo hữu ích của đồng hồ trong khoảng 25% đến 100% "
               "của đầu ra toàn thang. Ở lưu lượng thấp hơn, phép đo chênh áp "
               "dưới 6% của đầu ra toàn thang và không đủ chính xác để đo. Dải "
               "đo hữu ích được cho trong Hình 7.3; sai số đo được cho trong "
               "Hình 7.4. (4) Có thể dùng cho dòng rối, tức là Re > 10<sup>4</sup>."))
    b.append(fig(2, F.fig_f0702()))
    b.append(fig(3, F.fig_f0703()))
    b.append(fig(4, F.fig_f0704()))
    b.append(p("Như cho trong Hình 7.5, một hệ thống lưu lượng kế điển hình "
               "gồm cảm biến chênh áp, bộ truyền chênh áp, hệ thống thu thập dữ "
               "liệu (DAS) và một PC. Bộ truyền cho tín hiệu dòng ra (4 đến "
               "20 mA), còn DAS gồm bộ khuếch đại, bộ đổi I sang V và một ADC."))
    b.append(fig(5, F.fig_f0705()))

    b.append(h4("Các loại lưu lượng kế thường dùng",
                "Commonly Used Flowmeters"))
    b.append(ul(COMMON_VI))

    b.append(h4("7.3 Lưu lượng kế lỗ khoan", "7.3 Orifice Meter"))
    b.append(p("Lỗ khoan tấm mỏng có cạnh vuông là lưu lượng kế chênh áp được "
               "dùng rộng rãi nhất trong công nghiệp quy trình, chủ yếu nhờ "
               "(1) cấu trúc đơn giản và (2) chi phí thấp. Hơn nữa, thiết bị "
               "này đã được dùng từ lâu và có sẵn dữ liệu về đặc tính của nó. "
               "Thường có ba loại tấm lỗ khoan, được cho trong Hình 7.6."))
    b.append(p("Lỗ khoan đồng tâm là loại được dùng phổ biến nhất. Lỗ khoan lệch "
               "tâm và lỗ khoan dạng đoạn được dùng để đo chất lỏng chứa chất "
               "rắn. Trong cả hai trường hợp, đáy lỗ được bố trí sao cho trùng "
               "với đáy ống ở vị trí lắp đặt. Hai loại tấm này cần hiệu chuẩn "
               "riêng vì hệ số lưu lượng của chúng khác với hệ số của lỗ khoan "
               "đồng tâm."))
    b.append(p("Tấm lỗ khoan đồng tâm được lắp trong ống sao cho lỗ đồng tâm "
               "với ống. Đây là tấm kim loại tròn, phẳng, làm bằng thép, thép "
               "không gỉ hoặc đồng phosphor. Chiều dày của tấm chỉ đủ chịu lực "
               "uốn do chênh áp tồn tại qua tấm. Lỗ tròn được gia công với góc "
               "90°, cạnh vuông và sắc ở phía thượng lưu. Thay đổi cạnh sắc sẽ "
               "làm thay đổi hệ số lưu lượng của lưu lượng kế. Nên thay tấm lỗ "
               "trong quá trình bảo trì định kỳ của nhà máy để đo chính xác hơn."))

    b.append(h4("7.3.1 Vòi đo áp của lỗ khoan",
                "7.3.1 Orifice Pressure Taps"))
    b.append(p("Cần có các vòi đo áp để đo chênh áp qua tấm lỗ khoan. Có hai "
               "vòi: một ở thượng lưu và một ở hạ lưu, gọi lần lượt là vòi đo "
               "thượng lưu và vòi đo hạ lưu. Mòn và mài mòn cạnh sắc của tấm lỗ "
               "làm thay đổi giá trị hệ số lưu lượng và làm thay đổi hiệu chuẩn "
               "của đồng hồ. Vì vậy, nên thay tấm lỗ theo chu kỳ đều đặn để duy "
               "trì độ chính xác của hệ thống. Các vòi được bố trí không quá gần "
               "tấm để có thể thay tấm lỗ dễ dàng. Dù có nhiều loại vòi, chỉ các "
               "loại thường dùng nhất được thảo luận tại đây. Các tấm lỗ khoan "
               "được cho trong Hình 7.6."))
    b.append(fig(6, F.fig_f0706()))
    b.append(p("(1) Vòi mặt bích: vòi đo chênh áp được chế tạo như một phần "
               "không tách rời của cụm tấm lỗ khoan. Các vòi thường nằm cách "
               "tấm 2.5 cm về hai phía. Ưu điểm của vòi mặt bích là toàn bộ cụm "
               "lỗ khoan dễ thay thế và vị trí các vòi được xác định chính xác."))
    b.append(fig(7, F.fig_f0707()))
    b.append(p("(2) Vòi D và D/2: vòi thượng lưu đặt cách tấm một đường kính "
               "ống D, còn vòi hạ lưu đặt tại D/2."))
    b.append(fig(8, F.fig_f0708()))
    b.append(p("(3) Vòi tại chỗ thắt lưu (vena-contracta): vòi hạ lưu được bố "
               "trí ở khoảng cách thay đổi từ tấm lỗ, tùy theo kích thước ống "
               "và lỗ. Vòi thượng lưu nằm cách một đường kính ống, còn vòi hạ "
               "lưu nằm tại chỗ thắt lưu. Với cách bố trí này, chênh áp đạt giá "
               "trị lớn nhất cho một lưu lượng đã cho."))
    b.append(fig(9, F.fig_f0709()))

    b.append(h4("7.3.2 Hạn chế về phụ tùng ống lân cận lưu lượng kế lỗ khoan",
                "7.3.2 Restrictions of Pipe Fittings Adjacent to Orifice Meter"))
    b.append(p("Hệ số lưu lượng được xác định thực nghiệm trên ống thẳng. Các "
               "nhiễu loạn dòng trong đường ống ngay gần lỗ khoan làm thay đổi "
               "giá trị hệ số lưu lượng. Vì vậy, không được đặt cút, đoạn ống "
               "cong, chữ T hay van gần lỗ khoan. Không được có phụ tùng nào "
               "gần hơn năm đường kính ống ở phía hạ lưu và không được có phụ "
               "tùng nào gần hơn 20 đường kính ống ở phía thượng lưu. Nếu không "
               "thể bảo đảm khoảng cách tối thiểu, nhất là ở phía thượng lưu, "
               "có thể lắp flow straightners (bó ống nhỏ hàn bên trong ống) để "
               "chỉnh lại dòng chảy."))

    b.append(h4("Đơn vị", "Units"))
    b.append(p("P ⇒ N/m<sup>2</sup>; ρ ⇒ kg/m<sup>3</sup>; g ⇒ m/sec<sup>2</sup>; "
               "P/(ρg) ⇒ mét."))

    b.append(h4("7.4 Lưu lượng kế vòi phun/ống Dall/ống Venturi",
                "7.4 Flow Nozzle/Dall Tube/Venturi Meter"))
    b.append(p("Vòi phun đo lưu lượng, ống Dall và lưu lượng kế Venturi được "
               "cho lần lượt trong Hình 7.10, Hình 7.11 và Hình 7.12."))

    b.append(h4("7.4.1 Vòi phun đo lưu lượng", "7.4.1 Flow Nozzle"))
    b.append(p("Vòi phun, ống Venturi và ống Dall có cùng nguyên lý với lỗ "
               "khoan. Ống Dall là ống Venturi được cải tiến và có tổn thất áp "
               "suất vĩnh viễn thấp. Vòi phun đắt hơn lưu lượng kế lỗ khoan "
               "nhưng rẻ hơn lưu lượng kế Venturi. Đây cũng là một biến thể của "
               "Venturi, trong đó đoạn ra được bỏ qua nên thiết bị giống như lỗ "
               "khoan có cạnh thượng lưu bo tròn tốt. Vòi thượng lưu nằm cách "
               "đầu vào của vòi phun khoảng một đường kính ống. Vòi hạ lưu được "
               "bố trí trên ống đối diện với đoạn thẳng của vòi phun. Vòi phun "
               "được dùng cho dòng hơi có vận tốc cao và ổn định về kích thước "
               "hơn lưu lượng kế lỗ khoan ở nhiệt độ và vận tốc cao. Tổn thất "
               "áp suất vĩnh viễn trong vòi phun bằng với lỗ khoan."))
    b.append(p("Các hạt rắn hoặc bọt khí trong chất lỏng không bám vào vật cản, "
               "nên trong trường hợp này vòi phun tốt hơn tấm lỗ khoan. Vòi "
               "phun có tuổi thọ làm việc lớn hơn vì không bị mòn như tấm lỗ "
               "khoan. Do đó độ chính xác đo của nó tốt hơn."))
    b.append(fig(10, F.fig_f0710()))

    b.append(h4("7.4.2 Ống Dall", "7.4.2 Dall Tube"))
    b.append(p("Ống Dall được cho trong Hình 7.11. Nó gồm hai đoạn thu dần "
               "dạng nón lắp trong ống dẫn chất lỏng. Hình dạng của ống rất "
               "giống Venturi nhưng không có họng. Cấu tạo của ống Dall đơn "
               "giản hơn nhiều so với Venturi, vốn cần gia công phức tạp. Ống "
               "Dall cũng ngắn hơn nhiều nên dễ lắp vào đường ống. Tổn thất áp "
               "suất vĩnh viễn chỉ bằng 5% chênh áp đo được, tức chỉ một nửa "
               "mức của Venturi. Về bảo trì và tuổi thọ hoạt động, Venturi và "
               "ống Dall tương tự nhau."))
    b.append(fig(11, F.fig_f0711()))

    b.append(h4("7.4.3 Lưu lượng kế Venturi", "7.4.3 Venturi Meter"))
    b.append(p("Lưu lượng kế Venturi là thiết bị đắt tiền nhưng có độ chính xác "
               "rất tốt (±1%). Nó làm bằng gang hoặc thép. Ống Venturi lớn "
               "(Hình 7.12) thường làm bằng bê tông; đôi khi họng được làm bằng "
               "đồng. Đoạn thượng lưu có góc 20°, đoạn hạ lưu có góc 7°. Các vòi "
               "đo áp được làm dạng vòng piezometer để lấy trung bình phép đo "
               "quanh chu vi. Tỉ lệ đường kính (d/D) của Venturi thường nằm "
               "trong khoảng 0.25 đến 0.50. Thiết bị không cần bảo trì và có "
               "tuổi thọ rất dài. Nó được dùng rộng rãi trong các trường hợp "
               "lưu lượng lớn như hệ thống nước đô thị, nơi tiết kiệm được "
               "nhiều chi phí bơm nhờ tổn thất áp suất vĩnh viễn thấp. Nhờ hình "
               "dáng bên trong trơn tru, ống Venturi không bị ảnh hưởng bởi "
               "hạt rắn hay bọt khí trong chất lỏng và thực tế có thể đo dòng "
               "chất lỏng chứa bùn. Dải đo của nó rất rộng, có thể đo lưu lượng "
               "nước tới 1.5 × 10<sup>6</sup> m<sup>3</sup>/hr."))
    b.append(fig(12, F.fig_f0712()))

    b.append(h4("7.5 Ống Pitot", "7.5 Pitot Tube"))
    b.append(p("Ống pitot đo vận tốc tại một điểm trong chất lỏng. Đây là lưu "
               "lượng kế kênh hở, thích hợp để nghiên cứu dòng chảy quanh một "
               "cánh khí động trong hầm gió hoặc đo phân bố vận tốc trong ống "
               "trước khi lắp lưu lượng kế cố định. Ống pitot cũng được dùng để "
               "khảo sát các axisystemetic profiles trước khi đưa thiết bị đo "
               "vĩnh viễn vào hoạt động."))

    b.append(h4("7.5.1 Nguyên lý hoạt động của ống Pitot",
                "7.5.1 The Principle of Operation of a Pitot Tube"))
    b.append(p("Nếu một vật rắn được giữ đứng yên trong ống có chất lỏng đang "
               "chảy với một vận tốc, khi chất lỏng tiến lại gần vật, các hạt "
               "chất lỏng bị giảm tốc cho đến tại điểm ngay trước vật thì vận "
               "tốc của chất lỏng bằng không. Sự giảm tốc đi kèm với tăng áp "
               "suất. Đó là quá trình chuyển cột động năng thành cột tĩnh áp "
               "bổ sung. Có thể tìm vận tốc chất lỏng bằng cách đo chênh áp. "
               "Tại lỗ va hoặc điểm đình trệ, chất lỏng được đưa về trạng thái "
               "nghỉ, nên điểm này không có động năng. Sơ đồ ống pitot được cho "
               "trong Hình 7.13."))
    b.append(fig(13, F.fig_f0713()))
    b.append(p("Tại các lỗ tĩnh vừa có động năng vừa có năng lượng áp suất, vì "
               "chất lỏng đang chuyển động tại các vị trí đó. Giả thiết năng "
               "lượng được bảo toàn, không có tổn thất ma sát và không có tổn "
               "thất nhiệt, ta viết:"))
    _eqs(b, 7)
    b.append(p("trong đó z<sub>1</sub> và z<sub>2</sub> là độ cao của các lỗ so "
               "với một đường mốc và g = 9.81 m/s<sup>2</sup>. Nếu z<sub>1</sub> "
               "= z<sub>2</sub> thì:"))
    _eqs(b, 8)
    b.append(p("Từ Eq. (7.6) ta viết v = √(2ΔP/ρ), trong đó ΔP là chênh áp = "
               "P<sub>1</sub> − P<sub>2</sub>. Do đó:"))
    _eqs(b, 9)
    b.append(p("Đồ thị chênh áp theo vận tốc của không khí được cho trong "
               "Hình 7.14. Với không khí ở 20°C và áp suất P<sub>2</sub> = "
               "10<sup>5</sup> Pa, với r = 1.2 kg m⁻³, ta nhận được:"))
    _eqs(b, 10)
    b.append(p("Như vậy, tại v = 10 m/sec, ta có:"))
    _eqs(b, 11)
    b.append(p("và tại v = 100 m/sec:"))
    _eqs(b, 12)
    b.append(p("Giá trị thấp của tỉ lệ ΔP/P<sub>2</sub> có nghĩa là với "
               "v < 100 m/sec, sự khác biệt về khối lượng riêng giữa không khí "
               "tại điểm đình trệ và tại các lỗ tĩnh là không đáng kể. Sai số "
               "do giả thiết chất lỏng không nén được nằm trong vòng 1%."))
    b.append(fig(14, F.fig_f0714()))

    b.append(h4("7.5.2 Bộ truyền áp suất chênh",
                "7.5.2 Differential Pressure Transmitter"))
    b.append(p("Do chênh áp thấp, ống pitot phải dùng cùng bộ truyền áp suất "
               "chênh có đầu ra cao. Bộ truyền được chế tạo từ cảm biến LVDT "
               "hoặc tụ điện cảm nhận độ lệch tại điểm giữa của màng nang. Nó "
               "cho đầu ra 4 đến 20 mA tương ứng với chênh áp. Sơ đồ đo vận tốc "
               "được cho trong Hình 7.15."))
    b.append(fig(15, F.fig_f0715()))
    return "".join(b)


def body_en():
    import bolton_common as _B
    _old_lang = _B._CUR_LANG[0]
    _B._CUR_LANG[0] = "en"          # figure captions follow the page language
    b = []

    b.append(h4("7.1 Introduction", "7.1 Introduction"))
    b.append(p("Flow rate can be stated in terms of volume per unit time, known "
               "as the volume flow rate, or as a mass per unit time, known as "
               "the mass flow rate. Total quantity of liquid is the time "
               "integral of flow rate."))
    b.append(p("Measurement of the volumetric flow rate and mass flow rate is "
               "necessary for the purpose of determining the proportions of "
               "materials introduced to a process and the amount of materials "
               "produced in the process. For an example, in heat exchange "
               "process the rate at which energy can be removed or added to a "
               "moving fluid is directly proportional to the mass flow rate of "
               "the fluid. The flow-measuring transducers are diverse in "
               "nature. Flow metering is necessary from the measurement of the "
               "blood flow rate in human artery to measurement of total volume "
               "of water supplied to a municipality on a single day."))
    b.append(p("This chapter discusses some of the most commonly used flow "
               "transducers. Quantity of flow rate, accuracy, cost, pressure "
               "losses, and compatibility with the fluid are important design "
               "considerations for flow-metering transducers. For aggressive "
               "fluids, wetted linings of polyterafluroethylene (PTFE) may be "
               "required. All transducers have both advantages and "
               "disadvantages that necessitate some compromise in the "
               "selection of the best sensor for particular application. For an "
               "example, a high degree of precision is necessary in the "
               "measurement of flow for gas pipeline, since a small error in "
               "measurement could cost huge amount of money over a period of "
               "time. However, measurement of flow of water in a canal used "
               "for irrigation purpose does not need much of precision. The "
               "principle of operation of all the flow-measuring devices is "
               "discussed in this chapter. In concluding the chapter a set of "
               "problems on flow measurement is given. The solutions to the "
               "problems are also presented at the end. Although, the "
               "vortex-shedding flowmeter is not discussed in the text, a brief "
               "introduction is given on it in the relevant problem."))
    b.append(p("The flow rate of fluids in closed channel can successfully be "
               "measured by the following flow transducers: (1) differential "
               "pressure flowmeter, namely venturi meter and orifice meter; "
               "(2) variable area flowmeter; (3) turbine flowmeter; "
               "(4) electromagnetic flowmeter; (5) ultrasonic flowmeter; "
               "(6) laser Doppler flowmeter. Flow of liquid in open channels "
               "is measured by weirs and pitot tube."))

    b.append(h4("7.2 Differential Pressure Flowmeters",
                "7.2 Differential Pressure Flowmeters"))
    b.append(p("They are most widely used flowmeters for liquids and gases. A "
               "restriction is placed in the pipe and the differential "
               "pressure developed across the restriction is measured. The "
               "differential pressure output is calibrated in terms of volume "
               "flow rate. A differential pressure flowmeter is shown in "
               "Fig. 7.1."))
    b.append(fig(1, F.fig_f0701()))
    b.append(p("Let us consider two cross-sectional areas 1 and 2. Total energy "
               "is conserved at all points in a liquid. Therefore, total "
               "energy per unit mass is same at both the sections:"))
    _eqs(b, 3)
    b.append(p("where P is the pressure in N/m<sup>2</sup>; v is the average "
               "velocity in m/sec; ρ is the fluid density in kg/m<sup>3</sup>; "
               "A is the cross-sectional area in m<sup>2</sup>; Z is the "
               "elevation above datum in metre."))
    b.append(p("The following assumptions have been made in calculating the "
               "volume flow rate: (1) The flow is frictionless. It means there "
               "is no loss of energy due to friction either in the fluid itself "
               "or between the fluid and the pipe walls. (2) There are no heat "
               "losses or gains due to heat transfer between the fluid and its "
               "surroundings medium. (3) There is conservation of total energy "
               "(pressure + kinetic + potential) at any point of liquid. "
               "(4) The fluid is incompressible, that is, ρ<sub>1</sub> = "
               "ρ<sub>2</sub> = ρ, where ρ<sub>1</sub> and ρ<sub>2</sub> are "
               "the density of fluid in upstream and downstream of flow. "
               "(5) The pipe is horizontal, that is, Z<sub>1</sub> = "
               "Z<sub>2</sub>. Therefore Eq. (7.1) reduces to:"))
    _eqs(b, 4)
    b.append(p("(6) There is conservation of volume flow rate, that is, "
               "Q<sub>1</sub> = Q<sub>2</sub> = Q and also Q<sub>1</sub> = "
               "A<sub>1</sub>v<sub>1</sub> and Q<sub>2</sub> = "
               "A<sub>2</sub>v<sub>2</sub>, where Q<sub>1</sub> and "
               "Q<sub>2</sub> are the volume flow rates in the pipe and at "
               "restriction, respectively; A<sub>1</sub> and A<sub>2</sub> are "
               "the area of cross-section of the pipe and restriction, "
               "respectively. From point 6 above, since A<sub>2</sub> < "
               "A<sub>1</sub>, it follows that v<sub>2</sub> > v<sub>1</sub> "
               "and P<sub>2</sub> < P<sub>1</sub>. Therefore, the theoretical "
               "value of volume flow rate in a differential pressure flowmeter "
               "(venturi and orifice) is:"))
    _eqs(b, 5)
    b.append(p("The theoretical value of volume flow rate always differs from "
               "the actual flow rate due to two main reasons. (1) The "
               "frictionless flow never occurs in a pipe. It is true for "
               "turbulent flows in smooth pipe where friction losses are "
               "small. The laminar and turbulence flows are characterised by "
               "Reynold number. Reynold number is given by:"))
    _eqs(b, 0)
    b.append(p("where D is the pipe diameter and η is the viscosity of the "
               "fluid flowing in the pipe, V is the velocity of the fluid in "
               "the pipe, and P is the differential pressure across the "
               "section of the pipe."))
    b.append(p("(2) The cross-sectional area of the pipe is πD<sup>2</sup>/4 "
               "and the cross-sectional area of the meter is πd<sup>2</sup>/4, "
               "where D and d are the respective diameters. If the fluid fills "
               "the pipe then:"))
    _eqs(b, 1)
    b.append(p("However, the area of minimum cross-section will be given by:"))
    _eqs(b, 2)
    b.append(p("for a venturi. The restriction of venturi meter is gradual "
               "whereas the orifice plate has a sudden restriction which "
               "causes the fluid cross-sectional area to have a minimum value "
               "at the vena contracta. Therefore, the theoretical expression "
               "of volume flow rate is corrected as:"))
    _eqs(b, 6)
    b.append(p("where C is the discharge co-efficient; β is the flowmeter pipe "
               "diameter ratio, d/D; A<sub>2</sub> is the flowmeter "
               "cross-sectional area. Values of discharge co-efficient depend "
               "on the type of flowmeter, for example, orifice or venturi, "
               "Reynold number Re, and diameter ratio β. Therefore, for a "
               "given flowmeter, C = f (Re, β). Values of C are found out "
               "experimentally, for several types of flowmeter, over a wide "
               "range of fluid velocities. For given fluid and known "
               "volumetric rate of fluid flow, C can be found from Eq. (7.4)."))
    b.append(p("The general features of differential pressure flowmeter are as "
               "follows: (1) It has no moving parts, and is robust, reliable, "
               "and easy to maintain and widely established. (2) There is "
               "always a permanent pressure loss and extra pumping energy is "
               "necessary to overcome it. Differential pressure drop along the "
               "length of an orifice meter is shown in Fig. 7.2. (3) Both "
               "venturi and orifice meters are non-linear. Volumetric flow "
               "rate is proportional to square root of pressure differential. "
               "This limits the useful range of a meter in between 25% and "
               "100% of full-scale output reading. At lower flows the "
               "differential pressure measurement is below 6% of full-scale "
               "output reading and is not accurate enough for measurement. "
               "Its useful range is shown in Fig. 7.3. The error of "
               "measurement is shown in Fig. 7.4. (4) It can be used for "
               "turbulent flow, that is, Re > 10<sup>4</sup>."))
    b.append(fig(2, F.fig_f0702()))
    b.append(fig(3, F.fig_f0703()))
    b.append(fig(4, F.fig_f0704()))
    b.append(p("As shown in Fig. 7.5 a typical flowmeter system consists of "
               "the differential pressure sensor, differential pressure "
               "transmitter, data acquisition system (DAS), and a PC. The "
               "transmitter gives current output signal (4 to 20 mA) and the "
               "DAS consists of an amplifier, I to V converter, and an ADC."))
    b.append(fig(5, F.fig_f0705()))

    b.append(h4("Commonly Used Flowmeters", "Commonly Used Flowmeters"))
    b.append(ul(COMMON_EN))

    b.append(h4("7.3 Orifice Meter", "7.3 Orifice Meter"))
    b.append(p("The thin plate square-edge orifice is the most widely used "
               "differential pressure flowmeter in process industry, mainly "
               "because of its (1) simplicity and (2) low cost. Moreover, it "
               "is well established over the years and the data are available "
               "for its behaviour. Typically three types of orifice plates are "
               "available and they are shown in Fig. 7.6."))
    b.append(p("The concentric orifice is the most widely used plate. The "
               "eccentric and segmental orifices are employed to measure the "
               "flows of fluids containing solids. In both cases the bottom "
               "of the hole is located in a way when the bottom of the hole is "
               "at same level inside bottom of the pipe installation. These "
               "two orifice plates need separate calibration, because the "
               "discharge co-efficients differ from that of concentric orifice."))
    b.append(p("The concentric orifice plate is installed in the pipe with its "
               "hole concentric to the pipe. It is a flat metal circular plate "
               "made of steel, stainless steel, phosphor bronze. Its thickness "
               "is only sufficient to withstand the buckling forces caused by "
               "the differential pressure that exists across the plate. The "
               "circular hole is made with 90°, square and sharp edge "
               "upstream. Change of sharp edge will modify the discharge "
               "co-efficient of the orifice meter. It is advisable to replace "
               "the orifice during routine maintenance of the plant for better "
               "accuracy of the measurement."))

    b.append(h4("7.3.1 Orifice Pressure Taps",
                "7.3.1 Orifice Pressure Taps"))
    b.append(p("The pressure taps are necessary to measure the pressure "
               "differential across the orifice plate. There are two taps: one "
               "in upstream and other in downstream called upstream and "
               "downstream pressure taps, respectively. Wear and abrasion of "
               "the sharp edge of the orifice plate modifies the value of the "
               "discharge coefficient and change the calibration of the meter. "
               "Therefore, it is advisable to replace the orifice in regular "
               "interval of time to maintain the accuracy of the system. The "
               "taps are made not very close to the plate, so that orifice "
               "plate can be easily replaceable. Though there are various "
               "taps, only most frequently used taps are discussed here. The "
               "orifice plates are shown in Fig. 7.6."))
    b.append(fig(6, F.fig_f0706()))
    b.append(p("(1) Flange taps: It is constructed so that taps for measuring "
               "differential pressures are integral part of the orifice plate "
               "assembly. The pressure taps are usually located 2.5 cm either "
               "side of the orifice plate. The advantage of the flange taps is "
               "that entire orifice assembly is easily replaceable and the "
               "pressure taps are accurately located."))
    b.append(fig(7, F.fig_f0707()))
    b.append(p("(2) D and D/2 taps: the upstream tap is located at one pipe "
               "diameter D and the downstream tap at D/2."))
    b.append(fig(8, F.fig_f0708()))
    b.append(p("(3) Vena-contracta taps: It is arranged in a way so that the "
               "downstream pressure tap is located at a variable distance from "
               "the orifice, depending on the pipe and orifice size. The "
               "upstream tap is at one pipe diameter and the downstream tap is "
               "at the vena-contracta. In vena-contracta tap the pressure "
               "differential is a maximum for a given flow rate."))
    b.append(fig(9, F.fig_f0709()))

    b.append(h4("7.3.2 Restrictions of Pipe Fittings Adjacent to Orifice Meter",
                "7.3.2 Restrictions of Pipe Fittings Adjacent to Orifice Meter"))
    b.append(p("The discharge co-efficient is experimentally determined on "
               "straight pipe. Flow disturbances in the pipe line adjacent to "
               "orifice alter the value of the discharge co-efficient. "
               "Therefore elbow, pipe bend, tee, valve are not allowed near "
               "the orifice. There should be no fittings closer to five pipe "
               "diameter from the orifice on the downstream. There should not "
               "be any fittings closer than 20 pipe diameters upstream. If the "
               "minimum distance is not feasible, especially in upstream, "
               "flow straightners can be installed. Flow straightners are "
               "bundle of smaller tubes welded inside the pipe."))

    b.append(h4("Units", "Units"))
    b.append(p("P ⇒ N/m<sup>2</sup>; ρ ⇒ kg/m<sup>3</sup>; g ⇒ "
               "m/sec<sup>2</sup>; P/ρg ⇒ metre."))

    b.append(h4("7.4 Flow Nozzle/Dall Tube/Venturi Meter",
                "7.4 Flow Nozzle/Dall Tube/Venturi Meter"))
    b.append(p("The flow nozzle, Dall tube, and venturi meter are shown in "
               "Figs. 7.10, 7.11, and 7.12, respectively."))

    b.append(h4("7.4.1 Flow Nozzle", "7.4.1 Flow Nozzle"))
    b.append(p("The flow nozzle, venturi tube, and Dall flow tube have the "
               "same principle as the orifice. Dall tube is a modified venturi "
               "tube and it has low permanent pressure loss. The flow nozzle "
               "is more expensive than the orifice meter but cheaper than "
               "venturi meter. It is also a variation of venturi in which the "
               "exit section is omitted so that it is similar to an orifice "
               "with a well rounded upstream edge. The upstream tap is at "
               "about one pipe diameter from the entrance to the nozzle. The "
               "downstream tap is made on the pipe opposite to the straight "
               "portion of the nozzle. Flow nozzle is used for high velocity "
               "steam flows and it is dimensionally more stable at high "
               "temperature and velocity than an orifice meter. The permanent "
               "pressure loss in the flow nozzle is same as orifice."))
    b.append(p("The solid particles or bubbles of a gas in flowing fluid do "
               "not stick to the flow restriction and so in this case it is "
               "superior to orifice plate. It has greater working life because "
               "it does not get worn away in the same way as an orifice plate. "
               "Hence it has better measurement accuracy than that of orifice."))
    b.append(fig(10, F.fig_f0710()))

    b.append(h4("7.4.2 Dall Tube", "7.4.2 Dall Tube"))
    b.append(p("A Dall tube is shown in Fig. 7.11. It consists of two conical "
               "reducers inserted into the fluid-carrying pipe. It has a shape "
               "very similar to venturi without throat. The construction of "
               "Dall is much simpler than that of venturi which needs complex "
               "machinery. It is much shorter in length which makes its "
               "insertion into the flow line easier. Its permanent pressure "
               "loss is only 5% of measured pressure differential and thus it "
               "is only half that due to a venturi. So far as maintenance and "
               "operational life are concerned venturi and Dall tube are "
               "similar."))
    b.append(fig(11, F.fig_f0711()))

    b.append(h4("7.4.3 Venturi Meter", "7.4.3 Venturi Meter"))
    b.append(p("Venturi meter is an expensive instrument but offers very good "
               "accuracy (±1%). It is made of cast-iron or steel. The large "
               "venturi tube (Fig. 7.12) is usually made of concrete. Sometimes "
               "the throat is made of bronze. Upstream section has an angle of "
               "20°. Downstream section has an angle of 7°. The pressure taps "
               "are made of piezometer rings so as to average the measurement "
               "around the periphery. The diameter ratio (d/D) for venturi "
               "typically lies between 0.25 and 0.50. It does not need any "
               "maintenance and its working life is very long. It is widely "
               "used in high flow situations such as municipal water system "
               "where large savings of pumping cost are possible due to low "
               "permanent pressure loss across it. The smooth internal shape "
               "of the venturi tube means it is unaffected by solid particles "
               "or gaseous bubbles in flowing fluid and in fact it can measure "
               "the flow of liquid contain slurries. Its ranges are extremely "
               "high. It is possible to measure the water flow rate as high as "
               "1.5 × 10<sup>6</sup> m<sup>3</sup>/hr."))
    b.append(fig(12, F.fig_f0712()))

    b.append(h4("7.5 Pitot Tube", "7.5 Pitot Tube"))
    b.append(p("It measures the velocity at a point in a fluid. It is an "
               "open-channel meter. It is suitable for investigation of flow "
               "around an aerofoil in a wind tunnel or the measurement of "
               "velocity profile in a pipe prior to installation of permanent "
               "flowmeter. Pitot traverses are also used to check axisystemetic "
               "profiles before a permanent meter is commissioned."))

    b.append(h4("7.5.1 The Principle of Operation of a Pitot Tube",
                "7.5.1 The Principle of Operation of a Pitot Tube"))
    b.append(p("If a solid body is held stationary in a pipe in which the fluid "
               "is flowing with a velocity, as the fluid in the pipe approaches "
               "the body, the fluid particles are decelerated until at a point "
               "directly in front of the solid body the velocity of the fluid "
               "is zero. Accompanying the deceleration is an increase in "
               "pressure. It is the process of converting the velocity head to "
               "an additional static head. The velocity of the fluid can be "
               "found by measuring the differential pressure. At the impact "
               "hole or stagnation point, the fluid is brought to rest; this "
               "point therefore has no kinetic energy. A schematic of Pitot "
               "tube is shown in Fig. 7.13."))
    b.append(fig(13, F.fig_f0713()))
    b.append(p("Both the kinetic energy and pressure energy will be present at "
               "the static holes, because fluid is moving at those positions. "
               "Assuming energy conservation and no frictional loss and no "
               "heat loss, we write:"))
    _eqs(b, 7)
    b.append(p("where z<sub>1</sub>, z<sub>2</sub> are the elevation of the "
               "holes above a datum line and g = 9.81 m/s<sup>2</sup>. If "
               "z<sub>1</sub> = z<sub>2</sub> then:"))
    _eqs(b, 8)
    b.append(p("From Eq. (7.6) we write v = √(2ΔP/ρ) where ΔP is the "
               "differential pressure = P<sub>1</sub> − P<sub>2</sub>. "
               "Therefore:"))
    _eqs(b, 9)
    b.append(p("The graph for differential pressure versus velocity of air is "
               "shown in Fig. 7.14. For air at 20°C and pressure P<sub>2</sub> = "
               "10<sup>5</sup> Pa with r = 1.2 kg m⁻³ we obtain:"))
    _eqs(b, 10)
    b.append(p("Thus at v = 10 m/sec, we have:"))
    _eqs(b, 11)
    b.append(p("and at v = 100 m/sec:"))
    _eqs(b, 12)
    b.append(p("Thus, the low value of ΔP/P<sub>2</sub> ratio means that for "
               "v < 100 m/sec, the difference in density between the air at "
               "the stagnation point and static holes is negligible. The error "
               "introduced by considering incompressible fluid is within 1%."))
    b.append(fig(14, F.fig_f0714()))

    b.append(h4("7.5.2 Differential Pressure Transmitter",
                "7.5.2 Differential Pressure Transmitter"))
    b.append(p("Due to low differential pressure, pitot tube must be "
               "accompanied with high output differential pressure transmitter. "
               "The transmitter is made of LVDT sensor or capacitor which "
               "senses the central point deflection of diaphragm capsule. It "
               "gives 4 to 20 mA output for differential pressure. A scheme of "
               "velocity measurement is shown in Fig. 7.15."))
    b.append(fig(15, F.fig_f0715()))
    _B._CUR_LANG[0] = _old_lang
    return "".join(b)
