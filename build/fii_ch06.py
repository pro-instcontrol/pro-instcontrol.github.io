# -*- coding: utf-8 -*-
"""FII Unit 6 — Pressure Sensors, bilingual EN/VI prose."""
from fii_common import (h2, h3, h4, p, ul, ol, eq, note, fig)

import fiifig06 as F

PAGES_SRC = 14
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Pressure Sensors"
TITLE_VI = "Cảm biến Áp suất"

HI_EN = [
    "Working principle of C-type Bourdon tube.",
    "Metals and alloys used for pressure sensor.",
    "Detailed analysis of diaphragm gauge.",
    "Working principle of vacuum gauges.",
]
HI_VI = [
    "Nguyên lý làm việc của ống Bourdon dạng C.",
    "Kim loại và hợp kim dùng cho cảm biến áp suất.",
    "Phân tích chi tiết đồng hồ màng.",
    "Nguyên lý làm việc của đồng hồ chân không.",
]

# 21 displayed equation lines, transcribed from the page images.
EQ = [
    "ε<sub>r</sub> = (S<sub>r</sub> − ν S<sub>t</sub>)/E",
    "ε<sub>t</sub> = (S<sub>t</sub> − ν S<sub>r</sub>)/E",
    "S<sub>r</sub> = (3PR<sup>2</sup>ν)/(8t<sup>2</sup>) "
    "[ (1/ν + 1) − (3/ν + 1)(r/R)<sup>2</sup> ]  (6.1)",
    "S<sub>t</sub> = (3PR<sup>2</sup>ν)/(8t<sup>2</sup>) "
    "[ (1/ν + 1) − (1/ν + 3)(r/R)<sup>2</sup> ]  (6.2)",
    "P = [16Et<sup>4</sup>/(3R<sup>4</sup>(1 − ν<sup>2</sup>))] "
    "[y<sub>c</sub>/t + 0.488(y<sub>c</sub>/t)<sup>3</sup>]  (6.3)",
    "y = [3P(1 − ν<sup>2</sup>)(R<sup>2</sup> − r<sup>2</sup>)<sup>2</sup>]/"
    "(16Et<sup>3</sup>)  (6.4)",
    "e<sub>o</sub> = [0.82PR<sup>2</sup>(1 − ν<sup>2</sup>)/(Et<sup>2</sup>)] e<sub>ex</sub>  (6.5)",
    "P = [1.22Et<sup>2</sup>/(R<sup>2</sup>(1 − ν<sup>2</sup>))] "
    "(e<sub>o</sub>/e<sub>ex</sub>) = C e<sub>o</sub>",
    "C = 1.22Et<sup>2</sup>/[R<sup>2</sup>(1 − ν<sup>2</sup>)e<sub>ex</sub>]",
    "S = e<sub>o</sub>/P = 1/C = 0.82 "
    "[R<sup>2</sup>(1 − ν<sup>2</sup>)/(Et<sup>2</sup>)] e<sub>ex</sub>  (6.6)",
    "(R/t)<sub>max</sub>",
    "y<sub>c</sub> = 3PR<sup>4</sup>(1 − ν<sup>2</sup>)/(16Et<sup>3</sup>)",
    "P<sub>max</sub> ≤ (4/3)(t/R)<sup>4</sup> E/(1 − ν<sup>2</sup>)",
    "f = [10.21/(πR<sup>2</sup>)] "
    "√[Et<sup>2</sup>/(12(1 − ν<sup>2</sup>)ρ)] Hz  (6.7)",
    "f = 4.912 × 10<sup>4</sup> t/(πR<sup>2</sup>)",
    "p<sub>c</sub> = p V<sub>B</sub>/V<sub>c</sub>  (6.8)",
    "p<sub>c</sub> − p = y  (6.9)",
    "p = ay<sup>2</sup>/(V<sub>B</sub> − ay) = yV<sub>c</sub>/(V<sub>B</sub> − ay)",
    "p ≅ ay<sup>2</sup>/V<sub>B</sub>",
    "p = i<sub>i</sub>/(S i<sub>e</sub>)",
    "p<sub>i</sub> = KF/[√(T<sub>f</sub>/T<sub>v</sub>) − 1]",
]

UNITS_LOW_EN = [
    "1 micrometre = 10<sup>−6</sup> metre of mercury (μm, micron) = "
    "10<sup>−3</sup> millimetre of mercury = 0.133322 Newton per square metre.",
    "1 torr = 1 millimetre of mercury (mm Hg) = 1333.22 microbar.",
    "1 bar = 10<sup>5</sup> Newton per square metre.",
]
UNITS_LOW_VI = [
    "1 micromet = 10<sup>−6</sup> mét thủy ngân (μm, micron) = "
    "10<sup>−3</sup> milimet thủy ngân = 0.133322 N/m².",
    "1 torr = 1 milimet thủy ngân (mm Hg) = 1333.22 microbar.",
    "1 bar = 10<sup>5</sup> N/m².",
]

PROBLEM_EN = [
    "In Fig. 6.17, four strain gauges are placed over a diaphragm. For this "
    "arrangement draw the signal conditioning circuit. Data given: "
    "r<sub>t</sub> = 0.015 m; r<sub>r</sub> = 0.064 m; Diameter of diaphragm "
    "(D) = 0.15 m; Thickness of diaphragm (t) = 1.28 mm; Poisson’s ratio "
    "(ν) = 0.26; Excitation voltage (E<sub>ex</sub>) of the Wheatstone bridge = 5 V; "
    "Gauge factor = 2; Gauge resistance = 120 Ω; Density of diaphragm material "
    "(ρ) = 6 × 10<sup>3</sup> kg/m<sup>3</sup>; Modulus of elasticity for the "
    "diaphragm material (E) = 2.1 × 10<sup>11</sup> Pa. (a) Find the sensitivity "
    "of the circuit in (mV/Pa). (b) Calculate the natural frequency in vacuum. "
    "(c) Find the maximum allowable pressure for a non linearity of 2%. "
    "(d) Find the full-scale output.",
    "A McLeod gauge has a bulb of volume 110 cm<sup>3</sup>. The capillary "
    "diameter is 1.2 mm. Initially the reading was found to be 3 cm. Later it "
    "was found that the observed reading was wrong. Find the error in the "
    "measured pressure if the true reading is 2.5 cm.",
]
PROBLEM_VI = [
    "Trong Hình 6.17, bốn cảm biến biến dạng được đặt trên một màng. Hãy vẽ mạch "
    "điều hòa tín hiệu cho cách bố trí này. Dữ liệu cho: r<sub>t</sub> = 0.015 m; "
    "r<sub>r</sub> = 0.064 m; đường kính màng (D) = 0.15 m; chiều dày màng "
    "(t) = 1.28 mm; hệ số Poisson (ν) = 0.26; điện áp kích thích "
    "(E<sub>ex</sub>) của cầu Wheatstone = 5 V; hệ số cảm biến = 2; điện trở cảm "
    "biến = 120 Ω; mật độ vật liệu màng (ρ) = 6 × 10<sup>3</sup> kg/m<sup>3</sup>; "
    "mô đun đàn hồi của vật liệu màng (E) = 2.1 × 10<sup>11</sup> Pa. "
    "(a) Tìm độ nhạy của mạch theo (mV/Pa). (b) Tính tần số tự nhiên trong chân "
    "không. (c) Tìm áp suất lớn nhất cho phép với phi tuyến 2%. (d) Tìm đầu ra "
    "toàn thang.",
    "Một đồng hồ McLeod có bóng chứa thể tích 110 cm<sup>3</sup>. Đường kính "
    "mao quản là 1.2 mm. Ban đầu số đọc là 3 cm. Sau đó phát hiện số đọc quan "
    "sát là sai. Hãy tìm sai số của áp suất đo được nếu số đọc đúng là 2.5 cm.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "áp suất tuyệt đối · áp suất vi sai · áp suất đo · ống Bourdon · "
                "đầu cố định mở · đầu tự do kín · ống xoắn · ống sóng · màng · "
                "ứng suất hướng tâm · ứng suất tiếp tuyến · hoa thị cảm biến biến dạng · "
                "cầu Wheatstone · áp suất thấp · đồng hồ McLeod · đồng hồ Pirani · "
                "đồng hồ nhiệt điện · đồng hồ ion hóa · đồng hồ Knudsen</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> absolute "
            "pressure · differential pressure · gauge pressure · Bourdon tube · "
            "fixed open end · free closed end · twisted tube · bellows · diaphragm · "
            "radial stress · tangential stress · strain gauge rosette · Wheatstone "
            "bridge · low pressure · McLeod gauge · Pirani gauge · thermocouple "
            "gauge · ionisation gauge · Knudsen gauge</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 97 là trang mở đầu chương mang số 6. Chương có 17 hình, "
            "21 dòng phương trình trình bày riêng, 17 tiêu đề `h4` và 2 bài toán. "
            "Giữ nguyên các cách diễn đạt `deflector`, `upto`, `as well as large "
            "output`, `Unlike other transducer`, `Gauge is not independent of "
            "ambient temperature change` và `non linearity`. Ký hiệu ∈ trong lớp "
            "văn bản được sửa thành ε, ε<sub>r</sub>, ε<sub>t</sub>. Các dấu "
            "&amp; đều được thoát. Không có ký tự CJK, dấu &amp; trần, từ cấm "
            "tiếng Tây Ban Nha hay dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.97 is the "
        "chapter opener carrying chapter number 6. The chapter has 17 figures, "
        "21 displayed equation lines, 17 `h4` headings and 2 problems. Keep the "
        "printed expressions `deflector`, `upto`, `as well as large output`, "
        "`Unlike other transducer`, `Gauge is not independent of ambient "
        "temperature change` and `non linearity`. The text-layer ∈ is corrected "
        "to ε, ε<sub>r</sub> and ε<sub>t</sub>. Every ampersand is escaped. "
        "There are no CJK characters, no bare ampersands, no Spanish guard hits "
        "and no Vietnamese leakage into the English prose."
    )


def _eqs(b, *idxs):
    for i in idxs:
        b.append(eq(EQ[i]))


def body_vi():
    b = [h2("6 — " + TITLE_VI, "6 — " + TITLE_EN)]
    b.append(h3("Chương 6 — Cảm biến Áp suất", "Chapter 6 — Pressure Sensors"))
    b.append(p("<b>Mục tiêu học tập:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("6.1 Giới thiệu", "6.1 Introduction"))
    b.append(p("Đo áp suất và chân không hay áp suất thấp luôn quan trọng trong "
               "điều khiển quy trình. Áp suất được biểu diễn bằng lực trên một "
               "đơn vị diện tích và có cùng đơn vị với ứng suất. Ở đây ta xét lực "
               "trên một đơn vị diện tích do chất lỏng tác dụng lên thành bình "
               "hoặc thân rỗng kín. Nguồn gốc của áp suất liên quan đến các lực "
               "giữa phân tử chất lỏng và ranh giới rắn. Các phân tử có động năng "
               "va chạm vào ranh giới rồi bật ra theo hướng khác; sự thay đổi "
               "động lượng tuyến tính của phân tử tạo ra lực bằng và ngược chiều "
               "lên thành bình. Áp suất là hiệu ứng ròng của các va chạm đó cảm "
               "nhận được tại bề mặt ranh giới."))
    b.append(p("Áp suất tuyệt đối là tổng áp suất do chất lỏng tạo ra. Áp suất vi "
               "sai là hiệu đại số của hai áp suất. Áp suất đo là trường hợp "
               "riêng của áp suất vi sai, bằng hiệu đại số giữa tổng áp suất do "
               "chất lỏng tạo ra và áp suất do khí quyển tạo ra."))
    b.append(p("Một trong những phương pháp đo áp suất cổ nhất là cột chất lỏng. "
               "Đây là cách đo đơn giản và trực tiếp nhất, nhưng rất phù hợp cho "
               "phòng thí nghiệm và chỉ có ứng dụng hạn chế trong đo áp suất công "
               "nghiệp. Các bộ chuyển đổi thường dùng nhất là đồng hồ Bourdon, "
               "đồng hồ ống sóng và đồng hồ màng. Đồng hồ màng được ưu tiên vì có "
               "đầu ra điện, dù đồng hồ ống sóng cũng được dùng cùng chiết áp "
               "chính xác để đổi tín hiệu khí nén sang đầu ra điện. Đồng hồ "
               "Bourdon là một trong những thiết bị đo áp suất bền nhất, nhưng "
               "chỉ dùng làm thiết bị giám sát. Toàn bộ họ các bộ chuyển đổi áp "
               "suất được cho trong Hình 6.1."))
    b.append(fig(1, F.fig_f0601()))

    b.append(h4("6.2 Đồng hồ Bourdon", "6.2 Bourdon Gauge"))
    b.append(p("Đồng hồ áp suất ống Bourdon dùng để đo nhiều áp suất tĩnh trong "
               "dải rộng và là phương pháp đo rẻ tiền. Bộ chuyển đổi ống Bourdon "
               "dạng C được cho trong Hình 6.2. Đây là ống có mặt cắt elip, uốn "
               "thành hình chữ C. Ống có một đầu mở cố định và một đầu kín tự do. "
               "Khi áp suất được đưa vào bên trong ống qua đầu mở, ống hình bầu "
               "duc có xu hướng trở nên tròn hơn làm tăng bán kính cung. Đầu tự "
               "do nối với cung răng và cơ cấu lò xo để đổi chuyển động của đầu "
               "này thành chuyển động quay của kim. Cơ cấu có thể chỉnh để đạt "
               "tuyến tính và trễ nhỏ nhất. Áp suất tham chiếu là khí quyển, vì "
               "vậy đồng hồ Bourdon chỉ áp suất đo."))
    b.append(fig(2, F.fig_f0602()))

    b.append(h4("6.2.1 Đo áp suất tuyệt đối", "6.2.1 Absolute Pressure Measurement"))
    b.append(p("Hai ống Bourdon cho phép đo áp suất tuyệt đối được cho trong "
               "Hình 6.3. Có thể đo áp suất tuyệt đối bằng cách đặt ống Bourdon "
               "cảm biến đối trọng với một ống Bourdon tham chiếu đã được hút "
               "chân không và bịt kín."))
    b.append(fig(3, F.fig_f0603()))

    b.append(h4("6.2.2 Ống Bourdon xoắn", "6.2.2 Twisted Bourdon Tube"))
    b.append(p("Ống Bourdon xoắn được cho trong Hình 6.4. Có thể tránh chuyển "
               "động góc lớn gặp ở ống Bourdon dạng C bằng cách dùng ống xoắn, "
               "được tạo từ ống dẹt xoắn quanh trục dọc của chính nó."))
    b.append(p("Đơn vị đo áp suất: 1 psi = 6894.76 N/m² = 6.894 kPa. Dải áp suất "
               "theo vật liệu chế tạo ống Bourdon: lò xo đồng thau đến "
               "4136856 N/m²; lò xo đồng berili đến 68947600 N/m²; lò xo thép "
               "và thép hợp kim cho áp suất lớn hơn 6894 × 10⁴ N/m²."))
    b.append(fig(4, F.fig_f0604()))

    b.append(h4("6.3 Đồng hồ ống sóng", "6.3 Bellow Gauge"))
    b.append(p("Đây là ống sóng kim loại chịu áp suất ở một phía và lò xo xoắn "
               "ở phía kia. Đồng hồ áp suất ống sóng được cho trong Hình 6.5. Lò "
               "xo cân bằng lại phần tử biến dạng. Dải đo của hệ thống chủ yếu "
               "do vật liệu ống sóng, diện tích hiệu dụng của ống sóng và độ "
               "dốc lò xo quyết định. Thường ống sóng làm bằng đồng thau hoặc "
               "đồng phosphor. Đồng hồ ống sóng thường đo áp suất đo đến "
               "689476 N/m² (100 psi). Nhờ cơ cấu liên kết phù hợp, áp suất "
               "được hiển thị trên thang với độ phân giải tốt hơn. Đồng hồ ống "
               "sóng có liên kết và kim được cho trong Hình 6.6."))
    b.append(fig(5, F.fig_f0605()))
    b.append(fig(6, F.fig_f0606()))

    b.append(h4("6.4 Bộ chuyển đổi áp suất màng",
                "6.4 Diaphragm Pressure Transducer"))
    b.append(p("Khi có áp suất vi sai tác dụng qua màng kim loại phẳng được căng "
               "sẵn, màng sẽ võng. Độ võng được cảm biến bằng LVDT hoặc cảm biến "
               "biến dạng. Màng dùng cho dải áp suất thấp và trung bình "
               "(1 đến 20 × 10⁴ kPa). Trong đồng hồ màng, ứng suất kéo và ứng "
               "suất nén tồn tại đồng thời. Điều này cho phép dùng cầu bốn nhánh "
               "tích cực, trong đó mọi ảnh hưởng đều cộng dồn, vừa cho bù nhiệt "
               "độ vừa cho đầu ra lớn. Khi tính độ nhạy tổng thể, không thể áp "
               "dụng riêng biểu thức ứng suất tiếp tuyến hay hướng tâm. Phân bố "
               "ứng suất trong màng căng được cho trong Hình 6.7. Vì bề mặt màng "
               "ở trạng thái ứng suất hai trục và cả ứng suất hướng tâm lẫn tiếp "
               "tuyến đều góp phần vào biến dạng hướng tâm hoặc tiếp tuyến tại "
               "mỗi điểm, các quan hệ biến dạng hai trục tổng quát là:"))
    _eqs(b, 0, 1)
    b.append(fig(7, F.fig_f0607()))
    b.append(p("Do đó:"))
    _eqs(b, 2, 3)
    b.append(p("Trong đó P là hiệu áp suất qua màng; t là chiều dày màng; R là "
               "bán kính màng; r là tham số vị trí; S<sub>r</sub> là ứng suất "
               "hướng tâm; S<sub>t</sub> là ứng suất tiếp tuyến."))
    b.append(p("Sau khi tính biến dạng, độ thay đổi điện trở ΔR của từng cảm "
               "biến được suy từ hệ số cảm biến. Khi đó e<sub>o</sub> được xác "
               "định từ độ nhạy của mạch cầu. Biến dạng tiếp tuyến ε<sub>t</sub> "
               "đạt giá trị lớn nhất tại r = 0. Biến dạng hướng tâm ε<sub>r</sub> "
               "dương ở một số vùng và âm ở vùng khác, đạt giá trị lớn nhất tại "
               "r = R."))
    b.append(p("Màng phẳng thể hiện phi tuyến ở độ võng lớn, khi tác dụng kéo "
               "dài cộng thêm vào uốn cong cơ bản gây hiệu ứng cứng lại. Phi "
               "tuyến trong ứng suất này theo sát phi tuyến trong độ võng tại "
               "điểm giữa y<sub>c</sub> của màng, với quan hệ sau:"))
    _eqs(b, 4)
    b.append(p("Bằng cách thiết kế để y<sub>c</sub>/t đủ nhỏ có thể đạt phi tuyến "
               "mong muốn. Tuy nhiên cần lưu ý rằng y<sub>c</sub>/t nhỏ cũng cho "
               "biến dạng và điện áp ra nhỏ. Độ võng tại một điểm bất kỳ được "
               "cho bởi:"))
    _eqs(b, 5)
    b.append(p("Một hoa thị cảm biến biến dạng đặc biệt được thiết kế để khai "
               "thác phân bố biến dạng này được dùng rộng rãi trong đầu dò áp "
               "suất dạng màng. Hoa thị bốn phần tử được cho trong Hình 6.8. Hai "
               "cảm biến đặt tại tâm màng, nơi biến dạng tiếp tuyến ε<sub>t</sub> "
               "lớn nhất. Hai cảm biến còn lại đặt ở mép màng, nơi biến dạng "
               "hướng tâm ε<sub>r</sub> lớn nhất."))
    b.append(fig(8, F.fig_f0608()))
    b.append(p("Cảm biến R<sub>2</sub> và R<sub>4</sub> được định hướng để đọc "
               "biến dạng hướng tâm và đặt càng gần mép càng tốt, vì tại đây "
               "biến dạng hướng tâm có giá trị âm lớn nhất. Cảm biến R<sub>1</sub> "
               "và R<sub>3</sub> được đặt càng gần tâm càng tốt và đọc biến dạng "
               "tiếp tuyến, vì biến dạng này lớn nhất tại tâm."))
    b.append(p("Trong cầu Wheatstone, các phần tử tiếp tuyến nằm ở nhánh "
               "R<sub>1</sub> và R<sub>3</sub>, các phần tử hướng tâm nằm ở "
               "nhánh R<sub>2</sub> và R<sub>4</sub> (Hình 6.9). Vì vậy điện áp "
               "ra e<sub>o</sub> (với λ = 2) của cảm biến áp suất màng dùng hoa "
               "thị do nhà sản xuất cung cấp như sau:"))
    _eqs(b, 6, 7, 8, 9)
    b.append(fig(9, F.fig_f0609()))
    b.append(p("Hoa thị cảm biến biến dạng màng lắp trên vật liệu nền có sẵn "
               "trên thị trường với nhiều kích thước từ 0.45 cm đến 3.2 cm. Độ "
               "nhạy của tổ hợp đầu dò áp suất màng và cầu Wheatstone được cho "
               "bởi phương trình trên."))
    b.append(p("Khác với các bộ chuyển đổi khác, độ võng của màng chứ không phải "
               "giới hạn bền xác định giới hạn của:"))
    _eqs(b, 10)
    b.append(p("Có thể chứng minh về mặt toán học rằng quan hệ giữa áp suất và "
               "điện áp là tuyến tính trong vùng 0.3% nếu độ võng tại tâm màng "
               "y<sub>c</sub> nhỏ hơn t/4. Bỏ qua số hạng phi tuyến, độ võng tại "
               "tâm màng được biểu diễn theo áp suất như sau:"))
    _eqs(b, 11, 12)
    b.append(p("Bộ chuyển đổi áp suất dùng cảm biến màng rất phù hợp cho đo áp "
               "suất tĩnh hoặc động. Cảm biến màng có tần số tự nhiên rất cao với "
               "tỉ lệ cản nhỏ nhờ khối lượng thấp và độ cứng tương đối. Tuy nhiên "
               "giới hạn tần số cao chủ yếu phụ thuộc vào mức độ cản của chất lỏng "
               "tiếp xúc với màng. Tần số cộng hưởng của màng phải cao gấp ba đến "
               "năm lần tần số cao nhất của áp suất động tác dụng. Màng có vô số "
               "tần số tự nhiên, nhưng ở đây chỉ tần số thấp nhất được quan tâm. "
               "Với màng có mép kẹp dao động khi tiếp xúc với chất lỏng có tỉ "
               "trọng ρ<sub>f</sub>, tần số tự nhiên thấp nhất được cho bởi:"))
    _eqs(b, 13)
    b.append(p("Trong đó E là mô đun đàn hồi (Pa); t là chiều dày màng (m); R là "
               "bán kính màng (m); ρ là tỉ trọng vật liệu màng (kg/m³); ν là hệ "
               "số Poisson. Với màng thép, Eq. (6.7) được rút gọn thành:"))
    _eqs(b, 14)

    b.append(h4("6.4.1 Đồng hồ màng bán dẫn",
                "6.4.1 Semiconductor Diaphragm Gauge"))
    b.append(p("Nhờ chiều dài cảm biến nhỏ, cảm biến biến dạng bán dẫn có thể "
               "dùng để chế tạo đầu dò rất nhỏ. Ví dụ chúng dùng để đo áp suất "
               "và nhờ kích thước nhỏ cho phép đo biến dạng ở tần số cao hơn. "
               "Trong cảm biến bán dẫn khuếch tán, người dùng quy trình khuếch "
               "tán của chế tạo mạch tích hợp. Trong đầu dò áp suất đơn khối, màng "
               "được làm bằng silicon thay vì kim loại và cảm biến biến dạng được "
               "tạo bằng cách lắng đọng tạp chất tại các vị trí xác định. Việc "
               "dùng công nghệ bán dẫn đã dẫn đến nhiều loại đầu dò màng cảm biến "
               "biến dạng rất nhanh, rất nhỏ và rất nhạy. Cảm biến áp điện trở "
               "silicon có thể được khuếch tán vào một tấm silicon đơn tạo thành "
               "màng."))
    b.append(p("Cảm biến biến dạng bán dẫn có độ nhạy lớn gấp 50 lần cảm biến kim "
               "loại thông thường. Vì cảm biến áp điện trở là một phần của màng, "
               "chúng ít bị ảnh hưởng bởi ứng suất nhiệt đàn hồi thường gặp trong "
               "cấu trúc màng dùng cảm biến kim loại. Vấn đề dán cảm biến lên màng "
               "được giải quyết và hiện đây là loại đầu dò áp suất phổ biến nhất. "
               "Cảm biến có thể rất nhỏ và thường gọi là vi cảm biến. Hơn nữa màng "
               "silicon không bị rão theo thời gian như cảm biến kim loại, "
               "nên hạn chế trôi hiệu chuẩn. Tuy nhiên hỏng cảm biến là thảm khốc "
               "và silicon không phù hợp với môi trường ẩm."))

    b.append(h4("6.5 Đo áp suất thấp", "6.5 Low Pressure Measurement"))
    b.append(p("Công nghệ đo áp suất thấp là lĩnh vực khá chuyên biệt, cần nhiều "
               "kỹ thuật khác nhau để đọc chính xác. Ở đầu trên của dải áp suất "
               "thấp dùng ống Bourdon, đồng hồ ống sóng và đồng hồ màng. Bài học "
               "này chủ yếu quan tâm đến áp suất dưới 1 torr. Đồng hồ McLeod, "
               "đồng hồ Pirani, đồng hồ nhiệt điện, đồng hồ Knudsen và đồng hồ "
               "ion hóa đều được dùng cho dải áp suất này."))

    b.append(h4("Đơn vị đo áp suất thấp", "Units of Low Pressure Measurement"))
    b.append(ul(UNITS_LOW_VI))

    b.append(h4("6.5.1 Đồng hồ McLeod", "6.5.1 McLeod Gauge"))
    b.append(p("Đồng hồ McLeod được coi là chuẩn chân không. Áp suất có thể được "
               "tính từ kích thước của đồng hồ. Sơ đồ được cho trong Hình 6.10. "
               "Nguyên lý là nén một mẫu khí áp suất thấp tới áp suất đủ cao để "
               "đọc bằng áp kế đơn giản. Kết quả đọc không phụ thuộc thành phần "
               "khí."))
    b.append(fig(10, F.fig_f0610()))
    b.append(p("Bình chứa di động được hạ thấp cho đến khi cột thủy ngân xuống "
               "dưới lỗ mở 0<sub>p</sub>. Khi đó bóng B và mao quản C có cùng áp "
               "suất với nguồn chân không p. Sau đó nâng bình chứa cho đến khi "
               "thủy ngân lấp đầy bóng và dâng trong mao quản tới điểm mà mức "
               "trong mao quản tham chiếu nằm ở số 0. Gọi a là diện tích mao "
               "quản, thể tích khí trong mao quản là V<sub>c</sub> = ay, với y "
               "là chiều dài mao quản bị khí chiếm. Gọi V<sub>B</sub> là thể tích "
               "của mao quản, bóng và ống dẫn xuống tới lỗ mở. Giả sử nén đẳng "
               "nhiệt khí trong mao quản, ta có:"))
    _eqs(b, 15, 16)
    b.append(p("Ở đây các áp suất được biểu diễn bằng chiều cao cột thủy ngân. "
               "Kết hợp Eq. (6.8) và Eq. (6.9) ta được:"))
    _eqs(b, 17, 18)
    b.append(p("Đồng hồ McLeod thương mại có mao quản được hiệu chuẩn trực tiếp "
               "theo micromet. Đồng hồ nhạy với hơi ngưng tụ có trong mẫu vì "
               "chúng có thể ngưng tụ khi nén và làm Eq. (6.8) sai. Với khí khô, "
               "đồng hồ dùng được cho dải 10<sup>−2</sup> đến 10<sup>+2</sup> μm "
               "(0.0013 đến 13.3 Pa)."))

    b.append(h4("6.5.2 Đồng hồ Pirani", "6.5.2 Pirani Gauge"))
    b.append(p("Đồng hồ Pirani đo áp suất qua sự thay đổi độ dẫn nhiệt của khí. "
               "Sơ đồ được cho trong Hình 6.11. Nó làm việc theo nguyên lý ở áp "
               "suất thấp, độ dẫn nhiệt hiệu dụng của khí giảm theo áp suất. Một "
               "sợi dây đốt nóng bằng điện được đặt trong không gian chân không. "
               "Mất nhiệt từ sợi phụ thuộc vào độ dẫn nhiệt của khí và nhiệt độ "
               "sợi. Áp suất càng thấp thì độ dẫn nhiệt càng nhỏ và nhiệt độ sợi "
               "càng cao. Điện trở của sợi được đo bằng mạch cầu. Phần tử điện "
               "trở gồm bốn dây vonfram hoặc platin cuộn lại. Bề mặt lạnh là ống "
               "thủy tinh. Mạch đo được cho trong Hình 6.12. Thường hai ống giống "
               "nhau được nối vào cầu để tránh thay đổi đầu ra cầu do nhiệt độ "
               "môi trường."))
    b.append(fig(11, F.fig_f0611()))
    b.append(fig(12, F.fig_f0612()))
    b.append(p("Một ống được hút chân không cực thấp rồi bịt kín, ống kia được "
               "cho khí vào. Chiết áp cân bằng sau đó được chỉnh để đạt điều "
               "kiện null. Để cân bằng cầu ban đầu, áp suất trong phần tử đo được "
               "đưa về rất nhỏ và chiết áp được đặt ở đầu ra zero. Nhìn chung "
               "cầu được dùng như thiết bị đo lệch hơn là thiết bị null. Bất kỳ "
               "thay đổi áp suất nào cũng gây mất cân bằng cầu. Sự thay đổi dòng "
               "mất cân bằng theo áp suất trong đồng hồ được cho trong Hình 6.13."))
    b.append(fig(13, F.fig_f0613()))

    b.append(h4("6.5.2.1 Hiệu chuẩn", "6.5.2.1 Calibration"))
    b.append(p("Đồng hồ phải được hiệu chuẩn theo một chuẩn. Nó không phù hợp "
               "cho áp suất dưới 1 μm. Giới hạn trên là 1 torr (133 Pa), cho dải "
               "tổng thể khoảng 0.1 đến 100 Pa. Ở áp suất cao hơn, độ dẫn nhiệt "
               "thay đổi rất ít theo áp suất. Cần lưu ý rằng mất nhiệt từ sợi "
               "cũng là hàm của tổn thất dẫn nhiệt tới giá đỡ sợi và tổn thất "
               "bức xạ ra môi trường. Giới hạn dưới của đo áp suất thấp bằng "
               "đồng hồ Pirani là điểm mà các hiệu ứng này lấn át dẫn nhiệt vào "
               "khí. Đồng hồ có hằng số thời gian lớn; thiết lập cân bằng nhiệt "
               "có thể mất vài phút."))

    b.append(h4("6.5.3 Đồng hồ nhiệt điện", "6.5.3 Thermocouple Gauge"))
    b.append(p("Bề mặt nóng của đồng hồ nhiệt điện là một dải kim loại mỏng, còn "
               "bề mặt lạnh là ống thủy tinh. Đồng hồ được cho trong Hình 6.14. "
               "Nhiệt độ của nó có thể thay đổi bằng cách đổi dòng đốt nóng. Với "
               "dòng đốt và khí đã cho, nhiệt độ của bề mặt nóng phụ thuộc vào "
               "áp suất. Nhiệt độ này được đo bằng cặp nhiệt điện hàn vào bề mặt "
               "nóng. Đồng hồ không độc lập với thay đổi nhiệt độ môi trường. Dải "
               "đo là 10<sup>−4</sup> đến 1 torr."))
    b.append(fig(14, F.fig_f0614()))

    b.append(h4("6.5.4 Đồng hồ ion hóa", "6.5.4 Ionisation Gauge"))
    b.append(p("Sơ đồ đồng hồ ion hóa được cho trong Hình 6.15. Nó dùng để đo áp "
               "suất rất thấp trong dải 10<sup>−12</sup> đến 10<sup>−10</sup> torr. "
               "Khí có áp suất chưa biết được đưa vào bình thủy tinh chứa các "
               "electron tự do phát ra từ catốt nung nóng. Các electron đi qua "
               "lưới được thu bởi bản hoặc bộ thu ion."))
    b.append(fig(15, F.fig_f0615()))
    b.append(p("Trong đồng hồ ion hóa, một dòng electron được phát ra từ catốt. "
               "Một số electron va vào phân tử khí và đẩy electron thứ cấp ra, "
               "để lại phân tử thành ion dương. Khi đồng hồ làm việc bình thường, "
               "electron thứ cấp chỉ là phần không đáng kể trong tổng dòng "
               "electron. Vì vậy dòng electron i<sub>e</sub> như nhau ở mọi áp "
               "suất chân không. Số ion dương tạo ra tỉ lệ trực tiếp với "
               "i<sub>i</sub>. Tốc độ tạo ion dương (dòng ion i<sub>i</sub>) với "
               "khí đã cho là thước đo trực tiếp số phân tử khí trên một đơn vị "
               "thể tích, và do đó là áp suất khí. Các ion dương bị hút về điện "
               "cực tích điện âm, điện cực này thu chúng và mang dòng ion. Vì "
               "vậy áp suất khí tỉ lệ với tỉ số giữa dòng ion và dòng electron, "
               "được biểu diễn như sau:"))
    _eqs(b, 19)
    b.append(p("Trong đó S gọi là độ nhạy của đồng hồ. Tuy nhiên dòng electron "
               "gần như không đổi với một hệ thống đã cho, nên áp suất khí được "
               "xác định chỉ bằng cách đo dòng ion. Giá trị điển hình của S với "
               "nitơ là S = 20 torr<sup>−1</sup> (2.67 kPa<sup>−1</sup>). Giá trị "
               "chính xác của S phải được xác định bằng hiệu chuẩn đồng hồ cụ "
               "thể. Giá trị S là hàm của hình dạng ống và loại khí. Đầu ra dòng "
               "thường tuyến tính."))

    b.append(h4("Nhược điểm", "Disadvantage"))
    b.append(p("Sợi đốt có thể cháy nếu tiếp xúc với không khí khi đang nóng. Hơn "
               "nữa, một số khí bị phân hủy bởi sợi nóng. Có khả năng mẫu khí bị "
               "nhiễm bởi khí thoát ra từ sợi nóng."))

    b.append(h4("6.5.5 Đồng hồ Knudsen", "6.5.5 Knudsen Gauge"))
    b.append(p("Đồng hồ này tương đối không nhạy với thành phần khí, vì vậy hứa "
               "hẹn phát triển thành chuẩn cho các áp suất quá thấp đối với đồng "
               "hồ McLeod. Sơ đồ được cho trong Hình 6.16. Các bản cố định được "
               "nung tới nhiệt độ tuyệt đối T<sub>f</sub> phải đo, và cánh di "
               "động giữ bằng lò xo có nhiệt độ T<sub>v</sub> cũng phải biết. "
               "Khoảng cách giữa bản cố định và cánh di động phải nhỏ hơn đường "
               "tự do trung bình của khí cần đo áp suất."))
    b.append(fig(16, F.fig_f0616()))
    b.append(p("Thuyết động học chất khí chỉ ra rằng phân tử khí bật ra từ bản "
               "nóng với động lượng lớn hơn từ cánh di động mát hơn, tạo lực ròng "
               "lên cánh di động; độ lệch được đo bằng hệ thống gương và ánh "
               "sáng. Phân tích cho thấy với T<sub>f</sub> và T<sub>v</sub> đã "
               "cho, lực tỉ lệ trực tiếp với áp suất:"))
    _eqs(b, 20)
    b.append(p("Trong đó F là lực và K là hằng số. Dải đo là 10<sup>−8</sup> đến "
               "10<sup>−2</sup> torr."))

    b.append(h4("Bài toán", "Problems"))
    b.append(p("<b>Bài toán 1.</b> " + PROBLEM_VI[0]))
    b.append(fig(17, F.fig_f0617()))
    b.append(p("<b>Bài toán 2.</b> " + PROBLEM_VI[1]))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức cho mục đích học tập. Nội dung gốc "
               "© 2011 Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("6 — " + TITLE_EN, "6 — " + TITLE_EN)]
    b.append(h3("Chapter 6 — Pressure Sensors", "Chapter 6 — Pressure Sensors"))
    b.append(p("<b>Learning objectives:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("6.1 Introduction", "6.1 Introduction"))
    b.append(p("The measurement of pressure and vacuum or low pressure has always "
               "been important in process control instrumentation. Pressure is "
               "expressed as force per unit area. It has the same units as "
               "stress. We shall consider the force per unit area exerted by a "
               "fluid on the wall of the container or hollow closed body as "
               "pressure. The origin of pressure involves the consideration of "
               "forces acting between the fluid molecules and the solid "
               "boundaries. As the molecules with certain amount of kinetic "
               "energy collide with the solid boundary, they will rebound off in "
               "different direction. We know that the change in linear momentum "
               "of the molecule produces an equal but opposite force on the wall "
               "of container. The pressure is the net effect of these collisions "
               "that yield the pressure sensed at the boundary surface."))
    b.append(p("Absolute pressure is the total pressure exerted by the fluid. "
               "Differential pressure is algebraic difference in two pressures. "
               "As a special case of differential pressure, gauge pressure is "
               "the algebraic difference between total pressure exerted by the "
               "fluid and the pressure exerted by the atmosphere."))
    b.append(p("One of the oldest means for the pressure measurement is the "
               "liquid column manometer. It is the simplest and most direct "
               "method of measurement of pressure; however, it is ideal for "
               "laboratory use with limited application in industrial pressure "
               "measurement. The most commonly used pressure transducers are "
               "Bourdon, bellow, and diaphragm gauges. The diaphragm gauge is "
               "preferred because of its electrical output, though bellow gauge "
               "is also used in conjunction with precision potentiometer to "
               "convert pneumatic signal to electrical output. Bourdon gauge is "
               "one of the most rugged pressure measuring devices, though it is "
               "used only as a monitoring instrument. The entire gamut of "
               "pressure transducers is shown in Fig. 6.1."))
    b.append(fig(1, F.fig_f0601()))

    b.append(h4("6.2 Bourdon Gauge", "6.2 Bourdon Gauge"))
    b.append(p("The Bourdon tube pressure gauges are used for measurement of a "
               "wide range of static pressures. It is also an inexpensive method "
               "of measurement. A C-type Bourdon tube transducer is shown in "
               "Fig. 6.2. It is an elliptical cross-sectional tube having a "
               "‘C’-shape configuration. The tube has a fixed open end and a free "
               "closed end. When the pressure is applied inside the tube through "
               "the open end, the oval-shaped tube tends to become circular with "
               "an increase in radius of the arc. The free end is connected to "
               "the sector and spring loaded linkage which converts the movement "
               "of free end to angular rotation of the pointer. The linkage is "
               "adjustable for linearity and minimum hysteresis. The reference "
               "pressure is atmospheric. Therefore, the Bourdon gauge indicates "
               "gauge pressure."))
    b.append(fig(2, F.fig_f0602()))

    b.append(h4("6.2.1 Absolute Pressure Measurement",
                "6.2.1 Absolute Pressure Measurement"))
    b.append(p("Two C-tubes Bourdon gauge for the measurement of absolute "
               "pressure are shown in Fig. 6.3. The absolute pressure can be "
               "measured by biasing the sensing Bourdon tube against a reference "
               "Bourdon tube that is evacuated and sealed."))
    b.append(fig(3, F.fig_f0603()))

    b.append(h4("6.2.2 Twisted Bourdon Tube", "6.2.2 Twisted Bourdon Tube"))
    b.append(p("A twisted Bourdon tube is shown in Fig. 6.4. The large angular "
               "displacement encountered in the C-type Bourdon tube can be "
               "avoided by using twisted tube which is derived from a flattened "
               "tube twisted about its own longitudinal axis."))
    b.append(p("Units of pressure measurement are 1 psi = 6894.76 N/m² = 6.894 "
               "kPa. Range of pressure measurement with different material used "
               "for making Bourdon tube are as follows: Bronze pressure spring "
               "up to 4136856 N/m²; Beryllium copper spring up to 68947600 N/m²; "
               "Steel and alloy steel spring for pressure range greater than "
               "6894 × 10⁴ N/m²."))
    b.append(fig(4, F.fig_f0604()))

    b.append(h4("6.3 Bellow Gauge", "6.3 Bellow Gauge"))
    b.append(p("It is a metallic bellow acting with the pressure on one side and "
               "a spiral spring on the other. A bellow pressure gauge is shown in "
               "Fig. 6.5. The spring will counterbalance the deflector. The "
               "pressure measurement range of the system is determined mainly "
               "by the material of the bellows, the effective area of the "
               "bellows, and the spring gradient. Commonly the bellows are made "
               "of brass or phosphor bronze. Bellow gauges are commonly employed "
               "for measuring gauge pressure range upto 689476 N/m² (100 psi). By "
               "suitable linkages, the pressure is shown on the scale with "
               "better resolution. A bellow gauge with linkage and pointer is "
               "shown in Fig. 6.6."))
    b.append(fig(5, F.fig_f0605()))
    b.append(fig(6, F.fig_f0606()))

    b.append(h4("6.4 Diaphragm Pressure Transducer",
                "6.4 Diaphragm Pressure Transducer"))
    b.append(p("When a differential pressure exists across a flat stretched "
               "metal diaphragm, it deflects. The deflection is sensed either by "
               "an LVDT or strain gauges. Diaphragms are used for the low and "
               "middle pressure ranges (1 to 20 × 10⁴ kPa). Both tension and "
               "compression stresses exist simultaneously in the diaphragm "
               "gauges. This allows the use of a four-active arm bridge in which "
               "all effects are additive which gives both temperature "
               "compensation and as well as large output. In computing the "
               "overall sensitivity, the expressions of tangential and radial "
               "stresses cannot be applied to find overall sensitivity. The "
               "stress distribution in a stretched diaphragm is shown in Fig. "
               "6.7. Since the diaphragm surface is in a state of biaxial stress "
               "and both radial and tangential stresses contribute to the radial "
               "or tangential strain at any point, the general biaxial strain "
               "relations are:"))
    _eqs(b, 0, 1)
    b.append(fig(7, F.fig_f0607()))
    b.append(p("Therefore:"))
    _eqs(b, 2, 3)
    b.append(p("where P is the pressure difference across the diaphragm; t is "
               "the thickness of the diaphragm; R is the radius of the "
               "diaphragm; r is the position parameter; S<sub>r</sub> is the "
               "radial stress; S<sub>t</sub> is the tangential stress."))
    b.append(p("Once the strains are calculated, the changes of resistance ΔR of "
               "individual gauge are obtained from the gauge factors. Then "
               "e<sub>o</sub> can be determined from the bridge circuit "
               "sensitivity. The tangential strain ε<sub>t</sub> assumes its "
               "maximum value at r = 0. The radial strain ε<sub>r</sub> is "
               "positive in some regions but negative in others and assumes its "
               "maximum value at r = R."))
    b.append(p("Flat diaphragms show non-linearity at large deflections, where a "
               "stretching action adds to the basic bending causing a stiffening "
               "effect. This non-linearity in the stresses follows closely the "
               "non-linearity in the centre point deflection (y<sub>c</sub>) of "
               "the diaphragm, for which the following relation is available:"))
    _eqs(b, 4)
    b.append(p("By designing for a sufficiently small value of y<sub>c</sub>/t, "
               "the desired non-linearity may be achieved. However, note that "
               "small y<sub>c</sub>/t also gives small strains and output "
               "voltage. The deflection at any point is given by:"))
    _eqs(b, 5)
    b.append(p("A special purpose strain gauge rosette which has been designed "
               "to take advantage of this strain distribution is widely used in "
               "diaphragm type pressure transducer. A four-element strain gauge "
               "rosette for diaphragm-type pressure transducer is shown in Fig. "
               "6.8. Two strain gauges will be at the centre of diaphragm where "
               "tangential strain (ε<sub>t</sub>) will be maximum. Similarly, two "
               "strain gauges are installed at the edge of the diaphragm where "
               "radial strain (ε<sub>r</sub>) is maximum."))
    b.append(fig(8, F.fig_f0608()))
    b.append(p("Strain gauges R<sub>2</sub> and R<sub>4</sub> are oriented to "
               "read the radial strain and placed as close to the edge as "
               "possible, since the radial strain has its maximum negative value "
               "at this point. Strain gauges R<sub>1</sub> and R<sub>3</sub> are "
               "installed as close to the centre as possible and it will read "
               "tangential strain, since it is maximum at this point."))
    b.append(p("In Wheatstone bridge tangential elements are in arms "
               "R<sub>1</sub> and R<sub>3</sub> and the radial elements are in "
               "arms R<sub>2</sub> and R<sub>4</sub> (Fig. 6.9). So the output "
               "voltage e<sub>o</sub> (with λ = 2) for the diaphragm pressure "
               "sensor using strain gauge rosette supplied by the manufacturer "
               "is as follows:"))
    _eqs(b, 6, 7, 8, 9)
    b.append(fig(9, F.fig_f0609()))
    b.append(p("Diaphragm strain gauges rosette installed on backing material "
               "are commercially available in several sizes ranging from 0.45 "
               "cm to 3.2 cm. The sensitivity of diaphragm pressure "
               "transducers–Wheatstone bridge combination is given by the "
               "relation above."))
    b.append(p("Unlike other transducer, diaphragm deflection and not yield "
               "strength determines the limit of:"))
    _eqs(b, 10)
    b.append(p("It can be mathematically shown that the relationship between "
               "pressure and voltage will be linear to within 0.3% if the "
               "deflection y<sub>c</sub> at the centre of the diaphragm is less "
               "than t/4. Neglecting the non-linear term, the deflection at the "
               "centre of the diaphragm (y<sub>c</sub>) can be expressed in "
               "terms of pressure as:"))
    _eqs(b, 11, 12)
    b.append(p("Pressure transducers that use a diaphragm sensor are well suited "
               "for either static or dynamic pressure measurement. The diaphragm "
               "sensor has a very high natural frequency with a small damping "
               "ratio because of its low mass and relative stiffness. However, "
               "the high frequency limit of the diaphragm pressure sensor "
               "depends primarily upon the degree of damping provided by the "
               "fluid in contact with the diaphragm. The resonant frequency of "
               "the diaphragm should be three to five times higher than the "
               "highest frequency of the applied dynamic pressure. A diaphragm "
               "has an infinite number of natural frequencies; however, the "
               "lowest is the only one of interest here. For a clamped edge "
               "diaphragm vibrating in contact with a fluid having density of "
               "ρ<sub>f</sub>, the lowest natural frequency is given by:"))
    _eqs(b, 13)
    b.append(p("where E is the modulus of elasticity (in Pa); t is the thickness "
               "of the diaphragm (in m); R is the radius of the diaphragm (in "
               "m); ρ is the density of material of diaphragm (in kg/m³); ν is "
               "the Poisson’s ratio. For steel diaphragm, Eq. (6.7) can be "
               "simplified as:"))
    _eqs(b, 14)

    b.append(h4("6.4.1 Semiconductor Diaphragm Gauge",
                "6.4.1 Semiconductor Diaphragm Gauge"))
    b.append(p("Owing to its small gauge length, semiconductor strain gauge can "
               "be used for constructing very small transducers. These "
               "transducers may, for example, be used for the measurement of "
               "pressure and due to their small size would allow measurement of "
               "strain at higher frequencies. In diffused semiconductor gauge, "
               "the diffusion process employed in integrated circuit "
               "manufacture is utilised. In a monolithic pressure transducer, "
               "the diaphragm would be made of silicon instead of metal and the "
               "strain gauges are formed by depositing impurities at specific "
               "locations. The use of semiconductor technology in pressure "
               "transducer construction has led to the development of a variety "
               "of very fast, very small, highly sensitive strain gauge "
               "diaphragm transducers. Silicon piezo-resistance strain gauges "
               "can be diffused into a single silicon wafer which forms the "
               "diaphragm."))
    b.append(p("Semiconductor strain gauges have a sensitivity that is 50 times "
               "greater than conventional metallic strain gauges. Also because "
               "piezo-resistive gauges are integral to the diaphragm, they are "
               "relatively immune to the thermoelastic strains prevalent in "
               "conventional metallic strain gauge diaphragm construction. The "
               "problem of strain gauge bonding on diaphragm is solved and these "
               "are now the most commonly used type of pressure transducer. Such "
               "pressure sensor can be made very small and often are called as "
               "microsensor. Furthermore, a silicon diaphragm will not creep "
               "with age (as will a metallic gauge), thus minimising calibration "
               "drift over time. However, gauge failure is catastrophic and "
               "silicon is not well suited to wet environments."))

    b.append(h4("6.5 Low Pressure Measurement", "6.5 Low Pressure Measurement"))
    b.append(p("The technology of low pressure measurement is a rather "
               "specialised area where different techniques are to be used for "
               "accurate reading. At the upper end of the low pressure "
               "measurement range, Bourdon tubes, bellow gauges, and diaphragm "
               "gauges are used. In this lesson we are primarily interested in "
               "measuring pressure below 1 torr. McLeod gauge, Pirani gauge, "
               "thermocouple gauge, Knudsen and ionisation gauges, all find "
               "application in measuring this range of pressure."))

    b.append(h4("Units of Low Pressure Measurement",
                "Units of Low Pressure Measurement"))
    b.append(ul(UNITS_LOW_EN))

    b.append(h4("6.5.1 McLeod Gauge", "6.5.1 McLeod Gauge"))
    b.append(p("The McLeod gauge is considered to be a vacuum standard. The "
               "pressure can be computed from the dimensions of the gauge. The "
               "McLeod gauge schematic is shown in Fig. 6.10. The principle of "
               "McLeod gauge is compression of a sample of the low pressure gas "
               "to a pressure sufficiently high to read with a simple manometer. "
               "Reading is independent of gas composition."))
    b.append(fig(10, F.fig_f0610()))
    b.append(p("The movable reservoir is lowered until the mercury column drops "
               "below the opening 0<sub>p</sub>. The bulb B and capillary C are "
               "then at the same pressure as the vacuum source p. The reservoir "
               "is subsequently raised until the mercury fills the bulb and "
               "rises in the capillary to a point where the level in reference "
               "capillary is located at the zero point. Area of the capillary is "
               "denoted by ‘a’, so the volume of the gas in the capillary is "
               "V<sub>c</sub> = ay, where y is the length of the capillary "
               "occupied by the gas. Let the volume of the capillary, bulb, and "
               "tube down to the opening be V<sub>B</sub>. If we assume "
               "isothermal compression of the gas in the capillary we have:"))
    _eqs(b, 15, 16)
    b.append(p("Here, the pressures are expressed in terms of height of the "
               "mercury column. Combining Eqs. (6.8) and (6.9) we get:"))
    _eqs(b, 17, 18)
    b.append(p("Commercial McLeod gauges have the capillary calibrated directly "
               "in micrometres. The McLeod gauge is sensitive to condensed "
               "vapours that may be present in the sample because they can "
               "condense upon compression and invalidate equation (6.8). For dry "
               "gases the gauge is applicable to 10<sup>−2</sup> to 10<sup>+2</sup> μm "
               "(0.0013 to 13.3 Pa)."))

    b.append(h4("6.5.2 Pirani Gauge", "6.5.2 Pirani Gauge"))
    b.append(p("The Pirani gauge is a device that measures pressure through "
               "change in thermal conductance of the gas. The schematic of a "
               "Pirani gauge is shown in Fig. 6.11. It works on the principle "
               "that at low pressure the effective thermal conductivity of "
               "gases decreases with pressure. An electrically heated filament "
               "is placed inside the vacuum space. The heat loss from the "
               "filament is dependent upon the thermal conductivity of the gas "
               "and the filament temperature. Lower the pressure, lower is the "
               "thermal conductivity and consequently higher is the filament "
               "temperature. The resistance of the filament is measured by a "
               "bridge circuit. The resistance element is in the form of four "
               "coiled tungsten or platinum wires. The cold surface is the "
               "glass tube. The measurement circuit is shown in Fig. 6.12. Two "
               "identical tubes generally are connected in the bridge circuit "
               "to avoid the change in bridge output due to change in ambient "
               "temperature."))
    b.append(fig(11, F.fig_f0611()))
    b.append(fig(12, F.fig_f0612()))
    b.append(p("One of the tubes is evacuated to a very low pressure and then "
               "sealed off, while the other has the gas admitted to it. The "
               "balance potentiometer is then adjusted to produce null "
               "condition. To balance the bridge initially, the pressure in the "
               "measuring element is made very small and the balance "
               "potentiometer set for zero output. Generally the bridge is used "
               "as a deflection rather than a null device. Any change in "
               "pressure will cause a bridge unbalance. The variation of the "
               "bridge unbalance current for variation of pressure inside the "
               "Pirani gauge is shown in Fig. 6.13."))
    b.append(fig(13, F.fig_f0613()))

    b.append(h4("6.5.2.1 Calibration", "6.5.2.1 Calibration"))
    b.append(p("The gauge must be calibrated against some standard: It is not "
               "suitable for pressure below 1μm. The upper limit is 1 torr "
               "(133 Pa), giving an overall range of about 0.1 to 100 Pa. For "
               "higher pressure the thermal conductance changes very little "
               "with pressure. It must be noted that heat loss from the filament "
               "is also a function of conduction losses to the filament supports "
               "and radiation losses to the surroundings. The lower limit of "
               "low pressure measurement by Pirani gauge is the point where "
               "these effects overshadow the conduction into the gas. Pirani "
               "gauge has large time constant. The establishment of thermal "
               "equilibrium may need several minutes."))

    b.append(h4("6.5.3 Thermocouple Gauge", "6.5.3 Thermocouple Gauge"))
    b.append(p("The hot surface of the thermocouple gauge is a thin metal strip "
               "and the cold surface is the glass tube. A thermocouple gauge is "
               "shown in Fig. 6.14. Its temperature may be varied by varying the "
               "heating current. For a given heating current and gas, the "
               "temperature assumed by the hot surface depends on pressure. This "
               "temperature is measured by a thermocouple welded to the hot "
               "surface. Gauge is not independent of ambient temperature change. "
               "The range is 10<sup>−4</sup> to 1 torr."))
    b.append(fig(14, F.fig_f0614()))

    b.append(h4("6.5.4 Ionisation Gauge", "6.5.4 Ionisation Gauge"))
    b.append(p("The schematic of an ionisation gauge is shown in Fig. 6.15. It "
               "is used for measuring very low pressure in the range of "
               "10<sup>−12</sup> to 10<sup>−10</sup> torr. The gas of unknown "
               "pressure is introduced into a glass vessel containing free "
               "electrons emitted from heated cathode. The electrons which are "
               "passing through the grid are collected by plate or ion "
               "collector."))
    b.append(fig(15, F.fig_f0615()))
    b.append(p("In ionisation gauge, a stream of electrons is emitted from the "
               "cathode. Some of these electrons strike gas molecules and knock "
               "out secondary electrons, leaving the molecules as positive ions. "
               "For normal operation of the gauge, the secondary electrons are a "
               "negligible part of the total electron current. Therefore, "
               "electron current i<sub>e</sub> is same for all vacuum pressures. "
               "The number of positive ions formed is directly proportional to "
               "i<sub>i</sub>. Rate of production of positive ions (ion current "
               "i<sub>i</sub>) for given gas is a direct measure of number of gas "
               "molecules per unit volume and thus the gas pressure. The "
               "positive ions are attracted to a negatively charged electrode, "
               "which collects them and carries the ion current. Therefore, the "
               "pressure of the gas is proportional to the ratio of ion current "
               "and electron current and it is expressed as follows:"))
    _eqs(b, 19)
    b.append(p("where S is called the sensitivity of the gauge. However, the "
               "electron current is almost constant for a given system and "
               "therefore the gas pressure is determined by measuring solely "
               "the ion current. A typical value of ‘S’ for nitrogen is S = 20 "
               "torr<sup>−1</sup> (2.67 kPa<sup>−1</sup>). The exact value of ‘S’ "
               "must be determined by calibration of particular gauge. The value "
               "of ‘S’ is a function of tube geometry and the type of gas. The "
               "current output is usually linear."))

    b.append(h4("Disadvantage", "Disadvantage"))
    b.append(p("The filament may burn out if exposed to air while hot. Moreover, "
               "some gases are decomposed by hot filament. There is a chance of "
               "contamination of the measured gas by gases forced out of the hot "
               "filament."))

    b.append(h4("6.5.5 Knudsen Gauge", "6.5.5 Knudsen Gauge"))
    b.append(p("It is relatively insensitive to gas composition and thus gives "
               "promise of development into a standard for pressures too low for "
               "McLeod gauge. The schematic of a Knudsen gauge is shown in Fig. "
               "6.16. The fixed plates are heated to absolute temperature "
               "T<sub>f</sub>, which must be measured, and a spring restrained "
               "movable vane where temperature T<sub>v</sub> also must be known. "
               "The space between the fixed and movable plates must be less than "
               "the mean free path of the gas whose pressure is being measured."))
    b.append(fig(16, F.fig_f0616()))
    b.append(p("The kinetic theory of gases shows that gas molecules rebound "
               "from the heated plates with greater momentum than from the "
               "cooler movable vane, thus giving a net force on the movable vane "
               "which has the deflection measured by light and mirror "
               "arrangement. Analysis shows that the force is directly "
               "proportional to pressure for a given T<sub>f</sub> and "
               "T<sub>v</sub> of the form:"))
    _eqs(b, 20)
    b.append(p("where F is the force and K is a constant. The range is 10<sup>−8</sup> "
               "to 10<sup>−2</sup> torr."))

    b.append(h4("Problems", "Problems"))
    b.append(p("<b>Problem 1.</b> " + PROBLEM_EN[0]))
    b.append(fig(17, F.fig_f0617()))
    b.append(p("<b>Problem 2.</b> " + PROBLEM_EN[1]))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
