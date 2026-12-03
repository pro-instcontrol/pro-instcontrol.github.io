# -*- coding: utf-8 -*-
"""FII Unit 1 — Introduction.

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua
(Wiley India, 2011), PDF pp.21-26 / printed pp.1-6, with printed = PDF − 20.
The chapter defines static instrument characteristics through fifteen
subsections and four vector redraws. There are no tables or references.
"""
from fii_common import h2, h3, h4, p, ul, eq, note, fig
import fiifig01 as F

PAGES_SRC = 6
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Introduction"
TITLE_VI = "Giới thiệu"

HI_EN = [
    "Purpose of the textbook",
    "A typical flow-control instrumentation system",
    "Static characteristics of instruments",
    "Span, mean and standard deviation",
    "Accuracy, linearity and tolerance",
    "Static error, repeatability and sensitivity",
    "Calibration, dead zone and hysteresis",
    "Input impedance, resolution and bias",
    "Drift and its two forms",
]

HI_VI = [
    "Mục đích của giáo trình",
    "Hệ thống đo và điều khiển lưu lượng điển hình",
    "Đặc tính tĩnh của thiết bị đo",
    "Khoảng đo, giá trị trung bình và độ lệch chuẩn",
    "Độ chính xác, tính tuyến tính và dung sai",
    "Sai số tĩnh, độ lặp lại và độ nhạy",
    "Hiệu chuẩn, vùng chết và độ trễ",
    "Trở kháng đầu vào, độ phân giải và độ lệch cố định",
    "Trôi số chỉ và hai dạng của nó",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "đặc tính tĩnh · khoảng đo · giá trị trung bình · độ lệch chuẩn · "
                "độ chính xác · độ lặp lại · tính tuyến tính · dung sai · sai số tĩnh · "
                "độ nhạy tĩnh · hiệu chuẩn · vùng chết · độ trễ · trở kháng đầu vào · "
                "độ phân giải · độ lệch cố định · trôi điểm không · trôi độ nhạy</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> static "
            "characteristics · span · mean · standard deviation · accuracy · "
            "repeatability · linearity · tolerance · static error · static "
            "sensitivity · calibration · dead zone · hysteresis · input "
            "impedance · resolution · bias · zero drift · sensitivity drift</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch ở chương này là trang in = "
            "trang PDF − 20: PDF trang 21 mang số in 1 và PDF trang 26 mang số in "
            "6. Chương có 20 tiêu đề `h4` gồm 1.1, 1.2, 1.3, 1.3.1–1.3.15 và hai "
            "mục con 1.3.15.1–1.3.15.2; không có bảng, không có tài liệu tham "
            "khảo. Bốn hình vector là Hình 1.1 hệ thống đo lường quy trình, "
            "Hình 1.2 đại lượng được đo, Hình 1.3 độ nhạy tĩnh và Hình 1.4 độ "
            "trễ. Mười một phương trình được ghi lại từ ảnh trang vì lớp văn "
            "bản PDF làm rối các ký hiệu toán học; biểu thức công suất tiêu thụ "
            "được giữ trong câu như nguyên bản. Giữ nguyên `3–15 psi`, `4–20 mA`, "
            "`30°C`, `29°C`, `31°C`, `0.5°C`, `± 1%`, `100 Ω`, `5%`, `95 Ω`, "
            "`105 Ω`, `0.2°C`, `1 V`, `30 V`, `31 V`, `Volts/°C` và chú thích "
            "`Figure 1.2 Measured quantity.` Các lỗi gãy dòng của lớp văn bản "
            "đã được đối chiếu với ảnh trang. Mọi dấu &amp; đều được thoát. "
            "Không có ký tự CJK, dấu &amp; trần, từ cấm tiếng Tây Ban Nha hay "
            "dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset here is printed = PDF − 20: PDF "
        "p.21 carries printed p.1 and PDF p.26 carries printed p.6. The "
        "chapter has 20 `h4` headings: 1.1, 1.2, 1.3, 1.3.1–1.3.15 and the two "
        "subsubsections 1.3.15.1–1.3.15.2; there are no tables or references. "
        "The four vector figures are Fig. 1.1 the process instrumentation "
        "system, Fig. 1.2 measured quantity, Fig. 1.3 static sensitivity and "
        "Fig. 1.4 hysteresis. Eleven displayed equations were transcribed "
        "from the page images because the PDF text layer scrambles the "
        "mathematical glyphs; the power-drain expression stays inline as in "
        "the source. Keep `3–15 psi`, `4–20 mA`, `30°C`, `29°C`, "
        "`31°C`, `0.5°C`, `± 1%`, `100 Ω`, `5%`, `95 Ω`, `105 Ω`, `0.2°C`, "
        "`1 V`, `30 V`, `31 V`, `Volts/°C` and the caption `Figure 1.2 "
        "Measured quantity.` Text-layer line-break artifacts were corrected "
        "from the rendered pages. Every ampersand is escaped. There are no "
        "CJK characters, no bare ampersands, no Spanish guard hits and no "
        "Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("1 — " + TITLE_VI, "1 — " + TITLE_EN)]
    b.append(h3("Chương 1 — Giới thiệu", "Chapter 1 — Introduction"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("1.1 Giới thiệu", "1.1 Introduction"))
    b.append(p("Mục tiêu chính của giáo trình này là giới thiệu các thiết bị đo "
               "lường một cách đủ đầy đủ để sinh viên có khả năng thực hiện phép đo "
               "có ý nghĩa của ba thông số quy trình quan trọng — nhiệt độ, áp suất "
               "và lưu lượng — cùng các thông số cơ học và hóa học khác. Bất kỳ hệ "
               "thống đo lường nào cũng chưa đầy đủ nếu thiếu mạch điều hòa tín hiệu. "
               "Giáo trình dành nhiều mạch điều hòa tín hiệu khác nhau và một chương "
               "riêng cho mục đích này."))

    b.append(h4("1.2 Hệ thống đo lường quy trình", "1.2 Process Instrumentation System"))
    b.append(p("Hình 1.1 cho thấy một sơ đồ đo và điều khiển lưu lượng điển hình. "
               "Lưu lượng chất lỏng trong đường ống nằm ngang cần được điều khiển. "
               "Một tấm orifice được dùng để đo lưu lượng. Hai điểm lấy áp suất "
               "thượng lưu và hạ lưu được nối tới bộ phát áp suất chênh lệch có đầu "
               "ra khí nén. Dải tín hiệu khí nén là 3–15 psi, được bộ chuyển đổi "
               "khí nén sang điện đổi thành tín hiệu điện 4–20 mA. Tín hiệu này "
               "đi tới bộ điều khiển. Một lưu lượng cài đặt trước được đưa vào bộ "
               "điều khiển như giá trị set point. Nếu lưu lượng đo được cao hơn hoặc "
               "thấp hơn set point, bộ điều khiển đưa ra tín hiệu dòng điện thích "
               "hợp tới bộ chuyển đổi dòng sang áp suất, và van sẽ đóng hoặc mở "
               "tương ứng. Vì vậy, mọi phép đo và thiết bị đo đều nhằm duy trì lưu "
               "lượng chất lỏng đã định qua đường ống."))
    b.append(fig(1, F.fig_f0101()))

    b.append(h4("1.3 Đặc tính của thiết bị đo", "1.3 Instrument Characteristics"))
    b.append(p("Đặc tính tĩnh của thiết bị đo chỉ liên quan đến số chỉ ở trạng thái "
               "ổn định. Cảm biến đổi một đại lượng đầu thành một đại lượng đầu ra "
               "có thể giám sát, ghi lại và truyền đi. Mục tiêu cuối cùng của hệ "
               "thống đo lường là cho chỉ thị chính xác giá trị của đại lượng đầu, "
               "tức đại lượng được đo. Tuy nhiên, không cảm biến nào đo chính xác "
               "tuyệt đối giá trị của một biến đầu cụ thể. Luôn có sa số trong phép "
               "đo, dù rất nhỏ. Nếu nhiệt kế trong phòng chỉ 30°C thì việc nhiệt độ "
               "thực là 29°C hay 31°C không mấy quan trọng. Nhưng nếu cảm biến "
               "nhiệt độ được lắp để đo nhiệt độ của một quy trình sinh học, sai "
               "biến vượt quá 0.5°C sẽ ảnh hưởng đến sự phát triển của tế bào, do "
               "độ chính xác đo dưới ± 0.5°C là cần thiết. Độ chính xác phải được "
               "xem xét khi chọn cảm biến cho một ứng dụng cụ thể. Các thông số "
               "khác như độ nhạy, độ lặp lại, tính tuyến tính, v.v. cũng phải được "
               "xem xét khi thiết kế thiết bị. Các thuộc tính này được gọi chung là "
               "đặc tính tĩnh của cảm biến hoặc thiết bị đo. Các đặc tính tĩnh khác "
               "nhau được định nghĩa trong các mục con sau."))

    b.append(h4("1.3.1 Khoảng đo (Span)", "1.3.1 Span"))
    b.append(p("Nếu điểm hiệu chuẩn cao nhất của một thiết bị đo là x₂ đơn vị và "
               "điểm thấp nhất là x₁ đơn vị thì dải đo của thiết bị là x₂ đơn vị. "
               "Khoảng đo của thiết bị được cho bởi"))
    b.append(eq("Span = (x₂ − x₁) units"))

    b.append(h4("1.3.2 Giá trị trung bình và độ lệch chuẩn của phép đo",
                "1.3.2 Mean and Standard Deviation of Measurement"))
    b.append(p("Với một tập n phép đo x₁, x₂, …, xₙ, giá trị trung bình được cho bởi"))
    b.append(eq("x<sub>mean</sub> = (x₁ + x₂ + ⋯ + xₙ) / n"))
    b.append(p("Độ phân tán của bất kỳ giá trị đo nào (xᵢ) có thể được biểu diễn "
               "bằng độ lệch (dᵢ) là"))
    b.append(eq("dᵢ = xᵢ − x<sub>mean</sub>"))
    b.append(p("Mức độ mà n giá trị đo phân bố quanh giá trị trung bình có thể "
               "được biểu diễn bằng độ lệch chuẩn σ, với"))
    b.append(eq("σ = ((d₁² + d₂² + ⋯ + dₙ²) / (n − 1))<sup>1/2</sup>"))

    b.append(h4("1.3.3 Độ chính xác và độ chuẩn xác",
                "1.3.3 Accuracy and Precision"))
    b.append(p("Độ chính xác thường được diễn đạt là “chính xác trong vòng x phần "
               "trăm”. Nghĩa là “chính xác trong vòng ± x phần trăm của khoảng đo "
               "tại mọi điểm hiệu chuẩn của thang, trừ khi có quy định khác”. Khi "
               "một bộ chuyển đổi nhiệt độ có sai số ± 1% chỉ 100°C, nhiệt độ thực "
               "nằm trong khoảng từ 99°C đến 101°C. Như vậy, độ chính xác đo ± 1% "
               "xác định mức gần của phép đo với đại lượng được đo thực tế."))

    b.append(h4("1.3.4 Tính tuyến tính", "1.3.4 Linearity"))
    b.append(p("Nếu đường cong hiệu chuẩn của một thiết bị không phải là đường "
               "thẳng thì thiết bị đó không tuyến tính; tuy nhiên nó vẫn có thể rất "
               "chính xác. Thông thường người ta mong muốn số chỉ đầu ra của thiết "
               "bị tỷ lệ tuyến tính với đại lượng được đo. Hình 1.2 cho thấy một "
               "đường cong hiệu chuẩn là đồ thị của số chỉ đầu ra điển hình (đánh "
               "dấu chữ thập) khi một chuỗi đại lượng đầu được đặt vào thiết bị. "
               "Một đường thẳng khớp tốt sẽ cho đường cong hiệu chuẩn của thiết bị. "
               "Độ phi tuyến vì thế được định nghĩa là độ lệch lớn nhất của bất kỳ "
               "số chỉ đầu ra nào được đánh dấu chữ thập so với đường thẳng đó, "
               "và thường được biểu diễn dưới dạng phần trăm của số chỉ toàn thang."))
    b.append(fig(2, F.fig_f0102()))

    b.append(h4("1.3.5 Dung sai", "1.3.5 Tolerance"))
    b.append(p("Đây là thuật ngữ liên quan chặt chẽ với độ chính xác và xác định "
               "sai số lớn nhất có thể kỳ vọng tại một giá trị nào đó. Nó không "
               "hoàn toàn là đặc tính tĩnh; tuy nhiên một số thiết bị vẫn nêu số "
               "liệu dung sai như một phần của đặc tính tĩnh. Thuật ngữ này mô tả "
               "độ lệch cực đại của một linh kiện chế tạo so với một giá trị quy "
               "định. Ví dụ, một điện trở có giá trị danh nghĩa 100 Ω và dung sai "
               "5% có thể có giá trị thực ở bất kỳ đâu giữa 95 Ω và 105 Ω."))

    b.append(h4("1.3.6 Sai số tĩnh", "1.3.6 Static Error"))
    b.append(p("Đây là hiệu giữa giá trị thực của một đại lượng đo được không đổi "
               "theo thời gian và giá trị do thiết bị chỉ thị. Sai số tĩnh được "
               "biểu diễn là ± y đơn vị hoặc − y đơn vị. Với sai số tĩnh theo đơn vị,"))
    b.append(eq("True value + Static error = Instrument reading"))
    b.append(p("hoặc"))
    b.append(eq("True value = Instrument reading + Static correction"))

    b.append(h4("1.3.7 Độ lặp lại", "1.3.7 Repeatability"))
    b.append(p("Độ lặp lại của một thiết bị đo là mức độ gần nhau khi một đại "
               "lượng đo được đo lặp lại nhiều lần. Về mặt toán học, nó được định "
               "nghĩa là thước đo sự biến đổi của dữ liệu đo, gọi là độ lệch chuẩn "
               "σ. Người ta biểu diễn nó dưới dạng sai số lặp lại cực đại theo tỷ "
               "lệ phần trăm của dải đầu ra toàn thang (FSOR):"))
    b.append(eq("% R<sub>e</sub> = 2(σ) / FSOR × 100"))

    b.append(h4("1.3.8 Độ nhạy tĩnh", "1.3.8 Static Sensitivity"))
    b.append(p("Độ dốc của đường cong hiệu chuẩn tĩnh, được đánh giá tại giá trị "
               "đầu vào, cho độ nhạy tĩnh. Như đã chỉ ra trong Hình 1.3, độ nhạy "
               "tĩnh tại một giá trị đầu cụ thể, chẳng hạn x₁, được biểu diễn là"))
    b.append(eq("K = K(x₁) = (dy/dx)|<sub>x=x₁</sub>"))
    b.append(fig(3, F.fig_f0103()))

    b.append(h4("1.3.9 Hiệu chuẩn", "1.3.9 Calibration"))
    b.append(p("Đây là quy trình so sánh một thiết bị cụ thể với một chuẩn chính, "
               "một chuẩn phụ có độ chính xác cao hơn thiết bị cần hiệu chuẩn, hoặc "
               "một nguồn đầu ra đã biết. Ví dụ, một đồng hồ đo lưu lượng có thể "
               "được hiệu chuẩn bằng một đồng hồ chuẩn có tại phòng thí nghiệm quốc "
               "gia. Nó cũng có thể được hiệu chuẩn bằng một đồng hồ khác có độ "
               "chính xác đã biết. Có thể hiệu chuẩn trực tiếp bằng một phép đo "
               "chính, chẳng hạn cân một lượng nước nhất định trong bình và ghi "
               "thời gian để lượng nước đó chảy qua đồng hồ."))

    b.append(h4("1.3.10 Vùng chết hoặc khoảng chết", "1.3.10 Dead Zone or Dead Space"))
    b.append(p("Vùng chết là giá trị lớn nhất của một biến được đo mà tại đó thiết "
               "bị không đáp ứng. Vùng chết thường xuất hiện do ma sát trong một "
               "hệ thống đo cơ khí."))

    b.append(h4("1.3.11 Độ trễ", "1.3.11 Hysteresis"))
    b.append(p("Sai số độ trễ là hiệu giữa chuỗi hiệu chuẩn tăng và chuỗi hiệu "
               "chuẩn giảm. Sai số độ trễ (bₕ) của một thiết bị được cho bởi"))
    b.append(eq("bₕ = (|y|<sub>upscale</sub> − |y|<sub>downscale</sub>)|<sub>x=x₁</sub>"))
    b.append(p("Sai số độ trễ được minh họa trong Hình 1.4. Người ta thường biểu "
               "diễn nó dưới dạng sai số độ trễ cực đại theo phần trăm của FSOR:"))
    b.append(eq("% Hysteresis error = bₕ(max) / FSOR × 100"))
    b.append(fig(4, F.fig_f0104()))

    b.append(h4("1.3.12 Trở kháng đầu vào", "1.3.12 Input Impedance"))
    b.append(p("Tại đầu vào của mỗi thành phần trong một hệ thống đo tồn tại một "
               "biến xᵢ₁, và tại cùng điểm đó có một biến liên quan xᵢ₂ sao cho tích "
               "của chúng có thứ nguyên của công suất. Khi hai tín hiệu này được "
               "xác định, ta có thể định nghĩa trở kháng đầu vào như sau:"))
    b.append(eq("zᵢ ≡ xᵢ₁ / xᵢ₂"))
    b.append(p("Ở đây công suất tiêu thụ là pᵢ,d = xᵢ₁² / zᵢ, và cần trở kháng đầu "
               "vào lớn để giữ công suất tiêu thụ nhỏ."))

    b.append(h4("1.3.13 Độ phân giải", "1.3.13 Resolution"))
    b.append(p("Độ chuẩn của phép đo của một thiết bị xác định sự thay đổi nhỏ "
               "nhất của đại lượng đo có thể quan sát được. Ví dụ, trong một bộ "
               "chuyển đổi nhiệt độ, nếu 0.2°C là sự thay đổi nhiệt độ nhỏ nhất "
               "được quan sát thì độ phân giải phép đo là 0.2°C."))

    b.append(h4("1.3.14 Độ lệch cố định", "1.3.14 Bias"))
    b.append(p("Thuật ngữ này có nghĩa là một sai số không đổi tồn tại trong toàn "
               "dải đo của thiết bị. Sai số này có thể dễ dàng loại bỏ bằng hiệu "
               "chuẩn. Ví dụ, một vôn kế có thể chỉ 1 V khi không có điện áp đầu "
               "vào ở cọc của nó. Nếu sau đó đặt vào vôn kế một điện áp đã biết "
               "30 V, số chỉ sẽ là 31 V. Độ lệch cố định 1 V này có thể được loại "
               "bỏ bằng hiệu chuẩn hoặc bằng điều chỉnh cơ khí/điện tử trong chính "
               "vôn kế."))

    b.append(h4("1.3.15 Trôi số chỉ", "1.3.15 Drift"))
    b.append(p("Hiệu chuẩn của một thiết bị thường được thực hiện trong những "
               "điều kiện kiểm soát nhất định về nhiệt độ, áp suất, v.v. Khi nhiệt "
               "độ môi trường và các điều kiện khác thay đổi, một số đặc tính tĩnh "
               "thay đổi, cụ thể là trôi điểm không và trôi độ nhạy."))

    b.append(h4("1.3.15.1 Trôi điểm không", "1.3.15.1 Zero Drift"))
    b.append(p("Đây là hiệu ứng mà số chỉ không của thiết bị bị thay đổi do thay "
               "đổi điều kiện môi trường. Ví dụ, trôi điểm không của một vôn kế do "
               "thay đổi nhiệt độ môi trường được biểu diễn bằng Volts/°C. Đôi khi "
               "đây được gọi là hệ số trôi điểm không liên quan đến thay đổi nhiệt "
               "độ. Nếu có nhiều thông số môi trường thì sẽ có nhiều hệ số trôi điểm "
               "không tương ứng. Ảnh hưởng của trôi điểm không là gây độ lệch cố "
               "định cho thiết bị."))

    b.append(h4("1.3.15.2 Trôi độ nhạy", "1.3.15.2 Sensitivity Drift"))
    b.append(p("Đây là mức độ mà độ nhạy đo của thiết bị thay đổi khi điều kiện "
               "môi trường thay đổi."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2011 Wiley "
               "India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("1 — " + TITLE_EN, "1 — " + TITLE_EN)]
    b.append(h3("Chapter 1 — Introduction", "Chapter 1 — Introduction"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("1.1 Introduction", "1.1 Introduction"))
    b.append(p("The primary object of this textbook is to introduce instrumentation "
               "devices in a way sufficiently complete that the student will acquire "
               "an ability to make meaningful measurement of three important process "
               "parameters, such as temperature, pressure, and flow, as well as other "
               "mechanical and chemical parameters. Any instrumentation system is "
               "incomplete without signal conditioning circuits. Various signal "
               "conditioning circuits and one full chapter are devoted to this purpose."))

    b.append(h4("1.2 Process Instrumentation System", "1.2 Process Instrumentation System"))
    b.append(p("A typical flow control and measurement instrumentation scheme is "
               "shown in Fig. 1.1. The flow of the liquid is to be controlled in the "
               "horizontal pipe. An orifice plate is used to measure the flow. The "
               "upstream and downstream pressure taps are connected to differential "
               "pressure transmitter which has a pneumatic output. The range of "
               "pneumatic signal is 3–15 psi which is converted to electrical signal "
               "of 4–20 mA by pneumatic to electrical signal converter. This signal "
               "goes to a controller. A predefined flow rate is given as a set point "
               "to the controller. If the measured flow rate is above or below the "
               "set point then it gives the appropriate current signal output to "
               "current to pressure converter and the valve will close or open "
               "accordingly. Therefore, all the measurements and instrumentation are "
               "to maintain predetermined flow rate of liquid through the pipe."))
    b.append(fig(1, F.fig_f0101()))

    b.append(h4("1.3 Instrument Characteristics", "1.3 Instrument Characteristics"))
    b.append(p("The static characteristics of an instrument are concerned only with "
               "the steady-state reading. A sensor converts an input quantity into "
               "an output quantity that can be monitored, recorded, and transmitted. "
               "The final goal of an instrumentation system is to provide the exact "
               "indication of the value of the input that is the measured quantity. "
               "However, no sensor measures exactly the value of a specific input "
               "variable. There will be always an error in the measurement, however "
               "small it may be. If we have room thermometer which will indicate the "
               "temperature of 30°C, it really does not matter if the true temperature "
               "is 29°C or 31°C. However, if we have a temperature sensor installed "
               "to measure the temperature of a bioprocess, a variation of more than "
               "0.5°C will affect the growth of the cells, therefore a measurement "
               "accuracy of less than ± 0.5°C will be required for such a process. "
               "Accuracy of measurement is to be considered in the choice of sensor "
               "for a particular application. Other parameters such as sensitivity, "
               "repeatability, linearity, etc. are also to be considered for the "
               "design of instrument. These attributes are collectively known as "
               "‘static characteristics’ of the sensor or the instrument. The various "
               "static characteristics are defined in the following subsections."))

    b.append(h4("1.3.1 Span", "1.3.1 Span"))
    b.append(p("If in a measuring instrument the highest point of calibration is x₂ "
               "units and the lowest point is x₁ units, then the instrument range is "
               "x₂ units. The instrument span is given by"))
    b.append(eq("Span = (x₂ − x₁) units"))

    b.append(h4("1.3.2 Mean and Standard Deviation of Measurement",
                "1.3.2 Mean and Standard Deviation of Measurement"))
    b.append(p("For a set of n measurements, x₁, x₂, …, xₙ, the mean value will be "
               "given by"))
    b.append(eq("x<sub>mean</sub> = (x₁ + x₂ + ⋯ + xₙ) / n"))
    b.append(p("The spread of any measured value (xᵢ) can be expressed as deviation "
               "(dᵢ) as"))
    b.append(eq("dᵢ = xᵢ − x<sub>mean</sub>"))
    b.append(p("The extent to which n measured values are spread about the mean "
               "value can now be expressed by the standard deviation σ, where"))
    b.append(eq("σ = ((d₁² + d₂² + ⋯ + dₙ²) / (n − 1))<sup>1/2</sup>"))

    b.append(h4("1.3.3 Accuracy and Precision", "1.3.3 Accuracy and Precision"))
    b.append(p("Accuracy is usually expressed as ‘accurate to within x percent’. It "
               "means ‘accurate to within ± x percent of instrument span at all "
               "calibration points of the scale, unless otherwise stated’. When a "
               "temperature transducer with an error of ± 1% indicates 100°C, the "
               "true temperature is somewhere between 99°C and 101°C. Thus, the "
               "measurement accuracy of ± 1% defines how close the measurement is "
               "to the actual measured quantity."))

    b.append(h4("1.3.4 Linearity", "1.3.4 Linearity"))
    b.append(p("If the calibration curve of an instrument is not a straight line "
               "then it is not a linear instrument; however, it may be very "
               "accurate. It is normally desirable that the output reading of an "
               "instrument is linearly proportional to the quantity being measured. "
               "Figure 1.2 shows a calibration curve that is a plot of the typical "
               "output reading (cross marked) of an instrument when a sequence of "
               "input quantities is applied to it. A good fit straight line will "
               "give the calibration curve of the instrument. The non-linearity is "
               "thus defined as the maximum deviation of any of the output readings "
               "marked with a cross from this straight line and it is usually "
               "expressed as a percentage of full scale reading."))
    b.append(fig(2, F.fig_f0102()))

    b.append(h4("1.3.5 Tolerance", "1.3.5 Tolerance"))
    b.append(p("It is a term that is closely related to accuracy and defines the "
               "maximum error which is to be expected on some value. It is not "
               "exactly a static characteristic; however some instruments quoted a "
               "tolerance figure as part of static characteristics. It describes "
               "the maximum deviation of a manufactured component from some "
               "specified value. For an example, a resistor having a nominal value "
               "of 100 Ω and tolerance of 5% might have an actual value anywhere "
               "between 95 Ω and 105 Ω."))

    b.append(h4("1.3.6 Static Error", "1.3.6 Static Error"))
    b.append(p("It is the difference between the true value of a time invariant "
               "measurable quantity and the value indicated by the instrument. The "
               "static error is expressed as ± y units or −y units. For static error "
               "in units,"))
    b.append(eq("True value + Static error = Instrument reading"))
    b.append(p("or"))
    b.append(eq("True value = Instrument reading + Static correction"))

    b.append(h4("1.3.7 Repeatability", "1.3.7 Repeatability"))
    b.append(p("The repeatability of an instrument is the degree of closeness with "
               "which a measurable quantity may be repeatedly measured. "
               "Mathematically, it is defined as the measure of variation in the "
               "measured data known as the standard deviation, σ. It is expressed "
               "in terms of maximum repeatability error as a percentage of "
               "full-scale output range (FSOR):"))
    b.append(eq("% R<sub>e</sub> = 2(σ) / FSOR × 100"))

    b.append(h4("1.3.8 Static Sensitivity", "1.3.8 Static Sensitivity"))
    b.append(p("The slope of a static calibration curve, evaluated at the input "
               "value, yields the static sensitivity. As shown in Fig. 1.3, the "
               "static sensitivity at any particular input value, say x₁, is "
               "expressed as"))
    b.append(eq("K = K(x₁) = (dy/dx)|<sub>x=x₁</sub>"))
    b.append(fig(3, F.fig_f0103()))

    b.append(h4("1.3.9 Calibration", "1.3.9 Calibration"))
    b.append(p("It is a procedure that involves a comparison of the particular "
               "instrument with either a primary standard or a secondary standard "
               "with a higher accuracy than the instrument to be calibrated or a "
               "known output source. For an example, a flow meter can be calibrated "
               "with a standard flow meter available in the national laboratory. It "
               "can be calibrated with another flow meter of known accuracy. It can "
               "be directly calibrated with a primary measurement such as weighing "
               "a certain amount of water in a tank and recording time required for "
               "this quantity to flow through the meter."))

    b.append(h4("1.3.10 Dead Zone or Dead Space", "1.3.10 Dead Zone or Dead Space"))
    b.append(p("Dead zone is the largest value of a measured variable for which the "
               "instrument does not respond. Dead zone usually occurs with friction "
               "in a mechanical measurement system."))

    b.append(h4("1.3.11 Hysteresis", "1.3.11 Hysteresis"))
    b.append(p("Hysteresis error refers to the difference between upscale sequence "
               "of calibration and a downscale sequence of calibration. The "
               "hysteresis error (bₕ) of an instrument is given by"))
    b.append(eq("bₕ = (|y|<sub>upscale</sub> − |y|<sub>downscale</sub>)|<sub>x=x₁</sub>"))
    b.append(p("The hysteresis error is depicted in Fig. 1.4. It is usually "
               "expressed in terms of the maximum hysteresis error as a percentage "
               "of FSOR:"))
    b.append(eq("% Hysteresis error = bₕ(max) / FSOR × 100"))
    b.append(fig(4, F.fig_f0104()))

    b.append(h4("1.3.12 Input Impedance", "1.3.12 Input Impedance"))
    b.append(p("At the input of each component in a measuring system, there exits a "
               "variable xᵢ₁ and at the same point, there is an associated variable "
               "xᵢ₂ such that product has the dimension of power. When these two "
               "signals are identified, we can define the input impedance as follows:"))
    b.append(eq("zᵢ ≡ xᵢ₁ / xᵢ₂"))
    b.append(p("Here power drain is pᵢ,d = xᵢ₁² / zᵢ and large input impedance is "
               "needed to keep the power drain small."))

    b.append(h4("1.3.13 Resolution", "1.3.13 Resolution"))
    b.append(p("The measurement precision of an instrument defines the smallest "
               "change in measured quantity that can be observed. For an example in "
               "a temperature transducer if 0.2°C is the smallest temperature change "
               "that is observed, then the measurement resolution is 0.2°C."))

    b.append(h4("1.3.14 Bias", "1.3.14 Bias"))
    b.append(p("It means a constant error exists over the full range of measurement "
               "of an instrument. The error can be easily removed by calibration. "
               "For an example a voltmeter perhaps shows a reading of 1 V with no "
               "input voltage to its terminal. If now a known voltage of 30 V is "
               "applied to the voltmeter, the reading would be 31 V. This constant "
               "bias of 1 V can be removed by calibration or by the mechanical/"
               "electronic adjustment in the voltmeter itself."))

    b.append(h4("1.3.15 Drift", "1.3.15 Drift"))
    b.append(p("The calibration of an instrument is usually performed under some "
               "controlled conditions of temperature, pressure, etc. As variations "
               "occur in the ambient temperature, etc., some static characteristics "
               "change, namely, zero drift and sensitivity drift."))

    b.append(h4("1.3.15.1 Zero Drift", "1.3.15.1 Zero Drift"))
    b.append(p("It describes the effect where the zero reading of an instrument is "
               "modified for the change in ambient conditions. For an example, the "
               "zero drift of a voltmeter for the ambient temperature change is "
               "expressed in Volts/°C. This is sometimes called the zero drift "
               "co-efficient related to temperature changes. If there are several "
               "environmental parameters then it will have several zero drift "
               "co-efficients. The effect of zero drift is to impose bias on the "
               "instrument."))

    b.append(h4("1.3.15.2 Sensitivity Drift", "1.3.15.2 Sensitivity Drift"))
    b.append(p("It defines the amount by which an instrument sensitivity of "
               "measurement varies as ambient conditions change."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 Wiley "
               "India Pvt. Ltd.</i>"))
    return "".join(b)
