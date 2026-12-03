# -*- coding: utf-8 -*-
"""FII Unit 2 — Dynamic Characteristics.

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua
(Wiley India, 2011), PDF pp.27-38 / printed pp.7-18, with printed = PDF − 20.
The chapter develops zero-, first- and second-order instrument models,
step/ramp/sinusoidal responses, dynamic error and settling time. It has
8 vector figures and 50 displayed equation groups, with no tables or refs.
"""
from fii_common import h2, h3, h4, p, ul, ol, eq, note, fig
import fiifig02 as F

PAGES_SRC = 12
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Dynamic Characteristics"
TITLE_VI = "Đặc tính Động"

HI_EN = [
    "Characteristic equation of an instrument",
    "Zero-order instrument and its example",
    "First- and second-order instruments and their step, ramp and sinusoidal responses",
    "Error in measurement",
    "Physical parameters that influence the error",
]
HI_VI = [
    "Phương trình đặc trưng của thiết bị đo",
    "Thiết bị bậc zero và ví dụ",
    "Thiết bị bậc nhất, bậc hai và đáp ứng bước, dốc, hình sin",
    "Sai số trong phép đo",
    "Thông số vật lý ảnh hưởng đến sai số",
]

PROBLEMS_EN = [
    "A first-order temperature transducer is used to measure the temperature of the oil bath. If the temperature goes above 100°C, heat supplied to the oil bath should be stopped within 5 sec after reaching 100°C. Determine the maximum allowable time constant of the sensor if the measurement error of 5% is allowed.",
    "A first-order instrument has time constant of 0.5 sec. It is measuring a process parameter that is sinusoidal in nature having a frequency of 3 Hz. Determine the dynamic error of the system.",
    "A first-order temperature sensor has been suddenly immersed in a liquid that has a temperature of 100°C. If after 3 sec the sensor shows a temperature of 80°C, calculate the instrument time constant. Also calculate the error in the temperature reading after 2 sec.",
    "A pressure transducer is to be selected to measure the pressure of a vessel. The pressure variation can be considered as sinusoidal signal of frequency that lies between 1 and 4 Hz. Several sensors are available, each with a known time constant. Select a sensor if the dynamic error of ±1% is acceptable.",
    "A periodic signal is to be measured with a first-order instrument having a time constant of 3 sec. If the dynamic error of ±5% can be tolerated, find the highest frequency of input signal that can be measured by the instrument.",
    "An accelerometer that is second order in nature is to be selected to measure sinusoidal signal of frequency below 100 Hz. If the dynamic error of ±6% is allowed, choose the sensor for damping ratio of 0.6.",
]

PROBLEMS_VI = [
    "Một bộ chuyển đổi nhiệt độ bậc nhất được dùng để đo nhiệt độ của bể dầu. Nếu nhiệt độ vượt quá 100°C, nhiệt lượng cấp cho bể dầu phải bị ngắt trong vòng 5 sec sau khi đạt 100°C. Hãy xác định hằng số thời gian lớn nhất cho phép của cảm biến nếu sai số đo 5% được chấp nhận.",
    "Một thiết bị bậc nhất có hằng số thời gian 0.5 sec. Thiết bị đang đo một thông số quy trình có dạng hình sin với tần số 3 Hz. Hãy xác định sai số động của hệ thống.",
    "Một cảm biến nhiệt độ bậc nhất được nhúng đột ngột vào chất lỏng có nhiệt độ 100°C. Nếu sau 3 sec cảm biến chỉ 80°C, hãy tính hằng số thời gian của thiết bị. Cũng hãy tính sai số của số chỉ nhiệt độ sau 2 sec.",
    "Cần chọn một bộ chuyển đổi áp suất để đo áp suất của một bình. Biến đổi áp suất có thể xem là tín hiệu hình sin có tần số nằm giữa 1 và 4 Hz. Có nhiều cảm biến, mỗi cảm biến có hằng số thời gian đã biết. Hãy chọn cảm biến nếu sai số động ±1% là chấp nhận được.",
    "Cần đo một tín hiệu tuần hoàn bằng thiết bị bậc nhất có hằng số thời gian 3 sec. Nếu sai số động ±5% được phép, hãy tìm tần số cao nhất của tín hiệu đầu vào có thể đo được.",
    "Cần chọn một gia tốc kế có bản chất bậc hai để đo tín hiệu hình sin có tần số dưới 100 Hz. Nếu sai số động ±6% được phép, hãy chọn cảm biến với tỷ lệ cản 0.6.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "đặc tính động · thiết bị bậc zero · thiết bị bậc nhất · "
                "thiết bị bậc hai · hằng số thời gian · tần số riêng không cản · "
                "tỷ lệ cản · đầu vào bước · đầu vào dốc · đầu vào hình sin · "
                "sai số động · thời gian ổn định</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> dynamic "
            "characteristics · zero-order instrument · first-order instrument · "
            "second-order instrument · time constant · undamped natural "
            "frequency · damping ratio · step input · ramp input · sinusoidal "
            "input · dynamic error · settling time</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở chương này là trang in = "
            "trang PDF − 20: PDF trang 27 là trang mở đầu chương mang số chương 2, "
            "PDF trang 28 mang số in 8. Chương có 13 tiêu đề `h4` gồm 2.1, 2.2, "
            "2.3, 2.3.1–2.3.3, 2.4, 2.4.1–2.4.5 và phần Bài toán; không có bảng, "
            "không có tài liệu tham khảo. Tám hình vector là Hình 2.1 đến Hình "
            "2.8; Hình 2.5 và Hình 2.8 mỗi hình có hai ô (a) và (b). Năm mục "
            "tiêu học tập được giữ làm điểm nổi bật và sáu bài toán cuối chương "
            "được dịch đầy đủ. Năm mươi nhóm phương trình được ghi lại từ ảnh "
            "trang vì lớp văn bản PDF làm rối ký hiệu toán học. Đặc biệt, số hạng "
            "đầu trong y = Kẋₛ[τ e^(−t/τ) + t − τ] là τ, sai số động được in là "
            "dₑ = (y/K)/x − 1. Giữ nguyên `100°C`, `5 sec`, `5%`, `0.5 sec`, "
            "`3 Hz`, `3 sec`, `80°C`, `2 sec`, `1 and 4 Hz`, `±1%`, `±5%`, "
            "`±6%` và `0.6`. Mọi dấu &amp; đều được thoát. Không có ký tự CJK, "
            "dấu &amp; trần, từ cấm tiếng Tây Ban Nha hay dấu tiếng Việt lọt vào "
            "phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF − 20: PDF p.27 "
        "is the chapter opener carrying chapter number 2, and PDF p.28 carries "
        "printed p.8. The chapter has 13 `h4` headings: 2.1, 2.2, 2.3, "
        "2.3.1–2.3.3, 2.4, 2.4.1–2.4.5 and Problems; there are no tables or "
        "references. The eight vector figures are Fig. 2.1 through Fig. 2.8; "
        "Fig. 2.5 and Fig. 2.8 each have panels (a) and (b). Five learning "
        "-objective bullets are kept as topic highlights and all six end-of-"
        "chapter problems are translated. Fifty displayed equation groups were "
        "transcribed from the page images because the PDF text layer scrambles "
        "the mathematical glyphs. In particular, the first term in "
        "y = Kẋₛ[τ e^(−t/τ) + t − τ] is τ, and dynamic error is printed as "
        "dₑ = (y/K)/x − 1. Keep `100°C`, `5 sec`, `5%`, `0.5 sec`, `3 Hz`, "
        "`3 sec`, `80°C`, `2 sec`, `1 and 4 Hz`, `±1%`, `±5%`, `±6%` and `0.6`. "
        "Every ampersand is escaped. There are no CJK characters, no bare "
        "ampersands, no Spanish guard hits and no Vietnamese leakage into the "
        "English prose."
    )


def body_vi():
    b = [h2("2 — " + TITLE_VI, "2 — " + TITLE_EN)]
    b.append(h3("Chương 2 — Đặc tính Động", "Chapter 2 — Dynamic Characteristics"))
    b.append(p("<b>Mục tiêu học tập:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("2.1 Giới thiệu", "2.1 Introduction"))
    b.append(p("Thiết bị đo hiếm khi đáp ứng tức thì với sự thay đổi của đại lượng "
               "được đo. Đặc tính động mô tả hành vi của thiết bị trong khoảng "
               "từ lúc đại lượng đo thay đổi đến lúc đầu ra đạt giá trị ổn định. "
               "Người ta xác định đặc tính động bằng cách đưa vào thiết bị một "
               "tín hiệu đã định trước. Ba dạng đầu vào thường gặp là đầu vào "
               "bước, đầu vào dốc và đầu vào hình sin."))
    b.append(p("Đáp ứng động có thể được mô tả bằng phương trình vi phân bậc n:"))
    b.append(eq("a<sub>n</sub> d<sup>n</sup>y/dt<sup>n</sup> + "
                "a<sub>n−1</sub> d<sup>n−1</sup>y/dt<sup>n−1</sup> + ⋯ + "
                "a<sub>1</sub> dy/dt + a<sub>0</sub> y = b<sub>0</sub> x  (2.1)"))
    b.append(p("Trong đó y là đại lượng được đo hoặc giá trị thiết bị chỉ thị, x "
               "là đại lượng đầu vào, t là thời gian, còn a₀, a₁, a₂ và b₀ là "
               "các hằng số hợp thành từ thông số vật lý của hệ thống. Hình 2.1 "
               "cho thấy một hệ thống đo đơn giản."))
    b.append(fig(1, F.fig_f0201()))

    b.append(h4("2.2 Thiết bị bậc zero", "2.2 Zero-Order Instrument"))
    b.append(p("Mô hình đơn giản nhất của hệ thống đo là phương trình vi phân bậc zero:"))
    b.append(eq("a<sub>0</sub> y = b<sub>0</sub> x"))
    b.append(p("hay"))
    b.append(eq("y = (b<sub>0</sub>/a<sub>0</sub>) x = Kx"))
    b.append(p("với K = 1/a₀ được gọi là độ nhạy tĩnh."))
    b.append(ul([
        "Dù x thay đổi theo thời gian, đầu ra vẫn theo sát không méo dạng hay trễ.",
        "Với hành vi bậc zero, đầu ra được xem như đáp ứng ngay lập tức với đầu vào.",
        "Độ nhạy tĩnh là độ dốc của đường cong hiệu chuẩn tĩnh.",
        "Chiết áp là ví dụ về thiết bị bậc zero, như Hình 2.2.",
    ]))
    b.append(eq("e<sub>o</sub> = (θ/θ<sub>T</sub>) E = Kθ"))
    b.append(p("với K = E/θ<sub>T</sub> volts/radian."))
    b.append(fig(2, F.fig_f0202()))

    b.append(h4("2.3 Thiết bị bậc nhất", "2.3 First-Order Instrument"))
    b.append(p("Bộ chuyển đổi chứa phần tử tích trữ năng lượng không thể đáp ứng "
               "tức thì. Nhiệt kế thủy ngân là ví dụ điển hình: bầu nhiệt kế cần "
               "nhận năng lượng từ môi trường cho đến khi nhiệt độ hai bên bằng "
               "nhau. Tốc độ thay đổi nhiệt độ được mô hình hóa bằng đạo hàm bậc "
               "nhất, dẫn đến phương trình đặc trưng:"))
    b.append(eq("a<sub>1</sub> dy/dt + a<sub>0</sub> y = b<sub>0</sub> x"))
    b.append(eq("(a<sub>1</sub>/a<sub>0</sub>) ẏ + y = (b<sub>0</sub>/a<sub>0</sub>) x"))
    b.append(eq("τ ẏ + y = (b<sub>0</sub>/a<sub>0</sub>) x"))
    b.append(eq("τ ẏ + y = Kx  (2.2)"))
    b.append(eq("τ = a<sub>1</sub>/a<sub>0</sub> ;  K = b<sub>0</sub>/a<sub>0</sub>"))
    b.append(p("Ở đây τ là hằng số thời gian và luôn có thứ nguyên của thời gian."))

    b.append(h4("2.3.1 Đầu vào bước", "2.3.1 Step Input"))
    b.append(p("Hàm đầu vào bước được định nghĩa là"))
    b.append(eq("x = { 0 for t < 0 ;  x<sub>s</sub> for t ≥ 0 }  (2.3)"))
    b.append(p("Thay vào phương trình (2.2) với t ≥ 0, ta được"))
    b.append(eq("τ ẏ + y = Kx<sub>s</sub>  (2.4)"))
    b.append(p("Nghiệm của phương trình này là"))
    b.append(eq("y = Kx<sub>s</sub>(1 − e<sup>−t/τ</sup>)"))
    b.append(p("Sai số đo tại thời điểm bất kỳ là"))
    b.append(eq("e<sub>m</sub> = x − y/K = x<sub>s</sub> − "
                "x<sub>s</sub>(1 − e<sup>−t/τ</sup>) = x<sub>s</sub> e<sup>−t/τ</sup>"))
    b.append(fig(3, F.fig_f0203()))
    b.append(p("Sai số chuẩn hóa tương ứng:"))
    b.append(eq("e<sub>m</sub>/x<sub>s</sub> = e<sup>−t/τ</sup>"))

    b.append(h4("2.3.2 Đầu vào dốc", "2.3.2 Ramp Input"))
    b.append(p("Hàm đầu vào dốc được định nghĩa là"))
    b.append(eq("x = { 0 for t < 0 ;  ẋ<sub>s</sub>t for t ≥ 0 }"))
    b.append(p("Từ phương trình đặc trưng bậc nhất:"))
    b.append(eq("τ ẏ + y = ẋ<sub>s</sub>t"))
    b.append(p("với điều kiện ban đầu"))
    b.append(eq("x = y = 0 for t = 0"))
    b.append(p("Nghiệm và sai số đo là"))
    b.append(eq("y = Kẋ<sub>s</sub>[τ e<sup>−t/τ</sup> + t − τ]"))
    b.append(eq("e<sub>m</sub> = x − y/K = ẋ<sub>s</sub>t − "
                "ẋ<sub>s</sub>τ e<sup>−t/τ</sup> − ẋ<sub>s</sub>t + ẋ<sub>s</sub>τ "
                "= −ẋ<sub>s</sub>τ e<sup>−t/τ</sup> + ẋ<sub>s</sub>τ"))
    b.append(fig(4, F.fig_f0204()))
    b.append(ul([
        "τ càng nhỏ thì sai số chuyển tiếp biến mất càng nhanh.",
        "Sau chuyển tiếp, thiết bị vẫn trễ một giá trị không đổi bằng hằng số thời gian.",
        "Độ trễ tỷ lệ trực tiếp với τ.",
        "Cảm biến nhiệt có τ = 5 sec sẽ trễ 5 sec so với đầu vào dốc.",
        "Sai số đo tỷ lệ với độ dốc đầu vào và hằng số thời gian.",
        "Muốn sai số nhỏ thì phải chọn thiết bị có τ nhỏ.",
    ]))

    b.append(h4("2.3.3 Đầu vào hình sin", "2.3.3 Sinusoidal Input"))
    b.append(p("Tín hiệu tuần hoàn xuất hiện trong phân tích rung động và biến "
               "động nhiệt độ môi trường. Với đầu vào hình sin, tần số ảnh hưởng "
               "đến đáp ứng của hệ thống."))
    b.append(eq("x(t) = x<sub>s</sub> sin ωt for t ≥ 0"))
    b.append(eq("τ ẏ + y = Kx<sub>s</sub> sin ωt"))
    b.append(p("Bỏ qua điều kiện ban đầu, nghiệm có dạng"))
    b.append(eq("y[0] = y<sub>0</sub>"))
    b.append(eq("y = (Kx<sub>s</sub>/√(1 + ω²τ²)) sin(ωt − φ) "
                "[where φ = tan<sup>−1</sup>(ωτ)]"))
    b.append(eq("y = A sin(ωt − φ)"))
    b.append(eq("A = Kx<sub>s</sub>/√(1 + ω²τ²)"))
    b.append(p("Trong đó A là biên độ đáp ứng ổn định còn φ là độ dịch pha. "
               "Độ trễ trong phép đo và tỷ số biên độ là"))
    b.append(eq("D = φ/ω"))
    b.append(eq("A/(Kx<sub>s</sub>) = 1/√(1 + ω²τ²)"))
    b.append(fig(5, F.fig_f0205()))
    b.append(ul([
        "Cả hằng số thời gian và tần số đầu vào đều ảnh hưởng đến đáp ứng.",
        "Khi A/(Kxₛ) gần 1, tín hiệu gần như không bị suy giảm và độ trễ rất nhỏ.",
        "Muốn đo tín hiệu tần số cao thì cần thiết bị có τ nhỏ.",
        "Hệ thống có τ lớn sẽ loại bỏ thành phần tần số cao khỏi đầu ra.",
    ]))

    b.append(h4("2.4 Hệ thống bậc hai", "2.4 Second-Order System"))
    b.append(p("Cảm biến được mô hình hóa bằng phương trình vi phân bậc hai được "
               "gọi là hệ thống bậc hai. Gia tốc kế, bộ chuyển đổi áp suất màng "
               "và áp kế thủy ngân là các ví dụ thường gặp."))
    b.append(eq("a<sub>2</sub> ÿ + a<sub>1</sub> ẏ + a<sub>0</sub> y = "
                "b<sub>0</sub> x  (2.5)"))
    b.append(p("Phương trình có thể viết lại và dùng các thông số chuẩn:"))
    b.append(eq("ÿ/ω<sub>n</sub><sup>2</sup> + (2ξ/ω<sub>n</sub>) ẏ + y = "
                "(b<sub>0</sub>/a<sub>0</sub>) x"))
    b.append(eq("ÿ/ω<sub>n</sub><sup>2</sup> + (2ξ/ω<sub>n</sub>) ẏ + y = Kx"))
    b.append(eq("ω<sub>n</sub> = √(a<sub>0</sub>/a<sub>2</sub>)"))
    b.append(eq("ξ = a<sub>1</sub>/(2√(a<sub>0</sub>a<sub>2</sub>))"))
    b.append(eq("K = b<sub>0</sub>/a<sub>0</sub>"))
    b.append(p("Ở đây ωₙ là tần số riêng không cản, ξ là tỷ lệ cản và K là độ "
               "nhạy tĩnh. Nghiệm thuần nhất mô tả đáp ứng tự nhiên của hệ thống "
               "và phụ thuộc vào nghiệm của phương trình đặc trưng."))

    b.append(h4("2.4.1 Đầu vào bước", "2.4.1 Step Input"))
    b.append(p("Viết lại phương trình (2.5) với toán tử vi phân D = d/dt:"))
    b.append(eq("(D²/ω<sub>n</sub><sup>2</sup> + 2ξD/ω<sub>n</sub> + 1)y = "
                "Kx<sub>s</sub>  (2.6)"))
    b.append(eq("dy/dt = 0 at t = 0"))
    b.append(eq("y<sub>p</sub> = Kx<sub>s</sub>"))
    b.append(p("Nghiệm riêng cộng với hàm bổ sung cho ba dạng nghiệm tương ứng "
               "với ba trường hợp cản."))
    b.append(p("Trường hợp 1, ξ > 1, hệ quá cản với nghiệm thực không lặp:"))
    b.append(eq("y/(Kx<sub>s</sub>) = 1 − "
                "[(ξ + √(ξ²−1))/(2√(ξ²−1))] e<sup>(−ξ+√(ξ²−1))ω<sub>n</sub>t</sup> "
                "+ [(ξ − √(ξ²−1))/(2√(ξ²−1))] e<sup>(−ξ−√(ξ²−1))ω<sub>n</sub>t</sup>"))
    b.append(p("Trường hợp 2, ξ = 1, hệ cản tới hạn:"))
    b.append(eq("y/(Kx<sub>s</sub>) = 1 − (1 + ω<sub>n</sub>t)e<sup>−ω<sub>n</sub>t</sup>"))
    b.append(p("Trường hợp 3, 0 < ξ < 1, hệ dưới cản với nghiệm phức liên hợp:"))
    b.append(eq("y/(Kx<sub>s</sub>) = 1 − "
                "[e<sup>−ξω<sub>n</sub>t</sup>/√(1−ξ²)] "
                "sin(√(1−ξ²) ω<sub>n</sub>t + φ)"))
    b.append(eq("φ = sin<sup>−1</sup>√(1−ξ²)"))
    b.append(fig(6, F.fig_f0206()))

    b.append(h4("2.4.2 Đầu vào dốc", "2.4.2 Ramp Input"))
    b.append(p("Phương trình đặc trưng của hệ bậc hai với đầu vào dốc là"))
    b.append(eq("(D²/ω<sub>n</sub><sup>2</sup> + 2ξD/ω<sub>n</sub> + 1)y = ẋ<sub>s</sub>t"))
    b.append(eq("dy/dt = 0 at t = 0"))
    b.append(p("Với hệ quá cản, ξ > 1:"))
    b.append(eq("y/K = ẋ<sub>s</sub>t − (2ξẋ<sub>s</sub>/ω<sub>n</sub>)[1 + "
                "((2ξ² − 1 − 2ξ√(ξ²−1))/(4ξ√(ξ²−1))) "
                "e<sup>(−ξ+√(ξ²−1))ω<sub>n</sub>t</sup> + "
                "((−2ξ² + 1 − 2ξ√(ξ²−1))/(4ξ√(ξ²−1))) "
                "e<sup>(−ξ−√(ξ²−1))ω<sub>n</sub>t</sup>]"))
    b.append(p("Với hệ cản tới hạn, ξ = 1:"))
    b.append(eq("y/K = ẋ<sub>s</sub>t − (2ẋ<sub>s</sub>/ω<sub>n</sub>)"
                "[1 − e<sup>−ω<sub>n</sub>t</sup>(1 + ω<sub>n</sub>t/2)]"))
    b.append(p("Với hệ dưới cản, 0 < ξ < 1:"))
    b.append(eq("y/K = ẋ<sub>s</sub>t − (2ξẋ<sub>s</sub>/ω<sub>n</sub>)"
                "[1 − (e<sup>−ξω<sub>n</sub>t</sup>/(2ξ√(1−ξ²))) "
                "sin(√(1−ξ²) ω<sub>n</sub>t + φ)]"))
    b.append(eq("φ = tan<sup>−1</sup>((2ξ√(1−ξ²))/(2ξ² − 1))"))
    b.append(fig(7, F.fig_f0207()))

    b.append(h4("2.4.3 Đầu vào hình sin", "2.4.3 Sinusoidal Input"))
    b.append(eq("x = x<sub>s</sub> sin ωt"))
    b.append(p("Tỷ số đầu ra trên đầu vào và độ dịch pha là"))
    b.append(eq("y/K/x<sub>s</sub> = sin(ωt + φ)/"
                "√([1 − (ω/ω<sub>n</sub>)²]² + 4ξ²ω²/ω<sub>n</sub>²)"))
    b.append(eq("φ = tan<sup>−1</sup>(2ξ/((ω/ω<sub>n</sub>) − "
                "(ω<sub>n</sub>/ω)))"))
    b.append(fig(8, F.fig_f0208()))

    b.append(h4("2.4.4 Sai số động", "2.4.4 Dynamic Error"))
    b.append(p("Sai số động dₑ của hệ thống được định nghĩa là"))
    b.append(eq("d<sub>e</sub> = (y/K)/x − 1"))
    b.append(p("Đại lượng này đo mức độ không tái hiện được biên độ của tín hiệu "
               "đầu vào ở một tần số nhất định. Để giảm dₑ, nên chọn hệ thống có "
               "tỷ số biên độ gần 1 trong dải tần dự kiến của tín hiệu đầu vào."))

    b.append(h4("2.4.5 Thời gian ổn định", "2.4.5 Settling Time"))
    b.append(p("Thời gian ổn định là thông số hữu ích để đặc trưng tốc độ đáp ứng "
               "của thiết bị. Đó là thời gian, sau khi đặt đầu vào bước, để thiết "
               "bị đạt và duy trì nằm trong dải dung sai quanh giá trị cuối."))

    b.append(h4("Bài toán", "Problems"))
    b.append(ol(PROBLEMS_VI))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2011 Wiley "
               "India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("2 — " + TITLE_EN, "2 — " + TITLE_EN)]
    b.append(h3("Chapter 2 — Dynamic Characteristics", "Chapter 2 — Dynamic Characteristics"))
    b.append(p("<b>Learning objectives:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("2.1 Introduction", "2.1 Introduction"))
    b.append(p("Instruments rarely respond instantaneously to changes in the "
               "measured variable. The dynamic characteristics describe the "
               "behaviour between the instant a measured variable changes and "
               "the instant the output reaches a steady-state value. The dynamic "
               "characteristic is determined by applying a predetermined signal. "
               "The three most common input variables are a step input, a ramp "
               "input and a sinusoidal input."))
    b.append(p("The dynamic response may be described by an n-th order differential equation:"))
    b.append(eq("a<sub>n</sub> d<sup>n</sup>y/dt<sup>n</sup> + "
                "a<sub>n−1</sub> d<sup>n−1</sup>y/dt<sup>n−1</sup> + ⋯ + "
                "a<sub>1</sub> dy/dt + a<sub>0</sub> y = b<sub>0</sub> x  (2.1)"))
    b.append(p("Here y is the measured quantity or value indicated by the "
               "instrument, x is the input quantity, t is time, and a0, a1, a2 "
               "and b0 are constants formed from the physical parameters of the "
               "system. A measurement system is shown in Fig. 2.1."))
    b.append(fig(1, F.fig_f0201()))

    b.append(h4("2.2 Zero-Order Instrument", "2.2 Zero-Order Instrument"))
    b.append(p("The simplest model for a measurement system is a zero-order differential equation:"))
    b.append(eq("a<sub>0</sub> y = b<sub>0</sub> x"))
    b.append(p("or"))
    b.append(eq("y = (b<sub>0</sub>/a<sub>0</sub>) x = Kx"))
    b.append(p("where K = 1/a0 is called the static sensitivity."))
    b.append(ul([
        "Although x may vary with time, the output follows it without distortion or time lag.",
        "In zero-order behaviour the output is considered to respond instantly.",
        "Static sensitivity is the slope of the static calibration curve.",
        "A potentiometer is an example of a zero-order instrument, as in Fig. 2.2.",
    ]))
    b.append(eq("e<sub>o</sub> = (θ/θ<sub>T</sub>) E = Kθ"))
    b.append(p("where K = E/θT volts/radian."))
    b.append(fig(2, F.fig_f0202()))

    b.append(h4("2.3 First-Order Instrument", "2.3 First-Order Instrument"))
    b.append(p("A transducer containing a storage element cannot respond "
               "instantaneously. The mercury-in-glass thermometer is an example: "
               "the bulb takes energy from the environment until both reach the "
               "same temperature. The rate of temperature change is modelled by "
               "a first-order derivative, giving the characteristic equation:"))
    b.append(eq("a<sub>1</sub> dy/dt + a<sub>0</sub> y = b<sub>0</sub> x"))
    b.append(eq("(a<sub>1</sub>/a<sub>0</sub>) ẏ + y = (b<sub>0</sub>/a<sub>0</sub>) x"))
    b.append(eq("τ ẏ + y = (b<sub>0</sub>/a<sub>0</sub>) x"))
    b.append(eq("τ ẏ + y = Kx  (2.2)"))
    b.append(eq("τ = a<sub>1</sub>/a<sub>0</sub> ;  K = b<sub>0</sub>/a<sub>0</sub>"))
    b.append(p("Here tau is the time constant of the system and always has the dimension of time."))

    b.append(h4("2.3.1 Step Input", "2.3.1 Step Input"))
    b.append(p("The step input function is defined as"))
    b.append(eq("x = { 0 for t < 0 ;  x<sub>s</sub> for t ≥ 0 }  (2.3)"))
    b.append(p("Substituting in Eq. (2.2) for t ≥ 0 gives"))
    b.append(eq("τ ẏ + y = Kx<sub>s</sub>  (2.4)"))
    b.append(p("The solution of this differential equation is"))
    b.append(eq("y = Kx<sub>s</sub>(1 − e<sup>−t/τ</sup>)"))
    b.append(p("The error in measurement at any instant is"))
    b.append(eq("e<sub>m</sub> = x − y/K = x<sub>s</sub> − "
                "x<sub>s</sub>(1 − e<sup>−t/τ</sup>) = x<sub>s</sub> e<sup>−t/τ</sup>"))
    b.append(fig(3, F.fig_f0203()))
    b.append(p("The normalised error is"))
    b.append(eq("e<sub>m</sub>/x<sub>s</sub> = e<sup>−t/τ</sup>"))

    b.append(h4("2.3.2 Ramp Input", "2.3.2 Ramp Input"))
    b.append(p("The ramp function input is defined as"))
    b.append(eq("x = { 0 for t < 0 ;  ẋ<sub>s</sub>t for t ≥ 0 }"))
    b.append(p("Recalling the characteristic equation of a first-order system:"))
    b.append(eq("τ ẏ + y = ẋ<sub>s</sub>t"))
    b.append(p("with initial conditions"))
    b.append(eq("x = y = 0 for t = 0"))
    b.append(p("The solution and the measurement error are"))
    b.append(eq("y = Kẋ<sub>s</sub>[τ e<sup>−t/τ</sup> + t − τ]"))
    b.append(eq("e<sub>m</sub> = x − y/K = ẋ<sub>s</sub>t − "
                "ẋ<sub>s</sub>τ e<sup>−t/τ</sup> − ẋ<sub>s</sub>t + ẋ<sub>s</sub>τ "
                "= −ẋ<sub>s</sub>τ e<sup>−t/τ</sup> + ẋ<sub>s</sub>τ"))
    b.append(fig(4, F.fig_f0204()))
    b.append(ul([
        "A smaller tau makes the transient error disappear faster.",
        "Once the transient has gone, the instrument lags by a constant equal to the time constant.",
        "The lag depends directly on the time constant.",
        "A temperature sensor with a time constant of 5 sec ultimately lags a ramp by 5 sec.",
        "Measurement error is proportional to ramp slope and time constant.",
        "Low measurement error requires a low time constant.",
    ]))

    b.append(h4("2.3.3 Sinusoidal Input", "2.3.3 Sinusoidal Input"))
    b.append(p("Periodic signals occur in vibration analysis and ambient "
               "temperature variation. With a sinusoidal input the frequency of "
               "the signal influences the response of the measurement system."))
    b.append(eq("x(t) = x<sub>s</sub> sin ωt for t ≥ 0"))
    b.append(eq("τ ẏ + y = Kx<sub>s</sub> sin ωt"))
    b.append(p("Ignoring the initial condition, the solution is"))
    b.append(eq("y[0] = y<sub>0</sub>"))
    b.append(eq("y = (Kx<sub>s</sub>/√(1 + ω²τ²)) sin(ωt − φ) "
                "[where φ = tan<sup>−1</sup>(ωτ)]"))
    b.append(eq("y = A sin(ωt − φ)"))
    b.append(eq("A = Kx<sub>s</sub>/√(1 + ω²τ²)"))
    b.append(p("A is the amplitude of the steady-state response and phi is the "
               "phase shift relative to the input. The delay and amplitude ratio are"))
    b.append(eq("D = φ/ω"))
    b.append(eq("A/(Kx<sub>s</sub>) = 1/√(1 + ω²τ²)"))
    b.append(fig(5, F.fig_f0205()))
    b.append(ul([
        "Both the time constant and the input frequency influence the response.",
        "When A/(Kxs) is close to 1, attenuation and time delay are very small.",
        "Measuring high-frequency signals requires a small time constant.",
        "A large time constant removes high-frequency components from the output.",
    ]))

    b.append(h4("2.4 Second-Order System", "2.4 Second-Order System"))
    b.append(p("A sensor modelled by a second-order differential equation is "
               "called a second-order system. Accelerometers, diaphragm pressure "
               "transducers and mercury-in-glass manometers are common examples."))
    b.append(eq("a<sub>2</sub> ÿ + a<sub>1</sub> ẏ + a<sub>0</sub> y = "
                "b<sub>0</sub> x  (2.5)"))
    b.append(p("The equation can be rewritten in standard form:"))
    b.append(eq("ÿ/ω<sub>n</sub><sup>2</sup> + (2ξ/ω<sub>n</sub>) ẏ + y = "
                "(b<sub>0</sub>/a<sub>0</sub>) x"))
    b.append(eq("ÿ/ω<sub>n</sub><sup>2</sup> + (2ξ/ω<sub>n</sub>) ẏ + y = Kx"))
    b.append(eq("ω<sub>n</sub> = √(a<sub>0</sub>/a<sub>2</sub>)"))
    b.append(eq("ξ = a<sub>1</sub>/(2√(a<sub>0</sub>a<sub>2</sub>))"))
    b.append(eq("K = b<sub>0</sub>/a<sub>0</sub>"))
    b.append(p("Here omega-n is the undamped natural frequency, xi is the "
               "damping ratio and K is the static sensitivity. The homogeneous "
               "solution describes the natural response and depends on the roots "
               "of the characteristic equation."))

    b.append(h4("2.4.1 Step Input", "2.4.1 Step Input"))
    b.append(p("Rewrite Eq. (2.5) using the differential operator D = d/dt:"))
    b.append(eq("(D²/ω<sub>n</sub><sup>2</sup> + 2ξD/ω<sub>n</sub> + 1)y = "
                "Kx<sub>s</sub>  (2.6)"))
    b.append(eq("dy/dt = 0 at t = 0"))
    b.append(eq("y<sub>p</sub> = Kx<sub>s</sub>"))
    b.append(p("The particular integral plus the complementary function gives "
               "three forms, one for each damping case."))
    b.append(p("Case 1, xi greater than 1, over-damped with real unrepeated roots:"))
    b.append(eq("y/(Kx<sub>s</sub>) = 1 − "
                "[(ξ + √(ξ²−1))/(2√(ξ²−1))] e<sup>(−ξ+√(ξ²−1))ω<sub>n</sub>t</sup> "
                "+ [(ξ − √(ξ²−1))/(2√(ξ²−1))] e<sup>(−ξ−√(ξ²−1))ω<sub>n</sub>t</sup>"))
    b.append(p("Case 2, xi equal to 1, critically damped:"))
    b.append(eq("y/(Kx<sub>s</sub>) = 1 − (1 + ω<sub>n</sub>t)e<sup>−ω<sub>n</sub>t</sup>"))
    b.append(p("Case 3, xi between zero and one, under-damped with complex conjugate roots:"))
    b.append(eq("y/(Kx<sub>s</sub>) = 1 − "
                "[e<sup>−ξω<sub>n</sub>t</sup>/√(1−ξ²)] "
                "sin(√(1−ξ²) ω<sub>n</sub>t + φ)"))
    b.append(eq("φ = sin<sup>−1</sup>√(1−ξ²)"))
    b.append(fig(6, F.fig_f0206()))

    b.append(h4("2.4.2 Ramp Input", "2.4.2 Ramp Input"))
    b.append(p("The characteristic equation of a second-order system with ramp input is"))
    b.append(eq("(D²/ω<sub>n</sub><sup>2</sup> + 2ξD/ω<sub>n</sub> + 1)y = ẋ<sub>s</sub>t"))
    b.append(eq("dy/dt = 0 at t = 0"))
    b.append(p("For the over-damped case, xi greater than 1:"))
    b.append(eq("y/K = ẋ<sub>s</sub>t − (2ξẋ<sub>s</sub>/ω<sub>n</sub>)[1 + "
                "((2ξ² − 1 − 2ξ√(ξ²−1))/(4ξ√(ξ²−1))) "
                "e<sup>(−ξ+√(ξ²−1))ω<sub>n</sub>t</sup> + "
                "((−2ξ² + 1 − 2ξ√(ξ²−1))/(4ξ√(ξ²−1))) "
                "e<sup>(−ξ−√(ξ²−1))ω<sub>n</sub>t</sup>]"))
    b.append(p("For the critically damped case, xi equal to 1:"))
    b.append(eq("y/K = ẋ<sub>s</sub>t − (2ẋ<sub>s</sub>/ω<sub>n</sub>)"
                "[1 − e<sup>−ω<sub>n</sub>t</sup>(1 + ω<sub>n</sub>t/2)]"))
    b.append(p("For the under-damped case, xi between zero and one:"))
    b.append(eq("y/K = ẋ<sub>s</sub>t − (2ξẋ<sub>s</sub>/ω<sub>n</sub>)"
                "[1 − (e<sup>−ξω<sub>n</sub>t</sup>/(2ξ√(1−ξ²))) "
                "sin(√(1−ξ²) ω<sub>n</sub>t + φ)]"))
    b.append(eq("φ = tan<sup>−1</sup>((2ξ√(1−ξ²))/(2ξ² − 1))"))
    b.append(fig(7, F.fig_f0207()))

    b.append(h4("2.4.3 Sinusoidal Input", "2.4.3 Sinusoidal Input"))
    b.append(eq("x = x<sub>s</sub> sin ωt"))
    b.append(p("The output ratio and phase shift are"))
    b.append(eq("y/K/x<sub>s</sub> = sin(ωt + φ)/"
                "√([1 − (ω/ω<sub>n</sub>)²]² + 4ξ²ω²/ω<sub>n</sub>²)"))
    b.append(eq("φ = tan<sup>−1</sup>(2ξ/((ω/ω<sub>n</sub>) − "
                "(ω<sub>n</sub>/ω)))"))
    b.append(fig(8, F.fig_f0208()))

    b.append(h4("2.4.4 Dynamic Error", "2.4.4 Dynamic Error"))
    b.append(p("The dynamic error de of a system is defined as"))
    b.append(eq("d<sub>e</sub> = (y/K)/x − 1"))
    b.append(p("It measures the inability of a system to reproduce the amplitude "
               "of the input signal at a particular frequency. To minimise de, "
               "prefer a system whose magnitude ratio stays close to unity over "
               "the anticipated input frequency band."))

    b.append(h4("2.4.5 Settling Time", "2.4.5 Settling Time"))
    b.append(p("Settling time characterises the speed of response of an "
               "instrument. It is the time, after a step input is applied, for "
               "the instrument to reach and stay within a tolerance band around "
               "its final value."))

    b.append(h4("Problems", "Problems"))
    b.append(ol(PROBLEMS_EN))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 Wiley "
               "India Pvt. Ltd.</i>"))
    return "".join(b)
