# -*- coding: utf-8 -*-
"""FII Unit 9, part C — §§9.3–9.8, bilingual EN/VI prose."""
from fii_common import h4, p, eq, fig, table

import fiifig09 as F
from fii_ch09_data import TABLE91


# Displayed equations, transcribed from the rendered pages. Each entry is
# (body, printed equation number); an empty number means the print is unnumbered.
EQ = {
    "tf_nf": ("V<sub>o</sub>/V<sub>IN</sub>(s) = "
              "(−s/(R<sub>1</sub>C<sub>2</sub>))/(s<sup>2</sup> + "
              "s(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>)) + "
              "1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>))", ""),
    "wp_nf": ("ω<sub>p</sub> = 1/√(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)", ""),
    "qp_nf": ("Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>))/"
              "(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>))", ""),
    "k_nf": ("K = −1/(R<sub>1</sub>C<sub>2</sub>)", ""),
    "r2_nf": ("R<sub>2</sub> = 2Q<sub>p</sub>/ω<sub>p</sub>", ""),
    "r1_nf": ("R<sub>1</sub> = 1/(2ω<sub>p</sub>Q<sub>p</sub>)", ""),

    "tf_pf": ("V<sub>o</sub>/V<sub>IN</sub>(s) = "
              "[−s/(R<sub>1</sub>C<sub>2</sub>(1 − 1/k))]/"
              "[s<sup>2</sup> + s(1/(R<sub>2</sub>C<sub>1</sub>) + "
              "1/(R<sub>2</sub>C<sub>2</sub>) − "
              "(1/(k − 1))(1/(R<sub>1</sub>C<sub>2</sub>))) + "
              "1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)]", ""),
    "k_pf": ("k = 1 + R<sub>B</sub>/R<sub>A</sub>", ""),
    "wp_pf": ("ω<sub>p</sub> = 1/√(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)", ""),
    "qp_pf": ("Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>))/"
              "(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>) − "
              "(1/(k − 1))(1/(R<sub>1</sub>C<sub>2</sub>)))", ""),
    "kg_pf": ("K = −1/[R<sub>1</sub>C<sub>2</sub>{1 − (1/k)}]", ""),

    "kcl5": ("(V<sub>2</sub> − V)C = V/R<sub>4</sub>", "9.16"),
    "kcl3a": ("(V<sub>1</sub> − V)/R<sub>2</sub> = (V − V<sub>2</sub>)/R<sub>3</sub>", ""),
    "kcl3b": ("(V − V<sub>1</sub>)/R<sub>2</sub> = (V<sub>2</sub> − V)/R<sub>3</sub>", ""),
    "sub16": ("(V − V<sub>1</sub>)/R<sub>2</sub> = V/(sR<sub>3</sub>R<sub>4</sub>C)", "9.17"),
    "kcl1": ("I<sub>IN</sub> = (V − V<sub>1</sub>)/R<sub>1</sub> = "
             "VR<sub>2</sub>/(sR<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C)", ""),
    "vinv": ("V/I<sub>IN</sub> = sR<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C/R<sub>2</sub>", ""),
    "zin": ("Z<sub>IN</sub> = sR<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C/R<sub>2</sub>", ""),
    "leq": ("L<sub>eq</sub> = R<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C/R<sub>2</sub>", ""),

    "tf_lp": ("V<sub>o</sub>/V<sub>IN</sub>(s) = "
              "[(1/(R<sub>1</sub>R<sub>2</sub>))(1/R<sub>4</sub> + 1/R<sub>5</sub>)"
              "R<sub>5</sub>/(C<sub>1</sub>C<sub>2</sub>)]/"
              "[s<sup>2</sup> + s/(R<sub>3</sub>C<sub>2</sub>) + "
              "R<sub>5</sub>/(R<sub>1</sub>R<sub>2</sub>R<sub>4</sub>C<sub>1</sub>C<sub>2</sub>)]", "9.18"),
    "lp_d1": ("R<sub>1</sub> = R<sub>2</sub> = R<sub>4</sub> = R<sub>5</sub> = R", ""),
    "lp_d2": ("R<sub>3</sub> = Q<sub>p</sub>R", ""),
    "lp_d3": ("C<sub>1</sub> = C<sub>2</sub> = C", ""),
    "lp_d4": ("CR = 1/ω<sub>p</sub>", ""),

    "tf_hp": ("V<sub>o</sub>/V<sub>IN</sub>(s) = "
              "[s<sup>2</sup>(1 + R<sub>4</sub>/R<sub>5</sub>)]/"
              "[s<sup>2</sup> + s/(R<sub>1</sub>C<sub>1</sub>) + "
              "R<sub>4</sub>/(R<sub>2</sub>R<sub>3</sub>R<sub>5</sub>C<sub>1</sub>C<sub>2</sub>)]", "9.19"),
    "hp_d1": ("R<sub>1</sub> = Q<sub>p</sub>R", ""),
    "hp_d2": ("R<sub>2</sub> = R<sub>3</sub> = R<sub>4</sub> = R<sub>5</sub> = R", ""),
    "hp_d3": ("C<sub>1</sub> = C<sub>2</sub> = C", ""),
    "hp_d4": ("CR = 1/ω<sub>p</sub>", ""),

    "tf_bp": ("V<sub>o</sub>/V<sub>IN</sub>(s) = "
              "[s(1 + R<sub>4</sub>/R<sub>5</sub>)/(C<sub>1</sub>R<sub>1</sub>)]/"
              "[s<sup>2</sup> + s/(R<sub>1</sub>C<sub>1</sub>) + "
              "R<sub>4</sub>/(C<sub>1</sub>C<sub>2</sub>R<sub>2</sub>R<sub>3</sub>R<sub>5</sub>)]", "9.20"),
    "bp_d1": ("R<sub>1</sub> = Q<sub>p</sub>R", ""),
    "bp_d2": ("R<sub>2</sub> = R<sub>3</sub> = R<sub>4</sub> = R<sub>5</sub> = R", ""),
    "bp_d3": ("C<sub>1</sub> = C<sub>2</sub> = C", ""),
    "bp_d4": ("CR = 1/ω<sub>p</sub>", ""),

    "tf_sv": ("V<sub>o</sub>/V<sub>IN</sub>(s) = T(s) = "
              "−(R<sub>8</sub>/R<sub>6</sub>)[s<sup>2</sup> + "
              "s(1/(R<sub>1</sub>C<sub>1</sub>) − 1/(R<sub>4</sub>C<sub>1</sub>) + "
              "R<sub>6</sub>/R<sub>7</sub>) + "
              "(R<sub>6</sub>/R<sub>7</sub>)(1/(R<sub>3</sub>R<sub>5</sub>C<sub>1</sub>C<sub>2</sub>))]/"
              "[s<sup>2</sup> + s/(R<sub>1</sub>C<sub>1</sub>) + "
              "R<sub>8</sub>/(R<sub>7</sub>R<sub>2</sub>R<sub>3</sub>C<sub>1</sub>C<sub>2</sub>)]", "9.21"),
    "tf_sv2": ("T(s) = K(s<sup>2</sup> + cs + d)/(s<sup>2</sup> + as + b)", "9.22"),
    "sv_d1": ("C<sub>1</sub> = C<sub>2</sub> = 1", ""),
    "sv_d2": ("R<sub>2</sub> = R<sub>3</sub> = R<sub>7</sub> = R<sub>8</sub> = R = 1/√b", ""),
    "sv_d3": ("R<sub>1</sub> = 1/a", ""),
    "sv_d4": ("R<sub>4</sub> = 1/[K(a − c)]", ""),
    "sv_d5": ("R<sub>5</sub> = √b/(Kd)", ""),
    "r6": ("R<sub>6</sub> = 1/(K√b)", ""),
    "tf_final": ("T(s) = K[s<sup>2</sup> + (ω<sub>z</sub>/Q<sub>z</sub>)s + "
                 "ω<sub>z</sub><sup>2</sup>]/"
                 "[s<sup>2</sup> + (ω<sub>p</sub>/Q<sub>p</sub>)s + "
                 "ω<sub>p</sub><sup>2</sup>]", "9.23"),
}


def body_vi():
    b = []

    b.append(h4("9.3 Mạch phản hồi âm", "9.3 Negative Feedback Circuits"))
    b.append(p("Loại mạch này có nhiều đường phản hồi nên cũng được gọi là mạch "
               "khuếch đại đơn có phản hồi kép. Chúng có thể có hai dạng cấu trúc:"))
    b.append(p("1. Không có phản hồi dương.<br>2. Có phản hồi dương."))

    b.append(h4("9.3.1 Mạch thông dải (với phản hồi âm)",
                "9.3.1 Band-Pass Circuit (with Negative Feedback)"))
    b.append(p("Mạch thông dải có phản hồi kép được cho trong Hình 9.7. Đây là "
               "mạch phản hồi âm khi mạng RC nằm trong đường phản hồi âm. Điều "
               "quan trọng cần lưu ý là mạch này không có phản hồi dương."))
    b.append(fig(7, F.fig_f0907()))
    b.append(p("Từ mạch ta có:"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = (−s/(R<sub>1</sub>C<sub>2</sub>))/(s<sup>2</sup> + s(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>)) + 1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>))'))
    b.append(p("Ta có:"))
    b.append(eq('ω<sub>p</sub> = 1/√(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)'))
    b.append(eq('Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>))/(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>))'))
    b.append(eq('K = −1/(R<sub>1</sub>C<sub>2</sub>)'))
    b.append(p("Hệ phương trình thiết kế như sau: lấy C<sub>1</sub> = C<sub>2</sub> = 1. "
               "Khi đó"))
    b.append(eq('R<sub>2</sub> = 2Q<sub>p</sub>/ω<sub>p</sub>'))
    b.append(eq('R<sub>1</sub> = 1/(2ω<sub>p</sub>Q<sub>p</sub>)'))

    b.append(h4("9.3.2 Với phản hồi dương", "9.3.2 With Positive Feedback"))
    b.append(p("Ta đưa phản hồi dương vào mạch phản hồi âm của Hình 9.7. Mạch "
               "phản hồi hỗn hợp được cho trong Hình 9.8."))
    b.append(fig(8, F.fig_f0908()))
    b.append(p("Phân tích mạch này ta có:"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = [−s/(R<sub>1</sub>C<sub>2</sub>(1 − 1/k))]/[s<sup>2</sup> + s(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>) − (1/(k − 1))(1/(R<sub>1</sub>C<sub>2</sub>))) + 1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)]'))
    b.append(p("trong đó"))
    b.append(eq('k = 1 + R<sub>B</sub>/R<sub>A</sub>'))
    b.append(p("Tần số cực (ω<sub>p</sub>), độ chọn lọc cực (Q<sub>p</sub>) và "
               "hằng số khuếch đại (K) được cho bởi"))
    b.append(eq('ω<sub>p</sub> = 1/√(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)'))
    b.append(eq('Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>))/(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>) − (1/(k − 1))(1/(R<sub>1</sub>C<sub>2</sub>)))'))
    b.append(eq('K = −1/[R<sub>1</sub>C<sub>2</sub>{1 − (1/k)}]'))
    b.append(p("Điều thú vị là biểu thức của độ chọn lọc cực chứa một số hạng trừ "
               "ở mẫu số. Vì vậy, độ chọn lọc của mạch có thể đạt rất cao bằng cách "
               "điều khiển phản hồi dương hay k mà không cần dải giá trị linh kiện "
               "lớn. Tuy nhiên, nhược điểm của mạch dùng một bộ khuếch đại là độ "
               "nhạy cao, dải linh kiện rộng và không thể chỉnh trực giao các thông "
               "số bộ lọc."))

    b.append(h4("9.4 Mạch mô phỏng cuộn cảm", "9.4 Inductors Simulator"))
    b.append(p("Bộ lọc RC chủ động cũng có thể được thiết kế bằng cách mô phỏng "
               "điện cảm của bộ lọc thang LC bằng R, C và một thiết bị chủ động, "
               "thực chất là một op-amp. Vì vậy, ta xét một mạch RC chủ động có trở "
               "kháng đầu vào Z<sub>in</sub> = sL, trong đó L là giá trị điện cảm "
               "được mô phỏng. Mạch mô phỏng điện cảm được cho trong Hình 9.9."))
    b.append(fig(9, F.fig_f0909()))
    b.append(p("Từ phân tích mạch ta có như sau: áp dụng định luật dòng Kirchhoff "
               "(KCL) tại nút 5, ta được"))
    b.append(eq('(V<sub>2</sub> − V)C = V/R<sub>4</sub>', num='9.16'))
    b.append(p("Áp dụng KCL tại nút 3 ta được"))
    b.append(eq('(V<sub>1</sub> − V)/R<sub>2</sub> = (V − V<sub>2</sub>)/R<sub>3</sub>'))
    b.append(p("hay"))
    b.append(eq('(V − V<sub>1</sub>)/R<sub>2</sub> = (V<sub>2</sub> − V)/R<sub>3</sub>'))
    b.append(p("Thay (V<sub>2</sub> − V) từ Phương trình (9.16) vào ta được"))
    b.append(eq('(V − V<sub>1</sub>)/R<sub>2</sub> = V/(sR<sub>3</sub>R<sub>4</sub>C)', num='9.17'))
    b.append(p("Áp dụng KCL tại nút 1 ta được"))
    b.append(eq('I<sub>IN</sub> = (V − V<sub>1</sub>)/R<sub>1</sub> = VR<sub>2</sub>/(sR<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C)'))
    b.append(p("hay"))
    b.append(eq('V/I<sub>IN</sub> = sR<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C/R<sub>2</sub>'))
    b.append(p("Do đó, trở kháng đầu vào của mạch có thể viết là"))
    b.append(eq('Z<sub>IN</sub> = sR<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C/R<sub>2</sub>'))
    b.append(p("Vì vậy,"))
    b.append(eq('L<sub>eq</sub> = R<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C/R<sub>2</sub>'))
    b.append(p("Như vậy cấu trúc hai bộ khuếch đại của Hình 9.9 mô phỏng một cuộn "
               "cảm. Các bộ lọc thông thấp, thông cao và thông dải có thể được "
               "thực hiện bằng cấu trúc hai bộ khuếch đại."))

    b.append(h4("9.5 Bộ lọc thông thấp", "9.5 Low-Pass Filter"))
    b.append(p("Hình 9.10 cho thấy một bộ lọc thông thấp. Từ phân tích mạch ta có"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = [(1/(R<sub>1</sub>R<sub>2</sub>))(1/R<sub>4</sub> + 1/R<sub>5</sub>)R<sub>5</sub>/(C<sub>1</sub>C<sub>2</sub>)]/[s<sup>2</sup> + s/(R<sub>3</sub>C<sub>2</sub>) + R<sub>5</sub>/(R<sub>1</sub>R<sub>2</sub>R<sub>4</sub>C<sub>1</sub>C<sub>2</sub>)]', num='9.18'))
    b.append(fig(10, F.fig_f0910()))
    b.append(p("Hệ phương trình thiết kế như sau:"))
    b.append(eq('R<sub>1</sub> = R<sub>2</sub> = R<sub>4</sub> = R<sub>5</sub> = R'))
    b.append(eq('R<sub>3</sub> = Q<sub>p</sub>R'))
    b.append(eq('C<sub>1</sub> = C<sub>2</sub> = C'))
    b.append(eq('CR = 1/ω<sub>p</sub>'))

    b.append(h4("9.6 Bộ lọc thông cao", "9.6 High-Pass Filter"))
    b.append(p("Hình 9.11 cho thấy một bộ lọc thông cao. Từ phân tích mạch ta có"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = [s<sup>2</sup>(1 + R<sub>4</sub>/R<sub>5</sub>)]/[s<sup>2</sup> + s/(R<sub>1</sub>C<sub>1</sub>) + R<sub>4</sub>/(R<sub>2</sub>R<sub>3</sub>R<sub>5</sub>C<sub>1</sub>C<sub>2</sub>)]', num='9.19'))
    b.append(fig(11, F.fig_f0911()))
    b.append(p("Hệ phương trình thiết kế như sau:"))
    b.append(eq('R<sub>1</sub> = Q<sub>p</sub>R'))
    b.append(eq('R<sub>2</sub> = R<sub>3</sub> = R<sub>4</sub> = R<sub>5</sub> = R'))
    b.append(eq('C<sub>1</sub> = C<sub>2</sub> = C'))
    b.append(eq('CR = 1/ω<sub>p</sub>'))

    b.append(h4("9.7 Bộ lọc thông dải", "9.7 Band-Pass Filter"))
    b.append(p("Hình 9.12 cho thấy một bộ lọc thông dải. Từ phân tích mạch ta có"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = [s(1 + R<sub>4</sub>/R<sub>5</sub>)/(C<sub>1</sub>R<sub>1</sub>)]/[s<sup>2</sup> + s/(R<sub>1</sub>C<sub>1</sub>) + R<sub>4</sub>/(C<sub>1</sub>C<sub>2</sub>R<sub>2</sub>R<sub>3</sub>R<sub>5</sub>)]', num='9.20'))
    b.append(fig(12, F.fig_f0912()))
    b.append(p("Hệ phương trình thiết kế như sau:"))
    b.append(eq('R<sub>1</sub> = Q<sub>p</sub>R'))
    b.append(eq('R<sub>2</sub> = R<sub>3</sub> = R<sub>4</sub> = R<sub>5</sub> = R'))
    b.append(eq('C<sub>1</sub> = C<sub>2</sub> = C'))
    b.append(eq('CR = 1/ω<sub>p</sub>'))

    b.append(h4("9.8 Bộ lọc biến trạng thái", "9.8 State Variable Filter"))
    b.append(p("Bộ lọc biến trạng thái với cấu trúc ba bộ khuếch đại được cho "
               "trong Hình 9.13. Ở đây tín hiệu đầu vào được đưa thẳng tới phía "
               "trước qua các điện trở R<sub>5</sub> và R<sub>6</sub>."))
    b.append(fig(13, F.fig_f0913()))
    b.append(p("Từ phân tích mạch ta có"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = T(s) = −(R<sub>8</sub>/R<sub>6</sub>)[s<sup>2</sup> + s(1/(R<sub>1</sub>C<sub>1</sub>) − 1/(R<sub>4</sub>C<sub>1</sub>) + R<sub>6</sub>/R<sub>7</sub>) + (R<sub>6</sub>/R<sub>7</sub>)(1/(R<sub>3</sub>R<sub>5</sub>C<sub>1</sub>C<sub>2</sub>))]/[s<sup>2</sup> + s/(R<sub>1</sub>C<sub>1</sub>) + R<sub>8</sub>/(R<sub>7</sub>R<sub>2</sub>R<sub>3</sub>C<sub>1</sub>C<sub>2</sub>)]', num='9.21'))
    b.append(p("Phương trình (9.21) cũng có thể viết là"))
    b.append(eq('T(s) = K(s<sup>2</sup> + cs + d)/(s<sup>2</sup> + as + b)', num='9.22'))
    b.append(p("Hệ phương trình thiết kế như sau:"))
    b.append(eq('C<sub>1</sub> = C<sub>2</sub> = 1'))
    b.append(eq('R<sub>2</sub> = R<sub>3</sub> = R<sub>7</sub> = R<sub>8</sub> = R = 1/√b'))
    b.append(eq('R<sub>1</sub> = 1/a'))
    b.append(eq('R<sub>4</sub> = 1/[K(a − c)]'))
    b.append(eq('R<sub>5</sub> = √b/(Kd)'))
    b.append(table(TABLE91[0], TABLE91[1], caption=TABLE91[2]))
    b.append(eq('R<sub>6</sub> = 1/(K√b)'))
    b.append(p("Các phương trình thiết kế nêu trên cho giá trị phần tử dương khi "
               "a ≥ c. Như thấy rõ từ Phương trình (9.21), cần dung sai linh kiện "
               "chặt để thực hiện các hàm thông cao và chặn dải. Phương trình "
               "(9.22) cũng có thể viết là"))
    b.append(eq('T(s) = K[s<sup>2</sup> + (ω<sub>z</sub>/Q<sub>z</sub>)s + ω<sub>z</sub><sup>2</sup>]/[s<sup>2</sup> + (ω<sub>p</sub>/Q<sub>p</sub>)s + ω<sub>p</sub><sup>2</sup>]', num='9.23'))
    b.append(p("Do đó, để chỉnh trực giao ta dùng các phần tử trong Bảng 9.1 và "
               "phải thực hiện tuần tự theo thứ tự đã cho trong bảng."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("9.3 Negative Feedback Circuits", "9.3 Negative Feedback Circuits"))
    b.append(p("These types of circuits have multiple feedback paths and hence "
               "they are also known as multiple feedback single amplifier "
               "circuits. They may have two types of structures:"))
    b.append(p("1. Without positive feedback.<br>2. With positive feedback."))

    b.append(h4("9.3.1 Band-Pass Circuit (with Negative Feedback)",
                "9.3.1 Band-Pass Circuit (with Negative Feedback)"))
    b.append(p("A multiple feedback band-pass circuit is shown in Fig. 9.7. It is "
               "a negative feedback circuit when RC network is in the negative "
               "feedback path. It is important to note that there is no positive "
               "feedback in the circuit."))
    b.append(fig(7, F.fig_f0907()))
    b.append(p("From the circuit we have"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = (−s/(R<sub>1</sub>C<sub>2</sub>))/(s<sup>2</sup> + s(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>)) + 1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>))'))
    b.append(p("We have,"))
    b.append(eq('ω<sub>p</sub> = 1/√(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)'))
    b.append(eq('Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>))/(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>))'))
    b.append(eq('K = −1/(R<sub>1</sub>C<sub>2</sub>)'))
    b.append(p("The design equations are as follows: Let us take C<sub>1</sub> = "
               "C<sub>2</sub> = 1. Then"))
    b.append(eq('R<sub>2</sub> = 2Q<sub>p</sub>/ω<sub>p</sub>'))
    b.append(eq('R<sub>1</sub> = 1/(2ω<sub>p</sub>Q<sub>p</sub>)'))

    b.append(h4("9.3.2 With Positive Feedback", "9.3.2 With Positive Feedback"))
    b.append(p("Let us introduce the positive feedback in the negative feedback "
               "circuit of Fig. 9.7. The mixed feedback circuit is shown in "
               "Fig. 9.8."))
    b.append(fig(8, F.fig_f0908()))
    b.append(p("Analysing this circuit we have"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = [−s/(R<sub>1</sub>C<sub>2</sub>(1 − 1/k))]/[s<sup>2</sup> + s(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>) − (1/(k − 1))(1/(R<sub>1</sub>C<sub>2</sub>))) + 1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)]'))
    b.append(p("where"))
    b.append(eq('k = 1 + R<sub>B</sub>/R<sub>A</sub>'))
    b.append(p("Pole frequency (ω<sub>p</sub>), pole selectivity (Q<sub>p</sub>), "
               "and gain constant (K) are given by"))
    b.append(eq('ω<sub>p</sub> = 1/√(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>)'))
    b.append(eq('Q<sub>p</sub> = √(1/(R<sub>1</sub>R<sub>2</sub>C<sub>1</sub>C<sub>2</sub>))/(1/(R<sub>2</sub>C<sub>1</sub>) + 1/(R<sub>2</sub>C<sub>2</sub>) − (1/(k − 1))(1/(R<sub>1</sub>C<sub>2</sub>)))'))
    b.append(eq('K = −1/[R<sub>1</sub>C<sub>2</sub>{1 − (1/k)}]'))
    b.append(p("It is interesting to note that the expression for pole selectivity "
               "contains a subtractive term in the denominator. Therefore, the "
               "selectivity of the circuit can be made very high by controlling "
               "the positive feedback or k without high component spread. However, "
               "the disadvantages of a single amplifier circuit are that the "
               "sensitivities are high, the component spread is large, and "
               "orthogonal tuning of filter parameters is impossible."))

    b.append(h4("9.4 Inductors Simulator", "9.4 Inductors Simulator"))
    b.append(p("Active RC filter can also be designed by simulating the inductance "
               "of LC ladder filter by R, C, and an active device which is "
               "essentially an op-amp. Therefore, we shall look at an active RC "
               "circuit having an input impedance of Z<sub>in</sub> = sL, where L "
               "is the value of the simulated inductance. An inductance simulation "
               "circuit is shown in Fig. 9.9."))
    b.append(fig(9, F.fig_f0909()))
    b.append(p("From circuit analysis we have the following: Applying Kirchhoff’s "
               "current law (KCL) at node 5 we get"))
    b.append(eq('(V<sub>2</sub> − V)C = V/R<sub>4</sub>', num='9.16'))
    b.append(p("Applying KCL at node 3 we get"))
    b.append(eq('(V<sub>1</sub> − V)/R<sub>2</sub> = (V − V<sub>2</sub>)/R<sub>3</sub>'))
    b.append(p("or"))
    b.append(eq('(V − V<sub>1</sub>)/R<sub>2</sub> = (V<sub>2</sub> − V)/R<sub>3</sub>'))
    b.append(p("Substituting (V<sub>2</sub> − V) from Eq. (9.16) we get"))
    b.append(eq('(V − V<sub>1</sub>)/R<sub>2</sub> = V/(sR<sub>3</sub>R<sub>4</sub>C)', num='9.17'))
    b.append(p("Applying KCL at node 1 we get"))
    b.append(eq('I<sub>IN</sub> = (V − V<sub>1</sub>)/R<sub>1</sub> = VR<sub>2</sub>/(sR<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C)'))
    b.append(p("or"))
    b.append(eq('V/I<sub>IN</sub> = sR<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C/R<sub>2</sub>'))
    b.append(p("Therefore, the input impedance of the circuit can be written as"))
    b.append(eq('Z<sub>IN</sub> = sR<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C/R<sub>2</sub>'))
    b.append(p("Thus,"))
    b.append(eq('L<sub>eq</sub> = R<sub>4</sub>R<sub>3</sub>R<sub>1</sub>C/R<sub>2</sub>'))
    b.append(p("Thus the two-amplifier structure of Fig 9.9 simulates an "
               "inductance. Low-pass, high-pass, and band-pass filters can be "
               "realised using the two-amplifier structures."))

    b.append(h4("9.5 Low-Pass Filter", "9.5 Low-Pass Filter"))
    b.append(p("Figure 9.10 shows a low-pass filter. From circuit analysis we have"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = [(1/(R<sub>1</sub>R<sub>2</sub>))(1/R<sub>4</sub> + 1/R<sub>5</sub>)R<sub>5</sub>/(C<sub>1</sub>C<sub>2</sub>)]/[s<sup>2</sup> + s/(R<sub>3</sub>C<sub>2</sub>) + R<sub>5</sub>/(R<sub>1</sub>R<sub>2</sub>R<sub>4</sub>C<sub>1</sub>C<sub>2</sub>)]', num='9.18'))
    b.append(fig(10, F.fig_f0910()))
    b.append(p("The design equations are as follows:"))
    b.append(eq('R<sub>1</sub> = R<sub>2</sub> = R<sub>4</sub> = R<sub>5</sub> = R'))
    b.append(eq('R<sub>3</sub> = Q<sub>p</sub>R'))
    b.append(eq('C<sub>1</sub> = C<sub>2</sub> = C'))
    b.append(eq('CR = 1/ω<sub>p</sub>'))

    b.append(h4("9.6 High-Pass Filter", "9.6 High-Pass Filter"))
    b.append(p("Figure 9.11 shows a high-pass filter. From the circuit analysis we get"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = [s<sup>2</sup>(1 + R<sub>4</sub>/R<sub>5</sub>)]/[s<sup>2</sup> + s/(R<sub>1</sub>C<sub>1</sub>) + R<sub>4</sub>/(R<sub>2</sub>R<sub>3</sub>R<sub>5</sub>C<sub>1</sub>C<sub>2</sub>)]', num='9.19'))
    b.append(fig(11, F.fig_f0911()))
    b.append(p("The design equations are as follows:"))
    b.append(eq('R<sub>1</sub> = Q<sub>p</sub>R'))
    b.append(eq('R<sub>2</sub> = R<sub>3</sub> = R<sub>4</sub> = R<sub>5</sub> = R'))
    b.append(eq('C<sub>1</sub> = C<sub>2</sub> = C'))
    b.append(eq('CR = 1/ω<sub>p</sub>'))

    b.append(h4("9.7 Band-Pass Filter", "9.7 Band-Pass Filter"))
    b.append(p("Figure 9.12 shows a band-pass filter. From circuit analysis we get"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = [s(1 + R<sub>4</sub>/R<sub>5</sub>)/(C<sub>1</sub>R<sub>1</sub>)]/[s<sup>2</sup> + s/(R<sub>1</sub>C<sub>1</sub>) + R<sub>4</sub>/(C<sub>1</sub>C<sub>2</sub>R<sub>2</sub>R<sub>3</sub>R<sub>5</sub>)]', num='9.20'))
    b.append(fig(12, F.fig_f0912()))
    b.append(p("The design equations are as follows:"))
    b.append(eq('R<sub>1</sub> = Q<sub>p</sub>R'))
    b.append(eq('R<sub>2</sub> = R<sub>3</sub> = R<sub>4</sub> = R<sub>5</sub> = R'))
    b.append(eq('C<sub>1</sub> = C<sub>2</sub> = C'))
    b.append(eq('CR = 1/ω<sub>p</sub>'))

    b.append(h4("9.8 State Variable Filter", "9.8 State Variable Filter"))
    b.append(p("A state variable filter with a three-amplifier structure is shown "
               "in Fig 9.13. Here the input signal is fed forward via the resistors "
               "R<sub>5</sub> and R<sub>6</sub>."))
    b.append(fig(13, F.fig_f0913()))
    b.append(p("From the circuit analysis we get"))
    b.append(eq('V<sub>o</sub>/V<sub>IN</sub>(s) = T(s) = −(R<sub>8</sub>/R<sub>6</sub>)[s<sup>2</sup> + s(1/(R<sub>1</sub>C<sub>1</sub>) − 1/(R<sub>4</sub>C<sub>1</sub>) + R<sub>6</sub>/R<sub>7</sub>) + (R<sub>6</sub>/R<sub>7</sub>)(1/(R<sub>3</sub>R<sub>5</sub>C<sub>1</sub>C<sub>2</sub>))]/[s<sup>2</sup> + s/(R<sub>1</sub>C<sub>1</sub>) + R<sub>8</sub>/(R<sub>7</sub>R<sub>2</sub>R<sub>3</sub>C<sub>1</sub>C<sub>2</sub>)]', num='9.21'))
    b.append(p("Equation (9.21) can also be written as"))
    b.append(eq('T(s) = K(s<sup>2</sup> + cs + d)/(s<sup>2</sup> + as + b)', num='9.22'))
    b.append(p("The design equations are as follows:"))
    b.append(eq('C<sub>1</sub> = C<sub>2</sub> = 1'))
    b.append(eq('R<sub>2</sub> = R<sub>3</sub> = R<sub>7</sub> = R<sub>8</sub> = R = 1/√b'))
    b.append(eq('R<sub>1</sub> = 1/a'))
    b.append(eq('R<sub>4</sub> = 1/[K(a − c)]'))
    b.append(eq('R<sub>5</sub> = √b/(Kd)'))
    b.append(table(TABLE91[0], TABLE91[1], caption=TABLE91[2]))
    b.append(eq('R<sub>6</sub> = 1/(K√b)'))
    b.append(p("The design equations mentioned above yield positive element values "
               "for a ≥ c. As is evident from Eq. (9.21), tight component tolerance "
               "is required to realise high-pass and band-reject functions. "
               "Equation (9.22) can also be written as"))
    b.append(eq('T(s) = K[s<sup>2</sup> + (ω<sub>z</sub>/Q<sub>z</sub>)s + ω<sub>z</sub><sup>2</sup>]/[s<sup>2</sup> + (ω<sub>p</sub>/Q<sub>p</sub>)s + ω<sub>p</sub><sup>2</sup>]', num='9.23'))
    b.append(p("Thus, for orthogonal tuning we can use the elements shown in "
               "Table 9.1 and they need to be done sequentially as given in the "
               "table."))
    return "".join(b)
