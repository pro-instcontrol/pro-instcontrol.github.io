# -*- coding: utf-8 -*-
"""FII Unit 7 - Flowmeter (sections 7.6-7.11), bilingual EN/VI prose."""
from fii_common import h4, p, fig
from fii_ch07_data import _eqs
import fiifig07 as F


def body_vi():
    b = []

    # ---------------------------------------------------------------- 7.6
    b.append(h4("7.6 Lưu lượng kế dạng khuỷu ống", "7.6 Elbow Meter"))
    b.append(p("Lưu lượng kế lỗ khoan, ống phun chất lỏng, ống Dall và ống Venturi "
               "đều gây tổn thất áp suất vĩnh viễn trong hệ thống. Lưu lượng kế dạng "
               "khuỷu ống không gây thêm tổn thất nào, vì nó chỉ thay thế một khúc "
               "khuỷu hay đoạn ống cong sẵn có được dùng để đổi hướng dòng chảy. "
               "Một lưu lượng kế dạng khuỷu ống được cho trong Hình 7.16."))
    b.append(fig(16, F.fig_f0716(), lang="vi"))
    b.append(p("Vận tốc, áp suất và độ cao tính từ mốc chuẩn tại các điểm lấy áp trên "
               "bề mặt trong và ngoài của khúc khuỷu 90° có thể được liên hệ bằng "
               "biểu thức sau:"))
    _eqs(b, 13)
    b.append(p("trong đó C<sub>k</sub> là hệ số phụ thuộc vào kích thước và hình dạng "
               "của khúc khuỷu. Giá trị thông thường của C<sub>k</sub> nằm trong khoảng "
               "1.3 đến 3.2. Đơn vị: P tính bằng N/m², ρ tính bằng kg/m³, g tính bằng "
               "m/sec², và P/(ρg) tính bằng mét."))
    b.append(p("Lưu lượng thể tích được biểu diễn như sau:"))
    _eqs(b, 14)
    b.append(p("trong đó A là diện tích mặt cắt ngang của ống (m²). Giá trị của C nằm "
               "trong khoảng 0.56 đến 0.88. Ưu điểm chính của lưu lượng kế dạng khuỷu "
               "ống là tiết kiệm chi phí bơm bổ sung. Nhược điểm chính là mỗi đồng hồ "
               "phải được hiệu chuẩn ngay tại chỗ. Chi phí vận hành thấp thường đủ bù "
               "đắp chi phí hiệu chuẩn. Để đo chính xác, lưu lượng kế cần tối thiểu "
               "20 đến 30 đường kính ống thông suốt phía thượng lưu (nhằm giảm nhiễu "
               "loạn và xoáy); nếu không, phải lắp bộ chỉnh dòng (flow straightners) "
               "để ổn định dòng chảy, như cách làm với lưu lượng kế lỗ khoan."))

    # ---------------------------------------------------------------- 7.7
    b.append(h4("7.7 Rotameter", "7.7 Rotameter"))
    b.append(p("Rotameter là đồng hồ được sử dụng rộng rãi để chỉ thị lưu lượng. Thiết "
               "bị gồm một phao hoặc bob (thường được kỹ sư trong ngành gọi là phao) "
               "nằm trong ống thẳng đứng, trong suốt, có tiết diện tăng dần về phía "
               "đầu ra. Một rotameter được cho trong Hình 7.17."))
    b.append(fig(17, F.fig_f0717(), lang="vi"))
    b.append(p("Chất lỏng đi vào từ đáy chảy qua phao, phao chỉ có thể dịch chuyển theo "
               "phương thẳng đứng. Rotameter luôn được lắp đặt ở vị trí thẳng đứng. "
               "Khi chất lỏng chảy qua đồng hồ, có ba lực tác dụng lên phao: trọng "
               "lượng của phao hướng xuống, lực đẩy nổi hướng lên và lực cản cũng "
               "hướng lên. Ống thẳng đứng của rotameter làm bằng thủy tinh để thiết bị "
               "trở thành dụng cụ quan sát trực tiếp. Rotameter được dùng trong các "
               "ứng dụng mà độ chính xác không phải là mối quan tâm hàng đầu."))
    b.append(p("Ở đây F<sub>d</sub> là lực cản; W là trọng lượng của phao; và "
               "F<sub>b</sub> là lực đẩy nổi tác dụng lên phao."))

    # -------------------------------------------------------------- 7.7.1
    b.append(h4("7.7.1 Nguyên lý hoạt động", "7.7.1 Principle of Operation"))
    b.append(p("Ở một lưu lượng đã cho, phao đứng yên khi trọng lượng của phao được "
               "cân bằng bởi lực đẩy nổi và lực cản. Đây là hệ tự cân bằng. Diện tích "
               "vành khăn giữa phao và ống thẳng đứng thay đổi liên tục theo dịch "
               "chuyển thẳng đứng của phao. Với một chất lỏng nhất định, trọng lượng "
               "và lực đẩy nổi của phao không đổi, do đó lực cản phải được duy trì ở "
               "mức không đổi. Vì tiết diện của phao không đổi, áp suất giảm qua phao "
               "cũng phải không đổi."))
    b.append(p("Khi phao ở một vị trí nhất định ứng với một lưu lượng, chênh áp thay "
               "đổi theo bình phương của lưu lượng. Vì vậy, để giữ chênh áp không đổi "
               "ở một lưu lượng khác, diện tích vành khăn giữa phao và ống thẳng đứng "
               "phải thay đổi. Diện tích thay đổi này được tạo bởi ống thẳng đứng dần "
               "ra. Có thể làm cho vị trí của phao gần như tuyến tính với lưu lượng "
               "bằng cách cho tiết diện ống thay đổi tuyến tính theo chiều cao."))
    b.append(p("Xét dòng chảy không nén được, lưu lượng thể tích được biểu diễn như "
               "sau:"))
    _eqs(b, 15)
    b.append(p("trong đó Q là lưu lượng thể tích (m³/sec); C<sub>d</sub> là hệ số lưu "
               "lượng; A<sub>t</sub> là tiết diện của ống (m²); A<sub>b</sub> là tiết "
               "diện của phao hoặc bob (m²); V<sub>b</sub> là thể tích của phao (m³); "
               "ρ<sub>b</sub> là khối lượng riêng của vật liệu phao (kg/m³); và "
               "ρ<sub>f</sub> là khối lượng riêng của chất lỏng chảy qua (kg/m³)."))
    b.append(p("Nếu giả định hệ số lưu lượng (C<sub>d</sub>) không thay đổi theo vị trí "
               "phao và"))
    _eqs(b, 16)
    b.append(p("thì Eq. (7.9) có thể được đơn giản hóa thành"))
    _eqs(b, 17)
    b.append(p("Nếu tiết diện của ống thẳng đứng thay đổi tuyến tính theo vị trí phao "
               "thì"))
    _eqs(b, 18)
    b.append(p("Rotameter thường có dải đo chính xác 10:1, tốt hơn cảm biến căn bậc "
               "hai. Thiết bị thích hợp để đo lưu lượng của cả chất khí lẫn chất lỏng. "
               "Hơn nữa, phao có cạnh sắc ít nhạy hơn với độ nhớt của chất lỏng thay "
               "đổi theo nhiệt độ."))

    # ---------------------------------------------------------------- 7.8
    b.append(h4("7.8 Đập tràn", "7.8 Weir"))
    b.append(p("Đập tràn là lưu lượng kế kênh hở. Khi cần xác định lưu lượng của chất "
               "lỏng trong một mương hoặc kênh hở như sông hay kênh đào, có thể dùng "
               "đập tràn. Thiết bị được dùng rộng rãi để ước lượng lưu lượng nước "
               "trong kênh hoặc mương phục vụ tưới tiêu."))

    # -------------------------------------------------------------- 7.8.1
    b.append(h4("7.8.1 Nguyên lý hoạt động của đập tràn",
                "7.8.1 Principle of Operation of Weir"))
    b.append(p("Lưu lượng chảy qua đập là hàm của hình dạng đập và cột nước trên đập. "
               "Cột nước (head) được định nghĩa là khoảng cách thẳng đứng giữa đỉnh "
               "đập và mặt chất lỏng ở vùng không bị nhiễu động của dòng thượng lưu."))
    b.append(p("Sơ đồ đập tràn được cho trong Hình 7.18. Đập chữ nhật được cho trong "
               "Hình 7.19. Dòng chất lỏng chảy qua cạnh sắc của đập được cho trong "
               "Hình 7.20. Trong Hình 7.19 và Hình 7.20, H là cột nước trên đập và h "
               "là khoảng cách tính từ mặt nước tự do xuống vị trí tồn tại V<sub>2</sub>."))
    b.append(fig(18, F.fig_f0718(), lang="vi"))
    b.append(fig(19, F.fig_f0719(), lang="vi"))
    b.append(fig(20, F.fig_f0720(), lang="vi"))
    b.append(p("Áp dụng phương trình Bernoulli tại vùng không bị nhiễu động của dòng "
               "thượng lưu và tại đỉnh (cạnh sắc) của đập, ta có:"))
    _eqs(b, 19)
    b.append(p("trong đó V<sub>1</sub> là vận tốc dòng chất lỏng thượng lưu và "
               "V<sub>2</sub> là vận tốc tại đỉnh đập. Do đó "
               "V<sub>1</sub><sup>2</sup>/2 = V<sub>2</sub><sup>2</sup>/2 + gh."))
    b.append(p("Nếu V<sub>1</sub> nhỏ hơn nhiều so với V<sub>2</sub>, ta được:"))
    _eqs(b, 20)
    b.append(p("Lưu lượng lý tưởng qua đập thu được bằng cách tích phân đại lượng "
               "V<sub>2</sub> × dA trên diện tích (A) của mặt phẳng dòng chảy ngay "
               "phía trên đỉnh đập:"))
    _eqs(b, 21)
    b.append(p("Tuy nhiên, lưu lượng thực tế nhỏ hơn lưu lượng lý tưởng do co hẹp "
               "thẳng đứng từ phía trên, tổn thất ma sát và sự hiện diện của dòng "
               "chất lỏng không nằm ngang. Vì vậy, lưu lượng thực tế được cho bởi:"))
    _eqs(b, 22)
    b.append(p("trong đó C<sub>D</sub> là hệ số lưu lượng của đập chữ nhật, nằm trong "
               "khoảng 0.62 đến 0.75. Đập phải sắc thì hệ số này mới có giá trị trong "
               "thời gian dài trước khi lưu lượng kế được hiệu chuẩn lại."))
    b.append(p("Khi lưu lượng nhỏ, đập tam giác (V-notch) phù hợp hơn cho việc đo "
               "lưu lượng. Loại đập này chính xác hơn đập chữ nhật. Một đập V-notch "
               "được cho trong Hình 7.21."))
    b.append(fig(21, F.fig_f0721(), lang="vi"))
    b.append(p("Lưu lượng lý tưởng cho đập V-notch được cho bởi:"))
    _eqs(b, 23)
    b.append(p("với L là chiều rộng của đập. Tuy nhiên, lưu lượng thực tế được cho "
               "bởi:"))
    _eqs(b, 24)
    b.append(p("trong đó C<sub>D</sub> là hệ số lưu lượng nằm trong khoảng 0.58 đến "
               "0.60. Các phương trình (7.13) và (7.15) cho thấy lưu lượng chất lỏng "
               "phụ thuộc vào cột nước H. Cột nước được đo bằng bộ biến đổi dịch "
               "chuyển kích hoạt bởi phao, đặt ở phía thượng lưu. Đập thường được dùng "
               "như một dụng cụ chỉ thị."))

    # ---------------------------------------------------------------- 7.9
    b.append(h4("7.9 Máy phát tốc độ từ trở thay đổi",
                "7.9 Variable Reluctance Tachogenerator"))
    b.append(p("Thiết bị này có thể dùng để đo vận tốc tuyến tính và vận tốc góc. Sức "
               "từ động (mmf) là lực sinh ra từ thông, tương tự như sức điện động "
               "trong mạch điện. Đơn vị của mmf trong hệ SI là Ampere, nhưng được "
               "hiểu cho một cuộn dây một vòng."))
    b.append(p("Độ chống lại việc thiết lập từ thông gọi là từ trở. Về mặt toán học, "
               "từ trở được định nghĩa là:"))
    _eqs(b, 25)
    b.append(p("Sắp xếp lại ta được:"))
    _eqs(b, 26)
    b.append(p("trong đó mmf tính bằng Ampere-vòng và φ (từ thông) tính bằng Weber."))

    # -------------------------------------------------------------- 7.9.1
    b.append(h4("7.9.1 Nguyên lý hoạt động", "7.9.1 Principle of Operation"))
    b.append(p("Nếu từ thông biến đổi theo thời gian φ được liên kết với một vòng của "
               "cuộn dây, thì sức điện động ngược sinh ra trong cuộn được biểu diễn "
               "bằng:"))
    _eqs(b, 27)
    b.append(p("Một máy phát tốc độ từ trở thay đổi được cho trong Hình 7.22. Thiết bị "
               "gồm một bánh răng làm bằng vật liệu sắt từ và một cuộn dây quấn quanh "
               "nam châm vĩnh cửu. Nam châm vĩnh cửu được kéo dài bằng một cực bằng "
               "sắt mềm. Các răng của bánh xe chuyển động rất gần cực đó. Do đó từ "
               "thông liên kết với cuộn dây thay đổi theo thời gian và điện áp được "
               "sinh ra trên cuộn. Tổng từ thông (φ<sub>T</sub>) liên kết với cuộn dây "
               "m vòng được cho bởi:"))
    b.append(fig(22, F.fig_f0722(), lang="vi"))
    _eqs(b, 28)
    b.append(p("Hơn nữa, ta biết rằng khi từ trở nhỏ nhất thì từ thông lớn nhất và "
               "ngược lại. Sự biến đổi của từ thông (φ<sub>T</sub>) theo vị trí góc "
               "(θ) của bánh xe được biểu diễn bằng:"))
    _eqs(b, 29)
    b.append(p("trong đó α là từ thông trung bình, β là biên độ của thành phần từ "
               "thông biến đổi theo thời gian và n là số răng của bánh xe. Sức điện "
               "động cảm ứng được biểu diễn bằng:"))
    _eqs(b, 30)
    b.append(p("Lại có:"))
    _eqs(b, 31)
    b.append(p("và"))
    _eqs(b, 32)
    b.append(p("trong đó ω là vận tốc quay của bánh xe. Do đó:"))
    _eqs(b, 33)
    b.append(p("Khi máy phát tốc độ này được dùng với lưu lượng kế tuabin, vận tốc góc "
               "tỉ lệ với lưu lượng theo ω = k<sub>1</sub>Q, nên sức điện động cảm ứng "
               "trở thành:"))
    _eqs(b, 34)
    b.append(p("trong đó β là biên độ của sự biến đổi góc của từ thông, n là số cánh "
               "và Q là lưu lượng thể tích."))

    # --------------------------------------------------------------- 7.10
    b.append(h4("7.10 Lưu lượng kế tuabin", "7.10 Turbine Flowmeter"))
    b.append(p("Lưu lượng kế tuabin có đầu ra điện trực tiếp. Thiết bị gồm một bánh xe "
               "với nhiều cánh, được lắp bên trong ống dẫn chất lỏng sạch. Sơ đồ lưu "
               "lượng kế tuabin được cho trong Hình 7.23."))
    b.append(fig(23, F.fig_f0723(), lang="vi"))
    b.append(p("Lưu lượng kế tuabin phải được lắp sao cho trục của nó song song với "
               "hướng dòng chảy trong ống. Dòng chất lỏng chảy qua bánh xe làm nó "
               "quay với tốc độ tỉ lệ với lưu lượng thể tích. Bánh xe hoặc cụm cánh "
               "của đồng hồ được cho trong Hình 7.24."))
    b.append(fig(24, F.fig_f0724(), lang="vi"))

    # ------------------------------------------------------------- 7.10.1
    b.append(h4("7.10.1 Cấu tạo", "7.10.1 Construction"))
    b.append(p("Cấu tạo của lưu lượng kế tuabin tương tự như cấu tạo của máy phát tốc "
               "độ từ trở thay đổi. Các cánh hoặc răng được làm bằng vật liệu sắt từ. "
               "Bộ thu từ tính gồm một cuộn dây quấn quanh nam châm vĩnh cửu. Một xung "
               "điện áp thu được ở đầu ra của bộ thu mỗi khi một răng hoặc cánh tuabin "
               "đi qua cuộn thu. Lưu lượng có thể được xác định bằng cách đếm các xung "
               "với một bộ đếm xung."))

    # ------------------------------------------------------------- 7.10.2
    b.append(h4("7.10.2 Lý thuyết", "7.10.2 Theory"))
    b.append(p("Nếu số vòng quay của cánh trong một giây là f và lưu lượng thể tích là "
               "Q, thì f = kQ, trong đó k là độ nhạy của lưu lượng kế. Vì vậy Q có thể "
               "được xác định bằng cách đo f. Tổng thể tích chất lỏng (V<sub>T</sub>) "
               "chảy qua ống trong khoảng thời gian T được biểu diễn như sau:"))
    _eqs(b, 35)
    b.append(p("Tổng số vòng quay của cánh trong thời gian T được biểu diễn như sau:"))
    _eqs(b, 36)
    b.append(p("Do đó tổng số đếm tỉ lệ với tổng thể tích chất lỏng chảy qua. Điện áp "
               "cảm ứng trong bộ thu từ tính có bản chất tuần hoàn, với tần số tỉ lệ "
               "với vận tốc góc của cánh."))
    b.append(p("Giả sử có thể bỏ qua lực cản do ổ bi và ma sát nhớt, vận tốc góc của "
               "rôto (ω) tỉ lệ với lưu lượng thể tích (Q), tức là:"))
    _eqs(b, 37)
    b.append(p("trong đó k<sub>1</sub> là hằng số phụ thuộc vào hình học của cụm cánh. "
               "Vận tốc của chất lỏng u được cho bởi:"))
    _eqs(b, 38)
    b.append(p("trong đó A = Diện tích mặt cắt ống − Diện tích mặt cắt trục − Diện "
               "tích các cánh. Về mặt toán học:"))
    _eqs(b, 39)
    b.append(p("với n là số cánh; t là chiều dày trung bình của chúng; h và d là kích "
               "thước của hệ cánh như trong Hình 7.24. Hơn nữa:"))
    _eqs(b, 40)
    b.append(p("trong đó ω<sub>h</sub> là vận tốc của đầu cánh vuông góc với hướng dòng "
               "chảy trong ống và α là góc vào tại đầu cánh. Lại có:"))
    _eqs(b, 41)
    b.append(p("Tần số của điện áp đầu ra từ bộ thu từ tính được cho bởi:"))
    _eqs(b, 42)
    b.append(p("Do đó cả biên độ và tần số của tín hiệu đầu ra đều thay đổi theo lưu "
               "lượng. Tín hiệu đầu ra của lưu lượng kế được đưa qua bộ tích phân và "
               "bộ kích Schmitt. Khi đó đầu ra là sóng vuông có biên độ không đổi, với "
               "tần số tỉ lệ với lưu lượng."))

    # ------------------------------------------------------------- 7.10.3
    b.append(h4("7.10.3 Đặc điểm nổi bật", "7.10.3 Salient Features"))
    b.append(p("Nếu bánh xe tuabin được lắp trên ổ bi ma sát thấp, độ chính xác đo có "
               "thể đạt tới ±0.1%. Đồng hồ kém bền và kém tin cậy hơn lưu lượng kế "
               "chênh áp dạng tiết lưu. Cánh và ổ bi có thể bị hư hỏng nếu chất lỏng "
               "có chứa hạt rắn. Đồng hồ đắt hơn và cũng gây tổn thất áp suất vĩnh "
               "viễn cho hệ thống đo. Dải đo điển hình thường từ 10% đến 100% giá trị "
               "đầu ra toàn thang. Dưới 10% giá trị toàn thang, ma sát ổ bi làm số đọc "
               "của đồng hồ sai. Lưu lượng kế tuabin đặc biệt dễ mắc sai số lớn khi "
               "chất lỏng đo có chứa đáng kể pha thứ hai. Lưu lượng kế tuabin có chi "
               "phí và thị phần tương tự đồng hồ thể tích dương. Loại trước nhỏ và nhẹ "
               "hơn loại sau. Đồng hồ được ưu tiên cho đo lưu lượng lớn, độ nhớt thấp."))

    # --------------------------------------------------------------- 7.11
    b.append(h4("7.11 Lưu lượng kế điện từ", "7.11 Electromagnetic Flowmeter"))
    b.append(p("Lưu lượng kế điện từ chỉ giới hạn ở việc đo lưu lượng thể tích của "
               "chất lỏng dẫn điện (độ dẫn của chất lỏng phải lớn hơn 10 μ mho cm⁻¹). "
               "Sơ đồ lưu lượng kế điện từ được cho trong Hình 7.25. Thiết bị gồm một "
               "ống trụ bằng thép không gỉ được lắp lớp lót cách điện."))
    b.append(fig(25, F.fig_f0725(), lang="vi"))
    b.append(p("Vật liệu lót điển hình là neoprene, polyterafluroethylene (PTFE) và "
               "polyurethane. Từ trường vuông góc với hướng dòng chảy của chất lỏng "
               "được tạo ra trong ống bằng cách lắp các cuộn dây kích thích ở hai phía "
               "đối diện nhau của đường kính ống. Điện áp cảm ứng trong chất lỏng được "
               "đo bằng hai điện cực cắm vào hai phía đối diện của ống. Đầu điện cực "
               "bằng phẳng với bề mặt bên trong của ống dẫn chất lỏng. Vật liệu chế "
               "tạo điện cực là thép không gỉ, hợp kim platin-iridi, titan và tantan. "
               "Theo định luật cảm ứng điện từ Faraday, điện áp e cảm ứng trên chiều "
               "dài L của chất lỏng đang chảy với vận tốc V trong từ trường có mật độ "
               "từ thông B được cho bởi:"))
    _eqs(b, 43)
    b.append(p("trong đó B (mật độ từ thông) tính bằng Weber/(mét)² hoặc Tesla; L "
               "(khoảng cách giữa hai điện cực hay đường kính trong của ống) tính bằng "
               "mét; V (vận tốc chất lỏng) tính bằng m/sec."))

    # ------------------------------------------------------------- 7.11.1
    b.append(h4("7.11.1 Ưu điểm", "7.11.1 Advantages"))
    b.append(p("Không có vật cản dòng chảy. Do đó không có tổn thất áp suất liên quan "
               "đến phép đo. Thiết bị phù hợp lắp đặt ở những nơi chỉ cho phép sụt áp "
               "rất nhỏ. Việc không có bộ phận bên trong rất hấp dẫn khi đo vận tốc "
               "của chất lỏng ăn mòn và bẩn. Nguyên lý hoạt động không phụ thuộc vào "
               "khối lượng riêng hay độ nhớt của chất lỏng và điện áp đầu ra tỉ lệ với "
               "vận tốc trung bình của chất lỏng. Không gặp khó khăn khi đo dòng chảy "
               "tầng hay rối. Độ chính xác của đồng hồ là ±1% của lưu lượng chỉ thị."))

    # ------------------------------------------------------------- 7.11.2
    b.append(h4("7.11.2 Những xét chung", "7.11.2 General Considerations"))
    b.append(p("Mật độ từ thông (B) liên hệ với cường độ từ trường (H) bằng quan hệ:"))
    _eqs(b, 44)
    b.append(p("trong đó μ gọi là độ thấm tuyệt đối, tính bằng Henry/mét. Độ thấm "
               "tuyệt đối của một vật liệu khác có thể được biểu diễn tương đối so với "
               "độ thấm của không gian tự do bằng:"))
    _eqs(b, 45)
    b.append(p("trong đó μ<sub>0</sub> là độ thấm của không gian tự do, có giá trị "
               "4π × 10⁻⁷ H/m và là một hằng số. μ<sub>r</sub> là đại lượng không thứ "
               "nguyên gọi là độ thấm tương đối; giá trị của nó phụ thuộc vào vật liệu "
               "của chất lỏng."))
    b.append(p("Giống như các dạng lưu lượng kế khác, lưu lượng kế điện từ cần một "
               "đoạn ống thẳng tối thiểu phía thượng lưu của đồng hồ để bảo đảm độ "
               "chính xác đo. Thông thường không cho phép có khúc cong hay phụ tùng "
               "đường ống trong vùng năm đường kính ống phía thượng lưu."))

    # ------------------------------------------------------------- 7.11.3
    b.append(h4("7.11.3 Nhược điểm", "7.11.3 Disadvantages"))
    b.append(p("Lưu lượng kế điện từ cần độ dẫn tối thiểu 10 μ mho cm⁻¹. Vì vậy nó "
               "không phù hợp để đo lưu lượng của chất khí và hydrocarbon lỏng. Thiết "
               "bị phù hợp đo lưu lượng của bùn, miễn là pha lỏng có độ dẫn đủ. Chi phí "
               "mua ban đầu của thiết bị khá cao. Một trong những lý do của chi phí "
               "cao là cần hiệu chuẩn cẩn thận từng thiết bị trong quá trình chế tạo, "
               "vì tính chất của vật liệu từ tính dùng có sự khác biệt đáng kể."))

    # ------------------------------------------------------------- 7.11.4
    b.append(h4("7.11.4 Kích thích từ trường", "7.11.4 Field Excitation"))
    b.append(p("Có ba cách cấp điện cho cuộn tạo từ trường: 1. Dòng một chiều (dc). "
               "2. Dòng xoay chiều (ac) 50 Hz. 3. Dòng một chiều xung."))
    b.append(p("Ba khó khăn thường gặp khi kích thích bằng dc là: 1. Hiệu ứng phân "
               "cực. 2. Hiệu ứng điện hóa. 3. Hiệu ứng nhiệt điện. Tất cả những hiệu "
               "ứng này đều ảnh hưởng đến điện áp đầu ra dc. Có thể khắc phục chúng "
               "bằng cách cấp điện cho cuộn từ trường bằng dòng ac 50 Hz. Trong nhiều "
               "năm, kích thích ac là cách phổ biến nhất. Tín hiệu có thể dễ dàng được "
               "khuếch đại bằng bộ khuếch đại ac có độ khuếch đại cao."))
    b.append(p("Nhược điểm chính của cuộn từ trường cấp điện ac là điện áp đầu ra "
               "chịu nhiễu 50 Hz sinh ra do tác dụng biến áp trong vòng lặp gồm dây "
               "dẫn tín hiệu và đường đi của chất lỏng. Có thể giải quyết vấn đề của "
               "ac và từ trường ac bằng cách cấp điện cho cuộn bằng dòng một chiều "
               "xung hoặc dc ngắt quãng. Đây là dòng một chiều được xung tại các khoảng "
               "thời gian cố định. Từ thông xung và điện áp cảm ứng hay điện áp đầu ra "
               "của lưu lượng kế được cho trong Hình 7.26."))
    b.append(fig(26, F.fig_f0726(), lang="vi"))
    b.append(p("Điện áp đầu ra được cho bởi:"))
    _eqs(b, 46)
    b.append(p("Ở đây từ trường dc được đóng cắt theo dạng sóng vuông giữa một giá trị "
               "nào đó và zero ở tần số 3 đến 6 Hz. Khi từ trường bằng zero, mọi đầu ra "
               "khác zero của lưu lượng kế được coi là sai số. Đó gọi là sai số zero. "
               "Bằng cách lưu giữ sai số zero và trừ nó khỏi đầu ra thu được khi từ "
               "trường được cấp lại lần sau, có thể loại bỏ sai số. (Nguyên lý này "
               "tương tự như việc tự chỉnh zero của đồng hồ vạn năng số khi đầu vào "
               "được nối đất trong chốc lát và điện áp đầu ra khác zero sẽ nạp cho một "
               "tụ điện. Điện áp trên tụ này sau đó được dùng để hiệu chỉnh đầu ra khi "
               "đọc giá trị thật.) Trong thực tế, việc hiệu chỉnh sai số zero được "
               "thực hiện nhiều lần trong mỗi giây."))

    # ------------------------------------------------------------- 7.11.5
    b.append(h4("7.11.5 Lưu lượng kế điện từ với ống kim loại",
                "7.11.5 Electromagnetic Flowmeter with Metal Pipe"))
    b.append(p("Để đo lưu lượng của chất lỏng có độ dẫn cao, dùng ống kim loại không "
               "có lớp lót cách điện. Ví dụ, nếu chất lỏng là thủy ngân thì dùng ống "
               "thép không gỉ. Ở đây độ dẫn của thủy ngân cao hơn nhiều so với thép "
               "không gỉ. Điện cực trong trường hợp này có thể được lắp trên bề mặt "
               "bên ngoài của ống."))

    return "".join(b)


def body_en():
    b = []

    # ---------------------------------------------------------------- 7.6
    b.append(h4("7.6 Elbow Meter", "7.6 Elbow Meter"))
    b.append(p("The orifice meter, flow nozzle, Dall tube, and venturi meter cause "
               "permanent pressure loss in the system. Elbow meter does not introduce "
               "any additional losses in the system, since it simply replaces an "
               "existing elbow or pipe bending that is being used to change the "
               "direction of flow. An elbow meter is shown in Fig. 7.16."))
    b.append(fig(16, F.fig_f0716(), lang="en"))
    b.append(p("Velocity, pressure, and elevation above the datum level for pressure "
               "taps on the inside and outside surfaces of a 90° elbow can be related "
               "by the following expression:"))
    _eqs(b, 13)
    b.append(p("where C<sub>k</sub> is a co-efficient that depends upon the size and "
               "shape of the elbow. Normal value of C<sub>k</sub> ranges from 1.3 to "
               "3.2. Units: P is in N/m², ρ is in kg/m³, g is in m/sec², and P/(ρg) is "
               "in metre."))
    b.append(p("The volume flow rate will be expressed as"))
    _eqs(b, 14)
    b.append(p("where A is the area of cross-section of pipe (in m²). The value of C "
               "ranges from 0.56 to 0.88. The primary advantage of elbow meter is the "
               "saving of extra pumping cost. The primary disadvantage is that each "
               "meter must be calibrated on the site. The low operating cost can "
               "usually justify the calibration cost. The elbow meter requires a "
               "minimum of 20 to 30 pipe diameters of unobstructed upstream flow (to "
               "reduce turbulence and swirl) for accurate measurement, otherwise the "
               "flow straightners are to be installed to stabilise the flow as it is "
               "used in orifice meter."))

    # ---------------------------------------------------------------- 7.7
    b.append(h4("7.7 Rotameter", "7.7 Rotameter"))
    b.append(p("The rotameter is widely used meter for flow rate indication. The "
               "meter consists of a float or bob (typically called by the engineers "
               "in process industry) within a vertical/transparent tube tapered to an "
               "increasing cross-sectional area at the outlet. A rotameter is shown in "
               "Fig. 7.17."))
    b.append(fig(17, F.fig_f0717(), lang="en"))
    b.append(p("The fluid entering through the bottom passes over the float, which is "
               "free to move only in the vertical direction. The rotameter is always "
               "installed in the upright position. When the fluid is flowing through "
               "the meter, three forces are acting on the bob, these are weight of "
               "the bob acting downward, buoyancy force acting upward, and drag force "
               "also acting in the upward direction. Vertical tube of the rotameter "
               "is made of glass to make it a monitoring instrument. Rotameters are "
               "used in applications where accuracy is not of prime concern."))
    b.append(p("Here F<sub>d</sub> is the drag force; W is the weight of the bob; and "
               "F<sub>b</sub> is the buoyancy force acting on the bob."))

    # -------------------------------------------------------------- 7.7.1
    b.append(h4("7.7.1 Principle of Operation",
                "7.7.1 Principle of Operation"))
    b.append(p("For a given flow rate, the float remains stationary, when the weight "
               "of the float is balanced by the buoyancy and drag force. It is an "
               "auto-balancing system. The annular area between the float and the "
               "vertical tube varies continuously with vertical displacement of the "
               "float or bob. For a particular liquid the weight of the float and "
               "buoyancy force are constant, therefore the drag force is to be "
               "maintained at a constant level. Since the area of cross-section of "
               "the float is constant, the pressure drop across it should be "
               "constant."))
    b.append(p("When the float is in particular position for a flow rate, the "
               "differential pressure varies with the square of the flow rate. "
               "Therefore, to keep differential pressure constant for some other "
               "flow rate, the annular area in between the float and the vertical "
               "tube must change. The variable area is provided by the vertical "
               "tapered tube. The position of the float can be made essentially "
               "linear with flow rate by making the area of cross-section of the tube "
               "vary linearly with the vertical height."))
    b.append(p("Considering the incompressible flow, the volume flow rate is "
               "expressed as"))
    _eqs(b, 15)
    b.append(p("where Q is the volume flow rate (m³/sec); C<sub>d</sub> is the "
               "discharge co-efficient; A<sub>t</sub> is the area of cross-section of "
               "the tube (m²); A<sub>b</sub> is the area of cross-section of the float "
               "or bob (m²); V<sub>b</sub> is the volume of the float (m³); ρ<sub>b</sub> "
               "is the density of float material (kg/m³); and ρ<sub>f</sub> is the "
               "density of the flowing fluid (kg/m³)."))
    b.append(p("If we assume that there is no variation of the discharge co-efficient "
               "(C<sub>d</sub>) with float position and if"))
    _eqs(b, 16)
    b.append(p("then Eq. (7.9) can be simplified to"))
    _eqs(b, 17)
    b.append(p("Now if the cross-sectional area of the vertical tube varies linearly "
               "with the float position then"))
    _eqs(b, 18)
    b.append(p("The rotameter usually has an accurate range of 10:1 that is better "
               "than the square root sensor. It is suitable for measurement of flow "
               "rate for both gas and liquid. Moreover, floats with sharp edges are "
               "less sensitive to fluid viscosity that changes with temperature."))

    # ---------------------------------------------------------------- 7.8
    b.append(h4("7.8 Weir", "7.8 Weir"))
    b.append(p("Weir is an open-channel meter. If flow rate of a liquid in an open duct "
               "or channel such as a river or canal is required, a weir can be used. "
               "It is extensively used to get an estimate of flow of water in the "
               "canal or duct for irrigation purposes."))

    # -------------------------------------------------------------- 7.8.1
    b.append(h4("7.8.1 Principle of Operation of Weir",
                "7.8.1 Principle of Operation of Weir"))
    b.append(p("The flow rate over a weir is a function of the weir geometry and of "
               "the weir head. (The weir head is defined as the vertical distance "
               "between the weir crest and the liquid surface in the undisturbed "
               "region of the upstream flow.)"))
    b.append(p("The schematic of weir is shown in Fig. 7.18. The rectangular weir is "
               "shown in Fig. 7.19. Flow of liquid over the sharp edge of weir is "
               "shown in Fig. 7.20. In Figs. 7.19 and 7.20, H is the head on the weir "
               "and h is the distance below the free surface of water where V<sub>2</sub> "
               "exists."))
    b.append(fig(18, F.fig_f0718(), lang="en"))
    b.append(fig(19, F.fig_f0719(), lang="en"))
    b.append(fig(20, F.fig_f0720(), lang="en"))
    b.append(p("Applying Bernoulli’s equation at undisturbed region of upstream flow "
               "and at the crest (sharp edge) of weir, we get"))
    _eqs(b, 19)
    b.append(p("where V<sub>1</sub> is the upstream flow of the liquid and V<sub>2</sub> "
               "is the flow at the crest of the weir. Therefore "
               "V<sub>1</sub><sup>2</sup>/2 = V<sub>2</sub><sup>2</sup>/2 + gh."))
    b.append(p("If V<sub>1</sub> is small compared to V<sub>2</sub>, we get"))
    _eqs(b, 20)
    b.append(p("The ideal flow rate over the weir is obtained by integrating the "
               "quantity V<sub>2</sub> × dA over the area (A) of the flow plane just "
               "above the crest of the weir:"))
    _eqs(b, 21)
    b.append(p("However, the actual flow rate is less than the ideal flow rate due to "
               "vertical contraction from the top, friction loss, and the presence of "
               "liquid flow that is not horizontal. Therefore, the actual flow rate "
               "is given by"))
    _eqs(b, 22)
    b.append(p("where C<sub>D</sub> is the discharge co-efficient of rectangular weir "
               "and it lies between 0.62 and 0.75. The weir must be sharp for this "
               "co-efficient to be valid over a long period of time before the "
               "flowmeter is recalibrated."))
    b.append(p("When the flow rate is low, a triangular (V-notch) weir is more suitable "
               "for measurement of flow. This type of weir is more accurate than the "
               "rectangular weir. A V-notch weir is shown in Fig. 7.21."))
    b.append(fig(21, F.fig_f0721(), lang="en"))
    b.append(p("The ideal flow rate for V-notch weir is given by"))
    _eqs(b, 23)
    b.append(p("where L is the width of the weir. However, the actual flow is given by"))
    _eqs(b, 24)
    b.append(p("where C<sub>D</sub> is the discharge co-efficient that lies between "
               "0.58 and 0.60. Equations (7.13) and (7.15) indicate that the flow rate "
               "of the liquid depends on the head (H). The weir head is measured by a "
               "float activated displacement transducer and it is placed in the "
               "upstream side. It is usually used as an indicating instrument."))

    # ---------------------------------------------------------------- 7.9
    b.append(h4("7.9 Variable Reluctance Tachogenerator",
                "7.9 Variable Reluctance Tachogenerator"))
    b.append(p("It can be used for measurement of linear and angular velocity. "
               "Magnetomotive force (mmf) is the force that causes flux to be "
               "established and it is analogous to the electromotive force for "
               "electric circuits. The unit of mmf in SI units is the Ampere, but it "
               "refers to a coil of one turn."))
    b.append(p("The opposition to the establishment of magnetic flux is called "
               "reluctance. Mathematically, reluctance is defined as"))
    _eqs(b, 25)
    b.append(p("Rearranging we get"))
    _eqs(b, 26)
    b.append(p("where mmf is in Ampere turns and φ (flux) is in Weber."))

    # -------------------------------------------------------------- 7.9.1
    b.append(h4("7.9.1 Principle of Operation",
                "7.9.1 Principle of Operation"))
    b.append(p("If the time-varying flux φ is linked by a single turn of coil, then "
               "the back emf developed in the coil can be expressed as"))
    _eqs(b, 27)
    b.append(p("A variable reluctance tachogenerator is shown in Fig. 7.22. It "
               "consists of toothed wheel that is made of ferromagnetic material and "
               "a coil wound on a permanent magnet. The permanent magnet is extended "
               "by a soft iron pole piece. The teeth of the wheel move in close "
               "proximity to the pole piece. Therefore, the flux linked by the coil "
               "changes with time and voltage is developed across the coil. The total "
               "flux (φ<sub>T</sub>) linked by a coil of m turn is given by"))
    b.append(fig(22, F.fig_f0722(), lang="en"))
    _eqs(b, 28)
    b.append(p("Moreover, we know when the reluctance is minimum, the flux is maximum "
               "and vice versa. The variation of flux (φ<sub>T</sub>) with the angular "
               "position (θ) of the wheel can be expressed as"))
    _eqs(b, 29)
    b.append(p("where α is the mean flux, β is the amplitude of the time-varying flux, "
               "and n is the number of teeth of the wheel. The induced emf can be "
               "expressed by"))
    _eqs(b, 30)
    b.append(p("Again,"))
    _eqs(b, 31)
    b.append(p("and"))
    _eqs(b, 32)
    b.append(p("where ω is the rotational velocity of the wheel. Therefore,"))
    _eqs(b, 33)
    b.append(p("When this tachogenerator is used with a turbine flowmeter, the "
               "angular velocity is proportional to flow rate, ω = k<sub>1</sub>Q, so "
               "the induced emf becomes"))
    _eqs(b, 34)
    b.append(p("where β is the amplitude of angular variation of magnetic flux, n is "
               "the number of blades, and Q is the volume flow rate."))

    # --------------------------------------------------------------- 7.10
    b.append(h4("7.10 Turbine Flowmeter", "7.10 Turbine Flowmeter"))
    b.append(p("It has direct electrical output. This flowmeter consists of a wheel "
               "with multiple blades and it is installed inside the pipe in which "
               "clean fluid is flowing. A schematic of turbine flowmeter is shown in "
               "Fig. 7.23."))
    b.append(fig(23, F.fig_f0723(), lang="en"))
    b.append(p("The turbine meter must be installed along an axis parallel to the "
               "direction of fluid flow in the pipe. The flow of the fluid past the "
               "wheel causes it to rotate at a rate proportional to volume flow rate. "
               "The wheel or blade of the meter is shown in Fig. 7.24."))
    b.append(fig(24, F.fig_f0724(), lang="en"))

    # ------------------------------------------------------------- 7.10.1
    b.append(h4("7.10.1 Construction", "7.10.1 Construction"))
    b.append(p("The construction of a turbine flowmeter is similar to that of the "
               "variable reluctance tachogenerator. The blades or teeth are made of "
               "ferromagnetic material. The magnetic pickup consists of a coil wound "
               "on a permanent magnet. A voltage pulse is obtained at the output of "
               "the pickup whenever a turbine teeth or blade passes the pickup coil. "
               "The flow rate can be determined by measuring the pulses by a pulse "
               "counter."))

    # ------------------------------------------------------------- 7.10.2
    b.append(h4("7.10.2 Theory", "7.10.2 Theory"))
    b.append(p("If the number of rotation of blade per second is ‘f’ and the volume "
               "flow rate is ‘Q’, then f = kQ, where k is the sensitivity of the "
               "flowmeter. So ‘Q’ can be determined by measuring ‘f’. The total volume "
               "of the liquid (V<sub>T</sub>) flown through the pipe over a given time "
               "‘T’ can be expressed as"))
    _eqs(b, 35)
    b.append(p("The total number of rotation of the blade over the time ‘T’ is "
               "expressed as"))
    _eqs(b, 36)
    b.append(p("Therefore the total count will be proportional to the total volume "
               "flow of liquid. The voltage induced in the magnetic pickup will be "
               "periodic in nature whose frequency is proportional to the angular "
               "velocity of blades."))
    b.append(p("Assuming the drag force due to bearing and viscous friction "
               "negligible, the rotor angular velocity (ω) is proportional to the "
               "volume flow rate (Q), that is,"))
    _eqs(b, 37)
    b.append(p("where k<sub>1</sub> is a constant that depends on the geometry of the "
               "blade assembly. The velocity of the fluid ‘u’ is given by"))
    _eqs(b, 38)
    b.append(p("where A = Area of cross-section of the pipe − Area of the cross-section "
               "of hub − Area of the blades. Mathematically,"))
    _eqs(b, 39)
    b.append(p("where n is the number of blades; t is their average thickness; h and "
               "d are the dimensions of the blades system as shown in Fig. 7.24. "
               "Moreover,"))
    _eqs(b, 40)
    b.append(p("where ω<sub>h</sub> is the velocity of the blade tip perpendicular to "
               "the direction of flow of the fluid through the pipe and α is the "
               "inlet angle at the tip. Again,"))
    _eqs(b, 41)
    b.append(p("The frequency of the output voltage from the magnetic pickup is "
               "given by"))
    _eqs(b, 42)
    b.append(p("Therefore, both the amplitude and frequency of the output signal vary "
               "with the flow rate. The flowmeter output signal is passed through an "
               "integrator and Schmitt trigger. Then the output will be a constant "
               "amplitude square wave of frequency proportional to flow rate."))

    # ------------------------------------------------------------- 7.10.3
    b.append(h4("7.10.3 Salient Features", "7.10.3 Salient Features"))
    b.append(p("If a turbine wheel is mounted in low friction bearings, the "
               "measurement accuracy can be as high as ±0.1%. It is less rugged and "
               "reliable than restriction type differential pressure flowmeter. The "
               "blades and bearings can be damaged if solid particles are present in "
               "the liquid. It is more expensive and it also imposes the permanent "
               "pressure loss on the measurement system. The typical range is usually "
               "10% to 100% of full-scale output reading. Below 10% of full-scale "
               "reading, the bearing friction makes the meter reading inaccurate. "
               "Turbine meters are particularly prone to large errors when there is "
               "any significant second phase in the fluid being measured. Turbine "
               "meters have similar cost and market share to positive displacement "
               "meter. The former are smaller and lighter than the latter. It is "
               "preferred for low viscosity, high flow measurement."))

    # --------------------------------------------------------------- 7.11
    b.append(h4("7.11 Electromagnetic Flowmeter",
                "7.11 Electromagnetic Flowmeter"))
    b.append(p("Electromagnetic flowmeter is limited to measuring the volume flow "
               "rate of electrically conductive fluids (the conductivity of fluid "
               "should be greater than 10 μ mho cm⁻¹). The schematic of an "
               "electromagnetic flowmeter is shown in Fig. 7.25. The instrument "
               "consists of a cylindrical tube made of stainless steel fitted with "
               "an insulating liner."))
    b.append(fig(25, F.fig_f0725(), lang="en"))
    b.append(p("The typical lining materials are neoprene, polyterafluroethylene "
               "(PTFE), and polyurethane. A magnetic field that is perpendicular to "
               "the direction of flow of liquid is created in the tube by installing "
               "energised field coils in diametrically opposite side of the pipe. The "
               "voltage induced in the fluid is measured by two electrodes inserted "
               "into the opposite sides of the tube. The ends of the electrodes are "
               "flush with the inner surface of the fluid-carrying pipe. The "
               "materials used for making the electrodes are stainless steel, "
               "platinum iridium alloys, titanium, and tantalum. In accordance with "
               "the Faraday’s law of electromagnetic induction, the voltage ‘e’ "
               "induced across the length ‘L’ of the flowing fluid flowing at a "
               "velocity ‘V’ in a magnetic field of flux density B is given by"))
    _eqs(b, 43)
    b.append(p("where B (flux density) is in Weber/(metre)² or Tesla; L (distance "
               "between the electrodes or inner diameter of the pipe) is in metre; V "
               "(velocity of the fluid) is in metre/sec."))

    # ------------------------------------------------------------- 7.11.1
    b.append(h4("7.11.1 Advantages", "7.11.1 Advantages"))
    b.append(p("There is no obstruction of the fluid flow. Therefore, there is no "
               "pressure loss associated with the measurement. It is suitable for "
               "installation that can tolerate only a small pressure drop. The "
               "absence of any internal part is very attractive for measurement of "
               "velocity of corrosive and dirty fluids. The operating principle is "
               "independent of fluid density and viscosity and the output voltage is "
               "proportional to average velocity of fluid. There is no difficulty of "
               "measurement of either laminar or turbulent flow. It has an accuracy "
               "of ±1% of the indicated flow."))

    # ------------------------------------------------------------- 7.11.2
    b.append(h4("7.11.2 General Considerations",
                "7.11.2 General Considerations"))
    b.append(p("The flux density (B) is related to the magnetic field intensity (H) "
               "by the relation"))
    _eqs(b, 44)
    b.append(p("where μ is called the absolute permeability and is expressed in "
               "Henry/metre. The absolute permeability of another material can be "
               "expressed relative to the permeability of free space by"))
    _eqs(b, 45)
    b.append(p("where μ<sub>0</sub> is the permeability of free space, its value is "
               "4π × 10⁻⁷ H/m, and it is a constant. μ<sub>r</sub> is a dimensionless "
               "quantity called relative permeability and its value depends on the "
               "material of fluid."))
    b.append(p("Like other forms of flowmeter, the electromagnetic flowmeter requires "
               "a minimum length of straight pipe work upstream from the meter in "
               "order to guarantee the accuracy of measurement. No pipe bending or "
               "pipe fitting are usually allowed in five pipe diameter upstream."))

    # ------------------------------------------------------------- 7.11.3
    b.append(h4("7.11.3 Disadvantages", "7.11.3 Disadvantages"))
    b.append(p("The electromagnetic flowmeter requires a minimum conductivity of "
               "10 μ mho cm⁻¹. Therefore, it is not suitable for measurement of flow "
               "of gases and liquid hydrocarbon. It is suitable for measurement of "
               "flow of slurries provided that the liquid phase has adequate "
               "conductivity. The instrument is expensive in terms of initial "
               "purchase cost. One of the reasons for high cost is the need for "
               "careful calibration of each instrument individually during "
               "manufacture as there are considerable variations in the properties of "
               "magnetic materials used."))

    # ------------------------------------------------------------- 7.11.4
    b.append(h4("7.11.4 Field Excitation", "7.11.4 Field Excitation"))
    b.append(p("There are three possible ways of energising the magnetic field coils "
               "and they are as follows: 1. Direct current (dc). 2. Alternating "
               "current (ac) with 50 Hz. 3. Pulsating dc."))
    b.append(p("The three common difficulties faced by dc excitation are: 1. "
               "Polarisation effect. 2. Electrochemical effect. 3. Thermoelectric "
               "effect. All these will influence the dc output voltage. These effects "
               "can be overcome by energising the field coils with an ac of 50 Hz. For "
               "many years ac excitation was most common. Signals can be easily "
               "amplified by high gain ac amplifier."))
    b.append(p("The major disadvantage of ac energised field coil is that the output "
               "voltage is subject to 50 Hz interference voltages generated by the "
               "transformer action in a loop consisting of the signal leads and the "
               "fluid path. The problem of ac and ac magnetic fields can be solved by "
               "energising the coils with pulsating dc or interrupted DC. It is direct "
               "current that is pulsed at a fixed interval. The pulsed magnetic field "
               "and the induced or output voltage of the flowmeter are shown in Fig. "
               "7.26."))
    b.append(fig(26, F.fig_f0726(), lang="en"))
    b.append(p("The output voltage is given by"))
    _eqs(b, 46)
    b.append(p("Here the dc field is switched in a square wave fashion between some "
               "value and zero at frequency of 3 to 6 Hz. When the field is zero, any "
               "non-zero output from the flowmeter is considered to be an error. It is "
               "called a zero error. By storing the zero error and subtracting it from "
               "the output obtained when the field is next applied, the error can be "
               "removed. (The principle is similar to autozeroing of digital "
               "multimeter when the input is momentarily grounded and the non-zero "
               "output voltage charges a capacitor. This capacitor voltage can be "
               "utilised later to correct the output in the case of actual reading.) "
               "In practice, the zero error correction is done several times in a "
               "second."))

    # ------------------------------------------------------------- 7.11.5
    b.append(h4("7.11.5 Electromagnetic Flowmeter with Metal Pipe",
                "7.11.5 Electromagnetic Flowmeter with Metal Pipe"))
    b.append(p("For measurement of flow of liquid that has high conductivity, a metal "
               "pipe without insulating liner is used. For example, if the liquid is "
               "mercury, stainless-steel pipe will be used. Here the conductivity of "
               "mercury is much higher than that of stainless steel. The electrode in "
               "this can be installed on the outside surface of the pipe."))

    return "".join(b)
