# -*- coding: utf-8 -*-
"""Shared data for FII Unit 7 (Flowmeter): objectives, equations, problems, notes."""
from fii_common import eq, note

PAGES_SRC = 34
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Flowmeter"
TITLE_VI = "Lưu lượng kế"

HI_EN = [
    "Principle of operation of a differential pressure flowmeter.",
    "Orifice meter.",
    "Venturi meter.",
    "Discharge co-efficient.",
    "Pressure tapping.",
    "Pipe bending near the differential pressure flowmeter.",
    "Pressure recovery.",
    "The principle of working of pitot tube.",
    "Advantage and disadvantage of elbow meter.",
    "Rotameter as a linear sensor.",
    "Principle of operation of open channel meter (weir).",
    "Magnetic pickup.",
    "Turbine flowmeter with direct electrical output.",
    "Principle of operation of electromagnetic flowmeter.",
    "Type of pipe used.",
    "Magnetic field excitation for the flowmeter.",
    "Its advantages and disadvantages.",
    "Principle of operation of ultrasonic flowmeter.",
    "The working principle of hot-wire anemometer (both constant temperature and constant current type).",
]
HI_VI = [
    "Nguyên lý hoạt động của lưu lượng kế chênh áp.",
    "Lưu lượng kế lỗ khoan.",
    "Lưu lượng kế Venturi.",
    "Hệ số lưu lượng.",
    "Điểm lấy áp.",
    "Đoạn ống cong gần lưu lượng kế chênh áp.",
    "Phục hồi áp suất.",
    "Nguyên lý hoạt động của ống pitot.",
    "Ưu điểm và nhược điểm của lưu lượng kế khuỷu.",
    "Rotameter như một cảm biến tuyến tính.",
    "Nguyên lý hoạt động của lưu lượng kế kênh hở (đập).",
    "Bộ thu từ tính.",
    "Lưu lượng kế tuabin với đầu ra điện trực tiếp.",
    "Nguyên lý hoạt động của lưu lượng kế điện từ.",
    "Loại ống được sử dụng.",
    "Kích thích từ trường cho lưu lượng kế.",
    "Ưu điểm và nhược điểm của nó.",
    "Nguyên lý hoạt động của lưu lượng kế siêu âm.",
    "Nguyên lý hoạt động của nhiệt kế dây nóng (cả loại nhiệt độ không đổi và loại dòng không đổi).",
]

COMMON_EN = [
    "Differential pressure meters", "Variable area meters",
    "Positive-displacement meters", "Turbine flowmeters",
    "Electromagnetic flowmeters", "Vortex-shedding flowmeters",
    "Ultrasonic flowmeters", "Cross-correlation flowmeters",
    "Laser Doppler flowmeters",
]
COMMON_VI = [
    "Lưu lượng kế chênh áp", "Lưu lượng kế diện tích thay đổi",
    "Lưu lượng kế thể tích dương", "Lưu lượng kế tuabin",
    "Lưu lượng kế điện từ", "Lưu lượng kế rụng xoáy",
    "Lưu lượng kế siêu âm", "Lưu lượng kế tương quan chéo",
    "Lưu lượng kế Laser Doppler",
]

# 78 displayed equation lines, in printed order. Indices 0-12 belong to
# sections 7.1-7.5, 13-46 to 7.6-7.11, and 47-77 to 7.12-7.13 and problems.
EQ = [
    "Re = VDρ/η",
    "A<sub>1</sub> = πD<sup>2</sup>/4",
    "A<sub>2</sub> = πd<sup>2</sup>/(4 × 0.99)",
    "(7.1) P<sub>1</sub>/ρ + v<sub>1</sub><sup>2</sup>/2 + gZ<sub>1</sub> = "
    "P<sub>2</sub>/ρ + v<sub>2</sub><sup>2</sup>/2 + gZ<sub>2</sub>",
    "(7.2) (P<sub>1</sub> − P<sub>2</sub>)/ρ = "
    "(v<sub>2</sub><sup>2</sup> − v<sub>1</sub><sup>2</sup>)/2",
    "(7.3) Q<sub>th</sub> = A<sub>2</sub>√[2(P<sub>1</sub> − P<sub>2</sub>)/ρ]"
    "/√[1 − (A<sub>2</sub>/A<sub>1</sub>)<sup>2</sup>]",
    "(7.4) Q<sub>act</sub> = C A<sub>2</sub>√[2(P<sub>1</sub> − P<sub>2</sub>)/ρ]"
    "/√(1 − β<sup>4</sup>)",
    "(7.5) P<sub>0</sub>/ρ + v<sub>0</sub><sup>2</sup>/2 + gZ<sub>0</sub> = "
    "P/ρ + v<sup>2</sup>/2 + gZ",
    "(7.6) v = √[2(P<sub>1</sub> − P<sub>2</sub>)/ρ]",
    "v ∝ √ΔP",
    "ΔP = 0.6 v<sup>2</sup>",
    "ΔP = 60 Pa, ΔP/P<sub>2</sub> = 6 × 10<sup>−4</sup>",
    "ΔP = 6 × 10<sup>3</sup> Pa, ΔP/P<sub>2</sub> = 6 × 10<sup>−2</sup>",
    "(7.7) P<sub>i</sub>/ρ + v<sub>i</sub><sup>2</sup>/2 + gZ<sub>i</sub> = "
    "P<sub>o</sub>/ρ + v<sub>o</sub><sup>2</sup>/2 + gZ<sub>o</sub>",
    "(7.8) Q = A v = C A √[2(P<sub>o</sub> − P<sub>i</sub>)/ρ "
    "+ 2g(Z<sub>i</sub> − Z<sub>o</sub>)]",
    "(7.9) Q = K(A<sub>t</sub> − A<sub>b</sub>)",
    "[1 − (A<sub>b</sub>/A<sub>t</sub>)<sup>2</sup>] ≈ 1",
    "K ≅ C<sub>d</sub>√[2gV<sub>b</sub>(ρ<sub>b</sub> − ρ<sub>f</sub>)/ρ<sub>b</sub>]/A<sub>b</sub>",
    "Q = K<sub>1</sub> + K<sub>2</sub>x",
    "(7.10) V<sub>1</sub><sup>2</sup>/2g + H = V<sub>2</sub><sup>2</sup>/2g + (H − h)",
    "(7.11) V<sub>2</sub> ≈ √(2gh)",
    "(7.12) Q<sub>theoretical</sub> = ∫<sub>0</sub><sup>H</sup>√(2gh) L dh "
    "= (2/3)√(2g) L H<sup>3/2</sup>",
    "(7.13) Q<sub>actual</sub> = (2/3)C<sub>D</sub>√(2g) L H<sup>3/2</sup>",
    "(7.14) Q<sub>theoretical</sub> = (8/15)√(2g) tan(θ/2) H<sup>5/2</sup>",
    "(7.15) Q<sub>actual</sub> = (4/15)C<sub>D</sub>√(2g) (L/H) H<sup>5/2</sup>",
    "ℜ = mmf/φ",
    "mmf = ℜ × φ",
    "e = −dφ/dt",
    "φ<sub>T</sub> = mφ = mmf/ℜ",
    "φ<sub>T</sub>(θ) = α + β cos(nθ)",
    "e = −dφ<sub>T</sub>/dt = −(dφ<sub>T</sub>/dθ)(dθ/dt)",
    "dφ<sub>T</sub>/dθ = −nβ sin(nθ)",
    "θ = ωt, dθ/dt = ω",
    "e = βnω sin(nωt)",
    "(7.16) e = βnk<sub>1</sub>Q sin(nk<sub>1</sub>Q t)",
    "V<sub>T</sub> = ∫<sub>0</sub><sup>T</sup> Q dt",
    "N = ∫<sub>0</sub><sup>T</sup> f dt = ∫<sub>0</sub><sup>T</sup> kQ dt = kV<sub>T</sub>",
    "ω = k<sub>1</sub>Q",
    "Q/u = A",
    "A = πD<sup>2</sup>/4 − πd<sup>2</sup>/4 − nhtd/2",
    "tan α = ωh/u",
    "tan α = ω<sub>1</sub>/(Q/A<sub>h</sub>) = k<sub>1</sub>A<sub>h</sub>/Q",
    "f = nk<sub>1</sub>Q/(2π) = M<sub>f</sub>Q",
    "e = BLV Volt",
    "B = μH",
    "μ = μ<sub>r</sub>μ<sub>0</sub>",
    "e = (e<sub>1</sub> + e<sub>3</sub> + e<sub>5</sub>)/2 − (e<sub>2</sub> + e<sub>4</sub>)/2",
    "f<sub>t</sub> − f<sub>r</sub> = 2v f<sub>t</sub> cosθ/c",
    "t<sub>f</sub> = l/(c + v cosθ)",
    "t<sub>r</sub> = l/(c − v cosθ)",
    "δt = t<sub>r</sub> − t<sub>f</sub> = 2vl cosθ/(c<sup>2</sup> − v<sup>2</sup>cos<sup>2</sup>θ)",
    "F<sub>f</sub> = 1/t<sub>f</sub> = (c + v cosθ)/l",
    "F<sub>r</sub> = 1/t<sub>r</sub> = (c − v cosθ)/l",
    "δf = F<sub>f</sub> − F<sub>r</sub> = 2v cosθ/l",
    "v = l δf/(2 cosθ)",
    "(7.17) I<sup>2</sup>R<sub>W0</sub> = U(v<sub>0</sub>)A(T<sub>W0</sub> − T<sub>F</sub>)",
    "(7.18) MC dT<sub>W</sub>/dt = I<sup>2</sup>R<sub>W</sub> − U(v)A(T<sub>W</sub> − T<sub>F</sub>)",
    "U(v<sub>0</sub>) = a + bv<sub>0</sub>",
    "a, b = f(d, k, ρ, η)",
    "I → I<sub>0</sub> + ΔI",
    "T<sub>W</sub> → T<sub>W0</sub> + ΔT",
    "R<sub>W</sub> → R<sub>W0</sub> + ΔR<sub>W</sub>",
    "U(v) → U(v<sub>0</sub>) + σΔv",
    "σ = ∂U/∂v|<sub>v0</sub>",
    "MC dΔT/dt + U(v<sub>0</sub>)AΔT + I<sub>0</sub><sup>2</sup>ΔR<sub>W</sub> = "
    "I<sub>0</sub><sup>2</sup>ΔR<sub>W</sub> + AσΔv(T<sub>W0</sub> − T<sub>F</sub>) + U(v<sub>0</sub>)AΔT",
    "MC dΔT/dt + [U(v<sub>0</sub>)A − I<sub>0</sub><sup>2</sup>K<sub>T</sub>]ΔT = "
    "I<sub>0</sub>K<sub>I</sub>ΔI + Aσ(T<sub>W0</sub> − T<sub>F</sub>)Δv",
    "ΔR<sub>W</sub> = K<sub>T</sub>ΔT<sub>W</sub>",
    "ΔT/τ<sub>v</sub> + ΔT = (K<sub>I</sub>/K<sub>v</sub>)ΔI + (K<sub>v</sub>/R<sub>v</sub>)Δv",
    "τ<sub>v</sub> = MC/[U(v<sub>0</sub>)A − I<sub>0</sub><sup>2</sup>K<sub>T</sub>]",
    "K<sub>T</sub>′ = K<sub>T</sub>/[1 − I<sub>0</sub><sup>2</sup>K<sub>T</sub>/(U(v<sub>0</sub>)A)]",
    "K<sub>I</sub>′ = K<sub>I</sub>/[1 − I<sub>0</sub><sup>2</sup>K<sub>T</sub>/(U(v<sub>0</sub>)A)]",
    "e<sub>0</sub>/Δv = K<sub>v</sub>′ K<sub>A</sub>K<sub>B</sub>R<sub>0</sub>"
    "(1 + sτ<sub>v</sub>)/(1 + sτ<sub>v</sub>′)",
    "K<sub>v</sub>′ = K<sub>v</sub>/[1 − I<sub>0</sub><sup>2</sup>K<sub>T</sub>/(U(v<sub>0</sub>)A)]",
    "τ<sub>v</sub>′ = R<sub>0</sub>C/(1 + K<sub>v</sub>′K<sub>A</sub>K<sub>B</sub>R<sub>0</sub>)",
    "Y = 1 − [0.41 + 0.35β<sup>4</sup>](Δp/γp<sub>1</sub>)",
    "C<sub>d</sub> = 0.990 − 0.02(d/D)<sup>4</sup>",
    "φ<sub>T</sub> = 4.637 + 0.92 cos(6θ) milliwebers",
    "f = SQ/[(π/4)D<sup>3</sup>(d/D)(1 − 1.4 d/D)]",
]

PROBLEM_EN = [
    "Water flows through a pipe of diameter 0.1 m with an orifice hole of 0.05 m and "
    "vena-contracta taps. The mercury manometer head is 0.25 m. Water temperature is "
    "35°C, manometer temperature 24°C and standard temperature 15°C. Densities are "
    "ρ<sub>35</sub> = 997, ρ<sub>24</sub> = 994 and ρ<sub>15</sub> = 999.8 kg/m<sup>3</sup>; "
    "μ<sub>35</sub> = 0.06 poise, with 1 poise = 0.1 N-s/m<sup>2</sup>. Find the flow rate.",
    "Hydrogen flows in a 0.05 m pipe at p = 9.6 × 10<sup>4</sup> kg/m<sup>2</sup> and "
    "20°C. The measured flow is 0.493 m<sup>3</sup>/min with a 55 cm mercury manometer. "
    "Take γ = 1.4, μ = 0.003 poise and R = 28.81 m/°C. Use "
    "Y = 1 − [0.41 + 0.35β<sup>4</sup>](Δp/γp<sub>1</sub>).",
    "A venturi has D = 0.20 m and Q<sub>max</sub> = 2136 m<sup>3</sup>/min. For throat "
    "diameters of 0.10, 0.12 and 0.14 m, (a) find the differential pressure at maximum "
    "flow, given as 918 kg/m<sup>2</sup>, and (b) find the accurate differential pressure "
    "using C<sub>d</sub> = 0.990 − 0.02(d/D)<sup>4</sup>.",
    "For a flow of Q<sub>max</sub> = 3.7859 kg/s = 0.0037859 m<sup>3</sup>/s with "
    "Re ≥ 10<sup>5</sup>, ρ = 1000 kg/m<sup>3</sup> and μ = 0.0116 poise = 0.00116 Pa-s, "
    "determine the differential pressure and check the Reynolds number.",
    "A pitot tube in a pipe of D = 0.18 m gives Δp = 310 Pa for air with ρ = 6 kg/m<sup>3</sup> "
    "and μ = 5.0 × 10<sup>−3</sup> Pa-s. Find (a) the mean velocity, (b) the maximum mass "
    "flow rate and (c) the Reynolds number.",
    "A turbine flowmeter has six blades with ω = 4.2 × 10<sup>4</sup>Q, Q in m<sup>3</sup>/s, "
    "and φ<sub>T</sub> = 4.637 + 0.92 cos(6θ) mWb. For Q = 0.22 × 10<sup>−3</sup> to "
    "3.74 × 10<sup>−3</sup> m<sup>3</sup>/s, find the amplitude and frequency at minimum "
    "and maximum flow.",
    "For the Doppler shift ultrasonic flowmeter of Fig. 7.35, two 2.4 MHz crystals are "
    "at 45° to the pipe. With v = 10 m/s and c = 10<sup>3</sup> m/s, find the received "
    "frequency and the required low-pass cut-off frequency.",
    "The zero-flow transit time is 1.2 ms and the measured differential time is 115 μs at "
    "30°. Take c = 500 m/s. Find the velocity and its change when c changes by ±2%.",
    "An electromagnetic flowmeter has B = 1.4 T peak, amplifier gain 10, input resistance "
    "2.2 MΩ and internal resistance 200 kΩ. With D = 0.1 m, find (a) the velocity for a "
    "4 V peak-to-peak output and (b) the percentage change for a 10% conductivity increase.",
    "For vortex shedding take S = 0.2 (0.20 ≤ S ≤ 0.21), Re from 300 to 150,000, D = 0.15 m "
    "and Q = 0.1 to 1.32 m<sup>3</sup>/s. Find the correct throat diameter d and the maximum "
    "frequency. Use f = SQ/[(π/4)D<sup>3</sup>(d/D)(1 − 1.4 d/D)].",
    "In Problem 10, L = 0.15 m and V = 0.5 m/sec. Frequency fluctuations are upto 110 Hz. "
    "Check whether the meter of Fig. 7.36 is suitable.",
    "For the U-tube ABCD of Fig. 7.37, length 1.2 m and ω = 4π rad/s, with water at "
    "v = 1.5 m/s and tube diameter 0.15 m, find the forces on AB and CD and show that "
    "the torque is proportional to mass flow rate.",
]
PROBLEM_VI = [
    "Nước chảy trong ống đường kính 0,1 m có lỗ khoan 0,05 m và điểm lấy áp vena-contracta. "
    "Cột thủy ngân cao 0,25 m. Nhiệt độ nước 35°C, nhiệt độ đồng hồ 24°C và nhiệt độ chuẩn "
    "15°C. Khối lượng riêng ρ<sub>35</sub> = 997, ρ<sub>24</sub> = 994 và ρ<sub>15</sub> = "
    "999,8 kg/m<sup>3</sup>; μ<sub>35</sub> = 0,06 poise, với 1 poise = 0,1 N-s/m<sup>2</sup>. "
    "Hãy tìm lưu lượng.",
    "Hydro chảy trong ống 0,05 m ở p = 9,6 × 10<sup>4</sup> kg/m<sup>2</sup> và 20°C. "
    "Lưu lượng đo được là 0,493 m<sup>3</sup>/phút với cột thủy ngân 55 cm. Lấy γ = 1,4, "
    "μ = 0,003 poise và R = 28,81 m/°C. Dùng Y = 1 − [0,41 + 0,35β<sup>4</sup>](Δp/γp<sub>1</sub>).",
    "Một ống Venturi có D = 0,20 m và Q<sub>max</sub> = 2136 m<sup>3</sup>/phút. Với đường "
    "kính họng 0,10; 0,12 và 0,14 m, (a) tìm chênh áp tại lưu lượng cực đại, cho là 918 "
    "kg/m<sup>2</sup>, và (b) tìm chênh áp chính xác dùng C<sub>d</sub> = 0,990 − 0,02(d/D)<sup>4</sup>.",
    "Với lưu lượng Q<sub>max</sub> = 3,7859 kg/s = 0,0037859 m<sup>3</sup>/s, Re ≥ 10<sup>5</sup>, "
    "ρ = 1000 kg/m<sup>3</sup> và μ = 0,0116 poise = 0,00116 Pa-s, hãy xác định chênh áp "
    "và kiểm tra số Reynolds.",
    "Một ống pitot trong ống D = 0,18 m cho Δp = 310 Pa với không khí có ρ = 6 kg/m<sup>3</sup> "
    "và μ = 5,0 × 10<sup>−3</sup> Pa-s. Hãy tìm (a) vận tốc trung bình, (b) lưu lượng khối "
    "lớn nhất và (c) số Reynolds.",
    "Một lưu lượng kế tuabin có sáu cánh với ω = 4,2 × 10<sup>4</sup>Q, Q tính bằng m<sup>3</sup>/s, "
    "và φ<sub>T</sub> = 4,637 + 0,92 cos(6θ) mWb. Với Q = 0,22 × 10<sup>−3</sup> đến "
    "3,74 × 10<sup>−3</sup> m<sup>3</sup>/s, hãy tìm biên độ và tần số tại lưu lượng nhỏ "
    "nhất và lớn nhất.",
    "Với lưu lượng kế siêu âm dịch Doppler của Hình 7.35, hai tinh thể 2,4 MHz đặt ở 45° "
    "so với ống. Với v = 10 m/s và c = 10<sup>3</sup> m/s, hãy tìm tần số thu được và tần "
    "số cắt bộ lọc thấp cần dùng.",
    "Thời gian truyền khi không chảy là 1,2 ms và chênh thời gian đo được là 115 μs ở 30°. "
    "Lấy c = 500 m/s. Hãy tìm vận tốc và độ thay đổi của nó khi c thay đổi ±2%.",
    "Một lưu lượng kế điện từ có B = 1,4 T đỉnh, hệ số khuếch đại 10, điện trở vào 2,2 MΩ "
    "và điện trở trong 200 kΩ. Với D = 0,1 m, hãy tìm (a) vận tốc cho đầu ra 4 V đỉnh-đỉnh "
    "và (b) phần trăm thay đổi khi độ dẫn tăng 10%.",
    "Với sự rụng xoáy lấy S = 0,2 (0,20 ≤ S ≤ 0,21), Re từ 300 đến 150.000, D = 0,15 m và "
    "Q = 0,1 đến 1,32 m<sup>3</sup>/s. Hãy tìm đường kính họng đúng d và tần số lớn nhất. "
    "Dùng f = SQ/[(π/4)D<sup>3</sup>(d/D)(1 − 1,4 d/D)].",
    "Trong Bài toán 10, L = 0,15 m và V = 0,5 m/s. Dao động tần số lên tới 110 Hz. Hãy kiểm "
    "tra xem đồng hồ trong Hình 7.36 có phù hợp không.",
    "Với ống chữ U ABCD trong Hình 7.37, dài 1,2 m và ω = 4π rad/s, nước chảy ở v = 1,5 m/s "
    "và đường kính ống 0,15 m, hãy tìm lực trên AB và CD và chứng minh mô-men tỉ lệ với "
    "lưu lượng khối.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "lưu lượng kế chênh áp · lỗ khoan · ống Venturi · hệ số lưu lượng · "
                "điểm lấy áp · số Reynolds · ống pitot · lưu lượng kế khuỷu · rotameter · "
                "đập · tachogenerator · lưu lượng kế tuabin · lưu lượng kế điện từ · "
                "siêu âm · Doppler · thời gian truyền · nhiệt kế dây nóng · dòng không đổi · "
                "nhiệt độ không đổi</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> differential pressure "
            "flowmeter · orifice meter · Venturi meter · discharge co-efficient · pressure "
            "tap · Reynolds number · pitot tube · elbow meter · rotameter · weir · "
            "variable reluctance tachogenerator · turbine flowmeter · electromagnetic "
            "flowmeter · ultrasonic flowmeter · Doppler shift · transit time · hot-wire "
            "anemometer · constant current · constant temperature</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 111 là trang mở đầu chương mang số 7. Chương có 37 hình, "
            "78 dòng phương trình trình bày riêng, 47 tiêu đề `h4` và 12 bài toán. "
            "Giữ nguyên các cách diễn đạt `discharge co-efficient`, `Reynold number`, "
            "`flow straightners`, `polyterafluroethylene (PTFE)`, `axisystemetic "
            "profiles`, `Current diagram of constant temperature type`, `For an example` "
            "và `upto`. Lớp văn bản bị đảo thứ tự ở trang mở đầu và ở các chú thích "
            "Hình 7.16/7.15 cùng 7.37/7.36; bản dựng sắp xếp lại theo thứ tự in. "
            "Không có ký tự CJK, dấu &amp; trần, từ cấm tiếng Tây Ban Nha hay dấu "
            "tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.111 is the "
        "chapter opener carrying chapter number 7. The chapter has 37 figures, "
        "78 displayed equation lines, 47 `h4` headings and 12 problems. Keep the "
        "printed expressions `discharge co-efficient`, `Reynold number`, "
        "`flow straightners`, `polyterafluroethylene (PTFE)`, `axisystemetic "
        "profiles`, `Current diagram of constant temperature type`, `For an example` "
        "and `upto`. The text layer scrambles the chapter opener and the Fig. 7.16/7.15 "
        "and Fig. 7.37/7.36 caption order; the build restores printed order. "
        "Every ampersand is escaped. There are no CJK characters, no bare ampersands, "
        "no Spanish guard hits and no Vietnamese leakage into the English prose."
    )


def _eqs(b, *idxs):
    for i in idxs:
        b.append(eq(EQ[i]))
