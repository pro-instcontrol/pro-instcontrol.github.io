# -*- coding: utf-8 -*-
"""FII Unit 3 — Strain, Load, and Torque Measurement.

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua
(Wiley India, 2011), PDF pp.39-58 / printed pp.19-38, with printed = PDF − 20.
The chapter derives gauge factor, covers load cells and torque cells, and
contains 14 vector figures, 1 composition table and 72 equation groups.
"""
from fii_common import h2, h3, h4, p, ul, ol, eq, note, table, fig
import fiifig03 as F

PAGES_SRC = 20
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Strain, Load, and Torque Measurement"
TITLE_VI = "Đo Biến dạng, Tải trọng và Mô-men"

HI_EN = [
    "Derivation of the gauge factor of a strain gauge",
    "Strain gauge composition",
    "Temperature compensation",
    "Installation of strain gauges on load cell",
    "Sensitivity of load cell",
    "Range of load cell",
    "Different torque measurement techniques",
    "Details of strain gauge–based torque measurement",
    "Torque cell data transmission",
]
HI_VI = [
    "Suy ra hệ số cảm biến biến dạng",
    "Thành phần của cảm biến biến dạng",
    "Bù nhiệt độ",
    "Lắp cảm biến biến dạng trên cảm biến tải",
    "Độ nhạy của cảm biến tải",
    "Khoảng đo của cảm biến tải",
    "Các phương pháp đo mô-men khác nhau",
    "Chi tiết đo mô-men bằng cảm biến biến dạng",
    "Truyền dữ liệu từ cảm biến mô-men",
]

COMP_ROWS = [
    ("Constantan or advance", "55% Cu, 45% Ni", "λ = 2"),
    ("Isoelastic 1", "36% Ni, 8% Cr, 4% Mn, Si, Molybdenum, 52% Fe", "λ = 3.5"),
    ("Isoelastic 2", "36% Ni, 8% Cr, 0.5% Molybdenum, 55.5% Fe", "λ = 3.6"),
    ("Karma", "74% Ni, 20% Cr, 3% Al, 3% Fe", "λ = 2"),
    ("Armour D", "70% Fe, 20% Cr, 10% Al", "λ = 2"),
    ("Platinum–Tungsten", "92% Pt, 8% W", "λ = 4"),
    ("Nichrome V", "80% Ni, 20% Cr", "λ = 2.1"),
    ("Semiconductor strain gauge", "", "λ ≅ 130"),
]

PROBLEM_EN = ("A steel bar of rectangular cross-section (2 cm × 1 cm) is "
              "subjected to tensile force of 20 kN. A strain gauge is placed "
              "on the steel bar as shown in Fig. 3.13. Find the change of "
              "resistance of the strain gauge if it has a gauge factor of 2 "
              "and the resistance of 120 Ω in absence of axial load. The "
              "Young’s modulus of elasticity of steel is equal to "
              "2 × 10⁸ kN/m².")
PROBLEM_VI = ("Một thanh thép có tiết diện chữ nhật (2 cm × 1 cm) chịu lực kéo "
              "20 kN. Một cảm biến biến dạng được dán trên thanh thép như Hình "
              "3.13. Hãy tìm độ thay đổi điện trở của cảm biến nếu hệ số cảm "
              "biến bằng 2 và điện trở là 120 Ω khi không có tải dọc trục. "
              "Mô-đun đàn hồi Young của thép là 2 × 10⁸ kN/m².")

# Displayed equations shared by both language bodies, in printed order.
EQ = [
    "R = ρL/A  (3.1)",
    "dR = [A(ρdL + Ldρ) − ρLdA]/A²  (3.2)",
    "ε<sub>a</sub> = ε = dL/L",
    "ε<sub>t</sub> = dD/D = (1/2) dA/A",
    "ν = −ε<sub>t</sub>/ε<sub>a</sub>",
    "V = AL",
    "dV = A dL + L dA  (3.3)",
    "ΔV ≅ AL ε(1 − 2ν) = A dL(1 − 2ν)  (3.4)",
    "A dL(1 − 2ν) = A dL + L dA",
    "−2ν A dL = L dA  (3.5)",
    "dR = [ρA dL + AL dρ + 2νρA dL]/A²",
    "dR = ρdL(1 + 2ν)/A + Ldρ/A  (3.6)",
    "dR/R = dL(1 + 2ν)/L + dρ/ρ",
    "λ = (dR/R)/(dL/L) = 1 + 2ν + (dρ/ρ)/(dL/L)",
    "(dρ/ρ)/(dL/L) = Π<sub>1</sub> E",
    "ρ = 1/(q n μ)",
    "e<sub>o</sub> = [(R<sub>1</sub> + ΔR<sub>1</sub>)(R<sub>3</sub> + ΔR<sub>3</sub>) − "
    "(R<sub>2</sub> + ΔR<sub>2</sub>)(R<sub>4</sub> + ΔR<sub>4</sub>)] / "
    "[(R<sub>1</sub> + ΔR<sub>1</sub> + R<sub>2</sub> + ΔR<sub>2</sub>)"
    "(R<sub>3</sub> + ΔR<sub>3</sub> + R<sub>4</sub> + ΔR<sub>4</sub>)] E<sub>ex</sub>",
    "R<sub>1</sub>R<sub>3</sub> = R<sub>2</sub>R<sub>4</sub>",
    "e<sub>o</sub> = [r/(1 + r)²](ΔR<sub>1</sub>/R<sub>1</sub> − "
    "ΔR<sub>2</sub>/R<sub>2</sub> + ΔR<sub>3</sub>/R<sub>3</sub> − "
    "ΔR<sub>4</sub>/R<sub>4</sub>)E<sub>ex</sub>  (3.7)",
    "r = R<sub>2</sub>/R<sub>1</sub>",
    "ε<sub>ax</sub> = P/(AE)",
    "ε<sub>tr</sub> = −νP/(AE)",
    "ΔR<sub>1</sub>/R<sub>1</sub> = ΔR<sub>3</sub>/R<sub>3</sub> = "
    "λ ε<sub>ax</sub> = λP/(AE)",
    "ΔR<sub>2</sub>/R<sub>2</sub> = ΔR<sub>4</sub>/R<sub>4</sub> = "
    "λ ε<sub>tr</sub> = −νλP/(AE)",
    "e<sub>o</sub> = λP(1 + ν)E<sub>ex</sub>/(2AE)",
    "P = [2AE/(λ(1 + ν)E<sub>ex</sub>)] e<sub>o</sub> = C e<sub>o</sub>",
    "C = 2AE/(λ(1 + ν)E<sub>ex</sub>)",
    "S = e<sub>o</sub>/P = 1/C = λ(1 + ν)E<sub>ex</sub>/(2AE)  (3.8)",
    "P<sub>max</sub> = S<sub>fb</sub> · A  (3.9)",
    "(e<sub>o</sub>/E<sub>ex</sub>)<sub>max</sub> = "
    "λ S<sub>fb</sub>(1 + ν)/(2E)",
    "E = 2.0684 × 10¹¹ N/m² ; ν = 0.3 ; S<sub>fb</sub> = 5.516 × 10⁸ N/m² ; λ = 2",
    "(e<sub>o</sub>/E<sub>ex</sub>)<sub>max</sub> = 3.47 mV/V",
    "ε<sub>1</sub> = −ε<sub>2</sub> = ε<sub>3</sub> = −ε<sub>4</sub> = "
    "6Px/(Ewb²)",
    "ΔR<sub>1</sub>/R<sub>1</sub> = −ΔR<sub>2</sub>/R<sub>2</sub> = "
    "ΔR<sub>3</sub>/R<sub>3</sub> = −ΔR<sub>4</sub>/R<sub>4</sub> = "
    "6λPx/(Ewb²)  (3.10)",
    "e<sub>o</sub> = 6λPx E<sub>ex</sub>/(Ewb²)",
    "P = [Ewb²/(6λxE<sub>ex</sub>)] e<sub>o</sub>",
    "P ∝ e<sub>o</sub>",
    "S = e<sub>o</sub>/P = 6λxE<sub>ex</sub>/(Ewb²)",
    "P<sub>max</sub> = S<sub>fb</sub>wb²/(6x)",
    "(e<sub>o</sub>/E<sub>ex</sub>)<sub>max</sub> = λ S<sub>fb</sub>/E",
    "I<sub>1</sub>R<sub>1</sub> = I<sub>4</sub>R<sub>4</sub>  (A.1)",
    "I<sub>2</sub>R<sub>2</sub> = I<sub>3</sub>R<sub>3</sub>  (A.2)",
    "I<sub>1</sub>R<sub>1</sub>/(I<sub>2</sub>R<sub>2</sub>) = "
    "I<sub>4</sub>R<sub>4</sub>/(I<sub>3</sub>R<sub>3</sub>)  (A.3)",
    "R<sub>1</sub>/R<sub>2</sub> = R<sub>4</sub>/R<sub>3</sub>",
    "R<sub>x</sub> = (R<sub>4</sub>/R<sub>3</sub>) R<sub>2</sub>",
    "e<sub>ab</sub> = [R<sub>1</sub>/(R<sub>1</sub> + R<sub>2</sub>)] E<sub>ex</sub>",
    "e<sub>ad</sub> = [R<sub>4</sub>/(R<sub>3</sub> + R<sub>4</sub>)] E<sub>ex</sub>",
    "e<sub>o</sub> = e<sub>bd</sub> = e<sub>ab</sub> − e<sub>ad</sub> = "
    "[R<sub>1</sub>/(R<sub>1</sub> + R<sub>2</sub>) − "
    "R<sub>4</sub>/(R<sub>3</sub> + R<sub>4</sub>)] E<sub>ex</sub>",
    "= (R<sub>1</sub>R<sub>3</sub> − R<sub>2</sub>R<sub>4</sub>)/"
    "[(R<sub>1</sub> + R<sub>2</sub>)(R<sub>3</sub> + R<sub>4</sub>)] E<sub>ex</sub>",
    "e<sub>o</sub> = [(R<sub>1</sub> + ΔR<sub>1</sub>)"
    "(R<sub>3</sub> + ΔR<sub>3</sub>) − (R<sub>2</sub> + ΔR<sub>2</sub>)"
    "(R<sub>4</sub> + ΔR<sub>4</sub>)] / "
    "[(R<sub>1</sub> + ΔR<sub>1</sub> + R<sub>2</sub> + ΔR<sub>2</sub>)"
    "(R<sub>3</sub> + ΔR<sub>3</sub> + R<sub>4</sub> + ΔR<sub>4</sub>)] E<sub>ex</sub>",
    "= [R<sub>1</sub>R<sub>3</sub>(1 + ΔR<sub>1</sub>/R<sub>1</sub>)"
    "(1 + ΔR<sub>3</sub>/R<sub>3</sub>) − R<sub>2</sub>R<sub>4</sub>"
    "(1 + ΔR<sub>2</sub>/R<sub>2</sub>)(1 + ΔR<sub>4</sub>/R<sub>4</sub>)] / "
    "[(R<sub>1</sub> + ΔR<sub>1</sub> + R<sub>2</sub> + ΔR<sub>2</sub>)"
    "(R<sub>3</sub> + ΔR<sub>3</sub> + R<sub>4</sub> + ΔR<sub>4</sub>)] E<sub>ex</sub>",
    "≅ [R<sub>1</sub>R<sub>3</sub>(1 + ΔR<sub>1</sub>/R<sub>1</sub> + "
    "ΔR<sub>3</sub>/R<sub>3</sub>) − R<sub>2</sub>R<sub>4</sub>"
    "(1 + ΔR<sub>2</sub>/R<sub>2</sub> + ΔR<sub>4</sub>/R<sub>4</sub>)] / "
    "[(R<sub>1</sub> + ΔR<sub>1</sub> + R<sub>2</sub> + ΔR<sub>2</sub>)"
    "(R<sub>3</sub> + ΔR<sub>3</sub> + R<sub>4</sub> + ΔR<sub>4</sub>)] E<sub>ex</sub>",
    "e<sub>o</sub> ≅ R<sub>1</sub>R<sub>3</sub>[(ΔR<sub>1</sub>/R<sub>1</sub>) − "
    "(ΔR<sub>2</sub>/R<sub>2</sub>) + (ΔR<sub>3</sub>/R<sub>3</sub>) − "
    "(ΔR<sub>4</sub>/R<sub>4</sub>)] / "
    "[(R<sub>1</sub> + R<sub>2</sub>)(R<sub>3</sub> + R<sub>4</sub>)] E<sub>ex</sub>",
    "= R<sub>1</sub>R<sub>3</sub>[(ΔR<sub>1</sub>/R<sub>1</sub>) − "
    "(ΔR<sub>2</sub>/R<sub>2</sub>) + (ΔR<sub>3</sub>/R<sub>3</sub>) − "
    "(ΔR<sub>4</sub>/R<sub>4</sub>)] / "
    "[R<sub>1</sub>R<sub>3</sub>(1 + R<sub>2</sub>/R<sub>1</sub>)"
    "(1 + R<sub>4</sub>/R<sub>3</sub>)] E<sub>ex</sub>",
    "e<sub>o</sub> = [(ΔR<sub>1</sub>/R<sub>1</sub>) − "
    "(ΔR<sub>2</sub>/R<sub>2</sub>) + (ΔR<sub>3</sub>/R<sub>3</sub>) − "
    "(ΔR<sub>4</sub>/R<sub>4</sub>)] / [(1 + r)(1 + (1/r))] E<sub>ex</sub>",
    "e<sub>o</sub> = [r/(1 + r)²](ΔR<sub>1</sub>/R<sub>1</sub> − "
    "ΔR<sub>2</sub>/R<sub>2</sub> + ΔR<sub>3</sub>/R<sub>3</sub> − "
    "ΔR<sub>4</sub>/R<sub>4</sub>) E<sub>ex</sub>",
    "F<sub>eff</sub> = mg − F<sub>sb</sub>",
    "R<sub>eff</sub> = R<sub>sh</sub> + R<sub>r</sub>",
    "T = F<sub>eff</sub> · R<sub>eff</sub>",
    "τ = TD/J = 16T/(πD³)  (3.11)",
    "σ<sub>1</sub> = −σ<sub>2</sub> = τ<sub>xz</sub> = 16T/(πD³)  (3.12)",
    "ε<sub>1</sub> = (1/E)(σ<sub>1</sub> − νσ<sub>2</sub>) = "
    "16T/(πD³) [(1 + ν)/E]",
    "ε<sub>2</sub> = (1/E)(σ<sub>2</sub> − νσ<sub>1</sub>) = "
    "16T/(πD³) [(1 + ν)/E]",
    "ΔR/R = λε",
    "ΔR<sub>1</sub>/R<sub>1</sub> = −ΔR<sub>2</sub>/R<sub>2</sub> = "
    "ΔR<sub>3</sub>/R<sub>3</sub> = −ΔR<sub>4</sub>/R<sub>4</sub> = "
    "[16T/(πD³)][(1 + ν)/E]λ",
    "e<sub>o</sub> = [16T/(πD³)][(1 + ν)/E]λ E<sub>ex</sub>",
    "T = [πD³E/(16(1 + ν)λE<sub>ex</sub>)] e<sub>o</sub>  (3.13)",
    "S = e<sub>o</sub>/T = 16(1 + ν)λE<sub>ex</sub>/(πD³E)",
    "T<sub>max</sub> = πD³S<sub>τ</sub>/16",
    "(e<sub>o</sub>/E<sub>ex</sub>)<sub>max</sub> = "
    "S<sub>τ</sub>λ(1 + ν)/E",
    "S<sub>τ</sub> = 4.14 × 10⁸ N/m² ; E = 2.068 × 10¹¹ N/m² ; ν = 0.3 ; λ = 2",
    "(e<sub>o</sub>/E<sub>ex</sub>)<sub>max</sub> = 5.2 mV/V",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "biến dạng · hệ số cảm biến · tỷ lệ Poisson · piezo-resistance · "
                "cầu Wheatstone · cảm biến tải · cột chịu tải · dàn công xôn · "
                "bù nhiệt độ · độ nhạy · khoảng đo · mô-men · phanh Prony · "
                "vòng trượt · telemetry</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> strain · "
            "gauge factor · Poisson’s ratio · piezo-resistance · Wheatstone "
            "bridge · load cell · column load cell · cantilever beam · "
            "temperature compensation · sensitivity · range · torque · "
            "Prony brake · slip ring · telemetry</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF "
            "− 20: PDF trang 39 là trang mở đầu chương mang số 3. Chương có "
            "31 tiêu đề `h4`, 14 hình, 1 bảng thành phần với 8 dòng vật liệu, "
            "72 nhóm phương trình và 1 bài toán. Giữ nguyên `Wheastone` trong "
            "chú thích Hình 3.7, cụm `is cradled` trong chú thích Hình 3.8, "
            "ký hiệu `45º`, và sự không nhất quán giữa phương trình dùng b² "
            "và hình dùng h cho chiều cao dầm công xôn. Giữ các giá trị "
            "`10¹⁶`, `10²⁰ atoms/cm³`, `500 μΩm`, `3.47 mV/V`, `5.2 mV/V`, "
            "`5 KHz`, `10 MHz`, `100 to 150 KHz`, `2 cm × 1 cm`, `20 kN`, "
            "`120 Ω` và `2 × 10⁸ kN/m²`. Mọi dấu &amp; đều được thoát. Không "
            "có ký tự CJK, dấu &amp; trần, từ cấm tiếng Tây Ban Nha hay dấu "
            "tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.39 is "
        "the chapter opener carrying chapter number 3. The chapter has 31 "
        "`h4` headings, 14 figures, one composition table with 8 material "
        "rows, 72 displayed equation groups and one problem. Keep the "
        "`Wheastone` spelling in the Fig. 3.7 caption, `is cradled` in the "
        "Fig. 3.8 caption, the `45º` symbol, and the printed inconsistency "
        "between `b²` in the cantilever equations and `h` on the beam "
        "figure. Keep `10¹⁶`, `10²⁰ atoms/cm³`, `500 μΩm`, `3.47 mV/V`, "
        "`5.2 mV/V`, `5 KHz`, `10 MHz`, `100 to 150 KHz`, `2 cm × 1 cm`, "
        "`20 kN`, `120 Ω` and `2 × 10⁸ kN/m²`. Every ampersand is escaped. "
        "There are no CJK characters, no bare ampersands, no Spanish guard "
        "hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("3 — " + TITLE_VI, "3 — " + TITLE_EN)]
    b.append(h3("Chương 3 — Đo Biến dạng, Tải trọng và Mô-men",
                "Chapter 3 — Strain, Load, and Torque Measurement"))
    b.append(p("<b>Mục tiêu học tập:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("3.1 Giới thiệu", "3.1 Introduction"))
    b.append(p("Thiết kế cấu kiện chịu tải cho thiết bị và công trình cần "
               "thông tin về phân bố lực bên trong cấu kiện. Thiết kế trục cơ "
               "khí, bình áp lực và nhiều kết cấu đỡ phải xét đến khả năng "
               "chịu tải và độ võng cho phép. Mọi thiết kế cơ khí đều dựa trên "
               "mức ứng suất an toàn trong vật liệu. Phân tích ứng suất thực "
               "nghiệm được thực hiện bằng cách đo biến dạng của chi tiết khi "
               "chịu tải. Cảm biến biến dạng là thiết bị phù hợp cho phân tích "
               "ứng suất, nhưng cũng được dùng để chế tạo bộ chuyển đổi lực, "
               "mô-men, áp suất, lưu lượng và gia tốc."))

    b.append(h4("3.2 Cảm biến biến dạng", "3.2 Strain Gauge"))
    b.append(p("Xét một dây có chiều dài L và tiết diện A. Khi dây bị kéo dãn "
               "hoặc nén, điện trở thay đổi do thay đổi kích thước và do tính "
               "chất piezo-resistance của vật liệu, tức là điện trở suất ρ "
               "phụ thuộc vào biến dạng."))
    b.append(eq(EQ[0]))
    b.append(p("Trong đó ρ là điện trở suất của vật liệu dây."))

    b.append(h4("3.2.1 Suy ra hệ số cảm biến", "3.2.1 Derivation of the Gauge Factor"))
    b.append(eq(EQ[1]))
    b.append(eq(EQ[2]))
    b.append(eq(EQ[3]))
    b.append(eq(EQ[4]))
    b.append(p("Thể tích dây là"))
    b.append(eq(EQ[5]))
    b.append(p("Lấy vi phân:"))
    b.append(eq(EQ[6]))
    b.append(eq(EQ[7]))
    b.append(p("Cho hai biểu thức của ΔV bằng nhau:"))
    b.append(eq(EQ[8]))
    b.append(eq(EQ[9]))
    b.append(p("Thay vào phương trình điện trở:"))
    b.append(eq(EQ[10]))
    b.append(eq(EQ[11]))
    b.append(p("Chia cho phương trình (3.1):"))
    b.append(eq(EQ[12]))
    b.append(p("Hệ số cảm biến và thành phần piezo-resistance:"))
    b.append(eq(EQ[13]))
    b.append(eq(EQ[14]))
    b.append(p("Ở đây E là mô-đun đàn hồi và Π₁ là hệ số piezo-resistance dọc "
               "(có thể dương hoặc âm)."))

    b.append(h4("3.2.2 Cách chế tạo và thành phần vật liệu",
                "3.2.2 Implementation and Composition"))
    b.append(p("Cảm biến biến dạng được chế tạo dưới năm dạng: dây kim loại "
               "không dán, dây kim loại dán, lá kim loại dán, chất bán dẫn dán "
               "và chất bán dẫn khuếch tán. Thành phần vật liệu và hệ số cảm "
               "biến được liệt kê trong bảng sau."))
    b.append(table(("Cảm biến biến dạng", "Thành phần", "Hệ số cảm biến"),
                   COMP_ROWS))
    b.append(h4("3.2.3 Cảm biến lá kim loại dán", "3.2.3 Bonded Metal Foil Gauge"))
    b.append(p("Đây là bộ chuyển đổi được dùng rộng rãi nhất trong phân tích "
               "ứng suất. Màng kim loại được khắc theo quy trình tương tự mạch "
               "in và dán trên vật liệu nền. Các đầu mối được làm rộng hơn để "
               "giảm điện trở cục bộ và giảm độ nhạy ngang, như Hình 3.1."))
    b.append(fig(1, F.fig_f0301()))

    b.append(h4("3.2.4 Chiều dài cảm biến", "3.2.4 Gauge Length"))
    b.append(p("Chiều dài cảm biến cần được chọn phù hợp vì cảm biến lấy "
               "trung bình biến dạng trên toàn bộ chiều dài của nó. Biến dạng "
               "cần đo tại vị trí ứng suất lớn nhất; chọn sai chiều dài sẽ "
               "cho kết quả sai."))

    b.append(h4("3.2.5 Vật liệu nền", "3.2.5 Backing Material"))
    b.append(p("Vật liệu nền cách điện giữa lá kim loại và mẫu thử, truyền "
               "biến dạng tới cảm biến và tạo bề mặt dán. Vật liệu nền cần "
               "dải nhiệt độ rộng. Polyimide và phenol gia cố sợi thủy tinh "
               "là hai loại thường dùng."))

    b.append(h4("3.2.6 Chất kết dính", "3.2.6 Adhesive"))
    b.append(p("Lớp keo tạo liên kết cơ học và nhiệt giữa cảm biến và mẫu thử. "
               "Keo phải truyền chính xác biến dạng, có tính dẫn nhiệt và hệ "
               "số giãn nở phù hợp, đồng thời không co ngót hay giãn nở trong "
               "quá trình đông cứng. Có thể dùng epoxy, xi măng cellulose "
               "nitrate và xi măng gốc gốm."))

    b.append(h4("3.2.7 Cảm biến bán dẫn", "3.2.7 Semiconductor Strain Gauges"))
    b.append(p("Silicon là vật liệu cơ bản. Pha tạp boron tạo cảm biến loại p, "
               "pha tạp arsenic tạo cảm biến loại n. Điện trở loại p tăng khi "
               "chịu biến dạng kéo, còn loại n giảm. Điện trở suất của vật "
               "liệu bán dẫn là"))
    b.append(eq(EQ[15]))
    b.append(p("Nồng độ tạp chất thường nằm giữa 10¹⁶ và 10²⁰ atoms/cm³. Silicon "
               "loại p ở 10²⁰ atoms/cm³ có điện trở suất 500 μΩm, cao hơn nhiều "
               "so với đồng. Ưu điểm là hệ số cảm biến lớn, nhạy với micro "
               "strain và kích thước rất nhỏ; nhược điểm là nhạy nhiệt độ, phi "
               "tuyến tính, khó lắp đặt và suy giảm khi có độ ẩm."))

    b.append(h4("3.2.8 Mạch bù nhiệt độ", "3.2.8 Temperature Compensation Circuit"))
    b.append(p("Cảm biến biến dạng là thiết bị điện trở nên giá trị phụ thuộc "
               "nhiệt độ môi trường. Một cảm biến giả ở cùng nhiệt độ nhưng "
               "không chịu ứng suất có thể triệt tiêu ảnh hưởng này, như Hình "
               "3.2. Điện áp mất cân bằng của cầu khi đó không phụ thuộc vào "
               "nhiệt độ môi trường."))
    b.append(fig(2, F.fig_f0302()))

    b.append(h4("3.3 Cảm biến tải", "3.3 Load Cell"))
    b.append(h4("3.3.1 Giới thiệu", "3.3.1 Introduction"))
    b.append(p("Bộ chuyển đổi lực hoặc mô-men thường gồm một phần tử đàn hồi "
               "biến đại lượng cần đo thành độ lệch hoặc biến dạng. Hình dạng, "
               "kích thước, vật liệu của phần tử đàn hồi và cảm biến biến dạng "
               "quyết định các đặc tính tĩnh như khoảng đo, tính tuyến tính và "
               "độ nhạy. Bộ chuyển đổi lực gọi là load cell, bộ chuyển đổi "
               "mô-men gọi là torque cell. Các phần tử đàn hồi thường gặp có "
               "dạng cột, dầm, vòng và nhiều hình dạng đặc biệt."))

    b.append(h4("3.3.2 Cầu Wheatstone trong cảm biến tải",
                "3.3.2 Wheatstone Bridge Used in Load Cell"))
    b.append(p("Cầu Wheatstone trong Hình 3.3 chuyển thay đổi điện trở thành "
               "điện áp đầu ra. Khi cầu ban đầu cân bằng, điện áp eₒ xuất hiện "
               "nếu R₁, R₂, R₃ và R₄ thay đổi lần lượt một lượng ΔR₁, ΔR₂, "
               "ΔR₃ và ΔR₄."))
    b.append(eq(EQ[16]))
    b.append(fig(3, F.fig_f0303()))

    b.append(h4("3.3.3 Cảm biến tải dạng cột", "3.3.3 Column Type Load Cell"))
    b.append(p("Với cầu cân bằng ban đầu:"))
    b.append(eq(EQ[17]))
    b.append(eq(EQ[18]))
    b.append(eq(EQ[19]))
    b.append(p("Cảm biến tải dạng cột được cho trong Hình 3.4. Tải có thể là "
               "kéo hoặc nén. Cảm biến 1 và 3 chịu biến dạng dọc trục, cảm "
               "biến 2 và 4 chịu biến dạng ngang. Cả bốn cảm biến đều hoạt "
               "động, cho đầu ra cầu lớn hơn và bù thay đổi nhiệt độ môi "
               "trường."))
    b.append(eq(EQ[20]))
    b.append(eq(EQ[21]))
    b.append(fig(4, F.fig_f0304()))

    b.append(h4("3.3.4 Độ nhạy và khoảng đo", "3.3.4 Sensitivity and Range"))
    b.append(eq(EQ[22]))
    b.append(eq(EQ[23]))
    b.append(eq(EQ[24]))
    b.append(eq(EQ[25]))
    b.append(eq(EQ[26]))
    b.append(eq(EQ[27]))
    b.append(p("Cấu hình này có độ nhạy gấp 2(1 + ν) lần so với một cảm biến "
               "hoạt động đơn lẻ và tự động bù nhiệt độ vì cả bốn cảm biến ở "
               "cùng nhiệt độ."))
    b.append(eq(EQ[28]))
    b.append(eq(EQ[29]))
    b.append(eq(EQ[30]))
    b.append(eq(EQ[31]))
    b.append(p("Độ võng của cột khi đầy tải chỉ khoảng 0.025 mm đến 0.38 mm, "
               "nên tần số riêng không quan trọng. Để đạt độ chính xác cao "
               "cần bù nhiệt bổ sung như Hình 3.5: Rx bù hệ số nhiệt hơi khác "
               "nhau của điện trở, Ry bù sự phụ thuộc nhiệt độ của mô-đun "
               "đàn hồi và Rz là điện trở không nhạy nhiệt tạo độ nhạy mong "
               "muốn."))
    b.append(fig(5, F.fig_f0305()))

    b.append(h4("3.4 Cảm biến tải dạng dầm công xôn",
                "3.4 Cantilever Beam Type Load Cell"))
    b.append(p("Dầm công xôn trong Hình 3.6 được cố định một đầu và chịu tải ở "
               "đầu còn lại. Tất cả cảm biến đều đặt theo hướng dọc trục; cảm "
               "biến 1 và 3 bị kéo dãn, cảm biến 2 và 4 bị nén. Mạch cầu tương "
               "ứng được cho trong Hình 3.7."))
    b.append(fig(6, F.fig_f0306()))
    b.append(fig(7, F.fig_f0307()))
    b.append(p("Tải P sinh mô-men Px. Biến dạng tại các cảm biến là"))
    b.append(eq(EQ[32]))
    b.append(eq(EQ[33]))
    b.append(p("Thay vào biểu thức cầu mất cân bằng:"))
    b.append(eq(EQ[34]))
    b.append(eq(EQ[35]))
    b.append(eq(EQ[36]))
    b.append(eq(EQ[37]))
    b.append(p("Độ nhạy phụ thuộc hình dạng dầm, mô-đun đàn hồi, hệ số cảm "
               "biến và vị trí đặt tải."))
    b.append(eq(EQ[38]))
    b.append(eq(EQ[39]))
    b.append(eq(EQ[40]))

    b.append(h4("3.5 Cảm biến tải thông minh", "3.5 Intelligent Load Cells"))
    b.append(p("Cảm biến tải thông minh được tạo bằng cách thêm bộ vi điều "
               "khiển vào cảm biến tiêu chuẩn. Thiết bị có thể tính và hiển "
               "thị tổng chi phí từ khối lượng đo được nhờ lưu sẵn giá trên "
               "mỗi đơn vị khối lượng cho nhiều chất khác nhau."))

    b.append(h4("Phụ lục", "Appendix"))
    b.append(h4("A.1 Cầu Wheatstone cân bằng", "A.1 Balanced Wheatstone Bridge"))
    b.append(p("Để cầu cân bằng, các nút b và d phải cùng điện thế, tức eₒ = 0."))
    b.append(eq(EQ[41]))
    b.append(eq(EQ[42]))
    b.append(eq(EQ[43]))
    b.append(eq(EQ[44]))
    b.append(p("Nếu R₁ là điện trở chưa biết Rx thì"))
    b.append(eq(EQ[45]))
    b.append(p("Nếu Rx là cảm biến biến dạng, có thể thay R₂ bằng cảm biến giả "
               "để bù nhiệt độ, như Hình 3A.1."))
    b.append(fig(8, F.fig_f03a1()))

    b.append(h4("A.2 Cầu Wheatstone mất cân bằng",
                "A.2 Unbalanced Wheatstone Bridge"))
    b.append(p("Khi cầu mất cân bằng, các nút b và d không còn cùng điện thế."))
    b.append(eq(EQ[46]))
    b.append(eq(EQ[47]))
    b.append(eq(EQ[48]))
    b.append(eq(EQ[49]))
    b.append(eq(EQ[50]))
    b.append(p("Khi R₁R₃ = R₂R₄ ban đầu, cầu cân bằng và eₒ = 0. Giả sử tất cả "
               "điện trở thay đổi một lượng ΔR tương ứng:"))
    b.append(eq(EQ[51]))
    b.append(eq(EQ[52]))
    b.append(eq(EQ[53]))
    b.append(eq(EQ[54]))
    b.append(eq(EQ[55]))
    b.append(eq(EQ[56]))

    b.append(h4("3.6 Đo mô-men", "3.6 Torque Measurement"))
    b.append(h4("3.6.1 Giới thiệu", "3.6.1 Introduction"))
    b.append(p("Đo mô-men trên trục quay có ý nghĩa cơ bản để kiểm tra thiết kế "
               "chịu ứng suất cắt và để biết công suất truyền qua trục. Có ba "
               "phương pháp: đo lực phản ứng tại gối đỡ, phương pháp phanh "
               "Prony và đo biến dạng trên trục quay."))

    b.append(h4("3.6.2 Lực phản ứng tại gối đỡ trục",
                "3.6.2 Reaction Forces in Shaft Bearing"))
    b.append(p("Truyền mô-men qua trục gồm nguồn công suất và bộ hấp thụ công "
               "suất. Có thể đặt một đầu gối trên bệ nâng để đo lực phản ứng F "
               "và cánh tay đòn L; mô-men bằng FL, như Hình 3.8."))
    b.append(fig(9, F.fig_f0308()))

    b.append(h4("3.6.3 Phanh Prony", "3.6.3 Prony Brake"))
    b.append(p("Dây quanh trục, một đầu nối cân lò xo và đầu kia treo khối "
               "lượng m, như Hình 3.9. Lực hiệu dụng và bán kính hiệu dụng là"))
    b.append(eq(EQ[57]))
    b.append(eq(EQ[58]))
    b.append(eq(EQ[59]))
    b.append(fig(10, F.fig_f0309()))

    b.append(h4("3.6.4 Đo mô-men bằng cảm biến biến dạng",
                "3.6.4 Measurement of Torque by Strain Gauges"))
    b.append(p("Đây là phương pháp phổ biến nhất vì không gây mô-men ma sát "
               "làm nhiễu hệ thống. Phần tử cơ khí thường là trục tiết diện "
               "tròn với bốn cảm biến biến dạng như Hình 3.10."))
    b.append(fig(11, F.fig_f0310()))

    b.append(h4("3.6.5 Lắp cảm biến biến dạng",
                "3.6.5 Installation of Strain Gauges"))
    b.append(p("Bốn cảm biến được lắp trên hai đường xoắn 45° vuông góc. Cảm "
               "biến 1 và 3 nằm trên đường xoắn tay phải và bị kéo dãn; cảm "
               "biến 2 và 4 nằm trên đường xoắn tay trái và bị nén."))

    b.append(h4("3.6.6 Đầu ra cầu đo", "3.6.6 Bridge Output"))
    b.append(eq(EQ[60]))
    b.append(eq(EQ[61]))
    b.append(eq(EQ[62]))
    b.append(eq(EQ[63]))
    b.append(eq(EQ[64]))
    b.append(p("Khi nối bốn cảm biến vào cầu Wheatstone như Hình 3.11:"))
    b.append(eq(EQ[65]))
    b.append(eq(EQ[66]))
    b.append(eq(EQ[67]))
    b.append(eq(EQ[68]))
    b.append(eq(EQ[69]))
    b.append(eq(EQ[70]))
    b.append(eq(EQ[71]))
    b.append(fig(12, F.fig_f0311()))

    b.append(h4("3.6.7 Truyền dữ liệu từ cảm biến mô-men",
                "3.6.7 Data Transmission from Torque Cell"))
    b.append(p("Trục và bốn cảm biến quay tốc độ cao, nên cần truyền nguồn "
               "kích thích và tín hiệu đầu ra qua vòng trượt và chổi than hoặc "
               "qua telemetry."))
    b.append(h4("3.6.7.1 Phương pháp vòng trượt", "3.6.7.1 Slip Ring Method"))
    b.append(p("Vòng cách điện được lắp trên trục, chổi than đặt trong vỏ cố "
               "định nhờ ổ bi tốc độ cao. Nhược điểm là điện trở tiếp xúc giữa "
               "vòng và chổi thay đổi gây nhiễu cả nguồn kích thích và tín "
               "hiệu ra. Vòng hợp kim đồng-niken và chổi than than chì bạc "
               "được dùng để giảm nhiễu."))
    b.append(fig(13, F.fig_f0312()))
    b.append(h4("3.6.7.2 Hệ thống telemetry", "3.6.7.2 Telemetry System"))
    b.append(p("Một vòng đai tách đôi lồng qua trục chứa nguồn cầu, bộ điều "
               "chế, dao động điều khiển bằng điện áp (VCO) và ăn-ten. Điện áp "
               "mất cân bằng đi qua bộ điều chế độ rộng xung (PWM) điều chế "
               "sóng vuông biên độ không đổi 5 KHz. Sóng vuông làm thay đổi "
               "tần số tự do 10 MHz của VCO. Tín hiệu được phát qua ăn-ten "
               "quay và thu bằng ăn-ten vòng cố định. Nguồn cho cầu, PWM và "
               "VCO được cấp qua ghép cảm ứng bằng tín hiệu 100 to 150 KHz."))

    b.append(h4("Bài toán", "Problem"))
    b.append(ol([PROBLEM_VI]))
    b.append(fig(14, F.fig_f0313()))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2011 Wiley "
               "India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("3 — " + TITLE_EN, "3 — " + TITLE_EN)]
    b.append(h3("Chapter 3 — Strain, Load, and Torque Measurement",
                "Chapter 3 — Strain, Load, and Torque Measurement"))
    b.append(p("<b>Learning objectives:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("3.1 Introduction", "3.1 Introduction"))
    b.append(p("Design of a load-carrying component requires knowledge of the "
               "distribution of forces within that component. Proper design of "
               "mechanical shafts, pressure vessels and support structures "
               "must consider load-carrying capacity and allowable deflection. "
               "Mechanical design is based on a safe stress level in the "
               "material. Experimental stress analysis measures the deformation "
               "of a part under load. The strain gauge is a suitable device for "
               "stress analysis and is also used to build force, torque, "
               "pressure, flow and acceleration transducers."))

    b.append(h4("3.2 Strain Gauge", "3.2 Strain Gauge"))
    b.append(p("Consider a wire of length L and cross-sectional area A. If the "
               "wire is stretched or compressed, its resistance changes both "
               "because of dimensional change and because of piezo-resistance, "
               "the dependence of resistivity rho on strain."))
    b.append(eq(EQ[0]))
    b.append(p("where rho is the resistivity of the wire material."))

    b.append(h4("3.2.1 Derivation of the Gauge Factor",
                "3.2.1 Derivation of the Gauge Factor"))
    b.append(eq(EQ[1]))
    b.append(eq(EQ[2]))
    b.append(eq(EQ[3]))
    b.append(eq(EQ[4]))
    b.append(p("The volume of the wire is"))
    b.append(eq(EQ[5]))
    b.append(p("Differentiating gives"))
    b.append(eq(EQ[6]))
    b.append(eq(EQ[7]))
    b.append(p("Equating the two expressions for volume change:"))
    b.append(eq(EQ[8]))
    b.append(eq(EQ[9]))
    b.append(p("Substituting into the resistance relation:"))
    b.append(eq(EQ[10]))
    b.append(eq(EQ[11]))
    b.append(p("Dividing by Eq. (3.1):"))
    b.append(eq(EQ[12]))
    b.append(p("The gauge factor and piezo-resistance component are"))
    b.append(eq(EQ[13]))
    b.append(eq(EQ[14]))
    b.append(p("Here E is the modulus of elasticity and Pi-one is the "
               "longitudinal piezo-resistance coefficient, which may be "
               "positive or negative."))

    b.append(h4("3.2.2 Implementation and Composition",
                "3.2.2 Implementation and Composition"))
    b.append(p("Strain gauges are implemented as unbonded wire, bonded wire, "
               "bonded foil, bonded semiconductor and diffused semiconductor "
               "devices. Composition and gauge factor are listed below."))
    b.append(table(("Strain gauge", "Composition", "Gauge factor"), COMP_ROWS))
    b.append(h4("3.2.3 Bonded Metal Foil Gauge",
                "3.2.3 Bonded Metal Foil Gauge"))
    b.append(p("This is the most widely used transducer for stress analysis. "
               "A photo-etched metal foil pattern, produced much like a printed "
               "circuit board, is installed on a backing material. Thick end "
               "turns reduce local resistance and transverse sensitivity, as "
               "shown in Fig. 3.1."))
    b.append(fig(1, F.fig_f0301()))

    b.append(h4("3.2.4 Gauge Length", "3.2.4 Gauge Length"))
    b.append(p("Gauge length must be chosen carefully because the strain gauge "
               "averages strain over its whole length. Strain is to be measured "
               "where stress is maximum, and an improper length gives erroneous "
               "results."))

    b.append(h4("3.2.5 Backing Material", "3.2.5 Backing Material"))
    b.append(p("The backing electrically isolates the gauge from the specimen, "
               "transmits strain to the sensor and provides the bonding surface. "
               "It should have a wide temperature range. Polyimide and glass-"
               "reinforced phenolic are commonly used."))

    b.append(h4("3.2.6 Adhesive", "3.2.6 Adhesive"))
    b.append(p("The adhesive provides mechanical and thermal coupling. It must "
               "transmit strain accurately, conduct heat suitably and neither "
               "shrink nor expand during curing, or a pseudo strain appears. "
               "Epoxies, cellulose nitrate cement and ceramic-based cements are "
               "typical adhesives."))

    b.append(h4("3.2.7 Semiconductor Strain Gauges",
                "3.2.7 Semiconductor Strain Gauges"))
    b.append(p("Silicon is the basic material. Boron doping gives p-type gauges "
               "and arsenic doping gives n-type gauges. Resistance of p-type "
               "gauges rises with tensile strain while n-type resistance falls. "
               "The resistivity of a semiconductor is"))
    b.append(eq(EQ[15]))
    b.append(p("Impurity concentration typically lies between 10¹⁶ and "
               "10²⁰ atoms/cm³. P-type silicon at 10²⁰ atoms/cm³ has "
               "500 μΩm, far above copper. Advantages include a high gauge "
               "factor, usefulness for micro strain and small sensor size. "
               "Disadvantages are high temperature sensitivity, non-linearity, "
               "mounting difficulty and deterioration in moisture."))

    b.append(h4("3.2.8 Temperature Compensation Circuit",
                "3.2.8 Temperature Compensation Circuit"))
    b.append(p("A strain gauge is resistive, so its value depends on ambient "
               "temperature. A dummy gauge at the same temperature but free "
               "from stress cancels this effect, as shown in Fig. 3.2. The "
               "bridge unbalance voltage then becomes independent of ambient "
               "temperature."))
    b.append(fig(2, F.fig_f0302()))

    b.append(h4("3.3 Load Cell", "3.3 Load Cell"))
    b.append(h4("3.3.1 Introduction", "3.3.1 Introduction"))
    b.append(p("Force and torque transducers usually contain an elastic member "
               "that converts the measured quantity into deflection or strain. "
               "The shape, size and material of that member and the strain "
               "gauges determine static characteristics such as range, "
               "linearity and sensitivity. Force transducers are called load "
               "cells and torque transducers torque cells. Common elastic "
               "members are columns, beams, rings and special shapes."))

    b.append(h4("3.3.2 Wheatstone Bridge Used in Load Cell",
                "3.3.2 Wheatstone Bridge Used in Load Cell"))
    b.append(p("The Wheatstone bridge in Fig. 3.3 converts a resistance change "
               "to output voltage. With an initially balanced bridge, an output "
               "eo develops when R1, R2, R3 and R4 change by ΔR1, ΔR2, ΔR3 and "
               "ΔR4 respectively."))
    b.append(eq(EQ[16]))
    b.append(fig(3, F.fig_f0303()))

    b.append(h4("3.3.3 Column Type Load Cell",
                "3.3.3 Column Type Load Cell"))
    b.append(p("For the initially balanced bridge:"))
    b.append(eq(EQ[17]))
    b.append(eq(EQ[18]))
    b.append(eq(EQ[19]))
    b.append(p("A simple column load cell is shown in Fig. 3.4. Load can be "
               "tensile or compressive. Gauges 1 and 3 are axial; gauges 2 and "
               "4 are transverse. All four gauges are active, giving a larger "
               "bridge output and insensitivity to ambient temperature."))
    b.append(eq(EQ[20]))
    b.append(eq(EQ[21]))
    b.append(fig(4, F.fig_f0304()))

    b.append(h4("3.3.4 Sensitivity and Range",
                "3.3.4 Sensitivity and Range"))
    b.append(eq(EQ[22]))
    b.append(eq(EQ[23]))
    b.append(eq(EQ[24]))
    b.append(eq(EQ[25]))
    b.append(eq(EQ[26]))
    b.append(eq(EQ[27]))
    b.append(p("This arrangement gives 2(1 + nu) times the sensitivity of a "
               "single active gauge and compensates temperature because all "
               "four gauges share the same temperature."))
    b.append(eq(EQ[28]))
    b.append(eq(EQ[29]))
    b.append(eq(EQ[30]))
    b.append(eq(EQ[31]))
    b.append(p("Full-load deflection of a column cell is only 0.025 mm to "
               "0.38 mm because of its high stiffness, so natural frequency is "
               "not critical. High accuracy needs the extra compensation of "
               "Fig. 3.5: Rx offsets slightly different temperature "
               "coefficients, Ry compensates the temperature dependence of "
               "elastic modulus and Rz sets the desired sensitivity."))
    b.append(fig(5, F.fig_f0305()))

    b.append(h4("3.4 Cantilever Beam Type Load Cell",
                "3.4 Cantilever Beam Type Load Cell"))
    b.append(p("The cantilever in Fig. 3.6 is fixed at one end and loaded at "
               "the other. All gauges are axial; gauges 1 and 3 elongate and "
               "gauges 2 and 4 compress. The bridge is shown in Fig. 3.7."))
    b.append(fig(6, F.fig_f0306()))
    b.append(fig(7, F.fig_f0307()))
    b.append(p("The load produces moment Px. Strain at the gauges is"))
    b.append(eq(EQ[32]))
    b.append(eq(EQ[33]))
    b.append(p("Substituting into the unbalanced bridge expression:"))
    b.append(eq(EQ[34]))
    b.append(eq(EQ[35]))
    b.append(eq(EQ[36]))
    b.append(eq(EQ[37]))
    b.append(p("Sensitivity depends on beam shape, Young’s modulus, gauge "
               "factor and the point of load application."))
    b.append(eq(EQ[38]))
    b.append(eq(EQ[39]))
    b.append(eq(EQ[40]))

    b.append(h4("3.5 Intelligent Load Cells", "3.5 Intelligent Load Cells"))
    b.append(p("Adding a microcontroller to a standard cell creates an "
               "intelligent load cell. It can compute and display total cost "
               "from measured weight using stored cost per unit weight for "
               "many substances, making the instrument very flexible."))

    b.append(h4("Appendix", "Appendix"))
    b.append(h4("A.1 Balanced Wheatstone Bridge",
                "A.1 Balanced Wheatstone Bridge"))
    b.append(p("For balance, nodes b and d must be at the same potential, so eo is zero."))
    b.append(eq(EQ[41]))
    b.append(eq(EQ[42]))
    b.append(eq(EQ[43]))
    b.append(eq(EQ[44]))
    b.append(p("If R1 is the unknown resistance Rx, then"))
    b.append(eq(EQ[45]))
    b.append(p("When Rx is the strain gauge, replacing R2 by a dummy gauge gives "
               "ambient temperature compensation, as in Fig. 3A.1."))
    b.append(fig(8, F.fig_f03a1()))

    b.append(h4("A.2 Unbalanced Wheatstone Bridge",
                "A.2 Unbalanced Wheatstone Bridge"))
    b.append(p("When the bridge is unbalanced, nodes b and d are not at the "
               "same potential."))
    b.append(eq(EQ[46]))
    b.append(eq(EQ[47]))
    b.append(eq(EQ[48]))
    b.append(eq(EQ[49]))
    b.append(eq(EQ[50]))
    b.append(p("With R1R3 = R2R4 initially the bridge is balanced and eo is "
               "zero. If all resistances change by their respective increments:"))
    b.append(eq(EQ[51]))
    b.append(eq(EQ[52]))
    b.append(eq(EQ[53]))
    b.append(eq(EQ[54]))
    b.append(eq(EQ[55]))
    b.append(eq(EQ[56]))

    b.append(h4("3.6 Torque Measurement", "3.6 Torque Measurement"))
    b.append(h4("3.6.1 Introduction", "3.6.1 Introduction"))
    b.append(p("Measuring applied torque on a rotating shaft is fundamental "
               "for adequate design against shear stress and for knowing the "
               "power transmitted. There are three methods: reaction force in "
               "cradled bearings, the Prony brake and strain in the rotating "
               "shaft."))

    b.append(h4("3.6.2 Reaction Forces in Shaft Bearing",
                "3.6.2 Reaction Forces in Shaft Bearing"))
    b.append(p("Torque transmission includes a power source and a power "
               "absorber. Cradling one bearing and measuring reaction force F "
               "with arm length L gives torque FL, as in Fig. 3.8."))
    b.append(fig(9, F.fig_f0308()))

    b.append(h4("3.6.3 Prony Brake", "3.6.3 Prony Brake"))
    b.append(p("A rope is wound round the shaft, one end attached to a spring "
               "balance and the other carrying mass m, as in Fig. 3.9. The "
               "effective force and radius are"))
    b.append(eq(EQ[57]))
    b.append(eq(EQ[58]))
    b.append(eq(EQ[59]))
    b.append(fig(10, F.fig_f0309()))

    b.append(h4("3.6.4 Measurement of Torque by Strain Gauges",
                "3.6.4 Measurement of Torque by Strain Gauges"))
    b.append(p("This is the most common method because it introduces no "
               "friction torque. The mechanical element is usually a circular "
               "shaft with four strain gauges, as in Fig. 3.10."))
    b.append(fig(11, F.fig_f0310()))

    b.append(h4("3.6.5 Installation of Strain Gauges",
                "3.6.5 Installation of Strain Gauges"))
    b.append(p("The four gauges are mounted on two perpendicular 45 degree "
               "helices. Gauges 1 and 3 are on the right-hand helix under "
               "elongation; gauges 2 and 4 are on the left-hand helix under "
               "compression."))

    b.append(h4("3.6.6 Bridge Output", "3.6.6 Bridge Output"))
    b.append(eq(EQ[60]))
    b.append(eq(EQ[61]))
    b.append(eq(EQ[62]))
    b.append(eq(EQ[63]))
    b.append(eq(EQ[64]))
    b.append(p("With the four gauges connected as in Fig. 3.11:"))
    b.append(eq(EQ[65]))
    b.append(eq(EQ[66]))
    b.append(eq(EQ[67]))
    b.append(eq(EQ[68]))
    b.append(eq(EQ[69]))
    b.append(eq(EQ[70]))
    b.append(eq(EQ[71]))
    b.append(fig(12, F.fig_f0311()))

    b.append(h4("3.6.7 Data Transmission from Torque Cell",
                "3.6.7 Data Transmission from Torque Cell"))
    b.append(p("The shaft and gauges rotate at high speed, so bridge excitation "
               "and output must pass through slip rings and brushes or through "
               "telemetry."))
    b.append(h4("3.6.7.1 Slip Ring Method", "3.6.7.1 Slip Ring Method"))
    b.append(p("Insulated rings are mounted on the shaft and brushes sit in a "
               "stationary case with high-speed bearings between them. Varying "
               "contact resistance introduces noise in both excitation and "
               "output. Copper-nickel alloy rings and silver-graphite brushes "
               "reduce the noise."))
    b.append(fig(13, F.fig_f0312()))
    b.append(h4("3.6.7.2 Telemetry System", "3.6.7.2 Telemetry System"))
    b.append(p("A split collar fits over the shaft and carries the bridge "
               "supply, modulator, voltage-controlled oscillator and antenna. "
               "The unbalance voltage passes through a pulse-width modulator "
               "that modulates a constant-amplitude 5 KHz square wave. The "
               "square wave varies the 10 MHz free-running frequency of the "
               "VCO, which is transmitted through the rotating antenna and "
               "received by a stationary loop antenna. Bridge power, PWM and "
               "VCO are fed by inductive coupling from a 100 to 150 KHz signal."))

    b.append(h4("Problem", "Problem"))
    b.append(ol([PROBLEM_EN]))
    b.append(fig(14, F.fig_f0313()))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 Wiley "
               "India Pvt. Ltd.</i>"))
    return "".join(b)
