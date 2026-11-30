# -*- coding: utf-8 -*-
"""ABOK Unit 3 — Topic 3, Continuous Control.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 39-58
(printed pp. 29-48). All 17 printed figures, 12 numbered equations, both
tuning tables and the six references are reproduced here in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, ol, note, refs, eq, table, fig
import abokfig03 as F

PAGES_SRC = 20
BYLINE = "Harold Wade · ISA, 2006 (2nd ed.)"
TITLE_EN = "Continuous control"
TITLE_VI = "Điều khiển liên tục"

E1 = "m = K<sub>C</sub> ( e + (1/T<sub>I</sub>)∫e dt + T<sub>D</sub> de/dt )"
E2 = "K<sub>C</sub> = 100/PB ; PB = 100/K<sub>C</sub>"
E3 = ("e<sub>n</sub> = SP<sub>n</sub> − CV<sub>n</sub><br>"
      "S<sub>n</sub> = S<sub>n−1</sub> + e<sub>n</sub><br>"
      "m<sub>n</sub> = K<sub>C</sub> [ e<sub>n</sub> + (ΔT/T<sub>I</sub>) S<sub>n</sub> "
      "+ (T<sub>D</sub>/ΔT)(e<sub>n</sub> − e<sub>n−1</sub>) ]")
E4 = ("Δm<sub>n</sub> = K<sub>C</sub> [ (e<sub>n</sub> − e<sub>n−1</sub>) "
      "+ (ΔT/T<sub>I</sub>)e<sub>n</sub> "
      "+ (T<sub>D</sub>/ΔT)(e<sub>n</sub> − 2e<sub>n−1</sub> + e<sub>n−2</sub>) ]")
E5 = "m<sub>n</sub> = m<sub>n−1</sub> + Δm<sub>n</sub>"
E6 = "K<sub>CU</sub> = (4/π)(Δm/ΔCV)"
E7 = "1.5 ≤ P/T<sub>I</sub> ≤ 2.0"
E8 = "1.5 T<sub>I</sub> ≤ P ≤ 2.0 T<sub>I</sub>"
E9 = "0.5 P ≤ T<sub>I</sub> ≤ 0.67 P"
E10 = "C(s) = − A(s)/B(s)"
E11 = "D<sub>21</sub>(s) = − P<sub>21</sub>(s)/P<sub>22</sub>(s)"
E12 = "D<sub>12</sub>(s) = − P<sub>12</sub>(s)/P<sub>11</sub>(s)"

TABLE1 = [
    ("K<sub>C</sub>", "τ<sub>p</sub>/(K<sub>p</sub>T<sub>d</sub>)",
     "0.9 τ<sub>p</sub>/(K<sub>p</sub>T<sub>d</sub>)",
     "1.2 τ<sub>p</sub>/(K<sub>p</sub>T<sub>d</sub>)"),
    ("T<sub>I</sub>", "---", "3.33 T<sub>d</sub>", "2.0 T<sub>d</sub>"),
    ("T<sub>D</sub>", "---", "---", "0.5 T<sub>d</sub>"),
]
TABLE2 = [
    ("K<sub>C</sub>", "0.5 K<sub>CU</sub>", "0.45 K<sub>CU</sub>", "0.6 K<sub>CU</sub>"),
    ("T<sub>I</sub>", "---", "0.83 P<sub>U</sub>", "0.5 P<sub>U</sub>"),
    ("T<sub>D</sub>", "---", "---", "0.125 P<sub>U</sub>"),
]

REFERENCES = [
    "The Automation, Systems, and Instrumentation Dictionary, Fourth Edition. ISA, 2003.",
    "Shinskey, F.G. Process Control Systems: Application Design and Tuning. 4th Ed. "
    "McGraw-Hill, 1996.",
    "Wade, H.L. Basic and Advanced Regulatory Control: System Design and Application. "
    "ISA, 2004.",
    "Wade, H.L. “Inverted Decoupling, A Neglected Technique.” ISA Transactions, "
    "Vol. 36, No. 1. 1997.",
    "Wade, H.L. “Trial and error: An organized procedure.” InTech, May 2005.",
    "ISA-5.1-1984 (R1992), Instrumentation Symbols and Identification.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> điều khiển liên tục · vòng phản hồi · "
                "PID · P&amp;ID · ISA-5.1 · thời gian chết · FOPDT · Ziegler–Nichols · "
                "chỉnh định lambda · relay · tỉ lệ · tầng · trước nhìn · khử ghép · "
                "chọn lấn át · đặt lại ngoài · chuyển không va đập")
    return ("<b>Key terms in this unit.</b> continuous control · feedback loop · PID · "
            "P&amp;ID · ISA-5.1 · dead time · FOPDT · Ziegler–Nichols · lambda tuning · "
            "relay test · ratio · cascade · feedforward · decoupling · selector control · "
            "external reset · bumpless transfer")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> PDF trang 39 mang số in 29, nên trong toàn "
                "đơn vị này trang in = trang PDF − 10. Chủ đề 3 nằm dưới đầu đề phần in "
                "“BASIC CONTINUOUS CONTROL – I”. Mười bảy hình 3-1 đến 3-17 được dựng lại "
                "dạng vector đơn giản hóa; nhãn ký hiệu tiếng Anh trên hình được giữ nguyên. "
                "Phương trình 3-3 đánh số cho cả nhóm ba dòng trên trang in 35. Các phân số "
                "trong Bảng 3-1 được đọc từ hình trang in 37 vì lớp văn bản bị mất; Bảng 3-2 "
                "dùng dấu “---”. Giữ nguyên chỗ thiếu dấu cách trong “ISA-5.1-1984 (R1992) "
                "-Instrumentation…”, cách viết “15o” của nguyên bản, chữ “error” viết "
                "thường trong nhan đề tài liệu tham khảo 5 và dấu gạch ngang dài trong nhan đề "
                "hình 3-5. Các con số in — 3 đến 15 psi, 20.684 đến 103.42 kPa, 4 đến 20 mA, "
                "50 đến 500 m, 10 giây, 30%, 75% và 40 năm — đều được giữ.")
        return ("<b>Source quirks.</b> PDF p. 39 carries printed p. 29, so printed page = "
                "PDF page − 10 throughout this unit. Topic 3 sits under the printed part "
                "heading “BASIC CONTINUOUS CONTROL – I”. All 17 figures, 3-1 to 3-17, are "
                "redrawn as simplified vectors with the printed English tag letters intact. "
                "Equation 3-3 numbers a group of three lines on printed p. 35. The fractions "
                "in Table 3-1 were read from the image of printed p. 37 because the text "
                "layer loses them; Table 3-2 uses “---”. The missing space in "
                "“ISA-5.1-1984 (R1992) -Instrumentation…”, the printed “15o”, the "
                "lower-case “error” in reference 5 and the en dash in the Figure 3-5 "
                "caption are retained. All printed numbers are kept: 3 to 15 psi, 20.684 "
                "to 103.42 kPa, 4 to 20 mA, 50 to 500 m, 10 seconds, 30%, 75% and 40 years.")


def body_vi():
    b = [h2("3 — " + TITLE_VI, "3 — " + TITLE_EN)]
    b.append(h3("Chủ đề 3 — Điều khiển liên tục", "Topic 3 — Continuous Control"))
    b.append(p("<i>Tác giả: Harold Wade.</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(["Đặc tính quy trình", "Điều khiển phản hồi", "Chỉnh định bộ điều khiển",
                 "Điều khiển điều chỉnh nâng cao"]))

    b.append(h4("3.1 Giới thiệu", "3.1 Introduction"))
    b.append(p("Điều khiển liên tục là dạng điều khiển quy trình tự động trong đó thông tin "
               "— từ cảm biến và tới cơ cấu chấp hành — có thể nhận bất kì giá trị nào giữa "
               "giới hạn nhỏ nhất và lớn nhất. Ngược lại, điều khiển rời rạc thường có thông "
               "tin ở một trong hai trạng thái, chẳng hạn đóng–ngắt, mở–đóng hoặc chạy–dừng."))
    b.append(p("Điều khiển liên tục được tổ chức thành các vòng điều khiển phản hồi như Hình "
               "3-1. Ngoài quy trình được điều khiển, mỗi vòng gồm thiết bị cảm biến đo giá trị "
               "của biến được điều khiển, bộ điều khiển chứa logic điều khiển cùng giao diện "
               "người–máy, và cơ cấu chấp hành điều chỉnh tốc độ thêm hoặc bớt khối lượng, "
               "năng lượng hoặc thuộc tính khác có thể ảnh hưởng đến biến đó. Trong công nghệ "
               "mới, logic điều khiển có thể nằm ngay tại cảm biến hoặc tại cơ cấu chấp hành."))
    b.append(fig(1, F.fig_f301()))
    b.append(p("Điều khiển liên tục được dùng rộng rãi trong các ngành có sản phẩm là dòng "
               "liên tục, thường là chất lỏng, như lọc dầu, hóa chất và hóa dầu, phát điện "
               "và tiện ích đô thị. Nó cũng xuất hiện ở quy trình sản xuất theo mẻ, tấm, "
               "phôi hoặc dải liên tục trong dược phẩm, giấy và bột giấy, thép và dệt may. "
               "Ngay cả ngành rời rạc cũng dùng điều khiển liên tục, ví dụ bộ điều chỉnh "
               "nhiệt độ lò ủ hoặc điều khiển chuyển động trong robot."))
    b.append(p("Vì các thành phần của vòng có thể cách nhau 50 đến 500 m hoặc hơn, cần có "
               "cách truyền tín hiệu. Công nghệ khí nén sớm dùng 3 pound trên inch vuông "
               "(psi) — 20.684 kiloPascal (kPa) — cho giá trị nhỏ nhất và 15 psi (103.42 kPa) "
               "cho giá trị lớn nhất. Ngày nay truyền tín hiệu điện 4 đến 20 milliampere (mA) "
               "một chiều (DC) chiếm ưu thế, dù đang dần được thay bằng tín hiệu số dùng chung "
               "và truyền thông không dây. Bộ điều khiển có thể là thiết bị độc lập hoặc là "
               "thành phần dùng chung trong hệ thống điều khiển phân tán (DCS) hay bộ điều "
               "khiển logic lập trình được (PLC)."))
    b.append(p("Hệ thống điều khiển quy trình, cùng các chức năng đo lường và báo động, được "
               "biểu diễn bằng kí hiệu riêng trên sơ đồ đường ống và thiết bị (P&amp;ID). "
               "Hình 3-2 là ví dụ nhỏ cho một bộ trao đổi nhiệt; trên thực tế một P&amp;ID "
               "thường bao phủ nhiều thiết bị, phép đo và vòng điều khiển trên một hoặc nhiều "
               "khổ giấy lớn. Các kí hiệu, cách truyền tín hiệu và cách đặt mã thiết bị được "
               "định nghĩa trong ISA-5.1-1984 (R1992) -Instrumentation Symbols and "
               "Identification; Hình 3-3 cho thấy kí hiệu cho bộ điều khiển liên tục và thiết "
               "bị nói chung."))
    b.append(fig(2, F.fig_f302()))
    b.append(fig(3, F.fig_f303()))

    b.append(h4("3.2 Đặc tính quy trình", "3.2 Process Characteristics"))
    b.append(p("Để hiểu vòng phản hồi, trước hết phải hiểu đặc tính của quy trình được điều "
               "khiển. Hầu hết quy trình, bất kể ngành hay ứng dụng, đều có các đặc tính sau:"))
    b.append(ul([
        "Quy trình công nghiệp phi tuyến: chúng cho đáp ứng khác nhau ở các điểm làm việc khác nhau.",
        "Quy trình chịu nhiễu ngẫu nhiên do biến động nguyên liệu, ảnh hưởng môi trường và "
        "thay đổi hoặc hỏng hóc thiết bị.",
        "Hầu hết quy trình có thời gian chết: một tác động điều khiển không tạo phản hồi ngay lập tức.",
        "Nhiều quy trình tương tác: đầu ra của một bộ điều khiển có thể ảnh hưởng đến biến khác "
        "ngoài biến dự định.",
        "Hầu hết phép đo quy trình có nhiễu.",
        "Hầu hết quy trình là duy nhất; hai dây chuyền nhìn như nhau vẫn có đặc điểm riêng."]))
    b.append(p("Đáp ứng điển hình khi tín hiệu tới cơ cấu chấp hành nhảy bậc được cho trong "
               "Hình 3-4. Khi chọn thiết bị và lắp đặt hệ thống, còn phải xét đến đặc tính "
               "vật lý và môi trường: quy trình có thể độc hại, ăn mòn mạnh hoặc dễ nổ, đòi "
               "hỏi biện pháp ngăn rò rỉ, giới hạn vật liệu tiếp xúc hoặc vỏ và kỹ thuật lắp "
               "đặt điện đặc biệt."))
    b.append(fig(4, F.fig_f304()))

    b.append(h4("3.3 Điều khiển phản hồi", "3.3 Feedback Control"))
    b.append(p("Nguyên lí điều khiển phản hồi là: khi biến được điều khiển lệch khỏi giá trị "
               "mong muốn (giá trị đặt), tác động hiệu chỉnh sẽ dịch chuyển biến thao tác "
               "(đầu ra bộ điều khiển) theo hướng đưa biến trở về giá trị đặt. Hầu hết vòng "
               "phản hồi công nghiệp dùng thuật toán PID (tỉ lệ–tích phân–vi phân). Có nhiều "
               "dạng PID và tên gọi chưa được chuẩn hóa; ở đây dùng “ideal”, “interactive” "
               "và “parallel”, dù một số nhà cung cấp dùng tên khác."))

    b.append(h4("3.3.1 Thuật toán PID Ideal", "3.3.1 Ideal PID Algorithm"))
    b.append(p("Dạng phổ biến nhất là dạng ideal, còn gọi là dạng ISA, được biểu diễn bằng "
               "Phương trình 3-1 và Hình 3-5. Ở đây m là đầu ra bộ điều khiển, e là sai số "
               "(hiệu giữa giá trị đặt và biến được điều khiển); cả hai tính theo phần trăm "
               "của dải đo. K<sub>C</sub> (hệ số khuếch đại), T<sub>I</sub> (thời gian tích "
               "phân) và T<sub>D</sub> (thời gian vi phân) là thông số chỉnh định phải điều "
               "chỉnh cho từng ứng dụng."))
    b.append(eq(E1, "3-1"))
    b.append(fig(5, F.fig_f305()))
    b.append(p("Ba thành phần của thuật toán lần lượt đóng góp tỉ lệ, tích phân và vi phân. "
               "Chế độ tỉ lệ thực hiện phần lớn hiệu chỉnh; chế độ tích phân bảo đảm về dài "
               "hạn không còn sai lệch giữa giá trị đặt và biến đo; chế độ vi phân có thể cải "
               "thiện đáp ứng nhưng thường được bỏ qua bằng cách đặt T<sub>D</sub> = 0. Thông "
               "số khuếch đại cũng có thể được biểu diễn dưới dạng dải tỉ lệ (PB), định nghĩa là "
               "độ thay đổi phép đo (phần trăm dải đo) gây ra thay đổi 100% ở đầu ra. "
               "Phương trình 3-2 cho phép đổi qua lại."))
    b.append(eq(E2, "3-2"))
    b.append(p("Thông số tích phân còn có thể viết dưới dạng nghịch đảo gọi là tốc độ đặt lại "
               "(reset rate): T<sub>I</sub> tính bằng “phút cho mỗi lần lặp”, còn reset rate "
               "tính bằng “lần lặp mỗi phút”. T<sub>D</sub> luôn có đơn vị thời gian, thường "
               "là phút — dù hiện nay nhiều nhà cung cấp dùng giây."))

    b.append(h4("3.3.2 Thuật toán PID Interactive", "3.3.2 Interactive PID Algorithm"))
    b.append(p("Dạng interactive (Hình 3-6) từng là dạng chủ yếu của bộ điều khiển tương tự "
               "và vẫn được một số nhà cung cấp dùng. Không có ưu thế công nghệ thực sự giữa "
               "hai dạng, nhưng thông số chỉnh định sẽ khác nhau khi dùng vi phân."))
    b.append(fig(6, F.fig_f306()))

    b.append(h4("3.3.3 Thuật toán PID Parallel", "3.3.3 Parallel PID Algorithm"))
    b.append(p("Dạng parallel (Hình 3-7) dùng hệ số khuếch đại độc lập cho từng chế độ. Dạng "
               "này truyền thống xuất hiện trong phát điện, robot, điều khiển bay và điều "
               "khiển chuyển động; ngoài phát điện, ít gặp trong quy trình liên tục. Với chỉnh "
               "định tương thích, ba dạng cho hiệu năng như nhau, nên không dạng nào có ưu thế "
               "về mặt công nghệ; quy trình chỉnh định của dạng parallel thì khác hẳn."))
    b.append(fig(7, F.fig_f307()))

    b.append(h4("3.3.4 Điều khiển phân bổ theo thời gian", "3.3.4 Time Proportioning Control"))
    b.append(p("Phân bổ theo thời gian là dạng điều khiển trong đó đầu ra PID là chuỗi xung "
               "chu kì có độ dài thay đổi tương ứng với đầu ra liên tục tương đương. Với chu "
               "kì cố định 10 giây, đầu ra 30% tạo xung “bật” 3 giây và “tắt” 7 giây; đầu ra "
               "75% cho xung bật 7,5 giây và tắt 2,5 giây. Cách này thường dùng khi cơ cấu "
               "chấp hành đóng–ngắt rẻ hơn nhiều cơ cấu điều tiết. Các xung bật cấp nhiệt hoặc "
               "làm mát qua phần tử điện trở, SCR (silicon controlled rectifier) hoặc van điện "
               "từ; khối lượng của thiết bị, chẳng hạn thùng của máy ép nhựa, đóng vai trò bộ "
               "lọc để phân bổ nhiệt đều."))

    b.append(h4("3.3.5 Chuyển đổi tay–tự động", "3.3.5 Manual-Automatic Switching"))
    b.append(p("Cần cho người vận hành can thiệp khi có sự cố như hỏng cảm biến hoặc xáo trộn "
               "lớn. Hình 3-5, 3-6 và 3-7 đều có công tắc tay–tự động. Ở chế độ tay, người "
               "vận hành đặt trực tiếp tín hiệu đầu ra. Khi trở lại chế độ tự động, đầu ra tự "
               "động phải bằng giá trị tay đã đặt, nếu không sẽ có “cú giật” (bump). Thuật ngữ "
               "chuyển không va đập (bumpless transfer) được dùng phổ biến; công nghệ cũ để "
               "người vận hành tự tránh va đập, còn hệ thống hiện đại thường tích hợp sẵn tính "
               "năng này, có nhà gọi là khởi tạo thuật toán điều khiển."))

    b.append(h4("3.3.6 Tác động thuận và nghịch", "3.3.6 Direct and Reverse Acting"))
    b.append(p("Vì lí do an toàn và môi trường, hầu hết cơ cấu cuối như van sẽ đóng khi mất "
               "tín hiệu hoặc mất nguồn, dù có trường hợp van phải mở. Sau khi chọn chế độ "
               "lỗi của van, phải chọn tác động của bộ điều khiển: thuận (DA) nghĩa là tăng "
               "biến được điều khiển làm tăng đầu ra; nghịch (RA) nghĩa là tăng biến đó làm "
               "giảm đầu ra. Do hầu hết van đóng khi mất tín hiệu, đa số bộ điều khiển được đặt "
               "RA. Việc này thường được chọn lúc chạy thử vòng; với một số DCS có thể chọn "
               "DA/RA độc lập với chế độ lỗi của van rồi đảo riêng đầu ra tương tự, giúp HMI "
               "hiển thị mọi vị trí van thống nhất: 0% là đóng, 100% là mở."))

    b.append(h4("3.3.7 Kích hoạt cho chế độ tỉ lệ và vi phân",
                "3.3.7 Activation for Proportional and Derivative Modes"))
    b.append(p("Bất kể dạng thuật toán, nhà cung cấp đều đưa ra các tùy chọn cấu hình. Nếu "
               "dùng vi phân (T<sub>D</sub> ≠ 0), một thay đổi giá trị đặt sẽ gây xung không "
               "mong muốn ở đầu ra. Có tùy chọn cho vi phân chỉ nhạy với biến được điều "
               "khiển, gọi là vi phân trên phép đo thay vì vi phân trên sai số. Dù vậy, chế độ "
               "tỉ lệ vẫn gây bậc thềm ở đầu ra khi đổi giá trị đặt, nên có tùy chọn tương tự: "
               "tỉ lệ trên phép đo hoặc trên sai số. Hình 3-8 cho cả tỉ lệ và vi phân chỉ "
               "theo phép đo, chỉ còn tích phân tác động lên sai số vì nó bảo đảm bằng nhau "
               "dài hạn. Khi có nhiễu, ba cấu hình này cho đáp ứng như nhau."))
    b.append(fig(8, F.fig_f308()))

    b.append(h4("3.3.8 Dạng rời rạc của PID", "3.3.8 Discrete Forms of PID"))
    b.append(p("Các công thức dùng kí hiệu vi phân ở trên áp dụng cho bộ điều khiển tương tự "
               "hoạt động liên tục. Trong hệ thống số, thuật toán được xử lí tại các thời điểm "
               "lấy mẫu rời rạc, ví dụ mỗi giây. Ở mỗi thời điểm, PID số có thể tính vị trí mới "
               "của đầu ra hoặc độ tăng cần thay đổi — tương ứng với dạng vị trí và dạng vận "
               "tốc. Giả sử bộ điều khiển ở chế độ tự động, dạng vị trí xử lí ba dòng trong "
               "Phương trình 3-3, với chỉ số n là lần xử lí thứ n. Sau đó lưu S<sub>n</sub> và "
               "e<sub>n</sub> cho lần sau."))
    b.append(eq(E3, "3-3"))
    b.append(p("Dạng vận tốc hay thuật toán gia tăng tính lượng đầu ra cần thay đổi tại mẫu "
               "thứ n theo Phương trình 3-4, rồi cộng vào giá trị cũ theo Phương trình 3-5 "
               "và lưu m<sub>n</sub>, e<sub>n−1</sub>, e<sub>n−2</sub>. Với người dùng, hai "
               "dạng không hơn kém nhau; nhà cung cấp có thể ưu tiên dạng dễ tích hợp tính "
               "năng chỉnh định hoặc chuyển không va đập. Các tùy chọn DA/RA và tỉ lệ/vi phân "
               "trên phép đo hay sai số cũng áp dụng cho PID rời rạc; thực tế hệ thống số còn "
               "có nhiều tùy chọn hơn."))
    b.append(eq(E4, "3-4"))
    b.append(eq(E5, "3-5"))

    b.append(h4("3.4 Chỉnh định bộ điều khiển", "3.4 Controller Tuning"))
    b.append(p("Như đã nói, K<sub>C</sub>, T<sub>I</sub> (hoặc dải tỉ lệ và tốc độ đặt lại) "
               "và T<sub>D</sub> phải được điều chỉnh sao cho đáp ứng phù hợp với quy trình. "
               "Đó là chỉnh định bộ điều khiển. Không có quy tắc cứng nhắc về tiêu chuẩn "
               "hiệu năng; tiêu chuẩn chủ yếu do ứng dụng cụ thể và mong muốn của người vận "
               "hành hay người chỉnh định quyết định."))

    b.append(h4("3.4.1 Tiêu chí chấp nhận được cho hiệu năng vòng",
                "3.4.1 Acceptable Criteria for Loop Performance"))
    b.append(p("Một tiêu chí thường dùng là vòng phải suy giảm biên độ một phần tư sau mỗi "
               "lần đổi giá trị đặt (Hình 3-9). Với nhiều ứng dụng điều này quá dao động; "
               "đáp ứng mượt, vượt quá nhỏ hơn thường được ưu tiên. Chỉnh định kém quyết liệt "
               "hơn có cái giá là nhiễu gây lệch lớn hơn hoặc lâu trở về giá trị đặt hơn. "
               "Người chỉnh định phải quyết tiêu chí trước khi bắt đầu. Kĩ thuật chỉnh định "
               "chia thành hai nhóm: có thử nghiệm quy trình (tự động hoặc tay) và cách không "
               "chính thức thường gọi là thử–sai."))
    b.append(fig(9, F.fig_f309()))

    b.append(h4("3.4.2 Chỉnh định từ thử nghiệm vòng hở", "3.4.2 Tuning from Open Loop Tests"))
    b.append(p("Phép thử vòng hở chỉ dùng đầu ra do người vận hành đặt tay. Đáp ứng điển "
               "hình đã thấy ở Hình 3-4; thường có thể xấp xỉ bằng mô hình ba thông số: hệ số "
               "tăng quy trình K<sub>p</sub>, thời gian chết T<sub>d</sub> và hằng số thời "
               "gian τ<sub>p</sub>. Hình 3-10 cho mô hình bậc nhất cộng trễ (FOPDT) xấp xỉ "
               "đáp ứng thật. Nhiều công thức trong sách lấy các thông số này để chỉnh định; "
               "nổi tiếng nhất là phương pháp đường phản ứng Ziegler–Nichols, với công thức "
               "cho P, PI và PID ở Bảng 3-1."))
    b.append(fig(10, F.fig_f310()))
    b.append(table(["", "P-Only", "PI", "PID"], TABLE1,
                   "Bảng 3-1 · Thông số chỉnh định bộ điều khiển từ dữ liệu thử vòng hở"))
    b.append(p("Kĩ thuật khác dùng cùng dữ liệu vòng hở là chỉnh định lambda: đặt mục tiêu "
               "đáp ứng giá trị đặt là hàm mũ tăng với hằng số thời gian λ chỉ định. Cách này "
               "phù hợp khi muốn đáp ứng giá trị đặt rất mượt, đổi lại đáp ứng nhiễu kém đi. "
               "Có nhiều biến thể như dịch van hai chiều hay hồi quy số để tìm thông số. Dù "
               "đơn giản, phương pháp vòng hở có các hạn chế: có thể không ngắt sản xuất để "
               "thử được; nhiễu đo làm hỏng dữ liệu trừ khi biến đổi biến điều khiển lớn gấp "
               "năm lần biên độ nhiễu; rất nhạy với sai số ước lượng, nhất khi T<sub>d</sub>/τ"
               "<sub>p</sub> nhỏ; bỏ qua kẹt van; mô hình FOPDT có thể không khớp; nhiễu "
               "trong lúc thử làm hỏng dữ liệu; quy trình rất chậm có thể cần một hoặc vài ca "
               "làm việc; và dữ liệu chỉ đúng tại một điểm làm việc. Trong điều kiện gần lí "
               "tưởng — ít nhiễu, ít xáo trộn, ít kẹt van — phương pháp vẫn cho kết quả chấp "
               "nhận được."))

    b.append(h4("3.4.3 Chỉnh định từ thử nghiệm vòng kín", "3.4.3 Tuning from Closed Loop Tests"))
    b.append(p("Kĩ thuật kia thử quy trình ở vòng kín — Ziegler–Nichols gọi là phương pháp "
               "độ nhạy cực đại. Đặt bộ điều khiển ở tự động, bỏ tác động tích phân và vi "
               "phân (hoặc dùng P thuần), đặt hệ số thấp rồi tạo nhiễu bằng đổi giá trị đặt "
               "hoặc nhiễu cưỡng bức; lặp lại với hệ số cao hơn cho đến khi dao động duy trì, không "
               "tăng cũng không giảm. Khi đó đọc hệ số tới hạn K<sub>CU</sub> và chu kì "
               "P<sub>U</sub>, rồi dùng Bảng 3-2."))
    b.append(table(["", "P-Only", "PI", "PID"], TABLE2,
                   "Bảng 3-2 · Thông số chỉnh định bộ điều khiển từ dữ liệu thử vòng kín"))
    b.append(p("Phương pháp vòng kín cũng có vấn đề: có thể không cho phép dao động duy trì; "
               "dù cho phép, khó dự báo hay kiểm soát biên độ; nhiều lần thử làm gián đoạn "
               "sản xuất lâu. Ngược lại, nó có ưu điểm: dữ liệu ít bất định vì tần số hay chu "
               "kì đo rất chính xác; bản thân phương pháp đã gồm ảnh hưởng của van kẹt; nhiễu "
               "vừa phải trong lúc thử vẫn chấp nhận được; và không cần giả định trước dạng "
               "mô hình quy trình."))
    b.append(p("Phương pháp relay là biến thể khai thác các ưu điểm trên mà tránh hầu hết "
               "nhược điểm. Đặt giới hạn trên và dưới cho đầu ra — ví dụ bình thường 55%, đặt "
               "trên 60% và dưới 50% — rồi thử bằng đổi giá trị đặt hoặc nhiễu cưỡng bức với "
               "bộ điều khiển đóng–ngắt; nếu không có, dùng P thuần với hệ số cực đại. Biến "
               "được điều khiển dao động quanh giá trị đặt, đầu ra ở mức max hoặc min như Hình "
               "3-11. Nếu thời gian ở mức max dài hơn mức min, dịch cả hai giới hạn lên cùng "
               "một lượng nhỏ cho đến khi sóng vuông đối xứng. Khi đó P<sub>U</sub> như phép "
               "thử vòng kín và hệ số tới hạn tính theo Phương trình 3-6. Phương pháp relay "
               "thử được bằng tay nhưng cũng dễ tự động hóa, nên là nền tảng cho một số tính "
               "năng tự chỉnh định của nhà cung cấp."))
    b.append(fig(11, F.fig_f311()))
    b.append(eq(E6, "3-6"))

    b.append(h4("3.4.4 Chỉnh định thử–sai", "3.4.4 Trial-and-Error Tuning"))
    b.append(p("Dù có các phép thử chính thức, nhiều vòng vẫn được chỉnh bằng thử–sai: quan "
               "sát hành vi vòng kín không tốt, rồi đoán thông số nào nên đổi và đổi bao "
               "nhiêu. Kết quả tốt thường phụ thuộc kinh nghiệm; các phương pháp nhận dạng "
               "mẫu bằng mắt đã được đề xuất nhưng nhìn chung vẫn thiên về nghệ thuật hơn là "
               "khoa học."))
    b.append(p("Kĩ thuật trong sách của Wade (xem 3.6.1) gọi là cải thiện chỉnh định hiện có, "
               "hay “thử–sai thông minh”, chỉ áp dụng cho PI. Giả thiết là một bộ điều khiển "
               "chỉnh tốt có dao động nhỏ, tắt nhanh, thì giữa thời gian tích phân và chu kì "
               "dao động có quan hệ đoán được. Phương trình 3-7 cho kết quả chấp nhận được. "
               "Độ dịch pha qua PI từ sai số tới đầu ra phụ thuộc mạnh vào P/T<sub>I</sub> và "
               "rất ít vào tỉ lệ suy giảm; với suy giảm một phần tư, hai giới hạn trên tương "
               "đương dịch pha khoảng 15°."))
    b.append(eq(E7, "3-7"))
    b.append(p("Từ đó lập được giới hạn trên và dưới của chu kì chấp nhận được (Phương trình "
               "3-8). Nếu chu kì hiện tại P thỏa, T<sub>I</sub> được coi là phù hợp và chỉ "
               "cần chỉnh hệ số K<sub>C</sub> đến tỉ lệ suy giảm mong muốn. Nếu P nằm ngoài "
               "khoảng, dùng quan hệ đảo để suy miền giá trị mới hợp lí của T<sub>I</sub> "
               "(Phương trình 3-9)."))
    b.append(eq(E8, "3-8"))
    b.append(eq(E9, "3-9"))

    b.append(h4("3.4.5 Tự chỉnh định", "3.4.5 Self-Tuning"))
    b.append(p("Tự chỉnh định, tự chỉnh và chỉnh thích ứng có sắc thái hơi khác nhưng được "
               "xem xét chung ở đây. Trường hợp cần tự chỉnh là quy trình phi tuyến mạnh với "
               "miền làm việc rộng, hoặc khi đưa vào vận hành một thiết bị mới có nhiều vòng "
               "mà ta muốn bộ điều khiển tự tìm thông số tốt nhất."))
    b.append(p("Ở bước chỉnh ban đầu, có hệ thống thương mại tự động hóa phép thử vòng hở: "
               "theo lệnh, bộ điều khiển về tay, thử quy trình, xác đặc tính bằng mô hình đơn "
               "giản rồi tính thông số; hầu hết hệ thống hiển thị kết quả và chờ xác nhận trước khi "
               "ghi vào bộ điều khiển. Tự động hóa phương pháp relay cũng thuộc nhóm này."))
    b.append(p("Cách đơn giản nhất cho phi tuyến là chỉnh theo lịch (scheduled tuning): nếu "
               "độ phi tuyến liên hệ với một thông số then chốt như năng suất, dùng thông số đó "
               "làm chỉ số tra bảng thông số. Chia thông số then chốt thành các vùng, mỗi vùng "
               "có thông số riêng; lưu ý kĩ thuật này chỉ dựa vào bảng tra được lập đúng, nó "
               "không tự đánh giá hiệu năng vòng để điều chỉnh. Ngoài ra có hệ thống nhận dạng "
               "đặc tính đáp ứng với nhiễu thường xuyên rồi dùng luật heuristic tính thông số "
               "mới, hiển thị để xác nhận hoặc đưa thẳng vào thuật toán. Cuối cùng là gói bên "
               "thứ ba, thường chạy trên máy tính xách tay, lấy dữ liệu từ DCS rồi đưa khuyến "
               "nghị về thông số và đánh giá “sức khỏe” của thiết bị, đặc biệt là van."))

    b.append(h4("3.5 Điều khiển điều chỉnh nâng cao", "3.5 Advanced Regulatory Control"))
    b.append(p("Nếu nhiễu ít và không dữ dội, bộ điều khiển phản hồi giữ giá trị trung bình "
               "của biến tại giá trị đặt. Khi nhiễu thường xuyên hoặc mạnh, phản hồi để lại "
               "biến động đáng kể vì muốn đổi đầu ra trước tiên phải có sai lệch. Biến động "
               "đó gây tốn kém: quy trình có thể chạy với biên an toàn xa mục tiêu để tránh "
               "vượt giới hạn và sản phẩm lỗi. Giảm biên an toàn mang lại lợi ích như tiết "
               "kiệm năng lượng, giảm nguyên liệu hoặc tăng sản lượng. Không thể giảm biến "
               "động chỉ bằng chỉnh định phản hồi; cần các vòng nâng cao như tỉ lệ, tầng, "
               "trước nhìn, khử ghép và chọn lấn át."))

    b.append(h4("3.5.1 Điều khiển tỉ lệ", "3.5.1 Ratio Control"))
    b.append(p("Khi pha trộn hai hay nhiều thành phần, lưu lượng của một thành phần thường dẫn "
               "nhịp sản xuất; các lưu lượng còn lại được điều khiển để giữ tỉ lệ quy định so "
               "với thành phần đó. Hình 3-12 là một vòng tỉ lệ. Chiến lược này có trong xử lí "
               "theo mẻ, pha dầu nhiên liệu, đốt cháy — nơi không khí được tỉ lệ theo nhiên "
               "liệu — và nhiều ứng dụng khác. Dòng dẫn nhịp thường gọi là dòng “wild” vì có "
               "thể không có bộ điều khiển lưu lượng riêng; điều khiển tỉ lệ chỉ dùng phép đo "
               "của nó. Tỉ lệ có thể do người vận hành đặt, lấy từ công thức mẻ, hoặc do đầu "
               "ra của bộ điều khiển phản hồi chỉnh. Ví dụ cuối là lò gia nhiệt dùng bộ điều "
               "khiển oxy khói thải để chỉnh tỉ lệ không khí/nhiên liệu; khi tỉ lệ do bộ điều "
               "khiển phản hồi cấp trên đặt, chiến lược tỉ lệ thực chất là một dạng điều khiển "
               "trước nhìn."))
    b.append(fig(12, F.fig_f312()))

    b.append(h4("3.5.2 Điều khiển tầng", "3.5.2 Cascade Control"))
    b.append(p("Điều khiển tầng là sơ đồ có vòng trong lồng trong vòng ngoài. Bộ điều khiển "
               "phản hồi vòng ngoài gọi là chính; đầu ra của nó đặt giá trị cho bộ điều khiển "
               "vòng trong gọi là phụ. Vòng phụ phải nhanh hơn đáng kể vòng chính. Hình 3-13 "
               "minh họa bộ trao đổi nhiệt gia nhiệt bằng dầu nóng: bộ điều khiển nhiệt độ đầu "
               "ra đặt giá trị cho bộ điều khiển lưu lượng dầu nóng."))
    b.append(p("Nếu bộ điều khiển nhiệt độ trực tiếp tác động lên van, vòng phản hồi vẫn hợp lệ, "
               "nhưng mọi nhiễu — đổi lưu lượng dòng quy trình hay đổi áp suất cấp dầu — đều "
               "đòi van dịch chuyển, nên nhiệt độ phải lệch mới sửa được. Với vòng phụ như "
               "Hình 3-13, đổi áp suất cấp dầu làm đổi lưu lượng; bộ điều khiển lưu lượng phát "
               "hiện rất nhanh và điều chỉnh van bù lại, nên nhiệt độ gần như không bị ảnh "
               "hưởng. Nói chung, mọi nhiễu bên trong vòng phụ — kẹt van, đặc tính van xấu, "
               "biến động áp suất cấp — bị cô lập ở vòng phụ. Nhiễu tác động trực tiếp vào vòng "
               "chính, như đổi lưu lượng quy trình, vẫn bắt buộc phải có sai lệch ở bộ điều "
               "khiển chính dù có hay không vòng phụ. Khi xem xét cải tiến hệ thống, nên hỏi "
               "có thể đóng các vòng trung gian để ôm một số nhiễu không."))
    b.append(fig(13, F.fig_f313()))

    b.append(h4("3.5.3 Điều khiển trước nhìn", "3.5.3 Feedforward Control"))
    b.append(p("Điều khiển trước nhìn là thao tác cơ cấu cuối — vị trí van hoặc giá trị đặt "
               "của bộ điều khiển lưu lượng cấp dưới — bằng phép đo nhiễu thay vì đầu ra phản "
               "hồi. Về bản chất đây là điều khiển vòng hở và cần mô hình quy trình để biết "
               "mức độ và thời điểm hiệu chỉnh. Nếu mô hình hoàn hảo có thể dùng riêng trước "
               "nhìn; trên thực tế mô hình không bao giờ hoàn hảo nên thường kết hợp với phản "
               "hồi. Ví dụ trước dùng tầng để chống nhiễu áp suất dầu, nhưng đổi lưu lượng "
               "quy trình vẫn làm nhiệt độ lệch; nếu hai lưu lượng đổi tỉ lệ thuận thì duy trì "
               "tỉ lệ dầu/quy trình sẽ giữ nhiệt độ. Bộ điều khiển nhiệt độ phản hồi đặt tỉ lệ "
               "cần thiết như Hình 3-14. Tuy tỉ lệ chỉ sửa ảnh hưởng tĩnh, nếu động học của "
               "hai dòng khác nhau cần bù động trong bộ trước nhìn."))
    b.append(fig(14, F.fig_f314()))
    b.append(p("Xét cấu trúc tổng quát trong Hình 3-15: quy trình chịu hai đầu vào là nhiễu và "
               "tác động điều khiển; A(s) và B(s) là hàm truyền mô tả ảnh hưởng động của từng "
               "đầu vào lên biến được điều khiển, còn C(s) là bộ điều khiển trước nhìn. Có hai "
               "đường từ nhiễu tới biến; để nhiễu không ảnh hưởng, hai đường phải là ảnh gương "
               "triệt tiêu nhau, nên trước nhìn phải bằng tỉ số hai ảnh hưởng động với dấu phù "
               "hợp (Phương trình 3-10). Nếu A(s) và B(s) đều xấp xỉ FOPDT, C(s) nhiều nhất "
               "gồm hệ số tĩnh, khâu lead–lag và trễ; nếu trễ của A và B bằng nhau thì không "
               "cần thành phần trễ."))
    b.append(eq(E10, "3-10"))
    b.append(p("Hình 3-15 chỉ có điểm cộng nhưng không nói cách cộng. Nhìn chung phản hồi và "
               "trước nhìn được cộng hoặc nhân với nhau. Phép nhân về bản chất giống điều "
               "khiển tỉ lệ: khi phải giữ tỉ lệ giữa nhiễu và tác động, nhân giữ hệ số tăng "
               "tương đối ổn định cho vòng phản hồi; nếu cộng, biến đổi hệ số tăng sẽ bắt "
               "người ta chỉnh định lại thường xuyên. Trường hợp khác nên cộng, thường gọi là "
               "hiệu chỉnh phản hồi (feedback trim). Dù cộng hay nhân, bù động chỉ được đặt "
               "trên đường trước nhìn, không được đặt sau điểm cộng. Đây là một trong những "
               "kĩ thuật mạnh nhất để giảm biến động, nhưng thường bị bỏ qua vì ít quen thuộc."))
    b.append(fig(15, F.fig_f315()))

    b.append(h4("3.5.4 Điều khiển khử ghép", "3.5.4 Decoupling Control"))
    b.append(p("Trong nhiều quy trình, một biến thao tác — tín hiệu tới van hoặc giá trị đặt "
               "của bộ điều khiển lưu lượng cấp dưới — ảnh hưởng đến nhiều hơn một biến được "
               "điều khiển. Nếu mỗi biến được ghép với một biến thao tác qua một vòng phản hồi, "
               "tương tác giữa các vòng gây biến động không mong muốn. Một cách xử lí là ghép "
               "cặp để giảm tương tác; kĩ thuật ghép cặp gọi là phân tích hệ số tăng tương đối "
               "được trình bày trong hầu hết sách điều khiển quy trình và cả hai sách được "
               "trích ở 3.6.1. Nếu tương tác dư vẫn lớn, phải sửa vòng để khử ghép, sao cho mỗi "
               "đầu ra PID chỉ ảnh hưởng một biến."))
    b.append(p("Hình 3-16 là quy trình tổng quát với hai đầu vào được điều khiển và hai biến "
               "được điều khiển. P<sub>11</sub>, P<sub>12</sub>, P<sub>21</sub>, P<sub>22</sub> "
               "mô tả ảnh hưởng động. Không khử ghép thì các vòng tương tác; lắp phần tử khử "
               "ghép thì đầu ra PID#1 không còn tác động lên CV#2 và đầu ra PID#2 không tác "
               "động lên CV#1. Xét hai đường từ PID#1 tới CV#2: một qua P<sub>21</sub>, một qua "
               "D<sub>21</sub> rồi P<sub>22</sub>; để triệt tiêu, D<sub>21</sub> phải theo "
               "Phương trình 3-11. Tương tự cho D<sub>12</sub> ở Phương trình 3-12; dấu đúng "
               "trong ứng dụng thực sẽ tự rõ."))
    b.append(fig(16, F.fig_f316()))
    b.append(eq(E11, "3-11"))
    b.append(eq(E12, "3-12"))
    b.append(p("Nếu các phần tử quy trình được xấp xỉ bằng FOPDT như ở 3.4.2, phần tử khử "
               "ghép nhiều nhất gồm hệ số tăng, lead–lag và trễ, đều có trong thư viện khối "
               "chức năng của hầu hết nhà cung cấp. Cách trên gọi là khử ghép xuôi; khử ghép "
               "ngược (đảo chiều) có ưu và nhược riêng. Nếu một biến quan trọng hơn, nên cân "
               "nhắc khử ghép một phần: với CV#1 là sản phẩm giá trị cao và CV#2 giá trị thấp, "
               "giảm biến động CV#1 là ưu tiên, nên lắp D<sub>12</sub> và bỏ D<sub>21</sub>."))

    b.append(h4("3.5.5 Điều khiển chọn lấn át", "3.5.5 Selector (Override) Control"))
    b.append(p("Điều khiển chọn lấn át (override) khác các kĩ thuật trên ở chỗ không nhằm giảm "
               "biến động trong vòng, dù vẫn có hệ quả kinh tế: điểm chạy kinh tế nhất thường "
               "nằm gần ranh giới quy trình, thiết bị hoặc an toàn. Nếu không có hệ thống ngăn "
               "vượt ranh giới, người ta sẽ chạy xa ranh giới hơn mức tối ưu; chọn lấn át cho "
               "phép chạy gần hơn."))
    b.append(p("Hình 3-17 là lò gia nhiệt. Khi bình thường, bộ điều khiển nhiệt độ đầu ra điều "
               "khiển công suất đốt và nhiệt độ ống quan trọng vẫn dưới giới hạn. Nếu nhiệt độ "
               "ống tiến tới giới hạn, bộ điều khiển nhiệt độ ống lấn át bộ điều khiển đầu ra "
               "và giảm công suất; bộ chọn tín hiệu thấp trong đầu ra chọn bộ nào đòi công suất "
               "thấp hơn. Dùng PID thường thì một trong hai biến ở giá trị đặt, biến kia thấp "
               "hơn; tích phân của bộ không được chọn bị bão hòa lên 100%. Khi nhiệt độ ống vượt "
               "giá trị đặt, đầu ra phải “mở” từ 100% xuống dưới đầu ra kia mới có tác động, nên "
               "ống có thể nằm trên giới hạn khá lâu."))
    b.append(p("Ngược lại, khi bộ điều khiển ống lấn át làm giảm công suất, nhiệt độ đầu ra "
               "giảm và bộ điều khiển đầu ra bị bão hòa; quay lại điều khiển bình thường cũng "
               "khó như lúc chuyển sang điều khiển ống. Đa số nhà cung cấp có PID với chức năng "
               "đặc biệt để tránh điều này. Một cách là đặt lại ngoài (external reset): tích "
               "phân được thực hiện bằng phản hồi dương từ đầu ra qua khâu trễ bậc nhất hệ số "
               "một; khi lấy phản hồi từ đầu ra bộ chọn như Hình 3-17, bộ không được chọn không "
               "bão hòa mà đầu ra bằng đầu ra được chọn cộng với hệ số nhân sai số. Khi biến "
               "của bộ không được chọn đạt giới hạn, hai đầu ra bằng nhau; nếu biến tiếp tục "
               "tăng, đầu ra của nó trở thành thấp hơn nên lập tức được chọn, không cần mở. "
               "Cách khác không dùng phản hồi ngoài mà nhận diện bộ không được chọn từ công tắc "
               "chọn và liên tục khởi tạo nó theo cùng nguyên lí."))
    b.append(p("Nhiều ví dụ khác: trên đường ống, máy nén tốc độ thay đổi chạy theo tốc độ "
               "thấp hơn do bộ điều khiển áp suất hút hoặc áp suất xả yêu cầu; trong chưng cất, "
               "nhiệt đốt lại có thể do bộ điều khiển thành phần hoặc áp suất chênh lệch qua "
               "một đoạn tháp (dấu hiệu ngập tháp) quyết định."))
    b.append(fig(17, F.fig_f317()))

    b.append(h4("3.6 Tài liệu tham khảo", "3.6 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Harold Wade, Tiến sĩ, là chủ tịch của Wade Associates, Inc., công ty tư vấn "
               "tại Houston chuyên về kĩ thuật hệ thống điều khiển, thiết bị và đào tạo điều "
               "khiển quy trình. Ông có hơn 40 năm kinh nghiệm trong ngành thiết bị và điều "
               "khiển tại Honeywell, Foxboro và Biles and Associates. Là Thành viên cao cấp "
               "của ISA và kĩ sư chuyên nghiệp có giấy phép, ông là tác giả của Basic and "
               "Advanced Regulatory Control: System Design and Application, ấn bản 2 do ISA "
               "phát hành năm 2004. Ông bắt đầu giảng dạy cho ISA năm 1987 và được vinh danh "
               "trong “Automation Hall of Fame” của Control Magazine năm 2002."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("3 — " + TITLE_EN, "3 — " + TITLE_EN)]
    b.append(h3("Topic 3 — Continuous Control", "Topic 3 — Continuous Control"))
    b.append(p("<i>By Harold Wade.</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(["Process Characteristics", "Feedback Control", "Controller Tuning",
                 "Advanced Regulatory Control"]))

    b.append(h4("3.1 Introduction", "3.1 Introduction"))
    b.append(p("Continuous control refers to a form of automatic process control in which the "
               "information — both from sensing elements and to actuating devices — can have "
               "any value between minimum and maximum limits. In discrete control, by "
               "contrast, the information is normally in one of two states, such as on-off, "
               "open-closed or run-stop."))
    b.append(p("Continuous control is organized into feedback control loops as shown in "
               "Figure 3-1. In addition to a controlled process, each loop consists of a "
               "sensing device that measures the controlled variable, a controller containing "
               "the control logic plus human-interface provisions, and an actuating device "
               "that manipulates the rate of addition or removal of mass, energy or another "
               "property that can affect the controlled variable. In emerging technology, the "
               "control logic may reside at the sensing or the actuating device."))
    b.append(fig(1, F.fig_f301()))
    b.append(p("Continuous process control is used extensively where the product is a "
               "continuous, usually fluid, stream: petroleum refining, chemical and "
               "petrochemical processing, power generation and municipal utilities. It also "
               "appears in batch, strip, slab and web production — pharmaceuticals, pulp and "
               "paper, steel and textiles — and in discrete industries, for example an "
               "annealing-furnace temperature controller or robotic motion control."))
    b.append(p("Since loop components may be separated by 50 m to 500 m or more, signal "
               "communication is required. Early pneumatic transmission used 3 pounds per "
               "square inch (psi) [20.684 kiloPascals (kPa)] for the minimum and 15 psi "
               "(103.42 kPa) for the maximum. Electric transmission, using 4 to 20 "
               "milliamps (mA) direct current (DC), is now dominant although shared digital "
               "signals and wireless communication are replacing it. The controller may be a "
               "stand-alone device or shared components in a distributed control system (DCS) "
               "or programmable logic controller (PLC)."))
    b.append(p("Process control systems, together with measurement and alarm functions, are "
               "represented by special symbols on piping and instrument diagrams (P&amp;IDs). "
               "Figure 3-2 is a small P&amp;ID for a heat exchanger; a real drawing typically "
               "covers many units, measurements and controls on one or more large sheets. "
               "Instrument symbols, communication types and device identification follow "
               "ISA-5.1-1984 (R1992) -Instrumentation Symbols and Identification; Figure 3-3 "
               "shows the symbols for continuous controllers and general instruments."))
    b.append(fig(2, F.fig_f302()))
    b.append(fig(3, F.fig_f303()))

    b.append(h4("3.2 Process Characteristics", "3.2 Process Characteristics"))
    b.append(p("To understand feedback loops, one must understand the controlled process. "
               "Almost all processes, regardless of application or industry, share these "
               "characteristics:"))
    b.append(ul([
        "Industrial processes are non-linear; they exhibit different responses at different "
        "operating points.",
        "They are subject to random disturbances from feedstock fluctuations, environmental "
        "effects and equipment changes or malfunctions.",
        "Most contain some dead time; a control action does not produce immediate feedback of "
        "its effect.",
        "Many are interacting; one controller's output may affect process variables other "
        "than the intended one.",
        "Most process measurements contain some noise.",
        "Most processes are unique; apparently identical equipment may have individual "
        "idiosyncrasies."]))
    b.append(p("A typical response to a step change in the signal to the actuating device is "
               "shown in Figure 3-4. Physical and environmental characteristics also matter "
               "when selecting equipment and installing controls: the process may be toxic, "
               "highly corrosive or highly explosive, requiring exceptional release "
               "prevention, restricted materials of construction, or special housings and "
               "electrical installation practice."))
    b.append(fig(4, F.fig_f304()))

    b.append(h4("3.3 Feedback Control", "3.3 Feedback Control"))
    b.append(p("The principle of feedback control is that, if a controlled variable deviates "
               "from its desired value (setpoint), corrective action moves a manipulated "
               "variable — the controller output — in the direction that returns the "
               "controlled variable toward setpoint. Most industrial feedback loops use a "
               "proportional-integral-derivative (PID) algorithm. Several forms exist and "
               "their names are not standardized; “ideal,” “interactive” and “parallel” "
               "are used here, although vendors may use other names."))

    b.append(h4("3.3.1 Ideal PID Algorithm", "3.3.1 Ideal PID Algorithm"))
    b.append(p("The most common form is the ideal form, also called the ISA form, represented "
               "by Equation 3-1 and Figure 3-5. Here m is controller output and e is error "
               "(the difference between setpoint and controlled variable); both are in "
               "percent of span. K<sub>C</sub> (controller gain), T<sub>I</sub> (integral "
               "time) and T<sub>D</sub> (derivative time) are tuning parameters adjusted for "
               "each application."))
    b.append(eq(E1, "3-1"))
    b.append(fig(5, F.fig_f305()))
    b.append(p("The terms represent the proportional, integral and derivative contributions "
               "to the output. The proportional mode is responsible for most of the "
               "correction; the integral mode assures that, in the long term, there is no "
               "deviation between setpoint and controlled variable; the derivative mode may "
               "improve loop response but is often omitted by setting T<sub>D</sub> = 0. "
               "Controller gain may instead be expressed as proportional band (PB), the "
               "measurement change in percent of span required to cause a 100% output change. "
               "Equation 3-2 converts between the two."))
    b.append(eq(E2, "3-2"))
    b.append(p("The integral parameter may be expressed in reciprocal form as reset rate: "
               "T<sub>I</sub> is normally in minutes per repeat, reset rate in repeats per "
               "minute. T<sub>D</sub> is always in time units, traditionally minutes, "
               "although many vendors now use seconds."))

    b.append(h4("3.3.2 Interactive PID Algorithm", "3.3.2 Interactive PID Algorithm"))
    b.append(p("The interactive form (Figure 3-6) was predominant for analog controllers and "
               "is still used by some vendors. There is essentially no technological "
               "advantage of either form, but the required tuning parameters differ when "
               "derivative action is used."))
    b.append(fig(6, F.fig_f306()))

    b.append(h4("3.3.3 Parallel PID Algorithm", "3.3.3 Parallel PID Algorithm"))
    b.append(p("The parallel form (Figure 3-7) uses independent gains on each mode. It has "
               "traditionally been used in power generation and in robotics, flight control "
               "and motion control; outside power generation it is rarely found in continuous "
               "process industries. With compatible tuning the three forms produce identical "
               "performance, so no form has a technological advantage, but the parallel "
               "tuning procedure differs decidedly."))
    b.append(fig(7, F.fig_f307()))

    b.append(h4("3.3.4 Time Proportioning Control", "3.3.4 Time Proportioning Control"))
    b.append(p("Time proportioning produces a series of periodic pulses whose duration "
               "encodes the normal continuous output. With a fixed 10-second cycle, a 30% "
               "output gives a 3-second on pulse and a 7-second off pulse; 75% gives 7.5 "
               "seconds on and 2.5 seconds off. It is used where an on-off final element "
               "costs much less than a modulating one. Typical on pulses apply heat or cooling "
               "through a resistance element, an SCR (silicon controlled rectifier) or a "
               "solenoid valve; the mass of the unit, such as a plastics extruder barrel, "
               "filters the low-frequency harmonics and spreads the heat evenly."))

    b.append(h4("3.3.5 Manual-Automatic Switching", "3.3.5 Manual-Automatic Switching"))
    b.append(p("Operator intervention is desirable in abnormal circumstances such as sensor "
               "failure or a major process upset. Figures 3-5, 3-6 and 3-7 show a manual-"
               "automatic switch. In manual the operator sets the output signal directly. "
               "On returning to automatic, the automatic output must match the manual setting "
               "or there will be a bump. Bumpless transfer is built into most current "
               "systems; some vendors call it initializing the control algorithm."))

    b.append(h4("3.3.6 Direct and Reverse Acting", "3.3.6 Direct and Reverse Acting"))
    b.append(p("For safety and environmental reasons, most final actuators such as valves "
               "close on loss of signal or power, although some must open. Once the valve "
               "failure mode is chosen, the controller action must be selected. A direct "
               "acting (DA) controller increases its output when the controlled variable "
               "increases; a reverse acting (RA) controller decreases it. Since most control "
               "valves fail closed, most controllers are reverse acting. The setting is "
               "normally made at commissioning. Some DCSs allow DA/RA selection without "
               "regard to valve failure mode and then reverse the analog output separately, "
               "so the HMI shows all valve positions consistently: 0% closed and 100% open."))

    b.append(h4("3.3.7 Activation for Proportional and Derivative Modes",
                "3.3.7 Activation for Proportional and Derivative Modes"))
    b.append(p("Every vendor offers configuration options. If derivative is used "
               "(T<sub>D</sub> ≠ 0), a setpoint change induces an undesirable output spike; "
               "an option makes derivative sensitive only to the controlled variable — "
               "derivative-on-measurement rather than derivative-on-error. Even then, "
               "proportional action causes a step on a setpoint change, so a similar option "
               "selects proportional-on-measurement or proportional-on-error. Figure 3-8 "
               "shows both modes on measurement alone, leaving only integral action on error "
               "where it must remain to assure long-term equality. With a disturbance, the "
               "three configurations give the same response."))
    b.append(fig(8, F.fig_f308()))

    b.append(h4("3.3.8 Discrete Forms of PID", "3.3.8 Discrete Forms of PID"))
    b.append(p("The calculus forms above apply to analog controllers operating continuously. "
               "A digital system processes the algorithm at discrete sample instants, for "
               "example one-second intervals. At each instant it can calculate either a new "
               "output position or the increment by which output should change: the position "
               "and velocity forms. Assuming automatic mode, the position algorithm "
               "processes the three lines of Equation 3-3 at each sample, where subscript n "
               "denotes the nth processing instant. S<sub>n</sub> and e<sub>n</sub> are then "
               "saved for the next time."))
    b.append(eq(E3, "3-3"))
    b.append(p("The velocity or incremental algorithm computes the change in output at the "
               "nth sample (Equation 3-4), adds it to the previous output (Equation 3-5) and "
               "saves m<sub>n</sub>, e<sub>n−1</sub> and e<sub>n−2</sub>. From a user "
               "perspective neither form is better; vendors may prefer the one that is "
               "easier to integrate with features such as tuning and bumpless transfer. The "
               "DA/RA and measurement-versus-error options also apply to discrete PID, and "
               "digital systems offer more options than analog controllers did."))
    b.append(eq(E4, "3-4"))
    b.append(eq(E5, "3-5"))

    b.append(h4("3.4 Controller Tuning", "3.4 Controller Tuning"))
    b.append(p("As noted above, K<sub>C</sub>, T<sub>I</sub> (or proportional band and reset "
               "rate) and T<sub>D</sub> must be adjusted so the controller response matches a "
               "particular process. This is called tuning the controller. There are no hard "
               "and fast performance rules; these are largely established by the application "
               "and by the desires of the operator or tuner."))

    b.append(h4("3.4.1 Acceptable Criteria for Loop Performance",
                "3.4.1 Acceptable Criteria for Loop Performance"))
    b.append(p("One widely used criterion is quarter-amplitude decay following a setpoint "
               "change (Figure 3-9). For many applications this is too oscillatory; a smooth "
               "response with minimum overshoot is preferable. Less aggressive tuning carries "
               "the penalty of a larger deviation or a longer return time after a "
               "disturbance. The tuner must decide the acceptable criterion before tuning. "
               "Techniques divide broadly into those requiring process tests, with the "
               "controller in automatic or manual, and less formal trial-and-error tuning."))
    b.append(fig(9, F.fig_f309()))

    b.append(h4("3.4.2 Tuning from Open Loop Tests", "3.4.2 Tuning from Open Loop Tests"))
    b.append(p("The open-loop method uses only the manually set controller output. A typical "
               "step response was shown in Figure 3-4; it can often be approximated by a "
               "three-parameter model: process gain K<sub>p</sub>, dead time T<sub>d</sub> "
               "and time constant τ<sub>p</sub>. Figure 3-10 shows a first-order-plus-dead-time "
               "(FOPDT) model approximating the true response. Many published correlations "
               "derive tuning from these parameters; the best known is the Ziegler-Nichols "
               "reaction curve method, with correlations for P-only, PI and PID in Table 3-1."))
    b.append(fig(10, F.fig_f310()))
    b.append(table(["", "P-Only", "PI", "PID"], TABLE1,
                   "Table 3-1 · Controller Tuning Parameters Based Upon Open Loop Test Data"))
    b.append(p("Lambda tuning uses the same open-loop data but targets an exponential setpoint "
               "rise with a specified time constant λ. It suits applications wanting a very "
               "smooth setpoint response at the expense of disturbance response. Other "
               "elaborations include valve movements in both directions and numerical "
               "regression for the process parameters. Despite its simplicity, the open-loop "
               "method has problems: normal operation may not be interrupted; measurement "
               "noise may prevent good data unless the controlled-variable change is at least "
               "five times the noise amplitude; it is sensitive to parameter estimation "
               "error, especially when T<sub>d</sub>/τ<sub>p</sub> is small; it ignores valve "
               "stiction; the true response may resist FOPDT approximation; a disturbance "
               "during the test ruins data quality; very slow processes may need one or more "
               "working shifts; and the data apply only at one operating point. Under "
               "relatively ideal conditions it still gives acceptable results."))

    b.append(h4("3.4.3 Tuning from Closed Loop Tests", "3.4.3 Tuning from Closed Loop Tests"))
    b.append(p("Another technique tests the process in closed loop — Ziegler-Nichols called it "
               "the ultimate sensitivity method. Put the controller in automatic, remove "
               "integral and derivative action (or use P-only), set a low gain, then disturb "
               "the process by a setpoint change or forced disturbance and observe the "
               "oscillation. Repeat with increased gain until oscillation is sustained, "
               "neither increasing nor decreasing. Read the ultimate gain K<sub>CU</sub> and "
               "period P<sub>U</sub>, then use Table 3-2."))
    b.append(table(["", "P-Only", "PI", "PID"], TABLE2,
                   "Table 3-2 · Controller Tuning Parameters Based Upon Closed Loop Test Data"))
    b.append(p("The closed-loop method also has problems: sustained oscillation may be "
               "impossible; even if possible, amplitude is hard to predict or control; and "
               "multiple tests may interrupt normal operation for long periods. Its "
               "advantages are minimal uncertainty in the data, since frequency and period "
               "are measured accurately; inherent inclusion of valve stiction; tolerance of "
               "moderate disturbances during testing; and no a priori assumption about the "
               "process model."))
    b.append(p("The relay method exploits those advantages while avoiding most problems. "
               "Establish maximum and minimum output limits — for an output normally at 55%, "
               "set 60% maximum and 50% minimum — then test with an on-off controller driven "
               "by a setpoint change or forced disturbance; if unavailable, use P-only with "
               "maximum gain. The controlled variable oscillates about setpoint while output "
               "sits at either limit, as in Figure 3-11. If time at maximum exceeds time at "
               "minimum, shift both limits up by a small identical amount until the square "
               "wave is approximately symmetrical. Then P<sub>U</sub> matches the closed-loop "
               "test and ultimate gain follows Equation 3-6. The relay method can be automated "
               "and underlies some vendors' self-tuning techniques."))
    b.append(fig(11, F.fig_f311()))
    b.append(eq(E6, "3-6"))

    b.append(h4("3.4.4 Trial-and-Error Tuning", "3.4.4 Trial-and-Error Tuning"))
    b.append(p("Despite formal tests, many loops are tuned by trial and error: observe "
               "unsatisfactory closed-loop behavior, then estimate — often merely guess — "
               "which parameters to change and by how much. Good results depend on "
               "experience. Visual pattern recognition methods have been described, but such "
               "tuning remains more art than science."))
    b.append(p("The technique in Wade's book (see 3.6.1), called improving as-found tuning or "
               "intelligent trial-and-error tuning, applies only to PI controllers. It "
               "assumes a well-tuned controller with slight, rapidly decaying oscillation has "
               "a predictable relation between integral time and oscillation period; "
               "Equation 3-7 gives acceptable results. Phase shift through a PI controller "
               "from error to output depends strongly on P/T<sub>I</sub> and only slightly on "
               "decay ratio; for quarter-amplitude decay the limits correspond to about 15°."))
    b.append(eq(E7, "3-7"))
    b.append(p("Equation 3-8 sets upper and lower limits for an acceptable period. If the "
               "as-found period P meets the criterion, T<sub>I</sub> is acceptable and only "
               "K<sub>C</sub> needs adjustment until the desired decay ratio is reached. "
               "Otherwise the inverted relation gives a range of acceptable new T<sub>I</sub> "
               "values in Equation 3-9."))
    b.append(eq(E8, "3-8"))
    b.append(eq(E9, "3-9"))

    b.append(h4("3.4.5 Self-Tuning", "3.4.5 Self-Tuning"))
    b.append(p("Self-tuning, auto-tuning and adaptive-tuning have slightly different "
               "connotations but are discussed collectively. Two circumstances favor them: a "
               "highly nonlinear process with a wide operating range, where tuning parameters "
               "should automatically adjust to conditions; and commissioning a new unit with "
               "many loops, where controllers could determine their own best parameters."))
    b.append(p("For initial tuning, commercial systems automate the open-loop test: on "
               "command the controller reverts to manual, tests the process, characterizes "
               "the response with a simple model and computes parameters. Most such systems "
               "display the computed parameters and await confirmation before entering them. "
               "Automating the relay method falls in this category."))
    b.append(p("The simplest nonlinearity remedy is scheduled tuning: if nonlinearity can be "
               "related to a key parameter such as throughput, use that measure as an index "
               "into a lookup table of tuning parameters, with suitable values for each "
               "region. Note that this depends on correct tabulation; nothing in the technique "
               "evaluates loop performance and self-adjusts. Other systems recognize features "
               "of the response to normal disturbances and use heuristic rules to compute new "
               "parameters, displayed for confirmation or entered on the fly. Third-party "
               "packages, typically on a notebook computer, access DCS data and present "
               "advisory parameters plus an indication of loop-component health, especially "
               "the valve."))

    b.append(h4("3.5 Advanced Regulatory Control", "3.5 Advanced Regulatory Control"))
    b.append(p("If disturbances are few and not severe, feedback controllers hold the average "
               "controlled variable at setpoint. With frequent or severe disturbances they "
               "permit significant variability, because a feedback controller must experience "
               "a deviation before changing its output. That variability can cost money: a "
               "process may operate at a safe margin from target to avoid off-spec product. "
               "Reducing the margin saves energy or raw material or raises production. Loop "
               "tuning alone cannot do this; ratio, cascade, feedforward, decoupling and "
               "selector control can."))

    b.append(h4("3.5.1 Ratio Control", "3.5.1 Ratio Control"))
    b.append(p("When two or more ingredients are blended, one flow often paces production and "
               "the others are held at a specified ratio to it. Figure 3-12 shows a ratio "
               "loop, used in batch processing, fuel-oil blending and combustion, where air "
               "flow may be ratioed to fuel flow. The pacing stream is often called the wild "
               "flow since it may have no independent flow controller — ratio control uses "
               "only its measurement. The ratio may be set manually, from a batch recipe, or "
               "by a feedback controller. In the last case — a process heater using a stack "
               "oxygen controller to set the air-to-fuel ratio — ratio control is effectively "
               "a form of feedforward control."))
    b.append(fig(12, F.fig_f312()))

    b.append(h4("3.5.2 Cascade Control", "3.5.2 Cascade Control"))
    b.append(p("Cascade control nests an inner loop within an outer loop. The outer feedback "
               "controller is primary; its output sets the setpoint of the inner, secondary "
               "controller, which must be significantly faster. Figure 3-13 shows a heat "
               "exchanger heated by hot oil: an outlet temperature controller sets the hot-oil "
               "flow controller's setpoint."))
    b.append(p("If the temperature controller manipulated the valve directly, the loop would "
               "still be valid, but any change in process flow or hot-oil supply pressure "
               "would require a new valve position and therefore a temperature deviation. "
               "With the secondary loop, a supply-pressure change changes hot-oil flow, which "
               "the flow controller detects rapidly and compensates at the valve; temperature "
               "is barely disturbed. In general, disturbances inside the secondary loop — "
               "stiction, poor valve characteristics or supply variations — are confined "
               "there. A disturbance directly affecting the primary loop, such as process "
               "flow rate, still requires a primary deviation. When seeking improvements, "
               "consider closing intermediate loops around selected disturbances."))
    b.append(fig(13, F.fig_f313()))

    b.append(h4("3.5.3 Feedforward Control", "3.5.3 Feedforward Control"))
    b.append(p("Feedforward control manipulates the final element — valve position or the "
               "setpoint of a lower-level flow controller — using a disturbance measurement "
               "rather than feedback output. In essence it is open-loop control and requires "
               "a process model to know how much and when to correct. A perfect model would "
               "allow feedforward alone; real models are never perfect, so feedforward and "
               "feedback are combined. The previous example used cascade against hot-oil "
               "pressure changes, but process-flow variation still disturbed temperature. "
               "Proportional hot-oil and process flows would largely remove that effect; a "
               "feedback temperature controller can set the required ratio as in Figure 3-14. "
               "If hot-oil and process paths have different dynamics, dynamic compensation "
               "may be needed."))
    b.append(fig(14, F.fig_f314()))
    b.append(p("In the generic structure of Figure 3-15 the process has two inputs: a "
               "disturbance and a control effort. A(s) and B(s) are transfer functions for "
               "their dynamic effects on the controlled variable; C(s) is the feedforward "
               "controller. Two paths lead from disturbance to controlled variable. To cancel "
               "the disturbance, the paths must be mirror images, so feedforward must be the "
               "ratio of the two effects with the appropriate sign (Equation 3-10). If A(s) "
               "and B(s) are FOPDT models, C(s) contains at most a steady-state gain, a "
               "lead-lag and a dead-time function; if the dead times match, no dead-time "
               "term is needed."))
    b.append(eq(E10, "3-10"))
    b.append(p("Figure 3-15 shows a combining junction but not how signals combine. Feedback "
               "and feedforward may be added or multiplied. Multiplication is essentially "
               "ratio control: where a ratio must be maintained between disturbance and "
               "control effort, it gives a relatively constant process gain to the feedback "
               "controller, whereas addition would require frequent retuning. Other "
               "applications favor addition, often called feedback trim. Whatever the "
               "combination, dynamic compensation belongs only in the feedforward path, not "
               "after the junction. Feedforward is among the most powerful ways to minimize "
               "variability, yet is often overlooked for lack of familiarity."))
    b.append(fig(15, F.fig_f315()))

    b.append(h4("3.5.4 Decoupling Control", "3.5.4 Decoupling Control"))
    b.append(p("Frequently a manipulated variable — a signal to a valve or setpoint to a "
               "lower-level flow controller — affects more than one controlled variable. "
               "Pairing each controlled variable with one manipulated variable through "
               "feedback then creates undesirable interaction. One remedy is to pair "
               "variables so as to reduce interaction; the technique, relative gain analysis, "
               "appears in most process-control texts and in both books cited in 3.6.1. If "
               "residual interaction remains too large, modify the loops to decouple them so "
               "each feedback output affects only one controlled variable."))
    b.append(p("Figure 3-16 shows a generic two-input, two-output process. P<sub>11</sub>, "
               "P<sub>12</sub>, P<sub>21</sub> and P<sub>22</sub> represent dynamic influences. "
               "Without decoupling the loops interact; with decoupling elements, PID#1 output "
               "has no effect on CV#2 and PID#2 output no effect on CV#1. Two paths run from "
               "PID#1 to CV#2: through P<sub>21</sub>, and through D<sub>21</sub> then "
               "P<sub>22</sub>. To cancel, D<sub>21</sub> must follow Equation 3-11; "
               "D<sub>12</sub> follows Equation 3-12. The correct sign is obvious in practice."))
    b.append(fig(16, F.fig_f316()))
    b.append(eq(E11, "3-11"))
    b.append(eq(E12, "3-12"))
    b.append(p("With FOPDT approximations as in 3.4.2, decoupling elements contain at most "
               "gain, lead-lag and dead-time functions, available in most function-block "
               "libraries. This is forward decoupling; inverted decoupling, described in "
               "Wade's article (see 3.6.2), has advantages and possible disadvantages. If one "
               "variable has higher priority, consider partial decoupling: with CV#1 a "
               "high-valued product and CV#2 low-valued, minimize CV#1 variability by "
               "implementing D<sub>12</sub> and omitting D<sub>21</sub>."))

    b.append(h4("3.5.5 Selector (Override) Control", "3.5.5 Selector (Override) Control"))
    b.append(p("Selector or override control differs from the other techniques because it "
               "does not aim to reduce loop variability, though it has economic consequences: "
               "the most economical operating point often lies near a process, equipment or "
               "safety limit. Without a system preventing encroachment, plants operate well "
               "away from the limit at a less-than-optimum point. Selector control allows "
               "operation closer to the limit."))
    b.append(p("Figure 3-17 shows a process heater. Normally an outlet-temperature controller "
               "sets firing rate while a critical tube temperature stays below its limit. If "
               "tube temperature encroaches on the limit, its controller overrides the outlet "
               "controller and reduces firing; a low-signal selector picks the controller "
               "demanding the lower firing rate. With ordinary PI or PID controllers, one "
               "variable sits at setpoint while the other is below it; integral action makes "
               "the non-selected controller wind up to 100%. When tube temperature rises "
               "above setpoint, its output must unwind from 100% below the other output "
               "before firing changes, so the tube may stay above its limit for a considerable "
               "time."))
    b.append(p("Conversely, reducing firing drops outlet temperature and winds up the outlet "
               "controller; returning to normal control is as awkward as the switch to tube "
               "control. Most vendors offer PID functions that avoid this. One is external "
               "reset: integral action comes from feeding output back through a positive "
               "feedback loop with a unity-gain first-order lag. When external reset feedback "
               "is taken from the selector output as in Figure 3-17, the non-selected "
               "controller does not wind up; its output equals the selected output plus its "
               "own gain times error. As the non-selected variable approaches its limit, "
               "outputs converge; when it reaches the limit they are equal, and if it keeps "
               "rising its output becomes the lower one and is selected immediately, with no "
               "unwinding. Other systems omit external feedback, identify the non-selected "
               "controller from the selector switch and continually initialize it to the "
               "other output plus its own gain times error — essentially the same behavior."))
    b.append(p("Other examples abound. On a pipeline a variable-speed compressor may run at "
               "the lower speed demanded by suction and discharge pressure controllers. In "
               "distillation, reboiler heat may be set by the lower of a composition "
               "controller's demand and a differential-pressure controller across a tower "
               "section, indicating tower flooding."))
    b.append(fig(17, F.fig_f317()))

    b.append(h4("3.6 References", "3.6 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("Harold Wade, Ph.D., is president of Wade Associates, Inc., a Houston-based "
               "consulting firm specializing in control systems engineering, instrumentation "
               "and process control training. He has more than 40 years of instrumentation and "
               "control industry experience with Honeywell, Foxboro, and Biles and Associates. "
               "A Senior Member of ISA and a licensed professional engineer, he is the author "
               "of Basic and Advanced Regulatory Control: System Design and Application, 2nd "
               "Ed., published by ISA in 2004. He started teaching for ISA in 1987 and was a "
               "2002 inductee into Control Magazine's “Automation Hall of Fame.”"))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
