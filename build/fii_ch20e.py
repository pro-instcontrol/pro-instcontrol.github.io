# -*- coding: utf-8 -*-
"""FII Unit 20E - Solutions to Problems, Chapter 7 Problems 1-6."""
from fii_common import h4, p, eq


def body_vi():
    b = []
    b.append(h4("Chương 7", "Chapter 7"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("Hãy tính lưu lượng nước chảy qua một đường ống có đường kính "
               "0.1 m qua một lỗ có đường kính 0.05 m. Cột chênh áp đọc được "
               "trên áp kế (manometer) cột thủy ngân cho các điểm lấy áp "
               "vena-contracta là 0.25 m. Nhiệt độ nước chảy là 35°C. Nhiệt độ "
               "của áp kế là 24°C. Nhiệt độ chuẩn dùng để lập bảng dữ liệu là "
               "15°C."))
    b.append(p("Dữ liệu cho:"))
    b.append(p("ρ<sub>35°C</sub> = 997 kg/m<sup>3</sup>"))
    b.append(p("ρ<sub>24°C</sub> = 994 kg/m<sup>3</sup>"))
    b.append(p("ρ<sub>15°C</sub> = 999.8 kg/m<sup>3</sup>"))
    b.append(p("μ<sub>35°C</sub> = 0.06 poise [1 poise = 0.1 N-s/m<sup>2</sup>]"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Tỷ số đường kính ống được cho bởi"))
    b.append(eq("β = d<sub>orifice</sub>/D<sub>pipe</sub> = 0.5"))
    b.append(p("Ta biết lưu lượng thể tích (Q) được biểu diễn là"))
    b.append(eq("Q = K A √(ρ<sub>m</sub> − ρ<sub>f</sub>) √(2gh/ρ<sub>s</sub>)"))
    b.append(p("trong đó Q là lưu lượng thể tích; K là hệ số lưu lượng "
               "(discharge coefficient); A là diện tích mặt cắt ngang của lỗ; "
               "ρ<sub>m</sub> là mật độ chất lỏng trong áp kế (ở đây là thủy "
               "ngân); ρ<sub>f</sub> là mật độ nước trong ống = "
               "ρ<sub>35°C</sub>; ρ<sub>s</sub> là mật độ nước ở nhiệt độ áp kế "
               "= ρ<sub>24°C</sub>; h là chênh lệch độ cao trong các cột thủy "
               "ngân."))
    b.append(p("Bây giờ, diện tích mặt cắt ngang của lỗ là"))
    b.append(eq("A = πd<sup>2</sup>/4 = 0.001963"))
    b.append(p("và mật độ chất lỏng trong áp kế (ở đây là thủy ngân)"))
    b.append(eq("ρ<sub>m</sub> = 13600 kg/m<sup>3</sup>"))
    b.append(p("Do đó,"))
    b.append(eq("Q = 0.015383 K (3)"))
    b.append(p("Số Reynolds (Reynolds number) là"))
    b.append(eq("R<sub>e</sub> = ρVd/μ"))
    b.append(p("hay"))
    b.append(eq("R<sub>e</sub> = ρ<sub>2</sub>Qd/[(πd<sup>2</sup>/4)"
                "μ<sub>35</sub>] = 4.218 × 10<sup>6</sup>Q (4)"))
    b.append(p("Bây giờ, nếu chọn R<sub>e</sub> = 10<sup>4</sup> thì K = 0.6631 "
               "từ bảng trong Phụ lục I và từ Phương trình (3)"))
    b.append(eq("Q = 0.0102 m<sup>3</sup>/sec"))
    b.append(p("Từ Phương trình (4)"))
    b.append(eq("Q = 0.00237 m<sup>3</sup>/sec"))
    b.append(p("Hai giá trị này khác nhau rất nhiều, nên ta chọn R<sub>e</sub> "
               "= 3 × 10<sup>4</sup> và K = 0.6451. Từ Phương trình (3), "
               "Q = 0.00992 m<sup>3</sup>/sec và từ Phương trình (4) "
               "Q = 0.00711 m<sup>3</sup>/sec. Vì vậy ta kết luận lưu lượng là"))
    b.append(eq("Q = 9.923 × 10<sup>−3</sup> m<sup>3</sup>/sec (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("Khí hydro chảy trong một đường ống có đường kính 0.05 m ở áp "
               "suất 9.6 × 10<sup>4</sup> kg/m<sup>2</sup> và 20°C. Nếu ở nhiệt "
               "độ và áp suất đã cho, lưu lượng là 0.493 m<sup>3</sup>/min với "
               "chiều cao cột thủy ngân trên áp kế là 55 cm, hãy tính đường "
               "kính của lỗ. Đã cho rằng"))
    b.append(p("Nhiệt dung riêng γ = 1.4"))
    b.append(p("μ = 0.003 poise"))
    b.append(p("R = 28.81 m/°C"))
    b.append(eq("Y = 1 − [0.41 + 0.35 β<sup>4</sup>] (Δp/γ p<sub>1</sub>) "
                "(rational expansion factor)"))
    b.append(p("β = Tỷ số đường kính ống"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Ta biết thể tích khí được cho bởi"))
    b.append(eq("V = C<sub>f</sub> RT/p"))
    b.append(p("trong đó C<sub>f</sub> là hệ số nén. Trước hết ta xem chất lỏng "
               "là không nén được. Khi đó"))
    b.append(eq("V<sub>s</sub> = V<sub>1</sub> = C<sub>f1</sub> RT<sub>1</sub>/p<sub>1</sub>"))
    b.append(p("Ở đây C<sub>f1</sub> = 1 và T<sub>1</sub> = 293 K. Do đó"))
    b.append(eq("V<sub>s</sub> = V<sub>1</sub> = 28.81 × 293/(9.6 × 10000) "
                "= 0.0879 m<sup>3</sup>/kg"))
    b.append(p("Lưu lượng là"))
    b.append(eq("q = 49.3 × 10<sup>−2</sup> m<sup>3</sup>/min"))
    b.append(eq("= 82.2 × 10<sup>−3</sup> m<sup>3</sup>/sec"))
    b.append(p("Lại có, ta biết rằng"))
    b.append(eq("q = Kβ<sup>2</sup>A<sub>1</sub>Y V<sub>s</sub> "
                "√(ΔP/V<sub>s</sub>) √(2g)"))
    b.append(p("trong đó Y = (Lưu lượng nén được)/(Lưu lượng không nén được). "
               "Bây giờ,"))
    b.append(eq("A<sub>1</sub> = πD<sup>2</sup>/4"))
    b.append(p("Vậy,"))
    b.append(eq("Kβ<sup>2</sup>Y = 0.036"))
    b.append(p("Bây giờ,"))
    b.append(eq("Y = 1 − [0.41 + 0.35 β<sup>4</sup>] "
                "(55 × 13.6/(1.4 × 9.6 × 1000))"))
    b.append(eq("= 1 − 0.0228 (bỏ qua số hạng β<sup>4</sup>)"))
    b.append(eq("= 0.977"))
    b.append(p("hay"))
    b.append(eq("Kβ<sup>2</sup> = 0.0368 (5)"))
    b.append(p("Bây giờ số Reynolds được cho bởi"))
    b.append(eq("R<sub>e</sub> = ρvd/μ = 4ρq/(πμβD) = 7937/β"))
    b.append(p("Trước hết ta chọn giá trị R<sub>e</sub> là 10<sup>4</sup>. Khi "
               "đó β = 0.7937. Từ bảng trong Phụ lục I ta thấy K > 0.7, không "
               "thỏa mãn Phương trình (5). Vì vậy ta chọn R<sub>e</sub> = "
               "3 × 10<sup>4</sup>, khi đó β = 0.26. Từ bảng trong Phụ lục I, "
               "K = 0.61 và rất gần với giá trị thu được từ Phương trình (5). "
               "Do đó ta chọn β = 0.26 và đường kính của lỗ sẽ là β × D, bằng "
               "0.13 m."))
    b.append(eq("d = 0.13 m (Answer)"))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("Một venturimeter (đồng hồ đo lưu lượng Venturi) được dùng để "
               "đo lưu lượng nước trong một đường ống có đường kính D = 0.20 m. "
               "Lưu lượng lớn nhất là 2136 m<sup>3</sup>/min. Có sẵn các venturi "
               "với đường kính cổ là 0.10 m, 0.12 m và 0.14 m."))
    b.append(p("(a) Hãy chọn venturimeter phù hợp nhất, giả sử áp suất chênh "
               "lệch ở lưu lượng lớn nhất là 918 kg/m<sup>2</sup>."))
    b.append(p("(b) Hãy tính giá trị chính xác của áp suất chênh lệch sinh ra "
               "trên venturi đã chọn ở lưu lượng lớn nhất."))
    b.append(p("Đã cho rằng"))
    b.append(eq("C<sub>d</sub> (hệ số lưu lượng) = 0.990 − 0.02 (d/D)<sup>4</sup>"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) Lưu lượng lớn nhất là 2136 m<sup>3</sup>/min hay "
               "356 m<sup>3</sup>/sec. Lưu lượng thực được cho bởi"))
    b.append(eq("Q<sub>act</sub> = C<sub>d</sub>A<sub>2</sub> "
                "√[2(P<sub>1</sub> − P<sub>2</sub>)/(ρ(1 − β<sup>4</sup>))]"))
    b.append(p("Đối với bài toán này, ρ = 1000 kg/m<sup>3</sup>, A<sub>2</sub> "
               "là diện tích mặt cắt ngang của cổ venturi, β là tỷ số giữa "
               "đường kính cổ venturi và đường kính ống. P<sub>1</sub> và "
               "P<sub>2</sub> là áp suất thượng lưu và hạ lưu. Ở đây, "
               "ρ = 1000 kg/m<sup>3</sup>."))
    b.append(p("Trường hợp I: C<sub>d</sub> = 0.988 (với d = 0.10 m)"))
    b.append(eq("Q<sub>1</sub> = 340 m<sup>3</sup>/sec"))
    b.append(p("Trường hợp II: C<sub>d</sub> = 0.987 (với d = 0.12 m)"))
    b.append(eq("Q<sub>2</sub> = 507.6 m<sup>3</sup>/sec"))
    b.append(p("Trường hợp III: C<sub>d</sub> = 0.985 (với d = 0.14 m)"))
    b.append(eq("Q<sub>3</sub> = 737 m<sup>3</sup>/sec"))
    b.append(p("Như vậy, venturi có đường kính cổ 0.10 m cho kết quả đọc đúng "
               "nhất."))
    b.append(p("(c) Đối với trường hợp này,"))
    b.append(eq("3.56 × 10<sup>4</sup> = (0.988/0.968) × π × 25 "
                "× √(2ΔPg)"))
    b.append(eq("(ΔP)<sub>max</sub> = 1006.1 kg/m<sup>2</sup> (Answer)"))

    b.append(p("<b>Problem 4</b>"))
    b.append(p("Một ống venturi được dùng để đo lưu lượng nước lớn nhất là "
               "3.7859 kg/sec hay 0.0037859 m<sup>3</sup>/sec. Số Reynolds của "
               "dòng chảy tại cổ phải ít nhất là 10<sup>5</sup>. Hãy xác định "
               "kích thước của venturi và phạm vi lớn nhất của áp suất chênh "
               "lệch."))
    b.append(p("Dữ liệu cho:"))
    b.append(p("ρ<sub>water</sub> = 1000 kg/m<sup>3</sup>"))
    b.append(p("μ = 0.0116 poise = 0.0116 × 0.1 = 0.00116 Pascal-sec"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Bây giờ số Reynolds phải là R<sub>e</sub> ≥ 10<sup>5</sup>. Lại "
               "có,"))
    b.append(eq("R<sub>e</sub> = ρvd/μ = 4ρQ/(πdμ) = 4m/(πdμ)"))
    b.append(p("hay"))
    b.append(eq("4m/(πdμ) ≥ 10<sup>5</sup>"))
    b.append(p("Vậy"))
    b.append(eq("d<sub>max</sub> = 4m/(πμ × 10<sup>5</sup>)"))
    b.append(eq("= (4 × 3.7859)/(π × 0.00116 × 10<sup>5</sup>) "
                "= 4.15 × 10<sup>−2</sup> m"))
    b.append(p("Từ bảng ta thấy β = 0.5 và dưới 4.15 cm, 'd' có thể nhận các "
               "giá trị 2.5 cm và 1.25 cm. Ta chọn d = 2.5 cm và D = 5 cm. "
               "Như vậy số Reynolds nằm trong khoảng từ 10<sup>5</sup> đến "
               "3 × 10<sup>5</sup>. Ta thấy hệ số lưu lượng C = 0.976, là giá "
               "trị khá hợp lý. Với d = 2.5 ta tìm được"))
    b.append(eq("R<sub>e</sub> = 4 × 3.7859/(π × 0.025 × 0.00116) "
                "= 1.662 × 10<sup>5</sup>"))
    b.append(p("Như vậy, lựa chọn đường kính venturi là 2.5 cm hay 0.025 m. "
               "Bây giờ,"))
    b.append(eq("Q = C A<sub>2</sub> √(2gΔP/ρ)/√(1 − β<sup>4</sup>)"))
    b.append(eq("= [0.976 × π × (0.025)<sup>2</sup> × "
                "√(2 × 9.80 × ΔP)]/[4√(1 − (0.5)<sup>4</sup>) × √1000]"))
    b.append(p("Lại biết rằng lưu lượng thể tích "
               "Q<sub>maximum</sub> = 0.0037859 m<sup>3</sup>/sec. Do đó,"))
    b.append(eq("(ΔP)<sub>maximum</sub> = 2.92 K Pascal (Answer)"))

    b.append(p("<b>Problem 5</b>"))
    b.append(p("Cần đo phân bố vận tốc trước khi lắp đặt một lưu lượng kế "
               "vĩnh cửu trong một đường ống. Vận tốc trung bình của một chất "
               "lỏng không nén được ở áp suất cao chảy trong ống được đo bằng "
               "một ống Pitot. Ở lưu lượng lớn nhất, áp suất chênh lệch trung "
               "bình được ghi nhận là 310 Pa."))
    b.append(p("Dữ liệu cho:"))
    b.append(p("Đường kính ống = 0.18 m"))
    b.append(p("Mật độ chất lỏng = 6 kg/m<sup>3</sup>"))
    b.append(p("Độ nhớt của khí = 5.0 × 10<sup>−3</sup> Pa-sec"))
    b.append(p("Bây giờ"))
    b.append(p("(a) Hãy tính vận tốc trung bình của khí ở lưu lượng lớn nhất."))
    b.append(p("(b) Hãy tính lưu lượng khối lượng lớn nhất."))
    b.append(p("(c) Hãy tính số Reynolds ở lưu lượng lớn nhất."))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) Giả sử có bảo toàn năng lượng và không có tổn thất do ma "
               "sát hay nhiệt, tổng của áp suất, động năng và thế năng tại vị "
               "trí các lỗ tĩnh bằng nhau. Vì động năng tại lỗ va chạm bằng "
               "không, ta có thể viết"))
    b.append(eq("p<sub>1</sub>/ρ + 0 + gZ<sub>1</sub> = p<sub>2</sub>/ρ "
                "+ v<sup>2</sup>/2 + gZ<sub>2</sub>"))
    b.append(p("trong đó Z<sub>1</sub> và Z<sub>2</sub> là độ cao của các lỗ "
               "so với đường chuẩn. Ở đây Z<sub>1</sub> = Z<sub>2</sub>. Do đó "
               "ta có thể viết"))
    b.append(eq("v = √[2(p<sub>1</sub> − p<sub>2</sub>)/ρ]"))
    b.append(p("Vậy vận tốc trung bình là"))
    b.append(eq("v = 10.16 m/s (Answer)"))
    b.append(p("(b) Lưu lượng khối lượng lớn nhất được cho bởi"))
    b.append(eq("m = (vA)ρ"))
    b.append(p("trong đó (vA) là lưu lượng thể tích. Do đó"))
    b.append(eq("m = v × πD<sup>2</sup>/4 × ρ (với D = 0.18 m)"))
    b.append(eq("m = 1.55 kg/s (Answer)"))
    b.append(p("(c) Số Reynolds được cho bởi"))
    b.append(eq("R = ρvD/μ (trong đó μ là độ nhớt)"))
    b.append(eq("= 6 × 10.16 × 0.18/(5 × 10<sup>−5</sup>)"))
    b.append(eq("R = 21.94 × 10<sup>4</sup> (Answer)"))

    b.append(p("<b>Problem 6</b>"))
    b.append(p("Một lưu lượng kế tuabin gồm một rôto với sáu cánh được đặt "
               "trong dòng chất lỏng, trục quay của rôto song song với hướng "
               "chảy. Các cánh quay với vận tốc góc ω rad/sec, trong đó "
               "ω = 4.2 × 10<sup>4</sup> Q, với Q m<sup>3</sup>/sec là lưu "
               "lượng thể tích của chất lỏng. Tổng từ thông φ<sub>T</sub> liên "
               "kết với cuộn dây của bộ chuyển đổi từ tính được cho bởi"))
    b.append(eq("φ<sub>T</sub> = 4.637 + 0.92 cos (6θ) milliwebers"))
    b.append(p("trong đó θ là góc giữa cụm cánh và bộ chuyển đổi. Lưu lượng kế "
               "có thể đo các lưu lượng trong khoảng từ 0.22 × 10<sup>−3</sup> "
               "m<sup>3</sup>/sec đến 3.74 × 10<sup>−3</sup> m<sup>3</sup>/sec. "
               "Hãy tìm biên độ và tần số của tín hiệu đầu ra từ bộ chuyển đổi "
               "ở lưu lượng nhỏ nhất và lớn nhất."))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Ta có thể viết"))
    b.append(eq("φ<sub>T</sub>(θ) = α + β cos(nθ)"))
    b.append(p("trong đó α là từ thông trung bình, β là biên độ của sự thay "
               "đổi từ thông và n là số cánh. Bây giờ,"))
    b.append(eq("E = −dφ<sub>T</sub>/dt = −(dφ<sub>T</sub>/dθ)(dθ/dt)"))
    b.append(eq("dφ<sub>T</sub>/dθ = −βn sin(nθ)"))
    b.append(eq("dθ/dt = ω (vận tốc góc)"))
    b.append(p("và"))
    b.append(eq("θ = ωt (giả sử θ = 0 tại t = 0)"))
    b.append(p("Như vậy,"))
    b.append(eq("E = βnω sin(nωt)"))
    b.append(p("Ngoài ra,"))
    b.append(eq("Amplitude = βnω"))
    b.append(eq("Frequency = nω/(2π)"))
    b.append(p("Ở lưu lượng nhỏ nhất"))
    b.append(eq("ω = 4.2 × 10<sup>4</sup> × 0.22 × 10<sup>−3</sup>"))
    b.append(eq("= 9.24 rad/s"))
    b.append(p("Do đó"))
    b.append(eq("Amplitude = 0.92 × 6 × 9.24 = 51 mV (Answer)"))
    b.append(eq("Frequency = 6 × 9.24/(2π) = 8.82 Hz (Answer)"))
    b.append(p("Ở lưu lượng lớn nhất"))
    b.append(eq("ω = 4.2 × 10<sup>4</sup> × 3.74 × 10<sup>−3</sup>"))
    b.append(eq("= 157.1 rad/sec"))
    b.append(p("Do đó"))
    b.append(eq("Amplitude = 867.2 mV (Answer)"))
    b.append(eq("Frequency = 150 Hz (Answer)"))

    return "".join(b)


def body_en():
    b = []
    b.append(h4("Chapter 7", "Chapter 7"))

    b.append(p("<b>Problem 1</b>"))
    b.append(p("Calculate the flow rate of water flowing through a pipe of "
               "diameter 0.1 m by an orifice with hole diameter of 0.05 m. The "
               "differential head read over a mercury column manometer for "
               "vena-contracta taps is 0.25 m. The flowing water temperature "
               "is 35°C. Manometer temperature is 24°C. The standard "
               "temperature at which the data derived is 15°C."))
    b.append(p("Data given:"))
    b.append(p("ρ<sub>35°C</sub> = 997 kg/m<sup>3</sup>"))
    b.append(p("ρ<sub>24°C</sub> = 994 kg/m<sup>3</sup>"))
    b.append(p("ρ<sub>15°C</sub> = 999.8 kg/m<sup>3</sup>"))
    b.append(p("μ<sub>35°C</sub> = 0.06 poise [1 poise = 0.1 N-s/m<sup>2</sup>]"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("The pipe diameter ratio is given by"))
    b.append(eq("β = d<sub>orifice</sub>/D<sub>pipe</sub> = 0.5"))
    b.append(p("We know the volume flow rate (Q) is expressed as"))
    b.append(eq("Q = K A √(ρ<sub>m</sub> − ρ<sub>f</sub>) √(2gh/ρ<sub>s</sub>)"))
    b.append(p("where Q is the volumetric flow rate; K is the discharge "
               "coefficient; A is the cross-sectional area of orifice; "
               "ρ<sub>m</sub> is the density of manometer liquid (here it is "
               "mercury); ρ<sub>f</sub> is the density of water in the pipe = "
               "ρ<sub>35°C</sub>; ρ<sub>s</sub> is the density of water at "
               "manometer temperature = ρ<sub>24°C</sub>; h is the difference "
               "of height in the mercury columns."))
    b.append(p("Now, the area of cross-section of orifice is"))
    b.append(eq("A = πd<sup>2</sup>/4 = 0.001963"))
    b.append(p("and density of manometer liquid (here it is mercury)"))
    b.append(eq("ρ<sub>m</sub> = 13600 kg/m<sup>3</sup>"))
    b.append(p("Therefore,"))
    b.append(eq("Q = 0.015383 K (3)"))
    b.append(p("The Reynolds' number is"))
    b.append(eq("R<sub>e</sub> = ρVd/μ"))
    b.append(p("or"))
    b.append(eq("R<sub>e</sub> = ρ<sub>2</sub>Qd/[(πd<sup>2</sup>/4)"
                "μ<sub>35</sub>] = 4.218 × 10<sup>6</sup>Q (4)"))
    b.append(p("Now, if we choose R<sub>e</sub> = 10<sup>4</sup>, then K = 0.6631 "
               "from the table in Appendix I and from Eq. (3)"))
    b.append(eq("Q = 0.0102 m<sup>3</sup>/sec"))
    b.append(p("From Eq. (4)"))
    b.append(eq("Q = 0.00237 m<sup>3</sup>/sec"))
    b.append(p("They are widely different, so we choose R<sub>e</sub> = "
               "3 × 10<sup>4</sup> and K = 0.6451. From Eq. (3), "
               "Q = 0.00992 m<sup>3</sup>/sec and from Eq. (4) "
               "Q = 0.00711 m<sup>3</sup>/sec. Hence we conclude that the flow "
               "rate is"))
    b.append(eq("Q = 9.923 × 10<sup>−3</sup> m<sup>3</sup>/sec (Answer)"))

    b.append(p("<b>Problem 2</b>"))
    b.append(p("Hydrogen flows in a pipe of diameter 0.05 m at pressure of "
               "9.6 × 10<sup>4</sup> kg/m<sup>2</sup> and 20°C. If at the given "
               "temperature and pressure, flow rate is 0.493 m<sup>3</sup>/min "
               "with a manometer height of 55 cm of mercury, calculate the "
               "orifice diameter. It is given that"))
    b.append(p("Specific heat γ = 1.4"))
    b.append(p("μ = 0.003 poise"))
    b.append(p("R = 28.81 m/°C"))
    b.append(eq("Rational expansion factor Y = 1 − [0.41 + 0.35 β<sup>4</sup>] "
                "(Δp/γ p<sub>1</sub>)"))
    b.append(p("β = Pipe diameter ratio"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("We know that volume of gas is given by"))
    b.append(eq("V = C<sub>f</sub> RT/p"))
    b.append(p("where C<sub>f</sub> is the compressibility factor. At first let "
               "us consider the fluid to be incompressible. Then"))
    b.append(eq("V<sub>s</sub> = V<sub>1</sub> = C<sub>f1</sub> RT<sub>1</sub>/p<sub>1</sub>"))
    b.append(p("Here C<sub>f1</sub> = 1 and T<sub>1</sub> = 293 K. Therefore"))
    b.append(eq("V<sub>s</sub> = V<sub>1</sub> = 28.81 × 293/(9.6 × 10000) "
                "= 0.0879 m<sup>3</sup>/kg"))
    b.append(p("The flow rate"))
    b.append(eq("q = 49.3 × 10<sup>−2</sup> m<sup>3</sup>/min"))
    b.append(eq("= 82.2 × 10<sup>−3</sup> m<sup>3</sup>/sec"))
    b.append(p("Now also we know that"))
    b.append(eq("q = Kβ<sup>2</sup>A<sub>1</sub>Y V<sub>s</sub> "
                "√(ΔP/V<sub>s</sub>) √(2g)"))
    b.append(p("where Y = (Compressible flow rate)/(Incompressible flow rate). "
               "Now,"))
    b.append(eq("A<sub>1</sub> = πD<sup>2</sup>/4"))
    b.append(p("So,"))
    b.append(eq("Kβ<sup>2</sup>Y = 0.036"))
    b.append(p("Now,"))
    b.append(eq("Y = 1 − [0.41 + 0.35 β<sup>4</sup>] "
                "(55 × 13.6/(1.4 × 9.6 × 1000))"))
    b.append(eq("= 1 − 0.0228 (neglecting β<sup>4</sup> term)"))
    b.append(eq("= 0.977"))
    b.append(p("or"))
    b.append(eq("Kβ<sup>2</sup> = 0.0368 (5)"))
    b.append(p("Now Reynolds number is given by"))
    b.append(eq("R<sub>e</sub> = ρvd/μ = 4ρq/(πμβD) = 7937/β"))
    b.append(p("Now we first choose a value of R<sub>e</sub> as 10<sup>4</sup>. "
               "Then β = 0.7937. From the table in Appendix I we find K > 0.7 "
               "which does not satisfy Eq. (5). Hence we choose R<sub>e</sub> = "
               "3 × 10<sup>4</sup>, where β = 0.26. From the table in Appendix "
               "I, K = 0.61 and it is very close to the value obtained by Eq. "
               "(5). Therefore, we choose β = 0.26 and the diameter of the "
               "orifice will be β × D, which is equal to 0.13 m."))
    b.append(eq("d = 0.13 m (Answer)"))

    b.append(p("<b>Problem 3</b>"))
    b.append(p("A venturimeter is to be used to measure the flow rate of water "
               "in a pipe of diameter D = 0.20 m. The maximum flow rate is "
               "2136 m<sup>3</sup>/min. Venturis with throat diameters of "
               "0.10 m, 0.12 m, and 0.14 m are available."))
    b.append(p("(a) Choose the most suitable venturimeter, assuming that the "
               "differential pressure at maximum flow is 918 kg/m<sup>2</sup>."))
    b.append(p("(b) Calculate the accurate value of the differential pressure "
               "developed across the chosen venturi at maximum flow rate."))
    b.append(p("It is given that"))
    b.append(eq("C<sub>d</sub> (discharge co-efficient) = 0.990 − "
                "0.02 (d/D)<sup>4</sup>"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) The maximum flow rate is 2136 m<sup>3</sup>/min or "
               "356 m<sup>3</sup>/sec. The actual flow rate is given by"))
    b.append(eq("Q<sub>act</sub> = C<sub>d</sub>A<sub>2</sub> "
                "√[2(P<sub>1</sub> − P<sub>2</sub>)/(ρ(1 − β<sup>4</sup>))]"))
    b.append(p("For this particular problem, ρ = 1000 kg/m<sup>3</sup>, "
               "A<sub>2</sub> is the area of cross-section of the venturi "
               "throat, β is the ratio of the diameter of venture throat and "
               "that of pipe. P<sub>1</sub> and P<sub>2</sub> are the upstream "
               "and downstream pressures. Here, ρ = 1000 kg/m<sup>3</sup>."))
    b.append(p("Case I: C<sub>d</sub> = 0.988 (for d = 0.10 m)"))
    b.append(eq("Q<sub>1</sub> = 340 m<sup>3</sup>/sec"))
    b.append(p("Case II: C<sub>d</sub> = 0.987 (for d = 0.12 m)"))
    b.append(eq("Q<sub>2</sub> = 507.6 m<sup>3</sup>/sec"))
    b.append(p("Case III: C<sub>d</sub> = 0.985 (for d = 0.14 m)"))
    b.append(eq("Q<sub>3</sub> = 737 m<sup>3</sup>/sec"))
    b.append(p("Thus, the venturi with the throat diameter of 0.10 m gives the "
               "most correct reading."))
    b.append(p("(c) For this case,"))
    b.append(eq("3.56 × 10<sup>4</sup> = (0.988/0.968) × π × 25 "
                "× √(2ΔPg)"))
    b.append(eq("(ΔP)<sub>max</sub> = 1006.1 kg/m<sup>2</sup> (Answer)"))

    b.append(p("<b>Problem 4</b>"))
    b.append(p("A venturi tube is to be used to measure a maximum flow rate of "
               "water of 3.7859 kg/sec or 0.0037859 m<sup>3</sup>/sec. The "
               "Reynolds number of flow at the throat is to be at least "
               "10<sup>5</sup>. Determine the size of the venturi and the "
               "maximum range of the differential pressure."))
    b.append(p("Data given:"))
    b.append(p("ρ<sub>water</sub> = 1000 kg/m<sup>3</sup>"))
    b.append(p("μ = 0.0116 poise = 0.0116 × 0.1 = 0.00116 Pascal-sec"))
    b.append(p("<b>Solution:</b>"))
    b.append(p("Now the Reynolds number should be R<sub>e</sub> ≥ 10<sup>5</sup>. "
               "Again,"))
    b.append(eq("R<sub>e</sub> = ρvd/μ = 4ρQ/(πdμ) = 4m/(πdμ)"))
    b.append(p("or"))
    b.append(eq("4m/(πdμ) ≥ 10<sup>5</sup>"))
    b.append(p("So"))
    b.append(eq("d<sub>max</sub> = 4m/(πμ × 10<sup>5</sup>)"))
    b.append(eq("= (4 × 3.7859)/(π × 0.00116 × 10<sup>5</sup>) "
                "= 4.15 × 10<sup>−2</sup> m"))
    b.append(p("From the table we see that β = 0.5 and below 4.15 cm 'd' can "
               "have values 2.5 cm and 1.25 cm. We choose d = 2.5 cm and "
               "D = 5 cm. Thus, the Reynolds number lies within 10<sup>5</sup> "
               "and 3 × 10<sup>5</sup>. We find that discharge coefficient "
               "C = 0.976 which is quite reasonable. For d = 2.5 we find"))
    b.append(eq("R<sub>e</sub> = 4 × 3.7859/(π × 0.025 × 0.00116) "
                "= 1.662 × 10<sup>5</sup>"))
    b.append(p("Thus, the choice of the venturi diameter is 2.5 cm or 0.025 m. "
               "Now,"))
    b.append(eq("Q = C A<sub>2</sub> √(2gΔP/ρ)/√(1 − β<sup>4</sup>)"))
    b.append(eq("= [0.976 × π × (0.025)<sup>2</sup> × "
                "√(2 × 9.80 × ΔP)]/[4√(1 − (0.5)<sup>4</sup>) × √1000]"))
    b.append(p("Again, we know that volume flow rate "
               "Q<sub>maximum</sub> = 0.0037859 m<sup>3</sup>/sec. Therefore,"))
    b.append(eq("(ΔP)<sub>maximum</sub> = 2.92 K Pascal (Answer)"))

    b.append(p("<b>Problem 5</b>"))
    b.append(p("A measurement of the velocity profile prior to the installation "
               "of a permanent flowmeter in a pipe is needed. The mean velocity "
               "of a high pressure incompressible fluid through the pipe is "
               "measured using a pitot tube. At maximum flow rate the mean "
               "differential pressure was found to be 310 Pa."))
    b.append(p("Data given:"))
    b.append(p("Diameter of pipe = 0.18 m"))
    b.append(p("Density of fluid = 6 kg/m<sup>3</sup>"))
    b.append(p("Viscosity of gas = 5.0 × 10<sup>−3</sup> Pa-sec"))
    b.append(p("Now"))
    b.append(p("(a) Calculate the mean velocity of the gas at maximum flow rate."))
    b.append(p("(b) Calculate the maximum mass flow rate."))
    b.append(p("(c) Calculate the Reynolds number at maximum flow rate."))
    b.append(p("<b>Solution:</b>"))
    b.append(p("(a) Assuming energy conservation and no frictional or heat "
               "losses, the sums of pressure, kinetic and potential energies "
               "at the impact of the static holes are equal. Since the kinetic "
               "energy at the impact hole is zero. We can write"))
    b.append(eq("p<sub>1</sub>/ρ + 0 + gZ<sub>1</sub> = p<sub>2</sub>/ρ "
                "+ v<sup>2</sup>/2 + gZ<sub>2</sub>"))
    b.append(p("where Z<sub>1</sub> and Z<sub>2</sub> are elevation of the holes "
               "above datum line. Here Z<sub>1</sub> = Z<sub>2</sub>. Hence, we "
               "can write"))
    b.append(eq("v = √[2(p<sub>1</sub> − p<sub>2</sub>)/ρ]"))
    b.append(p("Therefore, the mean velocity is given by"))
    b.append(eq("v = 10.16 m/s (Answer)"))
    b.append(p("(b) The maximum mass flow rate is given by"))
    b.append(eq("m = (vA)ρ"))
    b.append(p("where (vA) is the volume flow rate. Therefore"))
    b.append(eq("m = v × πD<sup>2</sup>/4 × ρ (where D = 0.18 m)"))
    b.append(eq("m = 1.55 kg/s (Answer)"))
    b.append(p("(c) The Reynolds number is given by"))
    b.append(eq("R = ρvD/μ (where μ is the viscosity)"))
    b.append(eq("= 6 × 10.16 × 0.18/(5 × 10<sup>−5</sup>)"))
    b.append(eq("R = 21.94 × 10<sup>4</sup> (Answer)"))

    b.append(p("<b>Problem 6</b>"))
    b.append(p("A turbine flowmeter consisting of a rotor with six blades is "
               "suspended in the fluid stream, the axis of the rotation of the "
               "rotor being parallel to the direction of flow. The blades are "
               "rotating at an angular velocity of ω rad/sec, where "
               "ω = 4.2 × 10<sup>4</sup> Q, Q m<sup>3</sup>/sec being the "
               "volume flow rate of the fluid. The total flux φ<sub>T</sub> "
               "linked by the coil of the magnetic transducer is given by"))
    b.append(eq("φ<sub>T</sub> = 4.637 + 0.92 cos (6θ) milliwebers"))
    b.append(p("where θ is the angle between the blade assembly and the "
               "transducer. The flowmeter can measure flow rates ranging "
               "between 0.22 × 10<sup>−3</sup> m<sup>3</sup>/sec and "
               "3.74 × 10<sup>−3</sup> m<sup>3</sup>/sec. Find the amplitude "
               "and frequency of the transducer output signal at minimum and "
               "maximum flow rates."))
    b.append(p("<b>Solution:</b>"))
    b.append(p("We can write"))
    b.append(eq("φ<sub>T</sub>(θ) = α + β cos(nθ)"))
    b.append(p("where α is the mean flux, β is the amplitude of the flux "
               "variation, and n is the number of blades. Now"))
    b.append(eq("E = −dφ<sub>T</sub>/dt = −(dφ<sub>T</sub>/dθ)(dθ/dt)"))
    b.append(eq("dφ<sub>T</sub>/dθ = −βn sin(nθ)"))
    b.append(eq("dθ/dt = ω (angular velocity)"))
    b.append(p("and"))
    b.append(eq("θ = ωt (assuming θ = 0 at t = 0)"))
    b.append(p("Thus,"))
    b.append(eq("E = βnω sin(nωt)"))
    b.append(p("Also,"))
    b.append(eq("Amplitude = βnω"))
    b.append(eq("Frequency = nω/(2π)"))
    b.append(p("For minimum flow rate"))
    b.append(eq("ω = 4.2 × 10<sup>4</sup> × 0.22 × 10<sup>−3</sup>"))
    b.append(eq("= 9.24 rad/s"))
    b.append(p("Therefore"))
    b.append(eq("Amplitude = 0.92 × 6 × 9.24 = 51 mV (Answer)"))
    b.append(eq("Frequency = 6 × 9.24/(2π) = 8.82 Hz (Answer)"))
    b.append(p("For maximum flow rate"))
    b.append(eq("ω = 4.2 × 10<sup>4</sup> × 3.74 × 10<sup>−3</sup>"))
    b.append(eq("= 157.1 rad/sec"))
    b.append(p("Therefore"))
    b.append(eq("Amplitude = 867.2 mV (Answer)"))
    b.append(eq("Frequency = 150 Hz (Answer)"))

    return "".join(b)
