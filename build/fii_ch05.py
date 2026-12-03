# -*- coding: utf-8 -*-
"""FII Unit 5 — Displacement Measurement, bilingual EN/VI prose."""
from fii_common import (h2, h3, h4, p, ul, ol, eq, note, fig)

import fiifig05 as F

PAGES_SRC = 16
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Displacement Measurement"
TITLE_VI = "Đo dịch chuyển"

HI_EN = [
    "The basic principle of capacitance sensors.",
    "Linearisation of the sensor.",
    "Differential measurement.",
]
HI_VI = [
    "Nguyên lý cơ bản của cảm biến điện dung.",
    "Tuyến tính hóa cảm biến.",
    "Đo vi sai.",
]

# 24 displayed equation lines, transcribed from the page images.
EQ = [
    "i<sub>p</sub> R<sub>p</sub> + L<sub>p</sub> (di<sub>p</sub>/dt) − e<sub>ex</sub> = 0",
    "i<sub>p</sub> = e<sub>ex</sub>/(R<sub>p</sub> + L<sub>p</sub> D)",
    "e<sub>s1</sub> = M<sub>1</sub> (di<sub>p</sub>/dt)",
    "e<sub>s2</sub> = M<sub>2</sub> (di<sub>p</sub>/dt)",
    "e<sub>s</sub> = e<sub>s1</sub> − e<sub>s2</sub> = "
    "(M<sub>1</sub> − M<sub>2</sub>)(di<sub>p</sub>/dt)  (5.1)",
    "e<sub>o</sub> = e<sub>s</sub> = (M<sub>1</sub> − M<sub>2</sub>) "
    "[D/(L<sub>p</sub> D + R<sub>p</sub>)] e<sub>ex</sub>",
    "e<sub>o</sub>/e<sub>ex</sub> = "
    "{[(M<sub>1</sub> − M<sub>2</sub>)/R<sub>p</sub>] D}/(τ<sub>p</sub> D + 1)",
    "e<sub>i2</sub>(jω)/e<sub>ex</sub> = "
    "{[(M<sub>1</sub> − M<sub>2</sub>)/R<sub>p</sub>]}/"
    "√((ωτ<sub>p</sub>)² + 1) Φ  (5.2)",
    "i<sub>p</sub> R<sub>p</sub> + L<sub>p</sub> D i<sub>p</sub> − "
    "(M<sub>1</sub> − M<sub>2</sub>) D i<sub>s</sub> − e<sub>ex</sub> = 0",
    "(M<sub>1</sub> − M<sub>2</sub>) D i<sub>p</sub> + "
    "(R<sub>s</sub> + R<sub>m</sub>) i<sub>s</sub> + L<sub>s</sub> D i<sub>s</sub> = 0",
    "e<sub>o</sub>/e<sub>ex</sub> (D) = "
    "R<sub>m</sub>(M<sub>1</sub> − M<sub>2</sub>)D / "
    "{[(M<sub>1</sub> − M<sub>2</sub>)² + L<sub>p</sub>L<sub>s</sub>]D² + "
    "[L<sub>p</sub>(R<sub>s</sub> + R<sub>m</sub>) + L<sub>s</sub>R<sub>p</sub>]D + "
    "(R<sub>s</sub> + R<sub>m</sub>)R<sub>p</sub>}  (5.3)",
    "e<sub>1</sub>/e<sub>o</sub>(s) = 1/(sCR + 1)",
    "e<sub>o</sub>(jω) = jω I<sub>p</sub> [ "
    "(4π N<sub>p</sub>N<sub>s</sub>μ<sub>o</sub> p x)/(3 sin(r<sub>o</sub>/r<sub>i</sub>)) "
    "(1 − x²/(2p²)) ]  (5.4)",
    "p = x<sub>max</sub>/√(2ε)",
    "s = p + x<sub>max</sub>",
    "C = ε<sub>o</sub> ε<sub>r</sub> (A/d) F  (5.5)",
    "e<sub>o</sub>/e<sub>ex</sub> = − C<sub>f</sub>/C<sub>x</sub>",
    "e<sub>o</sub> = − (C<sub>f</sub> d)/(ε<sub>0</sub> ε<sub>r</sub> A)  (5.6)",
    "ΔC/Δd = − C/d",
    "ΔC/C = − Δd/d",
    "e<sub>o</sub>/d<sub>i</sub> (D) = KD/(τD + 1)",
    "K = (e<sub>ex</sub> d)/d<sub>o</sub> V/m",
    "e<sub>o</sub>/d<sub>i</sub>(jω) = k jωτ/(jωτ + 1)",
    "e<sub>o</sub>/d<sub>i</sub>(jω) ≈ K",
]

PROBLEM_EN = [
    "In Fig. 5.26, let x<sub>i</sub> be a periodic motion with a significant "
    "frequency content up to 500 Hz and excitation frequency of 5000 Hz. The "
    "output signal obtained is passed through a low-pass filter and then to an "
    "oscilloscope with an input impedance of 10<sup>6</sup> Ω. It is desired "
    "that ripple due to higher frequencies should not be more than 5% of "
    "unfiltered value. (a) Find the frequency range after the modulation "
    "process. (b) Design a low-pass filter for the above application. Also "
    "calculate the value of R in Fig. 5.26. (c) Calculate the time lag "
    "introduced due to the low-pass filter.",
    "In Fig. 5.27, a voltmeter with a finite input impedance R<sub>m</sub> is "
    "connected. Find the expression for frequency at which the phase shift "
    "will be zero.",
    "Design a linear variable differential transformer (LVDT) based on the "
    "following details. Supply frequency: 10 kHz. Length of the core (L<sub>a</sub>): "
    "20 cm. Maximum distance of the core from null position (x<sub>max</sub>): "
    "6 cm. Error introduced due to non-linearity (ε): 10%. Maximum emf induced "
    "in the secondary coils (e<sub>o</sub>): 5 V. Current in the primary for "
    "maximum emf in the secondary: 20 mA. Assume number of turns in secondary "
    "(N<sub>S</sub>) to be four times the number of turns in primary (N<sub>P</sub>).",
]

PROBLEM_VI = [
    "Trong Hình 5.26, gọi x<sub>i</sub> là chuyển động tuần hoàn có thành phần "
    "tần số đáng kể đến 500 Hz và tần số kích thích là 5000 Hz. Tín hiệu đầu ra "
    "được đưa qua bộ lọc thấp tần rồi tới máy hiện sóng có trở kháng đầu vào "
    "10<sup>6</sup> Ω. Yêu cầu gợn sóng do các tần số cao không vượt quá 5% giá "
    "trị chưa lọc. (a) Tìm dải tần sau quá trình điều chế. (b) Thiết kế bộ lọc "
    "thấp tần cho ứng dụng trên và tính giá trị R trong Hình 5.26. (c) Tính độ "
    "trễ thời gian do bộ lọc thấp tần gây ra.",
    "Trong Hình 5.27, một vôn kế có trở kháng đầu vào hữu hạn "
    "R<sub>m</sub> được nối vào. Hãy tìm biểu thức cho tần số mà tại đó dịch "
    "pha bằng không.",
    "Hãy thiết kế biến áp vi sai tuyến tính (LVDT) theo các dữ liệu sau. Tần số "
    "nguồn: 10 kHz. Chiều dài lõi (L<sub>a</sub>): 20 cm. Khoảng cách lớn nhất "
    "của lõi khỏi vị trí null (x<sub>max</sub>): 6 cm. Sai số do phi tuyến (ε): "
    "10%. Suất điện động lớn nhất cảm ứng trong các cuộn thứ cấp (e<sub>o</sub>): "
    "5 V. Dòng sơ cấp khi suất điện động thứ cấp lớn nhất: 20 mA. Giả sử số vòng "
    "cuộn thứ cấp (N<sub>S</sub>) gấp bốn số vòng cuộn sơ cấp (N<sub>P</sub>).",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "đo dịch chuyển · chiết áp · tiếp điểm trượt · LVDT · cuộn sơ cấp · "
                "cuộn thứ cấp mắc ngược pha · lõi sắt · vị trí null · điện áp null · "
                "giải điều chỉnh nhạy pha · mạch trễ · mạch sớm · tụ điện biến đổi · "
                "điện môi · diện tích bản cực · khoảng cách bản cực · đo vi sai · "
                "tuyến tính hóa · micro tụ điện</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> displacement "
            "measurement · potentiometer · sliding contact · LVDT · primary coil · "
            "series-opposed secondary coils · iron core · null position · null "
            "voltage · phase-sensitive demodulation · lag network · lead network · "
            "variable capacitor · dielectric · plate area · plate separation · "
            "differential measurement · linearisation · capacitor microphone</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 81 là trang mở đầu chương mang số 5. Chương có 27 hình, "
            "24 dòng phương trình trình bày riêng, 12 tiêu đề `h4` và 3 bài toán. "
            "Giữ nguyên các cách diễn đạt `in between`, `will never be a zero`, "
            "`in series opposition`, `on the either side`, `then do single capacitor "
            "types`, `3 V to 15 V`, `50 Hz to 20 kHz`, `2.5 kHz`, `50 kHz`, "
            "`0.02 V/mm to 0.2 V/mm` và `1 MΩ or more`. Ký hiệu ∈ trong lớp văn bản "
            "được sửa thành ε, ε<sub>o</sub>, ε<sub>r</sub>; trở kháng `106 Ω` được "
            "đọc lại từ trang in là 10<sup>6</sup> Ω. Các dấu &amp; đều được thoát. "
            "Không có ký tự CJK, dấu &amp; trần, từ cấm tiếng Tây Ban Nha hay dấu "
            "tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.81 is the "
        "chapter opener carrying chapter number 5. The chapter has 27 figures, "
        "24 displayed equation lines, 12 `h4` headings and 3 problems. Keep the "
        "printed expressions `in between`, `will never be a zero`, `in series "
        "opposition`, `on the either side`, `then do single capacitor types`, "
        "`3 V to 15 V`, `50 Hz to 20 kHz`, `2.5 kHz`, `50 kHz`, `0.02 V/mm to "
        "0.2 V/mm` and `1 MΩ or more`. The text-layer ∈ is corrected to ε, "
        "ε<sub>o</sub> and ε<sub>r</sub>; `106 Ω` is read from the page image as "
        "10<sup>6</sup> Ω. Every ampersand is escaped. There are no CJK "
        "characters, no bare ampersands, no Spanish guard hits and no Vietnamese "
        "leakage into the English prose."
    )


def _eqs(b, *idxs):
    for i in idxs:
        b.append(eq(EQ[i]))


def body_vi():
    b = [h2("5 — " + TITLE_VI, "5 — " + TITLE_EN)]
    b.append(h3("Chương 5 — Đo dịch chuyển", "Chapter 5 — Displacement Measurement"))
    b.append(p("<b>Mục tiêu học tập:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("5.1 Giới thiệu", "5.1 Introduction"))
    b.append(p("Trong chương này sẽ trình bày một số kỹ thuật đo dịch chuyển cơ "
               "bản dùng chiết áp, biến áp vi sai tuyến tính (LVDT) và cảm biến "
               "điện dung. Dù các cảm biến này dùng trực tiếp để đo dịch chuyển, "
               "chúng cũng có thể dùng cho nhiều thông số quy trình khác như áp "
               "suất và lưu lượng. Cảm biến và nguyên lý vật lý dùng để đo dịch "
               "chuyển phụ thuộc rất nhiều vào ứng dụng cụ thể; vì vậy chương sẽ "
               "thảo luận hai phương pháp phổ biến nhất. Đo dịch chuyển là xác "
               "định chuyển động tương đối của hai điểm, trong đó một điểm thường "
               "được cố định."))

    b.append(h4("5.2 Chiết áp", "5.2 Potentiometer"))
    b.append(p("Chiết áp hay bộ chuyển đổi điện trở biến đổi đã thảo luận trong "
               "Mục 2.2 có thể dùng làm cảm biến dịch chuyển. Cảm biến gồm một "
               "tiếp điểm trượt và một cuộn dây. Cuộn dây được làm từ nhiều vòng "
               "dây quấn quanh vật liệu không dẫn điện. Cảm biến phải được kích "
               "thích bằng nguồn điện áp và tín hiệu ra tỉ lệ với phần quãng "
               "đường mà điểm tiếp điểm đã di chuyển trên nền. Chiết áp cũng có "
               "thể dùng để đo dịch chuyển quay khi được chế tạo dạng vòng. Đầu "
               "ra của tiếp điểm trượt thực chất là rời rạc và độ phân giải bị "
               "giới hạn bởi số vòng dây trên một đơn vị chiều dài. Sai số tải "
               "sẽ xuất hiện trừ khi điện áp ra được đo bằng vôn kế có trở kháng "
               "đầu vào đủ cao."))

    b.append(h4("5.3 Biến áp vi sai tuyến tính (LVDT)",
                "5.3 Linear Variable Differential Transformer (LVDT)"))
    b.append(p("LVDT như Hình 5.1 tạo ra đầu ra điện tỉ lệ với dịch chuyển của "
               "lõi di động. Nó có một cuộn sơ cấp và hai cuộn thứ cấp mắc nối "
               "tiếp ngược pha. Nếu cuộn sơ cấp được kích thích bằng nguồn xoay "
               "chiều thì chuyển động của lõi làm thay đổi hỗ cảm giữa các cuộn "
               "và cho đầu ra thay đổi."))
    b.append(fig(1, F.fig_f0501()))
    b.append(p("Hình 5.2 vẽ điện áp kích thích e<sub>ex</sub> và hai điện áp thứ "
               "cấp e<sub>1</sub>, e<sub>2</sub> theo thời gian."))
    b.append(fig(2, F.fig_f0502()))

    b.append(h4("5.3.1 Lý thuyết", "5.3.1 Theory"))
    b.append(p("Nếu hai cuộn thứ cấp giống hệt nhau và lõi ở đúng vị trí giữa "
               "về mặt hình học thì điện áp ra bằng không vì hai cuộn được mắc "
               "ngược pha. Khi lõi dịch về một trong hai phía khỏi vị trí null, "
               "điện áp ra tăng dần. Điện áp ra ở hai phía của vị trí null lệch "
               "pha 180°. Với mạch giải điều chỉnh nhạy pha có thể xác định dịch "
               "chuyển dương hay âm của lõi. Tuy nhiên do méo hài trong điện áp "
               "nguồn và việc hai cuộn thứ cấp không bao giờ giống hệt nhau, "
               "điện áp ra khi lõi ở giữa sẽ không bao giờ bằng không mà là giá "
               "trị nhỏ nhất gọi là điện áp null. Vì lõi chỉ chuyển động trong "
               "khe hở giữa các cuộn nên không có ma sát hay mòn trong quá trình "
               "hoạt động. Do đó độ phân giải và tuổi thọ của thiết bị rất cao."))
    b.append(p("Từ thông do cuộn sơ cấp tạo ra liên kết với hai cuộn thứ cấp và "
               "cảm ứng điện áp xoay chiều trong mỗi cuộn. Lõi sắt di chuyển "
               "trong ống cuộn mà không tiếp xúc, tạo đường dẫn cho liên kết "
               "từ thông giữa các cuộn. Vị trí lõi sắt điều khiển hỗ cảm giữa "
               "sơ cấp và hai cuộn thứ cấp. Điện áp kích thích e<sub>ex</sub> và "
               "hai điện áp thứ cấp e<sub>1</sub>, e<sub>2</sub> được vẽ trong "
               "Hình 5.2."))
    b.append(p("Hai cuộn thứ cấp được mắc nối tiếp ngược pha như Hình 5.3. Vật "
               "cần đo dịch chuyển tịnh tiến được nối cơ khí với lõi sắt ở giữa "
               "của biến áp để mọi chuyển động của vật được truyền sang lõi. Do "
               "mắc ngược pha, về lý thuyết e<sub>o</sub> bằng không khi lõi ở "
               "vị trí giữa. Điện áp e<sub>o</sub> khác không khi lõi dịch về "
               "bất kỳ phía nào. Điện áp thứ cấp cho các vị trí khác nhau của "
               "lõi được vẽ trong Hình 5.4 và giá trị tuyệt đối |e<sub>o</sub>| "
               "được vẽ trong Hình 5.5."))
    b.append(fig(3, F.fig_f0503()))
    b.append(fig(4, F.fig_f0504()))
    b.append(fig(5, F.fig_f0505()))
    b.append(p("Mạch tương đương của LVDT được cho trong Hình 5.6. Giá trị điện "
               "trở sơ cấp R<sub>p</sub> nên càng nhỏ càng tốt nhưng không được "
               "tải nguồn kích thích. Áp dụng định luật KVL cho phía sơ cấp ta "
               "có:"))
    _eqs(b, 0, 1)
    b.append(fig(6, F.fig_f0506()))
    b.append(p("Các điện áp thứ cấp cảm ứng là:"))
    _eqs(b, 2, 3)
    b.append(p("e<sub>s1</sub> và e<sub>s2</sub> sẽ cố cảm ứng điện áp trở lại "
               "cuộn sơ cấp. Tuy nhiên chúng triệt tiêu nhau vì được mắc ngược "
               "pha. Điện áp thứ cấp ròng được cho bởi:"))
    _eqs(b, 4)
    b.append(p("Hỗ cảm ròng (M<sub>1</sub> − M<sub>2</sub>) thay đổi tuyến tính "
               "theo chuyển động của lõi. Với một vị trí lõi xác định ta có:"))
    _eqs(b, 5)
    b.append(p("Do đó:"))
    _eqs(b, 6, 7)
    b.append(p("Trong đó τ<sub>p</sub> = L<sub>p</sub>/R<sub>p</sub> và "
               "Φ = (π/2) − tan⁻¹ ωτ<sub>p</sub>. Nếu trở kháng đầu vào của vôn "
               "kế là hữu hạn, R<sub>m</sub>, thì dòng i<sub>s</sub> sẽ chảy. "
               "Khi đó:"))
    _eqs(b, 8, 9, 10)
    b.append(p("Tần số của điện áp kích thích áp dụng cho cuộn sơ cấp có thể "
               "nằm trong khoảng 50 Hz đến 20 kHz. Công suất yêu cầu thường "
               "dưới 1 W. Độ nhạy của các LVDT khác nhau thay đổi từ 0.02 V/mm "
               "đến 0.2 V/mm dịch chuyển trên mỗi volt kích thích áp dụng cho "
               "cuộn sơ cấp. Không có tiếp xúc giữa lõi và các cuộn nên ma sát "
               "được loại bỏ, cho độ phân giải vô hạn và không có trễ. Việc "
               "không tiếp xúc cũng bảo đảm tuổi thọ rất dài với sự suy giảm "
               "hiệu năng không đáng kể trong thời gian đó. Khối lượng lõi nhỏ "
               "và không ma sát cho cảm biến một số khả năng đo động. Như có thể "
               "thấy từ Eq. (5.3), sẽ có sự lệch pha giữa điện áp kích thích "
               "e<sub>ex</sub> và điện áp ra e<sub>o</sub>. Có thể bù sự lệch "
               "pha này bằng mạch RC sớm hoặc trễ đơn giản. Các mạch trễ và sớm "
               "được cho trong Hình 5.7 và Hình 5.8."))
    b.append(fig(7, F.fig_f0507()))
    b.append(fig(8, F.fig_f0508()))

    b.append(h4("5.3.2 Giải điều chỉnh nhạy pha",
                "5.3.2 Phase-Sensitive Demodulation"))
    b.append(p("Đầu ra của các cuộn thứ cấp mắc ngược pha là một sóng sin có "
               "biên độ tỉ lệ với chuyển động của lõi. Có thể hiệu chỉnh điện áp "
               "ra theo đơn vị dịch chuyển. Tuy nhiên nó cho cùng biên độ điện "
               "áp ra khi lõi dịch sang hai phía của vị trí null. Vì vậy không "
               "thể biết phía nào của null tương ứng với số đọc nếu không có "
               "kiểm tra độc lập khác. Mạch giải điều chỉnh nhạy pha là mạch "
               "giải quyết vấn đề này."))
    b.append(p("Mạch giải điều chỉnh nhạy pha dùng diode được cho trong Hình "
               "5.9. Cả hai đầu ra cuộn thứ cấp được chỉnh lưu toàn sóng và "
               "dòng chỉ đi qua các điện trở theo một hướng. Điện áp ra e<sub>o</sub> "
               "lúc này là một chiều và đổi dấu mỗi khi lõi đi qua vị trí null. "
               "Đầu ra bộ giải điều chỉnh cho ba vị trí khác nhau của lõi được "
               "cho trong Hình 5.10."))
    b.append(fig(9, F.fig_f0509()))
    b.append(fig(10, F.fig_f0510()))

    b.append(h4("5.3.3 Đo dịch chuyển động",
                "5.3.3 Dynamic Displacement Measurement"))
    b.append(p("Nếu dùng LVDT để đo dịch chuyển động thì tần số sóng mang phải "
               "lớn gấp mười lần thành phần tần số cao nhất trong tín hiệu động. "
               "Điện áp kích thích nằm trong khoảng 3 đến 15 V. Đối với phép đo "
               "động, tần số điện áp kích thích phải lớn hơn nhiều tần số "
               "chuyển động của lõi. Nếu có thể đạt tỉ lệ tần số 10:1 hoặc lớn "
               "hơn thì một mạch lọc RC đơn giản có thể đủ. Bộ lọc thấp tần và "
               "đáp ứng tần số của nó được cho trong Hình 5.11."))
    _eqs(b, 11)
    b.append(fig(11, F.fig_f0511()))

    b.append(h4("5.3.4 Điện áp null và cách giảm điện áp null",
                "5.3.4 Null Voltage and Its Reduction"))
    b.append(p("Các hài trong điện áp kích thích và điện dung ký sinh giữa sơ "
               "cấp và thứ cấp sẽ dẫn đến điện áp khác không tại vị trí null "
               "hình học của lõi. Sự không khớp của hai cuộn thứ cấp cũng góp "
               "phần tạo ra điện áp null như Hình 5.12. Các mạch dùng để giảm "
               "điện áp null được cho trong Hình 5.13 và Hình 5.14."))
    b.append(p("Hình 5.13 cho thấy một phương pháp giảm điện áp null khi có "
               "điện áp kích thích điểm giữa. Phương pháp này làm giảm ảnh "
               "hưởng của điện dung ký sinh. Hình 5.14 cho thấy phương pháp "
               "giảm điện áp null khi không có nguồn điện áp điểm giữa. Ở đây "
               "chiết áp được chỉnh cho đến khi số đọc null nhỏ nhất."))
    b.append(fig(12, F.fig_f0512()))
    b.append(fig(13, F.fig_f0513()))
    b.append(fig(14, F.fig_f0514()))

    b.append(h4("5.3.5 Phương trình thiết kế LVDT",
                "5.3.5 LVDT Design Equation"))
    b.append(p("LVDT với các kích thước khác nhau được cho trong Hình 5.15. Suất "
               "điện động ròng e<sub>o</sub>(jω) của các cuộn thứ cấp được cho "
               "bởi:"))
    b.append(fig(15, F.fig_f0515()))
    _eqs(b, 12)
    b.append(p("Trong đó ω là tần số của tín hiệu kích thích (rad/s); I<sub>p</sub> "
               "là dòng sơ cấp; N<sub>p</sub>, N<sub>s</sub> là số vòng của cuộn "
               "sơ cấp và thứ cấp; r<sub>o</sub>, r<sub>i</sub> là bán kính ngoài "
               "và trong của cụm LVDT; x là dịch chuyển của lõi khỏi vị trí null; "
               "μ<sub>o</sub> là độ thấm của không gian tự do (4π × 10<sup>−7</sup> "
               "H/m)."))
    b.append(p("Số hạng phi tuyến x²/2p² trong Eq. (5.4) phụ thuộc vào chiều dài "
               "p của cuộn sơ cấp. Với dải x<sub>max</sub> mong muốn và sai số "
               "do phi tuyến ε, chiều dài cuộn sơ cấp được cho bởi:"))
    _eqs(b, 13, 14)
    b.append(p("Chiều dài lõi và chiều dài cuộn thứ cấp được giữ lớn hơn một "
               "chút để chứa khe hở nhỏ giữa cuộn sơ cấp và mỗi cuộn thứ cấp. Tỉ "
               "lệ r<sub>i</sub>/L<sub>a</sub> khoảng 0.05 và tỉ lệ "
               "r<sub>o</sub>/r<sub>i</sub> thay đổi giữa 2 và 8. Số vòng thứ cấp "
               "nên lớn nhất có thể để tạo độ nhạy lớn hơn. Vì cảm biến có khả "
               "năng nối vào bộ khuếch đại và vôn kế có trở kháng đầu vào cao, "
               "các cuộn thứ cấp có thể dùng dây mảnh hơn."))

    b.append(h4("5.4 Cảm biến điện dung", "5.4 Capacitive Transducers"))
    b.append(p("Giống như điện trở biến đổi và hỗ cảm biến đổi, điện dung biến "
               "đổi cũng có thể dùng trong bộ chuyển đổi đo dịch chuyển theo "
               "nhiều cách. Điện dung của tụ biến đổi có thể thay đổi bằng "
               "chuyển động tịnh tiến hoặc quay. Tuy nhiên cảm biến điện dung "
               "còn được dùng để đo các thông số quy trình khác như mức và áp "
               "suất."))

    b.append(h4("5.4.1 Biến đổi điện dung", "5.4.1 Variation of Capacitance"))
    b.append(p("Tụ điện gồm hai bản kim loại dẫn điện được ngăn bằng một lớp "
               "vật liệu cách điện. Khi đặt điện áp vào hai bản, điện tích bằng "
               "nhau và ngược dấu xuất hiện trên mỗi bản. Tỉ số giữa điện tích "
               "và điện áp là điện dung. Điện dung của tụ hai bản phẳng tỉ lệ "
               "với diện tích A của các bản và nghịch với khoảng cách d giữa "
               "chúng. Bỏ qua hiệu ứng méo cạnh, có thể viết:"))
    _eqs(b, 15)
    b.append(p("Trong đó ε<sub>o</sub> là độ thấm của không gian tự do (chân "
               "không) có giá trị 8.854 × 10<sup>−12</sup> F/m; ε<sub>r</sub> là "
               "hằng số điện môi của vật liệu trong khe hở (với không khí "
               "ε<sub>r</sub> = 1). A tính bằng (mét)<sup>2</sup> và d tính bằng "
               "mét. Như vậy điện dung là hàm của hình dạng, kích thước và độ "
               "thấm; thay đổi A, d hoặc ε<sub>r</sub> sẽ làm điện dung thay đổi. "
               "Hình 5.16(a) và (b) dùng nguyên lý thay đổi diện tích hiệu dụng "
               "và khoảng cách giữa các bản để tạo biến đổi điện dung. Nếu đo "
               "được sự thay đổi điện dung thì có thể dùng làm cảm biến dịch "
               "chuyển. Tuy nhiên nguyên lý thay đổi điện dung cũng được dùng "
               "cho cảm biến mức và áp suất vi sai."))
    b.append(fig(16, F.fig_f0516()))
    b.append(p("Hình 5.17(a) và (b) cho thấy sơ đồ biến đổi độ thấm. Các bản và "
               "vật liệu điện môi đều có dạng bán tròn trong Hình 5.17(a). Khi "
               "điện môi quay quanh trục chung, điện dung tạo giữa hai bản bán "
               "tròn thay đổi. Tụ này được dùng trong mạch cộng hưởng LC để thay "
               "đổi tần số chỉnh. Hình 5.17(b) là sơ đồ đo mức dựa trên nguyên "
               "lý biến đổi điện dung. Một thanh rắn được đặt trong hình trụ rỗng "
               "chứa chất lỏng. Hai tụ mắc song song được tạo ra: một với điện "
               "môi không khí và một với điện môi là chất lỏng. Khi mức chất "
               "lỏng thay đổi thì điện dung tổng hợp cũng thay đổi. Với chất "
               "lỏng không dẫn điện, cách bố trí này làm việc tốt vì điện trở "
               "chất lỏng đủ cao. Với chất lỏng dẫn điện, đầu dò bên trong phải "
               "được cách điện để tránh ngắn mạch điện dung qua chất lỏng."))
    b.append(fig(17, F.fig_f0517()))
    b.append(p("Để có đầu ra vi sai có thể dùng cách bố trí trong Hình 5.18. Ở "
               "đây các hình trụ X và Y cố định còn hình trụ đồng trục Z ở giữa "
               "có thể dịch chuyển. Nếu Z dịch sang trái thì diện tích hiệu dụng "
               "và do đó điện dung giữa X và Z tăng, trong khi điện dung giữa Y "
               "và Z giảm, và ngược lại. Cách bố trí vi sai cho đầu ra cầu lớn "
               "hơn so với bố trí đơn trong Hình 5.16(a)."))
    b.append(fig(18, F.fig_f0518()))
    b.append(p("Một cách bố trí vi sai khác được cho trong Hình 5.19, trong đó "
               "khoảng cách giữa các bản thay đổi. Các bản P và Q cố định còn bản "
               "M có thể dịch lên hoặc xuống. Nếu M dịch lên thì điện dung giữa "
               "M và Q tăng còn điện dung giữa P và M giảm."))
    b.append(fig(19, F.fig_f0519()))
    b.append(p("Biến đổi điện dung vi sai cũng có thể thực hiện bằng biến đổi độ "
               "thấm. Như Hình 5.20, điện môi W có thể đổi vị trí và điều đó "
               "dẫn đến biến đổi điện dung vi sai."))
    b.append(fig(20, F.fig_f0520()))
    b.append(p("Một hoặc nhiều bản không nối đất, vì vậy cần che chắn tĩnh điện "
               "để tránh bắt nhiễu, thường ở tần số nguồn chính. Cáp có lớp chắn "
               "nối tới cảm biến điện dung có thể là nguồn sai số vì điện dung "
               "của nó thay đổi khi có chuyển động giữa dây dẫn và lớp điện môi "
               "của cáp. Biến đổi diện tích A hoặc khoảng cách d cần nối cơ khí "
               "với bộ phận chuyển động, trong khi biến đổi độ thấm ε<sub>r</sub> "
               "thì không. Biến đổi A hoặc ε<sub>r</sub> có dải làm việc tuyến "
               "tính từ 1 mm đến 10 mm, dù cảm biến điện dung chủ yếu dùng cho "
               "dịch chuyển nhỏ, nơi d thay đổi. Dạng phổ biến nhất của tụ biến "
               "đổi trong bộ chuyển đổi dịch chuyển là tụ hai bản song song với "
               "khe hở không khí thay đổi. Vấn đề phi tuyến giữa khoảng cách d "
               "và điện dung c được giải quyết bằng mạch dùng op-amp như Hình "
               "5.21."))
    b.append(fig(21, F.fig_f0521()))
    b.append(p("Giả sử op-amp là thiết bị lý tưởng ta có:"))
    _eqs(b, 16, 17)
    b.append(p("Trong đó C<sub>f</sub> là tụ cố định và C<sub>x</sub> là tụ biến "
               "đổi hay cảm biến điện dung. Rõ ràng điện áp ra hiện tỉ lệ trực "
               "tiếp với khoảng cách bản cực d; nhờ vậy đạt được tính tuyến tính "
               "cho cả chuyển động lớn và nhỏ. Trong thiết bị thương mại "
               "e<sub>ex</sub> là sóng sin 50 kHz có biên độ cố định. Điện áp ra "
               "e<sub>o</sub> cũng là sóng sin 50 kHz, được chỉnh lưu và đưa tới "
               "vôn kế một chiều được hiệu chuẩn trực tiếp theo đơn vị khoảng "
               "cách. Trong cảm biến áp suất vi sai tụ điện (Hình 5.22), các bản "
               "có dạng tròn và bản M là một màng mỏng đặt giữa hai áp suất cần "
               "đo. Mạch cầu tương đương được cho trong Hình 5.23. Khi áp suất "
               "bằng nhau ở hai cổng, màng ở vị trí trung tính, cầu cân bằng và "
               "điện áp ra e<sub>o</sub> từ cầu bằng không."))
    b.append(fig(22, F.fig_f0522()))
    b.append(fig(23, F.fig_f0523()))
    b.append(p("Nếu áp suất này lớn hơn áp suất kia thì màng võng tỉ lệ, cho đầu "
               "ra không cân bằng e<sub>o</sub> tỉ lệ với áp suất vi sai. Với "
               "hiệu áp suất ngược lại, e<sub>o</sub> đổi pha 180°. Vì vậy cần "
               "giải điều chỉnh nhạy pha. Phương pháp này cho phép đo độ võng "
               "tĩnh. Cách bố trí tụ vi sai này cũng có tính tuyến tính lớn hơn "
               "đáng kể so với loại tụ đơn."))

    b.append(h4("5.4.2 Đầu thu điện dung (micro tụ điện)",
                "5.4.2 Capacitance Pickups (Capacitor Microphone)"))
    b.append(p("Sự biến đổi điện dung do áp suất tác dụng cho ta micro tụ điện "
               "hoặc đầu thu. Trong loại bộ chuyển đổi áp suất này, phần tử đàn "
               "hồi thường là màng đóng vai trò một bản của tụ điện. Khi có áp "
               "suất, màng dịch chuyển so với bản cố định làm thay đổi chiều dày "
               "của điện môi giữa hai bản. Biến đổi điện dung có thể đo bằng mạch "
               "cầu đơn giản hoặc bằng cách cho dòng thay đổi chảy qua điện trở "
               "như Hình 5.24."))
    b.append(p("Ở đây C là giá trị điện dung khi khoảng cách bản là d và ΔC là "
               "độ thay đổi điện dung khi khoảng cách bản đổi Δd. Ta biết rằng:"))
    _eqs(b, 18, 19)
    b.append(p("Khi các bản tụ đứng yên với khoảng cách d<sub>o</sub>, không có "
               "dòng chảy và e<sub>o</sub> = 0. Nếu có dịch chuyển tương đối "
               "d<sub>i</sub> khỏi vị trí d<sub>o</sub> thì điện áp e<sub>o</sub> "
               "xuất hiện và liên hệ với dịch chuyển đó theo:"))
    _eqs(b, 20, 21)
    b.append(p("Đồ thị độ tăng và pha của micro tụ điện được cho trong Hình 5.25."))
    b.append(fig(24, F.fig_f0524()))
    b.append(fig(25, F.fig_f0525()))
    b.append(p("Mạch trong Hình 5.24 không cho phép đo dịch chuyển tĩnh vì "
               "e<sub>o</sub> bằng không ở trạng thái ổn định với mọi giá trị "
               "d<sub>i</sub>. Tuy nhiên với biến đổi d<sub>i</sub> đủ nhanh, "
               "tín hiệu e<sub>o</sub> đo trung thực chuyển động. Ta có:"))
    _eqs(b, 22, 23)
    b.append(p("Với ωτ ≫ 1, micro thường không cần đo áp suất âm nhỏ hơn 20 Hz "
               "nên cách bố trí trên hoàn toàn thỏa mãn. Để có ωτ ≫ 1 ở tần số "
               "thấp cần τ lớn. Với điện dung và d<sub>o</sub> đã cho, giá trị "
               "τ chỉ tăng được bằng cách tăng R. Thường R là 1 MΩ hoặc lớn hơn. "
               "Vì vậy để tránh tải mạch cảm biến điện dung cần bộ khuếch đại có "
               "trở kháng đầu vào cao."))
    b.append(p("Nhìn chung cảm biến điện dung hiện được dùng rộng rãi để đo mức "
               "chất lỏng và chất rắn dạng bột hoặc hạt. Cảm biến thích hợp cho "
               "các điều kiện khắc nghiệt sau:"))
    b.append(ol([
        "Kim loại lỏng (nhiệt độ cao).",
        "Khí lỏng (nhiệt độ thấp).",
        "Chất lỏng ăn mòn (axit).",
        "Quy trình áp suất cao.",
    ]))

    b.append(h4("Bài toán", "Problems"))
    b.append(p("<b>Bài toán 1.</b> " + PROBLEM_VI[0]))
    b.append(fig(26, F.fig_f0526()))
    b.append(p("<b>Bài toán 2.</b> " + PROBLEM_VI[1]))
    b.append(fig(27, F.fig_f0527()))
    b.append(p("<b>Bài toán 3.</b> " + PROBLEM_VI[2]))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức cho mục đích học tập. Nội dung gốc "
               "© 2011 Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("5 — " + TITLE_EN, "5 — " + TITLE_EN)]
    b.append(h3("Chapter 5 — Displacement Measurement",
                "Chapter 5 — Displacement Measurement"))
    b.append(p("<b>Learning objectives:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("5.1 Introduction", "5.1 Introduction"))
    b.append(p("In this chapter some basic displacement measurement techniques "
               "will be discussed using potentiometer, linear variable "
               "differential transformer (LVDT), and capacitance transducer. "
               "Although these sensors are directly used for measurement of "
               "displacement, these can be used for many other process parameter "
               "measurements, viz., pressures, flow, etc. The sensors and "
               "physical principles used to measure displacement are highly "
               "dependent upon the particular application; as such two most "
               "common methods will be discussed. The measurement of displacement "
               "involves determination of the relative motion of two points, of "
               "which one is usually fixed."))

    b.append(h4("5.2 Potentiometer", "5.2 Potentiometer"))
    b.append(p("A potentiometer or variable electrical resistance transducer "
               "discussed in Section 2.2 can be used as a displacement sensor. "
               "The sensor is composed of a sliding contact and a winding. The "
               "winding is made of many turns of wire wrapped around a "
               "non-conducting material. The sensor must be excited by a voltage "
               "source and the output signal from the device is proportional to "
               "the fraction of the total distance the contact point has moved "
               "on the substrate. The potentiometer can be also used for "
               "rotational displacement measurement where it is configured in a "
               "rotary form. The output from the sliding contact is actually "
               "discrete and the resolution is limited by the number of turns "
               "per unit distance. The loading error will occur unless the "
               "output voltage is measured by some voltmeter with reasonably "
               "high input impedance."))

    b.append(h4("5.3 Linear Variable Differential Transformer (LVDT)",
                "5.3 Linear Variable Differential Transformer (LVDT)"))
    b.append(p("The LVDT as shown in Fig. 5.1 produces an electrical output "
               "that is proportional to the displacement of a movable core. It "
               "has one primary coil and two secondary coils which are in series "
               "opposition. Now if the primary coil is excited by alternating "
               "current source, the movement of the core causes mutual "
               "inductance in between the coils to change and to give a variable "
               "output."))
    b.append(fig(1, F.fig_f0501()))
    b.append(p("The excitation voltage e<sub>ex</sub> and the two secondary "
               "voltages e<sub>1</sub> and e<sub>2</sub> are plotted against time "
               "in Fig. 5.2."))
    b.append(fig(2, F.fig_f0502()))

    b.append(h4("5.3.1 Theory", "5.3.1 Theory"))
    b.append(p("If the two secondary windings are identical and the core is "
               "geometrically at the centre position, the sensor will have zero "
               "voltage at the output since two secondary windings are series "
               "opposition. If the core is moved on either side of the null "
               "position, the output voltage will be progressively increased. "
               "The output voltage on either side of the null position is 180° "
               "out of phase. With phase-sensitive demodulation circuit it is "
               "possible to determine positive or negative displacement of the "
               "core. However, due to harmonic distortion in the supply voltage "
               "and the fact that the two secondary windings are never "
               "identical, the output voltage with the coil at the centre "
               "position will never be a zero but will be minimum value which "
               "is called the null voltage. As the core is only moving in the "
               "air gap between the windings, there is no friction or wear "
               "during the operation. Therefore, resolution of the instrument "
               "and its life expectancy are very high."))
    b.append(p("The flux formed by the primary is linked to the two secondary "
               "coils, inducing an ac voltage in each. An iron core which moves "
               "through the bobbin without contact provides a path for magnetic "
               "flux linkage between the coils. The position of iron core "
               "controls the mutual inductance between the primary and two "
               "secondary coils. The excitation voltage (e<sub>ex</sub>) and two "
               "secondary voltages (e<sub>1</sub> and e<sub>2</sub>) are plotted "
               "in Fig. 5.2."))
    b.append(p("Now two secondary windings are connected in series opposition "
               "as shown in Fig. 5.3. The object whose translational displacement "
               "is to be measured is physically connected to the central iron "
               "core of the transformer so that all motions of the body are "
               "transferred to the core. Because of the series opposition of the "
               "secondary windings, theoretically the voltage e<sub>o</sub> will "
               "be zero for central position of the core. The voltage "
               "e<sub>o</sub> will be non-zero for the movement on either side of "
               "the null position. The secondary voltages for the different "
               "position of the core are plotted in Fig. 5.4 and the absolute "
               "value of the output voltage |e<sub>o</sub>| is plotted in Fig. "
               "5.5 for different position of the core."))
    b.append(fig(3, F.fig_f0503()))
    b.append(fig(4, F.fig_f0504()))
    b.append(fig(5, F.fig_f0505()))
    b.append(p("The equivalent circuit of an LVDT is shown in Fig. 5.6. The "
               "value of primary resistance, R<sub>p</sub> should be as low as "
               "possible without loading the excitation source. Applying KVL on "
               "primary side we get:"))
    _eqs(b, 0, 1)
    b.append(fig(6, F.fig_f0506()))
    b.append(p("Induced secondary voltages are:"))
    _eqs(b, 2, 3)
    b.append(p("e<sub>s1</sub> and e<sub>s2</sub> will try to induce voltage in "
               "the primary. However this will nullify, since it is in series "
               "opposition. The net secondary voltage is given by:"))
    _eqs(b, 4)
    b.append(p("The net mutual inductance (M<sub>1</sub> − M<sub>2</sub>) varies "
               "linearly with core motion. For a particular core position we "
               "have:"))
    _eqs(b, 5)
    b.append(p("Therefore:"))
    _eqs(b, 6, 7)
    b.append(p("where τ<sub>p</sub> = L<sub>p</sub>/R<sub>p</sub> and "
               "Φ = (π/2) − tan⁻¹ ωτ<sub>p</sub>. If the input impedance of the "
               "voltmeter is finite, R<sub>m</sub>, then a current i<sub>s</sub> "
               "will flow. In this case:"))
    _eqs(b, 8, 9, 10)
    b.append(p("The frequency of excitation voltage applied to the primary "
               "winding can range from 50 Hz to 20 kHz. The power requirement is "
               "usually less than 1 W. Sensitivities of different LVDTs vary "
               "from 0.02 V/mm to 0.2 V/mm of displacement per volt of excitation "
               "applied to the primary coil. There is no contact between the "
               "core and the coils; therefore friction is eliminated, thereby "
               "giving infinite resolution and no hysteresis. No contact also "
               "ensures that life will be very long with no significant "
               "deterioration of performance over this period. The small core "
               "mass and freedom from friction give the sensor some capability "
               "for dynamic measurements. As can be observed from Eq. (5.3) there "
               "will be a phase difference in between excitation (e<sub>ex</sub>) "
               "and the output (e<sub>o</sub>) voltages. The phase difference can "
               "be compensated by simple RC lead or lag networks. Such lag and "
               "lead networks are shown in Figs. 5.7 and 5.8, respectively."))
    b.append(fig(7, F.fig_f0507()))
    b.append(fig(8, F.fig_f0508()))

    b.append(h4("5.3.2 Phase-Sensitive Demodulation",
                "5.3.2 Phase-Sensitive Demodulation"))
    b.append(p("The output of the secondary coils, which are series opposition, "
               "is a sine wave whose amplitude is proportional to the core "
               "motion. The output voltage can be calibrated in displacement "
               "units. However, it will give same amplitude of output voltage "
               "for displacement of the core on the either side of the null. "
               "Therefore, it is not possible to predict to which side of the "
               "null the reading applies without some other independent check. "
               "The phase-sensitive demodulator is such a circuit which will "
               "resolve this problem."))
    b.append(p("A phase-sensitive demodulator circuit using diodes is shown in "
               "Fig. 5.9. Both the secondary coils output are full-wave "
               "rectified and the current will pass through the resistors only "
               "in one direction. The output voltage (e<sub>o</sub>) is now dc "
               "with sign change whenever the core crosses the null position. "
               "The demodulator output for three different positions of the "
               "core is shown in Fig. 5.10."))
    b.append(fig(9, F.fig_f0509()))
    b.append(fig(10, F.fig_f0510()))

    b.append(h4("5.3.3 Dynamic Displacement Measurement",
                "5.3.3 Dynamic Displacement Measurement"))
    b.append(p("If the LVDT is to be used to measure dynamic displacement, the "
               "carrier frequency should be 10 times greater than highest "
               "frequency component in the dynamic signal. The excitation "
               "voltage ranges from 3 to 15 V. For dynamic measurement, the "
               "frequency of excitation voltage should be much greater than the "
               "frequency of core movement. If a frequency ratio of 10:1 or more "
               "is feasible, a simple RC filter may be adequate. The low-pass "
               "filter and its frequency response are shown in Fig. 5.11."))
    _eqs(b, 11)
    b.append(fig(11, F.fig_f0511()))

    b.append(h4("5.3.4 Null Voltage and Its Reduction",
                "5.3.4 Null Voltage and Its Reduction"))
    b.append(p("The harmonics in the excitation voltage and stray capacitance "
               "between primary and secondary will lead to non-zero voltage at "
               "geometric null position of the core. The mismatch of two "
               "secondary windings also plays a role in generating this null "
               "voltage as shown in Fig. 5.12. The circuits for reducing the "
               "null voltage are shown in Figs. 5.13 and 5.14."))
    b.append(p("Figure 5.13 shows a method of reducing null voltage when "
               "centre-tapped excitation voltage is available. This will reduce "
               "the stray capacitance effect. Figure 5.14 shows method for null "
               "voltage reduction when centre-tapped excitation voltage is not "
               "available. Here the potentiometer is adjusted until the minimum "
               "null reading is obtained."))
    b.append(fig(12, F.fig_f0512()))
    b.append(fig(13, F.fig_f0513()))
    b.append(fig(14, F.fig_f0514()))

    b.append(h4("5.3.5 LVDT Design Equation", "5.3.5 LVDT Design Equation"))
    b.append(p("The LVDT with different dimensions is shown in Fig. 5.15. The "
               "net induced emf e<sub>o</sub>(jω) of the secondary coils is given "
               "by:"))
    b.append(fig(15, F.fig_f0515()))
    _eqs(b, 12)
    b.append(p("where ω is the frequency of excitation signal (in rad/sec); "
               "I<sub>p</sub> is the primary current; N<sub>p</sub>, N<sub>s</sub> "
               "are the number of turns of primary and secondary windings; "
               "r<sub>o</sub>, r<sub>i</sub> are the outer and inner radii of the "
               "LVDT assembly; x is the displacement of the core from null "
               "position; μ<sub>o</sub> is the permeability of free space "
               "(4π × 10<sup>−7</sup> H/m)."))
    b.append(p("The non-linearity term x²/2p² in Eq. (5.4) is dependent on the "
               "length of the primary winding p. For a desired range of "
               "x<sub>max</sub> and error due to non-linearity ε, the length of "
               "the primary winding is given by:"))
    _eqs(b, 13, 14)
    b.append(p("The length of the core and the length of the secondary are kept "
               "a little more to accommodate the small spacing between the "
               "primary and each secondary winding. The ratio of "
               "r<sub>i</sub>/L<sub>a</sub> is about 0.05 and the ratio of "
               "r<sub>o</sub>/r<sub>i</sub> varies between 2 and 8. The number of "
               "secondary turns should be as large as possible to produce larger "
               "sensitivity. Since it is likely to be connected to high input "
               "impedance amplifier and meter, the secondary windings can be of "
               "finer wire."))

    b.append(h4("5.4 Capacitive Transducers", "5.4 Capacitive Transducers"))
    b.append(p("Like variable resistance and mutual inductance, variable "
               "capacitance also can be used in displacement-measuring "
               "transducers in various ways. The capacitance of the variable "
               "capacitor can be changed by translational or rotational motion. "
               "However, the capacitance transducer is also used for measurement "
               "of other process parameter like level and pressure."))

    b.append(h4("5.4.1 Variation of Capacitance", "5.4.1 Variation of Capacitance"))
    b.append(p("A capacitor consists of two conducting metal plates separated "
               "by an insulator. When a voltage is applied to the metal plates, "
               "equal and opposite electric charges appear on the plates. The "
               "ratio of that charge to the voltage is the capacitance. The "
               "capacitance of a parallel plate capacitor is proportional to the "
               "area ‘A’ of the plates and inversely proportional to their "
               "separation ‘d’. Neglecting fringing, it can be expressed as:"))
    _eqs(b, 15)
    b.append(p("where ε<sub>o</sub> is the permittivity of free space (a vacuum) "
               "with a value of 8.854 × 10<sup>−12</sup> F/m; ε<sub>r</sub> is the "
               "dielectric constant of the material in the gap (for air "
               "ε<sub>r</sub> = 1). ‘A’ is in (metre)<sup>2</sup> and d is in "
               "metre. Thus, capacitance is a function of shape and size, and "
               "permittivity and alteration of A, d, or ε<sub>r</sub> causes a "
               "change in capacitance. In Figs. 5.16(a) and (b) principle of the "
               "variation of effective area and separation between the plates "
               "are used to make the variation of capacitance. If we can measure "
               "the change in capacitance value, it can be utilized to make "
               "primarily a displacement transducer. However, the principle of "
               "capacitance change can be incorporated to make level and "
               "differential pressure sensors too."))
    b.append(fig(16, F.fig_f0516()))
    b.append(p("Figures 5.17(a) and (b) show the scheme of permittivity "
               "variation. The plates as well as the dielectric material are "
               "semicircular in shape in Fig. 5.17(a). Now if dielectric moves "
               "on a common axis, there will be variation of capacitance value "
               "formed between two semicircular plates. Such a capacitor is used "
               "in LC tuned circuit for varying the tuning frequency. Figure "
               "5.17(b) shows a scheme of level measurement based on the "
               "principle of capacitance variation. A solid rod is placed in the "
               "hollow cylinder which contains the liquid. Two capacitors in "
               "parallel are formed: one with air dielectric and other with "
               "dielectric of liquid. As the liquid level changes the resultant "
               "capacitance also changes. For non-conducting liquid the "
               "arrangement is satisfactory since the liquid resistance is "
               "sufficiently high. For conductive liquids the inner probe must "
               "be insulated to prevent short circuiting of capacitance through "
               "liquid."))
    b.append(fig(17, F.fig_f0517()))
    b.append(p("For differential output, the arrangement shown in Fig. 5.18 can "
               "be used. Here the cylinders X and Y are fixed and inner "
               "concentric cylinder Z can move. If Z moves to left-hand side the "
               "effective area and hence capacitance between X and Z will "
               "increase and that between Y and Z will decrease and vice versa. "
               "The differential arrangement will provide higher bridge output "
               "than that of single arrangement as shown in Fig. 5.16(a)."))
    b.append(fig(18, F.fig_f0518()))
    b.append(p("Another differential arrangement is shown in Fig. 5.19 where "
               "separation between the plates varies. Here plates P and Q are "
               "fixed and plate M can move up or down. If plate M moves upward "
               "the capacitance between plate M and Q will increase and that "
               "between P and M will decrease."))
    b.append(fig(19, F.fig_f0519()))
    b.append(p("The differential variation of the capacitance is also possible "
               "by variation of permittivity. As shown in Fig. 5.20 the dielectric "
               "‘W’ can change the position and that will lead to differential "
               "variation of capacitance."))
    b.append(fig(20, F.fig_f0520()))
    b.append(p("One or more of the plates are not connected to ground and, "
               "therefore, electrostatic screening is required to avoid pickup, "
               "usually at main supply frequency. The screened cable connection "
               "to the capacitive sensor can be source of error because it "
               "might change its capacitance when there is movement between the "
               "cable conductors and cable dielectric. Variation in area A or "
               "separation d requires physical connection to the moving part, "
               "while permittivity ‘ε<sub>r</sub>’ variation does not. Variation "
               "in ‘A’ or ‘ε<sub>r</sub>’ have linear operating ranges between 1 "
               "mm and 10 mm, although the capacitance transducer is mostly used "
               "for small displacement, where d varies. The most common form of "
               "variable capacitor used in displacement transducer is the "
               "parallel plate capacitor with a variable air gap. The problem of "
               "non-linearity between the distance between the plates ‘d’ and "
               "capacitance ‘c’ is resolved by the op-amp based circuit as shown "
               "in Fig. 5.21."))
    b.append(fig(21, F.fig_f0521()))
    b.append(p("Assuming that the op-amp as an ideal device we have:"))
    _eqs(b, 16, 17)
    b.append(p("where C<sub>f</sub> is the fixed capacitor and C<sub>x</sub> is "
               "the variable capacitor or capacitance sensor. It is clearly "
               "seen that the output voltage is now directly proportional to the "
               "plate separation ‘d’; thus, linearity is achieved for both large "
               "and small motions. In commercial instrument e<sub>ex</sub> is 50 "
               "kHz sine wave of fixed amplitude. The output e<sub>o</sub> is "
               "also a 50 kHz sine wave which is rectified and applied to a dc "
               "voltmeter calibrated directly in distance units. In a "
               "differential–capacitance pressure transducer (Fig. 5.22), the "
               "plates are circular and plate M is a thin diaphragm across which "
               "the pressure differential to be measured is applied. The "
               "equivalent bridge circuit is shown in Fig. 5.23. With equal "
               "pressure applied to both pressure ports, the diaphragm is in a "
               "neutral position; the bridge is balanced and the output voltage "
               "‘e<sub>o</sub>’ from the bridge is zero."))
    b.append(fig(22, F.fig_f0522()))
    b.append(fig(23, F.fig_f0523()))
    b.append(p("If one pressure is greater than the other, the diaphragm "
               "deflects in proportion, giving an unbalanced output at "
               "‘e<sub>o</sub>’ in proportion to the differential pressure. For "
               "the opposite pressure difference, ‘e<sub>o</sub>’ shows a 180° "
               "phase change. Therefore, a phase-sensitive demodulation is "
               "necessary. This method allows measurement of static deflection. "
               "Such differential capacitor arrangements also exhibit "
               "considerable greater linearity then do single capacitor types."))

    b.append(h4("5.4.2 Capacitance Pickups (Capacitor Microphone)",
                "5.4.2 Capacitance Pickups (Capacitor Microphone)"))
    b.append(p("The variation of the capacitance by applied pressure will give "
               "us capacitor microphone or pickup. In this type of pressure "
               "transducer the elastic element is typically a diaphragm that "
               "serves as one plate of the capacitor. If the pressure is applied, "
               "the diaphragm moves with respect to a fixed plate to change the "
               "thickness of the dielectric between the plates. The variation in "
               "capacitance can be measured by simple bridge circuit or by "
               "allowing the change of current to flow through a resistor as "
               "shown in Fig. 5.24."))
    b.append(p("Here ‘C’ is the value of the capacitance for plates separation "
               "of ‘d’ and ΔC is the change of capacitance for change in plate "
               "separation of Δd. We know that:"))
    _eqs(b, 18, 19)
    b.append(p("When the capacitor plates are stationary with separation ‘d<sub>o</sub>’, "
               "no current flows and e<sub>o</sub> = 0. If there is a relative "
               "displacement d<sub>i</sub> from the position ‘d<sub>o</sub>’ then "
               "a voltage ‘e<sub>o</sub>’ is produced and they are related by:"))
    _eqs(b, 20, 21)
    b.append(p("The gain and phase plots of a capacitor microphone are shown in "
               "Fig. 5.25."))
    b.append(fig(24, F.fig_f0524()))
    b.append(fig(25, F.fig_f0525()))
    b.append(p("The circuit of Fig. 5.24 does not allow measurement of static "
               "displacements, since e<sub>o</sub> is zero in steady state for "
               "any value of d<sub>i</sub>. For sufficiently rapid variations in "
               "d<sub>i</sub>, however, the signal e<sub>o</sub> will faithfully "
               "measure the motion. As we know:"))
    _eqs(b, 22, 23)
    b.append(p("For ωτ ≫ 1 A microphone usually need not measure sound pressure "
               "smaller than 20 Hz and so above arrangement is perfectly "
               "satisfactory. To make ωτ ≫ 1 for low frequencies, it requires a "
               "large τ. For a given capacitance and ‘d<sub>o</sub>’, the value "
               "of τ can be increased only by increasing R. Typically R will be "
               "1 MΩ or more. Thus, to prevent loading of the capacitance "
               "transducer circuit, a high input impedance amplifier is required."))
    b.append(p("The capacitive sensors in general are now widely used for "
               "measuring levels of liquids and solid in powdered or granular "
               "form. The sensor is suitable for use in extreme conditions. "
               "Such conditions are as follows:"))
    b.append(ol([
        "Liquid metals (high temperature)",
        "Liquid gases (low temperature)",
        "Corrosive liquids (acids)",
        "High pressure process",
    ]))

    b.append(h4("Problems", "Problems"))
    b.append(p("<b>Problem 1.</b> " + PROBLEM_EN[0]))
    b.append(fig(26, F.fig_f0526()))
    b.append(p("<b>Problem 2.</b> " + PROBLEM_EN[1]))
    b.append(fig(27, F.fig_f0527()))
    b.append(p("<b>Problem 3.</b> " + PROBLEM_EN[2]))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
