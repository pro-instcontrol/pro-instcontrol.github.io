# -*- coding: utf-8 -*-
"""FII Unit 4 — Temperature Sensors, bilingual EN/VI prose."""
from fii_common import (h2, h3, h4, p, ul, ol, eq, note, table, fig)

import fiifig04 as F

PAGES_SRC = 22
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Temperature Sensors"
TITLE_VI = "Cảm biến Nhiệt độ"

HI_EN = [
    "Thermistor and its application as temperature measuring device.",
    "Other application of thermistors.",
    "Thermocouple and lead wires.",
    "Its range and sensitivity.",
    "Cold junction compensation.",
    "Semiconductor temperature sensor.",
    "Details of Platinum RTD.",
    "Its signal conditioning circuits.",
    "Its construction.",
]
HI_VI = [
    "Cảm biến nhiệt độ và ứng dụng của nó như thiết bị đo nhiệt độ.",
    "Ứng dụng khác của cảm biến nhiệt độ.",
    "Cặp nhiệt điện và dây dẫn nối.",
    "Phạm vi đo và độ nhạy của nó.",
    "Bù mối nối lạnh.",
    "Cảm biến nhiệt độ bán dẫn.",
    "Chi tiết về RTD Platinum.",
    "Mạch điều hòa tín hiệu của nó.",
    "Cấu tạo của nó.",
]

# 50 displayed equation lines, transcribed from the page images.
EQ = [
    "R = R<sub>0</sub> e<sup>β[(1/T) − (1/T<sub>0</sub>)]</sup>",
    "S = (ΔR/R)/ΔT = −β/T²",
    "S = −0.045/K",
    "e<sub>ab</sub> = [R<sub>T</sub>/(R<sub>T</sub> + R<sub>2</sub>)] E<sub>ex</sub>",
    "e<sub>ad</sub> = [R<sub>4</sub>/(R<sub>3</sub> + R<sub>4</sub>)] E<sub>ex</sub>",
    "e<sub>o</sub> = e<sub>bd</sub> = e<sub>ab</sub> − e<sub>ad</sub> = "
    "[R<sub>T</sub>/(R<sub>T</sub> + R<sub>2</sub>) − R<sub>4</sub>/(R<sub>3</sub> + R<sub>4</sub>)] E<sub>ex</sub>",
    "e<sub>o</sub> = [(R<sub>T</sub> + ΔR<sub>T</sub>)/(R<sub>T</sub> + ΔR<sub>T</sub> + R<sub>2</sub>) "
    "− R<sub>4</sub>/(R<sub>3</sub> + R<sub>4</sub>)] E<sub>ex</sub>",
    "= [(R<sub>T</sub>R<sub>3</sub> + ΔR<sub>T</sub>R<sub>3</sub> + R<sub>T</sub>R<sub>4</sub> "
    "+ R<sub>4</sub>ΔR<sub>T</sub> − R<sub>4</sub>R<sub>T</sub> − R<sub>4</sub>ΔR<sub>T</sub> "
    "− R<sub>2</sub>R<sub>4</sub>)/((R<sub>T</sub> + ΔR<sub>T</sub> + R<sub>2</sub>)(R<sub>3</sub> + R<sub>4</sub>))] E<sub>ex</sub>",
    "e<sub>o</sub>/E<sub>ex</sub> = ΔR<sub>T</sub>R<sub>3</sub>/"
    "[(R<sub>T</sub> + ΔR<sub>T</sub> + R<sub>2</sub>)(R<sub>3</sub> + R<sub>4</sub>)]  (4.1)",
    "e<sub>o</sub>/E<sub>ex</sub> = (ΔR<sub>T</sub>/R<sub>T</sub>)/"
    "[(1 + ΔR<sub>T</sub>/R<sub>T</sub> + R<sub>2</sub>/R<sub>T</sub>)(1 + R<sub>T</sub>/R<sub>2</sub>)]",
    "= (ΔR<sub>T</sub>/R<sub>T</sub>)/(2 + R<sub>T</sub>/R<sub>2</sub> + R<sub>2</sub>/R<sub>T</sub> "
    "+ ΔR<sub>T</sub>/R<sub>T</sub> + ΔR<sub>T</sub>/R<sub>2</sub>)  (4.2)",
    "= (ΔR<sub>T</sub>/R<sub>T</sub>)/(2 + R<sub>T</sub>/R<sub>2</sub> + R<sub>2</sub>/R<sub>T</sub> "
    "+ ΔR<sub>T</sub>/R<sub>T</sub> + ΔR<sub>T</sub>/R<sub>2</sub>)",
    "= (ΔR<sub>T</sub>/R<sub>T</sub>)/(2 + 1 + 1 + 2(ΔR<sub>T</sub>/R<sub>T</sub>))",
    "= (ΔR<sub>T</sub>/R<sub>T</sub>)/(4 + 2(ΔR<sub>T</sub>/R<sub>T</sub>))",
    "4 e<sub>o</sub>/E<sub>ex</sub> + 2(ΔR<sub>T</sub>/R<sub>T</sub>) e<sub>o</sub>/E<sub>ex</sub> = ΔR<sub>T</sub>/R<sub>T</sub>",
    "(ΔR<sub>T</sub>/R<sub>T</sub>)(1 − 2 e<sub>o</sub>/E<sub>ex</sub>) = 4 e<sub>o</sub>/E<sub>ex</sub>",
    "ΔR<sub>T</sub>/R<sub>T</sub> = (4 e<sub>o</sub>/E<sub>ex</sub>)/(1 − 2 e<sub>o</sub>/E<sub>ex</sub>)  (4.3)",
    "R′<sub>T</sub> = R<sub>T</sub> + ΔR<sub>T</sub>",
    "R′<sub>T</sub> = R<sub>T</sub>(1 + ΔR<sub>T</sub>/R<sub>T</sub>)  (4.4)",
    "R′<sub>T</sub> = R<sub>T</sub>[(1 + 2 e<sub>o</sub>/E<sub>ex</sub>)/(1 − 2 e<sub>o</sub>/E<sub>ex</sub>)]  (4.5)",
    "R′<sub>T</sub> = R<sub>T</sub>[(1 − 2 e<sub>o</sub>/E<sub>ex</sub>)/(1 + 2 e<sub>o</sub>/E<sub>ex</sub>)]",
    "I = √(P/R<sub>T</sub>) = 316 μA",
    "e = a<sub>1</sub>t + a<sub>2</sub>t² + a<sub>3</sub>t³ + ⋯",
    "V<sub>T</sub> = V<sub>BE1</sub> − V<sub>BE2</sub>",
    "= (kT/q) ln(I<sub>1</sub>/I<sub>2</sub>) = (k/q)(ln 8) T",
    "= (179 × 10<sup>−6</sup> T) V",
    "e<sub>o</sub> = V<sub>T</sub> − V<sub>A</sub> + (52.3 I<sub>A</sub> + 2.5)/"
    "(1 + 52.3/R) − 2.5",
    "≅ V<sub>T</sub>",
    "R<sub>t</sub> = R<sub>0</sub>(1 + αt + βt² + γt³ + ⋯)  (4.6)",
    "R<sub>t</sub> ≈ R<sub>0</sub>(1 + αt + βt²)  (4.7)",
    "α = 3.94 × 10<sup>−3</sup>/°C",
    "β = −5.8 × 10<sup>−7</sup>/(°C)²",
    "R<sub>t</sub> = R<sub>0</sub>(1 + k t<sub>pt</sub>)  (4.8)",
    "t<sub>pt</sub> = [(R<sub>t</sub> − R<sub>0</sub>)/(R<sub>100</sub> − R<sub>0</sub>)] × 100  (4.9)",
    "t − t<sub>pt</sub> = δ{(t/100)² − t/100}  (4.10)",
    "t − t<sub>pt</sub> = t − [(αt + βt²)/((100)α + (100)²β)] × 100",
    "= −[β(100)²/(α + 100β)] [(t/100)² − t/100]",
    "δ = −β(100)²/(α + 100β)",
    "R<sub>t</sub> = (R<sub>2</sub>/R<sub>1</sub>) R<sub>3</sub>",
    "ΔT = P/P<sub>d</sub>",
    "I<sub>4</sub>R<sub>4</sub> = I<sub>2</sub>[R<sub>2</sub> + (1 − f)R<sub>3</sub>]  (4.11)",
    "I<sub>4</sub>R<sub>t</sub> = I<sub>2</sub>(R<sub>1</sub> + fR<sub>3</sub>)  (4.12)",
    "R<sub>t</sub> = R<sub>4</sub>[(R<sub>1</sub>/R<sub>3</sub>) + f]/[(R<sub>2</sub>/R<sub>3</sub>) + 1 − f]",
    "I<sub>4</sub>(R<sub>4</sub> + R<sub>L</sub>) = I<sub>2</sub>[R<sub>2</sub> + R<sub>3</sub>(1 − f)]  (4.13)",
    "I<sub>4</sub>(R<sub>t</sub> + R<sub>L</sub>) = I<sub>2</sub>(R<sub>1</sub> + fR<sub>3</sub>)  (4.14)",
    "(R<sub>t</sub> + R<sub>L</sub>)/(R<sub>4</sub> + R<sub>L</sub>) = "
    "[(R<sub>1</sub>/R<sub>3</sub>) + f]/[(R<sub>2</sub>/R<sub>3</sub>) + 1 − f]",
    "R<sub>t</sub> = R<sub>4</sub>",
    "R<sub>P1a</sub> + R<sub>2</sub> = R<sub>t</sub> + R<sub>1</sub>  (4.15)",
    "R<sub>P1b</sub> + R<sub>1</sub> = R<sub>t</sub> + R<sub>2</sub>  (4.16)",
    "R<sub>t</sub> = (R<sub>P1a</sub> + R<sub>P1b</sub>)/2",
]

T41_HEADER = ("Type", "K", "T", "J", "S", "B", "R", "E")
T41_ROWS = [
    ["Positive", "Chromel", "Copper", "Iron", "Platinum/10% Rhodium",
     "Platinum/30% Rhodium", "Platinum/13% Rhodium", "Chromel"],
    ["Negative", "Alumel", "Constantan", "Constantan", "Platinum",
     "Platinum", "Platinum", "Constantan"],
    ["Can be represented by", "Eighth-degree polynomial", "Eighth-degree polynomial",
     "Seventh-degree polynomial", "Second/third-degree polynomial",
     "Eighth-degree polynomial", "Second/third-degree polynomial",
     "Ninth-degree polynomial"],
    ["Application",
     "–200°C to 1300°C. The main application, however, is from 700°C to 1200°C in reducing atmosphere.",
     "–200°C to 350°C. Beyond this temperature oxidation of copper will occur.",
     "–150°C to 1000°C. It is usable in oxidising atmospheres to about 760°C and reducing atmosphere to 1000°C.",
     "0°C to 1538°C. Main features are its chemical inertness and stability at high temperatures in oxidising atmospheres. Reducing atmosphere causes rapid deterioration at high temperatures",
     "38°C to 1800°C", "0°C to 1593°C", "0°C to 982°C"],
    ["Voltage swing over range (mV)", "56.0", "26.0 for –184°C to 400°C",
     "50.0 for –184°C to 760°C", "16.0", "13.6", "18.7", "75; Highest sensitivity"],
    ["Lead wires (+)", "Iron", "Copper", "Copper", "Iron",
     "Copper–Nickel alloy", "Copper–Nickel alloy", "Iron"],
    ["Lead wires (−)", "Copper–Nickel alloy", "Constantan", "Constantan",
     "Constantan", "Copper–Nickel alloy", "Copper–Nickel alloy", "Constantan"],
]
T42_HEADER = ("Type", "Nominal values of R<sub>A</sub> for different thermocouples")
T42_ROWS = [["J", "52.3 Ω"], ["K", "41.2 Ω"], ["E", "61.4 Ω"],
            ["T", "40.2 Ω"], ["S, R", "5.76 Ω"]]
T43_HEADER = ("Material", "Maximum operating temperature (°C)")
T43_ROWS = [["Mild steel", "900°C"], ["Fused silica", "1000°C"],
            ["Recrystallised alumina", "1850°C"], ["Magnesia", "2400°C"],
            ["Thoria", "2600°C"]]
T44_HEADER = ("RTD", "Temperature range")
T44_ROWS = [
    ["Platinum", "–100°C to 650°C ⇒ good linearity and chemical inertness"],
    ["Nickel", "–180°C to 430°C"],
    ["Copper", "–200°C to 260°C"],
    ["Tungsten", "–270°C to 1100°C"],
]

PROBLEM_EN = [
    "Based on Fig. 4.18 answer the following questions: (a) Determine the sensitivity "
    "of the bridge for small x (&lt; 0.1). (b) Determine the linearity of the output "
    "voltage with respect to x when x is large. (c) What happens to the linearity and "
    "sensitivity when the circuit in Fig. 4.19 is used instead of using the Wheatstone "
    "bridge signal conditioning circuit? See Fig. 4.18 and Fig. 4.19.",
    "A resistance temperature detector (RTD) is required to measure temperature "
    "correctly in the temperature range of 75°C to 125°C with a resolution of 0.5°C. "
    "The output voltage of the measurement system varies from 0 to 5 V. Design a "
    "signal conditioning circuit for the same. Data given: α of RTD = 0.002/°C; "
    "Resistance of RTD = 350 Ω at 25°C; P<sub>D</sub> = 30 mW/°C.",
    "Find the temperature versus output voltage relation for a thermistor using the "
    "following linearisation techniques: (a) Using a resistance in parallel to a "
    "thermistor. (b) Using a thermistor in a Wheatstone bridge.",
    "K-type thermocouple is used to measure a certain temperature range. The signal "
    "conditioning circuit is kept at a distance from the place of measurement. Design "
    "a signal conditioning circuit taking into account the noise as well as the cold "
    "junction compensation. Use a thermistor for cold junction compensation.",
    "A simple potentiometer circuit as shown in Fig. 4.20 is used to measure the emf "
    "of an iron constantan thermocouple. A fixed voltage of 1.215 V is applied across "
    "points A and B. A current of 3 mA flows through the resistors. The range of "
    "temperature variation is from 150°C to 650°C. Find the values of R<sub>1</sub>, "
    "R<sub>2</sub> and R<sub>G</sub> for an ambient temperature of 25°C. Data given: "
    "emf at 25°C = 1.022 mV; emf at 150°C = 14.682 mV; emf at 650°C = 53.512 mV.",
]
PROBLEM_VI = [
    "Dựa vào Hình 4.18, hãy trả lời các câu hỏi sau: (a) Xác định độ nhạy của cầu "
    "với x nhỏ (&lt; 0.1). (b) Xác định tính tuyến tính của điện áp ra theo x khi x lớn. "
    "(c) Điều gì xảy ra với tính tuyến tính và độ nhạy khi dùng mạch trong Hình 4.19 "
    "thay cho mạch điều hòa tín hiệu cầu Wheatstone? Xem Hình 4.18 và Hình 4.19.",
    "Cần một đầu dò nhiệt độ điện trở (RTD) đo đúng trong khoảng 75°C đến 125°C với "
    "độ phân giải 0.5°C. Điện áp ra của hệ thống đo thay đổi từ 0 đến 5 V. Hãy thiết "
    "kế mạch điều hòa tín hiệu. Dữ liệu cho: α của RTD = 0.002/°C; điện trở RTD = "
    "350 Ω ở 25°C; P<sub>D</sub> = 30 mW/°C.",
    "Tìm quan hệ giữa nhiệt độ và điện áp ra của cảm biến nhiệt độ khi dùng các kỹ "
    "thuật tuyến tính hóa sau: (a) Dùng một điện trở mắc song song với cảm biến. "
    "(b) Dùng cảm biến trong cầu Wheatstone.",
    "Cặp nhiệt điện type K được dùng để đo một khoảng nhiệt độ nhất định. Mạch điều "
    "hòa tín hiệu được đặt xa nơi đo. Hãy thiết kế mạch điều hòa tín hiệu có xét đến "
    "nhiễu và bù mối nối lạnh. Dùng cảm biến nhiệt độ cho bù mối nối lạnh.",
    "Mạch chiết áp đơn giản như Hình 4.20 dùng để đo suất điện động của cặp nhiệt "
    "điện sắt–constantan. Điện áp cố định 1.215 V được đặt giữa hai điểm A và B. Dòng "
    "3 mA chạy qua các điện trở. Khoảng nhiệt độ là 150°C đến 650°C. Hãy tìm R<sub>1</sub>, "
    "R<sub>2</sub> và R<sub>G</sub> khi nhiệt độ môi trường 25°C. Dữ liệu cho: suất điện "
    "động ở 25°C = 1.022 mV; ở 150°C = 14.682 mV; ở 650°C = 53.512 mV.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "cảm biến nhiệt độ · hệ số nhiệt độ · cầu Wheatstone · cặp nhiệt điện · "
                "hiệu ứng Seebeck · hiệu ứng Peltier · hiệu ứng Thompson · mối nối lạnh · "
                "AD590 · thermopile · RTD · platinum · hệ số α · điểm giữa thang đo · "
                "phương pháp ba dây · cầu Mueller · tự gia nhiệt</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> thermistor · "
            "temperature coefficient · Wheatstone bridge · thermocouple · Seebeck "
            "effect · Peltier effect · Thompson effect · cold junction · AD590 · "
            "thermopile · RTD · platinum · alpha coefficient · fundamental interval · "
            "three-wire method · Mueller bridge · self-heating</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 59 là trang mở đầu chương mang số 4. Chương có 30 tiêu đề "
            "`h4`, 20 hình, 4 bảng, 50 dòng phương trình trình bày riêng và 5 bài "
            "toán. Giữ nguyên `application` số ít, `Platinum` viết hoa, các đại từ "
            "`Its`, `Thompson effect`, `AD580` trong Hình 4.9, `218 μA ≤ T ≤ 423 μA`, "
            "`38°C to 1800°C`, `75; Highest sensitivity`, mũi tên `⇒`, dấu `º` bị "
            "lỗi trong lớp văn bản đã sửa thành `°C`, và sự đảo dấu giữa Eq. (4.5) "
            "và kết quả mạch điện thế. Các dấu &amp; đều được thoát. Không có ký tự "
            "CJK, dấu &amp; trần, từ cấm tiếng Tây Ban Nha hay dấu tiếng Việt lọt "
            "vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.59 is the "
        "chapter opener carrying chapter number 4. The chapter has 30 `h4` headings, "
        "20 figures, 4 tables, 50 displayed equation lines and 5 problems. Keep the "
        "singular `application`, capital `Platinum`, the pronoun `Its`, `Thompson "
        "effect`, `AD580` in Fig. 4.9, `218 μA ≤ T ≤ 423 μA`, `38°C to 1800°C`, "
        "`75; Highest sensitivity`, the `⇒` arrow, the text-layer `ºC` corrected to "
        "`°C`, and the sign flip between Eq. (4.5) and the potentiometer result. "
        "Every ampersand is escaped. There are no CJK characters, no bare ampersands, "
        "no Spanish guard hits and no Vietnamese leakage into the English prose."
    )


def _eqs(b, *idxs):
    for i in idxs:
        b.append(eq(EQ[i]))


def body_vi():
    b = [h2("4 — " + TITLE_VI, "4 — " + TITLE_EN)]
    b.append(h3("Chương 4 — Cảm biến Nhiệt độ",
                "Chapter 4 — Temperature Sensors"))
    b.append(p("<b>Mục tiêu học tập:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("4.1 Giới thiệu", "4.1 Introduction"))
    b.append(p("Nhiệt độ là một trong những thông số quy trình được dùng và đo "
               "phổ biến nhất. Cảm giác nóng hay lạnh là trải nghiệm hằng ngày, nhưng "
               "chạm tay chỉ cho biết định tính. Nhiệt độ phải được định nghĩa thông "
               "qua hành vi của vật liệu khi nhiệt độ thay đổi: chiều dài của một "
               "vật, điện trở của dây hoặc bán dẫn, áp suất của khí ở thể tích không "
               "đổi, điện áp giữa hai dây kim loại khác nhau, hoặc màu của sợi đèn. "
               "Chương này trình bày ba cảm biến cơ bản: cảm biến nhiệt độ, cặp nhiệt "
               "điện và RTD."))

    b.append(h4("4.2 Cảm biến nhiệt độ", "4.2 Thermistor"))
    b.append(p("Cảm biến nhiệt độ là thiết bị nhạy nhiệt. Khác với kim loại, nó giảm "
               "điện trở khi nhiệt độ tăng, tức có hệ số nhiệt độ điện trở âm. Vật liệu "
               "gồm oxit của nickel, cobalt hoặc manganese và sunfua của sắt, nhôm "
               "hoặc đồng. Quan hệ điện trở–nhiệt độ được viết như sau:"))
    _eqs(b, 0, 1, 2)
    b.append(p("Trong đó R là điện trở ở T K, R<sub>0</sub> là điện trở ở T<sub>0</sub> K, "
               "còn β là hằng số vật liệu nằm trong khoảng 3000 đến 5000 K. Với β = "
               "4000 K và T = 298 K, độ nhạy bằng −0.045/K, cao hơn nhiều so với RTD "
               "platinum."))

    b.append(h4("4.2.1 Quá trình chế tạo", "4.2.1 Manufacturing Process"))
    b.append(p("Hai hoặc nhiều bột bán dẫn được trộn với chất kết dính thành hỗn dịch. "
               "Các giọt nhỏ được đặt lên dây dẫn, sấy khô và đưa vào lò thiêu kết. "
               "Trong quá trình thiêu kết, oxit kim loại co lại bám vào dây dẫn và tạo "
               "thành tiếp xúc điện. Các hạt được phủ thủy tinh để tăng ổn định bằng "
               "cách loại bỏ hấp thụ nước."))
    b.append(h4("General Features", "General Features"))
    b.append(p("Kích thước: 0.125 mm đến 1.5 mm. Hình dạng: đĩa, tấm mỏng, vảy và "
               "thanh. Điện trở có thể từ vài ôm đến vài kilôôm; kỹ sư instrumentation "
               "phải lưu ý giá trị điện trở nhỏ nhất. Các cảm biến bán dẫn khác gồm "
               "điện trở carbon, silicon và germanium. Silicon pha boron có thể có hệ "
               "số dương hoặc âm; germanium pha arsenic hoặc gallium dùng cho nhiệt độ "
               "đông lạnh, khi điện trở giảm mạnh theo nhiệt độ."))
    b.append(h4("Applications in Electronic Circuit",
                "Applications in Electronic Circuit"))
    b.append(p("Một ứng dụng là hạn chế dòng sạc ban đầu lớn cho tụ lọc của nguồn "
               "điện."))

    b.append(h4("4.2.2 Cảm biến nhiệt độ trong cầu Wheatstone",
                "4.2.2 Thermistor in a Wheatstone Bridge"))
    b.append(fig(1, F.fig_f0401()))
    b.append(p("Hình 4.1 cho thấy cầu Wheatstone với một nhánh thay bằng cảm biến "
               "nhiệt độ. Khi cầu ban đầu cân bằng thì R<sub>T</sub>R<sub>3</sub> = "
               "R<sub>2</sub>R<sub>4</sub>. Nếu R<sub>2</sub>, R<sub>3</sub>, "
               "R<sub>4</sub> cố định, điện áp ra do ΔR<sub>T</sub> khi nhiệt độ đổi "
               "được suy ra từ cầu vẽ lại ở Hình 4.2."))
    b.append(fig(2, F.fig_f0402()))
    b.append(p("Điện áp tại các nhánh và hiệu giữa chúng được viết như sau:"))
    _eqs(b, 3, 4, 5, 6, 7, 8)
    b.append(p("Khi R<sub>2</sub> = R<sub>3</sub> và R<sub>T</sub> = R<sub>4</sub>, "
               "phương trình trở thành dạng (4.2). Các số hạng ΔR<sub>T</sub>/R<sub>T</sub> "
               "và ΔR<sub>T</sub>/R<sub>2</sub> không nhỏ nên không được bỏ qua. Với "
               "cầu đều R<sub>T</sub> = R<sub>2</sub> = R<sub>3</sub> = R<sub>4</sub>, "
               "sắp xếp lại cho kết quả (4.3), rồi suy ra điện trở mới R′<sub>T</sub> "
               "theo (4.4) và (4.5)."))
    _eqs(b, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19)
    b.append(p("Giá trị R′<sub>T</sub> từ (4.5) được đổi sang nhiệt độ bằng bảng tra "
               "liệt kê T theo R′<sub>T</sub> cho đúng loại cảm biến đang dùng."))

    b.append(h4("4.2.3 Cảm biến nhiệt độ trong mạch điện thế",
                "4.2.3 Thermistor in a Potentiometer Circuit"))
    b.append(fig(3, F.fig_f0403()))
    b.append(p("Cảm biến cũng có thể dùng trong mạch chia điện thế như Hình 4.3. Khi "
               "R<sub>T</sub> = R<sub>1</sub>, kết quả có dấu đảo so với (4.5); đây là "
               "đặc điểm in trong nguyên bản và được giữ lại."))
    _eqs(b, 20)
    b.append(p("Hình 4.4 trình bày thêm một số mạch cải thiện tính tuyến tính."))
    b.append(fig(4, F.fig_f0404()))

    b.append(h4("4.2.4 Điện trở dây dẫn", "4.2.4 Lead Wire Resistance"))
    b.append(p("Khi dùng cảm biến nhiệt độ, sai số do dây dẫn thường đủ nhỏ để bỏ qua "
               "ngay cả với dây khá dài. Độ nhạy cao nên ΔR<sub>T</sub> do nhiệt độ lớn "
               "hơn nhiều so với sự đổi điện trở nhỏ của dây dẫn. Ngoài ra điện trở "
               "cảm biến lớn hơn điện trở dây dẫn, với R<sub>T</sub>/R<sub>L</sub> ≅ 1000, "
               "nên sự suy giảm độ nhạy vì dây dẫn là không đáng kể."))

    b.append(h4("4.2.5 Sai số tự gia nhiệt", "4.2.5 Self-Heating Error"))
    b.append(p("Có thể phát sinh sai số do tự gia nhiệt. Nên giới hạn dòng sao cho độ "
               "tăng nhiệt do công suất I²R<sub>T</sub> nhỏ hơn độ chính xác cần đo. "
               "Với R<sub>T</sub> = 5000 Ω và khả năng tản 1 mW/°C trên môi trường, "
               "nếu cần sai số 0.5°C thì công suất phải dưới 0.5 mW, tương ứng dòng "
               "cực đại:"))
    _eqs(b, 21)
    b.append(p("Vẫn có đáp ứng tốt ở dòng thấp như vậy vì độ nhạy của cảm biến cao."))

    b.append(h4("4.3 Cặp nhiệt điện", "4.3 Thermocouple"))
    b.append(p("Cặp nhiệt điện dựa trên nguyên lý vật lý: khi nối hai kim loại khác "
               "nhau, một suất điện động hàm của nhiệt độ xuất hiện tại mối nối. "
               "Hình 4.5 mô tả mạch cơ bản. Quan hệ nhiệt độ–suất điện động không "
               "tuyến tính và các hằng số phụ thuộc vào hai kim loại A và B."))
    b.append(fig(5, F.fig_f0405()))
    _eqs(b, 22)
    b.append(p("Có ba suất điện động trong mạch. Hiệu ứng Seebeck là emf giữa hai điểm "
               "khi nối hai kim loại khác nhau và phụ thuộc nhiệt độ mối nối. Hiệu ứng "
               "Peltier làm emf thay đổi nhẹ khi có dòng rút ra. Hiệu ứng Thompson "
               "là sự thay đổi thêm khi có gradient nhiệt độ dọc theo một hoặc cả hai "
               "kim loại; đây là cách viết trong nguyên bản."))

    b.append(h4("4.3.1 Định luật kim loại trung gian",
                "4.3.1 Law of Intermediate Metals"))
    b.append(p("Nếu nối kim loại thứ ba vào mạch như Hình 4.6, tổng emf không đổi miễn "
               "là các mối nối mới cùng nhiệt độ."))
    b.append(fig(6, F.fig_f0406()))

    b.append(h4("4.3.2 Định luật nhiệt độ trung gian",
                "4.3.2 Law of Intermediate Temperature"))
    b.append(p("Nếu cặp nhiệt điện cho emf e<sub>1</sub> ở t<sub>1</sub>, t<sub>2</sub> "
               "và e<sub>2</sub> ở t<sub>2</sub>, t<sub>3</sub> thì nó cho e<sub>1</sub> "
               "+ e<sub>2</sub> khi các mối nối ở t<sub>1</sub>, t<sub>3</sub> như Hình "
               "4.7. Thông số kỹ thuật được cho trong Bảng 4.1; độ nhạy điển hình nằm "
               "giữa 10 μV/°C và 60 μV/°C."))
    b.append(fig(7, F.fig_f0407()))
    b.append(table(T41_HEADER, T41_ROWS,
                   caption="Note: Constantan: 55% Cu with 45% Ni. Chromel: 90% Ni "
                           "with 10% Cr. Alumel: 94% Ni with 3% Mn, 2% Al, and 1% Si."))

    b.append(h4("4.3.3 Bù mối nối lạnh", "4.3.3 Cold Junction Compensation"))
    b.append(p("Nếu nhiệt độ môi trường tại mối nối lạnh gây sai số đáng kể, có hai "
               "cách: giữ mối nối lạnh ở nhiệt độ không đổi bằng băng nước đá hoặc lò "
               "điều nhiệt, hoặc trừ đi một điện áp bằng điện áp sinh ra tại mối nối "
               "lạnh trong khoảng nhiệt độ môi trường dự kiến."))

    b.append(h4("4.3.3.1 Cảm biến bán dẫn tại mối nối",
                "4.3.3.1 Junction Semiconductor Sensor"))
    b.append(p("Diode và transistor nối phù hợp để đo nhiệt độ; thế nối của silicon đổi "
               "khoảng 2.2 mV/°C. AD590 là nguồn dòng hai cực nhạy nhiệt như Hình 4.8. "
               "Thiết bị cho dòng có giá trị số bằng nhiệt độ tuyệt đối tính bằng K, "
               "với dòng tính bằng μ amp, khi cấp điện +4 V đến +30 V và nhiệt độ "
               "từ –55°C đến 150°C."))
    b.append(fig(8, F.fig_f0408()))
    b.append(p("Nếu Q<sub>3</sub> và Q<sub>4</sub> giống nhau, dòng I<sub>T</sub> chia "
               "đôi. Q<sub>2</sub> gồm tám transistor song song nên dòng trong Q<sub>1</sub> "
               "gấp tám lần dòng trong mỗi transistor của Q<sub>2</sub>. Hiệu thế "
               "V<sub>BE</sub> tỷ lệ với nhiệt độ tuyệt đối:"))
    _eqs(b, 23, 24, 25)
    b.append(p("Điện áp V<sub>T</sub> trên R tỷ lệ với nhiệt độ tuyệt đối. Vì "
               "I<sub>T</sub> = 2I<sub>C2</sub>, dòng tổng cũng tỷ lệ với nhiệt độ. "
               "Với R = 358 Ω thì I<sub>T</sub>/T = 1 μA/K."))
    b.append(p("Hình 4.9 áp dụng AD590 để bù mối nối lạnh của cặp loại J "
               "sắt–constantan. Mạch được hiệu chỉnh bằng cách chỉnh R ở nhiệt độ "
               "chuẩn biết trước và mạch ở khoảng 25°C."))
    b.append(fig(9, F.fig_f0409()))
    _eqs(b, 26, 27)
    b.append(p("Với điện trở hệ số nhiệt thấp, sai số bù nằm trong ±0.5°C cho nhiệt "
               "độ từ +15°C đến +35°C. Bảng 4.2 cho giá trị chuẩn của R<sub>A</sub> "
               "cho các loại cặp nhiệt điện khác."))
    b.append(table(T42_HEADER, T42_ROWS,
                   caption="Table 4.2: Nominal value of standard resistance R<sub>A</sub>"))

    b.append(h4("4.3.4 Tính chất mong muốn của cặp nhiệt điện",
                "4.3.4 Desirable Properties of a Thermocouple"))
    b.append(p("Cặp nhiệt điện công nghiệp cần có suất điện động nhiệt lớn, hiệu "
               "chuẩn chính xác và chống ăn mòn, oxy hóa. Khả năng thay thế lẫn nhau "
               "là lý do chính cho sự phổ biến của chúng. Độ chính xác tốt nhất thuộc "
               "về cặp Platinum–Rhodium, với sai số (1/2)% của đường chuẩn. Dây được "
               "bọc cách điện và hàn tại mối nối đo bằng mối hàn xoắn cho dây lớn "
               "hoặc mối hàn đối đầu cho dây nhỏ. Ống sứ giữ cách điện đến 1500°C."))

    b.append(h4("4.3.5 Mạch cặp nhiệt điện nhiều mối nối (thermopile)",
                "4.3.5 Multiple-Junction Thermocouple Circuits (Thermopile)"))
    b.append(p("Thermopile là mạch nhiều mối nối dùng để tăng điện áp ra. Vì điện áp "
               "cặp nhiệt điện chỉ ở mili volt, tăng đầu ra là yếu tố quan trọng giúp "
               "giảm độ bất định. Các mối nối đo thường đặt cùng vị trí vật lý. "
               "Hình 4.10 cho thấy đầu ra bằng N lần đầu ra của một cặp, với N là số "
               "mối nối."))
    b.append(fig(10, F.fig_f0410()))

    b.append(h4("4.3.6 Vỏ bọc cặp nhiệt điện", "4.3.6 Thermocouple Sheath"))
    b.append(p("Mối nối dễ bị nhiễm bẩn bởi khí, chất lỏng và kim loại khác, làm "
               "đặc tính sai so với bảng chuẩn. Vỏ bọc làm tăng hằng số thời gian và "
               "đáp ứng chậm hơn. Bảng 4.3 liệt kê một số kim loại vỏ bọc thường gặp."))
    b.append(table(T43_HEADER, T43_ROWS,
                   caption="Table 4.3: Some of the common sheath metals"))

    b.append(h4("4.3.7 Mạch cặp nhiệt điện nối đất",
                "4.3.7 Grounded Thermocouple Circuits"))
    b.append(p("Cặp nhiệt điện chịu ảnh hưởng của trường điện, từ, nhiễu xuyên âm và "
               "từ chối mode chung. Nên che chắn và nối đất dây nối dài để giảm nhiễu "
               "điện dung; xoắn dây để giảm nhiễu từ; che chắn từng cặp để giảm nhiễu "
               "xuyên âm; và nối đất tại một điểm duy nhất gần mối nối đo để tránh "
               "nhiễu mode chung. Hình 4.11 và Hình 4.12 là hai cách nối che chắn và "
               "nối đất được chấp nhận."))
    b.append(fig(11, F.fig_f0411()))
    b.append(fig(12, F.fig_f0412()))

    b.append(h4("4.4 Nhiệt kế điện trở", "4.4 Resistance Thermometer"))
    b.append(p("Nhiệt kế điện trở, còn gọi là đầu dò nhiệt độ điện trở (RTD), là một "
               "trong những cảm biến chính xác nhất. Điện trở kim loại đổi theo nhiệt "
               "độ theo biểu thức (4.6), có thể xấp xỉ thành (4.7). Độ tuyến tính của "
               "platinum ở 100°C chỉ sai 0.76% toàn thang đo, nên không cần giải "
               "phương trình bậc hai để tìm nhiệt độ."))
    _eqs(b, 28, 29, 30, 31, 32, 33, 34, 35)
    b.append(p("Với platinum tinh khiết, α = 3.94 × 10<sup>−3</sup>/°C và β = "
               "−5.8 × 10<sup>−7</sup>/(°C)². Đại lượng R<sub>100</sub> − R<sub>0</sub> "
               "được gọi là khoảng cơ bản (FI). Hiệu giữa nhiệt độ thật t và nhiệt độ "
               "platinum t<sub>pt</sub> cho bởi (4.10), với δ nằm giữa 1.488 và 1.498. "
               "δ được xác định tại điểm sôi của lưu huỳnh 444.6°C."))
    _eqs(b, 36, 37)
    b.append(p("Hình 4.13 so sánh đặc tính điện trở–nhiệt độ của nickel, copper, "
               "platinum và tungsten; Bảng 4.4 cho phạm vi của các RTD thường gặp."))
    b.append(fig(13, F.fig_f0413()))
    b.append(table(T44_HEADER, T44_ROWS,
                   caption="Nickel and copper are susceptible to corrosion and oxidation."))

    b.append(h4("4.4.1 Mạch RTD", "4.4.1 RTD Circuits"))
    b.append(p("RTD có thể nối vào một nhánh của cầu Wheatstone như Hình 4.14. Tại "
               "cân bằng, R<sub>t</sub> = (R<sub>2</sub>/R<sub>1</sub>)R<sub>3</sub>. "
               "R<sub>3</sub> là chiết áp chỉnh được, thường làm bằng manganin cùng "
               "các điện trở khác để tránh ảnh hưởng nhiệt độ môi trường."))
    b.append(fig(14, F.fig_f0414()))
    _eqs(b, 38)
    b.append(p("Cần cải tiến ba điểm: điện trở tiếp xúc của R<sub>3</sub> nằm trực "
               "tiếp trong cầu; dây dẫn dài có thể đổi điện trở theo nhiệt độ; và "
               "dòng qua RTD gây tự gia nhiệt."))

    b.append(h4("4.4.2 Hiệu ứng tự gia nhiệt", "4.4.2 Self-Heating Effect"))
    b.append(p("Vì RTD là điện trở, công suất I²R gây nóng lên và làm sai số đọc. "
               "Dòng qua RTD phải nhỏ. Hằng số tản nhiệt là công suất cần để nâng "
               "nhiệt độ RTD thêm 1°C; độ tăng nhiệt do tự gia nhiệt là:"))
    _eqs(b, 39)

    b.append(h4("4.4.3 Phương pháp đo nhiệt độ ba dây",
                "4.4.3 Three-Wire Method of Temperature Measurement"))
    b.append(p("Trong phương pháp ba dây, chiết áp R<sub>3</sub> được đưa vào mạch "
               "detector sao cho nó nằm ở cả hai nhánh cầu như Hình 4.15. Cầu cân "
               "bằng bằng cách chỉnh R<sub>3</sub>, và f là phần của R<sub>3</sub> "
               "nằm trong nhánh R<sub>1</sub>."))
    b.append(fig(15, F.fig_f0415()))
    _eqs(b, 40, 41, 42)
    b.append(p("Điện trở tiếp xúc không còn nằm trong cầu mà nằm ở mạch detector, "
               "nên chỉ gây đổi nhỏ độ nhạy; độ chính xác của cầu vẫn cao. Dây dẫn "
               "thứ ba nối detector tới chính RTD."))

    b.append(h4("4.4.3.1 Thông số của dây dẫn",
                "4.4.3.1 Specifications of Lead Wires"))
    b.append(p("Mỗi dây là copper cùng đường kính và chiều dài để có điện trở bằng "
               "nhau. Cả ba dây đi trong cùng một cáp để chịu cùng điều kiện nhiệt. "
               "Nếu điện trở mỗi dây là R<sub>L</sub>, một dây nằm trong nhánh "
               "R<sub>t</sub> và dây kia nằm trong nhánh R<sub>4</sub>."))
    _eqs(b, 43, 44, 45, 46)
    b.append(p("Cân bằng chỉ độc lập với điện trở dây dẫn tại một vị trí chỉnh định "
               "duy nhất của R<sub>3</sub>, tức một điểm của thang đo. Ở các nhiệt độ "
               "khác vẫn có sai số nhỏ, gần như bỏ qua được."))

    b.append(h4("4.4.4 Cầu Mueller hoặc bóng điện trở bốn dây",
                "4.4.4 Mueller Bridge or Four-Wire Resistance Bulb"))
    b.append(p("Phương pháp ba dây không triệt hẳn ảnh hưởng dây dẫn vì bù không "
               "đúng ở mọi vị trí. Phương pháp bốn dây đổi dây dẫn của bóng nhiệt kế "
               "từ nhánh này sang nhánh kia. Hình 4.16 là cầu Mueller; R<sub>P2</sub> "
               "dùng để đặt R<sub>3</sub> bằng R<sub>4</sub>."))
    b.append(fig(16, F.fig_f0416()))
    b.append(p("Ở vị trí a: điểm 1 nối 2′, điểm 2 nối 1′ và điểm 4 nối 5. "
               "Ở vị trí b: điểm 1 nối 1′, điểm 2 nối 2′ và điểm 3 nối 5."))
    _eqs(b, 47, 48, 49)
    b.append(p("Cộng hai phương trình sẽ triệt điện trở dây dẫn, nên phép đo "
               "R<sub>t</sub> không phụ thuộc vào dây dẫn."))

    b.append(h4("4.4.5 Vì sao platinum được dùng làm RTD",
                "4.4.5 Why Platinum is Preferred for Making RTD"))
    b.append(p("Platinum được dùng rộng rãi vì là kim loại quý phù hợp đo nhiệt kế "
               "điện trở chính xác, bền, trơ hóa học, không dễ oxy hóa, dễ kéo thành "
               "dây mảnh, có điểm nóng chảy cao và đạt độ tinh khiết rất cao. Tuy "
               "vậy chỉ một lượng tạp chất nhỏ cũng làm đổi quan hệ điện trở–nhiệt độ."))

    b.append(fig(17, F.fig_f0417()))
    b.append(h4("4.4.6 Chi tiết cấu tạo của phần tử RTD platinum",
                "4.4.6 Construction Details of Platinum RTD Element"))
    b.append(p("Phần tử gồm cuộn dây mảnh quấn trên giá mica có rãnh. Cách quấn bảo "
               "đảm dẫn nhiệt tốt và tốc độ truyền nhiệt cao, đồng thời ứng suất cơ "
               "học nhỏ khi dây giãn nở theo nhiệt độ. Hình 4.17 cho thấy cấu tạo."))

    b.append(h4("Problems", "Problems"))
    b.append(h4("Problems on RTD", "Problems on RTD"))
    b.append(ol([PROBLEM_VI[0]]))
    b.append(fig(18, F.fig_f0418()))
    b.append(fig(19, F.fig_f0419()))
    b.append(ol([PROBLEM_VI[1]]))
    b.append(h4("Problem on Thermistors", "Problem on Thermistors"))
    b.append(ol([PROBLEM_VI[2]]))
    b.append(h4("Problem on Thermocouple", "Problem on Thermocouple"))
    b.append(ol([PROBLEM_VI[3]]))
    b.append(ol([PROBLEM_VI[4]]))
    b.append(fig(20, F.fig_f0420()))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2011 Wiley "
               "India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("4 — " + TITLE_EN, "4 — " + TITLE_EN)]
    b.append(h3("Chapter 4 — Temperature Sensors",
                "Chapter 4 — Temperature Sensors"))
    b.append(p("<b>Learning objectives:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("4.1 Introduction", "4.1 Introduction"))
    b.append(p("Temperature is one of the most commonly used and measured process "
               "parameters. The sensation of heat or cold is a matter of daily "
               "experience, but touch is merely qualitative. Temperature must be "
               "defined through the behaviour of materials as it changes: the length "
               "of a solid, the resistance of a wire or semiconductor, the pressure "
               "of a gas at constant volume, the voltage between two dissimilar wires, "
               "or the colour of a lamp filament. This chapter discusses three basic "
               "sensors: the thermistor, the thermocouple and the RTD."))

    b.append(h4("4.2 Thermistor", "4.2 Thermistor"))
    b.append(p("A thermistor is a temperature-sensitive device. Unlike a metal it "
               "shows a decrease in resistance with increasing temperature, so it has "
               "a negative temperature coefficient of resistance. It is made from "
               "oxides of nickel, cobalt or manganese and sulphides of iron, aluminium "
               "or copper. The resistance–temperature relationship is:"))
    _eqs(b, 0, 1, 2)
    b.append(p("Here R is the resistance at T K, R<sub>0</sub> the resistance at "
               "T<sub>0</sub> K, and β a material constant between 3000 and 5000 K. "
               "For β = 4000 K and T = 298 K the sensitivity is −0.045/K, much higher "
               "than that of a platinum RTD."))

    b.append(h4("4.2.1 Manufacturing Process", "4.2.1 Manufacturing Process"))
    b.append(p("Two or more semiconductor powders are mixed with a binder to form a "
               "slurry. Small drops are placed over the lead wires, dried and put in "
               "a sintering furnace. During sintering the metallic oxides shrink onto "
               "the lead wires and form the electrical connection. The beads are then "
               "sealed with a glass coating that improves stability by eliminating "
               "water absorption."))
    b.append(h4("General Features", "General Features"))
    b.append(p("Size: 0.125 mm to 1.5 mm. Shape: disks, wafers, flakes and rods. "
               "Resistance may vary from a few ohms to several kilo-ohms, so the "
               "instrumentation engineer must watch the minimum resistance. Other "
               "semiconductor temperature sensors include carbon resistors, silicon "
               "and germanium. Silicon with boron impurities can have either a "
               "positive or a negative coefficient; germanium doped with arsenic or "
               "gallium is used for cryogenic temperatures where resistance falls "
               "sharply as temperature rises."))
    b.append(h4("Applications in Electronic Circuit",
                "Applications in Electronic Circuit"))
    b.append(p("One application is to limit the large initial charging current of a "
               "power-supply filtering capacitor."))

    b.append(h4("4.2.2 Thermistor in a Wheatstone Bridge",
                "4.2.2 Thermistor in a Wheatstone Bridge"))
    b.append(fig(1, F.fig_f0401()))
    b.append(p("Figure 4.1 shows a Wheatstone bridge with one arm replaced by a "
               "thermistor. If the bridge is initially balanced then R<sub>T</sub>R<sub>3</sub> "
               "= R<sub>2</sub>R<sub>4</sub>. With R<sub>2</sub>, R<sub>3</sub> and "
               "R<sub>4</sub> fixed, the output caused by ΔR<sub>T</sub> is derived "
               "from the redrawn bridge in Figure 4.2."))
    b.append(fig(2, F.fig_f0402()))
    b.append(p("The arm voltages and their difference are:"))
    _eqs(b, 3, 4, 5, 6, 7, 8)
    b.append(p("With R<sub>2</sub> = R<sub>3</sub> and R<sub>T</sub> = R<sub>4</sub>, "
               "the expression becomes form (4.2). The terms ΔR<sub>T</sub>/R<sub>T</sub> "
               "and ΔR<sub>T</sub>/R<sub>2</sub> are not small and cannot be neglected. "
               "For the equal bridge R<sub>T</sub> = R<sub>2</sub> = R<sub>3</sub> = "
               "R<sub>4</sub>, rearrangement gives (4.3), then the new resistance "
               "R′<sub>T</sub> follows from (4.4) and (4.5)."))
    _eqs(b, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19)
    b.append(p("The value of R′<sub>T</sub> from (4.5) is converted to temperature "
               "using tables listing T against R′<sub>T</sub> for the particular "
               "thermistor in use."))

    b.append(h4("4.2.3 Thermistor in Potentiometer Circuit",
                "4.2.3 Thermistor in Potentiometer Circuit"))
    b.append(fig(3, F.fig_f0403()))
    b.append(p("A thermistor can also be used in the potentiometer circuit of Figure "
               "4.3. When R<sub>T</sub> = R<sub>1</sub>, the printed result has the "
               "opposite ratio to (4.5); this source inconsistency is retained."))
    _eqs(b, 20)
    b.append(p("Figure 4.4 shows other circuits that improve linearity."))
    b.append(fig(4, F.fig_f0404()))

    b.append(h4("4.2.4 Lead Wire Resistance", "4.2.4 Lead Wire Resistance"))
    b.append(p("When thermistors measure temperature, errors caused by lead wires are "
               "usually small enough to neglect even for fairly long wires. The high "
               "sensitivity means ΔR<sub>T</sub> from temperature is much larger than "
               "the small resistance change in the leads. Also the thermistor "
               "resistance is large compared with the lead resistance, with "
               "R<sub>T</sub>/R<sub>L</sub> ≅ 1000, so any loss of sensitivity is "
               "negligible."))

    b.append(h4("4.2.5 Self-Heating Error", "4.2.5 Self-Heating Error"))
    b.append(p("Self-heating can cause error. The recommended practice is to limit "
               "the current so that the temperature rise due to I²R<sub>T</sub> "
               "dissipation is smaller than the required precision. With R<sub>T</sub> "
               "= 5000 Ω dissipating 1 mW/°C above ambient, a 0.5°C accuracy requires "
               "less than 0.5 mW, giving the maximum current:"))
    _eqs(b, 21)
    b.append(p("Adequate response is still obtained at such low currents because the "
               "sensitivity is high."))

    b.append(h4("4.3 Thermocouple", "4.3 Thermocouple"))
    b.append(p("A thermocouple relies on the physical principle that joining any two "
               "different metals A and B develops an emf that is a function of "
               "temperature at the junction. Figure 4.5 shows the basic circuit. The "
               "temperature–emf relationship is clearly non-linear and the constants "
               "depend on the two metals."))
    b.append(fig(5, F.fig_f0405()))
    _eqs(b, 22)
    b.append(p("There are three emfs in a thermocouple circuit. The Seebeck effect "
               "is the emf between two points of joined dissimilar metals as a "
               "function of junction temperature. The Peltier effect slightly alters "
               "the emf when current is drawn. The Thompson effect is the additional "
               "modification when a temperature gradient exists along either or both "
               "metals; this is the printed spelling."))

    b.append(h4("4.3.1 Law of Intermediate Metals",
                "4.3.1 Law of Intermediate Metals"))
    b.append(p("If a third metal is connected as in Figure 4.6, the net emf is "
               "unchanged as long as the new connections are at the same temperature."))
    b.append(fig(6, F.fig_f0406()))

    b.append(h4("4.3.2 Law of Intermediate Temperature",
                "4.3.2 Law of Intermediate Temperature"))
    b.append(p("If a thermocouple gives emf e<sub>1</sub> at t<sub>1</sub>, t<sub>2</sub> "
               "and e<sub>2</sub> at t<sub>2</sub>, t<sub>3</sub>, it gives e<sub>1</sub> "
               "+ e<sub>2</sub> at t<sub>1</sub>, t<sub>3</sub> as shown in Figure 4.7. "
               "Specifications are given in Table 4.1; typical sensitivity lies "
               "between 10 μV/°C and 60 μV/°C."))
    b.append(fig(7, F.fig_f0407()))
    b.append(table(T41_HEADER, T41_ROWS,
                   caption="Note: Constantan: 55% Cu with 45% Ni. Chromel: 90% Ni "
                           "with 10% Cr. Alumel: 94% Ni with 3% Mn, 2% Al, and 1% Si."))

    b.append(h4("4.3.3 Cold Junction Compensation",
                "4.3.3 Cold Junction Compensation"))
    b.append(p("If ambient variation at the cold junction causes significant error, "
               "there are two alternatives: hold the cold junction at constant "
               "temperature with an ice bath or thermostatically controlled oven, or "
               "subtract a voltage equal to that developed at the cold junction over "
               "the expected ambient range."))

    b.append(h4("4.3.3.1 Junction Semiconductor Sensor",
                "4.3.3.1 Junction Semiconductor Sensor"))
    b.append(p("Junction diodes are suitable for temperature measurement; the junction "
               "potential of silicon transistors and diodes changes at about 2.2 mV/°C. "
               "The AD590 is a two-terminal temperature-sensitive current source, "
               "shown in Figure 4.8. It passes a current numerically equal to absolute "
               "temperature in K when the current is read in μ amp, with +4 V to +30 V "
               "excitation and temperature from –55°C to 150°C."))
    b.append(fig(8, F.fig_f0408()))
    b.append(p("If Q<sub>3</sub> and Q<sub>4</sub> are identical, I<sub>T</sub> divides "
               "into two equal parts. Q<sub>2</sub> consists of eight parallel "
               "transistors, so the current in Q<sub>1</sub> is eight times the current "
               "in each transistor of Q<sub>2</sub>. The V<sub>BE</sub> difference is "
               "proportional to absolute temperature:"))
    _eqs(b, 23, 24, 25)
    b.append(p("The voltage V<sub>T</sub> across R is proportional to absolute "
               "temperature. Since I<sub>T</sub> = 2I<sub>C2</sub>, total device "
               "current is also proportional to temperature. With R = 358 Ω, "
               "I<sub>T</sub>/T = 1 μA/K."))
    b.append(p("Figure 4.9 applies the AD590 to cold-junction compensation of a type "
               "J iron–constantan thermocouple. Calibration is done by adjusting R "
               "with the measuring junction at a known reference temperature and the "
               "circuit near 25°C."))
    b.append(fig(9, F.fig_f0409()))
    _eqs(b, 26, 27)
    b.append(p("With low-temperature-coefficient resistors, compensation accuracy is "
               "within ±0.5°C from +15°C to +35°C. Table 4.2 gives standard "
               "R<sub>A</sub> values for other thermocouple types."))
    b.append(table(T42_HEADER, T42_ROWS,
                   caption="Table 4.2: Nominal value of standard resistance R<sub>A</sub>"))

    b.append(h4("4.3.4 Desirable Properties of a Thermocouple",
                "4.3.4 Desirable Properties of a Thermocouple"))
    b.append(p("Industrial thermocouples should have large thermal emf, precise "
               "calibration and resistance to corrosion and oxidation. "
               "Interchangeability is a principal reason for their wide use. Best "
               "accuracy comes from the Platinum–Rhodium couple, at (1/2)% of the "
               "standard emf–temperature curve. Wires are insulated and welded at the "
               "measuring junction: twisted weld for larger wires and butt weld for "
               "smaller wires. Porcelain insulators retain their shape up to 1500°C."))

    b.append(h4("4.3.5 Multiple-Junction Thermocouple Circuits (Thermopile)",
                "4.3.5 Multiple-Junction Thermocouple Circuits (Thermopile)"))
    b.append(p("A thermopile is a multiple-junction circuit designed to amplify "
               "thermocouple voltage. Since thermocouple voltages are typically in "
               "the millivolt range, increasing output helps reduce measurement "
               "uncertainty. Measuring junctions are usually at the same physical "
               "location. Figure 4.10 shows N junctions giving N times the single "
               "thermocouple output."))
    b.append(fig(10, F.fig_f0410()))

    b.append(h4("4.3.6 Thermocouple Sheath", "4.3.6 Thermocouple Sheath"))
    b.append(p("Junctions are prone to contamination by gases, liquids and other "
               "metals, which alters the thermoelectric behaviour away from standard "
               "tables. A sheath increases the time constant and makes the response "
               "more sluggish. Table 4.3 lists common sheath metals."))
    b.append(table(T43_HEADER, T43_ROWS,
                   caption="Table 4.3: Some of the common sheath metals"))

    b.append(h4("4.3.7 Grounded Thermocouple Circuits",
                "4.3.7 Grounded Thermocouple Circuits"))
    b.append(p("Thermocouples are influenced by electric and magnetic fields, "
               "crosstalk and common-mode voltage rejection. Shield and ground the "
               "extension wire to reduce capacitively coupled noise; twist the pair "
               "to reduce magnetic noise; shield individual pairs to reduce crosstalk; "
               "and ground the thermocouple and shield at a single point close to the "
               "measuring junction. Figures 4.11 and 4.12 show acceptable arrangements."))
    b.append(fig(11, F.fig_f0411()))
    b.append(fig(12, F.fig_f0412()))

    b.append(h4("4.4 Resistance Thermometer", "4.4 Resistance Thermometer"))
    b.append(p("The resistance thermometer, alternatively known as a resistance "
               "temperature detector (RTD), is one of the most accurate temperature "
               "sensors. Metal resistance variation with temperature is given by "
               "(4.6) and approximated by (4.7). Platinum non-linearity at 100°C is "
               "only 0.76% of full-scale deflection, so the quadratic need not be "
               "solved to find the actual temperature."))
    _eqs(b, 28, 29, 30, 31, 32, 33, 34, 35)
    b.append(p("For pure platinum, α = 3.94 × 10<sup>−3</sup>/°C and β = "
               "−5.8 × 10<sup>−7</sup>/(°C)². The quantity R<sub>100</sub> − "
               "R<sub>0</sub> is called the fundamental interval (FI). The difference "
               "between true temperature t and platinum temperature t<sub>pt</sub> is "
               "given by (4.10), with δ between 1.488 and 1.498. δ is found at the "
               "boiling point of sulphur, 444.6°C."))
    _eqs(b, 36, 37)
    b.append(p("Figure 4.13 compares resistance–temperature characteristics of "
               "nickel, copper, platinum and tungsten; Table 4.4 gives common RTD "
               "ranges."))
    b.append(fig(13, F.fig_f0413()))
    b.append(table(T44_HEADER, T44_ROWS,
                   caption="Nickel and copper are susceptible to corrosion and oxidation."))

    b.append(h4("4.4.1 RTD Circuits", "4.4.1 RTD Circuits"))
    b.append(p("An RTD can be connected in one arm of a Wheatstone bridge as in "
               "Figure 4.14. At balance, R<sub>t</sub> = (R<sub>2</sub>/R<sub>1</sub>)R<sub>3</sub>. "
               "R<sub>3</sub> is an adjustable potentiometer, usually made of manganin "
               "with the other resistors to avoid ambient-temperature effects."))
    b.append(fig(14, F.fig_f0414()))
    _eqs(b, 38)
    b.append(p("Three improvements are needed: potentiometer contact resistance lies "
               "directly in the bridge; long lead wires change resistance with "
               "temperature; and current through the RTD causes self-heating."))

    b.append(h4("4.4.2 Self-Heating Effect", "4.4.2 Self-Heating Effect"))
    b.append(p("Because an RTD is a resistance, I²R heating makes the reading "
               "erroneous, so the current must be low. The dissipation constant is "
               "the power needed to raise the RTD by 1°C. The self-heating rise is:"))
    _eqs(b, 39)

    b.append(h4("4.4.3 Three-Wire Method of Temperature Measurement",
                "4.4.3 Three-Wire Method of Temperature Measurement"))
    b.append(p("In the three-wire method the potentiometer R<sub>3</sub> is placed in "
               "the detector circuit so that it lies in both bridge arms, as in "
               "Figure 4.15. Balance is obtained by adjusting R<sub>3</sub>, and f is "
               "the fraction of R<sub>3</sub> in the R<sub>1</sub> arm."))
    b.append(fig(15, F.fig_f0415()))
    _eqs(b, 40, 41, 42)
    b.append(p("Contact resistance now lies in the detector circuit rather than the "
               "bridge, so it only changes sensitivity slightly while bridge accuracy "
               "stays high. The third lead connects the detector to the RTD itself."))

    b.append(h4("4.4.3.1 Specifications of Lead Wires",
                "4.4.3.1 Specifications of Lead Wires"))
    b.append(p("Each lead is copper of the same diameter and length so that all have "
               "equal resistance. All three run in the same cable to share temperature "
               "conditions. If each has resistance R<sub>L</sub>, one lead lies in the "
               "R<sub>t</sub> arm and another in the R<sub>4</sub> arm."))
    _eqs(b, 43, 44, 45, 46)
    b.append(p("Balance is independent of lead resistance at only one potentiometer "
               "setting, corresponding to one scale temperature. Elsewhere a slight, "
               "almost negligible lead error remains."))

    b.append(h4("4.4.4 Mueller Bridge or Four-Wire Resistance Bulb",
                "4.4.4 Mueller Bridge or Four-Wire Resistance Bulb"))
    b.append(p("The three-wire method cannot eliminate lead resistance at every "
               "potentiometer position. The four-wire method switches the thermometer "
               "lead from one bridge arm to the other. Figure 4.16 shows the Mueller "
               "bridge; R<sub>P2</sub> sets R<sub>3</sub> equal to R<sub>4</sub>."))
    b.append(fig(16, F.fig_f0416()))
    b.append(p("At switch position a: point 1 connects to 2′, point 2 to 1′ and point "
               "4 to 5. At position b: point 1 connects to 1′, point 2 to 2′ and point "
               "3 to 5."))
    _eqs(b, 47, 48, 49)
    b.append(p("Adding the two equations eliminates lead resistance, so the measured "
               "R<sub>t</sub> no longer depends on the leads."))

    b.append(h4("4.4.5 Why Platinum is Preferred for Making RTD",
                "4.4.5 Why Platinum is Preferred for Making RTD"))
    b.append(p("Platinum is universally used because it is a noble metal suitable for "
               "precision resistance thermometry, stable, corrosion-resistant, "
               "chemically inert, not readily oxidised, easily drawn into fine wire, "
               "high-melting and available at high purity. Even a small impurity, "
               "however, alters its resistance–temperature relationship."))

    b.append(fig(17, F.fig_f0417()))
    b.append(h4("4.4.6 Construction Details of Platinum RTD Element",
                "4.4.6 Construction Details of Platinum RTD Element"))
    b.append(p("The element consists of a fine wire coil wound on a notched mica "
               "crossframe. The winding gives good thermal conductivity and a high "
               "heat-transfer rate while keeping physical strain negligible as the "
               "wire expands and contracts. Figure 4.17 shows the construction."))

    b.append(h4("Problems", "Problems"))
    b.append(h4("Problems on RTD", "Problems on RTD"))
    b.append(ol([PROBLEM_EN[0]]))
    b.append(fig(18, F.fig_f0418()))
    b.append(fig(19, F.fig_f0419()))
    b.append(ol([PROBLEM_EN[1]]))
    b.append(h4("Problem on Thermistors", "Problem on Thermistors"))
    b.append(ol([PROBLEM_EN[2]]))
    b.append(h4("Problem on Thermocouple", "Problem on Thermocouple"))
    b.append(ol([PROBLEM_EN[3]]))
    b.append(ol([PROBLEM_EN[4]]))
    b.append(fig(20, F.fig_f0420()))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 Wiley "
               "India Pvt. Ltd.</i>"))
    return "".join(b)
